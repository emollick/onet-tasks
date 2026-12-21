# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACH\_returns\_0316-0417.csv

[Open the file](inputs/ACH_returns_0316-0417.csv) · CSV table, 2 KB

| TRACE | SETTLE\_DT | ACCT | RECEIVER\_NAME | AMT | RTN\_CD |
|---|---|---|---|---|---|
| 091000098210716 | 03/16/2026 | 41581313 | DONNA E ALVARADO | 75.00 | R01 |
| 091000081474828 | 03/17/2026 | 72277715 | MINH V PHAN | 140.00 | R15 |
| 091000080711544 | 03/24/2026 | 41027059 | REGINALD N WAGNER | 85.00 | R15 |
| 091000033169770 | 03/25/2026 | 72226899 | CHERYL E HOWARD | 85.00 | R01 |
| 091000092090605 | 03/26/2026 | 41025490 | WENDELL V MEYER | 110.18 | R01 |
| 091000026193583 | 03/30/2026 | 72938531 | ALICIA B SIMPSON | 40.00 | R01 |
| 091000035439675 | 03/30/2026 | 41858733 | ALICIA SCOTT | 80.00 | R01 |
| 091000096289246 | 03/30/2026 | 41740430 | CEDRIC W MATTHEWS | 25.18 | R01 |
| 091000037175452 | 03/30/2026 | 41987543 | KATHLEEN C SANTOS | 85.18 | R03 |
| 091000049342568 | 03/30/2026 | 72879728 | HONG GREENE | 80.00 | R03 |
| 091000067143523 | 03/30/2026 | 72888832 | LUIS K WEBB | 35.50 | R09 |
| 091000041174648 | 03/31/2026 | 41995458 | QUINCY N GOMEZ | 85.00 | R20 |
| 091000073193094 | 04/02/2026 | 41131315 | LAMAR F EDWARDS | 125.00 | R15 |
| 091000011326811 | 04/02/2026 | 41690322 | KEVIN V PORTERFIELD | 25.00 | R02 |
| 091000019282755 | 04/02/2026 | 41607604 | LORENA G SANTOS | 110.00 | R16 |
| 091000031238771 | 04/03/2026 | 41481130 | J EUBANKS RP T EUBANKS | 80.42 | R14 |
| 091000019747851 | 04/06/2026 | 41908059 | ODESSA B FONTENOT | 40.00 | R15 |
| 091000054714844 | 04/06/2026 | 41342246 | LORRAINE BROUSSARD | 25.00 | R15 |
| 091000018601105 | 04/06/2026 | 72352225 | QUINCY V PETERS | 80.18 | R01 |
| 091000020016297 | 04/06/2026 | 41025356 | GERALD G DIXON | 75.42 | R01 |
| 091000061958476 | 04/07/2026 | 41132802 | RAYMOND A TILLOTSON | 75.00 | R15 |
| 091000067267783 | 04/09/2026 | 41949570 | DUSTIN H ROSE | 75.50 | R15 |
| 091000023264226 | 04/13/2026 | 41323064 | CAROLYN F WARD | 50.00 | R10 |
| 091000013326633 | 04/14/2026 | 41590008 | LUIS C RAY | 140.18 | R02 |
| 091000093403017 | 04/15/2026 | 72044835 | RENE L GUTIERREZ | 25.50 | R02 |
| 091000072408738 | 04/16/2026 | 72986313 | DUSTIN B GARZA | 140.00 | R02 |

## CM-14\_Customer\_Record\_Maintenance\_Rev9.docx

[Open the file](inputs/CM-14_Customer_Record_Maintenance_Rev9.docx) · Word document, 40 KB

Covers changes to who and where our customers are: addresses, deaths, party changes and removal of closed records. It does not cover payment arrangements, repossession or placement.

#### 1. Who does what

| **Function**                                                            | **Contact**                        |
|-------------------------------------------------------------------------|------------------------------------|
| Supervisor, Account Maintenance (signs letters, initials fee reversals) | Kimberly Stevens                   |
| CMS uploads, purge job                                                  | Michael Parker, Records & Systems  |
| Credit life claims and premium refunds                                  | Sara Kealoha, Insurance Products   |
| Estate claims, legal holds                                              | Earl Reid, Legal                   |
| Credit bureau corrections, identity theft, privacy                      | Adaeze Garcia, Compliance          |
| Charged-off (recovery ledger) accounts, refunds of credit balances      | Willie Wheeler, Recovery & Refunds |
| Incoming mail, returned mail, scanning                                  | Emily Porter, Mail Services        |

#### 2. Address changes

- Sources are the NCOALink return, the portal queue, customer correspondence, returned mail and the collector notes. Where they disagree, go with the best evidence of where the customer is now and say why.

- The NCOALink job sends USPS one record per mailing name and address, keyed to one account. The list is the one frozen for the annual privacy notice in October, so the address sent may not be the one on CMS today. Return codes and move types are theirs, unedited.

- CMS holds an address for each party on each account. It does not carry a change from one account to another, from one party to another, or between two customer numbers.

- A party can change their own address. Nobody can change another adult's without that person's signature or a document giving them authority.

- Portal phone and email changes post by themselves. Address changes wait in the queue until a desk works them.

- Closed accounts with nothing owing do not need address maintenance.

#### 3. Deaths

- A death is established by a certified death certificate or court-issued letters (testamentary or of administration), or by any two of these agreeing: a deceased scrub hit that matches on name, date of birth and SSN4; a bank's notice that its account holder has died; mail returned by the postal service marked Deceased; a report from a family member or the estate. Anything less is reported, not established.

- Code the person, not the account. Look at every account the person is on.

- Give a balance only to a person who owes it or who holds court letters for the estate.

- Older records carry DEC_SRC = SCRUB where one scrub hit was all we had. That was allowed before Rev. 8 and no longer is.

#### 4. Purging deceased records

PRG removes the account, its parties, notes and images from CMS. There is no recovery. An account may be purged when all of these are true on the date of the run:

- every person liable on the account is deceased, and each death is established;

- nothing is owed either way, on any Lindale ledger;

- at least 25 months have passed since the last activity on the account;

- there is no hold, claim, refund, dispute or unanswered request on it.

#### 5. Upload file

One row per change, in the column order below. The job posts rows from the top down, so order matters.

| **Column**                  | **Content**                                                               |
|-----------------------------|---------------------------------------------------------------------------|
| LINE                        | 1, 2, 3 ...                                                               |
| ACCT                        | 8-digit account number                                                    |
| PTY                         | Party number from the PARTY extract; 00 for a change to the whole account |
| CODE                        | See table below                                                           |
| ADDR1, ADDR2, CITY, ST, ZIP | Address codes only                                                        |
| VALUE                       | See table below; otherwise blank                                          |
| SRC                         | NCOA, PORTAL, MAIL, RTNMAIL, NOTES, SCRUB, ACH, INS, LEGAL, PURGE         |
| REMARK                      | Up to 60 characters; prints on the account history                        |

| **CODE** | **What it does**                                                                                                                                      | **VALUE**                                        |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------|
| ADP      | Replaces the party's mailing address                                                                                                                  |                                                  |
| ADT      | Temporary mailing address; the permanent one comes back by itself                                                                                     | End date                                         |
| ADC      | Confidential mailing address. Used for that party's own mail only. Hidden from other parties' statements and screens, and blocks vendor address feeds |                                                  |
| ADX      | Marks the address on file undeliverable and stops mail to it. Use when there is nothing to replace it with                                            |                                                  |
| ROL      | Changes the party's role                                                                                                                              | New role: P, J, C, A                             |
| STM      | Sends the account's statements to this party, at this party's address                                                                                 |                                                  |
| REM      | Removes an authorized user and closes that user's card                                                                                                |                                                  |
| ACH      | Stops autopay. PTY is the payer (AUTOPAY_PTY)                                                                                                         |                                                  |
| EST      | Estate contact, with mailing address. Court letters required                                                                                          | Name and title                                   |
| INS      | Opens a credit life claim with Insurance Products. Billing and collection stop until Insurance clears it                                              |                                                  |
| FSP      | Stops fees posting to the account                                                                                                                     |                                                  |
| ADJ      | Reverses a fee. Supervisor initials                                                                                                                   | Amount                                           |
| DPN      | Death reported, not established. Stops calls and letters; 30-day diary                                                                                | Reported date of death, if known                 |
| DEC      | Party deceased. Locks the party record                                                                                                                | Date of death                                    |
| DRV      | Takes off a deceased code and unlocks the party                                                                                                       |                                                  |
| HLD      | Hold                                                                                                                                                  | L legal, D dispute, R identity check, A attorney |
| PRG      | Purges the account (see 4)                                                                                                                            |                                                  |

Posting rules:

- DEC locks the party. Any later row for that party on that account rejects.

- Every account must have one P. DEC on the P rejects while a J is living unless that J has been made P first.

- ROL does not move the statement. STM does.

- PRG rows go last.

#### 6. Letters

Lindale Credit Services letterhead, P.O. Box 421180, Houston, TX 77242. Date, reference with the last four digits of the account number, plain language. Letters are drafted by the desk and signed by the Supervisor. Keep a copy with the source document.

#### Appendix: extract fields

| **Field**          | **Meaning**                                                                     |
|--------------------|---------------------------------------------------------------------------------|
| PROD               | RV Lindale Card (revolving, with card); RI retail installment contract          |
| STAT               | OPEN, CLSD closed, CO charged off                                               |
| BAL / CO_BAL       | Balance on CMS / charged-off balance now on the recovery ledger                 |
| LAST_ACTV_DT       | Last posting of any kind                                                        |
| STMT_PTY           | Party the statement is addressed to                                             |
| AUTOPAY_PTY        | Party whose bank account is drafted; 99 = payer is not a party                  |
| ESP                | Service plan financed on the contract                                           |
| ROLE               | P primary, J joint holder or co-buyer, C cosigner, A authorized user            |
| ADDR_DT / ADDR_SRC | Date the address was last set / APPL application, CUST customer contact, PORTAL |
| DEC_SRC            | CERT certificate, LTRS court letters, 2SRC two sources, SCRUB one scrub hit     |

## CMS\_Desk14\_extract\_041726.xlsx

[Open the file](inputs/CMS_Desk14_extract_041726.xlsx) · Excel workbook, 108 KB

**Sheet: ACCT**

| ACCT | PROD | STORE | OPEN\_DT | STAT | BAL | CO\_BAL | PAST\_DUE\_DAYS | LAST\_PMT\_DT | LAST\_PMT\_AMT | LAST\_ACTV\_DT | CLOSE\_DT | CYCLE\_DAY | STMT\_PTY | AUTOPAY\_PTY | ESP |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41002723 | RV | 104 | 01/01/2021 | OPEN | 1073.16 | 0 | 48 | 02/17/2026 | 140 | 02/17/2026 |   | 5 | 01 |   | N |
| 41010835 | RV | 101 | 01/15/2025 | OPEN | 3411.68 | 0 | 63 | 02/02/2026 | 30.5 | 02/02/2026 |   | 19 | 01 |   | N |
| 41011169 | RV | 104 | 08/09/2020 | OPEN | 315.6 | 0 | 0 | 04/08/2026 | 85 | 04/08/2026 |   | 27 | 01 |   | N |
| 41011245 | RV | 112 | 09/20/2023 | OPEN | 2594.37 | 0 | 0 | 04/06/2026 | 35 | 04/06/2026 |   | 19 | 01 |   | N |
| 41012512 | RV | 104 | 03/28/2023 | OPEN | 4275.2 | 0 | 34 | 03/03/2026 | 100 | 03/03/2026 |   | 27 | 01 |   | N |
| 41013747 | RV | 121 | 12/14/2024 | OPEN | 1668.22 | 0 | 12 | 03/17/2026 | 125.18 | 03/17/2026 |   | 27 | 01 |   | N |
| 41017324 | RV | 126 | 11/28/2023 | OPEN | 2667.32 | 0 | 41 | 02/11/2026 | 60.42 | 02/11/2026 |   | 5 | 01 |   | N |
| 41019471 | RV | 140 | 01/09/2025 | OPEN | 3929.89 | 0 | 63 | 02/09/2026 | 60.42 | 02/09/2026 |   | 16 | 01 |   | N |
| 41025217 | RV | 101 | 01/06/2023 | OPEN | 1019.48 | 0 | 34 | 02/19/2026 | 60 | 02/19/2026 |   | 9 | 01 |   | N |
| 41025356 | RV | 118 | 04/14/2025 | OPEN | 1508.86 | 0 | 0 | 04/08/2026 | 75.42 | 04/08/2026 |   | 16 | 01 | 01 | N |
| 41025490 | RV | 155 | 12/25/2017 | OPEN | 3976.24 | 0 | 34 | 02/27/2026 | 110.18 | 02/27/2026 |   | 9 | 01 | 01 | N |
| 41027059 | RV | 203 | 04/26/2025 | OPEN | 940.55 | 0 | 12 | 03/18/2026 | 85 | 03/18/2026 |   | 16 | 01 | 01 | N |
| 41036270 | RV | 203 | 03/22/2020 | OPEN | 2477.21 | 0 | 92 | 01/02/2026 | 85.42 | 01/02/2026 |   | 12 | 01 |   | N |
| 41040704 | RV | 115 | 11/13/2020 | OPEN | 454.02 | 0 | 27 | 03/04/2026 | 85 | 03/04/2026 |   | 16 | 01 |   | N |
| 41050198 | RV | 155 | 01/13/2025 | OPEN | 373.83 | 0 | 27 | 03/19/2026 | 50 | 03/19/2026 |   | 2 | 01 |   | N |
| 41057504 | RV | 126 | 09/02/2020 | OPEN | 1382.03 | 0 | 0 | 04/13/2026 | 110.18 | 04/13/2026 |   | 12 | 01 |   | N |
| 41069174 | RV | 112 | 06/19/2019 | OPEN | 664.98 | 0 | 27 | 03/02/2026 | 85.5 | 03/02/2026 |   | 23 | 01 |   | N |
| 41082260 | RV | 140 | 02/27/2023 | OPEN | 3459.63 | 0 | 34 | 02/20/2026 | 30.42 | 02/20/2026 |   | 16 | 01 |   | N |
| 41083171 | RV | 084 | 04/21/2021 | OPEN | 1670.96 | 0 | 48 | 02/15/2026 | 50.18 | 02/15/2026 |   | 16 | 01 |   | N |
| 41085823 | RV | 084 | 11/08/2018 | OPEN | 2959.69 | 0 | 118 | 11/29/2025 | 125.42 | 11/29/2025 |   | 5 | 01 |   | N |
| 41095587 | RV | 118 | 05/19/2022 | OPEN | 3491.62 | 0 | 12 | 03/24/2026 | 85.5 | 03/24/2026 |   | 9 | 01 |   | N |
| 41096794 | RV | 101 | 08/24/2021 | CLSD | 0 | 0 | 0 | 09/12/2023 | 50.42 | 09/12/2023 | 09/12/2023 | 27 | 01 |   | N |
| 41100563 | RV | 121 | 09/28/2019 | OPEN | 1207.44 | 0 | 63 | 01/22/2026 | 75 | 01/22/2026 |   | 9 | 01 |   | N |
| 41105139 | RV | 126 | 10/30/2017 | OPEN | 343.41 | 0 | 27 | 03/12/2026 | 35 | 03/12/2026 |   | 5 | 01 |   | N |
| 41105209 | RV | 121 | 04/22/2021 | OPEN | 3535.95 | 0 | 34 | 03/12/2026 | 35 | 03/12/2026 |   | 2 | 01 |   | N |
| 41105291 | RV | 140 | 02/20/2024 | OPEN | 1298.94 | 0 | 34 | 03/06/2026 | 140.18 | 03/06/2026 |   | 9 | 01 |   | N |
| 41113578 | RV | 121 | 09/08/2022 | OPEN | 3286.49 | 0 | 63 | 01/25/2026 | 60.18 | 01/25/2026 |   | 27 | 01 |   | N |
| 41126181 | RV | 131 | 08/07/2023 | OPEN | 3429.85 | 0 | 63 | 02/01/2026 | 75.5 | 02/01/2026 |   | 27 | 01 |   | N |
| 41131315 | RV | 101 | 04/11/2019 | OPEN | 1533.36 | 0 | 0 | 04/01/2026 | 125 | 04/01/2026 |   | 12 | 01 | 01 | N |
| 41132802 | RV | 107 | 03/07/2015 | OPEN | 1912.47 | 0 | 41 | 02/06/2026 | 75 | 02/06/2026 |   | 12 | 01 | 01 | N |
| 41133519 | RV | 104 | 10/09/2021 | CLSD | 0 | 0 | 0 | 06/14/2023 | 140 | 06/14/2023 | 06/14/2023 | 12 | 01 |   | N |
| 41135920 | RV | 115 | 09/13/2024 | OPEN | 581.94 | 0 | 0 | 04/05/2026 | 100 | 04/05/2026 |   | 16 | 01 |   | N |
| 41137493 | RV | 107 | 08/18/2022 | OPEN | 1335.05 | 0 | 92 | 01/02/2026 | 25.5 | 01/02/2026 |   | 9 | 01 |   | N |
| 41138876 | RV | 126 | 11/17/2019 | OPEN | 2653.1 | 0 | 118 | 12/08/2025 | 140.18 | 12/08/2025 |   | 5 | 01 |   | N |
| 41141621 | RV | 121 | 10/07/2020 | CLSD | 0 | 0 | 0 | 12/15/2022 | 110 | 12/15/2022 | 12/15/2022 | 12 | 01 |   | N |
| 41142189 | RV | 101 | 03/27/2018 | OPEN | 2174.05 | 0 | 12 | 03/24/2026 | 125.18 | 03/24/2026 |   | 16 | 01 |   | N |
| 41143720 | RV | 107 | 12/30/2023 | OPEN | 3739.42 | 0 | 0 | 04/15/2026 | 85.42 | 04/15/2026 |   | 23 | 01 |   | N |
| 41151921 | RV | 112 | 12/24/2020 | OPEN | 1904.41 | 0 | 77 | 01/22/2026 | 60 | 01/22/2026 |   | 12 | 01 |   | N |
| 41153804 | RV | 118 | 03/09/2023 | OPEN | 1304.87 | 0 | 118 | 12/11/2025 | 80.18 | 12/11/2025 |   | 9 | 01 |   | N |
| 41163204 | RV | 203 | 02/14/2018 | OPEN | 2828.25 | 0 | 0 | 04/09/2026 | 100 | 04/09/2026 |   | 2 | 01 |   | N |
| 41170610 | RV | 118 | 08/31/2022 | OPEN | 3330.16 | 0 | 18 | 03/23/2026 | 60.18 | 03/23/2026 |   | 27 | 01 |   | N |
| 41171112 | RV | 155 | 11/18/2020 | OPEN | 528.3 | 0 | 118 | 12/05/2025 | 50 | 12/05/2025 |   | 16 | 01 |   | N |
| 41174501 | RV | 101 | 08/20/2017 | OPEN | 685.34 | 0 | 41 | 02/26/2026 | 80 | 02/26/2026 |   | 9 | 01 |   | N |
| 41175023 | RV | 126 | 08/31/2020 | CLSD | 0 | 0 | 0 | 06/30/2022 | 85.42 | 06/30/2022 | 06/30/2022 | 12 | 01 |   | N |
| 41178650 | RV | 121 | 02/27/2023 | OPEN | 2885.93 | 0 | 92 | 12/31/2025 | 125 | 12/31/2025 |   | 16 | 01 |   | N |
| 41179397 | RV | 101 | 06/04/2023 | OPEN | 278.44 | 0 | 63 | 01/22/2026 | 30 | 01/22/2026 |   | 2 | 01 |   | N |
| 41179463 | RV | 121 | 06/30/2025 | OPEN | 1611.88 | 0 | 118 | 11/27/2025 | 85 | 11/27/2025 |   | 12 | 01 |   | N |
| 41186242 | RV | 107 | 01/18/2018 | OPEN | 3283.69 | 0 | 92 | 12/21/2025 | 50 | 12/21/2025 |   | 16 | 01 |   | N |
| 41191485 | RV | 126 | 04/02/2017 | OPEN | 2762.99 | 0 | 34 | 03/02/2026 | 50 | 03/02/2026 |   | 2 | 01 |   | N |
| 41191926 | RV | 140 | 05/07/2017 | OPEN | 2142.39 | 0 | 27 | 02/27/2026 | 40 | 02/27/2026 |   | 27 | 01 |   | N |
| 41194333 | RV | 107 | 04/16/2023 | OPEN | 1391.53 | 0 | 18 | 03/22/2026 | 110 | 03/22/2026 |   | 5 | 01 |   | N |
| 41195822 | RV | 084 | 01/26/2020 | OPEN | 253.75 | 0 | 0 | 03/27/2026 | 50 | 03/27/2026 |   | 5 | 01 |   | N |
| 41196003 | RV | 155 | 01/18/2020 | OPEN | 2510.92 | 0 | 34 | 03/11/2026 | 30.5 | 03/11/2026 |   | 16 | 01 |   | N |
| 41197364 | RV | 084 | 09/19/2020 | OPEN | 1697.8 | 0 | 118 | 11/30/2025 | 25.42 | 11/30/2025 |   | 9 | 01 |   | N |
| 41198301 | RV | 131 | 07/24/2024 | OPEN | 724.76 | 0 | 0 | 04/05/2026 | 85.42 | 04/05/2026 |   | 2 | 01 |   | N |
| 41202318 | RV | 140 | 03/08/2024 | OPEN | 3059.6 | 0 | 18 | 03/08/2026 | 125.18 | 03/08/2026 |   | 5 | 01 |   | N |
| 41202366 | RV | 107 | 07/03/2024 | OPEN | 1701.29 | 0 | 48 | 02/13/2026 | 125.42 | 02/13/2026 |   | 12 | 01 |   | N |
| 41204515 | RV | 112 | 06/18/2023 | OPEN | 2557.77 | 0 | 12 | 03/20/2026 | 35.42 | 03/20/2026 |   | 16 | 01 |   | N |
| 41207116 | RV | 121 | 01/28/2022 | OPEN | 3516.98 | 0 | 0 | 03/23/2026 | 40 | 03/23/2026 |   | 12 | 01 |   | N |

