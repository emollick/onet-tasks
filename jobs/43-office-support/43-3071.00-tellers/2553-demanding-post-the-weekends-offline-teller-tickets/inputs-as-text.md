# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CS-118\_Offline\_Batch\_Layout\_and\_Receipts.docx

[Open the file](inputs/CS-118_Offline_Batch_Layout_and_Receipts.docx) · Word document, 38 KB

**Piedmont Rail & Freight Employees Credit Union**

Offline Batch Layout and Receipts

Core Systems note CS-118, version 4. Jacqueline Ryan. For use with OfflineBatch_template.xlsx.

##### 1. How the host reads the file

- One workbook, three sheets: POST, ITEMS, HOLDS. Keep the column order in the template. Plain values, no formulas. Dates as mm/dd/yyyy, times as 24-hour hh:mm.

- POST takes one line per share touched. A transfer is two lines, out then in, with the same ticket number. Everything else is one line. Lines post strictly in SEQ order. SEQ starts at 1 and runs by business date, then by the actual date and time of the transaction, across all windows.

- Holds release at the start of the release date, before that day's lines post.

- Opening balances for the batch are the ones in the core extract.

##### 2. POST

| Column                                | What goes in it                                                                                                                                                                                                        |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TICKET                                | OT-7 ticket number.                                                                                                                                                                                                    |
| TRAN_DATE, TRAN_TIME                  | When the member was at the window.                                                                                                                                                                                     |
| BUS_DATE                              | Business date the line posts to.                                                                                                                                                                                       |
| WINDOW                                | W1, W2 or W3.                                                                                                                                                                                                          |
| MEMBER, SHARE                         | The member and share the line posts to. For OUC, the member the check is drawn on. SHARE is blank if no share is touched.                                                                                              |
| TCODE                                 | DEP deposit. WDL cash withdrawal. TFR transfer. CKC check cashed for a member, drawn elsewhere. OUC our own check cashed. CCK cashier's check sold. MOS money orders sold. XCH cash exchange. ICN IRA in. IDS IRA out. |
| CASH_IN, CHECK_IN, CASH_OUT, ITEM_OUT | Cash received, checks received, cash paid, cashier's check or money orders issued. Positive amounts. For an exchange fill both cash columns.                                                                           |
| AMOUNT                                | Net effect on the share, signed. Zero where no share is touched.                                                                                                                                                       |
| IRA_TYPE                              | ICN only. C contribution, R 60-day rollover, D direct rollover from an employer plan, T trustee transfer.                                                                                                              |
| IRA_YEAR                              | Type C only.                                                                                                                                                                                                           |
| DIST_CODE                             | IDS only. IRS Form 1099-R box 7 code.                                                                                                                                                                                  |
| OVR                                   | Y on a line that takes the share's available balance below zero. Without it the host rejects the line. Blank otherwise.                                                                                                |
| CTR_GRP                               | A letter, the same on every ticket that goes on one currency transaction report. Blank if none.                                                                                                                        |
| MIL                                   | Y if the ticket goes on the monetary instrument log. Blank otherwise.                                                                                                                                                  |
| BAL_PRT                               | Y prints the share balances on the receipt, N leaves them off. Blank if no share is touched.                                                                                                                           |
| LEDGER, AVAIL                         | Share ledger and available balance right after the line posts, with this ticket's holds in place. Available is ledger less unreleased holds. The host compares these and stops on a difference.                        |

##### 3. ITEMS

One line per check deposited or cashed: ticket, item number, serial, amount, and class. Class N is a check Regulation CC makes next-day, as it was deposited. Class R is everything else. Leave class blank on cashed checks. A check of ours that is deposited clears against the drawer in item processing that night, so do not debit the drawer. A check of ours that is cashed debits the drawer on the OUC line.

##### 4. HOLDS

One line for each amount and release date. A ticket can have several. Reason codes are in the Teller Desk Procedures, section 4.3.

##### 5. Receipts

The receipt printer feeds off the host, so for an offline batch the receipts are made up alongside it, one per ticket, in ticket order. The numbers must be the ones in the batch. Each receipt shows:

- Credit union name, Main Branch, ticket number, window

- Actual date and time, and the business date

- Last three digits of the member number. No full member number and no date of birth

- Cash in, each check, cash out, any check or money order issued

- The share or shares touched and the net amount to each

- IRA contribution type and year, or that it is an IRA distribution

- Check money not yet available: each amount and the date it is available

- Ledger and available balance after the transaction, following BAL_PRT

Up to four to a letter page is fine. A receipt goes to whoever stood at the window. Heather has their addresses from the claim stubs, so leave addresses off.

## OfflineBatch\_template.xlsx

[Open the file](inputs/OfflineBatch_template.xlsx) · Excel workbook, 7 KB

**Sheet: POST**

| SEQ | TICKET | TRAN\_DATE | TRAN\_TIME | BUS\_DATE | WINDOW | MEMBER | SHARE | TCODE | CASH\_IN | CHECK\_IN | CASH\_OUT | ITEM\_OUT | AMOUNT | IRA\_TYPE | IRA\_YEAR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (more columns in the original file)

