# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CC-07\_Monthly\_Delinquency\_Review.docx

[Open the file](inputs/CC-07_Monthly_Delinquency_Review.docx) · Word document, 40 KB

Owner: Credit Manager, Chicago market. Used by: credit clerks, collectors, collections leads.

#### 1. What this covers

Once a month, after the cutoff-date export, each district’s files are reviewed and delinquent accounts are selected for outside collection, final demand, or the collectors’ queue. Every account pulled gets one code, including those we leave alone.

#### 2. Pull

Pull every account with at least one open invoice (type INV) **61 or more days past its due date** on the cutoff date. Disputed invoices count for the pull. Days past due = cutoff date minus due date. Age on invoices only, never on late charges.

#### 3. Holds come first

Check Acct Stat and Class in the customer master and read the account notes. Notes are the current record; master flags can lag a few days. If a hold applies, use the first one that fits, in this order. The account is not selected, but its figures still go on the Review tab.

| **Code** | **When**                                                                                                                              | **Goes to**                          |
|----------|---------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| BK       | Bankruptcy case open. A dismissed case that Legal has released is worked as a normal account.                                         | Legal                                |
| ATT      | Customer is represented by an attorney, or Legal has the file                                                                         | Legal                                |
| DEC      | Owner of a sole proprietorship is deceased                                                                                            | Estates                              |
| AGO      | Already placed with the outside agency (Acct Stat AG)                                                                                 | Stays with agency                    |
| GOV      | Class GOV                                                                                                                             | Sharon Ryan, Government Accounts     |
| NAT      | Class NAT                                                                                                                             | Graciela Lockhart, National Accounts |
| PLAN     | Approved payment plan, payments up to date. A plan is broken once an installment is more than 10 days late; a broken plan is no hold. | Assigned collector monitors          |

#### 4. Net the account

- Take out invoices with an open dispute code (P pricing, S service, C contamination/overage). The rest of the account is still worked.

- Apply unapplied cash (UC) and credit memos (CM) to what is left: invoices first, oldest due date first, then late charges.

- **Net past due** = everything left that is past its due date, late charges included. **Net balance** = everything left, due or not. Type LC covers late charges and returned-check fees.

- Re-age on the oldest invoice that still has a balance. Then, in this order:

| **Code** | **When**                                                                             |
|----------|--------------------------------------------------------------------------------------|
| DSP      | Nothing 61+ is left because the 61+ invoices are in dispute. Disputes desk keeps it. |
| CLR      | Nothing 61+ is left because credits cover it. Cash application to clean up.          |
| SB       | Net past due is under \$100.00. Small-balance write-off review.                      |

#### 5. Select

| **Code**            | **Oldest invoice left** | **And**                                                                                                                                     |
|---------------------|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| AGY Outside agency  | 121+ days               | L3 final demand was mailed 15 or more days before the cutoff                                                                                |
| FD Final demand     | 91+ days                | No L3 mailed for this delinquency yet. L3 prints from the FD list; dispatch stops service from the same list where service is still active. |
| COL Collector queue | 61+ days                | Everything else, including accounts whose L3 has not run 15 days                                                                            |

**Payments and promises.** An account that paid anything in the 30 days up to and including the cutoff, or that has an open promise to pay, is not sent to AGY or FD. It goes to COL. An open promise has a date and an amount or named invoices, and falls on or after the cutoff and no more than 30 days beyond it. A promise whose date has passed unpaid gives no protection. A returned check is not a payment.

**Which L3 counts.** It must have been mailed after the oldest invoice still open fell due. A letter for an earlier delinquency that was paid off does not count. If L3 was re-mailed to a corrected address, count from the re-mailing. A letter returned by USPS or a refused certified copy still counts as mailed.

#### 6. Placement amount and approval

We place the whole **net balance**, whatever the age of the individual items. Disputed invoices stay here. Placements of **\$10,000.00 or more** need the Regional Director of Credit (Robert Silva) to sign off. List them and mark them; the Credit Manager gets the sign-off before the file is uploaded.

#### 7. The monthly package

**Selection workbook (.xlsx)**, with these tabs:

- **Review** – every account pulled, one row each: account no., name, class, collector, oldest due date and days past due after netting, disputed amount, credits applied, net past due, net balance, last L3 date, code, and a short reason taken from the file. Count and net past due by code at the top.

- **AGY** – largest first, with L3 date, amount to be placed and approval needed Y/N.

- **FD** – largest net past due first, with address, service status and whether a stop-service is needed.

- **COL** – by collector, then largest net past due first, with phone, contact, promise date if there is one, and the next step in a few words.

- **HOLD** – all other codes, with who has it.

**Agency placement file (.xlsx)** on the agency’s own template, tying to the AGY tab to the penny.

#### 8. Codes in the files

| **File**        | **Codes**                                                                                                                                                                                                                                                  |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Open items      | INV invoice, LC late charge or returned-check fee, CM credit memo, UC unapplied cash                                                                                                                                                                       |
| Customer master | Entity: CORP, LLC, SP sole proprietor, NFP not-for-profit, GOV. LOB: FL front-load/compactor, RO roll-off. Svc Status: A active, S suspended, C closed. Acct Stat: AG at agency, BK bankruptcy. Collector: LT Liam Turner, AR Amanda Reed, JC Josiah Choi. |
| Notes           | CALL, EML, LTR (L1 reminder, L2 past due, L3 final demand), PTP promise to pay, PLAN, PMT, DSP dispute, SVC service, LGL Legal, AGY agency, NOTE. Users: LT, AR, JC, KW Kwame Warren, TD Tuan Dixon, LGL, SYS system                                       |

## D14\_AR\_OpenItems\_20261120.csv

[Open the file](inputs/D14_AR_OpenItems_20261120.csv) · CSV table, 106 KB

