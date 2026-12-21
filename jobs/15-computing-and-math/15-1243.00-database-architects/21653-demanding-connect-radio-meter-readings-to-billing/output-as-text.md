# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bridge.sql

[Open the file](output/bridge.sql) · SQL code, 90 KB

```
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

… (the rest is in the original file)
```

## CBWA\_2026-02\_batch.csv

[Open the file](output/CBWA_2026-02_batch.csv) · CSV table, 64 KB

| BATCH\_NO | LINE\_NO | LOC\_NO | TRAN\_CD | SERIAL\_NO | READ\_DT | CUR\_READ | READ\_CD | NEW\_SERIAL | NEW\_START | SRC\_REF |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 1 | 101-0010 | CO | B6265776 | 2026-01-30 | 163930 | A | SR81402235 | 0 | CHANGE-OUT TICKET CB-3458 |
| 0 | 2 | 101-0010 | RD | SR81402235 | 2026-02-15 | 109 | A |   |   | RADIO 0146069720 2026-02-15 23:22 |
| 0 | 3 | 101-0020 | RD | SR81400222 | 2026-02-15 | 758 | A |   |   | RADIO 0147440202 2026-02-15 23:40 |
| 0 | 4 | 101-0030 | RD | N5337003 | 2026-02-12 | 763167 | A |   |   | HAND READ 2026-02-12 08:11 |
| 0 | 5 | 101-0040 | RD | SR81400227 | 2026-02-15 | 1287 | A |   |   | RADIO 0141618144 2026-02-15 23:48 |
| 0 | 6 | 101-0050 | RD | SR81400231 | 2026-02-15 | 1079 | A |   |   | RADIO 0146482451 2026-02-15 23:14 |
| 0 | 7 | 101-0060 | CO | B9790627 | 2026-01-16 | 644421 | A | SR81401898 | 0 | CHANGE-OUT TICKET CB-3380 |
| 0 | 8 | 101-0060 | RD | SR81401898 | 2026-02-15 | 191 | A |   |   | RADIO 0140895550 2026-02-15 23:12 |
| 0 | 9 | 101-0070 | CO | H7340041 | 2026-01-16 | 460660 | A | SR81401902 | 0 | CHANGE-OUT TICKET CB-3381 |
| 0 | 10 | 101-0070 | RD | SR81401902 | 2026-02-15 | 845 | A |   |   | RADIO 0148147412 2026-02-15 23:02 |
| 0 | 11 | 101-0080 | RD | SR81400236 | 2026-02-15 | 856 | A |   |   | RADIO 0145121840 2026-02-15 23:26 |
| 0 | 12 | 101-0090 | RD | SR81400238 | 2026-02-15 | 880 | A |   |   | RADIO 0143659469 2026-02-15 23:36 |
| 0 | 13 | 101-0100 | RD | SR81400244 | 2026-02-15 | 1214 | A |   |   | RADIO 0141400567 2026-02-15 23:26 |
| 0 | 14 | 101-0110 | RD | SR81400248 | 2026-02-15 | 689 | A |   |   | RADIO 0147891699 2026-02-15 23:09 |
| 0 | 15 | 101-0120 | CO | B7362870 | 2026-01-16 | 606548 | A | SR81401906 | 0 | CHANGE-OUT TICKET CB-3382 |
| 0 | 16 | 101-0120 | RD | SR81401906 | 2026-02-15 | 685 | A |   |   | RADIO 0149702279 2026-02-15 23:49 |
| 0 | 17 | 101-0130 | RD | SR81400254 | 2026-02-15 | 1015 | A |   |   | RADIO 0143807898 2026-02-15 23:31 |
| 0 | 18 | 101-0150 | RD | SR81400256 | 2026-02-15 | 620 | A |   |   | RADIO 0147417049 2026-02-15 23:38 |
| 0 | 19 | 101-0160 | RD | SR81400261 | 2026-02-15 | 1447 | A |   |   | RADIO 0149065972 2026-02-15 23:04 |
| 0 | 20 | 101-0170 | CO | B4026474 | 2026-01-16 | 441885 | A | SR81401914 | 0 | CHANGE-OUT TICKET CB-3383 |
| 0 | 21 | 101-0170 | RD | SR81401914 | 2026-02-15 | 623 | A |   |   | RADIO 0145668150 2026-02-15 23:33 |
| 0 | 22 | 101-0180 | RD | SR81400263 | 2026-02-14 | 661 | A |   |   | RADIO 0146743447 2026-02-14 09:01 |
| 0 | 23 | 101-0190 | RD | SR81400268 | 2026-02-15 | 1295 | A |   |   | RADIO 0148968281 2026-02-15 23:11 |
| 0 | 24 | 101-0200 | RD | SR81400275 | 2026-02-15 | 1122 | A |   |   | RADIO 0142780236 2026-02-15 23:18 |
| 0 | 25 | 101-0210 | RD | SR81400283 | 2026-02-15 | 1685 | A |   |   | RADIO 0148320717 2026-02-15 23:39 |
| 0 | 26 | 101-0220 | RD | SR81400285 | 2026-02-15 | 1836 | A |   |   | RADIO 0146613963 2026-02-15 23:01 |
| 0 | 27 | 101-0230 | RD | SR81400289 | 2026-02-15 | 367 | A |   |   | RADIO 0143971085 2026-02-15 23:20 |
| 0 | 28 | 101-0240 | RD | SR81400295 | 2026-02-15 | 653 | A |   |   | RADIO 0147562453 2026-02-15 23:25 |
| 0 | 29 | 101-0250 | RD | B5904185 | 2026-02-16 | 337459 | A |   |   | REMOVAL READ TICKET CB-3563 |
| 0 | 30 | 101-0260 | RD | SR81400298 | 2026-02-15 | 821 | A |   |   | RADIO 0140723037 2026-02-15 23:28 |
| 0 | 31 | 101-0270 | RD | SR81400305 | 2026-02-15 | 905 | A |   |   | RADIO 0148489382 2026-02-15 23:13 |
| 0 | 32 | 101-0280 | CO | H7193033 | 2026-01-16 | 694931 | A | SR81401918 | 0 | CHANGE-OUT TICKET CB-3384 |
| 0 | 33 | 101-0280 | RD | SR81401918 | 2026-02-15 | 233 | A |   |   | RADIO 0144592327 2026-02-15 23:09 |
| 0 | 34 | 101-0290 | CO | B6282835 | 2026-01-16 | 251532 | A | SR81401919 | 0 | CHANGE-OUT TICKET CB-3385 |
| 0 | 35 | 101-0290 | RD | SR81401919 | 2026-02-15 | 516 | A |   |   | RADIO 0142815500 2026-02-15 23:04 |
| 0 | 36 | 101-0300 | RD | SR81400312 | 2026-02-15 | 1400 | A |   |   | RADIO 0144400556 2026-02-15 23:50 |
| 0 | 37 | 101-0310 | RD | B7228178 | 2026-02-12 | 482747 | A |   |   | HAND READ 2026-02-12 08:19 |
| 0 | 38 | 101-0320 | RD | SR81400317 | 2026-02-15 | 652 | A |   |   | RADIO 0146950512 2026-02-15 23:04 |
| 0 | 39 | 101-0330 | CO | B9149452 | 2026-01-16 | 164141 | A | SR81401920 | 0 | CHANGE-OUT TICKET CB-3386 |
| 0 | 40 | 101-0330 | RD | SR81401920 | 2026-02-15 | 124 | A |   |   | RADIO 0140177378 2026-02-15 23:19 |
| 0 | 41 | 101-0340 | HD | N9562513 | 2026-02-15 | 0 |   |   |   | HOLD OLD FINAL IN DOUBT CB-3387 |
| 0 | 42 | 101-0350 | CO | B7189995 | 2026-01-16 | 695474 | A | SR81401927 | 0 | CHANGE-OUT TICKET CB-3388 |
| 0 | 43 | 101-0350 | RD | SR81401927 | 2026-02-15 | 559 | A |   |   | RADIO 0149743574 2026-02-15 23:06 |
| 0 | 44 | 101-0360 | CO | B7799062 | 2026-01-19 | 279963 | A | SR81401928 | 0 | CHANGE-OUT TICKET CB-3389 |
| 0 | 45 | 101-0360 | RD | SR81401928 | 2026-02-15 | 463 | A |   |   | RADIO 0143707735 2026-02-15 23:13 |
| 0 | 46 | 101-0370 | RD | SR81400319 | 2026-02-15 | 1167 | A |   |   | RADIO 0148871804 2026-02-15 23:36 |
| 0 | 47 | 101-0380 | CO | B3262760 | 2026-01-19 | 131575 | A | SR81401934 | 0 | CHANGE-OUT TICKET CB-3390 |
| 0 | 48 | 101-0380 | RD | SR81401934 | 2026-02-15 | 191 | A |   |   | RADIO 0144644690 2026-02-15 23:17 |
| 0 | 49 | 101-0390 | RD | SR81400321 | 2026-02-15 | 1836 | A |   |   | RADIO 0147194737 2026-02-15 23:52 |
| 0 | 50 | 101-0400 | RD | SR81400322 | 2026-02-15 | 840 | A |   |   | RADIO 0140188446 2026-02-15 23:50 |
| 0 | 51 | 101-0410 | RD | SR81400325 | 2026-02-15 | 651 | A |   |   | RADIO 0143092294 2026-02-15 23:40 |
| 0 | 52 | 101-0420 | RD | SR81400332 | 2026-02-15 | 519 | A |   |   | RADIO 0149199633 2026-02-15 23:01 |
| 0 | 53 | 101-0430 | RD | SR81400338 | 2026-02-13 | 1696 | A |   |   | RADIO 0143337090 2026-02-13 16:31 |
| 0 | 54 | 101-0440 | RD | SR81400344 | 2026-02-15 | 443 | A |   |   | RADIO 0147496764 2026-02-15 23:06 |
| 0 | 55 | 101-0450 | RD | SR81400352 | 2026-02-15 | 549 | A |   |   | RADIO 0147044276 2026-02-15 23:19 |
| 0 | 56 | 101-0460 | CO | H9542051 | 2026-01-19 | 136262 | A | SR81401939 | 0 | CHANGE-OUT TICKET CB-3391 |
| 0 | 57 | 101-0460 | RD | SR81401939 | 2026-02-15 | 292 | A |   |   | RADIO 0148749416 2026-02-15 23:08 |
| 0 | 58 | 101-0470 | RD | SR81400353 | 2026-02-15 | 389 | A |   |   | RADIO 0143665797 2026-02-15 23:02 |
| 0 | 59 | 101-0480 | RD | SR81400358 | 2026-02-15 | 1835 | A |   |   | RADIO 0148274975 2026-02-15 23:48 |

