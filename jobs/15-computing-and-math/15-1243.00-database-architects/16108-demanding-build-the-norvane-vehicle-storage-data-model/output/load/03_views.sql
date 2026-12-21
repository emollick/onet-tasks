-- 03_views.sql   Calculated results. Nothing here is stored.
--
-- v_calc_* views are the engine. Each carries as_of_cd, so one set of rules serves today's charge, every invoice cut-off and
-- any moment a user adds. They are working views: query the others.
-- v_calc_as_of -> void -> gate -> stay -> receipt -> day -> charge, with holds and terms joining at the day.

-- ===================================================================== which records, which terms, which days
CREATE VIEW v_calc_as_of AS
WITH newest AS (SELECT MAX(extract_ts) AS extract_ts FROM load_batch)
-- today: every record and every term held
SELECT 'CURRENT' AS as_of_cd, 'Records and terms as they are now' AS as_of_name, 'CURRENT' AS basis_text,
       '9999-12-31 00:00:00' AS event_known_ts, '9999-12-31 00:00:00' AS hold_known_ts, '9999-12-31 00:00:00' AS terms_known_ts,
       extract_ts AS horizon_ts, NULL AS close_time_zone_cd, '0001-01-01' AS first_dt, '9999-12-31' AS before_dt, '9999-12-31' AS gate_before_dt, NULL AS invoice_no
  FROM newest
UNION ALL
-- a moment chosen by a user
SELECT as_of_cd, as_of_name, 'POINT', record_ts, record_ts, record_ts, MIN(record_ts, extract_ts), NULL, '0001-01-01', '9999-12-31', '9999-12-31', NULL
  FROM as_of_point, newest
UNION ALL
-- each invoice cut-off, all months up to it
SELECT invoice_no, 'Records and terms held at the cut-off of ' || invoice_no, 'INVOICE', cut_off_ts, cut_off_ts, cut_off_ts, cut_off_ts, NULL, '0001-01-01', '9999-12-31', '9999-12-31', invoice_no
  FROM invoice
UNION ALL
-- steps between an invoice and today, invoice month only (see difference_cause)
SELECT i.invoice_no || '/' || s.step_no, s.step_name || ' ' || i.invoice_no, 'STEP',
       CASE WHEN s.step_no >= 3 THEN '9999-12-31 00:00:00' ELSE i.cut_off_ts END,
       CASE WHEN s.step_no >= 4 THEN '9999-12-31 00:00:00' ELSE i.cut_off_ts END,
       i.cut_off_ts, i.cut_off_ts,
       CASE WHEN s.step_no = 1 THEN i.run_time_zone_cd END,
       i.billing_month_dt, date(i.billing_month_dt, '+1 month'), date(i.billing_month_dt, '+1 month', '+1 day'), i.invoice_no
  FROM invoice i
  JOIN (SELECT 1 AS step_no, 'As the billing run worked:' AS step_name
        UNION ALL SELECT 2, 'Records and terms at cut-off, days closed in local time:'
        UNION ALL SELECT 3, 'Yard records now, holds and terms at cut-off:'
        UNION ALL SELECT 4, 'Yard and hold records now, terms at cut-off:') s;

-- ===================================================================== yard events
-- A VOID can itself be voided. Working from the newest VOID back, a VOID counts unless a later live one cancelled it;
-- every VOID that counts adds its target to the cancelled list.
CREATE VIEW v_calc_cancelled_event AS
WITH RECURSIVE
v AS (SELECT a.as_of_cd, e.event_id, e.ref_event_id, ROW_NUMBER() OVER (PARTITION BY a.as_of_cd ORDER BY e.event_id DESC) AS seq
        FROM v_calc_as_of a
        JOIN event_code c ON c.cancels_flag = 1
        JOIN yard_event e ON e.event_cd = c.event_cd AND e.recorded_ts <= a.event_known_ts),
w (as_of_cd, seq, cancelled_event_id, list) AS (
  SELECT as_of_cd, seq, ref_event_id, ',' || ref_event_id || ',' FROM v WHERE seq = 1
  UNION ALL
  SELECT v.as_of_cd, v.seq,
         CASE WHEN instr(w.list, ',' || v.event_id || ',') = 0 THEN v.ref_event_id END,
         CASE WHEN instr(w.list, ',' || v.event_id || ',') = 0 THEN w.list || v.ref_event_id || ',' ELSE w.list END
    FROM w JOIN v ON v.as_of_cd = w.as_of_cd AND v.seq = w.seq + 1)
SELECT DISTINCT as_of_cd, cancelled_event_id FROM w WHERE cancelled_event_id IS NOT NULL;

-- Newest VIN correction that counts for each corrected event
CREATE VIEW v_calc_vin_correction AS
SELECT as_of_cd, ref_event_id, event_id AS correcting_event_id, corrected_vin
  FROM (SELECT a.as_of_cd, e.ref_event_id, e.event_id, e.corrected_vin,
               ROW_NUMBER() OVER (PARTITION BY a.as_of_cd, e.ref_event_id ORDER BY e.recorded_ts DESC, e.event_id DESC) AS newest
          FROM v_calc_as_of a
          JOIN event_code c ON c.corrects_vin_flag = 1
          JOIN yard_event e ON e.event_cd = c.event_cd AND e.recorded_ts <= a.event_known_ts
          LEFT JOIN v_calc_cancelled_event x ON x.as_of_cd = a.as_of_cd AND x.cancelled_event_id = e.event_id
         WHERE x.cancelled_event_id IS NULL)
 WHERE newest = 1;

-- Arrivals and departures that count, under the right VIN, with the local date
CREATE VIEW v_calc_gate_event AS
SELECT a.as_of_cd, CAST(COALESCE(f.corrected_vin, e.scanned_vin) AS TEXT) AS vin, e.event_id, f.correcting_event_id, e.terminal_cd, e.event_ts, c.gate_effect_qty,
       date(e.event_ts, (SELECT o.utc_offset_minute_qty FROM time_zone_offset o
                          WHERE o.time_zone_cd = COALESCE(a.close_time_zone_cd, t.time_zone_cd) AND o.offset_start_ts <= e.event_ts
                          ORDER BY o.offset_start_ts DESC LIMIT 1) || ' minutes') AS event_dt
  FROM v_calc_as_of a
  JOIN event_code c ON c.gate_effect_qty <> 0
  JOIN yard_event e ON e.event_cd = c.event_cd AND e.recorded_ts <= a.event_known_ts AND e.event_ts < a.gate_before_dt
  JOIN terminal t ON t.terminal_cd = e.terminal_cd
  LEFT JOIN v_calc_cancelled_event x ON x.as_of_cd = a.as_of_cd AND x.cancelled_event_id = e.event_id
  LEFT JOIN v_calc_vin_correction f ON f.as_of_cd = a.as_of_cd AND f.ref_event_id = e.event_id
 WHERE x.cancelled_event_id IS NULL;

-- One row per unbroken time on the terminal. A second arrival while on the terminal, or a departure while off it, changes nothing.
CREATE VIEW v_calc_stay AS
WITH turned AS (
  SELECT *, LAG(gate_effect_qty, 1, -1) OVER (PARTITION BY as_of_cd, vin, terminal_cd ORDER BY event_ts, event_id) AS before_qty
    FROM v_calc_gate_event),
