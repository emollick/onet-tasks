-- ============================================================================
-- 20_OUT_utc_columns_backout.sql
-- ============================================================================
-- Purpose      : Put the four columns back to plain UTC timestamps and the job
--                table key back to a serial integer.
-- Objects      : As script 20.
-- Rules        : DT-01, KY-02
-- Run          : Only in an outage.
-- Expected time: about 3 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 20_OUT_utc_columns.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 20_OUT_utc_columns_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;
SET LOCAL TimeZone = 'UTC';
DROP VIEW coldchain.v_silent_logger;
ALTER TABLE coldchain.logger_message
  ALTER COLUMN received_at DROP DEFAULT,
  ALTER COLUMN received_at TYPE timestamp,
  ALTER COLUMN received_at SET DEFAULT (now() AT TIME ZONE 'UTC'::text);
CREATE VIEW coldchain.v_silent_logger AS
 SELECT g.logger_id, g.serial_no, g.site_code, max(m.received_at) AS last_message_at
   FROM coldchain.logger g
   LEFT JOIN coldchain.logger_message m USING (logger_id)
  GROUP BY g.logger_id
 HAVING max(m.received_at) IS NULL OR max(m.received_at) < ((now() AT TIME ZONE 'UTC'::text) - interval '2 hours');
GRANT SELECT ON TABLE coldchain.v_silent_logger TO bi_ro;
GRANT SELECT ON TABLE coldchain.v_silent_logger TO app_rw;
GRANT SELECT ON TABLE coldchain.v_silent_logger TO coldchain_rw;

ALTER TABLE etl.edi_message ALTER COLUMN received_at DROP DEFAULT, ALTER COLUMN received_at TYPE timestamp, ALTER COLUMN received_at SET DEFAULT now();
ALTER TABLE etl.job_run
  ALTER COLUMN started_at DROP DEFAULT, ALTER COLUMN started_at TYPE timestamp, ALTER COLUMN started_at SET DEFAULT now(),
  ALTER COLUMN finished_at TYPE timestamp;
SELECT last_value AS seq_last, is_called AS seq_called FROM etl.job_run_job_run_id_seq \gset
ALTER TABLE etl.job_run ALTER COLUMN job_run_id DROP IDENTITY;
ALTER TABLE etl.job_run ALTER COLUMN job_run_id TYPE integer;
CREATE SEQUENCE etl.job_run_job_run_id_seq AS integer OWNED BY etl.job_run.job_run_id;
SELECT setval('etl.job_run_job_run_id_seq', :seq_last, :'seq_called');
ALTER TABLE etl.job_run ALTER COLUMN job_run_id SET DEFAULT nextval('etl.job_run_job_run_id_seq');
GRANT USAGE ON SEQUENCE etl.job_run_job_run_id_seq TO etl_rw;
COMMIT;