… (731 more rows in the original file)

## CBWA\_2026-02\_exceptions.xlsx

[Open the file](output/CBWA_2026-02_exceptions.xlsx) · Excel workbook, 31 KB

**Sheet: Exceptions**

| CBWA, period ending February 15, 2026: exceptions |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 43 services, one row each: 9 held, 6 estimated, 26 billed on an actual reading that needed a decision, 2 inactive. The 171 services with a routine meter change are on the next tab. |   |   |   |   |   |   |   |   |   |   |
| Service | Address | Outcome | What I found | How I know | In the batch | Gallons billed | 12-month average | What happens next | Who | By when |
| 103-0410 | 1601 Old Gin Rd | Held | Its radio and the radio at 103-0420 look crossed. January was billed off the wrong one. | On Jan 29 the walk-behind read 3,566.5 gal on the meter in this box. RegiLink had this meter between 11,034 and 11,248 gal that day, and the radio listed for 103-0420 at 3,580.8 gal that evening. This radio shows 6,930 gal for February against a past average of 3,564. The two meters were set 32 … | HD hold, meter SR81400876 |   | 3564 | Check both boxes: meter number, display, radio number. If crossed: January billed 8,280 gal and should be 2,370. February should be 2,760. Rebill January, then release February. | Ryan Morgan checks. Rosemary rebills. Keoni corrects the radio with usp\_SwapRadios. | Wed Feb 25 |
| 103-0420 | 1652 Old Gin Rd | Held | Its radio and the radio at 103-0410 look crossed. January was billed off the wrong one. | See 103-0410. This radio shows 2,760 gal for February against a past average of 6,862. The walk-behind did not open this box, so this half is inferred from 103-0410 and from the use. | HD hold, meter SR81400884 |   | 6862 | Same visit as 103-0410. If crossed: January billed 2,650 gal and should be 8,560. February should be 6,930. Rebill January, then release February. | Ryan Morgan checks. Rosemary rebills. Keoni corrects the radio. | Wed Feb 25 |
| 104-0880 | 3310 Hwy 236 N | Held | Its radio and the radio at 104-0890 look crossed. | These two were set one after the other on Jan 28, after the walk-behind, so nobody has checked them. Since then this radio has run at about 6,000 gal a month against a past average of 2,785, and the one at 104-0890 at about 2,650 against 7,294. Put the other way round, both fit. Of 433 neighboring … | HD hold, meter B5344844. Its meter change is not sent either. |   | 2785 | Check both boxes: meter number, display, radio number. If crossed, February is 2,570 gal here. No earlier bill is affected. | Ryan Morgan checks. Keoni runs usp\_SwapRadios, then usp\_Rebuild if the batch is not posted. | Wed Feb 25 |
| 104-0890 | 3366 Hwy 236 N | Held | Its radio and the radio at 104-0880 look crossed. | See 104-0880. | HD hold, meter N8378143. Its meter change is not sent either. |   | 7294 | Same visit as 104-0880. If crossed, February is 6,180 gal here. No earlier bill is affected. | Ryan Morgan checks. Keoni as for 104-0880. | Wed Feb 25 |
| 101-0340 | 1343 Sandhill Rd | Held | The old meter's final reading looks wrong. | Ticket CB-3387 gives 103,419. The last bill, Jan 13, was at 97,414. That would be 60,050 gal in three days at a service averaging 3,815 a month. The new meter shows normal use since. | HD hold, meter N9562513. Its meter change is not sent either. |   | 3815 | Saline Fork reads the removed meter in its Benton yard, ticket CB-3387, and sends a photo. Keoni enters it with usp\_FixOldFinal. If that is before you post, he rebuilds the batch and the bill goes Monday. If not, enter the meter change when you release the hold. | Rosemary calls Saline Fork. Keoni enters it. | Thu Feb 19. Yard keeps meters to Apr 30. |
| 104-1140 | 4243 Hwy 236 N | Held | The old meter's final reading is below the last bill. | Ticket CB-3494 gives 715,213. The last bill, Jan 15, was at 716,041. This meter is nowhere near turning over. | HD hold, meter H8170902. Its meter change is not sent either. |   | 3723 | Saline Fork reads the removed meter in its Benton yard, ticket CB-3494, and sends a photo. Keoni enters it with usp\_FixOldFinal. If that is before you post, he rebuilds the batch and the bill goes Monday. If not, enter the meter change when you release the hold. | Rosemary calls Saline Fork. Keoni enters it. | Thu Feb 19. Yard keeps meters to Apr 30. |
| 106-0890 | 3225 Levee Rd | Held | The old meter's final reading is below the last bill. | Ticket CB-3553 gives 505,672. The last bill, Jan 13, was at 507,469. This meter is nowhere near turning over. | HD hold, meter H6273649. Its meter change is not sent either. |   | 3028 | Saline Fork reads the removed meter in its Benton yard, ticket CB-3553, and sends a photo. Keoni enters it with usp\_FixOldFinal. If that is before you post, he rebuilds the batch and the bill goes Monday. If not, enter the meter change when you release the hold. | Rosemary calls Saline Fork. Keoni enters it. | Thu Feb 19. Yard keeps meters to Apr 30. |
| 103-0930 | 3148 Old Gin Rd | Held | No reading, and it has already been estimated twice running. Rule C-5(b) does not allow a third. | December and January are both E in TapLedger. Every value RegiLink has for this radio since Jan 15 is one it filled in itself, not a reading. | HD hold, meter SR81400501 |   | 3963 | Read the display in gallons. Release the hold with that reading. Replace the radio. | Ryan Morgan reads it. Rosemary releases. Saline Fork replaces the radio. | Wed Feb 25 |
| 104-0240 | 1280 Hwy 236 N | Held | No reading, and it has already been estimated twice running. Rule C-5(b) does not allow a third. | December and January are both E in TapLedger. Every value RegiLink has for this radio since Jan 15 is one it filled in itself, not a reading. | HD hold, meter SR81400382 |   | 3492 | Read the display in gallons. Release the hold with that reading. Replace the radio. | Ryan Morgan reads it. Rosemary releases. Saline Fork replaces the radio. | Wed Feb 25 |
| 102-0330 | 1347 Cypert Bayou Rd | Estimated | The radio stopped. Second estimate running. | Last real reading Jan 29, 3:31 AM. RegiLink has filled in every value since. January was estimated. Estimate is the average of Dec, Nov and Oct: 3,583 gal. | RD SR81400981 587, estimated, Feb 15 | 3580 | 4405 | Get this radio working or replaced, or read the meter by hand, before March 15. If there is no March reading it must be held. | Saline Fork. Ryan Morgan reads it if the radio is not fixed. | Sun Mar 15 |
| 103-0310 | 1288 Old Gin Rd | Estimated | The radio stopped. | Last real reading Jan 23, 7:58 PM. RegiLink has filled in every value since. Estimate is the average of Jan, Dec and Nov: 4,173 gal. | RD SR81401433 502, estimated, Feb 15 | 4170 | 4037 | Get this radio working or replaced, or read the meter by hand, before March 15. | Saline Fork | Sun Mar 15 |
| 105-0880 | 2911 Mt Tabor Church Rd | Estimated | The radio stopped. | Last real reading Feb 4, 11:20 AM. RegiLink has filled in every value since. Estimate is the average of Jan, Dec and Nov: 3,790 gal. | RD SR81400612 752, estimated, Feb 15 | 3790 | 4171 | Get this radio working or replaced, or read the meter by hand, before March 15. | Saline Fork | Sun Mar 15 |
| 104-0110 | 807 Hwy 236 N | Estimated | The radio stopped. | Last real reading Feb 11, 2:24 PM, more than three days before the close, so rule C-2 does not allow it. Estimate is the average of Jan, Dec and Nov: 4,353 gal. | RD SR81401042 747, estimated, Feb 15 | 4350 | 5010 | Get this radio working or replaced, or read the meter by hand, before March 15. | Saline Fork | Sun Mar 15 |
| 106-0210 | 1077 Levee Rd | Estimated | Old-style meter not read: car over the box. Second estimate running. | Hand-read file, Feb 13. January was estimated. Estimate is the average of Dec, Nov and Oct: 5,740 gal. | RD N6186675 220,537, estimated, Feb 15 | 5740 | 6225 | Ask the member to move the car. Change or read the meter before the March close. If there is no March reading it must be held. | Dana Thompson asks. Sean reads, or Saline Fork changes it. | Sun Mar 15 |
| 104-0470 | 1926 Hwy 236 N | Estimated | Old-style meter not read: gate locked. | Hand-read file, Feb 12. Estimate is the average of Jan, Dec and Nov: 3,627 gal. | RD H3928354 509,912, estimated, Feb 15 | 3620 | 4110 | Ask the member for gate access. Change or read the meter before the March close. | Dana Thompson asks. Sean reads, or Saline Fork changes it. | Sun Mar 15 |
| 103-0630 | 2317 Old Gin Rd | Billed, high use | 31,430 gal, 8.8 times the average. Looks like a leak that is still running. | Daily use went from about 150 gal to about 1,350 on Jan 25. On Feb 15 and 16 at least 50 gal passed every hour, all night. Rule C-6(b) takes that as a sufficient check. | RD SR81400899 3,434, actual, Feb 15 | 31430 | 3568 | Tell the member now. The bill goes as read. | Dana Thompson's office | Fri Feb 20 |
| 103-0740 | 2611 Old Gin Rd | Billed, high use | 29,960 gal, 9.6 times the average. Looks like a leak that is still running. | Daily use went from about 120 gal to about 1,570 on Jan 29. On Feb 15 and 16 at least 60 gal passed every hour, all night. Rule C-6(b) takes that as a sufficient check. | RD SR81400917 3,264, actual, Feb 15 | 29960 | 3109 | Tell the member now. The bill goes as read. | Dana Thompson's office | Fri Feb 20 |
| 101-0180 | 779 Sandhill Rd | Billed on an earlier reading | The radio was silent at the close. | Last real reading Feb 14, 9:01 AM, inside the three days rule C-2 allows. It was still silent on the evening of Feb 16. | RD SR81400263 661, actual, Feb 14 | 2690 | 3485 | Find out why the radio stopped. The bill shows the reading date. | Saline Fork | Sun Mar 15 |
| 101-0430 | 1687 Sandhill Rd | Billed on an earlier reading | The radio was silent at the close. | Last real reading Feb 13, 4:31 PM, inside the three days rule C-2 allows. It was still silent on the evening of Feb 16. | RD SR81400338 1,696, actual, Feb 13 | 6960 | 6916 | Find out why the radio stopped. The bill shows the reading date. | Saline Fork | Sun Mar 15 |
| 101-0740 | 2752 Sandhill Rd | Billed on an earlier reading | The radio was silent at the close. | Last real reading Feb 15, 2:51 AM, inside the three days rule C-2 allows. It was still silent on the evening of Feb 16. | RD SR81400413 1,450, actual, Feb 15 | 6460 | 8018 | Find out why the radio stopped. The bill shows the reading date. | Saline Fork | Sun Mar 15 |
| 101-0250 | 1015 Sandhill Rd | Billed on the removal reading | Meter changed Feb 16, just after the close. | Saline Fork ticket CB-3563, old final 337,459. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD B5904185 337,459, actual, Feb 16 | 3120 | 3169 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 101-0960 | 3528 Sandhill Rd | Billed on the removal reading | Meter changed Feb 16, just after the close. | Saline Fork ticket CB-3564, old final 254,988. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD N4397297 254,988, actual, Feb 16 | 8340 | 6495 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 102-0120 | 631 Cypert Bayou Rd | Billed on the removal reading | Meter changed Feb 16, just after the close. | Saline Fork ticket CB-3565, old final 636,045. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD B5246782 636,045, actual, Feb 16 | 2130 | 2853 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 103-0030 | 328 Old Gin Rd | Billed on the removal reading | Meter changed Feb 16, just after the close. | Saline Fork ticket CB-3566, old final 142,754. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD H5181529 142,754, actual, Feb 16 | 2840 | 3361 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 103-0280 | 1185 Old Gin Rd | Billed on the removal reading | Meter changed Feb 16, just after the close. | Saline Fork ticket CB-3567, old final 112,414. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD H3931771 112,414, actual, Feb 16 | 1860 | 2318 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 104-0050 | 550 Hwy 236 N | Billed on the removal reading | Meter changed Feb 16, just after the close. | Saline Fork ticket CB-3568, old final 529,004. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD B5810043 529,004, actual, Feb 16 | 14200 | 15708 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 104-1220 | 4622 Hwy 236 N | Billed on the removal reading | Meter changed Feb 16, just after the close. | Saline Fork ticket CB-3569, old final 761,618. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD B8931822 761,618, actual, Feb 16 | 1550 | 2194 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 105-0590 | 2063 Mt Tabor Church Rd | Billed on the removal reading | Meter changed Feb 16, just after the close. | Saline Fork ticket CB-3570, old final 537,389. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD B7303984 537,389, actual, Feb 16 | 2900 | 2816 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 106-0070 | 562 Levee Rd | Billed on the removal reading | Meter changed Feb 17, just after the close. | Saline Fork ticket CB-3571, old final 387,435. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD N5613545 387,435, actual, Feb 17 | 3600 | 3114 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 106-0240 | 1157 Levee Rd | Billed on the removal reading | Meter changed Feb 17, just after the close. | Saline Fork ticket CB-3572, old final 681,130. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD B8293453 681,130, actual, Feb 17 | 4360 | 4949 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 106-0770 | 2870 Levee Rd | Billed on the removal reading | Meter changed Feb 17, just after the close. | Saline Fork ticket CB-3573, old final 171,390. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD B6593500 171,390, actual, Feb 17 | 3200 | 3294 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 106-0960 | 3461 Levee Rd | Billed on the removal reading | Meter changed Feb 17, just after the close. | Saline Fork ticket CB-3574, old final 233,216. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD H4969711 233,216, actual, Feb 17 | 2040 | 2584 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 107-0120 | 725 Tull Cemetery Ln | Billed on the removal reading | Meter changed Feb 17, just after the close. | Saline Fork ticket CB-3575, old final 693,595. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD H7169987 693,595, actual, Feb 17 | 5730 | 6982 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 107-0140 | 783 Tull Cemetery Ln | Billed on the removal reading | Meter changed Feb 17, just after the close. | Saline Fork ticket CB-3576, old final 702,908. Rule C-3 counts a removal reading within three days of the 15th as a hand reading. The new meter is not in this period. | RD H8809927 702,908, actual, Feb 17 | 2790 | 4359 | Nothing to do. The bridge sends the meter change in the March batch. | Nobody | March 19 |
| 102-0790 | 2835 Cypert Bayou Rd | Billed, meter turned over | The old meter's final is lower than the last bill, and that is right. | Last bill 999,817; ticket CB-3426 of Jan 22 shows the final as 2. The meter passed 999,999 and started again: 1,850 gal. TapLedger handles it. | CO N5175417 closed at 2 on Jan 22; SR81402099 opened at 0<br>RD SR81402099 632, actual, Feb 15 | 8170 | 6681 | Nothing to do. | Nobody |   |
| 101-0010 | 363 Sandhill Rd | Billed, RegiLink model wrong | RegiLink has this 1-inch meter down as a 5/8-inch, so its screen shows a tenth of the true gallons. | RegiLink says SR-058. The Saline Fork log (ticket CB-3458, Jan 30) and TapLedger both say 1-inch, and the use only fits a 1-inch. The batch goes by the TapLedger size, so the reading is right. | CO B6265776 closed at 163,930 on Jan 30; SR81402235 opened at 0<br>RD SR81402235 109, actual, Feb 15 | 21900 | 20891 | Ask Sorrel to correct the model. Until then do not quote gallons off the RegiLink screen. | Keoni Sims | Fri Feb 27 |
| 102-0360 | 1435 Cypert Bayou Rd | Billed, RegiLink model wrong | RegiLink has this 1-inch meter down as a 5/8-inch, so its screen shows a tenth of the true gallons. | RegiLink says SR-058. The Saline Fork log (ticket CB-3459, Jan 30) and TapLedger both say 1-inch, and the use only fits a 1-inch. The batch goes by the TapLedger size, so the reading is right. | CO N5889860 closed at 616,481 on Jan 30; SR81402237 opened at 0<br>RD SR81402237 103, actual, Feb 15 | 19000 | 23016 | Ask Sorrel to correct the model. Until then do not quote gallons off the RegiLink screen. | Keoni Sims | Fri Feb 27 |
| 103-0870 | 2957 Old Gin Rd | Billed, RegiLink model wrong | RegiLink has this 1-inch meter down as a 5/8-inch, so its screen shows a tenth of the true gallons. | RegiLink says SR-058. The Saline Fork log (ticket CB-3460, Jan 30) and TapLedger both say 1-inch, and the use only fits a 1-inch. The batch goes by the TapLedger size, so the reading is right. | CO N5277055 closed at 623,994 on Jan 30; SR81402240 opened at 0<br>RD SR81402240 143, actual, Feb 15 | 26800 | 24541 | Ask Sorrel to correct the model. Until then do not quote gallons off the RegiLink screen. | Keoni Sims | Fri Feb 27 |
| 104-1240 | 4686 Hwy 236 N | Billed, RegiLink model wrong | RegiLink has this 1-inch meter down as a 5/8-inch, so its screen shows a tenth of the true gallons. | RegiLink says SR-058. The Saline Fork log (ticket CB-3470, Jan 30) and TapLedger both say 1-inch, and the use only fits a 1-inch. The batch goes by the TapLedger size, so the reading is right. | CO H7880437 closed at 673,321 on Jan 30; SR81402292 opened at 0<br>RD SR81402292 127, actual, Feb 15 | 23300 | 26341 | Ask Sorrel to correct the model. Until then do not quote gallons off the RegiLink screen. | Keoni Sims | Fri Feb 27 |
| 105-0050 | 520 Mt Tabor Church Rd | Billed, RegiLink model wrong | RegiLink has this 1-inch meter down as a 5/8-inch, so its screen shows a tenth of the true gallons. | RegiLink says SR-058. The Saline Fork log (ticket CB-3471, Jan 30) and TapLedger both say 1-inch, and the use only fits a 1-inch. The batch goes by the TapLedger size, so the reading is right. | CO B7137599 closed at 491,887 on Jan 30; SR81402294 opened at 0<br>RD SR81402294 30, actual, Feb 15 | 5600 | 9950 | Ask Sorrel to correct the model. Until then do not quote gallons off the RegiLink screen. | Keoni Sims | Fri Feb 27 |
| 106-0230 | 1124 Levee Rd | Billed, RegiLink model wrong | RegiLink has this 1-inch meter down as a 5/8-inch, so its screen shows a tenth of the true gallons. | RegiLink says SR-058. The Saline Fork log (ticket CB-3472, Jan 30) and TapLedger both say 1-inch, and the use only fits a 1-inch. The batch goes by the TapLedger size, so the reading is right. | CO N9189735 closed at 792,534 on Jan 30; SR81402296 opened at 0<br>RD SR81402296 65, actual, Feb 15 | 13900 | 13966 | Ask Sorrel to correct the model. Until then do not quote gallons off the RegiLink screen. | Keoni Sims | Fri Feb 27 |
| 104-0120 | 828 Hwy 236 N | Not billed, inactive | Water is passing at an inactive service. | Inactive since Jun 24, 2025. 2,067 gal from Jan 16 to Feb 15, some every day, so somebody is likely using it. | Nothing. Not in the batch. |   |   | Reported to the Manager under rule C-8. Visit, then shut off or make it active. | Dana Thompson decides. Ryan Morgan visits. | Wed Feb 25 |
| 105-0530 | 1970 Mt Tabor Church Rd | Not billed, inactive | Water is passing at an inactive service. | Inactive since Jun 27, 2025. 627 gal from Jan 16 to Feb 15, a little every day. | Nothing. Not in the batch. |   |   | Reported to the Manager under rule C-8. Visit, then shut off or make it active. | Dana Thompson decides. Ryan Morgan visits. | Wed Feb 25 |

