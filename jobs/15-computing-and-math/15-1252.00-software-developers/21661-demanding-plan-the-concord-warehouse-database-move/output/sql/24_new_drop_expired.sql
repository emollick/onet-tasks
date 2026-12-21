-- 24_new_drop_expired.sql
-- RUN ON: NEW, on Wednesday 3 February after the 05:10 purge on the old server.
-- The purge drops January 2026 on OLD. Dropping a table is not carried by the live copy, so it is repeated here.
\ir 00_settings.sql
SELECT format('DROP TABLE %s', n.t) FROM (SELECT inhrelid::regclass::text AS t FROM pg_inherits JOIN pg_class c ON c.oid = inhrelid WHERE c.relkind = 'r') n
 WHERE n.t LIKE '%\_p2026\_01'
   AND NOT EXISTS (SELECT 1 FROM dblink(:'old_conn', $$SELECT inhrelid::regclass::text FROM pg_inherits$$) AS o(t text) WHERE o.t = n.t) \gexec
DELETE FROM mig.move_table WHERE how = 'expires' AND to_regclass(tab) IS NULL;
SELECT * FROM mig.move_table WHERE how = 'expires';
\echo 'Empty list = done. A row above means the purge did not run on the old server: tell Kwame, /pgdata there needs the space.'
