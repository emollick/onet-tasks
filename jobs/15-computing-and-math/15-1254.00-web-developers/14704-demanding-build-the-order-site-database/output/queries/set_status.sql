UPDATE orders
SET status = :status,
    hold_until_utc = CASE WHEN :status = 'hold' THEN datetime(:hold_until_utc) END
WHERE order_no = :order_no;
