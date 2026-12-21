-- ============================================================================
-- 11_OUT_scan_event_bigint_backout.sql
-- ============================================================================
-- Purpose      : Put the scan number back to integer, the scan time back to
--                the plain handheld clock, and the functions and views back as
--                they were.
-- Objects      : As script 11.
-- Rules        : KY-02, KY-04, DT-01, PR-01
-- Run          : Only in the outage, and only while the scan number is below
--                2,147,483,647. Run the back-outs of scripts 13 and 12 first.
-- Expected time: about 21 minutes, as script 11 without the counts
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 11_OUT_scan_event_bigint.sql again.
-- Note         : Back-outs are run in reverse order of the scripts. In the
--                outage, restoring the 22:15 snapshot is quicker than this if
--                several large scripts have run.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 11_OUT_scan_event_bigint_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW inbound.v_exception_aging;
DROP VIEW inbound.v_receiving_today;
ALTER TABLE coldchain.probe_check DROP CONSTRAINT fk_probe_check_scan;
ALTER TABLE inbound.box_exceptions DROP CONSTRAINT fk_box_exceptions_scan;
ALTER TABLE sales.claim DROP CONSTRAINT fk_claim_scan;
DROP INDEX inbound.ix_scan_event_site_scanned;
SELECT last_value AS seq_last, is_called AS seq_called FROM inbound.scan_event_scan_event_id_seq \gset
ALTER TABLE inbound.scan_event ALTER COLUMN scan_event_id DROP IDENTITY;
DO $$
DECLARE tz text;
BEGIN
  SELECT 'CASE site_code ' || string_agg(format('WHEN %L THEN %L', site_code, time_zone), ' ' ORDER BY site_code) || ' END' INTO tz FROM ref.site;
  EXECUTE format('ALTER TABLE inbound.scan_event ALTER COLUMN scan_event_id TYPE integer, ALTER COLUMN scanned_at TYPE timestamp USING scanned_at AT TIME ZONE %s', tz);
END $$;
CREATE SEQUENCE inbound.scan_event_scan_event_id_seq AS integer OWNED BY inbound.scan_event.scan_event_id;
SELECT setval('inbound.scan_event_scan_event_id_seq', :seq_last, :'seq_called');
ALTER TABLE inbound.scan_event ALTER COLUMN scan_event_id SET DEFAULT nextval('inbound.scan_event_scan_event_id_seq');
GRANT USAGE ON SEQUENCE inbound.scan_event_scan_event_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE inbound.scan_event_scan_event_id_seq TO etl_rw;
COMMENT ON COLUMN inbound.scan_event.scanned_at IS 'Clock on the handheld at the moment of the scan.';
CREATE INDEX ix_scan_event_day ON inbound.scan_event USING btree (((scanned_at)::date), site_code);
ALTER TABLE inbound.box_exceptions ALTER COLUMN scan_event_id TYPE integer;
ALTER TABLE coldchain.probe_check ALTER COLUMN scan_ref TYPE integer;
ALTER TABLE sales.claim ALTER COLUMN evidence_scan_id TYPE integer;
ALTER TABLE inbound.box_exceptions ADD CONSTRAINT fk_box_exceptions_scan FOREIGN KEY (scan_event_id) REFERENCES inbound.scan_event (scan_event_id);
ALTER TABLE sales.claim ADD CONSTRAINT fk_claim_scan FOREIGN KEY (evidence_scan_id) REFERENCES inbound.scan_event (scan_event_id);
DROP FUNCTION inbound.fn_record_scan(text, text, bigint, text, text, timestamp without time zone);
CREATE FUNCTION inbound.fn_record_scan(p_site_code text, p_device_id text, p_device_seq bigint, p_barcode text, p_event_type text, p_scanned_at timestamp without time zone) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_box_id bigint;
  v_scan_id integer;
BEGIN
  SELECT box_id INTO STRICT v_box_id FROM inbound.box WHERE box_barcode = p_barcode;
  -- handhelds re-post the whole buffer until they get an ack
  INSERT INTO inbound.scan_event (site_code, device_id, device_seq, box_id, event_type, scanned_at)
  VALUES (p_site_code, p_device_id, p_device_seq, v_box_id, p_event_type, p_scanned_at)
  ON CONFLICT (site_code, device_id, device_seq) DO NOTHING
  RETURNING scan_event_id INTO v_scan_id;
  IF v_scan_id IS NULL THEN
    SELECT scan_event_id INTO v_scan_id FROM inbound.scan_event
     WHERE site_code = p_site_code AND device_id = p_device_id AND device_seq = p_device_seq;
  END IF;
  RETURN v_scan_id;
END $$;
DROP FUNCTION inbound.fn_open_exception(bigint, text, text);
CREATE FUNCTION inbound.fn_open_exception(p_scan_event_id integer, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO inbound.box_exceptions (scan_event_id, reason_code, note) VALUES (p_scan_event_id, p_reason_code, p_note)
  RETURNING box_exception_id INTO v_id;
  RETURN v_id;
END $$;
DROP FUNCTION portal.fn_submit_claim(bigint, bigint, bigint, numeric);
CREATE FUNCTION portal.fn_submit_claim(p_invoice_line_id bigint, p_grower_id bigint, p_evidence_scan_id integer, p_amount numeric) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_customer_id bigint := current_setting('app.customer_id')::bigint;
  v_no text;
BEGIN
  PERFORM 1 FROM sales.invoice_line l JOIN sales.invoice i USING (invoice_id) WHERE l.invoice_line_id = p_invoice_line_id AND i.customer_id = v_customer_id;
  IF NOT FOUND THEN RAISE EXCEPTION 'invoice line % is not on this account', p_invoice_line_id; END IF;
  INSERT INTO sales.claim (claim_no, customer_id, invoice_line_id, grower_id, evidence_scan_id, claim_status, claimed_amount)
  VALUES ('CL-' || to_char(now(), 'YYMMDDHH24MISSMS'), v_customer_id, p_invoice_line_id, p_grower_id, p_evidence_scan_id, 'OPEN', p_amount)
  RETURNING claim_no INTO v_no;
  RETURN v_no;
END $$;
CREATE VIEW inbound.v_exception_aging AS
 SELECT e.box_exception_id, e.reason_code, s.site_code, s.box_id, now() - e.created_at AS age
   FROM inbound.box_exceptions e
   JOIN inbound.scan_event s USING (scan_event_id)
  WHERE e.resolved_at IS NULL;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE inbound.v_exception_aging TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE inbound.v_exception_aging TO etl_rw;
GRANT SELECT ON TABLE inbound.v_exception_aging TO bi_ro;
CREATE VIEW inbound.v_receiving_today AS
 SELECT site_code, count(*) AS boxes_received
   FROM inbound.scan_event s
  WHERE event_type = 'RECV'::text AND scanned_at::date = CURRENT_DATE
  GROUP BY site_code;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE inbound.v_receiving_today TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE inbound.v_receiving_today TO etl_rw;
GRANT SELECT ON TABLE inbound.v_receiving_today TO bi_ro;
ANALYZE inbound.scan_event;
COMMIT;
