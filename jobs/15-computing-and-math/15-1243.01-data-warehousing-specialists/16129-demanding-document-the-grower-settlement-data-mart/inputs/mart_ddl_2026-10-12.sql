/* ---------------------------------------------------------------------------
   LG-SQL02 / LGDW        Generate Scripts > schema [mart], tables + views
   Scripted 2026-10-12 08:41 (Central) by dhernandez
   Options: PK/UQ = yes, FK = yes, indexes = yes, data = no, extended props = no
   --------------------------------------------------------------------------- */
USE [LGDW]
GO

/* ===== dimensions ======================================================== */

CREATE TABLE mart.dim_date (
    date_key            int           NOT NULL,
    cal_date            date          NOT NULL,
    day_name            varchar(9)    NOT NULL,
    iso_week            tinyint       NOT NULL,
    week_start_date     date          NOT NULL,
    month_key           int           NOT NULL,
    month_name          varchar(9)    NOT NULL,
    quarter_no          tinyint       NOT NULL,
    cal_year            smallint      NOT NULL,
    season_year         smallint      NOT NULL,   -- Oct-Sep, named for the year it ends in
    is_weekend          bit           NOT NULL,
    is_banking_day_mx   bit           NOT NULL,
    CONSTRAINT PK_dim_date PRIMARY KEY CLUSTERED (date_key)
)
GO

CREATE TABLE mart.dim_grower (
    grower_key          int IDENTITY(1,1) NOT NULL,
    grower_id           varchar(10)   NOT NULL,
    grower_name         nvarchar(80)  NOT NULL,
    contact_name        nvarchar(60)  NULL,
    contact_mobile      varchar(20)   NULL,
    tax_id              varchar(13)   NULL,
    bank_clabe          char(18)      NULL,
    region_cd           char(3)       NOT NULL,
    contract_type       char(4)       NOT NULL,
    commission_pct      decimal(5,4)  NOT NULL,
    pay_currency        char(3)       NOT NULL,
    qc_program_cd       char(4)       NOT NULL,
    eff_from            date          NOT NULL,
    eff_to              date          NOT NULL,
    is_current          bit           NOT NULL,
    row_hash            binary(32)    NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_dim_grower PRIMARY KEY CLUSTERED (grower_key),
    CONSTRAINT UQ_dim_grower_ver UNIQUE (grower_id, eff_from)
)
GO

CREATE TABLE mart.dim_item (
    item_key            int IDENTITY(1,1) NOT NULL,
    item_cd             varchar(12)   NOT NULL,
    commodity           varchar(30)   NOT NULL,
    variety             varchar(30)   NULL,
    pack_style          varchar(30)   NOT NULL,
    size_cd             varchar(8)    NULL,
    net_lb_per_carton   decimal(6,2)  NOT NULL,
    organic_flag        bit           NOT NULL,
    active_flag         bit           NOT NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_dim_item PRIMARY KEY CLUSTERED (item_key),
    CONSTRAINT UQ_dim_item_cd UNIQUE (item_cd)
)
GO

CREATE TABLE mart.dim_facility (
    facility_key        int           NOT NULL,
    facility_cd         char(3)       NOT NULL,
    facility_name       varchar(40)   NOT NULL,
    city                varchar(30)   NOT NULL,
    dock_doors          smallint      NULL,
    cold_rooms          smallint      NULL,
    CONSTRAINT PK_dim_facility PRIMARY KEY CLUSTERED (facility_key)
)
GO

CREATE TABLE mart.dim_customer (
    customer_key        int IDENTITY(1,1) NOT NULL,
    customer_no         varchar(10)   NOT NULL,
    customer_name       varchar(80)   NOT NULL,
    customer_class      varchar(20)   NULL,
    city                varchar(40)   NULL,
    state_cd            char(2)       NULL,
    credit_terms        varchar(10)   NULL,
    active_flag         bit           NOT NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_dim_customer PRIMARY KEY CLUSTERED (customer_key),
    CONSTRAINT UQ_dim_customer_no UNIQUE (customer_no)
)
GO