… (378 more rows and more columns in the original file)

**Sheet: PARTY**

| ACCT | PTY | ROLE | CUST\_ID | FIRST | MI | LAST | SFX | DOB | SSN4 | ADDR1 | ADDR2 | CITY | ST | ZIP | ADDR\_DT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41002723 | 01 | P | C4402580 | MONIQUE | H | PAYNE |   | 02/19/1958 | 6663 | 6200 PINE FOREST LN | APT 223 | HOUSTON | TX | 77084 | 07/17/2024 |
| 41002723 | 02 | J | C7551076 | RICARDO |   | PAYNE |   | 02/12/1976 | 4502 | 6200 PINE FOREST LN | APT 223 | HOUSTON | TX | 77084 | 07/17/2024 |
| 41010835 | 01 | P | C2801854 | BEVERLY | C | CUNNINGHAM |   | 04/26/1959 | 3701 | 14840 BREEN ST |   | HOUSTON | TX | 77088 | 01/15/2025 |
| 41010835 | 02 | J | C4041463 | BRIAN | W | CUNNINGHAM |   | 01/04/1992 | 7913 | 14840 BREEN ST |   | HOUSTON | TX | 77088 | 01/15/2025 |
| 41011169 | 01 | P | C6772248 | HONG | J | KENNEDY |   | 01/14/1999 | 4150 | 7679 MASSEY TOMPKINS RD | APT 3262 | BAYTOWN | TX | 77521 | 03/11/2024 |
| 41011245 | 01 | P | C7179967 | HOWARD | V | PHILLIPS |   | 08/19/1978 | 4124 | 2136 DEER TRAIL DR | APT 127 | HOUSTON | TX | 77088 | 12/18/2024 |
| 41011245 | 02 | A | C2208940 | REGINALD | D | PHILLIPS |   | 05/04/1996 | 3585 | 2136 DEER TRAIL DR | APT 127 | HOUSTON | TX | 77088 | 12/18/2024 |
| 41012512 | 01 | P | C4683676 | DONNA | E | ROGERS |   | 12/04/1964 | 2532 | 2115 BEECHNUT ST |   | HOUSTON | TX | 77072 | 06/06/2020 |
| 41013747 | 01 | P | C4500391 | JANET | T | GOMEZ |   | 06/06/1982 | 8877 | 7423 BREEN ST |   | HOUSTON | TX | 77088 | 12/14/2024 |
| 41017324 | 01 | P | C7912351 | VERONICA | K | RAY |   | 05/05/1950 | 9532 | 13894 ELLA BLVD |   | HOUSTON | TX | 77088 | 11/28/2023 |
| 41019471 | 01 | P | C3135102 | LORENA | B | FERNANDEZ |   | 04/25/1971 | 8962 | 185 PRESTON AVE |   | PASADENA | TX | 77502 | 02/24/2026 |
| 41025217 | 01 | P | C7231449 | FELICIA | K | MEYER |   | 12/18/1980 | 8504 | 14640 FULTON ST | APT 3204 | HOUSTON | TX | 77009 | 06/25/2024 |
| 41025356 | 01 | P | C2878783 | GERALD | G | DIXON |   | 03/18/1981 | 9548 | 11024 ATASCOCITA RD | APT 3120 | HUMBLE | TX | 77338 | 04/14/2025 |
| 41025356 | 02 | J | C3467167 | TANYA | T | DIXON |   | 10/07/2002 | 1410 | 11024 ATASCOCITA RD | APT 3120 | HUMBLE | TX | 77338 | 04/14/2025 |
| 41025490 | 01 | P | C2750862 | WENDELL | V | MEYER |   | 11/05/1985 | 9664 | 10805 BAKER RD | APT 311 | BAYTOWN | TX | 77521 | 08/18/2021 |
| 41027059 | 01 | P | C6589349 | REGINALD | N | WAGNER |   | 10/30/1961 | 8323 | 2812 HOLLY PARK DR |   | HOUSTON | TX | 77015 | 04/26/2025 |
| 41036270 | 01 | P | C4684608 | LATOYA | W | PETERSON |   | 11/30/1989 | 9949 | 3149 CROSBY CEDAR BAYOU RD | APT 226 | BAYTOWN | TX | 77521 | 02/07/2020 |
| 41036270 | 02 | A | C5371646 | KEVIN | E | PETERSON |   | 04/02/1950 | 5270 | 3149 CROSBY CEDAR BAYOU RD | APT 226 | BAYTOWN | TX | 77521 | 03/22/2020 |
| 41040704 | 01 | P | C3129717 | ANDRE | A | PALACIOS |   | 07/12/1990 | 6984 | 6052 OLD HUMBLE RD |   | HUMBLE | TX | 77338 | 07/25/2023 |
| 41050198 | 01 | P | C3743583 | TRAVIS | B | CARROLL |   | 12/15/1958 | 4241 | 9658 SAUMS RD |   | KATY | TX | 77449 | 12/27/2022 |
| 41057504 | 01 | P | C2828843 | LATOYA | B | PERRY |   | 03/05/1968 | 3642 | 3767 HOUSTON AVE | APT 1319 | HUMBLE | TX | 77338 | 06/07/2019 |
| 41069174 | 01 | P | C2851450 | KEVIN | L | WARREN |   | 11/25/1993 | 2646 | 1721 BEECHNUT ST |   | HOUSTON | TX | 77072 | 06/19/2019 |
| 41069174 | 02 | J | C2640251 | DENISE | V | WARREN |   | 04/07/1980 | 7417 | 1721 BEECHNUT ST |   | HOUSTON | TX | 77072 | 06/19/2019 |
| 41082260 | 01 | P | C5180399 | SANDRA | C | SANDOVAL |   | 10/14/1996 | 9101 | 2418 ATASCOCITA RD |   | HUMBLE | TX | 77338 | 07/14/2023 |
| 41083171 | 01 | P | C8985178 | ERNEST | N | BELL |   | 07/30/1961 | 2761 | 7336 COURT RD |   | MISSOURI CITY | TX | 77489 | 07/09/2022 |
| 41085823 | 01 | P | C7483091 | GLORIA | A | JORDAN |   | 12/19/1955 | 1885 | 7655 ATASCOCITA RD |   | HUMBLE | TX | 77338 | 04/28/2022 |
| 41095587 | 01 | P | C6176521 | RENE | B | KENNEDY |   | 11/09/2000 | 6652 | 2155 FRY RD |   | KATY | TX | 77449 | 12/20/2022 |
| 41096794 | 01 | P | C6359821 | EBONY | G | GUERRERO |   | 11/05/1941 | 9906 | 7133 INDEPENDENCE BLVD |   | MISSOURI CITY | TX | 77489 | 08/24/2021 |
| 41100563 | 01 | P | C3084638 | HATTIE | L | CROWDER |   | 05/11/1949 | 9034 | 3318 SOUTHLAWN ST |   | HOUSTON | TX | 77033 | 09/28/2019 |
| 41105139 | 01 | P | C3981007 | BRENDA | J | RIOS |   | 09/24/1964 | 0853 | 5383 LAFFERTY RD |   | PASADENA | TX | 77502 | 08/15/2023 |
| 41105209 | 01 | P | C7350600 | ERNEST | B | ALVARADO |   | 01/12/1970 | 0352 | 12991 INDEPENDENCE BLVD |   | MISSOURI CITY | TX | 77489 | 07/19/2022 |
| 41105291 | 01 | P | C6854409 | JAMES | W | MILLS |   | 09/09/1981 | 6528 | 4288 DEER TRAIL DR |   | HOUSTON | TX | 77088 | 02/20/2024 |
| 41105291 | 02 | J | C5839919 | DUSTIN | J | ESTRADA |   | 05/31/1978 | 5596 | 4288 DEER TRAIL DR |   | HOUSTON | TX | 77088 | 02/20/2024 |
| 41113578 | 01 | P | C7051164 | CARLOS | W | RICE |   | 08/12/1981 | 0815 | 4098 61ST ST |   | GALVESTON | TX | 77551 | 11/05/2024 |
| 41126181 | 01 | P | C6930292 | SANDRA | M | TRAN |   | 06/17/1951 | 7011 | 14065 HIGHLAND AVE | APT 342 | BEAUMONT | TX | 77705 | 01/09/2022 |
| 41131315 | 01 | P | C4612466 | LAMAR | F | EDWARDS |   | 05/24/1954 | 6774 | 4084 KENNETH ST |   | BEAUMONT | TX | 77705 | 11/12/2019 |
| 41131315 | 02 | J | C3012945 | GUADALUPE | C | EDWARDS |   | 09/16/1961 | 4124 | 4084 KENNETH ST |   | BEAUMONT | TX | 77705 | 11/12/2019 |
| 41132802 | 01 | P | C5191806 | RAYMOND | A | TILLOTSON |   | 05/17/1944 | 3382 | 9414 DEER TRAIL DR |   | HOUSTON | TX | 77088 | 03/07/2015 |
| 41132802 | 02 | A | C8788130 | DENISE | K | TILLOTSON |   | 04/30/1971 | 6976 | 13196 MAXEY RD | APT 248 | HOUSTON | TX | 77015 | 03/07/2015 |
| 41133519 | 01 | P | C2357448 | GERALD | G | GIBSON |   | 07/22/1934 | 5403 | 12143 PINE FOREST LN |   | HOUSTON | TX | 77084 | 10/09/2021 |
| 41133519 | 02 | A | C8324588 | PATRICIA | A | GIBSON |   | 02/02/1936 | 0204 | 12143 PINE FOREST LN |   | HOUSTON | TX | 77084 | 10/09/2021 |
| 41135920 | 01 | P | C5340705 | NORMA | C | PHILLIPS |   | 01/31/1994 | 1625 | 12150 WALLISVILLE RD |   | HOUSTON | TX | 77015 | 09/13/2024 |
| 41137493 | 01 | P | C6070723 | LUIS | E | ROSE |   | 01/05/1972 | 7050 | 14873 HIGH STAR DR | APT 2126 | HOUSTON | TX | 77072 | 10/03/2023 |
| 41137493 | 02 | J | C5875487 | TANYA | D | ROSE |   | 11/24/1998 | 6886 | 14873 HIGH STAR DR | APT 2126 | HOUSTON | TX | 77072 | 10/03/2023 |
| 41138876 | 01 | P | C4814591 | ANDRE | V | YOUNG |   | 05/07/1970 | 7792 | 7751 UVALDE RD |   | HOUSTON | TX | 77015 | 07/25/2024 |
| 41141621 | 01 | P | C2888482 | HECTOR | R | MITCHELL |   | 04/01/1938 | 7557 | 9280 BARKER CYPRESS RD |   | HOUSTON | TX | 77084 | 10/07/2020 |
| 41142189 | 01 | P | C3711986 | OSCAR | V | COOK |   | 01/25/1990 | 4791 | 3537 DOMINION DR |   | KATY | TX | 77449 | 12/20/2021 |
| 41143720 | 01 | P | C7498082 | RENE | N | ARNOLD |   | 09/23/1988 | 2065 | 11082 COMMON ST |   | LAKE CHARLES | LA | 70601 | 02/01/2026 |
| 41151921 | 01 | P | C8555231 | FELICIA | G | NELSON |   | 06/12/1987 | 0959 | 8554 N MAIN ST | APT 320 | BAYTOWN | TX | 77521 | 07/19/2022 |
| 41151921 | 02 | J | C5750087 | JUANITA | C | ARNOLD |   | 08/22/1967 | 9191 | 8554 N MAIN ST | APT 320 | BAYTOWN | TX | 77521 | 07/19/2022 |
| 41153804 | 01 | P | C6715043 | TERESA | V | ROSS |   | 08/10/1961 | 6806 | 14481 DEER TRAIL DR |   | HOUSTON | TX | 77088 | 03/09/2023 |
| 41163204 | 01 | P | C8794497 | KEVIN | E | RICHARDSON |   | 07/02/1981 | 4709 | 13643 2ND AVE |   | LAKE CHARLES | LA | 70601 | 11/10/2019 |
| 41170610 | 01 | P | C5001421 | NORMA | H | BRADLEY |   | 12/19/1966 | 4012 | 7129 LANGHAM CREEK DR |   | HOUSTON | TX | 77084 | 01/17/2023 |
| 41171112 | 01 | P | C2515426 | BEVERLY | J | KELLEY |   | 11/23/1987 | 8118 | 13160 DOMINION DR |   | KATY | TX | 77449 | 07/13/2020 |
| 41174501 | 01 | P | C4393065 | JUANITA | T | PATTERSON |   | 12/05/1980 | 8441 | 12485 ELLA BLVD |   | HOUSTON | TX | 77088 | 04/09/2019 |
| 41174501 | 02 | J | C7214975 | TANYA | B | PATTERSON |   | 04/30/1954 | 1462 | 12485 ELLA BLVD |   | HOUSTON | TX | 77088 | 04/09/2019 |
| 41175023 | 01 | P | C5402736 | DAVID | E | HERNANDEZ |   | 10/30/1937 | 5525 | 14185 BARKER CYPRESS RD | APT 2311 | HOUSTON | TX | 77084 | 08/31/2020 |
| 41178650 | 01 | P | C8508580 | QUINCY | H | WHEELOCK |   | 02/07/1953 | 3350 | 10550 DOMINION DR | APT 187 | KATY | TX | 77449 | 04/11/2023 |
| 41179397 | 01 | P | C3387425 | DUSTIN | G | HERNANDEZ |   | 02/03/1978 | 4068 | 6459 SARAH ST | APT 2329 | BEAUMONT | TX | 77705 | 02/03/2023 |

