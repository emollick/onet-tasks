# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BO-14\_activity\_and\_earnings\_report.docx

[Open the file](inputs/BO-14_activity_and_earnings_report.docx) · Word document, 38 KB

#### BO-14 Customer Activity and Earnings Report

Brokerage Operations desk standard. Owner: Sophia Jenkins, Manager, Brokerage Operations. Revised January 12, 2026.

##### 1. Basis

- Trades are reported on trade date. Income, fees and cash movements are reported on the date paid or posted.

- As-of entries go on the original trade date. Show the original, the cancel and the corrected trade; totals reflect the corrected trade only.

- Every business day in the period gets a closing line, including days with no activity. NYSE holidays are not business days.

##### 2. What each account report shows

- Heading: registration, last four digits of the account number only, period, tax status, cost method.

- Every transaction: date, type, security, quantity, price, commission and fees, accrued interest, net amount, reference number.

- For each day: realized gain or loss (short-term and long-term), dividends, taxable interest, tax-exempt interest, fees and foreign tax, net earnings, closing cash, closing market value of securities, total account value.

- Period totals, and opening and closing cash and account value.

- Lot detail behind each sale, maturity or expiration: lot, date acquired, quantity, proceeds, cost, gain or loss, term.

##### 3. Realized gain and loss

- First in, first out, unless the ticket carries a versus-purchase instruction (VSP and the purchase date).

- Commission and regulatory fees are part of cost on a purchase and reduce proceeds on a sale. They are not shown again as an expense.

- Where a sale uses more than one lot, spread net proceeds over the lots by quantity.

- Option premium received is not earned until the position is closed, exercised or expires. Until then the open short option is carried at negative market value. Gain on an expired short option is short-term.

- No adjustment is made for wash sales or for amortization of bond premium or discount. Year-end Form 1099 governs.

##### 4. Income and expense

- Dividends are reported gross, whether paid in cash or reinvested. Foreign tax and ADR agent fees go in the fees and foreign tax column.

- Accrued interest received on a bond sale is interest income on trade date. Accrued interest paid on a purchase is negative interest on trade date, in the same taxable or tax-exempt column the bond pays into.

- Treasury bill discount is taxable interest, recognized at maturity or sale. It is not a capital gain.

- Net earnings = realized gain or loss + dividends + interest - fees and foreign tax. Unrealized gain or loss is left out. Deposits, withdrawals, wires, IRA distributions and tax withheld from them are not earnings or expense.

##### 5. Retirement accounts

- Computed the same way and marked "tax-deferred". Never added into a total with taxable accounts.

##### 6. Before release

- Closing quantities, cash and account value must agree to the Position and Cash Report for the last day of the period.

- Each report carries this footer: "Prepared on a trade-date basis from the records of Frenchman Mountain Trust Company. Not a substitute for your account statement or Form 1099."

##### Activity type codes

| BOT / SLD | Bought / sold                 | ADR       | ADR agent fee                         |
|-----------|-------------------------------|-----------|---------------------------------------|
| CXL       | Cancel of a prior trade       | FEE       | Account or service fee                |
| DIV       | Dividend                      | MAT       | Maturity at par                       |
| RDV       | Dividend reinvested in shares | EXP       | Option expiration                     |
| INT       | Bond, note or CD interest     | SPL       | Stock split shares                    |
| SWP       | Deposit sweep interest        | ACH / WIR | ACH / wire transfer                   |
| FTX       | Foreign tax withheld          | DST / WHT | IRA distribution / tax withheld on it |

## account\_profiles\_kealoha.pdf

[Open the file](inputs/account_profiles_kealoha.pdf) · PDF, 3 KB

```
FRENCHMAN MOUNTAIN TRUST COMPANY
Account Profile Report  |  Household: KEALOHA  |  Printed 05/04/2026  |  Relationship officer: Keith Stallworth
Account 4417-0826
Registration
Gary Kealoha, Individual
Opened
05/03/2021
Account status
Active. Cash account, no margin.
Tax status
Taxable. SSN on file, W-9 dated 05/03/2021
Cost method
FIFO (default). VSP accepted on the ticket.
Dividends
Pay in cash to sweep
Options
Level 1, covered calls only
Cash
Insured deposit sweep
Duplicate reports to
Glenda Harvey, Harvey Bookkeeping, Las Vegas. Interested-party authorization dated
02/11/2025.
Account 4417-0834
Registration
Frenchman Mountain Trust Company, Custodian FBO Gary Kealoha, Traditional IRA
Opened
07/22/2019
Account status
Active. Cash account, no margin.
Tax status
Tax-deferred. Owner date of birth 09/14/1951. RMD applies.
Cost method
FIFO (default)
Dividends
Reinvest: HLMR, HGBFX. All others in cash to sweep.
Distribution
Partial RMD each April and October, federal withholding 10%
Cash
Insured deposit sweep
Duplicate reports to
Glenda Harvey, Harvey Bookkeeping, Las Vegas. Interested-party authorization dated
02/11/2025.
Account 4417-1092
Registration
Kealoha Paving LLC. Gary Kealoha, sole member and manager
Opened
03/27/2023
Account status
Active. Cash account, no margin.
Tax status
Taxable. Single-member LLC, disregarded entity; income reported by Gary Kealoha
Cost method
FIFO (default)
Investment limits
Treasuries, insured CDs and investment-grade notes, 3 years or less
Cash
Insured deposit sweep. Wires to and from Kealoha Paving operating account only.
Duplicate reports to
Glenda Harvey, Harvey Bookkeeping, Las Vegas. Interested-party authorization dated
02/11/2025.
```

