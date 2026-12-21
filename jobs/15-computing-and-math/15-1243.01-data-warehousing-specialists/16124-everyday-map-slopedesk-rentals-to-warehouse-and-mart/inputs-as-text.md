# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-FRM-007\_Mapping\_Template.xlsx

[Open the file](inputs/DS-FRM-007_Mapping_Template.xlsx) · Excel workbook, 10 KB

**Sheet: Cover**

| Source-to-Target Mapping |   |   |   |
|---|---|---|---|
| Cimarron Divide Mountain Resorts, Enterprise Data Services. Form DS-FRM-007, rev. 4 |   |   |   |
| Document ID |   |   |   |
| Title |   |   |   |
| Request no. |   |   |   |
| Source system and code |   |   |   |
| Source tables |   |   |   |
| Warehouse tables |   |   |   |
| Mart tables |   |   |   |
| Version |   |   |   |
| Status (Draft / For review / Approved) |   |   |   |
| Prepared by |   |   |   |
| Prepared date |   |   |   |
| Approver |   |   |   |
| Revision history |   |   |   |
| Version | Date | Author | Change |

**Sheet: 1 Table Map**

| Target table | Load order | Grain (one row per ...) | Driving source table | Other source or lookup tables and join conditions | Row filter | Load method (key used to match rows) |
|---|---|---|---|---|---|---|

**Sheet: 2 Source to EDW**

| No. | Target table | Target column | Target type | Null? | Source table | Source column(s) | Source type | Map type | Rule | Default when source is blank or code is unknown | Change handling (Key / T1 / T2 / Fact) | Example source value | Example target value | Reference |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: 3 EDW to Mart**

| No. | Target table | Target column | Target type | Null? | EDW table | EDW column(s) | Map type | Rule | Aggregation | Reference |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: 4 Code Crosswalk**

| Target column | Source column(s) | Source code | Source meaning | Extra condition | Target code | Target meaning | Remarks |
|---|---|---|---|---|---|---|---|

**Sheet: 5 Columns Not Loaded**

| Source table | Source column | Reason |
|---|---|---|

**Sheet: 6 Open Items**

| No. | Item | Affects | Owner | Needed by |
|---|---|---|---|---|

## DS-STD-007\_Mapping\_Standard.pdf

