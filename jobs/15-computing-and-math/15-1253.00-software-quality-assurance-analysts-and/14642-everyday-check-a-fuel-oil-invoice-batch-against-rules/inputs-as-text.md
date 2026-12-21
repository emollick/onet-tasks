# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BulkLedger\_8.4\_Invoice\_Rules\_v1.3.docx

[Open the file](inputs/BulkLedger_8.4_Invoice_Rules_v1.3.docx) · Word document, 40 KB

Delivery invoices and credit memos: pricing, charges, tax, terms and the printed form

| **Version** | **Date**   | **Author** | **Change**                                     |
|-------------|------------|------------|------------------------------------------------|
| 1.0         | 09/02/2026 | M. Wallace | First issue for 8.4                            |
| 1.1         | 10/06/2026 | M. Wallace | Posting date added to tickets (BL-3307)        |
| 1.2         | 10/27/2026 | M. Wallace | Form INV-14 print rules added, section 7       |
| 1.3         | 11/18/2026 | M. Wallace | Message texts approved by H. Vargas, section 8 |

Names in capitals, such as SDF_GALLONS, are dealer settings. Each dealer sets its own values.

#### 1. Tickets and batch order

| **Rule** | **Requirement**                                                                                                       |
|----------|-----------------------------------------------------------------------------------------------------------------------|
| R-101    | The batch invoices every ticket with status OK, one invoice per ticket. Tickets with status VOID or HOLD are skipped. |
| R-102    | Tickets are processed in delivery date order, then ticket number order. Invoice numbers are assigned in that order.   |
| R-103    | Ticket type DL (delivery) makes an invoice, type IN. Ticket type CR (credit) makes a credit memo, type CM.            |

#### 2. Fuel price

| **Rule** | **Requirement**                                                                                                                                                                                                                                                                                                                                |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-201    | The posted price is the price for the product in effect on the delivery date. A price takes effect at the start of its effective date and stays in effect until the next one. POST_DATE is kept for audit and plays no part in pricing.                                                                                                        |
| R-202    | DPP (daily posted price). Unit price = posted price, less the volume discount, less the group discount where it applies.                                                                                                                                                                                                                       |
| R-203    | Volume discount (VOL_TIERS) applies to all gallons on the ticket once the ticket reaches the tier. A ticket of exactly the tier gallons gets the discount. DPP only.                                                                                                                                                                           |
| R-204    | Group discount (GRP_DISC) applies to residential accounts flagged Y. DPP only.                                                                                                                                                                                                                                                                 |
| R-205    | FIX (fixed price). Gallons are billed at the contract price until the open contract gallons run out. Each ticket reduces the open gallons before the next ticket for that account is priced, including tickets in the same batch. Gallons over the contract are billed on a second line at the posted price, with no volume or group discount. |
| R-206    | CAP (price cap). Unit price = the cap price or the posted price, whichever is lower. No gallon limit.                                                                                                                                                                                                                                          |
| R-207    | A contract covers deliveries up to and including its end date. A delivery after that date is billed as DPP in every respect.                                                                                                                                                                                                                   |
| R-208    | Credit memos use the unit price from the original invoice (CR_PRICE) and negative gallons. No SDF, AHD or PRM.                                                                                                                                                                                                                                 |

#### 3. Charges

| **Rule** | **Requirement**                                                                                                                                               |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-301    | SDF, small delivery charge. Applies to will-call deliveries (DELIV_MODE = WILL) of less than SDF_GALLONS. Does not apply to automatic deliveries of any size. |
| R-302    | AHD, after-hours delivery charge. Applies when the ticket is flagged AFTER_HRS = Y. SDF is not charged on the same ticket.                                    |
| R-303    | PRM, prime and restart charge. Applies when the ticket is flagged PRIME = Y.                                                                                  |

#### 4. Sales tax

| **Rule** | **Requirement**                                                                                                                 |
|----------|---------------------------------------------------------------------------------------------------------------------------------|
| R-401    | Residential accounts are not taxed.                                                                                             |
| R-402    | Commercial accounts are taxed at SALES_TAX unless an exemption certificate is on file and has not expired on the delivery date. |
| R-403    | The taxable amount is the full invoice before tax: all fuel lines plus SDF, AHD and PRM.                                        |
| R-404    | Tax on a credit memo follows the same rules and is negative.                                                                    |

#### 5. Rounding

| **Rule** | **Requirement**                                                                                                                                                  |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-501    | Unit prices carry three decimals and gallons one. Each fuel line is rounded to the cent, then tax is rounded to the cent. Half a cent rounds up, away from zero. |

#### 6. Terms and prompt pay

| **Rule** | **Requirement**                                                                                                                                                                                                   |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| R-601    | Due date = invoice date plus 30 days (N30), plus 10 days (N10) or the invoice date itself (COD). Budget plan invoices and credit memos have no due date.                                                          |
| R-602    | Prompt-pay offer: residential accounts priced as DPP, terms N30, not on the budget plan. Pay-by date = invoice date plus PROMPT_PAY_DAYS. Prompt-pay amount = invoice total less PROMPT_PAY_DISC for each gallon. |

#### 7. Printed invoice, form INV-14

The form prints from the export and must agree with it. One page per invoice.

| **Rule** | **Requirement**                                                                                                                                                                                  |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P-701    | Heading reads INVOICE for type IN and CREDIT MEMO for type CM.                                                                                                                                   |
| P-702    | Account name, then the full service address. SERVICE_ADDR can hold up to 60 characters; long addresses wrap to a second line.                                                                    |
| P-703    | Ticket number, delivery date and price plan. Credit memos also show the original invoice number.                                                                                                 |
| P-704    | Each fuel line shows product, gallons, price per gallon and amount. SDF, AHD, PRM and tax each print on their own line, and only when not zero.                                                  |
| P-705    | Due date prints as MM/DD/YYYY beside the total and on the payment stub.                                                                                                                          |
| P-706    | Negative gallons and amounts print in parentheses, for example (25.0) and (96.73).                                                                                                               |
| P-707    | Payment stub: AMOUNT DUE and the invoice total. Budget plan accounts show BUDGET PLAN - DO NOT PAY instead. Credit memos show CREDIT TO YOUR ACCOUNT - DO NOT PAY and the amount in parentheses. |
| P-708    | Messages print in code order, with the exact wording in section 8.                                                                                                                               |

#### 8. Messages

| **Code** | **Prints on**                          | **Approved wording**                                                                                                            |
|----------|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| M1       | Invoices with a prompt-pay offer       | Pay \${pp_amount} by {pp_date} and save 10 cents per gallon.                                                                    |
| M2       | FIX invoices within the contract dates | Your price is fixed at \${price} per gallon through {end_date}, up to your contract gallons.                                    |
| M3       | CAP invoices within the contract dates | Your price will not go above \${price} per gallon through {end_date}. When our posted price is lower, you pay the posted price. |
| M4       | Invoices where the contract has ended  | Your price agreement ended on {end_date}. Call the office about current plans.                                                  |
| M5       | Invoices for budget plan accounts      | BUDGET PLAN - THIS IS NOT A BILL. Please pay your regular monthly budget amount.                                                |
| M6       | Invoices for K-1 kerosene              | Use K-1 kerosene only in equipment rated for kerosene.                                                                          |
| M7       | All invoices and credit memos          | No heat? Call 203-555-0144 any time, day or night.                                                                              |

M1 to M6 do not print on credit memos.

#### Appendix A. Invoice export layout

| **Field**                        | **Content**                                                               |
|----------------------------------|---------------------------------------------------------------------------|
| invoice_no, inv_type, inv_date   | Invoice number, IN or CM, invoice date                                    |
| acct_no, ticket_no, orig_invoice | Account, ticket, original invoice (CM only)                               |
| deliv_date, product, price_plan  | From the ticket and account. price_plan is the plan on the account record |
| gallons                          | Ticket gallons                                                            |
| gal_1, unit_price_1, ext_1       | First fuel line. Unit price is net of discounts                           |
| gal_2, unit_price_2, ext_2       | Second fuel line, over-contract gallons only                              |
| sdf, ahd, prm                    | Charges                                                                   |
| sales_tax, total                 | Tax and invoice total                                                     |
| terms, due_date                  | Terms code and due date                                                   |
| pp_date, pp_amount               | Prompt-pay date and amount, where offered                                 |
| msg_codes                        | Message codes to print                                                    |

## dealer014\_test\_data.xlsx

[Open the file](inputs/dealer014_test_data.xlsx) · Excel workbook, 16 KB

**Sheet: Settings**

| SETTING | VALUE | UNIT | DESCRIPTION |
|---|---|---|---|
| SDF\_GALLONS | 100 | gal | Small delivery charge threshold |
| SDF\_AMOUNT | 35 | \$ | Small delivery charge |
| AHD\_AMOUNT | 125 | \$ | After-hours delivery charge |
| PRM\_AMOUNT | 49 | \$ | Prime and restart charge |
| VOL\_TIERS | 150.0:0.030; 250.0:0.060; 500.0:0.100 | gal:\$/gal | Volume discount, from this many gallons |
| GRP\_DISC | 0.05 | \$/gal | Group discount (senior, veteran, first responder) |
| PROMPT\_PAY\_DISC | 0.1 | \$/gal | Prompt-pay discount |
| PROMPT\_PAY\_DAYS | 10 | days | Days after invoice date |
| SALES\_TAX | 0.0635 | rate | CT sales and use tax |

**Sheet: Posted\_Prices**

| EFF\_DATE | PRODUCT | POSTED\_PRICE |
|---|---|---|
| 2026-11-30 | ULS | 3.899 |
| 2026-11-30 | B20 | 4.029 |
| 2026-11-30 | K1 | 4.849 |
| 2026-12-02 | ULS | 3.869 |
| 2026-12-02 | B20 | 3.999 |
| 2026-12-02 | K1 | 4.829 |
| 2026-12-04 | ULS | 3.829 |
| 2026-12-04 | B20 | 3.959 |
| 2026-12-04 | K1 | 4.799 |
| 2026-12-07 | ULS | 3.879 |
| 2026-12-07 | B20 | 4.009 |
| 2026-12-07 | K1 | 4.829 |
| 2026-12-09 | ULS | 3.949 |
| 2026-12-09 | B20 | 4.079 |
| 2026-12-09 | K1 | 4.879 |

**Sheet: Accounts**

