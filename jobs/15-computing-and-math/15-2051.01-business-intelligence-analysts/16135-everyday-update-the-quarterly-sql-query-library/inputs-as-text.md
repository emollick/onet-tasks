# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## library\_catalog.xlsx

[Open the file](inputs/library_catalog.xlsx) · Excel workbook, 11 KB

**Sheet: Catalog**

| Query Library: Catalog |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Edition 2026 Q1. Reviewed 2026-04-09. 17 queries in the library. |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Title | Area | Question answered | Grain | Parameters | Tables used | Owner | How often run | Version | Last reviewed | Runs, last 12 months | Keywords |
| REV-001 | Net revenue by plant and month | Revenue | What did each plant bill, net of credits, by month? | One row per plant per month | :start\_date, :end\_date | inv\_header, inv\_detail, route | Brittany Martin | Monthly | 1.3 | 2026-04-09 | 52 | revenue, plant, month |
| REV-002 | Net revenue by product line | Revenue | How does net revenue split across uniforms, linens, mats and facility products? | One row per product line | :start\_date, :end\_date | inv\_header, inv\_detail, item | Brittany Martin | Monthly | 1.1 | 2026-04-09 | 25 | revenue, product line, mix |
| REV-003 | Net revenue against budget by plant and month | Revenue | Which plants are ahead of or behind budget, month by month? | One row per plant per month | :start\_date, :end\_date | inv\_header, inv\_detail, route, budget | Brittany Martin | Monthly | 2.0 | 2026-04-09 | 42 | revenue, budget, variance, plant |
| REV-004 | Top accounts by net revenue | Revenue | Who are our biggest accounts for the period? | One row per account | :start\_date, :end\_date, :plant\_code, :top\_n | inv\_header, inv\_detail, customer | Brittany Martin | Monthly | 1.2 | 2026-04-09 | 23 | revenue, account, ranking, top |
| REV-005 | Energy surcharge billed by month | Revenue | How much energy surcharge did we bill each month? | One row per month | :start\_date, :end\_date | inv\_header, inv\_detail | Brittany Martin | As needed | 1.0 | 2026-04-09 | 2 | energy, surcharge, fuel, month |
| REV-007 | Net revenue by route | Revenue | What does each route bring in? | One row per route | :start\_date, :end\_date, :plant\_code | inv\_header, inv\_detail, route | Kyle Ivanova | Weekly | 1.1 | 2026-04-09 | 38 | revenue, route, driver |
| ACT-001 | Active account list | Accounts and retention | Who are our active accounts, and which route serves them? | One row per active account | :plant\_code | customer | Omar Barnes | Weekly | 1.4 | 2026-04-09 | 92 | account, active, list, route |
| ACT-002 | Lost accounts and prior-year revenue | Accounts and retention | Which accounts did we lose, why, and what were they worth over their last 52 weeks? | One row per closed account | :start\_date, :end\_date, :plant\_code | customer, inv\_header, inv\_detail | Charles Garrett | Monthly | 2.1 | 2026-04-09 | 25 | account, lost, closed, churn, retention |
| ACT-003 | Contracts coming up for renewal | Accounts and retention | Which open accounts have contracts ending soon? | One row per account | :as\_of\_date, :days\_ahead, :plant\_code | customer | Omar Barnes | Monthly | 1.1 | 2026-04-09 | 15 | account, contract, renewal, expiring |
| ACT-004 | Account tenure by industry | Accounts and retention | How long do accounts stay with us, by industry? | One row per industry | :as\_of\_date | customer | Omar Barnes | Annual | 1.0 | 2026-04-09 | 1 | account, tenure, industry, retention |
| RTE-001 | Stop completion by route and month | Routes and stops | What share of scheduled stops did each route deliver? | One row per route per month | :start\_date, :end\_date, :plant\_code | stop\_log, route | Kyle Ivanova | Weekly | 1.2 | 2026-04-09 | 52 | stops, completion, route, service |
| RTE-002 | Average stop time by route | Routes and stops | How long does a delivered stop take on each route? | One row per route | :start\_date, :end\_date, :plant\_code | stop\_log, route | Charles Garrett | Quarterly | 1.0 | 2026-04-09 | 6 | stops, minutes, route, time |
| RTE-003 | Accounts with repeated missed stops | Routes and stops | Which accounts are we skipping or failing to get into more than once? | One row per account | :start\_date, :end\_date, :min\_missed | stop\_log, customer | Kyle Ivanova | Weekly | 1.2 | 2026-04-09 | 43 | stops, missed, skipped, no access, account, service |
| RTE-004 | Route revenue | Routes and stops | How much net revenue does each route produce? | One row per route | :start\_date, :end\_date | route, inv\_header, inv\_detail | Charles Garrett | As needed | 1.0 | 2026-04-09 | 13 | route, revenue |
| GAR-001 | Loss and damage charges by account | Garments | Where are loss and damage charges running high against rental? | One row per account with a loss charge | :start\_date, :end\_date, :plant\_code | inv\_header, inv\_detail, customer | Charles Garrett | Monthly | 1.1 | 2026-04-09 | 25 | garments, loss, damage, replacement, account |
| GAR-002 | Wearers and garments by account | Garments | How many wearers and garments does each uniform account have? | One row per account with wearers | :as\_of\_date, :plant\_code | wearer, customer | Kyle Ivanova | Monthly | 1.0 | 2026-04-09 | 15 | garments, wearers, headcount, account, uniforms |
| AR-001 | Receivables aging by account | Receivables | Who owes us, and how late is it? | One row per account with an open balance | :as\_of\_date, :plant\_code | ar\_open, customer | Margaret Ellis | Weekly | 2.0 | 2026-04-09 | 62 | receivables, aging, past due, balance, account |

