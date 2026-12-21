# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GrowerMart\_Guide\_2024.docx

[Open the file](inputs/GrowerMart_Guide_2024.docx) · Word document, 78 KB

Version 1.2, May 20, 2024. Priya Vandenberg, Data Warehouse Developer

#### What it is

The grower mart (schema mart in LGDW on LG-SQL02) holds receiving, shipping and settlement data from PackTrak, for grower returns reporting. History starts January 2, 2024, backloaded at go-live on April 2, 2024.

#### Model

(picture)

Star schema around the lot. Facts in yellow, dimensions in blue. Not shown: daily inventory, FX rates, audit log.

#### Tables

| **Table**                | **One row per**                  | **Notes**                                                                  |
|--------------------------|----------------------------------|----------------------------------------------------------------------------|
| dim_grower               | Grower per set of contract terms | Type 2 on terms. Join facts on grower_key.                                 |
| dim_item                 | Item code                        |                                                                            |
| dim_customer             | Customer                         |                                                                            |
| dim_facility             | Building                         | Maintained by hand                                                         |
| dim_lot                  | Lot, received or repack          |                                                                            |
| dim_charge_type          | Charge code                      | Maintained by hand                                                         |
| dim_date                 | Day                              | Through 2030                                                               |
| bridge_lot_genealogy     | Parent lot and repack lot        | alloc_pct adds to 1 for each repack lot                                    |
| fact_lot_receipt         | Received lot                     | Every completed receipt                                                    |
| fact_shipment_line       | Invoiced shipment line           | credit_amt is updated when claims settle                                   |
| fact_lot_settlement      | Lot                              | All amounts additive                                                       |
| fact_settlement_charge   | Charge line on a settlement      | All amounts additive                                                       |
| fact_lot_inventory_daily | Lot per day                      | Do not add across days                                                     |
| agg_grower_month         | Grower per month                 | Built on the 3rd for the grower packet. Fastest source for monthly totals. |
| ref_fx_rate              | Banking day                      | Banxico FIX, USD to MXN                                                    |

#### Schedule

Everything runs overnight and is ready before the office opens. Order is stage, dimensions, repack bridge, facts, then exchange rates and the Power BI refresh. Monthly aggregate on the 3rd. On failure I get an email.

#### Status codes

| **Column**        | **Values**                                                |
|-------------------|-----------------------------------------------------------|
| dim_lot.lot_type  | R received, P repack                                      |
| dim_lot.status_cd | O open, C sold out or dumped, S settled                   |
| qc_result_cd      | P pass, C conditional, F fail, blank = not inspected      |
| contract_type     | CONS consignment, MING consignment with minimum guarantee |

#### Business rules

- Net return = gross sales less total charges. Gross sales is net of customer credits.

- Commission rate comes from the contract.

- Season runs October through September and is named for the year it ends in.

- Weeks run Monday to Sunday.

- A grower_key, item_key, customer_key or facility_key of -1 means the code was not found when the row was loaded.

- Amounts are US dollars unless the column name ends in \_mxn.

## grower\_statements\_2\_lots.pdf

[Open the file](inputs/grower_statements_2_lots.pdf) · PDF, 44 KB

```
--- page 1 of 2 ---
Llano Grande Fresh Distributors, LLC
P.O. Box 5519, McAllen, TX 78502  ·  Grower Accounting
GROWER SETTLEMENT STATEMENT - RESTATED
Settlement no.
LS-43999  version 2
Grower
Huertas Palo Blanco SA de CV  (G-0101)
Lot no.
2608-33927
Contract
Consignment
Product
Limes, Persian, 40 lb, 175s
Received
08/18/2026 9:38 PM, McAllen
Cartons received
1,080
Settlement date
10/06/2026
Pay run
Fri 10/09/2026
Prepared / approved
B. Jackson / D. Johnston
Basis
Rate
USD
Shipped from lot, 780 cartons
18,888.00
Shipped via repack RP2608-3935, our share 75%
5,805.00
Shipped via repack RP2609-3962, our share 30%
1,123.20
Less customer credits
(400.00)
Gross sales after credits
25,416.20
Commission
25,416.20
10.00%
(2,541.62)
Inbound freight
(2,150.00)
Bridge crossing & broker
(385.00)
Cooling & handling
1,080 ctn
0.35
(378.00)
QC inspection
1 lot
95.00
(95.00)
Repack labor & cartons
300 ctn
1.10
(330.00)
Total deductions
(5,879.62)
NET RETURN TO GROWER
19,536.58
Payable in MXN
Net USD
Banxico FIX
MXN
This version, 10/06/2026
19,536.58
18.2831
357,189.25
Version 1, 09/22/2026, paid 09/25/2026
18,780.58
18.1642
341,134.21
Additional return due, at 10/06/2026 FIX
756.00
18.2831
13,822.02
Reason for restatement: customer claim reduced from 1,240.00 to 400.00 (our lot, 160 cartons shipped 08/28/2026).
Paid by SPEI to account on file.
Questions: Barbara Jackson, Grower Settlements

--- page 2 of 2 ---
Llano Grande Fresh Distributors, LLC
P.O. Box 5519, McAllen, TX 78502  ·  Grower Accounting
GROWER SETTLEMENT STATEMENT
Settlement no.
LS-44175  version 1
Grower
Productores de Tres Ríos SPR de RL  (G-0168)
Lot no.
2609-34297
Contract
Consignment
Product
Jalapeño, 35 lb, LG
Received
09/10/2026 3:12 PM, McAllen
Cartons received
180
Settlement date
10/02/2026
Pay run
Fri 10/09/2026
Prepared / approved
B. Jackson / auto-post
Basis
Rate
USD
Shipped from lot, 180 cartons
3,240.00
Gross sales after credits
3,240.00
Commission
3,240.00
12.00%
(388.80)
Inbound freight
(360.00)
Bridge crossing & broker
(140.00)
Cooling & handling
180 ctn
0.35
(63.00)
Total deductions
(951.80)
NET RETURN TO GROWER
2,288.20
Payable in USD. Paid by wire to account on file.
Questions: Barbara Jackson, Grower Settlements
```

## janice\_walkthrough\_request.eml

[Open the file](inputs/janice_walkthrough_request.eml) · email, 2 KB

```
From: Janice Webb <jwebb@stroudibarra.com>
To: Denise Johnston <djohnston@llanograndeproduce.com>
Cc: Dwight Hernandez <dhernandez@llanograndeproduce.com>
Date: Fri, 09 Oct 2026 10:37:05 -0500
Subject: Grower settlements walkthrough - what we need

Denise, Dwight,

Thanks for the time on Wednesday. Fieldwork starts Monday, October 26. Before then we'd like system documentation for the grower settlement mart, since the returns report we'll be testing comes from it. A single document with the diagrams plus the data dictionary is fine. It goes into our workpapers, and two of my staff will be working from it.

Specifically, we want to be able to follow:

A. The process from truck arrival to grower payment: who does each step, and where the approvals are.

B. When the mart is loaded, in what order, and what happens when a step fails.

C. Completeness. On what basis can we say every lot received is in the receipts table? If some are not, which ones and why.

D. For any month: (i) net grower returns and deductions by type as posted in that month, which we will agree to the GL by settlement date, and (ii) the same figures as they stand today. Please say which tables and filters give each one, and why they differ.

E. Two worked traces through the mart tables to the grower statement. I picked lots 2608-33927 and 2609-34297. Barbara gave me the statements, attached for reference. Please show the amounts at each step and explain any figure that doesn't agree to the statement.

We don't need access to the system itself at this point.

Regards,
Janice Webb, CPA
Stroud Ibarra & Co., PLLC
McAllen, Texas
```

## jin\_first\_reports.eml

[Open the file](inputs/jin_first_reports.eml) · email, 1 KB

```
From: Jin Willis <jwillis@llanograndeproduce.com>
To: Dwight Hernandez <dhernandez@llanograndeproduce.com>
Date: Thu, 08 Oct 2026 16:12:40 -0500
Subject: Re: first reports

Hi Dwight,

Here's what I've collected from people this week. I know T-SQL fine, I just don't know this mart. If the docs could tell me which tables, which joins and which filters for each of these, I can write the queries myself.

1. Alexander - lots and cartons received by week (Mon-Sun) by grower region, last season vs the season before.
2. Denise - commission we earned as a % of sales, by grower, by month of settlement.
3. Barbara - each type of deduction per carton settled, by commodity, season to date.
4. Evelyn - sales by grower for a given customer, including fruit that went out in repack lots. She wants to be able to say whose fruit a customer actually got.
5. Sharon - cartons on hand at month end by commodity and building.
6. Alexander again - % of trucks arriving late for their appointment, by building.

For 2 I was going to start from v_settlement_current since it already has the commission % on it.

I'll be working in SSMS, then moving things to Power BI once they're signed off.

Thanks,
Jin
```

## mart\_ddl\_2026-10-12.sql

[Open the file](inputs/mart_ddl_2026-10-12.sql) · SQL code, 14 KB

```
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
```

## mart\_load\_procs\_2026-10-12.sql

[Open the file](inputs/mart_load_procs_2026-10-12.sql) · SQL code, 21 KB