## activity\_kealoha\_2026-04.csv

[Open the file](inputs/activity_kealoha_2026-04.csv) · CSV table, 7 KB

| ENTRY\_DT | TRADE\_DT | SETTLE\_DT | ACCT | SHORT\_NAME | TYPE | SYMBOL | CUSIP | DESCRIPTION | QTY | PRICE | PRINCIPAL | COMM | REG\_FEE | ACCR\_INT | NET\_AMT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 04/01/2026 | 04/01/2026 | 04/01/2026 | 4417-0826 | GARY KEALOHA | INT | IRNW 3.500 100131 | 46309NCB4 | IRONWOOD CNTY NV GO LTD 3.500% 10/01/2031 DTD 10/01/2021 | 40000 |   |   |   |   |   | 700.00 |
| 04/02/2026 | 04/02/2026 | 04/02/2026 | 4417-0826 | GARY KEALOHA | FEE |   |   | QTRLY CUSTODY FEE Q2 2026 |   |   |   |   |   |   | -185.00 |
| 04/02/2026 | 04/02/2026 | 04/02/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | FEE |   |   | QTRLY CUSTODY FEE Q2 2026 |   |   |   |   |   |   | -95.00 |
| 04/02/2026 | 04/02/2026 | 04/02/2026 | 4417-1092 | KEALOHA PAVING LLC | FEE |   |   | QTRLY CUSTODY FEE Q2 2026 |   |   |   |   |   |   | -150.00 |
| 04/06/2026 | 04/06/2026 | 04/06/2026 | 4417-0826 | GARY KEALOHA | ACH |   |   | ACH DEPOSIT |   |   |   |   |   |   | 15000.00 |
| 04/07/2026 | 04/07/2026 | 04/08/2026 | 4417-0826 | GARY KEALOHA | BOT | BRSW | 11739K100 | BRUSHWOOD FOODS INC COM | 300 | 47.22 | 14166.00 | 19.95 | 0.00 | 0.00 | -14185.95 |
| 04/09/2026 | 04/09/2026 | 04/10/2026 | 4417-0826 | GARY KEALOHA | SLD | DSPN | 25042M108 | DESERT SPAN UTILITIES CORP COM | -200 | 55.10 | 11020.00 | 19.95 | 0.27 | 0.00 | 10999.78 |
| 04/09/2026 | 04/09/2026 | 04/09/2026 | 4417-1092 | KEALOHA PAVING LLC | MAT | TBILL 040926 | 912797ZA8 | U S TREASURY BILL 0.000% 04/09/2026 | -250000 | 100.00 | 250000.00 |   |   |   | 250000.00 |
| 04/09/2026 | 04/09/2026 | 04/10/2026 | 4417-1092 | KEALOHA PAVING LLC | BOT | TBILL 100826 | 912797ZR1 | U S TREASURY BILL 0.000% 10/08/2026 | 200000 | 98.21 | 196420.00 | 0.00 | 0.00 | 0.00 | -196420.00 |
| 04/10/2026 | 04/10/2026 | 04/10/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | DIV | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | 304.185 |   |   |   |   |   | 215.97 |
| 04/10/2026 | 04/10/2026 | 04/10/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | RDV | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | 2.070 | 104.31 | 215.97 |   |   |   | -215.97 |
| 04/13/2026 | 04/13/2026 | 04/14/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | SLD | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | -100 | 104.90 | 10490.00 | 19.95 | 0.24 | 0.00 | 10469.81 |
| 04/14/2026 | 04/14/2026 | 04/14/2026 | 4417-0826 | GARY KEALOHA | SPL | KLVN | 49338R209 | KELVANE SEMICONDUCTOR CORP COM | 400 |   |   |   |   |   | 0.00 |
| 04/14/2026 | 04/14/2026 | 04/15/2026 | 4417-0826 | GARY KEALOHA | SLD | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | -350 | 42.80 | 14980.00 | 19.95 | 0.38 | 0.00 | 14959.67 |
| 04/15/2026 | 04/14/2026 | 04/15/2026 | 4417-0826 | GARY KEALOHA | CXL | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | 350 | 42.80 | 14980.00 | 19.95 | 0.38 | 0.00 | -14959.67 |
| 04/15/2026 | 04/14/2026 | 04/15/2026 | 4417-0826 | GARY KEALOHA | SLD | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | -350 | 42.08 | 14728.00 | 19.95 | 0.37 | 0.00 | 14707.68 |
| 04/15/2026 | 04/15/2026 | 04/15/2026 | 4417-0826 | GARY KEALOHA | DIV | DSPN | 25042M108 | DESERT SPAN UTILITIES CORP COM | 600 |   |   |   |   |   | 292.50 |
| 04/15/2026 | 04/15/2026 | 04/15/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | DIV | SCRT | 80007F101 | SANDCOURT REALTY TRUST SBI | 800 |   |   |   |   |   | 92.00 |
| 04/15/2026 | 04/15/2026 | 04/15/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | DST |   |   | IRA DISTRIBUTION NORMAL - RMD 2026 PARTIAL (NET TO BANK) |   |   |   |   |   |   | -5400.00 |
| 04/15/2026 | 04/15/2026 | 04/15/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | WHT |   |   | FED INCOME TAX WITHHELD 10% ON IRA DISTRIBUTION |   |   |   |   |   |   | -600.00 |
| 04/15/2026 | 04/15/2026 | 04/15/2026 | 4417-1092 | KEALOHA PAVING LLC | INT | HLMR 5.100 041526 | 40637BAC6 | HALMER INDUSTRIAL INC NTS 5.100% 04/15/2026 | 75000 |   |   |   |   |   | 1912.50 |
| 04/15/2026 | 04/15/2026 | 04/15/2026 | 4417-1092 | KEALOHA PAVING LLC | MAT | HLMR 5.100 041526 | 40637BAC6 | HALMER INDUSTRIAL INC NTS 5.100% 04/15/2026 | -75000 | 100.00 | 75000.00 |   |   |   | 75000.00 |
| 04/15/2026 | 04/15/2026 | 04/15/2026 | 4417-1092 | KEALOHA PAVING LLC | WIR |   |   | WIRE OUT TO KEALOHA PAVING OPERATING ACCT |   |   |   |   |   |   | -120000.00 |
| 04/15/2026 | 04/15/2026 | 04/15/2026 | 4417-1092 | KEALOHA PAVING LLC | FEE |   |   | OUTGOING WIRE FEE |   |   |   |   |   |   | -25.00 |
| 04/16/2026 | 04/16/2026 | 04/17/2026 | 4417-0826 | GARY KEALOHA | BOT | HFLT 4.000 060134 | 41333LAE5 | HARMON FLATS NV WTR REV 4.000% 06/01/2034 DTD 06/01/2022 | 25000 | 99.10 | 24775.00 | 25.00 | 0.00 | 377.78 | -25177.78 |
| 04/17/2026 | 04/17/2026 | 04/17/2026 | 4417-0826 | GARY KEALOHA | EXP | OQMT 260417C00030000 |   | CALL OQMT 04/17/26 30 OQUIRRH MATERIALS (100 SHS) | 10 | 0.00 |   |   |   |   | 0.00 |
| 04/20/2026 | 04/20/2026 | 04/21/2026 | 4417-0826 | GARY KEALOHA | SLD | OQMT 260515C00030000 |   | CALL OQMT 05/15/26 30 OQUIRRH MATERIALS (100 SHS) | -10 | 0.72 | 720.00 | 16.50 | 0.04 | 0.00 | 703.46 |
| 04/20/2026 | 04/20/2026 | 04/20/2026 | 4417-1092 | KEALOHA PAVING LLC | INT | PNYN CD 4.150 112026 | 72346YAD9 | PINYON STATE BANK CD FDIC INS 4.150% 11/20/2026 MONTHLY PAY | 100000 |   |   |   |   |   | 352.47 |
| 04/21/2026 | 04/21/2026 | 04/22/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | BOT | UST 4.125 021529 | 91282CZK0 | U S TREASURY NOTE 4.125% 02/15/2029 | 20000 | 101.125 | 20225.00 | 25.00 | 0.00 | 150.41 | -20400.41 |
| 04/21/2026 | 04/21/2026 | 04/22/2026 | 4417-1092 | KEALOHA PAVING LLC | SLD | UST 4.250 103127 | 91282CZD6 | U S TREASURY NOTE 4.250% 10/31/2027 | -50000 | 100.90625 | 50453.13 | 25.00 | 0.00 | 1015.54 | 51443.67 |
| 04/22/2026 | 04/22/2026 | 04/22/2026 | 4417-0826 | GARY KEALOHA | DIV | SNTA | 80281V103 | SANTERRA MINERIA SA SPON ADR | 400 |   |   |   |   |   | 168.00 |
| 04/22/2026 | 04/22/2026 | 04/22/2026 | 4417-0826 | GARY KEALOHA | FTX | SNTA | 80281V103 | SANTERRA MINERIA SA SPON ADR | 400 |   |   |   |   |   | -25.20 |
| 04/22/2026 | 04/22/2026 | 04/22/2026 | 4417-0826 | GARY KEALOHA | ADR | SNTA | 80281V103 | SANTERRA MINERIA SA SPON ADR | 400 |   |   |   |   |   | -8.00 |
| 04/22/2026 | 04/22/2026 | 04/23/2026 | 4417-0826 | GARY KEALOHA | SLD | KLVN | 49338R209 | KELVANE SEMICONDUCTOR CORP COM | -500 | 76.35 | 38175.00 | 19.95 | 0.89 | 0.00 | 38154.16 |
| 04/24/2026 | 04/24/2026 | 04/24/2026 | 4417-0826 | GARY KEALOHA | DIV | CRDH | 14162T101 | CARDON HEALTH SYSTEMS COM | 150 |   |   |   |   |   | 54.00 |
| 04/24/2026 | 04/24/2026 | 04/24/2026 | 4417-0826 | GARY KEALOHA | ACH |   |   | ACH WITHDRAWAL |   |   |   |   |   |   | -5000.00 |
| 04/27/2026 | 04/27/2026 | 04/27/2026 | 4417-1092 | KEALOHA PAVING LLC | WIR |   |   | WIRE IN FROM KEALOHA PAVING OPERATING ACCT |   |   |   |   |   |   | 45000.00 |
| 04/28/2026 | 04/28/2026 | 04/29/2026 | 4417-0826 | GARY KEALOHA | BOT | BRSW | 11739K100 | BRUSHWOOD FOODS INC COM | 200 | 48.90 | 9780.00 | 19.95 | 0.00 | 0.00 | -9799.95 |
| 04/30/2026 | 04/30/2026 | 05/01/2026 | 4417-0826 | GARY KEALOHA | BOT | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | 50 | 144.62 | 7231.00 | 19.95 | 0.00 | 0.00 | -7250.95 |
| 04/30/2026 | 04/30/2026 | 04/30/2026 | 4417-0826 | GARY KEALOHA | SWP |   |   | INSURED DEPOSIT SWEEP INTEREST 04/01-04/30 2.85% |   |   |   |   |   |   | 124.50 |
| 04/30/2026 | 04/30/2026 | 04/30/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | DIV | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | 3939.894 |   |   |   |   |   | 131.59 |
| 04/30/2026 | 04/30/2026 | 04/30/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | RDV | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | 13.346 | 9.86 | 131.59 |   |   |   | -131.59 |
| 04/30/2026 | 04/30/2026 | 04/30/2026 | 4417-0834 | GARY KEALOHA TRAD IRA | SWP |   |   | INSURED DEPOSIT SWEEP INTEREST 04/01-04/30 2.85% |   |   |   |   |   |   | 29.88 |
| 04/30/2026 | 04/30/2026 | 04/30/2026 | 4417-1092 | KEALOHA PAVING LLC | INT | UST 4.250 103127 | 91282CZD6 | U S TREASURY NOTE 4.250% 10/31/2027 | 50000 |   |   |   |   |   | 1062.50 |
| 04/30/2026 | 04/30/2026 | 04/30/2026 | 4417-1092 | KEALOHA PAVING LLC | SWP |   |   | INSURED DEPOSIT SWEEP INTEREST 04/01-04/30 2.85% |   |   |   |   |   |   | 255.81 |

