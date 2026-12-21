# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CR-04\_job\_accounts\_and\_trade\_notes.docx

[Open the file](inputs/CR-04_job_accounts_and_trade_notes.docx) · Word document, 38 KB

**CR-04 Job Accounts and Trade Notes**

Owner: Corporate Credit Manager. Revised June 2, 2025. Applies to all credit desks.

**1. Terms**

| **Code** | **Meaning**                                           |
|----------|-------------------------------------------------------|
| 10P      | Due the 10th of the month following the invoice month |
| 25P      | Due the 25th of the month following the invoice month |
| N30      | Due 30 days from invoice date                         |

**1.1** Invoices are raised every Friday for the week's tickets. One ticket, one invoice. Ticket amounts include sales tax.

**1.2** Each job is its own account (customer prefix and job suffix). Suffix 00 holds money received and not yet placed on a job.

**2. Receipts and credits**

**2.1** A receipt goes where the customer says it goes. A stub, addendum or written instruction counts.

**2.2** A receipt with no instruction is put on the oldest open invoice across the customer's jobs, unless the Credit Manager directs otherwise before it is posted. Any such direction is recorded with the reason.

**2.3** A returned item reopens the invoices or the instalment it paid, as of their original due dates.

**2.4** Credit memos, and returns that the yard has inspected and approved, come off the invoice they refer to from the date of approval.

**3. Past due and account status**

**3.1** Past due means unpaid after its due date. Days past due run from the due date to the report date. Buckets are 1-30, 31-60, 61-90 and over 90.

**3.2** An invoice disputed in writing is coded DSP. It stays in the balance and is reported on its own, but does not count toward past due or status.

**3.3** Service charges (SC) are reported on their own and do not count toward past due or status.

| **Status** | **Oldest undisputed invoice**                                             |
|------------|---------------------------------------------------------------------------|
| Current    | Nothing past due                                                          |
| Reminder   | 1 to 30 days past due                                                     |
| Demand     | 31 to 60 days past due                                                    |
| Hold       | 61 or more days past due. No further shipments on open terms              |
| Legal      | Lien of record, bond claim made, or in suit. Takes the place of the above |
| Bankruptcy | Customer has filed. Takes the place of all of the above                   |

**4. Trade notes**

**4.1** A trade note (Form CR-12) is tracked by instalment, not by date of last payment. Payments go to the oldest unpaid instalment first. Days past due run from the due date of the oldest instalment not paid in full.

| **Status** | **Test**                                                        |
|------------|-----------------------------------------------------------------|
| Current    | No instalment unpaid beyond the 10-day grace period             |
| Late       | Oldest unpaid instalment 11 to 29 days past due                 |
| Delinquent | Oldest unpaid instalment 30 to 59 days past due                 |
| Default    | 60 days or more, or any other event of default under Form CR-12 |
| Bankruptcy | Maker has filed                                                 |

**4.2** Written modifications govern from their effective date.

**5. Protecting the claim**

**5.1** The desk clerk keeps the dates by which lien, bond and collateral rights must be acted on, and brings each one to the Credit Manager while there is still time to act.

**5.2** We do not record liens for less than \$10,000 of principal.

**5.3** Liens and lawsuits go through outside counsel. UCC statements and notice letters are prepared by the desk and go out from this office.

**5.4** The Credit Manager signs all notice letters. Service charges are never included in a claimed amount.

**6. Ticket types**

| **Type**        | **Meaning**                                                                                      |
|-----------------|--------------------------------------------------------------------------------------------------|
| DEL / WCL / BOF | Delivery / will call at yard / backorder fill. All invoiced                                      |
| NCR             | No-charge replacement. Not invoiced                                                              |
| RTN             | Pickup of returned material. Credit memo number is added to the ticket when the credit is issued |

## CR-12\_trade\_note\_form.pdf

[Open the file](inputs/CR-12_trade_note_form.pdf) · PDF, 4 KB

```
PROMISSORY NOTE (TRADE ACCOUNT)
Form CR-12, rev. 1/2020. Fall Line Builders Supply, Inc., 4800 Bluff Road, Columbia, SC 29209
Note No. ______________    Date ______________    Principal $______________
FOR VALUE RECEIVED, the undersigned ("Maker") promises to pay to the order of Fall Line Builders
Supply, Inc. ("Holder") the principal sum stated above with interest at the rate of ______ percent per annum,
in consecutive monthly instalments of $__________ beginning ______________, and a final instalment of
all unpaid principal and interest on ______________ ("Maturity").
1. Application. Payments are applied to instalments in the order they fell due. Late charges are billed
separately and are not deducted from instalments.
2. Late charge. An instalment not received within ten (10) days of its due date bears a late charge of five
percent of the instalment.
3. Returned items. A payment returned by any bank for any reason is treated as never made.
4. Security. If Schedule A is completed, this Note is secured by the collateral there described and Maker
authorizes Holder to file financing statements, amendments and continuations.
5. Events of default. Each of the following is an event of default: (a) any instalment remains unpaid sixty
(60) days after it is due; (b) any invoice on any open account of Maker with Holder, not disputed in writing,
remains unpaid more than sixty (60) days after its due date; (c) Maker becomes the subject of a case under
Title 11 of the United States Code, makes an assignment for creditors, or ceases business; (d) Maker
disposes of collateral outside the ordinary course of business without consent.
6. Remedies. On an event of default under 5(a), (b) or (d), Holder may, after ten (10) days' written notice
and failure to cure, declare the entire unpaid balance due. Failure to exercise this right on one occasion does
not waive it on another.
7. Prepayment. Maker may prepay at any time. Unless Maker directs otherwise in writing, a prepayment is
applied to the next instalments falling due.
8. Costs. Maker will pay reasonable costs of collection, including attorney's fees, to the extent the law
allows.
9. Modification. This Note may be changed only in writing signed by both parties.
10. Governing law. South Carolina.
MAKER: ________________________________     By: ________________________________
Title: ________________________________     Witness: ________________________________
SCHEDULE A. COLLATERAL (list make, model and serial, or state "None")
______________________________________________________________________________
______________________________________________________________________________
```

## ar\_open\_items\_2026-02-13.csv

[Open the file](inputs/ar_open_items_2026-02-13.csv) · CSV table, 57 KB

| CUST\_NO | CUSTOMER | JOB\_NO | ITEM\_TYPE | ITEM\_NO | ITEM\_DATE | TERMS | ORIG\_AMT | OPEN\_AMT | REF | HOLD\_CD | AGE\_DAYS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100429 | Abbott Creek Builders, LLC | 0429-01 | INV | 444515 | 02/06/2026 | 10P | 5091.36 | 5091.36 | SUM-27593 |   | 7 |
| 100429 | Abbott Creek Builders, LLC | 0429-04 | INV | 444141 | 01/16/2026 | 10P | 4875.64 | 4875.64 | LEX-35809 |   | 28 |
| 100522 | Ballentine Framing Co., Inc. | 0522-02 | INV | 444314 | 01/23/2026 | 25P | 4903.39 | 4903.39 | NBY-35765 |   | 21 |
| 100522 | Ballentine Framing Co., Inc. | 0522-02 | INV | 444315 | 01/23/2026 | 25P | 1867.45 | 1867.45 | NBY-35771 |   | 21 |
| 100522 | Ballentine Framing Co., Inc. | 0522-02 | INV | 444405 | 01/30/2026 | 25P | 9859.54 | 9859.54 | NBY-35779 |   | 14 |
| 100522 | Ballentine Framing Co., Inc. | 0522-02 | INV | 444410 | 01/30/2026 | 25P | 4102.60 | 4102.60 | NBY-35785 |   | 14 |
| 100522 | Ballentine Framing Co., Inc. | 0522-02 | INV | 444513 | 02/06/2026 | 25P | 5077.87 | 5077.87 | NBY-35793 |   | 7 |
| 100522 | Ballentine Framing Co., Inc. | 0522-03 | INV | 444179 | 01/16/2026 | 25P | 2259.71 | 2259.71 | NBY-35752 |   | 28 |
| 100522 | Ballentine Framing Co., Inc. | 0522-03 | INV | 444413 | 01/30/2026 | 25P | 3235.78 | 3235.78 | NBY-35792 |   | 14 |
| 100522 | Ballentine Framing Co., Inc. | 0522-03 | INV | 444553 | 02/13/2026 | 25P | 2807.42 | 2807.42 | NBY-35802 |   | 0 |
| 100522 | Ballentine Framing Co., Inc. | 0522-05 | INV | 443850 | 01/02/2026 | 25P | 2497.51 | 2497.51 | LEX-35674 |   | 42 |
| 100522 | Ballentine Framing Co., Inc. | 0522-05 | INV | 444142 | 01/16/2026 | 25P | 4475.19 | 4475.19 | LEX-35795 |   | 28 |
| 100522 | Ballentine Framing Co., Inc. | 0522-05 | INV | 444378 | 01/30/2026 | 25P | 492.99 | 492.99 | LEX-35971 |   | 14 |
| 100522 | Ballentine Framing Co., Inc. | 0522-05 | INV | 444490 | 02/06/2026 | 25P | 4491.12 | 4491.12 | LEX-36009 |   | 7 |
| 100522 | Ballentine Framing Co., Inc. | 0522-05 | INV | 444495 | 02/06/2026 | 25P | 3770.61 | 3770.61 | LEX-36029 |   | 7 |
| 100522 | Ballentine Framing Co., Inc. | 0522-05 | INV | 444541 | 02/13/2026 | 25P | 1732.23 | 1732.23 | LEX-36053 |   | 0 |
| 100703 | Bookman Brothers Construction, Inc. | 0703-01 | INV | 443905 | 01/09/2026 | 10P | 6852.30 | 6852.30 | CAM-42004 |   | 35 |
| 100703 | Bookman Brothers Construction, Inc. | 0703-04 | INV | 444143 | 01/16/2026 | 10P | 5524.21 | 5524.21 | LEX-35817 |   | 28 |
| 100703 | Bookman Brothers Construction, Inc. | 0703-06 | INV | 443984 | 01/09/2026 | 10P | 1830.01 | 1830.01 | LEX-35692 |   | 35 |
| 100703 | Bookman Brothers Construction, Inc. | 0703-06 | INV | 444379 | 01/30/2026 | 10P | 7923.73 | 7923.73 | LEX-35942 |   | 14 |
| 100703 | Bookman Brothers Construction, Inc. | 0703-06 | INV | 444497 | 02/06/2026 | 10P | 9264.16 | 9264.16 | LEX-36021 |   | 7 |
| 100839 | Carolina Bay Contractors, LLC | 0839-01 | INV | 444068 | 01/16/2026 | 25P | 1212.02 | 1212.02 | CAM-42077 |   | 28 |
| 100839 | Carolina Bay Contractors, LLC | 0839-01 | INV | 444426 | 02/06/2026 | 25P | 3010.39 | 3010.39 | CAM-42170 |   | 7 |
| 100839 | Carolina Bay Contractors, LLC | 0839-01 | INV | 444427 | 02/06/2026 | 25P | 3254.35 | 3254.35 | CAM-42182 |   | 7 |
| 100839 | Carolina Bay Contractors, LLC | 0839-03 | INV | 443812 | 01/02/2026 | 25P | 7185.29 | 7185.29 | COL-29970 |   | 42 |
| 100839 | Carolina Bay Contractors, LLC | 0839-03 | INV | 443817 | 01/02/2026 | 25P | 9760.58 | 9760.58 | COL-29984 |   | 42 |
| 100839 | Carolina Bay Contractors, LLC | 0839-03 | INV | 443820 | 01/02/2026 | 25P | 1615.34 | 1615.34 | COL-30017 |   | 42 |
| 100839 | Carolina Bay Contractors, LLC | 0839-03 | INV | 443941 | 01/09/2026 | 25P | 1023.73 | 1023.73 | COL-30110 |   | 35 |
| 100839 | Carolina Bay Contractors, LLC | 0839-03 | INV | 444087 | 01/16/2026 | 25P | 5452.31 | 5452.31 | COL-30210 |   | 28 |
| 100839 | Carolina Bay Contractors, LLC | 0839-03 | INV | 444232 | 01/23/2026 | 25P | 2888.32 | 2888.32 | COL-30251 |   | 21 |
| 100839 | Carolina Bay Contractors, LLC | 0839-03 | INV | 444451 | 02/06/2026 | 25P | 3172.21 | 3172.21 | COL-30506 |   | 7 |
| 100946 | Cedar Creek Homebuilders, Inc. | 0946-02 | INV | 444090 | 01/16/2026 | 10P | 11296.97 | 11296.97 | COL-30218 |   | 28 |
| 100946 | Cedar Creek Homebuilders, Inc. | 0946-04 | INV | 444092 | 01/16/2026 | 10P | 4981.63 | 4981.63 | COL-30225 |   | 28 |
| 100946 | Cedar Creek Homebuilders, Inc. | 0946-04 | INV | 444344 | 01/30/2026 | 10P | 3501.41 | 3501.41 | COL-30431 |   | 14 |
| 100946 | Cedar Creek Homebuilders, Inc. | 0946-04 | INV | 444349 | 01/30/2026 | 10P | 7248.75 | 7248.75 | COL-30442 |   | 14 |
| 100946 | Cedar Creek Homebuilders, Inc. | 0946-04 | INV | 444453 | 02/06/2026 | 10P | 5243.00 | 5243.00 | COL-30490 |   | 7 |
| 100946 | Cedar Creek Homebuilders, Inc. | 0946-04 | INV | 444529 | 02/13/2026 | 10P | 6544.33 | 6544.33 | COL-30547 |   | 0 |
| 101125 | Congaree Bend Construction, LLC | 1125-01 | INV | 444382 | 01/30/2026 | 10P | 1667.87 | 1667.87 | LEX-35949 |   | 14 |
| 101125 | Congaree Bend Construction, LLC | 1125-01 | INV | 444500 | 02/06/2026 | 10P | 2531.59 | 2531.59 | LEX-35995 |   | 7 |
| 101125 | Congaree Bend Construction, LLC | 1125-04 | INV | 443893 | 01/02/2026 | 10P | 7324.70 | 7324.70 | ORB-27006 |   | 42 |
| 101125 | Congaree Bend Construction, LLC | 1125-04 | INV | 444191 | 01/16/2026 | 10P | 2513.79 | 2513.79 | ORB-27058 |   | 28 |
| 101125 | Congaree Bend Construction, LLC | 1125-04 | INV | 444197 | 01/16/2026 | 10P | 2053.96 | 2053.96 | ORB-27074 |   | 28 |
| 101125 | Congaree Bend Construction, LLC | 1125-04 | INV | 444554 | 02/13/2026 | 10P | 10636.21 | 10636.21 | ORB-27115 |   | 0 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 443889 | 01/02/2026 | 25P | 4597.79 | 4597.79 | NBY-35693 |   | 42 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 443890 | 01/02/2026 | 25P | 1938.82 | 1938.82 | NBY-35700 |   | 42 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 443891 | 01/02/2026 | 25P | 3841.58 | 3841.58 | NBY-35705 |   | 42 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 444030 | 01/09/2026 | 25P | 7550.13 | 7550.13 | NBY-35712 |   | 35 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 444033 | 01/09/2026 | 25P | 6635.67 | 6635.67 | NBY-35718 |   | 35 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 444036 | 01/09/2026 | 25P | 2703.26 | 2703.26 | NBY-35723 |   | 35 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 444041 | 01/09/2026 | 25P | 6576.80 | 6576.80 | NBY-35732 |   | 35 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 444184 | 01/16/2026 | 25P | 1940.09 | 1940.09 | NBY-35734 |   | 28 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 444186 | 01/16/2026 | 25P | 4335.12 | 4335.12 | NBY-35738 |   | 28 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 444187 | 01/16/2026 | 25P | 2662.46 | 2662.46 | NBY-35740 |   | 28 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | INV | 444190 | 01/16/2026 | 25P | 1250.48 | 1250.48 | NBY-35744 |   | 28 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-02 | CM | CM8825 | 01/16/2026 |   | -1879.93 | -1879.93 | INV 444041 |   | 28 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-03 | INV | 444069 | 01/16/2026 | 25P | 10691.02 | 10691.02 | CAM-42080 |   | 28 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-03 | INV | 444428 | 02/06/2026 | 25P | 4060.32 | 4060.32 | CAM-42171 |   | 7 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-03 | INV | 444522 | 02/13/2026 | 25P | 5112.62 | 5112.62 | CAM-42190 |   | 0 |
| 101266 | Dutch Fork Design-Build, LLC | 1266-03 | INV | 444523 | 02/13/2026 | 25P | 4424.56 | 4424.56 | CAM-42194 |   | 0 |

