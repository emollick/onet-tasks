# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Web\_Fraud\_Recommendation\_and\_WS-3\_Rules\_2026-03.docx

[Open the file](output/Web_Fraud_Recommendation_and_WS-3_Rules_2026-03.docx) · Word document, 41 KB

**Web order fraud: change our screening rules March 2**

For Lawrence Bradley \| Monday, February 23, 2026

**Recommendation**

**Replace our four screening rules with the five on the attached sheet.** Fraud on July to December web orders cost us \$33,157. Run against those same orders, the new rules would have cut that to \$3,768. There were 59 fraud orders. The current rules stopped 13 and we paid for 46. The new rules stop 54.

The big change is who we check. Instead of holding large orders, we send a small group of first-time buyers to their card's bank to confirm the purchase at checkout. CartHarbor calls this step-up. If the bank says no, the order is refused. If it says yes and the order still turns out to be fraud, the bank generally takes the loss.

The cost is about six good customers a week asked to confirm, and about two a month who give up. It runs on the CartHarbor plan we already have, at 15 cents a check.

**We need two yeses Monday:** the new rules for March 2, and a quick ID and card check at both pickup counters.

**What fraud cost us, July to December 2025**

| **Order type**          | **Fraud orders we paid for** | **Cost to us** | **Checked by current rules?** |
|-------------------------|------------------------------|----------------|-------------------------------|
| Shipped                 | 26                           | \$19,312       | Yes                           |
| Store pickup            | 9                            | \$9,125        | No                            |
| E-gift cards            | 11                           | \$3,800        | No                            |
| Dispute fees, \$20 each |                              | \$920          |                               |
| **Total**               | **46**                       | **\$33,157**   |                               |

This won't match your year-end line exactly. It leaves out disputes that weren't fraud, ones we won, and May and June orders, which weren't in the export.

- **Thieves order where we don't look.** Nobody checks pickups or e-gifts. Of the 26 shipped orders, 23 matched no rule, most of them because they came in under our \$1,000 and \$1,500 limits.

- **Our holds land on good customers.** Of 337 holds, 321 were good orders, and about half of those were people who had bought from us before. None of the repeat customers' held orders was fraud.

- **A phone call doesn't prove much.** Three fraud orders were held, then released after someone answered the phone or email on the order. They cost us \$3,586 in sales.

**What we'd change**

| **Who gets checked**                                                         | **What happens** | **Fraud orders stopped** | **Good customers affected** |
|------------------------------------------------------------------------------|------------------|--------------------------|-----------------------------|
| First order, \$250 or more, shipping to a different ZIP than the billing ZIP | Bank confirms    | 34                       | 91                          |
| First order, \$250 or more, store pickup, card billed outside Georgia        | Bank confirms    | 8                        | 14                          |
| First order, e-gift of \$100 or more                                         | Bank confirms    | 11                       | 50                          |
| Shipping address already used for fraud                                      | Cancelled        | 1                        | 0                           |
| Two different cards on one email in 24 hours                                 | Omar holds it    | 0 (backup)               | 0                           |

People who have ordered before go straight through, unless the order trips one of the last two rules. The four old rules come off. Every fraud order they held is also caught by the new ones.

**At the pickup counter:** for web pickups of \$250 or more paid by card, staff look at a photo ID and the card before handing anything over. That was 419 pickups in six months, a little over one a day per store. It doesn't touch the 2-hour promise. It is not counted in the savings.

**What it saves and what it costs**

| **July to December orders**              | **Current rules**   | **New rules**                |
|------------------------------------------|---------------------|------------------------------|
| **Fraud loss, with fees**                | **\$33,157**        | **\$3,768**                  |
| Orders Omar holds                        | 337 (about 2 a day) | 0 in the test                |
| Good customers held, or asked to confirm | 321 held            | 155 asked (3% of web orders) |
| Good sales lost                          | 13                  | about 12                     |
| Margin on those lost sales               | \$3,389             | \$1,552                      |
| Omar's time on holds                     | \$1,517             | \$0                          |
| Step-up fees                             | \$0                 | \$31                         |

The \$29,389 drop is what you'd see on the chargeback line. Counting lost goods at our cost instead of retail, and adding the other lines in the table, we'd be about \$24,800 better off for the six months.

**What could change these numbers**

- **It depends on step-up.** If it only stopped fraud as often as our holds did (13 of 16), we'd still save about \$20,700. Before March 2, Brian needs CartHarbor and Tidewell to confirm it works on all four card brands. If it doesn't, we use the same rules with Hold instead: about 1.3 holds a day, within Omar's limit of 2, but some pickups would wait.

- **The test looks backward.** We set the limits knowing these orders, and thieves will adjust. Disputes take about seven weeks to arrive, so check results in June. A couple more December cases may still come in, and six of the 46 are still open with the bank.

- **Five fraud orders still get by, \$3,668 in sales.** Three are regular customers who denied orders sent to their own address with no signature. Rules can't fix that. Requiring a signature might, so it's worth pricing. The counter check should catch a fourth.

**Web Order Screening Rules**

Ormewood Music & Pro Audio \| Sheet WS-3 \| In effect March 2, 2026, once approved \| Approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ \| Keyed by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

These are the rules switched on in CartHarbor Order Screen. Rules run top to bottom and the first match wins. Replaces the June 10, 2024 sheet. R1 to R4 are retired. For staff only: do not tell customers the dollar limits.

**Rules**

[TABLE]

**Not screened**

- PayPal and Affirm orders. They carry the fraud risk on those.

- CVV mismatch never gets this far. The gateway declines it.

- We only ship inside the U.S.

**At the pickup counter**

- Web pickups of \$250 or more paid by card: before handing it over, see a photo ID and the card itself. The name on both must match the order, and the last four digits must match the card used.

- Customer signs the slip. Initial it "ID and card OK". Do not copy or write down ID or card numbers.

- No match, no card, or someone else picking up: keep the goods and call Omar. He can refund the web order, and the customer can pay again at the register with a chip card.

- Under \$250, or paid by PayPal or Affirm: order number and signature, same as now. Our promise is still ready in 2 hours.

**Working a hold**

Web orders lead works the hold queue Monday to Saturday, first thing and again after lunch. Get the card bank's number from Tidewell and ask the bank to confirm the order with the cardholder. A reply from the phone or email on the order is not enough, because whoever placed the order chose them. Cancel after 3 days with no answer. Enter a result code every time.

| **Result code** | **Meaning**                                                                                           |
|-----------------|-------------------------------------------------------------------------------------------------------|
| HELD-REL        | Released after the card's bank confirmed it                                                           |
| HELD-CXF        | Cancelled, fraud confirmed by the cardholder or their bank. Add the ship-to address to the block list |
| HELD-CXC        | Cancelled because the customer asked, usually tired of waiting                                        |
| HELD-NR         | Cancelled, no response in 3 days                                                                      |
| PASS            | Went through screening, no rule matched                                                               |
| NOT SCREENED    | PayPal and Affirm orders                                                                              |

**Step-up and the block list**

- Step-up and Cancel are decided by Order Screen. Nobody works them and they need no result code.

- If a customer says their bank refused them or they gave up: they can reorder with PayPal, or buy in the store with a chip card. Do not push the order through by hand.

- When a fraud dispute comes in on a shipped order, Pamela tells Omar and he adds the ship-to address that day, suite included. Do not list a regular customer's own home address.

**For keying**

- Load the block list first. The starting orders are on the Block list tab of the Excel file.

- New rules start as Shipped only. Turn Pickup on and Shipped off for R7. Turn E-gift on and Shipped off for R8. Turn on all three for R9.

- Put them in this order, R5 at the top. Then switch off R1 to R4. Orders already in the hold queue are not rechecked, so Omar finishes those by hand.