CREATE TABLE mart.dim_lot (
    lot_key             int IDENTITY(1,1) NOT NULL,
    lot_no              varchar(14)   NOT NULL,
    lot_type            char(1)       NOT NULL,
    grower_id           varchar(10)   NULL,
    item_key            int           NOT NULL,
    facility_key        int           NOT NULL,
    pallets_in          smallint      NULL,
    coo_cd              char(2)       NULL,
    status_cd           char(1)       NOT NULL,
    opened_ts           datetime2(0)  NOT NULL,
    closed_ts           datetime2(0)  NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_dim_lot PRIMARY KEY CLUSTERED (lot_key),
    CONSTRAINT UQ_dim_lot_no UNIQUE (lot_no)
)
GO

CREATE TABLE mart.dim_charge_type (
    charge_type_key     int           NOT NULL,
    charge_cd           char(4)       NOT NULL,
    charge_name         varchar(40)   NOT NULL,
    charge_group        varchar(20)   NOT NULL,
    calc_basis          varchar(20)   NOT NULL,
    sort_order          tinyint       NOT NULL,
    CONSTRAINT PK_dim_charge_type PRIMARY KEY CLUSTERED (charge_type_key)
)
GO

/* ===== bridge ============================================================ */

CREATE TABLE mart.bridge_lot_genealogy (
    parent_lot_key      int           NOT NULL,
    child_lot_key       int           NOT NULL,
    repack_date_key     int           NOT NULL,
    repack_no           varchar(12)   NOT NULL,
    cartons_used        int           NOT NULL,
    alloc_pct           decimal(9,6)  NOT NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_bridge_lot_genealogy PRIMARY KEY CLUSTERED (parent_lot_key, child_lot_key)
)
GO

/* ===== facts ============================================================= */

CREATE TABLE mart.fact_lot_receipt (
    receipt_key         bigint IDENTITY(1,1) NOT NULL,
    lot_key             int           NOT NULL,
    grower_key          int           NOT NULL,
    item_key            int           NOT NULL,
    facility_key        int           NOT NULL,
    receipt_date_key    int           NOT NULL,
    receipt_ts          datetime2(0)  NOT NULL,
    entry_no            varchar(14)   NULL,
    pallets             smallint      NOT NULL,
    cartons             int           NOT NULL,
    net_lb              decimal(12,2) NOT NULL,
    qc_result_cd        char(1)       NULL,
    qc_score            tinyint       NULL,
    pulp_temp_f         decimal(4,1)  NULL,
    late_flag           bit           NOT NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_fact_lot_receipt PRIMARY KEY NONCLUSTERED (receipt_key),
    CONSTRAINT UQ_fact_lot_receipt_lot UNIQUE (lot_key)
)
GO

CREATE TABLE mart.fact_shipment_line (
    shipment_line_key   bigint IDENTITY(1,1) NOT NULL,
    shipment_no         varchar(12)   NOT NULL,
    line_no             smallint      NOT NULL,
    lot_key             int           NOT NULL,
    customer_key        int           NOT NULL,
    item_key            int           NOT NULL,
    facility_key        int           NOT NULL,
    order_date_key      int           NOT NULL,
    ship_date_key       int           NOT NULL,
    cartons             int           NOT NULL,
    unit_price          decimal(9,4)  NOT NULL,
    sales_amt           decimal(12,2) NOT NULL,
    credit_amt          decimal(12,2) NOT NULL,
    net_sales_amt       AS (sales_amt - credit_amt) PERSISTED,
    load_ts             datetime2(0)  NOT NULL,
    update_ts           datetime2(0)  NULL,
    CONSTRAINT PK_fact_shipment_line PRIMARY KEY NONCLUSTERED (shipment_line_key),
    CONSTRAINT UQ_fact_shipment_line UNIQUE (shipment_no, line_no)
)
GO

