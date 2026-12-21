# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## app\_changes\_for\_James.sql

[Open the file](output/app_changes_for_James.sql) · SQL code, 4 KB

```
-- app_changes_for_James.sql
-- What changed from pilot_schema.sql, and the exact SQL to put in the release you freeze August 14.
-- Every statement in the pilot's statement list still runs as it is, so nothing below can stop
-- you going live. A, B and C are slow or wrong at full size if left alone.
--
-- ============================ STATEMENTS TO CHANGE =================================

-- A. Alarm detail. Was: SELECT ... FROM telemetry_reading WHERE reading_id = $1
--    There is no index on reading_id alone any more. Use the two values alarm_event already has:
SELECT reading_ts, value, quality
FROM telemetry_reading
WHERE tag_id = $1            -- alarm_event.tag_id
  AND reading_ts = $2;       -- alarm_event.raised_at, unrounded
--    May return no row: pump, tank and battery readings are kept 90 days, alarms for good.
--    Please show "reading no longer kept" and not an error.

-- B. Latest reading for one tag. Was: WHERE tag_id = $1 ORDER BY reading_ts DESC LIMIT $2
--    Two time limits keep it to the current month and stop a future-dated reading from a bad clock
--    sitting on the screen for ever. Work the two times out in the app ($2 = ten days ago,
--    $3 = ten minutes from now) and pass them in; written with now() in the SQL it has to plan
--    against every month and takes 10 ms instead of 0.2.
SELECT reading_id, tag_id, reading_ts, value, quality
FROM telemetry_reading
WHERE tag_id = $1
  AND reading_ts >  $2
  AND reading_ts <= $3
ORDER BY reading_ts DESC
LIMIT $4;

-- C. Latest reading for every tag. Same two times ($1, $2) inside the LATERAL:
SELECT t.tag_id, t.site_code, t.description, r.reading_ts, r.value, r.quality
FROM tag t
LEFT JOIN LATERAL (
    SELECT reading_ts, value, quality
    FROM telemetry_reading
    WHERE tag_id = t.tag_id
      AND reading_ts >  $1
      AND reading_ts <= $2
    ORDER BY reading_ts DESC
    LIMIT $3) r ON true
WHERE t.status = $4
ORDER BY t.site_code, t.tag_id;

-- Leave alone: dispatch board, heartbeat, ticket search, trend chart, ticket photos,
-- completeness count, invoices, all INSERTs.
--
-- ================================ WHAT CHANGED =====================================
-- All table and column names are the pilot's.
-- 1. Every "timestamp" is now "timestamptz". Keep sending the offset. Values come back with an
--    offset (2026-09-01 14:05:10-05), so check anything that parses them as text. The database
--    default is America/Chicago; if your driver sets its own session time zone from the host
--    (JDBC does), run the app hosts on Central or set it on connect.
-- 2. telemetry_reading: partitioned by month. Primary key is now (tag_id, reading_ts). No index on
--    reading_id or tag_id alone. reading_id is still filled in. quality, gateway_seq and
--    is_backfill allow NULL. Column order is different, which only matters to SELECT *.
-- 3. ticket_photo: partitioned by month on a new column, stored_at (server clock, defaulted; leave
--    it out of your INSERT). Primary key is (photo_id, stored_at). Old months are emptied once
--    they are on the NAS, so "photo archived, call the office" will start to appear: not before
--    2028 on present numbers. The NAS path is in dba.photo_archive by ticket_no if you ever
--    want to show it.
-- 4. run_ticket.ticket_no has COLLATE "C", so LIKE 'BWD-26-0%' uses its index. New index on arrived_at.
-- 5. dispatch_queue: only the primary key is left; heartbeat_at and status are not indexed.
-- 6. well_site and tag also hold the ten planned sites (status 'planned') and four retired tags.
--    Filter on status = 'active' anywhere they should not show. The site list has no filter today.
-- 7. A connection that sits idle inside an open transaction for 10 minutes is closed by the server.
--    LISTEN and idle pool connections are not affected.
-- 8. Retention uses TRUNCATE on old partitions. Nothing in the app needs to know.
```

## build/00\_swdprod.conf

[Open the file](output/build/00_swdprod.conf) · CONF file, 3 KB

```
# 00_swdprod.conf   BISTPG01, PostgreSQL 16, 16 cores, 64 GB RAM
#
# Copy to /pgdata/16/data/conf.d/ (owner postgres), then RESTART PostgreSQL once.
# Do this before running 01_create_database.sql.
#
# Do not merge in the pilot's settings. stats_temp_directory,
# vacuum_cleanup_index_scale_factor and vacuum_defer_cleanup_age no longer exist
# in version 16, and the server will not start with them in the file.

# ---- connections -----------------------------------------------------------
# Everything open at once: ticket-web 60 + driver-api 50 + dispatch 6
# + gateways 56 + office 8 = 180. The rest is for jobs, the monitor and us.
listen_addresses = '*'
max_connections = 250
superuser_reserved_connections = 5
reserved_connections = 5                  # for the monitor login, see 01

# ---- memory ----------------------------------------------------------------
shared_buffers = 16GB
huge_pages = try
effective_cache_size = 48GB
work_mem = 16MB
maintenance_work_mem = 1GB
autovacuum_work_mem = 512MB

# ---- solid-state disks, 16 cores -------------------------------------------
random_page_cost = 1.1
effective_io_concurrency = 200
max_parallel_workers = 8
max_parallel_workers_per_gather = 4
jit = off
max_locks_per_transaction = 256           # the readings and photos are ~165 tables underneath
temp_file_limit = 20GB                    # one runaway report cannot fill the disk

# ---- write-ahead log and copies to the NAS ---------------------------------
# /pgwal is 32 GB. If the NAS stops taking files they pile up here until it is
# back; see README for how many days that gives you.
wal_level = replica
wal_compression = on
archive_mode = on
archive_command = '/usr/local/bin/push_wal.sh %p %f'
archive_timeout = 5min                    # never more than 5 minutes waiting to be sent
checkpoint_timeout = 15min
checkpoint_completion_target = 0.9
max_wal_size = 8GB
min_wal_size = 1GB
wal_keep_size = 0
max_slot_wal_keep_size = 8GB              # a forgotten replication slot cannot fill /pgwal

# ---- forgotten transactions: the cause of the slow dispatch board ----------
# Closes a connection that opened a transaction and then sat doing nothing.
# Gateways, dispatch-worker LISTEN and idle pools are not "in transaction",
# so this never touches them.
idle_in_transaction_session_timeout = 10min
tcp_keepalives_idle = 60
tcp_keepalives_interval = 10
tcp_keepalives_count = 6

# ---- autovacuum ------------------------------------------------------------
# Deliberately NOT the pilot's settings. Vacuum was never behind there: it ran
# every 15 seconds and was not allowed to remove anything.
autovacuum_max_workers = 4
autovacuum_naptime = 30s
autovacuum_vacuum_cost_delay = 2ms
autovacuum_vacuum_cost_limit = 1000
autovacuum_freeze_max_age = 500000000     # ~10 million transactions a day, one per reading

# ---- statistics and log ----------------------------------------------------
shared_preload_libraries = 'pg_stat_statements'
pg_stat_statements.track = top
track_io_timing = on
track_wal_io_timing = on
log_min_duration_statement = 1000
log_lock_waits = on
log_temp_files = 100MB
log_checkpoints = on
log_autovacuum_min_duration = 10s
log_line_prefix = '%m [%p] %q%u@%d %h '

# ---- time ------------------------------------------------------------------
# The machine runs on UTC; the business and the contract run on Central.
timezone = 'America/Chicago'
log_timezone = 'America/Chicago'
```

## build/01\_create\_database.sql

[Open the file](output/build/01_create_database.sql) · SQL code, 1 KB

```
-- 01_create_database.sql
-- Run as postgres, once, after 00_swdprod.conf is in conf.d and PostgreSQL has been restarted:
--     psql -d postgres -f 01_create_database.sql
\set ON_ERROR_STOP on

-- Stop here if the settings file was not picked up.
DO $$
BEGIN
  IF current_setting('shared_preload_libraries') NOT LIKE '%pg_stat_statements%'
     OR current_setting('archive_timeout') = '0' THEN
    RAISE EXCEPTION 'Settings file not loaded. Put 00_swdprod.conf in conf.d and restart PostgreSQL, then run this again.';
  END IF;
END $$;

-- template1 on this server is SQL_ASCII / C. Building from template0 gives us
-- real UTF-8 and the same name sorting the pilot had.
CREATE DATABASE swdprod
  OWNER bist_owner
  TEMPLATE template0
  ENCODING 'UTF8'
  LC_COLLATE 'en_US.utf8'
  LC_CTYPE   'en_US.utf8';

ALTER DATABASE swdprod SET timezone = 'America/Chicago';

-- Office reports: give big ones memory, and stop any single one at 15 minutes.
ALTER ROLE rpt_office IN DATABASE swdprod SET work_mem = '64MB';
ALTER ROLE rpt_office IN DATABASE swdprod SET statement_timeout = '15min';

-- Lets the monitor in even when every ordinary connection is taken.
GRANT pg_use_reserved_connections TO monitor;

\connect swdprod
CREATE EXTENSION pg_stat_statements;
\echo '01 done: database swdprod created.'
```

## build/02\_tables.sql

[Open the file](output/build/02_tables.sql) · SQL code, 9 KB

