/* ==========================================================================
GRANDVIEW LINEN & UNIFORM SERVICE
QUERY LIBRARY

Edition:       2026 Q1
Reviewed:      2026-04-09
Queries:       17
Runs against:  reporting copy of TexRoute (SQLite, read only)
Rules:         library_standards.docx

Contents
  Revenue
    REV-001  Net revenue by plant and month
    REV-002  Net revenue by product line
    REV-003  Net revenue against budget by plant and month
    REV-004  Top accounts by net revenue
    REV-005  Energy surcharge billed by month
    REV-007  Net revenue by route
  Accounts and retention
    ACT-001  Active account list
    ACT-002  Lost accounts and prior-year revenue
    ACT-003  Contracts coming up for renewal
    ACT-004  Account tenure by industry
  Routes and stops
    RTE-001  Stop completion by route and month
    RTE-002  Average stop time by route
    RTE-003  Accounts with repeated missed stops
    RTE-004  Route revenue
  Garments
    GAR-001  Loss and damage charges by account
    GAR-002  Wearers and garments by account
  Receivables
    AR-001   Receivables aging by account
========================================================================== */


-- ########## REVENUE ##########

/* --------------------------------------------------------------------------
ID:            REV-001
Title:         Net revenue by plant and month
Question:      What did each plant bill, net of credits, by month?
Grain:         One row per plant per month
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
Tables:        inv_header, inv_detail, route
Owner:         Brittany Martin
Version:       1.3
Last reviewed: 2026-04-09
Checked:       2026-04-09, 9 rows
Notes:         Plant comes from the route on the invoice, not the customer record.
-------------------------------------------------------------------------- */
SELECT
    r.plant AS plant,
    strftime('%Y-%m', h.inv_date) AS month,
    ROUND(SUM(CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END), 2) AS net_revenue
FROM inv_header h
JOIN inv_detail d ON d.inv_no = h.inv_no
JOIN route r ON r.route_no = h.route_no
WHERE h.inv_date BETWEEN :start_date AND :end_date
  AND d.chg_code <> 'TX'
GROUP BY r.plant, strftime('%Y-%m', h.inv_date)
ORDER BY r.plant, month;


/* --------------------------------------------------------------------------
ID:            REV-002
Title:         Net revenue by product line
Question:      How does net revenue split across uniforms, linens, mats and facility
               products?
Grain:         One row per product line
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
Tables:        inv_header, inv_detail, item
Owner:         Brittany Martin
Version:       1.1
Last reviewed: 2026-04-09
Checked:       2026-04-09, 5 rows
Notes:         Energy surcharge lines carry no item number. Replaced REV-006.
-------------------------------------------------------------------------- */
SELECT
    COALESCE(i.prod_line, 'No item (surcharge)') AS product_line,
    ROUND(SUM(CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END), 2) AS net_revenue
FROM inv_header h
JOIN inv_detail d ON d.inv_no = h.inv_no
LEFT JOIN item i ON i.item_no = d.item_no
WHERE h.inv_date BETWEEN :start_date AND :end_date
  AND d.chg_code <> 'TX'
GROUP BY COALESCE(i.prod_line, 'No item (surcharge)')
ORDER BY net_revenue DESC;


/* --------------------------------------------------------------------------
ID:            REV-003
Title:         Net revenue against budget by plant and month
Question:      Which plants are ahead of or behind budget, month by month?
Grain:         One row per plant per month
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
Tables:        inv_header, inv_detail, route, budget
Owner:         Brittany Martin
Version:       2.0
Last reviewed: 2026-04-09
Checked:       2026-04-09, 9 rows
Notes:         Use whole months. Budget is monthly, so a part month will look short.
-------------------------------------------------------------------------- */
WITH actual AS (
    SELECT
        r.plant AS plant,
        strftime('%Y%m', h.inv_date) AS period,
        SUM(CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END) AS net_revenue
    FROM inv_header h
    JOIN inv_detail d ON d.inv_no = h.inv_no
    JOIN route r ON r.route_no = h.route_no
    WHERE h.inv_date BETWEEN :start_date AND :end_date
      AND d.chg_code <> 'TX'
    GROUP BY r.plant, strftime('%Y%m', h.inv_date)
)
SELECT
    b.plant AS plant,
    b.period AS month,
    ROUND(COALESCE(a.net_revenue, 0), 2) AS net_revenue,
    b.rev_budget AS budget,
    ROUND(COALESCE(a.net_revenue, 0) - b.rev_budget, 2) AS variance,
    ROUND(100.0 * (COALESCE(a.net_revenue, 0) - b.rev_budget) / b.rev_budget, 1) AS variance_pct
