# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Accounting\_Manual\_Sec4-6.docx

[Open the file](inputs/Accounting_Manual_Sec4-6.docx) · Word document, 40 KB

**Park River Energy Co.**

**Accounting Manual, Sections 4 to 6**

Issued by the Controller. Revised January 2026. Books are kept on the accrual basis under U.S. GAAP. Fiscal year July 1 to June 30.

#### Section 4 General journals

##### 4.1 Use

The general journal is for transactions that do not reach the ledger from another module (Section 6): month-end entries, bank debits and credits not run through A/P or cash receipts, reclassifications and corrections.

##### 4.2 Numbering

Numbers are assigned by the system in the order entered, GJ-YYMM-nnn, and restart each month. A journal entered in error before posting is voided and keeps its number. A posted journal is never voided; it is corrected under 4.7.

##### 4.3 Support

Every journal has support attached in the journal module that shows the amount, how it was worked out and why the entry is being made. A name or a verbal instruction is not support. Auto-reversals and template entries carry the support of the original journal or schedule.

##### 4.4 Approval

The preparer may not approve. Approval comes before posting. Limits apply to the total debits of the journal. An auto-reversal carries the approval of the journal it reverses.

| **Approver** | **Position**            | **Limit per journal** |
|--------------|-------------------------|-----------------------|
| G. Rogers    | Assistant Controller    | \$50,000              |
| I. Snyder    | Controller              | \$250,000             |
| D. Weber     | Chief Financial Officer | Over \$250,000        |

##### 4.5 Entry types

| **Type** | **Meaning**                                                                                                                                                  |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MAN      | Keyed by hand.                                                                                                                                               |
| REC      | Recurring template. The system creates the entry each period from fixed amounts or from a stored schedule. Approved once when set up and again when changed. |
| AREV     | System reversal on the first day of the next period, created when the auto-reverse flag on the original journal is Y.                                        |
| VOID     | Voided before posting.                                                                                                                                       |

A journal that posts to the same accounts every month in an amount set by a contract or schedule belongs on a template. Month-end accruals are entered with the auto-reverse flag on, except accrued interest, which is cleared by the lender's debit.

##### 4.6 Close calendar

Journals for the month are posted by the fifth working day of the next month, when the period locks. A later entry needs a period reopen request signed by the Controller.

##### 4.7 Corrections

An error in a posted journal is corrected by a new journal that cites the original number. The original is not edited.

##### 4.8 Monthly journal review

Each month, by the twelfth working day, an accountant who neither prepared nor approved journals for the period reviews every journal number issued. There is no dollar cutoff. The reviewer completes the review form: the log, exceptions, process points and the open items from the month before.

An exception is a journal that fails any of tests A to E on the form. One journal is one exception, even if it fails more than one test. The income effect is the difference between what was booked and what should have been booked in the month, before tax, as if every other journal stood. Where support is missing, the effect is shown as not determinable.

Process points are journals that should not need keying by hand, or keying at all: ones that would be better created by the system, stopped at the source, or handled some other way. They are not counted as exceptions. An item from the prior month is closed only when the action has been carried out and can be seen in the journals or their support.

The reviewer does not post or draft corrections. The General Ledger Accountant does that from the Exceptions tab.

#### Section 5 Accounting policies

##### 5.1 Fuel sales

Revenue is recorded when fuel is delivered, by the date on the delivery ticket. Cost of product is relieved by the delivery system on the same date, including for sales billed by hand.

##### 5.2 Pre-buy contracts

Customers pay in full for a fixed number of gallons before the contract term starts. Receipts are a liability (2320) and are released to sales as gallons are delivered. Gallons left when the term ends remain the customer's money and move to 2350.

##### 5.3 Budget plans

Budget payments are applied to the customer's receivable. At month end, accounts with credit balances are reclassified to 2310 and the reclass is reversed the next month.

##### 5.4 Service plans

A plan covers 12 months for a flat annual price. Revenue is earned evenly over the coverage period. Receipts and billings go to 2330.

##### 5.5 Tank rent

Rent is billed once a year in advance and is not refundable once billed. Billings go to 2340 and are earned evenly from September to August.

##### 5.6 Installations

Jobs run one to three days. Revenue is recorded when the job is complete and accepted. Deposits stay in 2360 until then.

##### 5.7 Inventory

Fuel and parts are perpetual at moving average cost. Fuel is gauged and parts bins are cycle counted each month, and the books are adjusted to the physical quantity through 5200.

##### 5.8 Credit losses

The allowance method is used. The monthly provision is 0.35% of credit sales. Accounts are charged off when over 365 days with collection efforts exhausted.

##### 5.9 Prepaid expenses

Payments of \$2,500 or more that cover future periods are carried as prepaid and charged to expense over the months covered. Smaller amounts are expensed when paid.

##### 5.10 Property and equipment

Purchases of \$5,000 or more per item with a life over one year are capitalized, including freight and installation. Customer tanks are capitalized whatever the unit cost. Work on an existing asset is capitalized only if it extends the asset's life beyond the original estimate or adds capacity. Other work is expense, whatever it costs.

Depreciation is straight line with no salvage. A full month is taken in the month an asset goes into service and none in the month it is sold.

##### 5.11 Disposals

When an asset is sold or scrapped, its cost and accumulated depreciation come off the books and the difference between proceeds and net book value goes to 7020.

##### 5.12 Accrued expenses

Goods and services received by month end and not yet invoiced or posted are accrued when \$1,000 or more per item. Estimates are acceptable if the basis is shown.

##### 5.13 Debt and interest

Interest on the term loan and line is accrued monthly, actual days over 360. Lender debits are split between accrued interest and principal from the lender's advice. The current portion of long-term debt is reset each June.

##### 5.14 Leases

Operating leases are carried under ASC 842 with a straight-line lease cost, from the lease schedule.

##### 5.15 Own-use fuel

Fuel pumped into company vehicles and equipment is charged to 6120 at average cost, by department.

##### 5.16 Payroll accrual

Wages are accrued for working days worked and unpaid at month end, plus employer payroll taxes at 7.65%.

#### Section 6 Modules and ledger interfaces

Status at January 2026.

| **Module**                         | **Reaches the ledger**             | **Notes**                                                                   |
|------------------------------------|------------------------------------|-----------------------------------------------------------------------------|
| Delivery and billing               | Daily interface                    | Sales, cost, receivables, cash receipts on account                          |
| Accounts payable                   | Daily interface                    | Account and department from the voucher                                     |
| Payroll                            | Interface each pay run             | Wages, taxes, withholdings                                                  |
| Parts and purchasing               | Daily interface                    | Parts used, job costs, receipts                                             |
| Fixed assets                       | Interface available, not turned on | Class and department accounts are already in the module                     |
| Card processor                     | Weekly file import                 | Accounts for settlements, fees and chargebacks are set on the import screen |
| Service plans                      | Report only                        | Plan list and annual prices                                                 |
| Journal templates and auto-reverse | Within the journal module          | See 4.5                                                                     |

## Chart\_of\_accounts.xlsx

[Open the file](inputs/Chart_of_accounts.xlsx) · Excel workbook, 8 KB

**Sheet: Chart**

| Account | Name | Type | Normal balance |
|---|---|---|---|
| 1010 | Cash - Operating | Asset | Dr |
| 1020 | Cash - Payroll | Asset | Dr |
| 1030 | Card Receipts Clearing | Asset | Dr |
| 1040 | Petty Cash | Asset | Dr |
| 1110 | A/R - Residential Fuel | Asset | Dr |
| 1120 | A/R - Service &amp; Installation | Asset | Dr |
| 1130 | A/R - Commercial &amp; Fleet | Asset | Dr |
| 1190 | Allowance for Credit Losses | Asset | Cr |
| 1210 | Inventory - Heating Oil | Asset | Dr |
| 1220 | Inventory - Propane | Asset | Dr |
| 1230 | Inventory - Diesel &amp; Kerosene | Asset | Dr |
| 1240 | Inventory - Parts &amp; Equipment | Asset | Dr |
| 1310 | Prepaid Insurance | Asset | Dr |
| 1320 | Prepaid Software | Asset | Dr |
| 1330 | Prepaid Expenses - Other | Asset | Dr |
| 1510 | Land | Asset | Dr |
| 1520 | Buildings | Asset | Dr |
| 1530 | Delivery Trucks | Asset | Dr |
| 1540 | Service Vans | Asset | Dr |
| 1550 | Customer Tanks &amp; Cylinders | Asset | Dr |
| 1560 | Terminal Equipment | Asset | Dr |
| 1570 | Office Equipment &amp; Computers | Asset | Dr |
| 1620 | Accum Depr - Buildings | Asset | Cr |
| 1630 | Accum Depr - Delivery Trucks | Asset | Cr |
| 1640 | Accum Depr - Service Vans | Asset | Cr |
| 1650 | Accum Depr - Customer Tanks | Asset | Cr |
| 1660 | Accum Depr - Terminal Equipment | Asset | Cr |
| 1670 | Accum Depr - Office Equipment | Asset | Cr |
| 1710 | Right-of-Use Asset - Operating Leases | Asset | Dr |
| 2010 | Accounts Payable - Trade | Liability | Cr |
| 2110 | Accrued Payroll &amp; Payroll Taxes | Liability | Cr |
| 2130 | Payroll Withholdings Payable | Liability | Cr |
| 2140 | Accrued Expenses | Liability | Cr |
| 2150 | Accrued Interest | Liability | Cr |
| 2210 | Sales Tax Payable | Liability | Cr |
| 2220 | State Fuel Taxes Payable | Liability | Cr |
| 2310 | Budget Plan Credits | Liability | Cr |
| 2320 | Pre-Buy Contract Deposits | Liability | Cr |
| 2330 | Deferred Revenue - Service Plans | Liability | Cr |
| 2340 | Deferred Revenue - Tank Rent | Liability | Cr |
| 2350 | Customer Credit Balances | Liability | Cr |
| 2360 | Customer Deposits - Installations | Liability | Cr |
| 2410 | Long-Term Debt - Current Portion | Liability | Cr |
| 2420 | Line of Credit | Liability | Cr |
| 2510 | Long-Term Debt | Liability | Cr |
| 2610 | Operating Lease Liability | Liability | Cr |
| 3010 | Common Stock | Equity | Cr |
| 3020 | Retained Earnings | Equity | Cr |
| 4010 | Sales - Heating Oil | Revenue | Cr |
| 4020 | Sales - Propane | Revenue | Cr |
| 4030 | Sales - Diesel &amp; Kerosene | Revenue | Cr |
| 4110 | Service Plan Revenue | Revenue | Cr |
| 4120 | Service &amp; Repair Revenue | Revenue | Cr |
| 4130 | Installation Revenue | Revenue | Cr |
| 4140 | Tank Rental Revenue | Revenue | Cr |
| 4210 | Late Charges | Revenue | Cr |
| 5010 | Cost of Sales - Heating Oil | Cost of sales | Dr |
| 5020 | Cost of Sales - Propane | Cost of sales | Dr |
| 5030 | Cost of Sales - Diesel &amp; Kerosene | Cost of sales | Dr |