```
-- 02_tables.sql        psql -d swdprod -f 02_tables.sql      (as postgres)
-- Table and column names are the pilot's. What changed, and why, is marked CHANGED.
--
-- CHANGED everywhere: "timestamp" is now "timestamptz". The pilot threw away the
-- -05:00 / -06:00 on every time it was sent, so on the night the clocks go back
-- the second 1:00-2:00 hour looked like a repeat of the first and was dropped
-- (2 November 2025 holds 24 hours of readings, not 25).
\set ON_ERROR_STOP on
SET client_encoding = 'UTF8';
BEGIN;
SET ROLE bist_owner;

CREATE TABLE well_site (
    site_code   varchar(6)  PRIMARY KEY,
    site_name   varchar(60) NOT NULL,
    parish      varchar(20) NOT NULL,
    gateway_ip  inet,
    status      varchar(10) NOT NULL DEFAULT 'active'
);

CREATE TABLE tag (
    tag_id      integer     PRIMARY KEY,
    site_code   varchar(6)  NOT NULL REFERENCES well_site,
    point_code  varchar(16) NOT NULL,
    description varchar(80) NOT NULL,
    units       varchar(8)  NOT NULL,
    scan_s      smallint    NOT NULL,
    status      varchar(10) NOT NULL DEFAULT 'active'
);

CREATE TABLE customer (
    customer_id  serial PRIMARY KEY,
    name         varchar(80)  NOT NULL,
    terms_days   smallint     NOT NULL DEFAULT 30,
    rate_per_bbl numeric(7,4) NOT NULL,
    active       boolean      NOT NULL DEFAULT true
);

CREATE TABLE hauler (
    hauler_id  serial PRIMARY KEY,
    name       varchar(80) NOT NULL,
    permit_no  varchar(20),
    active     boolean     NOT NULL DEFAULT true
);

CREATE TABLE driver (
    driver_id  serial PRIMARY KEY,
    hauler_id  integer     NOT NULL REFERENCES hauler,
    full_name  varchar(60) NOT NULL,
    phone      varchar(20),
    active     boolean     NOT NULL DEFAULT true
);

-- CHANGED: ticket_no sorts as plain text (COLLATE "C"), so the type-ahead search
-- LIKE 'BWD-26-0%' uses the index. On the pilot it read the whole table each keystroke.
CREATE TABLE run_ticket (
    ticket_id      bigserial PRIMARY KEY,
    ticket_no      varchar(16) COLLATE "C" NOT NULL,
    customer_id    integer      NOT NULL REFERENCES customer,
    site_code      varchar(6)   NOT NULL REFERENCES well_site,
    driver_id      integer      NOT NULL REFERENCES driver,
    lease_name     varchar(60),
    gauge_open_in  numeric(6,2),
    gauge_close_in numeric(6,2),
    net_bbl        numeric(8,2),
    arrived_at     timestamptz  NOT NULL,
    unloaded_at    timestamptz,
    status         varchar(12)  NOT NULL DEFAULT 'open',
    created_at     timestamptz  NOT NULL DEFAULT now(),
    CONSTRAINT run_ticket_no_key UNIQUE (ticket_no)
) WITH (fillfactor = 85);
CREATE INDEX ix_ticket_site_arrived ON run_ticket (site_code, arrived_at);
CREATE INDEX ix_ticket_customer     ON run_ticket (customer_id, arrived_at);
CREATE INDEX ix_ticket_arrived      ON run_ticket (arrived_at);   -- CHANGED: new, month-end totals and Excel pulls

CREATE TABLE invoice (
    invoice_id   serial PRIMARY KEY,
    invoice_no   varchar(16)   NOT NULL,
    customer_id  integer       NOT NULL REFERENCES customer,
    period_start date          NOT NULL,
    period_end   date          NOT NULL,
    issued_on    date,
    total        numeric(12,2) NOT NULL DEFAULT 0,
    CONSTRAINT invoice_invoice_no_key UNIQUE (invoice_no)
);

CREATE TABLE invoice_line (
    invoice_id integer       NOT NULL REFERENCES invoice,
    ticket_id  bigint        NOT NULL REFERENCES run_ticket,
    bbl        numeric(8,2)  NOT NULL,
    rate       numeric(7,4)  NOT NULL,
    amount     numeric(12,2) NOT NULL,
    PRIMARY KEY (invoice_id, ticket_id)
);

-- CHANGED: ix_dispatch_heartbeat and ix_dispatch_status are gone. The heartbeat
-- index forced every heartbeat to write all three indexes; without it, and with
-- room left in each page, old copies are tidied up on the spot. A couple of
-- hundred rows do not need an index to be read.
CREATE TABLE dispatch_queue (
    queue_id     bigserial PRIMARY KEY,
    ticket_id    bigint      NOT NULL REFERENCES run_ticket,
    site_code    varchar(6)  NOT NULL REFERENCES well_site,
    bay          smallint,
    status       varchar(12) NOT NULL,
    heartbeat_at timestamptz NOT NULL DEFAULT now(),
    payload      jsonb
) WITH (fillfactor = 40,
        autovacuum_vacuum_scale_factor = 0, autovacuum_vacuum_threshold = 2000,
        autovacuum_analyze_scale_factor = 0, autovacuum_analyze_threshold = 5000,
        autovacuum_vacuum_cost_delay = 0);

CREATE TABLE alarm_event (
    alarm_id   bigserial PRIMARY KEY,
    tag_id     integer     NOT NULL REFERENCES tag,
    reading_id bigint      NOT NULL,
    raised_at  timestamptz NOT NULL,
    cleared_at timestamptz,
    severity   smallint    NOT NULL,
    acked_by   varchar(30),
    note       text
);
CREATE INDEX ix_alarm_open ON alarm_event (severity, raised_at) WHERE cleared_at IS NULL;

-- ---------------------------------------------------------------------------
-- telemetry_reading
-- NOTHING in this table may ever turn a reading away. A gateway that gets an
-- error retries the same reading for ever and holds everything behind it. So:
-- no foreign key to tag (a mistyped tag id must still be stored), no checks, and
-- a home for every date a dead clock can produce, 1980 and 2000 included.
--
-- CHANGED: split by month, and each month split in two: "ops" (pump, tank,
-- battery: kept 90 days) and "contract" (Exhibit C points: kept 36 months after
-- month end). 04_partitions.sql makes the pieces. Old pieces are emptied whole,
-- which is instant and gives the disk space straight back.
-- CHANGED: the key is (tag_id, reading_ts), which the gateway's ON CONFLICT needs.
-- The reading_id, reading_ts and tag_id indexes are replaced by one small BRIN.
-- CHANGED: columns are stored in a different order; that alone saves 16 bytes a row.
-- quality, gateway_seq and is_backfill no longer reject blanks (see above).
-- ---------------------------------------------------------------------------
CREATE SEQUENCE telemetry_reading_reading_id_seq;
CREATE TABLE telemetry_reading (
    reading_id  bigint      NOT NULL DEFAULT nextval('telemetry_reading_reading_id_seq'),
    reading_ts  timestamptz NOT NULL,
    value       double precision,
    gateway_seq bigint,
    received_at timestamptz NOT NULL DEFAULT now(),
    tag_id      integer     NOT NULL,
    quality     smallint,
    is_backfill boolean DEFAULT false,
    CONSTRAINT telemetry_reading_tag_ts_key PRIMARY KEY (tag_id, reading_ts)
) PARTITION BY RANGE (reading_ts);
ALTER SEQUENCE telemetry_reading_reading_id_seq OWNED BY telemetry_reading.reading_id;
CREATE INDEX ix_telemetry_brin ON telemetry_reading
    USING brin (reading_ts, reading_id) WITH (pages_per_range = 64, autosummarize = on);

-- CHANGED: split by month on a new column, stored_at, filled in by this server's
-- own clock, so a driver's phone with the wrong date cannot misfile a photo.
CREATE SEQUENCE ticket_photo_photo_id_seq;
CREATE TABLE ticket_photo (
    photo_id  bigint      NOT NULL DEFAULT nextval('ticket_photo_photo_id_seq'),
    ticket_id bigint      NOT NULL REFERENCES run_ticket,
    taken_at  timestamptz NOT NULL,
    kind      varchar(10) NOT NULL,
    jpeg      bytea       NOT NULL,
    stored_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (photo_id, stored_at)
) PARTITION BY RANGE (stored_at);
ALTER SEQUENCE ticket_photo_photo_id_seq OWNED BY ticket_photo.photo_id;
CREATE INDEX ix_photo_ticket ON ticket_photo (ticket_id);

-- ---------------------------------------------------------------------------
-- Schema dba: our own housekeeping. The app never looks in here.
-- ---------------------------------------------------------------------------
CREATE SCHEMA dba;

-- One row per tag: how long its readings are kept, and the first day Exhibit C counts it.
CREATE TABLE dba.tag_policy (
    tag_id         integer PRIMARY KEY REFERENCES public.tag,
    keep_class     text NOT NULL CHECK (keep_class IN ('contract','ops')),
    in_service     date,
    out_of_service date

… (the rest is in the original file)
```

## build/03\_sites\_and\_tags.sql

[Open the file](output/build/03_sites_and_tags.sql) · SQL code, 59 KB

