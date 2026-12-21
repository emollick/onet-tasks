-- 01_tools_both.sql
-- RUN ON: OLD in the 9-10 January window (called by 10_old_prepare.sql), and
--         NEW after the schema is loaded (called by 22_new_after_schema.sql).
-- Safe to run again. Everything lives in its own schema, "mig", and 70_cleanup.sql removes it.
-- Works on PostgreSQL 11 and 16. Uses no MD5, because the new server refuses it.

SET client_min_messages = warning;
CREATE SCHEMA IF NOT EXISTS mig;
REVOKE ALL ON SCHEMA mig FROM PUBLIC;

-- ---------------------------------------------------------------- what moves, and in which load
CREATE TABLE IF NOT EXISTS mig.move_table (
  tab   text PRIMARY KEY,              -- schema.table
  wave  int,                           -- 1 small and reference, 2 large open, 3 monthly partitions, 4 change log; null = not copied
  how   text NOT NULL);                -- live copy / copied on the night / expires

TRUNCATE mig.move_table;
INSERT INTO mig.move_table(tab, wave, how)
SELECT t, 1, 'live copy' FROM unnest(ARRAY[
  'audit.login_history',
  'cfg.device','cfg.label_template','cfg.location','cfg.operator','cfg.parameter','cfg.printer','cfg.printer_map_legacy',
  'cfg.reason_code','cfg.site','cfg.sorter','cfg.sorter_lane','cfg.user_account','cfg.user_role','cfg.wave_template','cfg.zone',
  'cust.uw_claim','cust.uw_slot_result','cust.uw_store_calendar',
  'event.alert','event.battery_swap',
  'intf.host_ack','intf.item_staging','intf.job_run','intf.order_staging',
  'inv.adjustment','inv.cycle_count','inv.hold','inv.item','inv.item_slot','inv.item_uom','inv.lot','inv.lot_alias','inv.on_hand','inv.replen_task',
  'lab.label_queue','lab.serial_block',
  'ord.allocation','ord.customer','ord.order_header','ord.order_note','ord.route','ord.substitution',
  'pick.assignment','pick.labor_std','pick.short_pick','pick.tote','pick.voice_session','pick.wave','pick.wave_order','pick.wave_release_queue',
  'recv.appointment','recv.damage_photo','recv.po_line','recv.purchase_order','recv.receipt','recv.receipt_line',
  'rpt.daily_lane_totals','rpt.hourly_throughput','rpt.operator_day',
  'ship.bol','ship.load_photo','ship.load_plan','ship.stop','ship.trailer',
  -- added by FlowDeck 7.9
  'intf.outbound_retry','event.lane_balance','cfg.dock_profile']) t
UNION ALL
SELECT t, 2, 'live copy' FROM unnest(ARRAY[
  'intf.inbound_message','intf.outbound_message','inv.movement','inv.lpn','lab.label_print_log',
  'ord.order_line','ship.carton','event.exception_log']) t
UNION ALL SELECT 'audit.change_log', 4, 'live copy'
UNION ALL SELECT t, NULL, 'copied on the night' FROM unnest(ARRAY['rt.plc_heartbeat','rt.tote_position']) t;

-- Monthly partitions are read from the database, because the list changes every month.
-- January 2026 is dropped by the monthly purge on 3 February, before the move, so it is not copied.
INSERT INTO mig.move_table(tab, wave, how)
SELECT format('%I.%I', n.nspname, c.relname),
       CASE WHEN c.relname LIKE '%\_p2026\_01' THEN NULL ELSE 3 END,
       CASE WHEN c.relname LIKE '%\_p2026\_01' THEN 'expires' ELSE 'live copy' END
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid AND c.relkind = 'r' JOIN pg_namespace n ON n.oid = c.relnamespace
 WHERE i.inhparent IN ('event.scan_event'::regclass,'event.divert_event'::regclass,'event.conveyor_fault'::regclass,'pick.pick_task'::regclass);