**Sheet: ITEMS**

| TICKET | ITEM | SERIAL | AMOUNT | CLASS |
|---|---|---|---|---|

**Sheet: HOLDS**

| TICKET | MEMBER | SHARE | AMOUNT | RELEASE | REASON |
|---|---|---|---|---|---|

## Teller\_Desk\_Procedures\_2026-09.docx

[Open the file](inputs/Teller_Desk_Procedures_2026-09.docx) · Word document, 38 KB

**Piedmont Rail & Freight Employees Credit Union**

Teller Desk Procedures

Desk copy, sections 4, 6 and 7. Revised September 14, 2026. Owner: Carolyn Bradley, Branch Operations. Questions on section 6 go to Charles Hernandez, BSA Officer.

##### 4.1 Cut-off and business date

Teller cut-off at all branches is 4:00 pm, Monday to Friday. Work taken after 4:00 pm, and all Saturday work, belongs to the next business day. Members are told this on the lobby card and in the account agreement. The business date governs posting, availability and cash reporting.

##### 4.2 Check deposits

Regulation CC sets how fast we must give members their money. Our disclosed policy is to take the full time the regulation allows, and to use an exception hold wherever the regulation gives us one and the facts support it (Board resolution 2023-14, after the 2022 losses). We never go past what the regulation allows. Dollar amounts are the ones in force on the day of deposit.

We run every share the same way. Savings, money market and IRA shares get the same schedule as share drafts.

Cash and transfers between shares are available at once. No check money is available on the day of deposit. Next-day money is entered as a hold that releases the next business day, then the second-day money, then any exception or new-account hold.

Where the regulation works from a daily dollar amount, use it up in the order the deposits were taken. Where a deposit has both next-day and regular checks, count the next-day checks toward the large-deposit amount first.

Cash back on a deposit comes off the earliest-available money in that deposit.

Exception holds release on the seventh business day after the day of deposit. New-account holds release on the ninth.

##### 4.3 Hold reason codes

| Code | Use                                      |
|------|------------------------------------------|
| NX   | Available the next business day          |
| SC   | Available the second business day        |
| NA   | New account                              |
| LD   | Large deposit                            |
| RD   | Redeposited check                        |
| RO   | Repeated overdrafts                      |
| RC   | Reasonable cause to doubt collectibility |
| EC   | Emergency conditions                     |

The receipt is the only hold notice a member gets from us. We do not send a separate form.

##### 4.4 Cashier's checks and money orders

Either may be bought with cash or from a share. Our money orders are capped at \$1,000 each. Cash purchases are for members only.

##### 6.1 Currency and monetary instruments

BSA prepares currency transaction reports and keeps the monetary instrument log from the flags on the teller record, so the flags have to be right. Flag under 31 CFR Part 1010. The BSA Officer reviews every flag, and takes referrals of anything that looks odd, by phone or in person. Nothing about reporting is said or printed to a member.

##### 6.2 Nonmember check cashing

We cash checks drawn on our own members for a nonmember payee with a current driver license or passport. Checks on other institutions are cashed for members only, and nothing posts to the member's shares.

##### 7.1 When the host is down

Tellers write one OT-7 ticket for each transaction, in pad order, and give the member the claim stub. Limits stay as normal. Cash out of \$1,500 or more, or an IRA payout, needs a supervisor's initials: BF (Benjamin Freeman) or CB (Carolyn Bradley). Tellers have no balances while the host is down.

##### 7.2 When the host comes back

One person enters all the tickets in one batch, using the layout from Core Systems, and produces a receipt for each ticket. Paper tickets and check images are kept with the batch for five years.

##### 7.3 IRAs on the batch

IRA lines carry the contribution type and year, or the IRS distribution code. The host does not test contribution years, contribution limits or ages. Tax forms for the year are built straight from what is entered.

## check\_images\_1218-1219.pdf

[Open the file](inputs/check_images_1218-1219.pdf) · PDF, 630 KB

```
--- page 1 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 1 of 13

--- page 2 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 2 of 13

--- page 3 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 3 of 13

--- page 4 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 4 of 13

--- page 5 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 5 of 13

--- page 6 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 6 of 13

--- page 7 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 7 of 13

--- page 8 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 8 of 13

--- page 9 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 9 of 13

--- page 10 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 10 of 13

--- page 11 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 11 of 13

--- page 12 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 12 of 13

--- page 13 of 13 ---
Item capture - checks taken on offline tickets 12/18 and 12/19/2026   page 13 of 13
```

## core\_extract\_20261218\_1106.xlsx

[Open the file](inputs/core_extract_20261218_1106.xlsx) · Excel workbook, 21 KB

**Sheet: MEMBERS**

