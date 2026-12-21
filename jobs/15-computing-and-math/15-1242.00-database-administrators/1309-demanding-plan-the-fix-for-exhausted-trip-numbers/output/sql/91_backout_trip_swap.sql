-- 91  tollprod  BACKOUT of script 09: put the original toll.trip back.
-- CHG0051877.  In window 1 before script 12: about 3 minutes. After the applications are back it still works, until script 15
-- releases the old copy, but needs its own outage (run 08 first, 12 after) agreed as an emergency change.
-- Trips written since the swap are first carried back to the original, so none are lost and every number is kept.
-- Functions, the counter and the tables widened by script 10 stay 8 bytes wide: they work with either table.
-- The copy stays in step through the mirror, so window 2 can try script 09 again.
\set ON_ERROR_STOP on
\timing on
BEGIN;
SET LOCAL lock_timeout = '15s';
SET LOCAL client_min_messages = warning;
DO $$ BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 OR EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are not out, run script 08'; END IF;
  IF to_regclass('chg_old.trip') IS NULL THEN RAISE EXCEPTION 'the old copy has been released, there is no way back'; END IF;
  IF EXISTS (SELECT 1 FROM toll.trip WHERE trip_date >= current_date - 60 AND trip_id > 2147483647) THEN RAISE EXCEPTION 'numbers have passed 2,147,483,647, they cannot go back into 4 bytes'; END IF;
END $$;
LOCK TABLE toll.trip, chg_old.trip, billing.invoice_line, toll.trip_adjustment IN ACCESS EXCLUSIVE MODE;

-- the original still has its own triggers; they must not audit or re-date the rows being carried back
SET LOCAL session_replication_role = replica;
-- carry back everything written since the swap; last_modified is set on every insert and update, and is indexed
INSERT INTO chg_old.trip AS o (trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
                               axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified)
SELECT trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no,
       axle_class, fare_cents, payment_kind, trip_status, review_note, created_at, last_modified
  FROM toll.trip WHERE last_modified >= (SELECT at FROM chg_ctl.milestone WHERE name = 'trip swapped') - interval '1 minute'
ON CONFLICT (trip_id, trip_date) DO UPDATE
  SET plaza_id = EXCLUDED.plaza_id, lane_id = EXCLUDED.lane_id, passage_ts = EXCLUDED.passage_ts, account_id = EXCLUDED.account_id,
      tag_id = EXCLUDED.tag_id, plate_state = EXCLUDED.plate_state, plate_no = EXCLUDED.plate_no, axle_class = EXCLUDED.axle_class,
      fare_cents = EXCLUDED.fare_cents, payment_kind = EXCLUDED.payment_kind, trip_status = EXCLUDED.trip_status,
      review_note = EXCLUDED.review_note, created_at = EXCLUDED.created_at, last_modified = EXCLUDED.last_modified;
SET LOCAL session_replication_role = origin;

DROP VIEW account.v_recent_activity, billing.v_statement_line, billing.v_unbilled_trip,
          enforcement.v_case_lead, interop.v_outbound_trip, toll.v_trip_current;
DROP MATERIALIZED VIEW toll.mv_plaza_month;
ALTER TABLE billing.invoice_line DROP CONSTRAINT invoice_line_trip_fk;
ALTER TABLE toll.trip_adjustment DROP CONSTRAINT trip_adjustment_trip_fk;
DROP TRIGGER trg_trip_audit ON toll.trip;
DROP TRIGGER trg_trip_no_delete ON toll.trip;
DROP TRIGGER trg_trip_touch ON toll.trip;

ALTER SEQUENCE toll.trip_trip_id_seq OWNED BY NONE;
ALTER PUBLICATION pub_rpt DROP TABLE toll.trip;
DO $$
DECLARE r record;
BEGIN
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'toll.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE toll.%I SET SCHEMA chg_new', r.relname);
  END LOOP;
  ALTER TABLE toll.trip SET SCHEMA chg_new;
  ALTER STATISTICS toll.trip_plaza_lane_st SET SCHEMA chg_new;
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'chg_old.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE chg_old.%I SET SCHEMA toll', r.relname);
  END LOOP;
  ALTER TABLE chg_old.trip SET SCHEMA toll;
  ALTER STATISTICS chg_old.trip_plaza_lane_st SET SCHEMA toll;
END $$;
ALTER PUBLICATION pub_rpt ADD TABLE ONLY toll.trip;
ALTER SEQUENCE toll.trip_trip_id_seq OWNED BY toll.trip.trip_id;
CREATE TRIGGER trg_zz_mirror AFTER INSERT OR UPDATE ON toll.trip FOR EACH ROW EXECUTE FUNCTION chg_ctl.mirror_trip();

-- January 2027 exists only in the copy; the original needs it too (the 25 Oct job was held)
DO $$ BEGIN
  IF to_regclass('toll.trip_y2027m01') IS NULL THEN
    CREATE TABLE toll.trip_y2027m01 PARTITION OF toll.trip FOR VALUES FROM ('2027-01-01') TO ('2027-02-01') WITH (fillfactor = 90, autovacuum_vacuum_scale_factor = 0.02);
    ALTER TABLE toll.trip_y2027m01 OWNER TO tollprod_owner;
    GRANT SELECT ON toll.trip_y2027m01 TO ro_support;
  END IF;
END $$;