**Sheet: Retired**

| Query Library: Retired |   |   |   |   |   |
|---|---|---|---|---|---|
| Retired IDs are never used again. |   |   |   |   |   |
| ID | Title | Last version | Retired on | Reason | Use instead |
| REV-006 | Linen revenue by month | 1.0 | 2025-07-10 | REV-002 gives linens along with every other product line. | REV-002 |
| GAR-003 | Size exchange log | 1.1 | 2025-10-09 | Size exchanges are no longer logged in TexRoute. | None |
| ACT-005 | Account count by route | 1.0 | 2026-01-08 | Same accounts as ACT-001, which lists the route for each one. | ACT-001 |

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

## library\_standards.docx

[Open the file](inputs/library_standards.docx) · Word document, 40 KB

The library holds the queries people here run again and again against the reporting copy of TexRoute. Analysts, plant managers and accounting all pull from it, so every query in it has to run as it stands and give the same answer no matter who runs it.

#### 1. The two files

- **query_library.sql** holds every live query, grouped by area and in ID order, with a contents list at the top.

- **library_catalog.xlsx** is how people find things. The Catalog tab has one row per live query, in the same order as the book. The Retired tab and the Change Log tab keep the history.

File names never change. The share keeps a copy of each past edition, so retired SQL is not lost.

#### 2. IDs

- Each ID is an area and a three-digit number: REV revenue, ACT accounts and retention, RTE routes and stops, GAR garments, AR receivables.

- A new query takes the next number after the highest one ever used in its area. Retired numbers are not used again.

#### 3. The header block

Every query starts with the same header: ID, Title, Question, Grain, Parameters, Tables, Owner, Version, Last reviewed, Checked, Notes.

- **Example values:** use the last full quarter. The as-of date is the last day of that quarter. Plant is 'ALL'. Other parameters use whatever value people normally run.

- **Checked:** the date you last ran the query with those example values, and how many rows came back from the copy you tested on.

- **Owner:** the person who sent the query in, or whoever has taken it over.

#### 4. Writing the SQL

- Keywords in capitals. One column per line. Name every column, no SELECT \*.

- Write joins with JOIN and ON.

- No fixed dates, plants, accounts or thresholds in the SQL. Make them parameters.

- Parameters start with a colon. Use :start_date and :end_date (both days included), :as_of_date and :plant_code where they fit. :plant_code accepts 'ALL'.

- A query that lists accounts, routes or invoices should take :plant_code.

- To compare with last year, take the same dates one year earlier from :start_date and :end_date. Do not ask for a second pair of dates.

- Finish with an ORDER BY that always gives the same order, and a semicolon.

- Output column names are business names and stay the same when TexRoute renames things. People have spreadsheets built on them. New queries use the names already in the book, such as account_no, account_name, plant, route and net_revenue.

#### 5. Standard measures

| **Measure**    | **Definition**                                                                                                                     |
|----------------|------------------------------------------------------------------------------------------------------------------------------------|
| Net revenue    | All invoice lines, with credits taken off and sales tax left out. Energy surcharge, loss charges, prep and direct sales all count. |
| Active account | An account that is active or on hold. A hold is a pause in service, not a loss.                                                    |
| Lost account   | An account closed within the dates chosen.                                                                                         |
| Delivered stop | A scheduled stop that was completed. Skipped and no-access stops were scheduled but missed.                                        |
| Days past due  | As-of date minus due date. Open balances include tax.                                                                              |

#### 6. The quarterly review

One person does the review in the second week after each quarter ends. By the end, every live query has been run and has a new Last reviewed date.

- **Unused:** a query with no successful runs in the last 12 months is retired. Queries marked Annual are left alone.

- **Doubled up:** if two queries answer the same question at the same grain, keep the one with more runs and retire the other.

- **Submissions:** a query that answers a new question is added. If it is an existing query with one more filter or option, add that as a parameter to the existing query and note it on that query's log line. If the library already does it, turn it down and log it as Not added.

