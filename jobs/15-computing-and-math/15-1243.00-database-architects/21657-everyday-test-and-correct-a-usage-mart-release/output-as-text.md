# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_tables.sql

[Open the file](output/01_tables.sql) · SQL code, 6 KB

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

[Open the file](output/02_load.sql) · SQL code, 10 KB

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
-- 2026-09-15  R. Rodriguez  R4.2  D01  Clear fact_invoice before loading it.
-- 2026-09-15  R. Rodriguez  R4.2  D02  Unknown-meter test works with blank serials on file.
-- 2026-09-15  R. Rodriguez  R4.2  D03  Keep the latest loaded read, not the first.
-- 2026-09-15  R. Rodriguez  R4.2  D04  Rollover adds 10 to the power of the meter's dials.
-- 2026-09-15  R. Rodriguez  R4.2  D05  Install and removal reads added, new section 2c.
-- 2026-09-15  R. Rodriguez  R4.2  D06  CUFT converted at 7.48052, same as CF. A unit of
--                                        measure not in spec 3.5 now stops the build.
-- 2026-09-15  R. Rodriguez  R4.2  D07  Resident charged through the day before move_out.
-- 2026-09-15  R. Rodriguez  R4.2  D08  Days with no resident charged to the owner.
-- 2026-09-15  R. Rodriguez  R4.2  D09  Invoices with a blank status loaded as posted.
-- ============================================================================

BEGIN;

-- ---------------------------------------------------------------------------
-- 0. Clear down, children first
-- ---------------------------------------------------------------------------
DELETE FROM fact_invoice;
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
WHERE  NOT EXISTS (SELECT 1
                   FROM   stg.stg_meter m
                   WHERE  UPPER(TRIM(m.serial_no)) = UPPER(TRIM(r.serial_no)));

-- 2b. Rank the reads for each meter and date, latest loaded first. Rank 1 is kept.
CREATE TEMP TABLE tmp_read_ranked AS
SELECT r.read_id, r.serial_no, m.meter_key, r.read_date, r.read_value, r.read_type,
       ROW_NUMBER() OVER (PARTITION BY m.meter_key, r.read_date
                          ORDER BY r.loaded_ts DESC, r.read_id DESC) AS rn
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

-- 2c. Opening read of a meter installed, and closing read of a meter removed, after
--     the property's first period start. These two are not in stg_read.
INSERT INTO int_read (meter_key, read_date, read_value, read_type, read_src, read_id)
WITH opening AS (
    SELECT u.unit_key, MIN(b.start_date) AS first_date
    FROM   dim_unit u
    JOIN   dim_bill_period b ON b.property_key = u.property_key
    GROUP  BY u.unit_key
)
SELECT m.meter_key, m.install_date, m.install_read, 'A', 'INSTALL', NULL
FROM   dim_meter m
JOIN   opening o ON o.unit_key = m.unit_key
WHERE  m.install_date > o.first_date
UNION ALL
SELECT m.meter_key, m.remove_date, m.remove_read, 'A', 'REMOVE', NULL
FROM   dim_meter m
JOIN   opening o ON o.unit_key = m.unit_key
WHERE  m.remove_date > o.first_date;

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
                ELSE p.to_read - p.from_read               -- register rolled over:
                     + CAST('1' || SUBSTR('000000000000', 1, m.dials) AS INTEGER)
                                                           -- 1 and dials zeros = 10^dials
           END AS usage_native
    FROM   pairs p
    JOIN   dim_meter m ON m.meter_key = p.meter_key
    WHERE  p.from_date IS NOT NULL
)
SELECT x.meter_key,
       m.unit_key,
       b.bill_period_key,
       x.from_date,
       x.to_date,
       CAST(julianday(x.to_date) - julianday(x.from_date) AS INTEGER),
       x.usage_native,
       x.usage_native * m.multiplier
           * CASE m.uom                          -- no ELSE: usage_gal is NOT NULL, so a
                  WHEN 'GAL'  THEN 1             -- unit of measure that is not listed
                  WHEN 'CF'   THEN 7.48052       -- here stops the build
                  WHEN 'CUFT' THEN 7.48052
             END,
       CASE WHEN x.read_type = 'E' THEN 1 ELSE 0 END
