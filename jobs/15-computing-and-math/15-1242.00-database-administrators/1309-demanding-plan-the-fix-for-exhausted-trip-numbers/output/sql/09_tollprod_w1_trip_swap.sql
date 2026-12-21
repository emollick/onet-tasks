-- 09  tollprod  Window 1. Exchange toll.trip for its replacement, with everything that hangs off it.
-- CHG0051877.  Run as postgres on tollprod-db1 after script 08. Planned 2 min 41 s (rehearsed 2 min 08 s).
-- One transaction: if any line fails, nothing has changed. Backout after commit: script 91.
\set ON_ERROR_STOP on
\timing on

-- Everything written in the last day must be identical on both sides. Nothing is writing now.
DO $$
DECLARE o record; n record; since timestamptz := now() - interval '1 day';
BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are still connected, run script 08'; END IF;
  IF EXISTS (SELECT 1 FROM chg_ctl.progress WHERE tbl = 'toll.trip' AND finished_at IS NULL) THEN RAISE EXCEPTION 'copy not finished'; END IF;
  IF (SELECT count(*) FROM chg_ctl.compare WHERE tbl = 'toll.trip' AND ok) <> (SELECT count(*) FROM chg_ctl.progress WHERE tbl = 'toll.trip') THEN RAISE EXCEPTION 'comparison missing or not clean, run script 06'; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_trigger WHERE tgrelid = 'toll.trip'::regclass AND tgname = 'trg_zz_mirror' AND tgenabled = 'O') THEN RAISE EXCEPTION 'mirror trigger is not on'; END IF;
  SELECT count(*) c, sum(fare_cents) f, sum(hashint8extended(trip_id::bigint, fare_cents + ascii(trip_status))::numeric) h INTO o FROM toll.trip WHERE last_modified >= since;
  SELECT count(*) c, sum(fare_cents) f, sum(hashint8extended(trip_id, fare_cents + ascii(trip_status))::numeric) h INTO n FROM chg_new.trip WHERE last_modified >= since;
  IF o IS DISTINCT FROM n THEN RAISE EXCEPTION 'last day differs: old % new %', o, n; END IF;
  RAISE NOTICE 'last day agrees: % rows', o.c;
END $$;

BEGIN;
SET LOCAL lock_timeout = '15s';
SET LOCAL client_min_messages = warning;
LOCK TABLE toll.trip, chg_new.trip, billing.invoice_line, toll.trip_adjustment IN ACCESS EXCLUSIVE MODE;

-- 1. what reads the old table
DROP VIEW account.v_recent_activity, billing.v_statement_line, billing.v_unbilled_trip,
          enforcement.v_case_lead, interop.v_outbound_trip, toll.v_trip_current;
DROP MATERIALIZED VIEW toll.mv_plaza_month;

-- 2. what points at it, and what it points at. The old table's own two keys go now because dropping them later
--    (or dropping the table with them in place) would lock account.account and roadside.lane outside a window.
ALTER TABLE billing.invoice_line DROP CONSTRAINT invoice_line_trip_fk;
ALTER TABLE toll.trip_adjustment DROP CONSTRAINT trip_adjustment_trip_fk;
ALTER TABLE toll.trip DROP CONSTRAINT IF EXISTS trip_account_fk, DROP CONSTRAINT IF EXISTS trip_lane_fk;
DO $$ DECLARE r record; BEGIN        -- they sit on the partitions instead if script 91 was used before
  FOR r IN SELECT conrelid::regclass AS t, conname FROM pg_constraint WHERE contype = 'f' AND conrelid IN (SELECT inhrelid FROM pg_inherits WHERE inhparent = 'toll.trip'::regclass) LOOP
    EXECUTE format('ALTER TABLE %s DROP CONSTRAINT %I', r.t, r.conname);
  END LOOP;
END $$;
DROP TRIGGER trg_zz_mirror ON toll.trip;

-- 3. the counter. Detached first: it belongs to the old table's column and would be dropped with it.
ALTER SEQUENCE toll.trip_trip_id_seq OWNED BY NONE;
ALTER SEQUENCE toll.trip_trip_id_seq AS bigint;

