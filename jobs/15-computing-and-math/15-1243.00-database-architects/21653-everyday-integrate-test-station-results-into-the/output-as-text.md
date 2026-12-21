# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LumaTest\_to\_Corvane.sql

[Open the file](output/LumaTest_to_Corvane.sql) · SQL code, 30 KB

```
/* =============================================================================
   LumaTest_to_Corvane.sql
   Final test results, LumaTest -> Corvane.  Corvane 9.4.2, SQL Server 2019.

   Run in CORVANE_TEST, then in CORVANE, unedited, with that database selected.
   Safe to run again: adds only what is missing, keeps all data in usr tables.
   Stays inside Corvane Administrator's Guide chapter 7. Decision numbers (D1 to
   D18) refer to "LumaTest to Corvane: decisions", July 9, 2026.

   Adds    4 UD fields on sn_master, source LUMA
           usr.luma_char_xref       crosswalk: type and wavelength to characteristic
           usr.luma_disp_xref       crosswalk: result and spec check to disposition
           usr.luma_run_log         one row per run
           usr.luma_sent            tests already sent
           usr.luma_exception       exceptions, open and closed
           usr.vq_luma_exceptions   open exceptions, for User Queries
           usr.luma_load            the procedure the Agent job calls

   Agent   EXEC usr.luma_load;
   Range   EXEC usr.luma_load @start_dt = '2026-07-06', @end_dt = '2026-07-10';
           Sessions that ended on those local dates, both included. If @end_dt
           has a time of day, the range stops at that moment instead.

   Needs   Linked server LTSRV (only when the procedure runs, not for this script).
           Restart the Corvane client afterward to see the new fields.

   Calls made where the decisions are silent
    1. Sent tests are remembered in usr.luma_sent, because Corvane purges posted
       interface rows after 30 days.
    2. A test older than one already sent for the same serial is never sent. This
       covers late session closes, reloaded date ranges and tests voided after
       sending.
    3. Open exceptions are retried by test ID, even after the 14 days have passed.
    4. An open exception whose test is voided in LumaTest, or otherwise stops
       counting, closes as WITHDRAWN.
    5. Job text that cannot be read as a work order number is WO_MISMATCH.
    6. A pass on an item with no ud_fiber_ct is INCOMPLETE.
    7. Same serial, same test time: the higher UnitResultID is the later test.
    8. Rows the Import Service sets to E are corrected in Corvane and set back to
       N there (guide 7.4). They are not sent again from here.
   ============================================================================= */
SET NOEXEC OFF;
SET ANSI_NULLS, QUOTED_IDENTIFIER, ANSI_WARNINGS, ANSI_PADDING ON;
SET NOCOUNT ON;
GO

/* Stop here, changing nothing, if this is not a Corvane database. */
IF OBJECT_ID(N'dbo.cv_ud_catalog', N'U') IS NULL
   OR OBJECT_ID(N'dbo.ifc_qc_hdr', N'U') IS NULL
   OR SCHEMA_ID(N'usr') IS NULL
   OR DATABASE_PRINCIPAL_ID(N'cv_integration') IS NULL
   OR DATABASE_PRINCIPAL_ID(N'cv_users') IS NULL
BEGIN
    RAISERROR(N'This is not a Corvane 9.4 database. Nothing was changed. Select CORVANE_TEST or CORVANE and run again.', 16, 1);
    SET NOEXEC ON;
END;
GO

/* ---- 1. Certificate fields on the serial (D14, guide 7.3) ---------------- */

IF NOT EXISTS (SELECT 1 FROM dbo.cv_ud_catalog WHERE entity = N'sn_master' AND column_name = N'ud_lt_test_id')
    EXEC dbo.cv_add_ud_column @entity = N'sn_master', @column_name = N'ud_lt_test_id',
                              @datatype = 'varchar(30)',  @label = 'LumaTest test ID';

IF NOT EXISTS (SELECT 1 FROM dbo.cv_ud_catalog WHERE entity = N'sn_master' AND column_name = N'ud_lt_test_dt')
    EXEC dbo.cv_add_ud_column @entity = N'sn_master', @column_name = N'ud_lt_test_dt',
                              @datatype = 'datetime2(0)', @label = 'Date and time tested';

IF NOT EXISTS (SELECT 1 FROM dbo.cv_ud_catalog WHERE entity = N'sn_master' AND column_name = N'ud_lt_worst_il')
    EXEC dbo.cv_add_ud_column @entity = N'sn_master', @column_name = N'ud_lt_worst_il',
                              @datatype = 'decimal(7,2)', @label = 'Worst insertion loss (dB)';

IF NOT EXISTS (SELECT 1 FROM dbo.cv_ud_catalog WHERE entity = N'sn_master' AND column_name = N'ud_lt_worst_rl')
    EXEC dbo.cv_add_ud_column @entity = N'sn_master', @column_name = N'ud_lt_worst_rl',
                              @datatype = 'decimal(7,2)', @label = 'Worst return loss (dB)';
GO

/* ---- 2. Source code (D2, guide 7.4) -------------------------------------- */

IF NOT EXISTS (SELECT 1 FROM dbo.ifc_source WHERE source_code = 'LUMA')
    EXEC dbo.cv_register_source @source_code = 'LUMA', @descr = 'LumaTest final test results';
GO

/* ---- 3. Crosswalks ------------------------------------------------------- */

/* D10. A type and wavelength with no row here is not sent (1625 nm today). */
IF OBJECT_ID(N'usr.luma_char_xref', N'U') IS NULL
CREATE TABLE usr.luma_char_xref (
    meas_type      char(2)      NOT NULL,          -- IL, RL
    wavelength_nm  smallint     NOT NULL,
    char_code      varchar(8)   NOT NULL,          -- dbo.qc_char
    CONSTRAINT PK_luma_char_xref PRIMARY KEY (meas_type, wavelength_nm)
);
GO
INSERT usr.luma_char_xref (meas_type, wavelength_nm, char_code)
SELECT v.meas_type, v.wavelength_nm, v.char_code
FROM  (VALUES ('IL',  850, 'ILM85'),
              ('IL', 1300, 'ILM13'),
              ('IL', 1310, 'ILS13'),
              ('IL', 1550, 'ILS15'),
              ('RL', 1310, 'RLS13'),
              ('RL', 1550, 'RLS15')) v (meas_type, wavelength_nm, char_code)
WHERE NOT EXISTS (SELECT 1 FROM usr.luma_char_xref x
                  WHERE x.meas_type = v.meas_type AND x.wavelength_nm = v.wavelength_nm);
GO

/* D11. {FailCode} is replaced by the LumaTest fail code: IL, RL or VIS. */
IF OBJECT_ID(N'usr.luma_disp_xref', N'U') IS NULL
CREATE TABLE usr.luma_disp_xref (
    lt_result      char(1)      NOT NULL,          -- P, F
    all_in_spec    char(1)      NOT NULL,          -- Y, N against the active Corvane spec
    disp_code      char(3)      NOT NULL,          -- dbo.qc_disp
    note_text      varchar(60)  NULL,
    CONSTRAINT PK_luma_disp_xref PRIMARY KEY (lt_result, all_in_spec)
);
GO
INSERT usr.luma_disp_xref (lt_result, all_in_spec, disp_code, note_text)
SELECT v.lt_result, v.all_in_spec, v.disp_code, v.note_text
FROM  (VALUES ('F', 'Y', 'REJ', 'LumaTest fail: {FailCode}'),
              ('F', 'N', 'REJ', 'LumaTest fail: {FailCode}'),
              ('P', 'Y', 'ACC', NULL),
              ('P', 'N', 'HLD', 'Passed LumaTest, outside Corvane spec')) v (lt_result, all_in_spec, disp_code, note_text)
WHERE NOT EXISTS (SELECT 1 FROM usr.luma_disp_xref x
                  WHERE x.lt_result = v.lt_result AND x.all_in_spec = v.all_in_spec);
GO

/* ---- 4. Working tables --------------------------------------------------- */

IF OBJECT_ID(N'usr.luma_run_log', N'U') IS NULL
CREATE TABLE usr.luma_run_log (                    -- D17
    run_id            int IDENTITY(1,1) NOT NULL CONSTRAINT PK_luma_run_log PRIMARY KEY,
    start_dt          datetime2(0)   NOT NULL,
    end_dt            datetime2(0)   NULL,         -- null = running, or stopped from outside
    window_from_utc   datetime2(3)   NOT NULL,
    window_to_utc     datetime2(3)   NOT NULL,
    batch_no          int            NULL,         -- null = nothing to send
    inspections_sent  int            NOT NULL CONSTRAINT DF_luma_run_insp DEFAULT 0,
    readings_sent     int            NOT NULL CONSTRAINT DF_luma_run_read DEFAULT 0,
    exceptions_open   int            NULL,         -- all open when the run ended
    error_text        nvarchar(2048) NULL
);
GO
IF OBJECT_ID(N'usr.luma_sent', N'U') IS NULL
CREATE TABLE usr.luma_sent (                       -- D16
    unit_result_id    bigint         NOT NULL CONSTRAINT PK_luma_sent PRIMARY KEY,
    ext_ref           varchar(30)    NOT NULL,
    serial_no         varchar(20)    NOT NULL,
    tested_utc        datetime2(3)   NOT NULL,
    disp_code         char(3)        NOT NULL,
    reading_ct        smallint       NOT NULL,
    batch_no          int            NOT NULL,
    run_id            int            NOT NULL,
    sent_dt           datetime2(0)   NOT NULL,
    INDEX IX_luma_sent_serial (serial_no, tested_utc)
);
GO
IF OBJECT_ID(N'usr.luma_exception', N'U') IS NULL
CREATE TABLE usr.luma_exception (                  -- D12, D13
    unit_result_id    bigint         NOT NULL CONSTRAINT PK_luma_exception PRIMARY KEY,
    serial_text       nvarchar(40)   NOT NULL,     -- as scanned
    job_text          nvarchar(40)   NULL,         -- as typed
    station_name      nvarchar(20)   NOT NULL,
    operator_name     nvarchar(60)   NOT NULL,
    tested_dt         datetime2(0)   NOT NULL,     -- local
    reason            varchar(14)    NOT NULL CONSTRAINT CK_luma_exc_reason CHECK
                      (reason IN ('UNKNOWN_SERIAL','SERIAL_CLOSED','WO_MISMATCH','NO_SPEC','INCOMPLETE')),
    status            char(1)        NOT NULL CONSTRAINT CK_luma_exc_status CHECK (status IN ('O','C')),
    first_seen_dt     datetime2(0)   NOT NULL,
    last_run_id       int            NOT NULL,     -- last run that tried it
    closed_dt         datetime2(0)   NULL,
    close_reason      varchar(10)    NULL CONSTRAINT CK_luma_exc_close CHECK
                      (close_reason IN ('SENT','SUPERSEDED','WITHDRAWN')),
    INDEX IX_luma_exception_status (status)
);
GO

/* ---- 5. View for Quality (D13, guide 7.2) -------------------------------- */

CREATE OR ALTER VIEW usr.vq_luma_exceptions
AS
SELECT serial_text    AS serial_as_scanned,
       job_text       AS job_as_typed,
       station_name   AS station,
       operator_name  AS operator_name,
       tested_dt      AS time_tested,
       reason         AS reason,
       first_seen_dt  AS first_seen
FROM   usr.luma_exception
WHERE  status = 'O';
GO
GRANT SELECT ON usr.vq_luma_exceptions TO cv_users;
GO

/* ---- 6. The procedure the job calls -------------------------------------- */

CREATE OR ALTER PROCEDURE usr.luma_load
    @start_dt datetime2(0) = NULL,       -- local; give both dates or neither
    @end_dt   datetime2(0) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    SET IMPLICIT_TRANSACTIONS OFF;
    SET ANSI_WARNINGS ON;                -- linked server queries require it

    DECLARE @tz       sysname = N'Eastern Standard Time',     -- Windows name; follows daylight saving
            @now      datetime2(0) = SYSDATETIME(),
            @from_utc datetime2(3), @to_utc datetime2(3),
            @run_id   int, @batch_no int, @lock int,
            @insp     int = 0, @readings int = 0, @open int,
            @sql      nvarchar(max), @ids nvarchar(max), @grp int,
            @err      nvarchar(2048);

    IF @@TRANCOUNT > 0
        THROW 50001, N'usr.luma_load must not be called inside a transaction.', 1;
    IF (@start_dt IS NULL AND @end_dt IS NOT NULL) OR (@start_dt IS NOT NULL AND @end_dt IS NULL)
        THROW 50002, N'Give both @start_dt and @end_dt, or neither.', 1;
    IF @start_dt > @end_dt
        THROW 50003, N'@start_dt is after @end_dt.', 1;

    /* D16. Last 14 days, or the range given. */
    IF @start_dt IS NULL
        SELECT @to_utc = SYSUTCDATETIME(), @from_utc = DATEADD(DAY, -14, SYSUTCDATETIME());
    ELSE
    BEGIN
        IF CAST(@end_dt AS time(0)) = '00:00:00' SET @end_dt = DATEADD(DAY, 1, @end_dt);
        SELECT @from_utc = CAST(@start_dt AT TIME ZONE @tz AT TIME ZONE 'UTC' AS datetime2(3)),
               @to_utc   = CAST(@end_dt   AT TIME ZONE @tz AT TIME ZONE 'UTC' AS datetime2(3));
    END;

    INSERT usr.luma_run_log (start_dt, window_from_utc, window_to_utc)
    VALUES (@now, @from_utc, @to_utc);
    SET @run_id = SCOPE_IDENTITY();

    BEGIN TRY
        /* One run at a time. */
        EXEC @lock = sys.sp_getapplock @Resource = N'usr.luma_load', @LockMode = 'Exclusive',
                                       @LockOwner = 'Session', @LockTimeout = 60000;
        IF @lock < 0
            THROW 50004, N'Another run was still in progress after 60 seconds. Nothing was done.', 1;

        /* -- 6a. Copy from LumaTest. No transaction is open here (guide 7.5).
              Dynamic SQL so that this script installs before LTSRV exists and so
              that a linked server error is caught and logged below. --------- */

        CREATE TABLE #unit (
            unit_result_id bigint        NOT NULL PRIMARY KEY,
            session_status tinyint       NOT NULL,
            serial_text    nvarchar(40)  COLLATE DATABASE_DEFAULT NOT NULL,
            job_text       nvarchar(40)  COLLATE DATABASE_DEFAULT NULL,
            station_name   nvarchar(20)  COLLATE DATABASE_DEFAULT NOT NULL,
            operator_name  nvarchar(60)  COLLATE DATABASE_DEFAULT NOT NULL,
            badge_no       nvarchar(10)  COLLATE DATABASE_DEFAULT NULL,
            tested_utc     datetime2(3)  NOT NULL,
            result         char(1)       COLLATE DATABASE_DEFAULT NOT NULL,
            fail_code      nvarchar(5)   COLLATE DATABASE_DEFAULT NULL,
            void_flag      bit           NOT NULL
        );
        CREATE TABLE #meas (
            measurement_id bigint        NOT NULL PRIMARY KEY,
            unit_result_id bigint        NOT NULL,
            end_label      char(1)       COLLATE DATABASE_DEFAULT NOT NULL,
            fiber_no       smallint      NOT NULL,
            wavelength_nm  smallint      NOT NULL,
            meas_type      char(2)       COLLATE DATABASE_DEFAULT NOT NULL,
            value          decimal(7,3)  NOT NULL
        );
        CREATE TABLE #ask (unit_result_id bigint NOT NULL PRIMARY KEY, grp int NOT NULL);

        DECLARE @unit_sql nvarchar(max) = N'
INSERT #unit (unit_result_id, session_status, serial_text, job_text, station_name, operator_name,
              badge_no, tested_utc, result, fail_code, void_flag)
SELECT u.UnitResultID, s.Status,
       u.SerialText    COLLATE DATABASE_DEFAULT,
       s.JobText       COLLATE DATABASE_DEFAULT,
       st.StationName  COLLATE DATABASE_DEFAULT,
       COALESCE(o.FullName, o.LoginName) COLLATE DATABASE_DEFAULT,
       o.BadgeNo       COLLATE DATABASE_DEFAULT,
       u.TestedUtc,
       u.Result        COLLATE DATABASE_DEFAULT,
       u.FailCode      COLLATE DATABASE_DEFAULT,
       u.VoidFlag
FROM   LTSRV.LumaTest.lt.TestSession s
JOIN   LTSRV.LumaTest.lt.UnitResult  u  ON u.SessionID   = s.SessionID
JOIN   LTSRV.LumaTest.lt.Station     st ON st.StationID  = s.StationID
JOIN   LTSRV.LumaTest.lt.Operator    o  ON o.OperatorID  = s.OperatorID
WHERE  ';

        /* D3. Complete sessions that ended in the window. */
        SET @sql = @unit_sql + N's.Status = 1 AND s.EndedUtc >= @f AND s.EndedUtc < @t;';
        EXEC sys.sp_executesql @sql, N'@f datetime2(3), @t datetime2(3)', @f = @from_utc, @t = @to_utc;

        /* D13. Open exceptions are tried on every run, whatever their age.
           IDs go over in lists of 500 so LumaTest does the filtering. */
        INSERT #ask (unit_result_id, grp)
        SELECT e.unit_result_id, (ROW_NUMBER() OVER (ORDER BY e.unit_result_id) - 1) / 500
        FROM   usr.luma_exception e
        WHERE  e.status = 'O'
          AND  NOT EXISTS (SELECT 1 FROM #unit u WHERE u.unit_result_id = e.unit_result_id);

        SET @grp = 0;
        WHILE EXISTS (SELECT 1 FROM #ask WHERE grp = @grp)
        BEGIN
            SELECT @ids = STRING_AGG(CAST(unit_result_id AS nvarchar(max)), N',') FROM #ask WHERE grp = @grp;
            SET @sql = @unit_sql + N'u.UnitResultID IN (' + @ids + N');';
            EXEC sys.sp_executesql @sql;
            SET @grp += 1;
        END;

        /* -- 6b. Tests that count (D4 to D7) -------------------------------- */

        CREATE TABLE #cand (
            unit_result_id bigint       NOT NULL PRIMARY KEY,
            serial_norm    varchar(40)  COLLATE DATABASE_DEFAULT NOT NULL,
            tested_utc     datetime2(3) NOT NULL,
            newest         bit          NOT NULL     -- latest for the serial, sent or not
        );
        INSERT #cand (unit_result_id, serial_norm, tested_utc, newest)
        SELECT u.unit_result_id, n.serial_norm, u.tested_utc,
               CASE WHEN ROW_NUMBER() OVER (PARTITION BY n.serial_norm
                                            ORDER BY u.tested_utc DESC, u.unit_result_id DESC) = 1
                     AND NOT EXISTS (SELECT 1 FROM usr.luma_sent x
                                     WHERE x.serial_no = n.serial_norm
                                       AND (x.tested_utc > u.tested_utc
                                            OR (x.tested_utc = u.tested_utc AND x.unit_result_id > u.unit_result_id)))
                    THEN 1 ELSE 0 END
        FROM   #unit u
        CROSS APPLY (SELECT UPPER(REPLACE(REPLACE(u.serial_text, N' ', N''), N'-', N'')) AS s) c
        CROSS APPLY (SELECT CAST(CASE WHEN c.s LIKE N'SHF%' THEN STUFF(c.s, 1, 1, N'') ELSE c.s END AS varchar(40)) AS serial_norm) n
        WHERE  u.session_status = 1
          AND  u.void_flag = 0
          AND  u.result IN ('P', 'F')
          AND  n.serial_norm NOT LIKE 'GOLD%'
          AND  n.serial_norm NOT LIKE 'ENG%';

        /* -- 6c. Match to Corvane and find exceptions (D8, D9, D12) --------- */

        CREATE TABLE #test (
            unit_result_id bigint       NOT NULL PRIMARY KEY,
            ext_ref        varchar(30)  COLLATE DATABASE_DEFAULT NOT NULL,
            tested_utc     datetime2(3) NOT NULL,
            tested_dt      datetime2(0) NOT NULL,
            result         char(1)      COLLATE DATABASE_DEFAULT NOT NULL,
            fail_code      varchar(5)   COLLATE DATABASE_DEFAULT NULL,
            emp_no         char(5)      COLLATE DATABASE_DEFAULT NOT NULL,
            sn_id          int          NULL,
            serial_no      varchar(20)  COLLATE DATABASE_DEFAULT NULL,
            item_id        int          NULL,
            wo_no          varchar(10)  COLLATE DATABASE_DEFAULT NULL,
            fiber_ct       smallint     NULL,
            reason         varchar(14)  COLLATE DATABASE_DEFAULT NULL
        );
        INSERT #test (unit_result_id, ext_ref, tested_utc, tested_dt, result, fail_code, emp_no,
                      sn_id, serial_no, item_id, wo_no, fiber_ct, reason)
        SELECT u.unit_result_id,
               'LT-' + CAST(u.unit_result_id AS varchar(20)),
               u.tested_utc,
               CAST(u.tested_utc AT TIME ZONE 'UTC' AT TIME ZONE @tz AS datetime2(0)),
               u.result, u.fail_code,
               COALESCE(e.emp_no, '09999'),
               sn.sn_id, sn.serial_no, sn.item_id, w.wo_no, iu.ud_fiber_ct,
               CASE WHEN sn.sn_id IS NULL             THEN 'UNKNOWN_SERIAL'
                    WHEN sn.status IN ('SHP', 'SCR')  THEN 'SERIAL_CLOSED'
                    WHEN j1.s <> N'' AND (LEN(j4.s) NOT BETWEEN 1 AND 8
                         OR N'WO' + RIGHT(N'00000000' + j4.s, 8) <> w.wo_no) THEN 'WO_MISMATCH'
                    WHEN NOT EXISTS (SELECT 1 FROM dbo.qc_spec q
                                     WHERE q.item_id = sn.item_id AND q.status = 'A') THEN 'NO_SPEC'
               END
        FROM   #cand c
        JOIN   #unit u                 ON u.unit_result_id = c.unit_result_id
        LEFT JOIN dbo.sn_master sn     ON sn.serial_no = c.serial_norm
        LEFT JOIN dbo.wo_header w      ON w.wo_id = sn.wo_id
        LEFT JOIN dbo.itm_master_ud iu ON iu.item_id = sn.item_id
        LEFT JOIN dbo.emp_master e     ON LEN(LTRIM(RTRIM(u.badge_no))) BETWEEN 1 AND 5
                                      AND e.emp_no = RIGHT(N'00000' + LTRIM(RTRIM(u.badge_no)), 5)
        /* D8. Job: drop spaces, the split number, WO and leading zeros. */
        CROSS APPLY (SELECT UPPER(REPLACE(ISNULL(u.job_text, N''), N' ', N'')) AS s) j1
        CROSS APPLY (SELECT LEFT(j1.s, CHARINDEX(N'-', j1.s + N'-') - 1) AS s) j2
        CROSS APPLY (SELECT CASE WHEN j2.s LIKE N'WO%' THEN STUFF(j2.s, 1, 2, N'') ELSE j2.s END AS s) j3
        CROSS APPLY (SELECT SUBSTRING(j3.s, PATINDEX(N'%[^0]%', j3.s + N'x'), 40) AS s) j4
        WHERE  c.newest = 1
          AND  NOT EXISTS (SELECT 1 FROM usr.luma_sent x WHERE x.unit_result_id = c.unit_result_id);

        /* -- 6d. Readings, only for tests still in play (D10, D11) ---------- */

        DELETE #ask;
        INSERT #ask (unit_result_id, grp)
        SELECT unit_result_id, (ROW_NUMBER() OVER (ORDER BY unit_result_id) - 1) / 500
        FROM   #test WHERE reason IS NULL;

        SET @grp = 0;
        WHILE EXISTS (SELECT 1 FROM #ask WHERE grp = @grp)
        BEGIN
            SELECT @ids = STRING_AGG(CAST(unit_result_id AS nvarchar(max)), N',') FROM #ask WHERE grp = @grp;
            SET @sql = N'
INSERT #meas (measurement_id, unit_result_id, end_label, fiber_no, wavelength_nm, meas_type, value)
SELECT m.MeasurementID, m.UnitResultID, m.EndLabel COLLATE DATABASE_DEFAULT, m.FiberNo, m.WavelengthNm,
       m.MeasType COLLATE DATABASE_DEFAULT, m.Value
FROM   LTSRV.LumaTest.lt.Measurement m
WHERE  m.UnitResultID IN (' + @ids + N');';
            EXEC sys.sp_executesql @sql;
            SET @grp += 1;
        END;

        CREATE TABLE #read (
            unit_result_id bigint       NOT NULL,
            line_no        smallint     NOT NULL,
            meas_type      char(2)      COLLATE DATABASE_DEFAULT NOT NULL,
            fiber_no       smallint     NOT NULL,
            char_code      varchar(8)   COLLATE DATABASE_DEFAULT NOT NULL,
            position_code  char(3)      COLLATE DATABASE_DEFAULT NOT NULL,
            meas_value     decimal(7,2) NOT NULL,
            uom            varchar(2)   COLLATE DATABASE_DEFAULT NOT NULL,
            in_spec        char(1)      COLLATE DATABASE_DEFAULT NOT NULL,
            PRIMARY KEY (unit_result_id, line_no)
        );
        /* Return loss is stored negative by 3.x stations: ABS makes both alike.
           ROUND on a decimal rounds half up. Equal to the limit is in spec. */
        INSERT #read (unit_result_id, line_no, meas_type, fiber_no, char_code, position_code, meas_value, uom, in_spec)
        SELECT t.unit_result_id,
               ROW_NUMBER() OVER (PARTITION BY t.unit_result_id ORDER BY m.measurement_id),
               m.meas_type, m.fiber_no, x.char_code,
               UPPER(m.end_label) + RIGHT('0' + CAST(m.fiber_no AS varchar(5)), 2),
               v.val, ch.uom,
               CASE WHEN q.limit_type = 'U' AND v.val <= q.limit_value THEN 'Y'
                    WHEN q.limit_type = 'L' AND v.val >= q.limit_value THEN 'Y'
                    ELSE 'N' END
        FROM   #test t
        JOIN   #meas m              ON m.unit_result_id = t.unit_result_id
        JOIN   usr.luma_char_xref x ON x.meas_type = m.meas_type AND x.wavelength_nm = m.wavelength_nm
        JOIN   dbo.qc_spec q        ON q.item_id = t.item_id AND q.char_code = x.char_code AND q.status = 'A'
        JOIN   dbo.qc_char ch       ON ch.char_code = x.char_code
        CROSS APPLY (SELECT CAST(ROUND(CASE WHEN m.meas_type = 'RL' THEN ABS(m.value) ELSE m.value END, 2)
                                 AS decimal(7,2)) AS val) v
        WHERE  t.reason IS NULL;

        /* D12. INCOMPLETE: a pass must have every active characteristic, on every
           fiber, at both ends. */
        UPDATE t
        SET    reason = 'INCOMPLETE'
        FROM   #test t
        CROSS APPLY (SELECT COUNT(*) AS n FROM dbo.qc_spec q WHERE q.item_id = t.item_id AND q.status = 'A') sp
        CROSS APPLY (SELECT COUNT(*) AS n
                     FROM  (SELECT DISTINCT r.char_code, r.position_code
                            FROM   #read r
                            WHERE  r.unit_result_id = t.unit_result_id
                              AND  r.fiber_no BETWEEN 1 AND t.fiber_ct
                              AND  LEFT(r.position_code, 1) IN ('A', 'B')) d) got
        WHERE  t.reason IS NULL
          AND  t.result = 'P'
          AND  (t.fiber_ct IS NULL OR got.n < sp.n * t.fiber_ct * 2);

        /* -- 6e. Disposition and worst values (D11, D14) -------------------- */

        CREATE TABLE #send (
            unit_result_id bigint       NOT NULL PRIMARY KEY,
            disp_code      char(3)      COLLATE DATABASE_DEFAULT NOT NULL,
            note           varchar(80)  COLLATE DATABASE_DEFAULT NULL,
            worst_il       decimal(7,2) NULL,
            worst_rl       decimal(7,2) NULL,
            reading_ct     smallint     NOT NULL
        );
        /* Left join to the crosswalk: a missing row stops the run instead of
           dropping the inspection. */
        INSERT #send (unit_result_id, disp_code, note, worst_il, worst_rl, reading_ct)
        SELECT t.unit_result_id, d.disp_code,
               REPLACE(d.note_text, '{FailCode}', ISNULL(t.fail_code, 'no code')),
               a.worst_il, a.worst_rl, a.reading_ct
        FROM   #test t
        CROSS APPLY (SELECT (SELECT MAX(r.meas_value) FROM #read r WHERE r.unit_result_id = t.unit_result_id AND r.meas_type = 'IL') AS worst_il,
                            (SELECT MIN(r.meas_value) FROM #read r WHERE r.unit_result_id = t.unit_result_id AND r.meas_type = 'RL') AS worst_rl,
                            (SELECT COUNT(*)          FROM #read r WHERE r.unit_result_id = t.unit_result_id) AS reading_ct,
                            CASE WHEN EXISTS (SELECT 1 FROM #read r WHERE r.unit_result_id = t.unit_result_id AND r.in_spec = 'N')
                                 THEN 'N' ELSE 'Y' END AS all_in_spec) a
        LEFT JOIN usr.luma_disp_xref d ON d.lt_result = t.result AND d.all_in_spec = a.all_in_spec
        WHERE  t.reason IS NULL;

        SELECT @insp = COUNT(*), @readings = ISNULL(SUM(reading_ct), 0) FROM #send;

        /* -- 6f. Write. All of it or none of it (D16, guide 7.4) ------------ */

        BEGIN TRANSACTION;

        IF @insp > 0
        BEGIN
            EXEC dbo.cv_next_batch @source_code = 'LUMA', @batch_no = @batch_no OUTPUT;

            INSERT dbo.ifc_qc_hdr (batch_no, source_code, ext_ref, serial_no, wo_no, insp_type, insp_dt,
                                   emp_no, disp_code, note, ifc_status)
            SELECT @batch_no, 'LUMA', t.ext_ref, t.serial_no, t.wo_no, 'FIN', t.tested_dt,
                   t.emp_no, s.disp_code, s.note, 'H'
            FROM   #send s
            JOIN   #test t ON t.unit_result_id = s.unit_result_id
            ORDER BY t.unit_result_id;

            INSERT dbo.ifc_qc_dtl (ifc_id, line_no, char_code, position_code, meas_value, uom, in_spec)
            SELECT h.ifc_id, r.line_no, r.char_code, r.position_code, r.meas_value, r.uom, r.in_spec
            FROM   #send s
            JOIN   #test t          ON t.unit_result_id = s.unit_result_id
            JOIN   #read r          ON r.unit_result_id = s.unit_result_id
            JOIN   dbo.ifc_qc_hdr h ON h.source_code = 'LUMA' AND h.ext_ref = t.ext_ref;

            /* D14. The companion row may or may not exist (guide 7.3). */
            UPDATE ud
            SET    ud_lt_test_id  = t.ext_ref,
                   ud_lt_test_dt  = t.tested_dt,
                   ud_lt_worst_il = s.worst_il,
                   ud_lt_worst_rl = s.worst_rl
            FROM   dbo.sn_master_ud ud
            JOIN   #test t ON t.sn_id = ud.sn_id
            JOIN   #send s ON s.unit_result_id = t.unit_result_id;

            INSERT dbo.sn_master_ud (sn_id, ud_lt_test_id, ud_lt_test_dt, ud_lt_worst_il, ud_lt_worst_rl)
            SELECT t.sn_id, t.ext_ref, t.tested_dt, s.worst_il, s.worst_rl
            FROM   #test t
            JOIN   #send s ON s.unit_result_id = t.unit_result_id
            WHERE  NOT EXISTS (SELECT 1 FROM dbo.sn_master_ud ud WHERE ud.sn_id = t.sn_id);

            INSERT usr.luma_sent (unit_result_id, ext_ref, serial_no, tested_utc, disp_code, reading_ct, batch_no, run_id, sent_dt)
            SELECT t.unit_result_id, t.ext_ref, t.serial_no, t.tested_utc, s.disp_code, s.reading_ct, @batch_no, @run_id, @now
            FROM   #test t
            JOIN   #send s ON s.unit_result_id = t.unit_result_id;
        END;

        /* D13. Exceptions: refresh or reopen, add new, then close. */
        UPDATE e
        SET    serial_text = u.serial_text, job_text = u.job_text, reason = t.reason,
               status = 'O', closed_dt = NULL, close_reason = NULL, last_run_id = @run_id
        FROM   usr.luma_exception e
        JOIN   #test t ON t.unit_result_id = e.unit_result_id
        JOIN   #unit u ON u.unit_result_id = e.unit_result_id
        WHERE  t.reason IS NOT NULL;

        INSERT usr.luma_exception (unit_result_id, serial_text, job_text, station_name, operator_name,
                                   tested_dt, reason, status, first_seen_dt, last_run_id)
        SELECT t.unit_result_id, u.serial_text, u.job_text, u.station_name, u.operator_name,
               t.tested_dt, t.reason, 'O', @now, @run_id
        FROM   #test t
        JOIN   #unit u ON u.unit_result_id = t.unit_result_id
        WHERE  t.reason IS NOT NULL
          AND  NOT EXISTS (SELECT 1 FROM usr.luma_exception e WHERE e.unit_result_id = t.unit_result_id);

        UPDATE e
        SET    status = 'C', closed_dt = @now, last_run_id = @run_id,
               close_reason = CASE WHEN s.unit_result_id IS NOT NULL THEN 'SENT'
                                   WHEN c.unit_result_id IS NOT NULL THEN 'SUPERSEDED'
                                   ELSE 'WITHDRAWN' END
        FROM   usr.luma_exception e
        JOIN   #unit u      ON u.unit_result_id = e.unit_result_id    -- read again from LumaTest in this run
        LEFT JOIN #cand c   ON c.unit_result_id = e.unit_result_id
        LEFT JOIN #send s   ON s.unit_result_id = e.unit_result_id
        WHERE  e.status = 'O'
          AND  (s.unit_result_id IS NOT NULL OR c.unit_result_id IS NULL OR c.newest = 0);

        /* Last step: release the batch in one UPDATE. */
        IF @insp > 0
            UPDATE dbo.ifc_qc_hdr
            SET    ifc_status = 'N'
            WHERE  source_code = 'LUMA' AND batch_no = @batch_no AND ifc_status = 'H';

        SELECT @open = COUNT(*) FROM usr.luma_exception WHERE status = 'O';

        UPDATE usr.luma_run_log
        SET    end_dt = SYSDATETIME(), batch_no = @batch_no, inspections_sent = @insp,
               readings_sent = @readings, exceptions_open = @open
        WHERE  run_id = @run_id;

        COMMIT TRANSACTION;

        EXEC sys.sp_releaseapplock @Resource = N'usr.luma_load', @LockOwner = 'Session';
    END TRY
    BEGIN CATCH
        SET @err = LEFT(CONCAT(N'Error ', ERROR_NUMBER(), N', line ', ERROR_LINE(), N': ', ERROR_MESSAGE()), 2048);

        IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;

        IF @lock >= 0
            EXEC sys.sp_releaseapplock @Resource = N'usr.luma_load', @LockOwner = 'Session';

        SELECT @open = COUNT(*) FROM usr.luma_exception WHERE status = 'O';
        UPDATE usr.luma_run_log
        SET    end_dt = SYSDATETIME(), exceptions_open = @open, error_text = @err
        WHERE  run_id = @run_id;

        THROW;                           -- so the Agent job step fails visibly
    END CATCH;
END;
GO
GRANT EXECUTE ON usr.luma_load TO cv_integration;
GO

PRINT 'LumaTest to Corvane: installed in ' + DB_NAME() + '.';
GO
SET NOEXEC OFF;
GO
```

