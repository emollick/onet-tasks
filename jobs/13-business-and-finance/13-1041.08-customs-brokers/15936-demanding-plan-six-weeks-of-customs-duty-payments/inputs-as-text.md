# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TS-14\_duty\_payment\_procedure.docx

[Open the file](inputs/TS-14_duty_payment_procedure.docx) · Word document, 38 KB

#### Duty and tax payment: desk procedure TS-14

Foxhall Trade Services LLC (filer code F7X). Revised December 2, 2025. Owner: Madison Lee.

##### 1. Who pays from where

| Code                    | Importer of record                | Payer unit | Account | Remarks                                                                                                                                                                 |
|-------------------------|-----------------------------------|------------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FCI                     | Foxhall Cellars Import Co.        | 710221     | ...3318 | Approved for deferred payment of internal revenue tax (19 CFR 24.4), semimonthly                                                                                        |
| FTW                     | Foxhall Tableware LLC             | 710222     | ...3318 |                                                                                                                                                                         |
| FKE                     | Foxhall Kitchen Equipment LLC     | 710223     | ...3318 | AD/CVD entries: see section 4                                                                                                                                           |
| FLU                     | Bay Ridge Linen & Uniform Co.     | 710244     | ...3318 | Acquired September 2025. Entries are filed by Tidewater Gateway (filer T4V) and paid on Tidewater's own unit, T4V-088. Unit 710244 opened with CBP 12/01, not yet used. |
| CSW, UMC, GRI, PCW, AMR | Outside clients of Trade Services | 710230     | ...4417 | One statement and one debit for all clients                                                                                                                             |

Account ...3318 is a zero-balance account. What CBP takes from it comes out of operating account ...2260 the same day.

##### 2. Entry register fields

| Field       | Meaning                                                                                     |
|-------------|---------------------------------------------------------------------------------------------|
| stmt_type   | P = periodic monthly statement. D = single daily statement.                                 |
| psm         | Month in which the periodic statement is to be paid, 01 = January. Keyed by the entry desk. |
| stmt_status | PAID, SCHEDULED, or NOT ON STMT (accepted by CBP, not on any statement)                     |
| collected   | Date CBP shows the statement collected                                                      |
| stmt_amount | Everything payable on the statement. Includes IRT only where irt_deferred is N.             |
| irt_paid    | Date deferred tax was paid                                                                  |

##### 3. How each item is paid

| Item                          | Method                                                                                                            | Cut-off                                       |
|-------------------------------|-------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| Monthly and daily statements  | ACH debit by payer unit. CBP debits on the due date.                                                              | Authorize by 3:00 PM the business day before  |
| Deferred internal revenue tax | Fedwire from ...2260 with the semimonthly entry list. One wire per period.                                        | Treasury needs the request by noon on the day |
| CBP bills                     | Fedwire from ...2260, bill number in the reference                                                                | Same                                          |
| Entries not on a statement    | Fedwire from the importer's account, entry numbers in the reference, copy to CBP collections at the port of entry | Same                                          |

##### 4. Antidumping and countervailing entries

Type 03 entries stay on single daily statements (D). That is our undertaking to the surety, dated March 2024, and it is not ours to change.

##### 5. Changing a statement

The filer of the entry can add it to, move it between, or take it off a statement, and can change the payer unit, by ABI statement update. Updates for a monthly statement close at 5:00 PM on the 10th working day of the month. The preliminary monthly statement prints on the 11th. After it prints an entry can still be deleted, until the payment is authorized, but nothing can be added.

Only the filer can do this. For T4V entries that means asking Tidewater in writing.

##### 6. Release

Trade Services prepares. The CFO approves. Treasury funds and releases. Nothing over \$50,000 goes without the CFO's signature on the schedule.

## austin\_order\_terms.eml

[Open the file](inputs/austin_order_terms.eml) · email, 2 KB

```
From: Joyce Austin <joyce.austin@foxhallsupplygroup.com>
To: Madison Lee <madison.lee@foxhallsupplygroup.com>
Cc: Michael Howell <michael.howell@foxhallsupplygroup.com>
Date: Sun, 11 Jan 2026 16:22:00 -0500
Subject: Bonded orders: what it costs us if one slips

Madison,

You asked what a late order costs. This is by customer, for the orders on Michael's list.

Contract accounts charge us per case for each business day the delivery lands after the need-by date:

  Beltway Beverage Markets        $0.30
  Monument Hotels                 $0.55
  Chesapeake Steakhouse Group     $0.80
  Arlington Package Stores        $0.20
  Shenandoah Resorts              $0.40
  Capital Crest Hotels            $0.50

On or before the need-by date costs nothing, and they don't mind when inside that. They count a delivery day the same way we do: no weekends, no federal holidays.

The Anacostia gala is different. If the Cognac isn't there Friday they buy it locally and we lose the sale, so the cost is the whole margin. Same for the Reserve auction in February.

Two things Michael's list won't show. Capital Crest rang on Friday: the hotel is shut for floor work and the loading dock is closed through February 9. They want order 4482 on the 10th now, not the 2nd, and nothing before that. No charge either way. Order 4493 hasn't changed. And the Champagne for Beltway is their Valentine's display. February 6 is a real date. Any day up to then suits them.

Please don't split orders. The contracts count a short delivery as late in full.

On the CBMA money, the Q4 claim is $388,214 and we'd like to see it this month. I told Lars the same.

Joyce

Joyce Austin
General Manager, Foxhall Cellars Import Co.
```

## bonded\_withdrawal\_plan\_rev0109.xlsx

[Open the file](inputs/bonded_withdrawal_plan_rev0109.xlsx) · Excel workbook, 12 KB

**Sheet: Planned withdrawals**

