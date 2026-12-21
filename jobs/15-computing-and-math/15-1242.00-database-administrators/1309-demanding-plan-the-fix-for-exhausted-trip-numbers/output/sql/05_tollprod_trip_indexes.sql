-- 05  tollprod  Build the other four indexes on the copy of toll.trip, one partition at a time.
-- CHG0051877.  Run as postgres on tollprod-db1 in tmux. Planned 5 h 16 min (rehearsed 4 h 13 min with plain builds).
-- CONCURRENTLY because the mirror writes to the copy inside posting's own transactions: a plain CREATE INDEX
-- would hold those writes, and so posting, for as long as the build takes.
-- Safe to run again: finished indexes are skipped, half-built ones are dropped and redone.
\set ON_ERROR_STOP on
\timing on
SET maintenance_work_mem = '8GB';
SET max_parallel_maintenance_workers = 4;

SELECT format('DROP INDEX CONCURRENTLY chg_new.%I', c.relname)
  FROM pg_index x JOIN pg_class c ON c.oid = x.indexrelid JOIN pg_inherits i ON i.inhrelid = x.indrelid
 WHERE i.inhparent = 'chg_new.trip'::regclass AND NOT x.indisvalid
\gexec

SELECT format(d.ddl, c.relname)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 CROSS JOIN (VALUES
   (1, 'CREATE UNIQUE INDEX CONCURRENTLY IF NOT EXISTS %1$s_lane_id_passage_ts_trip_date_key ON chg_new.%1$s (lane_id, passage_ts, trip_date)'),
   (2, 'CREATE INDEX CONCURRENTLY IF NOT EXISTS %1$s_account_id_trip_date_idx ON chg_new.%1$s (account_id, trip_date)'),
   (3, 'CREATE INDEX CONCURRENTLY IF NOT EXISTS %1$s_plate_state_plate_no_trip_date_idx ON chg_new.%1$s (plate_state, plate_no, trip_date) WHERE (account_id IS NULL)'),
   (4, 'CREATE INDEX CONCURRENTLY IF NOT EXISTS %1$s_last_modified_idx ON chg_new.%1$s (last_modified)')) AS d(n, ddl)
 WHERE i.inhparent = 'chg_new.trip'::regclass
 ORDER BY d.n, c.relname
\gexec

DO $$
DECLARE n_part int; n_idx int;
BEGIN
  SELECT count(*) INTO n_part FROM pg_inherits WHERE inhparent = 'chg_new.trip'::regclass;
  SELECT count(*) INTO n_idx FROM pg_index x JOIN pg_inherits i ON i.inhrelid = x.indrelid WHERE i.inhparent = 'chg_new.trip'::regclass AND x.indisvalid;
  IF n_idx <> n_part * 5 THEN RAISE EXCEPTION '% valid indexes on % partitions, expected %', n_idx, n_part, n_part * 5; END IF;
  RAISE NOTICE '% partitions, % valid indexes', n_part, n_idx;
END $$;