| Core extract - members with activity 12/18 or an offline ticket - as of 12/18/2026 11:06:12 |   |   |   |   |   |
|---|---|---|---|---|---|
| MEMBER | TITLE | OWNERSHIP | MEMBER\_SINCE | NEG\_DAYS\_6M | REMARKS |
| 100862 | June Abernathy | Individual | 1972-10-19 | 0 |   |
| 101933 | Walter Pruitt | Individual | 1978-02-14 | 0 | RRB annuitant |
| 102274 | Beatrice Coble | Individual | 1979-11-11 | 0 | RMD; W-4R on file: 0% |
| 103146 | Mavis Trull | Joint | 1981-03-03 | 0 |   |
| 104417 | Gerald Whitlow | Individual | 1991-06-02 | 0 |   |
| 104903 | Wayne Hinson | Individual | 1992-09-13 | 0 |   |
| 105528 | Eugene Pickard | Individual | 1984-07-07 | 0 |   |
| 105991 | Roy Penninger | Individual | 1984-09-20 | 0 |   |
| 106072 | Alton Meeks | Individual | 1984-12-12 | 0 |   |
| 107188 | Arlene Stowe | Individual | 1985-03-14 | 0 |   |
| 107731 | Harold Beasley | Individual | 1986-05-17 | 0 |   |
| 108419 | Colleen Hargett | Individual | 1989-04-24 | 0 | W-4R on file: 0% |
| 109265 | Priscilla Yount | Individual | 1993-09-08 | 0 |   |
| 109948 | Gwen Faircloth | Individual | 1995-07-14 | 0 |   |
| 110146 | Elaine Dockery | Individual | 1996-08-12 | 0 |   |
| 110873 | Carl &amp; Denise Ritter | Joint | 1998-01-19 | 0 |   |
| 111390 | Grace Overcash | Individual | 2000-06-30 | 0 |   |
| 111672 | Glenda Moose | Individual | 2000-10-10 | 0 |   |
| 112259 | Sandra Lockhart | Individual | 2002-02-27 | 0 |   |
| 112804 | Raymond Kiser | Individual | 2002-10-01 | 0 |   |
| 113319 | Danny Fulk | Individual | 2004-01-29 | 0 |   |
| 113842 | Cynthia Barrow | Individual | 2004-10-22 | 0 |   |
| 114725 | Curtis Nance | Individual | 2005-08-26 | 0 |   |
| 115097 | Lorna Vickers | Individual | 2005-11-30 | 0 |   |
| 115860 | Norma Keever | Individual | 2006-05-24 | 0 |   |
| 116380 | Angela Norwood | Individual | 2007-03-15 | 0 |   |
| 116947 | Lila Brandt | Joint | 2007-07-09 | 0 |   |
| 117283 | Teresa Huffman | Individual | 2007-12-04 | 0 |   |
| 117508 | Wesley J. Trull | Individual | 2008-05-05 | 0 |   |
| 118206 | Renee Stroud | Individual | 2011-04-18 | 1 |   |
| 118751 | Ruben Castellano | Individual | 2011-09-02 | 0 |   |
| 119027 | Juanita Sparks | Individual | 2008-03-31 | 0 |   |
| 119644 | Nathan Broome | Individual | 2008-12-01 | 0 |   |
| 119905 | Victor Laney | Individual | 2009-02-18 | 0 |   |
| 120518 | Marvin L. Teague | Individual | 2009-03-09 | 0 |   |
| 120992 | Reginald Poole | Individual | 2009-10-13 | 0 |   |
| 121350 | Samuel Ogle | Individual | 2010-04-07 | 0 |   |
| 121976 | Rosa Villalobos | Individual | 2010-06-12 | 0 |   |
| 122143 | Faye Linker | Individual | 2010-12-20 | 0 |   |
| 122487 | Paige Rhyne | Individual | 2011-06-27 | 1 |   |
| 122760 | Luis Andrade | Individual | 2011-08-08 | 0 |   |
| 123015 | Jerome Blackmon | Individual | 2014-06-06 | 0 |   |
| 123588 | Bernadette Cole | Individual | 2012-02-21 | 0 |   |
| 124022 | Omar Haddad | Individual | 2013-08-22 | 0 |   |
| 124391 | Janelle Fitch | Individual | 2013-09-19 | 0 |   |
| 124866 | Desmond Ayers | Individual | 2014-01-08 | 0 |   |
| 125120 | Curtis Nantz | Individual | 2014-11-03 | 0 |   |
| 125407 | Lester Quick | Individual | 2015-03-24 | 5 |   |
| 125934 | Owen Lassiter | Individual | 2015-07-30 | 0 | I22: decedent Ruth Lassiter, d. 02/2024. W-4R on file: 0% |
| 126018 | Alicia Monroe | Individual | 2015-11-16 | 4 |   |
| 126307 | Leon Stamey | Individual | 2016-05-10 | 2 |   |
| 126650 | Marcus Dill | Individual | 2016-08-03 | 3 |   |
| 127415 | Ivy Chandler | Individual | 2017-10-04 | 1 |   |
| 127722 | Trent Sizemore | Individual | 2017-12-15 | 0 |   |
| 127969 | Bruce Tillery | Individual | 2018-02-05 | 7 |   |
| 128102 | Sheila Rourke | Individual | 2018-04-11 | 2 |   |
| 128533 | Dewey Mull | Individual | 2018-09-25 | 3 |   |
| 128874 | Hector Salinas | Individual | 2019-01-25 | 2 |   |

