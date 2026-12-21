# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_schema\_and\_seed\_r1.4.sql

[Open the file](inputs/01_schema_and_seed_r1.4.sql) · SQL code, 16 KB

```
-- =====================================================================
-- OPMPA Wholesale Billing Warehouse  (database: opdw)
-- Release 1.4        01_schema_and_seed_r1.4.sql
-- Target: PostgreSQL 16
-- Stonepost Data LLC   R. Chavez   2026-11-10
--
-- 1.0  2026-04-20  RC  initial build
-- 1.2  2026-07-14  RC  dim_meter made type 2; work-order dates used
-- 1.3  2026-09-02  RC  ISS-04, ISS-07 interval labels
-- 1.4  2026-11-10  RC  ISS-09, ISS-11, ISS-12; issue step added
--
-- Run order: 01_schema_and_seed, 02_load_and_billing, then \copy of the
-- raw files (bottom of 02), then dw.sp_load_intervals / billing procs.
-- =====================================================================

CREATE SCHEMA raw;       -- files exactly as received
CREATE SCHEMA stg;       -- work area, rebuilt on every load
CREATE SCHEMA dw;        -- dimensions and facts
CREATE SCHEMA ref;       -- rates, calendars, overrides
CREATE SCHEMA billing;   -- determinants and invoices
CREATE SCHEMA dq;        -- gate results
CREATE SCHEMA rpt;       -- views for Finance and Participants

-- ---------------------------------------------------------------------
-- RAW
-- ---------------------------------------------------------------------
CREATE TABLE raw.mv90_interval (
    raw_id       bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    meter_no     varchar(10)   NOT NULL,
    read_end     timestamp     NOT NULL,   -- label as printed by MV-90
    season       char(1)       NOT NULL,   -- D / S as printed by MV-90
    kwh_reg      numeric(12,5) NOT NULL,   -- secondary kWh, before multiplier
    qual         char(1)       NOT NULL,   -- A actual, E estimated
    rev          smallint      NOT NULL,
    received_at  timestamp     NOT NULL
);
CREATE INDEX ix_mv90_meter_end ON raw.mv90_interval (meter_no, read_end);

CREATE TABLE raw.gen_log (
    gen_id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    log_ts           timestamp    NOT NULL,
    plant            varchar(30)  NOT NULL,
    participant_code char(3)      NOT NULL,
    dispatch_code    char(1)      NOT NULL,  -- A Agency dispatch, P Participant's own run
    mwh              numeric(9,3) NOT NULL
);

-- ---------------------------------------------------------------------
-- STAGE
-- ---------------------------------------------------------------------
CREATE TABLE stg.interval_clean (
    meter_no             varchar(10)   NOT NULL,
    interval_start_local timestamp     NOT NULL,
    season               char(1)       NOT NULL,
    kwh_reg              numeric(12,5) NOT NULL,
    qual                 char(1)       NOT NULL,
    rev                  smallint      NOT NULL,
    received_at          timestamp     NOT NULL
);

-- ---------------------------------------------------------------------
-- REFERENCE
-- ---------------------------------------------------------------------
CREATE TABLE ref.rate (
    rate_code   varchar(20)   NOT NULL,
    valid_from  date          NOT NULL,
    valid_to    date          NOT NULL,      -- exclusive
    rate_value  numeric(12,6) NOT NULL,
    PRIMARY KEY (rate_code, valid_from)
);
INSERT INTO ref.rate VALUES
 ('DEMAND_KW',      '2026-01-01', '2027-01-01', 11.850000),
 ('ENERGY_ON_KWH',  '2026-01-01', '2027-01-01',  0.043800),
 ('ENERGY_OFF_KWH', '2026-01-01', '2027-01-01',  0.029100),
 ('RATCHET_PCT',    '2026-01-01', '2027-01-01',  0.600000),
 ('LOSS_COMP_LOW',  '2026-01-01', '2027-01-01',  1.014200);

CREATE TABLE ref.transmission_invoice (
    bill_month  date          PRIMARY KEY,
    amount      numeric(14,2) NOT NULL,
    source_doc  varchar(40)   NOT NULL
);
INSERT INTO ref.transmission_invoice VALUES
 ('2026-08-01', 431906.52, 'SPP TRN-2026-08 final'),
 ('2026-09-01', 420377.18, 'SPP TRN-2026-09 final'),
 ('2026-10-01', 412318.77, 'SPP TRN-2026-10 final');

CREATE TABLE ref.holiday (
    holiday_date date        PRIMARY KEY,
    holiday_name varchar(40) NOT NULL
);
INSERT INTO ref.holiday VALUES
 ('2026-01-01', 'New Year''s Day'),
 ('2026-01-19', 'Martin Luther King Jr. Day'),
 ('2026-02-16', 'Washington''s Birthday'),
 ('2026-05-25', 'Memorial Day'),
 ('2026-06-19', 'Juneteenth'),
 ('2026-07-03', 'Independence Day (observed)'),
 ('2026-09-07', 'Labor Day'),
 ('2026-10-12', 'Columbus Day'),
 ('2026-11-11', 'Veterans Day'),
 ('2026-11-26', 'Thanksgiving Day'),
 ('2026-12-25', 'Christmas Day'),
 ('2027-01-01', 'New Year''s Day'),
 ('2027-01-18', 'Martin Luther King Jr. Day'),
 ('2027-02-15', 'Washington''s Birthday'),
 ('2027-05-31', 'Memorial Day'),
 ('2027-06-18', 'Juneteenth (observed)'),
 ('2027-07-05', 'Independence Day (observed)'),
 ('2027-09-06', 'Labor Day'),
 ('2027-10-11', 'Columbus Day'),
 ('2027-11-11', 'Veterans Day'),
 ('2027-11-25', 'Thanksgiving Day'),
 ('2027-12-24', 'Christmas Day (observed)');

CREATE TABLE ref.multiplier_override (
    meter_no    varchar(10)  NOT NULL,
    valid_from  timestamp    NOT NULL,
    valid_to    timestamp    NOT NULL,       -- exclusive
    multiplier  numeric(12,4) NOT NULL,
    reason      varchar(120) NOT NULL,
    PRIMARY KEY (meter_no, valid_from)
);
INSERT INTO ref.multiplier_override VALUES
 ('OP-0521', '2026-10-01 00:00', '9999-12-31 00:00', 6000.0000,
  'ISS-11 hold at settled multiplier, October variance to Settlements workbook');

-- ---------------------------------------------------------------------
-- DIMENSIONS
-- ---------------------------------------------------------------------
CREATE TABLE dw.dim_participant (
    participant_key   integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    participant_code  char(3)     NOT NULL UNIQUE,
    participant_name  varchar(40) NOT NULL
);
INSERT INTO dw.dim_participant (participant_code, participant_name) VALUES
 ('BUR','City of Burdell'),
 ('CDN','City of Carden'),
 ('CTC','City of Cottonwood Crossing'),
 ('FTA','City of Fort Ames'),
 ('HAL','City of Halstrom'),
 ('LYN','City of Lyndale'),
 ('NEO','City of Neosho Bend'),
 ('QUL','City of Quillan'),
 ('WKF','City of Wakeford');

CREATE TABLE dw.dim_date (
    date_key    integer  PRIMARY KEY,         -- yyyymmdd
    cal_date    date     NOT NULL UNIQUE,
    bill_month  date     NOT NULL,
    iso_dow     smallint NOT NULL,            -- 1 Monday .. 7 Sunday
    is_holiday  boolean  NOT NULL
);
INSERT INTO dw.dim_date
SELECT to_char(d, 'YYYYMMDD')::integer,
       d::date,
       date_trunc('month', d)::date,
       extract(isodow FROM d)::smallint,
       EXISTS (SELECT 1 FROM ref.holiday h WHERE h.holiday_date = d::date)
FROM   generate_series(timestamp '2026-01-01', timestamp '2027-12-31', interval '1 day') AS d;

CREATE TABLE dw.dim_hour (
    hour_key       smallint PRIMARY KEY,      -- hour beginning, 0..23
    hour_ending    smallint NOT NULL,         -- 1..24
    is_onpeak_hour boolean  NOT NULL          -- HE 0700 through HE 2200
);
INSERT INTO dw.dim_hour
SELECT h, h + 1, (h + 1) BETWEEN 7 AND 22
FROM   generate_series(0, 23) AS h;

-- Type 2. One row per meter per period in which nothing about it changed.
-- eff_from / eff_to are the field times on the meter shop work order,
-- local, half-open:  eff_from <= t < eff_to
CREATE TABLE dw.dim_meter (
    meter_key         integer PRIMARY KEY,
    meter_no          varchar(10),
    participant_code  char(3) REFERENCES dw.dim_participant (participant_code),
    delivery_point    varchar(40)   NOT NULL,
    metered_side      char(1)       NOT NULL,   -- H high side, L low side
    ct_ratio          varchar(10),
    pt_ratio          varchar(12),
    multiplier        numeric(12,4) NOT NULL,
    eff_from          timestamp     NOT NULL,
    eff_to            timestamp     NOT NULL,
    work_order        varchar(12)
);
INSERT INTO dw.dim_meter VALUES
 (-1,  NULL,      NULL,  'Unknown delivery point',  'H', NULL,     NULL,          1, '1900-01-01 00:00', '9999-12-31 00:00', NULL),
 (101,'OP-0111', 'WKF', 'Wakeford East 34.5',       'H', '600:5',  '34500:115', 36000, '2017-03-21 13:00', '9999-12-31 00:00', 'WO-17-0088'),
 (102,'OP-0112', 'WKF', 'Wakeford West 34.5',       'H', '400:5',  '34500:115', 24000, '2017-03-22 10:30', '9999-12-31 00:00', 'WO-17-0089'),
 (103,'OP-0211', 'HAL', 'Halstrom North 34.5',      'H', '400:5',  '34500:115', 24000, '2018-05-08 09:45', '9999-12-31 00:00', 'WO-18-0140'),
 (104,'OP-0212', 'HAL', 'Halstrom Plant Bus 12.47', 'H', '800:5',  '7200:120',   9600, '2018-05-08 14:15', '9999-12-31 00:00', 'WO-18-0141'),
 (105,'OP-0311', 'FTA', 'Fort Ames Main 34.5',      'H', '400:5',  '34500:115', 24000, '2016-11-02 11:00', '9999-12-31 00:00', 'WO-16-0233'),
 (106,'OP-0411', 'LYN', 'Lyndale Sub 1 34.5',       'H', '400:5',  '34500:115', 24000, '2019-06-18 08:30', '9999-12-31 00:00', 'WO-19-0121'),
 (107,'OP-0521', 'NEO', 'Neosho Bend Main 12.47',   'H', '500:5',  '7200:120',   6000, '2015-09-15 10:00', '2026-10-05 10:15', 'WO-15-0192'),
 (108,'OP-0521', 'NEO', 'Neosho Bend Main 12.47',   'H', '600:5',  '7200:120',   7200, '2026-10-05 10:15', '9999-12-31 00:00', 'WO-26-0317'),
 (109,'OP-0611', 'CDN', 'Carden North 12.47',       'L', '600:5',  '7200:120',   7200, '2014-04-09 15:30', '9999-12-31 00:00', 'WO-14-0064'),
 (110,'OP-0711', 'BUR', 'Burdell Sub 12.47',        'L', '800:5',  '7200:120',   9600, '2020-02-26 09:00', '9999-12-31 00:00', 'WO-20-0031'),
 (111,'OP-0811', 'QUL', 'Quillan Sub 12.47',        'L', '600:5',  '7200:120',   7200, '2019-10-01 13:45', '9999-12-31 00:00', 'WO-19-0208'),
 (112,'OP-0911', 'CTC', 'Cottonwood Crossing A 12.47','H','800:5', '7200:120',   9600, '2021-03-30 10:15', '9999-12-31 00:00', 'WO-21-0077'),
 (113,'OP-0912', 'CTC', 'Cottonwood Crossing B 12.47','H','600:5', '7200:120',   7200, '2021-03-30 14:30', '9999-12-31 00:00', 'WO-21-0078');
CREATE INDEX ix_dim_meter_no ON dw.dim_meter (meter_no, eff_from);

-- ---------------------------------------------------------------------
-- FACT
-- Grain: one row per meter per 15-minute interval.
-- ---------------------------------------------------------------------
CREATE TABLE dw.fact_interval (
    meter_key            integer       NOT NULL REFERENCES dw.dim_meter (meter_key),
    date_key             integer       NOT NULL REFERENCES dw.dim_date (date_key),
    hour_key             smallint      NOT NULL REFERENCES dw.dim_hour (hour_key),
    interval_start_local timestamp     NOT NULL,
    interval_start_utc   timestamptz   NOT NULL,
    kwh_reg              numeric(12,5) NOT NULL,
    multiplier           numeric(12,4) NOT NULL,
    loss_factor          numeric(8,4)  NOT NULL,
    kwh_delivered        numeric       NOT NULL,   -- not rounded; see Design 5.3
    qual                 char(1)       NOT NULL,
    rev                  smallint      NOT NULL,
    loaded_at            timestamptz   NOT NULL DEFAULT now(),
    CONSTRAINT uq_fact_interval UNIQUE (meter_key, interval_start_local)
);
CREATE INDEX ix_fact_interval_date ON dw.fact_interval (date_key, hour_key);

-- ---------------------------------------------------------------------
-- DATA QUALITY
-- ---------------------------------------------------------------------
CREATE TABLE dq.quarantine_day (
    meter_no        varchar(10) NOT NULL,
    local_date      date        NOT NULL,
    interval_count  integer     NOT NULL,
    logged_at       timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (meter_no, local_date)
);

-- ---------------------------------------------------------------------
-- BILLING
-- ---------------------------------------------------------------------
CREATE TABLE billing.cp_history (
    participant_code char(3)       NOT NULL REFERENCES dw.dim_participant (participant_code),
    bill_month       date          NOT NULL,
    cp_kw            numeric(12,0) NOT NULL,    -- CP Demand as measured, before ratchet
    PRIMARY KEY (participant_code, bill_month)
);

CREATE TABLE billing.invoice (
    bill_month         date          NOT NULL,
    participant_code   char(3)       NOT NULL REFERENCES dw.dim_participant (participant_code),
    system_peak_hour   timestamp     NOT NULL,   -- hour beginning, local
    cp_kw              numeric(12,0) NOT NULL,
    ratchet_kw         numeric(12,0) NOT NULL,
    billing_demand_kw  numeric(12,0) NOT NULL,
    onpeak_kwh         numeric(14,0) NOT NULL,
    offpeak_kwh        numeric(14,0) NOT NULL,
    demand_charge      numeric(14,2) NOT NULL,
    energy_charge      numeric(14,2) NOT NULL,
    transmission_charge numeric(14,2) NOT NULL,
    total_charge       numeric(14,2) NOT NULL,
    built_at           timestamptz   NOT NULL DEFAULT now(),
    issued_on          date,
    PRIMARY KEY (bill_month, participant_code)
);

-- CP Demand carried over from the Settlements workbook (A. Dunn, 2026-10-12).
-- The billing procedure adds each month from October 2026 on.
INSERT INTO billing.cp_history (participant_code, bill_month, cp_kw) VALUES
 ('BUR','2025-09-01',11843),
 ('BUR','2025-10-01',9810),
 ('BUR','2025-11-01',6957),
 ('BUR','2025-12-01',8706),
 ('BUR','2026-01-01',8985),
 ('BUR','2026-02-01',8940),
 ('BUR','2026-03-01',7625),
 ('BUR','2026-04-01',7708),
 ('BUR','2026-05-01',9065),
 ('BUR','2026-06-01',12512),
 ('BUR','2026-07-01',13802),
 ('BUR','2026-08-01',13975),
 ('BUR','2026-09-01',11773),
 ('CDN','2025-09-01',12417),
 ('CDN','2025-10-01',9934),
 ('CDN','2025-11-01',7416),
 ('CDN','2025-12-01',9151),
 ('CDN','2026-01-01',9572),
 ('CDN','2026-02-01',9174),
 ('CDN','2026-03-01',8030),
 ('CDN','2026-04-01',7934),
 ('CDN','2026-05-01',9426),
 ('CDN','2026-06-01',13375),
 ('CDN','2026-07-01',14626),
 ('CDN','2026-08-01',14775),
 ('CDN','2026-09-01',12786),
 ('CTC','2025-09-01',15156),
 ('CTC','2025-10-01',12294),
 ('CTC','2025-11-01',8820),
 ('CTC','2025-12-01',10916),
 ('CTC','2026-01-01',11454),
 ('CTC','2026-02-01',11285),
 ('CTC','2026-03-01',9645),
 ('CTC','2026-04-01',9898),
 ('CTC','2026-05-01',11381),
 ('CTC','2026-06-01',20062),
 ('CTC','2026-07-01',22201),
 ('CTC','2026-08-01',22610),
 ('CTC','2026-09-01',15647),
 ('FTA','2025-09-01',17377),
 ('FTA','2025-10-01',13913),
 ('FTA','2025-11-01',10194),
 ('FTA','2025-12-01',12437),
 ('FTA','2026-01-01',12923),
 ('FTA','2026-02-01',12523),
 ('FTA','2026-03-01',10720),
 ('FTA','2026-04-01',10999),
 ('FTA','2026-05-01',13137),
 ('FTA','2026-06-01',17491),
 ('FTA','2026-07-01',19894),
 ('FTA','2026-08-01',20173),
 ('FTA','2026-09-01',17068),
 ('HAL','2025-09-01',27497),
 ('HAL','2025-10-01',22042),
 ('HAL','2025-11-01',16336),
 ('HAL','2025-12-01',19688),
 ('HAL','2026-01-01',21363),
 ('HAL','2026-02-01',20188),
 ('HAL','2026-03-01',17439),
 ('HAL','2026-04-01',17270),
 ('HAL','2026-05-01',20990),
 ('HAL','2026-06-01',28170),
 ('HAL','2026-07-01',31812),
 ('HAL','2026-08-01',32236),
 ('HAL','2026-09-01',27706),
 ('LYN','2025-09-01',16108),
 ('LYN','2025-10-01',16874),
 ('LYN','2025-11-01',5634),
 ('LYN','2025-12-01',5944),
 ('LYN','2026-01-01',6217),
 ('LYN','2026-02-01',6112),
 ('LYN','2026-03-01',5171),
 ('LYN','2026-04-01',5222),
 ('LYN','2026-05-01',6148),
 ('LYN','2026-06-01',8777),
 ('LYN','2026-07-01',9447),
 ('LYN','2026-08-01',9677),
 ('LYN','2026-09-01',8391),
 ('NEO','2025-09-01',7470),
 ('NEO','2025-10-01',6107),
 ('NEO','2025-11-01',4496),
 ('NEO','2025-12-01',5613),
 ('NEO','2026-01-01',5680),
 ('NEO','2026-02-01',5710),
 ('NEO','2026-03-01',4889),
 ('NEO','2026-04-01',4833),
 ('NEO','2026-05-01',5857),
 ('NEO','2026-06-01',8022),
 ('NEO','2026-07-01',8695),
 ('NEO','2026-08-01',8935),
 ('NEO','2026-09-01',7748),
 ('QUL','2025-09-01',9767),
 ('QUL','2025-10-01',8033),
 ('QUL','2025-11-01',5913),
 ('QUL','2025-12-01',7120),
 ('QUL','2026-01-01',7592),
 ('QUL','2026-02-01',7447),
 ('QUL','2026-03-01',6353),
 ('QUL','2026-04-01',6470),
 ('QUL','2026-05-01',7456),
 ('QUL','2026-06-01',10289),
 ('QUL','2026-07-01',11306),
 ('QUL','2026-08-01',11857),
 ('QUL','2026-09-01',9998),
 ('WKF','2025-09-01',39182),
 ('WKF','2025-10-01',31773),
 ('WKF','2025-11-01',22936),
 ('WKF','2025-12-01',28642),
 ('WKF','2026-01-01',30662),
 ('WKF','2026-02-01',29702),
 ('WKF','2026-03-01',24808),
 ('WKF','2026-04-01',24920),
 ('WKF','2026-05-01',29625),
 ('WKF','2026-06-01',41347),
 ('WKF','2026-07-01',45131),
 ('WKF','2026-08-01',46682),
 ('WKF','2026-09-01',40404);
```