**Change log**

| **Date**  | **Change**                                                                                        | **By**  |
|-----------|---------------------------------------------------------------------------------------------------|---------|
| 3/4/2019  | R1 set up                                                                                         | R. Tran |
| 9/20/2021 | R4 added                                                                                          | R. Tran |
| 2/7/2022  | R2 added                                                                                          | R. Tran |
| 6/10/2024 | R3 added. No other changes                                                                        | B. Rose |
| 3/2/2026  | R5 to R9 added. R1 to R4 switched off. Pickup and e-gift orders now screened. Counter check added |         |

## Web\_Order\_Rules\_Test\_2025-07\_to\_2025-12.xlsx

[Open the file](output/Web_Order_Rules_Test_2025-07_to_2025-12.xlsx) · Excel workbook, 1.5 MB

**Sheet: Summary**

| Web order screening: old rules vs new |   |   |   |
|---|---|---|---|
| 4,704 web orders placed July 1 to December 31, 2025. Disputes received through February 13, 2026. |   |   |   |
| Result | Old rules | New rules | Change |
| Fraud |   |   |   |
| Fraud orders placed | 59 | 59 | 0 |
| Fraud orders stopped | 13 | 54 | 41 |
| Fraud orders lost | 46 | 5 | -41 |
| Sale amount lost | 32237.3 | 3667.93 | -28569.4 |
| Dispute fees on those | 920 | 100 | -820 |
| Fraud loss on the books | 33157.3 | 3767.93 | -29389.4 |
| Holds and customers |   |   |   |
| Orders held for Omar | 337 | 0 | -337 |
| Holds per working day (Monday to Saturday) | 2.1329 | 0 | -2.1329 |
| Good orders held | 321 | 0 | -321 |
| Good customers sent to their bank | 0 | 155 | 155 |
| Share of all web orders | 0.0682 | 0.033 | -0.0353 |
| Good sales lost | 13 | 12.4 | -0.6 |
| Costs of screening |   |   |   |
| Margin on good sales lost | 3388.83 | 1551.66 | -1837.17 |
| Omar's time on holds | 1516.5 | 0 | -1516.5 |
| Step-up fees | 0 | 31.2 | 31.2 |
| All-in cost (goods counted at cost) |   |   |   |
| Cost of goods lost to fraud, plus fees | 24223 | 2780.5 | -21442.5 |
| All-in cost | 29128.3 | 4363.36 | -24764.9 |
| If step-up works no better than our holds did (13 of 16) |   |   |   |
|   | Old rules | New rules | Change |
| Fraud loss on the books | 33157.3 | 12429.8 | -20727.5 |
| Fraud we lost, by type of order |   |   |   |
| Type | Orders lost, old rules | Amount lost | Not caught by new rules |
| Shipped | 26 | 19311.9 | 4 |
| Pickup | 9 | 9125.4 | 1 |
| E-gift | 11 | 3800 | 0 |
| Total | 46 | 32237.3 | 5 |
| From the dispute log to the fraud loss |   |   |   |
| Step | Cases | Amount |   |
| All disputes on the log | 64 | 38478.1 |   |
| Less: not fraud (delivery, returns, refunds, duplicate) | -13 | -3532.27 |   |
| Less: fraud code, but we won | -3 | -1485.58 |   |
| Less: fraud on May and June orders, outside this test | -2 | -1222.9 |   |
| Fraud lost on July to December orders | 46 | 32237.3 | ties to row 9 |
| Checks |   |   |   |
| Orders where the old rules, rerun here, disagree with the export | 0 |   |   |
| Fraud losses still open with the bank (counted as lost) | 6 | 4745.46 |   |
| Reading this |   |   |   |
| "Fraud loss on the books" is the sale amount plus the \$20 fee, as it hits the chargeback line. "All-in cost" counts lost goods at what we paid, since the 24% margin was never ours. Outbound freight and sales tax are left out of it. |   |   |   |
| Fraud losses include three regular customers who say they never ordered (\$2,393.99). Their orders went to their own billing addresses. No screening rule would flag them. |   |   |   |
| Old-rules lost sales are the 13 held orders that were cancelled without confirmed fraud: 10 at the customer's request, 3 with no reply. The 3 are counted as good customers. |   |   |   |
| December is not finished. Disputes have taken about 7 weeks on average and as long as 10, so a couple more December fraud cases may still come in. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |
|---|---|---|
| Yellow cells drive the Summary, By rule, Fraud orders and Orders tabs. Change one and the test reruns. The Options tab is fixed and does not move. |   |   |
| Item | Value | Where it comes from |
| New rule limits |   |   |
| R6 Shipped: order total at or above | 250 | Lowest shipped fraud of this pattern was \$279.72. Set a little under it. |
| R7 Pickup: order total at or above | 250 | Lowest pickup fraud was \$597.85. Kept the same as R6 so there is one number to remember. |
| R8 E-gift: order total at or above | 100 | Lowest e-gift fraud was \$150. Set a step under it. |
| R9 Different cards on one email in 24 hours, at or above | 2 | No good customer used two cards in a day in these six months. |
| Old rule limits (sheet dated June 10, 2024) |   |   |
| R1 Order total at or above | 1500 | WS-3 |
| R3 Out of state, order total at or above | 1000 | WS-3 |
| R4 Largest line quantity at or above | 5 | WS-3 |
| Costs |   |   |
| Dispute fee, each | 20 | Pamela's Costs tab (Tidewell statement) |
| Web gross margin | 0.24 | Pamela's Costs tab (2025 year end) |
| Minutes to work one hold | 10 | Pamela's Costs tab (Omar's average) |
| Omar, loaded hourly cost | 27 | Pamela's Costs tab |
| Step-up, per attempt | 0.15 | CartHarbor rule reference, January 2026 |
| Assumptions |   |   |
| Share of good customers who do not finish a step-up | 0.08 | CartHarbor, average across their stores. Not our own number. |
| Share of stepped-up fraud we do not pay for | 1 | Assumption. CartHarbor says a failed step-up is refused, and a passed one generally moves fraud liability to the card issuer. Try 81.25% to see step-up do no better than our holds did. |
| Share of held fraud that gets cancelled | 0.8125 | Our own record: 16 fraud orders were held July to December, 13 were cancelled and 3 were released. |
| Days Omar works the queue, July to December | 158 | Monday to Saturday in the period. 184 calendar days. Holidays not taken out. |

**Sheet: By rule**

| What each rule did on the July to December orders |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Old rules |   |   |   |   |   |   |   |
| Rule | Action | Orders caught | Fraud orders | Fraud \$ | Good customers | Of those, had ordered before | Good share of all caught |
| R1 Big ticket | Hold | 125 | 4 | 10600.4 | 121 | 56 | 0.968 |
| R2 AVS no match | Hold | 86 | 8 | 5195.88 | 78 | 33 | 0.907 |
| R3 Out of state ship-to | Hold | 21 | 4 | 5215.79 | 17 | 7 | 0.8095 |
| R4 Quantity | Hold | 105 | 0 | 0 | 105 | 62 | 1 |
| Total |   | 337 | 16 | 21012.1 | 321 | 158 | 0.9525 |
| New rules |   |   |   |   |   |   |   |
| Rule | Action | Orders caught | Fraud orders | Fraud \$ | Good customers | Of those, had ordered before | Good share of all caught |
| R5 Blocked address | Cancel | 1 | 1 | 858.94 | 0 | 0 | 0 |
| R6 First order, different ZIP | Step-up | 125 | 34 | 33021.2 | 91 | 0 | 0.728 |
| R7 First order, out-of-state pickup | Step-up | 22 | 8 | 8315.41 | 14 | 0 | 0.6364 |
| R8 First e-gift order | Step-up | 61 | 11 | 3800 | 50 | 0 | 0.8197 |
| R9 Two cards, one email | Hold | 0 | 0 | 0 | 0 | 0 | - |
| Total |   | 209 | 54 | 45995.5 | 155 | 0 | 0.7416 |
| An order counts once, under the first rule that matches. R9 catches nothing in the test because R8 got to those orders first. It is there for the next try: cards run in amounts under the other limits. |   |   |   |   |   |   |   |
| 3 of the 16 fraud orders the old rules held were released and then charged back: W59729 and W61934 (R2) and W62193 (R1). |   |   |   |   |   |   |   |

