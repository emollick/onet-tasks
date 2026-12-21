# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Claims\_Docket\_2026-04.xlsx

[Open the file](output/Claims_Docket_2026-04.xlsx) · Excel workbook, 27 KB

**Sheet: Docket**

| Menoher Dairies, Inc.   Supplier Claims Docket, April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to J logged by Accounts Payable (T. Coleman). Columns K to T completed by the Purchasing Manager under PUR-410. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Claim no. | Date received | Letter due (day 45) | Supplier | Vendor no. | PO no. | Agreement | Buyer | What is claimed | Amount claimed | Event date | Days, event to receipt | In time? (Y/N) | Code (A/P/D/R/H) | Amount allowed | Amount disallowed |
| SC-2604-01 | 2026-04-01 | 2026-05-16 | Kiski Carton &amp; Converting, Inc. | V-20418 | 118317 |   | D. Pierce | Overrun quantity short-paid | 5621.76 | 2026-03-26 | 6 | Y | P | 4608 | 1013.76 |
| SC-2604-02 | 2026-04-01 | 2026-05-16 | Kiski Carton &amp; Converting, Inc. | V-20418 | 118317 |   | D. Pierce | Plate change charge | 1150 | 2026-02-24 | 36 | Y | A | 1150 | 0 |
| SC-2604-03 | 2026-04-09 | 2026-05-24 | Monongahela Polymer Supply, LLC | V-20107 | 118207 | SA-2024-017 | D. Pierce | Resin price adjustment | 17185 | 2026-03-02 | 38 | Y | P | 5391 | 11794 |
| SC-2604-04 | 2026-04-10 | 2026-05-25 | Juniata Stabilizer &amp; Blend Co. | V-20766 | 118298 |   | Z. Valdez | Prompt-pay discount charged back | 825.2 | 2026-03-23 | 18 | Y | D | 0 | 825.2 |
| SC-2604-05 | 2026-04-14 | 2026-05-29 | Cambria Refrigeration &amp; Mechanical, Inc. | V-31120 | 118391 | MSA-2025-006 | G. Fuller | T&amp;M balance, emergency repair | 3758.2 | 2026-04-09 | 5 | Y | P | 1925.32 | 1832.88 |
| SC-2604-06 | 2026-04-16 | 2026-05-31 | Pequea Cocoa &amp; Ingredients, Inc. | V-20533 | 118241 |   | Z. Valdez | Unit price difference | 1976 | 2026-01-14 | 92 | N | D | 0 | 1976 |
| SC-2604-07 | 2026-04-20 | 2026-06-04 | Stonycreek Stainless Fabricators, LLC | V-31207 | 118352 |   | G. Fuller | Added work | 3875 | 2026-03-20 | 31 | Y | H | 0 | 0 |
| SC-2604-08 | 2026-04-22 | 2026-06-06 | Presque Isle Sleeve &amp; Label Co. | V-20894 | 118377 |   | D. Pierce | Cancellation charges | 12330.8 | 2026-03-17 | 36 | Y | P | 7101.7 | 5229.08 |
| SC-2604-09 | 2026-04-23 | 2026-06-07 | Blair Closure Corporation | V-20461 | 118329 |   | D. Pierce | Debit memo disputed | 2620.8 | 2026-04-02 | 21 | Y | P | 436.8 | 2184 |
| SC-2604-10 | 2026-04-24 | 2026-06-08 | Westmoreland Process Equipment Co. | V-31054 | 118365 |   | G. Fuller | Freight line held by AP | 1118 | 2026-04-20 | 4 | Y | A | 1118 | 0 |
| SC-2604-11 | 2026-04-27 | 2026-06-11 | Laurel Ridge Reefer Lines, Inc. | V-40012 | 118015 | TA-2025-003 | Z. Valdez | Detention, 9 stops | 1800 | 2026-03-04 | 54 | Y | P | 972 | 828 |
| SC-2604-12 | 2026-04-28 | 2026-06-12 | Blue Knob Pallet Services, LLC | V-40039 | 118022 |   | D. Pierce | Unreturned pallets, Q1 | 2862 | 2026-03-31 | 28 | Y | R | 0 | 0 |
|   |   |   |   |   |   |   |   | Total | 55122.7 |   |   |   |   | 22702.8 | 25682.9 |
| Reviewed by (Purchasing Manager): |   |   |   |   |   |   |   | Date: |   |   |   |   |   |   |   |
| Approved by (Director of Supply Chain), where required: |   |   |   |   |   |   |   | Date: |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Workings**

