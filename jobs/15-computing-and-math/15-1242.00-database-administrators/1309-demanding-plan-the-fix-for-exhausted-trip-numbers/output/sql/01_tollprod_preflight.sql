-- 01  tollprod  Preflight. Reads only, changes nothing.
-- CHG0051877.  Run as postgres on tollprod-db1:  psql -X -d tollprod -f 01_tollprod_preflight.sql
-- Stops with an error if production no longer looks like the 12 Oct 2026 dump this package was
-- written from (release 26.10 goes in on 14 Oct, so this is worth checking rather than assuming).
\set ON_ERROR_STOP on
\timing on
\echo '== disk (needs at least 375 GB free on /pgdata at every point of the change)'
\! df -BGB /pgdata /pgwal /pgarch 2>/dev/null || echo 'run on the database server to see disk'

DO $$
DECLARE
  v text; want text;
BEGIN
  IF current_database() <> 'tollprod' OR pg_is_in_recovery() THEN
    RAISE EXCEPTION 'this is % (in recovery: %), expected the tollprod primary', current_database(), pg_is_in_recovery();
  END IF;
  IF current_setting('server_version_num')::int / 10000 <> 16 THEN
    RAISE EXCEPTION 'written for PostgreSQL 16, this is %', version();
  END IF;

  -- 4-byte columns that hold a trip number or an invoice line number
  SELECT string_agg(format('%s.%s.%s', n.nspname, c.relname, a.attname), ', ' ORDER BY n.nspname, c.relname, a.attnum) INTO v
    FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
   WHERE c.relkind IN ('r','p') AND NOT c.relispartition AND a.attnum > 0 AND NOT a.attisdropped
     AND format_type(a.atttypid, a.atttypmod) IN ('integer','integer[]','toll.trip_key')
     AND (a.attname ~ '^(trip_id|posted_trip_id|last_trip_id|trip_list|lead_trip|home_ref|source_txn|source_line|invoice_line_id)$');
  want := 'audit.trip_change.trip_id, billing.dispute_item.source_txn, billing.dispute_item.source_line, '
       || 'billing.invoice_line.invoice_line_id, billing.invoice_line.trip_id, billing.line_credit.invoice_line_id, '
       || 'billing.statement_batch.trip_list, enforcement.violation_case.lead_trip, interop.away_trip.home_ref, '
       || 'interop.outbound_watermark.last_trip_id, roadside.trip_stage.posted_trip_id, toll.trip.trip_id, '
       || 'toll.trip_adjustment.trip_id';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'columns to widen have changed.\n found %\n wanted %', v, want; END IF;

  -- views and materialized views that read the two big tables
  SELECT string_agg(DISTINCT rc.oid::regclass::text, ', ' ORDER BY rc.oid::regclass::text) INTO v
    FROM pg_depend d JOIN pg_rewrite r ON r.oid = d.objid AND d.classid = 'pg_rewrite'::regclass
    JOIN pg_class rc ON rc.oid = r.ev_class
   WHERE d.refclassid = 'pg_class'::regclass
     AND d.refobjid IN ('toll.trip'::regclass, 'billing.invoice_line'::regclass, 'billing.line_credit'::regclass,
                        'enforcement.violation_case'::regclass, 'interop.away_trip'::regclass, 'roadside.trip_stage'::regclass,
                        'billing.statement_batch'::regclass, 'billing.dispute_item'::regclass, 'audit.trip_change'::regclass,
                        'toll.trip_adjustment'::regclass, 'interop.outbound_watermark'::regclass)
     AND rc.oid <> d.refobjid;
  want := 'account.v_recent_activity, billing.v_line_net, billing.v_statement_line, billing.v_unbilled_trip, '
       || 'enforcement.v_case_lead, interop.v_outbound_trip, toll.mv_plaza_month, toll.v_trip_current';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'dependent views have changed.\n found %\n wanted %', v, want; END IF;

  -- foreign keys that touch the tables being replaced
  SELECT string_agg(conname, ', ' ORDER BY conname) INTO v FROM pg_constraint
   WHERE contype = 'f' AND conparentid = 0
     AND (confrelid IN ('toll.trip'::regclass,'billing.invoice_line'::regclass) OR conrelid IN ('toll.trip'::regclass,'billing.invoice_line'::regclass));
  want := 'invoice_line_invoice_fk, invoice_line_trip_fk, line_credit_line_fk, trip_account_fk, trip_adjustment_trip_fk, trip_lane_fk';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'foreign keys have changed.\n found %\n wanted %', v, want; END IF;

  -- triggers on the tables being replaced
  SELECT string_agg(tgname, ', ' ORDER BY tgname) INTO v FROM pg_trigger
   WHERE NOT tgisinternal AND tgrelid IN ('toll.trip'::regclass,'billing.invoice_line'::regclass);
  want := 'trg_line_total, trg_line_touch, trg_trip_audit, trg_trip_no_delete, trg_trip_touch';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'triggers have changed.\n found %\n wanted %', v, want; END IF;

  -- functions with a 4-byte trip or line number in their arguments, result or body
  SELECT string_agg(p.oid::regprocedure::text, '; ' ORDER BY p.oid::regprocedure::text) INTO v
    FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
   WHERE n.nspname IN ('account','audit','billing','enforcement','interop','ops','ref','roadside','toll')
     AND p.prokind = 'f'
     AND (pg_get_functiondef(p.oid) ~ 'p_trip_id integer|p_line_id integer|p_trips integer|v_trip_id integer|v_trips integer|v_line integer|v_last integer|trip_ack');
  want := 'billing.add_invoice_line(bigint,integer,date,integer); billing.credit_line(integer,integer,character varying,character varying); '
       || 'billing.render_batch(integer,bigint); enforcement.open_case(character,character varying,integer[],bigint); '
       || 'interop.apply_acks(smallint,interop.trip_ack[]); interop.build_outbound(smallint,integer); '
       || 'toll.adjust_fare(integer,date,integer,character varying,character varying); toll.format_trip_no(integer); toll.lock_trip(integer); '
       || 'toll.post_trip(integer,timestamp with time zone,bigint,bigint,character,character varying,smallint,integer,character)';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'functions have changed.\n found %\n wanted %', v, want; END IF;

  -- row layout: the replacement tables list these columns by name and in this order
  SELECT string_agg(attname || ' ' || format_type(atttypid, atttypmod), ', ' ORDER BY attnum) INTO v
    FROM pg_attribute WHERE attrelid = 'toll.trip'::regclass AND attnum > 0 AND NOT attisdropped;
  want := 'trip_id integer, trip_date date, plaza_id smallint, lane_id integer, passage_ts timestamp with time zone, account_id bigint, '
       || 'tag_id bigint, plate_state character(2), plate_no character varying(10), axle_class smallint, fare_cents integer, '
       || 'payment_kind character(1), trip_status character(1), review_note character varying(80), created_at timestamp with time zone, '
       || 'last_modified timestamp with time zone';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'toll.trip has changed.\n found %\n wanted %', v, want; END IF;
  SELECT string_agg(attname || ' ' || format_type(atttypid, atttypmod), ', ' ORDER BY attnum) INTO v
    FROM pg_attribute WHERE attrelid = 'billing.invoice_line'::regclass AND attnum > 0 AND NOT attisdropped;
  want := 'invoice_line_id integer, invoice_id bigint, trip_id integer, trip_date date, line_kind character(1), amount_cents integer, '
       || 'fee_code character varying(12), line_status character(1), created_at timestamp with time zone, last_modified timestamp with time zone';
  IF v IS DISTINCT FROM want THEN RAISE EXCEPTION E'billing.invoice_line has changed.\n found %\n wanted %', v, want; END IF;

  SELECT string_agg(pubname, ', ') INTO v FROM pg_publication_rel pr JOIN pg_publication p ON p.oid = pr.prpubid WHERE prrelid = 'toll.trip'::regclass;
  IF v IS DISTINCT FROM 'pub_rpt' THEN RAISE EXCEPTION 'toll.trip is in publication(s) %, expected pub_rpt only', v; END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_replication_slots WHERE slot_name = 'sub_rpt' AND wal_status = 'reserved') THEN
    RAISE EXCEPTION 'slot sub_rpt is missing or losing WAL';
  END IF;
  RAISE NOTICE 'tollprod matches the 12 Oct layout';
END $$;

\echo '== how many numbers are left'
SELECT schemaname, sequencename, last_value, 2147483647 - last_value AS left_before_ceiling
  FROM pg_sequences WHERE (schemaname, sequencename) IN (('toll','trip_trip_id_seq'),('billing','invoice_line_invoice_line_id_seq'));

\echo '== reporting feed'
SELECT slot_name, active, wal_status, pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) AS behind FROM pg_replication_slots;
