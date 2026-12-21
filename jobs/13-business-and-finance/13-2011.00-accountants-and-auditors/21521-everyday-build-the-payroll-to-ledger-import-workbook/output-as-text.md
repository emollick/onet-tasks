# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Payroll\_to\_GL\_PR100226.xlsx

[Open the file](output/Payroll_to_GL_PR100226.xlsx) · Excel workbook, 1.2 MB

**Sheet: Checks**

| Payroll to GL: checks |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tenney Linen &amp; Uniform Supply, Inc.   Stratwell Payroll client TLU01 |   |   |   |   |   |   |   |   |
| Check date / post date | 2026-10-02 | Ref | PR100226 | Stratwell run | 2026-001 |   | Checks failed | 0 |
| READY TO IMPORT: all 20 checks pass |   |   |   |   |   |   |   |   |
| 1. Ties to the Stratwell summary PDF. Type the yellow cells from the PDF. |   |   |   |   |   |   |   |   |
| Item | PDF section | PDF amount | In the export | In the entry | Largest difference | Result |   |   |
| Check date | Heading | 2026-10-02 | 2026-10-02 | 2026-10-02 |   | OK |   |   |
| Total earnings | 1 | 306410 | 306410 | 306410 | 0 | OK |   |   |
| Total employee deductions | 2 | 25587.6 | 25587.6 | 25587.6 | 0 | OK |   |   |
| Total employee taxes withheld | 3 | 48089.9 | 48089.9 | 48089.9 | 0 | OK |   |   |
| Total net pay | 4 | 232732 | 232732 | 232732 | 0 | OK |   |   |
| Total employer taxes | 5 | 22743.9 | 22743.9 | 22743.9 | 0 | OK |   |   |
| Total employer contributions | 6 | 8322.3 | 8322.3 | 8322.3 | 0 | OK |   |   |
| ACH 1: net pay | 8 | 223717 |   | 223717 | 0 | OK |   |   |
| ACH 2: taxes | 8 | 70833.8 |   | 70833.8 | 0 | OK |   |   |
| ACH 3: garnishments | 8 | 1717.34 |   | 1717.34 | 0 | OK |   |   |
| Live checks (own account, 1012) | 4 (CHK) | 9015.33 |   | 9015.33 | 0 | OK |   |   |
| Total Stratwell will draw | 8 | 296268 |   | 296268 | 0 | OK |   |   |
| 2. Export, mapping and LedgerLine rules |   |   |   |   |   |   |   |   |
| Check |   |   | What the workbook found |   |   | Result |   |   |
| Every code, cost center and amount in the export is mapped |   |   | Nothing unmapped |   |   | OK |   |   |
| Mapping tab has no bad rows |   |   | 0 row(s) to fix |   |   | OK |   |   |
| Export columns are the ones this workbook expects |   |   | 14 of 14 headings match |   |   | OK |   |   |
| One client, one run and one check date in the export |   |   | 1,910 rows read |   |   | OK |   |   |
| Whole export fits (up to 4,000 rows) |   |   | 1,910 rows pasted |   |   | OK |   |   |
| Debits equal credits |   |   | Off by 0.00 |   |   | OK |   |   |
| Every account and department is active in LedgerLine, descriptions fit |   |   | 0 line(s) to fix |   |   | OK |   |   |
| Entry has every line (up to 250) |   |   | 56 lines |   |   | OK |   |   |
| 3. Worth a look (does not stop the import) |   |   |   |   |   |   |   |   |
| Union dues come out on the first check of the month only |   |   | First check: expect dues. Found 1,713.69 |   |   | OK |   |   |
| Code and cost center amounts typed on the By Code tab (optional) |   |   | All amounts typed here agree |   |   | OK |   |   |
| 4. Problems found in the export |   |   |   |   |   |   |   |   |
| Problem |   |   |   | Rows | Amount | First Export row |   |   |
| None |   |   |   |   |   |   |   |   |

**Sheet: Export**

| Client | Run No | Check Date | Period Begin | Period End | Emp ID | Home CC | Charged CC | Line Type | Code | Code Description | Hours | Rate | Amount |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | E | REG | Regular hourly | 79.5 | 36.25 | 2881.88 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | E | TLA | Tool reimbursement |   |   | 132.88 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | D | MED | Medical, employee share |   |   | 171.25 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | D | DEN | Dental, employee share |   |   | 19.85 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | D | VIS | Vision, employee share |   |   | 6.75 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | D | HSA | HSA, employee |   |   | 75 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | D | 401 | 401(k) deferral |   |   | 172.91 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | T | FIT | Federal income tax |   |   | 208.49 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | T | SSE | Social Security, employee |   |   | 161.76 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | T | MDE | Medicare, employee |   |   | 37.83 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | T | SWI | Wisconsin income tax |   |   | 87.25 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | N | DD | Net pay, direct deposit |   |   | 2073.67 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | R | SSR | Social Security, employer |   |   | 161.76 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | R | MDR | Medicare, employer |   |   | 37.83 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | C | 4MT | 401(k) match |   |   | 86.46 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1016 | 1401 | 1401 | C | HSR | HSA, employer |   |   | 20 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | E | REG | Regular hourly | 78 | 19.05 | 1485.9 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | D | 401 | 401(k) deferral |   |   | 59.44 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | T | FIT | Federal income tax |   |   | 18.8 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | T | SSE | Social Security, employee |   |   | 92.13 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | T | MDE | Medicare, employee |   |   | 21.55 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | T | SWI | Wisconsin income tax |   |   | 16.41 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | N | DD | Net pay, direct deposit |   |   | 1277.57 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | R | SSR | Social Security, employer |   |   | 92.13 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | R | MDR | Medicare, employer |   |   | 21.55 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1032 | 1301 | 1301 | C | 4MT | 401(k) match |   |   | 29.72 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | E | REG | Regular hourly | 64 | 18.45 | 1180.8 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | E | SHF | Shift differential (2nd shift) | 64 |   | 64 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | E | PTO | Paid time off | 16 | 18.45 | 295.2 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | T | FIT | Federal income tax |   |   | 30.15 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | T | SSE | Social Security, employee |   |   | 95.48 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | T | MDE | Medicare, employee |   |   | 22.33 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | T | SWI | Wisconsin income tax |   |   | 21.17 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | N | DD | Net pay, direct deposit |   |   | 1370.87 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | R | SSR | Social Security, employer |   |   | 95.48 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1035 | 1301 | 1301 | R | MDR | Medicare, employer |   |   | 22.33 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | E | REG | Regular hourly | 72 | 20.5 | 1476 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | E | PTO | Paid time off | 8 | 20.5 | 164 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | D | MED | Medical, employee share |   |   | 171.25 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | D | HSA | HSA, employee |   |   | 100 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | D | SUP | Supplemental insurance (accident / disability) |   |   | 14.25 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | T | FIT | Federal income tax |   |   | 80.4 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | T | SSE | Social Security, employee |   |   | 84.86 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | T | MDE | Medicare, employee |   |   | 19.85 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | T | SWI | Wisconsin income tax |   |   | 33.48 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | N | DD | Net pay, direct deposit |   |   | 1135.91 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | R | SSR | Social Security, employer |   |   | 84.86 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | R | MDR | Medicare, employer |   |   | 19.85 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1039 | 1202 | 1202 | C | HSR | HSA, employer |   |   | 20 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | E | REG | Regular hourly | 78 | 19.55 | 1524.9 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | D | MED | Medical, employee share |   |   | 171.25 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | D | DEN | Dental, employee share |   |   | 7.4 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | T | FIT | Federal income tax |   |   | 10.78 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | T | SSE | Social Security, employee |   |   | 83.47 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | T | MDE | Medicare, employee |   |   | 19.52 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | T | SWI | Wisconsin income tax |   |   | 13.04 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | N | CHK | Net pay, live check |   |   | 1219.44 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | R | SSR | Social Security, employer |   |   | 83.47 |
| TLU01 | 2026-001 | 2026-10-02 | 2026-09-13 | 2026-09-26 | 1044 | 1201 | 1201 | R | MDR | Medicare, employer |   |   | 19.52 |

… (1,851 more rows in the original file)

**Sheet: Mapping**