… (507 more rows in the original file)

## cash\_receipts\_2026-01-02\_to\_02-13.csv

[Open the file](inputs/cash_receipts_2026-01-02_to_02-13.csv) · CSV table, 24 KB

| RCPT\_NO | RCPT\_DATE | CUST\_NO | CUSTOMER | CHECK\_NO | METHOD | AMOUNT | TYPE | APPLIED\_TO | STATUS | REMIT\_NOTE |
|---|---|---|---|---|---|---|---|---|---|---|
| R60418 | 01/02/2026 | 100429 | Abbott Creek Builders, LLC | 21318 | CHECK | 1607.16 | AR | 443628 | APPLIED |   |
| R60419 | 01/02/2026 | 100703 | Bookman Brothers Construction, Inc. | 2450 | CHECK | 2912.19 | AR | 443352 | APPLIED |   |
| R60420 | 01/02/2026 | 101387 | Fork &amp; Plane Millworks, Inc. | 15927 | CHECK | 2299.10 | AR | 443204 | APPLIED |   |
| R60421 | 01/02/2026 | 101643 | Gadsden Station Builders, Inc. | 14974 | CHECK | 5894.35 | AR | 443756 | APPLIED |   |
| R60422 | 01/02/2026 | 102643 | Rocky Ford General Contractors, Inc. | 31416 | CHECK | 965.89 | NOTE | TN-23-015 | APPLIED |   |
| R60423 | 01/02/2026 | 102821 | Seven Pines Exteriors, LLC | 20456 | CHECK | 8197.37 | AR | 443438 443576 | APPLIED |   |
| R60424 | 01/02/2026 | 103679 | Sandy Run Contracting, LLC | 30186 | CHECK | 1687.37 | AR | 442532 | APPLIED |   |
| R60425 | 01/02/2026 | 103818 | Tavern Creek Builders, LLC | 4440 | CHECK | 6338.37 | AR | 442597 442785 | APPLIED |   |
| R60426 | 01/02/2026 | 103881 | Wagener Road Construction, Inc. | 31215 | CHECK | 1507.67 | AR | 442222 | APPLIED |   |
| R60427 | 01/05/2026 | 100429 | Abbott Creek Builders, LLC | 21414 | CHECK | 2470.18 | NOTE | TN-20-011 | APPLIED |   |
| R60428 | 01/05/2026 | 100946 | Cedar Creek Homebuilders, Inc. | 13523 | CHECK | 1078.39 | AR | 443590 | APPLIED |   |
| R60429 | 01/05/2026 | 101125 | Congaree Bend Construction, LLC | 6681 | CHECK | 10313.56 | AR | 443630 443754 | APPLIED |   |
| R60430 | 01/05/2026 | 101266 | Dutch Fork Design-Build, LLC | 24277 | CHECK | 2641.57 | NOTE | TN-24-004 | APPLIED |   |
| R60431 | 01/05/2026 | 101516 | Forest Acres Renovators, LLC | 24861 | CHECK | 9981.31 | AR | 443364 443289 443704 | APPLIED |   |
| R60432 | 01/05/2026 | 101643 | Gadsden Station Builders, Inc. | 15000 | CHECK | 8645.70 | AR | 443635 443688 | APPLIED |   |
| R60433 | 01/05/2026 | 101838 | Jasper Row Homes, LLC | 6697 | CHECK | 1547.91 | NOTE | TN-25-001 | APPLIED |   |
| R60434 | 01/05/2026 | 101971 | Kinsler Commercial Builders, Inc. | 8905 | CHECK | 6876.20 | AR | 443690 | APPLIED |   |
| R60435 | 01/05/2026 | 103336 | Fairwold Construction, Inc. | ACH | ACH | 1126.27 | AR | 443176 | APPLIED |   |
| R60436 | 01/06/2026 | 100703 | Bookman Brothers Construction, Inc. | ACH | ACH | 954.98 | AR | 443442 | APPLIED |   |
| R60437 | 01/06/2026 | 101125 | Congaree Bend Construction, LLC | 6711 | CHECK | 7191.81 | AR | 443554 443631 | APPLIED |   |
| R60438 | 01/06/2026 | 101387 | Fork &amp; Plane Millworks, Inc. | 15930 | CHECK | 1095.93 | AR | 443363 | APPLIED |   |
| R60439 | 01/06/2026 | 102399 | Palmetto Span Builders, Inc. | 17696 | CHECK | 3076.52 | AR | 443437 | APPLIED |   |
| R60440 | 01/06/2026 | 103152 | Denny Terrace Contractors, LLC | 23661 | CHECK | 3625.50 | AR | 442658 | APPLIED |   |
| R60441 | 01/06/2026 | 103881 | Wagener Road Construction, Inc. | 31236 | CHECK | 845.00 | AR | 442175 | APPLIED |   |
| R60442 | 01/06/2026 | 103881 | Wagener Road Construction, Inc. | 31274 | CHECK | 1065.29 | NOTE | TN-25-006 | APPLIED |   |
| R60443 | 01/06/2026 | 104752 | Twelve Mile Contracting, LLC | 23281 | CHECK | 1679.74 | NOTE | TN-24-002 | APPLIED |   |
| R60444 | 01/06/2026 | 105190 | HRC Builders | 13336 | CHECK | 1981.17 | NOTE | TN-23-009 | APPLIED |   |
| R60445 | 01/06/2026 | 105266 | Gills Creek Commercial, Inc. | 19271 | CHECK | 9868.00 | AR | 443622 | APPLIED |   |
| R60446 | 01/07/2026 | 100703 | Bookman Brothers Construction, Inc. | ACH | ACH | 3742.50 | AR | 443280 443564 | APPLIED |   |
| R60447 | 01/07/2026 | 100703 | Bookman Brothers Construction, Inc. | 2657 | CHECK | 1170.79 | NOTE | TN-23-001 | APPLIED |   |
| R60448 | 01/07/2026 | 100946 | Cedar Creek Homebuilders, Inc. | ACH | ACH | 2511.90 | AR | 443722 | APPLIED |   |
| R60449 | 01/07/2026 | 101125 | Congaree Bend Construction, LLC | ACH | ACH | 7300.74 | AR | 443509 | APPLIED |   |
| R60450 | 01/07/2026 | 101516 | Forest Acres Renovators, LLC | 24883 | CHECK | 1083.79 | AR | 443288 | APPLIED |   |
| R60451 | 01/07/2026 | 101516 | Forest Acres Renovators, LLC | 24934 | CHECK | 1816.08 | NOTE | TN-24-011 | APPLIED |   |
| R60452 | 01/07/2026 | 101786 | Hollow Creek Construction, LLC | ACH | ACH | 5304.20 | AR | 443320 | APPLIED |   |
| R60453 | 01/07/2026 | 101786 | Hollow Creek Construction, LLC | 6345 | CHECK | 1800.09 | NOTE | TN-22-002 | APPLIED |   |
| R60454 | 01/07/2026 | 101838 | Jasper Row Homes, LLC | 6639 | CHECK | 3013.62 | AR | 443463 | APPLIED |   |
| R60455 | 01/07/2026 | 101971 | Kinsler Commercial Builders, Inc. | ACH | ACH | 6128.82 | AR | 443423 | APPLIED |   |
| R60456 | 01/07/2026 | 102265 | Quinby Commercial Contractors, LLC | 21204 | CHECK | 3495.96 | AR | 443609 | APPLIED |   |
| R60457 | 01/07/2026 | 102821 | Seven Pines Exteriors, LLC | 20477 | CHECK | 5277.03 | AR | 443299 443790 | APPLIED |   |
| R60458 | 01/07/2026 | 102892 | Spring Valley Interiors, Inc. | 3181 | CHECK | 4388.20 | AR | 443302 443334 | APPLIED |   |
| R60459 | 01/07/2026 | 102968 | Batesburg Building Group, LLC | 26484 | CHECK | 3917.78 | AR | 442162 442479 | APPLIED |   |
| R60460 | 01/07/2026 | 105266 | Gills Creek Commercial, Inc. | ACH | ACH | 18098.92 | AR | 443500 443623 | APPLIED |   |
| R60461 | 01/08/2026 | 100703 | Bookman Brothers Construction, Inc. | ACH | ACH | 3813.72 | AR | 443351 | APPLIED |   |
| R60462 | 01/08/2026 | 101387 | Fork &amp; Plane Millworks, Inc. | 16039 | CHECK | 2814.78 | NOTE | TN-21-006 | APPLIED |   |
| R60463 | 01/08/2026 | 102295 | Mill Village Restoration, LLC | 4902 | CHECK | 3246.48 | NOTE | TN-23-004 | APPLIED |   |
| R60464 | 01/08/2026 | 102399 | Palmetto Span Builders, Inc. | 17852 | CHECK | 1712.89 | NOTE | TN-23-012 | APPLIED |   |
| R60465 | 01/08/2026 | 102821 | Seven Pines Exteriors, LLC | 20491 | CHECK | 1483.56 | AR | 443297 | APPLIED |   |
| R60466 | 01/08/2026 | 102892 | Spring Valley Interiors, Inc. | 3200 | CHECK | 1526.46 | AR | 443415 | APPLIED |   |
| R60467 | 01/08/2026 | 103884 | Stonebriar Custom Builders, Inc. | 9880 | CHECK | 4168.59 | AR | 443397 | APPLIED |   |
| R60468 | 01/09/2026 | 100703 | Bookman Brothers Construction, Inc. | 2535 | CHECK | 7118.28 | AR | 443277 | APPLIED |   |
| R60469 | 01/09/2026 | 100946 | Cedar Creek Homebuilders, Inc. | 13580 | CHECK | 6712.61 | AR | 443460 | APPLIED |   |
| R60470 | 01/09/2026 | 101125 | Congaree Bend Construction, LLC | 6746 | CHECK | 1722.50 | AR | 443353 443557 | APPLIED |   |
| R60471 | 01/09/2026 | 101786 | Hollow Creek Construction, LLC | ACH | ACH | 4210.74 | AR | 443366 | APPLIED |   |
| R60472 | 01/09/2026 | 101838 | Jasper Row Homes, LLC | 6660 | CHECK | 4935.86 | AR | 443321 443781 | APPLIED |   |
| R60473 | 01/09/2026 | 101971 | Kinsler Commercial Builders, Inc. | 8950 | CHECK | 13694.82 | AR | 443431 443787 | APPLIED |   |
| R60474 | 01/09/2026 | 101973 | Sandhills Interior Systems, Inc. | ACH | ACH | 8908.08 | AR | 443466 443467 | APPLIED |   |
| R60475 | 01/09/2026 | 102265 | Quinby Commercial Contractors, LLC | 21210 | CHECK | 7775.40 | AR | 443330 | APPLIED |   |
| R60476 | 01/09/2026 | 102544 | Pinewood Lake Construction, LLC | 29681 | CHECK | 9855.81 | AR | 443371 443476 443525 443477 | APPLIED |   |

… (183 more rows in the original file)

## collector\_log\_to\_2026-02-13.csv

[Open the file](inputs/collector_log_to_2026-02-13.csv) · CSV table, 23 KB