… (31 more rows in the original file)

**Sheet: Departments**

| Dept | Name |
|---|---|
| 10 | Delivery |
| 20 | Service |
| 30 | Terminal |
| 40 | Administration |
| 50 | Propane |
|   | Dept is required on 4000-7999 accounts only. |

## JE\_index\_Mar-Aug2026.csv

[Open the file](inputs/JE_index_Mar-Aug2026.csv) · CSV table, 23 KB

| JE\_NO | EFF\_DATE | POST\_DATE | TYPE | DESCRIPTION | PREPARED\_BY | APPROVED\_BY | LINES | TOTAL\_DEBITS | AUTO\_REV |
|---|---|---|---|---|---|---|---|---|---|
| GJ-2603-001 | 03/01/2026 | 03/05/2026 | AREV | Auto-reverse February payroll accrual | System | I. Snyder | 5 | 71240.18 |   |
| GJ-2603-002 | 03/01/2026 | 03/05/2026 | AREV | Auto-reverse February budget plan credit reclass | System | G. Rogers | 2 | 48210.66 |   |
| GJ-2603-003 | 03/02/2026 | 03/03/2026 | MAN | Term loan payment 3/1 auto-debit | H. Gardner | G. Rogers | 3 | 34518.83 | N |
| GJ-2603-004 | 03/02/2026 | 03/06/2026 | MAN | Reverse February accrued expenses | S. Sims | G. Rogers | 7 | 27410.25 | N |
| GJ-2603-005 | 03/06/2026 | 03/09/2026 | MAN | CT sales tax - February return payment | S. Sims | G. Rogers | 2 | 24870.12 | N |
| GJ-2603-006 | 03/11/2026 | 03/12/2026 | MAN | Install deposit - job 26-0102 Park St triplex | S. Sims | G. Rogers | 2 | 8450.00 | N |
| GJ-2603-007 | 03/12/2026 | 03/13/2026 | MAN | Job 26-0077 complete - bill balance &amp; recognize | S. Sims | G. Rogers | 2 | 17200.00 | N |
| GJ-2603-008 | 03/17/2026 | 03/18/2026 | MAN | Unit 8 plow frame - reclass to vehicle repairs | E. Howell | G. Rogers | 2 | 2140.75 | N |
| GJ-2603-009 | 03/18/2026 | 03/19/2026 | MAN | Property insurance deductible - ice damage, garage | H. Gardner | G. Rogers | 2 | 5000.00 | N |
| GJ-2603-010 | 03/19/2026 | 03/20/2026 | MAN | Technician hours worked at terminal - dept transfer | H. Gardner | G. Rogers | 2 | 1904.00 | N |
| GJ-2603-011 | 03/24/2026 | 03/25/2026 | MAN | Customer refund reissue - stale check 40981 | S. Sims | G. Rogers | 2 | 212.60 | N |
| GJ-2603-012 | 03/25/2026 | 03/26/2026 | MAN | Line of credit repayment | H. Gardner | I. Snyder | 2 | 150000.00 | N |
| GJ-2603-013 | 03/26/2026 | 03/27/2026 | MAN | Safety training, all drivers - dept split | E. Howell | G. Rogers | 2 | 3600.00 | N |
| GJ-2603-014 | 03/24/2026 | 03/25/2026 | MAN | Write off uncollectible accounts - March | S. Sims | G. Rogers | 2 | 5120.44 | N |
| GJ-2603-015 | 03/26/2026 | 03/27/2026 | MAN | Petty cash replenishment | E. Howell | G. Rogers | 4 | 342.18 | N |
| GJ-2603-016 | 03/31/2026 | 04/01/2026 | REC | Newington yard lease - March | System | G. Rogers | 4 | 15122.52 |   |
| GJ-2603-017 | 03/31/2026 | 04/02/2026 | MAN | Insurance amortization - March | E. Howell | G. Rogers | 5 | 23870.00 | N |
| GJ-2603-018 | 03/31/2026 | 04/02/2026 | MAN | Software amortization - March | E. Howell | G. Rogers | 3 | 5915.00 | N |
| GJ-2603-019 | 03/31/2026 | 04/02/2026 | MAN | Vehicle registration amortization - March | E. Howell | G. Rogers | 3 | 1187.50 | N |
| GJ-2603-020 | 03/31/2026 | 04/02/2026 | MAN | Property tax amortization - March | E. Howell | G. Rogers | 3 | 6725.00 | N |
| GJ-2603-021 | 03/31/2026 | 04/03/2026 | MAN | Depreciation - March | E. Howell | I. Snyder | 11 | 117204.16 | N |
| GJ-2603-022 | 03/31/2026 | 04/03/2026 | MAN | Service plan revenue - March | S. Sims | I. Snyder | 3 | 128410.25 | N |
| GJ-2603-023 | 03/31/2026 | 04/03/2026 | MAN | Tank rent revenue - March | H. Gardner | G. Rogers | 2 | 4410.00 | N |
| GJ-2603-024 | 03/31/2026 | 04/03/2026 | MAN | Card processing fees out of heating oil sales - March | H. Gardner | G. Rogers | 2 | 11946.20 | N |
| GJ-2603-025 | 03/31/2026 | 04/03/2026 | MAN | Own-use diesel - March | H. Gardner | G. Rogers | 4 | 19240.55 | N |
| GJ-2603-026 | 03/31/2026 | 04/03/2026 | MAN | Heating oil book to physical - March | H. Gardner | G. Rogers | 2 | 3120.44 | N |
| GJ-2603-027 | 03/31/2026 | 04/03/2026 | MAN | Propane book to physical - March | H. Gardner | G. Rogers | 2 | 911.20 | N |
| GJ-2603-028 | 03/31/2026 | 04/03/2026 | MAN | Parts cycle count - March | E. Howell | G. Rogers | 2 | 1204.50 | N |
| GJ-2603-029 | 03/31/2026 | 04/03/2026 | MAN | Credit loss provision - March | S. Sims | G. Rogers | 2 | 14880.25 | N |
| GJ-2603-030 | 03/31/2026 | 04/06/2026 | MAN | Payroll accrual to 3/31 | E. Howell | I. Snyder | 5 | 76118.42 | Y |
| GJ-2603-031 | 03/31/2026 | 04/06/2026 | MAN | Accrued expenses - March | E. Howell | G. Rogers | 7 | 29845.00 | N |
| GJ-2603-032 | 03/31/2026 | 04/06/2026 | MAN | Budget plan credit balances reclass - March | S. Sims | I. Snyder | 2 | 96447.12 | Y |
| GJ-2603-033 | 03/31/2026 | 04/07/2026 | MAN | Accrued interest - term loan, March | H. Gardner | G. Rogers | 2 | 10406.31 | N |
| GJ-2603-034 | 03/31/2026 | 04/07/2026 | MAN | Bank service charges - March | H. Gardner | G. Rogers | 2 | 1210.45 | N |
| GJ-2604-001 | 04/01/2026 | 04/06/2026 | AREV | Auto-reverse March payroll accrual | System | I. Snyder | 5 | 76118.42 |   |
| GJ-2604-002 | 04/01/2026 | 04/06/2026 | AREV | Auto-reverse March budget plan credit reclass | System | I. Snyder | 2 | 96447.12 |   |
| GJ-2604-003 | 04/01/2026 | 04/02/2026 | MAN | Term loan payment 4/1 auto-debit | H. Gardner | G. Rogers | 3 | 35406.31 | N |
| GJ-2604-004 | 04/01/2026 | 04/07/2026 | MAN | Reverse March accrued expenses | S. Sims | G. Rogers | 7 | 29845.00 | N |
| GJ-2604-005 | 04/07/2026 | 04/08/2026 | MAN | CT sales tax - March return payment | S. Sims | G. Rogers | 2 | 19215.30 | N |
| GJ-2604-006 | 04/09/2026 | 04/10/2026 | MAN | Install deposit - job 26-0155 Wethersfield Ave | S. Sims | G. Rogers | 2 | 6900.00 | N |
| GJ-2604-007 | 04/10/2026 | 04/13/2026 | MAN | Job 26-0102 complete - bill balance &amp; recognize | S. Sims | G. Rogers | 2 | 16900.00 | N |
| GJ-2604-008 | 04/17/2026 | 04/20/2026 | MAN | Line of credit repayment | H. Gardner | I. Snyder | 2 | 100000.00 | N |
| GJ-2604-009 | 04/20/2026 | 04/21/2026 | MAN | Correct dept on March vehicle parts | H. Gardner | G. Rogers | 2 | 894.12 | N |
| GJ-2604-010 | 04/21/2026 | 04/22/2026 | MAN | Unit 12 tank body repair - insurance recovery | E. Howell | G. Rogers | 2 | 7315.00 | N |
| GJ-2604-011 | 04/22/2026 | 04/23/2026 | MAN | State fuel tax credit, first quarter | S. Sims | G. Rogers | 2 | 4280.55 | N |
| GJ-2604-012 | 04/24/2026 | 04/27/2026 | MAN | Pre-buy 2025-26 price adjustment, 11 contracts | S. Sims | G. Rogers | 2 | 1308.45 | N |
| GJ-2604-013 | 04/23/2026 | 04/24/2026 | MAN | Write off uncollectible accounts - April | S. Sims | G. Rogers | 2 | 3877.90 | N |
| GJ-2604-014 | 04/27/2026 | 04/28/2026 | MAN | Petty cash replenishment | E. Howell | G. Rogers | 4 | 401.77 | N |
| GJ-2604-015 | 04/30/2026 | 05/01/2026 | REC | Newington yard lease - April | System | G. Rogers | 4 | 15155.63 |   |
| GJ-2604-016 | 04/30/2026 | 05/04/2026 | MAN | Insurance amortization - April | E. Howell | G. Rogers | 5 | 23870.00 | N |
| GJ-2604-017 | 04/30/2026 | 05/04/2026 | MAN | Software amortization - April | E. Howell | G. Rogers | 3 | 5915.00 | N |
| GJ-2604-018 | 04/30/2026 | 05/04/2026 | MAN | Vehicle registration amortization - April | E. Howell | G. Rogers | 3 | 1187.50 | N |
| GJ-2604-019 | 04/30/2026 | 05/04/2026 | MAN | Property tax amortization - April | E. Howell | G. Rogers | 3 | 6725.00 | N |
| GJ-2604-020 | 04/30/2026 | 05/05/2026 | MAN | Depreciation - April | E. Howell | I. Snyder | 11 | 117530.49 | N |
| GJ-2604-021 | 04/30/2026 | 05/05/2026 | MAN | Service plan revenue - April | S. Sims | I. Snyder | 3 | 128877.50 | N |
| GJ-2604-022 | 04/30/2026 | 05/05/2026 | MAN | Tank rent revenue - April | H. Gardner | G. Rogers | 2 | 4410.00 | N |
| GJ-2604-023 | 04/30/2026 | 05/05/2026 | MAN | Card processing fees out of heating oil sales - April | H. Gardner | G. Rogers | 2 | 9870.44 | N |
| GJ-2604-024 | 04/30/2026 | 05/05/2026 | MAN | Own-use diesel - April | H. Gardner | G. Rogers | 4 | 17102.31 | N |
| GJ-2604-025 | 04/30/2026 | 05/05/2026 | MAN | Heating oil book to physical - April | H. Gardner | G. Rogers | 2 | 2088.17 | N |