FROM budget b
LEFT JOIN actual a ON a.plant = b.plant AND a.period = b.period
WHERE b.period BETWEEN strftime('%Y%m', :start_date) AND strftime('%Y%m', :end_date)
ORDER BY b.plant, b.period;


/* --------------------------------------------------------------------------
ID:            REV-004
Title:         Top accounts by net revenue
Question:      Who are our biggest accounts for the period?
Grain:         One row per account
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
               :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
               :top_n                how many accounts to return, e.g. 25
Tables:        inv_header, inv_detail, customer
Owner:         Brittany Martin
Version:       1.2
Last reviewed: 2026-04-09
Checked:       2026-04-09, 25 rows
Notes:         None
-------------------------------------------------------------------------- */
SELECT
    c.cust_no AS account_no,
    c.cust_name AS account_name,
    c.plant AS plant,
    c.industry AS industry,
    ROUND(SUM(CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END), 2) AS net_revenue
FROM inv_header h
JOIN inv_detail d ON d.inv_no = h.inv_no
JOIN customer c ON c.cust_no = h.cust_no
WHERE h.inv_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR c.plant = :plant_code)
  AND d.chg_code <> 'TX'
GROUP BY c.cust_no, c.cust_name, c.plant, c.industry
ORDER BY net_revenue DESC, c.cust_no
LIMIT :top_n;


/* --------------------------------------------------------------------------
ID:            REV-005
Title:         Energy surcharge billed by month
Question:      How much energy surcharge did we bill each month?
Grain:         One row per month
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
Tables:        inv_header, inv_detail
Owner:         Brittany Martin
Version:       1.0
Last reviewed: 2026-04-09
Checked:       2026-04-09, 3 rows
Notes:         Written for the 2024 surcharge change.
-------------------------------------------------------------------------- */
SELECT
    strftime('%Y-%m', h.inv_date) AS month,
    ROUND(SUM(CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END), 2) AS energy_surcharge
FROM inv_header h
JOIN inv_detail d ON d.inv_no = h.inv_no
WHERE h.inv_date BETWEEN :start_date AND :end_date
  AND d.chg_code = 'EN'
GROUP BY strftime('%Y-%m', h.inv_date)
ORDER BY month;


/* --------------------------------------------------------------------------
ID:            REV-007
Title:         Net revenue by route
Question:      What does each route bring in?
Grain:         One row per route
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
               :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
Tables:        inv_header, inv_detail, route
Owner:         Kyle Ivanova
Version:       1.1
Last reviewed: 2026-04-09
Checked:       2026-04-09, 12 rows
Notes:         Uses the route on the invoice, so an account that changed routes counts on
               the route that served it at the time.
-------------------------------------------------------------------------- */
SELECT
    r.plant AS plant,
    r.route_no AS route,
    r.driver AS driver,
    ROUND(SUM(CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END), 2) AS net_revenue
FROM inv_header h
JOIN inv_detail d ON d.inv_no = h.inv_no
JOIN route r ON r.route_no = h.route_no
WHERE h.inv_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR r.plant = :plant_code)
  AND d.chg_code <> 'TX'
GROUP BY r.plant, r.route_no, r.driver
ORDER BY r.plant, r.route_no;


-- ########## ACCOUNTS AND RETENTION ##########

/* --------------------------------------------------------------------------
ID:            ACT-001
Title:         Active account list
Question:      Who are our active accounts, and which route serves them?
Grain:         One row per active account
Parameters:    :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
Tables:        customer
Owner:         Omar Barnes
Version:       1.4
Last reviewed: 2026-04-09
Checked:       2026-04-09, 81 rows
Notes:         Current status only. There is no history of status changes in the reporting
               copy.
-------------------------------------------------------------------------- */
SELECT
    c.cust_no AS account_no,
    c.cust_name AS account_name,
    c.plant AS plant,
    c.route_no AS route,
    c.industry AS industry,
    CASE c.status WHEN 'H' THEN 'On hold' ELSE 'Active' END AS account_status,
    c.start_dt AS start_date
