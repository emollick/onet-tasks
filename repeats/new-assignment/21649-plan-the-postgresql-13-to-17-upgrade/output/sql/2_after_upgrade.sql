-- 2_after_upgrade.sql         run on PostgreSQL 17, once, straight after its first start
\set ON_ERROR_STOP on
-- pg_upgrade carries extensions over at their old version; bring them up to what 17 ships
ALTER EXTENSION postgis UPDATE;
ALTER EXTENSION pg_trgm UPDATE;
ALTER EXTENSION pg_stat_statements UPDATE;

-- array_accum again, in the form 14 and later need, in case anything outside the database calls it
CREATE AGGREGATE public.array_accum(anycompatible) (
    SFUNC = array_append,
    STYPE = anycompatiblearray,
    INITCOND = '{}'
);
ALTER AGGREGATE public.array_accum(anycompatible) OWNER TO kcadmin;

SELECT extname, extversion FROM pg_extension ORDER BY 1;
\echo DONE: extensions updated, array_accum back
