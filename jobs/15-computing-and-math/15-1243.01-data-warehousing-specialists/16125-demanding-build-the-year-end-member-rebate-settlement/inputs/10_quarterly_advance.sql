-- 10_quarterly_advance.sql
-- Quarterly rebate advance, one row per member per supplier.  A. Burns 2024-08, last change 2025-09-12
-- Params: program_year, quarter (Q1|Q2|Q3), q_from, q_to (q_to is the first day AFTER the quarter), as_of
-- Run:    python run_rules.py --db sacriver_dw.db --set program_year=2026 --set quarter=Q3 ^
--             --set q_from=2025-12-01 --set q_to=2026-03-01 --set as_of=2026-03-20 10_quarterly_advance.sql
-- No advance is paid on Q4 or on Ozark Crest. Rates: rule_advance_rate.

DELETE FROM fact_advance
 WHERE program_year = {{program_year}} AND quarter = '{{quarter}}' AND status = 'DRAFT';

INSERT INTO fact_advance (program_year, quarter, supplier_id, member_id, purchases, advance_amount, status)
SELECT {{program_year}}, '{{quarter}}', p.supplier_id, s.member_id,
       ROUND(SUM(p.ext_amount), 2),
       ROUND(SUM(p.ext_amount) * r.rate, 2),
       'DRAFT'
  FROM fact_purchase p
  JOIN dim_store s ON s.store_key = p.store_key
  JOIN dim_item  i ON i.item_key  = p.item_key
  JOIN rule_advance_rate r ON r.supplier_id = p.supplier_id
                          AND r.eff_from <= '{{q_from}}' AND '{{q_from}}' < r.eff_to
 WHERE p.doc_date >= '{{q_from}}' AND p.doc_date < '{{q_to}}'
   AND p.load_date <= '{{as_of}}'
   AND i.program_class = 'STD'
 GROUP BY p.supplier_id, s.member_id
HAVING SUM(p.ext_amount) > 0;