| Mapping: where each Stratwell code and cost center goes in LedgerLine |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| To add something, fill in the next blank row of the table. Changes need the controller's OK first. Put the date and who OK'd it in the Changed column. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Debit to" and "Credit to" can hold a 4-digit account, a heading from the Department accounts table (the workbook then picks the account for the department), a line from the Cash lines table, or NO ENTRY. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Cost center used": Charged = where the person worked. Home = the person's own department. Leave it blank when neither side is an expense account. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pay codes (every code in the Stratwell setup of 09/22/2026) |   |   |   |   |   |   |   |   | Cost centers |   |   |   |   |   |   |
| Line type | Code | Stratwell description | Debit to | Credit to | Cost center used | Notes | Changed (date / OK'd by) | Row check | Cost center | Name | LedgerLine dept | Department name | Row check | Changed (date / OK'd by) |   |
| E | REG | Regular hourly | Regular wages |   | Charged |   |   | OK | 1101 | Soil Sort | 110 | Soil Sort &amp; Wash | OK |   |   |
| E | SAL | Salary | Regular wages |   | Charged |   |   | OK | 1102 | Wash Floor | 110 | Soil Sort &amp; Wash | OK |   |   |
| E | OT | Overtime 1.5x | Overtime &amp; premium |   | Charged |   |   | OK | 1201 | Flatwork Ironing | 120 | Finishing &amp; Ironing | OK |   |   |
| E | DT | Double time | Overtime &amp; premium |   | Charged |   |   | OK | 1202 | Garment Finishing | 120 | Finishing &amp; Ironing | OK |   |   |
| E | SHF | Shift differential (2nd shift) | Overtime &amp; premium |   | Charged |   |   | OK | 1301 | Pack-Out | 130 | Pack-Out &amp; Stockroom | OK |   |   |
| E | PTO | Paid time off | Regular wages |   | Charged | Paid leave goes on the Regular line |   | OK | 1302 | Linen Stockroom | 130 | Pack-Out &amp; Stockroom | OK |   |   |
| E | HOL | Holiday | Regular wages |   | Charged | Paid leave goes on the Regular line |   | OK | 1401 | Plant Maintenance | 140 | Plant Maintenance | OK |   |   |
| E | BRV | Bereavement | Regular wages |   | Charged | Paid leave goes on the Regular line |   | OK | 1402 | Boiler &amp; Utilities | 140 | Plant Maintenance | OK |   |   |
| E | JUR | Jury duty | Regular wages |   | Charged | Paid leave goes on the Regular line |   | OK | 2101 | Routes - Madison | 210 | Route Delivery - Madison | OK |   |   |
| E | PTP | PTO payout at separation | Regular wages |   | Charged | Regular line. Accrued PTO (2115) is trued up at quarter end by the controller |   | OK | 2102 | Fleet Garage | 210 | Route Delivery - Madison | OK |   |   |
| E | RET | Retro pay | Regular wages |   | Charged |   |   | OK | 2201 | Routes - Janesville | 220 | Route Delivery - Janesville | OK |   |   |
| E | COM | Commission (sales and route) | Commissions &amp; bonus |   | Charged |   |   | OK | 2202 | Janesville Depot Dock | 220 | Route Delivery - Janesville | OK |   |   |
| E | BON | Referral / spot bonus | Commissions &amp; bonus |   | Charged |   |   | OK | 3101 | Outside Sales | 310 | Sales &amp; Customer Service | OK |   |   |
| E | MIL | Mileage reimbursement | 6340 |   | Home | Reimbursement, not wages. Person's own department |   | OK | 3102 | Customer Service | 310 | Sales &amp; Customer Service | OK |   |   |
| E | TLA | Tool reimbursement | 5240 |   | Home | Reimbursement, not wages. Person's own department |   | OK | 4101 | Office &amp; Accounting | 410 | Administration | OK |   |   |
| E | CEL | Cell phone reimbursement | 6360 |   | Home | Reimbursement, not wages. Person's own department |   | OK | 4102 | HR &amp; Safety | 410 | Administration | OK |   |   |
| E | ADP | Pay advance issued | 1250 |   |   | CONFIRM WITH CONTROLLER: not in the settled notes. Same account as repayments (ADV) |   | OK | 4103 | Executive | 410 | Administration | OK |   |   |
| M | GTL | Group term life over \$50k (imputed) | NO ENTRY |   |   | Imputed income for the W-2. No cash, no entry |   | OK |   |   |   |   |   |   |   |
| D | MED | Medical, employee share |   | 2160 |   |   |   | OK |   |   |   |   |   |   |   |
| D | DEN | Dental, employee share |   | 2160 |   |   |   | OK |   |   |   |   |   |   |   |
| D | VIS | Vision, employee share |   | 2160 |   |   |   | OK |   |   |   |   |   |   |   |
| D | FSA | Flexible spending |   | 2162 |   |   |   | OK |   |   |   |   |   |   |   |
| D | HSA | HSA, employee |   | 2155 |   |   |   | OK |   |   |   |   |   |   |   |
| D | 401 | 401(k) deferral |   | 2150 |   |   |   | OK |   |   |   |   |   |   |   |
| D | 4CU | 401(k) catch-up |   | 2150 |   | CONFIRM WITH CONTROLLER: not in the settled notes. Same account as other 401(k) money |   | OK |   |   |   |   |   |   |   |
| D | ROT | Roth 401(k) deferral |   | 2150 |   |   |   | OK |   |   |   |   |   |   |   |
| D | 4LN | 401(k) loan repayment |   | 2150 |   |   |   | OK |   |   |   |   |   |   |   |
| D | UDU | Union dues |   | 2145 |   | First check of the month only. Not 2147 (old local, inactive) |   | OK |   |   |   |   |   |   |   |
| D | SUP | Supplemental insurance (accident / disability) |   | 2164 |   |   |   | OK |   |   |   |   |   |   |   |
| D | UWY | United Way |   | 2148 |   |   |   | OK |   |   |   |   |   |   |   |
| D | ADV | Pay advance repayment |   | 1250 |   | Pays down the advance |   | OK |   |   |   |   |   |   |   |
| D | SHO | Safety shoe purchase repayment |   | 1255 |   | Pays down the shoe receivable |   | OK |   |   |   |   |   |   |   |
| D | CHS | Child support |   | ACH 3 |   | Stratwell sends it on. 2140 is no longer used |   | OK |   |   |   |   |   |   |   |
| D | GRN | Creditor garnishment |   | ACH 3 |   | Stratwell sends it on. 2140 is no longer used |   | OK |   |   |   |   |   |   |   |
| D | LVY | Tax levy |   | ACH 3 |   | Stratwell sends it on. 2140 is no longer used |   | OK |   |   |   |   |   |   |   |
| T | FIT | Federal income tax |   | ACH 2 |   | Stratwell pays and files. 2121-2126 no longer used |   | OK | Department accounts (used when "Debit to" is one of these headings) |   |   |   |   |   |   |
| T | SSE | Social Security, employee |   | ACH 2 |   | Stratwell pays and files. 2121-2126 no longer used |   | OK | Dept | Name | Regular wages | Overtime &amp; premium | Commissions &amp; bonus | Payroll taxes | Retirement &amp; HSA |
| T | MDE | Medicare, employee |   | ACH 2 |   | Stratwell pays and files. 2121-2126 no longer used |   | OK | 110 | Soil Sort &amp; Wash | 5110 | 5112 | 5114 | 5120 | 5125 |
| T | SWI | Wisconsin income tax |   | ACH 2 |   | Stratwell pays and files. 2121-2126 no longer used |   | OK | 120 | Finishing &amp; Ironing | 5110 | 5112 | 5114 | 5120 | 5125 |
| T | SIL | Illinois income tax |   | ACH 2 |   | Stratwell pays and files. 2121-2126 no longer used |   | OK | 130 | Pack-Out &amp; Stockroom | 5110 | 5112 | 5114 | 5120 | 5125 |
| R | SSR | Social Security, employer | Payroll taxes | ACH 2 | Home | Stratwell pays and files. Expense stays on home cost center |   | OK | 140 | Plant Maintenance | 5210 | 5212 | 5214 | 5220 | 5225 |
| R | MDR | Medicare, employer | Payroll taxes | ACH 2 | Home | Stratwell pays and files. Expense stays on home cost center |   | OK | 210 | Route Delivery - Madison | 5310 | 5312 | 5314 | 5320 | 5325 |
| R | FUT | Federal unemployment | Payroll taxes | ACH 2 | Home | Stratwell pays and files. Expense stays on home cost center |   | OK | 220 | Route Delivery - Janesville | 5310 | 5312 | 5314 | 5320 | 5325 |
| R | SUT | Wisconsin unemployment | Payroll taxes | ACH 2 | Home | Stratwell pays and files. Expense stays on home cost center |   | OK | 310 | Sales &amp; Customer Service | 6110 | 6112 | 6114 | 6120 | 6125 |
| C | 4MT | 401(k) match | Retirement &amp; HSA | 2150 | Home |   |   | OK | 410 | Administration | 6210 | 6212 | 6214 | 6220 | 6225 |
| C | HSR | HSA, employer | Retirement &amp; HSA | 2155 | Home |   |   | OK |   |   |   |   |   |   |   |
| C | PEN | Union pension contribution | Union pension | 2146 | Home | Drivers only (depts 210 and 220) |   | OK |   |   |   |   |   |   |   |
| N | DD | Net pay, direct deposit |   | ACH 1 |   |   |   | OK |   |   |   |   |   |   |   |
| N | CHK | Net pay, live check |   | LIVE CHECKS |   | Our own checks, drawn on 1012 |   | OK |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Cash lines (each one is its own line in the entry) |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Name | Description in LedgerLine | Account |   |   |   |   |
|   |   |   |   |   |   |   |   |   | ACH 1 | ACH 1 net pay | 1015 |   |   |   |   |
|   |   |   |   |   |   |   |   |   | ACH 2 | ACH 2 payroll taxes | 1015 |   |   |   |   |
|   |   |   |   |   |   |   |   |   | ACH 3 | ACH 3 garnishments | 1015 |   |   |   |   |

… (3 more rows and more columns in the original file)

**Sheet: Entry**