## LumaTest\_to\_Corvane\_mapping.xlsx

[Open the file](output/LumaTest_to_Corvane_mapping.xlsx) · Excel workbook, 55 KB

**Sheet: Summary**

| LumaTest to Corvane: mapping and expected result |   |   |
|---|---|---|
| July 6 to 10, 2026 extracts (LumaTest pulled July 10, 6:10 p.m.; Corvane 6:15 p.m.), run as one load. |   |   |
| All unit results in the extract |   |   |
| Outcome | Unit results | Decision |
| Skipped: session open | 9 | 3 |
| Skipped: session aborted | 3 | 3 |
| Skipped: voided | 3 | 4 |
| Skipped: abandoned by operator (A) | 2 | 4 |
| Skipped: GOLD reference cords | 14 | 5 |
| Skipped: ENG engineering samples | 2 | 5 |
| Skipped: a later test of the serial counts | 20 | 6 |
| Skipped, total | 53 |   |
| Exception: UNKNOWN\_SERIAL | 2 | 12 |
| Exception: SERIAL\_CLOSED | 3 | 12 |
| Exception: WO\_MISMATCH | 2 | 12 |
| Exception: NO\_SPEC | 6 | 12 |
| Exception: INCOMPLETE | 3 | 12 |
| Exceptions, total | 16 |   |
| Sent: ACC (accepted) | 221 | 11 |
| Sent: HLD (hold) | 5 | 11 |
| Sent: REJ (rejected) | 5 | 11 |
| Inspections sent, total | 231 |   |
| All unit results | 300 |   |
| Rows in the LumaTest extract | 300 |   |
| Readings sent (ifc\_qc\_dtl rows) | 3799 |   |
| The five holds: passed LumaTest, outside the Corvane spec |   |   |
| Reference and serial | Work order | Readings out of spec |
| LT-184438   HF262700232 | WO00048231 | RLS13 B02 53.62 (minimum 55.00) |
| LT-184443   HF262700237 | WO00048231 | ILS13 A01 0.27 (limit 0.20); RLS13 A01 52.10 (minimum 55.00) |
| LT-184471   HF262700214 | WO00048231 | ILS15 A02 0.23 (limit 0.20) |
| LT-184476   HF262700219 | WO00048231 | ILS13 B01 0.25 (limit 0.20); ILS15 B01 0.22 (limit 0.20) |
| LT-184510   HF262700246 | WO00048231 | ILS15 B02 0.21 (limit 0.20) |
| Reproducing this result |   |   |
| Corvane must hold the July 10 data for these serials. A serial shipped since then will come out as SERIAL\_CLOSED, not as shown here. |   |   |
| Make this the first load in that database, before the Agent job is switched on: |   |   |
| EXEC usr.luma\_load @start\_dt = '2026-07-06', @end\_dt = '2026-07-10 18:10'; |   |   |
| The 18:10 is when the extract was pulled. Session 6655 was still open then; without the time its nine units will also load. |   |   |
| Then compare with the Inspections sheet (same columns, same order): |   |   |
| SELECT h.ext\_ref, h.serial\_no, h.wo\_no, h.insp\_dt, h.emp\_no, h.disp\_code, h.note, u.ud\_lt\_worst\_il, u.ud\_lt\_worst\_rl,<br>(SELECT COUNT(\*) FROM dbo.ifc\_qc\_dtl d WHERE d.ifc\_id = h.ifc\_id) AS readings<br>FROM dbo.ifc\_qc\_hdr h LEFT JOIN dbo.sn\_master\_ud u ON u.ud\_lt\_test\_id = h.ext\_ref<br>WHERE … |   |   |
| And with the Exceptions sheet: |   |   |
| SELECT \* FROM usr.vq\_luma\_exceptions ORDER BY time\_tested; |   |   |

