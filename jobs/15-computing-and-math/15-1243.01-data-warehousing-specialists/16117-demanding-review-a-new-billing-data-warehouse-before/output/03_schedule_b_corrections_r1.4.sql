-- =====================================================================
-- OPMPA Wholesale Billing Warehouse  (database: opdw)
-- 03_schedule_b_corrections_r1.4.sql
-- Corrections to Release 1.4 from the Schedule B, 9.2 review, November 2026
-- Target: PostgreSQL 16
--
-- APPLY TO Release 1.4 as delivered: 01_schema_and_seed_r1.4.sql and
-- 02_load_and_billing_r1.4.sql already run. Works on an empty database and
-- on one that already holds raw data, facts and trial invoices.
--     psql -v ON_ERROR_STOP=1 -d opdw -f 03_schedule_b_corrections_r1.4.sql
-- One transaction: it applies whole or not at all. Raw data, rates, SPP
-- amounts and CP history are not touched. A second run stops at step 0.
-- Afterwards RELOAD AND REBUILD the open months (commands at the bottom).
--
-- Numbers F1..F9 are the findings in the review report.
--   F1 3.2(b)   ratchet looks back 11 months, not 12
--   F2 2.1      Neosho Bend override removed; 7,200 applies from WO-26-0317
--   F3 2.2      Carden South added; part days load; nothing is dropped in silence
--   F4 1.5      System Peak Hour found on Adjusted Load
--   F5 4.2      NERC holidays in place of federal holidays
--   F6 1.1,2.4  historian clock (Central Standard all year) converted to CPT
--   F7 7.1-7.4, 8.1  Cut-off, issued invoices locked and archived,
--               prior-period adjustments
--   F8 1.2      clock-change days: intervals keyed on UTC, 92/96/100 a day
--   F9 2.4,5.1,7.1  an invoice with something missing cannot be issued
-- =====================================================================
\set ON_ERROR_STOP on
BEGIN;

-- ---------------------------------------------------------------------
-- 0. Is this Release 1.4, unpatched?
-- ---------------------------------------------------------------------
DO $$
BEGIN
    IF to_regclass('billing.issued_month') IS NOT NULL THEN
        RAISE EXCEPTION 'This correction has already been applied';
    END IF;
    IF to_regprocedure('billing.fn_system_peak(date)') IS NULL
       OR to_regclass('ref.multiplier_override') IS NULL
       OR NOT EXISTS (SELECT 1 FROM pg_constraint WHERE conname = 'uq_fact_interval') THEN
        RAISE EXCEPTION 'This is not Release 1.4';
    END IF;
    IF EXISTS (SELECT 1 FROM ref.multiplier_override WHERE meter_no <> 'OP-0521') THEN
        RAISE EXCEPTION 'Overrides other than OP-0521 exist. Clear each against its work order first';
    END IF;
    IF EXISTS (SELECT 1 FROM dw.dim_meter
               WHERE meter_no = 'OP-0518' OR meter_key = 114) THEN
        RAISE EXCEPTION 'OP-0518 or meter_key 114 is already in dim_meter. Reconcile with WO-26-0334 first';
    END IF;
END $$;

-- ---------------------------------------------------------------------
-- 1. Reference data
-- ---------------------------------------------------------------------
-- F2. The work order is the record of the ratio in service. An override
--     from now on must name one.
DELETE FROM ref.multiplier_override WHERE meter_no = 'OP-0521';
ALTER TABLE ref.multiplier_override ADD COLUMN work_order varchar(12) NOT NULL;

-- F3. Carden South: WO-26-0334, energized 2026-10-19 11:00, low side,
--     CT 400:5 x VT 7200:120 = 80 x 60 = 4,800.
INSERT INTO dw.dim_meter VALUES
 (114, 'OP-0518', 'CDN', 'Carden South 12.47', 'L', '400:5', '7200:120', 4800,
  '2026-10-19 11:00', '9999-12-31 00:00', 'WO-26-0334');

-- F5. NERC has six holidays. One falling on a Sunday is observed on Monday;
--     one falling on a Saturday is not moved, so the Friday stays on-peak.
DELETE FROM ref.holiday
WHERE  holiday_name IN ('Martin Luther King Jr. Day', 'Washington''s Birthday',
                        'Juneteenth', 'Juneteenth (observed)',
                        'Columbus Day', 'Veterans Day')
OR     holiday_date IN ('2026-07-03', '2027-12-24');
INSERT INTO ref.holiday VALUES
 ('2026-07-04', 'Independence Day'),
 ('2027-12-25', 'Christmas Day')
ON CONFLICT DO NOTHING;

-- dim_date copied the old list when it was built, so it is refreshed too.
UPDATE dw.dim_date d
SET    is_holiday = EXISTS (SELECT 1 FROM ref.holiday h WHERE h.holiday_date = d.cal_date);

-- F7. Cut-off: 5:00 p.m. on the third Business Day after the month (1.7, 7.1)
CREATE FUNCTION ref.fn_business_day(p_month date, p_n integer) RETURNS date
LANGUAGE sql IMMUTABLE AS $$
    SELECT d::date
    FROM   generate_series(p_month + interval '1 month',
                           p_month + interval '1 month' + interval '20 days',
                           interval '1 day') AS d
    WHERE  extract(isodow FROM d) <= 5
    AND    to_char(d, 'MMDD') NOT IN ('0101', '1225')
    AND    NOT (extract(month FROM d) = 11 AND extract(isodow FROM d) = 4
                AND extract(day FROM d) BETWEEN 22 AND 28)      -- Thanksgiving
    AND    NOT (extract(month FROM d) = 11 AND extract(isodow FROM d) = 5
                AND extract(day FROM d) BETWEEN 23 AND 29)      -- the Friday after
    ORDER  BY d
    OFFSET p_n - 1 LIMIT 1;
$$;

