# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AP-04\_Coding\_District\_Invoices.docx

[Open the file](inputs/AP-04_Coding_District_Invoices.docx) · Word document, 40 KB

Owner: Mark Meyer, Bookkeeping Manager. Applies to every invoice, credit memo, pay estimate, check request and expense report paid at a district board meeting. Facts that differ by district are in the schedule at the back.

#### 1. The GL code

Every distribution line carries a code in this form: Fund-Account-Location, with the project added at the end when one is required.

| **Part** | **Digits**        | **Example** | **Source**           |
|----------|-------------------|-------------|----------------------|
| Fund     | 2                 | 10          | Section 2            |
| Account  | 4                 | 6610        | Code List, Accounts  |
| Location | 3                 | 101         | Code List, Locations |
| Project  | 4 or 5 characters | WP2X        | Code List, Projects  |

Example: 10-6610-101 is a water system repair at Water Plant No. 1. With a project: 30-7240-102-WP2X.

#### 2. Fund

| **Fund** | **Name**              | **Use**                                                                                                                                   |
|----------|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| 10       | General Fund          | All operating costs of the district, and projects paid from surplus funds                                                                 |
| 20       | Debt Service Fund     | Paying agent, arbitrage and bond payments, and its share of tax office costs                                                              |
| 30       | Capital Projects Fund | Projects paid from bonds already sold                                                                                                     |
| 40       | Regional WWTP Fund    | All costs of the regional wastewater plant, at full invoice cost. The participating districts’ shares are billed separately each quarter. |

#### 3. Account

- Code by what was bought and not by who sent the bill. One vendor’s invoice may need several accounts.

- Use only the funds shown for the account in the Code List.

- Parts, supplies and contractor labor bought for a facility go to the repair account of that facility’s system.

- A consultant’s reimbursable costs (copies, mileage, courier, postage, recording) follow the fee they belong to. Two exceptions: agency permit fees advanced by any vendor go to 6740, and appraisal district assessments advanced by the tax office go to 6355.

- Attorney and engineer invoices are split by matter or job. Work on the regional plant goes to fund 40, work on a project goes to that project, and the rest goes to 6310 or 6320.

#### 4. Location and project

- Where the Code List shows “Site” for an account, use the site where the cost was incurred. Where it shows 000, use 000.

- Every line in fund 40 uses location 300, including accounts that otherwise show 000.

- Project codes are required on every line in fund 30, on accounts 7210 to 7250, 1320 and 2060, and (as the series code) on accounts 8100 to 8400. Leave the project blank on everything else.

#### 5. Special items

##### 5.1 Prepaid expenses

If an invoice totals \$5,000 or more and covers service past the district’s fiscal year end, split each charge by whole months. Months through fiscal year end go to the expense account. Later months go to 1400 in the same fund. Invoices under \$5,000 are expensed in full.

##### 5.2 Capital outlay or repair

Use 7100 when the district receives a complete new or replacement unit that costs \$5,000 or more installed and should last more than two years. Freight, crane and installation labor go with the unit. Rebuilding or repairing an existing unit, or replacing its parts, is a repair at any price.

##### 5.3 Construction pay estimates

Enter two lines: the full value of work completed this period to 7220, and the retainage withheld this period to 2060 as a negative amount. The two lines add up to the current payment due.

##### 5.4 Bond issue costs before the sale

All engineering, legal and other costs of a bond issue that has not sold go to 10-1320-000 with the bond project code. Bond proceeds repay the General Fund at closing.

##### 5.5 Costs to bill back

If the operator marks a charge “bill back”, code it to 1350 whatever the work was. Name the responsible party in the description.

##### 5.6 Sales tax

Districts are exempt from Texas sales tax. If a vendor charged it, code and pay the invoice without the tax, and write “TAX EXEMPT, PAY NET” on the coding block. Director reimbursements are paid at the amount claimed.

##### 5.7 Credit memos

Code a credit memo to the same GL code as the original purchase, as a negative amount.

##### 5.8 Tax office costs

Accounts 6350 and 6355 are split between funds 20 and 10 in proportion to the district’s debt service and maintenance tax rates. Round the fund 20 share to the cent and give fund 10 the remainder.

#### 6. Batch sheet

- Enter documents in packet order. Number the lines from 1.

- Use one line for each different GL code on a document. Add together charges on the same document that share a code.

- Enter the invoice number exactly as printed. For a pay estimate use PE- and two digits, such as PE-03. If a document has no number, use its date as YYYYMMDD.

- Start the description with the month of service as MM/YY, then what and where in a few words. For a range, use the first and last month.

- Enter the document total to pay on the document’s first line only.

- Complete the Summary tab. The difference must be zero.

#### 7. Coding block

Every document gets a coding block in clear space on its first page. It must not cover any print. The block shows:

| Vendor no.         | 1071                      |
|--------------------|---------------------------|
| Batch / document   | 2026-02 / 19              |
| GL code and amount | 30-7240-102-WP2X 2,214.00 |
| Total to pay       | 2,214.00                  |
| Coded by / date    | JM 02/12/2026             |

List every GL code and amount, up to eight lines. If a document has more than eight, show the total for each fund and write “See batch lines” with the line numbers.

Save the packet with its blocks as one PDF in the original page order, named District_Coded_Invoices_YYYY-MM.pdf (for example, LPMUD_Coded_Invoices_2026-02.pdf).

#### Schedule A. Langham Prairie Municipal Utility District (0417)

| **Item**                                            | **Value**                                                                                                                |
|-----------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| Fiscal year end                                     | May 31                                                                                                                   |
| 2025 tax rate per \$100: debt service               | \$0.42                                                                                                                   |
| 2025 tax rate per \$100: maintenance and operations | \$0.28                                                                                                                   |
| 2025 tax rate per \$100: total                      | \$0.70                                                                                                                   |
| Bonds outstanding                                   | Series 2019, Series 2024                                                                                                 |
| Bonds authorized, not sold                          | Series 2026 (BI26)                                                                                                       |
| Regional plant                                      | Langham Prairie Regional WWTP, 5900 Ditch Bank Rd. Langham Prairie MUD keeps the books for both participating districts. |
| Operator                                            | Sweetgum Utility Operations, Inc.                                                                                        |
| Board meetings                                      | Third Thursday of the month. Post date is the meeting date.                                                              |

## LPMUD\_Batch\_2026-02.xlsx

[Open the file](inputs/LPMUD_Batch_2026-02.xlsx) · Excel workbook, 15 KB

**Sheet: Batch**

