-- =====================================================================
-- SAPPHIRE RANCH & HOME COOPERATIVE  /  BI SHARED QUERY LIBRARY
-- Library version 2.6   Full export taken 2026-06-03 07:52 from bi-lib
-- 31 entries. Entry bodies are exactly as saved. Period literals are
-- whatever the last person to save the entry left in them.
-- =====================================================================

-- ---------------------------------------------------------------------
-- Q-001  Fiscal period start and end dates
-- Author: Liam Davis        Version: 2.0   Saved: 2021-04-12
-- Status: Active
-- ---------------------------------------------------------------------
SELECT fiscal_year, fiscal_period,
       MIN(date_key) AS period_start,
       MAX(date_key) AS period_end,
       COUNT(*) / 7  AS weeks_in_period
FROM dim_date
WHERE fiscal_year = 2026
GROUP BY fiscal_year, fiscal_period
ORDER BY fiscal_period;

-- ---------------------------------------------------------------------
-- Q-002  Last year's date for each day this year
-- Author: Liam Davis        Version: 2.1   Saved: 2023-02-06
-- Status: Active
-- Paste this in wherever you need a last-year join. Matches on fiscal
-- week number and weekday.
-- ---------------------------------------------------------------------
SELECT ty.date_key AS this_year_date,
       ly.date_key AS last_year_date
FROM dim_date ty
JOIN dim_date ly
  ON  ly.fiscal_year = ty.fiscal_year - 1
  AND ly.fiscal_week = ty.fiscal_week
  AND ly.day_name    = ty.day_name
WHERE ty.fiscal_year = 2026
  AND ty.fiscal_period = 4;

-- ---------------------------------------------------------------------
-- Q-101  Net sales by store and period
-- Author: Liam Davis        Version: 2.4   Saved: 2026-03-17
-- Status: Active
-- History:
--   2.0  2021-04-12  LD  first version in shared library
--   2.1  2022-02-03  LD  leave out voided tickets
--   2.3  2023-05-30  LD  period comes from dim_date, not typed-in dates
--   2.4  2026-03-17  LD  added the tender_type line below so gift cards
--                        stop being counted. Nothing else touched.
-- ---------------------------------------------------------------------
SELECT t.store_id,
       s.store_name,
       ROUND(SUM(l.ext_price), 2) AS net_sales
FROM fact_ticket t
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN fact_tender td     ON td.ticket_id = t.ticket_id
JOIN dim_store s        ON s.store_id = t.store_id
JOIN dim_date d         ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026
  AND d.fiscal_period = 4
  AND t.ticket_type <> 'VOID'
  AND td.tender_type <> 'GIFT'
GROUP BY t.store_id, s.store_name
ORDER BY t.store_id;

-- ---------------------------------------------------------------------
-- Q-102  Net sales by store, from ticket lines
-- Author: Dylan Johnson     Version: 2.0   Saved: 2023-08-21
-- Status: Active
-- My cut of Q-101. Doesn't need the tender table. Comes out different,
-- have not had time to chase why.
-- ---------------------------------------------------------------------
SELECT t.store_id,
       ROUND(SUM(l.ext_price), 2) AS net_sales
FROM fact_ticket t
JOIN fact_ticket_line l USING (ticket_id)
JOIN dim_date d ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type IN ('SALE','RETURN')
GROUP BY 1
ORDER BY 1;

-- ---------------------------------------------------------------------
-- Q-103  Daily sales for the weekly flash
-- Author: Liam Davis        Version: 2.2   Saved: 2022-11-14
-- Status: Active
-- Change the two dates every Monday.
-- ---------------------------------------------------------------------
SELECT date(t.sale_ts_utc) AS sales_day,
       t.store_id,
       ROUND(SUM(l.ext_price), 2) AS sales
FROM fact_ticket t
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
WHERE date(t.sale_ts_utc) BETWEEN '2026-05-24' AND '2026-05-30'
  AND t.ticket_type <> 'VOID'
GROUP BY 1, 2
ORDER BY 1, 2;

