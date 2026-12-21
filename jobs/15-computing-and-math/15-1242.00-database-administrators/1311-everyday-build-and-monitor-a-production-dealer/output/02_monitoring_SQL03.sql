/* ---------------------------------------------------------------------------
   Change  : CR-2611-07
   Server  : ACFS-SQL03
   File    : 02_monitoring_SQL03.sql
   Purpose : Monitoring for the whole server: watch list rev 3, items M01 to
             M10, collecting and alerting. ACFS-DB-07 rev D section 6.
   Order   : 1. 01_create_BR_LORDSHIP.sql
             2. BurnRate_8.4.2_schema.sql      (D. Johnson)
             3. 02_monitoring_SQL03.sql        <- this file
             4. 03_check_BR_LORDSHIP.sql
   Author  : M. Delgado
   Date    : 2026-11-17

   Run     : sqlcmd -S ACFS-SQL03 -E -b -i 02_monitoring_SQL03.sql
             Needs sysadmin. Expect one to three minutes; the last step runs
             every job once and waits for it.

   What it makes
     DBAdmin, schema mon   tables, one procedure per item, limits, keep periods
     Agent jobs            job                           items     runs
                           ACFS Mon - Blocking           M04       1 minute
                           ACFS Mon - Log and memory     M03, M07  5 minutes
                           ACFS Mon - Disk and waits     M05, M06  15 minutes
                           ACFS Mon - Backup age         M09       15 minutes
                           ACFS Mon - Space              M01, M02  1 hour
                           ACFS Mon - Heaviest queries   M08       daily 05:30
                           ACFS Mon - Purge              keep      daily 04:45
     Agent alerts          13, for M10
   Nothing is added to any dealer database. A new dealer is picked up by
   itself the next time each job runs.

   Running it again is safe. Tables and their history stay, limits that have
   been changed stay changed, and code, jobs and alerts are put back to what is
   in this file. A changed limit shows as FAIL in 03_check, on purpose.

   It sends one mail marked TEST to DBA Weekday. It does not test-page DBA OnCall.

   To change a limit:
       UPDATE DBAdmin.mon.Limit SET WarnAt = 12
       WHERE ItemNo = 'M01' AND LimitName = 'Percent free' AND DatabaseName = N'*';
   To override it for one database, add a row with that database's name. The row
   replaces all three values, and NULL means no alert:
       INSERT DBAdmin.mon.Limit (ItemNo, LimitName, DatabaseName, WarnAt, PageAt, RuleValue, Note)
       VALUES ('M03', 'Percent used', N'BR_LORDSHIP', 70, 85, NULL, N'Reason');

   Space: about 0.2 GB for each dealer at the full keep periods, so the 10 GB
   DBAdmin file is enough. That is 90 days at 96 samples a day for some 20 files
   and 20 waits, 25 months of hourly space rows, and query text at 10 KB a row.
   A long blocking spell adds to that.
   --------------------------------------------------------------------------- */

SET NOCOUNT ON;
SET QUOTED_IDENTIFIER ON;
SET ANSI_NULLS ON;
GO
USE [master];
GO

/* ---------------------------------------------------------------------------
   1. Checks. Nothing has changed yet. NOEXEC switches off every later batch,
      in case the file is ever run without -b.
   --------------------------------------------------------------------------- */
DECLARE @Server nvarchar(128) = CAST(SERVERPROPERTY('ServerName') AS nvarchar(128));
DECLARE @Missing nvarchar(1000);

IF @Server <> N'ACFS-SQL03'
BEGIN
    RAISERROR(N'STOPPED, nothing changed: this is %s, not ACFS-SQL03.', 16, 1, @Server);
    SET NOEXEC ON;
END;

SELECT @Missing = STRING_AGG(m.What, N'; ')
FROM (VALUES
    (N'sysadmin membership',
        CASE WHEN IS_SRVROLEMEMBER('sysadmin') = 1 THEN 1 ELSE 0 END),
    (N'database DBAdmin',
        CASE WHEN DB_ID(N'DBAdmin') IS NOT NULL THEN 1 ELSE 0 END),
    (N'SQL Server Agent running',
        (SELECT COUNT(*) FROM sys.dm_server_services
         WHERE servicename LIKE N'SQL Server Agent%' AND status_desc = N'Running')),
    (N'mail profile ACFS Alerts',
        (SELECT COUNT(*) FROM msdb.dbo.sysmail_profile WHERE name = N'ACFS Alerts')),
    (N'enabled operator DBA Weekday',
        (SELECT COUNT(*) FROM msdb.dbo.sysoperators WHERE name = N'DBA Weekday' AND enabled = 1)),
    (N'enabled operator DBA OnCall',
        (SELECT COUNT(*) FROM msdb.dbo.sysoperators WHERE name = N'DBA OnCall' AND enabled = 1))
) AS m (What, Found)
WHERE m.Found = 0;

IF @Missing IS NOT NULL
BEGIN
    RAISERROR(N'STOPPED, nothing changed. Missing: %s', 16, 1, @Missing);
    SET NOEXEC ON;
END;
GO
USE [DBAdmin];
GO

/* ---------------------------------------------------------------------------
   2. Schema and tables
      Sample times are datetimeoffset: they read as local time but stay in order
      through the hour that repeats when the clocks go back.
   --------------------------------------------------------------------------- */
IF SCHEMA_ID(N'mon') IS NULL
    EXEC (N'CREATE SCHEMA [mon] AUTHORIZATION [dbo];');
GO

-- Limits. DatabaseName '*' is the server-wide row; a row with a database name wins.
IF OBJECT_ID(N'mon.Limit', N'U') IS NULL
CREATE TABLE mon.Limit (
    ItemNo        char(3)         NOT NULL,
    LimitName     varchar(40)     NOT NULL,
    DatabaseName  sysname         NOT NULL CONSTRAINT DF_Limit_DatabaseName DEFAULT (N'*'),
    WarnAt        decimal(9,2)    NULL,      -- mail to DBA Weekday
    PageAt        decimal(9,2)    NULL,      -- page to DBA OnCall
    RuleValue     decimal(9,2)    NULL,      -- a setting that is not itself an alert level
    Note          nvarchar(200)   NULL,
    CONSTRAINT PK_Limit PRIMARY KEY CLUSTERED (ItemNo, LimitName, DatabaseName)
);

-- Keep periods, read by mon.PurgeHistory.
IF OBJECT_ID(N'mon.KeepPeriod', N'U') IS NULL
CREATE TABLE mon.KeepPeriod (
    ItemNo      char(3)      NOT NULL,
    TableName   sysname      NOT NULL,
    TimeColumn  sysname      NOT NULL,
    KeepFor     int          NOT NULL,
    KeepUnit    varchar(6)   NOT NULL CONSTRAINT CK_KeepPeriod_Unit CHECK (KeepUnit IN ('months', 'days')),
    CONSTRAINT PK_KeepPeriod PRIMARY KEY CLUSTERED (TableName)
);

-- M01
IF OBJECT_ID(N'mon.FileSpace', N'U') IS NULL
CREATE TABLE mon.FileSpace (
    SampledAt      datetimeoffset(0)     NOT NULL,
    SampleId       bigint IDENTITY(1,1)  NOT NULL,
    DatabaseName   sysname               NOT NULL,
    FileId         int                   NOT NULL,
    LogicalName    sysname               NOT NULL,
    FilegroupName  sysname               NULL,
    SizeMB         decimal(12,1)         NOT NULL,
    UsedMB         decimal(12,1)         NOT NULL,
    FreeMB         AS (SizeMB - UsedMB),
    FreePct        AS (CAST(100.0 * (SizeMB - UsedMB) / NULLIF(SizeMB, 0) AS decimal(5,2))),
    MaxSizeMB      decimal(12,1)         NULL,      -- NULL = no maximum set
    CONSTRAINT PK_FileSpace PRIMARY KEY CLUSTERED (SampledAt, SampleId)
);

-- M02
IF OBJECT_ID(N'mon.VolumeSpace', N'U') IS NULL
CREATE TABLE mon.VolumeSpace (
    SampledAt       datetimeoffset(0)     NOT NULL,
    SampleId        bigint IDENTITY(1,1)  NOT NULL,
    Volume          nvarchar(256)         NOT NULL,
    VolumeLabel     nvarchar(256)         NULL,
    TotalGB         decimal(12,2)         NOT NULL,
    FreeGB          decimal(12,2)         NOT NULL,
    FreePct         AS (CAST(100.0 * FreeGB / NULLIF(TotalGB, 0) AS decimal(5,2))),
    OnlyHoldsTempdb bit                   NOT NULL,
    CONSTRAINT PK_VolumeSpace PRIMARY KEY CLUSTERED (SampledAt, SampleId)
);

-- M03
IF OBJECT_ID(N'mon.LogUse', N'U') IS NULL
CREATE TABLE mon.LogUse (
    SampledAt     datetimeoffset(0)     NOT NULL,
    SampleId      bigint IDENTITY(1,1)  NOT NULL,
    DatabaseName  sysname               NOT NULL,
    LogSizeMB     decimal(12,1)         NOT NULL,
    UsedPct       decimal(5,2)          NOT NULL,
    HeldBy        nvarchar(60)          NULL,      -- sys.databases.log_reuse_wait_desc
    CONSTRAINT PK_LogUse PRIMARY KEY CLUSTERED (SampledAt, SampleId)
);

