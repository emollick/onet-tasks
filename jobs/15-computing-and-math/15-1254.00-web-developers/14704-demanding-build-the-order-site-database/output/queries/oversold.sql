-- Every unbroken stretch, from :as_of_utc on, in which more of an item is
-- promised than we can send. A stretch already under way starts at :as_of_utc.
-- short_to_utc is NULL only if the shortage has no end (repairs with no date back).
WITH
used AS MATERIALIZED (
    SELECT sku, order_no, qty, max(off_utc, datetime(:as_of_utc)) AS off_utc, ready_utc
    FROM in_use
    WHERE ready_utc > datetime(:as_of_utc)
      AND (until_utc IS NULL OR until_utc > datetime(:as_of_utc))),
moment AS (
    SELECT sku, at_utc, sum(delta) AS delta
    FROM (SELECT sku, off_utc AS at_utc, qty AS delta FROM used
          UNION ALL
          SELECT sku, ready_utc, -qty FROM used)
    GROUP BY sku, at_utc),
level AS (
    SELECT sku, at_utc,
           sum(delta) OVER (PARTITION BY sku ORDER BY at_utc) AS qty,
           lead(at_utc) OVER (PARTITION BY sku ORDER BY at_utc) AS next_utc
    FROM moment),
short AS (
    SELECT l.sku, l.at_utc, l.next_utc, l.qty - h.qty AS qty,
           lag(l.next_utc) OVER (PARTITION BY l.sku ORDER BY l.at_utc) AS prev_end
    FROM level l JOIN on_hand h ON h.sku = l.sku
    WHERE l.qty > h.qty AND l.next_utc IS NOT NULL),
numbered AS (
    SELECT *, sum(prev_end IS NULL OR prev_end <> at_utc)
              OVER (PARTITION BY sku ORDER BY at_utc) AS stretch
    FROM short),
stretch AS (
    SELECT sku, min(at_utc) AS from_utc, max(next_utc) AS to_utc, max(qty) AS qty
    FROM numbered
    GROUP BY sku, stretch)
SELECT s.sku,
       strftime('%Y-%m-%d %H:%M', s.from_utc) AS short_from_utc,
       CASE WHEN s.to_utc < '9999' THEN strftime('%Y-%m-%d %H:%M', s.to_utc) END
           AS short_to_utc,
       s.qty AS short_qty,
       coalesce((SELECT group_concat(order_no)
                 FROM (SELECT DISTINCT u.order_no FROM used u
                       WHERE u.sku = s.sku AND u.order_no IS NOT NULL
                         AND u.off_utc < s.to_utc AND u.ready_utc > s.from_utc
                       ORDER BY u.order_no)), '') AS order_nos
FROM stretch s
ORDER BY s.from_utc, s.sku;
