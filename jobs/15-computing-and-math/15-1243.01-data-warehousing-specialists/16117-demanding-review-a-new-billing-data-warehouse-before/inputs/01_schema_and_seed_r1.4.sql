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