**Sheet: Fraud orders**

| Every fraud order, old rules vs new |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 46 we lost plus 13 the old rules stopped. If a row says "Missed" under new rules, the new sheet would not have caught it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order # | Date | Channel | Prior orders | Delivery | Bill to | Ship to | Total | What happened | Old rule | New rule | New result | Dispute outcome | Pamela's note |
| W58582 | 2025-07-17 | Shipped | 0 | 2-Day | OH 43202 | FL 33122 | 723.95 | Passed, no rule matched | none | R6 | Sent to bank | Accepted | Delivered Doral FL, cardholder in OH never ordered |
| W58724 | 2025-07-23 | Shipped | 0 | Ground | TN 38104 | GA 30093 | 646.92 | Held, cancelled | R2 | R6 | Sent to bank |   |   |
| W58882 | 2025-07-29 | Shipped | 0 | Overnight | OR 97214 | FL 33166 | 1487.95 | Held, cancelled | R3 | R6 | Sent to bank |   |   |
| W59070 | 2025-08-06 | Shipped | 0 | Overnight | MN 55406 | TX 77036 | 488.95 | Passed, no rule matched | none | R6 | Sent to bank | Lost | Cardholder says card stolen |
| W59234 | 2025-08-12 | Shipped | 0 | Ground | OK 73106 | GA 30349 | 473.02 | Held, cancelled | R2 | R6 | Sent to bank |   |   |
| W59259 | 2025-08-14 | Pickup | 0 | Pickup-CHB | AZ 85013 | GA 30341 | 754.92 | Never screened | none | R7 | Sent to bank | Accepted | Picked up Chamblee, 1 hr after order |
| W59387 | 2025-08-19 | Shipped | 0 | 2-Day | TN 37206 | NJ 07105 | 1133.94 | Held, cancelled | R3 | R6 | Sent to bank |   |   |
| W59449 | 2025-08-22 | Shipped | 0 | Ground | GA 30144 | GA 30032 | 279.72 | Passed, no rule matched | none | R6 | Sent to bank | Accepted |   |
| W59525 | 2025-08-25 | Shipped | 2 | Ground | SC 29607 | SC 29607 | 439 | Passed, no rule matched | none | none | Missed | Lost | Shipped to billing addr. UPS left at door, no signature |
| W59593 | 2025-08-28 | Shipped | 0 | 2-Day | CO 80205 | FL 33122 | 902.95 | Passed, no rule matched | none | R6 | Sent to bank | Accepted | Doral FL again |
| W59729 | 2025-09-02 | Shipped | 0 | Ground | MO 63118 | NC 28205 | 399.98 | Held, then released | R2 | R6 | Sent to bank | Accepted | Held for AVS, released after email reply |
| W59799 | 2025-09-05 | Pickup | 0 | Pickup-CHB | NY 14201 | GA 30341 | 1078.92 | Never screened | none | R7 | Sent to bank | Lost | Picked up Chamblee, only had order number |
| W59978 | 2025-09-11 | Shipped | 0 | Overnight | NC 27604 | NY 11368 | 648.95 | Passed, no rule matched | none | R6 | Sent to bank | Lost | Different name on ship-to |
| W60135 | 2025-09-17 | Shipped | 0 | Overnight | WA 98118 | TX 77036 | 2048.95 | Held, cancelled | R1 | R6 | Sent to bank |   |   |
| W60208 | 2025-09-19 | E-gift | 0 | E-gift | NV 89104 | (email) | 250 | Never screened | none | R8 | Sent to bank | Accepted | E-gift, spent at Chamblee next day |
| W60210 | 2025-09-19 | E-gift | 0 | E-gift | NJ 07030 | (email) | 250 | Never screened | none | R8 | Sent to bank | Lost | E-gift |
| W60211 | 2025-09-19 | E-gift | 0 | E-gift | LA 70117 | (email) | 500 | Never screened | none | R8 | Sent to bank | Accepted | E-gift, same email as the other two that night |
| W60303 | 2025-09-24 | Shipped | 0 | 2-Day | GA 30075 | GA 30093 | 726.94 | Passed, no rule matched | none | R6 | Sent to bank | Lost | Shipped to Norcross apt, cardholder lives Roswell |
| W60384 | 2025-09-27 | Pickup | 0 | Pickup-MEM | TX 78704 | GA 30316 | 597.85 | Never screened | none | R7 | Sent to bank | Accepted | Picked up Memorial, slip signed w/ different name |
| W60444 | 2025-09-30 | Shipped | 0 | Ground | IA 52240 | FL 33127 | 649.99 | Held, cancelled | R2 | R6 | Sent to bank |   |   |
| W60508 | 2025-10-02 | Shipped | 0 | Overnight | FL 32803 | NY 11368 | 1344.95 | Held, cancelled | R3 | R6 | Sent to bank |   |   |
| W60579 | 2025-10-05 | Shipped | 0 | Ground | KS 66044 | PA 19125 | 439 | Passed, no rule matched | none | R6 | Sent to bank | Accepted | Cardholder says not theirs |
| W60675 | 2025-10-08 | Shipped | 0 | Overnight | PA 15206 | FL 33122 | 858.94 | Passed, no rule matched | none | R5 | Cancelled | Accepted | Doral FL, same suite as before |
| W60768 | 2025-10-11 | Pickup | 0 | Pickup-CHB | CA 95818 | GA 30341 | 799.18 | Never screened | none | R7 | Sent to bank | Accepted | Picked up Chamblee |
| W60876 | 2025-10-14 | Shipped | 2 | Ground | FL 33127 | FL 33127 | 1199 | Passed, no rule matched | none | none | Missed | Lost | Shipped to billing addr, no signature. Says never got it AND never ordered it |
| W60922 | 2025-10-16 | Shipped | 0 | 2-Day | VA 23220 | CA 91331 | 923.95 | Passed, no rule matched | none | R6 | Sent to bank | Lost |   |
| W61026 | 2025-10-20 | Shipped | 0 | Ground | CA 94607 | GA 30044 | 741.99 | Held, cancelled | R2 | R6 | Sent to bank |   |   |
| W61101 | 2025-10-22 | Shipped | 0 | 2-Day | AZ 85013 | CA 91331 | 2022.95 | Held, cancelled | R1 | R6 | Sent to bank |   |   |
| W61160 | 2025-10-24 | Pickup | 0 | Pickup-CHB | NJ 08901 | GA 30341 | 1553.04 | Never screened | none | R7 | Sent to bank | Lost | Picked up Chamblee. Slip not signed |
| W61198 | 2025-10-26 | E-gift | 0 | E-gift | TX 77004 | (email) | 150 | Never screened | none | R8 | Sent to bank | Lost | E-gift |
| W61292 | 2025-10-29 | Shipped | 0 | Overnight | IL 60622 | NJ 07105 | 927.95 | Passed, no rule matched | none | R6 | Sent to bank | Lost | Newark addr |
| W61322 | 2025-10-30 | Shipped | 0 | Overnight | TN 37919 | FL 33127 | 347.9 | Passed, no rule matched | none | R6 | Sent to bank | Accepted |   |
| W61487 | 2025-11-05 | E-gift | 0 | E-gift | TN 37206 | (email) | 300 | Never screened | none | R8 | Sent to bank | Lost | E-gift, redeemed online same morning |
| W61489 | 2025-11-05 | E-gift | 0 | E-gift | SC 29407 | (email) | 300 | Never screened | none | R8 | Sent to bank | Accepted | E-gift, same email as the other one |
| W61554 | 2025-11-06 | Shipped | 0 | 2-Day | SC 29607 | TX 77036 | 703.95 | Passed, no rule matched | none | R6 | Sent to bank | Accepted | No reply to our email before we responded |
| W61612 | 2025-11-08 | Pickup | 0 | Pickup-CHB | IN 47401 | GA 30341 | 1229.04 | Never screened | none | R7 | Sent to bank | Accepted | Picked up Chamblee, same afternoon |
| W61754 | 2025-11-12 | Shipped | 0 | Overnight | WI 53703 | NJ 07105 | 598.95 | Passed, no rule matched | none | R6 | Sent to bank | Lost | Newark addr, 2nd one |
| W61833 | 2025-11-14 | Shipped | 0 | Overnight | CT 06511 | FL 33166 | 1248.95 | Held, cancelled | R3 | R6 | Sent to bank |   |   |
| W61934 | 2025-11-17 | Shipped | 0 | Ground | MI 48202 | TX 75208 | 698 | Held, then released | R2 | R6 | Sent to bank | Accepted | Held for AVS, released after email reply |
| W61987 | 2025-11-19 | Shipped | 0 | Overnight | GA 30064 | GA 30093 | 805.94 | Passed, no rule matched | none | R6 | Sent to bank | Open |   |
| W62043 | 2025-11-21 | Shipped | 0 | Ground | CA 92104 | TN 37211 | 299.99 | Passed, no rule matched | none | R6 | Sent to bank | Accepted |   |
| W62122 | 2025-11-23 | Shipped | 0 | 2-Day | NC 28205 | NC 28205 | 463.95 | Passed, no rule matched | none | none | Missed | Accepted | Ship-to same zip as billing, other apt no. |
| W62193 | 2025-11-25 | Shipped | 0 | Overnight | NM 87106 | TX 77036 | 2487.95 | Held, then released | R1 | R6 | Sent to bank | Lost | Was held, Omar reached a number on the order and released. Number was not the cardholders |
| W62355 | 2025-11-28 | Shipped | 0 | 2-Day | MA 02130 | NY 11368 | 723.95 | Passed, no rule matched | none | R6 | Sent to bank | Accepted | Black Friday order. Cardholder never heard of us |
| W62409 | 2025-11-29 | Pickup | 0 | Pickup-MEM | OH 45219 | GA 30316 | 903.86 | Never screened | none | R7 | Sent to bank | Accepted | Picked up Memorial |
| W62506 | 2025-11-30 | E-gift | 0 | E-gift | SC 29201 | (email) | 500 | Never screened | none | R8 | Sent to bank | Open | E-gift, 1 of 4 from same email, 4 different cards |
| W62508 | 2025-11-30 | E-gift | 0 | E-gift | FL 32204 | (email) | 500 | Never screened | none | R8 | Sent to bank | Open | E-gift, same 4 |
| W62509 | 2025-11-30 | E-gift | 0 | E-gift | PA 15206 | (email) | 300 | Never screened | none | R8 | Sent to bank | Accepted | E-gift, same 4 |
| W62510 | 2025-11-30 | E-gift | 0 | E-gift | FL 32204 | (email) | 250 | Never screened | none | R8 | Sent to bank | Lost | E-gift, same 4 |
| W62656 | 2025-12-02 | Shipped | 0 | Ground | UT 84105 | GA 30088 | 755.99 | Held, cancelled | R2 | R6 | Sent to bank |   |   |
| W62742 | 2025-12-03 | Shipped | 0 | Overnight | MI 48202 | CA 91331 | 927.95 | Passed, no rule matched | none | R6 | Sent to bank | Accepted |   |
| W62844 | 2025-12-05 | Shipped | 3 | Ground | GA 30281 | GA 30281 | 755.99 | Passed, no rule matched | none | none | Missed | Open | Shipped to billing addr, no signature. Responded w/ tracking |
| W62885 | 2025-12-06 | Pickup | 0 | Pickup-CHB | NV 89104 | GA 30341 | 1398.6 | Never screened | none | R7 | Sent to bank | Open | Picked up Chamblee, slip not signed |
| W62989 | 2025-12-08 | Shipped | 0 | Ground | IN 47401 | GA 30349 | 753.17 | Passed, no rule matched | none | R6 | Sent to bank | Lost |   |
| W63016 | 2025-12-09 | Shipped | 0 | Overnight | MD 21218 | GA 30093 | 4040.55 | Held, cancelled | R1 | R6 | Sent to bank |   |   |
| W63108 | 2025-12-11 | Shipped | 0 | 2-Day | KY 40204 | FL 33166 | 784.93 | Passed, no rule matched | none | R6 | Sent to bank | Open |   |
| W63165 | 2025-12-13 | Pickup | 0 | Pickup-CHB | GA 30906 | GA 30341 | 809.99 | Never screened | none | none | Missed | Accepted | Picked up Chamblee, cardholder is in Augusta |

