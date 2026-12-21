-- 11_old_check.sql
-- RUN ON: OLD. After the restart, again after the FlowDeck 7.9 installer, and before every load. Reads only, apart from
-- refreshing the table list and the read permission for the move login.
\ir 00_settings.sql
\ir 01_tools_both.sql
SELECT format('GRANT SELECT ON ALL TABLES IN SCHEMA %I TO fd_move', nspname), format('GRANT SELECT ON ALL SEQUENCES IN SCHEMA %I TO fd_move', nspname)
  FROM pg_namespace WHERE nspname <> 'information_schema' AND nspname !~ '^pg_' \gexec
GRANT USAGE ON SCHEMA mig TO fd_move;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA mig TO fd_move;
REVOKE EXECUTE ON FUNCTION mig.close_doors(), mig.open_doors() FROM PUBLIC, fd_move;

\echo '--- settings'
SELECT name, setting FROM pg_settings WHERE name IN ('wal_level','max_replication_slots','max_wal_senders','wal_keep_segments','server_version','TimeZone') ORDER BY 1;
\echo '--- tables with a problem (must be empty)'
SELECT tab, verdict FROM mig.table_check WHERE verdict <> 'ok' ORDER BY 1;
CREATE TEMP VIEW unreadable AS
SELECT p.tab, p.photo_id, p.image_lo FROM mig.photo_row p JOIN pg_largeobject_metadata m ON m.oid = p.image_lo
 WHERE NOT pg_has_role('fd_move', m.lomowner, 'USAGE')
   AND NOT EXISTS (SELECT 1 FROM aclexplode(m.lomacl) e WHERE e.grantee IN (0, (SELECT oid FROM pg_roles WHERE rolname = 'fd_move')) AND e.privilege_type = 'SELECT');
\echo '--- photos by owner, and photos the move login cannot read (must be 0)'
SELECT pg_get_userbyid(lomowner) AS owner, count(*) FROM pg_largeobject_metadata GROUP BY lomowner;
SELECT count(*) AS unreadable FROM unreadable;
\echo '--- columns that hold a photo handle (expected: ship.load_photo and recv.damage_photo only)'
SELECT attrelid::regclass, attname FROM pg_attribute a JOIN pg_class c ON c.oid = attrelid JOIN pg_namespace n ON n.oid = relnamespace
 WHERE atttypid = 'oid'::regtype AND attnum > 0 AND NOT attisdropped AND relkind IN ('r','p') AND nspname <> 'information_schema' AND nspname !~ '^pg_' AND nspname <> 'mig';
\echo '--- settings tied to a login or database (carry any row over by hand into 20_new_server.sql)'
SELECT coalesce(d.datname, '(all)') AS db, coalesce(r.rolname, '(all)') AS login, s.setconfig FROM pg_db_role_setting s
  LEFT JOIN pg_database d ON d.oid = s.setdatabase LEFT JOIN pg_roles r ON r.oid = s.setrole;
\echo '--- login memberships (same)'
SELECT r.rolname AS login, g.rolname AS member_of FROM pg_auth_members m JOIN pg_roles r ON r.oid = m.member JOIN pg_roles g ON g.oid = m.roleid
 WHERE g.rolname !~ '^pg_' AND r.rolname <> 'fd_move';
\echo '--- who is connected now (compare with the connections list; repeat at 03:45, 05:05, 06:05 and a weekday noon)'
SELECT usename, application_name, client_addr, count(*) FROM pg_stat_activity WHERE backend_type = 'client backend' GROUP BY 1,2,3 ORDER BY 1,3;

DO $$ DECLARE v text;
BEGIN
  IF current_setting('wal_level') <> 'logical' THEN RAISE EXCEPTION 'wal_level is %, PostgreSQL has not been restarted', current_setting('wal_level'); END IF;
  SELECT string_agg(tab || ' (' || verdict || ')', '; ') INTO v FROM mig.table_check WHERE verdict <> 'ok';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP, do not start copying: %', v; END IF;
  IF EXISTS (SELECT 1 FROM unreadable) THEN RAISE EXCEPTION 'STOP: fd_move cannot read some photos'; END IF;
END $$;
\echo 'OLD SERVER CHECK PASSED'
