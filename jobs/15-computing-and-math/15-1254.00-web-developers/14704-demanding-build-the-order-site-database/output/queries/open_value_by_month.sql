-- Out, confirmed and on hold, by the month of the delivery at the venue.
-- Holds past their time are left out, the same as report 14.
SELECT substr(o.deliver_local, 1, 7) AS month,
       count(*) AS orders,
       sum(t.total_cents) AS total_cents
FROM orders o
JOIN order_total t ON t.order_no = o.order_no
WHERE o.status IN ('out', 'confirmed')
   OR (o.status = 'hold' AND o.hold_until_utc > datetime(:as_of_utc))
GROUP BY month
ORDER BY month;