**Sheet: Field mapping**

| Field mapping: every column filled in Corvane |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source is a LumaTest column unless marked. Decision numbers are those of July 9, 2026; Guide is chapter 7 of the Corvane guide. |   |   |   |   |   |   |
| Corvane table | Column | Type | Source | Rule | Decision | Example |
| dbo.ifc\_qc\_hdr | ifc\_id | int | (Corvane) | Assigned by Corvane |   |   |
| dbo.ifc\_qc\_hdr | batch\_no | int | (Corvane) | From cv\_next\_batch, only when there is something to send | 16 |   |
| dbo.ifc\_qc\_hdr | source\_code | char(4) | (constant) | LUMA | 2 | LUMA |
| dbo.ifc\_qc\_hdr | ext\_ref | varchar(30) | UnitResult.UnitResultID | LT- followed by the ID | 2 | LT-184308 |
| dbo.ifc\_qc\_hdr | serial\_no | varchar(20) | UnitResult.SerialText | Upper case; drop spaces and hyphens; SHF... loses the S. Must match sn\_master.serial\_no | 7 | SHF262700174 → HF262700174 |
| dbo.ifc\_qc\_hdr | wo\_no | varchar(10) | wo\_header.wo\_no (Corvane) | Work order on the serial. TestSession.JobText is only compared with it: drop WO, leading zeros and anything after a hyphen | 8 | 48219-00 → WO00048219 |
| dbo.ifc\_qc\_hdr | insp\_type | char(3) | (constant) | FIN | 2 | FIN |
| dbo.ifc\_qc\_hdr | insp\_dt | datetime2(0) | UnitResult.TestedUtc | UTC to US Eastern, daylight saving applied, to the second | Guide 7.4 | 11:16:25 UTC → 07:16:25 |
| dbo.ifc\_qc\_hdr | emp\_no | char(5) | Operator.BadgeNo | Zero-filled to five. No badge, or not in emp\_master: 09999 | 9 | 417 → 00417; T14 → 09999 |
| dbo.ifc\_qc\_hdr | disp\_code | char(3) | UnitResult.Result and the readings | Disposition crosswalk | 11 | P, one reading out → HLD |
| dbo.ifc\_qc\_hdr | note | varchar(80) | UnitResult.FailCode | Disposition crosswalk. Empty for ACC | 11 | LumaTest fail: IL |
| dbo.ifc\_qc\_hdr | ifc\_status | char(1) | (constant) | Written as H, set to N in one UPDATE when the whole batch is in | Guide 7.4 | N |
| dbo.ifc\_qc\_hdr | err\_text | varchar(200) | Not filled | Belongs to the Import Service | Guide 7.4 |   |
| dbo.ifc\_qc\_hdr | create\_dt | datetime2(0) | (Corvane) | Column default |   |   |
| dbo.ifc\_qc\_dtl | ifc\_id | int | (Corvane) | ifc\_id of the header |   |   |
| dbo.ifc\_qc\_dtl | line\_no | smallint | Measurement.MeasurementID | 1, 2, 3 ... within the inspection, in MeasurementID order |   | 1 |
| dbo.ifc\_qc\_dtl | char\_code | varchar(8) | Measurement.MeasType, WavelengthNm | Characteristic crosswalk. Not sent unless the item has an active spec for it | 10 | IL 1310 → ILS13 |
| dbo.ifc\_qc\_dtl | position\_code | char(3) | Measurement.EndLabel, FiberNo | End + two-digit fiber |   | A, 1 → A01 |
| dbo.ifc\_qc\_dtl | meas\_value | decimal(7,2) | Measurement.Value | Return loss: absolute value. Then two decimals, half up | 10, 11 | IL 0.097 → 0.10; RL -57.42 → 57.42 |
| dbo.ifc\_qc\_dtl | uom | varchar(2) | qc\_char.uom (Corvane) | Unit of the characteristic | Guide 7.4 | DB |
| dbo.ifc\_qc\_dtl | in\_spec | char(1) | meas\_value against qc\_spec (Corvane) | Active row for item and characteristic. U: Y if value &lt;= limit. L: Y if value &gt;= limit | 11 | 0.21 against U 0.20 → N |
| dbo.sn\_master\_ud | sn\_id | int | sn\_master.sn\_id (Corvane) | Row added only if the serial has none; other UD fields untouched | Guide 7.3 |   |
| dbo.sn\_master\_ud | ud\_lt\_test\_id | varchar(30) | UnitResult.UnitResultID | Same as ext\_ref. Label: LumaTest test ID | 14 | LT-184308 |
| dbo.sn\_master\_ud | ud\_lt\_test\_dt | datetime2(0) | UnitResult.TestedUtc | Same as insp\_dt. Label: Date and time tested | 14 |   |
| dbo.sn\_master\_ud | ud\_lt\_worst\_il | decimal(7,2) | Measurement.Value | Highest insertion loss sent. Empty if none. Label: Worst insertion loss (dB) | 14 | 0.19 |
| dbo.sn\_master\_ud | ud\_lt\_worst\_rl | decimal(7,2) | Measurement.Value | Lowest return loss sent. Empty if none. Label: Worst return loss (dB) | 14 | 53.62 |
| dbo.ifc\_source | source\_code, descr |   | (constant) | LUMA, LumaTest final test results. Through cv\_register\_source | 2 |   |
| dbo.cv\_ud\_catalog | entity, column\_name, datatype, label |   | (constant) | The four UD fields above. Through cv\_add\_ud\_column | 14 |   |
| usr.luma\_exception | unit\_result\_id | bigint | UnitResult.UnitResultID | Key: one row per test | 13 |   |
| usr.luma\_exception | serial\_text | nvarchar(40) | UnitResult.SerialText | As scanned | 13 | HF2627-0321 |
| usr.luma\_exception | job\_text | nvarchar(40) | TestSession.JobText | As typed | 13 | 48247 |
| usr.luma\_exception | station\_name | nvarchar(20) | Station.StationName |   | 13 | TEST-03 |
| usr.luma\_exception | operator\_name | nvarchar(60) | Operator.FullName | Operator.LoginName if there is no full name | 13 | Mason Sanchez (agency) |
| usr.luma\_exception | tested\_dt | datetime2(0) | UnitResult.TestedUtc | Local, as insp\_dt | 13 |   |
| usr.luma\_exception | reason | varchar(14) | Checked against Corvane | First that applies; see Crosswalks | 12 | UNKNOWN\_SERIAL |
| usr.luma\_exception | status | char(1) | (procedure) | O open, C closed. Closed rows are kept | 13 | O |
| usr.luma\_exception | first\_seen\_dt | datetime2(0) | (procedure) | Run that first found it. Never changed | 13 |   |
| usr.luma\_exception | last\_run\_id | int | (procedure) | Last run that tried it | 13 |   |
| usr.luma\_exception | closed\_dt | datetime2(0) | (procedure) | Run that closed it | 13 |   |
| usr.luma\_exception | close\_reason | varchar(10) | (procedure) | SENT, SUPERSEDED (a later test of the serial took its place) or WITHDRAWN (voided in LumaTest) | 13 |   |
| usr.luma\_sent | unit\_result\_id | bigint | UnitResult.UnitResultID | Key: a test here is never sent again | 16 |   |
| usr.luma\_sent | ext\_ref | varchar(30) | UnitResult.UnitResultID | As ifc\_qc\_hdr | 16 |   |
| usr.luma\_sent | serial\_no | varchar(20) | UnitResult.SerialText | As ifc\_qc\_hdr | 16 |   |
| usr.luma\_sent | tested\_utc | datetime2(3) | UnitResult.TestedUtc | UTC, as stored. Stops an older test following a newer one | 6, 16 |   |
| usr.luma\_sent | disp\_code | char(3) | (procedure) | As ifc\_qc\_hdr |   |   |
| usr.luma\_sent | reading\_ct | smallint | (procedure) | Detail lines sent |   |   |
| usr.luma\_sent | batch\_no, run\_id, sent\_dt | int, int, datetime2(0) | (procedure) | Batch, run and time sent | 16 |   |
| usr.luma\_run\_log | run\_id | int | (procedure) | Assigned in order | 17 |   |
| usr.luma\_run\_log | start\_dt, end\_dt | datetime2(0) | (procedure) | Local | 17 |   |
| usr.luma\_run\_log | window\_from\_utc, window\_to\_utc | datetime2(3) | (procedure) | 14 days, or the range given | 16 |   |
| usr.luma\_run\_log | batch\_no | int | (Corvane) | Empty if nothing was sent | 17 |   |
| usr.luma\_run\_log | inspections\_sent | int | (procedure) | Headers sent | 17 | 231 |
| usr.luma\_run\_log | readings\_sent | int | (procedure) | Detail lines sent | 17 | 3799 |
| usr.luma\_run\_log | exceptions\_open | int | (procedure) | All open when the run ended | 17 | 16 |
| usr.luma\_run\_log | error\_text | nvarchar(2048) | (procedure) | Empty if the run succeeded | 17 |   |
| usr.luma\_char\_xref | meas\_type, wavelength\_nm, char\_code | char(2), smallint, varchar(8) | (constant) | Filled by the script; see Crosswalks | 10 |   |
| usr.luma\_disp\_xref | lt\_result, all\_in\_spec, disp\_code, note\_text | char(1), char(1), char(3), varchar(60) | (constant) | Filled by the script; see Crosswalks | 11 |   |