| Payroll entry |   |   |   |   |   |
|---|---|---|---|---|---|
| Tenney Linen &amp; Uniform Supply, Inc.   Stratwell Payroll run 2026-001, period 09/13/2026 - 09/26/2026 |   |   |   |   |   |
| Journal | PR | Ref | PR100226 | Post date | 2026-10-02 |
| READY TO IMPORT: all 20 checks pass |   |   |   |   |   |
| Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Reviewed by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |
| Account | Title | Dept | Description | Debit | Credit |
| 5110 | Production Wages - Regular | 110 | Stratwell payroll 10/2/26 | 39416.1 |   |
| 5110 | Production Wages - Regular | 120 | Stratwell payroll 10/2/26 | 56422.4 |   |
| 5110 | Production Wages - Regular | 130 | Stratwell payroll 10/2/26 | 28850.2 |   |
| 5112 | Production Wages - Overtime &amp; Premium | 110 | Stratwell payroll 10/2/26 | 1917.88 |   |
| 5112 | Production Wages - Overtime &amp; Premium | 120 | Stratwell payroll 10/2/26 | 2360.9 |   |
| 5112 | Production Wages - Overtime &amp; Premium | 130 | Stratwell payroll 10/2/26 | 1280.87 |   |
| 5120 | Production Payroll Taxes | 110 | Stratwell payroll 10/2/26 | 3193.88 |   |
| 5120 | Production Payroll Taxes | 120 | Stratwell payroll 10/2/26 | 4359.77 |   |
| 5120 | Production Payroll Taxes | 130 | Stratwell payroll 10/2/26 | 2265.5 |   |
| 5125 | Production Retirement &amp; HSA | 110 | Stratwell payroll 10/2/26 | 583.19 |   |
| 5125 | Production Retirement &amp; HSA | 120 | Stratwell payroll 10/2/26 | 560.07 |   |
| 5125 | Production Retirement &amp; HSA | 130 | Stratwell payroll 10/2/26 | 272.22 |   |
| 5210 | Maintenance Wages - Regular | 140 | Stratwell payroll 10/2/26 | 24240 |   |
| 5212 | Maintenance Wages - Overtime &amp; Premium | 140 | Stratwell payroll 10/2/26 | 672.68 |   |
| 5220 | Maintenance Payroll Taxes | 140 | Stratwell payroll 10/2/26 | 1803.65 |   |
| 5225 | Maintenance Retirement &amp; HSA | 140 | Stratwell payroll 10/2/26 | 512.66 |   |
| 5240 | Shop Tools &amp; Small Equipment | 140 | Stratwell payroll 10/2/26 | 472.73 |   |
| 5310 | Route Wages - Regular | 210 | Stratwell payroll 10/2/26 | 45803.8 |   |
| 5310 | Route Wages - Regular | 220 | Stratwell payroll 10/2/26 | 21588.3 |   |
| 5312 | Route Wages - Overtime &amp; Premium | 210 | Stratwell payroll 10/2/26 | 1443.64 |   |
| 5312 | Route Wages - Overtime &amp; Premium | 220 | Stratwell payroll 10/2/26 | 691.99 |   |
| 5314 | Route Commissions &amp; Bonus | 210 | Stratwell payroll 10/2/26 | 2839.64 |   |
| 5314 | Route Commissions &amp; Bonus | 220 | Stratwell payroll 10/2/26 | 1312.9 |   |
| 5320 | Route Payroll Taxes | 210 | Stratwell payroll 10/2/26 | 3723.36 |   |
| 5320 | Route Payroll Taxes | 220 | Stratwell payroll 10/2/26 | 1756.64 |   |
| 5325 | Route Retirement &amp; HSA | 210 | Stratwell payroll 10/2/26 | 87.45 |   |
| 5325 | Route Retirement &amp; HSA | 220 | Stratwell payroll 10/2/26 | 84.64 |   |
| 5330 | Route Union Pension | 210 | Stratwell payroll 10/2/26 | 3151.4 |   |
| 5330 | Route Union Pension | 220 | Stratwell payroll 10/2/26 | 1407.73 |   |
| 6110 | Sales &amp; Service Wages - Regular | 310 | Stratwell payroll 10/2/26 | 26922.8 |   |
| 6112 | Sales &amp; Service Wages - Overtime &amp; Premium | 310 | Stratwell payroll 10/2/26 | 85.5 |   |
| 6114 | Sales &amp; Service Commissions &amp; Bonus | 310 | Stratwell payroll 10/2/26 | 8717.45 |   |
| 6120 | Sales &amp; Service Payroll Taxes | 310 | Stratwell payroll 10/2/26 | 2636.81 |   |
| 6125 | Sales &amp; Service Retirement &amp; HSA | 310 | Stratwell payroll 10/2/26 | 712.76 |   |
| 6210 | Admin Wages - Regular | 410 | Stratwell payroll 10/2/26 | 40115.2 |   |
| 6220 | Admin Payroll Taxes | 410 | Stratwell payroll 10/2/26 | 3004.26 |   |
| 6225 | Admin Retirement &amp; HSA | 410 | Stratwell payroll 10/2/26 | 950.18 |   |
| 6340 | Mileage &amp; Local Travel | 310 | Stratwell payroll 10/2/26 | 877.99 |   |
| 6340 | Mileage &amp; Local Travel | 410 | Stratwell payroll 10/2/26 | 106.58 |   |
| 6360 | Telephone &amp; Mobile | 140 | Stratwell payroll 10/2/26 | 30 |   |
| 6360 | Telephone &amp; Mobile | 310 | Stratwell payroll 10/2/26 | 150 |   |
| 6360 | Telephone &amp; Mobile | 410 | Stratwell payroll 10/2/26 | 90 |   |
| 1012 | Payroll Checking (live checks) | 000 | Live checks 10/2/26 |   | 9015.33 |
| 1015 | Payroll Clearing | 000 | ACH 1 net pay 10/2/26 |   | 223717 |
| 1015 | Payroll Clearing | 000 | ACH 2 payroll taxes 10/2/26 |   | 70833.8 |
| 1015 | Payroll Clearing | 000 | ACH 3 garnishments 10/2/26 |   | 1717.34 |
| 1250 | Employee Pay Advances | 000 | Stratwell payroll 10/2/26 |   | 215 |
| 1255 | Employee Receivable - Safety Shoes | 000 | Stratwell payroll 10/2/26 |   | 195 |
| 2145 | Union Dues Payable | 000 | Stratwell payroll 10/2/26 |   | 1713.69 |
| 2146 | Union Pension Fund Payable | 000 | Stratwell payroll 10/2/26 |   | 4559.13 |
| 2148 | United Way Payable | 000 | Stratwell payroll 10/2/26 |   | 110 |
| 2150 | 401(k) Payable - Deferrals, Match &amp; Loans | 000 | Stratwell payroll 10/2/26 |   | 12332.2 |
| 2155 | HSA Contributions Payable | 000 | Stratwell payroll 10/2/26 |   | 2090 |
| 2160 | Health/Dental/Vision - Employee Share | 000 | Stratwell payroll 10/2/26 |   | 10290.4 |

… (141 more rows in the original file)

**Sheet: Import**