**Sheet: Routine meter changes**

| CBWA, period ending February 15, 2026: routine meter changes |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 171 services changed by Saline Fork from January 16 to February 13. Source: the Saline Fork log and the radio reading at the close. Both meters go on one bill (rule C-4). Nothing to do: TapLedger records the change when the batch is posted. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Service | Address | Changed | Ticket | Old meter | Last billed reading | Old final | Gallons, old meter | New meter | Start, gallons on display | Start in batch | Closing reading | Gallons, new meter | Gallons billed | 12-month average | Lines sent |
| 101-0060 | 420 Sandhill Rd | 2026-01-16 | CB-3380 | B9790627 | 644421 | 644421 | 0 | SR81401898 | 5.1 | 0 | 191 | 1910 | 1910 | 2513 | CO then RD |
| 101-0070 | 478 Sandhill Rd | 2026-01-16 | CB-3381 | H7340041 | 460657 | 460660 | 30 | SR81401902 | 0.4 | 0 | 845 | 8450 | 8480 | 7289 | CO then RD |
| 101-0120 | 594 Sandhill Rd | 2026-01-16 | CB-3382 | B7362870 | 606537 | 606548 | 110 | SR81401906 | 8.6 | 0 | 685 | 6850 | 6960 | 4853 | CO then RD |
| 101-0170 | 731 Sandhill Rd | 2026-01-16 | CB-3383 | B4026474 | 441884 | 441885 | 10 | SR81401914 | 7.3 | 0 | 623 | 6230 | 6240 | 4955 | CO then RD |
| 101-0280 | 1145 Sandhill Rd | 2026-01-16 | CB-3384 | H7193033 | 694929 | 694931 | 20 | SR81401918 | 9.6 | 0 | 233 | 2330 | 2350 | 3704 | CO then RD |
| 101-0290 | 1179 Sandhill Rd | 2026-01-16 | CB-3385 | B6282835 | 251527 | 251532 | 50 | SR81401919 | 5.8 | 0 | 516 | 5160 | 5210 | 4650 | CO then RD |
| 101-0330 | 1328 Sandhill Rd | 2026-01-16 | CB-3386 | B9149452 | 164139 | 164141 | 20 | SR81401920 | 5.7 | 0 | 124 | 1240 | 1260 | 1253 | CO then RD |
| 101-0350 | 1393 Sandhill Rd | 2026-01-16 | CB-3388 | B7189995 | 695469 | 695474 | 50 | SR81401927 | 1.1 | 0 | 559 | 5590 | 5640 | 5161 | CO then RD |
| 101-0360 | 1447 Sandhill Rd | 2026-01-19 | CB-3389 | B7799062 | 279882 | 279963 | 810 | SR81401928 | 6.2 | 0 | 463 | 4630 | 5440 | 5045 | CO then RD |
| 101-0380 | 1526 Sandhill Rd | 2026-01-19 | CB-3390 | B3262760 | 131550 | 131575 | 250 | SR81401934 | 5.3 | 0 | 191 | 1910 | 2160 | 3200 | CO then RD |
| 101-0460 | 1795 Sandhill Rd | 2026-01-19 | CB-3391 | H9542051 | 136226 | 136262 | 360 | SR81401939 | 6.5 | 0 | 292 | 2920 | 3280 | 3755 | CO then RD |
| 101-0510 | 1939 Sandhill Rd | 2026-01-19 | CB-3392 | B8967759 | 193126 | 193168 | 4200 | SR81401940 | 23 | 0 | 284 | 28400 | 32600 | 25950 | CO then RD |
| 101-0540 | 2069 Sandhill Rd | 2026-01-19 | CB-3393 | H6762283 | 772298 | 772324 | 260 | SR81401942 | 8.6 | 0 | 200 | 2000 | 2260 | 2847 | CO then RD |
| 101-0560 | 2140 Sandhill Rd | 2026-01-19 | CB-3394 | N6515210 | 541687 | 541708 | 2100 | SR81401945 | 43 | 0 | 145 | 14500 | 16600 | 17825 | CO then RD |
| 101-0580 | 2231 Sandhill Rd | 2026-01-19 | CB-3395 | B8589640 | 237035 | 237085 | 500 | SR81401953 | 9.2 | 0 | 448 | 4480 | 4980 | 5318 | CO then RD |
| 101-0610 | 2273 Sandhill Rd | 2026-01-19 | CB-3396 | N3788385 | 123521 | 123551 | 300 | SR81401961 | 2 | 0 | 351 | 3510 | 3810 | 3873 | CO then RD |
| 101-0620 | 2329 Sandhill Rd | 2026-01-19 | CB-3397 | B6421110 | 556779 | 556821 | 420 | SR81401965 | 0.9 | 0 | 242 | 2420 | 2840 | 5494 | CO then RD |
| 101-0650 | 2461 Sandhill Rd | 2026-01-19 | CB-3398 | N7116955 | 580130 | 580243 | 1130 | SR81401967 | 3 | 0 | 649 | 6490 | 7620 | 5910 | CO then RD |
| 101-0660 | 2511 Sandhill Rd | 2026-01-20 | CB-3399 | N3449707 | 279503 | 279552 | 490 | SR81401974 | 5.3 | 0 | 305 | 3050 | 3540 | 4214 | CO then RD |
| 101-0670 | 2564 Sandhill Rd | 2026-01-20 | CB-3400 | H5840940 | 809508 | 809594 | 860 | SR81401977 | 0.3 | 0 | 486 | 4860 | 5720 | 7603 | CO then RD |
| 101-0690 | 2616 Sandhill Rd | 2026-01-20 | CB-3401 | B9794442 | 175525 | 175593 | 680 | SR81401981 | 7.4 | 0 | 660 | 6600 | 7280 | 7237 | CO then RD |
| 101-0720 | 2676 Sandhill Rd | 2026-01-20 | CB-3402 | B6411612 | 200388 | 200462 | 740 | SR81401989 | 2.8 | 0 | 300 | 3000 | 3740 | 3913 | CO then RD |
| 101-0760 | 2825 Sandhill Rd | 2026-01-20 | CB-3403 | B8612973 | 183577 | 183635 | 580 | SR81401993 | 2.1 | 0 | 457 | 4570 | 5150 | 6034 | CO then RD |
| 101-0770 | 2884 Sandhill Rd | 2026-01-20 | CB-3404 | B4697608 | 289381 | 289394 | 13000 | SR81401998 | 150 | 0 | 64 | 64000 | 77000 | 75083 | CO then RD |
| 101-0790 | 2957 Sandhill Rd | 2026-01-20 | CB-3405 | H4137008 | 151964 | 152056 | 920 | SR81402005 | 8.1 | 0 | 398 | 3980 | 4900 | 5181 | CO then RD |
| 101-0850 | 3179 Sandhill Rd | 2026-01-20 | CB-3406 | H7897731 | 637495 | 637545 | 500 | SR81402011 | 1.1 | 0 | 370 | 3700 | 4200 | 5178 | CO then RD |
| 101-0900 | 3396 Sandhill Rd | 2026-01-20 | CB-3407 | B5000178 | 427907 | 427933 | 260 | SR81402018 | 4.5 | 0 | 161 | 1610 | 1870 | 3062 | CO then RD |
| 101-0980 | 3588 Sandhill Rd | 2026-01-21 | CB-3408 | B6524245 | 298721 | 298758 | 370 | SR81402019 | 1.8 | 0 | 177 | 1770 | 2140 | 3053 | CO then RD |
| 101-0990 | 3645 Sandhill Rd | 2026-01-21 | CB-3409 | B7521920 | 478673 | 478724 | 510 | SR81402027 | 7.8 | 0 | 242 | 2420 | 2930 | 3468 | CO then RD |
| 102-0020 | 232 Cypert Bayou Rd | 2026-01-21 | CB-3410 | B4521294 | 651457 | 651497 | 400 | SR81402030 | 3 | 0 | 185 | 1850 | 2250 | 2435 | CO then RD |
| 102-0030 | 243 Cypert Bayou Rd | 2026-01-21 | CB-3411 | B9717418 | 216245 | 216283 | 380 | SR81402034 | 9.4 | 0 | 223 | 2230 | 2610 | 3719 | CO then RD |
| 102-0050 | 345 Cypert Bayou Rd | 2026-01-21 | CB-3412 | N6358990 | 590726 | 590749 | 230 | SR81402038 | 2.9 | 0 | 147 | 1470 | 1700 | 1730 | CO then RD |
| 102-0070 | 425 Cypert Bayou Rd | 2026-01-21 | CB-3413 | N9055678 | 341349 | 341427 | 780 | SR81402040 | 6.1 | 0 | 356 | 3560 | 4340 | 5260 | CO then RD |
| 102-0160 | 737 Cypert Bayou Rd | 2026-01-21 | CB-3414 | H4105832 | 768432 | 768469 | 370 | SR81402043 | 3.7 | 0 | 166 | 1660 | 2030 | 2351 | CO then RD |
| 102-0170 | 762 Cypert Bayou Rd | 2026-01-21 | CB-3415 | H4374204 | 417140 | 417178 | 380 | SR81402048 | 6.5 | 0 | 161 | 1610 | 1990 | 1825 | CO then RD |
| 102-0180 | 792 Cypert Bayou Rd | 2026-01-21 | CB-3416 | B6192050 | 665097 | 665139 | 420 | SR81402052 | 7.1 | 0 | 179 | 1790 | 2210 | 2686 | CO then RD |
| 102-0190 | 825 Cypert Bayou Rd | 2026-01-21 | CB-3417 | H7258503 | 172336 | 172373 | 370 | SR81402059 | 9.3 | 0 | 151 | 1510 | 1880 | 2902 | CO then RD |
| 102-0200 | 876 Cypert Bayou Rd | 2026-01-22 | CB-3419 | H8396241 | 98753 | 98867 | 1140 | SR81402072 | 2.4 | 0 | 518 | 5180 | 6320 | 6526 | CO then RD |
| 102-0220 | 982 Cypert Bayou Rd | 2026-01-22 | CB-3420 | N7758494 | 248202 | 248366 | 1640 | SR81402079 | 4.9 | 0 | 728 | 7280 | 8920 | 7480 | CO then RD |
| 102-0430 | 1650 Cypert Bayou Rd | 2026-01-22 | CB-3421 | N9572561 | 102563 | 102794 | 2310 | SR81402082 | 6.1 | 0 | 743 | 7430 | 9740 | 8682 | CO then RD |
| 102-0440 | 1688 Cypert Bayou Rd | 2026-01-22 | CB-3422 | N6824737 | 344843 | 344895 | 520 | SR81402086 | 1.2 | 0 | 154 | 1540 | 2060 | 2165 | CO then RD |
| 102-0470 | 1796 Cypert Bayou Rd | 2026-01-22 | CB-3423 | N4982621 | 664714 | 664805 | 910 | SR81402094 | 0.3 | 0 | 485 | 4850 | 5760 | 5604 | CO then RD |
| 102-0650 | 2389 Cypert Bayou Rd | 2026-01-22 | CB-3424 | N3618513 | 480319 | 480355 | 3600 | SR81402097 | 14 | 0 | 127 | 12700 | 16300 | 16308 | CO then RD |
| 102-0690 | 2501 Cypert Bayou Rd | 2026-01-22 | CB-3425 | N3541141 | 770645 | 770706 | 610 | SR81402098 | 3.1 | 0 | 252 | 2520 | 3130 | 3509 | CO then RD |
| 103-0040 | 349 Old Gin Rd | 2026-01-22 | CB-3427 | H5483610 | 206211 | 206341 | 1300 | SR81402104 | 3.5 | 0 | 523 | 5230 | 6530 | 7368 | CO then RD |
| 103-0130 | 623 Old Gin Rd | 2026-01-23 | CB-3428 | H4941074 | 232357 | 232552 | 1950 | SR81402110 | 5.2 | 0 | 671 | 6710 | 8660 | 9150 | CO then RD |
| 103-0170 | 757 Old Gin Rd | 2026-01-23 | CB-3429 | B6515644 | 505792 | 505894 | 1020 | SR81402112 | 9.2 | 0 | 331 | 3310 | 4330 | 4700 | CO then RD |
| 103-0180 | 771 Old Gin Rd | 2026-01-23 | CB-3430 | H7857072 | 582651 | 582775 | 1240 | SR81402120 | 4.9 | 0 | 378 | 3780 | 5020 | 7673 | CO then RD |
| 103-0200 | 839 Old Gin Rd | 2026-01-23 | CB-3431 | B7638920 | 182753 | 182836 | 830 | SR81402124 | 3.3 | 0 | 444 | 4440 | 5270 | 6697 | CO then RD |
| 103-0240 | 983 Old Gin Rd | 2026-01-23 | CB-3432 | B6374994 | 391458 | 391518 | 6000 | SR81402126 | 59 | 0 | 200 | 20000 | 26000 | 27800 | CO then RD |
| 103-0290 | 1205 Old Gin Rd | 2026-01-23 | CB-3433 | N3695256 | 769543 | 769657 | 1140 | SR81402132 | 6.5 | 0 | 395 | 3950 | 5090 | 5390 | CO then RD |
| 103-0360 | 1428 Old Gin Rd | 2026-01-23 | CB-3434 | H5534018 | 439551 | 439602 | 510 | SR81402135 | 9.4 | 0 | 195 | 1950 | 2460 | 2677 | CO then RD |
| 103-0370 | 1449 Old Gin Rd | 2026-01-23 | CB-3435 | B4532210 | 746667 | 746684 | 1700 | SR81402142 | 59 | 0 | 81 | 8100 | 9800 | 9625 | CO then RD |
| 103-0490 | 1884 Old Gin Rd | 2026-01-23 | CB-3436 | N4031381 | 96822 | 96870 | 4800 | SR81402144 | 28 | 0 | 144 | 14400 | 19200 | 21525 | CO then RD |
| 103-0580 | 2177 Old Gin Rd | 2026-01-28 | CB-3437 | H5451284 | 157030 | 157095 | 650 | SR81402151 | 6.3 | 0 | 75 | 750 | 1400 | 2257 | CO then RD |
| 103-0590 | 2191 Old Gin Rd | 2026-01-28 | CB-3438 | N7965902 | 405028 | 405114 | 860 | SR81402154 | 7.3 | 0 | 131 | 1310 | 2170 | 1767 | CO then RD |
| 103-0600 | 2225 Old Gin Rd | 2026-01-28 | CB-3439 | N6499957 | 167375 | 167509 | 1340 | SR81402156 | 5.7 | 0 | 247 | 2470 | 3810 | 5069 | CO then RD |