```
-- 03_sites_and_tags.sql        psql -d swdprod -f 03_sites_and_tags.sql      (as postgres)
-- Robert's tag_register.csv, all 800 lines, tag ids exactly as he numbered them.
-- 56 sites: 46 active, 10 planned. 656 active tags, 140 planned, 4 retired.
\set ON_ERROR_STOP on
SET client_encoding = 'UTF8';
BEGIN;
SET ROLE bist_owner;

INSERT INTO well_site (site_code, site_name, parish, gateway_ip, status) VALUES
('FR01','Frierson SWD 1','DeSoto','10.60.1.10','active'),
('GC02','Grand Cane SWD 1','DeSoto','10.60.2.10','active'),
('HO03','Holly SWD 1','DeSoto','10.60.3.10','active'),
('GL04','Gloster SWD 1','DeSoto','10.60.4.10','active'),
('ST05','Stonewall SWD 1','DeSoto','10.60.5.10','active'),
('KE06','Keatchie SWD 1','DeSoto','10.60.6.10','active'),
('MA07','Mansfield SWD 1','DeSoto','10.60.7.10','active'),
('NA08','Naborton SWD 1','DeSoto','10.60.8.10','active'),
('EG09','Elm Grove SWD 1','Bossier','10.60.9.10','active'),
('SL10','Sligo SWD 1','Bossier','10.60.10.10','active'),
('LB11','Loggy Bayou SWD 1','Bossier','10.60.11.10','active'),
('CO12','Coushatta SWD 1','Red River','10.60.12.10','active'),
('BE13','Benson SWD 1','DeSoto','10.60.13.10','active'),
('CO14','Coushatta SWD 2','Red River','10.60.14.10','active'),
('BL15','Blanchard SWD 1','Caddo','10.60.15.10','active'),
('DO16','Doyline SWD 1','Webster','10.60.16.10','active'),
('SP17','Spider SWD 1','DeSoto','10.60.17.10','active'),
('GL18','Gloster SWD 2','DeSoto','10.60.18.10','active'),
('EV19','Evelyn SWD 1','DeSoto','10.60.19.10','active'),
('RO20','Red Oak SWD 1','Red River','10.60.20.10','active'),
('RI21','Ringgold SWD 2','Bienville','10.60.21.10','active'),
('HA22','Haughton SWD 1','Bossier','10.60.22.10','active'),
('SI23','Sibley SWD 1','Webster','10.60.23.10','active'),
('LO24','Logansport SWD 1','DeSoto','10.60.24.10','active'),
('BE25','Benton SWD 1','Bossier','10.60.25.10','active'),
('FA26','Fairview Alpha SWD 1','Red River','10.60.26.10','active'),
('HS27','Hall Summit SWD 1','Red River','10.60.27.10','active'),
('LO28','Longstreet SWD 1','DeSoto','10.60.28.10','active'),
('LB29','Loggy Bayou SWD 2','Bossier','10.60.29.10','active'),
('KE30','Keatchie SWD 2','DeSoto','10.60.30.10','active'),
('HO31','Holly SWD 2','DeSoto','10.60.31.10','active'),
('CA32','Castor SWD 1','Bienville','10.60.32.10','active'),
('LO33','Longstreet SWD 2','DeSoto','10.60.33.10','active'),
('BE34','Bethany SWD 2','Caddo','10.60.34.10','active'),
('AJ35','Ajax SWD 1','Natchitoches','10.60.35.10','active'),
('ME36','Methvin SWD 1','Red River','10.60.36.10','active'),
('VI37','Vivian SWD 1','Caddo','10.60.37.10','active'),
('BE38','Bethany SWD 1','Caddo','10.60.38.10','active'),
('EG39','Elm Grove SWD 2','Bossier','10.60.39.10','active'),
('KI40','Kickapoo SWD 1','DeSoto','10.60.40.10','active'),
('FR41','Frierson SWD 2','DeSoto','10.60.41.10','active'),
('HO42','Holly SWD 3','DeSoto','10.60.42.10','active'),
('GC43','Grand Cane SWD 2','DeSoto','10.60.43.10','active'),
('MA44','Martin SWD 2','Red River','10.60.44.10','active'),
('MA45','Martin SWD 1','Red River','10.60.45.10','active'),
('EG46','Elm Grove SWD 3','Bossier','10.60.46.10','active'),
('ST47','Stonewall SWD 2','DeSoto','10.60.47.10','planned'),
('CA48','Carmel SWD 1','DeSoto','10.60.48.10','planned'),
('CA49','Carmel SWD 2','DeSoto','10.60.49.10','planned'),
('GR50','Greenwood SWD 1','Caddo','10.60.50.10','planned'),
('PE51','Pelican SWD 1','DeSoto','10.60.51.10','planned'),
('PD52','Plain Dealing SWD 1','Bossier','10.60.52.10','planned'),
('RI53','Ringgold SWD 1','Bienville','10.60.53.10','planned'),
('BE54','Benson SWD 2','DeSoto','10.60.54.10','planned'),
('MA55','Mansfield SWD 2','DeSoto','10.60.55.10','planned'),
('HE56','Heflin SWD 1','Webster','10.60.56.10','planned');

INSERT INTO tag (tag_id, site_code, point_code, description, units, scan_s, status) VALUES
(1001,'FR01','OIL_TEMP','Pump gearbox oil temperature','degF',60,'active'),
(1002,'FR01','RTU_BATT','RTU battery voltage','V',60,'active'),
(1003,'FR01','TK3_LVL','Tank 3 level (skim oil)','in',15,'active'),
(1004,'FR01','TK2_LVL','Tank 2 level','in',15,'active'),
(1005,'FR01','INJ_RATE','Injection rate','bbl/h',5,'active'),
(1006,'FR01','TK1_LVL','Tank 1 level','in',15,'active'),
(1007,'FR01','PMP_VIB','Pump vibration','in/s',5,'active'),
(1008,'FR01','VFD_HZ','Pump drive speed','Hz',5,'active'),
(1009,'FR01','CSG_PRES','Annulus pressure, tubing x production casing','psig',5,'active'),
(1010,'FR01','TUB_PRES','Injection tubing pressure','psig',5,'active'),
(1011,'FR01','PMP_AMPS','Pump motor current','A',5,'active'),
(1012,'FR01','INJ_CUM','Cumulative injected volume','bbl',5,'active'),
(1013,'FR01','PMP_DISCH','Injection pump discharge pressure','psig',5,'active'),
(1014,'FR01','PMP_SUCT','Injection pump suction pressure','psig',5,'active'),
(1015,'GC02','TK2_LVL','Tank 2 level','in',15,'active'),
(1016,'GC02','INJ_CUM','Cumulative injected volume','bbl',5,'active'),
(1017,'GC02','TUB_PRES','Injection tubing pressure','psig',5,'active'),
(1018,'GC02','PMP_AMPS','Pump motor current','A',5,'active'),
(1019,'GC02','VFD_HZ','Pump drive speed','Hz',5,'active'),
(1020,'GC02','INJ_RATE','Injection rate','bbl/h',5,'active'),
(1021,'GC02','RTU_BATT','RTU battery voltage','V',60,'active'),
(1022,'GC02','CSG_PRES','Annulus pressure, tubing x production casing','psig',5,'active'),
(1023,'GC02','PMP_SUCT','Injection pump suction pressure','psig',5,'active'),
(1024,'GC02','PMP_DISCH','Injection pump discharge pressure','psig',5,'active'),
(1025,'GC02','TK3_LVL','Tank 3 level (skim oil)','in',15,'active'),
(1026,'GC02','TK1_LVL','Tank 1 level','in',15,'active'),
(1027,'GC02','OIL_TEMP','Pump gearbox oil temperature','degF',60,'active'),
(1028,'GC02','PMP_VIB','Pump vibration','in/s',5,'active'),
(1029,'HO03','PMP_AMPS','Pump motor current','A',5,'active'),
(1030,'HO03','INJ_RATE','Injection rate','bbl/h',5,'active'),
(1031,'HO03','OIL_TEMP','Pump gearbox oil temperature','degF',60,'active'),
(1032,'HO03','INJ_CUM','Cumulative injected volume','bbl',5,'active'),
(1033,'HO03','TK3_LVL','Tank 3 level (skim oil)','in',15,'active'),
(1034,'HO03','TK3_LVL','Tank 3 level (old float, replaced)','in',15,'retired'),
(1035,'HO03','TK1_LVL','Tank 1 level','in',15,'active'),
(1036,'HO03','RTU_BATT','RTU battery voltage','V',60,'active'),
(1037,'HO03','TUB_PRES','Injection tubing pressure','psig',5,'active'),
(1038,'HO03','TK2_LVL','Tank 2 level','in',15,'active'),
(1039,'HO03','ANN_PRES','Tubing-casing annulus pressure','psig',5,'active'),
(1040,'HO03','PMP_SUCT','Injection pump suction pressure','psig',5,'active'),
(1041,'HO03','PMP_DISCH','Injection pump discharge pressure','psig',5,'active'),
(1042,'HO03','VFD_HZ','Pump drive speed','Hz',5,'active'),
(1043,'HO03','PMP_VIB','Pump vibration','in/s',5,'active'),
(1044,'GL04','PMP_DISCH','Injection pump discharge pressure','psig',5,'active'),
(1045,'GL04','TK1_LVL','Tank 1 level','in',15,'active'),
(1046,'GL04','OIL_TEMP','Pump gearbox oil temperature','degF',60,'active'),
(1047,'GL04','PMP_AMPS','Pump motor current','A',5,'active'),
(1048,'GL04','TK3_LVL','Tank 3 level (skim oil)','in',15,'active'),
(1049,'GL04','RTU_BATT','RTU battery voltage','V',60,'active'),
(1050,'GL04','CSG_PRES','Annulus pressure, tubing x production casing','psig',5,'active'),
(1051,'GL04','INJ_CUM','Cumulative injected volume','bbl',5,'active'),
(1052,'GL04','TK2_LVL','Tank 2 level','in',15,'active'),
(1053,'GL04','VFD_HZ','Pump drive speed','Hz',5,'active'),
(1054,'GL04','PMP_VIB','Pump vibration','in/s',5,'active'),
(1055,'GL04','TUB_PRES','Injection tubing pressure','psig',5,'active'),
(1056,'GL04','INJ_RATE','Injection rate','bbl/h',5,'active'),
(1057,'GL04','PMP_SUCT','Injection pump suction pressure','psig',5,'active'),
(1058,'ST05','INJ_RATE','Injection rate','bbl/h',5,'active'),
(1059,'ST05','ANN_PRES','Tubing-casing annulus pressure','psig',5,'active'),
(1060,'ST05','TUB_PRES','Injection tubing pressure','psig',5,'active'),

… (the rest is in the original file)
```

## build/04\_partitions.sql

[Open the file](output/build/04_partitions.sql) · SQL code, 3 KB

```
-- 04_partitions.sql        psql -d swdprod -f 04_partitions.sql      (as postgres)
-- Makes every month the server will need, July 2026 to December 2030, in one go.
-- There is no monthly "make next month" job to forget. Months begin and end at
-- midnight Central, as Exhibit C-4 requires.
\set ON_ERROR_STOP on
SET client_encoding = 'UTF8';
BEGIN;
SET ROLE bist_owner;
SET LOCAL timezone = 'America/Chicago';

DO $$
DECLARE
  m date := date '2026-07-01';
  last_m date := date '2030-12-01';
  p text; ids text;
  -- Readings are written once and never changed: tidy and freeze them as they
  -- come in, so the server never has to go back over 500 GB of old ones.
  opts text := 'WITH (autovacuum_freeze_min_age = 0, autovacuum_vacuum_insert_scale_factor = 0, '
            || 'autovacuum_vacuum_insert_threshold = 2000000, autovacuum_analyze_scale_factor = 0.1)';
BEGIN
  SELECT string_agg(tag_id::text, ',' ORDER BY tag_id) INTO ids FROM dba.tag_policy WHERE keep_class = 'ops';

  -- anything dated before July 2026: the 1980 and 2000 readings from dead clocks
  EXECUTE format('CREATE TABLE telemetry_reading_early PARTITION OF telemetry_reading FOR VALUES FROM (MINVALUE) TO (%L) %s',
                 m::timestamptz, opts);
  EXECUTE format('CREATE TABLE ticket_photo_early PARTITION OF ticket_photo FOR VALUES FROM (MINVALUE) TO (%L)', m::timestamptz);

  WHILE m <= last_m LOOP
    p := 'telemetry_reading_' || to_char(m, 'YYYY_MM');
    EXECUTE format('CREATE TABLE %I PARTITION OF telemetry_reading FOR VALUES FROM (%L) TO (%L) PARTITION BY LIST (tag_id)',
                   p, m::timestamptz, (m + interval '1 month')::date::timestamptz);
    EXECUTE format('CREATE TABLE %I PARTITION OF %I FOR VALUES IN (%s) %s', p || '_ops', p, ids, opts);
    -- every tag that is not on the ops list lands here, unknown ids included
    EXECUTE format('CREATE TABLE %I PARTITION OF %I DEFAULT %s', p || '_contract', p, opts);

    p := 'ticket_photo_' || to_char(m, 'YYYY_MM');
    EXECUTE format('CREATE TABLE %I PARTITION OF ticket_photo FOR VALUES FROM (%L) TO (%L)',
                   p, m::timestamptz, (m + interval '1 month')::date::timestamptz);
    -- JPEGs are already compressed; do not waste time trying again
    EXECUTE format('ALTER TABLE %I ALTER COLUMN jpeg SET STORAGE EXTERNAL', p);
    m := (m + interval '1 month')::date;
  END LOOP;

  EXECUTE format('CREATE TABLE telemetry_reading_late PARTITION OF telemetry_reading FOR VALUES FROM (%L) TO (MAXVALUE) %s',
                 m::timestamptz, opts);
  EXECUTE format('CREATE TABLE ticket_photo_late PARTITION OF ticket_photo FOR VALUES FROM (%L) TO (MAXVALUE)', m::timestamptz);
END $$;
ALTER TABLE ticket_photo ALTER COLUMN jpeg SET STORAGE EXTERNAL;
COMMIT;
RESET ROLE;
\echo '04 done: months July 2026 to December 2030 are ready.'
```

## build/05\_housekeeping.sql

[Open the file](output/build/05_housekeeping.sql) · SQL code, 9 KB

