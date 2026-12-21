# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RYECU\_wire\_procedures\_2026-03.docx

[Open the file](inputs/RYECU_wire_procedures_2026-03.docx) · Word document, 38 KB

#### Outgoing Wire Procedures

Radnor Yard Employees Credit Union. Revised March 2026. Owner: Helen Schmidt, Operations. Our TVCCU institution ID is 4471.

##### 1. Taking the request

- Every request goes on Form 112. Requests taken after 4:00 PM go on the next business day's log.

- Phone and fax requests need a wire agreement on file and are limited to \$25,000 per member per day. Larger wires are in person.

- Over \$50,000: the manager initials the form.

##### 2. Checks before a wire is keyed

- Callback. Required for every phone or fax request, every wire of \$10,000 or more, and every international wire. Someone other than the person who took the request calls the number on file. For loan payoffs, call the lender. What the member confirms on the callback goes on the wire.

- OFAC. Originator, beneficiary and banks are screened. A review item has to be cleared by the manager before the wire goes.

- Funds. The available balance in the share being charged has to cover the wire and the fee, after any transfer the member authorized on the form. Leave \$5.00 in the regular share.

- Beneficiary bank. The ABA has to be in the Fedwire directory with funds transfer status Y.

##### 3. Fees

| **Wire**                                      | **Fee**                                                                |
|-----------------------------------------------|------------------------------------------------------------------------|
| **Domestic**                                  | \$20.00                                                                |
| **International (USD)**                       | \$45.00                                                                |
| **Golden Rail members (class GOLD)**          | First outgoing domestic wire each calendar month is free, then \$20.00 |
| **Loan payoffs and other credit union wires** | None                                                                   |

The fee comes out of the same share as the wire. It is charged on the day the wire goes. It is never deducted from the amount sent. International wires go SHA.

##### 4. The wire log

- One line per request, numbered in the order received, including requests that do not go that day.

- Prep is the person who keys the file. Appr and TVCCU Conf \# are filled in by the person who releases it. The same person cannot do both.

- Callback column: initials of the person who reached the member (or lender), or N/A if no callback was needed.

- For a request that does not go today, log the amount and leave Fee and Total Debit blank. Put the reason and the next step in Notes. When it goes, the same line is completed.

- Put share-to-share transfers in Notes so they are posted before the wire.

- Loan payoffs are logged under the borrower, with share GL 1290.02.

| **Status**     | **Meaning**                             |
|----------------|-----------------------------------------|
| **READY**      | Keyed in the file, waiting for release  |
| **PEND-CB**    | Callback not completed                  |
| **HOLD-FUNDS** | Available balance does not cover it yet |
| **FUTURE**     | Member asked for a later date           |
| **SENT**       | Released, confirmation number received  |
| **CANCELLED**  | Withdrawn or returned to member         |

Channel codes: IP in person, PH phone, FX fax, IO interoffice.

##### 5. The WireLink file

- Only READY wires go in the file. Follow the TVCCU import layout.

- SENDER_REF is our wire number from the log.

- ORIG_ACCT is member number, hyphen, share, for example 10210-0009. For the credit union's own wires, including loan payoffs, use GL1290.02 and our name and address (3104 Sidco Drive, Nashville, TN 37204).

- Release by a second person before the TVCCU cutoff.

##### 6. Daily settlement sheet

One tab per day in the wire log workbook. It covers what is in the file. Operations funds the TVCCU account and Member Services posts the core from it.

- Section A: our TVCCU account has to stay at or above \$150,000 after the day's wires.

- Section B: debit each share type for wires plus fees. Debit GL 1290.02 for loan payoffs. Credit 1120.01 TVCCU Settlement for the wires and 4310 Wire Fee Income for the fees. Transfers between a member's own shares post separately and are not part of this entry.

- Section C: every request that is logged today but not going.

## TVCCU\_WireLink\_import\_layout\_v3.2.pdf

