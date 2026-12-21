-- holders.sql - who or what is holding back cleanup. Read-only. Used by steps 01, 07 and 26.
SELECT * FROM (
  SELECT 'stuck transaction' AS kind, gid AS name, age(transaction) AS age, 'prepared '||prepared::text AS detail FROM pg_prepared_xacts
  UNION ALL
  SELECT 'replication slot', slot_name, greatest(age(xmin), age(catalog_xmin)), slot_type||', active='||active FROM pg_replication_slots WHERE xmin IS NOT NULL OR catalog_xmin IS NOT NULL
  UNION ALL
  SELECT 'session', coalesce(usename,'(system)')||' pid '||pid, age(backend_xmin), coalesce(state,'')||' since '||coalesce(xact_start::text,'-') FROM pg_stat_activity WHERE backend_xmin IS NOT NULL AND pid <> pg_backend_pid()
  UNION ALL
  SELECT 'scratch table', c.relname, age(c.relfrozenxid), 'in '||n.nspname FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE c.relpersistence='t' AND c.relkind='r'
) h ORDER BY age DESC NULLS LAST;