-- M04. One row for each blocked session, only when something is blocked.
IF OBJECT_ID(N'mon.Blocking', N'U') IS NULL
CREATE TABLE mon.Blocking (
    SampledAt          datetimeoffset(0)     NOT NULL,
    SampleId           bigint IDENTITY(1,1)  NOT NULL,
    DatabaseName       sysname               NULL,
    BlockedSession     int                   NOT NULL,
    DirectBlocker      int                   NOT NULL,
    HeadSession        int                   NOT NULL,
    WaitType           nvarchar(60)          NULL,
    WaitSeconds        decimal(12,1)         NOT NULL,
    WaitResource       nvarchar(256)         NULL,
    BlockedHost        nvarchar(128)         NULL,
    BlockedProgram     nvarchar(128)         NULL,
    BlockedLogin       nvarchar(128)         NULL,
    BlockedStatement   nvarchar(4000)        NULL,      -- 4,000 characters is enough to recognise
    HeadHost           nvarchar(128)         NULL,      -- a statement and keeps a long blocking
    HeadProgram        nvarchar(128)         NULL,      -- spell from filling DBAdmin
    HeadLogin          nvarchar(128)         NULL,
    HeadLoginTime      datetime              NULL,
    HeadStatus         nvarchar(30)          NULL,
    HeadOpenTrans      int                   NULL,
    HeadStatement      nvarchar(4000)        NULL,
    CONSTRAINT PK_Blocking PRIMARY KEY CLUSTERED (SampledAt, SampleId)
);

-- M05, with the counters as they stood at the last sample
IF OBJECT_ID(N'mon.DiskResponse', N'U') IS NULL
CREATE TABLE mon.DiskResponse (
    SampledAt     datetimeoffset(0)     NOT NULL,
    SampleId      bigint IDENTITY(1,1)  NOT NULL,
    IntervalSec   int                   NOT NULL,
    DatabaseName  sysname               NOT NULL,
    FileId        int                   NOT NULL,
    LogicalName   sysname               NOT NULL,
    FileType      nvarchar(60)          NOT NULL,      -- ROWS or LOG
    Reads         bigint                NOT NULL,
    Writes        bigint                NOT NULL,
    AvgReadMs     decimal(12,2)         NULL,          -- NULL = no reads in the interval
    AvgWriteMs    decimal(12,2)         NULL,
    CONSTRAINT PK_DiskResponse PRIMARY KEY CLUSTERED (SampledAt, SampleId)
);

IF OBJECT_ID(N'mon.DiskLastSample', N'U') IS NULL
CREATE TABLE mon.DiskLastSample (
    DatabaseName  sysname            NOT NULL,
    FileId        int                NOT NULL,
    SampledAt     datetimeoffset(0)  NOT NULL,
    SqlStartedAt  datetime           NOT NULL,
    Reads         bigint             NOT NULL,
    Writes        bigint             NOT NULL,
    ReadStallMs   bigint             NOT NULL,
    WriteStallMs  bigint             NOT NULL,
    CONSTRAINT PK_DiskLastSample PRIMARY KEY CLUSTERED (DatabaseName, FileId)
);

-- M06, the same way
IF OBJECT_ID(N'mon.Waits', N'U') IS NULL
CREATE TABLE mon.Waits (
    SampledAt    datetimeoffset(0)     NOT NULL,
    SampleId     bigint IDENTITY(1,1)  NOT NULL,
    IntervalSec  int                   NOT NULL,
    RankNo       int                   NOT NULL,
    WaitType     nvarchar(60)          NOT NULL,
    WaitMs       bigint                NOT NULL,
    WaitCount    bigint                NOT NULL,
    SignalMs     bigint                NOT NULL,
    CONSTRAINT PK_Waits PRIMARY KEY CLUSTERED (SampledAt, SampleId)
);

IF OBJECT_ID(N'mon.WaitsLastSample', N'U') IS NULL
CREATE TABLE mon.WaitsLastSample (
    WaitType      nvarchar(60)       NOT NULL,
    SampledAt     datetimeoffset(0)  NOT NULL,
    SqlStartedAt  datetime           NOT NULL,
    WaitMs        bigint             NOT NULL,
    WaitCount     bigint             NOT NULL,
    SignalMs      bigint             NOT NULL,
    CONSTRAINT PK_WaitsLastSample PRIMARY KEY CLUSTERED (WaitType)
);

IF OBJECT_ID(N'mon.IdleWait', N'U') IS NULL
CREATE TABLE mon.IdleWait (
    WaitType  nvarchar(60)  NOT NULL,
    CONSTRAINT PK_IdleWait PRIMARY KEY CLUSTERED (WaitType)
);

-- M07
IF OBJECT_ID(N'mon.Memory', N'U') IS NULL
CREATE TABLE mon.Memory (
    SampledAt      datetimeoffset(0)     NOT NULL,
    SampleId       bigint IDENTITY(1,1)  NOT NULL,
    SqlStartedAt   datetime              NOT NULL,
    PageLifeSec    bigint                NOT NULL,
    GrantsPending  bigint                NOT NULL,
    CONSTRAINT PK_Memory PRIMARY KEY CLUSTERED (SampledAt, SampleId)
);

-- M08. One row for each plan and ranking.
IF OBJECT_ID(N'mon.HeavyQuery', N'U') IS NULL
CREATE TABLE mon.HeavyQuery (
    SampledAt        datetimeoffset(0)     NOT NULL,
    SampleId         bigint IDENTITY(1,1)  NOT NULL,
    DayCovered       date                  NOT NULL,
    DatabaseName     sysname               NOT NULL,
    RankedBy         varchar(8)            NOT NULL,      -- DURATION or READS
    RankNo           int                   NOT NULL,
    QueryId          bigint                NOT NULL,
    PlanId           bigint                NOT NULL,
    Runs             bigint                NOT NULL,
    TotalDurationMs  decimal(19,1)         NOT NULL,
    AvgDurationMs    decimal(19,3)         NOT NULL,
    AvgCpuMs         decimal(19,3)         NOT NULL,
    TotalReads       decimal(19,0)         NOT NULL,      -- 8 KB pages
    AvgReads         decimal(19,1)         NOT NULL,
    QueryText        nvarchar(max)         NULL,
    CONSTRAINT PK_HeavyQuery PRIMARY KEY CLUSTERED (SampledAt, SampleId)
);

-- M09
IF OBJECT_ID(N'mon.BackupAge', N'U') IS NULL
CREATE TABLE mon.BackupAge (
    SampledAt      datetimeoffset(0)     NOT NULL,
    SampleId       bigint IDENTITY(1,1)  NOT NULL,
    DatabaseName   sysname               NOT NULL,
    RecoveryModel  nvarchar(60)          NOT NULL,
    CreatedAt      datetimeoffset(0)     NOT NULL,
    LastFullAt     datetimeoffset(0)     NULL,
    LastLogAt      datetimeoffset(0)     NULL,
    CONSTRAINT PK_BackupAge PRIMARY KEY CLUSTERED (SampledAt, SampleId)
);

-- Every mail and page sent for M01 to M09. M10 is in the Agent alert history.
IF OBJECT_ID(N'mon.AlertLog', N'U') IS NULL
CREATE TABLE mon.AlertLog (
    SentAt         datetimeoffset(0)     NOT NULL,
    AlertId        bigint IDENTITY(1,1)  NOT NULL,
    ItemNo         char(3)               NOT NULL,
    ConditionName  varchar(60)           NOT NULL,
    ObjectName     nvarchar(400)         NOT NULL,
    Severity       varchar(4)            NOT NULL,      -- WARN or PAGE
    Detail         nvarchar(1000)        NULL,
    CONSTRAINT PK_AlertLog PRIMARY KEY CLUSTERED (SentAt, AlertId)
);

-- How each collector hands its alerts to mon.SendAlerts
IF TYPE_ID(N'mon.AlertList') IS NULL
    CREATE TYPE mon.AlertList AS TABLE (
        ItemNo         char(3)         NOT NULL,
        ConditionName  varchar(60)     NOT NULL,
        ObjectName     nvarchar(400)   NOT NULL,
        Severity       varchar(4)      NOT NULL,
        Detail         nvarchar(1000)  NULL
    );
GO

/* ---------------------------------------------------------------------------
   3. Limits, keep periods and idle waits. Adds only what is not there yet.
   --------------------------------------------------------------------------- */
INSERT mon.Limit (ItemNo, LimitName, DatabaseName, WarnAt, PageAt, RuleValue, Note)
SELECT v.ItemNo, v.LimitName, v.DatabaseName, v.WarnAt, v.PageAt, v.RuleValue, v.Note
FROM (VALUES
    ('M01', 'Percent free',             N'*',       15,   8,    NULL, N'Alert when under'),
    ('M02', 'Percent free',             N'*',       20,   10,   NULL, N'Alert when under'),
    ('M02', 'Percent free',             N'tempdb',  NULL, NULL, NULL, N'A volume that holds only tempdb is full on purpose: record, no alert'),
    ('M03', 'Percent used',             N'*',       60,   80,   NULL, N'Alert when over'),
    ('M04', 'Seconds blocked',          N'*',       30,   120,  NULL, N'Alert when over'),
    ('M05', 'Data file read ms',        N'*',       20,   NULL, NULL, N'Alert when the interval average is over'),
    ('M05', 'Log file write ms',        N'*',       5,    NULL, NULL, N'Alert when the interval average is over'),
    ('M05', 'Least I/Os to alert',      N'*',       NULL, NULL, 500,  N'Of that kind, in the interval'),
    ('M06', 'Wait types kept',          N'*',       NULL, NULL, 20,   N'Top n by wait time'),
    ('M07', 'Page life seconds',        N'*',       3000, NULL, NULL, N'Alert when under'),
    ('M07', 'Grants pending',           N'*',       0,    NULL, NULL, N'Alert when over'),
    ('M07', 'Samples running',          N'*',       NULL, NULL, 3,    N'Condition must hold for this many in a row'),
    ('M07', 'Quiet minutes at restart', N'*',       NULL, NULL, 60,   N'No alert this soon after SQL Server starts'),
    ('M08', 'Queries kept',             N'*',       NULL, NULL, 25,   N'Top n by duration and top n by reads'),
    ('M09', 'Full backup hours',        N'*',       NULL, 26,   NULL, N'Alert when older'),
    ('M09', 'Log backup minutes',       N'*',       NULL, 30,   NULL, N'Alert when older; not for SIMPLE'),
    ('M09', 'New database minutes',     N'*',       NULL, NULL, 60,   N'A database younger than this gets a pass'),
    ('M10', 'Minutes between pages',    N'*',       NULL, NULL, 15,   N'Set on each Agent alert when this script runs'),
    ('ALL', 'Minutes before repeat',    N'*',       NULL, NULL, 60,   N'Same condition on the same object')
) AS v (ItemNo, LimitName, DatabaseName, WarnAt, PageAt, RuleValue, Note)
WHERE NOT EXISTS (SELECT 1 FROM mon.Limit AS l
                  WHERE l.ItemNo = v.ItemNo AND l.LimitName = v.LimitName AND l.DatabaseName = v.DatabaseName);