CREATE FUNCTION billing.fn_cutoff(p_month date) RETURNS timestamp
LANGUAGE sql IMMUTABLE AS $$
    SELECT ref.fn_business_day(p_month, 3) + time '17:00';
$$;

-- ---------------------------------------------------------------------
-- 2. Tables
-- ---------------------------------------------------------------------
-- F8. 1:00 to 2:00 a.m. happens twice on the November change. The UTC start
--     is the only unique key for an interval.
DELETE FROM stg.interval_clean;
ALTER TABLE stg.interval_clean ADD COLUMN interval_start_utc timestamptz NOT NULL;
ALTER TABLE dw.fact_interval DROP CONSTRAINT uq_fact_interval;
ALTER TABLE dw.fact_interval ADD  CONSTRAINT uq_fact_interval UNIQUE (meter_key, interval_start_utc);

ALTER TABLE dq.quarantine_day ADD COLUMN expected_count integer;
ALTER TABLE dq.quarantine_day ADD COLUMN reason         varchar(80);

-- F7. Adjustment line on the invoice, and where the invoice was computed
ALTER TABLE billing.invoice ADD COLUMN adjustment_charge numeric(14,2) NOT NULL DEFAULT 0;
ALTER TABLE billing.invoice ADD COLUMN source varchar(10) NOT NULL DEFAULT 'WAREHOUSE'
                            CHECK (source IN ('WAREHOUSE', 'WORKBOOK'));

-- F7. What an issued month was computed from (8.1). Insert only.
CREATE TABLE billing.issued_month (
    bill_month   date          PRIMARY KEY,
    issued_on    date          NOT NULL,
    cutoff_at    timestamp     NOT NULL,
    spp_amount   numeric(14,2) NOT NULL,
    rates        jsonb         NOT NULL,
    cp_history   jsonb         NOT NULL,   -- ratchet months used
    holidays     jsonb         NOT NULL,
    archived_at  timestamptz   NOT NULL DEFAULT now()
);
CREATE TABLE billing.issued_interval (
    bill_month           date          NOT NULL REFERENCES billing.issued_month,
    meter_no             varchar(10)   NOT NULL,
    participant_code     char(3)       NOT NULL,
    delivery_point       varchar(40)   NOT NULL,
    interval_start_utc   timestamptz   NOT NULL,
    interval_start_local timestamp     NOT NULL,
    kwh_reg              numeric(12,5) NOT NULL,
    multiplier           numeric(12,4) NOT NULL,
    loss_factor          numeric(8,4)  NOT NULL,
    kwh_delivered        numeric       NOT NULL,
    qual                 char(1)       NOT NULL,
    rev                  smallint      NOT NULL,
    PRIMARY KEY (meter_no, interval_start_utc)
);
CREATE TABLE billing.issued_generation (
    bill_month        date        NOT NULL REFERENCES billing.issued_month,
    participant_code  char(3)     NOT NULL,
    hour_utc          timestamptz NOT NULL,
    gen_kwh           numeric     NOT NULL,
    PRIMARY KEY (participant_code, hour_utc)
);

-- F7. Prior-period adjustments. orig_month is what is being corrected,
--     charge_month is the invoice that carries the line.
CREATE TABLE billing.prior_period_adjustment (
    orig_month          date          NOT NULL,
    charge_month        date          NOT NULL,
    participant_code    char(3)       NOT NULL REFERENCES dw.dim_participant (participant_code),
    rule                char(3)       NOT NULL CHECK (rule IN ('7.3', '7.4')), -- late data / billing error
    detail              text          NOT NULL,   -- Delivery Point and quantity
    cp_kw_change        numeric(12,0) NOT NULL,
    onpeak_kwh_change   numeric(14,0) NOT NULL,
    offpeak_kwh_change  numeric(14,0) NOT NULL,
    demand_change       numeric(14,2) NOT NULL,
    energy_change       numeric(14,2) NOT NULL,
    transmission_change numeric(14,2) NOT NULL,
    amount              numeric(14,2) NOT NULL,
    PRIMARY KEY (orig_month, charge_month, participant_code, rule),
    CHECK (charge_month > orig_month)
);

-- Work tables for the adjustment run. CUT = data at the original Cut-off,
-- NOW = data at the Cut-off of the invoice that carries the line.
CREATE TABLE stg.adj_invoice (
    basis char(3), participant_code char(3), cp_kw numeric, onpeak_kwh numeric, offpeak_kwh numeric,
    demand_charge numeric, energy_charge numeric, transmission_charge numeric);
CREATE TABLE stg.adj_meter (
    basis char(3), meter_no varchar(10), participant_code char(3), delivery_point varchar(40),
    cp_kwh numeric, onpeak_kwh numeric, offpeak_kwh numeric);

