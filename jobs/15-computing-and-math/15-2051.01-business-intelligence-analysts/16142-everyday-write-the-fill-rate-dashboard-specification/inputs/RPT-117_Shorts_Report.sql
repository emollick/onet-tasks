/* ------------------------------------------------------------------
   RPT-117  Shorts Report (weekly, Excel)
   Database:  EDW        Schema: sales
   Run:       Mondays by hand, results pasted into Shorts_Report.xlsx
   Sent to:   Supply Chain, Purchasing, DC managers, Contract Sales

   2021-11-02  C. Coleman   first version
   2022-06-14  T. Chavez    moved from OMS copy to EDW
   2023-02-27  T. Chavez    dropped credits (CR)
   2024-09-09  T. Chavez    ISNULL on sub_qty_shipped

   Tab 1 (Fill by DC) is query 1. The "Company" line on tab 1 is an
   Excel formula: =AVERAGE() of the three DC fill percents.
   Tab 2 (Shorts) is query 2.
------------------------------------------------------------------- */
DECLARE @wk_start date = '2026-06-28';
DECLARE @wk_end   date = '2026-07-04';

/* 1. Fill by DC */
SELECT  d.dc_cd,
        SUM(f.qty_ordered_final)                              AS ordered,
        SUM(f.qty_shipped + ISNULL(f.sub_qty_shipped, 0))     AS shipped,
        100.0 * SUM(f.qty_shipped + ISNULL(f.sub_qty_shipped, 0))
              / NULLIF(SUM(f.qty_ordered_final), 0)           AS fill_pct
FROM    sales.fact_order_line f
JOIN    sales.dim_dc d ON d.dc_id = f.dc_id
WHERE   f.invoice_date BETWEEN @wk_start AND @wk_end
  AND   f.order_type <> 'CR'
GROUP BY d.dc_cd
ORDER BY d.dc_cd;

/* 2. Shorts list */
SELECT  d.dc_cd, f.order_nbr, c.cust_name, i.item_nbr, i.item_desc,
        f.qty_ordered_final, f.qty_shipped, f.sub_qty_shipped,
        f.qty_ordered_final - f.qty_shipped
          - ISNULL(f.sub_qty_shipped, 0)                      AS short_qty,
        r.reason_short
FROM    sales.fact_order_line f
JOIN    sales.dim_dc d            ON d.dc_id    = f.dc_id
JOIN    sales.dim_customer c      ON c.cust_nbr = f.cust_nbr
JOIN    sales.dim_item i          ON i.item_nbr = f.item_nbr
LEFT JOIN sales.dim_short_reason r ON r.reason_cd = f.short_reason_cd
WHERE   f.invoice_date BETWEEN @wk_start AND @wk_end
  AND   f.order_type <> 'CR'
  AND   f.qty_ordered_final > f.qty_shipped + ISNULL(f.sub_qty_shipped, 0)
ORDER BY d.dc_cd, short_qty DESC;
