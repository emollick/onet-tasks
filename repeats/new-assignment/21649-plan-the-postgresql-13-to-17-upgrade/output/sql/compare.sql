-- compare.sql                 run on 13 just before the upgrade and on 17 just after; the two must match
-- Reads only. Takes a minute or two, nearly all of it on the last line.
\set ON_ERROR_STOP on
\pset format unaligned
\pset tuples_only on
SET extra_float_digits = 1;
SET timezone = 'America/Denver';
SET datestyle = 'ISO, MDY';

-- size in bytes of every table (pg_upgrade --link reuses the same files, so identical to the byte)
SELECT 'size ' || c.relname || ' ' || pg_relation_size(c.oid)
  FROM pg_class c WHERE c.relnamespace = 'public'::regnamespace AND c.relkind IN ('r','m')
   AND NOT EXISTS (SELECT 1 FROM pg_depend d WHERE d.classid = 'pg_class'::regclass AND d.objid = c.oid AND d.deptype = 'e')
 ORDER BY c.relname;

-- how many of each kind of thing (extension objects and array_accum left out)
SELECT 'objects ' || c.relkind::text || ' ' || count(*)
  FROM pg_class c WHERE c.relnamespace = 'public'::regnamespace
   AND NOT EXISTS (SELECT 1 FROM pg_depend d WHERE d.classid = 'pg_class'::regclass AND d.objid = c.oid AND d.deptype = 'e')
 GROUP BY c.relkind ORDER BY c.relkind;
SELECT 'constraints ' || contype::text || ' ' || count(*)
  FROM pg_constraint WHERE connamespace = 'public'::regnamespace AND contype IN ('p','u','f') GROUP BY contype ORDER BY contype;

-- logins with their passwords, and who may do what
SELECT 'logins ' || count(*) || ' ' || md5(string_agg(rolname || ':' || coalesce(rolpassword,''), ',' ORDER BY rolname COLLATE "C"))
  FROM pg_authid WHERE rolcanlogin;
SELECT 'grants ' || count(*) || ' ' || md5(string_agg(g, ',' ORDER BY g COLLATE "C")) FROM (
  SELECT c.relname || ' ' || a.grantee::regrole || ' ' || a.privilege_type AS g
    FROM pg_class c CROSS JOIN LATERAL aclexplode(c.relacl) a
   WHERE c.relnamespace = 'public'::regnamespace AND a.grantee <> 0 AND a.grantee <> c.relowner
     AND a.privilege_type <> 'MAINTAIN') x;

-- contents of the small tables
SELECT 'client '             || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY client_id))  FROM client t;
SELECT 'station '            || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY station_id)) FROM station t;
SELECT 'channel '            || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY channel_id)) FROM channel t;
SELECT 'rating '             || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY rating_id))  FROM rating t;
SELECT 'alarm_rule '         || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY rule_id))    FROM alarm_rule t;
SELECT 'portal_user_client ' || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY user_id, client_id)) FROM portal_user_client t;
SELECT 'auth_user '          || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY id))         FROM auth_user t;
SELECT 'v_station_channels ' || count(*) || ' ' || md5(string_agg(t::text, '|' ORDER BY station_id)) FROM v_station_channels t;
SELECT 'alarm_event '        || count(*) || ' last ' || max(event_id)  FROM alarm_event;
SELECT 'raw_payload last '   || max(payload_id) || ' ' || max(received_at) FROM raw_payload;

-- a full read of this year's readings
SELECT 'reading 2026 ' || count(*) || ' last ' || max(ts) FROM reading_y2026;
\qecho END