… (165 more rows in the original file)

## JE\_register\_Aug2026.xlsx

[Open the file](inputs/JE_register_Aug2026.xlsx) · Excel workbook, 16 KB

**Sheet: JE Register 2026-08**

| JE No | Eff Date | Type | Description | Ref JE | Prepared By | Approved By | Approved | Posted | Auto-Rev | Line | Account | Account Name | Dept | Debit | Credit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GJ-2608-001 | 2026-08-01 | AREV | Auto-reverse GJ-2607-033 payroll accrual 7/31 | GJ-2607-033 | System | I. Snyder | 2026-08-05 | 2026-08-06 |   | 1 | 2110 | Accrued Payroll &amp; Payroll Taxes |   | 88412.9 |   |
| GJ-2608-001 | 2026-08-01 | AREV | Auto-reverse GJ-2607-033 payroll accrual 7/31 | GJ-2607-033 | System | I. Snyder | 2026-08-05 | 2026-08-06 |   | 2 | 6010 | Wages - Drivers | 10 |   | 30740 |
| GJ-2608-001 | 2026-08-01 | AREV | Auto-reverse GJ-2607-033 payroll accrual 7/31 | GJ-2607-033 | System | I. Snyder | 2026-08-05 | 2026-08-06 |   | 3 | 6020 | Wages - Technicians | 20 |   | 35070 |
| GJ-2608-001 | 2026-08-01 | AREV | Auto-reverse GJ-2607-033 payroll accrual 7/31 | GJ-2607-033 | System | I. Snyder | 2026-08-05 | 2026-08-06 |   | 4 | 6030 | Wages - Office | 40 |   | 16320 |
| GJ-2608-001 | 2026-08-01 | AREV | Auto-reverse GJ-2607-033 payroll accrual 7/31 | GJ-2607-033 | System | I. Snyder | 2026-08-05 | 2026-08-06 |   | 5 | 6050 | Payroll Taxes | 40 |   | 6282.95 |
| GJ-2608-002 | 2026-08-01 | AREV | Auto-reverse GJ-2607-036 budget plan credit reclass 7/31 | GJ-2607-036 | System | D. Weber | 2026-08-05 | 2026-08-06 |   | 1 | 2310 | Budget Plan Credits |   | 371205 |   |
| GJ-2608-002 | 2026-08-01 | AREV | Auto-reverse GJ-2607-036 budget plan credit reclass 7/31 | GJ-2607-036 | System | D. Weber | 2026-08-05 | 2026-08-06 |   | 2 | 1110 | A/R - Residential Fuel |   |   | 371205 |
| GJ-2608-003 | 2026-08-03 | MAN | Reverse July accrued expenses (GJ-2607-038) | GJ-2607-038 | S. Sims | G. Rogers | 2026-08-07 | 2026-08-07 | N | 1 | 2140 | Accrued Expenses |   | 19695 |   |
| GJ-2608-003 | 2026-08-03 | MAN | Reverse July accrued expenses (GJ-2607-038) | GJ-2607-038 | S. Sims | G. Rogers | 2026-08-07 | 2026-08-07 | N | 2 | 6330 | Professional Fees | 40 |   | 2750 |
| GJ-2608-003 | 2026-08-03 | MAN | Reverse July accrued expenses (GJ-2607-038) | GJ-2607-038 | S. Sims | G. Rogers | 2026-08-07 | 2026-08-07 | N | 3 | 5300 | Terminal Throughput Fees | 30 |   | 8215 |
| GJ-2608-003 | 2026-08-03 | MAN | Reverse July accrued expenses (GJ-2607-038) | GJ-2607-038 | S. Sims | G. Rogers | 2026-08-07 | 2026-08-07 | N | 4 | 6380 | Telephone &amp; Data | 40 |   | 2190 |
| GJ-2608-003 | 2026-08-03 | MAN | Reverse July accrued expenses (GJ-2607-038) | GJ-2607-038 | S. Sims | G. Rogers | 2026-08-07 | 2026-08-07 | N | 5 | 6360 | Printing, Postage &amp; Office Supplies | 40 |   | 3640 |
| GJ-2608-003 | 2026-08-03 | MAN | Reverse July accrued expenses (GJ-2607-038) | GJ-2607-038 | S. Sims | G. Rogers | 2026-08-07 | 2026-08-07 | N | 6 | 6350 | Advertising &amp; Promotion | 40 |   | 2900 |
| GJ-2608-004 | 2026-08-03 | MAN | Term loan payment 8/1 auto-debit |   | H. Gardner | G. Rogers | 2026-08-04 | 2026-08-04 | N | 1 | 2410 | Long-Term Debt - Current Portion |   | 25000 |   |
| GJ-2608-004 | 2026-08-03 | MAN | Term loan payment 8/1 auto-debit |   | H. Gardner | G. Rogers | 2026-08-04 | 2026-08-04 | N | 2 | 2150 | Accrued Interest |   | 9876.73 |   |
| GJ-2608-004 | 2026-08-03 | MAN | Term loan payment 8/1 auto-debit |   | H. Gardner | G. Rogers | 2026-08-04 | 2026-08-04 | N | 3 | 1010 | Cash - Operating |   |   | 34876.7 |
| GJ-2608-005 | 2026-08-07 | MAN | CT sales tax - July return payment |   | S. Sims | G. Rogers | 2026-08-10 | 2026-08-10 | N | 1 | 2210 | Sales Tax Payable |   | 22186.4 |   |
| GJ-2608-005 | 2026-08-07 | MAN | CT sales tax - July return payment |   | S. Sims | G. Rogers | 2026-08-10 | 2026-08-10 | N | 2 | 1010 | Cash - Operating |   |   | 22186.4 |
| GJ-2608-006 | 2026-08-10 | MAN | 2026-27 pre-buy contracts - deposit batch PB-01 |   | S. Sims | D. Weber | 2026-08-11 | 2026-08-11 | N | 1 | 1010 | Cash - Operating |   | 524541 |   |
| GJ-2608-006 | 2026-08-10 | MAN | 2026-27 pre-buy contracts - deposit batch PB-01 |   | S. Sims | D. Weber | 2026-08-11 | 2026-08-11 | N | 2 | 2320 | Pre-Buy Contract Deposits |   |   | 524541 |
| GJ-2608-007 | 2026-08-11 | MAN | Unit 22 brakes &amp; tires - capitalize, inv over \$5,000 |   | E. Howell | G. Rogers | 2026-08-13 | 2026-08-13 | N | 1 | 1530 | Delivery Trucks |   | 7260 |   |
| GJ-2608-007 | 2026-08-11 | MAN | Unit 22 brakes &amp; tires - capitalize, inv over \$5,000 |   | E. Howell | G. Rogers | 2026-08-13 | 2026-08-13 | N | 2 | 6110 | Vehicle Repairs &amp; Tires | 10 |   | 7260 |
| GJ-2608-008 | 2026-08-12 | MAN | Rack meter lane 2 - reclass from terminal R&amp;M to fixed assets |   | E. Howell | G. Rogers | 2026-08-13 | 2026-08-13 | N | 1 | 1560 | Terminal Equipment |   | 14850 |   |
| GJ-2608-008 | 2026-08-12 | MAN | Rack meter lane 2 - reclass from terminal R&amp;M to fixed assets |   | E. Howell | G. Rogers | 2026-08-13 | 2026-08-13 | N | 2 | 6240 | Terminal Repairs &amp; Maintenance | 30 |   | 14850 |
| GJ-2608-009 | 2026-08-13 | MAN | Line of credit draw |   | H. Gardner | I. Snyder | 2026-08-13 | 2026-08-13 | N | 1 | 1010 | Cash - Operating |   | 200000 |   |
| GJ-2608-009 | 2026-08-13 | MAN | Line of credit draw |   | H. Gardner | I. Snyder | 2026-08-13 | 2026-08-13 | N | 2 | 2420 | Line of Credit |   |   | 200000 |
| GJ-2608-010 | 2026-08-14 | MAN | 2025-26 pre-buy - unused gallons to customer credit balances |   | S. Sims | G. Rogers | 2026-08-17 | 2026-08-17 | N | 1 | 2320 | Pre-Buy Contract Deposits |   | 6318.2 |   |
| GJ-2608-010 | 2026-08-14 | MAN | 2025-26 pre-buy - unused gallons to customer credit balances |   | S. Sims | G. Rogers | 2026-08-17 | 2026-08-17 | N | 2 | 2350 | Customer Credit Balances |   |   | 6318.2 |
| GJ-2608-011 | 2026-08-17 | MAN | Install deposit - job 26-0418 Asylum Hill condo boiler |   | S. Sims | G. Rogers | 2026-08-18 | 2026-08-18 | N | 1 | 1010 | Cash - Operating |   | 14300 |   |
| GJ-2608-011 | 2026-08-17 | MAN | Install deposit - job 26-0418 Asylum Hill condo boiler |   | S. Sims | G. Rogers | 2026-08-18 | 2026-08-18 | N | 2 | 2360 | Customer Deposits - Installations |   |   | 14300 |
| GJ-2608-012 | 2026-08-18 | MAN | 2026-27 pre-buy contracts - deposit batch PB-02 |   | S. Sims | D. Weber | 2026-08-19 | 2026-08-19 | N | 1 | 1010 | Cash - Operating |   | 346956 |   |
| GJ-2608-012 | 2026-08-18 | MAN | 2026-27 pre-buy contracts - deposit batch PB-02 |   | S. Sims | D. Weber | 2026-08-19 | 2026-08-19 | N | 2 | 2320 | Pre-Buy Contract Deposits |   |   | 346956 |
| GJ-2608-013 | 2026-08-18 | MAN | Correct GJ-2607-014 - fire suppression contract to prepaid | GJ-2607-014 | H. Gardner | G. Rogers | 2026-08-19 | 2026-08-19 | N | 1 | 1330 | Prepaid Expenses - Other |   | 4500 |   |
| GJ-2608-013 | 2026-08-18 | MAN | Correct GJ-2607-014 - fire suppression contract to prepaid | GJ-2607-014 | H. Gardner | G. Rogers | 2026-08-19 | 2026-08-19 | N | 2 | 6210 | Building Repairs &amp; Maintenance | 40 |   | 4500 |
| GJ-2608-014 | 2026-08-18 | MAN | Correct GJ-2607-022 - hose reel Unit 17, terminal R&amp;M to vehicle repairs | GJ-2607-022 | H. Gardner | G. Rogers | 2026-08-19 | 2026-08-19 | N | 1 | 6110 | Vehicle Repairs &amp; Tires | 50 | 1965 |   |
| GJ-2608-014 | 2026-08-18 | MAN | Correct GJ-2607-022 - hose reel Unit 17, terminal R&amp;M to vehicle repairs | GJ-2607-022 | H. Gardner | G. Rogers | 2026-08-19 | 2026-08-19 | N | 2 | 6240 | Terminal Repairs &amp; Maintenance | 30 |   | 1965 |
| GJ-2608-015 | 2026-08-19 | MAN | Sale of service van Unit 31 |   | E. Howell | G. Rogers | 2026-08-21 | 2026-08-21 | N | 1 | 1010 | Cash - Operating |   | 6500 |   |
| GJ-2608-015 | 2026-08-19 | MAN | Sale of service van Unit 31 |   | E. Howell | G. Rogers | 2026-08-21 | 2026-08-21 | N | 2 | 7030 | Miscellaneous Income | 40 |   | 6500 |
| GJ-2608-016 | 2026-08-20 | MAN | Propane tanks set at customers - August, 26 ea 120 gal |   | E. Howell | G. Rogers | 2026-08-21 | 2026-08-21 | N | 1 | 1550 | Customer Tanks &amp; Cylinders |   | 10725 |   |
| GJ-2608-016 | 2026-08-20 | MAN | Propane tanks set at customers - August, 26 ea 120 gal |   | E. Howell | G. Rogers | 2026-08-21 | 2026-08-21 | N | 2 | 1240 | Inventory - Parts &amp; Equipment |   |   | 10725 |
| GJ-2608-017 | 2026-08-20 | MAN | Technician hours worked at terminal - dept transfer |   | H. Gardner | G. Rogers | 2026-08-21 | 2026-08-21 | N | 1 | 6020 | Wages - Technicians | 30 | 3264 |   |
| GJ-2608-017 | 2026-08-20 | MAN | Technician hours worked at terminal - dept transfer |   | H. Gardner | G. Rogers | 2026-08-21 | 2026-08-21 | N | 2 | 6020 | Wages - Technicians | 20 |   | 3264 |
| GJ-2608-018 | 2026-08-21 | MAN | NE Fuel Dealers Council dues - ACH 8/21 |   | H. Gardner | G. Rogers | 2026-08-21 | 2026-08-21 | N | 1 | 6370 | Dues, Licenses &amp; Permits | 40 | 9600 |   |
| GJ-2608-018 | 2026-08-21 | MAN | NE Fuel Dealers Council dues - ACH 8/21 |   | H. Gardner | G. Rogers | 2026-08-21 | 2026-08-21 | N | 2 | 1010 | Cash - Operating |   |   | 9600 |
| GJ-2608-019 | 2026-08-21 | VOID | VOID - keyed twice, see GJ-2608-018. Not posted. |   | H. Gardner |   |   |   |   |   |   |   |   |   |   |
| GJ-2608-020 | 2026-08-24 | MAN | Write off uncollectible accounts - 9 accts |   | S. Sims | G. Rogers | 2026-08-26 | 2026-08-26 | N | 1 | 6400 | Credit Loss Expense | 40 | 7418.36 |   |
| GJ-2608-020 | 2026-08-24 | MAN | Write off uncollectible accounts - 9 accts |   | S. Sims | G. Rogers | 2026-08-26 | 2026-08-26 | N | 2 | 1110 | A/R - Residential Fuel |   |   | 7418.36 |
| GJ-2608-021 | 2026-08-26 | MAN | Job 26-0391 complete - bill balance &amp; recognize |   | S. Sims | G. Rogers | 2026-08-28 | 2026-08-28 | N | 1 | 2360 | Customer Deposits - Installations |   | 9925 |   |
| GJ-2608-021 | 2026-08-26 | MAN | Job 26-0391 complete - bill balance &amp; recognize |   | S. Sims | G. Rogers | 2026-08-28 | 2026-08-28 | N | 2 | 1120 | A/R - Service &amp; Installation |   | 9925 |   |
| GJ-2608-021 | 2026-08-26 | MAN | Job 26-0391 complete - bill balance &amp; recognize |   | S. Sims | G. Rogers | 2026-08-28 | 2026-08-28 | N | 3 | 4130 | Installation Revenue | 20 |   | 19850 |
| GJ-2608-022 | 2026-08-27 | MAN | Annual tank rent billing 9/1/26-8/31/27 |   | S. Sims | G. Rogers | 2026-08-28 | 2026-08-28 | N | 1 | 1110 | A/R - Residential Fuel |   | 53760 |   |
| GJ-2608-022 | 2026-08-27 | MAN | Annual tank rent billing 9/1/26-8/31/27 |   | S. Sims | G. Rogers | 2026-08-28 | 2026-08-28 | N | 2 | 2340 | Deferred Revenue - Tank Rent |   |   | 53760 |
| GJ-2608-023 | 2026-08-28 | MAN | New Silver service plans - 84 enrolled, paid by ACH |   | S. Sims | G. Rogers | 2026-08-31 | 2026-08-31 | N | 1 | 1010 | Cash - Operating |   | 18396 |   |
| GJ-2608-023 | 2026-08-28 | MAN | New Silver service plans - 84 enrolled, paid by ACH |   | S. Sims | G. Rogers | 2026-08-31 | 2026-08-31 | N | 2 | 4110 | Service Plan Revenue | 20 |   | 18396 |
| GJ-2608-024 | 2026-08-28 | MAN | Petty cash replenishment |   | E. Howell | G. Rogers | 2026-08-31 | 2026-08-31 | N | 1 | 6360 | Printing, Postage &amp; Office Supplies | 40 | 193.57 |   |
| GJ-2608-024 | 2026-08-28 | MAN | Petty cash replenishment |   | E. Howell | G. Rogers | 2026-08-31 | 2026-08-31 | N | 2 | 6210 | Building Repairs &amp; Maintenance | 40 | 88.35 |   |
| GJ-2608-024 | 2026-08-28 | MAN | Petty cash replenishment |   | E. Howell | G. Rogers | 2026-08-31 | 2026-08-31 | N | 3 | 6110 | Vehicle Repairs &amp; Tires | 10 | 45 |   |
| GJ-2608-024 | 2026-08-28 | MAN | Petty cash replenishment |   | E. Howell | G. Rogers | 2026-08-31 | 2026-08-31 | N | 4 | 6370 | Dues, Licenses &amp; Permits | 10 | 59.5 |   |
| GJ-2608-024 | 2026-08-28 | MAN | Petty cash replenishment |   | E. Howell | G. Rogers | 2026-08-31 | 2026-08-31 | N | 5 | 1010 | Cash - Operating |   |   | 386.42 |