-- One look at every table: is it on the list, does it exist, can changes to it be copied?
CREATE OR REPLACE VIEW mig.table_check AS
WITH here AS (
  SELECT c.oid, format('%I.%I', n.nspname, c.relname) AS tab, c.relpersistence, c.relreplident
    FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
   WHERE c.relkind = 'r' AND n.nspname NOT IN ('pg_catalog','information_schema','mig') AND n.nspname !~ '^pg_')
SELECT coalesce(h.tab, m.tab) AS tab, m.wave, m.how,
  CASE
    WHEN m.tab IS NULL THEN 'NOT ON THE LIST'
    WHEN h.tab IS NULL THEN 'ON THE LIST BUT NOT IN THE DATABASE'
    WHEN h.relpersistence <> 'p' AND m.wave IS NOT NULL THEN 'UNLOGGED TABLE IN A LIVE COPY'
    WHEN m.wave IS NOT NULL AND h.relreplident <> 'f'
     AND NOT EXISTS (SELECT 1 FROM pg_index x WHERE x.indrelid = h.oid AND x.indisvalid
                       AND ((h.relreplident = 'd' AND x.indisprimary) OR (h.relreplident = 'i' AND x.indisreplident)))
      THEN 'NO ROW IDENTITY: updates would fail on the old server'
    ELSE 'ok' END AS verdict
  FROM here h FULL JOIN mig.move_table m ON m.tab = h.tab;

-- ---------------------------------------------------------------- client logins
CREATE TABLE IF NOT EXISTS mig.client_role (rolname text PRIMARY KEY);
INSERT INTO mig.client_role VALUES
  ('flowdeck_owner'),('flowdeck_app'),('rf_gateway'),('plc_bridge'),('labelwright'),('voxpick'),
  ('host_erp'),('ugs_bi'),('yardapp'),('claims_portal'),('slotting')
ON CONFLICT DO NOTHING;                -- monitor, repl and fd_move stay open

-- Shut: clients are refused loudly. A program that was missed cannot write to the wrong side unnoticed.
CREATE OR REPLACE FUNCTION mig.close_doors() RETURNS int LANGUAGE plpgsql AS $$
DECLARE r text; n int;
BEGIN
  FOR r IN SELECT rolname FROM mig.client_role LOOP EXECUTE format('ALTER ROLE %I NOLOGIN', r); END LOOP;
  SELECT count(pg_terminate_backend(a.pid)) INTO n FROM pg_stat_activity a
   WHERE a.usename IN (SELECT rolname FROM mig.client_role);
  RETURN n;
END $$;
CREATE OR REPLACE FUNCTION mig.open_doors() RETURNS void LANGUAGE plpgsql AS $$
DECLARE r text;
BEGIN FOR r IN SELECT rolname FROM mig.client_role LOOP EXECUTE format('ALTER ROLE %I LOGIN', r); END LOOP; END $$;

-- ---------------------------------------------------------------- marks and heartbeat
CREATE TABLE IF NOT EXISTS mig.mark (name text PRIMARY KEY, lsn pg_lsn, at timestamptz NOT NULL DEFAULT clock_timestamp());
CREATE TABLE IF NOT EXISTS mig.heartbeat (id int PRIMARY KEY, at timestamptz NOT NULL);

-- ---------------------------------------------------------------- copy one small table over the wire
CREATE OR REPLACE FUNCTION mig.copy_table_from(p_conn text, p_tab text) RETURNS bigint LANGUAGE plpgsql AS $$
DECLARE v_cols text; v_defs text; n bigint;
BEGIN
  SELECT string_agg(quote_ident(attname), ',' ORDER BY attnum),
         string_agg(quote_ident(attname) || ' ' || format_type(atttypid, atttypmod), ',' ORDER BY attnum)
    INTO v_cols, v_defs FROM pg_attribute WHERE attrelid = p_tab::regclass AND attnum > 0 AND NOT attisdropped;
  EXECUTE format('TRUNCATE %s', p_tab::regclass);
  EXECUTE format('INSERT INTO %s(%s) SELECT * FROM public.dblink(%L, %L) AS t(%s)',
                 p_tab::regclass, v_cols, p_conn, format('SELECT %s FROM %s', v_cols, p_tab), v_defs);
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;

