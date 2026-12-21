# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CartHarbor\_Order\_Screen\_rule\_reference.pdf

[Open the file](inputs/CartHarbor_Order_Screen_rule_reference.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
CartHarbor Help Center   |   Order Screen, Standard plan   |   Updated January 2026
Page 1
Order Screen: rule reference
For stores on the Standard plan
How rules run
Order Screen checks each card order after the card is authorized and before the order is sent to fulfillment. Rules run
in the order you list them. The first rule that matches decides what happens, and later rules are not checked. Orders
that match no rule are approved. Reports and exports show only the rule that decided the order.
Standard plan stores can have up to 8 active rules. Each rule can have up to 4 conditions, and all of them must be
true. To get an "or", write a second rule. Each rule is switched on separately for Shipped, Pickup and E-gift orders.
New rules start with Shipped only.
Actions
Action
What happens
Allow
Approves the order and stops checking. Useful at the top of the list for customers you trust.
Hold
Keeps the order out of fulfillment until someone releases or cancels it. For Pickup orders the "ready" email
waits. For E-gift orders the code is not sent until release.
Step-up
Sends the shopper to their card issuer to confirm the purchase (3-D Secure) before the order is accepted.
Approved at once if it passes, refused if it fails. $0.15 per attempt. Across our stores about 8% of shoppers sent
to step-up do not finish. When step-up passes, liability for fraud-coded disputes generally moves to the card
issuer. Disputes about delivery or quality are not affected.
Cancel
Voids the authorization and emails the shopper.
Condition fields
Field
Choices
Notes and export column
Order total
>=, <, between
Includes tax and shipping. total
Delivery method
is / is not one of
Ground, 2-Day, Overnight, Pickup (by store), E-gift. delivery
Prior orders
=, >=, <
Orders completed under this email at least 24 hours before
this one, guest or account. prior_orders
Checkout type
Guest / Account
checkout
AVS result
is / is not one of
Y full match, Z ZIP only, A street only, N no match, U
unavailable. avs
Billing ZIP matches ship-to ZIP
Yes / No
For Pickup the ship-to is the store. Not available for E-gift.
bill_zip, ship_zip
Billing state matches ship-to state
Yes / No
Same notes. bill_st, ship_st
Department
is / is not one of
Department of the highest-value line. dept
Largest line quantity
>=, <
max_line_qty
Different cards used by this email, last
24 hours
>=
Counts this order. cust_key, card_token
Orders to this ship-to address, last 30
days
>=
Counts this order. ship_addr_key
Ship-to address is on block list
Yes / No
You keep the list, up to 500 addresses. Empty until you add
to it.
Good to know
Order Screen sees card orders only. PayPal and Affirm orders are passed straight through, and step-up cannot be
used on them.

--- page 2 of 2 ---
CartHarbor Help Center   |   Order Screen, Standard plan   |   Updated January 2026
Page 2
In exports, cust_key stands for the email address, card_token for the card and ship_addr_key for the full street
address including any suite. The same key always means the same email, card or address. Pickup orders show
STORE in place of an address key.
Rule changes take effect as soon as you save. Orders already placed are not rechecked.
```

## WS-3\_Web\_Order\_Screening\_Rules\_2024-06.docx

[Open the file](inputs/WS-3_Web_Order_Screening_Rules_2024-06.docx) · Word document, 38 KB

**Web Order Screening Rules**

Ormewood Music & Pro Audio \| Sheet WS-3 \| In effect June 10, 2024 \| Approved: L. Bradley \| Keyed by: B. Rose

These are the rules switched on in CartHarbor Order Screen. Rules run top to bottom and the first match wins.

**Rules**

[TABLE]

**Not screened**

- Store pickup orders. The customer gives the order number at the counter and signs the pickup slip. Our promise on the site is ready in 2 hours during store hours.

- E-gift cards. The code is emailed as soon as the card is approved.

- PayPal and Affirm orders. They carry the fraud risk on those.

- CVV mismatch never gets this far. The gateway declines it.

- We only ship inside the U.S.

**Working a hold**

Web orders lead works the hold queue Monday to Saturday, first thing and again after lunch. Call the phone number on the order, then email if nobody picks up. Cancel after 3 days with no answer. Enter a result code every time.

| **Result code** | **Meaning**                                                    |
|-----------------|----------------------------------------------------------------|
| HELD-REL        | Released and shipped                                           |
| HELD-CXF        | Cancelled, fraud confirmed by the cardholder or their bank     |
| HELD-CXC        | Cancelled because the customer asked, usually tired of waiting |
| HELD-NR         | Cancelled, no response in 3 days                               |
| PASS            | Went through screening, no rule matched                        |
| NOT SCREENED    | Outside the rules, see above                                   |

**Change log**

| **Date**  | **Change**                 | **By**  |
|-----------|----------------------------|---------|
| 3/4/2019  | R1 set up                  | R. Tran |
| 9/20/2021 | R4 added                   | R. Tran |
| 2/7/2022  | R2 added                   | R. Tran |
| 6/10/2024 | R3 added. No other changes | B. Rose |

## web\_card\_dispute\_log.xlsx

[Open the file](inputs/web_card_dispute_log.xlsx) · Excel workbook, 12 KB

**Sheet: Disputes**

| Ormewood Music &amp; Pro Audio - web card disputes |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Disputes received 7/1/2025 - 2/13/2026. From the Tidewell Payments portal, my notes on the right. P. Romero |   |   |   |   |   |   |   |   |   |   |   |   |
| Case # | Dispute date | Order # | Order date | Network | Code | Reason | Amount | Fee | Outcome | Outcome date | Credited back | Notes |
| TW-710551 | 2025-07-08 | W57688 | 2025-05-29 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 758.95 | 20 | Accepted | 2025-07-15 |   |   |
| TW-710720 | 2025-07-21 | W57940 | 2025-06-12 | Amex | F29 | Card Not Present | 463.95 | 20 | Accepted | 2025-07-26 |   | Order was before I started this log |
| TW-710828 | 2025-08-04 | W58102 | 2025-06-22 | Visa | 13.1 | Merchandise/Services Not Received | 219 | 20 | Won | 2025-09-13 | 219 | Delivered, signature |
| TW-710909 | 2025-08-19 | W58923 | 2025-07-31 | Amex | C08 | Goods/Services Not Received or Only Partially Received | 119.99 | 20 | Won | 2025-09-26 | 119.99 | UPS proof of delivery sent |
| TW-710957 | 2025-08-22 | W59070 | 2025-08-06 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 488.95 | 20 | Lost | 2025-09-29 |   | Cardholder says card stolen |
| TW-711017 | 2025-08-25 | W58521 | 2025-07-14 | Amex | F29 | Card Not Present | 699 | 20 | Won | 2025-10-04 | 699 | Shipped to billing addr, 4+ orders with us. Sent order history, won |
| TW-711203 | 2025-09-09 | W59367 | 2025-08-19 | Mastercard | 4853 | Cardholder Dispute | 399.98 | 20 | Lost | 2025-10-19 |   | Lost in transit, UPS claim paid separately |
| TW-711217 | 2025-09-12 | W58582 | 2025-07-17 | Mastercard | 4837 | No Cardholder Authorization | 723.95 | 20 | Accepted | 2025-09-21 |   | Delivered Doral FL, cardholder in OH never ordered |
| TW-711316 | 2025-09-15 | W59449 | 2025-08-22 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 279.72 | 20 | Accepted | 2025-09-19 |   |   |
| TW-711457 | 2025-09-22 | W59593 | 2025-08-28 | Amex | F29 | Card Not Present | 902.95 | 20 | Accepted | 2025-09-26 |   | Doral FL again |
| TW-711588 | 2025-09-25 | W59525 | 2025-08-25 | Discover | UA02 | Fraud - Card Not Present Transaction | 439 | 20 | Lost | 2025-11-11 |   | Shipped to billing addr. UPS left at door, no signature |
| TW-711755 | 2025-10-08 | W60196 | 2025-09-19 | Visa | 13.6 | Credit Not Processed | 549 | 20 | Accepted | 2025-10-13 |   | Our miss, refund was sitting in returns queue |
| TW-711788 | 2025-10-09 | W60211 | 2025-09-19 | Mastercard | 4837 | No Cardholder Authorization | 500 | 20 | Accepted | 2025-10-13 |   | E-gift, same email as the other two that night |
| TW-711886 | 2025-10-23 | W59329 | 2025-08-16 | Amex | C31 | Goods/Services Not As Described | 229.99 | 20 | Accepted | 2025-10-28 |   | Fret buzz on guitar, should have just taken the return |
| TW-712040 | 2025-10-25 | W59259 | 2025-08-14 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 754.92 | 20 | Accepted | 2025-11-01 |   | Picked up Chamblee, 1 hr after order |
| TW-712210 | 2025-11-01 | W59978 | 2025-09-11 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 648.95 | 20 | Lost | 2025-11-30 |   | Different name on ship-to |
| TW-712233 | 2025-11-12 | W59729 | 2025-09-02 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 399.98 | 20 | Accepted | 2025-11-17 |   | Held for AVS, released after email reply |
| TW-712343 | 2025-11-12 | W60210 | 2025-09-19 | Mastercard | 4837 | No Cardholder Authorization | 250 | 20 | Lost | 2025-12-18 |   | E-gift |
| TW-712399 | 2025-11-13 | W59799 | 2025-09-05 | Discover | UA02 | Fraud - Card Not Present Transaction | 1078.92 | 20 | Lost | 2025-12-31 |   | Picked up Chamblee, only had order number |
| TW-712527 | 2025-11-20 | W60208 | 2025-09-19 | Mastercard | 4837 | No Cardholder Authorization | 250 | 20 | Accepted | 2025-11-27 |   | E-gift, spent at Chamblee next day |
| TW-712648 | 2025-11-20 | W61255 | 2025-10-27 | Visa | 13.3 | Not as Described or Defective Merchandise | 81.91 | 20 | Won | 2025-12-24 | 81.91 | Return window closed, sent policy |
| TW-712701 | 2025-11-25 | W61554 | 2025-11-06 | Amex | F29 | Card Not Present | 703.95 | 20 | Accepted | 2025-11-29 |   | No reply to our email before we responded |
| TW-712757 | 2025-11-27 | W60675 | 2025-10-08 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 858.94 | 20 | Accepted | 2025-12-06 |   | Doral FL, same suite as before |
| TW-712830 | 2025-11-28 | W60768 | 2025-10-11 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 799.18 | 20 | Accepted | 2025-12-04 |   | Picked up Chamblee |
| TW-712856 | 2025-11-30 | W60384 | 2025-09-27 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 597.85 | 20 | Accepted | 2025-12-09 |   | Picked up Memorial, slip signed w/ different name |
| TW-712897 | 2025-11-30 | W60876 | 2025-10-14 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 1199 | 20 | Lost | 2026-01-05 |   | Shipped to billing addr, no signature. Says never got it AND never ordered it |
| TW-712943 | 2025-12-02 | W60244 | 2025-09-21 | Mastercard | 4837 | No Cardholder Authorization | 549 | 20 | Won | 2026-01-08 | 549 | Long time customer. Spouse placed order, sent history and delivery photo |
| TW-713085 | 2025-12-02 | W60579 | 2025-10-05 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 439 | 20 | Accepted | 2025-12-10 |   | Cardholder says not theirs |
| TW-713249 | 2025-12-02 | W61489 | 2025-11-05 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 300 | 20 | Accepted | 2025-12-10 |   | E-gift, same email as the other one |
| TW-713278 | 2025-12-03 | W61487 | 2025-11-05 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 300 | 20 | Lost | 2026-01-10 |   | E-gift, redeemed online same morning |
| TW-713467 | 2025-12-04 | W60303 | 2025-09-24 | Amex | F29 | Card Not Present | 726.94 | 20 | Lost | 2026-01-20 |   | Shipped to Norcross apt, cardholder lives Roswell |
| TW-713578 | 2025-12-05 | W61754 | 2025-11-12 | Mastercard | 4837 | No Cardholder Authorization | 598.95 | 20 | Lost | 2026-01-02 |   | Newark addr, 2nd one |
| TW-713617 | 2025-12-06 | W60887 | 2025-10-15 | Visa | 13.1 | Merchandise/Services Not Received | 109.99 | 20 | Won | 2026-01-08 | 109.99 | Delivered, photo sent |
| TW-713704 | 2025-12-07 | W61160 | 2025-10-24 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 1553.04 | 20 | Lost | 2026-01-22 |   | Picked up Chamblee. Slip not signed |
| TW-713769 | 2025-12-07 | W61322 | 2025-10-30 | Amex | F29 | Card Not Present | 347.9 | 20 | Accepted | 2025-12-11 |   |   |
| TW-713954 | 2025-12-10 | W62193 | 2025-11-25 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 2487.95 | 20 | Lost | 2026-01-11 |   | Was held, Omar reached a number on the order and released. Number was not the cardholders |
| TW-714024 | 2025-12-11 | W61198 | 2025-10-26 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 150 | 20 | Lost | 2026-01-21 |   | E-gift |
| TW-714144 | 2025-12-14 | W62216 | 2025-11-26 | Mastercard | 4853 | Cardholder Dispute | 624.98 | 20 | Accepted | 2025-12-21 |   | UPS lost it, BF week |
| TW-714179 | 2025-12-16 | W61292 | 2025-10-29 | Mastercard | 4837 | No Cardholder Authorization | 927.95 | 20 | Lost | 2026-01-23 |   | Newark addr |
| TW-714260 | 2025-12-19 | W61612 | 2025-11-08 | Discover | UA02 | Fraud - Card Not Present Transaction | 1229.04 | 20 | Accepted | 2025-12-28 |   | Picked up Chamblee, same afternoon |
| TW-714326 | 2025-12-21 | W60922 | 2025-10-16 | Mastercard | 4837 | No Cardholder Authorization | 923.95 | 20 | Lost | 2026-01-18 |   |   |
| TW-714440 | 2025-12-21 | W62284 | 2025-11-27 | Visa | 12.6.1 | Duplicate Processing | 244.34 | 20 | Won | 2026-01-18 | 244.34 | Only charged once, sent settlement report |
| TW-714524 | 2025-12-25 | W62355 | 2025-11-28 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 723.95 | 20 | Accepted | 2026-01-01 |   | Black Friday order. Cardholder never heard of us |
| TW-714624 | 2025-12-27 | W62510 | 2025-11-30 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 250 | 20 | Lost | 2026-02-04 |   | E-gift, same 4 |
| TW-714648 | 2026-01-01 | W61705 | 2025-11-10 | Mastercard | 4837 | No Cardholder Authorization | 237.58 | 20 | Won | 2026-01-30 | 237.58 | Shipped to billing addr, 5th order or so. Sent history |
| TW-714712 | 2026-01-02 | W62989 | 2025-12-08 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 753.17 | 20 | Lost | 2026-02-11 |   |   |
| TW-714726 | 2026-01-03 | W61794 | 2025-11-13 | Visa | 13.6 | Credit Not Processed | 139.99 | 20 | Accepted | 2026-01-11 |   | Return received 11/30, refund not keyed |
| TW-714844 | 2026-01-03 | W62509 | 2025-11-30 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 300 | 20 | Accepted | 2026-01-10 |   | E-gift, same 4 |
| TW-714871 | 2026-01-04 | W62122 | 2025-11-23 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 463.95 | 20 | Accepted | 2026-01-13 |   | Ship-to same zip as billing, other apt no. |
| TW-714980 | 2026-01-08 | W61987 | 2025-11-19 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 805.94 | 20 | Open |   |   |   |
| TW-715118 | 2026-01-09 | W63400 | 2025-12-18 | Mastercard | 4853 | Cardholder Dispute | 169 | 20 | Won | 2026-02-12 | 169 | Delivered 12/23, photo sent |
| TW-715166 | 2026-01-12 | W63165 | 2025-12-13 | Amex | F29 | Card Not Present | 809.99 | 20 | Accepted | 2026-01-19 |   | Picked up Chamblee, cardholder is in Augusta |
| TW-715185 | 2026-01-14 | W61934 | 2025-11-17 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 698 | 20 | Accepted | 2026-01-19 |   | Held for AVS, released after email reply |
| TW-715258 | 2026-01-14 | W63108 | 2025-12-11 | Amex | F29 | Card Not Present | 784.93 | 20 | Open |   |   |   |
| TW-715379 | 2026-01-15 | W62043 | 2025-11-21 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 299.99 | 20 | Accepted | 2026-01-24 |   |   |
| TW-715420 | 2026-01-16 | W63380 | 2025-12-18 | Amex | F29 | Card Not Present | 500 | 20 | Accepted | 2026-01-25 |   | E-gift, spent at Chamblee 12/18 |
| TW-715585 | 2026-01-17 | W62742 | 2025-12-03 | Visa | 10.4 | Other Fraud - Card-Absent Environment | 927.95 | 20 | Accepted | 2026-01-23 |   |   |

… (8 more rows in the original file)

**Sheet: Costs**

| What things cost us |   |   |
|---|---|---|
| Item | Figure | Where it comes from |
| Dispute fee, each (win or lose) | 20 | Tidewell statement |
| Web gross margin, all depts | 0.24 | 2025 year end. After freight-in, before payroll |
| Time to work one hold (minutes) | 10 | Omar's average |
| Omar, loaded hourly cost | 27 | Wage + taxes + benefits |
| Outcome: Accepted = we did not fight it. Lost = we responded and lost. Either way the sale amount is gone. Open = waiting on the bank, money is out until they decide. |   |   |
| PayPal and Affirm settle their own fraud claims and none came back to us in this period, so they are not in this log. |   |   |
| Store (chip) card disputes are in a separate log. There were 2 all year. |   |   |

## web\_orders\_2025-07\_to\_2025-12.csv

[Open the file](inputs/web_orders_2025-07_to_2025-12.csv) · CSV table, 816 KB

| order\_no | order\_date | order\_time | cust\_key | checkout | prior\_orders | pay\_type | card\_token | avs | cvv | bill\_zip | bill\_st | ship\_zip | ship\_st | ship\_addr\_key | delivery |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W58211 | 2025-07-01 | 10:22 | C77788 | Guest | 0 | Visa | tok\_a7272d18 | Y | M | 30044 | GA | 30044 | GA | A393355 | Ground |
| W58212 | 2025-07-01 | 10:30 | C22426 | Account | 0 | Discover | tok\_96c90f9c | Y | M | 23220 | VA | 23220 | VA | A119849 | Ground |
| W58213 | 2025-07-01 | 10:46 | C54300 | Account | 6 | Mastercard | tok\_f7bb8248 | Y | M | 30601 | GA | 30316 | GA | STORE | Pickup-MEM |
| W58214 | 2025-07-01 | 10:50 | C50829 | Account | 2 | Discover | tok\_5381db51 | Y | M | 30032 | GA | 30316 | GA | STORE | Pickup-MEM |
| W58215 | 2025-07-01 | 11:15 | C45674 | Account | 14 | Visa | tok\_eede18ab | Y | M | 21218 | MD | 21218 | MD | A668838 | Ground |
| W58216 | 2025-07-01 | 11:25 | C72259 | Account | 2 | Visa | tok\_6bcc509b | Y | M | 61820 | IL | 61820 | IL | A174591 | Ground |
| W58217 | 2025-07-01 | 11:45 | C68544 | Guest | 0 | Visa | tok\_f6446ca7 | Y | M | 30601 | GA | 30601 | GA | A298072 | Ground |
| W58218 | 2025-07-01 | 12:37 | C62073 | Guest | 0 | Visa | tok\_dd8ee53f | Y | M | 30032 | GA | 30341 | GA | STORE | Pickup-CHB |
| W58219 | 2025-07-01 | 13:27 | C43664 | Guest | 4 | Mastercard | tok\_35c01aca | Y | M | 30032 | GA | 30316 | GA | STORE | Pickup-MEM |
| W58220 | 2025-07-01 | 15:04 | C58824 | Guest | 0 | Visa | tok\_ad10aa24 | Y | M | 29607 | SC | 29607 | SC | A181776 | Ground |
| W58221 | 2025-07-01 | 15:29 | C79989 | Account | 0 | Visa | tok\_b5cb2fa5 | Y | M | 31904 | GA | 31904 | GA | A855451 | Ground |
| W58222 | 2025-07-01 | 16:43 | C44550 | Guest | 0 | Affirm |   |   |   | 52240 | IA | 52240 | IA | A787993 | Ground |
| W58223 | 2025-07-01 | 18:35 | C45840 | Guest | 0 | Mastercard | tok\_544213e9 | Z | M | 38104 | TN | 38104 | TN | A682391 | Ground |
| W58224 | 2025-07-01 | 19:32 | C36191 | Account | 2 | Amex | tok\_6254f8e0 | Y | M | 19125 | PA | 19125 | PA | A116042 | Ground |
| W58225 | 2025-07-01 | 20:09 | C75035 | Guest | 9 | Discover | tok\_baf00deb | Z | M | 31401 | GA | 31401 | GA | A252971 | Ground |
| W58227 | 2025-07-01 | 21:07 | C67759 | Account | 1 | Visa | tok\_38026137 | Y | M | 30307 | GA | 30341 | GA | STORE | Pickup-CHB |
| W58228 | 2025-07-01 | 22:46 | C71154 | Account | 1 | Mastercard | tok\_669ec222 | Z | M | 39202 | MS | 39202 | MS | A429959 | Ground |
| W58230 | 2025-07-02 | 00:49 | C70504 | Guest | 0 | Visa | tok\_83deddb2 | Y | M | 30501 | GA | 30341 | GA | STORE | Pickup-CHB |
| W58231 | 2025-07-02 | 08:26 | C77634 | Account | 4 | Mastercard | tok\_62af8e96 | Y | M | 31401 | GA | 31401 | GA | A319092 | Ground |
| W58232 | 2025-07-02 | 10:12 | C22818 | Guest | 0 | Mastercard | tok\_b6c98f65 | Z | M | 45219 | OH | 45219 | OH | A427106 | Ground |
| W58233 | 2025-07-02 | 12:25 | C24382 | Account | 0 | Visa | tok\_fc42b083 | Z | M | 30316 | GA | 30316 | GA | STORE | Pickup-MEM |
| W58235 | 2025-07-02 | 12:27 | C73359 | Account | 4 | Mastercard | tok\_f91038ab | Y | M | 33127 | FL | 33127 | FL | A575472 | Ground |
| W58236 | 2025-07-02 | 12:28 | C40959 | Account | 1 | Mastercard | tok\_fbdb9976 | Y | M | 31201 | GA | 31201 | GA | A823322 | Ground |
| W58237 | 2025-07-02 | 13:48 | C46327 | Guest | 0 | Visa | tok\_d045a652 | Y | M | 28801 | NC | 28801 | NC | A483306 | Ground |
| W58239 | 2025-07-02 | 14:07 | C24505 | Account | 4 | Visa | tok\_2eca7803 | Y | M | 87106 | NM | 87106 | NM | A709597 | Ground |
| W58240 | 2025-07-02 | 14:12 | C57044 | Guest | 0 | PayPal |   |   |   | 37206 | TN | 37206 | TN | A663148 | Ground |
| W58242 | 2025-07-02 | 18:16 | C76533 | Account | 2 | Mastercard | tok\_5d0ea107 | Y | M | 80205 | CO | 80205 | CO | A217091 | Ground |
| W58243 | 2025-07-02 | 18:44 | C55740 | Account | 2 | PayPal |   |   |   | 07030 | NJ | 07030 | NJ | A119396 | Ground |
| W58245 | 2025-07-02 | 19:15 | C21852 | Account | 2 | Visa | tok\_4e478d8c | Y | P | 30281 | GA | 30281 | GA | A969828 | Ground |
| W58246 | 2025-07-02 | 19:55 | C45656 | Account | 1 | Visa | tok\_a2a9ec27 | Y | M | 30096 | GA | 30096 | GA | A973011 | Ground |
| W58247 | 2025-07-02 | 20:05 | C46923 | Account | 0 | Mastercard | tok\_87e03656 | Y | M | 33801 | FL | 33801 | FL | A940046 | Ground |
| W58248 | 2025-07-02 | 20:31 | C76593 | Guest | 22 | Visa | tok\_6ebc9997 | Y | M | 30906 | GA | 30341 | GA | STORE | Pickup-CHB |
| W58249 | 2025-07-02 | 20:34 | C79534 | Guest | 0 | Visa | tok\_dc7020b1 | Y | M | 30281 | GA |   |   |   | E-gift |
| W58250 | 2025-07-02 | 20:57 | C74611 | Account | 2 | Mastercard | tok\_30ea570c | Y | M | 37211 | TN | 37206 | TN | A854196 | Ground |
| W58251 | 2025-07-02 | 22:58 | C38656 | Account | 1 | Visa | tok\_d4669c30 | Y | M | 31201 | GA | 31201 | GA | A443168 | Ground |
| W58252 | 2025-07-03 | 07:10 | C65411 | Guest | 0 | Mastercard | tok\_318e0036 | Y | M | 35801 | AL | 35801 | AL | A638024 | Ground |
| W58253 | 2025-07-03 | 09:31 | C63219 | Account | 14 | Mastercard | tok\_1150e63e | Y | M | 45219 | OH | 45219 | OH | A453580 | 2-Day |
| W58254 | 2025-07-03 | 09:31 | C41277 | Account | 6 | Visa | tok\_83b56e74 | Y | M | 85013 | AZ | 85013 | AZ | A479620 | Ground |
| W58255 | 2025-07-03 | 11:47 | C43623 | Guest | 2 | Visa | tok\_12ec609f | Y | M | 30075 | GA |   |   |   | E-gift |
| W58256 | 2025-07-03 | 11:50 | C27662 | Account | 0 | Visa | tok\_3e888406 | Y | U | 43202 | OH | 43202 | OH | A117147 | Overnight |
| W58257 | 2025-07-03 | 11:51 | C35308 | Account | 6 | Visa | tok\_8c44c5eb | Y | M | 30064 | GA | 02130 | MA | A682291 | Ground |
| W58258 | 2025-07-03 | 12:21 | C48283 | Guest | 0 | Visa | tok\_19874fca | Y | M | 61820 | IL | 61820 | IL | A461336 | Ground |
| W58259 | 2025-07-03 | 12:28 | C68920 | Guest | 0 | Visa | tok\_09bef335 | Y | M | 30316 | GA | 30341 | GA | STORE | Pickup-CHB |
| W58260 | 2025-07-03 | 14:40 | C77172 | Guest | 0 | PayPal |   |   |   | 63118 | MO | 63118 | MO | A527086 | Ground |
| W58261 | 2025-07-03 | 14:49 | C60711 | Guest | 0 | Mastercard | tok\_ee3460fe | Y | M | 30315 | GA | 30315 | GA | A366492 | Ground |
| W58262 | 2025-07-03 | 16:52 | C55423 | Account | 3 | Visa | tok\_4678587b | Z | M | 30316 | GA | 30341 | GA | STORE | Pickup-CHB |
| W58263 | 2025-07-03 | 17:37 | C78663 | Account | 1 | PayPal |   |   |   | 37206 | TN | 37206 | TN | A536522 | 2-Day |
| W58264 | 2025-07-03 | 18:58 | C53830 | Guest | 0 | Visa | tok\_f47f8f9d | N | M | 37919 | TN | 37919 | TN | A842220 | Ground |
| W58266 | 2025-07-03 | 19:01 | C77396 | Account | 0 | PayPal |   |   |   | 37211 | TN | 37211 | TN | A148185 | Ground |
| W58267 | 2025-07-03 | 19:44 | C52473 | Guest | 0 | Mastercard | tok\_9b1db579 | Y | M | 07030 | NJ | 07030 | NJ | A588146 | Ground |
| W58268 | 2025-07-03 | 21:21 | C77791 | Account | 0 | PayPal |   |   |   | 31904 | GA | 31904 | GA | A499404 | Ground |
| W58269 | 2025-07-04 | 05:39 | C67905 | Account | 6 | PayPal |   |   |   | 30075 | GA | 30316 | GA | STORE | Pickup-MEM |
| W58270 | 2025-07-04 | 07:24 | C73317 | Guest | 0 | Visa | tok\_ead74b79 | Z | M | 30331 | GA | 30316 | GA | STORE | Pickup-MEM |
| W58271 | 2025-07-04 | 08:05 | C30737 | Account | 2 | Mastercard | tok\_1d7d78eb | Y | M | 30030 | GA | 30341 | GA | STORE | Pickup-CHB |
| W58272 | 2025-07-04 | 08:19 | C49404 | Guest | 0 | Visa | tok\_88fd4b72 | Y | M | 85013 | AZ | 85013 | AZ | A418928 | Ground |
| W58273 | 2025-07-04 | 08:55 | C76510 | Guest | 3 | PayPal |   |   |   | 30315 | GA | 31401 | GA | A734515 | Ground |
| W58274 | 2025-07-04 | 10:04 | C22694 | Guest | 0 | Amex | tok\_c49b1615 | Y | M | 30281 | GA | 30341 | GA | STORE | Pickup-CHB |
| W58275 | 2025-07-04 | 10:09 | C55539 | Guest | 0 | Visa | tok\_09aa9034 | Y | M | 36830 | AL | 36830 | AL | A698133 | Ground |
| W58276 | 2025-07-04 | 11:28 | C50391 | Account | 6 | Visa | tok\_6a5e6a3b | Y | M | 33801 | FL | 33801 | FL | A595301 | Ground |

… (4,645 more rows and more columns in the original file)
