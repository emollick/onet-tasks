-- EDWP, schema EDW_OWN
-- Extract of structure definitions, 13-NOV-2026 14:12, generated with DBMS_METADATA
-- Storage clauses removed. Partition lists shortened to the template.

CREATE TABLE edw_own.fact_scan (
  scan_date       DATE          NOT NULL,
  region_grp      VARCHAR2(2)   NOT NULL,
  tracking_no     VARCHAR2(22)  NOT NULL,
  scan_seq        NUMBER(4)     NOT NULL,
  scan_ts         TIMESTAMP(0)  NOT NULL,
  month_id        NUMBER(6)     NOT NULL,
  center_id       NUMBER(6)     NOT NULL,
  origin_hub      NUMBER(4),
  dest_hub        NUMBER(4),
  route_id        NUMBER(8),
  driver_id       NUMBER(9),
  device_id       VARCHAR2(16),
  customer_id     NUMBER(10),
  bill_ref        VARCHAR2(20),
  exception_code  VARCHAR2(4),
  service_code    VARCHAR2(3),
  zone_code       VARCHAR2(3),
  accessorial_code VARCHAR2(4),
  weight_break    NUMBER(3),
  weight_lb       NUMBER(7,2),
  on_time_flag    NUMBER(1)
)
PARTITION BY RANGE (scan_date) INTERVAL (NUMTODSINTERVAL(1,'DAY'))
SUBPARTITION BY LIST (region_grp)
SUBPARTITION TEMPLATE (SUBPARTITION sp_ec VALUES ('EC'), SUBPARTITION sp_mp VALUES ('MP'))
(PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'));

CREATE TABLE edw_own.fact_charge (
  charge_id       NUMBER(14)    NOT NULL,
  bill_date       DATE          NOT NULL,
  fiscal_week     NUMBER(6)     NOT NULL,
  customer_id     NUMBER(10)    NOT NULL,
  tracking_no     VARCHAR2(22)  NOT NULL,
  gl_account      VARCHAR2(12)  NOT NULL,
  service_code    VARCHAR2(3),
  charge_amt      NUMBER(11,2)  NOT NULL
)
PARTITION BY RANGE (bill_date) INTERVAL (NUMTODSINTERVAL(1,'DAY'))
(PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'));

CREATE TABLE edw_own.fact_package (
  tracking_no     VARCHAR2(22)  NOT NULL,
  ship_date       DATE          NOT NULL,
  customer_id     NUMBER(10)    NOT NULL,
  service_code    VARCHAR2(3),
  zone_code       VARCHAR2(3),
  accessorial_code VARCHAR2(4),
  status_code     VARCHAR2(3),
  status_ts       TIMESTAMP(0)
)
PARTITION BY RANGE (ship_date) INTERVAL (NUMTODSINTERVAL(1,'DAY'))
(PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'));

CREATE TABLE edw_own.fact_cost_alloc (
  cost_date       DATE          NOT NULL,
  month_id        NUMBER(6)     NOT NULL,
  lane_id         NUMBER(8)     NOT NULL,
  customer_id     NUMBER(10)    NOT NULL,
  service_code    VARCHAR2(3)   NOT NULL,
  zone_code       VARCHAR2(3)   NOT NULL,
  revenue_amt     NUMBER(13,4)  NOT NULL,
  cost_amt        NUMBER(13,4)  NOT NULL
)
PARTITION BY RANGE (cost_date) INTERVAL (NUMTODSINTERVAL(1,'DAY'))
(PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'));

-- Indexes
CREATE UNIQUE INDEX edw_own.ux_scan_nk ON edw_own.fact_scan (scan_date, region_grp, tracking_no, scan_seq) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ux_scan_nk NOPARALLEL;
CREATE INDEX edw_own.ix_scan_track ON edw_own.fact_scan (tracking_no) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_track NOPARALLEL;
CREATE INDEX edw_own.ix_scan_center_ts ON edw_own.fact_scan (center_id, scan_ts) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_center_ts NOPARALLEL;
CREATE INDEX edw_own.ix_scan_center ON edw_own.fact_scan (center_id) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_center NOPARALLEL;
CREATE INDEX edw_own.ix_scan_route ON edw_own.fact_scan (route_id, scan_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_route NOPARALLEL;
CREATE INDEX edw_own.ix_scan_excpt ON edw_own.fact_scan (exception_code, scan_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_excpt NOPARALLEL;
CREATE INDEX edw_own.ix_scan_driver ON edw_own.fact_scan (driver_id, scan_ts, device_id) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_driver NOPARALLEL;
CREATE INDEX edw_own.ix_scan_billref ON edw_own.fact_scan (bill_ref, scan_ts) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_billref NOPARALLEL;
CREATE INDEX edw_own.ix_scan_zone ON edw_own.fact_scan (zone_code, service_code, weight_break) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_scan_zone NOPARALLEL;
CREATE UNIQUE INDEX edw_own.pk_fact_charge ON edw_own.fact_charge (charge_id) PARALLEL 16 LOGGING;
ALTER INDEX edw_own.pk_fact_charge NOPARALLEL;
CREATE INDEX edw_own.ix_charge_cust ON edw_own.fact_charge (customer_id, bill_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_charge_cust NOPARALLEL;
CREATE INDEX edw_own.ix_charge_acct ON edw_own.fact_charge (gl_account, bill_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_charge_acct NOPARALLEL;
CREATE UNIQUE INDEX edw_own.pk_fact_package ON edw_own.fact_package (tracking_no) PARALLEL 16 LOGGING;
ALTER INDEX edw_own.pk_fact_package NOPARALLEL;
CREATE INDEX edw_own.ix_pkg_cust ON edw_own.fact_package (customer_id, ship_date) LOCAL PARALLEL 16 LOGGING;
ALTER INDEX edw_own.ix_pkg_cust NOPARALLEL;

-- Constraints
ALTER TABLE edw_own.fact_scan ADD CONSTRAINT uk_fact_scan UNIQUE (scan_date, region_grp, tracking_no, scan_seq)
  USING INDEX edw_own.ux_scan_nk ENABLE VALIDATE;
ALTER TABLE edw_own.fact_charge ADD CONSTRAINT pk_fact_charge PRIMARY KEY (charge_id)
  USING INDEX edw_own.pk_fact_charge ENABLE VALIDATE;
ALTER TABLE edw_own.fact_package ADD CONSTRAINT pk_fact_package PRIMARY KEY (tracking_no)
  USING INDEX edw_own.pk_fact_package ENABLE VALIDATE;

-- Materialized views
CREATE MATERIALIZED VIEW edw_own.mv_center_daily
PARTITION BY RANGE (scan_date) INTERVAL (NUMTODSINTERVAL(1,'DAY')) (PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'))
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT scan_date, region_grp, center_id, service_code,
       COUNT(*) AS cnt_all,
       SUM(weight_lb) AS sum_weight, COUNT(weight_lb) AS cnt_weight,
       SUM(on_time_flag) AS sum_ontime, COUNT(on_time_flag) AS cnt_ontime
FROM   edw_own.fact_scan
GROUP  BY scan_date, region_grp, center_id, service_code;

CREATE MATERIALIZED VIEW edw_own.mv_linehaul_bal
PARTITION BY RANGE (scan_date) INTERVAL (NUMTODSINTERVAL(1,'DAY')) (PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'))
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT scan_date, origin_hub, dest_hub, service_code, weight_break,
       COUNT(*) AS cnt_all,
       SUM(weight_lb) AS sum_weight, COUNT(weight_lb) AS cnt_weight
FROM   edw_own.fact_scan
GROUP  BY scan_date, origin_hub, dest_hub, service_code, weight_break;

CREATE MATERIALIZED VIEW edw_own.mv_cust_ontime
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT month_id, customer_id, service_code, dest_hub,
       COUNT(DISTINCT tracking_no) AS packages,
       SUM(on_time_flag) AS sum_ontime, COUNT(on_time_flag) AS cnt_ontime,
       COUNT(*) AS cnt_all
FROM   edw_own.fact_scan
GROUP  BY month_id, customer_id, service_code, dest_hub;

CREATE MATERIALIZED VIEW edw_own.mv_lane_cost_daily
PARTITION BY RANGE (cost_date) INTERVAL (NUMTODSINTERVAL(1,'DAY')) (PARTITION p_first VALUES LESS THAN (DATE '2024-01-01'))
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT cost_date, lane_id, service_code, zone_code,
       COUNT(*) AS cnt_all,
       SUM(cost_amt) AS sum_cost, COUNT(cost_amt) AS cnt_cost,
       SUM(revenue_amt) AS sum_revenue, COUNT(revenue_amt) AS cnt_revenue
FROM   edw_own.fact_cost_alloc
GROUP  BY cost_date, lane_id, service_code, zone_code;

CREATE MATERIALIZED VIEW edw_own.mv_price_cube
REFRESH COMPLETE ON DEMAND DISABLE QUERY REWRITE AS
SELECT month_id, lane_id, customer_id, service_code, zone_code,
       SUM(revenue_amt) AS revenue, SUM(cost_amt) AS cost,
       SUM(revenue_amt - cost_amt) AS margin,
       RANK() OVER (PARTITION BY month_id, lane_id ORDER BY SUM(revenue_amt - cost_amt) DESC) AS margin_rank
FROM   edw_own.fact_cost_alloc
GROUP  BY month_id, lane_id, CUBE (customer_id, service_code, zone_code);

CREATE MATERIALIZED VIEW edw_own.mv_rev_weekly
REFRESH COMPLETE ON DEMAND ENABLE QUERY REWRITE AS
SELECT fiscal_week, gl_account, service_code,
       COUNT(*) AS cnt_all,
       SUM(charge_amt) AS sum_charge, COUNT(charge_amt) AS cnt_charge
FROM   edw_own.fact_charge
GROUP  BY fiscal_week, gl_account, service_code;
