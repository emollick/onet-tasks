-- CylTrack  rent_run.sql
-- Builds the draft cylinder rent for job_param.period.  Called by cyljob.py rent.
-- Safe to run again until the month is closed.

DELETE FROM rent_line
WHERE period = (SELECT period FROM job_param) AND status = 'DRAFT';

INSERT INTO rent_line (period, cust_no, gas_group, cyl_days, amount, status, run_at)
WITH RECURSIVE
p AS (
  SELECT period,
         date(period || '-01')                      AS d0,
         date(period || '-01','+1 month','-1 day')  AS d1
  FROM job_param
),
cal(d) AS (
  SELECT d0 FROM p
  UNION ALL
  SELECT date(cal.d, '+1 day') FROM cal, p WHERE cal.d < p.d1
),
moves AS MATERIALIZED (
  SELECT l.cust_no, g.gas_group, l.move_date, SUM(l.qty * g.cyl_per_unit) AS cyl
  FROM ledger l JOIN product g ON g.product_code = l.product_code
  GROUP BY l.cust_no, g.gas_group, l.move_date
),
keys AS (
  SELECT DISTINCT cust_no, gas_group FROM moves
),
held AS MATERIALIZED (            -- closing balance for each day
  SELECT k.cust_no, k.gas_group, cal.d,
         (SELECT SUM(m.cyl) FROM moves m
          WHERE m.cust_no = k.cust_no AND m.gas_group = k.gas_group
            AND m.move_date <= cal.d) AS cyl
  FROM keys k CROSS JOIN cal
),
billable AS (                     -- leased cylinders are prepaid
  SELECT h.cust_no, h.gas_group, h.d,
         MAX(COALESCE(h.cyl, 0) - COALESCE(s.qty, 0), 0) AS cyl
  FROM held h
  LEFT JOIN lease s ON s.cust_no = h.cust_no AND s.gas_group = h.gas_group
                   AND h.d BETWEEN s.start_date AND s.end_date
),
price AS (                        -- contract first, then list; newest wins
  SELECT k.cust_no, k.gas_group,
         (SELECT r.daily_rate FROM rent_rate r, p
          WHERE r.gas_group = k.gas_group
            AND (r.cust_no = k.cust_no OR r.cust_no IS NULL)
            AND p.d1 BETWEEN r.eff_from AND COALESCE(r.eff_to, '9999-12-31')
          ORDER BY r.cust_no IS NULL, r.eff_from DESC
          LIMIT 1) AS daily_rate
  FROM keys k
)
SELECT p.period, b.cust_no, b.gas_group,
       SUM(b.cyl),
       ROUND(SUM(b.cyl) * x.daily_rate, 2),
       'DRAFT',
       j.run_at
FROM billable b
JOIN price x    ON x.cust_no = b.cust_no AND x.gas_group = b.gas_group
JOIN customer c ON c.cust_no = b.cust_no AND c.status = 'A'
JOIN p
JOIN job_param j
GROUP BY p.period, b.cust_no, b.gas_group, x.daily_rate, j.run_at
HAVING SUM(b.cyl) > 0;