**Sheet: LumaTest columns**

| LumaTest columns: 38 in all, 12 left behind |   |   |   |
|---|---|---|---|
| Sent = reaches an inspection. Exceptions = stored only on the exception list. Used = read to select or join, not stored. Left behind = never read. |   |   |   |
| Table | Column | Status | Where it goes, or why not |
| Station | StationID | Used | Join key only |
| Station | StationName | Exceptions | usr.luma\_exception.station\_name |
| Station | SoftwareVer | Left behind | Not needed: the absolute value gives the same return loss for 3.x and 4.x |
| Station | Location | Left behind | No field for it in Corvane |
| Operator | OperatorID | Used | Join key only |
| Operator | LoginName | Exceptions | Shown only if there is no full name |
| Operator | FullName | Exceptions | usr.luma\_exception.operator\_name |
| Operator | BadgeNo | Sent | ifc\_qc\_hdr.emp\_no |
| TestPlan | PlanID | Left behind | The plan plays no part in the result |
| TestPlan | PlanCode | Left behind | As above |
| TestPlan | Description | Left behind | As above |
| TestPlan | MaxIL | Left behind | Generic limit. Corvane qc\_spec decides (decision 11) |
| TestPlan | MinRL | Left behind | Generic limit. Corvane qc\_spec decides (decision 11) |
| TestSession | SessionID | Used | Join key only |
| TestSession | StationID | Used | Join key only |
| TestSession | OperatorID | Used | Join key only |
| TestSession | PlanID | Left behind | See TestPlan |
| TestSession | JobText | Exceptions | Compared with the work order on the serial; shown as typed on exceptions |
| TestSession | PartText | Left behind | Free text. The item comes from the serial in Corvane |
| TestSession | StartedUtc | Left behind | The unit's own test time is used |
| TestSession | EndedUtc | Used | Selects sessions: last 14 days or date range (decision 16) |
| TestSession | Status | Used | Only 1, complete (decision 3) |
| UnitResult | UnitResultID | Sent | ifc\_qc\_hdr.ext\_ref, sn\_master\_ud.ud\_lt\_test\_id |
| UnitResult | SessionID | Used | Join key only |
| UnitResult | SerialText | Sent | ifc\_qc\_hdr.serial\_no; as scanned on exceptions |
| UnitResult | AttemptNo | Left behind | Restarts on each station, so it cannot show which test is latest |
| UnitResult | TestedUtc | Sent | ifc\_qc\_hdr.insp\_dt, sn\_master\_ud.ud\_lt\_test\_dt; also picks the latest test |
| UnitResult | Result | Sent | ifc\_qc\_hdr.disp\_code through the crosswalk; A is skipped (decision 4) |
| UnitResult | FailCode | Sent | ifc\_qc\_hdr.note |
| UnitResult | VoidFlag | Used | 1 is skipped (decision 4) |
| UnitResult | VoidReason | Left behind | Voided results are not sent |
| Measurement | MeasurementID | Used | Sets the order of line\_no |
| Measurement | UnitResultID | Used | Join key only |
| Measurement | EndLabel | Sent | ifc\_qc\_dtl.position\_code |
| Measurement | FiberNo | Sent | ifc\_qc\_dtl.position\_code |
| Measurement | WavelengthNm | Sent | ifc\_qc\_dtl.char\_code. 1625 nm readings are left behind: no characteristic in Corvane |
| Measurement | MeasType | Sent | ifc\_qc\_dtl.char\_code |
| Measurement | Value | Sent | ifc\_qc\_dtl.meas\_value, in\_spec; worst losses on the serial |

