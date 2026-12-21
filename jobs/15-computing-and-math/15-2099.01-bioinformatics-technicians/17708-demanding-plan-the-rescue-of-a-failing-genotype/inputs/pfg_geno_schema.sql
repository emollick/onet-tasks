--
-- PostgreSQL database dump (schema only)
--
-- Dumped from database version 14.2
-- Dumped by pg_dump version 14.2
-- host: kr-bio-db02   db: pfg_geno   pulled: 2026-11-12 14:06 HST  dhuang

SET statement_timeout = 0;
SET lock_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SET check_function_bodies = false;
SET client_min_messages = warning;

CREATE SCHEMA geno;
ALTER SCHEMA geno OWNER TO geno_owner;
CREATE SCHEMA ops;
ALTER SCHEMA ops OWNER TO geno_owner;

CREATE EXTENSION IF NOT EXISTS pg_stat_statements WITH SCHEMA public;

CREATE TYPE geno.batch_state AS ENUM ('RECEIVED','LOADING','COMPLETE','CANCELLED');

SET default_tablespace = '';
SET default_table_access_method = heap;

CREATE TABLE geno.nursery (
    nursery_id   integer NOT NULL,
    code         text NOT NULL,
    site         text NOT NULL,
    season       text NOT NULL,
    CONSTRAINT nursery_pkey PRIMARY KEY (nursery_id)
);

CREATE TABLE geno.family (
    family_id    integer NOT NULL,
    nursery_id   integer NOT NULL REFERENCES geno.nursery(nursery_id),
    pedigree     text NOT NULL,
    generation   text NOT NULL,
    trait_stack  text,
    CONSTRAINT family_pkey PRIMARY KEY (family_id)
);

CREATE TABLE geno.panel (
    panel_id     smallint NOT NULL,
    panel_code   text NOT NULL,
    n_markers    integer NOT NULL,
    CONSTRAINT panel_pkey PRIMARY KEY (panel_id)
);

CREATE TABLE geno.marker (
    marker_id    integer NOT NULL,
    marker_name  text NOT NULL,
    chrom        smallint NOT NULL,
    pos_bp       integer NOT NULL,
    allele_a     character(1) NOT NULL,
    allele_b     character(1) NOT NULL,
    assembly     text DEFAULT 'B73 RefGen_v5' NOT NULL,
    CONSTRAINT marker_pkey PRIMARY KEY (marker_id)
);

CREATE TABLE geno.panel_marker (
    panel_id     smallint NOT NULL REFERENCES geno.panel(panel_id),
    marker_id    integer NOT NULL REFERENCES geno.marker(marker_id),
    CONSTRAINT panel_marker_pkey PRIMARY KEY (panel_id, marker_id)
);

CREATE TABLE geno.batch (
    batch_id     integer NOT NULL,
    batch_ref    text NOT NULL,
    panel_id     smallint NOT NULL REFERENCES geno.panel(panel_id),
    received_at  timestamp with time zone NOT NULL,
    state        geno.batch_state NOT NULL,
    CONSTRAINT batch_pkey PRIMARY KEY (batch_id),
    CONSTRAINT batch_batch_ref_key UNIQUE (batch_ref)
);

CREATE TABLE geno.plate (
    plate_id     integer NOT NULL,
    barcode      text NOT NULL,
    batch_id     integer NOT NULL REFERENCES geno.batch(batch_id),
    CONSTRAINT plate_pkey PRIMARY KEY (plate_id),
    CONSTRAINT plate_barcode_key UNIQUE (barcode)
);

CREATE TABLE geno.sample (
    sample_id    integer NOT NULL,
    plate_id     integer NOT NULL REFERENCES geno.plate(plate_id),
    well         character(3) NOT NULL,
    family_id    integer NOT NULL REFERENCES geno.family(family_id),
    row_tag      text,
    punched_on   date,
    CONSTRAINT sample_pkey PRIMARY KEY (sample_id),
    CONSTRAINT sample_plate_well_key UNIQUE (plate_id, well)
);