paired AS (
  SELECT as_of_cd, vin, terminal_cd, gate_effect_qty, event_id AS in_event_id, correcting_event_id AS in_correcting_event_id, event_ts AS in_ts, event_dt AS in_dt,
         LEAD(event_id) OVER w AS out_event_id, LEAD(event_ts) OVER w AS out_ts, LEAD(event_dt) OVER w AS out_dt,
         LAG(event_ts) OVER w AS previous_out_ts
    FROM turned WHERE gate_effect_qty <> before_qty
  WINDOW w AS (PARTITION BY as_of_cd, vin, terminal_cd ORDER BY event_ts, event_id)),
marked AS (
  SELECT p.*, a.first_dt, CASE WHEN p.previous_out_ts IS NOT NULL AND strftime('%s', p.in_ts) - strftime('%s', p.previous_out_ts) <=
                3600 * (SELECT r.reentry_hour_qty FROM reentry_window r JOIN unit u ON u.vin = p.vin AND u.cust_cd = r.cust_cd
                         WHERE r.effective_from_dt <= p.in_dt AND r.entered_ts <= a.terms_known_ts
                         ORDER BY r.effective_from_dt DESC, r.entered_ts DESC LIMIT 1)
              THEN 0 ELSE 1 END AS new_receipt_flag
    FROM paired p JOIN v_calc_as_of a ON a.as_of_cd = p.as_of_cd
   WHERE p.gate_effect_qty = 1)
SELECT * FROM (
SELECT as_of_cd, vin, terminal_cd, first_dt,
       SUM(new_receipt_flag) OVER (PARTITION BY as_of_cd, vin ORDER BY in_ts, in_event_id) AS receipt_no,
       ROW_NUMBER() OVER (PARTITION BY as_of_cd, vin ORDER BY in_ts, in_event_id) AS stay_no, new_receipt_flag,
       in_event_id, in_correcting_event_id, in_ts, in_dt, out_event_id, out_ts, out_dt,
       MAX(COALESCE(out_dt, '9999-12-31')) OVER (PARTITION BY as_of_cd, vin) AS last_out_dt
  FROM marked)
 WHERE last_out_dt > first_dt;       -- units gone before the days being reported are left out

-- ===================================================================== terms, with the last day each row applies worked out
CREATE VIEW v_calc_model_class AS
SELECT as_of_cd, map_id, cust_cd, model_cd, size_class_cd, effective_from_dt,
       COALESCE(date(LEAD(effective_from_dt) OVER (PARTITION BY as_of_cd, cust_cd, model_cd ORDER BY effective_from_dt), '-1 day'), '9999-12-31') AS effective_to_dt
  FROM (SELECT a.as_of_cd, m.*, ROW_NUMBER() OVER (PARTITION BY a.as_of_cd, m.cust_cd, m.model_cd, m.effective_from_dt ORDER BY m.entered_ts DESC, m.map_id DESC) AS newest
          FROM v_calc_as_of a JOIN model_class m ON m.entered_ts <= a.terms_known_ts)
 WHERE newest = 1;

CREATE VIEW v_calc_free_time AS
SELECT as_of_cd, free_id, cust_cd, size_class_cd, free_day_qty, effective_from_dt,
       COALESCE(date(LEAD(effective_from_dt) OVER (PARTITION BY as_of_cd, cust_cd, size_class_cd ORDER BY effective_from_dt), '-1 day'), '9999-12-31') AS effective_to_dt
  FROM (SELECT a.as_of_cd, f.*, ROW_NUMBER() OVER (PARTITION BY a.as_of_cd, f.cust_cd, f.size_class_cd, f.effective_from_dt ORDER BY f.entered_ts DESC, f.free_id DESC) AS newest
          FROM v_calc_as_of a JOIN free_time f ON f.entered_ts <= a.terms_known_ts)
 WHERE newest = 1;

-- A rate set (all tiers of a size class, entered together) is replaced as a whole, never tier by tier
CREATE VIEW v_calc_storage_rate AS
WITH sets AS (
  SELECT as_of_cd, cust_cd, size_class_cd, effective_from_dt, MAX(entered_ts) AS entered_ts,
         COALESCE(date(LEAD(effective_from_dt) OVER (PARTITION BY as_of_cd, cust_cd, size_class_cd ORDER BY effective_from_dt), '-1 day'), '9999-12-31') AS effective_to_dt
    FROM (SELECT a.as_of_cd, r.cust_cd, r.size_class_cd, r.effective_from_dt, r.entered_ts
            FROM v_calc_as_of a JOIN storage_rate r ON r.from_day_no = 1 AND r.entered_ts <= a.terms_known_ts)
   GROUP BY as_of_cd, cust_cd, size_class_cd, effective_from_dt)
SELECT s.as_of_cd, r.rate_id, s.cust_cd, s.size_class_cd, s.effective_from_dt, s.effective_to_dt,
       (SELECT COUNT(*) FROM storage_rate q WHERE q.cust_cd = r.cust_cd AND q.size_class_cd = r.size_class_cd AND q.effective_from_dt = r.effective_from_dt
           AND q.entered_ts = r.entered_ts AND q.from_day_no <= r.from_day_no) AS tier_no,
       r.from_day_no, COALESCE(r.to_day_no, 999999) AS to_day_no, r.rate_cent_amt
  FROM sets s
  JOIN storage_rate r ON r.cust_cd = s.cust_cd AND r.size_class_cd = s.size_class_cd AND r.effective_from_dt = s.effective_from_dt AND r.entered_ts = s.entered_ts;

CREATE VIEW v_calc_excluded_party AS
SELECT as_of_cd, excluded_party_id, cust_cd, party_cd, excluded_flag, effective_from_dt,
       COALESCE(date(LEAD(effective_from_dt) OVER (PARTITION BY as_of_cd, cust_cd, party_cd ORDER BY effective_from_dt), '-1 day'), '9999-12-31') AS effective_to_dt
  FROM (SELECT a.as_of_cd, e.*, ROW_NUMBER() OVER (PARTITION BY a.as_of_cd, e.cust_cd, e.party_cd, e.effective_from_dt ORDER BY e.entered_ts DESC, e.excluded_party_id DESC) AS newest
          FROM v_calc_as_of a JOIN excluded_party e ON e.entered_ts <= a.terms_known_ts)
 WHERE newest = 1;

-- ===================================================================== holds
-- Each hold in the state last recorded by the moment chosen. Deleted holds drop out.
-- DISTINCT removes nothing. It makes SQLite work the dates out once per hold instead of once per calendar day.
CREATE VIEW v_calc_hold AS
SELECT DISTINCT as_of_cd, hold_id, vin, cust_cd, hold_cd, party_cd, placed_ts, released_ts, inferred_flag,
       date(placed_ts, (SELECT o.utc_offset_minute_qty FROM time_zone_offset o WHERE o.time_zone_cd = z AND o.offset_start_ts <= placed_ts ORDER BY o.offset_start_ts DESC LIMIT 1) || ' minutes') AS placed_dt,
       date(released_ts, (SELECT o.utc_offset_minute_qty FROM time_zone_offset o WHERE o.time_zone_cd = z AND o.offset_start_ts <= released_ts ORDER BY o.offset_start_ts DESC LIMIT 1) || ' minutes') AS released_dt
  FROM (SELECT a.as_of_cd, h.hold_id, h.vin, u.cust_cd, h.hold_cd, v.party_cd, v.placed_ts, v.released_ts, v.deleted_flag, v.inferred_flag,
               COALESCE(a.close_time_zone_cd,
                        (SELECT t.time_zone_cd FROM yard_event e JOIN terminal t ON t.terminal_cd = e.terminal_cd
                          WHERE e.scanned_vin = h.vin AND e.event_ts <= v.placed_ts ORDER BY e.event_ts DESC LIMIT 1),
                        (SELECT time_zone_cd FROM terminal ORDER BY terminal_cd LIMIT 1)) AS z,
               ROW_NUMBER() OVER (PARTITION BY a.as_of_cd, h.hold_id ORDER BY v.recorded_ts DESC) AS newest
          FROM v_calc_as_of a
          JOIN hold_version v ON v.recorded_ts <= a.hold_known_ts
          JOIN hold h ON h.hold_id = v.hold_id
          JOIN unit u ON u.vin = h.vin)
 WHERE newest = 1 AND deleted_flag = 0;