| DATE | REP | CUST\_NO | CUSTOMER | JOB\_NO | METHOD | NOTE |
|---|---|---|---|---|---|---|
| 09/04/2025 | WHunter | 103336 | Fairwold Construction, Inc. |   | CALL | Fairwold says no more note payments until spring. |
| 11/03/2025 | WCarroll | 104417 | Broad Rapids Construction Co. | 4417-03 | FILE | Lien recorded 10/30, green card from owner back today. We are secured on this one. Diary April 2026 (6 mos) to see about suit. |
| 11/04/2025 | WHunter | 105266 | Gills Creek Commercial, Inc. | 5266-04 | MAIL | Written dispute in from Gills Creek on inv 442305 (hardware wrong finish, 10/15 load). Coded DSP. Vendor says replacement finish April. |
| 12/01/2025 | WHunter | 103568 | Kingville Roofing &amp; Siding, Inc. | 3568-01 | EMAIL | No answer, mailbox full. |
| 12/01/2025 | WHunter | 103818 | Tavern Creek Builders, LLC | 3818-01 | EMAIL | Wants a statement by job. Sent. |
| 12/02/2025 | LAbebe | 101643 | Gadsden Station Builders, Inc. | 1643-03 | CALL | Prompt pay. No action. |
| 12/02/2025 | WHunter | 102544 | Pinewood Lake Construction, LLC | 2544-02 | EMAIL | Prompt pay. No action. |
| 12/02/2025 | LAbebe | 102968 | Batesburg Building Group, LLC | 2968-04 | CALL | Says partial coming. No amount. |
| 12/02/2025 | LAbebe | 103336 | Fairwold Construction, Inc. | 3336-02 | EMAIL | Promised oldest invoice by end of week. |
| 12/02/2025 | WHunter | 103568 | Kingville Roofing &amp; Siding, Inc. | 3568-02 | CALL | Resent invoices, they had an old email address. |
| 12/02/2025 | LAbebe | 103679 | Sandy Run Contracting, LLC | 3679-01 | EMAIL | Says partial coming. No amount. |
| 12/03/2025 | LAbebe | 103336 | Fairwold Construction, Inc. | 3336-01 | EMAIL | Owner says waiting on draw. No date given. |
| 12/03/2025 | LAbebe | 103679 | Sandy Run Contracting, LLC | 3679-01 | CALL | LM for AP. |
| 12/05/2025 | WHunter | 100946 | Cedar Creek Homebuilders, Inc. | 0946-04 | EMAIL | Asked to split billing by job. Done. |
| 12/05/2025 | WHunter | 102148 | Lower Richland Contracting, Inc. | 2148-06 | CALL | Asked about service charge, explained. |
| 12/05/2025 | LAbebe | 102544 | Pinewood Lake Construction, LLC | 2544-02 | CALL | Copy of proof of delivery sent. |
| 12/05/2025 | LAbebe | 102968 | Batesburg Building Group, LLC | 2968-04 | CALL | Bookkeeper out until Monday. Call back. |
| 12/05/2025 | LAbebe | 103306 | Wateree Ridge Builders, Inc. | 3306-06 | CALL | Elgin strip back going after permit hold. Trim load delivered yesterday, that finishes our material list. |
| 12/05/2025 | LAbebe | 103818 | Tavern Creek Builders, LLC | 3818-06 | CALL | Bookkeeper out until Monday. Call back. |
| 12/08/2025 | WHunter | 103152 | Denny Terrace Contractors, LLC | 3152-04 | CALL | AP says checks cut Friday. |
| 12/08/2025 | LAbebe | 103679 | Sandy Run Contracting, LLC | 3679-04 | CALL | Says partial coming. No amount. |
| 12/08/2025 | WHunter | 103881 | Wagener Road Construction, Inc. | 3881-01 | CALL | Owner says waiting on draw. No date given. |
| 12/08/2025 | WHunter | 103881 | Wagener Road Construction, Inc. | 3881-02 | CALL | Resent invoices, they had an old email address. |
| 12/09/2025 | WHunter | 103336 | Fairwold Construction, Inc. | 3336-01 | CALL | Says partial coming. No amount. |
| 12/09/2025 | LAbebe | 103336 | Fairwold Construction, Inc. | 3336-02 | CALL | Bookkeeper out until Monday. Call back. |
| 12/09/2025 | WHunter | 103679 | Sandy Run Contracting, LLC | 3679-06 | EMAIL | Bookkeeper out until Monday. Call back. |
| 12/10/2025 | WHunter | 103679 | Sandy Run Contracting, LLC | 3679-02 | EMAIL | Says partial coming. No amount. |
| 12/10/2025 | LAbebe | 103679 | Sandy Run Contracting, LLC | 3679-02 | CALL | Wants a statement by job. Sent. |
| 12/11/2025 | LAbebe | 103568 | Kingville Roofing &amp; Siding, Inc. | 3568-01 | CALL | Emailed statement and open invoices. |
| 12/12/2025 | WHunter | 100946 | Cedar Creek Homebuilders, Inc. | 0946-02 | EMAIL | Prompt pay. No action. |
| 12/12/2025 | LAbebe | 102399 | Palmetto Span Builders, Inc. | 2399-03 | CALL | Prompt pay. No action. |
| 12/12/2025 | LAbebe | 102643 | Rocky Ford General Contractors, Inc. | 2643-03 | EMAIL | PO number added per request. |
| 12/12/2025 | WHunter | 103568 | Kingville Roofing &amp; Siding, Inc. | 3568-02 | CALL | No answer, mailbox full. |
| 12/12/2025 | LAbebe | 103881 | Wagener Road Construction, Inc. | 3881-02 | EMAIL | Resent invoices, they had an old email address. |
| 12/15/2025 | LAbebe | 102968 | Batesburg Building Group, LLC | 2968-02 | EMAIL | Says partial coming. No amount. |
| 12/15/2025 | WCarroll | 103645 | Black Elm General Contractors, Inc. | 3645-05 | FILE | Judith filed complaint and lis pendens 12/12. Hearing not set. |
| 12/16/2025 | WHunter | 103499 | Horrell Hill Homes, LLC | 3499-04 | EMAIL | Owner says waiting on draw. No date given. |
| 12/16/2025 | LAbebe | 103568 | Kingville Roofing &amp; Siding, Inc. | 3568-01 | CALL | Says partial coming. No amount. |
| 12/16/2025 | WHunter | 103568 | Kingville Roofing &amp; Siding, Inc. | 3568-02 | CALL | Promised oldest invoice by end of week. |
| 12/17/2025 | TWilson | 102265 | Quinby Commercial Contractors, LLC | 2265-07 | YARD | 2 HM door leafs arrived dented on an earlier load. Swapped out no charge. |
| 12/18/2025 | WHunter | 103499 | Horrell Hill Homes, LLC | 3499-02 | EMAIL | No answer, mailbox full. |
| 12/19/2025 | WHunter | 100946 | Cedar Creek Homebuilders, Inc. | 0946-02 | EMAIL | Prompt pay. No action. |
| 12/19/2025 | WHunter | 101125 | Congaree Bend Construction, LLC | 1125-01 | EMAIL | New AP email address, updated. |
| 12/19/2025 | LAbebe | 101786 | Hollow Creek Construction, LLC | 1786-01 | CALL | Asked about service charge, explained. |
| 12/19/2025 | LAbebe | 101971 | Kinsler Commercial Builders, Inc. | 1971-04 | EMAIL | PO number added per request. |
| 12/19/2025 | LAbebe | 102892 | Spring Valley Interiors, Inc. | 2892-06 | EMAIL | New AP email address, updated. |
| 12/19/2025 | WHunter | 103152 | Denny Terrace Contractors, LLC | 3152-01 | CALL | No answer, mailbox full. |
| 12/19/2025 | LAbebe | 103336 | Fairwold Construction, Inc. | 3336-05 | CALL | AP says checks cut Friday. |
| 12/19/2025 | WHunter | 103568 | Kingville Roofing &amp; Siding, Inc. | 3568-01 | CALL | Asked for copy of signed ticket. Sent. |
| 12/19/2025 | WHunter | 103568 | Kingville Roofing &amp; Siding, Inc. | 3568-01 | CALL | Promised oldest invoice by end of week. |
| 12/19/2025 | WHunter | 103679 | Sandy Run Contracting, LLC | 3679-01 | CALL | Promised oldest invoice by end of week. |
| 12/19/2025 | LAbebe | 103679 | Sandy Run Contracting, LLC | 3679-01 | CALL | LM for AP. |
| 12/22/2025 | WHunter | 100703 | Bookman Brothers Construction, Inc. | 0703-04 | EMAIL | Asked about service charge, explained. |
| 12/22/2025 | LAbebe | 102354 | Nine Oaks Custom Homes, LLC | 2354-04 | EMAIL | PO number added per request. |
| 12/22/2025 | LAbebe | 103499 | Horrell Hill Homes, LLC | 3499-01 | CALL | AP says checks cut Friday. |
| 12/23/2025 | WHunter | 101387 | Fork &amp; Plane Millworks, Inc. | 1387-04 | CALL | Wants 25th terms. Told them to write to Victoria. |
| 12/23/2025 | WHunter | 102968 | Batesburg Building Group, LLC | 2968-04 | EMAIL | AP says checks cut Friday. |
| 12/23/2025 | WHunter | 103152 | Denny Terrace Contractors, LLC | 3152-01 | CALL | Says partial coming. No amount. |
| 12/23/2025 | LAbebe | 103499 | Horrell Hill Homes, LLC | 3499-01 | CALL | LM for AP. |

… (136 more rows in the original file)

## delivery\_tickets\_2025-07-01\_to\_2026-02-13.csv

[Open the file](inputs/delivery_tickets_2025-07-01_to_2026-02-13.csv) · CSV table, 138 KB

| TICKET\_NO | SHIP\_DATE | BRANCH | CUST\_NO | JOB\_NO | TYPE | DESCRIPTION | TICKET\_AMT | INVOICE\_NO | INVOICE\_DATE | CREDIT\_MEMO\_NO | REF\_INVOICE |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LEX-33822 | 07/01/2025 | LEX-02 | 103645 | 3645-05 | DEL | 362S125 studs &amp; track | 14140.25 | 441223 | 07/04/2025 |   |   |
| LEX-33830 | 07/01/2025 | LEX-02 | 104417 | 4417-03 | DEL | interior trim &amp; base | 8602.76 | 441226 | 07/04/2025 |   |   |
| CAM-41096 | 07/02/2025 | CAM-05 | 103306 | 3306-04 | DEL | 2x4 ACT tile &amp; grid | 7325.57 | 441213 | 07/04/2025 |   |   |
| CAM-41102 | 07/03/2025 | CAM-05 | 100839 | 0839-09 | DEL | 362S125 studs &amp; track | 3350.68 | 441208 | 07/04/2025 |   |   |
| CAM-41108 | 07/03/2025 | CAM-05 | 101125 | 1125-09 | WCL | vinyl window units | 2711.00 | 441209 | 07/04/2025 |   |   |
| CAM-41112 | 07/03/2025 | CAM-05 | 102399 | 2399-09 | DEL | HM frames/doors &amp; hardware | 17876.88 | 441210 | 07/04/2025 |   |   |
| COL-27935 | 07/03/2025 | COL-01 | 100946 | 0946-09 | WCL | 2x4 ACT tile &amp; grid | 2561.63 | 441215 | 07/04/2025 |   |   |
| COL-27942 | 07/03/2025 | COL-01 | 102821 | 2821-09 | DEL | fiber cement lap siding | 14696.60 | 441216 | 07/04/2025 |   |   |
| COL-27951 | 07/03/2025 | COL-01 | 104981 | 4981-02 | WCL | 5/8 Type X board, mud, bead | 8120.00 | 441217 | 07/04/2025 |   |   |
| LEX-33833 | 07/03/2025 | LEX-02 | 101971 | 1971-09 | DEL | rebar, mesh, form ties | 4344.21 | 441218 | 07/04/2025 |   |   |
| ORB-26664 | 07/03/2025 | ORB-06 | 102643 | 2643-09 | DEL | 5/8 Type X board, mud, bead | 6740.82 | 441227 | 07/04/2025 |   |   |
| LEX-33838 | 07/06/2025 | LEX-02 | 102643 | 2643-01 | DEL | engineered floor pkg | 5197.49 | 441251 | 07/11/2025 |   |   |
| COL-27952 | 07/07/2025 | COL-01 | 101786 | 1786-03 | DEL | R-19/R-30 batts | 2367.96 | 441236 | 07/11/2025 |   |   |
| COL-27957 | 07/08/2025 | COL-01 | 103152 | 3152-05 | WCL | vinyl window units | 7507.59 | 441239 | 07/11/2025 |   |   |
| COL-27962 | 07/08/2025 | COL-01 | 103818 | 3818-05 | DEL | engineered floor pkg | 7772.08 | 441240 | 07/11/2025 |   |   |
| COL-27970 | 07/08/2025 | COL-01 | 104981 | 4981-02 | DEL | engineered floor pkg | 8829.35 | 441241 | 07/11/2025 |   |   |
| LEX-33847 | 07/08/2025 | LEX-02 | 103884 | 3884-05 | DEL | HM frames/doors &amp; hardware | 13522.19 | 441256 | 07/11/2025 |   |   |
| LEX-33855 | 07/08/2025 | LEX-02 | 104417 | 4417-03 | DEL | PT decking &amp; rail | 13237.39 | 441258 | 07/11/2025 |   |   |
| ORB-26672 | 07/08/2025 | ORB-06 | 103336 | 3336-05 | WCL | engineered floor pkg | 4710.29 | 441269 | 07/11/2025 |   |   |
| LEX-33857 | 07/09/2025 | LEX-02 | 103645 | 3645-05 | DEL | rebar, mesh, form ties | 9173.25 | 441253 | 07/11/2025 |   |   |
| LEX-33860 | 07/09/2025 | LEX-02 | 104752 | 4752-02 | DEL | 362S125 studs &amp; track | 7904.60 | 441262 | 07/11/2025 |   |   |
| COL-27975 | 07/10/2025 | COL-01 | 100839 | 0839-03 | DEL | fiber cement lap siding | 5190.81 | 441232 | 07/11/2025 |   |   |
| COL-27981 | 07/10/2025 | COL-01 | 106021 | 6021-01 | DEL | roof truss delivery | 15012.26 | 441243 | 07/11/2025 |   |   |
| LEX-33867 | 07/10/2025 | LEX-02 | 104417 | 4417-03 | DEL | vinyl window units | 15394.72 | 441260 | 07/11/2025 |   |   |
| ORB-26679 | 07/10/2025 | ORB-06 | 102643 | 2643-09 | WCL | arch shingle &amp; underlayment | 5075.51 | 441267 | 07/11/2025 |   |   |
| CAM-41117 | 07/11/2025 | CAM-05 | 102399 | 2399-09 | DEL | arch shingle &amp; underlayment | 14055.87 | 441230 | 07/11/2025 |   |   |
| CAM-41125 | 07/11/2025 | CAM-05 | 103306 | 3306-04 | DEL | vinyl window units | 17979.50 | 441231 | 07/11/2025 |   |   |
| COL-27984 | 07/11/2025 | COL-01 | 100839 | 0839-03 | DEL | 7/16 OSB &amp; H-clips | 1345.97 | 441234 | 07/11/2025 |   |   |
| COL-27989 | 07/11/2025 | COL-01 | 102643 | 2643-05 | BOF | 362S125 studs &amp; track | 2810.51 | 441238 | 07/11/2025 |   |   |
| COL-27998 | 07/11/2025 | COL-01 | 104981 | 4981-02 | DEL | R-19/R-30 batts | 7339.26 | 441242 | 07/11/2025 |   |   |
| COL-28001 | 07/11/2025 | COL-01 | 106021 | 6021-01 | DEL | vinyl window units | 8800.91 | 441248 | 07/11/2025 |   |   |
| LEX-33873 | 07/11/2025 | LEX-02 | 102537 | 2537-03 | DEL | arch shingle &amp; underlayment | 7196.66 | 441249 | 07/11/2025 |   |   |
| LEX-33879 | 07/11/2025 | LEX-02 | 103645 | 3645-05 | DEL | 7/16 OSB &amp; H-clips | 12942.63 | 441255 | 07/11/2025 |   |   |
| LEX-33882 | 07/11/2025 | LEX-02 | 103884 | 3884-05 | WCL | 2x4 ACT tile &amp; grid | 15757.94 | 441257 | 07/11/2025 |   |   |
| ORB-26684 | 07/11/2025 | ORB-06 | 102643 | 2643-09 | DEL | PT decking &amp; rail | 8516.52 | 441268 | 07/11/2025 |   |   |
| LEX-33889 | 07/13/2025 | LEX-02 | 100522 | 0522-05 | DEL | rebar, mesh, form ties | 2883.27 | 441305 | 07/18/2025 |   |   |
| COL-28004 | 07/14/2025 | COL-01 | 103152 | 3152-05 | WCL | HM frames/doors &amp; hardware | 4299.80 | 441297 | 07/18/2025 |   |   |
| LEX-33893 | 07/14/2025 | LEX-02 | 103884 | 3884-05 | DEL | engineered floor pkg | 15182.23 | 441317 | 07/18/2025 |   |   |
| COL-28013 | 07/15/2025 | COL-01 | 101973 | 1973-11 | WCL | HM frames/doors &amp; hardware | 9400.87 | 441279 | 07/18/2025 |   |   |
| LEX-33898 | 07/15/2025 | LEX-02 | 104417 | 4417-03 | DEL | 362S125 studs &amp; track | 38346.66 | 441319 | 07/18/2025 |   |   |
| COL-28016 | 07/16/2025 | COL-01 | 101973 | 1973-11 | DEL | 7/16 OSB &amp; H-clips | 10167.16 | 441281 | 07/18/2025 |   |   |
| COL-28024 | 07/16/2025 | COL-01 | 102148 | 2148-04 | DEL | vinyl window units | 3297.67 | 441288 | 07/18/2025 |   |   |
| COL-28033 | 07/16/2025 | COL-01 | 106021 | 6021-01 | DEL | vinyl window units | 11220.02 | 441302 | 07/18/2025 |   |   |
| LEX-33906 | 07/16/2025 | LEX-02 | 102643 | 2643-01 | BOF | roof truss delivery | 3220.71 | 441314 | 07/18/2025 |   |   |
| SUM-27198 | 07/16/2025 | SUM-04 | 101971 | 1971-05 | WCL | 7/16 OSB &amp; H-clips | 3446.90 | 441324 | 07/18/2025 |   |   |
| COL-28038 | 07/17/2025 | COL-01 | 100839 | 0839-03 | DEL | 7/16 OSB &amp; H-clips | 2277.70 | 441274 | 07/18/2025 |   |   |
| COL-28041 | 07/17/2025 | COL-01 | 101973 | 1973-11 | DEL | fiber cement lap siding | 13979.01 | 441282 | 07/18/2025 |   |   |
| LEX-33912 | 07/17/2025 | LEX-02 | 100703 | 0703-04 | DEL | interior trim &amp; base | 5976.52 | 441310 | 07/18/2025 |   |   |
| LEX-33914 | 07/17/2025 | LEX-02 | 103884 | 3884-05 | DEL | 5/8 Type X board, mud, bead | 11417.97 | 441318 | 07/18/2025 |   |   |
| COL-28045 | 07/18/2025 | COL-01 | 101973 | 1973-11 | DEL | engineered floor pkg | 15062.79 | 441283 | 07/18/2025 |   |   |
| COL-28052 | 07/18/2025 | COL-01 | 102643 | 2643-05 | DEL | vinyl window units | 6536.10 | 441293 | 07/18/2025 |   |   |
| COL-28053 | 07/18/2025 | COL-01 | 102821 | 2821-09 | DEL | interior trim &amp; base | 11692.08 | 441296 | 07/18/2025 |   |   |
| COL-28055 | 07/18/2025 | COL-01 | 104981 | 4981-02 | DEL | engineered floor pkg | 7449.33 | 441299 | 07/18/2025 |   |   |
| LEX-33915 | 07/18/2025 | LEX-02 | 102537 | 2537-03 | DEL | engineered floor pkg | 10078.10 | 441311 | 07/18/2025 |   |   |
| LEX-33918 | 07/18/2025 | LEX-02 | 104417 | 4417-03 | DEL | R-19/R-30 batts | 23304.26 | 441322 | 07/18/2025 |   |   |
| CAM-41126 | 07/20/2025 | CAM-05 | 100839 | 0839-01 | DEL | HM frames/doors &amp; hardware | 1473.39 | 441325 | 07/25/2025 |   |   |
| COL-28064 | 07/22/2025 | COL-01 | 102265 | 2265-07 | DEL | engineered floor pkg | 17184.41 | 441338 | 07/25/2025 |   |   |
| LEX-33921 | 07/22/2025 | LEX-02 | 103645 | 3645-05 | DEL | fiber cement lap siding | 14723.20 | 441343 | 07/25/2025 |   |   |
| CAM-41135 | 07/24/2025 | CAM-05 | 103306 | 3306-06 | DEL | 7/16 OSB &amp; H-clips | 9357.43 | 441330 | 07/25/2025 |   |   |