… (76 more rows in the original file)

## JE\_support\_packet\_Aug2026.pdf

[Open the file](inputs/JE_support_packet_Aug2026.pdf) · PDF, 70 KB

```
--- page 1 of 49 ---
JE support packet, August 2026
Page 1
Park River Energy Co.
Journal support packet - August 2026
Printed from the journal module 09/10/2026 by E. Howell. Every attachment on file for GJ-2608-001 to GJ-2608-046.
Journal
Attachment
Page
GJ-2608-001
July payroll accrual sheet
3
GJ-2608-002
July budget plan credit report
4
GJ-2608-003
July accrued expense schedule
5
GJ-2608-003
A/P inquiry, invoices against July accruals
6
GJ-2608-004
Lender payment advice
7
GJ-2608-005
Sales tax filing confirmation
8
GJ-2608-006
Pre-buy batch summary PB-01
9
GJ-2608-007
Brainard Road Fleet Service invoice 30416
10
GJ-2608-008
Meter invoice
11
GJ-2608-009
Line of credit advance advice
12
GJ-2608-010
Unused pre-buy gallons report
13
GJ-2608-011
Signed proposal 26-0418
14
GJ-2608-012
Pre-buy batch summary PB-02
15
GJ-2608-013
Fire suppression contract and calculation
16
GJ-2608-014
Hose reel email
17
GJ-2608-015
Bill of sale, Unit 31
18
GJ-2608-015
Fixed asset record, Unit 31
19
GJ-2608-016
Tank set list
20
GJ-2608-017
Labor transfer sheet
21
GJ-2608-018
NE Fuel Dealers Council dues notice
22
GJ-2608-019
Void, not posted
-
GJ-2608-020
Charge-off list
23
GJ-2608-021
Job completion sheet 26-0391
24
GJ-2608-022
Tank rent billing register
25
GJ-2608-023
Service plan enrollment report
26
GJ-2608-024
Petty cash voucher
27
GJ-2608-025
Lease schedule, Newington yard
28
GJ-2608-026
Prepaid insurance schedule
29
GJ-2608-027
Prepaid software schedule
30
GJ-2608-028
Prepaid registration schedule
31
GJ-2608-029
Property tax schedule
32
GJ-2608-030
Fixed asset depreciation report
33
GJ-2608-031
Active service plans at August 31
34
GJ-2608-032
Tank rent deferral schedule
35
GJ-2608-033
Card processor statement and note
36
GJ-2608-034
Own-use diesel log
37
GJ-2608-035
Heating oil gauge sheet
38
GJ-2608-036
Propane gauge sheet
39
GJ-2608-037
Parts cycle count sheet
40
GJ-2608-038
Credit loss provision
41
GJ-2608-039
August payroll accrual sheet
42
GJ-2608-040
Property tax schedule
43
GJ-2608-041
Hockanum Paving bill and tickets
44
GJ-2608-042
August accrued expense schedule
45

--- page 2 of 49 ---
JE support packet, August 2026
Page 2
Journal
Attachment
Page
GJ-2608-043
No attachment on file
-
GJ-2608-044
August budget plan credit report
46
GJ-2608-045
Interest calculation
47
GJ-2608-046
Bank analysis statement
48
GJ-2608-046
Period reopen form RO-26-08
49
Attachments added to July journals since the July review (August 18): none.

--- page 3 of 49 ---
JE support packet, August 2026
Page 3
GJ-2608-001
July payroll accrual sheet
Uploaded: System
Park River Energy Co.
Payroll accrual at July 31, 2026
Wages
Acct
Period gross
Days
Accrued
Drivers
6010
61,480.00
5 of 10
30,740.00
Technicians
6020
70,140.00
5 of 10
35,070.00
Office
6030
32,640.00
5 of 10
16,320.00
Employer payroll taxes 7.65%
6050
6,282.95
Total
88,412.95
Pay period 7/26 to 8/8. Work days in July: 7/27 to 7/31.
GJ-2607-033, auto-reverse flag on. Reversed by system 8/1.

--- page 4 of 49 ---
JE support packet, August 2026
Page 4
GJ-2608-002
July budget plan credit report
Uploaded: System
Park River Energy Co.
A/R accounts in credit - budget plan customers, July 31, 2026
Route group
Accounts
Credit balance
Hartford / West Hartford
612
141,208.35
East of river
488
103,977.10
Newington / Wethersfield
397
88,452.75
Farmington valley
166
37,566.70
Total
1,663
371,204.90
GJ-2607-036, auto-reverse flag on.

--- page 5 of 49 ---
JE support packet, August 2026
Page 5
GJ-2608-003
July accrued expense schedule
Uploaded: S. Sims
Park River Energy Co.
Accrued expenses at July 31, 2026 (GJ-2607-038)
Item
Acct
Dept
Amount
Electric, Reserve Rd terminal, July service
6230
30
4,180.00
Legal, July hours
6330
40
2,750.00
Throughput fee, July gallons
5300
30
8,215.00
Telephone & data, July
6380
40
2,190.00
Statement printing & postage, July
6360
40
3,640.00
Radio spots, July schedule
6350
40
2,900.00
Total
23,875.00
Prepared E. Howell 8/6. Auto-reverse: no.

--- page 6 of 49 ---
JE support packet, August 2026
Page 6
GJ-2608-003
A/P inquiry, invoices against July accruals
Uploaded: E. Howell
PARK RIVER ENERGY CO.                         A/P INQUIRY
RUN 09/10/2026  EHOWELL                       POSTED 08/01/26 - 08/31/26
SELECTION: JULY 2026 SERVICE, ACCOUNTS 5300 6230 6330 6350 6360 6380
POSTED    VENDOR                          INVOICE      ACCT  DP      AMOUNT
--------  ------------------------------  -----------  ----  --  ----------
08/06/26  RIVERFRONT TERMINAL PARTNERS    T-07-2026    5300  30    8,215.00
08/07/26  ELM CITY MAILWORKS              88121        6360  40    3,640.00
08/11/26  TELEPHONE & DATA (2 CARRIERS)   VARIOUS      6380  40    2,188.47
08/12/26  PRUITT & LANGDON LLP            20844        6330  40    2,750.00
08/13/26  SHORELINE RADIO SALES           07-5519      6350  40    2,900.00
08/14/26  ELECTRIC - RESERVE RD TERMINAL  JUL SERVICE  6230  30    4,212.66
                                                                 ----------
6 INVOICES                                                        23,906.13

--- page 7 of 49 ---
JE support packet, August 2026
Page 7
GJ-2608-004
Lender payment advice
Uploaded: H. Gardner
FOUNDERS LANDING BANK - COMMERCIAL LOANS
PAYMENT ADVICE
Borrower        Park River Energy Co.
Note            TL-44817     Rate 6.15% fixed, actual/360
Effective       08/01/2026   Auto-debit operating account
Principal before payment               1,865,000.00
Interest 07/01/26 - 07/31/26  31 days      9,876.73
Principal                                 25,000.00
Total debited                             34,876.73
Principal after payment                1,840,000.00

--- page 8 of 49 ---
JE support packet, August 2026
Page 8
GJ-2608-005
Sales tax filing confirmation
Uploaded: S. Sims
STATE OF CONNECTICUT - SALES AND USE TAX
MONTHLY RETURN - FILING CONFIRMATION
Taxpayer             Park River Energy Co.
Period               07/01/2026 - 07/31/2026
Filed                08/07/2026     Confirmation 2608-0071-55318
Taxable sales and services          349,392.76
Tax due at 6.35%                     22,186.44
Payment                              22,186.44   ACH debit, operating acct
Balance, account 2210 at 07/31/26    22,186.44   (tied SS 8/7)

--- page 9 of 49 ---
JE support packet, August 2026
Page 9
GJ-2608-006
Pre-buy batch summary PB-01
Uploaded: S. Sims
Park River Energy Co.
Pre-buy 2026-27, deposit batch PB-01
Contracts
Nos.
Gallons
Price/gal
Received
212
PB26-0001 to 0212
159,000
3.299
524,541.00
Total
524,541.00
Fixed price heating oil, paid in full at signing. Contract term 9/1/26 to 7/31/27.
Bank deposit 8/10/26, operating account, agrees.

--- page 10 of 49 ---
JE support packet, August 2026
Page 10
GJ-2608-007
Brainard Road Fleet Service invoice 30416
Uploaded: E. Howell
Brainard Road Fleet Service
188 Brainard Road, Hartford, CT
Invoice no.
30416
Invoice date
August 6, 2026
Bill to
Park River Energy Co., 410 Reserve Road, Hartford, CT
Terms
Net 30
Description
Qty
Each
Amount
Unit 22 (2019 delivery truck, 3,000 gal) - 142,610 mi
Drive tires 11R22.5, mounted and balanced
6
490.00
2,940.00
Brake relining, front and rear axles
1
2,385.00
2,385.00
Brake drums, rear
2
570.00
1,140.00
Labor, 7.5 hr
7.5
106.00
795.00
Total
7,260.00
Scheduled brake and tire service at DOT inspection.
A/P voucher 61877 posted 8/7
Acct 6110 dept 10

--- page 11 of 49 ---
JE support packet, August 2026
Page 11
GJ-2608-008
Meter invoice
Uploaded: E. Howell
Tolland Petroleum Equipment, Inc.
Tolland, CT
Invoice no.
TPE-7702
Invoice date
July 30, 2026
Bill to
Park River Energy Co., 410 Reserve Road, Hartford, CT
Terms
Net 30
Description
Qty
Each
Amount
Electronic loading rack meter, 3 in., lane 2, s/n LM3-20884
1
12,500.00
12,500.00
Freight
1
400.00
400.00
Installation, calibration and state seal
1
1,950.00
1,950.00
Total
14,850.00
New unit. Lane 2 previously had no meter.
A/P voucher 61902 posted 8/10
Acct 6240 dept 30
In service 8/12. FA no. T-0117, 10 yr

--- page 12 of 49 ---
JE support packet, August 2026
Page 12
GJ-2608-009
Line of credit advance advice
Uploaded: H. Gardner
FOUNDERS LANDING BANK - COMMERCIAL LOANS
ADVANCE CONFIRMATION
Borrower        Park River Energy Co.
Facility        Revolving line RL-2093, limit 1,500,000.00
Rate            7.25%, actual/360
Advance date    08/13/2026
Advance         200,000.00   credited to operating account
Balance before         0.00
Balance after    200,000.00

--- page 13 of 49 ---
JE support packet, August 2026
Page 13
GJ-2608-010
Unused pre-buy gallons report
Uploaded: S. Sims
Park River Energy Co.
Pre-buy 2025-26, gallons not delivered at end of term
Contract
Customer
Unused gal
Contract price
Amount
PB25-0038
G. Whitcomb
412.0
3.4500
1,421.40
PB25-0071
L. Marchetti
305.0
3.4500
1,052.25
PB25-0114
Oakwood Ave Tenants Assn
690.0
3.4500
2,380.50
PB25-0166
R. Dube
424.3
3.4500
1,464.05
Total
6,318.20
Contract term ended 7/31/26. Letters sent 8/12; customers may take a refund or apply to their account.

--- page 14 of 49 ---
JE support packet, August 2026
Page 14
GJ-2608-011
Signed proposal 26-0418
Uploaded: S. Sims
Park River Energy Co.
Installation proposal 26-0418 - accepted
Item
Amount
Customer: Asylum Hill condo association, Building B
Replace oil-fired boiler, 2 zones, controls, permit
28,600.00
Deposit due at signing, 50%
14,300.00
Balance due at completion
14,300.00
Signed 8/14/26. Deposit check 1188 received and deposited 8/17/26.
Scheduled start 9/21/26, 3 days.

--- page 15 of 49 ---
JE support packet, August 2026
Page 15
GJ-2608-012
Pre-buy batch summary PB-02
Uploaded: S. Sims
Park River Energy Co.
Pre-buy 2026-27, deposit batch PB-02
Contracts
Nos.
Gallons
Price/gal
Received
148
PB26-0213 to 0360
103,600
3.349
346,956.40
Total
346,956.40
Fixed price heating oil, paid in full at signing. Contract term 9/1/26 to 7/31/27.
Bank deposit 8/18/26, operating account, agrees.

--- page 16 of 49 ---
JE support packet, August 2026
Page 16
GJ-2608-013
Fire suppression contract and calculation
Uploaded: H. Gardner
Park River Energy Co.
Correction of GJ-2607-014
Fire suppression inspection contract FS-2231
Months
Amount
Annual fee, 7/1/26 to 6/30/27
12
5,400.00
July and August, stays in 6210
2
900.00
September to June, to 1330
10
4,500.00
Posted in July to 6210 in full. July review item OI-07-1.
450.00 a month from September.

--- page 17 of 49 ---
JE support packet, August 2026
Page 17
GJ-2608-014
Hose reel email
Uploaded: H. Gardner
From
Hassan Gardner <hgardner@parkriverenergy.com>
To
Guadalupe Rogers <grogers@parkriverenergy.com>
Sent
Tue 8/18/2026 10:22 AM
Subject
GJ-2607-022 hose reel
July review item OI-07-2. The 1,965.00 hose reel from Tolland Petroleum (inv TPE-7655, 7/16) went on propane truck
Unit 17. GJ-2607-022 put it in 6240 terminal dept 30. Moving it to 6110 dept 50.
One reel, replacement for the cracked one. Under $5,000, expense.
Hassan

--- page 18 of 49 ---
JE support packet, August 2026
Page 18
GJ-2608-015
Bill of sale, Unit 31
Uploaded: E. Howell
BILL OF SALE
Seller       Park River Energy Co., 410 Reserve Road, Hartford, CT
Buyer        Franklin Avenue Auto Wholesale LLC
Date         August 19, 2026
Vehicle      2022 cargo van, service body     Company unit 31
Odometer     118,204
Price        $6,500.00   paid by bank check, as is, no warranty
Deposited operating account 08/19/2026          6,500.00
Signed for seller:  Henry Yang, Fleet Manager

--- page 19 of 49 ---
JE support packet, August 2026
Page 19
GJ-2608-015
Fixed asset record, Unit 31
Uploaded: E. Howell
PARK RIVER ENERGY CO.                  FIXED ASSET RECORD
RUN 08/19/2026  EHOWELL
ASSET NO       V-0031            CLASS   SERVICE VANS
DESCRIPTION    2022 CARGO VAN, SERVICE BODY  (UNIT 31)
IN SERVICE     02/2022           LIFE    60 MO STRAIGHT LINE
COST ACCT      1540              A/D ACCT  1640
COST                                38,400.00
SALVAGE                                  0.00
MONTHLY CHARGE                         640.00
LAST CHARGE                        07/31/2026   (54 MONTHS)
ACCUMULATED DEPRECIATION            34,560.00
NET BOOK VALUE                       3,840.00

--- page 20 of 49 ---
JE support packet, August 2026
Page 20
GJ-2608-016
Tank set list
Uploaded: E. Howell
Park River Energy Co.
Customer tanks placed in service, August 3 to 20, 2026
Date set, from
Tanks set
Serial range
Unit cost
Amount
8/3
5
PT120-6611 to 6615
412.50
2,062.50
8/5
7
PT120-6616 to 6622
412.50
2,887.50
8/10
6
PT120-6623 to 6628
412.50
2,475.00
8/17
8
PT120-6629 to 6636
412.50
3,300.00
Total
26
10,725.00
120 gal vertical, company owned, on rental at customer sites. Relieved from parts inventory at average cost.

--- page 21 of 49 ---
JE support packet, August 2026
Page 21
GJ-2608-017
Labor transfer sheet
Uploaded: H. Gardner
Park River Energy Co.
Technician hours at Reserve Rd terminal, August 3 to 14
Technician
Hours
Rate
Amount
T. Bellamy
40
34.00
1,360.00
C. Ruiz
32
34.00
1,088.00
M. Dufresne
24
34.00
816.00
Total
96
3,264.00
Piping and railing work. Time sheets initialed by A. Rodriguez, terminal manager. Payroll charged dept 20.

--- page 22 of 49 ---
JE support packet, August 2026
Page 22
GJ-2608-018
NE Fuel Dealers Council dues notice
Uploaded: H. Gardner
New England Fuel Dealers Council
Membership Office, Worcester, MA
Invoice no.
D-2027-0388
Invoice date
August 10, 2026
Bill to
Park River Energy Co., 410 Reserve Road, Hartford, CT
Terms
ACH on August 21, 2026
Description
Amount
Company membership dues, October 1, 2026 to September 30, 2027
Marketer class C, 5 to 10 million gallons
9,600.00
Total
9,600.00
Thank you for your continued membership.
ACH debit 8/21/26 9,600.00

--- page 23 of 49 ---
JE support packet, August 2026
Page 23
GJ-2608-020
Charge-off list
Uploaded: S. Sims
Park River Energy Co.
Accounts for charge-off, August 2026
Account
Customer
Last activity
Balance
104482
Estate of R. Pelletier
03/11/2025
1,284.16
107915
J. Amato
02/20/2025
962.40
110236
Marlin St. Rooming House
01/28/2025
1,847.55
111870
T. Osei
04/02/2025
418.92
113204
K. Lindqvist
03/19/2025
655.70
115068
D. & M. Carrow
02/06/2025
731.08
118447
Vine Street Laundry
04/15/2025
902.35
119013
P. Novak
03/27/2025
287.64
120551
S. Brathwaite
04/21/2025
328.56
Total
9 accounts
7,418.36
All over 365 days, agency returned. Charge-off approved G. Rogers 8/24/26.

--- page 24 of 49 ---
JE support packet, August 2026
Page 24
GJ-2608-021
Job completion sheet 26-0391
Uploaded: S. Sims
Park River Energy Co.
Installation job 26-0391 - completion
Item
Amount
Contract price, furnace and oil tank replacement, Tower Ave
19,850.00
Deposit received 7/14/26 (2360)
9,925.00
Balance billed, invoice S-118842, 8/26/26
9,925.00
Completed and tested 8/26/26, customer sign-off on file. Town permit closed.
Job cost (equipment, parts, subcontractor) posted through purchasing and parts.

--- page 25 of 49 ---
JE support packet, August 2026
Page 25
GJ-2608-022
Tank rent billing register
Uploaded: S. Sims
Park River Energy Co.
Propane tank rent billing, term 9/1/2026 to 8/31/2027
Tank size
Tanks
Annual rent
Billed
120 gal
402
84.00
33,768.00
Twin 120 gal, per tank
238
84.00
19,992.00
Total
640
53,760.00
Invoices R-27001 to R-27522, mailed 8/27/26.

--- page 26 of 49 ---
JE support packet, August 2026
Page 26
GJ-2608-023
Service plan enrollment report
Uploaded: S. Sims
Park River Energy Co.
New service plans, entered August 17 to 28, 2026
Plan
Enrolled
Annual price
Received
Silver Oil Heat
84
219.00
18,396.00
Total
84
18,396.00
Coverage 9/1/2026 to 8/31/2027. Plan nos. S-61120 to S-61203.
ACH deposit 8/28/26, 18,396.00, operating account.

--- page 27 of 49 ---
JE support packet, August 2026
Page 27
GJ-2608-024
Petty cash voucher
Uploaded: E. Howell
Park River Energy Co.
Petty cash reimbursement, August 3 to 28
Date
Paid for
Acct
Dept
Amount
8/3
Certified mail and stamps
6360
40
62.40
8/5
Parking, city hall, Unit 9 and Unit 12
6110
10
45.00
8/12
Copy paper, toner
6360
40
131.17
8/19
Door hardware, front office
6210
40
88.35
8/26
DOT medical card, driver
6370
10
59.50
Total
386.42
Receipts attached to original. Fund 500.00, cash on hand 113.58.

--- page 28 of 49 ---
JE support packet, August 2026
Page 28
GJ-2608-025
Lease schedule, Newington yard
Uploaded: System
Park River Energy Co.
Operating lease schedule - Newington satellite yard
Mo.
Period
Opening liability
Rent paid
Interest
Liability reduction
Lease cost
ROU reduction
23
5/2026
302,217.48
8,200.00
1,511.09
6,688.91
8,500.00
6,988.91
24
6/2026
295,528.57
8,200.00
1,477.64
6,722.36
8,500.00
7,022.36
25
7/2026
288,806.21
8,450.00
1,444.03
7,005.97
8,500.00
7,055.97
26
8/2026
281,800.24
8,450.00
1,409.00
7,041.00
8,500.00
7,091.00
27
9/2026
274,759.24
8,450.00
1,373.80
7,076.20
8,500.00
7,126.20
28
10/2026
267,683.04
8,450.00
1,338.42
7,111.58
8,500.00
7,161.58
29
11/2026
260,571.46
8,450.00
1,302.86
7,147.14
8,500.00
7,197.14
30
12/2026
253,424.32
8,450.00
1,267.12
7,182.88
8,500.00
7,232.88
60 months from 7/1/2024. Rent due last business day of month. Discount rate 6.00%.
Template LEASE-01 reads from this schedule.

--- page 29 of 49 ---
JE support packet, August 2026
Page 29
GJ-2608-026
Prepaid insurance schedule
Uploaded: E. Howell
Park River Energy Co.
Prepaid insurance, policy year 3/1/2026 to 2/28/2027
Policy
Dept
Annual premium
Monthly
Commercial auto, delivery
10
117,600.00
9,800.00
Commercial auto, service
20
50,400.00
4,200.00
General liability and pollution
30
74,400.00
6,200.00
Property
40
28,800.00
2,400.00
Umbrella
40
15,240.00
1,270.00
Total
286,440.00
23,870.00
Months used through August: 6. Unexpired 143,220.00.

--- page 30 of 49 ---
JE support packet, August 2026
Page 30
GJ-2608-027
Prepaid software schedule
Uploaded: E. Howell
Park River Energy Co.
Prepaid software, August 2026
Contract
Term
Dept
Annual
Monthly
Delivery and dispatch system
1/1/26 - 12/31/26
10
48,000.00
4,000.00
Tank monitoring
7/1/26 - 6/30/27
10
4,800.00
400.00
Accounting system
1/1/26 - 12/31/26
40
22,980.00
1,915.00
Total
75,780.00
6,315.00

--- page 31 of 49 ---
JE support packet, August 2026
Page 31
GJ-2608-028
Prepaid registration schedule
Uploaded: E. Howell
Park River Energy Co.
Prepaid vehicle registrations, calendar 2026
Fleet
Dept
Paid 1/2026
Monthly
Delivery trucks
10
9,750.00
812.50
Service vans
20
4,500.00
375.00
Total
14,250.00
1,187.50

--- page 32 of 49 ---
JE support packet, August 2026
Page 32
GJ-2608-029
Property tax schedule
Uploaded: E. Howell
Park River Energy Co.
Property tax, first installment, paid July 2026
Parcel
Dept
Covers
Paid
Monthly
Reserve Rd terminal
30
7/1/26 - 12/31/26
28,500.00
4,750.00
Office and garage
40
7/1/26 - 12/31/26
13,200.00
2,200.00
Total
41,700.00
6,950.00

--- page 33 of 49 ---
JE support packet, August 2026
Page 33
GJ-2608-030
Fixed asset depreciation report
Uploaded: E. Howell
PARK RIVER ENERGY CO.            MONTHLY DEPRECIATION - AUGUST 2026
RUN 09/03/2026  EHOWELL          FIXED ASSET MODULE
CLASS                          A/D ACCT   DEPT        CHARGE
-----------------------------  --------   ----   -----------
BUILDINGS                        1620      40       7,950.00
DELIVERY TRUCKS                  1630      10      58,240.00
SERVICE VANS                     1640      20      14,710.50
CUSTOMER TANKS & CYLINDERS       1650      50      21,365.20
TERMINAL EQUIPMENT               1660      30      12,480.72
OFFICE EQUIPMENT & COMPUTERS     1670      40       4,160.00
                                                 -----------
TOTAL                                             118,906.42
ADDITIONS CHARGED   T-0117 RACK METER; PT120 TANKS (26)
DISPOSALS FLAGGED   V-0031 VAN, NO CHARGE IN AUGUST
SETUP PENDING       UNIT 22 BRAKES/TIRES, NO CHARGE IN AUGUST
G/L INTERFACE: OFF.  POST TO GENERAL JOURNAL FROM THIS REPORT.

--- page 34 of 49 ---
JE support packet, August 2026
Page 34
GJ-2608-031
Active service plans at August 31
Uploaded: S. Sims
Park River Energy Co.
Service plan revenue, August 2026
Plan
Active plans
Annual price
Annual value
One month
Gold Oil Heat
2,140
329.00
704,060.00
58,671.67
Silver Oil Heat
3,385
219.00
741,315.00
61,776.25
Propane Care
610
189.00
115,290.00
9,607.50
Total
6,135
1,560,665.00
130,055.42
Plans in force during August. 84 Silver plans starting 9/1 not included.

--- page 35 of 49 ---
JE support packet, August 2026
Page 35
GJ-2608-032
Tank rent deferral schedule
Uploaded: S. Sims
Park River Energy Co.
Tank rent, term 9/1/2025 to 8/31/2026
Month
Earned
Deferred after
April
4,410.00
17,640.00
May
4,410.00
13,230.00
June
4,410.00
8,820.00
July
4,410.00
4,410.00
August
4,410.00
0.00
630 tanks at 84.00 = 52,920.00, billed August 2025.

--- page 36 of 49 ---
JE support packet, August 2026
Page 36
GJ-2608-033
Card processor statement and note
Uploaded: S. Sims
Park River Energy Co.
Card processor statement, August 2026
Card type
Settled volume
Fees
Visa / Mastercard
312,480.15
6,874.56
Amex
61,207.40
1,897.43
Debit
48,913.22
391.31
Monthly gateway & PCI
318.87
Total
9,482.17
Processor file booked the fees as a reduction of 4010 again. Moved to 6340.
Same journal each month since the new processor went live in February. The account for fees is a setup field on the
processor file import.

--- page 37 of 49 ---
JE support packet, August 2026
Page 37
GJ-2608-034
Own-use diesel log
Uploaded: S. Sims
Park River Energy Co.
Own-use diesel, Reserve Rd pump, August 2026
Used by
Dept
Gallons
Avg cost
Amount
Delivery trucks
10
4,380
2.6150
11,453.70
Service vans (diesel)
20
1,420
2.6150
3,713.30
Terminal yard equipment
30
440
2.6150
1,150.60
Total
6,240
16,317.60

--- page 38 of 49 ---
JE support packet, August 2026
Page 38
GJ-2608-035
Heating oil gauge sheet
Uploaded: S. Sims
Park River Energy Co.
Heating oil - book to physical, August 31, 2026
Gallons
Opening physical
198,440
Receipts less deliveries
15,940
Book gallons
214,380
Physical gallons, gauged 8/31
213,615
Over (short)
(765)
Average cost per gallon
2.4180
Amount
(1,849.77)
Account 1210. Temperature corrected. Gauged by A. Rodriguez and C. Ruiz.

--- page 39 of 49 ---
JE support packet, August 2026
Page 39
GJ-2608-036
Propane gauge sheet
Uploaded: S. Sims
Park River Energy Co.
Propane - book to physical, August 31, 2026
Gallons
Opening physical
49,900
Receipts less deliveries
9,000
Book gallons
58,900
Physical gallons, gauged 8/31
59,460
Over (short)
560
Average cost per gallon
1.1240
Amount
629.44
Account 1220. Temperature corrected. Gauged by A. Rodriguez and C. Ruiz.

--- page 40 of 49 ---
JE support packet, August 2026
Page 40
GJ-2608-037
Parts cycle count sheet
Uploaded: E. Howell
Park River Energy Co.
Parts cycle count, August 28, 2026 - bins A to F
Part
Description
Count less book
Avg cost
Amount
NZ-085-80B
Nozzle .85 80B
-14
9.65
-135.10
FL-1A30
Oil filter cartridge 1A-30
-22
7.40
-162.80
CG-60200
Cad cell primary control
-5
118.20
-591.00
PU-A2VA
Fuel unit, single stage
-3
164.50
-493.50
TX-10LE
Igniter 120V
-6
71.35
-428.10
RG-LP2S
Propane regulator, 2nd stage
4
46.10
184.40
CP-007F
Circulator 1/25 hp
-4
112.75
-451.00
TV-34Z
Zone valve 3/4
-3
80.43
-241.29
Total
-2,318.39
Recounted 8/31. Approved to post, H. Yang.

--- page 41 of 49 ---
JE support packet, August 2026
Page 41
GJ-2608-038
Credit loss provision
Uploaded: S. Sims
Park River Energy Co.
Credit loss provision, August 2026
 Amount
Credit sales, August
1,214,600.00
Rate
0.35%
Provision
4,251.10

--- page 42 of 49 ---
JE support packet, August 2026
Page 42
GJ-2608-039
August payroll accrual sheet
Uploaded: E. Howell
Park River Energy Co.
Payroll accrual at August 31, 2026
Wages
Acct
Period gross
Days
Accrued
Drivers
6010
68,920.00
6 of 10
41,352.00
Technicians
6020
78,310.00
6 of 10
46,986.00
Office
6030
36,970.00
6 of 10
22,182.00
Employer payroll taxes 7.65%
6050
8,454.78
Total
118,974.78
Pay period 8/23 to 9/5. Work days in August: 8/24 to 8/28 and 8/31.

--- page 43 of 49 ---
JE support packet, August 2026
Page 43
GJ-2608-040
Property tax schedule
Uploaded: S. Sims
Park River Energy Co.
Property tax, first installment, paid July 2026
Parcel
Dept
Covers
Paid
Monthly
Reserve Rd terminal
30
7/1/26 - 12/31/26
28,500.00
4,750.00
Office and garage
40
7/1/26 - 12/31/26
13,200.00
2,200.00
Total
41,700.00
6,950.00

--- page 44 of 49 ---
JE support packet, August 2026
Page 44
GJ-2608-041
Hockanum Paving bill and tickets
Uploaded: S. Sims
Park River Energy Co.
Manual bill M-0832 - Hockanum Paving Co.
Ticket
Delivered
Gallons
Price/gal
Amount
D-771204
8/27/2026
2,900
3.189
9,248.10
D-771391
9/2/2026
4,100
3.189
13,074.90
Total
7,000
22,323.00
Dyed diesel to job site tank, Burnside Ave. Tickets signed by site foreman.
Billed manually, new account not yet in the billing system. Price excludes taxes.

--- page 45 of 49 ---
JE support packet, August 2026
Page 45
GJ-2608-042
August accrued expense schedule
Uploaded: E. Howell
Park River Energy Co.
Accrued expenses at August 31, 2026
Vendor / item
Basis
Acct
Dept
Amount
Electric, Reserve Rd terminal
August service, meter read 8/31, estimate on July
usage
6230
30
4,250.00
Pruitt & Langdon LLP, legal
August hours, invoice 20917 dated 9/3
6330
40
3,200.00
Brainard Road Fleet Service
Unit 9 transmission service, completed 8/27,
invoice 9/2
6110
10
2,940.00
Coltsworth Uniform Co.
Fall uniforms, 20 sets, received 8/25, not yet
billed
6070
10
1,360.00
Elm City Mailworks
August statements, mailed 8/26, invoice 9/1
6360
40
3,875.50
Telephone & data carriers
August service, invoices 9/1
6380
40
2,215.00
Tidewheel Web Studio
Website redesign, PO 4471 signed 8/27, kickoff
9/21, fixed fee
6350
40
12,000.00
Riverfront Terminal Partners
August throughput, 288,000 gal @ $0.0300
5300
30
8,640.00
Total
38,480.50
Prepared E. Howell 9/4. Auto-reverse: no.

--- page 46 of 49 ---
JE support packet, August 2026
Page 46
GJ-2608-044
August budget plan credit report
Uploaded: S. Sims
Park River Energy Co.
A/R accounts in credit - budget plan customers, August 31, 2026
Route group
Accounts
Credit balance
Hartford / West Hartford
661
171,940.22
East of river
529
127,305.64
Newington / Wethersfield
431
107,618.90
Farmington valley
183
45,790.42
Total
1,804
452,655.18
Budget year July to June.

--- page 47 of 49 ---
JE support packet, August 2026
Page 47
GJ-2608-045
Interest calculation
Uploaded: H. Gardner
Park River Energy Co.
Accrued interest at August 31, 2026
Facility
Balance
Rate
Days /360
Interest
Term loan TL-44817
1,840,000.00
6.15%
31
9,744.33
Line RL-2093, from 8/13
200,000.00
7.25%
19
765.28
Total
10,509.61
Both paid by auto-debit on the 1st of the next month.

--- page 48 of 49 ---
JE support packet, August 2026
Page 48
GJ-2608-046
Bank analysis statement
Uploaded: H. Gardner
Park River Energy Co.
Founders Landing Bank - account analysis, August 2026
Service
Charge
Account analysis fee
612.00
Lockbox, 2,108 items
337.28
ACH origination
95.08
Positive pay
40.00
Total
1,084.36
Charged to operating account 8/31/26.

--- page 49 of 49 ---
JE support packet, August 2026
Page 49
GJ-2608-046
Period reopen form RO-26-08
Uploaded: H. Gardner
Park River Energy Co.
Period reopen request RO-26-08
Field
Entry
Period
August 2026
Requested by
Hassan Gardner, 9/10/26
Reason
Bank analysis statement received 9/9, after close
Journal
Bank service charges, 1,084.36
Approved
Isabella Snyder, Controller, 9/10/26
Period closed again
9/10/26, 3:40 PM
```