| ACCT\_NO | NAME | CLASS | PRICE\_PLAN | DELIV\_MODE | GRP\_DISC | BUDGET | TERMS | PRODUCT | SERVICE\_ADDR | CITY | STATE | ZIP | TAX\_CERT\_EXP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10402 | TEST RES 01 | RES | DPP | AUTO | N | N | N30 | ULS | 118 Wilcox Street | Bridgeport | CT | 06605 |   |
| 10405 | TEST RES 02 | RES | DPP | WILL | N | N | N30 | ULS | 2217 Madison Avenue | Bridgeport | CT | 06606 |   |
| 10409 | TEST RES 03 | RES | DPP | WILL | Y | N | N30 | ULS | 46 Hillside Avenue | Bridgeport | CT | 06604 |   |
| 10411 | TEST RES 04 | RES | DPP | AUTO | Y | N | N30 | ULS | 905 Huntington Turnpike | Bridgeport | CT | 06610 |   |
| 10416 | TEST RES 05 | RES | DPP | WILL | N | N | COD | ULS | 77 Alice Street | Bridgeport | CT | 06606 |   |
| 10418 | TEST RES 06 | RES | DPP | WILL | N | N | N30 | ULS | 1290 Stratford Avenue, Rear House, 2nd Floor | Bridgeport | CT | 06607 |   |
| 10423 | TEST RES 07 | RES | DPP | AUTO | N | Y | N30 | ULS | 34 Strawberry Hill Road | Trumbull | CT | 06611 |   |
| 10427 | TEST RES 08 | RES | DPP | WILL | N | N | N30 | ULS | 610 Success Avenue | Stratford | CT | 06614 |   |
| 10430 | TEST RES 09 | RES | DPP | AUTO | N | N | N30 | B20 | 15 Mill Hill Terrace | Fairfield | CT | 06824 |   |
| 10433 | TEST RES 10 | RES | DPP | WILL | Y | N | N30 | ULS | 282 Nichols Avenue | Stratford | CT | 06614 |   |
| 10438 | TEST RES 11 | RES | DPP | WILL | N | N | N30 | K1 | Lot 22, 1500 Barnum Avenue Cutoff | Stratford | CT | 06614 |   |
| 10440 | TEST RES 12 | RES | DPP | WILL | N | N | N30 | K1 | Lot 9, Beardsley Park MHP | Bridgeport | CT | 06610 |   |
| 10444 | TEST RES 13 | RES | DPP | AUTO | N | Y | N30 | ULS | 71 Whitney Avenue | Trumbull | CT | 06611 |   |
| 10447 | TEST RES 14 | RES | DPP | AUTO | N | N | N30 | ULS | 3 Coram Road | Shelton | CT | 06484 |   |
| 10452 | TEST RES 15 | RES | DPP | WILL | N | N | COD | ULS | 540 Noble Avenue | Bridgeport | CT | 06608 |   |
| 10455 | TEST RES 16 | RES | DPP | AUTO | N | N | N30 | B20 | 88 Unquowa Road | Fairfield | CT | 06824 |   |
| 10459 | TEST RES 17 | RES | DPP | WILL | N | N | N30 | ULS | 1934 Park Avenue | Bridgeport | CT | 06604 |   |
| 10462 | TEST RES 18 | RES | DPP | AUTO | Y | N | N30 | ULS | 27 Judson Place | Bridgeport | CT | 06610 |   |
| 10501 | TEST RES FIX 01 | RES | FIX | AUTO | N | N | N30 | ULS | 410 Capitol Avenue | Bridgeport | CT | 06606 |   |
| 10504 | TEST RES FIX 02 | RES | FIX | AUTO | N | Y | N30 | ULS | 62 Daniels Farm Road | Trumbull | CT | 06611 |   |
| 10507 | TEST RES FIX 03 | RES | FIX | AUTO | N | N | N30 | ULS | 19 Longbrook Avenue | Stratford | CT | 06614 |   |
| 10510 | TEST RES FIX 04 | RES | FIX | WILL | Y | N | N30 | ULS | 733 Brooklawn Avenue | Bridgeport | CT | 06604 |   |
| 10513 | TEST RES FIX 05 | RES | FIX | AUTO | N | Y | N30 | ULS | 8 Booth Hill Road | Shelton | CT | 06484 |   |
| 10517 | TEST RES FIX 06 | RES | FIX | AUTO | N | N | N30 | ULS | 2600 Park Avenue, Building 4, Unit 12B | Bridgeport | CT | 06604 |   |
| 10520 | TEST RES FIX 07 | RES | FIX | AUTO | N | N | N30 | B20 | 151 Knapps Highway | Fairfield | CT | 06825 |   |
| 10524 | TEST RES FIX 08 | RES | FIX | AUTO | N | N | N30 | ULS | 325 Lindley Street | Bridgeport | CT | 06606 |   |
| 10601 | TEST RES CAP 01 | RES | CAP | AUTO | N | N | N30 | ULS | 94 Pequot Avenue | Southport | CT | 06890 |   |
| 10603 | TEST RES CAP 02 | RES | CAP | AUTO | N | Y | N30 | ULS | 1207 Chopsey Hill Road | Bridgeport | CT | 06606 |   |
| 10606 | TEST RES CAP 03 | RES | CAP | AUTO | N | N | N30 | ULS | 45 Indian Ledge Terrace | Trumbull | CT | 06611 |   |
| 10609 | TEST RES CAP 04 | RES | CAP | WILL | N | N | N30 | ULS | 20 Ferry Boulevard | Stratford | CT | 06615 |   |
| 10612 | TEST RES CAP 05 | RES | CAP | AUTO | Y | Y | N30 | ULS | 366 Jackson Avenue | Bridgeport | CT | 06606 |   |
| 10615 | TEST RES CAP 06 | RES | CAP | AUTO | N | N | N30 | B20 | 12 Soundview Avenue | Shelton | CT | 06484 |   |
| 10701 | TEST COM 01 BAKERY | COM | DPP | AUTO | N | N | N10 | ULS | 1055 East Main Street | Bridgeport | CT | 06608 |   |
| 10703 | TEST COM 02 MACHINE SHOP | COM | DPP | WILL | N | N | N30 | ULS | 480 Barnum Avenue, Building C, Dock 3 | Bridgeport | CT | 06608 |   |
| 10706 | TEST COM 03 CHURCH | COM | DPP | AUTO | N | N | N30 | ULS | 877 Washington Avenue | Bridgeport | CT | 06604 | 2027-06-30 |
| 10708 | TEST COM 04 LAUNDROMAT | COM | DPP | WILL | N | N | N10 | ULS | 1620 Boston Avenue | Bridgeport | CT | 06610 |   |
| 10711 | TEST COM 05 DAY CARE | COM | DPP | AUTO | N | N | N30 | ULS | 29 Lafayette Street | Bridgeport | CT | 06604 | 2026-11-30 |
| 10714 | TEST COM 06 AUTO BODY | COM | DPP | WILL | N | N | COD | ULS | 702 Hollister Avenue | Bridgeport | CT | 06607 |   |
| 10717 | TEST COM 07 BOATYARD | COM | DPP | WILL | N | N | N30 | K1 | One Bostwick Avenue | Bridgeport | CT | 06605 |   |
| 10720 | TEST COM FIX 01 OFFICE | COM | FIX | AUTO | N | N | N30 | ULS | 3030 Main Street | Bridgeport | CT | 06606 |   |

**Sheet: Contracts**

| CONTRACT\_NO | ACCT\_NO | TYPE | PRICE | START\_DATE | END\_DATE | OPEN\_GALLONS |
|---|---|---|---|---|---|---|
| C-2207 | 10501 | FIX | 3.599 | 2026-07-01 | 2027-05-31 | 612.4 |
| C-2211 | 10504 | FIX | 3.599 | 2026-07-01 | 2027-05-31 | 438 |
| C-2214 | 10507 | FIX | 3.649 | 2026-07-01 | 2027-05-31 | 121.5 |
| C-2215 | 10510 | FIX | 3.649 | 2026-07-01 | 2027-05-31 | 240 |
| C-2219 | 10513 | FIX | 3.599 | 2026-07-01 | 2027-05-31 | 205.3 |
| C-2222 | 10517 | FIX | 3.649 | 2026-07-01 | 2027-05-31 | 560 |
| C-2226 | 10520 | FIX | 3.749 | 2026-07-01 | 2027-04-30 | 350 |
| C-1984 | 10524 | FIX | 3.499 | 2025-12-01 | 2026-11-30 | 88.6 |
| C-2301 | 10601 | CAP | 3.849 | 2026-07-01 | 2027-05-31 |   |
| C-2304 | 10603 | CAP | 3.999 | 2026-07-01 | 2027-05-31 |   |
| C-2305 | 10606 | CAP | 3.849 | 2026-07-01 | 2027-05-31 |   |
| C-2309 | 10609 | CAP | 3.899 | 2026-07-01 | 2027-05-31 |   |
| C-2312 | 10612 | CAP | 3.999 | 2026-07-01 | 2027-04-30 |   |
| C-2316 | 10615 | CAP | 3.979 | 2026-07-01 | 2027-05-31 |   |
| C-2240 | 10720 | FIX | 3.549 | 2026-07-01 | 2027-05-31 | 1150 |

**Sheet: Tickets**