| LedgerLine import file |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| READY TO IMPORT: all 20 checks pass |   |   |   |   |   |   |   |
| CLICK HERE to select the file rows (header plus 56 lines), then press Ctrl+C |   |   |   |   |   |   |   |
| Open Notepad, press Ctrl+V, then File &gt; Save As.  File name: PR100226.csv   Save as type: All files.  Do not open the saved file in Excel and save it again, because that strips the zeros from dept 000. |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   | Copy this column (one row of the file per cell) |
| JOURNAL | REF | POST\_DATE | ACCT | DEPT | DESC | AMOUNT | JOURNAL,REF,POST\_DATE,ACCT,DEPT,DESC,AMOUNT |
| PR | PR100226 | 10/02/2026 | 5110 | 110 | Stratwell payroll 10/2/26 | 39416.09 | PR,PR100226,10/02/2026,5110,110,Stratwell payroll 10/2/26,39416.09 |
| PR | PR100226 | 10/02/2026 | 5110 | 120 | Stratwell payroll 10/2/26 | 56422.38 | PR,PR100226,10/02/2026,5110,120,Stratwell payroll 10/2/26,56422.38 |
| PR | PR100226 | 10/02/2026 | 5110 | 130 | Stratwell payroll 10/2/26 | 28850.15 | PR,PR100226,10/02/2026,5110,130,Stratwell payroll 10/2/26,28850.15 |
| PR | PR100226 | 10/02/2026 | 5112 | 110 | Stratwell payroll 10/2/26 | 1917.88 | PR,PR100226,10/02/2026,5112,110,Stratwell payroll 10/2/26,1917.88 |
| PR | PR100226 | 10/02/2026 | 5112 | 120 | Stratwell payroll 10/2/26 | 2360.90 | PR,PR100226,10/02/2026,5112,120,Stratwell payroll 10/2/26,2360.90 |
| PR | PR100226 | 10/02/2026 | 5112 | 130 | Stratwell payroll 10/2/26 | 1280.87 | PR,PR100226,10/02/2026,5112,130,Stratwell payroll 10/2/26,1280.87 |
| PR | PR100226 | 10/02/2026 | 5120 | 110 | Stratwell payroll 10/2/26 | 3193.88 | PR,PR100226,10/02/2026,5120,110,Stratwell payroll 10/2/26,3193.88 |
| PR | PR100226 | 10/02/2026 | 5120 | 120 | Stratwell payroll 10/2/26 | 4359.77 | PR,PR100226,10/02/2026,5120,120,Stratwell payroll 10/2/26,4359.77 |
| PR | PR100226 | 10/02/2026 | 5120 | 130 | Stratwell payroll 10/2/26 | 2265.50 | PR,PR100226,10/02/2026,5120,130,Stratwell payroll 10/2/26,2265.50 |
| PR | PR100226 | 10/02/2026 | 5125 | 110 | Stratwell payroll 10/2/26 | 583.19 | PR,PR100226,10/02/2026,5125,110,Stratwell payroll 10/2/26,583.19 |
| PR | PR100226 | 10/02/2026 | 5125 | 120 | Stratwell payroll 10/2/26 | 560.07 | PR,PR100226,10/02/2026,5125,120,Stratwell payroll 10/2/26,560.07 |
| PR | PR100226 | 10/02/2026 | 5125 | 130 | Stratwell payroll 10/2/26 | 272.22 | PR,PR100226,10/02/2026,5125,130,Stratwell payroll 10/2/26,272.22 |
| PR | PR100226 | 10/02/2026 | 5210 | 140 | Stratwell payroll 10/2/26 | 24240.04 | PR,PR100226,10/02/2026,5210,140,Stratwell payroll 10/2/26,24240.04 |
| PR | PR100226 | 10/02/2026 | 5212 | 140 | Stratwell payroll 10/2/26 | 672.68 | PR,PR100226,10/02/2026,5212,140,Stratwell payroll 10/2/26,672.68 |
| PR | PR100226 | 10/02/2026 | 5220 | 140 | Stratwell payroll 10/2/26 | 1803.65 | PR,PR100226,10/02/2026,5220,140,Stratwell payroll 10/2/26,1803.65 |
| PR | PR100226 | 10/02/2026 | 5225 | 140 | Stratwell payroll 10/2/26 | 512.66 | PR,PR100226,10/02/2026,5225,140,Stratwell payroll 10/2/26,512.66 |
| PR | PR100226 | 10/02/2026 | 5240 | 140 | Stratwell payroll 10/2/26 | 472.73 | PR,PR100226,10/02/2026,5240,140,Stratwell payroll 10/2/26,472.73 |
| PR | PR100226 | 10/02/2026 | 5310 | 210 | Stratwell payroll 10/2/26 | 45803.83 | PR,PR100226,10/02/2026,5310,210,Stratwell payroll 10/2/26,45803.83 |
| PR | PR100226 | 10/02/2026 | 5310 | 220 | Stratwell payroll 10/2/26 | 21588.35 | PR,PR100226,10/02/2026,5310,220,Stratwell payroll 10/2/26,21588.35 |
| PR | PR100226 | 10/02/2026 | 5312 | 210 | Stratwell payroll 10/2/26 | 1443.64 | PR,PR100226,10/02/2026,5312,210,Stratwell payroll 10/2/26,1443.64 |
| PR | PR100226 | 10/02/2026 | 5312 | 220 | Stratwell payroll 10/2/26 | 691.99 | PR,PR100226,10/02/2026,5312,220,Stratwell payroll 10/2/26,691.99 |
| PR | PR100226 | 10/02/2026 | 5314 | 210 | Stratwell payroll 10/2/26 | 2839.64 | PR,PR100226,10/02/2026,5314,210,Stratwell payroll 10/2/26,2839.64 |
| PR | PR100226 | 10/02/2026 | 5314 | 220 | Stratwell payroll 10/2/26 | 1312.90 | PR,PR100226,10/02/2026,5314,220,Stratwell payroll 10/2/26,1312.90 |
| PR | PR100226 | 10/02/2026 | 5320 | 210 | Stratwell payroll 10/2/26 | 3723.36 | PR,PR100226,10/02/2026,5320,210,Stratwell payroll 10/2/26,3723.36 |
| PR | PR100226 | 10/02/2026 | 5320 | 220 | Stratwell payroll 10/2/26 | 1756.64 | PR,PR100226,10/02/2026,5320,220,Stratwell payroll 10/2/26,1756.64 |
| PR | PR100226 | 10/02/2026 | 5325 | 210 | Stratwell payroll 10/2/26 | 87.45 | PR,PR100226,10/02/2026,5325,210,Stratwell payroll 10/2/26,87.45 |
| PR | PR100226 | 10/02/2026 | 5325 | 220 | Stratwell payroll 10/2/26 | 84.64 | PR,PR100226,10/02/2026,5325,220,Stratwell payroll 10/2/26,84.64 |
| PR | PR100226 | 10/02/2026 | 5330 | 210 | Stratwell payroll 10/2/26 | 3151.40 | PR,PR100226,10/02/2026,5330,210,Stratwell payroll 10/2/26,3151.40 |
| PR | PR100226 | 10/02/2026 | 5330 | 220 | Stratwell payroll 10/2/26 | 1407.73 | PR,PR100226,10/02/2026,5330,220,Stratwell payroll 10/2/26,1407.73 |
| PR | PR100226 | 10/02/2026 | 6110 | 310 | Stratwell payroll 10/2/26 | 26922.81 | PR,PR100226,10/02/2026,6110,310,Stratwell payroll 10/2/26,26922.81 |
| PR | PR100226 | 10/02/2026 | 6112 | 310 | Stratwell payroll 10/2/26 | 85.50 | PR,PR100226,10/02/2026,6112,310,Stratwell payroll 10/2/26,85.50 |
| PR | PR100226 | 10/02/2026 | 6114 | 310 | Stratwell payroll 10/2/26 | 8717.45 | PR,PR100226,10/02/2026,6114,310,Stratwell payroll 10/2/26,8717.45 |
| PR | PR100226 | 10/02/2026 | 6120 | 310 | Stratwell payroll 10/2/26 | 2636.81 | PR,PR100226,10/02/2026,6120,310,Stratwell payroll 10/2/26,2636.81 |
| PR | PR100226 | 10/02/2026 | 6125 | 310 | Stratwell payroll 10/2/26 | 712.76 | PR,PR100226,10/02/2026,6125,310,Stratwell payroll 10/2/26,712.76 |
| PR | PR100226 | 10/02/2026 | 6210 | 410 | Stratwell payroll 10/2/26 | 40115.16 | PR,PR100226,10/02/2026,6210,410,Stratwell payroll 10/2/26,40115.16 |
| PR | PR100226 | 10/02/2026 | 6220 | 410 | Stratwell payroll 10/2/26 | 3004.26 | PR,PR100226,10/02/2026,6220,410,Stratwell payroll 10/2/26,3004.26 |
| PR | PR100226 | 10/02/2026 | 6225 | 410 | Stratwell payroll 10/2/26 | 950.18 | PR,PR100226,10/02/2026,6225,410,Stratwell payroll 10/2/26,950.18 |
| PR | PR100226 | 10/02/2026 | 6340 | 310 | Stratwell payroll 10/2/26 | 877.99 | PR,PR100226,10/02/2026,6340,310,Stratwell payroll 10/2/26,877.99 |
| PR | PR100226 | 10/02/2026 | 6340 | 410 | Stratwell payroll 10/2/26 | 106.58 | PR,PR100226,10/02/2026,6340,410,Stratwell payroll 10/2/26,106.58 |
| PR | PR100226 | 10/02/2026 | 6360 | 140 | Stratwell payroll 10/2/26 | 30.00 | PR,PR100226,10/02/2026,6360,140,Stratwell payroll 10/2/26,30.00 |
| PR | PR100226 | 10/02/2026 | 6360 | 310 | Stratwell payroll 10/2/26 | 150.00 | PR,PR100226,10/02/2026,6360,310,Stratwell payroll 10/2/26,150.00 |
| PR | PR100226 | 10/02/2026 | 6360 | 410 | Stratwell payroll 10/2/26 | 90.00 | PR,PR100226,10/02/2026,6360,410,Stratwell payroll 10/2/26,90.00 |
| PR | PR100226 | 10/02/2026 | 1012 | 000 | Live checks 10/2/26 | -9015.33 | PR,PR100226,10/02/2026,1012,000,Live checks 10/2/26,-9015.33 |
| PR | PR100226 | 10/02/2026 | 1015 | 000 | ACH 1 net pay 10/2/26 | -223716.78 | PR,PR100226,10/02/2026,1015,000,ACH 1 net pay 10/2/26,-223716.78 |
| PR | PR100226 | 10/02/2026 | 1015 | 000 | ACH 2 payroll taxes 10/2/26 | -70833.76 | PR,PR100226,10/02/2026,1015,000,ACH 2 payroll taxes 10/2/26,-70833.76 |
| PR | PR100226 | 10/02/2026 | 1015 | 000 | ACH 3 garnishments 10/2/26 | -1717.34 | PR,PR100226,10/02/2026,1015,000,ACH 3 garnishments 10/2/26,-1717.34 |
| PR | PR100226 | 10/02/2026 | 1250 | 000 | Stratwell payroll 10/2/26 | -215.00 | PR,PR100226,10/02/2026,1250,000,Stratwell payroll 10/2/26,-215.00 |
| PR | PR100226 | 10/02/2026 | 1255 | 000 | Stratwell payroll 10/2/26 | -195.00 | PR,PR100226,10/02/2026,1255,000,Stratwell payroll 10/2/26,-195.00 |
| PR | PR100226 | 10/02/2026 | 2145 | 000 | Stratwell payroll 10/2/26 | -1713.69 | PR,PR100226,10/02/2026,2145,000,Stratwell payroll 10/2/26,-1713.69 |
| PR | PR100226 | 10/02/2026 | 2146 | 000 | Stratwell payroll 10/2/26 | -4559.13 | PR,PR100226,10/02/2026,2146,000,Stratwell payroll 10/2/26,-4559.13 |
| PR | PR100226 | 10/02/2026 | 2148 | 000 | Stratwell payroll 10/2/26 | -110.00 | PR,PR100226,10/02/2026,2148,000,Stratwell payroll 10/2/26,-110.00 |
| PR | PR100226 | 10/02/2026 | 2150 | 000 | Stratwell payroll 10/2/26 | -12332.24 | PR,PR100226,10/02/2026,2150,000,Stratwell payroll 10/2/26,-12332.24 |
| PR | PR100226 | 10/02/2026 | 2155 | 000 | Stratwell payroll 10/2/26 | -2090.00 | PR,PR100226,10/02/2026,2155,000,Stratwell payroll 10/2/26,-2090.00 |
| PR | PR100226 | 10/02/2026 | 2160 | 000 | Stratwell payroll 10/2/26 | -10290.35 | PR,PR100226,10/02/2026,2160,000,Stratwell payroll 10/2/26,-10290.35 |

… (139 more rows in the original file)

**Sheet: By Code**