… (1,382 more rows in the original file)

## j\_george\_availability.eml

[Open the file](inputs/j_george_availability.eml) · email, 2 KB

```
From: Judith George <jgeorge@georgelawcolumbia.com>
To: Victoria Cruz <v.cruz@falllinebuilderssupply.com>
Date: Fri, 13 Feb 2026 11:24:08 -0500
Subject: My time next week

Victoria,

I start a two-week trial in Charleston on Monday the 23rd and will be back at
my desk on Monday, March 9. My associate is on leave, so nobody here can cover
for me. Anything you need from this office before March 9 has to be finished by
the close of business on Friday the 20th.

I am closed Monday for the holiday, as is the courthouse. From Tuesday to
Friday I can give Fall Line five units of work:

  - a lien statement, prepared, served and recorded, is one unit
  - a foreclosure complaint with lis pendens, filed, is two units

I can finish one of the units the same day on Tuesday if everything for it is
in my inbox by 9:00 that morning. I can do no more than two units on any one
day. A complaint can be spread over two days.

My runner and the process server are separate and do not count against the
five. Just give them a name and an address.

For each item send me the owner's name and mailing address, the property
address and county, our customer's name, the last day you furnished material
to the job, and the principal owed after all credits. Leave service charges
out. I will be working from your dates and amounts and will not have time to
check them, so please be sure of them.

If you have more than five units of work, you will need to tell me which ones
matter most.

Judith George
George Law Firm, P.A.
1426 Richland Street, Columbia, SC 29201
```

## job\_master\_2026-02-13.xlsx

[Open the file](inputs/job_master_2026-02-13.xlsx) · Excel workbook, 25 KB

**Sheet: Job Master**

| Job Master - Midlands Desk |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fall Line Builders Supply, Inc.   Run 02/13/2026 17:02   Selection: credit desk = MID, all jobs opened or active since 07/01/2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job No | Cust No | Customer (our account) | Cust role on job | Job name | Type | Site address | City | Zip | County | Property owner | Owner mailing address | General / prime contractor | GC / prime address | Notice of Project Commencement | Terms |
| 0429-01 | 100429 | Abbott Creek Builders, LLC | GC | Laurel Office Upfit Ste 12 | Private | 9656 Kershaw Hwy | Sumter | 29150 | Sumter | Laurel Hill Investments LLC | 1787 Main St, Sumter, SC 29150 | Abbott Creek Builders, LLC | 3838 Augusta Rd, Lexington, SC 29072 |   | 10P |
| 0429-04 | 100429 | Abbott Creek Builders, LLC | OWNER | Dogwood Duplex 17A/B | Private | 1321 Church St | Irmo | 29063 | Lexington | Abbott Creek Builders, LLC | 3838 Augusta Rd, Lexington, SC 29072 |   |   |   | 10P |
| 0522-02 | 100522 | Ballentine Framing Co., Inc. | GC | Willowbrook Apartments Bldg 15 | Private | 1126 Wise Ferry Rd | Newberry | 29108 | Newberry | Willowbrook Properties LLC | 2246 Hardscrabble Rd, Newberry, SC 29108 | Ballentine Framing Co., Inc. | 7188 Old Barnwell Rd, Columbia, SC 29210 |   | 25P |
| 0522-03 | 100522 | Ballentine Framing Co., Inc. | GC | Foxcroft Warehouse Mezzanine | Private | 7892 Decker Blvd | Newberry | 29108 | Newberry | Foxcroft Holdings LLC | PO Box 6165, Newberry, SC 29108 | Ballentine Framing Co., Inc. | 7188 Old Barnwell Rd, Columbia, SC 29210 |   | 25P |
| 0522-05 | 100522 | Ballentine Framing Co., Inc. | GC | Dogwood Clinic Reno | Private | 9675 Bluff Rd | Columbia | 29212 | Lexington | Dogwood Properties LLC | PO Box 1111, Columbia, SC 29212 | Ballentine Framing Co., Inc. | 7188 Old Barnwell Rd, Columbia, SC 29210 |   | 25P |
| 0703-01 | 100703 | Bookman Brothers Construction, Inc. | SUB | Laurel Dental Suite Upfit | Private | 6684 Church St | Camden | 29020 | Kershaw | Laurel Hill Realty LLC | 1951 Broad River Rd, Camden, SC 29020 | Northlake Construction Group, LLC | 3686 Liberty St, Columbia, SC 29210 | None of record | 10P |
| 0703-04 | 100703 | Bookman Brothers Construction, Inc. | GC | Redfern Dental Suite Upfit | Private | 1235 Platt Springs Rd | Columbia | 29212 | Lexington | Redfern Properties LLC | 5961 Liberty St, Columbia, SC 29212 | Bookman Brothers Construction, Inc. | 1713 Decker Blvd, Columbia, SC 29210 |   | 10P |
| 0703-06 | 100703 | Bookman Brothers Construction, Inc. | GC | Cloverdale Apartments Bldg 20 | Private | 8130 Shop Rd | West Columbia | 29170 | Lexington | Cloverdale Partners LP | 2504 Augusta Rd, West Columbia, SC 29170 | Bookman Brothers Construction, Inc. | 1713 Decker Blvd, Columbia, SC 29210 |   | 10P |
| 0839-01 | 100839 | Carolina Bay Contractors, LLC | SUB | Crossvine Warehouse Mezzanine | Private | 7182 Decker Blvd | Camden | 29020 | Kershaw | Crossvine Properties LLC | PO Box 7272, Camden, SC 29020 | Capitol Ridge Contracting, LLC | 1011 Platt Springs Rd, Columbia, SC 29210 | None of record | 25P |
| 0839-03 | 100839 | Carolina Bay Contractors, LLC | GC | Granby Garage &amp; ADU | Private | 4720 Clemson Rd | Hopkins | 29061 | Richland | Granby Investments LLC | PO Box 8753, Hopkins, SC 29061 | Carolina Bay Contractors, LLC | 5980 Rosewood Dr, Lexington, SC 29072 |   | 25P |
| 0839-09 | 100839 | Carolina Bay Contractors, LLC | SUB | Harvest Retail Shell 8 | Private | 7704 St Andrews Rd | Lugoff | 29078 | Kershaw | Harvest Gate Development LLC | 7933 Shop Rd, Lugoff, SC 29078 | Northlake Construction Group, LLC | 559 Augusta Rd, Columbia, SC 29210 | None of record | 10P |
| 0946-02 | 100946 | Cedar Creek Homebuilders, Inc. | GC | Rivermont Dental Suite Upfit | Private | 359 Liberty St | Columbia | 29223 | Richland | Rivermont Properties LLC | 1769 Main St, Columbia, SC 29223 | Cedar Creek Homebuilders, Inc. | 238 Wise Ferry Rd, Lexington, SC 29072 |   | 10P |
| 0946-04 | 100946 | Cedar Creek Homebuilders, Inc. | GC | Redfern Dental Suite Upfit | Private | 1652 Two Notch Rd | Hopkins | 29061 | Richland | Redfern Holdings LLC | 2090 Old Barnwell Rd, Hopkins, SC 29061 | Cedar Creek Homebuilders, Inc. | 238 Wise Ferry Rd, Lexington, SC 29072 |   | 10P |
| 0946-09 | 100946 | Cedar Creek Homebuilders, Inc. | GC | Foxcroft Garage &amp; ADU | Private | 3221 Old Barnwell Rd | Blythewood | 29016 | Richland | Foxcroft Partners LP | 4569 Augusta Rd, Blythewood, SC 29016 | Cedar Creek Homebuilders, Inc. | 238 Wise Ferry Rd, Lexington, SC 29072 |   | 10P |
| 1125-01 | 101125 | Congaree Bend Construction, LLC | GC | Millrace Duplex 27A/B | Private | 4310 Platt Springs Rd | Lexington | 29072 | Lexington | Millrace Holdings LLC | PO Box 2492, Lexington, SC 29072 | Congaree Bend Construction, LLC | 4311 Main St, Lexington, SC 29072 |   | 10P |
| 1125-04 | 101125 | Congaree Bend Construction, LLC | SUB | Cedar Duplex 25A/B | Private | 8405 Augusta Rd | Orangeburg | 29115 | Orangeburg | Cedar Terrace Partners LP | 6611 Old Barnwell Rd, Orangeburg, SC 29115 | Tidewater &amp; Midland Constructors, Inc. | 498 Hardscrabble Rd, Columbia, SC 29210 | None of record | 10P |
| 1125-09 | 101125 | Congaree Bend Construction, LLC | GC | Greystone Garage &amp; ADU | Private | 8096 Old Barnwell Rd | Camden | 29020 | Kershaw | Greystone Realty LLC | 1843 Wise Ferry Rd, Camden, SC 29020 | Congaree Bend Construction, LLC | 4311 Main St, Lexington, SC 29072 |   | 10P |
| 1266-02 | 101266 | Dutch Fork Design-Build, LLC | GC | Cedar Warehouse Mezzanine | Private | 7838 St Andrews Rd | Newberry | 29108 | Newberry | Cedar Terrace Holdings LLC | PO Box 1663, Newberry, SC 29108 | Dutch Fork Design-Build, LLC | 2910 Two Notch Rd, Lexington, SC 29072 |   | 25P |
| 1266-03 | 101266 | Dutch Fork Design-Build, LLC | GC | Sparrow Duplex 16A/B | Private | 6441 Platt Springs Rd | Lugoff | 29078 | Kershaw | Sparrow Hill Partners LP | PO Box 6968, Lugoff, SC 29078 | Dutch Fork Design-Build, LLC | 2910 Two Notch Rd, Lexington, SC 29072 |   | 25P |
| 1266-06 | 101266 | Dutch Fork Design-Build, LLC | SUB | Rivermont Townhomes Bldg 28 | Private | 1719 Rosewood Dr | Blythewood | 29016 | Richland | Rivermont Partners LP | PO Box 7684, Blythewood, SC 29016 | Tidewater &amp; Midland Constructors, Inc. | 3042 Church St, Columbia, SC 29210 | None of record | 25P |
| 1387-01 | 101387 | Fork &amp; Plane Millworks, Inc. | SUB | Millrace Clubhouse | Private | 6770 Broad River Rd | Columbia | 29209 | Richland | Millrace Partners LP | 4902 Platt Springs Rd, Columbia, SC 29209 | Tidewater &amp; Midland Constructors, Inc. | 2482 Bluff Rd, Columbia, SC 29210 | None of record | N30 |
| 1387-04 | 101387 | Fork &amp; Plane Millworks, Inc. | GC | Arcadia Clubhouse | Private | 7535 Augusta Rd | Lexington | 29072 | Lexington | Arcadia Investments LLC | 7014 Wise Ferry Rd, Lexington, SC 29072 | Fork &amp; Plane Millworks, Inc. | 3583 Garners Ferry Rd, Columbia, SC 29210 |   | N30 |
| 1516-02 | 101516 | Forest Acres Renovators, LLC | SUB | Rivermont Restaurant Remodel | Private | 1926 Hardscrabble Rd | Columbia | 29212 | Lexington | Rivermont Investments LLC | 2633 Platt Springs Rd, Columbia, SC 29212 | Saxon Gate Builders, Inc. | 1336 Platt Springs Rd, Columbia, SC 29210 | None of record | 10P |
| 1516-03 | 101516 | Forest Acres Renovators, LLC | GC | Sparrow Dental Suite Upfit | Private | 9195 Two Notch Rd | Camden | 29020 | Kershaw | Sparrow Hill Realty LLC | 6688 Bluff Rd, Camden, SC 29020 | Forest Acres Renovators, LLC | 7978 Liberty St, Columbia, SC 29210 |   | 10P |
| 1640-08 | 101640 | Old Shandon Contractors, Inc. | GC | Hampton St Office Reno | Private | 1720 Hampton St | Columbia | 29201 | Richland | Hampton Office Associates LLC | 1720 Hampton St, Columbia, SC 29201 | Old Shandon Contractors, Inc. | 2900 Rosewood Dr, Columbia, SC 29205 |   | 10P |
| 1643-02 | 101643 | Gadsden Station Builders, Inc. | GC | Sparrow Clinic Reno | Private | 7249 Kershaw Hwy | Lexington | 29072 | Lexington | Sparrow Hill Properties LLC | PO Box 484, Lexington, SC 29072 | Gadsden Station Builders, Inc. | 225 Platt Springs Rd, Lexington, SC 29072 |   | 10P |
| 1643-03 | 101643 | Gadsden Station Builders, Inc. | SUB | Crossvine Restaurant Remodel | Private | 4237 Church St | West Columbia | 29170 | Lexington | Crossvine Partners LP | 7388 Percival Rd, West Columbia, SC 29170 | Capitol Ridge Contracting, LLC | 3180 Clemson Rd, Columbia, SC 29210 | None of record | 10P |
| 1643-06 | 101643 | Gadsden Station Builders, Inc. | GC | Cedar Residence Lot 23 | Private | 1904 Hardscrabble Rd | Sumter | 29150 | Sumter | Cedar Terrace Realty LLC | 5415 Clemson Rd, Sumter, SC 29150 | Gadsden Station Builders, Inc. | 225 Platt Springs Rd, Lexington, SC 29072 |   | 10P |
| 1786-01 | 101786 | Hollow Creek Construction, LLC | GC | Palisade Retail Shell 20 | Private | 1575 St Andrews Rd | Lexington | 29072 | Lexington | Palisade Development LLC | PO Box 4647, Lexington, SC 29072 | Hollow Creek Construction, LLC | 885 Hardscrabble Rd, Lexington, SC 29072 |   | N30 |
| 1786-03 | 101786 | Hollow Creek Construction, LLC | GC | Tupelo Duplex 20A/B | Private | 9560 Church St | Columbia | 29209 | Richland | Tupelo Realty LLC | 5815 Sunset Blvd, Columbia, SC 29209 | Hollow Creek Construction, LLC | 885 Hardscrabble Rd, Lexington, SC 29072 |   | N30 |
| 1838-01 | 101838 | Jasper Row Homes, LLC | OWNER | Ironwood Porch &amp; Deck Pkg | Private | 8223 Bluff Rd | Columbia | 29209 | Richland | Jasper Row Homes, LLC | 6441 Rosewood Dr, Lexington, SC 29072 |   |   |   | 10P |
| 1838-03 | 101838 | Jasper Row Homes, LLC | GC | Sparrow Townhomes Bldg 8 | Private | 5486 Sunset Blvd | Orangeburg | 29115 | Orangeburg | Sparrow Hill Investments LLC | 3027 Sunset Blvd, Orangeburg, SC 29115 | Jasper Row Homes, LLC | 6441 Rosewood Dr, Lexington, SC 29072 |   | 10P |
| 1971-01 | 101971 | Kinsler Commercial Builders, Inc. | GC | Stillwater Warehouse Mezzanine | Private | 6012 Platt Springs Rd | Columbia | 29223 | Richland | Stillwater Partners LP | 811 Percival Rd, Columbia, SC 29223 | Kinsler Commercial Builders, Inc. | 2529 Garners Ferry Rd, Lexington, SC 29072 |   | 10P |
| 1971-04 | 101971 | Kinsler Commercial Builders, Inc. | SUB | Cloverdale Clinic Reno | Private | 6150 Clemson Rd | Sumter | 29150 | Sumter | Cloverdale Holdings LLC | 3633 Decker Blvd, Sumter, SC 29150 | Tidewater &amp; Midland Constructors, Inc. | 766 Church St, Columbia, SC 29210 | None of record | 10P |
| 1971-05 | 101971 | Kinsler Commercial Builders, Inc. | GC | Magnolia Warehouse Mezzanine | Private | 787 Wise Ferry Rd | Sumter | 29150 | Sumter | Magnolia Bend Partners LP | 3027 Augusta Rd, Sumter, SC 29150 | Kinsler Commercial Builders, Inc. | 2529 Garners Ferry Rd, Lexington, SC 29072 |   | 10P |
| 1971-09 | 101971 | Kinsler Commercial Builders, Inc. | GC | Kingfisher Restaurant Remodel | Private | 2520 Sunset Blvd | West Columbia | 29170 | Lexington | Kingfisher Partners LP | 4028 Liberty St, West Columbia, SC 29170 | Kinsler Commercial Builders, Inc. | 2529 Garners Ferry Rd, Lexington, SC 29072 |   | 10P |
| 1973-10 | 101973 | Sandhills Interior Systems, Inc. | SUB | Devine St Clinic Upfit | Private | 3010 Devine St | Columbia | 29205 | Richland | Devine Clinic Realty LLC | 3010 Devine St, Columbia, SC 29205 | Gills Creek Commercial, Inc. | 3830 Forest Dr Ste 102, Columbia, SC 29204 | None of record | 10P |
| 1973-11 | 101973 | Sandhills Interior Systems, Inc. | SUB | Ft Jackson Trainee Barracks Bldg 10420 | Federal | Bldg 10420 Ewell Rd, Fort Jackson | Columbia | 29207 | Richland | United States of America (Dept. of the Army) | USACE Savannah District, 100 W Oglethorpe Ave, Savannah, GA 31401 | Meridian Federal Constructors, Inc. | 2250 Riverwatch Commerce Dr Ste 300, Augusta, GA 30901 |   | 10P |
| 2148-01 | 102148 | Lower Richland Contracting, Inc. | GC | Magnolia Farm Shop Bldg | Private | 689 Decker Blvd | Columbia | 29212 | Lexington | Magnolia Bend Properties LLC | 3678 Bluff Rd, Columbia, SC 29212 | Lower Richland Contracting, Inc. | 2149 Garners Ferry Rd, Lexington, SC 29072 |   | 25P |
| 2148-04 | 102148 | Lower Richland Contracting, Inc. | GC | Granby Self Storage Bldg 28 | Private | 9730 Old Barnwell Rd | Hopkins | 29061 | Richland | Granby Partners LP | PO Box 8409, Hopkins, SC 29061 | Lower Richland Contracting, Inc. | 2149 Garners Ferry Rd, Lexington, SC 29072 |   | 25P |
| 2148-06 | 102148 | Lower Richland Contracting, Inc. | OWNER | Cedar Warehouse Mezzanine | Private | 6707 Main St | Blythewood | 29016 | Richland | Lower Richland Contracting, Inc. | 2149 Garners Ferry Rd, Lexington, SC 29072 |   |   |   | 25P |
| 2265-07 | 102265 | Quinby Commercial Contractors, LLC | GC | Vista Lofts Adaptive Reuse | Private | 913 Pulaski St | Columbia | 29201 | Richland | Pulaski Street Lofts LP | 1122 Lady St Ste 840, Columbia, SC 29201 | Quinby Commercial Contractors, LLC | 725 Huger St Ste 210, Columbia, SC 29201 |   | 10P |
| 2265-09 | 102265 | Quinby Commercial Contractors, LLC | GC | Assembly St Storefront Upfit | Private | 1604 Assembly St | Columbia | 29201 | Richland | Assembly Retail Holdings LLC | 1604 Assembly St, Columbia, SC 29201 | Quinby Commercial Contractors, LLC | 725 Huger St Ste 210, Columbia, SC 29201 |   | 10P |
| 2295-01 | 102295 | Mill Village Restoration, LLC | SUB | Stillwater Warehouse Mezzanine | Private | 4791 Hardscrabble Rd | Camden | 29020 | Kershaw | Stillwater Development LLC | PO Box 5289, Camden, SC 29020 | Saxon Gate Builders, Inc. | 2426 Broad River Rd, Columbia, SC 29210 | None of record | 25P |
| 2295-04 | 102295 | Mill Village Restoration, LLC | GC | Dogwood Duplex 17A/B | Private | 4112 Main St | Lexington | 29072 | Lexington | Dogwood Investments LLC | 5858 Percival Rd, Lexington, SC 29072 | Mill Village Restoration, LLC | 1489 Broad River Rd, Columbia, SC 29210 |   | 25P |
| 2295-05 | 102295 | Mill Village Restoration, LLC | GC | Sycamore Self Storage Bldg 5 | Private | 1598 St Andrews Rd | Lugoff | 29078 | Kershaw | Sycamore Properties LLC | 1029 Broad River Rd, Lugoff, SC 29078 | Mill Village Restoration, LLC | 1489 Broad River Rd, Columbia, SC 29210 |   | 25P |
| 2354-01 | 102354 | Nine Oaks Custom Homes, LLC | SUB | Granby Dental Suite Upfit | Private | 6062 Liberty St | West Columbia | 29170 | Lexington | Granby Development LLC | PO Box 2987, West Columbia, SC 29170 | Northlake Construction Group, LLC | 2088 Clemson Rd, Columbia, SC 29210 | None of record | 25P |
| 2354-04 | 102354 | Nine Oaks Custom Homes, LLC | GC | Oakhaven Garage &amp; ADU | Private | 4106 Kershaw Hwy | Lugoff | 29078 | Kershaw | Oakhaven Holdings LLC | 5926 Broad River Rd, Lugoff, SC 29078 | Nine Oaks Custom Homes, LLC | 8497 Garners Ferry Rd, Columbia, SC 29210 |   | 25P |
| 2399-02 | 102399 | Palmetto Span Builders, Inc. | GC | Laurel Townhomes Bldg 23 | Private | 101 Wise Ferry Rd | Sumter | 29150 | Sumter | Laurel Hill Partners LP | 6956 Shop Rd, Sumter, SC 29150 | Palmetto Span Builders, Inc. | 5380 Garners Ferry Rd, Columbia, SC 29210 |   | N30 |
| 2399-03 | 102399 | Palmetto Span Builders, Inc. | GC | Crossvine Clubhouse | Private | 9203 Two Notch Rd | Lugoff | 29078 | Kershaw | Crossvine Investments LLC | 480 Augusta Rd, Lugoff, SC 29078 | Palmetto Span Builders, Inc. | 5380 Garners Ferry Rd, Columbia, SC 29210 |   | N30 |
| 2399-09 | 102399 | Palmetto Span Builders, Inc. | GC | Oakhaven Restaurant Remodel | Private | 8088 Augusta Rd | Camden | 29020 | Kershaw | Oakhaven Partners LP | 3128 Clemson Rd, Camden, SC 29020 | Palmetto Span Builders, Inc. | 5380 Garners Ferry Rd, Columbia, SC 29210 |   | 10P |
| 2537-03 | 102537 | Pelion Crossroads Builders, LLC | GC | Swansea Farm &amp; Feed Store | Private | 245 N Church St | Swansea | 29160 | Lexington | Swansea Feed Properties LLC | 245 N Church St, Swansea, SC 29160 | Pelion Crossroads Builders, LLC | 1045 Pine St, Pelion, SC 29123 |   | 10P |
| 2544-02 | 102544 | Pinewood Lake Construction, LLC | GC | Magnolia Daycare Addition | Private | 3032 Broad River Rd | Columbia | 29212 | Lexington | Magnolia Bend Development LLC | PO Box 7972, Columbia, SC 29212 | Pinewood Lake Construction, LLC | 4126 Broad River Rd, Lexington, SC 29072 |   | N30 |
| 2544-04 | 102544 | Pinewood Lake Construction, LLC | GC | Stillwater Restaurant Remodel | Private | 7603 Decker Blvd | Blythewood | 29016 | Richland | Stillwater Realty LLC | 4347 St Andrews Rd, Blythewood, SC 29016 | Pinewood Lake Construction, LLC | 4126 Broad River Rd, Lexington, SC 29072 |   | N30 |
| 2643-01 | 102643 | Rocky Ford General Contractors, Inc. | GC | Redfern Clinic Reno | Private | 1386 Shop Rd | West Columbia | 29170 | Lexington | Redfern Development LLC | 5994 Augusta Rd, West Columbia, SC 29170 | Rocky Ford General Contractors, Inc. | 486 Garners Ferry Rd, Columbia, SC 29210 |   | 25P |
| 2643-03 | 102643 | Rocky Ford General Contractors, Inc. | GC | Bluestem Dental Suite Upfit | Private | 8087 Decker Blvd | Irmo | 29063 | Lexington | Bluestem Partners LP | 3844 Church St, Irmo, SC 29063 | Rocky Ford General Contractors, Inc. | 486 Garners Ferry Rd, Columbia, SC 29210 |   | 25P |
| 2643-05 | 102643 | Rocky Ford General Contractors, Inc. | GC | Crossvine Garage &amp; ADU | Private | 7796 Augusta Rd | Hopkins | 29061 | Richland | Crossvine Holdings LLC | PO Box 3459, Hopkins, SC 29061 | Rocky Ford General Contractors, Inc. | 486 Garners Ferry Rd, Columbia, SC 29210 |   | 25P |