## 02\_load\_and\_billing\_r1.4.sql

[Open the file](inputs/02_load_and_billing_r1.4.sql) · SQL code, 13 KB

```
-- =====================================================================
-- OPMPA Wholesale Billing Warehouse  (database: opdw)
-- Release 1.4        02_load_and_billing_r1.4.sql
-- Target: PostgreSQL 16
-- Stonepost Data LLC   R. Chavez   2026-11-10
-- =====================================================================

-- ---------------------------------------------------------------------
-- dw.sp_load_intervals
-- Loads local days p_from .. p_to (inclusive) from raw.mv90_interval.
-- Safe to re-run: the window is removed and loaded again.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE dw.sp_load_intervals(p_from date, p_to date)
LANGUAGE plpgsql
AS $$
BEGIN
    -- 1. Stage. MV-90 labels an interval by its END; the warehouse keys on
    --    its START, so take 15 minutes off (ISS-07). Highest revision wins.
    DELETE FROM stg.interval_clean;

    INSERT INTO stg.interval_clean
          (meter_no, interval_start_local, season, kwh_reg, qual, rev, received_at)
    SELECT DISTINCT ON (r.meter_no, r.read_end)
           r.meter_no,
           r.read_end - interval '15 minutes',
           r.season,
           r.kwh_reg,
           r.qual,
           r.rev,
           r.received_at
    FROM   raw.mv90_interval r
    WHERE  r.read_end - interval '15 minutes' >= p_from
    AND    r.read_end - interval '15 minutes' <  p_to + 1
    ORDER  BY r.meter_no, r.read_end, r.rev DESC, r.received_at DESC, r.raw_id DESC;

    -- 2. Gate. A meter-day must be complete before it can reach the fact.
    DELETE FROM dq.quarantine_day
    WHERE  local_date BETWEEN p_from AND p_to;

    INSERT INTO dq.quarantine_day (meter_no, local_date, interval_count)
    SELECT s.meter_no, s.interval_start_local::date, count(*)
    FROM   stg.interval_clean s
    GROUP  BY s.meter_no, s.interval_start_local::date
    HAVING count(*) <> 96;

    -- 3. Replace the window in the fact.
    DELETE FROM dw.fact_interval
    WHERE  interval_start_local >= p_from
    AND    interval_start_local <  p_to + 1;

    INSERT INTO dw.fact_interval
          (meter_key, date_key, hour_key, interval_start_local, interval_start_utc,
           kwh_reg, multiplier, loss_factor, kwh_delivered, qual, rev)
    SELECT m.meter_key,
           to_char(s.interval_start_local, 'YYYYMMDD')::integer,
           extract(hour FROM s.interval_start_local)::smallint,
           s.interval_start_local,
           s.interval_start_local AT TIME ZONE 'America/Chicago',
           s.kwh_reg,
           COALESCE(o.multiplier, m.multiplier),
           CASE m.metered_side WHEN 'L' THEN lc.rate_value ELSE 1 END,
           s.kwh_reg
             * COALESCE(o.multiplier, m.multiplier)
             * CASE m.metered_side WHEN 'L' THEN lc.rate_value ELSE 1 END,
           s.qual,
           s.rev
    FROM   stg.interval_clean s
    JOIN   dw.dim_meter m
           ON  m.meter_no = s.meter_no
           AND s.interval_start_local >= m.eff_from
           AND s.interval_start_local <  m.eff_to
    JOIN   ref.rate lc
           ON  lc.rate_code = 'LOSS_COMP_LOW'
           AND s.interval_start_local >= lc.valid_from
           AND s.interval_start_local <  lc.valid_to
    LEFT   JOIN ref.multiplier_override o
           ON  o.meter_no = s.meter_no
           AND s.interval_start_local >= o.valid_from
           AND s.interval_start_local <  o.valid_to
    WHERE  NOT EXISTS (SELECT 1
                       FROM   dq.quarantine_day q
                       WHERE  q.meter_no   = s.meter_no
                       AND    q.local_date = s.interval_start_local::date);
END;
$$;

-- ---------------------------------------------------------------------
-- Hourly load by Participant. kWh in a clock hour = average kW in it.
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW dw.v_load_hour AS
SELECT m.participant_code,
       date_trunc('hour', f.interval_start_local) AS hour_local,
       sum(f.kwh_delivered)                       AS load_kwh
FROM   dw.fact_interval f
JOIN   dw.dim_meter m ON m.meter_key = f.meter_key
GROUP  BY m.participant_code, date_trunc('hour', f.interval_start_local);

-- ---------------------------------------------------------------------
-- Participant Generation run on Agency dispatch, by hour.
-- The historian stamps each row with the hour beginning.
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW dw.v_dispatched_gen_hour AS
SELECT g.participant_code,
       date_trunc('hour', g.log_ts) AS hour_local,
       sum(g.mwh) * 1000            AS gen_kwh
FROM   raw.gen_log g
WHERE  g.dispatch_code = 'A'
GROUP  BY g.participant_code, date_trunc('hour', g.log_ts);

-- ---------------------------------------------------------------------
-- Adjusted Load by Participant and hour (ISS-09: dispatched output added)
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW billing.v_adjusted_hour AS
SELECT l.participant_code,
       l.hour_local,
       l.load_kwh,
       COALESCE(g.gen_kwh, 0)              AS gen_kwh,
       l.load_kwh + COALESCE(g.gen_kwh, 0) AS adjusted_kwh
FROM   dw.v_load_hour l
LEFT   JOIN dw.v_dispatched_gen_hour g
       ON  g.participant_code = l.participant_code
       AND g.hour_local       = l.hour_local;

-- ---------------------------------------------------------------------
-- System Peak Hour of a Billing Month. Earliest hour wins a tie.
-- ---------------------------------------------------------------------
CREATE OR REPLACE FUNCTION billing.fn_system_peak(p_month date)
RETURNS TABLE (hour_local timestamp, system_kw numeric)
LANGUAGE sql STABLE
AS $$
    SELECT l.hour_local, sum(l.load_kwh)
    FROM   dw.v_load_hour l
    WHERE  l.hour_local >= p_month
    AND    l.hour_local <  p_month + interval '1 month'
    GROUP  BY l.hour_local
    ORDER  BY sum(l.load_kwh) DESC, l.hour_local
    LIMIT  1;
$$;

-- ---------------------------------------------------------------------
-- billing.sp_build_invoices
-- Builds all Participants for one Billing Month.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE billing.sp_build_invoices(p_month date)
LANGUAGE plpgsql
AS $$
DECLARE
    v_peak      timestamp;
    v_dem       numeric;
    v_on        numeric;
    v_off       numeric;
    v_ratchet   numeric;
    v_trn       numeric;
    v_residual  numeric;
BEGIN
    SELECT hour_local INTO v_peak FROM billing.fn_system_peak(p_month);
    IF v_peak IS NULL THEN
        RAISE NOTICE 'No load for %, nothing built', p_month;
        RETURN;
    END IF;

    SELECT max(rate_value) FILTER (WHERE rate_code = 'DEMAND_KW'),
           max(rate_value) FILTER (WHERE rate_code = 'ENERGY_ON_KWH'),
           max(rate_value) FILTER (WHERE rate_code = 'ENERGY_OFF_KWH'),
           max(rate_value) FILTER (WHERE rate_code = 'RATCHET_PCT')
    INTO   v_dem, v_on, v_off, v_ratchet
    FROM   ref.rate
    WHERE  p_month >= valid_from AND p_month < valid_to;

    -- Zero until the SPP statement for the month is entered.
    SELECT COALESCE((SELECT amount FROM ref.transmission_invoice
                     WHERE bill_month = p_month), 0)
    INTO   v_trn;

    -- CP Demand of the month
    INSERT INTO billing.cp_history (participant_code, bill_month, cp_kw)
    SELECT a.participant_code, p_month, round(a.adjusted_kwh)
    FROM   billing.v_adjusted_hour a
    WHERE  a.hour_local = v_peak
    ON CONFLICT (participant_code, bill_month)
    DO UPDATE SET cp_kw = EXCLUDED.cp_kw;

    DELETE FROM billing.invoice WHERE bill_month = p_month;

    INSERT INTO billing.invoice
          (bill_month, participant_code, system_peak_hour, cp_kw, ratchet_kw,
           billing_demand_kw, onpeak_kwh, offpeak_kwh,
           demand_charge, energy_charge, transmission_charge, total_charge)
    WITH energy AS (
        SELECT a.participant_code,
               round(sum(a.adjusted_kwh) FILTER (WHERE h.is_onpeak_hour
                                                 AND   d.iso_dow <= 5
                                                 AND   NOT d.is_holiday)) AS on_kwh,
               round(sum(a.adjusted_kwh) FILTER (WHERE NOT (h.is_onpeak_hour
                                                 AND   d.iso_dow <= 5
                                                 AND   NOT d.is_holiday))) AS off_kwh
        FROM   billing.v_adjusted_hour a
        JOIN   dw.dim_date d ON d.cal_date = a.hour_local::date
        JOIN   dw.dim_hour h ON h.hour_key = extract(hour FROM a.hour_local)
        WHERE  d.bill_month = p_month
        GROUP  BY a.participant_code
    ),
    cp AS (
        SELECT c.participant_code, c.cp_kw,
               sum(c.cp_kw) OVER () AS total_cp_kw
        FROM   billing.cp_history c
        WHERE  c.bill_month = p_month
    ),
    -- 12-month ratchet
    ratchet AS (
        SELECT c.participant_code,
               round(v_ratchet * max(c.cp_kw)) AS ratchet_kw
        FROM   billing.cp_history c
        WHERE  c.bill_month >= p_month - interval '12 months'
        AND    c.bill_month <  p_month
        GROUP  BY c.participant_code
    )
    SELECT p_month,
           e.participant_code,
           v_peak,
           cp.cp_kw,
           r.ratchet_kw,
           greatest(cp.cp_kw, r.ratchet_kw),
           COALESCE(e.on_kwh, 0),
           COALESCE(e.off_kwh, 0),
           round(greatest(cp.cp_kw, r.ratchet_kw) * v_dem, 2),
           round(COALESCE(e.on_kwh, 0) * v_on, 2) + round(COALESCE(e.off_kwh, 0) * v_off, 2),
           round(v_trn * cp.cp_kw / cp.total_cp_kw, 2),
           0
    FROM   energy e
    JOIN   cp      ON cp.participant_code = e.participant_code
    JOIN   ratchet r ON r.participant_code = e.participant_code;

    -- Cents left over from the allocation go to the largest share (Sched. B 5.3)
    SELECT v_trn - sum(transmission_charge) INTO v_residual
    FROM   billing.invoice WHERE bill_month = p_month;

    UPDATE billing.invoice i
    SET    transmission_charge = i.transmission_charge + v_residual
    WHERE  i.bill_month = p_month
    AND    i.participant_code = (SELECT x.participant_code
                                 FROM   billing.invoice x
                                 WHERE  x.bill_month = p_month
                                 ORDER  BY x.cp_kw DESC, x.participant_code
                                 LIMIT  1);

    UPDATE billing.invoice
    SET    total_charge = demand_charge + energy_charge + transmission_charge
    WHERE  bill_month = p_month;
END;
$$;

-- ---------------------------------------------------------------------
-- billing.sp_issue_invoices: stamps the month once Finance has sent it.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE billing.sp_issue_invoices(p_month date, p_issued_on date)
LANGUAGE sql
AS $$
    UPDATE billing.invoice
    SET    issued_on = p_issued_on
    WHERE  bill_month = p_month;
$$;

-- ---------------------------------------------------------------------
-- billing.sp_nightly: scheduled 04:30 daily, after the MV-90 pull.
-- Reloads the prior and current month, then rebuilds both, so late
-- revisions are picked up without anyone having to ask for them.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE billing.sp_nightly(p_run_date date)
LANGUAGE plpgsql
AS $$
DECLARE
    v_this  date := date_trunc('month', p_run_date - 1)::date;
    v_prior date := (date_trunc('month', p_run_date - 1) - interval '1 month')::date;
BEGIN
    CALL dw.sp_load_intervals(v_prior, p_run_date - 1);
    CALL billing.sp_build_invoices(v_prior);
    CALL billing.sp_build_invoices(v_this);
END;
$$;

-- ---------------------------------------------------------------------
-- REPORTING
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW rpt.v_invoice_register AS
SELECT i.bill_month,
       p.participant_name,
       to_char(i.system_peak_hour, 'YYYY-MM-DD') AS peak_date,
       extract(hour FROM i.system_peak_hour)::integer + 1 AS peak_hour_ending,
       i.cp_kw, i.ratchet_kw, i.billing_demand_kw,
       i.onpeak_kwh, i.offpeak_kwh,
       i.demand_charge, i.energy_charge, i.transmission_charge, i.total_charge,
       i.issued_on
FROM   billing.invoice i
JOIN   dw.dim_participant p ON p.participant_code = i.participant_code;

CREATE OR REPLACE VIEW rpt.v_quarantine AS
SELECT q.meter_no, q.local_date, q.interval_count, q.logged_at
FROM   dq.quarantine_day q;

-- ---------------------------------------------------------------------
-- RAW FILE LOAD (psql)
-- \copy raw.mv90_interval (meter_no, read_end, season, kwh_reg, qual, rev, received_at) from 'mv90_intervals_2026-10-01_2026-11-01.csv' csv header
-- \copy raw.gen_log (log_ts, plant, participant_code, dispatch_code, mwh) from 'gen_log_2026-09-01_2026-11-01.csv' csv header
--
-- October trial run, 2026-11-12:
--   CALL dw.sp_load_intervals('2026-10-01', '2026-10-31');
--   CALL billing.sp_build_invoices('2026-10-01');
--   SELECT * FROM rpt.v_invoice_register WHERE bill_month = '2026-10-01';
-- ---------------------------------------------------------------------
```