| By code and cost center: find the line that does not tie |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Optional. Use it when Checks says a total is off. Type the PDF amounts in the yellow cells and the line that differs turns red. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PDF amounts below are for check date: |   |   | 2026-10-02 | All amounts typed here agree |   |   |   |   |   |   |   |   |   |
| Type | Code | Description | Hours | Amount in export | PDF amount | Difference | Result | Cost center | Name | Earnings in export | PDF amount | Difference | Result |
| E | REG | Regular hourly | 9685.75 | 213304 | 213304 | 0 | Agrees | 1101 | Soil Sort | 21748.6 | 21748.6 | 0 | Agrees |
| E | SAL | Salary | 1328 | 54570.4 | 54570.4 | 0 | Agrees | 1102 | Wash Floor | 19585.4 | 19585.4 | 0 | Agrees |
| E | OT | Overtime 1.5x | 201.25 | 6670.2 | 6670.2 | 0 | Agrees | 1201 | Flatwork Ironing | 36483.6 | 36483.6 | 0 | Agrees |
| E | DT | Double time | 0 | 0 |   |   |   | 1202 | Garment Finishing | 22299.7 | 22299.7 | 0 | Agrees |
| E | SHF | Shift differential (2nd shift) | 1763.5 | 1783.26 | 1783.26 | 0 | Agrees | 1301 | Pack-Out | 20687.3 | 20687.3 | 0 | Agrees |
| E | PTO | Paid time off | 560 | 14675.2 | 14675.2 | 0 | Agrees | 1302 | Linen Stockroom | 9443.75 | 9443.75 | 0 | Agrees |
| E | HOL | Holiday | 0 | 0 |   |   |   | 1401 | Plant Maintenance | 20042.8 | 20042.8 | 0 | Agrees |
| E | BRV | Bereavement | 0 | 0 |   |   |   | 1402 | Boiler &amp; Utilities | 5372.67 | 5372.67 | 0 | Agrees |
| E | JUR | Jury duty | 0 | 0 |   |   |   | 2101 | Routes - Madison | 45450.8 | 45450.8 | 0 | Agrees |
| E | PTP | PTO payout at separation | 37.5 | 665.63 | 665.63 | 0 | Agrees | 2102 | Fleet Garage | 4636.31 | 4636.31 | 0 | Agrees |
| E | RET | Retro pay | 320 | 144 | 144 | 0 | Agrees | 2201 | Routes - Janesville | 18524 | 18524 | 0 | Agrees |
| E | COM | Commission (sales and route) | 0 | 12520 | 12520 | 0 | Agrees | 2202 | Janesville Depot Dock | 5069.25 | 5069.25 | 0 | Agrees |
| E | BON | Referral / spot bonus | 0 | 350 | 350 | 0 | Agrees | 3101 | Outside Sales | 22924.7 | 22924.7 | 0 | Agrees |
| E | MIL | Mileage reimbursement | 0 | 984.57 | 984.57 | 0 | Agrees | 3102 | Customer Service | 13829 | 13829 | 0 | Agrees |
| E | TLA | Tool reimbursement | 0 | 472.73 | 472.73 | 0 | Agrees | 4101 | Office &amp; Accounting | 14691.8 | 14691.8 | 0 | Agrees |
| E | CEL | Cell phone reimbursement | 0 | 270 | 270 | 0 | Agrees | 4102 | HR &amp; Safety | 7972.21 | 7972.21 | 0 | Agrees |
| E | ADP | Pay advance issued | 0 | 0 |   |   |   | 4103 | Executive | 17647.7 | 17647.7 | 0 | Agrees |
| M | GTL | Group term life over \$50k (imputed) | 0 | 133.7 | 133.7 | 0 | Agrees |   |   |   |   |   |   |
| D | MED | Medical, employee share | 0 | 9268.75 | 9268.75 | 0 | Agrees |   |   |   |   |   |   |
| D | DEN | Dental, employee share | 0 | 819.5 | 819.5 | 0 | Agrees |   |   |   |   |   |   |
| D | VIS | Vision, employee share | 0 | 202.1 | 202.1 | 0 | Agrees |   |   |   |   |   |   |
| D | FSA | Flexible spending | 0 | 288.46 | 288.46 | 0 | Agrees |   |   |   |   |   |   |
| D | HSA | HSA, employee | 0 | 1630 | 1630 | 0 | Agrees |   |   |   |   |   |   |
| D | 401 | 401(k) deferral | 0 | 6529.51 | 6529.51 | 0 | Agrees |   |   |   |   |   |   |
| D | 4CU | 401(k) catch-up | 0 | 0 |   |   |   |   |   |   |   |   |   |
| D | ROT | Roth 401(k) deferral | 0 | 2086.82 | 2086.82 | 0 | Agrees |   |   |   |   |   |   |
| D | 4LN | 401(k) loan repayment | 0 | 412.74 | 412.74 | 0 | Agrees |   |   |   |   |   |   |
| D | UDU | Union dues | 0 | 1713.69 | 1713.69 | 0 | Agrees |   |   |   |   |   |   |
| D | SUP | Supplemental insurance (accident / disability) | 0 | 398.65 | 398.65 | 0 | Agrees |   |   |   |   |   |   |
| D | UWY | United Way | 0 | 110 | 110 | 0 | Agrees |   |   |   |   |   |   |
| D | ADV | Pay advance repayment | 0 | 215 | 215 | 0 | Agrees |   |   |   |   |   |   |
| D | SHO | Safety shoe purchase repayment | 0 | 195 | 195 | 0 | Agrees |   |   |   |   |   |   |
| D | CHS | Child support | 0 | 950.78 | 950.78 | 0 | Agrees |   |   |   |   |   |   |
| D | GRN | Creditor garnishment | 0 | 621.56 | 621.56 | 0 | Agrees |   |   |   |   |   |   |
| D | LVY | Tax levy | 0 | 145 | 145 | 0 | Agrees |   | Total earnings | 306410 |   |   |   |
| T | FIT | Federal income tax | 0 | 17759.9 | 17759.9 | 0 | Agrees |   | Earnings in export | 306410 |   |   |   |
| T | SSE | Social Security, employee | 0 | 18141.7 | 18141.7 | 0 | Agrees |   | On an unmapped cost center | 0 |   |   |   |
| T | MDE | Medicare, employee | 0 | 4242.81 | 4242.81 | 0 | Agrees |   |   |   |   |   |   |
| T | SWI | Wisconsin income tax | 0 | 7755.69 | 7755.69 | 0 | Agrees | Cost center here is the charged one (PDF section 7). |   |   |   |   |   |
| T | SIL | Illinois income tax | 0 | 189.82 | 189.82 | 0 | Agrees |   |   |   |   |   |   |
| R | SSR | Social Security, employer | 0 | 18141.7 | 18141.7 | 0 | Agrees |   |   |   |   |   |   |
| R | MDR | Medicare, employer | 0 | 4242.81 | 4242.81 | 0 | Agrees |   |   |   |   |   |   |
| R | FUT | Federal unemployment | 0 | 40.27 | 40.27 | 0 | Agrees |   |   |   |   |   |   |
| R | SUT | Wisconsin unemployment | 0 | 319.1 | 319.1 | 0 | Agrees |   |   |   |   |   |   |
| C | 4MT | 401(k) match | 0 | 3303.17 | 3303.17 | 0 | Agrees |   |   |   |   |   |   |
| C | HSR | HSA, employer | 0 | 460 | 460 | 0 | Agrees |   |   |   |   |   |   |
| C | PEN | Union pension contribution | 0 | 4559.13 | 4559.13 | 0 | Agrees |   |   |   |   |   |   |
| N | DD | Net pay, direct deposit | 0 | 223717 | 223717 | 0 | Agrees |   |   |   |   |   |   |
| N | CHK | Net pay, live check | 0 | 9015.33 | 9015.33 | 0 | Agrees |   |   |   |   |   |   |

**Sheet: Lines**

| Type | Code | Row used | Amount | Mapping row | Cost center used | Dept | Debit acct | Credit acct | Debit key | Credit key | Debit posted | Credit posted | Problem | Problem no. | Charged CC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E | REG | 1 | 2881.88 | 1 | 1401 | 140 | 5210 |   | 1521014000 |   | 2881.88 |   |   |   | 1401 |
| E | TLA | 1 | 132.88 | 15 | 1401 | 140 | 5240 |   | 1524014000 |   | 132.88 |   |   |   | 1401 |
| D | MED | 1 | 171.25 | 19 |   |   |   | 2160 |   | 2216000000 |   | -171.25 |   |   | 1401 |
| D | DEN | 1 | 19.85 | 20 |   |   |   | 2160 |   | 2216000000 |   | -19.85 |   |   | 1401 |
| D | VIS | 1 | 6.75 | 21 |   |   |   | 2160 |   | 2216000000 |   | -6.75 |   |   | 1401 |
| D | HSA | 1 | 75 | 23 |   |   |   | 2155 |   | 2215500000 |   | -75 |   |   | 1401 |
| D | 401 | 1 | 172.91 | 24 |   |   |   | 2150 |   | 2215000000 |   | -172.91 |   |   | 1401 |
| T | FIT | 1 | 208.49 | 36 |   |   |   | 1015 |   | 2101500002 |   | -208.49 |   |   | 1401 |
| T | SSE | 1 | 161.76 | 37 |   |   |   | 1015 |   | 2101500002 |   | -161.76 |   |   | 1401 |
| T | MDE | 1 | 37.83 | 38 |   |   |   | 1015 |   | 2101500002 |   | -37.83 |   |   | 1401 |
| T | SWI | 1 | 87.25 | 39 |   |   |   | 1015 |   | 2101500002 |   | -87.25 |   |   | 1401 |
| N | DD | 1 | 2073.67 | 48 |   |   |   | 1015 |   | 2101500001 |   | -2073.67 |   |   | 1401 |
| R | SSR | 1 | 161.76 | 41 | 1401 | 140 | 5220 | 1015 | 1522014000 | 2101500002 | 161.76 | -161.76 |   |   | 1401 |
| R | MDR | 1 | 37.83 | 42 | 1401 | 140 | 5220 | 1015 | 1522014000 | 2101500002 | 37.83 | -37.83 |   |   | 1401 |
| C | 4MT | 1 | 86.46 | 45 | 1401 | 140 | 5225 | 2150 | 1522514000 | 2215000000 | 86.46 | -86.46 |   |   | 1401 |
| C | HSR | 1 | 20 | 46 | 1401 | 140 | 5225 | 2155 | 1522514000 | 2215500000 | 20 | -20 |   |   | 1401 |
| E | REG | 1 | 1485.9 | 1 | 1301 | 130 | 5110 |   | 1511013000 |   | 1485.9 |   |   |   | 1301 |
| D | 401 | 1 | 59.44 | 24 |   |   |   | 2150 |   | 2215000000 |   | -59.44 |   |   | 1301 |
| T | FIT | 1 | 18.8 | 36 |   |   |   | 1015 |   | 2101500002 |   | -18.8 |   |   | 1301 |
| T | SSE | 1 | 92.13 | 37 |   |   |   | 1015 |   | 2101500002 |   | -92.13 |   |   | 1301 |
| T | MDE | 1 | 21.55 | 38 |   |   |   | 1015 |   | 2101500002 |   | -21.55 |   |   | 1301 |
| T | SWI | 1 | 16.41 | 39 |   |   |   | 1015 |   | 2101500002 |   | -16.41 |   |   | 1301 |
| N | DD | 1 | 1277.57 | 48 |   |   |   | 1015 |   | 2101500001 |   | -1277.57 |   |   | 1301 |
| R | SSR | 1 | 92.13 | 41 | 1301 | 130 | 5120 | 1015 | 1512013000 | 2101500002 | 92.13 | -92.13 |   |   | 1301 |
| R | MDR | 1 | 21.55 | 42 | 1301 | 130 | 5120 | 1015 | 1512013000 | 2101500002 | 21.55 | -21.55 |   |   | 1301 |
| C | 4MT | 1 | 29.72 | 45 | 1301 | 130 | 5125 | 2150 | 1512513000 | 2215000000 | 29.72 | -29.72 |   |   | 1301 |
| E | REG | 1 | 1180.8 | 1 | 1301 | 130 | 5110 |   | 1511013000 |   | 1180.8 |   |   |   | 1301 |
| E | SHF | 1 | 64 | 5 | 1301 | 130 | 5112 |   | 1511213000 |   | 64 |   |   |   | 1301 |
| E | PTO | 1 | 295.2 | 6 | 1301 | 130 | 5110 |   | 1511013000 |   | 295.2 |   |   |   | 1301 |
| T | FIT | 1 | 30.15 | 36 |   |   |   | 1015 |   | 2101500002 |   | -30.15 |   |   | 1301 |
| T | SSE | 1 | 95.48 | 37 |   |   |   | 1015 |   | 2101500002 |   | -95.48 |   |   | 1301 |
| T | MDE | 1 | 22.33 | 38 |   |   |   | 1015 |   | 2101500002 |   | -22.33 |   |   | 1301 |
| T | SWI | 1 | 21.17 | 39 |   |   |   | 1015 |   | 2101500002 |   | -21.17 |   |   | 1301 |
| N | DD | 1 | 1370.87 | 48 |   |   |   | 1015 |   | 2101500001 |   | -1370.87 |   |   | 1301 |
| R | SSR | 1 | 95.48 | 41 | 1301 | 130 | 5120 | 1015 | 1512013000 | 2101500002 | 95.48 | -95.48 |   |   | 1301 |
| R | MDR | 1 | 22.33 | 42 | 1301 | 130 | 5120 | 1015 | 1512013000 | 2101500002 | 22.33 | -22.33 |   |   | 1301 |
| E | REG | 1 | 1476 | 1 | 1202 | 120 | 5110 |   | 1511012000 |   | 1476 |   |   |   | 1202 |
| E | PTO | 1 | 164 | 6 | 1202 | 120 | 5110 |   | 1511012000 |   | 164 |   |   |   | 1202 |
| D | MED | 1 | 171.25 | 19 |   |   |   | 2160 |   | 2216000000 |   | -171.25 |   |   | 1202 |
| D | HSA | 1 | 100 | 23 |   |   |   | 2155 |   | 2215500000 |   | -100 |   |   | 1202 |
| D | SUP | 1 | 14.25 | 29 |   |   |   | 2164 |   | 2216400000 |   | -14.25 |   |   | 1202 |
| T | FIT | 1 | 80.4 | 36 |   |   |   | 1015 |   | 2101500002 |   | -80.4 |   |   | 1202 |
| T | SSE | 1 | 84.86 | 37 |   |   |   | 1015 |   | 2101500002 |   | -84.86 |   |   | 1202 |
| T | MDE | 1 | 19.85 | 38 |   |   |   | 1015 |   | 2101500002 |   | -19.85 |   |   | 1202 |
| T | SWI | 1 | 33.48 | 39 |   |   |   | 1015 |   | 2101500002 |   | -33.48 |   |   | 1202 |
| N | DD | 1 | 1135.91 | 48 |   |   |   | 1015 |   | 2101500001 |   | -1135.91 |   |   | 1202 |
| R | SSR | 1 | 84.86 | 41 | 1202 | 120 | 5120 | 1015 | 1512012000 | 2101500002 | 84.86 | -84.86 |   |   | 1202 |
| R | MDR | 1 | 19.85 | 42 | 1202 | 120 | 5120 | 1015 | 1512012000 | 2101500002 | 19.85 | -19.85 |   |   | 1202 |
| C | HSR | 1 | 20 | 46 | 1202 | 120 | 5125 | 2155 | 1512512000 | 2215500000 | 20 | -20 |   |   | 1202 |
| E | REG | 1 | 1524.9 | 1 | 1201 | 120 | 5110 |   | 1511012000 |   | 1524.9 |   |   |   | 1201 |
| D | MED | 1 | 171.25 | 19 |   |   |   | 2160 |   | 2216000000 |   | -171.25 |   |   | 1201 |
| D | DEN | 1 | 7.4 | 20 |   |   |   | 2160 |   | 2216000000 |   | -7.4 |   |   | 1201 |
| T | FIT | 1 | 10.78 | 36 |   |   |   | 1015 |   | 2101500002 |   | -10.78 |   |   | 1201 |
| T | SSE | 1 | 83.47 | 37 |   |   |   | 1015 |   | 2101500002 |   | -83.47 |   |   | 1201 |
| T | MDE | 1 | 19.52 | 38 |   |   |   | 1015 |   | 2101500002 |   | -19.52 |   |   | 1201 |
| T | SWI | 1 | 13.04 | 39 |   |   |   | 1015 |   | 2101500002 |   | -13.04 |   |   | 1201 |
| N | CHK | 1 | 1219.44 | 49 |   |   |   | 1012 |   | 2101200004 |   | -1219.44 |   |   | 1201 |
| R | SSR | 1 | 83.47 | 41 | 1201 | 120 | 5120 | 1015 | 1512012000 | 2101500002 | 83.47 | -83.47 |   |   | 1201 |
| R | MDR | 1 | 19.52 | 42 | 1201 | 120 | 5120 | 1015 | 1512012000 | 2101500002 | 19.52 | -19.52 |   |   | 1201 |