… (114 more rows in the original file)

**Sheet: Low battery radios**

| Radios reporting a low battery in every reading since they were set |   |   |   |   |
|---|---|---|---|---|
| 16 radios, none more than three months old. Their readings are good and are billed. Keoni Sims raises them with Saline Fork and Sorrel before they go silent. |   |   |   |   |
| Service | Address | Radio | Meter | Set on |
| 101-0450 | 1749 Sandhill Rd | 0147044276 | SR81400352 | 2025-12-03 |
| 101-0510 | 1939 Sandhill Rd | 0146559344 | SR81401940 | 2026-01-19 |
| 102-0020 | 232 Cypert Bayou Rd | 0146925065 | SR81402030 | 2026-01-21 |
| 102-0130 | 637 Cypert Bayou Rd | 0140647362 | SR81400517 | 2025-12-08 |
| 102-0430 | 1650 Cypert Bayou Rd | 0142758266 | SR81402082 | 2026-01-22 |
| 102-0690 | 2501 Cypert Bayou Rd | 0143844196 | SR81402098 | 2026-01-22 |
| 103-0400 | 1578 Old Gin Rd | 0146276706 | SR81400825 | 2025-12-16 |
| 103-0540 | 2039 Old Gin Rd | 0142778950 | SR81400873 | 2025-12-16 |
| 103-0680 | 2454 Old Gin Rd | 0147761994 | SR81400908 | 2025-12-17 |
| 103-0710 | 2573 Old Gin Rd | 0148182457 | SR81402167 | 2026-01-28 |
| 103-0870 | 2957 Old Gin Rd | 0149322489 | SR81402240 | 2026-01-30 |
| 104-0300 | 1458 Hwy 236 N | 0149465545 | SR81402280 | 2026-01-30 |
| 104-0870 | 3281 Hwy 236 N | 0146183581 | SR81402356 | 2026-02-03 |
| 104-1200 | 4522 Hwy 236 N | 0147381966 | SR81402417 | 2026-02-04 |
| 104-1260 | 4722 Hwy 236 N | 0144803944 | SR81401284 | 2025-12-31 |
| 106-0520 | 2098 Levee Rd | 0141057070 | SR81402619 | 2026-02-11 |

