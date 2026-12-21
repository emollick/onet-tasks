-- ---------------------------------------------------------------
-- YardTicket 4.6.0 -> 4.7.0      build 4.7.0-rc1      L. Petrov  2026-01-12
-- CR-147: ticket shares, dated discount schedules, ticket audit
--
-- Run:  sqlite3 -bail <site>.db < upgrade_4.7.0.sql
-- (-bail matters: the first error has to stop the run)
-- ---------------------------------------------------------------
PRAGMA foreign_keys = OFF;
BEGIN IMMEDIATE;

-- stop here if 4.7.0 is already on, or if this is not a 4.6.0 database
CREATE TEMP TABLE _guard (ok INTEGER CHECK (ok = 1));
INSERT INTO _guard
SELECT (SELECT COUNT(*) FROM schema_version WHERE version = '4.7.0') = 0
   AND (SELECT COUNT(*) FROM schema_version WHERE version = '4.6.0') = 1;
DROP TABLE _guard;

DROP VIEW v_settlement;
DROP VIEW v_open_tickets;
DROP VIEW v_daily_log;

-- 1. shares -----------------------------------------------------
CREATE TABLE ticket_split (
  ticket_id  INTEGER NOT NULL REFERENCES ticket(ticket_id),
  line_no    INTEGER NOT NULL CHECK (line_no BETWEEN 1 AND 6),
  cust_id    INTEGER NOT NULL REFERENCES customer(cust_id),
  pct        REAL    NOT NULL CHECK (pct > 0 AND pct <= 100),
  PRIMARY KEY (ticket_id, line_no)
);

INSERT INTO ticket_split (ticket_id, line_no, cust_id, pct)
SELECT ticket_id, 1, cust_id_1, pct_1 FROM ticket WHERE pct_1 > 0;
INSERT INTO ticket_split (ticket_id, line_no, cust_id, pct)
SELECT ticket_id, 2, cust_id_2, pct_2 FROM ticket WHERE pct_2 > 0;
INSERT INTO ticket_split (ticket_id, line_no, cust_id, pct)
SELECT ticket_id, 3, cust_id_3, pct_3 FROM ticket WHERE pct_3 > 0;

CREATE INDEX idx_split_cust ON ticket_split(cust_id);

-- 2. rebuild ticket without the six share columns ----------------
CREATE TABLE ticket_new (
  ticket_id     INTEGER PRIMARY KEY,
  ticket_no     INTEGER NOT NULL,
  direction     TEXT NOT NULL CHECK (direction IN ('I','O')),
  date_in       TEXT NOT NULL,
  time_in       TEXT NOT NULL,
  date_out      TEXT,
  time_out      TEXT,
  truck_id      INTEGER REFERENCES truck(truck_id),
  commodity_id  INTEGER NOT NULL REFERENCES commodity(commodity_id),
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
INSERT INTO ticket_new
SELECT ticket_id, ticket_no, direction, date_in, time_in, date_out, time_out,
       truck_id, commodity_id, gross_lb, tare_lb, moist, test_wt, fm,
       weighmaster, field, void, remarks
  FROM ticket;
DROP TABLE ticket;
ALTER TABLE ticket_new RENAME TO ticket;

CREATE UNIQUE INDEX uq_ticket_no ON ticket(ticket_no);
CREATE INDEX idx_ticket_date_out ON ticket(date_out);

-- 3. dated discount schedules -------------------------------------
CREATE TABLE disc_sched_new (
  sched_id     INTEGER PRIMARY KEY,
  commodity_id INTEGER NOT NULL REFERENCES commodity(commodity_id),
  factor       TEXT NOT NULL CHECK (factor IN ('MOIST','TW','FM')),
  eff_date     TEXT NOT NULL DEFAULT '1900-01-01',
  from_val     REAL NOT NULL,
  to_val       REAL NOT NULL,
  cents        REAL NOT NULL,
  UNIQUE (commodity_id, factor, eff_date, from_val)
);
INSERT INTO disc_sched_new
SELECT sched_id, commodity_id, factor, '1900-01-01', from_val, to_val, cents
  FROM disc_sched;
DROP TABLE disc_sched;
ALTER TABLE disc_sched_new RENAME TO disc_sched;

-- 4. audit of closed tickets ---------------------------------------
CREATE TABLE ticket_audit (
  audit_id    INTEGER PRIMARY KEY,
  ticket_id   INTEGER NOT NULL REFERENCES ticket(ticket_id),
  changed_at  TEXT NOT NULL DEFAULT (datetime('now','localtime')),
  column_name TEXT NOT NULL,
  old_value,
  new_value
);
CREATE INDEX idx_audit_ticket ON ticket_audit(ticket_id);

CREATE TRIGGER trg_audit_gross AFTER UPDATE OF gross_lb ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.gross_lb <> NEW.gross_lb
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'gross_lb', OLD.gross_lb, NEW.gross_lb);
END;
CREATE TRIGGER trg_audit_tare AFTER UPDATE OF tare_lb ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.tare_lb <> NEW.tare_lb
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'tare_lb', OLD.tare_lb, NEW.tare_lb);
END;
CREATE TRIGGER trg_audit_moist AFTER UPDATE OF moist ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.moist <> NEW.moist
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'moist', OLD.moist, NEW.moist);
END;
CREATE TRIGGER trg_audit_test_wt AFTER UPDATE OF test_wt ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.test_wt <> NEW.test_wt
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'test_wt', OLD.test_wt, NEW.test_wt);
END;
CREATE TRIGGER trg_audit_fm AFTER UPDATE OF fm ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.fm <> NEW.fm
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'fm', OLD.fm, NEW.fm);
END;
CREATE TRIGGER trg_audit_void AFTER UPDATE OF void ON ticket
WHEN OLD.date_out IS NOT NULL AND OLD.void <> NEW.void
BEGIN
  INSERT INTO ticket_audit (ticket_id, column_name, old_value, new_value)
  VALUES (OLD.ticket_id, 'void', OLD.void, NEW.void);
