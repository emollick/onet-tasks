-- A customer number that was merged goes to the account it is part of now.
INSERT INTO orders (cust_no, venue_id, status, deliver_local, pickup_local, created_utc)
VALUES (coalesce((SELECT account_no FROM old_customer WHERE cust_no = :cust_no), :cust_no),
        :venue_id, 'quote', :deliver_local, :pickup_local, datetime(:created_utc))
RETURNING order_no;
