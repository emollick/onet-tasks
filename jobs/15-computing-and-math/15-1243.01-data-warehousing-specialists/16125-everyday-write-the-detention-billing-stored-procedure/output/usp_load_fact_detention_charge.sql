USE PRT_EDW;
GO
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO
/* ===========================================================================
   Proc:     etl.usp_load_fact_detention_charge
   Purpose:  Rates detention per stop into dw.fact_detention_charge
             (Tariff 100-H, item 310).  Rules: Billing's "Detention Billing
             Rules", approved 2026-06-24.
             Rates, free time, increment, cap, grace and notice all come from
             ref.detention_customer_terms and ref.detention_standard.  A
             contract change is a new row there, not a change here.
   Window:   stop_date, @from_date through @to_date inclusive.
             Both NULL = prior calendar month.
             Rules start with stops dated 2026-07-01.  Do not run it earlier.
   Rerun:    Safe.  Replaces the window, leaves invoiced lines alone.
   Called:   SQL Agent, EDW_Monthly_Accessorials (step to be added)

   Lines:    One per live stop on our own trucks that ran at least one full
             increment past free time, plus every one with bad times.
             Stops that never got that far get no line.

   2026-08     ________    New
=========================================================================== */
CREATE OR ALTER PROCEDURE etl.usp_load_fact_detention_charge
    @from_date  date = NULL,
    @to_date    date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @run_id int,
            @deleted int = 0,
            @inserted int = 0;

    IF @from_date IS NULL AND @to_date IS NULL
    BEGIN
        SET @to_date   = EOMONTH(GETDATE(), -1);
        SET @from_date = DATEADD(DAY, 1, EOMONTH(@to_date, -1));
    END;

    IF @from_date IS NULL OR @to_date IS NULL OR @from_date > @to_date
        THROW 50001, 'usp_load_fact_detention_charge: bad date window.', 1;

    INSERT INTO etl.run_log (proc_name, from_date, to_date, start_dts, run_status)
    VALUES (N'etl.usp_load_fact_detention_charge', @from_date, @to_date, SYSDATETIME(), 'RUNNING');
    SET @run_id = SCOPE_IDENTITY();

    BEGIN TRY
        /* 1. stops in the window and the one contract row each rates on:
              the bill-to's own, else its parent's, else none (standard) */
        SELECT  s.stop_key,
                s.load_key,
                l.load_no,
                s.stop_seq,
                s.stop_type,
                l.bill_to_customer_key,
                l.equip_type,
                s.stop_date,
                s.appt_type,
                s.appt_open_ts,
                s.appt_close_ts,
                COALESCE(s.arrive_macro_ts, s.arrive_geo_ts) AS in_ts,
                COALESCE(s.depart_macro_ts, s.depart_geo_ts) AS out_ts,
                s.det_notice_ts,
                s.layover_flag,
                CASE WHEN tb.terms_id IS NOT NULL THEN 'BILLTO'
                     WHEN tp.terms_id IS NOT NULL THEN 'PARENT'
                     ELSE 'STANDARD' END AS terms_source,
                COALESCE(tb.terms_id, tp.terms_id) AS terms_id
        INTO    #stop
        FROM    dw.fact_stop s
        JOIN    dw.fact_load l
                ON l.load_key = s.load_key
        JOIN    dw.dim_customer c
                ON c.customer_key = l.bill_to_customer_key
        LEFT JOIN ref.detention_customer_terms tb
                ON  tb.customer_id = c.customer_id
                AND s.stop_date >= tb.eff_date
                AND (s.stop_date <= tb.exp_date OR tb.exp_date IS NULL)
        LEFT JOIN ref.detention_customer_terms tp
                ON  tp.customer_id = c.parent_customer_id
                AND s.stop_date >= tp.eff_date
                AND (s.stop_date <= tp.exp_date OR tp.exp_date IS NULL)
        WHERE   s.stop_date BETWEEN @from_date AND @to_date
        AND     s.handling_cd = 'LIVE'
        AND     l.load_status <> 'VOID'
        AND     l.move_type = 'ASSET';

        /* a gap in the standard table would otherwise drop stops silently */
        IF EXISTS (SELECT 1
                   FROM   #stop s
                   WHERE  NOT EXISTS (SELECT 1
                                      FROM   ref.detention_standard d
                                      WHERE  s.stop_date >= d.eff_date
                                      AND    (s.stop_date <= d.exp_date OR d.exp_date IS NULL)))
            THROW 50002, 'usp_load_fact_detention_charge: no standard terms in force for part of the window.', 1;

        /* 2. terms for each stop, blanks on the contract row filled from the
              standard row, and the clock.  In time missing = no clock start. */
        SELECT  s.stop_key,
                s.load_key,
                s.load_no,
                s.stop_seq,
                s.stop_type,
                s.bill_to_customer_key,
                s.stop_date,
                s.appt_type,
                s.appt_close_ts,
                s.in_ts,
                s.det_notice_ts,
                s.layover_flag,
                s.terms_source,
                s.terms_id,
                CASE WHEN s.appt_open_ts > s.in_ts THEN s.appt_open_ts
                     ELSE s.in_ts END AS clock_start_ts,
                s.out_ts AS clock_stop_ts,
                CASE WHEN s.in_ts IS NULL OR s.out_ts IS NULL OR s.out_ts < s.in_ts
                     THEN 1 ELSE 0 END AS bad_times,
                CASE WHEN s.stop_type = 'PU' THEN COALESCE(t.free_min_pu, d.free_min_pu)
                     ELSE COALESCE(t.free_min_dl, d.free_min_dl) END AS free_min,
                CASE WHEN s.equip_type = 'R' THEN COALESCE(t.rate_hr_reefer, d.rate_hr_reefer)
                     ELSE COALESCE(t.rate_hr_dry, d.rate_hr_dry) END AS rate_hr,
                COALESCE(t.increment_min, d.increment_min) AS increment_min,
                CAST(COALESCE(t.max_hours, d.max_hours) * 60 AS int) AS max_min,
                COALESCE(t.late_grace_min, d.late_grace_min) AS late_grace_min,
                COALESCE(t.notice_req, d.notice_req) AS notice_req
        INTO    #terms
        FROM    #stop s
        JOIN    ref.detention_standard d
                ON  s.stop_date >= d.eff_date
                AND (s.stop_date <= d.exp_date OR d.exp_date IS NULL)
        LEFT JOIN ref.detention_customer_terms t
                ON t.terms_id = s.terms_id;

        /* 3. minutes, amount and status.  Completed increments only (integer
              division), then the cap.  The reason CASE is in the order of the
              table in the rules: first one that fits wins. */
        SELECT  t.stop_key,
                t.load_key,
                t.load_no,
                t.stop_seq,
                t.stop_type,
                t.bill_to_customer_key,
                t.stop_date,
                t.terms_source,
                t.terms_id,
                t.clock_start_ts,
                t.clock_stop_ts,
                k.clock_min,
                t.free_min,
                b.billable_min,
                t.rate_hr,
                CAST(ROUND(COALESCE(b.billable_min, 0) * t.rate_hr / 60.0, 2) AS decimal(9,2)) AS calc_amt,
                CASE WHEN t.bad_times = 1
                          THEN 'BAD_TIMES'
                     WHEN t.layover_flag = 'Y'
                          THEN 'LAYOVER'
                     WHEN t.appt_type = 'APPT'
                          AND t.in_ts > DATEADD(MINUTE, t.late_grace_min, t.appt_close_ts)
                          THEN 'LATE'
                     WHEN t.notice_req = 'Y'
                          AND (t.det_notice_ts IS NULL
                               OR t.det_notice_ts > DATEADD(MINUTE, t.free_min, t.clock_start_ts))
                          THEN 'NO_NOTICE'
                     ELSE 'OK' END AS reason_cd
        INTO    #rated
        FROM    #terms t
        CROSS APPLY (SELECT CASE WHEN t.bad_times = 0
                                 THEN DATEDIFF(MINUTE, t.clock_start_ts, t.clock_stop_ts)
                            END AS clock_min) k
        CROSS APPLY (SELECT (k.clock_min - t.free_min) / t.increment_min * t.increment_min AS inc_min) i
        CROSS APPLY (SELECT CASE WHEN i.inc_min > t.max_min THEN t.max_min
                                 ELSE i.inc_min END AS billable_min) b
        WHERE   t.bad_times = 1
        OR      k.clock_min - t.free_min >= t.increment_min;

        /* 4. swap the window */
        BEGIN TRANSACTION;

            DELETE  f
            FROM    dw.fact_detention_charge f
            WHERE   f.stop_date BETWEEN @from_date AND @to_date
            AND     f.invoice_no IS NULL;
            SET @deleted = @@ROWCOUNT;

            INSERT INTO dw.fact_detention_charge
                   (stop_key, load_key, load_no, stop_seq, stop_type, customer_key, stop_date,
                    terms_source, terms_id, clock_start_ts, clock_stop_ts, clock_min,
                    free_min, billable_min, rate_hr, calc_amt, bill_amt,
                    status_cd, reason_cd, etl_run_id)
            SELECT  r.stop_key, r.load_key, r.load_no, r.stop_seq, r.stop_type, r.bill_to_customer_key, r.stop_date,
                    r.terms_source, r.terms_id, r.clock_start_ts, r.clock_stop_ts, r.clock_min,
                    r.free_min, r.billable_min, r.rate_hr, r.calc_amt,
                    CASE WHEN r.reason_cd = 'OK' THEN r.calc_amt ELSE 0 END,
                    CASE WHEN r.reason_cd = 'OK' THEN 'BILL'
                         WHEN r.reason_cd IN ('LAYOVER', 'LATE') THEN 'WAIVE'
                         ELSE 'HOLD' END,
                    r.reason_cd, @run_id
            FROM    #rated r
            WHERE   NOT EXISTS (SELECT 1
                                FROM   dw.fact_detention_charge f
                                WHERE  f.stop_key = r.stop_key);
            SET @inserted = @@ROWCOUNT;

        COMMIT TRANSACTION;

        UPDATE  etl.run_log
        SET     end_dts = SYSDATETIME(),
                rows_deleted = @deleted,
                rows_inserted = @inserted,
                run_status = 'OK'
        WHERE   etl_run_id = @run_id;
    END TRY
    BEGIN CATCH
        IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;

        UPDATE  etl.run_log
        SET     end_dts = SYSDATETIME(),
                run_status = 'FAILED',
                error_msg = ERROR_MESSAGE()
        WHERE   etl_run_id = @run_id;

        THROW;
    END CATCH;
END;
GO
GRANT EXECUTE ON etl.usp_load_fact_detention_charge TO etl_agent;
GO