-- ---------------------------------------------------------------------
-- 3. Load
-- p_as_of left out: each month takes what was received by its own Cut-off.
-- p_as_of given:    everything received by that time (Central Prevailing).
-- ---------------------------------------------------------------------
DROP PROCEDURE dw.sp_load_intervals(date, date);
CREATE PROCEDURE dw.sp_load_intervals(p_from date, p_to date, p_as_of timestamp DEFAULT NULL)
LANGUAGE plpgsql
AS $$
BEGIN
    -- F9. Without a rate row for the day, 1.4 dropped the interval in silence
    IF EXISTS (SELECT 1 FROM dw.dim_date d
               WHERE  d.cal_date BETWEEN p_from AND p_to
               AND    NOT EXISTS (SELECT 1 FROM ref.rate r
                                  WHERE r.rate_code = 'LOSS_COMP_LOW'
                                  AND   d.cal_date >= r.valid_from AND d.cal_date < r.valid_to)) THEN
        RAISE EXCEPTION 'ref.rate has no LOSS_COMP_LOW for part of % to %. Enter the rates first', p_from, p_to;
    END IF;

    -- 1. Stage. The label is the END of the interval. With the season flag it
    --    fixes one moment in UTC; the local start is derived from that.
    DELETE FROM stg.interval_clean;

    INSERT INTO stg.interval_clean
          (meter_no, interval_start_local, interval_start_utc, season, kwh_reg, qual, rev, received_at)
    WITH months AS (
        SELECT DISTINCT d.bill_month,
               COALESCE(p_as_of, billing.fn_cutoff(d.bill_month)) AS as_of
        FROM   dw.dim_date d
        WHERE  d.cal_date BETWEEN p_from AND p_to
    ),
    r AS (
        SELECT x.*,
               (x.read_end + CASE x.season WHEN 'D' THEN interval '5 hours' ELSE interval '6 hours' END
                           - interval '15 minutes') AT TIME ZONE 'UTC' AS start_utc
        FROM   raw.mv90_interval x
        WHERE  x.read_end >= p_from AND x.read_end < p_to + 2
    )
    SELECT DISTINCT ON (r.meter_no, r.start_utc)
           r.meter_no,
           r.start_utc AT TIME ZONE 'America/Chicago',
           r.start_utc,
           r.season, r.kwh_reg, r.qual, r.rev, r.received_at
    FROM   r
    JOIN   months m
           ON  m.bill_month = date_trunc('month', r.start_utc AT TIME ZONE 'America/Chicago')::date
           AND r.received_at <= m.as_of
    WHERE  r.start_utc AT TIME ZONE 'America/Chicago' >= p_from
    AND    r.start_utc AT TIME ZONE 'America/Chicago' <  p_to + 1
    ORDER  BY r.meter_no, r.start_utc, r.rev DESC, r.received_at DESC, r.raw_id DESC;

    -- 2. Check each meter-day against the intervals it should have: 96, or 92
    --    and 100 on clock-change days, or from the moment of energizing.
    --    Lists silent meters and unknown meters too.
    DELETE FROM dq.quarantine_day WHERE local_date BETWEEN p_from AND p_to;

    INSERT INTO dq.quarantine_day (meter_no, local_date, interval_count, expected_count, reason)
    WITH span AS (
        SELECT meter_no, min(eff_from) AS on_at, max(eff_to) AS off_at
        FROM   dw.dim_meter WHERE meter_no IS NOT NULL GROUP BY meter_no
    ),
    want AS (
        SELECT s.meter_no, d.cal_date,
               floor(extract(epoch FROM
                   (least((d.cal_date + 1)::timestamp, s.off_at) AT TIME ZONE 'America/Chicago')
                 - (greatest(d.cal_date::timestamp, s.on_at)     AT TIME ZONE 'America/Chicago')) / 900)::integer AS n
        FROM   span s
        JOIN   dw.dim_date d ON d.cal_date BETWEEN p_from AND p_to
                            AND d.cal_date + 1 > s.on_at AND d.cal_date < s.off_at
    ),
    got AS (
        SELECT s.meter_no, s.interval_start_local::date AS cal_date, count(*)::integer AS n,
               count(m.meter_key)::integer AS n_known
        FROM   stg.interval_clean s
        LEFT   JOIN dw.dim_meter m ON  m.meter_no = s.meter_no
                                   AND s.interval_start_local >= m.eff_from
                                   AND s.interval_start_local <  m.eff_to
        GROUP  BY s.meter_no, s.interval_start_local::date
    )
    SELECT meter_no, cal_date, COALESCE(g.n, 0), COALESCE(w.n, 0),
           CASE WHEN g.n > g.n_known THEN 'Not in the meter master at that time. Not billed'
                ELSE 'Intervals missing' END
    FROM   want w FULL JOIN got g USING (meter_no, cal_date)
    WHERE  g.n IS DISTINCT FROM w.n OR g.n > g.n_known;

    -- 3. Replace the window in the fact. Part days load; the list above stops
    --    the month from being issued until each entry is cleared.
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
           s.interval_start_utc,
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
           AND s.interval_start_local <  o.valid_to;
END;
$$;

-- ---------------------------------------------------------------------
-- 4. Hourly views. Hours are told apart by UTC (F8); local time is a label.
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW dw.v_load_hour AS
SELECT x.participant_code,
       x.hour_utc AT TIME ZONE 'America/Chicago' AS hour_local,
       sum(x.kwh_delivered)                      AS load_kwh,
       x.hour_utc
FROM  (SELECT m.participant_code, f.kwh_delivered,
              date_trunc('hour', f.interval_start_utc, 'UTC') AS hour_utc
       FROM   dw.fact_interval f
       JOIN   dw.dim_meter m ON m.meter_key = f.meter_key) x
GROUP  BY x.participant_code, x.hour_utc;

-- F6. log_ts is the hour beginning in Central STANDARD Time, summer and
--     winter (Interface Notes, section 2).
-- F9. An hour exported twice counts once, newest row first.
CREATE OR REPLACE VIEW dw.v_dispatched_gen_hour AS
SELECT x.participant_code,
       x.hour_utc AT TIME ZONE 'America/Chicago' AS hour_local,
       sum(x.mwh) * 1000                         AS gen_kwh,
       x.hour_utc
FROM  (SELECT DISTINCT ON (g.plant, g.participant_code, g.dispatch_code, g.log_ts)
              g.participant_code, g.mwh,
              date_trunc('hour', g.log_ts + interval '6 hours') AT TIME ZONE 'UTC' AS hour_utc
       FROM   raw.gen_log g
       WHERE  g.dispatch_code = 'A'
       ORDER  BY g.plant, g.participant_code, g.dispatch_code, g.log_ts, g.gen_id DESC) x
GROUP  BY x.participant_code, x.hour_utc;

CREATE OR REPLACE VIEW billing.v_adjusted_hour AS
SELECT l.participant_code,
       l.hour_local,
       l.load_kwh,
       COALESCE(g.gen_kwh, 0)              AS gen_kwh,
       l.load_kwh + COALESCE(g.gen_kwh, 0) AS adjusted_kwh,
       l.hour_utc