| Workings to the Supplier Claims Docket, April 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue = figure typed from the source record named in column J. Black = live formula. Yellow = result carried to the Docket tab. |   |   |   |   |   |   |   |   |   |
| Sources: "Extract" = PO\_Receiving\_AP\_Extract\_2026-05-11.xlsx (tab and row). "Packet" = Claim\_Packets\_2026-04.pdf. "PO file" = PO\_File\_Correspondence.pdf. "Terms" = Form PUR-T7 Standard Terms. SA, MSA and TA = the three signed agreements. |   |   |   |   |   |   |   |   |   |
| A. Dates and limits used throughout |   |   |   |   |   |   |   |   |   |
| Item | Value |   |   |   |   |   |   |   | Source or rule |
| Letter date | 2026-05-15 |   |   |   |   |   |   |   | Director's instruction, 5/12/2026 |
| Claim period, calendar days | 60 |   |   |   |   |   |   |   | Terms 14(a). No agreement sets a different period |
| Last day to pay allowed amounts | 2026-06-14 |   |   |   |   |   |   |   | Terms 14(d): within 30 calendar days after the letter |
| Last day to ask for reconsideration | 2026-06-04 |   |   |   |   |   |   |   | Terms 14(d): 20 calendar days after the letter |
| Last day to complete a returned claim | 2026-06-04 |   |   |   |   |   |   |   | Terms 14(c): 20 calendar days from the letter |
| Last day for Kiski to remove excess cartons | 2026-05-30 |   |   |   |   |   |   |   | Terms 5: 15 calendar days after written notice. The letter is the notice |
| Holiday excluded from business days | 2026-05-25 |   |   |   |   |   |   |   | Memorial Day 2026 |
| PUR-22 due (claim 07) | 2026-06-01 |   |   |   |   |   |   |   | PUR-410 6.2: 10 business days after the request. Assumes the request goes out on the letter date |
| B. Timeliness: event to receipt |   |   |   |   |   |   |   |   |   |
| Event rule, Terms 14(a): delivery or completion; for a short payment or deduction, the date of that payment; for cancellation, the date of notice. Where either of two dates could be argued, both are tested. The choice of date changes no result. For claim 11 the other date is the one late stop, … |   |   |   |   |   |   |   |   |   |
| Claim and event used | Received | Event date | Days | Last day to claim | In time? | Other date tested | Days, other date | In time, other date? | Source or rule |
| 01 short payment of KC-70512 | 2026-04-01 | 2026-03-26 | 6 | 2026-05-25 | Y | 2026-02-24 | 36 | Y | Extract, Invoices\_Payments row 9 (paid 3/26). Other: Receipts row 9 (delivery) |
| 02 delivery of the order | 2026-04-01 | 2026-02-24 | 36 | 2026-04-25 | Y |   |   |   | Extract, Receipts row 9. Invoice KC-70518 has no payment date (Invoices\_Payments row 10) |
| 03 earliest delivery claimed | 2026-04-09 | 2026-03-02 | 38 | 2026-05-01 | Y | 2026-03-27 | 13 | Y | Extract, Receipts row 11 (MP-88213). Other: row 20, latest delivery (MP-88431) |
| 04 payment with discount taken | 2026-04-10 | 2026-03-23 | 18 | 2026-05-22 | Y |   |   |   | Extract, Invoices\_Payments rows 13 and 14 |
| 05 short payment of 26-0309 | 2026-04-14 | 2026-04-09 | 5 | 2026-06-08 | Y | 2026-03-10 | 35 | Y | Extract, Invoices\_Payments row 17. Other: Receipts row 15 (work complete) |
| 06 delivery | 2026-04-16 | 2026-01-14 | 92 | 2026-03-15 | N | 2026-02-09 | 66 | N | Extract, Receipts row 5. Other: Invoices\_Payments row 5 (payment, at full PO price) |
| 07 completion of the extra work | 2026-04-20 | 2026-03-20 | 31 | 2026-05-19 | Y |   |   |   | Packet 07 p.2, work ticket 4471 |
| 08 cancellation notice | 2026-04-22 | 2026-03-17 | 36 | 2026-05-16 | Y |   |   |   | PO file 118377, notice sent 3/17/2026 11:04 AM; Extract, Change\_Orders row 5 |
| 09 payment with deduction taken | 2026-04-23 | 2026-04-02 | 21 | 2026-06-01 | Y |   |   |   | Extract, Invoices\_Payments row 15 |
| 10 payment with freight line held | 2026-04-24 | 2026-04-20 | 4 | 2026-06-19 | Y | 2026-04-01 | 23 | Y | Extract, Invoices\_Payments row 21. Other: Receipts row 21 (delivery) |
| 11 earliest stop that is in time | 2026-04-27 | 2026-03-04 | 54 | 2026-05-03 | Y | 2026-02-23 | 63 | N | Extract, Gate\_Log row 20 (LR-40793). Other: row 5 (LR-40718), the one stop out of time. All 9 stops are tested in section 11 |
| 12 quarter-end count date | 2026-04-28 | 2026-03-31 | 28 | 2026-05-30 | Y |   |   |   | PO 118022 special terms (Extract, PO\_Header row 5): charged once a quarter, at quarter-end |
| 01. SC-2604-01 Kiski, carton overrun (PO 118317) |   |   |   |   |   |   |   |   |   |
| Step | Figure |   |   |   |   |   |   |   | Source or rule |
| Ordered, M | 1200 |   |   |   |   |   |   |   | Extract, PO\_Lines row 12 |
| Over-run limit | 0.1 |   |   |   |   |   |   |   | Terms 5: within 10% over or under, custom-printed packaging. PO 118317 special terms apply it |
| Most that must be accepted and paid for, M | 1320 |   |   |   |   |   |   |   | Ordered x 110%. Agrees to 1,320.0 M put to stock, Receipts row 9 |
| Shipped, M | 1346.4 |   |   |   |   |   |   |   | Packet 01 p.2, KC-70512 and packing list 22914. Agrees to Receipts rows 9 and 10 (1,320.0 + 26.4) |
| Already paid for, M | 1200 |   |   |   |   |   |   |   | Extract, Invoices\_Payments row 9 (\$46,080.00 / \$38.40) |
| Price per M | 38.4 |   |   |   |   |   |   |   | Extract, PO\_Lines row 12 |
| Allowed | 4608 |   |   |   |   |   |   |   | (1,320.0 - 1,200.0) x \$38.40 |
| Excess over the limit, M | 26.4 |   |   |   |   |   |   |   | 11 cases x 2,400. Receipts row 10: held in bay 14, unopened. Buyer has not elected to keep them |
| Disallowed | 1013.76 |   |   |   |   |   |   |   | 26.4 x \$38.40 |
| 02. SC-2604-02 Kiski, plate change (PO 118317) |   |   |   |   |   |   |   |   |   |
| Step | Figure |   |   |   |   |   |   |   | Source or rule |
| Plates | 2 |   |   |   |   |   |   |   | Packet 01 p.2, invoice KC-70518 |
| Price per plate | 575 |   |   |   |   |   |   |   | Packet 01 p.2, invoice KC-70518 |
| Allowed | 1150 |   |   |   |   |   |   |   | Equals the \$1,150.00 quote D. Pierce approved by email 2/2/2026 (PO file 118317), before proof 2 was approved 2/4/2026 |
| PO value | 46080 |   |   |   |   |   |   |   | Extract, PO\_Header row 9 |
| Buyer's authority for added cost | 2500 |   |   |   |   |   |   |   | PUR-410 4.2: lesser of \$2,500 or 10% of PO value |
| Within buyer's authority? | Yes |   |   |   |   |   |   |   | Email only and no change order on file (Extract, Change\_Orders), so a confirming change order comes before payment |
| 03. SC-2604-03 Monongahela, March resin price (PO 118207, SA-2024-017) |   |   |   |   |   |   |   |   |   |
| Price build | January | February | March |   |   |   |   |   | Source or rule |
| Base price per lb | 0.615 | 0.615 | 0.615 |   |   |   |   |   | SA 3.1 |
| Base index | 0.54 | 0.54 | 0.54 |   |   |   |   |   | SA 3.1 |
| Index for the preceding month | 0.5415 | 0.546 | 0.585 |   |   |   |   |   | SA 3.3. Extract, Resin\_Index rows 7, 8, 9 (December, January, February) |
| Formula price | 0.6165 | 0.621 | 0.66 |   |   |   |   |   | SA 3.3 |
| Most the month's price can be |   | 0.6465 | 0.651 |   |   |   |   |   | SA 3.4: no more than \$0.0300 above the month before |
| Contract price | 0.6165 | 0.621 | 0.651 |   |   |   |   |   | January and February agree to PO\_Lines rows 7 and 8. The limit sets the March price |
| Price claimed |   |   | 0.6975 |   |   |   |   |   | Packet 03 p.1. Uses the March index, \$0.6225, which sets April's price under SA 3.3, and ignores the SA 3.4 limit |
| Bill of lading | Ship date | Billing weight, lb | Price billed | Contract price for ship month | Difference | Allowed | Claimed | Disallowed | Source or rule |
| MP-88213 | 2026-02-27 | 44940 | 0.621 | 0.621 | 0 | 0 | 3437.91 | 3437.91 | Extract, Receipts row 11 (weight, ship date). Claimed: Packet 03 p.1. Shipped in February: February price applies, SA 3.5 |
| MP-88267 | 2026-03-05 | 44820 | 0.621 | 0.651 | 0.03 | 1344.6 | 3428.73 | 2084.13 | Extract, Receipts row 13 (weight, ship date). Claimed: Packet 03 p.1 |
| MP-88304 | 2026-03-11 | 45160 | 0.621 | 0.651 | 0.03 | 1354.8 | 3454.74 | 2099.94 | Extract, Receipts row 16 (weight, ship date). Claimed: Packet 03 p.1 |

