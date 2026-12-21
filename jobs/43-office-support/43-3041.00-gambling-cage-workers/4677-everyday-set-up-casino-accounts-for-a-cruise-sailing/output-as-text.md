# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AB0822-01\_Load.xlsx

[Open the file](output/AB0822-01_Load.xlsx) · Excel workbook, 24 KB

**Sheet: Layout**

| DeckCage account load, layout v4.2 |   |   |   |   |   |
|---|---|---|---|---|---|
| All text in capitals, no accents. Hyphens, apostrophes, commas and periods are accepted. Dates and codes load as text. Amounts are numbers, no \$ sign. Do not rename tabs or move columns. |   |   |   |   |   |
| Tab | Field | Type | Max length | Required | Content |
| Patrons | PATRON\_NO | Num | 6 | Y | New: next number in the reserved block. Existing: number on file |
| Patrons | ACTION | Code | 1 | Y | N new patron, U update existing patron |
| Patrons | APP\_NO | Text | 10 | Y | As printed on the application |
| Patrons | LAST\_NAME | Text | 30 | Y | As on the ID. Full surname where there are two |
| Patrons | FIRST\_NAME | Text | 20 | Y | As on the ID |
| Patrons | MIDDLE\_NAME | Text | 20 |   | As on the ID |
| Patrons | PREF\_NAME | Text | 20 |   | What the guest goes by, if different |
| Patrons | FORMER\_NAME | Text | 40 |   | First and last |
| Patrons | DOB | Date | 10 | Y | YYYY-MM-DD |
| Patrons | RES\_ADDR | Text | 40 | Y | Permanent street address. No PO boxes |
| Patrons | RES\_CITY | Text | 25 | Y |   |
| Patrons | RES\_STATE | Text | 2 | US/CAN | Two letters. Blank elsewhere |
| Patrons | RES\_POSTAL | Text | 10 | Y | As written |
| Patrons | RES\_CTRY | Code | 3 | Y | ISO three-letter |
| Patrons | MAIL\_ADDR | Text | 40 |   | Only if different from residence |
| Patrons | MAIL\_CITY | Text | 25 |   |   |
| Patrons | MAIL\_STATE | Text | 2 |   |   |
| Patrons | MAIL\_POSTAL | Text | 10 |   |   |
| Patrons | PHONE | Text | 15 | Y | Digits only, country code first. 13055550100 |
| Patrons | OCCUPATION | Text | 40 | Y | As stated |
| Patrons | TAX\_CLASS | Code | 3 | Y | US or NRA. See CC-07 s.3 |
| Patrons | SSN\_LAST4 | Text | 4 | US | Last four only. Keep leading zeros |
| Patrons | ID\_TYPE | Code | 3 | Y | PP passport, DL driver license, SID state ID, PRC permanent resident card |
| Patrons | ID\_NO | Text | 15 | Y | Letters and digits only |
| Patrons | ID\_ISSUER | Text | 3 | Y | US state two letters, or ISO country for passports |
| Patrons | ID\_EXPIRY | Date | 10 | Y | YYYY-MM-DD |
| Patrons | ID\_SEEN\_BY | Text | 2 | Y | Initials |
| Patrons | ID\_SEEN\_DATE | Date | 10 | Y | YYYY-MM-DD |
| Patrons | HOST | Code | 2 | Y | Host initials |
| Patrons | BOOKING\_NO | Num | 7 | Y |   |
| Patrons | STATEROOM | Num | 4 | Y | From the manifest |
| Accounts | ACCOUNT\_NO | Text | 10 | Y | Patron number, hyphen, type and 1. 418000-FM1 |
| Accounts | PATRON\_NO | Num | 6 | Y | Must be on Patrons |
| Accounts | ACCT\_TYPE | Code | 2 | Y | FM front money, CR casino credit, CK check cashing |
| Accounts | PERM\_LIMIT | Amount | 9 | CR, CK | Approved limit. Blank for FM |
| Accounts | TTO\_AMT | Amount | 9 |   | CR only. This-trip-only amount |
| Accounts | TTO\_EXPIRY | Date | 10 | With TTO | Last day of the sailing |
| Accounts | OPEN\_AVAIL | Amount | 9 | Y | FM: total on Deposits. CR: permanent plus TTO. CK: limit |
| Accounts | MARKER\_DAYS | Num | 2 | CR | See CC-07 s.5 |
| Accounts | BANK\_NAME | Text | 30 | CR, CK |   |
| Accounts | BANK\_ABA | Text | 9 | CR, CK | Nine digits. Keep leading zeros |
| Accounts | BANK\_ACCT | Text | 17 | CR, CK | Keep leading zeros |
| Accounts | DECISION\_REF | Text | 9 | CR, CK | From the credit decision sheet |
| Accounts | APPROVED\_BY | Text | 5 | CR, CK | DT, or DT/AH |
| Accounts | OPEN\_DATE | Date | 10 | Y | Load date |
| Accounts | STATUS | Code | 1 | Y | A |
| Deposits | RECEIPT\_NO | Text | 8 | Y | Treasury receipt. One row per receipt per account |
| Deposits | ACCOUNT\_NO | Text | 10 | Y | FM account credited |
| Deposits | METHOD | Code | 2 | Y | WR wire, CC cashier's check, PC personal check, CA cash |
| Deposits | RECEIVED\_DATE | Date | 10 | Y | YYYY-MM-DD |
| Deposits | AMOUNT\_USD | Amount | 9 | Y | Amount credited to this account |
| Deposits | ORIGINATOR | Text | 40 | Y | As on the receipt |
| Deposits | BANK\_REF | Text | 20 | Y | Wire ref, check no or desk no |
| Deposits | CCY\_REVIEW | Code | 1 | Y | Y or N. See CC-07 s.4 |
| Pended | APP\_NO | Text | 10 | Y |   |
| Pended | LAST\_NAME | Text | 30 | Y |   |
| Pended | FIRST\_NAME | Text | 20 | Y |   |