… (more columns in the original file)

## closing\_prices\_2026-04.csv

[Open the file](inputs/closing_prices_2026-04.csv) · CSV table, 32 KB

| PRICE\_DT | SYMBOL | CUSIP | DESCRIPTION | SEC\_TYPE | CLOSE |
|---|---|---|---|---|---|
| 03/31/2026 | BRSW | 11739K100 | BRUSHWOOD FOODS INC COM | EQ | 46.71 |
| 03/31/2026 | CRDH | 14162T101 | CARDON HEALTH SYSTEMS COM | EQ | 88.14 |
| 03/31/2026 | DSPN | 25042M108 | DESERT SPAN UTILITIES CORP COM | EQ | 55.82 |
| 03/31/2026 | HFLT 4.000 060134 | 41333LAE5 | HARMON FLATS NV WTR REV 4.000% 06/01/2034 DTD 06/01/2022 | MUNI | 98.950 |
| 03/31/2026 | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | MF | 9.87 |
| 03/31/2026 | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | EQ | 102.75 |
| 03/31/2026 | HLMR 5.100 041526 | 40637BAC6 | HALMER INDUSTRIAL INC NTS 5.100% 04/15/2026 | CORP | 100.020 |
| 03/31/2026 | IRNW 3.500 100131 | 46309NCB4 | IRONWOOD CNTY NV GO LTD 3.500% 10/01/2031 DTD 10/01/2021 | MUNI | 98.210 |
| 03/31/2026 | KLVN | 49338R209 | KELVANE SEMICONDUCTOR CORP COM | EQ | 143.60 |
| 03/31/2026 | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | ETF | 141.22 |
| 03/31/2026 | OQMT | 67421P104 | OQUIRRH MATERIALS INC COM | EQ | 27.36 |
| 03/31/2026 | OQMT 260417C00030000 |   | CALL OQMT 04/17/26 30 OQUIRRH MATERIALS (100 SHS) | OPT | 0.45 |
| 03/31/2026 | PNYN CD 4.150 112026 | 72346YAD9 | PINYON STATE BANK CD FDIC INS 4.150% 11/20/2026 MONTHLY PAY | CD | 100.180 |
| 03/31/2026 | SCRT | 80007F101 | SANDCOURT REALTY TRUST SBI | REIT | 19.84 |
| 03/31/2026 | SNTA | 80281V103 | SANTERRA MINERIA SA SPON ADR | ADR | 24.18 |
| 03/31/2026 | TBILL 040926 | 912797ZA8 | U S TREASURY BILL 0.000% 04/09/2026 | BILL | 99.911 |
| 03/31/2026 | TBILL 061126 | 912797ZF7 | U S TREASURY BILL 0.000% 06/11/2026 | BILL | 99.288 |
| 03/31/2026 | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | EQ | 41.26 |
| 03/31/2026 | UST 4.125 021529 | 91282CZK0 | U S TREASURY NOTE 4.125% 02/15/2029 | UST | 101.020 |
| 03/31/2026 | UST 4.250 103127 | 91282CZD6 | U S TREASURY NOTE 4.250% 10/31/2027 | UST | 100.860 |
| 04/01/2026 | BRSW | 11739K100 | BRUSHWOOD FOODS INC COM | EQ | 46.75 |
| 04/01/2026 | CRDH | 14162T101 | CARDON HEALTH SYSTEMS COM | EQ | 87.81 |
| 04/01/2026 | DSPN | 25042M108 | DESERT SPAN UTILITIES CORP COM | EQ | 56.14 |
| 04/01/2026 | HFLT 4.000 060134 | 41333LAE5 | HARMON FLATS NV WTR REV 4.000% 06/01/2034 DTD 06/01/2022 | MUNI | 98.930 |
| 04/01/2026 | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | MF | 9.89 |
| 04/01/2026 | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | EQ | 102.48 |
| 04/01/2026 | HLMR 5.100 041526 | 40637BAC6 | HALMER INDUSTRIAL INC NTS 5.100% 04/15/2026 | CORP | 100.018 |
| 04/01/2026 | IRNW 3.500 100131 | 46309NCB4 | IRONWOOD CNTY NV GO LTD 3.500% 10/01/2031 DTD 10/01/2021 | MUNI | 98.158 |
| 04/01/2026 | KLVN | 49338R209 | KELVANE SEMICONDUCTOR CORP COM | EQ | 143.39 |
| 04/01/2026 | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | ETF | 142.27 |
| 04/01/2026 | OQMT | 67421P104 | OQUIRRH MATERIALS INC COM | EQ | 27.27 |
| 04/01/2026 | OQMT 260417C00030000 |   | CALL OQMT 04/17/26 30 OQUIRRH MATERIALS (100 SHS) | OPT | 0.43 |
| 04/01/2026 | PNYN CD 4.150 112026 | 72346YAD9 | PINYON STATE BANK CD FDIC INS 4.150% 11/20/2026 MONTHLY PAY | CD | 100.187 |
| 04/01/2026 | SCRT | 80007F101 | SANDCOURT REALTY TRUST SBI | REIT | 19.91 |
| 04/01/2026 | SNTA | 80281V103 | SANTERRA MINERIA SA SPON ADR | ADR | 24.51 |
| 04/01/2026 | TBILL 040926 | 912797ZA8 | U S TREASURY BILL 0.000% 04/09/2026 | BILL | 99.927 |
| 04/01/2026 | TBILL 061126 | 912797ZF7 | U S TREASURY BILL 0.000% 06/11/2026 | BILL | 99.302 |
| 04/01/2026 | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | EQ | 41.04 |
| 04/01/2026 | UST 4.125 021529 | 91282CZK0 | U S TREASURY NOTE 4.125% 02/15/2029 | UST | 101.138 |
| 04/01/2026 | UST 4.250 103127 | 91282CZD6 | U S TREASURY NOTE 4.250% 10/31/2027 | UST | 100.871 |
| 04/02/2026 | BRSW | 11739K100 | BRUSHWOOD FOODS INC COM | EQ | 47.03 |
| 04/02/2026 | CRDH | 14162T101 | CARDON HEALTH SYSTEMS COM | EQ | 88.19 |
| 04/02/2026 | DSPN | 25042M108 | DESERT SPAN UTILITIES CORP COM | EQ | 55.51 |
| 04/02/2026 | HFLT 4.000 060134 | 41333LAE5 | HARMON FLATS NV WTR REV 4.000% 06/01/2034 DTD 06/01/2022 | MUNI | 99.013 |
| 04/02/2026 | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | MF | 9.87 |
| 04/02/2026 | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | EQ | 103.11 |
| 04/02/2026 | HLMR 5.100 041526 | 40637BAC6 | HALMER INDUSTRIAL INC NTS 5.100% 04/15/2026 | CORP | 100.016 |
| 04/02/2026 | IRNW 3.500 100131 | 46309NCB4 | IRONWOOD CNTY NV GO LTD 3.500% 10/01/2031 DTD 10/01/2021 | MUNI | 98.060 |
| 04/02/2026 | KLVN | 49338R209 | KELVANE SEMICONDUCTOR CORP COM | EQ | 145.38 |
| 04/02/2026 | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | ETF | 141.49 |
| 04/02/2026 | OQMT | 67421P104 | OQUIRRH MATERIALS INC COM | EQ | 27.39 |
| 04/02/2026 | OQMT 260417C00030000 |   | CALL OQMT 04/17/26 30 OQUIRRH MATERIALS (100 SHS) | OPT | 0.41 |
| 04/02/2026 | PNYN CD 4.150 112026 | 72346YAD9 | PINYON STATE BANK CD FDIC INS 4.150% 11/20/2026 MONTHLY PAY | CD | 100.188 |
| 04/02/2026 | SCRT | 80007F101 | SANDCOURT REALTY TRUST SBI | REIT | 19.94 |
| 04/02/2026 | SNTA | 80281V103 | SANTERRA MINERIA SA SPON ADR | ADR | 24.36 |
| 04/02/2026 | TBILL 040926 | 912797ZA8 | U S TREASURY BILL 0.000% 04/09/2026 | BILL | 99.943 |
| 04/02/2026 | TBILL 061126 | 912797ZF7 | U S TREASURY BILL 0.000% 06/11/2026 | BILL | 99.316 |
| 04/02/2026 | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | EQ | 41.09 |
| 04/02/2026 | UST 4.125 021529 | 91282CZK0 | U S TREASURY NOTE 4.125% 02/15/2029 | UST | 101.091 |

