-- 05_housekeeping.sql        psql -d swdprod -f 05_housekeeping.sql      (as postgres)
-- The functions nightly.sh calls, and the ones for adding or changing tags.
-- Clearing old data means emptying one month's piece (TRUNCATE). That locks only
-- that old piece, so gateways, tickets and the dispatch board never wait for it.
\set ON_ERROR_STOP on
SET client_encoding = 'UTF8';
BEGIN;
SET ROLE bist_owner;

-- Every monthly piece, with its dates and size.
CREATE VIEW dba.month_piece AS
SELECT c.oid::regclass AS piece,
       CASE WHEN c.relname LIKE 'ticket_photo_%' THEN 'photo'
            WHEN c.relname LIKE '%\_ops' THEN 'ops' ELSE 'contract' END AS kind,
       to_date(substring(c.relname FROM '(\d{4}_\d{2})'), 'YYYY_MM') AS month_start,
       (to_date(substring(c.relname FROM '(\d{4}_\d{2})'), 'YYYY_MM') + interval '1 month')::date AS month_end,
       pg_total_relation_size(c.oid) AS bytes,
       pg_relation_size(c.oid) > 0 AS has_rows
FROM pg_class c
WHERE c.relnamespace = 'public'::regnamespace AND c.relkind = 'r'
  AND c.relname ~ '^(telemetry_reading_\d{4}_\d{2}_(ops|contract)|ticket_photo_\d{4}_\d{2})$';

-- Readings: ops pieces go 90 days after their month ends; contract pieces go 36
-- calendar months after their month ends (Exhibit C-3).
CREATE FUNCTION dba.expire_readings(p_today date DEFAULT (now() AT TIME ZONE 'America/Chicago')::date)
RETURNS text LANGUAGE plpgsql SET lock_timeout = '30s' SET timezone = 'America/Chicago' AS $$
DECLARE r record; done text := ''; n bigint;
BEGIN
  FOR r IN
    SELECT * FROM dba.month_piece
    WHERE has_rows
      AND (   (kind = 'ops'      AND month_end + 90 <= p_today)
           OR (kind = 'contract' AND month_end + interval '36 months' <= p_today))
    ORDER BY month_start
  LOOP
    EXECUTE format('TRUNCATE %s', r.piece);
    done := done || r.piece || ' ';
  END LOOP;
  -- Readings with dead-clock dates: kept 37 months from the day they ARRIVED.
  DELETE FROM public.telemetry_reading_early WHERE received_at < p_today - interval '37 months';
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN CASE WHEN done = '' THEN 'nothing due' ELSE 'emptied ' || done END
      || CASE WHEN n > 0 THEN format('; %s old bad-clock readings removed', n) ELSE '' END;
END $$;

-- Photos: the oldest month that MAY leave the screen. A month is offered only when
-- every photo in it is at least six months old and has a checked copy on the NAS.
CREATE FUNCTION dba.next_photo_month(p_today date DEFAULT (now() AT TIME ZONE 'America/Chicago')::date)
RETURNS TABLE (piece text, month_start date) LANGUAGE plpgsql STABLE SET timezone = 'America/Chicago' AS $$
DECLARE r record; missing bigint;
BEGIN
  SELECT m.* INTO r FROM dba.month_piece m WHERE m.kind = 'photo' AND m.has_rows ORDER BY m.month_start LIMIT 1;
  IF r IS NULL OR r.month_end + interval '6 months' > p_today THEN RETURN; END IF;
  EXECUTE format('SELECT count(*) FROM %s p WHERE NOT EXISTS (SELECT 1 FROM dba.photo_archive a WHERE a.photo_id = p.photo_id)', r.piece)
     INTO missing;
  IF missing > 0 THEN
    RAISE WARNING '% is old enough but % photos are not on the NAS yet', r.piece, missing;
    RETURN;
  END IF;
  piece := r.piece::text; month_start := r.month_start; RETURN NEXT;
END $$;

CREATE FUNCTION dba.remove_photo_month(p_piece text) RETURNS text
LANGUAGE plpgsql SET lock_timeout = '30s' AS $$
BEGIN
  IF p_piece IS DISTINCT FROM (SELECT n.piece FROM dba.next_photo_month() n) THEN
    RAISE EXCEPTION '% may not be removed: not the oldest month, under six months old, or not fully copied', p_piece;
  END IF;
  EXECUTE format('TRUNCATE %s', p_piece::regclass);
  RETURN 'emptied ' || p_piece;
END $$;

-- Exhibit C-4 count. Yesterday and the nine days before it; older days stay frozen.
CREATE FUNCTION dba.count_contract_readings(p_today date DEFAULT (now() AT TIME ZONE 'America/Chicago')::date, p_days int DEFAULT 10)
RETURNS text LANGUAGE plpgsql SET timezone = 'America/Chicago' AS $$
DECLARE d date; n bigint := 0; k bigint; unknown text;
BEGIN
  FOR i IN 1..p_days LOOP
    d := p_today - i;
    INSERT INTO dba.reading_day (reading_day, tag_id, expected, held)
    SELECT d, t.tag_id,
           (extract(epoch FROM (d + 1)::timestamptz - d::timestamptz) / t.scan_s)::int,
           (SELECT count(*) FROM public.telemetry_reading r
             WHERE r.tag_id = t.tag_id AND r.reading_ts >= d::timestamptz AND r.reading_ts < (d + 1)::timestamptz)
    FROM public.tag t JOIN dba.tag_policy p USING (tag_id)
    WHERE p.keep_class = 'contract' AND p.in_service <= d AND (p.out_of_service IS NULL OR p.out_of_service > d)
    ON CONFLICT (reading_day, tag_id) DO UPDATE SET expected = excluded.expected, held = excluded.held, counted_at = now();
    GET DIAGNOSTICS k = ROW_COUNT; n := n + k;
  END LOOP;
  -- tag ids nobody has told us about (usually a typing slip in a gateway)
  SELECT string_agg(DISTINCT r.tag_id::text, ', ') INTO unknown
  FROM public.telemetry_reading r
  WHERE r.reading_ts >= (p_today - 1)::timestamptz AND r.reading_ts < p_today::timestamptz
    AND NOT EXISTS (SELECT 1 FROM public.tag t WHERE t.tag_id = r.tag_id);
  DELETE FROM dba.reading_day WHERE reading_day < p_today - interval '60 months';
  RETURN format('%s tag-days counted', n) || coalesce('; UNKNOWN TAG IDS: ' || unknown, '');
