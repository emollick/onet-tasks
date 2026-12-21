# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## library\_catalog.xlsx

[Open the file](output/library_catalog.xlsx) · Excel workbook, 13 KB

**Sheet: Catalog**

| Query Library: Catalog |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Edition 2026 Q2. Reviewed 2026-07-09. 19 queries in the library. |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Title | Area | Question answered | Grain | Parameters | Tables used | Owner | How often run | Version | Last reviewed | Runs, last 12 months | Keywords |
| REV-001 | Net revenue by plant and month | Revenue | What did each plant bill, net of credits, by month? | One row per plant per month | :start\_date, :end\_date | invoice\_hdr, invoice\_line, route | Brittany Martin | Monthly | 1.4 | 2026-07-09 | 62 | revenue, plant, month |
| REV-002 | Net revenue by product line | Revenue | How does net revenue split across uniforms, linens, mats and facility products? | One row per product line | :start\_date, :end\_date | invoice\_hdr, invoice\_line, item | Brittany Martin | Monthly | 1.2 | 2026-07-09 | 27 | revenue, product line, mix, energy, surcharge, fuel |
| REV-003 | Net revenue against budget by plant and month | Revenue | Which plants are ahead of or behind budget, month by month? | One row per plant per month | :start\_date, :end\_date | invoice\_hdr, invoice\_line, route, revenue\_budget | Brittany Martin | Monthly | 2.1 | 2026-07-09 | 44 | revenue, budget, variance, plant |
| REV-004 | Top accounts by net revenue | Revenue | Who are our biggest accounts for the period? | One row per account | :start\_date, :end\_date, :plant\_code, :top\_n | invoice\_hdr, invoice\_line, account | Brittany Martin | Monthly | 1.3 | 2026-07-09 | 21 | revenue, account, ranking, top |
| REV-007 | Net revenue by route | Revenue | What does each route bring in? | One row per route | :start\_date, :end\_date, :plant\_code | invoice\_hdr, invoice\_line, route | Kyle Ivanova | Weekly | 1.2 | 2026-07-09 | 71 | revenue, route, driver |
| ACT-001 | Active account list | Accounts and retention | Who are our active accounts, and which route serves them? | One row per active account | :plant\_code | account | Omar Barnes | Weekly | 1.5 | 2026-07-09 | 83 | account, active, list, route |
| ACT-002 | Lost accounts and prior-year revenue | Accounts and retention | Which accounts did we lose, why, and what were they worth over their last 52 weeks? | One row per closed account | :start\_date, :end\_date, :plant\_code | account, invoice\_hdr, invoice\_line | Omar Barnes | Monthly | 2.2 | 2026-07-09 | 26 | account, lost, closed, churn, retention |
| ACT-003 | Contracts coming up for renewal | Accounts and retention | Which open accounts have contracts ending soon? | One row per account | :as\_of\_date, :days\_ahead, :plant\_code | account | Omar Barnes | Monthly | 1.2 | 2026-07-09 | 17 | account, contract, renewal, expiring |
| ACT-004 | Account tenure by industry | Accounts and retention | How long do accounts stay with us, by industry? | One row per industry | :as\_of\_date | account | Omar Barnes | Annual | 1.1 | 2026-07-09 | 0 | account, tenure, industry, retention |
| ACT-006 | Accounts down on last year | Accounts and retention | Which accounts are billing less than they did in the same dates last year, and by how much? | One row per account down by the chosen percentage or more | :start\_date, :end\_date, :min\_drop\_pct, :plant\_code | account, invoice\_hdr, invoice\_line | Brittany Martin | Quarterly | 1.0 | 2026-07-09 | 0 | account, revenue, decline, down, last year, year over year, retention |
| ACT-007 | New accounts and early revenue | Accounts and retention | Which accounts started in the period, and what did we bill them in their first days (normally 90)? | One row per account started in the period | :start\_date, :end\_date, :first\_days, :plant\_code | account, invoice\_hdr, invoice\_line | Omar Barnes | Monthly | 1.0 | 2026-07-09 | 0 | account, new, started, first 90 days, revenue |
| RTE-001 | Stop completion by route and month | Routes and stops | What share of scheduled stops did each route deliver? | One row per route per month | :start\_date, :end\_date, :plant\_code | route\_stop, route | Kyle Ivanova | Weekly | 1.3 | 2026-07-09 | 58 | stops, completion, route, service |
| RTE-002 | Average stop time by route | Routes and stops | How long does a delivered stop take on each route? | One row per route | :start\_date, :end\_date, :plant\_code | route\_stop, route | Omar Barnes | Quarterly | 1.1 | 2026-07-09 | 6 | stops, minutes, route, time |
| RTE-003 | Accounts with repeated missed stops | Routes and stops | Which accounts are we skipping or failing to get into more than once? | One row per account | :start\_date, :end\_date, :min\_missed, :plant\_code | route\_stop, account | Kyle Ivanova | Weekly | 2.0 | 2026-07-09 | 49 | stops, missed, skipped, no access, account, service |
| RTE-005 | Net revenue per delivered stop by route | Routes and stops | How much net revenue does each route bring in for every stop it delivers? | One row per route | :start\_date, :end\_date, :plant\_code | route, invoice\_hdr, invoice\_line, route\_stop | Kyle Ivanova | Monthly | 1.0 | 2026-07-09 | 0 | route, revenue, stops, per stop, driver, rebalancing |
| GAR-001 | Loss and damage charges by account | Garments | Where are loss and damage charges running high against rental? | One row per account with a loss charge | :start\_date, :end\_date, :plant\_code | invoice\_hdr, invoice\_line, account | Omar Barnes | Monthly | 1.2 | 2026-07-09 | 24 | garments, loss, damage, replacement, account |
| GAR-002 | Wearers and garments by account | Garments | How many wearers and garments does each uniform account have? | One row per account with wearers | :as\_of\_date, :plant\_code | wearer, account | Kyle Ivanova | Monthly | 1.1 | 2026-07-09 | 14 | garments, wearers, headcount, account, uniforms |
| AR-001 | Receivables aging by account | Receivables | Who owes us, and how late is it? | One row per account with an open balance | :as\_of\_date, :plant\_code | ar\_open, account | Margaret Ellis | Weekly | 2.1 | 2026-07-09 | 56 | receivables, aging, past due, balance, account |
| AR-002 | Past due invoices | Receivables | Which invoices are past due, by how many days, and how much is open on each? | One row per past due invoice | :as\_of\_date, :min\_days\_past\_due, :plant\_code | ar\_open, account | Brittany Martin | Weekly | 1.0 | 2026-07-09 | 0 | receivables, past due, overdue, invoice, collections |

