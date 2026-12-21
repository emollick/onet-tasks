# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AR-14\_Customer\_Deductions\_rev6.docx

[Open the file](inputs/AR-14_Customer_Deductions_rev6.docx) · Word document, 38 KB

#### AR-14 Customer Deductions

Maple Fork Foods, Inc. \| Finance procedures manual \| Revision 6, effective August 2, 2021  
Owner: Credit and Collections Manager \| Approved: A. Sandoval, Controller

##### 1. Purpose

This procedure covers short payments taken by customers against our invoices. It tells the deductions desk how to code, research, dispute and close each line.

##### 2. Who does what

Deductions analysts log, research, dispute and close lines, and apply customer cash from the lockbox and ACH files. The Credit and Collections Manager assigns work and signs write-offs. Transportation holds bills of lading and delivery receipts. Sales Planning holds deal sheets and the deal tracker.

##### 3. Logging

Log each deduction on the day the remittance is posted. Assign the next D number, our reason code and an analyst. Copy the customer claim number and description as the customer wrote them. One log line per claim line.

| **Reason** | **Meaning**                                               |
|------------|-----------------------------------------------------------|
| PR         | Promotion, ad, scan, slotting or other trade allowance    |
| SH         | Shortage                                                  |
| DM         | Damage, in transit or reclaimed from stores (unsaleables) |
| PX         | Price difference                                          |
| CF         | Compliance fine (late delivery, OTIF, must-arrive-by)     |

##### 4. Small lines

Write off any line at or under \$100 to 6420 within one week. No research is needed, whatever the reason code. Close code 30.

##### 5. Promotions

5.1 Ask the account manager for the signed deal sheet. Follow up weekly.

5.2 When the deal sheet arrives, compare the claim to the deal tracker: deal number, customer, balance left.

5.3 If it agrees, clear the line to 2150 Accrued trade. Close code 10. If the deal sheet has not arrived in 45 days, write the line off to 6420. Close code 31.

##### 6. Shortage and damage

Pull the bill of lading and the delivery receipt (POD).

If the POD shows the shortage or damage, issue a credit to 4050 Returns and allowances. Close code 40.

If there is no POD on file, which includes customer pickups, we have nothing to contest the claim with. Issue a credit to 4050. Close code 40.

If the POD is clean, dispute the line.

Unsaleables reclaimed from stores have no invoice reference. Issue a credit to 4050.

##### 7. Price

Compare the price on the invoice to the current price list. If the invoice matches the list, dispute the line. If the customer claims a special price and Sales confirms it, issue a credit to 4050.

##### 8. Compliance fines

Compare the delivered date to the must-arrive-by date. If we were late, write off to 6420. If not, dispute.

##### 9. Disputes

Work the open list oldest first. Build the packet (claim, invoice, BOL, POD or price letter) and submit it through the customer portal or by email. Follow up every two weeks. Record the outcome as REPAID, PARTIAL or DENIED. Write any unpaid balance off to 6420 (code 21 for part-paid, code 32 for denied, or too old to pursue).

##### 10. Sign-off

| **Write-off or credit, per line** | **Sign-off**                   |
|-----------------------------------|--------------------------------|
| Up to \$500                       | Analyst, own login             |
| \$500.01 to \$5,000               | Credit and Collections Manager |
| Over \$5,000                      | Controller                     |

##### 11. Reporting

The Credit and Collections Manager issues the deductions scorecard by the tenth of each month: lines and dollars received, open balance, win rate and charges to 6420.

##### Appendix A. Codes in the log and the shipment extract

| **Field or code** | **Meaning**                                                                      |
|-------------------|----------------------------------------------------------------------------------|
| 10                | Cleared to 2150 Accrued trade                                                    |
| 20 / 21           | Repaid in full / repaid in part, balance to 6420                                 |
| 30                | Small line written off to 6420                                                   |
| 31                | No support, written off to 6420                                                  |
| 32                | Denied or too old, written off to 6420                                           |
| 40                | Credit issued to 4050                                                            |
| PPD               | Prepaid. We hire and pay the carrier                                             |
| CPU               | Customer pickup. Customer sends its own truck or carrier to our dock             |
| DRV               | Driver counted the load at our dock                                              |
| SLC               | Shipper's load and count. We loaded and sealed the trailer; driver did not count |
| seal_intact       | Y if the seal number at delivery matched the BOL                                 |
| bol_signed        | What the driver wrote on the BOL at our dock                                     |
| pod_notation      | What the receiver wrote on the delivery receipt                                  |
| must_arrive_by    | Customer requested arrival date on the purchase order                            |

## AR\_deduction\_log\_FY25.csv

[Open the file](inputs/AR_deduction_log_FY25.csv) · CSV table, 415 KB