… (137 more rows in the original file)

## Supplier\_Letters\_2026-05-15.docx

[Open the file](output/Supplier_Letters_2026-05-15.docx) · Word document, 76 KB

May 15, 2026

Kiski Carton & Converting, Inc.

Attention: Credit and Collections

410 Canal Street

Vandergrift, PA 15690

**Re: PO 118317, invoices KC-70512 and KC-70518. Claims SC-2604-01 and SC-2604-02**

We have reviewed your letter of March 30, 2026, received April 1. We allow \$5,758.00 of the \$6,771.76 claimed. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which are part of the order.

| **Claim no.** | **PO no.** | **What is claimed** | **Claimed**    | **Allowed**    | **Disallowed** |
|---------------|------------|---------------------|----------------|----------------|----------------|
| SC-2604-01    | 118317     | Carton overrun      | \$5,621.76     | \$4,608.00     | \$1,013.76     |
| SC-2604-02    | 118317     | Plate change        | \$1,150.00     | \$1,150.00     | \$0.00         |
| **Total**     |            |                     | **\$6,771.76** | **\$5,758.00** | **\$1,013.76** |

##### SC-2604-01, carton overrun: allowed in part

The order is for custom-printed packaging. Under Standard Terms section 5, Menoher pays for actual quantity within 10% over or under the quantity ordered. Beyond that, Menoher need not pay unless its purchasing representative elects in writing to keep the excess. No such election has been made.

|                                      | **M cartons** | **Price per M** | **Amount**  |
|--------------------------------------|---------------|-----------------|-------------|
| Ordered, and paid for March 26, 2026 | 1,200.0       | \$38.40         | \$46,080.00 |
| Limit: 1,200.0 x 110%                | 1,320.0       |                 |             |
| Shipped, B/L 22914                   | 1,346.4       | \$38.40         | \$51,701.76 |
| Allowed: 1,320.0 - 1,200.0           | 120.0         | \$38.40         | \$4,608.00  |
| Disallowed: 1,346.4 - 1,320.0        | 26.4          | \$38.40         | \$1,013.76  |

Your letter relies on a trade tolerance of plus or minus 15% and on your acknowledgment. Standard Terms section 1 rejects terms in a supplier's acknowledgment that differ from the order. The 10% limit in section 5 applies.

**Notice to remove excess cartons.** Menoher does not elect to keep the 26,400 excess cartons (11 cases). They are wrapped, unopened and held for you at our Johnstown dock. Under section 5, please remove them at your expense no later than **May 30, 2026**, which is 15 calendar days after this notice. After that date Menoher may dispose of them. Please contact me to arrange the pickup.

##### SC-2604-02, plate change: allowed

Our purchasing representative approved your quote in writing on February 2, 2026, before the plates were made. That meets Standard Terms section 4. Two plates x \$575.00 = \$1,150.00. We will send you a change order that confirms this.