-- The original's own two keys, month by month and unchecked; every row passed them before. VALIDATE each one online afterwards.
DO $$
DECLARE r record;
BEGIN
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'toll.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE toll.%I ADD CONSTRAINT trip_account_fk FOREIGN KEY (account_id) REFERENCES account.account(account_id) NOT VALID', r.relname);
    EXECUTE format('ALTER TABLE toll.%I ADD CONSTRAINT trip_lane_fk FOREIGN KEY (lane_id) REFERENCES roadside.lane(lane_id) NOT VALID', r.relname);
  END LOOP;
END $$;

CREATE VIEW account.v_recent_activity AS
 SELECT t.account_id,
    t.passage_ts AS at,
    'TRIP'::text AS kind,
    toll.format_trip_no(t.trip_id) AS ref,
    (- t.fare_cents) AS amount_cents
   FROM toll.trip t
  WHERE (t.trip_date >= (CURRENT_DATE - 90))
UNION ALL
 SELECT p.account_id,
    p.received_at AS at,
    'PAYMENT'::text AS kind,
    (p.payment_id)::text AS ref,
    p.amount_cents
   FROM billing.payment p;
CREATE VIEW billing.v_statement_line AS
 SELECT l.invoice_id,
    l.invoice_line_id,
    toll.format_trip_no(l.trip_id) AS trip_no,
    p.name AS plaza,
    t.passage_ts,
    l.amount_cents
   FROM ((billing.invoice_line l
     JOIN toll.trip t ON (((t.trip_id = l.trip_id) AND (t.trip_date = l.trip_date))))
     JOIN roadside.plaza p ON ((p.plaza_id = t.plaza_id)));
CREATE VIEW billing.v_unbilled_trip AS
 SELECT t.trip_id,
    t.trip_date,
    t.account_id,
    t.plate_state,
    t.plate_no,
    t.fare_cents
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date) AND (l.line_status <> 'X'::bpchar))))
  WHERE ((l.invoice_line_id IS NULL) AND (t.trip_status = 'P'::bpchar));
CREATE VIEW enforcement.v_case_lead AS          -- the original forced lead_trip back to 4 bytes; that cast is gone
 SELECT c.case_id,
    c.stage,
    c.balance_cents,
    t.trip_id,
    t.trip_date,
    t.plaza_id
   FROM (enforcement.violation_case c
     LEFT JOIN toll.trip t ON ((t.trip_id = c.lead_trip)));
CREATE VIEW interop.v_outbound_trip AS
 SELECT t.trip_id AS home_trip_no,
    t.trip_date AS home_date,
    g.tag_serial,
    t.fare_cents AS amount_cents,
    t.last_modified
   FROM (toll.trip t
     JOIN account.tag g ON ((g.tag_id = t.tag_id)))
  WHERE ((t.payment_kind = 'I'::bpchar) AND (t.trip_status <> 'V'::bpchar));
CREATE VIEW toll.v_trip_current AS
 SELECT trip_id,
    trip_date,
    plaza_id,
    lane_id,
    passage_ts,
    account_id,
    plate_state,
    plate_no,
    fare_cents,
    trip_status
   FROM toll.trip
  WHERE (trip_date >= (CURRENT_DATE - 45));
ALTER VIEW account.v_recent_activity OWNER TO tollprod_owner;
ALTER VIEW billing.v_statement_line OWNER TO tollprod_owner;
ALTER VIEW billing.v_unbilled_trip OWNER TO tollprod_owner;
ALTER VIEW enforcement.v_case_lead OWNER TO tollprod_owner;
ALTER VIEW interop.v_outbound_trip OWNER TO tollprod_owner;
ALTER VIEW toll.v_trip_current OWNER TO tollprod_owner;
GRANT SELECT ON account.v_recent_activity, billing.v_statement_line, billing.v_unbilled_trip, enforcement.v_case_lead,
                interop.v_outbound_trip, toll.v_trip_current TO ro_support;
GRANT SELECT, INSERT, UPDATE ON account.v_recent_activity TO app_billing, app_portal;
GRANT SELECT ON billing.v_statement_line TO app_billing, app_portal;
GRANT SELECT ON billing.v_unbilled_trip TO app_billing, app_enforcement;
GRANT SELECT, INSERT, UPDATE ON enforcement.v_case_lead TO app_enforcement;
GRANT SELECT, INSERT, UPDATE ON interop.v_outbound_trip TO app_interop;
GRANT SELECT ON toll.v_trip_current TO app_portal;

-- rebuilt empty here and filled after the applications are back; script 09 takes it from chg_new next time, so run the last part of 06 again first
CREATE MATERIALIZED VIEW toll.mv_plaza_month AS
 SELECT plaza_id,
    (date_trunc('month'::text, (trip_date)::timestamp with time zone))::date AS month,
    count(*) AS trips,
    sum(fare_cents) AS fares_cents
   FROM toll.trip
  GROUP BY plaza_id, ((date_trunc('month'::text, (trip_date)::timestamp with time zone))::date)
  WITH NO DATA;
CREATE UNIQUE INDEX mv_plaza_month_uq ON toll.mv_plaza_month (plaza_id, month);
ALTER MATERIALIZED VIEW toll.mv_plaza_month OWNER TO tollprod_owner;
GRANT SELECT ON toll.mv_plaza_month TO ro_support;
ALTER TABLE billing.invoice_line ADD CONSTRAINT invoice_line_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date) NOT VALID;
ALTER TABLE toll.trip_adjustment ADD CONSTRAINT trip_adjustment_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date) NOT VALID;
UPDATE chg_ctl.milestone SET name = 'trip swap backed out ' || to_char(clock_timestamp(), 'YYYY-MM-DD HH24:MI:SS.MS') WHERE name = 'trip swapped';
COMMIT;
\echo '== now script 12, then: REFRESH MATERIALIZED VIEW toll.mv_plaza_month;'