```
-- 05_housekeeping.sql        psql -d swdprod -f 05_housekeeping.sql      (as postgres)
-- The functions nightly.sh calls, and the ones for adding or changing tags.
-- Clearing old data means emptying one month's piece (TRUNCATE). That locks only
-- that old piece, so gateways, tickets and the dispatch board never wait for it.
\set ON_ERROR_STOP on
SET client_encoding = 'UTF8';
BEGIN;
SET ROLE bist_owner;

-- Every monthly piece, with its dates and size.
CREATE VIEW dba.month_piece AS
SELECT c.oid::regclass AS piece,
       CASE WHEN c.relname LIKE 'ticket_photo_%' THEN 'photo'
            WHEN c.relname LIKE '%\_ops' THEN 'ops' ELSE 'contract' END AS kind,
       to_date(substring(c.relname FROM '(\d{4}_\d{2})'), 'YYYY_MM') AS month_start,
       (to_date(substring(c.relname FROM '(\d{4}_\d{2})'), 'YYYY_MM') + interval '1 month')::date AS month_end,
       pg_total_relation_size(c.oid) AS bytes,
       pg_relation_size(c.oid) > 0 AS has_rows
FROM pg_class c
WHERE c.relnamespace = 'public'::regnamespace AND c.relkind = 'r'
  AND c.relname ~ '^(telemetry_reading_\d{4}_\d{2}_(ops|contract)|ticket_photo_\d{4}_\d{2})$';

-- Readings: ops pieces go 90 days after their month ends; contract pieces go 36
-- calendar months after their month ends (Exhibit C-3).
CREATE FUNCTION dba.expire_readings(p_today date DEFAULT (now() AT TIME ZONE 'America/Chicago')::date)
RETURNS text LANGUAGE plpgsql SET lock_timeout = '30s' SET timezone = 'America/Chicago' AS $$
DECLARE r record; done text := ''; n bigint;
BEGIN
  FOR r IN
    SELECT * FROM dba.month_piece
    WHERE has_rows
      AND (   (kind = 'ops'      AND month_end + 90 <= p_today)
           OR (kind = 'contract' AND month_end + interval '36 months' <= p_today))
    ORDER BY month_start
  LOOP
    EXECUTE format('TRUNCATE %s', r.piece);
    done := done || r.piece || ' ';
  END LOOP;
  -- Readings with dead-clock dates: kept 37 months from the day they ARRIVED.
  DELETE FROM public.telemetry_reading_early WHERE received_at < p_today - interval '37 months';
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN CASE WHEN done = '' THEN 'nothing due' ELSE 'emptied ' || done END
      || CASE WHEN n > 0 THEN format('; %s old bad-clock readings removed', n) ELSE '' END;
END $$;

-- Photos: the oldest month that MAY leave the screen. A month is offered only when
-- every photo in it is at least six months old and has a checked copy on the NAS.
CREATE FUNCTION dba.next_photo_month(p_today date DEFAULT (now() AT TIME ZONE 'America/Chicago')::date)
RETURNS TABLE (piece text, month_start date) LANGUAGE plpgsql STABLE SET timezone = 'America/Chicago' AS $$
DECLARE r record; missing bigint;
BEGIN
  SELECT m.* INTO r FROM dba.month_piece m WHERE m.kind = 'photo' AND m.has_rows ORDER BY m.month_start LIMIT 1;
  IF r IS NULL OR r.month_end + interval '6 months' > p_today THEN RETURN; END IF;
  EXECUTE format('SELECT count(*) FROM %s p WHERE NOT EXISTS (SELECT 1 FROM dba.photo_archive a WHERE a.photo_id = p.photo_id)', r.piece)
     INTO missing;
  IF missing > 0 THEN
    RAISE WARNING '% is old enough but % photos are not on the NAS yet', r.piece, missing;
    RETURN;
  END IF;
  piece := r.piece::text; month_start := r.month_start; RETURN NEXT;
END $$;

CREATE FUNCTION dba.remove_photo_month(p_piece text) RETURNS text
LANGUAGE plpgsql SET lock_timeout = '30s' AS $$
BEGIN
  IF p_piece IS DISTINCT FROM (SELECT n.piece FROM dba.next_photo_month() n) THEN
    RAISE EXCEPTION '% may not be removed: not the oldest month, under six months old, or not fully copied', p_piece;
  END IF;
  EXECUTE format('TRUNCATE %s', p_piece::regclass);
  RETURN 'emptied ' || p_piece;
END $$;

-- Exhibit C-4 count. Yesterday and the nine days before it; older days stay frozen.
CREATE FUNCTION dba.count_contract_readings(p_today date DEFAULT (now() AT TIME ZONE 'America/Chicago')::date, p_days int DEFAULT 10)
RETURNS text LANGUAGE plpgsql SET timezone = 'America/Chicago' AS $$
DECLARE d date; n bigint := 0; k bigint; unknown text;
BEGIN
  FOR i IN 1..p_days LOOP
    d := p_today - i;
    INSERT INTO dba.reading_day (reading_day, tag_id, expected, held)
    SELECT d, t.tag_id,
           (extract(epoch FROM (d + 1)::timestamptz - d::timestamptz) / t.scan_s)::int,
           (SELECT count(*) FROM public.telemetry_reading r
             WHERE r.tag_id = t.tag_id AND r.reading_ts >= d::timestamptz AND r.reading_ts < (d + 1)::timestamptz)
    FROM public.tag t JOIN dba.tag_policy p USING (tag_id)
    WHERE p.keep_class = 'contract' AND p.in_service <= d AND (p.out_of_service IS NULL OR p.out_of_service > d)
    ON CONFLICT (reading_day, tag_id) DO UPDATE SET expected = excluded.expected, held = excluded.held, counted_at = now();
    GET DIAGNOSTICS k = ROW_COUNT; n := n + k;
  END LOOP;
  -- tag ids nobody has told us about (usually a typing slip in a gateway)
  SELECT string_agg(DISTINCT r.tag_id::text, ', ') INTO unknown
  FROM public.telemetry_reading r
  WHERE r.reading_ts >= (p_today - 1)::timestamptz AND r.reading_ts < p_today::timestamptz
    AND NOT EXISTS (SELECT 1 FROM public.tag t WHERE t.tag_id = r.tag_id);
  DELETE FROM dba.reading_day WHERE reading_day < p_today - interval '60 months';
  RETURN format('%s tag-days counted', n) || coalesce('; UNKNOWN TAG IDS: ' || unknown, '');
END $$;

-- The answer to "are we at 99.9?" One line per contract point per month.
CREATE VIEW dba.contract_month AS
SELECT date_trunc('month', d.reading_day)::date AS month, t.site_code, t.tag_id, t.point_code, t.description,
       sum(d.expected) AS expected, sum(least(d.held, d.expected)) AS held,
       sum(d.expected - least(d.held, d.expected)) AS missing,
       round(100.0 * sum(least(d.held, d.expected)) / nullif(sum(d.expected), 0), 3) AS pct_held,
       -- already short by more than 0.1% of the whole month, unless late readings arrive
       sum(d.expected - least(d.held, d.expected)) >
         0.001 * extract(epoch FROM (date_trunc('month', d.reading_day) + interval '1 month') AT TIME ZONE 'America/Chicago'
                                    - date_trunc('month', d.reading_day) AT TIME ZONE 'America/Chicago') / t.scan_s AS below_99_9
FROM dba.reading_day d JOIN public.tag t USING (tag_id)
GROUP BY date_trunc('month', d.reading_day), t.tag_id;

-- --------------------------- tag changes -----------------------------------
-- Robert's new line, one call. Example:
--   SELECT dba.add_tag(1823, 'FR01', 'PMP_AMPS', 'Pump motor current (new sensor)', 'A', 5);
-- Equipment tags go on the 90-day list from the next month that is still empty.
CREATE FUNCTION dba.add_tag(p_tag_id int, p_site text, p_point text, p_description text, p_units text, p_scan_s int,
                            p_in_service date DEFAULT (now() AT TIME ZONE 'America/Chicago')::date + 1)
RETURNS text LANGUAGE plpgsql SET lock_timeout = '10s' SET timezone = 'America/Chicago' AS $$
DECLARE k text := dba.keep_class_for(p_point); r record; ids text; n int := 0;
BEGIN
  INSERT INTO public.tag VALUES (p_tag_id, p_site, p_point, p_description, p_units, p_scan_s, 'active');
  INSERT INTO dba.tag_policy (tag_id, keep_class, in_service) VALUES (p_tag_id, k, p_in_service);
  IF k = 'ops' THEN
    SELECT string_agg(tag_id::text, ',' ORDER BY tag_id) INTO ids FROM dba.tag_policy WHERE keep_class = 'ops';
    FOR r IN SELECT piece, 'telemetry_reading_' || to_char(month_start, 'YYYY_MM') AS parent
             FROM dba.month_piece WHERE kind = 'ops' AND month_start > now() ORDER BY month_start LOOP
      EXECUTE format('ALTER TABLE %I DETACH PARTITION %s', r.parent, r.piece);
      EXECUTE format('ALTER TABLE %I ATTACH PARTITION %s FOR VALUES IN (%s)', r.parent, r.piece, ids);
      n := n + 1;
    END LOOP;
  END IF;
  RETURN format('tag %s added at %s, kept as %s%s', p_tag_id, p_site, k, CASE WHEN n > 0 THEN format(' (%s coming months updated)', n) ELSE '' END);
END $$;

-- A planned site goes live. The date is the first full day Exhibit C should count.
--   SELECT dba.site_goes_live('HE56', '2026-12-01');

… (the rest is in the original file)
```

## build/07\_check\_build.sql

[Open the file](output/build/07_check_build.sql) · SQL code, 4 KB

```
-- 07_check_build.sql        psql -d swdprod -f 07_check_build.sql      (as postgres)
-- Last step. Changes nothing (the test readings are rolled back). Every line should say PASS.
\set ON_ERROR_STOP on
\pset footer off
BEGIN;
CREATE TEMP TABLE result (n serial, check_name text, ok boolean, found text);

INSERT INTO result (check_name, ok, found)
SELECT 'UTF-8 database, Central time', pg_encoding_to_char(encoding) = 'UTF8' AND current_setting('timezone') = 'America/Chicago',
       pg_encoding_to_char(encoding) || ', ' || current_setting('timezone') FROM pg_database WHERE datname = current_database();
INSERT INTO result (check_name, ok, found)
SELECT 'settings file loaded', current_setting('max_connections') = '250' AND current_setting('idle_in_transaction_session_timeout') = '10min'
       AND current_setting('archive_mode') = 'on',
       format('%s logins, %s shared memory', current_setting('max_connections'), current_setting('shared_buffers'));
INSERT INTO result (check_name, ok, found)
SELECT '56 sites, 800 tags, 236 contract points', (s, t, c) = (56, 800, 236), format('%s, %s, %s', s, t, c)
FROM (SELECT (SELECT count(*) FROM well_site) s, (SELECT count(*) FROM tag) t, (SELECT count(*) FROM dba.tag_policy WHERE keep_class = 'contract') c) x;
INSERT INTO result (check_name, ok, found)
SELECT 'every month to December 2030', count(*) = 162 AND max(month_end) = date '2031-01-01', format('%s pieces, to %s', count(*), max(month_end)) FROM dba.month_piece;

-- The gateway's own statement, with every kind of date it is known to send.
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '2026-11-01T01:30:00-05:00', '192', '1184220.5', '1', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '2026-11-01T01:30:00-05:00', '192', '1184220.5', '1', 't') ON CONFLICT (tag_id, reading_ts) DO NOTHING;  -- sent twice
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '2026-11-01T01:30:00-06:00', '192', '1184221.5', '2', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;  -- clocks went back
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '1980-01-06T00:00:05-06:00', '192', '1', '3', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;          -- dead battery
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '2000-01-01T00:00:05-06:00', '192', '1', '4', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('9999', '2039-01-01T00:00:05-06:00', '12', NULL, '5', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;          -- wrong id, wrong date
INSERT INTO result (check_name, ok, found)
SELECT 'gateway statement: nothing rejected', count(*) = 5, count(*) || ' of 5 stored' FROM telemetry_reading WHERE tag_id IN (1016, 9999) AND gateway_seq <= 5;
INSERT INTO result (check_name, ok, found)
SELECT 'no outside extensions', count(*) = 0, coalesce(string_agg(extname, ','), 'none') FROM pg_extension WHERE extname NOT IN ('plpgsql', 'pg_stat_statements');
INSERT INTO result (check_name, ok, found)
SELECT 'monitor runs, alarm levels filled in', count(*) = 18 AND (SELECT count(*) = 19 FROM dba.alarm_rule), count(*) || ' checks answered' FROM dba.run_checks();

SELECT CASE WHEN ok THEN 'PASS' ELSE 'FAIL  <<<<' END AS result, check_name, found FROM result ORDER BY n;
DO $$ BEGIN IF EXISTS (SELECT 1 FROM result WHERE NOT ok) THEN RAISE EXCEPTION 'Build check failed. See the FAIL lines above.'; END IF; END $$;
ROLLBACK;
\echo '07 done: build is good. Next: first full backup, then the cron lines (README).'
```

