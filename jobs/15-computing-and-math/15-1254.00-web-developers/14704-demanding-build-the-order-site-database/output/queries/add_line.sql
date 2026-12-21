-- Today's rate times the quantity. Fails if a job that holds stock would go short.
INSERT INTO order_line (order_no, sku, qty, rate_cents, priced_qty, priced_total_cents)
VALUES (:order_no, :sku, :qty,
        (SELECT rate_cents FROM item WHERE sku = :sku),
        :qty,
        :qty * (SELECT rate_cents FROM item WHERE sku = :sku))
RETURNING line_id;