-- ===================================================================== receipts, storage days, charges
-- Free time is fixed here, once, by the size class and allowance in effect on the date of receipt
CREATE VIEW v_calc_receipt AS
SELECT r.as_of_cd, r.vin, r.receipt_no, r.in_ts AS receipt_ts, r.in_dt AS receipt_dt, u.cust_cd, u.model_cd, m.size_class_cd AS receipt_size_class_cd, f.free_day_qty
  FROM v_calc_stay r
  CROSS JOIN unit u ON u.vin = r.vin
  LEFT JOIN v_calc_model_class m ON m.as_of_cd = r.as_of_cd AND m.cust_cd = u.cust_cd AND m.model_cd = u.model_cd AND r.in_dt BETWEEN m.effective_from_dt AND m.effective_to_dt
  LEFT JOIN v_calc_free_time f ON f.as_of_cd = r.as_of_cd AND f.cust_cd = u.cust_cd AND f.size_class_cd = m.size_class_cd AND r.in_dt BETWEEN f.effective_from_dt AND f.effective_to_dt
 WHERE r.new_receipt_flag = 1;

-- Stays that bear on the days being reported, with the first date not counted: the date it left,
-- the moment's own date if it is still there, or the end of the span being reported, whichever is first
CREATE VIEW v_calc_spell AS
SELECT DISTINCT s.as_of_cd, s.vin, s.receipt_no, s.terminal_cd, s.in_event_id, s.in_correcting_event_id, s.out_event_id, s.in_dt, a.first_dt,
       MIN(a.before_dt, COALESCE(s.out_dt, date(a.horizon_ts, (SELECT o.utc_offset_minute_qty FROM time_zone_offset o
           WHERE o.time_zone_cd = COALESCE(a.close_time_zone_cd, t.time_zone_cd) AND o.offset_start_ts <= a.horizon_ts ORDER BY o.offset_start_ts DESC LIMIT 1) || ' minutes'))) AS end_dt
  FROM v_calc_stay s
  JOIN v_calc_as_of a ON a.as_of_cd = s.as_of_cd
  JOIN terminal t ON t.terminal_cd = s.terminal_cd
 WHERE s.in_dt < a.before_dt;

-- One row per storage day. On the terminal at the close of day D = arrived on or before D and left after D, in local dates.
-- First branch: every day present. Second branch: days on which an excluding party's hold was open. They are then folded together.
-- Window functions are used in place of GROUP BY where as_of_cd has to reach the inner views: SQLite passes a filter through the one and not the other.
-- CROSS JOIN fixes the join order: stays first, then only the dates each one spans.
CREATE VIEW v_calc_day AS
WITH mark AS (
  SELECT s.*, d.calendar_dt AS storage_dt, 0 AS mark_flag
    FROM v_calc_spell s CROSS JOIN calendar_day d
   WHERE d.calendar_dt >= s.in_dt AND d.calendar_dt < s.end_dt
  UNION ALL
  SELECT s.*, d.calendar_dt, 1
    FROM v_calc_spell s
    JOIN v_calc_hold h ON h.as_of_cd = s.as_of_cd AND h.vin = s.vin AND h.placed_dt < s.end_dt AND (h.released_dt IS NULL OR h.released_dt > s.in_dt)
    JOIN v_calc_excluded_party p ON p.as_of_cd = h.as_of_cd AND p.cust_cd = h.cust_cd AND p.party_cd = h.party_cd AND p.excluded_flag = 1
    CROSS JOIN calendar_day d
   WHERE d.calendar_dt >= MAX(s.in_dt, h.placed_dt) AND d.calendar_dt < MIN(s.end_dt, COALESCE(h.released_dt, '9999-12-31'))
     AND d.calendar_dt BETWEEN p.effective_from_dt AND p.effective_to_dt),
folded AS (
  SELECT *, MAX(mark_flag) OVER (PARTITION BY as_of_cd, vin, storage_dt) AS excluded_flag FROM mark),
counted AS (
  SELECT *, SUM(1 - excluded_flag) OVER (PARTITION BY as_of_cd, vin, receipt_no ORDER BY storage_dt) AS used_day_no FROM folded WHERE mark_flag = 0)
SELECT c.as_of_cd, c.vin, c.receipt_no, c.terminal_cd, c.in_event_id, c.in_correcting_event_id, c.out_event_id, c.storage_dt, c.first_dt,
       r.cust_cd, r.model_cd, r.free_day_qty, c.excluded_flag, MAX(0, c.used_day_no - r.free_day_qty) AS after_free_day_no
  FROM counted c
  JOIN v_calc_receipt r ON r.as_of_cd = c.as_of_cd AND r.vin = c.vin AND r.receipt_no = c.receipt_no;

CREATE VIEW v_calc_charge AS
SELECT y.as_of_cd, y.vin, y.receipt_no, y.terminal_cd, y.storage_dt, y.model_cd, y.in_event_id, y.in_correcting_event_id, y.out_event_id,
       CASE WHEN y.excluded_flag = 1 THEN 'EXCLUDED' WHEN y.after_free_day_no = 0 THEN 'FREE' WHEN y.after_free_day_no IS NULL THEN 'NO TERMS' ELSE 'CHARGEABLE' END AS day_kind_text,
       CASE WHEN y.excluded_flag = 0 AND y.after_free_day_no > 0 THEN y.after_free_day_no END AS chargeable_day_no,
       m.size_class_cd, m.map_id, r.tier_no, r.rate_id, COALESCE(r.rate_cent_amt, 0) AS charge_cent_amt
  FROM v_calc_day y
  LEFT JOIN v_calc_model_class m ON m.as_of_cd = y.as_of_cd AND m.cust_cd = y.cust_cd AND m.model_cd = y.model_cd AND y.storage_dt BETWEEN m.effective_from_dt AND m.effective_to_dt
  LEFT JOIN v_calc_storage_rate r ON r.as_of_cd = y.as_of_cd AND r.cust_cd = y.cust_cd AND r.size_class_cd = m.size_class_cd AND y.storage_dt BETWEEN r.effective_from_dt AND r.effective_to_dt
       AND y.excluded_flag = 0 AND y.after_free_day_no BETWEEN r.from_day_no AND r.to_day_no
 WHERE y.storage_dt >= y.first_dt;