**Sheet: Crosswalks**

| Crosswalks |   |   |   |
|---|---|---|---|
| Characteristic (usr.luma\_char\_xref, decision 10) |   |   |   |
| LumaTest type | Wavelength (nm) | Corvane char\_code | Corvane description |
| IL | 850 | ILM85 | INSERTION LOSS 850 NM MM |
| IL | 1300 | ILM13 | INSERTION LOSS 1300 NM MM |
| IL | 1310 | ILS13 | INSERTION LOSS 1310 NM SM |
| IL | 1550 | ILS15 | INSERTION LOSS 1550 NM SM |
| RL | 1310 | RLS13 | RETURN LOSS 1310 NM SM |
| RL | 1550 | RLS15 | RETURN LOSS 1550 NM SM |
| IL, RL | 1625 | none | Not sent, not judged |
| LENM and PULN have no LumaTest source. If either ever gets an active spec on an item, every pass of that item will be INCOMPLETE under decision 12. No item in the extract has one. |   |   |   |
| Disposition and note (usr.luma\_disp\_xref, decision 11) |   |   |   |
| LumaTest result | Every reading in spec | Corvane disp\_code | Note |
| F | Yes | REJ | LumaTest fail: IL (or RL, or VIS) |
| F | No | REJ | LumaTest fail: IL (or RL, or VIS) |
| P | Yes | ACC |   |
| P | No | HLD | Passed LumaTest, outside Corvane spec |
| A |   | not sent | Abandoned by the operator |
| Operator to employee (a rule, not a table; decision 9) |   |   |   |
| LumaTest operator | Badge | Corvane emp\_no | Corvane name |
| Rosemary Duncan | 417 | 00417 | Duncan, Rosemary |
| Yasmin Rodriguez | 388 | 00388 | Rodriguez, Yasmin |
| Ravi Coleman | 1026 | 01026 | Coleman, Ravi |
| Mason Sanchez (agency) | T14 | 09999 | UNASSIGNED INSPECTOR |
| Shared bench login | (none) | 09999 | UNASSIGNED INSPECTOR |
| Exception reasons, first that applies (decision 12) |   |   |   |
| Order | Reason | When |   |
| 1 | UNKNOWN\_SERIAL | Serial is not in sn\_master |   |
| 2 | SERIAL\_CLOSED | sn\_master.status is SHP or SCR |   |
| 3 | WO\_MISMATCH | Job entered, and not the work order on the serial |   |
| 4 | NO\_SPEC | Item has no qc\_spec row with status A |   |
| 5 | INCOMPLETE | Result P, and not a reading for every active characteristic, on every fiber, at both ends. Also if ud\_fiber\_ct is empty |   |