```
/* ---------------------------------------------------------------------------
   LG-SQL02 / LGDW        Generate Scripts > schema [mart], stored procedures
   Scripted 2026-10-12 08:44 (Central) by dhernandez
   14 procedures, in name order. Called from SQL Agent, see job export.
   stg.* tables are filled by the SSIS package LGDW_Stage.dtsx.
   --------------------------------------------------------------------------- */
USE [LGDW]
GO

/* =========================================================================
   mart.usp_audit_end
   ========================================================================= */
CREATE PROCEDURE mart.usp_audit_end
    @audit_id bigint, @ins int, @upd int, @status char(1), @msg nvarchar(400) = NULL
AS
SET NOCOUNT ON;
UPDATE mart.etl_load_audit
   SET ended_ts = SYSDATETIME(), rows_inserted = @ins, rows_updated = @upd,
       status_cd = @status, error_msg = @msg
 WHERE audit_id = @audit_id;
GO

/* =========================================================================
   mart.usp_audit_start      status R = running, S = success, F = failed
   ========================================================================= */
CREATE PROCEDURE mart.usp_audit_start
    @proc varchar(60), @audit_id bigint OUTPUT
AS
SET NOCOUNT ON;
INSERT mart.etl_load_audit (proc_name, started_ts, status_cd)
VALUES (@proc, SYSDATETIME(), 'R');
SET @audit_id = SCOPE_IDENTITY();
GO

/* =========================================================================
   mart.usp_load_agg_grower_month
   2024-04-15 PV  created, for the monthly grower packet
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_agg_grower_month
    @month_key int
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_agg_grower_month', @a OUTPUT;

DELETE mart.agg_grower_month WHERE month_key = @month_key;

INSERT mart.agg_grower_month
      (month_key, grower_key, lots_received, cartons_received, gross_sales_amt, net_return_amt, load_ts)
SELECT @month_key, r.grower_key, COUNT(*), SUM(r.cartons),
       ISNULL(SUM(s.gross_sales_amt), 0), ISNULL(SUM(s.net_return_amt), 0), SYSDATETIME()
FROM   mart.fact_lot_receipt r
JOIN   mart.dim_date d                 ON d.date_key = r.receipt_date_key
LEFT JOIN mart.fact_lot_settlement s   ON s.lot_key = r.lot_key AND s.is_current = 1
WHERE  d.month_key = @month_key
GROUP BY r.grower_key;

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_bridge_lot_genealogy
   One row per parent lot / child lot on a repack ticket.
   2024-04-02 PV  created
   2026-04-19 PV  took it out of the nightly, it was running 40+ min and
                  pushing into the fact load. Now in LGDW_050_Weekly.
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_bridge_lot_genealogy
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_bridge_lot_genealogy', @a OUTPUT;

TRUNCATE TABLE mart.bridge_lot_genealogy;

INSERT mart.bridge_lot_genealogy
      (parent_lot_key, child_lot_key, repack_date_key, repack_no, cartons_used, alloc_pct, load_ts)
SELECT p.lot_key,
       c.lot_key,
       CONVERT(int, CONVERT(char(8), k.repack_ts, 112)),
       k.repack_no,
       k.cartons_used,
       CAST(k.cartons_used AS decimal(18,6))
            / SUM(k.cartons_used) OVER (PARTITION BY k.new_lot_no),
       SYSDATETIME()
FROM   stg.repack_input k                 -- full history, not windowed
JOIN   mart.dim_lot p ON p.lot_no = k.source_lot_no
JOIN   mart.dim_lot c ON c.lot_no = k.new_lot_no;

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_dim_customer                     overwrite, no history
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_dim_customer
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_dim_customer', @a OUTPUT;

MERGE mart.dim_customer AS t
USING stg.customer      AS s ON t.customer_no = s.cust_no
WHEN MATCHED AND EXISTS (SELECT s.cust_name, s.cust_class, s.city, s.state_cd, s.terms_cd, s.active_flag
                         EXCEPT
                         SELECT t.customer_name, t.customer_class, t.city, t.state_cd, t.credit_terms, t.active_flag)
    THEN UPDATE SET customer_name = s.cust_name, customer_class = s.cust_class, city = s.city,
                    state_cd = s.state_cd, credit_terms = s.terms_cd, active_flag = s.active_flag,
                    load_ts = SYSDATETIME()
WHEN NOT MATCHED BY TARGET
    THEN INSERT (customer_no, customer_name, customer_class, city, state_cd, credit_terms, active_flag, load_ts)
         VALUES (s.cust_no, s.cust_name, s.cust_class, s.city, s.state_cd, s.terms_cd, s.active_flag, SYSDATETIME());

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, NULL, 'S';
GO

/* =========================================================================
   mart.usp_load_dim_grower
   History on region, contract type, commission %, pay currency.
   Name / contact / bank / tax id / QC program are just overwritten.
   2024-04-02 PV  created
   2025-08-11 PV  added qc_program_cd
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_dim_grower
AS
SET NOCOUNT ON;
DECLARE @a bigint, @ins int, @upd int;
EXEC mart.usp_audit_start 'usp_load_dim_grower', @a OUTPUT;

SELECT s.*,
       HASHBYTES('SHA2_256', CONCAT_WS('|', s.region_cd, s.contract_type, s.commission_pct, s.pay_currency)) AS h
INTO   #g
FROM   stg.grower s;

/* overwrite columns */
UPDATE d
   SET grower_name    = s.grower_name,
       contact_name   = s.contact_name,
       contact_mobile = s.contact_mobile,
       tax_id         = s.tax_id,
       bank_clabe     = s.bank_clabe,
       qc_program_cd  = s.qc_program_cd,
       load_ts        = SYSDATETIME()
FROM   mart.dim_grower d
JOIN   #g s ON s.grower_id = d.grower_id
WHERE  d.is_current = 1
  AND  EXISTS (SELECT s.grower_name, s.contact_name, s.contact_mobile, s.tax_id, s.bank_clabe, s.qc_program_cd
               EXCEPT
               SELECT d.grower_name, d.contact_name, d.contact_mobile, d.tax_id, d.bank_clabe, d.qc_program_cd);
SET @upd = @@ROWCOUNT;

/* close the old version ... */
UPDATE d
   SET eff_to = s.terms_eff_date, is_current = 0
FROM   mart.dim_grower d
JOIN   #g s ON s.grower_id = d.grower_id
WHERE  d.is_current = 1 AND d.row_hash <> s.h;

/* ... and open the new one (also picks up brand new growers) */
INSERT mart.dim_grower
      (grower_id, grower_name, contact_name, contact_mobile, tax_id, bank_clabe, region_cd, contract_type,
       commission_pct, pay_currency, qc_program_cd, eff_from, eff_to, is_current, row_hash, load_ts)
SELECT s.grower_id, s.grower_name, s.contact_name, s.contact_mobile, s.tax_id, s.bank_clabe, s.region_cd,
       s.contract_type, s.commission_pct, s.pay_currency, s.qc_program_cd, s.terms_eff_date, '9999-12-31', 1, s.h,
       SYSDATETIME()
FROM   #g s
WHERE  NOT EXISTS (SELECT 1 FROM mart.dim_grower d WHERE d.grower_id = s.grower_id AND d.is_current = 1);
SET @ins = @@ROWCOUNT;

EXEC mart.usp_audit_end @a, @ins, @upd, 'S';
GO

/* =========================================================================
   mart.usp_load_dim_item                         overwrite, no history
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_dim_item
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_dim_item', @a OUTPUT;

MERGE mart.dim_item AS t
USING stg.item      AS s ON t.item_cd = s.item_cd
WHEN MATCHED AND EXISTS (SELECT s.commodity, s.variety, s.pack_desc, s.size_cd, s.net_lb, s.organic_yn, s.active_flag
                         EXCEPT
                         SELECT t.commodity, t.variety, t.pack_style, t.size_cd, t.net_lb_per_carton,
                                CASE t.organic_flag WHEN 1 THEN 'Y' ELSE 'N' END, t.active_flag)
    THEN UPDATE SET commodity = s.commodity, variety = s.variety, pack_style = s.pack_desc, size_cd = s.size_cd,
                    net_lb_per_carton = s.net_lb, organic_flag = CASE s.organic_yn WHEN 'Y' THEN 1 ELSE 0 END,
                    active_flag = s.active_flag, load_ts = SYSDATETIME()
WHEN NOT MATCHED BY TARGET
    THEN INSERT (item_cd, commodity, variety, pack_style, size_cd, net_lb_per_carton, organic_flag, active_flag, load_ts)
         VALUES (s.item_cd, s.commodity, s.variety, s.pack_desc, s.size_cd, s.net_lb,
                 CASE s.organic_yn WHEN 'Y' THEN 1 ELSE 0 END, s.active_flag, SYSDATETIME());

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, NULL, 'S';
GO

/* =========================================================================
   mart.usp_load_dim_lot
   Received lots (R) and repack lots (P) together. Overwrite.
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_dim_lot
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_dim_lot', @a OUTPUT;

WITH src AS (
    SELECT r.lot_no, 'R' AS lot_type, r.grower_id, r.item_cd, r.facility_cd, r.pallets AS pallets_in,
           r.coo_cd, r.lot_status, r.rcv_ts AS opened_ts, r.closed_ts
    FROM   stg.receipt r
    WHERE  r.rcv_status = 'C'
    UNION ALL
    SELECT h.new_lot_no, 'P', NULL, h.item_cd, h.facility_cd, NULL,
           h.coo_cd, h.lot_status, h.repack_ts, h.closed_ts
    FROM   stg.repack_header h
)
MERGE mart.dim_lot AS t
USING (SELECT s.*, ISNULL(i.item_key, -1) AS item_key, ISNULL(f.facility_key, -1) AS facility_key
       FROM src s
       LEFT JOIN mart.dim_item     i ON i.item_cd     = s.item_cd
       LEFT JOIN mart.dim_facility f ON f.facility_cd = s.facility_cd) AS s
   ON t.lot_no = s.lot_no
WHEN MATCHED AND (t.status_cd <> s.lot_status OR ISNULL(t.closed_ts,'19000101') <> ISNULL(s.closed_ts,'19000101'))
    THEN UPDATE SET status_cd = s.lot_status, closed_ts = s.closed_ts, load_ts = SYSDATETIME()
WHEN NOT MATCHED BY TARGET
    THEN INSERT (lot_no, lot_type, grower_id, item_key, facility_key, pallets_in, coo_cd, status_cd, opened_ts, closed_ts, load_ts)
         VALUES (s.lot_no, s.lot_type, s.grower_id, s.item_key, s.facility_key, s.pallets_in, s.coo_cd, s.lot_status,
                 s.opened_ts, s.closed_ts, SYSDATETIME());

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, NULL, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_lot_inventory_daily
   Nightly picture of what's in the coolers. Safe to rerun same day.
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_lot_inventory_daily
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int, @dk int = CONVERT(int, CONVERT(char(8), SYSDATETIME(), 112));
EXEC mart.usp_audit_start 'usp_load_fact_lot_inventory_daily', @a OUTPUT;

DELETE mart.fact_lot_inventory_daily WHERE snapshot_date_key = @dk;

INSERT mart.fact_lot_inventory_daily
      (snapshot_date_key, lot_key, facility_key, item_key, cartons_on_hand, cartons_committed, days_in_house, load_ts)
SELECT @dk, l.lot_key, l.facility_key, l.item_key, v.on_hand_ctn, v.committed_ctn, v.age_days, SYSDATETIME()
FROM   stg.inventory v
JOIN   mart.dim_lot l ON l.lot_no = v.lot_no
WHERE  v.on_hand_ctn > 0;

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_lot_receipt
   One row per received lot. Insert only, lots already here are left alone.
   2024-04-02 PV  created. LEFT JOIN to QC so lots with no inspection still load.
   2025-03-10 PV  leave out voided inspections (Sharon)
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_lot_receipt
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_fact_lot_receipt', @a OUTPUT;

INSERT mart.fact_lot_receipt
      (lot_key, grower_key, item_key, facility_key, receipt_date_key, receipt_ts, entry_no, pallets, cartons,
       net_lb, qc_result_cd, qc_score, pulp_temp_f, late_flag, load_ts)
SELECT l.lot_key,
       ISNULL(g.grower_key, -1),
       ISNULL(i.item_key, -1),
       ISNULL(f.facility_key, -1),
       CONVERT(int, CONVERT(char(8), r.rcv_ts, 112)),
       r.rcv_ts,
       r.entry_no,
       r.pallets,
       r.cartons,
       r.cartons * i.net_lb_per_carton,
       q.result_cd,
       q.score,
       r.pulp_temp_f,
       CASE WHEN DATEDIFF(MINUTE, r.appt_ts, r.rcv_ts) > 60 THEN 1 ELSE 0 END,
       SYSDATETIME()
FROM        stg.receipt        r
JOIN        mart.dim_lot       l ON l.lot_no      = r.lot_no
LEFT JOIN   mart.dim_item      i ON i.item_cd     = r.item_cd
LEFT JOIN   mart.dim_facility  f ON f.facility_cd = r.facility_cd
LEFT JOIN   mart.dim_grower    g ON g.grower_id   = r.grower_id
                                AND CAST(r.rcv_ts AS date) >= g.eff_from
                                AND CAST(r.rcv_ts AS date) <  g.eff_to
LEFT JOIN   stg.qc_inspection  q ON q.lot_no      = r.lot_no      -- not every lot gets inspected
WHERE  r.rcv_status = 'C'
  AND  q.result_cd <> 'V'
  AND  NOT EXISTS (SELECT 1 FROM mart.fact_lot_receipt x WHERE x.lot_key = l.lot_key);

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_lot_settlement
   2024-04-02 PV  created
   2024-11-20 PV  restatements: back out the old version, post the new one
   2025-06-02 PV  traced_sales_amt added (Denise wants to see that the
                  shipments behind a lot add up to what we settled on)
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_lot_settlement
AS
SET NOCOUNT ON;
DECLARE @a bigint, @ins int = 0, @upd int = 0;
EXEC mart.usp_audit_start 'usp_load_fact_lot_settlement', @a OUTPUT;

/* 1. posted versions we have not seen yet */
SELECT s.*, l.lot_key
INTO   #new
FROM   stg.settlement s
JOIN   mart.dim_lot l ON l.lot_no = s.lot_no
WHERE  s.status_cd = 'P'
  AND  NOT EXISTS (SELECT 1 FROM mart.fact_lot_settlement f
                   WHERE f.settlement_no = s.settlement_no AND f.version_no = s.version_no AND f.row_type = 'S');

BEGIN TRAN;

/* 2. back out the version being replaced: same row, signs flipped, dated the day of the restatement */
INSERT mart.fact_lot_settlement
      (settlement_no, version_no, row_type, lot_key, grower_key, settle_date_key, paid_date_key, cartons_settled,
       gross_sales_amt, total_charges_amt, net_return_amt, fx_rate, net_return_mxn, traced_sales_amt,
       restate_reason_cd, is_current, load_ts)
SELECT f.settlement_no, f.version_no, 'R', f.lot_key, f.grower_key,
       CONVERT(int, CONVERT(char(8), n.settle_date, 112)), NULL, -f.cartons_settled,
       -f.gross_sales_amt, -f.total_charges_amt, -f.net_return_amt, f.fx_rate, -f.net_return_mxn, -f.traced_sales_amt,
       n.restate_reason, 0, SYSDATETIME()
FROM   mart.fact_lot_settlement f
JOIN   #new n ON n.settlement_no = f.settlement_no
WHERE  f.is_current = 1 AND f.version_no < n.version_no;
SET @ins += @@ROWCOUNT;

UPDATE f SET is_current = 0
FROM   mart.fact_lot_settlement f
JOIN   #new n ON n.settlement_no = f.settlement_no
WHERE  f.is_current = 1 AND f.version_no < n.version_no;

/* 3. the new version */
INSERT mart.fact_lot_settlement
      (settlement_no, version_no, row_type, lot_key, grower_key, settle_date_key, paid_date_key, cartons_settled,
       gross_sales_amt, total_charges_amt, net_return_amt, fx_rate, net_return_mxn, traced_sales_amt,
       restate_reason_cd, is_current, load_ts)
SELECT n.settlement_no, n.version_no, 'S', n.lot_key,
       ISNULL(g.grower_key, -1),
       CONVERT(int, CONVERT(char(8), n.settle_date, 112)),
       NULL,
       n.cartons, n.gross_amt, n.charges_amt, n.net_amt,
       CASE WHEN g.pay_currency = 'MXN' THEN fx.fix_rate END,
       CASE WHEN g.pay_currency = 'MXN' THEN ROUND(n.net_amt * fx.fix_rate, 2) END,
       ISNULL(own.amt, 0) + ISNULL(rp.amt, 0),
       n.restate_reason, 1, SYSDATETIME()
FROM   #new n
LEFT JOIN mart.dim_grower g ON g.grower_id = n.grower_id AND g.is_current = 1
OUTER APPLY (SELECT TOP (1) x.fix_rate
             FROM   mart.ref_fx_rate x
             WHERE  x.from_ccy = 'USD' AND x.to_ccy = 'MXN' AND x.rate_date <= n.settle_date
             ORDER BY x.rate_date DESC) fx
OUTER APPLY (SELECT SUM(sl.net_sales_amt) AS amt              -- shipped straight off the lot
             FROM   mart.fact_shipment_line sl
             WHERE  sl.lot_key = n.lot_key) own
OUTER APPLY (SELECT SUM(sl.net_sales_amt * b.alloc_pct) AS amt -- shipped after repack
             FROM   mart.bridge_lot_genealogy b
             JOIN   mart.fact_shipment_line sl ON sl.lot_key = b.child_lot_key
             WHERE  b.parent_lot_key = n.lot_key) rp;
SET @ins += @@ROWCOUNT;

COMMIT;

/* 4. pay date comes through later, from the Friday run */
UPDATE f
   SET paid_date_key = CONVERT(int, CONVERT(char(8), s.paid_date, 112))
FROM   mart.fact_lot_settlement f
JOIN   stg.settlement s ON s.settlement_no = f.settlement_no AND s.version_no = f.version_no
WHERE  f.row_type = 'S' AND f.paid_date_key IS NULL AND s.paid_date IS NOT NULL;
SET @upd = @@ROWCOUNT;

EXEC mart.usp_audit_end @a, @ins, @upd, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_settlement_charge
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_settlement_charge
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_fact_settlement_charge', @a OUTPUT;

INSERT mart.fact_settlement_charge
      (settlement_key, line_no, charge_type_key, rate_pct, basis_amt, charge_amt, load_ts)
SELECT f.settlement_key, c.line_no, t.charge_type_key,
       CASE WHEN c.charge_cd = 'COMM' THEN c.rate END,
       c.basis_amt, c.charge_amt, SYSDATETIME()
FROM   stg.settlement_charge c
JOIN   mart.fact_lot_settlement f ON f.settlement_no = c.settlement_no
                                 AND f.version_no    = c.version_no
                                 AND f.row_type      = 'S'
JOIN   mart.dim_charge_type t     ON t.charge_cd     = c.charge_cd
WHERE  NOT EXISTS (SELECT 1 FROM mart.fact_settlement_charge x
                   WHERE x.settlement_key = f.settlement_key AND x.line_no = c.line_no);

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_shipment_line
   Invoiced lines. Credits keep moving for a while after invoicing.
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_shipment_line
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_fact_shipment_line', @a OUTPUT;

MERGE mart.fact_shipment_line AS t
USING (SELECT s.ship_no, s.line_no, l.lot_key,
              ISNULL(c.customer_key, -1) AS customer_key,
              ISNULL(i.item_key, -1)     AS item_key,
              ISNULL(f.facility_key, -1) AS facility_key,
              CONVERT(int, CONVERT(char(8), s.order_date, 112)) AS order_date_key,
              CONVERT(int, CONVERT(char(8), s.ship_ts, 112))    AS ship_date_key,
              s.cartons, s.price, ROUND(s.cartons * s.price, 2) AS sales_amt, ISNULL(s.credit_amt, 0) AS credit_amt
       FROM   stg.shipment_line s
       JOIN   mart.dim_lot           l ON l.lot_no      = s.lot_no

… (the rest is in the original file)
```

