# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Form\_BR-2\_Billing\_Review\_2026-04-01.xlsx

[Open the file](output/Form_BR-2_Billing_Review_2026-04-01.xlsx) · Excel workbook, 22 KB

**Sheet: Adjustments**

| Maumee Valley Church Extension Fund, Inc. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Form BR-2  Billing Review and Adjustment |   |   |   |   |   |   |   |   |   |
| Billing due date: |   | 04/01/2026 | Register run ID: | BR-2026-04P | Reviewed by / date: |   | Hector Sanders / |   |   |
| One line for each billing item corrected. Enter credits as negatives. Reason codes are in Procedure LS-07, section 8. |   |   |   |   |   |   |   |   |   |
| Adj. No. | Loan No. | Borrower | Billing Item | As Billed | Corrected | Difference | Reason Code | Explanation and source document | Servicing system correction required |
| 1 | 11-0038 | Salem Ridge Church | Principal | 3415.56 | 1195.66 | -2219.9 | STAT | Final installment; the loan matures 04/01/2026 (Terms Abstract). The balance is 1,195.66, so principal cannot exceed that. The register billed the regular 3,421.29 payment, which would overcollect 2,219.90. Interest of 5.73 is correct. Corrected total due 1,201.39. | Bill the final installment at balance plus interest, not the regular payment. Stop billing after 04/01/2026 and close the loan when 1,201.39 is received. |
| 2 | 19-0213 | Harvest Community Church | Unapplied Credit | -2560.03 | 0 | 2560.03 | POST | Ck 2071 for 2,560.03, posted here 03/05, is Harvest Fellowship Church's March payment (reference reads "HARVEST FELLOWSHIP CH DECATUR - MAR PMT"). This borrower paid its own March installment with ck 9511 on 03/04 and has no credit. Corrected total due 3,332.78. | Reverse the 03/05 posting of 2,560.03 (ck 2071) from unapplied credit on 19-0213 and move it to 19-0231. |
| 3 | 19-0231 | Harvest Fellowship Church | Past Due | 2560.03 | 0 | -2560.03 | POST | March installment was received 03/05 (ck 2071) but posted to 19-0213 (Adj. 2). Nothing is past due. Principal balance after the March payment is 307,365.96. April interest and principal do not change. | Post ck 2071 to 19-0231, effective 03/05/2026: interest 1,253.98, principal 1,306.05. Confirm the balance becomes 307,365.96. |
| 4 | 19-0231 | Harvest Fellowship Church | Late Charges | 128 | 0 | -128 | LATE | Late charge assessed 03/12 on the March installment. Payment was received 03/05, inside the 10-day grace period that ended 03/11. Corrected total due 2,560.03. | Reverse the 03/12 late charge of 128.00 (code LATE-R) and clear the March delinquency from the payment history. |
| 5 | 21-0266 | Wellspring Church | Interest | 4154.31 | 6109.28 | 1954.97 | RATE | LM 26-023: the rate reset to 6.250% on 03/01/2026 (Base Rate plus margin is 6.500%; the 2.000-point cap limits it to 6.250%). March interest is 1,172,982.22 x 6.250% / 12. The register used the old 4.250% rate. | Key LM 26-023: rate 6.250% effective 03/01/2026. |
| 6 | 21-0266 | Wellspring Church | Principal | 4669.78 | 3948.14 | -721.64 | RATE | LM 26-023: new monthly P&amp;I is 10,057.42 from 04/01/2026, less interest of 6,109.28. The register used the old payment of 8,824.09. Corrected total due 10,057.42. | Key LM 26-023: monthly P&amp;I 10,057.42, first due 04/01/2026. Confirm the 04/01 ACH draft picks up the new amount. |
| 7 | 21-0290 | Iglesia Puerta de Vida | Late Charges | 96.29 | 0 | -96.29 | LATE | Note sec. 4(b) gives a 15-day grace period (Terms Abstract), which ended 03/16. Payment was received 03/13 (ck 2526), so no late charge is due. The system assessed it on 03/12, after 10 days. Corrected total due 1,925.75. | Reverse the 03/12 late charge of 96.29 (code LATE-R). Change the grace period on this loan to 15 days. |
| 8 | 22-0322 | Cedar Canyon Church | Interest | 4288.11 | 4160.51 | -127.6 | POST | Ck 6589 for 25,000.00, received 03/03, was marked "APPLY TO PRINCIPAL" but held as unapplied credit. Received within ten days of the due date, it is credited as of 03/01 (LS-07 sec. 5). Interest is 815,119.91 x 6.125% / 12. | Move 25,000.00 from unapplied credit to principal, effective 03/01/2026. Confirm the balance becomes 815,119.91. |
| 9 | 22-0322 | Cedar Canyon Church | Principal | 2405.75 | 2533.35 | 127.6 | POST | The installment stays at 6,693.86 (LS-07 sec. 5). With interest lower by 127.60, principal is higher by the same amount. | None beyond Adj. 8. Do not re-amortize or change the 6,693.86 payment. |
| 10 | 22-0322 | Cedar Canyon Church | Unapplied Credit | -6693.86 | 0 | 6693.86 | POST | The 25,000.00 was a principal reduction, not a prepaid installment. The April 1 payment is still due in full; the register showed nothing due. Corrected total due 6,693.86. | Confirm unapplied credit is zero after the transfer, so that the remaining 18,306.14 does not appear as a credit on later bills. |
| 11 | 24-0368 | Solid Rock Church | Interest | 6183.01 | 9432.35 | 3249.34 | STAT | LM 26-025: converted to permanent loan 03/01/2026. First bill (LS-07 sec. 3) carries construction interest 02/16-02/28, 1,240,000 x 6.500% x 13/365 = 2,870.68, plus March interest, 1,240,000 x 6.350% / 12 = 6,561.67. The register billed 28 days of construction interest. | Key LM 26-025: end construction interest 02/28/2026; from 03/01/2026 type MTG-F, 6.350% fixed, 30/360. Show both interest amounts on the statement. |
| 12 | 24-0368 | Solid Rock Church | Principal | 0 | 2574.26 | 2574.26 | STAT | LM 26-025: first P&amp;I installment of 9,135.93 is due 04/01/2026, less March interest of 6,561.67. The register billed no principal. Corrected total due 12,006.61. | Key LM 26-025: monthly P&amp;I 9,135.93, first due 04/01/2026, maturity 03/01/2046. Confirm the 04/01 ACH draft picks up 12,006.61. |
| 13 | 24-0372 | Faith Harbor Church | Interest | 1330.77 | 1358.77 | 28 | RATE | The note has a 6.500% floor (Terms Abstract). From 03/01, 6.000% base plus 0.250% margin is 6.250%, so the floor applies and the rate stays at 6.500% for the whole cycle: 272,500 x 6.500% x 28/365. Corrected total due 1,358.77. | Enter the 6.500% floor on this loan and restore the rate to 6.500% from 03/01/2026. Check that a floor is on file for every variable-rate loan. |
| 14 | 25-0382 | Fellowship at Cedar Creek | Interest | 3109.92 | 2752.67 | -357.25 | DATE | Draw 5 (148,600.00) was posted effective 02/24, the request date. The wire went out 03/09 (Draw Log). Interest is 494,450 for 21 days (02/16-03/08) and 643,050 for 7 days (03/09-03/15) at 6.750% / 365. The 185.00 inspection fee is correct. Corrected total due 2,937.67. | Change the effective date of draw 5 from 02/24/2026 to 03/09/2026 and recalculate accrued interest. |
| 15 | 25-0385 | Victory Chapel | Other Fees | 370 | 185 | -185 | FEE | Inspection SI-1304 (02/26/26) was charged twice, on 02/27 and 03/04. The Draw Log shows one inspection for draw 4. Interest of 3,385.04 is correct. Corrected total due 3,570.04. | Reverse the 03/04 inspection fee of 185.00. |
|   |   |   |   |   | Net change | 10792.4 |   |   |   |
| Other register columns corrected (no separate dollar adjustment) |   |   |   |   |   |   |   |   |   |
| Adj. No. | Loan No. | Borrower | Register Column | As Billed | Corrected |   |   |   |   |
| 3-4 | 19-0231 | Harvest Fellowship Church | Principal Balance | 308672 | 307366 |   |   |   |   |
| 5-6 | 21-0266 | Wellspring Church | Int Rate | 0.0425 | 0.0625 |   |   |   |   |
| 8-10 | 22-0322 | Cedar Canyon Church | Principal Balance | 840120 | 815120 |   |   |   |   |
| 11-12 | 24-0368 | Solid Rock Church | Type | CONST | MTG-F |   |   |   |   |
| 11-12 | 24-0368 | Solid Rock Church | Int Rate | 0.065 | 0.0635 |   |   |   |   |
| 11-12 | 24-0368 | Solid Rock Church | Interest To | 2026-03-15 | 2026-03-31 |   |   |   |   |
| 11-12 | 24-0368 | Solid Rock Church | Days | 28 | 43 |   |   |   |   |
| 13 | 24-0372 | Faith Harbor Church | Int Rate | 0.0625 | 0.065 |   |   |   |   |
| 24-0368: the 43 days are 13 actual days of construction interest (02/16-02/28) and one 30-day month (March). |   |   |   |   |   |   |   |   |   |

