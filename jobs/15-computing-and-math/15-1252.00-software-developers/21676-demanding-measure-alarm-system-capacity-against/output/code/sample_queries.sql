-- sqlite3 ../capability.sqlite < sample_queries.sql
.headers on
.mode column

-- B-1 and B-2 month by month
SELECT * FROM v_b1_b2_by_month;

-- Each storm that took out 10% or more of our farms
SELECT * FROM v_regional_event;

-- August 27: calls on the trunk, minute by minute, and how many the carrier refused
SELECT substr(invite_at, 1, 16) AS minute_utc, MAX(lines_in_use) AS lines_in_use, COUNT(*) AS calls, SUM(sip_code = 503) AS refused
FROM v_trunk_load WHERE invite_at BETWEEN '2026-08-27 17:12' AND '2026-08-27 17:25' GROUP BY 1;

-- Lost messages, one row each
SELECT * FROM v_message_lost;

-- Harpers Ford farms by link and check-in, with the longest time to find a lost house
SELECT link, heartbeat_min, COUNT(DISTINCT farm) AS farms, COUNT(*) AS houses, ROUND(MAX(longest_min), 1) AS longest_min
FROM v_b5_house WHERE who = 'HFP' GROUP BY 1, 2;

-- Harpers Ford farms already on our books, with what each list says
SELECT p.farm_no, p.farm_name, f.farm_id, f.status, p.houses_stated AS their_houses,
       (SELECT COUNT(*) FROM house h WHERE h.farm_id = f.farm_id) AS our_houses
FROM prospect_farm p JOIN farm f ON f.farm_id = p.our_farm_id ORDER BY f.status, p.farm_no;

-- Phones that sit on many farms' lists
SELECT * FROM v_shared_phone ORDER BY farms DESC;

-- Every storm set-up that was modelled
SELECT scenario, lines, max_calls, b1_pct, b2_pct, calls_refused FROM sim_result;