-- ---------------------------------------------------------------- sequences
-- Sets every local sequence to the other side's value plus p_gap. Never moves a sequence backwards.
CREATE OR REPLACE FUNCTION mig.sync_sequences(p_conn text, p_gap bigint)
RETURNS TABLE(seq text, other_side bigint, set_to bigint) LANGUAGE plpgsql AS $$
DECLARE r record; v_here bigint; v_left int;
BEGIN
  CREATE TEMP TABLE IF NOT EXISTS seq_other(s text PRIMARY KEY, v bigint);
  DELETE FROM seq_other;
  INSERT INTO seq_other SELECT * FROM public.dblink(p_conn,
     $q$SELECT format('%I.%I', schemaname, sequencename), last_value FROM pg_sequences WHERE schemaname <> 'mig'$q$) AS t(s text, v bigint);
  SELECT count(*) INTO v_left FROM (
     SELECT format('%I.%I', schemaname, sequencename) AS s FROM pg_sequences WHERE schemaname <> 'mig') l FULL JOIN seq_other o USING (s)
     WHERE l.s IS NULL OR o.s IS NULL;
  IF v_left > 0 THEN RAISE EXCEPTION '% sequence(s) exist on one side only', v_left; END IF;
  FOR r IN SELECT s, v FROM seq_other WHERE v IS NOT NULL ORDER BY s LOOP
    SELECT p.last_value INTO v_here FROM pg_sequences p WHERE format('%I.%I', p.schemaname, p.sequencename) = r.s;
    IF coalesce(v_here, 0) < r.v + p_gap THEN PERFORM setval(r.s::regclass, r.v + p_gap, true); END IF;
    seq := r.s; other_side := r.v; set_to := greatest(coalesce(v_here, 0), r.v + p_gap);
    RETURN NEXT;
  END LOOP;
END $$;

-- ---------------------------------------------------------------- photos
-- Load and damage photos are "large objects". A live copy does not carry them. The rows in ship.load_photo and
-- recv.damage_photo do arrive by live copy, so the work list is: rows here whose photo is not here yet.
-- Photos never change once written, so each one is copied once. Handle number, owner and permissions are kept,
-- and the SHA-256 of what was stored is checked against the other side.
CREATE TABLE IF NOT EXISTS mig.photo_todo (image_lo oid PRIMARY KEY);
CREATE TABLE IF NOT EXISTS mig.photo_done (image_lo oid PRIMARY KEY, bytes bigint, sha256 text, copied_at timestamptz DEFAULT clock_timestamp());
CREATE TABLE IF NOT EXISTS mig.photo_bad  (image_lo oid PRIMARY KEY, noted_at timestamptz DEFAULT clock_timestamp());  -- row exists, photo already gone at the source

CREATE OR REPLACE VIEW mig.photo_row AS
  SELECT image_lo, 'ship.load_photo'::text AS tab, photo_id, taken_at FROM ship.load_photo WHERE image_lo IS NOT NULL
  UNION ALL
  SELECT image_lo, 'recv.damage_photo', photo_id, taken_at FROM recv.damage_photo WHERE image_lo IS NOT NULL;

CREATE OR REPLACE VIEW mig.photo_missing AS
  SELECT p.* FROM mig.photo_row p
   WHERE NOT EXISTS (SELECT 1 FROM pg_largeobject_metadata m WHERE m.oid = p.image_lo)
     AND NOT EXISTS (SELECT 1 FROM mig.photo_bad b WHERE b.image_lo = p.image_lo);