FROM customer c
WHERE c.status IN ('A', 'H')
  AND (:plant_code = 'ALL' OR c.plant = :plant_code)
ORDER BY c.plant, c.route_no, c.cust_name;


/* --------------------------------------------------------------------------
ID:            ACT-002
Title:         Lost accounts and prior-year revenue
Question:      Which accounts did we lose, why, and what were they worth over their last 52
               weeks?
Grain:         One row per closed account
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
               :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
Tables:        customer, inv_header, inv_detail
Owner:         Charles Garrett
Version:       2.1
Last reviewed: 2026-04-09
Checked:       2026-04-09, 3 rows
Notes:         The date range picks accounts by close date. Revenue is always the 52 weeks
               up to the close date.
-------------------------------------------------------------------------- */
SELECT
    c.cust_no AS account_no,
    c.cust_name AS account_name,
    c.plant AS plant,
    c.term_dt AS closed_on,
    c.term_rsn AS reason,
    ROUND(COALESCE(SUM(CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END), 0), 2) AS revenue_last_52_weeks
FROM customer c
LEFT JOIN inv_header h
       ON h.cust_no = c.cust_no
      AND h.inv_date > date(c.term_dt, '-364 days')
      AND h.inv_date <= c.term_dt
LEFT JOIN inv_detail d ON d.inv_no = h.inv_no AND d.chg_code <> 'TX'
WHERE c.status = 'T'
  AND c.term_dt BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR c.plant = :plant_code)
GROUP BY c.cust_no, c.cust_name, c.plant, c.term_dt, c.term_rsn
ORDER BY c.term_dt, c.cust_no;


/* --------------------------------------------------------------------------
ID:            ACT-003
Title:         Contracts coming up for renewal
Question:      Which open accounts have contracts ending soon?
Grain:         One row per account
Parameters:    :as_of_date           status as of end of this day, e.g. 2026-03-31
               :days_ahead           how many days to look forward, e.g. 90
               :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
Tables:        customer
Owner:         Omar Barnes
Version:       1.1
Last reviewed: 2026-04-09
Checked:       2026-04-09, 3 rows
Notes:         Accounts with no contract end date on file are month to month and do not
               show.
-------------------------------------------------------------------------- */
SELECT
    c.cust_no AS account_no,
    c.cust_name AS account_name,
    c.plant AS plant,
    c.route_no AS route,
    c.contract_end AS contract_ends,
    CAST(julianday(c.contract_end) - julianday(:as_of_date) AS INTEGER) AS days_left
FROM customer c
WHERE c.term_dt > :as_of_date
  AND c.contract_end BETWEEN :as_of_date AND date(:as_of_date, '+' || :days_ahead || ' days')
  AND (:plant_code = 'ALL' OR c.plant = :plant_code)
ORDER BY c.contract_end, c.cust_no;


/* --------------------------------------------------------------------------
ID:            ACT-004
Title:         Account tenure by industry
Question:      How long do accounts stay with us, by industry?
Grain:         One row per industry
Parameters:    :as_of_date           status as of end of this day, e.g. 2026-03-31
Tables:        customer
Owner:         Omar Barnes
Version:       1.0
Last reviewed: 2026-04-09
Checked:       2026-04-09, 8 rows
Notes:         Run once a year for the sales planning meeting in July. Last run 2025-06-27.
               Tenure runs to the close date, or to the as-of date if still open.
-------------------------------------------------------------------------- */
SELECT
    c.industry AS industry,
    SUM(CASE WHEN c.term_dt > :as_of_date THEN 1 ELSE 0 END) AS open_accounts,
    SUM(CASE WHEN c.term_dt <= :as_of_date THEN 1 ELSE 0 END) AS closed_accounts,
    ROUND(AVG(julianday(MIN(c.term_dt, :as_of_date)) - julianday(c.start_dt)) / 365.25, 1) AS avg_tenure_years
FROM customer c
WHERE c.start_dt <= :as_of_date
GROUP BY c.industry
ORDER BY avg_tenure_years DESC, c.industry;


-- ########## ROUTES AND STOPS ##########