| TICKET\_NO | TYPE | ACCT\_NO | DELIV\_DATE | POST\_DATE | PRODUCT | GALLONS | AFTER\_HRS | PRIME | STATUS | ORIG\_INVOICE | CR\_PRICE | NOTE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 88214 | DL | 10402 | 2026-12-01 | 2026-12-01 | ULS | 168.4 | N | N | OK |   |   |   |
| 88215 | DL | 10405 | 2026-12-01 | 2026-12-02 | ULS | 125 | N | N | OK |   |   |   |
| 88216 | DL | 10501 | 2026-12-01 | 2026-12-01 | ULS | 187.2 | N | N | OK |   |   |   |
| 88217 | DL | 10701 | 2026-12-01 | 2026-12-01 | ULS | 412.6 | N | N | OK |   |   |   |
| 88218 | DL | 10601 | 2026-12-01 | 2026-12-01 | ULS | 143.9 | N | N | OK |   |   |   |
| 88219 | DL | 10409 | 2026-12-01 | 2026-12-01 | ULS | 100 | N | N | OK |   |   |   |
| 88220 | DL | 10513 | 2026-12-01 | 2026-12-01 | ULS | 131.7 | N | N | OK |   |   |   |
| 88221 | DL | 10423 | 2026-12-01 | 2026-12-01 | ULS | 155.1 | N | N | OK |   |   |   |
| 88222 | DL | 10411 | 2026-12-02 | 2026-12-02 | ULS | 82.3 | N | N | OK |   |   |   |
| 88223 | DL | 10504 | 2026-12-02 | 2026-12-02 | ULS | 176 | N | N | OK |   |   |   |
| 88224 | DL | 10703 | 2026-12-02 | 2026-12-02 | ULS | 265 | Y | N | OK |   |   |   |
| 88225 | DL | 10416 | 2026-12-02 | 2026-12-02 | ULS | 75 | N | N | OK |   |   |   |
| 88226 | DL | 10603 | 2026-12-02 | 2026-12-02 | ULS | 162.5 | N | N | OK |   |   |   |
| 88227 | DL | 10438 | 2026-12-02 | 2026-12-02 | K1 | 60 | N | N | VOID |   |   | Wrong meter reading keyed, see next ticket |
| 88228 | DL | 10438 | 2026-12-02 | 2026-12-02 | K1 | 160 | N | N | OK |   |   |   |
| 88229 | DL | 10430 | 2026-12-02 | 2026-12-02 | B20 | 201.8 | N | N | OK |   |   |   |
| 88230 | DL | 10418 | 2026-12-03 | 2026-12-04 | ULS | 150 | N | N | OK |   |   |   |
| 88231 | DL | 10706 | 2026-12-03 | 2026-12-04 | ULS | 538.2 | N | N | OK |   |   |   |
| 88232 | DL | 10507 | 2026-12-03 | 2026-12-03 | ULS | 164.8 | N | N | OK |   |   |   |
| 88233 | DL | 10606 | 2026-12-03 | 2026-12-04 | ULS | 139.6 | N | N | OK |   |   |   |
| 88234 | DL | 10427 | 2026-12-03 | 2026-12-03 | ULS | 100 | N | N | OK |   |   |   |
| 88235 | CR | 10402 | 2026-12-03 | 2026-12-03 | ULS | -20 | N | N | OK | 703918 | 3.869 | Gallons correction |
| 88236 | DL | 10708 | 2026-12-03 | 2026-12-03 | ULS | 80 | N | N | OK |   |   |   |
| 88237 | DL | 10444 | 2026-12-03 | 2026-12-03 | ULS | 118.7 | N | N | OK |   |   |   |
| 88238 | DL | 10433 | 2026-12-04 | 2026-12-07 | ULS | 175 | N | N | OK |   |   |   |
| 88239 | DL | 10447 | 2026-12-04 | 2026-12-04 | ULS | 192.6 | N | N | OK |   |   |   |
| 88240 | DL | 10517 | 2026-12-04 | 2026-12-04 | ULS | 148.3 | N | N | OK |   |   |   |
| 88241 | DL | 10609 | 2026-12-04 | 2026-12-07 | ULS | 130 | N | N | OK |   |   |   |
| 88242 | DL | 10711 | 2026-12-04 | 2026-12-04 | ULS | 276.4 | N | N | OK |   |   |   |
| 88243 | DL | 10440 | 2026-12-04 | 2026-12-04 | K1 | 50 | N | N | OK |   |   |   |
| 88244 | DL | 10452 | 2026-12-04 | 2026-12-07 | ULS | 125 | N | N | OK |   |   |   |
| 88245 | DL | 10510 | 2026-12-04 | 2026-12-04 | ULS | 140 | N | N | OK |   |   |   |
| 88246 | DL | 10714 | 2026-12-05 | 2026-12-07 | ULS | 110 | Y | Y | OK |   |   |   |
| 88247 | DL | 10459 | 2026-12-05 | 2026-12-07 | ULS | 60 | Y | Y | OK |   |   |   |
| 88248 | DL | 10455 | 2026-12-05 | 2026-12-05 | B20 | 144.2 | N | N | OK |   |   |   |
| 88249 | DL | 10462 | 2026-12-07 | 2026-12-07 | ULS | 159.9 | N | N | OK |   |   |   |
| 88250 | DL | 10612 | 2026-12-07 | 2026-12-07 | ULS | 171.4 | N | N | OK |   |   |   |
| 88251 | DL | 10524 | 2026-12-07 | 2026-12-07 | ULS | 166 | N | N | OK |   |   |   |
| 88252 | DL | 10717 | 2026-12-07 | 2026-12-07 | K1 | 100 | N | N | OK |   |   |   |
| 88253 | DL | 10520 | 2026-12-07 | 2026-12-08 | B20 | 133.5 | N | N | OK |   |   |   |
| 88254 | DL | 10720 | 2026-12-07 | 2026-12-07 | ULS | 421.8 | N | Y | OK |   |   |   |
| 88255 | CR | 10701 | 2026-12-07 | 2026-12-07 | ULS | -35.5 | N | N | OK | 703931 | 3.869 | Gallons correction |
| 88256 | DL | 10405 | 2026-12-07 | 2026-12-07 | ULS | 95 | N | N | HOLD |   |   | Driver signature missing |
| 88257 | DL | 10405 | 2026-12-07 | 2026-12-08 | ULS | 100 | N | N | OK |   |   |   |
| 88258 | DL | 10601 | 2026-12-08 | 2026-12-09 | ULS | 121 | N | N | OK |   |   |   |
| 88259 | DL | 10513 | 2026-12-08 | 2026-12-08 | ULS | 126.9 | N | N | OK |   |   |   |
| 88260 | DL | 10423 | 2026-12-08 | 2026-12-09 | ULS | 134.4 | N | N | OK |   |   |   |
| 88261 | DL | 10411 | 2026-12-08 | 2026-12-08 | ULS | 100 | N | N | OK |   |   |   |
| 88262 | DL | 10615 | 2026-12-08 | 2026-12-08 | B20 | 188 | N | N | OK |   |   |   |
| 88263 | DL | 10703 | 2026-12-08 | 2026-12-09 | ULS | 300 | N | N | OK |   |   |   |
| 88264 | DL | 10418 | 2026-12-08 | 2026-12-08 | ULS | 90 | N | N | OK |   |   |   |
| 88265 | DL | 10510 | 2026-12-08 | 2026-12-08 | ULS | 150 | N | N | OK |   |   |   |
| 88266 | DL | 10416 | 2026-12-09 | 2026-12-09 | ULS | 110 | N | N | OK |   |   |   |
| 88267 | DL | 10501 | 2026-12-09 | 2026-12-09 | ULS | 142.6 | N | N | OK |   |   |   |
| 88268 | DL | 10706 | 2026-12-09 | 2026-12-09 | ULS | 190.5 | Y | N | OK |   |   |   |
| 88269 | DL | 10447 | 2026-12-09 | 2026-12-10 | ULS | 152.3 | N | N | OK |   |   |   |
| 88270 | DL | 10603 | 2026-12-09 | 2026-12-09 | ULS | 136.8 | N | N | OK |   |   |   |
| 88271 | DL | 10427 | 2026-12-09 | 2026-12-09 | ULS | 250 | N | N | OK |   |   |   |
| 88272 | CR | 10455 | 2026-12-09 | 2026-12-09 | B20 | -15 | N | N | OK | 703940 | 4.029 | Gallons correction |

… (4 more rows in the original file)

## invbatch\_20261210-01.log

[Open the file](inputs/invbatch_20261210-01.log) · log, 16 KB