… (57 more rows and more columns in the original file)

**Sheet: Customers**

| Cust No | Account name | Mailing address | Account flag |
|---|---|---|---|
| 100429 | Abbott Creek Builders, LLC | 3838 Augusta Rd, Lexington, SC 29072 | OPEN TERMS |
| 100522 | Ballentine Framing Co., Inc. | 7188 Old Barnwell Rd, Columbia, SC 29210 | OPEN TERMS |
| 100703 | Bookman Brothers Construction, Inc. | 1713 Decker Blvd, Columbia, SC 29210 | OPEN TERMS |
| 100839 | Carolina Bay Contractors, LLC | 5980 Rosewood Dr, Lexington, SC 29072 | OPEN TERMS |
| 100946 | Cedar Creek Homebuilders, Inc. | 238 Wise Ferry Rd, Lexington, SC 29072 | OPEN TERMS |
| 101125 | Congaree Bend Construction, LLC | 4311 Main St, Lexington, SC 29072 | OPEN TERMS |
| 101266 | Dutch Fork Design-Build, LLC | 2910 Two Notch Rd, Lexington, SC 29072 | OPEN TERMS |
| 101387 | Fork &amp; Plane Millworks, Inc. | 3583 Garners Ferry Rd, Columbia, SC 29210 | OPEN TERMS |
| 101516 | Forest Acres Renovators, LLC | 7978 Liberty St, Columbia, SC 29210 | OPEN TERMS |
| 101640 | Old Shandon Contractors, Inc. | 2900 Rosewood Dr, Columbia, SC 29205 | OPEN TERMS |
| 101643 | Gadsden Station Builders, Inc. | 225 Platt Springs Rd, Lexington, SC 29072 | OPEN TERMS |
| 101786 | Hollow Creek Construction, LLC | 885 Hardscrabble Rd, Lexington, SC 29072 | OPEN TERMS |
| 101838 | Jasper Row Homes, LLC | 6441 Rosewood Dr, Lexington, SC 29072 | OPEN TERMS |
| 101971 | Kinsler Commercial Builders, Inc. | 2529 Garners Ferry Rd, Lexington, SC 29072 | OPEN TERMS |
| 101973 | Sandhills Interior Systems, Inc. | 9310 Two Notch Rd, Columbia, SC 29223 | OPEN TERMS |
| 102148 | Lower Richland Contracting, Inc. | 2149 Garners Ferry Rd, Lexington, SC 29072 | OPEN TERMS |
| 102265 | Quinby Commercial Contractors, LLC | 725 Huger St Ste 210, Columbia, SC 29201 | OPEN TERMS |
| 102295 | Mill Village Restoration, LLC | 1489 Broad River Rd, Columbia, SC 29210 | OPEN TERMS |
| 102354 | Nine Oaks Custom Homes, LLC | 8497 Garners Ferry Rd, Columbia, SC 29210 | OPEN TERMS |
| 102399 | Palmetto Span Builders, Inc. | 5380 Garners Ferry Rd, Columbia, SC 29210 | OPEN TERMS |
| 102537 | Pelion Crossroads Builders, LLC | 1045 Pine St, Pelion, SC 29123 | OPEN TERMS |
| 102544 | Pinewood Lake Construction, LLC | 4126 Broad River Rd, Lexington, SC 29072 | OPEN TERMS |
| 102643 | Rocky Ford General Contractors, Inc. | 486 Garners Ferry Rd, Columbia, SC 29210 | OPEN TERMS |
| 102821 | Seven Pines Exteriors, LLC | 4613 Main St, Columbia, SC 29210 | OPEN TERMS |
| 102892 | Spring Valley Interiors, Inc. | 5069 Kershaw Hwy, Lexington, SC 29072 | OPEN TERMS |
| 102918 | Edisto Bluff Homes, LLC | 655 Old Number Six Hwy, Elloree, SC 29047 | OPEN TERMS |
| 102968 | Batesburg Building Group, LLC | 4122 Hardscrabble Rd, Lexington, SC 29072 | OPEN TERMS |
| 103127 | Little River Builders, Inc. | 88 Boundary St, Newberry, SC 29108 | OPEN TERMS |
| 103152 | Denny Terrace Contractors, LLC | 3731 Platt Springs Rd, Lexington, SC 29072 | OPEN TERMS |
| 103306 | Wateree Ridge Builders, Inc. | 1012 Dekalb St, Camden, SC 29020 | OPEN TERMS |
| 103336 | Fairwold Construction, Inc. | 614 Broad River Rd, Columbia, SC 29210 | OPEN TERMS |
| 103499 | Horrell Hill Homes, LLC | 5441 Augusta Rd, Columbia, SC 29210 | OPEN TERMS |
| 103568 | Kingville Roofing &amp; Siding, Inc. | 5252 Bluff Rd, Columbia, SC 29210 | OPEN TERMS |
| 103645 | Black Elm General Contractors, Inc. | 210 Meeting St, West Columbia, SC 29169 | OPEN TERMS |
| 103679 | Sandy Run Contracting, LLC | 4698 Kershaw Hwy, Columbia, SC 29210 | OPEN TERMS |
| 103818 | Tavern Creek Builders, LLC | 1479 Platt Springs Rd, Columbia, SC 29210 | OPEN TERMS |
| 103881 | Wagener Road Construction, Inc. | 1775 Hardscrabble Rd, Columbia, SC 29210 | OPEN TERMS |
| 103884 | Stonebriar Custom Builders, Inc. | 118 Pilgrim Pointe Dr, Lexington, SC 29072 | OPEN TERMS |
| 104066 | Cardinal Row Development Partners, LLC | 1401 Calhoun St Ste 4, Columbia, SC 29201 | OPEN TERMS |
| 104417 | Broad Rapids Construction Co. | 1880 Airport Blvd, West Columbia, SC 29170 | OPEN TERMS |
| 104752 | Twelve Mile Contracting, LLC | 3321 Augusta Hwy, Gilbert, SC 29054 | OPEN TERMS |
| 104981 | Crane Creek Construction, LLC | 7100 Fairfield Rd, Columbia, SC 29203 | OPEN TERMS |
| 105190 | HRC Builders | 190 Harbison Commons Ct, Irmo, SC 29063 | OPEN TERMS |
| 105266 | Gills Creek Commercial, Inc. | 3830 Forest Dr Ste 102, Columbia, SC 29204 | OPEN TERMS |
| 105533 | Pine Belt Renovation Group, LLC | 2407 Devine St, Columbia, SC 29205 | OPEN TERMS |
| 105874 | Monticello Road Remodeling, LLC | 5518 Monticello Rd, Columbia, SC 29203 | OPEN TERMS |
| 106021 | Ashdown Government Services, LLC | 4400 Leesburg Rd, Hopkins, SC 29061 | OPEN TERMS |

