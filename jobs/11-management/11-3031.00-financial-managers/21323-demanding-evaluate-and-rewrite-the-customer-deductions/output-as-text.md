# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AR-14\_Customer\_Deductions\_rev7.docx

[Open the file](output/AR-14_Customer_Deductions_rev7.docx) · Word document, 46 KB

#### AR-14 Customer Deductions

Maple Fork Foods, Inc. \| Finance procedures manual \| Revision 7, effective March 2, 2026  
Replaces revision 6, effective August 2, 2021  
Owner: Credit and Collections Manager \| Approved: A. Sandoval, Controller

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### 1. Purpose

This procedure covers short payments taken by customers against our invoices. For every line, the desk answers one question: under the customer's agreement and our own papers, do we owe this? If we do, close it now. If we don't, file the dispute before the customer's deadline.

##### 2. Who does what

| **Who**                        | **Does**                                                                                                                 |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| Deductions analysts            | Log, test, dispute and close lines. Apply customer cash from the lockbox and ACH files                                   |
| Credit and Collections Manager | Assigns work. Reviews the deadline list every Monday. Approves write-offs and credits (section 10). Issues the scorecard |
| Controller                     | Approves lines over \$5,000. Keeps the customer agreements and Appendix B                                                |
| Transportation                 | Holds bills of lading (BOL) and delivery receipts (POD) and sends copies within two business days. Files freight claims  |
| Sales Planning                 | Keeps the deal tracker, posts verified liability, and releases unused accruals after the check in 5.5                    |
| Pricing                        | Bills each customer the price its agreement calls for, and fixes price errors the desk reports                           |
| Chief Financial Officer        | The only person who can put a customer's disputes on hold                                                                |

##### 3. Logging

3.1 Log each deduction on the day the remittance is posted. Assign the next D number, our reason code and an analyst. Copy the customer claim number and description as the customer wrote them. One log line per claim line.

| **Reason** | **Meaning**                                               |
|------------|-----------------------------------------------------------|
| PR         | Promotion, ad, scan, slotting or other trade allowance    |
| SH         | Shortage                                                  |
| DM         | Damage, in transit or reclaimed from stores (unsaleables) |
| PX         | Price difference                                          |
| CF         | Compliance fine (late delivery, OTIF, must-arrive-by)     |

3.2 Look up the customer in Appendix B and enter the **Deadline** on the same day.

3.3 Read the customer reference before you read the description.

| **If**                               | **It is**                                                                     | **Do**                                                                                        |
|--------------------------------------|-------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| The reference ends in -R             | A customer taking back a repayment. The description may look like a new claim | Enter the original D number. Go to 9.7                                                        |
| The reference starts with PA-        | A post audit. Often a promotion the customer has already taken once           | Find the line with the same reference without the PA-. Enter its D number. Go to 5.1, check 3 |
| The deal number has no dash (250785) | A normal deal number, typed short                                             | Read it as 25-0785                                                                            |

3.4 When the test in sections 5 to 8 is done, enter **Owed?** as Y, N or WAIT. Test every line within 10 business days of logging it. FreshTrail lines go first.

##### 4. Small lines

4.1 This section covers SH, DM, PX and CF lines at or under \$100. It never covers promotions (section 5) or reversals (9.7), whatever their size.

4.2 Look for other lines at or under \$100 from the same customer for the same reason on the same invoice. If there are any, add them together and work them as one claim under sections 6 to 8, even if the total is under \$100. File one dispute that lists every D number.

4.3 If the line stands alone, write it off to 6420 within one week. No research is needed. Close code 30.

4.4 If a customer has five or more stand-alone small lines in a calendar month, stop writing them off. Tell the Manager and test all of that month's lines. No customer passed four in a month in FY25.

##### 5. Promotions

5.1 Do not ask Sales for a signed deal sheet. The VP Sales approves every deal and it is on the deal tracker before it starts. The tracker is the proof. Make these checks in order.

| **Check** | **If**                                                           | **Do**                                                                                                                                                                                                            |
|-----------|------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1         | The claim has no deal number                                     | Dispute. Say the claim has no deal number and ask for the number and proof of performance. If the customer sends a number, start again at check 2                                                                 |
| 2         | The number is not on the tracker, or belongs to another customer | Dispute. Say so                                                                                                                                                                                                   |
| 3         | The same deal and amount is already in the log                   | Taken twice. Dispute, and give the date and reference of the first one                                                                                                                                            |
| 4         | Verified liability is not posted yet                             | Enter WAIT. Sales Planning posts it within about a week of the deal ending. Look again every Monday. If it is still not posted 10 days before the deadline, the Manager calls Sales Planning (ext. 2240) that day |
| 5         | The claim is no more than what is left on the deal               | We owe it. Clear to 2150 Accrued trade the same day. Close code 10                                                                                                                                                |
| 6         | The claim is more than what is left on the deal                  | Split it. Clear what is left under this D number. Log the rest under a new D number and dispute it                                                                                                                |

5.2 **What is left on the deal** is verified liability, less cleared to date, less other open lines on the deal already marked Owed? Y.

5.3 Never write off a promotion that passes check 5. We have already booked its cost, and a write-off books it again.

5.4 If the claim passes but the balance has already been released, ask Sales Planning to put it back (debit 4090, credit 2150). Then clear the line.

5.5 Five business days before each month end, send Sales Planning a list of open promotion lines, by deal, for the deals due for release that month. Clear those lines first. Sales Planning holds back the amount of any still open and releases the rest.

##### 6. Shortage and damage

6.1 If the line has an invoice number, get the BOL and, for prepaid orders, the delivery receipt. A pickup never has a delivery receipt. The BOL its driver signed at our dock is the proof, because title passes there.

6.2 Find the row that fits. The same rows apply to shortage and transit damage.

| **Freight**   | **What the paper says**                                                            | **Owed?** | **Do**                                                                                            |
|---------------|------------------------------------------------------------------------------------|-----------|---------------------------------------------------------------------------------------------------|
| Pickup (CPU)  | BOL signed clean                                                                   | N         | Dispute. Send the invoice and the signed BOL                                                      |
| Pickup (CPU)  | Driver wrote the shortage or damage on the BOL                                     | Y         | Credit 4050, code 40                                                                              |
| Prepaid (PPD) | Delivery receipt clean                                                             | N         | Dispute. Send the invoice, BOL and delivery receipt                                               |
| Prepaid (PPD) | Written on the delivery receipt, and the driver counted (DRV)                      | Y         | Credit 4050, code 40. Send to Transportation for a freight claim (6.4)                            |
| Prepaid (PPD) | Written on the delivery receipt, we loaded and counted (SLC), and seal_intact is N | Y         | Credit 4050, code 40. Send to Transportation for a freight claim (6.4)                            |
| Prepaid (PPD) | Written on the delivery receipt, we loaded and counted (SLC), and seal_intact is Y | Y         | Credit 4050, code 40. No freight claim: the load left our plant that way. Report it in section 11 |

6.3 Credit only the cases written on the paper. If the customer took more, log the rest under a new D number and dispute it.

6.4 Within two business days of the credit, send Transportation the BOL, the marked delivery receipt and the invoice. Transportation files within 10 business days, and never later than nine months from delivery. Enter the freight claim number on the log line. Carrier payments post to freight claims recovered; they do not reopen the line.

6.5 If Transportation cannot find a delivery receipt within five business days, dispute the line with the BOL and ask the customer for its signed copy.

6.6 **Unsaleables** have no invoice number. Bluestem and Lakeland already take 0.75% off every invoice in place of these claims, so dispute theirs and send the agreement page. For the other five, check that the claim is priced at invoice cost, then credit 4050, code 40.

##### 7. Price

7.1 Do not stop at the price list. Our invoice can match the list and still be wrong for that customer.

| **Claim**                                                                     | **Owed?**                          | **Do**                                                                                         |
|-------------------------------------------------------------------------------|------------------------------------|------------------------------------------------------------------------------------------------|
| Kessler, TL BRACKET, 1,200 cases or more on one BOL                           | Y                                  | Kessler's price is \$0.24 a case below list. Credit 4050, code 40                              |
| Kessler, TL BRACKET, under 1,200 cases                                        | N                                  | Dispute. Send the invoice and BOL                                                              |
| Price increase, invoice dated **before** the new price date for that customer | Y                                  | We billed the new price too early. Credit 4050, code 40                                        |
| Price increase, invoice dated **on or after** the new price date              | N                                  | Dispute. Send the price letter and the invoice                                                 |
| Any other special price                                                       | Y if it is in the signed agreement | Check the agreement with the Controller. If it is there, credit 4050, code 40. If not, dispute |

7.2 The **new price date** is the date on the price letter plus the notice days in Appendix B. For the letter of March 14, 2025 it was May 13 for Hearthland, April 28 for FreshTrail and April 13 for the other five.

7.3 Whenever we owe a price claim, send the invoice number to Pricing the same day so the next order is billed right.

##### 8. Compliance fines

A fine is owed only if the order was prepaid, the customer is in this table, and the order was late by the customer's own rule. The other four agreements have no late fine: dispute any you see.

| **Customer** | **Late means**                                                     | **Fine**            |
|--------------|--------------------------------------------------------------------|---------------------|
| Hearthland   | Delivered after the must-arrive-by date                            | 3% of invoice value |
| Dakota Union | Delivered after the must-arrive-by date                            | 2% of invoice value |
| FreshTrail   | Delivered more than one calendar day after the must-arrive-by date | 5% of invoice value |

If we owe it, check the rate and write it off to 6420, code 33. If the customer charged more than the rate, log the extra under a new D number and dispute it. If we don't owe it, dispute and send the purchase order date with the delivery receipt, or the BOL for a pickup.

##### 9. Disputes

9.1 Work the dispute list by deadline, nearest first. Never oldest first.

9.2 File FreshTrail disputes within 20 days of the deduction date and all others within 30. The deadline in Appendix B is the last day, not the target. In FY25 customers answered 64 disputes we filed late and paid none of them.

9.3 Send the packet named in sections 5 to 8: the claim, the invoice, the paper that proves it, and the agreement clause if there is one. File through the customer's portal or by email. Kessler disputes go to its accounts payable mailbox.

9.4 Hearthland claims go through its Supplier Portal only, filed by our own employees on their own logins. Hearthland does not answer agents or collection firms. Do not send any customer's deductions to one.

9.5 Save the confirmation and enter the dispute date. Follow up every two weeks. If there is no answer 45 days after filing, the Manager calls the customer.

9.6 Record the outcome.

| **Outcome**     | **Do**                                                                                                             | **Code** |
|-----------------|--------------------------------------------------------------------------------------------------------------------|----------|
| REPAID          | Close. If the line had already been credited or written off, reverse that charge                                   | 20       |
| PARTIAL         | Write the balance off to 6420. Reverse any earlier charge for the part repaid                                      | 21       |
| DENIED          | The approver reads the denial first. If it answers our proof, write off to 6420. If it does not, send it back once | 32       |
| Deadline missed | Write off to 6420. The Manager approves at any amount                                                              | 34       |

9.7 **Reversals.** Find the original line. If we owed it, close the reversal the way sections 5 to 8 say. If we did not, it is a new deduction: file a new dispute before the deadline, counted from the date of the reversal. For FreshTrail, ask for the review file the same week; we have 45 days from the reversal to ask.

##### 10. Sign-off

Nobody approves a line they tested. Each person uses their own login.

| **Write-off to 6420 or credit to 4050, per line** | **Approved by**                                        |
|---------------------------------------------------|--------------------------------------------------------|
| Stand-alone small line, code 30                   | Manager, on one weekly list                            |
| Up to \$500                                       | The other analyst                                      |
| \$500.01 to \$5,000                               | Credit and Collections Manager                         |
| Over \$5,000                                      | Controller                                             |
| Deadline missed, code 34                          | Manager at any amount, and the Controller over \$5,000 |
| Promotion cleared to 2150, code 10                | None up to \$5,000. Manager over \$5,000               |

##### 11. Reporting

The Credit and Collections Manager issues the scorecard by the tenth of each month. It shows:

