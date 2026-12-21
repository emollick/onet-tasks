-- 1_prep_array_accum.sql      run on PostgreSQL 13, in the week before the upgrade
-- pg_upgrade refuses to run while public.array_accum(anyelement) exists.
-- Only one thing in the database uses it, the view v_station_channels. This points the view at the
-- built-in array_agg (same result), checks the result row by row, then drops the aggregate.
-- All or nothing: if any line fails, nothing is changed. Owner and grants on the view are kept.
\set ON_ERROR_STOP on
BEGIN;
SET LOCAL lock_timeout = '5s';

CREATE TEMP TABLE before_change ON COMMIT DROP AS SELECT * FROM public.v_station_channels;

CREATE OR REPLACE VIEW public.v_station_channels AS
 SELECT s.station_id,
    s.station_code,
    s.name,
    s.client_id,
    count(*) AS n_channels,
    array_to_string(array_agg(c.param_code ORDER BY c.param_code), ', '::text) AS channels
   FROM (public.station s
     JOIN public.channel c USING (station_id))
  WHERE (c.active AND (s.retired_on IS NULL))
  GROUP BY s.station_id, s.station_code, s.name, s.client_id;

DO $$
DECLARE n bigint;
BEGIN
  SELECT count(*) INTO n FROM (
    (TABLE before_change EXCEPT ALL TABLE public.v_station_channels)
    UNION ALL
    (TABLE public.v_station_channels EXCEPT ALL TABLE before_change)) d;
  IF n <> 0 THEN
    RAISE EXCEPTION 'view gives % different rows, nothing changed', n;
  END IF;
END $$;

DROP AGGREGATE public.array_accum(anyelement);
COMMIT;
\echo DONE: view changed, array_accum dropped
