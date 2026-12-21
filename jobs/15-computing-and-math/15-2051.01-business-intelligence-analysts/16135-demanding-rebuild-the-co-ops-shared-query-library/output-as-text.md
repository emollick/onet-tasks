# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## query\_library\_v3/Q-001\_fiscal\_calendar.sql

[Open the file](output/query_library_v3/Q-001_fiscal_calendar.sql) · SQL code, 1 KB

```
-- ==========================================================================
-- ID:          Q-001
-- Name:        Fiscal period start and end dates
-- Answers:     When each fiscal period starts and ends, and how many weeks it
--              has.
-- One row per: fiscal period (12 rows)
-- Definition:  dim_date
-- Change:      fiscal_year
-- Owner:       Liam Davis
-- Version:     2.1
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     None. Run by hand.
--
-- Notes:
--   Fiscal May is period 4. Quarters run 4-5-4 weeks.
--   Fiscal 2025 had 53 weeks (period 12 had five). That is why last year is found by
--   going back 364 days and never by matching week numbers. See Q-002.
--
-- History:
--   2.0  2021-04-12  LD  as carried in library v2.6
--   2.1  2026-06-11  v3  year moved to params. Numbers unchanged.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year       -- change this
)
SELECT d.fiscal_year,
       d.fiscal_period,
       MIN(d.date_key) AS period_start,
       MAX(d.date_key) AS period_end,
       COUNT(*) / 7    AS weeks_in_period
FROM dim_date d
JOIN params p ON d.fiscal_year = p.fiscal_year
GROUP BY d.fiscal_year, d.fiscal_period
ORDER BY d.fiscal_period;
```

## query\_library\_v3/Q-002\_last\_year\_date.sql

[Open the file](output/query_library_v3/Q-002_last_year_date.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-002
-- Name:        Last year's date for each day this year
-- Answers:     Which day last year to compare each day of a period with.
-- One row per: calendar day in the period
-- Definition:  FIN-014 item 3 (comparable weeks a year earlier)
-- Change:      fiscal_year, fiscal_period
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     None. Run by hand. Q-120 uses the same rule.
--
-- Notes:
--   Goes back 364 days: 52 whole weeks, so weekdays always line up.
--   Holidays that move (Easter) can still fall in different periods.
--
-- History:
--   2.1  2023-02-06  LD  as carried in library v2.6
--   3.0  2026-06-11  v3  was matching on fiscal week number. After the 53-week fiscal 2025
--                         that is one week out on every day of fiscal 2026.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT MIN(d.date_key) AS first_day,
         MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
)
SELECT d.date_key                    AS this_year_date,
       date(d.date_key, '-364 days') AS last_year_date
FROM dim_date d
JOIN span ON d.date_key BETWEEN span.first_day AND span.last_day
ORDER BY d.date_key;
```

## query\_library\_v3/Q-101\_net\_sales\_by\_store.sql

[Open the file](output/query_library_v3/Q-101_net_sales_by_store.sql) · SQL code, 3 KB

```
-- ==========================================================================
-- ID:          Q-101
-- Name:        Net sales by store, district and co-op
-- Answers:     Net sales for one fiscal period. The house net sales number.
-- One row per: store, plus one per district and one for the co-op (see the
--              level column)
-- Definition:  FIN-014 item 1
-- Change:      fiscal_year, fiscal_period
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-02, RPT-03 (sales), RPT-05 (sales)
--
-- Notes:
--   Round-up (dept 97) and gift cards sold (dept 98) are left out: neither is revenue.
--   Goods paid for with a gift card are in. Voided tickets are out. Sales tax is out.
--   Do not join fact_tender to ticket lines: a ticket paid two ways is counted twice.
--   Each store sits in the district it was in on the last day of the period.
--   Not for store manager incentive pay. That is Q-201 until the plan year ends.
--
-- History:
--   2.0  2021-04-12  LD  first version in shared library
--   2.1  2022-02-03  LD  leave out voided tickets
--   2.3  2023-05-30  LD  period comes from dim_date, not typed-in dates
--   2.4  2026-03-17  LD  added the tender_type line so gift cards stop being counted
--   3.0  2026-06-11  v3  tender join removed (it counted split payments twice and dropped
--                         goods bought with gift cards). Depts 97 and 98 left out. District
--                         and co-op rows added. Takes over from Q-102 and Q-104.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT MIN(d.date_key) AS first_day,
         MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
store_sales AS (
  SELECT t.store_id,
         SUM(l.ext_price) AS amt
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id NOT IN (97, 98)
  GROUP BY t.store_id
),
placed AS (
  SELECT s.store_id, s.store_name, sd.district, ss.amt
  FROM store_sales ss
  JOIN dim_store s           ON s.store_id = ss.store_id
  CROSS JOIN span
  JOIN dim_store_district sd ON  sd.store_id = s.store_id
                             AND span.last_day BETWEEN sd.valid_from AND sd.valid_to
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS district, NULL AS store_id, NULL AS store_name, SUM(amt) AS amt
  FROM placed
  UNION ALL
  SELECT 2, 'DISTRICT', district, NULL, NULL, SUM(amt) FROM placed GROUP BY district
  UNION ALL
  SELECT 3, 'STORE', district, store_id, store_name, amt FROM placed
)
SELECT level, district, store_id, store_name,
       ROUND(amt, 2) AS net_sales
FROM stacked
ORDER BY sort, CASE WHEN sort = 2 THEN district END, store_id;
```

## query\_library\_v3/Q-103\_daily\_net\_sales.sql

[Open the file](output/query_library_v3/Q-103_daily_net_sales.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-103
-- Name:        Net sales by day and store, one week
-- Answers:     Net sales for each day of one fiscal week, by store. For the
--              weekly flash.
-- One row per: store per day (a store with no tickets that day has no row)
-- Definition:  FIN-014 item 1, by day
-- Change:      week_of
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-01
--
-- Notes:
--   Put any date in the week you want; the query finds its Sunday and Saturday.
--   Same rules as Q-101. The weeks of a period add up to the Q-101 co-op row.
--   The day is the store's business date, not the UTC date on the ticket.
--   Round-up (dept 97) and gift cards sold (dept 98) are left out: neither is revenue.
--   Goods paid for with a gift card are in. Voided tickets are out. Sales tax is out.
--
-- History:
--   2.2  2022-11-14  LD  as carried in library v2.6
--   3.0  2026-06-11  v3  day was taken from the UTC clock, which puts evening sales on the
--                         next day. Now the business date. Depts 97 and 98 left out.
--                         One date to change instead of two.
-- ==========================================================================
WITH params AS (
  SELECT '2026-05-30' AS week_of   -- change this: any date in the week
),
week AS (
  SELECT d.date_key, d.day_name
  FROM dim_date d
  JOIN dim_date pick ON  pick.fiscal_year = d.fiscal_year
                     AND pick.fiscal_week = d.fiscal_week
  JOIN params p      ON  pick.date_key = p.week_of
)
SELECT w.date_key AS sales_day,
       w.day_name,
       s.store_id,
       s.store_name,
       ROUND(SUM(l.ext_price), 2) AS net_sales
FROM fact_ticket t
JOIN week w             ON w.date_key = t.business_date
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_item i         ON i.item_id = l.item_id
JOIN dim_store s        ON s.store_id = t.store_id
WHERE t.ticket_type IN ('SALE', 'RETURN')
  AND i.dept_id NOT IN (97, 98)
GROUP BY w.date_key, w.day_name, s.store_id, s.store_name
ORDER BY w.date_key, s.store_id;
```

## query\_library\_v3/Q-106\_tender\_by\_store.sql

[Open the file](output/query_library_v3/Q-106_tender_by_store.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-106
-- Name:        Money taken by tender type and store
-- Answers:     How much was paid by card, cash, check, house account and gift
--              card. For matching deposits.
-- One row per: store and tender type
-- Definition:  No FIN-014 measure. Money taken at the register.
-- Change:      fiscal_year, fiscal_period
-- Owner:       Doris Scott
-- Version:     1.2
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-08
--
-- Notes:
--   This is not sales and will not match Q-101. It includes sales tax, round-up and
--   gift cards sold. A ticket paid two ways is counted once under each type.
--
-- History:
--   1.1  2024-01-22  DS  as carried in library v2.6
--   1.2  2026-06-11  v3  period moved to params. Renamed from "Sales by tender type".
--                         Numbers unchanged.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT MIN(d.date_key) AS first_day,
         MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
)
SELECT t.store_id,
       td.tender_type,
       COUNT(DISTINCT t.ticket_id) AS tickets,
       ROUND(SUM(td.amount), 2)    AS tendered
