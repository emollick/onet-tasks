# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Credit\_Insurance\_Endorsement\_and\_Quote.pdf

[Open the file](inputs/Credit_Insurance_Endorsement_and_Quote.pdf) · PDF, 3 KB

```
Bayline Risk Brokers  |  Policy CTI-208814
Page 1
Bayline Risk Brokers
2100 The Alameda, San Jose, CA 95126
June 11, 2026
Margaret Bishop, Chief Financial Officer
Coyote Creek Manufacturing Services, Inc.
Cascade Trade Indemnity policy CTI-208814: Pallas Ridge Robotics, Inc.
Margaret, Cascade has agreed to double the Pallas Ridge buyer limit. They looked at the 2025 audit and the March
quarter. They will not go above $1,500,000 and they will not cover invoices at net 60. I asked twice. The current
endorsement and the quote are set out below.
Endorsement 7 (in force)
Quotation Q-26-0611
Buyer
Pallas Ridge Robotics, Inc.
Pallas Ridge Robotics, Inc.
Buyer limit
$750,000
$1,500,000
Insured percentage
90% of the covered receivable, up to the buyer
limit
90% of the covered receivable, up to the buyer limit
Longest invoice terms covered
Net 45
Net 45
Deductible for this buyer
None
None
Effective
July 1, 2025
July 1, 2026, if accepted by June 30, 2026
Policy period ends
June 30, 2026, renewed through June 30, 2027
on the same terms
June 30, 2027
Additional premium
Included in base policy
0.35% of all shipments invoiced to the buyer from
July 1, 2026, on top of the base premium
Terms that apply to both
1. Cover is for undisputed invoices for goods shipped. Work in process, stock on hand and supplier purchase
commitments are not covered.
2. An invoice issued on terms longer than net 45 is not covered for any part of its value.
3. Shipments made while any invoice to the buyer is more than 30 days past due are not covered. An overdue
invoice of more than 60 days must be reported to Cascade.
4. Cascade may reduce or withdraw the buyer limit at any time on written notice. Shipments already made keep
their cover. Later shipments do not.
5. Under the quotation, the buyer's quarterly financial statements are to be sent to Cascade within 45 days of
quarter end.
Covered loss is paid 90 days after a claim is filed, or on proof of insolvency if sooner. If you want the higher limit I
need your acceptance by June 30.
Betty Vasquez
Senior Account Executive
```

## FIN-014\_Customer\_Credit\_and\_Program\_Exposure\_RevE.docx

[Open the file](inputs/FIN-014_Customer_Credit_and_Program_Exposure_RevE.docx) · Word document, 39 KB

| **Rev** | **Effective**    | **Owner**               | **Approved**                      |
|---------|------------------|-------------------------|-----------------------------------|
| E       | January 12, 2026 | Chief Financial Officer | Credit Committee, January 8, 2026 |

#### 1. Purpose

We build to customer forecasts with customer-specific parts. By the time an invoice is raised we may already have spent or committed several times its value. This policy sets how much we will have at risk with one customer, how that is measured, and who may approve it.

#### 2. Who approves

The Credit and Risk Analyst prepares the paper. The Chief Financial Officer approves gross exposure up to \$1,000,000. Above that the Credit Committee decides (CFO, VP Sales, Director of Supply Chain). For each customer the committee approves:

- an accounts receivable credit limit;

- payment terms;

- a material authorization, which is the most we may have at cost in firm purchase orders, stock and work in process for the customer at any month end;

- the security and other conditions that must be in place, and when.

#### 3. Measuring exposure

Exposure is projected at each month end from the review date until the last invoice of the program is due. Every item sits in one bucket on any date.

| **Bucket**                         | **Counts from**                              | **Counts until**      | **Value**                                                     |
|------------------------------------|----------------------------------------------|-----------------------|---------------------------------------------------------------|
| Firm purchase orders               | the date the line can no longer be cancelled | dock date             | order value                                                   |
| Stock on hand                      | dock date                                    | kitted to the floor   | material cost. Includes residual stock with no lot against it |
| Work in process and finished goods | kitted to the floor                          | shipped               | material cost plus full standard conversion cost of the lot   |
| Accounts receivable                | invoice date                                 | expected payment date | invoice amount                                                |

Expected payment date is the invoice due date plus the customer's days beyond terms. Days beyond terms is the average lateness of invoices paid in the six months to the review date, weighted by invoice amount and rounded up to a whole day. Early payment counts as zero. Credit memos are left out.

Gross exposure is the sum of the four buckets. Net exposure is gross exposure less the credits in section 4, and not less than zero.

#### 4. Credits against exposure

| **Security**                                                                                                 | **Credit allowed**                                                                                                                           |
|--------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Trade credit insurance                                                                                       | 90% of covered receivables, up to 90% of the buyer limit in force. No credit for stock, work in process or purchase orders.                  |
| Cash deposit                                                                                                 | 100% of cash received and still held                                                                                                         |
| Irrevocable standby letter of credit                                                                         | 100% of face value once we hold the original. Issuing bank rated A- or better. Expiry at least 30 days after the last expected payment date. |
| Security interest in goods sold (UCC-1), parent or investor comfort letters, customer inventory undertakings | None. Worth having, but they do not reduce net exposure.                                                                                     |