- **Retiring:** take the query out of the book and the Catalog tab, and add it to the Retired tab with the reason and what to use instead.

- **Runs, last 12 months** in the catalog counts runs with result OK in the run log. New queries start at 0.

#### 7. Version numbers

| **Change**                                                                                                          | **Version**                            | **Example**   |
|---------------------------------------------------------------------------------------------------------------------|----------------------------------------|---------------|
| A column, parameter, grain or measure is added, dropped or redefined                                                | First number goes up, second goes to 0 | 1.2 to 2.0    |
| Anything else in the SQL or header text, including system renames and layout, where the answer means the same thing | Second number goes up                  | 1.2 to 1.3    |
| New query                                                                                                           | Starts at 1.0                          | 1.0           |
| New owner, review date, check result or example values only                                                         | No change                              | 1.2 stays 1.2 |

Each query moves up once per review, however many things changed.

#### 8. The change log

Write one line for each query added, revised, retired or turned down. Say what changed in words the people who use it will follow.

## query\_library.sql

[Open the file](inputs/query_library.sql) · SQL code, 23 KB

```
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
```

## query\_run\_log\_2025-07\_to\_2026-06.csv

[Open the file](inputs/query_run_log_2025-07_to_2026-06.csv) · CSV table, 27 KB

| run\_at | query\_id | user | result | seconds |
|---|---|---|---|---|
| 2025-07-01 09:40:08 | ACT-001 | kivanova | OK | 2.0 |
| 2025-07-01 16:06:41 | GAR-001 | kivanova | OK | 3.8 |
| 2025-07-02 08:01:53 | ACT-001 | obarnes | ERROR | 0.1 |
| 2025-07-02 08:03:53 | ACT-001 | obarnes | OK | 0.7 |
| 2025-07-02 09:37:44 | ACT-002 | cgarrett | OK | 0.4 |
| 2025-07-02 10:55:15 | RTE-003 | kivanova | OK | 1.5 |
| 2025-07-03 10:33:31 | RTE-002 | cgarrett | OK | 3.5 |
| 2025-07-03 13:58:08 | REV-001 | hguzman | OK | 2.8 |
| 2025-07-03 14:20:00 | ACT-001 | obarnes | OK | 0.9 |
| 2025-07-07 08:33:06 | AR-001 | bmartin | OK | 3.5 |
| 2025-07-07 11:34:46 | ACT-002 | obarnes | OK | 3.3 |
| 2025-07-07 11:52:22 | REV-001 | bmartin | OK | 0.4 |
| 2025-07-07 14:53:02 | REV-003 | bmartin | OK | 0.9 |
| 2025-07-08 13:21:06 | RTE-002 | cgarrett | OK | 3.6 |
| 2025-07-08 16:29:25 | REV-003 | hguzman | ERROR | 0.1 |
| 2025-07-08 16:31:25 | REV-003 | hguzman | OK | 3.3 |
| 2025-07-10 09:53:16 | REV-001 | hguzman | OK | 1.7 |
| 2025-07-10 11:09:34 | ACT-001 | kivanova | OK | 1.0 |
| 2025-07-11 08:30:19 | ACT-002 | cgarrett | ERROR | 0.1 |
| 2025-07-11 08:32:19 | ACT-002 | cgarrett | OK | 0.6 |
| 2025-07-11 15:07:26 | RTE-003 | kivanova | OK | 1.3 |
| 2025-07-14 07:32:22 | RTE-003 | kivanova | OK | 2.5 |
| 2025-07-15 11:59:01 | ACT-001 | kivanova | OK | 1.6 |
| 2025-07-16 08:54:06 | RTE-001 | kivanova | OK | 2.2 |
| 2025-07-17 10:35:51 | RTE-003 | kivanova | OK | 2.6 |
| 2025-07-17 11:36:50 | REV-002 | bmartin | OK | 2.6 |
| 2025-07-18 07:36:13 | ACT-001 | obarnes | OK | 4.1 |
| 2025-07-21 16:26:53 | RTE-004 | cgarrett | OK | 2.0 |
| 2025-07-22 07:10:52 | GAR-002 | kivanova | OK | 3.5 |
| 2025-07-22 08:13:10 | AR-001 | mellis | OK | 1.9 |
| 2025-07-23 11:51:47 | REV-001 | hguzman | OK | 3.8 |
| 2025-07-23 11:59:01 | RTE-001 | kivanova | OK | 1.0 |
| 2025-07-24 10:35:58 | ACT-002 | cgarrett | OK | 1.1 |
| 2025-07-24 15:48:26 | ACT-001 | kivanova | OK | 0.4 |
| 2025-07-25 08:47:43 | REV-001 | jjames | OK | 0.9 |
| 2025-07-25 15:10:34 | REV-003 | hguzman | OK | 3.9 |
| 2025-07-28 10:38:11 | ACT-003 | obarnes | ERROR | 0.1 |
| 2025-07-28 10:40:11 | ACT-003 | obarnes | OK | 3.3 |
| 2025-07-28 13:37:52 | RTE-001 | kivanova | OK | 1.0 |
| 2025-07-29 09:04:29 | RTE-001 | kivanova | OK | 2.0 |
| 2025-07-29 09:30:47 | AR-001 | bmartin | OK | 3.2 |
| 2025-07-30 08:17:13 | RTE-003 | kivanova | OK | 3.9 |
| 2025-07-30 14:28:27 | ACT-001 | kivanova | OK | 4.1 |
| 2025-07-31 09:37:38 | RTE-001 | kivanova | OK | 0.5 |
| 2025-08-04 08:09:12 | RTE-004 | cgarrett | OK | 1.7 |
| 2025-08-04 13:59:52 | RTE-001 | kivanova | OK | 0.5 |
| 2025-08-04 14:45:05 | ACT-001 | kivanova | OK | 1.8 |
| 2025-08-05 08:29:11 | REV-004 | bmartin | ERROR | 0.1 |
| 2025-08-05 08:31:11 | REV-004 | bmartin | OK | 1.8 |
| 2025-08-07 07:40:20 | REV-004 | bmartin | OK | 0.6 |
| 2025-08-07 10:14:56 | GAR-001 | cgarrett | OK | 3.4 |
| 2025-08-08 14:59:17 | RTE-001 | kivanova | OK | 2.4 |
| 2025-08-11 07:04:27 | REV-004 | hguzman | OK | 2.0 |
| 2025-08-11 09:27:03 | AR-001 | mellis | OK | 0.9 |
| 2025-08-11 09:46:05 | GAR-001 | cgarrett | OK | 4.2 |
| 2025-08-12 14:25:37 | AR-001 | mellis | OK | 2.0 |
| 2025-08-13 08:07:02 | GAR-003 | cgarrett | OK | 0.6 |
| 2025-08-13 08:52:49 | REV-001 | jjames | OK | 3.4 |
| 2025-08-13 14:42:41 | REV-003 | hguzman | OK | 3.2 |

