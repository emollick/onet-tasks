-- ligx_warehouse.sql
-- Lakeshore Independent Grocers Exchange: warehouse (dw) and mart tables fed by member registers
-- PostgreSQL 15.  Last change 2025-11-18 THenderson (load_batch_id on every fact)

CREATE SCHEMA IF NOT EXISTS dw;
CREATE SCHEMA IF NOT EXISTS mart;

-- ---------------------------------------------------------------- reference tables kept by LIGX, not by member feeds
CREATE TABLE dw.dim_store (            -- one row per version of a store
    store_key      integer      PRIMARY KEY,
    store_nbr      char(4)      NOT NULL,
    member_id      char(3)      NOT NULL,
    store_nm       varchar(60)  NOT NULL,
    street         varchar(60),
    city           varchar(40),
    county         varchar(40),
    tz_name        varchar(40)  NOT NULL,
    sales_sqft     integer,
    eff_from       date         NOT NULL,
    eff_to         date         NOT NULL,   -- last day the version applies
    is_current     char(1)      NOT NULL
);
CREATE TABLE dw.dim_date (             -- 4-5-4 retail calendar, weeks run Sunday to Saturday
    date_key       integer      PRIMARY KEY,
    cal_date       date         NOT NULL,
    dow            char(3)      NOT NULL,
    fiscal_year    smallint     NOT NULL,
    fiscal_period  smallint     NOT NULL,
    fiscal_week    smallint     NOT NULL
);
CREATE TABLE dw.dim_category (category_cd char(4) PRIMARY KEY, category_nm varchar(40) NOT NULL);
CREATE TABLE dw.dim_channel  (channel_cd  char(4) PRIMARY KEY, channel_nm  varchar(50) NOT NULL);
CREATE TABLE dw.dim_tender   (tender_cd   char(4) PRIMARY KEY, tender_nm   varchar(40) NOT NULL);

-- ---------------------------------------------------------------- fed by member registers
CREATE TABLE dw.dim_product (          -- shared by all members
    product_key    integer      PRIMARY KEY,          -- assigned by the loader
    gtin14         char(14),                          -- NULL only on product_key -1
    id_scope       char(3)      NOT NULL,             -- 'G', or the member_id for a number the member assigned itself
    product_desc   varchar(60)  NOT NULL,
    brand          varchar(40),
    size_qty       numeric(8,2),
    size_uom       varchar(6),
    sold_by        char(2),                           -- EA or LB
    category_cd    char(4)      NOT NULL REFERENCES dw.dim_category,   -- a feed proposes it on first load; the steward owns it afterwards
    created_dt     date         NOT NULL,
    UNIQUE (gtin14, id_scope)
);

CREATE TABLE dw.fact_ticket (          -- one row per completed sale or return
    ticket_nk         varchar(30)   PRIMARY KEY,
    store_key         integer       NOT NULL REFERENCES dw.dim_store,
    sale_date_key     integer       NOT NULL REFERENCES dw.dim_date,
    sale_ts_local     timestamp     NOT NULL,
    register_nbr      smallint      NOT NULL,
    ticket_type_cd    char(4)       NOT NULL,         -- SALE or RTRN
    channel_cd        char(4)       NOT NULL REFERENCES dw.dim_channel,
    loyalty_hash      char(64),                       -- coded shopper value, see Member Data Rules section 4
    line_ct           smallint      NOT NULL,
    merch_net_amt     numeric(10,2) NOT NULL,         -- equals the sum of net_sales_amt on the ticket's lines
    nonmerch_amt      numeric(10,2) NOT NULL,         -- everything else the register collected or paid out on the ticket, before tax
    tax_amt           numeric(10,2) NOT NULL,         -- all sales tax on the ticket
    tender_total_amt  numeric(10,2) NOT NULL,
    source_system_cd  char(2)       NOT NULL,         -- TP, CS, RP, BL
    load_batch_id     integer       NOT NULL
);

