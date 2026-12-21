-- 32_new_indexes.sql
-- RUN ON: NEW, when a load has reached state r. Builds the indexes of that load from the definitions on the old server.
-- Built here from scratch, so they are in the right order for Red Hat 9. Run up to 8 windows at once (lane 0..7):
--   for l in 0 1 2 3 4 5 6 7; do psql -X -d flowdeck -v wave=3 -v lane=$l -v lanes=8 -f 32_new_indexes.sql & done; wait
-- Then once, for the partitioned tables, after wave 3:   psql -X -d flowdeck -v wave=parents -f 32_new_indexes.sql
\ir 00_settings.sql
SELECT :'wave' = 'parents' AS parents \gset
SELECT dblink_connect('old', :'old_conn') AS old_server;
CREATE TEMP TABLE old_index AS
SELECT * FROM dblink('old', $$
  SELECT format('%I.%I', n.nspname, c.relname), format('%I.%I', n.nspname, i.relname), c.relkind::text, pg_get_indexdef(x.indexrelid), pg_relation_size(i.oid),
         (SELECT format('%I.%I', pn.nspname, pi.relname) FROM pg_inherits h JOIN pg_class pi ON pi.oid = h.inhparent JOIN pg_namespace pn ON pn.oid = pi.relnamespace WHERE h.inhrelid = i.oid)
    FROM pg_index x JOIN pg_class i ON i.oid = x.indexrelid JOIN pg_class c ON c.oid = x.indrelid JOIN pg_namespace n ON n.oid = c.relnamespace
   WHERE n.nspname NOT IN ('pg_catalog','information_schema','mig') AND n.nspname !~ '^pg_' AND c.relkind IN ('r','p','m')$$)
   AS t(tab text, idx text, kind text, def text, size bigint, parent text);
DELETE FROM old_index WHERE idx = 'intf.ux_inbound_message_payload_md5';     -- refused by FIPS; sha256 index takes its place
SELECT dblink_disconnect('old');
SET maintenance_work_mem = '8GB';

\if :parents
  -- the umbrella index on each partitioned table, then each month's index attached to it
  SELECT def FROM old_index WHERE kind = 'p' AND to_regclass(idx) IS NULL ORDER BY idx \gexec
  SELECT format('ALTER INDEX %s ATTACH PARTITION %s', parent, idx) FROM old_index o
   WHERE parent IS NOT NULL AND kind = 'r' AND to_regclass(idx) IS NOT NULL
     AND NOT EXISTS (SELECT 1 FROM pg_inherits h WHERE h.inhrelid = to_regclass(o.idx)) ORDER BY parent, idx \gexec
  -- materialized views and the tables filled on the night
  SELECT def FROM old_index o WHERE to_regclass(idx) IS NULL AND (kind = 'm' OR tab IN (SELECT tab FROM mig.move_table WHERE wave IS NULL)) ORDER BY idx \gexec
  \echo '--- indexes on the old server that are still not here (must be empty)'
  SELECT idx, tab FROM old_index WHERE to_regclass(idx) IS NULL ORDER BY 1;
\else
  -- a half-built index from an interrupted run is removed first
  SELECT format('DROP INDEX %s', x.indexrelid::regclass) FROM pg_index x JOIN old_index o ON to_regclass(o.idx) = x.indexrelid
    JOIN mig.move_table m ON m.tab = o.tab AND m.wave = :wave
   WHERE NOT x.indisvalid AND o.kind = 'r' AND abs(hashtext(o.tab)) % :lanes = :lane \gexec
  -- months: plain build. Tables that are being written to: CONCURRENTLY, so the live copy does not stall.
  SELECT CASE WHEN m.wave = 3 THEN o.def ELSE regexp_replace(o.def, '^CREATE (UNIQUE )?INDEX ', 'CREATE \1INDEX CONCURRENTLY ') END
    FROM old_index o JOIN mig.move_table m ON m.tab = o.tab
   WHERE m.wave = :wave AND o.kind = 'r' AND to_regclass(o.idx) IS NULL AND abs(hashtext(o.tab)) % :lanes = :lane
   ORDER BY o.size DESC \gexec
\endif
SELECT to_char(clock_timestamp(), 'HH24:MI') AS finished;
