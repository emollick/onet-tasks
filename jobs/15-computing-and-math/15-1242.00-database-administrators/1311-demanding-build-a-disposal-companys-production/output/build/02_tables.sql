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
);

-- Contract readings held, per tag per Central day. Recounted nightly for ten days
-- (the Exhibit C-4 late window), then frozen.
CREATE TABLE dba.reading_day (
    reading_day date    NOT NULL,
    tag_id      integer NOT NULL,
    expected    integer NOT NULL,
    held        integer NOT NULL,
    counted_at  timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (reading_day, tag_id)
);

-- Where each photo went on the NAS. Stays after the photo leaves the screen.
CREATE TABLE dba.photo_archive (
    photo_id  bigint PRIMARY KEY,
    ticket_id bigint NOT NULL,
    ticket_no varchar(16) NOT NULL,
    kind      varchar(10),
    taken_at  timestamptz,
    stored_at timestamptz NOT NULL,
    file_path text   NOT NULL,
    bytes     integer NOT NULL,
    sha256    text   NOT NULL,
    copied_at timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX ON dba.photo_archive (ticket_no);

CREATE TABLE dba.job_log (
    run_id      bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    job         text NOT NULL,
    finished_at timestamptz NOT NULL DEFAULT clock_timestamp(),
    ok          boolean NOT NULL,
    detail      text
);
COMMIT;
RESET ROLE;
\echo '02 done: tables created.'
