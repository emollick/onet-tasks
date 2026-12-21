-- report_test.sql - the family report, as the selection app runs it. Read-only. Used by steps 10, 23 and 26 on db03.
SELECT array_agg(pm.marker_id ORDER BY pm.marker_id) AS m FROM geno.panel_marker pm JOIN geno.panel p USING (panel_id) WHERE p.panel_code='PF1200' \gset
SET ROLE pfg_select;
EXPLAIN (ANALYZE, BUFFERS)
SELECT sample_id, marker_id, gt FROM geno.geno_call
 WHERE load_year = 2026 AND family_id = ANY ('{58113,58114,58117,58120,58121,58126,58131,58140}'::int[]) AND marker_id = ANY (:'m'::int[]);