… (368 more rows in the original file)

## open\_tax\_lots\_2026-03-31.xlsx

[Open the file](inputs/open_tax_lots_2026-03-31.xlsx) · Excel workbook, 8 KB

**Sheet: Open Lots**

| FRENCHMAN MOUNTAIN TRUST COMPANY |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| OPEN TAX LOTS - TRADE DATE BASIS - AS OF 03/31/2026 - HOUSEHOLD KEALOHA |   |   |   |   |   |   |   |   |   |   |
| Account | Short Name | Lot ID | Symbol | CUSIP | Description | Open Date | Source | Quantity | Unit Price | Total Cost (incl. comm.) |
| 4417-0826 | GARY KEALOHA | 0826-001 | CRDH | 14162T101 | CARDON HEALTH SYSTEMS COM | 2022-03-08 | PUR | 150 | 71.44 | 10736 |
| 4417-0826 | GARY KEALOHA | 0826-002 | DSPN | 25042M108 | DESERT SPAN UTILITIES CORP COM | 2021-05-06 | PUR | 400 | 41.15 | 16480 |
| 4417-0826 | GARY KEALOHA | 0826-003 | DSPN | 25042M108 | DESERT SPAN UTILITIES CORP COM | 2025-11-19 | PUR | 200 | 58.3 | 11680 |
| 4417-0826 | GARY KEALOHA | 0826-004 | KLVN | 49338R209 | KELVANE SEMICONDUCTOR CORP COM | 2023-03-14 | PUR | 200 | 61.2 | 12260 |
| 4417-0826 | GARY KEALOHA | 0826-005 | KLVN | 49338R209 | KELVANE SEMICONDUCTOR CORP COM | 2025-09-10 | PUR | 200 | 118.4 | 23700 |
| 4417-0826 | GARY KEALOHA | 0826-006 | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | 2022-01-21 | PUR | 250 | 96.08 | 24040 |
| 4417-0826 | GARY KEALOHA | 0826-007 | OQMT | 67421P104 | OQUIRRH MATERIALS INC COM | 2022-10-17 | PUR | 1000 | 18.45 | 18470 |
| 4417-0826 | GARY KEALOHA | 0826-008 | SNTA | 80281V103 | SANTERRA MINERIA SA SPON ADR | 2024-10-03 | PUR | 400 | 21.6 | 8659.95 |
| 4417-0826 | GARY KEALOHA | 0826-009 | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | 2025-02-12 | PUR | 300 | 33.75 | 10145 |
| 4417-0826 | GARY KEALOHA | 0826-010 | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | 2025-08-04 | PUR | 200 | 38.1 | 7639.95 |
| 4417-0826 | GARY KEALOHA | 0826-011 | HFLT 4.000 060134 | 41333LAE5 | HARMON FLATS NV WTR REV 4.000% 06/01/2034 DTD 06/01/2022 | 2023-08-15 | PUR | 50000 | 98.5 | 49300 |
| 4417-0826 | GARY KEALOHA | 0826-012 | IRNW 3.500 100131 | 46309NCB4 | IRONWOOD CNTY NV GO LTD 3.500% 10/01/2031 DTD 10/01/2021 | 2022-11-02 | PUR | 40000 | 94.75 | 37940 |
| 4417-0826 | GARY KEALOHA | 0826-013 | OQMT 260417C00030000 |   | CALL OQMT 04/17/26 30 OQUIRRH MATERIALS (100 SHS) | 2026-03-12 | STO | -10 | 0.85 | -833.46 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-001 | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | 2021-03-15 | PUR | 3000 | 11.06 | 33180 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-002 | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | 2024-02-06 | PUR | 900 | 9.71 | 8739 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-003 | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | 2026-01-30 | RDV | 13.241 | 9.91 | 131.22 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-004 | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | 2026-02-27 | RDV | 13.268 | 9.9 | 131.35 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-005 | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | 2026-03-31 | RDV | 13.385 | 9.87 | 132.11 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-006 | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | 2020-06-09 | PUR | 300 | 52.4 | 15740 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-007 | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | 2025-10-10 | RDV | 2.118 | 97.65 | 206.82 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-008 | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | 2026-01-09 | RDV | 2.067 | 101.52 | 209.84 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-009 | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | 2019-08-14 | PUR | 400 | 62.31 | 24944 |
| 4417-0834 | GARY KEALOHA TRAD IRA | 0834-010 | SCRT | 80007F101 | SANDCOURT REALTY TRUST SBI | 2023-12-05 | PUR | 800 | 17.06 | 13668 |
| 4417-1092 | KEALOHA PAVING LLC | 1092-001 | TBILL 040926 | 912797ZA8 | U S TREASURY BILL 0.000% 04/09/2026 | 2026-01-08 | PUR | 250000 | 99.0875 | 247719 |
| 4417-1092 | KEALOHA PAVING LLC | 1092-002 | TBILL 061126 | 912797ZF7 | U S TREASURY BILL 0.000% 06/11/2026 | 2025-12-11 | PUR | 150000 | 98.165 | 147248 |
| 4417-1092 | KEALOHA PAVING LLC | 1092-003 | UST 4.250 103127 | 91282CZD6 | U S TREASURY NOTE 4.250% 10/31/2027 | 2025-03-11 | PUR | 50000 | 99.2812 | 49665.6 |
| 4417-1092 | KEALOHA PAVING LLC | 1092-004 | UST 4.250 103127 | 91282CZD6 | U S TREASURY NOTE 4.250% 10/31/2027 | 2025-08-20 | PUR | 50000 | 99.75 | 49900 |
| 4417-1092 | KEALOHA PAVING LLC | 1092-005 | HLMR 5.100 041526 | 40637BAC6 | HALMER INDUSTRIAL INC NTS 5.100% 04/15/2026 | 2023-04-18 | PUR | 75000 | 100 | 75000 |
| 4417-1092 | KEALOHA PAVING LLC | 1092-006 | PNYN CD 4.150 112026 | 72346YAD9 | PINYON STATE BANK CD FDIC INS 4.150% 11/20/2026 MONTHLY PAY | 2025-05-20 | PUR | 100000 | 100 | 100000 |
| Source: PUR = purchase, RDV = dividend reinvestment, STO = sold to open (cost shown is net premium received, negative). |   |   |   |   |   |   |   |   |   |   |

