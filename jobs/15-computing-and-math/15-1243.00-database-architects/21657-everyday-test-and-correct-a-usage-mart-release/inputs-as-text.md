# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_tables.sql

[Open the file](inputs/01_tables.sql) · SQL code, 6 KB

```
-- ============================================================================
-- 01_tables.sql      Usage mart, release 4.2
-- Salmon Bay Submeter Billing, Inc.
--
-- Creates the mart tables and indexes if they are not already there.
-- Run by build_mart.py. Staging is attached as stg.
--
-- Change log
-- 2026-08-19  S. Tran   R4.2  New for 4.2. Replaces the monthly rollup tables
--                             with interval and daily facts.
-- 2026-09-02  S. Tran   R4.2  Added etl_reject.
-- ============================================================================

CREATE TABLE IF NOT EXISTS dim_date (
    date_key        INTEGER PRIMARY KEY,          -- yyyymmdd
    cal_date        TEXT    NOT NULL UNIQUE,      -- yyyy-mm-dd
    cal_year        INTEGER NOT NULL,
    cal_month       INTEGER NOT NULL,
    day_of_month    INTEGER NOT NULL,
    day_of_week     INTEGER NOT NULL              -- 0 = Sunday
);

CREATE TABLE IF NOT EXISTS dim_property (
    property_key    INTEGER PRIMARY KEY,
    property_id     TEXT    NOT NULL UNIQUE,
    property_name   TEXT    NOT NULL,
    address         TEXT,
    city            TEXT,
    client_name     TEXT,
    unit_count      INTEGER,
    onboard_date    TEXT
);

CREATE TABLE IF NOT EXISTS dim_unit (
    unit_key        INTEGER PRIMARY KEY,
    unit_id         TEXT    NOT NULL UNIQUE,
    property_key    INTEGER NOT NULL REFERENCES dim_property (property_key),
    unit_no         TEXT    NOT NULL,
    unit_type       TEXT    NOT NULL CHECK (unit_type IN ('R','C')),
    beds            INTEGER,
    sqft            INTEGER
);

CREATE TABLE IF NOT EXISTS dim_meter (
    meter_key       INTEGER PRIMARY KEY,
    serial_no       TEXT    NOT NULL UNIQUE,
    unit_key        INTEGER NOT NULL REFERENCES dim_unit (unit_key),
    service         TEXT    NOT NULL CHECK (service IN ('CW','HW')),
    location        TEXT,
    uom             TEXT    NOT NULL,
    dials           INTEGER NOT NULL,
    multiplier      INTEGER NOT NULL,
    install_date    TEXT    NOT NULL,
    install_read    INTEGER NOT NULL,
    remove_date     TEXT,
    remove_read     INTEGER
);

CREATE TABLE IF NOT EXISTS dim_bill_period (
    bill_period_key INTEGER PRIMARY KEY,
    property_key    INTEGER NOT NULL REFERENCES dim_property (property_key),
    bill_period     TEXT    NOT NULL,             -- yyyy-mm
    start_date      TEXT    NOT NULL,             -- first day in the period
    end_date        TEXT    NOT NULL,             -- closing read date, not in the period
    UNIQUE (property_key, bill_period)
);

-- occupancy_key 0 is the owner: vacant units and common-area meters
CREATE TABLE IF NOT EXISTS dim_occupancy (
    occupancy_key   INTEGER PRIMARY KEY,
    unit_key        INTEGER REFERENCES dim_unit (unit_key),
    resident_acct   TEXT    NOT NULL,
    move_in         TEXT,
    move_out        TEXT
);

-- Clean reads, one per meter per date
CREATE TABLE IF NOT EXISTS int_read (
    meter_key       INTEGER NOT NULL REFERENCES dim_meter (meter_key),
    read_date       TEXT    NOT NULL,
    read_value      INTEGER NOT NULL,
    read_type       TEXT    NOT NULL CHECK (read_type IN ('A','E')),
    read_src        TEXT    NOT NULL CHECK (read_src IN ('READ','INSTALL','REMOVE')),
    read_id         INTEGER,
    PRIMARY KEY (meter_key, read_date)
);

CREATE TABLE IF NOT EXISTS etl_reject (
    read_id         INTEGER NOT NULL,
    serial_no       TEXT,
    read_date       TEXT,
    read_value      INTEGER,
    reason_code     TEXT    NOT NULL              -- R01 unknown meter, R02 superseded
);

-- One row per meter per pair of consecutive reads
CREATE TABLE IF NOT EXISTS fact_consumption (
    consumption_key INTEGER PRIMARY KEY,
    meter_key       INTEGER NOT NULL REFERENCES dim_meter (meter_key),
    unit_key        INTEGER NOT NULL REFERENCES dim_unit (unit_key),
    bill_period_key INTEGER NOT NULL REFERENCES dim_bill_period (bill_period_key),
    from_date       TEXT    NOT NULL,
    to_date         TEXT    NOT NULL,
    days            INTEGER NOT NULL,
    usage_native    INTEGER NOT NULL,             -- register units
    usage_gal       REAL    NOT NULL,
    is_estimated    INTEGER NOT NULL
);

-- One row per meter per day
CREATE TABLE IF NOT EXISTS fact_usage_daily (
    meter_key       INTEGER NOT NULL REFERENCES dim_meter (meter_key),
    unit_key        INTEGER NOT NULL REFERENCES dim_unit (unit_key),
    date_key        INTEGER NOT NULL REFERENCES dim_date (date_key),
    bill_period_key INTEGER NOT NULL REFERENCES dim_bill_period (bill_period_key),
    occupancy_key   INTEGER NOT NULL REFERENCES dim_occupancy (occupancy_key),
    gal             REAL    NOT NULL
);

CREATE TABLE IF NOT EXISTS fact_invoice (
    invoice_key     INTEGER PRIMARY KEY,
    invoice_no      TEXT    NOT NULL,
    doc_type        TEXT    NOT NULL CHECK (doc_type IN ('INV','CM')),
    bill_period_key INTEGER NOT NULL REFERENCES dim_bill_period (bill_period_key),
    unit_key        INTEGER NOT NULL REFERENCES dim_unit (unit_key),
    acct_no         TEXT    NOT NULL,
    issue_date      TEXT    NOT NULL,
    billed_gal      REAL    NOT NULL,
    water_amt       REAL    NOT NULL,
    sewer_amt       REAL    NOT NULL,
    fee_amt         REAL    NOT NULL,
    net_amt         REAL    NOT NULL
);

CREATE INDEX IF NOT EXISTS ix_meter_unit    ON dim_meter (unit_key);
CREATE INDEX IF NOT EXISTS ix_occ_unit      ON dim_occupancy (unit_key, move_in);
CREATE INDEX IF NOT EXISTS ix_cons_meter    ON fact_consumption (meter_key, from_date);
CREATE INDEX IF NOT EXISTS ix_cons_period   ON fact_consumption (bill_period_key);
CREATE INDEX IF NOT EXISTS ix_daily_meter   ON fact_usage_daily (meter_key, date_key);
CREATE INDEX IF NOT EXISTS ix_daily_period  ON fact_usage_daily (bill_period_key, unit_key);
CREATE INDEX IF NOT EXISTS ix_inv_period    ON fact_invoice (bill_period_key);
```