END;

-- 5. views -----------------------------------------------------------
CREATE VIEW v_settlement AS
WITH t AS (
  SELECT k.*, k.gross_lb - k.tare_lb AS net,
         COALESCE((SELECT SUM(d.cents) FROM disc_sched d
                    WHERE d.commodity_id = k.commodity_id
                      AND (   (d.factor = 'MOIST' AND k.moist   >= d.from_val AND k.moist   < d.to_val)
                           OR (d.factor = 'TW'    AND k.test_wt >= d.from_val AND k.test_wt < d.to_val)
                           OR (d.factor = 'FM'    AND k.fm      >= d.from_val AND k.fm      < d.to_val))
                      AND d.eff_date = (SELECT MAX(e.eff_date) FROM disc_sched e
                                         WHERE e.commodity_id = d.commodity_id
                                           AND e.factor = d.factor
                                           AND e.eff_date < k.date_out)), 0) AS cents
    FROM ticket k
   WHERE k.direction = 'I' AND k.void = 0 AND k.date_out IS NOT NULL
), s AS (
  SELECT t.ticket_id, p.line_no, p.cust_id, p.pct,
         CASE WHEN p.line_no = 1
              THEN t.net - COALESCE((SELECT SUM(ROUND(t.net * q.pct / 100)) FROM ticket_split q
                                      WHERE q.ticket_id = t.ticket_id AND q.line_no > 1), 0)
              ELSE ROUND(t.net * p.pct / 100)
         END AS lb,
         t.ticket_no, t.date_out, t.commodity_id, t.cents
    FROM t
    JOIN ticket_split p ON p.ticket_id = t.ticket_id
)
SELECT s.ticket_id, s.ticket_no, s.date_out, m.code AS commodity, s.line_no,
       c.acct_no, c.name AS cust_name, s.pct,
       CAST(s.lb AS INTEGER) AS net_lb,
       ROUND(s.lb / m.lb_per_unit, 2) AS units,
       s.cents AS disc_cents,
       ROUND(ROUND(s.lb / m.lb_per_unit, 2) * s.cents / 100, 2) AS disc_amt
  FROM s
  JOIN customer c ON c.cust_id = s.cust_id
  JOIN commodity m ON m.commodity_id = s.commodity_id;

CREATE VIEW v_open_tickets AS
SELECT k.ticket_no, k.direction, k.date_in, k.time_in, r.tag, m.code AS commodity,
       c.name AS cust_name, COALESCE(k.gross_lb, k.tare_lb) AS first_weight
  FROM ticket k
  JOIN commodity m ON m.commodity_id = k.commodity_id
  LEFT JOIN truck r ON r.truck_id = k.truck_id
  LEFT JOIN ticket_split p ON p.ticket_id = k.ticket_id AND p.line_no = 1
  LEFT JOIN customer c ON c.cust_id = p.cust_id
 WHERE k.date_out IS NULL AND k.void = 0;

CREATE VIEW v_daily_log AS
SELECT k.date_out, k.direction, m.code AS commodity, COUNT(*) AS loads,
       SUM(k.gross_lb - k.tare_lb) AS net_lb
  FROM ticket k
  JOIN commodity m ON m.commodity_id = k.commodity_id
 WHERE k.date_out IS NOT NULL AND k.void = 0
 GROUP BY k.date_out, k.direction, m.code;

INSERT INTO schema_version (version, installed_on, installed_by)
VALUES ('4.7.0', date('now','localtime'), 'upgrade script');

COMMIT;
PRAGMA foreign_keys = ON;