--
-- genotype calls: one row per sample x marker, list-partitioned by calendar year of load
--
CREATE SEQUENCE geno.geno_call_call_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 100;
ALTER TABLE geno.geno_call_call_id_seq OWNER TO geno_owner;

CREATE TABLE geno.geno_call (
    call_id      integer DEFAULT nextval('geno.geno_call_call_id_seq'::regclass) NOT NULL,
    sample_id    integer NOT NULL,
    marker_id    integer NOT NULL,
    family_id    integer NOT NULL,
    batch_id     integer NOT NULL,
    gt           smallint NOT NULL,
    gq           smallint,
    dp           smallint,
    load_year    smallint NOT NULL,
    called_at    timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT geno_call_call_id_check CHECK ((call_id > 0)),
    CONSTRAINT geno_call_gt_check CHECK ((gt = ANY (ARRAY[-1, 0, 1, 2])))
)
PARTITION BY LIST (load_year);
ALTER TABLE geno.geno_call OWNER TO geno_owner;
ALTER SEQUENCE geno.geno_call_call_id_seq OWNED BY geno.geno_call.call_id;

CREATE TABLE geno.geno_call_2023 PARTITION OF geno.geno_call FOR VALUES IN ('2023');
ALTER TABLE geno.geno_call_2023 OWNER TO geno_owner;
CREATE TABLE geno.geno_call_2024 PARTITION OF geno.geno_call FOR VALUES IN ('2024');
ALTER TABLE geno.geno_call_2024 OWNER TO geno_owner;
CREATE TABLE geno.geno_call_2025 PARTITION OF geno.geno_call FOR VALUES IN ('2025');
ALTER TABLE geno.geno_call_2025 OWNER TO geno_owner;
CREATE TABLE geno.geno_call_2026 PARTITION OF geno.geno_call FOR VALUES IN ('2026');
ALTER TABLE geno.geno_call_2026 OWNER TO geno_owner;
CREATE TABLE geno.geno_call_2027 PARTITION OF geno.geno_call FOR VALUES IN ('2027');
ALTER TABLE geno.geno_call_2027 OWNER TO geno_owner;

ALTER TABLE ONLY geno.geno_call_2023 ADD CONSTRAINT geno_call_2023_pkey PRIMARY KEY (call_id, load_year);
ALTER TABLE ONLY geno.geno_call_2023 ADD CONSTRAINT geno_call_2023_sample_marker_key UNIQUE (sample_id, marker_id, load_year);
CREATE INDEX geno_call_2023_family_marker_ix ON geno.geno_call_2023 USING btree (family_id, marker_id) INCLUDE (sample_id, gt, load_year);
CREATE INDEX geno_call_2023_batch_ix ON geno.geno_call_2023 USING btree (batch_id);
ALTER TABLE ONLY geno.geno_call_2024 ADD CONSTRAINT geno_call_2024_pkey PRIMARY KEY (call_id, load_year);
ALTER TABLE ONLY geno.geno_call_2024 ADD CONSTRAINT geno_call_2024_sample_marker_key UNIQUE (sample_id, marker_id, load_year);
CREATE INDEX geno_call_2024_family_marker_ix ON geno.geno_call_2024 USING btree (family_id, marker_id) INCLUDE (sample_id, gt, load_year);
CREATE INDEX geno_call_2024_batch_ix ON geno.geno_call_2024 USING btree (batch_id);
ALTER TABLE ONLY geno.geno_call_2025 ADD CONSTRAINT geno_call_2025_pkey PRIMARY KEY (call_id, load_year);
ALTER TABLE ONLY geno.geno_call_2025 ADD CONSTRAINT geno_call_2025_sample_marker_key UNIQUE (sample_id, marker_id, load_year);
CREATE INDEX geno_call_2025_family_marker_ix ON geno.geno_call_2025 USING btree (family_id, marker_id) INCLUDE (sample_id, gt, load_year);
CREATE INDEX geno_call_2025_batch_ix ON geno.geno_call_2025 USING btree (batch_id);
ALTER TABLE ONLY geno.geno_call_2026 ADD CONSTRAINT geno_call_2026_pkey PRIMARY KEY (call_id, load_year);
ALTER TABLE ONLY geno.geno_call_2026 ADD CONSTRAINT geno_call_2026_sample_marker_key UNIQUE (sample_id, marker_id, load_year);
CREATE INDEX geno_call_2026_family_marker_ix ON geno.geno_call_2026 USING btree (family_id, marker_id) INCLUDE (sample_id, gt, load_year);
CREATE INDEX geno_call_2026_batch_ix ON geno.geno_call_2026 USING btree (batch_id);
CREATE INDEX geno_call_2026_called_at_brin ON geno.geno_call_2026 USING brin (called_at);
-- INVALID: CREATE UNIQUE INDEX geno_call_2026_sample_marker_key_ccnew ON geno.geno_call_2026 USING btree (sample_id, marker_id, load_year);
ALTER TABLE ONLY geno.geno_call_2027 ADD CONSTRAINT geno_call_2027_pkey PRIMARY KEY (call_id, load_year);
ALTER TABLE ONLY geno.geno_call_2027 ADD CONSTRAINT geno_call_2027_sample_marker_key UNIQUE (sample_id, marker_id, load_year);
CREATE INDEX geno_call_2027_family_marker_ix ON geno.geno_call_2027 USING btree (family_id, marker_id) INCLUDE (sample_id, gt, load_year);
CREATE INDEX geno_call_2027_batch_ix ON geno.geno_call_2027 USING btree (batch_id);

