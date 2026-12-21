-- pilot_monitor.sql   J. Davis  Sept 2025
-- runs from cron every 5 minutes on BISTPILOT, one row per rule.
-- the shell wrapper sends a text when a rule goes from ok to BAD, and nothing again until it has been ok in between.
-- everything goes to textout. numbers are from a blog post, adjust if noisy

\pset format unaligned
\pset tuples_only on

-- 1 cache hit ratio (wrapper takes the difference from the last run)
SELECT 'cache_hit', CASE WHEN round(100.0*sum(heap_blks_hit)/nullif(sum(heap_blks_hit+heap_blks_read),0),1) < 95 THEN 'BAD' ELSE 'ok' END
FROM pg_statio_user_tables;

-- 2 connections
SELECT 'connections', CASE WHEN count(*) > 38 THEN 'BAD' ELSE 'ok' END FROM pg_stat_activity WHERE backend_type = 'client backend';

-- 3 longest transaction, minutes
SELECT 'long_xact', CASE WHEN max(extract(epoch FROM now()-xact_start))/60 > 30 THEN 'BAD' ELSE 'ok' END FROM pg_stat_activity WHERE backend_type = 'client backend';

-- 4 dead rows on the dispatch table
SELECT 'dispatch_dead', CASE WHEN n_dead_tup > 50000 THEN 'BAD' ELSE 'ok' END FROM pg_stat_user_tables WHERE relname = 'dispatch_queue';

-- 5 cpu over 60 is done in the wrapper from /proc/stat