```
2026-12-10 19:42:03.194 INFO  invbatch  BulkLedger 8.4.0-rc2 build 8.4.0.2217 env=QA-STAGE2 db=DLR014T
2026-12-10 19:42:03.306 INFO  invbatch  job INVBATCH run=20261210-01 user=svc_qa inv_date=2026-12-10
2026-12-10 19:42:03.420 INFO  invbatch  settings loaded dealer=014 rows=9
2026-12-10 19:42:03.470 INFO  invbatch  posted prices loaded rows=15 first=2026-11-30 last=2026-12-09
2026-12-10 19:42:03.537 INFO  invbatch  contracts loaded rows=15 into batch cache
2026-12-10 19:42:03.735 INFO  invbatch  tickets selected rows=63
2026-12-10 19:42:03.764 INFO  price     inv=704101 tkt=88214 acct=10402 plan=DPP px_date=2026-12-01 posted=3.899 unit=3.869
2026-12-10 19:42:03.803 INFO  post      inv=704101 tkt=88214 acct=10402 charges=none taxable=0.00 tax=0.00 total=651.54
2026-12-10 19:42:03.856 INFO  price     inv=704102 tkt=88215 acct=10405 plan=DPP px_date=2026-12-02 posted=3.869 unit=3.869
2026-12-10 19:42:03.937 INFO  post      inv=704102 tkt=88215 acct=10405 charges=none taxable=0.00 tax=0.00 total=483.63
2026-12-10 19:42:04.162 INFO  price     inv=704103 tkt=88216 acct=10501 plan=FIX contract=C-2207 open_bal=612.4 used=187.2 unit=3.599
2026-12-10 19:42:04.309 INFO  post      inv=704103 tkt=88216 acct=10501 charges=none taxable=0.00 tax=0.00 total=673.73
2026-12-10 19:42:04.380 INFO  price     inv=704104 tkt=88217 acct=10701 plan=DPP px_date=2026-12-01 posted=3.899 unit=3.839
2026-12-10 19:42:04.500 INFO  post      inv=704104 tkt=88217 acct=10701 charges=none taxable=1583.97 tax=100.58 total=1684.55
2026-12-10 19:42:04.682 INFO  price     inv=704105 tkt=88218 acct=10601 plan=CAP px_date=2026-12-01 posted=3.899 cap=3.849 unit=3.849
2026-12-10 19:42:04.707 INFO  post      inv=704105 tkt=88218 acct=10601 charges=none taxable=0.00 tax=0.00 total=553.87
2026-12-10 19:42:04.842 INFO  price     inv=704106 tkt=88219 acct=10409 plan=DPP px_date=2026-12-01 posted=3.899 unit=3.849
2026-12-10 19:42:04.984 INFO  post      inv=704106 tkt=88219 acct=10409 charges=SDF:35.00 taxable=0.00 tax=0.00 total=419.90
2026-12-10 19:42:05.118 INFO  price     inv=704107 tkt=88220 acct=10513 plan=FIX contract=C-2219 open_bal=205.3 used=131.7 unit=3.599
2026-12-10 19:42:05.235 INFO  post      inv=704107 tkt=88220 acct=10513 charges=none taxable=0.00 tax=0.00 total=473.99
2026-12-10 19:42:05.379 INFO  price     inv=704108 tkt=88221 acct=10423 plan=DPP px_date=2026-12-01 posted=3.899 unit=3.869
2026-12-10 19:42:05.543 INFO  post      inv=704108 tkt=88221 acct=10423 charges=none taxable=0.00 tax=0.00 total=600.08
2026-12-10 19:42:05.610 INFO  price     inv=704109 tkt=88222 acct=10411 plan=DPP px_date=2026-12-02 posted=3.869 unit=3.819
2026-12-10 19:42:05.840 INFO  post      inv=704109 tkt=88222 acct=10411 charges=none taxable=0.00 tax=0.00 total=314.30
2026-12-10 19:42:05.961 INFO  price     inv=704110 tkt=88223 acct=10504 plan=FIX contract=C-2211 open_bal=438.0 used=176.0 unit=3.599
2026-12-10 19:42:06.001 INFO  post      inv=704110 tkt=88223 acct=10504 charges=none taxable=0.00 tax=0.00 total=633.42
2026-12-10 19:42:06.143 INFO  price     inv=704111 tkt=88224 acct=10703 plan=DPP px_date=2026-12-02 posted=3.869 unit=3.809
2026-12-10 19:42:06.220 INFO  post      inv=704111 tkt=88224 acct=10703 charges=AHD:125.00 taxable=1009.39 tax=64.10 total=1198.49
2026-12-10 19:42:06.432 INFO  price     inv=704112 tkt=88225 acct=10416 plan=DPP px_date=2026-12-02 posted=3.869 unit=3.869
2026-12-10 19:42:06.455 INFO  post      inv=704112 tkt=88225 acct=10416 charges=SDF:35.00 taxable=0.00 tax=0.00 total=325.18
2026-12-10 19:42:06.652 INFO  price     inv=704113 tkt=88226 acct=10603 plan=CAP px_date=2026-12-02 posted=3.869 cap=3.999 unit=3.869
2026-12-10 19:42:06.738 INFO  post      inv=704113 tkt=88226 acct=10603 charges=none taxable=0.00 tax=0.00 total=628.71
2026-12-10 19:42:06.889 WARN  invbatch  tkt=88227 acct=10438 status=VOID skipped
2026-12-10 19:42:07.011 INFO  price     inv=704114 tkt=88228 acct=10438 plan=DPP px_date=2026-12-02 posted=4.829 unit=4.799
2026-12-10 19:42:07.150 INFO  post      inv=704114 tkt=88228 acct=10438 charges=none taxable=0.00 tax=0.00 total=767.84
2026-12-10 19:42:07.265 INFO  price     inv=704115 tkt=88229 acct=10430 plan=DPP px_date=2026-12-02 posted=3.999 unit=3.969
2026-12-10 19:42:07.468 INFO  post      inv=704115 tkt=88229 acct=10430 charges=none taxable=0.00 tax=0.00 total=800.94
2026-12-10 19:42:07.515 INFO  price     inv=704116 tkt=88230 acct=10418 plan=DPP px_date=2026-12-04 posted=3.829 unit=3.799
2026-12-10 19:42:07.702 INFO  post      inv=704116 tkt=88230 acct=10418 charges=none taxable=0.00 tax=0.00 total=569.85
2026-12-10 19:42:07.786 INFO  price     inv=704117 tkt=88231 acct=10706 plan=DPP px_date=2026-12-04 posted=3.829 unit=3.729
2026-12-10 19:42:07.828 INFO  post      inv=704117 tkt=88231 acct=10706 charges=none taxable=0.00 tax=0.00 total=2006.95
2026-12-10 19:42:08.054 INFO  price     inv=704118 tkt=88232 acct=10507 plan=FIX contract=C-2214 open_bal=121.5 used=121.5 unit=3.649 over=43.3 px_date=2026-12-03 posted=3.869
2026-12-10 19:42:08.088 INFO  post      inv=704118 tkt=88232 acct=10507 charges=none taxable=0.00 tax=0.00 total=610.88
2026-12-10 19:42:08.204 INFO  price     inv=704119 tkt=88233 acct=10606 plan=CAP px_date=2026-12-04 posted=3.829 cap=3.849 unit=3.829
2026-12-10 19:42:08.380 INFO  post      inv=704119 tkt=88233 acct=10606 charges=none taxable=0.00 tax=0.00 total=534.53
2026-12-10 19:42:08.610 INFO  price     inv=704120 tkt=88234 acct=10427 plan=DPP px_date=2026-12-03 posted=3.869 unit=3.869
2026-12-10 19:42:08.724 INFO  post      inv=704120 tkt=88234 acct=10427 charges=SDF:35.00 taxable=0.00 tax=0.00 total=421.90
2026-12-10 19:42:08.769 INFO  price     inv=704121 tkt=88235 acct=10402 type=CR orig=703918 unit=3.869
2026-12-10 19:42:08.956 INFO  post      inv=704121 tkt=88235 acct=10402 charges=none taxable=0.00 tax=0.00 total=-77.38
2026-12-10 19:42:08.988 INFO  price     inv=704122 tkt=88236 acct=10708 plan=DPP px_date=2026-12-03 posted=3.869 unit=3.869
2026-12-10 19:42:09.092 INFO  post      inv=704122 tkt=88236 acct=10708 charges=SDF:35.00 taxable=309.52 tax=19.65 total=364.17
2026-12-10 19:42:09.170 INFO  price     inv=704123 tkt=88237 acct=10444 plan=DPP px_date=2026-12-03 posted=3.869 unit=3.869
2026-12-10 19:42:09.364 INFO  post      inv=704123 tkt=88237 acct=10444 charges=none taxable=0.00 tax=0.00 total=459.25
2026-12-10 19:42:09.404 INFO  price     inv=704124 tkt=88238 acct=10433 plan=DPP px_date=2026-12-07 posted=3.879 unit=3.799
2026-12-10 19:42:09.549 INFO  post      inv=704124 tkt=88238 acct=10433 charges=none taxable=0.00 tax=0.00 total=664.83
2026-12-10 19:42:09.733 INFO  price     inv=704125 tkt=88239 acct=10447 plan=DPP px_date=2026-12-04 posted=3.829 unit=3.799
2026-12-10 19:42:09.883 INFO  post      inv=704125 tkt=88239 acct=10447 charges=none taxable=0.00 tax=0.00 total=731.69
2026-12-10 19:42:09.954 INFO  price     inv=704126 tkt=88240 acct=10517 plan=FIX contract=C-2222 open_bal=560.0 used=148.3 unit=3.649
2026-12-10 19:42:10.120 INFO  post      inv=704126 tkt=88240 acct=10517 charges=none taxable=0.00 tax=0.00 total=541.15
2026-12-10 19:42:10.344 INFO  price     inv=704127 tkt=88241 acct=10609 plan=CAP px_date=2026-12-07 posted=3.879 cap=3.899 unit=3.879
2026-12-10 19:42:10.398 INFO  post      inv=704127 tkt=88241 acct=10609 charges=none taxable=0.00 tax=0.00 total=504.27
2026-12-10 19:42:10.571 WARN  invbatch  inv=704128 tkt=88242 acct=10711 exempt cert expired=2026-11-30 tax applied
2026-12-10 19:42:10.605 INFO  price     inv=704128 tkt=88242 acct=10711 plan=DPP px_date=2026-12-04 posted=3.829 unit=3.769
2026-12-10 19:42:10.761 INFO  post      inv=704128 tkt=88242 acct=10711 charges=none taxable=1041.75 tax=66.15 total=1107.90
2026-12-10 19:42:10.788 INFO  price     inv=704129 tkt=88243 acct=10440 plan=DPP px_date=2026-12-04 posted=4.799 unit=4.799
2026-12-10 19:42:10.931 INFO  post      inv=704129 tkt=88243 acct=10440 charges=SDF:35.00 taxable=0.00 tax=0.00 total=274.95
2026-12-10 19:42:11.128 INFO  price     inv=704130 tkt=88244 acct=10452 plan=DPP px_date=2026-12-07 posted=3.879 unit=3.879
2026-12-10 19:42:11.195 INFO  post      inv=704130 tkt=88244 acct=10452 charges=none taxable=0.00 tax=0.00 total=484.88
2026-12-10 19:42:11.250 INFO  price     inv=704131 tkt=88245 acct=10510 plan=FIX contract=C-2215 open_bal=240.0 used=140.0 unit=3.649
2026-12-10 19:42:11.488 INFO  post      inv=704131 tkt=88245 acct=10510 charges=none taxable=0.00 tax=0.00 total=510.86
2026-12-10 19:42:11.654 INFO  price     inv=704132 tkt=88246 acct=10714 plan=DPP px_date=2026-12-07 posted=3.879 unit=3.879
2026-12-10 19:42:11.788 INFO  post      inv=704132 tkt=88246 acct=10714 charges=AHD:125.00,PRM:49.00 taxable=426.69 tax=27.09 total=627.78
2026-12-10 19:42:11.992 INFO  price     inv=704133 tkt=88247 acct=10459 plan=DPP px_date=2026-12-07 posted=3.879 unit=3.879
2026-12-10 19:42:12.159 INFO  post      inv=704133 tkt=88247 acct=10459 charges=AHD:125.00,PRM:49.00 taxable=0.00 tax=0.00 total=406.74
2026-12-10 19:42:12.290 INFO  price     inv=704134 tkt=88248 acct=10455 plan=DPP px_date=2026-12-05 posted=3.959 unit=3.959
2026-12-10 19:42:12.381 INFO  post      inv=704134 tkt=88248 acct=10455 charges=none taxable=0.00 tax=0.00 total=570.89
2026-12-10 19:42:12.541 INFO  price     inv=704135 tkt=88249 acct=10462 plan=DPP px_date=2026-12-07 posted=3.879 unit=3.799
2026-12-10 19:42:12.650 INFO  post      inv=704135 tkt=88249 acct=10462 charges=none taxable=0.00 tax=0.00 total=607.46
2026-12-10 19:42:12.886 INFO  price     inv=704136 tkt=88250 acct=10612 plan=CAP px_date=2026-12-07 posted=3.879 cap=3.999 unit=3.879
2026-12-10 19:42:13.013 INFO  post      inv=704136 tkt=88250 acct=10612 charges=none taxable=0.00 tax=0.00 total=664.86
2026-12-10 19:42:13.065 WARN  invbatch  inv=704137 tkt=88251 acct=10524 contract=C-1984 ended=2026-11-30 plan FIX->DPP
2026-12-10 19:42:13.123 INFO  price     inv=704137 tkt=88251 acct=10524 plan=DPP px_date=2026-12-07 posted=3.879 unit=3.849
2026-12-10 19:42:13.336 INFO  post      inv=704137 tkt=88251 acct=10524 charges=none taxable=0.00 tax=0.00 total=638.93
2026-12-10 19:42:13.507 INFO  price     inv=704138 tkt=88252 acct=10717 plan=DPP px_date=2026-12-07 posted=4.829 unit=4.829
2026-12-10 19:42:13.549 INFO  post      inv=704138 tkt=88252 acct=10717 charges=SDF:35.00 taxable=482.90 tax=30.66 total=548.56
2026-12-10 19:42:13.703 INFO  price     inv=704139 tkt=88253 acct=10520 plan=FIX contract=C-2226 open_bal=350.0 used=133.5 unit=3.749
2026-12-10 19:42:13.897 INFO  post      inv=704139 tkt=88253 acct=10520 charges=none taxable=0.00 tax=0.00 total=500.49
2026-12-10 19:42:13.995 INFO  price     inv=704140 tkt=88254 acct=10720 plan=FIX contract=C-2240 open_bal=1150.0 used=421.8 unit=3.549
2026-12-10 19:42:14.192 INFO  post      inv=704140 tkt=88254 acct=10720 charges=PRM:49.00 taxable=1496.97 tax=95.06 total=1641.03
2026-12-10 19:42:14.301 INFO  price     inv=704141 tkt=88255 acct=10701 type=CR orig=703931 unit=3.869
2026-12-10 19:42:14.483 INFO  post      inv=704141 tkt=88255 acct=10701 charges=none taxable=-137.35 tax=-8.72 total=-146.07
2026-12-10 19:42:14.716 WARN  invbatch  tkt=88256 acct=10405 status=HOLD skipped
2026-12-10 19:42:14.860 INFO  price     inv=704142 tkt=88257 acct=10405 plan=DPP px_date=2026-12-08 posted=3.879 unit=3.879
2026-12-10 19:42:15.006 INFO  post      inv=704142 tkt=88257 acct=10405 charges=SDF:35.00 taxable=0.00 tax=0.00 total=422.90
2026-12-10 19:42:15.183 INFO  price     inv=704143 tkt=88258 acct=10601 plan=CAP px_date=2026-12-09 posted=3.949 cap=3.849 unit=3.849
2026-12-10 19:42:15.251 INFO  post      inv=704143 tkt=88258 acct=10601 charges=none taxable=0.00 tax=0.00 total=465.73
2026-12-10 19:42:15.348 INFO  price     inv=704144 tkt=88259 acct=10513 plan=FIX contract=C-2219 open_bal=205.3 used=126.9 unit=3.599
2026-12-10 19:42:15.404 INFO  post      inv=704144 tkt=88259 acct=10513 charges=none taxable=0.00 tax=0.00 total=456.71

… (the rest is in the original file)
```