CREATE VIEW v_calc_month AS
SELECT DISTINCT as_of_cd, vin, receipt_no, model_cd, month_dt,
       COUNT(*) OVER w AS storage_day_qty,
       SUM(day_kind_text = 'EXCLUDED') OVER w AS excluded_day_qty,
       SUM(day_kind_text = 'FREE') OVER w AS free_day_used_qty,
       SUM(day_kind_text = 'CHARGEABLE') OVER w AS chargeable_day_qty,
       COALESCE(SUM(tier_no = 1) OVER w, 0) AS tier_1_day_qty,
       COALESCE(SUM(tier_no = 2) OVER w, 0) AS tier_2_day_qty,
       COALESCE(SUM(tier_no = 3) OVER w, 0) AS tier_3_day_qty,
       COALESCE(SUM(tier_no >= 4) OVER w, 0) AS tier_4_up_day_qty,
       SUM(charge_cent_amt) OVER w AS charge_cent_amt
  FROM (SELECT *, date(storage_dt, 'start of month') AS month_dt FROM v_calc_charge)
WINDOW w AS (PARTITION BY as_of_cd, vin, receipt_no, month_dt);

-- Records that reached the yard system after an invoice cut-off and bear on days in or before the invoice month
CREATE VIEW v_calc_late_record AS
SELECT i.invoice_no, COALESCE(e.corrected_vin, f.corrected_vin, e.scanned_vin) AS vin, 'YARD' AS cause_cd,
       CASE WHEN c.corrects_vin_flag = 1 THEN 'VIN corrected'
            WHEN c.cancels_flag = 1 AND k.cancels_flag = 1 THEN 'Out-gate restored'
            WHEN c.cancels_flag = 1 AND k.gate_effect_qty = -1 THEN 'Out-gate cancelled'
            WHEN c.cancels_flag = 1 OR (c.gate_effect_qty = 1 AND EXISTS (SELECT 1 FROM yard_event y JOIN event_code yc ON yc.event_cd = y.event_cd AND yc.cancels_flag = 1
                                                                          WHERE y.scanned_vin = e.scanned_vin AND y.recorded_ts > i.cut_off_ts AND y.recorded_ts <= e.recorded_ts)) THEN 'Arrival date corrected'
            WHEN c.gate_effect_qty = 1 THEN 'Arrival recorded late'
            ELSE 'Out-gate recorded late' END AS change_text,
       'event ' || e.event_id || ' (' || e.event_cd || ' recorded ' || substr(e.recorded_ts, 1, 10) || ')' AS record_text
  FROM invoice i
  JOIN event_code c ON c.gate_effect_qty <> 0 OR c.cancels_flag = 1 OR c.corrects_vin_flag = 1
  JOIN yard_event e ON e.event_cd = c.event_cd AND e.recorded_ts > i.cut_off_ts
  LEFT JOIN yard_event g ON g.event_id = e.ref_event_id
  LEFT JOIN event_code k ON k.event_cd = g.event_cd
  LEFT JOIN v_calc_vin_correction f ON f.as_of_cd = 'CURRENT' AND f.ref_event_id = e.event_id
 WHERE COALESCE(g.event_ts, e.event_ts) < datetime(i.billing_month_dt, '+1 month', '+1 day')
UNION ALL
SELECT i.invoice_no, h.vin, 'HOLD',
       CASE WHEN v.deleted_flag = 1 THEN 'Hold deleted'
            WHEN v.previous_party_cd IS NULL THEN 'Hold entered late'
            WHEN v.previous_party_cd <> v.party_cd THEN 'Responsible party determined'
            ELSE 'Hold release entered late' END,
       'hold ' || h.hold_id || ' (' || h.hold_cd || CASE WHEN v.previous_party_cd <> v.party_cd THEN ', ' || v.previous_party_cd || ' to ' || v.party_cd ELSE '' END || ' recorded ' || substr(v.recorded_ts, 1, 10) || ')'
  FROM invoice i
  JOIN (SELECT *, LAG(party_cd) OVER w AS previous_party_cd, LAG(released_ts) OVER w AS previous_released_ts FROM hold_version
        WINDOW w AS (PARTITION BY hold_id ORDER BY recorded_ts)) v ON v.recorded_ts > i.cut_off_ts
  JOIN hold h ON h.hold_id = v.hold_id
 WHERE v.placed_ts < datetime(i.billing_month_dt, '+1 month', '+1 day')
   AND (v.deleted_flag = 1 OR v.previous_party_cd IS NULL OR v.previous_party_cd <> v.party_cd
        OR (v.released_ts IS NOT v.previous_released_ts AND v.released_ts < datetime(i.billing_month_dt, '+1 month', '+1 day')));

-- The agreement documents whose terms were entered after an invoice cut-off and apply within the invoice month
CREATE VIEW v_calc_late_terms AS
SELECT invoice_no, 'New terms: ' || group_concat(source_ref_text, ', ') AS change_text
  FROM (SELECT DISTINCT i.invoice_no, t.source_ref_text
          FROM invoice i
          JOIN (SELECT effective_from_dt, entered_ts, source_ref_text FROM storage_rate UNION ALL SELECT effective_from_dt, entered_ts, source_ref_text FROM free_time
                UNION ALL SELECT effective_from_dt, entered_ts, source_ref_text FROM model_class UNION ALL SELECT effective_from_dt, entered_ts, source_ref_text FROM excluded_party
                UNION ALL SELECT effective_from_dt, entered_ts, source_ref_text FROM reentry_window) t
            ON t.entered_ts > i.cut_off_ts AND t.effective_from_dt < date(i.billing_month_dt, '+1 month'))
 GROUP BY invoice_no;

-- Each invoice line and each receipt-month with a charge, at every step from the invoice (0) to today (5)
CREATE VIEW v_calc_step AS
SELECT l.invoice_no, l.vin, COALESCE(r.receipt_no, ROW_NUMBER() OVER (PARTITION BY l.invoice_no, l.vin ORDER BY l.receipt_dt)) AS receipt_no, 0 AS step_no, l.line_no, l.line_cent_amt AS step_cent_amt
  FROM invoice_line l
  LEFT JOIN v_calc_receipt r ON r.as_of_cd = l.invoice_no || '/1' AND r.vin = l.vin AND r.receipt_dt = l.receipt_dt
UNION ALL
SELECT i.invoice_no, m.vin, m.receipt_no, CAST(substr(m.as_of_cd, length(i.invoice_no) + 2) AS INTEGER), NULL, m.charge_cent_amt
  FROM invoice i JOIN v_calc_month m ON substr(m.as_of_cd, 1, instr(m.as_of_cd, '/') - 1) = i.invoice_no AND m.month_dt = i.billing_month_dt
 WHERE instr(m.as_of_cd, '/') > 0
UNION ALL
SELECT i.invoice_no, m.vin, m.receipt_no, 5, NULL, m.charge_cent_amt
  FROM invoice i JOIN v_calc_month m ON m.month_dt = i.billing_month_dt
 WHERE m.as_of_cd = 'CURRENT';

CREATE VIEW v_calc_difference AS
SELECT invoice_no, vin, receipt_no, MAX(line_no) AS line_no,
       SUM(CASE step_no WHEN 0 THEN step_cent_amt ELSE 0 END) AS step_0_cent_amt,
       SUM(CASE step_no WHEN 1 THEN step_cent_amt ELSE 0 END) AS step_1_cent_amt,
       SUM(CASE step_no WHEN 2 THEN step_cent_amt ELSE 0 END) AS step_2_cent_amt,
       SUM(CASE step_no WHEN 3 THEN step_cent_amt ELSE 0 END) AS step_3_cent_amt,
       SUM(CASE step_no WHEN 4 THEN step_cent_amt ELSE 0 END) AS step_4_cent_amt,
       SUM(CASE step_no WHEN 5 THEN step_cent_amt ELSE 0 END) AS step_5_cent_amt
  FROM v_calc_step
 GROUP BY invoice_no, vin, receipt_no;

