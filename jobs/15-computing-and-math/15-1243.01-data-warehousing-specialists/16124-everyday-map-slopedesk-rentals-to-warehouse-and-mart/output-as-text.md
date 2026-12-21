# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## STTM-027\_SlopeDesk\_EDW\_SNS.xlsx

[Open the file](output/STTM-027_SlopeDesk_EDW_SNS.xlsx) · Excel workbook, 32 KB

**Sheet: Cover**

| Source-to-Target Mapping |   |   |   |
|---|---|---|---|
| Cimarron Divide Mountain Resorts, Enterprise Data Services. Form DS-FRM-007, rev. 4 |   |   |   |
| Document ID | STTM-027 |   |   |
| Title | SlopeDesk (Brazos Ridge) to EDW and Snowsports Services mart |   |   |
| Request no. | DSR-2026-1184 |   |   |
| Source system and code | SlopeDesk release 7.4 (SLPD) |   |   |
| Source tables | CUSTOMER, ITEM, TKT, TKT\_LINE. SHOP is released but not read (sheet 5) |   |   |
| Warehouse tables | edw.DIM\_GUEST, edw.DIM\_PRODUCT, edw.FACT\_SALES\_LINE |   |   |
| Mart tables | sns.DAILY\_REVENUE, sns.GUEST\_SEASON |   |   |
| Version | 1.0 |   |   |
| Status (Draft / For review / Approved) | For review |   |   |
| Prepared by |   |   |   |
| Prepared date | 2026-12-11 |   |   |
| Approver | Nicholas Austin, Data Architect |   |   |
| Revision history |   |   |   |
| Version | Date | Author | Change |
| 1.0 | 2026-12-11 |   | First version, for review |

**Sheet: 1 Table Map**