| ACCT\_NO | CUST\_NAME | DOC\_TYPE | DOC\_NO | DOC\_DATE | DUE\_DATE | DESCRIPTION | ORIG\_AMT | OPEN\_AMT | DISP\_CD | DISP\_DATE |
|---|---|---|---|---|---|---|---|---|---|---|
| 14-10231 | Peoria St Food &amp; Deli Inc | INV | 14-713565 | 11/01/2026 | 12/01/2026 | FL 2YD 1X/WK NOV | 184.60 | 184.60 |   |   |
| 14-10326 | Maplewood Veterinary PC | INV | 14-713570 | 11/01/2026 | 12/01/2026 | FL 4YD 1X/WK NOV | 214.94 | 214.94 |   |   |
| 14-10340 | Mozart Auto Repair | INV | 14-710399 | 10/01/2026 | 10/31/2026 | FL 6YD 2X/WK OCT | 529.87 | 529.87 |   |   |
| 14-10340 | Mozart Auto Repair | INV | 14-713588 | 11/01/2026 | 12/01/2026 | FL 6YD 2X/WK NOV | 531.99 | 531.99 |   |   |
| 14-10377 | Brighton Dental PC | INV | 14-710403 | 10/01/2026 | 10/31/2026 | FL 2YD 1X/WK OCT | 148.20 | 148.20 |   |   |
| 14-10377 | Brighton Dental PC | INV | 14-713596 | 11/01/2026 | 12/01/2026 | FL 2YD 1X/WK NOV | 148.80 | 148.80 |   |   |
| 14-10459 | Wolcott Electric Inc | INV | 14-713602 | 11/01/2026 | 12/01/2026 | FL 6YD 2X/WK NOV | 471.56 | 471.56 |   |   |
| 14-10589 | Francisco Ave Cleaners | INV | 14-713613 | 11/01/2026 | 12/01/2026 | FL 4YD 1X/WK NOV | 295.28 | 295.28 |   |   |
| 14-10590 | Oak Forest Cafe LLC | INV | 14-713623 | 11/01/2026 | 12/01/2026 | FL 4YD 2X/WK NOV | 430.99 | 430.99 |   |   |
| 14-10600 | Roseland Uniform &amp; Embroidery Inc | INV | 14-707729 | 08/01/2026 | 08/31/2026 | FL 2YD 1X/WK AUG | 157.53 | 157.53 |   |   |
| 14-10600 | Roseland Uniform &amp; Embroidery Inc | INV | 14-708749 | 09/01/2026 | 10/01/2026 | FL 2YD 1X/WK SEP | 156.91 | 156.91 |   |   |
| 14-10600 | Roseland Uniform &amp; Embroidery Inc | INV | 14-710426 | 10/01/2026 | 10/31/2026 | FL 2YD 1X/WK OCT | 156.59 | 156.59 |   |   |
| 14-10600 | Roseland Uniform &amp; Embroidery Inc | INV | 14-713645 | 11/01/2026 | 12/01/2026 | FL 2YD 1X/WK NOV | 157.22 | 157.22 |   |   |
| 14-10602 | Avalon Park Pharmacy Inc | INV | 14-707748 | 08/01/2026 | 08/31/2026 | FL 2YD 1X/WK AUG | 169.09 | 169.09 |   |   |
| 14-10602 | Avalon Park Pharmacy Inc | INV | 14-708762 | 09/01/2026 | 10/01/2026 | FL 2YD 1X/WK SEP | 168.42 | 168.42 |   |   |
| 14-10602 | Avalon Park Pharmacy Inc | INV | 14-710441 | 10/01/2026 | 10/31/2026 | FL 2YD 1X/WK OCT | 168.08 | 168.08 |   |   |
| 14-10602 | Avalon Park Pharmacy Inc | INV | 14-713659 | 11/01/2026 | 12/01/2026 | FL 2YD 1X/WK NOV | 168.75 | 168.75 |   |   |
| 14-10613 | Birchwood Printing Co | INV | 14-708785 | 09/01/2026 | 10/01/2026 | FL 4YD 1X/WK SEP | 266.77 | 266.77 |   |   |
| 14-10613 | Birchwood Printing Co | INV | 14-710448 | 10/01/2026 | 10/31/2026 | FL 4YD 1X/WK OCT | 266.23 | 266.23 |   |   |
| 14-10613 | Birchwood Printing Co | LC | LC14-713286 | 10/31/2026 | 10/31/2026 | LATE CHARGE 1.5% | 4.00 | 4.00 |   |   |
| 14-10613 | Birchwood Printing Co | INV | 14-713671 | 11/01/2026 | 12/01/2026 | FL 4YD 1X/WK NOV | 267.30 | 267.30 |   |   |
| 14-10682 | Hyacinth Child Care Center | INV | 14-713693 | 11/01/2026 | 12/01/2026 | FL 6YD 1X/WK NOV | 336.71 | 336.71 |   |   |
| 14-10796 | Oakdale Window Co | INV | 14-707766 | 08/01/2026 | 08/31/2026 | FL 4YD 1X/WK AUG | 260.04 | 260.04 |   |   |
| 14-10796 | Oakdale Window Co | CM | CM51256 | 10/06/2026 |   | CREDIT MEMO - SVC FAILURE | -200.00 | -200.00 |   |   |
| 14-10796 | Oakdale Window Co | INV | 14-713710 | 11/01/2026 | 12/01/2026 | FL 4YD 1X/WK NOV | 259.53 | 259.53 |   |   |
| 14-10825 | Blue Canary Lounge Inc | INV | 14-706188 | 03/01/2026 | 03/31/2026 | FL 4YD 2X/WK MAR | 296.11 | 296.11 |   |   |
| 14-10825 | Blue Canary Lounge Inc | INV | 14-706239 | 04/01/2026 | 05/01/2026 | FL 4YD 2X/WK APR | 297.29 | 297.29 |   |   |
| 14-10825 | Blue Canary Lounge Inc | INV | 14-706367 | 05/01/2026 | 05/31/2026 | FL 4YD 2X/WK MAY | 298.48 | 298.48 |   |   |
| 14-10825 | Blue Canary Lounge Inc | INV | 14-706540 | 06/01/2026 | 07/01/2026 | FL 4YD 2X/WK JUN | 298.78 | 298.78 |   |   |
| 14-10825 | Blue Canary Lounge Inc | INV | 14-706988 | 07/01/2026 | 07/31/2026 | FL 4YD 2X/WK JUL | 299.37 | 299.37 |   |   |
| 14-10825 | Blue Canary Lounge Inc | LC | LC14-707640 | 07/31/2026 | 07/31/2026 | LATE CHARGE 1.5% | 17.86 | 17.86 |   |   |
| 14-10825 | Blue Canary Lounge Inc | LC | LC14-708624 | 08/31/2026 | 08/31/2026 | LATE CHARGE 1.5% | 22.35 | 22.35 |   |   |
| 14-10825 | Blue Canary Lounge Inc | LC | LC14-710219 | 09/30/2026 | 09/30/2026 | LATE CHARGE 1.5% | 22.35 | 22.35 |   |   |
| 14-10825 | Blue Canary Lounge Inc | LC | LC14-713288 | 10/31/2026 | 10/31/2026 | LATE CHARGE 1.5% | 22.35 | 22.35 |   |   |
| 14-10872 | Englewood Roofing LLC | INV | 14-718023 | 11/12/2026 | 12/12/2026 | RO 10YD CONCRETE HAUL | 517.50 | 517.50 |   |   |
| 14-10872 | Englewood Roofing LLC | INV | 14-718049 | 11/13/2026 | 12/13/2026 | RO 30YD MSW HAUL | 422.80 | 422.80 |   |   |
| 14-10878 | Beverly Crest Animal Clinic PC | INV | 14-707786 | 08/01/2026 | 08/31/2026 | FL 4YD 1X/WK AUG | 215.57 | 215.57 |   |   |
| 14-10878 | Beverly Crest Animal Clinic PC | INV | 14-708801 | 09/01/2026 | 10/01/2026 | FL 4YD 1X/WK SEP | 214.71 | 214.71 |   |   |
| 14-10878 | Beverly Crest Animal Clinic PC | INV | 14-710462 | 10/01/2026 | 10/31/2026 | FL 4YD 1X/WK OCT | 214.29 | 214.29 |   |   |
| 14-10878 | Beverly Crest Animal Clinic PC | INV | 14-713716 | 11/01/2026 | 12/01/2026 | FL 4YD 1X/WK NOV | 215.14 | 215.14 |   |   |
| 14-10914 | Englewood Properties LLC | INV | 14-710482 | 10/01/2026 | 10/31/2026 | FL 4YD 1X/WK OCT | 210.29 | 210.29 |   |   |
| 14-10914 | Englewood Properties LLC | INV | 14-713722 | 11/01/2026 | 12/01/2026 | FL 4YD 1X/WK NOV | 211.13 | 211.13 |   |   |
| 14-10917 | Paulina Printing Co | INV | 14-710486 | 10/01/2026 | 10/31/2026 | FL 2YD 1X/WK OCT | 111.74 | 111.74 |   |   |
| 14-10917 | Paulina Printing Co | INV | 14-713728 | 11/01/2026 | 12/01/2026 | FL 2YD 1X/WK NOV | 112.19 | 112.19 |   |   |
| 14-10936 | Harlow Elementary School District 142 - Annex | INV | 14-708814 | 09/01/2026 | 10/01/2026 | FL 6YD 2X/WK SEP | 437.74 | 437.74 |   |   |
| 14-10936 | Harlow Elementary School District 142 - Annex | INV | 14-710499 | 10/01/2026 | 10/31/2026 | FL 6YD 2X/WK OCT | 436.86 | 436.86 |   |   |
| 14-10936 | Harlow Elementary School District 142 - Annex | LC | LC14-713289 | 10/31/2026 | 10/31/2026 | LATE CHARGE 1.5% | 6.57 | 6.57 |   |   |
| 14-10936 | Harlow Elementary School District 142 - Annex | INV | 14-713741 | 11/01/2026 | 12/01/2026 | FL 6YD 2X/WK NOV | 438.61 | 438.61 |   |   |
| 14-10943 | Springfield Ave Food &amp; Deli Inc | INV | 14-708836 | 09/01/2026 | 10/01/2026 | FL 8YD 2X/WK SEP | 537.24 | 537.24 |   |   |
| 14-10943 | Springfield Ave Food &amp; Deli Inc | INV | 14-710510 | 10/01/2026 | 10/31/2026 | FL 8YD 2X/WK OCT | 536.16 | 536.16 |   |   |
| 14-10943 | Springfield Ave Food &amp; Deli Inc | INV | 14-713748 | 11/01/2026 | 12/01/2026 | FL 8YD 2X/WK NOV | 538.31 | 538.31 |   |   |
| 14-10967 | Ingleside Roofing LLC | INV | 14-717889 | 11/09/2026 | 12/09/2026 | RO 30YD MSW HAUL | 422.80 | 422.80 |   |   |
| 14-10971 | Leavitt Construction Inc | INV | 14-708555 | 08/27/2026 | 09/26/2026 | RO 20YD C&amp;D HAUL X2 | 756.00 | 756.00 |   |   |
| 14-10971 | Leavitt Construction Inc | INV | 14-710117 | 09/16/2026 | 10/16/2026 | RO 10YD CONCRETE HAUL X2 | 1035.00 | 1035.00 |   |   |
| 14-10971 | Leavitt Construction Inc | INV | 14-713037 | 10/26/2026 | 11/25/2026 | RO 20YD C&amp;D HAUL X3 | 1134.00 | 1134.00 |   |   |
| 14-10971 | Leavitt Construction Inc | INV | 14-713252 | 10/29/2026 | 11/28/2026 | RO 20YD C&amp;D HAUL | 378.00 | 378.00 |   |   |
| 14-10972 | Sangamon Remodeling LLC | INV | 14-708598 | 08/28/2026 | 09/27/2026 | RO 30YD MSW HAUL X4 | 1691.20 | 1691.20 |   |   |
| 14-10972 | Sangamon Remodeling LLC | INV | 14-710008 | 09/09/2026 | 10/09/2026 | RO 10YD CONCRETE HAUL X3 | 1552.50 | 1552.50 |   |   |
| 14-10972 | Sangamon Remodeling LLC | INV | 14-712583 | 10/12/2026 | 11/11/2026 | RO 30YD MSW HAUL X3 | 1268.40 | 1268.40 |   |   |