## Design\_Document\_R1.4.docx

[Open the file](inputs/Design_Document_R1.4.docx) · Word document, 157 KB

Release 1.4  
Osage Plains Municipal Power Agency, Topeka, Kansas  
Prepared by Ryan Chavez, Stonepost Data LLC. Version 1.4, 10 November 2026

| **Version** | **Date**   | **Author** | **Change**                                                                     |
|-------------|------------|------------|--------------------------------------------------------------------------------|
| 1.0         | 2026-04-20 | R. Chavez  | First issue                                                                    |
| 1.2         | 2026-07-14 | R. Chavez  | Type 2 meter dimension, left-over cents rule                                   |
| 1.3         | 2026-09-02 | R. Chavez  | Interval labels, weekday rule, monthly rounding                                |
| 1.4         | 2026-11-10 | R. Chavez  | Adjusted Load view (ISS-09), multiplier override (ISS-11), issue step (ISS-12) |

#### 1. Purpose

The warehouse computes the monthly wholesale power invoice for the nine Participants of the Agency. It replaces the Settlements workbook, which takes one person about three days a month and cannot be audited without that person in the room. It also gives Finance and the Participants one place to look up interval load, billing determinants and past invoices.

The rules of billing are those of Schedule B of the Power Sales Contract. This document says how Release 1.4 carries them out. Where the two differ, Schedule B governs.