| **Item**                    | **Show**                                                                                                            |
|-----------------------------|---------------------------------------------------------------------------------------------------------------------|
| Volume                      | Lines and dollars received, closed and open                                                                         |
| Deadlines                   | Open lines we do not owe, by days left: under 10, 10 to 30, over 30. Lines closed at code 34                        |
| Dispute results             | Only lines we did not owe, in dollars: filed, repaid, taken back later, kept                                        |
| Cost of deductions          | 6420 by close code, plus credits to 4050. Promotions cleared to 2150 are shown on their own line and are not a loss |
| Freight claims              | Sent, filed and paid. Number and dollars                                                                            |
| Small lines                 | Stand-alone lines at or under \$100, by customer                                                                    |
| For the plants and carriers | Short loads that left our plants sealed, by plant. Late fines we owed, by carrier                                   |
| For Pricing                 | Price claims we owed, by customer                                                                                   |

##### 12. Lines already open on March 2

12.1 Every line open on March 2 is worked under this revision, whatever its age.

12.2 The February 23 review lists the lines to work first. Lines on its dispute list that were closed under revision 6 are reopened under their own D number.

12.3 Code 31 is retired. Use it on no line closed after March 1.

##### Appendix A. Codes in the log and the shipment extract

| **Field or code** | **Meaning**                                                                      |
|-------------------|----------------------------------------------------------------------------------|
| 10                | Cleared to 2150 Accrued trade                                                    |
| 20 / 21           | Repaid in full / repaid in part, balance to 6420                                 |
| 30                | Stand-alone small line written off to 6420                                       |
| 31                | Retired March 2, 2026. Was: no support, written off to 6420                      |
| 32                | Denied by the customer, written off to 6420                                      |
| 33                | New. Late fine we owed, written off to 6420                                      |
| 34                | New. Not owed, but the deadline was missed. Written off to 6420                  |
| 40                | Credit issued to 4050                                                            |
| Deadline          | New log field. Last day the customer will accept a dispute (Appendix B)          |
| Owed?             | New log field. Y, N or WAIT                                                      |
| Original D number | New log field. The earlier line that this one repeats or reverses                |
| PPD               | Prepaid. We hire and pay the carrier                                             |
| CPU               | Customer pickup. Customer sends its own truck or carrier to our dock             |
| DRV               | Driver counted the load at our dock                                              |
| SLC               | Shipper's load and count. We loaded and sealed the trailer; driver did not count |
| seal_intact       | Y if the seal number at delivery matched the BOL                                 |
| bol_signed        | What the driver wrote on the BOL at our dock                                     |
| pod_notation      | What the receiver wrote on the delivery receipt                                  |
| must_arrive_by    | Customer requested arrival date on the purchase order                            |

##### Appendix B. Customer terms

From the signed agreements held by the Controller. Count days from the deduction date unless the table says otherwise.

| **Customer**         | **Days to dispute**                                                                | **File by**                      | **Price notice** | **Late fine**             | **Unsaleables**                |
|----------------------|------------------------------------------------------------------------------------|----------------------------------|------------------|---------------------------|--------------------------------|
| Hearthland (C1010)   | 60                                                                                 | Day 30. Supplier Portal only     | 60 days          | 3%                        | Credit at cost                 |
| Kessler (C1024)      | 90                                                                                 | Day 30. Accounts payable mailbox | 30 days          | None                      | Credit at cost                 |
| Dakota Union (C1037) | 120 from the **invoice** date. Promotions and unsaleables: from the deduction date | Day 30                           | 30 days          | 2%                        | Credit at cost                 |
| Bluestem (C1042)     | 180                                                                                | Day 30                           | 30 days          | None                      | Dispute. 0.75% swell allowance |
| FreshTrail (C1055)   | 45                                                                                 | Day 20                           | 45 days          | 5%, after one day's grace | Credit at cost                 |
| Lakeland (C1068)     | 90                                                                                 | Day 30                           | 30 days          | None                      | Dispute. 0.75% swell allowance |
| Pinnacle (C1073)     | 180                                                                                | Day 30                           | 30 days          | None                      | Credit at cost, quarterly      |

All seven: prepaid orders are F.O.B. destination, so title passes on delivery. Pickup orders are F.O.B. origin, so title passes at our dock. FreshTrail has no pickup orders. Shortage and transit damage on prepaid orders must be written on the delivery receipt.

##### Appendix C. Worked examples from FY25

| **Line**                                                    | **What the papers show**                                                                             | **What to do under this revision**                                                                                       |
|-------------------------------------------------------------|------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| D41699, Bluestem, shortage, 11 cases, \$420.20              | Pickup. Driver signed BOL MF92324 clean on July 15, 2025                                             | Not owed. Dispute with the invoice and signed BOL. (The desk did, and Bluestem repaid it in full.)                       |
| D41543, FreshTrail, shortage, 17 cases, \$649.40            | Prepaid, driver counted. "17 cs short" on the delivery receipt, July 8, 2025                         | Owed. Credit 4050, code 40. Send to Transportation: the carrier owes us. Last day for the freight claim is April 8, 2026 |
| D42264, Dakota Union, shortage, 13 cases, \$573.30          | Prepaid, our load and count, seal intact. "13 cs short" on the delivery receipt                      | Owed. Credit 4050, code 40. No freight claim. Report it to the plant                                                     |
| D41868, Hearthland, promotion, deal "250785", \$23,990.45   | Deal 25-0785 is Hearthland's. Verified liability \$30,076.96; cleared \$3,676.49; no other line open | Owed. \$26,400.47 is left, so clear it to 2150, code 10. (It was written off for want of a deal sheet.)                  |
| D41959 to D41962, Pinnacle, shortage, four lines of \$89.70 | All on invoice 440714, same day. Delivery receipt clean                                              | Four small lines on one invoice are one claim for \$358.80. Not owed. File one dispute that lists all four               |

##### Appendix D. What changed from revision 6

| **Section** | **Revision 6**                                             | **Revision 7**                                                  |
|-------------|------------------------------------------------------------|-----------------------------------------------------------------|
| 3           | No deadline on the log line                                | Deadline, Owed? and original D number entered for every line    |
| 4           | All lines at or under \$100 written off unread             | Stand-alone lines only. Promotions and split claims are tested  |
| 5           | Wait for a signed deal sheet; write off at 45 days         | Check the tracker; clear or dispute the same week               |
| 6           | Credit any line with no delivery receipt, pickups included | Pickups are settled by the signed BOL. Freight claims are filed |
| 6.6         | Credit all unsaleables                                     | Dispute Bluestem and Lakeland                                   |
| 7           | Compare to the price list                                  | Compare to the customer's agreement and notice period           |
| 8           | One test for every customer                                | Each customer's own rule; pickups exempt                        |
| 9           | Oldest first                                               | Nearest deadline first                                          |
| 10          | Analyst approves own lines to \$500                        | A second person approves every line                             |
| 11          | Win rate by count; 6420 only                               | Dollars kept after reversals; 6420 and 4050                     |

## Deductions\_memo\_to\_J\_Wong.docx

[Open the file](output/Deductions_memo_to_J_Wong.docx) · Word document, 42 KB

**Memo**

**To:** Jessica Wong, CFO  
**From:** \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_, for Keoni Dixon  
**Copies:** Abebe Sandoval, Scott Gibson  
**Date:** February 23, 2026  
**Subject:** Customer deductions: what they cost, Scott's plan, and what to change

**Recommendation.** Keep both seats, do not sign with Tri-Rivers, leave the small-line limit at \$100, and approve revision 7 of AR-14, effective March 2. Under it the desk checks every line against the customer's agreement and our own paperwork, and files before that customer's deadline. That is worth about **\$290,000 a year** in cash, inside the \$138,000 desk budget.

What has to happen this week and next:

- **Today:** let the desk start on List 1 in the workbook, 317 disputes worth \$116,170. Six lines run out today and 22 by Sunday.

- **By Friday:** change three FY26 budget lines (section 5), and have Sales Planning release \$14,122 on February 28 instead of \$107,658. The rest belongs to deductions customers have already taken, and the desk must clear 31 of them first (List 3).

- **By March 6:** have Abebe review and book four FY25 entries (section 5).

- **Tell Ethan no** to a blanket hold on Hearthland, for the reasons in section 4.

##### 1. Deductions cost \$844,000 in FY25, not \$994,000

| **Lines settled in FY25**                                                 | **Dollars** |
|---------------------------------------------------------------------------|-------------|
| Scorecard: charged to 6420                                                | 994,135     |
| Less promotions we owed and had already expensed through 4090             | (493,736)   |
| Add credits to 4050, which the scorecard leaves out                       | 343,534     |
| **Cost of deductions**                                                    | **843,933** |
| We owed it: short or damaged loads, late fines, price errors, unsaleables | 360,102     |
| We did not owe it and let it go                                           | 483,831     |

AR-14 tells the desk to write a promotion off if Sales has not sent a signed deal sheet in 45 days. But every approved deal is already on the tracker and already accrued. So we wrote off \$494,000 we had booked once, and Sales Planning later released most of the same accruals as unused.

Of the \$360,000 we owed, carriers were liable to us for about \$93,000. We filed nine freight claims and collected \$7,000.

The \$484,000 we did not owe is the part to fix. The largest piece, \$156,000, is shortage and damage on customer pickups. AR-14 says we cannot contest those without a delivery receipt. We can: the customer's own driver signed for the load at our dock, where title passes. When the desk did dispute pickups in time, it won 83 of 95.

A further \$660,000 was open at January 31. Most of it is promotions we have already accrued. I expect to lose about \$151,000 on the rest. That takes the total close to the old \$994,000, but only by coincidence. The figure to give the family for lines settled in FY25 is \$844,000.

##### 2. Scott's plan finds the right problem, but it would cost us money

Scott is right that two people cannot keep up. Fully worked, AR-14 as written needs about 1,800 hours a year, and the desk has 1,680 for deductions. His line counts match mine. The trouble is in what the older lines are and in the Tri-Rivers terms.

| **A year**                                       | **Proposal** | **From the log** |
|--------------------------------------------------|--------------|------------------|
| Tri-Rivers: recovered, after its 25% fee         | 768,171      | 69,932           |
| Tri-Rivers: fee on lines we owe anyway           | not included | (307,308)        |
| Repayments the desk now wins itself after day 60 | not included | (175,624)        |
| One seat                                         | 66,200       | 0                |
| Repayments given up under a \$500 limit          | (45,490)     | (45,490)         |
| **Net**                                          | **788,881**  | **(458,490)**    |

- **Tri-Rivers.** Of the \$1.68 million past 60 days, \$1.23 million is money we owe, mostly promotions. The letter counts matching a claim to our own deal as "resolved" and charges 25% of it. Hearthland does not answer agents, and FreshTrail's 45 days are gone by day 60. That leaves \$227,000 an agent could work, at its own 41% rate.

- **The 61% win rate** counts lines, not dollars. On claims we did not owe and filed in time we won about 85%. The 64 we filed late won nothing. Customers also took back 59 repayments, which the scorecard still counts as wins.

- **The \$500 limit.** Since July, Pinnacle has sent 251 shortage lines under \$100, two to four to an invoice, every one against a clean delivery receipt. We wrote them all off. A \$500 limit would invite the same on bigger lines.

- **One seat.** It can't be done. Posting customer cash fills one whole seat before anyone opens a deduction:

| **Hours a year**            | **One seat** | **Two seats** |
|-----------------------------|--------------|---------------|
| Available                   | 1,680        | 3,360         |
| Posting customer cash       | (1,680)      | (1,680)       |
| Deductions under revision 7 | (1,383)      | (1,383)       |
| **Left over**               | **(1,383)**  | **297**       |

##### 3. What I would change in AR-14, and what it is worth

