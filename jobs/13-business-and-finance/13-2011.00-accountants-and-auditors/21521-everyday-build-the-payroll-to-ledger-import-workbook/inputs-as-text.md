# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LedgerLine\_Chart\_of\_Accounts.xlsx

[Open the file](inputs/LedgerLine_Chart_of_Accounts.xlsx) · Excel workbook, 10 KB

**Sheet: Accounts**

| Tenney Linen &amp; Uniform Supply, Inc. |   |   |   |   |
|---|---|---|---|---|
| LedgerLine - Chart of Accounts listing, 10/01/2026 |   |   |   |   |
| Account | Title | Type | Status | Dept required |
| 1010 | Operating Checking | Asset | Active | No |
| 1012 | Payroll Checking (live checks) | Asset | Active | No |
| 1015 | Payroll Clearing | Asset | Active | No |
| 1020 | Money Market | Asset | Active | No |
| 1050 | Petty Cash | Asset | Active | No |
| 1110 | Accounts Receivable - Trade | Asset | Active | No |
| 1115 | Unapplied Cash | Asset | Active | No |
| 1190 | Allowance for Credit Losses | Asset | Active | No |
| 1250 | Employee Pay Advances | Asset | Active | No |
| 1255 | Employee Receivable - Safety Shoes | Asset | Active | No |
| 1310 | Linen &amp; Uniforms - In Stock | Asset | Active | No |
| 1320 | Linen &amp; Uniforms - In Service | Asset | Active | No |
| 1329 | Accum. Amortization - In Service | Asset | Active | No |
| 1340 | Chemicals &amp; Supplies | Asset | Active | No |
| 1410 | Prepaid Insurance | Asset | Active | No |
| 1420 | Prepaid Software &amp; Licenses | Asset | Active | No |
| 1510 | Land | Asset | Active | No |
| 1520 | Building &amp; Improvements | Asset | Active | No |
| 1530 | Plant Machinery | Asset | Active | No |
| 1540 | Route Vehicles | Asset | Active | No |
| 1550 | Office Furniture &amp; Computers | Asset | Active | No |
| 1590 | Accumulated Depreciation | Asset | Active | No |
| 2010 | Accounts Payable - Trade | Liability | Active | No |
| 2015 | Accounts Payable - Conversion | Liability | Inactive | No |
| 2020 | Received Not Invoiced | Liability | Active | No |
| 2110 | Accrued Wages | Liability | Active | No |
| 2115 | Accrued PTO | Liability | Active | No |
| 2121 | Federal Income Tax Withheld | Liability | Active | No |
| 2122 | FICA &amp; Medicare Payable | Liability | Active | No |
| 2123 | WI Withholding Payable | Liability | Active | No |
| 2124 | IL Withholding Payable | Liability | Active | No |
| 2125 | FUTA Payable | Liability | Active | No |
| 2126 | WI Unemployment Payable | Liability | Active | No |
| 2140 | Garnishments &amp; Child Support Payable | Liability | Active | No |
| 2145 | Union Dues Payable | Liability | Active | No |
| 2146 | Union Pension Fund Payable | Liability | Active | No |
| 2147 | Union Dues Payable - Old Local | Liability | Inactive | No |
| 2148 | United Way Payable | Liability | Active | No |
| 2150 | 401(k) Payable - Deferrals, Match &amp; Loans | Liability | Active | No |
| 2155 | HSA Contributions Payable | Liability | Active | No |
| 2160 | Health/Dental/Vision - Employee Share | Liability | Active | No |
| 2162 | Flexible Spending Payable | Liability | Active | No |
| 2164 | Supplemental Insurance Payable | Liability | Active | No |
| 2210 | Sales Tax Payable | Liability | Active | No |
| 2310 | Customer Deposits | Liability | Active | No |
| 2410 | Current Portion of Long-Term Debt | Liability | Active | No |
| 2510 | Equipment Notes Payable | Liability | Active | No |
| 2520 | Mortgage Payable | Liability | Active | No |
| 3010 | Common Stock | Equity | Active | No |
| 3020 | Additional Paid-In Capital | Equity | Active | No |
| 3900 | Retained Earnings | Equity | Active | No |
| 4010 | Healthcare Linen Revenue | Revenue | Active | No |
| 4020 | Hospitality Linen Revenue | Revenue | Active | No |
| 4030 | Uniform Rental Revenue | Revenue | Active | No |
| 4040 | Mats, Towels &amp; Restroom Service | Revenue | Active | No |
| 4050 | Loss &amp; Damage Charges | Revenue | Active | No |
| 4900 | Credits &amp; Allowances | Revenue | Active | No |