## mart\_profile\_2026-10-12.xlsx

[Open the file](inputs/mart_profile_2026-10-12.xlsx) · Excel workbook, 20 KB

**Sheet: Tables**

| LGDW / schema mart - profile run 2026-10-12 13:05 UTC (after the nightly).  Source: usp\_profile\_schema, exported by D. Hernandez |   |   |   |   |   |
|---|---|---|---|---|---|
| table\_name | row\_count | column\_count | min\_load\_ts | max\_load\_ts | data\_mb |
| agg\_grower\_month | 850 | 7 | 2024-04-15 16:20:00 | 2025-02-03 12:03:00 | 0.1 |
| bridge\_lot\_genealogy | 9195 | 7 | 2026-10-11 09:03:00 | 2026-10-11 09:03:00 | 1 |
| dim\_charge\_type | 8 | 6 |   |   | 0.1 |
| dim\_customer | 143 | 9 | 2024-04-02 08:00:00 | 2026-09-18 08:00:00 | 0.1 |
| dim\_date | 2649 | 12 |   |   | 0.3 |
| dim\_facility | 4 | 6 |   |   | 0.1 |
| dim\_grower | 210 | 17 | 2024-04-02 08:00:00 | 2026-10-02 07:16:00 | 0.1 |
| dim\_item | 54 | 10 | 2024-04-02 08:00:00 | 2025-09-29 07:17:00 | 0.1 |
| dim\_lot | 28953 | 12 | 2024-04-02 08:21:00 | 2026-10-12 07:21:00 | 3.4 |
| etl\_load\_audit | 10002 | 8 | 2024-04-03 07:15:00 | 2026-10-12 10:01:00 | 1.1 |
| fact\_lot\_inventory\_daily | 229523 | 8 | 2024-04-03 08:09:00 | 2026-10-12 08:09:00 | 14.1 |
| fact\_lot\_receipt | 21469 | 16 | 2024-04-02 08:47:00 | 2026-10-12 07:47:00 | 2.9 |
| fact\_lot\_settlement | 27449 | 18 | 2024-04-02 08:05:00 | 2026-10-10 08:05:00 | 4.2 |
| fact\_settlement\_charge | 131481 | 8 | 2024-04-02 08:07:00 | 2026-10-10 08:07:00 | 9.8 |
| fact\_shipment\_line | 127801 | 16 | 2024-04-02 08:51:00 | 2026-10-12 07:51:00 | 16.9 |
| ref\_fx\_rate | 699 | 6 | 2024-04-02 08:00:00 | 2026-10-10 10:01:00 | 0.1 |

**Sheet: Columns**