| Bonded warehouse, Landover MD (FIRMS N418) - planned withdrawals for consumption, type 31 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M. Howell, rev. 01/09/2026. Importer: Foxhall Cellars Import Co. Duty, MPF and IRT as confirmed by Trade Services. |   |   |   |   |   |   |   |   |   |   |   |
| Order | Lot | Product | Cases | Planned withdrawal | Customer | Transit, business days | Customer need-by | Duty | MPF | IRT | Gross margin per case |
| 4471 | BW-2309-A | Blended Scotch 12x750 40% | 5200 | 2026-01-14 | Beltway Beverage Markets | 1 | 2026-01-21 | 35880 | 651.5 | 133523 | 14 |
| 4472 | BW-2402-C | Cognac VSOP 12x750 40% | 1900 | 2026-01-15 | Anacostia Winter Gala (event) | 1 | 2026-01-16 | 40470 | 394.9 | 48787.7 | 39 |
| 4473 | BW-2311-B | Irish whiskey 12x750 40% | 4400 | 2026-01-15 | Arlington Package Stores | 1 | 2026-01-16 | 50160 | 651.5 | 112982 | 16 |
| 4474 | BW-2404-A | London dry gin 12x750 40% | 6100 | 2026-01-15 | Monument Hotels | 1 | 2026-01-16 | 35380 | 651.5 | 156632 | 13 |
| 4475 | BW-2406-D | Champagne brut NV 12x750 12% | 9000 | 2026-01-14 | Beltway Beverage Markets | 1 | 2026-02-06 | 302400 | 651.5 | 72752.9 | 31 |
| 4476 | BW-2410-B | Tequila blanco 12x750 40% | 3000 | 2026-01-14 | Chesapeake Steakhouse Group | 1 | 2026-01-15 | 0 | 0 | 77032.4 | 22 |
| 4477 | BW-2407-A | Rioja crianza 12x750 13.5% | 8000 | 2026-01-15 | Shenandoah Resorts | 2 | 2026-01-23 | 56800 | 651.5 | 20351.8 | 11 |
| 4478 | BW-2405-B | Vodka 12x750 40% | 8300 | 2026-01-15 | Monument Hotels | 1 | 2026-01-16 | 67230 | 651.5 | 213123 | 12 |
| 4479 | BW-2309-B | Single malt Scotch 12x750 43% | 7200 | 2026-01-22 | Beltway Beverage Markets | 1 | 2026-01-26 | 102240 | 651.5 | 198744 | 19 |
| 4480 | BW-2405-C | Vodka 12x750 40% | 6000 | 2026-01-21 | Monument Hotels | 1 | 2026-01-23 | 48600 | 651.5 | 154065 | 12 |
| 4481 | BW-2412-A | Japanese whisky 12x750 43% | 3600 | 2026-01-29 | Beltway Beverage Markets | 1 | 2026-02-04 | 81360 | 651.5 | 99372.1 | 35 |
| 4482 | BW-2403-A | Aged rum, Guyana 12x750 40% | 5400 | 2026-01-30 | Capital Crest Hotels | 1 | 2026-02-02 | 39960 | 651.5 | 138658 | 15 |
| 4483 | BW-2404-B | London dry gin 12x750 40% | 4000 | 2026-01-28 | Monument Hotels | 1 | 2026-01-30 | 23200 | 651.5 | 102711 | 13 |
| 4484 | BW-2402-D | Cognac VS 12x750 40% | 2500 | 2026-01-27 | Shenandoah Resorts | 2 | 2026-01-29 | 42000 | 519.6 | 64193.8 | 33 |
| 4485 | BW-2408-B | Chianti classico 12x750 13.5% | 12000 | 2026-01-26 | Shenandoah Resorts | 2 | 2026-02-04 | 122400 | 651.5 | 30527.7 | 12 |
| 4486 | BW-2409-A | Prosecco DOC 12x750 11% | 7500 | 2026-01-29 | Arlington Package Stores | 1 | 2026-01-30 | 69750 | 651.5 | 60627.4 | 9 |
| 4487 | BW-2410-C | Tequila reposado 12x750 40% | 4800 | 2026-01-30 | Chesapeake Steakhouse Group | 1 | 2026-02-02 | 0 | 0 | 123252 | 24 |
| 4488 | BW-2311-C | Irish whiskey 12x750 40% | 3300 | 2026-01-30 | Arlington Package Stores | 1 | 2026-02-02 | 37620 | 651.5 | 84735.4 | 16 |
| 4489 | BW-2101-F | Bas-Armagnac 20 yr 12x750 42% | 2600 | 2026-02-03 | Foxhall Reserve Auction (Feb 12) | 1 | 2026-02-10 | 115700 | 540.38 | 70100.1 | 96 |
| 4490 | BW-2309-C | Blended Scotch 12x750 40% | 4100 | 2026-02-04 | Beltway Beverage Markets | 1 | 2026-02-06 | 28290 | 651.5 | 105278 | 14 |
| 4491 | BW-2404-C | London dry gin 12x750 40% | 3500 | 2026-02-05 | Monument Hotels | 1 | 2026-02-09 | 20300 | 651.5 | 89870.9 | 13 |
| 4492 | BW-2407-B | Rioja crianza 12x750 13.5% | 6500 | 2026-02-09 | Shenandoah Resorts | 2 | 2026-02-12 | 46150 | 651.5 | 16535.9 | 11 |
| 4493 | BW-2403-B | Aged rum, Guyana 12x750 40% | 2800 | 2026-02-10 | Capital Crest Hotels | 1 | 2026-02-12 | 20720 | 581.95 | 71896.9 | 15 |
| 4494 | BW-2405-D | Vodka 12x750 40% | 3900 | 2026-02-12 | Chesapeake Steakhouse Group | 1 | 2026-02-17 | 31590 | 651.5 | 100143 | 12 |
| Total |   |   | 125600 |   |   |   |   | 1418200 | 13763.8 | 2,345,897.16 |   |
| Orders leave the dock the day they are withdrawn. Warehouse and trucks do not work weekends or federal holidays. Orders ship complete. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Lots on hand**

| Lot | Warehouse entry (type 21) | Product | Imported | Cases received | Cases on hand | Bay |
|---|---|---|---|---|---|---|
| BW-2101-F | F7X-2227129-2 | Bas-Armagnac 20 yr 12x750 42% | 2021-01-29 | 7900 | 2600 | C12 |
| BW-2102-A | F7X-2350203-4 | Calvados hors d'age 12x750 42% | 2021-02-24 | 1200 | 640 | D12 |
| BW-2106-B | F7X-2417674-7 | Bas-Armagnac 15 yr 12x750 42% | 2021-06-17 | 900 | 310 | C02 |
| BW-2203-A | F7X-2575951-7 | Port, 20 yr tawny 12x750 20% | 2022-03-09 | 2400 | 1150 | C26 |
| BW-2211-C | F7X-2638319-2 | Single malt Scotch 18 yr 12x750 43% | 2022-11-21 | 1500 | 480 | D24 |
| BW-2306-A | F7X-2747649-0 | Mezcal joven 12x750 42% | 2023-06-14 | 3200 | 2075 | A29 |
| BW-2309-A | F7X-2813773-7 | Blended Scotch 12x750 40% | 2023-09-22 | 11300 | 6800 | B40 |
| BW-2309-B | F7X-2899531-6 | Single malt Scotch 12x750 43% | 2023-09-11 | 13330 | 8430 | A16 |
| BW-2309-C | F7X-3020113-3 | Blended Scotch 12x750 40% | 2023-09-08 | 8440 | 5140 | C33 |
| BW-2311-B | F7X-3126616-8 | Irish whiskey 12x750 40% | 2023-11-17 | 14270 | 5970 | C30 |
| BW-2311-C | F7X-3200778-5 | Irish whiskey 12x750 40% | 2023-11-12 | 8310 | 3710 | C19 |
| BW-2402-C | F7X-3265579-9 | Cognac VSOP 12x750 40% | 2024-02-25 | 5210 | 4910 | D06 |
| BW-2402-D | F7X-3352905-0 | Cognac VS 12x750 40% | 2024-02-08 | 7350 | 3650 | C33 |
| BW-2403-A | F7X-3492967-1 | Aged rum, Guyana 12x750 40% | 2024-03-07 | 6370 | 6370 | C10 |
| BW-2403-B | F7X-3597526-9 | Aged rum, Guyana 12x750 40% | 2024-03-22 | 5630 | 4830 | C35 |
| BW-2404-A | F7X-3669594-0 | London dry gin 12x750 40% | 2024-04-04 | 8600 | 7200 | C21 |
| BW-2404-B | F7X-3769724-2 | London dry gin 12x750 40% | 2024-04-03 | 8070 | 5370 | B06 |
| BW-2404-C | F7X-3911880-9 | London dry gin 12x750 40% | 2024-04-05 | 9290 | 5490 | B20 |
| BW-2405-B | F7X-4035291-8 | Vodka 12x750 40% | 2024-05-26 | 14900 | 9700 | B04 |
| BW-2405-C | F7X-4105902-5 | Vodka 12x750 40% | 2024-05-08 | 8360 | 6660 | D03 |
| BW-2405-D | F7X-4197010-6 | Vodka 12x750 40% | 2024-05-12 | 9910 | 6010 | C17 |
| BW-2406-D | F7X-4316734-7 | Champagne brut NV 12x750 12% | 2024-06-14 | 14800 | 11700 | D10 |
| BW-2407-A | F7X-4384035-6 | Rioja crianza 12x750 13.5% | 2024-07-21 | 9670 | 9570 | A32 |
| BW-2407-B | F7X-4487837-1 | Rioja crianza 12x750 13.5% | 2024-07-22 | 9800 | 9800 | B09 |
| BW-2408-B | F7X-4643737-4 | Chianti classico 12x750 13.5% | 2024-08-13 | 20210 | 13310 | B27 |
| BW-2409-A | F7X-4717713-6 | Prosecco DOC 12x750 11% | 2024-09-24 | 11140 | 8840 | B28 |
| BW-2410-B | F7X-4826602-9 | Tequila blanco 12x750 40% | 2024-10-15 | 7380 | 6080 | B04 |
| BW-2410-C | F7X-4941736-5 | Tequila reposado 12x750 40% | 2024-10-25 | 11000 | 6100 | C10 |
| BW-2412-A | F7X-5061131-0 | Japanese whisky 12x750 43% | 2024-12-22 | 12660 | 7060 | B34 |
| BW-2501-B | F7X-5180577-0 | Vermouth rosso 12x750 16% | 2025-01-23 | 5000 | 3910 | D21 |
| BW-2504-A | F7X-5303366-0 | Aperitivo 12x750 11% | 2025-04-10 | 6000 | 5200 | C19 |