## Memo\_Bistineau\_database.docx

[Open the file](output/Memo_Bistineau_database.docx) · Word document, 115 KB

**Memo**

**To:** Agnieszka Adams, Operations Manager, Bistineau Water Disposal, LLC

**From:** Database Administration, Sligo Road Software, LLC

**Cc:** Melissa Bergstrom, Duane Wood

**Date:** July 24, 2026

**Subject:** Your production database

The database and its monitoring are ready for Duane to install. We built it on a test machine set up like your new server, sent it a full day of readings from all 56 wells, and restored it from a backup. The short answers:

- **Disk at the end of 2029:** about 81 percent full, and held under 85 percent all the way there.

- **Photos on screen:** every one of them until about the middle of 2028, then the oldest months start to leave. At the end of 2029 you will still see about the last 11 months. Never less than six.

- **The slow dispatch board:** a spreadsheet left open in the front office. It is fixed, and the Monday restart can stop.

- **Texts:** in June you would have had two, not 392.

- **If the server died:** you would lose about five minutes of tickets. Getting going again would take most of a day, because there is no spare machine.

- **Before September 1:** our list is on the last page. The one that cannot slip is Duane’s first full backup.

#### The disk, and how long we can keep things

No more disks are coming before 2030, so the server makes room for itself. Photos are the part that gives: when the disk reaches 85 percent, the oldest month of photos leaves the screen, but only if every photo in it is past six months old and has a checked copy on the backup box (the NAS).

(picture: Disk use from September 2026 to December 2029, levelling off at about 81 percent from mid-2028)

| **What**                                                  | **How long**                                                          | **Disk at end of 2029** |
|-----------------------------------------------------------|-----------------------------------------------------------------------|-------------------------|
| Pressure and volume readings in the Harmon Ridge contract | 36 months after the month ends, all searchable, as Exhibit C requires | 448 GB                  |
| Pump, tank and battery readings                           | At least 90 days, as Robert asked                                     | 62 GB                   |
| Ticket photos on screen                                   | About 11 months by then; everything until mid-2028                    | 202 GB                  |
| Tickets, invoices, alarms, and the system itself          | For good                                                              | 15 GB                   |
| **Total**                                                 | **Of 893 GB; 166 GB left free**                                       | **727 GB (81%)**        |
| Ticket photos on the NAS                                  | All of them, filed by ticket number. Nothing is deleted               | (on the NAS)            |

This counts 1,150 loads a day growing to 1,400 by June 2027 and staying there, and all ten planned wells running. If loads kept growing 20 percent a year after that, the disk would be no fuller, but the photos on screen would shrink to about seven months.

#### Why the dispatch board gets slow

Every truck on a pad checks in every few seconds, and each check-in leaves an old line behind for the database to sweep up. The database may not sweep a line that somebody could still be reading. On Monday, July 6, at 7:41 in the morning, an Excel sheet on the front-office PC asked for a list of tickets and never finished reading it. It was still holding its place on Friday afternoon. By then there were 1.1 million old lines behind 146 trucks, and the board had to read past all of them each time it refreshed.

The restart worked because it disconnected the spreadsheet. The week of June 15, nothing was left open like that and the board’s table stayed clean all week. Nobody did anything wrong, and Duane’s extra sweeping could not have helped. On the new server, anything left open in the middle of a read is disconnected after ten minutes, and the person just refreshes. We copied the problem in our test: the board slowed down, the disconnect came, and it recovered with no restart.

#### What will text you, and what will wait

| **You and Duane get a text when**                  | **Why it cannot wait**                                                                              |
|----------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| The database has not answered for 5 to 10 minutes  | Drivers cannot open tickets                                                                         |
| Nothing has reached the NAS for 60 minutes         | New work is not being protected. The Sunday 2:00 update takes 45 minutes at most, so it stays quiet |
| The holding area for NAS copies passes 22 of 32 GB | The database stops when it is full, about two days later                                            |
| The data disk passes 95 percent                    | It should never pass 85, so something is running away                                               |
| 235 of the 240 connections are taken               | The next driver’s phone will be refused                                                             |

You get one text when a problem starts, and no repeats. Fourteen other checks go into one email at 6:00 every morning: a well site not reporting, a slow board, a missed backup, contract readings running short. **It comes even when all is well. If it does not arrive, please call Duane,** because then nobody is watching.

**June, on the pilot’s readings.** Two texts:

- **Saturday, June 13, 9:55 PM.** Copies to the NAS had stopped. They stayed stopped until Monday at 7:35 AM, nearly 35 hours in all.

- **Thursday, June 25, 2:25 PM.** The database was not answering. We are reading this from a gap: Duane’s file has nothing from 2:15 to 3:35, and then the gateways sent everything they had been holding.

The old monitor had no rule for either one. Of its 392 texts, 366 only said the machine was busy. You would not have been woken on June 17, when all twelve gateways dropped out from 3:20 to 6:00 AM. They store about nine days of readings and had caught up by 7:05, and the high and low pressure callouts do not go through the database. It would have been in that morning’s email.

You would also have had 30 morning emails, 22 of them all clear. The other eight: gateways not reporting (June 10, 11, 17, 18), the stopped copies (June 14, 15, 16) and the outage (June 26). That leaves out the spreadsheet, which the new server would have disconnected.

#### If the server ever died

Everything new goes to the NAS within about five minutes. When the NAS is away, as it is for up to 45 minutes every Sunday, a second small computer (BISTADM01) is also taking a copy of the last three days of tickets every five minutes, so the tickets hold to your fifteen. Photos and well readings from that stretch could be lost.

Two weak spots. First, there is no second server: Duane would need a machine to restore to, then two to three hours of copying and some catching up. Second, once a photo leaves the screen, the NAS has the only copy, and the contract says to keep it 36 months.

#### Two things in the Harmon Ridge contract

**The night the clocks go back.** The pilot lost an hour of readings last November 2, because it could not tell the two 1:00 hours apart. Under the new contract, that would put all 196 contract points under 99.9 percent: \$29,400 off the November invoice. The new database keeps both hours.

**Which readings count.** Five sites call their annulus pressure by a different name, and three wells have a second string. We counted all of them, 196 points now and 236 with the ten new wells. Please have Olga confirm (below).

#### What we need before September 1


… (the rest is in the original file)

## monitoring/06\_monitoring.sql

[Open the file](output/monitoring/06_monitoring.sql) · SQL code, 19 KB

```
-- 06_monitoring.sql        psql -d swdprod -f 06_monitoring.sql      (as postgres)
-- Every alarm, its level, and whether it is a TEXT or goes in the MORNING EMAIL,
-- is in the table dba.alarm_rule below. monitor.sh on BISTADM01 calls
-- dba.run_checks() every five minutes; morning_email.sh sends dba.morning_report().
\set ON_ERROR_STOP on
SET client_encoding = 'UTF8';
BEGIN;
SET ROLE bist_owner;

CREATE TABLE dba.alarm_rule (
    rule        text PRIMARY KEY,
    channel     text    NOT NULL CHECK (channel IN ('TEXT','EMAIL')),
    level       numeric NOT NULL,          -- alarm when the reading is at or above this
    unit        text    NOT NULL,
    in_a_row    int     NOT NULL DEFAULT 1, -- five-minute checks in a row before it counts
    why         text    NOT NULL
);
INSERT INTO dba.alarm_rule VALUES
-- ---- TEXT: cannot wait until morning --------------------------------------------------------
-- 'no_answer' is judged on BISTADM01 (the database cannot report its own death); level is for the record.
('no_answer',        'TEXT',     10, 'minutes',     2, 'Cannot log in and save a row. Drivers cannot open tickets, day or night.'),
('copies_stopped',   'TEXT',     60, 'minutes',     1, 'Nothing has reached the NAS. The Sunday 2:00 NAS update is back inside 45 minutes and never reaches 60.'),
('pgwal_full',       'TEXT',     22, 'GB of 32',    1, 'The database stops when /pgwal is full. From 22 GB there are about two days left.'),
('disk_critical',    'TEXT',     95, '% full',      1, 'Photos are trimmed at 85%, so 95% means something is running away.'),
('logins_exhausted', 'TEXT',    235, 'of 240',      2, 'The next phone or screen will be refused.'),
-- ---- MORNING EMAIL --------------------------------------------------------------------------
('disk_high',        'EMAIL',    88, '% full',      1, 'The automatic photo trim at 85% is not keeping up.'),
('pgwal_high',       'EMAIL',    12, 'GB of 32',    1, 'Files for the NAS are piling up.'),
('logins_high',      'EMAIL',   200, 'of 240',      2, 'All pools full comes to 180. Above 200 something is leaking connections.'),
('site_silent',      'EMAIL',    60, 'minutes',     1, 'Gateway not getting through. It stores about nine days, so nothing is lost overnight.'),
('cleanup_blocked',  'EMAIL',    60, 'minutes',     1, 'A forgotten transaction is stopping cleanup. This is what slowed the pilot board.'),
('board_leftovers',  'EMAIL', 50000, 'dead rows',   3, 'Same thing, seen from the dispatch table. Normal is under 25,000.'),
('board_slow',       'EMAIL',   500, 'ms',          3, 'What the dispatchers feel. Normal is a few ms; the pilot reached 4,000.'),
('full_backup_old',  'EMAIL',     8, 'days',        1, 'Saturday''s full backup did not finish.'),
('photos_not_copied','EMAIL',    48, 'hours',       1, 'Photos waiting for their NAS copy. None leave the screen until they have one.'),
('nightly_late',     'EMAIL',    26, 'hours',       1, 'nightly.sh did not finish, or one of its steps failed.'),
('disk_unmeasured',  'EMAIL',    30, 'minutes',     3, 'disk_sample.sh on BISTPG01 has stopped, so the disk alarms are blind.'),
('contract_short',   'EMAIL',     1, 'points',      1, 'Contract points under 99.9% this month ($150 each) unless late readings arrive.'),
('odd_readings',     'EMAIL',     1, 'kinds',       1, 'Readings with an unknown tag id, or dated in the future. Usually a typing slip in a gateway.'),
('tx_age',           'EMAIL', 1000000000, 'transactions', 1, 'Hard stop is near 2.1 billion; this gives about 100 days'' notice.');

CREATE TABLE dba.setting (name text PRIMARY KEY, value text NOT NULL);
INSERT INTO dba.setting VALUES ('watch_gateways_from', '2026-09-01');

CREATE TABLE dba.check_history (
    checked_at timestamptz NOT NULL DEFAULT now(),
    rule       text    NOT NULL,
    reading    numeric,
    bad        boolean NOT NULL,
    detail     text
);
CREATE INDEX ON dba.check_history (checked_at, rule);

CREATE TABLE dba.disk_sample (
    sampled_at timestamptz PRIMARY KEY DEFAULT now(),
    pgdata_pct numeric NOT NULL, pgdata_used_gb numeric NOT NULL, pgdata_free_gb numeric NOT NULL,
    pgwal_used_gb numeric NOT NULL, pgwal_free_gb numeric NOT NULL
);
CREATE TABLE dba.heartbeat (one boolean PRIMARY KEY DEFAULT true CHECK (one), beat_at timestamptz NOT NULL) WITH (fillfactor = 20);
INSERT INTO dba.heartbeat VALUES (true, now());

-- ---------------------------------------------------------------------------------------------
-- The small pieces that read the business tables run with the owner's rights, so the
-- monitor login needs no access to those tables.
-- ---------------------------------------------------------------------------------------------
CREATE FUNCTION dba.can_save() RETURNS boolean LANGUAGE sql SECURITY DEFINER SET search_path = dba, pg_temp AS
$$ UPDATE dba.heartbeat SET beat_at = clock_timestamp() RETURNING true $$;

-- Minutes since the newest reading at each live site (looks back ten days).
CREATE FUNCTION dba.site_lag() RETURNS TABLE (site_code text, site_name text, last_reading timestamptz, minutes numeric)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  SELECT s.site_code, s.site_name, l.ts, round(extract(epoch FROM now() - coalesce(l.ts, now() - interval '10 days')) / 60)
  FROM well_site s
  LEFT JOIN LATERAL (
    SELECT max(x.reading_ts) AS ts
    FROM tag t CROSS JOIN LATERAL (
      SELECT r.reading_ts FROM telemetry_reading r
      WHERE r.tag_id = t.tag_id AND r.reading_ts > now() - interval '10 days' AND r.reading_ts <= now() + interval '10 minutes'
      ORDER BY r.reading_ts DESC LIMIT 1) x
    WHERE t.site_code = s.site_code AND t.status = 'active') l ON true
  WHERE s.status = 'active'
    AND now() >= (SELECT value::timestamptz FROM dba.setting WHERE name = 'watch_gateways_from')
$$;

-- Runs the dispatchers' own query and times it.
CREATE FUNCTION dba.board_ms() RETURNS numeric LANGUAGE plpgsql SECURITY DEFINER SET search_path = public, pg_temp AS $$
DECLARE t0 timestamptz := clock_timestamp();
BEGIN
  PERFORM q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name, d.full_name, q.heartbeat_at
  FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id
       JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id
  WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at;
  RETURN round(extract(epoch FROM clock_timestamp() - t0) * 1000, 1);
END $$;

CREATE FUNCTION dba.oldest_uncopied_photo_hours() RETURNS numeric LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  SELECT round(extract(epoch FROM now() - min(p.stored_at)) / 3600, 1) FROM ticket_photo p
  WHERE p.stored_at > now() - interval '30 days'
    AND NOT EXISTS (SELECT 1 FROM dba.photo_archive a WHERE a.photo_id = p.photo_id)
$$;

CREATE FUNCTION dba.future_readings() RETURNS bigint LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  SELECT count(*) FROM telemetry_reading WHERE reading_ts > now() + interval '1 day'
$$;

-- The last three days of tickets, for the five-minute safety copy on BISTADM01.
CREATE FUNCTION dba.recent_tickets() RETURNS SETOF public.run_ticket LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  SELECT * FROM run_ticket WHERE ticket_id >= coalesce((SELECT max(ticket_id) FROM run_ticket), 0) - 6000
    AND created_at > now() - interval '3 days' ORDER BY ticket_id
$$;

-- ---------------------------------------------------------------------------------------------
-- All checks in one pass. Called by the monitor login (pg_monitor), which may see
-- everybody's sessions. Writes what it found to dba.check_history.
-- ---------------------------------------------------------------------------------------------
CREATE FUNCTION dba.run_checks() RETURNS TABLE (rule text, channel text, in_a_row int, bad boolean, reading numeric, detail text)

… (the rest is in the original file)
```

