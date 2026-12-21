-- srb_report_v3.sql   T. Lucas   2025-10-14
-- quarterly numbers for the client letter. v3: per-unit math moved in here, no more Excel step.
-- run:  sqlite3 -header -csv sbm_lab.sqlite ".param set :client 'PBM'" ".param set :round 'Q3-25'" ".read srb_report_v3.sql"

WITH tot16s AS (            -- total 16S copies per mL / g / cm2, mean of wells
  SELECT e.sample_id,
         e.extract_id,
         e.input_unit,
         AVG(q.copies_rxn * q.dilution / q.template_ul)
             * e.elution_ul / (e.input_amount * e.fraction_extracted) AS copies_per_unit
  FROM extraction e
  JOIN qpcr_result q ON q.extract_id = e.extract_id
  JOIN qpcr_run r    ON r.qrun_id = q.qrun_id
  WHERE r.assay = 'TBAC'
    AND r.status = 'complete'
    AND q.copies_rxn IS NOT NULL
  GROUP BY e.extract_id
),
guild AS (                  -- reads by group
  SELECT l.extract_id,
         l.reads_final,
         SUM(CASE WHEN t.class = 'Deltaproteobacteria' THEN c.reads ELSE 0 END) AS srb_reads,
         SUM(CASE WHEN t.genus LIKE 'Methano%'         THEN c.reads ELSE 0 END) AS mgn_reads
  FROM library l
  JOIN asv_count c    ON c.library_id = l.library_id
  JOIN asv_taxonomy t ON t.asv_id = c.asv_id AND t.ref_release = 'SILVA_132'
  WHERE l.qc_status = 'pass'
  GROUP BY l.library_id
)
SELECT p.tag,
       date(s.collected_at)                                     AS collected,
       s.matrix,
       g.reads_final                                            AS reads,
       ROUND(100.0 * g.srb_reads / g.reads_final, 2)            AS srb_pct_reads,
       t.copies_per_unit * g.srb_reads / g.reads_final          AS srb_copies,
       t.copies_per_unit * g.mgn_reads / g.reads_final          AS methanogen_copies,
       t.input_unit                                             AS per_unit
FROM sample s
JOIN sample_point p ON p.point_id = s.point_id
JOIN tot16s t       ON t.sample_id = s.sample_id
JOIN guild g        ON g.extract_id = t.extract_id
WHERE p.client_code = :client
  AND s.round_code  = :round
  AND s.sample_type = 'REG'
ORDER BY p.tag;