-- What changed after the cut-off, gathered into one text per invoice, unit and cause
CREATE VIEW v_calc_late_list AS
SELECT invoice_no, vin, cause_cd, group_concat(change_text, ' + ') AS change_text, group_concat(record_list_text, '; ') AS record_text
  FROM (SELECT invoice_no, vin, cause_cd, change_text, group_concat(record_text, '; ') AS record_list_text
          FROM v_calc_late_record GROUP BY invoice_no, vin, cause_cd, change_text ORDER BY change_text)
 GROUP BY invoice_no, vin, cause_cd;

-- =====================================================================================================================
-- VIEWS TO QUERY
-- =====================================================================================================================

-- ===================================================================== records, with codes spelled out and local times
CREATE VIEW v_unit AS
SELECT u.vin, u.model_cd, m.model_name, u.model_year_no, u.spec_cd, s.spec_name, u.order_type_cd, o.order_type_name, u.color_name, u.dealer_name,
       u.voyage_no, v.vessel_name, v.pol_cd, v.pod_cd, v.arrival_dt, u.bl_no
  FROM unit u JOIN model m ON m.model_cd = u.model_cd JOIN market_spec s ON s.spec_cd = u.spec_cd JOIN order_type o ON o.order_type_cd = u.order_type_cd
  LEFT JOIN voyage v ON v.voyage_no = u.voyage_no;

CREATE VIEW v_yard_event AS
SELECT e.event_id, COALESCE(f.corrected_vin, e.corrected_vin, e.scanned_vin) AS vin, e.scanned_vin, e.event_cd, c.event_name,
       datetime(e.event_ts, (SELECT o.utc_offset_minute_qty FROM time_zone_offset o WHERE o.time_zone_cd = t.time_zone_cd AND o.offset_start_ts <= e.event_ts ORDER BY o.offset_start_ts DESC LIMIT 1) || ' minutes') AS event_local_ts,
       e.event_ts, e.recorded_ts, e.terminal_cd, e.bay_no, e.device_no, e.ref_event_id, (x.cancelled_event_id IS NOT NULL) AS cancelled_flag, e.remark_text
  FROM yard_event e JOIN event_code c ON c.event_cd = e.event_cd JOIN terminal t ON t.terminal_cd = e.terminal_cd
  LEFT JOIN v_calc_vin_correction f ON f.as_of_cd = 'CURRENT' AND f.ref_event_id = e.event_id
  LEFT JOIN v_calc_cancelled_event x ON x.as_of_cd = 'CURRENT' AND x.cancelled_event_id = e.event_id;

CREATE VIEW v_hold AS
SELECT h.hold_id, h.vin, h.hold_cd, c.hold_name, h.party_cd, p.party_name, h.placed_ts, h.released_ts, h.placed_dt, h.released_dt, b.remark_text
  FROM v_calc_hold h JOIN hold_code c ON c.hold_cd = h.hold_cd JOIN party p ON p.party_cd = h.party_cd JOIN hold b ON b.hold_id = h.hold_id
 WHERE h.as_of_cd = 'CURRENT';

CREATE VIEW v_storage_rate AS
SELECT r.rate_id, r.size_class_cd, r.effective_from_dt, r.effective_to_dt, r.tier_no, r.from_day_no, NULLIF(r.to_day_no, 999999) AS to_day_no, r.rate_cent_amt / 100.0 AS rate_amt,
       s.entered_ts, s.source_ref_text
  FROM v_calc_storage_rate r JOIN storage_rate s ON s.rate_id = r.rate_id
 WHERE r.as_of_cd = 'CURRENT';

-- ===================================================================== R1: presence and holds
CREATE VIEW v_stay AS
SELECT s.vin, s.receipt_no, s.stay_no, s.terminal_cd, s.in_event_id,
       datetime(s.in_ts, (SELECT o.utc_offset_minute_qty FROM time_zone_offset o WHERE o.time_zone_cd = t.time_zone_cd AND o.offset_start_ts <= s.in_ts ORDER BY o.offset_start_ts DESC LIMIT 1) || ' minutes') AS in_local_ts,
       s.out_event_id,
       datetime(s.out_ts, (SELECT o.utc_offset_minute_qty FROM time_zone_offset o WHERE o.time_zone_cd = t.time_zone_cd AND o.offset_start_ts <= s.out_ts ORDER BY o.offset_start_ts DESC LIMIT 1) || ' minutes') AS out_local_ts,
       s.in_ts, s.out_ts
  FROM v_calc_stay s JOIN terminal t ON t.terminal_cd = s.terminal_cd
 WHERE s.as_of_cd = 'CURRENT';

CREATE VIEW v_unit_status AS
WITH moment AS (SELECT as_of_cd, as_of_name, horizon_ts FROM v_calc_as_of WHERE basis_text <> 'STEP'),
here AS (SELECT m.as_of_cd, s.vin, MAX(s.terminal_cd) AS terminal_cd, MAX(s.receipt_no) AS receipt_no, MAX(s.out_ts IS NULL OR s.out_ts > m.horizon_ts) AS on_flag
           FROM moment m JOIN v_calc_stay s ON s.as_of_cd = 'CURRENT' AND s.in_ts <= m.horizon_ts GROUP BY m.as_of_cd, s.vin),
held AS (SELECT m.as_of_cd, h.vin, COUNT(*) AS hold_qty, group_concat(h.hold_cd || ' (' || h.party_cd || ')', ', ') AS hold_list_text
           FROM moment m JOIN v_calc_hold h ON h.as_of_cd = 'CURRENT' AND h.placed_ts <= m.horizon_ts AND (h.released_ts IS NULL OR h.released_ts > m.horizon_ts) GROUP BY m.as_of_cd, h.vin)
SELECT m.as_of_cd, m.horizon_ts AS position_ts, u.vin, CASE WHEN p.on_flag = 1 THEN 'ON TERMINAL' WHEN p.on_flag = 0 THEN 'RELEASED' ELSE 'NOT RECEIVED' END AS position_text,
       CASE WHEN p.on_flag = 1 THEN p.terminal_cd END AS terminal_cd, p.receipt_no, COALESCE(h.hold_qty, 0) AS open_hold_qty, h.hold_list_text
  FROM moment m CROSS JOIN unit u
  LEFT JOIN here p ON p.as_of_cd = m.as_of_cd AND p.vin = u.vin
  LEFT JOIN held h ON h.as_of_cd = m.as_of_cd AND h.vin = u.vin;

CREATE VIEW v_terminal_count AS
SELECT c.storage_dt, c.terminal_cd, c.model_cd, m.model_name, COUNT(*) AS unit_qty
  FROM v_calc_charge c JOIN model m ON m.model_cd = c.model_cd
 WHERE c.as_of_cd = 'CURRENT'
 GROUP BY c.storage_dt, c.terminal_cd, c.model_cd, m.model_name;

-- ===================================================================== R2, R3, R8: storage days and charges
CREATE VIEW v_storage_day_as_of AS
SELECT c.as_of_cd, c.vin, c.receipt_no, c.storage_dt, strftime('%Y-%m', c.storage_dt) AS month_no, c.terminal_cd, c.model_cd, c.day_kind_text, c.chargeable_day_no,
       c.size_class_cd, c.tier_no, c.rate_id, c.charge_cent_amt / 100.0 AS charge_amt, c.in_event_id, c.in_correcting_event_id, c.out_event_id, c.map_id
  FROM v_calc_charge c;