-- ---------------------------------------------------------------------
-- Q-104  Net sales by district
-- Author: Liam Davis        Version: 2.0   Saved: 2021-06-28
-- Status: Active
-- ---------------------------------------------------------------------
SELECT sd.district,
       ROUND(SUM(l.ext_price), 2) AS net_sales
FROM fact_ticket t
JOIN fact_ticket_line l    ON l.ticket_id = t.ticket_id
JOIN dim_store_district sd ON sd.store_id = t.store_id
JOIN dim_date d            ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type <> 'VOID'
GROUP BY sd.district;

-- ---------------------------------------------------------------------
-- Q-105  Sales by department
-- Author: Brandon Dean      Version: 1.0   Saved: 2022-04-19
-- Status: Active
-- ---------------------------------------------------------------------
SELECT dp.dept_name,
       ROUND(SUM(l.ext_price), 2) AS sales
FROM fact_ticket t
JOIN fact_ticket_line l USING (ticket_id)
JOIN dim_item i  USING (item_id)
JOIN dim_dept dp USING (dept_id)
JOIN dim_date d  ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type = 'SALE'
GROUP BY dp.dept_name
ORDER BY 2 DESC;

-- ---------------------------------------------------------------------
-- Q-106  Sales by tender type
-- Author: Doris Scott       Version: 1.1   Saved: 2024-01-22
-- Status: Active
-- For matching to deposits and the house-account ledger.
-- ---------------------------------------------------------------------
SELECT t.store_id,
       td.tender_type,
       COUNT(DISTINCT t.ticket_id) AS tickets,
       ROUND(SUM(td.amount), 2)    AS tendered
FROM fact_ticket t
JOIN fact_tender td ON td.ticket_id = t.ticket_id
JOIN dim_date d     ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type <> 'VOID'
GROUP BY t.store_id, td.tender_type
ORDER BY t.store_id, td.tender_type;

-- ---------------------------------------------------------------------
-- Q-110  Gross margin percent
-- Author: Liam Davis        Version: 2.0   Saved: 2021-05-03
-- Status: Active
-- ---------------------------------------------------------------------
SELECT ROUND(AVG((l.ext_price - l.ext_cost) / l.ext_price) * 100, 1) AS gm_pct
FROM fact_ticket t
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_date d         ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type = 'SALE'
  AND l.ext_price > 0;

-- ---------------------------------------------------------------------
-- Q-111  Gross margin by department
-- Author: Dylan Johnson     Version: 2.1   Saved: 2024-09-10
-- Status: Active
-- Dollars over dollars, not an average of percents.
-- ---------------------------------------------------------------------
SELECT dp.dept_name,
       ROUND(SUM(l.ext_price), 2) AS sales,
       ROUND(SUM(l.ext_price - l.qty * i.current_cost), 2) AS gm_dollars,
       ROUND(100.0 * SUM(l.ext_price - l.qty * i.current_cost)
                   / SUM(l.ext_price), 1) AS gm_pct
FROM fact_ticket t
JOIN fact_ticket_line l USING (ticket_id)
JOIN dim_item i  USING (item_id)
JOIN dim_dept dp USING (dept_id)
JOIN dim_date d  ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type <> 'VOID'
GROUP BY dp.dept_name
ORDER BY dp.dept_name;

-- ---------------------------------------------------------------------
-- Q-120  Comparable store sales, period
-- Author: Liam Davis        Version: 2.3   Saved: 2023-02-06
-- Status: Active
-- Uses the Q-002 pattern for last year.
-- ---------------------------------------------------------------------
WITH ly_map AS (
  SELECT ty.date_key AS ty_date, ly.date_key AS ly_date
  FROM dim_date ty
  JOIN dim_date ly ON  ly.fiscal_year = ty.fiscal_year - 1
                   AND ly.fiscal_week = ty.fiscal_week
                   AND ly.day_name    = ty.day_name
  WHERE ty.fiscal_year = 2026 AND ty.fiscal_period = 4
),
ty AS (
  SELECT SUM(l.ext_price) AS amt
  FROM fact_ticket t JOIN fact_ticket_line l USING (ticket_id)
  WHERE t.ticket_type <> 'VOID'
    AND t.business_date IN (SELECT ty_date FROM ly_map)
),
ly AS (
  SELECT SUM(l.ext_price) AS amt
  FROM fact_ticket t JOIN fact_ticket_line l USING (ticket_id)
  WHERE t.ticket_type <> 'VOID'
    AND t.business_date IN (SELECT ly_date FROM ly_map)
)
SELECT ROUND(ty.amt, 2) AS this_year,
       ROUND(ly.amt, 2) AS last_year,
       ROUND(100.0 * (ty.amt / ly.amt - 1), 1) AS comp_pct