## CBWA\_bridge\_memo.docx

[Open the file](output/CBWA_bridge_memo.docx) · Word document, 42 KB

#### RegiLink to TapLedger for Cypert Bayou

**To:** Rosemary Perry **From:** Opal Luna **Date:** Wednesday, February 18, 2026

##### February batch header

| **CLIENT_CD** | **CYCLE** | **CYCLE_DT** | **SOURCE_CD** | **EXP_LINES** | **EXP_HASH**  |
|---------------|-----------|--------------|---------------|---------------|---------------|
| CBWA          | 2026-02   | 2026-02-15   | REGILINK      | **790**       | **103421375** |

| **Lines**          | **Count** | **Sum of CUR_READ** |
|--------------------|-----------|---------------------|
| RD, actual reading | 597       | 23,066,055          |
| RD, estimated      | 6         | 733,037             |
| CO, meter changed  | 178       | 79,622,283          |
| HD, held           | 9         | 0                   |
| **Total**          | **790**   | **103,421,375**     |

That covers all 612 active services. Of the 597 actual readings, 541 came by radio, 42 from Sean, and 14 from old meters Saline Fork took out on the 16th and 17th. The 603 services billed come to 4.22 million gallons. The same services were billed 4.09 million in January and 4.10 million last February.

##### What I need from you