-- 4. finish the copy: attach the partition indexes to their parents (catalogue only, nothing is built)
DO $$
DECLARE p text; pre boolean := to_regclass('chg_new.trip_passage_uq') IS NOT NULL;
BEGIN
  IF pre THEN RETURN; END IF;                -- already done before an earlier backout
  EXECUTE 'ALTER TABLE ONLY chg_new.trip ADD CONSTRAINT trip_passage_uq UNIQUE (lane_id, passage_ts, trip_date)';
  EXECUTE 'CREATE INDEX trip_account_idx ON ONLY chg_new.trip (account_id, trip_date)';
  EXECUTE 'CREATE INDEX trip_plate_idx ON ONLY chg_new.trip (plate_state, plate_no, trip_date) WHERE (account_id IS NULL)';
  EXECUTE 'CREATE INDEX trip_modified_idx ON ONLY chg_new.trip (last_modified)';
  FOR p IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'chg_new.trip'::regclass ORDER BY 1 LOOP
    EXECUTE format('ALTER TABLE chg_new.%1$I ADD CONSTRAINT %2$I UNIQUE USING INDEX %2$I', p, p || '_lane_id_passage_ts_trip_date_key');
    EXECUTE format('ALTER INDEX chg_new.trip_passage_uq ATTACH PARTITION chg_new.%I', p || '_lane_id_passage_ts_trip_date_key');
    EXECUTE format('ALTER INDEX chg_new.trip_account_idx ATTACH PARTITION chg_new.%I', p || '_account_id_trip_date_idx');
    EXECUTE format('ALTER INDEX chg_new.trip_plate_idx ATTACH PARTITION chg_new.%I', p || '_plate_state_plate_no_trip_date_idx');
    EXECUTE format('ALTER INDEX chg_new.trip_modified_idx ATTACH PARTITION chg_new.%I', p || '_last_modified_idx');
  END LOOP;
END $$;
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_index WHERE indrelid = 'chg_new.trip'::regclass AND NOT indisvalid) THEN RAISE EXCEPTION 'a parent index did not become valid'; END IF;
END $$;

-- 5. the exchange. Publication first, so the old table can never send to reporting under its new name.
ALTER PUBLICATION pub_rpt DROP TABLE toll.trip;
DO $$
DECLARE r record;
BEGIN
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'toll.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE toll.%I SET SCHEMA chg_old', r.relname);
  END LOOP;
  ALTER TABLE toll.trip SET SCHEMA chg_old;
  ALTER STATISTICS toll.trip_plaza_lane_st SET SCHEMA chg_old;
  FOR r IN SELECT c.relname FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid WHERE i.inhparent = 'chg_new.trip'::regclass LOOP
    EXECUTE format('ALTER TABLE chg_new.%I SET SCHEMA toll', r.relname);
  END LOOP;
  ALTER TABLE chg_new.trip SET SCHEMA toll;
  ALTER STATISTICS chg_new.trip_plaza_lane_st SET SCHEMA toll;
  ALTER MATERIALIZED VIEW chg_new.mv_plaza_month SET SCHEMA toll;
END $$;
ALTER PUBLICATION pub_rpt ADD TABLE ONLY toll.trip;
ALTER SEQUENCE toll.trip_trip_id_seq OWNED BY toll.trip.trip_id;

-- 6. triggers (not on the copy until now, or every copied row would have been audited and re-dated)
CREATE TRIGGER trg_trip_audit AFTER UPDATE ON toll.trip FOR EACH ROW EXECUTE FUNCTION toll.log_trip_change();
CREATE TRIGGER trg_trip_no_delete BEFORE DELETE ON toll.trip FOR EACH ROW EXECUTE FUNCTION toll.refuse_delete();
CREATE TRIGGER trg_trip_touch BEFORE UPDATE ON toll.trip FOR EACH ROW EXECUTE FUNCTION toll.touch_last_modified();

-- 7. the interop bookmark (10 rows) and the acknowledgement record
ALTER TABLE interop.outbound_watermark ALTER COLUMN last_trip_id TYPE bigint;
ALTER TYPE interop.trip_ack ALTER ATTRIBUTE home_trip_no TYPE bigint;

-- 8. functions. The 4-byte versions must go: left in place, PostgreSQL would go on choosing them.
DROP FUNCTION IF EXISTS billing.add_invoice_line(bigint, integer, date, integer);
DROP FUNCTION IF EXISTS billing.credit_line(integer, integer, character varying, character varying);
DROP FUNCTION IF EXISTS enforcement.open_case(character, character varying, integer[], bigint);
DROP FUNCTION IF EXISTS toll.adjust_fare(integer, date, integer, character varying, character varying);
DROP FUNCTION IF EXISTS toll.format_trip_no(integer);
DROP FUNCTION IF EXISTS toll.lock_trip(integer);
DROP FUNCTION IF EXISTS toll.post_trip(integer, timestamp with time zone, bigint, bigint, character, character varying, smallint, integer, character);

