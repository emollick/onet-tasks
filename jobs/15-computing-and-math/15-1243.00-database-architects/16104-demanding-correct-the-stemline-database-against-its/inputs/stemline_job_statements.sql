-- Stemline scheduled job statements, as deployed. Exported from the scheduler 2026-10-09.
-- Login for each job is in the interface inventory.

-- J-01 Air waybill import -------------------------------------------------
CREATE TEMP TABLE awb_in (awb_no text, carrier_id smallint, flight_no text, flight_date date, origin_site text, boxes integer, arrived_at timestamptz);
\copy awb_in FROM 'awb_daily.csv' CSV HEADER
INSERT INTO inbound.shipment (awb_no, carrier_id, flight_no, flight_date, origin_site, boxes_manifested, arrived_at)
SELECT awb_no, carrier_id, flight_no, flight_date, origin_site, boxes, arrived_at FROM awb_in;

-- J-02 Handheld gateway ---------------------------------------------------
SELECT inbound.fn_record_scan($1, $2, $3, $4, $5, $6::timestamp);      -- site, device, device_seq, barcode, type, device clock
SELECT inbound.fn_open_exception($1, $2, $3);                          -- scan id from the call above, reason, note

-- J-03 AgroVista grower forecast (vendor package 7.2) ---------------------
TRUNCATE TABLE procure."GrowerForecast";
COPY procure."GrowerForecast" FROM STDIN WITH (FORMAT csv, HEADER true);

-- J-04 Bank exchange rates ------------------------------------------------
INSERT INTO ref.fx_rate (currency_code, rate_date, rate_to_usd, source) VALUES ($1, $2, $3, 'BANK-FIX');

-- J-05 Ledger posting -----------------------------------------------------
SELECT sales.fn_post_invoice(i.invoice_id)
  FROM sales.invoice i
 WHERE i.invoice_status = 'OPEN'
   AND i.invoice_date <= current_date
   AND round((SELECT sum(l.line_amount) FROM sales.invoice_line l WHERE l.invoice_id = i.invoice_id)::numeric + i.freight_amount::numeric, 2)
       = round(i.total_amount::numeric, 2);

-- J-06 Daily sales refresh ------------------------------------------------
REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_daily_sales;

-- J-07 Extract manifest ---------------------------------------------------
SELECT util.fn_run_extract('sales.invoice', 'invoice_date', current_date - 1, current_date);
SELECT util.fn_run_extract('sales.claim', 'opened_at', current_date - 1, current_date);
SELECT util.fn_run_extract('inbound.customs_entry', 'entry_date', current_date - 1, current_date);

-- J-08 Outbox sender ------------------------------------------------------
SELECT outbox_id, template_code, customer_id, body FROM notify.outbox WHERE sent_at IS NULL ORDER BY created_at LIMIT 500;
UPDATE notify.outbox SET sent_at = now() WHERE outbox_id = ANY ($1);

-- J-09 EDI intake and audit -----------------------------------------------
INSERT INTO etl.edi_message (partner_code, message_ref, payload, payload_sha256) VALUES ($1, $2, $3, $4);
SELECT edi_message_id FROM etl.edi_message
 WHERE encode(sha256(convert_to(payload::text, 'UTF8')), 'hex') <> payload_sha256;

-- P-01 Customer portal ----------------------------------------------------
SELECT set_config('app.customer_id', $1, false);
SELECT * FROM portal.v_order_status WHERE customer_id = $1 ORDER BY ship_on DESC LIMIT 50;
SELECT * FROM portal.v_invoice WHERE customer_id = $1 ORDER BY invoice_date DESC LIMIT 50;
SELECT portal.fn_submit_claim($1, $2, $3, $4);

-- L-01 Logger gateway -----------------------------------------------------
INSERT INTO coldchain.logger_message (logger_id, message_type, raw_text) VALUES ($1, $2, $3);
INSERT INTO coldchain.temp_reading (logger_id, reading_at, temp_c, humidity_pct) VALUES ($1, $2::timestamp, $3, $4);

-- L-02 Cold chain alert ---------------------------------------------------
SELECT serial_no, site_code, last_message_at FROM coldchain.v_silent_logger ORDER BY site_code;