| ded\_no | cust\_no | customer | cust\_ref | ded\_date | reason | cust\_desc | invoice\_no | deal\_no | cases | amount | analyst | dispute\_date | outcome | repaid\_amt | repaid\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D40001 | C1010 | Hearthland Stores | HS-880021 | 2025-02-03 | SH | QTY VARIANCE | 419389 |   | 9 | 285.75 | AP | 2025-02-19 | REPAID | 285.75 | 2025-03-17 |
| D40002 | C1010 | Hearthland Stores | HS-880070 | 2025-02-03 | DM | RECLAIM CTR UNSALEABLE |   |   | 7 | 184.8 | YS |   |   |   |   |
| D40003 | C1010 | Hearthland Stores | HS-880091 | 2025-02-03 | DM | TRANSIT DMG | 419514 |   | 8 | 254.0 | YS | 2025-02-28 | REPAID | 254.0 | 2025-03-21 |
| D40004 | C1010 | Hearthland Stores | HS-880105 | 2025-02-03 | PR | PROMO |   | 25-0467 |   | 511.2 | AP |   |   |   |   |
| D40005 | C1024 | Kessler Wholesale Grocers | K25003 | 2025-02-03 | SH | QTY VARIANCE | 419353 |   | 32 | 844.8 | AP |   |   |   |   |
| D40006 | C1024 | Kessler Wholesale Grocers | K25042 | 2025-02-03 | PX | TL BRACKET | 418776 |   |   | 345.6 | YS |   |   |   |   |
| D40007 | C1042 | Bluestem Foodservice | BF-25-03006 | 2025-02-03 | SH | SHORTAGE | 418329 |   | 6 | 264.6 | AP | 2025-02-21 | REPAID | 264.6 | 2025-04-01 |
| D40008 | C1055 | FreshTrail Club | FT600144 | 2025-02-03 | SH | SHORT SHIP | 418927 |   | 9 | 343.8 | YS | 2025-02-28 | REPAID | 343.8 | 2025-04-03 |
| D40009 | C1055 | FreshTrail Club | FT600221 | 2025-02-03 | DM | TRANSIT DMG | 418516 |   | 32 | 1411.2 | YS | 2025-03-14 | REPAID | 1411.2 | 2025-04-07 |
| D40010 | C1055 | FreshTrail Club | FT600276 | 2025-02-03 | PR | MCB |   |   |   | 1034.19 | YS | 2025-02-28 | REPAID | 1034.19 | 2025-03-20 |
| D40011 | C1068 | Lakeland Grocers Supply | LGS71002 | 2025-02-03 | SH | SHORTAGE | 418677 |   | 11 | 420.2 | YS | 2025-02-28 | REPAID | 420.2 | 2025-04-03 |
| D40012 | C1068 | Lakeland Grocers Supply | LGS71005 | 2025-02-03 | SH | SHORTAGE | 418452 |   | 6 | 190.5 | AP |   |   |   |   |
| D40013 | C1068 | Lakeland Grocers Supply | LGS71007 | 2025-02-03 | SH | SHORTAGE | 418478 |   | 41 | 1082.4 | YS |   |   |   |   |
| D40014 | C1068 | Lakeland Grocers Supply | LGS71008 | 2025-02-03 | SH | SHORT SHIP | 418813 |   | 6 | 158.4 | AP |   |   |   |   |
| D40015 | C1068 | Lakeland Grocers Supply | LGS71009 | 2025-02-03 | DM | TRANSIT DMG | 419004 |   | 13 | 496.6 | YS |   |   |   |   |
| D40016 | C1068 | Lakeland Grocers Supply | LGS71012 | 2025-02-03 | DM | RECLAIM CTR UNSALEABLE |   |   | 2 | 88.2 | AP |   |   |   |   |
| D40017 | C1010 | Hearthland Stores | HS-880119 | 2025-02-04 | SH | SHORTAGE | 418218 |   | 26 | 777.4 | AP |   |   |   |   |
| D40018 | C1024 | Kessler Wholesale Grocers | K25057 | 2025-02-04 | SH | SHORTAGE | 418280 |   | 44 | 1940.4 | AP |   |   |   |   |
| D40019 | C1037 | Dakota Union Markets | DUM10490 | 2025-02-04 | SH | SHORT SHIP | 418246 |   | 90 | 3438.0 | YS | 2025-03-03 | REPAID | 3438.0 | 2025-04-10 |
| D40020 | C1042 | Bluestem Foodservice | BF-25-03022 | 2025-02-04 | DM | UNSALEABLES RECLAIM |   |   | 39 | 1238.25 | YS | 2025-03-06 | REPAID | 1238.25 | 2025-03-28 |
| D40021 | C1055 | FreshTrail Club | FT600353 | 2025-02-04 | CF | MABD VIOLATION | 418666 |   |   | 1323.0 | AP |   |   |   |   |
| D40022 | C1068 | Lakeland Grocers Supply | LGS71020 | 2025-02-04 | SH | SHORT SHIP | 418818 |   | 8 | 211.2 | YS | 2025-03-19 | REPAID | 211.2 | 2025-04-25 |
| D40023 | C1068 | Lakeland Grocers Supply | LGS71021 | 2025-02-04 | DM | RECLAIM CTR UNSALEABLE |   |   | 5 | 149.5 | YS |   |   |   |   |
| D40024 | C1024 | Kessler Wholesale Grocers | K25072 | 2025-02-05 | SH | SHORTAGE | 419550 |   | 6 | 190.5 | YS | 2025-02-28 | REPAID | 190.5 | 2025-04-11 |
| D40025 | C1024 | Kessler Wholesale Grocers | K25075 | 2025-02-05 | PX | TL BRACKET | 418863 |   |   | 316.8 | YS |   |   |   |   |
| D40026 | C1055 | FreshTrail Club | FT600386 | 2025-02-05 | CF | OTIF FINE | 418381 |   |   | 916.8 | YS |   |   |   |   |
| D40027 | C1010 | Hearthland Stores | HS-880203 | 2025-02-06 | DM | TRANSIT DMG | 419169 |   | 5 | 220.5 | YS |   |   |   |   |
| D40028 | C1010 | Hearthland Stores | HS-880217 | 2025-02-06 | CF | MABD VIOLATION | 419583 |   |   | 618.84 | AP |   |   |   |   |
| D40029 | C1024 | Kessler Wholesale Grocers | K25081 | 2025-02-06 | SH | SHORT SHIP | 419527 |   | 29 | 1107.8 | YS | 2025-03-03 | PARTIAL | 830.85 | 2025-04-11 |
| D40030 | C1042 | Bluestem Foodservice | BF-25-03028 | 2025-02-06 | DM | RECLAIM CTR UNSALEABLE |   |   | 12 | 381.0 | AP |   |   |   |   |
| D40031 | C1055 | FreshTrail Club | FT600430 | 2025-02-06 | CF | MABD VIOLATION | 418745 |   |   | 793.8 | YS |   |   |   |   |
| D40032 | C1010 | Hearthland Stores | HS-880259 | 2025-02-07 | SH | QTY VARIANCE | 418336 |   | 6 | 190.5 | YS | 2025-02-28 | REPAID | 190.5 | 2025-04-04 |
| D40033 | C1010 | Hearthland Stores | HS-880287 | 2025-02-07 | SH | SHORT SHIP | 418979 |   | 14 | 369.6 | AP |   |   |   |   |
| D40034 | C1010 | Hearthland Stores | HS-880343 | 2025-02-07 | CF | MABD VIOLATION | 418305 |   |   | 962.64 | YS | 2025-04-04 | DENIED |   |   |
| D40035 | C1010 | Hearthland Stores | HS-880357 | 2025-02-07 | CF | OTIF FINE | 418420 |   |   | 742.95 | YS |   |   |   |   |
| D40036 | C1010 | Hearthland Stores | HS-880364 | 2025-02-07 | CF | MABD VIOLATION | 418550 |   |   | 617.76 | AP |   |   |   |   |
| D40037 | C1010 | Hearthland Stores | HS-880378 | 2025-02-07 | PR | SCAN ALLOW |   | 25-0461 |   | 444.78 | YS |   |   |   |   |
| D40038 | C1010 | Hearthland Stores | HS-880385 | 2025-02-07 | PR | SCAN ALLOW |   | 25-0467 |   | 1669.26 | AP |   |   |   |   |
| D40039 | C1024 | Kessler Wholesale Grocers | K25099 | 2025-02-07 | SH | QTY VARIANCE | 419439 |   | 17 | 749.7 | AP |   |   |   |   |
| D40040 | C1024 | Kessler Wholesale Grocers | K25102 | 2025-02-07 | SH | SHORTAGE | 419688 |   | 6 | 264.6 | YS | 2025-03-14 | REPAID | 264.6 | 2025-04-25 |
| D40041 | C1024 | Kessler Wholesale Grocers | K25138 | 2025-02-07 | PX | TL BRACKET | 418377 |   |   | 374.4 | YS |   |   |   |   |
| D40042 | C1024 | Kessler Wholesale Grocers | K25141 | 2025-02-07 | PX | TL BRACKET | 418659 |   |   | 345.6 | AP |   |   |   |   |
| D40043 | C1024 | Kessler Wholesale Grocers | K25144 | 2025-02-07 | PX | TL BRACKET | 418722 |   |   | 345.6 | AP |   |   |   |   |
| D40044 | C1024 | Kessler Wholesale Grocers | K25159 | 2025-02-07 | PR | SCAN ALLOW |   | 25-0386 |   | 995.19 | YS |   |   |   |   |
| D40045 | C1037 | Dakota Union Markets | DUM10575 | 2025-02-07 | SH | SHORT SHIP | 418933 |   | 30 | 897.0 | YS | 2025-03-18 | REPAID | 897.0 | 2025-05-02 |
| D40046 | C1037 | Dakota Union Markets | DUM10600 | 2025-02-07 | SH | SHORT SHIP | 418649 |   | 9 | 396.9 | AP | 2025-02-20 | REPAID | 396.9 | 2025-03-31 |
| D40047 | C1037 | Dakota Union Markets | DUM10625 | 2025-02-07 | DM | RECLAIM CTR UNSALEABLE |   |   | 6 | 179.4 | AP |   |   |   |   |
| D40048 | C1042 | Bluestem Foodservice | BF-25-03032 | 2025-02-07 | SH | SHORTAGE | 418237 |   | 3 | 79.2 | AP |   |   |   |   |
| D40049 | C1042 | Bluestem Foodservice | BF-25-03036 | 2025-02-07 | SH | SHORT SHIP | 419248 |   | 9 | 285.75 | YS |   |   |   |   |
| D40050 | C1042 | Bluestem Foodservice | BF-25-03038 | 2025-02-07 | SH | SHORTAGE | 419163 |   | 17 | 448.8 | YS | 2025-03-21 | REPAID | 448.8 | 2025-04-17 |
| D40051 | C1055 | FreshTrail Club | FT600562 | 2025-02-07 | DM | TRANSIT DMG | 418691 |   | 11 | 328.9 | AP | 2025-02-14 | REPAID | 328.9 | 2025-03-10 |
| D40052 | C1055 | FreshTrail Club | FT600584 | 2025-02-07 | DM | UNSALEABLES RECLAIM |   |   | 13 | 343.2 | AP |   |   |   |   |
| D40053 | C1055 | FreshTrail Club | FT600650 | 2025-02-07 | CF | MABD VIOLATION | 419836 |   |   | 1323.0 | AP |   |   |   |   |
| D40054 | C1068 | Lakeland Grocers Supply | LGS71039 | 2025-02-07 | SH | QTY VARIANCE | 418492 |   | 10 | 441.0 | AP | 2025-03-14 | REPAID | 441.0 | 2025-04-25 |
| D40055 | C1073 | Pinnacle C-Store Distributors | PC90086 | 2025-02-07 | DM | TRANSIT DMG | 419018 |   | 7 | 267.4 | YS | 2025-03-17 | REPAID | 267.4 | 2025-04-25 |
| D40056 | C1010 | Hearthland Stores | HS-880462 | 2025-02-10 | CF | LATE DELIVERY | 419815 |   |   | 665.28 | YS |   |   |   |   |
| D40057 | C1010 | Hearthland Stores | HS-880469 | 2025-02-10 | CF | MABD VIOLATION | 420004 |   |   | 322.92 | AP | 2025-03-14 | REPAID | 322.92 | 2025-04-24 |
| D40058 | C1010 | Hearthland Stores | HS-880476 | 2025-02-10 | CF | MABD VIOLATION | 419314 |   |   | 376.74 | YS | 2025-03-21 | DENIED |   |   |
| D40059 | C1024 | Kessler Wholesale Grocers | K25174 | 2025-02-10 | SH | QTY VARIANCE | 418599 |   | 5 | 220.5 | YS | 2025-02-28 | REPAID | 220.5 | 2025-03-28 |

… (3,362 more rows and more columns in the original file)

## BOL\_and\_delivery\_receipt\_samples.pdf