FROM   dw.v_load_hour l
LEFT   JOIN dw.v_dispatched_gen_hour g
       ON  g.participant_code = l.participant_code
       AND g.hour_utc         = l.hour_utc;

-- ---------------------------------------------------------------------
-- 5. System Peak Hour, on Adjusted Load (F4). Earliest hour wins a tie.
-- ---------------------------------------------------------------------
DROP FUNCTION billing.fn_system_peak(date);
CREATE FUNCTION billing.fn_system_peak(p_month date)
RETURNS TABLE (hour_local timestamp, system_kw numeric, hour_utc timestamptz)
LANGUAGE sql STABLE
AS $$
    SELECT a.hour_local, sum(a.adjusted_kwh), a.hour_utc
    FROM   billing.v_adjusted_hour a
    WHERE  a.hour_local >= p_month
    AND    a.hour_local <  p_month + interval '1 month'
    GROUP  BY a.hour_local, a.hour_utc
    ORDER  BY sum(a.adjusted_kwh) DESC, a.hour_utc
    LIMIT  1;
$$;

-- ---------------------------------------------------------------------
-- 6. The Schedule B computation, in one place. Reads the fact, writes nothing.
--    The invoice build, the check before issue and the adjustment run all use it.
-- ---------------------------------------------------------------------
CREATE FUNCTION billing.fn_compute(p_month date)
RETURNS TABLE (participant_code char(3), system_peak_hour timestamp,
               cp_kw numeric, ratchet_kw numeric, billing_demand_kw numeric,
               onpeak_kwh numeric, offpeak_kwh numeric,
               demand_charge numeric, energy_charge numeric, transmission_charge numeric)
LANGUAGE sql STABLE
AS $$
    WITH rate AS (
        SELECT max(r.rate_value) FILTER (WHERE r.rate_code = 'DEMAND_KW')      AS dem,
               max(r.rate_value) FILTER (WHERE r.rate_code = 'ENERGY_ON_KWH')  AS on_pk,
               max(r.rate_value) FILTER (WHERE r.rate_code = 'ENERGY_OFF_KWH') AS off_pk,
               max(r.rate_value) FILTER (WHERE r.rate_code = 'RATCHET_PCT')    AS pct
        FROM   ref.rate r
        WHERE  p_month >= r.valid_from AND p_month < r.valid_to
    ),
    trn AS (   -- zero in a trial until the SPP statement is in; issue is blocked
        SELECT COALESCE((SELECT t.amount FROM ref.transmission_invoice t
                         WHERE  t.bill_month = p_month), 0) AS amt
    ),
    hrs AS (
        SELECT a.participant_code AS pc, a.hour_utc, a.adjusted_kwh,
               h.is_onpeak_hour AND d.iso_dow <= 5 AND NOT d.is_holiday AS is_on
        FROM   billing.v_adjusted_hour a
        JOIN   dw.dim_date d ON d.cal_date = a.hour_local::date
        JOIN   dw.dim_hour h ON h.hour_key = extract(hour FROM a.hour_local)
        WHERE  d.bill_month = p_month
    ),
    pk AS (SELECT s.hour_local, s.hour_utc FROM billing.fn_system_peak(p_month) s),
    det AS (
        SELECT hrs.pc,
               COALESCE(round(sum(hrs.adjusted_kwh) FILTER (WHERE hrs.hour_utc = pk.hour_utc)), 0) AS cp,
               COALESCE(round(sum(hrs.adjusted_kwh) FILTER (WHERE hrs.is_on)), 0)     AS on_kwh,
               COALESCE(round(sum(hrs.adjusted_kwh) FILTER (WHERE NOT hrs.is_on)), 0) AS off_kwh
        FROM   hrs CROSS JOIN pk
        GROUP  BY hrs.pc
    ),
    rat AS (   -- F1. The eleven Billing Months next preceding, 3.2(b)
        SELECT c.participant_code AS pc, round(rate.pct * max(c.cp_kw)) AS kw
        FROM   billing.cp_history c CROSS JOIN rate
        WHERE  c.bill_month >= p_month - interval '11 months'
        AND    c.bill_month <  p_month
        GROUP  BY c.participant_code, rate.pct
    ),
    shr AS (
        SELECT det.pc, round(trn.amt * det.cp / sum(det.cp) OVER (), 2) AS amt,
               row_number() OVER (ORDER BY det.cp DESC, det.pc) AS rn
        FROM   det CROSS JOIN trn
    )
    SELECT det.pc::char(3), pk.hour_local, det.cp, rat.kw, greatest(det.cp, rat.kw),
           det.on_kwh, det.off_kwh,
           round(greatest(det.cp, rat.kw) * rate.dem, 2),
           round(det.on_kwh * rate.on_pk, 2) + round(det.off_kwh * rate.off_pk, 2),
           shr.amt + CASE WHEN shr.rn = 1
                          THEN trn.amt - (SELECT sum(z.amt) FROM shr z) ELSE 0 END    -- 5.3
    FROM   det
    JOIN   shr ON shr.pc = det.pc
    JOIN   rat ON rat.pc = det.pc
    CROSS  JOIN pk CROSS JOIN rate CROSS JOIN trn;
$$;

