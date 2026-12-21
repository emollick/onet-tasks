-- What we could hand over and leave alone for the whole time a new job needs it.
-- One row for every active item and kit. Kits are packed as they are today.
-- No rows come back if the venue or the dates cannot be read.
WITH
job AS MATERIALIZED (
    SELECT datetime(:as_of_utc) AS as_of,
           date(:as_of_utc, (
               SELECT z.offset_min FROM tz_offset z
               WHERE z.tz = 'America/Los_Angeles' AND z.utc_from <= datetime(:as_of_utc)
               ORDER BY z.utc_from DESC LIMIT 1) || ' minutes') AS today,
           datetime(:deliver_local, (-v.drive_min - 120 - (
               SELECT z.offset_min FROM tz_offset z
               WHERE z.tz = v.tz AND z.local_from <= :deliver_local
               ORDER BY z.utc_from DESC LIMIT 1)) || ' minutes') AS load_utc,
           datetime(:pickup_local, (v.drive_min - (
               SELECT z.offset_min FROM tz_offset z
               WHERE z.tz = v.tz AND z.local_from_late <= :pickup_local
               ORDER BY z.utc_from DESC LIMIT 1)) || ' minutes') AS back_utc
    FROM venue v
    WHERE v.venue_id = :venue_id
      AND datetime(:as_of_utc) IS NOT NULL
      AND :deliver_local = strftime('%Y-%m-%d %H:%M', :deliver_local)
      AND :pickup_local  = strftime('%Y-%m-%d %H:%M', :pickup_local)
      AND :pickup_local > :deliver_local),
need AS MATERIALIZED (
    SELECT i.sku, h.qty AS owned, j.load_utc AS off_utc,
           datetime(j.back_utc, c.turn_hours || ' hours') AS ready_utc
    FROM job j
    CROSS JOIN item i
    JOIN category c ON c.category = i.category
    JOIN on_hand h  ON h.sku = i.sku
    WHERE i.kind = 'item'),
used AS MATERIALIZED (
    SELECT u.sku, u.qty, max(u.off_utc, n.off_utc) AS off_utc, u.ready_utc,
           n.ready_utc AS need_until
    FROM need n
    JOIN in_use u ON u.sku = n.sku AND u.ready_utc > n.off_utc AND u.off_utc < n.ready_utc
    WHERE u.until_utc IS NULL OR u.until_utc > (SELECT as_of FROM job)),
moment AS (
    SELECT sku, at_utc, sum(delta) AS delta
    FROM (SELECT sku, off_utc AS at_utc, qty AS delta FROM used
          UNION ALL
          SELECT sku, ready_utc, -qty FROM used WHERE ready_utc < need_until)
    GROUP BY sku, at_utc),
peak AS (
    SELECT sku, max(level) AS qty
    FROM (SELECT sku, sum(delta) OVER (PARTITION BY sku ORDER BY at_utc) AS level
          FROM moment)
    GROUP BY sku),
free AS MATERIALIZED (
    SELECT n.sku, max(0, n.owned - coalesce(p.qty, 0)) AS qty
    FROM need n LEFT JOIN peak p ON p.sku = n.sku),
packed AS (
    SELECT k.kit_sku, k.part_sku, sum(k.qty) AS qty
    FROM kit_part k, job j
    WHERE j.today BETWEEN k.from_date AND k.to_date
    GROUP BY k.kit_sku, k.part_sku)
SELECT i.sku, i.name, i.category, i.kind,
       CASE i.kind
           WHEN 'item' THEN f.qty
           ELSE coalesce((SELECT min(pf.qty / p.qty)
                          FROM packed p JOIN free pf ON pf.sku = p.part_sku
                          WHERE p.kit_sku = i.sku), 0)
       END AS available,
       i.rate_cents
FROM job j
CROSS JOIN item i
LEFT JOIN free f ON f.sku = i.sku
WHERE i.active = 1 AND i.kind IN ('item', 'kit')
ORDER BY i.sku;
