/* ---------------------------------------------------------------------------
   LG-SQL02 / LGDW        Generate Scripts > schema [mart], stored procedures
   Scripted 2026-10-12 08:44 (Central) by dhernandez
   14 procedures, in name order. Called from SQL Agent, see job export.
   stg.* tables are filled by the SSIS package LGDW_Stage.dtsx.
   --------------------------------------------------------------------------- */
USE [LGDW]
GO

/* =========================================================================
   mart.usp_audit_end
   ========================================================================= */
CREATE PROCEDURE mart.usp_audit_end
    @audit_id bigint, @ins int, @upd int, @status char(1), @msg nvarchar(400) = NULL
AS
SET NOCOUNT ON;
UPDATE mart.etl_load_audit
   SET ended_ts = SYSDATETIME(), rows_inserted = @ins, rows_updated = @upd,
       status_cd = @status, error_msg = @msg
 WHERE audit_id = @audit_id;
GO

/* =========================================================================
   mart.usp_audit_start      status R = running, S = success, F = failed
   ========================================================================= */
CREATE PROCEDURE mart.usp_audit_start
    @proc varchar(60), @audit_id bigint OUTPUT
AS
SET NOCOUNT ON;
INSERT mart.etl_load_audit (proc_name, started_ts, status_cd)
VALUES (@proc, SYSDATETIME(), 'R');
SET @audit_id = SCOPE_IDENTITY();
GO

/* =========================================================================
   mart.usp_load_agg_grower_month
   2024-04-15 PV  created, for the monthly grower packet
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_agg_grower_month
    @month_key int
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_agg_grower_month', @a OUTPUT;

DELETE mart.agg_grower_month WHERE month_key = @month_key;

INSERT mart.agg_grower_month
      (month_key, grower_key, lots_received, cartons_received, gross_sales_amt, net_return_amt, load_ts)
SELECT @month_key, r.grower_key, COUNT(*), SUM(r.cartons),
       ISNULL(SUM(s.gross_sales_amt), 0), ISNULL(SUM(s.net_return_amt), 0), SYSDATETIME()
FROM   mart.fact_lot_receipt r
JOIN   mart.dim_date d                 ON d.date_key = r.receipt_date_key
LEFT JOIN mart.fact_lot_settlement s   ON s.lot_key = r.lot_key AND s.is_current = 1
WHERE  d.month_key = @month_key
GROUP BY r.grower_key;

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_bridge_lot_genealogy
   One row per parent lot / child lot on a repack ticket.
   2024-04-02 PV  created
   2026-04-19 PV  took it out of the nightly, it was running 40+ min and
                  pushing into the fact load. Now in LGDW_050_Weekly.
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_bridge_lot_genealogy
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_bridge_lot_genealogy', @a OUTPUT;

TRUNCATE TABLE mart.bridge_lot_genealogy;

INSERT mart.bridge_lot_genealogy
      (parent_lot_key, child_lot_key, repack_date_key, repack_no, cartons_used, alloc_pct, load_ts)
SELECT p.lot_key,
       c.lot_key,
       CONVERT(int, CONVERT(char(8), k.repack_ts, 112)),
       k.repack_no,
       k.cartons_used,
       CAST(k.cartons_used AS decimal(18,6))
            / SUM(k.cartons_used) OVER (PARTITION BY k.new_lot_no),
       SYSDATETIME()
FROM   stg.repack_input k                 -- full history, not windowed
JOIN   mart.dim_lot p ON p.lot_no = k.source_lot_no
JOIN   mart.dim_lot c ON c.lot_no = k.new_lot_no;

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_dim_customer                     overwrite, no history
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_dim_customer
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_dim_customer', @a OUTPUT;

MERGE mart.dim_customer AS t
USING stg.customer      AS s ON t.customer_no = s.cust_no
WHEN MATCHED AND EXISTS (SELECT s.cust_name, s.cust_class, s.city, s.state_cd, s.terms_cd, s.active_flag
                         EXCEPT
                         SELECT t.customer_name, t.customer_class, t.city, t.state_cd, t.credit_terms, t.active_flag)
    THEN UPDATE SET customer_name = s.cust_name, customer_class = s.cust_class, city = s.city,
                    state_cd = s.state_cd, credit_terms = s.terms_cd, active_flag = s.active_flag,
                    load_ts = SYSDATETIME()
WHEN NOT MATCHED BY TARGET
    THEN INSERT (customer_no, customer_name, customer_class, city, state_cd, credit_terms, active_flag, load_ts)
         VALUES (s.cust_no, s.cust_name, s.cust_class, s.city, s.state_cd, s.terms_cd, s.active_flag, SYSDATETIME());

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, NULL, 'S';
GO

/* =========================================================================
   mart.usp_load_dim_grower
   History on region, contract type, commission %, pay currency.
   Name / contact / bank / tax id / QC program are just overwritten.
   2024-04-02 PV  created
   2025-08-11 PV  added qc_program_cd
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_dim_grower
AS
SET NOCOUNT ON;
DECLARE @a bigint, @ins int, @upd int;
EXEC mart.usp_audit_start 'usp_load_dim_grower', @a OUTPUT;

SELECT s.*,
       HASHBYTES('SHA2_256', CONCAT_WS('|', s.region_cd, s.contract_type, s.commission_pct, s.pay_currency)) AS h
INTO   #g
FROM   stg.grower s;

/* overwrite columns */
UPDATE d
   SET grower_name    = s.grower_name,
       contact_name   = s.contact_name,
       contact_mobile = s.contact_mobile,
       tax_id         = s.tax_id,
       bank_clabe     = s.bank_clabe,
       qc_program_cd  = s.qc_program_cd,
       load_ts        = SYSDATETIME()