-- ---------------------------------------------------------------------
-- 7. Build a month that has not been issued
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE billing.sp_build_invoices(p_month date)
LANGUAGE plpgsql
AS $$
BEGIN
    IF EXISTS (SELECT 1 FROM billing.invoice i
               WHERE i.bill_month = p_month
               AND  (i.issued_on IS NOT NULL OR i.source = 'WORKBOOK')) THEN
        RAISE EXCEPTION '% is issued and cannot be rebuilt (Schedule B 7.2). Use billing.sp_build_adjustments', p_month;
    END IF;
    IF (SELECT count(DISTINCT r.rate_code) FROM ref.rate r
        WHERE  r.rate_code IN ('DEMAND_KW', 'ENERGY_ON_KWH', 'ENERGY_OFF_KWH', 'RATCHET_PCT')
        AND    p_month >= r.valid_from AND p_month < r.valid_to) < 4 THEN
        RAISE EXCEPTION 'ref.rate is not complete for %', p_month;
    END IF;

    DELETE FROM billing.invoice WHERE bill_month = p_month;

    INSERT INTO billing.invoice
          (bill_month, participant_code, system_peak_hour, cp_kw, ratchet_kw,
           billing_demand_kw, onpeak_kwh, offpeak_kwh,
           demand_charge, energy_charge, transmission_charge, adjustment_charge, total_charge)
    SELECT p_month, c.participant_code, c.system_peak_hour, c.cp_kw, c.ratchet_kw,
           c.billing_demand_kw, c.onpeak_kwh, c.offpeak_kwh,
           c.demand_charge, c.energy_charge, c.transmission_charge, a.amt,
           c.demand_charge + c.energy_charge + c.transmission_charge + a.amt
    FROM   billing.fn_compute(p_month) c
    CROSS  JOIN LATERAL (SELECT COALESCE(sum(x.amount), 0) AS amt
                         FROM   billing.prior_period_adjustment x
                         WHERE  x.charge_month = p_month
                         AND    x.participant_code = c.participant_code) a;
    IF NOT FOUND THEN
        RAISE NOTICE 'No load for %, nothing built', p_month;
        RETURN;
    END IF;

    INSERT INTO billing.cp_history (participant_code, bill_month, cp_kw)
    SELECT i.participant_code, p_month, i.cp_kw
    FROM   billing.invoice i WHERE i.bill_month = p_month
    ON CONFLICT (participant_code, bill_month) DO UPDATE SET cp_kw = EXCLUDED.cp_kw;
END;
$$;

-- ---------------------------------------------------------------------
-- 8. What still stands in the way of issuing a month (F3, F9)
-- ---------------------------------------------------------------------
CREATE FUNCTION billing.fn_open_items(p_month date) RETURNS TABLE (item text)
LANGUAGE sql STABLE
AS $$
    SELECT format('%s %s: %s of %s intervals. %s', q.meter_no, q.local_date,
                  q.interval_count, q.expected_count, q.reason)
    FROM   dq.quarantine_day q
    WHERE  q.local_date >= p_month AND q.local_date < p_month + interval '1 month'
    UNION ALL
    SELECT format('%s: no interval loaded for any meter', d.cal_date)
    FROM   dw.dim_date d
    WHERE  d.bill_month = p_month
    AND    NOT EXISTS (SELECT 1 FROM dw.fact_interval f WHERE f.date_key = d.date_key)
    UNION ALL
    SELECT 'SPP transmission amount not entered'
    WHERE  NOT EXISTS (SELECT 1 FROM ref.transmission_invoice t WHERE t.bill_month = p_month)
    UNION ALL
    SELECT format('%s: %s of 11 months of CP Demand history', p.participant_code, count(c.bill_month))
    FROM   dw.dim_participant p
    LEFT   JOIN billing.cp_history c
           ON  c.participant_code = p.participant_code
           AND c.bill_month >= p_month - interval '11 months' AND c.bill_month < p_month
    GROUP  BY p.participant_code HAVING count(c.bill_month) <> 11
    UNION ALL
    SELECT format('%s: no invoice built', p.participant_code)
    FROM   dw.dim_participant p
    WHERE  NOT EXISTS (SELECT 1 FROM billing.invoice i
                       WHERE i.bill_month = p_month AND i.participant_code = p.participant_code);
$$;

-- ---------------------------------------------------------------------
-- 9. Issue: check, archive, stamp, lock (7.1, 7.2, 8.1)
--    A month issued from the Settlements workbook is put on record the same
--    way: insert its nine rows in billing.invoice with source = 'WORKBOOK',
--    load the month, then call this.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE billing.sp_issue_invoices(p_month date, p_issued_on date)
LANGUAGE plpgsql
AS $$
DECLARE
    v_open text;
