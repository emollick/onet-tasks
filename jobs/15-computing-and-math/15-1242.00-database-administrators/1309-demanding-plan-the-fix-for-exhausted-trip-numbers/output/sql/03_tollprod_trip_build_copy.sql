-- 03  tollprod  Build the empty replacement for toll.trip and start mirroring changes into it.
-- CHG0051877.  Run as postgres on tollprod-db1 once billing-run has finished (about 03:00 on Fri 23 Oct).
-- Online. Locks: SHARE ROW EXCLUSIVE on account.account, roadside.lane and toll.trip, each for milliseconds,
-- with a 1 second lock_timeout and retries so posting never queues behind it for longer than that.
--   chg_ctl  progress, results, helper code      chg_new  replacement tables      chg_old  superseded tables
-- The replacement is built in its own schema under the same names, so every partition, index and
-- constraint keeps its name when the schemas are exchanged.
\set ON_ERROR_STOP on
\timing on

BEGIN;
CREATE SCHEMA chg_ctl AUTHORIZATION tollprod_owner;
CREATE SCHEMA chg_new AUTHORIZATION tollprod_owner;
CREATE SCHEMA chg_old AUTHORIZATION tollprod_owner;

CREATE TABLE chg_ctl.progress (
  tbl text, part text, last_id bigint NOT NULL DEFAULT 0, hi_id bigint, rows_read bigint NOT NULL DEFAULT 0,
  rows_added bigint NOT NULL DEFAULT 0, started_at timestamptz, updated_at timestamptz, finished_at timestamptz,
  PRIMARY KEY (tbl, part));
CREATE TABLE chg_ctl.compare (
  tbl text, part text, rows_old bigint, rows_new bigint, cents_old numeric, cents_new numeric,
  fingerprint_old numeric, fingerprint_new numeric, ok boolean, checked_at timestamptz DEFAULT clock_timestamp(),
  PRIMARY KEY (tbl, part));
CREATE TABLE chg_ctl.control (stop_requested boolean NOT NULL);       -- set to true to stop a copy at its next batch
INSERT INTO chg_ctl.control VALUES (false);
CREATE TABLE chg_ctl.milestone (name text PRIMARY KEY, at timestamptz NOT NULL DEFAULT clock_timestamp(), lsn pg_lsn NOT NULL DEFAULT pg_current_wal_lsn());
CREATE TABLE chg_ctl.role_limit (rolname name PRIMARY KEY, rolconnlimit int NOT NULL);
CREATE TABLE chg_ctl.signoff (                                        -- manual 5.2, read by scripts 15 and 29
  tbl text, item text CHECK (item IN ('backup restore check passed','data owner agreed in writing','platform manager signed')),
  who text NOT NULL, on_date date NOT NULL, evidence text NOT NULL, PRIMARY KEY (tbl, item));

-- columns in the same order as the original: trip-api reads this table with select *
CREATE TABLE chg_new.trip (
    trip_id bigint DEFAULT nextval('toll.trip_trip_id_seq'::regclass) NOT NULL,
    trip_date date NOT NULL,
    plaza_id smallint NOT NULL,
    lane_id integer NOT NULL,
    passage_ts timestamp with time zone NOT NULL,
    account_id bigint,
    tag_id bigint,
    plate_state character(2),
    plate_no character varying(10),
    axle_class smallint DEFAULT 2 NOT NULL,
    fare_cents integer NOT NULL,
    payment_kind character(1) NOT NULL,
    trip_status character(1) DEFAULT 'P'::bpchar NOT NULL,
    review_note character varying(80),
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT trip_fare_ck CHECK (fare_cents >= 0)
) PARTITION BY RANGE (trip_date);
ALTER TABLE chg_new.trip OWNER TO tollprod_owner;
ALTER TABLE chg_new.trip ADD CONSTRAINT trip_pkey PRIMARY KEY (trip_id, trip_date);
COMMENT ON TABLE chg_new.trip IS 'One row per posted passage. Rows are never deleted; voids are trip_status V.';
CREATE STATISTICS chg_new.trip_plaza_lane_st (dependencies) ON plaza_id, lane_id FROM chg_new.trip;
ALTER STATISTICS chg_new.trip_plaza_lane_st OWNER TO tollprod_owner;

-- one partition for each original, same bounds and storage settings
DO $$
DECLARE r record;
BEGIN
  FOR r IN SELECT c.relname, pg_get_expr(c.relpartbound, c.oid) AS bound, c.reloptions
             FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'toll.trip'::regclass ORDER BY 1 LOOP
    EXECUTE format('CREATE TABLE chg_new.%I PARTITION OF chg_new.trip %s%s', r.relname, r.bound,
                   CASE WHEN r.reloptions IS NULL THEN '' ELSE ' WITH (' || array_to_string(r.reloptions, ', ') || ')' END);
    EXECUTE format('ALTER TABLE chg_new.%I OWNER TO tollprod_owner', r.relname);
    EXECUTE format('GRANT SELECT ON chg_new.%I TO ro_support', r.relname);
    INSERT INTO chg_ctl.progress(tbl, part) VALUES ('toll.trip', r.relname);
  END LOOP;
  -- January 2027. The trip-partition job would make this at 02:15 on 25 Oct, inside the window; it is held that night.
  IF to_regclass('toll.trip_y2027m01') IS NULL THEN
    CREATE TABLE chg_new.trip_y2027m01 PARTITION OF chg_new.trip FOR VALUES FROM ('2027-01-01') TO ('2027-02-01')
      WITH (fillfactor = 90, autovacuum_vacuum_scale_factor = 0.02);
    ALTER TABLE chg_new.trip_y2027m01 OWNER TO tollprod_owner;
    GRANT SELECT ON chg_new.trip_y2027m01 TO ro_support;
  END IF;
