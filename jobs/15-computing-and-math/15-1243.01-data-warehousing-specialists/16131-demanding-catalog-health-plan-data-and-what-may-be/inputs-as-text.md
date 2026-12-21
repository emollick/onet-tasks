# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bdw\_26.04\_code.sql

[Open the file](inputs/bdw_26.04_code.sql) · SQL code, 24 KB

```
-- ======================================================================
-- BDW (Benefits Data Warehouse)  release 26.04
-- Deployment script: views, functions, procedures      PostgreSQL 16
-- Tortue Benefit Administrators, LLC
-- Table DDL is run separately by the migration tool; see the catalog export.
-- Objects are in dependency order.  What runs, and when, is in job control.
-- ======================================================================


-- ----------------------------------------------------------------------
-- util.fn_mask         called by the extract engine for each outbound field,
--                      with mask_rule from the extract field list
-- ----------------------------------------------------------------------
CREATE OR REPLACE FUNCTION util.fn_mask(p_rule text, p_val text)
RETURNS text LANGUAGE sql IMMUTABLE AS $fn$
    SELECT CASE upper(p_rule)
             WHEN 'NONE'   THEN p_val
             WHEN 'LAST4'  THEN right(p_val, 4)
             WHEN 'ZIP3'   THEN left(p_val, 3)
             WHEN 'YYYY'   THEN left(p_val, 4)
             WHEN 'YYYYMM' THEN left(p_val, 7)
             WHEN 'HASH'   THEN md5(p_val)
           END;
$fn$;


-- ----------------------------------------------------------------------
-- core.v_elig_all      one eligibility stream for the member load
-- 2023-02-11 TR        created
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_elig_all AS
SELECT 'MED'            AS src_cd,
       e.grp_no,
       e.card_no,
       e.mbr_seq,
       e.sub_ssn,
       e.alt_id,
       e.last_nm,
       e.first_nm,
       e.mid_init,
       e.dob,
       e.sex_cd,
       e.rel_cd,
       e.addr1,
       e.addr2,
       e.city,
       e.st,
       e.zip,
       COALESCE(NULLIF(e.cell_ph, ''), e.home_ph) AS phone,
       e.email_addr,
       e.plan_cd,
       e.cov_tier,
       e.eff_dt,
       e.term_dt,
       e.term_rsn_cd,
       e.attr_1,
       e.attr_2,
       e.attr_3,
       e.chg_dt
FROM   stg.elig_med e
;


-- ----------------------------------------------------------------------
-- core.sp_load_dim_provider
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_dim_provider()
LANGUAGE plpgsql AS $$
BEGIN
    INSERT INTO core.dim_provider (npi, prov_nm, spec_cd, prov_city, prov_st, prov_zip, dw_load_ts)
    SELECT p.npi, upper(trim(p.prov_nm)), p.spec_cd, p.city, p.st, p.zip, now()
    FROM   stg.prov p
    ON CONFLICT (npi) DO UPDATE
       SET prov_nm    = EXCLUDED.prov_nm,
           spec_cd    = EXCLUDED.spec_cd,
           prov_city  = EXCLUDED.prov_city,
           prov_st    = EXCLUDED.prov_st,
           prov_zip   = EXCLUDED.prov_zip,
           dw_load_ts = EXCLUDED.dw_load_ts;
END;
$$;


-- ----------------------------------------------------------------------
-- core.sp_load_dim_member      type 1, natural key card_no + mbr_seq
-- 2023-02-11 TR        created
-- 2024-06-03 TR        CHG-1702 pers_key added
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_dim_member()
LANGUAGE plpgsql AS $$
BEGIN
    WITH hr AS (
        SELECT DISTINCT ON (h.sub_ssn)
               h.sub_ssn, h.badge_no, h.div_cd, h.rotation
        FROM   stg.hr_site h
        ORDER  BY h.sub_ssn, h.hire_dt DESC
    )
    INSERT INTO core.dim_member
          (grp_no, card_no, mbr_seq, sub_ssn, alt_id, pers_key,
           last_nm, first_nm, mid_init, dob, sex_cd, rel_cd,
           addr1, addr2, city, st, zip, phone, email_addr,
           plan_cd, cov_tier, eff_dt, term_dt, term_rsn_cd,
           badge_no, emp_div,
           mbr_attr_1, mbr_attr_2, mbr_attr_3,
           src_cd, elig_chg_dt, dw_load_ts)
    SELECT e.grp_no, e.card_no, e.mbr_seq, e.sub_ssn, e.alt_id,
           md5(e.sub_ssn || '|' || e.mbr_seq || '|' || to_char(e.dob, 'YYYYMMDD')),
           e.last_nm, e.first_nm, e.mid_init, e.dob, e.sex_cd, e.rel_cd,
           e.addr1, e.addr2, e.city, e.st, e.zip, e.phone, e.email_addr,
           e.plan_cd, e.cov_tier, e.eff_dt, e.term_dt, e.term_rsn_cd,
           hr.badge_no, hr.div_cd,
           e.attr_1, e.attr_2, hr.rotation,
           e.src_cd, e.chg_dt, now()
    FROM   core.v_elig_all e
    LEFT   JOIN hr ON hr.sub_ssn = e.sub_ssn
    ON CONFLICT (card_no, mbr_seq) DO UPDATE
       SET grp_no       = EXCLUDED.grp_no,
           sub_ssn      = EXCLUDED.sub_ssn,
           alt_id       = EXCLUDED.alt_id,
           pers_key     = EXCLUDED.pers_key,
           last_nm      = EXCLUDED.last_nm,
           first_nm     = EXCLUDED.first_nm,
           mid_init     = EXCLUDED.mid_init,
           dob          = EXCLUDED.dob,
           sex_cd       = EXCLUDED.sex_cd,
           rel_cd       = EXCLUDED.rel_cd,
           addr1        = EXCLUDED.addr1,
           addr2        = EXCLUDED.addr2,
           city         = EXCLUDED.city,
           st           = EXCLUDED.st,
           zip          = EXCLUDED.zip,
           phone        = EXCLUDED.phone,
           email_addr   = EXCLUDED.email_addr,
           plan_cd      = EXCLUDED.plan_cd,
           cov_tier     = EXCLUDED.cov_tier,
           eff_dt       = EXCLUDED.eff_dt,
           term_dt      = EXCLUDED.term_dt,
           term_rsn_cd  = EXCLUDED.term_rsn_cd,
           badge_no     = EXCLUDED.badge_no,
           emp_div      = EXCLUDED.emp_div,
           mbr_attr_1   = EXCLUDED.mbr_attr_1,
           mbr_attr_2   = EXCLUDED.mbr_attr_2,
           mbr_attr_3   = EXCLUDED.mbr_attr_3,
           src_cd       = EXCLUDED.src_cd,
           elig_chg_dt  = EXCLUDED.elig_chg_dt,
           dw_load_ts   = EXCLUDED.dw_load_ts;
END;
$$;


-- ----------------------------------------------------------------------
-- core.v_mbr_active
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_mbr_active AS
SELECT *
FROM   core.dim_member
WHERE  term_dt IS NULL OR term_dt >= current_date;


-- ----------------------------------------------------------------------
-- core.sp_load_fct_claim_line   full reload
-- 2023-03-02 TR        created
-- 2025-01-14 LC        CHG-1940 service category from revenue / HCPCS / POS
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_fct_claim_line()
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE core.fct_claim_line RESTART IDENTITY;

    INSERT INTO core.fct_claim_line
          (clm_no, line_no, mbr_sk, grp_no, prov_npi, pat_acct_no,
           svc_dt, admit_dt, disch_dt, paid_dt,
           pos_cd, bill_type, proc_cd, rev_cd, dx_cd, cond_grp, svc_cat,
           billed_amt, allowed_amt, paid_amt, dw_load_ts)
    SELECT h.clm_no, l.line_no, m.mbr_sk, h.grp_no, h.prov_npi, h.pat_acct_no,
           l.svc_dt, h.admit_dt, h.disch_dt, h.paid_dt,
           h.pos_cd, h.bill_type, l.proc_cd, l.rev_cd,
           COALESCE(l.line_dx, h.prin_dx),
           g.cond_grp,
           COALESCE(sc.svc_cat, 'OTH'),
           l.billed_amt, l.allowed_amt, l.paid_amt, now()
    FROM   stg.clm_hdr h
    JOIN   stg.clm_line l        ON l.clm_no = h.clm_no
    JOIN   core.dim_member m     ON m.card_no = h.card_no AND m.mbr_seq = h.mbr_seq
    LEFT   JOIN ref.dx_group g   ON g.dx_prefix = left(COALESCE(l.line_dx, h.prin_dx), 3)
    LEFT   JOIN LATERAL (
             SELECT s.svc_cat
             FROM   ref.svc_cat s
             WHERE (s.code_type = 'REV'   AND l.rev_cd  BETWEEN s.code_from AND s.code_to)
                OR (s.code_type = 'HCPCS' AND l.proc_cd BETWEEN s.code_from AND s.code_to)
                OR (s.code_type = 'POS'   AND h.pos_cd  BETWEEN s.code_from AND s.code_to)
             ORDER  BY s.prio
             LIMIT  1
           ) sc ON true
    WHERE  h.clm_stat = 'P';
END;
$$;


-- ----------------------------------------------------------------------
-- core.sp_load_fct_rx
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_fct_rx()
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE core.fct_rx RESTART IDENTITY;
    INSERT INTO core.fct_rx (rx_no, mbr_sk, grp_no, ndc, drug_nm, fill_dt, days_supply, paid_amt, dw_load_ts)
    SELECT r.rx_no, m.mbr_sk, r.grp_no, r.ndc, r.drug_nm, r.fill_dt, r.days_supply, r.paid_amt, now()
    FROM   stg.rx_clm r
    JOIN   core.dim_member m ON m.card_no = r.card_no AND m.mbr_seq = r.mbr_seq;
END;
$$;


-- ----------------------------------------------------------------------
-- core.v_claim_ext       claim line with provider attached
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_claim_ext AS
SELECT l.*,
       p.prov_nm,
       p.spec_cd,
       p.prov_city,
       p.prov_st
FROM   core.fct_claim_line l
LEFT   JOIN core.dim_provider p ON p.npi = l.prov_npi;


-- ----------------------------------------------------------------------
-- core.sp_load_mbr_condition    24-month look-back
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_mbr_condition(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE core.mbr_condition;
    INSERT INTO core.mbr_condition (mbr_sk, cond_grp, first_dt, last_dt, line_ct)
    SELECT l.mbr_sk, l.cond_grp, min(l.svc_dt), max(l.svc_dt), count(*)
    FROM   core.fct_claim_line l
    WHERE  l.cond_grp IS NOT NULL
    AND    l.svc_dt > p_asof - interval '24 months'
    GROUP  BY l.mbr_sk, l.cond_grp;
END;
$$;


-- ----------------------------------------------------------------------
-- core.v_mbr_cond        one row per member with a tracked condition
-- 2024-09-18 LC        created for the care management roster
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_mbr_cond AS
SELECT c.mbr_sk,
       max(CASE WHEN c.cond_grp = 'DM'   THEN 1 ELSE 0 END)  AS dm_flg,
       max(CASE WHEN c.cond_grp = 'HF'   THEN 1 ELSE 0 END)  AS hf_flg,
       max(CASE WHEN c.cond_grp = 'COPD' THEN 1 ELSE 0 END)  AS copd_flg,
       max(CASE WHEN c.cond_grp = 'AST'  THEN 1 ELSE 0 END)  AS ast_flg,
       max(CASE WHEN c.cond_grp = 'CAD'  THEN 1 ELSE 0 END)  AS cad_flg,
       max(CASE WHEN c.cond_grp = 'HTN'  THEN 1 ELSE 0 END)  AS htn_flg,
       max(CASE WHEN c.cond_grp = 'BH1'  THEN 1 ELSE 0 END)  AS bh_flg,
       count(DISTINCT c.cond_grp)                            AS cond_ct,
       max(g.outreach_rank)                                  AS top_rank,
       max(c.last_dt)                                        AS last_cond_dt
FROM   core.mbr_condition c
JOIN  (SELECT DISTINCT cond_grp, outreach_rank FROM ref.dx_group) g
       ON g.cond_grp = c.cond_grp
GROUP  BY c.mbr_sk;


-- ----------------------------------------------------------------------
-- core.sp_load_mbr_activity
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_mbr_activity()
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE core.mbr_activity;
    INSERT INTO core.mbr_activity (mbr_sk, last_actv_dt, dw_load_ts)
    SELECT m.mbr_sk, m.elig_chg_dt, now()
    FROM   core.dim_member m;
END;
$$;


-- ----------------------------------------------------------------------
-- core.v_dq_orphan_claims      claims with no member, for the morning check
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_dq_orphan_claims AS
SELECT h.clm_no, h.grp_no, h.card_no, h.mbr_seq, h.recv_dt
FROM   stg.clm_hdr h
WHERE  NOT EXISTS (SELECT 1 FROM core.dim_member m
                   WHERE m.card_no = h.card_no AND m.mbr_seq = h.mbr_seq);


-- ----------------------------------------------------------------------
-- mart.sp_load_stoploss_v2     feed SL-50, claimants at 50% of specific
-- 2023-08-09 TR        created
-- 2024-03-27 TR        v2, pharmacy added to YTD
-- 2025-02-06 TR        latest case management note added for the carrier
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_stoploss_v2(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.stoploss_claimant;

    WITH med AS (
        SELECT l.mbr_sk, sum(l.paid_amt) AS amt, count(*) AS lines, max(l.svc_dt) AS last_dt
        FROM   core.fct_claim_line l
        WHERE  l.paid_dt BETWEEN date_trunc('year', p_asof) AND p_asof
        GROUP  BY l.mbr_sk
    ), rx AS (
        SELECT r.mbr_sk, sum(r.paid_amt) AS amt, max(r.fill_dt) AS last_dt
        FROM   core.fct_rx r
        WHERE  r.fill_dt BETWEEN date_trunc('year', p_asof) AND p_asof
        GROUP  BY r.mbr_sk
    ), dx AS (
        SELECT DISTINCT ON (d.mbr_sk) d.mbr_sk, d.dx_cd, d.cond_grp
        FROM  (SELECT l.mbr_sk, l.dx_cd, l.cond_grp, sum(l.paid_amt) AS amt
               FROM   core.fct_claim_line l
               WHERE  l.paid_dt BETWEEN date_trunc('year', p_asof) AND p_asof
               GROUP  BY l.mbr_sk, l.dx_cd, l.cond_grp) d
        ORDER  BY d.mbr_sk, d.amt DESC, d.dx_cd
    ), nt AS (
        SELECT DISTINCT ON (n.card_no, n.mbr_seq) n.card_no, n.mbr_seq, left(n.note_txt, 200) AS txt
        FROM   stg.cm_note n
        ORDER  BY n.card_no, n.mbr_seq, n.note_dt DESC
    )
    INSERT INTO mart.stoploss_claimant
          (mbr_sk, grp_no, claimant_id, claimant_last, claimant_first, claimant_dob,
           sex_cd, rel_cd, plan_cd, spec_ded_amt, ytd_paid_amt, pct_of_spec,
           top_dx_cd, top_dx_desc, last_svc_dt, cm_summary, asof_dt)
    SELECT m.mbr_sk, m.grp_no, m.alt_id, m.last_nm, m.first_nm, m.dob,
           m.sex_cd, m.rel_cd, m.plan_cd, pl.spec_ded_amt,
           med.amt + COALESCE(rx.amt, 0),
           round((med.amt + COALESCE(rx.amt, 0)) / pl.spec_ded_amt, 4),
           dx.dx_cd,
           COALESCE((SELECT DISTINCT g.cond_desc FROM ref.dx_group g WHERE g.cond_grp = dx.cond_grp), 'Other'),
           GREATEST(med.last_dt, rx.last_dt),
           nt.txt,
           p_asof
    FROM   med
    JOIN   core.dim_member m ON m.mbr_sk = med.mbr_sk
    JOIN   ref.plan pl       ON pl.plan_cd = m.plan_cd
    LEFT   JOIN rx           ON rx.mbr_sk = med.mbr_sk
    LEFT   JOIN dx           ON dx.mbr_sk = med.mbr_sk
    LEFT   JOIN nt           ON nt.card_no = m.card_no AND nt.mbr_seq = m.mbr_seq
    WHERE  med.amt + COALESCE(rx.amt, 0) >= 0.5 * pl.spec_ded_amt;
END;
$$;



-- ----------------------------------------------------------------------
-- mart.sp_fix_claimant_id
-- 2024-11-19 TR        CHG-1874 carrier portal rejects rows with a blank ID
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_fix_claimant_id()
LANGUAGE plpgsql AS $$
BEGIN
    UPDATE mart.stoploss_claimant s
       SET claimant_id = m.sub_ssn
      FROM core.dim_member m
     WHERE m.mbr_sk = s.mbr_sk
       AND NULLIF(trim(s.claimant_id), '') IS NULL;
END;
$$;


-- ----------------------------------------------------------------------
-- mart.sp_load_broker_claim    feed BRK-DEID, rolling 24 months
-- 2024-06-10 TR        created, CHG-1702
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_broker_claim(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.broker_claim;
    INSERT INTO mart.broker_claim
          (grp_no, mbr_ref, card_no, age_band, sex_cd, rel_cd, zip, emp_div, plan_cd,
           svc_dt, paid_dt, los_days, dx_group, svc_cat, clm_seq, allowed_amt, paid_amt)
    SELECT x.grp_no,
           m.pers_key,
           m.card_no,
           CASE WHEN x.age < 18 THEN '00-17'
                WHEN x.age < 26 THEN '18-25'
                WHEN x.age < 35 THEN '26-34'
                WHEN x.age < 45 THEN '35-44'
                WHEN x.age < 55 THEN '45-54'
                WHEN x.age < 65 THEN '55-64'
                WHEN x.age < 75 THEN '65-74'
                WHEN x.age < 85 THEN '75-84'
                ELSE '85+' END,
           m.sex_cd, m.rel_cd, m.zip,
           m.emp_div,
           m.plan_cd, x.svc_dt, x.paid_dt,
           x.disch_dt - x.admit_dt,
           COALESCE(g.cond_desc, 'Other'),
           x.svc_cat,
           row_number() OVER (PARTITION BY x.mbr_sk ORDER BY x.svc_dt, x.clm_no, x.line_no),
           x.allowed_amt, x.paid_amt
    FROM  (SELECT l.*, date_part('year', age(l.svc_dt, mm.dob))::int AS age
           FROM   core.fct_claim_line l
           JOIN   core.dim_member mm ON mm.mbr_sk = l.mbr_sk
           WHERE  l.svc_dt > p_asof - interval '24 months') x
    JOIN   core.dim_member m ON m.mbr_sk = x.mbr_sk
    LEFT   JOIN (SELECT DISTINCT cond_grp, cond_desc FROM ref.dx_group) g ON g.cond_grp = x.cond_grp;
END;
$$;


-- ----------------------------------------------------------------------
-- mart.v_sponsor_elig          feed HR-ELIG
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW mart.v_sponsor_elig AS
SELECT m.grp_no,
       m.sub_ssn,
       m.badge_no,
       m.last_nm,
       m.first_nm,
       m.dob,
       m.rel_cd,
       m.plan_cd,
       m.cov_tier,
       m.eff_dt,
       m.term_dt,
       m.term_rsn_cd,
       m.emp_div,
       pl.ee_contrib_amt,
       a.last_actv_dt
FROM   core.dim_member m
LEFT   JOIN core.mbr_activity a ON a.mbr_sk = m.mbr_sk
LEFT   JOIN ref.plan pl         ON pl.plan_cd = m.plan_cd;


-- ----------------------------------------------------------------------
-- mart.sp_load_sponsor_summary     feed SPN-SUM, rolling 12 months
-- 2024-01-22 LC        created
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_sponsor_summary(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.sponsor_summary;
    INSERT INTO mart.sponsor_summary
          (grp_no, rpt_month, plan_cd, svc_cat, mbr_ct, line_ct, paid_amt, paid_per_mbr)
    SELECT l.grp_no, to_char(l.svc_dt, 'YYYY-MM'), m.plan_cd, l.svc_cat,
           count(DISTINCT l.mbr_sk), count(*), sum(l.paid_amt),
           round(sum(l.paid_amt) / count(DISTINCT l.mbr_sk), 2)
    FROM   core.fct_claim_line l
    JOIN   core.dim_member m ON m.mbr_sk = l.mbr_sk
    WHERE  l.svc_dt > p_asof - interval '12 months'
    GROUP  BY 1, 2, 3, 4
    HAVING count(DISTINCT l.mbr_sk) >= 11
    UNION ALL
    SELECT l.grp_no, to_char(l.svc_dt, 'YYYY-MM'), m.plan_cd, 'ALL',
           count(DISTINCT l.mbr_sk), count(*), sum(l.paid_amt),
           round(sum(l.paid_amt) / count(DISTINCT l.mbr_sk), 2)
    FROM   core.fct_claim_line l
    JOIN   core.dim_member m ON m.mbr_sk = l.mbr_sk
    WHERE  l.svc_dt > p_asof - interval '12 months'
    GROUP  BY 1, 2, 3;
END;
$$;


-- ----------------------------------------------------------------------
-- mart.sp_load_care_roster     feed CARE
-- 2024-09-18 LC        created
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_care_roster()
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.care_roster;

    WITH lp AS (
        SELECT DISTINCT ON (x.mbr_sk) x.mbr_sk, x.prov_nm
        FROM   core.v_claim_ext x
        WHERE  x.prov_nm IS NOT NULL
        ORDER  BY x.mbr_sk, x.svc_dt DESC, x.clm_no DESC
    )
    INSERT INTO mart.care_roster
          (mbr_sk, grp_no, mbr_id, last_nm, first_nm, dob, sex_cd, phone, email_addr,
           dm_flg, hf_flg, copd_flg, ast_flg, cad_flg, htn_flg, bh_flg,
           cond_ct, last_prov_nm)
    SELECT a.mbr_sk, a.grp_no, a.card_no || '-' || a.mbr_seq, a.last_nm, a.first_nm,
           a.dob, a.sex_cd, a.phone, a.email_addr,
           c.dm_flg, c.hf_flg, c.copd_flg, c.ast_flg, c.cad_flg, c.htn_flg, c.bh_flg,
           c.cond_ct,
           lp.prov_nm
    FROM   core.v_mbr_active a
    JOIN   core.v_mbr_cond c ON c.mbr_sk = a.mbr_sk
    LEFT   JOIN lp           ON lp.mbr_sk = a.mbr_sk
    WHERE  c.cond_ct >= 1;
END;
$$;


-- ----------------------------------------------------------------------
-- mart.v_idcard                feed IDCARD

… (the rest is in the original file)
```

