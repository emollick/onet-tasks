/* =====================================================================================
   bridge.sql    RegiLink to TapLedger meter reading bridge        PCB-SQL01\SQLEXPRESS

   BEFORE YOU RUN IT: set the database name on the :setvar line just below. Nothing else.
       TAPLEDGER_TEST   for the test copy
       TAPLEDGER        for live

   RUN IT ON THE SERVER, as a sysadmin (ksims), in an ordinary command window:
       sqlcmd -S .\SQLEXPRESS -E -I -W -i bridge.sql

   WHAT IT DOES
     1. Makes a database of its own, BRIDGE_TAPLEDGER_TEST or BRIDGE_TAPLEDGER.
     2. Gives PCB\svc_bridge read access to RL_EXCHANGE and TapLedger, and insert on
        XREAD_HDR and XREAD_IN. It puts no object in either database.
     3. Loads the February 2026 change-outs and hand readings for CBWA.
     4. On live only, adds the 04:45 task to Task Scheduler. Windows asks for the
        PCB\svc_bridge password at that point.
     5. Runs the first night of work under the PCB\svc_bridge login, the one the
        scheduled task uses, and prints the result.

   It can be run again at any time. Readings and batches already held are kept.
   Run it again after a TapLedger release or a RegiLink agent update, because both can
   drop the svc_bridge permissions.
   ===================================================================================== */
:setvar TapLedgerDb "TAPLEDGER_TEST"

:on error exit
SET NOCOUNT ON;
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

/* ---------------------------------------------------------------- 1. checks, database */
USE master;
GO
IF DB_ID(N'$(TapLedgerDb)') IS NULL
    THROW 50001, 'The TapLedger database named at the top of this script is not on this server.', 1;
IF DB_ID(N'RL_EXCHANGE') IS NULL
    THROW 50002, 'RL_EXCHANGE is not on this server.', 1;
IF SUSER_ID(N'PCB\svc_bridge') IS NULL
    THROW 50003, 'There is no SQL login for PCB\svc_bridge.', 1;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
    THROW 50004, 'Run this script as a sysadmin.', 1;
GO
IF DB_ID(N'BRIDGE_$(TapLedgerDb)') IS NULL
    CREATE DATABASE [BRIDGE_$(TapLedgerDb)] COLLATE Latin1_General_BIN;
GO
ALTER DATABASE [BRIDGE_$(TapLedgerDb)] SET RECOVERY SIMPLE;
ALTER DATABASE [BRIDGE_$(TapLedgerDb)] SET AUTO_CLOSE OFF;
GO
USE [BRIDGE_$(TapLedgerDb)];
GO

/* ---------------------------------------------------------------- 2. tables */
-- One row per association. Another association is one more row here; nothing is rebuilt.
IF OBJECT_ID(N'dbo.CLIENT', N'U') IS NULL
CREATE TABLE dbo.CLIENT (
    CLIENT_CD         char(4)      NOT NULL CONSTRAINT PK_CLIENT PRIMARY KEY,
    CLIENT_NAME       varchar(60)  NOT NULL,
    CYCLE_DAY         tinyint      NOT NULL,   -- period closes at midnight at the end of this day
    SEND_DAYS_AFTER   tinyint      NOT NULL,   -- batch goes this many days after the close day
    MAX_AGE_DAYS      tinyint      NOT NULL,   -- rule C-2: oldest radio reading that may be billed
    HAND_DAYS         tinyint      NOT NULL,   -- rule C-3: hand reading, days either side
    MAX_EST_RUN       tinyint      NOT NULL,   -- rule C-5(b): estimates allowed in a row
    HIGH_USE_FACTOR   decimal(4,1) NOT NULL,   -- rule C-6(b): times the 12-month average
    MIN_ACTUAL_PCT    tinyint      NOT NULL,   -- batch is not sent below this share of actual readings
    FIRST_CYCLE       char(7)      NOT NULL,   -- first period the bridge bills
    ACTIVE            bit          NOT NULL
);

-- Gallons per register count, by the meter size held in TapLedger. The RegiLink model
-- code is not used for this: six CBWA meters have the wrong one.
IF OBJECT_ID(N'dbo.METER_SIZE', N'U') IS NULL
CREATE TABLE dbo.METER_SIZE (
    SIZE_CD           varchar(4)   NOT NULL CONSTRAINT PK_METER_SIZE PRIMARY KEY,
    MODEL_CD          varchar(8)   NOT NULL,
    GAL_PER_COUNT     decimal(5,1) NOT NULL,
    MULT              int          NOT NULL    -- MTR.MULT TapLedger should hold for it
);

IF OBJECT_ID(N'dbo.RADIO', N'U') IS NULL
CREATE TABLE dbo.RADIO (
    RADIO_KEY         int IDENTITY NOT NULL CONSTRAINT PK_RADIO PRIMARY KEY,
    ENDPOINT_ID       varchar(10)  NOT NULL CONSTRAINT UQ_RADIO UNIQUE
);

-- Our copy of RL_ENDPOINT, kept for good. FIX_SERIAL is a correction made here after a
-- field check; it wins over METER_SERIAL.
IF OBJECT_ID(N'dbo.ASSIGNMENT', N'U') IS NULL
CREATE TABLE dbo.ASSIGNMENT (
    RADIO_KEY         int          NOT NULL CONSTRAINT FK_ASSIGNMENT_RADIO REFERENCES dbo.RADIO (RADIO_KEY),
    ASSIGNED_FROM     datetime2(0) NOT NULL,
    ASSIGNED_TO       datetime2(0) NULL,
    METER_SERIAL      varchar(10)  NOT NULL,
    MODEL_CD          varchar(8)   NOT NULL,
    FIX_SERIAL        varchar(10)  NULL,
    FIX_BY            varchar(60)  NULL,
    FIX_AT            datetime2(0) NULL,
    CONSTRAINT PK_ASSIGNMENT PRIMARY KEY (RADIO_KEY, ASSIGNED_FROM)
);
GO