END $$;

-- The answer to "are we at 99.9?" One line per contract point per month.
CREATE VIEW dba.contract_month AS
SELECT date_trunc('month', d.reading_day)::date AS month, t.site_code, t.tag_id, t.point_code, t.description,
       sum(d.expected) AS expected, sum(least(d.held, d.expected)) AS held,
       sum(d.expected - least(d.held, d.expected)) AS missing,
       round(100.0 * sum(least(d.held, d.expected)) / nullif(sum(d.expected), 0), 3) AS pct_held,
       -- already short by more than 0.1% of the whole month, unless late readings arrive
       sum(d.expected - least(d.held, d.expected)) >
         0.001 * extract(epoch FROM (date_trunc('month', d.reading_day) + interval '1 month') AT TIME ZONE 'America/Chicago'
                                    - date_trunc('month', d.reading_day) AT TIME ZONE 'America/Chicago') / t.scan_s AS below_99_9
FROM dba.reading_day d JOIN public.tag t USING (tag_id)
GROUP BY date_trunc('month', d.reading_day), t.tag_id;

-- --------------------------- tag changes -----------------------------------
-- Robert's new line, one call. Example:
--   SELECT dba.add_tag(1823, 'FR01', 'PMP_AMPS', 'Pump motor current (new sensor)', 'A', 5);
-- Equipment tags go on the 90-day list from the next month that is still empty.
CREATE FUNCTION dba.add_tag(p_tag_id int, p_site text, p_point text, p_description text, p_units text, p_scan_s int,
                            p_in_service date DEFAULT (now() AT TIME ZONE 'America/Chicago')::date + 1)
RETURNS text LANGUAGE plpgsql SET lock_timeout = '10s' SET timezone = 'America/Chicago' AS $$
DECLARE k text := dba.keep_class_for(p_point); r record; ids text; n int := 0;
BEGIN
  INSERT INTO public.tag VALUES (p_tag_id, p_site, p_point, p_description, p_units, p_scan_s, 'active');
  INSERT INTO dba.tag_policy (tag_id, keep_class, in_service) VALUES (p_tag_id, k, p_in_service);
  IF k = 'ops' THEN
    SELECT string_agg(tag_id::text, ',' ORDER BY tag_id) INTO ids FROM dba.tag_policy WHERE keep_class = 'ops';
    FOR r IN SELECT piece, 'telemetry_reading_' || to_char(month_start, 'YYYY_MM') AS parent
             FROM dba.month_piece WHERE kind = 'ops' AND month_start > now() ORDER BY month_start LOOP
      EXECUTE format('ALTER TABLE %I DETACH PARTITION %s', r.parent, r.piece);
      EXECUTE format('ALTER TABLE %I ATTACH PARTITION %s FOR VALUES IN (%s)', r.parent, r.piece, ids);
      n := n + 1;
    END LOOP;
  END IF;
  RETURN format('tag %s added at %s, kept as %s%s', p_tag_id, p_site, k, CASE WHEN n > 0 THEN format(' (%s coming months updated)', n) ELSE '' END);
END $$;

-- A planned site goes live. The date is the first full day Exhibit C should count.
--   SELECT dba.site_goes_live('HE56', '2026-12-01');
CREATE FUNCTION dba.site_goes_live(p_site text, p_first_day date) RETURNS text LANGUAGE plpgsql AS $$
DECLARE n int;
BEGIN
  UPDATE public.well_site SET status = 'active' WHERE site_code = p_site AND status = 'planned';
  IF NOT FOUND THEN RAISE EXCEPTION '% is not a planned site', p_site; END IF;
  UPDATE dba.tag_policy SET in_service = p_first_day
   WHERE tag_id IN (SELECT tag_id FROM public.tag WHERE site_code = p_site AND status = 'planned');
  UPDATE public.tag SET status = 'active' WHERE site_code = p_site AND status = 'planned';
  GET DIAGNOSTICS n = ROW_COUNT;
  RETURN format('%s live with %s tags, counted from %s', p_site, n, p_first_day);
END $$;

-- A tag is taken out of use. Its old readings stay for their full time.
--   SELECT dba.retire_tag(1034, '2026-10-15');
CREATE FUNCTION dba.retire_tag(p_tag_id int, p_last_day date) RETURNS text LANGUAGE plpgsql AS $$
BEGIN
  UPDATE public.tag SET status = 'retired' WHERE tag_id = p_tag_id;
  IF NOT FOUND THEN RAISE EXCEPTION 'no tag %', p_tag_id; END IF;
  UPDATE dba.tag_policy SET out_of_service = p_last_day + 1 WHERE tag_id = p_tag_id;
  RETURN format('tag %s retired after %s', p_tag_id, p_last_day);
END $$;
COMMIT;
RESET ROLE;
\echo '05 done: housekeeping functions ready.'