## monitoring/crontab\_BISTADM01.txt

[Open the file](output/monitoring/crontab_BISTADM01.txt) · text, 1 KB

```
# BISTADM01. Install:  crontab -e  and paste these three lines, as the user whose ~/.pgpass holds the monitor login.
*/5 * * * *     /opt/swddb/monitoring/monitor.sh
0 * * * *       /opt/swddb/monitoring/morning_email.sh
2-57/5 * * * *  /opt/swddb/monitoring/ticket_copy.sh
```

## monitoring/disk\_sample.sh

[Open the file](output/monitoring/disk_sample.sh) · shell script, 1 KB

```
#!/bin/bash
# disk_sample.sh   on BISTPG01, user postgres, every 5 minutes.
# Writes how full the two disks are into dba.disk_sample, where the monitor reads it.
set -u
PGDATA_DISK=${PGDATA_DISK:-/pgdata}; PGWAL_DISK=${PGWAL_DISK:-/pgwal}
read -r du df < <(df -B1 --output=used,avail "$PGDATA_DISK" | tail -1)
read -r wu wf < <(df -B1 --output=used,avail "$PGWAL_DISK"  | tail -1)
psql -X -q -d swdprod -v ON_ERROR_STOP=1 -c "
  INSERT INTO dba.disk_sample (pgdata_pct, pgdata_used_gb, pgdata_free_gb, pgwal_used_gb, pgwal_free_gb)
  VALUES (round(100.0*$du/($du+$df),1), round($du/1073741824.0,1), round($df/1073741824.0,1),
          round($wu/1073741824.0,1), round($wf/1073741824.0,1))"
```

## monitoring/june\_2026\_replay.csv

[Open the file](output/monitoring/june_2026_replay.csv) · CSV table, 3 KB

| when\_central | sent\_as | rule\_or\_contents | what | cleared |
|---|---|---|---|---|
| 2026-06-01 06:00 | EMAIL | all clear |   |   |
| 2026-06-02 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-03 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-04 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-05 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-06 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-07 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-08 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-09 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-10 06:00 | EMAIL | site\_silent; cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-11 06:00 | EMAIL | site\_silent; cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-12 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-13 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-13 21:55 | TEXT | copies\_stopped | Nothing reaching the NAS for an hour | 2026-06-15 07:35 |
| 2026-06-14 06:00 | EMAIL | copies\_stopped; cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-15 06:00 | EMAIL | copies\_stopped; cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-16 06:00 | EMAIL | copies\_stopped |   |   |
| 2026-06-17 06:00 | EMAIL | site\_silent |   |   |
| 2026-06-18 06:00 | EMAIL | site\_silent |   |   |
| 2026-06-19 06:00 | EMAIL | all clear |   |   |
| 2026-06-20 06:00 | EMAIL | all clear |   |   |
| 2026-06-21 06:00 | EMAIL | all clear |   |   |
| 2026-06-22 06:00 | EMAIL | all clear |   |   |
| 2026-06-23 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-24 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-25 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-25 14:25 | TEXT | no\_answer | Database not answering (no June reading exists 14:20-15:30; gateways re-sent their held readings afterwards) | 2026-06-25 15:35 |
| 2026-06-26 06:00 | EMAIL | no\_answer; cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-27 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-28 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-29 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |
| 2026-06-30 06:00 | EMAIL | cleanup\_blocked; board\_leftovers | On BISTPG01 the Excel items would not be there |   |

## monitoring/monitor.sh

[Open the file](output/monitoring/monitor.sh) · shell script, 2 KB

```
#!/bin/bash
# monitor.sh   on BISTADM01, every 5 minutes. It runs there and not on BISTPG01
# because a dead server cannot tell anyone it is dead.
#
# Sends a text only for the rules marked TEXT in dba.alarm_rule (06_monitoring.sql),
# once when the trouble starts and not again until it has cleared. Everything else
# is kept for morning_email.sh.
set -u
DBHOST=${DBHOST:-BISTPG01}; DBNAME=${DBNAME:-swdprod}; DBUSER=${DBUSER:-monitor}
STATE=${STATE:-$HOME/swd_monitor}; TEXTOUT=${TEXTOUT:-/usr/local/bin/textout}
NO_ANSWER_CHECKS=2                      # two failed checks in a row = down 5 to 10 minutes
mkdir -p "$STATE"
exec 9>"$STATE/lock"; flock -n 9 || exit 0
export PGCONNECT_TIMEOUT=10 PGOPTIONS='-c statement_timeout=60000'

now() { TZ=America/Chicago date '+%a %b %d %H:%M'; }
# alarm RULE CHECKS_NEEDED MESSAGE  /  clear RULE
alarm() {
  local f="$STATE/$1" n=0; [ -f "$f.count" ] && n=$(<"$f.count"); n=$((n+1)); echo "$n" >"$f.count"
  if [ "$n" -ge "$2" ] && [ ! -f "$f.texted" ]; then
    local m="BISTINEAU DB: $3"; m=${m:0:140}
    if "$TEXTOUT" "$m"; then now >"$f.texted"; echo "$(date +%s)|$(now)|$m" >>"$STATE/texts.log"; fi
  fi
}
clear_alarm() {
  local f="$STATE/$1"
  [ -f "$f.texted" ] && echo "$(date +%s)|$(now)|cleared: $1 (text was sent $(<"$f.texted"))" >>"$STATE/texts.log"
  rm -f "$f.count" "$f.texted"
}

if [ "$(psql -X -At -h "$DBHOST" -U "$DBUSER" -d "$DBNAME" -c 'SELECT dba.can_save()' 2>"$STATE/last_error")" != t ]; then
  alarm no_answer $NO_ANSWER_CHECKS "The ticket database is not answering, so drivers cannot open tickets. Duane: check BISTPG01 now."
  exit 0
fi
clear_alarm no_answer

if ! out=$(psql -X -At -F '|' -h "$DBHOST" -U "$DBUSER" -d "$DBNAME" -v ON_ERROR_STOP=1 \
      -c "SELECT rule, in_a_row, bad, detail FROM dba.run_checks() WHERE channel = 'TEXT'" 2>"$STATE/last_error"); then
  echo "$(date +%s)|$(now)|the checks themselves failed: $(head -1 "$STATE/last_error")" >>"$STATE/check_errors.log"; exit 1
fi
while IFS='|' read -r rule need bad detail; do
  if [ "$bad" = t ]; then alarm "$rule" "$need" "$detail"; else clear_alarm "$rule"; fi
done <<<"$out"
```

## monitoring/morning\_email.sh

[Open the file](output/monitoring/morning_email.sh) · shell script, 2 KB