**Sheet: Control Totals**

| Form BR-2  Control Totals |   |   |   |   |
|---|---|---|---|---|
| Billing Item | Preliminary Register | Net Adjustments | Corrected Register | Agrees to corrected register (Y/N) |
| Interest | 90057.7 | 4747.46 | 94805.2 | Y |
| Principal | 58004.4 | -239.68 | 57764.7 | Y |
| Escrow | 3905.5 | 0 | 3905.5 | Y |
| Past Due | 7931.89 | -2560.03 | 5371.86 | Y |
| Late Charges | 630.67 | -224.29 | 406.38 | Y |
| Other Fees | 1640 | -185 | 1455 | Y |
| Unapplied Credit | -12751 | 9253.89 | -3497.07 | Y |
| Total Due | 149419 | 10792.4 | 160212 | Y |
| Number of loans | 48 | 0 | 48 | Y |
| Loan officer: | Hector Sanders |   |   |   |
| Date: |   |   |   |   |
| Vice President of Lending (release to mail): |   |   |   |   |
| Date: |   |   |   |   |

**Sheet: Corrected Register**

| Maumee Valley Church Extension Fund, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corrected Billing Register - Payments Due 04/01/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run date 03/16/2026    Run ID BR-2026-04P    Cut-off 03/15/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Shaded cells differ from the preliminary register; see Adjustments sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loan No. | Borrower | City | Type | Pay Method | Int Rate | Principal Balance | Interest From | Interest To | Days | Interest | Principal | Escrow | Past Due | Late Charges | Other Fees |
| 11-0038 | Salem Ridge Church | Kendallville, IN | MTG-F | Check | 0.0575 | 1195.66 | 2026-03-01 | 2026-03-31 | 30 | 5.73 | 1195.66 | 0 | 0 | 0 | 0 |
| 13-0062 | Beech Grove Chapel | Columbia City, IN | MTG-F | ACH | 0.0525 | 128976 | 2026-03-01 | 2026-03-31 | 30 | 564.27 | 1221.42 | 0 | 0 | 0 | 0 |
| 14-0075 | Living Branch Church | Huntington, IN | MTG-F | Check | 0.0537 | 300496 | 2026-03-01 | 2026-03-31 | 30 | 1345.97 | 2330.6 | 412 | 0 | 0 | 0 |
| 15-0091 | New Hope Tabernacle | Marion, IN | MTG-F | Check | 0.055 | 192594 | 2026-03-01 | 2026-03-31 | 30 | 876.74 | 1310.74 | 0 | 2187.48 | 109.37 | 0 |
| 16-0103 | Cornerstone Bible Fellowship | Auburn, IN | MTG-R | ACH | 0.0625 | 828409 | 2026-03-01 | 2026-03-31 | 30 | 4314.63 | 2788.33 | 0 | 0 | 0 | 0 |
| 16-0110 | Pleasant Run Church | Ossian, IN | MTG-F | Check | 0.0512 | 62552.2 | 2026-03-01 | 2026-03-31 | 30 | 267.15 | 916.87 | 0 | 0 | 0 | 500 |
| 17-0128 | Open Door Community Church | Wabash, IN | MTG-R | ACH | 0.0488 | 328162 | 2026-03-01 | 2026-03-31 | 30 | 1333.16 | 1761.36 | 0 | 0 | 0 | 0 |
| 17-0134 | Covenant Lakes Church | Angola, IN | MTG-F | ACH | 0.0525 | 708116 | 2026-03-01 | 2026-03-31 | 30 | 3098.01 | 2205.33 | 0 | 0 | 0 | 0 |
| 18-0149 | Shepherd of the Valley Church | Berne, IN | MTG-F | Check | 0.0563 | 25591.8 | 2026-03-01 | 2026-03-31 | 30 | 119.96 | 927.85 | 0 | 0 | 0 | 0 |
| 18-0156 | Mt. Nebo Missionary Church | Fort Wayne, IN | MTG-R | Check | 0.0675 | 460472 | 2026-03-01 | 2026-03-31 | 30 | 2590.16 | 1924.7 | 388.5 | 38.5 | 0 | 0 |
| 19-0167 | Maple Street Church | Warsaw, IN | MTG-F | ACH | 0.0537 | 551849 | 2026-03-01 | 2026-03-31 | 30 | 2471.82 | 0 | 0 | 0 | 0 | 0 |
| 19-0213 | Harvest Community Church | Bluffton, IN | MTG-F | Check | 0.05 | 393730 | 2026-03-01 | 2026-03-31 | 30 | 1640.54 | 1692.24 | 0 | 0 | 0 | 0 |
| 19-0231 | Harvest Fellowship Church | Decatur, IN | MTG-F | Check | 0.0488 | 307366 | 2026-03-01 | 2026-03-31 | 30 | 1248.67 | 1311.36 | 0 | 0 | 0 | 0 |
| 20-0244 | Grace Point Church | New Haven, IN | MTG-R | ACH | 0.0625 | 669270 | 2026-03-01 | 2026-03-31 | 30 | 3485.78 | 2393.4 | 0 | 0 | 0 | 0 |
| 20-0252 | Emmaus Road Christian School | Fort Wayne, IN | MTG-F | ACH | 0.0475 | 1,199,003.64 | 2026-03-01 | 2026-03-31 | 30 | 4746.06 | 3121.56 | 1218 | 0 | 0 | 0 |
| 20-0259 | Calvary Heights Church | Garrett, IN | MTG-F | Check | 0.0495 | 46478.4 | 2026-03-01 | 2026-03-31 | 30 | 191.72 | 739.51 | 0 | 0 | 0 | 0 |
| 21-0266 | Wellspring Church | Fort Wayne, IN | MTG-R | ACH | 0.0625 | 1,172,982.22 | 2026-03-01 | 2026-03-31 | 30 | 6109.28 | 3948.14 | 0 | 0 | 0 | 0 |
| 21-0271 | Stony Creek Friends Meeting | LaGrange, IN | MTG-R | Check | 0.0437 | 177260 | 2026-03-01 | 2026-03-31 | 30 | 646.26 | 693.21 | 0 | 0 | 0 | 0 |
| 21-0278 | Bethany Park Church | Van Wert, OH | MTG-F | Check | 0.0462 | 366395 | 2026-03-01 | 2026-03-31 | 30 | 1412.15 | 1382.1 | 0 | 0 | 139.71 | 0 |
| 21-0283 | Faith Harbor Church | Syracuse, IN | MTG-R | ACH | 0.0437 | 477896 | 2026-03-01 | 2026-03-31 | 30 | 1742.33 | 1800.39 | 355.25 | 0 | 0 | 0 |
| 21-0290 | Iglesia Puerta de Vida | Fort Wayne, IN | MTG-F | Check | 0.0475 | 255011 | 2026-03-01 | 2026-03-31 | 30 | 1009.42 | 916.33 | 0 | 0 | 0 | 0 |
| 22-0301 | Prairie View Church | Churubusco, IN | MTG-F | ACH | 0.0488 | 284029 | 2026-03-01 | 2026-03-31 | 30 | 1153.87 | 1630.39 | 0 | 0 | 0 | 0 |
| 22-0307 | Redeemer Christian Academy | Huntington, IN | MTG-R | ACH | 0.0525 | 1,142,917.47 | 2026-03-01 | 2026-03-31 | 30 | 5000.26 | 2430.41 | 962 | 0 | 0 | 0 |
| 22-0315 | Sycamore Street Church | Albion, IN | MTG-F | Check | 0.0575 | 41855.7 | 2026-03-01 | 2026-03-31 | 30 | 200.56 | 878.87 | 0 | 0 | 0 | 30 |
| 22-0322 | Cedar Canyon Church | Fort Wayne, IN | MTG-F | Check | 0.0612 | 815120 | 2026-03-01 | 2026-03-31 | 30 | 4160.51 | 2533.35 | 0 | 0 | 0 | 0 |
| 23-0330 | Antioch Way Church | Fort Wayne, IN | MTG-R | Check | 0.065 | 358523 | 2026-03-01 | 2026-03-31 | 30 | 1942 | 958.28 | 0 | 0 | 0 | 0 |
| 23-0336 | Good Soil Church | Paulding, OH | MTG-F | Check | 0.0638 | 161635 | 2026-03-01 | 2026-03-31 | 30 | 851.08 | 721.86 | 0 | 3145.88 | 157.3 | 0 |
| 23-0341 | Riverbend Wesley Chapel | Defiance, OH | MTG-F | ACH | 0.0675 | 110046 | 2026-03-01 | 2026-03-31 | 30 | 619.01 | 942.6 | 0 | 0 | 0 | 0 |
| 23-0348 | Crossroads Assembly | Bryan, OH | EQUIP | ACH | 0.0725 | 68494 | 2026-03-01 | 2026-03-31 | 30 | 413.82 | 1946.62 | 0 | 0 | 0 | 0 |
| 24-0353 | Hilltop Community Church | Angola, IN | EQUIP | ACH | 0.0737 | 34348.5 | 2026-03-01 | 2026-03-31 | 30 | 211.1 | 1332.62 | 0 | 0 | 0 | 0 |
| 24-0357 | Emmaus Road Christian School | Fort Wayne, IN | EQUIP | ACH | 0.0712 | 114476 | 2026-03-01 | 2026-03-31 | 30 | 679.7 | 1532.76 | 0 | 0 | 0 | 0 |
| 24-0360 | Covenant Lakes Church | Angola, IN | LINE | ACH | 0.0675 | 151500 | 2026-02-16 | 2026-03-15 | 28 | 840.69 | 0 | 0 | 0 | 0 | 0 |
| 24-0362 | Trinity Fields Church | Monroeville, IN | MTG-F | Check | 0.0688 | 218612 | 2026-03-01 | 2026-03-31 | 30 | 1252.46 | 498.15 | 251 | 0 | 0 | 0 |
| 24-0366 | Oak Hollow Church | Columbia City, IN | MTG-R | ACH | 0.0688 | 621236 | 2026-03-01 | 2026-03-31 | 30 | 3559.17 | 1393.23 | 0 | 0 | 0 | 0 |
| 24-0368 | Solid Rock Church | Warsaw, IN | MTG-F | ACH | 0.0635 | 1240000 | 2026-02-16 | 2026-03-31 | 43 | 9432.35 | 2574.26 | 0 | 0 | 0 | 0 |
| 24-0372 | Faith Harbor Church | Syracuse, IN | LINE | ACH | 0.065 | 272500 | 2026-02-16 | 2026-03-15 | 28 | 1358.77 | 0 | 0 | 0 | 0 | 0 |
| 24-0374 | Salem Ridge Church | Kendallville, IN | EQUIP | Check | 0.0725 | 39915.5 | 2026-03-01 | 2026-03-31 | 30 | 241.16 | 794.65 | 0 | 0 | 0 | 0 |
| 25-0377 | Redeemer Christian Academy | Huntington, IN | LINE | ACH | 0.07 | 105000 | 2026-02-16 | 2026-03-15 | 28 | 675.62 | 0 | 0 | 0 | 0 | 0 |
| 25-0379 | Lamplight Church | Woodburn, IN | MTG-F | Check | 0.0675 | 407762 | 2026-03-01 | 2026-03-31 | 30 | 2293.66 | 884.66 | 318.75 | 0 | 0 | 0 |
| 25-0382 | Fellowship at Cedar Creek | Leo, IN | CONST | Check | 0.0675 | 643050 | 2026-02-16 | 2026-03-15 | 28 | 2752.67 | 0 | 0 | 0 | 0 | 185 |
| 25-0385 | Victory Chapel | Kendallville, IN | CONST | Check | 0.0675 | 738450 | 2026-02-16 | 2026-03-15 | 28 | 3385.04 | 0 | 0 | 0 | 0 | 185 |
| 25-0388 | Northside Chapel of the Cross | Fort Wayne, IN | MTG-R | ACH | 0.0675 | 1,055,263.85 | 2026-03-01 | 2026-03-31 | 30 | 5935.86 | 1422.35 | 0 | 0 | 0 | 0 |
| 25-0391 | Heartland Christian School | Bluffton, IN | CONST | ACH | 0.065 | 1048500 | 2026-02-16 | 2026-03-15 | 28 | 4592.78 | 0 | 0 | 0 | 0 | 370 |
| 25-0393 | Mt. Nebo Missionary Church | Fort Wayne, IN | LINE | Check | 0.0675 | 58250 | 2026-02-16 | 2026-03-15 | 28 | 306.81 | 0 | 0 | 0 | 0 | 0 |
| 25-0396 | Living Branch Church | Huntington, IN | CONST | Check | 0.0663 | 222150 | 2026-02-16 | 2026-03-15 | 28 | 1129.01 | 0 | 0 | 0 | 0 | 0 |
| 25-0398 | Grace Point Church | New Haven, IN | LINE | ACH | 0.07 | 0 | 2026-02-16 | 2026-03-15 | 28 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26-0401 | Iglesia Roca Eterna | Fort Wayne, IN | CONST | ACH | 0.0675 | 154750 | 2026-02-16 | 2026-03-15 | 28 | 715.13 | 0 | 0 | 0 | 0 | 185 |
| 26-0405 | Beacon Light Church | Auburn, IN | MTG-F | ACH | 0.065 | 347500 | 2026-03-01 | 2026-03-31 | 30 | 1882.29 | 708.58 | 0 | 0 | 0 | 0 |
| TOTAL | 48 loans |   |   |   |   | 19,109,691.78 |   |   |   | 94805.2 | 57764.7 | 3905.5 | 5371.86 | 406.38 | 1455 |

… (more columns in the original file)
