-- 23  tollprod  Window 2. Exchange billing.invoice_line for its replacement.
-- CHG0051877.  Run as postgres on tollprod-db1 after script 22. Planned 1 min 46 s (rehearsed 1 min 25 s).
-- One transaction: if any line fails, nothing has changed. Backout after commit: script 93.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE o record; n record; since timestamptz := now() - interval '1 day';
BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are still connected, run script 22'; END IF;
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 THEN RAISE EXCEPTION 'run script 22 first'; END IF;
  IF NOT EXISTS (SELECT 1 FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line' AND finished_at IS NOT NULL) THEN RAISE EXCEPTION 'copy not finished'; END IF;
  IF NOT EXISTS (SELECT 1 FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line') OR EXISTS (SELECT 1 FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line' AND NOT ok) THEN RAISE EXCEPTION 'comparison missing or not clean, run script 19'; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_trigger WHERE tgrelid = 'billing.invoice_line'::regclass AND tgname = 'trg_zz_mirror' AND tgenabled = 'O') THEN RAISE EXCEPTION 'mirror trigger is not on'; END IF;
  SELECT count(*) c, sum(amount_cents) f, sum(hashint8extended(invoice_line_id::bigint, trip_id::bigint + ascii(line_status))::numeric) h INTO o FROM billing.invoice_line WHERE last_modified >= since;
  SELECT count(*) c, sum(amount_cents) f, sum(hashint8extended(invoice_line_id, trip_id + ascii(line_status))::numeric) h INTO n FROM chg_new.invoice_line WHERE last_modified >= since;
  IF o IS DISTINCT FROM n THEN RAISE EXCEPTION 'last day differs: old % new %', o, n; END IF;
  IF EXISTS (SELECT 1 FROM chg_ctl.line_deleted d JOIN chg_new.invoice_line l USING (invoice_line_id)) THEN RAISE EXCEPTION 'a deleted line is still in the copy'; END IF;
  RAISE NOTICE 'last day agrees: % lines', o.c;
END $$;

BEGIN;
SET LOCAL lock_timeout = '15s';
SET LOCAL client_min_messages = warning;
LOCK TABLE billing.invoice_line, chg_new.invoice_line, billing.line_credit IN ACCESS EXCLUSIVE MODE;

DROP VIEW billing.v_line_net, billing.v_statement_line, billing.v_unbilled_trip;
ALTER TABLE billing.line_credit DROP CONSTRAINT line_credit_line_fk;
ALTER TABLE billing.invoice_line DROP CONSTRAINT IF EXISTS invoice_line_trip_fk, DROP CONSTRAINT IF EXISTS invoice_line_invoice_fk;
DROP TRIGGER trg_zz_mirror ON billing.invoice_line;

ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNED BY NONE;
ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq AS bigint;

ALTER PUBLICATION pub_rpt DROP TABLE billing.invoice_line;
ALTER TABLE billing.invoice_line SET SCHEMA chg_old;
ALTER TABLE chg_new.invoice_line SET SCHEMA billing;
ALTER PUBLICATION pub_rpt ADD TABLE ONLY billing.invoice_line;
ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNED BY billing.invoice_line.invoice_line_id;

CREATE TRIGGER trg_line_total AFTER INSERT OR DELETE OR UPDATE OF amount_cents ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION billing.roll_invoice_total();
CREATE TRIGGER trg_line_touch BEFORE UPDATE ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION toll.touch_last_modified();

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
ALTER VIEW billing.v_statement_line OWNER TO tollprod_owner;
ALTER VIEW billing.v_unbilled_trip OWNER TO tollprod_owner;
GRANT SELECT ON billing.v_statement_line, billing.v_unbilled_trip TO ro_support, app_billing;
GRANT SELECT ON billing.v_statement_line TO app_portal;
GRANT SELECT ON billing.v_unbilled_trip TO app_enforcement;

-- v_line_net comes back in script 24, after line_credit has been widened.
ALTER TABLE billing.line_credit ADD CONSTRAINT line_credit_line_fk FOREIGN KEY (invoice_line_id) REFERENCES billing.invoice_line(invoice_line_id) NOT VALID;

INSERT INTO chg_ctl.milestone(name) VALUES ('line swapped') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp(), lsn = pg_current_wal_lsn();
COMMIT;
SELECT schemaname, sequencename, data_type, last_value FROM pg_sequences WHERE sequencename = 'invoice_line_invoice_line_id_seq';
SELECT * FROM billing.v_statement_line LIMIT 3;