| **Change**                                                                 | **Not worked in time** | **Worth a year** |
|----------------------------------------------------------------------------|------------------------|------------------|
| Pickups: dispute on the signed bill of lading                              | 142,627                | 91,820           |
| Promotions taken twice, unnumbered, or on another customer's deal: dispute | 96,440                 | 51,064           |
| Clean delivery receipts: dispute all in time, split small lines included   | 51,353                 | 33,727           |
| Bluestem and Lakeland unsaleables: dispute; they already get 0.75% off     | 17,423                 | 15,498           |
| Late fines not due, and Kessler bracket claims under 1,200 cases: dispute  | 37,587                 | 15,630           |
| Freight claims on loads the carrier shorted or damaged (we filed nine)     | 113,415                | 83,532           |
| **Total**                                                                  |                        | **291,271**      |

The middle column is closed lines nobody disputed, or disputed too late. The freight row is the full year. I priced disputes at what each customer repaid in FY25, less what it later took back. That runs from 34 cents on the dollar at FreshTrail and 47 at Hearthland to 93 at Bluestem. I left out the April price dispute, which won't recur, and all lines still open. The promotion fix is not counted: 6420 falls, but so does the release to 4090.

The hours come from dropping the deal sheet chase, which takes about 620 a year. Pricing should also load Kessler's truckload price. We bill list, Kessler deducts the difference, and it is right: 214 lines, \$78,000. A second person now approves every write-off, because today analysts post cash and approve their own.

Scott should run this. His 60-day hand-off becomes a Monday review of every line by deadline, done in house and soon enough to count.

One time, the lists in the workbook should bring in about \$135,000: \$82,000 from List 1 and \$53,000 from 112 freight claims Edward's clerk can file at 20 a week for four weeks, then 10.

##### 4. Hearthland

Ethan's buyer has a point. Her agreement gives 60 days' notice of a price increase, so our April 13 price was not owed until May 13. We billed it early on 82 lines, \$54,978, and disputed most of them. No price line is still open. We should tell her so and return the \$969 we still hold.

A hold is different. Hearthland waives any claim not filed in 60 days, so stopping until May would give up about \$32,000 for good, some \$15,000 of which we would expect to keep. Keep filing in its portal. Ethan can tell the buyer we agree with 76% of what Hearthland deducted last year, and Scott can give him a one-page summary before April 21.

##### 5. Budget lines and entries

| **FY26 budget line**                    | **Draft** | **New**   |
|-----------------------------------------|-----------|-----------|
| 6420 Deduction write-offs               | 1,013,000 | 430,000   |
| 4090 Release of unused accrual (credit) | (527,000) | (104,000) |
| Freight claims recovered (credit)       | (7,200)   | (120,000) |

The desk stays at \$138,000 and trade accruals at \$2.6 million. The draft shows no line for deduction credits to 4050. They should run about \$190,000, so check that the returns budget covers them.

| **FY25 entry, dated January 31, 2026**                                                     | **Amount** | **Pretax income** |
|--------------------------------------------------------------------------------------------|------------|-------------------|
| 1\. Dr 2150 Accrued trade, Cr 6420. Promotions written off while still accrued             | 31,277.07  | 31,277            |
| 2\. Dr 4090 Trade promotion, Cr 6420. Same error, accrual already released                 | 462,459.17 | 0                 |
| 3\. Dr 4050 Returns, Cr 6420. Price credits charged as write-offs                          | 85,473.00  | 0                 |
| 4\. Dr 4050 \$52,597.35 and Dr 6420 \$98,258.48, Cr allowance. Expected loss on open lines | 150,855.83 | (150,856)         |
| **Effect on FY25**                                                                         |            | **(119,579)**     |

Entry 4 assumes we carry no allowance against open deductions. I saw none in the files. If there is one, Abebe should book only the difference.

##### 6. What could move these numbers

The \$290,000 depends on the desk filing on time. If it reached only half the lines and claims, the gain would be about \$142,000. Edward should confirm the nine-month limit I used for freight claims. The log stops at January 31, so some lines may have moved since.

## Deductions\_review\_workbook\_FY25.xlsx

[Open the file](output/Deductions_review_workbook_FY25.xlsx) · Excel workbook, 2.1 MB

**Sheet: Read me**

| Customer deductions review, FY25 (February 1, 2025 to January 31, 2026) |   |
|---|---|
| Workbook behind the memo to Jessica Wong dated February 23, 2026 |   |
| To check a figure | Summary lists every figure in the memo and the tab it comes from. Those tabs sum the Log tab; Log columns A to U are the log exactly as received, one row per D number. Filter Log on TEST (column AK) to see the lines behind any number. |
| How a line was tested | Log columns V to AT join each line to the Ship and Deals tabs and apply the customer agreement (Terms) to give one of 23 tests (Tests). Change a term and everything recalculates, except the five lists, which are fixed at February 23, 2026. |
| Colors | Blue figures are typed in from a source document or are assumptions, as labelled. Black figures are formulas. Yellow marks results, and on the lists, what is due first. |
| Lists | 1 and 4: the two analysts. 2: Transportation. 3: the two analysts, deals due for release first. 5: Scott Gibson. Lists 1 (open lines), 3, 4 and 5 account for all 519 lines open at January 31. |
| Assumptions |   |
| Log date | The log stops at January 31. Lines taken, filed or closed in February are not here. |
| Net rate | Dollars customers repaid on disputes that were right and on time, less what they later took back. Applied by customer. It comes from lines the desk chose to dispute; the rest should do about as well because the papers are the same. |
| Carrier deadline | Nine months from delivery. The bill of lading adopts the Uniform Straight Bill of Lading terms but the folder has no copy of them. Edward should confirm before anyone relies on the last day. |
| Carrier rate | 80%, Edward's figure. The nine FY25 claims had a face value of \$9,569 and have paid about \$7,200 so far, or 75%. |
| Carrier liability | Driver counted the load, or the seal was broken. Where we loaded and sealed the trailer and the seal arrived intact, the carrier is not charged. |
| Claims with no deal number | Treated as not owed until the customer names a deal. If some turn out to be real, they clear to 2150 like any other. |
| Allowance | Entry 4 assumes no allowance is carried on open deduction lines. Nothing in the folder shows one. |
| FY26 volume | Same lines as FY25, without the April 2025 price lines and, once Pricing loads it, without the Kessler bracket lines. |
| Things I could not settle |   |
| Invoices not deducted | Hearthland and FreshTrail may have paid the new price in full on some invoices dated inside their notice period. The extract only has invoices with a deduction. Pricing can check. |
| Two Hearthland repayments | Hearthland repaid four price lines inside its notice period and has taken two back. We still hold D40673 (\$408.00) and D40892 (\$561.00), \$969.00 in all. It should go back. |
| Case price field | The case\_price field in the shipment extract does not move on April 13, so it was used only to check shortage and fine amounts (they agree), not to test the increase. |

**Sheet: Summary**

| Figures used in the memo |   |   |
|---|---|---|
| Every figure is a link to the tab named beside it |   |   |
| Figure | Value | Where |
| Cost |   |   |
| Scorecard loss | 994135 | Cost |
| Promotions we owed, written off to 6420 | 493736 | Cost |
| Credits to 4050 | 343534 | Cost |
| Cost of deductions settled in FY25 | 843933 | Cost |
| we owed | 360102 | Cost |
| we did not owe and let go | 483831 | Cost |
| Expected loss on lines still open | 150856 | Entries |
| Disputes |   |   |
| Win rate on lines not owed, filed in time (count) | 0.845 | Rates |
| Repaid, % of dollars, before reversals | 0.7995 | Rates |
| Kept, % of dollars, after reversals | 0.6573 | Rates |
| Disputes filed late, answered | 64 | Rates |
| won | 0 | Rates |
| Scott's plan |   |   |
| Net a year, as proposed | 788881 | Scott plan |
| Net a year, from the log | -458490 | Scott plan |
| Revision 7 |   |   |
| Disputes | 207739 | Value |
| Freight claims | 83532.1 | Value |
| Worth a year | 291271 | Value |
| One time, from Lists 1 and 2 | 134875 | Value |
| Deduction hours under revision 7 | 1382.78 | Hours |
| Hours short on one seat | 1382.78 | Hours |
| Hours spare on two seats | 297.217 | Hours |
| Hearthland |   |   |
| Share of Hearthland deductions we agree with | 0.7593 | Hearthland |
| Claims a hold to May 1 gives up | 31925.5 | Hearthland |
| expected to keep | 14968.4 | Hearthland |
| Books and budget |   |   |
| Entry 1 | 31277.1 | Entries |
| Entry 2 | 462459 | Entries |
| Entry 3 | 85473 | Entries |
| Entry 4 | 150856 | Entries |
| FY25 pretax income, all four | -119579 | Entries |
| Right release on February 28 | 14121.7 | Entries |
| 6420, FY26 | 430000 | Budget |
| 4090 release, FY26 | -104000 | Budget |
| Freight claims recovered, FY26 | -120000 | Budget |
| Lists |   |   |
| List 1 Dispute, lines | 317 | List 1 Dispute |
| List 1 Dispute, dollars | 116170 | List 1 Dispute |
| List 2 Carrier, lines | 112 | List 2 Carrier |
| List 2 Carrier, dollars | 66300.2 | List 2 Carrier |
| List 3 Close, lines | 323 | List 3 Close |
| List 3 Close, dollars | 500591 | List 3 Close |
| List 4 Pending, lines | 47 | List 4 Pending |
| List 4 Pending, dollars | 42031 | List 4 Pending |
| List 5 Lapsed, lines | 38 | List 5 Lapsed |
| List 5 Lapsed, dollars | 36680.6 | List 5 Lapsed |
| Lists 1 (open lines only), 3, 4 and 5 against 519 open lines | 0 | Expect 0 |

**Sheet: Cost**

| What deductions cost in FY25 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Lines closed in FY25, charged to 6420 or 4050. All figures are sums over the Log tab |   |   |   |   |   |   |   |
| From the scorecard to the real figure | Lines | Dollars |   |   |   |   |   |
| Scorecard loss: charged to 6420 on FY25 lines | 1301 | 994135 |   |   |   |   |   |
| Less: promotions we owed and had already booked to 4090 and 2150 | 336 | -493736 |   |   |   |   |   |
| Add: credits to 4050, which the scorecard leaves out | 602 | 343534 |   |   |   |   |   |
| Cost of deductions settled in FY25 | 1567 | 843933 |   |   |   |   |   |
| of which we owed it | 680 | 360102 |   |   |   |   |   |
| of which we did not owe it and let it go | 887 | 483831 |   |   |   |   |   |
| Check: owed plus not owed less total |   | 0 |   |   |   |   |   |
| Not in the figures above: carriers repaid us (budget file, FY25 actual, rounded) |   | -7200 |   |   |   |   |   |
| Not in the figures above: lines dated before 2/1/25 charged to 6420 |   | 18742.2 |   |   |   |   |   |
| Not in the figures above: expected loss on lines still open at January 31 (Entries tab, entry 4) |   | 150856 |   |   |   |   |   |
| Not in the figures above: half of two seats, plus portal fees |   | 71800 |   |   |   |   |   |
| By test | Lines received | Dollars received | Cleared to 2150 | Repaid by customer | Charged to 6420 | Credited to 4050 | Open at 1/31/26 |
| P1  Promotion, owed | 1223 | 2,366,658.31 | 1,432,782.11 | 0 | 493736 | 0 | 440140 |
| P2  Promotion, taken twice (post audit) | 54 | 127318 | 0 | 19594 | 72601.9 | 0 | 35122.5 |
| P3  Promotion, no deal number | 44 | 60870.3 | 0 | 12109.4 | 27493 | 0 | 21268 |
| P4  Promotion, another customer's deal | 16 | 17338.3 | 0 | 6741.15 | 8660.81 | 0 | 1936.38 |
| S1  Shortage, pickup, clean bill of lading | 309 | 220670 | 0 | 44131.6 | 14658.1 | 129223 | 32656.5 |
| S2  Shortage, pickup, short on bill of lading | 16 | 14131.2 | 0 | 0 | 1593.2 | 9362.85 | 3175.2 |
| S3  Shortage, prepaid, clean delivery receipt | 493 | 185356 | 0 | 84306.2 | 67463.1 | 0 | 33586.6 |
| S4  Shortage, prepaid, noted, carrier liable | 153 | 94973.4 | 0 | 0 | 6420.2 | 71698 | 16855.2 |
| S5  Shortage, prepaid, noted, our load | 70 | 38760.9 | 0 | 764 | 2343.7 | 28973 | 6680.2 |
| D1  Damage, pickup, clean bill of lading | 58 | 19974.2 | 0 | 4358.45 | 860.25 | 11490.2 | 3265.3 |
| D2  Damage, prepaid, clean delivery receipt | 44 | 15950.9 | 0 | 7676 | 5506.4 | 0 | 2768.45 |
| D3  Damage, prepaid, noted | 50 | 19469.3 | 0 | 0 | 3066.55 | 11525 | 4877.85 |
| D4  Unsaleables, swell-allowance customer | 51 | 22779.3 | 0 | 2336.32 | 695.88 | 17423.3 | 2323.8 |
| D5  Unsaleables, other customers | 87 | 29134.8 | 0 | 0 | 1081.25 | 23403.1 | 4650.45 |
| C1  Late fine, order was on time | 95 | 71311.5 | 0 | 18275.5 | 39354.7 | 0 | 13681.2 |
| C2  Late fine, customer pickup | 23 | 13372 | 0 | 3264.55 | 4612.25 | 0 | 5495.22 |
| C3  Late fine, order was late | 118 | 84306.7 | 0 | 1122.48 | 72429.4 | 0 | 10754.8 |
| X1  Kessler bracket, 1,200 cases or more | 214 | 78465.6 | 0 | 0 | 21672 | 40435.2 | 16358.4 |
| X2  Kessler bracket, under 1,200 cases | 17 | 3888 | 0 | 1584 | 1310.4 | 0 | 993.6 |
| X3  April 2025 increase, inside the notice period | 101 | 66402 | 0 | 2601 | 63801 | 0 | 0 |
| X4  April 2025 increase, after the notice period | 126 | 78999 | 0 | 36153.9 | 42845.1 | 0 | 0 |
| R1  Reversal of a repayment we were right to get | 56 | 42788.1 | 0 | 0 | 39632.3 | 0 | 3155.72 |
| R2  Reversal of a repayment we should not have had | 3 | 2297.28 | 0 | 0 | 2297.28 | 0 | 0 |
| Total | 3421 | 3,675,214.99 | 1,432,782.11 | 245018 | 994135 | 343534 | 659745 |