## liens\_and\_security\_register.xlsx

[Open the file](inputs/liens_and_security_register.xlsx) · Excel workbook, 10 KB

**Sheet: Liens of record**

| Mechanics' liens of record - Midlands |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| File no | Job No | Job / account | County | Recording ref | Recorded | Served on owner | How served | Amount claimed | Suit | Status |
| 2025-09 | 2204-01 | Closed acct - Poplar Trace Builders | Lexington | Bk 2016 Pg 377 | 2025-05-30 | 2025-06-03 | Certified, green card rec'd | 18220.1 |   | Released 8/22/2025 - paid in full |
| 2025-11 | 4981-02 | Winnsboro Auto Parts Addition | Fairfield | Bk 2356 Pg 432 | 2025-09-26 | 2025-10-01 | Certified, green card rec'd | 23617.9 |   | Secured |
| 2025-12 | 3645-05 | Sunset Blvd Brewpub | Lexington | Bk 2431 Pg 383 | 2025-09-30 | 2025-10-03 | Process server | 64280.6 | Complaint &amp; lis pendens filed 12/12/2025 | In suit |
| 2025-14 | 4417-03 | Cayce Flex Warehouse Bldg B | Lexington | Bk 2825 Pg 393 | 2025-10-30 | 2025-11-03 | Certified, green card rec'd | 180413 |   | Secured |
| 2025-17 | 2537-03 | Swansea Farm &amp; Feed Store | Lexington | Bk 2033 Pg 836 | 2025-12-11 | 2025-12-15 | Certified, green card rec'd | 48933.3 |   | Secured |
| 2026-01 | 1640-08 | Hampton St Office Reno | Richland | Bk 2735 Pg 530 | 2026-01-14 | 2026-01-16 | Process server | 27155.1 |   | Secured |
| 2026-02 | 4066-01 | Cottontown Row Homes | Richland | Bk 2274 Pg 75 | 2026-01-22 |   | Certified 1/22, article 9589 0710 5270 1186 4402 71 | 52739.7 |   | Secured |

**Sheet: UCC filings**

| Note No | Debtor | Collateral | UCC-1 file no | UCC-1 filed | UCC-3 continuation filed | Remarks |
|---|---|---|---|---|---|---|
| TN-20-011 | Abbott Creek Builders, LLC | Inventory, equipment &amp; accounts | 200612-0911274 | 2020-06-12 | 2025-01-21 | UCC-1 filed, SC Secretary of State; UCC-3 continuation filed |
| TN-21-003 | Cedar Creek Homebuilders, Inc. | Equipment (CNC panel saw, forklift, box trucks x3) | 210309-1042337 | 2021-03-09 |   | UCC-1 filed, SC Secretary of State |
| TN-21-006 | Fork &amp; Plane Millworks, Inc. | Inventory, equipment &amp; accounts | 210326-1420098 | 2021-03-26 | 2025-09-02 | UCC-1 filed, SC Secretary of State; UCC-3 continuation filed |
| TN-22-002 | Hollow Creek Construction, LLC | Inventory, equipment &amp; accounts | 220210-0933410 | 2022-02-10 |   | UCC-1 filed, SC Secretary of State |
| TN-22-007 | Fairwold Construction, Inc. | Equipment | 220819-1511902 | 2022-08-19 |   | UCC-1 filed, SC Secretary of State |
| TN-22-010 | Kinsler Commercial Builders, Inc. | Inventory, equipment &amp; accounts | 221024-1104551 | 2022-10-24 |   | UCC-1 filed, SC Secretary of State |
| TN-23-004 | Mill Village Restoration, LLC | Inventory, equipment &amp; accounts | 230216-1318826 | 2023-02-16 |   | UCC-1 filed, SC Secretary of State |
| TN-23-009 | HRC Builders | Equipment &amp; inventory | 230721-0958113 | 2023-07-21 |   | UCC-1 filed, SC Secretary of State |
| TN-23-012 | Palmetto Span Builders, Inc. | Equipment | 230911-1445070 | 2023-09-11 |   | UCC-1 filed, SC Secretary of State |
| TN-24-002 | Twelve Mile Contracting, LLC | Inventory, equipment &amp; accounts | 240129-1017449 | 2024-01-29 |   | UCC-1 filed, SC Secretary of State |
| TN-24-004 | Dutch Fork Design-Build, LLC | Inventory, equipment &amp; accounts | 240318-1530201 | 2024-03-18 |   | UCC-1 filed, SC Secretary of State |
| TN-24-005 | Gills Creek Commercial, Inc. | Equipment | 240412-1122067 | 2024-04-12 |   | UCC-1 filed, SC Secretary of State |
| TN-24-008 | Carolina Bay Contractors, LLC | Inventory, equipment &amp; accounts | 240610-0940518 | 2024-06-10 |   | UCC-1 filed, SC Secretary of State |
| TN-24-011 | Forest Acres Renovators, LLC | Equipment | 240815-1401330 | 2024-08-15 |   | UCC-1 filed, SC Secretary of State |
| TN-24-016 | Batesburg Building Group, LLC | Equipment | 241114-1559026 | 2024-11-14 |   | UCC-1 filed, SC Secretary of State |
| TN-25-001 | Jasper Row Homes, LLC | Inventory, equipment &amp; accounts | 250121-1033384 | 2025-01-21 |   | UCC-1 filed, SC Secretary of State |
| TN-25-003 | Lower Richland Contracting, Inc. | Inventory, equipment &amp; accounts | 250313-1126840 | 2025-03-13 |   | UCC-1 filed, SC Secretary of State |
| TN-25-008 | Seven Pines Exteriors, LLC | Inventory, equipment &amp; accounts | 250717-1004471 | 2025-07-17 |   | UCC-1 filed, SC Secretary of State |

**Sheet: Guaranties**

| Cust No | Account | Guarantor | Guaranty | Status |
|---|---|---|---|---|
| 101973 | Sandhills Interior Systems, Inc. | President | Limited to \$75,000 | On file, signed 9/9/2020 |
| 102265 | Quinby Commercial Contractors, LLC |   | None | Corporate only |
| 102918 | Edisto Bluff Homes, LLC | Managing member | Unlimited, continuing | On file, signed 8/30/2023 |
| 102968 | Batesburg Building Group, LLC | Managing member | Unlimited, continuing | On file |
| 103127 | Little River Builders, Inc. | President | Limited to \$50,000 | On file, signed 1/11/2022 |
| 103152 | Denny Terrace Contractors, LLC | Managing member | Limited to \$25,000 | On file |
| 103306 | Wateree Ridge Builders, Inc. |   | None | Declined at opening |
| 103336 | Fairwold Construction, Inc. |   | None |   |
| 103499 | Horrell Hill Homes, LLC |   | None |   |
| 103568 | Kingville Roofing &amp; Siding, Inc. | President | Unlimited, continuing | On file |
| 103679 | Sandy Run Contracting, LLC | Managing member | Limited to \$25,000 | On file |
| 103818 | Tavern Creek Builders, LLC |   | None |   |
| 103881 | Wagener Road Construction, Inc. | President | Unlimited, continuing | On file |
| 103884 | Stonebriar Custom Builders, Inc. | President | Limited to \$100,000 | On file, signed 6/14/2022 |
| 104417 | Broad Rapids Construction Co. |   | None | Corporate only |
| 104752 | Twelve Mile Contracting, LLC | Managing member | Unlimited, continuing | On file, signed 1/25/2024 |
| 105190 | HRC Builders | Managing member | Unlimited, continuing | On file, signed 3/2/2021 |
| 105533 | Pine Belt Renovation Group, LLC |   | None | Requested 10/2025, not returned |
| 106021 | Ashdown Government Services, LLC |   | None | Corporate only |

## mail\_file\_week\_of\_2026-02-09.pdf

[Open the file](inputs/mail_file_week_of_2026-02-09.pdf) · PDF, 13 KB

```
--- page 1 of 8 ---
Midlands desk mail file, week of 02/09/2026
1
Information to identify the case:
Debtor
Harbison Ridge Contractors, LLC     EIN xx-xxx4471
United States Bankruptcy Court for
the:
District of South Carolina
Date case filed for chapter 11:
02/03/2026
Case number:
26-00418
Official Form 309F1 (For Corporations or Partnerships)
Notice of Chapter 11 Bankruptcy Case
For the debtor listed above, a case has been filed under chapter 11 of the Bankruptcy Code. An order
for relief has been entered.
This notice has important information about the case for creditors, debtors, and trustees, including information
about the meeting of creditors and deadlines. Read both pages carefully.
The filing of the case imposed an automatic stay against most collection activities. Creditors who violate the
stay can be required to pay actual and punitive damages and attorney's fees. Confirmation of a chapter 11 plan
may result in a discharge of debt. To protect your rights, consult an attorney. The staff of the bankruptcy
clerk's office cannot give legal advice.
1. Debtor's full name
Harbison Ridge Contractors, LLC
2. All other names used in the last 8
years
HRC Builders; Harbison Ridge Framing
3. Address
190 Harbison Commons Ct, Irmo, SC 29063
4. Debtor's attorney
Counsel of record as shown on the docket
5. Bankruptcy clerk's office
J. Bratton Davis U.S. Bankruptcy Courthouse, 1100 Laurel Street,
Columbia, SC 29201
6. Meeting of creditors
March 10, 2026 at 10:00 AM, by telephone. Dial-in on docket.
7. Proof of claim deadline
For all creditors except governmental units: May 4, 2026. A proof of
claim is a signed statement describing a creditor's claim (Official Form
410).
8. Exception to discharge deadline
See docket.
9. Creditors with a foreign address
Not applicable
10. Filing a chapter 11 bankruptcy case
Chapter 11 allows debtors to reorganize or liquidate according to a plan.
The debtor will remain in possession of its property and may continue to
operate its business unless the court orders otherwise.
Mailed 02/06/2026 to: FALL LINE BUILDERS SUPPLY INC, ATTN ACCOUNTS RECEIVABLE, 4800 BLUFF RD,
COLUMBIA SC 29209
RECEIVED FEB 12 2026 - MAIL ROOM

--- page 2 of 8 ---
Midlands desk mail file, week of 02/09/2026
2
From: Accounts Payable, Twelve Mile Contracting <ap@twelvemilecontracting.com>
To: ar.midlands@falllinebuilderssupply.com
Sent: Wednesday, February 4, 2026 8:52 AM
Subject: Ck 20418 remittance - RED BANK DAYCARE ONLY
Good morning. Our check 20418 for $83,250.00 was dropped at your Lexington yard yesterday
afternoon. It pays the Red Bank Daycare job, invoices:
442104     $7,850.68
442107     $17,277.31
442358     $7,444.57
442515     $13,118.13
442833     $18,622.31
442939     $18,937.00
This is the daycare owner's money and has to go on the daycare. Please do not put any of it on the
Gilbert storage job. The last daycare invoice will be in our March run.
Thank you,
Accounts Payable
Twelve Mile Contracting, LLC

--- page 3 of 8 ---
Midlands desk mail file, week of 02/09/2026
3
From: Trustee, Heron Point Lot 14 Trust <trustee@heronpointlot14.com>
To: ar.midlands@falllinebuilderssupply.com
Sent: Monday, February 9, 2026 4:17 PM
Subject: Your call about 214 Heron Point Ct
Your office telephoned on Thursday about money Stonebriar Custom Builders is said to owe you for
materials at our house. That call was the first we have heard of Fall Line. We had nothing in writing from
you, then or before.
We closed out the contract with Stonebriar on December 19. The final draw was $402,115.00 including
all retainage. The contract price has been paid in full, and I can send the bank's confirmation and the
closing statement. We owe Stonebriar nothing. Stonebriar gave us a signed affidavit that day saying all
suppliers had been paid.
We are sorry if that was not true, but we have paid for this house once. Please take it up with Stonebriar.
Trustee
Heron Point Lot 14 Trust

--- page 4 of 8 ---
Midlands desk mail file, week of 02/09/2026
4
From: Manager, LMDO Properties LLC <manager@lmdoproperties.com>
To: ar.midlands@falllinebuilderssupply.com
Sent: Tuesday, February 10, 2026 11:06 AM
Subject: HRC Builders - dental building, 2236 Dreher Shoals
We own the dental building HRC put up for us. HRC's crew has not been on site since the first week of
January and we are told they may be in some trouble.
We are still holding $121,400.00 of HRC's contract price. Two other suppliers have called. We would like
to know what, if anything, HRC owes you on our building before we let go of any of it. Our practice
administrator wants to release funds to HRC around the first of March unless somebody gives us a
reason not to.
Manager
LMDO Properties LLC

--- page 5 of 8 ---
Midlands desk mail file, week of 02/09/2026
5
From: Controller, Quinby Commercial Contractors <controller@quinbycommercial.com>
To: ar.midlands@falllinebuilderssupply.com; m.olson@falllinebuilderssupply.com
Sent: Thursday, February 12, 2026 2:33 PM
Subject: Vista Lofts - please hold off
I understand you have been talking to the owner about Vista Lofts. The balance is not in question. Our
last draw funds on Friday, February 27, and I will wire Fall Line everything we owe on that job the same
day. You have my word.
What I would ask is that you not file anything against the property before then. The lender runs title
before it funds, and a lien would hold up the draw and everybody behind it. Our phase 2 bid with Mark is
also on the table.
I appreciate your patience.
Controller
Quinby Commercial Contractors, LLC

--- page 6 of 8 ---
Midlands desk mail file, week of 02/09/2026
6
THREE RIVERS COMMERCIAL BANK
Deposit Operations, PO Box 11880, Columbia, SC 29211
ADVICE OF RETURNED DEPOSITED ITEMS
Advice date: 02/11/2026     Account ending 3308, Fall Line Builders Supply Inc, lockbox Midlands
Item
Drawer
Check no.
Deposited
Amount
Reason
1
MONTICELLO ROAD REMODELING, LLC
3306
01/30/2026
21,460.50
NSF, 2nd presentment
2
CAROLINA BAY CONTRACTORS, LLC
24999
02/02/2026
1,766.84
Account closed
Your account has been charged 23,227.34 and a fee of 24.00. Items are enclosed and will not be
presented again.
RECEIVED FEB 13 2026 - MAIL ROOM

--- page 7 of 8 ---
Midlands desk mail file, week of 02/09/2026
7
From: Office, Kinsler Commercial Builders, Inc. <office@kinslercommercial.com>
To: ar.midlands@falllinebuilderssupply.com
Sent: Wednesday, February 11, 2026 9:40 AM
Subject: W-9 and new remit address
Please send a current W-9 for our 1099 file. Also please confirm your remit address is still PO Box 2290,
Columbia 29202. Our check to the Bluff Road address came back last month, though you did receive the
replacement.
Thanks,
Office Manager

--- page 8 of 8 ---
Midlands desk mail file, week of 02/09/2026
8
From: Accounts Payable, Gills Creek Commercial <ap@gillscreekcommercial.com>
To: ar.midlands@falllinebuilderssupply.com
Sent: Monday, November 3, 2025 3:20 PM
Subject: Dispute - invoice 442305 [reprinted 2/10/26 for file]
We are disputing invoice 442305, dated 10/17/2025, for $18,327.46, Forest Drive Pharmacy. The
hardware shipped in satin brass. The approved submittal calls for US26D. The doors cannot be hung
until this is made right. We will pay when the correct hardware is here. Everything else on our account
will be paid on terms.
Accounts Payable
Gills Creek Commercial, Inc.
```