CREATE TABLE mart.fact_lot_settlement (
    settlement_key      bigint IDENTITY(1,1) NOT NULL,
    settlement_no       varchar(12)   NOT NULL,
    version_no          tinyint       NOT NULL,
    row_type            char(1)       NOT NULL,
    lot_key             int           NOT NULL,
    grower_key          int           NOT NULL,
    settle_date_key     int           NOT NULL,
    paid_date_key       int           NULL,
    cartons_settled     int           NOT NULL,
    gross_sales_amt     decimal(12,2) NOT NULL,
    total_charges_amt   decimal(12,2) NOT NULL,
    net_return_amt      decimal(12,2) NOT NULL,
    fx_rate             decimal(10,4) NULL,
    net_return_mxn      decimal(14,2) NULL,
    traced_sales_amt    decimal(12,2) NULL,
    restate_reason_cd   char(3)       NULL,
    is_current          bit           NOT NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_fact_lot_settlement PRIMARY KEY NONCLUSTERED (settlement_key),
    CONSTRAINT UQ_fact_lot_settlement UNIQUE (settlement_no, version_no, row_type)
)
GO

CREATE TABLE mart.fact_settlement_charge (
    charge_key          bigint IDENTITY(1,1) NOT NULL,
    settlement_key      bigint        NOT NULL,
    line_no             smallint      NOT NULL,
    charge_type_key     int           NOT NULL,
    rate_pct            decimal(5,4)  NULL,
    basis_amt           decimal(12,2) NULL,
    charge_amt          decimal(12,2) NOT NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_fact_settlement_charge PRIMARY KEY NONCLUSTERED (charge_key),
    CONSTRAINT UQ_fact_settlement_charge UNIQUE (settlement_key, line_no)
)
GO

CREATE TABLE mart.fact_lot_inventory_daily (
    snapshot_date_key   int           NOT NULL,
    lot_key             int           NOT NULL,
    facility_key        int           NOT NULL,
    item_key            int           NOT NULL,
    cartons_on_hand     int           NOT NULL,
    cartons_committed   int           NOT NULL,
    days_in_house       smallint      NOT NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_fact_lot_inventory_daily PRIMARY KEY CLUSTERED (snapshot_date_key, lot_key)
)
GO

/* ===== reference / aggregate / control =================================== */

CREATE TABLE mart.ref_fx_rate (
    rate_date           date          NOT NULL,
    from_ccy            char(3)       NOT NULL,
    to_ccy              char(3)       NOT NULL,
    fix_rate            decimal(10,4) NOT NULL,
    source_cd           varchar(10)   NOT NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_ref_fx_rate PRIMARY KEY CLUSTERED (rate_date, from_ccy, to_ccy)
)
GO

CREATE TABLE mart.agg_grower_month (
    month_key           int           NOT NULL,
    grower_key          int           NOT NULL,
    lots_received       int           NOT NULL,
    cartons_received    int           NOT NULL,
    gross_sales_amt     decimal(14,2) NOT NULL,
    net_return_amt      decimal(14,2) NOT NULL,
    load_ts             datetime2(0)  NOT NULL,
    CONSTRAINT PK_agg_grower_month PRIMARY KEY CLUSTERED (month_key, grower_key)
)
GO

CREATE TABLE mart.etl_load_audit (
    audit_id            bigint IDENTITY(1,1) NOT NULL,
    proc_name           varchar(60)   NOT NULL,
    started_ts          datetime2(0)  NOT NULL,
    ended_ts            datetime2(0)  NULL,
    rows_inserted       int           NULL,
    rows_updated        int           NULL,
    status_cd           char(1)       NOT NULL,
    error_msg           nvarchar(400) NULL,
    CONSTRAINT PK_etl_load_audit PRIMARY KEY CLUSTERED (audit_id)
)
GO

/* ===== foreign keys ====================================================== */