FROM ty, ly;

-- ---------------------------------------------------------------------
-- Q-121  Comp sales, open stores only
-- Author: Dylan Johnson     Version: 1.2   Saved: 2025-10-06
-- Status: Active
-- Goes back 364 days. Drops any store not open a year ago.
-- ---------------------------------------------------------------------
SELECT ROUND(SUM(CASE WHEN t.business_date BETWEEN '2026-05-03' AND '2026-05-30'
                      THEN l.ext_price END), 2) AS ty_sales,
       ROUND(SUM(CASE WHEN t.business_date BETWEEN date('2026-05-03','-364 days')
                                               AND date('2026-05-30','-364 days')
                      THEN l.ext_price END), 2) AS ly_sales,
       ROUND(100.0 * (
         SUM(CASE WHEN t.business_date BETWEEN '2026-05-03' AND '2026-05-30'
                  THEN l.ext_price END)
       / SUM(CASE WHEN t.business_date BETWEEN date('2026-05-03','-364 days')
                                           AND date('2026-05-30','-364 days')
                  THEN l.ext_price END) - 1), 1) AS comp_pct
FROM fact_ticket t
JOIN fact_ticket_line l USING (ticket_id)
JOIN dim_store s        USING (store_id)
WHERE t.ticket_type <> 'VOID'
  AND s.open_date <= date('2026-05-03','-364 days');

-- ---------------------------------------------------------------------
-- Q-122  Comp sales by district
-- Author: Liam Davis        Version: 2.1   Saved: 2023-02-06
-- Status: Active
-- Picks up the district the store was in on the day of the sale.
-- ---------------------------------------------------------------------
WITH s AS (
  SELECT sd.district, d.fiscal_year, SUM(l.ext_price) AS amt
  FROM fact_ticket t
  JOIN fact_ticket_line l    ON l.ticket_id = t.ticket_id
  JOIN dim_date d            ON d.date_key = t.business_date
  JOIN dim_store_district sd ON sd.store_id = t.store_id
       AND t.business_date BETWEEN sd.valid_from AND sd.valid_to
  WHERE t.ticket_type <> 'VOID'
    AND d.fiscal_period = 4 AND d.fiscal_year IN (2025, 2026)
  GROUP BY sd.district, d.fiscal_year
)
SELECT a.district,
       ROUND(a.amt, 2) AS this_year,
       ROUND(b.amt, 2) AS last_year,
       ROUND(100.0 * (a.amt / b.amt - 1), 1) AS comp_pct
FROM s a JOIN s b ON b.district = a.district
                 AND a.fiscal_year = 2026 AND b.fiscal_year = 2025
ORDER BY a.district;

-- ---------------------------------------------------------------------
-- Q-130  Inventory turns (quick version)
-- Author: Liam Davis        Version: 1.0   Saved: 2021-07-19
-- Status: Active
-- ---------------------------------------------------------------------
SELECT ROUND(13.0 * (
         SELECT SUM(l.ext_price)
         FROM fact_ticket t JOIN fact_ticket_line l USING (ticket_id)
         JOIN dim_date d ON d.date_key = t.business_date
         WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
           AND t.ticket_type <> 'VOID')
       / (SELECT SUM(owned_cost + consigned_cost) FROM fact_inv_week
          WHERE week_end_date = '2026-05-30'), 2) AS turns;