## cash\_forecast\_jan-feb\_2026.xlsx

[Open the file](inputs/cash_forecast_jan-feb_2026.xlsx) · Excel workbook, 14 KB

**Sheet: Daily**

| Foxhall Hospitality Supply Group - 7-week cash forecast |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prepared L. Marquez, Treasury, Fri 01/09/2026 5:40 PM. USD. Receipts positive, payments negative. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | 2026-01-12 | 2026-01-13 | 2026-01-14 | 2026-01-15 | 2026-01-16 | 2026-01-20 | 2026-01-21 | 2026-01-22 | 2026-01-23 | 2026-01-26 | 2026-01-27 | 2026-01-28 | 2026-01-29 | 2026-01-30 | 2026-02-02 |
| Opening cash, all accounts | 3,575,068.96 | 3,666,633.21 | 3,776,645.42 | 4,022,095.23 | 4,106,010.25 | 3,184,372.30 | 3,391,408.28 | 3,651,435.90 | 4,039,532.18 | 1,732,174.93 | 1,988,162.18 | 2,178,153.87 | 2,756,338.97 | 2,837,525.84 | 2,743,023.01 |
| Trade collections | 2,868,664.25 | 2,252,512.21 | 2,892,449.81 | 2,622,044.28 | 2,620,502.60 | 2,562,874.18 | 2,079,827.62 | 2,569,696.28 | 2,379,242.75 | 2,847,887.25 | 2,259,491.69 | 2,123,971.10 | 2,255,486.87 | 2,499,501.29 | 2601202 |
| TTB refund - CBMA Q4, Cellars |   |   |   |   |   |   |   |   |   |   |   | 388214 |   |   |   |
| Payroll &amp; payroll tax |   |   |   |   | -1,618,240.55 |   |   |   |   |   |   |   |   | -1,631,904.12 |   |
| AP vendor run | -2777100 | -2142500 | -2647000 | -2302000 | -1923900 | -2184500 | -1819800 | -2181600 | -1686600 | -2591900 | -2069500 | -1934000 | -2174300 | -962100 | -1980200 |
| Rent &amp; equipment leases |   |   |   |   |   |   |   |   |   |   |   |   |   |   | -412500 |
| Tidewater Gateway - duty advance, Linen |   |   |   | -236129 |   |   |   |   |   |   |   |   |   |   |   |
| CBP claim 2026-1303-200417, Kitchen (AP, per notice) |   |   |   |   |   | -171338 |   |   |   |   |   |   |   |   |   |
| Customs duty &amp; tax - placeholder |   |   |   |   |   |   |   |   | -3000000 |   |   |   |   |   |   |
| Net movement | 91564.2 | 110012 | 245450 | 83915 | -921638 | 207036 | 260028 | 388096 | -2,307,357.25 | 255987 | 189992 | 578185 | 81186.9 | -94502.8 | 208502 |
| Closing cash, all accounts | 3,666,633.21 | 3,776,645.42 | 4,022,095.23 | 4,106,010.25 | 3,184,372.30 | 3,391,408.28 | 3,651,435.90 | 4,039,532.18 | 1,732,174.93 | 1,988,162.18 | 2,178,153.87 | 2,756,338.97 | 2,837,525.84 | 2,743,023.01 | 2,951,525.01 |
| Revolver drawn/(repaid) - not assumed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trade collections and AP run are Treasury estimates agreed with AR and AP on 01/08. AP run excludes every CBP item; those have their own lines above. Revolver interest and fees are inside the AP run. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Accounts**

| Federal Triangle Bank, N.A. - ledger balances, close of 01/09/2026 |   |   |   |
|---|---|---|---|
| Account | Title | Balance | Use |
| ...2260 | Foxhall Hospitality Supply Group - Operating concentration | 3,318,406.17 | Funds all zero-balance accounts nightly |
| ...3318 | Foxhall - Customs duty ZBA | 0 | ACH debit by CBP, payer units 710221-223 and 710244 |
| ...3326 | Foxhall - Payroll ZBA | 0 |   |
| ...3334 | Foxhall - AP disbursement ZBA | 0 |   |
| ...4417 | Foxhall Trade Services LLC - Client Duty Deposits | 256663 | Payer unit 710230 |
|   | Total | 3,575,068.96 |   |
| Revolver | Commitment | 15000000 |   |
|   | Drawn 01/09/2026 | 13750000 |   |
|   | Available | 1250000 |   |

**Sheet: Assumptions**

| Line | Basis |   |   |
|---|---|---|---|
| TTB refund - CBMA Q4, Cellars | Amount from J. Austin. Claim goes to TTB the week of 01/19. Put in for 01/28. |   |   |
| Tidewater Gateway | Their advance request dated 01/09. February figure is my estimate. |   |   |
| CBP claim 2026-1303-200417 | L. Ford set this up in AP from the notice, pay date 01/20. |   |   |
| Customs duty &amp; tax | Round numbers until Trade Services gives me the real ones. |   |   |
| CBMA refund history (Cellars) |   |   |   |
| Quarter | Claim filed | Refund received | Amount |
| 2025 Q1 | 2025-04-16 | 2025-06-25 | 301772 |
| 2025 Q2 | 2025-07-15 | 2025-09-19 | 344096 |
| 2025 Q3 | 2025-10-14 | 2025-12-30 | 362480 |