##### Payment

We will pay **\$5,758.00** no later than **June 14, 2026**, which is 30 calendar days after the date of this letter (Standard Terms section 14(d)). This is \$4,608.00 for the cartons and \$1,150.00 for the plates.

##### Reconsideration

You may ask us in writing to reconsider, with any added support, no later than **June 4, 2026**, which is 20 calendar days after the date of this letter (Standard Terms section 14(d)). Otherwise this decision is final. Send the request to me at the address above or at hsorensen@menoherdairies.com.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Monongahela Polymer Supply, LLC

Attention: Contract Pricing Desk

2200 Neville Island Parkway

Pittsburgh, PA 15225

**Re: Agreement SA-2024-017, PO 118207, March resin price adjustment. Claim SC-2604-03**

We have reviewed your letter of April 7, 2026, received April 9. We allow \$5,391.00 of the \$17,184.96 claimed. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which apply where the agreement is silent (agreement, Article 6).

| **Claim no.** | **PO no.** | **What is claimed**    | **Claimed** | **Allowed** | **Disallowed** |
|---------------|------------|------------------------|-------------|-------------|----------------|
| SC-2604-03    | 118207     | Resin price adjustment | \$17,184.96 | \$5,391.00  | \$11,793.96    |

##### The March price is \$0.6510 per lb

Your calculation uses the March index. Article 3.3 uses the index for the month before the shipping month, so March shipments are priced on the February index. Article 3.4 then limits the change from the month before to \$0.0300 per lb.

| **Step**                     | **Article** | **Calculation**                                 | **Price per lb** |
|------------------------------|-------------|-------------------------------------------------|------------------|
| February price, as billed    | 3.3         | \$0.6150 + (\$0.5460 January index - \$0.5400)  | \$0.6210         |
| March price before the limit | 3.3         | \$0.6150 + (\$0.5850 February index - \$0.5400) | \$0.6600         |
| Highest March price allowed  | 3.4         | \$0.6210 + \$0.0300                             | \$0.6510         |
| **March price**              | **3.4**     | **Lower of \$0.6600 and \$0.6510**              | **\$0.6510**     |

The adjustment is \$0.6510 - \$0.6210 = \$0.0300 per lb. Under Article 3.4, movement beyond the limit is not billed or carried forward.

##### Load MP-88213 takes the February price

Under Article 3.5, the ship date on the bill of lading decides the month. MP-88213 shipped on February 27, 2026. It was correctly billed at \$0.6210 and no adjustment is due.

| **B/L**   | **Ship date** | **Billing wt, lb** | **Billed** | **Contract price** | **Difference** | **Allowed**    | **Claimed**     |
|-----------|---------------|--------------------|------------|--------------------|----------------|----------------|-----------------|
| MP-88213  | 02/27/2026    | 44,940             | \$0.6210   | \$0.6210           | \$0.0000       | \$0.00         | \$3,437.91      |
| MP-88267  | 03/05/2026    | 44,820             | \$0.6210   | \$0.6510           | \$0.0300       | \$1,344.60     | \$3,428.73      |
| MP-88304  | 03/11/2026    | 45,160             | \$0.6210   | \$0.6510           | \$0.0300       | \$1,354.80     | \$3,454.74      |
| MP-88359  | 03/18/2026    | 44,640             | \$0.6210   | \$0.6510           | \$0.0300       | \$1,339.20     | \$3,414.96      |
| MP-88431  | 03/26/2026    | 45,080             | \$0.6210   | \$0.6510           | \$0.0300       | \$1,352.40     | \$3,448.62      |
| **Total** |               | **224,640**        |            |                    |                | **\$5,391.00** | **\$17,184.96** |

We disallow \$11,793.96: \$3,437.91 on MP-88213, and \$8,356.05 on the four March loads (179,700 lb x the \$0.0465 between your \$0.6975 and the contract price of \$0.6510).

##### Payment

We will pay **\$5,391.00** no later than **June 14, 2026**, which is 30 calendar days after the date of this letter (Standard Terms section 14(d)).

##### Reconsideration

You may ask us in writing to reconsider, with any added support, no later than **June 4, 2026**, which is 20 calendar days after the date of this letter (Standard Terms section 14(d)). Otherwise this decision is final. Send the request to me at the address above or at hsorensen@menoherdairies.com.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Juniata Stabilizer & Blend Co.

Attention: Accounts Receivable

77 Penn Street Extension

Huntingdon, PA 16652

**Re: PO 118298, discount on invoices 60418 and 60427. Claim SC-2604-04**

We have reviewed your letter of April 8, 2026, received April 10. We cannot allow the claim. Both discounts were earned. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which are part of the order.

| **Claim no.** | **PO no.** | **What is claimed**   | **Claimed** | **Allowed** | **Disallowed** |
|---------------|------------|-----------------------|-------------|-------------|----------------|
| SC-2604-04    | 118298     | Discount charged back | \$825.20    | \$0.00      | \$825.20       |

##### Why the claim is denied

PO 118298 carries terms of 2% 15, net 45. Your letter counts the 15 days from the invoice date. Under Standard Terms section 8, the date printed on the invoice does not start any period. The period runs from the later of our receipt of a correct invoice and receipt of the goods at our dock. The discount is earned if payment is issued on or before the last day of the period.

|                                             | **Invoice 60418**    | **Invoice 60427**    |
|---------------------------------------------|----------------------|----------------------|
| Invoice amount                              | \$21,480.00          | \$19,780.00          |
| Invoice received                            | 03/09/2026           | 03/06/2026           |
| Goods received                              | 03/05/2026 (JS-4410) | 03/12/2026 (JS-4431) |
| Period starts (the later date)              | 03/09/2026           | 03/12/2026           |
| Last day for the discount (start + 15 days) | 03/24/2026           | 03/27/2026           |
| Payment issued                              | 03/23/2026           | 03/23/2026           |
| Days used                                   | 14                   | 11                   |
| 2% discount earned                          | \$429.60             | \$395.60             |