-- Hourly readings, one partition a month (UTC), December 2025 to December 2035.
IF NOT EXISTS (SELECT 1 FROM sys.partition_functions WHERE name = N'PF_READ_MONTH')
BEGIN
    DECLARE @M date, @LIST nvarchar(max), @SQL nvarchar(max);
    SET @M = '20251201';
    SET @LIST = N'';
    WHILE @M <= '20351201'
    BEGIN
        SET @LIST = CONCAT(@LIST, CASE WHEN @LIST = N'' THEN N'' ELSE N', ' END, N'''', CONVERT(char(8), @M, 112), N'''');
        SET @M = DATEADD(MONTH, 1, @M);
    END;
    SET @SQL = CONCAT(N'CREATE PARTITION FUNCTION PF_READ_MONTH (datetime2(0)) AS RANGE RIGHT FOR VALUES (', @LIST, N');');
    EXEC sys.sp_executesql @SQL;
END;
IF NOT EXISTS (SELECT 1 FROM sys.partition_schemes WHERE name = N'PS_READ_MONTH')
    CREATE PARTITION SCHEME PS_READ_MONTH AS PARTITION PF_READ_MONTH ALL TO ([PRIMARY]);
GO
IF OBJECT_ID(N'dbo.READING', N'U') IS NULL
CREATE TABLE dbo.READING (
    RADIO_KEY         int          NOT NULL,
    READ_TS           datetime2(0) NOT NULL,   -- UTC, as RegiLink sends it
    REV               tinyint      NOT NULL,
    QFLAG             tinyint      NOT NULL,
    REG_COUNT         int          NOT NULL,   -- 0 to 999,999,999
    CONSTRAINT PK_READING PRIMARY KEY CLUSTERED (RADIO_KEY, READ_TS, REV)
        WITH (DATA_COMPRESSION = PAGE)
) ON PS_READ_MONTH (READ_TS);

IF OBJECT_ID(N'dbo.PULL_STATE', N'U') IS NULL
CREATE TABLE dbo.PULL_STATE (
    ONE_ROW           tinyint      NOT NULL CONSTRAINT PK_PULL_STATE PRIMARY KEY,
    LAST_SEQ          bigint       NOT NULL,
    PRIOR_SEQ         bigint       NOT NULL,   -- each night starts here, one night back
    LAST_LANDED_UTC   datetime2(0) NULL,
    LAST_PACKED       date         NULL
);

IF OBJECT_ID(N'dbo.CHANGEOUT', N'U') IS NULL
CREATE TABLE dbo.CHANGEOUT (
    CLIENT_CD         char(4)      NOT NULL,
    TICKET            varchar(12)  NOT NULL,
    CHANGE_DT         date         NOT NULL,
    LOC_NO            char(8)      NOT NULL,
    OLD_SERIAL        varchar(12)  NOT NULL,
    OLD_FINAL         int          NOT NULL,   -- moving digits
    NEW_SERIAL        varchar(12)  NOT NULL,   -- as in TapLedger, SR and no dash
    NEW_START_GAL     decimal(10,1) NOT NULL,
    RADIO_ID          varchar(10)  NULL,
    LOGGED_FINAL      int          NULL,       -- what the log said, when OLD_FINAL was corrected
    FIX_BY            varchar(60)  NULL,
    LOADED_AT         datetime2(0) NOT NULL CONSTRAINT DF_CHANGEOUT_AT DEFAULT (SYSDATETIME()),
    CONSTRAINT PK_CHANGEOUT PRIMARY KEY (CLIENT_CD, TICKET)
);

IF OBJECT_ID(N'dbo.HAND_READ', N'U') IS NULL
CREATE TABLE dbo.HAND_READ (
    CLIENT_CD         char(4)      NOT NULL,
    LOC_NO            char(8)      NOT NULL,
    SERIAL_NO         varchar(12)  NOT NULL,
    READ_AT           datetime2(0) NOT NULL,   -- local
    DIALS             int          NULL,       -- moving digits; null when skipped
    SKIP_REASON       varchar(40)  NULL,
    LOADED_AT         datetime2(0) NOT NULL CONSTRAINT DF_HAND_READ_AT DEFAULT (SYSDATETIME()),
    CONSTRAINT PK_HAND_READ PRIMARY KEY (CLIENT_CD, SERIAL_NO, READ_AT)
);

-- The decision a person made for one service and one period. HOLD holds it. OK means checked in
-- the field: the in-doubt tests are skipped.
IF OBJECT_ID(N'dbo.SERVICE_FLAG', N'U') IS NULL
CREATE TABLE dbo.SERVICE_FLAG (
    CLIENT_CD         char(4)      NOT NULL,
    LOC_NO            char(8)      NOT NULL,
    CYCLE             char(7)      NOT NULL,
    ACTION_CD         varchar(4)   NOT NULL CONSTRAINT CK_SERVICE_FLAG CHECK (ACTION_CD IN ('HOLD', 'OK')),
    REASON            varchar(200) NOT NULL,
    SET_BY            varchar(60)  NOT NULL,
    SET_AT            datetime2(0) NOT NULL CONSTRAINT DF_SERVICE_FLAG_AT DEFAULT (SYSDATETIME()),
    CONSTRAINT PK_SERVICE_FLAG PRIMARY KEY (CLIENT_CD, LOC_NO, CYCLE)
);

IF OBJECT_ID(N'dbo.BATCH', N'U') IS NULL
CREATE TABLE dbo.BATCH (
    BATCH_KEY         int IDENTITY NOT NULL CONSTRAINT PK_BATCH PRIMARY KEY,
    CLIENT_CD         char(4)      NOT NULL,
    CYCLE             char(7)      NOT NULL,
    CYCLE_DT          date         NOT NULL,
    STATE_CD          varchar(8)   NOT NULL,   -- PREVIEW, SENT, REPLACED
    EXP_LINES         int          NOT NULL,
    EXP_HASH          numeric(14,0) NOT NULL,
    TL_BATCH_NO       int          NULL,
    BUILT_AT          datetime2(0) NOT NULL CONSTRAINT DF_BATCH_AT DEFAULT (SYSDATETIME()),
    SENT_AT           datetime2(0) NULL
);

-- What was sent, with the radio reading behind each line.
IF OBJECT_ID(N'dbo.BATCH_LINE', N'U') IS NULL
CREATE TABLE dbo.BATCH_LINE (
    BATCH_KEY         int          NOT NULL CONSTRAINT FK_BATCH_LINE REFERENCES dbo.BATCH (BATCH_KEY),
    LINE_NO           int          NOT NULL,
    LOC_NO            char(8)      NOT NULL,
    TRAN_CD           char(2)      NOT NULL,
    SERIAL_NO         varchar(12)  NOT NULL,
    READ_DT           date         NOT NULL,
    CUR_READ          numeric(7,0) NOT NULL,
    READ_CD           char(1)      NOT NULL,
    NEW_SERIAL        varchar(12)  NULL,
    NEW_START         numeric(7,0) NULL,
    SRC_REF           varchar(40)  NULL,
    USE_GAL           bigint       NULL,
    RADIO_KEY         int          NULL,
    READ_TS           datetime2(0) NULL,
    REG_COUNT         int          NULL,
    REV               tinyint      NULL,
    QFLAG             tinyint      NULL,
    CONSTRAINT PK_BATCH_LINE PRIMARY KEY (BATCH_KEY, LINE_NO)
);

IF OBJECT_ID(N'dbo.BATCH_EXCEPTION', N'U') IS NULL
CREATE TABLE dbo.BATCH_EXCEPTION (
    BATCH_KEY         int          NOT NULL CONSTRAINT FK_BATCH_EXCEPTION REFERENCES dbo.BATCH (BATCH_KEY),
    LOC_NO            char(8)      NOT NULL,
    KIND              varchar(12)  NOT NULL,
    IN_BATCH          varchar(40)  NOT NULL,
    FOUND             varchar(400) NOT NULL,
    NEXT_STEP         varchar(300) NOT NULL,
    CONSTRAINT PK_BATCH_EXCEPTION PRIMARY KEY (BATCH_KEY, LOC_NO, KIND)
);

IF OBJECT_ID(N'dbo.RUN_LOG', N'U') IS NULL
CREATE TABLE dbo.RUN_LOG (
    LOG_ID            int IDENTITY NOT NULL CONSTRAINT PK_RUN_LOG PRIMARY KEY,
    LOG_AT            datetime2(0) NOT NULL CONSTRAINT DF_RUN_LOG_AT DEFAULT (SYSDATETIME()),
    STEP_CD           varchar(12)  NOT NULL,   -- PULL, BUILD, SEND, KEEP, ERROR
    CLIENT_CD         char(4)      NULL,
    MSG               varchar(1000) NOT NULL
);
GO

/* ---------------------------------------------------------------- 3. settings */
INSERT dbo.METER_SIZE (SIZE_CD, MODEL_CD, GAL_PER_COUNT, MULT)
SELECT v.SIZE_CD, v.MODEL_CD, v.GAL_PER_COUNT, v.MULT
  FROM (VALUES ('5/8', 'SR-058', 0.1, 10), ('1', 'SR-100', 1.0, 100), ('2', 'SR-200', 10.0, 1000))
       AS v (SIZE_CD, MODEL_CD, GAL_PER_COUNT, MULT)
 WHERE NOT EXISTS (SELECT 1 FROM dbo.METER_SIZE AS m WHERE m.SIZE_CD = v.SIZE_CD);

INSERT dbo.CLIENT (CLIENT_CD, CLIENT_NAME, CYCLE_DAY, SEND_DAYS_AFTER, MAX_AGE_DAYS, HAND_DAYS,
                   MAX_EST_RUN, HIGH_USE_FACTOR, MIN_ACTUAL_PCT, FIRST_CYCLE, ACTIVE)
SELECT 'CBWA', 'Cypert Bayou Water Association', 15, 4, 3, 3, 2, 5.0, 95, '2026-02', 1
 WHERE NOT EXISTS (SELECT 1 FROM dbo.CLIENT WHERE CLIENT_CD = 'CBWA');

INSERT dbo.PULL_STATE (ONE_ROW, LAST_SEQ, PRIOR_SEQ)
SELECT 1, 0, 0 WHERE NOT EXISTS (SELECT 1 FROM dbo.PULL_STATE);
GO

/* ---------------------------------------------------------------- 4. time conversion */
-- RegiLink is UTC. Billing is Central, daylight saving included.
CREATE OR ALTER FUNCTION dbo.fn_ToUtc (@LOCAL datetime2(0))
RETURNS datetime2(0)
AS
BEGIN
    RETURN CAST(@LOCAL AT TIME ZONE 'Central Standard Time' AT TIME ZONE 'UTC' AS datetime2(0));
END;
GO
CREATE OR ALTER FUNCTION dbo.fn_ToLocal (@UTC datetime2(0))
RETURNS datetime2(0)
AS
BEGIN
    RETURN CAST(@UTC AT TIME ZONE 'UTC' AT TIME ZONE 'Central Standard Time' AS datetime2(0));
END;
GO

/* ---------------------------------------------------------------- 5. nightly pull */
CREATE OR ALTER PROCEDURE dbo.usp_PullReadings
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @MAX bigint, @LAST bigint, @FROM bigint, @TO bigint, @LANDED datetime2(0), @ADDED bigint, @N bigint;

    -- radios and which meter each is on
    INSERT dbo.RADIO (ENDPOINT_ID)
    SELECT DISTINCT e.ENDPOINT_ID COLLATE Latin1_General_BIN
      FROM RL_EXCHANGE.dbo.RL_ENDPOINT AS e
     WHERE NOT EXISTS (SELECT 1 FROM dbo.RADIO AS r WHERE r.ENDPOINT_ID = e.ENDPOINT_ID COLLATE Latin1_General_BIN);

    UPDATE a
       SET ASSIGNED_TO  = e.ASSIGNED_TO,
           METER_SERIAL = e.METER_SERIAL COLLATE Latin1_General_BIN,
           MODEL_CD     = e.MODEL_CD COLLATE Latin1_General_BIN
      FROM dbo.ASSIGNMENT AS a
      JOIN dbo.RADIO AS r ON r.RADIO_KEY = a.RADIO_KEY
      JOIN RL_EXCHANGE.dbo.RL_ENDPOINT AS e
        ON e.ENDPOINT_ID COLLATE Latin1_General_BIN = r.ENDPOINT_ID AND e.ASSIGNED_FROM = a.ASSIGNED_FROM;

    INSERT dbo.ASSIGNMENT (RADIO_KEY, ASSIGNED_FROM, ASSIGNED_TO, METER_SERIAL, MODEL_CD)
    SELECT r.RADIO_KEY, e.ASSIGNED_FROM, e.ASSIGNED_TO,
           e.METER_SERIAL COLLATE Latin1_General_BIN, e.MODEL_CD COLLATE Latin1_General_BIN
      FROM RL_EXCHANGE.dbo.RL_ENDPOINT AS e
      JOIN dbo.RADIO AS r ON r.ENDPOINT_ID = e.ENDPOINT_ID COLLATE Latin1_General_BIN
     WHERE NOT EXISTS (SELECT 1 FROM dbo.ASSIGNMENT AS a
                        WHERE a.RADIO_KEY = r.RADIO_KEY AND a.ASSIGNED_FROM = e.ASSIGNED_FROM);

    -- Readings are followed by SYNC_SEQ, the order the agent wrote them, not by READ_TS:
    -- a radio that was out of reach can send readings up to 30 days late. Each night starts
    -- one night back and skips what is already held.
    SELECT @MAX = MAX(SYNC_SEQ) FROM RL_EXCHANGE.dbo.RL_INTERVAL;
    SELECT @LAST = LAST_SEQ, @FROM = PRIOR_SEQ FROM dbo.PULL_STATE;
    SET @ADDED = 0;
    IF @MAX IS NULL
        THROW 50010, 'RL_INTERVAL is empty. Check the RegiLink agent.', 1;
    IF @MAX < @LAST
        SET @FROM = 0;      -- RL_EXCHANGE was rebuilt and the numbering started over
    SELECT @LANDED = LANDED_TS FROM RL_EXCHANGE.dbo.RL_INTERVAL WHERE SYNC_SEQ = @MAX;

    WHILE @FROM < @MAX
    BEGIN
        SELECT @TO = MAX(q.SYNC_SEQ)
          FROM (SELECT TOP (500000) SYNC_SEQ FROM RL_EXCHANGE.dbo.RL_INTERVAL
                 WHERE SYNC_SEQ > @FROM AND SYNC_SEQ <= @MAX ORDER BY SYNC_SEQ) AS q;

        INSERT dbo.RADIO (ENDPOINT_ID)
        SELECT DISTINCT i.ENDPOINT_ID COLLATE Latin1_General_BIN
          FROM RL_EXCHANGE.dbo.RL_INTERVAL AS i
         WHERE i.SYNC_SEQ > @FROM AND i.SYNC_SEQ <= @TO
           AND NOT EXISTS (SELECT 1 FROM dbo.RADIO AS r WHERE r.ENDPOINT_ID = i.ENDPOINT_ID COLLATE Latin1_General_BIN);

        INSERT dbo.READING (RADIO_KEY, READ_TS, REV, QFLAG, REG_COUNT)
        SELECT r.RADIO_KEY, q.READ_TS, q.REV, q.QFLAG, CAST(q.REG_COUNT AS int)
          FROM (SELECT i.ENDPOINT_ID, i.READ_TS, i.REV, i.QFLAG, i.REG_COUNT,
                       ROW_NUMBER() OVER (PARTITION BY i.ENDPOINT_ID, i.READ_TS, i.REV ORDER BY i.SYNC_SEQ) AS RN
                  FROM RL_EXCHANGE.dbo.RL_INTERVAL AS i
                 WHERE i.SYNC_SEQ > @FROM AND i.SYNC_SEQ <= @TO) AS q
          JOIN dbo.RADIO AS r ON r.ENDPOINT_ID = q.ENDPOINT_ID COLLATE Latin1_General_BIN
         WHERE q.RN = 1
           AND NOT EXISTS (SELECT 1 FROM dbo.READING AS x
                            WHERE x.RADIO_KEY = r.RADIO_KEY AND x.READ_TS = q.READ_TS AND x.REV = q.REV);
        SET @N = @@ROWCOUNT;
        SET @ADDED = @ADDED + @N;
        SET @FROM = @TO;
    END;

    UPDATE dbo.PULL_STATE
       SET PRIOR_SEQ = CASE WHEN @MAX < LAST_SEQ THEN 0 WHEN @MAX = LAST_SEQ THEN PRIOR_SEQ ELSE LAST_SEQ END,
           LAST_SEQ = @MAX, LAST_LANDED_UTC = @LANDED;

    INSERT dbo.RUN_LOG (STEP_CD, MSG)
    VALUES ('PULL', CONCAT(@ADDED, ' readings added. RegiLink copy is current to ', CONVERT(varchar(19), @LANDED, 120), ' UTC.'));
END;
GO

/* ---------------------------------------------------------------- 6. build a batch */
-- Works out every line and every exception for one association and one period and stores
-- them as a PREVIEW. Writes nothing to TapLedger.
CREATE OR ALTER PROCEDURE dbo.usp_BuildBatch
    @CLIENT_CD char(4), @CYCLE_DT date, @BATCH_KEY int OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @CYCLE char(7), @PREV_DT date, @YEAR_AGO char(7), @CLOSE_UTC datetime2(0), @OPEN_UTC datetime2(0),
            @OLDEST_UTC datetime2(0), @MAX_AGE int, @HAND int, @MAX_EST int, @FACTOR decimal(4,1),
            @LINES int, @HASH numeric(14,0);

    SELECT @MAX_AGE = MAX_AGE_DAYS, @HAND = HAND_DAYS, @MAX_EST = MAX_EST_RUN, @FACTOR = HIGH_USE_FACTOR
      FROM dbo.CLIENT WHERE CLIENT_CD = @CLIENT_CD;
    IF @MAX_AGE IS NULL
        THROW 50020, 'That association is not in dbo.CLIENT.', 1;

    SET @CYCLE      = CONVERT(char(7), @CYCLE_DT, 126);
    SET @PREV_DT    = DATEADD(MONTH, -1, @CYCLE_DT);
    SET @YEAR_AGO   = CONVERT(char(7), DATEADD(MONTH, -12, @CYCLE_DT), 126);
    SET @CLOSE_UTC  = dbo.fn_ToUtc(DATEADD(DAY, 1, @CYCLE_DT));     -- midnight at the end of the day
    SET @OPEN_UTC   = dbo.fn_ToUtc(DATEADD(DAY, 1, @PREV_DT));
    SET @OLDEST_UTC = dbo.fn_ToUtc(DATEADD(DAY, 1 - @MAX_AGE, @CYCLE_DT));

    -- 6a. active services, the meter TapLedger has on each, and its last billed reading
    SELECT L.LOC_NO, COUNT(M.MTR_ID) AS METER_CNT, MAX(M.SERIAL_NO) AS SERIAL_NO, MAX(M.SIZE_CD) AS SIZE_CD,
           MAX(M.DIALS) AS DIALS, MAX(M.MULT) AS MULT
      INTO #svc
      FROM [$(TapLedgerDb)].dbo.SVC_LOC AS L
      LEFT JOIN [$(TapLedgerDb)].dbo.MTR AS M
        ON M.CLIENT_CD = L.CLIENT_CD AND M.LOC_NO = L.LOC_NO AND M.STATUS = 'A'
     WHERE L.CLIENT_CD = @CLIENT_CD AND L.STATUS = 'A'
     GROUP BY L.LOC_NO;

    SELECT q.LOC_NO, q.CUR_READ AS PREV_READ, q.READ_DT AS PREV_READ_DT
      INTO #prev
      FROM (SELECT H.LOC_NO, H.CUR_READ, H.READ_DT,
                   ROW_NUMBER() OVER (PARTITION BY H.LOC_NO ORDER BY H.CYCLE DESC, H.HIST_ID DESC) AS RN
              FROM [$(TapLedgerDb)].dbo.READ_HIST AS H
              JOIN #svc AS s ON s.LOC_NO = H.LOC_NO AND s.SERIAL_NO = H.SERIAL_NO
             WHERE H.CLIENT_CD = @CLIENT_CD AND H.TRAN_CD = 'RD') AS q
     WHERE q.RN = 1;

    -- 6b. use by period: 12-month average, run of estimates, average of last three actual periods
    SELECT H.LOC_NO, H.CYCLE, SUM(H.USAGE_GAL) AS USE_GAL,
           MAX(CASE WHEN H.TRAN_CD = 'RD' THEN H.READ_CD END) AS CLOSE_CD,
           MAX(CASE WHEN H.TRAN_CD = 'RD' THEN H.SERIAL_NO END) AS CLOSE_SERIAL
      INTO #cyc
      FROM [$(TapLedgerDb)].dbo.READ_HIST AS H
     WHERE H.CLIENT_CD = @CLIENT_CD AND H.CYCLE < @CYCLE
     GROUP BY H.LOC_NO, H.CYCLE;

    SELECT c.LOC_NO,
           AVG(CASE WHEN c.CYCLE >= @YEAR_AGO THEN CAST(c.USE_GAL AS decimal(12,2)) END) AS AVG12,
           MAX(CASE WHEN c.CLOSE_CD = 'A' THEN c.CYCLE END) AS LAST_ACTUAL
      INTO #avg
      FROM #cyc AS c
     GROUP BY c.LOC_NO;

    SELECT c.LOC_NO, COUNT(*) AS EST_RUN
      INTO #run
      FROM #cyc AS c
      JOIN #avg AS a ON a.LOC_NO = c.LOC_NO
     WHERE c.CLOSE_CD = 'E' AND (a.LAST_ACTUAL IS NULL OR c.CYCLE > a.LAST_ACTUAL)
     GROUP BY c.LOC_NO;

    SELECT q.LOC_NO, COUNT(*) AS EST_N, AVG(CAST(q.USE_GAL AS decimal(12,2))) AS EST_AVG
      INTO #est
      FROM (SELECT LOC_NO, USE_GAL, ROW_NUMBER() OVER (PARTITION BY LOC_NO ORDER BY CYCLE DESC) AS RN
              FROM #cyc WHERE CLOSE_CD = 'A') AS q
     WHERE q.RN <= 3
     GROUP BY q.LOC_NO;

    -- 6c. meter changes TapLedger does not have yet: the new meter is still in stock there
    SELECT c.LOC_NO, c.TICKET, c.CHANGE_DT, c.OLD_SERIAL, c.OLD_FINAL, c.NEW_SERIAL, c.NEW_START_GAL,
           n.STATUS AS NEW_STATUS, n.SIZE_CD, n.DIALS, n.MULT,
           CASE WHEN c.CHANGE_DT <= @PREV_DT THEN 'LATE' WHEN c.CHANGE_DT <= @CYCLE_DT THEN 'NOW' ELSE 'AFTER' END AS WHEN_CD
      INTO #chg
      FROM dbo.CHANGEOUT AS c
      LEFT JOIN [$(TapLedgerDb)].dbo.MTR AS n ON n.CLIENT_CD = c.CLIENT_CD AND n.SERIAL_NO = c.NEW_SERIAL
     WHERE c.CLIENT_CD = @CLIENT_CD AND c.CHANGE_DT <= DATEADD(DAY, @HAND, @CYCLE_DT)
       AND (n.STATUS IS NULL OR n.STATUS = 'S');

    SELECT LOC_NO,
           SUM(CASE WHEN WHEN_CD = 'LATE' THEN 1 ELSE 0 END) AS LATE_CNT,
           SUM(CASE WHEN WHEN_CD = 'NOW' THEN 1 ELSE 0 END) AS NOW_CNT
      INTO #chgn
      FROM #chg
     GROUP BY LOC_NO;

    -- 6d. one row per service with the meter that closes the period
    SELECT s.LOC_NO, s.METER_CNT, s.SERIAL_NO AS TL_SERIAL, p.PREV_READ AS TL_PREV, p.PREV_READ_DT, s.DIALS AS TL_DIALS, s.MULT AS TL_MULT,
           a.AVG12, COALESCE(u.EST_RUN, 0) AS EST_RUN, COALESCE(e.EST_N, 0) AS EST_N, e.EST_AVG,
           COALESCE(g.LATE_CNT, 0) AS LATE_CNT, COALESCE(g.NOW_CNT, 0) AS NOW_CNT,
           c.TICKET, c.CHANGE_DT, c.OLD_SERIAL, c.OLD_FINAL, c.NEW_SERIAL, c.NEW_STATUS,
           CAST(FLOOR(c.NEW_START_GAL / c.MULT) AS int) AS NEW_START,
           CASE WHEN c.LOC_NO IS NULL THEN 0
                WHEN c.OLD_FINAL >= p.PREV_READ THEN CAST(c.OLD_FINAL - p.PREV_READ AS bigint) * s.MULT
                ELSE CAST(c.OLD_FINAL + POWER(CAST(10 AS bigint), s.DIALS) - p.PREV_READ AS bigint) * s.MULT END AS CO_USE,
           COALESCE(c.NEW_SERIAL, s.SERIAL_NO) AS BILL_SERIAL,
           COALESCE(c.SIZE_CD, s.SIZE_CD) AS BILL_SIZE,
           COALESCE(c.DIALS, s.DIALS) AS BILL_DIALS,
           COALESCE(c.MULT, s.MULT) AS BILL_MULT,
           CASE WHEN c.LOC_NO IS NULL THEN p.PREV_READ ELSE CAST(FLOOR(c.NEW_START_GAL / c.MULT) AS int) END AS BILL_PREV
      INTO #work
      FROM #svc AS s
      LEFT JOIN #prev AS p ON p.LOC_NO = s.LOC_NO
      LEFT JOIN #avg AS a ON a.LOC_NO = s.LOC_NO
      LEFT JOIN #run AS u ON u.LOC_NO = s.LOC_NO
      LEFT JOIN #est AS e ON e.LOC_NO = s.LOC_NO
      LEFT JOIN #chgn AS g ON g.LOC_NO = s.LOC_NO
      LEFT JOIN #chg AS c ON c.LOC_NO = s.LOC_NO AND c.WHEN_CD = 'NOW' AND g.NOW_CNT = 1;

    -- 6e. every real radio reading in the period for those meters. Latest revision only.
    --     QFLAG bit 4 is a value RegiLink filled in: never a reading (rule C-2).
    SELECT w.LOC_NO, a.RADIO_KEY, r.READ_TS, r.REG_COUNT, r.REV, r.QFLAG
      INTO #real
      FROM #work AS w
      JOIN dbo.ASSIGNMENT AS a ON COALESCE(a.FIX_SERIAL, a.METER_SERIAL) = SUBSTRING(w.BILL_SERIAL, 3, 10)
      JOIN dbo.READING AS r ON r.RADIO_KEY = a.RADIO_KEY AND r.READ_TS >= a.ASSIGNED_FROM
                           AND (a.ASSIGNED_TO IS NULL OR r.READ_TS < a.ASSIGNED_TO)
     WHERE w.BILL_SERIAL LIKE 'SR%'
       AND r.READ_TS > @OPEN_UTC AND r.READ_TS <= @CLOSE_UTC
       AND (r.QFLAG & 4) = 0
       AND NOT EXISTS (SELECT 1 FROM dbo.READING AS z
                        WHERE z.RADIO_KEY = r.RADIO_KEY AND z.READ_TS = r.READ_TS AND z.REV > r.REV);

    SELECT q.LOC_NO, MIN(q.READ_TS) AS FIRST_TS, MAX(q.READ_TS) AS LAST_TS, COUNT(*) AS READ_CNT,
           MIN(q.REG_COUNT) AS LO_COUNT, MAX(q.REG_COUNT) AS HI_COUNT,
           MAX(q.REG_COUNT - q.BEFORE_COUNT) AS MAX_STEP,
           SUM(CASE WHEN q.REG_COUNT < q.BEFORE_COUNT THEN 1 ELSE 0 END) AS BACK_CNT
      INTO #flow
      FROM (SELECT LOC_NO, READ_TS, REG_COUNT,
                   LAG(REG_COUNT) OVER (PARTITION BY LOC_NO ORDER BY READ_TS) AS BEFORE_COUNT
              FROM #real) AS q
     GROUP BY q.LOC_NO;

    SELECT q.LOC_NO, q.RADIO_KEY, q.READ_TS, q.REG_COUNT, q.REV, q.QFLAG
      INTO #last
      FROM (SELECT LOC_NO, RADIO_KEY, READ_TS, REG_COUNT, REV, QFLAG,
                   ROW_NUMBER() OVER (PARTITION BY LOC_NO ORDER BY READ_TS DESC, RADIO_KEY DESC) AS RN
              FROM #real) AS q
     WHERE q.RN = 1;

    -- 6f. crossed radios. Two meters set one after the other on the same route and day: each
    --     runs far from the past use of its own service and close to that of the other. That is two radio
    --     numbers scanned against the wrong meters.
    SELECT q.LOC_NO, q.ROUTE, q.SET_DAY, q.LN_RATE, q.LN_PAST,
           ROW_NUMBER() OVER (PARTITION BY q.ROUTE, q.SET_DAY ORDER BY q.SET_TS, q.LOC_NO) AS SET_NO
      INTO #pace
      FROM (SELECT w.LOC_NO, SUBSTRING(w.LOC_NO, 1, 3) AS ROUTE, t.SET_TS, CAST(dbo.fn_ToLocal(t.SET_TS) AS date) AS SET_DAY,
                   CASE WHEN f.HI_COUNT > f.LO_COUNT AND DATEDIFF(HOUR, f.FIRST_TS, f.LAST_TS) >= 240
                        THEN LOG((f.HI_COUNT - f.LO_COUNT) * z.GAL_PER_COUNT * 730.0 / DATEDIFF(HOUR, f.FIRST_TS, f.LAST_TS)) END AS LN_RATE,
                   CASE WHEN b.PAST_N >= 3 AND b.PAST_AVG > 0 THEN LOG(b.PAST_AVG) END AS LN_PAST
              FROM #work AS w
              JOIN dbo.METER_SIZE AS z ON z.SIZE_CD = w.BILL_SIZE
              JOIN (SELECT COALESCE(FIX_SERIAL, METER_SERIAL) AS METER, MIN(ASSIGNED_FROM) AS SET_TS
                      FROM dbo.ASSIGNMENT GROUP BY COALESCE(FIX_SERIAL, METER_SERIAL)) AS t
                ON t.METER = SUBSTRING(w.BILL_SERIAL, 3, 10)
              LEFT JOIN #flow AS f ON f.LOC_NO = w.LOC_NO
              LEFT JOIN (SELECT y.LOC_NO, COUNT(*) AS PAST_N, AVG(CAST(y.USE_GAL AS decimal(12,2))) AS PAST_AVG
                           FROM #cyc AS y
                           JOIN #work AS k ON k.LOC_NO = y.LOC_NO
                          WHERE y.CYCLE >= @YEAR_AGO AND y.CLOSE_SERIAL <> k.BILL_SERIAL
                          GROUP BY y.LOC_NO) AS b ON b.LOC_NO = w.LOC_NO
             WHERE w.BILL_SERIAL LIKE 'SR%' AND t.SET_TS >= DATEADD(DAY, -100, @CLOSE_UTC)) AS q;

    SELECT a.LOC_NO, b.LOC_NO AS OTHER_LOC
      INTO #cross
      FROM #pace AS a
      JOIN #pace AS b ON b.ROUTE = a.ROUTE AND b.SET_DAY = a.SET_DAY AND ABS(b.SET_NO - a.SET_NO) = 1
     WHERE (a.LN_RATE - a.LN_PAST) * (b.LN_RATE - b.LN_PAST) < 0
       AND ABS(a.LN_RATE - a.LN_PAST) > 0.47 AND ABS(b.LN_RATE - b.LN_PAST) > 0.47     -- 1.6 times off
       AND ABS(a.LN_RATE - b.LN_PAST) < 0.41 AND ABS(b.LN_RATE - a.LN_PAST) < 0.41;    -- within 1.5 times of the other

    -- 6g. hand readings, and contractor finals from meters removed just after the close (rule C-3)
    SELECT q.LOC_NO, q.SRC_CD, q.READ_AT, q.READING, q.TICKET
      INTO #hand
      FROM (SELECT h.LOC_NO, h.SRC_CD, h.READ_AT, h.READING, h.TICKET,
                   ROW_NUMBER() OVER (PARTITION BY h.LOC_NO
                        ORDER BY ABS(DATEDIFF(DAY, @CYCLE_DT, h.READ_AT)), h.READ_AT DESC) AS RN
              FROM (SELECT w.LOC_NO, 'HAND' AS SRC_CD, r.READ_AT, r.DIALS AS READING, CAST(NULL AS varchar(12)) AS TICKET
                      FROM #work AS w
                      JOIN dbo.HAND_READ AS r ON r.CLIENT_CD = @CLIENT_CD AND r.SERIAL_NO = w.BILL_SERIAL AND r.DIALS IS NOT NULL
                    UNION ALL
                    SELECT w.LOC_NO, 'FINAL' AS SRC_CD, CAST(c.CHANGE_DT AS datetime2(0)) AS READ_AT, c.OLD_FINAL AS READING, c.TICKET
                      FROM #work AS w
                      JOIN #chg AS c ON c.LOC_NO = w.LOC_NO AND c.WHEN_CD = 'AFTER' AND c.OLD_SERIAL = w.BILL_SERIAL) AS h
             WHERE ABS(DATEDIFF(DAY, @CYCLE_DT, h.READ_AT)) <= @HAND) AS q
     WHERE q.RN = 1;

    -- 6h. the reading for each service, in the whole moving digits, never rounded up
    SELECT q.LOC_NO, q.SRC_CD, q.READ_DT, q.READING, q.READ_AT, q.TICKET, q.RADIO_KEY, q.READ_TS, q.REG_COUNT, q.REV, q.QFLAG,
           CASE WHEN q.READING IS NULL THEN NULL
                WHEN q.READING >= q.BILL_PREV THEN CAST(q.READING - q.BILL_PREV AS bigint) * q.BILL_MULT
                ELSE CAST(q.READING + POWER(CAST(10 AS bigint), q.BILL_DIALS) - q.BILL_PREV AS bigint) * q.BILL_MULT END AS RD_USE
      INTO #got
      FROM (SELECT w.LOC_NO, w.BILL_PREV, w.BILL_DIALS, w.BILL_MULT,
                   CASE WHEN l.READ_TS >= @OLDEST_UTC THEN 'RADIO' WHEN h.LOC_NO IS NOT NULL THEN h.SRC_CD ELSE 'NONE' END AS SRC_CD,
                   CASE WHEN l.READ_TS >= @CLOSE_UTC THEN @CYCLE_DT
                        WHEN l.READ_TS >= @OLDEST_UTC THEN CAST(dbo.fn_ToLocal(l.READ_TS) AS date)
                        WHEN h.LOC_NO IS NOT NULL THEN CAST(h.READ_AT AS date) END AS READ_DT,
                   CASE WHEN l.READ_TS >= @OLDEST_UTC THEN CAST(FLOOR(l.REG_COUNT * z.GAL_PER_COUNT / w.BILL_MULT) AS int)
                        WHEN h.LOC_NO IS NOT NULL THEN h.READING END AS READING,
                   h.READ_AT, h.TICKET, l.RADIO_KEY, l.READ_TS, l.REG_COUNT, l.REV, l.QFLAG
              FROM #work AS w
              LEFT JOIN dbo.METER_SIZE AS z ON z.SIZE_CD = w.BILL_SIZE
              LEFT JOIN #last AS l ON l.LOC_NO = w.LOC_NO
              LEFT JOIN #hand AS h ON h.LOC_NO = w.LOC_NO) AS q;

    -- 6i. does the hourly record account for high use? At least 20 real readings, no single step
    --     over a fifth of the use, and the register moved by what would be billed.
    SELECT g.LOC_NO,
           CASE WHEN f.READ_CNT >= 20 AND f.BACK_CNT = 0
                 AND f.MAX_STEP * z.GAL_PER_COUNT <= 0.2 * g.RD_USE
                 AND ABS((f.HI_COUNT - f.LO_COUNT) * z.GAL_PER_COUNT - g.RD_USE) <= 0.1 * g.RD_USE + 2 * w.BILL_MULT
                THEN 1 ELSE 0 END AS SHOWN
      INTO #shown
      FROM #got AS g
      JOIN #work AS w ON w.LOC_NO = g.LOC_NO
      JOIN #flow AS f ON f.LOC_NO = g.LOC_NO
      JOIN dbo.METER_SIZE AS z ON z.SIZE_CD = w.BILL_SIZE
     WHERE g.SRC_CD = 'RADIO';

    -- 6j. one decision per service. First match wins.
    SELECT w.LOC_NO, w.TL_SERIAL, w.TL_PREV, w.AVG12, w.EST_RUN, w.EST_N, w.EST_AVG, w.NOW_CNT, w.TICKET, w.CHANGE_DT,
           w.OLD_FINAL, w.NEW_SERIAL, w.NEW_START, w.CO_USE, w.BILL_SERIAL, w.BILL_DIALS, w.BILL_MULT, w.BILL_PREV,
           g.SRC_CD, g.READ_DT, g.READING, g.READ_AT, g.TICKET AS AFTER_TICKET, g.RADIO_KEY, g.READ_TS, g.REG_COUNT, g.REV, g.QFLAG, g.RD_USE,
           x.OTHER_LOC, k.REASON,
           CASE WHEN k.ACTION_CD = 'HOLD' THEN 'H_ASKED'
                WHEN w.METER_CNT <> 1 OR w.TL_PREV IS NULL OR w.BILL_MULT IS NULL THEN 'H_SETUP'
                WHEN w.BILL_SERIAL LIKE 'SR%' AND (z.SIZE_CD IS NULL OR z.MULT <> w.BILL_MULT OR w.BILL_DIALS <> 7) THEN 'H_SETUP'
                WHEN w.LATE_CNT > 0 OR w.NOW_CNT > 1 THEN 'H_CHANGE'
                WHEN w.NOW_CNT = 1 AND (w.OLD_SERIAL <> w.TL_SERIAL OR w.NEW_STATUS IS NULL) THEN 'H_CHANGE'
                -- a reading that goes backward would be billed as a full turn of the register
                WHEN w.CO_USE > 0.5 * POWER(CAST(10 AS bigint), w.TL_DIALS) * w.TL_MULT THEN 'H_FINAL'
                WHEN g.SRC_CD <> 'NONE' AND g.RD_USE > 0.5 * POWER(CAST(10 AS bigint), w.BILL_DIALS) * w.BILL_MULT THEN 'H_BACKWARD'
                WHEN w.NOW_CNT = 0 AND y.FIX_DT > w.PREV_READ_DT AND COALESCE(k.ACTION_CD, '') <> 'OK' THEN 'H_BILLED'
                WHEN w.NOW_CNT = 1 AND w.CO_USE > @FACTOR * w.AVG12 AND COALESCE(k.ACTION_CD, '') <> 'OK' THEN 'H_FINAL'
                WHEN g.SRC_CD = 'RADIO' AND x.OTHER_LOC IS NOT NULL AND COALESCE(k.ACTION_CD, '') <> 'OK' THEN 'H_CROSSED'
                WHEN g.SRC_CD <> 'NONE' AND g.RD_USE + w.CO_USE > @FACTOR * w.AVG12 AND COALESCE(k.ACTION_CD, '') <> 'OK'
                     AND COALESCE(v.SHOWN, 0) = 0 THEN 'H_HIGH'
                WHEN g.SRC_CD <> 'NONE' THEN 'A'
                WHEN w.EST_RUN >= @MAX_EST THEN 'H_NOEST'
                WHEN w.EST_N < 3 THEN 'H_NOEST'
                ELSE 'E' END AS DECISION
      INTO #dec
      FROM #work AS w
      JOIN #got AS g ON g.LOC_NO = w.LOC_NO
      LEFT JOIN #shown AS v ON v.LOC_NO = w.LOC_NO
      LEFT JOIN (SELECT LOC_NO, MIN(OTHER_LOC) AS OTHER_LOC FROM #cross GROUP BY LOC_NO) AS x ON x.LOC_NO = w.LOC_NO
      LEFT JOIN (SELECT FIX_SERIAL, CAST(MAX(FIX_AT) AS date) AS FIX_DT FROM dbo.ASSIGNMENT
                  WHERE FIX_SERIAL IS NOT NULL GROUP BY FIX_SERIAL) AS y ON y.FIX_SERIAL = SUBSTRING(w.BILL_SERIAL, 3, 10)
      LEFT JOIN dbo.METER_SIZE AS z ON z.SIZE_CD = w.BILL_SIZE
      LEFT JOIN dbo.SERVICE_FLAG AS k ON k.CLIENT_CD = @CLIENT_CD AND k.LOC_NO = w.LOC_NO AND k.CYCLE = @CYCLE;

    -- 6k. lines
    SELECT q.LOC_NO, q.SORT_NO, q.TRAN_CD, q.SERIAL_NO, q.READ_DT, q.CUR_READ, q.READ_CD, q.NEW_SERIAL, q.NEW_START, q.SRC_REF,
           q.USE_GAL, q.RADIO_KEY, q.READ_TS, q.REG_COUNT, q.REV, q.QFLAG
      INTO #line
      FROM (SELECT d.LOC_NO, 1 AS SORT_NO, 'CO' AS TRAN_CD, d.TL_SERIAL AS SERIAL_NO, d.CHANGE_DT AS READ_DT, d.OLD_FINAL AS CUR_READ,
                   'A' AS READ_CD, d.NEW_SERIAL, d.NEW_START, CONCAT('CHANGE-OUT TICKET ', d.TICKET) AS SRC_REF, d.CO_USE AS USE_GAL,
                   CAST(NULL AS int) AS RADIO_KEY, CAST(NULL AS datetime2(0)) AS READ_TS, CAST(NULL AS int) AS REG_COUNT,
                   CAST(NULL AS int) AS REV, CAST(NULL AS int) AS QFLAG
              FROM #dec AS d
             WHERE d.NOW_CNT = 1 AND d.DECISION IN ('A', 'E')
            UNION ALL
            SELECT d.LOC_NO, 2, 'RD', d.BILL_SERIAL, d.READ_DT, d.READING, 'A', NULL, NULL,
                   CASE d.SRC_CD WHEN 'RADIO' THEN CONCAT('RADIO ', r.ENDPOINT_ID, ' ', CONVERT(char(16), dbo.fn_ToLocal(d.READ_TS), 120))
                                 WHEN 'FINAL' THEN CONCAT('REMOVAL READ TICKET ', d.AFTER_TICKET)
                                 ELSE CONCAT('HAND READ ', CONVERT(char(16), d.READ_AT, 120)) END,
                   d.RD_USE,
                   CASE WHEN d.SRC_CD = 'RADIO' THEN d.RADIO_KEY END, CASE WHEN d.SRC_CD = 'RADIO' THEN d.READ_TS END,
                   CASE WHEN d.SRC_CD = 'RADIO' THEN d.REG_COUNT END, CASE WHEN d.SRC_CD = 'RADIO' THEN d.REV END,
                   CASE WHEN d.SRC_CD = 'RADIO' THEN d.QFLAG END
              FROM #dec AS d
              LEFT JOIN dbo.RADIO AS r ON r.RADIO_KEY = d.RADIO_KEY
             WHERE d.DECISION = 'A'
            UNION ALL
            -- estimate: the three-period average, less any use already on the old meter this period
            SELECT d.LOC_NO, 2, 'RD', d.BILL_SERIAL, @CYCLE_DT,
                   CAST(d.BILL_PREV + FLOOR((CASE WHEN d.EST_AVG > d.CO_USE THEN d.EST_AVG - d.CO_USE ELSE 0 END) / d.BILL_MULT) AS bigint)
                        % POWER(CAST(10 AS bigint), d.BILL_DIALS),
                   'E', NULL, NULL, CONCAT('ESTIMATE C-5 AVG ', CAST(ROUND(d.EST_AVG, 0) AS int), ' GAL'),
                   CAST(FLOOR((CASE WHEN d.EST_AVG > d.CO_USE THEN d.EST_AVG - d.CO_USE ELSE 0 END) / d.BILL_MULT) AS bigint) * d.BILL_MULT,
                   NULL, NULL, NULL, NULL, NULL
              FROM #dec AS d
             WHERE d.DECISION = 'E'
            UNION ALL
            SELECT d.LOC_NO, 2, 'HD', COALESCE(d.TL_SERIAL, 'NONE'), @CYCLE_DT, 0, ' ', NULL, NULL,
                   CASE d.DECISION WHEN 'H_ASKED' THEN SUBSTRING(CONCAT('HOLD ', d.REASON), 1, 40)
                                   WHEN 'H_SETUP' THEN 'HOLD METER RECORD NEEDS FIXING'
                                   WHEN 'H_CHANGE' THEN 'HOLD METER CHANGE DOES NOT MATCH'
                                   WHEN 'H_FINAL' THEN CONCAT('HOLD OLD FINAL IN DOUBT ', d.TICKET)
                                   WHEN 'H_CROSSED' THEN CONCAT('HOLD RADIO CROSSED WITH ', d.OTHER_LOC)
                                   WHEN 'H_HIGH' THEN 'HOLD HIGH USE NOT EXPLAINED'
                                   WHEN 'H_BACKWARD' THEN 'HOLD READING BELOW THE LAST ONE'
                                   WHEN 'H_BILLED' THEN 'HOLD LAST BILL WAS OFF THE WRONG RADIO'
                                   ELSE CONCAT('HOLD NO READING AFTER ', d.EST_RUN, ' ESTIMATES') END,
                   NULL, NULL, NULL, NULL, NULL, NULL
              FROM #dec AS d
             WHERE d.DECISION LIKE 'H%') AS q;

    SELECT @LINES = COUNT(*), @HASH = SUM(CUR_READ) FROM #line;
    IF @LINES = 0
        THROW 50021, 'No active services found for that association.', 1;

    BEGIN TRANSACTION;
    DELETE FROM dbo.BATCH_EXCEPTION WHERE BATCH_KEY IN
        (SELECT BATCH_KEY FROM dbo.BATCH WHERE CLIENT_CD = @CLIENT_CD AND CYCLE = @CYCLE AND STATE_CD = 'PREVIEW');
    DELETE FROM dbo.BATCH_LINE WHERE BATCH_KEY IN
        (SELECT BATCH_KEY FROM dbo.BATCH WHERE CLIENT_CD = @CLIENT_CD AND CYCLE = @CYCLE AND STATE_CD = 'PREVIEW');
    DELETE FROM dbo.BATCH WHERE CLIENT_CD = @CLIENT_CD AND CYCLE = @CYCLE AND STATE_CD = 'PREVIEW';

    INSERT dbo.BATCH (CLIENT_CD, CYCLE, CYCLE_DT, STATE_CD, EXP_LINES, EXP_HASH)
    VALUES (@CLIENT_CD, @CYCLE, @CYCLE_DT, 'PREVIEW', @LINES, @HASH);
    SET @BATCH_KEY = CAST(SCOPE_IDENTITY() AS int);

    INSERT dbo.BATCH_LINE (BATCH_KEY, LINE_NO, LOC_NO, TRAN_CD, SERIAL_NO, READ_DT, CUR_READ, READ_CD, NEW_SERIAL, NEW_START,
                           SRC_REF, USE_GAL, RADIO_KEY, READ_TS, REG_COUNT, REV, QFLAG)
    SELECT @BATCH_KEY, ROW_NUMBER() OVER (ORDER BY LOC_NO, SORT_NO), LOC_NO, TRAN_CD, SERIAL_NO, READ_DT, CUR_READ, READ_CD,
           NEW_SERIAL, NEW_START, SRC_REF, USE_GAL, RADIO_KEY, READ_TS, REG_COUNT, REV, QFLAG
      FROM #line;

    -- 6l. exceptions
    INSERT dbo.BATCH_EXCEPTION (BATCH_KEY, LOC_NO, KIND, IN_BATCH, FOUND, NEXT_STEP)
    SELECT @BATCH_KEY, d.LOC_NO, d.DECISION, 'HD',
           CASE d.DECISION
                WHEN 'H_ASKED'   THEN CONCAT('Held by request: ', d.REASON)
                WHEN 'H_SETUP'   THEN 'TapLedger has no single in-service meter, no earlier reading, or unexpected dials or multiplier here.'
                WHEN 'H_CHANGE'  THEN 'A meter change on the log does not fit TapLedger: wrong old meter, new meter not in stock, two changes, or a change from an earlier period.'
                WHEN 'H_FINAL'   THEN CONCAT('Ticket ', d.TICKET, ' final ', d.OLD_FINAL, ' against last reading ', d.TL_PREV, ' is ', d.CO_USE, ' gal; average is ', CAST(d.AVG12 AS int), '.')
                WHEN 'H_CROSSED' THEN CONCAT('Use on this radio fits ', d.OTHER_LOC, ', and that radio fits this service. The two look crossed.')
                WHEN 'H_BACKWARD' THEN CONCAT('Reading ', d.READING, ' is below the last billed reading ', d.BILL_PREV, '.')
                WHEN 'H_BILLED'  THEN CONCAT('The radio was corrected after this meter was last billed. Last billed reading ', d.BILL_PREV, ' came off the other meter.')
                WHEN 'H_HIGH'    THEN CONCAT('Use of ', d.RD_USE + d.CO_USE, ' gal is over the limit against an average of ', CAST(d.AVG12 AS int), ' and the hourly record does not show it.')
                ELSE CONCAT('No usable reading. ', d.EST_RUN, ' estimates already running, ', d.EST_N, ' actual periods on file.') END,
           CASE d.DECISION
                WHEN 'H_FINAL'   THEN 'Read the removed meter in the contractor''s yard, then usp_FixOldFinal and usp_Rebuild.'
                WHEN 'H_CROSSED' THEN 'Check meter serial, display and radio number at both boxes. If crossed: usp_SwapRadios and usp_Rebuild.'
                WHEN 'H_HIGH'    THEN 'Check at the meter. If right: usp_FlagService with OK, then usp_Rebuild.'
                WHEN 'H_BACKWARD' THEN 'Correct the last bill in TapLedger, or read the meter.'
                WHEN 'H_BILLED'  THEN 'Correct the earlier bills in TapLedger and release the hold there. Later periods: usp_FlagService with OK.'
                WHEN 'H_NOEST'   THEN 'Read the meter by hand, then release the hold.'
                ELSE 'Correct the record, then usp_Rebuild.' END
      FROM #dec AS d
     WHERE d.DECISION LIKE 'H%'
    UNION ALL
    SELECT @BATCH_KEY, d.LOC_NO, 'EST', 'RD estimated',
           CONCAT('No reading within the rules. ', CASE WHEN d.READ_TS IS NULL THEN 'No radio reading this period.'
                  ELSE CONCAT('Last radio reading ', CONVERT(char(16), dbo.fn_ToLocal(d.READ_TS), 120), '.') END,
                  ' Estimated at ', CAST(ROUND(d.EST_AVG, 0) AS int), ' gal. Estimates running: ', d.EST_RUN + 1, '.'),
           CASE WHEN d.EST_RUN + 1 >= @MAX_EST THEN 'Must be read before the next close or it will be held.' ELSE 'Get the meter or radio reading again before the next close.' END
      FROM #dec AS d
     WHERE d.DECISION = 'E'
    UNION ALL
    SELECT @BATCH_KEY, d.LOC_NO, 'EARLIER', 'RD actual',
           CONCAT('Radio silent at the close. Last real reading ', CONVERT(char(16), dbo.fn_ToLocal(d.READ_TS), 120), ' used.'), 'Find out why the radio stopped.'
      FROM #dec AS d
     WHERE d.DECISION = 'A' AND d.SRC_CD = 'RADIO' AND d.READ_TS < DATEADD(HOUR, -6, @CLOSE_UTC)
    UNION ALL
    SELECT @BATCH_KEY, d.LOC_NO, 'HIGH', 'RD actual',
           CONCAT('Use of ', d.RD_USE + d.CO_USE, ' gal against an average of ', CAST(d.AVG12 AS int), '. The hourly record shows the water passed.'),
           'Tell the member within two working days.'
      FROM #dec AS d
     WHERE d.DECISION = 'A' AND d.RD_USE + d.CO_USE > @FACTOR * d.AVG12
    UNION ALL
    SELECT @BATCH_KEY, d.LOC_NO, 'REMOVED', 'RD actual',
           CONCAT('Meter removed after the close, ticket ', d.AFTER_TICKET, '. The removal reading closes the period.'), 'None. The change goes in the next batch.'
      FROM #dec AS d
     WHERE d.DECISION = 'A' AND d.SRC_CD = 'FINAL'
    UNION ALL
    SELECT @BATCH_KEY, d.LOC_NO, 'ROLLOVER', 'CO and RD',
           CONCAT('Old meter turned over: ', d.TL_PREV, ' to ', d.OLD_FINAL, ', ', d.CO_USE, ' gal.'), 'None.'
      FROM #dec AS d
     WHERE d.DECISION IN ('A', 'E') AND d.NOW_CNT = 1 AND d.OLD_FINAL < d.TL_PREV
    UNION ALL
    SELECT @BATCH_KEY, w.LOC_NO, 'MODEL', 'As decided',
           CONCAT('RegiLink has this meter as ', MIN(a.MODEL_CD), '; TapLedger has ', MIN(z.MODEL_CD), '. The batch uses TapLedger.'), 'Ask Sorrel to correct the model.'
      FROM #work AS w
      JOIN dbo.ASSIGNMENT AS a ON a.METER_SERIAL = SUBSTRING(w.BILL_SERIAL, 3, 10) AND a.ASSIGNED_TO IS NULL
      JOIN dbo.METER_SIZE AS z ON z.SIZE_CD = w.BILL_SIZE
     WHERE w.BILL_SERIAL LIKE 'SR%' AND a.MODEL_CD <> z.MODEL_CD
     GROUP BY w.LOC_NO
    UNION ALL
    -- rule C-8: water passing at an inactive service
    SELECT @BATCH_KEY, i.LOC_NO, 'INACTIVE', 'Not in batch',
           CONCAT('Inactive service used ', CAST(i.GAL AS int), ' gal in the period.'), 'Report to the association manager.'
      FROM (SELECT L.LOC_NO, (MAX(r.REG_COUNT) - MIN(r.REG_COUNT)) * MIN(z.GAL_PER_COUNT) AS GAL
              FROM [$(TapLedgerDb)].dbo.SVC_LOC AS L
              JOIN [$(TapLedgerDb)].dbo.MTR AS M ON M.CLIENT_CD = L.CLIENT_CD AND M.LOC_NO = L.LOC_NO AND M.STATUS = 'A'
              JOIN dbo.METER_SIZE AS z ON z.SIZE_CD = M.SIZE_CD
              JOIN dbo.ASSIGNMENT AS a ON COALESCE(a.FIX_SERIAL, a.METER_SERIAL) = SUBSTRING(M.SERIAL_NO, 3, 10)
              JOIN dbo.READING AS r ON r.RADIO_KEY = a.RADIO_KEY AND r.READ_TS >= a.ASSIGNED_FROM
                                   AND (a.ASSIGNED_TO IS NULL OR r.READ_TS < a.ASSIGNED_TO)
             WHERE L.CLIENT_CD = @CLIENT_CD AND L.STATUS = 'I' AND M.SERIAL_NO LIKE 'SR%'
               AND r.READ_TS > @OPEN_UTC AND r.READ_TS <= @CLOSE_UTC AND (r.QFLAG & 4) = 0
             GROUP BY L.LOC_NO) AS i
     WHERE i.GAL >= 20;
    COMMIT TRANSACTION;

    INSERT dbo.RUN_LOG (STEP_CD, CLIENT_CD, MSG)
    VALUES ('BUILD', @CLIENT_CD, CONCAT('Period ', @CYCLE, ': ', @LINES, ' lines, hash ', @HASH, '.'));
END;
GO

/* ---------------------------------------------------------------- 7. send a batch to TapLedger */
-- Checks the batch is fit to send, then writes the header and the lines. The TapLedger insert
-- trigger takes one line at a time, so the lines go one at a time, inside one transaction:
-- either the whole batch is in TapLedger or none of it is. It does not post.
CREATE OR ALTER PROCEDURE dbo.usp_SendBatch
    @BATCH_KEY int, @FORCE bit = 0
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @CLIENT_CD char(4), @CYCLE char(7), @CYCLE_DT date, @STATE varchar(8), @LINES int, @HASH numeric(14,0),
            @MIN_PCT int, @CLOSE_UTC datetime2(0), @LANDED datetime2(0), @SVC int, @ACTUAL int, @MISSING int,
            @TL_NO int, @LINE int, @ACT_LINES int, @ACT_HASH numeric(14,0), @MSG varchar(1000);

    SELECT @CLIENT_CD = CLIENT_CD, @CYCLE = CYCLE, @CYCLE_DT = CYCLE_DT, @STATE = STATE_CD, @LINES = EXP_LINES, @HASH = EXP_HASH
      FROM dbo.BATCH WHERE BATCH_KEY = @BATCH_KEY;
    IF @STATE IS NULL OR @STATE <> 'PREVIEW'
        THROW 50030, 'That batch is not waiting to be sent.', 1;

    IF @FORCE = 0
    BEGIN
        SELECT @MIN_PCT = MIN_ACTUAL_PCT FROM dbo.CLIENT WHERE CLIENT_CD = @CLIENT_CD;
        SELECT @LANDED = LAST_LANDED_UTC FROM dbo.PULL_STATE;
        SET @CLOSE_UTC = dbo.fn_ToUtc(DATEADD(DAY, 1, @CYCLE_DT));
        SELECT @SVC = SUM(CASE WHEN TRAN_CD IN ('RD', 'HD') THEN 1 ELSE 0 END),
               @ACTUAL = SUM(CASE WHEN TRAN_CD = 'RD' AND READ_CD = 'A' THEN 1 ELSE 0 END)
          FROM dbo.BATCH_LINE WHERE BATCH_KEY = @BATCH_KEY;
        -- a radio working on a meter TapLedger still has in stock, set before the close, not on the log
        SELECT @MISSING = COUNT(*)
          FROM dbo.ASSIGNMENT AS a
          JOIN [$(TapLedgerDb)].dbo.MTR AS M ON M.SERIAL_NO = CONCAT('SR', a.METER_SERIAL) AND M.CLIENT_CD = @CLIENT_CD AND M.STATUS = 'S'
         WHERE a.ASSIGNED_TO IS NULL AND a.ASSIGNED_FROM <= @CLOSE_UTC
           AND NOT EXISTS (SELECT 1 FROM dbo.CHANGEOUT AS c WHERE c.CLIENT_CD = @CLIENT_CD AND c.NEW_SERIAL = M.SERIAL_NO);

        IF @ACTUAL * 100 < @MIN_PCT * @SVC
            SET @MSG = CONCAT('Only ', @ACTUAL, ' of ', @SVC, ' services have an actual reading. Are the hand readings loaded?');
        IF @MISSING > 0
            SET @MSG = CONCAT(@MISSING, ' meters are set in RegiLink but not on the change-out log. Load the log with usp_LoadChangeouts.');
        IF @LANDED IS NULL OR @LANDED < DATEADD(DAY, 1, @CLOSE_UTC)
            SET @MSG = 'RegiLink has sent nothing since the day after the close. Check the agent.';
        IF @MSG IS NOT NULL
        BEGIN
            SET @MSG = CONCAT('Batch for ', @CLIENT_CD, ' ', @CYCLE, ' not sent. ', @MSG);
            THROW 50031, @MSG, 1;
        END;
    END;

    BEGIN TRY
        BEGIN TRANSACTION;
        INSERT [$(TapLedgerDb)].dbo.XREAD_HDR (CLIENT_CD, CYCLE, CYCLE_DT, SOURCE_CD, EXP_LINES, EXP_HASH)
        VALUES (@CLIENT_CD, @CYCLE, @CYCLE_DT, 'REGILINK', @LINES, @HASH);
        SET @TL_NO = CAST(SCOPE_IDENTITY() AS int);

        SET @LINE = 1;
        WHILE @LINE <= @LINES
        BEGIN
            INSERT [$(TapLedgerDb)].dbo.XREAD_IN
                   (BATCH_NO, LINE_NO, LOC_NO, TRAN_CD, SERIAL_NO, READ_DT, CUR_READ, READ_CD, NEW_SERIAL, NEW_START, SRC_REF)
            SELECT @TL_NO, LINE_NO, LOC_NO, TRAN_CD, SERIAL_NO, READ_DT, CUR_READ, READ_CD, NEW_SERIAL, NEW_START, SRC_REF
              FROM dbo.BATCH_LINE
             WHERE BATCH_KEY = @BATCH_KEY AND LINE_NO = @LINE;
            SET @LINE = @LINE + 1;
        END;

        SELECT @ACT_LINES = ACT_LINES, @ACT_HASH = ACT_HASH FROM [$(TapLedgerDb)].dbo.XREAD_HDR WHERE BATCH_NO = @TL_NO;
        IF @ACT_LINES <> @LINES OR @ACT_HASH <> @HASH
            THROW 50032, 'TapLedger counted different lines or a different hash. Nothing was sent.', 1;

        UPDATE dbo.BATCH SET STATE_CD = 'SENT', TL_BATCH_NO = @TL_NO, SENT_AT = SYSDATETIME() WHERE BATCH_KEY = @BATCH_KEY;
        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF XACT_STATE() <> 0
            ROLLBACK TRANSACTION;
        THROW;
    END CATCH;

    INSERT dbo.RUN_LOG (STEP_CD, CLIENT_CD, MSG)
    VALUES ('SEND', @CLIENT_CD, CONCAT('Period ', @CYCLE, ' is in TapLedger as batch ', @TL_NO, ', open for review. ', @LINES, ' lines, hash ', @HASH, '.'));
END;
GO

/* ---------------------------------------------------------------- 8. housekeeping */
-- Drops whole months once they are more than 36 months old, and packs the readings of last month.
CREATE OR ALTER PROCEDURE dbo.usp_Housekeep
    @TODAY date
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @KEEP datetime2(0), @LAST_MONTH date, @PACKED date, @PART int, @SQL nvarchar(400), @MB int;

    SET @KEEP = DATEADD(MONTH, -36, DATEFROMPARTS(YEAR(@TODAY), MONTH(@TODAY), 1));
    IF EXISTS (SELECT 1 FROM dbo.READING WHERE READ_TS < @KEEP)
    BEGIN
        SET @PART = $PARTITION.PF_READ_MONTH(DATEADD(SECOND, -1, @KEEP));
        SET @SQL = CONCAT(N'TRUNCATE TABLE dbo.READING WITH (PARTITIONS (1 TO ', @PART, N'));');
        EXEC sys.sp_executesql @SQL;
        INSERT dbo.RUN_LOG (STEP_CD, MSG) VALUES ('KEEP', CONCAT('Readings before ', CONVERT(char(10), @KEEP, 120), ' dropped (36 months kept).'));
    END;

    SET @LAST_MONTH = DATEADD(MONTH, -1, DATEFROMPARTS(YEAR(@TODAY), MONTH(@TODAY), 1));
    SELECT @PACKED = LAST_PACKED FROM dbo.PULL_STATE;
    IF DAY(@TODAY) >= 5 AND (@PACKED IS NULL OR @PACKED < @LAST_MONTH)
    BEGIN
        SET @PART = $PARTITION.PF_READ_MONTH(CAST(@LAST_MONTH AS datetime2(0)));
        SET @SQL = CONCAT(N'ALTER INDEX PK_READING ON dbo.READING REBUILD PARTITION = ', @PART, N' WITH (DATA_COMPRESSION = PAGE);');
        EXEC sys.sp_executesql @SQL;
        UPDATE dbo.PULL_STATE SET LAST_PACKED = @LAST_MONTH;
    END;

    SELECT @MB = SUM(size) / 128 FROM sys.database_files WHERE type = 0;
    IF @MB > 8500
        INSERT dbo.RUN_LOG (STEP_CD, MSG) VALUES ('KEEP', CONCAT('WARNING: bridge data file is ', @MB, ' MB. Express stops at 10240 MB.'));
END;
GO

/* ---------------------------------------------------------------- 9. the nightly run */
CREATE OR ALTER PROCEDURE dbo.usp_NightlyRun
    @TODAY date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @CLIENT_CD char(4), @DAY int, @AFTER int, @FIRST char(7), @MONTH1 date, @CYCLE_DT date, @CYCLE char(7),
            @KEY int, @LOCK int, @MSG varchar(1000), @FAILED varchar(1000);

    EXEC @LOCK = sys.sp_getapplock @Resource = N'BRIDGE_NIGHTLY', @LockMode = N'Exclusive', @LockOwner = N'Session', @LockTimeout = 0;
    IF @LOCK < 0
        THROW 50040, 'The bridge is already running.', 1;

    BEGIN TRY
        IF @TODAY IS NULL
            SET @TODAY = CAST(GETDATE() AS date);

        EXEC dbo.usp_PullReadings;

        SELECT @CLIENT_CD = MIN(CLIENT_CD) FROM dbo.CLIENT WHERE ACTIVE = 1;
        WHILE @CLIENT_CD IS NOT NULL
        BEGIN
            SELECT @DAY = CYCLE_DAY, @AFTER = SEND_DAYS_AFTER, @FIRST = FIRST_CYCLE FROM dbo.CLIENT WHERE CLIENT_CD = @CLIENT_CD;

            -- the latest period that has closed
            SET @MONTH1 = DATEFROMPARTS(YEAR(@TODAY), MONTH(@TODAY), 1);
            SET @CYCLE_DT = DATEADD(DAY, @DAY - 1, @MONTH1);
            IF @CYCLE_DT > EOMONTH(@MONTH1)
                SET @CYCLE_DT = EOMONTH(@MONTH1);
            IF @CYCLE_DT >= @TODAY
            BEGIN
                SET @MONTH1 = DATEADD(MONTH, -1, @MONTH1);
                SET @CYCLE_DT = DATEADD(DAY, @DAY - 1, @MONTH1);
                IF @CYCLE_DT > EOMONTH(@MONTH1)
                    SET @CYCLE_DT = EOMONTH(@MONTH1);
            END;
            SET @CYCLE = CONVERT(char(7), @CYCLE_DT, 126);

            -- Trouble with one association must not stop the next one. A period that is already in
            -- TapLedger, by this bridge or by hand, is left alone.
            IF @CYCLE >= @FIRST
               AND NOT EXISTS (SELECT 1 FROM dbo.BATCH WHERE CLIENT_CD = @CLIENT_CD AND CYCLE = @CYCLE AND STATE_CD = 'SENT')
               AND NOT EXISTS (SELECT 1 FROM [$(TapLedgerDb)].dbo.XREAD_HDR
                                WHERE CLIENT_CD = @CLIENT_CD AND CYCLE = @CYCLE AND STATUS IN ('O', 'P'))
            BEGIN
                BEGIN TRY
                    EXEC dbo.usp_BuildBatch @CLIENT_CD = @CLIENT_CD, @CYCLE_DT = @CYCLE_DT, @BATCH_KEY = @KEY OUTPUT;
                    IF @TODAY >= DATEADD(DAY, @AFTER, @CYCLE_DT)
                        EXEC dbo.usp_SendBatch @BATCH_KEY = @KEY;
                END TRY
                BEGIN CATCH
                    SET @MSG = ERROR_MESSAGE();
                    IF XACT_STATE() <> 0
                        ROLLBACK TRANSACTION;
                    INSERT dbo.RUN_LOG (STEP_CD, CLIENT_CD, MSG) VALUES ('ERROR', @CLIENT_CD, @MSG);
                    SET @FAILED = @MSG;
                END CATCH;
            END;

            SELECT @CLIENT_CD = MIN(CLIENT_CD) FROM dbo.CLIENT WHERE ACTIVE = 1 AND CLIENT_CD > @CLIENT_CD;
        END;

        EXEC dbo.usp_Housekeep @TODAY = @TODAY;
    END TRY
    BEGIN CATCH
        SET @MSG = ERROR_MESSAGE();
        IF XACT_STATE() <> 0
            ROLLBACK TRANSACTION;
        INSERT dbo.RUN_LOG (STEP_CD, MSG) VALUES ('ERROR', @MSG);
        SET @FAILED = @MSG;
    END CATCH;

    EXEC sys.sp_releaseapplock @Resource = N'BRIDGE_NIGHTLY', @LockOwner = N'Session';
    IF @FAILED IS NOT NULL
        THROW 50041, @FAILED, 1;       -- gives Task Scheduler a failed result
END;
GO

/* ---------------------------------------------------------------- 10. commands people use */
-- Totals, exceptions and recent log. EXEC dbo.usp_Report;   or @WITH_LINES = 1 for every line.
CREATE OR ALTER PROCEDURE dbo.usp_Report
    @CLIENT_CD char(4) = 'CBWA', @WITH_LINES bit = 0
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @KEY int;
    SELECT @KEY = MAX(BATCH_KEY) FROM dbo.BATCH WHERE CLIENT_CD = @CLIENT_CD AND STATE_CD IN ('PREVIEW', 'SENT');

    SELECT CLIENT_CD, CYCLE, STATE_CD, TL_BATCH_NO, EXP_LINES, EXP_HASH, SENT_AT FROM dbo.BATCH WHERE BATCH_KEY = @KEY;
    SELECT TRAN_CD, READ_CD, COUNT(*) AS LINES, SUM(CUR_READ) AS HASH_PART
      FROM dbo.BATCH_LINE WHERE BATCH_KEY = @KEY GROUP BY TRAN_CD, READ_CD ORDER BY TRAN_CD, READ_CD;
    SELECT LOC_NO, KIND, IN_BATCH, FOUND, NEXT_STEP FROM dbo.BATCH_EXCEPTION WHERE BATCH_KEY = @KEY ORDER BY KIND, LOC_NO;
    IF @WITH_LINES = 1
        SELECT LINE_NO, LOC_NO, TRAN_CD, SERIAL_NO, READ_DT, CUR_READ, READ_CD, NEW_SERIAL, NEW_START, SRC_REF, USE_GAL
          FROM dbo.BATCH_LINE WHERE BATCH_KEY = @KEY ORDER BY LINE_NO;
    SELECT LOG_AT, STEP_CD, CLIENT_CD, MSG FROM dbo.RUN_LOG WHERE LOG_AT >= DATEADD(DAY, -7, SYSDATETIME()) ORDER BY LOG_ID;
END;
GO

-- One service, one month, every hour. EXEC dbo.usp_ShowHours 'CBWA', '103-0630', '2026-02';
CREATE OR ALTER PROCEDURE dbo.usp_ShowHours
    @CLIENT_CD char(4), @LOC_NO char(8), @MONTH char(7)
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @D1 date, @FROM_UTC datetime2(0), @TO_UTC datetime2(0);
    SET @D1 = CAST(CONCAT(@MONTH, '-01') AS date);
    SET @FROM_UTC = dbo.fn_ToUtc(@D1);
    SET @TO_UTC = dbo.fn_ToUtc(DATEADD(MONTH, 1, @D1));

    SELECT dbo.fn_ToLocal(q.READ_TS) AS READ_AT, q.SERIAL_NO AS METER, q.ENDPOINT_ID AS RADIO,
           q.GALLONS AS REGISTER_GAL, q.GALLONS - q.BEFORE_GAL AS USED_GAL,
           CASE WHEN (q.QFLAG & 4) <> 0 THEN 'Filled in by RegiLink, not a reading' ELSE '' END AS NOTE
      FROM (SELECT r.READ_TS, m.SERIAL_NO, d.ENDPOINT_ID, r.QFLAG, r.REG_COUNT * z.GAL_PER_COUNT AS GALLONS,
                   LAG(r.REG_COUNT * z.GAL_PER_COUNT) OVER (PARTITION BY m.SERIAL_NO ORDER BY r.READ_TS) AS BEFORE_GAL
              FROM (SELECT M.SERIAL_NO, M.SIZE_CD
                      FROM [$(TapLedgerDb)].dbo.MTR AS M
                     WHERE M.CLIENT_CD = @CLIENT_CD AND M.SERIAL_NO LIKE 'SR%'
                       AND (M.LOC_NO = @LOC_NO
                            OR M.SERIAL_NO IN (SELECT NEW_SERIAL FROM dbo.CHANGEOUT WHERE CLIENT_CD = @CLIENT_CD AND LOC_NO = @LOC_NO))) AS m
              JOIN dbo.METER_SIZE AS z ON z.SIZE_CD = m.SIZE_CD
              JOIN dbo.ASSIGNMENT AS a ON COALESCE(a.FIX_SERIAL, a.METER_SERIAL) = SUBSTRING(m.SERIAL_NO, 3, 10)
              JOIN dbo.RADIO AS d ON d.RADIO_KEY = a.RADIO_KEY
              JOIN dbo.READING AS r ON r.RADIO_KEY = a.RADIO_KEY AND r.READ_TS >= a.ASSIGNED_FROM
                                   AND (a.ASSIGNED_TO IS NULL OR r.READ_TS < a.ASSIGNED_TO)
             WHERE r.READ_TS >= DATEADD(DAY, -1, @FROM_UTC) AND r.READ_TS < @TO_UTC
               AND NOT EXISTS (SELECT 1 FROM dbo.READING AS x
                                WHERE x.RADIO_KEY = r.RADIO_KEY AND x.READ_TS = r.READ_TS AND x.REV > r.REV)) AS q
     WHERE q.READ_TS >= @FROM_UTC
     ORDER BY q.READ_TS;
END;
GO

-- Field results. Enter them, then run usp_Rebuild.
-- Two radios crossed:   EXEC dbo.usp_SwapRadios 'CBWA', '104-0880', '104-0890', 'R. Morgan';
CREATE OR ALTER PROCEDURE dbo.usp_SwapRadios
    @CLIENT_CD char(4), @LOC_A char(8), @LOC_B char(8), @CHECKED_BY varchar(60)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @A varchar(10), @B varchar(10);
    SELECT @A = SUBSTRING(MAX(SERIAL_NO), 3, 10) FROM [$(TapLedgerDb)].dbo.MTR
     WHERE CLIENT_CD = @CLIENT_CD AND SERIAL_NO LIKE 'SR%' AND LOC_NO = @LOC_A AND STATUS = 'A';
    SELECT @B = SUBSTRING(MAX(SERIAL_NO), 3, 10) FROM [$(TapLedgerDb)].dbo.MTR
     WHERE CLIENT_CD = @CLIENT_CD AND SERIAL_NO LIKE 'SR%' AND LOC_NO = @LOC_B AND STATUS = 'A';
    IF @A IS NULL
        SELECT @A = SUBSTRING(MAX(NEW_SERIAL), 3, 10) FROM dbo.CHANGEOUT WHERE CLIENT_CD = @CLIENT_CD AND LOC_NO = @LOC_A;
    IF @B IS NULL
        SELECT @B = SUBSTRING(MAX(NEW_SERIAL), 3, 10) FROM dbo.CHANGEOUT WHERE CLIENT_CD = @CLIENT_CD AND LOC_NO = @LOC_B;
    IF @A IS NULL OR @B IS NULL
        THROW 50050, 'One of those services has no radio meter.', 1;
    IF EXISTS (SELECT 1 FROM dbo.ASSIGNMENT WHERE METER_SERIAL IN (@A, @B) AND FIX_SERIAL IS NOT NULL)
        THROW 50051, 'One of those radios has already been corrected.', 1;
    UPDATE dbo.ASSIGNMENT
       SET FIX_SERIAL = CASE WHEN METER_SERIAL = @A THEN @B ELSE @A END, FIX_BY = @CHECKED_BY, FIX_AT = SYSDATETIME()
     WHERE METER_SERIAL IN (@A, @B);
END;
GO

-- A removed meter read again:   EXEC dbo.usp_FixOldFinal 'CBWA', 'CB-0000', 123456, 'Saline Fork';
CREATE OR ALTER PROCEDURE dbo.usp_FixOldFinal
    @CLIENT_CD char(4), @TICKET varchar(12), @OLD_FINAL int, @CHECKED_BY varchar(60)
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE dbo.CHANGEOUT
       SET LOGGED_FINAL = COALESCE(LOGGED_FINAL, OLD_FINAL), OLD_FINAL = @OLD_FINAL, FIX_BY = @CHECKED_BY
     WHERE CLIENT_CD = @CLIENT_CD AND TICKET = @TICKET;
    IF @@ROWCOUNT = 0
        THROW 50052, 'No such ticket.', 1;
END;
GO

-- A single hand reading. @UNIT is DIALS (moving digits) or GAL (gallons off the display of a radio meter).
--     EXEC dbo.usp_AddHandRead 'CBWA', '103-0930', 'SR81400501', '2026-02-18 14:10', 1234.5, 'GAL';
CREATE OR ALTER PROCEDURE dbo.usp_AddHandRead
    @CLIENT_CD char(4), @LOC_NO char(8), @SERIAL_NO varchar(12), @READ_AT datetime2(0), @READING decimal(12,1), @UNIT varchar(5)
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @MULT int;
    SELECT @MULT = MULT FROM [$(TapLedgerDb)].dbo.MTR WHERE CLIENT_CD = @CLIENT_CD AND SERIAL_NO = @SERIAL_NO;
    IF @MULT IS NULL OR @UNIT NOT IN ('DIALS', 'GAL')
        THROW 50053, 'Meter not in TapLedger, or unit is not DIALS or GAL.', 1;
    INSERT dbo.HAND_READ (CLIENT_CD, LOC_NO, SERIAL_NO, READ_AT, DIALS)
    VALUES (@CLIENT_CD, @LOC_NO, @SERIAL_NO, @READ_AT, CAST(FLOOR(CASE WHEN @UNIT = 'GAL' THEN @READING / @MULT ELSE @READING END) AS int));
END;
GO

-- Hold one service, or pass one that has been checked:
--     EXEC dbo.usp_FlagService 'CBWA', '101-0340', '2026-02', 'OK', 'Old meter read in yard', 'R. Perry';
CREATE OR ALTER PROCEDURE dbo.usp_FlagService
    @CLIENT_CD char(4), @LOC_NO char(8), @CYCLE char(7), @ACTION_CD varchar(4), @REASON varchar(200), @SET_BY varchar(60)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    BEGIN TRANSACTION;
    DELETE FROM dbo.SERVICE_FLAG WHERE CLIENT_CD = @CLIENT_CD AND LOC_NO = @LOC_NO AND CYCLE = @CYCLE;
    INSERT dbo.SERVICE_FLAG (CLIENT_CD, LOC_NO, CYCLE, ACTION_CD, REASON, SET_BY)
    VALUES (@CLIENT_CD, @LOC_NO, @CYCLE, @ACTION_CD, @REASON, @SET_BY);
    COMMIT TRANSACTION;
END;
GO

-- Withdraw our open batch with XREAD_VOID, build it again and send it.
-- Works until the batch is posted.   EXEC dbo.usp_Rebuild 'CBWA', '2026-02-15';
CREATE OR ALTER PROCEDURE dbo.usp_Rebuild
    @CLIENT_CD char(4), @CYCLE_DT date
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @CYCLE char(7), @TL_NO int, @KEY int;
    SET @CYCLE = CONVERT(char(7), @CYCLE_DT, 126);
    IF EXISTS (SELECT 1 FROM [$(TapLedgerDb)].dbo.XREAD_HDR WHERE CLIENT_CD = @CLIENT_CD AND CYCLE = @CYCLE AND STATUS = 'P')
        THROW 50060, 'That period is already posted. Correct it in the billing screens.', 1;
    SELECT @TL_NO = BATCH_NO FROM [$(TapLedgerDb)].dbo.XREAD_HDR WHERE CLIENT_CD = @CLIENT_CD AND CYCLE = @CYCLE AND STATUS = 'O';

    EXEC dbo.usp_PullReadings;
    EXEC dbo.usp_BuildBatch @CLIENT_CD = @CLIENT_CD, @CYCLE_DT = @CYCLE_DT, @BATCH_KEY = @KEY OUTPUT;
    IF @TL_NO IS NOT NULL
        EXEC [$(TapLedgerDb)].dbo.XREAD_VOID @BATCH_NO = @TL_NO;
    UPDATE dbo.BATCH SET STATE_CD = 'REPLACED' WHERE CLIENT_CD = @CLIENT_CD AND CYCLE = @CYCLE AND STATE_CD = 'SENT';
    EXEC dbo.usp_SendBatch @BATCH_KEY = @KEY;
    EXEC dbo.usp_Report @CLIENT_CD = @CLIENT_CD;
END;
GO

/* Monthly files. Save the log or the hand readings as CSV on the server, then run, as sysadmin:
       EXEC dbo.usp_LoadChangeouts 'CBWA', 'D:\PCB\changeout_log.csv';
       EXEC dbo.usp_LoadHandReads  'CBWA', 'D:\PCB\handheld_reads_2026-03.csv';
   Both take the whole file each time and add only what is new. Columns as in the February files. */
CREATE OR ALTER PROCEDURE dbo.usp_LoadChangeouts
    @CLIENT_CD char(4), @FILE nvarchar(260)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @SQL nvarchar(1000), @N int, @BAD int, @MSG varchar(200);
    CREATE TABLE #f (TICKET varchar(400) COLLATE DATABASE_DEFAULT NULL, CHANGE_DT varchar(400) COLLATE DATABASE_DEFAULT NULL,
        CHANGE_TM varchar(400) COLLATE DATABASE_DEFAULT NULL, CREW varchar(400) COLLATE DATABASE_DEFAULT NULL,
        LOC_NO varchar(400) COLLATE DATABASE_DEFAULT NULL, ADDR varchar(400) COLLATE DATABASE_DEFAULT NULL,
        OLD_SERIAL varchar(400) COLLATE DATABASE_DEFAULT NULL, OLD_FINAL varchar(400) COLLATE DATABASE_DEFAULT NULL,
        NEW_SERIAL varchar(400) COLLATE DATABASE_DEFAULT NULL, MODEL varchar(400) COLLATE DATABASE_DEFAULT NULL,
        RADIO_ID varchar(400) COLLATE DATABASE_DEFAULT NULL, NEW_START varchar(400) COLLATE DATABASE_DEFAULT NULL,
        REMARKS varchar(400) COLLATE DATABASE_DEFAULT NULL);
    -- Excel on Windows ends rows with CR LF; other programs with LF alone. Try the first, then the second.
    SET @SQL = CONCAT(N'BULK INSERT #f FROM ''', REPLACE(@FILE, N'''', N''''''), N''' WITH (FORMAT = ''CSV'', ROWTERMINATOR = ''0x0d0a'');');
    BEGIN TRY
        EXEC sys.sp_executesql @SQL;
    END TRY
    BEGIN CATCH
        DELETE FROM #f;
    END CATCH;
    IF NOT EXISTS (SELECT 1 FROM #f WHERE LOC_NO LIKE '[0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]')
    BEGIN
        DELETE FROM #f;
        SET @SQL = REPLACE(@SQL, N'0x0d0a', N'0x0a');
        EXEC sys.sp_executesql @SQL;
    END;

    -- title and heading rows fall out here: their location is not nnn-nnnn
    DELETE FROM #f WHERE LOC_NO IS NULL OR LOC_NO NOT LIKE '[0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]';
    SELECT @N = COUNT(*),
           @BAD = SUM(CASE WHEN TRY_CONVERT(date, CHANGE_DT) IS NULL OR TRY_CONVERT(int, REPLACE(OLD_FINAL, ',', '')) IS NULL
                             OR TRY_CONVERT(decimal(10,1), REPLACE(NEW_START, ',', '')) IS NULL THEN 1 ELSE 0 END)
      FROM #f;
    IF @N = 0 OR @BAD > 0
    BEGIN
        SET @MSG = CONCAT('Nothing loaded. Rows found: ', @N, '. Rows with a date or number that cannot be read: ', COALESCE(@BAD, 0), '.');
        THROW 50070, @MSG, 1;
    END;

    INSERT dbo.CHANGEOUT (CLIENT_CD, TICKET, CHANGE_DT, LOC_NO, OLD_SERIAL, OLD_FINAL, NEW_SERIAL, NEW_START_GAL, RADIO_ID)
    SELECT @CLIENT_CD, f.TICKET, TRY_CONVERT(date, f.CHANGE_DT), f.LOC_NO, f.OLD_SERIAL, TRY_CONVERT(int, REPLACE(f.OLD_FINAL, ',', '')),
           REPLACE(f.NEW_SERIAL, '-', ''), TRY_CONVERT(decimal(10,1), REPLACE(f.NEW_START, ',', '')), RIGHT(CONCAT('0000000000', f.RADIO_ID), 10)
      FROM #f AS f
     WHERE NOT EXISTS (SELECT 1 FROM dbo.CHANGEOUT AS c WHERE c.CLIENT_CD = @CLIENT_CD AND c.TICKET = f.TICKET);
    SET @N = @@ROWCOUNT;
    INSERT dbo.RUN_LOG (STEP_CD, CLIENT_CD, MSG) VALUES ('LOAD', @CLIENT_CD, CONCAT(@N, ' change-outs added.'));
    SELECT @N AS CHANGEOUTS_ADDED;
END;
GO
CREATE OR ALTER PROCEDURE dbo.usp_LoadHandReads
    @CLIENT_CD char(4), @FILE nvarchar(260)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @SQL nvarchar(1000), @N int, @BAD int, @MSG varchar(200);
    CREATE TABLE #f (LOC_NO varchar(400) COLLATE DATABASE_DEFAULT NULL, SERIAL_NO varchar(400) COLLATE DATABASE_DEFAULT NULL,
        READ_TIME varchar(400) COLLATE DATABASE_DEFAULT NULL, DIALS varchar(400) COLLATE DATABASE_DEFAULT NULL,
        SKIP_REASON varchar(400) COLLATE DATABASE_DEFAULT NULL);
    SET @SQL = CONCAT(N'BULK INSERT #f FROM ''', REPLACE(@FILE, N'''', N''''''), N''' WITH (FORMAT = ''CSV'', ROWTERMINATOR = ''0x0a'');');
    EXEC sys.sp_executesql @SQL;

    DELETE FROM #f WHERE LOC_NO IS NULL OR LOC_NO NOT LIKE '[0-9][0-9][0-9]-[0-9][0-9][0-9][0-9]';
    SELECT @N = COUNT(*),
           @BAD = SUM(CASE WHEN TRY_CONVERT(datetime2(0), READ_TIME) IS NULL
                             OR (NULLIF(DIALS, '') IS NOT NULL AND TRY_CONVERT(int, DIALS) IS NULL) THEN 1 ELSE 0 END)
      FROM #f;
    IF @N = 0 OR @BAD > 0
    BEGIN
        SET @MSG = CONCAT('Nothing loaded. Rows found: ', @N, '. Rows with a time or reading that cannot be read: ', COALESCE(@BAD, 0), '.');
        THROW 50071, @MSG, 1;
    END;

    INSERT dbo.HAND_READ (CLIENT_CD, LOC_NO, SERIAL_NO, READ_AT, DIALS, SKIP_REASON)
    SELECT @CLIENT_CD, f.LOC_NO, f.SERIAL_NO, TRY_CONVERT(datetime2(0), f.READ_TIME), TRY_CONVERT(int, NULLIF(f.DIALS, '')),
           NULLIF(REPLACE(f.SKIP_REASON, CHAR(13), ''), '')
      FROM #f AS f
     WHERE NOT EXISTS (SELECT 1 FROM dbo.HAND_READ AS h
                        WHERE h.CLIENT_CD = @CLIENT_CD AND h.SERIAL_NO = f.SERIAL_NO AND h.READ_AT = TRY_CONVERT(datetime2(0), f.READ_TIME));
    SET @N = @@ROWCOUNT;
    INSERT dbo.RUN_LOG (STEP_CD, CLIENT_CD, MSG) VALUES ('LOAD', @CLIENT_CD, CONCAT(@N, ' hand readings added.'));
    SELECT @N AS HAND_READINGS_ADDED;
END;
GO

/* ---------------------------------------------------------------- 11. February 2026 files, CBWA */
-- Saline Fork log, job 25-118, tickets dated 16 January to 17 February 2026. Earlier changes are
-- already in TapLedger.
CREATE TABLE #co (TICKET varchar(12) COLLATE DATABASE_DEFAULT, CHANGE_DT date, LOC_NO char(8) COLLATE DATABASE_DEFAULT,
    OLD_SERIAL varchar(12) COLLATE DATABASE_DEFAULT, OLD_FINAL int, NEW_SERIAL varchar(12) COLLATE DATABASE_DEFAULT,
    NEW_START_GAL decimal(10,1), RADIO_ID varchar(10) COLLATE DATABASE_DEFAULT);
INSERT #co (TICKET, CHANGE_DT, LOC_NO, OLD_SERIAL, OLD_FINAL, NEW_SERIAL, NEW_START_GAL, RADIO_ID) VALUES
('CB-3380', '20260116', '101-0060', 'B9790627', 644421, 'SR81401898', 5.1, '0140895550'),
('CB-3381', '20260116', '101-0070', 'H7340041', 460660, 'SR81401902', 0.4, '0148147412'),
('CB-3382', '20260116', '101-0120', 'B7362870', 606548, 'SR81401906', 8.6, '0149702279'),
('CB-3383', '20260116', '101-0170', 'B4026474', 441885, 'SR81401914', 7.3, '0145668150'),
('CB-3384', '20260116', '101-0280', 'H7193033', 694931, 'SR81401918', 9.6, '0144592327'),
('CB-3385', '20260116', '101-0290', 'B6282835', 251532, 'SR81401919', 5.8, '0142815500'),
('CB-3386', '20260116', '101-0330', 'B9149452', 164141, 'SR81401920', 5.7, '0140177378'),
('CB-3387', '20260116', '101-0340', 'N9562513', 103419, 'SR81401923', 7.9, '0144245186'),
('CB-3388', '20260116', '101-0350', 'B7189995', 695474, 'SR81401927', 1.1, '0149743574'),
('CB-3389', '20260119', '101-0360', 'B7799062', 279963, 'SR81401928', 6.2, '0143707735'),
('CB-3390', '20260119', '101-0380', 'B3262760', 131575, 'SR81401934', 5.3, '0144644690'),
('CB-3391', '20260119', '101-0460', 'H9542051', 136262, 'SR81401939', 6.5, '0148749416'),
('CB-3392', '20260119', '101-0510', 'B8967759', 193168, 'SR81401940', 23.0, '0146559344'),
('CB-3393', '20260119', '101-0540', 'H6762283', 772324, 'SR81401942', 8.6, '0140906088'),
('CB-3394', '20260119', '101-0560', 'N6515210', 541708, 'SR81401945', 43.0, '0140679552'),
('CB-3395', '20260119', '101-0580', 'B8589640', 237085, 'SR81401953', 9.2, '0146883922'),
('CB-3396', '20260119', '101-0610', 'N3788385', 123551, 'SR81401961', 2.0, '0147336309'),
('CB-3397', '20260119', '101-0620', 'B6421110', 556821, 'SR81401965', 0.9, '0142572135'),
('CB-3398', '20260119', '101-0650', 'N7116955', 580243, 'SR81401967', 3.0, '0142043173'),
('CB-3399', '20260120', '101-0660', 'N3449707', 279552, 'SR81401974', 5.3, '0143981292'),
('CB-3400', '20260120', '101-0670', 'H5840940', 809594, 'SR81401977', 0.3, '0146519566'),
('CB-3401', '20260120', '101-0690', 'B9794442', 175593, 'SR81401981', 7.4, '0143359823'),
('CB-3402', '20260120', '101-0720', 'B6411612', 200462, 'SR81401989', 2.8, '0142984224'),
('CB-3403', '20260120', '101-0760', 'B8612973', 183635, 'SR81401993', 2.1, '0142487661'),
('CB-3404', '20260120', '101-0770', 'B4697608', 289394, 'SR81401998', 150.0, '0144317152'),
('CB-3405', '20260120', '101-0790', 'H4137008', 152056, 'SR81402005', 8.1, '0142442527'),
('CB-3406', '20260120', '101-0850', 'H7897731', 637545, 'SR81402011', 1.1, '0143908971'),
('CB-3407', '20260120', '101-0900', 'B5000178', 427933, 'SR81402018', 4.5, '0145542536'),
('CB-3408', '20260121', '101-0980', 'B6524245', 298758, 'SR81402019', 1.8, '0144384703'),
('CB-3409', '20260121', '101-0990', 'B7521920', 478724, 'SR81402027', 7.8, '0143818909'),
('CB-3410', '20260121', '102-0020', 'B4521294', 651497, 'SR81402030', 3.0, '0146925065'),
('CB-3411', '20260121', '102-0030', 'B9717418', 216283, 'SR81402034', 9.4, '0146831411'),
('CB-3412', '20260121', '102-0050', 'N6358990', 590749, 'SR81402038', 2.9, '0141424929'),
('CB-3413', '20260121', '102-0070', 'N9055678', 341427, 'SR81402040', 6.1, '0140442155'),
('CB-3414', '20260121', '102-0160', 'H4105832', 768469, 'SR81402043', 3.7, '0145112693'),
('CB-3415', '20260121', '102-0170', 'H4374204', 417178, 'SR81402048', 6.5, '0149699195'),
('CB-3416', '20260121', '102-0180', 'B6192050', 665139, 'SR81402052', 7.1, '0147145446'),
('CB-3417', '20260121', '102-0190', 'H7258503', 172373, 'SR81402059', 9.3, '0142697886'),
('CB-3418', '20260121', '105-0270', 'N3776321', 307916, 'SR81402066', 3.7, '0140486304'),
('CB-3419', '20260122', '102-0200', 'H8396241', 98867, 'SR81402072', 2.4, '0145926699'),
('CB-3420', '20260122', '102-0220', 'N7758494', 248366, 'SR81402079', 4.9, '0147037172'),
('CB-3421', '20260122', '102-0430', 'N9572561', 102794, 'SR81402082', 6.1, '0142758266'),
('CB-3422', '20260122', '102-0440', 'N6824737', 344895, 'SR81402086', 1.2, '0142670369'),
('CB-3423', '20260122', '102-0470', 'N4982621', 664805, 'SR81402094', 0.3, '0141834562'),
('CB-3424', '20260122', '102-0650', 'N3618513', 480355, 'SR81402097', 14.0, '0141612083'),
('CB-3425', '20260122', '102-0690', 'N3541141', 770706, 'SR81402098', 3.1, '0143844196'),
('CB-3426', '20260122', '102-0790', 'N5175417', 2, 'SR81402099', 6.6, '0141990900'),
('CB-3427', '20260122', '103-0040', 'H5483610', 206341, 'SR81402104', 3.5, '0141234011'),
('CB-3428', '20260123', '103-0130', 'H4941074', 232552, 'SR81402110', 5.2, '0145668215'),
('CB-3429', '20260123', '103-0170', 'B6515644', 505894, 'SR81402112', 9.2, '0149368214'),
('CB-3430', '20260123', '103-0180', 'H7857072', 582775, 'SR81402120', 4.9, '0147516269'),
('CB-3431', '20260123', '103-0200', 'B7638920', 182836, 'SR81402124', 3.3, '0142397535'),
('CB-3432', '20260123', '103-0240', 'B6374994', 391518, 'SR81402126', 59.0, '0140647409'),
('CB-3433', '20260123', '103-0290', 'N3695256', 769657, 'SR81402132', 6.5, '0147986593'),
('CB-3434', '20260123', '103-0360', 'H5534018', 439602, 'SR81402135', 9.4, '0149617816'),
('CB-3435', '20260123', '103-0370', 'B4532210', 746684, 'SR81402142', 59.0, '0148608845'),
('CB-3436', '20260123', '103-0490', 'N4031381', 96870, 'SR81402144', 28.0, '0144918569'),
('CB-3437', '20260128', '103-0580', 'H5451284', 157095, 'SR81402151', 6.3, '0143009533'),
('CB-3438', '20260128', '103-0590', 'N7965902', 405114, 'SR81402154', 7.3, '0142937391'),
('CB-3439', '20260128', '103-0600', 'N6499957', 167509, 'SR81402156', 5.7, '0145777026'),
('CB-3440', '20260128', '103-0640', 'N6783386', 312152, 'SR81402158', 3.7, '0145753758'),
('CB-3441', '20260128', '103-0650', 'N8467677', 185998, 'SR81402164', 5.7, '0149393291'),
('CB-3442', '20260128', '103-0710', 'N7663568', 674199, 'SR81402167', 0.4, '0148182457'),
('CB-3443', '20260128', '103-0730', 'H8260752', 512181, 'SR81402172', 8.5, '0140773406'),
('CB-3444', '20260128', '103-0750', 'N7053253', 402477, 'SR81402176', 5.2, '0142422134'),
('CB-3445', '20260128', '103-0760', 'B6247059', 123813, 'SR81402180', 2.5, '0148066506'),
('CB-3446', '20260128', '103-0780', 'H6843676', 250275, 'SR81402181', 9.3, '0143003496'),
('CB-3447', '20260128', '104-0880', 'B5344844', 800686, 'SR81402189', 6.2, '0146780627'),
('CB-3448', '20260128', '104-0890', 'N8378143', 230123, 'SR81402194', 1.4, '0144987073'),
('CB-3449', '20260129', '103-0810', 'N3607287', 530842, 'SR81402201', 140.0, '0140248613'),
('CB-3450', '20260129', '103-0830', 'N6532555', 434018, 'SR81402206', 8.2, '0146159386'),
('CB-3451', '20260129', '103-0850', 'N4092956', 222655, 'SR81402209', 5.1, '0147433436'),
('CB-3452', '20260129', '103-0880', 'H9289114', 297967, 'SR81402211', 7.9, '0148130328'),
('CB-3453', '20260129', '103-0890', 'B5906054', 766752, 'SR81402216', 2.4, '0145516094'),
('CB-3454', '20260129', '103-0910', 'N7506932', 376475, 'SR81402220', 9.4, '0148343612'),
('CB-3455', '20260129', '104-0030', 'B4055246', 429899, 'SR81402221', 5.4, '0148906642'),
('CB-3456', '20260129', '104-0080', 'H9218876', 630864, 'SR81402225', 3.1, '0147983489'),
('CB-3457', '20260129', '104-0100', 'B4887808', 658662, 'SR81402229', 1.6, '0141384988'),
('CB-3458', '20260130', '101-0010', 'B6265776', 163930, 'SR81402235', 50.0, '0146069720'),
('CB-3459', '20260130', '102-0360', 'N5889860', 616481, 'SR81402237', 53.0, '0141351628'),
('CB-3460', '20260130', '103-0870', 'N5277055', 623994, 'SR81402240', 20.0, '0149322489'),
('CB-3461', '20260130', '104-0150', 'H8810642', 758269, 'SR81402247', 51.0, '0144891571'),
('CB-3462', '20260130', '104-0200', 'N8536363', 686114, 'SR81402250', 1.0, '0142843839'),
('CB-3463', '20260130', '104-0210', 'B5420256', 166975, 'SR81402255', 2.4, '0146293263'),
('CB-3464', '20260130', '104-0220', 'N4680572', 762206, 'SR81402262', 7.1, '0148838604'),
('CB-3465', '20260130', '104-0250', 'H9134074', 777076, 'SR81402268', 14.0, '0142361864'),
('CB-3466', '20260130', '104-0270', 'N5813653', 781921, 'SR81402274', 9.7, '0141867323'),
('CB-3467', '20260130', '104-0300', 'H4424151', 533801, 'SR81402280', 5.3, '0149465545'),
('CB-3468', '20260130', '104-0330', 'B7648963', 190065, 'SR81402285', 5.1, '0146736054'),
('CB-3469', '20260130', '104-0380', 'N5561207', 593713, 'SR81402291', 7.0, '0142960297'),
('CB-3470', '20260130', '104-1240', 'H7880437', 673321, 'SR81402292', 57.0, '0145028440'),
('CB-3471', '20260130', '105-0050', 'B7137599', 491887, 'SR81402294', 53.0, '0142356720'),
('CB-3472', '20260130', '106-0230', 'N9189735', 792534, 'SR81402296', 55.0, '0145372714'),
('CB-3473', '20260202', '104-0390', 'H4223783', 522178, 'SR81402301', 0.6, '0147659089'),
('CB-3474', '20260202', '104-0430', 'B6241164', 237553, 'SR81402309', 0.4, '0148709092'),
('CB-3475', '20260202', '104-0490', 'N4772461', 230940, 'SR81402313', 7.7, '0147905481'),
('CB-3476', '20260202', '104-0570', 'N3702170', 305883, 'SR81402317', 6.5, '0142088210'),
('CB-3477', '20260202', '104-0610', 'H3498574', 266479, 'SR81402320', 9.6, '0148390748'),
('CB-3478', '20260202', '104-0630', 'B6420284', 689492, 'SR81402322', 2.8, '0147248995'),
('CB-3479', '20260202', '104-0640', 'N3954878', 393053, 'SR81402329', 9.4, '0146367443'),
('CB-3480', '20260202', '104-0660', 'H7184287', 808757, 'SR81402334', 9.3, '0146360418'),
('CB-3481', '20260202', '104-0700', 'H4848439', 686085, 'SR81402336', 9.2, '0147631140'),
('CB-3482', '20260202', '104-0760', 'N8838503', 497309, 'SR81402343', 4.8, '0146710866'),
('CB-3483', '20260203', '104-0790', 'N7752208', 725847, 'SR81402346', 1.4, '0142466352'),
('CB-3484', '20260203', '104-0860', 'N6339589', 184838, 'SR81402351', 4.1, '0141374755'),
('CB-3485', '20260203', '104-0870', 'H9693550', 568882, 'SR81402356', 1.4, '0146183581'),
('CB-3486', '20260203', '104-0900', 'B5254067', 597179, 'SR81402360', 2.0, '0146052717'),
('CB-3487', '20260203', '104-0960', 'H4480869', 629219, 'SR81402365', 2.2, '0147919935'),
('CB-3488', '20260203', '104-1010', 'B8513428', 771916, 'SR81402367', 8.2, '0143943403'),
('CB-3489', '20260203', '104-1020', 'B8634418', 676778, 'SR81402373', 3.3, '0146864065'),
('CB-3490', '20260203', '105-0280', 'B4353084', 556767, 'SR81402380', 0.9, '0145534899'),
('CB-3491', '20260204', '104-1090', 'N8065862', 643517, 'SR81402386', 7.8, '0142666409'),
('CB-3492', '20260204', '104-1110', 'B6948117', 408443, 'SR81402391', 9.2, '0147781537'),
('CB-3493', '20260204', '104-1120', 'N3662790', 276376, 'SR81402398', 7.3, '0149174426'),
('CB-3494', '20260204', '104-1140', 'H8170902', 715213, 'SR81402405', 3.3, '0149408058'),
('CB-3495', '20260204', '104-1170', 'B6618577', 524112, 'SR81402407', 6.9, '0140598038'),
('CB-3496', '20260204', '104-1180', 'N9312783', 568534, 'SR81402411', 7.2, '0143886460'),
('CB-3497', '20260204', '104-1190', 'N5723497', 308405, 'SR81402416', 2.1, '0140310266'),
('CB-3498', '20260204', '104-1200', 'N3958860', 400818, 'SR81402417', 1.4, '0147381966'),
('CB-3499', '20260205', '105-0150', 'H9890968', 445122, 'SR81402423', 2.3, '0147637888'),
('CB-3500', '20260205', '105-0170', 'H6925665', 669216, 'SR81402430', 2.9, '0142878886'),
('CB-3501', '20260205', '105-0220', 'N6131570', 714616, 'SR81402432', 50.0, '0144098530'),
('CB-3502', '20260205', '105-0320', 'B3279489', 365976, 'SR81402438', 1.5, '0144659496'),
('CB-3503', '20260205', '105-0350', 'N7939534', 243649, 'SR81402439', 5.7, '0142844212'),
('CB-3504', '20260205', '105-0390', 'N4783671', 261246, 'SR81402445', 0.4, '0143689285'),
('CB-3505', '20260205', '105-0430', 'H6816998', 406303, 'SR81402450', 5.1, '0144510952'),
('CB-3506', '20260205', '105-0440', 'H4427523', 352574, 'SR81402458', 9.5, '0149573402'),
('CB-3507', '20260206', '105-0480', 'N6966742', 409511, 'SR81402460', 7.5, '0145742221'),
('CB-3508', '20260206', '105-0500', 'B4970988', 407678, 'SR81402462', 8.0, '0144320543'),
('CB-3509', '20260206', '105-0550', 'H5800193', 770857, 'SR81402469', 3.1, '0148709241'),
('CB-3510', '20260206', '105-0620', 'H4009295', 569733, 'SR81402476', 3.3, '0142992081'),
('CB-3511', '20260206', '105-0700', 'H8778488', 392518, 'SR81402484', 7.8, '0148794623'),
('CB-3512', '20260206', '105-0710', 'H3660461', 801369, 'SR81402486', 7.6, '0141582189'),
('CB-3513', '20260206', '105-0750', 'B8329129', 292962, 'SR81402489', 180.0, '0144959135'),
('CB-3514', '20260206', '105-0780', 'B6255059', 227125, 'SR81402497', 2.6, '0140302258'),
('CB-3515', '20260206', '105-0850', 'B4084367', 95110, 'SR81402504', 5.4, '0143871489'),
('CB-3516', '20260209', '105-0860', 'B6711570', 92714, 'SR81402508', 1.1, '0143174940'),
('CB-3517', '20260209', '105-0900', 'N3408627', 351243, 'SR81402511', 1.7, '0147810360'),
('CB-3518', '20260209', '105-0910', 'N8631059', 84926, 'SR81402517', 47.0, '0145640054'),
('CB-3519', '20260209', '105-0920', 'N6853366', 336898, 'SR81402522', 6.4, '0149390840'),
('CB-3520', '20260209', '105-0940', 'N5631340', 177123, 'SR81402528', 3.1, '0147408925'),
('CB-3521', '20260209', '105-0960', 'H4260647', 788542, 'SR81402533', 9.4, '0141940048'),
('CB-3522', '20260209', '105-1000', 'N9870002', 655375, 'SR81402536', 5.5, '0145991538'),
('CB-3523', '20260209', '105-1050', 'N4458587', 362911, 'SR81402544', 5.8, '0145415204'),
('CB-3524', '20260209', '105-1070', 'B3464844', 596940, 'SR81402546', 1.1, '0145102841'),
('CB-3525', '20260209', '105-1090', 'H5113816', 644901, 'SR81402549', 2.8, '0141998466'),
('CB-3526', '20260210', '105-1100', 'B4805439', 448457, 'SR81402553', 0.6, '0140719355'),
('CB-3527', '20260210', '106-0030', 'H3853434', 366773, 'SR81402557', 0.4, '0145899248'),
('CB-3528', '20260210', '106-0040', 'N7762072', 734513, 'SR81402559', 7.1, '0141923137'),
('CB-3529', '20260210', '106-0050', 'B8530898', 624974, 'SR81402565', 200.0, '0146484219'),
('CB-3530', '20260210', '106-0160', 'B4789820', 418162, 'SR81402567', 3.1, '0148198041'),
('CB-3531', '20260210', '106-0190', 'B7816039', 518020, 'SR81402568', 110.0, '0145497653'),
('CB-3532', '20260210', '106-0200', 'H3129532', 466872, 'SR81402573', 9.7, '0140065849'),
('CB-3533', '20260210', '106-0220', 'H9452004', 360978, 'SR81402581', 7.7, '0141797973'),
('CB-3534', '20260210', '106-0250', 'H5147608', 789072, 'SR81402583', 2.2, '0149999609'),
('CB-3535', '20260211', '106-0260', 'B8652263', 274819, 'SR81402591', 8.9, '0142524811'),
('CB-3536', '20260211', '106-0270', 'N7328451', 398343, 'SR81402592', 2.4, '0145547623'),
('CB-3537', '20260211', '106-0340', 'N8216731', 488687, 'SR81402595', 8.2, '0143645568'),
('CB-3538', '20260211', '106-0380', 'H5425854', 86475, 'SR81402600', 7.3, '0142496049'),
('CB-3539', '20260211', '106-0400', 'B3149575', 736317, 'SR81402604', 8.4, '0142377981'),
('CB-3540', '20260211', '106-0470', 'N9833551', 276742, 'SR81402607', 6.0, '0145544296'),
('CB-3541', '20260211', '106-0500', 'B3343329', 559746, 'SR81402614', 5.7, '0146339305'),
('CB-3542', '20260211', '106-0520', 'H9752243', 387364, 'SR81402619', 6.0, '0141057070'),
('CB-3543', '20260211', '106-0530', 'N4873982', 357827, 'SR81402626', 8.5, '0141498451'),
('CB-3544', '20260212', '106-0540', 'N3309214', 209974, 'SR81402632', 2.0, '0144336676'),
('CB-3545', '20260212', '106-0570', 'B4672292', 744708, 'SR81402635', 4.1, '0143859179'),
('CB-3546', '20260212', '106-0580', 'H9876558', 616505, 'SR81402640', 5.5, '0147595037'),
('CB-3547', '20260212', '106-0590', 'N5409604', 665966, 'SR81402642', 5.3, '0149774772'),
('CB-3548', '20260212', '106-0600', 'N7878080', 484860, 'SR81402650', 40.0, '0145601124'),
('CB-3549', '20260212', '106-0610', 'N9055968', 567829, 'SR81402658', 5.5, '0144554095'),
('CB-3550', '20260212', '106-0680', 'N5050346', 285932, 'SR81402661', 9.7, '0140593584'),
('CB-3551', '20260212', '106-0710', 'B4024713', 745734, 'SR81402669', 7.2, '0144256430'),
('CB-3552', '20260212', '106-0800', 'B3179084', 794481, 'SR81402672', 1.3, '0144066184'),
('CB-3553', '20260212', '106-0890', 'H6273649', 505672, 'SR81402677', 6.1, '0146884951'),
('CB-3554', '20260213', '106-1010', 'N4167646', 190274, 'SR81402682', 2.8, '0142553965'),
('CB-3555', '20260213', '107-0030', 'N7069219', 464011, 'SR81402690', 42.0, '0146632305'),
('CB-3556', '20260213', '107-0050', 'N6287962', 132672, 'SR81402692', 4.6, '0141191999'),
('CB-3557', '20260213', '107-0080', 'B5333149', 588157, 'SR81402693', 3.3, '0148339959'),
('CB-3558', '20260213', '107-0090', 'N9029768', 366930, 'SR81402696', 1.1, '0147743256'),
('CB-3559', '20260213', '107-0100', 'B4744765', 218247, 'SR81402702', 1.4, '0145617510'),
('CB-3560', '20260213', '107-0170', 'B3175335', 491517, 'SR81402705', 6.4, '0149258381'),
('CB-3561', '20260213', '107-0180', 'H8215406', 467471, 'SR81402711', 2.9, '0146486468'),
('CB-3562', '20260213', '107-0190', 'H5437589', 703054, 'SR81402719', 2.8, '0140327813'),
('CB-3563', '20260216', '101-0250', 'B5904185', 337459, 'SR81402727', 8.0, '0141222805'),
('CB-3564', '20260216', '101-0960', 'N4397297', 254988, 'SR81402729', 6.7, '0147442515'),
('CB-3565', '20260216', '102-0120', 'B5246782', 636045, 'SR81402734', 2.9, '0147610416'),
('CB-3566', '20260216', '103-0030', 'H5181529', 142754, 'SR81402739', 9.1, '0146062937'),
('CB-3567', '20260216', '103-0280', 'H3931771', 112414, 'SR81402746', 7.9, '0141368329'),
('CB-3568', '20260216', '104-0050', 'B5810043', 529004, 'SR81402752', 59.0, '0146795677'),
('CB-3569', '20260216', '104-1220', 'B8931822', 761618, 'SR81402756', 4.5, '0142275068'),
('CB-3570', '20260216', '105-0590', 'B7303984', 537389, 'SR81402759', 3.5, '0148160846'),
('CB-3571', '20260217', '106-0070', 'N5613545', 387435, 'SR81402766', 1.3, '0147271423'),
('CB-3572', '20260217', '106-0240', 'B8293453', 681130, 'SR81402772', 2.8, '0147609383'),
('CB-3573', '20260217', '106-0770', 'B6593500', 171390, 'SR81402774', 8.6, '0140585992'),
('CB-3574', '20260217', '106-0960', 'H4969711', 233216, 'SR81402777', 0.4, '0146751040'),
('CB-3575', '20260217', '107-0120', 'H7169987', 693595, 'SR81402785', 4.7, '0146952784'),
('CB-3576', '20260217', '107-0140', 'H8809927', 702908, 'SR81402787', 0.4, '0140278101');
INSERT dbo.CHANGEOUT (CLIENT_CD, TICKET, CHANGE_DT, LOC_NO, OLD_SERIAL, OLD_FINAL, NEW_SERIAL, NEW_START_GAL, RADIO_ID)
SELECT 'CBWA', s.TICKET, s.CHANGE_DT, s.LOC_NO, s.OLD_SERIAL, s.OLD_FINAL, s.NEW_SERIAL, s.NEW_START_GAL, s.RADIO_ID
  FROM #co AS s
 WHERE NOT EXISTS (SELECT 1 FROM dbo.CHANGEOUT AS c WHERE c.CLIENT_CD = 'CBWA' AND c.TICKET = s.TICKET);
DROP TABLE #co;
GO
-- Hand readings, 12 and 13 February 2026
CREATE TABLE #hr (LOC_NO char(8) COLLATE DATABASE_DEFAULT, SERIAL_NO varchar(12) COLLATE DATABASE_DEFAULT, READ_AT datetime2(0),
    DIALS int, SKIP_REASON varchar(40) COLLATE DATABASE_DEFAULT);
INSERT #hr (LOC_NO, SERIAL_NO, READ_AT, DIALS, SKIP_REASON) VALUES
('101-0030', 'N5337003', '2026-02-12T08:11:00', 763167, NULL),
('101-0310', 'B7228178', '2026-02-12T08:19:00', 482747, NULL),
('101-0550', 'B9811524', '2026-02-12T08:30:00', 598300, NULL),
('101-0810', 'H5044438', '2026-02-12T08:42:00', 318725, NULL),
('101-0820', 'N5187956', '2026-02-12T08:47:00', 239377, NULL),
('101-1000', 'N7721691', '2026-02-12T08:59:00', 171396, NULL),
('102-0290', 'H4117625', '2026-02-12T09:05:00', 82955, NULL),
('102-0520', 'B5867361', '2026-02-12T09:19:00', 117904, NULL),
('102-0550', 'N7619265', '2026-02-12T09:24:00', 170310, NULL),
('102-0570', 'H8655611', '2026-02-12T09:37:00', 144307, NULL),
('102-0620', 'H7129910', '2026-02-12T09:45:00', 93899, NULL),
('102-0760', 'B3588693', '2026-02-12T09:50:00', 333806, NULL),
('103-0090', 'H3379886', '2026-02-12T10:02:00', 699172, NULL),
('103-0430', 'B3703639', '2026-02-12T10:12:00', 377351, NULL),
('103-0510', 'H7342386', '2026-02-12T10:19:00', 643256, NULL),
('103-0570', 'H3262317', '2026-02-12T10:27:00', 366873, NULL),
('103-0700', 'B8241532', '2026-02-12T10:39:00', 498486, NULL),
('103-0720', 'N3488144', '2026-02-12T10:46:00', 410734, NULL),
('103-0900', 'H7018854', '2026-02-12T10:52:00', 547573, NULL),
('104-0060', 'N6949984', '2026-02-12T11:03:00', 149083, NULL),
('104-0070', 'H5321337', '2026-02-12T11:14:00', 134203, NULL),
('104-0360', 'N5916656', '2026-02-12T11:24:00', 288203, NULL),
('104-0410', 'B5552572', '2026-02-12T11:28:00', 726830, NULL),
('104-0470', 'H3928354', '2026-02-12T11:40:00', NULL, 'GATE LOCKED'),
('104-0780', 'B5414134', '2026-02-12T11:46:00', 193158, NULL),
('104-1040', 'H3939694', '2026-02-12T12:01:00', 320472, NULL),
('105-0020', 'B7579347', '2026-02-13T08:15:00', 366413, NULL),
('105-0060', 'B9781771', '2026-02-13T08:20:00', 650892, NULL),
('105-0130', 'N7342968', '2026-02-13T08:34:00', 212077, NULL),
('105-0230', 'B8607694', '2026-02-13T08:43:00', 441951, NULL),
('105-0310', 'H3339821', '2026-02-13T08:47:00', 667486, NULL),
('105-0340', 'N9714434', '2026-02-13T08:57:00', 497346, NULL),
('105-0630', 'H9062004', '2026-02-13T09:09:00', 269172, NULL),
('105-0840', 'B8857471', '2026-02-13T09:13:00', 265897, NULL),
('105-0890', 'N5750647', '2026-02-13T09:27:00', 566465, NULL),
('105-0970', 'N4331150', '2026-02-13T09:34:00', 714023, NULL),
('106-0140', 'B4880776', '2026-02-13T09:43:00', 195759, NULL),
('106-0210', 'N6186675', '2026-02-13T09:51:00', NULL, 'CAR OVER BOX'),
('106-0290', 'H5726367', '2026-02-13T10:02:00', 661818, NULL),
('106-0410', 'H5950497', '2026-02-13T10:10:00', 260351, NULL),
('106-0750', 'N4336632', '2026-02-13T10:19:00', 685646, NULL),
('106-0850', 'B6417091', '2026-02-13T10:30:00', 245417, NULL),
('106-1000', 'N8571945', '2026-02-13T10:39:00', 441035, NULL),
('106-1020', 'N5337453', '2026-02-13T10:46:00', 583910, NULL);
INSERT dbo.HAND_READ (CLIENT_CD, LOC_NO, SERIAL_NO, READ_AT, DIALS, SKIP_REASON)
SELECT 'CBWA', s.LOC_NO, s.SERIAL_NO, s.READ_AT, s.DIALS, s.SKIP_REASON
  FROM #hr AS s
 WHERE NOT EXISTS (SELECT 1 FROM dbo.HAND_READ AS h WHERE h.CLIENT_CD = 'CBWA' AND h.SERIAL_NO = s.SERIAL_NO AND h.READ_AT = s.READ_AT);
DROP TABLE #hr;
GO

/* ---------------------------------------------------------------- 12. permissions for PCB\svc_bridge */
IF USER_ID(N'PCB\svc_bridge') IS NULL
    CREATE USER [PCB\svc_bridge] FOR LOGIN [PCB\svc_bridge];
ALTER ROLE db_owner ADD MEMBER [PCB\svc_bridge];        -- its own database only
GO
USE RL_EXCHANGE;
GO
IF USER_ID(N'PCB\svc_bridge') IS NULL
    CREATE USER [PCB\svc_bridge] FOR LOGIN [PCB\svc_bridge];
GRANT SELECT ON dbo.RL_INTERVAL TO [PCB\svc_bridge];
GRANT SELECT ON dbo.RL_ENDPOINT TO [PCB\svc_bridge];
GO
USE [$(TapLedgerDb)];
GO
IF USER_ID(N'PCB\svc_bridge') IS NULL
    CREATE USER [PCB\svc_bridge] FOR LOGIN [PCB\svc_bridge];
GRANT SELECT ON dbo.SVC_LOC TO [PCB\svc_bridge];
GRANT SELECT ON dbo.MTR TO [PCB\svc_bridge];
GRANT SELECT ON dbo.READ_HIST TO [PCB\svc_bridge];
GRANT SELECT, INSERT ON dbo.XREAD_HDR TO [PCB\svc_bridge];
GRANT SELECT, INSERT ON dbo.XREAD_IN TO [PCB\svc_bridge];
GO

/* ---------------------------------------------------------------- 13. nightly task, live only */
-- 04:45 is clear of the RegiLink agent (04:20, done by 04:35), TapLedger maintenance (01:00 to
-- about 02:40), the backup (03:00 to 03:25) and the offsite copy (05:30). An existing task is
-- left as it is.
:!! if /I "$(TapLedgerDb)"=="TAPLEDGER" (schtasks /Query /TN "\PCB\RegiLink to TapLedger" >nul 2>nul || schtasks /Create /TN "\PCB\RegiLink to TapLedger" /SC DAILY /ST 04:45 /RU "PCB\svc_bridge" /RP * /TR "sqlcmd.exe -S .\SQLEXPRESS -E -I -b -d BRIDGE_TAPLEDGER -Q \"EXEC dbo.usp_NightlyRun\"")

/* ---------------------------------------------------------------- 14. first run */
USE [BRIDGE_$(TapLedgerDb)];
GO
-- Run as the service account, so that its permissions are proved today and not at 04:45.
EXECUTE AS LOGIN = N'PCB\svc_bridge';
EXEC dbo.usp_NightlyRun;
REVERT;
GO
EXEC dbo.usp_Report;
GO
PRINT 'Installed. Database: BRIDGE_$(TapLedgerDb).';
GO