INSERT mon.KeepPeriod (ItemNo, TableName, TimeColumn, KeepFor, KeepUnit)
SELECT v.ItemNo, v.TableName, v.TimeColumn, v.KeepFor, v.KeepUnit
FROM (VALUES
    ('M01', N'FileSpace',    N'SampledAt', 25, 'months'),
    ('M02', N'VolumeSpace',  N'SampledAt', 25, 'months'),
    ('M03', N'LogUse',       N'SampledAt', 90, 'days'),
    ('M04', N'Blocking',     N'SampledAt', 90, 'days'),
    ('M05', N'DiskResponse', N'SampledAt', 90, 'days'),
    ('M06', N'Waits',        N'SampledAt', 90, 'days'),
    ('M07', N'Memory',       N'SampledAt', 90, 'days'),
    ('M08', N'HeavyQuery',   N'SampledAt', 90, 'days'),
    ('M09', N'BackupAge',    N'SampledAt', 90, 'days'),
    ('ALL', N'AlertLog',     N'SentAt',    90, 'days')      -- not on the watch list; 90 days to match most samples
) AS v (ItemNo, TableName, TimeColumn, KeepFor, KeepUnit)
WHERE NOT EXISTS (SELECT 1 FROM mon.KeepPeriod AS k WHERE k.TableName = v.TableName);

-- M06: waits of background threads with nothing to do. Waits that can slow a
-- user down (CXPACKET, CXCONSUMER, EXECSYNC and so on) are not in this list.
INSERT mon.IdleWait (WaitType)
SELECT v.WaitType
FROM (VALUES
    (N'AZURE_IMDS_VERSIONS'), (N'BROKER_EVENTHANDLER'), (N'BROKER_RECEIVE_WAITFOR'), (N'BROKER_TASK_STOP'),
    (N'BROKER_TO_FLUSH'), (N'BROKER_TRANSMITTER'), (N'CHECKPOINT_QUEUE'), (N'CHKPT'),
    (N'CLR_AUTO_EVENT'), (N'CLR_MANUAL_EVENT'), (N'CLR_SEMAPHORE'), (N'DBMIRROR_DBM_EVENT'),
    (N'DBMIRROR_EVENTS_QUEUE'), (N'DBMIRROR_WORKER_QUEUE'), (N'DBMIRRORING_CMD'), (N'DIRTY_PAGE_POLL'),
    (N'DISPATCHER_QUEUE_SEMAPHORE'), (N'FSAGENT'), (N'FT_IFTS_SCHEDULER_IDLE_WAIT'), (N'FT_IFTSHC_MUTEX'),
    (N'HADR_CLUSAPI_CALL'), (N'HADR_FILESTREAM_IOMGR_IOCOMPLETION'), (N'HADR_LOGCAPTURE_WAIT'),
    (N'HADR_NOTIFICATION_DEQUEUE'), (N'HADR_TIMER_TASK'), (N'HADR_WORK_QUEUE'), (N'KSOURCE_WAKEUP'),
    (N'LAZYWRITER_SLEEP'), (N'LOGMGR_QUEUE'), (N'ONDEMAND_TASK_QUEUE'), (N'PARALLEL_REDO_DRAIN_WORKER'),
    (N'PARALLEL_REDO_LOG_CACHE'), (N'PARALLEL_REDO_TRAN_LIST'), (N'PARALLEL_REDO_WORKER_SYNC'),
    (N'PARALLEL_REDO_WORKER_WAIT_WORK'), (N'PREEMPTIVE_XE_GETTARGETSTATE'), (N'PVS_PREALLOCATE'),
    (N'PWAIT_ALL_COMPONENTS_INITIALIZED'), (N'PWAIT_DIRECTLOGCONSUMER_GETNEXT'),
    (N'PWAIT_EXTENSIBILITY_CLEANUP_TASK'), (N'QDS_ASYNC_QUEUE'),
    (N'QDS_CLEANUP_STALE_QUERIES_TASK_MAIN_LOOP_SLEEP'), (N'QDS_PERSIST_TASK_MAIN_LOOP_SLEEP'),
    (N'QDS_SHUTDOWN_QUEUE'), (N'REDO_THREAD_PENDING_WORK'), (N'REQUEST_FOR_DEADLOCK_SEARCH'),
    (N'RESOURCE_QUEUE'), (N'SERVER_IDLE_CHECK'), (N'SLEEP_BPOOL_FLUSH'), (N'SLEEP_DBSTARTUP'),
    (N'SLEEP_DCOMSTARTUP'), (N'SLEEP_MASTERDBREADY'), (N'SLEEP_MASTERMDREADY'), (N'SLEEP_MASTERUPGRADED'),
    (N'SLEEP_MSDBSTARTUP'), (N'SLEEP_SYSTEMTASK'), (N'SLEEP_TASK'), (N'SLEEP_TEMPDBSTARTUP'),
    (N'SNI_HTTP_ACCEPT'), (N'SOS_WORK_DISPATCHER'), (N'SP_SERVER_DIAGNOSTICS_SLEEP'),
    (N'SQLTRACE_BUFFER_FLUSH'), (N'SQLTRACE_INCREMENTAL_FLUSH_SLEEP'), (N'SQLTRACE_WAIT_ENTRIES'),
    (N'STARTUP_DEPENDENCY_MANAGER'), (N'UCS_SESSION_REGISTRATION'), (N'VDI_CLIENT_OTHER'),
    (N'WAIT_FOR_RESULTS'), (N'WAIT_XTP_CKPT_CLOSE'), (N'WAIT_XTP_HOST_WAIT'),
    (N'WAIT_XTP_OFFLINE_CKPT_NEW_LOG'), (N'WAIT_XTP_RECOVERY'), (N'WAITFOR'), (N'WAITFOR_TASKSHUTDOWN'),
    (N'XE_DISPATCHER_JOIN'), (N'XE_DISPATCHER_WAIT'), (N'XE_LIVE_TARGET_TVF'), (N'XE_TIMER_EVENT')
) AS v (WaitType)
WHERE NOT EXISTS (SELECT 1 FROM mon.IdleWait AS i WHERE i.WaitType = v.WaitType);
GO

/* ---------------------------------------------------------------------------
   4. Shared code
   --------------------------------------------------------------------------- */
-- The user databases that can be read right now, DBAdmin included.
CREATE OR ALTER VIEW mon.UserDatabase
AS
SELECT d.database_id, d.name, d.recovery_model_desc, d.log_reuse_wait_desc, d.create_date, d.is_query_store_on
FROM sys.databases AS d
WHERE d.database_id > 4                  -- 1 to 4 are master, tempdb, model and msdb
  AND d.state = 0                        -- online
  AND d.source_database_id IS NULL       -- not a database snapshot
  AND d.is_distributor = 0;
GO

-- The limit that applies to one database: its own row if it has one, else '*'.
CREATE OR ALTER FUNCTION mon.LimitFor (@ItemNo char(3), @LimitName varchar(40), @DatabaseName sysname)
RETURNS TABLE
AS
RETURN
    SELECT TOP (1) l.WarnAt, l.PageAt, l.RuleValue
    FROM mon.Limit AS l
    WHERE l.ItemNo = @ItemNo
      AND l.LimitName = @LimitName
      AND l.DatabaseName IN (N'*', @DatabaseName)
    ORDER BY CASE WHEN l.DatabaseName = N'*' THEN 1 ELSE 0 END;
GO

-- Sends what has not been sent in the last 60 minutes: one message for each
-- severity, however many rows there are, and logs it once it has gone.
CREATE OR ALTER PROCEDURE mon.SendAlerts
    @Alerts mon.AlertList READONLY