The two discounts total \$825.20, and nothing further is owed on these invoices. Please reverse the \$825.20 you charged to our account and send us a statement that shows the reversal.

##### Reconsideration

You may ask us in writing to reconsider, with any added support, no later than **June 4, 2026**, which is 20 calendar days after the date of this letter (Standard Terms section 14(d)). Otherwise this decision is final. Send the request to me at the address above or at hsorensen@menoherdairies.com.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Cambria Refrigeration & Mechanical, Inc.

Attention: Service Billing

318 Mill Race Road

Ebensburg, PA 15931

**Re: Agreement MSA-2025-006, PO 118391, invoice 26-0309. Claim SC-2604-05**

We have reviewed your letter of April 10, 2026, received April 14. We allow \$1,925.32 of the \$3,758.20 claimed. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which apply where the agreement is silent (agreement, Article 5).

| **Claim no.** | **PO no.** | **What is claimed**       | **Claimed** | **Allowed** | **Disallowed** |
|---------------|------------|---------------------------|-------------|-------------|----------------|
| SC-2604-05    | 118391     | T&M balance, compressor 3 | \$3,758.20  | \$1,925.32  | \$1,832.88     |

##### How we figured the amount

Article 3.1 and Standard Terms section 11 limit charges to those listed on Schedule A. We applied Schedule A to your signed time sheets and your suppliers' invoices.

| **Charge**                      | **Quantity** | **Billed**     | **Schedule A** | **Allowed**    | **Disallowed** |
|---------------------------------|--------------|----------------|----------------|----------------|----------------|
| Sat 3/7 journeyman              | 8 h          | \$1,792.00     | \$168.00       | \$1,344.00     | \$448.00       |
| Sat 3/7 helper                  | 8 h          | \$1,248.00     | \$117.00       | \$936.00       | \$312.00       |
| Sun 3/8 journeyman              | 6 h          | \$1,344.00     | \$224.00       | \$1,344.00     | \$0.00         |
| Sun 3/8 helper                  | 6 h          | \$936.00       | \$156.00       | \$936.00       | \$0.00         |
| Mon 3/9 journeyman, straight    | 8 h          | \$896.00       | \$112.00       | \$896.00       | \$0.00         |
| Mon 3/9 journeyman, overtime    | 2 h          | \$336.00       | \$168.00       | \$336.00       | \$0.00         |
| Mon 3/9 helper, straight        | 8 h          | \$624.00       | \$78.00        | \$624.00       | \$0.00         |
| Tue 3/10 journeyman, straight   | 6 h          | \$672.00       | \$112.00       | \$672.00       | \$0.00         |
| Travel time                     | 6 h          | \$672.00       | None           | \$0.00         | \$672.00       |
| Trip charge                     | 4 days       | \$340.00       | \$85.00        | \$340.00       | \$0.00         |
| Parts, cost \$2,386.00          |              | \$2,863.20     | Cost + 12%     | \$2,672.32     | \$190.88       |
| Gantry and hoist, cost \$325.00 |              | \$390.00       | Cost           | \$325.00       | \$65.00        |
| Environmental and shop fee      |              | \$145.00       | None           | \$0.00         | \$145.00       |
| Job total                       |              | \$12,258.20    |                | \$10,425.32    | \$1,832.88     |
| Less payment of April 9, 2026   |              | (\$8,500.00)   |                | (\$8,500.00)   |                |
| **Balance**                     |              | **\$3,758.20** |                | **\$1,925.32** | **\$1,832.88** |

##### Why \$1,832.88 is disallowed

> **Saturday labor, \$760.00.** You billed March 7 at the 2x rate. Under A.1, all Saturday hours are overtime at 1.5x. The 2x rate is for Sunday and the six listed holidays.
>
> **Travel time, \$672.00.** Under A.2, the \$85.00 trip charge covers travel time both ways.
>
> **Parts markup, \$190.88.** A.3 allows cost plus 12%, not 20%: \$2,386.00 x 1.12 = \$2,672.32.
>
> **Rental markup, \$65.00.** A.4 allows rented equipment at invoice cost with no markup.
>
> **Environmental and shop supplies fee, \$145.00.** It is not on Schedule A. Article 3.1 says items not listed are included in the labor rates.

The job total of \$10,425.32 is within the not-to-exceed amount of \$11,000.00 set by change order 1 of March 9, 2026. That amount is a ceiling. It does not change the Schedule A rates.

##### Payment

We will pay **\$1,925.32** no later than **June 14, 2026**, which is 30 calendar days after the date of this letter (Standard Terms section 14(d)).

##### Reconsideration

You may ask us in writing to reconsider, with any added support, no later than **June 4, 2026**, which is 20 calendar days after the date of this letter (Standard Terms section 14(d)). Otherwise this decision is final. Send the request to me at the address above or at hsorensen@menoherdairies.com.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Pequea Cocoa & Ingredients, Inc.

Attention: Customer Billing

1440 Strasburg Pike

Lancaster, PA 17602

**Re: PO 118241, invoice PC-31877, cocoa price. Claim SC-2604-06**

We have reviewed your letter of April 13, 2026, received April 16. We cannot allow the claim. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which are part of the order.

| **Claim no.** | **PO no.** | **What is claimed**   | **Claimed** | **Allowed** | **Disallowed** |
|---------------|------------|-----------------------|-------------|-------------|----------------|
| SC-2604-06    | 118241     | Unit price difference | \$1,976.00  | \$0.00      | \$1,976.00     |