**Sheet: Inspections**

| Inspections sent: 231 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One line per row in dbo.ifc\_qc\_hdr, in load order. Every row: source LUMA, type FIN, status N (P once Corvane has posted it). Losses in dB. Blank loss = no such reading. |   |   |   |   |   |   |   |   |   |
| Reference | Serial | Work order | Tested (local) | Employee | Disposition | Note on the inspection | Worst insertion loss | Worst return loss | Readings |
| LT-184305 | HF262700102 | WO00048213 | 2026-07-06 07:11 | 00417 | ACC |   | 0.26 | 56.35 | 16 |
| LT-184306 | HF262700103 | WO00048213 | 2026-07-06 07:14 | 00417 | ACC |   | 0.19 | 55.84 | 16 |
| LT-184307 | HF262700104 | WO00048213 | 2026-07-06 07:16 | 00417 | ACC |   | 0.17 | 55.08 | 16 |
| LT-184308 | HF262700174 | WO00048226 | 2026-07-06 07:16 | 00388 | ACC |   | 0.24 | 65.45 | 8 |
| LT-184310 | HF262700175 | WO00048226 | 2026-07-06 07:18 | 00388 | ACC |   | 0.16 | 64.39 | 8 |
| LT-184311 | HF262700176 | WO00048226 | 2026-07-06 07:20 | 00388 | ACC |   | 0.17 | 64.76 | 8 |
| LT-184312 | HF262700106 | WO00048213 | 2026-07-06 07:21 | 00417 | ACC |   | 0.15 | 55.45 | 16 |
| LT-184313 | HF262700177 | WO00048226 | 2026-07-06 07:22 | 00388 | ACC |   | 0.17 | 62.9 | 8 |
| LT-184315 | HF262700178 | WO00048226 | 2026-07-06 07:24 | 00388 | ACC |   | 0.21 | 65.28 | 8 |
| LT-184316 | HF262700150 | WO00048219 | 2026-07-06 07:25 | 01026 | ACC |   | 0.24 | 55.84 | 16 |
| LT-184317 | HF262700179 | WO00048226 | 2026-07-06 07:26 | 00388 | ACC |   | 0.19 | 63.83 | 8 |
| LT-184318 | HF262700108 | WO00048213 | 2026-07-06 07:27 | 00417 | ACC |   | 0.18 | 55.96 | 16 |
| LT-184320 | HF262700151 | WO00048219 | 2026-07-06 07:28 | 01026 | ACC |   | 0.18 | 55.62 | 16 |
| LT-184321 | HF262700109 | WO00048213 | 2026-07-06 07:29 | 00417 | ACC |   | 0.16 | 53.91 | 16 |
| LT-184322 | HF262700181 | WO00048226 | 2026-07-06 07:30 | 00388 | ACC |   | 0.18 | 62.28 | 8 |
| LT-184323 | HF262700152 | WO00048219 | 2026-07-06 07:30 | 01026 | ACC |   | 0.17 | 53.26 | 16 |
| LT-184324 | HF262700110 | WO00048213 | 2026-07-06 07:31 | 00417 | ACC |   | 0.16 | 55.17 | 16 |
| LT-184325 | HF262700182 | WO00048226 | 2026-07-06 07:31 | 00388 | ACC |   | 0.12 | 64.76 | 8 |
| LT-184326 | HF262700153 | WO00048219 | 2026-07-06 07:33 | 01026 | ACC |   | 0.2 | 53.6 | 16 |
| LT-184327 | HF262700183 | WO00048226 | 2026-07-06 07:34 | 00388 | ACC |   | 0.16 | 66.76 | 8 |
| LT-184328 | HF262700111 | WO00048213 | 2026-07-06 07:34 | 00417 | ACC |   | 0.19 | 55.54 | 16 |
| LT-184330 | HF262700184 | WO00048226 | 2026-07-06 07:36 | 00388 | ACC |   | 0.14 | 65.33 | 8 |
| LT-184331 | HF262700112 | WO00048213 | 2026-07-06 07:36 | 00417 | ACC |   | 0.22 | 53.9 | 16 |
| LT-184332 | HF262700185 | WO00048226 | 2026-07-06 07:37 | 00388 | ACC |   | 0.15 | 65.45 | 8 |
| LT-184334 | HF262700155 | WO00048219 | 2026-07-06 07:38 | 01026 | ACC |   | 0.22 | 55.61 | 16 |
| LT-184335 | HF262700186 | WO00048226 | 2026-07-06 07:39 | 00388 | ACC |   | 0.21 | 65.86 | 8 |
| LT-184336 | HF262700187 | WO00048226 | 2026-07-06 07:41 | 00388 | ACC |   | 0.21 | 66.51 | 8 |
| LT-184337 | HF262700114 | WO00048213 | 2026-07-06 07:41 | 00417 | ACC |   | 0.21 | 55.23 | 16 |
| LT-184338 | HF262700156 | WO00048219 | 2026-07-06 07:41 | 01026 | ACC |   | 0.14 | 55.63 | 16 |
| LT-184339 | HF262700157 | WO00048219 | 2026-07-06 07:44 | 01026 | ACC |   | 0.19 | 54.97 | 16 |
| LT-184340 | HF262700158 | WO00048219 | 2026-07-06 07:47 | 01026 | ACC |   | 0.19 | 55.96 | 16 |
| LT-184342 | HF262700160 | WO00048219 | 2026-07-06 07:51 | 01026 | ACC |   | 0.26 | 54.15 | 16 |
| LT-184344 | HF262700161 | WO00048219 | 2026-07-06 07:53 | 01026 | ACC |   | 0.16 | 56.73 | 16 |
| LT-184345 | HF262700189 | WO00048226 | 2026-07-06 07:54 | 00388 | ACC |   | 0.11 | 65.61 | 8 |
| LT-184346 | HF262700115 | WO00048213 | 2026-07-06 07:55 | 00417 | ACC |   | 0.19 | 54.84 | 16 |
| LT-184347 | HF262700190 | WO00048226 | 2026-07-06 07:55 | 00388 | ACC |   | 0.23 | 62.67 | 8 |
| LT-184348 | HF262700116 | WO00048213 | 2026-07-06 07:57 | 00417 | ACC |   | 0.18 | 54.15 | 16 |
| LT-184349 | HF262700191 | WO00048226 | 2026-07-06 07:57 | 00388 | ACC |   | 0.17 | 63.88 | 8 |
| LT-184350 | HF262700192 | WO00048226 | 2026-07-06 07:59 | 00388 | ACC |   | 0.17 | 64.09 | 8 |
| LT-184351 | HF262700193 | WO00048226 | 2026-07-06 08:01 | 00388 | ACC |   | 0.17 | 63.49 | 8 |
| LT-184352 | HF262700117 | WO00048213 | 2026-07-06 08:08 | 00417 | ACC |   | 0.17 | 56.71 | 16 |
| LT-184353 | HF262700118 | WO00048213 | 2026-07-06 08:11 | 00417 | ACC |   | 0.24 | 54.4 | 16 |
| LT-184354 | HF262700119 | WO00048213 | 2026-07-06 08:14 | 00417 | ACC |   | 0.22 | 54.87 | 16 |
| LT-184355 | HF262700120 | WO00048213 | 2026-07-06 08:16 | 00417 | ACC |   | 0.14 | 54.47 | 16 |
| LT-184357 | HF262700122 | WO00048213 | 2026-07-06 08:20 | 00417 | ACC |   | 0.21 | 56.04 | 16 |
| LT-184358 | HF262700123 | WO00048213 | 2026-07-06 08:22 | 00417 | ACC |   | 0.15 | 55.73 | 16 |
| LT-184360 | HF262700125 | WO00048213 | 2026-07-06 08:27 | 00417 | ACC |   | 0.2 | 55.96 | 16 |
| LT-184361 | HF262700105 | WO00048213 | 2026-07-06 13:15 | 00417 | ACC |   | 0.19 | 54.53 | 16 |
| LT-184362 | HF262700113 | WO00048213 | 2026-07-06 13:17 | 00417 | ACC |   | 0.2 | 55.33 | 16 |
| LT-184366 | HF262700126 | WO00048213 | 2026-07-06 16:06 | 09999 | ACC |   | 0.2 | 51.78 | 16 |
| LT-184367 | HF262700127 | WO00048213 | 2026-07-06 16:10 | 09999 | ACC |   | 0.18 | 56.05 | 16 |
| LT-184368 | HF262700128 | WO00048213 | 2026-07-06 16:12 | 09999 | ACC |   | 0.2 | 55.58 | 16 |
| LT-184370 | HF262700130 | WO00048213 | 2026-07-06 16:16 | 09999 | ACC |   | 0.22 | 56.58 | 16 |
| LT-184371 | HF262700131 | WO00048213 | 2026-07-06 16:18 | 09999 | ACC |   | 0.18 | 56.25 | 16 |
| LT-184372 | HF262700132 | WO00048213 | 2026-07-06 16:21 | 09999 | ACC |   | 0.24 | 55.02 | 16 |
| LT-184373 | HF262700133 | WO00048213 | 2026-07-06 16:24 | 09999 | ACC |   | 0.23 | 55.77 | 16 |
| LT-184374 | HF262700134 | WO00048213 | 2026-07-06 16:26 | 09999 | ACC |   | 0.27 | 55.78 | 16 |