#### 2. Scope and sources

| **Source**              | **Content**                                 | **Frequency**                                          | **Lands in**             |
|-------------------------|---------------------------------------------|--------------------------------------------------------|--------------------------|
| MV-90                   | 15-minute register kWh for 13 meters        | Daily, about 04:00, with re-pulls as they come         | raw.mv90_interval        |
| Generation historian    | Hourly MWh by plant with dispatch code      | Daily                                                  | raw.gen_log              |
| Meter shop work orders  | Ratios, side of transformer, field times    | As posted to the meter master, keyed by release script | dw.dim_meter             |
| SPP statement           | Transmission amount for the month           | Monthly                                                | ref.transmission_invoice |
| Schedule B, Exhibit B-1 | Rates                                       | Yearly                                                 | ref.rate                 |
| Settlements workbook    | CP Demand, September 2025 to September 2026 | Once                                                   | billing.cp_history       |

Out of scope: accounts receivable, the capacity reserve report and retail billing at the cities.

#### 3. Schemas

| **Schema** | **Use**                                                       |
|------------|---------------------------------------------------------------|
| raw        | Files as received. Append only.                               |
| stg        | Work area for one load. Emptied at the start of the next.     |
| dw         | Dimensions, interval fact and hourly views.                   |
| ref        | Rates, holidays, SPP amounts, multiplier overrides.           |
| billing    | Adjusted Load, System Peak Hour, CP Demand history, invoices. |
| dq         | Meter-days held back by the gate.                             |
| rpt        | Views for Finance and, later, the Participant portal.         |

#### 4. Dimensional model

(picture)

Figure 1. Main tables and keys.

##### 4.1 fact_interval

Grain: one row per meter per 15-minute interval of elapsed time, 35,040 rows per meter in a common year. The unique key is meter_key with interval_start_local. The UTC start is stored next to the local start for exchange with SPP systems. No procedure in this release reads it.

kwh_delivered is register kWh times multiplier times loss factor. It is additive over time, meter and Participant. Hourly kWh equals average kW in the hour, so demand is read from the same column.

##### 4.2 dim_meter

Type 2. A new row starts at the field time on the work order, not the time the form was keyed. Periods are half-open, so an interval that begins at the moment of a change takes the new row. Key -1 is the customary unknown member. It carries no meter number.

##### 4.3 dim_date and dim_hour

dim_date holds one row per calendar day for 2026 and 2027 with billing month, ISO weekday and holiday flag. dim_hour holds 24 rows, one per clock hour. On-peak is the combination of the two: hour ending 7 through 22, Monday to Friday, not a holiday.

Holidays are loaded from the U.S. federal schedule, with observed dates where the holiday falls on a weekend. There are eleven in 2026.

#### 5. Load

##### 5.1 Window

dw.sp_load_intervals takes a first and last local day. It removes those days from the fact and loads them again from raw, so a re-run cannot double a row. The nightly job gives it the first day of the prior month through yesterday.

##### 5.2 Stage and gate

MV-90 labels an interval by its end. Stage subtracts 15 minutes to get the start. When the same meter and label occur more than once the highest revision is kept, then the latest received.

The gate counts the intervals of each meter and local day. A day that does not have 96 is written to dq.quarantine_day and none of it is loaded. This keeps part days out of billing until the data is complete. The list is reviewed by Settlements each morning.

##### 5.3 Multipliers, losses and rounding

The multiplier comes from the dim_meter row in force at the interval. If ref.multiplier_override has a row for the meter and time, that value is used in its place. The table was added in 1.4 so that a disputed multiplier can be held at the settled value without touching the dimension.

Low-side meters are multiplied by 1.0142. High-side meters are not. Nothing is rounded in the fact. Monthly kWh and CP Demand are rounded once, in the billing procedure.

#### 6. Time

Meters report Central Prevailing Time and Schedule B bills on it, so the warehouse works in local time from end to end. Conversion to UTC uses the America/Chicago zone of the database.

#### 7. Billing rules as built

| **Schedule B** | **Rule**          | **Where in the code**                             | **How it is done**                                                                            |
|----------------|-------------------|---------------------------------------------------|-----------------------------------------------------------------------------------------------|
| 1.5            | System Peak Hour  | billing.fn_system_peak                            | Hour with the highest sum of dw.v_load_hour over all Participants. Earlier hour on a tie.     |
| 2.4            | Dispatched output | dw.v_dispatched_gen_hour, billing.v_adjusted_hour | Rows with dispatch code A, joined to load on Participant and hour. Own runs (P) are left out. |
| 1.6            | CP Demand         | billing.sp_build_invoices                         | Adjusted Load of each Participant in the System Peak Hour. Written to billing.cp_history.     |
| 3.2            | Billing Demand    | billing.sp_build_invoices                         | Greater of CP Demand and 60% of the highest CP Demand in the ratchet window (12 months).      |
| 4              | Energy            | billing.sp_build_invoices                         | Adjusted Load split by the on-peak flag.                                                      |
| 5              | Transmission      | billing.sp_build_invoices                         | SPP amount times share of CP Demand, cents left over to the largest share.                    |
| 6              | Rounding          | billing.sp_build_invoices                         | Whole kW and kWh on the month, cents on each charge.                                          |

#### 8. Nightly job and rebuild

billing.sp_nightly runs at 04:30. It reloads the prior and the current month and rebuilds the invoices of both. Requirement R-19 asks that Finance always sees the latest data, so a revision received on the 20th is in last month's invoice on the 21st with no action by anyone.

billing.sp_issue_invoices stamps issued_on for a month when Finance has sent the invoices. CP Demand for the month is written to billing.cp_history on each build and is used by the ratchet in later months.

#### 9. Reporting

rpt.v_invoice_register is the layout agreed with Finance and is what the invoice print reads. rpt.v_quarantine feeds the morning check. Access is limited to the roles finance_read and settlements_read. The Participant portal is planned for Release 2.

#### 10. Cutover

| **Step**                                       | **Date**         | **Owner**      |
|------------------------------------------------|------------------|----------------|
| Release 1.4 on opdw-test, trial run of October | 12 November 2026 | Stonepost      |
| Acceptance by the Billing Representative       | 25 November 2026 | Participants   |
| Release 1.4 on opdw-prod, October loaded       | 30 November 2026 | Stonepost      |
| November invoices from the warehouse           | 7 December 2026  | Agency Finance |
| Settlements workbook archived                  | 31 December 2026 | Agency         |

#### 11. Data dictionary, billing.invoice

| **Column**                                        | **Type**      | **Meaning**                                 |
|---------------------------------------------------|---------------|---------------------------------------------|
| bill_month                                        | date          | First day of the Billing Month              |
| participant_code                                  | char(3)       | Participant                                 |
| system_peak_hour                                  | timestamp     | Start of the System Peak Hour, local        |
| cp_kw                                             | numeric(12,0) | CP Demand                                   |
| ratchet_kw                                        | numeric(12,0) | 60% of the highest CP Demand in the window  |
| billing_demand_kw                                 | numeric(12,0) | Greater of the two above                    |
| onpeak_kwh, offpeak_kwh                           | numeric(14,0) | Adjusted Load in the month                  |
| demand_charge, energy_charge, transmission_charge | numeric(14,2) | Charges                                     |
| total_charge                                      | numeric(14,2) | Sum of the three charges                    |
| built_at                                          | timestamptz   | Time of the last build                      |
| issued_on                                         | date          | Date the month was issued, null before that |

#### 12. Decisions on record

- D-04. Local time is the working time of the warehouse. A UTC-keyed fact was considered and dropped because every Schedule B rule is written in local time.

- D-07. Demand is read from hourly kWh. No separate demand fact.

- D-11. The gate works on whole days. A half-loaded day is harder to spot than a missing one.

- D-15. Overrides live in their own table with a reason, so that they can be listed.

- D-16. One invoice row per month and Participant. Earlier versions are not kept. The latest build is the invoice.

## Interface\_Notes\_MV90\_and\_Historian.pdf