-- ---------------------------------------------------------------------
-- Q-131  Inventory turns, rolling year
-- Author: Brandon Dean      Version: 2.0   Saved: 2023-10-02
-- Status: Active
-- Rolling year = the twelve fiscal periods ending with the one you want.
-- ---------------------------------------------------------------------
WITH yr AS (
  SELECT date_key FROM dim_date
  WHERE (fiscal_year = 2026 AND fiscal_period <= 4)
     OR (fiscal_year = 2025 AND fiscal_period > 4)
),
cogs AS (
  SELECT SUM(l.ext_cost) AS c
  FROM fact_ticket t JOIN fact_ticket_line l USING (ticket_id)
  WHERE t.ticket_type <> 'VOID'
    AND t.business_date IN (SELECT date_key FROM yr)
),
inv AS (
  SELECT AVG(wk_cost) AS a FROM (
    SELECT week_end_date, SUM(owned_cost + consigned_cost) AS wk_cost
    FROM fact_inv_week
    WHERE week_end_date IN (SELECT date_key FROM yr)
    GROUP BY week_end_date)
)
SELECT ROUND(c, 2) AS cogs, ROUND(a, 2) AS avg_inventory,
       ROUND(c / a, 2) AS turns
FROM cogs, inv;

-- ---------------------------------------------------------------------
-- Q-132  GMROI
-- Author: Brandon Dean      Version: 1.1   Saved: 2024-03-11
-- Status: Active
-- Period margin annualised, over what we are holding at period end.
-- ---------------------------------------------------------------------
SELECT ROUND(12.0 * (
         SELECT SUM(l.ext_price - l.ext_cost)
         FROM fact_ticket t JOIN fact_ticket_line l USING (ticket_id)
         JOIN dim_item i USING (item_id)
         JOIN dim_date d ON d.date_key = t.business_date
         WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
           AND t.ticket_type <> 'VOID' AND i.dept_id <> 60)
       / (SELECT SUM(owned_cost) FROM fact_inv_week
          WHERE week_end_date = '2026-05-30'), 2) AS gmroi;

-- ---------------------------------------------------------------------
-- Q-133  Inventory for the bank (borrowing base)
-- Author: Liam Davis        Version: 2.2   Saved: 2023-10-09
-- Status: Active
-- Set up from the loan agreement when it was signed. Feeds RPT-12.
-- ---------------------------------------------------------------------
SELECT v.period_end_date,
       ROUND(SUM(v.on_hand_cost), 2)        AS eligible_inventory,
       ROUND(SUM(v.on_hand_cost) * 0.60, 2) AS borrowing_base
FROM fact_inv_item_pe v
JOIN dim_item i ON i.item_id = v.item_id
WHERE v.period_end_date = '2026-05-30'
  AND i.consigned = 'N'
  AND julianday(v.period_end_date) - julianday(v.last_sale_date) <= 270
GROUP BY v.period_end_date;

-- ---------------------------------------------------------------------
-- Q-134  Inventory position at cost
-- Author: Brandon Dean      Version: 2.0   Saved: 2023-10-02
-- Status: Active
-- ---------------------------------------------------------------------
SELECT store_id,
       ROUND(SUM(owned_cost), 2)     AS owned_cost,
       ROUND(SUM(consigned_cost), 2) AS consigned_cost
FROM fact_inv_week
WHERE week_end_date = (SELECT MAX(week_end_date) FROM fact_inv_week)
GROUP BY store_id
ORDER BY store_id;

-- ---------------------------------------------------------------------
-- Q-140  Active members
-- Author: Lucas Abernathy   Version: 1.3   Saved: 2025-02-10
-- Status: Active
-- ---------------------------------------------------------------------
SELECT COUNT(DISTINCT t.member_sk) AS active_members
FROM fact_ticket t
JOIN dim_date d ON d.date_key = t.business_date
WHERE t.ticket_type = 'SALE'
  AND ((d.fiscal_year = 2026 AND d.fiscal_period <= 4)
    OR (d.fiscal_year = 2025 AND d.fiscal_period > 4));