| LGDW / schema mart - profile run 2026-10-12 13:05 UTC (after the nightly).  Source: usp\_profile\_schema, exported by D. Hernandez |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| table\_name | ordinal | column\_name | data\_type | nullable | distinct\_values | pct\_null | min\_value | max\_value | sample\_values |
| agg\_grower\_month | 1 | month\_key | int | NO | 13 | 0 | 202401 | 202501 | 202401 \| 202402 \| 202403 |
| agg\_grower\_month | 2 | grower\_key | int | NO | 108 | 0 | 1 | 108 | 1 \| 6 \| 8 |
| agg\_grower\_month | 3 | lots\_received | int | NO | 54 | 0 | 1 | 72 | 2 \| 1 \| 3 |
| agg\_grower\_month | 4 | cartons\_received | int | NO | 796 | 0 | 180 | 75224 | 270 \| 1760 \| 800 |
| agg\_grower\_month | 5 | gross\_sales\_amt | decimal(14,2) | NO | 850 | 0 | 2753.7 | 1270012.76 | 401612.49 \| 63914.69 \| 20775.52 |
| agg\_grower\_month | 6 | net\_return\_amt | decimal(14,2) | NO | 850 | 0 | 2117.4 | 996992.5 | 323201.79 \| 48489.97 \| 16385.65 |
| agg\_grower\_month | 7 | load\_ts | datetime2(0) | NO | 11 | 0 | 2024-04-15 16:20:00 | 2025-02-03 12:03:00 | 2024-04-15 16:20:00 \| 2024-05-03 12:03:00 \| 2024-11-03 12:03:00 |
| bridge\_lot\_genealogy | 1 | parent\_lot\_key | int | NO | 7696 | 0 | 1 | 28805 | 5808 \| 13804 \| 44 |
| bridge\_lot\_genealogy | 2 | child\_lot\_key | int | NO | 4107 | 0 | 186 | 28945 | 1905 \| 6122 \| 6736 |
| bridge\_lot\_genealogy | 3 | repack\_date\_key | int | NO | 931 | 0 | 20240108 | 20261010 | 20260124 \| 20260811 \| 20260926 |
| bridge\_lot\_genealogy | 4 | repack\_no | varchar(12) | NO | 4107 | 0 | RT-2400001 | RT-2604107 | RT-2400223 \| RT-2400795 \| RT-2400909 |
| bridge\_lot\_genealogy | 5 | cartons\_used | int | NO | 145 | 0 | 16 | 300 | 144 \| 50 \| 69 |
| bridge\_lot\_genealogy | 6 | alloc\_pct | decimal(9,6) | NO | 6343 | 0 | 0.045455 | 1.0 | 1.0 \| 0.333333 \| 0.25 |
| bridge\_lot\_genealogy | 7 | load\_ts | datetime2(0) | NO | 1 | 0 | 2026-10-11 09:03:00 | 2026-10-11 09:03:00 | 2026-10-11 09:03:00 |
| dim\_charge\_type | 1 | charge\_type\_key | int | NO | 8 | 0 | 1 | 8 | 3 \| 5 \| 8 |
| dim\_charge\_type | 2 | charge\_cd | char(4) | NO | 8 | 0 | ADJ | XING | XING \| INSP \| ADJ |
| dim\_charge\_type | 3 | charge\_name | varchar(40) | NO | 8 | 0 | Bridge crossing &amp; broker | Repack labor &amp; cartons | Bridge crossing &amp; broker \| QC inspection \| Manual adjustment |
| dim\_charge\_type | 4 | charge\_group | varchar(20) | NO | 4 | 0 | Commission | Warehouse | Warehouse \| Freight \| Commission |
| dim\_charge\_type | 5 | calc\_basis | varchar(20) | NO | 6 | 0 | % of gross | Per lot | Actual \| % of gross \| Per carton in |
| dim\_charge\_type | 6 | sort\_order | tinyint | NO | 8 | 0 | 10 | 90 | 30 \| 50 \| 90 |
| dim\_customer | 1 | customer\_key | int | NO | 143 | 0 | -1 | 142 | 47 \| 71 \| 142 |
| dim\_customer | 2 | customer\_no | varchar(10) | NO | 143 | 0 | C20100 | UNKNOWN | C20422 \| C20590 \| C21087 |
| dim\_customer | 3 | customer\_name | varchar(80) | NO | 143 | 0 | Alamo City Produce | Westbank Tropicals of Houston | Mercado Central of Atlanta \| Gulf Prairie Grocers - Kansas City DC \| Plains States Produce II |
| dim\_customer | 4 | customer\_class | varchar(20) | YES | 4 | 0.7 | Foodservice | Wholesale | Wholesale \| Foodservice \| Retail DC |
| dim\_customer | 5 | city | varchar(40) | YES | 12 | 0.7 | Atlanta | Tulsa | Houston \| Atlanta \| Chicago |
| dim\_customer | 6 | state\_cd | char(2) | YES | 9 | 0.7 | CO | TX | TX \| GA \| IL |
| dim\_customer | 7 | credit\_terms | varchar(10) | YES | 3 | 0.7 | NET21 | PACA10 | NET21 \| PACA10 \| NET30 |
| dim\_customer | 8 | active\_flag | bit | NO | 2 | 0 | 0 | 1 | 1 \| 0 |
| dim\_customer | 9 | load\_ts | datetime2(0) | NO | 138 | 0 | 2024-04-02 08:00:00 | 2026-09-18 08:00:00 | 2024-12-19 08:00:00 \| 2025-10-07 08:00:00 \| 2024-09-25 08:00:00 |
| dim\_date | 1 | date\_key | int | NO | 2649 | 0 | 20231001 | 20301231 | 20260302 \| 20270517 \| 20301231 |
| dim\_date | 2 | cal\_date | date | NO | 2649 | 0 | 2023-10-01 | 2030-12-31 | 2026-03-02 \| 2027-05-17 \| 2030-12-31 |
| dim\_date | 3 | day\_name | varchar(9) | NO | 7 | 0 | Friday | Wednesday | Sunday \| Monday \| Tuesday |
| dim\_date | 4 | iso\_week | tinyint | NO | 53 | 0 | 1 | 53 | 40 \| 41 \| 42 |
| dim\_date | 5 | week\_start\_date | date | NO | 380 | 0 | 2023-09-25 | 2030-12-30 | 2023-10-02 \| 2023-10-09 \| 2023-10-16 |
| dim\_date | 6 | month\_key | int | NO | 87 | 0 | 202310 | 203012 | 202310 \| 202312 \| 202401 |
| dim\_date | 7 | month\_name | varchar(9) | NO | 12 | 0 | April | September | October \| December \| November |
| dim\_date | 8 | quarter\_no | tinyint | NO | 4 | 0 | 1 | 4 | 4 \| 3 \| 2 |
| dim\_date | 9 | cal\_year | smallint | NO | 8 | 0 | 2023 | 2030 | 2024 \| 2028 \| 2025 |
| dim\_date | 10 | season\_year | smallint | NO | 8 | 0 | 2024 | 2031 | 2024 \| 2028 \| 2025 |
| dim\_date | 11 | is\_weekend | bit | NO | 2 | 0 | 0 | 1 | 0 \| 1 |
| dim\_date | 12 | is\_banking\_day\_mx | bit | NO | 2 | 0 | 0 | 1 | 1 \| 0 |
| dim\_facility | 1 | facility\_key | int | NO | 4 | 0 | -1 | 3 | 1 \| 2 \| 3 |
| dim\_facility | 2 | facility\_cd | char(3) | NO | 4 | 0 | EDN | UNK | MCA \| PHR \| EDN |
| dim\_facility | 3 | facility\_name | varchar(40) | NO | 4 | 0 | Edinburg Cold Annex | Unknown | McAllen Main \| Pharr Bridge Dock \| Edinburg Cold Annex |
| dim\_facility | 4 | city | varchar(30) | NO | 4 | 0 | Edinburg | Unknown | McAllen \| Pharr \| Edinburg |
| dim\_facility | 5 | dock\_doors | smallint | YES | 3 | 25 | 6 | 22 | 14 \| 6 |
| dim\_facility | 6 | cold\_rooms | smallint | YES | 3 | 25 | 4 | 9 | 5 \| 4 |
| dim\_grower | 1 | grower\_key | int | NO | 210 | 0 | -1 | 209 | 70 \| 105 \| 209 |
| dim\_grower | 2 | grower\_id | varchar(10) | NO | 69 | 0 | G-0101 | UNKNOWN | G-0124 \| G-0133 \| G-0145 |
| dim\_grower | 3 | grower\_name | nvarchar(80) | NO | 72 | 0 | Agrícola Agua Fría SPR de RL de CV | Yolanda Villarreal Elizondo | Frutícola Cerro Prieto SPR de RL de CV \| Heriberto Cantú Villarreal \| Huertas La Esperanza SPR de RL de CV |
| dim\_grower | 4 | contact\_name | nvarchar(60) | YES | 66 | 0.48 | Arturo Arreola | Yolanda Villarreal Elizondo | Elvira Longoria \| Ignacio Magaña \| Heriberto Cantú Villarreal |
| dim\_grower | 5 | contact\_mobile | varchar(20) | YES | 68 | 0.48 | +52 229 491 6119 | +52 834 797 9581 | +52 81 922 1287 \| +52 667 757 8074 \| +52 33 557 7704 |
| dim\_grower | 6 | tax\_id | varchar(13) | YES | 61 | 9.52 | AAF080125XA6 | ZARE730131YYU | FCP191008M6K \| CAVH850309CMB \| HES0808185A9 |
| dim\_grower | 7 | bank\_clabe | char(18) | YES | 40 | 40.48 | 002112795003283258 | 072829181755210147 | 014125621949213525 \| 012423654379836942 \| 002783069723404252 |
| dim\_grower | 8 | region\_cd | char(3) | NO | 9 | 0 | JAL | VER | MIC \| VER \| SLP |
| dim\_grower | 9 | contract\_type | char(4) | NO | 3 | 0 | CONS | UNK | CONS \| MING \| UNK |
| dim\_grower | 10 | commission\_pct | decimal(5,4) | NO | 15 | 0 | 0.0 | 0.14 | 0.1 \| 0.11 \| 0.09 |
| dim\_grower | 11 | pay\_currency | char(3) | NO | 2 | 0 | MXN | USD | MXN \| USD |

… (108 more rows in the original file)

**Sheet: ValueCounts**

| LGDW / schema mart - profile run 2026-10-12 13:05 UTC (after the nightly).  Source: usp\_profile\_schema, exported by D. Hernandez |   |   |   |
|---|---|---|---|
| table\_name | column\_name | value | row\_count |
| agg\_grower\_month | month\_key | 202401 | 67 |
| agg\_grower\_month | month\_key | 202402 | 67 |
| agg\_grower\_month | month\_key | 202403 | 67 |
| agg\_grower\_month | month\_key | 202404 | 67 |
| agg\_grower\_month | month\_key | 202405 | 63 |
| agg\_grower\_month | month\_key | 202406 | 66 |
| agg\_grower\_month | month\_key | 202407 | 63 |
| agg\_grower\_month | month\_key | 202408 | 66 |
| agg\_grower\_month | month\_key | 202409 | 63 |
| agg\_grower\_month | month\_key | 202410 | 67 |
| agg\_grower\_month | month\_key | 202411 | 64 |
| agg\_grower\_month | month\_key | 202412 | 64 |
| agg\_grower\_month | month\_key | 202501 | 66 |
| dim\_grower | is\_current | 0 | 141 |
| dim\_grower | is\_current | 1 | 69 |
| dim\_grower | qc\_program\_cd | SKIP | 53 |
| dim\_grower | qc\_program\_cd | STD | 157 |
| dim\_grower | pay\_currency | MXN | 125 |
| dim\_grower | pay\_currency | USD | 85 |
| dim\_grower | region\_cd | JAL | 16 |
| dim\_grower | region\_cd | MIC | 41 |
| dim\_grower | region\_cd | NLE | 20 |
| dim\_grower | region\_cd | RGV | 19 |
| dim\_grower | region\_cd | SIN | 22 |
| dim\_grower | region\_cd | SLP | 31 |
| dim\_grower | region\_cd | TAM | 25 |
| dim\_grower | region\_cd | UNK | 1 |
| dim\_grower | region\_cd | VER | 35 |
| dim\_grower | contract\_type | CONS | 168 |
| dim\_grower | contract\_type | MING | 41 |
| dim\_grower | contract\_type | UNK | 1 |
| dim\_lot | lot\_type | P | 4108 |
| dim\_lot | lot\_type | R | 24845 |
| dim\_lot | status\_cd | C | 4446 |
| dim\_lot | status\_cd | O | 196 |
| dim\_lot | status\_cd | S | 24311 |
| fact\_lot\_receipt | facility\_key | 1 | 11824 |
| fact\_lot\_receipt | facility\_key | 2 | 7443 |
| fact\_lot\_receipt | facility\_key | 3 | 2202 |
| fact\_lot\_receipt | late\_flag | 0 | 126 |
| fact\_lot\_receipt | late\_flag | 1 | 21343 |
| fact\_lot\_receipt | qc\_result\_cd | C | 1361 |
| fact\_lot\_receipt | qc\_result\_cd | F | 320 |
| fact\_lot\_receipt | qc\_result\_cd | P | 17215 |
| fact\_lot\_receipt | qc\_result\_cd | (null) | 2573 |
| fact\_lot\_settlement | row\_type | R | 1569 |
| fact\_lot\_settlement | row\_type | S | 25880 |
| fact\_lot\_settlement | version\_no | 1 | 25770 |
| fact\_lot\_settlement | version\_no | 2 | 1567 |
| fact\_lot\_settlement | version\_no | 3 | 112 |
| fact\_lot\_settlement | is\_current | 0 | 3138 |
| fact\_lot\_settlement | is\_current | 1 | 24311 |
| fact\_lot\_settlement | restate\_reason\_cd | CLM | 1728 |
| fact\_lot\_settlement | restate\_reason\_cd | FRT | 604 |
| fact\_lot\_settlement | restate\_reason\_cd | PRC | 488 |
| fact\_lot\_settlement | restate\_reason\_cd | QTY | 318 |
| fact\_lot\_settlement | restate\_reason\_cd | (null) | 24311 |
| fact\_settlement\_charge | charge\_type\_key | 1 | 25880 |