-- p_mb_s: ceiling in MB/s on the wire (0 = none).   p_minutes: stop after this long; run again to carry on.
CREATE OR REPLACE PROCEDURE mig.pull_photos(p_conn text, p_mb_s numeric DEFAULT 35, p_minutes int DEFAULT 600) LANGUAGE plpgsql AS $$
DECLARE
  v_batch oid[]; r record; v_data bytea; v_wire bigint; n bigint := 0; a record; v_acl text;
  t_start timestamptz := clock_timestamp(); t0 timestamptz; v_wait numeric;
BEGIN
  IF NOT pg_try_advisory_lock(41872, 1) THEN RAISE NOTICE 'another photo copy is running, nothing to do'; RETURN; END IF;
  TRUNCATE mig.photo_todo;
  INSERT INTO mig.photo_todo SELECT DISTINCT image_lo FROM mig.photo_missing;
  COMMIT;
  IF EXISTS (SELECT 1 FROM mig.photo_todo) THEN
    PERFORM public.dblink_connect('photos', p_conn);
    LOOP
      t0 := clock_timestamp(); v_wire := 0;
      SELECT array_agg(image_lo) INTO v_batch FROM (SELECT image_lo FROM mig.photo_todo ORDER BY image_lo LIMIT 50) x;
      EXIT WHEN v_batch IS NULL OR clock_timestamp() > t_start + make_interval(mins => p_minutes);
      -- base64 rather than hex: a third less traffic on the old server's 1 Gb card
      FOR r IN SELECT * FROM public.dblink('photos', format($q$
            SELECT m.oid, encode(x.d, 'base64'), encode(sha256(x.d), 'hex'), pg_get_userbyid(m.lomowner), m.lomacl::text
              FROM pg_largeobject_metadata m CROSS JOIN LATERAL (SELECT lo_get(m.oid) AS d OFFSET 0) x
             WHERE m.oid = ANY (%L::oid[])$q$, v_batch::text)) AS t(lo oid, b64 text, sha text, owner text, acl text)
      LOOP
        v_data := decode(r.b64, 'base64');
        v_wire := v_wire + length(r.b64);
        PERFORM lo_from_bytea(r.lo, v_data);
        IF encode(sha256(lo_get(r.lo)), 'hex') <> r.sha THEN RAISE EXCEPTION 'photo % did not arrive intact', r.lo; END IF;
        EXECUTE format('ALTER LARGE OBJECT %s OWNER TO %I', r.lo, r.owner);
        FOREACH v_acl IN ARRAY coalesce(r.acl::aclitem[]::text[], '{}') LOOP
          FOR a IN SELECT CASE WHEN e.grantee = 0 THEN 'PUBLIC' ELSE quote_ident(pg_get_userbyid(e.grantee)) END AS who, e.privilege_type AS priv
                     FROM aclexplode(ARRAY[v_acl::aclitem]) e LOOP
            EXECUTE format('GRANT %s ON LARGE OBJECT %s TO %s', a.priv, r.lo, a.who);
          END LOOP;
        END LOOP;
        INSERT INTO mig.photo_done(image_lo, bytes, sha256) VALUES (r.lo, octet_length(v_data), r.sha)
          ON CONFLICT (image_lo) DO UPDATE SET bytes = excluded.bytes, sha256 = excluded.sha256, copied_at = clock_timestamp();
        n := n + 1;
      END LOOP;
      INSERT INTO mig.photo_bad(image_lo) SELECT o FROM unnest(v_batch) o
       WHERE NOT EXISTS (SELECT 1 FROM pg_largeobject_metadata m WHERE m.oid = o) ON CONFLICT DO NOTHING;
      DELETE FROM mig.photo_todo WHERE image_lo = ANY (v_batch);
      COMMIT;
      IF p_mb_s > 0 THEN
        v_wait := v_wire / (p_mb_s * 1048576) - extract(epoch FROM clock_timestamp() - t0);
        IF v_wait > 0 THEN PERFORM pg_sleep(v_wait); END IF;
      END IF;
    END LOOP;
    PERFORM public.dblink_disconnect('photos');
  END IF;
  PERFORM pg_advisory_unlock(41872, 1);
  RAISE NOTICE 'photos copied this run: %', n;