## invoice\_export\_8.4.0-rc2.csv

[Open the file](inputs/invoice_export_8.4.0-rc2.csv) · CSV table, 8 KB

| invoice\_no | inv\_type | inv\_date | acct\_no | ticket\_no | orig\_invoice | deliv\_date | product | price\_plan | gallons | gal\_1 | unit\_price\_1 | ext\_1 | gal\_2 | unit\_price\_2 | ext\_2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 704101 | IN | 2026-12-10 | 10402 | 88214 |   | 2026-12-01 | ULS | DPP | 168.4 | 168.4 | 3.869 | 651.54 |   |   |   |
| 704102 | IN | 2026-12-10 | 10405 | 88215 |   | 2026-12-01 | ULS | DPP | 125.0 | 125.0 | 3.869 | 483.63 |   |   |   |
| 704103 | IN | 2026-12-10 | 10501 | 88216 |   | 2026-12-01 | ULS | FIX | 187.2 | 187.2 | 3.599 | 673.73 |   |   |   |
| 704104 | IN | 2026-12-10 | 10701 | 88217 |   | 2026-12-01 | ULS | DPP | 412.6 | 412.6 | 3.839 | 1583.97 |   |   |   |
| 704105 | IN | 2026-12-10 | 10601 | 88218 |   | 2026-12-01 | ULS | CAP | 143.9 | 143.9 | 3.849 | 553.87 |   |   |   |
| 704106 | IN | 2026-12-10 | 10409 | 88219 |   | 2026-12-01 | ULS | DPP | 100.0 | 100.0 | 3.849 | 384.90 |   |   |   |
| 704107 | IN | 2026-12-10 | 10513 | 88220 |   | 2026-12-01 | ULS | FIX | 131.7 | 131.7 | 3.599 | 473.99 |   |   |   |
| 704108 | IN | 2026-12-10 | 10423 | 88221 |   | 2026-12-01 | ULS | DPP | 155.1 | 155.1 | 3.869 | 600.08 |   |   |   |
| 704109 | IN | 2026-12-10 | 10411 | 88222 |   | 2026-12-02 | ULS | DPP | 82.3 | 82.3 | 3.819 | 314.30 |   |   |   |
| 704110 | IN | 2026-12-10 | 10504 | 88223 |   | 2026-12-02 | ULS | FIX | 176.0 | 176.0 | 3.599 | 633.42 |   |   |   |
| 704111 | IN | 2026-12-10 | 10703 | 88224 |   | 2026-12-02 | ULS | DPP | 265.0 | 265.0 | 3.809 | 1009.39 |   |   |   |
| 704112 | IN | 2026-12-10 | 10416 | 88225 |   | 2026-12-02 | ULS | DPP | 75.0 | 75.0 | 3.869 | 290.18 |   |   |   |
| 704113 | IN | 2026-12-10 | 10603 | 88226 |   | 2026-12-02 | ULS | CAP | 162.5 | 162.5 | 3.869 | 628.71 |   |   |   |
| 704114 | IN | 2026-12-10 | 10438 | 88228 |   | 2026-12-02 | K1 | DPP | 160.0 | 160.0 | 4.799 | 767.84 |   |   |   |
| 704115 | IN | 2026-12-10 | 10430 | 88229 |   | 2026-12-02 | B20 | DPP | 201.8 | 201.8 | 3.969 | 800.94 |   |   |   |
| 704116 | IN | 2026-12-10 | 10418 | 88230 |   | 2026-12-03 | ULS | DPP | 150.0 | 150.0 | 3.799 | 569.85 |   |   |   |
| 704117 | IN | 2026-12-10 | 10706 | 88231 |   | 2026-12-03 | ULS | DPP | 538.2 | 538.2 | 3.729 | 2006.95 |   |   |   |
| 704118 | IN | 2026-12-10 | 10507 | 88232 |   | 2026-12-03 | ULS | FIX | 164.8 | 121.5 | 3.649 | 443.35 | 43.3 | 3.869 | 167.53 |
| 704119 | IN | 2026-12-10 | 10606 | 88233 |   | 2026-12-03 | ULS | CAP | 139.6 | 139.6 | 3.829 | 534.53 |   |   |   |
| 704120 | IN | 2026-12-10 | 10427 | 88234 |   | 2026-12-03 | ULS | DPP | 100.0 | 100.0 | 3.869 | 386.90 |   |   |   |
| 704121 | CM | 2026-12-10 | 10402 | 88235 | 703918 | 2026-12-03 | ULS | DPP | -20.0 | -20.0 | 3.869 | -77.38 |   |   |   |
| 704122 | IN | 2026-12-10 | 10708 | 88236 |   | 2026-12-03 | ULS | DPP | 80.0 | 80.0 | 3.869 | 309.52 |   |   |   |
| 704123 | IN | 2026-12-10 | 10444 | 88237 |   | 2026-12-03 | ULS | DPP | 118.7 | 118.7 | 3.869 | 459.25 |   |   |   |
| 704124 | IN | 2026-12-10 | 10433 | 88238 |   | 2026-12-04 | ULS | DPP | 175.0 | 175.0 | 3.799 | 664.83 |   |   |   |
| 704125 | IN | 2026-12-10 | 10447 | 88239 |   | 2026-12-04 | ULS | DPP | 192.6 | 192.6 | 3.799 | 731.69 |   |   |   |
| 704126 | IN | 2026-12-10 | 10517 | 88240 |   | 2026-12-04 | ULS | FIX | 148.3 | 148.3 | 3.649 | 541.15 |   |   |   |
| 704127 | IN | 2026-12-10 | 10609 | 88241 |   | 2026-12-04 | ULS | CAP | 130.0 | 130.0 | 3.879 | 504.27 |   |   |   |
| 704128 | IN | 2026-12-10 | 10711 | 88242 |   | 2026-12-04 | ULS | DPP | 276.4 | 276.4 | 3.769 | 1041.75 |   |   |   |
| 704129 | IN | 2026-12-10 | 10440 | 88243 |   | 2026-12-04 | K1 | DPP | 50.0 | 50.0 | 4.799 | 239.95 |   |   |   |
| 704130 | IN | 2026-12-10 | 10452 | 88244 |   | 2026-12-04 | ULS | DPP | 125.0 | 125.0 | 3.879 | 484.88 |   |   |   |
| 704131 | IN | 2026-12-10 | 10510 | 88245 |   | 2026-12-04 | ULS | FIX | 140.0 | 140.0 | 3.649 | 510.86 |   |   |   |
| 704132 | IN | 2026-12-10 | 10714 | 88246 |   | 2026-12-05 | ULS | DPP | 110.0 | 110.0 | 3.879 | 426.69 |   |   |   |
| 704133 | IN | 2026-12-10 | 10459 | 88247 |   | 2026-12-05 | ULS | DPP | 60.0 | 60.0 | 3.879 | 232.74 |   |   |   |
| 704134 | IN | 2026-12-10 | 10455 | 88248 |   | 2026-12-05 | B20 | DPP | 144.2 | 144.2 | 3.959 | 570.89 |   |   |   |
| 704135 | IN | 2026-12-10 | 10462 | 88249 |   | 2026-12-07 | ULS | DPP | 159.9 | 159.9 | 3.799 | 607.46 |   |   |   |
| 704136 | IN | 2026-12-10 | 10612 | 88250 |   | 2026-12-07 | ULS | CAP | 171.4 | 171.4 | 3.879 | 664.86 |   |   |   |
| 704137 | IN | 2026-12-10 | 10524 | 88251 |   | 2026-12-07 | ULS | FIX | 166.0 | 166.0 | 3.849 | 638.93 |   |   |   |
| 704138 | IN | 2026-12-10 | 10717 | 88252 |   | 2026-12-07 | K1 | DPP | 100.0 | 100.0 | 4.829 | 482.90 |   |   |   |
| 704139 | IN | 2026-12-10 | 10520 | 88253 |   | 2026-12-07 | B20 | FIX | 133.5 | 133.5 | 3.749 | 500.49 |   |   |   |
| 704140 | IN | 2026-12-10 | 10720 | 88254 |   | 2026-12-07 | ULS | FIX | 421.8 | 421.8 | 3.549 | 1496.97 |   |   |   |
| 704141 | CM | 2026-12-10 | 10701 | 88255 | 703931 | 2026-12-07 | ULS | DPP | -35.5 | -35.5 | 3.869 | -137.35 |   |   |   |
| 704142 | IN | 2026-12-10 | 10405 | 88257 |   | 2026-12-07 | ULS | DPP | 100.0 | 100.0 | 3.879 | 387.90 |   |   |   |
| 704143 | IN | 2026-12-10 | 10601 | 88258 |   | 2026-12-08 | ULS | CAP | 121.0 | 121.0 | 3.849 | 465.73 |   |   |   |
| 704144 | IN | 2026-12-10 | 10513 | 88259 |   | 2026-12-08 | ULS | FIX | 126.9 | 126.9 | 3.599 | 456.71 |   |   |   |
| 704145 | IN | 2026-12-10 | 10423 | 88260 |   | 2026-12-08 | ULS | DPP | 134.4 | 134.4 | 3.949 | 530.75 |   |   |   |
| 704146 | IN | 2026-12-10 | 10411 | 88261 |   | 2026-12-08 | ULS | DPP | 100.0 | 100.0 | 3.829 | 382.90 |   |   |   |
| 704147 | IN | 2026-12-10 | 10615 | 88262 |   | 2026-12-08 | B20 | CAP | 188.0 | 188.0 | 3.979 | 748.05 |   |   |   |
| 704148 | IN | 2026-12-10 | 10703 | 88263 |   | 2026-12-08 | ULS | DPP | 300.0 | 300.0 | 3.889 | 1166.70 |   |   |   |
| 704149 | IN | 2026-12-10 | 10418 | 88264 |   | 2026-12-08 | ULS | DPP | 90.0 | 90.0 | 3.879 | 349.11 |   |   |   |
| 704150 | IN | 2026-12-10 | 10510 | 88265 |   | 2026-12-08 | ULS | FIX | 150.0 | 150.0 | 3.649 | 547.35 |   |   |   |
| 704151 | IN | 2026-12-10 | 10416 | 88266 |   | 2026-12-09 | ULS | DPP | 110.0 | 110.0 | 3.949 | 434.39 |   |   |   |
| 704152 | IN | 2026-12-10 | 10501 | 88267 |   | 2026-12-09 | ULS | FIX | 142.6 | 142.6 | 3.599 | 513.22 |   |   |   |
| 704153 | IN | 2026-12-10 | 10706 | 88268 |   | 2026-12-09 | ULS | DPP | 190.5 | 190.5 | 3.919 | 746.57 |   |   |   |
| 704154 | IN | 2026-12-10 | 10447 | 88269 |   | 2026-12-09 | ULS | DPP | 152.3 | 152.3 | 3.919 | 596.86 |   |   |   |
| 704155 | IN | 2026-12-10 | 10603 | 88270 |   | 2026-12-09 | ULS | CAP | 136.8 | 136.8 | 3.949 | 540.22 |   |   |   |
| 704156 | IN | 2026-12-10 | 10427 | 88271 |   | 2026-12-09 | ULS | DPP | 250.0 | 250.0 | 3.889 | 972.25 |   |   |   |
| 704157 | CM | 2026-12-10 | 10455 | 88272 | 703940 | 2026-12-09 | B20 | DPP | -15.0 | -15.0 | 4.029 | -60.44 |   |   |   |
| 704158 | IN | 2026-12-10 | 10708 | 88273 |   | 2026-12-09 | ULS | DPP | 145.0 | 145.0 | 3.949 | 572.61 |   |   |   |
| 704159 | IN | 2026-12-10 | 10433 | 88274 |   | 2026-12-09 | ULS | DPP | 149.8 | 149.8 | 3.899 | 584.07 |   |   |   |