/* --------------------------------------------------------------------------
ID:            RTE-001
Title:         Stop completion by route and month
Question:      What share of scheduled stops did each route deliver?
Grain:         One row per route per month
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
               :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
Tables:        stop_log, route
Owner:         Kyle Ivanova
Version:       1.2
Last reviewed: 2026-04-09
Checked:       2026-04-09, 36 rows
Notes:         None
-------------------------------------------------------------------------- */
SELECT
    r.plant AS plant,
    s.route_no AS route,
    strftime('%Y-%m', s.stop_date) AS month,
    COUNT(*) AS scheduled_stops,
    SUM(CASE WHEN s.stop_status = 'D' THEN 1 ELSE 0 END) AS delivered_stops,
    ROUND(100.0 * SUM(CASE WHEN s.stop_status = 'D' THEN 1 ELSE 0 END) / COUNT(*), 1) AS completion_pct
FROM stop_log s
JOIN route r ON r.route_no = s.route_no
WHERE s.stop_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR r.plant = :plant_code)
GROUP BY r.plant, s.route_no, strftime('%Y-%m', s.stop_date)
ORDER BY r.plant, s.route_no, month;


/* --------------------------------------------------------------------------
ID:            RTE-002
Title:         Average stop time by route
Question:      How long does a delivered stop take on each route?
Grain:         One row per route
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
               :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
Tables:        stop_log, route
Owner:         Charles Garrett
Version:       1.0
Last reviewed: 2026-04-09
Checked:       2026-04-09, 12 rows
Notes:         None
-------------------------------------------------------------------------- */
select r.plant as plant, s.route_no as route, r.driver as driver,
    count(*) as delivered_stops,
    round(avg(s.stop_min), 1) as avg_stop_minutes
from stop_log s join route r on r.route_no = s.route_no
where s.stop_date between :start_date and :end_date
and s.stop_status = 'D'
and (:plant_code = 'ALL' or r.plant = :plant_code)
group by r.plant, s.route_no, r.driver
order by r.plant, s.route_no;


/* --------------------------------------------------------------------------
ID:            RTE-003
Title:         Accounts with repeated missed stops
Question:      Which accounts are we skipping or failing to get into more than once?
Grain:         One row per account
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
               :min_missed           fewest missed stops to list an account, e.g. 2
Tables:        stop_log, customer
Owner:         Kyle Ivanova
Version:       1.2
Last reviewed: 2026-04-09
Checked:       2026-04-09, 3 rows
Notes:         Route shown is the account's current route.
-------------------------------------------------------------------------- */
SELECT
    c.cust_no AS account_no,
    c.cust_name AS account_name,
    c.plant AS plant,
    c.route_no AS route,
    SUM(CASE WHEN s.stop_status = 'S' THEN 1 ELSE 0 END) AS skipped,
    SUM(CASE WHEN s.stop_status = 'N' THEN 1 ELSE 0 END) AS no_access,
    COUNT(*) AS missed_total
FROM stop_log s
JOIN customer c ON c.cust_no = s.cust_no
WHERE s.stop_date BETWEEN :start_date AND :end_date
  AND s.stop_status IN ('S', 'N')
GROUP BY c.cust_no, c.cust_name, c.plant, c.route_no
HAVING COUNT(*) >= :min_missed
ORDER BY missed_total DESC, c.cust_no;


/* --------------------------------------------------------------------------
ID:            RTE-004
Title:         Route revenue
Question:      How much net revenue does each route produce?
Grain:         One row per route
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
Tables:        route, inv_header, inv_detail
Owner:         Charles Garrett
Version:       1.0
Last reviewed: 2026-04-09
Checked:       2026-04-09, 12 rows
Notes:         None
-------------------------------------------------------------------------- */
SELECT
    r.route_no AS route,
    r.driver AS driver,
    ROUND(SUM(CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END), 2) AS revenue
FROM route r
JOIN inv_header h ON h.route_no = r.route_no
JOIN inv_detail d ON d.inv_no = h.inv_no
WHERE h.inv_date BETWEEN :start_date AND :end_date
  AND d.chg_code IN ('RN', 'LR', 'EN', 'PR', 'DS')
GROUP BY r.route_no, r.driver
ORDER BY r.route_no;


-- ########## GARMENTS ##########