[Open the file](inputs/Interface_Notes_MV90_and_Historian.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
OPMPA Meter Shop, Interface Notes, Rev. 4
Page 1
Interface Notes: MV-90 Export and Generation Historian
Osage Plains Municipal Power Agency, Meter Shop. D. Contreras. Rev. 4, June 22, 2026
1. MV-90 interval export
One CSV file a day, pulled at about 04:00 for the day before. Re-pulled days arrive as extra rows in a later
file. Nothing is ever deleted from an earlier file. One row per meter per fifteen-minute interval.
Column
Meaning
meter_no
Agency meter number, OP-nnnn. Stays with the Delivery Point when instrument transformers are
changed.
read_end
Clock time at the meter when the interval ended. The last interval of a day is therefore labelled 00:00 of
the next day.
season
D or S: daylight or standard time in force at the moment in read_end.
kwh_reg
Register kWh for the interval at the meter, secondary side. No ratios applied.
qual
A actual, E estimated by validation.
rev
1 on first receipt. Goes up by one when the interval is sent again. The highest number is the good one.
received_at
When the row reached the Agency, Central Prevailing Time.
Meters keep Central Prevailing Time and are set from the GPS clock at each substation. A meter energized
part way through a day reports from the moment it is energized.
Estimates. When a recorder cannot be read, validation fills the gap from the same weekday of the week
before, scaled to the trend, and marks the rows E. The actual data is sent as rev 2 when the recorder has been
downloaded by hand. That is usually within two weeks.
2. Generation historian
Hourly MWh by plant, exported from the plant SCADA historian. Rows are present only for hours in which
a unit ran.
Column
Meaning
log_ts
Start of the hour. The historian server is kept on Central Standard Time all year so that its archive has
no gap or repeat.
plant
Plant name.
participant_code
Three-letter code of the owner.
dispatch_code
A when the run was ordered by the Agency, P for the Participant's own run (monthly exercise,
emissions test, local outage).
mwh
Net output in the hour.
Plant output is behind the Delivery Point meter, so the MV-90 reading is already net of it, whoever ordered
the run.
3. Meter changes
The work order is the record of what was in the cabinet and when. Times on a work order are Central
Prevailing Time. The shop posts the change to the meter master by form MS-3. New Delivery Points go in
once the CIS account has been opened, so there can be a lag of some weeks.

--- page 2 of 2 ---
OPMPA Meter Shop, Interface Notes, Rev. 4
Page 2
4. Low-side meters
Burdell, Carden and Quillan take delivery through Agency-owned transformers and are metered on the
12.47 kV side. Neosho Bend, Cottonwood Crossing and the Halstrom plant bus are metered at 12.47 kV too,
but they own their transformers, the delivery voltage is 12.47 kV and the meter is on the high side of the
delivery transformer for contract purposes (code H). All other meters are at 34.5 kV.
5. Contacts
Meter data and work orders: Dennis Contreras, dcontreras@osageplainspower.org. Settlements: Amanda
Dunn, adunn@osageplainspower.org.
```

## Meter\_Shop\_Work\_Orders\_2026.xlsx

[Open the file](inputs/Meter_Shop_Work_Orders_2026.xlsx) · Excel workbook, 7 KB

**Sheet: Work orders Jul-Nov 2026**

| Meter Shop Work Orders, July to November 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Osage Plains Municipal Power Agency. Times are Central Prevailing Time. |   |   |   |   |   |   |   |   |   |
| Work order | Field date and time | Meter | Participant / Delivery Point | Work done | As found | As left | Verification | Tech | Meter master (form MS-3) |
| WO-26-0208 | 2026-07-14 09:20 | OP-0311 | Fort Ames / Main 34.5 | Annual test | CT 400:5, VT 34500:115, x24,000 | No change | Registration 99.97% | DC | n/a |
| WO-26-0221 | 2026-07-22 13:05 | OP-0811 | Quillan / Sub 12.47 (low side) | Annual test | CT 600:5, VT 7200:120, x7,200 | No change | Registration 100.04% | DC | n/a |
| WO-26-0239 | 2026-08-05 08:40 | OP-0112 | Wakeford / West 34.5 | Modem replaced | CT 400:5, VT 34500:115, x24,000 | No change | Dial-in test good | JR | n/a |
| WO-26-0247 | 2026-08-12 10:30 | OP-0521 | Neosho Bend / Main 12.47 | Thermal survey, August peak | CT 500:5, VT 7200:120, x6,000 | No change. CT secondary 4.2 A at peak, recommend next ratio up | IR photo on file | DC | n/a |
| WO-26-0262 | 2026-08-26 14:15 | OP-0912 | Cottonwood Crossing / B 12.47 | Annual test | CT 600:5, VT 7200:120, x7,200 | No change | Registration 99.99% | JR | n/a |
| WO-26-0281 | 2026-09-09 11:10 | OP-0212 | Halstrom / Plant Bus 12.47 | Test switch replaced | CT 800:5, VT 7200:120, x9,600 | No change | Load check within 0.1% | DC | n/a |
| WO-26-0298 | 2026-09-22 09:50 | OP-0711 | Burdell / Sub 12.47 (low side) | Annual test | CT 800:5, VT 7200:120, x9,600 | No change | Registration 100.01% | DC | n/a |
| WO-26-0317 | 2026-10-05 10:15 | OP-0521 | Neosho Bend / Main 12.47 | CTs replaced, all three phases. Hot change under bypass, meter kept running | CT 500:5, VT 7200:120, x6,000 | CT 600:5, VT 7200:120, x7,200. Nameplates photographed | Primary clamp 10:50: 4,206 kW. Meter secondary 0.585 kW x 7,200 = 4,212 kW | DC | Posted 2026-10-07 |
| WO-26-0321 | 2026-10-08 15:00 | OP-0411 | Lyndale / Sub 1 34.5 | Annual test | CT 400:5, VT 34500:115, x24,000 | No change. CTs now oversized since the packing plant closed 30 Oct 2025, leave for now | Registration 99.95% | JR | n/a |
| WO-26-0334 | 2026-10-19 11:00 | OP-0518 | Carden / South 12.47 (low side) | New Delivery Point energized. Takes about a third of Carden North | none | CT 400:5, VT 7200:120, x4,800. Meter on 12.47 kV side of Agency transformer | Primary clamp 11:40 within 0.3% of meter | DC | Waiting for CIS account |
| WO-26-0341 | 2026-10-26 10:20 | OP-0811 | Quillan / Sub 12.47 (low side) | Recorder memory fault 21 Oct 13:00 to 24 Oct 09:00. Recorder downloaded by hand, register agrees with stored intervals | CT 600:5, VT 7200:120, x7,200 | No change | Stored intervals sent to MV-90 for re-pull | DC | n/a |
| WO-26-0352 | 2026-11-04 09:30 | OP-0611 | Carden / North 12.47 (low side) | Annual test | CT 600:5, VT 7200:120, x7,200 | No change | Registration 100.02% | JR | n/a |

## Release\_1.4\_thread.eml

[Open the file](inputs/Release_1.4_thread.eml) · email, 3 KB

```
From: Roger Holmes <rholmes@osageplainspower.org>
To: Jason Stewart <jstewart@osageplainspower.org>, <>
Cc: Clyde Greene <cgreene@osageplainspower.org>, <>
Date: Tue, 17 Nov 2026 16:22:00 -0600
Subject: RE: RE: RE: Release 1.4 ready for acceptance

All,

Thanks. The folder goes to Teresa Bergstrom tomorrow. She has asked for the
review under 9.2 and wants to answer by Wednesday the 25th. If she accepts,
November is billed from the warehouse and goes out on December 7.

Amanda, please sit with Mary Monday to Wednesday next week in any case. I do
not want us with nobody who can open that workbook.

Roger


From: Amanda Dunn
Sent: Tuesday, November 17, 2026 2:51 PM
To: Roger Holmes; Jason Stewart; Ryan Chavez
Subject: RE: RE: Release 1.4 ready for acceptance

Roger,

Reminder that I am on leave from Monday, November 30 and back January 11. Mary
ran the workbook for April and May last year from my written steps and the
numbers were good. She would need the data files dropped in the right place
and somebody to check the inputs tab.

Amanda


From: Jason Stewart
Sent: Tuesday, November 17, 2026 11:08 AM
To: Roger Holmes
Cc: Ryan Chavez
Subject: RE: Release 1.4 ready for acceptance

Roger,

If the review turns anything up, we need it in writing. From written findings
we turn a patch in five working days, then two more for a fresh trial run and
the test sheet. We follow your office calendar.

Contract user accounts for Ryan and me on your domain run to March 31.

Jason Stewart
Stonepost Data LLC


From: Ryan Chavez
Sent: Friday, November 13, 2026 3:40 PM
To: Roger Holmes; Amanda Dunn
Cc: Jason Stewart; Dennis Contreras
Subject: Release 1.4 ready for acceptance

Roger, Amanda,

1.4 is on opdw-test. 37 of 37 tests pass. September agrees with the workbook
to the cent for all nine cities. October is 0.31% under in total, inside the
0.50% we agreed.

The last big one was Neosho Bend. On 1.3 the warehouse had their October kWh
16.6% over the workbook starting on the 5th. Amanda's figure is the one that
was invoiced, so I have held the multiplier at 6,000 and it now agrees to one
kWh. Amanda, you said your multiplier tab was last gone through in March. If
that ever changes, tell me and I will move the override.

Dispatched generation is in CP demand as of this release (ISS-09).