FROM   used x
JOIN   dim_meter m       ON m.meter_key = x.meter_key
JOIN   dim_unit u        ON u.unit_key = m.unit_key
JOIN   dim_bill_period b ON b.property_key = u.property_key
                        AND x.from_date >= b.start_date
                        AND x.from_date <  b.end_date
ORDER  BY x.meter_key, x.from_date;

-- ---------------------------------------------------------------------------
-- 4. Daily usage, charged to whoever had the unit that day. No resident: the owner.
-- ---------------------------------------------------------------------------
INSERT INTO fact_usage_daily (meter_key, unit_key, date_key, bill_period_key,
                              occupancy_key, gal)
SELECT c.meter_key,
       c.unit_key,
       d.date_key,
       c.bill_period_key,
       COALESCE(o.occupancy_key, 0),
       c.usage_gal / c.days
FROM   fact_consumption c
JOIN   dim_date d       ON d.cal_date >= c.from_date
                       AND d.cal_date <  c.to_date
LEFT   JOIN dim_occupancy o
                        ON o.unit_key = c.unit_key
                       AND d.cal_date >= o.move_in
                       AND d.cal_date <  COALESCE(o.move_out, '9999-12-31');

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
WHERE  COALESCE(i.status, 'P') <> 'V'          -- blank means posted
ORDER  BY i.invoice_no;

COMMIT;
```

## 03\_views.sql

[Open the file](output/03_views.sql) · SQL code, 5 KB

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
```

## test\_log\_r42.xlsx

[Open the file](output/test_log_r42.xlsx) · Excel workbook, 14 KB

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
| Run date | 2026-09-15 |
| Run by | Ruth Rodriguez |
| Cases passed / failed | T01-T25: 10 passed / 15 failed. Added T26-T28: 0 passed / 3 failed |
| Cycle 2 (corrected scripts) |   |
| Run date | 2026-09-15 |
| Run by | Ruth Rodriguez |
| Cases passed / failed | T01-T25: 25 passed / 0 failed. Added T26-T28: 3 passed / 0 failed |
| Defects open | 0 of 11 |
| Ready to release (Y/N) | Y |

**Sheet: Cases**