CREATE VIEW v_storage_day AS
SELECT d.vin, d.receipt_no, d.storage_dt, d.month_no, d.terminal_cd, d.model_cd, m.model_name, d.day_kind_text, d.chargeable_day_no, d.size_class_cd, d.tier_no,
       d.rate_id, d.charge_amt, r.source_ref_text AS rate_source_text, d.in_event_id, d.in_correcting_event_id, d.out_event_id, d.map_id
  FROM v_storage_day_as_of d JOIN model m ON m.model_cd = d.model_cd LEFT JOIN storage_rate r ON r.rate_id = d.rate_id
 WHERE d.as_of_cd = 'CURRENT';

CREATE VIEW v_storage_month_as_of AS
SELECT m.as_of_cd, strftime('%Y-%m', m.month_dt) AS month_no, m.vin, m.receipt_no, m.model_cd, m.storage_day_qty, m.excluded_day_qty, m.free_day_used_qty, m.chargeable_day_qty,
       m.tier_1_day_qty, m.tier_2_day_qty, m.tier_3_day_qty, m.tier_4_up_day_qty, m.charge_cent_amt / 100.0 AS charge_amt
  FROM v_calc_month m
 WHERE m.month_dt >= (SELECT MIN(report_from_dt) FROM customer);

CREATE VIEW v_storage_month AS
SELECT s.month_no, s.vin, s.receipt_no, s.model_cd, m.model_name, s.storage_day_qty, s.excluded_day_qty, s.free_day_used_qty, s.chargeable_day_qty,
       s.tier_1_day_qty, s.tier_2_day_qty, s.tier_3_day_qty, s.tier_4_up_day_qty, s.charge_amt
  FROM v_storage_month_as_of s JOIN model m ON m.model_cd = s.model_cd
 WHERE s.as_of_cd = 'CURRENT';

-- However many tiers a rate set has. Use this one when a schedule has more than three.
CREATE VIEW v_storage_month_tier AS
SELECT c.month_no, c.vin, c.receipt_no, c.size_class_cd, c.tier_no, c.rate_id, COUNT(*) AS chargeable_day_qty, ROUND(SUM(c.charge_amt), 2) AS charge_amt
  FROM v_storage_day c
 WHERE c.day_kind_text = 'CHARGEABLE' AND c.storage_dt >= (SELECT MIN(report_from_dt) FROM customer)
 GROUP BY c.month_no, c.vin, c.receipt_no, c.size_class_cd, c.tier_no, c.rate_id;

CREATE VIEW v_unit_month AS
SELECT month_no, vin, MAX(model_name) AS model_name, COUNT(*) AS receipt_qty, SUM(storage_day_qty) AS storage_day_qty, SUM(excluded_day_qty) AS excluded_day_qty, SUM(free_day_used_qty) AS free_day_used_qty,
       SUM(chargeable_day_qty) AS chargeable_day_qty, SUM(tier_1_day_qty) AS tier_1_day_qty, SUM(tier_2_day_qty) AS tier_2_day_qty, SUM(tier_3_day_qty) AS tier_3_day_qty,
       SUM(tier_4_up_day_qty) AS tier_4_up_day_qty, ROUND(SUM(charge_amt), 2) AS charge_amt
  FROM v_storage_month
 GROUP BY month_no, vin;

CREATE VIEW v_storage_total AS
SELECT month_no, COUNT(DISTINCT vin) AS unit_qty, COUNT(*) AS receipt_qty, SUM(storage_day_qty) AS storage_day_qty, SUM(excluded_day_qty) AS excluded_day_qty, SUM(free_day_used_qty) AS free_day_used_qty,
       SUM(chargeable_day_qty) AS chargeable_day_qty, SUM(tier_1_day_qty) AS tier_1_day_qty, SUM(tier_2_day_qty) AS tier_2_day_qty, SUM(tier_3_day_qty) AS tier_3_day_qty,
       SUM(tier_4_up_day_qty) AS tier_4_up_day_qty, ROUND(SUM(charge_amt), 2) AS charge_amt
  FROM v_storage_month
 GROUP BY month_no;

-- ===================================================================== R4, R5: invoices and differences
CREATE VIEW v_invoice_line AS
SELECT l.invoice_no, strftime('%Y-%m', i.billing_month_dt) AS month_no, l.line_no, l.vin, l.model_cd, l.size_class_cd, l.receipt_dt,
       COALESCE((SELECT day_qty FROM invoice_line_tier t WHERE t.invoice_no = l.invoice_no AND t.line_no = l.line_no AND t.tier_no = 1), 0) AS tier_1_day_qty,
       COALESCE((SELECT day_qty FROM invoice_line_tier t WHERE t.invoice_no = l.invoice_no AND t.line_no = l.line_no AND t.tier_no = 2), 0) AS tier_2_day_qty,
       COALESCE((SELECT day_qty FROM invoice_line_tier t WHERE t.invoice_no = l.invoice_no AND t.line_no = l.line_no AND t.tier_no = 3), 0) AS tier_3_day_qty,
       COALESCE((SELECT SUM(day_qty) FROM invoice_line_tier t WHERE t.invoice_no = l.invoice_no AND t.line_no = l.line_no AND t.tier_no >= 4), 0) AS tier_4_up_day_qty,
       l.chargeable_day_qty, l.line_cent_amt / 100.0 AS invoiced_amt
  FROM invoice_line l JOIN invoice i ON i.invoice_no = l.invoice_no;

CREATE VIEW v_invoice_check AS
SELECT i.invoice_no, strftime('%Y-%m', i.billing_month_dt) AS month_no, i.cut_off_ts, i.issued_dt, i.line_qty AS invoiced_line_qty, i.total_cent_amt / 100.0 AS invoiced_amt,
       d.cut_off_line_qty, d.cut_off_cent_amt / 100.0 AS cut_off_charge_amt, (d.cut_off_cent_amt - i.total_cent_amt) / 100.0 AS cut_off_difference_amt,
       d.run_cent_amt / 100.0 AS billing_run_charge_amt, d.match_qty AS billing_run_match_line_qty, (i.cut_off_ts < y.hold_log_start_ts) AS hold_history_inferred_flag
  FROM invoice i
  JOIN (SELECT invoice_no, SUM(step_1_cent_amt) AS run_cent_amt, SUM(step_2_cent_amt) AS cut_off_cent_amt, SUM(step_2_cent_amt > 0) AS cut_off_line_qty,
               SUM(line_no IS NOT NULL AND step_0_cent_amt = step_1_cent_amt) AS match_qty
          FROM v_calc_difference GROUP BY invoice_no) d ON d.invoice_no = i.invoice_no
  JOIN load_batch a ON a.load_batch_id = i.load_batch_id JOIN source_system y ON y.source_system_cd = a.source_system_cd;

CREATE VIEW v_difference_cause AS
WITH part AS (
  SELECT d.invoice_no, d.vin, d.receipt_no, d.line_no, c.cause_cd, c.step_no, c.cause_name,
         CASE c.step_no WHEN 1 THEN step_1_cent_amt - step_0_cent_amt WHEN 2 THEN step_2_cent_amt - step_1_cent_amt WHEN 3 THEN step_3_cent_amt - step_2_cent_amt
                        WHEN 4 THEN step_4_cent_amt - step_3_cent_amt ELSE step_5_cent_amt - step_4_cent_amt END AS cause_cent_amt
    FROM v_calc_difference d CROSS JOIN difference_cause c
   WHERE d.line_no IS NOT NULL OR d.step_5_cent_amt <> 0)