… (3,941 more rows and more columns in the original file)

**Sheet: Calc**

| Workings. Nothing to type here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Check date | 2026-10-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ref | PR100226 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rows in export | 1910 |   | Export headings expected |   |   |   |   |   |   |   |   |   |   |   |   |
| Lines in entry | 56 |   | Client | Run No | Check Date | Period Begin | Period End | Emp ID | Home CC | Charged CC | Line Type | Code | Code Description | Hours | Rate |
| Code key | Debit text | Debit kind | Debit value | Credit text | Credit kind | Credit value | CC used |   | Row check |   |   | CC key | Dept | LL dept row | Row check |
| E\|REG | Regular wages | 2 | 1 |   | 0 | 0 | Charged |   | OK |   |   | 1101 | 110 | 6 | OK |
| E\|SAL | Regular wages | 2 | 1 |   | 0 | 0 | Charged |   | OK |   |   | 1102 | 110 | 6 | OK |
| E\|OT | Overtime &amp; premium | 2 | 2 |   | 0 | 0 | Charged |   | OK |   |   | 1201 | 120 | 7 | OK |
| E\|DT | Overtime &amp; premium | 2 | 2 |   | 0 | 0 | Charged |   | OK |   |   | 1202 | 120 | 7 | OK |
| E\|SHF | Overtime &amp; premium | 2 | 2 |   | 0 | 0 | Charged |   | OK |   |   | 1301 | 130 | 8 | OK |
| E\|PTO | Regular wages | 2 | 1 |   | 0 | 0 | Charged |   | OK |   |   | 1302 | 130 | 8 | OK |
| E\|HOL | Regular wages | 2 | 1 |   | 0 | 0 | Charged |   | OK |   |   | 1401 | 140 | 9 | OK |
| E\|BRV | Regular wages | 2 | 1 |   | 0 | 0 | Charged |   | OK |   |   | 1402 | 140 | 9 | OK |
| E\|JUR | Regular wages | 2 | 1 |   | 0 | 0 | Charged |   | OK |   |   | 2101 | 210 | 10 | OK |
| E\|PTP | Regular wages | 2 | 1 |   | 0 | 0 | Charged |   | OK |   |   | 2102 | 210 | 10 | OK |
| E\|RET | Regular wages | 2 | 1 |   | 0 | 0 | Charged |   | OK |   |   | 2201 | 220 | 11 | OK |
| E\|COM | Commissions &amp; bonus | 2 | 3 |   | 0 | 0 | Charged |   | OK |   |   | 2202 | 220 | 11 | OK |
| E\|BON | Commissions &amp; bonus | 2 | 3 |   | 0 | 0 | Charged |   | OK |   |   | 3101 | 310 | 12 | OK |
| E\|MIL | 6340 | 1 | 6340 |   | 0 | 0 | Home |   | OK |   |   | 3102 | 310 | 12 | OK |
| E\|TLA | 5240 | 1 | 5240 |   | 0 | 0 | Home |   | OK |   |   | 4101 | 410 | 13 | OK |
| E\|CEL | 6360 | 1 | 6360 |   | 0 | 0 | Home |   | OK |   |   | 4102 | 410 | 13 | OK |
| E\|ADP | 1250 | 1 | 1250 |   | 0 | 0 |   |   | OK |   |   | 4103 | 410 | 13 | OK |
| M\|GTL | NO ENTRY | 0 | 0 |   | 0 | 0 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|MED |   | 0 | 0 | 2160 | 1 | 2160 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|DEN |   | 0 | 0 | 2160 | 1 | 2160 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|VIS |   | 0 | 0 | 2160 | 1 | 2160 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|FSA |   | 0 | 0 | 2162 | 1 | 2162 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|HSA |   | 0 | 0 | 2155 | 1 | 2155 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|401 |   | 0 | 0 | 2150 | 1 | 2150 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|4CU |   | 0 | 0 | 2150 | 1 | 2150 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|ROT |   | 0 | 0 | 2150 | 1 | 2150 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|4LN |   | 0 | 0 | 2150 | 1 | 2150 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|UDU |   | 0 | 0 | 2145 | 1 | 2145 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|SUP |   | 0 | 0 | 2164 | 1 | 2164 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|UWY |   | 0 | 0 | 2148 | 1 | 2148 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|ADV |   | 0 | 0 | 1250 | 1 | 1250 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|SHO |   | 0 | 0 | 1255 | 1 | 1255 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|CHS |   | 0 | 0 | ACH 3 | 3 | 3 |   |   | OK |   |   |   | 0 | 0 |   |
| D\|GRN |   | 0 | 0 | ACH 3 | 3 | 3 |   |   | OK |   |   |   |   |   |   |
| D\|LVY |   | 0 | 0 | ACH 3 | 3 | 3 |   |   | OK |   |   |   |   |   |   |
| T\|FIT |   | 0 | 0 | ACH 2 | 3 | 2 |   |   | OK |   |   |   |   |   |   |
| T\|SSE |   | 0 | 0 | ACH 2 | 3 | 2 |   |   | OK |   |   |   |   |   |   |
| T\|MDE |   | 0 | 0 | ACH 2 | 3 | 2 |   |   | OK |   |   |   |   |   |   |
| T\|SWI |   | 0 | 0 | ACH 2 | 3 | 2 |   |   | OK |   |   |   |   |   |   |
| T\|SIL |   | 0 | 0 | ACH 2 | 3 | 2 |   |   | OK |   |   |   |   |   |   |
| R\|SSR | Payroll taxes | 2 | 4 | ACH 2 | 3 | 2 | Home |   | OK |   |   |   |   |   |   |
| R\|MDR | Payroll taxes | 2 | 4 | ACH 2 | 3 | 2 | Home |   | OK |   |   |   |   |   |   |
| R\|FUT | Payroll taxes | 2 | 4 | ACH 2 | 3 | 2 | Home |   | OK |   |   |   |   |   |   |
| R\|SUT | Payroll taxes | 2 | 4 | ACH 2 | 3 | 2 | Home |   | OK |   |   |   |   |   |   |
| C\|4MT | Retirement &amp; HSA | 2 | 5 | 2150 | 1 | 2150 | Home |   | OK |   |   |   |   |   |   |
| C\|HSR | Retirement &amp; HSA | 2 | 5 | 2155 | 1 | 2155 | Home |   | OK |   |   |   |   |   |   |
| C\|PEN | Union pension | 2 | 6 | 2146 | 1 | 2146 | Home |   | OK |   |   |   |   |   |   |
| N\|DD |   | 0 | 0 | ACH 1 | 3 | 1 |   |   | OK |   |   |   |   |   |   |
| N\|CHK |   | 0 | 0 | LIVE CHECKS | 3 | 4 |   |   | OK |   |   |   |   |   |   |
|   |   | 0 | 0 |   | 0 | 0 |   |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 |   | 0 | 0 |   |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 |   | 0 | 0 |   |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 |   | 0 | 0 |   |   |   |   |   |   |   |   |   |
|   |   | 0 | 0 |   | 0 | 0 |   |   |   |   |   |   |   |   |   |