… (7 more rows in the original file)

**Sheet: Control**

| Batch control |   |
|---|---|
| Field | Value |
| BATCH\_NO | AB0822-01 |
| SAILING | AB260822 |
| SHIP | ANTILLA BREEZE |
| EMBARK | 2026-08-22 |
| DEBARK | 2026-08-27 |
| LOAD\_DATE | 2026-08-20 |
| RESERVED\_BLOCK | 418261-418299 |
| PREPARED\_BY | TM |
| PREPARED\_DATE | 2026-08-20 |
| APPLICATIONS\_RECEIVED | 22 |
| PATRONS\_NEW | 17 |
| PATRONS\_UPDATED | 2 |
| LAST\_PATRON\_NO\_USED | 418277 |
| ACCOUNTS\_FM | 12 |
| ACCOUNTS\_CR | 5 |
| ACCOUNTS\_CK | 6 |
| ACCOUNTS\_TOTAL | 23 |
| FM\_DEPOSITS\_USD | 109472 |
| CR\_PERM\_LIMIT\_USD | 50000 |
| CR\_TTO\_USD | 2500 |
| CK\_LIMIT\_USD | 8500 |
| PENDED\_LINES | 8 |
| PENDED\_MONEY\_HELD\_USD | 18500 |
| TREASURY\_RECEIPTS\_THIS\_SAILING\_USD | 127972 |

**Sheet: Patrons**