FROM   mart.dim_grower d
JOIN   #g s ON s.grower_id = d.grower_id
WHERE  d.is_current = 1
  AND  EXISTS (SELECT s.grower_name, s.contact_name, s.contact_mobile, s.tax_id, s.bank_clabe, s.qc_program_cd
               EXCEPT
               SELECT d.grower_name, d.contact_name, d.contact_mobile, d.tax_id, d.bank_clabe, d.qc_program_cd);
SET @upd = @@ROWCOUNT;

/* close the old version ... */
UPDATE d
   SET eff_to = s.terms_eff_date, is_current = 0
FROM   mart.dim_grower d
JOIN   #g s ON s.grower_id = d.grower_id
WHERE  d.is_current = 1 AND d.row_hash <> s.h;

/* ... and open the new one (also picks up brand new growers) */
INSERT mart.dim_grower
      (grower_id, grower_name, contact_name, contact_mobile, tax_id, bank_clabe, region_cd, contract_type,
       commission_pct, pay_currency, qc_program_cd, eff_from, eff_to, is_current, row_hash, load_ts)
SELECT s.grower_id, s.grower_name, s.contact_name, s.contact_mobile, s.tax_id, s.bank_clabe, s.region_cd,
       s.contract_type, s.commission_pct, s.pay_currency, s.qc_program_cd, s.terms_eff_date, '9999-12-31', 1, s.h,
       SYSDATETIME()
FROM   #g s
WHERE  NOT EXISTS (SELECT 1 FROM mart.dim_grower d WHERE d.grower_id = s.grower_id AND d.is_current = 1);
SET @ins = @@ROWCOUNT;

EXEC mart.usp_audit_end @a, @ins, @upd, 'S';
GO