BEGIN
    IF EXISTS (SELECT 1 FROM billing.invoice
               WHERE bill_month = p_month AND issued_on IS NOT NULL) THEN
        RAISE EXCEPTION '% is already issued (Schedule B 7.2)', p_month;
    END IF;
    IF p_issued_on < billing.fn_cutoff(p_month)::date THEN
        RAISE EXCEPTION '% cannot be issued before its Cut-off, %', p_month, billing.fn_cutoff(p_month);
    END IF;
    SELECT string_agg(o.item, '; ') INTO v_open FROM billing.fn_open_items(p_month) o;
    IF v_open IS NOT NULL THEN
        RAISE EXCEPTION '% cannot be issued: %', p_month, v_open;
    END IF;
    -- The figures Finance reviewed must be the figures the data gives now
    IF EXISTS (SELECT 1 FROM billing.invoice i
               LEFT JOIN billing.fn_compute(p_month) c ON c.participant_code = i.participant_code
               WHERE  i.bill_month = p_month AND i.source = 'WAREHOUSE'
               AND   (i.cp_kw, i.billing_demand_kw, i.onpeak_kwh, i.offpeak_kwh,
                      i.demand_charge, i.energy_charge, i.transmission_charge)
                     IS DISTINCT FROM
                     (c.cp_kw, c.billing_demand_kw, c.onpeak_kwh, c.offpeak_kwh,
                      c.demand_charge, c.energy_charge, c.transmission_charge)) THEN
        RAISE EXCEPTION '% no longer agrees with the loaded data. Load, rebuild and review again', p_month;
    END IF;

    INSERT INTO billing.issued_month (bill_month, issued_on, cutoff_at, spp_amount, rates, cp_history, holidays)
    SELECT p_month, p_issued_on, billing.fn_cutoff(p_month), t.amount,
           (SELECT jsonb_object_agg(r.rate_code, r.rate_value) FROM ref.rate r
            WHERE  p_month >= r.valid_from AND p_month < r.valid_to),
           (SELECT jsonb_agg(to_jsonb(c)) FROM billing.cp_history c
            WHERE  c.bill_month >= p_month - interval '11 months' AND c.bill_month < p_month),
           (SELECT COALESCE(jsonb_agg(d.cal_date), '[]') FROM dw.dim_date d
            WHERE  d.bill_month = p_month AND d.is_holiday)
    FROM   ref.transmission_invoice t WHERE t.bill_month = p_month;

    INSERT INTO billing.issued_interval
    SELECT p_month, m.meter_no, m.participant_code, m.delivery_point, f.interval_start_utc,
           f.interval_start_local, f.kwh_reg, f.multiplier, f.loss_factor, f.kwh_delivered, f.qual, f.rev
    FROM   dw.fact_interval f
    JOIN   dw.dim_meter m ON m.meter_key = f.meter_key
    WHERE  f.interval_start_local >= p_month
    AND    f.interval_start_local <  p_month + interval '1 month';

    INSERT INTO billing.issued_generation
    SELECT p_month, g.participant_code, g.hour_utc, g.gen_kwh
    FROM   dw.v_dispatched_gen_hour g
    WHERE  g.hour_local >= p_month AND g.hour_local < p_month + interval '1 month';

    INSERT INTO billing.cp_history (participant_code, bill_month, cp_kw)    -- workbook months
    SELECT i.participant_code, p_month, i.cp_kw FROM billing.invoice i WHERE i.bill_month = p_month
    ON CONFLICT (participant_code, bill_month) DO UPDATE SET cp_kw = EXCLUDED.cp_kw;

    UPDATE billing.invoice SET issued_on = p_issued_on WHERE bill_month = p_month;
END;
$$;

CREATE FUNCTION billing.fn_protect_issued() RETURNS trigger
LANGUAGE plpgsql
AS $$
BEGIN
    IF TG_TABLE_NAME = 'invoice' THEN
        IF OLD.issued_on IS NULL THEN
            RETURN CASE TG_OP WHEN 'DELETE' THEN OLD ELSE NEW END;
        END IF;
    ELSIF TG_TABLE_NAME = 'prior_period_adjustment' THEN
        IF NOT EXISTS (SELECT 1 FROM billing.invoice i
                       WHERE i.bill_month = CASE TG_OP WHEN 'INSERT' THEN NEW.charge_month ELSE OLD.charge_month END
                       AND   i.issued_on IS NOT NULL) THEN
            RETURN CASE TG_OP WHEN 'DELETE' THEN OLD ELSE NEW END;
        END IF;
    END IF;
    RAISE EXCEPTION 'billing.%: an issued invoice and its records are not changed (Schedule B 7.2, 8.1)', TG_TABLE_NAME;
END;
$$;
CREATE TRIGGER tr_protect BEFORE UPDATE OR DELETE ON billing.invoice
    FOR EACH ROW EXECUTE FUNCTION billing.fn_protect_issued();
CREATE TRIGGER tr_protect BEFORE INSERT OR UPDATE OR DELETE ON billing.prior_period_adjustment
    FOR EACH ROW EXECUTE FUNCTION billing.fn_protect_issued();
CREATE TRIGGER tr_protect BEFORE UPDATE OR DELETE ON billing.issued_month
    FOR EACH ROW EXECUTE FUNCTION billing.fn_protect_issued();
CREATE TRIGGER tr_protect BEFORE UPDATE OR DELETE ON billing.issued_interval
    FOR EACH ROW EXECUTE FUNCTION billing.fn_protect_issued();
CREATE TRIGGER tr_protect BEFORE UPDATE OR DELETE ON billing.issued_generation
    FOR EACH ROW EXECUTE FUNCTION billing.fn_protect_issued();

-- ---------------------------------------------------------------------
-- 10. Prior-period adjustments (7.3, 7.4)
-- Recomputes an issued month twice and charges the differences to an invoice
-- not yet issued:
--   7.4 billing error: data at the ORIGINAL Cut-off, less the invoice as issued
--   7.3 late data:     data at the Cut-off of p_charge, less the line above
-- Anything already charged on an earlier invoice is taken off. Safe to re-run.
-- ---------------------------------------------------------------------
CREATE PROCEDURE stg.sp_adj_snapshot(p_month date, p_basis char(3))
LANGUAGE sql
AS $$
    INSERT INTO stg.adj_invoice
    SELECT p_basis, c.participant_code, c.cp_kw, c.onpeak_kwh, c.offpeak_kwh,
           c.demand_charge, c.energy_charge, c.transmission_charge
    FROM   billing.fn_compute(p_month) c;

    INSERT INTO stg.adj_meter
    SELECT p_basis, m.meter_no, m.participant_code, m.delivery_point,
           COALESCE(sum(f.kwh_delivered) FILTER (WHERE date_trunc('hour', f.interval_start_utc, 'UTC') = pk.hour_utc), 0),
           COALESCE(sum(f.kwh_delivered) FILTER (WHERE h.is_onpeak_hour AND d.iso_dow <= 5 AND NOT d.is_holiday), 0),
           COALESCE(sum(f.kwh_delivered) FILTER (WHERE NOT (h.is_onpeak_hour AND d.iso_dow <= 5 AND NOT d.is_holiday)), 0)
    FROM   dw.fact_interval f
    JOIN   dw.dim_meter m ON m.meter_key = f.meter_key
    JOIN   dw.dim_date  d ON d.date_key  = f.date_key
    JOIN   dw.dim_hour  h ON h.hour_key  = f.hour_key
    CROSS  JOIN billing.fn_system_peak(p_month) pk
    WHERE  d.bill_month = p_month
    GROUP  BY m.meter_no, m.participant_code, m.delivery_point;
