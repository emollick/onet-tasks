-- CylTrack  nightly_post.sql
-- Posts handheld lines received since the last run.  Called by cyljob.py nightly.

-- 1. movements
INSERT INTO ledger (raw_id, cust_no, product_code, move_date, qty, type, period,
                    batch_id, posted_at, posted_by)
SELECT r.raw_id,
       c.cust_no,
       r.product_code,
       date(r.scanned_at_utc, 'localtime'),
       CASE r.direction WHEN 'D' THEN r.qty ELSE -r.qty END,
       'MOVE',
       strftime('%Y-%m', r.scanned_at_utc, 'localtime'),
       j.batch_id,
       j.run_at,
       'nightly'
FROM scan_raw r
JOIN customer c ON c.cust_no = r.cust_no
JOIN job_param j
WHERE r.posted_batch IS NULL
  AND r.direction IN ('D','R')
  -- resent lines: post once
  AND r.raw_id = (SELECT MIN(x.raw_id) FROM scan_raw x WHERE x.scan_uuid = r.scan_uuid)
  -- voided tickets
  AND NOT EXISTS (SELECT 1 FROM scan_raw v
                  WHERE v.direction = 'V'
                    AND v.ticket_no = r.ticket_no
                    AND v.posted_batch IS NULL)
ORDER BY r.raw_id;

-- 2. on-hand balances
INSERT INTO balance (cust_no, product_code, on_hand, updated_at)
SELECT l.cust_no, l.product_code, SUM(l.qty), j.run_at
FROM ledger l JOIN job_param j ON l.batch_id = j.batch_id
WHERE l.type = 'MOVE'
GROUP BY l.cust_no, l.product_code
ON CONFLICT (cust_no, product_code)
DO UPDATE SET on_hand = on_hand + excluded.on_hand, updated_at = excluded.updated_at;

-- 3. mark as done
UPDATE scan_raw SET posted_batch = (SELECT batch_id FROM job_param)
WHERE posted_batch IS NULL;
