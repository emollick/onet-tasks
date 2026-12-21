-- Every line on the order. A line that was taken off is still here with qty 0.
SELECT l.line_id, l.sku, i.name, l.qty, l.rate_cents, l.line_total_cents
FROM order_line l
JOIN item i ON i.sku = l.sku
WHERE l.order_no = :order_no
ORDER BY l.line_id;
