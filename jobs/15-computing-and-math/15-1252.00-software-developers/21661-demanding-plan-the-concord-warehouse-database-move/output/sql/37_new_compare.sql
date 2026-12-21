-- 37_new_compare.sql
-- RUN ON: NEW. Compares old and new, reading both at once.
-- In the days before:  psql -X -d flowdeck -v step=plan -f 37_new_compare.sql          (Thursday 4 February, after the 3 February purge)
--                      for l in 0 1; do psql -X -d flowdeck -v step=before -v lane=$l -v lanes=2 -f 37_new_compare.sql & done; wait
-- On the night:        for l in 0 1 2 3; do psql -X -d flowdeck -v step=night -v lane=$l -v lanes=4 -f 37_new_compare.sql & done; wait
-- Then:                psql -X -d flowdeck -v step=report -f 37_new_compare.sql
-- "before" runs while the floor works. A table that is being changed can differ for a moment: run the report, then "before" again.
-- A difference that stays the same is real. Closed months must match first time.
-- Do not reset the statistics on the old server between "before" and the night: they tell us if a closed month was touched.
\ir 00_settings.sql
SELECT :'step' = 'plan' AS is_plan, :'step' IN ('before','night') AS is_run, :'step' = 'report' AS is_report \gset
\if :is_plan
  SELECT * FROM mig.make_compare_plan();
\endif
\if :is_run
  CALL mig.compare(:'old_conn', :'step', :lane, :lanes);
\endif
\if :is_report
  \echo '--- differences and anything not compared yet (must be empty for the phase you are in)'
  SELECT * FROM mig.compare_open ORDER BY 1, 2;
  SELECT phase, count(*) AS compared, sum(new_n) AS row_count, round(sum(seconds)/60, 1) AS minutes_of_work FROM mig.compare_result WHERE ok GROUP BY 1;
\endif
