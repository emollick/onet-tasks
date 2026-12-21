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
