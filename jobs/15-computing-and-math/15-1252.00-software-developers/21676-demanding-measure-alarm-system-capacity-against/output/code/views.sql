-- Views, and the farm_alarm table everything else is built on. Run once after loading.

-- Each message once (the gateway's own rule: controller, boot, seq).
CREATE VIEW v_message AS
SELECT m.*, h.farm_id, h.link,
       CASE WHEN m.kind = 'POWER' THEN h.power_delay_s ELSE h.other_delay_s END AS delay_s,
       strftime('%s', m.received_at) - strftime('%s', m.raised_at) AS transit_s
FROM alarm_message m JOIN house h USING (controller_id)
WHERE m.is_resend = 0;

-- Holes in a controller's message count. seq starts at 1 on each cold start and counts ALARM and
-- CLEAR only, so a hole is a message that never arrived. A message lost at the very end of a count,
-- with nothing after it yet, cannot be seen.
CREATE VIEW v_message_lost AS
SELECT * FROM (
  SELECT controller_id, farm_id, link, boot, seq AS seq_after_gap, received_at AS seen_at, kind AS next_kind, msg AS next_msg,
         seq - LAG(seq, 1, CASE WHEN boot_is_first THEN seq - 1 ELSE 0 END)
               OVER (PARTITION BY controller_id, boot ORDER BY seq) - 1 AS lost
  FROM (SELECT v.*, boot = MIN(boot) OVER (PARTITION BY controller_id) AS boot_is_first
        FROM v_message v))
WHERE lost > 0;

-- One row per farm alarm (Schedule B sense): all houses at a farm together, start of the condition =
-- controller time less the controller's delay, first house. Where the controller clock was dead, the
-- start is worked back from the arrival time less the usual travel time (2 s wired, 9 s cellular).
CREATE TABLE farm_alarm AS
WITH start AS (
  SELECT incident_id, MIN(farm_id) AS farm_id, MIN(link) AS link, MIN(kind) AS kind,
         MIN(delay_s) AS delay_s, COUNT(*) AS houses, MIN(received_at) AS first_received_at,
         MIN(strftime('%s', COALESCE(raised_at,
               datetime(received_at, CASE link WHEN 'cell' THEN '-9 seconds' ELSE '-2 seconds' END)))
             - delay_s) AS start_s,
         MAX(raised_at IS NULL) AS clock_was_dead
  FROM v_message WHERE msg = 'ALARM' AND incident_id IS NOT NULL GROUP BY incident_id),
fin AS (
  SELECT incident_id, MAX(raised_at) AS ended_at, MAX(received_at) AS closed_at
  FROM v_message WHERE msg = 'CLEAR' AND incident_id IS NOT NULL GROUP BY incident_id),
calls AS (
  SELECT d.incident_id, COUNT(*) AS calls, SUM(d.outcome = 'FAILED') AS calls_refused,
         MIN(d.started_at) AS first_call_at, MIN(d.ack_at) AS reached_at,
         -- Ring time comes from the carrier. Before the cutover there are no carrier records: a call
         -- that was not busy or failed is taken to ring 3 s after it started (the usual figure since).
         MIN(CASE WHEN t.cdr_id IS NOT NULL THEN t.ring_at
                  WHEN d.outcome NOT IN ('BUSY','FAILED') THEN datetime(d.started_at, '+3 seconds') END) AS first_ring_at,
         MAX(t.cdr_id IS NOT NULL) AS ring_measured
  FROM dial_attempt d LEFT JOIN trunk_call t USING (call_ref) GROUP BY d.incident_id)
SELECT s.incident_id, s.farm_id, s.link, s.kind, s.delay_s, s.houses, s.clock_was_dead,
       datetime(s.start_s, 'unixepoch') AS started_at,
       datetime(s.start_s + 3600 * o.offset_h, 'unixepoch') AS started_at_local,
       strftime('%Y-%m', s.start_s + 3600 * o.offset_h, 'unixepoch') AS month_local,
       s.first_received_at, f.ended_at, f.closed_at,
       strftime('%s', f.ended_at) - s.start_s AS lasted_s,
       strftime('%s', f.ended_at) - s.start_s >= 180 AS counts,      -- Schedule B section 2
       COALESCE(c.calls, 0) AS calls, COALESCE(c.calls_refused, 0) AS calls_refused,
       c.first_call_at, c.first_ring_at, c.reached_at, COALESCE(c.ring_measured, 0) AS ring_measured,
       strftime('%s', c.first_ring_at) - s.start_s AS to_first_ring_s,
       strftime('%s', c.reached_at) - s.start_s AS to_reached_s
FROM start s LEFT JOIN fin f USING (incident_id) LEFT JOIN calls c USING (incident_id)
JOIN utc_offset o ON datetime(s.start_s, 'unixepoch') >= o.from_utc AND datetime(s.start_s, 'unixepoch') < o.to_utc;
CREATE UNIQUE INDEX ix_fa ON farm_alarm (incident_id);
CREATE INDEX ix_fa_start ON farm_alarm (kind, started_at);

-- B-1 and B-2 by calendar month, every farm alarm that counts.
CREATE VIEW v_b1_b2_by_month AS
SELECT month_local, COUNT(*) AS farm_alarms,
       ROUND(100.0 * SUM(COALESCE(to_first_ring_s <= 180, 0)) / COUNT(*), 1) AS b1_pct,
       ROUND(100.0 * SUM(COALESCE(to_reached_s <= 600, 0)) / COUNT(*), 1) AS b2_pct,
       SUM(reached_at IS NULL) AS nobody_reached,
       MIN(ring_measured) AS ring_times_all_measured
FROM farm_alarm WHERE counts GROUP BY month_local;

-- Farms that lost power in the 60 minutes from each power alarm (first alarm of each farm).
CREATE VIEW v_power_60min AS
SELECT a.incident_id, a.started_at,
       (SELECT COUNT(DISTINCT b.farm_id) FROM farm_alarm b WHERE b.kind = 'POWER'
          AND b.started_at >= a.started_at AND b.started_at < datetime(a.started_at, '+60 minutes')) AS farms_60min
FROM farm_alarm a WHERE a.kind = 'POWER';

-- Regional events: every hour in which 10% or more of active farms lost power, and the power alarms in it.
CREATE TABLE regional_event_alarm AS
WITH hot AS (SELECT started_at FROM v_power_60min
             WHERE farms_60min >= 0.10 * (SELECT COUNT(*) FROM farm WHERE status = 'active'))
SELECT DISTINCT date(a.started_at_local) AS event_date, a.incident_id
FROM farm_alarm a JOIN hot h ON a.kind = 'POWER' AND a.started_at >= h.started_at
                            AND a.started_at < datetime(h.started_at, '+60 minutes');

CREATE VIEW v_regional_event AS
SELECT e.event_date, COUNT(DISTINCT a.farm_id) AS farms_in_event,
       (SELECT MAX(p.farms_60min) FROM v_power_60min p JOIN regional_event_alarm x USING (incident_id)
         WHERE x.event_date = e.event_date) AS farms_worst_60min,
       SUM(a.counts) AS farm_alarms,
       ROUND(100.0 * SUM(a.counts AND COALESCE(a.to_first_ring_s <= 180, 0)) / SUM(a.counts), 1) AS b1_pct,
       ROUND(100.0 * SUM(a.counts AND COALESCE(a.to_reached_s <= 600, 0)) / SUM(a.counts), 1) AS b2_pct,
       SUM(a.counts AND COALESCE(a.to_first_ring_s > 180, 1)) AS first_ring_late,
       MAX(a.to_first_ring_s) AS longest_first_ring_s, SUM(a.calls_refused) AS calls_refused
FROM regional_event_alarm e JOIN farm_alarm a USING (incident_id) GROUP BY e.event_date;

-- Calls holding a line at the moment each call reached the carrier. 503 = carrier refused it.
CREATE VIEW v_trunk_load AS
SELECT t.cdr_id, t.invite_at, t.sip_code, t.call_ref,
       (SELECT COUNT(*) FROM trunk_call b WHERE b.sip_code <> 503 AND b.invite_at <= t.invite_at
          AND b.invite_at > datetime(t.invite_at, '-1 hour') AND b.end_at > t.invite_at) AS lines_in_use
FROM trunk_call t;

-- B-4: messages that arrived and messages lost, by link, for the 12 months to the export.
CREATE VIEW v_b4_12_months AS
WITH edge AS (SELECT datetime(MAX(received_at), '-12 months') AS t FROM alarm_message)
SELECT h.link, COUNT(DISTINCT h.controller_id) AS houses,
       (SELECT COUNT(*) FROM v_message v, edge WHERE v.link = h.link AND v.received_at > edge.t) AS arrived,
       (SELECT COALESCE(SUM(l.lost), 0) FROM v_message_lost l, edge WHERE l.link = h.link AND l.seen_at > edge.t) AS lost
FROM house h JOIN farm f USING (farm_id) WHERE f.status = 'active' GROUP BY h.link;

-- B-5: longest time from losing a house to the first call, from the settings alone.
-- last check-in + missed x interval, then up to one sweep, the joining wait and one queue tick.
CREATE VIEW v_b5_rule AS
SELECT CAST((SELECT value FROM setting WHERE key = 'supervision.offline_after_missed') AS REAL) AS missed,
       CAST((SELECT value FROM setting WHERE key = 'supervision.sweep_min') AS REAL) AS sweep_min,
       (CAST((SELECT value FROM setting WHERE key = 'ingest.coalesce_s') AS REAL)
      + CAST((SELECT value FROM setting WHERE key = 'dispatch.poll_interval_s') AS REAL)) / 60 AS join_and_tick_min;
CREATE VIEW v_b5_house AS
SELECT 'ours' AS who, h.farm_id AS farm, h.house_no, h.link, h.heartbeat_min,
       r.missed * h.heartbeat_min + r.sweep_min + r.join_and_tick_min AS longest_min
FROM house h JOIN farm f USING (farm_id), v_b5_rule r WHERE f.status = 'active'
UNION ALL
SELECT p.customer, CAST(p.farm_no AS TEXT), p.house_no, p.link, p.heartbeat_min,
       r.missed * p.heartbeat_min + r.sweep_min + r.join_and_tick_min
FROM prospect_house p, v_b5_rule r;

-- A prospect's farms with what matters for capacity on one row each.
CREATE VIEW v_prospect_farm AS
SELECT f.*, h.link, h.houses, h.power_delay_s, h.heartbeat_min, c.contacts
FROM prospect_farm f
JOIN (SELECT customer, farm_no, MIN(link) AS link, COUNT(*) AS houses, MAX(power_delay_s) AS power_delay_s,
             MAX(heartbeat_min) AS heartbeat_min FROM prospect_house GROUP BY 1, 2) h USING (customer, farm_no)
JOIN (SELECT customer, farm_no, COUNT(*) AS contacts FROM prospect_contact GROUP BY 1, 2) c USING (customer, farm_no);

-- Phones that are on many farms' lists.
CREATE VIEW v_shared_phone AS
SELECT 'ours' AS who, phone, MIN(name) AS name, contact_no, COUNT(*) AS farms
FROM farm_contact JOIN farm USING (farm_id) WHERE status = 'active' GROUP BY phone, contact_no HAVING COUNT(*) > 1
UNION ALL
SELECT customer, phone, MIN(name), contact_no, COUNT(*) FROM prospect_contact
GROUP BY customer, phone, contact_no HAVING COUNT(*) > 1;