## 02\_load.sql

[Open the file](inputs/02_load.sql) · SQL code, 8 KB

```
-- ============================================================================
-- 02_load.sql        Usage mart, release 4.2
-- Salmon Bay Submeter Billing, Inc.
--
-- Full reload of every mart table from staging. No incremental logic.
-- Run by build_mart.py after 01_tables.sql. Staging is attached as stg.
--
-- Change log
-- 2026-08-21  S. Tran   R4.2  New for 4.2.
-- 2026-08-28  S. Tran   R4.2  Daily fact split by occupancy.
-- 2026-09-02  S. Tran   R4.2  Rejects.
-- 2026-09-09  S. Tran   R4.2  Invoices moved here from the old billing rollup.
-- ============================================================================

BEGIN;

-- ---------------------------------------------------------------------------
-- 0. Clear down, children first
-- ---------------------------------------------------------------------------
DELETE FROM fact_usage_daily;
DELETE FROM fact_consumption;
DELETE FROM etl_reject;
DELETE FROM int_read;
DELETE FROM dim_occupancy;
DELETE FROM dim_bill_period;
DELETE FROM dim_meter;
DELETE FROM dim_unit;
DELETE FROM dim_property;
DELETE FROM dim_date;

-- ---------------------------------------------------------------------------
-- 1. Dimensions
-- ---------------------------------------------------------------------------
INSERT INTO dim_date (date_key, cal_date, cal_year, cal_month, day_of_month, day_of_week)
WITH RECURSIVE d (dt) AS (
    SELECT '2025-12-01'
    UNION ALL
    SELECT date(dt, '+1 day') FROM d WHERE dt < '2026-12-31'
)
SELECT CAST(strftime('%Y%m%d', dt) AS INTEGER),
       dt,
       CAST(strftime('%Y', dt) AS INTEGER),
       CAST(strftime('%m', dt) AS INTEGER),
       CAST(strftime('%d', dt) AS INTEGER),
       CAST(strftime('%w', dt) AS INTEGER)
FROM   d;

INSERT INTO dim_property (property_key, property_id, property_name, address, city,
                          client_name, unit_count, onboard_date)
SELECT ROW_NUMBER() OVER (ORDER BY property_id),
       property_id, property_name, address, city, client_name, unit_count, onboard_date
FROM   stg.stg_property;

INSERT INTO dim_unit (unit_key, unit_id, property_key, unit_no, unit_type, beds, sqft)
SELECT ROW_NUMBER() OVER (ORDER BY u.unit_id),
       u.unit_id, p.property_key, u.unit_no, u.unit_type, u.beds, u.sqft
FROM   stg.stg_unit u
JOIN   dim_property p ON p.property_id = u.property_id;

-- Meters on order have no serial yet and are left out
INSERT INTO dim_meter (meter_key, serial_no, unit_key, service, location, uom, dials,
                       multiplier, install_date, install_read, remove_date, remove_read)
SELECT ROW_NUMBER() OVER (ORDER BY m.asset_no),
       UPPER(TRIM(m.serial_no)), u.unit_key, m.service, m.location, m.uom, m.dials,
       m.multiplier, m.install_date, m.install_read, m.remove_date, m.remove_read
FROM   stg.stg_meter m
JOIN   dim_unit u ON u.unit_id = m.unit_id
WHERE  m.serial_no IS NOT NULL;

INSERT INTO dim_bill_period (bill_period_key, property_key, bill_period, start_date, end_date)
SELECT ROW_NUMBER() OVER (ORDER BY b.property_id, b.bill_period),
       p.property_key, b.bill_period, b.start_date, b.end_date
FROM   stg.stg_bill_period b
JOIN   dim_property p ON p.property_id = b.property_id;

INSERT INTO dim_occupancy (occupancy_key, unit_key, resident_acct, move_in, move_out)
VALUES (0, NULL, 'OWNER', NULL, NULL);

INSERT INTO dim_occupancy (occupancy_key, unit_key, resident_acct, move_in, move_out)
SELECT ROW_NUMBER() OVER (ORDER BY l.lease_id),
       u.unit_key, l.resident_acct, l.move_in, l.move_out
FROM   stg.stg_lease l
JOIN   dim_unit u ON u.unit_id = l.unit_id;

-- ---------------------------------------------------------------------------
-- 2. Reads
-- ---------------------------------------------------------------------------

-- 2a. Reads from meters we do not have on file
INSERT INTO etl_reject (read_id, serial_no, read_date, read_value, reason_code)
SELECT r.read_id, r.serial_no, r.read_date, r.read_value, 'R01'
FROM   stg.stg_read r
WHERE  UPPER(TRIM(r.serial_no)) NOT IN (SELECT UPPER(TRIM(serial_no)) FROM stg.stg_meter);

-- 2b. Rank the reads for each meter and date. Rank 1 is kept.
CREATE TEMP TABLE tmp_read_ranked AS
SELECT r.read_id, r.serial_no, m.meter_key, r.read_date, r.read_value, r.read_type,
       ROW_NUMBER() OVER (PARTITION BY m.meter_key, r.read_date
                          ORDER BY r.loaded_ts, r.read_id) AS rn
FROM   stg.stg_read r
JOIN   dim_meter m ON m.serial_no = UPPER(TRIM(r.serial_no));

INSERT INTO int_read (meter_key, read_date, read_value, read_type, read_src, read_id)
SELECT meter_key, read_date, read_value, read_type, 'READ', read_id
FROM   tmp_read_ranked
WHERE  rn = 1;

INSERT INTO etl_reject (read_id, serial_no, read_date, read_value, reason_code)
SELECT read_id, serial_no, read_date, read_value, 'R02'
FROM   tmp_read_ranked
WHERE  rn > 1;

DROP TABLE tmp_read_ranked;

-- ---------------------------------------------------------------------------
-- 3. Consumption by read interval
-- ---------------------------------------------------------------------------
INSERT INTO fact_consumption (meter_key, unit_key, bill_period_key, from_date, to_date,
                              days, usage_native, usage_gal, is_estimated)
WITH pairs AS (
    SELECT i.meter_key,
           LAG(i.read_date)  OVER w AS from_date,
           i.read_date              AS to_date,
           LAG(i.read_value) OVER w AS from_read,
           i.read_value             AS to_read,
           i.read_type
    FROM   int_read i
    WINDOW w AS (PARTITION BY i.meter_key ORDER BY i.read_date)
),
used AS (
    SELECT p.*,
           CASE WHEN p.to_read >= p.from_read
                THEN p.to_read - p.from_read
                ELSE p.to_read - p.from_read + 1000000     -- register rolled over
           END AS usage_native
    FROM   pairs p
    WHERE  p.from_date IS NOT NULL
)
SELECT x.meter_key,
       m.unit_key,
       b.bill_period_key,
       x.from_date,
       x.to_date,
       CAST(julianday(x.to_date) - julianday(x.from_date) AS INTEGER),
       x.usage_native,
       x.usage_native * m.multiplier * CASE m.uom WHEN 'CF' THEN 7.48052 ELSE 1 END,
       CASE WHEN x.read_type = 'E' THEN 1 ELSE 0 END
FROM   used x
JOIN   dim_meter m       ON m.meter_key = x.meter_key
JOIN   dim_unit u        ON u.unit_key = m.unit_key
JOIN   dim_bill_period b ON b.property_key = u.property_key
                        AND x.from_date >= b.start_date
                        AND x.from_date <  b.end_date
ORDER  BY x.meter_key, x.from_date;

-- ---------------------------------------------------------------------------
-- 4. Daily usage, charged to whoever had the unit that day
-- ---------------------------------------------------------------------------
INSERT INTO fact_usage_daily (meter_key, unit_key, date_key, bill_period_key,
                              occupancy_key, gal)
SELECT c.meter_key,
       c.unit_key,
       d.date_key,
       c.bill_period_key,
       o.occupancy_key,
       c.usage_gal / c.days
FROM   fact_consumption c
JOIN   dim_date d       ON d.cal_date >= c.from_date
                       AND d.cal_date <  c.to_date
JOIN   dim_occupancy o  ON o.unit_key = c.unit_key
                       AND d.cal_date BETWEEN o.move_in AND COALESCE(o.move_out, '9999-12-31');

-- ---------------------------------------------------------------------------
-- 5. Invoices and credit memos, voids left out
-- ---------------------------------------------------------------------------
INSERT INTO fact_invoice (invoice_no, doc_type, bill_period_key, unit_key, acct_no,
                          issue_date, billed_gal, water_amt, sewer_amt, fee_amt, net_amt)
SELECT i.invoice_no, i.doc_type, b.bill_period_key, u.unit_key, i.acct_no,
       i.issue_date, i.billed_gal, i.water_amt, i.sewer_amt, i.fee_amt, i.net_amt
FROM   stg.stg_invoice i
JOIN   dim_property p    ON p.property_id = i.property_id
JOIN   dim_bill_period b ON b.property_key = p.property_key
                        AND b.bill_period = i.bill_period
JOIN   dim_unit u        ON u.unit_id = i.unit_id
WHERE  i.status <> 'V'
ORDER  BY i.invoice_no;

COMMIT;
```