/* =========================================================================
   mart.usp_load_dim_item                         overwrite, no history
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_dim_item
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_dim_item', @a OUTPUT;

MERGE mart.dim_item AS t
USING stg.item      AS s ON t.item_cd = s.item_cd
WHEN MATCHED AND EXISTS (SELECT s.commodity, s.variety, s.pack_desc, s.size_cd, s.net_lb, s.organic_yn, s.active_flag
                         EXCEPT
                         SELECT t.commodity, t.variety, t.pack_style, t.size_cd, t.net_lb_per_carton,
                                CASE t.organic_flag WHEN 1 THEN 'Y' ELSE 'N' END, t.active_flag)
    THEN UPDATE SET commodity = s.commodity, variety = s.variety, pack_style = s.pack_desc, size_cd = s.size_cd,
                    net_lb_per_carton = s.net_lb, organic_flag = CASE s.organic_yn WHEN 'Y' THEN 1 ELSE 0 END,
                    active_flag = s.active_flag, load_ts = SYSDATETIME()
WHEN NOT MATCHED BY TARGET
    THEN INSERT (item_cd, commodity, variety, pack_style, size_cd, net_lb_per_carton, organic_flag, active_flag, load_ts)
         VALUES (s.item_cd, s.commodity, s.variety, s.pack_desc, s.size_cd, s.net_lb,
                 CASE s.organic_yn WHEN 'Y' THEN 1 ELSE 0 END, s.active_flag, SYSDATETIME());

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, NULL, 'S';
GO

/* =========================================================================
   mart.usp_load_dim_lot
   Received lots (R) and repack lots (P) together. Overwrite.
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_dim_lot
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_dim_lot', @a OUTPUT;

WITH src AS (
    SELECT r.lot_no, 'R' AS lot_type, r.grower_id, r.item_cd, r.facility_cd, r.pallets AS pallets_in,
           r.coo_cd, r.lot_status, r.rcv_ts AS opened_ts, r.closed_ts
    FROM   stg.receipt r
    WHERE  r.rcv_status = 'C'
    UNION ALL
    SELECT h.new_lot_no, 'P', NULL, h.item_cd, h.facility_cd, NULL,
           h.coo_cd, h.lot_status, h.repack_ts, h.closed_ts
    FROM   stg.repack_header h
)
MERGE mart.dim_lot AS t
USING (SELECT s.*, ISNULL(i.item_key, -1) AS item_key, ISNULL(f.facility_key, -1) AS facility_key
       FROM src s
       LEFT JOIN mart.dim_item     i ON i.item_cd     = s.item_cd
       LEFT JOIN mart.dim_facility f ON f.facility_cd = s.facility_cd) AS s
   ON t.lot_no = s.lot_no
WHEN MATCHED AND (t.status_cd <> s.lot_status OR ISNULL(t.closed_ts,'19000101') <> ISNULL(s.closed_ts,'19000101'))
    THEN UPDATE SET status_cd = s.lot_status, closed_ts = s.closed_ts, load_ts = SYSDATETIME()
WHEN NOT MATCHED BY TARGET
    THEN INSERT (lot_no, lot_type, grower_id, item_key, facility_key, pallets_in, coo_cd, status_cd, opened_ts, closed_ts, load_ts)
         VALUES (s.lot_no, s.lot_type, s.grower_id, s.item_key, s.facility_key, s.pallets_in, s.coo_cd, s.lot_status,
                 s.opened_ts, s.closed_ts, SYSDATETIME());

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, NULL, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_lot_inventory_daily
   Nightly picture of what's in the coolers. Safe to rerun same day.
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_lot_inventory_daily
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int, @dk int = CONVERT(int, CONVERT(char(8), SYSDATETIME(), 112));
EXEC mart.usp_audit_start 'usp_load_fact_lot_inventory_daily', @a OUTPUT;

DELETE mart.fact_lot_inventory_daily WHERE snapshot_date_key = @dk;

INSERT mart.fact_lot_inventory_daily
      (snapshot_date_key, lot_key, facility_key, item_key, cartons_on_hand, cartons_committed, days_in_house, load_ts)
SELECT @dk, l.lot_key, l.facility_key, l.item_key, v.on_hand_ctn, v.committed_ctn, v.age_days, SYSDATETIME()
FROM   stg.inventory v
JOIN   mart.dim_lot l ON l.lot_no = v.lot_no
WHERE  v.on_hand_ctn > 0;

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_lot_receipt
   One row per received lot. Insert only, lots already here are left alone.
   2024-04-02 PV  created. LEFT JOIN to QC so lots with no inspection still load.
   2025-03-10 PV  leave out voided inspections (Sharon)
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_lot_receipt
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_fact_lot_receipt', @a OUTPUT;

INSERT mart.fact_lot_receipt
      (lot_key, grower_key, item_key, facility_key, receipt_date_key, receipt_ts, entry_no, pallets, cartons,
       net_lb, qc_result_cd, qc_score, pulp_temp_f, late_flag, load_ts)
SELECT l.lot_key,
       ISNULL(g.grower_key, -1),
       ISNULL(i.item_key, -1),
       ISNULL(f.facility_key, -1),
       CONVERT(int, CONVERT(char(8), r.rcv_ts, 112)),
       r.rcv_ts,
       r.entry_no,
       r.pallets,
       r.cartons,
       r.cartons * i.net_lb_per_carton,
       q.result_cd,
       q.score,
       r.pulp_temp_f,
       CASE WHEN DATEDIFF(MINUTE, r.appt_ts, r.rcv_ts) > 60 THEN 1 ELSE 0 END,
       SYSDATETIME()
FROM        stg.receipt        r
JOIN        mart.dim_lot       l ON l.lot_no      = r.lot_no
LEFT JOIN   mart.dim_item      i ON i.item_cd     = r.item_cd
LEFT JOIN   mart.dim_facility  f ON f.facility_cd = r.facility_cd
LEFT JOIN   mart.dim_grower    g ON g.grower_id   = r.grower_id
                                AND CAST(r.rcv_ts AS date) >= g.eff_from
                                AND CAST(r.rcv_ts AS date) <  g.eff_to
LEFT JOIN   stg.qc_inspection  q ON q.lot_no      = r.lot_no      -- not every lot gets inspected
WHERE  r.rcv_status = 'C'
  AND  q.result_cd <> 'V'
  AND  NOT EXISTS (SELECT 1 FROM mart.fact_lot_receipt x WHERE x.lot_key = l.lot_key);

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_lot_settlement
   2024-04-02 PV  created
   2024-11-20 PV  restatements: back out the old version, post the new one
   2025-06-02 PV  traced_sales_amt added (Denise wants to see that the
                  shipments behind a lot add up to what we settled on)
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_lot_settlement
AS
SET NOCOUNT ON;
DECLARE @a bigint, @ins int = 0, @upd int = 0;
EXEC mart.usp_audit_start 'usp_load_fact_lot_settlement', @a OUTPUT;

/* 1. posted versions we have not seen yet */
SELECT s.*, l.lot_key
INTO   #new
FROM   stg.settlement s
JOIN   mart.dim_lot l ON l.lot_no = s.lot_no
WHERE  s.status_cd = 'P'
  AND  NOT EXISTS (SELECT 1 FROM mart.fact_lot_settlement f
                   WHERE f.settlement_no = s.settlement_no AND f.version_no = s.version_no AND f.row_type = 'S');

