-- 52_new_matviews.sql                                                       THE NIGHT, at the same time as the comparison
-- RUN ON: NEW. Materialized views are not carried by the live copy; they are worked out again here.
-- Also run once on Thursday 4 February so that the first time is not the night.
\ir 00_settings.sql
\timing on
SET work_mem = '1GB';
REFRESH MATERIALIZED VIEW rpt.mv_claims_by_route;
REFRESH MATERIALIZED VIEW rpt.mv_item_velocity;
REFRESH MATERIALIZED VIEW rpt.mv_lane_accuracy;
ANALYZE rpt.mv_claims_by_route; ANALYZE rpt.mv_item_velocity; ANALYZE rpt.mv_lane_accuracy;
ANALYZE event.scan_event; ANALYZE event.divert_event; ANALYZE event.conveyor_fault; ANALYZE pick.pick_task;   -- partitioned parents are not analyzed automatically