AS
BEGIN
    SET NOCOUNT ON;
    IF NOT EXISTS (SELECT 1 FROM @Alerts) RETURN;

    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(),
            @Server nvarchar(128) = CAST(SERVERPROPERTY('ServerName') AS nvarchar(128)),
            @Nl nvarchar(2) = NCHAR(13) + NCHAR(10),
            @Repeat int, @Severity varchar(4), @Operator sysname,
            @Rows int, @First nvarchar(600), @Subject nvarchar(256), @Body nvarchar(max);

    SELECT @Repeat = RuleValue FROM mon.LimitFor('ALL', 'Minutes before repeat', N'*');

    CREATE TABLE #Due (
        ItemNo char(3) NOT NULL, ConditionName varchar(60) NOT NULL, ObjectName nvarchar(400) NOT NULL,
        Severity varchar(4) NOT NULL, Detail nvarchar(1000) NULL);

    -- A warning is also held if the same condition was paged in the last hour.
    -- A page is never held by a warning. DATEDIFF counts clock minutes, so a
    -- condition seen by the hourly job is sent again the next hour, not the one after.
    INSERT #Due (ItemNo, ConditionName, ObjectName, Severity, Detail)
    SELECT a.ItemNo, a.ConditionName, a.ObjectName, a.Severity, a.Detail
    FROM @Alerts AS a
    WHERE NOT EXISTS (SELECT 1 FROM mon.AlertLog AS g
                      WHERE g.ItemNo = a.ItemNo
                        AND g.ConditionName = a.ConditionName
                        AND g.ObjectName = a.ObjectName
                        AND g.Severity IN ('PAGE', a.Severity)
                        AND DATEDIFF(MINUTE, g.SentAt, @Now) < @Repeat);

    SET @Severity = 'PAGE';
    WHILE @Severity IS NOT NULL
    BEGIN
        SELECT @Rows = COUNT(*),
               @Body = STRING_AGG(CAST(CONCAT(d.ItemNo, N'  ', d.ConditionName, N'  ', d.ObjectName, @Nl,
                                              N'     ', d.Detail, @Nl) AS nvarchar(max)), @Nl)
        FROM #Due AS d
        WHERE d.Severity = @Severity;

        IF @Rows > 0
        BEGIN
            SELECT TOP (1) @First = CONCAT(d.ItemNo, N' ', d.ConditionName, N': ', d.ObjectName)
            FROM #Due AS d
            WHERE d.Severity = @Severity
            ORDER BY d.ItemNo, d.ConditionName, d.ObjectName;

            SET @Operator = CASE @Severity WHEN 'PAGE' THEN N'DBA OnCall' ELSE N'DBA Weekday' END;
            SET @Subject = LEFT(CONCAT(N'[', @Server, N'] ', @Severity, N' ',
                                       CASE WHEN @Rows > 1 THEN CONCAT(N'(', @Rows, N') ') END, @First), 250);
            SET @Body = CONCAT(@Server, N', ', CONVERT(nvarchar(30), @Now, 120), @Nl, @Nl, @Body, @Nl,
                               N'History and limits: DBAdmin, schema mon.');

            EXEC msdb.dbo.sp_notify_operator
                 @profile_name = N'ACFS Alerts', @name = @Operator, @subject = @Subject, @body = @Body;

            INSERT mon.AlertLog (SentAt, ItemNo, ConditionName, ObjectName, Severity, Detail)
            SELECT @Now, d.ItemNo, d.ConditionName, d.ObjectName, d.Severity, d.Detail
            FROM #Due AS d
            WHERE d.Severity = @Severity;
        END;

        SET @Severity = CASE @Severity WHEN 'PAGE' THEN 'WARN' END;      -- PAGE, then WARN, then stop
    END;
END;
GO

-- Runs two collectors in one job. If the first fails the second still runs, and
-- the job still ends as failed, which sends the Agent failure mail.
CREATE OR ALTER PROCEDURE mon.RunBoth
    @First sysname, @Second sysname
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Errors nvarchar(2000) = N'';

    BEGIN TRY
        EXEC @First;
    END TRY
    BEGIN CATCH
        IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;
        SET @Errors = CONCAT(@First, N': ', LEFT(ERROR_MESSAGE(), 900), N' ');
    END CATCH;

    BEGIN TRY
        EXEC @Second;
    END TRY
    BEGIN CATCH
        IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;
        SET @Errors = CONCAT(@Errors, @Second, N': ', LEFT(ERROR_MESSAGE(), 900));
    END CATCH;

    IF @Errors <> N'' RAISERROR(N'%s', 16, 1, @Errors);
END;
GO

/* ---------------------------------------------------------------------------
   5. Collectors, one for each watch list item
      Where one has to go into each database, a database that cannot be read is
      noted, the rest are still done, and the job then fails with its name.
      COLLATE DATABASE_DEFAULT: some system views return text in a collation of
      their own, which cannot be compared with a table column without it.
   --------------------------------------------------------------------------- */
-- M01  Space inside data files. Every data file of every user database.
CREATE OR ALTER PROCEDURE mon.CollectFileSpace
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(),
            @Db sysname, @Exec nvarchar(300), @Errors nvarchar(2000) = N'', @Alerts mon.AlertList;

    -- Sizes are in 8 KB pages; 128 pages are 1 MB. type 0 is a data file.
    DECLARE @Sql nvarchar(max) = N'
        SELECT @Now, DB_NAME(), f.file_id, f.name, g.name,
               f.size / 128.0,
               CAST(FILEPROPERTY(f.name, ''SpaceUsed'') AS int) / 128.0,
               CASE f.max_size WHEN -1 THEN NULL WHEN 0 THEN f.size / 128.0 ELSE f.max_size / 128.0 END
        FROM sys.database_files AS f
        LEFT JOIN sys.filegroups AS g ON g.data_space_id = f.data_space_id
        WHERE f.type = 0;';

    DECLARE dbs CURSOR LOCAL FORWARD_ONLY STATIC READ_ONLY FOR SELECT name FROM mon.UserDatabase;
    OPEN dbs;
    FETCH NEXT FROM dbs INTO @Db;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        BEGIN TRY
            SET @Exec = QUOTENAME(@Db) + N'.sys.sp_executesql';
            INSERT mon.FileSpace (SampledAt, DatabaseName, FileId, LogicalName, FilegroupName, SizeMB, UsedMB, MaxSizeMB)
            EXEC @Exec @Sql, N'@Now datetimeoffset(0)', @Now = @Now;
        END TRY
        BEGIN CATCH
            SET @Errors = LEFT(CONCAT(@Errors, @Db, N': ', ERROR_MESSAGE(), N' '), 2000);
        END CATCH;
        FETCH NEXT FROM dbs INTO @Db;
    END;
    CLOSE dbs;
    DEALLOCATE dbs;

    INSERT @Alerts (ItemNo, ConditionName, ObjectName, Severity, Detail)
    SELECT 'M01', 'Data file space', CONCAT(s.DatabaseName, N' / ', s.LogicalName),
           CASE WHEN s.FreePct < l.PageAt THEN 'PAGE' ELSE 'WARN' END,
           CONCAT(s.FreePct, N'% free: ', s.FreeMB, N' of ', s.SizeMB, N' MB, maximum ',
                  ISNULL(CONVERT(nvarchar(20), s.MaxSizeMB), N'not set'), N', filegroup ', s.FilegroupName)
    FROM mon.FileSpace AS s
    CROSS APPLY mon.LimitFor('M01', 'Percent free', s.DatabaseName) AS l
    WHERE s.SampledAt = @Now
      AND (s.FreePct < l.WarnAt OR s.FreePct < l.PageAt);

    EXEC mon.SendAlerts @Alerts = @Alerts;

    IF @Errors <> N'' RAISERROR(N'M01 not read: %s', 16, 1, @Errors);
END;
GO

-- M02  Space on volumes. Every volume that holds a database file, system
--      databases included. A volume that holds only tempdb uses the 'tempdb'
--      row in mon.Limit, which has no alert levels.
CREATE OR ALTER PROCEDURE mon.CollectVolumeSpace
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(), @Alerts mon.AlertList;

    INSERT mon.VolumeSpace (SampledAt, Volume, VolumeLabel, TotalGB, FreeGB, OnlyHoldsTempdb)
    SELECT @Now, v.volume_mount_point, MAX(v.logical_volume_name),
           MAX(v.total_bytes) / 1073741824.0,          -- bytes in 1 GB
           MIN(v.available_bytes) / 1073741824.0,
           MIN(CASE WHEN f.database_id = 2 THEN 1 ELSE 0 END)      -- 2 is tempdb
    FROM sys.master_files AS f
    CROSS APPLY sys.dm_os_volume_stats(f.database_id, f.file_id) AS v
    GROUP BY v.volume_mount_point;

    INSERT @Alerts (ItemNo, ConditionName, ObjectName, Severity, Detail)
    SELECT 'M02', 'Volume space', s.Volume,
           CASE WHEN s.FreePct < l.PageAt THEN 'PAGE' ELSE 'WARN' END,
           CONCAT(s.FreePct, N'% free: ', s.FreeGB, N' of ', s.TotalGB, N' GB, label ', s.VolumeLabel)
    FROM mon.VolumeSpace AS s
    CROSS APPLY mon.LimitFor('M02', 'Percent free',
                             CASE WHEN s.OnlyHoldsTempdb = 1 THEN N'tempdb' ELSE N'*' END) AS l
    WHERE s.SampledAt = @Now
      AND (s.FreePct < l.WarnAt OR s.FreePct < l.PageAt);

    EXEC mon.SendAlerts @Alerts = @Alerts;
END;
GO

-- M03  Transaction log use. Percent of the log's size now, not its maximum.
CREATE OR ALTER PROCEDURE mon.CollectLogUse
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(),
            @Db sysname, @Exec nvarchar(300), @Errors nvarchar(2000) = N'', @Alerts mon.AlertList;

    DECLARE @Sql nvarchar(max) = N'
        SELECT @Now, DB_NAME(), u.total_log_size_in_bytes / 1048576.0, u.used_log_space_in_percent, d.log_reuse_wait_desc
        FROM sys.dm_db_log_space_usage AS u
        JOIN sys.databases AS d ON d.database_id = DB_ID();';      -- 1,048,576 bytes are 1 MB

    DECLARE dbs CURSOR LOCAL FORWARD_ONLY STATIC READ_ONLY FOR SELECT name FROM mon.UserDatabase;
    OPEN dbs;
    FETCH NEXT FROM dbs INTO @Db;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        BEGIN TRY
            SET @Exec = QUOTENAME(@Db) + N'.sys.sp_executesql';
            INSERT mon.LogUse (SampledAt, DatabaseName, LogSizeMB, UsedPct, HeldBy)
            EXEC @Exec @Sql, N'@Now datetimeoffset(0)', @Now = @Now;
        END TRY
        BEGIN CATCH
            SET @Errors = LEFT(CONCAT(@Errors, @Db, N': ', ERROR_MESSAGE(), N' '), 2000);
        END CATCH;
        FETCH NEXT FROM dbs INTO @Db;
    END;
    CLOSE dbs;
    DEALLOCATE dbs;

    INSERT @Alerts (ItemNo, ConditionName, ObjectName, Severity, Detail)
    SELECT 'M03', 'Transaction log use', s.DatabaseName,
           CASE WHEN s.UsedPct > l.PageAt THEN 'PAGE' ELSE 'WARN' END,
           CONCAT(s.UsedPct, N'% of ', s.LogSizeMB, N' MB used, held by ', s.HeldBy)
    FROM mon.LogUse AS s
    CROSS APPLY mon.LimitFor('M03', 'Percent used', s.DatabaseName) AS l
    WHERE s.SampledAt = @Now
      AND (s.UsedPct > l.WarnAt OR s.UsedPct > l.PageAt);

    EXEC mon.SendAlerts @Alerts = @Alerts;

    IF @Errors <> N'' RAISERROR(N'M03 not read: %s', 16, 1, @Errors);
