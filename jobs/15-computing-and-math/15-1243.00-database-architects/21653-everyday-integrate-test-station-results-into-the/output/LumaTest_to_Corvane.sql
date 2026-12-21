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
