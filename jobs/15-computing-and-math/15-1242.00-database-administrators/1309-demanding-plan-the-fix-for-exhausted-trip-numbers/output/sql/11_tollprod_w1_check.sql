-- 11  tollprod  Window 1 checks. Changes nothing: the test posting is rolled back (it uses up one number).
-- CHG0051877.  Run as postgres on tollprod-db1. All checks must pass before script 12. If not, script 91.
\set ON_ERROR_STOP on
\timing on
DO $$
DECLARE v text; n int; v_id bigint; v_again bigint; l roadside.lane;
BEGIN
  -- types
  SELECT string_agg(format('%s.%s', a.attrelid::regclass, a.attname), ', ') INTO v
    FROM pg_attribute a WHERE (a.attrelid::regclass::text, a.attname) IN (('toll.trip','trip_id'),('toll.trip_adjustment','trip_id'),
       ('roadside.trip_stage','posted_trip_id'),('interop.away_trip','home_ref'),('interop.outbound_watermark','last_trip_id'))
     AND a.atttypid <> 'bigint'::regtype;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'still 4-byte: %', v; END IF;
  -- shape of the new toll.trip against the old one (the new one has January 2027 as well)
  SELECT count(*) INTO n FROM pg_inherits WHERE inhparent = 'toll.trip'::regclass;
  IF n < 97 OR n < (SELECT count(*) FROM pg_inherits WHERE inhparent = 'chg_old.trip'::regclass) THEN RAISE EXCEPTION '% partitions', n; END IF;
  SELECT count(*) INTO n FROM pg_index WHERE indrelid = 'toll.trip'::regclass AND indisvalid;
  IF n <> 5 THEN RAISE EXCEPTION '% valid indexes on toll.trip, expected 5', n; END IF;
  SELECT count(*) INTO n FROM pg_trigger WHERE tgrelid = 'toll.trip'::regclass AND NOT tgisinternal;
  IF n <> 3 THEN RAISE EXCEPTION '% triggers on toll.trip, expected 3', n; END IF;
  SELECT count(*) INTO n FROM pg_publication_tables WHERE pubname = 'pub_rpt' AND schemaname = 'toll' AND tablename ~ '^trip_y';
  IF n < 97 THEN RAISE EXCEPTION '% partitions published, expected 97', n; END IF;
  IF EXISTS (SELECT 1 FROM pg_publication_tables WHERE schemaname IN ('chg_old','chg_new','chg_ctl')) THEN RAISE EXCEPTION 'a superseded table is still published'; END IF;
  IF pg_get_serial_sequence('toll.trip','trip_id') IS DISTINCT FROM 'toll.trip_trip_id_seq' THEN RAISE EXCEPTION 'counter is not owned by the new table'; END IF;

  -- post a trip as the gateway does, then have the lane repeat it; then one numbered past the old ceiling
  SELECT * INTO l FROM roadside.lane ORDER BY lane_id LIMIT 1;
  BEGIN
    SET LOCAL ROLE app_posting;
    v_id    := toll.post_trip(l.lane_id, '2026-10-25 00:00:00.000001-05', NULL, NULL, 'TX', 'CHGTEST', 2::smallint, 100, 'V');
    v_again := toll.post_trip(l.lane_id, '2026-10-25 00:00:00.000001-05', NULL, NULL, 'TX', 'CHGTEST', 2::smallint, 100, 'V');
    RESET ROLE;
    IF v_id IS NULL OR v_id <> v_again THEN RAISE EXCEPTION 'post_trip gave % then %', v_id, v_again; END IF;
    INSERT INTO toll.trip(trip_id, trip_date, plaza_id, lane_id, passage_ts, fare_cents, payment_kind)
      VALUES (3000000000, '2026-10-25', l.plaza_id, l.lane_id, '2026-10-25 00:00:00.000002-05', 100, 'V');
    -- (an update past the ceiling has to wait for window 2, when audit.trip_change is widened)
    PERFORM toll.adjust_fare(v_id, '2026-10-25', 90, 'TEST', 'CHG0051877');
    IF (SELECT new_fare_cents FROM toll.trip_adjustment WHERE trip_id = v_id) <> 90 THEN RAISE EXCEPTION 'adjust_fare'; END IF;
    IF toll.format_trip_no(3000000000) <> 'BC3000000000' OR toll.format_trip_no(v_id) <> 'BC' || lpad(v_id::text, 10, '0') THEN RAISE EXCEPTION 'format_trip_no'; END IF;
    RAISE EXCEPTION USING errcode = 'ZZ999', message = 'undo the test rows';
  EXCEPTION WHEN sqlstate 'ZZ999' THEN RAISE NOTICE 'test posting worked and was rolled back';
  END;
  RAISE NOTICE 'window 1 checks passed';
END $$;

-- comparison of the newest months once more, old copy against new
SELECT o.m AS month, o.n AS rows_old, w.n AS rows_new, o.n = w.n AND o.c = w.c AS ok
  FROM (SELECT date_trunc('month', trip_date)::date m, count(*) n, sum(fare_cents) c FROM chg_old.trip WHERE trip_date >= '2026-10-01' GROUP BY 1) o
  FULL JOIN (SELECT date_trunc('month', trip_date)::date m, count(*) n, sum(fare_cents) c FROM toll.trip WHERE trip_date >= '2026-10-01' GROUP BY 1) w USING (m);
