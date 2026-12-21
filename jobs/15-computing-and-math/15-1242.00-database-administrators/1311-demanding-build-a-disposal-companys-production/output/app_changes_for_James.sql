-- app_changes_for_James.sql
-- What changed from pilot_schema.sql, and the exact SQL to put in the release you freeze August 14.
-- Every statement in the pilot's statement list still runs as it is, so nothing below can stop
-- you going live. A, B and C are slow or wrong at full size if left alone.
--
-- ============================ STATEMENTS TO CHANGE =================================

-- A. Alarm detail. Was: SELECT ... FROM telemetry_reading WHERE reading_id = $1
--    There is no index on reading_id alone any more. Use the two values alarm_event already has:
SELECT reading_ts, value, quality
FROM telemetry_reading
WHERE tag_id = $1            -- alarm_event.tag_id
  AND reading_ts = $2;       -- alarm_event.raised_at, unrounded
--    May return no row: pump, tank and battery readings are kept 90 days, alarms for good.
--    Please show "reading no longer kept" and not an error.

-- B. Latest reading for one tag. Was: WHERE tag_id = $1 ORDER BY reading_ts DESC LIMIT $2
--    Two time limits keep it to the current month and stop a future-dated reading from a bad clock
--    sitting on the screen for ever. Work the two times out in the app ($2 = ten days ago,
--    $3 = ten minutes from now) and pass them in; written with now() in the SQL it has to plan
--    against every month and takes 10 ms instead of 0.2.
SELECT reading_id, tag_id, reading_ts, value, quality
FROM telemetry_reading
WHERE tag_id = $1
  AND reading_ts >  $2
  AND reading_ts <= $3
ORDER BY reading_ts DESC
LIMIT $4;

-- C. Latest reading for every tag. Same two times ($1, $2) inside the LATERAL:
SELECT t.tag_id, t.site_code, t.description, r.reading_ts, r.value, r.quality
FROM tag t
LEFT JOIN LATERAL (
    SELECT reading_ts, value, quality
    FROM telemetry_reading
    WHERE tag_id = t.tag_id
      AND reading_ts >  $1
      AND reading_ts <= $2
    ORDER BY reading_ts DESC
    LIMIT $3) r ON true
WHERE t.status = $4
ORDER BY t.site_code, t.tag_id;

-- Leave alone: dispatch board, heartbeat, ticket search, trend chart, ticket photos,
-- completeness count, invoices, all INSERTs.
--
-- ================================ WHAT CHANGED =====================================
-- All table and column names are the pilot's.
-- 1. Every "timestamp" is now "timestamptz". Keep sending the offset. Values come back with an
--    offset (2026-09-01 14:05:10-05), so check anything that parses them as text. The database
--    default is America/Chicago; if your driver sets its own session time zone from the host
--    (JDBC does), run the app hosts on Central or set it on connect.
-- 2. telemetry_reading: partitioned by month. Primary key is now (tag_id, reading_ts). No index on
--    reading_id or tag_id alone. reading_id is still filled in. quality, gateway_seq and
--    is_backfill allow NULL. Column order is different, which only matters to SELECT *.
-- 3. ticket_photo: partitioned by month on a new column, stored_at (server clock, defaulted; leave
--    it out of your INSERT). Primary key is (photo_id, stored_at). Old months are emptied once
--    they are on the NAS, so "photo archived, call the office" will start to appear: not before
--    2028 on present numbers. The NAS path is in dba.photo_archive by ticket_no if you ever
--    want to show it.
-- 4. run_ticket.ticket_no has COLLATE "C", so LIKE 'BWD-26-0%' uses its index. New index on arrived_at.
-- 5. dispatch_queue: only the primary key is left; heartbeat_at and status are not indexed.
-- 6. well_site and tag also hold the ten planned sites (status 'planned') and four retired tags.
--    Filter on status = 'active' anywhere they should not show. The site list has no filter today.
-- 7. A connection that sits idle inside an open transaction for 10 minutes is closed by the server.
--    LISTEN and idle pool connections are not affected.
-- 8. Retention uses TRUNCATE on old partitions. Nothing in the app needs to know.