… (18 more rows in the original file)

**Sheet: PEOPLE**

| Core extract - members with activity 12/18 or an offline ticket - as of 12/18/2026 11:06:12 |   |   |   |
|---|---|---|---|
| MEMBER | NAME | ROLE | DOB |
| 100862 | June Abernathy | Primary | 1941-09-14 |
| 100862 | Kyle Abernathy | POD beneficiary | 1970-02-03 |
| 101933 | Walter Pruitt | Primary | 1949-01-30 |
| 102274 | Beatrice Coble | Primary | 1951-02-13 |
| 103146 | Mavis Trull | Primary | 1947-10-01 |
| 103146 | Wesley J. Trull | Joint owner | 1977-05-11 |
| 104417 | Gerald Whitlow | Primary | 1958-03-11 |
| 104903 | Wayne Hinson | Primary | 1956-02-25 |
| 105528 | Eugene Pickard | Primary | 1955-04-02 |
| 105991 | Roy Penninger | Primary | 1953-07-26 |
| 106072 | Alton Meeks | Primary | 1951-09-09 |
| 107188 | Arlene Stowe | Primary | 1950-05-08 |
| 107731 | Harold Beasley | Primary | 1952-08-14 |
| 108419 | Colleen Hargett | Primary | 1967-06-20 |
| 109265 | Priscilla Yount | Primary | 1960-10-10 |
| 109265 | Dale Yount | POD beneficiary | 1958-06-29 |
| 109948 | Gwen Faircloth | Primary | 1971-08-26 |
| 110146 | Elaine Dockery | Primary | 1956-01-09 |
| 110873 | Carl Ritter | Primary | 1961-07-30 |
| 110873 | Denise Ritter | Joint owner | 1964-04-19 |
| 111390 | Grace Overcash | Primary | 1959-12-29 |
| 111672 | Glenda Moose | Primary | 1948-08-17 |
| 112259 | Sandra Lockhart | Primary | 1963-09-03 |
| 112804 | Raymond Kiser | Primary | 1954-04-12 |
| 113319 | Danny Fulk | Primary | 1970-07-04 |
| 113842 | Cynthia Barrow | Primary | 1971-12-05 |
| 114725 | Curtis Nance | Primary | 1965-01-05 |
| 115097 | Lorna Vickers | Primary | 1966-02-08 |
| 115860 | Norma Keever | Primary | 1957-09-18 |
| 116380 | Angela Norwood | Primary | 1973-06-06 |
| 116947 | Lila Brandt | Primary | 1969-03-13 |
| 116947 | Neil Brandt | Joint owner | 1967-01-21 |
| 117283 | Teresa Huffman | Primary | 1975-06-18 |
| 117508 | Wesley J. Trull | Primary | 1977-05-11 |
| 118206 | Renee Stroud | Primary | 1984-09-27 |
| 118751 | Ruben Castellano | Primary | 1980-06-02 |
| 119027 | Juanita Sparks | Primary | 1970-02-26 |
| 119644 | Nathan Broome | Primary | 1979-03-28 |
| 119905 | Victor Laney | Primary | 1981-10-26 |
| 120518 | Marvin L. Teague | Primary | 1969-05-23 |
| 120992 | Reginald Poole | Primary | 1974-03-03 |
| 121350 | Samuel Ogle | Primary | 1965-04-25 |
| 121976 | Rosa Villalobos | Primary | 1979-08-21 |
| 122143 | Faye Linker | Primary | 1976-11-11 |
| 122487 | Paige Rhyne | Primary | 1990-01-31 |
| 122760 | Luis Andrade | Primary | 1968-12-17 |
| 123015 | Jerome Blackmon | Primary | 1978-10-18 |
| 123588 | Bernadette Cole | Primary | 1986-07-07 |
| 124022 | Omar Haddad | Primary | 1984-06-27 |
| 124391 | Janelle Fitch | Primary | 1981-02-02 |
| 124866 | Desmond Ayers | Primary | 1982-08-31 |
| 125120 | Curtis Nantz | Primary | 1976-04-04 |
| 125407 | Lester Quick | Primary | 1968-02-19 |
| 125934 | Owen Lassiter | Primary | 1985-06-15 |
| 126018 | Alicia Monroe | Primary | 1982-04-30 |
| 126307 | Leon Stamey | Primary | 1992-03-17 |
| 126650 | Marcus Dill | Primary | 1990-07-19 |
| 127415 | Ivy Chandler | Primary | 1988-11-25 |

… (25 more rows in the original file)

**Sheet: SHARES**