… (64 more rows in the original file)

**Sheet: Departments**

| Tenney Linen &amp; Uniform Supply, Inc. |   |   |   |
|---|---|---|---|
| LedgerLine - Departments |   |   |   |
| Dept | Name | Location | Status |
| 000 | Balance Sheet / No Department | - | Active |
| 110 | Soil Sort &amp; Wash | Madison | Active |
| 120 | Finishing &amp; Ironing | Madison | Active |
| 130 | Pack-Out &amp; Stockroom | Madison | Active |
| 140 | Plant Maintenance | Madison | Active |
| 210 | Route Delivery - Madison | Madison | Active |
| 220 | Route Delivery - Janesville | Janesville depot | Active |
| 310 | Sales &amp; Customer Service | Madison | Active |
| 410 | Administration | Madison | Active |

## LedgerLine\_Journal\_Import\_Layout.pdf

[Open the file](inputs/LedgerLine_Journal_Import_Layout.pdf) · PDF, 3 KB

```
LedgerLine Administrator Guide, release 12   Section 7.3
Page 1
LedgerLine General Ledger
Journal Import: File Layout   (Administrator Guide, section 7.3)
Use Journal Import to load journal entries prepared outside LedgerLine. The file is a comma-delimited text file (.csv) holding
one journal entry.
Columns
Row 1 is a header row with these seven names, in this order. Every later row is one journal line.
Column
Format
Notes
JOURNAL
2 letters
Journal code. Payroll is PR.
REF
Text, up to 10 characters
Same on every line. Must not already exist in the journal.
POST_DATE
MM/DD/YYYY
Same on every line. The period must be open.
ACCT
4 digits
Must exist in the chart of accounts and be Active.
DEPT
3 digits, zeros kept
Required for accounts 5000-6999. Use 000 for all other accounts.
DESC
Text, up to 30 characters
Prints in the GL detail. No commas or quotation marks.
AMOUNT
Number, 2 decimals
Debits positive, credits negative (leading minus). No commas, dollar signs or
parentheses.
What LedgerLine checks
1. AMOUNT must add to exactly 0.00 for the file.
2. A line with a zero or blank amount is rejected.
3. Blank rows, total rows and extra columns are rejected.
4. If one line fails, nothing in the file is loaded. The error report lists the row number and the reason.
5. Two lines may carry the same ACCT and DEPT. They post as separate lines in the order given.
6. The limit is 500 lines per file.
Example
JOURNAL,REF,POST_DATE,ACCT,DEPT,DESC,AMOUNT
GJ,GJ083101,08/31/2026,6370,410,August software,1250.00
GJ,GJ083101,08/31/2026,1420,000,August software,-1250.00
To load a file
General Ledger > Journals > Import > choose the file > Validate. When the status reads Ready, choose Post to Batch. The
entry sits in the batch as unposted until a user with approval rights releases it. Attach the support to the batch from the
paperclip icon.
```

## Payroll\_to\_GL\_Notes\_Kai.docx

[Open the file](inputs/Payroll_to_GL_Notes_Kai.docx) · Word document, 37 KB

#### Payroll to GL: what we settled

Kai Payne, last touched Friday 10/2/2026. Maxine has been through all of this and is fine with it.

##### What changed when we left Regent Street

- Stratwell takes the taxes (employee and employer) and pays and files them. So nothing new goes to 2121 through 2126. What is sitting in those accounts is Q3 from Regent and Tuan is clearing it, leave it alone.

- Same story for child support, creditor garnishments and levies. Stratwell sends them on, so 2140 is done too.