[Open the file](inputs/BOL_and_delivery_receipt_samples.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
STRAIGHT BILL OF LADING - NOT NEGOTIABLE
BOL MF91560
SHIPPER: Maple Fork Foods, Inc.
Ida Grove, IA plant
Ship date: 07/05/2025
Invoice: 437597
CONSIGNEE: FreshTrail Club
Eau Claire WI
Freight: PREPAID
Carrier: LMRF
CASES
DESCRIPTION
TEMPERATURE
200
Frozen pizza, 12 in, NMFC 73227
Keep 0F or below
150
Breakfast sandwich 4 ct
Keep 0F or below
250
Pizza rolls 50 ct
Keep 0F or below
600   TOTAL CASES
LOADING:   [X] Driver load and count     [ ] Shipper load and count
Seal no.: 2239963
Received in apparent good order except as noted, subject to the terms of the Uniform Straight Bill of Lading.
Driver signature:                                                         Date:
T. Marsh
07/05/25
DELIVERY RECEIPT (completed by consignee)
Delivered: 07/08/2025
Seal intact and number matches BOL:  [X] Yes   [ ] No
Exceptions:
17 cs short
Receiver:
K. Olmstead
Copy: white - shipper   yellow - carrier   pink - consignee                                                             Form MF-BOL rev 4/19

--- page 2 of 3 ---
STRAIGHT BILL OF LADING - NOT NEGOTIABLE
BOL MF96830
SHIPPER: Maple Fork Foods, Inc.
Sac City, IA plant
Ship date: 09/11/2025
Invoice: 444439
CONSIGNEE: Dakota Union Markets
Fargo ND
Freight: PREPAID
Carrier: BTRK
CASES
DESCRIPTION
TEMPERATURE
260
Frozen pizza, 12 in, NMFC 73227
Keep 0F or below
190
Breakfast sandwich 4 ct
Keep 0F or below
330
Pizza rolls 50 ct
Keep 0F or below
780   TOTAL CASES
LOADING:   [ ] Driver load and count     [X] Shipper load and count
Seal no.: 2249346
Received in apparent good order except as noted, subject to the terms of the Uniform Straight Bill of Lading.
Driver signature:                                                         Date:
Luis Ortega
09/11/25
DELIVERY RECEIPT (completed by consignee)
Delivered: 09/14/2025
Seal intact and number matches BOL:  [X] Yes   [ ] No
Exceptions:
13 cs short
Receiver:
B. Nyberg
Copy: white - shipper   yellow - carrier   pink - consignee                                                             Form MF-BOL rev 4/19

--- page 3 of 3 ---
STRAIGHT BILL OF LADING - NOT NEGOTIABLE
BOL MF92324
SHIPPER: Maple Fork Foods, Inc.
Ida Grove, IA plant
Ship date: 07/15/2025
Invoice: 438532
CONSIGNEE: Bluestem Foodservice
St. Joseph MO
Freight: COLLECT - CUSTOMER PICKUP
Carrier: Customer truck
CASES
DESCRIPTION
TEMPERATURE
160
Frozen pizza, 12 in, NMFC 73227
Keep 0F or below
120
Breakfast sandwich 4 ct
Keep 0F or below
200
Pizza rolls 50 ct
Keep 0F or below
480   TOTAL CASES
LOADING:   [X] Driver load and count     [ ] Shipper load and count
Seal no.: n/a
Received in apparent good order except as noted, subject to the terms of the Uniform Straight Bill of Lading.
Driver signature:                                                         Date:
R. Dahl
07/15/25
DELIVERY RECEIPT (completed by consignee)
Not used. Customer pickup - freight left our dock on customer truck.
Copy: white - shipper   yellow - carrier   pink - consignee                                                             Form MF-BOL rev 4/19
```

## Customer\_agreement\_extracts.pdf

[Open the file](inputs/Customer_agreement_extracts.pdf) · PDF, 8 KB

```
--- page 1 of 5 ---
Maple Fork Foods, Inc. - Confidential
Page 1
Customer agreement extracts
Seven large accounts. Clauses on payment, price, freight, receiving and deductions, copied from the signed
agreements held by the Controller. Compiled by A. Sandoval, January 2026.
Hearthland Stores, Inc. (C1010)
Supplier Agreement HS-2291, effective February 1, 2024
3.2 Payment
Net 30 from receipt of goods. Hearthland may deduct amounts owed by Supplier from any payment.
4.1 Price changes
Supplier will give written notice of any price increase. A new price applies to shipments invoiced on or after the
sixtieth (60th) day following the date of the notice. Hearthland will deduct any amount invoiced above the price
then in force.
5.4 Delivery terms
Prepaid orders are F.O.B. destination, Hearthland distribution center. Collect orders picked up by Hearthland or
its carrier are F.O.B. origin, Supplier dock.
6.1 Receiving
Shortage and transit damage on prepaid orders must be written on the delivery receipt at the time of delivery.
6.5 On-time delivery
A prepaid order delivered after the must-arrive-by date is charged 3% of the invoice value. This section does not
apply to collect orders.
7.3 Unsaleables
Supplier will credit unsaleable product at invoice cost, on Hearthland reclaim center reports.
9.2 Claims against deductions
Supplier may contest a deduction within 60 days of the deduction date. Claims are made only in the Supplier
Portal, by employees of Supplier holding portal credentials. Hearthland does not respond to agents, factors or
collection firms. A claim not filed in 60 days is waived.
9.4 Post audit
Hearthland or its auditor may review promotional allowances for 24 months after the event.
Kessler Wholesale Grocers (C1024)
Vendor Terms Summary and Amendment 3, signed November 14, 2024
2. Terms
2% 10, net 30.
Amendment 3, Truckload bracket
From December 1, 2024, orders of 1,200 cases or more on one bill of lading are priced at $0.24 per case below
list.
5. Freight
Kessler picks up most orders on its own trucks. Pickup orders are F.O.B. origin, vendor dock, with a pickup
allowance off invoice. Prepaid orders are F.O.B. destination.

--- page 2 of 5 ---
Maple Fork Foods, Inc. - Confidential
Page 2
6. Receiving
On prepaid orders the receiver notes shortage or damage on the delivery receipt. Claims without a notation may
be refused.
8. Unsaleables
Vendor credits unsaleables at invoice cost.
10. Disputes
Vendor has 90 days from the deduction date to dispute a deduction. Send disputes to the accounts payable
mailbox with support.
11. Price changes
30 days written notice.

--- page 3 of 5 ---
Maple Fork Foods, Inc. - Confidential
Page 3
Dakota Union Markets (C1037)
Supplier Terms, revision of July 2023
B. Payment
Net 21.
C. Price changes
Thirty (30) days written notice to the category manager.
D. Freight
Prepaid orders: F.O.B. destination. Collect orders: F.O.B. origin.
E. Shortage and damage
Noted on the delivery receipt at the time of unloading. Dakota Union will repay deductions taken without a
notation.
F. Late orders
Two percent (2%) of invoice value for prepaid orders received after the must-arrive-by date. Collect orders are
exempt.
G. Unsaleables
Credited at cost.
J. Disputes
Any dispute must reach Dakota Union within 120 days of the invoice date. For promotional and unsaleables
deductions, which carry no invoice number, the 120 days run from the deduction date.
Bluestem Foodservice (C1042)
Distribution Agreement 2022-118
4. Payment
2% 15, net 30.
7. Price changes
30 days written notice.
8. Title
Prepaid: passes on delivery. Pickup: passes at Supplier dock.
9. Transit loss
Shortage and transit damage are noted on the delivery receipt.
10. Swell allowance
Supplier grants 0.75% off invoice. The allowance is in place of all claims for unsaleable, out-of-date or
store-damaged product. It does not cover transit damage noted on the delivery receipt.
14. Disputes
180 days from the deduction date.

--- page 4 of 5 ---
Maple Fork Foods, Inc. - Confidential
Page 4
FreshTrail Club (C1055)
Member Warehouse Vendor Guide, 2025 edition, and signed acknowledgment
Payment
Net 30.
Cost changes
Written notice 45 days ahead. The new cost applies to shipments invoiced on or after the 45th day following the
date of the notice.
Freight
All orders prepaid, F.O.B. destination.
Receiving
Drivers must have exceptions written on the delivery receipt before leaving.
On time
An order is late if it arrives more than one calendar day after the must-arrive-by date. Late orders are charged 5%
of invoice value.
Returns
Unsaleable product is charged back at cost.
Deduction disputes
File within 45 days of the deduction. FreshTrail may reverse a repayment if its post-payment review finds the
claim was paid in error. A vendor may ask for the review file within 45 days of the reversal.
Lakeland Grocers Supply (C1068)
Vendor Agreement, renewed May 2024
3. Payment
2% 10, net 30.
5. Freight
Pickup orders F.O.B. origin. Prepaid orders F.O.B. destination.
6. Price
30 days written notice of increases.
7. Receiving
Exceptions are noted on the delivery receipt.
8. Swell allowance
0.75% off invoice in lieu of claims for unsaleables. Transit damage noted at delivery is excluded from the
allowance and may be claimed.
12. Deduction disputes
90 days from the deduction date, with support.

--- page 5 of 5 ---
Maple Fork Foods, Inc. - Confidential
Page 5
Pinnacle C-Store Distributors (C1073)
Supplier Letter Agreement, March 2023
Payment
Net 30.
Pricing
30 days written notice.
Delivery
Prepaid F.O.B. destination. Pickup F.O.B. origin. Shortages are written on the delivery receipt.
Unsaleables
Credited at cost, quarterly.
Disputes
180 days from the deduction date.
```

## Deductions\_desk\_FY25\_scorecard\_GL\_time.xlsx

[Open the file](inputs/Deductions_desk_FY25_scorecard_GL_time.xlsx) · Excel workbook, 13 KB

**Sheet: Scorecard FY25**

| Deductions scorecard - FY25 (Feb 2025 to Jan 2026) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: AR deduction log, lines dated in FY25 only. Win rate = disputes repaid in full or part / disputes answered. Loss = charges to 6420. |   |   |   |   |   |   |   |   |   |
| Month | Lines received | \$ received | Lines closed | Open at month end | \$ open at month end | Disputes answered | Disputes won | Win rate | Loss (6420) |
| 2025-02-01 | 189 | 133786 | 22 | 167 | 125867 | 0 | 0 | - | 3240.91 |
| 2025-03-01 | 255 | 291217 | 84 | 338 | 359985 | 9 | 9 | 1 | 9573.47 |
| 2025-04-01 | 228 | 263557 | 188 | 378 | 450684 | 43 | 31 | 0.7209 | 21323.6 |
| 2025-05-01 | 375 | 424182 | 222 | 531 | 642589 | 46 | 35 | 0.7609 | 57352.3 |
| 2025-06-01 | 304 | 353021 | 229 | 606 | 732413 | 59 | 42 | 0.7119 | 78355.4 |
| 2025-07-01 | 329 | 321356 | 338 | 597 | 698228 | 73 | 32 | 0.4384 | 135098 |
| 2025-08-01 | 323 | 360255 | 347 | 573 | 699012 | 95 | 40 | 0.4211 | 140879 |
| 2025-09-01 | 318 | 367881 | 284 | 607 | 792938 | 59 | 42 | 0.7119 | 113970 |
| 2025-10-01 | 325 | 360114 | 318 | 614 | 840986 | 73 | 47 | 0.6438 | 107740 |
| 2025-11-01 | 296 | 345443 | 279 | 631 | 841282 | 40 | 23 | 0.575 | 116820 |
| 2025-12-01 | 278 | 288195 | 289 | 620 | 786588 | 39 | 25 | 0.641 | 135475 |
| 2026-01-01 | 201 | 166209 | 302 | 519 | 659745 | 45 | 30 | 0.6667 | 74307.5 |
| FY25 | 3421 | 3,675,214.99 | 2902 | 519 | 659745 | 581 | 356 | 0.6127 | 994135 |

**Sheet: GL 6420 and 4050**

| General ledger - deduction postings, FY25 (preliminary, period 12 open) |   |   |   |   |   |
|---|---|---|---|---|---|
| Period | 6420 Deduction write-offs: FY25 log lines | 6420: lines dated before 2/1/25 | 6420 total | 4050 Returns and allowances: deduction credits | 2150 Accrued trade: cleared by AR (code 10) |
| 2025-02-01 | 3240.91 | 9420.18 | 12661.1 | 2120.5 | 2558.12 |
| 2025-03-01 | 9573.47 | 6114.75 | 15688.2 | 15990.9 | 26897 |
| 2025-04-01 | 21323.6 | 2207.23 | 23530.8 | 40495.3 | 94923.5 |
| 2025-05-01 | 57352.3 | 1000 | 58352.3 | 28220.5 | 125241 |
| 2025-06-01 | 78355.4 | 0 | 78355.4 | 30637 | 122237 |
| 2025-07-01 | 135098 | 0 | 135098 | 32686.9 | 168489 |
| 2025-08-01 | 140879 | 0 | 140879 | 22673.8 | 152196 |
| 2025-09-01 | 113970 | 0 | 113970 | 24289.4 | 109322 |
| 2025-10-01 | 107740 | 0 | 107740 | 34589.5 | 139006 |
| 2025-11-01 | 116820 | 0 | 116820 | 31351.5 | 184280 |
| 2025-12-01 | 135475 | 0 | 135475 | 34735.2 | 155388 |
| 2026-01-01 | 74307.5 | 0 | 74307.5 | 45743.8 | 152242 |
| FY25 | 994135 | 18742.2 | 1,012,877.19 | 343534 | 1,432,782.11 |

**Sheet: Time study**

| Deductions desk time study, Nov 3 to 14, 2025 (Y. Silva, A. Padilla) |   |   |   |   |
|---|---|---|---|---|
| Step | AR-14 section | Applies to | Average minutes per line | Notes |
| Log and code the line | 3 | All lines | 3 |   |
| Post write-off at limit | 4 | Lines at or under \$100 | 2 | No research |
| Request signed deal sheet from Sales and chase it | 5.1 | PR | 30 | Usually three or four emails. Elapsed time runs to weeks |
| Compare to deal tracker | 5.2 | PR | 6 | Deal number, customer, balance left on the deal |
| Clear to 2150 | 5.3 | PR | 3 |   |
| Pull BOL and delivery receipt, compare | 6 | SH, DM | 15 |   |
| Check price and terms | 7 | PX | 12 |   |
| Check delivery record | 8 | CF | 14 |   |
| Build dispute packet and submit | 9 | Disputed lines | 16 | Portal or email |
| Follow up to an answer | 9 | Disputed lines | 12 |   |
| Issue credit to 4050 | 6 | Credited lines | 5 |   |
| Write-off form and sign-off | 10 | Write-offs over \$100 | 6 |   |

**Sheet: Desk and FY26 draft**

| Deductions desk - hours and FY26 draft budget |   |   |
|---|---|---|
| Desk | Figure | Note |
| Seats | 2 | Y. Silva and A. Padilla |
| Net working hours per seat per year | 1680 | After vacation, holidays, training |
| Share of time on cash application (lockbox, ACH remittances) | 0.5 | Both seats post customer cash |
| Share of time on deductions | 0.5 |   |
| Loaded cost per seat | 66200 | Wages, taxes, benefits |
| FY26 draft budget (locks Feb 27) | FY26 draft | Basis |
| Deductions desk salaries and benefits | 132400 | Two seats |
| Portal fees and supplies | 5600 |   |
| 6420 Deduction write-offs | 1013000 | FY25 actual, rounded |
| 4090 Trade promotion accruals booked | 2600000 | Sales plan, seven large accounts |
| 4090 Release of unused accrual (credit) | -527000 | FY25 actual, rounded |
| Freight claims recovered (credit) | -7200 | FY25 actual, rounded |

## Gibson\_deductions\_desk\_proposal\_2026-02-04.docx

[Open the file](inputs/Gibson_deductions_desk_proposal_2026-02-04.docx) · Word document, 37 KB

#### Fixing the deductions desk

To: Jessica Wong  
From: Scott Gibson, Credit and Collections Manager  
Date: February 4, 2026

The desk closed FY25 with 519 open lines and carried more than 600 through most of the fall. Two people cannot keep up with 3,421 lines a year when four in ten of them are small. I want to make two changes on March 1 and give back a seat.

##### 1. Raise the small-line limit from \$100 to \$500

Last year 1,429 lines were \$500 or less. That is 42% of the lines and only 10% of the dollars (\$358,075). Under the new limit they clear to 6420 the week they arrive, for all reason codes, on the analyst's own sign-off as today. Customers repaid us \$45,490 on lines between \$100 and \$500 last year, so that is what we give up.

##### 2. Send older lines to Tri-Rivers Recovery Group

Any line over \$500 that is still open at 60 days goes to Tri-Rivers. Last year 995 lines worth \$1,679,062 were in that position. We win 61% of our disputes. Tri-Rivers charges 25% of what it collects. Their draft letter is attached to the file.

##### 3. Release one seat

With four in ten lines gone on day one and everything past 60 days out of the building, one analyst can run the desk. We would release the second seat on April 1.

##### What it is worth, full year

| **Item**                                  | **Annual** |
|-------------------------------------------|------------|
| Tri-Rivers: \$1,679,062 x 61% x 75%       | \$768,171  |
| One seat, loaded cost                     | \$66,200   |
| Repayments given up under the \$500 limit | (\$45,490) |
| Net benefit                               | \$788,881  |

AR-14 needs only two edits: the limit in section 4, and a new line in section 9 for the hand-off at 60 days. I can have the revision out the day you say yes.

## Price\_change\_letter\_2025-03-14.pdf

[Open the file](inputs/Price_change_letter_2025-03-14.pdf) · PDF, 2 KB

```
Maple Fork Foods, Inc.   PL-25-02
Page 1
Maple Fork Foods, Inc.
1400 Industrial Road, Ida Grove, Iowa
March 14, 2025
To our customers: Hearthland Stores, Kessler Wholesale Grocers, Dakota Union Markets, Bluestem
Foodservice, FreshTrail Club, Lakeland Grocers Supply, Pinnacle C-Store Distributors
Price change effective April 13, 2025
Costs for flour, cheese and cartons have gone up since our last price change in 2023. List prices on all frozen
and refrigerated items will rise by $0.85 per case. The new prices apply to all shipments invoiced on or after April
13, 2025. Pickup and bracket allowances do not change.
This letter was sent by email and first-class mail on March 14, 2025 to the buyer and the accounts payable
contact at each account. A revised price list, PL-25-02, is enclosed.
Please have your item files updated before April 13 so invoices match your purchase orders. Call your account
manager with any questions.
Thank you for your business.
Josiah Simmons
Director of Pricing
```

## RE\_Deductions\_handover\_questions\_2026-02-11.eml

[Open the file](inputs/RE_Deductions_handover_questions_2026-02-11.eml) · email, 2 KB

```
From: Edward Soto <esoto@maplefork-foods.com>
To: Keoni Dixon <kdixon@maplefork-foods.com>
Cc: Ethan Herrera <eherrera@maplefork-foods.com>
Date: Wed, 11 Feb 2026 09:18:37 -0600
Subject: RE: Deductions handover questions

Keoni,

The extract you have is every invoice that shows up on a deduction. Pickup loads don't have a delivery receipt, only the BOL the driver signed here.

On freight claims: AR sent us nine in FY25. The carriers have paid seven, just over $7,000. That's normal for us, around 80 cents on the dollar when the delivery receipt is marked up and we attach the invoice. One takes my clerk about 20 minutes. She could do 10 a week on top of her other work, maybe 20 for a few weeks if I move things around.

Edward Soto
Transportation Manager

-----Original Message-----
From: Ethan Herrera
Sent: Tuesday, February 10, 2026 5:51 PM
To: Keoni Dixon
Cc: Edward Soto
Subject: RE: Deductions handover questions

Keoni, one request from Sales. Hearthland's category review is April 21 and we are asking for four more doors of freezer space in 212 stores. Their buyer is sore about deductions, mostly the April price increase. She says they never owed us the new price that early and we kept disputing it all summer.

I want the desk to stop all Hearthland disputes until the review is done. We can pick them up again in May.

The rest of the accounts, do what you like.

Ethan Herrera
VP Sales

-----Original Message-----
From: Keoni Dixon
Sent: Tuesday, February 10, 2026 2:05 PM
To: Edward Soto; Ethan Herrera
Subject: Deductions handover questions

Both, I'm passing the deductions review on before I go over to the Sac City plant. Edward, what is in the shipment extract, and what happens with freight claims? Ethan, anything Sales wants looked at?

Keoni
```

## Trade\_deal\_tracker\_FY25.xlsx

[Open the file](inputs/Trade_deal_tracker_FY25.xlsx) · Excel workbook, 26 KB

**Sheet: Deals FY25**

| Maple Fork Foods - Trade Deal Tracker FY25 (Sales Planning) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Balances as of 1/31/2026. One row per approved deal. See Notes tab. |   |   |   |   |   |   |   |   |   |   |   |
| Deal no | Cust no | Customer | Deal | Start | End | Accrued to 2150 | Verified liability | Cleared to date (2150) | Released to 4090 | Release date | Balance in 2150 at 1/31/26 |
| 25-0107 | C1073 | Pinnacle C-Store Distributors | Ad feature bill-back - French Bread Pizza 2ct | 2025-10-06 | 2025-11-02 | 18029.1 | 17672.9 | 17672.9 | 0 |   | 356.23 |
| 25-0110 | C1055 | FreshTrail Club | Digital coupon match - Party Dip 16oz | 2025-08-03 | 2025-08-23 | 6325.37 | 6325.37 | 2549.86 | 3775.51 | 2025-12-31 | 0 |
| 25-0113 | C1024 | Kessler Wholesale Grocers | Scan-down - Egg Bites 4ct | 2025-05-09 | 2025-06-05 | 9929.12 | 9152.25 | 9133.75 | 795.37 | 2025-10-31 | 0 |
| 25-0116 | C1010 | Hearthland Stores | Digital coupon match - Party Dip 16oz | 2025-09-11 | 2025-10-15 | 19746 | 19746 | 13665 | 0 |   | 6080.99 |
| 25-0119 | C1010 | Hearthland Stores | Scan-down - Pizza Rolls 50ct | 2025-05-27 | 2025-06-23 | 1762.29 | 1762.29 | 1740.78 | 21.51 | 2025-10-31 | 0 |
| 25-0122 | C1055 | FreshTrail Club | Digital coupon match - 12in Rising Crust Pizza | 2025-09-11 | 2025-10-22 | 1137.53 | 1107.48 | 1071.82 | 0 |   | 65.71 |
| 25-0125 | C1024 | Kessler Wholesale Grocers | TPR scan - Egg Bites 4ct | 2025-06-07 | 2025-07-04 | 10141.2 | 9768.4 | 9710.12 | 431.1 | 2025-11-30 | 0 |
| 25-0128 | C1010 | Hearthland Stores | Ad feature bill-back - Egg Bites 4ct | 2025-11-17 | 2025-12-07 | 4984.7 | 4984.7 | 1738.62 | 0 |   | 3246.08 |
| 25-0131 | C1037 | Dakota Union Markets | Ad feature bill-back - French Bread Pizza 2ct | 2025-11-19 | 2025-12-09 | 28714.9 | 28714.9 | 0 | 0 |   | 28714.9 |
| 25-0134 | C1010 | Hearthland Stores | TPR scan - Party Dip 16oz | 2025-07-02 | 2025-08-12 | 24914.2 | 24914.2 | 12162.4 | 12751.8 | 2025-12-31 | 0 |
| 25-0137 | C1010 | Hearthland Stores | Digital coupon match - Breakfast Sandwich 4ct | 2025-05-13 | 2025-06-23 | 15012.4 | 15012.4 | 8194.99 | 6817.43 | 2025-10-31 | 0 |
| 25-0140 | C1068 | Lakeland Grocers Supply | Ad feature bill-back - French Bread Pizza 2ct | 2025-05-25 | 2025-07-05 | 13924.2 | 13924.2 | 11271.7 | 2652.48 | 2025-11-30 | 0 |
| 25-0143 | C1010 | Hearthland Stores | Digital coupon match - Egg Bites 4ct | 2025-02-20 | 2025-04-02 | 590.57 | 590.57 | 543.35 | 47.22 | 2025-08-31 | 0 |
| 25-0146 | C1010 | Hearthland Stores | New item slotting - Pizza Rolls 50ct | 2025-03-07 | 2025-04-10 | 7936.08 | 7936.08 | 7936.08 | 0 | 2025-08-31 | 0 |
| 25-0149 | C1068 | Lakeland Grocers Supply | Scan-down - Egg Bites 4ct | 2025-11-30 | 2026-01-10 | 29201.4 | 29201.4 | 0 | 0 |   | 29201.4 |
| 25-0152 | C1042 | Bluestem Foodservice | TPR scan - French Bread Pizza 2ct | 2025-05-02 | 2025-06-05 | 3407.74 | 3323.12 | 677.6 | 2730.14 | 2025-10-31 | 0 |
| 25-0155 | C1073 | Pinnacle C-Store Distributors | End-cap display - French Bread Pizza 2ct | 2025-08-01 | 2025-09-11 | 13872.3 | 12545.2 | 9982.61 | 3889.72 | 2026-01-31 | 0 |
| 25-0158 | C1073 | Pinnacle C-Store Distributors | End-cap display - French Bread Pizza 2ct | 2025-02-24 | 2025-03-23 | 10398.4 | 9783.44 | 4157.03 | 6241.33 | 2025-07-31 | 0 |
| 25-0161 | C1037 | Dakota Union Markets | New item slotting - 12in Rising Crust Pizza | 2025-02-24 | 2025-03-16 | 6881.52 | 6763.47 | 6454.76 | 426.76 | 2025-07-31 | 0 |
| 25-0164 | C1024 | Kessler Wholesale Grocers | Digital coupon match - 12in Rising Crust Pizza | 2025-08-05 | 2025-09-08 | 10451.9 | 10451.9 | 9957.1 | 494.75 | 2026-01-31 | 0 |
| 25-0167 | C1010 | Hearthland Stores | New item slotting - 12in Rising Crust Pizza | 2025-10-19 | 2025-11-29 | 29108.9 | 29108.9 | 26398.1 | 0 |   | 2710.82 |
| 25-0170 | C1055 | FreshTrail Club | End-cap display - Party Dip 16oz | 2025-10-12 | 2025-11-22 | 6104.69 | 6104.69 | 1410.01 | 0 |   | 4694.68 |
| 25-0173 | C1055 | FreshTrail Club | Ad feature bill-back - Breakfast Sandwich 4ct | 2025-07-22 | 2025-08-11 | 11009.8 | 10794 | 10127.9 | 881.96 | 2025-12-31 | 0 |
| 25-0176 | C1010 | Hearthland Stores | End-cap display - Party Dip 16oz | 2025-01-23 | 2025-02-26 | 28686 | 25968.5 | 13161.4 | 15524.6 | 2025-06-30 | 0 |
| 25-0179 | C1024 | Kessler Wholesale Grocers | Scan-down - French Bread Pizza 2ct | 2025-05-04 | 2025-06-07 | 4142.92 | 4142.92 | 4049.46 | 93.46 | 2025-10-31 | 0 |
| 25-0182 | C1010 | Hearthland Stores | TPR scan - Egg Bites 4ct | 2025-02-28 | 2025-03-27 | 2681.24 | 2681.24 | 2610.64 | 70.6 | 2025-07-31 | 0 |
| 25-0185 | C1010 | Hearthland Stores | New item slotting - 12in Rising Crust Pizza | 2025-03-25 | 2025-05-05 | 7722.64 | 7327.95 | 2152.28 | 5570.36 | 2025-09-30 | 0 |
| 25-0188 | C1010 | Hearthland Stores | Ad feature bill-back - Breakfast Sandwich 4ct | 2025-08-07 | 2025-09-17 | 7747.77 | 7747.77 | 6123.09 | 1624.68 | 2026-01-31 | 0 |
| 25-0191 | C1042 | Bluestem Foodservice | Ad feature bill-back - 12in Rising Crust Pizza | 2025-02-01 | 2025-03-14 | 8476.11 | 7965.96 | 4217.59 | 4258.52 | 2025-07-31 | 0 |
| 25-0194 | C1068 | Lakeland Grocers Supply | Ad feature bill-back - Egg Bites 4ct | 2025-06-06 | 2025-07-17 | 3614.14 | 3262.16 | 2640.79 | 973.35 | 2025-11-30 | 0 |
| 25-0197 | C1024 | Kessler Wholesale Grocers | New item slotting - 12in Rising Crust Pizza | 2025-02-13 | 2025-03-19 | 21653.1 | 21653.1 | 11884.4 | 9768.67 | 2025-07-31 | 0 |
| 25-0200 | C1024 | Kessler Wholesale Grocers | End-cap display - Pizza Rolls 50ct | 2025-05-15 | 2025-06-18 | 9726.57 | 8853.44 | 5084.11 | 4642.46 | 2025-10-31 | 0 |
| 25-0203 | C1010 | Hearthland Stores | Scan-down - Breakfast Sandwich 4ct | 2025-08-16 | 2025-09-12 | 9826.18 | 8990.49 | 8990.49 | 835.69 | 2026-01-31 | 0 |
| 25-0206 | C1042 | Bluestem Foodservice | TPR scan - 12in Rising Crust Pizza | 2025-01-31 | 2025-02-20 | 1080.59 | 1059.7 | 0 | 1080.59 | 2025-06-30 | 0 |
| 25-0209 | C1068 | Lakeland Grocers Supply | New item slotting - Party Dip 16oz | 2025-04-16 | 2025-05-20 | 10195.8 | 9428.13 | 9127.05 | 1068.71 | 2025-09-30 | 0 |
| 25-0212 | C1010 | Hearthland Stores | Digital coupon match - Breakfast Sandwich 4ct | 2025-02-09 | 2025-03-22 | 18940.8 | 18189.5 | 18189.5 | 751.25 | 2025-07-31 | 0 |
| 25-0215 | C1073 | Pinnacle C-Store Distributors | End-cap display - French Bread Pizza 2ct | 2025-08-02 | 2025-09-05 | 3841.17 | 3841.17 | 2604.29 | 1236.88 | 2026-01-31 | 0 |
| 25-0218 | C1010 | Hearthland Stores | Digital coupon match - French Bread Pizza 2ct | 2025-10-15 | 2025-11-11 | 11528.5 | 10664.9 | 4261.29 | 0 |   | 7267.21 |
| 25-0221 | C1010 | Hearthland Stores | TPR scan - French Bread Pizza 2ct | 2025-05-16 | 2025-06-19 | 1855.06 | 1731.57 | 0 | 1855.06 | 2025-10-31 | 0 |
| 25-0224 | C1042 | Bluestem Foodservice | New item slotting - Pizza Rolls 50ct | 2025-04-09 | 2025-05-20 | 4685.1 | 4685.1 | 4685.1 | 0 | 2025-09-30 | 0 |
| 25-0227 | C1055 | FreshTrail Club | Scan-down - 12in Rising Crust Pizza | 2025-06-01 | 2025-07-05 | 10947 | 10161 | 7782.95 | 3164.07 | 2025-11-30 | 0 |
| 25-0230 | C1042 | Bluestem Foodservice | Digital coupon match - Party Dip 16oz | 2025-04-16 | 2025-05-20 | 5477.22 | 5041.11 | 5041.11 | 436.11 | 2025-09-30 | 0 |
| 25-0233 | C1042 | Bluestem Foodservice | TPR scan - Party Dip 16oz | 2025-09-14 | 2025-10-04 | 11461 | 11234.5 | 4103.39 | 0 |   | 7357.57 |
| 25-0236 | C1055 | FreshTrail Club | Scan-down - 12in Rising Crust Pizza | 2025-12-12 | 2026-01-08 | 9319.67 | 8450.73 | 0 | 0 |   | 9319.67 |
| 25-0239 | C1010 | Hearthland Stores | Scan-down - Pizza Rolls 50ct | 2025-04-16 | 2025-05-27 | 4190.01 | 3913.84 | 1436.46 | 2753.55 | 2025-09-30 | 0 |
| 25-0242 | C1010 | Hearthland Stores | TPR scan - Party Dip 16oz | 2025-07-23 | 2025-08-26 | 9239.73 | 9239.73 | 5851.31 | 3388.42 | 2025-12-31 | 0 |
| 25-0245 | C1024 | Kessler Wholesale Grocers | New item slotting - 12in Rising Crust Pizza | 2025-02-14 | 2025-03-13 | 18059.8 | 16396.7 | 11407.8 | 6651.99 | 2025-07-31 | 0 |
| 25-0248 | C1068 | Lakeland Grocers Supply | TPR scan - Party Dip 16oz | 2025-06-22 | 2025-07-26 | 3079.12 | 3079.12 | 3079.12 | 0 | 2025-11-30 | 0 |
| 25-0251 | C1037 | Dakota Union Markets | TPR scan - 12in Rising Crust Pizza | 2025-10-07 | 2025-11-10 | 3807.79 | 3472.64 | 833.91 | 0 |   | 2973.88 |
| 25-0254 | C1010 | Hearthland Stores | Ad feature bill-back - Pizza Rolls 50ct | 2025-04-01 | 2025-05-12 | 9152.57 | 8877.49 | 3225.7 | 5926.87 | 2025-09-30 | 0 |
| 25-0257 | C1055 | FreshTrail Club | TPR scan - Pizza Rolls 50ct | 2025-11-18 | 2025-12-22 | 6280.78 | 5983.99 | 0 | 0 |   | 6280.78 |
| 25-0260 | C1010 | Hearthland Stores | New item slotting - Pizza Rolls 50ct | 2025-09-22 | 2025-10-26 | 14459.4 | 13138.7 | 6028.28 | 0 |   | 8431.09 |
| 25-0263 | C1068 | Lakeland Grocers Supply | Ad feature bill-back - 12in Rising Crust Pizza | 2025-02-02 | 2025-03-01 | 21076.8 | 21076.8 | 14818.2 | 6258.62 | 2025-07-31 | 0 |
| 25-0266 | C1055 | FreshTrail Club | Digital coupon match - 12in Rising Crust Pizza | 2025-04-14 | 2025-05-11 | 10565.2 | 10565.2 | 8367.58 | 2197.64 | 2025-09-30 | 0 |
| 25-0269 | C1055 | FreshTrail Club | TPR scan - Party Dip 16oz | 2025-04-04 | 2025-05-01 | 3897.93 | 3597.02 | 2811.94 | 1085.99 | 2025-09-30 | 0 |
| 25-0272 | C1024 | Kessler Wholesale Grocers | Scan-down - Breakfast Sandwich 4ct | 2025-02-12 | 2025-03-25 | 3647.23 | 3647.23 | 1808.93 | 1838.3 | 2025-07-31 | 0 |
| 25-0275 | C1037 | Dakota Union Markets | Digital coupon match - 12in Rising Crust Pizza | 2025-06-23 | 2025-08-03 | 1913.63 | 1746.61 | 1101.74 | 811.89 | 2025-12-31 | 0 |

… (196 more rows in the original file)

**Sheet: Notes**

- How this tracker works
- Every deal is approved by the VP Sales and entered here before it starts. Accrual is booked when the deal is entered: debit 4090 Trade promotion (a reduction of net sales), credit 2150 Accrued trade.
- Verified liability = what we owe on the deal from scan data or proof of performance, for the whole deal, whether or not the customer has claimed it yet. Sales Planning posts it within a week or so of the deal ending.
- Cleared to date = deductions AR has applied to 2150 with close code 10. Nothing else clears a deal.
- Any balance left on a deal is released to 4090 at the fourth month-end after the month the deal ended (a September deal releases January 31). The entry is debit 2150, credit 4090.
- Sales does not see what AR writes off. Questions on a deal balance: Sales Planning, ext 2240.

## Tri-Rivers\_draft\_engagement\_letter\_TR-26-014.pdf

[Open the file](inputs/Tri-Rivers_draft_engagement_letter_TR-26-014.pdf) · PDF, 3 KB

```
Tri-Rivers Recovery Group, LLC   TR-26-014 DRAFT
Page 1
Tri-Rivers Recovery Group, LLC
Trade deduction recovery for food manufacturers | Davenport, Iowa
January 28, 2026
Maple Fork Foods, Inc.
Attention: Scott Gibson, Credit and Collections Manager
Ida Grove, Iowa
Draft engagement letter TR-26-014
This letter sets out the terms on which Tri-Rivers will pursue deductions for Maple Fork Foods (Client).
1. Placement
Client places every deduction over $500 that remains open 60 days after the deduction date. Once placed, a
claim may not be withdrawn, and Client will refer any contact from the customer on that claim to Tri-Rivers.
2. Our work
We request documents from Client, review the claim and file with the customer. First filing is made within 15
business days of placement.
3. Fee
25% of the face amount of each placed claim that is Resolved. Resolved means repaid, credited, offset, or
validated with documentation so that Client can clear it from its books. Promotional claims matched to a Client
deal are Resolved.
4. Invoicing
Monthly, net 10. Fees are not refunded if a customer later reverses a repayment.
5. Results
Across food clients in 2025 we recovered 41% of the dollars we filed inside the customer dispute period.
6. Term
24 months from signature. Either party may end the agreement on 120 days notice after the first 12 months. Fees
remain due on claims placed before the end date.
7. Documents
Client gives us read access to its bills of lading, delivery receipts and deal tracker.
8. Law
Iowa law governs this letter.
Accepted for Client: ______________________ Date: ____________
For Tri-Rivers: ______________________ Date: ____________
```

## Wong\_deductions\_decision\_2026-02-09.eml

[Open the file](inputs/Wong_deductions_decision_2026-02-09.eml) · email, 1 KB

```
From: Jessica Wong <jwong@maplefork-foods.com>
To: Keoni Dixon <kdixon@maplefork-foods.com>
Cc: Abebe Sandoval <asandoval@maplefork-foods.com>
Date: Mon, 09 Feb 2026 16:42:10 -0600
Subject: Deductions: what I need before the budget locks

Keoni,

I have Scott's proposal and I have read it twice. Before I say yes or no I want someone who doesn't run the desk to go through it.

What I want to know:

- What deductions really cost us in FY25. The scorecard says about $994,000. I have repeated that number to the family and I would like to be sure of it.
- Whether Scott's plan is worth doing, all of it or any of it.
- What we should change in AR-14, and what the change is worth in a year.

Some limits. The desk budget for FY26 is $138,000 and I won't add to it. If the desk can run on one seat I want to know, and if it can't I want to see the hours. The budget locks February 27, so if any of the FY26 draft lines need to move, give me the new figures.

The FY25 books stay open until March 6 and the auditors start on the 9th. If anything needs booking, give me the entry and Abebe will look at it.

Ethan will have a view on Hearthland. Hear him out, but I want your recommendation, not a list of options.

Jessica
```

## shipment\_pod\_extract\_FY25.csv

[Open the file](inputs/shipment_pod_extract_FY25.csv) · CSV table, 189 KB

| invoice\_no | invoice\_date | cust\_no | ship\_to\_dc | bol\_no | ship\_from | freight\_terms | carrier | load\_count | seal\_no | seal\_intact | cases\_shipped | case\_price | bol\_signed | must\_arrive\_by | delivered |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418218 | 2025-01-12 | C1010 | Sioux Falls SD | MF77315 | IDG | CPU | CUST | DRV |   |   | 1020 | 29.9 | CLEAN |   | 2025-01-12 |
| 418237 | 2025-01-12 | C1042 | St. Joseph MO | MF77328 | SAC | PPD | HVTL | SLC | 2214047 | Y | 1320 | 26.4 | CLEAN | 2025-01-15 | 2025-01-14 |
| 418246 | 2025-01-12 | C1037 | Fargo ND | MF77342 | IDG | PPD | GNPX | DRV | 2214092 | Y | 900 | 38.2 | CLEAN | 2025-01-14 | 2025-01-13 |
| 418280 | 2025-01-12 | C1024 | Mankato MN | MF77372 | IDG | CPU | CUST | DRV |   |   | 1380 | 44.1 | 44 CS SHORT |   | 2025-01-12 |
| 418305 | 2025-01-12 | C1010 | Sioux Falls SD | MF77382 | IDG | PPD | LMRF | DRV | 2214174 | Y | 840 | 38.2 | CLEAN | 2025-01-14 | 2025-01-15 |
| 418329 | 2025-01-13 | C1042 | Salina KS | MF77411 | IDG | PPD | BTRK | DRV | 2214249 | Y | 840 | 44.1 | CLEAN | 2025-01-17 | 2025-01-16 |
| 418336 | 2025-01-13 | C1010 | Owatonna MN | MF77441 | IDG | PPD | RSVC | DRV | 2214257 | Y | 1200 | 31.75 | CLEAN | 2025-01-16 | 2025-01-16 |
| 418346 | 2025-01-13 | C1010 | Sioux Falls SD | MF77459 | SAC | CPU | CUST | DRV |   |   | 720 | 29.9 | CLEAN |   | 2025-01-13 |
| 418377 | 2025-01-13 | C1024 | Mankato MN | MF77476 | IDG | CPU | CUST | DRV |   |   | 1560 | 31.75 | CLEAN |   | 2025-01-13 |
| 418381 | 2025-01-13 | C1055 | Eau Claire WI | MF77489 | IDG | PPD | BTRK | SLC | 2214345 | Y | 480 | 38.2 | CLEAN | 2025-01-17 | 2025-01-17 |
| 418420 | 2025-01-13 | C1010 | Sioux Falls SD | MF77497 | IDG | CPU | CUST | DRV |   |   | 780 | 31.75 | CLEAN |   | 2025-01-13 |
| 418452 | 2025-01-14 | C1068 | Duluth MN | MF77524 | IDG | CPU | CUST | DRV |   |   | 1380 | 31.75 | CLEAN |   | 2025-01-14 |
| 418478 | 2025-01-14 | C1068 | Duluth MN | MF77530 | IDG | CPU | CUST | DRV |   |   | 900 | 26.4 | CLEAN |   | 2025-01-14 |
| 418487 | 2025-01-14 | C1068 | Duluth MN | MF77556 | SAC | CPU | CUST | DRV |   |   | 660 | 31.75 | CLEAN |   | 2025-01-14 |
| 418492 | 2025-01-14 | C1068 | Duluth MN | MF77561 | SAC | PPD | BTRK | DRV | 2214393 | Y | 1380 | 44.1 | CLEAN | 2025-01-16 | 2025-01-17 |
| 418516 | 2025-01-14 | C1055 | Rockford IL | MF77584 | SAC | PPD | RSVC | SLC | 2214429 | Y | 360 | 44.1 | CLEAN | 2025-01-16 | 2025-01-16 |
| 418550 | 2025-01-14 | C1010 | Owatonna MN | MF77591 | SAC | PPD | BTRK | SLC | 2214498 | Y | 780 | 26.4 | CLEAN | 2025-01-18 | 2025-01-20 |
| 418572 | 2025-01-15 | C1068 | Duluth MN | MF77607 | IDG | CPU | CUST | DRV |   |   | 420 | 44.1 | 6 CS SHORT |   | 2025-01-15 |
| 418599 | 2025-01-15 | C1024 | Mankato MN | MF77609 | IDG | CPU | CUST | DRV |   |   | 1140 | 44.1 | CLEAN |   | 2025-01-15 |
| 418616 | 2025-01-15 | C1037 | Rapid City SD | MF77638 | IDG | PPD | GNPX | DRV | 2214581 | Y | 480 | 38.2 | CLEAN | 2025-01-18 | 2025-01-17 |
| 418649 | 2025-01-15 | C1037 | Rapid City SD | MF77659 | SAC | PPD | RSVC | DRV | 2214588 | Y | 420 | 44.1 | CLEAN | 2025-01-18 | 2025-01-18 |
| 418659 | 2025-01-15 | C1024 | Mankato MN | MF77686 | IDG | CPU | CUST | DRV |   |   | 1440 | 44.1 | CLEAN |   | 2025-01-15 |
| 418666 | 2025-01-15 | C1055 | Eau Claire WI | MF77692 | IDG | PPD | GNPX | DRV | 2214612 | Y | 600 | 44.1 | CLEAN | 2025-01-19 | 2025-01-19 |
| 418677 | 2025-01-16 | C1068 | Duluth MN | MF77713 | IDG | PPD | GNPX | DRV | 2214679 | Y | 840 | 38.2 | CLEAN | 2025-01-18 | 2025-01-18 |
| 418691 | 2025-01-16 | C1055 | Eau Claire WI | MF77717 | IDG | PPD | LMRF | SLC | 2214739 | Y | 720 | 29.9 | CLEAN | 2025-01-18 | 2025-01-18 |
| 418722 | 2025-01-16 | C1024 | Mankato MN | MF77731 | IDG | CPU | CUST | DRV |   |   | 1440 | 38.2 | CLEAN |   | 2025-01-16 |
| 418745 | 2025-01-16 | C1055 | Eau Claire WI | MF77737 | IDG | PPD | HVTL | SLC | 2214752 | Y | 360 | 44.1 | CLEAN | 2025-01-19 | 2025-01-18 |
| 418776 | 2025-01-17 | C1024 | Norfolk NE | MF77761 | IDG | PPD | LMRF | SLC | 2214814 | Y | 1440 | 29.9 | CLEAN | 2025-01-20 | 2025-01-20 |
| 418813 | 2025-01-18 | C1068 | Duluth MN | MF77777 | IDG | CPU | CUST | DRV |   |   | 720 | 26.4 | CLEAN |   | 2025-01-18 |
| 418818 | 2025-01-18 | C1068 | La Crosse WI | MF77807 | IDG | PPD | RSVC | DRV | 2214857 | Y | 1380 | 26.4 | CLEAN | 2025-01-20 | 2025-01-20 |
| 418837 | 2025-01-18 | C1024 | Mankato MN | MF77832 | SAC | CPU | CUST | DRV |   |   | 1320 | 26.4 | CLEAN |   | 2025-01-18 |
| 418863 | 2025-01-18 | C1024 | Norfolk NE | MF77855 | SAC | PPD | BTRK | DRV | 2214873 | Y | 1320 | 44.1 | CLEAN | 2025-01-21 | 2025-01-21 |
| 418887 | 2025-01-19 | C1068 | La Crosse WI | MF77858 | IDG | PPD | LMRF | SLC | 2214925 | Y | 1020 | 44.1 | CLEAN | 2025-01-21 | 2025-01-21 |
| 418917 | 2025-01-19 | C1037 | Rapid City SD | MF77870 | SAC | PPD | BTRK | DRV | 2214980 | Y | 720 | 31.75 | CLEAN | 2025-01-21 | 2025-01-20 |
| 418927 | 2025-01-19 | C1055 | Eau Claire WI | MF77897 | IDG | PPD | GNPX | SLC | 2215055 | Y | 1020 | 38.2 | CLEAN | 2025-01-21 | 2025-01-20 |
| 418933 | 2025-01-19 | C1037 | Fargo ND | MF77925 | IDG | PPD | LMRF | DRV | 2215119 | Y | 900 | 29.9 | CLEAN | 2025-01-23 | 2025-01-23 |
| 418971 | 2025-01-19 | C1010 | Owatonna MN | MF77941 | IDG | PPD | LMRF | SLC | 2215166 | Y | 540 | 29.9 | CLEAN | 2025-01-21 | 2025-01-21 |
| 418979 | 2025-01-19 | C1010 | Owatonna MN | MF77946 | IDG | PPD | LMRF | DRV | 2215203 | Y | 600 | 26.4 | CLEAN | 2025-01-23 | 2025-01-23 |
| 418989 | 2025-01-19 | C1024 | Norfolk NE | MF77952 | SAC | PPD | RSVC | DRV | 2215222 | Y | 1320 | 29.9 | CLEAN | 2025-01-21 | 2025-01-22 |
| 419004 | 2025-01-19 | C1068 | La Crosse WI | MF77972 | SAC | PPD | GNPX | DRV | 2215233 | Y | 420 | 38.2 | CLEAN | 2025-01-21 | 2025-01-21 |
| 419018 | 2025-01-19 | C1073 | Kearney NE | MF77979 | SAC | PPD | GNPX | SLC | 2215296 | Y | 1260 | 38.2 | CLEAN | 2025-01-22 | 2025-01-21 |
| 419048 | 2025-01-20 | C1010 | Owatonna MN | MF78008 | IDG | PPD | GNPX | DRV | 2215327 | Y | 780 | 38.2 | CLEAN | 2025-01-22 | 2025-01-21 |
| 419088 | 2025-01-20 | C1042 | St. Joseph MO | MF78030 | SAC | PPD | GNPX | DRV | 2215413 | Y | 1020 | 38.2 | CLEAN | 2025-01-23 | 2025-01-23 |
| 419128 | 2025-01-21 | C1068 | Duluth MN | MF78054 | IDG | CPU | CUST | DRV |   |   | 660 | 31.75 | 8 CS SHORT |   | 2025-01-21 |
| 419163 | 2025-01-21 | C1042 | Salina KS | MF78084 | IDG | PPD | LMRF | DRV | 2215439 | Y | 360 | 26.4 | CLEAN | 2025-01-24 | 2025-01-24 |
| 419169 | 2025-01-21 | C1010 | Owatonna MN | MF78094 | IDG | PPD | HVTL | DRV | 2215518 | Y | 840 | 44.1 | CLEAN | 2025-01-23 | 2025-01-23 |
| 419193 | 2025-01-21 | C1055 | Eau Claire WI | MF78106 | IDG | PPD | RSVC | DRV | 2215579 | Y | 660 | 31.75 | CLEAN | 2025-01-24 | 2025-01-25 |
| 419207 | 2025-01-22 | C1073 | Moline IL | MF78123 | SAC | CPU | CUST | DRV |   |   | 600 | 44.1 | 24 CS SHORT |   | 2025-01-22 |
| 419222 | 2025-01-22 | C1037 | Rapid City SD | MF78139 | SAC | CPU | CUST | DRV |   |   | 780 | 29.9 | CLEAN |   | 2025-01-22 |
| 419248 | 2025-01-22 | C1042 | Salina KS | MF78143 | SAC | PPD | RSVC | DRV | 2215629 | Y | 1020 | 31.75 | CLEAN | 2025-01-25 | 2025-01-24 |
| 419284 | 2025-01-22 | C1068 | La Crosse WI | MF78173 | IDG | PPD | GNPX | DRV | 2215675 | Y | 840 | 29.9 | CLEAN | 2025-01-24 | 2025-01-24 |
| 419314 | 2025-01-22 | C1010 | Owatonna MN | MF78192 | IDG | PPD | HVTL | DRV | 2215734 | Y | 420 | 29.9 | CLEAN | 2025-01-24 | 2025-01-25 |
| 419353 | 2025-01-23 | C1024 | Mankato MN | MF78209 | IDG | CPU | CUST | DRV |   |   | 1020 | 26.4 | CLEAN |   | 2025-01-23 |
| 419386 | 2025-01-23 | C1055 | Rockford IL | MF78212 | IDG | PPD | LMRF | DRV | 2215745 | Y | 1260 | 38.2 | CLEAN | 2025-01-25 | 2025-01-24 |
| 419389 | 2025-01-23 | C1010 | Owatonna MN | MF78225 | SAC | PPD | LMRF | DRV | 2215806 | Y | 1140 | 31.75 | CLEAN | 2025-01-26 | 2025-01-25 |
| 419396 | 2025-01-23 | C1024 | Mankato MN | MF78238 | IDG | CPU | CUST | DRV |   |   | 780 | 29.9 | CLEAN |   | 2025-01-23 |
| 419431 | 2025-01-24 | C1073 | Kearney NE | MF78248 | IDG | PPD | BTRK | DRV | 2215841 | Y | 420 | 38.2 | CLEAN | 2025-01-26 | 2025-01-25 |
| 419439 | 2025-01-24 | C1024 | Mankato MN | MF78250 | IDG | CPU | CUST | DRV |   |   | 900 | 44.1 | CLEAN |   | 2025-01-24 |
| 419454 | 2025-01-24 | C1037 | Fargo ND | MF78273 | SAC | PPD | GNPX | DRV | 2215873 | Y | 1080 | 29.9 | CLEAN | 2025-01-28 | 2025-01-28 |

… (1,661 more rows and more columns in the original file)