… (2 more rows and more columns in the original file)

## invoice\_print\_8.4.0-rc2.pdf

[Open the file](inputs/invoice_print_8.4.0-rc2.pdf) · PDF, 95 KB

```
--- page 1 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704101
Invoice date
12/10/2026
Account no.
10402
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 01
118 Wilcox Street
Bridgeport, CT 06605
Ticket no. 88214
Delivery date 12/01/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
168.4
3.869
651.54
INVOICE TOTAL
$651.54
Due date
01/09/2026
Pay $634.70 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10402
Invoice no. 704101
TEST RES 01
AMOUNT DUE   $651.54
Due 01/09/2026
Form INV-14
Batch 20261210-01   1 of 61

--- page 2 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704102
Invoice date
12/10/2026
Account no.
10405
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 02
2217 Madison Avenue
Bridgeport, CT 06606
Ticket no. 88215
Delivery date 12/01/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
125.0
3.869
483.63
INVOICE TOTAL
$483.63
Due date
01/09/2026
Pay $471.13 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10405
Invoice no. 704102
TEST RES 02
AMOUNT DUE   $483.63
Due 01/09/2026
Form INV-14
Batch 20261210-01   2 of 61

--- page 3 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704103
Invoice date
12/10/2026
Account no.
10501
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 01
410 Capitol Avenue
Bridgeport, CT 06606
Ticket no. 88216
Delivery date 12/01/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
187.2
3.599
673.73
INVOICE TOTAL
$673.73
Due date
01/09/2026
Your price is fixed at $3.599 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10501
Invoice no. 704103
TEST RES FIX 01
AMOUNT DUE   $673.73
Due 01/09/2026
Form INV-14
Batch 20261210-01   3 of 61

--- page 4 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704104
Invoice date
12/10/2026
Account no.
10701
Terms
Net 10
DELIVERED TO
DELIVERY
TEST COM 01 BAKERY
1055 East Main Street
Bridgeport, CT 06608
Ticket no. 88217
Delivery date 12/01/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
412.6
3.839
1,583.97
CT sales tax 6.35%
100.58
INVOICE TOTAL
$1,684.55
Due date
12/20/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10701
Invoice no. 704104
TEST COM 01 BAKERY
AMOUNT DUE   $1,684.55
Due 12/20/2026
Form INV-14
Batch 20261210-01   4 of 61

--- page 5 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704105
Invoice date
12/10/2026
Account no.
10601
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES CAP 01
94 Pequot Avenue
Southport, CT 06890
Ticket no. 88218
Delivery date 12/01/2026
Price plan Price cap
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
143.9
3.849
553.87
INVOICE TOTAL
$553.87
Due date
01/09/2026
Your price is fixed at $3.849 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10601
Invoice no. 704105
TEST RES CAP 01
AMOUNT DUE   $553.87
Due 01/09/2026
Form INV-14
Batch 20261210-01   5 of 61

--- page 6 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704106
Invoice date
12/10/2026
Account no.
10409
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 03
46 Hillside Avenue
Bridgeport, CT 06604
Ticket no. 88219
Delivery date 12/01/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
100.0
3.849
384.90
Small delivery charge
35.00
INVOICE TOTAL
$419.90
Due date
01/09/2026
Pay $409.90 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10409
Invoice no. 704106
TEST RES 03
AMOUNT DUE   $419.90
Due 01/09/2026
Form INV-14
Batch 20261210-01   6 of 61

--- page 7 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704107
Invoice date
12/10/2026
Account no.
10513
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 05
8 Booth Hill Road
Shelton, CT 06484
Ticket no. 88220
Delivery date 12/01/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
131.7
3.599
473.99
INVOICE TOTAL
$473.99
Your price is fixed at $3.599 per gallon through 05/31/2027, up to your contract gallons.
BUDGET PLAN - THIS IS NOT A BILL. Please pay your regular monthly budget amount.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10513
Invoice no. 704107
TEST RES FIX 05
BUDGET PLAN - DO NOT PAY
Form INV-14
Batch 20261210-01   7 of 61

--- page 8 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704108
Invoice date
12/10/2026
Account no.
10423
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 07
34 Strawberry Hill Road
Trumbull, CT 06611
Ticket no. 88221
Delivery date 12/01/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
155.1
3.869
600.08
INVOICE TOTAL
$600.08
BUDGET PLAN - THIS IS NOT A BILL. Please pay your regular monthly budget amount.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10423
Invoice no. 704108
TEST RES 07
BUDGET PLAN - DO NOT PAY
Form INV-14
Batch 20261210-01   8 of 61

--- page 9 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704109
Invoice date
12/10/2026
Account no.
10411
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 04
905 Huntington Turnpike
Bridgeport, CT 06610
Ticket no. 88222
Delivery date 12/02/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
82.3
3.819
314.30
INVOICE TOTAL
$314.30
Due date
01/09/2026
Pay $306.07 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10411
Invoice no. 704109
TEST RES 04
AMOUNT DUE   $314.30
Due 01/09/2026
Form INV-14
Batch 20261210-01   9 of 61

--- page 10 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704110
Invoice date
12/10/2026
Account no.
10504
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 02
62 Daniels Farm Road
Trumbull, CT 06611
Ticket no. 88223
Delivery date 12/02/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
176.0
3.599
633.42
INVOICE TOTAL
$633.42
Your price is fixed at $3.599 per gallon through 05/31/2027, up to your contract gallons.
BUDGET PLAN - THIS IS NOT A BILL. Please pay your regular monthly budget amount.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10504
Invoice no. 704110
TEST RES FIX 02
BUDGET PLAN - DO NOT PAY
Form INV-14
Batch 20261210-01   10 of 61

--- page 11 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704111
Invoice date
12/10/2026
Account no.
10703
Terms
Net 30
DELIVERED TO
DELIVERY
TEST COM 02 MACHINE SHOP
480 Barnum Avenue, Building C,
Bridgeport, CT 06608
Ticket no. 88224
Delivery date 12/02/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
265.0
3.809
1,009.39
After-hours delivery charge
125.00
CT sales tax 6.35%
64.10
INVOICE TOTAL
$1,198.49
Due date
01/09/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10703
Invoice no. 704111
TEST COM 02 MACHINE SHOP
AMOUNT DUE   $1,198.49
Due 01/09/2026
Form INV-14
Batch 20261210-01   11 of 61

--- page 12 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704112
Invoice date
12/10/2026
Account no.
10416
Terms
Due on receipt
DELIVERED TO
DELIVERY
TEST RES 05
77 Alice Street
Bridgeport, CT 06606
Ticket no. 88225
Delivery date 12/02/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
75.0
3.869
290.18
Small delivery charge
35.00
INVOICE TOTAL
$325.18
Due date
12/10/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10416
Invoice no. 704112
TEST RES 05
AMOUNT DUE   $325.18
Due 12/10/2026
Form INV-14
Batch 20261210-01   12 of 61

--- page 13 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704113
Invoice date
12/10/2026
Account no.
10603
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES CAP 02
1207 Chopsey Hill Road
Bridgeport, CT 06606
Ticket no. 88226
Delivery date 12/02/2026
Price plan Price cap
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
162.5
3.869
628.71
INVOICE TOTAL
$628.71
Your price is fixed at $3.999 per gallon through 05/31/2027, up to your contract gallons.
BUDGET PLAN - THIS IS NOT A BILL. Please pay your regular monthly budget amount.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10603
Invoice no. 704113
TEST RES CAP 02
BUDGET PLAN - DO NOT PAY
Form INV-14
Batch 20261210-01   13 of 61

--- page 14 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704114
Invoice date
12/10/2026
Account no.
10438
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 11
Lot 22, 1500 Barnum Avenue Cut
Stratford, CT 06614
Ticket no. 88228
Delivery date 12/02/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
K-1 Kerosene
160.0
4.799
767.84
INVOICE TOTAL
$767.84
Due date
01/09/2026
Pay $751.84 by 12/20/2026 and save 10 cents per gallon.
Use K-1 kerosene only in equipment rated for kerosene.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10438
Invoice no. 704114
TEST RES 11
AMOUNT DUE   $767.84
Due 01/09/2026
Form INV-14
Batch 20261210-01   14 of 61

--- page 15 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704115
Invoice date
12/10/2026
Account no.
10430
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 09
15 Mill Hill Terrace
Fairfield, CT 06824
Ticket no. 88229
Delivery date 12/02/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
B20 Bioheat
201.8
3.969
800.94
INVOICE TOTAL
$800.94
Due date
01/09/2026
Pay $780.76 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10430
Invoice no. 704115
TEST RES 09
AMOUNT DUE   $800.94
Due 01/09/2026
Form INV-14
Batch 20261210-01   15 of 61

--- page 16 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704116
Invoice date
12/10/2026
Account no.
10418
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 06
1290 Stratford Avenue, Rear Ho
Bridgeport, CT 06607
Ticket no. 88230
Delivery date 12/03/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
150.0
3.799
569.85
INVOICE TOTAL
$569.85
Due date
01/09/2026
Pay $554.85 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10418
Invoice no. 704116
TEST RES 06
AMOUNT DUE   $569.85
Due 01/09/2026
Form INV-14
Batch 20261210-01   16 of 61

--- page 17 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704117
Invoice date
12/10/2026
Account no.
10706
Terms
Net 30
DELIVERED TO
DELIVERY
TEST COM 03 CHURCH
877 Washington Avenue
Bridgeport, CT 06604
Ticket no. 88231
Delivery date 12/03/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
538.2
3.729
2,006.95
INVOICE TOTAL
$2,006.95
Due date
01/09/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10706
Invoice no. 704117
TEST COM 03 CHURCH
AMOUNT DUE   $2,006.95
Due 01/09/2026
Form INV-14
Batch 20261210-01   17 of 61

--- page 18 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704118
Invoice date
12/10/2026
Account no.
10507
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 03
19 Longbrook Avenue
Stratford, CT 06614
Ticket no. 88232
Delivery date 12/03/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
121.5
3.649
443.35
No. 2 ULSHO Heating Oil (B10) - over contract
43.3
3.869
167.53
INVOICE TOTAL
$610.88
Due date
01/09/2026
Your price is fixed at $3.649 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10507
Invoice no. 704118
TEST RES FIX 03
AMOUNT DUE   $610.88
Due 01/09/2026
Form INV-14
Batch 20261210-01   18 of 61

--- page 19 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704119
Invoice date
12/10/2026
Account no.
10606
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES CAP 03
45 Indian Ledge Terrace
Trumbull, CT 06611
Ticket no. 88233
Delivery date 12/03/2026
Price plan Price cap
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
139.6
3.829
534.53
INVOICE TOTAL
$534.53
Due date
01/09/2026
Your price is fixed at $3.849 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10606
Invoice no. 704119
TEST RES CAP 03
AMOUNT DUE   $534.53
Due 01/09/2026
Form INV-14
Batch 20261210-01   19 of 61

--- page 20 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704120
Invoice date
12/10/2026
Account no.
10427
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 08
610 Success Avenue
Stratford, CT 06614
Ticket no. 88234
Delivery date 12/03/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
100.0
3.869
386.90
Small delivery charge
35.00
INVOICE TOTAL
$421.90
Due date
01/09/2026
Pay $411.90 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10427
Invoice no. 704120
TEST RES 08
AMOUNT DUE   $421.90
Due 01/09/2026
Form INV-14
Batch 20261210-01   20 of 61

--- page 21 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704121
Invoice date
12/10/2026
Account no.
10402
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 01
118 Wilcox Street
Bridgeport, CT 06605
Ticket no. 88235
Delivery date 12/03/2026
Price plan Daily posted price
Ref. invoice 703918
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
20.0
3.869
77.38
INVOICE TOTAL
$77.38
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10402
Invoice no. 704121
TEST RES 01
AMOUNT DUE   $77.38
Form INV-14
Batch 20261210-01   21 of 61

--- page 22 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704122
Invoice date
12/10/2026
Account no.
10708
Terms
Net 10
DELIVERED TO
DELIVERY
TEST COM 04 LAUNDROMAT
1620 Boston Avenue
Bridgeport, CT 06610
Ticket no. 88236
Delivery date 12/03/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
80.0
3.869
309.52
Small delivery charge
35.00
CT sales tax 6.35%
19.65
INVOICE TOTAL
$364.17
Due date
12/20/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10708
Invoice no. 704122
TEST COM 04 LAUNDROMAT
AMOUNT DUE   $364.17
Due 12/20/2026
Form INV-14
Batch 20261210-01   22 of 61

--- page 23 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704123
Invoice date
12/10/2026
Account no.
10444
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 13
71 Whitney Avenue
Trumbull, CT 06611
Ticket no. 88237
Delivery date 12/03/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
118.7
3.869
459.25
INVOICE TOTAL
$459.25
BUDGET PLAN - THIS IS NOT A BILL. Please pay your regular monthly budget amount.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10444
Invoice no. 704123
TEST RES 13
BUDGET PLAN - DO NOT PAY
Form INV-14
Batch 20261210-01   23 of 61

--- page 24 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704124
Invoice date
12/10/2026
Account no.
10433
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 10
282 Nichols Avenue
Stratford, CT 06614
Ticket no. 88238
Delivery date 12/04/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
175.0
3.799
664.83
INVOICE TOTAL
$664.83
Due date
01/09/2026
Pay $647.33 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10433
Invoice no. 704124
TEST RES 10
AMOUNT DUE   $664.83
Due 01/09/2026
Form INV-14
Batch 20261210-01   24 of 61

--- page 25 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704125
Invoice date
12/10/2026
Account no.
10447
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 14
3 Coram Road
Shelton, CT 06484
Ticket no. 88239
Delivery date 12/04/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
192.6
3.799
731.69
INVOICE TOTAL
$731.69
Due date
01/09/2026
Pay $712.43 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10447
Invoice no. 704125
TEST RES 14
AMOUNT DUE   $731.69
Due 01/09/2026
Form INV-14
Batch 20261210-01   25 of 61

--- page 26 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704126
Invoice date
12/10/2026
Account no.
10517
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 06
2600 Park Avenue, Building 4, 
Bridgeport, CT 06604
Ticket no. 88240
Delivery date 12/04/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
148.3
3.649
541.15
INVOICE TOTAL
$541.15
Due date
01/09/2026
Your price is fixed at $3.649 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10517
Invoice no. 704126
TEST RES FIX 06
AMOUNT DUE   $541.15
Due 01/09/2026
Form INV-14
Batch 20261210-01   26 of 61

--- page 27 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704127
Invoice date
12/10/2026
Account no.
10609
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES CAP 04
20 Ferry Boulevard
Stratford, CT 06615
Ticket no. 88241
Delivery date 12/04/2026
Price plan Price cap
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
130.0
3.879
504.27
INVOICE TOTAL
$504.27
Due date
01/09/2026
Your price is fixed at $3.899 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10609
Invoice no. 704127
TEST RES CAP 04
AMOUNT DUE   $504.27
Due 01/09/2026
Form INV-14
Batch 20261210-01   27 of 61

--- page 28 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704128
Invoice date
12/10/2026
Account no.
10711
Terms
Net 30
DELIVERED TO
DELIVERY
TEST COM 05 DAY CARE
29 Lafayette Street
Bridgeport, CT 06604
Ticket no. 88242
Delivery date 12/04/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
276.4
3.769
1,041.75
CT sales tax 6.35%
66.15
INVOICE TOTAL
$1,107.90
Due date
01/09/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10711
Invoice no. 704128
TEST COM 05 DAY CARE
AMOUNT DUE   $1,107.90
Due 01/09/2026
Form INV-14
Batch 20261210-01   28 of 61

--- page 29 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704129
Invoice date
12/10/2026
Account no.
10440
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 12
Lot 9, Beardsley Park MHP
Bridgeport, CT 06610
Ticket no. 88243
Delivery date 12/04/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
K-1 Kerosene
50.0
4.799
239.95
Small delivery charge
35.00
INVOICE TOTAL
$274.95
Due date
01/09/2026
Pay $269.95 by 12/20/2026 and save 10 cents per gallon.
Use K-1 kerosene only in equipment rated for kerosene.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10440
Invoice no. 704129
TEST RES 12
AMOUNT DUE   $274.95
Due 01/09/2026
Form INV-14
Batch 20261210-01   29 of 61

--- page 30 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704130
Invoice date
12/10/2026
Account no.
10452
Terms
Due on receipt
DELIVERED TO
DELIVERY
TEST RES 15
540 Noble Avenue
Bridgeport, CT 06608
Ticket no. 88244
Delivery date 12/04/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
125.0
3.879
484.88
INVOICE TOTAL
$484.88
Due date
12/10/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10452
Invoice no. 704130
TEST RES 15
AMOUNT DUE   $484.88
Due 12/10/2026
Form INV-14
Batch 20261210-01   30 of 61

--- page 31 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704131
Invoice date
12/10/2026
Account no.
10510
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 04
733 Brooklawn Avenue
Bridgeport, CT 06604
Ticket no. 88245
Delivery date 12/04/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
140.0
3.649
510.86
INVOICE TOTAL
$510.86
Due date
01/09/2026
Your price is fixed at $3.649 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10510
Invoice no. 704131
TEST RES FIX 04
AMOUNT DUE   $510.86
Due 01/09/2026
Form INV-14
Batch 20261210-01   31 of 61

--- page 32 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704132
Invoice date
12/10/2026
Account no.
10714
Terms
Due on receipt
DELIVERED TO
DELIVERY
TEST COM 06 AUTO BODY
702 Hollister Avenue
Bridgeport, CT 06607
Ticket no. 88246
Delivery date 12/05/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
110.0
3.879
426.69
After-hours delivery charge
125.00
Prime and restart charge
49.00
CT sales tax 6.35%
27.09
INVOICE TOTAL
$627.78
Due date
12/10/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10714
Invoice no. 704132
TEST COM 06 AUTO BODY
AMOUNT DUE   $627.78
Due 12/10/2026
Form INV-14
Batch 20261210-01   32 of 61

--- page 33 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704133
Invoice date
12/10/2026
Account no.
10459
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 17
1934 Park Avenue
Bridgeport, CT 06604
Ticket no. 88247
Delivery date 12/05/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
60.0
3.879
232.74
After-hours delivery charge
125.00
Prime and restart charge
49.00
INVOICE TOTAL
$406.74
Due date
01/09/2026
Pay $400.74 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10459
Invoice no. 704133
TEST RES 17
AMOUNT DUE   $406.74
Due 01/09/2026
Form INV-14
Batch 20261210-01   33 of 61

--- page 34 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704134
Invoice date
12/10/2026
Account no.
10455
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 16
88 Unquowa Road
Fairfield, CT 06824
Ticket no. 88248
Delivery date 12/05/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
B20 Bioheat
144.2
3.959
570.89
INVOICE TOTAL
$570.89
Due date
01/09/2026
Pay $556.47 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10455
Invoice no. 704134
TEST RES 16
AMOUNT DUE   $570.89
Due 01/09/2026
Form INV-14
Batch 20261210-01   34 of 61

--- page 35 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704135
Invoice date
12/10/2026
Account no.
10462
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 18
27 Judson Place
Bridgeport, CT 06610
Ticket no. 88249
Delivery date 12/07/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
159.9
3.799
607.46
INVOICE TOTAL
$607.46
Due date
01/09/2026
Pay $591.47 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10462
Invoice no. 704135
TEST RES 18
AMOUNT DUE   $607.46
Due 01/09/2026
Form INV-14
Batch 20261210-01   35 of 61

--- page 36 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704136
Invoice date
12/10/2026
Account no.
10612
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES CAP 05
366 Jackson Avenue
Bridgeport, CT 06606
Ticket no. 88250
Delivery date 12/07/2026
Price plan Price cap
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
171.4
3.879
664.86
INVOICE TOTAL
$664.86
Your price is fixed at $3.999 per gallon through 04/30/2027, up to your contract gallons.
BUDGET PLAN - THIS IS NOT A BILL. Please pay your regular monthly budget amount.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10612
Invoice no. 704136
TEST RES CAP 05
BUDGET PLAN - DO NOT PAY
Form INV-14
Batch 20261210-01   36 of 61

--- page 37 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704137
Invoice date
12/10/2026
Account no.
10524
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 08
325 Lindley Street
Bridgeport, CT 06606
Ticket no. 88251
Delivery date 12/07/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
166.0
3.849
638.93
INVOICE TOTAL
$638.93
Due date
01/09/2026
Pay $622.33 by 12/20/2026 and save 10 cents per gallon.
Your price agreement ended on 11/30/2026. Call the office about current plans.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10524
Invoice no. 704137
TEST RES FIX 08
AMOUNT DUE   $638.93
Due 01/09/2026
Form INV-14
Batch 20261210-01   37 of 61

--- page 38 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704138
Invoice date
12/10/2026
Account no.
10717
Terms
Net 30
DELIVERED TO
DELIVERY
TEST COM 07 BOATYARD
One Bostwick Avenue
Bridgeport, CT 06605
Ticket no. 88252
Delivery date 12/07/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
K-1 Kerosene
100.0
4.829
482.90
Small delivery charge
35.00
CT sales tax 6.35%
30.66
INVOICE TOTAL
$548.56
Due date
01/09/2026
Use K-1 kerosene only in equipment rated for kerosene.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10717
Invoice no. 704138
TEST COM 07 BOATYARD
AMOUNT DUE   $548.56
Due 01/09/2026
Form INV-14
Batch 20261210-01   38 of 61

--- page 39 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704139
Invoice date
12/10/2026
Account no.
10520
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 07
151 Knapps Highway
Fairfield, CT 06825
Ticket no. 88253
Delivery date 12/07/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
B20 Bioheat
133.5
3.749
500.49
INVOICE TOTAL
$500.49
Due date
01/09/2026
Your price is fixed at $3.749 per gallon through 04/30/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10520
Invoice no. 704139
TEST RES FIX 07
AMOUNT DUE   $500.49
Due 01/09/2026
Form INV-14
Batch 20261210-01   39 of 61

--- page 40 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704140
Invoice date
12/10/2026
Account no.
10720
Terms
Net 30
DELIVERED TO
DELIVERY
TEST COM FIX 01 OFFICE
3030 Main Street
Bridgeport, CT 06606
Ticket no. 88254
Delivery date 12/07/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
421.8
3.549
1,496.97
Prime and restart charge
49.00
CT sales tax 6.35%
95.06
INVOICE TOTAL
$1,641.03
Due date
01/09/2026
Your price is fixed at $3.549 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10720
Invoice no. 704140
TEST COM FIX 01 OFFICE
AMOUNT DUE   $1,641.03
Due 01/09/2026
Form INV-14
Batch 20261210-01   40 of 61

--- page 41 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704141
Invoice date
12/10/2026
Account no.
10701
Terms
Net 10
DELIVERED TO
DELIVERY
TEST COM 01 BAKERY
1055 East Main Street
Bridgeport, CT 06608
Ticket no. 88255
Delivery date 12/07/2026
Price plan Daily posted price
Ref. invoice 703931
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
35.5
3.869
137.35
CT sales tax 6.35%
8.72
INVOICE TOTAL
$146.07
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10701
Invoice no. 704141
TEST COM 01 BAKERY
AMOUNT DUE   $146.07
Form INV-14
Batch 20261210-01   41 of 61

--- page 42 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704142
Invoice date
12/10/2026
Account no.
10405
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 02
2217 Madison Avenue
Bridgeport, CT 06606
Ticket no. 88257
Delivery date 12/07/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
100.0
3.879
387.90
Small delivery charge
35.00
INVOICE TOTAL
$422.90
Due date
01/09/2026
Pay $412.90 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10405
Invoice no. 704142
TEST RES 02
AMOUNT DUE   $422.90
Due 01/09/2026
Form INV-14
Batch 20261210-01   42 of 61

--- page 43 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704143
Invoice date
12/10/2026
Account no.
10601
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES CAP 01
94 Pequot Avenue
Southport, CT 06890
Ticket no. 88258
Delivery date 12/08/2026
Price plan Price cap
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
121.0
3.849
465.73
INVOICE TOTAL
$465.73
Due date
01/09/2026
Your price is fixed at $3.849 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10601
Invoice no. 704143
TEST RES CAP 01
AMOUNT DUE   $465.73
Due 01/09/2026
Form INV-14
Batch 20261210-01   43 of 61

--- page 44 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704144
Invoice date
12/10/2026
Account no.
10513
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 05
8 Booth Hill Road
Shelton, CT 06484
Ticket no. 88259
Delivery date 12/08/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
126.9
3.599
456.71
INVOICE TOTAL
$456.71
Your price is fixed at $3.599 per gallon through 05/31/2027, up to your contract gallons.
BUDGET PLAN - THIS IS NOT A BILL. Please pay your regular monthly budget amount.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10513
Invoice no. 704144
TEST RES FIX 05
BUDGET PLAN - DO NOT PAY
Form INV-14
Batch 20261210-01   44 of 61

--- page 45 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704145
Invoice date
12/10/2026
Account no.
10423
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 07
34 Strawberry Hill Road
Trumbull, CT 06611
Ticket no. 88260
Delivery date 12/08/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
134.4
3.949
530.75
INVOICE TOTAL
$530.75
BUDGET PLAN - THIS IS NOT A BILL. Please pay your regular monthly budget amount.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10423
Invoice no. 704145
TEST RES 07
BUDGET PLAN - DO NOT PAY
Form INV-14
Batch 20261210-01   45 of 61

--- page 46 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704146
Invoice date
12/10/2026
Account no.
10411
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 04
905 Huntington Turnpike
Bridgeport, CT 06610
Ticket no. 88261
Delivery date 12/08/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
100.0
3.829
382.90
INVOICE TOTAL
$382.90
Due date
01/09/2026
Pay $372.90 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10411
Invoice no. 704146
TEST RES 04
AMOUNT DUE   $382.90
Due 01/09/2026
Form INV-14
Batch 20261210-01   46 of 61

--- page 47 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704147
Invoice date
12/10/2026
Account no.
10615
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES CAP 06
12 Soundview Avenue
Shelton, CT 06484
Ticket no. 88262
Delivery date 12/08/2026
Price plan Price cap
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
B20 Bioheat
188.0
3.979
748.05
INVOICE TOTAL
$748.05
Due date
01/09/2026
Your price is fixed at $3.979 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10615
Invoice no. 704147
TEST RES CAP 06
AMOUNT DUE   $748.05
Due 01/09/2026
Form INV-14
Batch 20261210-01   47 of 61

--- page 48 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704148
Invoice date
12/10/2026
Account no.
10703
Terms
Net 30
DELIVERED TO
DELIVERY
TEST COM 02 MACHINE SHOP
480 Barnum Avenue, Building C,
Bridgeport, CT 06608
Ticket no. 88263
Delivery date 12/08/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
300.0
3.889
1,166.70
CT sales tax 6.35%
74.09
INVOICE TOTAL
$1,240.79
Due date
01/09/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10703
Invoice no. 704148
TEST COM 02 MACHINE SHOP
AMOUNT DUE   $1,240.79
Due 01/09/2026
Form INV-14
Batch 20261210-01   48 of 61

--- page 49 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704149
Invoice date
12/10/2026
Account no.
10418
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES 06
1290 Stratford Avenue, Rear Ho
Bridgeport, CT 06607
Ticket no. 88264
Delivery date 12/08/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
90.0
3.879
349.11
Small delivery charge
35.00
INVOICE TOTAL
$384.11
Due date
01/09/2026
Pay $375.11 by 12/20/2026 and save 10 cents per gallon.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10418
Invoice no. 704149
TEST RES 06
AMOUNT DUE   $384.11
Due 01/09/2026
Form INV-14
Batch 20261210-01   49 of 61

--- page 50 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704150
Invoice date
12/10/2026
Account no.
10510
Terms
Net 30
DELIVERED TO
DELIVERY
TEST RES FIX 04
733 Brooklawn Avenue
Bridgeport, CT 06604
Ticket no. 88265
Delivery date 12/08/2026
Price plan Fixed price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
150.0
3.649
547.35
INVOICE TOTAL
$547.35
Due date
01/09/2026
Your price is fixed at $3.649 per gallon through 05/31/2027, up to your contract gallons.
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10510
Invoice no. 704150
TEST RES FIX 04
AMOUNT DUE   $547.35
Due 01/09/2026
Form INV-14
Batch 20261210-01   50 of 61

--- page 51 of 61 ---
Long Hill Oil Co.
410 Howard Avenue, Bridgeport, CT 06605
Office 203-555-0140   |   DEALER 014 - TEST
INVOICE
Invoice no.
704151
Invoice date
12/10/2026
Account no.
10416
Terms
Due on receipt
DELIVERED TO
DELIVERY
TEST RES 05
77 Alice Street
Bridgeport, CT 06606
Ticket no. 88266
Delivery date 12/09/2026
Price plan Daily posted price
DESCRIPTION
GALLONS
PRICE/GAL
AMOUNT
No. 2 ULSHO Heating Oil (B10)
110.0
3.949
434.39
INVOICE TOTAL
$434.39
Due date
12/10/2026
No heat? Call 203-555-0144 any time, day or night.
Detach and return this portion with your payment
Account no. 10416

… (the rest is in the original file)
```