1.  **Call Saline Fork Thursday about three old meters** in its Benton yard: tickets CB-3387, CB-3494 and CB-3553. The final readings on the log cannot be right. If it sends photos before you post on Friday, Keoni can rebuild the batch and those three bills go out Monday.

2.  **Send the last page to Dana.** It has six meters for Ryan to check by February 25, two leaks, and two inactive services with water passing.

3.  **Expect to rebill two January accounts.** The radios at 103-0410 and 103-0420 look crossed, so each was probably billed for the other's water: 8,280 gallons where it should be 2,370, and 2,650 where it should be 8,560. Wait for Ryan's check.

**The script has not yet run on a SQL Server.** I do not have one to use. I ran its logic against Keoni's extracts in a stand-in, with TapLedger's own line and posting checks copied from their schema. It gave the same 790 lines as the batch file, which I worked out separately. Thursday's run on the test copy is the first real one, so do not skip it.

##### How it works

The bridge has its own database on PCB-SQL01. Each night it copies what is new from RegiLink, including late readings and corrections. From the 16th it drafts the batch each morning, so you can see problems early. On the 19th it puts the batch in TapLedger, open, for you to review. It never posts.

For each radio it takes the last real reading before midnight Central at the end of the 15th. RegiLink keeps time in UTC, so the cutoff is converted, daylight saving included. Values RegiLink filled in are never used. If the radio was silent, a real reading up to three days old is used; after that the service is estimated or held, as Dana's rules say.

