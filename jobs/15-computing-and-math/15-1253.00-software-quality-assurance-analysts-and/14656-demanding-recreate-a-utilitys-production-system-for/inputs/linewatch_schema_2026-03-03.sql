--
-- PostgreSQL database dump  (schema only, owners/ACLs stripped)
-- Dumped from database version 15.6
-- aec-db01  linewatch   2026-03-03 10:41
--
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;

CREATE SCHEMA lw;

CREATE TYPE lw.meter_state AS ENUM ('ON','OFF','MOMENTARY','UNKNOWN');
CREATE TYPE lw.outage_state AS ENUM ('PREDICTED','CONFIRMED','ASSIGNED','PARTIAL','RESTORED','CANCELLED');

CREATE TABLE lw.substation (
    substation_code  char(3)      PRIMARY KEY,
    name             varchar(40)  NOT NULL,
    kv_high          numeric(5,1) NOT NULL,
    lat              numeric(9,6) NOT NULL,
    lon              numeric(9,6) NOT NULL
);

CREATE TABLE lw.feeder (
    feeder_id        integer      PRIMARY KEY,
    substation_code  char(3)      NOT NULL REFERENCES lw.substation,
    feeder_name      varchar(24)  NOT NULL,
    breaker_no       varchar(12)  NOT NULL,
    phase_config     char(3)      NOT NULL DEFAULT 'ABC'
);

CREATE TABLE lw.device (
    device_id        integer      PRIMARY KEY,
    feeder_id        integer      NOT NULL REFERENCES lw.feeder,
    parent_device_id integer      REFERENCES lw.device,
    device_type      varchar(12)  NOT NULL,   -- BREAKER RECLOSER FUSE XFMR
    pole_tag         varchar(16)  NOT NULL
);
CREATE INDEX device_parent_ix ON lw.device (parent_device_id);
CREATE INDEX device_feeder_ix ON lw.device (feeder_id);

CREATE TABLE lw.service_point (
    service_id       integer      PRIMARY KEY,
    device_id        integer      NOT NULL REFERENCES lw.device,   -- serving transformer
    member_no        varchar(10)  NOT NULL,
    member_name      varchar(60)  NOT NULL,
    service_addr     varchar(90)  NOT NULL,
    phone            varchar(14),
    email            varchar(80),
    text_opt_in      boolean      NOT NULL DEFAULT false,
    medical_flag     boolean      NOT NULL DEFAULT false,
    lat              numeric(9,6) NOT NULL,
    lon              numeric(9,6) NOT NULL
);
CREATE INDEX service_device_ix ON lw.service_point (device_id);
CREATE INDEX service_phone_ix  ON lw.service_point (phone);
CREATE UNIQUE INDEX service_member_ix ON lw.service_point (member_no, service_id);

CREATE TABLE lw.meter (
    meter_id         bigint       PRIMARY KEY,
    service_id       integer      NOT NULL UNIQUE REFERENCES lw.service_point,
    meter_serial     varchar(16)  NOT NULL UNIQUE,   -- what the head-end sends
    is_ami           boolean      NOT NULL,
    installed_on     date         NOT NULL
);

CREATE TABLE lw.meter_status (
    meter_id         bigint       PRIMARY KEY REFERENCES lw.meter,
    state            lw.meter_state NOT NULL DEFAULT 'UNKNOWN',
    state_since      timestamptz  NOT NULL,
    last_event_type  varchar(20),
    last_event_ts    timestamptz,
    last_voltage     real,
    rssi_dbm         smallint,
    event_seq        bigint       NOT NULL DEFAULT 0,
    outage_id        bigint,
    note             varchar(80)
);

CREATE TABLE lw.ami_event (
    event_id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    meter_id         bigint       NOT NULL,
    event_type       varchar(20)  NOT NULL,   -- LAST_GASP POWER_UP MOMENTARY TAMPER HEARTBEAT
    event_ts         timestamptz  NOT NULL,
    received_ts      timestamptz  NOT NULL DEFAULT now(),
    voltage          real,
    raw              jsonb
);
CREATE INDEX ami_event_meter_ts_ix ON lw.ami_event (meter_id, event_ts DESC);
CREATE INDEX ami_event_received_ix ON lw.ami_event (received_ts);