… (500 more rows and more columns in the original file)

## CMS\_notes\_Desk14\_041726.txt

[Open the file](inputs/CMS_notes_Desk14_041726.txt) · text, 72 KB

```
LINDALE CREDIT SERVICES   CMS NOTE PRINT   DESK 14   RUN 04/17/2026 18:05   ACTIVITY ON FILE, ACCOUNTS WITH NOTES ONLY
======================================================================================================================

41002723
  01/14/2026 11:46  MMURPHY   OB CELL LM W/ 3RD PTY, NO DISCLOSURE
  01/22/2026 11:59  DIALER    LTR 1 MAILED
  02/17/2026 18:09  SYS       PMT 140.00 PHONE/DEBIT CARD
  04/06/2026 16:25  MMURPHY   OB HM# NO ANS
  04/13/2026 08:36  MMURPHY   OB RPC VER DOB. PTP 140.00 04/22

41010835
  01/20/2026 18:12  MMURPHY   BROKEN PTP. OB LM
  01/23/2026 14:23  MMURPHY   LTR 2 MAILED
  01/24/2026 17:11  MMURPHY   OB CELL LM W/ 3RD PTY, NO DISCLOSURE
  02/02/2026 10:22  SYS       PMT 30.50 CHECK
  02/18/2026 18:18  MMURPHY   INB CH ASKED DUE DATE, GAVE INFO
  03/25/2026 13:22  MMURPHY   TEXT SENT

41011169
  02/02/2026 15:50  MMURPHY   INB CH RE DELIVERY OF MATTRESS, XFER STORE
  04/08/2026 09:15  SYS       PMT 85.00 PHONE/DEBIT CARD

41011245
  04/06/2026 07:59  SYS       PMT 35.00 CHECK

41012512
  01/20/2026 08:27  MMURPHY   OB WK# NOT AVAIL
  03/03/2026 14:33  SYS       PMT 100.00 PHONE/DEBIT CARD

41013747
  03/17/2026 14:25  SYS       PMT 125.18 WEB
  03/18/2026 12:06  DIALER    INB CH ASKED DUE DATE, GAVE INFO

41017324
  01/26/2026 11:14  MMURPHY   OB RPC VER DOB. PTP 60.42 01/31
  01/26/2026 13:18  DIALER    DIALER NO CONTACT
  01/26/2026 13:42  MMURPHY   INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ
  02/11/2026 15:32  SYS       PMT 60.42 CHECK
  03/18/2026 13:48  MMURPHY   OB HM# BUSY
  03/21/2026 19:26  DIALER    OB RPC VER DOB. PTP 60.42 03/28

41019471
  01/20/2026 11:31  DTRAN     OB CELL LM ON VM
  02/09/2026 19:16  SYS       PMT 60.42 WEB
  02/24/2026 17:59  DTRAN     CH GAVE NEW ADDR, VER DOB/SSN4. KEYED

41025217
  01/06/2026 11:21  MMURPHY   LTR 1 MAILED
  01/30/2026 12:36  DTRAN     OB WK# NOT AVAIL
  02/05/2026 08:45  MMURPHY   RPC WILL PAY ON PAYDAY
  02/19/2026 05:31  SYS       PMT 60.00 WEB
  02/27/2026 17:00  MMURPHY   OB RPC, SAYS PAID AT STORE, NOT POSTED YET
  03/09/2026 09:19  DIALER    OB HM# BUSY

41025356
  04/08/2026 20:08  SYS       PMT 75.42 ACH

41025490
  02/27/2026 12:08  SYS       PMT 110.18 ACH
  04/07/2026 18:12  MMURPHY   OB HM# NO ANS

41027059
  02/03/2026 18:36  MMURPHY   ACCT REVIEWED NO ACTION
  03/14/2026 19:20  MMURPHY   DIALER NO CONTACT
  04/06/2026 17:36  MMURPHY   OB HM# NO ANS

41036270
  01/02/2026 08:10  SYS       PMT 85.42 STORE
  01/06/2026 09:37  MMURPHY   OB RPC, HRS CUT, WILL CALL BACK

41040704
  01/15/2026 11:54  MMURPHY   OB RPC, SAYS PAID AT STORE, NOT POSTED YET
  01/19/2026 16:00  MMURPHY   BROKEN PTP. LTR 2 SENT
  03/02/2026 19:32  DTRAN     INB CH ASKED DUE DATE, GAVE INFO
  03/04/2026 13:43  SYS       PMT 85.00 STORE
  03/07/2026 13:23  MMURPHY   OB CELL LM ON VM

41050198
  01/16/2026 15:57  MMURPHY   BROKEN PTP. OB LM
  02/20/2026 17:28  MMURPHY   OB RPC VER DOB. PTP 50.00 02/23
  03/07/2026 14:47  MMURPHY   EMAIL BOUNCED
  03/07/2026 16:19  MMURPHY   OB RPC, SAYS PAID AT STORE, NOT POSTED YET
  03/19/2026 12:13  SYS       PMT 50.00 STORE

41057504
  04/13/2026 09:15  SYS       PMT 110.18 CHECK

41069174
  03/02/2026 11:04  SYS       PMT 85.50 PHONE/DEBIT CARD
  04/10/2026 09:41  MMURPHY   OB WK# NOT AVAIL

41082260
  01/07/2026 10:02  DTRAN     OB WK# NOT AVAIL
  01/12/2026 16:33  DTRAN     TEXT SENT
  01/23/2026 12:54  MMURPHY   EMAIL BOUNCED
  02/20/2026 12:47  SYS       PMT 30.42 WEB
  03/03/2026 10:32  MMURPHY   TEXT SENT

41083171
  02/04/2026 11:52  DIALER    ACCT REVIEWED NO ACTION
  02/15/2026 15:11  SYS       PMT 50.18 WEB
  03/16/2026 13:01  DTRAN     OB CELL LM W/ 3RD PTY, NO DISCLOSURE
  03/25/2026 09:27  DIALER    OB RPC VER DOB. PTP 50.18 03/30

41085823
  03/03/2026 19:42  MMURPHY   DIALER NO CONTACT

41095587
  02/20/2026 16:14  MMURPHY   DIALER NO CONTACT
  03/05/2026 14:13  MMURPHY   OB RPC VER DOB. PTP 85.50 03/10
  03/17/2026 08:45  DTRAN     LTR 1 MAILED
  03/24/2026 06:07  SYS       PMT 85.50 PHONE/DEBIT CARD
  04/06/2026 09:43  MMURPHY   OB RPC VER DOB. PTP 85.50 04/13
  04/13/2026 18:19  DTRAN     BROKEN PTP. OB NO ANS

41096794
  07/11/2023 14:18  DTRAN     INB SPOUSE, CH PASSED 06/18/23. PAYING OFF BAL
  09/12/2023 06:32  SYS       PD IN FULL. ACCT CLOSED

41100563
  01/17/2026 13:37  MMURPHY   OB CELL LM ON VM
  02/20/2026 14:59  MMURPHY   ACCT REVIEWED NO ACTION

41105139
  01/26/2026 12:22  MMURPHY   OB HM# BUSY
  03/12/2026 16:26  SYS       PMT 35.00 PHONE/DEBIT CARD

41105209
  01/20/2026 15:30  DIALER    OB WK# NOT AVAIL
  02/05/2026 12:22  MMURPHY   LTR 1 MAILED
  03/02/2026 09:45  MMURPHY   ACCT REVIEWED NO ACTION
  03/12/2026 15:41  SYS       PMT 35.00 WEB

41105291
  02/19/2026 17:31  DTRAN     INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ
  03/06/2026 11:36  SYS       PMT 140.18 WEB

41113578
  01/25/2026 17:12  SYS       PMT 60.18 CHECK
  03/02/2026 18:42  MMURPHY   TEXT SENT
  03/20/2026 18:20  MMURPHY   DIALER NO CONTACT

41126181
  01/31/2026 18:20  DIALER    OB WK# NOT AVAIL
  02/01/2026 13:15  SYS       PMT 75.50 PHONE/DEBIT CARD
  02/04/2026 10:42  MMURPHY   OB HM# NO ANS
  02/27/2026 16:42  DIALER    TEXT SENT
  03/06/2026 08:20  MMURPHY   OB CELL LM ON VM

41131315
  02/19/2026 12:44  MMURPHY   OB CELL LM ON VM

41132802
  02/06/2026 06:01  SYS       PMT 75.00 ACH
  02/12/2026 23:10  SYS       CYCLE STMT. FIN CHG 37.92
  03/06/2026 06:01  SYS       ACH DRAFT 75.00 HELD - BANK REVIEW
  03/09/2026 23:12  SYS       LATE FEE 35.00 ASSESSED
  03/12/2026 23:10  SYS       CYCLE STMT. FIN CHG 38.71
  03/25/2026 15:20  MMURPHY   OB HM# LM
  04/07/2026 06:04  SYS       ACH 75.00 RETURNED. RETURNED PMT FEE 25.00 ASSESSED
  04/09/2026 23:12  SYS       LATE FEE 35.00 ASSESSED
  04/12/2026 23:10  SYS       CYCLE STMT. FIN CHG 39.84
  04/15/2026 11:48  MMURPHY   OB HM# NO LONGER IN SVC

41133519
  06/14/2023 07:13  SYS       PD IN FULL. ACCT CLOSED

41135920
  01/10/2026 13:28  DTRAN     OB RPC VER DOB. PTP 100.00 01/13
  04/05/2026 13:25  SYS       PMT 100.00 WEB

41137493
  01/02/2026 12:34  SYS       PMT 25.50 PHONE/DEBIT CARD
  03/17/2026 18:01  MMURPHY   OB HM# NO ANS
  04/13/2026 15:59  DTRAN     EMAIL BOUNCED

41138876
  02/27/2026 12:06  MMURPHY   OB RPC, SAYS PAID AT STORE, NOT POSTED YET

41141621
  12/15/2022 08:37  SYS       PD IN FULL. ACCT CLOSED

41142189
  01/13/2026 10:59  MMURPHY   OB RPC, SAYS PAID AT STORE, NOT POSTED YET
  01/28/2026 09:02  DIALER    LTR 2 MAILED
  03/24/2026 09:45  SYS       PMT 125.18 STORE
  04/06/2026 13:17  DTRAN     INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ
  04/14/2026 11:03  DIALER    OB RPC, HRS CUT, WILL CALL BACK

41143720
  02/01/2026 13:57  MMURPHY   CH GAVE NEW ADDR, VER DOB/SSN4. KEYED
  04/15/2026 17:20  SYS       PMT 85.42 CHECK

41151921
  01/22/2026 09:37  SYS       PMT 60.00 WEB
  02/11/2026 12:20  DTRAN     INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ
  04/13/2026 14:30  MMURPHY   RPC WILL PAY ON PAYDAY

41153804
  01/23/2026 11:14  MMURPHY   INB CH ASKED DUE DATE, GAVE INFO
  03/09/2026 13:05  MMURPHY   OB RPC, SAYS PAID AT STORE, NOT POSTED YET

41163204
  02/21/2026 14:25  DIALER    DIALER NO CONTACT
  04/09/2026 10:30  SYS       PMT 100.00 STORE

41170610
  01/06/2026 18:27  MMURPHY   OB RPC VER DOB. PTP 60.18 01/10
  02/10/2026 09:30  DIALER    OB RPC, HRS CUT, WILL CALL BACK
  02/19/2026 12:48  DIALER    INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ
  02/25/2026 12:14  MMURPHY   OB RPC, HRS CUT, WILL CALL BACK
  03/23/2026 15:55  SYS       PMT 60.18 STORE
  04/06/2026 13:51  DIALER    INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ

41171112
  01/10/2026 09:01  MMURPHY   OB RPC, HRS CUT, WILL CALL BACK
  01/16/2026 11:42  MMURPHY   LTR 2 MAILED
  03/31/2026 16:04  MMURPHY   BROKEN PTP. OB NO ANS
  04/01/2026 14:50  MMURPHY   OB RPC, SAYS PAID AT STORE, NOT POSTED YET
  04/10/2026 08:15  DTRAN     OB CELL LM W/ 3RD PTY, NO DISCLOSURE

41174501
  02/26/2026 06:20  SYS       PMT 80.00 PHONE/DEBIT CARD
  03/27/2026 09:49  MMURPHY   OB WK# NOT AVAIL
  04/07/2026 14:53  MMURPHY   RPC WILL PAY ON PAYDAY
  04/13/2026 08:30  MMURPHY   ACCT REVIEWED NO ACTION
  04/13/2026 18:55  DIALER    OB RPC, SAYS PAID AT STORE, NOT POSTED YET

41175023
  06/30/2022 06:34  SYS       PD IN FULL. ACCT CLOSED

41178650
  01/12/2026 09:21  MMURPHY   OB RPC VER DOB. PTP 125.00 01/16

41179397
  01/22/2026 13:34  SYS       PMT 30.00 PHONE/DEBIT CARD
  01/23/2026 08:06  MMURPHY   OB RPC VER DOB. PTP 30.00 01/28
  03/23/2026 09:07  MMURPHY   OB RPC, HRS CUT, WILL CALL BACK
  03/23/2026 12:51  MMURPHY   INB CH RE DELIVERY OF MATTRESS, XFER STORE
  04/16/2026 11:29  MMURPHY   RPC WILL PAY ON PAYDAY
  04/16/2026 16:04  MMURPHY   INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ

41179463
  04/06/2026 17:45  MMURPHY   OB RPC VER DOB. PTP 85.00 04/10

41186242
  01/06/2026 10:41  DIALER    OB CELL LM W/ 3RD PTY, NO DISCLOSURE
  01/19/2026 19:01  MMURPHY   OB HM# NO ANS

41191485
  01/12/2026 16:49  DTRAN     RPC WILL PAY ON PAYDAY
  03/02/2026 06:23  SYS       PMT 50.00 PHONE/DEBIT CARD

41191926
  01/23/2026 14:24  MMURPHY   OB HM# NO ANS

41194333
  01/24/2026 19:34  DIALER    INB CH RE DELIVERY OF MATTRESS, XFER STORE
  02/10/2026 08:20  MMURPHY   OB HM# BUSY
  02/16/2026 12:46  DTRAN     INB CH ASKED DUE DATE, GAVE INFO
  03/22/2026 07:50  SYS       PMT 110.00 PHONE/DEBIT CARD

41195822
  03/27/2026 07:52  SYS       PMT 50.00 PHONE/DEBIT CARD

41196003
  02/06/2026 10:50  DIALER    TEXT SENT
  02/17/2026 09:48  DIALER    LTR 1 MAILED
  02/25/2026 14:41  MMURPHY   LTR 1 MAILED
  03/11/2026 19:12  SYS       PMT 30.50 STORE
  03/30/2026 14:53  MMURPHY   OB CELL LM ON VM
  03/31/2026 09:21  MMURPHY   LTR 2 MAILED

41197364
  02/12/2026 19:26  MMURPHY   ACCT REVIEWED NO ACTION
  02/16/2026 16:48  MMURPHY   OB CELL LM ON VM

41198301
  03/13/2026 19:29  MMURPHY   LTR 1 MAILED
  04/05/2026 08:10  SYS       PMT 85.42 WEB

41202318
  03/08/2026 20:55  SYS       PMT 125.18 CHECK
  03/23/2026 09:32  DTRAN     OB HM# NO ANS

41202366
  01/30/2026 17:05  MMURPHY   OB HM# NO ANS
  02/13/2026 17:41  SYS       PMT 125.42 CHECK
  04/14/2026 08:49  MMURPHY   LTR 1 MAILED

41204515
  03/02/2026 11:42  MMURPHY   EMAIL BOUNCED
  03/20/2026 19:04  SYS       PMT 35.42 CHECK
  04/13/2026 10:10  MMURPHY   OB HM# BUSY

41207116
  03/23/2026 12:57  SYS       PMT 40.00 CHECK
  04/07/2026 09:39  MMURPHY   LTR 1 MAILED

41210627
  04/15/2026 07:05  SYS       PMT 100.50 CHECK

41222401
  02/25/2026 16:40  MMURPHY   ACCT REVIEWED NO ACTION
  04/13/2026 18:00  MMURPHY   LTR 1 MAILED

41223060
  01/22/2026 17:59  MMURPHY   OB RPC VER DOB. PTP 60.00 01/28
  01/30/2026 15:17  MMURPHY   OB CELL LM ON VM
  03/09/2026 08:57  DIALER    OB RPC, SAYS PAID AT STORE, NOT POSTED YET
  03/28/2026 15:15  SYS       PMT 60.00 STORE

41228310
  01/10/2026 12:47  MMURPHY   INB CH RE DELIVERY OF MATTRESS, XFER STORE
  02/09/2026 17:59  MMURPHY   OB RPC VER DOB. PTP 80.42 02/15
  02/21/2026 11:52  MMURPHY   OB HM# BUSY
  02/21/2026 14:30  SYS       PMT 80.42 PHONE/DEBIT CARD
  03/02/2026 19:34  MMURPHY   OB RPC VER DOB. PTP 80.42 03/12
  04/09/2026 10:29  DIALER    LTR 2 MAILED

41231203
  01/13/2026 19:20  MMURPHY   OB RPC VER DOB. PTP 85.00 01/22
  02/02/2026 11:11  DTRAN     LTR 1 MAILED
  03/28/2026 10:04  MMURPHY   OB CELL LM W/ 3RD PTY, NO DISCLOSURE
  04/01/2026 18:30  MMURPHY   ACCT REVIEWED NO ACTION

41233875
  06/19/2022 07:12  SYS       PD IN FULL. ACCT CLOSED

41235927
  03/13/2026 16:56  SYS       PMT 85.00 PHONE/DEBIT CARD
  03/28/2026 13:51  DTRAN     INB CH ASKED DUE DATE, GAVE INFO
  04/03/2026 19:53  DTRAN     OB RPC VER DOB. PTP 85.00 04/06

41240553
  04/15/2026 07:54  SYS       PMT 140.50 STORE

41240872
  08/03/2022 06:24  SYS       PD IN FULL. ACCT CLOSED

41244476
  02/05/2026 15:23  DTRAN     OB RPC VER DOB. PTP 125.00 02/14
  02/16/2026 15:00  MMURPHY   RPC WILL PAY ON PAYDAY
  02/27/2026 05:24  SYS       PMT 125.00 WEB
  03/05/2026 17:41  DIALER    OB WK# NOT AVAIL
  03/09/2026 10:08  MMURPHY   OB WK# NOT AVAIL
  03/16/2026 19:44  MMURPHY   OB CELL LM W/ 3RD PTY, NO DISCLOSURE

41246779
  02/09/2026 19:58  MMURPHY   LTR 1 MAILED
  02/13/2026 09:31  MMURPHY   DIALER NO CONTACT
  02/24/2026 17:48  MMURPHY   OB CELL LM ON VM

41247440
  04/10/2026 06:49  SYS       PMT 80.50 CHECK

41247770
  11/27/2023 06:50  SYS       PD IN FULL. ACCT CLOSED. CREDIT REMAINS

41248589
  01/06/2026 19:56  DTRAN     OB RPC VER DOB. PTP 80.00 01/15
  03/31/2026 14:08  DIALER    TEXT SENT
  04/15/2026 12:20  MMURPHY   ACCT REVIEWED NO ACTION

41249215
  02/03/2026 15:09  SYS       PMT 100.42 STORE
  02/05/2026 09:31  MMURPHY   DIALER NO CONTACT
  02/16/2026 11:58  DTRAN     INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ
  02/26/2026 15:29  MMURPHY   OB RPC VER DOB. PTP 100.42 03/03
  04/06/2026 09:32  MMURPHY   INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ

41249689
  02/02/2026 19:39  MMURPHY   OB CELL LM W/ 3RD PTY, NO DISCLOSURE
  04/05/2026 17:02  SYS       PMT 60.00 PHONE/DEBIT CARD

41250670
  09/17/2022 06:33  SYS       PD IN FULL. ACCT CLOSED

41252275
  03/25/2026 08:53  SYS       PMT 60.00 CHECK

41252845
  04/01/2026 14:05  MMURPHY   INB CH VER DOB/SSN4 RE LATE STMT. STMT GOING TO OLD ADDR. NEW ADDR 10641 WILBURFORCE ST APT 2255 HOUSTON TX 77088 - KEY THIS
  04/10/2026 17:27  SYS       PMT 110.18 WEB

41253758
  01/20/2026 17:51  MMURPHY   LTR 1 MAILED
  02/16/2026 13:17  MMURPHY   LTR 1 MAILED
  04/02/2026 14:17  MMURPHY   LTR 1 MAILED

41258727
  01/14/2026 09:23  MMURPHY   LTR 1 MAILED
  03/18/2026 20:20  SYS       PMT 40.42 WEB
  04/14/2026 19:22  MMURPHY   BROKEN PTP. OB LM

41262641
  02/03/2026 10:29  MMURPHY   OB CELL LM ON VM
  02/18/2026 12:13  SYS       PMT 110.50 CHECK

41262817
  01/13/2026 15:17  DIALER    OB HM# BUSY
  01/21/2026 11:43  MMURPHY   BROKEN PTP. LTR 2 SENT
  01/26/2026 14:26  DTRAN     OB RPC, SAYS PAID AT STORE, NOT POSTED YET
  01/27/2026 11:27  MMURPHY   OB WK# NOT AVAIL
  02/20/2026 20:22  SYS       PMT 50.18 WEB

41264576
  10/05/2022 09:46  SYS       PD IN FULL. ACCT CLOSED

41268206
  02/15/2026 13:35  SYS       PMT 100.00 STORE
  03/31/2026 18:15  DIALER    INB CH ASKED DUE DATE, GAVE INFO
  04/11/2026 15:48  MMURPHY   INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ

41268670
  01/12/2026 14:06  SYS       PMT 110.00 PHONE/DEBIT CARD
  02/18/2026 08:01  DTRAN     OB HM# NO ANS

41268891
  02/26/2026 08:37  SYS       PMT 85.50 STORE
  03/10/2026 11:30  MMURPHY   OB CELL LM ON VM

41272006
  09/08/2022 06:22  SYS       PD IN FULL. ACCT CLOSED. CREDIT REMAINS

41277001
  02/16/2026 19:25  MMURPHY   OB RPC VER DOB. PTP 140.00 02/22
  04/03/2026 14:35  SYS       PMT 140.00 ACH

41277650
  01/15/2026 19:35  DTRAN     TEXT SENT
  02/19/2026 11:21  DTRAN     INB CH ASKED DUE DATE, GAVE INFO
  03/28/2026 13:24  MMURPHY   OB CELL LM ON VM

41296517
  04/03/2026 14:12  SYS       PMT 125.50 WEB

41298772
  01/19/2026 17:09  MMURPHY   OB RPC VER DOB. PTP 110.42 01/24
  01/30/2026 15:00  MMURPHY   OB RPC VER DOB. PTP 110.42 02/09
  02/21/2026 14:53  DIALER    BROKEN PTP. OB NO ANS
  03/04/2026 09:26  SYS       PMT 110.42 PHONE/DEBIT CARD
  03/21/2026 17:56  DTRAN     CH GAVE NEW ADDR, VER DOB/SSN4. KEYED

41304482
  01/24/2026 19:54  SYS       PMT 60.00 WEB
  01/26/2026 18:08  DTRAN     OB HM# BUSY
  01/31/2026 15:48  DIALER    EMAIL BOUNCED
  02/20/2026 09:03  MMURPHY   BROKEN PTP. LTR 2 SENT
  04/09/2026 17:03  MMURPHY   TEXT SENT

41307318
  04/07/2026 19:52  SYS       PMT 35.00 CHECK

41308799
  04/11/2026 06:15  SYS       PMT 40.18 STORE

41318393
  03/31/2022 07:10  SYS       PD IN FULL. ACCT CLOSED

41319013
  01/24/2026 18:19  MMURPHY   DIALER NO CONTACT
  02/20/2026 16:06  SYS       PMT 85.00 STORE

41322445
  02/23/2026 12:13  DIALER    OB WK# NOT AVAIL
  04/04/2026 09:49  DIALER    INB CH ASKED DUE DATE, GAVE INFO

41323064
  03/09/2026 11:45  MMURPHY   RPC WILL PAY ON PAYDAY
  03/11/2026 05:05  SYS       PMT 50.00 ACH
  03/28/2026 16:26  MMURPHY   OB RPC, HRS CUT, WILL CALL BACK
  04/01/2026 15:15  MMURPHY   DIALER NO CONTACT

41326091
  04/10/2026 09:41  SYS       PMT 60.50 STORE

41336017
  07/26/2022 09:56  SYS       PD IN FULL. ACCT CLOSED

41339935
  02/10/2026 07:32  SYS       PMT 75.00 PHONE/DEBIT CARD
  02/22/2026 17:39  MMURPHY   CH GAVE NEW ADDR, VER DOB/SSN4. KEYED
  04/11/2026 13:37  DTRAN     DIALER NO CONTACT

41341248
  03/28/2026 09:30  DIALER    OB RPC VER DOB. PTP 75.00 03/31
  04/15/2026 17:59  SYS       PMT 75.00 STORE

41342246
  03/27/2026 15:10  MMURPHY   OB HM# NO ANS
  04/03/2026 13:14  MMURPHY   OB HM# NO ANS

41343456
  01/08/2026 17:56  DTRAN     EMAIL BOUNCED

41345122
  01/20/2026 17:00  MMURPHY   ACCT REVIEWED NO ACTION
  02/04/2026 16:14  MMURPHY   ACCT REVIEWED NO ACTION

41346799
  01/16/2026 14:25  MMURPHY   OB RPC VER DOB. PTP 40.42 01/27
  01/26/2026 10:25  MMURPHY   LTR 2 MAILED
  02/02/2026 17:29  MMURPHY   OB WK# NOT AVAIL
  02/23/2026 19:40  SYS       PMT 40.42 CHECK
  04/03/2026 11:12  MMURPHY   INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ

41349484
  01/07/2026 16:48  MMURPHY   OB HM# BUSY
  01/20/2026 15:04  MMURPHY   LTR 2 MAILED
  03/09/2026 11:15  SYS       PMT 100.18 CHECK
  03/20/2026 15:32  MMURPHY   INB CH RE DELIVERY OF MATTRESS, XFER STORE
  03/27/2026 12:27  DIALER    OB WK# NOT AVAIL

41350094
  01/22/2026 12:10  DIALER    OB RPC VER DOB. PTP 50.42 01/31
  01/28/2026 18:41  DTRAN     INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ
  02/02/2026 12:34  MMURPHY   OB RPC VER DOB. PTP 50.42 02/06
  02/10/2026 06:34  SYS       PMT 50.42 WEB
  02/23/2026 10:06  DIALER    OB HM# BUSY
  04/08/2026 11:28  MMURPHY   TEXT SENT

41350523
  03/31/2026 16:41  SYS       PMT 140.18 STORE

41350927
  03/05/2026 18:38  MMURPHY   EMAIL BOUNCED
  03/23/2026 17:19  DIALER    INB CH RE DELIVERY OF MATTRESS, XFER STORE

41352090
  01/22/2026 19:50  MMURPHY   TEXT SENT
  02/14/2026 09:45  DTRAN     TEXT SENT
  02/19/2026 12:25  SYS       PMT 80.00 STORE
  03/02/2026 13:29  MMURPHY   INB CH RE DELIVERY OF MATTRESS, XFER STORE
  03/30/2026 10:49  MMURPHY   LTR 2 MAILED

41356611
  01/12/2026 09:20  SYS       PMT 45.00 CHECK
  02/11/2026 09:20  SYS       PMT 45.00 CHECK
  02/13/2026 11:28  MMURPHY   DIALER NO CONTACT
  02/17/2026 16:27  MMURPHY   DIALER NO CONTACT
  03/12/2026 09:21  SYS       PMT 45.00 CHECK
  04/14/2026 16:38  CARDSVC   INB RQST REPLACEMENT CARD - SAYS LOST. SHIP TO ADDR IN PORTAL QUEUE ONCE POSTED. CARD ORDER PENDING
  04/14/2026 16:41  CARDSVC   ASKED ABOUT CREDIT LINE INCREASE

41365589
  03/31/2026 18:10  SYS       PMT 25.18 CHECK

41372243
  01/17/2026 15:20  DIALER    EMAIL BOUNCED
  01/22/2026 07:32  SYS       PMT 25.00 CHECK
  02/14/2026 19:25  DTRAN     RPC WILL PAY ON PAYDAY
  03/18/2026 16:53  MMURPHY   BROKEN PTP. OB NO ANS

41375059
  03/02/2026 14:59  SYS       PMT 140.42 STORE
  03/02/2026 19:23  DIALER    RPC WILL PAY ON PAYDAY

41376676
  02/01/2026 17:32  SYS       PMT 30.00 STORE
  02/19/2026 08:54  DIALER    LTR 1 MAILED

41377006
  01/07/2026 08:29  MMURPHY   LTR 2 MAILED
  03/02/2026 12:54  MMURPHY   EMAIL BOUNCED
  03/02/2026 18:56  MMURPHY   OB RPC VER DOB. PTP 125.42 03/14
  03/21/2026 10:01  MMURPHY   INB CH WANTS LATE FEE WAIVED, DENIED 2ND REQ
  03/23/2026 15:19  DTRAN     EMAIL BOUNCED

41377168
  02/02/2026 14:08  DIALER    LTR 2 MAILED
  03/27/2026 20:28  SYS       PMT 110.42 STORE

41387252
  02/03/2026 05:10  SYS       PMT 140.00 CHECK
  02/11/2026 12:44  MMURPHY   LTR 1 MAILED

41389561
  01/13/2024 09:13  SYS       PD IN FULL. ACCT CLOSED

41390476
  01/20/2026 09:12  DTRAN     INB CH RE DELIVERY OF MATTRESS, XFER STORE
  02/13/2026 10:26  MMURPHY   CH GAVE NEW ADDR, VER DOB/SSN4. KEYED
  03/04/2026 12:25  SYS       PMT 140.00 PHONE/DEBIT CARD
  03/14/2026 09:50  MMURPHY   DIALER NO CONTACT

41394027
  04/05/2026 07:21  SYS       PMT 85.50 CHECK
  04/09/2026 14:08  MMURPHY   LTR 2 MAILED

41398784
  03/02/2026 13:25  SYS       PMT 75.00 STORE
  03/23/2026 13:04  MMURPHY   INB CH ASKED DUE DATE, GAVE INFO

41400937
  01/19/2026 13:58  MMURPHY   OB HM# NO ANS

… (the rest is in the original file)
```