END;
GO

-- M04  Blocking. Stores a row for each blocked session, alerts once for each
--      session at the head of a chain, so 40 users behind one lock are one message.
CREATE OR ALTER PROCEDURE mon.CollectBlocking
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(), @Pass int = 0, @Moved int = 1, @Alerts mon.AlertList;

    CREATE TABLE #Blocked (
        SessionId int NOT NULL, BlockerId int NOT NULL, HeadId int NOT NULL,
        DatabaseName sysname NULL, WaitType nvarchar(60) NULL, WaitSeconds decimal(12,1) NOT NULL,
        WaitResource nvarchar(256) NULL, HostName nvarchar(128) NULL, ProgramName nvarchar(128) NULL,
        LoginName nvarchar(128) NULL, StatementText nvarchar(4000) NULL);

    -- A parallel query can show as blocked by itself; that is not blocking.
    INSERT #Blocked (SessionId, BlockerId, HeadId, DatabaseName, WaitType, WaitSeconds, WaitResource,
                     HostName, ProgramName, LoginName, StatementText)
    SELECT r.session_id, r.blocking_session_id, r.blocking_session_id, DB_NAME(r.database_id),
           r.wait_type, r.wait_time / 1000.0, r.wait_resource,
           s.host_name, s.program_name, s.login_name,
           LEFT(SUBSTRING(t.text, r.statement_start_offset / 2 + 1,      -- offsets are in bytes, 2 to a character
                          (CASE r.statement_end_offset WHEN -1 THEN DATALENGTH(t.text) ELSE r.statement_end_offset END
                           - r.statement_start_offset) / 2 + 1), 4000)
    FROM sys.dm_exec_requests AS r
    JOIN sys.dm_exec_sessions AS s ON s.session_id = r.session_id
    OUTER APPLY sys.dm_exec_sql_text(r.sql_handle) AS t
    WHERE r.blocking_session_id <> 0
      AND r.blocking_session_id <> r.session_id;

    IF NOT EXISTS (SELECT 1 FROM #Blocked) RETURN;

    -- Walk up each chain until the head is a session that is not itself blocked.
    -- 100 passes: far deeper than any real chain, and it ends the loop if two
    -- sessions are in a deadlock that has not been resolved yet.
    WHILE @Moved > 0 AND @Pass < 100
    BEGIN
        UPDATE b
        SET b.HeadId = p.BlockerId
        FROM #Blocked AS b
        JOIN #Blocked AS p ON p.SessionId = b.HeadId;
        SET @Moved = @@ROWCOUNT;
        SET @Pass += 1;
    END;

    -- The head is often idle with a transaction open, so it has no request. Its
    -- last statement then comes from the connection.
    INSERT mon.Blocking (SampledAt, DatabaseName, BlockedSession, DirectBlocker, HeadSession, WaitType, WaitSeconds,
                         WaitResource, BlockedHost, BlockedProgram, BlockedLogin, BlockedStatement,
                         HeadHost, HeadProgram, HeadLogin, HeadLoginTime, HeadStatus, HeadOpenTrans, HeadStatement)
    SELECT @Now, b.DatabaseName, b.SessionId, b.BlockerId, b.HeadId, b.WaitType, b.WaitSeconds,
           b.WaitResource, b.HostName, b.ProgramName, b.LoginName, b.StatementText,
           h.host_name, h.program_name, h.login_name, h.login_time, h.status, h.open_transaction_count,
           LEFT(CASE WHEN hr.sql_handle IS NULL THEN ht.text
                     ELSE SUBSTRING(ht.text, hr.statement_start_offset / 2 + 1,
                                    (CASE hr.statement_end_offset WHEN -1 THEN DATALENGTH(ht.text) ELSE hr.statement_end_offset END
                                     - hr.statement_start_offset) / 2 + 1)
                END, 4000)
    FROM #Blocked AS b
    LEFT JOIN sys.dm_exec_sessions AS h ON h.session_id = b.HeadId
    OUTER APPLY (SELECT TOP (1) r.sql_handle, r.statement_start_offset, r.statement_end_offset
                 FROM sys.dm_exec_requests AS r
                 WHERE r.session_id = b.HeadId AND r.sql_handle IS NOT NULL
                 ORDER BY r.start_time) AS hr
    OUTER APPLY (SELECT TOP (1) c.most_recent_sql_handle
                 FROM sys.dm_exec_connections AS c
                 WHERE c.session_id = b.HeadId
                 ORDER BY c.connect_time) AS hc
    OUTER APPLY sys.dm_exec_sql_text(ISNULL(hr.sql_handle, hc.most_recent_sql_handle)) AS ht;

    INSERT @Alerts (ItemNo, ConditionName, ObjectName, Severity, Detail)
    SELECT 'M04', 'Blocking',
           CONCAT(b.DatabaseName, N' / head session ', b.HeadSession, N', logged in ', CONVERT(nvarchar(19), b.HeadLoginTime, 120)),
           CASE WHEN MAX(CASE WHEN b.WaitSeconds > l.PageAt THEN 1 ELSE 0 END) = 1 THEN 'PAGE' ELSE 'WARN' END,
           LEFT(CONCAT(COUNT(*), N' blocked, longest ', MAX(b.WaitSeconds), N' s. Head: ', MAX(b.HeadLogin), N' on ',
                       MAX(b.HeadHost), N', ', MAX(b.HeadProgram), N', ', MAX(b.HeadStatus), N', ',
                       MAX(b.HeadOpenTrans), N' open transaction(s). Head statement: ',
                       LEFT(MAX(b.HeadStatement), 500)), 1000)      -- 500 characters: enough for a phone; the rest is in the table
    FROM mon.Blocking AS b
    CROSS APPLY mon.LimitFor('M04', 'Seconds blocked', ISNULL(b.DatabaseName, N'*')) AS l
    WHERE b.SampledAt = @Now
      AND (b.WaitSeconds > l.WarnAt OR b.WaitSeconds > l.PageAt)
    GROUP BY b.DatabaseName, b.HeadSession, b.HeadLoginTime;

    EXEC mon.SendAlerts @Alerts = @Alerts;
END;
GO

-- M05  Disk response. The server's counters run from startup, so each sample is
--      the change since the last one. User databases, and tempdb because every
--      dealer shares it.
CREATE OR ALTER PROCEDURE mon.CollectDiskResponse
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(), @SqlStart datetime, @Alerts mon.AlertList;

    SELECT @SqlStart = create_date FROM sys.databases WHERE database_id = 2;      -- tempdb is made new at every start

    SELECT DB_NAME(v.database_id) COLLATE DATABASE_DEFAULT AS DatabaseName, f.file_id AS FileId,
           f.name COLLATE DATABASE_DEFAULT AS LogicalName, f.type_desc COLLATE DATABASE_DEFAULT AS FileType,
           v.num_of_reads AS Reads, v.num_of_writes AS Writes,
           v.io_stall_read_ms AS ReadStallMs, v.io_stall_write_ms AS WriteStallMs
    INTO #IoNow
    FROM sys.dm_io_virtual_file_stats(NULL, NULL) AS v
    JOIN sys.master_files AS f ON f.database_id = v.database_id AND f.file_id = v.file_id
    WHERE v.database_id = 2                                          -- 2 is tempdb
       OR v.database_id IN (SELECT database_id FROM mon.UserDatabase);

    -- Not used if SQL Server restarted, if the counters went backwards (database
    -- taken offline or rebuilt), or if the last sample is over 30 minutes old:
    -- that is two intervals, and no longer a 15-minute average.
    INSERT mon.DiskResponse (SampledAt, IntervalSec, DatabaseName, FileId, LogicalName, FileType,
                             Reads, Writes, AvgReadMs, AvgWriteMs)
    SELECT @Now, DATEDIFF(SECOND, p.SampledAt, @Now), n.DatabaseName, n.FileId, n.LogicalName, n.FileType,
           n.Reads - p.Reads, n.Writes - p.Writes,
           1.0 * (n.ReadStallMs - p.ReadStallMs) / NULLIF(n.Reads - p.Reads, 0),
           1.0 * (n.WriteStallMs - p.WriteStallMs) / NULLIF(n.Writes - p.Writes, 0)
    FROM #IoNow AS n
    JOIN mon.DiskLastSample AS p ON p.DatabaseName = n.DatabaseName AND p.FileId = n.FileId
    WHERE p.SqlStartedAt = @SqlStart
      AND DATEDIFF(SECOND, p.SampledAt, @Now) BETWEEN 1 AND 1800
      AND n.Reads >= p.Reads AND n.Writes >= p.Writes
      AND n.ReadStallMs >= p.ReadStallMs AND n.WriteStallMs >= p.WriteStallMs;

    BEGIN TRANSACTION;
        DELETE mon.DiskLastSample;
        INSERT mon.DiskLastSample (DatabaseName, FileId, SampledAt, SqlStartedAt, Reads, Writes, ReadStallMs, WriteStallMs)
        SELECT DatabaseName, FileId, @Now, @SqlStart, Reads, Writes, ReadStallMs, WriteStallMs
        FROM #IoNow;
    COMMIT TRANSACTION;

    INSERT @Alerts (ItemNo, ConditionName, ObjectName, Severity, Detail)
    SELECT 'M05', 'Slow data file reads', CONCAT(s.DatabaseName, N' / ', s.LogicalName),
           CASE WHEN s.AvgReadMs > l.PageAt THEN 'PAGE' ELSE 'WARN' END,
           CONCAT(s.AvgReadMs, N' ms average over ', s.Reads, N' reads in ', s.IntervalSec / 60, N' minutes')
    FROM mon.DiskResponse AS s
    CROSS APPLY mon.LimitFor('M05', 'Data file read ms', s.DatabaseName) AS l
    CROSS APPLY mon.LimitFor('M05', 'Least I/Os to alert', s.DatabaseName) AS m
    WHERE s.SampledAt = @Now AND s.FileType = N'ROWS' AND s.Reads >= m.RuleValue
      AND (s.AvgReadMs > l.WarnAt OR s.AvgReadMs > l.PageAt)
    UNION ALL
    SELECT 'M05', 'Slow log file writes', CONCAT(s.DatabaseName, N' / ', s.LogicalName),
           CASE WHEN s.AvgWriteMs > l.PageAt THEN 'PAGE' ELSE 'WARN' END,
           CONCAT(s.AvgWriteMs, N' ms average over ', s.Writes, N' writes in ', s.IntervalSec / 60, N' minutes')
    FROM mon.DiskResponse AS s
    CROSS APPLY mon.LimitFor('M05', 'Log file write ms', s.DatabaseName) AS l
    CROSS APPLY mon.LimitFor('M05', 'Least I/Os to alert', s.DatabaseName) AS m
    WHERE s.SampledAt = @Now AND s.FileType = N'LOG' AND s.Writes >= m.RuleValue
      AND (s.AvgWriteMs > l.WarnAt OR s.AvgWriteMs > l.PageAt);

    EXEC mon.SendAlerts @Alerts = @Alerts;
END;
GO

-- M06  Waits. Record only. Same method as M05.
CREATE OR ALTER PROCEDURE mon.CollectWaits
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(), @SqlStart datetime, @Top int;

    SELECT @SqlStart = create_date FROM sys.databases WHERE database_id = 2;      -- tempdb is made new at every start
    SELECT @Top = RuleValue FROM mon.LimitFor('M06', 'Wait types kept', N'*');

    -- Summed because the view can list a wait type more than once.
    SELECT w.wait_type COLLATE DATABASE_DEFAULT AS WaitType, SUM(w.wait_time_ms) AS WaitMs,
           SUM(w.waiting_tasks_count) AS WaitCount, SUM(w.signal_wait_time_ms) AS SignalMs
    INTO #WaitsNow
    FROM sys.dm_os_wait_stats AS w
    WHERE NOT EXISTS (SELECT 1 FROM mon.IdleWait AS i WHERE i.WaitType = w.wait_type COLLATE DATABASE_DEFAULT)
    GROUP BY w.wait_type COLLATE DATABASE_DEFAULT;

    INSERT mon.Waits (SampledAt, IntervalSec, RankNo, WaitType, WaitMs, WaitCount, SignalMs)
    SELECT TOP (@Top) @Now, DATEDIFF(SECOND, p.SampledAt, @Now),
           ROW_NUMBER() OVER (ORDER BY n.WaitMs - p.WaitMs DESC, n.WaitType),
           n.WaitType, n.WaitMs - p.WaitMs, n.WaitCount - p.WaitCount, n.SignalMs - p.SignalMs
    FROM #WaitsNow AS n
    JOIN mon.WaitsLastSample AS p ON p.WaitType = n.WaitType
    WHERE p.SqlStartedAt = @SqlStart
      AND DATEDIFF(SECOND, p.SampledAt, @Now) BETWEEN 1 AND 1800     -- 30 minutes, as in M05
      AND n.WaitMs > p.WaitMs AND n.WaitCount >= p.WaitCount AND n.SignalMs >= p.SignalMs
    ORDER BY n.WaitMs - p.WaitMs DESC, n.WaitType;

    BEGIN TRANSACTION;
        DELETE mon.WaitsLastSample;
        INSERT mon.WaitsLastSample (WaitType, SampledAt, SqlStartedAt, WaitMs, WaitCount, SignalMs)
        SELECT WaitType, @Now, @SqlStart, WaitMs, WaitCount, SignalMs
        FROM #WaitsNow;
    COMMIT TRANSACTION;
END;
GO

-- M07  Memory pressure. Each condition has to hold in three samples running.
CREATE OR ALTER PROCEDURE mon.CollectMemory
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(), @SqlStart datetime, @UpMinutes bigint,
            @Samples int, @Quiet int, @Found int, @HighestLife bigint, @FewestGrants bigint, @Alerts mon.AlertList;

    SELECT @SqlStart = create_date FROM sys.databases WHERE database_id = 2;      -- tempdb is made new at every start
    SELECT @UpMinutes = (ms_ticks - sqlserver_start_time_ms_ticks) / 60000         -- milliseconds in a minute
    FROM sys.dm_os_sys_info;

    INSERT mon.Memory (SampledAt, SqlStartedAt, PageLifeSec, GrantsPending)
    SELECT @Now, @SqlStart,
           MAX(CASE WHEN counter_name = N'Page life expectancy'  THEN cntr_value END),
           MAX(CASE WHEN counter_name = N'Memory Grants Pending' THEN cntr_value END)
    FROM sys.dm_os_performance_counters
    WHERE (object_name LIKE N'%:Buffer Manager%' AND counter_name = N'Page life expectancy')
       OR (object_name LIKE N'%:Memory Manager%' AND counter_name = N'Memory Grants Pending');

    SELECT @Samples = RuleValue FROM mon.LimitFor('M07', 'Samples running', N'*');
    SELECT @Quiet   = RuleValue FROM mon.LimitFor('M07', 'Quiet minutes at restart', N'*');

    IF @UpMinutes < @Quiet RETURN;

    -- "Running" means no gap: samples are 5 minutes apart, so the last three all
    -- fall inside 3 x 5 minutes. If the highest of them is under the limit, all are.
    SELECT @Found = COUNT(*), @HighestLife = MAX(s.PageLifeSec), @FewestGrants = MIN(s.GrantsPending)
    FROM (SELECT TOP (@Samples) m.PageLifeSec, m.GrantsPending
          FROM mon.Memory AS m
          WHERE m.SqlStartedAt = @SqlStart
            AND m.SampledAt > DATEADD(MINUTE, -5 * @Samples, @Now)
          ORDER BY m.SampledAt DESC, m.SampleId DESC) AS s;

    IF @Found < @Samples RETURN;

    INSERT @Alerts (ItemNo, ConditionName, ObjectName, Severity, Detail)
    SELECT 'M07', 'Page life expectancy', N'SQL Server memory',
           CASE WHEN @HighestLife < l.PageAt THEN 'PAGE' ELSE 'WARN' END,
           CONCAT(N'Highest of the last ', @Samples, N' samples was ', @HighestLife, N' s')
    FROM mon.LimitFor('M07', 'Page life seconds', N'*') AS l
    WHERE @HighestLife < l.WarnAt OR @HighestLife < l.PageAt
    UNION ALL
    SELECT 'M07', 'Memory grants pending', N'SQL Server memory',
           CASE WHEN @FewestGrants > l.PageAt THEN 'PAGE' ELSE 'WARN' END,
           CONCAT(N'At least ', @FewestGrants, N' pending in each of the last ', @Samples, N' samples')
    FROM mon.LimitFor('M07', 'Grants pending', N'*') AS l
    WHERE @FewestGrants > l.WarnAt OR @FewestGrants > l.PageAt;

    EXEC mon.SendAlerts @Alerts = @Alerts;
END;
GO

-- M08  Heaviest queries of the previous calendar day, local time, from Query
--      Store. Ranked by plan, so a query that changed plan shows as two rows.
--      To redo a missed day:  EXEC DBAdmin.mon.CollectHeavyQueries @Day = '2026-12-01';
CREATE OR ALTER PROCEDURE mon.CollectHeavyQueries
    @Day date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(), @Zone nvarchar(128) = CURRENT_TIMEZONE_ID(),
            @From datetimeoffset(0), @To datetimeoffset(0), @Top int,
            @Db sysname, @Exec nvarchar(300), @Errors nvarchar(2000) = N'';

    SET @Day  = ISNULL(@Day, DATEADD(DAY, -1, CAST(GETDATE() AS date)));
    SET @From = CAST(@Day AS datetime2(0)) AT TIME ZONE @Zone;
    SET @To   = CAST(DATEADD(DAY, 1, @Day) AS datetime2(0)) AT TIME ZONE @Zone;

    -- Query Store keeps averages for each hour; average x runs gives the total.
    -- Durations are in microseconds.
    DECLARE @Sql nvarchar(max) = N'
        WITH PlanDay AS (
            SELECT rs.plan_id,
                   SUM(rs.count_executions)                             AS Runs,
                   SUM(rs.avg_duration         * rs.count_executions)   AS DurationUs,
                   SUM(rs.avg_cpu_time         * rs.count_executions)   AS CpuUs,
                   SUM(rs.avg_logical_io_reads * rs.count_executions)   AS Reads
            FROM sys.query_store_runtime_stats AS rs
            JOIN sys.query_store_runtime_stats_interval AS i
              ON i.runtime_stats_interval_id = rs.runtime_stats_interval_id
            WHERE i.start_time >= @From AND i.start_time < @To
            GROUP BY rs.plan_id
        ), Ranked AS (
            SELECT *, ROW_NUMBER() OVER (ORDER BY DurationUs DESC, plan_id) AS ByDuration,
                      ROW_NUMBER() OVER (ORDER BY Reads      DESC, plan_id) AS ByReads
            FROM PlanDay
            WHERE Runs > 0
        )
        SELECT @Now, @Day, DB_NAME(), v.RankedBy, v.RankNo, p.query_id, r.plan_id, r.Runs,
               r.DurationUs / 1000.0, r.DurationUs / 1000.0 / r.Runs, r.CpuUs / 1000.0 / r.Runs,
               r.Reads, r.Reads / r.Runs, t.query_sql_text
        FROM Ranked AS r
        CROSS APPLY (VALUES (''DURATION'', r.ByDuration), (''READS'', r.ByReads)) AS v (RankedBy, RankNo)
        JOIN sys.query_store_plan       AS p ON p.plan_id = r.plan_id
        JOIN sys.query_store_query      AS q ON q.query_id = p.query_id
        JOIN sys.query_store_query_text AS t ON t.query_text_id = q.query_text_id
        WHERE v.RankNo <= @Top;';

    DECLARE dbs CURSOR LOCAL FORWARD_ONLY STATIC READ_ONLY FOR
        SELECT name FROM mon.UserDatabase WHERE is_query_store_on = 1;
    OPEN dbs;
    FETCH NEXT FROM dbs INTO @Db;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        BEGIN TRY
            SELECT @Top = RuleValue FROM mon.LimitFor('M08', 'Queries kept', @Db);
            SET @Exec = QUOTENAME(@Db) + N'.sys.sp_executesql';

            BEGIN TRANSACTION;
                DELETE mon.HeavyQuery WHERE DayCovered = @Day AND DatabaseName = @Db;      -- so a second run does not double up
                INSERT mon.HeavyQuery (SampledAt, DayCovered, DatabaseName, RankedBy, RankNo, QueryId, PlanId, Runs,
                                       TotalDurationMs, AvgDurationMs, AvgCpuMs, TotalReads, AvgReads, QueryText)
                EXEC @Exec @Sql, N'@Now datetimeoffset(0), @Day date, @From datetimeoffset(0), @To datetimeoffset(0), @Top int',
                           @Now = @Now, @Day = @Day, @From = @From, @To = @To, @Top = @Top;
            COMMIT TRANSACTION;
        END TRY
        BEGIN CATCH
            IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;
            SET @Errors = LEFT(CONCAT(@Errors, @Db, N': ', ERROR_MESSAGE(), N' '), 2000);
        END CATCH;
        FETCH NEXT FROM dbs INTO @Db;
    END;
    CLOSE dbs;
    DEALLOCATE dbs;

    IF @Errors <> N'' RAISERROR(N'M08 not read: %s', 16, 1, @Errors);
END;
GO

-- M09  Backup age. Copy-only and VM snapshot backups do not count: neither is
--      made by the nightly job this is here to watch. A backup older than the
--      database is ignored, so one left from an earlier database of the same name
--      does not hide a missing one.
CREATE OR ALTER PROCEDURE mon.CollectBackupAge
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now datetimeoffset(0) = SYSDATETIMEOFFSET(), @Zone nvarchar(128) = CURRENT_TIMEZONE_ID(), @Alerts mon.AlertList;

    -- msdb keeps local time with no offset. Adding the zone keeps the ages right
    -- on the nights the clocks change. type D is a full backup, L is a log backup.
    INSERT mon.BackupAge (SampledAt, DatabaseName, RecoveryModel, CreatedAt, LastFullAt, LastLogAt)
    SELECT @Now, d.name, d.recovery_model_desc,
           d.create_date AT TIME ZONE @Zone,
           b.LastFull AT TIME ZONE @Zone,
           b.LastLog AT TIME ZONE @Zone
    FROM mon.UserDatabase AS d
    OUTER APPLY (SELECT MAX(CASE WHEN s.type = 'D' THEN s.backup_finish_date END) AS LastFull,
                        MAX(CASE WHEN s.type = 'L' THEN s.backup_finish_date END) AS LastLog
                 FROM msdb.dbo.backupset AS s
                 WHERE s.database_name = d.name
                   AND s.type IN ('D', 'L')
                   AND s.is_copy_only = 0
                   AND s.is_snapshot = 0
                   AND s.backup_finish_date >= d.create_date) AS b;

    -- 2147483647 is the largest int: a backup that has never been taken counts as
    -- older than any limit.
    INSERT @Alerts (ItemNo, ConditionName, ObjectName, Severity, Detail)
    SELECT 'M09', c.ConditionName, s.DatabaseName,
           CASE WHEN c.AgeMinutes > c.PageMinutes THEN 'PAGE' ELSE 'WARN' END,
           CONCAT(N'Last ', c.Kind, N' backup: ',
                  ISNULL(CONVERT(nvarchar(16), c.LastAt, 120) + N', ' + CONVERT(nvarchar(12), c.AgeMinutes) + N' minutes ago',
                         N'none since the database was created'))
    FROM mon.BackupAge AS s
    CROSS APPLY mon.LimitFor('M09', 'Full backup hours', s.DatabaseName) AS f
    CROSS APPLY mon.LimitFor('M09', 'Log backup minutes', s.DatabaseName) AS g
    CROSS APPLY mon.LimitFor('M09', 'New database minutes', s.DatabaseName) AS n
    CROSS APPLY (VALUES
        ('Full backup age', N'full', s.LastFullAt,
            ISNULL(DATEDIFF(MINUTE, s.LastFullAt, @Now), 2147483647), f.WarnAt * 60, f.PageAt * 60),
        ('Log backup age', N'log', s.LastLogAt,
            CASE WHEN s.RecoveryModel = N'SIMPLE' THEN 0      -- SIMPLE takes no log backups
                 ELSE ISNULL(DATEDIFF(MINUTE, s.LastLogAt, @Now), 2147483647) END, g.WarnAt, g.PageAt)
    ) AS c (ConditionName, Kind, LastAt, AgeMinutes, WarnMinutes, PageMinutes)
    WHERE s.SampledAt = @Now
      AND DATEDIFF(MINUTE, s.CreatedAt, @Now) >= n.RuleValue
      AND (c.AgeMinutes > c.WarnMinutes OR c.AgeMinutes > c.PageMinutes);

    EXEC mon.SendAlerts @Alerts = @Alerts;
END;
GO

-- Keep periods. Deletes 5,000 rows at a time: the usual most that SQL Server will
-- delete without locking the whole table, so collectors are not held up.
CREATE OR ALTER PROCEDURE mon.PurgeHistory
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Table sysname, @Column sysname, @KeepFor int, @Unit varchar(6), @Before datetimeoffset(0), @Sql nvarchar(1000);

    DECLARE tabs CURSOR LOCAL FORWARD_ONLY STATIC READ_ONLY FOR
        SELECT TableName, TimeColumn, KeepFor, KeepUnit FROM mon.KeepPeriod;
    OPEN tabs;
    FETCH NEXT FROM tabs INTO @Table, @Column, @KeepFor, @Unit;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SET @Before = CASE @Unit WHEN 'months' THEN DATEADD(MONTH, -@KeepFor, SYSDATETIMEOFFSET())
                                 ELSE DATEADD(DAY, -@KeepFor, SYSDATETIMEOFFSET()) END;
        SET @Sql = N'
            DECLARE @Gone int = 5000;
            WHILE @Gone = 5000
            BEGIN
                DELETE TOP (5000) FROM mon.' + QUOTENAME(@Table) + N' WHERE ' + QUOTENAME(@Column) + N' < @Before;
                SET @Gone = @@ROWCOUNT;
            END;';
        EXEC sys.sp_executesql @Sql, N'@Before datetimeoffset(0)', @Before = @Before;
        FETCH NEXT FROM tabs INTO @Table, @Column, @KeepFor, @Unit;
    END;
    CLOSE tabs;
    DEALLOCATE tabs;
END;
GO

/* ---------------------------------------------------------------------------
   6. Agent jobs      DB-07 section 6
      Items sampled at the same rate share a job. Unless it has been changed,
      Agent keeps 1,000 history rows for the whole server, and ten busy jobs would
      soon push out the weekly CheckDB history. M09 has a job to itself so that
      nothing else can hold up a missed-backup page.
   --------------------------------------------------------------------------- */
IF NOT EXISTS (SELECT 1 FROM msdb.dbo.syscategories WHERE name = N'ACFS Monitoring' AND category_class = 1)      -- 1 is jobs
    EXEC msdb.dbo.sp_add_category @class = N'JOB', @type = N'LOCAL', @name = N'ACFS Monitoring';
GO

DROP PROCEDURE IF EXISTS #PutJob;
GO
-- Adds the job, or puts an existing one back to what is in this file.
CREATE PROCEDURE #PutJob
    @Name sysname, @Description nvarchar(512), @Command nvarchar(1000),
    @SubdayType int, @SubdayEvery int, @StartTime int
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;      -- a job is made whole or not at all
    DECLARE @JobId uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Name);

    BEGIN TRANSACTION;
    IF @JobId IS NULL
    BEGIN
        EXEC msdb.dbo.sp_add_job @job_name = @Name, @enabled = 1, @description = @Description,
             @category_name = N'ACFS Monitoring', @owner_login_name = N'sa',
             @notify_level_eventlog = 2, @notify_level_email = 2,      -- 2 = when the job fails
             @notify_email_operator_name = N'DBA Weekday', @job_id = @JobId OUTPUT;
        EXEC msdb.dbo.sp_add_jobstep @job_id = @JobId, @step_id = 1, @step_name = N'Run', @subsystem = N'TSQL',
             @database_name = N'DBAdmin', @command = @Command,
             @on_success_action = 1, @on_fail_action = 2;              -- quit with success, quit with failure
        EXEC msdb.dbo.sp_add_jobschedule @job_id = @JobId, @name = @Name, @enabled = 1,
             @freq_type = 4, @freq_interval = 1,                       -- every day
             @freq_subday_type = @SubdayType, @freq_subday_interval = @SubdayEvery,
             @active_start_time = @StartTime;
        EXEC msdb.dbo.sp_add_jobserver @job_id = @JobId, @server_name = N'(local)';
    END
    ELSE
    BEGIN
        EXEC msdb.dbo.sp_update_job @job_id = @JobId, @enabled = 1, @description = @Description,
             @category_name = N'ACFS Monitoring', @owner_login_name = N'sa',
             @notify_level_eventlog = 2, @notify_level_email = 2,
             @notify_email_operator_name = N'DBA Weekday';
        EXEC msdb.dbo.sp_update_jobstep @job_id = @JobId, @step_id = 1, @step_name = N'Run', @subsystem = N'TSQL',
             @database_name = N'DBAdmin', @command = @Command,
             @on_success_action = 1, @on_fail_action = 2;
        EXEC msdb.dbo.sp_update_schedule @name = @Name, @enabled = 1,
             @freq_type = 4, @freq_interval = 1,
             @freq_subday_type = @SubdayType, @freq_subday_interval = @SubdayEvery,
             @active_start_time = @StartTime;
    END;
    COMMIT TRANSACTION;
