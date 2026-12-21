-- ============================================================================
-- 03_views.sql       Usage mart, release 4.2
-- Salmon Bay Submeter Billing, Inc.
--
-- Reporting views read by the client portal and the month-end workbook.
-- Column names and order are fixed: the portal selects by name, the workbook
-- by position.
--
-- Change log
-- 2026-08-25  S. Tran   R4.2  New for 4.2. Same columns as the 4.1 views.
-- 2026-09-09  S. Tran   R4.2  v_tieout added for billing.
-- 2026-09-15  R. Rodriguez  R4.2  D10  occupied_unit_days counts a unit once per day.
-- 2026-09-15  R. Rodriguez  R4.2  D11  est_read_pct worked out in decimals, not integers.
-- ============================================================================

DROP VIEW IF EXISTS v_tieout;
DROP VIEW IF EXISTS v_property_month;
DROP VIEW IF EXISTS v_unit_usage;
DROP VIEW IF EXISTS v_vacant_usage;

-- Usage by unit, bill period and account
CREATE VIEW v_unit_usage AS
SELECT p.property_id,
       u.unit_no,
       b.bill_period,
       o.resident_acct                  AS acct_no,
       COUNT(DISTINCT f.date_key)       AS days,
       ROUND(SUM(f.gal), 2)             AS gal
FROM   fact_usage_daily f
JOIN   dim_unit u        ON u.unit_key = f.unit_key
JOIN   dim_property p    ON p.property_key = u.property_key
JOIN   dim_bill_period b ON b.bill_period_key = f.bill_period_key
JOIN   dim_occupancy o   ON o.occupancy_key = f.occupancy_key
GROUP  BY p.property_id, u.unit_no, b.bill_period, o.resident_acct;

-- One row per property per bill period. Feeds the client portal summary page.
CREATE VIEW v_property_month AS
WITH usage AS (
    SELECT bill_period_key,
           SUM(CASE WHEN occupancy_key <> 0 THEN gal ELSE 0 END)  AS resident_gal,
           SUM(CASE WHEN occupancy_key =  0 THEN gal ELSE 0 END)  AS owner_gal,
           COUNT(DISTINCT CASE WHEN occupancy_key <> 0
                               THEN unit_key * 100000000 + date_key END)
                                                                  AS occupied_unit_days
    FROM   fact_usage_daily
    GROUP  BY bill_period_key
),
est AS (
    SELECT bill_period_key,
           ROUND(100.0 * SUM(is_estimated) / COUNT(*), 1)         AS est_read_pct
    FROM   fact_consumption
    GROUP  BY bill_period_key
),
inv AS (
    SELECT bill_period_key,
           SUM(CASE WHEN doc_type = 'INV' THEN 1 ELSE 0 END)      AS invoice_count,
           SUM(net_amt)                                           AS net_billed
    FROM   fact_invoice
    GROUP  BY bill_period_key
)
SELECT p.property_id,
       p.property_name,
       b.bill_period,
       ROUND(g.resident_gal, 1)                                   AS resident_gal,
       ROUND(g.owner_gal, 1)                                      AS owner_gal,
       g.occupied_unit_days,
       ROUND(g.resident_gal / g.occupied_unit_days, 1)            AS gal_per_occ_unit_day,
       e.est_read_pct,
       i.invoice_count,
       ROUND(i.net_billed, 2)                                     AS net_billed
FROM   dim_bill_period b
JOIN   dim_property p ON p.property_key = b.property_key
LEFT   JOIN usage g   ON g.bill_period_key = b.bill_period_key
LEFT   JOIN est e     ON e.bill_period_key = b.bill_period_key
LEFT   JOIN inv i     ON i.bill_period_key = b.bill_period_key;

-- Metered usage against invoiced usage
CREATE VIEW v_tieout AS
WITH billed AS (
    SELECT bill_period_key,
           SUM(CASE WHEN acct_no NOT LIKE 'OWN-%' THEN billed_gal ELSE 0 END) AS resident_gal,
           SUM(CASE WHEN acct_no     LIKE 'OWN-%' THEN billed_gal ELSE 0 END) AS owner_gal
    FROM   fact_invoice
    GROUP  BY bill_period_key
)
SELECT v.property_id,
       v.bill_period,
       v.resident_gal                              AS metered_resident_gal,
       ROUND(x.resident_gal, 1)                    AS billed_resident_gal,
       ROUND(v.resident_gal - x.resident_gal, 1)   AS resident_diff,
       v.owner_gal                                 AS metered_owner_gal,
       ROUND(x.owner_gal, 1)                       AS billed_owner_gal,
       ROUND(v.owner_gal - x.owner_gal, 1)         AS owner_diff
FROM   v_property_month v
JOIN   dim_property p    ON p.property_id = v.property_id
JOIN   dim_bill_period b ON b.property_key = p.property_key
                        AND b.bill_period = v.bill_period
LEFT   JOIN billed x     ON x.bill_period_key = b.bill_period_key;

-- Residential units using water with nobody in them. Field checks these for leaks.
CREATE VIEW v_vacant_usage AS
SELECT p.property_id,
       u.unit_no,
       b.bill_period,
       COUNT(DISTINCT f.date_key)                             AS vacant_days,
       ROUND(SUM(f.gal), 1)                                   AS vacant_gal,
       ROUND(SUM(f.gal) / COUNT(DISTINCT f.date_key), 1)      AS gal_per_vacant_day
FROM   fact_usage_daily f
JOIN   dim_unit u        ON u.unit_key = f.unit_key
JOIN   dim_property p    ON p.property_key = u.property_key
JOIN   dim_bill_period b ON b.bill_period_key = f.bill_period_key
WHERE  f.occupancy_key = 0
AND    u.unit_type = 'R'
GROUP  BY p.property_id, u.unit_no, b.bill_period;
