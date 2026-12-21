-- =====================================================================
-- OPMPA Wholesale Billing Warehouse  (database: opdw)
-- Release 1.4        02_load_and_billing_r1.4.sql
-- Target: PostgreSQL 16
-- Stonepost Data LLC   R. Chavez   2026-11-10
-- =====================================================================

-- ---------------------------------------------------------------------
-- dw.sp_load_intervals
-- Loads local days p_from .. p_to (inclusive) from raw.mv90_interval.
-- Safe to re-run: the window is removed and loaded again.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE dw.sp_load_intervals(p_from date, p_to date)
LANGUAGE plpgsql
AS $$
BEGIN
    -- 1. Stage. MV-90 labels an interval by its END; the warehouse keys on
    --    its START, so take 15 minutes off (ISS-07). Highest revision wins.
    DELETE FROM stg.interval_clean;

    INSERT INTO stg.interval_clean
          (meter_no, interval_start_local, season, kwh_reg, qual, rev, received_at)
    SELECT DISTINCT ON (r.meter_no, r.read_end)
           r.meter_no,
           r.read_end - interval '15 minutes',
           r.season,
           r.kwh_reg,
           r.qual,
           r.rev,
           r.received_at
    FROM   raw.mv90_interval r
    WHERE  r.read_end - interval '15 minutes' >= p_from
    AND    r.read_end - interval '15 minutes' <  p_to + 1
    ORDER  BY r.meter_no, r.read_end, r.rev DESC, r.received_at DESC, r.raw_id DESC;

    -- 2. Gate. A meter-day must be complete before it can reach the fact.
    DELETE FROM dq.quarantine_day
    WHERE  local_date BETWEEN p_from AND p_to;

    INSERT INTO dq.quarantine_day (meter_no, local_date, interval_count)
    SELECT s.meter_no, s.interval_start_local::date, count(*)
    FROM   stg.interval_clean s
    GROUP  BY s.meter_no, s.interval_start_local::date
    HAVING count(*) <> 96;

    -- 3. Replace the window in the fact.
    DELETE FROM dw.fact_interval
    WHERE  interval_start_local >= p_from
    AND    interval_start_local <  p_to + 1;

    INSERT INTO dw.fact_interval
          (meter_key, date_key, hour_key, interval_start_local, interval_start_utc,
           kwh_reg, multiplier, loss_factor, kwh_delivered, qual, rev)
    SELECT m.meter_key,
           to_char(s.interval_start_local, 'YYYYMMDD')::integer,
           extract(hour FROM s.interval_start_local)::smallint,
           s.interval_start_local,
           s.interval_start_local AT TIME ZONE 'America/Chicago',
           s.kwh_reg,
           COALESCE(o.multiplier, m.multiplier),
           CASE m.metered_side WHEN 'L' THEN lc.rate_value ELSE 1 END,
           s.kwh_reg
             * COALESCE(o.multiplier, m.multiplier)
             * CASE m.metered_side WHEN 'L' THEN lc.rate_value ELSE 1 END,
           s.qual,
           s.rev
    FROM   stg.interval_clean s
    JOIN   dw.dim_meter m
           ON  m.meter_no = s.meter_no
           AND s.interval_start_local >= m.eff_from
           AND s.interval_start_local <  m.eff_to
    JOIN   ref.rate lc
           ON  lc.rate_code = 'LOSS_COMP_LOW'
           AND s.interval_start_local >= lc.valid_from
           AND s.interval_start_local <  lc.valid_to
    LEFT   JOIN ref.multiplier_override o
           ON  o.meter_no = s.meter_no
           AND s.interval_start_local >= o.valid_from
           AND s.interval_start_local <  o.valid_to
    WHERE  NOT EXISTS (SELECT 1
                       FROM   dq.quarantine_day q
                       WHERE  q.meter_no   = s.meter_no
                       AND    q.local_date = s.interval_start_local::date);
END;
$$;

-- ---------------------------------------------------------------------
-- Hourly load by Participant. kWh in a clock hour = average kW in it.
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW dw.v_load_hour AS
SELECT m.participant_code,
       date_trunc('hour', f.interval_start_local) AS hour_local,
       sum(f.kwh_delivered)                       AS load_kwh
FROM   dw.fact_interval f
JOIN   dw.dim_meter m ON m.meter_key = f.meter_key
GROUP  BY m.participant_code, date_trunc('hour', f.interval_start_local);

-- ---------------------------------------------------------------------
-- Participant Generation run on Agency dispatch, by hour.
-- The historian stamps each row with the hour beginning.
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW dw.v_dispatched_gen_hour AS
SELECT g.participant_code,
       date_trunc('hour', g.log_ts) AS hour_local,
       sum(g.mwh) * 1000            AS gen_kwh
