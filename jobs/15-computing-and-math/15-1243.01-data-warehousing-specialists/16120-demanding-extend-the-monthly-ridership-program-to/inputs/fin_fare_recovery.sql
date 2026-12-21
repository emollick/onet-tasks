-- fin_fare_recovery.sql
-- Owner: Finance, Revenue Accounting (B. Perez)
-- Runs 05:30 daily after the warehouse load. Feeds the fare recovery page of
-- the monthly financial statements.

DROP TABLE IF EXISTS fin_fare_recovery;

CREATE TABLE fin_fare_recovery AS
SELECT report_month,
       SUM(boardings)                                   AS boardings,
       ROUND(SUM(fare_revenue), 2)                      AS fare_revenue,
       ROUND(SUM(fare_revenue) / SUM(boardings), 4)     AS revenue_per_boarding
  FROM mart_route_month
 GROUP BY report_month
 ORDER BY report_month;