| Langham Prairie Municipal Utility District |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch |   | 2026-02 |   |   |   |   |   |   |   |   |   |   |   |
| Post date |   | 2026-02-19 |   |   |   |   |   |   |   |   |   |   |   |
| Coded by |   | JM |   |   |   |   |   |   |   |   |   |   |   |
| Line | Doc no. | Vendor no. | Payee | Invoice no. | Invoice date | Description | Fund | Account | Location | Project | GL code | Amount | Document total |
| 1 | 1 | 1180 | Lone Prairie Power | 7720403311 | 2026-01-28 | 01/26 Electricity, WP1 | 10 | 6510 | 101 |   | 10-6510-101 | 4512.06 | 18204.2 |
| 2 | 1 | 1180 | Lone Prairie Power | 7720403311 | 2026-01-28 | 01/26 Electricity, WP2 | 10 | 6510 | 102 |   | 10-6510-102 | 3701.88 |   |
| 3 | 1 | 1180 | Lone Prairie Power | 7720403311 | 2026-01-28 | 01/26 Electricity, LS1 | 10 | 6510 | 201 |   | 10-6510-201 | 391.14 |   |
| 4 | 1 | 1180 | Lone Prairie Power | 7720403311 | 2026-01-28 | 01/26 Electricity, LS2 | 10 | 6510 | 202 |   | 10-6510-202 | 507.43 |   |
| 5 | 1 | 1180 | Lone Prairie Power | 7720403311 | 2026-01-28 | 01/26 Electricity, LS3 | 10 | 6510 | 203 |   | 10-6510-203 | 271.9 |   |
| 6 | 1 | 1180 | Lone Prairie Power | 7720403311 | 2026-01-28 | 01/26 Electricity, WWTP | 40 | 6510 | 300 |   | 40-6510-300 | 7748.35 |   |
| 7 | 1 | 1180 | Lone Prairie Power | 7720403311 | 2026-01-28 | 01/26 Electricity, Pond B | 10 | 6510 | 402 |   | 10-6510-402 | 124.76 |   |
| 8 | 1 | 1180 | Lone Prairie Power | 7720403311 | 2026-01-28 | 01/26 Electricity, Park | 10 | 6510 | 500 |   | 10-6510-500 | 191.43 |   |
| 9 | 1 | 1180 | Lone Prairie Power | 7720403311 | 2026-01-28 | 01/26 Electricity, street lights | 10 | 6510 | 600 |   | 10-6510-600 | 755.22 |   |
| 10 | 2 | 1115 | Bluestem Disposal Services | BDS-093982 | 2026-02-01 | 02/26 Garbage and recycling | 10 | 6450 | 000 |   | 10-6450-000 | 38451.3 | 38451.3 |
| 11 | 3 | 1005 | Gulf Prairie District Services, LLC | GP-26-0201 | 2026-02-03 | 01/26 Bookkeeping | 10 | 6340 | 000 |   | 10-6340-000 | 2979.22 | 3704.22 |
| 12 | 3 | 1005 | Gulf Prairie District Services, LLC | GP-26-0201 | 2026-02-03 | 01/26 Bookkeeping, WWTP | 40 | 6340 | 300 |   | 40-6340-300 | 725 |   |
| 13 | 4 | 1078 | Bayport Chemical Supply | BC-88104 | 2026-01-21 | 01/26 Chemicals, WP1 | 10 | 6710 | 101 |   | 10-6710-101 | 1286.2 | 5008.2 |
| 14 | 4 | 1078 | Bayport Chemical Supply | BC-88104 | 2026-01-21 | 01/26 Chemicals, WP2, incl. 4 drums LAS | 10 | 6710 | 102 |   | 10-6710-102 | 1814.5 |   |
| 15 | 4 | 1078 | Bayport Chemical Supply | BC-88104 | 2026-01-21 | 01/26 Chemicals, WWTP | 40 | 6710 | 300 |   | 40-6710-300 | 1907.5 |   |
| 16 | 5 | 1204 | Magnolia Analytical Laboratories | M2601-0688 | 2026-02-02 | 01/26 Laboratory testing, distribution | 10 | 6720 | 110 |   | 10-6720-110 | 548 | 1564 |
| 17 | 5 | 1204 | Magnolia Analytical Laboratories | M2601-0688 | 2026-02-02 | 01/26 Laboratory testing, WWTP | 40 | 6720 | 300 |   | 40-6720-300 | 1016 |   |
| 18 | 6 | 1147 | Green Heron Grounds Care | 3279 | 2026-01-31 | 01/26 Mowing, WP1 | 10 | 6650 | 101 |   | 10-6650-101 | 120 | 1512.5 |
| 19 | 6 | 1147 | Green Heron Grounds Care | 3279 | 2026-01-31 | 01/26 Mowing, WP2 | 10 | 6650 | 102 |   | 10-6650-102 | 120 |   |
| 20 | 6 | 1147 | Green Heron Grounds Care | 3279 | 2026-01-31 | 01/26 Mowing, LS1 | 10 | 6650 | 201 |   | 10-6650-201 | 47.5 |   |
| 21 | 6 | 1147 | Green Heron Grounds Care | 3279 | 2026-01-31 | 01/26 Mowing, LS2 | 10 | 6650 | 202 |   | 10-6650-202 | 47.5 |   |
| 22 | 6 | 1147 | Green Heron Grounds Care | 3279 | 2026-01-31 | 01/26 Mowing, LS3 | 10 | 6650 | 203 |   | 10-6650-203 | 47.5 |   |
| 23 | 6 | 1147 | Green Heron Grounds Care | 3279 | 2026-01-31 | 01/26 Mowing, WWTP | 40 | 6650 | 300 |   | 40-6650-300 | 205 |   |
| 24 | 6 | 1147 | Green Heron Grounds Care | 3279 | 2026-01-31 | 01/26 Grounds care, Park | 10 | 6650 | 500 |   | 10-6650-500 | 925 |   |
| 25 | 7 | 1277 | Signal Ridge Telemetry | SRT-54873 | 2026-02-01 | 02/26 Telemetry, WP1 | 10 | 6530 | 101 |   | 10-6530-101 | 64.5 | 387 |
| 26 | 7 | 1277 | Signal Ridge Telemetry | SRT-54873 | 2026-02-01 | 02/26 Telemetry, WP2 | 10 | 6530 | 102 |   | 10-6530-102 | 64.5 |   |
| 27 | 7 | 1277 | Signal Ridge Telemetry | SRT-54873 | 2026-02-01 | 02/26 Telemetry, LS1 | 10 | 6530 | 201 |   | 10-6530-201 | 64.5 |   |
| 28 | 7 | 1277 | Signal Ridge Telemetry | SRT-54873 | 2026-02-01 | 02/26 Telemetry, LS2 | 10 | 6530 | 202 |   | 10-6530-202 | 64.5 |   |
| 29 | 7 | 1277 | Signal Ridge Telemetry | SRT-54873 | 2026-02-01 | 02/26 Telemetry, LS3 | 10 | 6530 | 203 |   | 10-6530-203 | 64.5 |   |
| 30 | 7 | 1277 | Signal Ridge Telemetry | SRT-54873 | 2026-02-01 | 02/26 Telemetry, WWTP | 40 | 6530 | 300 |   | 40-6530-300 | 64.5 |   |
| 31 | 8 | 1352 | Gulf Coast Gas Delivery | 0093318-01 | 2026-01-30 | 01/26 Natural gas, WP1 generator | 10 | 6520 | 101 |   | 10-6520-101 | 68.14 | 159.21 |
| 32 | 8 | 1352 | Gulf Coast Gas Delivery | 0093318-01 | 2026-01-30 | 01/26 Natural gas, WWTP generator | 40 | 6520 | 300 |   | 40-6520-300 | 91.07 |   |
| 33 | 9 | 1325 | Whitfield Tax Services, Inc. | WT-2602-039 | 2026-02-01 | 01/26 Tax assessor-collector, 60% | 20 | 6350 | 000 |   | 20-6350-000 | 1913.76 | 3189.6 |
| 34 | 9 | 1325 | Whitfield Tax Services, Inc. | WT-2602-039 | 2026-02-01 | 01/26 Tax assessor-collector, 40% | 10 | 6350 | 000 |   | 10-6350-000 | 1275.84 |   |
| 35 | 10 | 1340 | West Prairie Regional Water Authority | PF-2601-118 | 2026-02-05 | 01/26 Pumpage fee, Well 1 | 10 | 6220 | 101 |   | 10-6220-101 | 19203.8 | 71964.1 |
| 36 | 10 | 1340 | West Prairie Regional Water Authority | PF-2601-118 | 2026-02-05 | 01/26 Pumpage fee, Well 2 | 10 | 6220 | 102 |   | 10-6220-102 | 16597.3 |   |
| 37 | 10 | 1340 | West Prairie Regional Water Authority | PF-2601-118 | 2026-02-05 | 01/26 Surface water, WP2 | 10 | 6210 | 102 |   | 10-6210-102 | 36163 |   |
| 38 | 11 | 1090 | Brazoria Biosolids Hauling | 26-1098 | 2026-01-30 | 01/26 Sludge hauling, 5 loads | 40 | 6730 | 300 |   | 40-6730-300 | 2775 | 2775 |
| 39 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Operator contract | 10 | 6410 | 000 |   | 10-6410-000 | 15881.4 | 41681.5 |
| 40 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Operator contract, WWTP | 40 | 6410 | 300 |   | 40-6410-300 | 9450 |   |
| 41 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Customer billing | 10 | 6420 | 000 |   | 10-6420-000 | 2552.34 |   |
| 42 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Taps, 3 | 10 | 6430 | 000 |   | 10-6430-000 | 2355 |   |
| 43 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Builder inspections, 8 | 10 | 6440 | 000 |   | 10-6440-000 | 680 |   |
| 44 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Repairs, WP2 | 10 | 6610 | 102 |   | 10-6610-102 | 1122.4 |   |
| 45 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Repairs, mains and meters | 10 | 6610 | 110 |   | 10-6610-110 | 4806.15 |   |
| 46 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Repairs, LS1 | 10 | 6620 | 201 |   | 10-6620-201 | 834 |   |
| 47 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Repairs, SS stoppage | 10 | 6620 | 210 |   | 10-6620-210 | 610 |   |
| 48 | 12 | 1305 | Sweetgum Utility Operations, Inc. | SUO-26-0107 | 2026-02-06 | 01/26 Repairs, WWTP | 40 | 6620 | 300 |   | 40-6620-300 | 3390.25 |   |
| 49 | 13 | 1216 | Nichols Abernathy LLP | 118655 | 2026-02-05 | 01/26 Legal fees | 10 | 6310 | 000 |   | 10-6310-000 | 3106.75 | 3106.75 |
| 50 | 14 | 1216 | Nichols Abernathy LLP | 118656 | 2026-02-05 | 01/26 Legal, Series 2026 bonds | 10 | 1320 | 000 | BI26 | 10-1320-000-BI26 | 1156 | 1156 |
| 51 | 15 | 1262 | Rose &amp; Calloway Engineers, Inc. | 2026-0117 | 2026-02-04 | 01/26 Engineering, general | 10 | 6320 | 000 |   | 10-6320-000 | 4118.3 | 6458.3 |
| 52 | 15 | 1262 | Rose &amp; Calloway Engineers, Inc. | 2026-0117 | 2026-02-04 | 01/26 Engineering, WWTP permit | 40 | 6320 | 300 |   | 40-6320-300 | 2340 |   |
| 53 | 16 | 1262 | Rose &amp; Calloway Engineers, Inc. | 2026-0118 | 2026-02-04 | 01/26 Eng. construction phase, WP2 exp. | 30 | 7210 | 102 | WP2X | 30-7210-102-WP2X | 14934 | 14934 |
| 54 | 17 | 1262 | Rose &amp; Calloway Engineers, Inc. | 2026-0119 | 2026-02-04 | 01/26 Eng. design, LS3 rehab, 70% | 10 | 7210 | 203 | LS3R | 10-7210-203-LS3R | 11520 | 11520 |
| 55 | 18 | 1333 | Trinity Bend Constructors, Inc. | PE-03 | 2026-01-31 | 01/26 WP2 expansion, work complete PE 3 | 30 | 7220 | 102 | WP2X | 30-7220-102-WP2X | 341900 | 307710 |