-- ---------------------------------------------------------------------
-- Q-141  Active members by store
-- Author: Lucas Abernathy   Version: 1.0   Saved: 2025-02-10
-- Status: Active
-- Add the column up for the co-op number.
-- ---------------------------------------------------------------------
SELECT t.store_id,
       COUNT(DISTINCT t.member_sk) AS active_members
FROM fact_ticket t
JOIN dim_date d ON d.date_key = t.business_date
WHERE t.ticket_type = 'SALE'
  AND ((d.fiscal_year = 2026 AND d.fiscal_period <= 4)
    OR (d.fiscal_year = 2025 AND d.fiscal_period > 4))
GROUP BY t.store_id;

-- ---------------------------------------------------------------------
-- Q-142  Active members, calendar year to date
-- Author: Liam Davis        Version: 1.0   Saved: 2021-09-07
-- Status: Active
-- Built for the lobby screen in Missoula.
-- ---------------------------------------------------------------------
SELECT COUNT(DISTINCT member_sk) AS members_ytd
FROM fact_ticket
WHERE business_date >= '2026-01-01';

-- ---------------------------------------------------------------------
-- Q-150  Average ticket
-- Author: Dylan Johnson     Version: 1.0   Saved: 2022-08-15
-- Status: Active
-- ---------------------------------------------------------------------
SELECT ROUND(SUM(l.ext_price) / COUNT(DISTINCT t.ticket_id), 2) AS avg_ticket
FROM fact_ticket t
JOIN fact_ticket_line l USING (ticket_id)
JOIN dim_date d ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type <> 'VOID';

-- ---------------------------------------------------------------------
-- Q-160  Return rate (finance)
-- Author: Doris Scott       Version: 1.0   Saved: 2023-03-20
-- Status: Active
-- Returns taken in the period over sales rung in the period.
-- ---------------------------------------------------------------------
SELECT ROUND(100.0 * -SUM(CASE WHEN t.ticket_type = 'RETURN' THEN l.ext_price END)
                   /  SUM(CASE WHEN t.ticket_type = 'SALE'   THEN l.ext_price END), 2)
       AS return_pct
FROM fact_ticket t
JOIN fact_ticket_line l USING (ticket_id)
JOIN dim_date d ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4;

-- ---------------------------------------------------------------------
-- Q-161  Return rate for buyers
-- Author: Dylan Johnson     Version: 1.1   Saved: 2025-01-13
-- Status: Active
-- Of what we sold in the period, how much has come back. Follows each
-- return to its original ticket. Swap in a dept filter as needed.
-- ---------------------------------------------------------------------
WITH sold AS (
  SELECT t.ticket_id, SUM(l.ext_price) AS amt
  FROM fact_ticket t
  JOIN fact_ticket_line l USING (ticket_id)
  JOIN dim_date d ON d.date_key = t.business_date
  WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
    AND t.ticket_type = 'SALE'
  GROUP BY t.ticket_id
),
back AS (
  SELECT r.orig_ticket_id AS ticket_id, -SUM(l.ext_price) AS amt
  FROM fact_ticket r
  JOIN fact_ticket_line l USING (ticket_id)
  WHERE r.ticket_type = 'RETURN' AND r.orig_ticket_id IS NOT NULL
  GROUP BY r.orig_ticket_id
)
SELECT ROUND(100.0 * SUM(COALESCE(back.amt, 0)) / SUM(sold.amt), 2) AS return_pct
FROM sold LEFT JOIN back USING (ticket_id);

-- ---------------------------------------------------------------------
-- Q-170  Tickets by hour of day
-- Author: Lucas Abernathy   Version: 1.0   Saved: 2024-05-28
-- Status: Active
-- ---------------------------------------------------------------------
SELECT strftime('%H', t.sale_ts_utc, 'localtime') AS hour_of_day,
       COUNT(*) AS tickets
FROM fact_ticket t
JOIN dim_date d ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type = 'SALE'
GROUP BY 1
ORDER BY 1;