## midlands\_status\_2026-01-16\_WCarroll.xlsx

[Open the file](inputs/midlands_status_2026-01-16_WCarroll.xlsx) · Excel workbook, 17 KB

**Sheet: Jobs 1-16**

| Midlands job accounts - 1/16/26 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| W. Carroll |   |   |   |   |   |   |
| Job | Customer | Job name | Open balance | Age oldest inv | Status | Last activity |
| 0429-01 | Abbott Creek Builders, LLC | Laurel Office Upfit Ste 12 | 19023.2 | 7 | OK | 2026-01-15 |
| 0429-04 | Abbott Creek Builders, LLC | Dogwood Duplex 17A/B | 13620.8 | 14 | OK | 2026-01-16 |
| 0522-02 | Ballentine Framing Co., Inc. | Willowbrook Apartments Bldg 15 | 5510.94 | 28 | OK | 2025-12-17 |
| 0522-03 | Ballentine Framing Co., Inc. | Foxcroft Warehouse Mezzanine | 17190.1 | 42 | OK | 2026-01-16 |
| 0522-05 | Ballentine Framing Co., Inc. | Dogwood Clinic Reno | 17112.2 | 35 | OK | 2026-01-15 |
| 0703-01 | Bookman Brothers Construction, Inc. | Laurel Dental Suite Upfit | 12896.9 | 7 | OK | 2026-01-09 |
| 0703-04 | Bookman Brothers Construction, Inc. | Redfern Dental Suite Upfit | 8345.81 | 7 | OK | 2026-01-16 |
| 0703-06 | Bookman Brothers Construction, Inc. | Cloverdale Apartments Bldg 20 | 5233.48 | 7 | OK | 2026-01-16 |
| 0839-01 | Carolina Bay Contractors, LLC | Crossvine Warehouse Mezzanine | 2404.95 | 42 | OK | 2026-01-15 |
| 0839-03 | Carolina Bay Contractors, LLC | Granby Garage &amp; ADU | 26539.5 | 28 | OK | 2026-01-16 |
| 0946-02 | Cedar Creek Homebuilders, Inc. | Rivermont Dental Suite Upfit | 11297 | 0 | OK | 2026-01-16 |
| 0946-04 | Cedar Creek Homebuilders, Inc. | Redfern Dental Suite Upfit | 8101.81 | 7 | OK | 2026-01-16 |
| 1125-01 | Congaree Bend Construction, LLC | Millrace Duplex 27A/B | 5830.1 | 14 | OK | 2026-01-05 |
| 1125-04 | Congaree Bend Construction, LLC | Cedar Duplex 25A/B | 23667.2 | 14 | OK | 2026-01-16 |
| 1266-02 | Dutch Fork Design-Build, LLC | Cedar Warehouse Mezzanine | 73263.2 | 42 | OK | 2026-01-15 |
| 1266-03 | Dutch Fork Design-Build, LLC | Sparrow Duplex 16A/B | 10691 | 0 | OK | 2026-01-16 |
| 1266-06 | Dutch Fork Design-Build, LLC | Rivermont Townhomes Bldg 28 | 39472.6 | 35 | OK | 2026-01-13 |
| 1387-01 | Fork &amp; Plane Millworks, Inc. | Millrace Clubhouse | 23915.1 | 28 | OK | 2026-01-16 |
| 1387-04 | Fork &amp; Plane Millworks, Inc. | Arcadia Clubhouse | 24686.8 | 14 | OK | 2026-01-16 |
| 1516-02 | Forest Acres Renovators, LLC | Rivermont Restaurant Remodel | 24851.3 | 7 | OK | 2026-01-16 |
| 1516-03 | Forest Acres Renovators, LLC | Sparrow Dental Suite Upfit | 22832.2 | 14 | OK | 2026-01-16 |
| 1640-08 | Old Shandon Contractors, Inc. | Hampton St Office Reno | 27155.1 | 84 | Lien filed | 2025-11-12 |
| 1643-02 | Gadsden Station Builders, Inc. | Sparrow Clinic Reno | 18926.6 | 14 | OK | 2026-01-16 |
| 1643-06 | Gadsden Station Builders, Inc. | Cedar Residence Lot 23 | 6198.59 | 7 | OK | 2026-01-16 |
| 1786-01 | Hollow Creek Construction, LLC | Palisade Retail Shell 20 | 23980.6 | 21 | OK | 2026-01-15 |
| 1786-03 | Hollow Creek Construction, LLC | Tupelo Duplex 20A/B | 22066.6 | 28 | OK | 2026-01-14 |
| 1838-01 | Jasper Row Homes, LLC | Ironwood Porch &amp; Deck Pkg | 5980.88 | 14 | OK | 2026-01-02 |
| 1838-03 | Jasper Row Homes, LLC | Sparrow Townhomes Bldg 8 | 11789 | 14 | OK | 2026-01-16 |
| 1971-01 | Kinsler Commercial Builders, Inc. | Stillwater Warehouse Mezzanine | 6351.76 | 14 | OK | 2026-01-13 |
| 1971-04 | Kinsler Commercial Builders, Inc. | Cloverdale Clinic Reno | 4582.43 | 14 | OK | 2026-01-02 |
| 1971-05 | Kinsler Commercial Builders, Inc. | Magnolia Warehouse Mezzanine | 3895.41 | 0 | OK | 2026-01-13 |
| 1973-10 | Sandhills Interior Systems, Inc. | Devine St Clinic Upfit | 5974.36 | 0 | OK | 2026-01-13 |
| 1973-11 | Sandhills Interior Systems, Inc. | Ft Jackson Trainee Barracks Bldg 10420 | 142655 | 112 | Past due | 2025-11-20 |
| 2148-01 | Lower Richland Contracting, Inc. | Magnolia Farm Shop Bldg | 28468.5 | 35 | OK | 2026-01-16 |
| 2148-04 | Lower Richland Contracting, Inc. | Granby Self Storage Bldg 28 | 12379.8 | 21 | OK | 2026-01-15 |
| 2148-06 | Lower Richland Contracting, Inc. | Cedar Warehouse Mezzanine | 26719.6 | 35 | OK | 2026-01-16 |
| 2265-07 | Quinby Commercial Contractors, LLC | Vista Lofts Adaptive Reuse | 118467 | 105 | Past due | 2026-01-08 |
| 2295-01 | Mill Village Restoration, LLC | Stillwater Warehouse Mezzanine | 37449.5 | 42 | OK | 2026-01-09 |
| 2295-04 | Mill Village Restoration, LLC | Dogwood Duplex 17A/B | 23403.5 | 35 | OK | 2026-01-16 |
| 2295-05 | Mill Village Restoration, LLC | Sycamore Self Storage Bldg 5 | 19605.3 | 42 | OK | 2026-01-12 |
| 2354-01 | Nine Oaks Custom Homes, LLC | Granby Dental Suite Upfit | 17018.5 | 28 | OK | 2026-01-09 |
| 2354-04 | Nine Oaks Custom Homes, LLC | Oakhaven Garage &amp; ADU | 20929.8 | 28 | OK | 2026-01-15 |
| 2399-02 | Palmetto Span Builders, Inc. | Laurel Townhomes Bldg 23 | 5477.08 | 28 | OK | 2025-12-31 |
| 2399-03 | Palmetto Span Builders, Inc. | Crossvine Clubhouse | 22240 | 21 | OK | 2026-01-16 |
| 2537-03 | Pelion Crossroads Builders, LLC | Swansea Farm &amp; Feed Store | 48933.3 | 140 | Lien filed | 2025-09-30 |
| 2544-02 | Pinewood Lake Construction, LLC | Magnolia Daycare Addition | 938.76 | 7 | OK | 2026-01-06 |
| 2544-04 | Pinewood Lake Construction, LLC | Stillwater Restaurant Remodel | 17211.3 | 14 | OK | 2026-01-16 |
| 2643-01 | Rocky Ford General Contractors, Inc. | Redfern Clinic Reno | 8160 | 35 | OK | 2025-12-19 |
| 2643-03 | Rocky Ford General Contractors, Inc. | Bluestem Dental Suite Upfit | 20531.2 | 35 | OK | 2026-01-16 |
| 2643-05 | Rocky Ford General Contractors, Inc. | Crossvine Garage &amp; ADU | 6277.46 | 14 | OK | 2026-01-02 |
| 2821-02 | Seven Pines Exteriors, LLC | Kingfisher Dental Suite Upfit | 4104.89 | 7 | OK | 2026-01-09 |
| 2821-04 | Seven Pines Exteriors, LLC | Olympia Dental Suite Upfit | 1749.68 | 7 | OK | 2026-01-09 |
| 2892-02 | Spring Valley Interiors, Inc. | Granby Apartments Bldg 21 | 10402.4 | 7 | OK | 2026-01-16 |
| 2892-04 | Spring Valley Interiors, Inc. | Laurel Clinic Reno | 8354.15 | 14 | OK | 2026-01-15 |
| 2892-06 | Spring Valley Interiors, Inc. | Longleaf Residence Lot 8 | 15827.9 | 7 | OK | 2026-01-14 |
| 2918-03 | Edisto Bluff Homes, LLC | Santee Cottages 5-8 | 61385.2 | 70 | Slow | 2025-12-02 |
| 2968-01 | Batesburg Building Group, LLC | Hawthorne Fitness Center Upfit | 16039 | 56 | Slow | 2026-01-15 |

… (47 more rows in the original file)

**Sheet: Lien watch**

| Lien watch - over \$10K only, +90 from last activity |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job | Customer | Job name | Open | Last activity | Lien by (+90) | Note |
| 0522-03 | Ballentine Framing Co., Inc. | Foxcroft Warehouse Mezzanine | 17190.1 | 2026-01-16 | 2026-04-16 |   |
| 1266-02 | Dutch Fork Design-Build, LLC | Cedar Warehouse Mezzanine | 73263.2 | 2026-01-15 | 2026-04-15 |   |
| 1640-08 | Old Shandon Contractors, Inc. | Hampton St Office Reno | 27155.1 | 2025-11-12 | secured |   |
| 1973-11 | Sandhills Interior Systems, Inc. | Ft Jackson Trainee Barracks Bldg 10420 | 142655 | 2025-11-20 | 2026-02-18 | Bldg 10420, lien |
| 2265-07 | Quinby Commercial Contractors, LLC | Vista Lofts Adaptive Reuse | 118467 | 2026-01-08 | 2026-04-08 | plenty of time |
| 2295-01 | Mill Village Restoration, LLC | Stillwater Warehouse Mezzanine | 37449.5 | 2026-01-09 | 2026-04-09 |   |
| 2295-05 | Mill Village Restoration, LLC | Sycamore Self Storage Bldg 5 | 19605.3 | 2026-01-12 | 2026-04-12 |   |
| 2537-03 | Pelion Crossroads Builders, LLC | Swansea Farm &amp; Feed Store | 48933.3 | 2025-09-30 | secured |   |
| 2918-03 | Edisto Bluff Homes, LLC | Santee Cottages 5-8 | 61385.2 | 2025-12-02 | 2026-03-02 |   |
| 2968-01 | Batesburg Building Group, LLC | Hawthorne Fitness Center Upfit | 16039 | 2026-01-15 | 2026-04-15 |   |
| 2968-02 | Batesburg Building Group, LLC | Oakhaven Retail Shell 23 | 26656.2 | 2026-01-15 | 2026-04-15 |   |
| 2968-04 | Batesburg Building Group, LLC | Wrenfield Residence Lot 19 | 18244.1 | 2025-12-09 | 2026-03-09 |   |
| 3127-04 | Little River Builders, Inc. | Prosperity Veterinary Hospital | 72604.1 | 2025-11-26 | 2026-02-24 | Prep wk of 2/16 |
| 3152-02 | Denny Terrace Contractors, LLC | Rivermont Daycare Addition | 17371.8 | 2026-01-16 | 2026-04-16 |   |
| 3152-04 | Denny Terrace Contractors, LLC | Cedar Clinic Reno | 33871.7 | 2026-01-13 | 2026-04-13 |   |
| 3152-05 | Denny Terrace Contractors, LLC | Palisade Office Upfit Ste 22 | 16902.3 | 2025-10-14 | 2026-01-12 |   |
| 3306-04 | Wateree Ridge Builders, Inc. | Camden Townhomes Ph 1 | 71436.5 | 2025-10-21 | 2026-01-19 |   |
| 3306-06 | Wateree Ridge Builders, Inc. | Elgin Retail Strip | 64214.6 | 2025-12-04 | 2026-03-04 |   |
| 3336-02 | Fairwold Construction, Inc. | Willowbrook Duplex 24A/B | 23094.4 | 2026-01-12 | 2026-04-12 |   |
| 3336-05 | Fairwold Construction, Inc. | Stillwater Apartments Bldg 21 | 38447.2 | 2025-09-23 | 2025-12-22 |   |
| 3499-01 | Horrell Hill Homes, LLC | Longleaf Warehouse Mezzanine | 25731.8 | 2025-12-12 | 2026-03-12 |   |
| 3499-04 | Horrell Hill Homes, LLC | Tupelo Dental Suite Upfit | 12590.4 | 2025-12-16 | 2026-03-16 |   |
| 3568-01 | Kingville Roofing &amp; Siding, Inc. | Harvest Garage &amp; ADU | 51141.6 | 2026-01-09 | 2026-04-09 |   |
| 3568-02 | Kingville Roofing &amp; Siding, Inc. | Wrenfield Warehouse Mezzanine | 47785.8 | 2026-01-09 | 2026-04-09 |   |
| 3568-04 | Kingville Roofing &amp; Siding, Inc. | Crossvine Warehouse Mezzanine | 27406.9 | 2025-12-19 | 2026-03-19 |   |
| 3645-05 | Black Elm General Contractors, Inc. | Sunset Blvd Brewpub | 64280.6 | 2025-07-24 | secured |   |
| 3679-01 | Sandy Run Contracting, LLC | Hawthorne Warehouse Mezzanine | 34280.8 | 2026-01-16 | 2026-04-16 |   |
| 3679-02 | Sandy Run Contracting, LLC | Arcadia Bank Branch Reno | 45663 | 2026-01-09 | 2026-04-09 |   |
| 3679-04 | Sandy Run Contracting, LLC | Oakhaven Office Upfit Ste 11 | 15118 | 2025-12-22 | 2026-03-22 |   |
| 3818-02 | Tavern Creek Builders, LLC | Redfern Restaurant Remodel | 32563.5 | 2026-01-14 | 2026-04-14 |   |
| 3818-05 | Tavern Creek Builders, LLC | Stillwater Church Fellowship Hall | 12066.7 | 2025-10-28 | 2026-01-26 |   |
| 3881-01 | Wagener Road Construction, Inc. | Pinckney Dental Suite Upfit | 18838.5 | 2026-01-16 | 2026-04-16 |   |
| 3881-02 | Wagener Road Construction, Inc. | Foxcroft Fitness Center Upfit | 16219.9 | 2026-01-12 | 2026-04-12 |   |
| 3881-04 | Wagener Road Construction, Inc. | Palisade Warehouse Mezzanine | 41230.8 | 2025-12-30 | 2026-03-30 |   |
| 3884-05 | Stonebriar Custom Builders, Inc. | Residence - Lot 14 Heron Point | 131246 | 2025-11-21 | 2026-02-19 |   |
| 4066-01 | Cardinal Row Development Partners, LLC | Cottontown Row Homes | 52739.7 | 2025-11-25 | 2026-02-23 | to Judith 1/19 |
| 4417-03 | Broad Rapids Construction Co. | Cayce Flex Warehouse Bldg B | 168413 | 2025-08-20 | secured | of record 10/30/25 |
| 4752-02 | Twelve Mile Contracting, LLC | Gilbert Storage Units Ph 2 | 55327.6 | 2025-10-22 | 2026-01-20 |   |
| 4752-05 | Twelve Mile Contracting, LLC | Red Bank Daycare | 88168.7 | 2025-11-21 | 2026-02-19 |   |
| 4981-02 | Crane Creek Construction, LLC | Winnsboro Auto Parts Addition | 23617.9 | 2025-07-18 | secured |   |
| 5190-02 | HRC Builders | Lake Murray Dental &amp; Ortho | 87318.4 | 2025-11-26 | 2026-02-24 | watch |
| 5190-04 | HRC Builders | Blythewood Medical Office Shell | 52537.7 | 2026-01-15 | 2026-04-15 |   |
| 5266-04 | Gills Creek Commercial, Inc. | Forest Drive Pharmacy | 22138.9 | 2026-01-15 | 2026-04-15 |   |
| 5533-06 | Pine Belt Renovation Group, LLC | Shandon Duplex Conversion | 31242.2 | 2025-12-05 | 2026-03-05 |   |
| 5874-02 | Monticello Road Remodeling, LLC | Earlewood Triplex Rehab | 21460.5 | 2025-12-18 | 2026-03-18 |   |
| 6021-01 | Ashdown Government Services, LLC | Ft Jackson Dining Facility Roof &amp; Ext Repair | 66118.4 | 2025-10-29 | 2026-01-27 | expired - write off? |

