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
                WHEN x.age < 65 THEN '55-64'
                WHEN x.age < 75 THEN '65-74'
                WHEN x.age < 85 THEN '75-84'
                WHEN x.age < 90 THEN '85-89'
                WHEN x.age < 95 THEN '90-94'
                ELSE '95+' END,
           m.sex_cd, m.rel_cd, m.zip,
           s.site_nm,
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
    LEFT   JOIN ref.site s   ON s.site_cd = m.site_cd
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
       m.site_cd,
       pl.ee_contrib_amt,
       a.last_actv_dt
FROM   core.dim_member m
LEFT   JOIN core.mbr_activity a ON a.mbr_sk = m.mbr_sk
LEFT   JOIN ref.plan pl         ON pl.plan_cd = m.plan_cd;


-- ----------------------------------------------------------------------
-- mart.sp_load_sponsor_summary     feed SPN-SUM, rolling 12 months
-- 2024-01-22 LC        created
-- 2026-04-29 TR        CHG-2301 runtime; CHG-2303 large claim column
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_sponsor_summary(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.sponsor_summary;
    INSERT INTO mart.sponsor_summary
          (grp_no, rpt_month, plan_cd, svc_cat, mbr_ct, line_ct, paid_amt, paid_per_mbr, max_line_amt)
    SELECT l.grp_no, to_char(l.svc_dt, 'YYYY-MM'), m.plan_cd, l.svc_cat,
           count(DISTINCT l.mbr_sk), count(*), sum(l.paid_amt),
           round(sum(l.paid_amt) / count(DISTINCT l.mbr_sk), 2),
           max(l.paid_amt)
    FROM   core.fct_claim_line l
    JOIN   core.dim_member m ON m.mbr_sk = l.mbr_sk
    WHERE  l.svc_dt > p_asof - interval '12 months'
    GROUP  BY 1, 2, 3, 4
    HAVING count(*) >= 11
    UNION ALL
    SELECT l.grp_no, to_char(l.svc_dt, 'YYYY-MM'), m.plan_cd, 'ALL',
           count(DISTINCT l.mbr_sk), count(*), sum(l.paid_amt),
           round(sum(l.paid_amt) / count(DISTINCT l.mbr_sk), 2),
           max(l.paid_amt)
    FROM   core.fct_claim_line l
    JOIN   core.dim_member m ON m.mbr_sk = l.mbr_sk
    WHERE  l.svc_dt > p_asof - interval '12 months'
    GROUP  BY 1, 2, 3;
END;
$$;


-- ----------------------------------------------------------------------
-- mart.sp_load_care_roster     feed CARE
-- 2024-09-18 LC        created
-- 2026-04-27 LC        CHG-2297 outreach track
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
           cond_ct, outreach_track, last_prov_nm)
    SELECT a.mbr_sk, a.grp_no, a.card_no || '-' || a.mbr_seq, a.last_nm, a.first_nm,
           a.dob, a.sex_cd, a.phone, a.email_addr,
           c.dm_flg, c.hf_flg, c.copd_flg, c.ast_flg, c.cad_flg, c.htn_flg, c.bh_flg,
           c.cond_ct,
           'T' || c.top_rank,
           lp.prov_nm
    FROM   core.v_mbr_active a
    JOIN   core.v_mbr_cond c ON c.mbr_sk = a.mbr_sk
    LEFT   JOIN lp           ON lp.mbr_sk = a.mbr_sk
    WHERE  c.cond_ct >= 1;
END;
$$;


-- ----------------------------------------------------------------------
-- mart.v_idcard                feed IDCARD
-- ----------------------------------------------------------------------
CREATE OR REPLACE VIEW mart.v_idcard AS
SELECT m.grp_no,
       g.grp_nm,
       m.card_no,
       m.mbr_seq,
       m.alt_id,
       m.last_nm,
       m.first_nm,
       m.addr1,
       m.addr2,
       m.city,
       m.st,
       m.zip,
       m.plan_cd,
       pl.plan_nm,
       pl.rx_bin,
       pl.rx_pcn,
       m.eff_dt
FROM   core.v_mbr_active m
JOIN   ref.grp g   ON g.grp_no = m.grp_no
JOIN   ref.plan pl ON pl.plan_cd = m.plan_cd;


