-- 93  tollprod  BACKOUT of script 23: put the original billing.invoice_line back.
-- CHG0051877.  In window 2 before script 26: about 3 minutes. After the applications are back it needs its own outage
-- (22 first, 26 after), an emergency change, and about 40 minutes to find lines deleted since the swap.
-- It stops being possible when trip numbers pass 2,147,483,647 (about 25 Nov). Tables widened by script 24 stay widened.
\set ON_ERROR_STOP on
\timing on
BEGIN;
SET LOCAL lock_timeout = '15s';
SET LOCAL client_min_messages = warning;
DO $$ BEGIN
  IF (SELECT count(*) FROM chg_ctl.role_limit) <> 6 OR EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are not out, run script 22'; END IF;
  IF to_regclass('chg_old.invoice_line') IS NULL THEN RAISE EXCEPTION 'the old copy has been released, there is no way back'; END IF;
  IF (SELECT last_value FROM toll.trip_trip_id_seq) > 2147483647 OR (SELECT last_value FROM billing.invoice_line_invoice_line_id_seq) > 2147483647 THEN RAISE EXCEPTION 'numbers have passed 2,147,483,647, they cannot go back into 4 bytes'; END IF;
END $$;
LOCK TABLE billing.invoice_line, chg_old.invoice_line, billing.line_credit IN ACCESS EXCLUSIVE MODE;
DROP TRIGGER trg_line_total ON billing.invoice_line;
DROP TRIGGER trg_line_touch ON billing.invoice_line;
-- the original still has its own triggers; they must not add the carried-back lines to invoice totals a second time
SET LOCAL session_replication_role = replica;

INSERT INTO chg_old.invoice_line AS o (invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified)
SELECT invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified
  FROM billing.invoice_line WHERE last_modified >= (SELECT at FROM chg_ctl.milestone WHERE name = 'line swapped') - interval '1 minute'
ON CONFLICT (invoice_line_id) DO UPDATE
  SET invoice_id = EXCLUDED.invoice_id, trip_id = EXCLUDED.trip_id, trip_date = EXCLUDED.trip_date, line_kind = EXCLUDED.line_kind,
      amount_cents = EXCLUDED.amount_cents, fee_code = EXCLUDED.fee_code, line_status = EXCLUDED.line_status,
      created_at = EXCLUDED.created_at, last_modified = EXCLUDED.last_modified;
DELETE FROM chg_old.invoice_line o WHERE NOT EXISTS (SELECT 1 FROM billing.invoice_line n WHERE n.invoice_line_id = o.invoice_line_id);
SET LOCAL session_replication_role = origin;

DROP VIEW IF EXISTS billing.v_line_net;
DROP VIEW billing.v_statement_line, billing.v_unbilled_trip;
ALTER TABLE billing.line_credit DROP CONSTRAINT line_credit_line_fk;
ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNED BY NONE;
ALTER PUBLICATION pub_rpt DROP TABLE billing.invoice_line;
ALTER TABLE billing.invoice_line SET SCHEMA chg_new;
ALTER TABLE chg_old.invoice_line SET SCHEMA billing;
ALTER PUBLICATION pub_rpt ADD TABLE ONLY billing.invoice_line;
ALTER SEQUENCE billing.invoice_line_invoice_line_id_seq OWNED BY billing.invoice_line.invoice_line_id;
CREATE TRIGGER trg_zz_mirror AFTER INSERT OR UPDATE OR DELETE ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION chg_ctl.mirror_line();
ALTER TABLE billing.invoice_line ADD CONSTRAINT invoice_line_invoice_fk FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id) NOT VALID;
ALTER TABLE billing.invoice_line ADD CONSTRAINT invoice_line_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date) NOT VALID;
ALTER TABLE billing.line_credit ADD CONSTRAINT line_credit_line_fk FOREIGN KEY (invoice_line_id) REFERENCES billing.invoice_line(invoice_line_id) NOT VALID;
CREATE VIEW billing.v_line_net AS
 SELECT l.invoice_line_id,
    l.invoice_id,
    (l.amount_cents - COALESCE(sum(c.credit_cents), (0)::bigint)) AS net_cents
   FROM (billing.invoice_line l
     LEFT JOIN billing.line_credit c USING (invoice_line_id))
  GROUP BY l.invoice_line_id;
ALTER VIEW billing.v_line_net OWNER TO tollprod_owner;
GRANT SELECT ON billing.v_line_net TO app_billing, ro_support;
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
UPDATE chg_ctl.milestone SET name = 'line swap backed out ' || to_char(clock_timestamp(), 'YYYY-MM-DD HH24:MI:SS.MS') WHERE name = 'line swapped';
COMMIT;
\echo '== now script 26, then VALIDATE the three keys online'