… (555 more rows in the original file)

## rptcopy\_v8\_sample.db

[Open the file](inputs/rptcopy_v8_sample.db) · SQLite database, 1.3 MB

**Table: plant** (3 rows)

| plant\_code | plant\_name |
|---|---|
| DEC | Decatur |
| PEO | Peoria |
| QCY | Quincy |

**Table: route** (12 rows)

| route\_id | plant\_code | driver\_name |
|---|---|---|
| 101 | PEO | D. Whitlock |
| 102 | PEO | T. Brandt |
| 103 | PEO | S. Okafor |
| 104 | PEO | M. Pruitt |
| 201 | DEC | L. Haynes |
| 202 | DEC | J. Castellan |
| 203 | DEC | R. Deeks |
| 204 | DEC | A. Munro |
| 301 | QCY | B. Tappe |
| 302 | QCY | C. Holtz |
| 303 | QCY | N. Ferris |
| 304 | QCY | G. Vahle |

**Table: account** (96 rows)

| account\_id | account\_name | plant\_code | route\_id | status | start\_date | close\_date | close\_reason | contract\_end\_date | industry |
|---|---|---|---|---|---|---|---|---|---|
| 20053 | Alta Road Auto Body | PEO | 101 | ACTIVE | 2023-07-18 |   |   | 2028-07-18 | Auto &amp; Truck |
| 20097 | Adams Street Diner | PEO | 104 | ACTIVE | 2006-10-09 |   |   | 2026-10-09 | Food Service |
| 20126 | Bartonville Tool &amp; Die | PEO | 103 | ACTIVE | 2025-06-09 |   |   | 2028-06-09 | Manufacturing |
| 20172 | Bellevue Transmission | PEO | 102 | ACTIVE | 2011-12-11 |   |   | 2026-12-11 | Auto &amp; Truck |
| 20206 | Big Hollow Veterinary Clinic | PEO | 102 | CLOSED | 2016-10-18 | 2025-05-16 | COMPETITOR | 2026-10-18 | Healthcare |
| 20228 | Chillicothe Grain &amp; Seed | PEO | 101 | ACTIVE | 2014-07-06 |   |   | 2026-07-06 | Ag &amp; Grain |
| 20273 | Creve Coeur Plating Inc. | PEO | 104 | ACTIVE | 2006-10-26 |   |   | 2026-10-26 | Manufacturing |
| 20308 | Dunlap Family Dental | PEO | 103 | ACTIVE | 2018-10-08 |   |   | 2026-05-14 | Healthcare |
| 20346 | East Bluff Bakery | PEO | 103 | ACTIVE | 2024-11-22 |   |   | 2029-11-22 | Food Service |
| 20385 | Edelstein Welding &amp; Repair | PEO | 102 | ACTIVE | 2005-12-18 |   |   | 2030-12-18 | Manufacturing |
| 20434 | Farmdale Banquet Hall | PEO | 101 | CLOSED | 2017-09-11 | 2025-09-12 | OUT OF BUSINESS | 2026-09-11 | Hospitality |
| 20462 | Forrest Hill Auto Service | PEO | 104 | ACTIVE | 2008-10-12 |   |   | 2026-10-12 | Auto &amp; Truck |
| 20493 | Germantown Heights Heating | PEO | 104 | ACTIVE | 2014-10-01 |   |   |   | Contractor |
| 20521 | Glasford Fire Protection Dist. | PEO | 103 | ACTIVE | 2026-04-06 |   |   | 2031-04-06 | Municipal |
| 20556 | Hanna City Feed Mill | PEO | 102 | ACTIVE | 2013-12-13 |   |   | 2028-12-13 | Ag &amp; Grain |