[Open the file](inputs/TVCCU_WireLink_import_layout_v3.2.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
TVCCU WireLink import layout v3.2
Page 1
Tennessee Valley Corporate Credit Union
WireLink file import: outgoing wires
Layout version 3.2, effective 02/01/2026. For credit unions that upload a file instead of keying each wire.
1. File
Comma-separated text (.csv), one header row with the field names below in this order, one D record per wire, and one T
record at the end. Name the file IIII_YYYYMMDD_NN.csv: your four-digit institution ID, the value date, and the file number
for that day starting at 01. Domestic and international wires may share a file. WireLink holds an uploaded file until a second
user at your credit union releases it.
Cutoffs for release (Central): international 2:00 PM, domestic 4:30 PM.
2. Fields in the D record
#
Field
Max
Req
Contents
1
REC
1
Y
D for a wire, T for the trailer
2
SENDER_REF
16
Y
Your own wire number. Must be unique for the year.
3
WIRE_TYPE
3
Y
DOM or INT
4
VALUE_DATE
8
Y
YYYYMMDD. Must be the day the file is released.
5
AMOUNT
12
Y
Dollars and cents, 2 decimals. No $ and no commas.
6
CURRENCY
3
Y
USD
7
ORIG_ACCT
34
Y
Your account number for the originator, in your own format
8
ORIG_NAME
35
Y
As titled on your records
9
ORIG_ADDR1
35
Y
Street or PO box
10
ORIG_ADDR2
35
Y
City, state and ZIP
11
BB_ID_TYPE
3
Y
ABA (DOM) or BIC (INT)
12
BB_ID
11
Y
Beneficiary bank ABA (9 digits) or BIC (8 or 11). ABA must show Y for funds transfer in the
Fedwire directory.
13
BB_NAME
35
Y
DOM: name as in the Fedwire directory. INT: name as given.
14
IB_ID
9
INT
ABA of the U.S. correspondent bank. Blank for DOM unless the beneficiary bank asks for one.
15
IB_NAME
35
INT
Name as in the Fedwire directory
16
BENE_ACCT
34
Y
Letters and digits only. Keep leading zeros.
17
BENE_NAME
35
Y
See note 3 for long names
18
BENE_ADDR1
35
Y
Street or PO box
19
BENE_ADDR2
35
Y
City, state and ZIP, or city and region
20
BENE_CTRY
2
Y
US, or the ISO country code
21
OBI1
35
INT
Message to beneficiary. INT: OBI1 starts with PURPOSE and the reason for payment.
22
OBI2
35
23
OBI3
35
24
OBI4
35
25
CHARGES
3
INT
SHA, OUR or BEN. Blank for DOM.
3. Trailer (T) record
T, then the number of D records, then the total of AMOUNT. Example: T,2,4310.00. A file whose trailer does not match is
rejected whole.
4. Notes
1. Characters. Capital letters A-Z, digits, space, period, hyphen and slash. Write & as AND. Drop every other mark
(commas, apostrophes, #, colons). Send accented letters as the plain letter.
2. Maximum lengths are firm. Longer fields reject.

--- page 2 of 2 ---
TVCCU WireLink import layout v3.2
Page 2
3. Long names. If a beneficiary name runs past 35 characters, stop at the last whole word that fits and start BENE_ADDR1
with the rest of the name, ahead of the street or PO box.
4. Further credit. When the money goes on to a customer of the beneficiary, put FFC and the customer name in OBI1, and
FFC ACCT and the account number in OBI2. Any other reference follows in OBI3 and OBI4.
5. OBI lines. Break between words. Put the number the beneficiary will look for (file, invoice, account) first.
6. Leading zeros. ABA, account and share numbers are text. Opening and re-saving the file in a spreadsheet strips the
zeros and is the most common cause of rejects.
5. Sample file: 9999_20260202_01.csv
REC,SENDER_REF,WIRE_TYPE,VALUE_DATE,AMOUNT,CURRENCY,ORIG_ACCT,ORIG_NAME,ORIG_ADDR1,ORIG_ADDR2,BB_ID_TYPE,BB_ID,BB_NAME,IB_ID,IB_
NAME,BENE_ACCT,BENE_NAME,BENE_ADDR1,BENE_ADDR2,BENE_CTRY,OBI1,OBI2,OBI3,OBI4,CHARGES
D,26-0031,DOM,20260202,1810.00,USD,20417-0009,SAMUEL T OBRIEN,12 MAIN ST APT 6,CLEVELAND TN 37311,ABA,084006729,BLUFF CITY
SAVINGS BANK,,,0044718,J AND R MARINE LLC,901 FRONT ST,MEMPHIS TN 38103,US,INVOICE 5521,,,,
D,26-0032,INT,20260202,2500.00,USD,20882-0001,ANNA KOWALSKI,77 OAK LN,CLEVELAND TN 37312,BIC,BKPWPLPW,BANK
PRZYKLADOWY,021007820,HUDSON HARBOR BANK NA,PL00999900000000000000000001,JAN KOWALSKI,UL DLUGA 4,WARSZAWA 00-238,PL,PURPOSE
FAMILY SUPPORT,,,,SHA
T,2,4310.00
```

## callback\_log\_0824-0828.xlsx

[Open the file](inputs/callback_log_0824-0828.xlsx) · Excel workbook, 9 KB

**Sheet: Callbacks**

| CALLBACK LOG - week of 08/24/2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | Time | Mbr # | Member | Req. rec'd by | Ch | Amount | Number called (on file) | Spoke with | Called by | Result | Notes |
| 2026-08-26 | 12:31p | 11066 | Angela Vantrease | LD | FX | 1150 | 629-555-0126 | Angela Vantrease | LP | OK | Amount, payee, acct # read back |
| 2026-08-27 | 12:15p | 11173 | Hector Solis | LD | IP | 950 | 629-555-0129 | Hector Solis | BA | OK | Amount, payee, acct # read back |
| 2026-08-27 | 3:23p | 12690 | Tuan V Pham | LP | PH | 2197.92 | 615-555-0163 | Tuan V Pham | LD | OK | Amount, payee, acct # read back |
| 2026-08-28 | 8:38a | 11267 | Raymond Tuttle | LD | FX | 7800 | 615-555-0142 | - | LP | NO ANSWER | VM full |
| 2026-08-28 | 8:44a | 10448 | Alan R Ellis | BA | IP | 48217.4 | 615-555-0118 | Alan Ellis | LP | OK | Read back amount and escrow acct. He has already checked the instructions with the title co. by phone. |
| 2026-08-28 | 8:58a | 90015 | Radnor Lodge 1149 Relief Fund | BA | PH | 6450 | 615-555-0190 | Leon Tramble | LD | OK | Read back. Hotel wants ATTN SALES OFFICE on it - please add to reference. |
| 2026-08-28 | 9:10a | 12811 | Kevin L Boyd | LD | IP | 61904.2 | 615-555-0166 | Kevin Boyd | BA | OK | Read back amount, escrow acct, and the \$7,000 transfer. Title co. needs it before 2 PM if we can. |
| 2026-08-28 | 9:19a | 12456 | Rosa Maldonado | LP | IP | 1850 | 615-555-0171 | Rosa Maldonado | BA | OK | CLABE read back digit by digit |
| 2026-08-28 | 9:27a | 90031 | Donelson Switch &amp; Signal LLC | LD | PH | 4875.5 | 615-555-0155 | Curtis Yates | LP | OK | Read back |
| 2026-08-28 | 9:31a | 11267 | Raymond Tuttle | LD | FX | 7800 | 615-555-0142 | - | LP | LEFT MSG | Left message to call the CU |
| 2026-08-28 | 9:40a | 11720 | Matthew Johnston | BA | IP | 12500 | 615-555-0134 | Matthew Johnston | LD | OK | ABA on his form (064103529) is the ACH number. He got the wire number from the seller's bank: 064103493. Use that one. Acct # and amount read back OK. |
| 2026-08-28 | 9:58a | 11038 | Carolyn J Pettus | LP | IP | 15000 | 615-555-0149 | Carolyn Pettus | LD | OK | Read back OK. Told her the insurance check is on hold to Tue 9/1. Fine with her, roofer starts after Labor Day. Send Tue 9/1. |
| 2026-08-28 | 10:04a | 11591 | Christine Thibodeaux | LD | IP | 30000 | 615-555-0178 | Christine Thibodeaux | LP | OK | Read back incl. her brokerage acct # |
| 2026-08-28 | 10:16a | 12690 | Tuan V Pham | LP | PH | 2400 | 615-555-0163 | Tuan Pham | LD | OK | Read back, incl. SWIFT code |
| 2026-08-28 | 10:21a | 11267 | Raymond Tuttle | LD | FX | 7800 | 615-555-0142 | - | LP | LEFT MSG | Third try. Left second message with my direct line. Will keep trying this afternoon. |
| 2026-08-28 | 10:24a | 11404 | Janice Coble | LD | IP | 22750 | 615-555-0122 | Janice Coble | BA | OK | Read back. Confirmed Monday 8/31, not today. |
| 2026-08-28 | 10:31a | 11893 | Derrick Fann | BA | IO | 18332.5 | 800-555-0119 | Payoff desk - Renee | LD | OK | Called lender at number on their website. Payoff, acct and wire instr. confirmed. |
| 2026-08-28 | 10:43a | 12273 | Marcus W Dill | BA | IP | 16425 | 615-555-0194 | Marcus Dill | LP | OK | Read back |

## fedwire\_directory\_extract.csv

[Open the file](inputs/fedwire_directory_extract.csv) · CSV table, 2 KB

| ABA | CUSTOMER\_NAME | CITY | STATE | FUNDS\_TRANSFER\_STATUS | LAST\_REVISED |
|---|---|---|---|---|---|
| 011008392 | BACK BAY CUSTODY TRUST CO | BOSTON | MA | Y | 20230822 |
| 021007820 | HUDSON HARBOR BANK NA | NEW YORK | NY | Y | 20250521 |
| 042006538 | QUEEN CITY COMMERCE BANK | CINCINNATI | OH | Y | 20240722 |
| 053007623 | PIEDMONT UPLANDS BANK | CHARLOTTE | NC | Y | 20240617 |
| 061007356 | PEACHTREE COMMERCIAL BANK | ATLANTA | GA | Y | 20231011 |
| 062004714 | VULCAN CITIZENS BANK | BIRMINGHAM | AL | Y | 20221205 |
| 062105587 | GULF COAST MARINERS BANK | MOBILE | AL | Y | 20240415 |
| 062203379 | HUNTSVILLE ARSENAL BANK | HUNTSVILLE | AL | Y | 20230126 |
| 062203395 | HUNTSVILLE ARSENAL BANK ACH | HUNTSVILLE | AL | N | 20230126 |
| 063207167 | SUWANNEE FIRST BANK | LAKE CITY | FL | Y | 20230703 |
| 064002882 | CANEY FORK BANK AND TRUST | SMITHVILLE | TN | Y | 20211102 |
| 064004466 | DAVIDSON MERCANTILE BANK | NASHVILLE | TN | Y | 20250609 |
| 064005779 | RIVERFRONT NATIONAL BANK | NASHVILLE | TN | Y | 20250113 |
| 064007311 | CUMBERLAND TRACE BANK | FRANKLIN | TN | Y | 20230614 |
| 064008640 | MUSIC CITY STATE BANK | NASHVILLE | TN | Y | 20240918 |
| 064009131 | ROBERTSON FARMERS BANK | SPRINGFIELD | TN | Y | 20210917 |
| 064103493 | SEQUATCHIE VALLEY BANK | DUNLAP | TN | Y | 20220830 |
| 064103529 | SEQUATCHIE VALLEY BANK ACH | DUNLAP | TN | N | 20250207 |
| 064105271 | SUMNER TRUST BANK | GALLATIN | TN | Y | 20240124 |
| 064106717 | DUCK RIVER STATE BANK | COLUMBIA | TN | Y | 20250311 |
| 064108249 | WILSON COUNTY BANKING CO | LEBANON | TN | Y | 20220211 |
| 064109183 | STONES RIVER NATIONAL BANK | MURFREESBORO | TN | Y | 20231205 |
| 064205184 | TELLICO BANK | LOUDON | TN | Y | 20240130 |
| 064208440 | PLATEAU SAVINGS BANK | CROSSVILLE | TN | Y | 20221019 |
| 071009467 | LAKE STREET BANK AND TRUST | CHICAGO | IL | Y | 20230309 |
| 081009363 | GATEWAY ARCH BANK | SAINT LOUIS | MO | Y | 20240520 |
| 082904182 | OUACHITA RIVER BANK | LITTLE ROCK | AR | Y | 20220314 |
| 083904152 | BLUEGRASS CAPITAL BANK | LEXINGTON | KY | Y | 20231128 |
| 083904178 | BLUEGRASS CAPITAL BANK ACH | LEXINGTON | KY | N | 20231128 |
| 083906273 | FALLS CITY BANK AND TRUST | LOUISVILLE | KY | Y | 20250416 |
| 084006729 | BLUFF CITY SAVINGS BANK | MEMPHIS | TN | Y | 20240219 |
| 102005385 | FRONT RANGE BANK AND TRUST | DENVER | CO | Y | 20230418 |
| 111005240 | TRINITY FORKS BANK NA | DALLAS | TX | Y | 20240808 |
| 122104732 | SAGUARO NATIONAL BANK | PHOENIX | AZ | Y | 20240903 |
| 264080264 | TENNESSEE VALLEY CORPORATE CU | NASHVILLE | TN | Y | 20250102 |
| 264081438 | WARIOTO COMMUNITY CREDIT UNION | CLARKSVILLE | TN | Y | 20240605 |

## ofac\_screening\_20260828.txt

[Open the file](inputs/ofac_screening_20260828.txt) · text, 6 KB

```
SENTRYLIST SANCTIONS SCREENING            BATCH RESULTS REPORT
Client: RADNOR YARD EMPLOYEES CREDIT UNION      Run: 08/28/2026 10:46 AM CT   User: LDIAZ
List: OFAC SDN + Consolidated, list date 08/27/2026      Threshold: 85
==========================================================================================
REF         PARTY     NAME SCREENED                                       SCORE  RESULT
------------------------------------------------------------------------------------------
S0828-001   ORIG      ALAN R ELLIS                                           48  CLEAR
            BENE      HARPETH BEND TITLE & ESCROW LLC                        56  CLEAR
            BENE BK   CUMBERLAND TRACE BANK                                  62  CLEAR

S0828-002   ORIG      RAYMOND TUTTLE                                         49  CLEAR
            BENE      PLATEAU CABIN BUILDERS INC                             50  CLEAR
            BENE BK   PLATEAU SAVINGS BANK                                   56  CLEAR

S0828-003   ORIG      ANDRE RICHARDS                                         45  CLEAR
            BENE      CANEY FORK STATE UNIVERSITY OFFICE OF THE BURSAR       46  CLEAR
            BENE BK   CANEY FORK BANK AND TRUST                              50  CLEAR

S0828-004   ORIG      DOROTHY M HENSLEY                                      42  CLEAR
            BENE      MEGAN E HENSLEY                                        56  CLEAR
            BENE BK   WARIOTO COMMUNITY CREDIT UNION                         60  CLEAR

S0828-005   ORIG      RADNOR LODGE 1149 RELIEF FUND                          58  CLEAR
            BENE      SCARRITT BEND HOTEL & SUITES                           61  CLEAR
            BENE BK   RIVERFRONT NATIONAL BANK                               66  CLEAR
            JT/SIGN   L TRAMBLE                                              53  CLEAR
            JT/SIGN   P SKAGGS                                               47  CLEAR

S0828-006   ORIG      KEVIN L BOYD                                           64  CLEAR
            BENE      STONES RIVER TITLE AGENCY INC                          53  CLEAR
            BENE BK   STONES RIVER NATIONAL BANK                             57  CLEAR
            JT/SIGN   TASHA M BOYD                                           53  CLEAR

S0828-007   ORIG      ROSA MALDONADO                                         55  CLEAR
            BENE      JOSÉ LUIS MALDONADO RÍOS                               58  CLEAR
            BENE BK   BANCO REGIONAL DEL BAJÍO NORTE SA                      56  CLEAR
            INTM BK   HUDSON HARBOR BANK NA                                  48  CLEAR

S0828-008   ORIG      DONELSON SWITCH & SIGNAL LLC                           42  CLEAR
            BENE      ORION TOOL & SUPPLY CO                                 86  REVIEW - see below
            BENE BK   LAKE STREET BANK AND TRUST                             70  CLEAR
            JT/SIGN   CURTIS YATES                                           46  CLEAR

S0828-009   ORIG      MATTHEW JOHNSTON                                       41  CLEAR
            BENE      GARY W STROUD                                          57  CLEAR
            BENE BK   SEQUATCHIE VALLEY BANK                                 47  CLEAR

S0828-010   ORIG      CAROLYN J PETTUS                                       63  CLEAR
            BENE      RIDGETOP ROOFING CO LLC                                41  CLEAR
            BENE BK   ROBERTSON FARMERS BANK                                 68  CLEAR

S0828-011   ORIG      CHRISTINE THIBODEAUX                                   62  CLEAR
            BENE      IRONBRIDGE BROKERAGE SERVICES LLC                      65  CLEAR
            BENE BK   BACK BAY CUSTODY TRUST CO                              44  CLEAR

S0828-012   ORIG      EARL D WHITAKER                                        58  CLEAR
            BENE      TELLICO MARINE & RV SALES                              59  CLEAR
            BENE BK   TELLICO BANK                                           43  CLEAR

S0828-013   ORIG      TUAN V PHAM                                            58  CLEAR
            BENE      PHAM VAN DUC                                           48  CLEAR
            BENE BK   PHUONG NAM COMMERCIAL BANK                             58  CLEAR
            INTM BK   HUDSON HARBOR BANK NA                                  48  CLEAR
            JT/SIGN   HANH T PHAM                                            62  CLEAR

S0828-014   ORIG      JANICE COBLE                                           58  CLEAR
            BENE      HARPETH BEND TITLE & ESCROW LLC                        56  CLEAR
            BENE BK   CUMBERLAND TRACE BANK                                  62  CLEAR

S0828-015   ORIG      RADNOR YARD EMPLOYEES CREDIT UNION                     60  CLEAR
            BENE      BLUE ASH AUTO FINANCE                                  53  CLEAR
            BENE BK   QUEEN CITY COMMERCE BANK                               59  CLEAR
            OTHER     DERRICK FANN                                           51  CLEAR

S0828-016   ORIG      SHEILA O'ROURKE-BANKS                                  69  CLEAR
            BENE      WEEMS & SONS FUNERAL HOME                              47  CLEAR
            BENE BK   VULCAN CITIZENS BANK                                   67  CLEAR

S0828-017   ORIG      MARCUS W DILL                                          52  CLEAR
            BENE      PERCHERON EQUIPMENT AUCTIONS INC                       42  CLEAR
            BENE BK   FALLS CITY BANK AND TRUST                              59  CLEAR

------------------------------------------------------------------------------------------
Names screened: 59    Clear: 58    Review: 1

REVIEW ITEM  S0828-008  ORION TOOL & SUPPLY CO
  List entry: ORION TOOLS SUPPLY FZE, Sharjah, UAE (entity)   Score 86
  Disposition: CLEARED - FALSE POSITIVE   MWARREN  08/28/2026 10:49 AM
  Comment: Chicago IL tool distributor. No address or country match.

*** END OF REPORT ***
```

## share\_inquiry\_20260828\_1045.csv

[Open the file](inputs/share_inquiry_20260828_1045.csv) · CSV table, 5 KB

| MBR\_NO | NAME | JOINT\_OR\_SIGNERS | ADDR1 | ADDR2 | PHONE | CLASS | WIRE\_AGREEMENT | SHARE\_ID | SHARE\_DESC | CURRENT\_BAL | HOLDS | AVAILABLE | HOLD\_INFO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10092 | Dorothy M Hensley |   | 406 Elysian Fields Rd | Nashville, TN 37211 | 615-555-0103 | GOLD | N | 0001 | REGULAR SHARE | 18290.77 | 0.00 | 18290.77 |   |
| 10092 | Dorothy M Hensley |   | 406 Elysian Fields Rd | Nashville, TN 37211 | 615-555-0103 | GOLD | N | 0009 | SHARE DRAFT | 2944.18 | 0.00 | 2944.18 |   |
| 10177 | Earl D Whitaker |   | 138 Valeria St | Nashville, TN 37210 | 615-555-0109 | GOLD | N | 0001 | REGULAR SHARE | 9760.41 | 0.00 | 9760.41 |   |
| 10177 | Earl D Whitaker |   | 138 Valeria St | Nashville, TN 37210 | 615-555-0109 | GOLD | N | 0009 | SHARE DRAFT | 5233.90 | 0.00 | 5233.90 |   |
| 10448 | Alan R Ellis |   | 2915 Wingate Ave | Nashville, TN 37211 | 615-555-0118 | GOLD | N | 0001 | REGULAR SHARE | 8114.02 | 0.00 | 8114.02 |   |
| 10448 | Alan R Ellis |   | 2915 Wingate Ave | Nashville, TN 37211 | 615-555-0118 | GOLD | N | 0009 | SHARE DRAFT | 53640.91 | 0.00 | 53640.91 |   |
| 11038 | Carolyn J Pettus |   | 4417 Packard Dr | Nashville, TN 37211 | 615-555-0149 | REG | N | 0001 | REGULAR SHARE | 1905.60 | 0.00 | 1905.60 |   |
| 11038 | Carolyn J Pettus |   | 4417 Packard Dr | Nashville, TN 37211 | 615-555-0149 | REG | N | 0009 | SHARE DRAFT | 19240.11 | 14600.00 | 4640.11 | CHECK HOLD DEP 08/24 RELEASES 09/01/2026 |
| 11155 | Sheila O'Rourke-Banks |   | 1508 Currey Rd | Nashville, TN 37217 | 615-555-0139 | REG | N | 0001 | REGULAR SHARE | 3050.00 | 0.00 | 3050.00 |   |
| 11155 | Sheila O'Rourke-Banks |   | 1508 Currey Rd | Nashville, TN 37217 | 615-555-0139 | REG | N | 0009 | SHARE DRAFT | 8829.64 | 0.00 | 8829.64 |   |
| 11267 | Raymond Tuttle |   | 5012 Trousdale Dr | Nashville, TN 37220 | 615-555-0142 | REG | Y | 0001 | REGULAR SHARE | 2207.45 | 0.00 | 2207.45 |   |
| 11267 | Raymond Tuttle |   | 5012 Trousdale Dr | Nashville, TN 37220 | 615-555-0142 | REG | Y | 0009 | SHARE DRAFT | 11863.20 | 0.00 | 11863.20 |   |
| 11404 | Janice Coble |   | 62 Timberhill Dr | Nashville, TN 37211 | 615-555-0122 | REG | N | 0001 | REGULAR SHARE | 400.00 | 0.00 | 400.00 |   |
| 11404 | Janice Coble |   | 62 Timberhill Dr | Nashville, TN 37211 | 615-555-0122 | REG | N | 0009 | SHARE DRAFT | 2891.14 | 0.00 | 2891.14 |   |
| 11404 | Janice Coble |   | 62 Timberhill Dr | Nashville, TN 37211 | 615-555-0122 | REG | N | 0020 | MONEY MARKET | 31507.22 | 0.00 | 31507.22 |   |
| 11591 | Christine Thibodeaux |   | 901 Glendale Ln | Nashville, TN 37204 | 615-555-0178 | REG | N | 0001 | REGULAR SHARE | 5480.25 | 0.00 | 5480.25 |   |
| 11591 | Christine Thibodeaux |   | 901 Glendale Ln | Nashville, TN 37204 | 615-555-0178 | REG | N | 0009 | SHARE DRAFT | 3318.07 | 0.00 | 3318.07 |   |
| 11591 | Christine Thibodeaux |   | 901 Glendale Ln | Nashville, TN 37204 | 615-555-0178 | REG | N | 0020 | MONEY MARKET | 74215.88 | 0.00 | 74215.88 |   |
| 11720 | Matthew Johnston |   | 1129 Tuckahoe Dr | Nashville, TN 37207 | 615-555-0134 | REG | N | 0001 | REGULAR SHARE | 16882.93 | 0.00 | 16882.93 |   |
| 11720 | Matthew Johnston |   | 1129 Tuckahoe Dr | Nashville, TN 37207 | 615-555-0134 | REG | N | 0009 | SHARE DRAFT | 1730.48 | 86.14 | 1644.34 | DEBIT CARD AUTH |
| 11893 | Derrick Fann |   | 3716 Keeley Dr | Nashville, TN 37211 | 615-555-0186 | REG | N | 0001 | REGULAR SHARE | 188.36 | 0.00 | 188.36 |   |
| 11893 | Derrick Fann |   | 3716 Keeley Dr | Nashville, TN 37211 | 615-555-0186 | REG | N | 0009 | SHARE DRAFT | 942.71 | 0.00 | 942.71 |   |
| 12034 | Andre Richards |   | 748 Harding Pl Apt #14 | Nashville, TN 37211 | 615-555-0127 | REG | N | 0001 | REGULAR SHARE | 615.30 | 0.00 | 615.30 |   |
| 12034 | Andre Richards |   | 748 Harding Pl Apt #14 | Nashville, TN 37211 | 615-555-0127 | REG | N | 0009 | SHARE DRAFT | 12418.66 | 0.00 | 12418.66 |   |
| 12273 | Marcus W Dill |   | 7290 Old Hickory Blvd | Whites Creek, TN 37189 | 615-555-0194 | REG | N | 0001 | REGULAR SHARE | 7105.16 | 0.00 | 7105.16 |   |
| 12273 | Marcus W Dill |   | 7290 Old Hickory Blvd | Whites Creek, TN 37189 | 615-555-0194 | REG | N | 0009 | SHARE DRAFT | 22468.03 | 0.00 | 22468.03 |   |
| 12456 | Rosa Maldonado |   | 217 Joyner Ave | Nashville, TN 37210 | 615-555-0171 | REG | N | 0001 | REGULAR SHARE | 330.12 | 0.00 | 330.12 |   |
| 12456 | Rosa Maldonado |   | 217 Joyner Ave | Nashville, TN 37210 | 615-555-0171 | REG | N | 0009 | SHARE DRAFT | 4106.59 | 0.00 | 4106.59 |   |
| 12690 | Tuan V Pham | Hanh T Pham | 5433 Nolensville Pike Apt #209 | Nashville, TN 37211 | 615-555-0163 | REG | Y | 0001 | REGULAR SHARE | 1212.00 | 0.00 | 1212.00 |   |
| 12690 | Tuan V Pham | Hanh T Pham | 5433 Nolensville Pike Apt #209 | Nashville, TN 37211 | 615-555-0163 | REG | Y | 0009 | SHARE DRAFT | 6071.35 | 42.80 | 6028.55 | DEBIT CARD AUTH |
| 12811 | Kevin L Boyd | Tasha M Boyd | 3320 Antioch Pike | Nashville, TN 37013 | 615-555-0166 | REG | N | 0001 | REGULAR SHARE | 1040.00 | 0.00 | 1040.00 |   |
| 12811 | Kevin L Boyd | Tasha M Boyd | 3320 Antioch Pike | Nashville, TN 37013 | 615-555-0166 | REG | N | 0009 | SHARE DRAFT | 9412.77 | 0.00 | 9412.77 |   |
| 12811 | Kevin L Boyd | Tasha M Boyd | 3320 Antioch Pike | Nashville, TN 37013 | 615-555-0166 | REG | N | 0020 | MONEY MARKET | 55310.40 | 0.00 | 55310.40 |   |
| 90015 | Radnor Lodge 1149 Relief Fund | Signers: L Tramble, P Skaggs | PO Box 110642 | Nashville, TN 37222 | 615-555-0190 | ORG | Y | 0001 | REGULAR SHARE | 25.00 | 0.00 | 25.00 |   |
| 90015 | Radnor Lodge 1149 Relief Fund | Signers: L Tramble, P Skaggs | PO Box 110642 | Nashville, TN 37222 | 615-555-0190 | ORG | Y | 0009 | SHARE DRAFT | 21377.84 | 0.00 | 21377.84 |   |
| 90031 | Donelson Switch &amp; Signal LLC | Signer: Curtis Yates | 2604 Lebanon Pike | Nashville, TN 37214 | 615-555-0155 | ORG | Y | 0001 | REGULAR SHARE | 25.00 | 0.00 | 25.00 |   |
| 90031 | Donelson Switch &amp; Signal LLC | Signer: Curtis Yates | 2604 Lebanon Pike | Nashville, TN 37214 | 615-555-0155 | ORG | Y | 0009 | SHARE DRAFT | 33920.06 | 1250.00 | 32670.06 | DEBIT CARD AUTH |
| GL | Radnor Yard Employees Credit Union |   | 3104 Sidco Drive | Nashville, TN 37204 |   | CU |   | 1290.02 | LOAN DISBURSEMENT CLEARING | 41867.12 | 0.00 | 41867.12 |   |

## wire\_log\_2026.xlsx

[Open the file](inputs/wire_log_2026.xlsx) · Excel workbook, 47 KB

**Sheet: Wire Log**

| RADNOR YARD EMPLOYEES CREDIT UNION - OUTGOING WIRE LOG 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line per request, numbered in order received. Codes are in the wire procedures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wire # | Date | Rec'd | By | Ch | Mbr # | Member | Share | Amount | Fee | Total Debit | Type | Beneficiary | Beneficiary Bank | ABA / BIC | Callback |
| 26-0001 | 2026-01-02 | 3:10p | LD | PH | 12690 | Tuan V Pham | 0009 | 1950 | 45 | 1995 | INT | Pham Van Duc | Phuong Nam Commercial Bank | PNCBVNVX | BA |
| 26-0002 | 2026-01-05 | 9:56a | LP | IP | 11815 | Phyllis Skaggs | 0001 | 34100 | 0 | 34100 | DOM | Music City Closing &amp; Title LLC | MUSIC CITY STATE BANK | 064008640 | LD |
| 26-0003 | 2026-01-06 | 9:23a | LD | IP | 11173 | Hector Solis | 0009 | 1900 | 20 | 1920 | DOM | Gulf Breeze Condo Assn | GULF COAST MARINERS BANK | 062105587 | N/A |
| 26-0004 | 2026-01-06 | 9:25a | LP | IP | 12029 | Lisa Cathey | 0020 | 2627.21 | 20 | 2647.21 | DOM | Kyle Gooch | FRONT RANGE BANK AND TRUST | 102005385 | N/A |
| 26-0005 | 2026-01-07 | 9:09a | BA | IP | 10424 | William T Maddux | 0009 | 22500 | 0 | 22500 | DOM | Stones River Title Agency Inc | STONES RIVER NATIONAL BANK | 064109183 | LP |
| 26-0006 | 2026-01-07 | 12:55p | LD | IP | 12811 | Kevin L Boyd | 0009 | 2050 | 20 | 2070 | DOM | Kyle Gooch | FRONT RANGE BANK AND TRUST | 102005385 | N/A |
| 26-0007 | 2026-01-07 | 2:42p | LD | FX | 90031 | Donelson Switch &amp; Signal LLC | 0009 | 4959.59 |   |   | DOM | Gateway Switch Parts | GATEWAY ARCH BANK | 081009363 | LP |
| 26-0008 | 2026-01-08 | 10:02a | LD | IP | 12456 | Rosa Maldonado | 0009 | 3700 |   |   | DOM | Desert View Assisted Living | SAGUARO NATIONAL BANK | 122104732 | N/A |
| 26-0009 | 2026-01-08 | 10:30a | BA | IP | 12456 | Rosa Maldonado | 0009 | 17250 | 20 | 17270 | DOM | Peachtree Classic Motors | PEACHTREE COMMERCIAL BANK | 061007356 | LD |
| 26-0010 | 2026-01-08 | 12:58p | LP | FX | 12457 | Chau Nguyen | 0009 | 4057.93 | 20 | 4077.93 | DOM | Gulf Breeze Condo Assn | GULF COAST MARINERS BANK | 062105587 | LD |
| 26-0011 | 2026-01-12 | 12:59p | BA | IP | 11591 | Christine Thibodeaux | 0001 | 1468.3 | 20 | 1488.3 | DOM | Travis Huffines | PIEDMONT UPLANDS BANK | 053007623 | N/A |
| 26-0012 | 2026-01-13 | 9:02a | BA | IO | 10852 | Terrence Oakley | GL 1290.02 | 17877.7 | 0 | 17877.7 | DOM | Lakeshore Acceptance Corp | LAKE STREET BANK AND TRUST | 071009467 | LD |
| 26-0013 | 2026-01-13 | 10:35a | BA | PH | 12457 | Chau Nguyen | 0009 | 1250 | 45 | 1295 | INT | Nguyen Thi Mai | Phuong Nam Commercial Bank | PNCBVNVX | LP |
| 26-0014 | 2026-01-13 | 2:18p | LP | IP | 12029 | Lisa Cathey | 0009 | 3814.49 | 20 | 3834.49 | DOM | Donna Spears | PLATEAU SAVINGS BANK | 064208440 | N/A |
| 26-0015 | 2026-01-15 | 3:08p | LD | IP | 11155 | Sheila O'Rourke-Banks | 0001 | 1000 | 20 | 1020 | DOM | Wilson Co Clerk &amp; Master | WILSON COUNTY BANKING CO | 064108249 | N/A |
| 26-0016 | 2026-01-20 | 10:11a | BA | IP | 11173 | Hector Solis | 0009 | 2750 | 45 | 2795 | INT | Solis Hermanos SA | Banco Istmo Popular | BIPOPAPA | LD |
| 26-0017 | 2026-01-21 | 11:03a | BA | IP | 12456 | Rosa Maldonado | 0009 | 1423.29 | 20 | 1443.29 | DOM | Gulf Breeze Condo Assn | GULF COAST MARINERS BANK | 062105587 | N/A |
| 26-0018 | 2026-01-22 | 4:37p (1/21) | LD | IP | 11173 | Hector Solis | 0009 | 2200 | 45 | 2245 | INT | Solis Hermanos SA | Banco Istmo Popular | BIPOPAPA | BA |
| 26-0019 | 2026-01-22 | 1:51p | LD | IP | 11601 | Tammy Lovvorn | 0009 | 6962.89 | 20 | 6982.89 | DOM | Suwannee Land Title | SUWANNEE FIRST BANK | 063207167 | N/A |
| 26-0020 | 2026-01-22 | 2:04p | LD | IP | 90031 | Donelson Switch &amp; Signal LLC | 0009 | 609.36 | 20 | 629.36 | DOM | Lone Star Rail Collectibles | TRINITY FORKS BANK NA | 111005240 | N/A |
| 26-0021 | 2026-01-23 | 10:10a | LD | IP | 11815 | Phyllis Skaggs | 0009 | 13400 | 20 | 13420 | DOM | Bluff City Harley | BLUFF CITY SAVINGS BANK | 084006729 | LP |
| 26-0022 | 2026-01-27 | 12:00p | LD | IP | 10317 | Patrice Gooch | 0009 | 2654.22 | 20 | 2674.22 | DOM | Percheron Equipment Auctions Inc | FALLS CITY BANK AND TRUST | 083906273 | N/A |
| 26-0023 | 2026-01-28 | 11:09a | LD | IP | 12136 | Vernon Tidwell | 0009 | 6900 | 0 | 6900 | DOM | Keeneland Farm Supply | BLUEGRASS CAPITAL BANK | 083904152 | N/A |
| 26-0024 | 2026-01-28 | 11:40a | LD | IP | 10317 | Patrice Gooch | 0009 | 10250 | 20 | 10270 | DOM | Bluff City Harley | BLUFF CITY SAVINGS BANK | 084006729 | LP |
| 26-0025 | 2026-01-28 | 1:10p | LP | PH | 12457 | Chau Nguyen | 0009 | 15225.4 | 20 | 15245.4 | DOM | Percheron Equipment Auctions Inc | FALLS CITY BANK AND TRUST | 083906273 | BA |
| 26-0026 | 2026-01-28 | 1:42p | BA | IP | 10638 | Dale Huffines | 0009 | 32100 | 20 | 32120 | DOM | Harpeth Bend Title &amp; Escrow LLC | CUMBERLAND TRACE BANK | 064007311 | LD |
| 26-0027 | 2026-01-29 | 9:15a | LD | IP | 12350 | Reginald Pillow | 0020 | 15022.4 | 20 | 15042.4 | DOM | Bluff City Harley | BLUFF CITY SAVINGS BANK | 084006729 | BA |
| 26-0028 | 2026-01-30 | 9:39a | LD | IP | 12136 | Vernon Tidwell | 0009 | 35650 | 20 | 35670 | DOM | Stones River Title Agency Inc | STONES RIVER NATIONAL BANK | 064109183 | LP |
| 26-0029 | 2026-01-30 | 10:05a | LD | IP | 11893 | Derrick Fann | 0009 | 1965.01 | 20 | 1985.01 | DOM | Kyle Gooch | FRONT RANGE BANK AND TRUST | 102005385 | N/A |
| 26-0030 | 2026-01-30 | 12:57p | BA | IP | 11720 | Matthew Johnston | 0009 | 26283.2 | 20 | 26303.2 | DOM | Harpeth Bend Title &amp; Escrow LLC | CUMBERLAND TRACE BANK | 064007311 | LD |
| 26-0031 | 2026-01-30 | 1:53p | LP | IP | 12564 | Jimmy Dale Hargis | 0009 | 5141.4 | 0 | 5141.4 | DOM | Desert View Assisted Living | SAGUARO NATIONAL BANK | 122104732 | N/A |
| 26-0032 | 2026-02-02 | 3:41p (1/30) | LD | IP | 11173 | Hector Solis | 0009 | 8313.11 | 20 | 8333.11 | DOM | Caney Fork State University Bursar | CANEY FORK BANK AND TRUST | 064002882 | N/A |
| 26-0033 | 2026-02-03 | 3:39p (2/2) | LD | IP | 12350 | Reginald Pillow | 0009 | 35050 | 20 | 35070 | DOM | Stones River Title Agency Inc | STONES RIVER NATIONAL BANK | 064109183 | BA |
| 26-0034 | 2026-02-04 | 9:13a | LP | IP | 10448 | Alan R Ellis | 0009 | 3046.89 | 0 | 3046.89 | DOM | Sumner Monument Co | SUMNER TRUST BANK | 064105271 | N/A |
| 26-0035 | 2026-02-04 | 1:59p | LD | IP | 12243 | Shanna Duvall | 0001 | 5778.15 | 20 | 5798.15 | DOM | Gateway Switch Parts | GATEWAY ARCH BANK | 081009363 | N/A |
| 26-0036 | 2026-02-04 | 3:12p | LP | IP | 10959 | Bobby Ray Sircy | 0020 | 4300 | 0 | 4300 | DOM | Caney Fork State University Bursar | CANEY FORK BANK AND TRUST | 064002882 | N/A |
| 26-0037 | 2026-02-05 | 3:20p | LP | IP | 12564 | Jimmy Dale Hargis | 0009 | 14196.8 | 0 | 14196.8 | DOM | Tellico Marine &amp; RV Sales | TELLICO BANK | 064205184 | LD |
| 26-0038 | 2026-02-06 | 10:01a | BA | IO | 10638 | Dale Huffines | GL 1290.02 | 19334.7 | 0 | 19334.7 | DOM | Cardinal Motor Credit | BLUEGRASS CAPITAL BANK | 083904152 | LP |
| 26-0039 | 2026-02-06 | 1:46p | LD | IP | 10210 | Lonnie Spears | 0009 | 2200 | 0 | 2200 | DOM | Donna Spears | PLATEAU SAVINGS BANK | 064208440 | N/A |
| 26-0040 | 2026-02-09 | 11:03a | LD | IP | 10177 | Earl D Whitaker | 0009 | 8602.39 | 0 | 8602.39 | DOM | Tellico Marine &amp; RV Sales | TELLICO BANK | 064205184 | N/A |
| 26-0041 | 2026-02-10 | 10:08a | BA | IO | 11601 | Tammy Lovvorn | GL 1290.02 | 11805.2 | 0 | 11805.2 | DOM | Cardinal Motor Credit | BLUEGRASS CAPITAL BANK | 083904152 | LD |
| 26-0042 | 2026-02-10 | 10:39a | LP | IP | 11173 | Hector Solis | 0009 | 2400 | 45 | 2445 | INT | Solis Hermanos SA | Banco Istmo Popular | BIPOPAPA | BA |
| 26-0043 | 2026-02-11 | 1:20p | BA | IO | 10852 | Terrence Oakley | GL 1290.02 | 12352.9 | 0 | 12352.9 | DOM | Blue Ash Auto Finance | QUEEN CITY COMMERCE BANK | 042006538 | LD |
| 26-0044 | 2026-02-11 | 2:41p | BA | IP | 11173 | Hector Solis | 0009 | 2900 | 45 | 2945 | INT | Solis Hermanos SA | Banco Istmo Popular | BIPOPAPA | LP |
| 26-0045 | 2026-02-12 | 1:39p | LP | IP | 11173 | Hector Solis | 0020 | 1631.03 | 20 | 1651.03 | DOM | Lone Star Rail Collectibles | TRINITY FORKS BANK NA | 111005240 | N/A |
| 26-0046 | 2026-02-13 | 2:10p | LD | IP | 12457 | Chau Nguyen | 0009 | 4100 | 20 | 4120 | DOM | Desert View Assisted Living | SAGUARO NATIONAL BANK | 122104732 | N/A |
| 26-0047 | 2026-02-13 | 2:23p | LP | IP | 10317 | Patrice Gooch | 0009 | 37400 | 20 | 37420 | DOM | Suwannee Land Title | SUWANNEE FIRST BANK | 063207167 | BA |
| 26-0048 | 2026-02-17 | 11:05a | LP | IP | 11404 | Janice Coble | 0009 | 1950 | 20 | 1970 | DOM | Lone Star Rail Collectibles | TRINITY FORKS BANK NA | 111005240 | N/A |
| 26-0049 | 2026-02-17 | 1:42p | LP | IP | 10959 | Bobby Ray Sircy | 0009 | 15000 | 20 | 15020 | DOM | Arsenal Auto Group | HUNTSVILLE ARSENAL BANK | 062203379 | LD |
| 26-0050 | 2026-02-18 | 10:44a | LD | IP | 10959 | Bobby Ray Sircy | 0001 | 12287.4 | 20 | 12307.4 | DOM | Arsenal Auto Group | HUNTSVILLE ARSENAL BANK | 062203379 | BA |
| 26-0051 | 2026-02-18 | 12:50p | BA | PH | 90008 | Yardmasters Car Club Inc | 0009 | 8550 | 20 | 8570 | DOM | Percheron Equipment Auctions Inc | FALLS CITY BANK AND TRUST | 083906273 | LP |
| 26-0052 | 2026-02-18 | 1:01p | BA | IP | 12243 | Shanna Duvall | 0009 | 6100 | 20 | 6120 | DOM | Sumner Monument Co | SUMNER TRUST BANK | 064105271 | N/A |
| 26-0053 | 2026-02-19 | 12:16p | LD | IP | 11922 | Omar Haddad | 0009 | 47050 | 20 | 47070 | DOM | Harpeth Bend Title &amp; Escrow LLC | CUMBERLAND TRACE BANK | 064007311 | LP |
| 26-0054 | 2026-02-19 | 12:45p | LD | FX | 10424 | William T Maddux | 0009 | 15667.8 | 0 | 15667.8 | DOM | Percheron Equipment Auctions Inc | FALLS CITY BANK AND TRUST | 083906273 | BA |
| 26-0055 | 2026-02-19 | 1:13p | LP | IP | 11038 | Carolyn J Pettus | 0009 | 4327.81 | 20 | 4347.81 | DOM | Desert View Assisted Living | SAGUARO NATIONAL BANK | 122104732 | N/A |
| 26-0056 | 2026-02-23 | 1:46p | LD | IP | 10959 | Bobby Ray Sircy | 0009 | 9550 | 20 | 9570 | DOM | Suwannee Land Title | SUWANNEE FIRST BANK | 063207167 | N/A |
| 26-0057 | 2026-02-24 | 12:36p | BA | FX | 90008 | Yardmasters Car Club Inc | 0009 | 16893.2 | 20 | 16913.2 | DOM | Percheron Equipment Auctions Inc | FALLS CITY BANK AND TRUST | 083906273 | LD |

… (221 more rows and more columns in the original file)

**Sheet: Settle 0827**

| DAILY WIRE SETTLEMENT SHEET |   |   |   |   |
|---|---|---|---|---|
| Date | 2026-08-27 |   |   |   |
| Prepared by | LD |   |   |   |
| A | TVCCU settlement account | Count | Amount |   |
|   | Opening balance per TVCCU |   | 398513 |   |
|   | Incoming wires credited today | 1 | 2875 |   |
|   | Outgoing domestic | 2 | 4747.92 |   |
|   | Outgoing international | 1 | 950 |   |
|   | Total outgoing | 3 | 5697.92 |   |
|   | Projected close |   | 395690 |   |
|   | Required minimum |   | 150000 |   |
|   | Over / (short) of minimum |   | 245690 |   |
| B  GL acct | Wire entry |   | Debit | Credit |
| 2010 | Regular Shares (0001) |   |   |   |
| 2020 | Share Drafts (0009) |   | 5762.92 |   |
| 2030 | Money Market Shares (0020) |   |   |   |
| 1290.02 | Loan Disbursement Clearing |   |   |   |
| 1120.01 | TVCCU Settlement |   |   | 5697.92 |
| 4310 | Wire Fee Income |   |   | 65 |
|   | Totals |   | 5762.92 | 5762.92 |
| C  Wire # | Requests not going today: member / reason / next step |   | Amount | Go date |
|   | None |   |   |   |

**Sheet: Settle 0828**

| DAILY WIRE SETTLEMENT SHEET |   |   |   |   |
|---|---|---|---|---|
| Date | 2026-08-28 |   |   |   |
| Prepared by |   |   |   |   |
| A | TVCCU settlement account | Count | Amount |   |
|   | Opening balance per TVCCU |   | 412906 |   |
|   | Incoming wires credited today | 2 | 14350 |   |
|   | Outgoing domestic |   |   |   |
|   | Outgoing international |   |   |   |
|   | Total outgoing |   |   |   |
|   | Projected close |   |   |   |
|   | Required minimum |   | 150000 |   |
|   | Over / (short) of minimum |   |   |   |
| B  GL acct | Wire entry |   | Debit | Credit |
| 2010 | Regular Shares (0001) |   |   |   |
| 2020 | Share Drafts (0009) |   |   |   |
| 2030 | Money Market Shares (0020) |   |   |   |
| 1290.02 | Loan Disbursement Clearing |   |   |   |
| 1120.01 | TVCCU Settlement |   |   |   |
| 4310 | Wire Fee Income |   |   |   |
|   | Totals |   |   |   |
| C  Wire # | Requests not going today: member / reason / next step |   | Amount | Go date |

## wire\_requests\_20260828.pdf

[Open the file](inputs/wire_requests_20260828.pdf) · PDF, 80 KB

```
--- page 1 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/27/2026 4:12 PM
Received by
BA
How received
In person
ID / authority
TN DL ...4417
1. MEMBER (ORIGINATOR)
Name
Alan R Ellis
Member no.
10448
Address
2915 Wingate Ave, Nashville, TN 37211
Phone
615-555-0118
Take from
0009 Share Draft (checking)
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$48,217.36
Amount in words
Forty-eight thousand two hundred seventeen and 36/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Home purchase - closing 8/28
3. BENEFICIARY BANK
Bank name
Cumberland Trace Bank
City / state
Franklin, TN
Routing (ABA) no.
064007311
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Harpeth Bend Title & Escrow LLC
Account no. / IBAN / CLABE
2200718845
Address
1780 Mallory Station Rd Ste 210, Franklin, TN 37067
For further credit to (name and account)
-
Reference / message to beneficiary
File 26-1184 Ellis purchase 418 Tanglewood Ct, Franklin TN
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Alan R Ellis
Date
08/27/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 2 of 17 ---
08/27/2026 16:25   FROM: 615 555 0142   TO: RYECU 615 555 0100           P.001/001
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/27/2026 4:25 PM
Received by
LD
How received
Fax
ID / authority
Wire agreement on file
1. MEMBER (ORIGINATOR)
Name
Raymond Tuttle
Member no.
11267
Address
5012 Trousdale Dr, Nashville, TN 37220
Phone
615-555-0142
Take from
0009 Share Draft (checking)
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$7,800.00
Amount in words
Seven thousand eight hundred and 00/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Construction draw
3. BENEFICIARY BANK
Bank name
Plateau Savings Bank
City / state
Crossville, TN
Routing (ABA) no.
064208440
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Plateau Cabin Builders Inc
Account no. / IBAN / CLABE
400118276
Address
88 Genesis Rd, Crossville, TN 38555
For further credit to (name and account)
-
Reference / message to beneficiary
Second draw, Tuttle cabin, contract 2026-41
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Raymond Tuttle
Date
08/27/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 3 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/27/2026 4:40 PM
Received by
LP
How received
In person
ID / authority
TN DL ...0862
1. MEMBER (ORIGINATOR)
Name
Andre Richards
Member no.
12034
Address
748 Harding Pl Apt #14, Nashville, TN 37211
Phone
615-555-0127
Take from
0009 Share Draft (checking)
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$9,684.00
Amount in words
Nine thousand six hundred eighty-four and 00/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Tuition
3. BENEFICIARY BANK
Bank name
Caney Fork Bank & Trust
City / state
Smithville, TN
Routing (ABA) no.
064002882
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Caney Fork State University Office of the Bursar
Account no. / IBAN / CLABE
1004477120
Address
PO Box 5076, Smithville, TN 37166
For further credit to (name and account)
-
Reference / message to beneficiary
Student ID 900417733 Isaiah Richards Fall 2026 tuition and housing
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Andre Richards
Date
08/27/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 4 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 8:34 AM
Received by
LP
How received
In person
ID / authority
TN DL ...1190
1. MEMBER (ORIGINATOR)
Name
Dorothy M Hensley
Member no.
10092
Address
406 Elysian Fields Rd, Nashville, TN 37211
Phone
615-555-0103
Take from
0001 Regular Share
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$5,000.00
Amount in words
Five thousand and 00/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Gift to granddaughter
3. BENEFICIARY BANK
Bank name
Warioto Community Credit Union
City / state
Clarksville, TN
Routing (ABA) no.
264081438
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Megan E Hensley
Account no. / IBAN / CLABE
0000618823
Address
1416 Madison St Apt #3, Clarksville, TN 37040
For further credit to (name and account)
-
Reference / message to beneficiary
Car down payment
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Dorothy M Hensley
Date
08/28/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 5 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 8:41 AM
Received by
BA
How received
Phone
ID / authority
Wire agreement on file - L Tramble
1. MEMBER (ORIGINATOR)
Name
Radnor Lodge 1149 Relief Fund
Member no.
90015
Address
PO Box 110642, Nashville, TN 37222
Phone
615-555-0190
Take from
0009 Share Draft (checking)
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$6,450.00
Amount in words
Six thousand four hundred fifty and 00/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Retiree dinner deposit
3. BENEFICIARY BANK
Bank name
Riverfront National Bank
City / state
Nashville, TN
Routing (ABA) no.
064005779
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Scarritt Bend Hotel & Suites
Account no. / IBAN / CLABE
7719003364
Address
1015 Grand Ave, Nashville, TN 37212
For further credit to (name and account)
-
Reference / message to beneficiary
Folio 55127 Event 10/17/2026
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Taken by phone - see callback log
Date
08/28/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 6 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 8:52 AM
Received by
LD
How received
In person
ID / authority
TN DL ...7345
1. MEMBER (ORIGINATOR)
Name
Kevin L Boyd
Member no.
12811
Address
3320 Antioch Pike, Nashville, TN 37013
Phone
615-555-0166
Take from
0020 Money Market
If short, transfer between shares (member authorizes)
Move $7,000.00 from share 0009 to share 0020 first
2. WIRE
Amount (US dollars)
$61,904.18
Amount in words
Sixty-one thousand nine hundred four and 18/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Home purchase - closing 8/28 2 PM
3. BENEFICIARY BANK
Bank name
Stones River National Bank
City / state
Murfreesboro, TN
Routing (ABA) no.
064109183
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Stones River Title Agency Inc
Account no. / IBAN / CLABE
5530092217
Address
310 N Maple St, Murfreesboro, TN 37130
For further credit to (name and account)
-
Reference / message to beneficiary
File NSH-26-0793 Boyd purchase 2207 Riverbend Ln, Nashville
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Kevin L Boyd
Date
08/28/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
MW   8/28
White: wire desk    Yellow: member

--- page 7 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 9:05 AM
Received by
LP
How received
In person
ID / authority
TN DL ...5528
1. MEMBER (ORIGINATOR)
Name
Rosa Maldonado
Member no.
12456
Address
217 Joyner Ave, Nashville, TN 37210
Phone
615-555-0171
Take from
0009 Share Draft (checking)
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$1,850.00
Amount in words
One thousand eight hundred fifty and 00/100 dollars
Type
[ ] Domestic   [X] International (USD)
Send on
08/28/2026
Purpose
Family support
3. BENEFICIARY BANK
Bank name
Banco Regional del Bajío Norte SA
City / country
León, Mexico
Routing (ABA) no.
-
SWIFT / BIC (international)
BRBNMXMMLEO
Intermediary (U.S. correspondent) bank and ABA
Hudson Harbor Bank NA, New York   ABA 021007820
4. BENEFICIARY
Name
José Luis Maldonado Ríos
Account no. / IBAN / CLABE
098225044178329068
Address
Calle Madero 318, Col. Centro, León, Guanajuato 37000, Mexico
For further credit to (name and account)
-
Reference / message to beneficiary
Family support August
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Rosa Maldonado
Date
08/28/2026
International only: remittance disclosure (Form 114) given
Yes, signed copy in file
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 8 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 9:14 AM
Received by
LD
How received
Phone
ID / authority
Wire agreement on file - C Yates
1. MEMBER (ORIGINATOR)
Name
Donelson Switch & Signal LLC
Member no.
90031
Address
2604 Lebanon Pike, Nashville, TN 37214
Phone
615-555-0155
Take from
0009 Share Draft (checking)
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$4,875.50
Amount in words
Four thousand eight hundred seventy-five and 50/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Vendor payment
3. BENEFICIARY BANK
Bank name
Lake Street Bank & Trust
City / state
Chicago, IL
Routing (ABA) no.
071009467
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Orion Tool & Supply Co
Account no. / IBAN / CLABE
3381907
Address
4420 W Fulton St, Chicago, IL 60624
For further credit to (name and account)
-
Reference / message to beneficiary
Invoice 88213 PO 2291
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Taken by phone - see callback log
Date
08/28/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 9 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 9:22 AM
Received by
BA
How received
In person
ID / authority
TN DL ...3071
1. MEMBER (ORIGINATOR)
Name
Matthew Johnston
Member no.
11720
Address
1129 Tuckahoe Dr, Nashville, TN 37207
Phone
615-555-0134
Take from
0001 Regular Share
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$12,500.00
Amount in words
Twelve thousand five hundred and 00/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Truck purchase
3. BENEFICIARY BANK
Bank name
Sequatchie Valley Bank
City / state
Dunlap, TN
Routing (ABA) no.
064103529
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Gary W Stroud
Account no. / IBAN / CLABE
61100428
Address
2270 Old State Hwy 28, Dunlap, TN 37327
For further credit to (name and account)
-
Reference / message to beneficiary
2019 Ram 1500 VIN ending KN603318
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Matthew Johnston
Date
08/28/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 10 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 9:37 AM
Received by
LP
How received
In person
ID / authority
TN DL ...9926
1. MEMBER (ORIGINATOR)
Name
Carolyn J Pettus
Member no.
11038
Address
4417 Packard Dr, Nashville, TN 37211
Phone
615-555-0149
Take from
0009 Share Draft (checking)
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$15,000.00
Amount in words
Fifteen thousand and 00/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Roof replacement
3. BENEFICIARY BANK
Bank name
Robertson Farmers Bank
City / state
Springfield, TN
Routing (ABA) no.
064009131
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Ridgetop Roofing Co LLC
Account no. / IBAN / CLABE
80244917
Address
915 Memorial Blvd, Springfield, TN 37172
For further credit to (name and account)
-
Reference / message to beneficiary
Job 3108 4417 Packard Dr
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Carolyn J Pettus
Date
08/28/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 11 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 9:48 AM
Received by
LD
How received
In person
ID / authority
TN DL ...2684
1. MEMBER (ORIGINATOR)
Name
Christine Thibodeaux
Member no.
11591
Address
901 Glendale Ln, Nashville, TN 37204
Phone
615-555-0178
Take from
0020 Money Market
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$30,000.00
Amount in words
Thirty thousand and 00/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Brokerage account funding
3. BENEFICIARY BANK
Bank name
Back Bay Custody Trust Co
City / state
Boston, MA
Routing (ABA) no.
011008392
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Ironbridge Brokerage Services LLC
Account no. / IBAN / CLABE
0046619
Address
200 Congress St, Boston, MA 02110
For further credit to (name and account)
Christine Thibodeaux, Ironbridge acct 7734-2291
Reference / message to beneficiary
-
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Christine Thibodeaux
Date
08/28/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 12 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 9:55 AM
Received by
BA
How received
In person
ID / authority
TN DL ...0457
1. MEMBER (ORIGINATOR)
Name
Earl D Whitaker
Member no.
10177
Address
138 Valeria St, Nashville, TN 37210
Phone
615-555-0109
Take from
0009 Share Draft (checking)
If short, transfer between shares (member authorizes)
-
2. WIRE
Amount (US dollars)
$3,200.00
Amount in words
Three thousand two hundred and 00/100 dollars
Type
[X] Domestic   [ ] International
Send on
08/28/2026
Purpose
Camper deposit
3. BENEFICIARY BANK
Bank name
Tellico Bank
City / state
Loudon, TN
Routing (ABA) no.
064205184
SWIFT / BIC (international)
-
Intermediary (U.S. correspondent) bank and ABA
-
4. BENEFICIARY
Name
Tellico Marine & RV Sales
Account no. / IBAN / CLABE
1188052
Address
6011 Hwy 321 N, Lenoir City, TN 37771
For further credit to (name and account)
-
Reference / message to beneficiary
Deposit stock # TM-4410 2022 travel trailer
5. AUTHORIZATION
I authorize the credit union to send this wire and to charge my account for the amount and the wire fee in the current fee schedule. I understand a wire
generally cannot be recalled once sent and that the receiving bank may rely on the account number even if the name does not match.
Signature
Earl D Whitaker
Date
08/28/2026
International only: remittance disclosure (Form 114) given
n/a
Manager initials (over $50,000)
White: wire desk    Yellow: member

--- page 13 of 17 ---
Radnor Yard Employees Credit Union
3104 Sidco Drive, Nashville, TN 37204   |   615-555-0100
OUTGOING WIRE REQUEST
Form 112  (rev 03/26)
CU USE: RECEIPT
Received (date / time)
08/28/2026 10:02 AM
Received by
LP
How received
Phone
ID / authority
Wire agreement on file
1. MEMBER (ORIGINATOR)
Name
Tuan V Pham
Member no.
12690
Address
5433 Nolensville Pike Apt #209, Nashville, TN 37211
Phone
615-555-0163
Take from
0009 Share Draft (checking)

… (the rest is in the original file)
```