#### 5. Credit class

Score each line on the latest statements, the ledger and a trade credit report less than 60 days old. Add the points.

| **Factor**                              | **3 points**                        | **2 points**             | **1 point**                 | **0 points**          |
|-----------------------------------------|-------------------------------------|--------------------------|-----------------------------|-----------------------|
| Current ratio                           | 2.00 or more                        | 1.50 to 1.99             | 1.00 to 1.49                | below 1.00            |
| Total liabilities to tangible net worth | 1.0 or less                         | over 1.0 to 2.0          | over 2.0 to 4.0             | over 4.0, or negative |
| Earnings or cash runway                 | profit last year and latest quarter | runway 12 months or more | runway 6 to under 12 months | runway under 6 months |
| Days beyond terms with us               | 5 or fewer                          | 6 to 15                  | 16 to 30                    | over 30               |
| Trade credit score (0 to 100)           | 80 or more                          | 60 to 79                 | 40 to 59                    | below 40              |
| Years since incorporation               | 10 or more                          | 5 to under 10            | 2 to under 5                | under 2               |

Tangible net worth is equity less capitalized software and intangibles. Runway is cash above any lender minimum, divided by average monthly cash used in operations and capital expenditure in the latest quarter. It is counted from the balance sheet date.

| **Class** | **Points** | **Most net exposure at any month end**                 | **Longest terms**                             |
|-----------|------------|--------------------------------------------------------|-----------------------------------------------|
| A         | 15 to 18   | \$4,000,000                                            | Net 60                                        |
| B         | 11 to 14   | \$2,250,000                                            | Net 60                                        |
| C         | 7 to 10    | the lower of \$1,000,000 and 15% of tangible net worth | Net 30, or net 45 if the invoices are insured |
| D         | 3 to 6     | \$350,000                                              | Net 30                                        |
| E         | 0 to 2     | none; cash in advance                                  | Prepaid                                       |

The committee does not approve net exposure above the class limit. Where a program would exceed it, the paper recommends how to bring it inside.

#### 6. Running the account

- No purchase order is released for a program until its conditions are met or the committee has set a later date for them.

- Shipments and new purchase orders stop when any undisputed invoice is more than 20 days past due, or when the credit limit or material authorization would be exceeded. The CFO may release a hold.

- Accounts in class C, D or E are reviewed monthly while a program is running.

#### 7. The committee paper

No more than three pages, with the exposure workbook behind it. Put the recommendation and the numbers to be approved first. Show exposure by month end as the customer asked for it and as recommended. State what the protections cost against program gross margin at standard.

## Pallas\_Ridge\_AR\_Ledger\_2026-06-12.xlsx

[Open the file](inputs/Pallas_Ridge_AR_Ledger_2026-06-12.xlsx) · Excel workbook, 8 KB

**Sheet: Invoices**