| Core extract - members with activity 12/18 or an offline ticket - as of 12/18/2026 11:06:12 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| MEMBER | SHARE | DESCRIPTION | OPENED | LEDGER | HOLDS | AVAILABLE | CONTRIB\_2025 | CONTRIB\_2026 |
| 100862 | S01 | Regular savings | 1972-10-19 | 22105.4 | 0 | 22105.4 |   |   |
| 100862 | D10 | Share draft (checking) | 1972-10-19 | 1380.94 | 0 | 1380.94 |   |   |
| 101933 | S01 | Regular savings | 1978-02-14 | 5210.08 | 0 | 5210.08 |   |   |
| 101933 | D10 | Share draft (checking) | 1978-02-14 | 1127.64 | 0 | 1127.64 |   |   |
| 102274 | S01 | Regular savings | 1979-11-11 | 3055.66 | 0 | 3055.66 |   |   |
| 102274 | I20 | Traditional IRA | 1990-04-04 | 64310.9 | 0 | 64310.9 | 0 | 0 |
| 103146 | S01 | Regular savings | 1981-03-03 | 9620.51 | 0 | 9620.51 |   |   |
| 103146 | D10 | Share draft (checking) | 1981-03-03 | 1402.88 | 0 | 1402.88 |   |   |
| 104417 | S01 | Regular savings | 1991-06-02 | 1208.55 | 0 | 1208.55 |   |   |
| 104417 | D10 | Share draft (checking) | 1991-06-02 | 866.31 | 0 | 866.31 |   |   |
| 104903 | S01 | Regular savings | 1992-09-13 | 880.12 | 0 | 880.12 |   |   |
| 104903 | D10 | Share draft (checking) | 1992-09-13 | 2407.35 | 0 | 2407.35 |   |   |
| 105528 | S01 | Regular savings | 1984-07-07 | 640 | 0 | 640 |   |   |
| 105528 | D10 | Share draft (checking) | 1984-07-07 | 3022.87 | 0 | 3022.87 |   |   |
| 105991 | S01 | Regular savings | 1984-09-20 | 7720.14 | 0 | 7720.14 |   |   |
| 106072 | S01 | Regular savings | 1984-12-12 | 2204.18 | 0 | 2204.18 |   |   |
| 106072 | D10 | Share draft (checking) | 1984-12-12 | 359.66 | 0 | 359.66 |   |   |
| 107188 | S01 | Regular savings | 1985-03-14 | 4120.66 | 0 | 4120.66 |   |   |
| 107188 | D10 | Share draft (checking) | 1985-03-14 | 988.17 | 512.4 | 475.77 |   |   |
| 107731 | S01 | Regular savings | 1986-05-17 | 902.71 | 0 | 902.71 |   |   |
| 107731 | S05 | Money market | 1999-01-12 | 31480.9 | 0 | 31480.9 |   |   |
| 108419 | S01 | Regular savings | 1989-04-24 | 733.9 | 0 | 733.9 |   |   |
| 108419 | I20 | Traditional IRA | 2001-03-16 | 48115.3 | 0 | 48115.3 | 0 | 0 |
| 109265 | S01 | Regular savings | 1993-09-08 | 12044.2 | 0 | 12044.2 |   |   |
| 109265 | D10 | Share draft (checking) | 1993-09-08 | 2310.55 | 0 | 2310.55 |   |   |
| 109948 | S01 | Regular savings | 1995-07-14 | 2890.05 | 0 | 2890.05 |   |   |
| 109948 | I20 | Traditional IRA | 2003-04-11 | 73402.2 | 0 | 73402.2 | 7000 | 6900 |
| 110146 | S01 | Regular savings | 1996-08-12 | 500 | 0 | 500 |   |   |
| 110146 | S05 | Money market | 2006-02-02 | 27640.3 | 0 | 27640.3 |   |   |
| 110873 | S01 | Regular savings | 1998-01-19 | 3318.94 | 0 | 3318.94 |   |   |
| 110873 | D10 | Share draft (checking) | 1998-01-19 | 1775.26 | 0 | 1775.26 |   |   |
| 111390 | S01 | Regular savings | 2000-06-30 | 1811.07 | 0 | 1811.07 |   |   |
| 111390 | D10 | Share draft (checking) | 2000-06-30 | 690.35 | 0 | 690.35 |   |   |
| 111672 | S01 | Regular savings | 2000-10-10 | 12670 | 0 | 12670 |   |   |
| 112259 | S01 | Regular savings | 2002-02-27 | 8150 | 0 | 8150 |   |   |
| 112259 | S05 | Money market | 2010-06-18 | 14200 | 0 | 14200 |   |   |
| 112804 | S01 | Regular savings | 2002-10-01 | 16820.5 | 0 | 16820.5 |   |   |
| 112804 | D10 | Share draft (checking) | 2002-10-01 | 5166.02 | 0 | 5166.02 |   |   |
| 113319 | S01 | Regular savings | 2004-01-29 | 1277.83 | 0 | 1277.83 |   |   |
| 113319 | D10 | Share draft (checking) | 2004-01-29 | 845.36 | 0 | 845.36 |   |   |
| 113842 | S01 | Regular savings | 2004-10-22 | 3940.17 | 0 | 3940.17 |   |   |
| 113842 | D10 | Share draft (checking) | 2004-10-22 | 205.5 | 0 | 205.5 |   |   |
| 114725 | S01 | Regular savings | 2005-08-26 | 6702.39 | 0 | 6702.39 |   |   |
| 114725 | D10 | Share draft (checking) | 2005-08-26 | 1044.58 | 0 | 1044.58 |   |   |
| 115097 | S01 | Regular savings | 2005-11-30 | 1480.33 | 0 | 1480.33 |   |   |
| 115097 | D10 | Share draft (checking) | 2005-11-30 | 640.12 | 0 | 640.12 |   |   |
| 115860 | S01 | Regular savings | 2006-05-24 | 10388.2 | 0 | 10388.2 |   |   |
| 115860 | D10 | Share draft (checking) | 2006-05-24 | 1490.73 | 0 | 1490.73 |   |   |
| 116380 | S01 | Regular savings | 2007-03-15 | 2310.66 | 0 | 2310.66 |   |   |
| 116380 | D10 | Share draft (checking) | 2007-03-15 | 518.2 | 0 | 518.2 |   |   |
| 116947 | S01 | Regular savings | 2007-07-09 | 905.48 | 0 | 905.48 |   |   |
| 116947 | D10 | Share draft (checking) | 2007-07-09 | 1622.16 | 0 | 1622.16 |   |   |
| 117283 | S01 | Regular savings | 2007-12-04 | 2744.92 | 0 | 2744.92 |   |   |
| 117283 | D10 | Share draft (checking) | 2007-12-04 | 390.11 | 0 | 390.11 |   |   |
| 117508 | S01 | Regular savings | 2008-05-05 | 1934.7 | 0 | 1934.7 |   |   |
| 117508 | D10 | Share draft (checking) | 2008-05-05 | 877.12 | 0 | 877.12 |   |   |
| 118206 | S01 | Regular savings | 2011-04-18 | 95.4 | 0 | 95.4 |   |   |
| 118206 | D10 | Share draft (checking) | 2011-04-18 | 412.76 | 0 | 412.76 |   |   |