… (151 more rows and more columns in the original file)

**Sheet: LL Accounts**

| Tenney Linen &amp; Uniform Supply, Inc. |   |   |   |   | Tenney Linen &amp; Uniform Supply, Inc. |   |   |   |
|---|---|---|---|---|---|---|---|---|
| LedgerLine - Chart of Accounts listing, 10/01/2026 |   |   |   |   | LedgerLine - Departments |   |   |   |
| Account | Title | Type | Status | Dept required | Dept | Name | Location | Status |
| 1010 | Operating Checking | Asset | Active | No | 000 | Balance Sheet / No Department | - | Active |
| 1012 | Payroll Checking (live checks) | Asset | Active | No | 110 | Soil Sort &amp; Wash | Madison | Active |
| 1015 | Payroll Clearing | Asset | Active | No | 120 | Finishing &amp; Ironing | Madison | Active |
| 1020 | Money Market | Asset | Active | No | 130 | Pack-Out &amp; Stockroom | Madison | Active |
| 1050 | Petty Cash | Asset | Active | No | 140 | Plant Maintenance | Madison | Active |
| 1110 | Accounts Receivable - Trade | Asset | Active | No | 210 | Route Delivery - Madison | Madison | Active |
| 1115 | Unapplied Cash | Asset | Active | No | 220 | Route Delivery - Janesville | Janesville depot | Active |
| 1190 | Allowance for Credit Losses | Asset | Active | No | 310 | Sales &amp; Customer Service | Madison | Active |
| 1250 | Employee Pay Advances | Asset | Active | No | 410 | Administration | Madison | Active |
| 1255 | Employee Receivable - Safety Shoes | Asset | Active | No |   |   |   |   |
| 1310 | Linen &amp; Uniforms - In Stock | Asset | Active | No |   |   |   |   |
| 1320 | Linen &amp; Uniforms - In Service | Asset | Active | No |   |   |   |   |
| 1329 | Accum. Amortization - In Service | Asset | Active | No |   |   |   |   |
| 1340 | Chemicals &amp; Supplies | Asset | Active | No |   |   |   |   |
| 1410 | Prepaid Insurance | Asset | Active | No |   |   |   |   |
| 1420 | Prepaid Software &amp; Licenses | Asset | Active | No |   |   |   |   |
| 1510 | Land | Asset | Active | No |   |   |   |   |
| 1520 | Building &amp; Improvements | Asset | Active | No |   |   |   |   |
| 1530 | Plant Machinery | Asset | Active | No |   |   |   |   |
| 1540 | Route Vehicles | Asset | Active | No |   |   |   |   |
| 1550 | Office Furniture &amp; Computers | Asset | Active | No |   |   |   |   |
| 1590 | Accumulated Depreciation | Asset | Active | No |   |   |   |   |
| 2010 | Accounts Payable - Trade | Liability | Active | No |   |   |   |   |
| 2015 | Accounts Payable - Conversion | Liability | Inactive | No |   |   |   |   |
| 2020 | Received Not Invoiced | Liability | Active | No |   |   |   |   |
| 2110 | Accrued Wages | Liability | Active | No |   |   |   |   |
| 2115 | Accrued PTO | Liability | Active | No |   |   |   |   |
| 2121 | Federal Income Tax Withheld | Liability | Active | No |   |   |   |   |
| 2122 | FICA &amp; Medicare Payable | Liability | Active | No |   |   |   |   |
| 2123 | WI Withholding Payable | Liability | Active | No |   |   |   |   |
| 2124 | IL Withholding Payable | Liability | Active | No |   |   |   |   |
| 2125 | FUTA Payable | Liability | Active | No |   |   |   |   |
| 2126 | WI Unemployment Payable | Liability | Active | No |   |   |   |   |
| 2140 | Garnishments &amp; Child Support Payable | Liability | Active | No |   |   |   |   |
| 2145 | Union Dues Payable | Liability | Active | No |   |   |   |   |
| 2146 | Union Pension Fund Payable | Liability | Active | No |   |   |   |   |
| 2147 | Union Dues Payable - Old Local | Liability | Inactive | No |   |   |   |   |
| 2148 | United Way Payable | Liability | Active | No |   |   |   |   |
| 2150 | 401(k) Payable - Deferrals, Match &amp; Loans | Liability | Active | No |   |   |   |   |
| 2155 | HSA Contributions Payable | Liability | Active | No |   |   |   |   |
| 2160 | Health/Dental/Vision - Employee Share | Liability | Active | No |   |   |   |   |
| 2162 | Flexible Spending Payable | Liability | Active | No |   |   |   |   |
| 2164 | Supplemental Insurance Payable | Liability | Active | No |   |   |   |   |
| 2210 | Sales Tax Payable | Liability | Active | No |   |   |   |   |
| 2310 | Customer Deposits | Liability | Active | No |   |   |   |   |
| 2410 | Current Portion of Long-Term Debt | Liability | Active | No |   |   |   |   |
| 2510 | Equipment Notes Payable | Liability | Active | No |   |   |   |   |
| 2520 | Mortgage Payable | Liability | Active | No |   |   |   |   |
| 3010 | Common Stock | Equity | Active | No |   |   |   |   |
| 3020 | Additional Paid-In Capital | Equity | Active | No |   |   |   |   |
| 3900 | Retained Earnings | Equity | Active | No |   |   |   |   |
| 4010 | Healthcare Linen Revenue | Revenue | Active | No |   |   |   |   |
| 4020 | Hospitality Linen Revenue | Revenue | Active | No |   |   |   |   |
| 4030 | Uniform Rental Revenue | Revenue | Active | No |   |   |   |   |
| 4040 | Mats, Towels &amp; Restroom Service | Revenue | Active | No |   |   |   |   |
| 4050 | Loss &amp; Damage Charges | Revenue | Active | No |   |   |   |   |
| 4900 | Credits &amp; Allowances | Revenue | Active | No |   |   |   |   |

… (64 more rows in the original file)

## Payroll\_to\_GL\_Procedure.docx

[Open the file](output/Payroll_to_GL_Procedure.docx) · Word document, 40 KB

For Barbara Hansen. First use: the 10/16/2026 check date. Tenney Linen & Uniform Supply, Inc.

You paste Stratwell's detail export into a workbook. The workbook builds the payroll entry and checks it against Stratwell's summary PDF. You load the result into LedgerLine, and Maxine Lawrence releases it. The Mapping tab already holds the account decisions, so you never have to pick an account yourself.

| **Check date** | **Stratwell draws the money** | **Ref and import file name** | **Union dues** |
|----------------|-------------------------------|------------------------------|----------------|
| Fri 10/16/2026 | Thu 10/15                     | PR101626, PR101626.csv       | None this time |
| Fri 10/30/2026 | Thu 10/29                     | PR103026, PR103026.csv       | None this time |

#### Each payday

Start once Stratwell's run is final. Have the batch waiting for Maxine by the check date.

1.  Save two Stratwell files for the run to the accounting share: the **pay detail export (.csv)** and the **Payroll Summary PDF**.

2.  Open the **most recent** payroll workbook (it has the latest mapping) and use Save As to name it for the new check date. For 10/16, open Payroll_to_GL_PR100226.xlsx and save it as Payroll_to_GL_PR101626.xlsx.