… (982 more rows in the original file)

## D14\_AcctNotes\_20260101-20261120.csv

[Open the file](inputs/D14_AcctNotes_20260101-20261120.csv) · CSV table, 49 KB

| ACCT\_NO | CUST\_NAME | NOTE\_DATE | USER | TYPE | NOTE |
|---|---|---|---|---|---|
| 14-10326 | Maplewood Veterinary PC | 10/12/2026 | AR | NOTE | can swap 4YD to 6YD eff next month |
| 14-10326 | Maplewood Veterinary PC | 11/06/2026 | AR | CALL | inv copy sent, not rec'd first time |
| 14-10340 | Mozart Auto Repair | 10/29/2026 | AR | NOTE | can swap 4YD to 6YD eff next month |
| 14-10377 | Brighton Dental PC | 09/29/2026 | LT | NOTE | cust changed A/P email, updated |
| 14-10377 | Brighton Dental PC | 10/19/2026 | LT | NOTE | can swap 4YD to 6YD eff next month |
| 14-10459 | Wolcott Electric Inc | 10/29/2026 | JC | CALL | LVM A/P |
| 14-10589 | Francisco Ave Cleaners | 10/06/2026 | LT | CALL | owner will pay online, sent link |
| 14-10600 | Roseland Uniform &amp; Embroidery Inc | 10/01/2026 | SYS | LTR | L1 reminder mailed |
| 14-10600 | Roseland Uniform &amp; Embroidery Inc | 11/02/2026 | SYS | LTR | L2 past due notice mailed |
| 14-10600 | Roseland Uniform &amp; Embroidery Inc | 11/06/2026 | JC | CALL | LVM |
| 14-10602 | Avalon Park Pharmacy Inc | 10/01/2026 | SYS | LTR | L1 reminder mailed |
| 14-10602 | Avalon Park Pharmacy Inc | 10/14/2026 | LT | CALL | A/P sends to outside bookkeeper, gave me her email |
| 14-10602 | Avalon Park Pharmacy Inc | 11/02/2026 | SYS | LTR | L2 past due notice mailed |
| 14-10613 | Birchwood Printing Co | 11/02/2026 | SYS | LTR | L1 reminder mailed |
| 14-10796 | Oakdale Window Co | 10/06/2026 | AR | NOTE | CM \$200.00 issued by Sales for late can swap in Aug |
| 14-10825 | Blue Canary Lounge Inc | 05/01/2026 | SYS | LTR | L1 reminder mailed |
| 14-10825 | Blue Canary Lounge Inc | 06/01/2026 | SYS | LTR | L2 past due notice mailed |
| 14-10825 | Blue Canary Lounge Inc | 08/26/2026 | SYS | LTR | L3 final demand mailed cert + reg mail |
| 14-10825 | Blue Canary Lounge Inc | 09/29/2026 | KW | AGY | placed w/ Dunmore Hale, Sept batch |
| 14-10878 | Beverly Crest Animal Clinic PC | 10/01/2026 | SYS | LTR | L1 reminder mailed |
| 14-10878 | Beverly Crest Animal Clinic PC | 11/02/2026 | SYS | LTR | L2 past due notice mailed |
| 14-10878 | Beverly Crest Animal Clinic PC | 11/05/2026 | LT | CALL | office mgr wants copies Aug fwd, emailed |
| 14-10936 | Harlow Elementary School District 142 - Annex | 11/09/2026 | AR | CALL | owner will pay online, sent link |
| 14-10943 | Springfield Ave Food &amp; Deli Inc | 10/13/2026 | JC | NOTE | can swap 4YD to 6YD eff next month |
| 14-10943 | Springfield Ave Food &amp; Deli Inc | 11/02/2026 | SYS | LTR | L1 reminder mailed |
| 14-10971 | Leavitt Construction Inc | 10/27/2026 | SYS | LTR | L1 reminder mailed |
| 14-10972 | Sangamon Remodeling LLC | 10/28/2026 | SYS | LTR | L1 reminder mailed |
| 14-10995 | Arbor Lane Pizza Inc | 09/28/2026 | LT | CALL | inv copy sent, not rec'd first time |
| 14-11066 | Eggleston Warehouse Corp | 10/05/2026 | LT | CALL | autopay card expired, will update |
| 14-11098 | Ravenel Dry Cleaners | 08/03/2026 | SYS | LTR | L1 reminder mailed |
| 14-11098 | Ravenel Dry Cleaners | 08/19/2026 | JC | CALL | no ans, no VM |
| 14-11098 | Ravenel Dry Cleaners | 08/31/2026 | SYS | LTR | L2 past due notice mailed |
| 14-11098 | Ravenel Dry Cleaners | 09/25/2026 | JC | CALL | owner closing shop end of month, "will pay when I can" |
| 14-11098 | Ravenel Dry Cleaners | 09/30/2026 | JC | SVC | can pulled, acct closed at cust request |
| 14-11098 | Ravenel Dry Cleaners | 10/27/2026 | SYS | LTR | L3 final demand mailed cert + reg mail |
| 14-11098 | Ravenel Dry Cleaners | 11/10/2026 | JC | CALL | no ans |
| 14-11116 | Calumet Basin Park District | 10/15/2026 | LT | NOTE | Jun + Jul skipped on last voucher, copies sent to SR for board packet |
| 14-11118 | Back of the Yards Construction Inc | 10/08/2026 | LT | NOTE | extra pickup ordered, PO on file |
| 14-11118 | Back of the Yards Construction Inc | 11/16/2026 | SYS | LTR | L1 reminder mailed |
| 14-11211 | Newcastle Electric Inc | 10/27/2026 | AR | CALL | LVM A/P |
| 14-11320 | Kenwood Plumbing Co | 10/30/2026 | AR | CALL | owner will pay online, sent link |
| 14-11460 | Claremont Apartments LLC | 11/02/2026 | SYS | LTR | L1 reminder mailed |
| 14-11594 | Princeton Electric Inc | 10/29/2026 | JC | NOTE | cust changed A/P email, updated |
| 14-11594 | Princeton Electric Inc | 11/02/2026 | SYS | LTR | L1 reminder mailed |
| 14-11697 | Eggleston Construction Inc | 10/13/2026 | LT | NOTE | COI request fwd to Sales |
| 14-11697 | Eggleston Construction Inc | 10/29/2026 | LT | NOTE | can swap 4YD to 6YD eff next month |
| 14-11697 | Eggleston Construction Inc | 11/16/2026 | SYS | LTR | L1 reminder mailed |
| 14-11754 | Princeton Liquors Inc | 11/16/2026 | JC | CALL | A/P pays on 45 days, always has |
| 14-11818 | Brighton Construction Inc | 11/09/2026 | SYS | LTR | L1 reminder mailed |
| 14-11935 | Adams Park Construction Inc | 10/26/2026 | LT | NOTE | can swap 4YD to 6YD eff next month |
| 14-11935 | Adams Park Construction Inc | 11/16/2026 | SYS | LTR | L1 reminder mailed |
| 14-12055 | Homan Liquors Inc | 10/19/2026 | AR | NOTE | extra pickup ordered, PO on file |
| 14-12152 | Sangamon Tire Shop Inc | 11/02/2026 | JC | NOTE | W-9 sent per request |
| 14-12152 | Sangamon Tire Shop Inc | 11/02/2026 | SYS | LTR | L1 reminder mailed |
| 14-12208 | Mozart Construction Inc | 10/12/2026 | AR | CALL | autopay card expired, will update |
| 14-12259 | Leavitt Tire Shop Inc | 10/19/2026 | AR | NOTE | can swap 4YD to 6YD eff next month |
| 14-12294 | Summit Argo Diner Inc | 10/01/2026 | SYS | LTR | L1 reminder mailed |
| 14-12294 | Summit Argo Diner Inc | 10/26/2026 | JC | CALL | owner will stop by w/ check. told him we don't take pmts at yard |
| 14-12294 | Summit Argo Diner Inc | 11/02/2026 | SYS | LTR | L2 past due notice mailed |