… (92 more rows in the original file)

**Sheet: OPEN\_HOLDS**

| Core extract - members with activity 12/18 or an offline ticket - as of 12/18/2026 11:06:12 |   |   |   |   |   |
|---|---|---|---|---|---|
| MEMBER | SHARE | AMOUNT | RELEASE | PLACED | REFERENCE |
| 124391 | D10 | 3900 | 2026-12-21 | 2026-12-18 | J0009 check deposit |
| 122143 | D10 | 180 | 2026-12-21 | 2026-12-18 | J0017 check deposit |
| 125407 | D10 | 400 | 2026-12-21 | 2026-12-10 | check deposit |
| 107188 | D10 | 512.4 | 2026-12-22 | 2026-12-11 | check deposit |
| 230465 | D20 | 3150 | 2026-12-22 | 2026-12-11 | check deposit |
| 122487 | D10 | 96.15 | 2026-12-21 | 2026-12-18 | J0024 check deposit |

## drawer\_sheets\_1218\_1219.xlsx

[Open the file](inputs/drawer_sheets_1218_1219.xlsx) · Excel workbook, 6 KB

**Sheet: Drawers**

| Main Branch - teller drawers, counted by Paul Ortiz |   |   |   |
|---|---|---|---|
| Friday 12/18/2026 |   |   |   |
|   | Window 1 Butler | Window 2 Estrada | Window 3 Singh |
| Opening cash | 22000 | 24500 | 21500 |
| Live cash in (host) | 2670 | 4325 | 150 |
| Live cash out (host) | 640 | 1460 | 1630 |
| Offline cash in | 33450 | 23550 | 45370 |
| Offline cash out | 10900 | 2200 | 10750 |
| To vault | 26500 | 28500 | 34500 |
| Closing count | 20080 | 20215 | 20140 |
| Saturday 12/19/2026 |   |   |   |
|   | Window 1 Butler | Window 2 Estrada | Window 3 Singh |
| Opening cash | 20080 | 20215 | 20140 |
| Offline cash in | 26950 | 24275 | 700 |
| Offline cash out | 0 | 1000 | 6440 |
| To vault | 27000 | 23000 | 0 |
| Closing count | 20030 | 20490 | 14400 |
| Counts agree to each teller's own tally both days. No over/short.  P. Ortiz  12/19/26 1:25 pm |   |   |   |
| W1 pad: 3319 and 3320 blank, coffee on them, shredded. |   |   |   |
| W1 last used 3331, W2 last used 3379, W3 last used 3428. |   |   |   |
| Cash only. Checks went to item capture. |   |   |   |

## host\_journal\_20261218.csv

[Open the file](inputs/host_journal_20261218.csv) · CSV table, 3 KB