- Stratwell pulls three ACHs the day before check date: net pay, taxes, garnishments. Credit all three to 1015 Payroll Clearing, as three separate lines with a description that says which is which. Tuan books the bank side against 1015 and wants to match them one to one.

- Live checks still come out of 1012. There are about seven people on paper checks.

- We still send out the 401(k), HSA, union dues, union pension, United Way and the insurance money ourselves, so those go to the same liability accounts as always.

##### Wages

- Use the Charged CC, not the Home CC. Regent only gave us home department, so the floaters' time was always in the wrong place. This is half the reason Maxine wanted the switch.

- Regular line (the xx10 accounts): regular, salary, retro, and every kind of paid leave, including PTO paid out when someone leaves. Maxine trues up 2115 at quarter end, so don't touch accrued PTO.

- Overtime & Premium: overtime, double time, shift differential.

- Commissions & Bonus: commission, referral and spot bonuses.

- Mileage, tools and phone are reimbursements, not wages. They go to the ordinary expense accounts with the person's department.

- GTL is imputed income for the W-2. No cash, no entry.

##### Employer taxes and contributions

- Stratwell hangs these on the home cost center even when the person floated. We talked about splitting them and decided it isn't worth it. Take them as they come.

- Match and employer HSA go to Retirement & HSA. Union pension has its own account, drivers only.

- The employer share of health insurance comes in on the carrier bill through AP. It isn't in payroll at all.

##### Departments

- Stratwell has 17 cost centers and the GL has 8 departments. Most roll up the way you'd expect from the names.

- Fleet Garage goes with Madison routes (210), not Plant Maintenance. Boiler & Utilities is 140. The Janesville dock is 220. HR & Safety is 410.

##### Dates and such

- Post on the check date. Ref is PR plus the check date, like PR091826. Name the import file the same way.

- The 9/30 wage accrual is Maxine's own entry and it reversed on 10/1. So the whole payroll gets expensed on the check date, no splitting between months.

- One line per account and department. No employee numbers in the GL.

- The entry has to agree to Stratwell's summary PDF: gross, deductions, taxes, net, and each of the three draws.

##### October check dates

- 10/2, 10/16, 10/30. Dues come out on the first check of the month only.

## Posted\_JE\_PR091826.xlsx

[Open the file](inputs/Posted_JE_PR091826.xlsx) · Excel workbook, 8 KB

**Sheet: PR091826**