… (511 more rows in the original file)

## D14\_CustMaster\_20261120.xlsx

[Open the file](inputs/D14_CustMaster_20261120.xlsx) · Excel workbook, 52 KB

**Sheet: CustMaster**

| Acct No | Legal Name | DBA | Entity | Class | Contact | Phone | Bill-To Address | City | State | ZIP | Service Address | LOB | Terms | Credit Limit | Acct Opened |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14-10231 | Peoria St Food &amp; Deli Inc |   | CORP | COM | Controller | (708) 555-0107 | 2215 S Wentworth Ave | Chicago | IL | 60616 | 2215 S Wentworth Ave | FL | N30 | 2500 | 2019-04-26 |
| 14-10326 | Maplewood Veterinary PC |   | CORP | COM | Owner | (773) 555-0131 | 3616 W 159th St | Markham | IL | 60428 | 3616 W 159th St | FL | N30 | 1000 | 2023-10-22 |
| 14-10340 | Mozart Auto Repair |   | SP | COM | Owner | (630) 555-0179 | 4511 S Kedzie Ave | Chicago | IL | 60632 | 4511 S Kedzie Ave | FL | N30 | 7500 | 2016-09-20 |
| 14-10377 | Brighton Dental PC |   | CORP | COM | A/P | (773) 555-0158 | 5221 W 73rd St | Bedford Park | IL | 60638 | 5221 W 73rd St | FL | N30 | 1500 | 2014-11-14 |
| 14-10459 | Wolcott Electric Inc |   | CORP | COM | Controller | (708) 555-0176 | 8364 S Harlem Ave | Bridgeview | IL | 60455 | 8364 S Harlem Ave | FL | N30 | 2500 | 2010-02-12 |
| 14-10589 | Francisco Ave Cleaners |   | SP | COM | Owner | (630) 555-0109 | 4079 S Archer Ave | Chicago | IL | 60632 | 4079 S Archer Ave | FL | N30 | 1000 | 2017-03-07 |
| 14-10590 | Oak Forest Cafe LLC |   | LLC | COM | Office Mgr | (312) 555-0163 | 1526 E 79th St | Chicago | IL | 60619 | 1526 E 79th St | FL | N30 | 2500 | 2025-06-04 |
| 14-10600 | Roseland Uniform &amp; Embroidery Inc |   | CORP | COM | Owner | (464) 555-0133 | 3309 W 111th St | Chicago | IL | 60655 | 3309 W 111th St | FL | N30 | 1500 | 2009-05-23 |
| 14-10602 | Avalon Park Pharmacy Inc |   | CORP | COM | Office Mgr | (773) 555-0175 | 7859 S Cottage Grove Ave | Chicago | IL | 60619 | 7859 S Cottage Grove Ave | FL | N30 | 1000 | 2015-04-05 |
| 14-10613 | Birchwood Printing Co |   | CORP | COM | Controller | (464) 555-0138 | 4701 S Ashland Ave | Chicago | IL | 60609 | 4701 S Ashland Ave | FL | N30 | 1000 | 2012-08-26 |
| 14-10682 | Hyacinth Child Care Center |   | NFP | COM | Office Mgr | (708) 555-0162 | 4820 S Kostner Ave | Chicago | IL | 60632 | 4820 S Kostner Ave | FL | N30 | 1500 | 2013-06-10 |
| 14-10796 | Oakdale Window Co |   | CORP | COM | A/P | (708) 555-0114 | 8113 S Harlem Ave | Bridgeview | IL | 60455 | 8113 S Harlem Ave | FL | N30 | 1000 | 2020-06-18 |
| 14-10825 | Blue Canary Lounge Inc |   | CORP | COM | A/P | (630) 555-0139 | 1476 E 79th St | Chicago | IL | 60619 | 1476 E 79th St | FL | N30 | 5000 | 2017-11-13 |
| 14-10872 | Englewood Roofing LLC |   | LLC | COM | A/P | (312) 555-0141 | 5298 W 65th St | Bedford Park | IL | 60638 | VARIOUS - JOB SITES | RO | N30 | 7500 | 2010-02-11 |
| 14-10878 | Beverly Crest Animal Clinic PC |   | CORP | COM | Office Mgr | (708) 555-0117 | 11051 S Western Ave | Chicago | IL | 60643 | 11051 S Western Ave | FL | N30 | 1500 | 2025-09-05 |
| 14-10914 | Englewood Properties LLC |   | LLC | COM | Owner | (773) 555-0163 | 10528 S Western Ave | Chicago | IL | 60643 | 10528 S Western Ave | FL | N30 | 1000 | 2011-04-08 |
| 14-10917 | Paulina Printing Co |   | CORP | COM | A/P | (773) 555-0176 | 4364 S Kedzie Ave | Chicago | IL | 60632 | 4364 S Kedzie Ave | FL | N30 | 1000 | 2022-04-24 |
| 14-10936 | Harlow Elementary School District 142 - Annex |   | GOV | GOV | Finance Office | (872) 555-0173 | 8326 S Cottage Grove Ave | Chicago | IL | 60619 | 8326 S Cottage Grove Ave | FL | N30 | 5000 | 2016-12-05 |
| 14-10943 | Springfield Ave Food &amp; Deli Inc |   | CORP | COM | Controller | (773) 555-0146 | 5209 S Ashland Ave | Chicago | IL | 60609 | 5209 S Ashland Ave | FL | N30 | 5000 | 2013-05-17 |
| 14-10967 | Ingleside Roofing LLC |   | LLC | COM | Owner | (708) 555-0190 | 1228 E 79th St | Chicago | IL | 60619 | VARIOUS - JOB SITES | RO | N30 | 1500 | 2016-07-01 |
| 14-10971 | Leavitt Construction Inc |   | CORP | COM | A/P | (872) 555-0197 | 2224 S Wentworth Ave | Chicago | IL | 60616 | VARIOUS - JOB SITES | RO | N30 | 5000 | 2023-09-17 |
| 14-10972 | Sangamon Remodeling LLC |   | LLC | COM | Office Mgr | (312) 555-0164 | 10683 S Western Ave | Chicago | IL | 60643 | VARIOUS - JOB SITES | RO | N30 | 10000 | 2014-01-06 |
| 14-10995 | Arbor Lane Pizza Inc |   | CORP | COM | A/P | (708) 555-0145 | 5608 S Pulaski Rd | Chicago | IL | 60629 | 5608 S Pulaski Rd | FL | N30 | 1500 | 2009-05-11 |
| 14-11019 | Stewart Apartments LLC |   | LLC | COM | Owner | (630) 555-0138 | 5721 S Halsted St | Chicago | IL | 60621 | 5721 S Halsted St | FL | N30 | 1000 | 2014-10-18 |
| 14-11066 | Eggleston Warehouse Corp |   | CORP | COM | Controller | (464) 555-0153 | 4651 S Kostner Ave | Chicago | IL | 60632 | 4651 S Kostner Ave | FL | N30 | 1000 | 2020-05-27 |
| 14-11077 | Drexel Logistics LLC |   | LLC | COM | A/P | (630) 555-0184 | 3029 W 63rd St | Chicago | IL | 60629 | 3029 W 63rd St | FL | N30 | 1500 | 2018-11-17 |
| 14-11098 | Ravenel Dry Cleaners |   | SP | COM | Owner | (773) 555-0144 | 896 E 79th St | Chicago | IL | 60619 | 896 E 79th St | FL | N30 | 2500 | 2021-07-03 |
| 14-11116 | Calumet Basin Park District |   | GOV | GOV | Finance Office | (312) 555-0101 | 9613 S Ewing Ave | Chicago | IL | 60617 | 9613 S Ewing Ave | FL | N30 | 7500 | 2024-07-26 |
| 14-11118 | Back of the Yards Construction Inc |   | CORP | COM | A/P | (773) 555-0199 | 6114 W 73rd St | Bedford Park | IL | 60638 | VARIOUS - JOB SITES | RO | N30 | 7500 | 2013-03-09 |
| 14-11211 | Newcastle Electric Inc |   | CORP | COM | A/P | (464) 555-0120 | 9927 S Ewing Ave | Chicago | IL | 60617 | 9927 S Ewing Ave | FL | N30 | 1500 | 2011-08-05 |
| 14-11224 | Woodlawn Furniture Inc |   | CORP | COM | A/P | (872) 555-0160 | 3303 W 111th St | Chicago | IL | 60655 | 3303 W 111th St | FL | N30 | 1000 | 2025-10-10 |
| 14-11269 | Sacramento Tire Shop Inc |   | CORP | COM | Controller | (630) 555-0125 | 6481 W 73rd St | Bedford Park | IL | 60638 | 6481 W 73rd St | FL | N30 | 1500 | 2019-08-17 |
| 14-11320 | Kenwood Plumbing Co |   | CORP | COM | A/P | (312) 555-0194 | 5713 W 95th St | Oak Lawn | IL | 60453 | 5713 W 95th St | FL | N30 | 1500 | 2014-01-27 |
| 14-11340 | Throop Supply Co |   | CORP | COM | Controller | (773) 555-0191 | 4716 S Kedzie Ave | Chicago | IL | 60632 | 4716 S Kedzie Ave | FL | N30 | 2500 | 2009-01-07 |
| 14-11398 | Mozart Baptist Church |   | NFP | COM | Office Mgr | (773) 555-0104 | 5662 W 73rd St | Bedford Park | IL | 60638 | 5662 W 73rd St | FL | N30 | 1000 | 2018-06-02 |
| 14-11460 | Claremont Apartments LLC |   | LLC | COM | Controller | (464) 555-0102 | 1721 W 47th St | Chicago | IL | 60609 | 1721 W 47th St | FL | N30 | 2500 | 2014-05-11 |
| 14-11474 | Seeley Cleaners |   | SP | COM | Owner | (773) 555-0123 | 4413 S Archer Ave | Chicago | IL | 60632 | 4413 S Archer Ave | FL | N30 | 2500 | 2021-11-02 |
| 14-11594 | Princeton Electric Inc |   | CORP | COM | Controller | (773) 555-0167 | 3222 S Halsted St | Chicago | IL | 60608 | 3222 S Halsted St | FL | N30 | 1000 | 2011-02-06 |
| 14-11697 | Eggleston Construction Inc |   | CORP | COM | A/P | (464) 555-0132 | 5599 S Halsted St | Chicago | IL | 60621 | VARIOUS - JOB SITES | RO | N30 | 10000 | 2023-04-19 |
| 14-11754 | Princeton Liquors Inc |   | CORP | COM | Owner | (872) 555-0193 | 4694 S Kostner Ave | Chicago | IL | 60632 | 4694 S Kostner Ave | FL | N30 | 1500 | 2017-06-12 |
| 14-11818 | Brighton Construction Inc |   | CORP | COM | Controller | (630) 555-0131 | 4688 S Ashland Ave | Chicago | IL | 60609 | VARIOUS - JOB SITES | RO | N30 | 5000 | 2017-07-13 |
| 14-11935 | Adams Park Construction Inc |   | CORP | COM | Owner | (708) 555-0118 | 6375 S Pulaski Rd | Chicago | IL | 60629 | VARIOUS - JOB SITES | RO | N30 | 5000 | 2017-08-11 |
| 14-11967 | Columbus Ave Cafe LLC |   | LLC | COM | Office Mgr | (773) 555-0122 | 4688 S Archer Ave | Chicago | IL | 60632 | 4688 S Archer Ave | FL | N30 | 2500 | 2011-07-22 |
| 14-11968 | Adams Park Properties LLC |   | LLC | COM | A/P | (630) 555-0114 | 3432 W 63rd St | Chicago | IL | 60629 | 3432 W 63rd St | FL | N30 | 1500 | 2018-01-28 |
| 14-12055 | Homan Liquors Inc |   | CORP | COM | A/P | (464) 555-0156 | 3273 S Halsted St | Chicago | IL | 60608 | 3273 S Halsted St | FL | N30 | 7500 | 2010-07-06 |
| 14-12119 | Homan Warehouse Corp |   | CORP | COM | Controller | (708) 555-0188 | 10652 S Torrence Ave | Chicago | IL | 60617 | 10652 S Torrence Ave | FL | N30 | 1000 | 2012-12-13 |
| 14-12152 | Sangamon Tire Shop Inc |   | CORP | COM | Office Mgr | (773) 555-0143 | 4027 S Archer Ave | Chicago | IL | 60632 | 4027 S Archer Ave | FL | N30 | 5000 | 2022-11-28 |
| 14-12208 | Mozart Construction Inc |   | CORP | COM | Office Mgr | (872) 555-0181 | 5037 S Ashland Ave | Chicago | IL | 60609 | 5037 S Ashland Ave | FL | N30 | 1500 | 2015-01-27 |
| 14-12259 | Leavitt Tire Shop Inc |   | CORP | COM | Controller | (630) 555-0183 | 8055 S Cottage Grove Ave | Chicago | IL | 60619 | 8055 S Cottage Grove Ave | FL | N30 | 1500 | 2017-08-12 |
| 14-12294 | Summit Argo Diner Inc |   | CORP | COM | A/P | (464) 555-0118 | 6117 S Archer Ave | Chicago | IL | 60638 | 6117 S Archer Ave | FL | N30 | 7500 | 2015-09-23 |
| 14-12428 | Ogden Furniture Inc |   | CORP | COM | A/P | (630) 555-0116 | 9710 S Ewing Ave | Chicago | IL | 60617 | 9710 S Ewing Ave | FL | N30 | 7500 | 2014-09-24 |
| 14-12553 | Calumet Harbor Tire Shop Inc |   | CORP | COM | A/P | (464) 555-0155 | 4219 S Archer Ave | Chicago | IL | 60632 | 4219 S Archer Ave | FL | N30 | 2500 | 2025-09-07 |
| 14-12559 | Leavitt Florist |   | SP | COM | Owner | (708) 555-0139 | 4198 S Archer Ave | Chicago | IL | 60632 | 4198 S Archer Ave | FL | N30 | 1500 | 2017-07-22 |
| 14-12561 | Francisco Ave Properties LLC |   | LLC | COM | Office Mgr | (708) 555-0184 | 3478 W 111th St | Chicago | IL | 60655 | 3478 W 111th St | FL | N30 | 1500 | 2013-01-05 |
| 14-12573 | Princeton Baptist Church |   | NFP | COM | Office Mgr | (464) 555-0125 | 7564 S Cottage Grove Ave | Chicago | IL | 60619 | 7564 S Cottage Grove Ave | FL | N30 | 2500 | 2009-06-23 |
| 14-12638 | Yates Roofing LLC |   | LLC | COM | Controller | (872) 555-0142 | 6052 S Archer Ave | Chicago | IL | 60638 | VARIOUS - JOB SITES | RO | N30 | 7500 | 2020-12-13 |
| 14-12723 | Baylor Properties LLC |   | LLC | COM | Controller | (708) 555-0175 | 1875 W 47th St | Chicago | IL | 60609 | 1875 W 47th St | FL | N30 | 1500 | 2019-08-02 |
| 14-12751 | Northfork Interiors LLC |   | LLC | COM | A/P | (464) 555-0136 | 3617 W 63rd St | Chicago | IL | 60629 | VARIOUS - JOB SITES | RO | N30 | 7500 | 2016-09-09 |
| 14-12766 | Jeffery Machine Works Inc |   | CORP | COM | A/P | (872) 555-0168 | 5770 W 95th St | Oak Lawn | IL | 60453 | 5770 W 95th St | FL | N30 | 1500 | 2020-05-03 |