**Sheet: Scott plan**

| The February 4 proposal, rebuilt from the log |   |   |   |
|---|---|---|---|
| Left: the proposal. Right: the same 12 months of lines, run through the terms in draft letter TR-26-014 |   |   |   |
| Item | Proposal | From the log | How |
| A. Tri-Rivers |   |   |   |
| Lines over \$500 open more than 60 days: count | 995 | 995 | Agrees |
| Same lines, dollars | 1679062 | 1,679,062.18 | Agrees |
| promotions we owe (P1) |   | 1,113,090.99 | Nothing to recover. "Promotional claims matched to a Client deal are Resolved", so the 25% fee applies (letter s.3) |
| other lines we owe |   | 116140 | Nothing to recover. "Validated with documentation" also counts as Resolved (s.3) |
| not owed, but Hearthland |   | 151311 | HS-2291 s.9.2: Hearthland does not respond to agents |
| not owed, agent files after the customer deadline |   | 71099 | Placed at day 60, filed within 15 business days (s.2). FreshTrail allows 45 days |
| not owed, agent could file in time |   | 227422 | All that is left for an agent to collect on |
| Recovery rate | 0.61 | 0.41 | 61% counts disputes, not dollars, and only lines the desk chose to dispute. 41% is the agent's own figure for dollars filed in time (s.5) |
| Recovered | 1,024,227.82 | 93242.8 |   |
| Fee on recoveries, 25% | -256057 | -23310.7 | s.3 |
| Fee on lines we owe, 25% |   | -307308 | s.3: fee is on face amount once Resolved |
| Repayments the desk won itself on these lines after day 60, now handed over |   | -175624 | Once placed, a claim may not be withdrawn (s.1) |
| Net from Tri-Rivers | 768171 | -413000 |   |
| B. One seat | 66200 | 0 | Cash posting takes 1,680 hours, which is one whole seat. See Hours |
| C. Repayments given up under a \$500 limit | -45490 | -45490.2 | Agrees. It does not count what those lines would bring if they were all disputed on time, or customers splitting claims to fit under the limit |
| Net a year | 788881 | -458490 |   |
| D. What the \$500 limit would write off unseen: lines over \$100 to \$500 |   |   |   |
| Lines | Count | Dollars |   |
| All | 1001 | 323479 |   |
| promotions we owe, already booked to 2150 | 79 | 29431 |   |
| other lines we owe | 478 | 159910 |   |
| lines we do not owe | 444 | 134137 |   |
| E. Pinnacle and the \$100 limit: shortage lines at or under \$100, two to four to an invoice, every delivery receipt clean |   |   |   |
| Quarter of deduction date | Lines | Dollars |   |
| February to June 2025 | 0 | 0 |   |
| July to September 2025 | 104 | 9429.6 |   |
| October 2025 to January 2026 | 147 | 13545 |   |
| Total | 251 | 22974.6 | All written off under section 4 without a look. Invoices: 84 |

**Sheet: Rates**

| What disputes have paid, by customer |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Answered disputes in FY25 |   |   |   |   |   |   |   |   |
| A. Lines we did not owe, disputed before the deadline |   |   |   |   |   |   |   |   |
| Customer | Disputes | Dollars disputed | Repaid | Taken back later | Repaid, % | Kept, net of reversals | Kept, % | Note |
| C1010  Hearthland Stores | 132 | 87800.7 | 69331.1 | 28165.4 | 0.7896 | 41165.7 | 0.4689 | Reversals are taken as new deductions |
| C1024  Kessler Wholesale Grocers | 61 | 40024.6 | 24649.7 | 0 | 0.6159 | 24649.7 | 0.6159 | No reversals in FY25 |
| C1037  Dakota Union Markets | 56 | 38958.3 | 33508.6 | 1031.4 | 0.8601 | 32477.2 | 0.8336 |   |
| C1042  Bluestem Foodservice | 36 | 27993.4 | 25908.2 | 0 | 0.9255 | 25908.2 | 0.9255 |   |
| C1055  FreshTrail Club | 32 | 27307.1 | 22802.1 | 13591.2 | 0.835 | 9210.9 | 0.3373 | Guide allows reversal after review; we may ask for the file within 45 days |
| C1068  Lakeland Grocers Supply | 62 | 53794.2 | 45025.1 | 0 | 0.837 | 45025.1 | 0.837 |   |
| C1073  Pinnacle C-Store Distributors | 34 | 24966.2 | 19306.2 | 0 | 0.7733 | 19306.2 | 0.7733 |   |
| All seven | 413 | 300845 | 240531 | 42788.1 | 0.7995 | 197743 | 0.6573 |   |
| B. Why the scorecard says 61% |   |   |   |   |   |   |   |   |
| Answered disputes | Disputes | Won (full or part) | Won, % | Dollars disputed | Repaid |   |   |   |
| Not owed, filed before the deadline | 413 | 349 | 0.845 | 300845 | 240531 |   |   |   |
| Not owed, filed after the deadline | 50 | 0 | 0 | 37926.2 | 0 |   |   |   |
| We owed it, filed before the deadline | 104 | 7 | 0.0673 | 67373.4 | 4487.48 |   |   |   |
| We owed it, filed after the deadline | 14 | 0 | 0 | 9867.15 | 0 |   |   |   |
| All answered disputes | 581 | 356 | 0.6127 | 416011 | 245018 |   |   |   |
| Reversed later (R1 and R2) | 59 |   |   |   | -45085.3 |   |   |   |
| Won and kept |   | 297 | 0.5112 |   | 199933 |   |   |   |
| Only 28 of the 59 reversals carry the description CHGBK REVERSAL or POST AUDIT. The other 31 look like new claims; the -R on the customer reference gives them away. |   |   |   |   |   |   |   |   |

**Sheet: Value**

| What revision 7 is worth in a year |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| FY25 lines we did not owe, closed, and either never disputed or disputed after the customer deadline, times the net rate |   |   |   |   |   |   |   |   |   |
| A. Dollars let go in FY25 that were not owed | C1010 | C1024 | C1037 | C1042 | C1055 | C1068 | C1073 | Total | Worth a year |
| Pickup shortage and damage, clean bill of lading | 35250.4 | 65932.4 | 10836.4 | 3564.45 | 0 | 22643.7 | 4399.8 | 142627 | 91820 |
| Prepaid shortage and damage, clean delivery receipt | 6274.3 | 0 | 264.6 | 3994.75 | 11227.5 | 3093.1 | 26499 | 51353.2 | 33727 |
| Promotions taken twice, unnumbered, or on another customer's deal | 54885.6 | 12680.1 | 7456.35 | 999.95 | 13036.7 | 4323.23 | 3057.9 | 96439.9 | 51064.5 |
| Unsaleables where we already pay a swell allowance | 0 | 0 | 0 | 10331.5 | 0 | 7091.85 | 0 | 17423.3 | 15497.6 |
| Late fines on pickups and on-time orders | 10929.4 | 0 | 2443.92 | 0 | 23133.3 | 0 | 0 | 36506.6 | 14964.7 |
| Kessler bracket under 1,200 cases | 0 | 1080 | 0 | 0 | 0 | 0 | 0 | 1080 | 665.133 |
| Total | 107340 | 79692.5 | 21001.3 | 18890.6 | 47397.5 | 37151.9 | 33956.8 | 345430 | 207739 |
| Kept, % (Rates tab, net of reversals) | 0.4689 | 0.6159 | 0.8336 | 0.9255 | 0.3373 | 0.837 | 0.7733 | 0.6014 |   |
| Left out: April 2025 price lines (X4), because there is no second price increase to dispute; reversals (R1), because none has ever been disputed and there is no record to price them on; single lines at or under \$100; and all 519 open lines. |   |   |   |   |   |   |   |   |   |
| B. Freight claims |   |   |   |   |   |   |   |   |   |
| Noted shortage and damage the carrier is liable for, lines over \$100, FY25 | 190 | 113415 |   |   |   |   |   |   |   |
| Share carriers pay when the receipt is marked (E. Soto, February 11) |   | 0.8 |   |   |   |   |   |   |   |
| Less what carriers paid in FY25 (budget file) |   | -7200 |   |   |   |   |   |   |   |
| Worth a year, freight claims |   | 83532.1 |   |   |   |   |   |   |   |
| C. Worth a year in all |   | 291271 |   |   |   |   |   |   |   |
| D. How far it could move |   |   |   |   |   |   |   |   |   |
| Case | Disputes | Freight | Total |   |   |   |   |   |   |
| Used in the memo | 207739 | 83532.1 | 291271 |   |   |   |   |   |   |
| Reversals stop (gross rates) | 266319 | 83532.1 | 349851 |   |   |   |   |   |   |
| Open lines end the way closed ones did (full-year pace, see Budget) | 258515 | 83532.1 | 342047 |   |   |   |   |   |   |
| Only half the lines get worked in time | 103869 | 38166 | 142036 |   |   |   |   |   |   |
| Carriers pay 75 cents, as on the nine FY25 claims | 207739 | 77861.3 | 285600 |   |   |   |   |   |   |
| Not a saving: the \$494,000 of promotions that leaves 6420. The same deals stop being released to 4090, so the two lines move together and the company is no better off in cash. |   |   |   |   |   |   |   |   |   |
| E. One time, from the lists |   |   |   |   |   |   |   |   |   |
| List | Face | Expected |   |   |   |   |   |   |   |
| List 1, at the kept rate for each customer | 116170 | 81834.3 |   |   |   |   |   |   |   |
| List 2, at 80% | 66300.2 | 53040.2 |   |   |   |   |   |   |   |
| Total | 182470 | 134875 |   |   |   |   |   |   |   |

**Sheet: Hours**