| Tenney Linen &amp; Uniform Supply, Inc. |   |   |   |   |   |
|---|---|---|---|---|---|
| LedgerLine - Posted journal   Journal: PR   Ref: PR091826   Post date: 09/18/2026   Posted by: KPAYNE 09/18/2026 |   |   |   |   |   |
| Memo: Regent Street Payroll, period 08/30-09/12/2026, check date 09/18/2026 |   |   |   |   |   |
| Account | Title | Dept | Description | Debit | Credit |
| 5110 | Production Wages - Regular | 110 | Regent payroll 9/18/26 | 40475.5 |   |
| 5110 | Production Wages - Regular | 120 | Regent payroll 9/18/26 | 55331 |   |
| 5110 | Production Wages - Regular | 130 | Regent payroll 9/18/26 | 28985.6 |   |
| 5112 | Production Wages - Overtime &amp; Premium | 110 | Regent payroll 9/18/26 | 1735.6 |   |
| 5112 | Production Wages - Overtime &amp; Premium | 120 | Regent payroll 9/18/26 | 2123.07 |   |
| 5112 | Production Wages - Overtime &amp; Premium | 130 | Regent payroll 9/18/26 | 1899.83 |   |
| 5114 | Production Commissions &amp; Bonus | 120 | Regent payroll 9/18/26 | 100 |   |
| 5120 | Production Payroll Taxes | 110 | Regent payroll 9/18/26 | 3172.25 |   |
| 5120 | Production Payroll Taxes | 120 | Regent payroll 9/18/26 | 4324.54 |   |
| 5120 | Production Payroll Taxes | 130 | Regent payroll 9/18/26 | 2324.32 |   |
| 5125 | Production Retirement &amp; HSA | 110 | Regent payroll 9/18/26 | 586.05 |   |
| 5125 | Production Retirement &amp; HSA | 120 | Regent payroll 9/18/26 | 567.58 |   |
| 5125 | Production Retirement &amp; HSA | 130 | Regent payroll 9/18/26 | 275.07 |   |
| 5210 | Maintenance Wages - Regular | 140 | Regent payroll 9/18/26 | 24368.3 |   |
| 5212 | Maintenance Wages - Overtime &amp; Premium | 140 | Regent payroll 9/18/26 | 231.53 |   |
| 5220 | Maintenance Payroll Taxes | 140 | Regent payroll 9/18/26 | 1779.72 |   |
| 5225 | Maintenance Retirement &amp; HSA | 140 | Regent payroll 9/18/26 | 509.23 |   |
| 5240 | Shop Tools &amp; Small Equipment | 140 | Regent payroll 9/18/26 | 324.3 |   |
| 5310 | Route Wages - Regular | 210 | Regent payroll 9/18/26 | 45717.1 |   |
| 5310 | Route Wages - Regular | 220 | Regent payroll 9/18/26 | 21627.1 |   |
| 5312 | Route Wages - Overtime &amp; Premium | 210 | Regent payroll 9/18/26 | 2773.74 |   |
| 5312 | Route Wages - Overtime &amp; Premium | 220 | Regent payroll 9/18/26 | 930.83 |   |
| 5320 | Route Payroll Taxes | 210 | Regent payroll 9/18/26 | 3610.24 |   |
| 5320 | Route Payroll Taxes | 220 | Regent payroll 9/18/26 | 1677.44 |   |
| 5325 | Route Retirement &amp; HSA | 210 | Regent payroll 9/18/26 | 87.45 |   |
| 5325 | Route Retirement &amp; HSA | 220 | Regent payroll 9/18/26 | 92.66 |   |
| 5330 | Route Union Pension | 210 | Regent payroll 9/18/26 | 3225.56 |   |
| 5330 | Route Union Pension | 220 | Regent payroll 9/18/26 | 1405.57 |   |
| 6110 | Sales &amp; Service Wages - Regular | 310 | Regent payroll 9/18/26 | 26941.5 |   |
| 6112 | Sales &amp; Service Wages - Overtime &amp; Premium | 310 | Regent payroll 9/18/26 | 34.2 |   |
| 6114 | Sales &amp; Service Commissions &amp; Bonus | 310 | Regent payroll 9/18/26 | 5370.8 |   |
| 6120 | Sales &amp; Service Payroll Taxes | 310 | Regent payroll 9/18/26 | 2373.5 |   |
| 6125 | Sales &amp; Service Retirement &amp; HSA | 310 | Regent payroll 9/18/26 | 668.13 |   |
| 6210 | Admin Wages - Regular | 410 | Regent payroll 9/18/26 | 40081.3 |   |
| 6212 | Admin Wages - Overtime &amp; Premium | 410 | Regent payroll 9/18/26 | 89.63 |   |
| 6214 | Admin Commissions &amp; Bonus | 410 | Regent payroll 9/18/26 | 600 |   |
| 6220 | Admin Payroll Taxes | 410 | Regent payroll 9/18/26 | 3054.44 |   |
| 6225 | Admin Retirement &amp; HSA | 410 | Regent payroll 9/18/26 | 959.41 |   |
| 6340 | Mileage &amp; Local Travel | 310 | Regent payroll 9/18/26 | 1460.88 |   |
| 6340 | Mileage &amp; Local Travel | 410 | Regent payroll 9/18/26 | 127.61 |   |
| 6360 | Telephone &amp; Mobile | 140 | Regent payroll 9/18/26 | 30 |   |
| 6360 | Telephone &amp; Mobile | 310 | Regent payroll 9/18/26 | 150 |   |
| 6360 | Telephone &amp; Mobile | 410 | Regent payroll 9/18/26 | 90 |   |
| 1012 | Payroll Checking (live checks) | 000 | Net pay |   | 231180 |
| 1250 | Employee Pay Advances | 000 | Regent payroll 9/18/26 |   | 215 |
| 1255 | Employee Receivable - Safety Shoes | 000 | Regent payroll 9/18/26 |   | 195 |
| 2121 | Federal Income Tax Withheld | 000 | Regent payroll 9/18/26 |   | 16960 |
| 2122 | FICA &amp; Medicare Payable | 000 | Regent payroll 9/18/26 |   | 43953.6 |
| 2123 | WI Withholding Payable | 000 | Regent payroll 9/18/26 |   | 7461.23 |
| 2124 | IL Withholding Payable | 000 | Regent payroll 9/18/26 |   | 174.81 |
| 2125 | FUTA Payable | 000 | Regent payroll 9/18/26 |   | 39.53 |
| 2126 | WI Unemployment Payable | 000 | Regent payroll 9/18/26 |   | 300.12 |
| 2140 | Garnishments &amp; Child Support Payable | 000 | Regent payroll 9/18/26 |   | 1700.04 |
| 2146 | Union Pension Fund Payable | 000 | Union pension |   | 4631.13 |
| 2148 | United Way Payable | 000 | Regent payroll 9/18/26 |   | 110 |
| 2150 | 401(k) Payable - Deferrals, Match &amp; Loans | 000 | Regent payroll 9/18/26 |   | 12242 |