## 03\_views.sql

[Open the file](inputs/03_views.sql) · SQL code, 5 KB

```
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
           SUM(CASE WHEN occupancy_key <> 0 THEN 1   ELSE 0 END)  AS occupied_unit_days
    FROM   fact_usage_daily
    GROUP  BY bill_period_key
),
est AS (
    SELECT bill_period_key,
           ROUND(100 * (SUM(is_estimated) / COUNT(*)), 1)         AS est_read_pct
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
```

## billing\_register\_2026YTD.csv

[Open the file](inputs/billing_register_2026YTD.csv) · CSV table, 4 KB

| property\_id | bill\_period | invoice\_count | credit\_memo\_count | void\_count | resident\_gal | owner\_gal | water\_amt | sewer\_amt | fee\_amt | credit\_amt | net\_billed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P-1018 | 2026-01 | 50 | 1 | 2 | 109585.0 | 8200.0 | 1135.29 | 2982.19 | 196.00 | -15.34 | 4298.14 |
| P-1018 | 2026-02 | 50 | 0 | 2 | 108240.0 | 8390.0 | 1124.13 | 2952.97 | 196.00 | 0.00 | 4273.10 |
| P-1018 | 2026-03 | 50 | 1 | 0 | 105506.2 | 7761.7 | 1091.71 | 2867.86 | 196.00 | -4.00 | 4151.57 |
| P-1018 | 2026-04 | 48 | 0 | 1 | 112382.6 | 8226.4 | 1162.50 | 3053.71 | 188.00 | 0.00 | 4404.21 |
| P-1018 | 2026-05 | 49 | 0 | 0 | 106819.5 | 13306.5 | 1157.83 | 3041.46 | 192.00 | 0.00 | 4391.29 |
| P-1018 | 2026-06 | 47 | 1 | 2 | 115148.0 | 13822.0 | 1243.05 | 3265.41 | 184.00 | -15.82 | 4676.64 |
| P-1018 | 2026-07 | 50 | 2 | 0 | 111284.0 | 12131.0 | 1189.48 | 3124.77 | 196.00 | -25.57 | 4484.68 |
| P-1018 | 2026-08 | 48 | 2 | 0 | 116547.0 | 13890.0 | 1257.21 | 3302.55 | 188.00 | -8.00 | 4739.76 |
| P-1027 | 2026-01 | 38 | 2 | 0 | 83599.9 | 6529.1 | 868.69 | 2282.00 | 148.00 | -27.94 | 3270.75 |
| P-1027 | 2026-02 | 37 | 1 | 1 | 79220.0 | 5910.0 | 820.52 | 2155.42 | 144.00 | -29.34 | 3090.60 |
| P-1027 | 2026-03 | 38 | 1 | 1 | 74146.0 | 6009.0 | 772.56 | 2029.48 | 148.00 | -4.00 | 2946.04 |
| P-1027 | 2026-04 | 36 | 0 | 1 | 83366.0 | 6198.0 | 863.23 | 2267.66 | 140.00 | 0.00 | 3270.89 |
| P-1027 | 2026-05 | 37 | 0 | 2 | 80472.0 | 6116.0 | 834.55 | 2192.33 | 144.00 | 0.00 | 3170.88 |
| P-1027 | 2026-06 | 36 | 1 | 0 | 86224.2 | 6250.8 | 891.30 | 2341.38 | 140.00 | -22.56 | 3350.12 |
| P-1027 | 2026-07 | 35 | 2 | 2 | 82094.6 | 6595.4 | 854.82 | 2245.55 | 136.00 | -43.61 | 3192.76 |
| P-1027 | 2026-08 | 35 | 1 | 2 | 82278.6 | 5358.4 | 844.67 | 2218.91 | 136.00 | -4.00 | 3195.58 |
| P-1040 | 2026-01 | 66 | 0 | 2 | 141809.1 | 12663.9 | 1488.85 | 3911.12 | 260.00 | 0.00 | 5659.97 |
| P-1040 | 2026-02 | 65 | 0 | 2 | 140544.3 | 12365.7 | 1473.79 | 3871.57 | 256.00 | 0.00 | 5601.36 |
| P-1040 | 2026-03 | 65 | 0 | 0 | 133640.3 | 10518.7 | 1389.42 | 3649.97 | 256.00 | 0.00 | 5295.39 |
| P-1040 | 2026-04 | 65 | 1 | 1 | 152546.7 | 11680.3 | 1582.88 | 4158.14 | 256.00 | -45.30 | 5951.72 |
| P-1040 | 2026-05 | 67 | 0 | 1 | 139565.0 | 16243.0 | 1501.78 | 3944.91 | 264.00 | 0.00 | 5710.69 |
| P-1040 | 2026-06 | 66 | 0 | 1 | 152317.2 | 20033.8 | 1661.14 | 4363.74 | 260.00 | 0.00 | 6284.88 |
| P-1040 | 2026-07 | 66 | 0 | 1 | 155411.8 | 19662.2 | 1687.45 | 4432.75 | 260.00 | 0.00 | 6380.20 |
| P-1040 | 2026-08 | 62 | 1 | 0 | 147516.1 | 18590.9 | 1600.99 | 4205.71 | 244.00 | -20.35 | 6030.35 |
| P-1052 | 2026-01 | 31 | 0 | 1 | 68535.0 | 5180.0 | 628.70 | 1430.87 | 120.00 | 0.00 | 2179.57 |
| P-1052 | 2026-02 | 32 | 1 | 0 | 66815.2 | 5761.8 | 618.99 | 1408.73 | 124.00 | -15.89 | 2135.83 |
| P-1052 | 2026-03 | 29 | 1 | 2 | 60644.0 | 4475.0 | 555.40 | 1263.98 | 112.00 | -7.20 | 1924.18 |
| P-1052 | 2026-04 | 33 | 1 | 1 | 64263.7 | 6562.3 | 604.06 | 1374.78 | 128.00 | -25.45 | 2081.39 |
| P-1052 | 2026-05 | 29 | 2 | 1 | 65334.8 | 5464.2 | 603.82 | 1374.25 | 112.00 | -20.35 | 2069.72 |
| P-1052 | 2026-06 | 31 | 2 | 1 | 64574.5 | 7085.5 | 611.14 | 1390.93 | 120.00 | -33.10 | 2088.97 |
| P-1052 | 2026-07 | 28 | 1 | 1 | 65925.5 | 5738.5 | 611.20 | 1391.02 | 108.00 | -4.00 | 2106.22 |
| P-1052 | 2026-08 | 29 | 0 | 0 | 69221.0 | 5374.0 | 636.20 | 1447.93 | 112.00 | 0.00 | 2196.13 |
| P-1063 | 2026-01 | 44 | 2 | 2 | 96863.1 | 8096.1 | 766.10 | 1946.11 | 172.00 | -26.13 | 2858.08 |
| P-1063 | 2026-02 | 43 | 0 | 2 | 99735.4 | 7849.4 | 785.24 | 1994.75 | 168.00 | 0.00 | 2947.99 |
| P-1063 | 2026-03 | 42 | 0 | 2 | 83614.0 | 8239.3 | 670.42 | 1703.10 | 164.00 | 0.00 | 2537.52 |
| P-1063 | 2026-04 | 42 | 1 | 1 | 87476.5 | 8715.6 | 702.11 | 1783.55 | 164.00 | -4.00 | 2645.66 |
| P-1063 | 2026-05 | 42 | 1 | 1 | 98346.4 | 10517.6 | 794.59 | 2018.48 | 164.00 | -20.11 | 2956.96 |
| P-1063 | 2026-06 | 43 | 0 | 1 | 104081.3 | 12771.9 | 852.92 | 2166.61 | 168.00 | 0.00 | 3187.53 |
| P-1063 | 2026-07 | 45 | 0 | 1 | 103373.3 | 12140.9 | 843.17 | 2141.82 | 176.00 | 0.00 | 3160.99 |
| P-1063 | 2026-08 | 42 | 0 | 1 | 106560.0 | 12155.8 | 866.49 | 2201.17 | 164.00 | 0.00 | 3231.66 |
| P-1071 | 2026-01 | 25 | 0 | 1 | 55019.0 | 4190.0 | 547.73 | 1237.14 | 96.00 | 0.00 | 1880.87 |
| P-1071 | 2026-02 | 25 | 2 | 0 | 54332.0 | 4250.0 | 541.91 | 1224.03 | 96.00 | -12.66 | 1849.28 |
| P-1071 | 2026-03 | 25 | 1 | 0 | 51429.2 | 4136.7 | 514.03 | 1161.00 | 96.00 | -4.00 | 1767.03 |
| P-1071 | 2026-04 | 24 | 1 | 0 | 56264.0 | 3291.0 | 550.92 | 1244.36 | 92.00 | -28.74 | 1858.54 |
| P-1071 | 2026-05 | 27 | 0 | 2 | 52154.0 | 5453.0 | 532.91 | 1203.67 | 104.00 | 0.00 | 1840.58 |
| P-1071 | 2026-06 | 23 | 0 | 1 | 56492.0 | 4027.0 | 559.83 | 1264.49 | 88.00 | 0.00 | 1912.32 |
| P-1071 | 2026-07 | 24 | 1 | 1 | 56060.3 | 4812.7 | 563.12 | 1271.90 | 92.00 | -4.00 | 1923.02 |
| P-1071 | 2026-08 | 24 | 1 | 1 | 59764.0 | 4043.0 | 590.27 | 1333.23 | 92.00 | -16.17 | 1999.33 |