Ryan
```

## Schedule\_B\_Power\_Sales\_Contract.pdf

[Open the file](inputs/Schedule_B_Power_Sales_Contract.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
OPMPA Power Sales Contract, Schedule B (2026)
Page 1
OSAGE PLAINS MUNICIPAL POWER AGENCY
Power Sales Contract
SCHEDULE B: RATES, BILLING DETERMINANTS AND INVOICING
Effective January 1, 2026. Adopted by the Board of Directors October 15, 2025, Resolution 2025-31.
1. Definitions
1.1  Central Prevailing Time (CPT) is the legal clock time in Topeka, Kansas, on the day concerned. All
hours in this Schedule are CPT.
1.2  Interval is each fifteen minutes of elapsed time, the first beginning at midnight at the start of the Billing
Month. Hour is each sixty minutes of elapsed time made up of four consecutive Intervals beginning on
the hour. Hours are named by the time at which they end: Hour Ending 1700 runs from 4:00 p.m. to
5:00 p.m.
1.3  Billing Month is a calendar month, midnight to midnight CPT.
1.4  Adjusted Load of a Participant is its metered load after every adjustment in Section 2.
1.5  System Peak Hour is the Hour of the Billing Month in which the sum of the Adjusted Loads of all
Participants is greatest. If two Hours are equal, the earlier governs.
1.6  CP Demand of a Participant is its Adjusted Load in the System Peak Hour, in kW averaged over the
Hour.
1.7  Business Day is a day other than a Saturday, a Sunday or a day on which the Agency office is closed.
The office is closed on Thanksgiving Day and the Friday after it, on Christmas Day and on New Year's
Day.
2. Metering and adjustments
2.1  Load is metered at each Delivery Point in fifteen-minute Intervals. Register readings are multiplied by
the product of the current-transformer and voltage-transformer ratios actually in service at the Delivery
Point at the time of the Interval.
2.2  A Participant's load is the sum of the loads at all of its Delivery Points, each from the moment it is
energized.
2.3  Where the meter is on the low-voltage side of the delivery transformer, the metered quantity is
multiplied by 1.0142 to bring it to delivery voltage. Where the meter is on the high-voltage side no
adjustment is made.
2.4  Output of Participant Generation that runs on the Agency's dispatch is added to the Participant's metered
load in the Hour in which it was generated. The addition is made for every purpose of this Schedule.
Output from a Participant's own runs, including exercise and test runs, is not added.
3. Demand charge
3.1  The demand charge is the Demand Rate multiplied by the Participant's Billing Demand.
3.2  Billing Demand is the greater of (a) the Participant's CP Demand in the Billing Month and (b) sixty
percent (60%) of the Participant's highest CP Demand in the eleven Billing Months next preceding.

--- page 2 of 3 ---
OPMPA Power Sales Contract, Schedule B (2026)
Page 2
4. Energy charge
4.1  The energy charge is the On-Peak Energy Rate multiplied by On-Peak kWh plus the Off-Peak Energy
Rate multiplied by Off-Peak kWh, both measured on Adjusted Load.
4.2  On-Peak Hours are Hours Ending 0700 through 2200, Monday through Friday, excluding NERC
holidays. All other Hours are Off-Peak.
5. Transmission charge
5.1  The Agency passes through, without mark-up, the amount invoiced to it by Southwest Power Pool for
network transmission service for the Billing Month.
5.2  The amount is divided among Participants in proportion to CP Demand. The ratchet in 3.2(b) is not used
for this purpose.
5.3  Each share is rounded to the cent. Any cents left over are added to, or taken from, the share of the
Participant with the largest CP Demand.
6. Rounding
6.1  CP Demand, the ratchet amount and each Participant's monthly On-Peak and Off-Peak kWh are
rounded to the whole unit, once, after all adjustments. Nothing is rounded before that. Each charge is
rounded to the cent.
7. Invoices
7.1  An invoice is computed from the data in the Agency's hands at 5:00 p.m. on the third Business Day after
the end of the Billing Month (the Cut-off) and is issued by the fifth Business Day.
7.2  An issued invoice is final as to form. It is not withdrawn, recomputed or reissued.
7.3  Where meter data received after the Cut-off changes a quantity already invoiced, the difference in
charges is carried to the next invoice as a separate line headed "Prior-period adjustment", identifying
the month, the Delivery Point and the quantity.
7.4  A billing error, whoever made it, found within twelve months of the invoice is corrected in the same
way for every Participant whose charges it affected. No interest runs on the correction.
7.5  If an invoice cannot be computed by the date in 7.1 the Agency may issue an estimated invoice on the
preceding month's determinants, marked as such, and settle the difference on the next invoice.
8. Records
8.1  The Agency keeps each invoice as issued, with the determinants and meter data it was computed from,
so that it can be reproduced to the cent for seven years.
9. Change of billing method
9.1  Invoices are computed by the method in use on the effective date of this Schedule (the Settlements
workbook) until the Participants accept another.
9.2  Acceptance is in writing by the Participants' Billing Representative. The Representative may have the
proposed method reviewed by Agency staff who took no part in building it, and receives the review
directly.

--- page 3 of 3 ---
OPMPA Power Sales Contract, Schedule B (2026)
Page 3
9.3  A new method applies from the first Billing Month that begins after the date of acceptance.
Exhibit B-1. Rates for calendar 2026
Item
Rate
Unit
Demand Rate
$11.85
per kW of Billing Demand per month
On-Peak Energy Rate
$0.0438
per kWh
Off-Peak Energy Rate
$0.0291
per kWh
Transmission
pass-through
Section 5
Exhibit B-2. Delivery Points with Participant Generation
Participant
Plant
Nameplate (MW)
Dispatch
Halstrom
Halstrom Municipal Plant, units 3 and 4
5.6
Agency or Participant
Fort Ames
Fort Ames Peaking Units 1 and 2
3.2
Agency or Participant
Participants' Billing Representative for 2026: Teresa Bergstrom, Finance Director, City of Wakeford.
Alternate: Mason Papadakis, City of Halstrom. Chair, Rates Committee: Clyde Greene.
```

## Test\_Plan\_and\_Results\_R1.4.xlsx

[Open the file](inputs/Test_Plan_and_Results_R1.4.xlsx) · Excel workbook, 15 KB

**Sheet: Plan**

| Test Plan and Results, Release 1.4 |   |
|---|---|
| Stonepost Data LLC for Osage Plains Municipal Power Agency |   |
| Item | Entry |
| System | OPMPA Wholesale Billing Warehouse (opdw), Release 1.4 |
| Prepared by | Ryan Chavez, Stonepost Data LLC |
| Approved by | Jason Stewart, Stonepost Data LLC, 13 November 2026 |
| Purpose | Show that Release 1.4 computes wholesale invoices under Schedule B of the Power Sales Contract and may replace the Settlements workbook. |
| Data used | MV-90 export 1 October to 1 November 2026 with re-pulls to 9 November; generation log 1 September to 1 November; CP Demand history from the Settlements workbook; September 2026 MV-90 export (held on opdw-test). |
| Environment | PostgreSQL 16.4 on opdw-test, empty database built from the two release scripts. |
| Exit rule | All tests pass, no open issue above Low, September parallel within 0.10% for each Participant, October within 0.50% for the Agency. |
| Outcome | 37 of 37 passed. Exit rule met. Recommended for acceptance. |

**Sheet: Test cases**