… (13 more rows in the original file)

**Sheet: Summary**

| Batch summary by fund |   |   |
|---|---|---|
| 2026-02 |   |   |
| Fund | Name | Amount to pay |
| 10 | General Fund | 184871 |
| 20 | Debt Service Fund | 4163.76 |
| 30 | Capital Projects Fund | 324858 |
| 40 | Regional WWTP Fund | 30322.7 |
|   | Total batch | 544215 |
|   | Documents as billed, credits deducted | 544215 |
|   | Less sales tax not paid | 0 |
|   | Documents to pay | 544215 |
|   | Difference from total batch | 0 |

## LPMUD\_Batch\_2026-03.xlsx

[Open the file](inputs/LPMUD_Batch_2026-03.xlsx) · Excel workbook, 14 KB

**Sheet: Batch**

| Langham Prairie Municipal Utility District |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Batch |   | 2026-03 |   |   |   |   |   |   |   |   |   |   |   |
| Post date |   | 2026-03-19 |   |   |   |   |   |   |   |   |   |   |   |
| Coded by |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Doc no. | Vendor no. | Payee | Invoice no. | Invoice date | Description | Fund | Account | Location | Project | GL code | Amount | Document total |

**Sheet: Summary**

| Batch summary by fund |   |   |
|---|---|---|
| 2026-03 |   |   |
| Fund | Name | Amount to pay |
| 10 | General Fund | 0 |
| 20 | Debt Service Fund | 0 |
| 30 | Capital Projects Fund | 0 |
| 40 | Regional WWTP Fund | 0 |
|   | Total batch | 0 |
|   | Documents as billed, credits deducted |   |
|   | Less sales tax not paid |   |
|   | Documents to pay | 0 |
|   | Difference from total batch | 0 |

## LPMUD\_Code\_List.xlsx

[Open the file](inputs/LPMUD_Code_List.xlsx) · Excel workbook, 16 KB

**Sheet: Accounts**

| Langham Prairie MUD: accounts |   |   |   |   |   |
|---|---|---|---|---|---|
| District 0417. Updated March 2, 2026 |   |   |   |   |   |
| Account | Title | Type | Funds | Location | Use |
| 1320 | Due from Capital Projects, bond costs advanced | Asset | 10 | 000 | Costs of a bond issue that has not sold yet. Project code required. |
| 1350 | Accounts receivable, reimbursable costs | Asset | 10, 40 | 000 | Costs the District will bill back to a third party. |
| 1400 | Prepaid expenses | Asset | 10, 40 | 000 | See procedure section 5.1. |
| 2060 | Retainage payable | Liability | 10, 30 | 000 | Retainage withheld on construction pay estimates. Project code required. |
| 2150 | Customer meter deposits | Liability | 10 | 000 | Deposits of water and sewer customers. |
| 2155 | Builder deposits | Liability | 10 | 000 | Deposits of homebuilders, refunded after final inspection. |
| 6110 | Director fees | Expense | 10 | 000 | Payroll only. Not used in the invoice batch. |
| 6130 | Director travel and conferences | Expense | 10 | 000 | Registration, lodging, meals, parking, mileage. |
| 6210 | Purchased surface water | Expense | 10 | Site | Water authority delivered water. Site of the take point. |
| 6220 | Groundwater pumpage fees | Expense | 10 | Site | Water authority fee on well pumpage. Site of the well. |
| 6310 | Legal fees | Expense | 10, 40 | 000 |   |
| 6320 | Engineering fees | Expense | 10, 40 | 000 | Not for capital projects (7210) or bond issues (1320). |
| 6330 | Auditing fees | Expense | 10, 40 | 000 |   |
| 6340 | Bookkeeping fees | Expense | 10, 40 | 000 |   |
| 6350 | Tax assessor-collector fees | Expense | 10, 20 | 000 | Split 20/10. See Schedule A. |
| 6355 | Appraisal district fees | Expense | 10, 20 | 000 | Split 20/10. See Schedule A. |
| 6360 | Delinquent tax attorney | Expense | 20 | 000 |   |
| 6410 | Operator, base contract | Expense | 10, 40 | 000 | Monthly base fee only. |
| 6420 | Operator, customer billing | Expense | 10 | 000 | Bill print and mail, delinquent letters, disconnects and reconnects. |
| 6430 | Tap connections | Expense | 10 | 000 | Taps and new meter sets for builders. |
| 6440 | Builder inspections | Expense | 10 | 000 |   |
| 6450 | Garbage and recycling | Expense | 10 | 000 |   |
| 6460 | Security patrol | Expense | 10 | 000 |   |
| 6510 | Electricity | Expense | 10, 40 | Site | Includes street lights (site 600). |
| 6520 | Natural gas | Expense | 10, 40 | Site | Generators. |
| 6530 | Telephone and telemetry | Expense | 10, 40 | Site |   |
| 6610 | Repairs and maintenance, water system | Expense | 10 | Site | Water plants, wells, mains, valves, hydrants, meters. |
| 6620 | Repairs and maintenance, sewer system | Expense | 10, 40 | Site | Lift stations, sewer mains, manholes. All Regional WWTP repairs (fund 40). |
| 6630 | Repairs and maintenance, drainage | Expense | 10 | Site | Detention ponds, storm sewers, inlets, outfalls. Includes inspections. |
| 6640 | Repairs and maintenance, parks | Expense | 10 | Site |   |
| 6650 | Mowing and grounds | Expense | 10, 40 | Site | Scheduled mowing and grounds care at any site. Grounds repairs go to the repair account. |
| 6710 | Chemicals | Expense | 10, 40 | Site |   |
| 6720 | Laboratory testing | Expense | 10, 40 | Site | Distribution system samples are site 110. |
| 6730 | Sludge hauling | Expense | 40 | Site |   |
| 6740 | Permits and regulatory fees | Expense | 10, 40 | 000 | Agency fees, whether billed direct or advanced by a vendor. |
| 6810 | Insurance and bonds | Expense | 10, 40 | 000 |   |
| 6820 | Published notices | Expense | 10 | 000 | Hearings, elections, rate orders. Not bid notices (7250). |
| 6830 | Printing, postage, office and meeting supplies | Expense | 10 | 000 |   |
| 6840 | Dues and memberships | Expense | 10 | 000 |   |
| 6850 | Website and communications | Expense | 10 | 000 |   |
| 7100 | Capital outlay, equipment | Expenditure | 10, 40 | Site | Complete new or replacement units. See procedure section 5.2. |
| 7210 | Capital project, engineering | Expenditure | 10, 30, 40 | Site | Project code required. |
| 7220 | Capital project, construction | Expenditure | 10, 30, 40 | Site | Project code required. |
| 7240 | Capital project, materials testing | Expenditure | 10, 30, 40 | Site | Project code required. |
| 7250 | Capital project, advertising, legal, permits | Expenditure | 10, 30, 40 | Site | Includes notices to bidders. Project code required. |
| 8100 | Bond principal | Expenditure | 20 | 000 | Wire only. Series code required. |
| 8200 | Bond interest | Expenditure | 20 | 000 | Wire only. Series code required. |
| 8300 | Paying agent fees | Expenditure | 20 | 000 | Series code required. |
| 8400 | Arbitrage rebate services | Expenditure | 20 | 000 | Series code required. |