## build\_mart.py

[Open the file](inputs/build_mart.py) · Python code, 1 KB

```
"""build_mart.py - builds the usage mart from a staging file.

    python build_mart.py stg_2026-08.db usage_mart.db

Runs 01_tables.sql, 02_load.sql and 03_views.sql from this folder against the
mart file, with staging attached as stg, then prints the row counts.
Creates the mart file if it does not exist. Needs SQLite 3.28 or later.
"""
import sqlite3
import sys
import time
from pathlib import Path

SCRIPTS = ("01_tables.sql", "02_load.sql", "03_views.sql")


def main(staging, mart):
    if not Path(staging).is_file():
        sys.exit(f"Staging file not found: {staging}")
    here = Path(__file__).resolve().parent
    con = sqlite3.connect(mart)
    con.execute("ATTACH DATABASE ? AS stg", (staging,))
    start = time.time()
    for name in SCRIPTS:
        con.executescript((here / name).read_text(encoding="utf-8"))
        print(f"{name:<16} ok")
    tables = con.execute(
        "SELECT name FROM main.sqlite_master WHERE type = 'table' ORDER BY name"
    ).fetchall()
    for (table,) in tables:
        rows = con.execute(f"SELECT COUNT(*) FROM main.{table}").fetchone()[0]
        print(f"  {table:<20}{rows:>9,}")
    print(f"Built {mart} in {time.time() - start:.1f} s")
    con.close()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
```