##### The claim is out of time

Standard Terms section 14(a) requires a request for further payment to reach us in writing within 60 calendar days after the event, which here is delivery. Later claims are waived.

| **Event**             | **Date**   | **60th day** | **Claim received** | **Days** |
|-----------------------|------------|--------------|--------------------|----------|
| Delivery of the cocoa | 01/14/2026 | 03/15/2026   | 04/16/2026         | 92       |

The result would be the same if the period ran from our payment of February 9, 2026. That is 66 days.

##### The order price is firm

The claim would also fail on its merits. PO 118241 is a firm-price order at \$4.35 per lb, and you acknowledged it on December 17, 2025 without exception. Under Standard Terms section 2, the order price is firm and a supplier must raise any price disagreement before shipping. Your 2026 price list is not part of the order (section 1).

You billed 10,400 lb x \$4.35 = \$45,240.00, and we paid that amount in full. The \$1,976.00 claimed is 10,400 lb x the \$0.19 between the order price and your list price of \$4.54. Nothing further is owed.

##### Reconsideration

You may ask us in writing to reconsider, with any added support, no later than **June 4, 2026**, which is 20 calendar days after the date of this letter (Standard Terms section 14(d)). Otherwise this decision is final. Send the request to me at the address above or at hsorensen@menoherdairies.com.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Stonycreek Stainless Fabricators, LLC

Attention: Office

95 Foundry Lane

Hollsopple, PA 15935

**Re: PO 118352, return line spool, work ticket 4471. Claim SC-2604-07**

We have reviewed your letter of April 16, 2026, received April 20. We are holding the claim for review. This letter neither allows nor denies it. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which are part of the order.

| **Claim no.** | **PO no.** | **What is claimed** | **Claimed** | **Allowed** | **Disallowed** | **Under review** |
|---------------|------------|---------------------|-------------|-------------|----------------|------------------|
| SC-2604-07    | 118352     | Added work          | \$3,875.00  | \$0.00      | \$0.00         | \$3,875.00       |

##### Why the claim is on hold

PO 118352 is a lump-sum order for \$14,600.00 for CIP skid piping per drawing MD-CIP-07 rev B, and it has been paid in full. The 22 ft return spool is not in that scope, as your letter says.

The work was not authorized as Standard Terms section 4 requires. Only the purchasing representative named on the order may change it, and only in writing before the work is done. Plant and maintenance personnel have no authority to change the order. The request attached to your claim did not come from the purchasing representative, and no change order was issued.

Your request is now under review at Menoher. We will write to you when a decision is made. **This letter is not a promise to pay.**

##### What would help the review

Your claim shows one lump sum. Standard Terms section 14(b) asks for a claim to show how the amount was figured. Please send a breakdown of the \$3,875.00:

- labor hours by trade and the rate for each

- material quantities and cost, with your suppliers' invoices for the tube, tees and check valve

- any charge for welding, borescope or passivation that is not in the labor hours

Send it to me at the address above or at hsorensen@menoherdairies.com. Sending it does not commit Menoher to pay.

For any future change to a Menoher order, please wait for a change order or an email from the purchasing representative named on the order before you start.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Presque Isle Sleeve & Label Co.

Attention: Order Management

5610 West Lake Avenue

Erie, PA 16506

**Re: PO 118377, Summer Orange Creme sleeves, cancellation. Claim SC-2604-08**

We have reviewed your letter of April 20, 2026, received April 22. We allow \$7,101.70 of the \$12,330.78 claimed. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which are part of the order.

| **Claim no.** | **PO no.** | **What is claimed**  | **Claimed** | **Allowed** | **Disallowed** |
|---------------|------------|----------------------|-------------|-------------|----------------|
| SC-2604-08    | 118377     | Cancellation charges | \$12,330.78 | \$7,101.70  | \$5,229.08     |

##### How we figured the amount

Menoher cancelled PO 118377 by written notice on March 17, 2026. For goods made specially for Menoher, Standard Terms section 9 allows your actual documented cost of (a) non-cancellable materials, (b) production labor and machine time before notice, and (c) outside tooling and plates, less any amount received from sale, return or scrap of materials.

| **Charge**                                         | **Section 9** | **Claimed**     | **Allowed**    | **Disallowed** |
|----------------------------------------------------|---------------|-----------------|----------------|----------------|
| PETG film, 2,695 lb x \$1.60 (Lake Shore LS-9940)  | \(a\)         | \$4,312.00      | \$4,312.00     | \$0.00         |
| Press setup, 4.5 h x \$145.00                      | \(b\)         | \$652.50        | \$652.50       | \$0.00         |
| Press run, 3.0 h x \$145.00                        | \(b\)         | \$435.00        | \$435.00       | \$0.00         |
| Ink and coating used before notice                 | \(a\)         | \$199.00        | \$199.00       | \$0.00         |
| Plates, 5 x \$430.00 (Erie Bay 30261)              | \(c\)         | \$2,150.00      | \$2,150.00     | \$0.00         |
| Administrative fee                                 | Not payable   | \$1,162.28      | \$0.00         | \$1,162.28     |
| Lost margin                                        | Not payable   | \$3,420.00      | \$0.00         | \$3,420.00     |
| Less film scrap, 2,695 lb x \$0.24 (Bayfront 8827) | Credit due    | \$0.00          | (\$646.80)     | \$646.80       |
| **Total**                                          |               | **\$12,330.78** | **\$7,101.70** | **\$5,229.08** |

##### Why \$5,229.08 is disallowed

> **Administrative fee, \$1,162.28.** Section 9 says nothing is payable for administrative fees.
>
> **Lost margin, \$3,420.00.** Section 9 says nothing is payable for profit on work not performed.
>
> **Scrap proceeds, \$646.80.** Your recycler paid you this for the film. Section 9 deducts it, and your claim did not.