| Case | Area | Spec | Check | Expected | Cycle 1 actual | Cycle 1 P/F | Defect no. | Cycle 2 actual | Cycle 2 P/F | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|
| T01 | Build | 1 | Build on an empty mart file | Finishes with no error in under 2 minutes | No error, under 1 second | P |   | No error, under 1 second | P |   |
| T02 | Build | 1 | Build a second time on the same mart file | Every table has the same row count as after the first build | fact\_invoice 1,955 after the first build, 3,910 after the second. The other 10 tables are unchanged | F | D01 | All 11 tables unchanged. fact\_invoice 2,023 both times | P | Row contents and all four views are the same too. A corrected build over the doubled cycle 1 file also matches a fresh build. |
| T03 | Build | 4, 6 | View column names and order against the spec and the script as received | No change | No change. Names and order agree with the spec in all 4 views | P |   | No change. All 4 views same names and order as received | P |   |
| T04 | Build |   | PRAGMA foreign\_key\_check | No rows | No rows | P |   | No rows | P |   |
| T05 | Dimensions | 2 | Rows in dim\_property, dim\_unit, dim\_bill\_period | 6, 250, 48 | 6, 250, 48 | P |   | 6, 250, 48 | P |   |
| T06 | Dimensions | 2 | Rows in dim\_meter | 328. The 3 meters on order are left out | 328 | P |   | 328 | P |   |
| T07 | Dimensions |   | dim\_date from 2025-12-01 to 2026-12-31 | 396 rows, no gaps | 396 rows, no gaps | P |   | 396 rows, no gaps | P |   |
| T08 | Reads | 3.1 | Reads rejected R01 | 17. P-1009 transmitters still polling after the contract ended, and one bench unit | 0 | F | D02 | 17: B20877142 8, B20877159 8, TEST0001 1 | P |   |
| T09 | Reads | 3.2 | Rows in stg\_read against int\_read (READ) plus etl\_reject | 2,934 on both sides, each read\_id once | 2,934 in stg\_read. 2,871 in int\_read + 46 in etl\_reject = 2,917. 17 read\_ids are in neither | F | D02 | 2,934 on both sides: 2,871 in int\_read + 63 in etl\_reject. Each read\_id once | P | The 17 missing in cycle 1 are the R01 reads of T08. |
| T10 | Usage | 3.4 | P-1040 unit 402, meter B20786043, 5-dial register rolled over, interval ending 2026-08-26 | 2,651 gal | 902,951 gal | F | D03, D04 | 2,651 gal | P | Two causes. Correcting only D04 gives 2,951; correcting only D03 gives 902,651. |
| T11 | Usage | 3.4 | P-1018 laundry, meter B20386360, 6-dial register with multiplier 10 rolled over, interval ending 2026-07-24 | 6,580 gal | 6,580 gal | P |   | 6,580 gal | P | Passed in cycle 1 because this register has 6 dials, the size the script assumed. |
| T12 | Usage | 3.4 | Rows in fact\_consumption with negative usage | None | None | P |   | None | P |   |
| T13 | Usage | 3.3 | P-1040 unit 214, meter changed 2026-08-11, period 2026-08 | B20593650: 889 gal to 8/11. B20298811: 1,013 gal from 8/11. Total 1,902 gal | No interval for either meter after 2026-07-27. Unit 214 has no usage in the period: 0 gal | F | D05 | B20593650: 889 gal to 8/11. B20298811: 1,013 gal from 8/11. Total 1,902 gal | P |   |
| T14 | Daily | 3.6 | Daily gallons against interval gallons, every meter | Equal for all meters, within 0.01 gal | 97 of 328 meters differ: 29 high, 68 low. Daily 18,488,981.1 gal, interval 20,511,568.0 gal | F | D07, D08 | All 328 equal. Daily and interval both 4,863,926.6 gal | P | 12 common-area meters had no daily rows at all in cycle 1. Both cycle 1 totals are also inflated by D03 and D04. |
| T15 | Daily | 3.6 | Same meter and date more than once in fact\_usage\_daily | None | 29 meter-dates, each twice | F | D07 | None | P |   |
| T16 | Daily | 3.8 | P-1018 unit 207, move-out and move-in both 2026-08-08, period 2026-08 | R-205648: 15 days, 987.10 gal; R-205652: 16 days, 1,052.90 gal | R-205648: 16 days, 1,052.90 gal; R-205652: 16 days, 1,052.90 gal | F | D07 | R-205648: 15 days, 987.10 gal; R-205652: 16 days, 1,052.90 gal | P |   |
| T17 | Daily | 3.8 | P-1040 unit 305, moved out 2026-07-31, empty after that, period 2026-08 | R-205656: 4 days, 24.93 gal; OWNER: 26 days, 162.07 gal | R-205656: 5 days, 31.17 gal; no OWNER row | F | D07, D08 | R-205656: 4 days, 24.93 gal; OWNER: 26 days, 162.07 gal | P |   |
| T18 | Invoices | 3.9 | invoice\_count in v\_property\_month against the register, all 48 rows | All equal. 2026-08: P-1018 48, P-1027 35, P-1040 62, P-1052 29, P-1063 42, P-1071 24. Year to date 1,988 | 0 of 48 equal, each 1 or 2 low. 2026-08: P-1018 46, P-1027 34, P-1040 60, P-1052 28, P-1063 41, P-1071 23. Year to date 1,920 | F | D09 | All 48 equal. 2026-08: P-1018 48, P-1027 35, P-1040 62, P-1052 29, P-1063 42, P-1071 24. Year to date 1,988 | P |   |
| T19 | Invoices | 3.9 | Voided invoices in fact\_invoice | None of the 48 | None of the 48 | P |   | None of the 48 | P |   |
| T20 | Invoices | 3.9 | Credit memos in fact\_invoice | 35, all negative | 35, all negative, -\$487.63 | P |   | 35, all negative, -\$487.63 | P |   |
| T21 | Invoices | 3.9 | net\_billed in v\_property\_month against the register, all 48 rows | All equal to the cent. Year to date \$163,160.94 | 0 of 48 equal, all low. Year to date \$156,957.69, short \$6,203.25 | F | D09 | All 48 equal to the cent. Year to date \$163,160.94 | P |   |
| T22 | Views | 4 | resident\_gal and owner\_gal in v\_property\_month against the register, all 48 rows | All within 1.0 gal | 0 of 48 rows within 1.0 on both. resident\_gal out on 41, worst P-1063 2026-04 by +7,448,873.3. owner\_gal is 0.0 on all 48 | F | D03, D04, D05, D06, D07, D08 | All 48 within 1.0. Largest difference 0.1 gal on either column | P |   |
| T23 | Views | 4 | P-1027, 2026-08: occupied\_unit\_days and gal\_per\_occ\_unit\_day | 1,018 and 80.8 | 2,038 and 40.2 | F | D03, D07, D10 | 1,018 and 80.8 | P | D10 is the doubling. D07 adds 1 unit-day. With D03 left uncorrected the average is 80.5. |
| T24 | Views | 4 | P-1018, 2026-08: est\_read\_pct | 6.0  (3 of 50 intervals) | 0.0  (3 of 50 intervals) | F | D11 | 6.0  (3 of 50 intervals) | P | The marking was right; only the percentage was wrong. |
| T25 | Views | 4 | v\_tieout, all 48 rows | resident\_diff and owner\_diff within 1.0 gal on every row | 0 of 48 rows pass. resident\_diff out on 48, worst 7,450,002.9; owner\_diff out on 45, worst -20,033.8 | F | D03, D04, D05, D06, D07, D08, D09 | All 48 within 1.0. Largest difference 0.1 gal on either column | P | D09 counts here too: the missing invoices lowered the billed side. |
| T26 | Reads | 3.2 | Meter-dates with more than one read: is the read in int\_read the one with the latest loaded\_ts | All 46. Example: meter N5509625, 2026-06-27, 170,554 loaded 6/27 and 177,554 loaded 6/30: keep 177,554 | 0 of 46. 20 of them hold a different value from the latest read. N5509625: 170,554 | F | D03 | All 46. N5509625: 177,554 | P | Added. T09 counts the reads but does not check which one was kept. |
| T27 | Usage | 3.5 | Gallons per register unit on the 14 CUFT meters. Example: P-1063 unit 114, meter B20784348, 252 CF, interval ending 2026-08-22 | 7.48052 on every interval. B20784348: 1,885.09 gal, as invoiced | 1.0 on all 112 intervals. B20784348: 252.00 gal | F | D06 | 7.48052 on all 112 intervals. B20784348: 1,885.09 gal | P | Added. No case looked at a CUFT meter. On a staging copy with one uom set to M3, the corrected build stops and the old mart is left as it was. |
| T28 | Views | 3.8, 4 | v\_vacant\_usage: rows and total vacant\_days, all properties and periods; P-1040 unit 305, 2026-08 | 103 rows, 2,136 days, counted from stg\_lease and stg\_bill\_period. Unit 305: 26 days, 162.1 gal, 6.2 a day | View is empty, 0 rows | F | D07, D08 | 103 rows, 2,136 days. Unit 305: 26 days, 162.1 gal, 6.2 a day | P | Added. No case looked at this view. With D07 left uncorrected it gives 101 rows and 2,092 days. |