… (81 more rows in the original file)

**Table: item** (22 rows)

| item\_id | item\_desc | product\_line | replacement\_cost |
|---|---|---|---|
| AP410 | Bib apron, white | Linens | 6.25 |
| BT420 | Bar towel | Linens | 1.1 |
| CC370 | Chef coat, white | Uniforms | 21.75 |
| CV310 | Coverall, 65/35 | Uniforms | 34.5 |
| FC620 | Fender cover | Facility | 8.6 |
| HS640 | Hand soap refill | Facility | 11 |
| JK330 | Team jacket, lined | Uniforms | 46 |
| LC350 | Lab coat, 41 in | Uniforms | 24 |
| MP630 | Dust mop, 36 in | Facility | 14.2 |
| MT510 | Scraper mat, 3x5 | Mats | 48 |
| MT520 | Carpet mat, 4x6 | Mats | 72 |
| MT530 | Carpet mat, 3x10 | Mats | 88 |
| NP440 | Napkin, 20x20 | Linens | 1.35 |
| PT210 | Work pant, navy | Uniforms | 22 |
| PT240 | FR work pant | Uniforms | 71 |

… (7 more rows in the original file)

**Table: invoice\_hdr** (5,567 rows)

| invoice\_id | account\_id | route\_id | invoice\_date | invoice\_type | tax\_amt |
|---|---|---|---|---|---|
| 512001 | 20308 | 103 | 2025-01-01 | INV | 0 |
| 512002 | 20346 | 103 | 2025-01-01 | INV | 9.52 |
| 512003 | 20716 | 103 | 2025-01-01 | INV | 19.44 |
| 512004 | 20889 | 103 | 2025-01-01 | INV | 4.02 |
| 512005 | 20939 | 103 | 2025-01-01 | INV | 0 |
| 512006 | 21116 | 103 | 2025-01-01 | INV | 8.08 |
| 512007 | 21300 | 203 | 2025-01-01 | INV | 3.17 |
| 512008 | 21545 | 203 | 2025-01-01 | INV | 7.78 |
| 512009 | 21719 | 203 | 2025-01-01 | INV | 0 |
| 512010 | 21888 | 203 | 2025-01-01 | INV | 3.28 |
| 512011 | 22137 | 203 | 2025-01-01 | INV | 8.3 |
| 512012 | 22304 | 203 | 2025-01-01 | INV | 4.05 |
| 512013 | 22485 | 303 | 2025-01-01 | INV | 3.98 |
| 512014 | 22687 | 303 | 2025-01-01 | INV | 4.4 |
| 512015 | 22722 | 303 | 2025-01-01 | INV | 7.73 |

… (5,552 more rows in the original file)

**Table: invoice\_line** (22,537 rows)

| invoice\_id | line\_no | item\_id | charge\_code | qty | unit\_price | ext\_amt |
|---|---|---|---|---|---|---|
| 512001 | 1 | LC350 | RENT | 67 | 0.62 | 41.54 |
| 512001 | 2 | SC360 | RENT | 65 | 0.74 | 48.1 |
| 512001 | 3 | MT520 | RENT | 3 | 4.1 | 12.3 |
| 512001 | 4 |   | ENERGY | 1 | 4.89 | 4.89 |
| 512002 | 1 | AP410 | RENT | 113 | 0.31 | 35.03 |
| 512002 | 2 | BT420 | RENT | 233 | 0.11 | 25.63 |
| 512002 | 3 | NP440 | RENT | 535 | 0.12 | 64.2 |
| 512002 | 4 | MT520 | RENT | 5 | 4.1 | 20.5 |
| 512002 | 5 |   | ENERGY | 1 | 6.98 | 6.98 |
| 512003 | 1 | SH115 | RENT | 90 | 0.48 | 43.2 |
| 512003 | 2 | PT210 | RENT | 73 | 0.52 | 37.96 |
| 512003 | 3 | CV310 | RENT | 75 | 0.89 | 66.75 |
| 512003 | 4 | PT210 | LOSS | 4 | 22 | 88 |
| 512003 | 5 |   | ENERGY | 1 | 7.1 | 7.1 |
| 512004 | 1 | SH110 | RENT | 26 | 0.46 | 11.96 |