## stg\_2026-08.db

[Open the file](inputs/stg_2026-08.db) · SQLite database, 472 KB

**Table: stg\_property** (6 rows)

| property\_id | property\_name | address | city | state | client\_name | unit\_count | water\_rate\_ccf | sewer\_rate\_ccf | service\_fee | onboard\_date |
|---|---|---|---|---|---|---|---|---|---|---|
| P-1018 | Alder Court Apartments | 4218 Aurora Ave N | Seattle | WA | Kestrel Property Mgmt | 48 | 7.21 | 18.94 | 4 | 2019-03-01 |
| P-1027 | Leary Way Lofts | 1150 NW Leary Way | Seattle | WA | Kestrel Property Mgmt | 36 | 7.21 | 18.94 | 4 | 2020-07-01 |
| P-1040 | Lake City Commons | 12730 33rd Ave NE | Seattle | WA | Northlake Residential LLC | 64 | 7.21 | 18.94 | 4 | 2021-02-01 |
| P-1052 | Burien Crest | 14615 8th Ave SW | Burien | WA | Northlake Residential LLC | 30 | 6.38 | 14.52 | 4 | 2022-10-01 |
| P-1063 | Highlands Court | 3105 NE Sunset Blvd | Renton | WA | Dahl &amp; Pruitt Investments | 42 | 5.46 | 13.87 | 4 | 2023-06-01 |
| P-1071 | Juanita Landing | 9821 NE 120th Pl | Kirkland | WA | Harborline Homes | 24 | 6.92 | 15.63 | 4 | 2024-11-01 |

**Table: stg\_unit** (250 rows)

| unit\_id | property\_id | unit\_no | unit\_type | beds | sqft |
|---|---|---|---|---|---|
| P1018-101 | P-1018 | 101 | R | 3 | 1221 |
| P1018-102 | P-1018 | 102 | R | 3 | 1219 |
| P1018-103 | P-1018 | 103 | R | 3 | 1150 |
| P1018-104 | P-1018 | 104 | R | 2 | 905 |
| P1018-105 | P-1018 | 105 | R | 1 | 642 |
| P1018-106 | P-1018 | 106 | R | 2 | 928 |
| P1018-107 | P-1018 | 107 | R | 0 | 518 |
| P1018-108 | P-1018 | 108 | R | 2 | 954 |
| P1018-109 | P-1018 | 109 | R | 0 | 513 |
| P1018-110 | P-1018 | 110 | R | 1 | 648 |
| P1018-111 | P-1018 | 111 | R | 1 | 627 |
| P1018-112 | P-1018 | 112 | R | 0 | 495 |
| P1018-201 | P-1018 | 201 | R | 2 | 951 |
| P1018-202 | P-1018 | 202 | R | 0 | 462 |
| P1018-203 | P-1018 | 203 | R | 1 | 665 |

… (235 more rows in the original file)

**Table: stg\_meter** (331 rows)

| asset\_no | serial\_no | unit\_id | service | location | uom | dials | multiplier | install\_date | install\_read | remove\_date | remove\_read | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3102 | B20784348 | P1063-114 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-03 | 0 |   |   |   |
| 3103 | B20143102 | P1063-109 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-04 | 0 |   |   |   |
| 3104 | B20576260 | P1063-112 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-04 | 0 |   |   |   |
| 3105 | B21012575 | P1063-106 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-05 | 0 |   |   |   |
| 3107 | B21276081 | P1063-102 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-11 | 0 |   |   |   |
| 3108 | B21883526 | P1063-110 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-13 | 0 |   |   |   |
| 3110 | B21735770 | P1063-104 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-16 | 0 |   |   |   |
| 3111 | B21000023 | P1063-103 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-17 | 0 |   |   |   |
| 3112 | B20698412 | P1063-113 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-18 | 0 |   |   |   |
| 3113 | B20265025 | P1063-107 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-19 | 0 |   |   |   |
| 3114 | B20645211 | P1063-111 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-19 | 0 |   |   |   |
| 3115 | B20417972 | P1063-101 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-23 | 0 |   |   |   |
| 3116 | B20498058 | P1063-105 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-24 | 0 |   |   |   |
| 3117 | B20324050 | P1063-108 | CW | Kitchen | CUFT | 5 | 1 | 2011-05-25 | 0 |   |   |   |
| 3118 | B20470152 | P1040-409 | CW | Kitchen | GAL | 5 | 1 | 2016-02-01 | 0 |   |   |   |

… (316 more rows in the original file)

**Table: stg\_read** (2,934 rows)