END;
GO

-- @SubdayType: 1 = once, at @StartTime; 4 = every @SubdayEvery minutes; 8 = every
-- @SubdayEvery hours. @StartTime is hhmmss. How often comes from the watch list.
-- The start minutes are chosen so that the jobs do not all begin together.
EXEC #PutJob N'ACFS Mon - Blocking',
     N'Watch list M04. Records blocked sessions, warns at 30 s, pages at 120 s.',
     N'EXEC mon.CollectBlocking;', 4, 1, 0;
EXEC #PutJob N'ACFS Mon - Log and memory',
     N'Watch list M03 and M07. Transaction log use and memory pressure.',
     N'EXEC mon.RunBoth N''mon.CollectLogUse'', N''mon.CollectMemory'';', 4, 5, 100;              -- from 00:01
EXEC #PutJob N'ACFS Mon - Disk and waits',
     N'Watch list M05 and M06. Disk response and waits for the last 15 minutes.',
     N'EXEC mon.RunBoth N''mon.CollectDiskResponse'', N''mon.CollectWaits'';', 4, 15, 200;        -- from 00:02
EXEC #PutJob N'ACFS Mon - Backup age',
     N'Watch list M09. Pages when a full or log backup is overdue.',
     N'EXEC mon.CollectBackupAge;', 4, 15, 500;                                                  -- from 00:05, so the quarter-hour log backup has finished