… (5 more rows in the original file)

## Stratwell\_Code\_Setup.xlsx

[Open the file](inputs/Stratwell_Code_Setup.xlsx) · Excel workbook, 8 KB

**Sheet: Pay Codes**

| Tenney Linen &amp; Uniform Supply, Inc. |   |   |   |   |   |
|---|---|---|---|---|---|
| Stratwell Payroll - client TLU01 code setup, as approved 09/22/2026 |   |   |   |   |   |
| Line type | Line type name | Code | Description | Taxable / tax treatment | Who pays it out |
| E | Earnings / paid items | REG | Regular hourly | Taxable | Paid |
| E | Earnings / paid items | SAL | Salary | Taxable | Paid |
| E | Earnings / paid items | OT | Overtime 1.5x | Taxable | Paid |
| E | Earnings / paid items | DT | Double time | Taxable | Paid |
| E | Earnings / paid items | SHF | Shift differential (2nd shift) | Taxable | Paid |
| E | Earnings / paid items | PTO | Paid time off | Taxable | Paid |
| E | Earnings / paid items | HOL | Holiday | Taxable | Paid |
| E | Earnings / paid items | BRV | Bereavement | Taxable | Paid |
| E | Earnings / paid items | JUR | Jury duty | Taxable | Paid |
| E | Earnings / paid items | PTP | PTO payout at separation | Taxable | Paid |
| E | Earnings / paid items | RET | Retro pay | Taxable | Paid |
| E | Earnings / paid items | COM | Commission (sales and route) | Taxable | Paid |
| E | Earnings / paid items | BON | Referral / spot bonus | Taxable | Paid |
| E | Earnings / paid items | MIL | Mileage reimbursement | Non-taxable | Paid |
| E | Earnings / paid items | TLA | Tool reimbursement | Non-taxable | Paid |
| E | Earnings / paid items | CEL | Cell phone reimbursement | Non-taxable | Paid |
| E | Earnings / paid items | ADP | Pay advance issued | Non-taxable | Paid |
| M | Memo | GTL | Group term life over \$50k (imputed) | Taxable | Memo only, not paid |
| D | Employee deduction | MED | Medical, employee share | Pre-tax 125 | Client remits |
| D | Employee deduction | DEN | Dental, employee share | Pre-tax 125 | Client remits |
| D | Employee deduction | VIS | Vision, employee share | Pre-tax 125 | Client remits |
| D | Employee deduction | FSA | Flexible spending | Pre-tax 125 | Client remits |
| D | Employee deduction | HSA | HSA, employee | Pre-tax 125 | Client remits |
| D | Employee deduction | 401 | 401(k) deferral | Pre-tax 401(k) | Client remits |
| D | Employee deduction | 4CU | 401(k) catch-up | Pre-tax 401(k) | Client remits |
| D | Employee deduction | ROT | Roth 401(k) deferral | After tax | Client remits |
| D | Employee deduction | 4LN | 401(k) loan repayment | After tax | Client remits |
| D | Employee deduction | UDU | Union dues | After tax | Client remits |
| D | Employee deduction | SUP | Supplemental insurance (accident / disability) | After tax | Client remits |
| D | Employee deduction | UWY | United Way | After tax | Client remits |
| D | Employee deduction | ADV | Pay advance repayment | After tax | Client keeps |
| D | Employee deduction | SHO | Safety shoe purchase repayment | After tax | Client keeps |
| D | Employee deduction | CHS | Child support | After tax | Stratwell remits |
| D | Employee deduction | GRN | Creditor garnishment | After tax | Stratwell remits |
| D | Employee deduction | LVY | Tax levy | After tax | Stratwell remits |
| T | Employee tax | FIT | Federal income tax |   | Stratwell remits |
| T | Employee tax | SSE | Social Security, employee |   | Stratwell remits |
| T | Employee tax | MDE | Medicare, employee |   | Stratwell remits |
| T | Employee tax | SWI | Wisconsin income tax |   | Stratwell remits |
| T | Employee tax | SIL | Illinois income tax |   | Stratwell remits |
| R | Employer tax | SSR | Social Security, employer |   | Stratwell remits |
| R | Employer tax | MDR | Medicare, employer |   | Stratwell remits |
| R | Employer tax | FUT | Federal unemployment |   | Stratwell remits |
| R | Employer tax | SUT | Wisconsin unemployment |   | Stratwell remits |
| C | Employer contribution | 4MT | 401(k) match |   | Client remits |
| C | Employer contribution | HSR | HSA, employer |   | Client remits |
| C | Employer contribution | PEN | Union pension contribution |   | Client remits |
| N | Net pay | DD | Net pay, direct deposit |   | Stratwell draws |
| N | Net pay | CHK | Net pay, live check |   | Drawn on client account |

