-- metrics_job.sql                                   Trading Systems Metrics
-- Nightly job behind the operations dashboard. PostgreSQL 15.
-- Loads: orders, exec_reports, heartbeats (one table per log, same column names)
--
-- v1.0  2023-05-11  K. Kowalski   first version, GW-A only
-- v2.1  2024-02-20  K. Kowalski   completion added, MFS added
-- v3.0  2025-06-03  B. Mills      split by gateway for the GW-B project
-- v3.1  2025-09-18  B. Mills      session-length constant moved to params

CREATE TEMP VIEW params AS
SELECT 390.0 AS session_minutes, 90 AS gap_floor_s;

-- first execution report back on each order = acknowledgement
CREATE TEMP VIEW ack AS
SELECT order_id, MIN(recv_ts_utc) AS ack_ts
FROM   exec_reports
GROUP  BY order_id;

CREATE TEMP VIEW rej AS
SELECT DISTINCT order_id FROM exec_reports WHERE exec_type_150 = '8';

CREATE TEMP VIEW fills AS
SELECT order_id, SUM(last_qty_32) AS filled
FROM   exec_reports WHERE exec_type_150 = 'F'
GROUP  BY order_id;

CREATE TEMP VIEW ord AS
SELECT o.order_id, o.gateway, o.qty,
       (o.decision_ts_utc AT TIME ZONE 'UTC')::date                        AS trade_date,
       EXTRACT(EPOCH FROM (o.gw_out_ts_utc - o.decision_ts_utc)) * 1000.0  AS internal_ms,
       EXTRACT(EPOCH FROM (a.ack_ts - o.gw_out_ts_utc)) * 1000.0           AS ack_ms,
       (r.order_id IS NOT NULL)::int                                       AS refused,
       COALESCE(f.filled, 0)                                               AS filled
FROM   orders o
LEFT   JOIN ack   a USING (order_id)
LEFT   JOIN rej   r USING (order_id)
LEFT   JOIN fills f USING (order_id);

-- ---------------------------------------------------------------- daily
CREATE TEMP TABLE daily AS
SELECT trade_date,
       COUNT(*)                                                            AS orders,
       PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY ack_ms)                AS m2_ack_p50_ms,
       PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY ack_ms)                AS m2_ack_p99_ms,
       SUM((COALESCE(ack_ms, 1e9) <= 2000)::int)                           AS n_timely,
       PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY internal_ms)           AS m4_int_p50_ms,
       PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY internal_ms)           AS m4_int_p99_ms,
       SUM(refused)                                                        AS n_refused,
       SUM(filled)                                                         AS qty_filled,
       SUM(qty)                                                            AS qty_sent
FROM   ord
GROUP  BY trade_date;

CREATE TEMP TABLE daily_avail AS
SELECT h.trade_date,
       100.0 * (1 - MAX(CASE WHEN h.longest_gap_s > p.gap_floor_s
                             THEN h.longest_gap_s / 60.0 ELSE 0 END)
                    / MAX(p.session_minutes))                              AS m1_avail_pct
FROM   heartbeats h CROSS JOIN params p
GROUP  BY h.trade_date;

-- -------------------------------------------------------------- monthly
CREATE TEMP TABLE monthly AS
SELECT TO_CHAR(d.trade_date, 'YYYY-MM')                                    AS month,
       COUNT(*)                                                            AS trading_days,
       SUM(d.orders)                                                       AS orders,
       AVG(v.m1_avail_pct)                                                 AS m1_avail_pct,
       AVG(d.m2_ack_p50_ms)                                                AS m2_ack_p50_ms,
       AVG(d.m2_ack_p99_ms)                                                AS m2_ack_p99_ms,
       100.0 * SUM(d.n_timely)   / SUM(d.orders)                           AS m3_timely_pct,
       AVG(d.m4_int_p50_ms)                                                AS m4_int_p50_ms,
       AVG(d.m4_int_p99_ms)                                                AS m4_int_p99_ms,
       100.0 * SUM(d.n_refused)  / SUM(d.orders)                           AS m5_refused_pct,
       100.0 * SUM(d.qty_filled) / SUM(d.qty_sent)                         AS m6_complete_pct
FROM   daily d JOIN daily_avail v USING (trade_date)
GROUP  BY 1;

-- --------------------------------------------------- by gateway, pooled
-- used for the GW-B status page; :from_date = cutover
CREATE TEMP TABLE by_gateway AS
SELECT gateway,
       COUNT(*)                                                            AS orders,
       PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY ack_ms)                AS ack_p50_ms,
       PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY ack_ms)                AS ack_p99_ms,
       PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY internal_ms)           AS int_p50_ms,
       PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY internal_ms)           AS int_p99_ms,
       SUM(refused)                                                        AS refused
FROM   ord
WHERE  trade_date >= :'from_date'
GROUP  BY gateway;

SELECT * FROM monthly    ORDER BY month;
SELECT * FROM by_gateway ORDER BY gateway;