… (22,522 more rows in the original file)

**Table: ar\_open** (377 rows)

| invoice\_id | account\_id | invoice\_date | due\_date | open\_amt |
|---|---|---|---|---|
| 513952 | 20556 | 2025-07-08 | 2025-08-07 | 38.38 |
| 514434 | 21006 | 2025-08-25 | 2025-09-24 | 132.47 |
| 514491 | 20097 | 2025-08-28 | 2025-09-27 | 58.83 |
| 514604 | 20756 | 2025-09-09 | 2025-10-09 | 163.37 |
| 514656 | 22878 | 2025-09-11 | 2025-10-11 | 46.68 |
| 514674 | 23198 | 2025-09-15 | 2025-10-15 | 208.28 |
| 514875 | 22015 | 2025-10-06 | 2025-11-05 | 587.65 |
| 515025 | 20385 | 2025-10-21 | 2025-11-20 | 135.66 |
| 515037 | 22534 | 2025-10-21 | 2025-11-20 | 18.22 |
| 515387 | 22946 | 2025-11-25 | 2025-12-25 | 130.27 |
| 515549 | 23084 | 2025-12-10 | 2026-01-09 | 44.14 |
| 515862 | 22784 | 2026-01-12 | 2026-02-11 | 114.24 |
| 516004 | 22784 | 2026-01-26 | 2026-02-25 | 111.11 |
| 516203 | 22047 | 2026-02-12 | 2026-03-14 | 9.74 |
| 516366 | 22406 | 2026-03-02 | 2026-04-01 | 78.15 |

… (362 more rows in the original file)

**Table: wearer** (1,083 rows)

| wearer\_id | account\_id | start\_date | end\_date | garments\_assigned |
|---|---|---|---|---|
| 40111 | 20053 | 2023-07-18 |   | 11 |
| 40112 | 20053 | 2024-11-09 |   | 9 |
| 40113 | 20053 | 2024-02-19 |   | 7 |
| 40114 | 20053 | 2024-12-01 |   | 9 |
| 40115 | 20053 | 2023-07-18 |   | 11 |
| 40116 | 20053 | 2023-07-18 |   | 7 |
| 40117 | 20053 | 2023-12-07 |   | 7 |
| 40118 | 20053 | 2023-07-18 |   | 11 |
| 40119 | 20053 | 2025-01-30 |   | 11 |
| 40120 | 20053 | 2023-07-18 |   | 11 |
| 40121 | 20053 | 2024-03-24 |   | 11 |
| 40122 | 20053 | 2023-07-18 |   | 11 |
| 40123 | 20053 | 2025-03-24 |   | 9 |
| 40124 | 20053 | 2023-07-18 |   | 11 |
| 40125 | 20097 | 2024-03-14 |   | 11 |

… (1,068 more rows in the original file)

**Table: route\_stop** (5,626 rows)

| stop\_id | route\_id | account\_id | stop\_date | stop\_status | stop\_minutes |
|---|---|---|---|---|---|
| 880001 | 103 | 20308 | 2025-01-01 | DEL | 6 |
| 880002 | 103 | 20346 | 2025-01-01 | DEL | 27 |
| 880003 | 103 | 20716 | 2025-01-01 | DEL | 23 |
| 880004 | 103 | 20889 | 2025-01-01 | DEL | 15 |
| 880005 | 103 | 20939 | 2025-01-01 | DEL | 18 |
| 880006 | 103 | 21116 | 2025-01-01 | DEL | 25 |
| 880007 | 203 | 21300 | 2025-01-01 | DEL | 11 |
| 880008 | 203 | 21545 | 2025-01-01 | DEL | 14 |
| 880009 | 203 | 21719 | 2025-01-01 | DEL | 22 |
| 880010 | 203 | 21888 | 2025-01-01 | DEL | 14 |
| 880011 | 203 | 22083 | 2025-01-01 | SKP | 3 |
| 880012 | 203 | 22137 | 2025-01-01 | DEL | 18 |
| 880013 | 203 | 22304 | 2025-01-01 | DEL | 15 |
| 880014 | 303 | 22485 | 2025-01-01 | DEL | 10 |
| 880015 | 303 | 22687 | 2025-01-01 | DEL | 14 |

… (5,611 more rows in the original file)

**Table: revenue\_budget** (72 rows)

| plant\_code | budget\_month | budget\_amt |
|---|---|---|
| DEC | 2025-01 | 14750 |
| DEC | 2025-02 | 13950 |
| DEC | 2025-03 | 13950 |
| DEC | 2025-04 | 13950 |
| DEC | 2025-05 | 14750 |
| DEC | 2025-06 | 13950 |
| DEC | 2025-07 | 14750 |
| DEC | 2025-08 | 13950 |
| DEC | 2025-09 | 13950 |
| DEC | 2025-10 | 14750 |
| DEC | 2025-11 | 13950 |
| DEC | 2025-12 | 13950 |
| DEC | 2026-01 | 15250 |
| DEC | 2026-02 | 14450 |
| DEC | 2026-03 | 14450 |