CREATE TABLE geno.geno_call_override (
    call_id      integer NOT NULL,
    load_year    smallint NOT NULL,
    old_gt       smallint NOT NULL,
    new_gt       smallint NOT NULL,
    reason       text NOT NULL,
    entered_by   text NOT NULL,
    entered_at   timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT geno_call_override_pkey PRIMARY KEY (call_id, load_year, entered_at)
);
COMMENT ON TABLE geno.geno_call_override IS 'breeder corrections, keyed on call_id; applied by the recaller';

CREATE TABLE geno.call_intensity (
    sample_id    integer NOT NULL,
    marker_block smallint NOT NULL,
    x_raw        real[] NOT NULL,
    y_raw        real[] NOT NULL,
    loaded_at    timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT call_intensity_pkey PRIMARY KEY (sample_id, marker_block)
);

CREATE UNLOGGED TABLE geno.stg_call (
    plate_barcode text, well text, marker_name text, gt_raw text, gq real, dp integer
);

CREATE TABLE ops.recall_queue (
    batch_id     integer NOT NULL,
    queued_at    timestamp with time zone DEFAULT now() NOT NULL,
    done_at      timestamp with time zone
);

CREATE TABLE ops.export_state (
    feed          text NOT NULL,
    run_at        timestamp with time zone NOT NULL,
    last_call_id  integer NOT NULL,
    rows_sent     bigint NOT NULL,
    file_name     text NOT NULL,
    CONSTRAINT export_state_pkey PRIMARY KEY (feed, run_at)
);
COMMENT ON TABLE ops.export_state IS 'high-water mark for the nightly PFG delta feed';

CREATE VIEW geno.v_family_call AS
 SELECT c.family_id, c.marker_id, c.sample_id, c.gt
   FROM geno.geno_call c
  WHERE c.load_year = 2026;

GRANT USAGE ON SCHEMA geno TO krslims_loader, recaller, pfg_select, pfg_export;
GRANT SELECT ON ALL TABLES IN SCHEMA geno TO pfg_select, pfg_export;
GRANT SELECT, INSERT, UPDATE ON geno.geno_call TO krslims_loader, recaller;
GRANT SELECT, INSERT ON ops.export_state TO pfg_export;

-- roles with non-default settings (pg_dumpall --globals-only, trimmed)
ALTER ROLE ops_maint SET statement_timeout TO '4h';
ALTER ROLE pfg_select SET work_mem TO '128MB';

--
-- PostgreSQL database dump complete
--