… (20 more rows in the original file)

## mart\_rows\_two\_lots.xlsx

[Open the file](inputs/mart_rows_two_lots.xlsx) · Excel workbook, 20 KB

**Sheet: query**

- Rows for lots 2608-33927 and 2609-34297 (the two statements Janice picked)
- Pulled 2026-10-12 09:20 Central, SELECT \* on each mart table, one tab per table.
- Receipt, settlement, charge tabs: lot\_key for those two lots. Shipment and inventory tabs: those two lots plus the repack lots they went into.
- dim\_lot also has the other received lots on those repack tickets so the bridge rows resolve.
- Timestamps as stored. D.H.

**Sheet: dim\_lot**

| lot\_key | lot\_no | lot\_type | grower\_id | item\_key | facility\_key | pallets\_in | coo\_cd | status\_cd | opened\_ts | closed\_ts | load\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 27827 | 2608-33927 | R | G-0101 | 3 | 1 | 20 | MX | S | 2026-08-19 02:38:00 | 2026-09-01 16:47:00 | 2026-09-23 07:21:00 |
| 27916 | 2608-33999 | R | G-0101 | 3 | 3 | 18 | MX | S | 2026-08-23 00:51:00 | 2026-09-02 16:16:00 | 2026-09-11 07:21:00 |
| 27924 | 2608-34003 | R | G-0127 | 3 | 1 | 17 | MX | S | 2026-08-23 17:42:00 | 2026-08-31 16:24:00 | 2026-09-15 07:21:00 |
| 28020 | RP2608-3935 | P |   | 3 | 1 |   | MX | C | 2026-08-27 10:20:00 | 2026-09-04 16:00:00 | 2026-09-05 07:21:00 |
| 28143 | RP2609-3962 | P |   | 3 | 1 |   | MX | C | 2026-09-03 09:05:00 | 2026-09-10 16:03:00 | 2026-09-11 07:21:00 |
| 28288 | 2609-34297 | R | G-0168 | 33 | 1 | 3 | MX | S | 2026-09-10 20:12:00 | 2026-09-17 16:28:00 | 2026-10-03 07:21:00 |

**Sheet: dim\_grower**

| grower\_key | grower\_id | grower\_name | contact\_name | contact\_mobile | tax\_id | bank\_clabe | region\_cd | contract\_type | commission\_pct | pay\_currency | qc\_program\_cd | eff\_from | eff\_to | is\_current | row\_hash |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | G-0101 | Huertas Palo Blanco SA de CV | Ignacio Salinas | +52 667 239 6931 | HPB0007263AT | 002850695185325564 | VER | CONS | 0.09 | MXN | STD | 2023-10-01 | 2025-10-01 | 0 | 0x0D5B9DF40058... |
| 23 | G-0168 | Productores de Tres Ríos SPR de RL | Gustavo Zamora | +52 667 351 3272 | PTR990726RVS |   | NLE | CONS | 0.1 | USD | STD | 2023-10-01 | 2025-10-01 | 0 | 0x46C208566077... |
| 124 | G-0101 | Huertas Palo Blanco SA de CV | Ignacio Salinas | +52 667 239 6931 | HPB0007263AT | 002850695185325564 | VER | CONS | 0.1 | MXN | STD | 2025-10-01 | 2026-10-01 | 0 | 0x3576BC955176... |
| 142 | G-0168 | Productores de Tres Ríos SPR de RL | Gustavo Zamora | +52 667 351 3272 | PTR990726RVS |   | NLE | CONS | 0.12 | USD | STD | 2025-10-01 | 9999-12-31 | 1 | 0x44B22BC8AD50... |
| 166 | G-0101 | Huertas Palo Blanco SA de CV | Ignacio Salinas | +52 667 239 6931 | HPB0007263AT | 002850695185325564 | VER | CONS | 0.11 | MXN | STD | 2026-10-01 | 9999-12-31 | 1 | 0x310F00060883... |

… (more columns in the original file)

**Sheet: fact\_lot\_receipt**

| receipt\_key | lot\_key | grower\_key | item\_key | facility\_key | receipt\_date\_key | receipt\_ts | entry\_no | pallets | cartons | net\_lb | qc\_result\_cd | qc\_score | pulp\_temp\_f | late\_flag | load\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20765 | 27827 | 124 | 3 | 1 | 20260819 | 2026-08-19 02:38:00 | LG7-7207764-9 | 20 | 1080 | 43200 | P | 90 | 42.8 | 1 | 2026-08-19 07:47:00 |

**Sheet: bridge\_lot\_genealogy**

| parent\_lot\_key | child\_lot\_key | repack\_date\_key | repack\_no | cartons\_used | alloc\_pct | load\_ts |
|---|---|---|---|---|---|---|
| 27827 | 28020 | 20260827 | RT-2603935 | 300 | 0.75 | 2026-10-11 09:03:00 |
| 27916 | 28020 | 20260827 | RT-2603935 | 100 | 0.25 | 2026-10-11 09:03:00 |
| 28020 | 28143 | 20260903 | RT-2603962 | 76 | 0.4 | 2026-10-11 09:03:00 |
| 27924 | 28143 | 20260903 | RT-2603962 | 114 | 0.6 | 2026-10-11 09:03:00 |

**Sheet: fact\_shipment\_line**

| shipment\_line\_key | shipment\_no | line\_no | lot\_key | customer\_key | item\_key | facility\_key | order\_date\_key | ship\_date\_key | cartons | unit\_price | sales\_amt | credit\_amt | net\_sales\_amt | load\_ts | update\_ts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 122964 | SH379688 | 1 | 27827 | 12 | 3 | 1 | 20260819 | 20260820 | 320 | 24.5 | 7840 | 0 | 7840 | 2026-08-21 07:51:00 |   |
| 123361 | SH379982 | 1 | 27827 | 47 | 3 | 1 | 20260822 | 20260824 | 216 | 25 | 5400 | 0 | 5400 | 2026-08-25 07:51:00 |   |
| 123739 | SH380261 | 1 | 27827 | 88 | 3 | 1 | 20260827 | 20260828 | 160 | 23.75 | 3800 | 400 | 3400 | 2026-08-29 07:51:00 | 2026-10-07 07:52:00 |
| 123943 | SH380419 | 1 | 28020 | 12 | 3 | 1 | 20260829 | 20260831 | 180 | 26 | 4680 | 0 | 4680 | 2026-09-01 07:51:00 |   |
| 124028 | SH380484 | 1 | 27827 | 31 | 3 | 1 | 20260831 | 20260901 | 84 | 22 | 1848 | 0 | 1848 | 2026-09-02 07:51:00 |   |
| 124301 | SH380691 | 3 | 28020 | 63 | 3 | 1 | 20260903 | 20260904 | 120 | 25.5 | 3060 | 0 | 3060 | 2026-09-05 07:51:00 |   |
| 124653 | SH380962 | 1 | 28143 | 88 | 3 | 1 | 20260905 | 20260908 | 108 | 21 | 2268 | 0 | 2268 | 2026-09-09 07:51:00 |   |
| 124877 | SH381120 | 1 | 28143 | 104 | 3 | 1 | 20260909 | 20260910 | 72 | 20.5 | 1476 | 0 | 1476 | 2026-09-11 07:51:00 |   |
| 125204 | SH381359 | 2 | 28288 | 19 | 33 | 1 | 20260912 | 20260914 | 120 | 18.25 | 2190 | 0 | 2190 | 2026-09-15 07:51:00 |   |
| 125476 | SH381555 | 1 | 28288 | 47 | 33 | 1 | 20260916 | 20260917 | 60 | 17.5 | 1050 | 0 | 1050 | 2026-09-18 07:51:00 |   |

**Sheet: fact\_lot\_settlement**

| settlement\_key | settlement\_no | version\_no | row\_type | lot\_key | grower\_key | settle\_date\_key | paid\_date\_key | cartons\_settled | gross\_sales\_amt | total\_charges\_amt | net\_return\_amt | fx\_rate | net\_return\_mxn | traced\_sales\_amt | restate\_reason\_cd |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 27078 | LS-43999 | 1 | S | 27827 | 124 | 20260922 | 20260925 | 1080 | 24576.2 | 5795.62 | 18780.6 | 18.2059 | 341917 | 23453 |   |
| 27291 | LS-44175 | 1 | S | 28288 | 142 | 20261002 | 20261009 | 180 | 3240 | 951.8 | 2288.2 |   |   | 3240 |   |
| 27344 | LS-43999 | 1 | R | 27827 | 124 | 20261006 |   | -1080 | -24576.2 | -5795.62 | -18780.6 | 18.2059 | -341917 | -23453 | CLM |
| 27388 | LS-43999 | 2 | S | 27827 | 166 | 20261006 | 20261009 | 1080 | 25416.2 | 5879.62 | 19536.6 | 18.2197 | 355951 | 24293 | CLM |

… (more columns in the original file)

**Sheet: fact\_settlement\_charge**