… (3 more rows in the original file)

**Sheet: Options**

| Other ways we could have gone |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each one run on the same orders. These are fixed results, not live formulas. The first two rows match the Summary tab at its starting inputs. |   |   |   |   |   |   |   |   |   |   |   |
| Option | Fraud orders stopped (of 59) | Fraud loss incl. fees | Holds | Holds per working day | Good orders held | Good customers sent to their bank | Good sales lost | Margin on those | Omar's time | Step-up fees | All-in cost |
| Current rules (R1 to R4) | 13 | 33157.3 | 337 | 2.1329 | 321 | 0 | 13 | 3388.83 | 1516.5 | 0 | 29128.3 |
| RECOMMENDED: R5 to R9 | 54 | 3767.93 | 0 | 0 | 0 | 155 | 12.4 | 1551.66 | 0 | 31.2 | 4363.36 |
| Same rules, but Hold instead of Step-up | 44.0625 | 12429.8 | 208 | 1.3165 | 155 | 0 | 6.2773 | 785.497 | 936 | 0 | 10824.9 |
| Current rules, also switched on for Pickup and E-gift | 16.25 | 29172.7 | 440 | 2.7848 | 420 | 0 | 17.0093 | 4494.07 | 1980 | 0 | 27814.1 |
| Current rules, big-ticket limit cut from \$1,500 to \$500 | 26 | 22715.1 | 1096 | 6.9367 | 1064 | 0 | 43.0903 | 9226.52 | 4932 | 0 | 30731 |
| Recommended, limits doubled (\$500 / \$500 / \$200) | 46 | 6806.49 | 0 | 0 | 0 | 88 | 7.04 | 1218.91 | 0 | 19.95 | 6249.54 |
| Recommended, no dollar limits | 54 | 3767.93 | 0 | 0 | 0 | 310 | 24.8 | 1795.7 | 0 | 54.45 | 4630.66 |
| Verify every first-time card order | 56 | 2453.99 | 0 | 0 | 0 | 1904 | 152.32 | 15394.3 | 0 | 294 | 17525.2 |
| Verify every card order | 59 | 0 | 0 | 0 | 0 | 3758 | 300.64 | 31133 | 0 | 572.55 | 31705.6 |
| All-in cost = fraud losses with goods counted at cost (76% of merchandise) plus \$20 a case, plus margin on good sales lost, plus Omar's time, plus step-up fees. Outbound freight and sales tax are left out. |   |   |   |   |   |   |   |   |   |   |   |
| Current rules row uses what really happened. Every other row with holds assumes 13 of 16 held frauds get cancelled (our record) and 4% of held good orders are lost (13 of 321). |   |   |   |   |   |   |   |   |   |   |   |
| Holding instead of stepping up is the fallback if Tidewell or CartHarbor cannot run step-up on some cards. Same conditions, 1.3 holds a day, but it slows some pickups and relies on us spotting the fraud by phone. |   |   |   |   |   |   |   |   |   |   |   |
| Cutting the old \$1,500 limit does not work. It puts Omar near 7 holds a day and still misses every pickup and e-gift. |   |   |   |   |   |   |   |   |   |   |   |
| Does it hold up in both halves? |   |   |   |   |   |   |   |   |   |   |   |
| Orders placed | Fraud orders | New rules stop | Good customers sent to bank | Web orders |   |   |   |   |   |   |   |
| July to September | 20 | 19 | 49 | 1889 |   |   |   |   |   |   |   |
| October to December | 39 | 35 | 106 | 2815 |   |   |   |   |   |   |   |
| The limits were set after looking at all six months, so some of this fit is hindsight. New tricks will not look exactly like the old ones. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Block list**

