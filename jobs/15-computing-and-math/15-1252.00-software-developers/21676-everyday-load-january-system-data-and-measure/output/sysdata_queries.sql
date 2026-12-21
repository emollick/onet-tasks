-- sysdata monthly pull: one query per workbook tab.
--
-- sysdata_load.py reads this file, so the workbook and anything run by hand
-- come from the same SQL. Everything here is SELECT only; nothing changes the
-- database, and each query stands on its own.
--
-- Running it by hand
--   All five, latest loaded month:   sqlite3 -header -column sysdata.db ".read sysdata_queries.sql"
--   Another month, inside sqlite3:   .parameter set :month "'2025-12'"     (keep both sets of quotes)
--                                    .read sysdata_queries.sql
--   A tool without parameters:       replace :month with '2025-12'
--   Left unset, :month is the latest month in load_log.
--
-- Conventions
--   Times are stored in UTC and shown in Eastern. The CASE ... '-4 hours' ELSE '-5 hours'
--   is the US clock-change rule (second Sunday in March, first Sunday in November).
--   p95 is nearest rank: the value at position ceil(0.95 x n), written (95*n + 99)/100
--   in whole numbers so rounding can't move it.
--   Minutes come out unrounded; the script rounds them to one decimal for the workbook.
--   The "-- name:" lines are how the script finds each query. Leave them in.