## positions\_and\_cash\_2026-03-31\_2026-04-30.xlsx

[Open the file](inputs/positions_and_cash_2026-03-31_2026-04-30.xlsx) · Excel workbook, 11 KB

**Sheet: 03-31-2026**

| FRENCHMAN MOUNTAIN TRUST COMPANY |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| POSITION AND CASH REPORT - TRADE DATE BASIS - CLOSE OF BUSINESS 03/31/2026 - HOUSEHOLD KEALOHA |   |   |   |   |   |   |   |
| Account | Short Name | Symbol | CUSIP | Description | Quantity | Closing Price | Market Value |
| 4417-0826 | GARY KEALOHA | CRDH | 14162T101 | CARDON HEALTH SYSTEMS COM | 150 | 88.14 | 13221 |
| 4417-0826 | GARY KEALOHA | DSPN | 25042M108 | DESERT SPAN UTILITIES CORP COM | 600 | 55.82 | 33492 |
| 4417-0826 | GARY KEALOHA | HFLT 4.000 060134 | 41333LAE5 | HARMON FLATS NV WTR REV 4.000% 06/01/2034 DTD 06/01/2022 | 50000 | 98.95 | 49475 |
| 4417-0826 | GARY KEALOHA | IRNW 3.500 100131 | 46309NCB4 | IRONWOOD CNTY NV GO LTD 3.500% 10/01/2031 DTD 10/01/2021 | 40000 | 98.21 | 39284 |
| 4417-0826 | GARY KEALOHA | KLVN | 49338R209 | KELVANE SEMICONDUCTOR CORP COM | 400 | 143.6 | 57440 |
| 4417-0826 | GARY KEALOHA | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | 250 | 141.22 | 35305 |
| 4417-0826 | GARY KEALOHA | OQMT | 67421P104 | OQUIRRH MATERIALS INC COM | 1000 | 27.36 | 27360 |
| 4417-0826 | GARY KEALOHA | OQMT 260417C00030000 |   | CALL OQMT 04/17/26 30 OQUIRRH MATERIALS (100 SHS) | -10 | 0.45 | -450 |
| 4417-0826 | GARY KEALOHA | SNTA | 80281V103 | SANTERRA MINERIA SA SPON ADR | 400 | 24.18 | 9672 |
| 4417-0826 | GARY KEALOHA | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | 500 | 41.26 | 20630 |
| 4417-0826 | GARY KEALOHA |   |   | Total securities |   |   | 285429 |
| 4417-0826 | GARY KEALOHA |   |   | Cash and deposit sweep (trade date) |   |   | 38412.7 |
| 4417-0826 | GARY KEALOHA |   |   | of which unsettled trades |   |   | 0 |
| 4417-0826 | GARY KEALOHA |   |   | Total account value |   |   | 323842 |
| 4417-0834 | GARY KEALOHA TRAD IRA | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | 3939.89 | 9.87 | 38886.8 |
| 4417-0834 | GARY KEALOHA TRAD IRA | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | 304.185 | 102.75 | 31255 |
| 4417-0834 | GARY KEALOHA TRAD IRA | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | 400 | 141.22 | 56488 |
| 4417-0834 | GARY KEALOHA TRAD IRA | SCRT | 80007F101 | SANDCOURT REALTY TRUST SBI | 800 | 19.84 | 15872 |
| 4417-0834 | GARY KEALOHA TRAD IRA |   |   | Total securities |   |   | 142502 |
| 4417-0834 | GARY KEALOHA TRAD IRA |   |   | Cash and deposit sweep (trade date) |   |   | 16186.2 |
| 4417-0834 | GARY KEALOHA TRAD IRA |   |   | of which unsettled trades |   |   | 0 |
| 4417-0834 | GARY KEALOHA TRAD IRA |   |   | Total account value |   |   | 158688 |
| 4417-1092 | KEALOHA PAVING LLC | HLMR 5.100 041526 | 40637BAC6 | HALMER INDUSTRIAL INC NTS 5.100% 04/15/2026 | 75000 | 100.02 | 75015 |
| 4417-1092 | KEALOHA PAVING LLC | PNYN CD 4.150 112026 | 72346YAD9 | PINYON STATE BANK CD FDIC INS 4.150% 11/20/2026 MONTHLY PAY | 100000 | 100.18 | 100180 |
| 4417-1092 | KEALOHA PAVING LLC | TBILL 040926 | 912797ZA8 | U S TREASURY BILL 0.000% 04/09/2026 | 250000 | 99.911 | 249778 |
| 4417-1092 | KEALOHA PAVING LLC | TBILL 061126 | 912797ZF7 | U S TREASURY BILL 0.000% 06/11/2026 | 150000 | 99.288 | 148932 |
| 4417-1092 | KEALOHA PAVING LLC | UST 4.250 103127 | 91282CZD6 | U S TREASURY NOTE 4.250% 10/31/2027 | 100000 | 100.86 | 100860 |
| 4417-1092 | KEALOHA PAVING LLC |   |   | Total securities |   |   | 674764 |
| 4417-1092 | KEALOHA PAVING LLC |   |   | Cash and deposit sweep (trade date) |   |   | 64905.2 |
| 4417-1092 | KEALOHA PAVING LLC |   |   | of which unsettled trades |   |   | 0 |
| 4417-1092 | KEALOHA PAVING LLC |   |   | Total account value |   |   | 739670 |
| Bonds, bills and CDs priced per 100 of par, accrued interest not included in market value. Options priced per share, 100 shares per contract. |   |   |   |   |   |   |   |

