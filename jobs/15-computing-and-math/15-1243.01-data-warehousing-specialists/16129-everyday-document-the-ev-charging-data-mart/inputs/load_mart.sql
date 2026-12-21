-- load_mart.sql
-- fact loads for the mart schema. dims are loaded first by load_dims.py
-- A. Lawson   last change 2026-02-19
--
-- nightly_mart   : sections 1-4     psql -v batch_id=... -v from_date="'YYYY-MM-DD'"   (from_date = today - 35 days)
-- month_end_stmt : section 5        psql -v month="'YYYY-MM-01'"
--
-- db timezone is America/Los_Angeles, so ::date and "at time zone" below give Pacific dates

\if :{?month}
\else

------------------------------------------------------------------
-- 1. fact_session
------------------------------------------------------------------
DELETE FROM mart.fact_session WHERE start_date_key >= to_char(:from_date::date, 'YYYYMMDD')::int;

INSERT INTO mart.fact_session (
    cpms_session_id, port_key, site_key, driver_key, price_plan_key, start_date_key, end_date_key,
    start_ts, end_ts, plug_minutes, charge_minutes, idle_minutes, kwh_delivered,
    energy_amt, idle_amt, session_fee_amt, gross_amt, refund_amt, processing_fee_amt, net_amt,
    payment_method_cd, stop_reason_cd, is_billable, batch_id)
WITH s AS (
    SELECT c.*,
           c.start_utc AT TIME ZONE 'America/Los_Angeles' AS start_ts,
           c.end_utc   AT TIME ZONE 'America/Los_Angeles' AS end_ts,
           round(extract(epoch FROM c.end_utc - c.start_utc) / 60)::int AS plug_minutes
    FROM stg.cpms_session c
    WHERE c.start_utc >= :from_date::date
), p AS (
    SELECT s.*, pt.port_key, si.site_key, pp.price_plan_key, coalesce(d.driver_key, 0) AS driver_key,
           greatest(s.plug_minutes - s.charge_minutes - pp.idle_grace_min, 0) AS idle_minutes,
           pp.price_per_kwh, pp.idle_fee_per_min, pp.session_fee_amt AS plan_session_fee,
           (s.kwh >= 0.1 AND pp.plan_cd NOT IN ('FREE', 'TEST')) AS is_billable
    FROM s
    JOIN mart.dim_port pt       ON pt.port_id = s.port_id
    JOIN mart.dim_site si       ON si.site_cd = pt.site_cd AND s.start_ts::date BETWEEN si.eff_from AND si.eff_to
    JOIN mart.dim_price_plan pp ON pp.plan_cd = s.plan_cd  AND s.start_ts::date BETWEEN pp.eff_from AND pp.eff_to
    LEFT JOIN mart.dim_driver d ON d.driver_ref = s.driver_ref
), a AS (
    SELECT p.*,
           CASE WHEN is_billable THEN round(kwh * price_per_kwh, 2) ELSE 0 END             AS energy_amt,
           CASE WHEN is_billable THEN round(idle_minutes * idle_fee_per_min, 2) ELSE 0 END AS idle_amt,
           CASE WHEN is_billable THEN plan_session_fee ELSE 0 END                          AS session_fee_amt
    FROM p
), t AS (
    SELECT cpms_session_id,
           sum(amt) FILTER (WHERE txn_type = 'refund') AS refund_amt,     -- positive number
           sum(fee_amt)                                AS fee_amt         -- Stripe keeps its fee on refunds
    FROM stg.card_txn GROUP BY cpms_session_id
)
SELECT a.cpms_session_id, port_key, site_key, driver_key, price_plan_key,
       to_char(start_ts, 'YYYYMMDD')::int, to_char(end_ts, 'YYYYMMDD')::int,
       start_ts, end_ts, plug_minutes, charge_minutes, idle_minutes, kwh,
       energy_amt, idle_amt, session_fee_amt,
       energy_amt + idle_amt + session_fee_amt,
       coalesce(t.refund_amt, 0), coalesce(t.fee_amt, 0),
       energy_amt + idle_amt + session_fee_amt - coalesce(t.refund_amt, 0) - coalesce(t.fee_amt, 0),
       payment_method_cd, stop_reason_cd, is_billable, :batch_id
FROM a LEFT JOIN t ON t.cpms_session_id = a.cpms_session_id;

------------------------------------------------------------------
-- 2. fact_fault_event
------------------------------------------------------------------
DELETE FROM mart.fact_fault_event
WHERE opened_date_key >= to_char(:from_date::date, 'YYYYMMDD')::int OR cleared_ts IS NULL;

INSERT INTO mart.fact_fault_event (
    port_key, site_key, fault_key, opened_date_key, cleared_date_key, opened_ts, cleared_ts,
    minutes_open, ticket_no, resolution_cd, batch_id)