| read\_id | serial\_no | read\_date | read\_value | read\_type | read\_method | loaded\_ts |
|---|---|---|---|---|---|---|
| 771200 | N5130297 | 2025-12-20 | 47548 | A | AMR | 2025-12-20 05:10:23 |
| 771201 | N5786479 | 2025-12-20 | 55912 | A | AMR | 2025-12-20 05:10:44 |
| 771202 | N5969505 | 2025-12-20 | 67410 | A | AMR | 2025-12-20 05:11:45 |
| 771203 | N5720175 | 2025-12-20 | 40291 | A | AMR | 2025-12-20 05:12:10 |
| 771204 | N5949327 | 2025-12-20 | 39119 | A | AMR | 2025-12-20 05:12:13 |
| 771205 | N5513254 | 2025-12-20 | 33071 | A | AMR | 2025-12-20 05:13:41 |
| 771206 | N5635984 | 2025-12-20 | 63584 | A | AMR | 2025-12-20 05:13:49 |
| 771207 | N5160355 | 2025-12-20 | 80795 | A | AMR | 2025-12-20 05:14:05 |
| 771208 | N5110313 | 2025-12-20 | 56645 | A | AMR | 2025-12-20 05:15:02 |
| 771209 | N5658921 | 2025-12-20 | 23186 | A | AMR | 2025-12-20 05:15:34 |
| 771210 | N5836063 | 2025-12-20 | 98741 | A | AMR | 2025-12-20 05:16:10 |
| 771211 | N5194390 | 2025-12-20 | 73325 | A | AMR | 2025-12-20 05:16:21 |
| 771212 | N5278321 | 2025-12-20 | 27893 | A | AMR | 2025-12-20 05:17:09 |
| 771213 | N5633800 | 2025-12-20 | 85122 | A | AMR | 2025-12-20 05:17:20 |
| 771214 | N5710702 | 2025-12-20 | 35101 | A | AMR | 2025-12-20 05:18:00 |

… (2,919 more rows in the original file)

**Table: stg\_lease** (300 rows)

| lease\_id | unit\_id | resident\_acct | move\_in | move\_out |
|---|---|---|---|---|
| 8801 | P1018-101 | R-204104 | 2021-06-10 |   |
| 8802 | P1018-102 | R-204105 | 2024-11-18 |   |
| 8803 | P1018-103 | R-204112 | 2025-07-27 | 2026-04-25 |
| 8804 | P1018-104 | R-204117 | 2021-10-18 |   |
| 8805 | P1018-105 | R-204119 | 2021-12-23 |   |
| 8806 | P1018-106 | R-204120 | 2022-08-06 |   |
| 8807 | P1018-107 | R-204127 | 2023-04-08 | 2026-04-16 |
| 8808 | P1018-107 | R-204136 | 2026-04-19 |   |
| 8809 | P1018-108 | R-204143 | 2021-11-22 |   |
| 8810 | P1018-109 | R-204146 | 2024-10-02 |   |
| 8811 | P1018-110 | R-204151 | 2022-08-23 |   |
| 8812 | P1018-111 | R-204159 | 2025-06-18 |   |
| 8813 | P1018-112 | R-204166 | 2025-03-11 |   |
| 8814 | P1018-201 | R-204171 | 2023-06-30 |   |
| 8815 | P1018-202 | R-204173 | 2022-01-03 |   |

… (285 more rows in the original file)

**Table: stg\_bill\_period** (48 rows)

| property\_id | bill\_period | start\_date | end\_date |
|---|---|---|---|
| P-1018 | 2026-01 | 2025-12-24 | 2026-01-24 |
| P-1018 | 2026-02 | 2026-01-24 | 2026-02-24 |
| P-1018 | 2026-03 | 2026-02-24 | 2026-03-24 |
| P-1018 | 2026-04 | 2026-03-24 | 2026-04-24 |
| P-1018 | 2026-05 | 2026-04-24 | 2026-05-25 |
| P-1018 | 2026-06 | 2026-05-25 | 2026-06-24 |
| P-1018 | 2026-07 | 2026-06-24 | 2026-07-24 |
| P-1018 | 2026-08 | 2026-07-24 | 2026-08-24 |
| P-1027 | 2026-01 | 2025-12-25 | 2026-01-26 |
| P-1027 | 2026-02 | 2026-01-26 | 2026-02-25 |
| P-1027 | 2026-03 | 2026-02-25 | 2026-03-25 |
| P-1027 | 2026-04 | 2026-03-25 | 2026-04-25 |
| P-1027 | 2026-05 | 2026-04-25 | 2026-05-25 |
| P-1027 | 2026-06 | 2026-05-25 | 2026-06-25 |
| P-1027 | 2026-07 | 2026-06-25 | 2026-07-25 |

… (33 more rows in the original file)

**Table: stg\_invoice** (2,071 rows)

| invoice\_no | doc\_type | bill\_period | property\_id | unit\_id | acct\_no | issue\_date | status | billed\_gal | water\_amt | sewer\_amt | fee\_amt | net\_amt | ref\_invoice\_no |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2601-0001 | INV | 2026-01 | P-1018 | P1018-101 | R-204104 | 2026-01-27 | P | 4252 | 40.98 | 107.66 | 4 | 152.64 |   |
| 2601-0002 | INV | 2026-01 | P-1018 | P1018-102 | R-204105 | 2026-01-27 | P | 3584 | 34.54 | 90.74 | 4 | 129.28 |   |
| 2601-0003 | INV | 2026-01 | P-1018 | P1018-103 | R-204112 | 2026-01-27 | P | 3980 | 38.36 | 100.77 | 4 | 143.13 |   |
| 2601-0004 | INV | 2026-01 | P-1018 | P1018-104 | R-204117 | 2026-01-27 | P | 2951 | 28.44 | 74.72 | 4 | 107.16 |   |
| 2601-0005 | INV | 2026-01 | P-1018 | P1018-105 | R-204119 | 2026-01-27 | P | 2138 | 20.61 | 54.13 | 4 | 78.74 |   |
| 2601-0006 | INV | 2026-01 | P-1018 | P1018-106 | R-204120 | 2026-01-27 | V | 7143.8 | 68.85 | 180.87 | 4 | 253.72 |   |
| 2601-0007 | INV | 2026-01 | P-1018 | P1018-107 | R-204127 | 2026-01-27 | P | 1508 | 14.53 | 38.18 | 4 | 56.71 |   |
| 2601-0008 | INV | 2026-01 | P-1018 | P1018-108 | R-204143 | 2026-01-27 | P | 2501 | 24.11 | 63.32 | 4 | 91.43 |   |
| 2601-0009 | INV | 2026-01 | P-1018 | P1018-109 | R-204146 | 2026-01-27 | P | 1264 | 12.18 | 32 | 4 | 48.18 |   |
| 2601-0010 | INV | 2026-01 | P-1018 | P1018-110 | R-204151 | 2026-01-27 | P | 1950 | 18.79 | 49.37 | 4 | 72.16 |   |
| 2601-0011 | INV | 2026-01 | P-1018 | P1018-111 | R-204159 | 2026-01-27 | P | 2043 | 19.69 | 51.73 | 4 | 75.42 |   |
| 2601-0012 | INV | 2026-01 | P-1018 | P1018-112 | R-204166 | 2026-01-27 | P | 1236 | 11.91 | 31.29 | 4 | 47.2 |   |
| 2601-0013 | INV | 2026-01 | P-1018 | P1018-201 | R-204171 | 2026-01-27 | P | 2333 | 22.49 | 59.07 | 4 | 85.56 |   |
| 2601-0014 | INV | 2026-01 | P-1018 | P1018-202 | R-204173 | 2026-01-27 |   | 1753 | 16.9 | 44.38 | 4 | 65.28 |   |
| 2601-0015 | INV | 2026-01 | P-1018 | P1018-203 | R-204174 | 2026-01-27 | P | 2334 | 22.5 | 59.09 | 4 | 85.59 |   |