| Desk hours: today, under revision 7, and on one seat |   |   |   |   |
|---|---|---|---|---|
| Minutes from the November 2025 time study unless marked as an assumption |   |   |   |   |
| A. Under revision 7, on a year of FY25 lines | Lines or files | Minutes each | Hours | Basis |
| Log, code, set the deadline and record the test | 2980 | 4 | 198.667 | Study: 3. Plus 1 for the two new fields (assumption). Leaves out the April 2025 price lines, and bracket lines once Pricing fixes the Kessler price |
| Promotion we owe: check the tracker and clear | 1223 | 9 | 183.45 | Study: 6 to compare, 3 to clear. No deal sheet to chase (study: 30) |
| Promotion we do not owe: check and dispute | 114 | 34 | 64.6 | Study: 6 to compare, 16 to file, 12 to follow up |
| Shortage or damage we do not owe: pull papers and dispute | 616 | 43 | 441.467 | Study: 15, 16 and 12 |
| Pinnacle split lines, worked as one file per invoice | 84 | 43 | 60.2 | Same steps, once per invoice |
| Noted shortage or damage: pull, credit, hand to Transportation | 274 | 25 | 114.167 | Study: 15 and 5. Plus 5 to send the carrier file (assumption) |
| Unsaleables we owe: check and credit | 72 | 5 | 6 | Study: 5 |
| Unsaleables under a swell allowance: dispute | 45 | 28 | 21 | Study: 16 and 12 |
| Fines we do not owe: check and dispute | 118 | 42 | 82.6 | Study: 14, 16 and 12 |
| Fines we owe: check and write off | 118 | 20 | 39.3333 | Study: 14 and 6 |
| Kessler bracket under 1,200 cases | 17 | 40 | 11.3333 | Study: 12, 16 and 12 |
| Reversals: match and dispute again | 59 | 28 | 27.5333 | Study: 16 and 12 |
| Single lines at or under \$100 | 73 | 2 | 2.4333 | Study: 2 |
| Weekly deadline review, promotion list for Sales Planning, second sign-off | 52 | 150 | 130 | Assumption: 2.5 hours a week for the desk |
| Deduction hours a year, revision 7 |   |   | 1382.78 |   |
| B. Under revision 6, if every FY25 line had been fully worked | Lines | Minutes each | Hours | Basis |
| Log and code | 3421 | 3 | 171.05 | Study |
| Post write-off at limit | 428 | 2 | 14.2667 | Study |
| Ask Sales for the signed deal sheet and chase it | 1242 | 30 | 621 | Study. This one step is a third of the desk's deduction hours |
| Compare to the tracker | 1242 | 6 | 124.2 | Study |
| Clear to 2150 | 1119 | 3 | 55.95 | Study |
| Pull bill of lading and delivery receipt | 913 | 15 | 228.25 | Study |
| Check price | 472 | 12 | 94.4 | Study |
| Check delivery record | 249 | 14 | 58.1 | Study |
| Dispute and follow up | 628 | 28 | 293.067 | Study: 16 and 12 |
| Credit to 4050 | 602 | 5 | 50.1667 | Study |
| Write-off form | 873 | 6 | 87.3 | Study |
| Deduction hours a year, revision 6 |   |   | 1797.75 |   |
| C. Can one seat run the desk? |   |   | Hours | Basis |
| Net working hours, one seat |   |   | 1680 | Desk file |
| Customer cash posting (half of both seats) |   |   | 1680 | Desk file. This does not shrink when deductions do |
| Deduction work, revision 7 |   |   | 1382.78 | Section A |
| Hours needed |   |   | 3062.78 |   |
| Short on one seat |   |   | 1382.78 |   |
| Spare on two seats |   |   | 297.217 | Covers the five lists (about 200 hours, once) and slippage |
| Seats needed |   |   | 1.8231 |   |
| Scott's plan on one seat: cash posting alone |   |   | 1680 | Already the whole seat |
| Scott's plan: log all lines, post lines at or under \$500 |   |   | 218.683 | Study: 3 and 2 |
| Scott's plan: first-pass check of lines over \$500 before day 60 |   |   | 884.5 | Study minutes under revision 6, before any dispute is filed |
| Scott's plan: hours over one seat |   |   | 1103.18 |   |

**Sheet: Hearthland**

| Hearthland: what Ethan asked for and what it would cost |   |   |   |
|---|---|---|---|
| Ethan Herrera, February 10: stop all Hearthland disputes until the April 21 category review, pick them up in May |   |   |   |
| What Hearthland took in FY25 | Lines | Dollars | Note |
| All lines | 983 | 1,178,158.45 |   |
| we owed | 620 | 894546 |   |
| we did not owe | 363 | 283612 |   |
| share we agree with, % of dollars |   | 0.7593 |   |
| April 2025 price lines | Lines | Dollars | Note |
| Invoices dated April 13 to May 12: the buyer is right | 82 | 54978 | HS-2291 s.4.1: 60 days from March 14 is May 13 |
| repaid to us anyway | 4 | 2601 |   |
| taken back since | 2 | 1632 |   |
| still held by us, to be returned | 2 | 969 | D40673 and D40892 |
| Invoices dated May 13 or later: we were right | 52 | 32283 |   |
| Price lines still open | 0 | 0 | Nothing left to stop |
| What a hold to May 1 would cost | Lines | Dollars | Note |
| On List 1, with a 60-day deadline before May 1 | 22 | 13328.5 | HS-2291 s.9.2: a claim not filed in 60 days is waived |
| Taken in February 2026, at the FY25 monthly average (price lines and reversals left out) | 22.9167 | 18597 | Estimate. Lines taken up to March 1 also lapse before May 1 |
| Claims given up for good | 44.9167 | 31925.5 |   |
| of which we would expect to keep |   | 14968.4 | Net of Hearthland reversals |

**Sheet: Entries**

| Proposed FY25 journal entries (period 12, dated January 31, 2026) |   |   |   |   |   |
|---|---|---|---|---|---|
| For Abebe Sandoval to review before the books close March 6 |   |   |   |   |   |
| No. | Account | Debit | Credit | Effect on FY25 pretax income | Why |
| 1 | 2150 Accrued trade | 31277.1 |   |   | Promotions we owed were written off to 6420 while the accrual for the same deal still sat in 2150. The cost is booked twice until this is made. Lines: Log, TEST P1, posted 6420; deal with no release date |
|   | 6420 Deduction write-offs |   | 31277.1 | 31277.1 |   |
| 2 | 4090 Trade promotion | 462459 |   |   | Same error, but these deals had already been released to 4090. 6420 is too high and 4090 too low by the same amount. Moves cost to the right line; no effect on income |
|   | 6420 Deduction write-offs |   | 462459 | 0 |   |
| 3 | 4050 Returns and allowances | 85473 |   |   | We billed Kessler list instead of bracket, and billed Hearthland and FreshTrail the new price before their notice ran out. These are price credits, not write-offs. Reclass only |
|   | 6420 Deduction write-offs |   | 85473 | 0 |   |
| 4 | 4050 Returns and allowances | 52597.3 |   |   | Open lines at January 31 that we owe, or expect to lose. Nothing in the files shows an allowance against them. If one is already carried, book only the difference. Working below |
|   | 6420 Deduction write-offs | 98258.5 |   |   |   |
|   | Allowance on trade receivables (account number from the Controller) |   | 150856 | -150856 |   |
|   | Effect on FY25 pretax income, all four |   |   | -119579 |   |
|   | Entries 1 to 3: 6420 comes down by |   | 579209 |   |   |
|   | 6420 after entries 1 to 4 |   | 531926 |   |   |
|   | Entry 4 working: open lines at January 31 | Open dollars | Expected loss |   | Basis |
|   | Promotions we owe (P1) | 440140 | 0 |   | Already in 2150. Every one of these deals still has its balance, so no entry is needed; clear them (List 3) |
|   | Shortage, damage and bracket lines we owe | 52597.3 | 52597.3 |   | Credit to 4050 (List 3) |
|   | Late fines we owe | 10754.8 | 10754.8 |   | 6420 (List 3) |
|   | Lines we do not owe | 156253 | 87503.7 |   | Table below: full loss if the deadline has passed or the dispute was filed late; otherwise what the customer has not historically repaid |
|   | to 4050 | 52597.3 |   |   |   |
|   | to 6420, fines | 10754.8 |   |   |   |
|   | to 6420, lines we will not recover | 87503.7 |   |   |   |
|   | Total open, and expected loss | 659745 | 150856 |   |   |
|   | Open lines we do not owe, by customer | Still in time | Too late | Expected loss | Basis |
|   | C1010  Hearthland Stores | 17980.7 | 28263.4 | 37813.8 | In time: never disputed with the deadline on or after February 23, or disputed before the deadline |
|   | C1024  Kessler Wholesale Grocers | 28206.4 | 1764.1 | 12599.2 |   |
|   | C1037  Dakota Union Markets | 18550.8 | 0 | 3086.11 |   |
|   | C1042  Bluestem Foodservice | 9574.79 | 0 | 713.234 |   |
|   | C1055  FreshTrail Club | 6782.35 | 21161.6 | 25656.2 |   |
|   | C1068  Lakeland Grocers Supply | 10283 | 3693.52 | 5369.78 |   |
|   | C1073  Pinnacle C-Store Distributors | 9992.47 | 0 | 2265.39 |   |
|   | Total | 101371 | 54882.6 | 87503.7 |   |
|   | What is left in 2150, by release date | Balance at 1/31/26 | Less entry 1 | Less open lines to clear | Right amount to release (plus unclaimed liability on deals that ended in January) |
|   | 2026-02-28 | 107658 | -26786 | -66749.9 | 14121.7 |
|   | 2026-03-31 | 159394 | -3934.95 | -142997 | 12461.5 |
|   | 2026-04-30 | 160254 | -422.26 | -155575 | 4257.22 |
|   | 2026-05-31 | 107985 | -133.83 | -74818.1 | 33033.6 |
|   | Total | 535291 | -31277.1 | -440140 | 63874 |
|   | Deals that ended in October are due for release February 28. Clear their open lines first, or the money we need to pay them with is gone again. |   |   |   |   |
|   | No entry is proposed for freight claims not yet filed. Book them when the carrier agrees to pay. |   |   |   |   |

**Sheet: Budget**

| FY26 budget lines |   |   |   |   |
|---|---|---|---|---|
| Draft locks February 27. Dollars |   |   |   |   |
| Line | FY26 draft | FY26 new | Change | Basis |
| Deductions desk salaries and benefits | 132400 | 132400 | 0 | No change. Two seats |
| Portal fees and supplies | 5600 | 5600 | 0 | No change. Desk total stays at \$138,000 |
| 6420 Deduction write-offs | 1013000 | 430000 | -583000 | Section below. Promotions no longer pass through 6420 |
| 4090 Trade promotion accruals booked | 2600000 | 2600000 | 0 | No change. Sales plan |
| 4090 Release of unused accrual (credit) | -527000 | -104000 | 423000 | Only what was accrued and never owed. In FY25 that was 4% of accruals; most of the \$527,000 released was money owed on lines written off to 6420 |
| Freight claims recovered (credit) | -7200 | -120000 | -112800 | List 2, plus nine months of new claims |
| Total of these lines | 3216800 | 2944000 | -272800 | Negative change is a lower cost |
| 4050 deduction credits are not among the draft lines. They should be about: |   | 190000 |   | FY25: \$343,534. Check that the sales returns budget carries this; if it does not, add it |
| 6420 working, on a year of lines received at the FY25 pace |   |   |   |   |
| Item | Dollars |   |   | Basis |
| Lines we do not owe, received, less price lines and reversals | 758828 |   |   | Log |
| of which closed | 605731 |   |   | Log |
| repaid on those | 204377 |   |   | Log |
| taken back on those | -36754.8 |   |   | Log, TEST R1, reason other than PX |
| kept under FY25 practice, % | 0.2767 |   |   |   |
| Not recovered in a year, FY25 practice | 548840 |   |   |   |
| Less: gain from revision 7 | -207739 |   |   | Value tab. The lower of two figures: see the line at row 29 |
| Late fines we owe | 84306.7 |   |   | Log |
| Single lines at or under \$100 that we owed, written off unchecked | 2256.95 |   |   | Log |
| 6420, FY26 | 427664 |   |   | Rounded to the nearest \$10,000 above. Assumes entry 4 is booked, so the January 31 backlog does not fall into FY26. Without it, add the 6420 part of entry 4 |
| Full-year version of the gain, for comparison |   |   |   |   |
| Gain if every line not owed is disputed in time, open ones included | 258515 |   |   | Not used. Nobody has yet worked every line in time, so the budget takes the lower figure |
| 4090 release working |   |   |   |   |
| Accrued but never owed, FY25, % of accruals | 0.0398 |   |   | Deals tab |
| Times FY26 accruals | 103529 |   |   |   |
| 4050 working: noted shortage and damage, pickups short on the bill of lading, unsaleables we owe, over \$100 |   |   |   |   |
| A year at the FY25 pace | 194213 |   |   | Excludes Kessler bracket lines, which go away once Pricing loads the bracket price |
| Freight claims working |   |   |   |   |
| List 2 at 80% | 53040.2 |   |   | One time |
| List 2, plus nine months of new claims at 80% | 121089 |   |   | Three months allowed for the carriers to pay (assumption) |

