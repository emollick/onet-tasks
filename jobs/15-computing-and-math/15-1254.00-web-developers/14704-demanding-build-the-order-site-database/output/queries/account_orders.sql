-- Orders for every company this person books for.
SELECT o.order_no, a.company, o.status, o.deliver_local, o.pickup_local, t.total_cents
FROM login g
JOIN account a     ON a.login_id = g.login_id
JOIN orders o      ON o.cust_no = a.cust_no
JOIN order_total t ON t.order_no = o.order_no
WHERE g.email = lower(trim(:email))
ORDER BY o.deliver_local DESC, o.order_no DESC;