| JNL | TIME | WINDOW | MEMBER | SHARE | TCODE | CASH\_IN | CHECK\_NEXTDAY | CHECK\_REGULAR | CASH\_OUT | AMOUNT | LEDGER\_AFTER | RESP | PRESENTED\_BY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| J0001 | 08:34:12 | W2 | 107188 | S01 | WDL | 0.00 | 0.00 | 0.00 | 120.00 | -120.00 | 4120.66 | 00 | Arlene Stowe |
| J0002 | 08:39:50 | W1 | 119905 | D10 | DEP | 200.00 | 0.00 | 0.00 | 0.00 | 200.00 | 1340.71 | 00 | Victor Laney |
| J0003 | 08:47:05 | W1 | 230465 | D20 | DEP | 1860.00 | 0.00 | 0.00 | 0.00 | 1860.00 | 12793.50 | 00 | Dwayne Purser |
| J0004 | 08:52:31 | W3 | 104903 | D10 | WDL | 0.00 | 0.00 | 0.00 | 300.00 | -300.00 | 2407.35 | 00 | Wayne Hinson |
| J0005 | 08:58:44 | W2 | 130784 | D10 | WDL | 0.00 | 0.00 | 0.00 | 100.00 | -100.00 | 94.96 | 51 | Terrell Ivey |
| J0006 | 08:59:20 | W2 | 130784 | D10 | WDL | 0.00 | 0.00 | 0.00 | 40.00 | -40.00 | 54.96 | 00 | Terrell Ivey |
| J0007 | 09:06:17 | W3 | 111672 | S01 | WDL | 0.00 | 0.00 | 0.00 | 1000.00 | -1000.00 | 12670.00 | 00 | Glenda Moose |
| J0008 | 09:13:02 | W1 | 122487 | S01 | DEP | 75.00 | 0.00 | 0.00 | 0.00 | 75.00 | 3301.00 | 00 | Paige Rhyne |
| J0009 | 09:22:38 | W3 | 124391 | D10 | DEP | 0.00 | 3900.00 | 0.00 | 0.00 | 3900.00 | 4689.30 | 00 | Janelle Fitch |
| J0010 | 09:28:09 | W1 | 125120 | D10 | DEP | 340.00 | 0.00 | 0.00 | 0.00 | 340.00 | 871.93 | 00 | Curtis Nantz |
| J0011 | 09:34:55 | W2 | 113842 | S01 | DEP | 60.00 | 0.00 | 0.00 | 0.00 | 60.00 | 3940.17 | 00 | Cynthia Barrow |
| J0012 | 09:41:26 | W2 | 119027 | S01 | DEP | 4000.00 | 0.00 | 0.00 | 0.00 | 4000.00 | 7915.60 | 00 | Juanita Sparks |
| J0013 | 09:49:13 | W3 | 105991 | S01 | WDL | 0.00 | 0.00 | 0.00 | 200.00 | -200.00 | 7720.14 | 00 | Roy Penninger |
| J0014 | 09:55:40 | W1 | 104903 | S01 | DEP | 110.00 | 0.00 | 0.00 | 0.00 | 110.00 | 880.12 | 00 | Wayne Hinson |
| J0015 | 10:01:58 | W1 | 112804 | D10 | WDL | 0.00 | 0.00 | 0.00 | 400.00 | -400.00 | 5166.02 | 00 | Raymond Kiser |
| J0016 | 10:08:21 | W3 | 130219 | D10 | DEP | 150.00 | 0.00 | 0.00 | 0.00 | 150.00 | 284.57 | 00 | Isaac Boone |
| J0017 | 10:12:47 | W2 | 122143 | D10 | DEP | 0.00 | 0.00 | 180.00 | 0.00 | 180.00 | 785.49 | 00 | Faye Linker |
| J0018 | 10:17:33 | W1 | 118206 | S01 | WDL | 0.00 | 0.00 | 0.00 | 30.00 | -30.00 | 95.40 | 00 | Renee Stroud |
| J0019 | 10:22:06 | W2 | 230465 | D20 | WDL | 0.00 | 0.00 | 0.00 | 900.00 | -900.00 | 11893.50 | 00 | Dwayne Purser |
| J0020 | 10:27:59 | W3 | 119905 | S01 | WDL | 0.00 | 0.00 | 0.00 | 50.00 | -50.00 | 215.09 | 00 | Victor Laney |
| J0021 | 10:33:10 | W1 | 107188 | D10 | DEP | 85.00 | 0.00 | 0.00 | 0.00 | 85.00 | 988.17 | 00 | Arlene Stowe |
| J0022 | 10:39:45 | W2 | 117283 | D10 | DEP | 220.00 | 0.00 | 0.00 | 0.00 | 220.00 | 390.11 | 00 | Teresa Huffman |
| J0023 | 10:44:28 | W1 | 125120 | S01 | WDL | 0.00 | 0.00 | 0.00 | 60.00 | -60.00 | 640.88 | 00 | Curtis Nantz |
| J0024 | 10:49:03 | W3 | 122487 | D10 | DEP | 0.00 | 0.00 | 96.15 | 0.00 | 96.15 | 276.44 | 00 | Paige Rhyne |
| J0025 | 10:53:52 | W2 | 110146 | S01 | DEP | 45.00 | 0.00 | 0.00 | 0.00 | 45.00 | 500.00 | 00 | Elaine Dockery |
| J0026 | 10:57:16 | W1 | 101933 | S01 | WDL | 0.00 | 0.00 | 0.00 | 150.00 | -150.00 | 5210.08 | 00 | Walter Pruitt |
| J0027 | 11:00:34 | W3 | 128533 | S01 | WDL | 0.00 | 0.00 | 0.00 | 80.00 | -80.00 | 320.15 | 00 | Dewey Mull |
| J0028 | 11:04:51 | W2 | 104417 | S01 | WDL | 0.00 | 0.00 | 0.00 | 400.00 | -400.00 | 1208.55 | 00 | Gerald Whitlow |
| J0029 | 11:05:38 | W3 | 118206 | D10 | DEP | 250.00 | 0.00 | 0.00 | 0.00 | 250.00 |   | 91 | Renee Stroud |