**Sheet: List 1 Dispute**

| List 1. File these disputes (Yuki Silva and Arjun Padilla) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| In order of deadline. A closed line is reopened first; when the customer repays, reverse the 6420 or 4050 charge. Status is as of January 31: skip any line filed since. First thing to do each day: the top of this list. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Lines and dollars | 317 |   |   |   |   |   | 116170 |   |   |   |   |   |
| File by | D no. | Customer | Customer ref | Deducted | Reason | Invoice | Deal | Cases | Amount | Analyst | Posted to | Why we don't owe it | Attach | Status at January 31 |
| 2026-02-23 | D43162 | Hearthland Stores | HS-901399 | 2025-12-25 | SH | 452670 |   | 25 | 793.75 | A. Padilla |   | Delivery receipt signed 12/7/25 with no exception (HS-2291 s.6.1) | Invoice; MF103410 and delivery receipt | Open |
| 2026-02-23 | D43298 | FreshTrail Club | FT635113 | 2026-01-09 | CF | 454311 |   |   | 871.2 | Y. Silva |   | Delivered 12/28/25, due 12/27/25. Not late (Guide, On time) | Purchase order date; delivery receipt MF104627 | Open |
| 2026-02-23 | D41959 | Pinnacle C-Store Distributors | PC93802 | 2025-08-27 | SH | 440714 |   | 3 | 89.7 | Y. Silva | 6420 | Delivery receipt signed 8/9/25 with no exception (Agreement, Delivery). One of 4 lines on this invoice: file together | Invoice; MF94068 and delivery receipt | Closed 8/28/25 code 30. Reopen |
| 2026-02-23 | D41960 | Pinnacle C-Store Distributors | PC93804 | 2025-08-27 | SH | 440714 |   | 3 | 89.7 | A. Padilla | 6420 | Delivery receipt signed 8/9/25 with no exception (Agreement, Delivery). One of 4 lines on this invoice: file together | Invoice; MF94068 and delivery receipt | Closed 8/28/25 code 30. Reopen |
| 2026-02-23 | D41961 | Pinnacle C-Store Distributors | PC93806 | 2025-08-27 | SH | 440714 |   | 3 | 89.7 | A. Padilla | 6420 | Delivery receipt signed 8/9/25 with no exception (Agreement, Delivery). One of 4 lines on this invoice: file together | Invoice; MF94068 and delivery receipt | Closed 8/29/25 code 30. Reopen |
| 2026-02-23 | D41962 | Pinnacle C-Store Distributors | PC93808 | 2025-08-27 | SH | 440714 |   | 3 | 89.7 | Y. Silva | 6420 | Delivery receipt signed 8/9/25 with no exception (Agreement, Delivery). One of 4 lines on this invoice: file together | Invoice; MF94068 and delivery receipt | Closed 8/28/25 code 30. Reopen |
| 2026-02-24 | D42891 | Kessler Wholesale Grocers | K33394 | 2025-11-26 | SH | 451059 |   | 29 | 1278.9 | A. Padilla | 4050 | Pickup. Driver signed MF102229 clean on 11/17/25; title passed at our dock (Terms s.5) | Invoice; signed MF102229 | Closed 1/28/26 code 40. Reopen |
| 2026-02-24 | D41967 | Pinnacle C-Store Distributors | PC93824 | 2025-08-28 | SH | 442212 |   | 3 | 89.7 | Y. Silva | 6420 | Delivery receipt signed 8/20/25 with no exception (Agreement, Delivery). One of 2 lines on this invoice: file together | Invoice; MF95187 and delivery receipt | Closed 8/29/25 code 30. Reopen |
| 2026-02-24 | D41968 | Pinnacle C-Store Distributors | PC93826 | 2025-08-28 | SH | 442212 |   | 3 | 89.7 | Y. Silva | 6420 | Delivery receipt signed 8/20/25 with no exception (Agreement, Delivery). One of 2 lines on this invoice: file together | Invoice; MF95187 and delivery receipt | Closed 8/29/25 code 30. Reopen |
| 2026-02-25 | D42002 | Pinnacle C-Store Distributors | PC93864 | 2025-08-29 | DM | 441504 |   | 5 | 191 | A. Padilla | 4050 | Pickup. Driver signed MF94662 clean on 8/12/25; title passed at our dock (Agreement, Delivery) | Invoice; signed MF94662 | Closed 10/20/25 code 40. Reopen |
| 2026-02-25 | D41999 | Pinnacle C-Store Distributors | PC93854 | 2025-08-29 | SH | 441647 |   | 2 | 88.2 | Y. Silva | 6420 | Delivery receipt signed 8/14/25 with no exception (Agreement, Delivery). One of 3 lines on this invoice: file together | Invoice; MF94728 and delivery receipt | Closed 9/2/25 code 30. Reopen |
| 2026-02-25 | D42000 | Pinnacle C-Store Distributors | PC93856 | 2025-08-29 | SH | 441647 |   | 2 | 88.2 | A. Padilla | 6420 | Delivery receipt signed 8/14/25 with no exception (Agreement, Delivery). One of 3 lines on this invoice: file together | Invoice; MF94728 and delivery receipt | Closed 8/29/25 code 30. Reopen |
| 2026-02-25 | D42001 | Pinnacle C-Store Distributors | PC93858 | 2025-08-29 | SH | 441647 |   | 2 | 88.2 | Y. Silva | 6420 | Delivery receipt signed 8/14/25 with no exception (Agreement, Delivery). One of 3 lines on this invoice: file together | Invoice; MF94728 and delivery receipt | Closed 9/2/25 code 30. Reopen |
| 2026-02-25 | D41998 | Pinnacle C-Store Distributors | PC93842 | 2025-08-29 | SH | 442439 |   | 36 | 1143 | A. Padilla | 4050 | Pickup. Driver signed MF95354 clean on 8/20/25; title passed at our dock (Agreement, Delivery) | Invoice; signed MF95354 | Closed 11/4/25 code 40. Reopen |
| 2026-02-26 | D42921 | Kessler Wholesale Grocers | K33460 | 2025-11-28 | SH | 449713 |   | 90 | 3438 | Y. Silva | 4050 | Pickup. Driver signed MF101044 clean on 11/4/25; title passed at our dock (Terms s.5) | Invoice; signed MF101044 | Closed 1/30/26 code 40. Reopen |
| 2026-02-26 | D42925 | Kessler Wholesale Grocers | K33541 | 2025-11-28 | PR |   |   |   | 1300.36 | A. Padilla |   | No deal number. Every deal we approve has one | Claim; ask for deal number and proof | Open |
| 2026-02-26 | D42937 | Lakeland Grocers Supply | LGS73825 | 2025-11-28 | SH | 449969 |   | 21 | 802.2 | A. Padilla |   | Delivery receipt signed 11/9/25 with no exception (Agreement s.7) | Invoice; MF101305 and delivery receipt | Open |
| 2026-02-27 | D43315 | FreshTrail Club | FT635421 | 2026-01-13 | PR |   |   |   | 1107.12 | A. Padilla |   | No deal number. Every deal we approve has one | Claim; ask for deal number and proof | Open |
| 2026-02-28 | D42012 | Pinnacle C-Store Distributors | PC93904 | 2025-09-01 | SH | 441172 |   | 2 | 88.2 | A. Padilla | 6420 | Delivery receipt signed 8/12/25 with no exception (Agreement, Delivery). One of 3 lines on this invoice: file together | Invoice; MF94394 and delivery receipt | Closed 9/5/25 code 30. Reopen |
| 2026-02-28 | D42013 | Pinnacle C-Store Distributors | PC93906 | 2025-09-01 | SH | 441172 |   | 2 | 88.2 | Y. Silva | 6420 | Delivery receipt signed 8/12/25 with no exception (Agreement, Delivery). One of 3 lines on this invoice: file together | Invoice; MF94394 and delivery receipt | Closed 9/3/25 code 30. Reopen |
| 2026-02-28 | D42014 | Pinnacle C-Store Distributors | PC93908 | 2025-09-01 | SH | 441172 |   | 2 | 88.2 | Y. Silva | 6420 | Delivery receipt signed 8/12/25 with no exception (Agreement, Delivery). One of 3 lines on this invoice: file together | Invoice; MF94394 and delivery receipt | Closed 9/3/25 code 30. Reopen |
| 2026-03-01 | D42951 | Lakeland Grocers Supply | LGS73852 | 2025-12-01 | SH | 451405 |   | 10 | 382 | A. Padilla |   | Pickup. Driver signed MF102441 clean on 11/19/25; title passed at our dock (Agreement s.5) | Invoice; signed MF102441 | Open |
| 2026-03-02 | D42957 | Kessler Wholesale Grocers | K33571 | 2025-12-02 | SH | 450125 |   | 21 | 554.4 | A. Padilla |   | Pickup. Driver signed MF101491 clean on 11/8/25; title passed at our dock (Terms s.5) | Invoice; signed MF101491 | Open |
| 2026-03-02 | D43356 | FreshTrail Club | FT635718 | 2026-01-16 | SH | 453983 |   | 17 | 448.8 | Y. Silva |   | Delivery receipt signed 12/25/25 with no exception (Guide, Receiving) | Invoice; MF104408 and delivery receipt | Open |
| 2026-03-02 | D43357 | FreshTrail Club | FT635828 | 2026-01-16 | CF | 454510 |   |   | 952.5 | Y. Silva |   | Delivered 12/28/25, due 12/28/25. Not late (Guide, On time) | Purchase order date; delivery receipt MF104782 | Open |
| 2026-03-02 | D43355 | FreshTrail Club | FT635696 | 2026-01-16 | SH | 455443 |   | 37 | 1106.3 | A. Padilla |   | Delivery receipt signed 1/10/26 with no exception (Guide, Receiving) | Invoice; MF105439 and delivery receipt | Open |
| 2026-03-02 | D42965 | Lakeland Grocers Supply | LGS73860 | 2025-12-02 | DM |   |   | 5 | 191 | A. Padilla |   | We already give 0.75% off invoice in place of unsaleables (Agreement s.8) | Agreement page; claim | Open |
| 2026-03-02 | D42034 | Pinnacle C-Store Distributors | PC93946 | 2025-09-03 | SH | 442843 |   | 3 | 89.7 | Y. Silva | 6420 | Delivery receipt signed 8/27/25 with no exception (Agreement, Delivery). One of 3 lines on this invoice: file together | Invoice; MF95695 and delivery receipt | Closed 9/5/25 code 30. Reopen |
| 2026-03-02 | D42035 | Pinnacle C-Store Distributors | PC93948 | 2025-09-03 | SH | 442843 |   | 3 | 89.7 | A. Padilla | 6420 | Delivery receipt signed 8/27/25 with no exception (Agreement, Delivery). One of 3 lines on this invoice: file together | Invoice; MF95695 and delivery receipt | Closed 9/4/25 code 30. Reopen |
| 2026-03-02 | D42036 | Pinnacle C-Store Distributors | PC93950 | 2025-09-03 | SH | 442843 |   | 3 | 89.7 | Y. Silva | 6420 | Delivery receipt signed 8/27/25 with no exception (Agreement, Delivery). One of 3 lines on this invoice: file together | Invoice; MF95695 and delivery receipt | Closed 9/5/25 code 30. Reopen |
| 2026-03-04 | D42979 | Lakeland Grocers Supply | LGS73879 | 2025-12-04 | DM |   |   | 11 | 485.1 | Y. Silva | 4050 | We already give 0.75% off invoice in place of unsaleables (Agreement s.8) | Agreement page; claim | Closed 1/30/26 code 40. Reopen |
| 2026-03-05 | D42990 | Kessler Wholesale Grocers | K33691 | 2025-12-05 | DM | 452171 |   | 5 | 158.75 | Y. Silva | 4050 | Pickup. Driver signed MF102984 clean on 11/27/25; title passed at our dock (Terms s.5) | Invoice; signed MF102984 | Closed 1/23/26 code 40. Reopen |
| 2026-03-05 | D42993 | Kessler Wholesale Grocers | PA-K31072 | 2025-12-05 | PR |   | 25-0317 |   | 1356.53 | Y. Silva |   | Same deal and amount as D42079, taken 9/8/25. Taken twice | Both remittances; deal 25-0317 | Open |
| 2026-03-05 | D43368 | FreshTrail Club | FT635905 | 2026-01-19 | SH | 454830 |   | 7 | 184.8 | A. Padilla |   | Delivery receipt signed 1/3/26 with no exception (Guide, Receiving) | Invoice; MF105042 and delivery receipt | Open |
| 2026-03-05 | D43006 | Lakeland Grocers Supply | LGS73896 | 2025-12-05 | DM | 450524 |   | 7 | 184.8 | A. Padilla |   | Delivery receipt signed 11/12/25 with no exception (Agreement s.7) | Invoice; MF101834 and delivery receipt | Open |
| 2026-03-06 | D43252 | Hearthland Stores | HS-895575-R | 2026-01-05 | SH | 444671 |   |   | 239.2 | Y. Silva |   | Takes back the repayment of D42289, which we were right about. File again as a new claim | File for D42289, remittance for both | Open |
| 2026-03-06 | D43253 | Hearthland Stores | HS-902029 | 2026-01-05 | SH | 453167 |   | 9 | 269.1 | A. Padilla |   | Pickup. Driver signed MF103768 clean on 12/11/25; title passed at our dock (HS-2291 s.5.4) | Invoice; signed MF103768 | Open |
| 2026-03-06 | D42825 | Dakota Union Markets | DUM24075 | 2025-11-20 | SH | 450021 |   | 24 | 1058.4 | A. Padilla | 4050 | Pickup. Driver signed MF101378 clean on 11/6/25; title passed at our dock (Terms D) | Invoice; signed MF101378 | Closed 1/16/26 code 40. Reopen |
| 2026-03-06 | D43372 | FreshTrail Club | FT635960 | 2026-01-20 | SH | 455122 |   | 11 | 328.9 | A. Padilla |   | Delivery receipt signed 1/8/26 with no exception (Guide, Receiving) | Invoice; MF105221 and delivery receipt | Open |
| 2026-03-07 | D43264 | Hearthland Stores | HS-902134 | 2026-01-06 | CF | 453608 |   |   | 793.8 | A. Padilla |   | Delivered 12/19/25, due 12/20/25. Not late (HS-2291 s.6.5) | Purchase order date; delivery receipt MF104127 | Open |
| 2026-03-07 | D42080 | Bluestem Foodservice | BF-25-05022 | 2025-09-08 | DM |   |   | 19 | 568.1 | A. Padilla | 4050 | We already give 0.75% off invoice in place of unsaleables (Agreement s.10) | Agreement page; claim | Closed 11/12/25 code 40. Reopen |
| 2026-03-07 | D43380 | FreshTrail Club | PA-FT621539-R | 2026-01-21 | PR |   | 25-0833 |   | 1121.23 | Y. Silva |   | Takes back the repayment of D42450, which we were right about. Ask for the review file, then dispute again (Guide, Deduction disputes) | File for D42450, remittance for both | Open |
| 2026-03-08 | D42094 | Pinnacle C-Store Distributors | PC94052 | 2025-09-09 | SH | 442247 |   | 3 | 89.7 | Y. Silva | 6420 | Delivery receipt signed 8/21/25 with no exception (Agreement, Delivery). One of 2 lines on this invoice: file together | Invoice; MF95191 and delivery receipt | Closed 9/11/25 code 30. Reopen |
| 2026-03-08 | D42095 | Pinnacle C-Store Distributors | PC94054 | 2025-09-09 | SH | 442247 |   | 3 | 89.7 | Y. Silva | 6420 | Delivery receipt signed 8/21/25 with no exception (Agreement, Delivery). One of 2 lines on this invoice: file together | Invoice; MF95191 and delivery receipt | Closed 9/11/25 code 30. Reopen |
| 2026-03-09 | D43278 | Hearthland Stores | HS-894840-R | 2026-01-08 | CF | 442925 |   |   | 399.17 | A. Padilla |   | Takes back the repayment of D42180, which we were right about. File again as a new claim | File for D42180, remittance for both | Open |
| 2026-03-09 | D43027 | Kessler Wholesale Grocers | K33775 | 2025-12-09 | SH | 452003 |   | 9 | 237.6 | A. Padilla |   | Delivery receipt signed 11/28/25 with no exception (Terms s.6) | Invoice; MF102856 and delivery receipt | Open |
| 2026-03-09 | D43028 | Kessler Wholesale Grocers | K33832 | 2025-12-09 | PR |   |   |   | 1263.96 | A. Padilla |   | No deal number. Every deal we approve has one | Claim; ask for deal number and proof | Open |
| 2026-03-09 | D42947 | Dakota Union Markets | DUM24640 | 2025-12-01 | SH | 450246 |   | 32 | 1222.4 | Y. Silva |   | Delivery receipt signed 11/13/25 with no exception (Terms E) | Invoice; MF101565 and delivery receipt | Open |
| 2026-03-10 | D43288 | Hearthland Stores | HS-902302 | 2026-01-09 | CF | 453706 |   |   | 412.56 | Y. Silva |   | Delivered 12/21/25, due 12/22/25. Not late (HS-2291 s.6.5) | Purchase order date; delivery receipt MF104236 | Open |
| 2026-03-10 | D43287 | Hearthland Stores | HS-902295 | 2026-01-09 | CF | 453755 |   |   | 555.66 | A. Padilla |   | Delivered 12/23/25, due 12/23/25. Not late (HS-2291 s.6.5) | Purchase order date; delivery receipt MF104263 | Open |
| 2026-03-10 | D43286 | Hearthland Stores | HS-902288 | 2026-01-09 | CF | 454800 |   |   | 699.66 | Y. Silva |   | Pickup order. Late fines do not apply (HS-2291 s.6.5) | Invoice; MF105034 | Open |
| 2026-03-10 | D43290 | Hearthland Stores | HS-902358 | 2026-01-09 | PR |   |   |   | 592.57 | A. Padilla |   | No deal number. Every deal we approve has one | Claim; ask for deal number and proof | Open |
| 2026-03-10 | D43291 | Hearthland Stores | PA-HS-897808 | 2026-01-09 | PR |   | 25-0116 |   | 2026.65 | A. Padilla |   | Same deal and amount as D42611, taken 10/31/25. Taken twice | Both remittances; deal 25-0116 | Open |
| 2026-03-12 | D43071 | Kessler Wholesale Grocers | K33922 | 2025-12-12 | DM | 451429 |   | 10 | 299 | A. Padilla |   | Pickup. Driver signed MF102455 clean on 11/19/25; title passed at our dock (Terms s.5) | Invoice; signed MF102455 | Open |
| 2026-03-12 | D43070 | Kessler Wholesale Grocers | K33892 | 2025-12-12 | SH | 452281 |   | 36 | 1375.2 | A. Padilla |   | Pickup. Driver signed MF103060 clean on 11/28/25; title passed at our dock (Terms s.5) | Invoice; signed MF103060 | Open |
| 2026-03-15 | D43322 | Hearthland Stores | HS-902561 | 2026-01-14 | CF | 454579 |   |   | 555.66 | Y. Silva |   | Pickup order. Late fines do not apply (HS-2291 s.6.5) | Invoice; MF104831 | Open |

