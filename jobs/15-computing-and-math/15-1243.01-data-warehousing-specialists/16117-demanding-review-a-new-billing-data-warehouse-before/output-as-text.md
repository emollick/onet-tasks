# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 03\_schedule\_b\_corrections\_r1.4.sql

[Open the file](output/03_schedule_b_corrections_r1.4.sql) · SQL code, 41 KB

```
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

… (the rest is in the original file)
```

## October\_2026\_Schedule\_B\_Invoices\_and\_Test\_Review.xlsx

[Open the file](output/October_2026_Schedule_B_Invoices_and_Test_Review.xlsx) · Excel workbook, 34 KB

**Sheet: Summary**

| October 2026 under Schedule B: what was due, what the trial said, what was issued |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Review of warehouse Release 1.4 under Schedule B, 9.2. Dollars. |   |   |   |   |   |   |
| City | Schedule B requires | Trial, Release 1.4 | Trial less required | Percent | Issued November 6 | Issued less required |
| Burdell | 296642 | 293712 | -2929.64 | -0.0099 | 296923 | 280.86 |
| Carden | 311344 | 284229 | -27115.2 | -0.0871 | 311640 | 296.17 |
| Cottonwood Crossing | 394181 | 392117 | -2064.27 | -0.0052 | 394540 | 359.28 |
| Fort Ames | 424017 | 422445 | -1571.64 | -0.0037 | 424418 | 401.59 |
| Halstrom | 685718 | 676525 | -9192.93 | -0.0134 | 686366 | 648.14 |
| Lyndale | 217495 | 258606 | 41110.8 | 0.189 | 217690 | 194.21 |
| Neosho Bend | 188493 | 161339 | -27154.1 | -0.1441 | 162938 | -25554.8 |
| Quillan | 244333 | 243398 | -934.99 | -0.0038 | 244566 | 233.15 |
| Wakeford | 976309 | 972356 | -3953.19 | -0.004 | 977239 | 929.83 |
| Agency, net | 3,738,532.19 | 3,704,727.05 | -33805.1 | -0.009 | 3,716,320.63 | -22211.6 |
| Wrong, ignoring sign |   |   | 116027 |   |   | 28898 |
| The two answers |   |   |   |   |   |   |
| Wakeford, October | Neither figure is right. Schedule B gives \$976,308.78. You were invoiced \$977,238.61, which is \$929.83 too much. The trial figure of \$972,355.59 is \$3,953.19 too little. |   |   |   |   |   |
| The 1.0142 factor | Correct, and nobody is favored. Burdell, Carden and Quillan are metered on the low side of Agency transformers (2.3). Wakeford is metered at 34.5 kV, on the high side. |   |   |   |   |   |
| Sheets |   |   |   |   |   |   |
| October invoices | Every determinant and charge for each city, required beside trial. |   |   |   |   |   |
| November lines | October as issued, and the prior-period adjustment each city should see on its November invoice. |   |   |   |   |   |
| Effect of each fault | What each fault did to October by city, taken on its own. |   |   |   |   |   |
| 37 tests | Whether each test can be relied on, and why. |   |   |   |   |   |
| Corrected code, run | What was run on the .sql file and what came back. |   |   |   |   |   |
| What this rests on |   |   |   |   |   |   |
| Trial reproduced | Both scripts were run on an empty PostgreSQL 16 database with the files supplied. The nine trial invoices came back to the cent. |   |   |   |   |   |
| Required figures | Computed twice: by the corrected SQL, and by a separate program written from Schedule B and not from the warehouse code. Every determinant and charge agrees. |   |   |   |   |   |
| Issued figures | Only Wakeford's invoice was in the folder. The other eight are reconstructed: Schedule B with Neosho Bend held at 6,000. That gives Wakeford's invoice exactly and the issued Agency total of \$3,716,320.63 exactly. Each city should compare with its own copy. |   |   |   |   |   |
| NERC holidays | The list is not in the folder. The standard six were used (New Year's, Memorial, Independence, Labor, Thanksgiving, Christmas). Wakeford's invoiced On-Peak kWh confirm that October 12 was billed on-peak. |   |   |   |   |   |
| Earlier CP Demand | September 2025 to September 2026 comes from the Settlements workbook, as loaded in Release 1.4. Wakeford's August 2026 figure (46,682 kW) agrees with its invoice. The rest could not be traced further. |   |   |   |   |   |

**Sheet: October invoices**

| October 2026 invoices as Schedule B requires them, beside the trial |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Data in hand at the Cut-off, November 4, 2026, 5:00 p.m. Schedule B amounts are live formulas on the determinants. Trial amounts are the Release 1.4 register of November 12; it shows one energy figure, split here from its kWh. |   |   |   |   |   |   |
| Rates and Agency amounts |   |   |   |   |   |   |
|   | Demand Rate, \$ per kW |   | 11.85 |   |   | Exhibit B-1 |
|   | On-Peak Energy Rate, \$ per kWh |   | 0.0438 |   |   | Exhibit B-1 |
|   | Off-Peak Energy Rate, \$ per kWh |   | 0.0291 |   |   | Exhibit B-1 |
|   | Ratchet percentage |   | 0.6 |   |   | 3.2(b) |
|   | SPP network transmission, October, \$ |   | 412319 |   |   | SPP TRN-2026-10 final, as entered in Release 1.4; same amount on Wakeford's invoice |
| City | Determinant or charge | Unit | Schedule B requires | Trial, Release 1.4 | Trial less required | How the required figure is computed |
| Burdell | System Peak Hour | CPT | Oct 6, HE 1700 | Oct 7, HE 1800 | Different hour | Hour with the greatest sum of Adjusted Loads, 1.5 |
| Burdell | CP Demand | kW | 9537 | 9389 | -148 | Adjusted Load in the System Peak Hour, 1.6. |
| Burdell | CP Demand, all Participants | kW | 119601 | 116651 | -2950 | Sum of the nine |
| Burdell | Highest CP Demand in the look-back | kW | 13975 | 13975 | 0 | August 2026. Eleven months, Nov 2025 to Sep 2026 |
| Burdell | Ratchet amount at 60% | kW | 8385 | 8385 | 0 | 3.2(b) |
| Burdell | Billing Demand | kW | 9537 | 9389 | -148 | Greater of CP Demand and ratchet amount |
| Burdell | On-Peak energy | kWh | 2245478 | 2144514 | -100964 | x9,600 x1.0142. October 12 is on-peak |
| Burdell | Off-Peak energy | kWh | 1800623 | 1901587 | 100964 |   |
| Burdell | Demand charge | \$ | 113013 | 111260 | -1753.8 | Billing Demand x \$11.85 |
| Burdell | Energy charge, On-Peak | \$ | 98351.9 | 93929.7 | -4422.23 | On-Peak kWh x \$0.0438 |
| Burdell | Energy charge, Off-Peak | \$ | 52398.1 | 55336.2 | 2938.05 | Off-Peak kWh x \$0.0291 |
| Burdell | Transmission charge | \$ | 32878.3 | 33186.7 | 308.34 | Share of CP Demand x SPP amount |
| Burdell | Prior-period adjustment | \$ | 0 | 0 | 0 | None on October. See sheet "November lines" |
| Burdell | Total due | \$ | 296642 | 293712 | -2929.64 |   |
| Carden | System Peak Hour | CPT | Oct 6, HE 1700 | Oct 7, HE 1800 | Different hour | Hour with the greatest sum of Adjusted Loads, 1.5 |
| Carden | CP Demand | kW | 10057 | 9707 | -350 | Adjusted Load in the System Peak Hour, 1.6. |
| Carden | CP Demand, all Participants | kW | 119601 | 116651 | -2950 | Sum of the nine |
| Carden | Highest CP Demand in the look-back | kW | 14775 | 14775 | 0 | August 2026. Eleven months, Nov 2025 to Sep 2026 |
| Carden | Ratchet amount at 60% | kW | 8865 | 8865 | 0 | 3.2(b) |
| Carden | Billing Demand | kW | 10057 | 9707 | -350 | Greater of CP Demand and ratchet amount |
| Carden | On-Peak energy | kWh | 2344224 | 1911935 | -432289 | Carden North x7,200 and, from Oct 19 11:00, Carden South x4,800, both x1.0142. October 12 is on-peak |
| Carden | Off-Peak energy | kWh | 1883867 | 1757642 | -126225 |   |
| Carden | Demand charge | \$ | 119175 | 115028 | -4147.5 | Billing Demand x \$11.85 |
| Carden | Energy charge, On-Peak | \$ | 102677 | 83742.8 | -18934.3 | On-Peak kWh x \$0.0438 |
| Carden | Energy charge, Off-Peak | \$ | 54820.5 | 51147.4 | -3673.15 | Off-Peak kWh x \$0.0291 |
| Carden | Transmission charge | \$ | 34671 | 34310.7 | -360.32 | Share of CP Demand x SPP amount |
| Carden | Prior-period adjustment | \$ | 0 | 0 | 0 | None on October. See sheet "November lines" |
| Carden | Total due | \$ | 311344 | 284229 | -27115.2 |   |
| Cottonwood Crossing | System Peak Hour | CPT | Oct 6, HE 1700 | Oct 7, HE 1800 | Different hour | Hour with the greatest sum of Adjusted Loads, 1.5 |
| Cottonwood Crossing | CP Demand | kW | 12200 | 11844 | -356 | Adjusted Load in the System Peak Hour, 1.6. |
| Cottonwood Crossing | CP Demand, all Participants | kW | 119601 | 116651 | -2950 | Sum of the nine |
| Cottonwood Crossing | Highest CP Demand in the look-back | kW | 22610 | 22610 | 0 | August 2026. Eleven months, Nov 2025 to Sep 2026 |
| Cottonwood Crossing | Ratchet amount at 60% | kW | 13566 | 13566 | 0 | 3.2(b) |
| Cottonwood Crossing | Billing Demand | kW | 13566 | 13566 | 0 | Greater of CP Demand and ratchet amount. Ratchet governs |
| Cottonwood Crossing | On-Peak energy | kWh | 2858050 | 2730866 | -127184 | Two meters, x9,600 and x7,200. October 12 is on-peak |
| Cottonwood Crossing | Off-Peak energy | kWh | 2274306 | 2401491 | 127185 |   |
| Cottonwood Crossing | Demand charge | \$ | 160757 | 160757 | 0 | Billing Demand x \$11.85 |
| Cottonwood Crossing | Energy charge, On-Peak | \$ | 125183 | 119612 | -5570.66 | On-Peak kWh x \$0.0438 |
| Cottonwood Crossing | Energy charge, Off-Peak | \$ | 66182.3 | 69883.4 | 3701.09 | Off-Peak kWh x \$0.0291 |
| Cottonwood Crossing | Transmission charge | \$ | 42058.9 | 41864.2 | -194.7 | Share of CP Demand x SPP amount |
| Cottonwood Crossing | Prior-period adjustment | \$ | 0 | 0 | 0 | None on October. See sheet "November lines" |
| Cottonwood Crossing | Total due | \$ | 394181 | 392117 | -2064.27 |   |
| Fort Ames | System Peak Hour | CPT | Oct 6, HE 1700 | Oct 7, HE 1800 | Different hour | Hour with the greatest sum of Adjusted Loads, 1.5 |
| Fort Ames | CP Demand | kW | 13637 | 13598 | -39 | Adjusted Load in the System Peak Hour, 1.6. Includes 3,146 kW dispatched |
| Fort Ames | CP Demand, all Participants | kW | 119601 | 116651 | -2950 | Sum of the nine |
| Fort Ames | Highest CP Demand in the look-back | kW | 20173 | 20173 | 0 | August 2026. Eleven months, Nov 2025 to Sep 2026 |
| Fort Ames | Ratchet amount at 60% | kW | 12104 | 12104 | 0 | 3.2(b) |
| Fort Ames | Billing Demand | kW | 13637 | 13598 | -39 | Greater of CP Demand and ratchet amount |
| Fort Ames | On-Peak energy | kWh | 3208118 | 3061142 | -146976 | One meter x24,000 plus Agency-dispatched output. October 12 is on-peak |
| Fort Ames | Off-Peak energy | kWh | 2573532 | 2720508 | 146976 |   |
| Fort Ames | Demand charge | \$ | 161598 | 161136 | -462.15 | Billing Demand x \$11.85 |

… (79 more rows in the original file)

**Sheet: November lines**

| October as issued, and the lines the November invoices should carry |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Issued figures other than Wakeford are reconstructed (see Summary). The correction is the required charge less the issued charge. |   |   |   |   |   |   |   |   |
| City | Demand, issued | Energy, issued | Transmission, issued | Total, issued Nov 6 | Schedule B requires | Billing error, 7.4 | Late meter data, 7.3 | Net on November invoice |
| Burdell | 113013 | 150750 | 33159.2 | 296923 | 296642 | -280.86 | 0 | -280.86 |
| Carden | 119175 | 157498 | 34967.2 | 311640 | 311344 | -296.17 | 0 | -296.17 |
| Cottonwood Crossing | 160757 | 191365 | 42418.2 | 394540 | 394181 | -359.28 | 0 | -359.28 |
| Fort Ames | 161598 | 215405 | 47414.5 | 424418 | 424017 | -401.59 | 0 | -401.59 |
| Halstrom | 260807 | 349037 | 76523.1 | 686366 | 685718 | -648.14 | 0 | -648.14 |
| Lyndale | 78150.8 | 116609 | 22930.2 | 217690 | 217495 | -194.21 | 0 | -194.21 |
| Neosho Bend | 63527.8 | 81813.8 | 17596.6 | 162938 | 188493 | 25554.8 | 0 | 25554.8 |
| Quillan | 93816.4 | 123223 | 27526.6 | 244566 | 244333 | -233.15 | 862.4 | 629.25 |
| Wakeford | 374164 | 493292 | 109783 | 977239 | 976309 | -929.83 | 0 | -929.83 |
| Agency | 1,425,009.90 | 1,878,991.96 | 412319 | 3,716,320.63 | 3,738,532.19 | 22211.6 | 862.4 | 23074 |
| Wording for the lines, each headed "Prior-period adjustment", October 2026 |   |   |   |   |   |   |   |   |
| Neosho Bend | 7.4 | Neosho Bend Main 12.47 (OP-0521). Multiplier 7,200 in place of 6,000 from October 5, 10:15 a.m., WO-26-0317. On-Peak +212,526 kWh, Off-Peak +153,054 kWh, CP Demand +1,013 kW (5,061 to 6,074), Billing Demand +713 kW (5,361 to 6,074). |   |   |   |   |   |   |
| Quillan | 7.3 | Quillan Sub 12.47 (OP-0811). Actual data for October 21, 1:00 p.m. to October 24, 9:00 a.m., received November 9, in place of estimates. On-Peak +16,431 kWh, Off-Peak +4,905 kWh. CP Demand unchanged. |   |   |   |   |   |   |
| All but Neosho Bend | 7.4 | Transmission share. Agency CP Demand 119,601 kW in place of 118,588 kW after the correction at Neosho Bend Main 12.47. Own quantities unchanged. Quillan has this line as well as the one above. |   |   |   |   |   |   |
| No interest runs on either correction (7.4). The October invoices themselves are not withdrawn or reissued (7.2). |   |   |   |   |   |   |   |   |

**Sheet: Effect of each fault**

| What each fault did to October, in dollars |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Findings 8 and 9 are not here: they moved nothing in October. Plus means the city was charged too much. |   |   |   |   |   |   |   |   |
| A. The fault on its own: added to an otherwise correct October. These are the figures in the report. |   |   |   |   |   |   |   |   |
| City | 1 Ratchet, 12 months | 2 Neosho Bend multiplier | 3 Carden South left out | 4 Peak hour without generation | 5 Columbus Day off-peak | 6 Generator clock | 7 Data after the Cut-off | All together (the trial) |
| Burdell | 0 | 280.86 | 0 | -1713.54 | -1484.18 | -1894.08 | 0 | -2929.64 |
| Carden | 0 | 296.17 | -21058.1 | -4784.99 | -1549.38 | -1318.85 | 0 | -27115.2 |
| Cottonwood Crossing | 0 | 359.28 | 0 | -532.88 | -1869.57 | -106.18 | 0 | -2064.27 |
| Fort Ames | 0 | 401.59 | 0 | 200.65 | -2160.55 | 9598.1 | 0 | -1571.64 |
| Halstrom | 0 | 648.14 | 0 | -6356.95 | -3466.4 | -4014.29 | 0 | -9192.93 |
| Lyndale | 41818.7 | 194.21 | 0 | -196.87 | -1148.48 | -1008.67 | 0 | 41110.8 |
| Neosho Bend | 0 | -25554.8 | 0 | -5387.06 | -950.65 | -1201.07 | 0 | -27154.1 |
| Quillan | 0 | 233.15 | 0 | -779.67 | -1241.49 | -1354.3 | 862.4 | -934.99 |
| Wakeford | 0 | 929.83 | 0 | 69.91 | -4921.37 | -4408 | 0 | -3953.19 |
| Agency, net | 41818.7 | -22211.6 | -21058.1 | -19481.4 | -18792.1 | -5707.34 | 862.4 | -33805.1 |
| Ignoring sign | 41818.7 | 28898 | 21058.1 | 20022.5 | 18792.1 | 24903.5 | 862.4 | 116027 |
| From one to the other |   |   |   |   |   |   |   |   |
| Sum of the seven, net | -44569.4 |   |   |   |   |   |   |   |
| Overlap between them | 10764.2 |   | The faults interact. With the peak on the wrong day, for example, the generator clock hardly matters, so the separate figures do not add up to the trial difference. |   |   |   |   |   |
| Trial less required | -33805.1 |   |   |   |   |   |   |   |
| B. The other way round: what the trial total changes by if only this one fault is repaired. |   |   |   |   |   |   |   |   |
| City | 1 Ratchet, 12 months | 2 Neosho Bend multiplier | 3 Carden South left out | 4 Peak hour without generation | 5 Columbus Day off-peak | 6 Generator clock | 7 Data after the Cut-off | All repaired |
| Burdell | 0 | -268.08 | 0 | -173.2 | 1484.18 | 0 | 0 | 2929.64 |
| Carden | 0 | -277.17 | 21058 | 3480.7 | 1549.34 | 0 | 0 | 27115.2 |
| Cottonwood Crossing | 0 | -338.18 | 0 | 443.25 | 1869.57 | 0 | 0 | 2064.27 |
| Fort Ames | 0 | -388.26 | 0 | 9426.54 | 2160.55 | 0 | 0 | 1571.64 |
| Halstrom | 0 | -614.22 | 0 | 2348.46 | 3466.41 | -16.2 | 0 | 9192.93 |
| Lyndale | -42268.9 | -187.23 | 0 | -393.25 | 1148.48 | 0 | 0 | -41110.8 |
| Neosho Bend | 0 | 20816.4 | 0 | 645.59 | 792.21 | 0 | 0 | 27154.1 |
| Quillan | 0 | -223.74 | 0 | -569.32 | 1241.46 | 0 | -862.43 | 934.99 |
| Wakeford | 0 | -898.27 | 0 | -4460.82 | 4921.37 | 0 | 0 | 3953.19 |
| Agency, net | -42268.9 | 17621.2 | 21058 | 10748 | 18633.6 | -16.2 | -862.43 | 33805.1 |
| Ignoring sign | 42268.9 | 24011.5 | 21058 | 21941.1 | 18633.6 | 16.2 | 862.43 | 116027 |

**Sheet: 37 tests**

| Can the 37 tests be relied on? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Yes: 18.  In part: 7.  No: 12.  All were recorded as PASS. "Re-run" is what came back when the test was repeated for this review on Release 1.4 and the October data. |   |   |   |   |   |   |   |
| Test | Area | What it checks | Recorded result | Re-run | Rely on it? | Why | Finding |
| T-01 | Load | Every row of the MV-90 file reaches raw | 38,488 | 38,488 | Yes | Straight count. It matches the file. |   |
| T-02 | Load | Highest revision is the one kept | 2, A | 2, A | In part | It does show that the highest revision wins. But those Quillan rows came on November 9, after the Cut-off, and do not belong in the October invoice (7.1). | 7 |
| T-03 | Load | Interval labels are moved from end to start | 2026-10-01 00:00 / 2026-10-31 23:45 | Same | Yes | Labels do move from end to start. Confirmed against the generator and meter-change times. |   |
| T-04 | Load | Load can be re-run without doubling rows | 35,712 / 35,712 | 35,712 twice | Yes | True for meter data. The generation file is not protected: loaded twice, its output counted twice. | 9 |
| T-05 | Load | Every meter-day in the fact is complete | 0 | 0 | No | It looks only at days that were let in, so it cannot fail. The rule of 96 is also wrong on clock-change days, which have 92 or 100. | 3, 8 |
| T-06 | Load | Gate holds back incomplete meter-days | 1 row: OP-0518, 2026-10-19, 52 intervals | Same 1 row | No | The result was read wrongly. OP-0518 is Carden South, energized at 11:00 that day. Its load counts from that moment (2.2); holding it back leaves it unbilled. | 3 |
| T-07 | Load | No interval arrives for a meter the warehouse does not know | 0 | 0 as written; 1,204 when written correctly | No | The query cannot return anything but 0: the meter master has a row with a blank meter number, and SQL "NOT IN" against a blank is never true. The true answer is 1,204 intervals, all Carden South. | 3 |
| T-08 | Load | No negative interval | 0 | 0 | Yes | Simple and correct. |   |
| T-09 | Load | No estimates left once actuals have arrived | 0 | 0 | No | The expected result is wrong. October as of the Cut-off must contain 272 estimated intervals for Quillan. Zero proves that late data was used. | 7 |
| T-10 | Meter | Loss compensation is applied on low-side meters and only there | H 1.0000 / 1.0000;  L 1.0142 / 1.0142 | Same | Yes | Correct query. The side of each meter was also checked against Interface Notes section 4, and the trial recomputed separately. |   |
| T-11 | Meter | Multiplier on the fact is the multiplier in force | 0 | 0 | No | It compares the multiplier with the override that set it. Against the meter master alone, 2,551 intervals differ, all Neosho Bend. | 2 |
| T-12 | Meter | Neosho Bend October kWh agrees with the Settlements workbook | 2,200,138 | 2,200,138 | No | It tests against the wrong figure. The workbook still had the old multiplier. Release 1.3, which failed this test, was right: 2,565,719 kWh. | 2 |
| T-13 | Meter | Periods in dim\_meter do not overlap | 0 | 0 | Yes | Correct. |   |
| T-14 | Meter | Periods in dim\_meter leave no gap | 0 | 0 | Yes | Correct for the meters listed. It cannot see a meter that is not listed, such as Carden South. |   |
| T-15 | Calendar | Holiday table is complete for 2026 | 11 | 11 | No | It counts federal holidays. Schedule B 4.2 says NERC holidays, of which there are six. | 5 |
| T-16 | Calendar | On-peak hours in September 2026 | 336 | 336 | In part | Right for September, where Labor Day is on both lists. It says nothing about October, where the trial had 336 on-peak hours and there are 352. | 5 |
| T-17 | Calendar | No weekend hour is on-peak | 0 | 0 | Yes | Correct. Also confirmed by the separate recomputation. |   |
| T-18 | Calendar | On-peak window is HE 0700 to HE 2200 | 7 / 22 / 16 | 7 / 22 / 16 | Yes | Correct. |   |
| T-19 | Generation | Only Agency-dispatched output is added | 103,441 | 103,441 | In part | Right runs, right total. A month total cannot show that every hour is one hour out. | 6 |
| T-20 | Generation | Dispatched output reaches Adjusted Load | 349,105 + 33,416 = 382,521 | Same | In part | Output does reach Adjusted Load. A day total hides the one-hour shift. | 6 |
| T-21 | Peak | System Peak Hour is the hour of highest load | 2026-10-07 17:00, 116,650 kW | Same | No | The function is compared with a copy of its own query, and both leave out dispatched generation. On Adjusted Load the peak is October 6, HE 1700, 119,601 kW. | 4 |
| T-22 | Peak | Earlier hour wins a tie | Earlier hour | Earlier hour | Yes | Repeated with two equal hours, on 1.4 and on the corrected code. |   |
| T-23 | Billing | Billing Demand is never below CP Demand | 0 | 0 | Yes | Correct. |   |
| T-24 | Billing | Ratchet is 60% of the highest earlier CP Demand | 13,566 | 13,566 | No | Cottonwood Crossing's highest month is August whether one looks back 11 months or 12. Lyndale shows the fault: 10,124 kW where 5,806 is right. | 1 |
| T-25 | Billing | Demand charge | Agree to the cent | Agrees | Yes | The arithmetic is right. It does not test the kW going in. |   |
| T-26 | Billing | Energy charge | Agree to the cent | Agrees | Yes | The arithmetic is right. It does not test the kWh going in. |   |
| T-27 | Billing | Transmission charges are right in total | 412,318.77 | 412,318.77 | In part | The total is right and always will be, since left-over cents are forced in. All nine shares were wrong. | 2, 4, 6 |
| T-28 | Billing | Left-over cents go to the largest share | One row, WKF, 0.01 | One row, WKF, 0.01 | Yes | Recomputed from the September sheet. Rule 5.3 is met. |   |
| T-29 | Billing | Invoice total is the sum of its charges | 0 | 0 | Yes | Correct. |   |
| T-30 | Billing | A late revision flows through to a month already built | 242,535.75 to 243,398.18 | 242,535.75 to 243,398.18 | No | It passes because the code does what Schedule B forbids. A late revision must not move a month already invoiced (7.2, 7.3). | 7 |
| T-31 | Billing | Building twice gives the same invoice | No difference | No difference | Yes | Correct as long as the data does not change. |   |
| T-32 | Billing | Issue step stamps the month | 9 rows stamped | 9 stamped, then 0 | No | The stamp goes on, but the next nightly run deletes the rows and the stamp with them. October was stamped, the nightly job run, and no stamps were left. | 7 |
| T-33 | Report | Register lists nine Participants | 9 | 9 | Yes | Correct as a count. |   |
| T-34 | Report | Peak hour prints as hour ending | 18 | 18 | Yes | The label is printed correctly. The hour itself is the wrong one (finding 4). |   |
| T-35 | Parallel | September by Participant against the Settlements workbook | All nine agree to the cent | Arithmetic agrees. Not re-run | In part | The September meter data is not in the folder. The sheet's arithmetic is right. But September had no dispatched generation, clock change, new meter, changed multiplier or late data, its one holiday is on both lists, and its ratchet months coincide. It could not have found any of the faults. |   |
| T-36 | Parallel | October total against the Settlements workbook | -0.31% | -0.31% | No | Errors in both directions cancel in one total. City by city, against the invoices as issued, the trial ran from -8.8% (Carden) to +18.8% (Lyndale). | All |
| T-37 | Run | Nightly job finishes inside its window | 6 min 12 s | Runs. Time not comparable | In part | The job finishes. What it does when it runs is the trouble: it rebuilds invoices already issued. | 7 |

**Sheet: Corrected code, run**

| What was run on 03\_schedule\_b\_corrections\_r1.4.sql |   |   |   |   |
|---|---|---|---|---|
| PostgreSQL 16.16, on databases built from the two Release 1.4 scripts and the files supplied. Not run on opdw-test; that is for Stonepost. |   |   |   |   |
| No. | Check | Expected | Result | Outcome |
| 1 | Apply to Release 1.4 on an empty database | Applies without error | Applied | OK |
| 2 | Apply to Release 1.4 already loaded, trial built and nightly job run | Applies without error; same October as above | Applied. The two October registers are identical | OK |
| 3 | Apply a second time | Stops and changes nothing | Stopped: "already been applied" | OK |
| 4 | October 2026, nine invoices, against the separate recomputation | Every determinant and charge equal | Equal. Agency total 3,738,532.19 | OK |
| 5 | Put each of the seven October faults back, one at a time | Same dollars, city by city, as the separate recomputation | Equal to the cent for all seven | OK |
| 6 | Record October as issued from the workbook, then run the nightly job for November 12 | Adjustments as on sheet "November lines" | Same ten lines. Net 23,073.96 | OK |
| 7 | Run the nightly job again | No second set of lines | Same ten lines | OK |
| 8 | Issue October from the warehouse, then run the nightly job with the late Quillan data | October unchanged and still stamped; 862.40 to Quillan for November | As expected | OK |
| 9 | Rebuild, reissue, delete or alter an issued month | Refused | Refused, all four | OK |
| 10 | Reproduce issued October from its archive alone | Same kWh and CP Demand | Same, nine of nine | OK |
| 11 | Issue a month before its Cut-off, or without the SPP amount | Refused, with the reason | Refused, both | OK |
| 12 | Change a figure after the build (SPP amount entered), then issue without rebuilding | Refused until rebuilt | Refused, then accepted after the rebuild | OK |
| 13 | November 1, 2026, the 25-hour day | 100 intervals for each of 13 meters, 25 hours | 1,300 intervals, 25 hours, 1,496,867 kWh | OK |
| 14 | March 14, 2027, the 23-hour day (made-up readings and rates) | 92 intervals loaded, nothing held back | 92 loaded, 23 hours, nothing held back | OK |
| 15 | Meter not in the meter master; meter silent all day | Both listed, issue blocked | Both listed | OK |
| 16 | Month with no rates loaded (January 2027) | Stops or warns. Does not drop load in silence | Stops on load. The nightly job warns and carries on with the prior month | OK |
| 17 | Generation file loaded twice | Counted once: 103,441 kWh | 103,441 kWh | OK |
| 18 | Full cycle with a made-up November: build, adjust, issue, then later data for both months | Each difference charged once, on the next open invoice | As expected | OK |
| 19 | Cut-off and issue dates, September 2026 to January 2027 | Oct 5/7, Nov 4/6, Dec 3/7, Jan 6/8, Feb 3/5 | Same | OK |

## Review\_of\_Release\_1.4\_Schedule\_B.docx

[Open the file](output/Review_of_Release_1.4_Schedule_B.docx) · Word document, 43 KB

To: Teresa Bergstrom, Participants' Billing Representative. From: Data Warehouse Desk, Osage Plains Municipal Power Agency.  
Under Schedule B, 9.2. November 24, 2026.

#### Should you sign on the 25th?

**No.** Release 1.4 does not bill what Schedule B says. All nine trial invoices for October are wrong, by \$116,026.80 if you ignore sign. The overcharges and undercharges cancel down to \$33,805.14, which is why the trial looked close. It would overcharge Lyndale \$41,110.83 and undercharge Neosho Bend and Carden about \$27,100 each. It also rewrites invoices after they have been issued, which Schedule B forbids.

Do not sign with conditions either. The date of acceptance fixes the first month billed the new way (9.3), so a signature before December 1 would put December on the warehouse, repaired or not.

##### What happens to the November and December invoices

**Both come from the Settlements workbook.** November would in any case: under 9.3 a signature on the 25th could not reach back to a month already begun. Mr. Holmes's plan to bill November from the warehouse on December 7 is not open to the Agency.

| **Billing Month** | **Method**                                                 | **Cut-off, 5:00 p.m.** | **Issued by**      |
|-------------------|------------------------------------------------------------|------------------------|--------------------|
| November 2026     | Workbook, with the October corrections below               | Thursday, December 3   | Monday, December 7 |
| December 2026     | Workbook                                                   | Wednesday, January 6   | Friday, January 8  |
| January 2027      | Warehouse, if it is repaired and you accept by December 31 | Wednesday, February 3  | Friday, February 5 |

Stonepost needs five working days for a patch and two for a new trial. From today, with the office closed on the 26th and 27th, that ends on Monday, December 7. If acceptance slips past December 31, the first warehouse month is February.

**The workbook needs attention this week.** Amanda Dunn is on leave from November 30 to January 11, so Mary Collins will run both months, and tomorrow is their last working day together. Please ask Mr. Holmes to see that, before Ms. Dunn leaves:

- Neosho Bend's multiplier is changed to 7,200, and the whole multiplier tab is checked against every work order since March. I had July to November only.

- The October corrections are ready to enter as "Prior-period adjustment" lines. Amounts and wording are in the workbook I am sending you, sheet "November lines".

- The inputs tab shows 25 hours on November 1 and on-peak hours on November 11 and 27. Neither day is a NERC holiday, though the office is closed on the 27th.

- Someone is named to check the inputs tab for both months, and the workbook is not archived on December 31 as planned.

If an invoice still cannot be computed on time, 7.5 allows an estimated one, marked as such.

#### Your two questions

**You paid \$977,238.61 for October. The warehouse says \$972,355.59. Which is right?** Neither. Schedule B gives **\$976,308.78**. You paid \$929.83 too much, and the warehouse is \$3,953.19 too low. Your own kW and kWh on the invoice are right. The error is in your share of transmission: the workbook still had Neosho Bend's old multiplier, so Neosho Bend's demand was 1,013 kW short and the other eight cities carried part of its share.

The October invoices are not reissued (7.2). Under 7.4 the error is put right for every city on the November invoice, without interest. Neosho Bend should hear of its line before the invoice arrives.

| **Correction on November invoice** | **\$**  |                                                   | **\$**         |
|------------------------------------|---------|---------------------------------------------------|----------------|
| Burdell                            | -280.86 | Lyndale                                           | -194.21        |
| Carden                             | -296.17 | Neosho Bend                                       | +25,554.79     |
| Cottonwood Crossing                | -359.28 | Quillan: -233.15, and +862.40 for late meter data | +629.25        |
| Fort Ames                          | -401.59 | **Wakeford**                                      | **-929.83**    |
| Halstrom                           | -648.14 | **Agency, net**                                   | **+23,073.96** |

**Is the 1.0142 correct, or is somebody being favored?** It is correct, and nobody is favored. Burdell, Carden and Quillan are metered on the low-voltage side of Agency transformers, so 2.3 requires the factor to make up for the loss between the meter and the delivery point. Wakeford is metered at 34.5 kV, on the high side, where there is no such loss. Neosho Bend, Cottonwood Crossing and one Halstrom meter are also at 12.47 kV without the factor. That too is right: they own their transformers and take delivery at that voltage.

#### Findings, in order of importance

Dollars are what each fault alone does to an otherwise correct October, for all nine cities together. Plus means overcharged. They do not add up to the trial difference because the faults overlap; the workbook shows this city by city. Findings 7 to 9 moved little or nothing in October, but each would recur. **Finding 7 alone would be reason not to sign.** Line numbers refer to script 02 unless stated.

|     | **Fault**                                      | **Rule**        | **October, net \$** | **Who**                                           |
|-----|------------------------------------------------|-----------------|---------------------|---------------------------------------------------|
| 1   | Ratchet looks back twelve months, not eleven   | 3.2(b)          | +41,818.65          | Lyndale                                           |
| 2   | Neosho Bend held at an old multiplier          | 2.1             | -22,211.56          | Neosho Bend -25,554.79; the other eight +3,343.23 |
| 3   | Carden South left out                          | 2.2             | -21,058.07          | Carden                                            |
| 4   | Peak hour chosen without dispatched generation | 1.5, 2.4        | -19,481.40          | All nine                                          |
| 5   | Columbus Day billed off-peak                   | 4.2             | -18,792.07          | All nine; Wakeford -4,921.37                      |
| 6   | Generator clock read one hour out              | 1.1, 2.4        | -5,707.34           | Fort Ames +9,598.10; the other eight -15,305.44   |
| 7   | Issued invoices rebuilt; late data let in      | 7.1 to 7.3, 8.1 | +862.40             | Quillan                                           |
| 8   | Clock-change days mishandled                   | 1.2, 2.2        | 0.00                | All nine, from November 1                         |
| 9   | Missing data does not stop an invoice          | 2.2, 5.1        | 0.00                | Any                                               |

##### 1. The ratchet looks back one month too far

Billing Demand cannot fall below 60% of the highest CP Demand in the preceding eleven months. The code takes twelve, so Lyndale was held to October 2025, the last month of its packing plant: 10,124 kW instead of the 6,595 kW it used. No other city's highest month was affected.

**Where:** line 214; Design 7. **Change:** look back eleven months.

##### 2. Neosho Bend is billed on equipment that was removed

Work order WO-26-0317 replaced the current transformers on October 5 at 10:15 a.m., which raised the multiplier from 6,000 to 7,200. The shop proved it with a clamp reading: 4,206 kW against 4,212 kW on the meter. Release 1.3 had this right. Because it disagreed with the workbook, Stonepost forced 1.4 back to 6,000. The workbook was the one out of date.

**Where:** script 01, lines 124-126, used at lines 60 and 76; Design 5.3; issue ISS-11. **Change:** remove the override, and allow none in future without a work order number.

##### 3. Carden South is not billed

This Delivery Point was energized on October 19 at 11:00 a.m. (WO-26-0334). Its readings arrived every day, but it was never added to the meter list, and the load drops unknown meters without a word. Adding it is not enough. A second rule throws out any day with fewer than 96 readings, which would still lose its first day (\$1,184.27).

**Where:** script 01, lines 187-201 (meter missing); lines 40-44, 68 and 80-83; Design 5.2, D-11. **Change:** add the meter, load part days, and list every unknown or incomplete meter. The Meter Shop must also send new meters to the warehouse when they are energized, not when the customer account is opened.

##### 4. The System Peak Hour is the wrong hour

Schedule B takes the hour when Adjusted Loads are highest, and they include generation the Agency dispatched. The code looks at metered load alone and picks October 7, hour ending 1800. The right hour is October 6, hour ending 1700, at 119,601 kW, the same hour as on your invoice.

**Where:** lines 131-136; Design 7. **Change:** choose the hour on Adjusted Load.

##### 5. The wrong holiday list

The warehouse uses the eleven federal holidays. Schedule B says NERC holidays, of which there are six. Columbus Day was billed at the off-peak rate. Veterans Day would cost about as much in November, and the same fault returns in January, February and June.

**Where:** script 01, lines 92-114; Design 4.3. **Change:** use the NERC list, including its weekend rule.

##### 6. Generation lands in the wrong hour

The generator log stays on standard time all year (Interface Notes, section 2). The code reads it as local clock time, so in summer every run is counted an hour early. Fort Ames and Halstrom get the wrong output in the peak hour, and the peak hour itself can move.

**Where:** lines 102-108; Design 7. **Change:** convert the log to Central Prevailing Time.

##### 7. Issued invoices do not stay issued

Every night the job deletes and rebuilds last month's invoices from whatever data it now has. I marked October as issued and ran it: the invoices were replaced and the issue dates were gone. No copy of the original is kept, so nothing can be reproduced for seven years (8.1). In the trial this let in Quillan readings that came on November 9, five days after the Cut-off. They belong on November's invoice as an adjustment.

**Where:** lines 183, 259-261 and 269-280; Design 8 and D-16; requirement R-19. **Change:** stop at the Cut-off, lock and archive each issued month, and carry later differences forward under their own heading. Requirement R-19, "always latest data", conflicts with Schedule B and has to be withdrawn.

##### 8. The days the clocks change

On November 1 the hour from 1:00 to 2:00 a.m. happens twice. The code keeps one and discards the other without notice: 46,620 kWh, or \$1,356.64, across the 13 meters. On March 14, 2027 it would reject the whole day for every meter. A Sunday such as November 1 carries about \$43,600 of energy.

**Where:** lines 23-34, 44 and 58; script 01, line 221; Design 4.1, 5.2, 6 and D-04. **Change:** identify each reading by universal time.

##### 9. Nothing stops an incomplete invoice

If the SPP amount has not been entered, transmission is billed at zero. If a meter is silent all day, nobody is told. If the generator file is loaded twice, its output counts twice. From January 1, until the 2027 rates are entered, all load is dropped without a message.

**Where:** lines 68-75, 102-108, 170-173 and 256-262. **Change:** list what is missing, and refuse to issue until it is cleared.

#### Why 37 of 37 tests passed

I can rely on 18 of the 37 tests, on 7 in part, and on 12 not at all. Those 12 compared the code with itself, expected the wrong answer, or could not fail. T-07 was meant to catch unknown meters, but as written it can only return zero; asked properly, it finds 1,204 readings from Carden South. The September comparison was genuine, but September had no dispatched generation, new meter, changed multiplier or clock change. The October comparison allowed 0.50% on one Agency total, so Lyndale at +18.8% and Carden at -8.8% passed unseen.

#### What I examined and found sound

You need not ask about these again unless the code changes: the 1.0142 factor and which meters carry it; every other multiplier; the Exhibit B-1 rates; moving readings from the end to the start of the interval; taking the highest revision; the on-peak hours and weekdays; leaving out the cities' own generator runs; sharing transmission on CP Demand and not on the ratchet; the left-over cent; rounding once, at the end; and the arithmetic of every charge.

#### What to require before you sign

- Stonepost applies the corrected code and reproduces the nine October invoices in my workbook to the cent.

- The warehouse bills November alongside the workbook, and each city agrees to the cent, not within a percentage. November tests the clock change, both calendars and a full month of Carden South.

- The 19 tests I could not fully rely on are rewritten and run again.

- The 2027 rates are entered, and the workbook's invoices for October to December are put on record so that late data can be carried forward.

#### How far this goes

I ran both scripts and got the October trial back to the cent. I then computed October twice, with the corrected code and with a separate program written from Schedule B, and they agree. The corrected code has been run here, not on Stonepost's server. Three things I could not check: the other eight cities' issued invoices, which I reconstructed (they match yours and the Agency total of \$3,716,320.63 exactly); the September meter data; and earlier months' CP Demand, which comes from the workbook. The NERC list was not in the folder. I used the standard six holidays, and your invoice confirms that October 12 was billed on-peak.
