-- ---------------------------------------------------------------
-- YardTicket 4.7.0 -> 4.6.0  ROLLBACK   build 4.7.0-rc1   L. Petrov  2026-01-12
-- CR-147
--
-- Run:  sqlite3 -bail <site>.db < rollback_4.7.0.sql
-- Stops without touching anything if a ticket has more than three
-- shares, because 4.6.0 has nowhere to put them.
-- ---------------------------------------------------------------
PRAGMA foreign_keys = OFF;
BEGIN IMMEDIATE;

CREATE TEMP TABLE _guard (ok INTEGER CHECK (ok = 1));
INSERT INTO _guard
SELECT (SELECT COUNT(*) FROM schema_version WHERE version = '4.7.0') = 1
   AND (SELECT COUNT(*) FROM ticket_split WHERE line_no > 3) = 0;
DROP TABLE _guard;

DROP VIEW v_settlement;
DROP VIEW v_open_tickets;
DROP VIEW v_daily_log;

-- ticket, with the share columns back ------------------------------
CREATE TABLE ticket_old (
  ticket_id     INTEGER PRIMARY KEY,
  ticket_no     INTEGER NOT NULL,
  direction     TEXT NOT NULL CHECK (direction IN ('I','O')),
  date_in       TEXT NOT NULL,
  time_in       TEXT NOT NULL,
  date_out      TEXT,
  time_out      TEXT,
  truck_id      INTEGER REFERENCES truck(truck_id),
  commodity_id  INTEGER NOT NULL REFERENCES commodity(commodity_id),
  cust_id_1     INTEGER REFERENCES customer(cust_id),
  pct_1         REAL,
  cust_id_2     INTEGER REFERENCES customer(cust_id),
  pct_2         REAL,
  cust_id_3     INTEGER REFERENCES customer(cust_id),
  pct_3         REAL,
  gross_lb      INTEGER,
  tare_lb       INTEGER,
  moist         REAL,
  test_wt       REAL,
  fm            REAL,
  weighmaster   TEXT,
  field         TEXT,
  void          INTEGER NOT NULL DEFAULT 0 CHECK (void IN (0,1)),
  remarks       TEXT,
  CHECK (gross_lb >= tare_lb)
);
INSERT INTO ticket_old
SELECT k.ticket_id, k.ticket_no, k.direction, k.date_in, k.time_in, k.date_out, k.time_out,
       k.truck_id, k.commodity_id,
       a.cust_id, a.pct, b.cust_id, b.pct, c.cust_id, c.pct,
       k.gross_lb, k.tare_lb, k.moist, k.test_wt, k.fm,
       k.weighmaster, k.field, k.void, k.remarks
  FROM ticket k
  LEFT JOIN ticket_split a ON a.ticket_id = k.ticket_id AND a.line_no = 1
  LEFT JOIN ticket_split b ON b.ticket_id = k.ticket_id AND b.line_no = 2
  LEFT JOIN ticket_split c ON c.ticket_id = k.ticket_id AND c.line_no = 3;
DROP TABLE ticket_audit;
DROP TABLE ticket_split;
DROP TABLE ticket;
ALTER TABLE ticket_old RENAME TO ticket;

CREATE UNIQUE INDEX uq_ticket_no ON ticket(ticket_no);
CREATE INDEX idx_ticket_date_out ON ticket(date_out);
CREATE INDEX idx_ticket_cust1 ON ticket(cust_id_1);
CREATE TRIGGER trg_ticket_nodelete BEFORE DELETE ON ticket
BEGIN
  SELECT RAISE(ABORT, 'Tickets cannot be deleted. Void the ticket instead.');
END;

-- discount schedules: only the original rows go back ----------------
CREATE TABLE disc_sched_old (
  sched_id     INTEGER PRIMARY KEY,
  commodity_id INTEGER NOT NULL REFERENCES commodity(commodity_id),
  factor       TEXT NOT NULL CHECK (factor IN ('MOIST','TW','FM')),
  from_val     REAL NOT NULL,
  to_val       REAL NOT NULL,
  cents        REAL NOT NULL,
  UNIQUE (commodity_id, factor, from_val)
);
INSERT INTO disc_sched_old
SELECT sched_id, commodity_id, factor, from_val, to_val, cents
  FROM disc_sched WHERE eff_date = '1900-01-01';
DROP TABLE disc_sched;
ALTER TABLE disc_sched_old RENAME TO disc_sched;

-- 4.6.0 views --------------------------------------------------------
CREATE VIEW v_settlement AS
WITH t AS (
  SELECT k.*, k.gross_lb - k.tare_lb AS net,
         COALESCE((SELECT SUM(d.cents) FROM disc_sched d
                    WHERE d.commodity_id = k.commodity_id
                      AND (   (d.factor = 'MOIST' AND k.moist   >= d.from_val AND k.moist   < d.to_val)
                           OR (d.factor = 'TW'    AND k.test_wt >= d.from_val AND k.test_wt < d.to_val)
                           OR (d.factor = 'FM'    AND k.fm      >= d.from_val AND k.fm      < d.to_val))), 0) AS cents
    FROM ticket k
   WHERE k.direction = 'I' AND k.void = 0 AND k.date_out IS NOT NULL
), s AS (
  SELECT ticket_id, 1 AS line_no, cust_id_1 AS cust_id, COALESCE(pct_1, 100.0) AS pct,
         net - COALESCE(ROUND(net * pct_2 / 100), 0) - COALESCE(ROUND(net * pct_3 / 100), 0) AS lb
    FROM t
  UNION ALL
  SELECT ticket_id, 2, cust_id_2, pct_2, ROUND(net * pct_2 / 100) FROM t WHERE cust_id_2 IS NOT NULL
  UNION ALL
  SELECT ticket_id, 3, cust_id_3, pct_3, ROUND(net * pct_3 / 100) FROM t WHERE cust_id_3 IS NOT NULL
)
SELECT t.ticket_id, t.ticket_no, t.date_out, m.code AS commodity, s.line_no,
       c.acct_no, c.name AS cust_name, s.pct,
       CAST(s.lb AS INTEGER) AS net_lb,
       ROUND(s.lb / m.lb_per_unit, 2) AS units,
       t.cents AS disc_cents,
       ROUND(ROUND(s.lb / m.lb_per_unit, 2) * t.cents / 100, 2) AS disc_amt
  FROM t
  JOIN s ON s.ticket_id = t.ticket_id
  JOIN customer c ON c.cust_id = s.cust_id
  JOIN commodity m ON m.commodity_id = t.commodity_id;
CREATE VIEW v_open_tickets AS
SELECT k.ticket_no, k.direction, k.date_in, k.time_in, r.tag, m.code AS commodity,
       c.name AS cust_name, COALESCE(k.gross_lb, k.tare_lb) AS first_weight
  FROM ticket k
  JOIN commodity m ON m.commodity_id = k.commodity_id
  LEFT JOIN truck r ON r.truck_id = k.truck_id
  LEFT JOIN customer c ON c.cust_id = k.cust_id_1
 WHERE k.date_out IS NULL AND k.void = 0;
CREATE VIEW v_daily_log AS
SELECT k.date_out, k.direction, m.code AS commodity, COUNT(*) AS loads,
       SUM(k.gross_lb - k.tare_lb) AS net_lb
  FROM ticket k
  JOIN commodity m ON m.commodity_id = k.commodity_id
 WHERE k.date_out IS NOT NULL AND k.void = 0
 GROUP BY k.date_out, k.direction, m.code;

DELETE FROM schema_version WHERE version = '4.7.0';

COMMIT;
PRAGMA foreign_keys = ON;