**Sheet: Defects**

| Defect no. | Found by case | Script | Object or section | What was wrong | Effect on the mart | Correction made | Retest case(s) | Status |
|---|---|---|---|---|---|---|---|---|
| D01 | T02 | 02\_load.sql | Section 0, clear-down, lines 20-29 | Section 0 empties every table before the reload except fact\_invoice. | Each rebuild on the same file adds all the invoices again. After a second build, invoice\_count and net\_billed are double. | Added DELETE FROM fact\_invoice to the clear-down. | T02, T18, T21 | Closed |
| D02 | T08, T09 | 02\_load.sql | Section 2a, R01 rejects, line 93 | The test was "serial NOT IN the list of meter serials". The 3 meters on order have no serial, and SQL never answers yes to NOT IN when the list contains a blank, so no read was ever rejected. | 17 reads from meters not on file disappeared: not in int\_read and not in etl\_reject. No gallons affected. | Replaced with NOT EXISTS, which looks for a matching meter and is not upset by blanks. | T08, T09 | Closed |
| D03 | T10, T22, T23, T25, T26 | 02\_load.sql | Section 2b, read ranking, line 99 | When a meter had more than one read for a date, they were ranked oldest first, so the original was kept and the correction rejected. | 46 meter-dates kept the superseded read. The value was wrong on 20, and gallons were out on 21 of the 48 property-periods. Where the wrong read made the register appear to go backward, it was also taken as a rollover: N5509625 shows 997,345 gal for 2026-06 instead of 4,345. | Ranked by loaded\_ts, latest first. | T09, T10, T22, T23, T25, T26 | Closed |
| D04 | T10, T22, T25 | 02\_load.sql | Section 3, usage between reads, line 134 | A rollover always added 1,000,000, which is right only for a 6-dial register. A 5-dial register rolls over at 100,000. | 900,000 gal too much on each of 6 rollovers, all at P-1040: 5,400,000 gal across periods 2026-01, 03, 04, 07 and 08. | Adds 10 to the power of the meter's own dials. Written without the POWER function, which the portal server does not have. | T10, T11, T12, T22, T25 | Closed |
| D05 | T13, T22, T25 | 02\_load.sql | Section 2, after 2b, line 113 (step missing) | The install read and removal read of a changed meter were never put into int\_read. They are on the meter record, not in stg\_read. | For all 9 changeouts, usage from the last read to the removal and from the install to the next read was missing: 18 intervals, 19,217 gal, in 8 property-periods. | Added section 2c, which loads both reads for meters installed or removed after the property's first start\_date. | T13, T22, T25 | Closed |
| D06 | T22, T25, T27 | 02\_load.sql | Section 3, gallons, line 146 | Only CF was converted. Every other unit of measure was taken as gallons, including CUFT, the older name for cubic feet. | 14 CUFT meters, P-1063 units 101 to 114, showed cubic feet as gallons in all 8 periods: 218,186 gal too low. | CUFT converts at 7.48052, the same as CF. The "anything else is gallons" fallback is gone: a uom not in spec 3.5 now stops the build. | T22, T25, T27 | Closed |
| D07 | T14, T15, T16, T17, T22, T23, T25, T28 | 02\_load.sql | Section 4, dim\_occupancy join, line 171 | The resident was charged through the move-out day. Spec 3.8 stops at the day before. | Where the next resident moved in the same day, that day was charged to both: 29 meter-days, 1,810 gal counted twice. Where nobody did, 44 owner days (2,176 gal) went to the resident who left. | The day must now be before move\_out, not on or before it. | T14, T15, T16, T17, T22, T23, T25, T28 | Closed |
| D08 | T14, T17, T22, T25, T28 | 02\_load.sql | Section 4, dim\_occupancy join, lines 165 and 170 | A day was loaded only if a resident was found for it. Vacant days and common-area meters have none, so they were dropped instead of going to the owner. | owner\_gal was 0 in all 48 property-periods; 416,784 gal missing. v\_vacant\_usage was empty, so field checks had no vacant units to look at. | Every day is now kept. Where there is no resident it is charged to occupancy\_key 0, the owner. | T14, T17, T22, T25, T28 | Closed |
| D09 | T18, T21, T25 | 02\_load.sql | Section 5, invoices, line 185 | The test for voids was "status is not V". SQL does not answer yes to that when status is blank, so hand-keyed invoices were left out along with the voids. | 68 posted invoices missing, \$6,203.25. Every property-period was low on invoice\_count and net\_billed, and on billed gallons in v\_tieout. | A blank status is read as P, posted, before the test. | T18, T19, T20, T21, T25 | Closed |
| D10 | T23 | 03\_views.sql | v\_property\_month, usage, line 40 | occupied\_unit\_days counted one for each meter on each day, not one for each unit. | Units with a cold and a hot meter counted twice: every apartment at P-1027 and P-1052. Their occupied\_unit\_days were double and gal\_per\_occ\_unit\_day half. | Counts each unit and date once. | T23 | Closed |
| D11 | T24 | 03\_views.sql | v\_property\_month, est, line 46 | Estimated intervals were divided by all intervals in whole numbers, so any fraction was cut to 0 before multiplying by 100. | est\_read\_pct was 0.0 on all 48 rows. | Multiplies by 100.0 first, so the division keeps its decimals. | T24 | Closed |
| Line numbers are those of the scripts as received. Amounts in the Effect column are for that defect alone, measured with the other ten corrected. |   |   |   |   |   |   |   |   |