| Starting block list for R5 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Brian: look up each order in CartHarbor and key its full ship-to address, including the suite or apartment. The export gives only a stand-in key, not the street address. |   |   |   |   |   |   |
| Left off on purpose: the home addresses on W59525, W60876 and W62844 (regular customers who disputed orders sent to their own billing address). |   |   |   |   |   |   |
| Order # | Address key | Ship-to ZIP | State | Fraud orders sent there | Date it could have been listed | How we know |
| W58582, W59593, W60675 | A618204 | 33122 | FL | 3 | 2025-09-13 | Fraud dispute |
| W58724 | A129854 | 30093 | GA | 1 | 2025-07-27 | Held and cancelled, fraud confirmed |
| W58882 | A229643 | 33166 | FL | 1 | 2025-08-02 | Held and cancelled, fraud confirmed |
| W59070 | A321226 | 77036 | TX | 1 | 2025-08-23 | Fraud dispute |
| W59234 | A850408 | 30349 | GA | 1 | 2025-08-16 | Held and cancelled, fraud confirmed |
| W59387 | A962740 | 07105 | NJ | 1 | 2025-08-23 | Held and cancelled, fraud confirmed |
| W59449 | A159050 | 30032 | GA | 1 | 2025-09-16 | Fraud dispute |
| W59729 | A933432 | 28205 | NC | 1 | 2025-11-13 | Fraud dispute |
| W59978 | A694792 | 11368 | NY | 1 | 2025-11-02 | Fraud dispute |
| W60135 | A896573 | 77036 | TX | 1 | 2025-09-21 | Held and cancelled, fraud confirmed |
| W60303 | A995926 | 30093 | GA | 1 | 2025-12-05 | Fraud dispute |
| W60444 | A836735 | 33127 | FL | 1 | 2025-10-04 | Held and cancelled, fraud confirmed |
| W60508 | A933129 | 11368 | NY | 1 | 2025-10-06 | Held and cancelled, fraud confirmed |
| W60579 | A352114 | 19125 | PA | 1 | 2025-12-03 | Fraud dispute |
| W60922 | A643825 | 91331 | CA | 1 | 2025-12-22 | Fraud dispute |
| W61026 | A363995 | 30044 | GA | 1 | 2025-10-24 | Held and cancelled, fraud confirmed |
| W61101 | A534985 | 91331 | CA | 1 | 2025-10-26 | Held and cancelled, fraud confirmed |
| W61322 | A202607 | 33127 | FL | 1 | 2025-12-08 | Fraud dispute |
| W61554 | A450068 | 77036 | TX | 1 | 2025-11-26 | Fraud dispute |
| W61292, W61754 | A277951 | 07105 | NJ | 2 | 2025-12-06 | Fraud dispute |
| W61833 | A850054 | 33166 | FL | 1 | 2025-11-18 | Held and cancelled, fraud confirmed |
| W61934 | A502465 | 75208 | TX | 1 | 2026-01-15 | Fraud dispute |
| W61987 | A307296 | 30093 | GA | 1 | 2026-01-09 | Fraud dispute |
| W62043 | A995925 | 37211 | TN | 1 | 2026-01-16 | Fraud dispute |
| W62122 | A697458 | 28205 | NC | 1 | 2026-01-05 | Fraud dispute |
| W62193 | A684955 | 77036 | TX | 1 | 2025-12-11 | Fraud dispute |
| W62355 | A759573 | 11368 | NY | 1 | 2025-12-26 | Fraud dispute |
| W62656 | A507597 | 30088 | GA | 1 | 2025-12-06 | Held and cancelled, fraud confirmed |
| W62742 | A144257 | 91331 | CA | 1 | 2026-01-18 | Fraud dispute |
| W62989 | A650747 | 30349 | GA | 1 | 2026-01-03 | Fraud dispute |
| W63016 | A618383 | 30093 | GA | 1 | 2025-12-13 | Held and cancelled, fraud confirmed |
| W63108 | A576421 | 33166 | FL | 1 | 2026-01-15 | Fraud dispute |
| W63264 | A190483 | 11221 | NY | 1 | 2025-12-19 | Held and cancelled, fraud confirmed |
| W57688 | look up |   |   |   |   | Fraud dispute 7/8/2025. Order is from May, so it is not in the export. List it only if it shipped |
| W57940 | look up |   |   |   |   | Fraud dispute 7/21/2025. Order is from June, so it is not in the export. List it only if it shipped |
| The dates keep the test honest. An address counts as blocked only from the day after its first dispute arrived, or four days after the order for ones we held and cancelled (the exact cancel date is not in the export). |   |   |   |   |   |   |
| That is why the list stops one order in the test, the third one to the Doral suite, and not the first two. |   |   |   |   |   |   |

**Sheet: Disputes**

