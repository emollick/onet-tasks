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