## bdw\_26.05\_code.sql

[Open the file](inputs/bdw_26.05_code.sql) · SQL code, 29 KB

```
-- ======================================================================
-- BDW (Benefits Data Warehouse)  release 26.05
-- Deployment script: views, functions, procedures      PostgreSQL 16
-- Tortue Benefit Administrators, LLC
-- Table DDL is run separately by the migration tool; see the catalog export.
-- Objects are in dependency order.  What runs, and when, is in job control.
-- ======================================================================


-- ----------------------------------------------------------------------
-- util.fn_mask         called by the extract engine for each outbound field,
--                      with mask_rule from the extract field list
-- ----------------------------------------------------------------------
CREATE OR REPLACE FUNCTION util.fn_mask(p_rule text, p_val text)
RETURNS text LANGUAGE sql IMMUTABLE AS $fn$
    SELECT CASE upper(p_rule)
             WHEN 'NONE'   THEN p_val
             WHEN 'LAST4'  THEN right(p_val, 4)
             WHEN 'ZIP3'   THEN left(p_val, 3)
             WHEN 'YYYY'   THEN left(p_val, 4)
             WHEN 'YYYYMM' THEN left(p_val, 7)
             WHEN 'HASH'   THEN md5(p_val)
           END;
$fn$;


-- ----------------------------------------------------------------------
-- core.v_elig_all      one eligibility stream for the member load
-- 2023-02-11 TR        created
-- 2026-04-20 TR        CHG-2288 COBRA administrator's file added
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_elig_all AS
SELECT 'MED'            AS src_cd,
       e.grp_no,
       e.card_no,
       e.mbr_seq,
       e.sub_ssn,
       e.alt_id,
       e.last_nm,
       e.first_nm,
       e.mid_init,
       e.dob,
       e.sex_cd,
       e.rel_cd,
       e.addr1,
       e.addr2,
       e.city,
       e.st,
       e.zip,
       COALESCE(NULLIF(e.cell_ph, ''), e.home_ph) AS phone,
       e.email_addr,
       e.plan_cd,
       e.cov_tier,
       e.eff_dt,
       e.term_dt,
       e.term_rsn_cd,
       e.attr_1,
       e.attr_2,
       e.attr_3,
       e.chg_dt
FROM   stg.elig_med e
UNION ALL
SELECT 'COB'            AS src_cd,
       q.grp_no,
       q.card_no,
       q.mbr_seq,
       q.admin_ref      AS alt_id,
       q.qb_ssn         AS sub_ssn,
       q.qb_last_nm     AS last_nm,
       q.qb_first_nm    AS first_nm,
       NULL             AS mid_init,
       q.qb_dob         AS dob,
       q.qb_sex         AS sex_cd,
       q.qb_rel         AS rel_cd,
       q.mail_addr1     AS addr1,
       q.mail_addr2     AS addr2,
       q.mail_city      AS city,
       q.mail_st        AS st,
       q.mail_zip       AS zip,
       q.day_ph         AS phone,
       q.email          AS email_addr,
       q.plan_cd,
       q.cov_tier,
       q.cobra_eff_dt   AS eff_dt,
       q.cobra_end_dt   AS term_dt,
       q.qual_event_cd  AS term_rsn_cd,
       NULL             AS attr_1,
       NULL             AS attr_2,
       NULL             AS attr_3,
       q.status_dt      AS chg_dt
FROM   stg.elig_cobra q
WHERE  q.elect_ind = 'Y'
;


-- ----------------------------------------------------------------------
-- core.sp_load_dim_provider
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_dim_provider()
LANGUAGE plpgsql AS $$
BEGIN
    INSERT INTO core.dim_provider (npi, prov_nm, spec_cd, prov_city, prov_st, prov_zip, dw_load_ts)
    SELECT p.npi, upper(trim(p.prov_nm)), p.spec_cd, p.city, p.st, p.zip, now()
    FROM   stg.prov p
    ON CONFLICT (npi) DO UPDATE
       SET prov_nm    = EXCLUDED.prov_nm,
           spec_cd    = EXCLUDED.spec_cd,
           prov_city  = EXCLUDED.prov_city,
           prov_st    = EXCLUDED.prov_st,
           prov_zip   = EXCLUDED.prov_zip,
           dw_load_ts = EXCLUDED.dw_load_ts;
END;
$$;


-- ----------------------------------------------------------------------
-- core.sp_load_dim_member      type 1, natural key card_no + mbr_seq
-- 2023-02-11 TR        created
-- 2024-06-03 TR        CHG-1702 pers_key added
-- 2026-04-21 TR        CHG-2291, CHG-2294, CHG-2296
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_dim_member()
LANGUAGE plpgsql AS $$
BEGIN
    WITH hr AS (
        SELECT DISTINCT ON (h.sub_ssn)
               h.sub_ssn, h.badge_no, h.site_cd, h.rotation
        FROM   stg.hr_site h
        ORDER  BY h.sub_ssn, h.hire_dt DESC
    )
    INSERT INTO core.dim_member
          (grp_no, card_no, mbr_seq, sub_ssn, alt_id, mbr_link_key,
           last_nm, first_nm, mid_init, dob, sex_cd, rel_cd,
           addr1, addr2, city, st, zip, phone, email_addr,
           plan_cd, cov_tier, eff_dt, term_dt, term_rsn_cd,
           badge_no, site_cd, rotation_cd,
           mbr_attr_1, mbr_attr_2, mbr_attr_3,
           src_cd, elig_chg_dt, dw_load_ts)
    SELECT e.grp_no, e.card_no, e.mbr_seq, e.sub_ssn, e.alt_id,
           md5(e.sub_ssn || '|' || e.mbr_seq || '|' || to_char(e.dob, 'YYYYMMDD')),
           e.last_nm, e.first_nm, e.mid_init, e.dob, e.sex_cd, e.rel_cd,
           e.addr1, e.addr2, e.city, e.st, e.zip, e.phone, e.email_addr,
           e.plan_cd, e.cov_tier, e.eff_dt, e.term_dt, e.term_rsn_cd,
           hr.badge_no, hr.site_cd, hr.rotation,
           e.attr_1, e.attr_2, e.attr_3,
           e.src_cd, e.chg_dt, now()
    FROM   core.v_elig_all e
    LEFT   JOIN hr ON hr.sub_ssn = e.sub_ssn
    ON CONFLICT (card_no, mbr_seq) DO UPDATE
       SET grp_no       = EXCLUDED.grp_no,
           sub_ssn      = EXCLUDED.sub_ssn,
           alt_id       = EXCLUDED.alt_id,
           mbr_link_key = EXCLUDED.mbr_link_key,
           last_nm      = EXCLUDED.last_nm,
           first_nm     = EXCLUDED.first_nm,
           mid_init     = EXCLUDED.mid_init,
           dob          = EXCLUDED.dob,
           sex_cd       = EXCLUDED.sex_cd,
           rel_cd       = EXCLUDED.rel_cd,
           addr1        = EXCLUDED.addr1,
           addr2        = EXCLUDED.addr2,
           city         = EXCLUDED.city,
           st           = EXCLUDED.st,
           zip          = EXCLUDED.zip,
           phone        = EXCLUDED.phone,
           email_addr   = EXCLUDED.email_addr,
           plan_cd      = EXCLUDED.plan_cd,
           cov_tier     = EXCLUDED.cov_tier,
           eff_dt       = EXCLUDED.eff_dt,
           term_dt      = EXCLUDED.term_dt,
           term_rsn_cd  = EXCLUDED.term_rsn_cd,
           badge_no     = EXCLUDED.badge_no,
           site_cd      = EXCLUDED.site_cd,
           rotation_cd  = EXCLUDED.rotation_cd,
           mbr_attr_1   = EXCLUDED.mbr_attr_1,
           mbr_attr_2   = EXCLUDED.mbr_attr_2,
           mbr_attr_3   = EXCLUDED.mbr_attr_3,
           src_cd       = EXCLUDED.src_cd,
           elig_chg_dt  = EXCLUDED.elig_chg_dt,
           dw_load_ts   = EXCLUDED.dw_load_ts;
END;
$$;


-- ----------------------------------------------------------------------
-- core.v_mbr_active
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_mbr_active AS
SELECT *
FROM   core.dim_member
WHERE  term_dt IS NULL OR term_dt >= current_date;


-- ----------------------------------------------------------------------
-- core.sp_load_fct_claim_line   full reload
-- 2023-03-02 TR        created
-- 2025-01-14 LC        CHG-1940 service category from revenue / HCPCS / POS
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_fct_claim_line()
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE core.fct_claim_line RESTART IDENTITY;

    INSERT INTO core.fct_claim_line
          (clm_no, line_no, mbr_sk, grp_no, prov_npi, pat_acct_no,
           svc_dt, admit_dt, disch_dt, paid_dt,
           pos_cd, bill_type, proc_cd, rev_cd, dx_cd, cond_grp, svc_cat,
           billed_amt, allowed_amt, paid_amt, dw_load_ts)
    SELECT h.clm_no, l.line_no, m.mbr_sk, h.grp_no, h.prov_npi, h.pat_acct_no,
           l.svc_dt, h.admit_dt, h.disch_dt, h.paid_dt,
           h.pos_cd, h.bill_type, l.proc_cd, l.rev_cd,
           COALESCE(l.line_dx, h.prin_dx),
           g.cond_grp,
           COALESCE(sc.svc_cat, 'OTH'),
           l.billed_amt, l.allowed_amt, l.paid_amt, now()
    FROM   stg.clm_hdr h
    JOIN   stg.clm_line l        ON l.clm_no = h.clm_no
    JOIN   core.dim_member m     ON m.card_no = h.card_no AND m.mbr_seq = h.mbr_seq
    LEFT   JOIN ref.dx_group g   ON g.dx_prefix = left(COALESCE(l.line_dx, h.prin_dx), 3)
    LEFT   JOIN LATERAL (
             SELECT s.svc_cat
             FROM   ref.svc_cat s
             WHERE (s.code_type = 'REV'   AND l.rev_cd  BETWEEN s.code_from AND s.code_to)
                OR (s.code_type = 'HCPCS' AND l.proc_cd BETWEEN s.code_from AND s.code_to)
                OR (s.code_type = 'POS'   AND h.pos_cd  BETWEEN s.code_from AND s.code_to)
             ORDER  BY s.prio
             LIMIT  1
           ) sc ON true
    WHERE  h.clm_stat = 'P';
END;
$$;


-- ----------------------------------------------------------------------
-- core.sp_load_fct_rx
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_fct_rx()
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE core.fct_rx RESTART IDENTITY;
    INSERT INTO core.fct_rx (rx_no, mbr_sk, grp_no, ndc, drug_nm, fill_dt, days_supply, paid_amt, dw_load_ts)
    SELECT r.rx_no, m.mbr_sk, r.grp_no, r.ndc, r.drug_nm, r.fill_dt, r.days_supply, r.paid_amt, now()
    FROM   stg.rx_clm r
    JOIN   core.dim_member m ON m.card_no = r.card_no AND m.mbr_seq = r.mbr_seq;
END;
$$;


-- ----------------------------------------------------------------------
-- core.v_claim_ext       claim line with provider attached
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_claim_ext AS
SELECT l.*,
       p.prov_nm,
       p.spec_cd,
       p.prov_city,
       p.prov_st
FROM   core.fct_claim_line l
LEFT   JOIN core.dim_provider p ON p.npi = l.prov_npi;


-- ----------------------------------------------------------------------
-- core.sp_load_mbr_condition    24-month look-back
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_mbr_condition(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE core.mbr_condition;
    INSERT INTO core.mbr_condition (mbr_sk, cond_grp, first_dt, last_dt, line_ct)
    SELECT l.mbr_sk, l.cond_grp, min(l.svc_dt), max(l.svc_dt), count(*)
    FROM   core.fct_claim_line l
    WHERE  l.cond_grp IS NOT NULL
    AND    l.svc_dt > p_asof - interval '24 months'
    GROUP  BY l.mbr_sk, l.cond_grp;
END;
$$;


-- ----------------------------------------------------------------------
-- core.v_mbr_cond        one row per member with a tracked condition
-- 2024-09-18 LC        created for the care management roster
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_mbr_cond AS
SELECT c.mbr_sk,
       max(CASE WHEN c.cond_grp = 'DM'   THEN 1 ELSE 0 END)  AS dm_flg,
       max(CASE WHEN c.cond_grp = 'HF'   THEN 1 ELSE 0 END)  AS hf_flg,
       max(CASE WHEN c.cond_grp = 'COPD' THEN 1 ELSE 0 END)  AS copd_flg,
       max(CASE WHEN c.cond_grp = 'AST'  THEN 1 ELSE 0 END)  AS ast_flg,
       max(CASE WHEN c.cond_grp = 'CAD'  THEN 1 ELSE 0 END)  AS cad_flg,
       max(CASE WHEN c.cond_grp = 'HTN'  THEN 1 ELSE 0 END)  AS htn_flg,
       max(CASE WHEN c.cond_grp = 'BH1'  THEN 1 ELSE 0 END)  AS bh_flg,
       count(DISTINCT c.cond_grp)                            AS cond_ct,
       max(g.outreach_rank)                                  AS top_rank,
       max(c.last_dt)                                        AS last_cond_dt
FROM   core.mbr_condition c
JOIN  (SELECT DISTINCT cond_grp, outreach_rank FROM ref.dx_group) g
       ON g.cond_grp = c.cond_grp
GROUP  BY c.mbr_sk;


-- ----------------------------------------------------------------------
-- core.sp_load_mbr_activity
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE core.sp_load_mbr_activity()
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE core.mbr_activity;
    INSERT INTO core.mbr_activity (mbr_sk, last_actv_dt, dw_load_ts)
    SELECT m.mbr_sk,
           GREATEST(m.elig_chg_dt, a.last_dt),
           now()
    FROM   core.dim_member m
    LEFT   JOIN (
             SELECT u.mbr_sk, max(u.dt) AS last_dt
             FROM  (SELECT mbr_sk, svc_dt  AS dt FROM core.fct_claim_line
                    UNION ALL
                    SELECT mbr_sk, fill_dt AS dt FROM core.fct_rx) u
             GROUP  BY u.mbr_sk
           ) a ON a.mbr_sk = m.mbr_sk;
END;
$$;


-- ----------------------------------------------------------------------
-- core.v_dq_orphan_claims      claims with no member, for the morning check
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW core.v_dq_orphan_claims AS
SELECT h.clm_no, h.grp_no, h.card_no, h.mbr_seq, h.recv_dt
FROM   stg.clm_hdr h
WHERE  NOT EXISTS (SELECT 1 FROM core.dim_member m
                   WHERE m.card_no = h.card_no AND m.mbr_seq = h.mbr_seq);


-- ----------------------------------------------------------------------
-- mart.sp_load_stoploss_v2     feed SL-50, claimants at 50% of specific
-- 2023-08-09 TR        created
-- 2024-03-27 TR        v2, pharmacy added to YTD
-- 2025-02-06 TR        latest case management note added for the carrier
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_stoploss_v2(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.stoploss_claimant;

    WITH med AS (
        SELECT l.mbr_sk, sum(l.paid_amt) AS amt, count(*) AS lines, max(l.svc_dt) AS last_dt
        FROM   core.fct_claim_line l
        WHERE  l.paid_dt BETWEEN date_trunc('year', p_asof) AND p_asof
        GROUP  BY l.mbr_sk
    ), rx AS (
        SELECT r.mbr_sk, sum(r.paid_amt) AS amt, max(r.fill_dt) AS last_dt
        FROM   core.fct_rx r
        WHERE  r.fill_dt BETWEEN date_trunc('year', p_asof) AND p_asof
        GROUP  BY r.mbr_sk
    ), dx AS (
        SELECT DISTINCT ON (d.mbr_sk) d.mbr_sk, d.dx_cd, d.cond_grp
        FROM  (SELECT l.mbr_sk, l.dx_cd, l.cond_grp, sum(l.paid_amt) AS amt
               FROM   core.fct_claim_line l
               WHERE  l.paid_dt BETWEEN date_trunc('year', p_asof) AND p_asof
               GROUP  BY l.mbr_sk, l.dx_cd, l.cond_grp) d
        ORDER  BY d.mbr_sk, d.amt DESC, d.dx_cd
    ), nt AS (
        SELECT DISTINCT ON (n.card_no, n.mbr_seq) n.card_no, n.mbr_seq, left(n.note_txt, 200) AS txt
        FROM   stg.cm_note n
        ORDER  BY n.card_no, n.mbr_seq, n.note_dt DESC
    )
    INSERT INTO mart.stoploss_claimant
          (mbr_sk, grp_no, claimant_id, claimant_last, claimant_first, claimant_dob,
           sex_cd, rel_cd, plan_cd, spec_ded_amt, ytd_paid_amt, pct_of_spec,
           top_dx_cd, top_dx_desc, last_svc_dt, cm_summary, asof_dt)
    SELECT m.mbr_sk, m.grp_no, m.alt_id, m.last_nm, m.first_nm, m.dob,
           m.sex_cd, m.rel_cd, m.plan_cd, pl.spec_ded_amt,
           med.amt + COALESCE(rx.amt, 0),
           round((med.amt + COALESCE(rx.amt, 0)) / pl.spec_ded_amt, 4),
           dx.dx_cd,
           COALESCE((SELECT DISTINCT g.cond_desc FROM ref.dx_group g WHERE g.cond_grp = dx.cond_grp), 'Other'),
           GREATEST(med.last_dt, rx.last_dt),
           nt.txt,
           p_asof
    FROM   med
    JOIN   core.dim_member m ON m.mbr_sk = med.mbr_sk
    JOIN   ref.plan pl       ON pl.plan_cd = m.plan_cd
    LEFT   JOIN rx           ON rx.mbr_sk = med.mbr_sk
    LEFT   JOIN dx           ON dx.mbr_sk = med.mbr_sk
    LEFT   JOIN nt           ON nt.card_no = m.card_no AND nt.mbr_seq = m.mbr_seq
    WHERE  med.amt + COALESCE(rx.amt, 0) >= 0.5 * pl.spec_ded_amt;
END;
$$;


-- ----------------------------------------------------------------------
-- mart.sp_load_stoploss_v3     replaces v2
-- 2026-04-28 TR        CHG-2290 BH2 lines held back from the carrier, with a
--                      count so the carrier can see something was held
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_stoploss_v3(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.stoploss_claimant;

    WITH ln AS (
        SELECT l.*, (l.cond_grp IS NOT DISTINCT FROM 'BH2') AS is_held
        FROM   core.fct_claim_line l
        WHERE  l.paid_dt BETWEEN date_trunc('year', p_asof) AND p_asof
    ), med AS (
        SELECT mbr_sk,
               sum(paid_amt) FILTER (WHERE NOT is_held) AS amt,
               count(*)      FILTER (WHERE is_held)     AS held_ct,
               max(svc_dt)   FILTER (WHERE NOT is_held) AS last_dt
        FROM   ln
        GROUP  BY mbr_sk
    ), rx AS (
        SELECT r.mbr_sk, sum(r.paid_amt) AS amt, max(r.fill_dt) AS last_dt
        FROM   core.fct_rx r
        WHERE  r.fill_dt BETWEEN date_trunc('year', p_asof) AND p_asof
        GROUP  BY r.mbr_sk
    ), dx AS (
        SELECT DISTINCT ON (d.mbr_sk) d.mbr_sk, d.dx_cd, d.cond_grp
        FROM  (SELECT mbr_sk, dx_cd, cond_grp, sum(paid_amt) AS amt
               FROM   ln
               WHERE  NOT is_held
               GROUP  BY mbr_sk, dx_cd, cond_grp) d
        ORDER  BY d.mbr_sk, d.amt DESC, d.dx_cd
    )
    INSERT INTO mart.stoploss_claimant
          (mbr_sk, grp_no, claimant_id, claimant_last, claimant_first, claimant_dob,
           sex_cd, rel_cd, plan_cd, spec_ded_amt, ytd_paid_amt, pct_of_spec,
           top_dx_cd, top_dx_desc, lines_held_ct, last_svc_dt, cm_summary, asof_dt)
    SELECT m.mbr_sk, m.grp_no, m.card_no || '-' || m.mbr_seq, m.last_nm, m.first_nm, m.dob,
           m.sex_cd, m.rel_cd, m.plan_cd, pl.spec_ded_amt,
           COALESCE(med.amt, 0) + COALESCE(rx.amt, 0),
           round((COALESCE(med.amt, 0) + COALESCE(rx.amt, 0)) / pl.spec_ded_amt, 4),
           dx.dx_cd,
           COALESCE((SELECT DISTINCT g.cond_desc FROM ref.dx_group g WHERE g.cond_grp = dx.cond_grp), 'Other'),
           med.held_ct,
           GREATEST(med.last_dt, rx.last_dt),
           NULL,
           p_asof
    FROM   med
    JOIN   core.dim_member m ON m.mbr_sk = med.mbr_sk
    JOIN   ref.plan pl       ON pl.plan_cd = m.plan_cd
    LEFT   JOIN rx           ON rx.mbr_sk = med.mbr_sk
    LEFT   JOIN dx           ON dx.mbr_sk = med.mbr_sk
    WHERE  COALESCE(med.amt, 0) + COALESCE(rx.amt, 0) >= 0.5 * pl.spec_ded_amt;
END;
$$;


-- ----------------------------------------------------------------------
-- mart.sp_fix_claimant_id
-- 2024-11-19 TR        CHG-1874 carrier portal rejects rows with a blank ID
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_fix_claimant_id()
LANGUAGE plpgsql AS $$
BEGIN
    UPDATE mart.stoploss_claimant s
       SET claimant_id = m.sub_ssn
      FROM core.dim_member m
     WHERE m.mbr_sk = s.mbr_sk
       AND NULLIF(trim(s.claimant_id), '') IS NULL;
END;
$$;


-- ----------------------------------------------------------------------
-- mart.sp_load_broker_claim    feed BRK-DEID, rolling 24 months
-- 2024-06-10 TR        created, CHG-1702
-- 2026-04-30 TR        CHG-2299 older age bands split out for renewal pricing
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_broker_claim(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.broker_claim;
    INSERT INTO mart.broker_claim
          (grp_no, mbr_ref, card_no, age_band, sex_cd, rel_cd, zip, site_nm, plan_cd,
           svc_dt, paid_dt, los_days, dx_group, svc_cat, clm_seq, allowed_amt, paid_amt)
    SELECT x.grp_no,
           m.mbr_link_key,
           m.card_no,
           CASE WHEN x.age < 18 THEN '00-17'
                WHEN x.age < 26 THEN '18-25'
                WHEN x.age < 35 THEN '26-34'
                WHEN x.age < 45 THEN '35-44'
                WHEN x.age < 55 THEN '45-54'

… (the rest is in the original file)
```

