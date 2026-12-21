-- fin_board_card.sql
-- Owner: Finance, Revenue Accounting (B. Perez)
-- Runs 05:35 daily. Stages the latest month for the Board scorecard.

CREATE TABLE IF NOT EXISTS fin_board_card (
    report_month     TEXT,
    route_no         INTEGER,
    day_type         TEXT,
    service_days     INTEGER,
    trips_scheduled  INTEGER,
    boardings        INTEGER,
    fare_revenue     REAL,
    loaded_at        TEXT
);

DELETE FROM fin_board_card;

INSERT INTO fin_board_card
SELECT *
  FROM mart_route_month
 WHERE report_month = (SELECT MAX(report_month) FROM mart_route_month);