EXEC #PutJob N'ACFS Mon - Space',
     N'Watch list M01 and M02. Free space in data files and on volumes.',
     N'EXEC mon.RunBoth N''mon.CollectFileSpace'', N''mon.CollectVolumeSpace'';', 8, 1, 300;      -- from 00:03
EXEC #PutJob N'ACFS Mon - Heaviest queries',
     N'Watch list M08. Top queries of the day before, from Query Store.',
     N'EXEC mon.CollectHeavyQueries;', 1, 0, 53000;                                              -- 05:30, from the watch list
EXEC #PutJob N'ACFS Mon - Purge',
     N'Deletes monitoring rows older than the periods in mon.KeepPeriod.',
     N'EXEC mon.PurgeHistory;', 1, 0, 44500;                                                     -- 04:45: after the 02:15 index job and the 01:30 BurnRate purge, before 05:30
GO
DROP PROCEDURE #PutJob;
GO

/* ---------------------------------------------------------------------------
   7. M10  Engine errors: Agent alerts, as they happen, paging DBA OnCall
      823  read or write failed (operating system error)
      824  page read back wrong (checksum, torn page)
      825  read worked only on retry. Severity 10, so no severity alert sees it.
      9002 transaction log full. Severity 17, the same point applies.
      1101 and 1105  filegroup full, two messages for the same trouble. Severity 17.
      The other page corruption errors (605, 829, 832, 5242, 5243) are severity
      21 to 24 and come in through the severity alerts.
   --------------------------------------------------------------------------- */