**Sheet: Retired**

| Query Library: Retired |   |   |   |   |   |
|---|---|---|---|---|---|
| Retired IDs are never used again. |   |   |   |   |   |
| ID | Title | Last version | Retired on | Reason | Use instead |
| REV-006 | Linen revenue by month | 1.0 | 2025-07-10 | REV-002 gives linens along with every other product line. | REV-002 |
| GAR-003 | Size exchange log | 1.1 | 2025-10-09 | Size exchanges are no longer logged in TexRoute. | None |
| ACT-005 | Account count by route | 1.0 | 2026-01-08 | Same accounts as ACT-001, which lists the route for each one. | ACT-001 |
| REV-005 | Energy surcharge billed by month | 1.0 | 2026-07-09 | No successful runs in the last 12 months. REV-002 shows the surcharge for any dates you pick, on its 'No item (surcharge)' row. | REV-002 |
| RTE-004 | Route revenue | 1.0 | 2026-07-09 | Same question as REV-007, which is run more. REV-007 gives the same numbers and adds plant. Its revenue column is called net\_revenue. | REV-007 |

**Sheet: Change Log**

| Query Library: Change Log |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One line for each query added, revised, retired or turned down. Newest at the bottom. |   |   |   |   |   |   |
| Review | Date | ID | Change | Version | What changed | By |
| 2025 Q2 | 2025-07-10 | REV-002 | Revised | 1.1 | Layout brought to standard. No change to results. | Charles Garrett |
| 2025 Q2 | 2025-07-10 | REV-003 | Revised | 2.0 | Added variance\_pct. | Charles Garrett |
| 2025 Q2 | 2025-07-10 | REV-006 | Retired | 1.0 | Covered by REV-002. | Charles Garrett |
| 2025 Q2 | 2025-07-10 | GAR-002 | Added | 1.0 | New, from Kyle Ivanova. | Charles Garrett |
| 2025 Q3 | 2025-10-09 | REV-007 | Added | 1.0 | New, from Kyle Ivanova. | Brittany Martin |
| 2025 Q3 | 2025-10-09 | ACT-002 | Revised | 2.0 | Added close reason. | Brittany Martin |
| 2025 Q3 | 2025-10-09 | RTE-001 | Revised | 1.2 | Join to route rewritten. No change to results. | Brittany Martin |
| 2025 Q3 | 2025-10-09 | GAR-003 | Retired | 1.1 | Size exchanges no longer logged. | Brittany Martin |
| 2025 Q4 | 2026-01-08 | ACT-001 | Revised | 1.4 | Sort changed to plant, route, name. | Charles Garrett |
| 2025 Q4 | 2026-01-08 | ACT-002 | Revised | 2.1 | 52 weeks now counted as 364 days, with a fix for accounts closed on a delivery day. | Charles Garrett |
| 2025 Q4 | 2026-01-08 | ACT-003 | Revised | 1.1 | Note added about month to month accounts. | Charles Garrett |
| 2025 Q4 | 2026-01-08 | ACT-005 | Retired | 1.0 | Covered by ACT-001. | Charles Garrett |
| 2025 Q4 | 2026-01-08 | RTE-003 | Revised | 1.2 | Layout brought to standard. No change to results. | Charles Garrett |
| 2025 Q4 | 2026-01-08 | AR-001 | Revised | 2.0 | Split out days\_61\_90 from the old over-60 column. | Charles Garrett |
| 2025 Q4 | 2026-01-08 | None | Not added |   | Account count by industry, from Omar Barnes. ACT-004 already shows it. | Charles Garrett |
| 2026 Q1 | 2026-04-09 | REV-001 | Revised | 1.3 | Note added on where plant comes from. | Kyle Ivanova |
| 2026 Q1 | 2026-04-09 | REV-004 | Revised | 1.2 | Account number added to the sort to settle ties. | Kyle Ivanova |
| 2026 Q1 | 2026-04-09 | REV-007 | Revised | 1.1 | Note added about accounts that change routes. | Kyle Ivanova |
| 2026 Q1 | 2026-04-09 | GAR-001 | Revised | 1.1 | Guarded against accounts with no rental in the period. | Kyle Ivanova |
| 2026 Q2 | 2026-07-09 | REV-001 | Revised | 1.4 | Moved to TexRoute 8. No change to the numbers. Plants now show as PEO, DEC and QCY, not 01, 02 and 03. | Jerry James |
| 2026 Q2 | 2026-07-09 | REV-002 | Revised | 1.2 | Moved to TexRoute 8. No change to the numbers. Product line added to the sort to settle ties. Note added on where to find the energy surcharge now that REV-005 is retired. | Jerry James |
| 2026 Q2 | 2026-07-09 | REV-003 | Revised | 2.1 | Moved to TexRoute 8. No change to the numbers. Plants now show as PEO, DEC and QCY, not 01, 02 and 03. Month now shows as 2026-05, not 202605, the same as REV-001. | Jerry James |
| 2026 Q2 | 2026-07-09 | REV-004 | Revised | 1.3 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. | Jerry James |
| 2026 Q2 | 2026-07-09 | REV-005 | Retired | 1.0 | No successful runs in the last 12 months. REV-002 shows the surcharge total for any dates. | Jerry James |
| 2026 Q2 | 2026-07-09 | REV-007 | Revised | 1.2 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. Takes over from RTE-004. | Jerry James |
| 2026 Q2 | 2026-07-09 | ACT-001 | Revised | 1.5 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. Account number added to the sort to settle ties. | Jerry James |
| 2026 Q2 | 2026-07-09 | ACT-002 | Revised | 2.2 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. Owner is now Omar Barnes. | Jerry James |
| 2026 Q2 | 2026-07-09 | ACT-003 | Revised | 1.2 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. | Jerry James |
| 2026 Q2 | 2026-07-09 | ACT-004 | Revised | 1.1 | Moved to TexRoute 8. No change to the numbers. Annual, so kept with no runs in the last 12 months. | Jerry James |
| 2026 Q2 | 2026-07-09 | ACT-006 | Added | 1.0 | New, from Brittany Martin. Accounts down by a chosen percentage (normally 10) on the same dates last year. Credits are taken off, as in all our revenue queries. | Jerry James |
| 2026 Q2 | 2026-07-09 | ACT-007 | Added | 1.0 | New, from Omar Barnes. New accounts and net revenue in their first days (normally 90). Accounts not billed yet now show at 0. Works for any plant. | Jerry James |
| 2026 Q2 | 2026-07-09 | RTE-001 | Revised | 1.3 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. | Jerry James |
| 2026 Q2 | 2026-07-09 | RTE-002 | Revised | 1.1 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. Layout brought to standard. Owner is now Omar Barnes. | Jerry James |
| 2026 Q2 | 2026-07-09 | RTE-003 | Revised | 2.0 | Added :plant\_code, so you can list one plant or ALL. This covers Kyle Ivanova's Decatur missed stops request: pick DEC and set :min\_missed to 1. Moved to TexRoute 8. With ALL, the numbers have not changed. Plants now show as PEO, DEC and QCY, not 01, 02 and 03. | Jerry James |
| 2026 Q2 | 2026-07-09 | RTE-004 | Retired | 1.0 | Same question as REV-007, which is run more. Use REV-007. | Jerry James |
| 2026 Q2 | 2026-07-09 | RTE-005 | Added | 1.0 | New, from Kyle Ivanova. Net revenue, delivered stops and net revenue per stop for each route. Fixed before adding: the draft counted each invoice once for every stop on the route, and took in stops from every date, not just the month asked for. | Jerry James |
| 2026 Q2 | 2026-07-09 | GAR-001 | Revised | 1.2 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. Owner is now Omar Barnes. | Jerry James |
| 2026 Q2 | 2026-07-09 | GAR-002 | Revised | 1.1 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. | Jerry James |
| 2026 Q2 | 2026-07-09 | AR-001 | Revised | 2.1 | Moved to TexRoute 8. No change to the numbers. Plants are now PEO, DEC and QCY, not 01, 02 and 03, when you pick one and in the results. | Jerry James |
| 2026 Q2 | 2026-07-09 | AR-002 | Added | 1.0 | New, from Brittany Martin, for collection calls. Open invoices past due by a chosen number of days (normally 60), oldest first. Open credits are left off. | Jerry James |