ALTER TABLE mart.fact_lot_receipt WITH CHECK ADD CONSTRAINT FK_flr_lot      FOREIGN KEY (lot_key)          REFERENCES mart.dim_lot (lot_key)
ALTER TABLE mart.fact_lot_receipt WITH CHECK ADD CONSTRAINT FK_flr_grower   FOREIGN KEY (grower_key)       REFERENCES mart.dim_grower (grower_key)
ALTER TABLE mart.fact_lot_receipt WITH CHECK ADD CONSTRAINT FK_flr_item     FOREIGN KEY (item_key)         REFERENCES mart.dim_item (item_key)
ALTER TABLE mart.fact_lot_receipt WITH CHECK ADD CONSTRAINT FK_flr_facility FOREIGN KEY (facility_key)     REFERENCES mart.dim_facility (facility_key)
ALTER TABLE mart.fact_lot_receipt WITH CHECK ADD CONSTRAINT FK_flr_date     FOREIGN KEY (receipt_date_key) REFERENCES mart.dim_date (date_key)
GO
ALTER TABLE mart.fact_shipment_line WITH CHECK ADD CONSTRAINT FK_fsl_lot      FOREIGN KEY (lot_key)       REFERENCES mart.dim_lot (lot_key)
ALTER TABLE mart.fact_shipment_line WITH CHECK ADD CONSTRAINT FK_fsl_customer FOREIGN KEY (customer_key)  REFERENCES mart.dim_customer (customer_key)
ALTER TABLE mart.fact_shipment_line WITH CHECK ADD CONSTRAINT FK_fsl_shipdate FOREIGN KEY (ship_date_key) REFERENCES mart.dim_date (date_key)
GO
/* no other foreign keys found in schema [mart] */

/* ===== indexes =========================================================== */

CREATE CLUSTERED INDEX CX_fact_lot_receipt    ON mart.fact_lot_receipt    (receipt_date_key)
CREATE CLUSTERED INDEX CX_fact_shipment_line  ON mart.fact_shipment_line  (ship_date_key)
CREATE CLUSTERED INDEX CX_fact_lot_settlement ON mart.fact_lot_settlement (settle_date_key)
CREATE CLUSTERED INDEX CX_fact_settle_charge  ON mart.fact_settlement_charge (settlement_key)
CREATE INDEX IX_fls_lot     ON mart.fact_lot_settlement (lot_key) INCLUDE (is_current, net_return_amt)
CREATE INDEX IX_fsl_lot     ON mart.fact_shipment_line (lot_key) INCLUDE (cartons, sales_amt, credit_amt)
CREATE INDEX IX_blg_child   ON mart.bridge_lot_genealogy (child_lot_key) INCLUDE (alloc_pct)
CREATE INDEX IX_dg_current  ON mart.dim_grower (grower_id) INCLUDE (grower_key) WHERE is_current = 1
GO

/* ===== views ============================================================= */

CREATE VIEW mart.v_settlement_current
AS
/* feeds Power BI "Grower Returns" */
SELECT  s.settlement_no,
        s.version_no,
        l.lot_no,
        g.grower_id,
        g.grower_name,
        g.region_cd,
        g.commission_pct,
        d.cal_date          AS settle_date,
        p.cal_date          AS paid_date,
        s.cartons_settled,
        s.gross_sales_amt,
        s.total_charges_amt,
        s.net_return_amt,
        s.net_return_mxn
FROM    mart.fact_lot_settlement s
JOIN    mart.dim_lot    l ON l.lot_key    = s.lot_key
JOIN    mart.dim_grower g ON g.grower_key = s.grower_key
JOIN    mart.dim_date   d ON d.date_key   = s.settle_date_key
LEFT JOIN mart.dim_date p ON p.date_key   = s.paid_date_key
WHERE   s.is_current = 1
GO

CREATE VIEW mart.v_dock_receipts
AS
/* feeds Power BI "Dock Board - History" */
SELECT  d.cal_date          AS receipt_date,
        d.week_start_date,
        f.facility_cd,
        l.lot_no,
        g.grower_id,
        g.grower_name,
        g.region_cd,
        i.commodity,
        r.pallets,
        r.cartons,
        r.qc_result_cd
FROM    mart.fact_lot_receipt r
JOIN    mart.dim_date     d ON d.date_key     = r.receipt_date_key
JOIN    mart.dim_facility f ON f.facility_key = r.facility_key
JOIN    mart.dim_lot      l ON l.lot_key      = r.lot_key
JOIN    mart.dim_grower   g ON g.grower_key   = r.grower_key
JOIN    mart.dim_item     i ON i.item_key     = r.item_key
GO
/* end of script */