… (174 more rows in the original file)

**Sheet: Exceptions**

| Exceptions: 16 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Open exceptions after the load, as in usr.vq\_luma\_exceptions. First seen is the time of the run. Reference, LumaTest result and Detail are added here and are not in the view. |   |   |   |   |   |   |   |   |
| Reference | Serial as scanned | Job as typed | Station | Operator | Time tested (local) | Reason | LumaTest result | Detail |
| LT-184404 | HF262700162 | WO00048213 | TEST-01 | Rosemary Duncan | 2026-07-07 07:38 | WO\_MISMATCH | P | Serial is on WO00048219 |
| LT-184407 | HF262700163 | WO00048213 | TEST-01 | Rosemary Duncan | 2026-07-07 07:41 | WO\_MISMATCH | P | Serial is on WO00048219 |
| LT-184409 | HF262700149 | WO00048213 | TEST-01 | Rosemary Duncan | 2026-07-07 07:44 | SERIAL\_CLOSED | P | Serial is scrapped (SCR) |
| LT-184420 | HF2627-00164 | 48219 | TEST-03 | Mason Sanchez (agency) | 2026-07-07 15:53 | INCOMPLETE | P | 8 of 16 readings; nothing at 1310 nm (tested on the 1550-only plan) |
| LT-184422 | HF2627-00166 | 48219 | TEST-03 | Mason Sanchez (agency) | 2026-07-07 15:56 | INCOMPLETE | P | 8 of 16 readings; nothing at 1310 nm (tested on the 1550-only plan) |
| LT-184423 | HF2627-00167 | 48219 | TEST-03 | Mason Sanchez (agency) | 2026-07-07 15:57 | INCOMPLETE | P | 8 of 16 readings; nothing at 1310 nm (tested on the 1550-only plan) |
| LT-184492 | HF262700296 | 48244 | TEST-01 | Rosemary Duncan | 2026-07-08 10:09 | NO\_SPEC | P | Item 70-4518-01 has no active spec |
| LT-184493 | HF262700297 | 48244 | TEST-01 | Rosemary Duncan | 2026-07-08 10:12 | NO\_SPEC | P | Item 70-4518-01 has no active spec |
| LT-184494 | HF262700298 | 48244 | TEST-01 | Rosemary Duncan | 2026-07-08 10:14 | NO\_SPEC | P | Item 70-4518-01 has no active spec |
| LT-184495 | HF262700299 | 48244 | TEST-01 | Rosemary Duncan | 2026-07-08 10:16 | NO\_SPEC | P | Item 70-4518-01 has no active spec |
| LT-184496 | HF262700300 | 48244 | TEST-01 | Rosemary Duncan | 2026-07-08 10:19 | NO\_SPEC | F | Item 70-4518-01 has no active spec |
| LT-184497 | HF262700301 | 48244 | TEST-01 | Rosemary Duncan | 2026-07-08 10:21 | NO\_SPEC | P | Item 70-4518-01 has no active spec |
| LT-184502 | HF262500319 | 48198 | TEST-01 | Mason Sanchez (agency) | 2026-07-08 15:50 | SERIAL\_CLOSED | P | Serial is shipped (SHP) |
| LT-184503 | HF262500352 | 48198 | TEST-01 | Mason Sanchez (agency) | 2026-07-08 15:53 | SERIAL\_CLOSED | P | Serial is shipped (SHP) |
| LT-184557 | HF262700987 | 48213 | TEST-01 | Rosemary Duncan | 2026-07-09 11:35 | UNKNOWN\_SERIAL | P | HF262700987 is not in Corvane |
| LT-184579 | HF2627-0321 | 48247 | TEST-03 | Mason Sanchez (agency) | 2026-07-09 16:40 | UNKNOWN\_SERIAL | P | HF26270321 is not in Corvane (four digits after the week; a serial has five) |