… (2,056 more rows in the original file)

## test\_log\_r42.xlsx

[Open the file](inputs/test_log_r42.xlsx) · Excel workbook, 10 KB

**Sheet: Release**

| Usage mart release test log |   |
|---|---|
| Release | 4.2 |
| Scripts under test | 01\_tables.sql, 02\_load.sql, 03\_views.sql |
| Specification | usage\_mart\_spec\_r42.docx, revision C |
| Staging file | stg\_2026-08.db, taken 2026-09-14 21:10 |
| Control | billing\_register\_2026YTD.csv |
| Cases written by | Anna Park, 2026-09-14 |
| Planned release | Friday 2026-09-18 |
| Cycle 1 (scripts as received) |   |
| Run date |   |
| Run by |   |
| Cases passed / failed |   |
| Cycle 2 (corrected scripts) |   |
| Run date |   |
| Run by |   |
| Cases passed / failed |   |
| Defects open |   |
| Ready to release (Y/N) |   |

**Sheet: Cases**

| Case | Area | Spec | Check | Expected | Cycle 1 actual | Cycle 1 P/F | Defect no. | Cycle 2 actual | Cycle 2 P/F | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 | Build | 1 | Build on an empty mart file | Finishes with no error in under 2 minutes |   |   |   |   |   |   |
| T02 | Build | 1 | Build a second time on the same mart file | Every table has the same row count as after the first build |   |   |   |   |   |   |
| T03 | Build | 4, 6 | View column names and order against the spec and the script as received | No change |   |   |   |   |   |   |
| T04 | Build |   | PRAGMA foreign\_key\_check | No rows |   |   |   |   |   |   |
| T05 | Dimensions | 2 | Rows in dim\_property, dim\_unit, dim\_bill\_period | 6, 250, 48 |   |   |   |   |   |   |
| T06 | Dimensions | 2 | Rows in dim\_meter | 328. The 3 meters on order are left out |   |   |   |   |   |   |
| T07 | Dimensions |   | dim\_date from 2025-12-01 to 2026-12-31 | 396 rows, no gaps |   |   |   |   |   |   |
| T08 | Reads | 3.1 | Reads rejected R01 | 17. P-1009 transmitters still polling after the contract ended, and one bench unit |   |   |   |   |   |   |
| T09 | Reads | 3.2 | Rows in stg\_read against int\_read (READ) plus etl\_reject | 2,934 on both sides, each read\_id once |   |   |   |   |   |   |
| T10 | Usage | 3.4 | P-1040 unit 402, meter B20786043, 5-dial register rolled over, interval ending 2026-08-26 | 2,651 gal |   |   |   |   |   |   |
| T11 | Usage | 3.4 | P-1018 laundry, meter B20386360, 6-dial register with multiplier 10 rolled over, interval ending 2026-07-24 | 6,580 gal |   |   |   |   |   |   |
| T12 | Usage | 3.4 | Rows in fact\_consumption with negative usage | None |   |   |   |   |   |   |
| T13 | Usage | 3.3 | P-1040 unit 214, meter changed 2026-08-11, period 2026-08 | B20593650: 889 gal to 8/11. B20298811: 1,013 gal from 8/11. Total 1,902 gal |   |   |   |   |   |   |
| T14 | Daily | 3.6 | Daily gallons against interval gallons, every meter | Equal for all meters, within 0.01 gal |   |   |   |   |   |   |
| T15 | Daily | 3.6 | Same meter and date more than once in fact\_usage\_daily | None |   |   |   |   |   |   |
| T16 | Daily | 3.8 | P-1018 unit 207, move-out and move-in both 2026-08-08, period 2026-08 | R-205648: 15 days, 987.10 gal; R-205652: 16 days, 1,052.90 gal |   |   |   |   |   |   |
| T17 | Daily | 3.8 | P-1040 unit 305, moved out 2026-07-31, empty after that, period 2026-08 | R-205656: 4 days, 24.93 gal; OWNER: 26 days, 162.07 gal |   |   |   |   |   |   |
| T18 | Invoices | 3.9 | invoice\_count in v\_property\_month against the register, all 48 rows | All equal. 2026-08: P-1018 48, P-1027 35, P-1040 62, P-1052 29, P-1063 42, P-1071 24. Year to date 1,988 |   |   |   |   |   |   |
| T19 | Invoices | 3.9 | Voided invoices in fact\_invoice | None of the 48 |   |   |   |   |   |   |
| T20 | Invoices | 3.9 | Credit memos in fact\_invoice | 35, all negative |   |   |   |   |   |   |
| T21 | Invoices | 3.9 | net\_billed in v\_property\_month against the register, all 48 rows | All equal to the cent. Year to date \$163,160.94 |   |   |   |   |   |   |
| T22 | Views | 4 | resident\_gal and owner\_gal in v\_property\_month against the register, all 48 rows | All within 1.0 gal |   |   |   |   |   |   |
| T23 | Views | 4 | P-1027, 2026-08: occupied\_unit\_days and gal\_per\_occ\_unit\_day | 1,018 and 80.8 |   |   |   |   |   |   |
| T24 | Views | 4 | P-1018, 2026-08: est\_read\_pct | 6.0  (3 of 50 intervals) |   |   |   |   |   |   |
| T25 | Views | 4 | v\_tieout, all 48 rows | resident\_diff and owner\_diff within 1.0 gal on every row |   |   |   |   |   |   |

**Sheet: Defects**