BEGIN TRAN;

/* 2. back out the version being replaced: same row, signs flipped, dated the day of the restatement */
INSERT mart.fact_lot_settlement
      (settlement_no, version_no, row_type, lot_key, grower_key, settle_date_key, paid_date_key, cartons_settled,
       gross_sales_amt, total_charges_amt, net_return_amt, fx_rate, net_return_mxn, traced_sales_amt,
       restate_reason_cd, is_current, load_ts)
SELECT f.settlement_no, f.version_no, 'R', f.lot_key, f.grower_key,
       CONVERT(int, CONVERT(char(8), n.settle_date, 112)), NULL, -f.cartons_settled,
       -f.gross_sales_amt, -f.total_charges_amt, -f.net_return_amt, f.fx_rate, -f.net_return_mxn, -f.traced_sales_amt,
       n.restate_reason, 0, SYSDATETIME()
FROM   mart.fact_lot_settlement f
JOIN   #new n ON n.settlement_no = f.settlement_no
WHERE  f.is_current = 1 AND f.version_no < n.version_no;
SET @ins += @@ROWCOUNT;

UPDATE f SET is_current = 0
FROM   mart.fact_lot_settlement f
JOIN   #new n ON n.settlement_no = f.settlement_no
WHERE  f.is_current = 1 AND f.version_no < n.version_no;

/* 3. the new version */
INSERT mart.fact_lot_settlement
      (settlement_no, version_no, row_type, lot_key, grower_key, settle_date_key, paid_date_key, cartons_settled,
       gross_sales_amt, total_charges_amt, net_return_amt, fx_rate, net_return_mxn, traced_sales_amt,
       restate_reason_cd, is_current, load_ts)
SELECT n.settlement_no, n.version_no, 'S', n.lot_key,
       ISNULL(g.grower_key, -1),
       CONVERT(int, CONVERT(char(8), n.settle_date, 112)),
       NULL,
       n.cartons, n.gross_amt, n.charges_amt, n.net_amt,
       CASE WHEN g.pay_currency = 'MXN' THEN fx.fix_rate END,
       CASE WHEN g.pay_currency = 'MXN' THEN ROUND(n.net_amt * fx.fix_rate, 2) END,
       ISNULL(own.amt, 0) + ISNULL(rp.amt, 0),
       n.restate_reason, 1, SYSDATETIME()
FROM   #new n
LEFT JOIN mart.dim_grower g ON g.grower_id = n.grower_id AND g.is_current = 1
OUTER APPLY (SELECT TOP (1) x.fix_rate
             FROM   mart.ref_fx_rate x
             WHERE  x.from_ccy = 'USD' AND x.to_ccy = 'MXN' AND x.rate_date <= n.settle_date
             ORDER BY x.rate_date DESC) fx
OUTER APPLY (SELECT SUM(sl.net_sales_amt) AS amt              -- shipped straight off the lot
             FROM   mart.fact_shipment_line sl
             WHERE  sl.lot_key = n.lot_key) own
OUTER APPLY (SELECT SUM(sl.net_sales_amt * b.alloc_pct) AS amt -- shipped after repack
             FROM   mart.bridge_lot_genealogy b
             JOIN   mart.fact_shipment_line sl ON sl.lot_key = b.child_lot_key
             WHERE  b.parent_lot_key = n.lot_key) rp;
SET @ins += @@ROWCOUNT;

COMMIT;