CREATE OR REPLACE FUNCTION billing.add_invoice_line(p_invoice_id bigint, p_trip_id bigint, p_trip_date date, p_amount_cents integer) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE v_line bigint;
BEGIN
  INSERT INTO billing.invoice_line(invoice_id, trip_id, trip_date, amount_cents)
  VALUES (p_invoice_id, p_trip_id, p_trip_date, p_amount_cents)
  RETURNING invoice_line_id INTO v_line;
  UPDATE toll.trip SET trip_status = 'B' WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  RETURN v_line;
END $$;

CREATE OR REPLACE FUNCTION billing.credit_line(p_line_id bigint, p_cents integer, p_reason character varying, p_who character varying) RETURNS integer
    LANGUAGE sql
    AS $$
  INSERT INTO billing.line_credit(invoice_line_id, credit_cents, reason_code, issued_by) VALUES (p_line_id, p_cents, p_reason, p_who) RETURNING credit_id;
$$;

CREATE OR REPLACE FUNCTION billing.render_batch(p_cycle integer, p_account bigint) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_trips bigint[];
  v_batch integer;
BEGIN
  SELECT array_agg(l.trip_id ORDER BY l.trip_date, l.trip_id) INTO v_trips
    FROM billing.invoice_line l JOIN billing.invoice i USING (invoice_id)
   WHERE i.cycle_id = p_cycle AND i.account_id = p_account AND l.line_kind = 'T';
  INSERT INTO billing.statement_batch(cycle_id, account_id, trip_list) VALUES (p_cycle, p_account, coalesce(v_trips,'{}')) RETURNING batch_id INTO v_batch;
  RETURN v_batch;
END $$;

CREATE OR REPLACE FUNCTION enforcement.open_case(p_state character, p_plate character varying, p_trips bigint[], p_balance bigint) RETURNS integer
    LANGUAGE sql
    AS $$
  INSERT INTO enforcement.violation_case(plate_state, plate_no, opened_on, lead_trip, trip_count, balance_cents, stage)
  VALUES (p_state, p_plate, current_date, p_trips[1], cardinality(p_trips), p_balance, 'NOTICE1') RETURNING case_id;
$$;

CREATE OR REPLACE FUNCTION interop.build_outbound(p_partner smallint, p_file_id integer) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_last bigint;
  v_hi   bigint;
  n      integer;
BEGIN
  SELECT last_trip_id INTO v_last FROM interop.outbound_watermark WHERE partner_id = p_partner FOR UPDATE;
  INSERT INTO interop.away_trip(partner_id, home_ref, home_date, tag_serial, amount_cents, file_id)
  SELECT p_partner, home_trip_no, home_date, tag_serial, amount_cents, p_file_id
    FROM interop.v_outbound_trip WHERE home_trip_no > v_last AND home_date >= current_date - 10 ORDER BY home_trip_no;
  GET DIAGNOSTICS n = ROW_COUNT;
  SELECT max(home_ref) INTO v_hi FROM interop.away_trip WHERE file_id = p_file_id;
  UPDATE interop.outbound_watermark SET last_trip_id = greatest(v_last, coalesce(v_hi, v_last)), last_file_seq = last_file_seq + 1, updated_at = now() WHERE partner_id = p_partner;
  RETURN n;
END $$;

CREATE OR REPLACE FUNCTION toll.adjust_fare(p_trip_id bigint, p_trip_date date, p_new_cents integer, p_reason character varying, p_who character varying) RETURNS integer
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_old integer;
  v_adj integer;
BEGIN
  PERFORM toll.lock_trip(p_trip_id);
  SELECT fare_cents INTO STRICT v_old FROM toll.trip WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  UPDATE toll.trip SET fare_cents = p_new_cents WHERE trip_id = p_trip_id AND trip_date = p_trip_date;
  INSERT INTO toll.trip_adjustment(trip_id, trip_date, reason_code, old_fare_cents, new_fare_cents, adjusted_by)
  VALUES (p_trip_id, p_trip_date, p_reason, v_old, p_new_cents, p_who) RETURNING adjustment_id INTO v_adj;
  RETURN v_adj;
END $$;

CREATE OR REPLACE FUNCTION toll.format_trip_no(p_trip_id bigint) RETURNS text
    LANGUAGE sql IMMUTABLE
    AS $$
  SELECT 'BC' || lpad(p_trip_id::text, 10, '0');
$$;