## Legal\_hold\_LH-2026-031.eml

[Open the file](inputs/Legal_hold_LH-2026-031.eml) · email, 1 KB

```
From: Earl Reid <earl.reid@lindalehomestores.com>
To: Credit Operations Supervisors <creditops-supervisors@lindalehomestores.com>
Cc: Michael Parker <michael.parker@lindalehomestores.com>
Date: Wed, 15 Apr 2026 16:12:08 -0500
Subject: LEGAL HOLD LH-2026-031 - service plan financing

Supervisors,

We have been served in a matter about extended service plans. Effective now, and until I release it in writing, preserve every installment contract that financed a service plan (ESP) at Store 112 or Store 118 and was opened from January 1, 2021 through June 30, 2022. It does not matter whether the contract is open, paid, charged off or coded deceased.

Two things to know about the stores. Store 118 was Store 084 until it was renumbered on September 1, 2021, and CMS never changed the number on contracts opened before that date. Store 112 has always been 112.

Preserve means nothing is purged, merged or deleted. Ordinary maintenance such as address changes can carry on.

Each desk: put hold code L on the contracts in scope and send me the count by Friday April 24. The conversion does not change any of this.

Earl Reid
Litigation Paralegal, Legal Department
Lindale Home Stores, Inc.
```

## NCOALink\_return\_LCS14\_20260413.csv