… (358 more rows and more columns in the original file)

## DunmoreHale\_Placement\_Template\_v4-2.xlsx

[Open the file](inputs/DunmoreHale_Placement_Template_v4-2.xlsx) · Excel workbook, 8 KB

**Sheet: PLACEMENT**

| CLIENT\_CODE | BATCH\_ID | CLIENT\_ACCT\_NO | DEBTOR\_LEGAL\_NAME | DBA | ENTITY\_TYPE | CONTACT | PHONE | BILL\_ADDR | CITY | STATE | ZIP | SERVICE\_ADDR | OLDEST\_DUE\_DATE | LAST\_PMT\_DATE | LAST\_PMT\_AMT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: DETAIL**

| CLIENT\_ACCT\_NO | DOC\_NO | DOC\_TYPE | DOC\_DATE | DUE\_DATE | DESCRIPTION | ORIG\_AMT | AMT\_PLACED |
|---|---|---|---|---|---|---|---|

**Sheet: FIELD GUIDE**

| Dunmore Hale Commercial Recovery |   |   |
|---|---|---|
| New placement template, commercial accounts. Version 4.2 |   |   |
| One row per account on PLACEMENT. One row per open item on DETAIL. Do not rename, move or add columns on either tab. No formulas, values only. |   |   |
| Save as: client code \_ year and month \_ PLACEMENT.xlsx (example: PGW-014\_202611\_PLACEMENT.xlsx) |   |   |
| PLACEMENT field | What goes in it | Required |
| CLIENT\_CODE | PGW-014 for this district | Y |
| BATCH\_ID | Client code, hyphen, year and month placed: PGW-014-202611 | Y |
| CLIENT\_ACCT\_NO | Your account number, as it appears on your statements | Y |
| DEBTOR\_LEGAL\_NAME | Legal name, not trade name | Y |
| DBA | Trade name if different | N |
| ENTITY\_TYPE | CORP, LLC, SP, NFP | Y |
| CONTACT | Name or title | N |
| PHONE | 10 digits, no punctuation. Last known number, even if disconnected | Y |
| BILL\_ADDR | Street address or PO box | Y |
| CITY |   | Y |
| STATE | 2 letters | Y |
| ZIP | 5 digits, text | Y |
| SERVICE\_ADDR | If different from billing | N |
| OLDEST\_DUE\_DATE | YYYY-MM-DD. Due date of the oldest invoice placed | Y |
| LAST\_PMT\_DATE | YYYY-MM-DD. Last payment that cleared | Y |
| LAST\_PMT\_AMT | Amount of that payment | Y |
| PRINCIPAL | Invoices, after credits | Y |
| LATE\_CHGS\_FEES | Late charges and returned-check fees | Y |
| TOTAL\_PLACED | PRINCIPAL + LATE\_CHGS\_FEES | Y |
| DISPUTED\_NOT\_PLACED | Amount in open dispute that you are keeping. 0.00 if none | Y |
| FINAL\_DEMAND\_DATE | YYYY-MM-DD. Date your final demand was mailed | Y |
| MAIL\_RETURN | Y if USPS returned mail as undeliverable (vacant, moved, no such number). Otherwise N, including refused or unclaimed certified mail | Y |
| REMARKS | 120 characters max. Anything our collector should know before the first call | N |
| DETAIL field | What goes in it | Required |
| CLIENT\_ACCT\_NO | Must match a row on PLACEMENT | Y |
| DOC\_NO | Invoice or charge number | Y |
| DOC\_TYPE | INV or LC | Y |
| DOC\_DATE | YYYY-MM-DD | Y |
| DUE\_DATE | YYYY-MM-DD | Y |
| DESCRIPTION |   | N |
| ORIG\_AMT | Original amount | Y |
| AMT\_PLACED | Amount still owed after credits. Rows for an account must add to its TOTAL\_PLACED | Y |