| ID | Area | What it checks | How (SQL or steps) | Expected | Actual | Result | Run | Note |
|---|---|---|---|---|---|---|---|---|
| T-01 | Load | Every row of the MV-90 file reaches raw | SELECT count(\*) FROM raw.mv90\_interval;  compare with wc -l less header | 38,488 | 38,488 | PASS | RC 12-Nov |   |
| T-02 | Load | Highest revision is the one kept | SELECT DISTINCT rev, qual FROM dw.fact\_interval WHERE meter\_key = 111 AND interval\_start\_local &gt;= '2026-10-21 13:00' AND interval\_start\_local &lt; '2026-10-24 09:00'; | 2, A | 2, A | PASS | RC 12-Nov | Quillan re-pull of 9 Nov |
| T-03 | Load | Interval labels are moved from end to start | SELECT min(interval\_start\_local), max(interval\_start\_local) FROM dw.fact\_interval; | 2026-10-01 00:00 / 2026-10-31 23:45 | 2026-10-01 00:00 / 2026-10-31 23:45 | PASS | RC 12-Nov | ISS-07 |
| T-04 | Load | Load can be re-run without doubling rows | CALL dw.sp\_load\_intervals('2026-10-01','2026-10-31') twice; count dw.fact\_interval after each | 35,712 / 35,712 | 35,712 / 35,712 | PASS | RC 12-Nov |   |
| T-05 | Load | Every meter-day in the fact is complete | SELECT count(\*) FROM (SELECT 1 FROM dw.fact\_interval f JOIN dw.dim\_meter m USING (meter\_key) GROUP BY m.meter\_no, f.date\_key HAVING count(\*) &lt;&gt; 96) x; | 0 | 0 | PASS | RC 12-Nov | 96 = 24 h x 4. Any other count is a failed day |
| T-06 | Load | Gate holds back incomplete meter-days | SELECT \* FROM rpt.v\_quarantine; | Only days with a known cause | 1 row: OP-0518, 2026-10-19, 52 intervals | PASS | RC 12-Nov | Accepted. Meter started that day, part day is correct to hold |
| T-07 | Load | No interval arrives for a meter the warehouse does not know | SELECT count(\*) FROM stg.interval\_clean s WHERE s.meter\_no NOT IN (SELECT meter\_no FROM dw.dim\_meter); | 0 | 0 | PASS | RC 12-Nov |   |
| T-08 | Load | No negative interval | SELECT count(\*) FROM dw.fact\_interval WHERE kwh\_reg &lt; 0; | 0 | 0 | PASS | RC 12-Nov |   |
| T-09 | Load | No estimates left once actuals have arrived | SELECT count(\*) FROM dw.fact\_interval WHERE qual = 'E'; | 0 | 0 | PASS | RC 12-Nov |   |
| T-10 | Meter | Loss compensation is applied on low-side meters and only there | SELECT m.metered\_side, min(f.loss\_factor), max(f.loss\_factor) FROM dw.fact\_interval f JOIN dw.dim\_meter m USING (meter\_key) GROUP BY 1; | H 1.0000 / 1.0000;  L 1.0142 / 1.0142 | H 1.0000 / 1.0000;  L 1.0142 / 1.0142 | PASS | RC 12-Nov | ISS-10 |
| T-11 | Meter | Multiplier on the fact is the multiplier in force | SELECT count(\*) FROM dw.fact\_interval f JOIN dw.dim\_meter m USING (meter\_key) LEFT JOIN ref.multiplier\_override o ON o.meter\_no = m.meter\_no AND f.interval\_start\_local &gt;= o.valid\_from AND f.interval\_start\_local &lt; o.valid\_to WHERE f.multiplier &lt;&gt; COALESCE(o.multiplier, m.multiplier); | 0 | 0 | PASS | RC 12-Nov |   |
| T-12 | Meter | Neosho Bend October kWh agrees with the Settlements workbook | SELECT round(sum(load\_kwh)) FROM dw.v\_load\_hour WHERE participant\_code = 'NEO' AND hour\_local &gt;= '2026-10-01' AND hour\_local &lt; '2026-11-01'; | 2,200,139 within 0.1% | 2,200,138 | PASS | RC 12-Nov | ISS-11. Failed on 1.3 by 16.6%, passes on 1.4 |
| T-13 | Meter | Periods in dim\_meter do not overlap | Self-join on meter\_no where a.eff\_from &lt; b.eff\_to AND b.eff\_from &lt; a.eff\_to AND a.meter\_key &lt; b.meter\_key | 0 | 0 | PASS | RC 12-Nov |   |
| T-14 | Meter | Periods in dim\_meter leave no gap | lead(eff\_from) OVER (PARTITION BY meter\_no ORDER BY eff\_from) IS DISTINCT FROM eff\_to, last row left out | 0 | 0 | PASS | RC 12-Nov |   |
| T-15 | Calendar | Holiday table is complete for 2026 | SELECT count(\*) FROM ref.holiday WHERE holiday\_date BETWEEN '2026-01-01' AND '2026-12-31'; | 11 | 11 | PASS | RC 12-Nov | 11 U.S. federal holidays |
| T-16 | Calendar | On-peak hours in September 2026 | SELECT sum(16) FROM dw.dim\_date WHERE bill\_month = '2026-09-01' AND iso\_dow &lt;= 5 AND NOT is\_holiday; | 336 | 336 | PASS | RC 12-Nov | 21 weekdays after Labor Day is taken out |
| T-17 | Calendar | No weekend hour is on-peak | Join v\_adjusted\_hour to dim\_date and dim\_hour, count on-peak rows with iso\_dow in (6,7) | 0 | 0 | PASS | RC 12-Nov |   |
| T-18 | Calendar | On-peak window is HE 0700 to HE 2200 | SELECT min(hour\_ending), max(hour\_ending), count(\*) FROM dw.dim\_hour WHERE is\_onpeak\_hour; | 7 / 22 / 16 | 7 / 22 / 16 | PASS | RC 12-Nov |   |
| T-19 | Generation | Only Agency-dispatched output is added | SELECT sum(gen\_kwh) FROM billing.v\_adjusted\_hour;  compare with sum of mwh where dispatch\_code = A | 103,441 | 103,441 | PASS | RC 12-Nov |   |
| T-20 | Generation | Dispatched output reaches Adjusted Load | SELECT sum(load\_kwh), sum(gen\_kwh), sum(adjusted\_kwh) FROM billing.v\_adjusted\_hour WHERE participant\_code = 'HAL' AND hour\_local::date = '2026-10-06'; | 349,105 + 33,416 = 382,521 | 349,105 + 33,416 = 382,521 | PASS | RC 12-Nov | ISS-09 |
| T-21 | Peak | System Peak Hour is the hour of highest load | SELECT \* FROM billing.fn\_system\_peak('2026-10-01');  compare with ORDER BY sum(load\_kwh) DESC LIMIT 1 on dw.v\_load\_hour | 2026-10-07 17:00, 116,650 kW | 2026-10-07 17:00, 116,650 kW | PASS | RC 12-Nov |   |
| T-22 | Peak | Earlier hour wins a tie | Two-hour dummy month (March 2027) with equal totals in scratch schema | Earlier hour | Earlier hour | PASS | RC 12-Nov | Dummy rows removed |
| T-23 | Billing | Billing Demand is never below CP Demand | SELECT count(\*) FROM billing.invoice WHERE billing\_demand\_kw &lt; cp\_kw; | 0 | 0 | PASS | RC 12-Nov |   |
| T-24 | Billing | Ratchet is 60% of the highest earlier CP Demand | Cottonwood Crossing by hand: August 2026 22,610 kW x 0.60 | 13,566 | 13,566 | PASS | RC 12-Nov |   |
| T-25 | Billing | Demand charge | billing\_demand\_kw x 11.85 by calculator, all nine | Agree to the cent | Agree to the cent | PASS | RC 12-Nov |   |
| T-26 | Billing | Energy charge | On-peak x 0.0438 plus off-peak x 0.0291 by calculator, all nine | Agree to the cent | Agree to the cent | PASS | RC 12-Nov |   |
| T-27 | Billing | Transmission charges are right in total | SELECT sum(transmission\_charge) FROM billing.invoice WHERE bill\_month = '2026-10-01';  compare with SPP TRN-2026-10 | 412,318.77 | 412,318.77 | PASS | RC 12-Nov |   |
| T-28 | Billing | Left-over cents go to the largest share | Recompute September shares at two decimals, list differences from billing.invoice | One row, WKF, 0.01 | One row, WKF, 0.01 | PASS | RC 12-Nov |   |
| T-29 | Billing | Invoice total is the sum of its charges | SELECT count(\*) FROM billing.invoice WHERE total\_charge &lt;&gt; demand\_charge + energy\_charge + transmission\_charge; | 0 | 0 | PASS | RC 12-Nov |   |
| T-30 | Billing | A late revision flows through to a month already built | Build October without the rev 2 rows, add them, rebuild, compare Quillan | Quillan total moves | 242,535.75 to 243,398.18 | PASS | RC 12-Nov | Requirement R-19, always latest data |
| T-31 | Billing | Building twice gives the same invoice | CALL billing.sp\_build\_invoices('2026-10-01') twice; compare all columns but built\_at | No difference | No difference | PASS | RC 12-Nov |   |
| T-32 | Billing | Issue step stamps the month | CALL billing.sp\_issue\_invoices('2026-09-01','2026-10-07') on a September copy | 9 rows stamped | 9 rows stamped | PASS | RC 12-Nov | ISS-12 |
| T-33 | Report | Register lists nine Participants | SELECT count(\*) FROM rpt.v\_invoice\_register per month | 9 | 9 | PASS | RC 12-Nov |   |
| T-34 | Report | Peak hour prints as hour ending | Register peak\_hour\_ending against fn\_system\_peak hour + 1 | 18 | 18 | PASS | RC 12-Nov |   |
| T-35 | Parallel | September by Participant against the Settlements workbook | Sheet "Parallel September" | Each within 0.10% | All nine agree to the cent | PASS | RC 11-Nov | Run on 1.3, repeated on 1.4 |
| T-36 | Parallel | October total against the Settlements workbook | Sheet "Parallel October" | Within 0.50% | -0.31% | PASS | RC 12-Nov |   |
| T-37 | Run | Nightly job finishes inside its window | CALL billing.sp\_nightly('2026-11-12') | Under 30 min | 6 min 12 s | PASS | RC 12-Nov |   |

**Sheet: Parallel September**

| Parallel run, September 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| System Peak Hour 2 September 2026, HE 1700, both methods. Invoices issued 7 October. |   |   |   |   |   |   |   |   |   |   |   |
| Participant | CP kW | Ratchet kW | Billing kW | On-peak kWh | Off-peak kWh | Demand \$ | Energy \$ | Transmission \$ | Warehouse total \$ | Workbook total \$ | Difference \$ |
| Burdell | 11773 | 8385 | 11773 | 2412871 | 2040633 | 139510 | 165066 | 32662.8 | 337239 | 337239 | 0 |
| Carden | 12786 | 8865 | 12786 | 2492928 | 2145530 | 151514 | 171625 | 35473.2 | 358613 | 358613 | 0 |
| Cottonwood Crossing | 15647 | 13566 | 15647 | 3143534 | 2556007 | 185417 | 212067 | 43410.8 | 440894 | 440894 | 0 |
| Fort Ames | 17068 | 12104 | 17068 | 3498789 | 2916847 | 202256 | 238127 | 47353.2 | 487736 | 487736 | 0 |
| Halstrom | 27706 | 19342 | 27706 | 5614574 | 4661765 | 328316 | 381576 | 76867 | 786759 | 786759 | 0 |
| Lyndale | 8391 | 10124 | 10124 | 1827295 | 1619004 | 119969 | 127149 | 23279.8 | 270398 | 270398 | 0 |
| Neosho Bend | 7748 | 5361 | 7748 | 1542761 | 1330690 | 91813.8 | 106296 | 21495.9 | 219606 | 219606 | 0 |
| Quillan | 9998 | 7114 | 9998 | 2009243 | 1671782 | 118476 | 136654 | 27738.3 | 282868 | 282868 | 0 |
| Wakeford | 40404 | 28009 | 40404 | 7926840 | 6741337 | 478787 | 543368 | 112096 | 1,134,252.05 | 1,134,252.05 | 0 |
| Agency | 151521 | 112870 | 153254 | 30468835 | 25683595 | 1,816,059.90 | 2,081,927.59 | 420377 | 4,318,364.67 | 4,318,364.67 | 0 |

**Sheet: Parallel October**

| Parallel run, October 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Agency total. Trial register is in Trial\_Invoice\_Register\_2026-10.csv. |   |   |   |   |   |   |
| Measure | Settlements workbook (issued 6 Nov) | Warehouse 1.4 (trial 12 Nov) | Difference | Difference % | Tolerance | Result |
| Total charges, nine Participants, \$ | 3,716,320.63 | 3,704,727.05 | -11593.6 | -0.0031 | +/- 0.50% | PASS |

**Sheet: Issue log**

| Issue | Raised | By | Severity | Description | Resolution | Release | Status |
|---|---|---|---|---|---|---|---|
| ISS-01 | 2026-05-11 | A. Dunn | Medium | Invoice register lacks the ratchet amount | Column ratchet\_kw added | 1.1 | Closed |
| ISS-02 | 2026-05-19 | D. Contreras | High | Meter changes overwrite history | dim\_meter made type 2, half-open periods on work-order time | 1.2 | Closed |
| ISS-03 | 2026-06-02 | A. Dunn | Medium | Transmission shares add to one cent less than SPP | Left-over cents to the largest share | 1.2 | Closed |
| ISS-04 | 2026-08-17 | R. Chavez | Low | Second copy of a pull loads twice | Stage keeps one row per label, newest first | 1.3 | Closed |
| ISS-05 | 2026-08-20 | A. Dunn | Medium | Saturday hours priced on-peak | On-peak limited to Monday to Friday | 1.3 | Closed |
| ISS-06 | 2026-08-24 | A. Dunn | Low | kWh rounded on every interval, month is off by a few kWh | Rounding moved to the month | 1.3 | Closed |
| ISS-07 | 2026-08-27 | D. Contreras | High | Label is the end of the interval, loads were one interval late | 15 minutes taken off in stage | 1.3 | Closed |
| ISS-08 | 2026-09-21 | R. Holmes | Low | Nightly job overruns the 30 minute window | Index on raw (meter\_no, read\_end) | 1.3 | Closed |
| ISS-09 | 2026-11-04 | A. Dunn | High | Dispatched output at Halstrom and Fort Ames is not in CP Demand | View v\_adjusted\_hour added. Energy and CP Demand now read from it | 1.4 | Closed |
| ISS-10 | 2026-11-05 | City of Burdell | Low | Why is 1.0142 on our meter and not on Wakeford's? | Works as Schedule B 2.3. No change |   | Closed |
| ISS-11 | 2026-11-09 | R. Chavez | High | Neosho Bend kWh 16.6% above the Settlements workbook from 5 October | Multiplier held at 6,000, the settled figure, through ref.multiplier\_override. Variance cleared | 1.4 | Closed |
| ISS-12 | 2026-11-09 | M. Collins | Medium | No way to tell an issued month from a trial month | issued\_on and sp\_issue\_invoices added | 1.4 | Closed |

## Trial\_Invoice\_Register\_2026-10.csv

[Open the file](inputs/Trial_Invoice_Register_2026-10.csv) · CSV table, 1 KB