## catalog\_export.csv

[Open the file](inputs/catalog_export.csv) · CSV table, 55 KB

| release | table\_schema | table\_name | table\_type | ordinal\_position | column\_name | data\_type | length\_or\_precision | scale | is\_nullable |
|---|---|---|---|---|---|---|---|---|---|
| 26.04 | stg | clm\_hdr | TABLE | 1 | clm\_no | character varying | 14 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 2 | grp\_no | character varying | 6 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 3 | card\_no | character varying | 12 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 4 | mbr\_seq | character varying | 2 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 5 | pat\_acct\_no | character varying | 20 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 6 | prov\_npi | character varying | 10 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 7 | bill\_type | character varying | 4 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 8 | pos\_cd | character varying | 2 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 9 | admit\_dt | date |   |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 10 | disch\_dt | date |   |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 11 | drg\_cd | character varying | 3 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 12 | prin\_dx | character varying | 8 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 13 | recv\_dt | date |   |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 14 | paid\_dt | date |   |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 15 | clm\_stat | character varying | 1 |   | YES |
| 26.04 | stg | clm\_hdr | TABLE | 16 | load\_ts | timestamp without time zone |   |   | YES |
| 26.04 | stg | clm\_line | TABLE | 1 | clm\_no | character varying | 14 |   | YES |
| 26.04 | stg | clm\_line | TABLE | 2 | line\_no | integer | 32 |   | YES |
| 26.04 | stg | clm\_line | TABLE | 3 | svc\_dt | date |   |   | YES |
| 26.04 | stg | clm\_line | TABLE | 4 | proc\_cd | character varying | 5 |   | YES |
| 26.04 | stg | clm\_line | TABLE | 5 | rev\_cd | character varying | 4 |   | YES |
| 26.04 | stg | clm\_line | TABLE | 6 | line\_dx | character varying | 8 |   | YES |
| 26.04 | stg | clm\_line | TABLE | 7 | units | numeric | 7 | 1 | YES |
| 26.04 | stg | clm\_line | TABLE | 8 | billed\_amt | numeric | 11 | 2 | YES |
| 26.04 | stg | clm\_line | TABLE | 9 | allowed\_amt | numeric | 11 | 2 | YES |
| 26.04 | stg | clm\_line | TABLE | 10 | paid\_amt | numeric | 11 | 2 | YES |
| 26.04 | stg | clm\_line | TABLE | 11 | adj\_rsn\_cd | character varying | 5 |   | YES |
| 26.04 | stg | clm\_line | TABLE | 12 | load\_ts | timestamp without time zone |   |   | YES |
| 26.04 | stg | cm\_note | TABLE | 1 | note\_id | integer | 32 |   | YES |
| 26.04 | stg | cm\_note | TABLE | 2 | card\_no | character varying | 12 |   | YES |
| 26.04 | stg | cm\_note | TABLE | 3 | mbr\_seq | character varying | 2 |   | YES |
| 26.04 | stg | cm\_note | TABLE | 4 | note\_dt | date |   |   | YES |
| 26.04 | stg | cm\_note | TABLE | 5 | author\_id | character varying | 8 |   | YES |
| 26.04 | stg | cm\_note | TABLE | 6 | note\_txt | text |   |   | YES |
| 26.04 | stg | cm\_note | TABLE | 7 | load\_ts | timestamp without time zone |   |   | YES |
| 26.04 | stg | elig\_med | TABLE | 1 | file\_id | character varying | 24 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 2 | rec\_no | integer | 32 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 3 | grp\_no | character varying | 6 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 4 | card\_no | character varying | 12 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 5 | mbr\_seq | character varying | 2 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 6 | sub\_ssn | character varying | 12 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 7 | alt\_id | character varying | 12 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 8 | last\_nm | character varying | 40 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 9 | first\_nm | character varying | 30 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 10 | mid\_init | character varying | 1 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 11 | dob | date |   |   | YES |
| 26.04 | stg | elig\_med | TABLE | 12 | sex\_cd | character varying | 1 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 13 | rel\_cd | character varying | 1 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 14 | addr1 | character varying | 60 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 15 | addr2 | character varying | 40 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 16 | city | character varying | 40 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 17 | st | character varying | 2 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 18 | zip | character varying | 10 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 19 | home\_ph | character varying | 14 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 20 | cell\_ph | character varying | 14 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 21 | email\_addr | character varying | 80 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 22 | plan\_cd | character varying | 6 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 23 | cov\_tier | character varying | 3 |   | YES |
| 26.04 | stg | elig\_med | TABLE | 24 | eff\_dt | date |   |   | YES |