Keoni has one monthly job. By the 18th he saves Saline Fork's log and Sean's readings as CSV files and loads each with one command. February's are already in the script. Nobody keys a reading. If the log is short, RegiLink has stopped, or fewer than 95% of services have an actual reading, the bridge does not send. The task shows as failed, the log says why, and it tries again the next night. Keoni should look each 19th.

##### When it runs

| **Central time**      | **What**                                                                                       |
|-----------------------|------------------------------------------------------------------------------------------------|
| 1:00 to about 2:40 AM | TapLedger maintenance. Nothing else can log in.                                                |
| 3:00 to 3:25 AM       | Backup                                                                                         |
| 4:20 to about 4:35 AM | RegiLink agent brings in new readings                                                          |
| **4:45 AM daily**     | **The bridge.** Windows Task Scheduler starts it, because SQL Server Express has no scheduler. |
| 5:30 AM               | Offsite backup copy                                                                            |

##### Where the hourly readings go

They go in the bridge's database, every hour for every radio, for 36 months. They cannot go in TapLedger. Its terms do not allow it, its releases would drop them, and it already holds 8.4 GB of the 10 GB that free SQL Server allows each database. All 11,400 radios for 36 months need about 7.5 GB at the very most, so one bridge database holds all four associations with no license to buy.