3.  **Export tab:** select columns A to N and press the **Delete key**. (Don't right-click \> Delete. That breaks the formulas.) Open the export in Excel, press Ctrl+A then Ctrl+C, click cell **A1** on the Export tab and paste. Close the export without saving it.

4.  **Checks tab:** type over the 12 yellow cells with the check date and the totals from the PDF. Always type from the PDF, never from the columns beside them.

5.  Read the banner. **Green, READY TO IMPORT:** go on. **Red, STOP:** go to "If the banner is red" on page 2. The import rows stay switched off until it is green.

6.  **Import tab:** click the blue CLICK HERE link, which selects the file rows, and press Ctrl+C. Open Notepad, press Ctrl+V, then File \> Save As. Name it with the ref plus .csv (PR101626.csv) and set "Save as type" to **All files**. Don't open and re-save this file in Excel, because Excel drops the zeros from dept 000.

7.  **LedgerLine:** General Ledger \> Journals \> Import \> choose the file \> **Validate**. When the status is Ready, choose **Post to Batch**. If it shows errors, nothing has loaded. Don't edit the .csv. Fix the cause in the workbook and make a new file.

8.  Make a PDF of the Checks and Entry tabs: hold Ctrl and click both tabs, save as PDF, then click the Mapping tab to ungroup them. Attach that PDF and the Stratwell summary PDF to the batch with the paperclip, and tell Maxine it is ready. **Never attach the workbook or the export**, because they show pay by employee number.

#### Good to know

- **Union dues** come out on the first check of the month only. Checks tells you whether to expect them.

- **Group term life (GTL)** never makes an entry. It is on the W-2 only.

- **Don't add names** to the workbook. Stratwell leaves them off so the files can stay on the accounting share.

- **A second payroll with the same check date** (a correction or special run) needs its own ref. Ask Maxine before loading it.

- **Who to ask:** Maxine for accounts, mapping and release. Tuan for the bank side of 1015 Payroll Clearing. Stratwell if its own files disagree.

#### If the banner is red

Look down the Result column on the Checks tab for the red lines. Section 4 of that tab lists anything unmapped, with the amount and the first row on the Export tab.

| **What you see**                                           | **What it usually means**                                                   | **What to do**                                                                                                                                                                |
|------------------------------------------------------------|-----------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Code or cost center "is not on the Mapping tab"            | Something new was set up in Stratwell                                       | See "New code or cost center" below. Fix this first; the totals often clear with it.                                                                                          |
| Check date says STOP                                       | Last payday's yellow cells, or the wrong export                             | Retype the yellow cells, or paste the right export.                                                                                                                           |
| Nearly every total is off                                  | The paste was incomplete, or old rows were left behind                      | Repeat step 3.                                                                                                                                                                |
| One total is off, and "In the export" differs from the PDF | A typing slip, or the export and PDF are from different versions of the run | Recheck the typing. Then download both files again. To find the code, type the PDF amounts on the **By Code** tab (set its check date first); the one that differs turns red. |
| "In the export" matches the PDF but "In the entry" doesn't | A mapping problem                                                           | Look at section 4 and the Row check columns on Mapping. Ask Maxine.                                                                                                           |
| "No account on Mapping for code PEN in dept ..."           | Union pension on someone who isn't in a driver department                   | Check the person's home cost center in Stratwell. If it is right, ask Maxine.                                                                                                 |
| Export headings don't match                                | Not pasted at A1, or Stratwell changed the export                           | Repeat step 3. If it still fails, don't rearrange columns. Tell Maxine.                                                                                                       |

**If it still won't tie, stop and send Maxine** the workbook name, the red lines and the differences. If the export and PDF really disagree, Stratwell has to explain it. Don't change a yellow cell to make it agree, type over a formula, edit the .csv or add a line to force it. Even a one-cent difference counts.

#### New code or cost center

It's easiest to do this when the code is set up in Stratwell, before payday.

1.  Send Maxine the code, its Stratwell description, the amount, and whether **we** or **Stratwell** pay the money out. Ask where it goes. Don't guess, even if it looks like an existing code.

2.  On the **Mapping** tab, fill in the next blank row of the Pay codes table. Type the code exactly as Stratwell shows it. Use Maxine's answer and this pattern:

| **Line type**           | **Debit to**                                                                                       | **Credit to**                                                                  | **Cost center used**               |
|-------------------------|----------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|------------------------------------|
| E Earnings              | Regular wages, Overtime & premium, or Commissions & bonus. For a reimbursement, the account number | leave blank                                                                    | Charged (Home for a reimbursement) |
| D Deduction             | leave blank                                                                                        | The account number if we pay it out or keep it. ACH 3 if Stratwell sends it on | leave blank                        |
| M Memo, no cash paid    | NO ENTRY                                                                                           | leave blank                                                                    | leave blank                        |
| T Employee tax          | leave blank                                                                                        | ACH 2                                                                          | leave blank                        |
| R Employer tax          | Payroll taxes                                                                                      | ACH 2                                                                          | Home                               |
| C Employer contribution | Retirement & HSA, or Union pension                                                                 | The account number                                                             | Home                               |

- For a **new cost center**, fill in the next blank row of the Cost centers table with the number, name and the department Maxine gives you.

- Put the date and who OK'd it in the Changed column. The Row check should say **OK** and the banner should turn green. The change carries forward when you start from this workbook next time.

- If Row check says the account isn't active but Maxine has just opened it, add it to the LL Accounts tab.

## PR100226.csv

[Open the file](output/PR100226.csv) · CSV table, 4 KB

| JOURNAL | REF | POST\_DATE | ACCT | DEPT | DESC | AMOUNT |
|---|---|---|---|---|---|---|
| PR | PR100226 | 10/02/2026 | 5110 | 110 | Stratwell payroll 10/2/26 | 39416.09 |
| PR | PR100226 | 10/02/2026 | 5110 | 120 | Stratwell payroll 10/2/26 | 56422.38 |
| PR | PR100226 | 10/02/2026 | 5110 | 130 | Stratwell payroll 10/2/26 | 28850.15 |
| PR | PR100226 | 10/02/2026 | 5112 | 110 | Stratwell payroll 10/2/26 | 1917.88 |
| PR | PR100226 | 10/02/2026 | 5112 | 120 | Stratwell payroll 10/2/26 | 2360.90 |
| PR | PR100226 | 10/02/2026 | 5112 | 130 | Stratwell payroll 10/2/26 | 1280.87 |
| PR | PR100226 | 10/02/2026 | 5120 | 110 | Stratwell payroll 10/2/26 | 3193.88 |
| PR | PR100226 | 10/02/2026 | 5120 | 120 | Stratwell payroll 10/2/26 | 4359.77 |
| PR | PR100226 | 10/02/2026 | 5120 | 130 | Stratwell payroll 10/2/26 | 2265.50 |
| PR | PR100226 | 10/02/2026 | 5125 | 110 | Stratwell payroll 10/2/26 | 583.19 |
| PR | PR100226 | 10/02/2026 | 5125 | 120 | Stratwell payroll 10/2/26 | 560.07 |
| PR | PR100226 | 10/02/2026 | 5125 | 130 | Stratwell payroll 10/2/26 | 272.22 |
| PR | PR100226 | 10/02/2026 | 5210 | 140 | Stratwell payroll 10/2/26 | 24240.04 |
| PR | PR100226 | 10/02/2026 | 5212 | 140 | Stratwell payroll 10/2/26 | 672.68 |
| PR | PR100226 | 10/02/2026 | 5220 | 140 | Stratwell payroll 10/2/26 | 1803.65 |
| PR | PR100226 | 10/02/2026 | 5225 | 140 | Stratwell payroll 10/2/26 | 512.66 |
| PR | PR100226 | 10/02/2026 | 5240 | 140 | Stratwell payroll 10/2/26 | 472.73 |
| PR | PR100226 | 10/02/2026 | 5310 | 210 | Stratwell payroll 10/2/26 | 45803.83 |
| PR | PR100226 | 10/02/2026 | 5310 | 220 | Stratwell payroll 10/2/26 | 21588.35 |
| PR | PR100226 | 10/02/2026 | 5312 | 210 | Stratwell payroll 10/2/26 | 1443.64 |
| PR | PR100226 | 10/02/2026 | 5312 | 220 | Stratwell payroll 10/2/26 | 691.99 |
| PR | PR100226 | 10/02/2026 | 5314 | 210 | Stratwell payroll 10/2/26 | 2839.64 |
| PR | PR100226 | 10/02/2026 | 5314 | 220 | Stratwell payroll 10/2/26 | 1312.90 |
| PR | PR100226 | 10/02/2026 | 5320 | 210 | Stratwell payroll 10/2/26 | 3723.36 |
| PR | PR100226 | 10/02/2026 | 5320 | 220 | Stratwell payroll 10/2/26 | 1756.64 |
| PR | PR100226 | 10/02/2026 | 5325 | 210 | Stratwell payroll 10/2/26 | 87.45 |
| PR | PR100226 | 10/02/2026 | 5325 | 220 | Stratwell payroll 10/2/26 | 84.64 |
| PR | PR100226 | 10/02/2026 | 5330 | 210 | Stratwell payroll 10/2/26 | 3151.40 |
| PR | PR100226 | 10/02/2026 | 5330 | 220 | Stratwell payroll 10/2/26 | 1407.73 |
| PR | PR100226 | 10/02/2026 | 6110 | 310 | Stratwell payroll 10/2/26 | 26922.81 |
| PR | PR100226 | 10/02/2026 | 6112 | 310 | Stratwell payroll 10/2/26 | 85.50 |
| PR | PR100226 | 10/02/2026 | 6114 | 310 | Stratwell payroll 10/2/26 | 8717.45 |
| PR | PR100226 | 10/02/2026 | 6120 | 310 | Stratwell payroll 10/2/26 | 2636.81 |
| PR | PR100226 | 10/02/2026 | 6125 | 310 | Stratwell payroll 10/2/26 | 712.76 |
| PR | PR100226 | 10/02/2026 | 6210 | 410 | Stratwell payroll 10/2/26 | 40115.16 |
| PR | PR100226 | 10/02/2026 | 6220 | 410 | Stratwell payroll 10/2/26 | 3004.26 |
| PR | PR100226 | 10/02/2026 | 6225 | 410 | Stratwell payroll 10/2/26 | 950.18 |
| PR | PR100226 | 10/02/2026 | 6340 | 310 | Stratwell payroll 10/2/26 | 877.99 |
| PR | PR100226 | 10/02/2026 | 6340 | 410 | Stratwell payroll 10/2/26 | 106.58 |
| PR | PR100226 | 10/02/2026 | 6360 | 140 | Stratwell payroll 10/2/26 | 30.00 |
| PR | PR100226 | 10/02/2026 | 6360 | 310 | Stratwell payroll 10/2/26 | 150.00 |
| PR | PR100226 | 10/02/2026 | 6360 | 410 | Stratwell payroll 10/2/26 | 90.00 |
| PR | PR100226 | 10/02/2026 | 1012 | 000 | Live checks 10/2/26 | -9015.33 |
| PR | PR100226 | 10/02/2026 | 1015 | 000 | ACH 1 net pay 10/2/26 | -223716.78 |
| PR | PR100226 | 10/02/2026 | 1015 | 000 | ACH 2 payroll taxes 10/2/26 | -70833.76 |
| PR | PR100226 | 10/02/2026 | 1015 | 000 | ACH 3 garnishments 10/2/26 | -1717.34 |
| PR | PR100226 | 10/02/2026 | 1250 | 000 | Stratwell payroll 10/2/26 | -215.00 |
| PR | PR100226 | 10/02/2026 | 1255 | 000 | Stratwell payroll 10/2/26 | -195.00 |
| PR | PR100226 | 10/02/2026 | 2145 | 000 | Stratwell payroll 10/2/26 | -1713.69 |
| PR | PR100226 | 10/02/2026 | 2146 | 000 | Stratwell payroll 10/2/26 | -4559.13 |
| PR | PR100226 | 10/02/2026 | 2148 | 000 | Stratwell payroll 10/2/26 | -110.00 |
| PR | PR100226 | 10/02/2026 | 2150 | 000 | Stratwell payroll 10/2/26 | -12332.24 |
| PR | PR100226 | 10/02/2026 | 2155 | 000 | Stratwell payroll 10/2/26 | -2090.00 |
| PR | PR100226 | 10/02/2026 | 2160 | 000 | Stratwell payroll 10/2/26 | -10290.35 |
| PR | PR100226 | 10/02/2026 | 2162 | 000 | Stratwell payroll 10/2/26 | -288.46 |
| PR | PR100226 | 10/02/2026 | 2164 | 000 | Stratwell payroll 10/2/26 | -398.65 |
