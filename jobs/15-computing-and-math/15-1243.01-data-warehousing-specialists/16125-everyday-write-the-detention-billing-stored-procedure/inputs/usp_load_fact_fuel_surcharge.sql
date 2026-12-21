USE PRT_EDW;
GO
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO
/* ===========================================================================
   Proc:     etl.usp_load_fact_fuel_surcharge
   Purpose:  Rates fuel surcharge per load into dw.fact_fuel_surcharge
             (Tariff 100, item 200).  Contract FSC table if the bill-to has
             one in force on ship date, otherwise the standard table.
   Window:   ship_date, @from_date through @to_date inclusive.
             Both NULL = prior calendar month.
   Rerun:    Safe.  Replaces the window, leaves invoiced lines alone.
   Called:   SQL Agent, EDW_Monthly_Accessorials, step 2

   2023-01-09  J. Diaz    New
   2024-03-18  J. Diaz    Contract tables
   2025-10-02  C. Reyes   Invoiced lines are no longer deleted on a rerun
=========================================================================== */
CREATE OR ALTER PROCEDURE etl.usp_load_fact_fuel_surcharge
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
        THROW 50001, 'usp_load_fact_fuel_surcharge: bad date window.', 1;

    INSERT INTO etl.run_log (proc_name, from_date, to_date, start_dts, run_status)
    VALUES (N'etl.usp_load_fact_fuel_surcharge', @from_date, @to_date, SYSDATETIME(), 'RUNNING');
    SET @run_id = SCOPE_IDENTITY();

    BEGIN TRY
        /* 1. loads in the window and which FSC table each one rates on */
        SELECT  l.load_key,
                l.load_no,
                l.bill_to_customer_key,
                l.ship_date,
                l.billed_miles,
                COALESCE(t.fsc_table_cd, 'STD') AS fsc_table_cd
        INTO    #load
        FROM    dw.fact_load l
        JOIN    dw.dim_customer c
                ON c.customer_key = l.bill_to_customer_key
        LEFT JOIN ref.fsc_customer_terms t
                ON  t.customer_id = c.customer_id
                AND l.ship_date >= t.eff_date
                AND (l.ship_date <= t.exp_date OR t.exp_date IS NULL)
        WHERE   l.ship_date BETWEEN @from_date AND @to_date
        AND     l.load_status <> 'VOID'
        AND     l.move_type = 'ASSET';

        /* 2. rate per mile for the DOE week the load shipped in */
        SELECT  l.load_key,
                l.load_no,
                l.bill_to_customer_key,
                l.ship_date,
                l.billed_miles,
                l.fsc_table_cd,
                r.fsc_per_mile,
                CAST(ROUND(l.billed_miles * r.fsc_per_mile, 2) AS decimal(9,2)) AS fsc_amt
        INTO    #rated
        FROM    #load l
        JOIN    ref.fsc_rate r
                ON  r.fsc_table_cd = l.fsc_table_cd
                AND l.ship_date BETWEEN r.week_start_date AND r.week_end_date;

        /* 3. swap the window */
        BEGIN TRANSACTION;

            DELETE  f
            FROM    dw.fact_fuel_surcharge f
            WHERE   f.ship_date BETWEEN @from_date AND @to_date
            AND     f.invoice_no IS NULL;
            SET @deleted = @@ROWCOUNT;

            INSERT INTO dw.fact_fuel_surcharge
                   (load_key, load_no, customer_key, ship_date, billed_miles,
                    fsc_table_cd, fsc_per_mile, fsc_amt, etl_run_id)
            SELECT  r.load_key, r.load_no, r.bill_to_customer_key, r.ship_date, r.billed_miles,
                    r.fsc_table_cd, r.fsc_per_mile, r.fsc_amt, @run_id
            FROM    #rated r
            WHERE   NOT EXISTS (SELECT 1
                                FROM   dw.fact_fuel_surcharge f
                                WHERE  f.load_key = r.load_key);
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
GRANT EXECUTE ON etl.usp_load_fact_fuel_surcharge TO etl_agent;
GO