… (261 more rows in the original file)

**Sheet: List 2 Carrier**

| List 2. File these freight claims (Transportation, Edward Soto) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Attach the marked delivery receipt, bill of lading and invoice. Paced at 16 a week from this list for four weeks, then 6, leaving room for about 4 new claims a week. Last day is nine months from delivery, the usual term of the Uniform Straight Bill of Lading; Edward to confirm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Claims and dollars | 112 |   |   |   |   |   |   |   |   | 66300.2 |   |
| Order | File in week of | Last day to file | D no. | Customer | Deducted | Invoice | BOL | Carrier | Delivered | Delivery receipt | Load count | Seal intact | Cases | Amount | Log status |
| 1 | 2026-02-23 | 2026-02-24 | D41179 | Bluestem Foodservice | 2025-06-12 | 432583 | MF87963 | BTRK | 2025-05-24 | 19 CS SHORT | DRV | Y | 19 | 568.1 | Code 40 |
| 2 | 2026-02-23 | 2026-02-28 | D41164 | FreshTrail Club | 2025-06-10 | 433226 | MF88400 | LMRF | 2025-05-30 | 14 CS SHORT | DRV | Y | 14 | 534.8 | Code 40 |
| 3 | 2026-02-23 | 2026-02-28 | D41204 | Dakota Union Markets | 2025-06-13 | 433248 | MF88416 | BTRK | 2025-05-30 | 8 CS DMGD | DRV | Y | 8 | 239.2 | Code 40 |
| 4 | 2026-02-23 | 2026-02-28 | D41217 | Dakota Union Markets | 2025-06-16 | 432867 | MF88157 | GNPX | 2025-05-28 | 16 CS SHORT | DRV | Y | 16 | 422.4 | Code 40 |
| 5 | 2026-02-23 | 2026-02-28 | D41261 | Bluestem Foodservice | 2025-06-20 | 433256 | MF88446 | RSVC | 2025-05-31 | 8 CS DMGD | DRV | Y | 8 | 211.2 | Code 40 |
| 6 | 2026-02-23 | 2026-03-13 | D41342 | Lakeland Grocers Supply | 2025-06-27 | 434701 | MF89431 | HVTL | 2025-06-13 | 24 CS SHORT | DRV | Y | 24 | 762 | Code 40 |
| 7 | 2026-02-23 | 2026-03-15 | D41334 | Dakota Union Markets | 2025-06-27 | 435176 | MF89646 | BTRK | 2025-06-15 | 45 CS SHORT | SLC | N | 45 | 1188 | Code 40 |
| 8 | 2026-02-23 | 2026-03-18 | D41417 | Bluestem Foodservice | 2025-07-08 | 435476 | MF89893 | BTRK | 2025-06-18 | 25 CS SHORT | DRV | Y | 25 | 1102.5 | Code 32 |
| 9 | 2026-02-23 | 2026-03-20 | D41370 | Dakota Union Markets | 2025-07-03 | 435601 | MF89952 | RSVC | 2025-06-20 | 19 CS DMGD | DRV | Y | 19 | 603.25 | Code 40 |
| 10 | 2026-02-23 | 2026-03-21 | D41418 | FreshTrail Club | 2025-07-08 | 435797 | MF90099 | BTRK | 2025-06-21 | 17 CS SHORT | DRV | Y | 17 | 749.7 | Code 32 |
| 11 | 2026-02-23 | 2026-03-23 | D41375 | Hearthland Stores | 2025-07-04 | 436016 | MF90247 | RSVC | 2025-06-23 | 4 CS SHORT | DRV | Y | 4 | 152.8 | Code 40 |
| 12 | 2026-02-23 | 2026-03-24 | D41476 | FreshTrail Club | 2025-07-14 | 435994 | MF90237 | GNPX | 2025-06-24 | 10 CS SHORT | DRV | Y | 10 | 382 | Code 40 |
| 13 | 2026-02-23 | 2026-04-02 | D41564 | Pinnacle C-Store Distributors | 2025-07-21 | 436842 | MF90876 | HVTL | 2025-07-02 | 7 CS SHORT | DRV | Y | 7 | 308.7 | Code 40 |
| 14 | 2026-02-23 | 2026-04-03 | D41577 | Bluestem Foodservice | 2025-07-22 | 437063 | MF91082 | BTRK | 2025-07-03 | 8 CS DMGD | DRV | Y | 8 | 305.6 | Code 40 |
| 15 | 2026-02-23 | 2026-04-04 | D41448 | Hearthland Stores | 2025-07-11 | 437011 | MF91020 | GNPX | 2025-07-04 | 30 CS SHORT | DRV | Y | 30 | 952.5 | Code 40 |
| 16 | 2026-02-23 | 2026-04-06 | D41538 | Kessler Wholesale Grocers | 2025-07-18 | 437450 | MF91407 | BTRK | 2025-07-06 | 54 CS SHORT | DRV | Y | 54 | 1614.6 | Code 40 |
| 17 | 2026-03-02 | 2026-04-08 | D41543 | FreshTrail Club | 2025-07-18 | 437597 | MF91560 | LMRF | 2025-07-08 | 17 CS SHORT | DRV | Y | 17 | 649.4 | Code 40 |
| 18 | 2026-03-02 | 2026-04-08 | D41578 | Bluestem Foodservice | 2025-07-22 | 437611 | MF91590 | GNPX | 2025-07-08 | 6 CS DMGD | DRV | Y | 6 | 229.2 | Code 40 |
| 19 | 2026-03-02 | 2026-04-08 | D41665 | FreshTrail Club | 2025-07-30 | 437549 | MF91490 | BTRK | 2025-07-08 | 36 CS SHORT | DRV | Y | 36 | 1076.4 | Code 40 |
| 20 | 2026-03-02 | 2026-04-11 | D41591 | Dakota Union Markets | 2025-07-24 | 437728 | MF91653 | HVTL | 2025-07-11 | 12 CS SHORT | DRV | Y | 12 | 381 | Code 40 |
| 21 | 2026-03-02 | 2026-04-18 | D41590 | Dakota Union Markets | 2025-07-24 | 438520 | MF92307 | HVTL | 2025-07-18 | 3 CS SHORT | DRV | Y | 3 | 114.6 | Code 40 |
| 22 | 2026-03-02 | 2026-04-20 | D41619 | Lakeland Grocers Supply | 2025-07-25 | 438788 | MF92592 | LMRF | 2025-07-20 | 18 CS SHORT | SLC | N | 18 | 538.2 | Code 40 |
| 23 | 2026-03-02 | 2026-04-20 | D41649 | Hearthland Stores | 2025-07-29 | 439073 | MF92809 | RSVC | 2025-07-20 | 9 CS DMGD | DRV | Y | 9 | 396.9 | Code 40 |
| 24 | 2026-03-02 | 2026-04-21 | D41680 | Pinnacle C-Store Distributors | 2025-07-31 | 438820 | MF92601 | LMRF | 2025-07-21 | 13 CS SHORT | DRV | Y | 13 | 343.2 | Code 40 |
| 25 | 2026-03-02 | 2026-04-25 | D41739 | FreshTrail Club | 2025-08-06 | 439571 | MF93253 | GNPX | 2025-07-25 | 27 CS SHORT | DRV | Y | 27 | 807.3 | Code 40 |
| 26 | 2026-03-02 | 2026-04-27 | D41731 | Lakeland Grocers Supply | 2025-08-05 | 439305 | MF93070 | GNPX | 2025-07-27 | 16 CS SHORT | DRV | Y | 16 | 478.4 | Code 40 |
| 27 | 2026-03-02 | 2026-04-28 | D41858 | Dakota Union Markets | 2025-08-19 | 439818 | MF93393 | RSVC | 2025-07-28 | 6 CS SHORT | DRV | Y | 6 | 158.4 | Code 40 |
| 28 | 2026-03-02 | 2026-04-30 | D41906 | Dakota Union Markets | 2025-08-22 | 439969 | MF93521 | BTRK | 2025-07-31 | 12 CS DMGD | DRV | Y | 12 | 458.4 | Code 40 |
| 29 | 2026-03-02 | 2026-05-01 | D41910 | FreshTrail Club | 2025-08-22 | 440128 | MF93656 | GNPX | 2025-08-01 | 19 CS SHORT | DRV | Y | 19 | 837.9 | Code 32 |
| 30 | 2026-03-02 | 2026-05-03 | D41929 | Hearthland Stores | 2025-08-25 | 440308 | MF93832 | LMRF | 2025-08-03 | 24 CS SHORT | DRV | Y | 24 | 1058.4 | Code 40 |
| 31 | 2026-03-02 | 2026-05-07 | D41955 | Dakota Union Markets | 2025-08-27 | 440884 | MF94141 | BTRK | 2025-08-07 | 8 CS SHORT | DRV | Y | 8 | 239.2 | Code 40 |
| 32 | 2026-03-02 | 2026-05-08 | D41875 | Lakeland Grocers Supply | 2025-08-20 | 440637 | MF93979 | LMRF | 2025-08-08 | 83 CS SHORT | SLC | N | 83 | 2191.2 | Code 40 |
| 33 | 2026-03-09 | 2026-05-11 | D41864 | Hearthland Stores | 2025-08-20 | 441035 | MF94288 | GNPX | 2025-08-11 | 15 CS SHORT | SLC | N | 15 | 661.5 | Code 40 |
| 34 | 2026-03-09 | 2026-05-16 | D41950 | Hearthland Stores | 2025-08-27 | 441470 | MF94651 | LMRF | 2025-08-16 | 40 CS DMGD | DRV | Y | 40 | 1270 | Code 32 |
| 35 | 2026-03-09 | 2026-05-17 | D41895 | Kessler Wholesale Grocers | 2025-08-22 | 441890 | MF94921 | GNPX | 2025-08-17 | 46 CS SHORT | DRV | Y | 46 | 1214.4 | Code 40 |
| 36 | 2026-03-09 | 2026-05-17 | D42031 | FreshTrail Club | 2025-09-03 | 441696 | MF94774 | RSVC | 2025-08-17 | 29 CS SHORT | DRV | Y | 29 | 765.6 | Code 40 |
| 37 | 2026-03-09 | 2026-05-19 | D41991 | FreshTrail Club | 2025-08-29 | 441906 | MF94946 | BTRK | 2025-08-19 | 7 CS SHORT | DRV | Y | 7 | 267.4 | Code 40 |
| 38 | 2026-03-09 | 2026-05-22 | D42081 | FreshTrail Club | 2025-09-08 | 442345 | MF95266 | LMRF | 2025-08-22 | 4 CS SHORT | DRV | Y | 4 | 127 | Code 40 |
| 39 | 2026-03-09 | 2026-05-22 | D42150 | FreshTrail Club | 2025-09-12 | 442387 | MF95297 | BTRK | 2025-08-22 | 21 CS SHORT | DRV | Y | 21 | 554.4 | Code 40 |
| 40 | 2026-03-09 | 2026-05-26 | D42045 | Hearthland Stores | 2025-09-05 | 442815 | MF95682 | LMRF | 2025-08-26 | 12 CS SHORT | DRV | Y | 12 | 458.4 | Code 40 |
| 41 | 2026-03-09 | 2026-05-31 | D42105 | FreshTrail Club | 2025-09-10 | 443157 | MF95890 | LMRF | 2025-08-31 | 15 CS SHORT | DRV | Y | 15 | 476.25 | Code 32 |
| 42 | 2026-03-09 | 2026-06-02 | D42188 | FreshTrail Club | 2025-09-18 | 443125 | MF95888 | RSVC | 2025-09-02 | 5 CS SHORT | DRV | Y | 5 | 149.5 | Code 40 |
| 43 | 2026-03-09 | 2026-06-03 | D42103 | Bluestem Foodservice | 2025-09-10 | 443485 | MF96132 | BTRK | 2025-09-03 | 21 CS SHORT | DRV | Y | 21 | 802.2 | Code 40 |
| 44 | 2026-03-09 | 2026-06-05 | D42165 | Pinnacle C-Store Distributors | 2025-09-15 | 443803 | MF96348 | HVTL | 2025-09-05 | 18 CS SHORT | SLC | N | 18 | 538.2 | Code 40 |
| 45 | 2026-03-09 | 2026-06-06 | D42149 | FreshTrail Club | 2025-09-12 | 443735 | MF96315 | HVTL | 2025-09-06 | 30 CS SHORT | DRV | Y | 30 | 792 | Code 40 |
| 46 | 2026-03-09 | 2026-06-14 | D42251 | Hearthland Stores | 2025-09-26 | 444305 | MF96734 | HVTL | 2025-09-14 | 36 CS SHORT | DRV | Y | 36 | 1143 | Code 40 |
| 47 | 2026-03-09 | 2026-06-15 | D42232 | Pinnacle C-Store Distributors | 2025-09-23 | 444863 | MF97201 | GNPX | 2025-09-15 | 21 CS SHORT | DRV | Y | 21 | 802.2 | Code 40 |
| 48 | 2026-03-09 | 2026-06-16 | D42269 | Bluestem Foodservice | 2025-09-26 | 444710 | MF97090 | HVTL | 2025-09-16 | 9 CS SHORT | DRV | Y | 9 | 285.75 | Code 40 |
| 49 | 2026-03-16 | 2026-06-21 | D42388 | Hearthland Stores | 2025-10-07 | 445285 | MF97478 | GNPX | 2025-09-21 | 6 CS SHORT | DRV | Y | 6 | 229.2 | Code 40 |
| 50 | 2026-03-16 | 2026-06-21 | D42462 | Bluestem Foodservice | 2025-10-14 | 445340 | MF97509 | LMRF | 2025-09-21 | 36 CS SHORT | SLC | N | 36 | 950.4 | Code 40 |
| 51 | 2026-03-16 | 2026-06-24 | D42323 | Hearthland Stores | 2025-10-01 | 445598 | MF97693 | LMRF | 2025-09-24 | 17 CS SHORT | DRV | Y | 17 | 448.8 | Code 40 |
| 52 | 2026-03-16 | 2026-06-26 | D42343 | Hearthland Stores | 2025-10-03 | 446054 | MF97996 | LMRF | 2025-09-26 | 70 CS SHORT | DRV | Y | 70 | 2674 | Code 40 |
| 53 | 2026-03-16 | 2026-06-26 | D42480 | Pinnacle C-Store Distributors | 2025-10-15 | 445983 | MF97951 | RSVC | 2025-09-26 | 9 CS DMGD | DRV | Y | 9 | 269.1 | Code 40 |
| 54 | 2026-03-16 | 2026-06-26 | D42485 | Lakeland Grocers Supply | 2025-10-16 | 445922 | MF97911 | RSVC | 2025-09-26 | 4 CS SHORT | DRV | Y | 4 | 152.8 | Code 32 |
| 55 | 2026-03-16 | 2026-06-29 | D42542 | Pinnacle C-Store Distributors | 2025-10-23 | 446365 | MF98286 | BTRK | 2025-09-29 | 38 CS SHORT | DRV | Y | 38 | 1206.5 | Code 40 |
| 56 | 2026-03-16 | 2026-06-30 | D42473 | Lakeland Grocers Supply | 2025-10-15 | 446429 | MF98336 | HVTL | 2025-09-30 | 3 CS DMGD | DRV | Y | 3 | 114.6 | Code 32 |

… (56 more rows in the original file)

… (9 more sheets in the original file: List 3 Close, List 4 Pending, List 5 Lapsed, Deals, Tie-out, Terms, Tests, Log, Ship)
