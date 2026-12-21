-- 17  tollprod  Copy the rows of billing.invoice_line into the replacement. Online, 250,000 rows per transaction.
-- CHG0051877.  Run as postgres on tollprod-db1 in tmux. Planned 15 h 54 min (rehearsed 12 h 44 min).
-- Stop and restart exactly as for script 04.
\set ON_ERROR_STOP on
\timing on
CREATE OR REPLACE PROCEDURE chg_ctl.copy_line(p_batch int DEFAULT 250000) LANGUAGE plpgsql AS $$
DECLARE v_last bigint; v_hi bigint; v_max bigint; v_read bigint; v_added bigint; v_try int; v_batches int := 0;
BEGIN
  IF current_setting('session_replication_role') <> 'replica' THEN RAISE EXCEPTION 'run through script 17'; END IF;
  SELECT last_id, hi_id INTO v_last, v_hi FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line' AND finished_at IS NULL;
  IF NOT FOUND THEN RAISE NOTICE 'already finished'; RETURN; END IF;
  UPDATE chg_ctl.progress SET started_at = coalesce(started_at, clock_timestamp()) WHERE tbl = 'billing.invoice_line';
  COMMIT;
  LOOP
    v_try := 0;
    LOOP
      BEGIN
        WITH b AS MATERIALIZED (
          SELECT * FROM billing.invoice_line WHERE invoice_line_id > v_last::int AND invoice_line_id <= v_hi::int ORDER BY invoice_line_id LIMIT p_batch),
        i AS (
          INSERT INTO chg_new.invoice_line (invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified)
          SELECT invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified FROM b
          ON CONFLICT (invoice_line_id) DO NOTHING RETURNING 1)
        SELECT (SELECT max(invoice_line_id) FROM b), (SELECT count(*) FROM b), (SELECT count(*) FROM i) INTO v_max, v_read, v_added;
        EXIT;
      EXCEPTION WHEN deadlock_detected THEN
        v_try := v_try + 1;
        IF v_try > 50 THEN RAISE; END IF;
      END;
      PERFORM pg_sleep(0.5);
    END LOOP;
    UPDATE chg_ctl.progress SET last_id = coalesce(v_max, last_id), rows_read = rows_read + v_read, rows_added = rows_added + v_added,
           updated_at = clock_timestamp(), finished_at = CASE WHEN v_read < p_batch THEN clock_timestamp() END WHERE tbl = 'billing.invoice_line';
    v_batches := v_batches + 1;
    IF v_batches % 100 = 0 OR v_read < p_batch THEN PERFORM ops.note_job('CHG0051877 copy_line', 'OK', 'copied up to line ' || coalesce(v_max, v_last)); END IF;
    COMMIT;
    EXIT WHEN v_read < p_batch;
    v_last := v_max;
    IF NOT chg_ctl.ok_to_go_on() THEN RAISE NOTICE 'stopped on request at line %', v_last; RETURN; END IF;
    COMMIT;
  END LOOP;
END $$;

UPDATE chg_ctl.control SET stop_requested = false;
SET session_replication_role = replica;      -- see script 04
SET deadlock_timeout = '100ms';
SET work_mem = '256MB';
CALL chg_ctl.copy_line(250000);
RESET session_replication_role;
SELECT * FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line';
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line' AND finished_at IS NULL) THEN RAISE EXCEPTION 'copy is not finished, run script 17 again'; END IF;
END $$;