| Dispute log, with how each case was counted |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pamela's log as received (disputes 7/1/2025 to 2/13/2026). Column N is added. Fraud codes: Visa 10.4, Amex F29, Mastercard 4837, Discover UA02. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case # | Dispute date | Order # | Order date | Network | Code | Reason | Amount | Fee | Outcome | Outcome date | Credited back | Notes | Counted as |
| TW-710551 | 2025-07-08 | W57688 | 2025-05-29 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 758.95 | 20 | Accepted | 2025-07-15 |   |   | Fraud, order before July |
| TW-710720 | 2025-07-21 | W57940 | 2025-06-12 | Amex | F29 | Card Not Present | 463.95 | 20 | Accepted | 2025-07-26 |   | Order was before I started this log | Fraud, order before July |
| TW-710828 | 2025-08-04 | W58102 | 2025-06-22 | Visa | 13.1 | Merchandise/Services Not Received | 219 | 20 | Won | 2025-09-13 | 219 | Delivered, signature | Not fraud |
| TW-710909 | 2025-08-19 | W58923 | 2025-07-31 | Amex | C08 | Goods/Services Not Received or Only Partially Received | 119.99 | 20 | Won | 2025-09-26 | 119.99 | UPS proof of delivery sent | Not fraud |
| TW-710957 | 2025-08-22 | W59070 | 2025-08-06 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 488.95 | 20 | Lost | 2025-09-29 |   | Cardholder says card stolen | Fraud loss |
| TW-711017 | 2025-08-25 | W58521 | 2025-07-14 | Amex | F29 | Card Not Present | 699 | 20 | Won | 2025-10-04 | 699 | Shipped to billing addr, 4+ orders with us. Sent order history, won | Fraud code, won |
| TW-711203 | 2025-09-09 | W59367 | 2025-08-19 | Mastercard | 4853 | Cardholder Dispute | 399.98 | 20 | Lost | 2025-10-19 |   | Lost in transit, UPS claim paid separately | Not fraud |
| TW-711217 | 2025-09-12 | W58582 | 2025-07-17 | Mastercard | 4837 | No Cardholder Authorization | 723.95 | 20 | Accepted | 2025-09-21 |   | Delivered Doral FL, cardholder in OH never ordered | Fraud loss |
| TW-711316 | 2025-09-15 | W59449 | 2025-08-22 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 279.72 | 20 | Accepted | 2025-09-19 |   |   | Fraud loss |
| TW-711457 | 2025-09-22 | W59593 | 2025-08-28 | Amex | F29 | Card Not Present | 902.95 | 20 | Accepted | 2025-09-26 |   | Doral FL again | Fraud loss |
| TW-711588 | 2025-09-25 | W59525 | 2025-08-25 | Discover | UA02 | Fraud - Card Not Present Transaction | 439 | 20 | Lost | 2025-11-11 |   | Shipped to billing addr. UPS left at door, no signature | Fraud loss, regular customer |
| TW-711755 | 2025-10-08 | W60196 | 2025-09-19 | Visa | 13.6 | Credit Not Processed | 549 | 20 | Accepted | 2025-10-13 |   | Our miss, refund was sitting in returns queue | Not fraud |
| TW-711788 | 2025-10-09 | W60211 | 2025-09-19 | Mastercard | 4837 | No Cardholder Authorization | 500 | 20 | Accepted | 2025-10-13 |   | E-gift, same email as the other two that night | Fraud loss |
| TW-711886 | 2025-10-23 | W59329 | 2025-08-16 | Amex | C31 | Goods/Services Not As Described | 229.99 | 20 | Accepted | 2025-10-28 |   | Fret buzz on guitar, should have just taken the return | Not fraud |
| TW-712040 | 2025-10-25 | W59259 | 2025-08-14 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 754.92 | 20 | Accepted | 2025-11-01 |   | Picked up Chamblee, 1 hr after order | Fraud loss |
| TW-712210 | 2025-11-01 | W59978 | 2025-09-11 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 648.95 | 20 | Lost | 2025-11-30 |   | Different name on ship-to | Fraud loss |
| TW-712233 | 2025-11-12 | W59729 | 2025-09-02 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 399.98 | 20 | Accepted | 2025-11-17 |   | Held for AVS, released after email reply | Fraud loss |
| TW-712343 | 2025-11-12 | W60210 | 2025-09-19 | Mastercard | 4837 | No Cardholder Authorization | 250 | 20 | Lost | 2025-12-18 |   | E-gift | Fraud loss |
| TW-712399 | 2025-11-13 | W59799 | 2025-09-05 | Discover | UA02 | Fraud - Card Not Present Transaction | 1078.92 | 20 | Lost | 2025-12-31 |   | Picked up Chamblee, only had order number | Fraud loss |
| TW-712527 | 2025-11-20 | W60208 | 2025-09-19 | Mastercard | 4837 | No Cardholder Authorization | 250 | 20 | Accepted | 2025-11-27 |   | E-gift, spent at Chamblee next day | Fraud loss |
| TW-712648 | 2025-11-20 | W61255 | 2025-10-27 | Visa | 13.3 | Not as Described or Defective Merchandise | 81.91 | 20 | Won | 2025-12-24 | 81.91 | Return window closed, sent policy | Not fraud |
| TW-712701 | 2025-11-25 | W61554 | 2025-11-06 | Amex | F29 | Card Not Present | 703.95 | 20 | Accepted | 2025-11-29 |   | No reply to our email before we responded | Fraud loss |
| TW-712757 | 2025-11-27 | W60675 | 2025-10-08 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 858.94 | 20 | Accepted | 2025-12-06 |   | Doral FL, same suite as before | Fraud loss |
| TW-712830 | 2025-11-28 | W60768 | 2025-10-11 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 799.18 | 20 | Accepted | 2025-12-04 |   | Picked up Chamblee | Fraud loss |
| TW-712856 | 2025-11-30 | W60384 | 2025-09-27 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 597.85 | 20 | Accepted | 2025-12-09 |   | Picked up Memorial, slip signed w/ different name | Fraud loss |
| TW-712897 | 2025-11-30 | W60876 | 2025-10-14 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 1199 | 20 | Lost | 2026-01-05 |   | Shipped to billing addr, no signature. Says never got it AND never ordered it | Fraud loss, regular customer |
| TW-712943 | 2025-12-02 | W60244 | 2025-09-21 | Mastercard | 4837 | No Cardholder Authorization | 549 | 20 | Won | 2026-01-08 | 549 | Long time customer. Spouse placed order, sent history and delivery photo | Fraud code, won |
| TW-713085 | 2025-12-02 | W60579 | 2025-10-05 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 439 | 20 | Accepted | 2025-12-10 |   | Cardholder says not theirs | Fraud loss |
| TW-713249 | 2025-12-02 | W61489 | 2025-11-05 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 300 | 20 | Accepted | 2025-12-10 |   | E-gift, same email as the other one | Fraud loss |
| TW-713278 | 2025-12-03 | W61487 | 2025-11-05 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 300 | 20 | Lost | 2026-01-10 |   | E-gift, redeemed online same morning | Fraud loss |
| TW-713467 | 2025-12-04 | W60303 | 2025-09-24 | Amex | F29 | Card Not Present | 726.94 | 20 | Lost | 2026-01-20 |   | Shipped to Norcross apt, cardholder lives Roswell | Fraud loss |
| TW-713578 | 2025-12-05 | W61754 | 2025-11-12 | Mastercard | 4837 | No Cardholder Authorization | 598.95 | 20 | Lost | 2026-01-02 |   | Newark addr, 2nd one | Fraud loss |
| TW-713617 | 2025-12-06 | W60887 | 2025-10-15 | Visa | 13.1 | Merchandise/Services Not Received | 109.99 | 20 | Won | 2026-01-08 | 109.99 | Delivered, photo sent | Not fraud |
| TW-713704 | 2025-12-07 | W61160 | 2025-10-24 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 1553.04 | 20 | Lost | 2026-01-22 |   | Picked up Chamblee. Slip not signed | Fraud loss |
| TW-713769 | 2025-12-07 | W61322 | 2025-10-30 | Amex | F29 | Card Not Present | 347.9 | 20 | Accepted | 2025-12-11 |   |   | Fraud loss |
| TW-713954 | 2025-12-10 | W62193 | 2025-11-25 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 2487.95 | 20 | Lost | 2026-01-11 |   | Was held, Omar reached a number on the order and released. Number was not the cardholders | Fraud loss |
| TW-714024 | 2025-12-11 | W61198 | 2025-10-26 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 150 | 20 | Lost | 2026-01-21 |   | E-gift | Fraud loss |
| TW-714144 | 2025-12-14 | W62216 | 2025-11-26 | Mastercard | 4853 | Cardholder Dispute | 624.98 | 20 | Accepted | 2025-12-21 |   | UPS lost it, BF week | Not fraud |
| TW-714179 | 2025-12-16 | W61292 | 2025-10-29 | Mastercard | 4837 | No Cardholder Authorization | 927.95 | 20 | Lost | 2026-01-23 |   | Newark addr | Fraud loss |
| TW-714260 | 2025-12-19 | W61612 | 2025-11-08 | Discover | UA02 | Fraud - Card Not Present Transaction | 1229.04 | 20 | Accepted | 2025-12-28 |   | Picked up Chamblee, same afternoon | Fraud loss |
| TW-714326 | 2025-12-21 | W60922 | 2025-10-16 | Mastercard | 4837 | No Cardholder Authorization | 923.95 | 20 | Lost | 2026-01-18 |   |   | Fraud loss |
| TW-714440 | 2025-12-21 | W62284 | 2025-11-27 | Visa | 12.6.1 | Duplicate Processing | 244.34 | 20 | Won | 2026-01-18 | 244.34 | Only charged once, sent settlement report | Not fraud |
| TW-714524 | 2025-12-25 | W62355 | 2025-11-28 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 723.95 | 20 | Accepted | 2026-01-01 |   | Black Friday order. Cardholder never heard of us | Fraud loss |
| TW-714624 | 2025-12-27 | W62510 | 2025-11-30 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 250 | 20 | Lost | 2026-02-04 |   | E-gift, same 4 | Fraud loss |
| TW-714648 | 2026-01-01 | W61705 | 2025-11-10 | Mastercard | 4837 | No Cardholder Authorization | 237.58 | 20 | Won | 2026-01-30 | 237.58 | Shipped to billing addr, 5th order or so. Sent history | Fraud code, won |
| TW-714712 | 2026-01-02 | W62989 | 2025-12-08 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 753.17 | 20 | Lost | 2026-02-11 |   |   | Fraud loss |
| TW-714726 | 2026-01-03 | W61794 | 2025-11-13 | Visa | 13.6 | Credit Not Processed | 139.99 | 20 | Accepted | 2026-01-11 |   | Return received 11/30, refund not keyed | Not fraud |
| TW-714844 | 2026-01-03 | W62509 | 2025-11-30 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 300 | 20 | Accepted | 2026-01-10 |   | E-gift, same 4 | Fraud loss |
| TW-714871 | 2026-01-04 | W62122 | 2025-11-23 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 463.95 | 20 | Accepted | 2026-01-13 |   | Ship-to same zip as billing, other apt no. | Fraud loss |
| TW-714980 | 2026-01-08 | W61987 | 2025-11-19 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 805.94 | 20 | Open |   |   |   | Fraud loss |
| TW-715118 | 2026-01-09 | W63400 | 2025-12-18 | Mastercard | 4853 | Cardholder Dispute | 169 | 20 | Won | 2026-02-12 | 169 | Delivered 12/23, photo sent | Not fraud |
| TW-715166 | 2026-01-12 | W63165 | 2025-12-13 | Amex | F29 | Card Not Present | 809.99 | 20 | Accepted | 2026-01-19 |   | Picked up Chamblee, cardholder is in Augusta | Fraud loss |
| TW-715185 | 2026-01-14 | W61934 | 2025-11-17 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 698 | 20 | Accepted | 2026-01-19 |   | Held for AVS, released after email reply | Fraud loss |
| TW-715258 | 2026-01-14 | W63108 | 2025-12-11 | Amex | F29 | Card Not Present | 784.93 | 20 | Open |   |   |   | Fraud loss |
| TW-715379 | 2026-01-15 | W62043 | 2025-11-21 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 299.99 | 20 | Accepted | 2026-01-24 |   |   | Fraud loss |
| TW-715420 | 2026-01-16 | W63380 | 2025-12-18 | Amex | F29 | Card Not Present | 500 | 20 | Accepted | 2026-01-25 |   | E-gift, spent at Chamblee 12/18 | Fraud loss |
| TW-715585 | 2026-01-17 | W62742 | 2025-12-03 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 927.95 | 20 | Accepted | 2026-01-23 |   |   | Fraud loss |