```
#!/bin/bash
# morning_email.sh   on BISTADM01. Cron starts it every hour; it sends only in the
# 6 o'clock hour Central, so it is right summer and winter whatever clock the box keeps.
# It goes out EVERY day, all clear or not. If it does not arrive, that is the alarm:
# BISTADM01 itself is down and nobody is watching.      Test:  morning_email.sh now
set -u
[ "$(TZ=America/Chicago date +%H)" = 06 ] || [ "${1:-}" = now ] || exit 0
DBHOST=${DBHOST:-BISTPG01}; DBNAME=${DBNAME:-swdprod}; DBUSER=${DBUSER:-monitor}
STATE=${STATE:-$HOME/swd_monitor}; MAILOUT=${MAILOUT:-/usr/local/bin/mailout}; COPIES=${COPIES:-$HOME/ticket_copies}
export PGCONNECT_TIMEOUT=10 PGOPTIONS='-c statement_timeout=120000'
mkdir -p "$STATE"; since=$(( $(date +%s) - 86400 ))

report=$(psql -X -At -h "$DBHOST" -U "$DBUSER" -d "$DBNAME" -v ON_ERROR_STOP=1 -c 'SELECT * FROM dba.morning_report()' 2>&1) \
  || report="! The database did not answer this morning: ${report%%$'\n'*}"
last_texts=$(awk -F'|' -v s="$since" '$1 >= s {print "  " $2 "  " $3}' "$STATE/texts.log" 2>/dev/null)
errs=$(awk -F'|' -v s="$since" '$1 >= s' "$STATE/check_errors.log" 2>/dev/null | tail -1 | cut -d'|' -f2-)
[ -n "$errs" ] && report="! The monitor had trouble: $errs"$'\n'"$report"
if [ -z "$(find "$COPIES/tickets_latest.csv" -mmin -30 2>/dev/null)" ]; then
  report="! The five-minute ticket copy on BISTADM01 is not running."$'\n'"$report"; fi

n=$(grep -c '^!' <<<"$report")
case $n in 0) subject="Bistineau database: all clear";; 1) subject="Bistineau database: 1 thing to look at";;
           *) subject="Bistineau database: $n things to look at";; esac
{ if [ "$n" -gt 0 ]; then echo "TO LOOK AT"; grep '^!' <<<"$report" | sed 's/^! /  - /'; echo; fi
  echo "TEXTS IN THE LAST 24 HOURS"; echo "${last_texts:-  none}"; echo
  echo "THE NUMBERS"; grep -v '^!' <<<"$report" | sed 's/^/  /'
} | "$MAILOUT" "$subject"
```

## monitoring/ticket\_copy.sh

[Open the file](output/monitoring/ticket_copy.sh) · shell script, 1 KB

```
#!/bin/bash
# ticket_copy.sh   on BISTADM01, every 5 minutes.
# Keeps the last three days of tickets on a second machine. The files going to the NAS
# already hold loss to about 5 minutes; this covers the times the NAS is not there:
# its Sunday 2:00 update, or a weekend like June 13-15.
# Keeps the latest copy and one for each hour of the last day. To use one: ticket_restore.sql
set -u
DBHOST=${DBHOST:-BISTPG01}; DBNAME=${DBNAME:-swdprod}; DBUSER=${DBUSER:-monitor}; COPIES=${COPIES:-$HOME/ticket_copies}
mkdir -p "$COPIES"; umask 077
export PGCONNECT_TIMEOUT=10 PGOPTIONS='-c statement_timeout=60000'
tmp="$COPIES/.new.$$"; trap 'rm -f "$tmp"' EXIT
psql -X -q -h "$DBHOST" -U "$DBUSER" -d "$DBNAME" -v ON_ERROR_STOP=1 \
     -c 'COPY (SELECT * FROM dba.recent_tickets()) TO STDOUT WITH (FORMAT csv, HEADER)' >"$tmp" || exit 1
[ -s "$tmp" ] || exit 1
cp "$tmp" "$COPIES/tickets_hour_$(date -u +%H).csv"
mv "$tmp" "$COPIES/tickets_latest.csv"
```

## monitoring/ticket\_restore.sql

[Open the file](output/monitoring/ticket_restore.sql) · SQL code, 1 KB

```
-- ticket_restore.sql     Only after a restore from the NAS. Puts back any tickets that are in
-- BISTADM01's copy but newer than the restored database. From the folder holding tickets_latest.csv,
-- on BISTPG01 as postgres:     psql -d swdprod -f ticket_restore.sql
\set ON_ERROR_STOP on
BEGIN;
CREATE TEMP TABLE t (LIKE run_ticket INCLUDING DEFAULTS);
\copy t FROM 'tickets_latest.csv' WITH (FORMAT csv, HEADER)
INSERT INTO run_ticket SELECT * FROM t
ON CONFLICT (ticket_id) DO UPDATE
   SET gauge_close_in = excluded.gauge_close_in, net_bbl = excluded.net_bbl,
       unloaded_at = excluded.unloaded_at, status = excluded.status
   WHERE run_ticket.unloaded_at IS NULL AND excluded.unloaded_at IS NOT NULL;
SELECT setval('run_ticket_ticket_id_seq', (SELECT max(ticket_id) FROM run_ticket));
SELECT count(*) AS tickets_in_copy, min(arrived_at) AS oldest, max(arrived_at) AS newest FROM t;
COMMIT;
```

## README\_for\_Duane.txt

[Open the file](output/README_for_Duane.txt) · text, 8 KB

```
BISTPG01 / swdprod: build, schedule, monitor, restore
=====================================================
Tested start to finish on PostgreSQL 16 set up like yours (SQL_ASCII cluster, stock
postgresql.conf with conf.d), including a restore. Nothing needs editing.

1. BUILD  (about a minute; all as OS user postgres on BISTPG01)
---------------------------------------------------------------
Copy this whole folder to /opt/swddb on BISTPG01 and on BISTADM01, readable by the users that
run cron. If it came by email or through Windows, the scripts have lost their "may run" mark, so
on both machines:   chmod +x /opt/swddb/*/*.sh      Then, on BISTPG01 as root:

   cp /opt/swddb/build/00_swdprod.conf /pgdata/16/data/conf.d/
   chown postgres:postgres /pgdata/16/data/conf.d/00_swdprod.conf
   systemctl restart postgresql-16

and as postgres:

   cd /opt/swddb
   psql -d postgres -f build/01_create_database.sql
   psql -d swdprod  -f build/02_tables.sql
   psql -d swdprod  -f build/03_sites_and_tags.sql       Robert's tag list, inside the file
   psql -d swdprod  -f build/04_partitions.sql
   psql -d swdprod  -f build/05_housekeeping.sql
   psql -d swdprod  -f monitoring/06_monitoring.sql
   psql -d swdprod  -f build/07_check_build.sql          every line should say PASS

Each script stops at its first error. 02 to 06 undo themselves if they fail, so fix and rerun that
one. To start over:  dropdb swdprod  and begin again at 01.

2. STRAIGHT AFTER THE BUILD, BEFORE SEPTEMBER 1
-----------------------------------------------
a) TAKE A FULL BACKUP. Your job runs Saturdays and September 1 is a Tuesday. Until a full backup
   exists, the files going to the NAS cannot be restored. The morning email nags until there is one.
b) Network access. Stock pg_hba.conf only lets this server in. You will need lines like
      host  swdprod  ticket_app,dispatch_app   10.20.4.0/24    scram-sha-256
      host  swdprod  rpt_office                10.20.4.0/24    scram-sha-256
      host  swdprod  gateway_ingest            10.60.0.0/16    scram-sha-256
      host  swdprod  monitor                   <BISTADM01>/32  scram-sha-256
   Addresses are read off the pilot's session list; please check them. Then: SELECT pg_reload_conf();
c) ONE GATEWAY TEST, with Robert, by August 7, using one that is not live yet. Version 16 stores passwords as
   SCRAM; the pilot (13) used MD5. The SiteLink firmware is old enough that it may only know MD5.
   If it cannot log in: SET password_encryption='md5'; reset gateway_ingest's password in that
   same session; and use md5 in that one pg_hba line.
d) Who can read and write what is yours to set. The least each login needs:
      GRANT SELECT (tag_id, reading_ts), INSERT ON telemetry_reading TO gateway_ingest;
      GRANT USAGE ON SEQUENCE telemetry_reading_reading_id_seq TO gateway_ingest;
      GRANT SELECT ON run_ticket, well_site, customer, driver TO dispatch_app;
      GRANT SELECT, INSERT, UPDATE, DELETE ON dispatch_queue TO dispatch_app;
      GRANT USAGE ON SEQUENCE dispatch_queue_queue_id_seq TO dispatch_app;
      GRANT SELECT ON ALL TABLES IN SCHEMA public TO ticket_app, rpt_office;
      GRANT INSERT, UPDATE ON customer, hauler, driver, run_ticket, invoice, invoice_line,
            alarm_event, ticket_photo TO ticket_app;
      GRANT USAGE ON ALL SEQUENCES IN SCHEMA public TO ticket_app;
   The gateway does need that SELECT: its ON CONFLICT will not run without it.
   Grants on telemetry_reading and ticket_photo cover every month. The monitor login is done.
e) The Excel PC (10.20.4.31). In its PostgreSQL ODBC data source, Datasource options, untick
   "Use Declare/Fetch". In DBeaver on 10.20.4.44, set the connection to Auto-commit.
f) Cron: scheduled/crontab_BISTPG01.txt and monitoring/crontab_BISTADM01.txt. monitor's .pgpass
   on BISTADM01 must match host BISTPG01, database swdprod. Try  monitoring/morning_email.sh now
g) WAL and backups on the NAS are yours to clear out. Keep at least the last two good full backups
   and every WAL file since the older of them. By 2029 one full backup is about 780 GB, so
   three of them, photos and WAL come to a little over 3 TB of your 6.
h) Time the Saturday backup now and then. It has from 22:00 until the NAS reboots at 2:00, which
   by 2029 means about 55 MB/s.

3. WHAT RUNS BY ITSELF
----------------------
BISTPG01   nightly.sh 3:30 Central: photos to NAS, old readings cleared, photo trim above 85% disk,
           contract count, monthly index repack, Sunday tidy. Log: /var/lib/pgsql/swddb_nightly.log
           disk_sample.sh every 5 min
BISTADM01  monitor.sh every 5 min (texts), ticket_copy.sh every 5 min, morning_email.sh 6:00 Central
june_2026_replay.csv is what these rules would have sent on the pilot's June readings.
All alarm levels are in one table:   SELECT * FROM dba.alarm_rule;
To change one:   UPDATE dba.alarm_rule SET level = 70 WHERE rule = 'copies_stopped';
Contract position any time:   SELECT * FROM dba.contract_month ORDER BY month DESC, pct_held;
Find an archived photo:   SELECT file_path FROM dba.photo_archive WHERE ticket_no = 'BWD-26-012345';

4. PLEASE LEAVE BEHIND ON THE PILOT
-----------------------------------
The Monday restart, the Wednesday REINDEX and the May autovacuum settings. Your log shows vacuum
running every 15 seconds and finding 1.1 million rows "dead but not yet removable, oldest xmin
658888529". That number belongs to one session: pid 2391, rpt_office, psqlODBC, 10.20.4.31, a
cursor opened Monday 7:41 and never closed. Vacuum may not remove anything newer than the oldest
open snapshot, however often it runs. June 16-21, with no such session, the dead rows stayed under
1,000 all week on the same settings. (The DBeaver session is open too, but holds no snapshot.)
On BISTPG01 the server closes such a session after 10 minutes. To see one by hand:
   SELECT pid, usename, client_addr, state, xact_start FROM pg_stat_activity
   WHERE backend_xmin IS NOT NULL ORDER BY xact_start;
Three of the pilot's settings no longer exist in 16 and would stop it starting: stats_temp_directory,
vacuum_cleanup_index_scale_factor, vacuum_defer_cleanup_age.

5. IF THE NAS STOPS TAKING FILES
--------------------------------
Nothing stops. WAL collects on /pgwal at about 4.5 GB a day with all 56 sites, so 32 GB lasts
about six days: longer than a Friday-to-Tuesday weekend, if it was not already behind. You get a text at 60
minutes and another at 22 GB. Fix the NAS or push_wal.sh and it catches up alone. Never delete
anything in /pgwal, and never point archive_command at something that says yes without copying.

6. RESTORE  (please rehearse once in August, on any machine with the space)
---------------------------------------------------------------------------
   1. Unpack the latest full backup into an empty data directory (conf.d comes with it).
   2. Add to postgresql.conf:   restore_command = 'cp /mnt/nas/<your WAL folder>/%f %p'
      and turn archiving off for the rehearsal: archive_mode = off
   3. touch recovery.signal in the data directory, start PostgreSQL, wait for
      "database system is ready to accept connections".
   4. For tickets newer than the last WAL file, copy ticket_copies/tickets_latest.csv from BISTADM01
      and, from the folder it is in:  psql -d swdprod -f /opt/swddb/monitoring/ticket_restore.sql
Bringing back about 780 GB takes 2 to 3 hours at full gigabit speed, plus replay of up to a week of WAL.

7. TAGS  (Robert sends the line, anyone with the postgres login runs it)
------------------------------------------------------------------------
   SELECT dba.add_tag(1823, 'FR01', 'PMP_AMPS', 'Pump motor current (new sensor)', 'A', 5);
   SELECT dba.retire_tag(1034, '2026-10-15');            last day it was used
   SELECT dba.site_goes_live('HE56', '2026-12-01');      first full day, one of the ten planned sites
add_tag decides 90 days or 36 months from the point code; anything it does not recognise is kept 36.
```