| charge\_key | settlement\_key | line\_no | charge\_type\_key | rate\_pct | basis\_amt | charge\_amt | load\_ts |
|---|---|---|---|---|---|---|---|
| 129722 | 27078 | 1 | 1 | 0.1 | 24576.2 | 2457.62 | 2026-09-23 08:07:00 |
| 129723 | 27078 | 2 | 2 |   |   | 2150 | 2026-09-23 08:07:00 |
| 129724 | 27078 | 3 | 3 |   |   | 385 | 2026-09-23 08:07:00 |
| 129725 | 27078 | 4 | 4 |   | 1080 | 378 | 2026-09-23 08:07:00 |
| 129726 | 27078 | 5 | 5 |   |   | 95 | 2026-09-23 08:07:00 |
| 129727 | 27078 | 6 | 6 |   | 300 | 330 | 2026-09-23 08:07:00 |
| 130725 | 27291 | 1 | 1 | 0.12 | 3240 | 388.8 | 2026-10-03 08:07:00 |
| 130726 | 27291 | 2 | 2 |   |   | 360 | 2026-10-03 08:07:00 |
| 130727 | 27291 | 3 | 3 |   |   | 140 | 2026-10-03 08:07:00 |
| 130728 | 27291 | 4 | 4 |   | 180 | 63 | 2026-10-03 08:07:00 |
| 131178 | 27388 | 1 | 1 | 0.1 | 25416.2 | 2541.62 | 2026-10-07 08:07:00 |
| 131179 | 27388 | 2 | 2 |   |   | 2150 | 2026-10-07 08:07:00 |
| 131180 | 27388 | 3 | 3 |   |   | 385 | 2026-10-07 08:07:00 |
| 131181 | 27388 | 4 | 4 |   | 1080 | 378 | 2026-10-07 08:07:00 |
| 131182 | 27388 | 5 | 5 |   |   | 95 | 2026-10-07 08:07:00 |
| 131183 | 27388 | 6 | 6 |   | 300 | 330 | 2026-10-07 08:07:00 |

**Sheet: fact\_lot\_inventory\_daily**

| snapshot\_date\_key | lot\_key | facility\_key | item\_key | cartons\_on\_hand | cartons\_committed | days\_in\_house | load\_ts |
|---|---|---|---|---|---|---|---|
| 20260819 | 27827 | 1 | 3 | 1080 | 0 | 1 | 2026-08-19 08:09:00 |
| 20260820 | 27827 | 1 | 3 | 1080 | 320 | 2 | 2026-08-20 08:09:00 |
| 20260821 | 27827 | 1 | 3 | 760 | 0 | 3 | 2026-08-21 08:09:00 |
| 20260822 | 27827 | 1 | 3 | 760 | 0 | 4 | 2026-08-22 08:09:00 |
| 20260823 | 27827 | 1 | 3 | 760 | 0 | 5 | 2026-08-23 08:09:00 |
| 20260824 | 27827 | 1 | 3 | 760 | 216 | 6 | 2026-08-24 08:09:00 |
| 20260825 | 27827 | 1 | 3 | 544 | 0 | 7 | 2026-08-25 08:09:00 |
| 20260826 | 27827 | 1 | 3 | 544 | 0 | 8 | 2026-08-26 08:09:00 |
| 20260827 | 27827 | 1 | 3 | 544 | 300 | 9 | 2026-08-27 08:09:00 |
| 20260828 | 27827 | 1 | 3 | 244 | 160 | 10 | 2026-08-28 08:09:00 |
| 20260828 | 28020 | 1 | 3 | 376 | 0 | 1 | 2026-08-28 08:09:00 |
| 20260829 | 27827 | 1 | 3 | 84 | 0 | 11 | 2026-08-29 08:09:00 |
| 20260829 | 28020 | 1 | 3 | 376 | 0 | 2 | 2026-08-29 08:09:00 |
| 20260830 | 27827 | 1 | 3 | 84 | 0 | 12 | 2026-08-30 08:09:00 |
| 20260830 | 28020 | 1 | 3 | 376 | 0 | 3 | 2026-08-30 08:09:00 |
| 20260831 | 27827 | 1 | 3 | 84 | 0 | 13 | 2026-08-31 08:09:00 |
| 20260831 | 28020 | 1 | 3 | 376 | 180 | 4 | 2026-08-31 08:09:00 |
| 20260901 | 27827 | 1 | 3 | 84 | 84 | 14 | 2026-09-01 08:09:00 |
| 20260901 | 28020 | 1 | 3 | 196 | 0 | 5 | 2026-09-01 08:09:00 |
| 20260902 | 28020 | 1 | 3 | 196 | 0 | 6 | 2026-09-02 08:09:00 |
| 20260903 | 28020 | 1 | 3 | 196 | 76 | 7 | 2026-09-03 08:09:00 |
| 20260904 | 28020 | 1 | 3 | 120 | 120 | 8 | 2026-09-04 08:09:00 |
| 20260904 | 28143 | 1 | 3 | 180 | 0 | 1 | 2026-09-04 08:09:00 |
| 20260905 | 28143 | 1 | 3 | 180 | 0 | 2 | 2026-09-05 08:09:00 |
| 20260906 | 28143 | 1 | 3 | 180 | 0 | 3 | 2026-09-06 08:09:00 |
| 20260907 | 28143 | 1 | 3 | 180 | 0 | 4 | 2026-09-07 08:09:00 |
| 20260908 | 28143 | 1 | 3 | 180 | 108 | 5 | 2026-09-08 08:09:00 |
| 20260909 | 28143 | 1 | 3 | 72 | 0 | 6 | 2026-09-09 08:09:00 |
| 20260910 | 28143 | 1 | 3 | 72 | 72 | 7 | 2026-09-10 08:09:00 |
| 20260911 | 28288 | 1 | 33 | 180 | 0 | 1 | 2026-09-11 08:09:00 |
| 20260912 | 28288 | 1 | 33 | 180 | 0 | 2 | 2026-09-12 08:09:00 |
| 20260913 | 28288 | 1 | 33 | 180 | 0 | 3 | 2026-09-13 08:09:00 |
| 20260914 | 28288 | 1 | 33 | 180 | 120 | 4 | 2026-09-14 08:09:00 |
| 20260915 | 28288 | 1 | 33 | 60 | 0 | 5 | 2026-09-15 08:09:00 |
| 20260916 | 28288 | 1 | 33 | 60 | 0 | 6 | 2026-09-16 08:09:00 |
| 20260917 | 28288 | 1 | 33 | 60 | 60 | 7 | 2026-09-17 08:09:00 |

**Sheet: ref\_fx\_rate**

| rate\_date | from\_ccy | to\_ccy | fix\_rate | source\_cd | load\_ts |
|---|---|---|---|---|---|
| 2026-09-17 | USD | MXN | 18.0968 | BANXICO | 2026-09-18 10:01:00 |
| 2026-09-18 | USD | MXN | 18.1422 | BANXICO | 2026-09-19 10:01:00 |
| 2026-09-21 | USD | MXN | 18.2059 | BANXICO | 2026-09-22 10:01:00 |
| 2026-09-22 | USD | MXN | 18.1642 | BANXICO | 2026-09-23 10:01:00 |
| 2026-09-23 | USD | MXN | 18.1216 | BANXICO | 2026-09-24 10:01:00 |
| 2026-09-24 | USD | MXN | 18.1857 | BANXICO | 2026-09-25 10:01:00 |
| 2026-09-25 | USD | MXN | 18.1697 | BANXICO | 2026-09-26 10:01:00 |
| 2026-09-28 | USD | MXN | 18.2128 | BANXICO | 2026-09-29 10:01:00 |
| 2026-09-29 | USD | MXN | 18.2422 | BANXICO | 2026-09-30 10:01:00 |
| 2026-09-30 | USD | MXN | 18.296 | BANXICO | 2026-10-01 10:01:00 |
| 2026-10-01 | USD | MXN | 18.2016 | BANXICO | 2026-10-02 10:01:00 |
| 2026-10-02 | USD | MXN | 18.1946 | BANXICO | 2026-10-03 10:01:00 |
| 2026-10-05 | USD | MXN | 18.2197 | BANXICO | 2026-10-06 10:01:00 |
| 2026-10-06 | USD | MXN | 18.2831 | BANXICO | 2026-10-07 10:01:00 |
| 2026-10-07 | USD | MXN | 18.3211 | BANXICO | 2026-10-08 10:01:00 |
| 2026-10-08 | USD | MXN | 18.3406 | BANXICO | 2026-10-09 10:01:00 |
| 2026-10-09 | USD | MXN | 18.35 | BANXICO | 2026-10-10 10:01:00 |

**Sheet: dim\_charge\_type**

| charge\_type\_key | charge\_cd | charge\_name | charge\_group | calc\_basis | sort\_order |
|---|---|---|---|---|---|
| 1 | COMM | Commission | Commission | % of gross | 10 |
| 2 | FRT | Inbound freight | Freight | Actual | 20 |
| 3 | XING | Bridge crossing &amp; broker | Freight | Actual | 30 |
| 4 | COOL | Cooling &amp; handling | Warehouse | Per carton in | 40 |
| 5 | INSP | QC inspection | Warehouse | Per lot | 50 |
| 6 | REPK | Repack labor &amp; cartons | Warehouse | Per carton repacked | 60 |
| 7 | DUMP | Dump &amp; disposal | Warehouse | Actual | 70 |
| 8 | ADJ | Manual adjustment | Other | Entered | 90 |

**Sheet: dim\_item**

| item\_key | item\_cd | commodity | variety | pack\_style | size\_cd | net\_lb\_per\_carton | organic\_flag | active\_flag | load\_ts |
|---|---|---|---|---|---|---|---|---|---|
| 3 | LIM-175 | Limes | Persian | 40 lb carton | 175 | 40 | 0 | 1 | 2024-04-02 08:00:00 |
| 33 | JAL-LG | Chile peppers | Jalapeño | 35 lb carton | LG | 35 | 0 | 1 | 2025-09-29 07:17:00 |

… (1 more sheets in the original file: dim\_customer)

## packtrak\_extract\_layout.csv

[Open the file](inputs/packtrak_extract_layout.csv) · CSV table, 9 KB