… (848 more rows in the original file)

## column\_profile\_26.05\_uat.csv

[Open the file](inputs/column_profile_26.05_uat.csv) · CSV table, 35 KB

| table\_schema | table\_name | column\_name | row\_ct | null\_or\_blank\_pct | distinct\_ct | min\_value | max\_value | top\_value | top\_value\_ct | pattern\_1 | pattern\_2 | pattern\_3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stg | clm\_hdr | clm\_no | 9511 | 0.0 | 9511 | E26000002 | E26037998 | E26000002 | 1 | A99999999 (100.0%) |   |   |
| stg | clm\_hdr | grp\_no | 9511 | 0.0 | 4 | 4170 | 4219 | 4170 | 3845 | 9999 (100.0%) |   |   |
| stg | clm\_hdr | card\_no | 9511 | 0.0 | 657 | TBA0700106 | TBA0703389 | TBA0701780 | 45 | AAA9999999 (100.0%) |   |   |
| stg | clm\_hdr | mbr\_seq | 9511 | 0.0 | 5 | 01 | 05 | 01 | 4753 | 99 (100.0%) |   |   |
| stg | clm\_hdr | pat\_acct\_no | 9511 | 0.0 | 9510 | A1009655 | V9999257 | MR1209391 | 2 | A9999999 (60.4%) | AA9999999 (30.1%) | A999999 (6.3%) |
| stg | clm\_hdr | prov\_npi | 9511 | 0.0 | 18 | 1181098372 | 1987340003 | 1571889484 | 710 | 9999999999 (100.0%) |   |   |
| stg | clm\_hdr | bill\_type | 9511 | 0.0 | 4 | 111 | CMS | CMS | 8106 | AAA (85.2%) | 999 (14.8%) |   |
| stg | clm\_hdr | pos\_cd | 9511 | 0.0 | 6 | 11 | 58 | 11 | 8022 | 99 (100.0%) |   |   |
| stg | clm\_hdr | admit\_dt | 9511 | 95.2 | 350 | 2024-05-19 | 2026-04-28 | 2026-02-09 | 4 |   |   |   |
| stg | clm\_hdr | disch\_dt | 9511 | 95.2 | 329 | 2024-05-24 | 2026-04-30 | 2024-08-20 | 5 |   |   |   |
| stg | clm\_hdr | drg\_cd | 9511 | 96.3 | 5 | 291 | 885 | 470 | 115 | 999 (99.4%) |   |   |
| stg | clm\_hdr | prin\_dx | 9511 | 0.0 | 37 | C18.9 | Z12.11 | I10 | 1143 | A99.9 (42.5%) | A99.99 (31.7%) | A99 (12.0%) |
| stg | clm\_hdr | recv\_dt | 9511 | 0.0 | 720 | 2024-05-19 | 2026-05-08 | 2025-11-20 | 27 |   |   |   |
| stg | clm\_hdr | paid\_dt | 9511 | 0.0 | 709 | 2024-05-28 | 2026-05-08 | 2026-05-08 | 435 |   |   |   |
| stg | clm\_hdr | clm\_stat | 9511 | 0.0 | 2 | D | P | P | 9009 | A (100.0%) |   |   |
| stg | clm\_hdr | load\_ts | 9511 | 0.0 | 1 | 2026-05-08 00:00:00 | 2026-05-08 00:00:00 | 2026-05-08 00:00:00 | 9511 |   |   |   |
| stg | clm\_line | clm\_no | 14410 | 0.0 | 9511 | E26000002 | E26037998 | E26000035 | 3 | A99999999 (100.0%) |   |   |
| stg | clm\_line | line\_no | 14410 | 0.0 | 3 | 1 | 3 | 1 | 9511 |   |   |   |
| stg | clm\_line | svc\_dt | 14410 | 0.0 | 715 | 2024-05-15 | 2026-04-29 | 2026-02-12 | 43 |   |   |   |
| stg | clm\_line | proc\_cd | 14410 | 8.6 | 10 | 71046 | H0020 | 80053 | 2776 | 99999 (97.2%) | A9999 (2.7%) |   |
| stg | clm\_line | rev\_cd | 14410 | 75.5 | 12 | 0116 | 1002 | 0301 | 669 | 9999 (99.9%) |   |   |
| stg | clm\_line | line\_dx | 14410 | 43.8 | 30 | E10.9 | Z71.51 | I10 | 1021 | A99.9 (44.2%) | A99.99 (29.6%) | A99 (12.6%) |
| stg | clm\_line | units | 14410 | 0.0 | 1 | 1.0 | 1.0 | 1.0 | 14410 |   |   |   |
| stg | clm\_line | billed\_amt | 14410 | 0.0 | 12982 | 15.26 | 94292.00 | 16090.80 | 5 |   |   |   |
| stg | clm\_line | allowed\_amt | 14410 | 0.0 | 11083 | 10.00 | 42860.00 | 3600.00 | 21 |   |   |   |
| stg | clm\_line | paid\_amt | 14410 | 0.0 | 11115 | 5.00 | 42860.00 | 3600.00 | 15 |   |   |   |
| stg | clm\_line | adj\_rsn\_cd | 14410 | 25.1 | 3 | CO45 | PR1 | CO45 | 7223 | AA99 (66.9%) | AA9 (33.1%) |   |
| stg | clm\_line | load\_ts | 14410 | 0.0 | 1 | 2026-05-08 00:00:00 | 2026-05-08 00:00:00 | 2026-05-08 00:00:00 | 14410 |   |   |   |
| stg | cm\_note | note\_id | 169 | 0.0 | 169 | 1 | 169 | 1 | 1 |   |   |   |
| stg | cm\_note | card\_no | 169 | 0.0 | 153 | TBA0700106 | TBA0703389 | TBA0701418 | 3 | AAA9999999 (100.0%) |   |   |
| stg | cm\_note | mbr\_seq | 169 | 0.0 | 5 | 01 | 05 | 01 | 77 | 99 (100.0%) |   |   |
| stg | cm\_note | note\_dt | 169 | 0.0 | 142 | 2025-01-02 | 2026-04-27 | 2025-05-08 | 3 |   |   |   |
| stg | cm\_note | author\_id | 169 | 0.0 | 3 | CM04 | CM11 | CM04 | 57 | AA99 (100.0%) |   |   |
| stg | cm\_note | note\_txt | 169 | 0.0 | 49 | Detox completed 2/14, step down to residential at Cane River | Spoke w/ spouse. Surgery went well, home health ordered x 3 | Dialysis 3x/wk started. Medicare 30 mo coordination period e | 33 |   |   |   |
| stg | cm\_note | load\_ts | 169 | 0.0 | 1 | 2026-05-08 00:00:00 | 2026-05-08 00:00:00 | 2026-05-08 00:00:00 | 169 |   |   |   |
| stg | elig\_cobra | file\_id | 53 | 0.0 | 1 | COBRA\_20260507.txt | COBRA\_20260507.txt | COBRA\_20260507.txt | 53 |   |   |   |
| stg | elig\_cobra | rec\_no | 53 | 0.0 | 53 | 1 | 53 | 1 | 1 |   |   |   |
| stg | elig\_cobra | grp\_no | 53 | 0.0 | 3 | 4170 | 4202 | 4170 | 41 | 9999 (100.0%) |   |   |
| stg | elig\_cobra | card\_no | 53 | 0.0 | 29 | TBA0700207 | TBA0702795 | TBA0700465 | 5 | AAA9999999 (100.0%) |   |   |
| stg | elig\_cobra | mbr\_seq | 53 | 0.0 | 5 | 01 | 05 | 01 | 29 | 99 (100.0%) |   |   |
| stg | elig\_cobra | admin\_ref | 53 | 0.0 | 53 | CA-11675 | CA-97689 | CA-11675 | 1 | AA-99999 (100.0%) |   |   |
| stg | elig\_cobra | qb\_ssn | 53 | 0.0 | 53 | 904306776 | 999822995 | 904306776 | 1 | 999999999 (100.0%) |   |   |
| stg | elig\_cobra | qb\_last\_nm | 53 | 0.0 | 21 | Alexander | Williams | Broussard | 5 |   |   |   |
| stg | elig\_cobra | qb\_first\_nm | 53 | 0.0 | 29 | Amy | Yvette | Eric | 4 |   |   |   |
| stg | elig\_cobra | qb\_dob | 53 | 0.0 | 53 | 1932-04-07 | 2022-05-25 | 1932-04-07 | 1 |   |   |   |
| stg | elig\_cobra | qb\_sex | 53 | 0.0 | 2 | F | M | M | 32 | A (100.0%) |   |   |
| stg | elig\_cobra | qb\_rel | 53 | 0.0 | 3 | C | S | E | 29 | A (100.0%) |   |   |
| stg | elig\_cobra | mail\_addr1 | 53 | 0.0 | 29 | 1213 Loreauville Rd | 9507 Corinne Dr | 2982 Weeks Ave | 5 |   |   |   |
| stg | elig\_cobra | mail\_addr2 | 53 | 56.6 | 13 | Apt 22 | Lot 59 | Lot 44 | 5 |   |   |   |
| stg | elig\_cobra | mail\_city | 53 | 0.0 | 11 | Abbeville | St. Martinville | Galveston | 15 |   |   |   |
| stg | elig\_cobra | mail\_st | 53 | 0.0 | 3 | LA | TX | LA | 37 | AA (100.0%) |   |   |
| stg | elig\_cobra | mail\_zip | 53 | 0.0 | 16 | 39520 | 77550 | 77550 | 15 | 99999 (94.3%) | 99999-9999 (5.7%) |   |
| stg | elig\_cobra | day\_ph | 53 | 0.0 | 44 | 337-555-0103 | 337-555-0198 | 337-555-0136 | 3 | 999-999-9999 (100.0%) |   |   |
| stg | elig\_cobra | email | 53 | 24.5 | 41 | amy.moore80@example.com | yvette.latiolais64@example.com | amy.moore80@example.com | 1 |   |   |   |
| stg | elig\_cobra | plan\_cd | 53 | 0.0 | 5 | CBMX | VRP1 | CBP1 | 27 | AAA9 (79.2%) | AAAA (20.8%) |   |
| stg | elig\_cobra | cov\_tier | 53 | 0.0 | 4 | EC | FAM | FAM | 23 | AA (56.6%) | AAA (43.4%) |   |
| stg | elig\_cobra | qual\_event\_cd | 53 | 0.0 | 4 | DEPAGE | TERM | DEPAGE | 20 | AAAAAA (56.6%) | AAAA (24.5%) | AAAAA (18.9%) |
| stg | elig\_cobra | qual\_event\_dt | 53 | 0.0 | 27 | 2016-01-01 | 2025-07-01 | 2016-02-01 | 5 |   |   |   |
| stg | elig\_cobra | elect\_ind | 53 | 0.0 | 2 | N | Y | Y | 46 | A (100.0%) |   |   |