| Target table | Load order | Grain (one row per ...) | Driving source table | Other source or lookup tables and join conditions | Row filter | Load method (key used to match rows) |
|---|---|---|---|---|---|---|
| DIM\_GUEST | 1 | Version of a guest (GUEST\_NK + EFF\_START\_DTTM). SlopeDesk customer = guest. | CUSTOMER c | LEFT JOIN CUSTOMER m ON m.MERGED\_TO\_ID = c.CUST\_ID (duplicates merged into c, for FIRST\_SEEN\_DT only; take the minimum, do not multiply rows)<br>LEFT JOIN edw.REF\_COUNTRY rc ON rc.ISO\_ALPHA3\_CD = UPPER(TRIM(c.COUNTRY))<br>Sheet 4 for GUEST\_TYPE\_CD | c.CUST\_ID &lt;&gt; 1 (walk-in account)<br>AND c.MERGED\_TO\_ID IS NULL (merged away)<br>No date filter: customers load in full (D-1). | Type 2 merge on GUEST\_NK. Compare mapped values, treating NULL as a value. UPDATED\_UTC alone is not a reason for a new version, since it moves on any change.<br>- Not found: insert first version.<br>- Any T2 column differs: end the current version, insert a new one.<br>- T1 column differs: … |
| DIM\_PRODUCT | 2 | SlopeDesk item (PRODUCT\_NK) | ITEM i | LEFT JOIN edw.REF\_PRODUCT\_CATEGORY pc ON pc.PRODUCT\_CATEGORY\_CD = the category from sheet 4<br>Sheet 4 for PRODUCT\_CATEGORY\_CD, AGE\_GROUP\_CD, UNIT\_OF\_MEASURE\_CD | i.CLASS\_CODE &lt;&gt; 'DEP' (gear deposit, D-4)<br>Inactive items are loaded. 52 of the 53 items in the extract pass. | Type 1 merge on PRODUCT\_NK.<br>- Not found: insert.<br>- Any value differs: overwrite.<br>- No deletes. |
| FACT\_SALES\_LINE | 3 | Line of a SlopeDesk ticket (SOURCE\_SYSTEM\_CD + TRANSACTION\_NBR + TRANSACTION\_LINE\_NBR) | TKT\_LINE l | INNER JOIN TKT t ON t.TKT\_ID = l.TKT\_ID<br>LEFT JOIN ITEM i ON i.ITEM\_ID = l.ITEM\_ID (for UOS\_CODE)<br>LEFT JOIN CUSTOMER r ON r.CUST\_ID = COALESCE(l.RENTER\_CUST\_ID, t.CUST\_ID)<br>LEFT JOIN CUSTOMER b ON b.CUST\_ID = t.CUST\_ID<br>LEFT JOIN edw.DIM\_GUEST gu ON gu.GUEST\_NK = CONCAT('SLPD\|', … | t.OPENED\_UTC &gt;= '2023-11-01 06:00:00' (November 1, 2023, midnight in America/Denver; D-1)<br>AND t.SHOP\_ID &lt;&gt; 99 (training shop, D-1)<br>AND t.STATUS &lt;&gt; 'Q' (quotes, D-2)<br>AND l.LINE\_TYPE &lt;&gt; 'D' (deposits, D-4)<br>Void tickets and cancelled lines are loaded. A failed lookup … | Merge on SOURCE\_SYSTEM\_CD, TRANSACTION\_NBR, TRANSACTION\_LINE\_NBR.<br>- Not found: insert.<br>- Found: overwrite every column except SALES\_LINE\_SK. This is how BOOKED becomes POSTED or VOIDED.<br>- No deletes.<br>First run: every ticket that passes the filter.<br>Nightly: all lines of each ticket … |
| DAILY\_REVENUE | 4 | Service date, selling location, product category and sales channel | edw.FACT\_SALES\_LINE f | INNER JOIN edw.DIM\_DATE d ON d.DATE\_KEY = f.SERVICE\_DATE\_KEY<br>INNER JOIN edw.DIM\_LOCATION o ON o.LOCATION\_SK = f.LOCATION\_SK<br>INNER JOIN edw.DIM\_PRODUCT p ON p.PRODUCT\_SK = f.PRODUCT\_SK<br>INNER JOIN edw.REF\_PRODUCT\_CATEGORY pc ON pc.PRODUCT\_CATEGORY\_CD = p.PRODUCT\_CATEGORY\_CD<br>GROUP BY … | f.LINE\_STATUS\_CD = 'POSTED'<br>AND p.PRODUCT\_LINE\_CD IN ('RENTAL', 'LESSON', 'ANCILLARY')<br>AND d.SEASON\_CD IN (current season, prior season)<br>No filter on source system, guest, employee or comp (D-11). Unknown guest lines are counted (D-12).<br>Current season = DIM\_DATE.SEASON\_CD of the … | Delete and rebuild each night, in one transaction: delete rows of the current and prior season, insert the result. Older seasons are not touched.<br>Key: SERVICE\_DATE, LOCATION\_CD, PRODUCT\_CATEGORY\_CD, SALES\_CHANNEL\_CD. |
| GUEST\_SEASON | 5 | Season, mountain and guest (GUEST\_NK, not guest version) | edw.FACT\_SALES\_LINE f | INNER JOIN edw.DIM\_GUEST g ON g.GUEST\_SK = f.GUEST\_SK (version on the line, used only to get GUEST\_NK)<br>INNER JOIN edw.DIM\_GUEST cur ON cur.GUEST\_NK = g.GUEST\_NK AND cur.CURRENT\_FLG = 'Y' (guest as of today)<br>INNER JOIN edw.DIM\_DATE d ON d.DATE\_KEY = f.SERVICE\_DATE\_KEY<br>INNER JOIN … | f.LINE\_STATUS\_CD = 'POSTED'<br>AND p.PRODUCT\_LINE\_CD IN ('RENTAL', 'LESSON', 'ANCILLARY')<br>AND d.SEASON\_CD IN (current season, prior season), as for DAILY\_REVENUE<br>AND f.GUEST\_SK &lt;&gt; -1 (Unknown guest, D-12)<br>No filter on source system, guest type, employee or comp (D-11). Use GUEST\_SK, … | Delete and rebuild each night, in one transaction: delete rows of the current and prior season, insert the result. Older seasons are not touched.<br>Key: SEASON\_CD, MOUNTAIN\_CD, GUEST\_NK. |

**Sheet: 2 Source to EDW**

| No. | Target table | Target column | Target type | Null? | Source table | Source column(s) | Source type | Map type | Rule | Default when source is blank or code is unknown | Change handling (Key / T1 / T2 / Fact) | Example source value | Example target value | Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | DIM\_GUEST | GUEST\_SK | BIGINT | N | None | None | None | System | Next value of edw.SEQ\_GUEST for each new row (new guest or new version). | None | Key | Set at load | Set at load (row SLPD\|38656) | DS-STD-007 2.3 |
| 2 | DIM\_GUEST | GUEST\_NK | VARCHAR(40) | N | CUSTOMER | CUST\_ID | INTEGER | Transform | 'SLPD\|' + CUST\_ID as text. | Never blank in SlopeDesk | Key | 38656 | SLPD\|38656 | DS-STD-007 2.1 |
| 3 | DIM\_GUEST | SOURCE\_SYSTEM\_CD | VARCHAR(4) | N | None | None | None | Constant | 'SLPD' | None | Key | None | SLPD | REF\_SOURCE\_SYSTEM |
| 4 | DIM\_GUEST | LAST\_NM | VARCHAR(80) | N | CUSTOMER | CUST\_NAME | VARCHAR(80) | Transform | Text before the first comma. If there is no comma, the whole name. Trim, upper case. | 'UNKNOWN' if nothing is left before the comma | T1 | Archuleta, Mateo | ARCHULETA | DS-STD-007 5.1, 5.2 |
| 5 | DIM\_GUEST | FIRST\_NM | VARCHAR(60) | Y | CUSTOMER | CUST\_NAME | VARCHAR(80) | Transform | Everything after the first comma. Trim, upper case, cut to 60 characters. If there is no comma, NULL. | NULL | T1 | Archuleta, Mateo | MATEO | DS-STD-007 5.1, 5.2 |
| 6 | DIM\_GUEST | EMAIL\_ADDR | VARCHAR(80) | Y | CUSTOMER | EMAIL | VARCHAR(80) | Transform | Trim, lower case. Empty string becomes NULL. | NULL | T1 | (blank) | NULL | DS-STD-007 5.1 |
| 7 | DIM\_GUEST | PHONE\_NBR | VARCHAR(20) | Y | CUSTOMER | PHONE | VARCHAR(24) | Transform | Remove every character that is not a digit. If 11 digits remain and the first is 1, drop the 1. Anything else keeps all its digits, so foreign numbers keep the country code (+52 614 555 0108 becomes 526145550108). If no digits remain, NULL. | NULL | T1 | (blank) | NULL | DS-STD-007 5.3 |
| 8 | DIM\_GUEST | CITY\_NM | VARCHAR(40) | Y | CUSTOMER | CITY | VARCHAR(40) | Transform | Trim, upper case. Empty string becomes NULL. | NULL | T2 | Chama | CHAMA | DS-STD-007 5.1 |
| 9 | DIM\_GUEST | STATE\_PROV\_CD | VARCHAR(3) | Y | CUSTOMER | STATE\_PROV | VARCHAR(3) | Transform | Trim, upper case. Empty string becomes NULL. | NULL | T2 | NM | NM | DS-STD-007 5.1 |
| 10 | DIM\_GUEST | POSTAL\_CD | VARCHAR(12) | Y | CUSTOMER | POSTAL<br>COUNTRY | VARCHAR(12)<br>CHAR(3) | Transform | If the COUNTRY\_CD worked out for this row is 'US' (a blank COUNTRY counts as US): first 5 characters of the trimmed value. Any other country: trimmed value, otherwise unchanged. | NULL | T2 | POSTAL 87520-0218; COUNTRY USA | 87520 | DS-STD-007 5.3 |
| 11 | DIM\_GUEST | COUNTRY\_CD | CHAR(2) | N | CUSTOMER | COUNTRY | CHAR(3) | Lookup | If COUNTRY is blank: 'US' (SlopeDesk's installation default). Otherwise REF\_COUNTRY.COUNTRY\_CD where ISO\_ALPHA3\_CD = UPPER(TRIM(COUNTRY)). | Blank: 'US'. Code not in REF\_COUNTRY: 'ZZ' | T2 | USA | US | DS-STD-007 6.1; REF\_COUNTRY |
| 12 | DIM\_GUEST | BIRTH\_YR\_NBR | SMALLINT | Y | CUSTOMER | BIRTH\_DT | DATE | Transform | YEAR(BIRTH\_DT). The full date is not to be stored in the warehouse. | NULL | T1 | 2011-07-22 | 2011 | DS-STD-007 7.1 |
| 13 | DIM\_GUEST | GUEST\_TYPE\_CD | VARCHAR(10) | N | CUSTOMER | CUST\_TYPE | CHAR(1) | Crosswalk | Translate CUST\_TYPE through sheet 4. Local resident card (L) is PUBLIC. | 'UNKNOWN' | T2 | L | PUBLIC | D-8; DS-STD-007 6.1; REF\_GUEST\_TYPE |
| 14 | DIM\_GUEST | HOUSEHOLD\_NK | VARCHAR(40) | Y | CUSTOMER | HOUSEHOLD\_ID | INTEGER | Transform | 'SLPD\|' + HOUSEHOLD\_ID as text. If HOUSEHOLD\_ID is blank, NULL (no prefix on its own). | NULL | T1 | 4410 | SLPD\|4410 | DS-STD-007 2.1 |
| 15 | DIM\_GUEST | EMAIL\_OPT\_IN\_FLG | CHAR(1) | N | CUSTOMER | EMAIL\_OPT | SMALLINT | Transform | 1 = 'Y'. 0 = 'N'. Blank (never asked) = 'N'. | 'N' | T1 | (blank) | N | DS-STD-007 5.4 |
| 16 | DIM\_GUEST | PASS\_MEDIA\_NBR | VARCHAR(24) | Y | None | None | None | No source | NULL. Axis supplies this number. SlopeDesk does not hold it, and TKT\_LINE.ASSET\_TAG is a tag on rental gear, not a pass. | NULL | T1 | None | NULL | Table script |
| 17 | DIM\_GUEST | FIRST\_SEEN\_DT | DATE | N | CUSTOMER | CREATED\_UTC<br>MERGED\_TO\_ID | TIMESTAMP<br>INTEGER | Transform | Earliest CREATED\_UTC among this customer's own row and all rows merged into it (MERGED\_TO\_ID = this CUST\_ID), converted to mountain time, date part only.<br>CAST(MIN(CREATED\_UTC) AT TIME ZONE 'UTC' AT TIME ZONE 'Mountain Standard Time' AS DATE) (SQL Server's name for America/Denver, daylight saving … | Never blank in SlopeDesk | T1 | 2024-12-14 18:04:10 | 2024-12-14 | DS-STD-007 3.1; table script. Counting merged rows is a rule of this document |
| 18 | DIM\_GUEST | EFF\_START\_DTTM | DATETIME2(0) | N | CUSTOMER | UPDATED\_UTC | TIMESTAMP | System | First version of a guest: 1900-01-01 00:00:00.<br>Later version (a T2 column changed): UPDATED\_UTC AT TIME ZONE 'UTC' AT TIME ZONE 'Mountain Standard Time'. Cast the extract's text to DATETIME2(0) first. | None | T2 | First version | 1900-01-01 00:00:00 | DS-STD-007 3.3 |
| 19 | DIM\_GUEST | EFF\_END\_DTTM | DATETIME2(0) | N | CUSTOMER | UPDATED\_UTC | TIMESTAMP | System | Current version: 9999-12-31 23:59:59.<br>When a later version is added, set the earlier one to the later version's EFF\_START\_DTTM less 1 second.<br>Guest merged away after it was loaded: see Load method on sheet 1. | None | T2 | Current version | 9999-12-31 23:59:59 | DS-STD-007 3.3 |
| 20 | DIM\_GUEST | CURRENT\_FLG | CHAR(1) | N | None | None | None | System | 'Y' on the version with EFF\_END\_DTTM 9999-12-31 23:59:59, 'N' on all others. | None | T2 | Current version | Y | DS-STD-007 3.3 |
| 21 | DIM\_GUEST | LOAD\_BATCH\_ID | INT | N | None | None | None | System | Set by the ETL framework. | None | T1 | Set at load | Set at load | Table script |
| 22 | DIM\_GUEST | LOAD\_DTTM | DATETIME2(0) | N | None | None | None | System | Set by the ETL framework. | None | T1 | Set at load | Set at load | Table script |
| 23 | DIM\_PRODUCT | PRODUCT\_SK | BIGINT | N | None | None | None | System | Next value of edw.SEQ\_PRODUCT for each new product. Unchanged on update. | None | Key | Set at load | Set at load (row SLPD\|1016) | DS-STD-007 2.3 |
| 24 | DIM\_PRODUCT | PRODUCT\_NK | VARCHAR(40) | N | ITEM | ITEM\_ID | INTEGER | Transform | 'SLPD\|' + ITEM\_ID as text. | Never blank in SlopeDesk | Key | 1016 | SLPD\|1016 | DS-STD-007 2.1 |
| 25 | DIM\_PRODUCT | SOURCE\_SYSTEM\_CD | VARCHAR(4) | N | None | None | None | Constant | 'SLPD' | None | Key | None | SLPD | REF\_SOURCE\_SYSTEM |
| 26 | DIM\_PRODUCT | SOURCE\_SKU\_CD | VARCHAR(20) | N | ITEM | SKU | VARCHAR(16) | Transform | Trim, upper case. | Never blank in SlopeDesk | T1 | R-SKPF-T | R-SKPF-T | DS-STD-007 5.1 |
| 27 | DIM\_PRODUCT | PRODUCT\_DESC | VARCHAR(80) | N | ITEM | ITEM\_DESC | VARCHAR(60) | Direct | Trim. Keep the case of the source. | Never blank in SlopeDesk | T1 | Performance Ski Package, Teen | Performance Ski Package, Teen | DS-STD-007 5.1 |
| 28 | DIM\_PRODUCT | PRODUCT\_CATEGORY\_CD | VARCHAR(12) | N | ITEM | CLASS\_CODE<br>AGE\_GRP | VARCHAR(4)<br>CHAR(1) | Crosswalk | Translate CLASS\_CODE through sheet 4. For group lessons and First-Timer (GRPF, GRPH, GRP, FTM) AGE\_GRP decides: A, S or T = LSN\_GRP\_ADT; J or C = LSN\_GRP\_CHD. Do not use DEPT\_CODE or the description. | 'UNKNOWN' | T1 | CLASS\_CODE SKPF; AGE\_GRP T | SKI\_PKG\_PRF | D-7; DS-STD-007 6.1, 6.2; REF\_PRODUCT\_CATEGORY |
| 29 | DIM\_PRODUCT | PRODUCT\_LINE\_CD | VARCHAR(10) | N | ITEM | CLASS\_CODE<br>AGE\_GRP | VARCHAR(4)<br>CHAR(1) | Lookup | REF\_PRODUCT\_CATEGORY.PRODUCT\_LINE\_CD for the PRODUCT\_CATEGORY\_CD set on this row. | 'UNKNOWN' (the line of category UNKNOWN) | T1 | Category SKI\_PKG\_PRF | RENTAL | REF\_PRODUCT\_CATEGORY |
| 30 | DIM\_PRODUCT | AGE\_GROUP\_CD | VARCHAR(8) | N | ITEM | AGE\_GRP | CHAR(1) | Crosswalk | Translate AGE\_GRP through sheet 4. Blank means any age in SlopeDesk, so it becomes ALL. | Blank: 'ALL'. Unrecognized code: 'UNKNOWN' | T1 | T | YOUTH | DS-STD-007 6.1; REF\_AGE\_GROUP |
| 31 | DIM\_PRODUCT | UNIT\_OF\_MEASURE\_CD | VARCHAR(8) | N | ITEM | UOS\_CODE | CHAR(3) | Crosswalk | Translate UOS\_CODE through sheet 4. | 'UNKNOWN' | T1 | DAY | DAY | DS-STD-007 6.1; REF\_UNIT\_OF\_MEASURE |
| 32 | DIM\_PRODUCT | LIST\_PRICE\_AMT | DECIMAL(12,2) | Y | ITEM | LIST\_PRICE\_CENTS | INTEGER | Transform | LIST\_PRICE\_CENTS / 100.0, 2 decimals. A price of 0 in SlopeDesk is carried as 0.00 (item 1070, priced when charged). | Never blank in SlopeDesk | T1 | 5800 | 58.00 | DS-STD-007 4.1 |
| 33 | DIM\_PRODUCT | STD\_COST\_AMT | DECIMAL(12,2) | Y | None | None | None | No source | NULL. SlopeDesk holds no item cost. Do not write 0. | NULL | T1 | None | NULL | DS-STD-007 4.1 |
| 34 | DIM\_PRODUCT | TAXABLE\_FLG | CHAR(1) | N | ITEM | TAXABLE | SMALLINT | Transform | 1 = 'Y'. 0 = 'N'. | Never blank in SlopeDesk | T1 | 1 | Y | DS-STD-007 5.4 |
| 35 | DIM\_PRODUCT | ACTIVE\_FLG | CHAR(1) | N | ITEM | ACTIVE\_YN | CHAR(1) | Direct | Trim. Already Y or N. Retired items are loaded with N, because old tickets point to them. | Never blank in SlopeDesk | T1 | Y | Y | D-1; DS-STD-007 5.4 |
| 36 | DIM\_PRODUCT | LOAD\_BATCH\_ID | INT | N | None | None | None | System | Set by the ETL framework. | None | T1 | Set at load | Set at load | Table script |
| 37 | DIM\_PRODUCT | LOAD\_DTTM | DATETIME2(0) | N | None | None | None | System | Set by the ETL framework. | None | T1 | Set at load | Set at load | Table script |
| 38 | FACT\_SALES\_LINE | SALES\_LINE\_SK | BIGINT | N | None | None | None | System | Next value of edw.SEQ\_SALES\_LINE for each new row. Unchanged on update. | None | Key | Set at load | Set at load (410433, line 2) | DS-STD-007 2.3 |
| 39 | FACT\_SALES\_LINE | SOURCE\_SYSTEM\_CD | VARCHAR(4) | N | None | None | None | Constant | 'SLPD' | None | Key | None | SLPD | REF\_SOURCE\_SYSTEM |
| 40 | FACT\_SALES\_LINE | TRANSACTION\_NBR | VARCHAR(20) | N | TKT | TKT\_ID | INTEGER | Direct | TKT\_ID as text, no prefix. Do not use TKT\_NO: it restarts in each shop every November 1. | Never blank in SlopeDesk | Key | 410433 | 410433 | DS-STD-007 2.2; table script |
| 41 | FACT\_SALES\_LINE | TRANSACTION\_LINE\_NBR | SMALLINT | N | TKT\_LINE | LINE\_NO | SMALLINT | Direct | LINE\_NO. | Never blank in SlopeDesk | Key | 2 | 2 | Table script |
| 42 | FACT\_SALES\_LINE | RECEIPT\_NBR | VARCHAR(20) | Y | TKT | TKT\_NO | VARCHAR(10) | Direct | Trim. Text, so leading zeros stay. | Never blank in SlopeDesk | Fact | 00441 | 00441 | Table script |
| 43 | FACT\_SALES\_LINE | TRANSACTION\_TYPE\_CD | VARCHAR(8) | N | TKT | TKT\_TYPE | CHAR(1) | Crosswalk | Translate TKT\_TYPE through sheet 4. | 'UNKNOWN' | Fact | S | SALE | REF\_TRANSACTION\_TYPE |
| 44 | FACT\_SALES\_LINE | LINE\_TYPE\_CD | VARCHAR(8) | N | TKT\_LINE | LINE\_TYPE | CHAR(1) | Crosswalk | Translate LINE\_TYPE through sheet 4. Deposit lines (D) are not loaded. | 'UNKNOWN' | Fact | I | ITEM | D-4; REF\_LINE\_TYPE |
| 45 | FACT\_SALES\_LINE | LINE\_STATUS\_CD | VARCHAR(8) | N | TKT<br>TKT\_LINE | TKT.STATUS<br>TKT\_LINE.LINE\_STATUS | CHAR(1)<br>CHAR(1) | Crosswalk | Translate the pair through sheet 4. In this order:<br>1. STATUS = 'V' or LINE\_STATUS = 'X': VOIDED.<br>2. STATUS = 'B': BOOKED.<br>3. STATUS = 'O' or 'C': POSTED.<br>Quotes (Q) are not loaded. Voided lines keep the amounts SlopeDesk shows. | 'UNKNOWN' | Fact | STATUS O; LINE\_STATUS A | POSTED | D-2, D-3; REF\_LINE\_STATUS |
| 46 | FACT\_SALES\_LINE | SALES\_CHANNEL\_CD | VARCHAR(10) | N | TKT | BOOK\_SRC | VARCHAR(4) | Crosswalk | Translate BOOK\_SRC through sheet 4. | 'UNKNOWN' | Fact | WALK | ONSITE | DS-STD-007 6.1; REF\_SALES\_CHANNEL |
| 47 | FACT\_SALES\_LINE | SALE\_DTTM | DATETIME2(0) | N | TKT | OPENED\_UTC | TIMESTAMP | Transform | CAST(OPENED\_UTC AT TIME ZONE 'UTC' AT TIME ZONE 'Mountain Standard Time' AS DATETIME2(0)) (SQL Server's name for America/Denver, daylight saving included). The extract delivers OPENED\_UTC as text; cast it to DATETIME2(0) first. | Never blank in SlopeDesk | Fact | 2026-12-06 00:20:53 | 2026-12-05 17:20:53 | DS-STD-007 3.1 |
| 48 | FACT\_SALES\_LINE | SALE\_DATE\_KEY | INT | N | TKT | OPENED\_UTC | TIMESTAMP | Transform | Date part of SALE\_DTTM (mountain time, not UTC) as integer YYYYMMDD. | Never blank in SlopeDesk | Fact | 2026-12-06 00:20:53 | 20261205 | DS-STD-007 3.1, 3.2 |
| 49 | FACT\_SALES\_LINE | SERVICE\_DATE\_KEY | INT | N | TKT\_LINE<br>TKT | TKT\_LINE.START\_DT<br>TKT.OPENED\_UTC<br>TKT.TKT\_TYPE | DATE<br>TIMESTAMP<br>CHAR(1) | Transform | Refund (TKT\_TYPE = 'R'): same value as SALE\_DATE\_KEY, the mountain date the refund was issued. Do not use START\_DT, which is copied from the original ticket.<br>All other tickets: START\_DT as integer YYYYMMDD. START\_DT is already a local date; do not convert it.<br>Multi-day rentals and programs … | Never blank in SlopeDesk | Fact | START\_DT 2026-12-06; TKT\_TYPE S | 20261206 | D-5, D-6; DS-STD-007 3.2 |
| 50 | FACT\_SALES\_LINE | LOCATION\_SK | INT | N | TKT | SHOP\_ID | INTEGER | Lookup | Crosswalk SHOP\_ID to LOCATION\_CD (sheet 4), then DIM\_LOCATION.LOCATION\_SK on LOCATION\_CD. | -1 | Fact | 1 | BR-RNT-BASE | D-9; DS-STD-007 2.3, 8 |
| 51 | FACT\_SALES\_LINE | PRODUCT\_SK | BIGINT | N | TKT\_LINE | ITEM\_ID | INTEGER | Lookup | DIM\_PRODUCT.PRODUCT\_SK where PRODUCT\_NK = 'SLPD\|' + ITEM\_ID as text. | -1 | Fact | 1016 | SLPD\|1016 | DS-STD-007 2.3 |
| 52 | FACT\_SALES\_LINE | GUEST\_SK | BIGINT | N | TKT\_LINE<br>TKT<br>CUSTOMER | TKT\_LINE.RENTER\_CUST\_ID<br>TKT.CUST\_ID<br>CUSTOMER.MERGED\_TO\_ID<br>TKT.OPENED\_UTC | INTEGER<br>INTEGER<br>INTEGER<br>TIMESTAMP | Lookup | 1. Take RENTER\_CUST\_ID. If it is blank, take TKT.CUST\_ID.<br>2. If that customer's MERGED\_TO\_ID is filled, use MERGED\_TO\_ID instead.<br>3. If the number is now 1 (walk-in account): -1.<br>4. Otherwise DIM\_GUEST.GUEST\_SK where GUEST\_NK = 'SLPD\|' + the number as text and SALE\_DTTM is between … | -1 | Fact | RENTER\_CUST\_ID 38656; not merged | SLPD\|38656 | D-10; DS-STD-007 2.3, 2.4, 7.2, 7.3 |
| 53 | FACT\_SALES\_LINE | PURCHASER\_GUEST\_SK | BIGINT | N | TKT<br>CUSTOMER | TKT.CUST\_ID<br>CUSTOMER.MERGED\_TO\_ID<br>TKT.OPENED\_UTC | INTEGER<br>INTEGER<br>TIMESTAMP | Lookup | 1. Take TKT.CUST\_ID.<br>2. If that customer's MERGED\_TO\_ID is filled, use MERGED\_TO\_ID instead.<br>3. If the number is now 1 (walk-in account): -1.<br>4. Otherwise DIM\_GUEST.GUEST\_SK where GUEST\_NK = 'SLPD\|' + the number as text and SALE\_DTTM is between EFF\_START\_DTTM and EFF\_END\_DTTM, both … | -1 | Fact | CUST\_ID 20417; MERGED\_TO\_ID 38655 | SLPD\|38655 | DS-STD-007 2.3, 2.4, 7.2, 7.3 |
| 54 | FACT\_SALES\_LINE | INSTRUCTOR\_NK | VARCHAR(40) | Y | TKT\_LINE | INSTR\_ID | INTEGER | Transform | 'SLPD\|' + INSTR\_ID as text. If INSTR\_ID is blank, NULL. No lookup to HR. | NULL | Fact | (blank) | NULL | DS-STD-007 2.1; session notes, Other points |
| 55 | FACT\_SALES\_LINE | QUANTITY\_QTY | INT | N | TKT\_LINE<br>TKT | TKT\_LINE.QTY<br>TKT.TKT\_TYPE | SMALLINT<br>CHAR(1) | Transform | QTY. Multiply by -1 if TKT\_TYPE = 'R'. | Never blank in SlopeDesk | Fact | QTY 1; TKT\_TYPE S | 1 | DS-STD-007 4.2 |
| 56 | FACT\_SALES\_LINE | SERVICE\_UNITS\_QTY | DECIMAL(5,1) | N | TKT\_LINE<br>ITEM | TKT\_LINE.START\_DT<br>TKT\_LINE.END\_DT<br>ITEM.UOS\_CODE | DATE<br>DATE<br>CHAR(3) | Transform | UOS\_CODE = 'DAY': DATEDIFF(day, START\_DT, END\_DT) + 1.<br>UOS\_CODE = 'HDY': 0.5.<br>Any other unit of sale: 1, whatever the dates are.<br>Per piece: do not multiply by QTY. Positive on refunds too. | 1 | Fact | UOS\_CODE DAY; START\_DT 2026-12-06; END\_DT 2026-12-08 | 3.0 | DS-STD-007 4.2; table script |
| 57 | FACT\_SALES\_LINE | UNIT\_PRICE\_AMT | DECIMAL(12,2) | N | TKT\_LINE | UNIT\_PRICE\_CENTS | INTEGER | Transform | UNIT\_PRICE\_CENTS / 100.0, 2 decimals. Positive on refunds too. Price charged on the ticket, not the item's list price. | Never blank in SlopeDesk | Fact | 5800 | 58.00 | DS-STD-007 4.1, 4.2 |
| 58 | FACT\_SALES\_LINE | GROSS\_AMT | DECIMAL(12,2) | N | TKT\_LINE<br>TKT | TKT\_LINE.EXT\_CENTS<br>TKT.TKT\_TYPE | INTEGER<br>CHAR(1) | Transform | EXT\_CENTS / 100.0, 2 decimals. Multiply by -1 if TKT\_TYPE = 'R'. EXT\_CENTS already includes quantity and days. | Never blank in SlopeDesk | Fact | EXT\_CENTS 17400; TKT\_TYPE S | 174.00 | DS-STD-007 4.1, 4.2 |
| 59 | FACT\_SALES\_LINE | LINE\_DISCOUNT\_AMT | DECIMAL(12,2) | N | TKT\_LINE<br>TKT | TKT\_LINE.LINE\_DISC\_CENTS<br>TKT.TKT\_TYPE | INTEGER<br>CHAR(1) | Transform | LINE\_DISC\_CENTS / 100.0, 2 decimals. Multiply by -1 if TKT\_TYPE = 'R'. | Never blank in SlopeDesk | Fact | LINE\_DISC\_CENTS 1740; TKT\_TYPE S | 17.40 | DS-STD-007 4.1, 4.2 |

… (7 more rows in the original file)

**Sheet: 3 EDW to Mart**

| No. | Target table | Target column | Target type | Null? | EDW table | EDW column(s) | Map type | Rule | Aggregation | Reference |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | DAILY\_REVENUE | SERVICE\_DATE | DATE | N | DIM\_DATE | CALENDAR\_DATE | Lookup | d.CALENDAR\_DATE for f.SERVICE\_DATE\_KEY. | Group by | D-5, D-6 |
| 2 | DAILY\_REVENUE | SEASON\_CD | CHAR(7) | N | DIM\_DATE | SEASON\_CD | Lookup | d.SEASON\_CD for f.SERVICE\_DATE\_KEY. Season of the service date, not of the sale date. | Group by | Table script |
| 3 | DAILY\_REVENUE | MOUNTAIN\_CD | CHAR(2) | N | DIM\_LOCATION | MOUNTAIN\_CD | Lookup | o.MOUNTAIN\_CD for f.LOCATION\_SK. | Group by | Table script |
| 4 | DAILY\_REVENUE | LOCATION\_CD | VARCHAR(12) | N | DIM\_LOCATION | LOCATION\_CD | Lookup | o.LOCATION\_CD for f.LOCATION\_SK. | Group by | Table script |
| 5 | DAILY\_REVENUE | PRODUCT\_LINE\_CD | VARCHAR(10) | N | DIM\_PRODUCT | PRODUCT\_LINE\_CD | Lookup | p.PRODUCT\_LINE\_CD for f.PRODUCT\_SK. | Group by | D-11 |
| 6 | DAILY\_REVENUE | PRODUCT\_CATEGORY\_CD | VARCHAR(12) | N | DIM\_PRODUCT | PRODUCT\_CATEGORY\_CD | Lookup | p.PRODUCT\_CATEGORY\_CD for f.PRODUCT\_SK. | Group by | D-11 |
| 7 | DAILY\_REVENUE | SALES\_CHANNEL\_CD | VARCHAR(10) | N | FACT\_SALES\_LINE | SALES\_CHANNEL\_CD | Direct | f.SALES\_CHANNEL\_CD. | Group by | Table script |
| 8 | DAILY\_REVENUE | TRANSACTION\_CNT | INT | N | FACT\_SALES\_LINE | SOURCE\_SYSTEM\_CD<br>TRANSACTION\_NBR<br>TRANSACTION\_TYPE\_CD | Transform | COUNT(DISTINCT CASE WHEN f.TRANSACTION\_TYPE\_CD = 'SALE' THEN f.SOURCE\_SYSTEM\_CD + '\|' + f.TRANSACTION\_NBR END). The source system is needed because a transaction number is unique only within its system. 0 if the group holds refunds only. | COUNT DISTINCT | Table script |
| 9 | DAILY\_REVENUE | UNITS\_SOLD\_QTY | INT | N | FACT\_SALES\_LINE | QUANTITY\_QTY | Transform | SUM(f.QUANTITY\_QTY) over sales and refunds. Refunds are already negative. | SUM | DS-STD-007 4.2 |
| 10 | DAILY\_REVENUE | RENTAL\_DAYS\_QTY | DECIMAL(9,1) | N | FACT\_SALES\_LINE<br>REF\_PRODUCT\_CATEGORY | QUANTITY\_QTY<br>SERVICE\_UNITS\_QTY<br>RENTAL\_DAY\_FLG | Transform | SUM(f.QUANTITY\_QTY \* f.SERVICE\_UNITS\_QTY) over lines with pc.RENTAL\_DAY\_FLG = 'Y'. All other lines add 0. Refunds subtract, because their QUANTITY\_QTY is negative. | SUM | DS-STD-007 4.2; REF\_PRODUCT\_CATEGORY |
| 11 | DAILY\_REVENUE | GROSS\_REVENUE\_AMT | DECIMAL(14,2) | N | FACT\_SALES\_LINE | GROSS\_AMT<br>TRANSACTION\_TYPE\_CD | Transform | SUM(f.GROSS\_AMT) over lines with f.TRANSACTION\_TYPE\_CD = 'SALE'. 0.00 if none. | SUM | Table script |
| 12 | DAILY\_REVENUE | DISCOUNT\_AMT | DECIMAL(14,2) | N | FACT\_SALES\_LINE | LINE\_DISCOUNT\_AMT<br>ALLOC\_DISCOUNT\_AMT<br>TRANSACTION\_TYPE\_CD | Transform | SUM(f.LINE\_DISCOUNT\_AMT + f.ALLOC\_DISCOUNT\_AMT) over lines with f.TRANSACTION\_TYPE\_CD = 'SALE'. 0.00 if none. | SUM | Table script |
| 13 | DAILY\_REVENUE | REFUND\_AMT | DECIMAL(14,2) | N | FACT\_SALES\_LINE | NET\_AMT<br>TRANSACTION\_TYPE\_CD | Transform | -1 × SUM(f.NET\_AMT) over lines with f.TRANSACTION\_TYPE\_CD = 'REFUND'. NET\_AMT is negative there, so the result is positive. 0.00 if none. | SUM | DS-STD-007 4.2; D-6 |
| 14 | DAILY\_REVENUE | NET\_REVENUE\_AMT | DECIMAL(14,2) | N | FACT\_SALES\_LINE | GROSS\_AMT<br>LINE\_DISCOUNT\_AMT<br>ALLOC\_DISCOUNT\_AMT<br>NET\_AMT<br>TRANSACTION\_TYPE\_CD | Transform | GROSS\_REVENUE\_AMT - DISCOUNT\_AMT - REFUND\_AMT, from the three values above. Check: equals SUM(f.NET\_AMT) for the group. | After aggregation | Table script |
| 15 | DAILY\_REVENUE | REFRESH\_DTTM | DATETIME2(0) | N | None | None | System | Set by the ETL framework. | None | Table script |
| 16 | GUEST\_SEASON | SEASON\_CD | CHAR(7) | N | DIM\_DATE | SEASON\_CD | Lookup | d.SEASON\_CD for f.SERVICE\_DATE\_KEY. Season of the service date, not of the sale date. | Group by | Table script |
| 17 | GUEST\_SEASON | MOUNTAIN\_CD | CHAR(2) | N | DIM\_LOCATION | MOUNTAIN\_CD | Lookup | o.MOUNTAIN\_CD for f.LOCATION\_SK. | Group by | Table script |
| 18 | GUEST\_SEASON | GUEST\_NK | VARCHAR(40) | N | DIM\_GUEST | GUEST\_NK | Lookup | g.GUEST\_NK for f.GUEST\_SK. All versions of a guest fall into one row. | Group by | D-10, D-12; DS-STD-007 7.4 |
| 19 | GUEST\_SEASON | GUEST\_TYPE\_CD | VARCHAR(10) | N | DIM\_GUEST | GUEST\_TYPE\_CD | Lookup | cur.GUEST\_TYPE\_CD, from the current version of the guest and not the version on the sales line. | Group by (one value per guest) | Table script |
| 20 | GUEST\_SEASON | HOME\_STATE\_PROV\_CD | VARCHAR(3) | Y | DIM\_GUEST | STATE\_PROV\_CD | Lookup | cur.STATE\_PROV\_CD, from the current version. NULL stays NULL. | Group by (one value per guest) | Table script |
| 21 | GUEST\_SEASON | HOME\_COUNTRY\_CD | CHAR(2) | N | DIM\_GUEST | COUNTRY\_CD | Lookup | cur.COUNTRY\_CD, from the current version. | Group by (one value per guest) | Table script |
| 22 | GUEST\_SEASON | FIRST\_SERVICE\_DATE | DATE | Y | DIM\_DATE<br>FACT\_SALES\_LINE | CALENDAR\_DATE<br>TRANSACTION\_TYPE\_CD | Transform | MIN(d.CALENDAR\_DATE) over lines with f.TRANSACTION\_TYPE\_CD = 'SALE'. NULL if the guest has refunds only. | MIN | Table script |
| 23 | GUEST\_SEASON | LAST\_SERVICE\_DATE | DATE | Y | DIM\_DATE<br>FACT\_SALES\_LINE | CALENDAR\_DATE<br>TRANSACTION\_TYPE\_CD | Transform | MAX(d.CALENDAR\_DATE) over lines with f.TRANSACTION\_TYPE\_CD = 'SALE'. A multi-day rental counts on its first day. NULL if the guest has refunds only. | MAX | Table script; D-5 |
| 24 | GUEST\_SEASON | VISIT\_DAY\_CNT | INT | N | FACT\_SALES\_LINE | SERVICE\_DATE\_KEY<br>TRANSACTION\_TYPE\_CD | Transform | COUNT(DISTINCT CASE WHEN f.TRANSACTION\_TYPE\_CD = 'SALE' THEN f.SERVICE\_DATE\_KEY END). A multi-day rental is one service date. 0 if the guest has refunds only. | COUNT DISTINCT | Table script; D-5 |
| 25 | GUEST\_SEASON | RENTAL\_DAYS\_QTY | DECIMAL(9,1) | N | FACT\_SALES\_LINE<br>REF\_PRODUCT\_CATEGORY | QUANTITY\_QTY<br>SERVICE\_UNITS\_QTY<br>RENTAL\_DAY\_FLG | Transform | SUM(f.QUANTITY\_QTY \* f.SERVICE\_UNITS\_QTY) over lines with pc.RENTAL\_DAY\_FLG = 'Y'. All other lines add 0. Refunds subtract, because their QUANTITY\_QTY is negative. Same as DAILY\_REVENUE. | SUM | DS-STD-007 4.2; REF\_PRODUCT\_CATEGORY |
| 26 | GUEST\_SEASON | LESSON\_CNT | INT | N | FACT\_SALES\_LINE<br>DIM\_PRODUCT | QUANTITY\_QTY<br>PRODUCT\_LINE\_CD | Transform | SUM(f.QUANTITY\_QTY) over lines with p.PRODUCT\_LINE\_CD = 'LESSON', sales and refunds. Refunds are already negative. 0 if none. | SUM | DS-STD-007 4.2; D-7 |
| 27 | GUEST\_SEASON | NET\_REVENUE\_AMT | DECIMAL(14,2) | N | FACT\_SALES\_LINE | NET\_AMT | Transform | SUM(f.NET\_AMT) over sales and refunds. Refunds are already negative. | SUM | DS-STD-007 4.2 |
| 28 | GUEST\_SEASON | REFRESH\_DTTM | DATETIME2(0) | N | None | None | System | Set by the ETL framework. | None | Table script |

**Sheet: 4 Code Crosswalk**

| Target column | Source column(s) | Source code | Source meaning | Extra condition | Target code | Target meaning | Remarks |
|---|---|---|---|---|---|---|---|
| DIM\_GUEST.GUEST\_TYPE\_CD | CUSTOMER.CUST\_TYPE | P | Public | None | PUBLIC | General public |   |
| DIM\_GUEST.GUEST\_TYPE\_CD | CUSTOMER.CUST\_TYPE | L | Local resident card | None | PUBLIC | General public | D-8. The discount shows in PROMO\_CD |
| DIM\_GUEST.GUEST\_TYPE\_CD | CUSTOMER.CUST\_TYPE | H | Season pass holder | None | PASSHOLDER | Season pass holder |   |
| DIM\_GUEST.GUEST\_TYPE\_CD | CUSTOMER.CUST\_TYPE | E | Employee or dependent | None | EMPLOYEE | Employee or dependent |   |
| DIM\_GUEST.GUEST\_TYPE\_CD | CUSTOMER.CUST\_TYPE | G | Group or school | None | GROUP | Group, school or club account |   |
| DIM\_GUEST.GUEST\_TYPE\_CD | CUSTOMER.CUST\_TYPE | V | VIP / comp | None | COMP | Complimentary / VIP |   |
| DIM\_GUEST.GUEST\_TYPE\_CD | CUSTOMER.CUST\_TYPE | (blank) | Not set | None | UNKNOWN | Not known |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SKSP | Ski pkg - Sport | None | SKI\_PKG\_STD | Ski package, standard grade |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SKPF | Ski pkg - Performance | None | SKI\_PKG\_PRF | Ski package, premium grade |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SKDM | Ski pkg - Demo | None | SKI\_PKG\_PRF | Ski package, premium grade | Demo is premium grade in REF\_PRODUCT\_CATEGORY |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SKJR | Ski pkg - Junior | None | SKI\_PKG\_STD | Ski package, standard grade |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SK1 | Ski pkg (old, one grade) | None | SKI\_PKG\_STD | Ski package, standard grade | Retired 2024, kept for history |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SBSP | Board pkg - Sport | None | SNB\_PKG | Snowboard package |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SBPF | Board pkg - Performance | None | SNB\_PKG | Snowboard package |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SBJR | Board pkg - Junior | None | SNB\_PKG | Snowboard package |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SB1 | Board pkg (old, one grade) | None | SNB\_PKG | Snowboard package | Retired 2024, kept for history |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SKO | Skis only, no boots | None | SKI\_ONLY | Skis without boots |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SBO | Board only, no boots | None | SNB\_ONLY | Snowboard without boots |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | BTS | Ski boots only | None | BOOT\_ONLY | Boots only |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | BTB | Board boots only | None | BOOT\_ONLY | Boots only |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | HLM | Helmet | None | HELMET | Helmet |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | POL | Poles only | None | ACC\_RNT | Rental accessories |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | GOG | Goggles | None | ACC\_RNT | Rental accessories |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | BIB | Bib and jacket | None | ACC\_RNT | Rental accessories |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | XCP | XC ski pkg | None | NORDIC | Nordic and snowshoe |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SSH | Snowshoes | None | NORDIC | Nordic and snowshoe |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SLA | Season lease - adult | None | SSN\_LEASE | Season lease |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | SLJ | Season lease - junior | None | SSN\_LEASE | Season lease |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | GRPF | Group lesson, full day | AGE\_GRP = A, S or T | LSN\_GRP\_ADT | Group lesson, 13 and over |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | GRPF | Group lesson, full day | AGE\_GRP = J or C | LSN\_GRP\_CHD | Group lesson, 12 and under |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | GRPF | Group lesson, full day | AGE\_GRP blank | UNKNOWN | Not classified | No such item today. Age is needed to choose the category |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | GRPH | Group lesson, half day | AGE\_GRP = A, S or T | LSN\_GRP\_ADT | Group lesson, 13 and over |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | GRPH | Group lesson, half day | AGE\_GRP = J or C | LSN\_GRP\_CHD | Group lesson, 12 and under |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | GRPH | Group lesson, half day | AGE\_GRP blank | UNKNOWN | Not classified | No such item today. Age is needed to choose the category |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | GRP | Group lesson (old) | AGE\_GRP = A, S or T | LSN\_GRP\_ADT | Group lesson, 13 and over | Retired 2024, kept for history |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | GRP | Group lesson (old) | AGE\_GRP = J or C | LSN\_GRP\_CHD | Group lesson, 12 and under | Retired 2024, kept for history |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | GRP | Group lesson (old) | AGE\_GRP blank | UNKNOWN | Not classified | No such item today. Age is needed to choose the category |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | FTM | First-Timer: lesson, beginner lift and gear, one price | AGE\_GRP = A, S or T | LSN\_GRP\_ADT | Group lesson, 13 and over | D-7. Whole price is a group lesson |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | FTM | First-Timer: lesson, beginner lift and gear, one price | AGE\_GRP = J or C | LSN\_GRP\_CHD | Group lesson, 12 and under | D-7. Whole price is a group lesson |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE<br>ITEM.AGE\_GRP | FTM | First-Timer: lesson, beginner lift and gear, one price | AGE\_GRP blank | UNKNOWN | Not classified | No such item today. Age is needed to choose the category |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | PRV1 | Private, 1 hour | None | LSN\_PRIV | Private lesson |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | PRV3 | Private, 3 hours | None | LSN\_PRIV | Private lesson |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | PRV6 | Private, all day | None | LSN\_PRIV | Private lesson |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | PVT | Private (old) | None | LSN\_PRIV | Private lesson | Retired 2024, kept for history |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | MWK | Multi-week kids program | None | LSN\_MULTI | Multi-week program |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | ADP | Adaptive lesson | None | LSN\_ADAPT | Adaptive lesson |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | TUN | Tune | None | TUNE | Tuning and waxing |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | WAX | Wax | None | TUNE | Tuning and waxing |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | DWV | Damage waiver | None | WAIVER | Damage waiver |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | LTF | Late return fee | None | FEE | Late, loss and damage fees |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | RPL | Lost or damaged gear charge | None | FEE | Late, loss and damage fees |   |
| DIM\_PRODUCT.PRODUCT\_CATEGORY\_CD | ITEM.CLASS\_CODE | DEP | Gear deposit | None | NOT LOADED | Not loaded | D-4. Item and its lines are left out |
| DIM\_PRODUCT.AGE\_GROUP\_CD | ITEM.AGE\_GRP | A | Adult, 18 to 64 | None | ADULT | Adult, 18 to 64 |   |
| DIM\_PRODUCT.AGE\_GROUP\_CD | ITEM.AGE\_GRP | S | Senior, 65 and over | None | SENIOR | Senior, 65 and over |   |
| DIM\_PRODUCT.AGE\_GROUP\_CD | ITEM.AGE\_GRP | T | Teen, 13 to 17 | None | YOUTH | Youth, 7 to 17 | Youth for age group, adult (13 and over) for group lesson category |
| DIM\_PRODUCT.AGE\_GROUP\_CD | ITEM.AGE\_GRP | J | Junior, 7 to 12 | None | YOUTH | Youth, 7 to 17 |   |
| DIM\_PRODUCT.AGE\_GROUP\_CD | ITEM.AGE\_GRP | C | Child, 3 to 6 | None | CHILD | Child, 6 and under |   |
| DIM\_PRODUCT.AGE\_GROUP\_CD | ITEM.AGE\_GRP | (blank) | Any age | None | ALL | No age restriction | Blank has a meaning in SlopeDesk |
| DIM\_PRODUCT.UNIT\_OF\_MEASURE\_CD | ITEM.UOS\_CODE | DAY | Per calendar day | None | DAY | Day |   |

… (37 more rows in the original file)

**Sheet: 5 Columns Not Loaded**

| Source table | Source column | Reason |
|---|---|---|
| SHOP | SHOP\_ID | The shop number is read from TKT.SHOP\_ID and translated on sheet 4. |
| SHOP | SHOP\_CODE | Shop is identified by number. DIM\_LOCATION has its own code. |
| SHOP | SHOP\_NAME | DIM\_LOCATION already holds the outlet name. |
| SHOP | PHONE\_EXT | No warehouse column. |
| SHOP | ACTIVE\_YN | DIM\_LOCATION.OPEN\_FLG already shows open or closed. |
| CUSTOMER | ADDR1 | Street address. Not brought into the warehouse (DS-STD-007 7.1). |
| CUSTOMER | HEIGHT\_CM | Binding data. Not brought into the warehouse (DS-STD-007 7.1). |
| CUSTOMER | WEIGHT\_KG | Binding data. Not brought into the warehouse (DS-STD-007 7.1). |
| CUSTOMER | BOOT\_MP | Boot size. Not brought into the warehouse (DS-STD-007 7.1). |
| CUSTOMER | SKIER\_TYPE | Binding data. Not brought into the warehouse (DS-STD-007 7.1). |
| CUSTOMER | STANCE | Binding data. Not brought into the warehouse (DS-STD-007 7.1). |
| ITEM | DEPT\_CODE | Menu grouping only. Category comes from CLASS\_CODE. |
| ITEM | BARCODE | No warehouse column. |
| ITEM | UPDATED\_UTC | Not needed. DIM\_PRODUCT is Type 1 and is compared value by value. |
| TKT | CLOSED\_UTC | No warehouse column. Posting follows STATUS (D-3). |
| TKT | CASHIER\_ID | No warehouse column. |
| TKT | TAX\_CENTS | Sum of the line tax. Tax is loaded from TKT\_LINE.TAX\_CENTS. |
| TKT | TOTAL\_CENTS | Includes tax and deposits. Can be rebuilt from the lines; useful for checking the load. |
| TKT | NOTES | Free text. Not brought into the warehouse (DS-STD-007 7.1). |
| TKT\_LINE | ASSET\_TAG | Tag on the rental gear. No warehouse column. |
| TKT\_LINE | RETURNED\_UTC | No warehouse column. Days are counted from START\_DT and END\_DT. |

**Sheet: 6 Open Items**

| No. | Item | Affects | Owner | Needed by |
|---|---|---|---|---|
|   | None |   |   |   |
