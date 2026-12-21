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