The order quoted the plates at no charge on completion of the order. Because Menoher cancelled before completion, we allow their cost. The total is below the order price of \$18,720.00, which is the most section 9 allows.

##### Payment

We will pay **\$7,101.70** no later than **June 14, 2026**, which is 30 calendar days after the date of this letter (Standard Terms section 14(d)). On payment, the five plates become Menoher's property under section 9. Please keep them labeled for Menoher until our purchasing representative sends delivery instructions.

##### Reconsideration

You may ask us in writing to reconsider, with any added support, no later than **June 4, 2026**, which is 20 calendar days after the date of this letter (Standard Terms section 14(d)). Otherwise this decision is final. Send the request to me at the address above or at hsorensen@menoherdairies.com.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Blair Closure Corporation

Attention: Quality and Customer Accounts

3001 Beale Avenue Extension

Altoona, PA 16601

**Re: PO 118329, debit memo DM-1162, lot B6-0227. Claim SC-2604-09**

We have reviewed your letter of April 21, 2026, received April 23. We allow \$436.80 of the \$2,620.80 claimed. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which are part of the order.

| **Claim no.** | **PO no.** | **What is claimed** | **Claimed** | **Allowed** | **Disallowed** |
|---------------|------------|---------------------|-------------|-------------|----------------|
| SC-2604-09    | 118329     | Debit memo DM-1162  | \$2,620.80  | \$436.80    | \$2,184.00     |

##### How we figured the amount

Menoher placed 72 cases on hold and then sorted all of them. Under Standard Terms section 7, Menoher may deduct the price of rejected goods, and pays the order price for goods on hold that are later released for use.

|                                                | **Cases** | **Price per case** | **Amount**     |
|------------------------------------------------|-----------|--------------------|----------------|
| Passed the sort and released to stock: allowed | 12        | \$36.40            | \$436.80       |
| Rejected and returned to you: disallowed       | 60        | \$36.40            | \$2,184.00     |
| **Deducted by DM-1162**                        | **72**    | **\$36.40**        | **\$2,620.80** |

##### The points in your letter

**Number of cases.** You are right that your driver picked up 60 cases on March 26, not 72. The other 12 are the cases we now allow. We will correct DM-1162 to 60 cases and \$2,184.00.

**Timing of the notice.** Section 7 allows 10 business days after receipt, or after discovery where inspection on receipt would not show the defect. The caps arrived March 6. Our written notice of rejection went to you on March 12, the fourth business day after receipt.

**Cause.** Your retained samples are not the cases we rejected. Each of the 72 cases was sorted: 12 passed the band pull test and 60 failed. Capper torque was checked on three heads and was in range. If you have test results on the 60 returned cases, you may send them with a request to reconsider.

##### Payment

We will pay **\$436.80** no later than **June 14, 2026**, which is 30 calendar days after the date of this letter (Standard Terms section 14(d)).

##### Reconsideration

You may ask us in writing to reconsider, with any added support, no later than **June 4, 2026**, which is 20 calendar days after the date of this letter (Standard Terms section 14(d)). Otherwise this decision is final. Send the request to me at the address above or at hsorensen@menoherdairies.com.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Westmoreland Process Equipment Co.

Attention: Accounts Receivable

822 Tollgate Hill Road

Greensburg, PA 15601

**Re: PO 118365, invoice 48820, freight. Claim SC-2604-10**

We have reviewed your letter of April 22, 2026, received April 24. We allow the claim in full. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which are part of the order.

| **Claim no.** | **PO no.** | **What is claimed**    | **Claimed** | **Allowed** | **Disallowed** |
|---------------|------------|------------------------|-------------|-------------|----------------|
| SC-2604-10    | 118365     | Freight, invoice 48820 | \$1,118.00  | \$1,118.00  | \$0.00         |

##### Why the claim is allowed

PO 118365 is prepay and add. Standard Terms section 3 pays the carrier's actual charge with no markup, supported by the freight bill. You attached Chestnut Ridge freight bill 703-118845, and your invoice matches it.

| **Freight bill line**      | **Amount**     |
|----------------------------|----------------|
| Freight, 1 crate, 1,240 lb | \$742.00       |
| Fuel                       | \$148.00       |
| Liftgate delivery          | \$128.00       |
| Appointment delivery       | \$100.00       |
| **Total**                  | **\$1,118.00** |

The order estimated freight at \$950.00. Under section 3, freight more than 10% above the estimate, here above \$1,045.00, is payable only if our purchasing representative accepted it in writing before shipment. That acceptance was given on March 24, 2026, up to \$1,150.00. The crate shipped on March 27. We will send you a change order that confirms the freight amount.

##### Payment

We will pay **\$1,118.00** no later than **June 14, 2026**, which is 30 calendar days after the date of this letter (Standard Terms section 14(d)).

##### Reconsideration

You may ask us in writing to reconsider, with any added support, no later than **June 4, 2026**, which is 20 calendar days after the date of this letter (Standard Terms section 14(d)). Otherwise this decision is final. Send the request to me at the address above or at hsorensen@menoherdairies.com.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Laurel Ridge Reefer Lines, Inc.

Attention: Billing Office

160 Glades Pike

Somerset, PA 15501

**Re: Agreement TA-2025-003, PO 118015, detention at Johnstown. Claim SC-2604-11**

We have reviewed your letter of April 24, 2026, received April 27. We allow \$972.00 of the \$1,800.00 claimed. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which apply where the agreement is silent (agreement, Article 5).

| **Claim no.** | **PO no.** | **What is claimed** | **Claimed** | **Allowed** | **Disallowed** |
|---------------|------------|---------------------|-------------|-------------|----------------|
| SC-2604-11    | 118015     | Detention, 9 stops  | \$1,800.00  | \$972.00    | \$828.00       |