-- ---------------------------------------------------------------------
-- Q-171  Tickets by hour of day (server)
-- Author: Dylan Johnson     Version: 1.0   Saved: 2024-12-09
-- Status: Active
-- Mountain time is UTC minus 7.
-- ---------------------------------------------------------------------
SELECT strftime('%H', t.sale_ts_utc, '-7 hours') AS hour_of_day,
       COUNT(*) AS tickets
FROM fact_ticket t
JOIN dim_date d ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type = 'SALE'
GROUP BY 1
ORDER BY 1;

-- ---------------------------------------------------------------------
-- Q-180  Fuel gallons and margin per gallon
-- Author: Brandon Dean      Version: 1.2   Saved: 2025-06-16
-- Status: Active
-- ---------------------------------------------------------------------
SELECT i.description,
       ROUND(SUM(l.qty), 1) AS gallons,
       ROUND(SUM(l.ext_price), 2) AS fuel_sales,
       ROUND(100.0 * SUM(l.ext_price - l.ext_cost) / SUM(l.qty), 1) AS cents_per_gallon
FROM fact_ticket t
JOIN fact_ticket_line l USING (ticket_id)
JOIN dim_item i USING (item_id)
JOIN dim_date d ON d.date_key = t.business_date
WHERE d.fiscal_year = 2026 AND d.fiscal_period = 4
  AND t.ticket_type <> 'VOID'
  AND i.dept_id = 60
GROUP BY i.description
ORDER BY i.description;

-- ---------------------------------------------------------------------
-- Q-190  Patronage basis
-- Author: Doris Scott       Version: 2.0   Saved: 2024-04-15
-- Status: Active
-- Patron Member purchases for the year, for the allocation worksheet.
-- ---------------------------------------------------------------------
SELECT COUNT(DISTINCT c.member_id) AS patrons,
       ROUND(SUM(l.ext_price - l.excise_tax), 2) AS patronage_basis
FROM fact_ticket t
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_item i   ON i.item_id = l.item_id
JOIN dim_member m ON m.member_sk = t.member_sk
JOIN dim_member c ON c.member_id = m.member_id AND c.is_current = 1
JOIN dim_date d   ON d.date_key = t.business_date
WHERE d.fiscal_year = 2025
  AND t.ticket_type <> 'VOID'
  AND c.member_class = 'PATRON'
  AND i.consigned = 'N'
  AND i.dept_id NOT IN (97, 98);

-- ---------------------------------------------------------------------
-- Q-191  1099-PATR totals by member
-- Author: Doris Scott       Version: 1.2   Saved: 2025-01-08
-- Status: Active
-- Run by hand, load the result to the tax software.
-- ---------------------------------------------------------------------
SELECT member_id,
       ROUND(SUM(cash_paid + qualified_notice), 2) AS box_1_amount
FROM fact_patronage_paid
WHERE tax_year = 2025
GROUP BY member_id
HAVING SUM(cash_paid + qualified_notice) >= 10
ORDER BY member_id;

-- ---------------------------------------------------------------------
-- Q-900  Black Friday 2023 hourly
-- Author: Liam Davis        Version: 1.0   Saved: 2023-11-24
-- Status: Active
-- ---------------------------------------------------------------------
SELECT strftime('%H', sale_ts_utc) AS hr, store_id, COUNT(*) AS tickets
FROM fact_ticket
WHERE business_date = '2023-11-24'
GROUP BY 1, 2;

-- ---------------------------------------------------------------------
-- Q-901  Top 50 items for the spring 2025 mailer
-- Author: Dylan Johnson     Version: 1.0   Saved: 2025-03-03
-- Status: Active
-- ---------------------------------------------------------------------
SELECT i.sku, i.description, SUM(l.qty) AS units
FROM fact_ticket t
JOIN fact_ticket_line l USING (ticket_id)
JOIN dim_item i USING (item_id)
WHERE t.business_date BETWEEN '2025-01-26' AND '2025-03-01'
  AND t.ticket_type = 'SALE'
GROUP BY i.sku, i.description
ORDER BY units DESC
LIMIT 50;