| bill\_month | participant\_name | peak\_date | peak\_hour\_ending | cp\_kw | ratchet\_kw | billing\_demand\_kw | onpeak\_kwh | offpeak\_kwh | demand\_charge | energy\_charge | transmission\_charge | total\_charge | issued\_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-01 | City of Burdell | 2026-10-07 | 18 | 9389 | 8385 | 9389 | 2144514 | 1901587 | 111259.65 | 149265.89 | 33186.69 | 293712.23 |   |
| 2026-10-01 | City of Carden | 2026-10-07 | 18 | 9707 | 8865 | 9707 | 1911935 | 1757642 | 115027.95 | 134890.13 | 34310.71 | 284228.79 |   |
| 2026-10-01 | City of Cottonwood Crossing | 2026-10-07 | 18 | 11844 | 13566 | 13566 | 2730866 | 2401491 | 160757.10 | 189495.32 | 41864.22 | 392116.64 |   |
| 2026-10-01 | City of Fort Ames | 2026-10-07 | 18 | 13598 | 12104 | 13598 | 3061142 | 2720508 | 161136.30 | 213244.80 | 48063.97 | 422445.07 |   |
| 2026-10-01 | City of Halstrom | 2026-10-07 | 18 | 21511 | 19342 | 21511 | 4964621 | 4403301 | 254905.35 | 345586.46 | 76033.55 | 676525.36 |   |
| 2026-10-01 | City of Lyndale | 2026-10-07 | 18 | 6557 | 10124 | 10124 | 1648120 | 1487030 | 119969.40 | 115460.23 | 23176.61 | 258606.24 |   |
| 2026-10-01 | City of Neosho Bend | 2026-10-07 | 18 | 4750 | 5361 | 5361 | 1156295 | 1043844 | 63527.85 | 81021.58 | 16789.52 | 161338.95 |   |
| 2026-10-01 | City of Quillan | 2026-10-07 | 18 | 7836 | 7114 | 7836 | 1765635 | 1563896 | 92856.60 | 122844.18 | 27697.40 | 243398.18 |   |
| 2026-10-01 | City of Wakeford | 2026-10-07 | 18 | 31459 | 28009 | 31459 | 7029152 | 6202525 | 372789.15 | 488370.34 | 111196.10 | 972355.59 |   |

## Wakeford\_Invoice\_2026-10.pdf

[Open the file](inputs/Wakeford_Invoice_2026-10.pdf) · PDF, 3 KB

```
Invoice 2026-10-WKF
Page 1
Osage Plains Municipal Power Agency
1120 SW Harrison Walk, Suite 300, Topeka, KS 66612
WHOLESALE POWER INVOICE
Invoice no.
2026-10-WKF
Participant
City of Wakeford, Attn: Finance Director
Billing Month
October 2026
Data Cut-off
November 4, 2026, 5:00 p.m. CPT
Invoice date
November 6, 2026
Due
November 20, 2026
Prepared by
A. Dunn, Settlements workbook
Billing determinants
Determinant
Quantity
Unit
System Peak Hour
October 6, 2026, Hour Ending 1700
CPT
CP Demand, Wakeford
31,575
kW
CP Demand, all Participants
118,588
kW
Highest CP Demand, preceding eleven months (Aug 2026)
46,682
kW
Ratchet amount at 60%
28,009
kW
Billing Demand
31,575
kW
On-Peak energy
7,363,939
kWh
Off-Peak energy
5,867,738
kWh
SPP network transmission, Agency total
412,318.77
$
Charges
Charge
Computation
Amount ($)
Demand
31,575 kW x $11.85
374,163.75
Energy, On-Peak
7,363,939 kWh x $0.0438
322,540.53
Energy, Off-Peak
5,867,738 kWh x $0.0291
170,751.18
Transmission
31,575 / 118,588 of $412,318.77
109,783.15
Prior-period adjustment
none
0.00
Total due
977,238.61
Payment by ACH to the account on file. Questions: settlements@osageplainspower.org. Computed under
Schedule B of the Power Sales Contract.
```

## gen\_log\_2026-09-01\_2026-11-01.csv

[Open the file](inputs/gen_log_2026-09-01_2026-11-01.csv) · CSV table, 2 KB

| log\_ts | plant | participant\_code | dispatch\_code | mwh |
|---|---|---|---|---|
| 2026-09-09 09:00 | Halstrom Municipal Plant | HAL | P | 1.412 |
| 2026-09-09 10:00 | Halstrom Municipal Plant | HAL | P | 1.655 |
| 2026-09-16 08:00 | Fort Ames Peaking Units | FTA | P | 0.884 |
| 2026-09-16 09:00 | Fort Ames Peaking Units | FTA | P | 0.902 |
| 2026-09-23 09:00 | Halstrom Municipal Plant | HAL | P | 1.398 |
| 2026-09-23 10:00 | Halstrom Municipal Plant | HAL | P | 1.671 |
| 2026-10-05 13:00 | Halstrom Municipal Plant | HAL | A | 1.906 |
| 2026-10-05 14:00 | Fort Ames Peaking Units | FTA | A | 1.655 |
| 2026-10-05 14:00 | Halstrom Municipal Plant | HAL | A | 4.318 |
| 2026-10-05 15:00 | Fort Ames Peaking Units | FTA | A | 3.122 |
| 2026-10-05 15:00 | Halstrom Municipal Plant | HAL | A | 5.442 |
| 2026-10-05 16:00 | Fort Ames Peaking Units | FTA | A | 3.140 |
| 2026-10-05 16:00 | Halstrom Municipal Plant | HAL | A | 5.467 |
| 2026-10-05 17:00 | Fort Ames Peaking Units | FTA | A | 3.137 |
| 2026-10-05 17:00 | Halstrom Municipal Plant | HAL | A | 5.451 |
| 2026-10-05 18:00 | Fort Ames Peaking Units | FTA | A | 3.118 |
| 2026-10-05 18:00 | Halstrom Municipal Plant | HAL | A | 5.438 |
| 2026-10-05 19:00 | Fort Ames Peaking Units | FTA | A | 1.204 |
| 2026-10-05 19:00 | Halstrom Municipal Plant | HAL | A | 4.020 |
| 2026-10-05 20:00 | Halstrom Municipal Plant | HAL | A | 1.377 |
| 2026-10-06 12:00 | Halstrom Municipal Plant | HAL | A | 2.215 |
| 2026-10-06 13:00 | Fort Ames Peaking Units | FTA | A | 1.618 |
| 2026-10-06 13:00 | Halstrom Municipal Plant | HAL | A | 4.906 |
| 2026-10-06 14:00 | Fort Ames Peaking Units | FTA | A | 2.431 |
| 2026-10-06 14:00 | Halstrom Municipal Plant | HAL | A | 5.448 |
| 2026-10-06 15:00 | Fort Ames Peaking Units | FTA | A | 3.146 |
| 2026-10-06 15:00 | Halstrom Municipal Plant | HAL | A | 5.463 |
| 2026-10-06 16:00 | Fort Ames Peaking Units | FTA | A | 3.139 |
| 2026-10-06 16:00 | Halstrom Municipal Plant | HAL | A | 3.318 |
| 2026-10-06 17:00 | Fort Ames Peaking Units | FTA | A | 3.133 |
| 2026-10-06 17:00 | Halstrom Municipal Plant | HAL | A | 2.742 |
| 2026-10-06 18:00 | Fort Ames Peaking Units | FTA | A | 3.127 |
| 2026-10-06 18:00 | Halstrom Municipal Plant | HAL | A | 2.748 |
| 2026-10-06 19:00 | Fort Ames Peaking Units | FTA | A | 3.120 |
| 2026-10-06 19:00 | Halstrom Municipal Plant | HAL | A | 2.739 |
| 2026-10-06 20:00 | Fort Ames Peaking Units | FTA | A | 1.516 |
| 2026-10-06 20:00 | Halstrom Municipal Plant | HAL | A | 2.735 |
| 2026-10-06 21:00 | Halstrom Municipal Plant | HAL | A | 1.102 |
| 2026-10-14 09:00 | Halstrom Municipal Plant | HAL | P | 1.404 |
| 2026-10-14 10:00 | Halstrom Municipal Plant | HAL | P | 1.662 |
| 2026-10-21 08:00 | Fort Ames Peaking Units | FTA | P | 0.879 |
| 2026-10-21 09:00 | Fort Ames Peaking Units | FTA | P | 0.911 |
| 2026-10-28 09:00 | Halstrom Municipal Plant | HAL | P | 1.391 |
| 2026-10-28 10:00 | Halstrom Municipal Plant | HAL | P | 1.649 |

## mv90\_intervals\_2026-10-01\_2026-11-01.csv

[Open the file](inputs/mv90_intervals_2026-10-01_2026-11-01.csv) · CSV table, 2.1 MB

| meter\_no | read\_end | season | kwh\_reg | qual | rev | received\_at |
|---|---|---|---|---|---|---|
| OP-0111 | 2026-10-01 00:15 | D | 0.05102 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 00:30 | D | 0.05042 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 00:45 | D | 0.04928 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 01:00 | D | 0.04865 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 01:15 | D | 0.04777 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 01:30 | D | 0.04795 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 01:45 | D | 0.04799 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 02:00 | D | 0.04788 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 02:15 | D | 0.04722 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 02:30 | D | 0.04735 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 02:45 | D | 0.04689 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 03:00 | D | 0.04732 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 03:15 | D | 0.04655 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 03:30 | D | 0.04698 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 03:45 | D | 0.04734 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 04:00 | D | 0.04771 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 04:15 | D | 0.04845 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 04:30 | D | 0.05000 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 04:45 | D | 0.05068 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 05:00 | D | 0.05191 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 05:15 | D | 0.05378 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 05:30 | D | 0.05567 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 05:45 | D | 0.05834 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 06:00 | D | 0.06068 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 06:15 | D | 0.06333 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 06:30 | D | 0.06557 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 06:45 | D | 0.06688 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 07:00 | D | 0.06968 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 07:15 | D | 0.07084 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 07:30 | D | 0.07146 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 07:45 | D | 0.07353 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 08:00 | D | 0.07385 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 08:15 | D | 0.07488 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 08:30 | D | 0.07650 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 08:45 | D | 0.07621 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 09:00 | D | 0.07670 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 09:15 | D | 0.07867 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 09:30 | D | 0.07745 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 09:45 | D | 0.07832 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 10:00 | D | 0.07787 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 10:15 | D | 0.07956 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 10:30 | D | 0.07949 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 10:45 | D | 0.07952 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 11:00 | D | 0.07849 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 11:15 | D | 0.08017 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 11:30 | D | 0.08008 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 11:45 | D | 0.08045 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 12:00 | D | 0.08024 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 12:15 | D | 0.08174 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 12:30 | D | 0.08417 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 12:45 | D | 0.08607 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 13:00 | D | 0.08639 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 13:15 | D | 0.09037 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 13:30 | D | 0.09175 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 13:45 | D | 0.09354 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 14:00 | D | 0.09454 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 14:15 | D | 0.09659 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 14:30 | D | 0.09967 | A | 1 | 2026-10-02 04:07 |
| OP-0111 | 2026-10-01 14:45 | D | 0.09983 | A | 1 | 2026-10-02 04:07 |

… (38,429 more rows in the original file)
