-- 0_check_17.sql              run on the empty 17 during its test start (port 5433). Reads only.
\pset footer off
SHOW server_version;
SHOW shared_buffers;
SELECT default_version AS postgis_17,
       EXISTS (SELECT 1 FROM pg_extension_update_paths('postgis') p
                WHERE p.source = '3.4.2' AND p.target = a.default_version AND p.path IS NOT NULL) AS can_update_from_3_4_2
  FROM pg_available_extensions a WHERE name = 'postgis';
SELECT count(*) AS login_rules, count(error) AS bad_login_rules FROM pg_hba_file_rules;