SELECT pt.port_key, si.site_key, fc.fault_key,
       to_char(f.opened_utc, 'YYYYMMDD')::int, to_char(f.cleared_utc, 'YYYYMMDD')::int,
       f.opened_utc, f.cleared_utc,
       round(extract(epoch FROM f.cleared_utc - f.opened_utc) / 60)::int,
       f.ticket_no, f.resolution_cd, :batch_id
FROM stg.cpms_fault f
JOIN mart.dim_port pt       ON pt.port_id = f.port_id
JOIN mart.dim_site si       ON si.site_cd = pt.site_cd AND f.opened_utc::date BETWEEN si.eff_from AND si.eff_to
JOIN mart.dim_fault_code fc ON fc.fault_cd = f.fault_cd
WHERE NOT EXISTS (SELECT 1 FROM mart.fact_fault_event x
                  WHERE x.port_key = pt.port_key AND x.fault_key = fc.fault_key AND x.opened_ts = f.opened_utc);

------------------------------------------------------------------
-- 3. fact_port_day      (uptime tracking starts 2024-02-01)
------------------------------------------------------------------
DELETE FROM mart.fact_port_day WHERE date_key >= to_char(:from_date::date, 'YYYYMMDD')::int;

INSERT INTO mart.fact_port_day (
    date_key, port_key, site_key, minutes_in_day, minutes_down, minutes_excluded, uptime_pct,
    session_cnt, minutes_plugged, kwh_delivered, batch_id)
WITH d AS (
    SELECT dd.date_key, pt.port_key, si.site_key,
           tstzrange(dd.cal_date::timestamptz, (dd.cal_date + 1)::timestamptz) AS day_rng,
           (extract(epoch FROM (dd.cal_date + 1)::timestamptz - dd.cal_date::timestamptz) / 60)::int AS minutes_in_day
    FROM mart.dim_date dd
    JOIN mart.dim_port pt ON dd.cal_date BETWEEN pt.commissioned_date AND coalesce(pt.retired_date, '9999-12-31')
    JOIN mart.dim_site si ON si.site_cd = pt.site_cd AND dd.cal_date BETWEEN si.eff_from AND si.eff_to
    WHERE dd.cal_date >= greatest(:from_date::date, '2024-02-01'::date) AND dd.cal_date < current_date
), f AS (   -- overlapping faults on a port are merged so a minute is only counted once
    SELECT d.date_key, d.port_key,
           range_agg(tstzrange(fe.opened_ts, fe.cleared_ts) * d.day_rng) AS down_rng,
           range_agg(tstzrange(fe.opened_ts, fe.cleared_ts) * d.day_rng) FILTER (WHERE fc.is_excludable) AS excl_rng
    FROM d
    JOIN mart.fact_fault_event fe ON fe.port_key = d.port_key AND tstzrange(fe.opened_ts, fe.cleared_ts) && d.day_rng
    JOIN mart.dim_fault_code fc   ON fc.fault_key = fe.fault_key AND fc.counts_as_down
    GROUP BY d.date_key, d.port_key
), m AS (
    SELECT date_key, port_key,
           (SELECT round(sum(extract(epoch FROM upper(r) - lower(r))) / 60)::int FROM unnest(down_rng) r) AS minutes_down,
           (SELECT round(sum(extract(epoch FROM upper(r) - lower(r))) / 60)::int FROM unnest(excl_rng) r) AS minutes_excluded
    FROM f
), s AS (
    SELECT start_date_key, port_key, count(*) AS session_cnt, sum(plug_minutes) AS minutes_plugged, sum(kwh_delivered) AS kwh_delivered
    FROM mart.fact_session GROUP BY start_date_key, port_key
)
SELECT d.date_key, d.port_key, d.site_key, d.minutes_in_day,
       coalesce(m.minutes_down, 0), coalesce(m.minutes_excluded, 0),
       round(100.0 * (d.minutes_in_day - (coalesce(m.minutes_down, 0) - coalesce(m.minutes_excluded, 0))) / d.minutes_in_day, 2),
       coalesce(s.session_cnt, 0), coalesce(s.minutes_plugged, 0), coalesce(s.kwh_delivered, 0), :batch_id
FROM d
LEFT JOIN m ON m.date_key = d.date_key AND m.port_key = d.port_key
LEFT JOIN s ON s.start_date_key = d.date_key AND s.port_key = d.port_key;