| PATRON\_NO | ACTION | APP\_NO | LAST\_NAME | FIRST\_NAME | MIDDLE\_NAME | PREF\_NAME | FORMER\_NAME | DOB | RES\_ADDR | RES\_CITY | RES\_STATE | RES\_POSTAL | RES\_CTRY | MAIL\_ADDR | MAIL\_CITY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418261 | N | AB0822-001 | TRASK | WILLIAM | JAMES | BILL |   | 1957-03-09 | 2218 SE 14TH TERRACE | OCALA | FL | 34471 | USA |   |   |
| 418262 | N | AB0822-002 | MARCHAND | COLETTE | ANNE |   |   | 1971-11-23 | 4480 RUE FABRE | MONTREAL | QC | H2J 3V4 | CAN |   |   |
| 418263 | N | AB0822-003 | PRUITT | HAROLD | EUGENE | HAL |   | 1954-06-30 | 119 BLUFF OAK DRIVE | SAVANNAH | GA | 31406 | USA |   |   |
| 418264 | N | AB0822-004 | PRUITT | DOREEN | FAYE |   |   | 1956-01-12 | 119 BLUFF OAK DRIVE | SAVANNAH | GA | 31406 | USA |   |   |
| 418265 | N | AB0822-005 | RESTREPO CANO | ANDRES | FELIPE | ANDY |   | 1983-09-02 | 1431 SALZEDO STREET, APT 6C | CORAL GABLES | FL | 33134 | USA |   |   |
| 418266 | N | AB0822-006 | KOWALCZYK | DENISE | MARIE |   |   | 1966-04-18 | 6027 PEARL MEADOW LANE | PARMA | OH | 44130 | USA |   |   |
| 418267 | N | AB0822-007 | JOHNSON | ROBERT | LEE | ROB |   | 1969-08-27 | 28410 SW 162ND COURT | HOMESTEAD | FL | 33033 | USA |   |   |
| 402917 | U | AB0822-008 | VANCE | MARISOL | QUINTERO | MARI | MARISOL QUINTERO | 1979-12-05 | 3315 W BAY VISTA AVENUE | TAMPA | FL | 33611 | USA |   |   |
| 418268 | N | AB0822-009 | WATANABE | KENJI |   | KEN |   | 1964-02-14 | 3-12-8 MINAMI-AOYAMA, MINATO-KU | TOKYO |   | 107-0062 | JPN |   |   |
| 418269 | N | AB0822-011 | BAPTISTE | YOLANDA | RENEE |   |   | 1973-05-28 | 5520 PRYTANIA STREET | NEW ORLEANS | LA | 70115 | USA |   |   |
| 418270 | N | AB0822-012 | O'ROURKE | STEPHEN | PATRICK | STEVE |   | 1968-10-03 | 88 FURNACE BROOK ROAD | QUINCY | MA | 02169 | USA |   |   |
| 418271 | N | AB0822-013 | RAGHUNATHAN | PRIYA |   |   |   | 1977-01-19 | 14 CALVERT AVENUE EAST | EDISON | NJ | 08820 | USA |   |   |
| 418272 | N | AB0822-014 | MENDOZA FERRER | LUIS | ALBERTO |   |   | 1970-08-08 | CALLE GUSTAVO MEJIA RICART 81, APTO 402 | SANTO DOMINGO |   | 10127 | DOM |   |   |
| 409338 | U | AB0822-015 | BROUSSARD | TAMIKA | LYNN |   |   | 1981-06-11 | 4109 ROSELAND STREET | HOUSTON | TX | 77006 | USA |   |   |
| 418273 | N | AB0822-017 | GREER | ROSALIND | JOY | ROZ |   | 1962-09-25 | 960 EAST 33RD STREET | HIALEAH | FL | 33013 | USA | PO BOX 1306 | HIALEAH |
| 418274 | N | AB0822-018 | OKAFOR | THOMAS | CHIDI | TOM |   | 1986-03-31 | 1177 ORMEWOOD AVENUE SE | ATLANTA | GA | 30316 | USA |   |   |
| 418275 | N | AB0822-019 | SALGADO-WHITFIELD | BEATRIZ | ELENA | BEA |   | 1975-07-07 | 2650 NE 26TH PLACE | FORT LAUDERDALE | FL | 33306 | USA |   |   |
| 418276 | N | AB0822-021 | PELLETIER | JOANNE | CLAIRE | JO |   | 1967-02-08 | 41 PLEASANT HILL LANE | FALMOUTH | ME | 04105 | USA |   |   |
| 418277 | N | AB0822-022 | FERRANTE | DOMINIC | ANTHONY | NICK |   | 1978-10-16 | 1820 NW 108TH AVENUE | PEMBROKE PINES | FL | 33026 | USA |   |   |

… (more columns in the original file)

**Sheet: Accounts**

