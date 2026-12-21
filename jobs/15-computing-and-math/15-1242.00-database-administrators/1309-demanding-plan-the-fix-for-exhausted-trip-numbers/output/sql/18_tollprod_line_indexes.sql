-- 18  tollprod  Build the other three indexes on the copy of billing.invoice_line. Online.
-- CHG0051877.  Run as postgres on tollprod-db1 in tmux. Planned 5 h 05 min (rehearsed 4 h 04 min with plain builds).
-- Sorting spills about 45 GB of temporary files on /pgdata; allowed for in the space figures.
\set ON_ERROR_STOP on
\timing on
SET maintenance_work_mem = '8GB';
SET max_parallel_maintenance_workers = 4;
SELECT format('DROP INDEX CONCURRENTLY chg_new.%I', c.relname) FROM pg_index x JOIN pg_class c ON c.oid = x.indexrelid
 WHERE x.indrelid = 'chg_new.invoice_line'::regclass AND NOT x.indisvalid
\gexec
-- lines deleted while the rows were being copied, before the unique index is built
DELETE FROM chg_new.invoice_line n USING chg_ctl.line_deleted d WHERE n.invoice_line_id = d.invoice_line_id;
CREATE INDEX CONCURRENTLY IF NOT EXISTS invoice_line_invoice_idx ON chg_new.invoice_line USING btree (invoice_id);
CREATE UNIQUE INDEX CONCURRENTLY IF NOT EXISTS invoice_line_trip_kind_uq ON chg_new.invoice_line USING btree (trip_id, trip_date, line_kind) WHERE (line_status <> 'X'::bpchar);
CREATE INDEX CONCURRENTLY IF NOT EXISTS invoice_line_modified_idx ON chg_new.invoice_line USING btree (last_modified);
DO $$ DECLARE n int; BEGIN
  SELECT count(*) INTO n FROM pg_index WHERE indrelid = 'chg_new.invoice_line'::regclass AND indisvalid;
  IF n <> 4 THEN RAISE EXCEPTION '% valid indexes, expected 4', n; END IF;
END $$;