… (389 more rows in the original file)

## email\_SL-50\_v2\_or\_v3.eml

[Open the file](inputs/email_SL-50_v2_or_v3.eml) · email, 2 KB

```
From: Lars Campbell <lars.campbell@tortuebenefits.com>
To: Keoni Evans <keoni.evans@tortuebenefits.com>
Cc: Tyler Roberts <tyler.roberts@tortuebenefits.com>, Ama Perez <ama.perez@tortuebenefits.com>
Date: Mon, 11 May 2026 16:42:00 -0500
Subject: RE: SL-50 v2 or v3 for June

Keoni,

I ran both against the UAT refresh this afternoon, group 4170, as of 4/30. Specific is $175,000, so the notice line is $87,500.

Claimant   v2 YTD_PAID   v3 YTD_PAID
1           214,405.52    214,405.52
2           167,725.65    167,725.65
3           143,929.11    143,929.11
4           123,271.23    123,271.23
5           111,819.86     93,219.86
6           111,599.99    not on file
7           109,400.01    109,400.01
8           102,217.48    not on file
9            98,846.99     98,846.99

I have not looked into why. Back in the office Thursday.

Lars

-----Original Message-----
From: Tyler Roberts
Sent: Monday, May 11, 2026 1:15 PM
To: Ama Perez; Keoni Evans
Cc: Lars Campbell
Subject: RE: SL-50 v2 or v3 for June

v3 is tested and in the package. If the BH2 question is what is holding things up, turn JB-312 on and JB-310 and JB-311 off and we are done. Five minutes. v3 also builds the ID from the card number so the repair job is not needed.

Tyler

-----Original Message-----
From: Ama Perez
Sent: Monday, May 11, 2026 11:50 AM
To: Tyler Roberts; Keoni Evans
Cc: Lars Campbell
Subject: SL-50 v2 or v3 for June

I had Jessica Wallace at Calcasieu Re on the phone about the June layout. She does not mind a new field. Two things she was firm about:

1. The policy reimburses on everything the plan paid for the person, medical and pharmacy, no carve-outs. YTD has to be the whole number.
2. A claimant must be on the notice the first month they cross 50%. They turned down a late one for another client in March, about $60,000.

She would also like to keep the nurse note. Says it is the only thing in the file that tells her where a case is going.

Which one are we running?

Ama Perez
Extract Operations
Tortue Benefit Administrators, LLC
```

## exhibit\_D\_SA-2023-041.docx

[Open the file](inputs/exhibit_D_SA-2023-041.docx) · Word document, 39 KB

**EXHIBIT D**

**METADATA AND DATA HANDLING**

to Administrative Services Agreement SA-2023-041, as added by Amendment 2, effective March 1, 2026, between Tortue Benefit Administrators, LLC, Lafayette, Louisiana (“Administrator”) and Cote Blanche Marine Contractors, Inc., New Iberia, Louisiana, as sponsor of the Cote Blanche Marine Contractors, Inc. Employee Health Plan (the “Plan”), group 4170.

**D.1 Scope**

This Exhibit applies to the seven recurring files in D.7 and to every table, view and program in Administrator’s data warehouse that feeds them.

**D.2 Classes**

> 1\. General. Plan design, codes and reference values. Nothing about a person.
>
> 2\. De-identified or aggregate. Meets 45 CFR 164.514(b), or is a total over at least 11 people from which nothing about one of them can be picked out.
>
> 3\. Personal. Identifies a person, or is enrollment, claim or health information held with something that does.
>
> 4\. Restricted. Social Security numbers, and substance use disorder information.

**D.3 How a class is set**

> \(a\) A column takes the highest class of anything it is made from, through however many steps.
>
> \(b\) A data steward may raise a class. A class is lowered only by an approval recorded by Administrator’s privacy officer, naming the column, how it is made, and the file it is for.
>
> \(c\) An approval covers the column as it was made when the approval was given.

**D.4 The repository**

Administrator shall keep a metadata repository which, for each release of the warehouse, records:

> \(a\) every table, view and column, with its type;
>
> \(b\) for each column, what it is made from and how, back to the file it first arrived in;
>
> \(c\) the business name, definition and steward;
>
> \(d\) the class, what set it, and any approval relied on;
>
> \(e\) each field of each file in D.7, the column behind it, and the release decision under D.5;
>
> \(f\) what changed from the release before.

The repository keeps earlier releases when a new one is loaded. It is built from the release files by a program that runs unattended, and gives the same result when run again on the same files.

**D.5 Release decisions**

Every field in a file has one of three decisions: release as is; release with a change; or withhold. The files are working tools of the Plan. A field that the law and this Exhibit allow the recipient to have shall be sent, and where a change is needed it shall be the least that cures the problem.

**D.6 Substance use disorder information**

