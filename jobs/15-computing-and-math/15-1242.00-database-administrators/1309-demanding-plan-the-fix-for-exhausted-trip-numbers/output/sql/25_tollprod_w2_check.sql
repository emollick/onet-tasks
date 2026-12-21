-- 25  tollprod  Window 2 checks. Changes nothing: a trip numbered past the old ceiling is taken through posting,
-- billing, credit, statement, enforcement and interop, then rolled back.
-- CHG0051877.  Run as postgres on tollprod-db1. All checks must pass before script 26. If not, script 93.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE v text; n int; l roadside.lane; v_acct bigint; v_inv bigint; v_cycle int; v_line bigint; v_case int; v_batch int; v_net bigint; v_tag bigint; v_partner smallint;
BEGIN
  SELECT string_agg(a.attrelid::regclass || '.' || a.attname, ', ') INTO v
    FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace ns ON ns.oid = c.relnamespace
   WHERE c.relkind IN ('r','p','v') AND NOT c.relispartition AND c.relname <> 'trip_change_to_nov26' AND a.attnum > 0 AND NOT a.attisdropped
     AND ns.nspname IN ('account','audit','billing','enforcement','interop','roadside','toll')
     AND (a.atttypid IN ('integer'::regtype, 'integer[]'::regtype) OR (SELECT typbasetype FROM pg_type WHERE oid = a.atttypid) = 'integer'::regtype)
     AND a.attname ~ '^(trip_id|posted_trip_id|last_trip_id|trip_list|lead_trip|home_ref|home_trip_no|source_txn|source_line|invoice_line_id)$';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'still 4-byte: %', v; END IF;
  SELECT count(*) INTO n FROM pg_index WHERE indrelid = 'billing.invoice_line'::regclass AND indisvalid;
  IF n <> 4 THEN RAISE EXCEPTION '% valid indexes on billing.invoice_line, expected 4', n; END IF;
  SELECT count(*) INTO n FROM pg_trigger WHERE tgrelid = 'billing.invoice_line'::regclass AND NOT tgisinternal;
  IF n <> 2 THEN RAISE EXCEPTION '% triggers on billing.invoice_line, expected 2', n; END IF;
  IF EXISTS (SELECT 1 FROM pg_publication_tables WHERE schemaname IN ('chg_old','chg_new','chg_ctl')) THEN RAISE EXCEPTION 'a superseded table is still published'; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_publication_tables WHERE schemaname = 'billing' AND tablename = 'invoice_line') THEN RAISE EXCEPTION 'billing.invoice_line is not published'; END IF;

  SELECT * INTO l FROM roadside.lane ORDER BY lane_id LIMIT 1;
  SELECT i.invoice_id, i.account_id, i.cycle_id INTO v_inv, v_acct, v_cycle FROM billing.invoice i WHERE i.account_id IS NOT NULL AND i.cycle_id IS NOT NULL ORDER BY i.invoice_id DESC LIMIT 1;
  SELECT tag_id INTO v_tag FROM account.tag ORDER BY tag_id LIMIT 1;
  SELECT partner_id INTO v_partner FROM interop.outbound_watermark ORDER BY partner_id LIMIT 1;
  BEGIN
    INSERT INTO toll.trip(trip_id, trip_date, plaza_id, lane_id, passage_ts, account_id, tag_id, fare_cents, payment_kind)
      VALUES (3000000000, current_date, l.plaza_id, l.lane_id, now(), v_acct, v_tag, 100, 'I');
    IF NOT EXISTS (SELECT 1 FROM billing.v_unbilled_trip WHERE trip_id = 3000000000) THEN RAISE EXCEPTION 'v_unbilled_trip'; END IF;
    v_line := billing.add_invoice_line(v_inv, 3000000000, current_date, 100);
    INSERT INTO billing.invoice_line(invoice_line_id, invoice_id, trip_id, trip_date, line_kind, amount_cents) VALUES (3000000000, v_inv, 3000000000, current_date, 'F', 50);
    PERFORM billing.credit_line(3000000000, 20, 'TEST', 'CHG0051877');
    SELECT net_cents INTO v_net FROM billing.v_line_net WHERE invoice_line_id = 3000000000;
    IF v_net <> 30 THEN RAISE EXCEPTION 'v_line_net gave %', v_net; END IF;
    IF (SELECT trip_no FROM billing.v_statement_line WHERE invoice_line_id = v_line) <> 'BC3000000000' THEN RAISE EXCEPTION 'v_statement_line'; END IF;
    PERFORM toll.adjust_fare(3000000000, current_date, 90, 'TEST', 'CHG0051877');
    IF NOT EXISTS (SELECT 1 FROM audit.trip_change WHERE trip_id = 3000000000) THEN RAISE EXCEPTION 'audit'; END IF;
    v_batch := billing.render_batch(v_cycle, v_acct);
    IF NOT (3000000000 = ANY (SELECT unnest(trip_list) FROM billing.statement_batch WHERE batch_id = v_batch)) THEN RAISE EXCEPTION 'render_batch'; END IF;
    v_case := enforcement.open_case('TX', 'CHGTEST', ARRAY[3000000000], 90);
    IF (SELECT trip_id FROM enforcement.v_case_lead WHERE case_id = v_case) <> 3000000000 THEN RAISE EXCEPTION 'open_case'; END IF;
    UPDATE interop.outbound_watermark SET last_trip_id = 2999999999 WHERE partner_id = v_partner;
    PERFORM interop.build_outbound(v_partner, -1);
    IF (SELECT last_trip_id FROM interop.outbound_watermark WHERE partner_id = v_partner) <> 3000000000 THEN RAISE EXCEPTION 'build_outbound'; END IF;
    PERFORM interop.apply_acks(v_partner, ARRAY[ROW(3000000000, current_date, '00', 90)::interop.trip_ack]);
    IF (SELECT disposition FROM interop.away_trip WHERE home_ref = 3000000000) <> '00' THEN RAISE EXCEPTION 'apply_acks'; END IF;
    UPDATE roadside.trip_stage SET posted_trip_id = 3000000000 WHERE stage_id = (SELECT max(stage_id) FROM roadside.trip_stage);
    RAISE EXCEPTION USING errcode = 'ZZ999', message = 'undo the test rows';
  EXCEPTION WHEN sqlstate 'ZZ999' THEN RAISE NOTICE 'trip 3,000,000,000 went through every stage and was rolled back';
  END;
  RAISE NOTICE 'window 2 checks passed';
END $$;