| Coyote Creek Manufacturing Services, Inc. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Customer ledger: C-1184 Pallas Ridge Robotics, Inc.   \|   05/23/2025 to 06/12/2026   \|   Net 30   \|   Credit limit \$750,000 |   |   |   |   |   |   |   |   |   |   |   |
| Run 06/12/2026 16:20  L. Kowalski |   |   |   |   |   |   |   |   |   |   |   |
| Doc no. | Type | Customer PO | Lot | Doc date | Terms (days) | Due date | Amount | Paid date | Amount paid | Open 06/12/2026 | Note |
| 41163 | INV | PR-PO-2207 | G2-06A | 2025-05-23 | 30 | 2025-06-22 | 92000 | 2025-06-23 | 92000 | 0 |   |
| 41194 | INV | PR-PO-2207 | G2-06B | 2025-06-06 | 30 | 2025-07-06 | 84112.5 | 2025-07-04 | 84112.5 | 0 |   |
| 41213 | INV | PR-PO-2207 | G2-07A | 2025-06-20 | 30 | 2025-07-20 | 91048 | 2025-07-21 | 91048 | 0 |   |
| 41240 | INV | PR-PO-2207 | G2-07B | 2025-07-04 | 30 | 2025-08-03 | 85236.2 | 2025-08-05 | 85236.2 | 0 |   |
| 41275 | INV | PR-PO-2207 | G2-08A | 2025-07-18 | 30 | 2025-08-17 | 92960 | 2025-08-18 | 92960 | 0 |   |
| 41298 | INV | PR-PO-2207 | G2-08B | 2025-08-01 | 30 | 2025-08-31 | 83152.5 | 2025-09-03 | 83152.5 | 0 |   |
| 41329 | INV | PR-PO-2207 | G2-09A | 2025-08-15 | 30 | 2025-09-14 | 91568 | 2025-09-16 | 91568 | 0 |   |
| 41348 | INV | PR-PO-2207 | G2-09B | 2025-08-29 | 30 | 2025-09-28 | 84716.2 | 2025-10-03 | 84716.2 | 0 |   |
| 41375 | INV | PR-PO-2291 | G2-10A | 2025-09-12 | 30 | 2025-10-12 | 84120 | 2025-10-16 | 84120 | 0 |   |
| 41410 | INV | PR-PO-2291 | G2-10B | 2025-09-26 | 30 | 2025-10-26 | 79592.5 | 2025-10-29 | 79592.5 | 0 |   |
| 41433 | INV | PR-PO-2291 | G2-11A | 2025-10-10 | 30 | 2025-11-09 | 85848 | 2025-11-17 | 84698 | 0 | Short-paid \$1,150, cleared by CM-0872 |
| CM-0872 | CM | PR-PO-2291 | G2-11A | 2025-11-14 |   |   | -1150 | 2025-11-17 |   | 0 | Connector rework credit, RMA 5518 |
| 41464 | INV | PR-PO-2291 | G2-11B | 2025-10-24 | 30 | 2025-11-23 | 78036.2 | 2025-11-28 | 78036.2 | 0 |   |
| 41483 | INV | PR-PO-2291 | G2-12A | 2025-11-07 | 30 | 2025-12-07 | 91000 | 2025-12-15 | 91000 | 0 |   |
| 41510 | INV | PR-PO-2291 | G2-12B | 2025-11-21 | 30 | 2025-12-21 | 85112.5 | 2025-12-26 | 85112.5 | 0 |   |
| 41545 | INV | PR-PO-2291 | G2-13A | 2025-12-05 | 30 | 2026-01-04 | 93008 | 2026-01-12 | 93008 | 0 |   |
| 41568 | INV | PR-PO-2291 | G2-13B | 2025-12-19 | 30 | 2026-01-18 | 83276.2 | 2026-01-27 | 83276.2 | 0 |   |
| 41599 | INV | PR-PO-2364 | G2-14A | 2026-01-02 | 30 | 2026-02-01 | 91520 | 2026-02-09 | 91520 | 0 |   |
| 41618 | INV | PR-PO-2364 | G2-14B | 2026-01-16 | 30 | 2026-02-15 | 84592.5 | 2026-02-25 | 84592.5 | 0 |   |
| 41645 | INV | PR-PO-2364 | G2-15A | 2026-01-30 | 30 | 2026-03-01 | 90368 | 2026-03-13 | 90368 | 0 |   |
| 41680 | INV | PR-PO-2364 | G2-15B | 2026-02-13 | 30 | 2026-03-15 | 85916.2 | 2026-03-24 | 85916.2 | 0 |   |
| 41703 | INV | PR-PO-2364 | G2-16A | 2026-02-27 | 30 | 2026-03-29 | 92000 | 2026-04-10 | 92000 | 0 | Promised 4/3, paid 4/10 |
| 41734 | INV | PR-PO-2364 | G2-16B | 2026-03-13 | 30 | 2026-04-12 | 84112.5 | 2026-04-27 | 84112.5 | 0 |   |
| 41753 | INV | PR-PO-2364 | G2-17A | 2026-03-27 | 30 | 2026-04-26 | 91048 | 2026-05-07 | 91048 | 0 |   |
| 41780 | INV | PR-PO-2364 | G2-17B | 2026-04-10 | 30 | 2026-05-10 | 85236.2 | 2026-05-22 | 85236.2 | 0 |   |
| 41815 | INV | PR-PO-2364 | G2-18A | 2026-04-24 | 30 | 2026-05-24 | 92960 | 2026-06-08 | 92960 | 0 |   |
| 41838 | INV | PR-PO-2364 | G2-18B | 2026-05-08 | 30 | 2026-06-07 | 83152.5 |   |   | 83152.5 | Promised for 6/19 check run |
| 41869 | INV | PR-PO-2364 | G2-19A | 2026-05-22 | 30 | 2026-06-21 | 91568 |   |   | 91568 |   |
| 41888 | INV | PR-PO-2364 | G2-19B | 2026-06-05 | 30 | 2026-07-05 | 84716.2 |   |   | 84716.2 |   |
|   |   |   |   |   |   | Total | 2,440,827.25 |   | 2,181,390.50 | 259437 |   |

## Pallas\_Ridge\_Build\_and\_Material\_Plan\_rev4.xlsx

[Open the file](inputs/Pallas_Ridge_Build_and_Material_Plan_rev4.xlsx) · Excel workbook, 12 KB

**Sheet: Lots**