Substance use disorder information is Class 4 wherever it appears and whatever it is called. It does not leave Administrator in any file that has a row for each person or each claim, whether the person is shown by name or by code. This includes anything from which the recipient could tell that a person in the file has, or has been treated for, such a disorder. Dollar totals may include these claims if nothing in the file shows that they do.

**D.7 Files and recipients**

| **File** | **Recipient**                                 | **Standing**                              | **What the recipient may have**                                                                                                                                          |
|----------|-----------------------------------------------|-------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SL-50    | Calcasieu Re                                  | Stop-loss carrier                         | Claimants at or over 50% of the specific deductible, by name and plan-issued ID, with amounts, leading diagnosis and clinical outlook. No SSN.                           |
| BRK-DEID | Teche Ridge Benefit Consultants               | Broker. Not a business associate          | De-identified data only, under 45 CFR 164.514(b)(2).                                                                                                                     |
| HR-ELIG  | Cote Blanche HR                               | Plan sponsor, as employer                 | Enrollment and contribution information for employees and dependents, including the subscriber’s SSN. Nothing that comes from claims.                                    |
| SPN-SUM  | Cote Blanche Finance                          | Plan sponsor, as employer                 | Class 2 totals by month, plan option and service category.                                                                                                               |
| CARE     | Magnolia Bridge Care Management               | Business associate                        | Members with diabetes, heart failure, COPD, asthma, coronary disease, hypertension or depression: identity, contact details, those conditions, and who is treating them. |
| IDCARD   | Cypress Print & Mail                          | Business associate                        | What is printed on the card and needed to mail it. No SSN.                                                                                                               |
| BENCH    | Gulf South Employer Health Data Collaborative | Data use agreement dated January 20, 2025 | Limited data set under 45 CFR 164.514(e). Claim lines, with codes.                                                                                                       |

**D.8 Notice**

Administrator tells the Plan’s privacy officer of any field already sent that should not have been, within five business days of finding it.

For the Plan: Christine Bowman, Privacy Officer Date: February 24, 2026

For Administrator: Gregory Ferguson, Vice President, Client Services Date: February 26, 2026

## extract\_field\_list.csv

[Open the file](inputs/extract_field_list.csv) · CSV table, 12 KB

| feed\_id | feed\_name | recipient | group\_filter | field\_pos | field\_name | source\_object | source\_column | mask\_rule | from\_release | to\_release |
|---|---|---|---|---|---|---|---|---|---|---|
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 1 | GRP\_NO | mart.stoploss\_claimant | grp\_no | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 2 | CLMT\_ID | mart.stoploss\_claimant | claimant\_id | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 3 | CLMT\_LAST | mart.stoploss\_claimant | claimant\_last | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 4 | CLMT\_FIRST | mart.stoploss\_claimant | claimant\_first | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 5 | CLMT\_DOB | mart.stoploss\_claimant | claimant\_dob | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 6 | SEX | mart.stoploss\_claimant | sex\_cd | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 7 | REL | mart.stoploss\_claimant | rel\_cd | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 8 | PLAN | mart.stoploss\_claimant | plan\_cd | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 9 | SPEC\_DED | mart.stoploss\_claimant | spec\_ded\_amt | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 10 | YTD\_PAID | mart.stoploss\_claimant | ytd\_paid\_amt | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 11 | PCT\_SPEC | mart.stoploss\_claimant | pct\_of\_spec | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 12 | TOP\_DX | mart.stoploss\_claimant | top\_dx\_cd | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 13 | TOP\_DX\_DESC | mart.stoploss\_claimant | top\_dx\_desc | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 14 | LINES\_HELD | mart.stoploss\_claimant | lines\_held\_ct | NONE | 26.05 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 15 | LAST\_SVC\_DT | mart.stoploss\_claimant | last\_svc\_dt | NONE | 24.06 |   |
| SL-50 | Stop-loss 50% notice | Calcasieu Re | 4170 | 16 | CM\_SUMMARY | mart.stoploss\_claimant | cm\_summary | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 1 | MBR\_REF | mart.broker\_claim | mbr\_ref | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 2 | FAM\_REF | mart.broker\_claim | card\_no | LAST4 | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 3 | AGE\_BAND | mart.broker\_claim | age\_band | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 4 | SEX | mart.broker\_claim | sex\_cd | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 5 | REL | mart.broker\_claim | rel\_cd | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 6 | ZIP3 | mart.broker\_claim | zip | ZIP3 | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 7 | DIVISION | mart.broker\_claim | emp\_div | NONE | 24.06 | 26.04 |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 7 | SITE | mart.broker\_claim | site\_nm | NONE | 26.05 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 8 | PLAN | mart.broker\_claim | plan\_cd | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 9 | SVC\_MONTH | mart.broker\_claim | svc\_dt | YYYYMM | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 10 | PAID\_YR | mart.broker\_claim | paid\_dt | YYYY | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 11 | LOS\_DAYS | mart.broker\_claim | los\_days | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 12 | DX\_GROUP | mart.broker\_claim | dx\_group | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 13 | SVC\_CAT | mart.broker\_claim | svc\_cat | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 14 | CLM\_SEQ | mart.broker\_claim | clm\_seq | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 15 | ALLOWED\_AMT | mart.broker\_claim | allowed\_amt | NONE | 24.06 |   |
| BRK-DEID | Broker renewal claims | Teche Ridge Benefit Consultants | 4170 | 16 | PAID\_AMT | mart.broker\_claim | paid\_amt | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 1 | SUB\_SSN | mart.v\_sponsor\_elig | sub\_ssn | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 2 | BADGE\_NO | mart.v\_sponsor\_elig | badge\_no | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 3 | LAST\_NAME | mart.v\_sponsor\_elig | last\_nm | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 4 | FIRST\_NAME | mart.v\_sponsor\_elig | first\_nm | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 5 | BIRTH\_DT | mart.v\_sponsor\_elig | dob | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 6 | REL | mart.v\_sponsor\_elig | rel\_cd | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 7 | PLAN | mart.v\_sponsor\_elig | plan\_cd | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 8 | TIER | mart.v\_sponsor\_elig | cov\_tier | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 9 | EFF\_DT | mart.v\_sponsor\_elig | eff\_dt | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 10 | TERM\_DT | mart.v\_sponsor\_elig | term\_dt | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 11 | TERM\_RSN | mart.v\_sponsor\_elig | term\_rsn\_cd | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 12 | DIV\_CD | mart.v\_sponsor\_elig | emp\_div | NONE | 24.06 | 26.04 |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 12 | SITE\_CD | mart.v\_sponsor\_elig | site\_cd | NONE | 26.05 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 13 | EE\_CONTRIB | mart.v\_sponsor\_elig | ee\_contrib\_amt | NONE | 24.06 |   |
| HR-ELIG | Sponsor eligibility | Cote Blanche HR | 4170 | 14 | LAST\_ACTV\_DT | mart.v\_sponsor\_elig | last\_actv\_dt | NONE | 24.06 |   |
| SPN-SUM | Sponsor claims summary | Cote Blanche Finance | 4170 | 1 | RPT\_MONTH | mart.sponsor\_summary | rpt\_month | NONE | 24.06 |   |
| SPN-SUM | Sponsor claims summary | Cote Blanche Finance | 4170 | 2 | PLAN | mart.sponsor\_summary | plan\_cd | NONE | 24.06 |   |
| SPN-SUM | Sponsor claims summary | Cote Blanche Finance | 4170 | 3 | SVC\_CAT | mart.sponsor\_summary | svc\_cat | NONE | 24.06 |   |
| SPN-SUM | Sponsor claims summary | Cote Blanche Finance | 4170 | 4 | MBR\_CT | mart.sponsor\_summary | mbr\_ct | NONE | 24.06 |   |
| SPN-SUM | Sponsor claims summary | Cote Blanche Finance | 4170 | 5 | LINE\_CT | mart.sponsor\_summary | line\_ct | NONE | 24.06 |   |
| SPN-SUM | Sponsor claims summary | Cote Blanche Finance | 4170 | 6 | PAID\_AMT | mart.sponsor\_summary | paid\_amt | NONE | 24.06 |   |
| SPN-SUM | Sponsor claims summary | Cote Blanche Finance | 4170 | 7 | PAID\_PER\_MBR | mart.sponsor\_summary | paid\_per\_mbr | NONE | 24.06 |   |
| SPN-SUM | Sponsor claims summary | Cote Blanche Finance | 4170 | 8 | MAX\_LINE\_AMT | mart.sponsor\_summary | max\_line\_amt | NONE | 26.05 |   |
| CARE | Care management roster | Magnolia Bridge Care Management | 4170 | 1 | MBR\_ID | mart.care\_roster | mbr\_id | NONE | 24.06 |   |
| CARE | Care management roster | Magnolia Bridge Care Management | 4170 | 2 | LAST\_NAME | mart.care\_roster | last\_nm | NONE | 24.06 |   |
| CARE | Care management roster | Magnolia Bridge Care Management | 4170 | 3 | FIRST\_NAME | mart.care\_roster | first\_nm | NONE | 24.06 |   |

… (48 more rows in the original file)

## job\_control.csv

[Open the file](inputs/job_control.csv) · CSV table, 5 KB