[Open the file](inputs/NCOALink_return_LCS14_20260413.csv) · CSV table, 9 KB

| SEQ | ACCT | NAME\_IN | ADDR1\_IN | ADDR2\_IN | CITY\_IN | ST\_IN | ZIP\_IN | RTN\_CD | MOVE\_TYPE | MOVE\_EFF\_YYYYMM | NEW\_ADDR1 | NEW\_ADDR2 | NEW\_CITY | NEW\_ST | NEW\_ZIP4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0001 | 41196003 | JANET C HUNT | 3959 RYAN ST |   | LAKE CHARLES | LA | 70601 | A | I | 202601 | 2360 DOMINION DR |   | KATY | TX | 77449-7130 |
| 0002 | 41622979 | KEVIN D GRAHAM | 10008 KIRKMAN ST |   | LAKE CHARLES | LA | 70601 | A | I | 202512 | 14327 RYAN ST | APT 2214 | LAKE CHARLES | LA | 70601-5236 |
| 0003 | 41235927 | HOWARD G COOPER | 6042 COTTAGE ST |   | HOUSTON | TX | 77009 | A | I | 202511 | 11290 COOK RD | APT 340 | HOUSTON | TX | 77072-1128 |
| 0004 | 41349484 | KEVIN W RAMOS | 6799 FULTON ST |   | HOUSTON | TX | 77009 | A | I | 202507 | 6961 GRAND PARK DR | APT 309 | MISSOURI CITY | TX | 77489-2526 |
| 0005 | 41365589 | RENE T GARDNER | 11579 HELMERS ST |   | HOUSTON | TX | 77009 | 02 | I | 202509 |   |   |   |   |   |
| 0006 | 41377006 | MONIQUE R COOPER | 12920 HELMERS ST |   | HOUSTON | TX | 77009 | 02 | I | 202601 |   |   |   |   |   |
| 0007 | 41543074 | QUINCY D MORALES | 10662 STUDEWOOD ST |   | HOUSTON | TX | 77009 | A | I | 202511 | 8679 FRY RD | APT 130 | KATY | TX | 77449-4858 |
| 0008 | 41794411 | GUADALUPE MEYER | 9528 GALE ST |   | HOUSTON | TX | 77009 | A | I | 202508 | 11876 ENTERPRISE BLVD |   | LAKE CHARLES | LA | 70601-6206 |
| 0009 | 41862729 | SANDRA A FREEMAN | 14783 GALE ST |   | HOUSTON | TX | 77009 | A | I | 202411 | 154 PINE FOREST LN |   | HOUSTON | TX | 77084-3093 |
| 0010 | 41991995 | ERNEST V WARREN | 2886 HELMERS ST |   | HOUSTON | TX | 77009 | A | I | 202601 | 5498 ATASCOCITA RD |   | HUMBLE | TX | 77338-1285 |
| 0011 | 72644257 | RENE N DIXON | 14446 STUDEWOOD ST |   | HOUSTON | TX | 77009 | A | I | 202512 | 12788 GARTH RD |   | BAYTOWN | TX | 77521-1337 |
| 0012 | 72860218 | GLORIA S SULLIVAN | 12671 FULTON ST | APT 235 | HOUSTON | TX | 77009 | A | F | 202509 | 8231 BELLAIRE BLVD |   | HOUSTON | TX | 77072-1749 |
| 0013 | 41027059 | REGINALD N WAGNER | 2812 HOLLY PARK DR |   | HOUSTON | TX | 77015 | A | I | 202602 | 12430 BREEN ST |   | HOUSTON | TX | 77088-6031 |
| 0014 | 41492329 | VICTOR F WRIGHT | 8291 HOLLY PARK DR |   | HOUSTON | TX | 77015 | 05 | I | 202603 |   |   |   |   |   |
| 0015 | 41798301 | QUINCY M BROWN | 1233 WALLISVILLE RD |   | HOUSTON | TX | 77015 | A | F | 202510 | 14206 PRESTON AVE |   | PASADENA | TX | 77502-9100 |
| 0016 | 72486317 | CAROLYN N NGUYEN | 10264 FREEPORT ST |   | HOUSTON | TX | 77015 | A | F | 202602 | 1340 BELLAIRE BLVD |   | HOUSTON | TX | 77072-4395 |
| 0017 | 41308799 | STEVEN A MCDONALD | 6279 BELFORT ST |   | HOUSTON | TX | 77033 | 06 |   |   |   |   |   |   |   |
| 0018 | 41326091 | PATRICIA L HEBERT | 12725 BELFORT ST |   | HOUSTON | TX | 77033 | A | F | 202511 | 12628 COMMON ST |   | LAKE CHARLES | LA | 70601-3024 |
| 0019 | 41436430 | ALICIA R KENNEDY | 7203 BELFORT ST | APT 162 | HOUSTON | TX | 77033 | A | F | 202601 | 11259 CYPRESSWOOD DR |   | SPRING | TX | 77373-6041 |
| 0020 | 72850650 | MELISSA J DUNN | 6274 SELINSKY RD | APT 200 | HOUSTON | TX | 77033 | A | I | 202511 | 1673 HOLLY PARK DR |   | HOUSTON | TX | 77015-9449 |
| 0021 | 41019471 | LORENA B FERNANDEZ | 3341 BELLAIRE BLVD |   | HOUSTON | TX | 77072 | A | I | 202602 | 185 PRESTON AVE |   | PASADENA | TX | 77502-4174 |
| 0022 | 41137493 | LUIS E ROSE | 14873 HIGH STAR DR | APT 2126 | HOUSTON | TX | 77072 | A | I | 202601 | 8585 HARRIS AVE | APT 2230 | PASADENA | TX | 77502-1254 |
| 0023 | 41143720 | RENE N ARNOLD | 8686 COOK RD | APT 3278 | HOUSTON | TX | 77072 | A | I | 202602 | 11082 COMMON ST |   | LAKE CHARLES | LA | 70601-4464 |
| 0024 | 41207116 | HECTOR H RUSSELL | 13189 HIGH STAR DR |   | HOUSTON | TX | 77072 | A | F | 202512 | 6859 HARRIS AVE |   | PASADENA | TX | 77502-6772 |
| 0025 | 41339935 | ALICIA R GARZA | 857 COOK RD |   | HOUSTON | TX | 77072 | A | I | 202507 | 2522 KEITH HARROW BLVD | APT 2209 | HOUSTON | TX | 77084-5445 |
| 0026 | 41412087 | MONIQUE M NELSON | 11941 COOK RD |   | HOUSTON | TX | 77072 | A | I | 202503 | 2690 TEXAS PKWY |   | MISSOURI CITY | TX | 77489-7421 |
| 0027 | 41426812 | WILLIAM W SILVA | 6900 BELLAIRE BLVD |   | HOUSTON | TX | 77072 | 12 |   |   |   |   |   |   |   |
| 0028 | 41437850 | LINDA T BELL | 5585 BEECHNUT ST |   | HOUSTON | TX | 77072 | A | I | 202602 | 13406 UVALDE RD |   | HOUSTON | TX | 77015-5153 |
| 0029 | 41869563 | QUINCY A WRIGHT | 6504 BOONE RD |   | HOUSTON | TX | 77072 | 02 | I | 202512 |   |   |   |   |   |
| 0030 | 41170610 | NORMA H BRADLEY | 7129 LANGHAM CREEK DR |   | HOUSTON | TX | 77084 | A | I | 202508 | 2155 OLD HUMBLE RD |   | HUMBLE | TX | 77338-2783 |
| 0031 | 41202366 | ANDRE F OLSON | 3098 PINE FOREST LN |   | HOUSTON | TX | 77084 | A | F | 202602 | 9041 FRY RD |   | KATY | TX | 77449-9571 |
| 0032 | 41246779 | RENATA OCAMPO | 15222 KEITH HARROW BLVD |   | HOUSTON | TX | 77084 | A | I | 202603 | 5518 LAZY TIMBER DR |   | HUMBLE | TX | 77338-1278 |
| 0033 | 41602909 | QUINCY V HICKS | 7761 LANGHAM CREEK DR | APT 235 | HOUSTON | TX | 77084 | A | I | 202509 | 5823 CYPRESSWOOD DR |   | SPRING | TX | 77373-1536 |
| 0034 | 41613621 | TERESA B SHAW | 6510 FOREST TRAIL DR |   | HOUSTON | TX | 77084 | A | I | 202603 | 13412 GRAND PARK DR |   | MISSOURI CITY | TX | 77489-6017 |
| 0035 | 41646532 | HOWARD D LANDRY | 5179 BARKER CYPRESS RD | APT 175 | HOUSTON | TX | 77084 | 02 | I | 202511 |   |   |   |   |   |
| 0036 | 41740295 | JAMES W LONG | 7842 PINE FOREST LN | APT 3116 | HOUSTON | TX | 77084 | A | I | 202510 | 14498 SARAH ST |   | BEAUMONT | TX | 77705-1835 |
| 0037 | 41793952 | JANET R YOUNG | 12366 KEITH HARROW BLVD |   | HOUSTON | TX | 77084 | A | I | 202512 | 13064 CULLEN BLVD | APT 2105 | HOUSTON | TX | 77033-4411 |
| 0038 | 41010835 | BEVERLY C CUNNINGHAM | 14840 BREEN ST |   | HOUSTON | TX | 77088 | A | F | 202510 | 3206 HEARDS LN |   | GALVESTON | TX | 77551-8450 |
| 0039 | 41017324 | VERONICA K RAY | 13894 ELLA BLVD |   | HOUSTON | TX | 77088 | 16 |   |   |   |   |   |   |   |
| 0040 | 41132802 | RAYMOND A TILLOTSON | 9414 DEER TRAIL DR |   | HOUSTON | TX | 77088 | A | I | 202603 | 1506 SAUMS RD |   | KATY | TX | 77449-8405 |
| 0041 | 41268206 | ALFREDO D HENRY | 2776 DEER TRAIL DR |   | HOUSTON | TX | 77088 | A | I | 202509 | 8335 GRAND PARK DR |   | MISSOURI CITY | TX | 77489-9883 |
| 0042 | 41390476 | TRAVIS M THOMAS | 4354 BREEN ST |   | HOUSTON | TX | 77088 | A | I | 202503 | 8900 N MAIN ST | APT 224 | BAYTOWN | TX | 77521-3755 |
| 0043 | 41625431 | MELISSA H BRYANT | 12158 ELLA BLVD | APT 2335 | HOUSTON | TX | 77088 | A | I | 202411 | 9489 61ST ST |   | GALVESTON | TX | 77551-5431 |
| 0044 | 41757545 | TERRENCE R RICHARDSON | 9625 ELLA BLVD | APT 2294 | HOUSTON | TX | 77088 | 02 | I | 202601 |   |   |   |   |   |
| 0045 | 72800815 | MONIQUE B HALL | 1682 WILBURFORCE ST |   | HOUSTON | TX | 77088 | A | I | 202512 | 7450 SELINSKY RD | APT 3222 | HOUSTON | TX | 77033-6667 |
| 0046 | 41647587 | CLARENCE M CRUZ | PO BOX 2338 |   | HOUSTON | TX | 77288 | 03 | I | 202507 |   |   |   |   |   |
| 0047 | 72135784 | PHILLIP M ROBERTSON | PO BOX 8591 |   | HOUSTON | TX | 77288 | 03 | I | 202603 |   |   |   |   |   |
| 0048 | 41057504 | LATOYA B PERRY | 3767 HOUSTON AVE | APT 1319 | HUMBLE | TX | 77338 | A | I | 202603 | 3757 MAXEY RD |   | HOUSTON | TX | 77015-2785 |
| 0049 | 41085823 | GLORIA A JORDAN | 7655 ATASCOCITA RD |   | HUMBLE | TX | 77338 | 02 | I | 202510 |   |   |   |   |   |
| 0050 | 41669042 | MICHAEL N MASON | 8187 HOUSTON AVE |   | HUMBLE | TX | 77338 | A | F | 202603 | 12743 OLD HUMBLE RD |   | HUMBLE | TX | 77338-2703 |
| 0051 | 41756177 | WILLIAM R GRAHAM | 4000 OLD HUMBLE RD |   | HUMBLE | TX | 77338 | 13 |   |   |   |   |   |   |   |
| 0052 | 41880107 | RHONDA T HILL | 11862 CYPRESS TRACE DR |   | SPRING | TX | 77373 | A | I | 202409 | 10245 CROSBY CEDAR BAYOU RD |   | BAYTOWN | TX | 77521-1391 |
| 0053 | 72007437 | PHILLIP B HARRIS | 7677 ALDINE WESTFIELD RD |   | SPRING | TX | 77373 | A | I | 202511 | 10398 ATASCOCITA RD | APT 2243 | HUMBLE | TX | 77338-9880 |
| 0054 | 72394039 | DWAYNE B JIMENEZ | 14448 CYPRESSWOOD DR |   | SPRING | TX | 77373 | A | F | 202508 | 4566 BOONE RD |   | HOUSTON | TX | 77072-3732 |
| 0055 | 72597943 | BRIAN D SHAW | 10395 CYPRESSWOOD DR |   | SPRING | TX | 77373 | A | I | 202601 | 3191 ENTERPRISE BLVD | APT 346 | LAKE CHARLES | LA | 70601-4955 |
| 0056 | 72727156 | JAMES A TREVINO | 13426 LEXINGTON RD |   | SPRING | TX | 77373 | A | I | 202602 | 786 W LITTLE YORK RD |   | HOUSTON | TX | 77088-3855 |
| 0057 | 41050198 | TRAVIS B CARROLL | 9658 SAUMS RD |   | KATY | TX | 77449 | A | I | 202510 | 6322 GARTH RD | APT 1114 | BAYTOWN | TX | 77521-4899 |
| 0058 | 41171112 | BEVERLY J KELLEY | 13160 DOMINION DR |   | KATY | TX | 77449 | A | I | 202507 | 12661 CROSBY CEDAR BAYOU RD |   | BAYTOWN | TX | 77521-6854 |
| 0059 | 41178650 | QUINCY H WHEELOCK | 10550 DOMINION DR | APT 187 | KATY | TX | 77449 | 14 | I | 202510 |   |   |   |   |   |

… (22 more rows in the original file)

## credit\_life\_certificate\_GM-CL-2207.pdf

[Open the file](inputs/credit_life_certificate_GM-CL-2207.pdf) · PDF, 3 KB