**Sheet: All results**

| All unit results in the extract: 300 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Every UnitResult row and what becomes of it. The Summary counts are formulas on this sheet. |   |   |   |   |   |   |   |
| UnitResultID | Session | Station | Serial as scanned | Tested (local) | LumaTest result | Outcome | Later test that counts |
| 184302 | 6611 | TEST-01 | GOLD-LC-01 | 2026-07-06 06:53 | P | Skipped: GOLD |   |
| 184303 | 6613 | TEST-02 | GOLD-SC-01 | 2026-07-06 06:53 | P | Skipped: GOLD |   |
| 184304 | 6612 | TEST-03 | GOLD-LC-02 | 2026-07-06 06:53 | P | Skipped: GOLD |   |
| 184305 | 6614 | TEST-01 | HF262700102 | 2026-07-06 07:11 | P | Sent: ACC |   |
| 184306 | 6614 | TEST-01 | HF262700103 | 2026-07-06 07:14 | P | Sent: ACC |   |
| 184307 | 6614 | TEST-01 | HF262700104 | 2026-07-06 07:16 | P | Sent: ACC |   |
| 184308 | 6615 | TEST-02 | SHF262700174 | 2026-07-06 07:16 | P | Sent: ACC |   |
| 184309 | 6614 | TEST-01 | HF262700105 | 2026-07-06 07:18 | F | Skipped: later test counts | LT-184361 |
| 184310 | 6615 | TEST-02 | SHF262700175 | 2026-07-06 07:18 | P | Sent: ACC |   |
| 184311 | 6615 | TEST-02 | SHF262700176 | 2026-07-06 07:20 | P | Sent: ACC |   |
| 184312 | 6614 | TEST-01 | HF262700106 | 2026-07-06 07:21 | P | Sent: ACC |   |
| 184313 | 6615 | TEST-02 | SHF262700177 | 2026-07-06 07:22 | P | Sent: ACC |   |
| 184314 | 6614 | TEST-01 | HF262700107 | 2026-07-06 07:24 | P | Skipped: later test counts | LT-184558 |
| 184315 | 6615 | TEST-02 | SHF262700178 | 2026-07-06 07:24 | P | Sent: ACC |   |
| 184316 | 6616 | TEST-03 | HF2627-00150 | 2026-07-06 07:25 | P | Sent: ACC |   |
| 184317 | 6615 | TEST-02 | SHF262700179 | 2026-07-06 07:26 | P | Sent: ACC |   |
| 184318 | 6614 | TEST-01 | HF262700108 | 2026-07-06 07:27 | P | Sent: ACC |   |
| 184319 | 6615 | TEST-02 | SHF262700180 | 2026-07-06 07:28 | F | Skipped: later test counts | LT-184388 |
| 184320 | 6616 | TEST-03 | HF2627-00151 | 2026-07-06 07:28 | P | Sent: ACC |   |
| 184321 | 6614 | TEST-01 | HF262700109 | 2026-07-06 07:29 | P | Sent: ACC |   |
| 184322 | 6615 | TEST-02 | SHF262700181 | 2026-07-06 07:30 | P | Sent: ACC |   |
| 184323 | 6616 | TEST-03 | HF2627-00152 | 2026-07-06 07:30 | P | Sent: ACC |   |
| 184324 | 6614 | TEST-01 | HF262700110 | 2026-07-06 07:31 | P | Sent: ACC |   |
| 184325 | 6615 | TEST-02 | SHF262700182 | 2026-07-06 07:31 | P | Sent: ACC |   |
| 184326 | 6616 | TEST-03 | HF2627-00153 | 2026-07-06 07:33 | P | Sent: ACC |   |
| 184327 | 6615 | TEST-02 | SHF262700183 | 2026-07-06 07:34 | P | Sent: ACC |   |
| 184328 | 6614 | TEST-01 | HF262700111 | 2026-07-06 07:34 | P | Sent: ACC |   |
| 184329 | 6616 | TEST-03 | HF2627-00154 | 2026-07-06 07:35 | F | Skipped: later test counts | LT-184488 |
| 184330 | 6615 | TEST-02 | SHF262700184 | 2026-07-06 07:36 | P | Sent: ACC |   |
| 184331 | 6614 | TEST-01 | HF262700112 | 2026-07-06 07:36 | P | Sent: ACC |   |
| 184332 | 6615 | TEST-02 | SHF262700185 | 2026-07-06 07:37 | P | Sent: ACC |   |
| 184333 | 6614 | TEST-01 | HF262700113 | 2026-07-06 07:38 | F | Skipped: later test counts | LT-184362 |
| 184334 | 6616 | TEST-03 | HF2627-00155 | 2026-07-06 07:38 | P | Sent: ACC |   |
| 184335 | 6615 | TEST-02 | SHF262700186 | 2026-07-06 07:39 | P | Sent: ACC |   |
| 184336 | 6615 | TEST-02 | SHF262700187 | 2026-07-06 07:41 | P | Sent: ACC |   |
| 184337 | 6614 | TEST-01 | HF262700114 | 2026-07-06 07:41 | P | Sent: ACC |   |
| 184338 | 6616 | TEST-03 | HF2627-00156 | 2026-07-06 07:41 | P | Sent: ACC |   |
| 184339 | 6616 | TEST-03 | HF2627-00157 | 2026-07-06 07:44 | P | Sent: ACC |   |
| 184340 | 6616 | TEST-03 | HF2627-00158 | 2026-07-06 07:47 | P | Sent: ACC |   |
| 184341 | 6616 | TEST-03 | HF2627-00159 | 2026-07-06 07:49 | F | Skipped: later test counts | LT-184489 |
| 184342 | 6616 | TEST-03 | HF2627-00160 | 2026-07-06 07:51 | P | Sent: ACC |   |
| 184343 | 6615 | TEST-02 | SHF262700188 | 2026-07-06 07:52 | F | Skipped: later test counts | LT-184436 |
| 184344 | 6616 | TEST-03 | HF2627-00161 | 2026-07-06 07:53 | P | Sent: ACC |   |
| 184345 | 6615 | TEST-02 | SHF262700189 | 2026-07-06 07:54 | P | Sent: ACC |   |
| 184346 | 6614 | TEST-01 | HF262700115 | 2026-07-06 07:55 | P | Sent: ACC |   |
| 184347 | 6615 | TEST-02 | SHF262700190 | 2026-07-06 07:55 | P | Sent: ACC |   |
| 184348 | 6614 | TEST-01 | HF262700116 | 2026-07-06 07:57 | P | Sent: ACC |   |
| 184349 | 6615 | TEST-02 | SHF262700191 | 2026-07-06 07:57 | P | Sent: ACC |   |
| 184350 | 6615 | TEST-02 | SHF262700192 | 2026-07-06 07:59 | P | Sent: ACC |   |
| 184351 | 6615 | TEST-02 | SHF262700193 | 2026-07-06 08:01 | P | Sent: ACC |   |
| 184352 | 6614 | TEST-01 | HF262700117 | 2026-07-06 08:08 | P | Sent: ACC |   |
| 184353 | 6614 | TEST-01 | HF262700118 | 2026-07-06 08:11 | P | Sent: ACC |   |
| 184354 | 6614 | TEST-01 | HF262700119 | 2026-07-06 08:14 | P | Sent: ACC |   |
| 184355 | 6614 | TEST-01 | HF262700120 | 2026-07-06 08:16 | P | Sent: ACC |   |
| 184356 | 6614 | TEST-01 | HF262700121 | 2026-07-06 08:17 | F | Skipped: later test counts | LT-184385 |
| 184357 | 6614 | TEST-01 | HF262700122 | 2026-07-06 08:20 | P | Sent: ACC |   |
| 184358 | 6614 | TEST-01 | HF262700123 | 2026-07-06 08:22 | P | Sent: ACC |   |

… (243 more rows in the original file)