------------------------------------------------------------------
-- 4. fact_utility_bill   (Elijah's bill entry sheet, accounts we hold only)
------------------------------------------------------------------
INSERT INTO mart.fact_utility_bill (
    utility_acct_key, period_start_date_key, period_end_date_key, bill_date_key, billed_kwh, peak_kw,
    energy_charge_amt, demand_charge_amt, other_charge_amt, total_amt, bill_doc_ref, entered_ts)
SELECT ua.utility_acct_key,
       to_char(b.period_start, 'YYYYMMDD')::int, to_char(b.period_end, 'YYYYMMDD')::int, to_char(b.bill_date, 'YYYYMMDD')::int,
       b.billed_kwh, b.peak_kw, b.energy_charge, b.demand_charge, b.other_charge,
       b.energy_charge + b.demand_charge + b.other_charge,
       b.bill_doc_ref, b.entered_ts
FROM stg.bill_entry b JOIN mart.dim_utility_account ua ON ua.meter_no = b.meter_no
ON CONFLICT (utility_acct_key, period_end_date_key) DO UPDATE
SET billed_kwh = excluded.billed_kwh, peak_kw = excluded.peak_kw, energy_charge_amt = excluded.energy_charge_amt,
    demand_charge_amt = excluded.demand_charge_amt, other_charge_amt = excluded.other_charge_amt, total_amt = excluded.total_amt;

\endif
\if :{?month}

------------------------------------------------------------------
-- 5. fact_host_statement   (drafts for one calendar month)
------------------------------------------------------------------
INSERT INTO mart.fact_host_statement (
    statement_no, month_date_key, host_key, site_key, agreement_key, session_cnt, kwh_delivered,
    gross_revenue_amt, processing_fee_amt, energy_cost_amt, elec_reimb_amt, share_basis_amt, rev_share_pct,
    share_amt, min_topup_amt, adjustment_amt, adjustment_note, payable_amt, statement_status_cd)
WITH mo AS (
    SELECT :month::date AS m_start, (:month::date + interval '1 month' - interval '1 day')::date AS m_end
), s AS (   -- month is decided by the day the session ENDED
    SELECT si.site_cd, count(*) AS session_cnt, sum(fs.kwh_delivered) AS kwh,
           sum(fs.gross_amt - fs.refund_amt) AS gross_rev, sum(fs.processing_fee_amt) AS proc_fee
    FROM mart.fact_session fs
    JOIN mart.dim_site si ON si.site_key = fs.site_key
    JOIN mart.dim_date dd ON dd.date_key = fs.end_date_key
    JOIN mo ON dd.month_start = mo.m_start
    WHERE fs.is_billable
    GROUP BY si.site_cd
), e AS (   -- bills whose service period ends in the month
    SELECT b.site_cd, round(sum(ub.total_amt * b.alloc_pct), 2) AS energy_cost
    FROM mart.fact_utility_bill ub
    JOIN mart.bridge_site_utility b ON b.utility_acct_key = ub.utility_acct_key
    JOIN mart.dim_date dd ON dd.date_key = ub.period_end_date_key
    JOIN mo ON dd.month_start = mo.m_start
    GROUP BY b.site_cd
), x AS (
    SELECT mo.m_start, si.site_cd, si.site_key, ag.host_key, ag.agreement_key, ag.share_basis_cd, ag.rev_share_pct, ag.min_monthly_amt,
           coalesce(s.session_cnt, 0) AS session_cnt, coalesce(s.kwh, 0) AS kwh,
           coalesce(s.gross_rev, 0) AS gross_rev, coalesce(s.proc_fee, 0) AS proc_fee, coalesce(e.energy_cost, 0) AS energy_cost,
           round(coalesce(s.kwh, 0) * ag.elec_reimb_rate, 2) AS elec_reimb,
           coalesce(j.adj_amt, 0) AS adj_amt, j.adj_note
    FROM mo
    JOIN mart.dim_host_agreement ag ON ag.start_date <= mo.m_end AND coalesce(ag.end_date, '9999-12-31') >= mo.m_end
    JOIN mart.dim_site si ON si.site_cd = ag.site_cd AND mo.m_end BETWEEN si.eff_from AND si.eff_to
    LEFT JOIN s ON s.site_cd = ag.site_cd
    LEFT JOIN e ON e.site_cd = ag.site_cd
    LEFT JOIN stg.statement_adj j ON j.site_cd = ag.site_cd AND j.month_start = mo.m_start
), y AS (
    SELECT x.*, CASE share_basis_cd WHEN 'G' THEN gross_rev
                                    WHEN 'N' THEN greatest(gross_rev - proc_fee - energy_cost - elec_reimb, 0) END AS basis
    FROM x
), z AS (
    SELECT y.*, round(basis * rev_share_pct, 2) AS share_amt FROM y
)
SELECT 'ST-' || to_char(m_start, 'YYYYMM') || '-' || site_cd, to_char(m_start, 'YYYYMMDD')::int, host_key, site_key, agreement_key,
       session_cnt, kwh, gross_rev, proc_fee, energy_cost, elec_reimb, basis, rev_share_pct,
       share_amt, greatest(min_monthly_amt - share_amt, 0), adj_amt, adj_note,
       share_amt + greatest(min_monthly_amt - share_amt, 0) + elec_reimb + adj_amt, 'D'
FROM z;

\endif