## host\_recovery\_note.eml

[Open the file](inputs/host_recovery_note.eml) · email, 1 KB

```
From: Jacqueline Ryan <jryan@prfecu.example>
To: Carolyn Bradley <cbradley@prfecu.example>
Cc: Benjamin Freeman <bfreeman@prfecu.example>, Paul Ortiz <portiz@prfecu.example>
Date: Sat, 19 Dec 2026 19:48:22 -0500
Subject: Host is back - what we have and what we don't

Carolyn,

Host came up clean at 7:15 tonight. It was the storage controller, the vendor
has a new one in. Where that leaves us:

- The books stand where they stood at 11:06:12 Friday morning. Everything on
  the journal with response 00 is on the host. 51 is declined, 91 means we
  never answered. I pulled the core extract after recovery, so the balances
  and holds in it include every 00.
- Nothing has posted since. No cards, no ACH, no item processing. Those all
  run Monday night behind your batch.
- Friday's business date is still open on the host. The batch can carry both
  Friday's date and Monday's, in one file.
- Layout is the same as the March drill, CS-118 version 4. Template is blank
  and ready. Paul's drawer counts and the scans from all three windows are in
  the folder with it.

I'll load it Monday at 7:15 am. If the host stops on a line I have to back the
whole thing out and we open late, so please have the running balances right.

Jackie

Jacqueline Ryan
Core Systems Manager, Piedmont Rail & Freight Employees Credit Union
```

## lobby\_card\_holidays\_2026.pdf

[Open the file](inputs/lobby_card_holidays_2026.pdf) · PDF, 2 KB

```
Piedmont Rail & Freight Employees Credit Union
Holiday hours, all branches
Wed Dec 23
8:30 to 4:00
Thu Dec 24
CLOSED, staff holiday
Fri Dec 25
CLOSED, Christmas Day
Sat Dec 26
CLOSED
Mon Dec 28 to Wed Dec 30
Regular hours
Thu Dec 31
8:30 to 1:00
Fri Jan 1
CLOSED, New Year's Day
Sat Jan 2
Regular hours, 9:00 to 1:00
Regular hours: Mon to Thu 8:30 to 5:00, Fri 8:30 to 6:00, Sat 9:00 to 1:00.
Teller transactions after 4:00 pm, and on Saturday, are treated as made
on our next business day.
December gift to members: no fee on cashier's checks or money orders
through December 31, 2026.
```

## tickets\_W1\_Butler.pdf

[Open the file](inputs/tickets_W1_Butler.pdf) · PDF, 876 KB

```
--- page 1 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 1 of 10

--- page 2 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 2 of 10

--- page 3 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 3 of 10

--- page 4 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 4 of 10

--- page 5 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 5 of 10

--- page 6 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 6 of 10

--- page 7 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 7 of 10

--- page 8 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 8 of 10

--- page 9 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 9 of 10

--- page 10 of 10 ---
Window 1 - Tiffany Butler - offline tickets 12/18 and 12/19/2026   page 10 of 10
```

## tickets\_W2\_Estrada.pdf

[Open the file](inputs/tickets_W2_Estrada.pdf) · PDF, 838 KB

```
--- page 1 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 1 of 10

--- page 2 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 2 of 10

--- page 3 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 3 of 10

--- page 4 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 4 of 10

--- page 5 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 5 of 10

--- page 6 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 6 of 10

--- page 7 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 7 of 10

--- page 8 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 8 of 10

--- page 9 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 9 of 10

--- page 10 of 10 ---
Window 2 - Floyd Estrada - offline tickets 12/18 and 12/19/2026   page 10 of 10
```

## tickets\_W3\_Singh.pdf

[Open the file](inputs/tickets_W3_Singh.pdf) · PDF, 833 KB

```
--- page 1 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 1 of 10

--- page 2 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 2 of 10

--- page 3 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 3 of 10

--- page 4 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 4 of 10

--- page 5 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 5 of 10

--- page 6 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 6 of 10

--- page 7 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 7 of 10

--- page 8 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 8 of 10

--- page 9 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 9 of 10

--- page 10 of 10 ---
Window 3 - Tammy Singh - offline tickets 12/18 and 12/19/2026   page 10 of 10
```