END $$;

GRANT SELECT ON chg_new.trip TO app_billing, app_enforcement, app_interop, app_portal, ro_support, rpt_repl;
GRANT SELECT, INSERT, UPDATE ON chg_new.trip TO app_posting;
GRANT UPDATE (review_note), UPDATE (trip_status) ON chg_new.trip TO app_billing;
GRANT UPDATE (trip_status) ON chg_new.trip TO app_enforcement;

-- Every insert and update on toll.trip is repeated on the copy in the same transaction.
-- (Deletes are refused on toll.trip by trg_trip_no_delete.)
CREATE FUNCTION chg_ctl.mirror_trip() RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, pg_temp AS $$
BEGIN
  IF TG_OP = 'UPDATE' AND (OLD.trip_id <> NEW.trip_id OR OLD.trip_date <> NEW.trip_date) THEN
    DELETE FROM chg_new.trip WHERE trip_id = OLD.trip_id AND trip_date = OLD.trip_date;
  END IF;
  INSERT INTO chg_new.trip AS n (trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
                                 axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified)
  VALUES (NEW.trip_id, NEW.trip_date, NEW.plaza_id, NEW.lane_id, NEW.passage_ts, NEW.account_id, NEW.tag_id, NEW.plate_state, NEW.plate_no,
          NEW.axle_class, NEW.fare_cents, NEW.payment_kind, NEW.trip_status, NEW.review_note, NEW.created_at, NEW.last_modified)
  ON CONFLICT (trip_id, trip_date) DO UPDATE
    SET plaza_id = EXCLUDED.plaza_id, lane_id = EXCLUDED.lane_id, passage_ts = EXCLUDED.passage_ts, account_id = EXCLUDED.account_id,
        tag_id = EXCLUDED.tag_id, plate_state = EXCLUDED.plate_state, plate_no = EXCLUDED.plate_no, axle_class = EXCLUDED.axle_class,
        fare_cents = EXCLUDED.fare_cents, payment_kind = EXCLUDED.payment_kind, trip_status = EXCLUDED.trip_status,
        review_note = EXCLUDED.review_note, created_at = EXCLUDED.created_at, last_modified = EXCLUDED.last_modified;
  RETURN NULL;
END $$;
ALTER FUNCTION chg_ctl.mirror_trip() OWNER TO tollprod_owner;
REVOKE ALL ON FUNCTION chg_ctl.mirror_trip() FROM PUBLIC;

-- Runs a statement that needs a short lock on a table in use. Gives up after 1 second, waits, tries again.
CREATE PROCEDURE chg_ctl.with_short_lock(p_sql text, p_tries int DEFAULT 120) LANGUAGE plpgsql AS $$
BEGIN
  FOR i IN 1 .. p_tries LOOP
    BEGIN
      SET LOCAL lock_timeout = '1s';
      EXECUTE p_sql;
      RAISE NOTICE 'done at attempt %: %', i, left(p_sql, 90);
      RETURN;
    EXCEPTION WHEN lock_not_available THEN NULL;
    END;
    PERFORM pg_sleep(10);
  END LOOP;
  RAISE EXCEPTION 'no lock after % tries: %', p_tries, p_sql;
END $$;

-- Called between batches. Waits while reporting is more than 10 minutes behind (limit 15), and stops the
-- copy if the WAL kept for reporting passes 150 GB (planning limit 200, slot lost at 250).
CREATE FUNCTION chg_ctl.ok_to_go_on() RETURNS boolean LANGUAGE plpgsql AS $$
DECLARE v_lag interval; v_gb numeric;
BEGIN
  LOOP
    IF (SELECT stop_requested FROM chg_ctl.control) THEN RETURN false; END IF;
    SELECT pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn) / 1e9 INTO v_gb FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
    IF v_gb > 150 THEN RAISE EXCEPTION 'reporting backlog is % GB, copy stopped', round(v_gb); END IF;
    PERFORM pg_stat_clear_snapshot();
    SELECT replay_lag INTO v_lag FROM pg_stat_replication WHERE application_name = 'sub_rpt';
    EXIT WHEN v_lag IS NULL OR v_lag < interval '10 minutes';
    PERFORM pg_sleep(15);
  END LOOP;
  RETURN true;
END $$;
COMMIT;

-- Foreign keys while the copy is empty: instant, and later writes through the mirror are checked as normal.
CALL chg_ctl.with_short_lock('ALTER TABLE chg_new.trip ADD CONSTRAINT trip_lane_fk FOREIGN KEY (lane_id) REFERENCES roadside.lane(lane_id)');
CALL chg_ctl.with_short_lock('ALTER TABLE chg_new.trip ADD CONSTRAINT trip_account_fk FOREIGN KEY (account_id) REFERENCES account.account(account_id)');
CALL chg_ctl.with_short_lock('CREATE TRIGGER trg_zz_mirror AFTER INSERT OR UPDATE ON toll.trip FOR EACH ROW EXECUTE FUNCTION chg_ctl.mirror_trip()');

-- From here every new number reaches the copy through the mirror; the copy job only has to go this far.
UPDATE chg_ctl.progress SET hi_id = (SELECT last_value FROM toll.trip_trip_id_seq) WHERE tbl = 'toll.trip';
INSERT INTO chg_ctl.milestone(name) VALUES ('trip mirror on');
SELECT count(*) AS partitions_to_copy, max(hi_id) AS copy_up_to FROM chg_ctl.progress WHERE tbl = 'toll.trip';