| release | environment | job\_id | job\_name | call | enabled | schedule | last\_run | last\_status | rows\_out |
|---|---|---|---|---|---|---|---|---|---|
| 26.04 | PROD | JB-100 | BenTrak, claims, pharmacy, HR and note files to stg | file loader | Y | daily 01:10 | 2026-05-08 02:00 | OK |   |
| 26.04 | PROD | JB-200 | Provider dimension | core.sp\_load\_dim\_provider() | Y | daily 02:00 | 2026-05-08 02:02 | OK |   |
| 26.04 | PROD | JB-205 | Member dimension | core.sp\_load\_dim\_member() | Y | daily 02:05 | 2026-05-08 02:04 | OK |   |
| 26.04 | PROD | JB-210 | Claim line fact | core.sp\_load\_fct\_claim\_line() | Y | daily 02:20 | 2026-05-08 02:06 | OK |   |
| 26.04 | PROD | JB-215 | Pharmacy fact | core.sp\_load\_fct\_rx() | Y | daily 02:50 | 2026-05-08 02:08 | OK |   |
| 26.04 | PROD | JB-220 | Member conditions | core.sp\_load\_mbr\_condition(:asof) | Y | daily 03:00 | 2026-05-08 02:10 | OK |   |
| 26.04 | PROD | JB-225 | Member activity | core.sp\_load\_mbr\_activity() | Y | daily 03:05 | 2026-05-08 02:12 | OK |   |
| 26.04 | PROD | JB-310 | Stop-loss claimants | mart.sp\_load\_stoploss\_v2(:asof) | Y | monthly day 3 04:00 | 2026-05-03 02:14 | OK |   |
| 26.04 | PROD | JB-311 | Stop-loss ID repair | mart.sp\_fix\_claimant\_id() | Y | monthly day 3 04:10 | 2026-05-03 02:16 | OK |   |
| 26.04 | PROD | JB-320 | Broker claims | mart.sp\_load\_broker\_claim(:asof) | Y | monthly day 3 04:20 | 2026-05-03 02:20 | OK |   |
| 26.04 | PROD | JB-330 | Sponsor summary | mart.sp\_load\_sponsor\_summary(:asof) | Y | monthly day 3 04:30 | 2026-05-03 02:22 | OK |   |
| 26.04 | PROD | JB-340 | Care roster | mart.sp\_load\_care\_roster() | Y | weekly Mon 04:00 | 2026-05-04 02:24 | OK |   |
| 26.04 | PROD | JB-350 | Benchmark extract 2024 | mart.sp\_load\_bench\_lds\_2024(:asof) | N | quarterly day 10 05:00 | 2024-10-10 05:00 | OK |   |
| 26.04 | PROD | JB-351 | Benchmark extract | mart.sp\_load\_bench\_lds(:asof) | Y | quarterly day 10 05:00 | 2026-04-10 05:00 | OK |   |
| 26.04 | PROD | JB-400 | Provider scorecard | mart.sp\_load\_provider\_scorecard(:asof) | Y | monthly day 5 05:00 | 2026-05-05 02:30 | OK |   |
| 26.04 | PROD | JB-405 | Finance month | mart.sp\_load\_fin\_month(:asof) | Y | monthly day 5 05:10 | 2026-05-05 02:32 | OK |   |
| 26.04 | PROD | JB-900 | Extract SL-50 | extract engine SL-50 | Y | monthly day 3 06:00 | 2026-05-03 02:34 | OK |   |
| 26.04 | PROD | JB-901 | Extract BRK-DEID | extract engine BRK-DEID | Y | monthly day 3 06:05 | 2026-05-03 02:36 | OK |   |
| 26.04 | PROD | JB-902 | Extract HR-ELIG | extract engine HR-ELIG | Y | weekly Mon 06:00 | 2026-05-04 02:38 | OK |   |
| 26.04 | PROD | JB-903 | Extract SPN-SUM | extract engine SPN-SUM | Y | monthly day 3 06:10 | 2026-05-03 02:40 | OK |   |
| 26.04 | PROD | JB-904 | Extract CARE | extract engine CARE | Y | weekly Mon 06:10 | 2026-05-04 02:42 | OK |   |
| 26.04 | PROD | JB-905 | Extract IDCARD | extract engine IDCARD | Y | weekly Mon 06:20 | 2026-05-04 02:44 | OK |   |
| 26.04 | PROD | JB-906 | Extract BENCH | extract engine BENCH | Y | quarterly day 10 06:00 | 2026-04-10 05:00 | OK |   |
| 26.05 | UAT | JB-100 | BenTrak, COBRA, claims, pharmacy, HR and note files to stg | file loader | Y | daily 01:10 | 2026-05-10 13:00 | OK |   |
| 26.05 | UAT | JB-200 | Provider dimension | core.sp\_load\_dim\_provider() | Y | daily 02:00 | 2026-05-10 13:02 | OK | 18 |
| 26.05 | UAT | JB-205 | Member dimension | core.sp\_load\_dim\_member() | Y | daily 02:05 | 2026-05-10 13:04 | OK | 1419 |
| 26.05 | UAT | JB-210 | Claim line fact | core.sp\_load\_fct\_claim\_line() | Y | daily 02:20 | 2026-05-10 13:06 | OK | 13570 |
| 26.05 | UAT | JB-215 | Pharmacy fact | core.sp\_load\_fct\_rx() | Y | daily 02:50 | 2026-05-10 13:08 | OK | 6525 |
| 26.05 | UAT | JB-220 | Member conditions | core.sp\_load\_mbr\_condition(:asof) | Y | daily 03:00 | 2026-05-10 13:10 | OK | 740 |
| 26.05 | UAT | JB-225 | Member activity | core.sp\_load\_mbr\_activity() | Y | daily 03:05 | 2026-05-10 13:12 | OK | 1419 |
| 26.05 | UAT | JB-310 | Stop-loss claimants | mart.sp\_load\_stoploss\_v2(:asof) | Y | monthly day 3 04:00 | 2026-05-10 13:14 | OK | 9 |
| 26.05 | UAT | JB-311 | Stop-loss ID repair | mart.sp\_fix\_claimant\_id() | Y | monthly day 3 04:10 | 2026-05-10 13:16 | OK | 1 |
| 26.05 | UAT | JB-312 | Stop-loss claimants v3 | mart.sp\_load\_stoploss\_v3(:asof) | N | monthly day 3 04:00 |   |   |   |
| 26.05 | UAT | JB-320 | Broker claims | mart.sp\_load\_broker\_claim(:asof) | Y | monthly day 3 04:20 | 2026-05-10 13:20 | OK | 13570 |
| 26.05 | UAT | JB-330 | Sponsor summary | mart.sp\_load\_sponsor\_summary(:asof) | Y | monthly day 3 04:30 | 2026-05-10 13:22 | OK | 227 |
| 26.05 | UAT | JB-340 | Care roster | mart.sp\_load\_care\_roster() | Y | weekly Mon 04:00 | 2026-05-10 13:24 | OK | 511 |
| 26.05 | UAT | JB-350 | Benchmark extract 2024 | mart.sp\_load\_bench\_lds\_2024(:asof) | N | quarterly day 10 05:00 | 2024-10-10 05:00 | OK |   |
| 26.05 | UAT | JB-351 | Benchmark extract | mart.sp\_load\_bench\_lds(:asof) | Y | quarterly day 10 05:00 | 2026-05-10 13:28 | OK | 6689 |
| 26.05 | UAT | JB-400 | Provider scorecard | mart.sp\_load\_provider\_scorecard(:asof) | Y | monthly day 5 05:00 | 2026-05-10 13:30 | OK | 18 |
| 26.05 | UAT | JB-405 | Finance month | mart.sp\_load\_fin\_month(:asof) | Y | monthly day 5 05:10 | 2026-05-10 13:32 | OK | 100 |
| 26.05 | UAT | JB-900 | Extract SL-50 | extract engine SL-50 | Y | monthly day 3 06:00 | 2026-05-10 13:34 | OK | 9 |
| 26.05 | UAT | JB-901 | Extract BRK-DEID | extract engine BRK-DEID | Y | monthly day 3 06:05 | 2026-05-10 13:36 | OK | 5510 |
| 26.05 | UAT | JB-902 | Extract HR-ELIG | extract engine HR-ELIG | Y | weekly Mon 06:00 | 2026-05-10 13:38 | OK | 560 |
| 26.05 | UAT | JB-903 | Extract SPN-SUM | extract engine SPN-SUM | Y | monthly day 3 06:10 | 2026-05-10 13:40 | OK | 113 |
| 26.05 | UAT | JB-904 | Extract CARE | extract engine CARE | Y | weekly Mon 06:10 | 2026-05-10 13:42 | OK | 219 |
| 26.05 | UAT | JB-905 | Extract IDCARD | extract engine IDCARD | Y | weekly Mon 06:20 | 2026-05-10 13:44 | OK | 520 |
| 26.05 | UAT | JB-906 | Extract BENCH | extract engine BENCH | Y | quarterly day 10 06:00 | 2026-05-10 13:46 | OK | 2733 |

## ref\_codes\_26.05.csv

[Open the file](inputs/ref_codes_26.05.csv) · CSV table, 5 KB

| ref\_table | code\_type | code\_from | code\_to | value | description | attributes |
|---|---|---|---|---|---|---|
| ref.dx\_group | dx\_prefix | E08 | E08 | DM | Diabetes | outreach\_rank=2 |
| ref.dx\_group | dx\_prefix | E09 | E09 | DM | Diabetes | outreach\_rank=2 |
| ref.dx\_group | dx\_prefix | E10 | E10 | DM | Diabetes | outreach\_rank=2 |
| ref.dx\_group | dx\_prefix | E11 | E11 | DM | Diabetes | outreach\_rank=2 |
| ref.dx\_group | dx\_prefix | E13 | E13 | DM | Diabetes | outreach\_rank=2 |
| ref.dx\_group | dx\_prefix | I50 | I50 | HF | Heart failure | outreach\_rank=3 |
| ref.dx\_group | dx\_prefix | J44 | J44 | COPD | Chronic obstructive pulmonary disease | outreach\_rank=2 |
| ref.dx\_group | dx\_prefix | J45 | J45 | AST | Asthma | outreach\_rank=1 |
| ref.dx\_group | dx\_prefix | I25 | I25 | CAD | Coronary artery disease | outreach\_rank=2 |
| ref.dx\_group | dx\_prefix | I10 | I10 | HTN | Hypertension | outreach\_rank=1 |
| ref.dx\_group | dx\_prefix | I11 | I11 | HTN | Hypertension | outreach\_rank=1 |
| ref.dx\_group | dx\_prefix | I12 | I12 | HTN | Hypertension | outreach\_rank=1 |
| ref.dx\_group | dx\_prefix | I13 | I13 | HTN | Hypertension | outreach\_rank=1 |
| ref.dx\_group | dx\_prefix | F32 | F32 | BH1 | Depression | outreach\_rank=3 |
| ref.dx\_group | dx\_prefix | F33 | F33 | BH1 | Depression | outreach\_rank=3 |
| ref.dx\_group | dx\_prefix | F10 | F10 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.dx\_group | dx\_prefix | F11 | F11 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.dx\_group | dx\_prefix | F12 | F12 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.dx\_group | dx\_prefix | F13 | F13 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.dx\_group | dx\_prefix | F14 | F14 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.dx\_group | dx\_prefix | F15 | F15 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.dx\_group | dx\_prefix | F16 | F16 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.dx\_group | dx\_prefix | F17 | F17 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.dx\_group | dx\_prefix | F18 | F18 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.dx\_group | dx\_prefix | F19 | F19 | BH2 | Behavioral health, other | outreach\_rank=4 |
| ref.svc\_cat | REV | 0116 | 0116 | IPD | Inpatient detoxification | prio=1 |
| ref.svc\_cat | REV | 0126 | 0126 | IPD | Inpatient detoxification | prio=1 |
| ref.svc\_cat | REV | 0136 | 0136 | IPD | Inpatient detoxification | prio=1 |
| ref.svc\_cat | REV | 0906 | 0906 | IOP | Intensive outpatient, chemical dependency | prio=1 |
| ref.svc\_cat | REV | 0944 | 0945 | IOP | Intensive outpatient, chemical dependency | prio=1 |
| ref.svc\_cat | REV | 1002 | 1002 | RES | Residential, chemical dependency | prio=1 |
| ref.svc\_cat | HCPCS | H0020 | H0020 | OTP | Opioid treatment program | prio=1 |
| ref.svc\_cat | HCPCS | G2067 | G2080 | OTP | Opioid treatment program | prio=1 |
| ref.svc\_cat | POS | 58 | 58 | OTP | Opioid treatment program | prio=2 |
| ref.svc\_cat | POS | 55 | 55 | RES | Residential, chemical dependency | prio=2 |
| ref.svc\_cat | HCPCS | H0010 | H0015 | IOP | Intensive outpatient, chemical dependency | prio=1 |
| ref.svc\_cat | REV | 0114 | 0114 | IPB | Inpatient psychiatric | prio=1 |
| ref.svc\_cat | REV | 0124 | 0124 | IPB | Inpatient psychiatric | prio=1 |
| ref.svc\_cat | REV | 0450 | 0459 | ER | Emergency room | prio=2 |
| ref.svc\_cat | REV | 0360 | 0369 | OPS | Outpatient surgery | prio=3 |
| ref.svc\_cat | REV | 0100 | 0219 | IPM | Inpatient medical and surgical | prio=5 |
| ref.svc\_cat | REV | 0300 | 0319 | LAB | Laboratory | prio=4 |
| ref.svc\_cat | REV | 0320 | 0359 | RAD | Radiology | prio=4 |
| ref.svc\_cat | HCPCS | 80047 | 89398 | LAB | Laboratory | prio=4 |
| ref.svc\_cat | HCPCS | 70010 | 79999 | RAD | Radiology | prio=4 |
| ref.svc\_cat | HCPCS | 99202 | 99499 | OV | Office and professional visits | prio=6 |
| ref.svc\_cat | HCPCS | 90785 | 90899 | PSY | Outpatient psychotherapy | prio=5 |
| ref.site | site\_cd | NIB | NIB | NIB | New Iberia Yard | LA |
| ref.site | site\_cd | FOU | FOU | FOU | Port Fourchon Base | LA |
| ref.site | site\_cd | MCD | MCD | MCD | Morgan City Dock | LA |
| ref.site | site\_cd | HOU | HOU | HOU | Houma Shop | LA |
| ref.site | site\_cd | LAF | LAF | LAF | Lafayette Office | LA |
| ref.site | site\_cd | GAL | GAL | GAL | Galveston Dock | TX |
| ref.site | site\_cd | FLT | FLT | FLT | Vessel crew, no fixed site |   |
| ref.plan | plan\_cd | CBP1 | CBP1 | CBP1 | Cote Blanche PPO 1000 | spec\_ded=175000; rx\_bin=610455; rx\_pcn=TBARX1; ee\_contrib=142.50 |
| ref.plan | plan\_cd | CBP2 | CBP2 | CBP2 | Cote Blanche HDHP 3300 | spec\_ded=175000; rx\_bin=610455; rx\_pcn=TBARX1; ee\_contrib=78.25 |
| ref.plan | plan\_cd | CBMX | CBMX | CBMX | Cote Blanche Mariner Plus | spec\_ded=175000; rx\_bin=610455; rx\_pcn=TBARX1; ee\_contrib=188.00 |
| ref.plan | plan\_cd | VRP1 | VRP1 | VRP1 | Rice Growers PPO 1500 | spec\_ded=125000; rx\_bin=610455; rx\_pcn=TBARX2; ee\_contrib=131.00 |
| ref.plan | plan\_cd | PAM1 | PAM1 | PAM1 | Petit Anse PPO 2000 | spec\_ded=100000; rx\_bin=610455; rx\_pcn=TBARX2; ee\_contrib=119.75 |

… (5 more rows in the original file)

## release\_notes\_26.05.pdf

[Open the file](inputs/release_notes_26.05.pdf) · PDF, 5 KB