/* 4. pay date comes through later, from the Friday run */
UPDATE f
   SET paid_date_key = CONVERT(int, CONVERT(char(8), s.paid_date, 112))
FROM   mart.fact_lot_settlement f
JOIN   stg.settlement s ON s.settlement_no = f.settlement_no AND s.version_no = f.version_no
WHERE  f.row_type = 'S' AND f.paid_date_key IS NULL AND s.paid_date IS NOT NULL;
SET @upd = @@ROWCOUNT;

EXEC mart.usp_audit_end @a, @ins, @upd, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_settlement_charge
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_settlement_charge
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_fact_settlement_charge', @a OUTPUT;

INSERT mart.fact_settlement_charge
      (settlement_key, line_no, charge_type_key, rate_pct, basis_amt, charge_amt, load_ts)
SELECT f.settlement_key, c.line_no, t.charge_type_key,
       CASE WHEN c.charge_cd = 'COMM' THEN c.rate END,
       c.basis_amt, c.charge_amt, SYSDATETIME()
FROM   stg.settlement_charge c
JOIN   mart.fact_lot_settlement f ON f.settlement_no = c.settlement_no
                                 AND f.version_no    = c.version_no
                                 AND f.row_type      = 'S'
JOIN   mart.dim_charge_type t     ON t.charge_cd     = c.charge_cd
WHERE  NOT EXISTS (SELECT 1 FROM mart.fact_settlement_charge x
                   WHERE x.settlement_key = f.settlement_key AND x.line_no = c.line_no);

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO

/* =========================================================================
   mart.usp_load_fact_shipment_line
   Invoiced lines. Credits keep moving for a while after invoicing.
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_fact_shipment_line
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_fact_shipment_line', @a OUTPUT;

MERGE mart.fact_shipment_line AS t
USING (SELECT s.ship_no, s.line_no, l.lot_key,
              ISNULL(c.customer_key, -1) AS customer_key,
              ISNULL(i.item_key, -1)     AS item_key,
              ISNULL(f.facility_key, -1) AS facility_key,
              CONVERT(int, CONVERT(char(8), s.order_date, 112)) AS order_date_key,
              CONVERT(int, CONVERT(char(8), s.ship_ts, 112))    AS ship_date_key,
              s.cartons, s.price, ROUND(s.cartons * s.price, 2) AS sales_amt, ISNULL(s.credit_amt, 0) AS credit_amt
       FROM   stg.shipment_line s
       JOIN   mart.dim_lot           l ON l.lot_no      = s.lot_no
       LEFT JOIN mart.dim_customer   c ON c.customer_no = s.cust_no
       LEFT JOIN mart.dim_item       i ON i.item_cd     = s.item_cd
       LEFT JOIN mart.dim_facility   f ON f.facility_cd = s.facility_cd
       WHERE  s.line_status = 'I') AS s
   ON t.shipment_no = s.ship_no AND t.line_no = s.line_no
WHEN MATCHED AND t.credit_amt <> s.credit_amt
    THEN UPDATE SET credit_amt = s.credit_amt, update_ts = SYSDATETIME()
WHEN NOT MATCHED BY TARGET
    THEN INSERT (shipment_no, line_no, lot_key, customer_key, item_key, facility_key, order_date_key, ship_date_key,
                 cartons, unit_price, sales_amt, credit_amt, load_ts)
         VALUES (s.ship_no, s.line_no, s.lot_key, s.customer_key, s.item_key, s.facility_key, s.order_date_key,
                 s.ship_date_key, s.cartons, s.price, s.sales_amt, s.credit_amt, SYSDATETIME());

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, NULL, 'S';
GO

/* =========================================================================
   mart.usp_load_ref_fx_rate
   2024-04-02 PV  created
   ========================================================================= */
CREATE PROCEDURE mart.usp_load_ref_fx_rate
AS
SET NOCOUNT ON;
DECLARE @a bigint, @n int;
EXEC mart.usp_audit_start 'usp_load_ref_fx_rate', @a OUTPUT;

INSERT mart.ref_fx_rate (rate_date, from_ccy, to_ccy, fix_rate, source_cd, load_ts)
SELECT s.fix_date, 'USD', 'MXN', s.fix_rate, 'BANXICO', SYSDATETIME()
FROM   stg.banxico_fix s
WHERE  NOT EXISTS (SELECT 1 FROM mart.ref_fx_rate x
                   WHERE x.rate_date = s.fix_date AND x.from_ccy = 'USD' AND x.to_ccy = 'MXN');

SET @n = @@ROWCOUNT;
EXEC mart.usp_audit_end @a, @n, 0, 'S';
GO
/* end of script - 14 procedures */
