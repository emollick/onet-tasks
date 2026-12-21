-- =============================================================================
-- db02_role_table_settings.sql    krh-db02, database herdlab, PostgreSQL 16
--
-- Role and table settings under IT-DB-04 rev 3. The arithmetic for every value
-- is in db02_parameter_sheet.xlsx.
--
-- Run AFTER the restore, as postgres on db02:
--     sudo -u postgres psql -f db02_role_table_settings.sql
--
-- Safe to run again: every statement sets a value, none adds to one. It all goes
-- in as one transaction, so if anything fails, nothing has changed. No restart.
-- The fillfactor settings already on some tables are left as they are.
-- =============================================================================

\set ON_ERROR_STOP on
\connect herdlab

BEGIN;
SET LOCAL lock_timeout = '60s';


-- --- Reporting roles (S3, S5) ------------------------------------------------
-- Largest daily temp file 96.9 MB x 2.5 = 242 MB, so 256MB.
-- Everyone else uses the server values: work_mem 16MB, no parallel query.
-- Sessions that are already open keep the old values until they reconnect.

ALTER ROLE report_svc SET work_mem = '256MB';
ALTER ROLE report_svc SET max_parallel_workers_per_gather = 4;

ALTER ROLE bi_reader  SET work_mem = '256MB';
ALTER ROLE bi_reader  SET max_parallel_workers_per_gather = 4;


-- --- Big tables (S6) ---------------------------------------------------------
-- The six tables that would pass 500,000 dead rows under the server-wide rule
-- (more than 24,975,000 live rows). The insert threshold is the average week's
-- inserts, to the nearest 1,000.

ALTER TABLE lab.sample_result SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 632000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.sample_event SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 415000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.audit_log SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 608000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.milk_sample SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 105000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.cow_test_day SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 105000,
    autovacuum_vacuum_insert_scale_factor = 0
);

ALTER TABLE lab.invoice_line SET (
    autovacuum_vacuum_threshold           = 500000,
    autovacuum_vacuum_scale_factor        = 0,
    autovacuum_analyze_threshold          = 250000,
    autovacuum_analyze_scale_factor       = 0,
    autovacuum_vacuum_insert_threshold    = 78000,
    autovacuum_vacuum_insert_scale_factor = 0
);


-- --- Queue tables (S6) -------------------------------------------------------
-- The dead rows each one makes in 10 minutes of lab hours, to two figures.

ALTER TABLE lab.instrument_queue SET (
    autovacuum_vacuum_threshold     = 1500,
    autovacuum_vacuum_scale_factor  = 0,
    autovacuum_analyze_threshold    = 1500,
    autovacuum_analyze_scale_factor = 0
);

ALTER TABLE lab.notify_outbox SET (
    autovacuum_vacuum_threshold     = 190,
    autovacuum_vacuum_scale_factor  = 0,
    autovacuum_analyze_threshold    = 190,
    autovacuum_analyze_scale_factor = 0
);

COMMIT;


-- --- Show what is now in place -----------------------------------------------
-- Role settings: expect 2 rows, report_svc and bi_reader, and nothing else.
-- Any other row came across from db01 in the restore and overrides the .conf.

\echo
\echo 'Role settings (expect report_svc and bi_reader only):'
SELECT coalesce(r.rolname, '(all roles)')     AS role,
       coalesce(d.datname, '(all databases)') AS database,
       array_to_string(s.setconfig, ', ')     AS settings
FROM   pg_db_role_setting s
LEFT   JOIN pg_roles    r ON r.oid = s.setrole
LEFT   JOIN pg_database d ON d.oid = s.setdatabase
ORDER  BY 1, 2;

\echo 'Table autovacuum settings (expect 8 tables):'
SELECT c.oid::regclass AS table_name,
       max(o.option_value) FILTER (WHERE o.option_name = 'autovacuum_vacuum_threshold')        AS vacuum_at,
       max(o.option_value) FILTER (WHERE o.option_name = 'autovacuum_analyze_threshold')       AS analyze_at,
       max(o.option_value) FILTER (WHERE o.option_name = 'autovacuum_vacuum_insert_threshold') AS insert_vacuum_at,
       max(o.option_value) FILTER (WHERE o.option_name = 'fillfactor')                         AS fillfactor
FROM   pg_class c
CROSS  JOIN LATERAL pg_options_to_table(c.reloptions) o
WHERE  c.relkind = 'r'
GROUP  BY c.oid
HAVING bool_or(o.option_name LIKE 'autovacuum%')
ORDER  BY c.reltuples DESC, 1;
