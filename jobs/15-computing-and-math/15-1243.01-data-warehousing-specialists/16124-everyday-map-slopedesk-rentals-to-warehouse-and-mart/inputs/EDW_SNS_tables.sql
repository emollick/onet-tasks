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