END $$;

-- ---------------------------------------------------------------- comparison
-- Row count plus an order-independent hash of every row. The settings are fixed so both versions print a row the same way.
CREATE OR REPLACE FUNCTION mig.fingerprint(p_tab text, p_where text, OUT n bigint, OUT h numeric) LANGUAGE plpgsql
  SET timezone = 'UTC' SET datestyle = 'ISO, MDY' SET bytea_output = 'hex' SET intervalstyle = 'postgres' AS $$
BEGIN
  IF p_where = 'count' THEN
    EXECUTE format('SELECT count(*) FROM %s', p_tab::regclass) INTO n; h := 0;
  ELSE
    EXECUTE format('SELECT count(*), coalesce(sum(hashtextextended((t.*)::text, 0)), 0) FROM %s t WHERE %s', p_tab::regclass, p_where) INTO n, h;
  END IF;
END $$;

CREATE OR REPLACE FUNCTION mig.changes_seen(p_tab text) RETURNS bigint LANGUAGE sql AS
$$ SELECT n_tup_ins + n_tup_upd + n_tup_del FROM pg_stat_user_tables WHERE relid = p_tab::regclass $$;

CREATE TABLE IF NOT EXISTS mig.compare_plan (tab text, phase text, clause text, size bigint, PRIMARY KEY (tab, phase, clause));
CREATE TABLE IF NOT EXISTS mig.compare_result (
  tab text, phase text, clause text, old_n bigint, new_n bigint, old_h numeric, new_h numeric, old_changes bigint,
  seconds numeric, ok boolean, at timestamptz DEFAULT clock_timestamp());

-- Closed months and the settled 97% of the large tables are compared in the days before; the rest on the night.
CREATE OR REPLACE FUNCTION mig.make_compare_plan() RETURNS TABLE(phase text, parts bigint) LANGUAGE plpgsql AS $$
DECLARE r record; w bigint; v_open date := (date_trunc('month', now()) - interval '1 month')::date;
BEGIN
  DELETE FROM mig.compare_plan;
  FOR r IN SELECT m.tab, m.wave, pg_total_relation_size(m.tab::regclass) AS size,
                  (SELECT a.attname FROM pg_index x JOIN pg_attribute a ON a.attrelid = x.indrelid AND a.attnum = x.indkey[0]
                    WHERE x.indrelid = m.tab::regclass AND x.indisprimary AND x.indnkeyatts = 1) AS pk
             FROM mig.move_table m WHERE m.how <> 'expires' LOOP
    IF r.wave = 3 THEN
      INSERT INTO mig.compare_plan VALUES (r.tab, CASE WHEN to_date(right(r.tab, 7), 'YYYY_MM') >= v_open THEN 'night' ELSE 'before' END, 'true', r.size);
    ELSIF r.tab = 'event.exception_log' THEN
      INSERT INTO mig.compare_plan VALUES (r.tab, 'before', format('logged_at < %L AND logged_at >= %L', current_date - 7, current_date - 390), r.size),
                                          (r.tab, 'night',  format('logged_at >= %L', current_date - 7), r.size/50);
    ELSIF r.wave IN (2, 4) THEN
      EXECUTE format('SELECT (max(%I) * 0.97)::bigint FROM %s', r.pk, r.tab) INTO w;
      w := coalesce(w, 0);
      INSERT INTO mig.compare_plan VALUES (r.tab, 'before', format('%I <= %s', r.pk, w), r.size),
                                          (r.tab, 'night',  format('%I > %s', r.pk, w), r.size/30),
                                          (r.tab, 'night',  'count', r.size/10);
    ELSE
      INSERT INTO mig.compare_plan VALUES (r.tab, 'night', 'true', r.size);
    END IF;
  END LOOP;
  RETURN QUERY SELECT p.phase, count(*) FROM mig.compare_plan p GROUP BY 1 ORDER BY 1;