FROM   raw.gen_log g
WHERE  g.dispatch_code = 'A'
GROUP  BY g.participant_code, date_trunc('hour', g.log_ts);

-- ---------------------------------------------------------------------
-- Adjusted Load by Participant and hour (ISS-09: dispatched output added)
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW billing.v_adjusted_hour AS
SELECT l.participant_code,
       l.hour_local,
       l.load_kwh,
       COALESCE(g.gen_kwh, 0)              AS gen_kwh,
       l.load_kwh + COALESCE(g.gen_kwh, 0) AS adjusted_kwh
FROM   dw.v_load_hour l
LEFT   JOIN dw.v_dispatched_gen_hour g
       ON  g.participant_code = l.participant_code
       AND g.hour_local       = l.hour_local;

-- ---------------------------------------------------------------------
-- System Peak Hour of a Billing Month. Earliest hour wins a tie.
-- ---------------------------------------------------------------------
CREATE OR REPLACE FUNCTION billing.fn_system_peak(p_month date)
RETURNS TABLE (hour_local timestamp, system_kw numeric)
LANGUAGE sql STABLE
AS $$
    SELECT l.hour_local, sum(l.load_kwh)
    FROM   dw.v_load_hour l
    WHERE  l.hour_local >= p_month
    AND    l.hour_local <  p_month + interval '1 month'
    GROUP  BY l.hour_local
    ORDER  BY sum(l.load_kwh) DESC, l.hour_local
    LIMIT  1;
$$;

-- ---------------------------------------------------------------------
-- billing.sp_build_invoices
-- Builds all Participants for one Billing Month.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE billing.sp_build_invoices(p_month date)
LANGUAGE plpgsql
AS $$
DECLARE
    v_peak      timestamp;
    v_dem       numeric;
    v_on        numeric;
    v_off       numeric;
    v_ratchet   numeric;
    v_trn       numeric;
    v_residual  numeric;
BEGIN
    SELECT hour_local INTO v_peak FROM billing.fn_system_peak(p_month);
    IF v_peak IS NULL THEN
        RAISE NOTICE 'No load for %, nothing built', p_month;
        RETURN;
    END IF;

    SELECT max(rate_value) FILTER (WHERE rate_code = 'DEMAND_KW'),
           max(rate_value) FILTER (WHERE rate_code = 'ENERGY_ON_KWH'),
           max(rate_value) FILTER (WHERE rate_code = 'ENERGY_OFF_KWH'),
           max(rate_value) FILTER (WHERE rate_code = 'RATCHET_PCT')
    INTO   v_dem, v_on, v_off, v_ratchet
    FROM   ref.rate
    WHERE  p_month >= valid_from AND p_month < valid_to;

    -- Zero until the SPP statement for the month is entered.
    SELECT COALESCE((SELECT amount FROM ref.transmission_invoice
                     WHERE bill_month = p_month), 0)
    INTO   v_trn;

    -- CP Demand of the month
    INSERT INTO billing.cp_history (participant_code, bill_month, cp_kw)
    SELECT a.participant_code, p_month, round(a.adjusted_kwh)
    FROM   billing.v_adjusted_hour a
    WHERE  a.hour_local = v_peak
    ON CONFLICT (participant_code, bill_month)
    DO UPDATE SET cp_kw = EXCLUDED.cp_kw;

    DELETE FROM billing.invoice WHERE bill_month = p_month;

    INSERT INTO billing.invoice
          (bill_month, participant_code, system_peak_hour, cp_kw, ratchet_kw,
           billing_demand_kw, onpeak_kwh, offpeak_kwh,
           demand_charge, energy_charge, transmission_charge, total_charge)
    WITH energy AS (
        SELECT a.participant_code,
               round(sum(a.adjusted_kwh) FILTER (WHERE h.is_onpeak_hour
                                                 AND   d.iso_dow <= 5
                                                 AND   NOT d.is_holiday)) AS on_kwh,
               round(sum(a.adjusted_kwh) FILTER (WHERE NOT (h.is_onpeak_hour
                                                 AND   d.iso_dow <= 5
                                                 AND   NOT d.is_holiday))) AS off_kwh
        FROM   billing.v_adjusted_hour a
        JOIN   dw.dim_date d ON d.cal_date = a.hour_local::date
        JOIN   dw.dim_hour h ON h.hour_key = extract(hour FROM a.hour_local)
        WHERE  d.bill_month = p_month
        GROUP  BY a.participant_code
    ),
    cp AS (
        SELECT c.participant_code, c.cp_kw,
               sum(c.cp_kw) OVER () AS total_cp_kw
        FROM   billing.cp_history c
        WHERE  c.bill_month = p_month
    ),
    -- 12-month ratchet
    ratchet AS (
        SELECT c.participant_code,
               round(v_ratchet * max(c.cp_kw)) AS ratchet_kw
        FROM   billing.cp_history c
        WHERE  c.bill_month >= p_month - interval '12 months'
        AND    c.bill_month <  p_month
        GROUP  BY c.participant_code
    )
    SELECT p_month,
           e.participant_code,
           v_peak,
           cp.cp_kw,
           r.ratchet_kw,
           greatest(cp.cp_kw, r.ratchet_kw),
           COALESCE(e.on_kwh, 0),
           COALESCE(e.off_kwh, 0),
           round(greatest(cp.cp_kw, r.ratchet_kw) * v_dem, 2),
           round(COALESCE(e.on_kwh, 0) * v_on, 2) + round(COALESCE(e.off_kwh, 0) * v_off, 2),
           round(v_trn * cp.cp_kw / cp.total_cp_kw, 2),
           0
    FROM   energy e
    JOIN   cp      ON cp.participant_code = e.participant_code
    JOIN   ratchet r ON r.participant_code = e.participant_code;

    -- Cents left over from the allocation go to the largest share (Sched. B 5.3)
    SELECT v_trn - sum(transmission_charge) INTO v_residual
    FROM   billing.invoice WHERE bill_month = p_month;

    UPDATE billing.invoice i
    SET    transmission_charge = i.transmission_charge + v_residual
    WHERE  i.bill_month = p_month
    AND    i.participant_code = (SELECT x.participant_code
                                 FROM   billing.invoice x
                                 WHERE  x.bill_month = p_month
                                 ORDER  BY x.cp_kw DESC, x.participant_code
                                 LIMIT  1);

    UPDATE billing.invoice
    SET    total_charge = demand_charge + energy_charge + transmission_charge
    WHERE  bill_month = p_month;