## cbp\_notices\_received.pdf

[Open the file](inputs/cbp_notices_received.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
U.S. CUSTOMS AND BORDER PROTECTION
Bill for Supplemental Duties, Taxes, Fees and Interest
Bill number
Bill date
Late payment date
Importer number
52841176
12/17/2025
01/16/2026
52-2188403KE
Debtor: Foxhall Kitchen Equipment LLC, 2140 New York Avenue NE, Washington, DC 20002
Reference: Liquidation 12/12/2025, Center 02, Baltimore (1303)
Description
Amount (USD)
Entry F7X-5520861-3, type 01, liquidated 12/12/2025, rate advance, duty (Kitchen,
refrigerated prep tables)
221,904.55
Interest, 19 U.S.C. 1505(c)
16,512.15
AMOUNT DUE
238,416.70
Payment must be received at the location designated on this bill on or before the late payment date. If it is not, interest is
charged on the principal amount by 30-day periods until paid (19 CFR 24.3a). Show the bill number on the payment.
Supplemental duties may be protested within 180 days after liquidation (19 U.S.C. 1514). A protest does not stay interest.

--- page 2 of 3 ---
U.S. CUSTOMS AND BORDER PROTECTION
Bill for Interest
Bill number
Bill date
Late payment date
Importer number
52907733
01/07/2026
02/06/2026
52-2188402TW
Debtor: Foxhall Tableware LLC, 2140 New York Avenue NE, Washington, DC 20002
Reference: Baltimore (1303)
Description
Amount (USD)
Interest, 19 U.S.C. 1505(c), on post summary correction to entry F7X-5788104-7. Duty paid
12/02/2025.
1,912.44
AMOUNT DUE
1,912.44
Payment must be received at the location designated on this bill on or before the late payment date. If it is not, interest is
charged on the principal amount by 30-day periods until paid (19 CFR 24.3a). Show the bill number on the payment.
Supplemental duties may be protested within 180 days after liquidation (19 U.S.C. 1514). A protest does not stay interest.

--- page 3 of 3 ---
DEPARTMENT OF HOMELAND SECURITY
U.S. Customs and Border Protection
Notice of Penalty or Liquidated Damages Incurred and Demand for
Payment
Case number
Port
Date of notice
Bond
2026-1303-200417
1303 Baltimore
12/11/2025
Continuous, activity code 1
To: Foxhall Kitchen Equipment LLC, 2140 New York Avenue NE, Washington, DC 20002. Copy: surety
Demand is hereby made for payment of $171,338.20, representing liquidated damages assessed against you
for breach of bond as set forth below.
Entry
Law or regulation
Breach
Estimated duties
Paid
F7X-5467290-1
19 CFR 142.15;
113.62
Estimated duties deposited late.
Due 08/21/2025, received
08/28/2025.
85,669.10
08/28/2025
Assessed at two times the estimated duties, taxes and fees not timely deposited.
If you feel there are extenuating circumstances, you have the right to object to the above action. Your petition
should explain why you should not be penalized for the cited violation. Write the petition as a letter or in legal
form; submit it to the Fines, Penalties and Forfeitures Officer at the port above.
Unless the amount herein demanded is paid or a petition for relief is filed within 60 days from the date hereof,
further action will be taken in connection with your bond or the matter will be referred for collection.
Received FHSG mail room 12/16/2025. Routed: AP (L. Ford).
```

## client\_duty\_deposits\_ledger.xlsx

[Open the file](inputs/client_duty_deposits_ledger.xlsx) · Excel workbook, 8 KB

**Sheet: Ledger 4417**

| Foxhall Trade Services LLC - Client Duty Deposits, account ...4417 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Ledger through 01/09/2026. Agrees to bank. |   |   |   |   |   |   |
| Date | Client | Detail | Reference | In | Out | Account balance |
| 2025-11-28 | Corcoran Street Wine Merchants | Balance brought forward |   | 812.44 |   | 812.44 |
| 2025-11-28 | Union Market Cheese Co. | Balance brought forward |   | 1506.2 |   | 2318.64 |
| 2025-11-28 | Georgetown Rug &amp; Interiors | Balance brought forward |   | 240.15 |   | 2558.79 |
| 2025-11-28 | Palisades Cycle Works | Balance brought forward |   | 388.71 |   | 2947.5 |
| 2025-11-28 | Adams Morgan Roasting Co. | Balance brought forward |   | 2205.63 |   | 5153.13 |
| 2025-12-05 | Georgetown Rug &amp; Interiors | Client deposit - Nov releases | DEP-4412 | 44641.5 |   | 49794.6 |
| 2025-12-08 | Corcoran Street Wine Merchants | Client deposit - Nov releases | DEP-4410 | 18902.2 |   | 68696.9 |
| 2025-12-08 | Georgetown Rug &amp; Interiors | Client check 2207 - entry F7X-6105442-7 | DEP-4416 | 18690.1 |   | 87386.9 |
| 2025-12-09 | Union Market Cheese Co. | Client deposit - Nov releases | DEP-4411 | 14642.3 |   | 102029 |
| 2025-12-10 | Palisades Cycle Works | Client deposit - Nov releases | DEP-4413 | 36416.2 |   | 138445 |
| 2025-12-11 | Adams Morgan Roasting Co. | Client deposit - Nov releases | DEP-4414 | 18713.2 |   | 157159 |
| 2025-12-16 | Georgetown Rug &amp; Interiors | Check 2207 returned NSF - entry taken off 2512 statement | RTN-0091 |   | 18690.1 | 138469 |
| 2025-12-19 | Corcoran Street Wine Merchants | Monthly statement 2512 - client share | F7X2302512M |   | 18262.2 | 120206 |
| 2025-12-19 | Union Market Cheese Co. | Monthly statement 2512 - client share | F7X2302512M |   | 13827.3 | 106379 |
| 2025-12-19 | Georgetown Rug &amp; Interiors | Monthly statement 2512 - client share | F7X2302512M |   | 44271.5 | 62107.6 |
| 2025-12-19 | Palisades Cycle Works | Monthly statement 2512 - client share | F7X2302512M |   | 35961.2 | 26146.4 |
| 2025-12-19 | Adams Morgan Roasting Co. | Monthly statement 2512 - client share | F7X2302512M |   | 18403.2 | 7743.13 |
| 2025-12-22 | Corcoran Street Wine Merchants | Brokerage fees to operating | FEE-12 |   | 640 | 7103.13 |
| 2025-12-22 | Union Market Cheese Co. | Brokerage fees to operating | FEE-12 |   | 815 | 6288.13 |
| 2025-12-22 | Georgetown Rug &amp; Interiors | Brokerage fees to operating | FEE-12 |   | 370 | 5918.13 |
| 2025-12-22 | Palisades Cycle Works | Brokerage fees to operating | FEE-12 |   | 455 | 5463.13 |
| 2025-12-22 | Adams Morgan Roasting Co. | Brokerage fees to operating | FEE-12 |   | 310 | 5153.13 |
| 2025-12-30 | Adams Morgan Roasting Co. | Client deposit - on account | DEP-4429 | 19500 |   | 24653.1 |
| 2026-01-02 | Corcoran Street Wine Merchants | Client deposit - on account | DEP-4430 | 26000 |   | 50653.1 |
| 2026-01-05 | Palisades Cycle Works | Client deposit - on account | DEP-4434 | 19693 |   | 70346.1 |
| 2026-01-06 | Union Market Cheese Co. | Client deposit - Dec releases + on account | DEP-4432 | 37030.2 |   | 107376 |
| 2026-01-06 | Adams Morgan Roasting Co. | Client deposit - Dec/Jan releases | DEP-4435 | 20269.5 |   | 127646 |
| 2026-01-07 | Corcoran Street Wine Merchants | Client deposit - Dec/Jan releases | DEP-4431 | 56350.6 |   | 183996 |
| 2026-01-08 | Georgetown Rug &amp; Interiors | Wire in - replaces check 2207, entry F7X-6105442-7 | WIR-0107 | 18690.1 |   | 202686 |
| 2026-01-09 | Georgetown Rug &amp; Interiors | Client deposit - Dec/Jan releases | DEP-4433 | 53976.3 |   | 256663 |

## credit\_agreement\_extract.pdf

[Open the file](inputs/credit_agreement_extract.pdf) · PDF, 3 KB

```
Second Amended and Restated Credit Agreement
Foxhall Hospitality Supply Group, Inc. and Federal Triangle Bank, N.A. Extract for Treasury use: Sections 1.1,
2.3, 2.5 and 6.12.
1.1 Definitions
"Business Day" means any day other than a Saturday, a Sunday or a day on which the Federal Reserve Bank
of Richmond is closed.
"Liquidity" means, at any time, the aggregate amount of Unrestricted Cash of the Loan Parties held in deposit
accounts with the Lender.
"Unrestricted Cash" means cash and cash equivalents of the Loan Parties that are not subject to any Lien
(other than Liens in favor of the Lender), and that are not held in escrow, in trust or otherwise for the account
or benefit of any other Person.
2.3 Borrowings
(a) Each Borrowing shall be in a principal amount of $250,000 or a whole multiple of it, and shall not exceed
the unused Commitment.
(b) The Borrower shall give notice of each Borrowing not later than 11:00 a.m., Eastern time, two Business
Days before the proposed funding date. The Lender shall credit the Borrower's operating account by 10:00
a.m. on the funding date.
(c) Interest accrues at Term SOFR plus 2.85% per annum, payable monthly in arrears.
2.5 Prepayments
The Borrower may prepay Borrowings on any Business Day, without premium, in multiples of $250,000.
Amounts prepaid may be reborrowed.
6.12 Minimum Liquidity
The Loan Parties shall not permit Liquidity to be less than $1,500,000 as of the close of business on any
Business Day. No cure period applies. A breach is an Event of Default, and the unused Commitment
terminates.
```

## entry\_register\_2026-01-12.csv

[Open the file](inputs/entry_register_2026-01-12.csv) · CSV table, 48 KB

| entry\_no | filer | importer | importer\_no | importer\_name | type | port | entry\_date | release\_date | summary\_filed | stmt\_type | psm | payer\_unit | stmt\_no | stmt\_status | collected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T4V-3381213-6 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-11-05 | 2025-11-05 | 2025-11-12 | P | 12 | T4V-088 | T4V0882512M | PAID | 2025-12-19 |
| T4V-3381214-4 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-11-10 | 2025-11-10 | 2025-11-13 | P | 12 | T4V-088 | T4V0882512M | PAID | 2025-12-19 |
| T4V-3381220-1 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-11-12 | 2025-11-12 | 2025-11-13 | P |   | T4V-088 |   | NOT ON STMT |   |
| T4V-3381224-3 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-11-13 | 2025-11-13 | 2025-11-18 | P | 12 | T4V-088 | T4V0882512M | PAID | 2025-12-19 |
| T4V-3381228-4 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-11-17 | 2025-11-17 | 2025-11-18 | P | 12 | T4V-088 | T4V0882512M | PAID | 2025-12-19 |
| T4V-3381231-8 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-11-19 | 2025-11-19 | 2025-11-20 | P |   | T4V-088 |   | NOT ON STMT |   |
| T4V-3381237-5 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-11-20 | 2025-11-20 | 2025-11-24 | P | 12 | T4V-088 | T4V0882512M | PAID | 2025-12-19 |
| T4V-3381246-6 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-11-21 | 2025-11-21 | 2025-11-28 | P |   | T4V-088 |   | NOT ON STMT |   |
| T4V-3381249-0 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-11-26 | 2025-11-26 | 2025-12-03 | P | 12 | T4V-088 | T4V0882512M | PAID | 2025-12-19 |
| T4V-3381255-7 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-12-01 | 2025-12-01 | 2025-12-08 | P | 01 | T4V-088 |   | SCHEDULED |   |
| T4V-3381262-3 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-12-08 | 2025-12-08 | 2025-12-10 | P | 01 | T4V-088 |   | SCHEDULED |   |
| T4V-3381265-6 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-12-10 | 2025-12-10 | 2025-12-16 | P | 01 | T4V-088 |   | SCHEDULED |   |
| T4V-3381274-8 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-12-15 | 2025-12-15 | 2025-12-16 | P | 01 | T4V-088 |   | SCHEDULED |   |
| T4V-3381275-5 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-12-17 | 2025-12-17 | 2025-12-29 | P | 01 | T4V-088 |   | SCHEDULED |   |
| T4V-3381276-3 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-12-17 | 2025-12-17 | 2025-12-22 | P | 01 | T4V-088 |   | SCHEDULED |   |
| T4V-3381283-9 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-12-17 | 2025-12-17 | 2025-12-18 | P | 01 | T4V-088 |   | SCHEDULED |   |
| T4V-3381291-2 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2025-12-29 | 2025-12-29 | 2025-12-30 | P | 01 | T4V-088 |   | SCHEDULED |   |
| T4V-3381300-1 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2026-01-02 | 2026-01-02 | 2026-01-05 | P | 02 | T4V-088 |   | SCHEDULED |   |
| T4V-3381306-8 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2026-01-05 | 2026-01-05 | 2026-01-06 | P | 02 | T4V-088 |   | SCHEDULED |   |
| T4V-3381315-9 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2026-01-08 | 2026-01-08 | 2026-01-09 | P | 02 | T4V-088 |   | SCHEDULED |   |
| T4V-3381320-9 | T4V | FLU | 54-1907738LU | Bay Ridge Linen &amp; Uniform Co. | 01 | 1401 | 2026-01-09 | 2026-01-09 | 2026-01-09 | P | 02 | T4V-088 |   | SCHEDULED |   |
| F7X-6104419-6 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1401 | 2025-11-05 | 2025-11-05 | 2025-11-13 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104426-1 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-05 | 2025-11-05 | 2025-11-13 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104433-7 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-06 | 2025-11-06 | 2025-11-10 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104437-8 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1401 | 2025-11-07 | 2025-11-07 | 2025-11-12 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104442-8 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 4601 | 2025-11-10 | 2025-11-10 | 2025-11-17 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104443-6 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 4601 | 2025-11-10 | 2025-11-10 | 2025-11-17 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104450-1 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-13 | 2025-11-13 | 2025-11-17 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104452-7 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-13 | 2025-11-13 | 2025-11-14 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104458-4 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-17 | 2025-11-17 | 2025-11-20 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104459-2 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-17 | 2025-11-17 | 2025-11-20 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104468-3 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-17 | 2025-11-17 | 2025-11-21 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104475-8 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-20 | 2025-11-20 | 2025-11-24 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104479-0 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 4601 | 2025-11-20 | 2025-11-20 | 2025-11-26 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104486-5 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-21 | 2025-11-21 | 2025-11-26 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104494-9 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 4601 | 2025-11-24 | 2025-11-24 | 2025-11-28 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104495-6 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-24 | 2025-11-24 | 2025-11-28 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104499-8 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-11-24 | 2025-11-24 | 2025-11-26 | P | 12 | 710221 | F7X2212512M | PAID | 2025-12-19 |
| F7X-6104677-9 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-02 | 2025-12-02 | 2025-12-08 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104679-5 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-02 | 2025-12-02 | 2025-12-04 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104685-2 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1401 | 2025-12-03 | 2025-12-03 | 2025-12-10 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104690-2 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1401 | 2025-12-04 | 2025-12-04 | 2025-12-11 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104696-9 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-05 | 2025-12-05 | 2025-12-08 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104704-1 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 4601 | 2025-12-08 | 2025-12-08 | 2025-12-15 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104707-4 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-09 | 2025-12-09 | 2025-12-12 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104708-2 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-09 | 2025-12-09 | 2025-12-16 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104717-3 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 4601 | 2025-12-10 | 2025-12-10 | 2025-12-11 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104723-1 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1401 | 2025-12-12 | 2025-12-12 | 2025-12-16 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104728-0 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1401 | 2025-12-12 | 2025-12-12 | 2025-12-15 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104734-8 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-12 | 2025-12-12 | 2025-12-16 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104741-3 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-12 | 2025-12-12 | 2025-12-18 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104744-7 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1401 | 2025-12-15 | 2025-12-15 | 2025-12-17 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104750-4 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-16 | 2025-12-16 | 2025-12-23 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104758-7 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-17 | 2025-12-17 | 2025-12-19 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104764-5 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-17 | 2025-12-17 | 2025-12-19 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6105011-0 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 31 | 1303 | 2025-12-18 | 2025-12-18 | 2025-12-29 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104765-2 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-19 | 2025-12-19 | 2025-12-29 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104771-0 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-19 | 2025-12-19 | 2025-12-29 | P | 01 | 710221 |   | SCHEDULED |   |
| F7X-6104776-9 | F7X | FCI | 52-2188401FC | Foxhall Cellars Import Co. | 01 | 1303 | 2025-12-19 | 2025-12-19 | 2025-12-29 | P | 01 | 710221 |   | SCHEDULED |   |

… (163 more rows and more columns in the original file)

## inbound\_shipments\_2026-01-12.xlsx

[Open the file](inputs/inbound_shipments_2026-01-12.xlsx) · Excel workbook, 11 KB

**Sheet: Inbound**

| Inbound shipments not yet released, all importers - expected release 01/12 to 02/20/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trade Services entry desk, 01/12/2026. Amounts are from the entry worksheets. Entered for consumption on arrival. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Importer | File ref | Entry type | Stmt type | Port | Vessel / flight | ETA | Expected release | Origin | Goods | Entered value | Duty | AD/CVD | MPF | HMF | IRT (deferred) |
| FTW | TW-25453 | 01 | P | 1303 | MSC Ottavia 666E | 2026-01-10 | 2026-01-12 | CN | Stemware, lead-free glass | 148230 | 74856.1 | 0 | 513.47 | 185.29 |   |
| FCI | CL-25184 | 01 | P | 1401 | CMA CGM Alcazar 557W | 2026-01-11 | 2026-01-13 | IE | Irish whiskey, 1,850 cs | 135302 | 20295.3 | 0 | 468.69 | 169.13 | 47503.8 |
| FCI | CL-25107 | 01 | P | 4601 | Maersk Norfolk 628W | 2026-01-12 | 2026-01-14 | AR | Malbec, 2,400 cs | 104511 | 11496.2 | 0 | 362.03 | 130.64 | 6105.53 |
| FTW | TW-25326 | 01 | P | 4601 | Maersk Norfolk 667W | 2026-01-11 | 2026-01-14 | VN | Flatware, forged | 98927 | 30667.4 | 0 | 342.68 | 123.66 |   |
| FTW | TW-25620 | 01 | P | 4601 | Atlantic Crest 553E | 2026-01-11 | 2026-01-14 | CN | Porcelain dinnerware, hotel grade | 131909 | 61997.2 | 0 | 456.93 | 164.89 |   |
| FCI | CL-25963 | 01 | P | 1401 | Atlantic Crest 550W | 2026-01-14 | 2026-01-15 | SE | Vodka, 2,050 cs | 105447 | 15817 | 0 | 365.27 | 131.81 | 52639.2 |
| FLU | LU-25564 | 01 | P | 1401 | MSC Larissa 538W | 2026-01-12 | 2026-01-15 | PK | Cotton terry towels | 53172 | 14941.3 | 0 | 184.19 | 66.47 |   |
| FTW | TW-25600 | 01 | P | 1401 | ZIM Savona 526E | 2026-01-12 | 2026-01-15 | CN | Melamine trays | 146130 | 65758.5 | 0 | 506.19 | 182.66 |   |
| FLU | LU-25379 | 01 | P | 1401 | Maersk Tarragona 584W | 2026-01-13 | 2026-01-16 | BD | Chef jackets, poly/cotton | 64386 | 22535.1 | 0 | 223.03 | 80.48 |   |
| FCI | CL-25325 | 01 | P | 1303 | Ever Laurel 617W | 2026-01-18 | 2026-01-20 | GB | Blended Scotch, 2,600 cs | 177723 | 17772.3 | 0 | 615.63 | 222.15 | 66761.6 |
| FKE | KE-25807 | 01 | P | 1303 | Ever Laurel 611E | 2026-01-18 | 2026-01-20 | IT | Dish machines, conveyor | 161237 | 24185.5 | 0 | 558.52 | 201.55 |   |
| FCI | CL-25177 | 01 | P | 1401 | MSC Larissa 561W | 2026-01-19 | 2026-01-21 | FR | Cotes du Rhone, 3,600 cs | 182980 | 28361.9 | 0 | 633.84 | 228.72 | 9158.34 |
| FKE | KE-25152 | 03 | D | 1303 | MSC Larissa 606E | 2026-01-20 | 2026-01-21 | CN | Drawn stainless sinks | 81250 | 39406.2 | 26877.5 | 281.45 | 101.56 |   |
| FTW | TW-25615 | 01 | P | 1303 | MSC Larissa 570E | 2026-01-18 | 2026-01-21 | CN | Stemware, lead-free glass | 88963 | 44926.3 | 0 | 308.17 | 111.2 |   |
| FKE | KE-25707 | 01 | P | 1303 | Maersk Tarragona 662W | 2026-01-21 | 2026-01-22 | DE | Combi ovens, electric | 162615 | 24392.2 | 0 | 563.3 | 203.27 |   |
| FLU | LU-25459 | 01 | P | 1401 | ZIM Savona 560W | 2026-01-20 | 2026-01-22 | CN | Table linen, polyester | 81785 | 30669.4 | 0 | 283.3 | 102.23 |   |
| FLU | LU-25184 | 01 | P | 1401 | MSC Larissa 531W | 2026-01-19 | 2026-01-22 | TR | Bath robes | 60283 | 14166.5 | 0 | 208.82 | 75.35 |   |
| FTW | TW-25435 | 01 | P | 1401 | MSC Larissa 638W | 2026-01-19 | 2026-01-22 | CN | Stemware, lead-free glass | 95142 | 48046.7 | 0 | 329.57 | 118.93 |   |
| FCI | CL-25209 | 01 | P | 4601 | MSC Ottavia 647W | 2026-01-21 | 2026-01-23 | MX | Tequila blanco, 2,250 cs | 161650 | 0 | 0 | 0 | 0 | 57774.6 |
| FLU | LU-25947 | 01 | P | 1401 | Maersk Tarragona 611W | 2026-01-20 | 2026-01-23 | IN | Bed linen, cotton percale | 51901 | 28286 | 0 | 179.79 | 64.88 |   |
| FTW | TW-25659 | 01 | P | 1303 | Maersk Tarragona 689W | 2026-01-22 | 2026-01-23 | CN | Melamine trays | 100836 | 45376.2 | 0 | 349.3 | 126.05 |   |
| FCI | CL-25488 | 01 | P | 1303 | ZIM Savona 520W | 2026-01-25 | 2026-01-27 | ES | Cava brut, 2,100 cs | 100887 | 15637.5 | 0 | 349.47 | 126.11 | 16975.9 |
| FKE | KE-25958 | 01 | P | 1303 | Maersk Norfolk 684W | 2026-01-24 | 2026-01-27 | IT | Commercial ranges | 170223 | 25533.5 | 0 | 589.65 | 212.78 |   |
| FKE | KE-25634 | 01 | P | 1303 | ONE Harbour 657W | 2026-01-26 | 2026-01-27 | CN | Ice machines | 223565 | 105076 | 0 | 651.5 | 279.46 |   |
| FKE | KE-25174 | 01 | P | 1303 | Atlantic Crest 570W | 2026-01-24 | 2026-01-27 | CN | Ice machines | 219369 | 103103 | 0 | 651.5 | 274.21 |   |
| FTW | TW-25323 | 01 | P | 1303 | Maersk Norfolk 521E | 2026-01-24 | 2026-01-27 | VN | Flatware, forged | 141672 | 43918.3 | 0 | 490.75 | 177.09 |   |
| FTW | TW-25158 | 01 | P | 1303 | Maersk Norfolk 661W | 2026-01-25 | 2026-01-27 | TR | Glass tumblers | 132606 | 28510.3 | 0 | 459.35 | 165.76 |   |
| FCI | CL-25658 | 01 | P | 1303 | Maersk Tarragona 659E | 2026-01-26 | 2026-01-28 | NZ | Sauvignon blanc, 2,400 cs | 114326 | 17720.5 | 0 | 396.03 | 142.91 | 6105.53 |
| FKE | KE-25694 | 01 | P | 1703 | Ever Laurel 612W | 2026-01-25 | 2026-01-28 | MX | Stainless work tables | 113006 | 56503 | 0 | 0 | 0 |   |
| FTW | TW-25595 | 01 | P | 4601 | MSC Larissa 607E | 2026-01-27 | 2026-01-28 | VN | Flatware, forged | 109383 | 33908.7 | 0 | 378.9 | 136.73 |   |
| FKE | KE-25927 | 01 | P | 1703 | Atlantic Crest 538W | 2026-01-28 | 2026-01-29 | DE | Combi ovens, electric | 218380 | 32757 | 0 | 651.5 | 272.98 |   |
| FKE | KE-25354 | 01 | P | 4601 | MSC Ottavia 579E | 2026-01-28 | 2026-01-29 | CN | Exhaust hoods | 207592 | 103796 | 0 | 651.5 | 259.49 |   |
| FTW | TW-25986 | 01 | P | 1303 | ONE Harbour 671E | 2026-01-28 | 2026-01-29 | PT | Porcelain dinnerware | 94598 | 14189.7 | 0 | 327.69 | 118.25 |   |
| FCI | CL-25217 | 01 | P | 1303 | Maersk Norfolk 524W | 2026-01-28 | 2026-01-30 | GB | London dry gin, 2,300 cs | 130381 | 13038.1 | 0 | 451.64 | 162.98 | 59058.4 |
| FCI | CL-25797 | 01 | P | 1401 | Maersk Norfolk 619E | 2026-02-01 | 2026-02-03 | IE | Irish whiskey, 1,900 cs | 139082 | 20862.3 | 0 | 481.78 | 173.85 | 48787.7 |
| FTW | TW-25621 | 01 | P | 4601 | Ever Laurel 654W | 2026-02-01 | 2026-02-03 | VN | Flatware, forged | 75494 | 23403.1 | 0 | 261.51 | 94.37 |   |
| FKE | KE-25450 | 01 | P | 1303 | OOCL Kinsale 569W | 2026-02-02 | 2026-02-04 | MX | Stainless work tables | 75759 | 37879.5 | 0 | 0 | 0 |   |
| FKE | KE-25791 | 03 | D | 1303 | Maersk Norfolk 605E | 2026-02-03 | 2026-02-04 | CN | Kitchen shelving &amp; racks | 67400 | 30330 | 14956.1 | 233.47 | 84.25 |   |
| FCI | CL-25108 | 01 | P | 1401 | OOCL Kinsale 584W | 2026-02-02 | 2026-02-05 | IT | Chianti classico, 2,400 cs | 154009 | 23871.4 | 0 | 533.49 | 192.51 | 6105.53 |
| FKE | KE-25442 | 01 | P | 1703 | ONE Harbour 517W | 2026-02-04 | 2026-02-05 | CN | Planetary mixers | 79244 | 35659.8 | 0 | 274.5 | 99.06 |   |
| FTW | TW-25382 | 01 | P | 4601 | ONE Harbour 552W | 2026-02-03 | 2026-02-06 | CN | Stemware, lead-free glass | 147975 | 74727.4 | 0 | 512.59 | 184.97 |   |
| FCI | CL-25795 | 01 | P | 1401 | CMA CGM Alcazar 513W | 2026-02-08 | 2026-02-09 | GB | Blended Scotch, 2,800 cs | 185777 | 18577.7 | 0 | 643.53 | 232.22 | 71896.9 |
| FTW | TW-25893 | 01 | P | 4601 | MSC Ottavia 563E | 2026-02-07 | 2026-02-09 | IN | Buffet chafers | 77741 | 40425.3 | 0 | 269.29 | 97.18 |   |
| FLU | LU-25693 | 01 | P | 1401 | ZIM Savona 513E | 2026-02-08 | 2026-02-10 | TR | Bath robes | 50558 | 11881.1 | 0 | 175.13 | 63.2 |   |
| FCI | CL-25821 | 01 | P | 1303 | CMA CGM Alcazar 633E | 2026-02-10 | 2026-02-11 | IT | Prosecco DOC, 1,900 cs | 112073 | 17371.3 | 0 | 388.22 | 140.09 | 15358.8 |
| FLU | LU-25657 | 01 | P | 1401 | Maersk Tarragona 652E | 2026-02-08 | 2026-02-11 | PK | Cotton terry towels | 65410 | 18380.2 | 0 | 226.58 | 81.76 |   |
| FCI | CL-25772 | 01 | P | 4601 | Maersk Tarragona 526E | 2026-02-11 | 2026-02-13 | SE | Vodka, 2,200 cs | 112132 | 16819.8 | 0 | 388.43 | 140.16 | 56490.8 |
| FCI | CL-25240 | 01 | P | 1401 | CMA CGM Alcazar 653E | 2026-02-14 | 2026-02-17 | FR | Cognac VS, 1,500 cs | 160992 | 24148.8 | 0 | 557.68 | 201.24 | 38516.8 |
| FKE | KE-25751 | 01 | P | 1303 | CMA CGM Alcazar 679E | 2026-02-14 | 2026-02-17 | IT | Dish machines, conveyor | 122100 | 18315 | 0 | 422.95 | 152.62 |   |
| FKE | KE-25433 | 03 | D | 1303 | ZIM Savona 636E | 2026-02-16 | 2026-02-17 | CN | Kitchen shelving &amp; racks | 58800 | 26460 | 13047.7 | 203.68 | 73.5 |   |

… (more columns in the original file)

## sandoval\_tidewater\_status.eml

[Open the file](inputs/sandoval_tidewater_status.eml) · email, 2 KB

```
From: Caleb Sandoval <caleb.sandoval@foxhallsupplygroup.com>
To: Madison Lee <madison.lee@foxhallsupplygroup.com>
Date: Fri, 09 Jan 2026 15:47:00 -0500
Subject: FW: RE: November entries, proof of payment

Madison,

You wanted proof that Tidewater paid the November duty. Their confirmation is below, and the PDF is in the folder with their two invoices. Looks settled to me. They also need the January advance by Thursday or they say the December entries may not make the statement. Latoya has it in the AP run for the 15th.

Caleb Sandoval
Import Coordinator, Bay Ridge Linen & Uniform Co.

-----Original Message-----
From: Accounts Receivable, Tidewater Gateway Customs Brokers
Sent: Thursday, January 8, 2026 4:31 PM
To: Caleb Sandoval
Subject: RE: November entries, proof of payment

Mr. Sandoval,

All November entries for Bay Ridge were handled on our December monthly statement. CBP debited our account on December 19. Confirmation attached.

Our January request follows tomorrow. Please wire by the 15th so we can include your December entries.

Accounts Receivable
Tidewater Gateway Customs Brokers, Inc.

-----Original Message-----
From: Caleb Sandoval
Sent: Tuesday, January 6, 2026 10:05 AM
To: Accounts Receivable, Tidewater Gateway Customs Brokers
Subject: November entries, proof of payment

We wired 340,270.65 on December 11 against TG-25-11862. Please send proof that the duty was paid.

Caleb
```

## tidewater\_gateway\_invoices.pdf

[Open the file](inputs/tidewater_gateway_invoices.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
TIDEWATER GATEWAY CUSTOMS BROKERS, INC.
Filer T4V. 400 Granby Street, Suite 910, Norfolk, VA 23510
Duty advance invoice TG-25-11862
To: Bay Ridge Linen & Uniform Co.    Date: 12/05/2025    Terms: on or before 12/12/2025
Duty and fees on November 2025 releases, payable on the December periodic monthly statement.
Entry
Release
Goods
Duty and fees
T4V-3381213-6
11/05/2025
Cotton terry towels
22,121.41
T4V-3381214-4
11/10/2025
Bed linen, cotton percale
55,449.65
T4V-3381220-1
11/12/2025
Cotton terry towels
26,557.12
T4V-3381224-3
11/13/2025
Bath robes
22,996.48
T4V-3381228-4
11/17/2025
Table linen, polyester
33,807.08
T4V-3381231-8
11/19/2025
Table linen, polyester
43,679.26
T4V-3381237-5
11/20/2025
Bath robes
27,444.13
T4V-3381246-6
11/21/2025
Bed linen, cotton percale
71,522.74
T4V-3381249-0
11/26/2025
Table linen, polyester
35,927.78
Duty advance
339,505.65
Entry service, 9 at $85.00
765.00
TOTAL
340,270.65
Stamped: PAID BY WIRE 12/11/2025, Foxhall AP, ref 118840

--- page 2 of 3 ---
TIDEWATER GATEWAY CUSTOMS BROKERS, INC.
Filer T4V. 400 Granby Street, Suite 910, Norfolk, VA 23510
Statement payment confirmation
Final periodic monthly statement T4V0882512M, payer unit T4V-088. ACH debit settled 12/19/2025.
Entry summary
Importer
Amount
T4V-3370248-1
(other importer)
7,735.14
T4V-3370508-4
(other importer)
18,783.18
T4V-3370701-4
(other importer)
51,735.74
T4V-3372611-9
(other importer)
4,750.58
T4V-3373799-2
(other importer)
38,423.44
T4V-3376350-6
(other importer)
60,751.76
T4V-3376506-2
(other importer)
25,087.44
T4V-3377704-8
(other importer)
17,563.98
T4V-3377745-9
(other importer)
17,356.86
T4V-3378571-6
(other importer)
39,666.06
T4V-3379005-7
(other importer)
35,021.07
T4V-3381213-6
Bay Ridge Linen & Uniform
22,121.41
T4V-3381214-4
Bay Ridge Linen & Uniform
55,449.65
T4V-3381224-3
Bay Ridge Linen & Uniform
22,996.48
T4V-3381228-4
Bay Ridge Linen & Uniform
33,807.08
T4V-3381237-5
Bay Ridge Linen & Uniform
27,444.13
T4V-3381249-0
Bay Ridge Linen & Uniform
35,927.78
Entries: 17
514,621.78
Other importers' names withheld. Issued 01/08/2026 at customer request.

--- page 3 of 3 ---
TIDEWATER GATEWAY CUSTOMS BROKERS, INC.
Filer T4V. 400 Granby Street, Suite 910, Norfolk, VA 23510
Duty advance request TG-26-00219
To: Bay Ridge Linen & Uniform Co.    Date: 01/09/2026    Terms: on or before 01/15/2026
Duty and fees on December 2025 releases, payable on the January periodic monthly statement. Wire to our
client account as before.
Entry
Release
Goods
Duty and fees
T4V-3381255-7
12/01/2025
Cotton terry towels
17,178.27
T4V-3381262-3
12/08/2025
Bed linen, cotton percale
31,369.43
T4V-3381265-6
12/10/2025
Chef jackets, poly/cotton
40,680.38
T4V-3381274-8
12/15/2025
Bed linen, cotton percale
27,158.08
T4V-3381275-5
12/17/2025
Cotton terry towels
31,796.83
T4V-3381276-3
12/17/2025
Cotton terry towels
36,965.67
T4V-3381283-9
12/17/2025
Chef jackets, poly/cotton
25,914.34
T4V-3381291-2
12/29/2025
Cotton terry towels
25,066.26
DUTY ADVANCE REQUESTED
236,129.26
Entry service fees are invoiced separately.
```
