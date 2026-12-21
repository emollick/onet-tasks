-- Never refused for want of stock. If it leaves a job short, oversold.sql shows it.
INSERT INTO stock_log (log_date, sku, kind, qty, back_date)
VALUES (:out_date, :sku, 'REPAIR', :qty, :back_date);