DROP PROCEDURE IF EXISTS #PutAlert;
GO
CREATE PROCEDURE #PutAlert
    @Name sysname, @MessageId int, @Severity int
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @DelaySec int;
    SELECT @DelaySec = RuleValue * 60 FROM DBAdmin.mon.LimitFor('M10', 'Minutes between pages', N'*');

    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysalerts WHERE name = @Name)
        EXEC msdb.dbo.sp_add_alert @name = @Name, @message_id = @MessageId, @severity = @Severity, @enabled = 1,
             @delay_between_responses = @DelaySec, @include_event_description_in = 1;      -- 1 = in the mail
    ELSE
        EXEC msdb.dbo.sp_update_alert @name = @Name, @message_id = @MessageId, @severity = @Severity, @enabled = 1,
             @delay_between_responses = @DelaySec, @include_event_description_in = 1;

    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysnotifications AS n
                   JOIN msdb.dbo.sysalerts AS a ON a.id = n.alert_id
                   JOIN msdb.dbo.sysoperators AS o ON o.id = n.operator_id
                   WHERE a.name = @Name AND o.name = N'DBA OnCall')
        EXEC msdb.dbo.sp_add_notification @alert_name = @Name, @operator_name = N'DBA OnCall', @notification_method = 1;      -- 1 = email
END;
GO
EXEC #PutAlert N'ACFS Mon - Error 823 read or write failed', 823, 0;
EXEC #PutAlert N'ACFS Mon - Error 824 page corrupt', 824, 0;
EXEC #PutAlert N'ACFS Mon - Error 825 read worked on retry', 825, 0;
EXEC #PutAlert N'ACFS Mon - Error 9002 log full', 9002, 0;
EXEC #PutAlert N'ACFS Mon - Error 1101 filegroup full', 1101, 0;
EXEC #PutAlert N'ACFS Mon - Error 1105 filegroup full', 1105, 0;
EXEC #PutAlert N'ACFS Mon - Severity 19', 0, 19;
EXEC #PutAlert N'ACFS Mon - Severity 20', 0, 20;
EXEC #PutAlert N'ACFS Mon - Severity 21', 0, 21;
EXEC #PutAlert N'ACFS Mon - Severity 22', 0, 22;
EXEC #PutAlert N'ACFS Mon - Severity 23', 0, 23;
EXEC #PutAlert N'ACFS Mon - Severity 24', 0, 24;
EXEC #PutAlert N'ACFS Mon - Severity 25', 0, 25;
GO
DROP PROCEDURE #PutAlert;
GO

/* ---------------------------------------------------------------------------
   8. Test mail, then run every job once so that 03_check has something to read
   --------------------------------------------------------------------------- */
DECLARE @Alerts mon.AlertList;
INSERT @Alerts (ItemNo, ConditionName, ObjectName, Severity, Detail)
VALUES ('TST', 'TEST, no action needed', N'ACFS-SQL03 monitoring installed', 'WARN',
        N'CR-2611-07. If you can read this, warnings from this server reach DBA Weekday.');
EXEC mon.SendAlerts @Alerts = @Alerts;
GO

DECLARE @Since datetime = GETDATE(), @AgentSession int, @Job sysname, @Tries int = 0, @Line nvarchar(300);
DECLARE @Jobs table (JobId uniqueidentifier NOT NULL PRIMARY KEY, JobName sysname NOT NULL);

SELECT @AgentSession = MAX(session_id) FROM msdb.dbo.syssessions;

INSERT @Jobs (JobId, JobName)
SELECT j.job_id, j.name
FROM msdb.dbo.sysjobs AS j
JOIN msdb.dbo.syscategories AS c ON c.category_id = j.category_id
WHERE c.name = N'ACFS Monitoring';

RAISERROR(N'Running each monitoring job once...', 0, 1) WITH NOWAIT;

DECLARE jobs CURSOR LOCAL FORWARD_ONLY STATIC READ_ONLY FOR SELECT JobName FROM @Jobs ORDER BY JobName;
OPEN jobs;
FETCH NEXT FROM jobs INTO @Job;
WHILE @@FETCH_STATUS = 0
BEGIN
    -- A job its own schedule has just started is left alone; that run will do.
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity AS a
                   JOIN @Jobs AS j ON j.JobId = a.job_id
                   WHERE j.JobName = @Job AND a.session_id = @AgentSession
                     AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
    BEGIN
        BEGIN TRY
            EXEC msdb.dbo.sp_start_job @job_name = @Job, @output_flag = 0;
        END TRY
        BEGIN CATCH
            SET @Line = CONCAT(N'Could not start ', @Job, N': ', LEFT(ERROR_MESSAGE(), 150));
            RAISERROR(N'%s', 0, 1, @Line) WITH NOWAIT;
        END CATCH;
    END;
    FETCH NEXT FROM jobs INTO @Job;
END;
CLOSE jobs;
DEALLOCATE jobs;

-- Wait for all of them to finish: 36 looks, 5 seconds apart, is 3 minutes. With
-- empty tables each takes seconds, so longer than that means something is wrong.
WAITFOR DELAY '00:00:05';
WHILE @Tries < 36
  AND EXISTS (SELECT 1 FROM @Jobs AS j
              WHERE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity AS a
                                WHERE a.job_id = j.JobId AND a.session_id = @AgentSession
                                  AND a.stop_execution_date >= @Since))
BEGIN
    WAITFOR DELAY '00:00:05';
    SET @Tries += 1;
END;

IF @Tries = 36
    PRINT 'Not every job finished in 3 minutes. 03_check_BR_LORDSHIP.sql will show which.';
PRINT 'Monitoring installed. Next: 03_check_BR_LORDSHIP.sql.';
GO
SET NOEXEC OFF;
GO