**Sheet: Notes 1-16**

| Note | Maker | Last pmt | Status |
|---|---|---|---|
| TN-20-011 | Abbott Creek Builders, LLC | 2026-01-05 | OK |
| TN-21-003 | Cedar Creek Homebuilders, Inc. | 2025-12-30 | OK |
| TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2026-01-08 | OK |
| TN-21-014 | Gadsden Station Builders, Inc. | 2025-12-29 | OK |
| TN-22-002 | Hollow Creek Construction, LLC | 2026-01-07 | OK |
| TN-22-007 | Fairwold Construction, Inc. | 2025-09-08 | Late |
| TN-22-010 | Kinsler Commercial Builders, Inc. | 2025-12-19 | OK |
| TN-23-001 | Bookman Brothers Construction, Inc. | 2026-01-07 | OK |
| TN-23-004 | Mill Village Restoration, LLC | 2026-01-08 | OK |
| TN-23-009 | HRC Builders | 2026-01-06 | OK |
| TN-23-012 | Palmetto Span Builders, Inc. | 2026-01-08 | OK |
| TN-23-015 | Rocky Ford General Contractors, Inc. | 2026-01-02 | OK |
| TN-24-002 | Twelve Mile Contracting, LLC | 2026-01-06 | OK |
| TN-24-004 | Dutch Fork Design-Build, LLC | 2026-01-05 | OK |
| TN-24-005 | Gills Creek Commercial, Inc. | 2025-12-30 | OK |
| TN-24-008 | Carolina Bay Contractors, LLC | 2025-12-29 | OK |
| TN-24-011 | Forest Acres Renovators, LLC | 2026-01-07 | OK |
| TN-24-013 | Ballentine Framing Co., Inc. | 2025-12-29 | OK |
| TN-24-016 | Batesburg Building Group, LLC | 2025-12-29 | OK |
| TN-25-001 | Jasper Row Homes, LLC | 2026-01-05 | OK |
| TN-25-003 | Lower Richland Contracting, Inc. | 2025-12-01 | Late |
| TN-25-006 | Wagener Road Construction, Inc. | 2026-01-06 | OK |
| TN-25-008 | Seven Pines Exteriors, LLC | 2025-12-15 | OK |
| TN-25-010 | Pinewood Lake Construction, LLC | 2025-12-29 | OK |

## trade\_notes\_2026-02-13.xlsx

[Open the file](inputs/trade_notes_2026-02-13.xlsx) · Excel workbook, 26 KB

**Sheet: Register**

| Trade Notes Receivable - Midlands Desk |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As of 02/13/2026. System flag reads PAST DUE when no payment has posted in the last 35 days. Late charges are carried on a separate ledger. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Note No | Cust No | Maker | Note date | Original principal | Rate | Term (mos) | Monthly instalment (per note) | First instalment due | Maturity | Final instalment / balloon if not level | Collateral | Purpose | Principal balance 02/13/26 | Last payment posted | System flag |
| TN-20-011 | 100429 | Abbott Creek Builders, LLC | 2020-06-11 | 165000 | 0.0675 | 84 | 2470.18 | 2020-08-01 | 2027-07-01 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 39940.4 | 2026-01-28 | CURRENT |
| TN-21-003 | 100946 | Cedar Creek Homebuilders, Inc. | 2021-03-05 | 240000 | 0.07 | 84 | 3622.24 | 2021-04-01 | 2028-03-01 |   | Equipment (CNC panel saw, forklift, box trucks x3) | Equipment &amp; yard purchase | 84035.4 | 2026-02-02 | CURRENT |
| TN-21-006 | 101387 | Fork &amp; Plane Millworks, Inc. | 2021-03-22 | 186500 | 0.07 | 84 | 2814.78 | 2021-05-01 | 2028-04-01 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 67722.4 | 2026-02-03 | CURRENT |
| TN-21-014 | 101643 | Gadsden Station Builders, Inc. | 2021-09-17 | 58000 | 0.0725 | 60 | 1155.32 | 2021-11-01 | 2026-10-01 |   | Unsecured | Conversion of past-due open account | 8996.46 | 2026-02-09 | CURRENT |
| TN-22-002 | 101786 | Hollow Creek Construction, LLC | 2022-02-08 | 92000 | 0.065 | 60 | 1800.09 | 2022-04-01 | 2027-03-01 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 22537.1 | 2026-01-29 | CURRENT |
| TN-22-007 | 103336 | Fairwold Construction, Inc. | 2022-08-16 | 74500 | 0.08 | 60 | 1510.59 | 2022-10-01 | 2027-09-01 |   | Equipment | Conversion of past-due open account | 34528.3 | 2025-09-08 | PAST DUE |
| TN-22-010 | 101971 | Kinsler Commercial Builders, Inc. | 2022-10-20 | 118000 | 0.0775 | 60 | 2378.52 | 2022-12-15 | 2027-11-15 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 48634.1 | 2026-01-19 | CURRENT |
| TN-23-001 | 100703 | Bookman Brothers Construction, Inc. | 2023-01-12 | 47500 | 0.085 | 48 | 1170.79 | 2023-03-01 | 2027-02-01 |   | Unsecured | Conversion of past-due open account | 13423.7 | 2026-02-02 | CURRENT |
| TN-23-004 | 102295 | Mill Village Restoration, LLC | 2023-02-14 | 205000 | 0.085 | 36 | 3246.48 | 2023-04-01 | 2026-03-01 | 134959 | Inventory, equipment &amp; accounts | Conversion of past-due open account | 134009 | 2026-02-09 | CURRENT |
| TN-23-009 | 105190 | HRC Builders | 2023-07-19 | 96000 | 0.0875 | 60 | 1981.17 | 2023-09-01 | 2028-08-01 |   | Equipment &amp; inventory | Conversion of past-due open account | 53210.5 | 2026-02-02 | CURRENT |
| TN-23-012 | 102399 | Palmetto Span Builders, Inc. | 2023-09-07 | 83000 | 0.0875 | 60 | 1712.89 | 2023-11-01 | 2028-10-01 |   | Equipment | Conversion of past-due open account | 50506.1 | 2026-02-03 | CURRENT |
| TN-23-015 | 102643 | Rocky Ford General Contractors, Inc. | 2023-11-15 | 39000 | 0.0875 | 48 | 965.89 | 2024-01-05 | 2027-12-05 |   | Unsecured | Conversion of past-due open account | 20533.2 | 2026-01-02 | PAST DUE |
| TN-24-002 | 104752 | Twelve Mile Contracting, LLC | 2024-01-25 | 67500 | 0.09 | 48 | 1679.74 | 2024-03-01 | 2028-02-01 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 36768.1 | 2026-02-06 | CURRENT |
| TN-24-004 | 101266 | Dutch Fork Design-Build, LLC | 2024-03-14 | 128000 | 0.0875 | 60 | 2641.57 | 2024-05-01 | 2029-04-01 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 87396.6 | 2026-02-05 | CURRENT |
| TN-24-005 | 105266 | Gills Creek Commercial, Inc. | 2024-04-10 | 54000 | 0.09 | 48 | 1343.79 | 2024-06-01 | 2028-05-01 |   | Equipment | Conversion of past-due open account | 32734.2 | 2026-02-02 | CURRENT |
| TN-24-008 | 100839 | Carolina Bay Contractors, LLC | 2024-06-06 | 71000 | 0.09 | 48 | 1766.84 | 2024-08-01 | 2028-07-01 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 45895.2 | 2026-02-02 | CURRENT |
| TN-24-011 | 101516 | Forest Acres Renovators, LLC | 2024-08-13 | 88000 | 0.0875 | 60 | 1816.08 | 2024-10-01 | 2029-09-01 |   | Equipment | Conversion of past-due open account | 66826.8 | 2026-02-06 | CURRENT |
| TN-24-013 | 100522 | Ballentine Framing Co., Inc. | 2024-10-03 | 36000 | 0.0875 | 36 | 1140.61 | 2024-12-01 | 2027-11-01 |   | Unsecured | Conversion of past-due open account | 22134.3 | 2026-01-30 | CURRENT |
| TN-24-016 | 102968 | Batesburg Building Group, LLC | 2024-11-12 | 44000 | 0.09 | 48 | 1094.94 | 2025-01-01 | 2028-12-01 |   | Equipment | Conversion of past-due open account | 32752.8 | 2026-02-09 | CURRENT |
| TN-25-001 | 101838 | Jasper Row Homes, LLC | 2025-01-16 | 62500 | 0.0875 | 48 | 1547.91 | 2025-03-01 | 2029-05-01 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 53601.4 | 2026-01-28 | CURRENT |
| TN-25-003 | 102148 | Lower Richland Contracting, Inc. | 2025-03-11 | 51000 | 0.0875 | 36 | 1615.86 | 2025-05-01 | 2028-04-01 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 34829.4 | 2025-12-01 | PAST DUE |
| TN-25-006 | 103881 | Wagener Road Construction, Inc. | 2025-05-20 | 33500 | 0.09 | 36 | 1065.29 | 2025-07-01 | 2028-06-01 |   | Unsecured | Conversion of past-due open account | 26814.1 | 2026-02-05 | CURRENT |
| TN-25-008 | 102821 | Seven Pines Exteriors, LLC | 2025-07-15 | 79000 | 0.085 | 60 | 1620.81 | 2025-09-15 | 2030-08-15 |   | Inventory, equipment &amp; accounts | Conversion of past-due open account | 73618.2 | 2026-01-19 | CURRENT |
| TN-25-010 | 102544 | Pinewood Lake Construction, LLC | 2025-09-09 | 29500 | 0.085 | 36 | 931.24 | 2025-11-01 | 2028-10-01 |   | Unsecured | Conversion of past-due open account | 27511.3 | 2025-12-29 | PAST DUE |

**Sheet: Payment history**

| Date posted | Note No | Maker | Amount |
|---|---|---|---|
| 2020-08-03 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2020-09-02 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2020-09-30 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2020-11-02 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2020-11-30 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2020-12-29 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-02-01 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-03-04 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-04-05 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-04-05 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2021-05-03 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2021-05-06 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-05-06 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2021-05-31 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-05-31 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2021-06-07 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2021-06-28 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2021-06-29 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-07-05 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2021-07-30 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2021-08-02 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2021-08-05 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-08-30 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2021-08-31 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2021-09-07 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-09-29 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2021-10-06 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2021-10-07 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-10-28 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2021-11-01 | TN-21-014 | Gadsden Station Builders, Inc. | 1155.32 |
| 2021-11-04 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2021-11-05 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-11-29 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2021-11-29 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2021-12-03 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2021-12-07 | TN-21-014 | Gadsden Station Builders, Inc. | 1155.32 |
| 2021-12-31 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2022-01-03 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2022-01-03 | TN-21-014 | Gadsden Station Builders, Inc. | 1155.32 |
| 2022-01-10 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2022-01-28 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2022-01-31 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2022-02-01 | TN-21-014 | Gadsden Station Builders, Inc. | 1155.32 |
| 2022-02-07 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2022-03-01 | TN-21-014 | Gadsden Station Builders, Inc. | 1155.32 |
| 2022-03-03 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2022-03-04 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2022-03-07 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2022-03-28 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2022-03-29 | TN-21-014 | Gadsden Station Builders, Inc. | 1155.32 |
| 2022-03-30 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2022-04-04 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2022-04-08 | TN-22-002 | Hollow Creek Construction, LLC | 1800.09 |
| 2022-04-27 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |
| 2022-04-29 | TN-22-002 | Hollow Creek Construction, LLC | 1800.09 |
| 2022-05-02 | TN-20-011 | Abbott Creek Builders, LLC | 2470.18 |
| 2022-05-05 | TN-21-014 | Gadsden Station Builders, Inc. | 1155.32 |
| 2022-05-06 | TN-21-006 | Fork &amp; Plane Millworks, Inc. | 2814.78 |
| 2022-05-30 | TN-21-003 | Cedar Creek Homebuilders, Inc. | 3622.24 |

… (617 more rows in the original file)

**Sheet: Modifications**

| Note No | Maker | Agreement date | Effective | Terms |
|---|---|---|---|---|
| TN-24-011 | Forest Acres Renovators, LLC | 2025-06-18 | 2025-07-01 | Rate/term reset. Monthly instalment increased from 1,816.08 to 2,147.28 beginning with the 7/1/2025 instalment. All other terms unchanged. |
| TN-25-001 | Jasper Row Homes, LLC | 2025-09-22 | 2025-10-01 | Instalments due 10/1, 11/1 and 12/1/2025 deferred to the end of the note. Regular instalments resume 1/1/2026. Maturity extended three months. |