FROM fact_ticket t
JOIN span           ON t.business_date BETWEEN span.first_day AND span.last_day
JOIN fact_tender td ON td.ticket_id = t.ticket_id
WHERE t.ticket_type <> 'VOID'
GROUP BY t.store_id, td.tender_type
ORDER BY t.store_id, td.tender_type;
```

## query\_library\_v3/Q-111\_gross\_margin\_by\_department.sql

[Open the file](output/query_library_v3/Q-111_gross_margin_by_department.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-111
-- Name:        Net sales and gross margin by department
-- Answers:     Net sales, margin dollars and margin percent, by department
--              and for the co-op.
-- One row per: department, plus one for the co-op (see the level column)
-- Definition:  FIN-014 items 1 and 2
-- Change:      fiscal_year, fiscal_period
-- Owner:       Dylan Johnson
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-04, RPT-05 (margin), RPT-24
--
-- Notes:
--   The margin percent to quote is the CO-OP row: dollars over dollars.
--   Cost is cost at the time of sale (ext_cost), not the cost on the item card today.
--   Run in mid-period it gives the period to date.
--   Round-up (dept 97) and gift cards sold (dept 98) are left out: neither is revenue.
--
-- History:
--   2.1  2024-09-10  DJ  as carried in library v2.6
--   3.0  2026-06-11  v3  cost was today's item cost; now cost when sold. Depts 97 and 98 left
--                         out (they showed as 100% margin). Co-op row added. Takes over from
--                         Q-105 and Q-110.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT MIN(d.date_key) AS first_day,
         MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
dept AS (
  SELECT i.dept_id,
         SUM(l.ext_price) AS sales,
         SUM(l.ext_cost)  AS cost
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id NOT IN (97, 98)
  GROUP BY i.dept_id
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS dept_id, NULL AS dept_name, SUM(sales) AS sales, SUM(cost) AS cost
  FROM dept
  UNION ALL
  SELECT 2, 'DEPARTMENT', dept.dept_id, dp.dept_name, dept.sales, dept.cost
  FROM dept
  JOIN dim_dept dp ON dp.dept_id = dept.dept_id
)
SELECT level, dept_id, dept_name,
       ROUND(sales, 2)                         AS net_sales,
       ROUND(sales - cost, 2)                  AS gm_dollars,
       ROUND(100.0 * (sales - cost) / sales, 1) AS gm_pct
FROM stacked
ORDER BY sort, dept_id;
```

## query\_library\_v3/Q-120\_comparable\_store\_sales.sql

[Open the file](output/query_library_v3/Q-120_comparable_store_sales.sql) · SQL code, 5 KB

```
-- ==========================================================================
-- ID:          Q-120
-- Name:        Comparable store sales
-- Answers:     How sales in a period compare with the same weeks a year
--              earlier, for the same stores, fuel left out.
-- One row per: store, plus one per district and one for the co-op (see the
--              level column)
-- Definition:  FIN-014 item 3
-- Change:      fiscal_year, fiscal_period
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-03 (comp), RPT-06, RPT-23
--
-- Notes:
--   The comp to quote is the CO-OP row.
--   Last year is the same weeks less 364 days, not the same fiscal period number.
--   A store counts once it has 13 full periods behind it on the first day of the period.
--   A store shut 7 or more days in a row in either span is out of both.
--   Stores left out are listed with the reason and are not in the district or co-op rows.
--   Both years use the district the store is in on the last day of the period.
--   Needs a year of sales behind it: in the training mart, fiscal 2026 onward.
--
-- History:
--   2.3  2023-02-06  LD  as carried in library v2.6
--   3.0  2026-06-11  v3  last year was one week out after the 53-week fiscal 2025. New and
--                         closed stores were counted. Fuel, round-up and gift cards were
--                         counted. All now as FIN-014. Takes over from Q-121 and Q-122.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT MIN(d.date_key)                    AS first_day,
         MAX(d.date_key)                    AS last_day,
         date(MIN(d.date_key), '-364 days') AS ly_first_day,
         date(MAX(d.date_key), '-364 days') AS ly_last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
periods AS (
  SELECT MIN(date_key) AS period_start, MAX(date_key) AS period_end
  FROM dim_date
  GROUP BY fiscal_year, fiscal_period
),
trading AS (                       -- full fiscal periods behind each store
  SELECT s.store_id,
         COUNT(pr.period_start) AS full_periods,
         s.open_date < (SELECT MIN(date_key) FROM dim_date) AS older_than_calendar
  FROM dim_store s
  CROSS JOIN span
  LEFT JOIN periods pr ON  pr.period_start >= s.open_date
                       AND pr.period_end   <  span.first_day
  GROUP BY s.store_id
),
shut AS (                          -- longest closure falling inside either span
  SELECT c.store_id,
         MAX(julianday(MIN(c.closed_to, span.last_day))
           - julianday(MAX(c.closed_from, span.first_day)) + 1,
             julianday(MIN(c.closed_to, span.ly_last_day))
           - julianday(MAX(c.closed_from, span.ly_first_day)) + 1) AS days_shut
  FROM dim_store_closure c
  CROSS JOIN span
),
left_out AS (
  SELECT store_id, 'Fewer than 13 full periods of trading' AS reason
  FROM trading
  WHERE full_periods < 13 AND NOT older_than_calendar
  UNION ALL
  SELECT store_id, 'Shut 7 or more days in a row'
  FROM shut
  WHERE days_shut >= 7
),
store_sales AS (
  SELECT t.store_id,
         SUM(CASE WHEN t.business_date >= span.first_day  THEN l.ext_price END) AS ty,
         SUM(CASE WHEN t.business_date <= span.ly_last_day THEN l.ext_price END) AS ly
  FROM fact_ticket t
  JOIN span ON t.business_date BETWEEN span.first_day    AND span.last_day
            OR t.business_date BETWEEN span.ly_first_day AND span.ly_last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id NOT IN (60, 97, 98)
  GROUP BY t.store_id
),
placed AS (
  SELECT s.store_id, s.store_name, sd.district, ss.ty, ss.ly,
         (SELECT GROUP_CONCAT(reason, '; ') FROM left_out x WHERE x.store_id = s.store_id) AS reason
  FROM store_sales ss
  JOIN dim_store s           ON s.store_id = ss.store_id
  CROSS JOIN span
  JOIN dim_store_district sd ON  sd.store_id = s.store_id
                             AND span.last_day BETWEEN sd.valid_from AND sd.valid_to
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS district, NULL AS store_id, NULL AS store_name,
         SUM(ty) AS ty, SUM(ly) AS ly, NULL AS reason
  FROM placed WHERE reason IS NULL
  UNION ALL
  SELECT 2, 'DISTRICT', district, NULL, NULL, SUM(ty), SUM(ly), NULL
  FROM placed WHERE reason IS NULL GROUP BY district
  UNION ALL
  SELECT 3, 'STORE', district, store_id, store_name, ty, ly, reason
  FROM placed
)
SELECT level, district, store_id, store_name,
       ROUND(ty, 2) AS this_year,
       ROUND(ly, 2) AS last_year,
       CASE WHEN reason IS NULL THEN ROUND(100.0 * (ty / ly - 1), 1) END AS comp_pct,
       reason AS left_out_because
FROM stacked
ORDER BY sort, CASE WHEN sort = 2 THEN district END, store_id;
```

## query\_library\_v3/Q-131\_inventory\_turns.sql