-- ----------------------------------------------------------------------
-- mart.sp_load_bench_lds_2024      first-year layout for the collaborative
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_bench_lds_2024(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.bench_lds;
    INSERT INTO mart.bench_lds
          (mbr_key, grp_no, grp_nm, dob, sex_cd, city, st, zip, rotation, enc_ref,
           admit_dt, disch_dt, svc_dt, dx_cd, proc_cd, rev_cd, allowed_amt, paid_amt)
    SELECT m.sub_ssn::bigint, l.grp_no, g.grp_nm, m.dob, m.sex_cd, m.city, m.st, m.zip,
           m.mbr_attr_3, l.clm_no, l.admit_dt, l.disch_dt, l.svc_dt,
           l.dx_cd, l.proc_cd, l.rev_cd, l.allowed_amt, l.paid_amt
    FROM   core.fct_claim_line l
    JOIN   core.dim_member m ON m.mbr_sk = l.mbr_sk
    JOIN   ref.grp g         ON g.grp_no = l.grp_no
    WHERE  m.sub_ssn ~ '^[0-9]{9}$'
    AND    l.svc_dt > p_asof - interval '12 months';
END;
$$;


-- ----------------------------------------------------------------------
-- mart.sp_load_bench_lds       feed BENCH, rolling 12 months
-- 2025-01-30 LC        replaces the 2024 layout, CHG-1951
-- ----------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE mart.sp_load_bench_lds(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.bench_lds;
    INSERT INTO mart.bench_lds
          (mbr_key, grp_no, grp_nm, dob, sex_cd, city, st, zip, rotation, enc_ref,
           admit_dt, disch_dt, svc_dt, dx_cd, proc_cd, rev_cd, allowed_amt, paid_amt)
    SELECT m.mbr_sk, l.grp_no, g.grp_nm, m.dob, m.sex_cd, m.city, m.st, m.zip,
           m.mbr_attr_3, l.pat_acct_no, l.admit_dt, l.disch_dt, l.svc_dt,
           l.dx_cd, l.proc_cd, l.rev_cd, l.allowed_amt, l.paid_amt
    FROM   core.fct_claim_line l
    JOIN   core.dim_member m ON m.mbr_sk = l.mbr_sk
    JOIN   ref.grp g         ON g.grp_no = l.grp_no
    WHERE  l.cond_grp IS DISTINCT FROM 'BH2'
    AND    l.svc_dt > p_asof - interval '12 months';
END;
$$;


-- ======================================================================
-- Internal reporting
-- ======================================================================

CREATE OR REPLACE VIEW mart.v_paid_lag AS
SELECT h.grp_no,
       to_char(h.paid_dt, 'YYYY-MM')              AS paid_month,
       count(*)                                   AS clm_ct,
       round(avg(h.paid_dt - h.recv_dt), 1)       AS avg_days_to_pay,
       max(h.paid_dt - h.recv_dt)                 AS max_days_to_pay
FROM   stg.clm_hdr h
WHERE  h.clm_stat = 'P'
GROUP  BY 1, 2;

CREATE OR REPLACE VIEW mart.v_rx_top_drugs AS
SELECT r.grp_no, r.drug_nm, count(*) AS fill_ct, sum(r.paid_amt) AS paid_amt,
       rank() OVER (PARTITION BY r.grp_no ORDER BY sum(r.paid_amt) DESC) AS cost_rank
FROM   core.fct_rx r
GROUP  BY r.grp_no, r.drug_nm;

CREATE OR REPLACE VIEW mart.v_high_cost_internal AS
SELECT s.grp_no, s.claimant_last, s.claimant_first, s.ytd_paid_amt, s.pct_of_spec,
       s.top_dx_cd, x.prov_nm, sum(x.paid_amt) AS prov_paid_amt
FROM   mart.stoploss_claimant s
JOIN   core.v_claim_ext x ON x.mbr_sk = s.mbr_sk
GROUP  BY 1, 2, 3, 4, 5, 6, 7;

CREATE OR REPLACE PROCEDURE mart.sp_load_provider_scorecard(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.provider_scorecard;
    INSERT INTO mart.provider_scorecard (npi, prov_nm, spec_cd, mbr_ct, line_ct, allowed_amt, disc_pct)
    SELECT x.prov_npi, x.prov_nm, x.spec_cd, count(DISTINCT x.mbr_sk), count(*), sum(x.allowed_amt),
           round(1 - sum(x.allowed_amt) / NULLIF(sum(x.billed_amt), 0), 4)
    FROM   core.v_claim_ext x
    WHERE  x.svc_dt > p_asof - interval '12 months'
    GROUP  BY 1, 2, 3;
END;
$$;

CREATE OR REPLACE PROCEDURE mart.sp_load_fin_month(p_asof date)
LANGUAGE plpgsql AS $$
BEGIN
    TRUNCATE mart.fin_month;
    INSERT INTO mart.fin_month (grp_no, paid_month, med_paid_amt, rx_paid_amt, tot_paid_amt)
    SELECT COALESCE(a.grp_no, b.grp_no), COALESCE(a.mon, b.mon),
           COALESCE(a.amt, 0), COALESCE(b.amt, 0), COALESCE(a.amt, 0) + COALESCE(b.amt, 0)
    FROM  (SELECT grp_no, to_char(paid_dt, 'YYYY-MM') AS mon, sum(paid_amt) AS amt
           FROM core.fct_claim_line GROUP BY 1, 2) a
    FULL   JOIN
          (SELECT grp_no, to_char(fill_dt, 'YYYY-MM') AS mon, sum(paid_amt) AS amt
           FROM core.fct_rx GROUP BY 1, 2) b
           ON b.grp_no = a.grp_no AND b.mon = a.mon;
END;
$$;

-- end of script