**Sheet: Locations**

| Langham Prairie MUD: locations |   |   |   |   |
|---|---|---|---|---|
| District 0417. Updated March 2, 2026 |   |   |   |   |
| Location | Name | Address | Also called | Electric ESI ID |
| 000 | District-wide / no site |   | Used where the account shows 000 |   |
| 101 | Water Plant No. 1 | 17410 Langham Hollow Dr | WP1, Langham Hollow plant, Well 1 | 1008901018340055170100 |
| 102 | Water Plant No. 2 | 6225 Tule Marsh Ln | WP2, Tule Marsh plant, second plant, Well 2 | 1008901018340055170225 |
| 110 | Water distribution system | Various | Mains, valves, hydrants (FH), customer meters |   |
| 201 | Lift Station No. 1 | 17102 Sedge Wren Ct | LS1, Sedge Wren LS | 1008901018340055171012 |
| 202 | Lift Station No. 2 | 6510 Barker Fork Rd | LS2, Barker Fork LS | 1008901018340055171087 |
| 203 | Lift Station No. 3 | 18033 Coneflower Trl | LS3, Coneflower LS, Section 9 LS | 1008901018340055171140 |
| 210 | Sanitary sewer collection system | Various | SS mains, manholes (MH), service leads |   |
| 300 | Regional WWTP | 5900 Ditch Bank Rd | WWTP, STP, regional plant, joint plant. Includes headworks lift station (meter 2) | 1008901018340055173301; 1008901018340055173302 |
| 401 | Detention Pond A | 17750 Langham Hollow Dr | North basin |   |
| 402 | Detention Pond B | 18110 Coneflower Trl | South basin, Pond B pump | 1008901018340055174020 |
| 410 | Storm sewers and outfalls | Various | Inlets, storm lines, street outfalls not at a pond |   |
| 500 | Langham Prairie Park | 17600 Langham Hollow Dr | Park, pavilion | 1008901018340055175005 |
| 600 | Street lights | Various | Unmetered lighting | 1008901018340055176000 |

**Sheet: Projects**

| Langham Prairie MUD: projects |   |   |   |   |   |
|---|---|---|---|---|---|
| District 0417. Updated March 2, 2026 |   |   |   |   |   |
| Project | Name | Fund | Location | Status | Note |
| WP2X | Water Plant No. 2 Expansion | 30 | 102 | Active | Series 2024 bond proceeds. Contractor: Trinity Bend Constructors. |
| LS3R | Lift Station No. 3 Rehabilitation | 10 | 203 | Active | Paid from General Fund surplus. Design complete, bids due March 24, 2026. |
| BI26 | Series 2026 bond issue | 10 | 000 | Active | Not sold. Sale expected August 2026. Code to 10-1320 until closing. |
| WWB2 | WWTP Blower Replacement | 40 | 300 | Closed 06/2025 | Do not use. |
| S2019 | Unlimited Tax Bonds, Series 2019 | 20 | 000 | Active | Debt service accounts 8100 to 8400 only. |
| S2024 | Unlimited Tax Bonds, Series 2024 | 20 | 000 | Active | Debt service accounts 8100 to 8400 only. |

**Sheet: Vendors**

| Langham Prairie MUD: vendors |   |   |   |   |
|---|---|---|---|---|
| District 0417. Updated March 2, 2026 |   |   |   |   |
| Vendor no. | Name | Type | Status | Note |
| 1005 | Gulf Prairie District Services, LLC | Bookkeeper | Active |   |
| 1023 | Wayne Burke | Director | Active | Expense reimbursement only |
| 1024 | Nancy Wagner | Director | Active | Expense reimbursement only |
| 1071 | Alder Creek Materials Testing | Materials testing | Active |   |
| 1078 | Bayport Chemical Supply | Chemicals | Active |   |
| 1090 | Brazoria Biosolids Hauling | Sludge hauling | Active |   |
| 1096 | The Cypress Ledger | Newspaper | Active |   |
| 1109 | Cardinal Stormwater Solutions | Drainage | Active |   |
| 1115 | Bluestem Disposal Services | Garbage | Active |   |
| 1120 | Cy-Tex Waste, Inc. | Garbage | Inactive 12/2023 | Replaced by 1115 |
| 1147 | Green Heron Grounds Care | Mowing | Active |   |
| 1153 | Harbor Point Insurance Agency | Insurance | Active |   |
| 1162 | Kirby-Moss Pump &amp; Electric Co. | Pumps and motors | Active |   |
| 1180 | Lone Prairie Power | Electricity | Active | Acct 400 118 2207 |
| 1188 | Highmark Tank Inspection | Tank inspection | Active |   |
| 1195 | Pecan Street Arbitrage Consultants | Arbitrage | Active |   |
| 1204 | Magnolia Analytical Laboratories | Laboratory | Active |   |
| 1216 | Nichols Abernathy LLP | Attorney | Active | Client 0417 |
| 1251 | Republic Plains Trust Company, N.A. | Paying agent | Active |   |
| 1262 | Rose &amp; Calloway Engineers, Inc. | Engineer | Active | Job series 2204 |
| 1277 | Signal Ridge Telemetry | Telemetry | Active |   |
| 1283 | Ironwood Generator Service | Generators | Active |   |
| 1290 | Stonegate Patrol Services, Inc. | Security patrol | Active |   |
| 1298 | Sweetgum Utility Ops (old remit) | Operator | Inactive 03/2022 | Use 1305 |
| 1305 | Sweetgum Utility Operations, Inc. | Operator | Active |   |
| 1318 | Westmoor Hardware &amp; Supply | Hardware | Active | Charge acct 60417 |
| 1325 | Whitfield Tax Services, Inc. | Tax assessor-collector | Active |   |
| 1333 | Trinity Bend Constructors, Inc. | Contractor | Active | WP2X |
| 1340 | West Prairie Regional Water Authority | Water authority | Active | Member 118 |
| 1352 | Gulf Coast Gas Delivery | Natural gas | Active |   |
| 1360 | Texas District Directors Association | Dues | Active |   |
| 1367 | Townline Web Services | Website | Active |   |
| 9999 | One-time payee | Refunds | Active | Type the payee name in the Payee column |