… (57 more rows in the original file)

## submissions\_inbox.sql

[Open the file](inputs/submissions_inbox.sql) · SQL code, 5 KB

```
-- ==========================================================
-- QUERY LIBRARY SUBMISSIONS INBOX
-- Paste yours at the bottom. Say who you are, what it's for,
-- and how often you'd run it. Whoever has the quarterly review
-- will pick it up from here.
-- Cleared after the 2026-04-09 review (KI)
-- ==========================================================


-- ----------------------------------------------------------
-- Brittany Martin, 5/6/2026
-- Accounts that are down 10% or more on the same period last year.
-- The plant managers' meeting wants this each quarter, so quarterly.
-- I'd like to be able to change the 10% and pick a plant.
-- Closed accounts come out at -100%. That's fine, leave them in.
-- Accounts with nothing last year shouldn't show.
-- I left credit memos out because I wasn't sure how we handle them
-- in the library. Do whatever the standard is.
-- ----------------------------------------------------------
select c.cust_no, c.cust_name, c.plant,
  sum(case when h.inv_date between '2025-01-01' and '2025-03-31' then d.ext_amt else 0 end) as last_year,
  sum(case when h.inv_date between '2026-01-01' and '2026-03-31' then d.ext_amt else 0 end) as this_year
from inv_header h
join inv_detail d on d.inv_no = h.inv_no
join customer c on c.cust_no = h.cust_no
where h.inv_type = 'IN' and d.chg_code <> 'TX'
group by c.cust_no, c.cust_name, c.plant
having last_year > 0 and (this_year - last_year) / last_year <= -0.10
order by this_year - last_year;


-- ----------------------------------------------------------
-- Brittany Martin, 5/6/2026
-- Invoices 60+ days past due, for Margaret's collection calls. Weekly.
-- The aging one is by account and she needs the actual invoices.
-- She wants account, plant, invoice number, invoice date, due date,
-- days past due and the open amount, oldest first.
-- Open credits stay off this one, she works those separately.
-- She'd use it for one plant at a time or all, and sometimes
-- wants 45 or 90 days instead of 60. Put me down as owner.
-- ----------------------------------------------------------
select *
from ar_open o, customer c
where o.cust_no = c.cust_no
and julianday('2026-04-30') - julianday(o.due_date) >= 60
and o.open_amt > 0
order by o.due_date;


-- ----------------------------------------------------------
-- Omar Barnes, 6/24/2026 (written on v8)
-- New accounts and what we billed them in their first 90 days.
-- Monthly. I pick the accounts by start date. Peoria only here but
-- I want it for any plant.
-- Problem: accounts that started but haven't been billed yet drop
-- off the list. I want them to show with 0.
-- ----------------------------------------------------------
SELECT a.account_id, a.account_name, a.start_date, SUM(l.ext_amt) AS first_90
FROM account a
LEFT JOIN invoice_hdr h ON h.account_id = a.account_id
LEFT JOIN invoice_line l ON l.invoice_id = h.invoice_id
WHERE a.plant_code = 'PEO'
AND a.start_date BETWEEN '2026-04-01' AND '2026-06-30'
AND h.invoice_date < date(a.start_date, '+90 days')
GROUP BY a.account_id, a.account_name, a.start_date
ORDER BY a.start_date;


-- ----------------------------------------------------------
-- Kyle Ivanova, 6/25/2026 (written on v8)
-- Decatur missed stops, for the Monday call with the drivers. Weekly.
-- Skips and no-access for a date range, Decatur only so I'm not
-- scrolling past Peoria and Quincy to find them.
-- ----------------------------------------------------------
SELECT a.account_id, a.account_name, a.route_id, COUNT(*) AS missed
FROM route_stop s
JOIN account a ON a.account_id = s.account_id
WHERE s.stop_status IN ('SKP', 'NOA')
AND a.plant_code = 'DEC'
AND s.stop_date BETWEEN '2026-05-01' AND '2026-05-31'
GROUP BY a.account_id, a.account_name, a.route_id
ORDER BY missed DESC;


-- ----------------------------------------------------------
-- Kyle Ivanova, 6/30/2026 (written on v8)
-- Net revenue per delivered stop, by route, for the route
-- rebalancing work. Monthly. Any plant.
-- NOT RIGHT YET. The revenue is way higher than what the
-- library's revenue by route gives me for the same dates, and the
-- stop count is off too. Can you fix it before it goes in?
-- Would be nice to see stops and revenue next to the per-stop number.
-- ----------------------------------------------------------
SELECT r.plant_code, r.route_id, r.driver_name,
    COUNT(s.stop_id) AS stops,
    SUM(l.ext_amt) AS revenue,
    SUM(l.ext_amt) / COUNT(s.stop_id) AS revenue_per_stop
FROM route r
JOIN invoice_hdr h ON h.route_id = r.route_id
JOIN invoice_line l ON l.invoice_id = h.invoice_id
JOIN route_stop s ON s.route_id = r.route_id AND s.stop_status = 'DEL'
WHERE h.invoice_date BETWEEN '2026-05-01' AND '2026-05-31'
GROUP BY r.plant_code, r.route_id, r.driver_name
ORDER BY r.plant_code, r.route_id;
```