| Pallas Ridge Robotics: build plan, Gen 2 close-out and Gen 3 ramp |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Plan rev 4, 06/11/2026   H. Butler (program) / M. Rogers (materials) |   |   |   |   |   |   |   |   |   |   |   |
| Customer schedule letter 06/09/2026. One shipment per lot, invoiced on ship date. Title passes at our dock. |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Assembly | Sets | Kit to floor | Ship / invoice | Price per set | Invoice value | Std material per set | Material at std | Std conversion per set | Conversion at std | Note |
| G2-20 | PR-200 motor board | 320 | 2026-06-08 | 2026-06-26 | 550 | 176000 | 400 | 128000 | 68.75 | 22000 | Already released to floor |
| G2-21 | PR-200 motor board | 320 | 2026-07-06 | 2026-07-24 | 550 | 176000 | 400 | 128000 | 68.75 | 22000 |   |
| G2-22 | PR-200 motor board | 320 | 2026-08-03 | 2026-08-21 | 550 | 176000 | 400 | 128000 | 68.75 | 22000 | Last Gen 2 lot |
| G3-01 | PR-300 controller set | 300 | 2026-09-08 | 2026-09-28 | 1385 | 415500 | 1035 | 310500 | 162 | 48600 | First production lot |
| G3-02 | PR-300 controller set | 400 | 2026-10-05 | 2026-10-26 | 1385 | 554000 | 1035 | 414000 | 162 | 64800 |   |
| G3-03 | PR-300 controller set | 500 | 2026-11-02 | 2026-11-24 | 1385 | 692500 | 1035 | 517500 | 162 | 81000 |   |
| G3-04 | PR-300 controller set | 500 | 2026-11-25 | 2026-12-18 | 1385 | 692500 | 1035 | 517500 | 162 | 81000 |   |
| G3-05 | PR-300 controller set | 550 | 2027-01-04 | 2027-01-25 | 1385 | 761750 | 1035 | 569250 | 162 | 89100 |   |
| G3-06 | PR-300 controller set | 550 | 2027-02-01 | 2027-02-22 | 1385 | 761750 | 1035 | 569250 | 162 | 89100 |   |

**Sheet: Gen 3 PO plan**

