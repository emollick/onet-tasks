-- 23_new_check.sql
-- RUN ON: NEW, in flowdeck, after the schema is loaded, after the last load, and on Friday 5 February.
-- Compares what the two databases contain, object by object. Reads only. "final" adds the checks that only hold once loading is finished:
--   psql -X -d flowdeck -f 23_new_check.sql            psql -X -d flowdeck -v final=1 -f 23_new_check.sql
\ir 00_settings.sql
\if :{?final} \else \set final 0 \endif
SELECT dblink_connect('old', :'old_conn') AS old_server;

CREATE TEMP TABLE expected_gone(kind text, name text, why text);
INSERT INTO expected_gone VALUES
 ('index', 'intf.ux_inbound_message_payload_md5', 'MD5 is refused in FIPS mode; the sha256 index replaces it'),
 ('language', 'plpythonu', 'Python 2 does not exist on the new server; plpython3u replaces it'),
 ('language', 'plpython3u', 'replaces plpythonu'),
 ('extension', 'plpythonu', 'same'), ('extension', 'plpython3u', 'same');

\set objects 'SELECT CASE relkind WHEN ''r'' THEN ''table'' WHEN ''p'' THEN ''partitioned table'' WHEN ''i'' THEN ''index'' WHEN ''I'' THEN ''partitioned index'' WHEN ''S'' THEN ''sequence'' WHEN ''v'' THEN ''view'' WHEN ''m'' THEN ''materialized view'' END, format(''%I.%I'', nspname, relname), relpersistence::text || '' owner '' || pg_get_userbyid(relowner) FROM pg_class c JOIN pg_namespace n ON n.oid = relnamespace WHERE relkind IN (''r'',''p'',''i'',''I'',''S'',''v'',''m'') AND nspname NOT IN (''information_schema'',''mig'') AND nspname !~ ''^pg_'' AND NOT EXISTS (SELECT 1 FROM pg_depend e WHERE e.objid = c.oid AND e.classid = ''pg_class''::regclass AND e.deptype = ''e'') UNION ALL SELECT ''column'', format(''%I.%I.%I'', nspname, relname, attname), format_type(atttypid, atttypmod) || attnotnull::text || coalesce(pg_get_expr(d.adbin, d.adrelid), '''') FROM pg_attribute a JOIN pg_class c ON c.oid = attrelid JOIN pg_namespace n ON n.oid = relnamespace LEFT JOIN pg_attrdef d ON d.adrelid = attrelid AND d.adnum = attnum WHERE relkind IN (''r'',''p'') AND attnum > 0 AND NOT attisdropped AND nspname NOT IN (''information_schema'',''mig'') AND nspname !~ ''^pg_'' UNION ALL SELECT ''function'', format(''%I.%s'', nspname, p.oid::regprocedure), '''' FROM pg_proc p JOIN pg_namespace n ON n.oid = pronamespace WHERE nspname NOT IN (''information_schema'',''mig'',''public'') AND nspname !~ ''^pg_'' UNION ALL SELECT ''trigger'', format(''%s.%s'', tgrelid::regclass, tgname), tgenabled::text FROM pg_trigger WHERE NOT tgisinternal UNION ALL SELECT ''constraint'', format(''%s.%s'', conrelid::regclass, conname), replace(pg_get_constraintdef(oid), '' NOT VALID'', '''') FROM pg_constraint WHERE conrelid <> 0 AND contype IN (''p'',''f'',''u'',''c'',''x'') UNION ALL SELECT ''extension'', extname, '''' FROM pg_extension UNION ALL SELECT ''permission'', format(''%I.%I %s %s'', nspname, relname, CASE WHEN e.grantee = 0 THEN ''PUBLIC'' ELSE pg_get_userbyid(e.grantee) END, e.privilege_type), '''' FROM pg_class c JOIN pg_namespace n ON n.oid = relnamespace CROSS JOIN LATERAL aclexplode(relacl) e WHERE nspname NOT IN (''information_schema'',''mig'',''public'') AND nspname !~ ''^pg_'' AND e.grantee <> relowner'
CREATE TEMP TABLE o AS SELECT * FROM dblink('old', :'objects') AS t(kind text, name text, detail text);
CREATE TEMP TABLE n AS SELECT * FROM (:objects) AS t(kind, name, detail);

\echo '--- how many of each kind, old and new'
SELECT kind, count(o.kind) AS old, count(n.kind) AS new FROM o FULL JOIN n USING (kind, name) GROUP BY kind ORDER BY kind;

CREATE TEMP VIEW diff AS
SELECT kind, name, CASE WHEN n.kind IS NULL THEN 'MISSING ON NEW' WHEN o.kind IS NULL THEN 'ONLY ON NEW' ELSE 'DIFFERENT: ' || o.detail || ' | ' || n.detail END AS finding
  FROM o FULL JOIN n USING (kind, name)
 WHERE (o.kind IS NULL OR n.kind IS NULL OR o.detail IS DISTINCT FROM n.detail)
   AND NOT EXISTS (SELECT 1 FROM expected_gone g WHERE g.kind = kind AND g.name = name AND (g.kind, g.name) = (coalesce(o.kind, n.kind), coalesce(o.name, n.name)));
\echo '--- differences other than the ones we chose (indexes, triggers and foreign keys are missing until loading is finished)'
SELECT * FROM diff WHERE :final = 1 OR kind NOT IN ('index','partitioned index','trigger','constraint') ORDER BY 1, 2;

\echo '--- settings that must match the old server'
SELECT s.name, o.setting AS old, s.setting AS new, CASE WHEN o.setting = s.setting THEN 'ok' ELSE 'DIFFERENT' END AS verdict
  FROM pg_settings s JOIN dblink('old', $$SELECT name, setting FROM pg_settings WHERE name IN ('TimeZone','DateStyle','bytea_output','max_connections','lc_collate','lc_ctype')$$) AS o(name text, setting text) USING (name) ORDER BY 1;
SELECT datname, datcollate, datctype, datcollversion FROM pg_database WHERE datname = 'flowdeck';

\echo '--- encryption settings as built'
SHOW password_encryption;
\echo '    MD5 must be refused. An error on the next line is the right answer:'
\set ON_ERROR_STOP off
SELECT md5('x') AS "PROBLEM: MD5 works, this machine is not in FIPS mode";
\set ON_ERROR_STOP on

\echo '--- slotting score, old against new (must be 0 differences). Uses the last 20,000 slotting results as input'
WITH s AS (SELECT * FROM dblink('old', $$SELECT result_id, v, c, l, cust.uw_slot_score(v, c, l) FROM (
              SELECT result_id, (result_id % 9973) * 0.37 AS v, (item_id % 211) * 0.0125 AS c, (ARRAY['A','B','C','D'])[1 + result_id % 4] AS l
                FROM cust.uw_slot_result ORDER BY result_id DESC LIMIT 20000) x$$) AS t(id bigint, v numeric, c numeric, l text, old numeric))
SELECT count(*) AS compared, count(*) FILTER (WHERE old IS DISTINCT FROM cust.uw_slot_score(v, c, l)) AS differences FROM s;

\echo '--- indexes that did not finish building (must be empty)'
SELECT indexrelid::regclass FROM pg_index WHERE NOT indisvalid AND (:final = 1 OR (SELECT relkind FROM pg_class WHERE oid = indexrelid) = 'i');
\echo '--- backup: the archive command must no longer be the placeholder'
SELECT current_setting('archive_command') AS archive_command, CASE WHEN current_setting('archive_command') = '/bin/true' THEN 'NOT SET YET' ELSE 'set' END AS verdict;

SELECT set_config('mig.final', :'final', false);
DO $$ DECLARE v text;
BEGIN
  IF NOT EXISTS (SELECT 1 FROM o WHERE name = 'intf.ux_inbound_message_payload_sha256') THEN
    RAISE EXCEPTION 'STOP: the sha256 duplicate-message index is not on the old server. Run flowdeck-admin dedupe-index there first'; END IF;
  SELECT string_agg(kind || ' ' || name, '; ') INTO v FROM diff WHERE current_setting('mig.final') = '1' OR kind NOT IN ('index','partitioned index','trigger','constraint');
  IF v IS NOT NULL THEN RAISE EXCEPTION 'STOP, old and new differ: %', left(v, 2000); END IF;
END $$;
SELECT dblink_disconnect('old');
\echo 'NEW SERVER CHECK PASSED'