## release\_notes\_8.4.0-rc2.txt

[Open the file](inputs/release_notes_8.4.0-rc2.txt) · text, 2 KB

```
BulkLedger 8.4.0 - release notes, internal
Release candidate 2, build 8.4.0.2217, December 9, 2026
Compiled by Jeremy Lindqvist, Development

INVOICING
  BL-3307  Late tickets. Tickets now carry a posting date (POST_DATE) as well as
           the delivery date, so tickets turned in after the route closes can be
           entered the next business day without reopening the old day.
  BL-3312  Batch speed. Contracts are read once at the start of INVBATCH and kept
           in a batch cache; balances are written back at the end of the job.
           A 2,000-ticket batch drops from 14 minutes to just under 3.
  BL-3319  Small delivery charge threshold moved from code to dealer settings
           (SDF_GALLONS).
  BL-3324  SDF, AHD and PRM moved out of the fuel line into their own charge
           fields, in the database and in the export.

PRINTING
  BL-3330  New invoice form INV-14 replaces INV-11. Built from scratch in the new
           report designer. Prints from the invoice export plus the account and
           contract records. Message texts are now held in the form and picked by
           message code.

FIXED SINCE RC1
  BL-3341  INVBATCH stopped when an account had no tax certificate date.
  BL-3344  Held tickets were counted as invoiced in the job summary.
  BL-3346  Over-contract line missing from the INV-14 print.

NOT CHANGED IN 8.4.0
  Statements, budget plan recalculation, degree-day scheduling, credit card posting.

Database changes: TICKET.POST_DATE (date, not null), INVOICE.SDF_AMT, INVOICE.AHD_AMT,
INVOICE.PRM_AMT (decimal 9,2). Upgrade script 840_0017.sql.
```