| Defect no. | Found by case | Script | Object or section | What was wrong | Effect on the mart | Correction made | Retest case(s) | Status |
|---|---|---|---|---|---|---|---|---|

## usage\_mart\_spec\_r42.docx

[Open the file](inputs/usage_mart_spec_r42.docx) · Word document, 39 KB

Salmon Bay Submeter Billing, Inc. \| Release 4.2, revision C \| September 10, 2026  
Prepared by Samuel Tran. Billing rules confirmed by Anna Park.

#### 1. What the mart is

The usage mart is one SQLite file. It is rebuilt in full every night from the staging file, then copied read-only to the client portal server. The month-end workbook reads the same file. Release 4.2 replaces the monthly rollup tables of 4.1 with one row per read interval and one row per meter per day, so that usage can be split on the day a unit changes hands.

The build is three scripts run in order by build_mart.py: 01_tables.sql, 02_load.sql, 03_views.sql. A build may be run again on an existing mart file, for example after a failed copy. The result must be the same as a build on an empty file.

#### 2. Staging tables

| **Table**       | **One row per**          | **Notes**                                                                                                                                                                                          |
|-----------------|--------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| stg_property    | Property                 | Six properties under contract.                                                                                                                                                                     |
| stg_unit        | Unit                     | unit_type R is residential, C is common area (laundry, irrigation). One common unit per property.                                                                                                  |
| stg_meter       | Meter asset              | serial_no is blank while a meter is on order. dials is the number of digits on the register. multiplier is register units per count. A meter that was swapped out has remove_date and remove_read. |
| stg_read        | Read received            | read_type A is actual, E is estimated. read_method is AMR, MANUAL or EST. The read system re-sends and corrects reads as new rows; loaded_ts is when the row arrived.                              |
| stg_lease       | Lease                    | move_out is blank for a current resident. Leases for one unit do not overlap.                                                                                                                      |
| stg_bill_period | Property and bill period | start_date is the previous closing read date. end_date is this closing read date.                                                                                                                  |
| stg_invoice     | Invoice or credit memo   | doc_type INV or CM. status P is posted, V is void. Invoices keyed by hand have a blank status. Accounts that start with OWN- are the property owner.                                               |

#### 3. Load rules

##### 3.1 Matching reads to meters

Trim the serial number and put it in upper case on both sides before matching. A read whose serial is not in stg_meter goes to etl_reject with reason R01.

##### 3.2 One read per meter per date

If a meter has more than one read for a date, keep the one with the latest loaded_ts. The others go to etl_reject with reason R02. Every row of stg_read ends up in int_read or in etl_reject, once.

##### 3.3 Meter changeouts

The first read in staging for each property is the opening read of December 2025, on the start_date of period 2026-01. A meter installed after that date starts from its install_date and install_read, which go into int_read with read_src INSTALL. A meter that was removed ends at its remove_date and remove_read, with read_src REMOVE. Both are type A. Reads from stg_read have read_src READ. The install and removal reads are not in stg_read.

##### 3.4 Usage between reads

One row in fact_consumption for each pair of consecutive reads on a meter. Usage is the later read minus the earlier read. Meters do not run backward and estimates are set low, so a later read that is lower means the register has rolled over: add 10 to the power of dials. A row is marked estimated when its closing read is type E.

##### 3.5 Gallons

Gallons = register usage × multiplier × the factor for the unit of measure.

| **uom** | **Meaning**                                   | **Gallons per unit** |
|---------|-----------------------------------------------|----------------------|
| GAL     | Gallons                                       | 1                    |
| CF      | Cubic feet                                    | 7.48052              |
| CUFT    | Cubic feet, on asset records made before 2015 | 7.48052              |

##### 3.6 Daily usage

Meters are polled just after midnight. An interval covers the earlier read date through the day before the later read date. Spread its gallons evenly over those days, one row per meter per day in fact_usage_daily. For every meter, daily gallons add up to interval gallons.

##### 3.7 Bill period

A day belongs to the period where start_date ≤ day \< end_date for that property. A read interval never crosses two periods.

##### 3.8 Who is charged

A resident is charged from move_in through the day before move_out. The move-out day belongs to the next resident if one moves in that day, otherwise to the owner. Any day with no resident, and every day on a common-area meter, is charged to the owner, occupancy_key 0.

##### 3.9 Invoices

Load every invoice and credit memo except voids. A blank status means posted. Credit memo amounts are already negative in staging. A voided invoice that was reissued has a new invoice number for the reissue, with the voided number in ref_invoice_no. On a credit memo, ref_invoice_no is the invoice being credited.

#### 4. Views

Column names and order are fixed. The portal selects by name and the month-end workbook reads by position.

| **View**         | **Column**                                  | **Definition**                                                                                                      |
|------------------|---------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| v_unit_usage     | days, gal                                   | Days and gallons by unit, bill period and account. Owner days show as OWNER.                                        |
| v_property_month | resident_gal, owner_gal                     | Gallons charged to residents and to the owner.                                                                      |
|                  | occupied_unit_days                          | Days on which a residential unit had a resident. A unit counts once per day, whatever number of meters it has.      |
|                  | gal_per_occ_unit_day                        | resident_gal ÷ occupied_unit_days, one decimal.                                                                     |
|                  | est_read_pct                                | Read intervals marked estimated ÷ all read intervals in the period, as a percentage, one decimal.                   |
|                  | invoice_count, net_billed                   | Invoices, not counting credit memos. Net of credit memos.                                                           |
| v_tieout         | resident_diff, owner_diff                   | Metered gallons less billed gallons. Should be within 1.0 gallon either way, because invoices round to 0.01 gallon. |
| v_vacant_usage   | vacant_days, vacant_gal, gal_per_vacant_day | Residential units with owner days in the period.                                                                    |

#### 5. Billing register

billing_register_2026YTD.csv is exported from the billing system, which calculates usage on its own from the same reads and leases. It is the control for the mart. invoice_count leaves out voids and credit memos; void_count and credit_memo_count give those. net_billed = water_amt + sewer_amt + fee_amt + credit_amt. Gallons are shown to one decimal.

#### 6. Script standards

- Each correction gets its own line in the Change log at the top of the script: date, initial and name, release, defect number, what changed.

- A table, column or view is not renamed, dropped or reordered within a release. Indexes and constraints may be added.

- Every script runs through build_mart.py unchanged, with no manual step before or after.

- No property, meter, unit or account number is written into a script.

- SQLite core functions only. The portal server’s build does not include the optional math functions.