| ACCOUNT\_NO | PATRON\_NO | ACCT\_TYPE | PERM\_LIMIT | TTO\_AMT | TTO\_EXPIRY | OPEN\_AVAIL | MARKER\_DAYS | BANK\_NAME | BANK\_ABA | BANK\_ACCT | DECISION\_REF | APPROVED\_BY | OPEN\_DATE | STATUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418261-FM1 | 418261 | FM |   |   |   | 8000 |   |   |   |   |   |   | 2026-08-20 | A |
| 418261-CK1 | 418261 | CK | 1000 |   |   | 1000 |   | MARION FARMERS BANK | 063917428 | 2204418730 | CD26-0835 | DT | 2026-08-20 | A |
| 418262-FM1 | 418262 | FM |   |   |   | 9972.5 |   |   |   |   |   |   | 2026-08-20 | A |
| 418263-FM1 | 418263 | FM |   |   |   | 6000 |   |   |   |   |   |   | 2026-08-20 | A |
| 418263-CK1 | 418263 | CK | 1500 |   |   | 1500 |   | TIDEWATER SAVINGS BANK | 061213849 | 0071884209 | CD26-0836 | DT | 2026-08-20 | A |
| 418264-FM1 | 418264 | FM |   |   |   | 4000 |   |   |   |   |   |   | 2026-08-20 | A |
| 418265-CR1 | 418265 | CR | 7500 | 2500 | 2026-08-27 | 10000 | 21 | PONCE COMMERCIAL BANK | 066029151 | 4100926617 | CD26-0838 | DT | 2026-08-20 | A |
| 418266-FM1 | 418266 | FM |   |   |   | 5000 |   |   |   |   |   |   | 2026-08-20 | A |
| 418266-CK1 | 418266 | CK | 1000 |   |   | 1000 |   | LAKESHORE UNION BANK | 041215731 | 339104826 | CD26-0833 | DT | 2026-08-20 | A |
| 418267-FM1 | 418267 | FM |   |   |   | 12000 |   |   |   |   |   |   | 2026-08-20 | A |
| 402917-CR1 | 402917 | CR | 5000 |   |   | 5000 | 14 | HILLSBOROUGH TRUST BANK | 063118065 | 6620013947 | CD26-0841 | DT | 2026-08-20 | A |
| 418268-FM1 | 418268 | FM |   |   |   | 20000 |   |   |   |   |   |   | 2026-08-20 | A |
| 418269-CR1 | 418269 | CR | 25000 |   |   | 25000 | 30 | CRESCENT RIVER BANK | 065014387 | 1180047253 | CD26-0839 | DT/AH | 2026-08-20 | A |
| 418270-FM1 | 418270 | FM |   |   |   | 5000 |   |   |   |   |   |   | 2026-08-20 | A |
| 418271-CK1 | 418271 | CK | 1000 |   |   | 1000 |   | RARITAN VALLEY BANK | 021219469 | 5507318842 | CD26-0846 | DT | 2026-08-20 | A |
| 418272-FM1 | 418272 | FM |   |   |   | 15000 |   |   |   |   |   |   | 2026-08-20 | A |
| 409338-CR1 | 409338 | CR | 7500 |   |   | 7500 | 21 | BUFFALO BAYOU BANK | 113027640 | 2093316485 | CD26-0842 | DT | 2026-08-20 | A |
| 418273-FM1 | 418273 | FM |   |   |   | 11500 |   |   |   |   |   |   | 2026-08-20 | A |
| 418274-FM1 | 418274 | FM |   |   |   | 3000 |   |   |   |   |   |   | 2026-08-20 | A |
| 418275-CK1 | 418275 | CK | 2500 |   |   | 2500 |   | NEW RIVER BANK | 067018637 | 3316702284 | CD26-0845 | DT | 2026-08-20 | A |
| 418276-CK1 | 418276 | CK | 1500 |   |   | 1500 |   | CASCO SAVINGS BANK | 211275187 | 1004729385 | CD26-0847 | DT | 2026-08-20 | A |
| 418277-FM1 | 418277 | FM |   |   |   | 10000 |   |   |   |   |   |   | 2026-08-20 | A |
| 418277-CR1 | 418277 | CR | 5000 |   |   | 5000 | 14 | PINES COMMUNITY BANK | 067013441 | 6105588217 | CD26-0849 | DT | 2026-08-20 | A |

**Sheet: Deposits**