| Gen 3 material PO plan (no Gen 3 POs placed yet) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| First release is 06/24/2026. "Firm from" is the date we can no longer cancel; from then on we own the line. |   |   |   |   |   |   |   |   |   |   |   |   |
| All parts are customer-specific. Each line is consumed by its own lot. Quoted prices. |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | For lot | Our P/N | Description | Supplier | Qty | Unit cost | Extended | Place PO | Order terms | Firm from | Dock date | Note |
| 10 | G3-01 | PR-71004-02 | Compute module, 8-core SoM | Norbay Component Supply | 300 | 318 | 95400 | 2026-06-24 | NCNR | 2026-06-24 | 2026-08-21 | Allocation buy, lots 01-03 |
| 20 | G3-01 | PR-71019-01 | SiC power module, 3-phase | Norbay Component Supply | 300 | 172 | 51600 | 2026-06-24 | NCNR | 2026-06-24 | 2026-08-21 | Allocation buy, lots 01-03 |
| 30 | G3-01 | PR-70655-00 | LPDDR / eMMC set | Ardent Memory Sales | 300 | 96 | 28800 | 2026-06-26 | NCNR | 2026-06-26 | 2026-08-25 |   |
| 40 | G3-01 | PR-80212-C | PCB fab set, 14-layer + 6-layer | Tri-Valley Circuits | 300 | 98 | 29400 | 2026-07-22 | Cancel to 21 days before dock | 2026-08-05 | 2026-08-26 |   |
| 50 | G3-01 | PR-60330-01 | Connector and harness kit | Westlake Interconnect | 300 | 84 | 25200 | 2026-07-02 | Cancel to 30 days before dock | 2026-07-28 | 2026-08-27 |   |
| 60 | G3-01 | PR-71140-00 | IMU and current sensor set | Sensotek West | 300 | 71 | 21300 | 2026-06-24 | Cancel to 30 days before dock | 2026-07-26 | 2026-08-25 |   |
| 70 | G3-01 | PR-5XXXX kit | Passives and discretes | Norbay Component Supply | 300 | 52 | 15600 | 2026-07-08 | Cancel to 14 days before dock | 2026-08-05 | 2026-08-19 |   |
| 80 | G3-01 | PR-90087-B | Heat sink, enclosure, hardware | Alviso Precision Sheet Metal | 300 | 144 | 43200 | 2026-07-14 | Cancel to 21 days before dock | 2026-08-07 | 2026-08-28 |   |
| 90 | G3-02 | PR-71004-02 | Compute module, 8-core SoM | Norbay Component Supply | 400 | 318 | 127200 | 2026-06-24 | NCNR | 2026-06-24 | 2026-09-17 | Allocation buy, lots 01-03 |
| 100 | G3-02 | PR-71019-01 | SiC power module, 3-phase | Norbay Component Supply | 400 | 172 | 68800 | 2026-06-24 | NCNR | 2026-06-24 | 2026-09-17 | Allocation buy, lots 01-03 |
| 110 | G3-02 | PR-70655-00 | LPDDR / eMMC set | Ardent Memory Sales | 400 | 96 | 38400 | 2026-07-24 | NCNR | 2026-07-24 | 2026-09-21 |   |
| 120 | G3-02 | PR-80212-C | PCB fab set, 14-layer + 6-layer | Tri-Valley Circuits | 400 | 98 | 39200 | 2026-08-18 | Cancel to 21 days before dock | 2026-09-01 | 2026-09-22 |   |
| 130 | G3-02 | PR-60330-01 | Connector and harness kit | Westlake Interconnect | 400 | 84 | 33600 | 2026-07-29 | Cancel to 30 days before dock | 2026-08-24 | 2026-09-23 |   |
| 140 | G3-02 | PR-71140-00 | IMU and current sensor set | Sensotek West | 400 | 71 | 28400 | 2026-07-21 | Cancel to 30 days before dock | 2026-08-22 | 2026-09-21 |   |
| 150 | G3-02 | PR-5XXXX kit | Passives and discretes | Norbay Component Supply | 400 | 52 | 20800 | 2026-08-04 | Cancel to 14 days before dock | 2026-09-01 | 2026-09-15 |   |
| 160 | G3-02 | PR-90087-B | Heat sink, enclosure, hardware | Alviso Precision Sheet Metal | 400 | 144 | 57600 | 2026-08-11 | Cancel to 21 days before dock | 2026-09-04 | 2026-09-25 |   |
| 170 | G3-03 | PR-71004-02 | Compute module, 8-core SoM | Norbay Component Supply | 500 | 318 | 159000 | 2026-06-24 | NCNR | 2026-06-24 | 2026-10-15 | Allocation buy, lots 01-03 |
| 180 | G3-03 | PR-71019-01 | SiC power module, 3-phase | Norbay Component Supply | 500 | 172 | 86000 | 2026-06-24 | NCNR | 2026-06-24 | 2026-10-15 | Allocation buy, lots 01-03 |
| 190 | G3-03 | PR-70655-00 | LPDDR / eMMC set | Ardent Memory Sales | 500 | 96 | 48000 | 2026-08-21 | NCNR | 2026-08-21 | 2026-10-19 |   |
| 200 | G3-03 | PR-80212-C | PCB fab set, 14-layer + 6-layer | Tri-Valley Circuits | 500 | 98 | 49000 | 2026-09-15 | Cancel to 21 days before dock | 2026-09-29 | 2026-10-20 |   |
| 210 | G3-03 | PR-60330-01 | Connector and harness kit | Westlake Interconnect | 500 | 84 | 42000 | 2026-08-26 | Cancel to 30 days before dock | 2026-09-21 | 2026-10-21 |   |
| 220 | G3-03 | PR-71140-00 | IMU and current sensor set | Sensotek West | 500 | 71 | 35500 | 2026-08-18 | Cancel to 30 days before dock | 2026-09-19 | 2026-10-19 |   |
| 230 | G3-03 | PR-5XXXX kit | Passives and discretes | Norbay Component Supply | 500 | 52 | 26000 | 2026-09-01 | Cancel to 14 days before dock | 2026-09-29 | 2026-10-13 |   |
| 240 | G3-03 | PR-90087-B | Heat sink, enclosure, hardware | Alviso Precision Sheet Metal | 500 | 144 | 72000 | 2026-09-08 | Cancel to 21 days before dock | 2026-10-02 | 2026-10-23 |   |
| 250 | G3-04 | PR-71004-02 | Compute module, 8-core SoM | Norbay Component Supply | 500 | 318 | 159000 | 2026-08-17 | NCNR | 2026-08-17 | 2026-11-06 | Allocation buy, lots 04-06 |
| 260 | G3-04 | PR-71019-01 | SiC power module, 3-phase | Norbay Component Supply | 500 | 172 | 86000 | 2026-08-17 | NCNR | 2026-08-17 | 2026-11-06 | Allocation buy, lots 04-06 |
| 270 | G3-04 | PR-70655-00 | LPDDR / eMMC set | Ardent Memory Sales | 500 | 96 | 48000 | 2026-09-11 | NCNR | 2026-09-11 | 2026-11-11 |   |
| 280 | G3-04 | PR-80212-C | PCB fab set, 14-layer + 6-layer | Tri-Valley Circuits | 500 | 98 | 49000 | 2026-10-08 | Cancel to 21 days before dock | 2026-10-22 | 2026-11-12 |   |
| 290 | G3-04 | PR-60330-01 | Connector and harness kit | Westlake Interconnect | 500 | 84 | 42000 | 2026-09-18 | Cancel to 30 days before dock | 2026-10-14 | 2026-11-13 |   |
| 300 | G3-04 | PR-71140-00 | IMU and current sensor set | Sensotek West | 500 | 71 | 35500 | 2026-09-10 | Cancel to 30 days before dock | 2026-10-12 | 2026-11-11 |   |
| 310 | G3-04 | PR-5XXXX kit | Passives and discretes | Norbay Component Supply | 500 | 52 | 26000 | 2026-09-24 | Cancel to 14 days before dock | 2026-10-22 | 2026-11-05 |   |
| 320 | G3-04 | PR-90087-B | Heat sink, enclosure, hardware | Alviso Precision Sheet Metal | 500 | 144 | 72000 | 2026-10-02 | Cancel to 21 days before dock | 2026-10-26 | 2026-11-16 |   |
| 330 | G3-05 | PR-71004-02 | Compute module, 8-core SoM | Norbay Component Supply | 550 | 318 | 174900 | 2026-08-17 | NCNR | 2026-08-17 | 2026-12-17 | Allocation buy, lots 04-06 |
| 340 | G3-05 | PR-71019-01 | SiC power module, 3-phase | Norbay Component Supply | 550 | 172 | 94600 | 2026-08-17 | NCNR | 2026-08-17 | 2026-12-17 | Allocation buy, lots 04-06 |
| 350 | G3-05 | PR-70655-00 | LPDDR / eMMC set | Ardent Memory Sales | 550 | 96 | 52800 | 2026-10-23 | NCNR | 2026-10-23 | 2026-12-21 |   |
| 360 | G3-05 | PR-80212-C | PCB fab set, 14-layer + 6-layer | Tri-Valley Circuits | 550 | 98 | 53900 | 2026-11-17 | Cancel to 21 days before dock | 2026-12-01 | 2026-12-22 |   |
| 370 | G3-05 | PR-60330-01 | Connector and harness kit | Westlake Interconnect | 550 | 84 | 46200 | 2026-10-28 | Cancel to 30 days before dock | 2026-11-23 | 2026-12-23 |   |
| 380 | G3-05 | PR-71140-00 | IMU and current sensor set | Sensotek West | 550 | 71 | 39050 | 2026-10-20 | Cancel to 30 days before dock | 2026-11-21 | 2026-12-21 |   |
| 390 | G3-05 | PR-5XXXX kit | Passives and discretes | Norbay Component Supply | 550 | 52 | 28600 | 2026-11-03 | Cancel to 14 days before dock | 2026-12-01 | 2026-12-15 |   |
| 400 | G3-05 | PR-90087-B | Heat sink, enclosure, hardware | Alviso Precision Sheet Metal | 550 | 144 | 79200 | 2026-11-09 | Cancel to 21 days before dock | 2026-12-03 | 2026-12-24 |   |
| 410 | G3-06 | PR-71004-02 | Compute module, 8-core SoM | Norbay Component Supply | 550 | 318 | 174900 | 2026-08-17 | NCNR | 2026-08-17 | 2027-01-14 | Allocation buy, lots 04-06 |
| 420 | G3-06 | PR-71019-01 | SiC power module, 3-phase | Norbay Component Supply | 550 | 172 | 94600 | 2026-08-17 | NCNR | 2026-08-17 | 2027-01-14 | Allocation buy, lots 04-06 |
| 430 | G3-06 | PR-70655-00 | LPDDR / eMMC set | Ardent Memory Sales | 550 | 96 | 52800 | 2026-11-20 | NCNR | 2026-11-20 | 2027-01-18 |   |
| 440 | G3-06 | PR-80212-C | PCB fab set, 14-layer + 6-layer | Tri-Valley Circuits | 550 | 98 | 53900 | 2026-12-15 | Cancel to 21 days before dock | 2026-12-29 | 2027-01-19 |   |
| 450 | G3-06 | PR-60330-01 | Connector and harness kit | Westlake Interconnect | 550 | 84 | 46200 | 2026-11-25 | Cancel to 30 days before dock | 2026-12-21 | 2027-01-20 |   |
| 460 | G3-06 | PR-71140-00 | IMU and current sensor set | Sensotek West | 550 | 71 | 39050 | 2026-11-17 | Cancel to 30 days before dock | 2026-12-19 | 2027-01-18 |   |
| 470 | G3-06 | PR-5XXXX kit | Passives and discretes | Norbay Component Supply | 550 | 52 | 28600 | 2026-12-01 | Cancel to 14 days before dock | 2026-12-29 | 2027-01-12 |   |
| 480 | G3-06 | PR-90087-B | Heat sink, enclosure, hardware | Alviso Precision Sheet Metal | 550 | 144 | 79200 | 2026-12-08 | Cancel to 21 days before dock | 2027-01-01 | 2027-01-22 |   |
|   |   |   |   |   |   | Total | 2898000 |   |   |   |   |   |

