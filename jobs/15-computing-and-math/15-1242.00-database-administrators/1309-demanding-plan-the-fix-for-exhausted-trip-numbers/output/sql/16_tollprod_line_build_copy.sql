-- 16  tollprod  Build the empty replacement for billing.invoice_line and start mirroring changes into it.
-- CHG0051877.  Run as postgres on tollprod-db1, Mon 2 Nov 07:00. Online; same locking approach as script 03.
-- Needs the space released by script 15.
\set ON_ERROR_STOP on
\timing on
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM chg_ctl.milestone WHERE name = 'old trip released') THEN RAISE EXCEPTION 'old toll.trip is still on disk, there is no room for a second copy (manual 5.1)'; END IF;
END $$;
\! df -BGB /pgdata 2>/dev/null || true

BEGIN;
CREATE TABLE chg_new.invoice_line (
    invoice_line_id bigint DEFAULT nextval('billing.invoice_line_invoice_line_id_seq'::regclass) NOT NULL,
    invoice_id bigint NOT NULL,
    trip_id bigint NOT NULL,
    trip_date date NOT NULL,
    line_kind character(1) DEFAULT 'T'::bpchar NOT NULL,
    amount_cents integer NOT NULL,
    fee_code character varying(12),
    line_status character(1) DEFAULT 'O'::bpchar NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    last_modified timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT invoice_line_pkey PRIMARY KEY (invoice_line_id)
) WITH (fillfactor = '95', autovacuum_vacuum_scale_factor = '0.01', autovacuum_analyze_scale_factor = '0.005');
ALTER TABLE ONLY chg_new.invoice_line ALTER COLUMN fee_code SET STATISTICS 500;
ALTER TABLE chg_new.invoice_line OWNER TO tollprod_owner;
GRANT SELECT ON chg_new.invoice_line TO app_enforcement, app_portal, ro_support, rpt_repl;
GRANT SELECT, INSERT, DELETE, UPDATE ON chg_new.invoice_line TO app_billing;

-- Invoice lines can be deleted. A batch may read a line just before it is deleted and write it to the copy just
-- after, so deleted numbers are remembered and swept out at the end. Numbers are never reused, so the sweep is safe.
CREATE TABLE chg_ctl.line_deleted (invoice_line_id bigint PRIMARY KEY);
ALTER TABLE chg_ctl.line_deleted OWNER TO tollprod_owner;

CREATE FUNCTION chg_ctl.mirror_line() RETURNS trigger LANGUAGE plpgsql SECURITY DEFINER SET search_path = pg_catalog, pg_temp AS $$
BEGIN
  IF TG_OP = 'DELETE' OR (TG_OP = 'UPDATE' AND OLD.invoice_line_id <> NEW.invoice_line_id) THEN
    INSERT INTO chg_ctl.line_deleted VALUES (OLD.invoice_line_id) ON CONFLICT DO NOTHING;
    DELETE FROM chg_new.invoice_line WHERE invoice_line_id = OLD.invoice_line_id;
    IF TG_OP = 'DELETE' THEN RETURN NULL; END IF;
  END IF;
  INSERT INTO chg_new.invoice_line AS n (invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents, fee_code, line_status, created_at, last_modified)
  VALUES (NEW.invoice_line_id, NEW.invoice_id, NEW.trip_id, NEW.trip_date, NEW.line_kind, NEW.amount_cents, NEW.fee_code, NEW.line_status, NEW.created_at, NEW.last_modified)
  ON CONFLICT (invoice_line_id) DO UPDATE
    SET invoice_id = EXCLUDED.invoice_id, trip_id = EXCLUDED.trip_id, trip_date = EXCLUDED.trip_date, line_kind = EXCLUDED.line_kind,
        amount_cents = EXCLUDED.amount_cents, fee_code = EXCLUDED.fee_code, line_status = EXCLUDED.line_status,
        created_at = EXCLUDED.created_at, last_modified = EXCLUDED.last_modified;
  RETURN NULL;
END $$;
ALTER FUNCTION chg_ctl.mirror_line() OWNER TO tollprod_owner;
REVOKE ALL ON FUNCTION chg_ctl.mirror_line() FROM PUBLIC;
INSERT INTO chg_ctl.progress(tbl, part) VALUES ('billing.invoice_line', 'all');
COMMIT;

CALL chg_ctl.with_short_lock('ALTER TABLE chg_new.invoice_line ADD CONSTRAINT invoice_line_invoice_fk FOREIGN KEY (invoice_id) REFERENCES billing.invoice(invoice_id)');
CALL chg_ctl.with_short_lock('ALTER TABLE chg_new.invoice_line ADD CONSTRAINT invoice_line_trip_fk FOREIGN KEY (trip_id, trip_date) REFERENCES toll.trip(trip_id, trip_date)');
CALL chg_ctl.with_short_lock('CREATE TRIGGER trg_zz_mirror AFTER INSERT OR UPDATE OR DELETE ON billing.invoice_line FOR EACH ROW EXECUTE FUNCTION chg_ctl.mirror_line()');
UPDATE chg_ctl.progress SET hi_id = (SELECT last_value FROM billing.invoice_line_invoice_line_id_seq) WHERE tbl = 'billing.invoice_line';
INSERT INTO chg_ctl.milestone(name) VALUES ('line mirror on');
SELECT * FROM chg_ctl.progress WHERE tbl = 'billing.invoice_line';
