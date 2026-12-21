UPDATE orders
SET deliver_local = :deliver_local, pickup_local = :pickup_local
WHERE order_no = :order_no;
