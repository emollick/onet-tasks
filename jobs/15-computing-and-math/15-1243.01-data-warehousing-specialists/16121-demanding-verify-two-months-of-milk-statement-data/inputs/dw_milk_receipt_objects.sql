/* ---------------------------------------------------------------------------
   DHMP_DW  |  subject area: Milk Receipts          SQL Server 2019
   scripted from PROD 12/09/2026 14:22   (w.bowman)
   --------------------------------------------------------------------------- */

CREATE TABLE dw.dim_farm (
    farm_key       int           NOT NULL PRIMARY KEY,
    farm_no        varchar(8)    NOT NULL,          -- member / producer number
    farm_name      varchar(60)   NOT NULL,
    town           varchar(30)   NULL,
    county         varchar(20)   NULL,
    route_code     varchar(6)    NULL,
    hauler_code    char(3)       NULL,
    program_code   char(4)       NULL,              -- ORG | CONV
    eff_from       date          NOT NULL,          -- type 2. date the change was keyed in Member Services
    eff_to         date          NOT NULL,          -- = eff_from of next version; 9999-12-31 if current
    is_current     char(1)       NOT NULL
);

CREATE TABLE dw.fact_milk_receipt (
    receipt_key       bigint IDENTITY NOT NULL PRIMARY KEY,
    manifest_no       varchar(10)  NOT NULL,        -- one tanker load
    ticket_no         varchar(12)  NOT NULL,        -- handheld farm ticket (one farm tank)
    farm_key          int          NOT NULL,        -- -1 if not found at load time
    farm_no           varchar(8)   NOT NULL,
    pickup_date       date         NOT NULL,
    receipt_ts_utc    datetime2(0) NOT NULL,        -- gate message, gross weigh-in at plant
    receipt_date_key  int          NOT NULL,        -- CONVERT(int, CONVERT(char(8), receipt_ts_utc, 112))
    plant_code        char(3)      NOT NULL,
    load_program      char(4)      NULL,            -- from dispatch
    load_status       varchar(4)   NULL,            -- from gate message
    farm_lbs          int          NOT NULL,
    sample_id         varchar(10)  NULL,
    bf_pct            decimal(5,2) NULL,
    prot_pct          decimal(5,2) NULL,
    osol_pct          decimal(5,2) NULL,
    etl_batch_id      varchar(12)  NOT NULL
);
CREATE INDEX ix_fmr_datekey  ON dw.fact_milk_receipt (receipt_date_key) INCLUDE (farm_lbs);
CREATE INDEX ix_fmr_manifest ON dw.fact_milk_receipt (manifest_no, ticket_no);
GO

/* Customer monthly statement. Feeds SSRS report MR-210 and the customer portal. */
CREATE OR ALTER VIEW mart.v_customer_month_statement
AS
SELECT
    f.plant_code                                              AS customer_code,
    f.receipt_date_key / 100                                  AS yyyymm,
    COUNT(DISTINCT f.manifest_no)                             AS loads,
    SUM(f.farm_lbs)                                           AS total_lbs,
    AVG(f.bf_pct)                                             AS bf_pct,
    AVG(f.prot_pct)                                           AS prot_pct,
    AVG(f.osol_pct)                                           AS osol_pct,
    ROUND(SUM(f.farm_lbs) * AVG(f.bf_pct)   / 100.0, 0)       AS bf_lbs,
    ROUND(SUM(f.farm_lbs) * AVG(f.prot_pct) / 100.0, 0)       AS prot_lbs,
    ROUND(SUM(f.farm_lbs) * AVG(f.osol_pct) / 100.0, 0)       AS osol_lbs,
    SUM(CASE WHEN d.program_code = 'ORG' THEN f.farm_lbs ELSE 0 END) AS organic_lbs
FROM dw.fact_milk_receipt f
JOIN dw.dim_farm d
      ON  d.farm_no = f.farm_no
      AND f.pickup_date BETWEEN d.eff_from AND d.eff_to
GROUP BY f.plant_code, f.receipt_date_key / 100;
GO