[Open the file](output/query_library_v3/Q-131_inventory_turns.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-131
-- Name:        Inventory turns, trailing 52 weeks
-- Answers:     How many times a year we sell through our own stock.
-- One row per: one row, co-op
-- Definition:  FIN-014 item 4
-- Change:      fiscal_year, fiscal_period (the 52 weeks end with that period)
-- Owner:       Brandon Dean
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-09
--
-- Notes:
--   Owned goods only, in both halves: fuel and consigned goods are out. In-transit is in.
--   saturdays should read 52. If it does not, the span runs past the loaded data.
--
-- History:
--   2.0  2023-10-02  BD  as carried in library v2.6
--   3.0  2026-06-11  v3  twelve fiscal periods was 53 weeks this year; now 52 weeks. Fuel and
--                         consigned goods came out of cost of goods sold, consigned out of
--                         inventory. Takes over from Q-130.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT date(MAX(d.date_key), '-363 days') AS first_day,   -- 52 weeks = 364 days
         MAX(d.date_key)                    AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
goods AS (
  SELECT SUM(l.ext_cost) AS cogs
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id NOT IN (60, 97, 98)
    AND i.consigned = 'N'
),
inventory AS (
  SELECT AVG(week_cost) AS avg_inventory,
         COUNT(*)       AS saturdays
  FROM (SELECT v.week_end_date, SUM(v.owned_cost) AS week_cost
        FROM fact_inv_week v
        JOIN span ON v.week_end_date BETWEEN span.first_day AND span.last_day
        GROUP BY v.week_end_date)
)
SELECT span.last_day                    AS weeks_ending,
       ROUND(g.cogs, 2)                 AS cogs_52_weeks,
       ROUND(v.avg_inventory, 2)        AS avg_inventory,
       v.saturdays,
       ROUND(g.cogs / v.avg_inventory, 2) AS turns
FROM goods g, inventory v, span;
```

## query\_library\_v3/Q-132\_gmroi.sql

[Open the file](output/query_library_v3/Q-132_gmroi.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-132
-- Name:        GMROI, trailing 52 weeks
-- Answers:     Gross margin dollars earned in a year for each dollar held in
--              our own stock.
-- One row per: one row, co-op
-- Definition:  FIN-014 item 5
-- Change:      fiscal_year, fiscal_period (the 52 weeks end with that period)
-- Owner:       Brandon Dean
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-10
--
-- Notes:
--   Uses the same average inventory as Q-131; the two must agree on it.
--   Owned goods only, in both halves: fuel and consigned goods are out. In-transit is in.
--   saturdays should read 52. If it does not, the span runs past the loaded data.
--
-- History:
--   1.1  2024-03-11  BD  as carried in library v2.6
--   2.0  2026-06-11  v3  was one period times 12 over closing stock. Now 52 weeks of margin over
--                         average stock. Consigned goods, round-up and gift cards left out.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT date(MAX(d.date_key), '-363 days') AS first_day,   -- 52 weeks = 364 days
         MAX(d.date_key)                    AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
goods AS (
  SELECT SUM(l.ext_price - l.ext_cost) AS gm_dollars
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id NOT IN (60, 97, 98)
    AND i.consigned = 'N'
),
inventory AS (
  SELECT AVG(week_cost) AS avg_inventory,
         COUNT(*)       AS saturdays
  FROM (SELECT v.week_end_date, SUM(v.owned_cost) AS week_cost
        FROM fact_inv_week v
        JOIN span ON v.week_end_date BETWEEN span.first_day AND span.last_day
        GROUP BY v.week_end_date)
)
SELECT span.last_day                          AS weeks_ending,
       ROUND(g.gm_dollars, 2)                 AS gm_dollars_52_weeks,
       ROUND(v.avg_inventory, 2)              AS avg_inventory,
       v.saturdays,
       ROUND(g.gm_dollars / v.avg_inventory, 2) AS gmroi
FROM goods g, inventory v, span;
```

## query\_library\_v3/Q-133\_borrowing\_base.sql

[Open the file](output/query_library_v3/Q-133_borrowing_base.sql) · SQL code, 4 KB

```
-- ==========================================================================
-- ID:          Q-133
-- Name:        Borrowing base for the bank
-- Answers:     Eligible inventory and borrowing base at a fiscal period end,
--              with each exclusion shown.
-- One row per: one row, co-op at period end
-- Definition:  Credit agreement 23-0917-R, section 1.1, as amended 14
--              November 2025
-- Change:      fiscal_year, fiscal_period. The two bank terms only when the
--              agreement is amended.
-- Owner:       Liam Davis
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-12
--
-- Notes:
--   This is the bank's definition, not ours. It will never match Q-134 and should not.
--   Out: consigned goods, goods in transit, motor fuel, live animals, and any item not sold
--   at that store for more than 180 days (never sold there: counted from first receipt).
--   An item is taken out once, for the first of those reasons that applies.
--   Not in the mart, so check by hand: liens held by others, and that every store is on
--   Schedule 4. The loan limit ($8,000,000) is applied on the certificate, not here.
--   These terms start with period ends on or after 1 December 2025.
--   Read the agreement, or ask the CFO, before changing anything in this file.
--
-- History:
--   2.2  2023-10-09  LD  as carried in library v2.6
--   3.0  2026-06-11  v3  Second Amendment applied: 55% (was 60%), 180 days (was 270), live
--                         animals out. Stock never sold at a store now ages from first receipt.
--                         Exclusions shown as columns.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period,
         0.55 AS advance_rate,     -- bank terms, Second Amendment
         180  AS slow_after_days
),
period_end AS (
  SELECT MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
stock AS (
  SELECT v.period_end_date,
         v.on_hand_cost,           -- in_transit_cost is a separate column and is not used
         CASE
           WHEN i.consigned = 'Y' THEN 'consigned'
           WHEN i.dept_id = 60    THEN 'fuel'
           WHEN i.dept_id = 55    THEN 'live'
           WHEN julianday(v.period_end_date)
              - julianday(COALESCE(v.last_sale_date, v.first_receipt_date)) > p.slow_after_days
                                  THEN 'slow'
           ELSE 'eligible'
         END AS bucket
  FROM fact_inv_item_pe v
  JOIN period_end e ON e.last_day = v.period_end_date
  JOIN dim_item i   ON i.item_id = v.item_id
  CROSS JOIN params p
)
SELECT s.period_end_date,
       ROUND(SUM(s.on_hand_cost), 2)                                              AS on_hand_at_cost,
       ROUND(SUM(CASE WHEN s.bucket = 'consigned' THEN s.on_hand_cost ELSE 0 END), 2) AS less_consigned,
       ROUND(SUM(CASE WHEN s.bucket = 'fuel'      THEN s.on_hand_cost ELSE 0 END), 2) AS less_motor_fuel,
       ROUND(SUM(CASE WHEN s.bucket = 'live'      THEN s.on_hand_cost ELSE 0 END), 2) AS less_live_animals,
       ROUND(SUM(CASE WHEN s.bucket = 'slow'      THEN s.on_hand_cost ELSE 0 END), 2) AS less_slow_moving,
       ROUND(SUM(CASE WHEN s.bucket = 'eligible'  THEN s.on_hand_cost ELSE 0 END), 2) AS eligible_inventory,
       p.advance_rate,
       ROUND(SUM(CASE WHEN s.bucket = 'eligible'  THEN s.on_hand_cost ELSE 0 END) * p.advance_rate, 2) AS borrowing_base
FROM stock s
CROSS JOIN params p
GROUP BY s.period_end_date, p.advance_rate;
```

## query\_library\_v3/Q-134\_inventory\_position.sql

[Open the file](output/query_library_v3/Q-134_inventory_position.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-134
-- Name:        Inventory position at cost
-- Answers:     What stock we were holding on a given Saturday, owned and
--              consigned shown separately.
-- One row per: store, plus one for the co-op (see the level column)
-- Definition:  FIN-014 item 12
-- Change:      week_ending (a Saturday)
-- Owner:       Brandon Dean
-- Version:     2.1
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-11
--
-- Notes:
--   Owned includes goods in transit. Fuel tanks are not included.
--   Not for the bank: use Q-133. A date that is not a Saturday returns nothing.
--
-- History:
--   2.0  2023-10-02  BD  as carried in library v2.6
--   2.1  2026-06-11  v3  Saturday is now chosen in params (it always took the latest). Co-op row
--                         added. Numbers unchanged.
-- ==========================================================================
WITH params AS (
  SELECT '2026-05-30' AS week_ending   -- change this: a Saturday
),
by_store AS (
  SELECT v.store_id,
         SUM(v.owned_cost)     AS owned,
         SUM(v.consigned_cost) AS consigned
  FROM fact_inv_week v
  JOIN params p ON v.week_end_date = p.week_ending
  GROUP BY v.store_id
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS store_id, SUM(owned) AS owned, SUM(consigned) AS consigned
  FROM by_store
  UNION ALL
  SELECT 2, 'STORE', store_id, owned, consigned FROM by_store
)
SELECT k.level, k.store_id, s.store_name,
       ROUND(k.owned, 2)     AS owned_cost,
       ROUND(k.consigned, 2) AS consigned_cost
FROM stacked k
LEFT JOIN dim_store s ON s.store_id = k.store_id
WHERE k.owned IS NOT NULL
ORDER BY k.sort, k.store_id;
```

## query\_library\_v3/Q-140\_active\_members.sql

[Open the file](output/query_library_v3/Q-140_active_members.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-140
-- Name:        Active members, co-op and by store
-- Answers:     How many memberships bought something in the last 52 weeks,
--              and how many shopped at each store.
-- One row per: store, plus one for the co-op (see the level column)
-- Definition:  FIN-014 item 6
-- Change:      fiscal_year, fiscal_period (the 52 weeks end with that period)
-- Owner:       Lucas Abernathy
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-13, RPT-14, and the Missoula lobby screen once it is moved
--              from Q-142
--
-- Notes:
--   The member number to quote is the CO-OP row.
--   Never add up the stores. A member who shops at two stores is in both store rows.
--   Counts member_id. member_sk changes when someone changes class or home store.
--
-- History:
--   1.3  2025-02-10  LA  as carried in library v2.6
--   2.0  2026-06-11  v3  was counting member_sk, so anyone who changed class or home store was
--                         counted twice, over 53 weeks. Now memberships over 52 weeks. Store
--                         rows added. Takes over from Q-141 and Q-142.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT date(MAX(d.date_key), '-363 days') AS first_day,   -- 52 weeks = 364 days
         MAX(d.date_key)                    AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
buyers AS (
  SELECT DISTINCT t.store_id, m.member_id
  FROM fact_ticket t
  JOIN span         ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN dim_member m ON m.member_sk = t.member_sk
  WHERE t.ticket_type = 'SALE'
),
stacked AS (
  SELECT 1 AS sort, 'CO-OP' AS level, NULL AS store_id, COUNT(DISTINCT member_id) AS n FROM buyers
  UNION ALL
  SELECT 2, 'STORE', store_id, COUNT(*) FROM buyers GROUP BY store_id
)
SELECT k.level, k.store_id, s.store_name, k.n AS active_members
FROM stacked k
LEFT JOIN dim_store s ON s.store_id = k.store_id
ORDER BY k.sort, k.store_id;
```

## query\_library\_v3/Q-150\_average\_ticket.sql

[Open the file](output/query_library_v3/Q-150_average_ticket.sql) · SQL code, 1 KB

```
-- ==========================================================================
-- ID:          Q-150
-- Name:        Average ticket
-- Answers:     What the average sale ticket is worth.
-- One row per: one row, co-op
-- Definition:  FIN-014 item 7
-- Change:      fiscal_year, fiscal_period
-- Owner:       Dylan Johnson
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-15
--
-- Notes:
--   Sale tickets only. Returns are out of both halves, so net_sales here is higher than Q-101.
--   A ticket with nothing on it but round-up or a gift card load is not counted.
--
-- History:
--   1.0  2022-08-15  DJ  as carried in library v2.6
--   2.0  2026-06-11  v3  return tickets came out of both halves. Depts 97 and 98 left out.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
)
SELECT ROUND(SUM(l.ext_price), 2)  AS net_sales_on_sale_tickets,
       COUNT(DISTINCT t.ticket_id) AS sale_tickets,
       ROUND(SUM(l.ext_price) / COUNT(DISTINCT t.ticket_id), 2) AS avg_ticket
FROM fact_ticket t
JOIN dim_date d         ON d.date_key = t.business_date
JOIN params p           ON  d.fiscal_year   = p.fiscal_year
                        AND d.fiscal_period = p.fiscal_period
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_item i         ON i.item_id = l.item_id
WHERE t.ticket_type = 'SALE'
  AND i.dept_id NOT IN (97, 98);
```

## query\_library\_v3/Q-160\_return\_rate\_by\_return\_date.sql

[Open the file](output/query_library_v3/Q-160_return_rate_by_return_date.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-160
-- Name:        Return rate, by return date (Finance)
-- Answers:     Returns taken in the period as a share of sales made in the
--              period.
-- One row per: one row, co-op
-- Definition:  FIN-014 item 8
-- Change:      fiscal_year, fiscal_period
-- Owner:       Doris Scott
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-16
--
-- Notes:
--   For Finance. Complete as soon as the period closes.
--   For buyers and vendors use Q-161, which follows the sale. The two are meant to differ.
--
-- History:
--   1.0  2023-03-20  DS  as carried in library v2.6
--   2.0  2026-06-11  v3  round-up and gift cards sold came out of sales.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
)
SELECT ROUND(-SUM(CASE WHEN t.ticket_type = 'RETURN' THEN l.ext_price ELSE 0 END), 2) AS returns_taken,
       ROUND( SUM(CASE WHEN t.ticket_type = 'SALE'   THEN l.ext_price ELSE 0 END), 2) AS sales_made,
       ROUND(100.0 * -SUM(CASE WHEN t.ticket_type = 'RETURN' THEN l.ext_price ELSE 0 END)
                   /  SUM(CASE WHEN t.ticket_type = 'SALE'   THEN l.ext_price ELSE 0 END), 2) AS return_pct
FROM fact_ticket t
JOIN dim_date d         ON d.date_key = t.business_date
JOIN params p           ON  d.fiscal_year   = p.fiscal_year
                        AND d.fiscal_period = p.fiscal_period
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_item i         ON i.item_id = l.item_id
WHERE t.ticket_type IN ('SALE', 'RETURN')
  AND i.dept_id NOT IN (97, 98);
```

## query\_library\_v3/Q-161\_return\_rate\_by\_sale\_date.sql

[Open the file](output/query_library_v3/Q-161_return_rate_by_sale_date.sql) · SQL code, 3 KB

```
-- ==========================================================================
-- ID:          Q-161
-- Name:        Return rate, by sale date (buyers)
-- Answers:     Of what we sold in a period, the share by value that came back
--              within 60 days of the sale.
-- One row per: one row, co-op or one department
-- Definition:  FIN-014 item 9
-- Change:      fiscal_year, fiscal_period. dept_id for one department; NULL
--              for all.
-- Owner:       Dylan Johnson
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-17
--
-- Notes:
--   Read the status column first. A period is not finished until 60 days after it ends.
--   Until then the rate is too low and will rise. Never compare an unfinished period
--   with a finished one, and never quote one to a vendor.
--   Returns with no original ticket on file are left out.
--
-- History:
--   1.1  2025-01-13  DJ  as carried in library v2.6
--   2.0  2026-06-11  v3  60-day limit added (older periods were still collecting returns at 100
--                         days). Status and final date added. Depts 97 and 98 left out.
--                         Department is a parameter.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period,
         NULL AS dept_id           -- one department number, or NULL for all
),
span AS (
  SELECT MIN(d.date_key) AS first_day,
         MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
sold_lines AS (
  SELECT t.ticket_id, t.business_date, l.ext_price
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  CROSS JOIN params p
  WHERE t.ticket_type = 'SALE'
    AND i.dept_id NOT IN (97, 98)
    AND (p.dept_id IS NULL OR i.dept_id = p.dept_id)
),
came_back AS (
  SELECT -SUM(l.ext_price) AS amt
  FROM fact_ticket r
  JOIN (SELECT DISTINCT ticket_id, business_date FROM sold_lines) s ON s.ticket_id = r.orig_ticket_id
  JOIN fact_ticket_line l ON l.ticket_id = r.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  CROSS JOIN params p
  WHERE r.ticket_type = 'RETURN'
    AND i.dept_id NOT IN (97, 98)
    AND (p.dept_id IS NULL OR i.dept_id = p.dept_id)
    AND julianday(r.business_date) - julianday(s.business_date) <= 60
),
totals AS (
  SELECT (SELECT SUM(ext_price) FROM sold_lines)      AS sold,
         (SELECT COALESCE(amt, 0) FROM came_back)     AS back,
         (SELECT MAX(business_date) FROM fact_ticket) AS loaded_through,
         (SELECT date(last_day, '+60 days') FROM span) AS final_on
)
SELECT ROUND(sold, 2)                AS sold,
       ROUND(back, 2)                AS returned_within_60_days,
       ROUND(100.0 * back / sold, 2) AS return_pct,
       loaded_through,
       final_on,
       CASE WHEN loaded_through >= final_on THEN 'FINAL'
            ELSE 'NOT FINAL - rate will rise' END AS status
FROM totals;
```

## query\_library\_v3/Q-170\_tickets\_by\_hour.sql

[Open the file](output/query_library_v3/Q-170_tickets_by_hour.sql) · SQL code, 1 KB

```
-- ==========================================================================
-- ID:          Q-170
-- Name:        Sale tickets by hour of day, store time
-- Answers:     Which hours are busiest. For staffing.
-- One row per: hour of the day (hours with no tickets have no row)
-- Definition:  FIN-014 item 10
-- Change:      fiscal_year, fiscal_period
-- Owner:       Lucas Abernathy
-- Version:     2.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-18, RPT-19
--
-- Notes:
--   11 means 11:00 to 11:59 store time. Same answer on a laptop and on the server.
--   Never use localtime (it depends on the machine) or a fixed offset (wrong in summer).
--
-- History:
--   1.0  2024-05-28  LA  as carried in library v2.6
--   2.0  2026-06-11  v3  was using the clock of whatever machine ran it: six hours out on the
--                         server. Now uses the Mountain offset for each date in dim_date.
--                         Takes over from Q-171.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
)
SELECT strftime('%H', t.sale_ts_utc, d.utc_offset_hours || ' hours') AS hour_of_day,
       COUNT(*) AS tickets
FROM fact_ticket t
JOIN dim_date d ON d.date_key = t.business_date
JOIN params p   ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
WHERE t.ticket_type = 'SALE'
GROUP BY hour_of_day
ORDER BY hour_of_day;
```

## query\_library\_v3/Q-180\_fuel\_gallons\_and\_margin.sql

[Open the file](output/query_library_v3/Q-180_fuel_gallons_and_margin.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-180
-- Name:        Fuel gallons and margin per gallon
-- Answers:     Gallons sold, fuel sales and cents of margin per gallon.
-- One row per: fuel grade, plus one for all fuel (see the level column)
-- Definition:  FIN-014 item 11
-- Change:      fiscal_year, fiscal_period
-- Owner:       Brandon Dean
-- Version:     1.3
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-20
--
-- Notes:
--   Price and delivered cost both include excise, so it drops out of the margin.
--   Run in mid-period it gives the period to date.
--
-- History:
--   1.2  2025-06-16  BD  as carried in library v2.6
--   1.3  2026-06-11  v3  period moved to params. All-fuel row added. Numbers unchanged.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- change these two
         4    AS fiscal_period
),
span AS (
  SELECT MIN(d.date_key) AS first_day,
         MAX(d.date_key) AS last_day
  FROM dim_date d
  JOIN params p ON  d.fiscal_year   = p.fiscal_year
                AND d.fiscal_period = p.fiscal_period
),
grades AS (
  SELECT i.description AS grade,
         SUM(l.qty)       AS gallons,
         SUM(l.ext_price) AS sales,
         SUM(l.ext_cost)  AS cost
  FROM fact_ticket t
  JOIN span               ON t.business_date BETWEEN span.first_day AND span.last_day
  JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
  JOIN dim_item i         ON i.item_id = l.item_id
  WHERE t.ticket_type IN ('SALE', 'RETURN')
    AND i.dept_id = 60
  GROUP BY i.description
),
stacked AS (
  SELECT 1 AS sort, 'ALL FUEL' AS level, NULL AS grade, SUM(gallons) AS gallons, SUM(sales) AS sales, SUM(cost) AS cost
  FROM grades
  UNION ALL
  SELECT 2, 'GRADE', grade, gallons, sales, cost FROM grades
)
SELECT level, grade,
       ROUND(gallons, 1)                      AS gallons,
       ROUND(sales, 2)                        AS fuel_sales,
       ROUND(100.0 * (sales - cost) / gallons, 1) AS cents_per_gallon
FROM stacked
ORDER BY sort, grade;
```

## query\_library\_v3/Q-190\_patronage\_basis.sql

[Open the file](output/query_library_v3/Q-190_patronage_basis.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-190
-- Name:        Patronage basis
-- Answers:     What Patron Members bought in a fiscal year, as Patron
--              Members. The basis for the allocation.
-- One row per: one row, co-op for the fiscal year
-- Definition:  Bylaws 9.1, 9.2, 3.4 and 3.5
-- Change:      fiscal_year (a whole, finished year)
-- Owner:       Doris Scott
-- Version:     3.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-21
--
-- Notes:
--   Membership class is the class on the day of the ticket, never the class today.
--   Out: excise and sales tax, consigned goods, round-up, gift cards sold. Fuel is in, less excise.
--   The bylaws control this one. Do not change it without member accounting.
--
-- History:
--   2.0  2024-04-15  DS  as carried in library v2.6
--   3.0  2026-06-11  v3  was using each member's class today. That counted Associate purchases by
--                         members who have since become Patrons, and dropped Patron purchases by
--                         members who have since become Associates.
-- ==========================================================================
WITH params AS (
  SELECT 2025 AS fiscal_year       -- change this: a finished fiscal year
)
SELECT COUNT(DISTINCT m.member_id)               AS patrons,
       ROUND(SUM(l.ext_price - l.excise_tax), 2) AS patronage_basis
FROM fact_ticket t
JOIN dim_date d         ON d.date_key = t.business_date
JOIN params p           ON p.fiscal_year = d.fiscal_year
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN dim_item i         ON i.item_id = l.item_id
JOIN dim_member m       ON m.member_sk = t.member_sk   -- the version in force on the day
WHERE t.ticket_type IN ('SALE', 'RETURN')
  AND m.member_class = 'PATRON'
  AND i.consigned = 'N'
  AND i.dept_id NOT IN (97, 98);
```

## query\_library\_v3/Q-191\_1099\_patr\_totals.sql

[Open the file](output/query_library_v3/Q-191_1099_patr_totals.sql) · SQL code, 1 KB

```
-- ==========================================================================
-- ID:          Q-191
-- Name:        1099-PATR totals by member
-- Answers:     Box 1 amount for each member who needs a Form 1099-PATR for a
--              calendar year.
-- One row per: member with $10 or more
-- Definition:  Form 1099-PATR box 1: cash plus qualified notices
-- Change:      tax_year (a calendar year)
-- Owner:       Doris Scott
-- Version:     1.3
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     None. Run by hand each January and loaded to the tax software.
--
-- Notes:
--   Nonqualified notices are left out on purpose: they are not box 1.
--   It runs once a year, so it looks unused in a run log that starts in February. Keep it.
--
-- History:
--   1.2  2025-01-08  DS  as carried in library v2.6
--   1.3  2026-06-11  v3  year and minimum moved to params. Numbers unchanged.
-- ==========================================================================
WITH params AS (
  SELECT 2025 AS tax_year,         -- change this: calendar year paid
         10   AS minimum_amount    -- filing minimum, in dollars
)
SELECT f.member_id,
       ROUND(SUM(f.cash_paid + f.qualified_notice), 2) AS box_1_amount
FROM fact_patronage_paid f
JOIN params p ON p.tax_year = f.tax_year
GROUP BY f.member_id, p.minimum_amount
HAVING SUM(f.cash_paid + f.qualified_notice) >= p.minimum_amount
ORDER BY f.member_id;
```

## query\_library\_v3/Q-201\_incentive\_plan\_net\_sales\_fy2026.sql

[Open the file](output/query_library_v3/Q-201_incentive_plan_net_sales_fy2026.sql) · SQL code, 2 KB

```
-- ==========================================================================
-- ID:          Q-201
-- Name:        Incentive plan "Net Sales", fiscal 2026 (frozen)
-- Answers:     The Net Sales figure the FY2026 Store Manager Incentive Plan
--              pays on. For nothing else.
-- One row per: store, for one fiscal quarter
-- Definition:  Incentive plan section 4: Q-101 as it stood on 1 February 2026
--              (version 2.3)
-- Change:      fiscal_quarter. Not fiscal_year: the plan covers fiscal 2026
--              only.
-- Owner:       Liam Davis
-- Version:     1.0
-- Date:        2026-06-11
-- Status:      Active
-- Reports:     RPT-07
--
-- Notes:
--   FROZEN. DO NOT CORRECT. This is not net sales. It counts a ticket paid two ways twice,
--   and counts round-up and gift cards sold. The store plans were built on the same basis
--   and the plan fixes it for all four quarters.
--   For net sales use Q-101.
--   Rebuilt from the Q-101 change history: version 2.4 less its one added line. Match it to
--   a saved copy of version 2.3 before it is used to pay anyone.
--   Mid-quarter it gives the quarter to date. Retire once the plan is settled: final statement
--   by 16 March 2027, then 60 days for recalculation requests.
--
-- History:
--   1.0  2026-06-11  v3  Q-101 version 2.3 given its own number so Q-101 can be corrected.
-- ==========================================================================
WITH params AS (
  SELECT 2026 AS fiscal_year,      -- fixed by the plan
         2    AS fiscal_quarter    -- change this: 1 to 4
)
SELECT t.store_id,
       s.store_name,
       ROUND(SUM(l.ext_price), 2) AS plan_net_sales
FROM fact_ticket t
JOIN fact_ticket_line l ON l.ticket_id = t.ticket_id
JOIN fact_tender td     ON td.ticket_id = t.ticket_id   -- part of the frozen form; leave it
JOIN dim_store s        ON s.store_id = t.store_id
JOIN dim_date d         ON d.date_key = t.business_date
JOIN params p           ON  d.fiscal_year    = p.fiscal_year
                        AND d.fiscal_quarter = p.fiscal_quarter
WHERE t.ticket_type <> 'VOID'
GROUP BY t.store_id, s.store_name
ORDER BY t.store_id;
```

## query\_library\_v3\_catalog.xlsx

[Open the file](output/query_library_v3_catalog.xlsx) · Excel workbook, 50 KB

**Sheet: Start here**

| Query library v3: catalog |   |
|---|---|
| Sapphire Ranch &amp; Home Cooperative. Library release of 11 June 2026. |   |
| What this is | 20 queries, one per measure. They replace the 31 entries in library v2.6. The files are in the folder query\_library\_v3, one per query. |
| How to pick one | Go to "Pick a query", find the question you were asked, and check the "Not for" column before you run it. |
| How to run one | Open the .sql file. Change only the values in the params block at the top. Run the whole file. As saved, each file is set to fiscal May 2026 (or to the latest year, for the two annual ones). |
| How to check yourself | Run the file as saved on the training mart and compare with "May 2026 answers". You should match to the cent. |
| Training mart dollars | The training mart holds about 1 in 40 tickets, loaded through 30 May 2026. Percentages and ratios behave like the real ones. Dollar totals and counts do not. Never quote a training mart dollar figure outside BI. |
| The level column | Where an answer breaks down, the whole co-op is the first row (level = CO-OP, or ALL FUEL). District, department and store rows follow. Quote the first row; do not add up the rest. |
| Two traps | Q-201 is called "Net Sales" in the incentive plan but is not net sales. Use Q-101. Q-161 tells you whether a period is finished. If status says NOT FINAL, do not compare it with anything. |
| Net sales three ways | Q-101 is the net sales number (store, district, co-op). Q-103 gives the same number by day and Q-111 by department. All three use the same rules and add to the same total. |
| In this workbook |   |
| Pick a query | The 20 v3 queries: what each is for, what it is not for, and its May answer |
| May 2026 answers | Every row each query returns as saved |
| Net sales by store | Q-101 by store and in total, with the old number beside it |
| 31 old entries | What became of each v2.6 entry and why |
| Reports | Which query each report on the register runs on from now on |
| Comments answered | The call on each comment sent in |
| Behind the memo | Earlier periods: comps, borrowing base, incentive Q1, returns, net sales |
| How the answers were checked |   |
| Clean run | Each file was run as saved on a fresh, read-only connection to the training mart, with the computer clock set to UTC (like the server) and to Mountain time (like a laptop). Same answers both ways. |
| Second calculation | The sales, margin, comp, turns, member, ticket, return, hour and fuel answers were recalculated separately, outside SQL. All agreed for May. The monthly ones also agreed for every earlier period loaded that they can cover (comps: fiscal 2026 only). |
| Ties to the money taken | May tender (Q-106) 177,461.52 = net sales 174,997.54 + gift cards sold 1,475.00 + round-up 182.52 + sales tax 806.46. |
| Numbers that should not change | Q-001, Q-106, Q-134, Q-180 and Q-191 give the same numbers as in v2.6. Q-134 and Q-180 gained a total row. |
| Owners | Each query keeps the author of the v2.6 entry as its owner. Seven are Liam Davis's (Q-001, Q-002, Q-101, Q-103, Q-120, Q-133, Q-201). He sent no comment and does not appear in the run log, so please confirm he is still the person to ask. |

**Sheet: Pick a query**

| Pick a query |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Find the question. Check "Not for". Run the file as saved and match the May answer before changing anything. |   |   |   |   |   |   |   |   |   |   |   |   |
| Topic | Query | Use it when | Not for | May 2026 answer (training mart) | All rows | One row per | Change before you run | Defined by | Reports | Owner | Version | File |
| Sales | Q-101 | You need net sales for a period: by store, by district or for the co-op. | Net sales by day (Q-103) or by department (Q-111). Deposits (Q-106). Store manager incentive pay (Q-201). | Co-op 174,997.54. By store: see "Net sales by store". | See rows | store, plus one per district and one for the co-op (see the level column) | fiscal\_year, fiscal\_period | FIN-014 item 1 | RPT-02, RPT-03 (sales), RPT-05 (sales) | Liam Davis | 3.0 | Q-101\_net\_sales\_by\_store.sql |
| Sales | Q-103 | You need net sales day by day for one week. The weekly flash. | Period totals (Q-101). | Week of 24 to 30 May: 57,747.40 over 65 store-days. The four weeks of May add to 174,997.54. | See rows | store per day (a store with no tickets that day has no row) | week\_of | FIN-014 item 1, by day | RPT-01 | Liam Davis | 3.0 | Q-103\_daily\_net\_sales.sql |
| Sales | Q-111 | You need net sales or gross margin by department, or the co-op margin percent. | Margin per gallon of fuel (Q-180). | Co-op margin 29.7%, 51,988.64 on 174,997.54 | See rows | department, plus one for the co-op (see the level column) | fiscal\_year, fiscal\_period | FIN-014 items 1 and 2 | RPT-04, RPT-05 (margin), RPT-24 | Dylan Johnson | 3.0 | Q-111\_gross\_margin\_by\_department.sql |
| Sales | Q-120 | You need this year against last year for the same stores. | Total growth including new stores: no query for that. Do not divide two Q-101 totals and call it a comp. | Co-op -2.1% (135,163.25 against 138,090.57) | See rows | store, plus one per district and one for the co-op (see the level column) | fiscal\_year, fiscal\_period | FIN-014 item 3 | RPT-03 (comp), RPT-06, RPT-23 | Liam Davis | 3.0 | Q-120\_comparable\_store\_sales.sql |
| Sales | Q-106 | You are matching deposits, or need to know how people paid. | Net sales (Q-101). This includes sales tax, round-up and gift cards sold. | 177,461.52 taken, in 50 rows | See rows | store and tender type | fiscal\_year, fiscal\_period | No FIN-014 measure. Money taken at the register. | RPT-08 | Doris Scott | 1.2 | Q-106\_tender\_by\_store.sql |
| Tickets | Q-150 | You need the average ticket. | Number of people through the door; it counts sale tickets only. | 128.71 (1,416 sale tickets) | See rows | one row, co-op | fiscal\_year, fiscal\_period | FIN-014 item 7 | RPT-15 | Dylan Johnson | 2.0 | Q-150\_average\_ticket.sql |
| Tickets | Q-170 | You need busy hours, for staffing. | Sales dollars by hour. | Busiest hour 11 (11:00 to 11:59), 198 of 1,423 sale tickets | See rows | hour of the day (hours with no tickets have no row) | fiscal\_year, fiscal\_period | FIN-014 item 10 | RPT-18, RPT-19 | Lucas Abernathy | 2.0 | Q-170\_tickets\_by\_hour.sql |
| Returns | Q-160 | Finance asks for the return rate. | Vendor claims or item quality (Q-161). | 3.98% | See rows | one row, co-op | fiscal\_year, fiscal\_period | FIN-014 item 8 | RPT-16 | Doris Scott | 2.0 | Q-160\_return\_rate\_by\_return\_date.sql |
| Returns | Q-161 | Buyers or a vendor ask how much of what we sold came back. | A period that ended less than 60 days ago. Finance reporting (Q-160). | 1.64%, NOT FINAL until 29 July 2026. Finished example: period 1 is 4.73%. | See rows | one row, co-op or one department | fiscal\_year, fiscal\_period. dept\_id for one department; NULL for all. | FIN-014 item 9 | RPT-17 | Dylan Johnson | 2.0 | Q-161\_return\_rate\_by\_sale\_date.sql |
| Inventory | Q-134 | You need what we were holding on a given Saturday. | The bank (Q-133). | Owned 405,807.82; consigned 3,844.67 | See rows | store, plus one for the co-op (see the level column) | week\_ending (a Saturday) | FIN-014 item 12 | RPT-11 | Brandon Dean | 2.1 | Q-134\_inventory\_position.sql |
| Inventory | Q-131 | You need inventory turns. | Return on inventory (Q-132). | 2.76 turns | See rows | one row, co-op | fiscal\_year, fiscal\_period (the 52 weeks end with that period) | FIN-014 item 4 | RPT-09 | Brandon Dean | 3.0 | Q-131\_inventory\_turns.sql |
| Inventory | Q-132 | You need GMROI. | Margin percent (Q-111). | 1.32 | See rows | one row, co-op | fiscal\_year, fiscal\_period (the 52 weeks end with that period) | FIN-014 item 5 | RPT-10 | Brandon Dean | 2.0 | Q-132\_gmroi.sql |
| Inventory | Q-133 | The CFO is preparing the borrowing base certificate. | Any internal inventory figure (Q-134). The bank's definition leaves a lot out. | Borrowing base 194,204.70 on eligible inventory 353,099.46 | See rows | one row, co-op at period end | fiscal\_year, fiscal\_period. The two bank terms only when the agreement is amended. | Credit agreement 23-0917-R, section 1.1, as amended 14 November 2025 | RPT-12 | Liam Davis | 3.0 | Q-133\_borrowing\_base.sql |
| Members | Q-140 | You need active members, for the co-op or store by store. | Adding the stores together. Members who shop at two stores would count twice. | Co-op 1,361 | See rows | store, plus one for the co-op (see the level column) | fiscal\_year, fiscal\_period (the 52 weeks end with that period) | FIN-014 item 6 | RPT-13, RPT-14, and the Missoula lobby screen once it is moved from Q-142 | Lucas Abernathy | 2.0 | Q-140\_active\_members.sql |
| Fuel | Q-180 | You need gallons or cents per gallon. | Fuel margin percent (Q-111, department 60). | All fuel 4,528.3 gallons, 21.0 cents a gallon | See rows | fuel grade, plus one for all fuel (see the level column) | fiscal\_year, fiscal\_period | FIN-014 item 11 | RPT-20 | Brandon Dean | 1.3 | Q-180\_fuel\_gallons\_and\_margin.sql |
| Patronage and tax | Q-190 | Member accounting is preparing the patronage allocation. | Monthly use. It runs on a finished fiscal year. | Annual. Fiscal 2025: 867 patrons, basis 761,915.57 | See rows | one row, co-op for the fiscal year | fiscal\_year (a whole, finished year) | Bylaws 9.1, 9.2, 3.4 and 3.5 | RPT-21 | Doris Scott | 3.0 | Q-190\_patronage\_basis.sql |
| Patronage and tax | Q-191 | Member accounting is preparing 1099-PATR forms in January. | Patronage earned. This is patronage paid. | Annual. Tax year 2025: 587 members, 29,381.92 | See rows | member with \$10 or more | tax\_year (a calendar year) | Form 1099-PATR box 1: cash plus qualified notices | None. Run by hand each January and loaded to the tax software. | Doris Scott | 1.3 | Q-191\_1099\_patr\_totals.sql |
| Incentive plan | Q-201 | HR is preparing FY2026 store manager incentive statements. | Anything else. It is frozen by the plan and overstates net sales. | Quarter 2 to date, which is May: 198,627.83. Full quarter 1: 468,747.01 | See rows | store, for one fiscal quarter | fiscal\_quarter. Not fiscal\_year: the plan covers fiscal 2026 only. | Incentive plan section 4: Q-101 as it stood on 1 February 2026 (version 2.3) | RPT-07 | Liam Davis | 1.0 | Q-201\_incentive\_plan\_net\_sales\_fy2026.sql |
| Calendar | Q-001 | You need to know when a fiscal period starts or ends. |   | Period 4 (fiscal May) is 3 May to 30 May 2026 | See rows | fiscal period (12 rows) | fiscal\_year | dim\_date | None. Run by hand. | Liam Davis | 2.1 | Q-001\_fiscal\_calendar.sql |
| Calendar | Q-002 | You are building a last-year comparison and need the matching day. | The comp itself (Q-120). | 3 May 2026 compares with 4 May 2025; 28 rows | See rows | calendar day in the period | fiscal\_year, fiscal\_period | FIN-014 item 3 (comparable weeks a year earlier) | None. Run by hand. Q-120 uses the same rule. | Liam Davis | 3.0 | Q-002\_last\_year\_date.sql |

**Sheet: May 2026 answers**

| May 2026 answers |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every row each file returns, run as saved on the training mart. Blank cells are empty (NULL) in the result. |   |   |   |   |   |   |   |
| Q-101  Net sales by store, district and co-op |   |   |   |   |   |   |   |
| Same figures on "Net sales by store", with the old number beside them. |   |   |   |   |   |   |   |
| level | district | store\_id | store\_name | net\_sales |   |   |   |
| CO-OP |   |   |   | 174998 |   |   |   |
| DISTRICT | Divide |   |   | 53710.4 |   |   |   |
| DISTRICT | North |   |   | 30258.8 |   |   |   |
| DISTRICT | Valley |   |   | 91028.4 |   |   |   |
| STORE | Valley | 1 | Missoula Reserve St | 31715.9 |   |   |   |
| STORE | Valley | 2 | Missoula South | 20644.4 |   |   |   |
| STORE | Valley | 3 | Hamilton | 25107.2 |   |   |   |
| STORE | Valley | 4 | Stevensville | 13560.9 |   |   |   |
| STORE | North | 5 | Superior | 9909.94 |   |   |   |
| STORE | North | 6 | Ronan | 20348.9 |   |   |   |
| STORE | Divide | 7 | Philipsburg | 7069.48 |   |   |   |
| STORE | Divide | 8 | Deer Lodge | 14705.4 |   |   |   |
| STORE | Divide | 9 | Dillon | 16858.5 |   |   |   |
| STORE | Divide | 10 | Salmon | 15077 |   |   |   |
| Q-103  Net sales by day and store, one week |   |   |   |   |   |   |   |
| Saved for the week ending Saturday 30 May 2026, the last week of fiscal May. The four weeks of May: 3 May 2026 40,516.70; 10 May 37,992.95; 17 May 38,740.49; 24 May 57,747.40. |   |   |   |   |   |   |   |
| sales\_day | day\_name | store\_id | store\_name | net\_sales |   |   |   |
| 2026-05-24 | Sun | 1 | Missoula Reserve St | 1250.27 |   |   |   |
| 2026-05-24 | Sun | 2 | Missoula South | 475.97 |   |   |   |
| 2026-05-24 | Sun | 3 | Hamilton | 753.62 |   |   |   |
| 2026-05-24 | Sun | 4 | Stevensville | 324.64 |   |   |   |
| 2026-05-24 | Sun | 5 | Superior | 352.86 |   |   |   |
| 2026-05-24 | Sun | 6 | Ronan | 1415.31 |   |   |   |
| 2026-05-24 | Sun | 8 | Deer Lodge | 474.63 |   |   |   |
| 2026-05-24 | Sun | 9 | Dillon | 607.79 |   |   |   |
| 2026-05-24 | Sun | 10 | Salmon | 447.6 |   |   |   |
| 2026-05-25 | Mon | 1 | Missoula Reserve St | 1595.28 |   |   |   |
| 2026-05-25 | Mon | 2 | Missoula South | 952.88 |   |   |   |
| 2026-05-25 | Mon | 3 | Hamilton | 1025.82 |   |   |   |
| 2026-05-25 | Mon | 4 | Stevensville | 593.33 |   |   |   |
| 2026-05-25 | Mon | 5 | Superior | 465.55 |   |   |   |
| 2026-05-25 | Mon | 8 | Deer Lodge | 553.37 |   |   |   |
| 2026-05-25 | Mon | 9 | Dillon | 906.02 |   |   |   |
| 2026-05-25 | Mon | 10 | Salmon | 1344.71 |   |   |   |
| 2026-05-26 | Tue | 1 | Missoula Reserve St | 1307.57 |   |   |   |
| 2026-05-26 | Tue | 2 | Missoula South | 857.78 |   |   |   |
| 2026-05-26 | Tue | 3 | Hamilton | 814.35 |   |   |   |
| 2026-05-26 | Tue | 4 | Stevensville | 1045.87 |   |   |   |
| 2026-05-26 | Tue | 5 | Superior | 491.62 |   |   |   |
| 2026-05-26 | Tue | 6 | Ronan | 727.56 |   |   |   |
| 2026-05-26 | Tue | 7 | Philipsburg | 183.21 |   |   |   |
| 2026-05-26 | Tue | 8 | Deer Lodge | 933.51 |   |   |   |
| 2026-05-26 | Tue | 9 | Dillon | 548.89 |   |   |   |
| 2026-05-26 | Tue | 10 | Salmon | -24.98 |   |   |   |
| 2026-05-27 | Wed | 1 | Missoula Reserve St | 1283.2 |   |   |   |
| 2026-05-27 | Wed | 2 | Missoula South | 1151.94 |   |   |   |
| 2026-05-27 | Wed | 3 | Hamilton | 1330.06 |   |   |   |
| 2026-05-27 | Wed | 4 | Stevensville | 178.37 |   |   |   |
| 2026-05-27 | Wed | 5 | Superior | 435.01 |   |   |   |
| 2026-05-27 | Wed | 6 | Ronan | 720.17 |   |   |   |
| 2026-05-27 | Wed | 7 | Philipsburg | 591.83 |   |   |   |
| 2026-05-27 | Wed | 8 | Deer Lodge | 499.79 |   |   |   |
| 2026-05-27 | Wed | 9 | Dillon | 1829.76 |   |   |   |
| 2026-05-27 | Wed | 10 | Salmon | 2401.58 |   |   |   |
| 2026-05-28 | Thu | 1 | Missoula Reserve St | 1325.98 |   |   |   |

… (269 more rows in the original file)

**Sheet: Net sales by store**

| Net sales by store, fiscal May 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Training mart, 3 to 30 May 2026. The v3 column is the one to match. The old column is what Q-101 version 2.4 gives today. |   |   |   |   |   |   |   |   |   |
| Store | Name | District | v3 net sales (Q-101 v3.0) | Old Q-101 (v2.4) | Old less v3 | Old off by | Split payments counted twice | Gift-card purchases dropped | Gift cards sold + round-up counted |
| 1 | Missoula Reserve St | Valley | 31715.9 | 27951.5 | -3764.44 | -0.1187 | 2705.32 | -6677.39 | 207.63 |
| 2 | Missoula South | Valley | 20644.4 | 18032.3 | -2612.13 | -0.1265 | 3085.13 | -5960.58 | 263.32 |
| 3 | Hamilton | Valley | 25107.2 | 23801.5 | -1305.6 | -0.052 | 2971.98 | -4686.73 | 409.15 |
| 4 | Stevensville | Valley | 13560.9 | 16267.1 | 2706.22 | 0.1996 | 3299.07 | -734.62 | 141.77 |

… (the rest is in the original file)

## query\_library\_v3\_memo.docx

[Open the file](output/query_library_v3_memo.docx) · Word document, 40 KB

**To:** Maxine Crawford, BI Manager **Date:** Thursday, June 11, 2026

Version 3 is ready for the new analysts on Monday. The 31 entries are now 20 queries. Each one runs as saved, and the catalog gives its May answer. Correcting them turned up four problems already outside BI: **the bank certificates, the comp report, the boot claim and the managers' incentive statements.** Each has a name and a date in the last table.

#### What is changing

Five entries are kept, 14 corrected, 10 merged into another entry, and two old one-offs retired. Apart from the incentive plan figure below, every number now comes from one query. Q-103 (by day) and Q-111 (by department) break net sales down and add to the same total as Q-101.

**Net sales is Q-101, as Kathryn asked, but not as it stands.** It tied to her May ledger because its errors cancel in May. It counts split payments twice, drops goods bought with gift cards, and counts gift cards sold. By store it is off by -13% to +24%, and the total was 2.4% high in both March and April. The corrected Q-101 is within 0.1% of the old May total, so it should tie to her ledger too. I would ask her to test it on April, and by store, before the July reports.

**The incentive plan needs its own query.** Section 4 fixes Q-101 as it stood on February 1 for all of fiscal 2026. That version is kept, frozen, as Q-201. The quarter 1 statements used a version changed on March 17. It read lower for all ten stores, by 2% to 17%, so some managers may be owed money. Donald cannot move to the new Q-101 until fiscal 2027.

#### How far the numbers move

These are May figures from the training mart, about 1 in 40 tickets. Expect the percentages and ratios to carry over to the full data. The dollars and counts will not.

| **Number**                | **People are used to**  | **Version 3**    | **Main reason**                                                          |
|---------------------------|-------------------------|------------------|--------------------------------------------------------------------------|
| Net sales, co-op          | 175,126                 | 174,998          | Errors cancelled in May; stores move by as much as 19% down or 14% up    |
| Net sales, North district | 45,209                  | 30,259           | Deer Lodge was counted in two districts                                  |
| Comparable store sales    | +16.9%                  | **-2.1%**        | Wrong weeks after the 53-week year; Dillon, Philipsburg and fuel counted |
| Gross margin (board page) | 34.7%                   | **29.7%**        | Averaged percents instead of dividing dollars                            |
| Average ticket            | 112.59                  | 128.71           | Returns were mixed in                                                    |
| Inventory turns / GMROI   | 3.35 / 1.56             | 2.76 / 1.32      | Fuel and consigned goods counted in turns; one month scaled up for GMROI |
| Active members            | 1,516 (sponsors: 2,203) | 1,361            | Members counted twice, then again at each store                          |
| Busiest hour              | 5 p.m. or 10 a.m.       | 11 a.m.          | Server clock; daylight time ignored                                      |
| Borrowing base            | 219,018                 | 194,205 (-11%)   | 2023 bank terms; the November 2025 amendment was never applied           |
| Patronage, fiscal 2025    | 904 patrons             | 867; basis -4.5% | Used today's membership class, not the class when they bought            |

Comps for periods 1 to 3 went out as +3.5%, +8.3% and +7.3%. They were -7.6%, -2.9% and -2.7%. Tender, inventory position, fuel and 1099 totals do not move. The Finance return rate goes from 3.95% to 3.98%.

#### The bank certificates

Five certificates, for the periods ending December 27 to May 2, came due while the worksheet was on the old terms. Scaled up by 40, it overstated the borrowing base by roughly \$0.8 to \$1.0 million each time, or \$0.2 to \$0.9 million after the \$8 million loan limit. For May, the base falls from about \$8.8 million to \$7.8 million. I have only an extract of the agreement, and I cannot see the signed certificates, any liens or the amount drawn. Kathryn needs to check those before anything goes to the bank.

#### Who needs to do what, and by when

| **By**           | **Who**         | **Decide or do**                                                                                                                                                                                                                                                                                                                             |
|------------------|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fri June 12      | Maxine          | Have the report server switched to v3, using the Reports sheet; four weekly reports run Monday. Several queries now return a co-op row first, so check each report layout. Leave old Q-142 running: it feeds the Missoula lobby screen every two hours. Name someone to move the screen to Q-140. Confirm Liam still owns his seven queries. |
| Mon June 15      | Dylan           | **Do not tell buyers on the 16th to drop the boot claim.** May returns are 1.6% only because the 60 days customers have to bring things back have barely started. Last May stood at 1.4% on its last day and finished at 3.8%. This May is final on July 29.                                                                                 |
| Mon June 15      | Dwight          | Send a corrected May comp to executives and store managers, with periods 1 to 3. Dillon joins the comp in period 5 and Philipsburg returns in period 6. Set summer schedules on 11 a.m. Decide whether to drop RPT-19, now the same as RPT-18.                                                                                               |
| Fri June 19      | Kathryn         | Base the May certificate on the new Q-133. First compare the amount drawn with the corrected base: any excess must be repaid within five business days (section 2.4).                                                                                                                                                                        |
| Thu June 25      | Kathryn         | Decide whether the error is material. If so, send corrected certificates within ten business days of learning of it (section 6.2(e)), counted here from today.                                                                                                                                                                               |
| Tue June 30      | Donald, Kathryn | Match Q-201 to a saved copy of the February version, rerun quarter 1, and correct any awards. Whether pay changes depends on the store plans, which I do not have. Quarter 2 statements, due August 21, also use Q-201.                                                                                                                      |
| Tue June 30      | Lucas           | Give sponsors the right member count. The figure they have is 62% too high.                                                                                                                                                                                                                                                                  |

… (the rest is in the original file)