**Sheet: Cost Centers**

| Tenney Linen &amp; Uniform Supply, Inc. |   |   |
|---|---|---|
| Stratwell Payroll - cost centers, client TLU01 |   |   |
| Cost center | Name | Location |
| 1101 | Soil Sort | Madison |
| 1102 | Wash Floor | Madison |
| 1201 | Flatwork Ironing | Madison |
| 1202 | Garment Finishing | Madison |
| 1301 | Pack-Out | Madison |
| 1302 | Linen Stockroom | Madison |
| 1401 | Plant Maintenance | Madison |
| 1402 | Boiler &amp; Utilities | Madison |
| 2101 | Routes - Madison | Madison |
| 2102 | Fleet Garage | Madison |
| 2201 | Routes - Janesville | Janesville |
| 2202 | Janesville Depot Dock | Janesville |
| 3101 | Outside Sales | Madison |
| 3102 | Customer Service | Madison |
| 4101 | Office &amp; Accounting | Madison |
| 4102 | HR &amp; Safety | Madison |
| 4103 | Executive | Madison |

## Stratwell\_PayDetail\_100226.csv

[Open the file](inputs/Stratwell_PayDetail_100226.csv) · CSV table, 190 KB

| Client | Run No | Check Date | Period Begin | Period End | Emp ID | Home CC | Charged CC | Line Type | Code | Code Description | Hours | Rate | Amount |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | E | REG | Regular hourly | 79.50 | 36.25 | 2881.88 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | E | TLA | Tool reimbursement |   |   | 132.88 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | D | MED | Medical, employee share |   |   | 171.25 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | D | DEN | Dental, employee share |   |   | 19.85 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | D | VIS | Vision, employee share |   |   | 6.75 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | D | HSA | HSA, employee |   |   | 75.00 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | D | 401 | 401(k) deferral |   |   | 172.91 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | T | FIT | Federal income tax |   |   | 208.49 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | T | SSE | Social Security, employee |   |   | 161.76 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | T | MDE | Medicare, employee |   |   | 37.83 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | T | SWI | Wisconsin income tax |   |   | 87.25 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | N | DD | Net pay, direct deposit |   |   | 2073.67 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | R | SSR | Social Security, employer |   |   | 161.76 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | R | MDR | Medicare, employer |   |   | 37.83 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | C | 4MT | 401(k) match |   |   | 86.46 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1016 | 1401 | 1401 | C | HSR | HSA, employer |   |   | 20.00 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | E | REG | Regular hourly | 78.00 | 19.05 | 1485.90 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | D | 401 | 401(k) deferral |   |   | 59.44 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | T | FIT | Federal income tax |   |   | 18.80 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | T | SSE | Social Security, employee |   |   | 92.13 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | T | MDE | Medicare, employee |   |   | 21.55 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | T | SWI | Wisconsin income tax |   |   | 16.41 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | N | DD | Net pay, direct deposit |   |   | 1277.57 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | R | SSR | Social Security, employer |   |   | 92.13 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | R | MDR | Medicare, employer |   |   | 21.55 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1032 | 1301 | 1301 | C | 4MT | 401(k) match |   |   | 29.72 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | E | REG | Regular hourly | 64.00 | 18.45 | 1180.80 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | E | SHF | Shift differential (2nd shift) | 64.00 |   | 64.00 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | E | PTO | Paid time off | 16.00 | 18.45 | 295.20 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | T | FIT | Federal income tax |   |   | 30.15 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | T | SSE | Social Security, employee |   |   | 95.48 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | T | MDE | Medicare, employee |   |   | 22.33 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | T | SWI | Wisconsin income tax |   |   | 21.17 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | N | DD | Net pay, direct deposit |   |   | 1370.87 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | R | SSR | Social Security, employer |   |   | 95.48 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1035 | 1301 | 1301 | R | MDR | Medicare, employer |   |   | 22.33 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | E | REG | Regular hourly | 72.00 | 20.50 | 1476.00 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | E | PTO | Paid time off | 8.00 | 20.50 | 164.00 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | D | MED | Medical, employee share |   |   | 171.25 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | D | HSA | HSA, employee |   |   | 100.00 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | D | SUP | Supplemental insurance (accident / disability) |   |   | 14.25 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | T | FIT | Federal income tax |   |   | 80.40 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | T | SSE | Social Security, employee |   |   | 84.86 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | T | MDE | Medicare, employee |   |   | 19.85 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | T | SWI | Wisconsin income tax |   |   | 33.48 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | N | DD | Net pay, direct deposit |   |   | 1135.91 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | R | SSR | Social Security, employer |   |   | 84.86 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | R | MDR | Medicare, employer |   |   | 19.85 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1039 | 1202 | 1202 | C | HSR | HSA, employer |   |   | 20.00 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | E | REG | Regular hourly | 78.00 | 19.55 | 1524.90 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | D | MED | Medical, employee share |   |   | 171.25 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | D | DEN | Dental, employee share |   |   | 7.40 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | T | FIT | Federal income tax |   |   | 10.78 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | T | SSE | Social Security, employee |   |   | 83.47 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | T | MDE | Medicare, employee |   |   | 19.52 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | T | SWI | Wisconsin income tax |   |   | 13.04 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | N | CHK | Net pay, live check |   |   | 1219.44 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | R | SSR | Social Security, employer |   |   | 83.47 |
| TLU01 | 2026-001 | 10/02/2026 | 09/13/2026 | 09/26/2026 | 1044 | 1201 | 1201 | R | MDR | Medicare, employer |   |   | 19.52 |