**Sheet: Gen 2 stock**

| Gen 2 material at standard cost, 06/12/2026 |   |   |   |   |
|---|---|---|---|---|
| All Gen 2 material is in house. No open Gen 2 POs. |   |   |   |   |
| For lot | Status | Where | Value | Note |
| G2-20 | In WIP | Kitted 06/08/2026 | 128000 | WIP value incl. conversion is 150,000 until ship |
| G2-21 | On hand | Stockroom, loc PR-2 | 128000 |   |
| G2-22 | On hand | Stockroom, loc PR-2 | 128000 |   |
| None | On hand | Stockroom, loc PR-E&amp;O | 41300 | Residual after G2-22: 1,160 connectors, 410 FETs, 96 PCB fabs. PR-200 only, no other customer use, no return rights. Not used on Gen 3. |

## Pallas\_Ridge\_Financial\_Statements\_FY24-Q1-26.pdf

[Open the file](inputs/Pallas_Ridge_Financial_Statements_FY24-Q1-26.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Pallas Ridge Robotics, Inc.  |  Confidential
Page 1
Pallas Ridge Robotics, Inc.
Condensed financial statements. Fiscal years ended December 31, 2024 and 2025 (from audited statements) and
quarter ended March 31, 2026 (unaudited, prepared by management). Provided to trade creditors in confidence.
Balance sheets
$ thousands
Dec 31, 2024
Dec 31, 2025
Mar 31, 2026
Cash and cash equivalents
25,290
12,760
9,420
Accounts receivable, net
1,940
2,870
3,110
Inventory
3,180
4,060
4,290
Prepaid expenses
520
590
610
Total current assets
30,930
20,280
17,430
Property and equipment, net
3,650
3,880
3,900
Capitalized software and intangibles
1,420
1,740
1,790
Other assets
260
260
260
Total assets
36,260
26,160
23,380
Accounts payable
2,050
3,420
3,780
Accrued liabilities
1,610
2,280
2,190
Deferred revenue
980
1,560
1,720
Current portion of term loan
-
1,000
1,500
Total current liabilities
4,640
8,260
9,190
Term loan, long-term
5,000
4,000
3,500
Other long-term liabilities
640
560
540
Total liabilities
10,280
12,820
13,230
Preferred and common stock, paid-in capital
58,900
59,780
60,020
Accumulated deficit
(32,920)
(46,440)
(49,870)
Total stockholders' equity
25,980
13,340
10,150
Total liabilities and equity
36,260
26,160
23,380
Statements of operations
$ thousands
FY2024
FY2025
Q1 2026
Revenue
12,480
21,350
6,240
Cost of revenue
(9,610)
(15,585)
(4,430)
Gross profit
2,870
5,765
1,810
Research and development
(9,240)
(10,120)
(2,780)
Sales and marketing
(4,180)
(5,060)
(1,340)
General and administrative
(3,350)
(3,890)
(1,010)
Operating loss
(13,900)
(13,305)
(3,320)
Interest, net
410
(215)
(110)
Net loss
(13,490)
(13,520)
(3,430)

--- page 2 of 2 ---
Pallas Ridge Robotics, Inc.  |  Confidential
Page 2
Statements of cash flows
$ thousands
FY2025
Q1 2026
Net loss
(13,520)
(3,430)
Depreciation and amortization
1,060
290
Stock-based compensation
880
240
Accounts receivable
(930)
(240)
Inventory
(880)
(230)
Prepaid expenses
(70)
(20)
Accounts payable
1,370
360
Accrued liabilities
670
(90)
Deferred revenue
580
160
Other liabilities
(80)
(20)
Net cash used in operating activities
(10,920)
(2,980)
Capital expenditure and capitalized software
(1,610)
(360)
Financing activities
-
-
Net change in cash
(12,530)
(3,340)
Cash, beginning
25,290
12,760
Cash, end
12,760
9,420
Selected notes
1. Company. The Company was incorporated in Delaware in March 2018 and designs autonomous carts for
warehouses and light manufacturing. Products have shipped commercially since 2020. The Company has financed
operations mainly through preferred stock, most recently a Series B round completed in March 2024.
2. Liquidity. The Company has incurred losses in every year since inception. Management expects to raise
additional equity during 2026. The auditor's report on the 2025 statements is unqualified and includes an
emphasis-of-matter paragraph drawing attention to this note.
3. Cash. All cash is held at Redwood Peninsula Bank. No cash was restricted at March 31, 2026, apart from the
covenant described in note 4.
4. Term loan. $5.0 million term loan from Redwood Peninsula Bank, repayable in ten quarterly installments of
$500,000 beginning September 30, 2026 and secured by a first-priority lien on all assets. The loan agreement
requires the Company to hold at least $3.0 million of unrestricted cash with the bank at all times. Falling below the
minimum is an event of default and allows the bank to call the loan. Cash pledged to the bank for letters of credit
does not count toward the minimum.
5. Customers. Two customers made up 47% of 2025 revenue (2024: 52%).
6. Purchase commitments. The Company buys assembled electronics from contract manufacturers and is
responsible under those agreements for excess and non-cancellable material ordered to its forecast.
```

## Pallas\_Ridge\_credit\_request.eml

[Open the file](inputs/Pallas_Ridge_credit_request.eml) · email, 2 KB

```
From: David West <dwest@coyotecreekms.com>
To: Margaret Bishop <mbishop@coyotecreekms.com>
Date: Wed, 10 Jun 2026 08:42:00 -0700
Subject: FW: Gen 3 production award, credit line and terms

Margaret,

Gen 3 is ours if we can get the credit side done. Rosa's note is below. They want an answer by Friday the 19th because their schedule has our first parts buys going out on the 24th. Price is agreed at $1,385 a set and I have no room left in it.

I told her I'd push for the terms.

David West
VP Sales
Coyote Creek Manufacturing Services

-----Original Message-----
From: Rosa Reynolds <rosa.reynolds@pallasridge.com>
Sent: Tuesday, June 9, 2026 5:15 PM
To: David West
Subject: Gen 3 production award, credit line and terms

David,

We are ready to award the Gen 3 controller set (PR-300) to Coyote Creek: 2,800 sets in six lots, first shipment September 28, last one February 22. Schedule is with Hector. Gen 2 closes out with the August lot as planned.

To support the ramp we need two changes to our account:

  1. Credit limit raised from $750,000 to $2,250,000.
  2. Terms moved from net 30 to net 60 for everything shipped from July 1.

I expect your finance team will want something in return, so here is where we stand.

- Deposit. We can fund up to $400,000 in July against long-lead parts, credited back on the last two lot invoices.
- Standby letter of credit. Alternatively Redwood Peninsula Bank (rated A-) will issue an irrevocable standby for up to $400,000. They need about three weeks and they will hold our cash against it. Deposit or standby comes out of the same cash, so I would much rather give you one than both.
- Buying the compute modules ourselves and consigning them to you. We looked at this and we can't do it. We don't have the purchasing staff or the allocation.
- Gen 2 leftovers. We know there will be some residual stock when Gen 2 ends. Send me a list and we will buy it.
- Reporting. Happy to send monthly financials and a cash balance within 20 days of month end.

On funding: we are raising a Series C, target $30 million, and plan to close in November. We are in meetings with leads now and do not have a signed term sheet yet. March quarter financials went to Larry last month with the 2025 audit.

We would like this settled by June 19.

Rosa Reynolds
Chief Financial Officer
Pallas Ridge Robotics, Inc.
1140 Murphy Ranch Court, Milpitas, CA 95035
```

## Rogers\_supplier\_options.eml

[Open the file](inputs/Rogers_supplier_options.eml) · email, 2 KB

```
From: Minh Rogers <mrogers@coyotecreekms.com>
To: Margaret Bishop <mbishop@coyotecreekms.com>
Cc: Hector Butler <hbutler@coyotecreekms.com>
Date: Thu, 11 Jun 2026 14:06:00 -0700
Subject: Pallas Ridge Gen 3: what suppliers will give us

Margaret,

You asked what we can do on the material side to keep from being stuck with Gen 3 parts.

1. Norbay stocking program: yes, available.
   Covers the compute module and the power module, all six lots. Norbay buys to our forecast and holds the parts in its Hayward warehouse. We still place the POs on the planned dates, but a line only becomes firm on us 30 days before its dock date (or on the PO date if that is later). Until then we can cancel or push it at no charge. Cost is 2.0% on the unit price of those two parts. They need the agreement signed by June 23, before the first release. It can't be added after the POs are placed.

2. Memory: no. Ardent is NCNR, take it or leave it. That is why I only place it about 8 weeks out.

3. Everything else: cancel windows are already in the PO plan. I asked for shorter ones and got nowhere.

4. Holding back later lots: our choice. If we don't release lot 5, the first dollar we'd commit on it is the memory PO. Nothing for lot 5 is firm before that if we're on the Norbay program. On the plan as it stands the compute and power modules for lots 4 to 6 go firm together on August 17. If a lot release slips, Hector says the ship date moves out about a week for every week we wait.

PO plan is rev 4, sent to you and Hector this morning. It shows today's terms, not the Norbay program.

Minh Rogers
Director of Supply Chain
Coyote Creek Manufacturing Services
```

## Trade\_Credit\_Report\_GX-4471902.pdf

[Open the file](inputs/Trade_Credit_Report_GX-4471902.pdf) · PDF, 4 KB

```
Golden Gate Trade Credit Exchange  |  GX-4471902
Page 1
Golden Gate Trade Credit Exchange
Business credit report. Ref GX-4471902. Ordered by Coyote Creek Manufacturing Services, June 10, 2026
Subject
Pallas Ridge Robotics, Inc., 1140 Murphy Ranch Court, Milpitas, CA 95035
Legal form
Delaware corporation, active. Registered in California. Incorporated March 14, 2018
Business
Industrial mobile robots (NAICS 333922, 333998)
Employees
118
Officers on file
Reggie Wright, Chief Executive Officer; Rosa Reynolds, Chief Financial Officer
Score
Measure
Now
Six months ago
Twelve months ago
Trade credit score (0 to 100, higher is better)
54
61
66
Average days beyond terms, all reporting suppliers
14
9
5
Industry average days beyond terms
8
8
7
Trade lines reported (last 90 days)
Supplier type
Terms
High credit
Owing
Past due 1-30
Past due 31-60
Reported
Contract electronics
Net 30
$353,000
$268,000
$93,000
$0
05/2026
Motors and drives
Net 45
$410,000
$388,000
$121,000
$26,000
05/2026
Battery packs
Net 30
$260,000
$241,000
$74,000
$0
05/2026
Machined parts
Net 30
$96,000
$61,000
$18,000
$0
04/2026
Lidar and vision
Prepaid
$0
$0
$0
$0
05/2026
Freight
Net 15
$42,000
$19,000
$6,000
$0
05/2026
Contract labor
Net 30
$88,000
$80,000
$0
$0
04/2026
The lidar and vision supplier moved the subject from net 30 to prepaid in February 2026. No reason was given.
Public filings
Type
Filed
Party
Detail
UCC-1
04/02/2024
Redwood Peninsula Bank
All assets, including inventory, receivables and
deposit accounts
UCC-1
08/19/2025
Sierra Equipment Leasing
Leased test equipment only
Suits, liens, judgments
None
Bankruptcy
None
Compiled from supplier submissions and public records. Not a guarantee of creditworthiness.
```
