-- 30_old_add_load.sql
-- RUN ON: OLD. Adds one load to the live copy. Follow at once with 31_new_start_load.sql on NEW.
--   psql -X -d flowdeck -v wave=1 -f 30_old_add_load.sql
-- wave 1 small and reference tables | 2 large open tables | 3 monthly partitions | 4 audit.change_log on its own
-- Why in loads: while a table is being copied the old server must keep all its log files. /pgwal has 71 GB free and cannot grow.
\ir 00_settings.sql
\ir 11_old_check.sql
SET lock_timeout = '5s';         -- never make the floor wait for us; run again if this gives up
SELECT 'CREATE PUBLICATION fd_move' WHERE NOT EXISTS (SELECT 1 FROM pg_publication WHERE pubname = 'fd_move') \gexec
SELECT 'ALTER PUBLICATION fd_move ADD TABLE ' || string_agg(m.tab, ', ' ORDER BY m.tab)
  FROM mig.move_table m
 WHERE m.wave = :wave AND NOT EXISTS (SELECT 1 FROM pg_publication_tables p WHERE p.pubname = 'fd_move' AND format('%I.%I', p.schemaname, p.tablename) = m.tab)
HAVING count(*) > 0 \gexec
SELECT m.wave, count(*) AS on_the_list, count(p.tablename) AS in_the_live_copy FROM mig.move_table m
  LEFT JOIN pg_publication_tables p ON p.pubname = 'fd_move' AND format('%I.%I', p.schemaname, p.tablename) = m.tab
 WHERE m.wave IS NOT NULL GROUP BY 1 ORDER BY 1;
