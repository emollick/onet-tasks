-- The line total follows by itself, in proportion to the price first agreed.
UPDATE order_line SET qty = :qty WHERE line_id = :line_id;