END $$;

-- A closed month that was touched after it was compared is put on the night's list. Run once, before the night comparison.
CREATE OR REPLACE FUNCTION mig.add_touched_months(p_conn text) RETURNS bigint LANGUAGE plpgsql AS $$
DECLARE n bigint;
BEGIN
  INSERT INTO mig.compare_plan
  SELECT b.tab, 'night', b.clause, b.size FROM mig.compare_plan b
    LEFT JOIN LATERAL (SELECT c.ok, c.old_changes FROM mig.compare_result c
                        WHERE c.tab = b.tab AND c.phase = 'before' ORDER BY c.at DESC LIMIT 1) c ON true
   WHERE b.phase = 'before' AND b.clause = 'true'
     AND (c.ok IS NOT TRUE OR c.old_changes IS DISTINCT FROM
          (SELECT v FROM public.dblink(p_conn, format('SELECT mig.changes_seen(%L)', b.tab)) AS t(v bigint)))
  ON CONFLICT DO NOTHING;
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN n;
END $$;

-- Run from several psql windows at once: lanes 0..p_lanes-1. Both servers work at the same time.
CREATE OR REPLACE PROCEDURE mig.compare(p_conn text, p_phase text, p_lane int, p_lanes int) LANGUAGE plpgsql AS $$
DECLARE r record; o record; l record; t0 timestamptz;
BEGIN
  PERFORM public.dblink_connect('cmp', p_conn);
  FOR r IN SELECT * FROM (SELECT p.*, (row_number() OVER (ORDER BY size DESC, tab, clause) - 1) % p_lanes AS lane
                            FROM mig.compare_plan p WHERE p.phase = p_phase) x WHERE lane = p_lane ORDER BY size DESC LOOP
    t0 := clock_timestamp();
    PERFORM public.dblink_send_query('cmp', format('SELECT f.n, f.h, mig.changes_seen(%L) FROM mig.fingerprint(%L, %L) f', r.tab, r.tab, r.clause));
    SELECT * INTO l FROM mig.fingerprint(r.tab, r.clause);
    SELECT * INTO o FROM public.dblink_get_result('cmp') AS t(n bigint, h numeric, c bigint);
    PERFORM * FROM public.dblink_get_result('cmp') AS t(n bigint, h numeric, c bigint);   -- clears the connection
    INSERT INTO mig.compare_result(tab, phase, clause, old_n, new_n, old_h, new_h, old_changes, seconds, ok)
    VALUES (r.tab, p_phase, r.clause, o.n, l.n, o.h, l.h, o.c, round(extract(epoch FROM clock_timestamp() - t0)::numeric, 1),
            o.n = l.n AND o.h = l.h);
    COMMIT;
  END LOOP;
  PERFORM public.dblink_disconnect('cmp');
END $$;

-- Latest result for each planned item; anything not "ok" stops the night.
CREATE OR REPLACE VIEW mig.compare_open AS
SELECT p.phase, p.tab, p.clause, c.old_n, c.new_n, CASE WHEN c.tab IS NULL THEN 'NOT COMPARED' ELSE 'DIFFERENT' END AS verdict
  FROM mig.compare_plan p
  LEFT JOIN LATERAL (SELECT * FROM mig.compare_result c WHERE c.tab = p.tab AND c.phase = p.phase AND c.clause = p.clause
                      ORDER BY c.at DESC LIMIT 1) c ON true
 WHERE c.ok IS NOT TRUE;

RESET client_min_messages;
