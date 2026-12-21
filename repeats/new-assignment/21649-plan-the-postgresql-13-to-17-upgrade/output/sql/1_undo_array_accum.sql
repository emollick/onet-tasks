-- 1_undo_array_accum.sql      PostgreSQL 13 only. Puts array_accum back as it was.
-- Only needed if something outside the database turns out to call array_accum before the upgrade.
-- pg_upgrade will refuse to run again until 1_prep_array_accum.sql has been re-run.
\set ON_ERROR_STOP on
CREATE AGGREGATE public.array_accum(anyelement) (
    SFUNC = array_append,
    STYPE = anyarray,
    INITCOND = '{}'
);
ALTER AGGREGATE public.array_accum(anyelement) OWNER TO kcadmin;
\echo DONE: array_accum is back