… (8 more rows in the original file)

**Sheet: Orders**

| All web orders, July to December 2025, with both rule sets run on each one |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to Y are the export (CVV left out). Columns Z to AJ are the test. Column AD is a fixed count worked out from the order times; the rest are live formulas. "Stopped" = held and cancelled as confirmed fraud. "Lost" = fraud dispute not won. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| order\_no | order\_date | order\_time | cust\_key | checkout | prior\_orders | pay\_type | card\_token | avs | bill\_zip | bill\_st | ship\_zip | ship\_st | ship\_addr\_key | delivery | dept |
| W58211 | 2025-07-01 | 10:22 | C77788 | Guest | 0 | Visa | tok\_a7272d18 | Y | 30044 | GA | 30044 | GA | A393355 | Ground | Live sound |
| W58212 | 2025-07-01 | 10:30 | C22426 | Account | 0 | Discover | tok\_96c90f9c | Y | 23220 | VA | 23220 | VA | A119849 | Ground | Live sound |
| W58213 | 2025-07-01 | 10:46 | C54300 | Account | 6 | Mastercard | tok\_f7bb8248 | Y | 30601 | GA | 30316 | GA | STORE | Pickup-MEM | Microphones |
| W58214 | 2025-07-01 | 10:50 | C50829 | Account | 2 | Discover | tok\_5381db51 | Y | 30032 | GA | 30316 | GA | STORE | Pickup-MEM | Accessories |
| W58215 | 2025-07-01 | 11:15 | C45674 | Account | 14 | Visa | tok\_eede18ab | Y | 21218 | MD | 21218 | MD | A668838 | Ground | Microphones |
| W58216 | 2025-07-01 | 11:25 | C72259 | Account | 2 | Visa | tok\_6bcc509b | Y | 61820 | IL | 61820 | IL | A174591 | Ground | Monitors |
| W58217 | 2025-07-01 | 11:45 | C68544 | Guest | 0 | Visa | tok\_f6446ca7 | Y | 30601 | GA | 30601 | GA | A298072 | Ground | Microphones |
| W58218 | 2025-07-01 | 12:37 | C62073 | Guest | 0 | Visa | tok\_dd8ee53f | Y | 30032 | GA | 30341 | GA | STORE | Pickup-CHB | Accessories |
| W58219 | 2025-07-01 | 13:27 | C43664 | Guest | 4 | Mastercard | tok\_35c01aca | Y | 30032 | GA | 30316 | GA | STORE | Pickup-MEM | Microphones |
| W58220 | 2025-07-01 | 15:04 | C58824 | Guest | 0 | Visa | tok\_ad10aa24 | Y | 29607 | SC | 29607 | SC | A181776 | Ground | Recording |
| W58221 | 2025-07-01 | 15:29 | C79989 | Account | 0 | Visa | tok\_b5cb2fa5 | Y | 31904 | GA | 31904 | GA | A855451 | Ground | Amps/Pedals |
| W58222 | 2025-07-01 | 16:43 | C44550 | Guest | 0 | Affirm |   |   | 52240 | IA | 52240 | IA | A787993 | Ground | Keys |
| W58223 | 2025-07-01 | 18:35 | C45840 | Guest | 0 | Mastercard | tok\_544213e9 | Z | 38104 | TN | 38104 | TN | A682391 | Ground | Accessories |
| W58224 | 2025-07-01 | 19:32 | C36191 | Account | 2 | Amex | tok\_6254f8e0 | Y | 19125 | PA | 19125 | PA | A116042 | Ground | Recording |
| W58225 | 2025-07-01 | 20:09 | C75035 | Guest | 9 | Discover | tok\_baf00deb | Z | 31401 | GA | 31401 | GA | A252971 | Ground | Recording |
| W58227 | 2025-07-01 | 21:07 | C67759 | Account | 1 | Visa | tok\_38026137 | Y | 30307 | GA | 30341 | GA | STORE | Pickup-CHB | Amps/Pedals |
| W58228 | 2025-07-01 | 22:46 | C71154 | Account | 1 | Mastercard | tok\_669ec222 | Z | 39202 | MS | 39202 | MS | A429959 | Ground | Accessories |
| W58230 | 2025-07-02 | 00:49 | C70504 | Guest | 0 | Visa | tok\_83deddb2 | Y | 30501 | GA | 30341 | GA | STORE | Pickup-CHB | Monitors |
| W58231 | 2025-07-02 | 08:26 | C77634 | Account | 4 | Mastercard | tok\_62af8e96 | Y | 31401 | GA | 31401 | GA | A319092 | Ground | Microphones |
| W58232 | 2025-07-02 | 10:12 | C22818 | Guest | 0 | Mastercard | tok\_b6c98f65 | Z | 45219 | OH | 45219 | OH | A427106 | Ground | Microphones |
| W58233 | 2025-07-02 | 12:25 | C24382 | Account | 0 | Visa | tok\_fc42b083 | Z | 30316 | GA | 30316 | GA | STORE | Pickup-MEM | Keys |
| W58235 | 2025-07-02 | 12:27 | C73359 | Account | 4 | Mastercard | tok\_f91038ab | Y | 33127 | FL | 33127 | FL | A575472 | Ground | Accessories |
| W58236 | 2025-07-02 | 12:28 | C40959 | Account | 1 | Mastercard | tok\_fbdb9976 | Y | 31201 | GA | 31201 | GA | A823322 | Ground | Amps/Pedals |
| W58237 | 2025-07-02 | 13:48 | C46327 | Guest | 0 | Visa | tok\_d045a652 | Y | 28801 | NC | 28801 | NC | A483306 | Ground | Accessories |
| W58239 | 2025-07-02 | 14:07 | C24505 | Account | 4 | Visa | tok\_2eca7803 | Y | 87106 | NM | 87106 | NM | A709597 | Ground | Recording |
| W58240 | 2025-07-02 | 14:12 | C57044 | Guest | 0 | PayPal |   |   | 37206 | TN | 37206 | TN | A663148 | Ground | Recording |
| W58242 | 2025-07-02 | 18:16 | C76533 | Account | 2 | Mastercard | tok\_5d0ea107 | Y | 80205 | CO | 80205 | CO | A217091 | Ground | Microphones |
| W58243 | 2025-07-02 | 18:44 | C55740 | Account | 2 | PayPal |   |   | 07030 | NJ | 07030 | NJ | A119396 | Ground | Recording |
| W58245 | 2025-07-02 | 19:15 | C21852 | Account | 2 | Visa | tok\_4e478d8c | Y | 30281 | GA | 30281 | GA | A969828 | Ground | Microphones |
| W58246 | 2025-07-02 | 19:55 | C45656 | Account | 1 | Visa | tok\_a2a9ec27 | Y | 30096 | GA | 30096 | GA | A973011 | Ground | Recording |
| W58247 | 2025-07-02 | 20:05 | C46923 | Account | 0 | Mastercard | tok\_87e03656 | Y | 33801 | FL | 33801 | FL | A940046 | Ground | Monitors |
| W58248 | 2025-07-02 | 20:31 | C76593 | Guest | 22 | Visa | tok\_6ebc9997 | Y | 30906 | GA | 30341 | GA | STORE | Pickup-CHB | Microphones |
| W58249 | 2025-07-02 | 20:34 | C79534 | Guest | 0 | Visa | tok\_dc7020b1 | Y | 30281 | GA |   |   |   | E-gift | Gift cards |
| W58250 | 2025-07-02 | 20:57 | C74611 | Account | 2 | Mastercard | tok\_30ea570c | Y | 37211 | TN | 37206 | TN | A854196 | Ground | Recording |
| W58251 | 2025-07-02 | 22:58 | C38656 | Account | 1 | Visa | tok\_d4669c30 | Y | 31201 | GA | 31201 | GA | A443168 | Ground | Recording |
| W58252 | 2025-07-03 | 07:10 | C65411 | Guest | 0 | Mastercard | tok\_318e0036 | Y | 35801 | AL | 35801 | AL | A638024 | Ground | Microphones |
| W58253 | 2025-07-03 | 09:31 | C63219 | Account | 14 | Mastercard | tok\_1150e63e | Y | 45219 | OH | 45219 | OH | A453580 | 2-Day | Monitors |
| W58254 | 2025-07-03 | 09:31 | C41277 | Account | 6 | Visa | tok\_83b56e74 | Y | 85013 | AZ | 85013 | AZ | A479620 | Ground | Amps/Pedals |
| W58255 | 2025-07-03 | 11:47 | C43623 | Guest | 2 | Visa | tok\_12ec609f | Y | 30075 | GA |   |   |   | E-gift | Gift cards |
| W58256 | 2025-07-03 | 11:50 | C27662 | Account | 0 | Visa | tok\_3e888406 | Y | 43202 | OH | 43202 | OH | A117147 | Overnight | Accessories |
| W58257 | 2025-07-03 | 11:51 | C35308 | Account | 6 | Visa | tok\_8c44c5eb | Y | 30064 | GA | 02130 | MA | A682291 | Ground | Accessories |
| W58258 | 2025-07-03 | 12:21 | C48283 | Guest | 0 | Visa | tok\_19874fca | Y | 61820 | IL | 61820 | IL | A461336 | Ground | Accessories |
| W58259 | 2025-07-03 | 12:28 | C68920 | Guest | 0 | Visa | tok\_09bef335 | Y | 30316 | GA | 30341 | GA | STORE | Pickup-CHB | Recording |
| W58260 | 2025-07-03 | 14:40 | C77172 | Guest | 0 | PayPal |   |   | 63118 | MO | 63118 | MO | A527086 | Ground | Live sound |
| W58261 | 2025-07-03 | 14:49 | C60711 | Guest | 0 | Mastercard | tok\_ee3460fe | Y | 30315 | GA | 30315 | GA | A366492 | Ground | Microphones |
| W58262 | 2025-07-03 | 16:52 | C55423 | Account | 3 | Visa | tok\_4678587b | Z | 30316 | GA | 30341 | GA | STORE | Pickup-CHB | Monitors |
| W58263 | 2025-07-03 | 17:37 | C78663 | Account | 1 | PayPal |   |   | 37206 | TN | 37206 | TN | A536522 | 2-Day | Recording |
| W58264 | 2025-07-03 | 18:58 | C53830 | Guest | 0 | Visa | tok\_f47f8f9d | N | 37919 | TN | 37919 | TN | A842220 | Ground | Amps/Pedals |
| W58266 | 2025-07-03 | 19:01 | C77396 | Account | 0 | PayPal |   |   | 37211 | TN | 37211 | TN | A148185 | Ground | Accessories |
| W58267 | 2025-07-03 | 19:44 | C52473 | Guest | 0 | Mastercard | tok\_9b1db579 | Y | 07030 | NJ | 07030 | NJ | A588146 | Ground | Recording |
| W58268 | 2025-07-03 | 21:21 | C77791 | Account | 0 | PayPal |   |   | 31904 | GA | 31904 | GA | A499404 | Ground | Monitors |
| W58269 | 2025-07-04 | 05:39 | C67905 | Account | 6 | PayPal |   |   | 30075 | GA | 30316 | GA | STORE | Pickup-MEM | Accessories |
| W58270 | 2025-07-04 | 07:24 | C73317 | Guest | 0 | Visa | tok\_ead74b79 | Z | 30331 | GA | 30316 | GA | STORE | Pickup-MEM | Monitors |
| W58271 | 2025-07-04 | 08:05 | C30737 | Account | 2 | Mastercard | tok\_1d7d78eb | Y | 30030 | GA | 30341 | GA | STORE | Pickup-CHB | Accessories |
| W58272 | 2025-07-04 | 08:19 | C49404 | Guest | 0 | Visa | tok\_88fd4b72 | Y | 85013 | AZ | 85013 | AZ | A418928 | Ground | Amps/Pedals |
| W58273 | 2025-07-04 | 08:55 | C76510 | Guest | 3 | PayPal |   |   | 30315 | GA | 31401 | GA | A734515 | Ground | Recording |
| W58274 | 2025-07-04 | 10:04 | C22694 | Guest | 0 | Amex | tok\_c49b1615 | Y | 30281 | GA | 30341 | GA | STORE | Pickup-CHB | Monitors |

… (4,647 more rows and more columns in the original file)