CREATE TABLE lw.outage (
    outage_id        bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    device_id        integer      NOT NULL REFERENCES lw.device,
    state            lw.outage_state NOT NULL,
    started_at       timestamptz  NOT NULL,
    restored_at      timestamptz,
    cause_code       varchar(8),
    members_out      integer      NOT NULL DEFAULT 0,
    crew_id          smallint
);
CREATE INDEX outage_open_ix ON lw.outage (started_at) WHERE restored_at IS NULL;

CREATE TABLE lw.outage_service (
    outage_id        bigint       NOT NULL REFERENCES lw.outage,
    service_id       integer      NOT NULL REFERENCES lw.service_point,
    off_at           timestamptz  NOT NULL,
    on_at            timestamptz,
    PRIMARY KEY (outage_id, service_id)
);
CREATE INDEX outage_service_svc_ix ON lw.outage_service (service_id);

CREATE TABLE lw.call_report (
    call_id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    service_id       integer      REFERENCES lw.service_point,
    channel          varchar(8)   NOT NULL,   -- IVR PORTAL AGENT
    phone            varchar(14),
    reported_at      timestamptz  NOT NULL DEFAULT now(),
    comment          text
);
CREATE INDEX call_report_time_ix ON lw.call_report (reported_at);

CREATE TABLE lw.notification_log (
    notification_id  bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    service_id       integer      NOT NULL,
    outage_id        bigint,
    phone            varchar(14)  NOT NULL,
    body             varchar(320) NOT NULL,
    queued_at        timestamptz  NOT NULL DEFAULT now(),
    sent_at          timestamptz,
    gateway_status   smallint,
    attempts         smallint     NOT NULL DEFAULT 0
);
CREATE INDEX notification_unsent_ix ON lw.notification_log (queued_at) WHERE sent_at IS NULL;
CREATE INDEX notification_service_ix ON lw.notification_log (service_id, queued_at DESC);

CREATE TABLE lw.crew_position (
    crew_id          smallint     NOT NULL,
    reported_at      timestamptz  NOT NULL,
    lat              numeric(9,6) NOT NULL,
    lon              numeric(9,6) NOT NULL,
    PRIMARY KEY (crew_id, reported_at)
);

CREATE TABLE lw.audit_log (
    audit_id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    at               timestamptz  NOT NULL DEFAULT now(),
    actor            varchar(40)  NOT NULL,
    action           varchar(40)  NOT NULL,
    entity           varchar(40),
    entity_id        bigint,
    before           jsonb,
    after            jsonb
);
CREATE INDEX audit_log_at_ix ON lw.audit_log (at);

CREATE TABLE lw.interval_read (
    meter_id         bigint       NOT NULL,
    read_ts          timestamptz  NOT NULL,
    kwh              real         NOT NULL,
    volts            real,
    quality          smallint     NOT NULL DEFAULT 0,
    PRIMARY KEY (meter_id, read_ts)
) PARTITION BY RANGE (read_ts);

-- partitions: one per calendar month, named lw.interval_read_YYYYMM, 36 kept.
-- (pg_dump wrote all 36 out; trimmed here to two, the rest are identical apart from the dates)
CREATE TABLE lw.interval_read_202602 PARTITION OF lw.interval_read
    FOR VALUES FROM ('2026-02-01 00:00:00-07') TO ('2026-03-01 00:00:00-07');
CREATE TABLE lw.interval_read_202603 PARTITION OF lw.interval_read
    FOR VALUES FROM ('2026-03-01 00:00:00-07') TO ('2026-04-01 00:00:00-07');

CREATE TABLE lw.feeder_usage_daily (
    feeder_id        integer      NOT NULL,
    usage_date       date         NOT NULL,
    kwh_total        numeric(14,2) NOT NULL,
    kw_peak          numeric(12,2),
    meters_reporting integer      NOT NULL,
    PRIMARY KEY (feeder_id, usage_date)
);
--
-- end of dump
--