SELECT p.invoice_no, strftime('%Y-%m', i.billing_month_dt) AS month_no, p.line_no, p.vin, p.receipt_no, p.cause_cd, p.step_no, p.cause_name, COALESCE(CASE WHEN p.step_no = 5 THEN t.change_text ELSE l.change_text END, p.cause_name) AS change_text,
       l.record_text, p.cause_cent_amt / 100.0 AS cause_amt
  FROM part p JOIN invoice i ON i.invoice_no = p.invoice_no
  LEFT JOIN v_calc_late_list l ON l.invoice_no = p.invoice_no AND l.vin = p.vin AND l.cause_cd = p.cause_cd
  LEFT JOIN v_calc_late_terms t ON t.invoice_no = p.invoice_no
 WHERE p.cause_cent_amt <> 0;

CREATE VIEW v_charge_difference AS
WITH part AS (
  SELECT d.*, step_1_cent_amt - step_0_cent_amt AS run_cent_amt, step_2_cent_amt - step_1_cent_amt AS day_cent_amt, step_3_cent_amt - step_2_cent_amt AS yard_cent_amt,
         step_4_cent_amt - step_3_cent_amt AS hold_cent_amt, step_5_cent_amt - step_4_cent_amt AS terms_cent_amt
    FROM v_calc_difference d WHERE d.line_no IS NOT NULL OR d.step_5_cent_amt <> 0),
named AS (SELECT MAX(CASE step_no WHEN 1 THEN cause_name END) AS run_name, MAX(CASE step_no WHEN 2 THEN cause_name END) AS day_name, MAX(CASE step_no WHEN 5 THEN cause_name END) AS terms_name,
                 MAX(CASE step_no WHEN 3 THEN cause_name END) AS yard_name, MAX(CASE step_no WHEN 4 THEN cause_name END) AS hold_name FROM difference_cause)
SELECT p.invoice_no, strftime('%Y-%m', i.billing_month_dt) AS month_no, p.line_no, p.vin, u.model_cd, m.model_name, p.receipt_no,
       p.step_0_cent_amt / 100.0 AS invoiced_amt, p.step_5_cent_amt / 100.0 AS current_charge_amt, (p.step_5_cent_amt - p.step_0_cent_amt) / 100.0 AS difference_amt,
       p.run_cent_amt / 100.0 AS run_cause_amt, p.day_cent_amt / 100.0 AS day_cause_amt, p.yard_cent_amt / 100.0 AS yard_cause_amt,
       p.hold_cent_amt / 100.0 AS hold_cause_amt, p.terms_cent_amt / 100.0 AS terms_cause_amt,
       CASE WHEN run_cent_amt = 0 AND day_cent_amt = 0 AND yard_cent_amt = 0 AND hold_cent_amt = 0 AND terms_cent_amt = 0 THEN 'No difference' ELSE substr(
            CASE WHEN run_cent_amt <> 0 THEN '; ' || n.run_name ELSE '' END || CASE WHEN day_cent_amt <> 0 THEN '; ' || n.day_name ELSE '' END ||
            CASE WHEN yard_cent_amt <> 0 THEN '; ' || COALESCE(y.change_text, n.yard_name) ELSE '' END || CASE WHEN hold_cent_amt <> 0 THEN '; ' || COALESCE(h.change_text, n.hold_name) ELSE '' END ||
            CASE WHEN terms_cent_amt <> 0 THEN '; ' || COALESCE(t.change_text, n.terms_name) ELSE '' END, 3) END AS cause_list_text,
       NULLIF(substr(CASE WHEN yard_cent_amt <> 0 THEN '; ' || COALESCE(y.record_text, '') ELSE '' END || CASE WHEN hold_cent_amt <> 0 THEN '; ' || COALESCE(h.record_text, '') ELSE '' END, 3), '') AS record_text
  FROM part p CROSS JOIN named n
  JOIN invoice i ON i.invoice_no = p.invoice_no JOIN unit u ON u.vin = p.vin JOIN model m ON m.model_cd = u.model_cd
  LEFT JOIN v_calc_late_list y ON y.invoice_no = p.invoice_no AND y.vin = p.vin AND y.cause_cd = 'YARD'
  LEFT JOIN v_calc_late_list h ON h.invoice_no = p.invoice_no AND h.vin = p.vin AND h.cause_cd = 'HOLD'
  LEFT JOIN v_calc_late_terms t ON t.invoice_no = p.invoice_no;

CREATE VIEW v_difference_summary AS
SELECT invoice_no, month_no, cause_cd, step_no, cause_name, change_text, COUNT(*) AS line_qty, ROUND(SUM(cause_amt), 2) AS cause_amt
  FROM v_difference_cause
 GROUP BY invoice_no, month_no, cause_cd, step_no, cause_name, change_text;

CREATE VIEW v_invoice_balance AS
SELECT i.invoice_no, strftime('%Y-%m', i.billing_month_dt) AS month_no, i.total_cent_amt / 100.0 AS invoiced_amt, c.cent_amt / 100.0 AS current_charge_amt,
       (c.cent_amt - i.total_cent_amt) / 100.0 AS difference_amt, COALESCE(m.cent_amt, 0) / 100.0 AS memo_amt, (c.cent_amt - i.total_cent_amt - COALESCE(m.cent_amt, 0)) / 100.0 AS to_settle_amt
  FROM invoice i
  JOIN (SELECT month_dt, SUM(charge_cent_amt) AS cent_amt FROM v_calc_month WHERE as_of_cd = 'CURRENT' GROUP BY month_dt) c ON c.month_dt = i.billing_month_dt
  LEFT JOIN (SELECT invoice_no, SUM(memo_cent_amt) AS cent_amt FROM memo GROUP BY invoice_no) m ON m.invoice_no = i.invoice_no;

-- ===================================================================== R6: hold days
CREATE VIEW v_hold_day AS
SELECT d.vin, d.receipt_no, d.storage_dt, h.hold_id, h.hold_cd, h.party_cd, d.model_cd, d.day_kind_text
  FROM v_calc_charge d
  JOIN v_calc_hold h ON h.as_of_cd = 'CURRENT' AND h.vin = d.vin AND h.placed_dt <= d.storage_dt AND (h.released_dt IS NULL OR h.released_dt > d.storage_dt)
 WHERE d.as_of_cd = 'CURRENT';

CREATE VIEW v_hold_day_total AS
WITH base AS (SELECT vin, storage_dt, hold_cd, party_cd, strftime('%Y', storage_dt) AS y, strftime('%Y-%m', storage_dt) AS m, strftime('%Y', storage_dt) || '-Q' || ((strftime('%m', storage_dt) + 2) / 3) AS q
                FROM v_hold_day WHERE storage_dt >= (SELECT MIN(report_from_dt) FROM customer)),