```
GULF MERIDIAN LIFE ASSURANCE COMPANY
Certificate of Insurance: Group Decreasing Term Credit Life
Form GM-CL-2207 (TX/LA). Policyholder and Creditor: Lindale Home Stores, Inc.
1. Who is insured
The Insured Debtor is the person or persons named in the Schedule. Under the Single plan, only the one
debtor named is insured. Under the Joint plan, both named debtors are insured for the full amount, and the
benefit is paid once, on the first death.
2. When insurance starts and stops
Insurance starts on the Effective Date. It stops on the earliest of: the date the debt is paid or refinanced; the
scheduled maturity of the debt; the date we receive a written request to cancel; or the date the debt is charged
off. No benefit is payable for a death after insurance has stopped.
3. Amount of benefit
We will pay the amount required to discharge the scheduled unpaid balance of the Contract on the date of
death, up to $15,000. The benefit does not include any installment more than 60 days past due on the date of
death, or fees of any kind.
4. To whom paid
The benefit is paid to the Creditor and applied to the debt. If the benefit is greater than the debt, the
difference is paid to the second beneficiary if one is named, otherwise to the Insured Debtor's estate.
5. Exclusions
No benefit is payable if death results from suicide within one year of the Effective Date, or within six
months of the Effective Date from a condition treated in the six months before it.
6. Notice of claim
Written notice of claim must be given to us within 90 days after the date of death. Notice given by the
Creditor, with the certificate number and the name of the deceased, is sufficient notice. The claim will not be
reduced if it was not reasonably possible to give notice in that time and notice was given as soon as it was.
7. Proof
We require a certified copy of the death certificate, the Contract, and the Creditor's statement of account as
of the date of death. Proof may follow the notice by up to 90 days.
8. Premium refund
If insurance stops before the scheduled maturity, unearned premium is refunded to the person entitled to it.
9. Contestability
We will not contest this insurance, except for non-payment of premium, after it has been in force for two
years during the Insured Debtor's lifetime.
10. Where to send notice
Gulf Meridian Life, Creditor Claims, P.O. Box 88140, Dallas, TX 75288.
claims@gulfmeridianlife.example. Notice is effective on the date sent.
```

## credit\_life\_register\_041726.xlsx

[Open the file](inputs/credit_life_register_041726.xlsx) · Excel workbook, 8 KB

**Sheet: Register**

| Credit Life Register - Desk 14 contracts |   |   |   |   |   |   | as of 04/17/2026 |
|---|---|---|---|---|---|---|---|
| CERT NO | ACCT | PLAN | INSURED DEBTOR(S) | EFFECTIVE | STATUS | STATUS DATE | PREMIUM REFUND DUE |
| GCL-479770 | 72295751 | SINGLE | CURTIS C RAY | 04/08/2020 | ACTIVE |   |   |
| GCL-497148 | 72271685 | SINGLE | HECTOR K STONE | 07/06/2020 | CANCELLED | 11/01/2020 |   |
| GCL-795680 | 72478509 | SINGLE | ANGELA WOODS | 07/30/2020 | REFUND DUE | 07/28/2023 | 63.18 |
| GCL-843242 | 72888832 | SINGLE | LUIS K WEBB | 09/04/2020 | ACTIVE |   |   |
| GCL-821019 | 72865211 | SINGLE | MARIA M CASTILLO | 11/18/2020 | ACTIVE |   |   |
| GCL-861799 | 72569338 | JOINT | STEVEN C HAMILTON / DONNA R OWENS | 03/05/2021 | ACTIVE |   |   |
| GCL-609474 | 72986313 | SINGLE | DUSTIN B GARZA | 03/28/2021 | CANCELLED | 07/25/2021 |   |
| GCL-592207 | 72891747 | SINGLE | CAROLYN R TURNER | 06/15/2021 | ACTIVE |   |   |
| GCL-610658 | 72853048 | SINGLE | RICARDO V MENDEZ | 09/04/2021 | ACTIVE |   |   |
| GCL-554302 | 72809547 | SINGLE | RENE H FISHER | 12/15/2021 | ACTIVE |   |   |
| GCL-507803 | 72767730 | JOINT | MARIA L LYONS / DENISE B LYONS | 01/01/2022 | ACTIVE |   |   |
| GCL-442191 | 72017870 | SINGLE | MELISSA TURNER | 01/03/2022 | ACTIVE |   |   |
| GCL-679917 | 72625551 | SINGLE | ROY M RAMOS | 03/03/2022 | CANCELLED | 05/22/2022 |   |
| GCL-407843 | 72039977 | SINGLE | TRUNG V WRIGHT | 03/04/2022 | ACTIVE |   |   |
| GCL-820355 | 72908840 | SINGLE | JOSE E WILLIS | 03/09/2022 | ACTIVE |   |   |
| GCL-649827 | 72808619 | SINGLE | ALICIA M ARNOLD | 04/01/2022 | ACTIVE |   |   |
| GCL-864764 | 72658747 | SINGLE | CHERYL W MENDEZ | 07/14/2022 | ACTIVE |   |   |
| GCL-681684 | 72924272 | SINGLE | ROSA K PORTERFIELD | 11/15/2022 | ACTIVE |   |   |
| GCL-870220 | 72219154 | SINGLE | DARNELL T BUTLER | 11/27/2022 | ACTIVE |   |   |
| GCL-484420 | 72861684 | SINGLE | CEDRIC WEST | 01/17/2023 | ACTIVE |   |   |
| GCL-752994 | 72623920 | SINGLE | CHERYL A SIMPSON | 03/04/2023 | ACTIVE |   |   |
| GCL-681000 | 72800815 | SINGLE | MONIQUE B HALL | 03/08/2023 | ACTIVE |   |   |
| GCL-475985 | 72863628 | SINGLE | CRYSTAL S SALAZAR | 04/17/2023 | ACTIVE |   |   |
| GCL-412027 | 72791730 | SINGLE | CRYSTAL G HARRIS | 04/20/2023 | CANCELLED | 06/06/2023 |   |
| GCL-485903 | 72702590 | SINGLE | JUSTIN D RAMIREZ | 05/06/2023 | ACTIVE |   |   |
| GCL-592592 | 72921257 | SINGLE | OSCAR S DUNCAN | 06/06/2023 | CANCELLED | 11/10/2023 |   |
| GCL-767236 | 72669395 | SINGLE | PATRICIA K PRICE | 06/10/2023 | ACTIVE |   |   |
| GCL-812710 | 72078086 | SINGLE | SHEILA W JACKSON | 06/14/2023 | ACTIVE |   |   |
| GCL-553135 | 72463157 | SINGLE | MAI F ALVAREZ | 06/21/2023 | ACTIVE |   |   |
| GCL-818828 | 72098080 | SINGLE | MARIA J HUNT | 06/27/2023 | ACTIVE |   |   |
| GCL-679602 | 72186486 | SINGLE | CHERYL V PIERCE | 07/06/2023 | CANCELLED | 10/17/2023 |   |
| GCL-579760 | 72774989 | JOINT | ANTHONY C KELLY / LUIS B DUNCAN | 08/03/2023 | CANCELLED | 10/09/2023 |   |
| GCL-767025 | 72543491 | JOINT | IRMA V THOMAS / CHERYL DIAZ | 10/27/2023 | ACTIVE |   |   |
| GCL-605293 | 72207813 | JOINT | ALFREDO B HAYES / CRYSTAL J HAYES | 12/27/2023 | ACTIVE |   |   |
| GCL-895524 | 72063435 | SINGLE | FELICIA N REED | 01/23/2024 | ACTIVE |   |   |
| GCL-562996 | 72306213 | SINGLE | GLORIA M ESPINOZA | 02/17/2024 | CANCELLED | 11/30/2025 |   |
| GCL-849568 | 72352225 | SINGLE | QUINCY V PETERS | 03/16/2024 | CANCELLED | 05/21/2024 |   |
| GCL-656289 | 72022537 | SINGLE | WALTER G LUNDY | 05/04/2024 | ACTIVE |   |   |
| GCL-887029 | 72068274 | SINGLE | KEVIN S HICKS | 05/07/2024 | ACTIVE |   |   |
| GCL-533715 | 72847433 | SINGLE | LAMAR C HICKS | 05/28/2024 | CANCELLED | 10/14/2024 |   |
| GCL-862543 | 72678395 | SINGLE | BEVERLY J KELLEY | 06/10/2024 | ACTIVE |   |   |
| GCL-735927 | 72159377 | SINGLE | WENDELL S BURNS | 06/22/2024 | ACTIVE |   |   |
| GCL-426587 | 72119267 | SINGLE | WILLIAM J REED | 08/17/2024 | ACTIVE |   |   |
| GCL-704990 | 72597943 | SINGLE | BRIAN D SHAW | 09/07/2024 | CANCELLED | 12/09/2024 |   |
| GCL-761133 | 72505100 | SINGLE | HAROLD E JENNINGS | 09/14/2024 | ACTIVE |   |   |
| GCL-861981 | 72352660 | SINGLE | RAYMOND A TILLOTSON | 10/12/2024 | ACTIVE |   |   |
| GCL-477269 | 72234347 | SINGLE | MELISSA R HOLMES | 10/16/2024 | CANCELLED | 01/17/2025 |   |
| GCL-887897 | 72277715 | JOINT | MINH V PHAN / THUY T PHAN | 11/29/2024 | ACTIVE |   |   |
| GCL-428066 | 72860218 | JOINT | GLORIA S SULLIVAN / JAMES H SULLIVAN | 02/18/2025 | ACTIVE |   |   |
| GCL-705389 | 72756740 | SINGLE | CRYSTAL B HICKS | 06/03/2025 | ACTIVE |   |   |
| GCL-629685 | 72107180 | SINGLE | BRENDA J COLEMAN | 08/13/2025 | CANCELLED | 02/05/2026 |   |

## deceased\_scrub\_results\_041426.csv

[Open the file](inputs/deceased_scrub_results_041426.csv) · CSV table, 3 KB

| REC | ACCT | NAME\_IN | DOB\_IN | SSN4\_IN | NAME\_MATCHED | DOB\_MATCHED | SSN4\_MATCHED | DATE\_OF\_DEATH | SOURCE | SCORE |
|---|---|---|---|---|---|---|---|---|---|---|
| DS001 | 41027059 | REGINALD N WAGNER | 10/30/1961 | 8323 | REGINALD N WAGNER | 10/30/1961 | 8323 | 01/11/2026 | SSA-LADMF | 100 |
| DS002 | 41100563 | HATTIE L CROWDER | 05/11/1949 | 9034 | HATTIE L CROWDER | 05/11/1949 | 9034 | 02/25/2026 | SSA-LADMF | 100 |
| DS003 | 41131315 | LAMAR F EDWARDS | 05/24/1954 | 6774 | LAMAR F EDWARDS | 05/24/1954 | 6774 | 02/27/2026 | SSA-LADMF | 100 |
| DS004 | 41132802 | RAYMOND A TILLOTSON | 05/17/1944 | 3382 | RAYMOND A TILLOTSON | 05/17/1944 | 3382 | 02/11/2026 | SSA-LADMF | 100 |
| DS005 | 41191926 | MICHAEL D WOOD | 04/14/1942 | 1460 | MICHAEL D WOOD | 04/14/1942 | 1442 | 11/30/2025 | OBIT | 84 |
| DS006 | 41197364 | ERNEST C GARDNER | 09/20/1947 | 4155 | ERNEST C GARDNER | 09/20/1947 | 4155 | 02/03/2026 | SSA-LADMF | 100 |
| DS007 | 41253758 | TAMIKA E NELSON | 01/30/1954 | 3539 | TAMIKA E NELSON | 01/30/1954 | 3539 | 02/10/2026 | PROPRIETARY | 100 |
| DS008 | 41400937 | SHEILA E ROBERTS | 12/16/1944 | 6929 | SHEILA E ROBERTS | 12/16/1944 | 6929 | 03/02/2026 | SSA-LADMF | 100 |
| DS009 | 41420466 | SAMUEL C ORTEGA | 03/29/1958 | 0707 | SAMUEL C ORTEGA | 03/29/1958 | 0707 | 01/30/2026 | SSA-LADMF | 100 |
| DS010 | 41603847 | ROBERT L GUIDRY JR | 11/02/1968 | 8127 | ROBERT L GUIDRY | 03/14/1941 | 5560 | 03/19/2026 | SSA-LADMF | 88 |
| DS011 | 41621549 | ALICIA C COX | 12/30/1953 | 6639 | ALICIA C COX | 12/30/1953 | 6639 | 01/24/2026 | SSA-LADMF | 100 |
| DS012 | 41684425 | CAROLYN W BROOKS | 08/28/1957 | 7171 | CAROLYN W BROOKS | 08/28/1957 | 7171 | 02/19/2026 | SSA-LADMF | 100 |
| DS013 | 41709552 | VICTOR G BRADLEY | 05/12/1940 | 3635 | VICTOR G BRADLEY | 06/13/1923 | 3635 | 01/23/2026 | OBIT | 86 |
| DS014 | 41760042 | FELICIA K GUTIERREZ | 05/30/1940 | 4894 | FELICIA K GUTIERREZ | 05/30/1940 | 4894 | 11/28/2025 | PROPRIETARY | 100 |
| DS015 | 41791785 | JAVIER R RUIZ | 11/15/1958 | 7175 | JAVIER R RUIZ | 11/15/1958 | 7175 | 02/11/2026 | PROPRIETARY | 100 |
| DS016 | 41797361 | WILLIAM T AKERS | 10/03/1951 | 7719 | WILLIAM T AKERS | 10/03/1951 | 7719 | 02/14/2026 | SSA-LADMF | 100 |
| DS017 | 41904131 | LAMAR A FREEMAN | 12/21/1960 | 3282 | LAMAR A FREEMAN | 12/21/1960 | 3282 | 02/08/2026 | SSA-LADMF | 100 |
| DS018 | 41908059 | ODESSA B FONTENOT | 12/19/1940 | 2206 | ODESSA B FONTENOT | 12/19/1940 | 2206 | 03/02/2026 | SSA-LADMF | 100 |
| DS019 | 41914643 | CRYSTAL R PIERCE | 04/27/1958 | 8461 | CRYSTAL R PIERCE | 05/28/1946 | 4549 | 11/24/2025 | PROPRIETARY | 79 |
| DS020 | 41946516 | CARLOS G KENNEDY | 07/06/1939 | 3269 | CARLOS G KENNEDY | 08/07/1930 | 3556 | 12/23/2025 | SSA-LADMF | 82 |
| DS021 | 72022537 | PATRICIA A LUNDY | 12/08/1956 | 3980 | PATRICIA A LUNDY | 12/08/1956 | 3980 | 02/22/2026 | SSA-LADMF | 100 |
| DS022 | 72127132 | PATRICIA S BAILEY | 01/25/1955 | 2492 | PATRICIA S BAILEY | 01/25/1955 | 2492 | 01/16/2026 | SSA-LADMF | 100 |
| DS023 | 72277715 | MINH V PHAN | 04/18/1964 | 8164 | MINH V PHAN | 04/18/1964 | 8164 | 01/22/2026 | SSA-LADMF | 100 |
| DS024 | 72306213 | GLORIA M ESPINOZA | 02/12/1953 | 0798 | GLORIA M ESPINOZA | 02/12/1953 | 0798 | 02/06/2026 | SSA-LADMF | 100 |
| DS025 | 72351783 | FLOYD R HOLLIS | 07/07/1946 | 9168 | FLOYD R HOLLIS | 07/07/1946 | 9168 | 03/08/2026 | SSA-LADMF | 100 |
| DS026 | 72384476 | JANET F GORDON | 02/15/1961 | 3513 | JANET F GORDON | 02/15/1961 | 3513 | 03/02/2026 | SSA-LADMF | 100 |
| DS027 | 72495688 | YOLANDA M NICHOLS | 01/16/1939 | 0437 | YOLANDA M NICHOLS | 01/16/1939 | 0437 | 12/28/2025 | OBIT | 100 |
| DS028 | 72505100 | HAROLD E JENNINGS | 06/21/1957 | 6250 | HAROLD E JENNINGS | 06/21/1957 | 6250 | 03/05/2026 | SSA-LADMF | 100 |
| DS029 | 72756740 | CRYSTAL B HICKS | 10/19/1947 | 7684 | CRYSTAL B HICKS | 10/19/1947 | 7684 | 11/26/2025 | OBIT | 100 |

## mail\_scan\_batch\_26-0417-14.pdf

[Open the file](inputs/mail_scan_batch_26-0417-14.pdf) · PDF, 1.9 MB