One command shows any service for any month, hour by hour, with filled-in values marked. For now it runs on the server. Keoni can put it behind an Excel sheet for your desk.

**RegiLink deletes readings after 45 days.** Thursday's first pull will reach back to about January 5. The hours from December 1 to January 4 are gone from our copy. Keoni should ask Sorrel whether the hosted system still has them.

##### What I decided, and why

- **Nine services are held.** Two pairs have radios that look crossed, three have bad old finals, and two have no reading after two estimates, which is the limit. The walk-behind caught half of the first pair. The second pair, 104-0880 and 104-0890, was set after the walk-behind. I found it by comparing each new meter with its service's past use. The bridge repeats that test every month.

- **Two very high bills go out as read.** At 103-0630 and 103-0740 the register climbed every day since the jump, and every hour on the 15th and 16th, so rule C-6(b) is met.

- **The batch goes on the 19th, not the 16th.** Hand readings count through the 18th, and 23 radios sent their closing reading 16 hours or more late this month.

- **Meter size comes from TapLedger, not RegiLink.** RegiLink has six 1-inch meters down as 5/8-inch, so its screen shows a tenth of their gallons.

- **We stay inside the support terms.** The bridge reads TapLedger and inserts only into XREAD_HDR and XREAD_IN. It adds a login there and nothing else.

##### Thursday and Friday

1.  Keoni runs bridge.sql with TAPLEDGER_TEST on the database line. He should see 790 and 103421375. If a silent radio has phoned in since Tuesday the totals will move, and the report he gets will show that service changed.

2.  You post the batch on the test copy from Batch Review. That proves it will post.

3.  He changes the line to TAPLEDGER and runs it again. Windows asks for the svc_bridge password. He then runs the new task once by hand and checks that it ends with 0x0.

4.  Friday you review and post. TapLedger should flag two services H, the leaks, and 52 L. The L flags are meters changed late in the period, with only days of use on the new one.

5.  Friday morning he checks that the backup picked up BRIDGE_TAPLEDGER.

**If Thursday goes badly,** load the batch file. Enter the header first, with the totals above. Then insert the lines one at a time in LINE_NO order, with the new batch number in place of 0. TapLedger checks only one line per insert, so a bulk load will not post. READ_CD on the HD lines is a blank, not a null. The bridge will see the batch is there and will not send a second one.

##### Still open

- **Held services with a meter change.** Five of the nine are in this spot: 101-0340, 104-0880, 104-0890, 104-1140 and 106-0890. TapLedger will not take a January or February change in the March batch, and the guide does not say how to enter one when a hold is released. Please ask Corbett if you have not done it before. Anything settled before you post avoids the question.

- **Nine radios have gone silent** and 16 more have reported a low battery since they were new. Both lists are in the workbook for Saline Fork and Sorrel.

- **The other three associations** each need one settings row and their change-out log. I need their closing day, and whether their billing rules match Dana's.

- **TapLedger itself** is growing about 0.8 GB a year and reaches its 10 GB limit around spring 2028. The bridge does not change that.

#### Cypert Bayou: February bills and meters to check

**To:** Dana Thompson, Cypert Bayou Water Association  
**From:** Palarm Creek Utility Billing **Date:** February 18, 2026

February bills go out Monday, February 23. Of your 612 active services, 603 will be billed and **9 are held** until a reading is checked. Six of the 603 are estimated.

##### For Ryan, by Wednesday, February 25

[TABLE]

The other three held bills are not for Ryan. The contractor wrote down a final reading that cannot be right on the old meter at 1343 Sandhill Rd, 4243 Hwy 236 N and 3225 Levee Rd. Those meters are in its yard, and we are asking for them to be read again.

##### Please call these two members by Friday, February 20

- **2317 Old Gin Rd** (103-0630) used 31,430 gallons, against a usual 3,600. The jump came around January 25.

- **2611 Old Gin Rd** (103-0740) used 29,960 gallons, against a usual 3,100. The jump came around January 29.

Both look like leaks. At last look, the evening of February 16, water was still running every hour, day and night. The hourly record shows the water passed, so under your rule C-6 these bills go out as read.

##### Before March 15

We could not read two old-style meters: the gate was locked at 1926 Hwy 236 N, and a car was over the box at 1077 Levee Rd. Please ask both members for access. Levee Rd has now been estimated twice and cannot be again.

Seven other radios stopped reporting in the past few weeks. We will take those up with the contractor. One, at 1347 Cypert Bayou Rd, has also been estimated twice, so Ryan may need to read it if the radio is not fixed in time.

##### January bills

If the radios at 1601 and 1652 Old Gin Rd were mixed up, their January bills were wrong as well, one high and one low. Once Ryan has checked, we will rebill both for January.

##### Hourly readings

We will keep every hourly reading from every radio meter for 36 months, as your board voted. Call us with the member on the line and we can bring up any service for any month, hour by hour. When a radio was out of touch, those hours are marked as not actual readings unless the radio sends them later. Our record will start about January 5. Earlier hours had already dropped out of our copy, and we are asking the meter company whether it still has them.