-- The two-number form of pg_advisory_xact_lock only takes 4-byte numbers. The one-number form is used instead,
-- with 4102 in the top 16 bits so these locks still cannot meet anyone else's.
CREATE OR REPLACE FUNCTION toll.lock_trip(p_trip_id bigint) RETURNS void
    LANGUAGE sql
    AS $$
  SELECT pg_advisory_xact_lock((4102::bigint << 48) | p_trip_id);
$$;

CREATE OR REPLACE FUNCTION toll.post_trip(p_lane_id integer, p_passage_ts timestamp with time zone, p_account_id bigint, p_tag_id bigint, p_plate_state character, p_plate_no character varying, p_axle smallint, p_fare_cents integer, p_payment_kind character) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_trip_id bigint;
  v_date    date := (p_passage_ts AT TIME ZONE 'America/Chicago')::date;
  v_plaza   smallint;
BEGIN
  SELECT plaza_id INTO STRICT v_plaza FROM roadside.lane WHERE lane_id = p_lane_id;
  INSERT INTO toll.trip(trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, plate_state, plate_no, axle_class, fare_cents, payment_kind)
  VALUES (v_date, v_plaza, p_lane_id, p_passage_ts, p_account_id, p_tag_id, p_plate_state, p_plate_no, p_axle, p_fare_cents, p_payment_kind)
  ON CONFLICT (lane_id, passage_ts, trip_date) DO NOTHING
  RETURNING trip_id INTO v_trip_id;
  IF v_trip_id IS NULL THEN   -- lane sent it again
    SELECT trip_id INTO v_trip_id FROM toll.trip
     WHERE lane_id = p_lane_id AND passage_ts = p_passage_ts AND trip_date = v_date;
  END IF;
  RETURN v_trip_id;
END $$;

ALTER FUNCTION billing.add_invoice_line(bigint, bigint, date, integer) OWNER TO tollprod_owner;
ALTER FUNCTION billing.credit_line(bigint, integer, character varying, character varying) OWNER TO tollprod_owner;
ALTER FUNCTION enforcement.open_case(character, character varying, bigint[], bigint) OWNER TO tollprod_owner;
ALTER FUNCTION toll.adjust_fare(bigint, date, integer, character varying, character varying) OWNER TO tollprod_owner;
ALTER FUNCTION toll.format_trip_no(bigint) OWNER TO tollprod_owner;
ALTER FUNCTION toll.lock_trip(bigint) OWNER TO tollprod_owner;
ALTER FUNCTION toll.post_trip(integer, timestamp with time zone, bigint, bigint, character, character varying, smallint, integer, character) OWNER TO tollprod_owner;

REVOKE ALL ON FUNCTION billing.add_invoice_line(bigint, bigint, date, integer) FROM PUBLIC;
REVOKE ALL ON FUNCTION billing.credit_line(bigint, integer, character varying, character varying) FROM PUBLIC;
REVOKE ALL ON FUNCTION toll.adjust_fare(bigint, date, integer, character varying, character varying) FROM PUBLIC;
REVOKE ALL ON FUNCTION toll.post_trip(integer, timestamp with time zone, bigint, bigint, character, character varying, smallint, integer, character) FROM PUBLIC;
GRANT ALL ON FUNCTION billing.add_invoice_line(bigint, bigint, date, integer) TO app_billing;
GRANT ALL ON FUNCTION billing.credit_line(bigint, integer, character varying, character varying) TO app_billing;
GRANT ALL ON FUNCTION toll.adjust_fare(bigint, date, integer, character varying, character varying) TO app_billing, app_portal;
GRANT ALL ON FUNCTION toll.post_trip(integer, timestamp with time zone, bigint, bigint, character, character varying, smallint, integer, character) TO app_posting;

-- 9. the views, reading the new table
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

-- 10. keys pointing at the new table. Old rows are checked online afterwards by script 14.
ALTER TABLE billing.invoice_line ADD CONSTRAINT invoice_line_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date) NOT VALID;
ALTER TABLE toll.trip_adjustment ADD CONSTRAINT trip_adjustment_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date) NOT VALID;

INSERT INTO chg_ctl.milestone(name) VALUES ('trip swapped') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp(), lsn = pg_current_wal_lsn();
COMMIT;

\echo '== quick look: new type, next number, newest trips'
SELECT format_type(atttypid, atttypmod) AS trip_id_is_now FROM pg_attribute WHERE attrelid = 'toll.trip'::regclass AND attname = 'trip_id';
SELECT data_type, last_value, max_value FROM pg_sequences WHERE schemaname = 'toll' AND sequencename = 'trip_trip_id_seq';
SELECT trip_id, trip_date, fare_cents, trip_status FROM toll.v_trip_current ORDER BY trip_id DESC LIMIT 3;