-- name: interfaces
-- Local calendar month. Hours with no traffic are not in interface_hour.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
hours AS (
  SELECT h.*, datetime(hour_utc,
           CASE WHEN hour_utc >= date(substr(hour_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND hour_utc <  date(substr(hour_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS hour_et
  FROM interface_hour h),
ranked AS (
  SELECT h.*,
         row_number() OVER (PARTITION BY interface_id ORDER BY records)               AS pos,
         row_number() OVER (PARTITION BY interface_id ORDER BY records DESC, hour_et) AS from_top,
         count(*)     OVER (PARTITION BY interface_id)                                AS n
  FROM hours h JOIN pick p ON substr(h.hour_et, 1, 7) = p.month),
summed AS (
  SELECT interface_id, count(*) AS n, sum(records) AS records, sum(errors) AS errors,
         max(records) AS peak, max(max_depth) AS depth,
         max(CASE WHEN from_top = 1 THEN hour_et END)              AS peak_hour,
         max(CASE WHEN pos = (95 * n + 99) / 100 THEN records END) AS p95
  FROM ranked GROUP BY interface_id)
SELECT i.interface_id                    AS "ID",
       i.name                            AS "Interface",
       i.record_unit                     AS "Unit",
       coalesce(s.n, 0)                  AS "Hours with traffic",
       coalesce(s.records, 0)            AS "Records",
       s.peak                            AS "Peak hour records",
       s.peak_hour                       AS "Peak hour starts",
       s.p95                             AS "p95 hour records",
       i.rated_rec_per_hr                AS "Rated records/hr",
       1.0 * s.peak / i.rated_rec_per_hr AS "Peak % of rated",
       coalesce(s.errors, 0)             AS "Errors",
       1.0 * s.errors / s.records        AS "Error rate",
       s.depth                           AS "Max queue depth"
FROM interface i LEFT JOIN summed s USING (interface_id)
ORDER BY i.interface_id;


-- name: batch
-- Ops days in the month. Elapsed and finish use the last OK run of the job on each ops day.
-- A job with no runs in the month is left out.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
runs AS (
  SELECT r.*,
         (strftime('%s', end_utc) - strftime('%s', start_utc)) / 60.0 AS elapsed,
         datetime(end_utc,
           CASE WHEN end_utc >= date(substr(end_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND end_utc <  date(substr(end_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS end_et,
         row_number() OVER (PARTITION BY job_name, ops_day ORDER BY start_utc, run_no) AS attempt,
         row_number() OVER (PARTITION BY job_name, ops_day, status = 'OK'
                            ORDER BY start_utc DESC, run_no DESC)                      AS from_last
  FROM job_run r JOIN pick p ON substr(r.ops_day, 1, 7) = p.month),
attempts AS (
  SELECT job_name, count(DISTINCT ops_day) AS days, count(*) AS attempts,
         sum(status <> 'OK')               AS not_ok,
         sum(attempt = 1 AND status = 'OK') AS first_ok
  FROM runs GROUP BY job_name),
good AS (          -- the run that counts: last OK per job and ops day
  SELECT job_name, ops_day, elapsed, end_et,
         row_number() OVER (PARTITION BY job_name ORDER BY elapsed)      AS pos,
         count(*)     OVER (PARTITION BY job_name)                       AS n,
         row_number() OVER (PARTITION BY job_name
                            ORDER BY julianday(end_et) - julianday(ops_day) DESC, ops_day) AS latest
  FROM runs WHERE status = 'OK' AND from_last = 1),
finished AS (
  SELECT job_name,
         avg(CASE WHEN pos IN ((n + 1) / 2, (n + 2) / 2) THEN elapsed END) AS median_elapsed,
         max(elapsed)                              AS max_elapsed,
         max(CASE WHEN latest = 1 THEN end_et END)  AS latest_finish,
         max(CASE WHEN latest = 1 THEN ops_day END) AS latest_day
  FROM good GROUP BY job_name)
SELECT j.job_name                                   AS "Job",
       j.description                                AS "Description",
       j.stage                                      AS "Stage",
       CASE j.in_stream WHEN 1 THEN 'Y' ELSE 'N' END AS "In stream",
       a.days                                       AS "Ops days run",
       a.attempts                                   AS "Attempts",
       a.not_ok                                     AS "Failed or cancelled attempts",
       1.0 * a.first_ok / a.days                    AS "First-attempt success",
       f.median_elapsed                             AS "Median elapsed (min)",
       f.max_elapsed                                AS "Max elapsed (min)",
       f.latest_finish                              AS "Latest finish",
       f.latest_day                                 AS "Ops day of latest finish"
FROM job j JOIN attempts a USING (job_name) LEFT JOIN finished f USING (job_name)
ORDER BY (SELECT min(k.rowid) FROM job k WHERE k.stage = j.stage), j.rowid;


-- name: stream
-- One row per ops day the stream ran. Finish times count OK runs only.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
runs AS (
  SELECT r.*, j.stage,
         datetime(start_utc,
           CASE WHEN start_utc >= date(substr(start_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND start_utc <  date(substr(start_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS start_et,
         datetime(end_utc,
           CASE WHEN end_utc >= date(substr(end_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND end_utc <  date(substr(end_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS end_et
  FROM job_run r JOIN job j USING (job_name) JOIN pick p ON substr(r.ops_day, 1, 7) = p.month
  WHERE j.in_stream = 1)
SELECT ops_day AS "Ops day",
       CASE strftime('%w', ops_day) WHEN '0' THEN 'Sun' WHEN '1' THEN 'Mon' WHEN '2' THEN 'Tue'
            WHEN '3' THEN 'Wed' WHEN '4' THEN 'Thu' WHEN '5' THEN 'Fri' ELSE 'Sat' END AS "Day",
       max(CASE WHEN job_name = 'ORDCUT' AND status = 'OK' THEN recs_out END) AS "Order lines at cutoff",
       min(CASE WHEN job_name = 'ORDCUT' THEN start_et END)                   AS "Stream start",
       max(CASE WHEN stage = 'WAVE'  AND status = 'OK' THEN end_et END)       AS "Waves complete",
       max(CASE WHEN stage = 'LABEL' AND status = 'OK' THEN end_et END)       AS "Labels complete",
       max(CASE WHEN stage = 'ROUTE' AND status = 'OK' THEN end_et END)       AS "Load plan complete",
       max(CASE WHEN status = 'OK' THEN end_et END)                           AS "Stream end",
       (strftime('%s', max(CASE WHEN status = 'OK' THEN end_utc END))
        - strftime('%s', min(CASE WHEN job_name = 'ORDCUT' THEN start_utc END))) / 60.0 AS "Window (min)"
FROM runs GROUP BY ops_day ORDER BY ops_day;


-- name: hosts
-- Local calendar month. Peak window is hours starting 18:00 through 01:00.
-- Blank samples (agent down) are not counted. Month-end disk is the last sample that isn't blank.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
hours AS (
  SELECT h.*, datetime(hour_utc,
           CASE WHEN hour_utc >= date(substr(hour_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND hour_utc <  date(substr(hour_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS hour_et
  FROM host_hour h),
tagged AS (
  SELECT h.*, substr(hour_et, 1, 7) AS month,
         substr(hour_et, 12, 2) IN ('18','19','20','21','22','23','00','01') AS peak
  FROM hours h),
cpu AS (
  SELECT host_name, cpu_avg_pct, peak,
         row_number() OVER (PARTITION BY host_name ORDER BY cpu_avg_pct)       AS pos,
         count(*)     OVER (PARTITION BY host_name)                            AS n,
         row_number() OVER (PARTITION BY host_name, peak ORDER BY cpu_avg_pct) AS pos_part,
         count(*)     OVER (PARTITION BY host_name, peak)                      AS n_part
  FROM tagged JOIN pick USING (month) WHERE cpu_avg_pct IS NOT NULL),
cpu_sum AS (
  SELECT host_name, count(*) AS n, max(cpu_avg_pct) AS cpu_max,
         max(CASE WHEN pos = (95 * n + 99) / 100 THEN cpu_avg_pct END)                    AS p95_all,
         max(CASE WHEN peak AND pos_part = (95 * n_part + 99) / 100 THEN cpu_avg_pct END) AS p95_peak
  FROM cpu GROUP BY host_name),
mem AS (
  SELECT host_name, max(mem_used_gb) AS mem_max FROM tagged JOIN pick USING (month) GROUP BY host_name),
disk AS (
  SELECT host_name, month, disk_used_gb, disk_alloc_gb,
         row_number() OVER (PARTITION BY host_name, month ORDER BY hour_utc DESC) AS from_last
  FROM tagged WHERE disk_used_gb IS NOT NULL)
SELECT h.host_name                      AS "Host",
       h.role                           AS "Role",
       coalesce(c.n, 0)                 AS "Hours sampled",
       c.p95_all                        AS "p95 CPU % all hours",
       c.p95_peak                       AS "p95 CPU % peak window",
       c.cpu_max                        AS "Max hourly CPU %",
       m.mem_max / h.mem_gb             AS "Max memory % of installed",
       d.disk_alloc_gb                  AS "Disk allocated GB, month end",
       d.disk_used_gb                   AS "Disk used GB, month end",
       d.disk_used_gb - b.disk_used_gb  AS "Growth since prior month end GB",
       d.disk_used_gb / d.disk_alloc_gb AS "Disk % used, month end"
FROM host h CROSS JOIN pick p
LEFT JOIN cpu_sum c USING (host_name)
LEFT JOIN mem m     USING (host_name)
LEFT JOIN disk d ON d.host_name = h.host_name AND d.from_last = 1 AND d.month = p.month
LEFT JOIN disk b ON b.host_name = h.host_name AND b.from_last = 1
                AND b.month = strftime('%Y-%m', p.month || '-01', '-1 month')
ORDER BY h.rowid;


-- name: requirements
-- Carolyn Hill's list (table requirement) measured for :month and the two months before it.
-- Which calculation a line gets is decided by the wording in requirement.measure.
-- Comparisons use the unrounded value. Margin is in the unit of the measure: positive clears
-- the target, negative is short. For % lines values and margins are fractions (0.05 = 5%).
-- November 2025 data starts on the 3rd.
WITH pick AS (
  SELECT coalesce(:month, (SELECT max(substr(source_file, -10, 4) || '-' || substr(source_file, -6, 2))
                           FROM load_log)) AS month),
months AS (
  SELECT month, 0 AS ago FROM pick
  UNION ALL SELECT strftime('%Y-%m', month || '-01', '-1 month'),  1 FROM pick
  UNION ALL SELECT strftime('%Y-%m', month || '-01', '-2 months'), 2 FROM pick),
-- interfaces, local calendar month
ihours AS (
  SELECT h.*, substr(datetime(hour_utc,
           CASE WHEN hour_utc >= date(substr(hour_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND hour_utc <  date(substr(hour_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END), 1, 7) AS month
  FROM interface_hour h),
iface AS (
  SELECT r.req_id, m.month, max(h.records) AS peak,
         1.0 * sum(h.errors) / sum(h.records) AS error_rate,
         avg(h.max_depth > r.depth_limit)     AS backed_up
  FROM requirement r JOIN ihours h USING (interface_id) JOIN months m USING (month)
  GROUP BY r.req_id, m.month),
-- servers, local calendar month
hhours AS (
  SELECT h.*, datetime(hour_utc,
           CASE WHEN hour_utc >= date(substr(hour_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND hour_utc <  date(substr(hour_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS hour_et
  FROM host_hour h WHERE cpu_avg_pct IS NOT NULL OR mem_used_gb IS NOT NULL OR disk_used_gb IS NOT NULL),
hmonth AS (
  SELECT h.*, m.month,
         substr(hour_et, 12, 2) IN ('18','19','20','21','22','23','00','01') AS peak
  FROM hhours h JOIN months m ON m.month = substr(h.hour_et, 1, 7)),
cpu AS (
  SELECT host_name, month, cpu_avg_pct, peak,
         row_number() OVER (PARTITION BY host_name, month ORDER BY cpu_avg_pct)       AS pos,
         count(*)     OVER (PARTITION BY host_name, month)                            AS n,
         row_number() OVER (PARTITION BY host_name, month, peak ORDER BY cpu_avg_pct) AS pos_part,
         count(*)     OVER (PARTITION BY host_name, month, peak)                      AS n_part
  FROM hmonth WHERE cpu_avg_pct IS NOT NULL),
cpu_sum AS (
  SELECT host_name, month,
         max(CASE WHEN pos = (95 * n + 99) / 100 THEN cpu_avg_pct END)                    AS p95_all,
         max(CASE WHEN peak AND pos_part = (95 * n_part + 99) / 100 THEN cpu_avg_pct END) AS p95_peak
  FROM cpu GROUP BY host_name, month),
mem AS (
  SELECT host_name, month, max(mem_used_gb) AS mem_max FROM hmonth GROUP BY host_name, month),
disk AS (
  SELECT host_name, month, disk_used_gb / disk_alloc_gb AS used,
         row_number() OVER (PARTITION BY host_name, month ORDER BY hour_utc DESC) AS from_last
  FROM hmonth WHERE disk_used_gb IS NOT NULL),
-- nightly stream, by ops day
jobnight AS (      -- one row per in-stream job per ops day
  SELECT m.month, r.ops_day, r.job_name, j.stage,
         max(CASE WHEN r.status = 'OK' THEN r.end_utc END) AS finish_utc,
         min(CASE WHEN r.job_name = 'ORDCUT' THEN r.start_utc END) AS cut_utc,
         (SELECT f.status = 'OK' FROM job_run f
          WHERE f.job_name = r.job_name AND f.ops_day = r.ops_day
          ORDER BY f.start_utc, f.run_no LIMIT 1) AS first_ok
  FROM job_run r JOIN job j USING (job_name) JOIN months m ON m.month = substr(r.ops_day, 1, 7)
  WHERE j.in_stream = 1
  GROUP BY m.month, r.ops_day, r.job_name, j.stage),
jobnight_et AS (
  SELECT n.*, datetime(finish_utc,
           CASE WHEN finish_utc >= date(substr(finish_utc,1,4) || '-03-01', 'weekday 0', '+7 days') || 'T07'
                 AND finish_utc <  date(substr(finish_utc,1,4) || '-11-01', 'weekday 0') || 'T06'
                THEN '-4 hours' ELSE '-5 hours' END) AS finish_et
  FROM jobnight n),
ontime AS (        -- 1 when every job of the stage finished by the time; before noon means next morning
  SELECT r.req_id, n.month, n.ops_day,
         sum(n.stage = s.stage) > 0
         AND sum(n.stage = s.stage AND coalesce(n.finish_et, '9999') >
                 datetime(date(n.ops_day, CASE WHEN r.finish_by < '12:00' THEN '+1 day' ELSE '+0 days' END)
                          || ' ' || r.finish_by)) = 0 AS ok
  FROM requirement r
  JOIN (SELECT 'Waves complete on time' AS measure, 'WAVE' AS stage
        UNION ALL SELECT 'Labels complete on time', 'LABEL'
        UNION ALL SELECT 'Load plan complete on time', 'ROUTE') s USING (measure)
  CROSS JOIN jobnight_et n
  GROUP BY r.req_id, n.month, n.ops_day),
nights AS (
  SELECT month, ops_day, (strftime('%s', max(finish_utc)) - strftime('%s', min(cut_utc))) / 60.0 AS minutes
  FROM jobnight GROUP BY month, ops_day),
measured AS (
  SELECT r.req_id, f.month, i.rated_rec_per_hr / (f.peak * r.growth_factor) AS value
  FROM requirement r JOIN iface f USING (req_id) JOIN interface i USING (interface_id)
  WHERE r.measure = 'Capacity ratio in the peak hour'
  UNION ALL
  SELECT r.req_id, f.month, f.error_rate FROM requirement r JOIN iface f USING (req_id)
  WHERE r.measure = 'Error rate for the month'
  UNION ALL
  SELECT r.req_id, f.month, f.backed_up FROM requirement r JOIN iface f USING (req_id)
  WHERE r.measure = 'Hours with a backed-up queue'
  UNION ALL
  SELECT req_id, month, avg(ok) FROM ontime GROUP BY req_id, month
  UNION ALL
  SELECT r.req_id, w.month, max(w.minutes) FROM requirement r CROSS JOIN nights w
  WHERE r.measure = 'Longest stream window' GROUP BY r.req_id, w.month
  UNION ALL
  SELECT r.req_id, n.month, avg(n.first_ok) FROM requirement r CROSS JOIN jobnight n
  WHERE r.measure = 'First-attempt success, stream jobs' GROUP BY r.req_id, n.month
  UNION ALL
  SELECT r.req_id, c.month, CASE r.measure WHEN 'p95 hourly CPU, all hours' THEN c.p95_all ELSE c.p95_peak END
  FROM requirement r JOIN cpu_sum c USING (host_name)
  WHERE r.measure IN ('p95 hourly CPU, all hours', 'p95 hourly CPU, peak window')
  UNION ALL
  SELECT r.req_id, m.month, m.mem_max / h.mem_gb
  FROM requirement r JOIN mem m USING (host_name) JOIN host h USING (host_name)
  WHERE r.measure = 'Maximum memory used'
  UNION ALL
  SELECT r.req_id, d.month, d.used FROM requirement r JOIN disk d USING (host_name)
  WHERE r.measure = 'Disk used at month end' AND d.from_last = 1),
wide AS (
  SELECT r.*, max(CASE WHEN m.ago = 2 THEN v.value END) AS v2,
              max(CASE WHEN m.ago = 1 THEN v.value END) AS v1,
              max(CASE WHEN m.ago = 0 THEN v.value END) AS v0
  FROM requirement r LEFT JOIN measured v USING (req_id) LEFT JOIN months m USING (month)
  GROUP BY r.req_id)
SELECT req_id                                          AS "Req ID",
       area                                            AS "Area",
       applies_to                                      AS "Applies to",
       measure                                         AS "Measure",
       coalesce(growth_factor, depth_limit, finish_by) AS "Growth factor / limit / time",
       unit                                            AS "Unit",
       v2                                              AS "Two months before",
       v1                                              AS "Month before",
       v0                                              AS "This month",
       must_be                                         AS "Must be",
       target                                          AS "Target",
       CASE must_be WHEN 'at least' THEN v0 - target ELSE target - v0 END AS "Margin",
       CASE WHEN v0 IS NULL THEN 'No value'
            WHEN (must_be = 'at least' AND v0 >= target) OR (must_be = 'at most' AND v0 <= target)
            THEN 'Met' ELSE 'Not met' END              AS "Met or not met",
       owner                                           AS "Owner"
FROM wide ORDER BY list_order;