| RECEIPT\_NO | ACCOUNT\_NO | METHOD | RECEIVED\_DATE | AMOUNT\_USD | ORIGINATOR | BANK\_REF | CCY\_REVIEW |
|---|---|---|---|---|---|---|---|
| T26-3318 | 418266-FM1 | PC | 2026-08-03 | 5000 | DENISE M KOWALCZYK | CK 1174 | N |
| T26-3334 | 418261-FM1 | WR | 2026-08-07 | 8000 | WILLIAM J TRASK | FT260807004412 | N |
| T26-3342 | 418263-FM1 | WR | 2026-08-10 | 6000 | HAROLD E OR DOREEN F PRUITT | FT260810001175 | N |
| T26-3342 | 418264-FM1 | WR | 2026-08-10 | 4000 | HAROLD E OR DOREEN F PRUITT | FT260810001175 | N |
| T26-3355 | 418262-FM1 | WR | 2026-08-12 | 9972.5 | COLETTE A MARCHAND | FT260812002290 | N |
| T26-3358 | 418274-FM1 | CC | 2026-08-12 | 3000 | REMITTER THOMAS C OKAFOR | CC 31180064 | N |
| T26-3361 | 418272-FM1 | WR | 2026-08-13 | 9000 | LUIS ALBERTO MENDOZA FERRER | FT260813000317 | N |
| T26-3370 | 418270-FM1 | WR | 2026-08-14 | 5000 | STEPHEN P O'ROURKE | FT260814001064 | N |
| T26-3371 | 418277-FM1 | CA | 2026-08-14 | 10000 | DOMINIC FERRANTE | DESK 0419 | N |
| T26-3373 | 418272-FM1 | WR | 2026-08-14 | 6000 | LUIS A MENDOZA FERRER | FT260814003316 | N |
| T26-3380 | 418267-FM1 | CA | 2026-08-17 | 12000 | ROBERT L JOHNSON | DESK 0423 | Y |
| T26-3386 | 418268-FM1 | WR | 2026-08-18 | 20000 | KENJI WATANABE | FT260818000209 | N |
| T26-3388 | 418273-FM1 | CA | 2026-08-18 | 6000 | ROSALIND J GREER | DESK 0426 | Y |
| T26-3391 | 418273-FM1 | CA | 2026-08-18 | 5500 | ROSALIND J GREER | DESK 0428 | Y |

**Sheet: Pended**

| APP\_NO | LAST\_NAME | FIRST\_NAME | PATRON\_NO | ACCT\_TYPE | AMOUNT\_USD | RECEIPT\_NO | REASON | CLEARS\_WHEN | OWNER |
|---|---|---|---|---|---|---|---|---|---|
| AB0822-010 | FITCH | GERALD | 377502 | FM | 3000 | T26-3347 | EX | COMPLIANCE TO ADVISE | COMPLIANCE, A. OBRIEN |
| AB0822-012 | O'ROURKE | STEPHEN | 418270 | CR | 15000 |   | AU | VP CASINO OPERATIONS, A. HUNT, SIGNS CD26-0848. OUT UNTIL 2026-08-24, AFTER EMBARKATION | CASINO CREDIT, D. TANAKA |
| AB0822-013 | RAGHUNATHAN | PRIYA | 418271 | FM | 7500 | T26-3379 | TP | COMPLIANCE CLEARS THE RAGHUNATHAN DENTAL ASSOCIATES LLC WIRE, OR TREASURY CREDITS FUNDS FROM THE GUEST'S OWN ACCOUNT | COMPLIANCE, A. OBRIEN |
| AB0822-016 | EISENHAUER | WALTER |   | FM | 4000 | T26-3348 | ID | GUEST SHOWS A CURRENT GOVERNMENT PHOTO ID. LICENSE ON FILE EXPIRED 2026-08-14. CHECK IS VERIFIED | CAGE, PORTMIAMI |
| AB0822-016 | EISENHAUER | WALTER |   | CK | 1000 |   | ID | GUEST SHOWS A CURRENT GOVERNMENT PHOTO ID. LICENSE ON FILE EXPIRED 2026-08-14. CD26-0844 IS APPROVED | CAGE, PORTMIAMI |
| AB0822-018 | OKAFOR | THOMAS | 418274 | CR | 5000 |   | DE | DECLINED, CD26-0843. CLOSED, NOTHING TO CLEAR | CASINO CREDIT, D. TANAKA |
| AB0822-020 | CARROW | EDMUND |   | FM | 10000 |   | NR | TREASURY CREDITS A WIRE FROM THE GUEST'S OWN ACCOUNT. NOTHING RECEIVED THROUGH 2026-08-18 | HOST, LA |
| AB0822-021 | PELLETIER | JOANNE | 418276 | FM | 4000 | T26-3352 | UC | CHECK 2086, DEPOSITED 2026-08-12, IS GOOD ON 2026-08-26, THE 10TH BUSINESS DAY, IF NOT RETURNED | TREASURY, L. MORETTI |

## AB0822-01\_Window\_Sheet.pdf

[Open the file](output/AB0822-01_Window_Sheet.pdf) · PDF, 40 KB