##### How we figured the amount

Your appointment, check-in and release times match our gate log. The difference is in how the time is counted. Under Article 3:

- Two hours are free, starting at the later of the appointment and the check-in (3.1).

- Detention runs from the end of free time until the truck is released (3.2).

- The rate is \$72.00 per hour in full quarter hours, or \$18.00 per quarter. Part of a quarter is not billed. The most for one stop is \$360.00 (3.3).

- Nothing is due where the driver checks in more than 30 minutes after the appointment (3.4).

| **Load**  | **2026** | **Appt** | **Check-in** | **Released** | **Free time ends** | **Time over** | **Full quarters** | **Allowed**  | **Claimed**    |
|-----------|----------|----------|--------------|--------------|--------------------|---------------|-------------------|--------------|----------------|
| LR-40718  | 02/23    | 06:00    | 05:50        | 10:40        |                    |               | Out of time       | \$0.00       | \$216.00       |
| LR-40793  | 03/04    | 06:00    | 05:20        | 09:50        | 08:00              | 1:50          | 7                 | \$126.00     | \$216.00       |
| LR-40811  | 03/06    | 07:00    | 07:10        | 11:35        | 09:10              | 2:25          | 9                 | \$162.00     | \$216.00       |
| LR-40846  | 03/11    | 06:00    | 06:50        | 11:05        | None               |               | Late check-in     | \$0.00       | \$216.00       |
| LR-40869  | 03/13    | 08:00    | 07:45        | 10:20        | 10:00              | 0:20          | 1                 | \$18.00      | \$72.00        |
| LR-40902  | 03/18    | 06:00    | 05:55        | 13:25        | 08:00              | 5:25          | 21                | \$360.00     | \$432.00       |
| LR-40921  | 03/20    | 07:00    | 06:30        | 08:55        | 09:00              | 0:00          | 0                 | \$0.00       | \$72.00        |
| LR-40958  | 03/25    | 06:00    | 06:15        | 10:05        | 08:15              | 1:50          | 7                 | \$126.00     | \$144.00       |
| LR-40994  | 03/30    | 08:00    | 08:00        | 12:40        | 10:00              | 2:40          | 10                | \$180.00     | \$216.00       |
| **Total** |          |          |              |              |                    |               |                   | **\$972.00** | **\$1,800.00** |

##### Stops reduced to zero or limited

> **LR-40718, February 23.** Standard Terms section 14(a) requires a claim to reach us within 60 calendar days after the stop. The last day was April 24. Your claim arrived April 27, day 63, and is waived for this stop.
>
> **LR-40846, March 11.** The driver checked in at 06:50 for a 06:00 appointment, 50 minutes late (3.4).
>
> **LR-40921, March 20.** The truck was released at 08:55, before free time ended at 09:00 (3.1).
>
> **LR-40902, March 18.** 21 quarters x \$18.00 = \$378.00, limited to \$360.00 (3.3).

These four stops account for \$576.00 of the \$828.00 disallowed. The other \$252.00 is the difference between the whole hours you billed and the full quarter hours due on the remaining five stops.

##### Payment

We will pay **\$972.00** no later than **June 14, 2026**, which is 30 calendar days after the date of this letter (Standard Terms section 14(d)).

##### Reconsideration

You may ask us in writing to reconsider, with any added support, no later than **June 4, 2026**, which is 20 calendar days after the date of this letter (Standard Terms section 14(d)). Otherwise this decision is final. Send the request to me at the address above or at hsorensen@menoherdairies.com.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.

May 15, 2026

Blue Knob Pallet Services, LLC

Attention: Accounts

2750 Old Route 220

Duncansville, PA 16635

**Re: PO 118022, pallets not returned, first quarter 2026. Claim SC-2604-12**

We have reviewed your letter of April 24, 2026, received April 28. The claim arrived in time, but the records that support it are missing. We are returning it to you to complete. This is not a denial. "Standard Terms" below means Menoher's Purchase Order Standard Terms and Conditions, Form PUR-T7, which are part of the order.

| **Claim no.** | **PO no.** | **What is claimed**      | **Claimed** | **Allowed** | **Disallowed** | **Returned for records** |
|---------------|------------|--------------------------|-------------|-------------|----------------|--------------------------|
| SC-2604-12    | 118022     | Pallets not returned, Q1 | \$2,862.00  | \$0.00      | \$0.00         | \$2,862.00               |

##### Why the claim is returned

PO 118022 charges pallets not returned at \$13.50 each, once a quarter, on a quarter-end count sheet signed by both parties. It also requires you to attach that count sheet and your delivery and pickup tickets. Standard Terms section 14(b) requires a claim to attach the records that prove it. Your letter gives a count of 212 pallets and the price (212 x \$13.50 = \$2,862.00), but no records came with it.

##### What to send

Please send these no later than **June 4, 2026**, which is 20 calendar days from the date of this letter (Standard Terms section 14(c)):

1.  the count sheet for the quarter that ended March 31, 2026, signed by both Blue Knob and Menoher

2.  your delivery tickets for January, February and March 2026

3.  your pickup tickets for the same three months

We have no signed count sheet for the first quarter. We can meet with you at our Johnstown dock any weekday morning to compare your tickets with ours, agree the count and sign the sheet. Please contact me soon to set a date, so that the signed sheet reaches us by June 4. Send the records to me at the address above or at hsorensen@menoherdairies.com.

If the records arrive by June 4, the claim keeps its original place under section 14(a), and we will review it and write to you again. If they do not, it loses that place and we will close it.

Sincerely,

**Hiroshi Sorensen**

Purchasing Manager

Menoher Dairies, Inc.
