-- 33_new_photos.sql
-- RUN ON: NEW, after load 1 is in state r. About 215 GB in November, growing 0.3 GB a day. Load and damage photos, every one of them.
-- Copies what is missing and stops. Safe to stop with Ctrl-C and run again; run it daily until the night.
--   psql -X -d flowdeck -v mb_s=35 -v minutes=600 -f 33_new_photos.sql
-- Do not run it at the same time as a load: together they would pass the 40 MB/s the floor can stand.
\ir 00_settings.sql
\if :{?mb_s} \else \set mb_s 35 \endif
\if :{?minutes} \else \set minutes 600 \endif
CALL mig.pull_photos(:'old_conn', :mb_s, :minutes);
\echo '--- photo rows here, photos still to fetch, photos already missing on the old server'
SELECT (SELECT count(*) FROM mig.photo_row) AS photo_rows, (SELECT count(*) FROM mig.photo_missing) AS still_to_fetch,
       (SELECT count(*) FROM mig.photo_bad) AS missing_at_source, (SELECT pg_size_pretty(sum(bytes)) FROM mig.photo_done) AS copied;
\echo '--- photos on the old server that no row points to (vacuumlo removes these on Sundays; they are not copied)'
SELECT o.n - (SELECT count(*) FROM pg_largeobject_metadata) AS not_referenced FROM dblink(:'old_conn', 'SELECT count(*) FROM pg_largeobject_metadata') AS o(n bigint);