## Journal\_review\_form\_Aug2026.xlsx

[Open the file](inputs/Journal_review_form_Aug2026.xlsx) · Excel workbook, 10 KB

**Sheet: 1 Summary**

| Park River Energy Co. |   |   |
|---|---|---|
| Monthly journal review (Manual 4.8) |   |   |
| Period | August 2026 |   |
| Reviewer |   |   |
| Date completed |   |   |
| Controller sign-off |   |   |
| Measure | August 2026 | July 2026 |
| Journal numbers issued |   | 42 |
| Void |   | 1 |
| Posted |   | 41 |
| of which keyed by hand (MAN) |   | 38 |
| Total debits posted |   | 1,404,685.92 |
| Passed |   | 38 |
| Exceptions |   | 3 |
| Pre-tax income overstated by exceptions |   | 0 |
| Pre-tax income understated by exceptions |   | 4950 |
| Net over/(under)statement of pre-tax income |   | -4950 |
| Exceptions with effect not determinable |   | 1 |
| Reviewer conclusion on the month |   |   |

**Sheet: 2 Journal log**

| Journal log - every number issued |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A Support on file and entry agrees to it    B Accounts and treatment follow the manual    C Right period    D Approval in order    E Not a duplicate, and any reversal or correction is complete |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mark Y, N or NA. Result: Pass, Exception or Void. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| JE No | Eff date | Type | Description | Total debits | Prepared by | Approved by | A | B | C | D | E | Result | Comment |