$$;

CREATE PROCEDURE billing.sp_build_adjustments(p_orig date, p_charge date)
LANGUAGE plpgsql
AS $$
DECLARE
    v_last date := (p_orig + interval '1 month' - interval '1 day')::date;
    v_prev date;       -- last invoice that already carried a line for p_orig
BEGIN
    IF NOT EXISTS (SELECT 1 FROM billing.invoice WHERE bill_month = p_orig AND issued_on IS NOT NULL) THEN
        RAISE EXCEPTION '% is not issued; rebuild it instead', p_orig;
    END IF;
    DELETE FROM billing.prior_period_adjustment WHERE orig_month = p_orig AND charge_month = p_charge;
    DELETE FROM stg.adj_invoice;
    DELETE FROM stg.adj_meter;

    INSERT INTO stg.adj_invoice            -- as issued
    SELECT 'INV', i.participant_code, i.cp_kw, i.onpeak_kwh, i.offpeak_kwh,
           i.demand_charge, i.energy_charge, i.transmission_charge
    FROM   billing.invoice i WHERE i.bill_month = p_orig;

    CALL dw.sp_load_intervals(p_orig, v_last, billing.fn_cutoff(p_orig));
    CALL stg.sp_adj_snapshot(p_orig, 'CUT');
    SELECT max(charge_month) INTO v_prev FROM billing.prior_period_adjustment
    WHERE  orig_month = p_orig AND charge_month < p_charge AND rule = '7.3';
    IF v_prev IS NOT NULL THEN
        CALL dw.sp_load_intervals(p_orig, v_last, billing.fn_cutoff(v_prev));
        CALL stg.sp_adj_snapshot(p_orig, 'PRV');
    END IF;
    CALL dw.sp_load_intervals(p_orig, v_last, billing.fn_cutoff(p_charge));
    CALL stg.sp_adj_snapshot(p_orig, 'NOW');

    INSERT INTO billing.prior_period_adjustment
    WITH step (rule, b_from, b_to) AS (VALUES ('7.4', 'INV', 'CUT'), ('7.3', 'CUT', 'NOW')),
    mtr AS (   -- Delivery Points that moved since the last invoice with a line for this month
        SELECT n.participant_code AS pc,
               string_agg(format('%s: on-peak %s kWh, off-peak %s kWh, peak hour %s kW', n.delivery_point,
                   to_char(n.onpeak_kwh  - COALESCE(c.onpeak_kwh, 0),  'FMSG999,999,990'),
                   to_char(n.offpeak_kwh - COALESCE(c.offpeak_kwh, 0), 'FMSG999,999,990'),
                   to_char(n.cp_kwh      - COALESCE(c.cp_kwh, 0),      'FMSG999,999,990')), '; ' ORDER BY n.meter_no) AS txt
        FROM   stg.adj_meter n
        LEFT   JOIN stg.adj_meter c ON  c.meter_no = n.meter_no
                                    AND c.basis = CASE WHEN v_prev IS NULL THEN 'CUT' ELSE 'PRV' END
        WHERE  n.basis = 'NOW'
        AND   (n.onpeak_kwh, n.offpeak_kwh, n.cp_kwh) IS DISTINCT FROM (c.onpeak_kwh, c.offpeak_kwh, c.cp_kwh)
        GROUP  BY n.participant_code
    ),
    diff AS (
        SELECT s.rule, t.participant_code AS pc,
               t.cp_kw               - f.cp_kw               - COALESCE(p.cp, 0)  AS cp,
               t.onpeak_kwh          - f.onpeak_kwh          - COALESCE(p.on_, 0) AS on_,
               t.offpeak_kwh         - f.offpeak_kwh         - COALESCE(p.off, 0) AS off,
               t.demand_charge       - f.demand_charge       - COALESCE(p.dem, 0) AS dem,
               t.energy_charge       - f.energy_charge       - COALESCE(p.ene, 0) AS ene,
               t.transmission_charge - f.transmission_charge - COALESCE(p.trn, 0) AS trn
        FROM   step s
        JOIN   stg.adj_invoice t ON t.basis = s.b_to
        JOIN   stg.adj_invoice f ON f.basis = s.b_from AND f.participant_code = t.participant_code
        LEFT   JOIN LATERAL (
               SELECT sum(x.cp_kw_change) AS cp, sum(x.onpeak_kwh_change) AS on_, sum(x.offpeak_kwh_change) AS off,
                      sum(x.demand_change) AS dem, sum(x.energy_change) AS ene, sum(x.transmission_change) AS trn
               FROM   billing.prior_period_adjustment x
               WHERE  x.orig_month = p_orig AND x.participant_code = t.participant_code AND x.rule = s.rule) p ON true
    )
    SELECT p_orig, p_charge, d.pc, d.rule,
           CASE WHEN d.rule = '7.3' AND mtr.txt IS NOT NULL THEN 'Late meter data. ' || mtr.txt
                WHEN d.cp = 0 AND d.on_ = 0 AND d.off = 0
                     THEN 'Share of transmission only. CP Demand corrected for '
                          || COALESCE((SELECT string_agg(y.participant_name || format(' by %s kW', to_char(z.cp, 'FMSG999,999,990')), ', ' ORDER BY y.participant_name)
                                       FROM   diff z JOIN dw.dim_participant y ON y.participant_code = z.pc
                                       WHERE  z.rule = d.rule AND z.cp <> 0), 'another Participant')
                ELSE (SELECT string_agg(DISTINCT m.delivery_point, ', ') FROM dw.dim_meter m
                      WHERE m.participant_code = d.pc
                      AND   m.eff_from < p_orig + interval '1 month' AND m.eff_to > p_orig)
                     || format(': on-peak %s kWh, off-peak %s kWh, CP Demand %s kW',
                               to_char(d.on_, 'FMSG999,999,990'), to_char(d.off, 'FMSG999,999,990'),
                               to_char(d.cp,  'FMSG999,999,990')) END,
           d.cp, d.on_, d.off, d.dem, d.ene, d.trn, d.dem + d.ene + d.trn
    FROM   diff d LEFT JOIN mtr ON mtr.pc = d.pc
    WHERE  (d.cp, d.on_, d.off, d.dem, d.ene, d.trn) IS DISTINCT FROM (0, 0, 0, 0, 0, 0);

    -- The ratchet of later months looks at CP Demand as corrected. The figure
    -- as issued stays in billing.invoice.
    INSERT INTO billing.cp_history (participant_code, bill_month, cp_kw)
    SELECT n.participant_code, p_orig, n.cp_kw FROM stg.adj_invoice n WHERE n.basis = 'NOW'
    ON CONFLICT (participant_code, bill_month) DO UPDATE SET cp_kw = EXCLUDED.cp_kw;