```
BDW release 26.05: release notes
Tortue Benefit Administrators, LLC. Prepared by Tyler Roberts, May 8, 2026. UAT refreshed from production May 8, full run May
10. Go-live Monday, June 1, 2026. Next release 26.06, June 29.
Changes
Ticket
By
What changed
Where
CHG-2287
LC
Reference values reloaded from ICD-10-CM FY2026 and UB-04. No change to
condition groups or service categories.
ref
CHG-2288
TR
COBRA administrator’s eligibility file loaded to stg.elig_cobra and added to
core.v_elig_all, elected members only. COBRA members were keyed by hand into
BenTrak until now. 53 rows on the first file, 46 elected.
stg, core
CHG-2290
TR
Stop-loss v3. Holds BH2 lines back from the carrier and counts them. Goes out
with the release but stays off in job control until the carrier accepts the new layout.
LINES_HELD is added to SL-50 now so the layout changes once.
mart, SL-50
CHG-2291
TR
core.dim_member.pers_key renamed mbr_link_key. Contents the same. Steward
found “pers” read as “personal”.
core
CHG-2293
TR
Claim and pharmacy amounts widened from numeric(11,2) to numeric(13,2),
staging through marts.
all
CHG-2294
TR
Cote Blanche closed its payroll divisions March 31. emp_div dropped. site_cd
added from the HR file, a different value with a different meaning. BRK-DEID
shows the site name and HR-ELIG the site code where the division used to be.
core, mart, BRK-DEID,
HR-ELIG
CHG-2296
TR
Medicare secondary payer recovery. BenTrak now sends the CMS beneficiary ID
in ATTR_3 and the member load takes it from there. Crew rotation moves out of
the spare attribute to its own column, rotation_cd.
core
CHG-2297
LC
Outreach track T1 to T4 on the care roster, at Magnolia Bridge’s request. Taken
from outreach_rank in ref.dx_group, highest rank wins.
mart, CARE
CHG-2298
TR
Provider names widened from 40 to 60 characters.
stg, core, mart
CHG-2299
TR
BRK-DEID age bands: 85 and over split into 85-89, 90-94 and 95+. Teche Ridge
needs them to price the retiree tail.
mart, BRK-DEID
CHG-2301
TR
Sponsor summary run time down from 19 minutes to 40 seconds. Distinct count
taken out of the row filter. Cut-off stays at 11.
mart
CHG-2303
LC
MAX_LINE_AMT added to SPN-SUM. Cote Blanche Finance asked for a
large-claim signal.
mart, SPN-SUM
Files in the release package
• bdw_26.05_code.sql: every view, function and procedure, as deployed. Table DDL is applied by the migration tool and is not in
this file.
• catalog_export.csv: information_schema for 26.04 (production) and 26.05 (UAT). Each release is added at the bottom.
• extract_field_list.csv: what the extract engine reads. One line per field, with the releases it applies to. The engine filters on the
group, applies mask_rule through util.fn_mask and writes the file.
• job_control.csv: jobs by release, in run order within a schedule. Only jobs with enabled = Y run.
• ref_codes_26.05.csv: the five ref tables, stacked.
• column_profile_26.05_uat.csv: profile of every staging, core and mart column after the May 10 run, all groups. Patterns use A for
a letter and 9 for a digit. Made from live data, treat it that way.
Roll-back
Database snapshot at 22:00 on Sunday, May 31. Feeds due Monday, June 1 (HR-ELIG, CARE, IDCARD) run after the release.
Monthly feeds first run on 26.05 on June 3. BENCH first runs on July 10.
```

## steward\_register\_26.04.xlsx

[Open the file](inputs/steward_register_26.04.xlsx) · Excel workbook, 18 KB

**Sheet: Columns**

| BDW steward register |   |   |   |   |   |   | as of release 26.04 |
|---|---|---|---|---|---|---|---|
| Schema | Table | Column | Business name | Definition | Class | Steward | Last reviewed |
| core | dim\_member | mbr\_sk | Member key | Warehouse key for a member. Sequence number, no meaning outside BDW. | 2 | Priya Zhou | 2025-06-20 |
| core | dim\_member | grp\_no | Group number | TBA client number. | Class 1 | Priya Zhou | 2025-01-30 |
| core | dim\_member | card\_no | Card number | Member ID printed on the card, without the person suffix. | 3 | Priya Zhou | 2025-02-04 |
| core | dim\_member | mbr\_seq | Person suffix | 01 subscriber, 02 and up dependents. | 3 | Priya Zhou | 2025-02-19 |
| core | dim\_member | sub\_ssn | Subscriber SSN | Social Security number of the subscriber, also held on dependent rows. | 4 | Priya Zhou | 2025-02-21 |
| core | dim\_member | alt\_id | Alternate ID | TB number used by the carrier and the networks. Prints on the back of the card. | 3 | Priya Zhou | 2025-10-22 |
| core | dim\_member | pers\_key | Anonymous person key | One-way key so members can be followed over time without knowing who they are. | 2 | Priya Zhou | 2025-11-23 |
| core | dim\_member | last\_nm | Last name |   | 3 | Priya Zhou | 2025-11-01 |
| core | dim\_member | first\_nm | First name |   | 3 | Priya Zhou | 2025-01-29 |
| core | dim\_member | mid\_init | Middle initial |   | 3 | Priya Zhou | 2025-08-08 |
| core | dim\_member | dob | Birth date |   | 3 | Priya Zhou | 2025-06-12 |
| core | dim\_member | sex\_cd | Sex | M or F as enrolled. | 3 | Priya Zhou | 2025-02-27 |
| core | dim\_member | rel\_cd | Relationship | E employee, S spouse, C child. | Class 3 | Priya Zhou | 2025-07-15 |
| core | dim\_member | addr1 | Street address |   | 3 | Priya Zhou | 2025-11-18 |
| core | dim\_member | addr2 | Street address line 2 |   | 3 | Priya Zhou | 2025-08-12 |
| core | dim\_member | city | City | Mailing city. | 3 | Priya Zhou | 2025-08-26 |
| core | dim\_member | st | State |   | 3 | Priya Zhou | 2025-04-08 |
| core | dim\_member | zip | ZIP | ZIP or ZIP+4, mailing address. | 3 | Priya Zhou | 2025-10-27 |
| core | dim\_member | phone | Phone | Cell if we have it, else home. | 3 | Priya Zhou | 2025-06-30 |
| core | dim\_member | email\_addr | Email |   | 3 | Priya Zhou | 2025-02-12 |
| core | dim\_member | plan\_cd | Plan option | Benefit plan elected. | 1 | Priya Zhou | 2025-06-30 |
| core | dim\_member | cov\_tier | Coverage tier | EE, ES, EC, FAM. | 3 | Priya Zhou | 2025-01-26 |
| core | dim\_member | eff\_dt | Coverage start |   | 3 | Priya Zhou | 2025-10-18 |
| core | dim\_member | term\_dt | Coverage end | Blank if active. | 3 | Priya Zhou | 2025-06-15 |
| core | dim\_member | term\_rsn\_cd | End reason | VOL, INV, RET, AGE, DEC. | 3 | Priya Zhou | 2025-09-17 |
| core | dim\_member | badge\_no | Badge number | Employer badge, from the HR file. | 3 | Priya Zhou | 2025-02-22 |
| core | dim\_member | emp\_div | Payroll division | Client payroll division. Accounting split, not a location. | 2 | Priya Zhou | 2025-12-12 |
| core | dim\_member | mbr\_attr\_1 | Tobacco attestation | TOB or NTOB. | 3 | Priya Zhou | 2025-12-20 |
| core | dim\_member | mbr\_attr\_2 | Spare | Not used. | 1 | Priya Zhou | 2025-07-22 |
| core | dim\_member | mbr\_attr\_3 | Crew rotation | Days on / days off, e.g. 14/14. DAY for shore staff. | 1 | Priya Zhou | 2025-08-30 |
| core | dim\_member | src\_cd | Source | Feed the row came from. | 1 | Priya Zhou | 2025-09-15 |
| core | dim\_member | elig\_chg\_dt | Last eligibility change | Date BenTrak last changed the member record. | 3 | Priya Zhou | 2025-05-12 |
| core | dim\_member | dw\_load\_ts | Load time |   | 1 | Priya Zhou | 2025-09-17 |
| core | dim\_provider | npi | Provider NPI |   | 1 | Lars Campbell | 2025-05-28 |
| core | dim\_provider | prov\_nm | Provider name | Billing provider. | 1 | Lars Campbell | 2025-10-14 |
| core | dim\_provider | spec\_cd | Specialty | Taxonomy group, first three characters. | 1 | Lars Campbell | 2025-07-08 |
| core | dim\_provider | prov\_city | Provider city |   | 1 | Lars Campbell | 2025-05-04 |
| core | dim\_provider | prov\_st | Provider state |   |   | Lars Campbell |   |
| core | dim\_provider | prov\_zip | Provider ZIP |   | 1 | Lars Campbell | 2025-11-03 |
| core | dim\_provider | dw\_load\_ts | Load time |   | 1 | Lars Campbell | 2025-03-21 |
| core | fct\_claim\_line | clm\_line\_sk | Claim line key | Warehouse key. | 2 | Lars Campbell | 2025-10-22 |
| core | fct\_claim\_line | clm\_no | Claim number | TBA claim control number. | 3 | Lars Campbell | 2025-09-26 |
| core | fct\_claim\_line | line\_no | Line |   | 1 | Lars Campbell | 2026-01-19 |
| core | fct\_claim\_line | mbr\_sk | Member key | Warehouse key for a member. Sequence number, no meaning outside BDW. | 2 | Lars Campbell | 2025-07-26 |
| core | fct\_claim\_line | grp\_no | Group number | TBA client number. | 1 | Lars Campbell | 2025-02-09 |
| core | fct\_claim\_line | prov\_npi | Provider NPI |   | 3 | Lars Campbell | 2025-03-03 |
| core | fct\_claim\_line | pat\_acct\_no | Patient account | Number the provider uses for the patient. | 3 | Lars Campbell | 2025-01-06 |
| core | fct\_claim\_line | svc\_dt | Service date |   | 3 | Lars Campbell | 2025-07-11 |
| core | fct\_claim\_line | admit\_dt | Admission date | Inpatient only. | 3 | Lars Campbell | 2025-04-22 |
| core | fct\_claim\_line | disch\_dt | Discharge date | Inpatient only. | 3 | Lars Campbell | 2025-05-15 |
| core | fct\_claim\_line | paid\_dt | Paid date | Check run date. | 3 | Lars Campbell | 2025-09-05 |
| core | fct\_claim\_line | pos\_cd | Place of service | CMS two-digit code. | 3 | Lars Campbell | 2025-09-01 |
| core | fct\_claim\_line | bill\_type | Bill type |   | 3 | Lars Campbell | 2025-03-20 |
| core | fct\_claim\_line | proc\_cd | Procedure code | CPT or HCPCS. | 3 | Lars Campbell | 2025-09-08 |
| core | fct\_claim\_line | rev\_cd | Revenue code | UB-04. | 3 | Lars Campbell | 2025-01-17 |
| core | fct\_claim\_line | dx\_cd | Diagnosis | ICD-10-CM, line diagnosis or principal if the line has none. | 3 | Lars Campbell | 2025-07-10 |
| core | fct\_claim\_line | cond\_grp | Condition group | From ref.dx\_group. | 3 | Lars Campbell | 2025-01-19 |
| core | fct\_claim\_line | svc\_cat | Service category | Three-letter TBA category from ref.svc\_cat. | 2 | Lars Campbell | 2025-12-01 |

… (143 more rows in the original file)

**Sheet: Approvals**

| Approvals to lower a class |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| No. | Date | Column | File | How the column is made | From | To | Approved by | Notes |
| DC-003 | 2024-06-12 | core.dim\_member.pers\_key; mart.broker\_claim.mbr\_ref | BRK-DEID | MD5 of SSN, person suffix and birth date. One way, cannot be turned back into the SSN. | 4 | 2 | Wanda Schultz | Reviewed again 2025-06, no change |
| DC-005 | 2024-06-12 | mart.broker\_claim.card\_no | BRK-DEID | Last four characters of the card number | 3 | 2 | Wanda Schultz | Broker groups families with it |
| DC-006 | 2024-06-12 | mart.broker\_claim.zip | BRK-DEID | First three digits of ZIP | 3 | 2 | Wanda Schultz |   |
| DC-007 | 2024-06-12 | mart.broker\_claim.age\_band | BRK-DEID | Bands of about ten years. Everyone 85 and over is in one band. | 3 | 2 | Wanda Schultz |   |
| DC-008 | 2024-06-12 | mart.broker\_claim.svc\_dt | BRK-DEID | Year and month of service. Day removed. | 3 | 2 | Wanda Schultz | Paid date goes as year only, same approval |
| DC-009 | 2024-07-01 | mart.sponsor\_summary, all columns | SPN-SUM | Grouped by month, plan and service category. Groups with fewer than 11 different members are dropped. | 3 | 2 | Wanda Schultz | GF asked for an ALL line per plan, OK |
| DC-010 | 2025-01-30 | mart.bench\_lds.rotation | BENCH | Crew rotation pattern from the employer HR file | 3 | 1 | Wanda Schultz |   |
| DC-011 | 2025-03-17 | mart.broker\_claim.los\_days; clm\_seq | BRK-DEID | Discharge minus admission in days; running number within member | 3 | 2 | Wanda Schultz |   |
| DC-013 | 2025-03-17 | mart.broker\_claim.emp\_div | BRK-DEID | Payroll division code. Accounting split only. | 3 | 2 | Wanda Schultz |   |
| DC-014 | 2025-03-17 | mart.broker\_claim.dx\_group; svc\_cat | BRK-DEID | Group name in place of the ICD-10, revenue and procedure codes | 3 | 2 | Wanda Schultz |   |
| DC-016 | 2025-03-17 | mart.broker\_claim.sex\_cd; rel\_cd; plan\_cd; allowed\_amt; paid\_amt | BRK-DEID | As loaded. None of these on its own or together names a person. | 3 | 2 | Wanda Schultz |   |

**Sheet: Notes**

- Class numbers are the Exhibit D classes from March 2026. Before that we used Public / Internal / PHI; converted one for one in February.
- Staging tables are not stewarded. Internal reporting views are on the list for Q3.
- Priya Zhou: eligibility and member.   Lars Campbell: claims, pharmacy, provider and all marts not listed as Priya's.
- Review dates are when the steward last looked at the definition, not when the column changed.