**Sheet: 3 Exceptions**

| Exceptions |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| No. | JE No | What was booked | What is wrong | Manual ref | How it should have been recorded | Amount in error | August pre-tax income over/(under)stated | Accounts affected |

**Sheet: 4 Process points**

| Process points |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| No. | Journals | How it is handled now | What to change | Manual ref | Months seen (Mar-Aug) | Hand-keyed journals saved per month |

**Sheet: 5 July open items**

| Open items from the July review |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Item | July JE | Issue | Agreed action | Owner | Due | August JE | Status (Closed / Open) | Reviewer comment |
| OI-07-1 | GJ-2607-014 | Annual fire suppression contract, 7/1/26 to 6/30/27, 5,400.00 expensed in full to 6210 | Move unexpired part to 1330 | H. Gardner | August close |   |   |   |
| OI-07-2 | GJ-2607-022 | Hose reel for propane truck Unit 17, 1,965.00, posted to 6240 dept 30 | Move to 6110 dept 50 | H. Gardner | August close |   |   |   |
| OI-07-3 | GJ-2607-031 | State fuel tax true-up, 3,140.25, no support on file | Attach return worksheet to the July journal | S. Sims | August 31 |   |   |   |
| OI-07-4 | Process | Insurance amortization keyed by hand every month | Set up as recurring template (REC) starting with the August journal | H. Gardner | August close |   |   |   |
