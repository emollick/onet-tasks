-- 04  tollprod  Copy the rows of toll.trip into the replacement. Online, 250,000 rows per transaction.
-- CHG0051877.  Run as postgres on tollprod-db1 in tmux. Planned 20 h 11 min (rehearsed 16 h 08 min).
-- Stop it:    UPDATE chg_ctl.control SET stop_requested = true;      (takes effect at the next batch)
-- Restart it: run this file again. It carries on from the last committed batch.
-- Watch it:   SELECT * FROM chg_ctl.progress WHERE tbl = 'toll.trip' ORDER BY part;
\set ON_ERROR_STOP on
\timing on

CREATE OR REPLACE PROCEDURE chg_ctl.copy_trip(p_batch int DEFAULT 250000) LANGUAGE plpgsql AS $$
DECLARE r record; v_last bigint; v_max bigint; v_read bigint; v_added bigint; v_try int;
BEGIN
  IF current_setting('session_replication_role') <> 'replica' THEN RAISE EXCEPTION 'run through script 04'; END IF;
  FOR r IN SELECT part, last_id, hi_id FROM chg_ctl.progress WHERE tbl = 'toll.trip' AND finished_at IS NULL ORDER BY part LOOP
    v_last := r.last_id;
    UPDATE chg_ctl.progress SET started_at = coalesce(started_at, clock_timestamp()) WHERE tbl = 'toll.trip' AND part = r.part;
    COMMIT;
    LOOP
      v_try := 0;
      LOOP
        BEGIN
          -- a row the mirror has already written is newer than the one read here, so it is left alone
          EXECUTE format($q$
            WITH b AS MATERIALIZED (
              SELECT * FROM toll.%1$I WHERE trip_id > $1 AND trip_id <= $2 ORDER BY trip_id LIMIT $3),
            i AS (
              INSERT INTO chg_new.%1$I (trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
                                        axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified)
              SELECT trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
                     axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified FROM b
              ON CONFLICT (trip_id, trip_date) DO NOTHING RETURNING 1)
            SELECT (SELECT max(trip_id) FROM b), (SELECT count(*) FROM b), (SELECT count(*) FROM i)$q$, r.part)
          INTO v_max, v_read, v_added USING v_last::int, r.hi_id::int, p_batch;
          EXIT;
        EXCEPTION WHEN deadlock_detected THEN           -- the copy gives way, never the application
          v_try := v_try + 1;
          IF v_try > 50 THEN RAISE; END IF;
        END;
        PERFORM pg_sleep(0.5);
      END LOOP;
      UPDATE chg_ctl.progress SET last_id = coalesce(v_max, last_id), rows_read = rows_read + v_read, rows_added = rows_added + v_added,
             updated_at = clock_timestamp(), finished_at = CASE WHEN v_read < p_batch THEN clock_timestamp() END
       WHERE tbl = 'toll.trip' AND part = r.part;
      COMMIT;
      EXIT WHEN v_read < p_batch;
      v_last := v_max;
      IF NOT chg_ctl.ok_to_go_on() THEN RAISE NOTICE 'stopped on request at % id %', r.part, v_last; RETURN; END IF;
      COMMIT;
    END LOOP;
    PERFORM ops.note_job('CHG0051877 copy_trip', 'OK', r.part || ' copied');
    COMMIT;
    IF NOT chg_ctl.ok_to_go_on() THEN RAISE NOTICE 'stopped on request after %', r.part; RETURN; END IF;
    COMMIT;
  END LOOP;
END $$;

UPDATE chg_ctl.control SET stop_requested = false;
-- replica: the copy does not re-check foreign keys row by row. The original already enforces the same two keys on
-- every row, and checking them again would lock and log an account row for each of 1.5 billion trips.
SET session_replication_role = replica;
SET deadlock_timeout = '100ms';
SET work_mem = '256MB';
CALL chg_ctl.copy_trip(250000);
RESET session_replication_role;

SELECT count(*) FILTER (WHERE finished_at IS NOT NULL) AS partitions_done, count(*) AS partitions, sum(rows_read) AS rows_read, sum(rows_added) AS rows_added
  FROM chg_ctl.progress WHERE tbl = 'toll.trip';
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM chg_ctl.progress WHERE tbl = 'toll.trip' AND finished_at IS NULL) THEN
    RAISE EXCEPTION 'copy is not finished, run script 04 again';
  END IF;
END $$;