**Sheet: 04-30-2026**

| FRENCHMAN MOUNTAIN TRUST COMPANY |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| POSITION AND CASH REPORT - TRADE DATE BASIS - CLOSE OF BUSINESS 04/30/2026 - HOUSEHOLD KEALOHA |   |   |   |   |   |   |   |
| Account | Short Name | Symbol | CUSIP | Description | Quantity | Closing Price | Market Value |
| 4417-0826 | GARY KEALOHA | BRSW | 11739K100 | BRUSHWOOD FOODS INC COM | 500 | 49.12 | 24560 |
| 4417-0826 | GARY KEALOHA | CRDH | 14162T101 | CARDON HEALTH SYSTEMS COM | 150 | 90.37 | 13555.5 |
| 4417-0826 | GARY KEALOHA | DSPN | 25042M108 | DESERT SPAN UTILITIES CORP COM | 400 | 56.47 | 22588 |
| 4417-0826 | GARY KEALOHA | HFLT 4.000 060134 | 41333LAE5 | HARMON FLATS NV WTR REV 4.000% 06/01/2034 DTD 06/01/2022 | 75000 | 99.32 | 74490 |
| 4417-0826 | GARY KEALOHA | IRNW 3.500 100131 | 46309NCB4 | IRONWOOD CNTY NV GO LTD 3.500% 10/01/2031 DTD 10/01/2021 | 40000 | 98.4 | 39360 |
| 4417-0826 | GARY KEALOHA | KLVN | 49338R209 | KELVANE SEMICONDUCTOR CORP COM | 300 | 77.81 | 23343 |
| 4417-0826 | GARY KEALOHA | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | 300 | 144.85 | 43455 |
| 4417-0826 | GARY KEALOHA | OQMT | 67421P104 | OQUIRRH MATERIALS INC COM | 1000 | 27.92 | 27920 |
| 4417-0826 | GARY KEALOHA | OQMT 260515C00030000 |   | CALL OQMT 05/15/26 30 OQUIRRH MATERIALS (100 SHS) | -10 | 0.48 | -480 |
| 4417-0826 | GARY KEALOHA | SNTA | 80281V103 | SANTERRA MINERIA SA SPON ADR | 400 | 24.73 | 9892 |
| 4417-0826 | GARY KEALOHA | TRVX | 89417H102 | TRAVERSE LOGISTICS INC COM | 150 | 42.88 | 6432 |
| 4417-0826 | GARY KEALOHA |   |   | Total securities |   |   | 285116 |
| 4417-0826 | GARY KEALOHA |   |   | Cash and deposit sweep (trade date) |   |   | 57683.9 |
| 4417-0826 | GARY KEALOHA |   |   | of which unsettled trades |   |   | -7250.95 |
| 4417-0826 | GARY KEALOHA |   |   | Total account value |   |   | 342799 |
| 4417-0834 | GARY KEALOHA TRAD IRA | HGBFX | 43085Q308 | HIGHGATE CORE BOND FUND CL I | 3953.24 | 9.86 | 38978.9 |
| 4417-0834 | GARY KEALOHA TRAD IRA | HLMR | 40637B102 | HALMER INDUSTRIAL INC COM | 206.255 | 106.31 | 21927 |
| 4417-0834 | GARY KEALOHA TRAD IRA | MRDB | 58993W106 | MERIDIAN BROAD MARKET ETF | 400 | 144.85 | 57940 |
| 4417-0834 | GARY KEALOHA TRAD IRA | SCRT | 80007F101 | SANDCOURT REALTY TRUST SBI | 800 | 20.17 | 16136 |
| 4417-0834 | GARY KEALOHA TRAD IRA | UST 4.125 021529 | 91282CZK0 | U S TREASURY NOTE 4.125% 02/15/2029 | 20000 | 101.2 | 20240 |
| 4417-0834 | GARY KEALOHA TRAD IRA |   |   | Total securities |   |   | 155222 |
| 4417-0834 | GARY KEALOHA TRAD IRA |   |   | Cash and deposit sweep (trade date) |   |   | 282.5 |
| 4417-0834 | GARY KEALOHA TRAD IRA |   |   | of which unsettled trades |   |   | 0 |
| 4417-0834 | GARY KEALOHA TRAD IRA |   |   | Total account value |   |   | 155504 |
| 4417-1092 | KEALOHA PAVING LLC | PNYN CD 4.150 112026 | 72346YAD9 | PINYON STATE BANK CD FDIC INS 4.150% 11/20/2026 MONTHLY PAY | 100000 | 100.15 | 100150 |
| 4417-1092 | KEALOHA PAVING LLC | TBILL 061126 | 912797ZF7 | U S TREASURY BILL 0.000% 06/11/2026 | 150000 | 99.586 | 149379 |
| 4417-1092 | KEALOHA PAVING LLC | TBILL 100826 | 912797ZR1 | U S TREASURY BILL 0.000% 10/08/2026 | 200000 | 98.424 | 196848 |
| 4417-1092 | KEALOHA PAVING LLC | UST 4.250 103127 | 91282CZD6 | U S TREASURY NOTE 4.250% 10/31/2027 | 50000 | 100.89 | 50445 |
| 4417-1092 | KEALOHA PAVING LLC |   |   | Total securities |   |   | 496822 |
| 4417-1092 | KEALOHA PAVING LLC |   |   | Cash and deposit sweep (trade date) |   |   | 173337 |
| 4417-1092 | KEALOHA PAVING LLC |   |   | of which unsettled trades |   |   | 0 |
| 4417-1092 | KEALOHA PAVING LLC |   |   | Total account value |   |   | 670159 |
| Bonds, bills and CDs priced per 100 of par, accrued interest not included in market value. Options priced per share, 100 shares per contract. |   |   |   |   |   |   |   |