## query\_library.sql

[Open the file](output/query_library.sql) · SQL code, 30 KB

```
/* ==========================================================================
GRANDVIEW LINEN & UNIFORM SERVICE
QUERY LIBRARY

Edition:       2026 Q2
Reviewed:      2026-07-09
Queries:       19
Runs against:  reporting copy of TexRoute 8 (SQLite, read only)
Rules:         library_standards.docx

Contents
  Revenue
    REV-001  Net revenue by plant and month
    REV-002  Net revenue by product line
    REV-003  Net revenue against budget by plant and month
    REV-004  Top accounts by net revenue
    REV-007  Net revenue by route
  Accounts and retention
    ACT-001  Active account list
    ACT-002  Lost accounts and prior-year revenue
    ACT-003  Contracts coming up for renewal
    ACT-004  Account tenure by industry
    ACT-006  Accounts down on last year
    ACT-007  New accounts and early revenue
  Routes and stops
    RTE-001  Stop completion by route and month
    RTE-002  Average stop time by route
    RTE-003  Accounts with repeated missed stops
    RTE-005  Net revenue per delivered stop by route
  Garments
    GAR-001  Loss and damage charges by account
    GAR-002  Wearers and garments by account
  Receivables
    AR-001   Receivables aging by account
    AR-002   Past due invoices
========================================================================== */


-- ########## REVENUE ##########

/* --------------------------------------------------------------------------
ID:            REV-001
Title:         Net revenue by plant and month
Question:      What did each plant bill, net of credits, by month?
Grain:         One row per plant per month
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
Tables:        invoice_hdr, invoice_line, route
Owner:         Brittany Martin
Version:       1.4
Last reviewed: 2026-07-09
Checked:       2026-07-09, 9 rows
Notes:         Plant comes from the route on the invoice, not the account record.
-------------------------------------------------------------------------- */
SELECT
    r.plant_code AS plant,
    strftime('%Y-%m', h.invoice_date) AS month,
    ROUND(SUM(l.ext_amt), 2) AS net_revenue
FROM invoice_hdr h
JOIN invoice_line l ON l.invoice_id = h.invoice_id
JOIN route r ON r.route_id = h.route_id
WHERE h.invoice_date BETWEEN :start_date AND :end_date
GROUP BY r.plant_code, strftime('%Y-%m', h.invoice_date)
ORDER BY r.plant_code, month;


/* --------------------------------------------------------------------------
ID:            REV-002
Title:         Net revenue by product line
Question:      How does net revenue split across uniforms, linens, mats and facility
               products?
Grain:         One row per product line
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
Tables:        invoice_hdr, invoice_line, item
Owner:         Brittany Martin
Version:       1.2
Last reviewed: 2026-07-09
Checked:       2026-07-09, 5 rows
Notes:         Energy surcharge lines carry no item number, so they show as 'No item
               (surcharge)'. For surcharge by month, run one month at a time. Replaced
               REV-005 and REV-006.
-------------------------------------------------------------------------- */
SELECT
    COALESCE(i.product_line, 'No item (surcharge)') AS product_line,
    ROUND(SUM(l.ext_amt), 2) AS net_revenue
FROM invoice_hdr h
JOIN invoice_line l ON l.invoice_id = h.invoice_id
LEFT JOIN item i ON i.item_id = l.item_id
WHERE h.invoice_date BETWEEN :start_date AND :end_date
GROUP BY COALESCE(i.product_line, 'No item (surcharge)')
ORDER BY net_revenue DESC, COALESCE(i.product_line, 'No item (surcharge)');


/* --------------------------------------------------------------------------
ID:            REV-003
Title:         Net revenue against budget by plant and month
Question:      Which plants are ahead of or behind budget, month by month?
Grain:         One row per plant per month
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
Tables:        invoice_hdr, invoice_line, route, revenue_budget
Owner:         Brittany Martin
Version:       2.1
Last reviewed: 2026-07-09
Checked:       2026-07-09, 9 rows
Notes:         Use whole months. Budget is monthly, so a part month will look short.
-------------------------------------------------------------------------- */
WITH actual AS (
    SELECT
        r.plant_code AS plant,
        strftime('%Y-%m', h.invoice_date) AS month,
        SUM(l.ext_amt) AS net_revenue
    FROM invoice_hdr h
    JOIN invoice_line l ON l.invoice_id = h.invoice_id
    JOIN route r ON r.route_id = h.route_id
    WHERE h.invoice_date BETWEEN :start_date AND :end_date
    GROUP BY r.plant_code, strftime('%Y-%m', h.invoice_date)
)
SELECT
    b.plant_code AS plant,
    b.budget_month AS month,
    ROUND(COALESCE(a.net_revenue, 0), 2) AS net_revenue,
    b.budget_amt AS budget,
    ROUND(COALESCE(a.net_revenue, 0) - b.budget_amt, 2) AS variance,
    ROUND(100.0 * (COALESCE(a.net_revenue, 0) - b.budget_amt) / b.budget_amt, 1) AS variance_pct
FROM revenue_budget b
LEFT JOIN actual a ON a.plant = b.plant_code AND a.month = b.budget_month
WHERE b.budget_month BETWEEN strftime('%Y-%m', :start_date) AND strftime('%Y-%m', :end_date)
ORDER BY b.plant_code, b.budget_month;


/* --------------------------------------------------------------------------
ID:            REV-004
Title:         Top accounts by net revenue
Question:      Who are our biggest accounts for the period?
Grain:         One row per account
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
               :top_n                how many accounts to return, e.g. 25
Tables:        invoice_hdr, invoice_line, account
Owner:         Brittany Martin
Version:       1.3
Last reviewed: 2026-07-09
Checked:       2026-07-09, 25 rows
Notes:         None
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    a.industry AS industry,
    ROUND(SUM(l.ext_amt), 2) AS net_revenue
FROM invoice_hdr h
JOIN invoice_line l ON l.invoice_id = h.invoice_id
JOIN account a ON a.account_id = h.account_id
WHERE h.invoice_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
GROUP BY a.account_id, a.account_name, a.plant_code, a.industry
ORDER BY net_revenue DESC, a.account_id
LIMIT :top_n;


/* --------------------------------------------------------------------------
ID:            REV-007
Title:         Net revenue by route
Question:      What does each route bring in?
Grain:         One row per route
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        invoice_hdr, invoice_line, route
Owner:         Kyle Ivanova
Version:       1.2
Last reviewed: 2026-07-09
Checked:       2026-07-09, 12 rows
Notes:         Uses the route on the invoice, so an account that changed routes counts
               on the route that served it at the time. Replaced RTE-004.
-------------------------------------------------------------------------- */
SELECT
    r.plant_code AS plant,
    r.route_id AS route,
    r.driver_name AS driver,
    ROUND(SUM(l.ext_amt), 2) AS net_revenue
FROM invoice_hdr h
JOIN invoice_line l ON l.invoice_id = h.invoice_id
JOIN route r ON r.route_id = h.route_id
WHERE h.invoice_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR r.plant_code = :plant_code)
GROUP BY r.plant_code, r.route_id, r.driver_name
ORDER BY r.plant_code, r.route_id;


-- ########## ACCOUNTS AND RETENTION ##########

/* --------------------------------------------------------------------------
ID:            ACT-001
Title:         Active account list
Question:      Who are our active accounts, and which route serves them?
Grain:         One row per active account
Parameters:    :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        account
Owner:         Omar Barnes
Version:       1.5
Last reviewed: 2026-07-09
Checked:       2026-07-09, 83 rows
Notes:         Current status only. There is no history of status changes in the
               reporting copy.
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    a.route_id AS route,
    a.industry AS industry,
    CASE a.status WHEN 'HOLD' THEN 'On hold' ELSE 'Active' END AS account_status,
    a.start_date AS start_date
FROM account a
WHERE a.status IN ('ACTIVE', 'HOLD')
  AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
ORDER BY a.plant_code, a.route_id, a.account_name, a.account_id;


/* --------------------------------------------------------------------------
ID:            ACT-002
Title:         Lost accounts and prior-year revenue
Question:      Which accounts did we lose, why, and what were they worth over their
               last 52 weeks?
Grain:         One row per closed account
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        account, invoice_hdr, invoice_line
Owner:         Omar Barnes
Version:       2.2
Last reviewed: 2026-07-09
Checked:       2026-07-09, 4 rows
Notes:         The date range picks accounts by close date. Revenue is always the 52
               weeks up to the close date.
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    a.close_date AS closed_on,
    a.close_reason AS reason,
    ROUND(COALESCE(SUM(l.ext_amt), 0), 2) AS revenue_last_52_weeks
FROM account a
LEFT JOIN invoice_hdr h
       ON h.account_id = a.account_id
      AND h.invoice_date > date(a.close_date, '-364 days')
      AND h.invoice_date <= a.close_date
LEFT JOIN invoice_line l ON l.invoice_id = h.invoice_id
WHERE a.status = 'CLOSED'
  AND a.close_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
GROUP BY a.account_id, a.account_name, a.plant_code, a.close_date, a.close_reason
ORDER BY a.close_date, a.account_id;


/* --------------------------------------------------------------------------
ID:            ACT-003
Title:         Contracts coming up for renewal
Question:      Which open accounts have contracts ending soon?
Grain:         One row per account
Parameters:    :as_of_date           status as of end of this day, e.g. 2026-06-30
               :days_ahead           how many days to look forward, e.g. 90
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        account
Owner:         Omar Barnes
Version:       1.2
Last reviewed: 2026-07-09
Checked:       2026-07-09, 7 rows
Notes:         Accounts with no contract end date on file are month to month and do
               not show.
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    a.route_id AS route,
    a.contract_end_date AS contract_ends,
    CAST(julianday(a.contract_end_date) - julianday(:as_of_date) AS INTEGER) AS days_left
FROM account a
WHERE (a.close_date IS NULL OR a.close_date > :as_of_date)
  AND a.contract_end_date BETWEEN :as_of_date AND date(:as_of_date, '+' || :days_ahead || ' days')
  AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
ORDER BY a.contract_end_date, a.account_id;


/* --------------------------------------------------------------------------
ID:            ACT-004
Title:         Account tenure by industry
Question:      How long do accounts stay with us, by industry?
Grain:         One row per industry
Parameters:    :as_of_date           status as of end of this day, e.g. 2026-06-30
Tables:        account
Owner:         Omar Barnes
Version:       1.1
Last reviewed: 2026-07-09
Checked:       2026-07-09, 8 rows
Notes:         Run once a year for the sales planning meeting in July. Last run
               2025-06-27. Tenure runs to the close date, or to the as-of date if
               still open.
-------------------------------------------------------------------------- */
SELECT
    a.industry AS industry,
    SUM(CASE WHEN a.close_date IS NULL OR a.close_date > :as_of_date THEN 1 ELSE 0 END) AS open_accounts,
    SUM(CASE WHEN a.close_date <= :as_of_date THEN 1 ELSE 0 END) AS closed_accounts,
    ROUND(AVG(julianday(MIN(COALESCE(a.close_date, :as_of_date), :as_of_date)) - julianday(a.start_date)) / 365.25, 1) AS avg_tenure_years
FROM account a
WHERE a.start_date <= :as_of_date
GROUP BY a.industry
ORDER BY avg_tenure_years DESC, a.industry;


/* --------------------------------------------------------------------------
ID:            ACT-006
Title:         Accounts down on last year
Question:      Which accounts are billing less than they did in the same dates last
               year, and by how much?
Grain:         One row per account down by the chosen percentage or more
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :min_drop_pct         smallest drop to list, in percent, e.g. 10
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        account, invoice_hdr, invoice_line
Owner:         Brittany Martin
Version:       1.0
Last reviewed: 2026-07-09
Checked:       2026-07-09, 35 rows
Notes:         Last year is the same dates one year earlier, worked out from
               :start_date and :end_date. An account with no revenue this year, such
               as a closed one, shows at -100. Accounts with no revenue last year do
               not show. Biggest dollar drop first.
-------------------------------------------------------------------------- */
WITH compared AS (
    SELECT
        a.account_id AS account_no,
        a.account_name AS account_name,
        a.plant_code AS plant,
        ROUND(SUM(CASE WHEN h.invoice_date BETWEEN date(:start_date, '-1 year') AND date(:end_date, '-1 year') THEN l.ext_amt ELSE 0 END), 2) AS net_revenue_last_year,
        ROUND(SUM(CASE WHEN h.invoice_date BETWEEN :start_date AND :end_date THEN l.ext_amt ELSE 0 END), 2) AS net_revenue
    FROM account a
    JOIN invoice_hdr h ON h.account_id = a.account_id
    JOIN invoice_line l ON l.invoice_id = h.invoice_id
    WHERE h.invoice_date BETWEEN date(:start_date, '-1 year') AND :end_date
      AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
    GROUP BY a.account_id, a.account_name, a.plant_code
)
SELECT
    c.account_no AS account_no,
    c.account_name AS account_name,
    c.plant AS plant,
    c.net_revenue_last_year AS net_revenue_last_year,
    c.net_revenue AS net_revenue,
    ROUND(c.net_revenue - c.net_revenue_last_year, 2) AS change,
    ROUND(100.0 * (c.net_revenue - c.net_revenue_last_year) / c.net_revenue_last_year, 1) AS change_pct
FROM compared c
WHERE c.net_revenue_last_year > 0
  AND ROUND(100.0 * (c.net_revenue - c.net_revenue_last_year) / c.net_revenue_last_year, 6) <= -:min_drop_pct
ORDER BY change, c.account_no;


/* --------------------------------------------------------------------------
ID:            ACT-007
Title:         New accounts and early revenue
Question:      Which accounts started in the period, and what did we bill them in
               their first days (normally 90)?
Grain:         One row per account started in the period
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :first_days           how many days to count from the start date, e.g. 90
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        account, invoice_hdr, invoice_line
Owner:         Omar Barnes
Version:       1.0
Last reviewed: 2026-07-09
Checked:       2026-07-09, 6 rows
Notes:         The date range picks accounts by start date. The start date is day 1.
               Accounts not billed yet show at 0. An account that has not reached
               :first_days yet shows what it has been billed so far.
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    a.start_date AS start_date,
    ROUND(COALESCE(SUM(l.ext_amt), 0), 2) AS net_revenue
FROM account a
LEFT JOIN invoice_hdr h
       ON h.account_id = a.account_id
      AND h.invoice_date >= a.start_date
      AND h.invoice_date < date(a.start_date, '+' || :first_days || ' days')
LEFT JOIN invoice_line l ON l.invoice_id = h.invoice_id
WHERE a.start_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
GROUP BY a.account_id, a.account_name, a.plant_code, a.start_date
ORDER BY a.start_date, a.account_id;


-- ########## ROUTES AND STOPS ##########

/* --------------------------------------------------------------------------
ID:            RTE-001
Title:         Stop completion by route and month
Question:      What share of scheduled stops did each route deliver?
Grain:         One row per route per month
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        route_stop, route
Owner:         Kyle Ivanova
Version:       1.3
Last reviewed: 2026-07-09
Checked:       2026-07-09, 36 rows
Notes:         None
-------------------------------------------------------------------------- */
SELECT
    r.plant_code AS plant,
    s.route_id AS route,
    strftime('%Y-%m', s.stop_date) AS month,
    COUNT(*) AS scheduled_stops,
    SUM(CASE WHEN s.stop_status = 'DEL' THEN 1 ELSE 0 END) AS delivered_stops,
    ROUND(100.0 * SUM(CASE WHEN s.stop_status = 'DEL' THEN 1 ELSE 0 END) / COUNT(*), 1) AS completion_pct
FROM route_stop s
JOIN route r ON r.route_id = s.route_id
WHERE s.stop_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR r.plant_code = :plant_code)
GROUP BY r.plant_code, s.route_id, strftime('%Y-%m', s.stop_date)
ORDER BY r.plant_code, s.route_id, month;


/* --------------------------------------------------------------------------
ID:            RTE-002
Title:         Average stop time by route
Question:      How long does a delivered stop take on each route?
Grain:         One row per route
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        route_stop, route
Owner:         Omar Barnes
Version:       1.1
Last reviewed: 2026-07-09
Checked:       2026-07-09, 12 rows
Notes:         None
-------------------------------------------------------------------------- */
SELECT
    r.plant_code AS plant,
    s.route_id AS route,
    r.driver_name AS driver,
    COUNT(*) AS delivered_stops,
    ROUND(AVG(s.stop_minutes), 1) AS avg_stop_minutes
FROM route_stop s
JOIN route r ON r.route_id = s.route_id
WHERE s.stop_date BETWEEN :start_date AND :end_date
  AND s.stop_status = 'DEL'
  AND (:plant_code = 'ALL' OR r.plant_code = :plant_code)
GROUP BY r.plant_code, s.route_id, r.driver_name
ORDER BY r.plant_code, s.route_id;


/* --------------------------------------------------------------------------
ID:            RTE-003
Title:         Accounts with repeated missed stops
Question:      Which accounts are we skipping or failing to get into more than once?
Grain:         One row per account
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :min_missed           fewest missed stops to list an account, e.g. 2
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        route_stop, account
Owner:         Kyle Ivanova
Version:       2.0
Last reviewed: 2026-07-09
Checked:       2026-07-09, 9 rows
Notes:         Route shown is the account's current route. Set :min_missed to 1 to see
               every missed stop.
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    a.route_id AS route,
    SUM(CASE WHEN s.stop_status = 'SKP' THEN 1 ELSE 0 END) AS skipped,
    SUM(CASE WHEN s.stop_status = 'NOA' THEN 1 ELSE 0 END) AS no_access,
    COUNT(*) AS missed_total
FROM route_stop s
JOIN account a ON a.account_id = s.account_id
WHERE s.stop_date BETWEEN :start_date AND :end_date
  AND s.stop_status IN ('SKP', 'NOA')
  AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
GROUP BY a.account_id, a.account_name, a.plant_code, a.route_id
HAVING COUNT(*) >= :min_missed
ORDER BY missed_total DESC, a.account_id;


/* --------------------------------------------------------------------------
ID:            RTE-005
Title:         Net revenue per delivered stop by route
Question:      How much net revenue does each route bring in for every stop it
               delivers?
Grain:         One row per route
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        route, invoice_hdr, invoice_line, route_stop
Owner:         Kyle Ivanova
Version:       1.0
Last reviewed: 2026-07-09
Checked:       2026-07-09, 12 rows
Notes:         Net revenue matches REV-007 and delivered stops match RTE-001 for the
               same dates. Per-stop figure is blank for a route with no delivered
               stops.
-------------------------------------------------------------------------- */
WITH revenue AS (
    SELECT
        h.route_id AS route_id,
        SUM(l.ext_amt) AS net_revenue
    FROM invoice_hdr h
    JOIN invoice_line l ON l.invoice_id = h.invoice_id
    WHERE h.invoice_date BETWEEN :start_date AND :end_date
    GROUP BY h.route_id
),
stops AS (
    SELECT
        s.route_id AS route_id,
        COUNT(*) AS delivered_stops
    FROM route_stop s
    WHERE s.stop_date BETWEEN :start_date AND :end_date
      AND s.stop_status = 'DEL'
    GROUP BY s.route_id
)
SELECT
    r.plant_code AS plant,
    r.route_id AS route,
    r.driver_name AS driver,
    COALESCE(t.delivered_stops, 0) AS delivered_stops,
    ROUND(COALESCE(v.net_revenue, 0), 2) AS net_revenue,
    ROUND(COALESCE(v.net_revenue, 0) / t.delivered_stops, 2) AS net_revenue_per_stop
FROM route r
LEFT JOIN revenue v ON v.route_id = r.route_id
LEFT JOIN stops t ON t.route_id = r.route_id
WHERE (v.route_id IS NOT NULL OR t.route_id IS NOT NULL)
  AND (:plant_code = 'ALL' OR r.plant_code = :plant_code)
ORDER BY r.plant_code, r.route_id;


-- ########## GARMENTS ##########

/* --------------------------------------------------------------------------
ID:            GAR-001
Title:         Loss and damage charges by account
Question:      Where are loss and damage charges running high against rental?
Grain:         One row per account with a loss charge
Parameters:    :start_date           first day, inclusive, e.g. 2026-04-01
               :end_date             last day, inclusive, e.g. 2026-06-30
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        invoice_hdr, invoice_line, account
Owner:         Omar Barnes
Version:       1.2
Last reviewed: 2026-07-09
Checked:       2026-07-09, 51 rows
Notes:         Net of credits. A loss charge credited in full still shows, at 0.00.
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    ROUND(SUM(CASE WHEN l.charge_code = 'LOSS' THEN l.ext_amt ELSE 0 END), 2) AS loss_charges,
    ROUND(SUM(CASE WHEN l.charge_code = 'RENT' THEN l.ext_amt ELSE 0 END), 2) AS rental_revenue,
    ROUND(100.0 * SUM(CASE WHEN l.charge_code = 'LOSS' THEN l.ext_amt ELSE 0 END)
        / NULLIF(SUM(CASE WHEN l.charge_code = 'RENT' THEN l.ext_amt ELSE 0 END), 0), 1) AS loss_pct_of_rental
FROM invoice_hdr h
JOIN invoice_line l ON l.invoice_id = h.invoice_id
JOIN account a ON a.account_id = h.account_id
WHERE h.invoice_date BETWEEN :start_date AND :end_date
  AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
GROUP BY a.account_id, a.account_name, a.plant_code
HAVING SUM(CASE WHEN l.charge_code = 'LOSS' THEN 1 ELSE 0 END) > 0
ORDER BY loss_charges DESC, a.account_id;


/* --------------------------------------------------------------------------
ID:            GAR-002
Title:         Wearers and garments by account
Question:      How many wearers and garments does each uniform account have?
Grain:         One row per account with wearers
Parameters:    :as_of_date           status as of end of this day, e.g. 2026-06-30
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        wearer, account
Owner:         Kyle Ivanova
Version:       1.1
Last reviewed: 2026-07-09
Checked:       2026-07-09, 66 rows
Notes:         None
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    COUNT(*) AS wearers,
    SUM(w.garments_assigned) AS garments_assigned
FROM wearer w
JOIN account a ON a.account_id = w.account_id
WHERE w.start_date <= :as_of_date
  AND (w.end_date IS NULL OR w.end_date > :as_of_date)
  AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
GROUP BY a.account_id, a.account_name, a.plant_code
ORDER BY a.plant_code, wearers DESC, a.account_id;


-- ########## RECEIVABLES ##########

/* --------------------------------------------------------------------------
ID:            AR-001
Title:         Receivables aging by account
Question:      Who owes us, and how late is it?
Grain:         One row per account with an open balance
Parameters:    :as_of_date           date to age from, e.g. 2026-06-30
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        ar_open, account
Owner:         Margaret Ellis
Version:       2.1
Last reviewed: 2026-07-09
Checked:       2026-07-09, 84 rows
Notes:         ar_open holds what is open right now, so the as-of date only moves the
               buckets. It does not rebuild a past balance. Balances include tax.
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) <= 0 THEN o.open_amt ELSE 0 END), 2) AS not_yet_due,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) BETWEEN 1 AND 30 THEN o.open_amt ELSE 0 END), 2) AS days_1_30,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) BETWEEN 31 AND 60 THEN o.open_amt ELSE 0 END), 2) AS days_31_60,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) BETWEEN 61 AND 90 THEN o.open_amt ELSE 0 END), 2) AS days_61_90,
    ROUND(SUM(CASE WHEN julianday(:as_of_date) - julianday(o.due_date) > 90 THEN o.open_amt ELSE 0 END), 2) AS days_over_90,
    ROUND(SUM(o.open_amt), 2) AS total_open
FROM ar_open o
JOIN account a ON a.account_id = o.account_id
WHERE (:plant_code = 'ALL' OR a.plant_code = :plant_code)
GROUP BY a.account_id, a.account_name, a.plant_code
ORDER BY total_open DESC, a.account_id;


/* --------------------------------------------------------------------------
ID:            AR-002
Title:         Past due invoices
Question:      Which invoices are past due, by how many days, and how much is open on
               each?
Grain:         One row per past due invoice
Parameters:    :as_of_date           date to count days past due from, e.g. 2026-06-30
               :min_days_past_due    fewest days past due to list an invoice, e.g. 60
               :plant_code           'PEO' Peoria, 'DEC' Decatur, 'QCY' Quincy, or 'ALL', e.g. 'ALL'
Tables:        ar_open, account
Owner:         Brittany Martin
Version:       1.0
Last reviewed: 2026-07-09
Checked:       2026-07-09, 15 rows
Notes:         Written for collection calls. Oldest due date first. Open credits are
               left off, so totals will not match AR-001. ar_open holds what is open
               right now, so an earlier as-of date does not rebuild a past list. Open
               amounts include tax.
-------------------------------------------------------------------------- */
SELECT
    a.account_id AS account_no,
    a.account_name AS account_name,
    a.plant_code AS plant,
    o.invoice_id AS invoice_no,
    o.invoice_date AS invoice_date,
    o.due_date AS due_date,
    CAST(julianday(:as_of_date) - julianday(o.due_date) AS INTEGER) AS days_past_due,
    o.open_amt AS open_amount
FROM ar_open o
JOIN account a ON a.account_id = o.account_id
WHERE o.open_amt > 0
  AND julianday(:as_of_date) - julianday(o.due_date) >= :min_days_past_due
  AND (:plant_code = 'ALL' OR a.plant_code = :plant_code)
ORDER BY o.due_date, o.invoice_id;
```