## LPMUD\_Invoices\_2026-03-19.pdf

[Open the file](inputs/LPMUD_Invoices_2026-03-19.pdf) · PDF, 1.0 MB

```
--- page 1 of 33 ---
Lone Prairie Power
Commercial and governmental accounts   800-555-0144
Summary bill
Account name
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Account no.
400 118 2207
Invoice no.
7720418836
Invoice date
02/27/2026
Billing period
01/27/2026 – 02/25/2026
Due date
03/20/2026
Previous balance
18,204.17
Payment received 02/20/2026, thank you
(18,204.17)
Balance forward
0.00
Current energy charges
11,579.91
Current delivery and pass-through charges
6,266.97
State and local sales tax
Exempt
TOTAL AMOUNT DUE
$17,846.88
10 service points. Detail by ESI ID is on page 2.
Remit to Lone Prairie Power, PO Box 660417, Dallas, TX 75266. Page 1 of 2
1

--- page 2 of 33 ---
Service point detail
Account 400 118 2207   Invoice 7720418836   02/27/2026
ESI ID
Service address
kWh
Energy
Delivery
Total
1008901018340055170100
17410 Langham Hollow Dr
48,210
2,863.67
1,522.61
4,386.28
1008901018340055170225
6225 Tule Marsh Ln
39,460
2,343.92
1,249.61
3,593.53
1008901018340055171012
17102 Sedge Wren Ct
3,985
236.71
142.79
379.50
1008901018340055171087
6510 Barker Fork Rd
5,240
311.26
181.95
493.21
1008901018340055171140
18033 Coneflower Trl
2,716
161.33
103.20
264.53
1008901018340055173301
5900 Ditch Bank Rd  MTR 1
71,820
4,266.11
2,259.24
6,525.35
1008901018340055173302
5900 Ditch Bank Rd  MTR 2
12,375
735.08
404.56
1,139.64
1008901018340055174020
18110 Coneflower Trl
1,148
68.19
54.28
122.47
1008901018340055175005
17600 Langham Hollow Dr
1,862
110.60
76.55
187.15
1008901018340055176000
Unmetered – street lighting, 214 lamps
8,132
483.04
272.18
755.22
Total, 10 service points
194,948
17,846.88
Page 2 of 2
1, p. 2

--- page 3 of 33 ---
Bluestem Disposal Services
PO Box 41877, Houston, TX 77241   713-555-0142
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
BDS-094417
Date
03/01/2026
Account
LPMUD-01
Service period
March 1–31, 2026
Terms
Net 30
Description
Homes
Rate
Amount
Residential curbside garbage, 2x weekly, and recycling, 1x weekly
1,806
$21.35
38,558.10
TOTAL DUE
$38,558.10
Home count per operator’s February 25 occupied-connection report.
Remit to Bluestem Disposal Services, PO Box 41877, Houston, TX 77241. Please show invoice BDS-094417 on your payment.
2

--- page 4 of 33 ---
Stonegate Patrol Services, Inc.
11220 Jones Rd W, Ste 140, Houston, TX 77065
281-555-0117
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
20260302-18
Date
03/02/2026
Contract
LP-2024 patrol agreement
Billing
Quarterly in advance
Due
April 1, 2026
Description
Months
Monthly rate
Amount
Dedicated neighborhood patrol, 2 officers, April 1, 2026 through June 30,
2026
3
$11,840.00
35,520.00
TOTAL DUE
$35,520.00
Monthly activity summary is sent to the Board under separate cover.
Remit to Stonegate Patrol Services, Inc., 11220 Jones Rd W, Ste 140, Houston, TX 77065. Please show invoice 20260302-18 on your payment.
3

--- page 5 of 33 ---
Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410, Houston, TX 77042  ·  713-555-0160
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
GP-26-0388
Date
03/03/2026
Client
Langham Prairie MUD
Period
February 2026
Terms
Payable at March meeting
Description
Amount
District
Monthly bookkeeping, cash and investment reports, meeting attendance
2,875.00
Copies, postage and courier, board packets
118.46
Subtotal
2,993.46
Regional Wastewater Treatment Plant
Monthly joint-facility accounting and participant billing
725.00
Subtotal
725.00
TOTAL DUE
$3,718.46
Remit to Gulf Prairie District Services, LLC, 9800 Richmond Ave, Ste 410, Houston, TX 77042. Please show invoice GP-26-0388 on your payment.
4

--- page 6 of 33 ---
KIRBY-MOSS PUMP & ELECTRIC CO.
4415 Hempstead Rd, Houston, TX 77008
713-555-0128
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
61877
Date
02/18/2026
Job
26-0214
Job site
Barker Fork LS, 6510 Barker Fork Rd
Ordered by
R. Herrera, Sweetgum Utility
Qty
Description
Unit price
Amount
1
Submersible sewage pump, 40 HP, 460V, 8" disch., new, S/N 0426-71938
16,480.00
16,480.00
1
Freight, factory to site
685.00
685.00
1
Crane truck, 1/2 day
950.00
950.00
14
Labor hrs, pull failed pump #2, set new pump, guide rail shoe, megger
and start-up
128.00
1,792.00
TOTAL DUE
$19,907.00
Failed pump (1998, windings grounded, not economical to
rebuild) hauled off for scrap. 24-month mfr. warranty.
Remit to Kirby-Moss Pump & Electric Co., 4415 Hempstead Rd, Houston, TX 77008. Please show invoice 61877 on your payment.
5

--- page 7 of 33 ---
KIRBY-MOSS PUMP & ELECTRIC CO.
4415 Hempstead Rd, Houston, TX 77008
713-555-0128
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
61902
Date
02/26/2026
Job
26-0231
Job site
WP1, 17410 Langham Hollow Dr
Ordered by
R. Herrera, Sweetgum Utility
Qty
Description
Unit price
Amount
1
Booster pump #3, 75 HP: pull, tear down, inspect
1,150.00
1,150.00
1
Bearing set, mechanical seal, wear rings, shaft sleeve
3,274.00
3,274.00
1
Motor: clean, dip and bake, new bearings, balance
2,690.00
2,690.00
15
Labor hrs, reinstall, laser align, test
128.00
1,920.00
TOTAL DUE
$9,034.00
Existing pump and motor rebuilt and returned to service
2/25.
Remit to Kirby-Moss Pump & Electric Co., 4415 Hempstead Rd, Houston, TX 77008. Please show invoice 61902 on your payment.
6

--- page 8 of 33 ---
Bayport Chemical Supply
2207 Choate Rd, Pasadena, TX 77507  |  281-555-0173
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
BC-88437
Date
02/23/2026
Customer
40217
PO
Standing
Delivered
02/20/2026
Ship to
Product
Qty
Unit
Price
Amount
WP1 Langham Hollow
Sodium hypochlorite 12.5%, bulk
610
gal
2.18
1,329.80
WP1 Langham Hollow
Liquid ammonium sulfate 40%
110
gal
3.64
400.40
WP2 Tule Marsh
Sodium hypochlorite 12.5%, bulk
480
gal
2.18
1,046.40
WP2 Tule Marsh
Liquid ammonium sulfate 40%
85
gal
3.64
309.40
Regional WWTP
Sodium hypochlorite 12.5%, bulk
900
gal
2.18
1,962.00
Regional WWTP
Cationic emulsion polymer, 55-gal drum
2
dr
742.00
1,484.00
TOTAL DUE
$6,532.00
Governmental exemption on file. No sales tax charged.
Remit to Bayport Chemical Supply, 2207 Choate Rd, Pasadena, TX 77507. Please show invoice BC-88437 on your payment.
7

--- page 9 of 33 ---
Bayport Chemical Supply
2207 Choate Rd, Pasadena, TX 77507  |  281-555-0173
CREDIT MEMO
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Credit memo no.
CM-2096
Date
02/23/2026
Customer
40217
Applies to
Invoice BC-88104, 01/21/2026
Returned
02/20/2026
Ship to
Product
Qty
Unit
Price
Amount
WP2 Tule Marsh
Liquid ammonium sulfate 40%, 55-gal drum,
unopened, returned
2
dr
(200.20)
(400.40)
TOTAL CREDIT
(400.40)
Second plant switched to bulk LAS in January; two sealed drums taken back at
full price.
Bayport Chemical Supply   Apply to open balance.
8

--- page 10 of 33 ---
Magnolia Analytical Laboratories
6310 Windfern Rd, Houston, TX 77040  ·  713-555-0109
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
M2602-0715
Date
03/02/2026
Client
Langham Prairie MUD
Samples received
02/02 – 02/27/2026
Report
M2602-0715-A
Sample point
Analysis
No.
Each
Amount
Drinking water
Distribution system, routine sites
Total coliform / E. coli
12
23.00
276.00
Distribution system, dead-end mains
Nitrite, free ammonia, monochloramine
8
34.00
272.00
WP1 entry point
Nitrate, nitrite
1
58.00
58.00
WP2 entry point
Nitrate, nitrite
1
58.00
58.00
Subtotal
664.00
Wastewater
Regional WWTP, final effluent
CBOD5, TSS, NH3-N, composite
8
96.00
768.00
Regional WWTP, final effluent
E. coli, grab
8
31.00
248.00
Regional WWTP, digester
Sludge % solids, TCLP metals
1
285.00
285.00
Subtotal
1,301.00
TOTAL DUE
$1,965.00
Remit to Magnolia Analytical Laboratories, 6310 Windfern Rd, Houston, TX 77040. Please show invoice M2602-0715 on your payment.
9

--- page 11 of 33 ---
Green Heron Grounds Care
PO Box 1184, Cypress, TX 77410   281-555-0191
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
3316
Date
02/28/2026
Property
Langham Prairie MUD
Month
February 2026
Crew lead
J. Garrett
Area
Work performed
Visits
Rate
Amount
Contract mowing
North basin
Mow floor and slopes, trim pilot channel
1
1,480.00
1,480.00
South basin
Mow floor and slopes
1
1,265.00
1,265.00
Water Plant 1
Mow, edge, weed control in yard
2
120.00
240.00
Water Plant 2
Mow, edge, weed control in yard
2
120.00
240.00
LS 1, Sedge Wren
Mow and trim fence line
2
47.50
95.00
LS 2, Barker Fork
Mow and trim fence line
2
47.50
95.00
LS 3, Coneflower
Mow and trim fence line
2
47.50
95.00
Regional plant, Ditch Bank Rd
Mow site and entry drive
2
205.00
410.00
Langham Prairie Park
Mow, edge, blow walks, beds
4
462.50
1,850.00
Subtotal
5,770.00
Extra work
Langham Prairie Park
Irrigation zone 4: replace valve and 3 broken heads
(parts and labor)
387.20
Subtotal
387.20
TOTAL DUE
$6,157.20
Remit to Green Heron Grounds Care, PO Box 1184, Cypress, TX 77410. Please show invoice 3316 on your payment.
10

--- page 12 of 33 ---
Signal Ridge Telemetry
1600 Industrial Blvd, Sugar Land, TX 77478  ·  281-555-0155
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
SRT-55120
Date
03/01/2026
Account
LPM-7731
Service
March 1–31, 2026
Terms
Due on receipt
Site
Description
Monthly
Amount
Water Plant 1
Cellular SCADA link and alarm callout
64.50
64.50
Water Plant 2
Cellular SCADA link and alarm callout
64.50
64.50
Lift Station 1
Cellular SCADA link and alarm callout
64.50
64.50
Lift Station 2
Cellular SCADA link and alarm callout
64.50
64.50
Lift Station 3
Cellular SCADA link and alarm callout
64.50
64.50
Regional WWTP
Cellular SCADA link and alarm callout
64.50
64.50
Lift Station 3
SIM replacement and re-activation, 2/19, one time
35.00
35.00
TOTAL DUE
$422.00
Remit to Signal Ridge Telemetry, 1600 Industrial Blvd, Sugar Land, TX 77478. Please show invoice SRT-55120 on your payment.
11

--- page 13 of 33 ---
The Cypress Ledger
PO Box 730, Cypress, TX 77410  ·  281-555-0122
INVOICE
To
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
L-20260227-06
Date
02/27/2026
Advertiser
Langham Prairie MUD
Class
Legal and public notices
Affidavit
Enclosed with original
Run date(s)
Notice
Lines
Runs
Amount
02/12
Notice of public hearing: proposed water and sewer rate order
47
1
164.50
02/19, 02/26
Notice to bidders: Lift Station No. 3 Rehabilitation
59
2
413.00
TOTAL DUE
$577.50
Remit to The Cypress Ledger, PO Box 730, Cypress, TX 77410. Please show invoice L-20260227-06 on your payment.
12

--- page 14 of 33 ---
13

--- page 15 of 33 ---
14

--- page 16 of 33 ---
Harbor Point Insurance Agency
1330 Post Oak Blvd, Ste 2100, Houston, TX 77056  |  713-555-0184
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
HP-30271
Date
03/04/2026
Insured
Langham Prairie MUD
Policy term
04/01/2026 – 04/01/2027
Premium due
April 1, 2026
Coverage
Policy no.
Term
Amount
District
Property, equipment and general liability
TWD-551208-07
12 months
28,920.00
Directors and officers liability
TWD-551209-07
12 months
4,260.00
Umbrella, $5,000,000
TWD-551210-07
12 months
3,600.00
Subtotal
36,780.00
Langham Prairie Regional Wastewater Treatment Plant
Property and pollution liability
TWD-551211-07
12 months
17,340.00
Subtotal
17,340.00
TOTAL DUE
$54,120.00
Remit to Harbor Point Insurance Agency, 1330 Post Oak Blvd, Ste 2100, Houston, TX 77056. Please show invoice HP-30271 on your payment.
15

--- page 17 of 33 ---
Republic Plains Trust Company, N.A.
700 Milam St, 14th Floor, Houston, TX 77002  ·  713-555-0135
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
RPT-8840216
Date
03/02/2026
Issuer
Langham Prairie MUD
Department
Corporate Trust, Houston
Terms
Net 30
Issue
Service
Period
Amount
Unlimited Tax Bonds, Series 2019
Paying agent / registrar
3/1/26 – 2/28/27
750.00
Unlimited Tax Bonds, Series 2024
Paying agent / registrar
3/1/26 – 2/28/27
750.00
TOTAL DUE
$1,500.00
Remit to Republic Plains Trust Company, N.A., 700 Milam St, 14th Floor, Houston, TX 77002. Please show invoice RPT-8840216 on your payment.
16

--- page 18 of 33 ---
Whitfield Tax Services, Inc.
13105 Northwest Fwy, Ste 600, Houston, TX 77040
713-555-0171
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
WT-2603-041
Date
03/01/2026
District
Langham Prairie MUD
Period
February 2026
Tax year
2025
Description
Basis
Amount
Tax assessor-collector
Monthly assessing and collecting services
2,080 accts x $1.50
3,120.00
Supplemental roll 5: statements, postage, copies
At cost
148.35
Subtotal
3,268.35
Advanced for District
Appraisal district assessment, 1st quarter 2026, paid 2/27 ck 20914
At cost
5,406.00
Subtotal
5,406.00
TOTAL DUE
$8,674.35
Remit to Whitfield Tax Services, Inc., 13105 Northwest Fwy, Ste 600, Houston, TX 77040. Please show invoice WT-2603-041 on your payment.
17

--- page 19 of 33 ---
West Prairie Regional Water Authority
3400 Katy Hockley Rd, Katy, TX 77493   281-555-0148
STATEMENT OF FEES
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
PF-2602-118
Date
03/05/2026
Member
118 – Langham Prairie MUD
Month
February 2026
Due
April 10, 2026
Source
Meter reads (1,000 gal)
Usage
Rate
Amount
Groundwater pumpage fee
Well 1, at Water Plant No. 1
884,120 – 889,332
5,212
$3.85
20,066.20
Well 2, at Water Plant No. 2
612,905 – 616,972
4,067
$3.85
15,657.95
Subtotal
35,724.15
Surface water delivered
Take point at Water Plant No. 2
207,448 – 216,088
8,640
$4.30
37,152.00
Subtotal
37,152.00
TOTAL DUE
$72,876.15
Remit to West Prairie Regional Water Authority, 3400 Katy Hockley Rd, Katy, TX 77493. Please show invoice PF-2602-118 on your payment.
18

--- page 20 of 33 ---
BRAZORIA BIOSOLIDS HAULING
CR 48, Rosharon, TX 77583
281-555-0166
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
26-1173
Date
02/27/2026
Generator
Langham Prairie Reg. WWTP
Site
5900 Ditch Bank Rd
Terms
Net 30
Date
Manifest
Load
Gal
Rate/gal
Amount
02/03
BB-40812
Liquid sludge, 2.1% solids
6,000
0.0925
555.00
02/05
BB-40827
Liquid sludge, 2.1% solids
6,000
0.0925
555.00
02/11
BB-40866
Liquid sludge, 2.1% solids
6,000
0.0925
555.00
02/13
BB-40879
Liquid sludge, 2.1% solids
6,000
0.0925
555.00
02/20
BB-40931
Liquid sludge, 2.1% solids
6,000
0.0925
555.00
02/26
BB-40977
Liquid sludge, 2.1% solids
6,000
0.0925
555.00
02/26
Digester decant, vac truck stand-by 1.5 hr
180.00
TOTAL DUE
$3,510.00
Remit to Brazoria Biosolids Hauling, CR 48, Rosharon, TX 77583. Please show invoice 26-1173 on your payment.
19

--- page 21 of 33 ---
Cardinal Stormwater Solutions
22018 Franz Rd, Katy, TX 77449  |  281-555-0133
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
CSS-7042
Date
03/04/2026
Proposal
P-2611, approved 1/15/2026
Work dates
February 9–20, 2026
Contact
Field office, Katy
Item
Location
Description
Amount
1
Pond A
Quarterly inspection and report
325.00
2
Pond B
Quarterly inspection and report
325.00
3
Pond B
Repair eroded slope at outfall: regrade, filter fabric, 62 tons rip-rap,
hydromulch
14,650.00
4
Tule Marsh Ln outfall
Remove silt and debris from 48" storm sewer outfall to channel
1,120.00
5
District
Storm water quality permit renewal fee, advanced to County, receipt
26-00914
480.00
TOTAL DUE
$16,900.00
Remit to Cardinal Stormwater Solutions, 22018 Franz Rd, Katy, TX 77449. Please show invoice CSS-7042 on your payment.
20

--- page 22 of 33 ---
Sweetgum Utility Operations, Inc.
15903 Telge Rd, Cypress, TX 77429   281-555-0105
MONTHLY OPERATIONS INVOICE
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
SUO-26-0207
Invoice date
03/06/2026
Services for
February 2026
District Manager
Roger Herrera
A. Contract operations
Water and sewer system operations
1,842 conn.
$8.65
15,933.30
Regional WWTP operations, fixed monthly fee
1
$9,450.00
9,450.00
Subtotal
25,383.30
B. Customer billing
Print and mail bills
1,842
$0.94
1,731.48
Delinquent letters
86
$3.50
301.00
Disconnect / reconnect trips
19
$35.00
665.00
Subtotal
2,697.48
C. Builder services
Residential tap and meter set, short side
4
$785.00
3,140.00
Residential tap and meter set, long side
2
$1,145.00
2,290.00
Builder pre-construction and final inspections
11
$85.00
935.00
Subtotal
6,365.00
D. Maintenance and repair (work orders attached)
14 work orders, listed on page 2
26,850.30
TOTAL THIS INVOICE
$61,296.08
Page 1 of 2
21

--- page 23 of 33 ---
Maintenance and repair work orders, February 2026
Invoice SUO-26-0207   Langham Prairie MUD
W.O.
Date
Location and work performed
Labor, equip. and mat’l
41877
02/02
WP1: R&R chlorine feed pump, new diaphragm pump head and tubing
1,940.00
41889
02/04
17318 Sedge Wren: 6" main leak, full-circle clamp, backfill, sod
3,286.40
41902
02/06
LS2: pulled P1, cleared rags, reset, checked amps
712.50
41910
02/09
LS3: replaced 2 float switches and alternator relay
986.25
41915
02/10
6400 blk Barker Fork: FH struck by Ridgeline Paving loader; new hydrant, riser and
valve box. BILL BACK to Ridgeline, claim LP-26-03
7,418.00
41921
02/11
18011 Coneflower: SS stoppage in 8" main, jetted 320 LF
540.00
41933
02/13
WWTP: blower 2, replaced motor bearings and belts, vibration check
4,127.80
41940
02/17
WP2: generator would not transfer; replaced ATS control fuse, tested
465.00
41946
02/18
Changed out 14 dead residential meters @ $230
3,220.00
41951
02/19
MH 118 Tule Marsh: grout I&I leak, new ring and cover
1,875.00
41958
02/20
Curb inlets at Tule Marsh and Langham Hollow: cleared, hauled debris
380.00
41963
02/23
WWTP: replaced DO probe, aeration basin 1, calibrated
1,284.60
41970
02/25
Park: repaired leaking drinking fountain supply line
296.75
41976
02/26
WP1: replaced pressure switch on hydro tank
318.00
Total work orders
26,850.30
Page 2 of 2
21, p. 2

--- page 24 of 33 ---
Sweetgum Utility Operations, Inc.
15903 Telge Rd, Cypress, TX 77429   281-555-0105
CHECK REQUEST: BUILDER DEPOSIT REFUND
District
Langham Prairie MUD
Request date
03/06/2026
Pay to
Ashmoor Homes of Texas, LLC
Address
14140 Southwest Fwy, Ste 250, Sugar Land, TX 77478
Requested by
Roger Herrera, District Manager
Service address
Lot
Deposit received
Final inspection passed
Deposit
18106 Coneflower Trl
Sec 9, Blk 2, Lot 14
09/22/2025
02/12/2026
1,250.00
18114 Coneflower Trl
Sec 9, Blk 2, Lot 16
09/22/2025
02/12/2026
1,250.00
18118 Coneflower Trl
Sec 9, Blk 2, Lot 17
10/06/2025
02/24/2026
1,250.00
Refund due
$3,750.00
No damages or re-inspection fees outstanding on these lots. Builder deposits only; no customer accounts affected.
Roger Herrera
Signature
22

--- page 25 of 33 ---
Nichols Abernathy LLP
1221 McKinney St, Ste 3150, Houston, TX 77010  ·  713-555-0199
STATEMENT FOR SERVICES
To
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
118842
Date
03/05/2026
Client
0417 Langham Prairie MUD
Through
February 28, 2026
Rates
TN $340   PA (paralegal) $165
Date
Tkpr
Services
Hours
Amount
Matter 001 – General counsel
02/03
TN
Review draft rate order; call with operator re tap fees
1.4
476.00
02/10
PA
Prepare agenda, notices and packet for February meeting
2.2
363.00
02/17
TN
Review patrol agreement and insurance renewal terms
1.1
374.00
02/19
TN
Attend Board meeting
3.0
1,020.00
02/24
PA
Minutes of February 19 meeting; certify rate order
1.8
297.00
Costs: recording fees, copies, courier
84.30
Subtotal
2,614.30
Matter 014 – Regional WWTP participation agreement
02/12
TN
Draft second amendment re capacity allocation
3.5
1,190.00
02/25
TN
Conference with participant’s counsel; revise draft
1.6
544.00
Costs: courier
22.75
Subtotal
1,756.75
TOTAL DUE
$4,371.05
Remit to Nichols Abernathy LLP, 1221 McKinney St, Ste 3150, Houston, TX 77010. Please show invoice 118842 on your payment.
23

--- page 26 of 33 ---
Nichols Abernathy LLP
1221 McKinney St, Ste 3150, Houston, TX 77010  ·  713-555-0199
STATEMENT FOR SERVICES
To
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
118843
Date
03/05/2026
Client
0417 Langham Prairie MUD
Through
February 28, 2026
Rates
TN $340   PA (paralegal) $165
Date
Tkpr
Services
Hours
Amount
Matter 022 – Series 2026 Unlimited Tax Bonds
02/05
TN
Review cost summary for bond application; comments to engineer
2.3
782.00
02/18
TN
Draft resolution authorizing application to state commission
1.7
578.00
02/20
PA
Assemble application exhibits
3.1
511.50
TOTAL DUE
$1,871.50
Remit to Nichols Abernathy LLP, 1221 McKinney St, Ste 3150, Houston, TX 77010. Please show invoice 118843 on your payment.
24

--- page 27 of 33 ---
Rose & Calloway Engineers, Inc.
10350 Richmond Ave, Ste 700, Houston, TX 77042  ·  713-555-0113
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
2026-0219
Date
03/04/2026
Job
2204-01, 2204-07
Project
General consulting
Through
February 28, 2026
Description
Qty
Rate
Amount
Job 2204-01  General consultation
Principal engineer: Board meeting, developer inquiries, capacity letters
11.5 hr
$210.00
2,415.00
GIS technician: update system maps, Section 9
12 hr
$95.00
1,140.00
Plots, mileage
86.40
Subtotal
3,641.40
Job 2204-07  Regional WWTP
Project engineer: discharge permit renewal application, design flow review
27 hr
$180.00
4,860.00
Courier to participant district
42.15
Subtotal
4,902.15
TOTAL DUE
$8,543.55
Remit to Rose & Calloway Engineers, Inc., 10350 Richmond Ave, Ste 700, Houston, TX 77042. Please show invoice 2026-0219 on your payment.
25

--- page 28 of 33 ---
Rose & Calloway Engineers, Inc.
10350 Richmond Ave, Ste 700, Houston, TX 77042  ·  713-555-0113
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
2026-0220
Date
03/04/2026
Job
2204-12
Project
Water Plant No. 2 Expansion
Through
February 28, 2026
Description
Qty
Rate
Amount
Construction administration, month 4 of 10
1
$6,850.00
6,850.00
Resident project representative
72 hr
$118.00
8,496.00
RPR mileage
296 mi
$0.725
214.60
TOTAL DUE
$15,560.60
Remit to Rose & Calloway Engineers, Inc., 10350 Richmond Ave, Ste 700, Houston, TX 77042. Please show invoice 2026-0220 on your payment.
26

--- page 29 of 33 ---
Rose & Calloway Engineers, Inc.
10350 Richmond Ave, Ste 700, Houston, TX 77042  ·  713-555-0113
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
2026-0221
Date
03/04/2026
Job
2204-14
Project
Lift Station No. 3 Rehabilitation
Through
February 28, 2026
Description
Qty
Rate
Amount
Design phase, lump sum $38,400: 100% complete less 70% previously billed
30%
$38,400.00
11,520.00
Topographic survey, subconsultant at cost
1
$2,450.00
2,450.00
TOTAL DUE
$13,970.00
Remit to Rose & Calloway Engineers, Inc., 10350 Richmond Ave, Ste 700, Houston, TX 77042. Please show invoice 2026-0221 on your payment.
27

--- page 30 of 33 ---
Rose & Calloway Engineers, Inc.
10350 Richmond Ave, Ste 700, Houston, TX 77042  ·  713-555-0113
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
2026-0222
Date
03/04/2026
Job
2204-15
Project
Bond Application Report No. 7, Series 2026
Through
February 28, 2026
Description
Qty
Rate
Amount
Bond application report, lump sum $46,000: 25% complete
25%
$46,000.00
11,500.00
TOTAL DUE
$11,500.00
Remit to Rose & Calloway Engineers, Inc., 10350 Richmond Ave, Ste 700, Houston, TX 77042. Please show invoice 2026-0222 on your payment.
28

--- page 31 of 33 ---
ALDER CREEK MATERIALS TESTING
8017 Pinemont Dr, Houston, TX 77040
713-555-0126
INVOICE
Bill to
Langham Prairie Municipal Utility District
c/o Gulf Prairie District Services, LLC
9800 Richmond Ave, Ste 410
Houston, TX 77042
Invoice no.
ACT-15528
Date
02/27/2026
Project
Water Plant No. 2 Expansion
Project no.
AC-25-311
Engineer
Rose & Calloway, W. Rose, P.E.
Date
Test
Qty
Rate
Amount
02/04
Field density, GST foundation subgrade
6
42.00
252.00
02/10
Concrete cylinders, GST ring wall, set of 5
4
115.00
460.00
02/10
Technician, slump, air and temperature
7 hr
68.00
476.00
02/24
Concrete cylinders, booster pump slab, set of 5
2
115.00
230.00
02/24
Technician
4 hr
68.00
272.00
Report preparation and P.E. review
1
180.00
180.00
TOTAL DUE
$1,870.00
Remit to Alder Creek Materials Testing, 8017 Pinemont Dr, Houston, TX 77040. Please show invoice ACT-15528 on your payment.
29

--- page 32 of 33 ---
APPLICATION AND CERTIFICATE FOR PAYMENT
Owner
Langham Prairie Municipal Utility District
Project
Water Plant No. 2 Expansion, 6225 Tule Marsh Ln
Contractor
Trinity Bend Constructors, Inc., 5800 Brittmoore Rd, Houston, TX 77041
Engineer
Rose & Calloway Engineers, Inc., Job 2204-12
Pay estimate no.
4
Period
02/01/26 – 02/28/26
Application date
02/28/2026
1. Original contract amount
3,864,500.00
2. Change Order 1
42,300.00
3. Contract amount to date
3,906,800.00
4. Total work completed to date
1,300,090.00
5. Retainage, 10% of line 4
(130,009.00)
6. Total earned less retainage
1,170,081.00
7. Less previous payments, estimates 1 – 3
(911,376.00)
8. CURRENT PAYMENT DUE
258,705.00
    Work completed this period (page 2)
287,450.00
    Retainage withheld this period
(28,745.00)
J. Washington
3/2/26
Contractor: Jeffrey Washington, Project Manager
Walter Rose
3/4/26
Engineer: Walter Rose, P.E., recommended for payment
Page 1 of 2
30

--- page 33 of 33 ---
CONTINUATION SHEET: Pay Estimate No. 4
Water Plant No. 2 Expansion   Period 02/01/26 – 02/28/26
#
Description of work
Scheduled value
Previous
This period
To date
%
1
Mobilization, bonds and insurance
148,500.00
118,800.00
0.00
118,800.00
80
2
Site demolition and earthwork
212,400.00
212,400.00
0.00
212,400.00
100
3
Yard piping and valves
468,300.00
302,860.00
61,240.00
364,100.00
78
4
0.5 MG ground storage tank
1,086,000.00
278,580.00
142,560.00
421,140.00
39
5
Booster pumps and motors (3)
412,800.00
0.00
41,280.00
41,280.00
10
6
Pump building addition
386,500.00
64,000.00
24,770.00
88,770.00
23
7
Chemical feed system
198,000.00
0.00
0.00
0.00
0
8
Electrical and controls
714,000.00
36,000.00
17,600.00
53,600.00
8
9
Emergency generator relocation
96,500.00
0.00
0.00
0.00
0
10
Paving, fencing and site restoration
141,500.00
0.00
0.00
0.00
0
11
Change Order 1: 12" tie-in at Tule Marsh Ln
42,300.00
0.00
0.00
0.00
0
TOTAL
3,906,800.00
1,012,640.00
287,450.00
1,300,090.00
Page 2 of 2
30, p. 2
```