CREATE TABLE dw.fact_sales_line (      -- one row per merchandise line
    ticket_nk         varchar(30)   NOT NULL REFERENCES dw.fact_ticket,
    line_nbr          smallint      NOT NULL,
    store_key         integer       NOT NULL REFERENCES dw.dim_store,
    sale_date_key     integer       NOT NULL REFERENCES dw.dim_date,
    product_key       integer       NOT NULL REFERENCES dw.dim_product,
    unit_qty          numeric(9,2)  NOT NULL,
    weight_lb         numeric(9,2),                   -- required when the product is sold by LB
    gross_sales_amt   numeric(10,2) NOT NULL,
    retail_disc_amt   numeric(10,2) NOT NULL,         -- gross_sales_amt - retail_disc_amt = net_sales_amt
    net_sales_amt     numeric(10,2) NOT NULL,         -- Member Data Rules section 2
    mfr_coupon_amt    numeric(10,2),                  -- NULL when the feed cannot tell
    tax_amt           numeric(10,2),
    cost_amt          numeric(10,2),                  -- cost in effect on the sale date, extended
    promo_fl          char(1)       NOT NULL,         -- Y when sold for less than the everyday price
    source_system_cd  char(2)       NOT NULL,
    load_batch_id     integer       NOT NULL,
    PRIMARY KEY (ticket_nk, line_nbr)
);

CREATE TABLE dw.fact_tender (          -- one row per tender kept
    ticket_nk         varchar(30)   NOT NULL REFERENCES dw.fact_ticket,
    tender_seq        smallint      NOT NULL,
    store_key         integer       NOT NULL REFERENCES dw.dim_store,
    sale_date_key     integer       NOT NULL REFERENCES dw.dim_date,
    tender_cd         char(4)       NOT NULL REFERENCES dw.dim_tender,
    tender_amt        numeric(10,2) NOT NULL,         -- what the store kept
    source_system_cd  char(2)       NOT NULL,
    load_batch_id     integer       NOT NULL,
    PRIMARY KEY (ticket_nk, tender_seq)
);

-- ---------------------------------------------------------------- marts, rebuilt weekly from dw
CREATE TABLE mart.category_week (      -- member reports
    fiscal_year       smallint      NOT NULL,
    fiscal_week       smallint      NOT NULL,
    store_nbr         char(4)       NOT NULL,
    category_cd       char(4)       NOT NULL,         -- 'ALL' = store total
    net_sales_amt     numeric(12,2) NOT NULL,
    gross_sales_amt   numeric(12,2) NOT NULL,
    retail_disc_amt   numeric(12,2) NOT NULL,
    mfr_coupon_amt    numeric(12,2),
    unit_qty          numeric(12,2) NOT NULL,
    weight_lb         numeric(12,2),
    basket_ct         integer       NOT NULL,         -- Member Data Rules section 2
    gross_margin_amt  numeric(12,2),                  -- net sales less cost
    PRIMARY KEY (fiscal_year, fiscal_week, store_nbr, category_cd)
);

CREATE TABLE mart.item_week (          -- shared with brokers: products under a common number only
    fiscal_year       smallint      NOT NULL,
    fiscal_week       smallint      NOT NULL,
    member_id         char(3)       NOT NULL,
    gtin14            char(14)      NOT NULL,
    product_desc      varchar(60)   NOT NULL,
    brand             varchar(40),
    category_cd       char(4)       NOT NULL,
    net_sales_amt     numeric(12,2) NOT NULL,
    mfr_coupon_amt    numeric(12,2),
    unit_qty          numeric(12,2) NOT NULL,
    avg_unit_price    numeric(9,4),                   -- net sales per unit for the week
    store_ct          smallint      NOT NULL,         -- stores selling
    PRIMARY KEY (fiscal_year, fiscal_week, member_id, gtin14)
);