```
--- page 1 of 23 ---
MAIL SERVICES: DESK 14 SCAN BATCH 26-0417-14
Scanned 04/17/2026 by E. Porter. Order is as it came out of the tray. Items 7, 10 and 12 were in the old
Murphy desk drawer, date stamped but never logged.
Item
What
Stamped
From / re
Pages
1
Letter + court letters
03/30/2026
C. Beck / Tillotson
2
2
Change of address card
04/02/2026
BRIAN V MENDEZ
1
3
Letter, ID card copy
04/02/2026
R. Villasenor
2
4
Change of address card
04/06/2026
Hattie Crowder
1
5
Letter + certificate
04/07/2026
E. Guidry
2
6
Change of address card
04/07/2026
CAROLYN E RAY
1
7
Letter
03/24/2026
G. Mabry
1
8
Change of address card
04/08/2026
ALFREDO E REYES
1
9
Change of address card
04/09/2026
JANET R RICHARDSON
1
10
Law office, certified
12/22/2025
Est. of Kubiak
2
11
Change of address card
04/09/2026
TERESA R MATTHEWS
1
12
Letter + power of attorney
02/24/2026
Y. Fontenot-Lewis
2
13
Change of address card
04/10/2026
QUINCY D MORALES
1
14
Letter + court letters
04/13/2026
C. Pruitt
2
15
Returned mail sheet
04/16/2026
Mail Services
2
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 0
P 001

--- page 2 of 23 ---
RECEIVED  LINDALE CREDIT SVCS
MAR 30 2026
Carla T. Beck
1506 Saums Rd
Katy, TX 77449
March 26, 2026
Lindale Credit Services
P.O. Box 421180, Houston, TX 77242
Re: Raymond A. Tillotson, deceased. Lindale Card 41132802
To whom it may concern:
My father, Raymond Alvin Tillotson, died on February 11, 2026. The court has named me
Independent Executor of his estate, and a copy of my letters is enclosed.
I am settling his debts. Please tell me in writing the amount owed on his Lindale Card so that I can
pay it off. He also bought a refrigerator and a living room set from you on a payment plan in the
fall of 2024, and I would like to know where that stands too.
His house on Deer Trail is being sold and there is nobody there to get the mail. Please send
everything about his accounts to me at the address above from now on.
My sister Denise had a card on his account. I have told her not to use it.
Thank you,
Carla Beck
Carla T. Beck, Independent Executor
Estate of Raymond Alvin Tillotson, Deceased
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 1
P 002

--- page 3 of 23 ---
NO. 541,872
ESTATE OF
RAYMOND ALVIN TILLOTSON,
DECEASED
IN THE PROBATE COURT
NUMBER TWO (2) OF
HARRIS COUNTY, TEXAS
LETTERS TESTAMENTARY
THE STATE OF TEXAS
COUNTY OF HARRIS
I, the undersigned Clerk of the Probate Courts of Harris County, Texas, do hereby certify that on
the 20th day of March, 2026, CARLA TILLOTSON BECK was duly granted by said Court
Letters Testamentary of the Estate of RAYMOND ALVIN TILLOTSON, Deceased, and that she
qualified as Independent Executor, without bond, of said estate on the 20th day of March, 2026,
as the law requires, and that said appointment is still in full force and effect.
Date of death: February 11, 2026
WITNESS my hand and seal of office at Houston, Texas, this 20th day of March, 2026.
SEAL
Deputy Clerk, Probate Courts of Harris County
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 1
P 003

--- page 4 of 23 ---
LINDALE HOME STORES
Change of Address   (Form LCS-22, rev. 6/24)
RECEIVED  LINDALE CREDIT SVCS
APR 02 2026
Account number
41541874
Your name
Brian Mendez
Old street address
5064 Garth Rd Apt 1130
City, state, ZIP
Baytown  TX   77521
New street address
7044 Burke Rd Apt 1283
City, state, ZIP
Pasadena  TX   77502
Phone
(281) 555-6407
This change is for:
me only
everyone on the account (each person must sign)
Signature
Date
Brian Mendez
3/30/26
Signature
Date
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 2
P 004

--- page 5 of 23 ---
RECEIVED  LINDALE CREDIT SVCS
APR 02 2026
March 28, 2026
Lindale Credit Services
P.O. Box 421180, Houston, TX 77242
Account 41345122. CONFIDENTIAL ADDRESS
Dear Lindale,
My name is still on this card account together with my former husband, Hector Villasenor. Our
divorce was final on February 27 and he is supposed to pay it, but I understand I am still on it with
you.
I am writing about my address only. I had to leave for my safety and he does not know where I live.
I am in the Address Confidentiality Program run by the Attorney General of Texas, and a copy of
my card is enclosed. The only address anyone may have for me is the one below. Please do not
send anything for me to the Keith Harrow house, and please do not let any other address for me
show up on anything he can see.
PO Box 12847, Apt 1166
Austin, TX 78711
If you need to reach me, write to me there. It takes about a week longer.
Thank you for being careful with this.
Renata O. Villasenor
Renata Ocampo Villasenor
Date of birth 06/27/1986, last four of SSN 6643
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 3
P 005

--- page 6 of 23 ---
TEXAS ADDRESS CONFIDENTIALITY PROGRAM
Office of the Attorney General
Participant
RENATA OCAMPO VILLASENOR
Participant no.
1166
Substitute address
PO BOX 12847, APT 1166, AUSTIN TX 78711
Expires
03/08/2029
The bearer's actual address is confidential.
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 3
P 006

--- page 7 of 23 ---
LINDALE HOME STORES
Change of Address   (Form LCS-22, rev. 6/24)
RECEIVED  LINDALE CREDIT SVCS
APR 06 2026
Account number
41100563
Your name
Hattie Crowder
Old street address
3318 Southlawn St
City, state, ZIP
Houston  TX   77033
New street address
4671 Harris Ave Apt 2208
City, state, ZIP
Pasadena  TX   77502
Phone
(281) 555-8603
This change is for:
me only
everyone on the account (each person must sign)
Signature
Date
Hattie Crowder
4/2/26
Signature
Date
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 4
P 007

--- page 8 of 23 ---
RECEIVED  LINDALE CREDIT SVCS
APR 07 2026
April 3, 2026
Lindale Credit
My husband Robert Guidry passed away March 19. We were married 61 years. His
certificate is with this letter. The account number off the envelope that came this
week is 41603847.
Please take his name off and put the card in my name. I have had my own card on
it since we opened it and I used it for the house. I can keep paying fifty dollars a
month on it like we always did. Just tell me what we owe.
Our son has the same name as his daddy and gets his mail here too so please be
careful.
Send it to me here at 2718 Fulton St, Houston 77009.
Thank you
Earline Guidry
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 5
P 008

--- page 9 of 23 ---
STATE OF TEXAS    CERTIFICATE OF DEATH
CERTIFIED COPY OF VITAL RECORD     STATE FILE NUMBER 142-26-038117
1. Legal name of deceased
ROBERT LEE GUIDRY
2. Date of death
MARCH 19, 2026
3. Sex
MALE
4. Date of birth
MARCH 14, 1941
5. Age
85
6. Birthplace
ABBEVILLE, LOUISIANA
7. Social Security number
XXX-XX-5560
8. Marital status
MARRIED
9. Surviving spouse
EARLINE MARIE GUIDRY
10. Residence
2718 FULTON ST, HOUSTON, HARRIS COUNTY, TX 77009
11. Informant
EARLINE GUIDRY, WIFE
12. Place of death
HOSPITAL, INPATIENT
13. Disposition
BURIAL, MARCH 27, 2026
14. Manner of death
NATURAL
This is a true and exact reproduction of the document registered in the State Vital Statistics office. Issued March 31, 2026.
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 5
P 009

--- page 10 of 23 ---
LINDALE HOME STORES
Change of Address   (Form LCS-22, rev. 6/24)
RECEIVED  LINDALE CREDIT SVCS
APR 07 2026
Account number
41870883
Your name
Carolyn Ray
Old street address
14778 Common St Apt 211
City, state, ZIP
Lake Charles  LA   70601
New street address
5319 Kirkman St
City, state, ZIP
Lake Charles  LA   70601
Phone
(346) 555-3895
This change is for:
me only
everyone on the account (each person must sign)
Signature
Date
Carolyn Ray
4/3/26
Signature
Date
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 6
P 010

--- page 11 of 23 ---
RECEIVED  LINDALE CREDIT SVCS
MAR 24 2026
Geraldine P. Mabry
8127 Heards Ln, Galveston, TX 77551
March 19, 2026
Lindale Credit Services, P.O. Box 421180, Houston, TX 77242
DISPUTE OF CREDIT REPORTING. Account 41940220
To the Credit Department:
I am writing to dispute what you have reported about me. My reports from all three credit bureaus
show this account as belonging to a person who is deceased. I paid this account off in August 2023
and I am not deceased.
On February 24 my application to refinance my home was turned down because no score could be
produced for me. The lender gave me the report, and Lindale is the only company showing it. I
called you on February 26 and answered all the security questions. The man I spoke to said he would
take care of it. Nothing has changed.
My date of birth is January 6, 1954, and the last four of my Social Security number are 3905. A copy
of my driver license and the page from the report are attached to the copy I sent the lender; I can
send them again if you need them.
Please correct this with all three bureaus and tell me in writing when it has been done.
Geraldine Mabry
(409) 555-0138
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 7
P 011

--- page 12 of 23 ---
LINDALE HOME STORES
Change of Address   (Form LCS-22, rev. 6/24)
RECEIVED  LINDALE CREDIT SVCS
APR 08 2026
Account number
72559602
Your name
Alfredo Reyes
Old street address
7286 Clay Rd
City, state, ZIP
Katy  TX   77449
New street address
13664 Crosby Cedar Bayou Rd
City, state, ZIP
Baytown  TX   77521
Phone
(281) 555-2938
This change is for:
me only
everyone on the account (each person must sign)
Signature
Date
Alfredo Reyes
4/5/26
Signature
Date
Janet Reyes
4/5/26
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 8
P 012

--- page 13 of 23 ---
LINDALE HOME STORES
Change of Address   (Form LCS-22, rev. 6/24)
RECEIVED  LINDALE CREDIT SVCS
APR 09 2026
Account number
41869256
Your name
Janet Richardson
Old street address
3091 Common St
City, state, ZIP
Lake Charles  LA   70601
New street address
5420 Lexington Rd Apt 2315
City, state, ZIP
Spring  TX   77373
Phone
(346) 555-5510
This change is for:
me only
everyone on the account (each person must sign)
Signature
Date
Janet Richardson
4/6/26
Signature
Date
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 9
P 013

--- page 14 of 23 ---
RECEIVED  LINDALE CREDIT SVCS
DEC 22 2025
BRANDT & HOLLOWELL, PLLC
Attorneys at Law    1410 Preston Ave, Suite 210, Pasadena, Texas 77503
December 17, 2025
VIA CERTIFIED MAIL, RETURN RECEIPT REQUESTED 9589 0710 5270 1183 4406 27
Lindale Home Stores, Inc.
Credit Department, P.O. Box 421180, Houston, Texas 77242
Re: Cause No. 539,114; Estate of Doris Mae Kubiak, Deceased; Probate Court No. 4, Harris
County, Texas. Lindale Card ending 8992
Ladies and Gentlemen:
This firm represents the Independent Executor of the Estate of Doris Mae Kubiak, who died on
September 27, 2025. Our client's records show that the Decedent may have owed your company an
unsecured debt on the account above. Enclosed is the notice given to you under the Texas Estates
Code.
Please direct any claim and all correspondence to this office and not to members of the family.
Very truly yours,
L. Hollowell
For the Firm
Enclosure
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 10
P 014

--- page 15 of 23 ---
CAUSE NO. 539,114
ESTATE OF DORIS MAE KUBIAK, DECEASED
PROBATE COURT NO. 4, HARRIS COUNTY, TEXAS
NOTICE TO UNSECURED CREDITOR
To: Lindale Home Stores, Inc.
Letters Testamentary for the Estate of Doris Mae Kubiak, Deceased, were issued on December 1,
2025, and remain in effect. The administration is independent.
You are notified under Section 308.054 of the Texas Estates Code that if you have an unsecured
claim for money against the Estate you must present it before the 121st day after the date on
which you receive this notice, or the claim is barred, if it is not already barred by the general
statutes of limitation.
The claim must be in writing. It may be presented to the Independent Executor in care of the
attorney, addressed as follows:
Representative, Estate of Doris Mae Kubiak
c/o Brandt & Hollowell, PLLC
1410 Preston Ave, Suite 210
Pasadena, Texas 77503
Dated December 17, 2025.
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 10
P 015

--- page 16 of 23 ---
LINDALE HOME STORES
Change of Address   (Form LCS-22, rev. 6/24)
RECEIVED  LINDALE CREDIT SVCS
APR 09 2026
Account number
41511287
Your name
Teresa Matthews
Old street address
4832 Breen St
City, state, ZIP
Houston  TX   77088
New street address
2971 Common St Apt 3255
City, state, ZIP
Lake Charles  LA   70601
Phone
(281) 555-1638
This change is for:
me only
everyone on the account (each person must sign)
Signature
Date
Crystal Carmichael
4/4/26
Signature
Date
I am her sister. Teresa asked me to fill this out, she is staying
with me for now. Please send her mail here.
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 11
P 016

--- page 17 of 23 ---
RECEIVED  LINDALE CREDIT SVCS
FEB 24 2026
Yvette Fontenot-Lewis
2031 Court Rd
Missouri City, TX 77489
February 20, 2026
Re: Odessa B. Fontenot, Lindale Card 41908059
Hello,
I take care of my mother's business under the power of attorney that is attached. She has moved in
with me and cannot manage her mail anymore. Please change the address on her account to mine,
2031 Court Rd, Missouri City, TX 77489, and send her statements there.
Please also let me know what the balance is and whether the automatic payment is still going
through. I want to keep her account current.
You can call me at (832) 555-0177.
Thank you,
Yvette Fontenot-Lewis
Agent for Odessa B. Fontenot
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 12
P 017

--- page 18 of 23 ---
STATUTORY DURABLE POWER OF ATTORNEY
I, Odessa B. Fontenot, of Houston, Harris County, Texas, appoint Yvette Fontenot-Lewis as my
agent to act for me in any lawful way with respect to all of the following powers that I have
initialed below.
OF Real property transactions
OF Tangible personal property transactions
OF Banking and other financial institution transactions
OF Claims and litigation
OF Personal and family maintenance
OF Benefits from social security, medicare, medicaid, or other governmental programs
This power of attorney is not affected by my subsequent disability or incapacity.
I agree that any third party who receives a copy of this document may act under it.
Signed this 9th day of June, 2022.
Odessa B Fontenot
State of Texas, County of Harris. Acknowledged before me on June 9, 2022, by Odessa B. Fontenot. Notary
Public, State of Texas. My commission expires 03/31/2025.
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 12
P 018

--- page 19 of 23 ---
LINDALE HOME STORES
Change of Address   (Form LCS-22, rev. 6/24)
RECEIVED  LINDALE CREDIT SVCS
APR 10 2026
Account number
41543074
Your name
Quincy Morales
Old street address
10662 Studewood St
City, state, ZIP
Houston  TX   77009
New street address
2772 W Little York Rd
City, state, ZIP
Houston  TX   77088
Phone
(713) 555-3649
This change is for:
me only
everyone on the account (each person must sign)
Signature
Date
Quincy Morales
4/6/26
Signature
Date
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 13
P 019

--- page 20 of 23 ---
RECEIVED  LINDALE CREDIT SVCS
APR 13 2026
Curtis Pruitt
418 Heards Ln
Galveston, TX 77551
April 8, 2026
Estate of Leonard H. Pruitt. Account 72981069
Dear Sir or Madam:
I am the administrator of my father's estate. A copy of my letters is enclosed. He bought bedroom
furniture from your Galveston store in 2021 and the account was paid off at the end of 2023.
I have to file an accounting with the court. Please send me the complete payment history on this
account, from opening to payoff, and a letter showing that it was paid in full and the date. I would
like to have it by May 8.
Sincerely,
Curtis Pruitt
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 14
P 020

--- page 21 of 23 ---
CAUSE NO. PR-0087214
IN THE PROBATE COURT OF GALVESTON COUNTY, TEXAS
LETTERS OF ADMINISTRATION
This certifies that CURTIS PRUITT was appointed Dependent Administrator of the Estate of
LEONARD HENRY PRUITT, Deceased (date of death October 29, 2023), and qualified on
January 16, 2026, by taking the oath and giving bond as required by law, and that these letters are
in full force and effect.
Issued under the seal of the Court this 2nd day of April, 2026.
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 14
P 021

--- page 22 of 23 ---
RETURNED MAIL, DESK 14: pieces mailed 03/12 to 04/08/2026   (sheet 1 of 2)
Endorsement copied from the piece. If the yellow label shows a new address it is written under the line.
Mailed
Account
Addressee
Address on piece
USPS endorsement
03/12
41904131
LAMAR A FREEMAN
3118 Independence Blvd
DECEASED
Missouri City TX 77489
03/13
41298772
VICTOR E ANDREWS
6794 Freeport St
MOVED LEFT NO ADDRESS
Houston TX 77015
03/13
41350927
BRENDA M HUNT
5738 Van Fleet St
VACANT
Houston TX 77033
03/13
41681466
MARIA F JACKSON
7219 Grand Park Dr Apt 1315
ATTEMPTED - NOT KNOWN
Missouri City TX 77489
03/16
41534812
ROSA G RICE
4816 Treaschwig Rd
MOVED LEFT NO ADDRESS
Spring TX 77373
03/16
41953000
PHILLIP B WELLS
7109 Cypresswood Dr Apt 3179
MOVED LEFT NO ADDRESS
Spring TX 77373
03/16
72151547
TERRENCE W PRICE
13203 Common St
ATTEMPTED - NOT KNOWN
Lake Charles LA 70601
03/16
72376885
PHILLIP V CARROLL
11328 Langham Creek Dr
ATTEMPTED - NOT KNOWN
Houston TX 77084
03/17
41204515
PHILLIP F STEWART
9821 Jones Dr Apt 1323
MOVED LEFT NO ADDRESS
Galveston TX 77551
03/17
72463729
DARNELL N RICHARDSON
3332 Bellaire Blvd
TEMPORARILY AWAY
Houston TX 77072
03/18
41163204
KEVIN E RICHARDSON
13643 2nd Ave
FORWARD TIME EXP - RTN TO SENDER
Lake Charles LA 70601
LABEL: NEW ADDR  6293 MASSEY TOMPKINS RD APT 2178, BAYTOWN TX 77521
03/18
41684425
CAROLYN W BROOKS
4153 Lexington Rd Apt 239
DECEASED
Spring TX 77373
03/19
41202318
RICARDO T BERRY
2851 S 4th St Apt 2218
MOVED LEFT NO ADDRESS
Beaumont TX 77705
03/19
41773470
PHILLIP C HENRY
1693 Stewart Rd
VACANT
Galveston TX 77551
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 15
P 022

--- page 23 of 23 ---
RETURNED MAIL, DESK 14: pieces mailed 03/12 to 04/08/2026   (sheet 2 of 2)
Endorsement copied from the piece. If the yellow label shows a new address it is written under the line.
Mailed
Account
Addressee
Address on piece
USPS endorsement
03/20
41855442
RICARDO M TURNER
10152 Common St
UNCLAIMED
Lake Charles LA 70601
03/20
72306213
GLORIA M ESPINOZA
14347 Massey Tompkins Rd
DECEASED
Baytown TX 77521
03/23
41341248
CEDRIC A MARTINEZ
5602 Texas Pkwy
REFUSED
Missouri City TX 77489
03/23
41559821
QUINCY D JIMENEZ
6311 Boone Rd Apt 3296
ATTEMPTED - NOT KNOWN
Houston TX 77072
03/24
41228310
CHERYL W WILLIAMS
12095 Bellaire Blvd
REFUSED
Houston TX 77072
03/25
41197364
ERNEST C GARDNER
2002 Cypresswood Dr
DECEASED
Spring TX 77373
03/26
72186486
CHERYL V PIERCE
13318 Selinsky Rd Apt 3229
ATTEMPTED - NOT KNOWN
Houston TX 77033
03/27
41455635
SHIRLEY D HALL
3171 Grand Park Dr
UNCLAIMED
Missouri City TX 77489
03/30
72068274
KEVIN S HICKS
12860 Crosby Cedar Bayou Rd Apt 
NOT DELIVERABLE AS ADDRESSED
Baytown TX 77521
03/31
41304482
TRUNG R OWENS
10477 Kenneth St
FORWARD TIME EXP - RTN TO SENDER
Beaumont TX 77705
LABEL: NEW ADDR  13771 LANGHAM CREEK DR , HOUSTON TX 77084
04/01
72771145
LAMAR K SIMPSON
13643 Baker Rd Apt 260
DECEASED
Baytown TX 77521
04/02
41153804
TERESA V ROSS
14481 Deer Trail Dr
FORWARD TIME EXP - RTN TO SENDER
Houston TX 77088
LABEL: NEW ADDR  3072 CROSBY CEDAR BAYOU RD APT 1109, BAYTOWN TX 77521
04/07
41277650
MELISSA D LYONS
7100 Beechnut St Apt 346
NOT DELIVERABLE AS ADDRESSED
Houston TX 77072
LCS MAIL SVCS  BATCH 26-0417-14  ITEM 15
P 023
```