END;
$$;

-- ---------------------------------------------------------------------
-- 11. Nightly. An issued month is never rebuilt. Data that came in after its
--     Cut-off goes to the next open invoice as an adjustment.
-- ---------------------------------------------------------------------
CREATE OR REPLACE PROCEDURE billing.sp_nightly(p_run_date date)
LANGUAGE plpgsql
AS $$
DECLARE
    v_this   date := date_trunc('month', p_run_date - 1)::date;
    v_prior  date := (date_trunc('month', p_run_date - 1) - interval '1 month')::date;
    v_charge date := v_this;        -- earliest month still open
    v_m      date;
BEGIN
    IF NOT EXISTS (SELECT 1 FROM billing.invoice WHERE bill_month = v_prior AND issued_on IS NOT NULL) THEN
        v_charge := v_prior;
        CALL dw.sp_load_intervals(v_prior, v_this - 1);
    END IF;

    FOR v_m IN SELECT s.bill_month FROM billing.issued_month s
               WHERE  s.bill_month < v_charge
               AND    s.bill_month >= v_charge - interval '12 months'
               AND    EXISTS (SELECT 1 FROM raw.mv90_interval r
                              WHERE r.read_end >  s.bill_month
                              AND   r.read_end <= s.bill_month + interval '1 month'
                              AND   r.received_at > s.cutoff_at)
               ORDER  BY s.bill_month
    LOOP
        CALL billing.sp_build_adjustments(v_m, v_charge);
    END LOOP;

    IF v_charge = v_prior THEN
        CALL billing.sp_build_invoices(v_prior);
    END IF;

    IF EXISTS (SELECT 1 FROM ref.rate WHERE v_this >= valid_from AND v_this < valid_to) THEN
        CALL dw.sp_load_intervals(v_this, p_run_date - 1);
        CALL billing.sp_build_invoices(v_this);
    ELSE
        RAISE WARNING 'No rates for %. The month was not loaded or built', v_this;
    END IF;
END;
$$;

-- ---------------------------------------------------------------------
-- 12. Reporting. New columns go at the end so that existing readers still work.
-- ---------------------------------------------------------------------
CREATE OR REPLACE VIEW rpt.v_invoice_register AS
SELECT i.bill_month,
       p.participant_name,
       to_char(i.system_peak_hour, 'YYYY-MM-DD') AS peak_date,
       extract(hour FROM i.system_peak_hour)::integer + 1 AS peak_hour_ending,
       i.cp_kw, i.ratchet_kw, i.billing_demand_kw,
       i.onpeak_kwh, i.offpeak_kwh,
       i.demand_charge, i.energy_charge, i.transmission_charge, i.total_charge,
       i.issued_on,
       i.adjustment_charge,
       i.source
FROM   billing.invoice i
JOIN   dw.dim_participant p ON p.participant_code = i.participant_code;

CREATE VIEW rpt.v_prior_period_adjustment AS
SELECT a.charge_month, p.participant_name,
       'Prior-period adjustment' AS heading,
       to_char(a.orig_month, 'FMMonth YYYY') AS month_adjusted,
       a.rule, a.detail, a.amount
FROM   billing.prior_period_adjustment a
JOIN   dw.dim_participant p ON p.participant_code = a.participant_code;

CREATE OR REPLACE VIEW rpt.v_quarantine AS
SELECT q.meter_no, q.local_date, q.interval_count, q.logged_at, q.expected_count, q.reason
FROM   dq.quarantine_day q;

COMMIT;

-- =====================================================================
-- AFTER APPLYING
--   CALL dw.sp_load_intervals('2026-10-01', '2026-10-31');
--   CALL billing.sp_build_invoices('2026-10-01');
--   SELECT * FROM rpt.v_quarantine WHERE local_date < '2026-11-01';    -- no rows
--   SELECT * FROM rpt.v_invoice_register WHERE bill_month = '2026-10-01';
-- Expected for October 2026: peak 2026-10-06 HE 17, CP Demand 119,601 kW,
-- nine invoices totalling 3,738,532.19, each as in the review workbook.
--
-- BEFORE THE FIRST LIVE MONTH
--   * Enter Exhibit B-1 rates for 2027 in ref.rate (all five codes), and the
--     SPP amount for each month. Without them the month will not build or issue.
--   * Put each month issued from the Settlements workbook on record, oldest
--     first (see section 9), so that late data for it can be carried forward.
--   * Confirm the 2027 rows of ref.holiday against NERC's published calendar.
-- NOT COVERED
--   * Estimated invoices under 7.5. Issue those by hand.
--   * The nightly job looks for late METER data only. The historian export has
--     no time of receipt. If generation, a meter master row, a rate or an SPP
--     amount is corrected after issue, run by hand:
--       CALL billing.sp_build_adjustments(<month corrected>, <next open month>);
--       CALL billing.sp_build_invoices(<next open month>);
--     7.4 limits billing-error corrections to twelve months from the invoice.
-- =====================================================================