| extract | staging\_table | pull | seq | field | type | notes |
|---|---|---|---|---|---|---|
| RECEIPT | stg.receipt | rows modified in last 3 days | 1 | LOT\_NO | char(14) | PK. Assigned at dock check-in |
| RECEIPT | stg.receipt | rows modified in last 3 days | 2 | RCV\_STATUS | char(1) | O = unloading, C = complete, X = cancelled (truck refused) |
| RECEIPT | stg.receipt | rows modified in last 3 days | 3 | RCV\_TS | datetime | Last pallet scanned. Written by the dock handheld app, UTC |
| RECEIPT | stg.receipt | rows modified in last 3 days | 4 | APPT\_TS | datetime | Appointment, keyed by dispatch, local time |
| RECEIPT | stg.receipt | rows modified in last 3 days | 5 | GROWER\_ID | char(10) |   |
| RECEIPT | stg.receipt | rows modified in last 3 days | 6 | ITEM\_CD | char(12) |   |
| RECEIPT | stg.receipt | rows modified in last 3 days | 7 | FACILITY\_CD | char(3) | MCA, PHR, EDN |
| RECEIPT | stg.receipt | rows modified in last 3 days | 8 | ENTRY\_NO | char(14) | Customs entry. Blank for Valley-grown |
| RECEIPT | stg.receipt | rows modified in last 3 days | 9 | COO\_CD | char(2) | Country of origin |
| RECEIPT | stg.receipt | rows modified in last 3 days | 10 | PALLETS | int |   |
| RECEIPT | stg.receipt | rows modified in last 3 days | 11 | CARTONS | int | Count at receiving |
| RECEIPT | stg.receipt | rows modified in last 3 days | 12 | PULP\_TEMP\_F | dec(4,1) | Average of three probes |
| RECEIPT | stg.receipt | rows modified in last 3 days | 13 | LOT\_STATUS | char(1) | O = open, C = sold out or dumped, S = settled |
| RECEIPT | stg.receipt | rows modified in last 3 days | 14 | CLOSED\_TS | datetime | Set when on hand reaches zero, local time |
| QC\_INSPECTION | stg.qc\_inspection | rows modified in last 3 days | 1 | LOT\_NO | char(14) | PK. One row per inspected lot, no row if the lot was not inspected |
| QC\_INSPECTION | stg.qc\_inspection | rows modified in last 3 days | 2 | RESULT\_CD | char(1) | P = pass, C = conditional, F = fail, V = void |
| QC\_INSPECTION | stg.qc\_inspection | rows modified in last 3 days | 3 | SCORE | int | 0-100 |
| QC\_INSPECTION | stg.qc\_inspection | rows modified in last 3 days | 4 | INSPECTOR | char(8) |   |
| QC\_INSPECTION | stg.qc\_inspection | rows modified in last 3 days | 5 | INSP\_TS | datetime | Local time |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 1 | SHIP\_NO | char(12) | PK with LINE\_NO |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 2 | LINE\_NO | int |   |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 3 | LINE\_STATUS | char(1) | O = open, I = invoiced, X = cancelled |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 4 | CUST\_NO | char(10) |   |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 5 | LOT\_NO | char(14) | Received lot or repack lot the cartons were picked from |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 6 | ITEM\_CD | char(12) |   |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 7 | FACILITY\_CD | char(3) |   |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 8 | ORDER\_DATE | date |   |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 9 | SHIP\_TS | datetime | Truck released, local time |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 10 | CARTONS | int |   |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 11 | PRICE | dec(9,4) | USD per carton, FOB our dock |
| SHIPMENT\_LINE | stg.shipment\_line | rows modified in last 3 days | 12 | CREDIT\_AMT | dec(12,2) | Total credit on the line to date, positive number |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 1 | REPACK\_NO | char(12) | Repack ticket |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 2 | NEW\_LOT\_NO | char(14) | Lot number given to the output, RPyymm-nnnn. One output lot per ticket |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 3 | ITEM\_CD | char(12) | Output item |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 4 | FACILITY\_CD | char(3) |   |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 5 | REPACK\_TS | datetime | Ticket closed, local time |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 6 | COO\_CD | char(2) |   |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 7 | CARTONS\_OUT | int | Good cartons out |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 8 | CARTONS\_CULL | int | Dumped in the run |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 9 | LOT\_STATUS | char(1) | O, C |
| REPACK\_HEADER | stg.repack\_header | rows modified in last 3 days | 10 | CLOSED\_TS | datetime | Local time |
| REPACK\_INPUT | stg.repack\_input | full extract | 1 | REPACK\_NO | char(12) | PK with SOURCE\_LOT\_NO |
| REPACK\_INPUT | stg.repack\_input | full extract | 2 | SOURCE\_LOT\_NO | char(14) | Lot the cartons were pulled from, received or repack |
| REPACK\_INPUT | stg.repack\_input | full extract | 3 | NEW\_LOT\_NO | char(14) |   |
| REPACK\_INPUT | stg.repack\_input | full extract | 4 | CARTONS\_USED | int | Cartons pulled in |
| REPACK\_INPUT | stg.repack\_input | full extract | 5 | REPACK\_TS | datetime | Local time |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 1 | SETTLEMENT\_NO | char(12) | PK with VERSION\_NO. One number per received lot for life |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 2 | VERSION\_NO | int | 1 = original, 2 and up = restated. At most one posted per day |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 3 | LOT\_NO | char(14) |   |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 4 | GROWER\_ID | char(10) |   |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 5 | STATUS\_CD | char(1) | D = draft, A = approved, P = posted |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 6 | SETTLE\_DATE | date | Posting date of this version |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 7 | CARTONS | int | Cartons received on the lot |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 8 | GROSS\_AMT | dec(12,2) | Sales less credits, all cartons off the lot including through repack, USD |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 9 | CHARGES\_AMT | dec(12,2) | Sum of the charge lines, USD |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 10 | NET\_AMT | dec(12,2) | GROSS\_AMT - CHARGES\_AMT |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 11 | RESTATE\_REASON | char(3) | CLM = customer claim, FRT = freight bill, PRC = price correction, QTY = count. Blank on version 1 |
| SETTLEMENT | stg.settlement | rows modified in last 3 days | 12 | PAID\_DATE | date | Filled after the Friday run |
| SETTLEMENT\_CHARGE | stg.settlement\_charge | rows modified in last 3 days | 1 | SETTLEMENT\_NO | char(12) | PK with VERSION\_NO, LINE\_NO |

… (39 more rows in the original file)

## sqlagent\_jobs\_2026-10-12.xlsx

[Open the file](inputs/sqlagent_jobs_2026-10-12.xlsx) · Excel workbook, 11 KB

**Sheet: Server**

| property | value |
|---|---|
| Server | LG-SQL02 |
| Version | SQL Server 2019 (15.0.4375) Standard |
| Server time zone | (UTC) Coordinated Universal Time |
| SQL Agent service | Running, auto start |
| Job category | LGDW |
| Exported | 2026-10-12 13:52 server time |

**Sheet: Jobs**

| job\_name | enabled | schedule | owner | email\_notify | operator | description |
|---|---|---|---|---|---|---|
| LGDW\_010\_Stage | Y | Daily 06:30:00 | dbo | On failure | pvandenberg@llanograndeproduce.com | Pull PackTrak extracts into stg |
| LGDW\_020\_Dims | Y | Daily 07:15:00 | dbo | On failure | pvandenberg@llanograndeproduce.com | Dimensions |
| LGDW\_030\_Facts | Y | Daily 07:45:00 | dbo | On failure | pvandenberg@llanograndeproduce.com | Facts |
| LGDW\_040\_FX | Y | Daily 10:00:00 | dbo | On failure | pvandenberg@llanograndeproduce.com | Banxico FIX |
| LGDW\_050\_Weekly | Y | Weekly Sun 09:00:00 | dbo | On failure | pvandenberg@llanograndeproduce.com | Repack bridge, index + stats maintenance |
| LGDW\_060\_AggGrowerMonth | N | Monthly day 3 12:00:00 | dbo | On failure |   | Grower packet aggregate. Disabled 2025-02-20 PV, packet comes out of Power BI now |
| LGDW\_070\_PowerBI | Y | Daily 11:00:00 | dbo | On failure | pvandenberg@llanograndeproduce.com | Kick off dataset refresh (Grower Returns, Dock Board - History) |

**Sheet: Steps**

| job\_name | step\_id | step\_name | subsystem | command | on\_success | on\_failure | retry\_attempts |
|---|---|---|---|---|---|---|---|
| LGDW\_010\_Stage | 1 | Stage PackTrak | SSIS | LGDW\_Stage.dtsx | Go to the next step | Quit the job reporting failure | 1 |
| LGDW\_010\_Stage | 2 | Stage row counts to log | T-SQL | EXEC stg.usp\_log\_counts | Quit the job reporting success | Quit the job reporting failure | 0 |
| LGDW\_020\_Dims | 1 | dim\_grower | T-SQL | EXEC mart.usp\_load\_dim\_grower | Go to the next step | Quit the job reporting failure | 0 |
| LGDW\_020\_Dims | 2 | dim\_item | T-SQL | EXEC mart.usp\_load\_dim\_item | Go to the next step | Quit the job reporting failure | 0 |
| LGDW\_020\_Dims | 3 | dim\_customer | T-SQL | EXEC mart.usp\_load\_dim\_customer | Go to the next step | Quit the job reporting failure | 0 |
| LGDW\_020\_Dims | 4 | dim\_lot | T-SQL | EXEC mart.usp\_load\_dim\_lot | Quit the job reporting success | Quit the job reporting failure | 0 |
| LGDW\_030\_Facts | 1 | fact\_lot\_receipt | T-SQL | EXEC mart.usp\_load\_fact\_lot\_receipt | Go to the next step | Go to the next step | 0 |
| LGDW\_030\_Facts | 2 | fact\_shipment\_line | T-SQL | EXEC mart.usp\_load\_fact\_shipment\_line | Go to the next step | Go to the next step | 0 |
| LGDW\_030\_Facts | 3 | fact\_lot\_settlement | T-SQL | EXEC mart.usp\_load\_fact\_lot\_settlement | Go to the next step | Go to the next step | 0 |
| LGDW\_030\_Facts | 4 | fact\_settlement\_charge | T-SQL | EXEC mart.usp\_load\_fact\_settlement\_charge | Go to the next step | Go to the next step | 0 |
| LGDW\_030\_Facts | 5 | fact\_lot\_inventory\_daily | T-SQL | EXEC mart.usp\_load\_fact\_lot\_inventory\_daily | Quit the job reporting success | Quit the job reporting failure | 0 |
| LGDW\_040\_FX | 1 | Get FIX file | SSIS | LGDW\_Banxico.dtsx  -&gt; stg.banxico\_fix | Go to the next step | Quit the job reporting failure | 3 |
| LGDW\_040\_FX | 2 | ref\_fx\_rate | T-SQL | EXEC mart.usp\_load\_ref\_fx\_rate | Quit the job reporting success | Quit the job reporting failure | 0 |
| LGDW\_050\_Weekly | 1 | bridge\_lot\_genealogy | T-SQL | EXEC mart.usp\_load\_bridge\_lot\_genealogy | Go to the next step | Go to the next step | 0 |
| LGDW\_050\_Weekly | 2 | index + stats | T-SQL | EXEC dbo.usp\_maint\_indexes | Quit the job reporting success | Quit the job reporting failure | 0 |
| LGDW\_060\_AggGrowerMonth | 1 | agg last month | T-SQL | EXEC mart.usp\_load\_agg\_grower\_month @month\_key = &lt;prior month&gt; | Quit the job reporting success | Quit the job reporting failure | 0 |
| LGDW\_070\_PowerBI | 1 | Refresh datasets | PowerShell | Invoke-LGDatasetRefresh.ps1 | Quit the job reporting success | Quit the job reporting failure | 2 |

**Sheet: History\_14d**