## portal\_address\_queue\_041726.csv

[Open the file](inputs/portal_address_queue_041726.csv) · CSV table, 3 KB

| REQ\_ID | SUBMITTED | ACCT | PTY | NAME | ADDR1 | ADDR2 | CITY | ST | ZIP | TEMP\_UNTIL | AUTH | CUST\_COMMENT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AW-40217 | 2026-03-20 06:05 | 41739038 | 01 | BEVERLY T SALAZAR | 12722 Independence Blvd |   | Missouri City | TX | 77489 |   | PASS |   |
| AW-40220 | 2026-03-21 08:24 | 41105139 | 01 | BRENDA J RIOS | 11531 Selinsky Rd |   | Houston | TX | 77033 |   | PASS |   |
| AW-40248 | 2026-03-21 21:08 | 72078086 | 01 | SHEILA W JACKSON | 284 Gale St | Apt 2136 | Houston | TX | 77009 |   | PASS |   |
| AW-40273 | 2026-03-24 06:16 | 41025217 | 01 | FELICIA K MEYER | 2689 Bellaire Blvd |   | Houston | TX | 77072 |   | PASS | pls update |
| AW-40280 | 2026-03-25 20:51 | 41508833 | 01 | YOLANDA J THOMAS | 465 Cottage St |   | Houston | TX | 77009 |   | PASS |   |
| AW-40288 | 2026-03-26 20:49 | 41040704 | 01 | ANDRE A PALACIOS | 10376 Baker Rd | Apt 207 | Baytown | TX | 77521 | 2026-07-15 | PASS | staying w/ daughter during repairs, house address stays the same after |
| AW-40295 | 2026-03-27 11:47 | 41249215 | 01 | TANYA C WATKINS | 7385 Massey Tompkins Rd | Apt 1105 | Baytown | TX | 77521 |   | PASS |   |
| AW-40308 | 2026-03-28 08:21 | 41540427 | 01 | CHERYL W LANE | 5144 Southlawn St |   | Houston | TX | 77033 |   | PASS |   |
| AW-40336 | 2026-03-28 22:56 | 41757545 | 01 | TERRENCE R RICHARDSON | 4648 Treaschwig Rd | Apt 3106 | Spring | TX | 77373 |   | PASS |   |
| AW-40340 | 2026-03-30 14:59 | 41986321 | 01 | MONIQUE A WARD | 5745 Burke Rd |   | Pasadena | TX | 77502 |   | PASS |   |
| AW-40364 | 2026-03-30 16:07 | 72313776 | 01 | SHEILA J HUDSON | 4021 Cypress Trace Dr | Apt 3158 | Spring | TX | 77373 |   | PASS |   |
| AW-40384 | 2026-03-31 16:33 | 72863628 | 01 | CRYSTAL S SALAZAR | 11402 Treaschwig Rd |   | Spring | TX | 77373 |   | PASS |   |
| AW-40407 | 2026-04-01 14:03 | 41633631 | 01 | BERNICE W RILEY | 8520 2nd Ave |   | Lake Charles | LA | 70601 |   | FAIL |   |
| AW-40415 | 2026-04-02 03:18 | 72702590 | 01 | JUSTIN D RAMIREZ | Unit 20217 Box 4410 |   | APO | AE | 09128 |   | PASS |   |
| AW-40428 | 2026-04-02 18:17 | 41377006 | 01 | MONIQUE R COOPER | 13600 Court Rd |   | Missouri City | TX | 77489 |   | PASS |   |
| AW-40446 | 2026-04-03 07:45 | 41648171 | 01 | BRENDA B HUGHES | 2204 Cedar Bend Rd |   | Branson | MO | 65616 | 2026-08-31 | PASS | working out of state til end of Aug |
| AW-40470 | 2026-04-03 22:56 | 41258727 | 01 | NATHAN G DANIELS | 11868 Sarah St | Apt 293 | Beaumont | TX | 77705 |   | PASS |   |
| AW-40481 | 2026-04-04 14:09 | 41793952 | 01 | JANET R YOUNG | 7170 Dominion Dr |   | Katy | TX | 77449 |   | PASS | moved again last week |
| AW-40510 | 2026-04-04 18:02 | 41953000 | 01 | PHILLIP B WELLS | 6586 Boone Rd |   | Houston | TX | 77072 |   | PASS |   |
| AW-40539 | 2026-04-05 22:52 | 41944661 | 01 | JAVIER E HARRIS | 13673 Court Rd |   | Missouri City | TX | 77489 |   | PASS |   |
| AW-40568 | 2026-04-07 06:28 | 41249689 | 01 | HOWARD E HENRY | 9733 Keith Harrow Blvd |   | Houston | TX | 77084 |   | PASS |   |
| AW-40572 | 2026-04-07 08:08 | 41522381 | 01 | ANTHONY M ORTEGA | 3606 Wilburforce St |   | Houston | TX | 77088 |   | PASS |   |
| AW-40583 | 2026-04-07 19:12 | 41489924 | 01 | DONNA A WASHINGTON | 4550 Fulton St |   | Houston | TX | 77009 |   | PASS |   |
| AW-40588 | 2026-04-07 19:20 | 41489924 | 01 | DONNA A WASHINGTON | 5541 Fulton St |   | Houston | TX | 77009 |   | PASS | typed house number wrong first time |
| AW-40608 | 2026-04-08 21:28 | 41792403 | 01 | DARNELL V RAMOS | 2556 W Little York Rd |   | Houston | TX | 77088 |   | PASS |   |
| AW-40634 | 2026-04-09 02:47 | 41356611 | 01 | ELEANOR J WHITFIELD | 6140 Troost Ave | Apt 3C | Kansas City | MO | 64110 |   | PASS | phone + email changed same session |
| AW-40653 | 2026-04-10 13:35 | 41398784 | 01 | JANET D WILLIS | 3519 Beechnut St |   | Houston | TX | 77072 |   | PASS |   |
| AW-40676 | 2026-04-11 11:46 | 41746270 | 01 | RENE D BERRY | 2671 Old Humble Rd |   | Humble | TX | 77338 |   | PASS | moved 4/1 |
| AW-40690 | 2026-04-11 20:33 | 41479381 | 01 | DERRICK L HOLLIS | 4175 Atascocita Rd | Apt 3206 | Humble | TX | 77338 |   | PASS |   |
| AW-40699 | 2026-04-13 18:28 | 41904926 | 01 | BRENDA B SALAZAR | 6384 Stewart Rd | Apt 228 | Galveston | TX | 77551 |   | PASS |   |
| AW-40724 | 2026-04-15 21:40 | 41223060 | 01 | ANDRE A BURNS | 11951 61st St |   | Galveston | TX | 77551 |   | PASS |   |
| AW-40749 | 2026-04-16 07:35 | 72007437 | 01 | PHILLIP B HARRIS | 7304 Deer Trail Dr |   | Houston | TX | 77088 |   | PASS | new place |

## purge\_candidates\_DEC\_run0424.csv

[Open the file](inputs/purge_candidates_DEC_run0424.csv) · CSV table, 4 KB

| SEQ | ACCT | PROD | STAT | NAME | CLOSE\_DT | MOS\_SINCE\_CLOSE | BAL | DEC\_FLG | SEL\_RULE |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 41096794 | RV | CLSD | EBONY G GUERRERO | 09/12/2023 | 31 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 2 | 41133519 | RV | CLSD | GERALD G GIBSON | 06/14/2023 | 34 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 3 | 41141621 | RV | CLSD | HECTOR R MITCHELL | 12/15/2022 | 40 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 4 | 41175023 | RV | CLSD | DAVID E HERNANDEZ | 06/30/2022 | 45 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 5 | 41233875 | RV | CLSD | DUSTIN M HALL | 06/19/2022 | 46 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 6 | 41240872 | RV | CLSD | REGINALD D KELLEY | 08/03/2022 | 44 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 7 | 41247770 | RV | CLSD | STEVEN S LANE | 11/27/2023 | 28 | -9.40 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 8 | 41250670 | RV | CLSD | BRENDA N ROSE | 09/17/2022 | 43 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 9 | 41264576 | RV | CLSD | WENDELL E SANDOVAL | 10/05/2022 | 42 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 10 | 41272006 | RV | CLSD | WENDELL B ANDREWS | 09/08/2022 | 43 | -46.12 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 11 | 41318393 | RV | CLSD | OSCAR V CARPENTER | 03/31/2022 | 48 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 12 | 41336017 | RV | CLSD | ROY W POWELL | 07/26/2022 | 44 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 13 | 41389561 | RV | CLSD | DEBORAH F GARZA | 01/13/2024 | 27 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 14 | 41535643 | RV | CLSD | ERNEST B WELLS | 10/12/2022 | 42 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 15 | 41579965 | RV | CLSD | TRAVIS V MASON | 07/21/2022 | 45 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 16 | 41605912 | RV | CLSD | ERNEST M ANDREWS | 12/17/2023 | 28 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 17 | 41608282 | RV | CLSD | TAMIKA E RAY | 05/19/2023 | 35 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 18 | 41639958 | RV | CLSD | ERNEST BRADLEY | 03/27/2023 | 36 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 19 | 41897926 | RV | CLSD | DARNELL T JOHNSTON | 11/11/2022 | 41 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 20 | 41900058 | RV | CLSD | LINDA S MATTHEWS | 08/15/2023 | 32 | -118.37 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 21 | 41906325 | RV | CLSD | DARNELL W HILL | 10/23/2022 | 42 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 22 | 41924852 | RV | CLSD | FELICIA A RICE | 05/19/2023 | 35 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 23 | 41940220 | RV | CLSD | GERALDINE P MABRY | 08/22/2023 | 32 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 24 | 41948992 | RV | CO | DORIS M KUBIAK | 01/31/2024 | 26 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 25 | 41964815 | RV | CLSD | LINDA W ELLIS | 02/21/2023 | 38 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 26 | 72026426 | RI | CLSD | ERNEST W SNYDER | 10/03/2023 | 30 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 27 | 72133804 | RI | CLSD | WILLIAM K ALVAREZ | 03/22/2024 | 25 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 28 | 72198915 | RI | CLSD | FELICIA ELLIS | 01/09/2024 | 27 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 29 | 72302614 | RI | CO | RICARDO J JIMENEZ | 10/31/2023 | 29 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 30 | 72327059 | RI | CLSD | KATHLEEN J BENNETT | 11/05/2022 | 41 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 31 | 72330821 | RI | CO | LORENA M REYES | 12/31/2022 | 39 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 32 | 72369061 | RI | CLSD | CAROLYN T MUNOZ | 11/14/2023 | 29 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 33 | 72393627 | RI | CLSD | MICHAEL D DIXON | 06/20/2022 | 46 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 34 | 72456919 | RI | CLSD | WILLIAM T DELGADO | 06/12/2022 | 46 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 35 | 72466307 | RI | CLSD | MICHAEL V PRICE | 04/11/2023 | 36 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 36 | 72467634 | RI | CLSD | MELISSA T ROBINSON | 12/06/2022 | 40 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 37 | 72478509 | RI | CLSD | ANGELA WOODS | 07/28/2023 | 32 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 38 | 72633821 | RI | CLSD | ALFREDO S NELSON | 12/05/2023 | 28 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 39 | 72725622 | RI | CLSD | DENISE B SANTOS | 06/19/2023 | 34 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 40 | 72781732 | RI | CLSD | DARNELL R PAYNE | 03/13/2022 | 49 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 41 | 72925842 | RI | CLSD | CAROLYN E SCOTT | 06/30/2023 | 33 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 42 | 72947022 | RI | CLSD | GLORIA V FERNANDEZ | 12/14/2022 | 40 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 43 | 72965309 | RI | CLSD | SHIRLEY H BENNETT | 01/10/2023 | 39 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 44 | 72981069 | RI | CLSD | LEONARD H PRUITT | 12/18/2023 | 28 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 45 | 72982614 | RI | CLSD | KENNETH K ANDREWS | 03/20/2023 | 37 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
| 46 | 72998747 | RI | CLSD | DUSTIN V BELL | 01/13/2024 | 27 | 0.00 | Y | DEC=Y/BAL&lt;=0/MOS&gt;=25 |