… (1,851 more rows in the original file)

## Stratwell\_Payroll\_Summary\_100226.pdf

[Open the file](inputs/Stratwell_Payroll_Summary_100226.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Stratwell Payroll   TLU01   Run 2026-001   Check date 10/02/2026
Page 1
Stratwell Payroll
Payroll Summary and Cash Requirements
Client TLU01   Tenney Linen & Uniform Supply, Inc., Madison, WI
Run 2026-001    Period 09/13/2026 - 09/26/2026    Check date 10/02/2026    Processed 09/30/2026 13:47
1. Earnings and paid items
Code
Description
Employees
Hours
Amount
REG
Regular hourly
128
9,685.75
213,303.61
SAL
Salary
18
1,328.00
54,570.38
OT
Overtime 1.5x
53
201.25
6,670.20
SHF
Shift differential (2nd shift)
23
1,763.50
1,783.26
PTO
Paid time off
63
560.00
14,675.19
PTP
PTO payout at separation
1
37.50
665.63
RET
Retro pay
2
320.00
144.00
COM
Commission (sales and route)
31
12,519.99
BON
Referral / spot bonus
2
350.00
MIL
Mileage reimbursement
9
984.57
TLA
Tool reimbursement
4
472.73
CEL
Cell phone reimbursement
9
270.00
Total
306,409.56
Memo, not included above: GTL imputed group term life 133.70 (14 employees).
2. Employee deductions
Code
Description
Employees
Amount
MED
Medical, employee share
90
9,268.75
DEN
Dental, employee share
67
819.50
VIS
Vision, employee share
44
202.10
FSA
Flexible spending
9
288.46
HSA
HSA, employee
23
1,630.00
401
401(k) deferral
46
6,529.51
ROT
Roth 401(k) deferral
16
2,086.82
4LN
401(k) loan repayment
8
412.74
UDU
Union dues
26
1,713.69
SUP
Supplemental insurance (accident / disability)
29
398.65
UWY
United Way
18
110.00
ADV
Pay advance repayment
4
215.00
SHO
Safety shoe purchase repayment
9
195.00
CHS
Child support
5
950.78
GRN
Creditor garnishment
2
621.56
LVY
Tax levy
1
145.00
Total
25,587.56
3. Employee taxes withheld
Code
Description
Employees
Amount
FIT
Federal income tax
145
17,759.88
SSE
Social Security, employee
146
18,141.69
MDE
Medicare, employee
146
4,242.81
SWI
Wisconsin income tax
144
7,755.69
SIL
Illinois income tax
2
189.82
Total
48,089.89

--- page 2 of 2 ---
Stratwell Payroll   TLU01   Run 2026-001   Check date 10/02/2026
Page 2
4. Net pay
Code
Description
Employees
Amount
DD
Net pay, direct deposit
139
223,716.78
CHK
Net pay, live check
7
9,015.33
Total
232,732.11
Proof: earnings 306,409.56 less deductions 25,587.56 less taxes 48,089.89 = net pay 232,732.11. Employees paid: 146. Live
checks 20418 - 20424.
5. Employer taxes
Code
Description
Employees
Amount
SSR
Social Security, employer
146
18,141.69
MDR
Medicare, employer
146
4,242.81
FUT
Federal unemployment
5
40.27
SUT
Wisconsin unemployment
11
319.10
Total
22,743.87
6. Employer contributions (client remits)
Code
Description
Employees
Amount
4MT
401(k) match
52
3,303.17
HSR
HSA, employer
23
460.00
PEN
Union pension contribution
26
4,559.13
Total
8,322.30
7. Earnings by charged cost center
Cost center
Name
Hours
Earnings
1101
Soil Sort
1,129.75
21,748.60
1102
Wash Floor
921.75
19,585.37
1201
Flatwork Ironing
1,796.75
36,483.57
1202
Garment Finishing
1,132.50
22,299.71
1301
Pack-Out
1,059.50
20,687.27
1302
Linen Stockroom
477.00
9,443.75
1401
Plant Maintenance
563.50
20,042.78
1402
Boiler & Utilities
164.00
5,372.67
2101
Routes - Madison
1,559.25
45,450.80
2102
Fleet Garage
158.75
4,636.31
2201
Routes - Janesville
654.75
18,523.99
2202
Janesville Depot Dock
238.75
5,069.25
3101
Outside Sales
400.00
22,924.72
3102
Customer Service
559.25
13,829.03
4101
Office & Accounting
480.00
14,691.84
4102
HR & Safety
239.50
7,972.21
4103
Executive
240.00
17,647.69
Total
11,775.00
306,409.56
Hours exclude shift differential, retro and PTO payout hours.
8. Cash requirements
Draw
What it covers
Debit date
Amount
ACH 1
Direct deposit net pay
10/01/2026
223,716.78
ACH 2
Employee taxes withheld plus employer taxes
10/01/2026
70,833.76
ACH 3
Garnishments: child support, creditor, levy
10/01/2026
1,717.34
Total Stratwell will draw
296,267.88
Live checks of 9,015.33 are drawn on your own account and are not part of the Stratwell draws. Processing fees are invoiced
separately at month end.
```