kind AS (SELECT 'MONTH' AS period_type_text UNION ALL SELECT 'QUARTER' UNION ALL SELECT 'YEAR'),
cut AS (SELECT 'TOTAL' AS breakdown_text UNION ALL SELECT 'HOLD CODE' UNION ALL SELECT 'PARTY' UNION ALL SELECT 'HOLD CODE AND PARTY')
SELECT k.period_type_text, CASE k.period_type_text WHEN 'MONTH' THEN b.m WHEN 'QUARTER' THEN b.q ELSE b.y END AS period_no, c.breakdown_text,
       CASE WHEN c.breakdown_text LIKE 'HOLD CODE%' THEN b.hold_cd END AS hold_cd, CASE WHEN c.breakdown_text LIKE '%PARTY' THEN b.party_cd END AS party_cd,
       COUNT(DISTINCT b.vin) AS unit_qty, COUNT(DISTINCT b.vin || b.storage_dt) AS hold_day_qty
  FROM base b CROSS JOIN kind k CROSS JOIN cut c
 GROUP BY 1, 2, 3, 4, 5;

-- ===================================================================== R7: receipts and dwell
CREATE VIEW v_receipt AS
SELECT s.vin, s.receipt_no, r.model_cd, m.model_name, MIN(s.in_local_ts) AS receipt_local_ts,
       CASE WHEN COUNT(*) = COUNT(s.out_ts) THEN MAX(s.out_local_ts) END AS release_local_ts,
       COUNT(*) AS stay_qty, r.receipt_size_class_cd, r.free_day_qty,
       CASE WHEN COUNT(*) = COUNT(s.out_ts) THEN strftime('%s', MAX(s.out_ts)) - strftime('%s', MIN(s.in_ts)) END AS dwell_second_qty,
       CASE WHEN COUNT(*) = COUNT(s.out_ts) THEN ROUND((strftime('%s', MAX(s.out_ts)) - strftime('%s', MIN(s.in_ts))) / 86400.0, 1) END AS dwell_day_qty,
       CASE WHEN COUNT(*) = COUNT(s.out_ts) THEN datetime(MAX(s.out_ts), '+' || (SELECT reentry_hour_qty FROM reentry_window ORDER BY effective_from_dt DESC, entered_ts DESC LIMIT 1) || ' hours') <= (SELECT MAX(extract_ts) FROM load_batch)
            ELSE 0 END AS release_final_flag
  FROM v_stay s JOIN v_calc_receipt r ON r.as_of_cd = 'CURRENT' AND r.vin = s.vin AND r.receipt_no = s.receipt_no JOIN model m ON m.model_cd = r.model_cd
 GROUP BY s.vin, s.receipt_no, r.model_cd, m.model_name, r.receipt_size_class_cd, r.free_day_qty;

CREATE VIEW v_dwell AS
WITH base AS (SELECT model_cd, model_name, dwell_second_qty, strftime('%Y', release_local_ts) AS y, strftime('%Y-%m', release_local_ts) AS m, strftime('%Y', release_local_ts) || '-Q' || ((strftime('%m', release_local_ts) + 2) / 3) AS q
                FROM v_receipt WHERE release_final_flag = 1 AND date(release_local_ts) >= (SELECT MIN(report_from_dt) FROM customer)),
kind AS (SELECT 'MONTH' AS period_type_text UNION ALL SELECT 'QUARTER' UNION ALL SELECT 'YEAR'),
cut AS (SELECT 'MODEL' AS breakdown_text UNION ALL SELECT 'ALL MODELS')
SELECT k.period_type_text, CASE k.period_type_text WHEN 'MONTH' THEN b.m WHEN 'QUARTER' THEN b.q ELSE b.y END AS period_no, c.breakdown_text,
       CASE WHEN c.breakdown_text = 'MODEL' THEN b.model_cd END AS model_cd, CASE WHEN c.breakdown_text = 'MODEL' THEN b.model_name ELSE 'All models' END AS model_name,
       COUNT(*) AS release_qty, SUM(b.dwell_second_qty) / 86400.0 AS dwell_day_total_qty, ROUND(SUM(b.dwell_second_qty) / 86400.0 / COUNT(*), 1) AS average_dwell_day_qty
  FROM base b CROSS JOIN kind k CROSS JOIN cut c
 GROUP BY 1, 2, 3, 4, 5;

-- ===================================================================== records only a person can settle
CREATE VIEW v_data_exception AS
SELECT 'Arrival under a VIN that is on no manifest' AS exception_type_text, e.scanned_vin AS vin, e.event_id,
       'Voyage ' || e.voyage_no || '. Units on that voyage with no arrival: ' ||
       COALESCE((SELECT group_concat(u.vin, ', ') FROM unit u WHERE u.voyage_no = e.voyage_no AND u.vin NOT IN (SELECT vin FROM v_calc_stay WHERE as_of_cd = 'CURRENT')), 'none') AS detail_text
  FROM v_calc_gate_event g JOIN yard_event e ON e.event_id = g.event_id
 WHERE g.as_of_cd = 'CURRENT' AND g.gate_effect_qty = 1 AND g.vin NOT IN (SELECT vin FROM unit)
UNION ALL
SELECT 'Manifest unit with no arrival', u.vin, NULL, 'Voyage ' || COALESCE(u.voyage_no, 'none') || '. No storage is counted or charged'
  FROM unit u WHERE u.vin NOT IN (SELECT vin FROM v_calc_stay WHERE as_of_cd = 'CURRENT')
UNION ALL
SELECT 'Out-gate with no arrival before it', vin, event_id, 'Out-gate ignored'
  FROM (SELECT vin, event_id, gate_effect_qty, LAG(gate_effect_qty, 1, -1) OVER (PARTITION BY vin, terminal_cd ORDER BY event_ts, event_id) AS before_qty FROM v_calc_gate_event WHERE as_of_cd = 'CURRENT')
 WHERE gate_effect_qty = -1 AND before_qty = -1
UNION ALL
SELECT 'Chargeable day with no rate', vin, in_event_id, 'Day ' || storage_dt || ': no size class, free time or rate in effect'
  FROM v_calc_charge WHERE as_of_cd = 'CURRENT' AND (day_kind_text = 'NO TERMS' OR (day_kind_text = 'CHARGEABLE' AND rate_id IS NULL));

-- ===================================================================== asking for a past moment in terminal local time
CREATE VIEW v_as_of_point AS
SELECT p.as_of_cd, p.as_of_name,
       datetime(p.record_ts, (SELECT o.utc_offset_minute_qty FROM time_zone_offset o WHERE o.time_zone_cd = 'America/New_York' AND o.offset_start_ts <= p.record_ts ORDER BY o.offset_start_ts DESC LIMIT 1) || ' minutes') AS terminal_local_ts,
       p.record_ts
  FROM as_of_point p;

-- INSERT INTO v_as_of_point (as_of_cd, as_of_name, terminal_local_ts) VALUES ('MAY20', 'Close of business 20 May', '2026-05-20 17:00:00');
CREATE TRIGGER trg_v_as_of_point_insert INSTEAD OF INSERT ON v_as_of_point BEGIN
  INSERT INTO as_of_point (as_of_cd, as_of_name, record_ts)
  SELECT NEW.as_of_cd, NEW.as_of_name,
         (SELECT datetime(NEW.terminal_local_ts, (-o.utc_offset_minute_qty) || ' minutes') FROM time_zone_offset o
           WHERE o.time_zone_cd = 'America/New_York' AND datetime(NEW.terminal_local_ts, (-o.utc_offset_minute_qty) || ' minutes') >= o.offset_start_ts
           ORDER BY o.offset_start_ts DESC LIMIT 1);
END;