```
--- page 1 of 2 ---
Antilla Breeze: casino accounts window sheet
Batch AB0822-01
Sailing AB260822     Embarks Saturday, August 22, 2026
Prepared by TM, August 20, 2026
Cage use only. Keep out of guests' sight.  Amounts in U.S. dollars, as of the August 20 load.  TTO = this trip only.
Page 1 of 2
Open accounts (19 guests): Baptiste to Raghunathan
Guest
Patron no.
State-
room
Front money
available
Credit
available
Check
cashing limit
Marker
days
ID to
ask for
Host
Notes
Baptiste, Yolanda
418269
9021
–
$25,000
–
30
Driver
license
CW
Broussard, Tamika
409338
6144
–
$7,500
$1,000
already open
21
Driver
license
CW
Check cashing already open,
account 409338-CK1.
Ferrante, Dominic
goes by Nick
418277
6230
$10,000
$5,000
–
14
Driver
license
LA
Credit approved at $5,000.
Questions go to Casino Credit.
Greer, Rosalind
goes by Roz
418273
4205
$11,500
–
–
–
Driver
license
CW
Johnson, Robert
goes by Rob
418267
5233
$12,000
–
–
–
Driver
license
LA
Other Robert Johnsons are on
file. Use this patron no. only.
Kowalczyk, Denise
418266
4127
$5,000
–
$1,000
–
Driver
license
CW
Marchand, Colette
418262
8116
$9,972.50
–
–
–
Passport
LA
Wired $10,000. A bank fee
came off before it reached us.
Mendoza Ferrer, Luis
418272
9107
$15,000
–
–
–
Passport
LA
Okafor, Thomas
goes by Tom
418274
3316
$3,000
–
–
–
Driver
license
LA
Casino credit: see Not open
list.
O'Rourke, Stephen
goes by Steve
418270
7158
$5,000
–
–
–
Driver
license
CW
Front money only. Casino
credit: see Not open list.
Pelletier, Joanne
goes by Jo
418276
5122
–
–
$1,500
–
Driver
license
CW
Check cashing only. Front
money: see Not open list.
Pruitt, Doreen
418264
6218
$4,000
–
–
–
Driver
license
CW
Husband Harold has his own
account. Keep them separate.
Pruitt, Harold
goes by Hal
418263
6218
$6,000
–
$1,500
–
Driver
license
CW
Wife Doreen has her own
account. Keep them separate.
Raghunathan, Priya
418271
8054
–
–
$1,000
–
Passport
LA
Check cashing only. Front
money: see Not open list.

--- page 2 of 2 ---
Antilla Breeze: casino accounts window sheet
Batch AB0822-01
Sailing AB260822     Embarks Saturday, August 22, 2026
Prepared by TM, August 20, 2026
Cage use only. Keep out of guests' sight.  Amounts in U.S. dollars, as of the August 20 load.  TTO = this trip only.
Page 2 of 2
Open accounts, continued: Restrepo Cano to Watanabe
Guest
Patron no.
State-
room
Front money
available
Credit
available
Check
cashing limit
Marker
days
ID to
ask for
Host
Notes
Restrepo Cano, Andrés
goes by Andy
418265
9004
–
$10,000
7,500 + 2,500 TTO
–
21
Passport
LA
The $2,500 is this trip only
(TTO). It ends Aug 27.
Salgado-Whitfield,
Beatriz
goes by Bea
418275
7211
–
–
$2,500
–
Passport
CW
Trask, William
goes by Bill
418261
7042
$8,000
–
$1,000
–
Driver
license
CW
Vance, Marisol
goes by Mari
402917
6075
–
$5,000
–
14
Driver
license
LA
On file before as Marisol
Quintero. ID is in Vance.
Watanabe, Kenji
goes by Ken
418268
9012
$20,000
–
–
–
Passport
LA
Not open (7 guests): do not pay out or issue against these
Guest
State-
room
Account not open
What to tell the guest or ask for
Carrow, Edmund
8120
Front money
Wire had not arrived by Aug 18. Ask for the bank's wire confirmation and pass it to host LA.
Eisenhauer, Walter
5018
Front money
Check cashing
The license we saw expired Aug 14. Ask for a current government photo ID and send it to the
PortMiami cage. Nothing opens until PortMiami confirms.
Fitch, Gerald
4310
Front money
Refer to cage supervisor.
Okafor, Thomas
3316
Casino credit
Refer to cage supervisor.
O'Rourke, Stephen
7158
Casino credit
Waiting for a final approval, not expected before Mon Aug 24. No markers until PortMiami
confirms. Front money is open.
Pelletier, Joanne
5122
Front money
Personal check is not good until Wed Aug 26. No front money until PortMiami confirms.
Check cashing is open.
Raghunathan, Priya
8054
Front money
The wire came from a business account and is under review. No front money until
PortMiami confirms. Check cashing is open.
```