| job\_name | start\_time | end\_time | duration | outcome | message |
|---|---|---|---|---|---|
| LGDW\_010\_Stage | 2026-09-29 06:30:01 | 2026-09-29 07:04:00 | 00:33:59 | Succeeded |   |
| LGDW\_020\_Dims | 2026-09-29 07:15:01 | 2026-09-29 07:20:05 | 00:05:04 | Succeeded |   |
| LGDW\_030\_Facts | 2026-09-29 07:45:01 | 2026-09-29 08:09:43 | 00:24:42 | Succeeded |   |
| LGDW\_040\_FX | 2026-09-29 10:00:01 | 2026-09-29 10:01:30 | 00:01:29 | Succeeded |   |
| LGDW\_070\_PowerBI | 2026-09-29 11:00:01 | 2026-09-29 11:10:09 | 00:10:08 | Succeeded |   |
| LGDW\_010\_Stage | 2026-09-30 06:30:01 | 2026-09-30 07:06:17 | 00:36:16 | Succeeded |   |
| LGDW\_020\_Dims | 2026-09-30 07:15:01 | 2026-09-30 07:20:37 | 00:05:36 | Succeeded |   |
| LGDW\_030\_Facts | 2026-09-30 07:45:01 | 2026-09-30 08:09:04 | 00:24:03 | Succeeded |   |
| LGDW\_040\_FX | 2026-09-30 10:00:01 | 2026-09-30 10:01:33 | 00:01:32 | Succeeded |   |
| LGDW\_070\_PowerBI | 2026-09-30 11:00:01 | 2026-09-30 11:10:39 | 00:10:38 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-01 06:30:01 | 2026-10-01 07:06:41 | 00:36:40 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-01 07:15:01 | 2026-10-01 07:20:09 | 00:05:08 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-01 07:45:01 | 2026-10-01 08:08:52 | 00:23:51 | Succeeded |   |
| LGDW\_040\_FX | 2026-10-01 10:00:01 | 2026-10-01 10:01:44 | 00:01:43 | Succeeded |   |
| LGDW\_070\_PowerBI | 2026-10-01 11:00:01 | 2026-10-01 11:09:13 | 00:09:12 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-02 06:30:01 | 2026-10-02 07:01:41 | 00:31:40 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-02 07:15:01 | 2026-10-02 07:20:57 | 00:05:56 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-02 07:45:01 | 2026-10-02 08:08:37 | 00:23:36 | Succeeded |   |
| LGDW\_040\_FX | 2026-10-02 10:00:01 | 2026-10-02 10:01:17 | 00:01:16 | Succeeded |   |
| LGDW\_070\_PowerBI | 2026-10-02 11:00:01 | 2026-10-02 11:08:31 | 00:08:30 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-03 06:30:01 | 2026-10-03 07:04:14 | 00:34:13 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-03 07:15:01 | 2026-10-03 07:21:24 | 00:06:23 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-03 07:45:01 | 2026-10-03 08:09:56 | 00:24:55 | Succeeded |   |
| LGDW\_040\_FX | 2026-10-03 10:00:01 | 2026-10-03 10:01:17 | 00:01:16 | Succeeded |   |
| LGDW\_070\_PowerBI | 2026-10-03 11:00:01 | 2026-10-03 11:09:25 | 00:09:24 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-04 06:30:01 | 2026-10-04 07:08:05 | 00:38:04 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-04 07:15:01 | 2026-10-04 07:19:51 | 00:04:50 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-04 07:45:01 | 2026-10-04 08:09:42 | 00:24:41 | Succeeded |   |
| LGDW\_050\_Weekly | 2026-10-04 09:00:01 | 2026-10-04 10:07:05 | 01:07:04 | Succeeded |   |
| LGDW\_040\_FX | 2026-10-04 10:00:01 | 2026-10-04 10:01:22 | 00:01:21 | Succeeded | 0 rows, no new FIX |
| LGDW\_070\_PowerBI | 2026-10-04 11:00:01 | 2026-10-04 11:07:43 | 00:07:42 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-05 06:30:01 | 2026-10-05 07:22:25 | 00:52:24 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-05 07:15:01 | 2026-10-05 07:20:59 | 00:05:58 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-05 07:45:01 | 2026-10-05 08:09:39 | 00:24:38 | Succeeded |   |
| LGDW\_040\_FX | 2026-10-05 10:00:01 | 2026-10-05 10:01:12 | 00:01:11 | Succeeded | 0 rows, no new FIX |
| LGDW\_070\_PowerBI | 2026-10-05 11:00:01 | 2026-10-05 11:08:37 | 00:08:36 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-06 06:30:01 | 2026-10-06 07:03:17 | 00:33:16 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-06 07:15:01 | 2026-10-06 07:20:04 | 00:05:03 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-06 07:45:01 | 2026-10-06 08:10:17 | 00:25:16 | Succeeded |   |
| LGDW\_040\_FX | 2026-10-06 10:00:01 | 2026-10-06 10:01:11 | 00:01:10 | Succeeded |   |
| LGDW\_070\_PowerBI | 2026-10-06 11:00:01 | 2026-10-06 11:10:11 | 00:10:10 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-07 06:30:01 | 2026-10-07 07:07:48 | 00:37:47 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-07 07:15:01 | 2026-10-07 07:19:37 | 00:04:36 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-07 07:45:01 | 2026-10-07 08:10:20 | 00:25:19 | Succeeded |   |
| LGDW\_040\_FX | 2026-10-07 10:00:01 | 2026-10-07 10:01:11 | 00:01:10 | Succeeded |   |
| LGDW\_070\_PowerBI | 2026-10-07 11:00:01 | 2026-10-07 11:09:02 | 00:09:01 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-08 06:30:01 | 2026-10-08 07:06:07 | 00:36:06 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-08 07:15:01 | 2026-10-08 07:19:37 | 00:04:36 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-08 07:45:01 | 2026-10-08 08:09:44 | 00:24:43 | Succeeded |   |
| LGDW\_040\_FX | 2026-10-08 10:00:01 | 2026-10-08 10:01:21 | 00:01:20 | Succeeded |   |
| LGDW\_070\_PowerBI | 2026-10-08 11:00:01 | 2026-10-08 11:09:58 | 00:09:57 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-09 06:30:01 | 2026-10-09 07:03:03 | 00:33:02 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-09 07:15:01 | 2026-10-09 07:21:31 | 00:06:30 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-09 07:45:01 | 2026-10-09 08:08:41 | 00:23:40 | Succeeded |   |
| LGDW\_040\_FX | 2026-10-09 10:00:01 | 2026-10-09 10:01:21 | 00:01:20 | Succeeded |   |
| LGDW\_070\_PowerBI | 2026-10-09 11:00:01 | 2026-10-09 11:08:10 | 00:08:09 | Succeeded |   |
| LGDW\_010\_Stage | 2026-10-10 06:30:01 | 2026-10-10 07:09:38 | 00:39:37 | Succeeded |   |
| LGDW\_020\_Dims | 2026-10-10 07:15:01 | 2026-10-10 07:21:24 | 00:06:23 | Succeeded |   |
| LGDW\_030\_Facts | 2026-10-10 07:45:01 | 2026-10-10 08:12:56 | 00:27:55 | Succeeded |   |

… (13 more rows in the original file)

## walkthrough\_notes.docx

[Open the file](inputs/walkthrough_notes.docx) · Word document, 38 KB

#### Receiving to grower payment - walkthrough notes

Sat down with everybody between Sept 22 and Oct 6. Typed up from my notebook, in the order I talked to people, so it jumps around. D.H.

##### Alexander Alvarez, receiving + repack - Tue Sept 22, Pharr dock

Dispatch books the appointment. Driver shows up, dock clerk checks the bill of lading and the customs entry number against the booking. Valley-grown has no entry, everything else does. If the paperwork is off they park the truck and call the broker. If it can't be fixed, or the load is hot, the truck gets refused and the receipt is cancelled in PackTrak. Maybe two or three a week.

Check-in assigns the lot number. One truck can be more than one lot (one lot per grower per item). They unload, scan pallets with the handheld, probe three cartons for pulp temp. Receipt goes to complete when the last pallet is scanned.

Most of it crosses in the afternoon, so the dock is busiest from about 4 to 10 at night. He figures four trucks out of ten finish after seven.

Then "QC looks at every load" and it goes to the cooler. (See Sharon.)

Repack: when a lot is breaking down or a customer wants a different pack, sales puts in a repack ticket. His crew pulls cartons from one or more lots, sorts them, culls go to the dumpster, the good ones get a new lot number that starts RP. Very often it's two or three growers' fruit in one RP lot. Percent each grower owns goes by cartons put in, not by what came out.

Limes and tomatoes sometimes get run a second time. What's left of an RP lot goes in with other fruit and comes out as another RP lot. A few a month, more in late summer.

Trucks being late: he says "maybe one in five". Depends on the bridge.

##### Sharon Long, QC - Wed Sept 23

Not every load. QC skips anything under five pallets. Growers on the skip program (about a dozen or so, clean record, she decides who) only get looked at about one load in three. Everybody else every load. QC puts the program code on the grower in PackTrak.

Inspection happens right after unloading, results go in the same night. Pass, conditional or fail. Conditional means sell it first. On a fail she calls the grower: either repack it, dump it, or sell as is at a discount. Grower decides, she writes it down. The lot stays ours either way because it's been received.

Voids: "When I void one it's because the inspector keyed it on the wrong lot. Nothing wrong with the lot." Back in March last year voids were showing up in her reject report and Priya fixed it.

Owner for anything QC is her.

##### Evelyn Carpenter, sales - Thu Sept 24 (phone)

Sales takes the order, picks lots, warehouse loads, truck leaves, invoice goes out the same day. Price is on the order. On consignment we sell for the grower's account.

Customer has trouble with a load, they call her, usually the day it arrives. She looks at the inspection or the photos and agrees a credit. She can approve up to \$2,500 a line. Over that goes to Denise. Some of them come back and argue for weeks, and some get reduced after the USDA inspection comes in, which is why credits move in both directions.

Owner for sales + customers is her.

##### Barbara Jackson, grower settlements - Tue Sept 29

PackTrak tells her when a lot is sold out or dumped, including whatever went out through repack. Usually two to five weeks after receiving. She pulls up the draft settlement: sales less credits, less commission, freight, crossing, cooling, inspection if there was one, repack labor, dump fees.

Commission is whatever was in the contract the day the truck was received, even if we settle in the next season. Contracts renew October 1 and most rate changes happen then, so every October she gets calls about it.

Repack labor is charged once. If RP fruit gets run again, that's on us.

She checks the freight bill against the draft, fixes what needs fixing, then "Denise signs off on every one before it posts." Posting sends the statement to the grower by email.

Everything settles in dollars. Growers on pesos get paid at the Banxico FIX for the settlement date. Pay run is Fridays.

Restatements: late claim, late freight bill, wrong price or count. She redoes it as a new version under the same settlement number. The old version gets backed out and the new one goes in, both dated the day of the restatement. If the grower is owed more it goes in the next pay run. If he was overpaid we take it out of his next settlement.

Her gripe: the peso amount on the Grower Returns report never quite matches her statements.

##### Denise Johnston, controller - Tue Oct 6

Asked about the sign-off. Since August 1 she only approves settlements with a net return over \$25,000, and all restatements no matter the size. The rest Barbara reviews and they post on her approval. Barbara still sends her a list every afternoon so it probably feels the same.

AP runs the Friday payment file, Denise releases it at the bank. Payment date gets written back to PackTrak.

She books the GL from PackTrak by settlement date. Reversals book in the month they're dated, we don't go back and change the old month.

Owner for settlements, charges and exchange rates is her. Alexander owns receipts, lots and repack. Grower master: terms are Denise, the rest is Barbara. The warehouse itself is me until we hire.

Janice's people get documents only, through Denise. No system access.