/* --------------------------------------------------------------------------
ID:            GAR-001
Title:         Loss and damage charges by account
Question:      Where are loss and damage charges running high against rental?
Grain:         One row per account with a loss charge
Parameters:    :start_date           first day, inclusive, e.g. 2026-01-01
               :end_date             last day, inclusive, e.g. 2026-03-31
               :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
Tables:        inv_header, inv_detail, customer
Owner:         Charles Garrett
Version:       1.1
Last reviewed: 2026-04-09
Checked:       2026-04-09, 38 rows
Notes:         Net of credits. A loss charge credited in full still shows, at 0.00.
-------------------------------------------------------------------------- */
SELECT
    c.cust_no AS account_no,
    c.cust_name AS account_name,
    c.plant AS plant,
    ROUND(SUM(CASE WHEN d.chg_code = 'LR' THEN CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END ELSE 0 END), 2) AS loss_charges,
    ROUND(SUM(CASE WHEN d.chg_code = 'RN' THEN CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END ELSE 0 END), 2) AS rental_revenue,
    ROUND(100.0 * SUM(CASE WHEN d.chg_code = 'LR' THEN CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END ELSE 0 END)
        / NULLIF(SUM(CASE WHEN d.chg_code = 'RN' THEN CASE WHEN h.inv_type = 'CM' THEN -d.ext_amt ELSE d.ext_amt END ELSE 0 END), 0), 1) AS loss_pct_of_rental
FROM inv_header h
JOIN inv_detail d ON d.inv_no = h.inv_no
JOIN customer c ON c.cust_no = h.cust_no
WHERE h.inv_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR c.plant = :plant_code)
GROUP BY c.cust_no, c.cust_name, c.plant
HAVING SUM(CASE WHEN d.chg_code = 'LR' THEN 1 ELSE 0 END) > 0
ORDER BY loss_charges DESC, c.cust_no;


/* --------------------------------------------------------------------------
ID:            GAR-002
Title:         Wearers and garments by account
Question:      How many wearers and garments does each uniform account have?
Grain:         One row per account with wearers
Parameters:    :as_of_date           status as of end of this day, e.g. 2026-03-31
               :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
Tables:        wearer, customer
Owner:         Kyle Ivanova
Version:       1.0
Last reviewed: 2026-04-09
Checked:       2026-04-09, 66 rows
Notes:         None
-------------------------------------------------------------------------- */
SELECT
    c.cust_no AS account_no,
    c.cust_name AS account_name,
    c.plant AS plant,
    COUNT(*) AS wearers,
    SUM(w.garments) AS garments_assigned
FROM wearer w
JOIN customer c ON c.cust_no = w.cust_no
WHERE w.start_dt <= :as_of_date
  AND w.end_dt > :as_of_date
  AND (:plant_code = 'ALL' OR c.plant = :plant_code)
GROUP BY c.cust_no, c.cust_name, c.plant
ORDER BY c.plant, wearers DESC, c.cust_no;


-- ########## RECEIVABLES ##########

/* --------------------------------------------------------------------------
ID:            AR-001
Title:         Receivables aging by account
Question:      Who owes us, and how late is it?
Grain:         One row per account with an open balance
Parameters:    :as_of_date           date to age from, e.g. 2026-03-31
               :plant_code           '01' Peoria, '02' Decatur, '03' Quincy, or 'ALL', e.g. 'ALL'
Tables:        ar_open, customer
Owner:         Margaret Ellis
Version:       2.0
Last reviewed: 2026-04-09
Checked:       2026-04-09, 83 rows
Notes:         ar_open holds what is open right now, so the as-of date only moves the
               buckets. It does not rebuild a past balance. Balances include tax.
-------------------------------------------------------------------------- */
SELECT
    c.cust_no AS account_no,
    c.cust_name AS account_name,
    c.plant AS plant,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) <= 0 THEN o.open_amt ELSE 0 END), 2) AS not_yet_due,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) BETWEEN 1 AND 30 THEN o.open_amt ELSE 0 END), 2) AS days_1_30,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) BETWEEN 31 AND 60 THEN o.open_amt ELSE 0 END), 2) AS days_31_60,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) BETWEEN 61 AND 90 THEN o.open_amt ELSE 0 END), 2) AS days_61_90,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) > 90 THEN o.open_amt ELSE 0 END), 2) AS days_over_90,
    ROUND(SUM(o.open_amt), 2) AS total_open
FROM ar_open o
JOIN customer c ON c.cust_no = o.cust_no
WHERE (:plant_code = 'ALL' OR c.plant = :plant_code)
GROUP BY c.cust_no, c.cust_name, c.plant
ORDER BY total_open DESC, c.cust_no;