## scheduled/crontab\_BISTPG01.txt

[Open the file](output/scheduled/crontab_BISTPG01.txt) · text, 1 KB

```
# BISTPG01. Install as user postgres:  crontab -e  and paste these lines.
# The server clock is UTC; CRON_TZ makes cron follow Central, summer and winter.
CRON_TZ=America/Chicago
30 3 * * *     /opt/swddb/scheduled/nightly.sh >> /var/lib/pgsql/swddb_nightly.log 2>&1
*/5 * * * *    /opt/swddb/monitoring/disk_sample.sh
```

## scheduled/nightly.sh

[Open the file](output/scheduled/nightly.sh) · shell script, 5 KB

```
#!/bin/bash
# nightly.sh   on BISTPG01, user postgres, 3:30 in the morning Central, every day.
# (After the Sunday 2:00 NAS update, before the 5:30 shift change.)
#   1. copy new photos to the NAS
#   2. clear readings past their keeping time (pump/tank/battery 90 days, contract 36 months)
#   3. if the data disk is over 85%, take the oldest month of photos off the screen,
#      never one with a photo under six months old or without a checked NAS copy
#   4. count contract readings, yesterday and the nine days before
#   5. on the 12th to 20th: repack last month's contract index (saves ~2 GB a month)
#   6. Sundays: refresh photo statistics; drop monitor history over 180 days old
# Each step is logged in dba.job_log. A failed step shows up in the morning email.
# By hand:  nightly.sh      Safe to run twice.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
export DB=${DB:-swdprod} NAS=${NAS:-/mnt/nas}; DEST=${DEST:-$NAS/photo_archive}
PGDATA_DISK=${PGDATA_DISK:-/pgdata}; PHOTO_TRIM_PCT=${PHOTO_TRIM_PCT:-85}
exec 9>"/tmp/swddb_nightly.$(id -u).lock"; flock -n 9 || { echo "already running"; exit 0; }
q() { psql -X -q -At -d "$DB" -v ON_ERROR_STOP=1 "$@"; }
allok=true
step() {  # step NAME COMMAND...
  local name=$1 out ok=true; shift
  out=$("$@" 2>&1) || { ok=false; allok=false; }
  out=${out//$'\n'/ | }
  printf '%s  %-15s ok=%s  %s\n' "$(TZ=America/Chicago date '+%F %T')" "$name" "$ok" "$out"
  q -v job="$name" -v ok="$ok" -v d="${out:0:1000}" <<<"INSERT INTO dba.job_log (job, ok, detail) VALUES (:'job', :'ok', :'d');" || allok=false
}
pct() { df -B1 --output=used,avail "$PGDATA_DISK" | awk 'NR==2 {printf "%.1f", 100*$1/($1+$2)}'; }
over() { awk -v a="$1" -v b="$PHOTO_TRIM_PCT" 'BEGIN {exit !(a > b)}'; }

trim_photos() {
  local p piece month want have removed=0
  p=$(pct)
  while over "$p"; do
    IFS='|' read -r piece month < <(q -c "SELECT piece, month_start FROM dba.next_photo_month()") || true
    [ -n "${piece:-}" ] || { echo "disk at $p% but no photo month may be removed yet"; return 1; }
    # look at the NAS itself, not just our own list
    mountpoint -q "$NAS" || { echo "NAS not mounted, nothing removed"; return 1; }
    want=$(q -c "SELECT a.file_path || ' ' || a.bytes FROM $piece p JOIN dba.photo_archive a USING (photo_id)" | sort)
    have=$(cut -d/ -f1-2 <<<"$want" | sort -u | while read -r ym; do find "$DEST/$ym" -name '*.jpg' -printf '%P %s\n' | sed "s#^#$ym/#"; done | sort)
    [ -n "$want" ] && [ -z "$(comm -23 <(echo "$want") <(echo "$have"))" ] \
      || { echo "some $month photos are missing or damaged on the NAS, nothing removed"; return 1; }
    q -c "SELECT dba.remove_photo_month('$piece')" || return 1
    removed=$((removed+1)); piece=''; sleep "${TRIM_PAUSE:-5}"; p=$(pct)
  done
  echo "disk at $p%, $removed month(s) removed"
}

repack() {
  local d piece; d=$(TZ=America/Chicago date +%-d)
  [ "${FORCE_REPACK:-}" ] || { [ "$d" -ge 12 ] && [ "$d" -le 20 ]; } || { echo "not due"; return 0; }
  # leave it for tomorrow if files are not reaching the NAS: this writes about 2 GB of them
  [ "$(q -c "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'")" -lt 20 ] || { echo "waiting for the NAS to catch up"; return 0; }
  q -c "SELECT format('DROP INDEX IF EXISTS %s', indexrelid::regclass) FROM pg_index WHERE NOT indisvalid AND indexrelid::regclass::text ~ '_ccnew' " | q || return 1
  piece=$(q -c "SELECT i.indexrelid::regclass FROM dba.month_piece m JOIN pg_index i ON i.indrelid = m.piece AND i.indisprimary
                JOIN pg_class c ON c.oid = i.indexrelid
                WHERE m.kind = 'contract' AND m.has_rows AND m.month_end + 11 <= (now() AT TIME ZONE 'America/Chicago')::date
                  AND NOT coalesce(c.reloptions @> '{fillfactor=100}', false) ORDER BY m.month_start LIMIT 1")
  [ -n "$piece" ] || { echo "already done"; return 0; }
  q -c "ALTER INDEX $piece SET (fillfactor = 100)" || return 1
  if q -c "REINDEX INDEX CONCURRENTLY $piece"; then echo "repacked $piece"
  else q -c "ALTER INDEX $piece RESET (fillfactor)"; return 1; fi
}

step "photo copy"      "$HERE/photo_copy.sh"
step "clear old data"  q -c "SELECT dba.expire_readings()"
step "photo trim"      trim_photos
step "contract count"  q -c "SELECT dba.count_contract_readings()"
step "index repack"    repack
if [ "$(TZ=America/Chicago date +%u)" = 7 ]; then
  step "weekly tidy"   q -c "ANALYZE ticket_photo" \
                         -c "DELETE FROM dba.check_history WHERE checked_at < now() - interval '180 days'" \
                         -c "DELETE FROM dba.job_log WHERE finished_at < now() - interval '2 years'"
fi
$allok && q -c "INSERT INTO dba.job_log (job, ok, detail) VALUES ('nightly', true, 'all steps done')"
$allok
```

## scheduled/photo\_copy.sh

[Open the file](output/scheduled/photo_copy.sh) · shell script, 3 KB

```
#!/bin/bash
# photo_copy.sh   called by nightly.sh on BISTPG01, user postgres.
# Writes every new ticket photo to the NAS as an ordinary .jpg named by ticket number:
#    /mnt/nas/photo_archive/2026/09/15/BWD-26-012345_open_8812.jpg
# reads it back, compares fingerprints, and only then records it in dba.photo_archive.
# Nothing here ever deletes from the NAS: Exhibit C-5 needs 36 months.
set -u -o pipefail
NAS=${NAS:-/mnt/nas}; DEST=${DEST:-$NAS/photo_archive}; DB=${DB:-swdprod}
BATCH=${BATCH:-500}
die() { echo "$*" >&2; exit 1; }
# If the NAS is not mounted, /mnt/nas is just an empty folder on the system disk. Do not fill it.
mountpoint -q "$NAS" || die "NAS is not mounted at $NAS"
[ -d "$DEST" ] && [ -w "$DEST" ] || die "$DEST is missing or not writable"
work=$(mktemp -d) || die "no temp space"; trap 'rm -rf "$work"' EXIT
total=0 bad=0 last=0
while :; do
  psql -X -q -d "$DB" -v ON_ERROR_STOP=1 -c "COPY (
     SELECT p.photo_id, to_char(p.stored_at AT TIME ZONE 'America/Chicago', 'YYYY/MM/DD'),
            regexp_replace(t.ticket_no || '_' || p.kind, '[^A-Za-z0-9_-]', '-', 'g') || '_' || p.photo_id || '.jpg',
            encode(sha256(p.jpeg), 'hex'), translate(encode(p.jpeg, 'base64'), E'\n', '')
     FROM ticket_photo p JOIN run_ticket t USING (ticket_id)
     WHERE p.photo_id > $last AND NOT EXISTS (SELECT 1 FROM dba.photo_archive a WHERE a.photo_id = p.photo_id)
     ORDER BY p.photo_id LIMIT $BATCH) TO STDOUT" >"$work/batch" || die "could not read photos from the database"
  [ -s "$work/batch" ] || break
  : >"$work/done"
  while IFS=$'\t' read -r id dir name sha b64; do
    last=$id
    mkdir -p "$DEST/$dir" || die "cannot write to $DEST/$dir"
    if base64 -d <<<"$b64" >"$DEST/$dir/.$name.part" && mv -f "$DEST/$dir/.$name.part" "$DEST/$dir/$name" \
       && [ "$(sha256sum <"$DEST/$dir/$name" | cut -d' ' -f1)" = "$sha" ]; then
      printf '%s\t%s\t%s\n' "$id" "$dir/$name" "$sha" >>"$work/done"; total=$((total+1))
    else bad=$((bad+1)); echo "photo $id did not copy cleanly" >&2; fi
  done <"$work/batch"
  psql -X -q -d "$DB" -v ON_ERROR_STOP=1 <<SQL || die "could not record the copied photos"
CREATE TEMP TABLE c (photo_id bigint, file_path text, sha256 text);
\copy c FROM '$work/done'
INSERT INTO dba.photo_archive (photo_id, ticket_id, ticket_no, kind, taken_at, stored_at, file_path, bytes, sha256)
SELECT p.photo_id, p.ticket_id, t.ticket_no, p.kind, p.taken_at, p.stored_at, c.file_path, octet_length(p.jpeg), c.sha256
FROM c JOIN ticket_photo p USING (photo_id) JOIN run_ticket t USING (ticket_id) ON CONFLICT DO NOTHING;
SQL
done
echo "$total photos copied, $bad failed"
[ "$bad" -eq 0 ]
```