## texroute8\_reporting\_copy\_changes.pdf

[Open the file](inputs/texroute8_reporting_copy_changes.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Grandview Linen & Uniform Service  |  IT
Page 1
TexRoute 8: changes to the reporting copy
Curtis Chapman, IT  |  July 1, 2026  |  For the BI team and anyone else who queries the reporting copy
TexRoute 8 went live on Saturday, June 20, 2026. The vendor renamed most of the tables and columns and
changed how some values are stored. The nightly reporting copy has the new layout from June 22. The old
names are gone, and all history was converted, so there is only one layout to write for.
1. Tables and columns
Anything not listed kept its name.
Old table
New table
Columns renamed (old > new)
customer
account
cust_no > account_id
cust_name > account_name
plant > plant_code
route_no > route_id
start_dt > start_date
term_dt > close_date
term_rsn > close_reason
contract_end > contract_end_date
inv_header
invoice_hdr
inv_no > invoice_id
cust_no > account_id
route_no > route_id
inv_date > invoice_date
inv_type > invoice_type
(new) tax_amt
inv_detail
invoice_line
inv_no > invoice_id
item_no > item_id
chg_code > charge_code
item
item
item_no > item_id
descr > item_desc
prod_line > product_line
repl_cost > replacement_cost
route
route
route_no > route_id
plant > plant_code
driver > driver_name
stop_log
route_stop
stop_no > stop_id
route_no > route_id
cust_no > account_id
stop_min > stop_minutes
wearer
wearer
wearer_no > wearer_id
cust_no > account_id
start_dt > start_date
end_dt > end_date
garments > garments_assigned
ar_open
ar_open
inv_no > invoice_id
cust_no > account_id
inv_date > invoice_date
budget
revenue_budget
plant > plant_code
period > budget_month
rev_budget > budget_amt
(none)
plant
New table: plant_code, plant_name

--- page 2 of 2 ---
Grandview Linen & Uniform Service  |  IT
Page 2
2. Codes
Field
Old value > new value
plant_code
01 > PEO (Peoria), 02 > DEC (Decatur), 03 > QCY (Quincy)
account.status
A > ACTIVE, H > HOLD, T > CLOSED
invoice_type
IN > INV (invoice), CM > CRM (credit memo)
charge_code
RN > RENT (rental), LR > LOSS (loss and damage), EN > ENERGY (energy surcharge), PR >
PREP (garment prep), DS > SALE (direct sale). TX (sales tax) is gone, see below.
stop_status
D > DEL (delivered), S > SKP (skipped), N > NOA (no access)
3. Values that are stored differently
What
Before
Now
Credit memos
qty and ext_amt stored as positive numbers.
You had to flip the sign yourself.
qty and ext_amt stored as negative numbers,
so a plain sum nets them off.
Sales tax
Its own line on the invoice, charge code TX.
In invoice_hdr.tax_amt. There are no tax lines,
so ext_amt never includes tax.
Open-ended dates
customer.term_dt and wearer.end_dt held
9999-12-31 for accounts and wearers still with
us.
account.close_date and wearer.end_date are
NULL until there is a real date.
Budget month
Text, YYYYMM, such as 202605.
Text, YYYY-MM, such as 2026-05.
Open receivables
ar_open.open_amt includes tax, credits
negative.
No change.
All other dates are still text in YYYY-MM-DD form.
4. Sample copy and tie-out
rptcopy_v8_sample.db is a SQLite file with 96 accounts pulled from the new reporting copy, with everything
through June 30, 2026. Budget figures are scaled down to match. Use it to test. You cannot hurt anything.
Before we switched over, I ran three of the library queries on the old layout for the same 96 accounts. The
same queries on the new layout should give the same numbers.
Plant
REV-001 net
revenue, Apr 2026
REV-001 net
revenue, May
2026
RTE-001
scheduled stops,
Apr 1 to May 31
RTE-001 delivered
stops, Apr 1 to
May 31
GAR-002
wearers as of
May 31
Peoria
15,082.53
13,263.94
212
206
331
Decatur
13,097.85
12,933.76
182
174
328
Quincy
8,889.20
8,619.49
198
186
211
Total
37,069.58
34,817.19
592
566
870
```