END;
$$;

-- ---------------------------------------------------------------------
-- billing.sp_issue_invoices: stamps the month once Finance has sent it.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE billing.sp_issue_invoices(p_month date, p_issued_on date)
LANGUAGE sql
AS $$
    UPDATE billing.invoice
    SET    issued_on = p_issued_on
    WHERE  bill_month = p_month;
$$;

-- ---------------------------------------------------------------------
-- billing.sp_nightly: scheduled 04:30 daily, after the MV-90 pull.
-- Reloads the prior and current month, then rebuilds both, so late
-- revisions are picked up without anyone having to ask for them.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE billing.sp_nightly(p_run_date date)
LANGUAGE plpgsql
AS $$
DECLARE
    v_this  date := date_trunc('month', p_run_date - 1)::date;
    v_prior date := (date_trunc('month', p_run_date - 1) - interval '1 month')::date;
BEGIN
    CALL dw.sp_load_intervals(v_prior, p_run_date - 1);
    CALL billing.sp_build_invoices(v_prior);
    CALL billing.sp_build_invoices(v_this);
END;
$$;

-- ---------------------------------------------------------------------
-- REPORTING
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW rpt.v_invoice_register AS
SELECT i.bill_month,
       p.participant_name,
       to_char(i.system_peak_hour, 'YYYY-MM-DD') AS peak_date,
       extract(hour FROM i.system_peak_hour)::integer + 1 AS peak_hour_ending,
       i.cp_kw, i.ratchet_kw, i.billing_demand_kw,
       i.onpeak_kwh, i.offpeak_kwh,
       i.demand_charge, i.energy_charge, i.transmission_charge, i.total_charge,
       i.issued_on
FROM   billing.invoice i
JOIN   dw.dim_participant p ON p.participant_code = i.participant_code;

CREATE OR REPLACE VIEW rpt.v_quarantine AS
SELECT q.meter_no, q.local_date, q.interval_count, q.logged_at
FROM   dq.quarantine_day q;

-- ---------------------------------------------------------------------
-- RAW FILE LOAD (psql)
-- \copy raw.mv90_interval (meter_no, read_end, season, kwh_reg, qual, rev, received_at) from 'mv90_intervals_2026-10-01_2026-11-01.csv' csv header
-- \copy raw.gen_log (log_ts, plant, participant_code, dispatch_code, mwh) from 'gen_log_2026-09-01_2026-11-01.csv' csv header
--
-- October trial run, 2026-11-12:
--   CALL dw.sp_load_intervals('2026-10-01', '2026-10-31');
--   CALL billing.sp_build_invoices('2026-10-01');
--   SELECT * FROM rpt.v_invoice_register WHERE bill_month = '2026-10-01';
-- ---------------------------------------------------------------------