[Open the file](inputs/DS-STD-007_Mapping_Standard.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
DS-STD-007 rev. 6
Page 1
Source-to-Target Mapping Standard
DS-STD-007, revision 6, effective 1 July 2026. Owner: Nicholas Austin, Data Architect. Cimarron Divide Mountain Resorts,
Enterprise Data Services
1. The mapping workbook
1.1  Every new feed into the warehouse or a mart is mapped in one workbook on form DS-FRM-007. The ETL
developer builds from the workbook alone, so each rule has to be exact enough to code without asking.
1.2  File name: document ID, source, target, as in STTM-014_RentalGuru_EDW.xlsx. Version 1.0 is the first version
sent for review.
Sheet
What goes in it
Cover
Document details and revision history.
1 Table Map
One row per target table: grain, driving table, joins, row filter, load method.
2 Source to EDW
One row per warehouse column, in the order of the table script. Columns filled by the ETL
framework and columns with no source are listed too. If one warehouse column takes different rules
for different rows, keep them together in its one Rule cell.
3 EDW to Mart
One row per mart column, in the order of the table script.
4 Code Crosswalk
One row per source code for every column with map type Crosswalk, retired codes and blanks
included. Codes that are not loaded are listed with target NOT LOADED.
5 Columns Not Loaded
Every released source column that sheets 1 and 2 do not use, with the reason.
6 Open Items
Anything still undecided, with an owner. Write None if there is nothing.
1.3  Map types on sheet 2:
Map type
Use for
Direct
Value carried over, trimmed, with at most a change of data type.
Transform
Any calculation, unit change, split, concatenation or time conversion.
Crosswalk
Source code translated through sheet 4.
Lookup
Value fetched from a warehouse dimension or reference table.
Constant
Same value on every row.
System
Sequence, effective dates, load stamps.
No source
The source system does not hold it.
1.4  Example values come from the extract sample. All the examples for a fact table come from one source line, so a
reader can follow it across. For a surrogate key, write the natural key or code that was looked up. Sheet 3 carries no
examples.
2. Keys
2.1  A natural key column (name ending _NK) holds the source system code, a vertical bar and the source primary
key: RGLR|88213. If the source key is blank the natural key is NULL.
2.2  Key columns in facts that do not end in _NK hold the source value as text, without the prefix.
2.3  Surrogate keys come from the sequence named in the table script. A fact row whose lookup finds nothing carries
-1, the Unknown member. Fact rows are never dropped for a failed lookup.
2.4  A fact joins a Type 2 dimension on the natural key and the version in effect at the transaction date and time.
3. Dates and times
3.1  The warehouse holds mountain local time. Convert UTC to America/Denver, with daylight saving, before taking a
date from it.

--- page 2 of 2 ---
DS-STD-007 rev. 6
Page 2
3.2  Date keys are integers, YYYYMMDD.
3.3  Type 2 rows: the first version of a member starts 1900-01-01 00:00:00, later versions start at the source update
time in local time. The end is one second before the next version starts, or 9999-12-31 23:59:59 on the current
version.
4. Amounts and quantities
4.1  Amounts are dollars and cents, DECIMAL(12,2). An amount the source does not hold is NULL, never 0.
4.2  Refunds carry negative quantities and negative amounts in every column of the fact except unit price and service
units.
4.3  Transaction-level discounts are spread over the lines they apply to, in proportion to each line's amount after its
own discount. Round each share to the cent. Put any cent left over on the line with the largest amount, the lowest line
number if there is a tie. Lines outside the discount carry 0.00.
5. Text and flags
5.1  Trim all text. Codes, names, city and state are stored in upper case, e-mail addresses in lower case. Descriptions
keep the case of the source. Empty strings become NULL.
5.2  Names keyed LAST, FIRST are split at the first comma. A name with no comma goes whole into the last name.
5.3  Phone numbers are digits only. On 11-digit numbers starting with 1, drop the 1. Foreign numbers keep the country
code. US ZIP codes are cut to five digits, other postal codes are left as they are.
5.4  Yes/no flags are Y or N. Marketing consent that is missing is N.
6. Codes
6.1  Warehouse codes come from the reference tables. A mapping does not add codes to them. A blank or
unrecognized source code becomes UNKNOWN unless the source gives blank a meaning.
6.2  Map on the code and not on the description.
7. Guests and privacy
7.1  Not brought into the warehouse: street address, full date of birth, height, weight, boot size, other binding or
medical data, and free-text notes. Year of birth is allowed.
7.2  Walk-in and house accounts are not guests. They are not loaded to DIM_GUEST, and facts that point to them
carry -1.
7.3  A guest record that has been merged away is not loaded. Facts that point to it are tied to the surviving record.
7.4  Marts carry the guest natural key only. Names and contact details stay in the warehouse.
8. Example row, from STTM-014
Target column
Source column(s)
Map type
Rule
Example
source
Example target
DIM_PRODUCT.
LIST_PRICE_AMT
PROD.RATE_MILLS
Transform
RATE_MILLS / 1000,
rounded to 2 decimals
45500
45.50
FACT_SALES_LINE.
LOCATION_SK
AGREEMENT.STORE
Lookup
Crosswalk STORE to
LOCATION_CD (sheet 4),
then DIM_LOCATION on
LOCATION_CD
03
TV-RNT-PLZA
```

## EDW\_Reference\_Codes.xlsx

[Open the file](inputs/EDW_Reference_Codes.xlsx) · Excel workbook, 15 KB

**Sheet: REF\_PRODUCT\_CATEGORY**

| PRODUCT\_CATEGORY\_CD | PRODUCT\_LINE\_CD | CATEGORY\_NM | CATEGORY\_NOTE | RENTAL\_DAY\_FLG |
|---|---|---|---|---|
| SKI\_PKG\_STD | RENTAL | Ski package, standard grade | Skis, boots and poles; sport, junior or single-grade | Y |
| SKI\_PKG\_PRF | RENTAL | Ski package, premium grade | Performance and demo packages | Y |
| SNB\_PKG | RENTAL | Snowboard package | Board and boots, any grade | Y |
| SKI\_ONLY | RENTAL | Skis without boots |   | N |
| SNB\_ONLY | RENTAL | Snowboard without boots |   | N |
| BOOT\_ONLY | RENTAL | Boots only | Ski or snowboard boots | N |
| HELMET | RENTAL | Helmet |   | N |
| ACC\_RNT | RENTAL | Rental accessories | Poles, goggles, clothing | N |
| NORDIC | RENTAL | Nordic and snowshoe | Cross-country packages and snowshoes | Y |
| SSN\_LEASE | RENTAL | Season lease | Season-long lease of any package; not counted as rental days | N |
| LSN\_GRP\_ADT | LESSON | Group lesson, 13 and over |   | N |
| LSN\_GRP\_CHD | LESSON | Group lesson, 12 and under |   | N |
| LSN\_PRIV | LESSON | Private lesson | Any length | N |
| LSN\_MULTI | LESSON | Multi-week program |   | N |
| LSN\_ADAPT | LESSON | Adaptive lesson |   | N |
| TUNE | ANCILLARY | Tuning and waxing |   | N |
| WAIVER | ANCILLARY | Damage waiver |   | N |
| FEE | ANCILLARY | Late, loss and damage fees |   | N |
| LIFT\_TKT | LIFT | Lift ticket | Axis ticketing only | N |
| LIFT\_PASS | LIFT | Season pass | Axis ticketing only | N |
| RTL\_HARD | RETAIL | Retail, hard goods |   | N |
| RTL\_SOFT | RETAIL | Retail, soft goods |   | N |
| UNKNOWN | UNKNOWN | Not classified | Unmapped source code | N |

**Sheet: REF\_AGE\_GROUP**

| AGE\_GROUP\_CD | AGE\_GROUP\_NM |
|---|---|
| ADULT | Adult, 18 to 64 |
| SENIOR | Senior, 65 and over |
| YOUTH | Youth, 7 to 17 |
| CHILD | Child, 6 and under |
| ALL | No age restriction |
| UNKNOWN | Not known |

**Sheet: REF\_UNIT\_OF\_MEASURE**

| UNIT\_OF\_MEASURE\_CD | UNIT\_NM |
|---|---|
| DAY | Day |
| HALFDAY | Half day |
| SEASON | Season |
| SESSION | Lesson or program place |
| EACH | Each |
| UNKNOWN | Not known |

**Sheet: REF\_GUEST\_TYPE**

| GUEST\_TYPE\_CD | GUEST\_TYPE\_NM |
|---|---|
| PUBLIC | General public |
| PASSHOLDER | Season pass holder |
| EMPLOYEE | Employee or dependent |
| GROUP | Group, school or club account |
| COMP | Complimentary / VIP |
| UNKNOWN | Not known |

**Sheet: REF\_SALES\_CHANNEL**

| SALES\_CHANNEL\_CD | CHANNEL\_NM |
|---|---|
| ONSITE | Sold on resort property, counter or kiosk |
| WEB | Resort web store or phone app |
| CALLCTR | Telephone reservations |
| LODGING | Sold by lodge front desk |
| GROUP | Group sales office |
| AGENT | Travel agent or tour operator |
| UNKNOWN | Not known |

**Sheet: REF\_TRANSACTION\_TYPE**

| TRANSACTION\_TYPE\_CD | NAME |
|---|---|
| SALE | Sale |
| REFUND | Refund |
| UNKNOWN | Not known |

**Sheet: REF\_LINE\_TYPE**

| LINE\_TYPE\_CD | NAME |
|---|---|
| ITEM | Product or service |
| WAIVER | Damage waiver |
| FEE | Fee or charge |
| UNKNOWN | Not known |

**Sheet: REF\_LINE\_STATUS**

| LINE\_STATUS\_CD | NAME | NOTE |
|---|---|---|
| BOOKED | Booked | Reserved, service not started |
| POSTED | Posted | Service started or complete; counts as revenue |
| VOIDED | Voided | Cancelled line or void transaction |
| UNKNOWN | Not known |   |

**Sheet: REF\_SOURCE\_SYSTEM**

| SOURCE\_SYSTEM\_CD | SYSTEM\_NM | MOUNTAINS | ADDED |
|---|---|---|---|
| AXIS | Axis lift ticketing | OF, TV, BR | 2017-06-12 |
| RGLR | Rental Guru (rental and school) | OF, TV | 2018-08-30 |
| TILL | TillPoint retail and food | OF, TV, BR | 2019-05-02 |
| LODG | Innkeeper lodging | TV | 2017-06-12 |
| SLPD | SlopeDesk (rental and school) | BR | 2026-12-01 |

**Sheet: DIM\_LOCATION**

| LOCATION\_SK | LOCATION\_CD | LOCATION\_NM | MOUNTAIN\_CD | OPEN\_FLG |
|---|---|---|---|---|
| -1 | UNKNOWN | Unknown location | XX | N |
| 101 | OF-RNT-MAIN | Main Lodge Rentals | OF | Y |
| 102 | OF-RNT-UPPR | Upper Terminal Rentals | OF | Y |
| 103 | OF-SCH-DESK | Ojo Frio Ski School | OF | Y |
| 104 | OF-SCH-KIDS | Ojo Frio Children's Center | OF | Y |
| 105 | OF-RTL-MAIN | Ojo Frio Sports | OF | Y |
| 106 | OF-CLSD | Ojo Frio, all closed outlets | OF | N |
| 107 | TV-RNT-PLZA | Plaza Rental Center | TV | Y |
| 108 | TV-RNT-LDGE | Lodge Ski Valet and Rentals | TV | Y |
| 109 | TV-SCH-DESK | Tres Vientos Snowsports School | TV | Y |
| 110 | TV-SCH-KIDS | Tres Vientos Kids' Camp | TV | Y |
| 111 | TV-NRD | Tres Vientos Nordic | TV | Y |
| 112 | TV-RTL-PLZA | Plaza Outfitters | TV | Y |
| 113 | TV-CLSD | Tres Vientos, all closed outlets | TV | N |
| 121 | BR-RNT-BASE | Brazos Ridge Base Lodge Rentals | BR | Y |
| 122 | BR-RNT-DEMO | Brazos Ridge Summit Demo Center | BR | Y |
| 123 | BR-RNT-TOWN | Brazos Ridge Town Shop, Chama | BR | Y |
| 124 | BR-SCH-DESK | Brazos Ridge Ski School Desk | BR | Y |
| 125 | BR-SCH-KIDS | Brazos Ridge Kids' Center | BR | Y |
| 126 | BR-NRD | Brazos Ridge Nordic Center | BR | Y |
| 127 | BR-CLSD | Brazos Ridge, all closed outlets | BR | N |

**Sheet: REF\_COUNTRY**

| COUNTRY\_CD | ISO\_ALPHA3\_CD | COUNTRY\_NM |
|---|---|---|
| US | USA | United States |
| CA | CAN | Canada |
| MX | MEX | Mexico |
| GB | GBR | United Kingdom |
| IE | IRL | Ireland |
| DE | DEU | Germany |
| AT | AUT | Austria |
| CH | CHE | Switzerland |
| FR | FRA | France |
| ES | ESP | Spain |
| IT | ITA | Italy |
| NL | NLD | Netherlands |
| SE | SWE | Sweden |
| NO | NOR | Norway |
| DK | DNK | Denmark |
| AR | ARG | Argentina |
| CL | CHL | Chile |
| BR | BRA | Brazil |
| PE | PER | Peru |
| AU | AUS | Australia |
| NZ | NZL | New Zealand |
| JP | JPN | Japan |
| KR | KOR | South Korea |
| ZZ | ZZZ | Unknown |

## EDW\_SNS\_tables.sql

[Open the file](inputs/EDW_SNS_tables.sql) · SQL code, 10 KB

```
/* ---------------------------------------------------------------------------
   Cimarron Divide Mountain Resorts - Enterprise Data Warehouse (EDW)
   Scripted from CDMR-DW01 (SQL Server 2022), 2026-12-09, N. Austin
   Contents: warehouse tables fed by rental and school systems (schema edw)
             Snowsports Services mart tables (schema sns), created 2026-11-18
   [T1] = overwrite    [T2] = new version of the row when the value changes
   --------------------------------------------------------------------------- */

-- =========================== WAREHOUSE: DIMENSIONS ==========================

CREATE TABLE edw.DIM_GUEST (                         -- Type 2, one row per guest version
  GUEST_SK             BIGINT        NOT NULL,       -- surrogate key, sequence edw.SEQ_GUEST. -1 = Unknown guest
  GUEST_NK             VARCHAR(40)   NOT NULL,       -- natural key, see DS-STD-007 section 2
  SOURCE_SYSTEM_CD     VARCHAR(4)    NOT NULL,       -- edw.REF_SOURCE_SYSTEM
  LAST_NM              VARCHAR(80)   NOT NULL,       -- [T1] last name, or the full name of a group
  FIRST_NM             VARCHAR(60)   NULL,           -- [T1]
  EMAIL_ADDR           VARCHAR(80)   NULL,           -- [T1]
  PHONE_NBR            VARCHAR(20)   NULL,           -- [T1]
  CITY_NM              VARCHAR(40)   NULL,           -- [T2]
  STATE_PROV_CD        VARCHAR(3)    NULL,           -- [T2]
  POSTAL_CD            VARCHAR(12)   NULL,           -- [T2]
  COUNTRY_CD           CHAR(2)       NOT NULL,       -- [T2] ISO alpha-2, edw.REF_COUNTRY
  BIRTH_YR_NBR         SMALLINT      NULL,           -- [T1] year of birth only
  GUEST_TYPE_CD        VARCHAR(10)   NOT NULL,       -- [T2] edw.REF_GUEST_TYPE
  HOUSEHOLD_NK         VARCHAR(40)   NULL,           -- [T1] natural key format
  EMAIL_OPT_IN_FLG     CHAR(1)       NOT NULL,       -- [T1] Y/N
  PASS_MEDIA_NBR       VARCHAR(24)   NULL,           -- [T1] RFID number of the lift pass, supplied by the Axis ticketing system
  FIRST_SEEN_DT        DATE          NOT NULL,       -- [T1] date the guest was first recorded in the source system
  EFF_START_DTTM       DATETIME2(0)  NOT NULL,
  EFF_END_DTTM         DATETIME2(0)  NOT NULL,
  CURRENT_FLG          CHAR(1)       NOT NULL,       -- Y/N
  LOAD_BATCH_ID        INT           NOT NULL,       -- ETL framework
  LOAD_DTTM            DATETIME2(0)  NOT NULL,       -- ETL framework
  CONSTRAINT PK_DIM_GUEST PRIMARY KEY (GUEST_SK),
  CONSTRAINT UQ_DIM_GUEST UNIQUE (GUEST_NK, EFF_START_DTTM)
);

CREATE TABLE edw.DIM_PRODUCT (                       -- Type 1, one row per sellable item
  PRODUCT_SK           BIGINT        NOT NULL,       -- surrogate key, sequence edw.SEQ_PRODUCT. -1 = Unknown product
  PRODUCT_NK           VARCHAR(40)   NOT NULL,       -- natural key, see DS-STD-007 section 2
  SOURCE_SYSTEM_CD     VARCHAR(4)    NOT NULL,       -- edw.REF_SOURCE_SYSTEM
  SOURCE_SKU_CD        VARCHAR(20)   NOT NULL,
  PRODUCT_DESC         VARCHAR(80)   NOT NULL,
  PRODUCT_CATEGORY_CD  VARCHAR(12)   NOT NULL,       -- edw.REF_PRODUCT_CATEGORY
  PRODUCT_LINE_CD      VARCHAR(10)   NOT NULL,       -- carried from edw.REF_PRODUCT_CATEGORY
  AGE_GROUP_CD         VARCHAR(8)    NOT NULL,       -- edw.REF_AGE_GROUP
  UNIT_OF_MEASURE_CD   VARCHAR(8)    NOT NULL,       -- edw.REF_UNIT_OF_MEASURE
  LIST_PRICE_AMT       DECIMAL(12,2) NULL,           -- current list price, dollars
  STD_COST_AMT         DECIMAL(12,2) NULL,           -- standard unit cost, where the source system holds one
  TAXABLE_FLG          CHAR(1)       NOT NULL,       -- Y/N
  ACTIVE_FLG           CHAR(1)       NOT NULL,       -- Y/N
  LOAD_BATCH_ID        INT           NOT NULL,       -- ETL framework
  LOAD_DTTM            DATETIME2(0)  NOT NULL,       -- ETL framework
  CONSTRAINT PK_DIM_PRODUCT PRIMARY KEY (PRODUCT_SK),
  CONSTRAINT UQ_DIM_PRODUCT UNIQUE (PRODUCT_NK)
);

-- Already loaded. Shown for lookups only.
CREATE TABLE edw.DIM_LOCATION (
  LOCATION_SK          INT           NOT NULL PRIMARY KEY,   -- -1 = Unknown location
  LOCATION_CD          VARCHAR(12)   NOT NULL UNIQUE,
  LOCATION_NM          VARCHAR(60)   NOT NULL,
  MOUNTAIN_CD          CHAR(2)       NOT NULL,
  OPEN_FLG             CHAR(1)       NOT NULL
);

CREATE TABLE edw.DIM_DATE (
  DATE_KEY             INT           NOT NULL PRIMARY KEY,   -- YYYYMMDD
  CALENDAR_DATE        DATE          NOT NULL UNIQUE,
  DAY_OF_WEEK_NM       VARCHAR(9)    NOT NULL,
  HOLIDAY_PERIOD_CD    VARCHAR(12)   NULL,
  SEASON_CD            CHAR(7)       NOT NULL                -- '2026-27' runs 2026-11-01 to 2027-10-31
);

-- ============================= WAREHOUSE: FACT ==============================

CREATE TABLE edw.FACT_SALES_LINE (                   -- one row per line of a sales or refund transaction
  SALES_LINE_SK            BIGINT        NOT NULL,   -- surrogate key, sequence edw.SEQ_SALES_LINE
  SOURCE_SYSTEM_CD         VARCHAR(4)    NOT NULL,   -- edw.REF_SOURCE_SYSTEM
  TRANSACTION_NBR          VARCHAR(20)   NOT NULL,   -- identifies the transaction; never repeats within SOURCE_SYSTEM_CD
  TRANSACTION_LINE_NBR     SMALLINT      NOT NULL,
  RECEIPT_NBR              VARCHAR(20)   NULL,       -- number printed on the guest's copy; may repeat
  TRANSACTION_TYPE_CD      VARCHAR(8)    NOT NULL,   -- edw.REF_TRANSACTION_TYPE
  LINE_TYPE_CD             VARCHAR(8)    NOT NULL,   -- edw.REF_LINE_TYPE
  LINE_STATUS_CD           VARCHAR(8)    NOT NULL,   -- edw.REF_LINE_STATUS
  SALES_CHANNEL_CD         VARCHAR(10)   NOT NULL,   -- edw.REF_SALES_CHANNEL
  SALE_DTTM                DATETIME2(0)  NOT NULL,   -- when the transaction was first opened
  SALE_DATE_KEY            INT           NOT NULL,   -- date of SALE_DTTM, edw.DIM_DATE
  SERVICE_DATE_KEY         INT           NOT NULL,   -- day the line is reported on, edw.DIM_DATE
  LOCATION_SK              INT           NOT NULL,   -- selling location, edw.DIM_LOCATION
  PRODUCT_SK               BIGINT        NOT NULL,   -- edw.DIM_PRODUCT
  GUEST_SK                 BIGINT        NOT NULL,   -- guest who used the gear or took the lesson, edw.DIM_GUEST
  PURCHASER_GUEST_SK       BIGINT        NOT NULL,   -- guest who paid, edw.DIM_GUEST
  INSTRUCTOR_NK            VARCHAR(40)   NULL,       -- natural key format; lessons only
  QUANTITY_QTY             INT           NOT NULL,   -- pieces or places; negative on refunds
  SERVICE_UNITS_QTY        DECIMAL(5,1)  NOT NULL,   -- rental days per piece, first and last day both counted. Half-day = 0.5. Everything not sold by the day or half day = 1. Never negative
  UNIT_PRICE_AMT           DECIMAL(12,2) NOT NULL,   -- never negative
  GROSS_AMT                DECIMAL(12,2) NOT NULL,   -- extended price before discounts and tax
  LINE_DISCOUNT_AMT        DECIMAL(12,2) NOT NULL,   -- discount given on the line itself
  ALLOC_DISCOUNT_AMT       DECIMAL(12,2) NOT NULL,   -- this line's share of a transaction-level discount
  NET_AMT                  DECIMAL(12,2) NOT NULL,   -- GROSS_AMT - LINE_DISCOUNT_AMT - ALLOC_DISCOUNT_AMT
  TAX_AMT                  DECIMAL(12,2) NOT NULL,
  PROMO_CD                 VARCHAR(12)   NOT NULL,   -- 'NONE' when no discount code was used
  ORIGINAL_TRANSACTION_NBR VARCHAR(20)   NULL,       -- refunds: TRANSACTION_NBR of the original sale
  LOAD_BATCH_ID            INT           NOT NULL,   -- ETL framework
  LOAD_DTTM                DATETIME2(0)  NOT NULL,   -- ETL framework
  CONSTRAINT PK_FACT_SALES_LINE PRIMARY KEY (SALES_LINE_SK),
  CONSTRAINT UQ_FACT_SALES_LINE UNIQUE (SOURCE_SYSTEM_CD, TRANSACTION_NBR, TRANSACTION_LINE_NBR)
);

-- ========================= SNOWSPORTS SERVICES MART ==========================
-- Both tables are rebuilt each night for the current and prior season.

CREATE TABLE sns.DAILY_REVENUE (
  SERVICE_DATE          DATE          NOT NULL,
  SEASON_CD             CHAR(7)       NOT NULL,
  MOUNTAIN_CD           CHAR(2)       NOT NULL,
  LOCATION_CD           VARCHAR(12)   NOT NULL,
  PRODUCT_LINE_CD       VARCHAR(10)   NOT NULL,
  PRODUCT_CATEGORY_CD   VARCHAR(12)   NOT NULL,
  SALES_CHANNEL_CD      VARCHAR(10)   NOT NULL,
  TRANSACTION_CNT       INT           NOT NULL,      -- number of different sale transactions. Refunds not counted. Not additive across categories
  UNITS_SOLD_QTY        INT           NOT NULL,      -- pieces or places, net of refunds
  RENTAL_DAYS_QTY       DECIMAL(9,1)  NOT NULL,      -- pieces x days, categories with RENTAL_DAY_FLG = 'Y' only, net of refunds
  GROSS_REVENUE_AMT     DECIMAL(14,2) NOT NULL,      -- sales only, before discounts and tax
  DISCOUNT_AMT          DECIMAL(14,2) NOT NULL,      -- sales only, line and transaction discounts together
  REFUND_AMT            DECIMAL(14,2) NOT NULL,      -- net amount refunded, shown as a positive number
  NET_REVENUE_AMT       DECIMAL(14,2) NOT NULL,      -- GROSS_REVENUE_AMT - DISCOUNT_AMT - REFUND_AMT
  REFRESH_DTTM          DATETIME2(0)  NOT NULL,      -- ETL framework
  CONSTRAINT PK_DAILY_REVENUE PRIMARY KEY (SERVICE_DATE, LOCATION_CD, PRODUCT_CATEGORY_CD, SALES_CHANNEL_CD)
);

CREATE TABLE sns.GUEST_SEASON (                      -- the guest is the one who used the gear or took the lesson
  SEASON_CD             CHAR(7)       NOT NULL,
  MOUNTAIN_CD           CHAR(2)       NOT NULL,
  GUEST_NK              VARCHAR(40)   NOT NULL,
  GUEST_TYPE_CD         VARCHAR(10)   NOT NULL,      -- as the guest stands today
  HOME_STATE_PROV_CD    VARCHAR(3)    NULL,          -- as the guest stands today
  HOME_COUNTRY_CD       CHAR(2)       NOT NULL,      -- as the guest stands today
  FIRST_SERVICE_DATE    DATE          NULL,          -- sales only
  LAST_SERVICE_DATE     DATE          NULL,          -- sales only
  VISIT_DAY_CNT         INT           NOT NULL,      -- number of different service dates, sales only
  RENTAL_DAYS_QTY       DECIMAL(9,1)  NOT NULL,      -- same definition as DAILY_REVENUE
  LESSON_CNT            INT           NOT NULL,      -- lesson places, net of refunds
  NET_REVENUE_AMT       DECIMAL(14,2) NOT NULL,      -- after discounts and refunds, before tax
  REFRESH_DTTM          DATETIME2(0)  NOT NULL,      -- ETL framework
  CONSTRAINT PK_GUEST_SEASON PRIMARY KEY (SEASON_CD, MOUNTAIN_CD, GUEST_NK)
);
```

## Mapping\_Session\_Notes\_2026-12-08.docx

[Open the file](inputs/Mapping_Session_Notes_2026-12-08.docx) · Word document, 38 KB

#### Brazos Ridge rental and school data: mapping session

Tuesday, December 8, 2026, 1:00 to 2:40 p.m., Taos office and video

| Frances Daniels | Director of Finance, Mountain Operations                          |
|-----------------|-------------------------------------------------------------------|
| Amanda Martin   | Director of Snowsports Services, all mountains. Owner of the mart |
| Randy Castillo  | Rental and School Operations Manager, Brazos Ridge                |
| Nicholas Austin | Data Architect                                                    |
| Keoni Schmidt   | ETL Developer                                                     |
| Katherine Moore | Manager, Enterprise Data Services. Notes                          |

##### Background

Brazos Ridge joined the company on October 1 and will stay on SlopeDesk for at least two seasons. Ojo Frio and Tres Vientos rentals and lessons already reach FACT_SALES_LINE from Rental Guru. SlopeDesk files have been landing nightly since December 1. The Snowsports Services mart tables were created in November and have not been mapped from the warehouse yet, so this mapping covers that step for all three mountains.

##### Decisions

| No.  | Subject                        | Decision                                                                                                                                                                                                                             |
|------|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D-1  | History                        | Load tickets opened on or after November 1, 2023, mountain time. Customers and items load in full. Nothing from the training shop (99) is loaded. (Frances, Randy)                                                                   |
| D-2  | Quotes                         | Quotes are not loaded. (Frances)                                                                                                                                                                                                     |
| D-3  | Status                         | A ticket counts as posted once it is open or closed. A booked ticket is loaded as booked. Lines on a void ticket, and cancelled lines on any ticket, are loaded as voided with the amounts SlopeDesk shows. (Frances)                |
| D-4  | Deposits                       | Gear deposits are not revenue. Leave out deposit lines, and leave the deposit item out of DIM_PRODUCT. (Frances)                                                                                                                     |
| D-5  | Multi-day rentals and programs | The whole line is reported on the first day of use, as for the other mountains. It is not spread over the days. (Frances)                                                                                                            |
| D-6  | Refunds                        | A refund is reported on the day it is issued, not on the original day of use, because closed days are not reopened. (Frances)                                                                                                        |
| D-7  | First-Timer package            | Sold at one price for lesson, lift and gear. The whole amount is a group lesson. Do not split it. (Amanda)                                                                                                                           |
| D-8  | Local resident card            | Locals are general public for guest type. The discount shows up in the discount code. (Amanda)                                                                                                                                       |
| D-9  | Annex                          | Tickets from the old Annex shop go to the closed-outlets location for Brazos Ridge. (Randy)                                                                                                                                          |
| D-10 | Who the guest is               | GUEST_SK is the renter on the line. If the line has no renter, use the customer on the ticket. (Amanda, Randy)                                                                                                                       |
| D-11 | What the mart covers           | Posted lines only, in the rental, lesson and ancillary product lines, from every source system. Lift and retail stay out. Late fees and damage charges stay in, under ancillary. No filter for employees or comps. (Amanda, Frances) |
| D-12 | Guests in the mart             | Lines with the Unknown guest count in DAILY_REVENUE and are left out of GUEST_SEASON. (Amanda)                                                                                                                                       |

##### Other points

- Keoni asked that the worked example for FACT_SALES_LINE be ticket 410433, line 2, with that line's renter and item as the examples for DIM_GUEST and DIM_PRODUCT. It is in the extract sample.

- Randy confirmed the code list in the data dictionary is the live setup at Brazos Ridge, including codes retired when the rental grades were changed in 2024.

- Instructor numbers are carried as a natural key only. Matching them to the HR employee list is a separate request.

- Nicholas has added the Brazos Ridge outlets to DIM_LOCATION and code SLPD to REF_SOURCE_SYSTEM.

- Document number STTM-027 is reserved. Nicholas approves; Keoni starts the build on Monday, December 21.

## SlopeDesk\_7.4\_Data\_Dictionary.xlsx

[Open the file](inputs/SlopeDesk_7.4_Data_Dictionary.xlsx) · Excel workbook, 15 KB

**Sheet: Read first**

| SlopeDesk Data Dictionary |   |
|---|---|
| Release 7.4, operator edition |   |
| Installation | Brazos Ridge Ski Area, Chama, NM |
| Printed for | R. Castillo, Rental and School Operations |
| Generated | 2026-12-08 09:14 |
| Database time zone | UTC for every column ending in \_UTC. DATE columns are local dates at the mountain. |
| Money | Whole cents, integer |
| Tables | Tables released to the nightly extract, with row counts |
| Columns | Column definitions |
| Code Values | Code lists as configured at this installation, including retired codes |

**Sheet: Tables**

| Table | Contents | Rows, all history |
|---|---|---|
| SHOP | Rental shops, school desks and the training shop | 8 |
| CUSTOMER | One row per customer profile, including family members | 60,918 |
| ITEM | Everything that can go on a ticket: rentals, lessons, services, deposits | 53 |
| TKT | Ticket header. One row per ticket, all types | 404,215 |
| TKT\_LINE | Ticket lines. One row per item on a ticket | 1,236,840 |

**Sheet: Columns**

| Table | Column | Type | Key | Nullable | Description |
|---|---|---|---|---|---|
| SHOP | SHOP\_ID | INTEGER | PK | N | Shop number. Assigned by SlopeDesk. |
| SHOP | SHOP\_CODE | VARCHAR(6) |   | N | Short code shown on screens and labels. |
| SHOP | SHOP\_NAME | VARCHAR(40) |   | N | Name as set up by the operator. |
| SHOP | PHONE\_EXT | VARCHAR(8) |   | Y | Internal extension. |
| SHOP | ACTIVE\_YN | CHAR(1) |   | N | Y or N. |
| CUSTOMER | CUST\_ID | INTEGER | PK | N | Customer number. CUST\_ID 1 is the built-in walk-in account (WALK-IN), used when no customer is recorded. |
| CUSTOMER | HOUSEHOLD\_ID | INTEGER |   | Y | Links family members on one profile. Blank if single. |
| CUSTOMER | CUST\_NAME | VARCHAR(80) |   | N | Keyed as LAST, FIRST. Groups and schools are keyed as one name with no comma. |
| CUSTOMER | CUST\_TYPE | CHAR(1) |   | Y | See Code Values. |
| CUSTOMER | EMAIL | VARCHAR(80) |   | Y | As keyed. |
| CUSTOMER | PHONE | VARCHAR(24) |   | Y | As keyed, any punctuation. |
| CUSTOMER | ADDR1 | VARCHAR(60) |   | Y | Street or PO box. |
| CUSTOMER | CITY | VARCHAR(40) |   | Y |   |
| CUSTOMER | STATE\_PROV | VARCHAR(3) |   | Y | US state, Canadian province or Mexican state abbreviation. |
| CUSTOMER | POSTAL | VARCHAR(12) |   | Y | ZIP, ZIP+4 or foreign postal code. |
| CUSTOMER | COUNTRY | CHAR(3) |   | Y | ISO 3166 alpha-3. Blank means USA (installation default). |
| CUSTOMER | BIRTH\_DT | DATE |   | Y | Date of birth. Used for binding settings. |
| CUSTOMER | HEIGHT\_CM | SMALLINT |   | Y | Binding settings. |
| CUSTOMER | WEIGHT\_KG | SMALLINT |   | Y | Binding settings. |
| CUSTOMER | BOOT\_MP | DECIMAL(4,1) |   | Y | Boot size, mondopoint. |
| CUSTOMER | SKIER\_TYPE | SMALLINT |   | Y | 1, 2 or 3. Binding settings. |
| CUSTOMER | STANCE | CHAR(1) |   | Y | R regular, G goofy. |
| CUSTOMER | EMAIL\_OPT | SMALLINT |   | Y | 1 = agreed to marketing e-mail, 0 = declined, blank = never asked. |
| CUSTOMER | MERGED\_TO\_ID | INTEGER | FK CUSTOMER | Y | Filled when this record was merged into another as a duplicate. Always holds the final surviving CUST\_ID; chains are re-pointed by the merge tool. Old tickets keep the old CUST\_ID. |
| CUSTOMER | CREATED\_UTC | TIMESTAMP |   | N | UTC. |
| CUSTOMER | UPDATED\_UTC | TIMESTAMP |   | N | UTC. Changes whenever any column on the row changes. |
| ITEM | ITEM\_ID | INTEGER | PK | N | Item number. |
| ITEM | SKU | VARCHAR(16) |   | N | Operator's stock code. |
| ITEM | ITEM\_DESC | VARCHAR(60) |   | N | Prints on the ticket. |
| ITEM | DEPT\_CODE | CHAR(3) |   | N | RNT, LES or SVC. Menu grouping only. |
| ITEM | CLASS\_CODE | VARCHAR(4) |   | N | See Code Values. |
| ITEM | AGE\_GRP | CHAR(1) |   | Y | See Code Values. |
| ITEM | UOS\_CODE | CHAR(3) |   | N | Unit of sale. See Code Values. |
| ITEM | LIST\_PRICE\_CENTS | INTEGER |   | N | Current list price, in cents. |
| ITEM | TAXABLE | SMALLINT |   | N | 1 or 0. |
| ITEM | BARCODE | VARCHAR(20) |   | Y |   |
| ITEM | ACTIVE\_YN | CHAR(1) |   | N | Y or N. |
| ITEM | UPDATED\_UTC | TIMESTAMP |   | N | UTC. |
| TKT | TKT\_ID | INTEGER | PK | N | Internal ticket key. Never reused. |
| TKT | TKT\_NO | VARCHAR(10) |   | N | Number printed on the rental form. Restarts at 00001 in each shop every 1 November. |
| TKT | TKT\_TYPE | CHAR(1) |   | N | See Code Values. |
| TKT | STATUS | CHAR(1) |   | N | See Code Values. |
| TKT | SHOP\_ID | INTEGER | FK SHOP | N | Shop that opened the ticket. |
| TKT | CUST\_ID | INTEGER | FK CUSTOMER | N | Customer who pays. |
| TKT | BOOK\_SRC | VARCHAR(4) |   | Y | Where the booking came from. See Code Values. Blank on some tickets before release 6.2 (March 2024). |
| TKT | OPENED\_UTC | TIMESTAMP |   | N | UTC. Ticket first saved. On a refund ticket, the time the refund was issued. |
| TKT | CLOSED\_UTC | TIMESTAMP |   | Y | UTC. All gear returned or lesson completed. |
| TKT | CASHIER\_ID | INTEGER |   | N | SlopeDesk user number. |
| TKT | DISC\_CODE | VARCHAR(12) |   | Y | Discount code keyed by the cashier, if any. |
| TKT | TKT\_DISC\_CENTS | INTEGER |   | N | Ticket-level discount in cents, taken after line discounts. SlopeDesk applies it to active item lines only (LINE\_TYPE I, LINE\_STATUS A), never to waivers, fees or deposits. 0 if none. |
| TKT | TAX\_CENTS | INTEGER |   | N | Sum of line tax. |
| TKT | TOTAL\_CENTS | INTEGER |   | N | Amount due including tax and deposits. |
| TKT | ORIG\_TKT\_ID | INTEGER | FK TKT | Y | Refund tickets only: the ticket being refunded. |
| TKT | NOTES | VARCHAR(250) |   | Y | Free text. |
| TKT | UPDATED\_UTC | TIMESTAMP |   | N | UTC. Also changes when any line changes. |
| TKT\_LINE | TKT\_ID | INTEGER | PK, FK TKT | N |   |
| TKT\_LINE | LINE\_NO | SMALLINT | PK | N | 1, 2, 3 ... within the ticket. |
| TKT\_LINE | LINE\_TYPE | CHAR(1) |   | N | See Code Values. |
| TKT\_LINE | LINE\_STATUS | CHAR(1) |   | N | A active, X cancelled. |

… (12 more rows in the original file)

**Sheet: Code Values**

| Table.Column | Code | Meaning | Dept | Setup status | Lines since 11/01/2023 | Last used |
|---|---|---|---|---|---|---|
| ITEM.CLASS\_CODE | SKSP | Ski pkg - Sport | RNT | Active | 71208 | 2026-12-07 |
| ITEM.CLASS\_CODE | SKPF | Ski pkg - Performance | RNT | Active | 18944 | 2026-12-07 |
| ITEM.CLASS\_CODE | SKDM | Ski pkg - Demo | RNT | Active | 4310 | 2026-12-06 |
| ITEM.CLASS\_CODE | SKJR | Ski pkg - Junior | RNT | Active | 38127 | 2026-12-07 |
| ITEM.CLASS\_CODE | SK1 | Ski pkg (old, one grade) | RNT | Retired 2024 | 5216 | 2024-04-07 |
| ITEM.CLASS\_CODE | SBSP | Board pkg - Sport | RNT | Active | 22693 | 2026-12-07 |
| ITEM.CLASS\_CODE | SBPF | Board pkg - Performance | RNT | Active | 6120 | 2026-12-06 |
| ITEM.CLASS\_CODE | SBJR | Board pkg - Junior | RNT | Active | 7451 | 2026-12-07 |
| ITEM.CLASS\_CODE | SB1 | Board pkg (old, one grade) | RNT | Retired 2024 | 2035 | 2024-04-07 |
| ITEM.CLASS\_CODE | SKO | Skis only, no boots | RNT | Active | 3872 | 2026-12-06 |
| ITEM.CLASS\_CODE | SBO | Board only, no boots | RNT | Active | 1966 | 2026-12-05 |
| ITEM.CLASS\_CODE | BTS | Ski boots only | RNT | Active | 2240 | 2026-12-06 |
| ITEM.CLASS\_CODE | BTB | Board boots only | RNT | Active | 1187 | 2026-12-05 |
| ITEM.CLASS\_CODE | HLM | Helmet | RNT | Active | 58310 | 2026-12-07 |
| ITEM.CLASS\_CODE | POL | Poles only | RNT | Active | 918 | 2026-12-04 |
| ITEM.CLASS\_CODE | GOG | Goggles | RNT | Active | 1404 | 2026-12-06 |
| ITEM.CLASS\_CODE | BIB | Bib and jacket | RNT | Active | 2651 | 2026-12-07 |
| ITEM.CLASS\_CODE | XCP | XC ski pkg | RNT | Active | 5093 | 2026-12-07 |
| ITEM.CLASS\_CODE | SSH | Snowshoes | RNT | Active | 4477 | 2026-12-07 |
| ITEM.CLASS\_CODE | SLA | Season lease - adult | RNT | Active | 842 | 2026-12-03 |
| ITEM.CLASS\_CODE | SLJ | Season lease - junior | RNT | Active | 2316 | 2026-12-06 |
| ITEM.CLASS\_CODE | GRPF | Group lesson, full day | LES | Active | 9875 | 2026-12-07 |
| ITEM.CLASS\_CODE | GRPH | Group lesson, half day | LES | Active | 12460 | 2026-12-07 |
| ITEM.CLASS\_CODE | GRP | Group lesson (old) | LES | Retired 2024 | 1733 | 2024-04-07 |
| ITEM.CLASS\_CODE | FTM | First-Timer: lesson, beginner lift and gear, one price | LES | Active | 6904 | 2026-12-07 |
| ITEM.CLASS\_CODE | PRV1 | Private, 1 hour | LES | Active | 1288 | 2026-12-06 |
| ITEM.CLASS\_CODE | PRV3 | Private, 3 hours | LES | Active | 1570 | 2026-12-07 |
| ITEM.CLASS\_CODE | PRV6 | Private, all day | LES | Active | 633 | 2026-12-05 |
| ITEM.CLASS\_CODE | PVT | Private (old) | LES | Retired 2024 | 214 | 2024-04-06 |
| ITEM.CLASS\_CODE | MWK | Multi-week kids program | LES | Active | 1106 | 2026-12-05 |
| ITEM.CLASS\_CODE | ADP | Adaptive lesson | LES | Active | 389 | 2026-12-06 |
| ITEM.CLASS\_CODE | TUN | Tune | SVC | Active | 2874 | 2026-12-07 |
| ITEM.CLASS\_CODE | WAX | Wax | SVC | Active | 3120 | 2026-12-07 |
| ITEM.CLASS\_CODE | DWV | Damage waiver | SVC | Active | 24016 | 2026-12-07 |
| ITEM.CLASS\_CODE | LTF | Late return fee | SVC | Active | 1932 | 2026-12-06 |
| ITEM.CLASS\_CODE | RPL | Lost or damaged gear charge | SVC | Active | 407 | 2026-12-07 |
| ITEM.CLASS\_CODE | DEP | Gear deposit | SVC | Active | 9874 | 2026-12-07 |
| ITEM.AGE\_GRP | A | Adult, 18 to 64 |   |   |   |   |
| ITEM.AGE\_GRP | S | Senior, 65 and over |   |   |   |   |
| ITEM.AGE\_GRP | T | Teen, 13 to 17 |   |   |   |   |
| ITEM.AGE\_GRP | J | Junior, 7 to 12 |   |   |   |   |
| ITEM.AGE\_GRP | C | Child, 3 to 6 |   |   |   |   |
| ITEM.AGE\_GRP | (blank) | Any age |   |   |   |   |
| ITEM.UOS\_CODE | DAY | Per calendar day |   |   |   |   |
| ITEM.UOS\_CODE | HDY | Half day |   |   |   |   |
| ITEM.UOS\_CODE | SSN | Season |   |   |   |   |
| ITEM.UOS\_CODE | LSN | Per lesson or program |   |   |   |   |
| ITEM.UOS\_CODE | EA | Each |   |   |   |   |
| CUSTOMER.CUST\_TYPE | P | Public |   |   |   |   |
| CUSTOMER.CUST\_TYPE | L | Local resident card |   |   |   |   |
| CUSTOMER.CUST\_TYPE | H | Season pass holder |   |   |   |   |
| CUSTOMER.CUST\_TYPE | E | Employee or dependent |   |   |   |   |
| CUSTOMER.CUST\_TYPE | G | Group or school |   |   |   |   |
| CUSTOMER.CUST\_TYPE | V | VIP / comp |   |   |   |   |
| CUSTOMER.CUST\_TYPE | (blank) | Not set |   |   |   |   |
| TKT.BOOK\_SRC | WALK | Counter |   |   |   |   |
| TKT.BOOK\_SRC | KSK | Self-service kiosk in shop |   |   |   |   |
| TKT.BOOK\_SRC | WEB | Web store |   |   |   |   |
| TKT.BOOK\_SRC | MOB | Phone app |   |   |   |   |

… (18 more rows in the original file)

## SlopeDesk\_extract\_sample\_20261208.xlsx

[Open the file](inputs/SlopeDesk_extract_sample_20261208.xlsx) · Excel workbook, 22 KB

**Sheet: About**

| SlopeDesk nightly extract, sample rows |   |
|---|---|
| Pulled 2026-12-08 07:30 from landing area \\\\CDMR-DW01\\landing\\slopedesk\\20261208 |   |
| SHOP | All rows |
| ITEM | All rows |
| TKT, TKT\_LINE | 21 tickets picked to show the range of ticket types, with all their lines |
| CUSTOMER | The customers on those tickets, plus merged records. Names, addresses and phone numbers have been replaced. |
| Blank cells | NULL in SlopeDesk |
| \_UTC columns | Text, YYYY-MM-DD HH:MM:SS |

**Sheet: SHOP**

| SHOP\_ID | SHOP\_CODE | SHOP\_NAME | PHONE\_EXT | ACTIVE\_YN |
|---|---|---|---|---|
| 1 | BASE | Base Lodge Rentals | 2110 | Y |
| 2 | DEMO | Demo Ctr - Summit | 2118 | Y |
| 3 | TOWN | Town Shop, Terrace Ave | 2125 | Y |
| 4 | SSD | Ski School Desk | 2140 | Y |
| 5 | KIDS | Kids Ctr - Little Elk | 2144 | Y |
| 6 | XC | Nordic | 2150 | Y |
| 7 | ANX | Annex (old rental bldg) |   | N |
| 99 | TRNG | \*\* TRAINING \*\* |   | Y |

**Sheet: CUSTOMER**

| CUST\_ID | HOUSEHOLD\_ID | CUST\_NAME | CUST\_TYPE | EMAIL | PHONE | ADDR1 | CITY | STATE\_PROV | POSTAL | COUNTRY | BIRTH\_DT | HEIGHT\_CM | WEIGHT\_KG | BOOT\_MP | SKIER\_TYPE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 |   | WALK-IN | P |   |   |   |   |   |   |   |   |   |   |   |   |
| 20417 |   | ARCHULETA, DENISE | P | darchuleta@example.net | 575-555-0142 | PO Box 218 | Chama | NM | 87520 |   | 1981-03-09 | 168 | 66 | 24.5 | 2 |
| 22064 |   | CHAMA VALLEY MIDDLE SCHOOL | G | activities@example.org | 575.555.0177 | PO Box 10 | Tierra Amarilla | NM | 87575 | USA |   |   |   |   |   |
| 24873 |   | Whitfield, Aaron | P | awhitfield@EXAMPLE.com | 1-806-555-0119 | 2207 41st St | Lubbock | TX | 79412 |   | 1990-12-30 | 183 | 88 | 29 | 3 |
| 37902 |   | Tafoya, Ray | E | rtafoya@example.net | 575 555 0163 | HC 75 Box 41 | Chama | NM | 87520 | USA | 1974-02-11 | 178 | 84 | 28 | 3 |
| 38120 | 5120 | Lindqvist, Carol | H | clindqvist@example.com | 970-555-0136 | 88 Navajo Trail | Pagosa Springs | CO | 81147 | USA | 1958-08-25 | 165 | 61 | 25 | 2 |
| 38121 | 5120 | Lindqvist, Per | H |   | 970-555-0136 | 88 Navajo Trail | Pagosa Springs | CO | 81147 | USA | 1955-01-19 | 180 | 79 | 28.5 | 2 |
| 38655 | 4410 | Archuleta, Denise M | L | Denise.Archuleta@example.com | (575) 555-0142 | 412 Pine St | Chama | NM | 87520-0218 | USA | 1981-03-09 | 168 | 64 | 24.5 | 2 |
| 38656 | 4410 | Archuleta, Mateo | L |   |   | 412 Pine St | Chama | NM | 87520-0218 | USA | 2011-07-22 | 173 | 61 | 27.5 | 2 |
| 38657 | 4410 | Archuleta, Lucia | L |   |   | 412 Pine St | Chama | NM | 87520-0218 | USA | 2016-10-02 | 137 | 32 | 22 | 1 |
| 52391 |   | Ocampo Rivas, Pilar | P | pilar.ocampo@example.com | +52 614 555 0108 | Av. Las Aguilas 310 | Chihuahua | CHH | 31110 | MEX | 1987-05-17 | 163 | 57 | 23.5 | 2 |
| 58844 | 5533 | Begay, Shawna | P | sbegay@example.com | 505-555-0185 | 1410 Cerrillos Rd Apt 12 | Santa Fe | NM | 87505 | USA | 1993-04-04 | 160 | 55 | 23.5 | 1 |
| 58845 | 5533 | Begay, Nolan | P |   |   | 1410 Cerrillos Rd Apt 12 | Santa Fe | NM | 87505 | USA | 2020-09-12 | 114 | 20 | 18.5 | 1 |
| 60102 |   | Harker, Tom | V | tom.harker@example.com | 303-555-0150 |   | Denver | CO | 80211 | USA | 1969-06-06 | 185 | 91 | 29.5 | 3 |
| 61177 |   | Pruitt, Jenna | P | jenna.pruitt@example.com | 405-555-0121 | 916 NW 22nd | Oklahoma City | OK | 73106-1440 |   | 1998-11-13 | 170 | 63 | 25.5 | 2 |
| 61190 |   | Sandoval, Luis | L |   | 5755550199 |   | Chama | NM | 87520 |   | 1979-10-30 |   |   |   |   |
| 61203 |   | Macleod, Fiona | P | fmacleod@example.com | +44 131 555 0170 |   | Edinburgh |   | EH3 9AB | GBR | 1985-02-20 | 167 | 60 | 24.5 | 2 |
| 61240 |   | Nguyen, Chris | P | chris.nguyen@example.com | 505-555-0128 | 7300 Menaul Blvd NE | Albuquerque | NM | 87110 | USA | 2002-01-27 | 175 | 72 | 27.5 | 2 |
| 61255 |   | Whitaker, Dale |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: ITEM**

| ITEM\_ID | SKU | ITEM\_DESC | DEPT\_CODE | CLASS\_CODE | AGE\_GRP | UOS\_CODE | LIST\_PRICE\_CENTS | TAXABLE | BARCODE | ACTIVE\_YN | UPDATED\_UTC |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1002 | R-SK-OLD-A | SKI PKG ADULT | RNT | SK1 | A | DAY | 4200 | 1 |   | N | 2024-10-21 16:42:07 |
| 1003 | R-SK-OLD-J | SKI PKG JUNIOR | RNT | SK1 | J | DAY | 3000 | 1 |   | N | 2024-10-21 16:31:07 |
| 1004 | R-SB-OLD-A | BOARD PKG ADULT | RNT | SB1 | A | DAY | 4500 | 1 |   | N | 2024-10-21 16:45:07 |
| 1006 | L-GRP-OLD-A | GROUP LESSON ADULT | LES | GRP | A | LSN | 6900 | 0 |   | N | 2024-10-21 16:18:07 |
| 1007 | L-GRP-OLD-C | GROUP LESSON CHILD | LES | GRP | C | LSN | 7900 | 0 |   | N | 2024-10-21 16:19:07 |
| 1008 | L-PVT-OLD | PRIVATE LESSON | LES | PVT |   | LSN | 21000 | 0 |   | N | 2024-10-21 16:13:07 |
| 1010 | R-SKSP-A | Sport Ski Package, Adult | RNT | SKSP | A | DAY | 4900 | 1 | 81400037370 | Y | 2026-10-07 16:16:52 |
| 1011 | R-SKSP-S | Sport Ski Package, Senior | RNT | SKSP | S | DAY | 4200 | 1 | 81400037407 | Y | 2026-10-22 20:16:23 |
| 1012 | R-SKSP-T | Sport Ski Package, Teen | RNT | SKSP | T | DAY | 4400 | 1 | 81400037444 | Y | 2026-10-17 17:15:58 |
| 1014 | R-SKSP-A-H | Sport Ski Package, Adult 1/2 Day | RNT | SKSP | A | HDY | 3700 | 1 | 81400037518 | Y | 2026-10-12 22:52:04 |
| 1015 | R-SKPF-A | Performance Ski Package, Adult | RNT | SKPF | A | DAY | 6400 | 1 | 81400037555 | Y | 2026-10-28 16:39:53 |
| 1016 | R-SKPF-T | Performance Ski Package, Teen | RNT | SKPF | T | DAY | 5800 | 1 | 81400037592 | Y | 2026-10-18 21:47:03 |
| 1018 | R-SKDM-A | Demo Ski Package | RNT | SKDM | A | DAY | 7900 | 1 | 81400037666 | Y | 2026-10-26 22:22:00 |
| 1019 | R-SKJR-J | Junior Ski Package 7-12 | RNT | SKJR | J | DAY | 3600 | 1 | 81400037703 | Y | 2026-10-25 22:16:08 |
| 1020 | R-SKJR-C | Junior Ski Package 3-6 | RNT | SKJR | C | DAY | 2900 | 1 | 81400037740 | Y | 2026-10-24 20:39:41 |
| 1022 | R-SBSP-A | Sport Board Package, Adult | RNT | SBSP | A | DAY | 5200 | 1 | 81400037814 | Y | 2026-10-12 17:06:25 |
| 1023 | R-SBSP-T | Sport Board Package, Teen | RNT | SBSP | T | DAY | 4600 | 1 | 81400037851 | Y | 2026-10-29 19:58:47 |
| 1024 | R-SBPF-A | Performance Board Package | RNT | SBPF | A | DAY | 6600 | 1 | 81400037888 | Y | 2026-10-30 15:49:43 |
| 1026 | R-SBJR-J | Junior Board Package | RNT | SBJR | J | DAY | 3800 | 1 | 81400037962 | Y | 2026-10-21 16:10:29 |
| 1027 | R-SKO-A | Skis Only | RNT | SKO | A | DAY | 3800 | 1 | 81400037999 | Y | 2026-10-27 17:16:34 |
| 1028 | R-SBO-A | Board Only | RNT | SBO | A | DAY | 3900 | 1 | 81400038036 | Y | 2026-10-06 17:41:00 |
| 1030 | R-BTS | Ski Boots Only | RNT | BTS |   | DAY | 2200 | 1 | 81400038110 | Y | 2026-10-19 17:22:56 |
| 1031 | R-BTB | Board Boots Only | RNT | BTB |   | DAY | 2200 | 1 | 81400038147 | Y | 2026-10-23 21:04:19 |
| 1032 | R-HLM | Helmet | RNT | HLM |   | DAY | 1200 | 1 | 81400038184 | Y | 2026-10-19 22:22:00 |
| 1034 | R-POL | Poles | RNT | POL |   | DAY | 800 | 1 | 81400038258 | Y | 2026-10-16 17:50:16 |
| 1035 | R-GOG | Goggles | RNT | GOG |   | DAY | 1000 | 1 | 81400038295 | Y | 2026-10-10 22:22:56 |
| 1036 | R-BIB | Bib + Jacket Set | RNT | BIB |   | DAY | 3400 | 1 | 81400038332 | Y | 2026-10-21 15:33:15 |
| 1038 | R-XCP-A | XC Ski Package, Adult | RNT | XCP | A | DAY | 3200 | 1 | 81400038406 | Y | 2026-10-10 18:48:47 |
| 1039 | R-XCP-J | XC Ski Package, Junior | RNT | XCP | J | DAY | 2200 | 1 | 81400038443 | Y | 2026-10-20 16:21:21 |
| 1040 | R-SSH | Snowshoes w/ Poles | RNT | SSH |   | DAY | 2400 | 1 | 81400038480 | Y | 2026-10-29 15:25:21 |
| 1042 | R-SSH-H | Snowshoes w/ Poles 1/2 Day | RNT | SSH |   | HDY | 1600 | 1 | 81400038554 | Y | 2026-10-25 16:19:16 |
| 1043 | R-SLA | Season Lease, Adult | RNT | SLA | A | SSN | 32900 | 1 | 81400038591 | Y | 2026-10-30 16:19:29 |
| 1044 | R-SLJ | Season Lease, Junior | RNT | SLJ | J | SSN | 19900 | 1 | 81400038628 | Y | 2026-10-19 19:32:07 |
| 1046 | L-GRPF-A | Group Lesson Full Day, Adult | LES | GRPF | A | LSN | 11900 | 0 | 81400038702 | Y | 2026-10-23 15:58:18 |
| 1047 | L-GRPF-J | Group Lesson Full Day 7-12 | LES | GRPF | J | LSN | 14900 | 0 | 81400038739 | Y | 2026-10-11 22:35:34 |
| 1048 | L-GRPF-C | Little Elk Full Day 3-6 | LES | GRPF | C | LSN | 16900 | 0 | 81400038776 | Y | 2026-10-26 16:00:37 |
| 1050 | L-GRPH-A | Group Lesson 1/2 Day, Adult | LES | GRPH | A | LSN | 8400 | 0 | 81400038850 | Y | 2026-10-06 20:51:12 |
| 1051 | L-GRPH-T | Group Lesson 1/2 Day, Teen | LES | GRPH | T | LSN | 8400 | 0 | 81400038887 | Y | 2026-10-14 16:02:35 |
| 1052 | L-GRPH-J | Group Lesson 1/2 Day 7-12 | LES | GRPH | J | LSN | 9900 | 0 | 81400038924 | Y | 2026-10-18 21:47:29 |
| 1054 | L-FTM-A | First-Timer Package, Adult | LES | FTM | A | LSN | 12900 | 0 | 81400038998 | Y | 2026-10-28 15:11:57 |
| 1055 | L-FTM-T | First-Timer Package, Teen | LES | FTM | T | LSN | 12900 | 0 | 81400039035 | Y | 2026-10-16 15:39:12 |
| 1056 | L-FTM-J | First-Timer Package 7-12 | LES | FTM | J | LSN | 13900 | 0 | 81400039072 | Y | 2026-10-12 21:12:53 |
| 1058 | L-PRV1 | Private Lesson 1 Hr | LES | PRV1 |   | LSN | 16500 | 0 | 81400039146 | Y | 2026-10-28 20:53:24 |
| 1059 | L-PRV3 | Private Lesson 3 Hr | LES | PRV3 |   | LSN | 39500 | 0 | 81400039183 | Y | 2026-10-07 20:02:11 |
| 1060 | L-PRV6 | Private Lesson All Day | LES | PRV6 |   | LSN | 69000 | 0 | 81400039220 | Y | 2026-10-07 16:18:14 |
| 1062 | L-MWK-J | Saturday Rippers 6 Wk | LES | MWK | J | LSN | 54000 | 0 | 81400039294 | Y | 2026-10-09 22:38:52 |
| 1063 | L-ADP | Adaptive Lesson 2 Hr | LES | ADP |   | LSN | 9500 | 0 | 81400039331 | Y | 2026-10-20 16:14:38 |
| 1064 | S-TUN | Tune, Full | SVC | TUN |   | EA | 5500 | 1 | 81400039368 | Y | 2026-10-16 19:01:42 |
| 1066 | S-WAX | Hot Wax | SVC | WAX |   | EA | 2200 | 1 | 81400039442 | Y | 2026-10-20 17:19:34 |
| 1067 | S-DWV | Damage Waiver | SVC | DWV |   | EA | 600 | 0 | 81400039479 | Y | 2026-10-19 18:53:27 |
| 1068 | S-LTF | Late Return Fee | SVC | LTF |   | EA | 1500 | 0 | 81400039516 | Y | 2026-10-30 19:42:13 |
| 1070 | S-RPL | Lost/Damaged Gear Charge | SVC | RPL |   | EA | 0 | 0 | 81400039590 | Y | 2026-10-21 17:45:45 |
| 1071 | S-DEP | Gear Deposit | SVC | DEP |   | EA | 10000 | 0 | 81400039627 | Y | 2026-10-15 15:57:14 |

**Sheet: TKT**

| TKT\_ID | TKT\_NO | TKT\_TYPE | STATUS | SHOP\_ID | CUST\_ID | BOOK\_SRC | OPENED\_UTC | CLOSED\_UTC | CASHIER\_ID | DISC\_CODE | TKT\_DISC\_CENTS | TAX\_CENTS | TOTAL\_CENTS | ORIG\_TKT\_ID | NOTES |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 301144 | 00217 | S | C | 1 | 20417 |   | 2023-12-27 16:12:38 | 2023-12-28 23:20:44 | 12 |   | 0 | 891 | 11691 |   |   |
| 301871 | 01044 | S | C | 7 | 22064 | GRP | 2024-01-11 20:20:27 | 2024-01-19 22:50:20 | 21 | SCHOOL | 10000 | 6475 | 113875 |   | PO 2231 - bus arrives 8:45 |
| 304920 | 03310 | S | C | 1 | 1 |   | 2024-02-17 15:31:25 | 2024-02-17 23:05:56 | 12 |   | 0 | 371 | 5471 |   |   |
| 305188 | 00871 | S | C | 4 | 24873 | PHN | 2024-02-20 17:02:58 | 2024-02-24 19:10:13 | 14 |   | 0 | 0 | 21000 |   |   |
| 352610 | 00958 | S | C | 1 | 52391 | AGT | 2025-12-20 18:15:34 | 2025-12-31 00:02:47 | 12 | TOUR12 | 6000 | 2955 | 53855 |   |   |
| 398102 | 00004 | S | O | 3 | 38655 | WALK | 2026-11-07 17:40:58 |   | 12 |   | 0 | 1642 | 21542 |   |   |
| 398127 | 00011 | S | C | 6 | 38120 | WALK | 2026-11-28 16:05:14 | 2026-11-28 21:41:17 | 30 | PASS20 | 1280 | 422 | 5542 |   |   |
| 410355 | 00102 | S | C | 2 | 60102 | LDG | 2026-12-04 15:44:38 | 2026-12-04 23:12:34 | 22 |   | 0 | 182 | 2382 |   | comp per GM |
| 410361 | 00412 | S | B | 1 | 61177 | WEB | 2026-12-05 02:52:21 |   | 30 | EARLY10 | 1920 | 1425 | 19305 |   |   |
| 410377 | 00420 | S | V | 1 | 61190 | WALK | 2026-12-05 15:33:25 | 2026-12-05 15:41:44 | 14 |   | 0 | 404 | 5304 |   | wrong size entered, redo |
| 410378 | 00421 | S | C | 1 | 61190 | WALK | 2026-12-05 15:42:15 | 2026-12-05 22:57:33 | 14 | LOCAL10 | 490 | 364 | 15374 |   |   |
| 410402 | 00118 | S | C | 4 | 61203 | WEB | 2026-12-05 17:03:20 | 2026-12-06 19:30:58 | 22 |   | 0 | 0 | 12900 |   |   |
| 410419 | 00433 | S | C | 1 | 1 | KSK | 2026-12-05 18:58:04 | 2026-12-05 23:22:37 | 12 |   | 0 | 809 | 10609 |   |   |
| 410433 | 00441 | S | O | 1 | 20417 | WALK | 2026-12-06 00:20:53 |   | 30 | LOCAL25 | 2500 | 2892 | 59152 |   | night pickup for Sun. Boots for Mateo 27.5 not 27 |
| 410440 | 00031 | S | C | 5 | 58844 | MOB | 2026-12-06 03:14:28 | 2026-12-06 22:40:06 | 14 |   | 0 | 239 | 20039 |   |   |
| 410452 | 00452 | S | C | 1 | 61240 | WALK | 2026-12-06 16:14:31 | 2026-12-07 00:31:59 | 21 |   | 0 | 429 | 7129 |   |   |
| 410460 | 00035 | R | C | 5 | 58844 | WALK | 2026-12-07 16:26:33 | 2026-12-07 16:27:34 | 22 |   | 0 | 0 | 16900 | 410440 | sick, left at 10. Randy OK'd |
| 410466 | 00129 | S | Q | 4 | 22064 | GRP | 2026-12-07 17:10:21 |   | 30 | SCHOOL | 90000 | 6930 | 321930 |   | waiting on district approval |
| 410471 | 00040 | S | C | 6 | 61255 | WALK | 2026-12-07 17:50:22 | 2026-12-07 20:33:23 | 22 |   | 0 | 264 | 3464 |   |   |
| 410475 | 00461 | S | C | 1 | 37902 | WALK | 2026-12-07 19:15:51 | 2026-12-07 19:40:31 | 14 |   | 0 | 227 | 7477 |   | lost pole + strap |
| 410480 | 00009 | S | C | 99 | 1 | WALK | 2026-12-07 21:02:51 | 2026-12-07 21:05:41 | 14 |   | 0 | 404 | 5304 |   | new hire practice |

… (more columns in the original file)

**Sheet: TKT\_LINE**

| TKT\_ID | LINE\_NO | LINE\_TYPE | LINE\_STATUS | ITEM\_ID | RENTER\_CUST\_ID | QTY | START\_DT | END\_DT | UNIT\_PRICE\_CENTS | EXT\_CENTS | LINE\_DISC\_CENTS | TAX\_CENTS | INSTR\_ID | ASSET\_TAG | RETURNED\_UTC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 301144 | 1 | I | A | 1002 |   | 1 | 2023-12-27 | 2023-12-28 | 4200 | 8400 | 0 | 693 |   | BR05095 | 2023-12-28 23:18:38 |
| 301144 | 2 | I | A | 1032 |   | 1 | 2023-12-27 | 2023-12-28 | 1200 | 2400 | 0 | 198 |   | BR16379 | 2023-12-28 23:18:39 |
| 301871 | 1 | I | A | 1003 |   | 22 | 2024-01-19 | 2024-01-19 | 3000 | 66000 | 6600 | 4483 |   |   |   |
| 301871 | 2 | I | A | 1032 |   | 22 | 2024-01-19 | 2024-01-19 | 1200 | 26400 | 0 | 1992 |   |   |   |
| 301871 | 3 | I | A | 1007 |   | 4 | 2024-01-19 | 2024-01-19 | 7900 | 31600 | 0 | 0 | 311 |   |   |
| 304920 | 1 | I | A | 1004 |   | 1 | 2024-02-17 | 2024-02-17 | 4500 | 4500 | 0 | 371 |   | BR05134 | 2024-02-17 23:04:06 |
| 304920 | 2 | W | A | 1067 |   | 1 | 2024-02-17 | 2024-02-17 | 600 | 600 | 0 | 0 |   |   |   |
| 305188 | 1 | I | A | 1008 |   | 1 | 2024-02-24 | 2024-02-24 | 21000 | 21000 | 0 | 0 | 304 |   |   |
| 352610 | 1 | I | A | 1010 |   | 2 | 2025-12-28 | 2025-12-30 | 4900 | 29400 | 0 | 2161 |   |   |   |
| 352610 | 2 | I | A | 1019 |   | 1 | 2025-12-28 | 2025-12-30 | 3600 | 10800 | 0 | 794 |   |   |   |
| 352610 | 3 | W | A | 1067 |   | 3 | 2025-12-28 | 2025-12-30 | 600 | 1800 | 0 | 0 |   |   |   |
| 352610 | 4 | I | A | 1047 |   | 1 | 2025-12-28 | 2025-12-28 | 14900 | 14900 | 0 | 0 | 318 |   |   |
| 398102 | 1 | I | A | 1044 | 38657 | 1 | 2026-11-07 | 2027-04-11 | 19900 | 19900 | 0 | 1642 |   | BR15549 |   |
| 398127 | 1 | I | A | 1038 | 38120 | 1 | 2026-11-28 | 2026-11-28 | 3200 | 3200 | 0 | 211 |   | BR18074 | 2026-11-28 21:40:38 |
| 398127 | 2 | I | A | 1038 | 38121 | 1 | 2026-11-28 | 2026-11-28 | 3200 | 3200 | 0 | 211 |   | BR15544 | 2026-11-28 21:40:03 |
| 410355 | 1 | I | A | 1018 |   | 1 | 2026-12-04 | 2026-12-04 | 7900 | 7900 | 7900 | 0 |   | BR04088 | 2026-12-04 23:10:35 |
| 410355 | 2 | I | A | 1066 |   | 1 | 2026-12-04 | 2026-12-04 | 2200 | 2200 | 0 | 182 |   |   |   |
| 410361 | 1 | I | A | 1022 |   | 1 | 2026-12-19 | 2026-12-21 | 5200 | 15600 | 0 | 1158 |   |   |   |
| 410361 | 2 | I | A | 1032 |   | 1 | 2026-12-19 | 2026-12-21 | 1200 | 3600 | 0 | 267 |   |   |   |
| 410361 | 3 | W | A | 1067 |   | 1 | 2026-12-19 | 2026-12-21 | 600 | 600 | 0 | 0 |   |   |   |
| 410377 | 1 | I | A | 1010 |   | 1 | 2026-12-05 | 2026-12-05 | 4900 | 4900 | 0 | 404 |   |   |   |
| 410378 | 1 | I | A | 1010 |   | 1 | 2026-12-05 | 2026-12-05 | 4900 | 4900 | 0 | 364 |   | BR01276 | 2026-12-05 22:55:22 |
| 410378 | 2 | W | A | 1067 |   | 1 | 2026-12-05 | 2026-12-05 | 600 | 600 | 0 | 0 |   |   |   |
| 410378 | 3 | D | A | 1071 |   | 1 | 2026-12-05 | 2026-12-05 | 10000 | 10000 | 0 | 0 |   |   |   |
| 410402 | 1 | I | A | 1054 |   | 1 | 2026-12-06 | 2026-12-06 | 12900 | 12900 | 0 | 0 | 322 |   |   |
| 410419 | 1 | I | A | 1014 |   | 2 | 2026-12-05 | 2026-12-05 | 3700 | 7400 | 0 | 611 |   | BR12077 | 2026-12-05 23:20:15 |
| 410419 | 2 | I | A | 1032 |   | 2 | 2026-12-05 | 2026-12-05 | 1200 | 2400 | 0 | 198 |   | BR03168 | 2026-12-05 23:20:38 |
| 410433 | 1 | I | A | 1010 | 38655 | 1 | 2026-12-06 | 2026-12-08 | 4900 | 14700 | 0 | 1132 |   | BR05263 |   |
| 410433 | 2 | I | A | 1016 | 38656 | 1 | 2026-12-06 | 2026-12-08 | 5800 | 17400 | 1740 | 1206 |   | BR02537 |   |
| 410433 | 3 | I | A | 1032 |   | 2 | 2026-12-06 | 2026-12-08 | 1200 | 7200 | 0 | 554 |   |   |   |
| 410433 | 4 | W | A | 1067 |   | 2 | 2026-12-06 | 2026-12-08 | 600 | 1200 | 0 | 0 |   |   |   |
| 410433 | 5 | D | A | 1071 |   | 2 | 2026-12-06 | 2026-12-08 | 10000 | 20000 | 0 | 0 |   |   |   |
| 410440 | 1 | I | A | 1048 | 58845 | 1 | 2026-12-06 | 2026-12-06 | 16900 | 16900 | 0 | 0 | 327 |   |   |
| 410440 | 2 | I | A | 1020 | 58845 | 1 | 2026-12-06 | 2026-12-06 | 2900 | 2900 | 0 | 239 |   | BR18842 | 2026-12-06 22:38:05 |
| 410452 | 1 | I | A | 1022 |   | 1 | 2026-12-06 | 2026-12-06 | 5200 | 5200 | 0 | 429 |   | BR19794 | 2026-12-07 00:30:54 |
| 410452 | 2 | I | X | 1035 |   | 1 | 2026-12-06 | 2026-12-06 | 1000 | 1000 | 0 | 0 |   |   |   |
| 410452 | 3 | F | A | 1068 |   | 1 | 2026-12-06 | 2026-12-06 | 1500 | 1500 | 0 | 0 |   |   |   |
| 410460 | 1 | I | A | 1048 | 58845 | 1 | 2026-12-06 | 2026-12-06 | 16900 | 16900 | 0 | 0 |   |   |   |
| 410466 | 1 | I | A | 1052 |   | 30 | 2027-01-22 | 2027-01-22 | 9900 | 297000 | 0 | 0 |   |   |   |
| 410466 | 2 | I | A | 1019 |   | 30 | 2027-01-22 | 2027-01-22 | 3600 | 108000 | 0 | 6930 |   |   |   |
| 410471 | 1 | I | A | 1042 |   | 2 | 2026-12-07 | 2026-12-07 | 1600 | 3200 | 0 | 264 |   | BR03077 | 2026-12-07 20:30:31 |
| 410475 | 1 | I | A | 1064 |   | 1 | 2026-12-07 | 2026-12-07 | 5500 | 5500 | 2750 | 227 |   |   |   |
| 410475 | 2 | F | A | 1070 |   | 1 | 2026-12-07 | 2026-12-07 | 4500 | 4500 | 0 | 0 |   |   |   |
| 410480 | 1 | I | A | 1010 |   | 1 | 2026-12-07 | 2026-12-07 | 4900 | 4900 | 0 | 404 |   |   |   |
