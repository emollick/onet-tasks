# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HLAG01\_backup\_and\_routing.sql

[Open the file](output/HLAG01_backup_and_routing.sql) · SQL code, 56 KB

```
/* =====================================================================
   HangarLog (HLAG01): full and log backups on the secondaries,
   read routing, and removal of the three old backup jobs.
   Standard: DBS-07 Rev. 4.   SQL Server 2019 Enterprise.

   HOW TO RUN
   Run this same file, unchanged, on all three nodes as a sysadmin:
   first on the two secondaries, then on the primary.
     * On a secondary it installs the new jobs, which stay idle until the
       primary has been done. The old jobs on the primary keep working.
     * On the primary it also changes the availability group, starts the
       read routing and removes the old jobs. It stops, before changing
       anything, if the secondaries are not done yet, if an old backup
       job is running, or if HangarLog is in read-only mode.
   Production, Sunday Feb 22: start after the old Sunday full has ended
   (about 05:50) and finish the primary by 06:15; both windows then run
   as on a normal day. Up to 09:00 is still good: SQL03 then also does
   the Tier 1 fulls for which SQL02 has no time left.
   It can be run again at any time. Settings listed in section 3 go back
   to the values in this file.

   WHAT RUNS AFTERWARDS (same six jobs on every node)
     HL Backup - Read Routing   every minute   acts on the primary
     HL Backup - Full           every 5 min    acts on a secondary, inside
                                               its window, once drained
     HL Backup - Log Tier 1     every 15 min   acts on the preferred
     HL Backup - Log Tier 2     every 30 min   secondary: the SQL01/SQL02
     HL Backup - Log Tier 3     every 60 min   one, or SQL03 if it is out
     HL Backup - Daily Check    13:30          acts on the primary; e-mails
                                               DBA On Call if one is missing
   Each job looks up the current primary on every run, so nothing has to
   be edited after a failover.
     Window 1: the secondary of the SQL01/SQL02 pair   (normally SQL02)
     Window 2: the other secondary                     (normally SQL03)

   TO LOOK WITHOUT CHANGING ANYTHING (after installing)
     EXEC DBAUtil.bkp.usp_Route @WhatIf = 1, @AsOf = '2026-02-28 07:30';  -- primary
     EXEC DBAUtil.bkp.usp_Full  @WhatIf = 1, @AsOf = '2026-02-28 07:30';  -- window 2 node
     SELECT * FROM DBAUtil.bkp.BackupLog  ORDER BY BackupLogID  DESC;
     SELECT * FROM DBAUtil.bkp.RoutingLog ORDER BY RoutingLogID DESC;
   ===================================================================== */
SET NOEXEC OFF;
SET NOCOUNT ON;
SET ANSI_NULLS ON;
SET ANSI_WARNINGS ON;
SET QUOTED_IDENTIFIER ON;
GO

/* =====================================================================
   1. Checks. Nothing is changed if one of these fails.
   ===================================================================== */
USE master;
GO
DECLARE @stop nvarchar(2000) = NULL, @role tinyint;

IF IS_SRVROLEMEMBER(N'sysadmin') <> 1
    SET @stop = N'Run this script as a sysadmin.';
ELSE IF DB_ID(N'DBAUtil') IS NULL
    SET @stop = N'Database DBAUtil does not exist on this node.';
ELSE IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysoperators WHERE name = N'DBA On Call')
    SET @stop = N'Agent operator DBA On Call does not exist on this node.';
ELSE IF NOT EXISTS (SELECT 1 FROM sys.availability_groups WHERE name = N'HLAG01')
    SET @stop = N'Availability group HLAG01 is not on this node.';
ELSE IF (SELECT STRING_AGG(CAST(r.availability_mode AS varchar(1)), '') WITHIN GROUP (ORDER BY r.availability_mode)
         FROM sys.availability_replicas AS r
         JOIN sys.availability_groups AS g ON g.group_id = r.group_id
         WHERE g.name = N'HLAG01') <> '011'
    SET @stop = N'HLAG01 must have two synchronous replicas and one asynchronous replica.';
ELSE IF EXISTS (SELECT 1
                FROM msdb.dbo.sysjobactivity AS a
                JOIN msdb.dbo.sysjobs AS j ON j.job_id = a.job_id
                WHERE j.name IN (N'HL Nightly Full Backup', N'HL Log Backup 15 Min', N'HL Training Weekly Full')
                  AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
                  AND a.start_execution_date IS NOT NULL
                  AND a.stop_execution_date IS NULL)
    SET @stop = N'An old backup job is running on this node. Wait for it to end, then run the script again.';

SELECT @role = rs.role
FROM sys.dm_hadr_availability_replica_states AS rs
JOIN sys.availability_groups AS g ON g.group_id = rs.group_id
WHERE g.name = N'HLAG01' AND rs.is_local = 1;

IF @stop IS NULL AND ISNULL(@role, 0) NOT IN (1, 2)
    SET @stop = N'This node is neither primary nor secondary in HLAG01 at the moment.';

IF @stop IS NULL AND @role = 1
BEGIN
    DECLARE @readonly int = 0, @node sysname, @connected tinyint, @jobs int, @sql nvarchar(max);

    EXEC sys.sp_executesql
        N'SELECT @x = COUNT(*) FROM HL_Core.app.ServiceMode WHERE CurrentMode = N''READONLY'';',
        N'@x int OUTPUT', @x = @readonly OUTPUT;
    IF @readonly > 0
        SET @stop = N'HangarLog is in read-only mode. If no old backup is running, return it to normal first: '
                  + N'EXEC HL_Core.app.SetServiceMode @Mode = N''NORMAL'', @Reason = N''Backup ended'';';

    DECLARE n CURSOR LOCAL STATIC FOR
        SELECT r.replica_server_name, ISNULL(rs.connected_state, 0)
        FROM sys.availability_replicas AS r
        JOIN sys.availability_groups AS g ON g.group_id = r.group_id
        LEFT JOIN sys.dm_hadr_availability_replica_states AS rs ON rs.replica_id = r.replica_id
        WHERE g.name = N'HLAG01' AND r.replica_server_name <> @@SERVERNAME;
    OPEN n;
    FETCH NEXT FROM n INTO @node, @connected;
    WHILE @@FETCH_STATUS = 0 AND @stop IS NULL
    BEGIN
        IF @connected = 0
            PRINT N'WARNING: ' + @node + N' is out of service. Run this script there as soon as it returns.';
        ELSE
        BEGIN
            SET @jobs = 0;
            SET @sql = N'SELECT @x = COUNT(*) FROM ' + QUOTENAME(@node)
                     + N'.msdb.dbo.sysjobs WHERE name LIKE N''HL Backup - %'';';
            BEGIN TRY
                EXEC sys.sp_executesql @sql, N'@x int OUTPUT', @x = @jobs OUTPUT;
                IF @jobs < 6
                    SET @stop = N'This is the primary. Run the script on ' + @node + N' first.';
            END TRY
            BEGIN CATCH
                SET @stop = N'The linked server to ' + @node + N' does not work: ' + ERROR_MESSAGE();
            END CATCH;
        END;
        FETCH NEXT FROM n INTO @node, @connected;
    END;
    CLOSE n; DEALLOCATE n;
END;

IF @stop IS NOT NULL
BEGIN
    SET @stop = N'STOPPED, nothing changed. ' + @stop;
    RAISERROR (N'%s', 16, 1, @stop);
    SET NOEXEC ON;      -- the rest of the file is read but not executed
END
ELSE
    PRINT N'Checks passed on ' + @@SERVERNAME + CASE WHEN @role = 1 THEN N' (primary).' ELSE N' (secondary).' END;
GO

/* =====================================================================
   2. Tables, in DBAUtil, schema bkp
   ===================================================================== */
USE DBAUtil;
GO
IF SCHEMA_ID(N'bkp') IS NULL EXEC (N'CREATE SCHEMA bkp AUTHORIZATION dbo;');
GO
-- The three nodes and what each can do
IF OBJECT_ID(N'bkp.Node') IS NULL
CREATE TABLE bkp.Node
(   NodeName      sysname      NOT NULL CONSTRAINT PK_Node PRIMARY KEY,
    WindowRank    tinyint      NOT NULL,  -- 1 = SQL01/SQL02 pair, 2 = asynchronous node
    FullFiles     tinyint      NOT NULL,  -- backup files per full backup
    FullRateGBMin decimal(6,2) NOT NULL,  -- December tests, rounded down
    OutSince      datetime2(0) NULL       -- set by the primary when the node is out of service
);
-- Hours when a secondary may be off the routing list for full backups
IF OBJECT_ID(N'bkp.FullWindow') IS NULL
CREATE TABLE bkp.FullWindow
(   WindowNo     tinyint NOT NULL,
    DayNo        tinyint NOT NULL,        -- 0 = Sunday ... 6 = Saturday
    OffAt        time(0) NOT NULL,        -- leaves the routing list
    StartAt      time(0) NOT NULL,        -- first full backup may start
    LatestFinish time(0) NOT NULL,        -- no backup is started that would end later
    BackAt       time(0) NOT NULL,        -- back on the list at the latest
    CONSTRAINT PK_FullWindow PRIMARY KEY (WindowNo, DayNo)
);
-- Fixed jobs that full backups must keep clear of
IF OBJECT_ID(N'bkp.FixedJob') IS NULL
CREATE TABLE bkp.FixedJob
(   JobName     sysname NOT NULL,
    DayNo       tinyint NOT NULL,
    NodeName    sysname NULL,             -- NULL = BK01, applies to every node
    StartAt     time(0) NOT NULL,
    LongestEnd  time(0) NOT NULL,
    NotAlone    bit     NOT NULL,         -- 1 = node may not be the only one with read sessions
    CONSTRAINT PK_FixedJob PRIMARY KEY (JobName, DayNo)
);
-- Every database, its tier, window and weekly day
IF OBJECT_ID(N'bkp.DatabasePlan') IS NULL
CREATE TABLE bkp.DatabasePlan
(   DatabaseName  sysname      NOT NULL CONSTRAINT PK_DatabasePlan PRIMARY KEY,
    Tier          tinyint      NOT NULL,
    WindowNo      tinyint      NOT NULL,
    FullDay       tinyint      NULL,      -- NULL = every day
    RunOrder      smallint     NOT NULL,
    InGroup       bit          NOT NULL,  -- 0 = local database, not in HLAG01
    SizeGB        decimal(9,1) NOT NULL,  -- data used on Feb 8, 2026
    GrowthGBMonth decimal(9,1) NOT NULL
);
-- Every full and log backup
IF OBJECT_ID(N'bkp.BackupLog') IS NULL
BEGIN
    CREATE TABLE bkp.BackupLog
    (   BackupLogID  bigint IDENTITY(1,1) NOT NULL CONSTRAINT PK_BackupLog PRIMARY KEY,
        NodeName     sysname        NOT NULL,
        DatabaseName sysname        NOT NULL,
        Kind         varchar(4)     NOT NULL,   -- FULL or LOG
        StartedAt    datetime2(0)   NOT NULL,
        FinishedAt   datetime2(0)   NULL,
        Result       varchar(10)    NULL,       -- OK, FAILED, SKIPPED, ABANDONED
        SizeGB       decimal(9,1)   NULL,
        Files        tinyint        NULL,
        Detail       nvarchar(2000) NULL
    );
    CREATE INDEX IX_BackupLog_Lookup ON bkp.BackupLog (Kind, StartedAt, DatabaseName) INCLUDE (Result, SizeGB);
END;
-- Every routing change
IF OBJECT_ID(N'bkp.RoutingLog') IS NULL
CREATE TABLE bkp.RoutingLog
(   RoutingLogID bigint IDENTITY(1,1) NOT NULL CONSTRAINT PK_RoutingLog PRIMARY KEY,
    NodeName     sysname        NOT NULL,       -- node that made the change
    ReplicaName  sysname        NOT NULL,       -- replica whose list was changed
    OldList      nvarchar(1000) NULL,
    NewList      nvarchar(1000) NULL,
    Reason       nvarchar(400)  NULL,
    StartedAt    datetime2(0)   NOT NULL,
    FinishedAt   datetime2(0)   NULL,
    Result       varchar(10)    NULL,           -- OK, FAILED
    Detail       nvarchar(2000) NULL
);
-- One row: what this node is doing now
IF OBJECT_ID(N'bkp.LocalState') IS NULL
CREATE TABLE bkp.LocalState
(   ID           tinyint      NOT NULL CONSTRAINT PK_LocalState PRIMARY KEY CONSTRAINT CK_LocalState CHECK (ID = 1),
    InstalledOn  date         NOT NULL,
    OffListSince datetime2(0) NULL,             -- when this node left the routing list
    RunSessionID smallint     NULL,             -- session running the full backups
    RunLoginTime datetime     NULL,
    DoneDate     date         NULL,             -- last window this node completed
    DoneWindow   tinyint      NULL
);
GO
IF NOT EXISTS (SELECT 1 FROM bkp.LocalState)
    INSERT bkp.LocalState (ID, InstalledOn) VALUES (1, CAST(SYSDATETIME() AS date));
GO

/* =====================================================================
   3. Settings. This file is the master copy: change values here and run
      it again on all three nodes. Extra rows added by hand are kept.
   ===================================================================== */
-- 3a. Nodes. Synchronous pair: 4 files (7.9 ms commit latency; 8 files gave 21.4 ms).
--     Asynchronous node: 2 files (38 s redo delay; 4 files gave 214 s).
UPDATE n
SET WindowRank    = CASE r.availability_mode WHEN 1 THEN 1 ELSE 2 END,
    FullFiles     = CASE r.availability_mode WHEN 1 THEN 4 ELSE 2 END,
    FullRateGBMin = CASE r.availability_mode WHEN 1 THEN 17.7 ELSE 12.0 END
FROM bkp.Node AS n
JOIN sys.availability_replicas AS r ON r.replica_server_name = n.NodeName
JOIN sys.availability_groups AS g ON g.group_id = r.group_id AND g.name = N'HLAG01';

INSERT bkp.Node (NodeName, WindowRank, FullFiles, FullRateGBMin)
SELECT r.replica_server_name,
       CASE r.availability_mode WHEN 1 THEN 1 ELSE 2 END,
       CASE r.availability_mode WHEN 1 THEN 4 ELSE 2 END,
       CASE r.availability_mode WHEN 1 THEN 17.7 ELSE 12.0 END
FROM sys.availability_replicas AS r
JOIN sys.availability_groups AS g ON g.group_id = r.group_id AND g.name = N'HLAG01'
WHERE NOT EXISTS (SELECT 1 FROM bkp.Node AS n WHERE n.NodeName = r.replica_server_name);
GO
-- 3b. Full backup windows
BEGIN TRANSACTION;
DELETE bkp.FullWindow;
INSERT bkp.FullWindow (WindowNo, DayNo, OffAt, StartAt, LatestFinish, BackAt)
VALUES (1, 0, '05:00', '05:15', '07:45', '08:00'),   -- Sunday
       (1, 1, '05:00', '05:15', '07:45', '08:00'),
       (1, 2, '05:00', '05:15', '07:45', '08:00'),
       (1, 3, '05:00', '05:15', '07:45', '08:00'),
       (1, 4, '05:00', '05:15', '07:45', '08:00'),
       (1, 5, '05:00', '05:15', '07:45', '08:00'),
       (1, 6, '05:00', '05:15', '07:00', '07:15'),   -- Saturday: shorter, CHECKDB on SQL02 at 10:30
       (2, 0, '08:00', '08:15', '12:55', '13:10'),
       (2, 1, '08:00', '08:15', '12:55', '13:10'),
       (2, 2, '08:00', '08:15', '12:55', '13:10'),
       (2, 3, '08:00', '08:15', '12:55', '13:10'),
       (2, 4, '08:00', '08:15', '12:55', '13:10'),
       (2, 5, '08:00', '08:15', '12:55', '13:10'),
       (2, 6, '07:15', '07:30', '12:55', '13:10');   -- Saturday: ends by 10:15 while SQL02 carries
                                                     -- the sessions (rule 5.3, enforced through FixedJob)
COMMIT;
GO
-- 3c. Fixed jobs, with their longest run times
BEGIN TRANSACTION;
DELETE bkp.FixedJob;
INSERT bkp.FixedJob (JobName, DayNo, NodeName, StartAt, LongestEnd, NotAlone)
SELECT N'BK01 off-site copy', d.DayNo, NULL, '13:00', '17:20', 0
FROM (VALUES (0),(1),(2),(3),(4),(5),(6)) AS d (DayNo)
UNION ALL
SELECT N'HL BI Extract', d.DayNo, N'GSO-SQL03', '04:30', '05:42', 0
FROM (VALUES (0),(1),(2),(3),(4),(5),(6)) AS d (DayNo)
UNION ALL SELECT N'BK01 clean-up',    3, NULL,         '18:00', '21:40', 0
UNION ALL SELECT N'HL CHECKDB SQL02', 6, N'GSO-SQL02', '10:30', '14:55', 1
UNION ALL SELECT N'HL CHECKDB SQL03', 0, N'GSO-SQL03', '14:00', '19:20', 1;
COMMIT;
GO
-- 3d. Databases. HL_Conv_2018 is left out on purpose: offline since 2021, no backups taken.
DECLARE @p TABLE
(   DatabaseName sysname PRIMARY KEY, Tier tinyint, WindowNo tinyint, FullDay tinyint NULL,
    RunOrder smallint, InGroup bit, SizeGB decimal(9,1), GrowthGBMonth decimal(9,1));
INSERT @p (DatabaseName, Tier, WindowNo, FullDay, RunOrder, InGroup, SizeGB, GrowthGBMonth)
VALUES (N'HL_Core',         1, 1, NULL,  10, 1, 418,   9),
       (N'HL_Sign',         1, 1, NULL,  20, 1,  74,   3),
       (N'HL_Compliance',   1, 1, NULL,  30, 1, 186,   5),
       (N'HL_Parts',        1, 1, NULL,  40, 1, 238,   4),
       (N'HL_Identity',     1, 1, NULL,  50, 1,  12, 0.3),
       (N'HL_Docs_2026',    1, 1, NULL,  60, 1,  88,  64),
       (N'HL_Docs_2025',    2, 2, NULL, 110, 1, 752,   4),
       (N'HL_Audit',        2, 2, NULL, 120, 1, 264,  11),
       (N'HL_Report',       2, 2, NULL, 130, 1, 196,   6),
       (N'HL_Messaging',    2, 2, NULL, 140, 1,  41,   2),
       (N'HL_T_BlueRidge',  2, 2, NULL, 150, 1,  83,   3),
       (N'HL_T_Sandhills',  2, 2, NULL, 160, 1,  58,   2),
       (N'HL_T_Tidewater',  2, 2, NULL, 170, 1,  37,   1),
       (N'HL_T_Catawba',    2, 2, NULL, 180, 1,  29,   1),
       (N'HL_Docs_2024',    3, 1, 0,    210, 1, 806,   0),   -- Sunday
       (N'HL_Docs_2023',    3, 1, 1,    210, 1, 745,   0),   -- Monday
       (N'HL_Docs_2022',    3, 1, 2,    210, 1, 612,   0),   -- Tuesday
       (N'HL_Docs_2021',    3, 1, 3,    210, 1, 498,   0),   -- Wednesday
       (N'HL_Legacy_V3',    3, 1, 3,    220, 1, 127,   0),
       (N'HL_Docs_PRE2020', 3, 1, 4,    210, 1, 411,   0),   -- Thursday
       (N'HL_Docs_2020',    3, 1, 4,    220, 1, 344,   0),
       (N'HL_Audit_Arch',   3, 1, 5,    210, 1, 286,   0),   -- Friday; room to catch up a missed one
       (N'HL_Training',     3, 2, 0,    230, 0,  52,   0);   -- Sunday; on SQL03 only, SIMPLE, no log backups
BEGIN TRANSACTION;
DELETE t FROM bkp.DatabasePlan AS t WHERE EXISTS (SELECT 1 FROM @p AS p WHERE p.DatabaseName = t.DatabaseName);
INSERT bkp.DatabasePlan (DatabaseName, Tier, WindowNo, FullDay, RunOrder, InGroup, SizeGB, GrowthGBMonth)
SELECT DatabaseName, Tier, WindowNo, FullDay, RunOrder, InGroup, SizeGB, GrowthGBMonth FROM @p;
COMMIT;
GO

/* =====================================================================
   4. Views
   ===================================================================== */
-- Who is primary (WindowNo 0) and which window each secondary has, right now
CREATE OR ALTER VIEW bkp.NodeRole
AS
SELECT n.NodeName, n.FullFiles, n.FullRateGBMin, n.OutSince, n.WindowRank,
       WindowNo = CASE WHEN n.NodeName = gs.primary_replica THEN 0
                       ELSE ROW_NUMBER() OVER (PARTITION BY CASE WHEN n.NodeName = gs.primary_replica THEN 0 ELSE 1 END
                                               ORDER BY n.WindowRank, n.NodeName) END
FROM bkp.Node AS n
CROSS JOIN sys.dm_hadr_availability_group_states AS gs
JOIN sys.availability_groups AS g ON g.group_id = gs.group_id
WHERE g.name = N'HLAG01' AND gs.primary_replica IS NOT NULL;
GO
-- Routing lists as they are now, one row per entry
CREATE OR ALTER VIEW bkp.RoutingNow
AS
SELECT ForReplica = r.replica_server_name, Priority = rl.routing_priority, Target = t.replica_server_name
FROM sys.availability_read_only_routing_lists AS rl
JOIN sys.availability_replicas AS r ON r.replica_id = rl.replica_id
JOIN sys.availability_replicas AS t ON t.replica_id = rl.read_only_replica_id
JOIN sys.availability_groups AS g ON g.group_id = r.group_id
WHERE g.name = N'HLAG01';
GO
-- Read by the primary over the linked server. A run whose session is gone does not count.
CREATE OR ALTER VIEW bkp.FullRunStatus
AS
SELECT s.DoneDate, s.DoneWindow,
       IsRunning = CAST(CASE WHEN EXISTS (SELECT 1 FROM sys.dm_exec_sessions AS e
                                          WHERE e.session_id = s.RunSessionID
                                            AND e.login_time = s.RunLoginTime) THEN 1 ELSE 0 END AS bit)
FROM bkp.LocalState AS s;
GO
-- 1 = primary, 2 = secondary, 0 = anything else
CREATE OR ALTER FUNCTION bkp.fn_LocalRole ()
RETURNS tinyint
AS
BEGIN
    RETURN ISNULL((SELECT MAX(rs.role)
                   FROM sys.dm_hadr_availability_replica_states AS rs
                   JOIN sys.availability_groups AS g ON g.group_id = rs.group_id
                   WHERE g.name = N'HLAG01' AND rs.is_local = 1), 0);
END;
GO

/* =====================================================================
   5. Read routing
      On the primary: works out who should carry read-only sessions now
      and changes the routing lists only if they differ.
      On a secondary: notes since when it has been off the list.

      Both secondaries in service     shared evenly; primary as fallback
      One of them doing full backups  the other carries all
      One of them out of service      shared evenly with the primary; the
                                      primary alone during the window
      Both out of service             primary alone
   ===================================================================== */
CREATE OR ALTER PROCEDURE bkp.usp_Route
    @WhatIf bit = 0,
    @AsOf   datetime2(0) = NULL      -- for @WhatIf only
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @role tinyint = bkp.fn_LocalRole();

    IF @role = 2
    BEGIN
        IF @WhatIf = 1
        BEGIN
            PRINT N'This node is a secondary. Routing is decided on the primary.';
            RETURN;
        END;
        WAITFOR DELAY '00:00:20';    -- let a change made this minute arrive first
        IF bkp.fn_LocalRole() <> 2 RETURN;

        DECLARE @primary sysname = (SELECT NodeName FROM bkp.NodeRole WHERE WindowNo = 0);
        UPDATE bkp.LocalState
        SET OffListSince =
            CASE WHEN NOT EXISTS (SELECT 1 FROM bkp.RoutingNow WHERE ForReplica = @primary) THEN NULL
                 WHEN EXISTS (SELECT 1 FROM bkp.RoutingNow
                              WHERE ForReplica = @primary AND Target = @@SERVERNAME) THEN NULL
                 ELSE ISNULL(OffListSince, SYSDATETIME()) END;
        UPDATE bkp.Node SET OutSince = NULL WHERE OutSince IS NOT NULL;
        RETURN;
    END;
    IF @role <> 1 RETURN;

    DECLARE @now datetime2(0) = CASE WHEN @WhatIf = 1 THEN ISNULL(@AsOf, SYSDATETIME()) ELSE SYSDATETIME() END;
    DECLARE @today date = CAST(@now AS date), @t time(0) = CAST(@now AS time(0));
    DECLARE @day int = DATEDIFF(DAY, '19000107', @today) % 7;     -- 0 = Sunday

    -- State of the two secondaries
    DECLARE @n TABLE (NodeName sysname PRIMARY KEY, WindowNo tinyint, Healthy bit,
                      IsRunning bit, DoneDate date NULL, DoneWindow tinyint NULL);
    INSERT @n (NodeName, WindowNo, Healthy, IsRunning)
    SELECT w.NodeName, w.WindowNo,
           CASE WHEN rs.connected_state = 1 AND rs.synchronization_health <> 0 THEN 1 ELSE 0 END, 0
    FROM bkp.NodeRole AS w
    JOIN sys.availability_replicas AS r ON r.replica_server_name = w.NodeName
    JOIN sys.availability_groups AS g ON g.group_id = r.group_id AND g.name = N'HLAG01'
    LEFT JOIN sys.dm_hadr_availability_replica_states AS rs ON rs.replica_id = r.replica_id
    WHERE w.WindowNo > 0;

    DECLARE @node sysname, @sql nvarchar(max), @running bit, @doneDate date, @doneWindow tinyint, @warn nvarchar(1000) = N'';

    IF @WhatIf = 0
    BEGIN
        UPDATE bkp.LocalState SET OffListSince = NULL WHERE OffListSince IS NOT NULL;
        UPDATE d
        SET OutSince = CASE WHEN n.Healthy = 1 THEN NULL ELSE ISNULL(d.OutSince, @now) END
        FROM bkp.Node AS d JOIN @n AS n ON n.NodeName = d.NodeName;

        DECLARE c CURSOR LOCAL STATIC FOR SELECT NodeName FROM @n WHERE Healthy = 1;
        OPEN c;
        FETCH NEXT FROM c INTO @node;
        WHILE @@FETCH_STATUS = 0
        BEGIN
            SELECT @running = 0, @doneDate = NULL, @doneWindow = NULL;
            SET @sql = N'SELECT @r = IsRunning, @d = DoneDate, @w = DoneWindow FROM '
                     + QUOTENAME(@node) + N'.DBAUtil.bkp.FullRunStatus;';
            BEGIN TRY
                EXEC sys.sp_executesql @sql, N'@r bit OUTPUT, @d date OUTPUT, @w tinyint OUTPUT',
                     @r = @running OUTPUT, @d = @doneDate OUTPUT, @w = @doneWindow OUTPUT;
                UPDATE @n SET IsRunning = ISNULL(@running, 0), DoneDate = @doneDate, DoneWindow = @doneWindow
                WHERE NodeName = @node;
            END TRY
            BEGIN CATCH      -- fall back on the clock
                SET @warn += N' Status of ' + @node + N' not read: ' + LEFT(ERROR_MESSAGE(), 300);
            END CATCH;
            FETCH NEXT FROM c INTO @node;
        END;
        CLOSE c; DEALLOCATE c;
    END;

    -- Which secondary, if any, must be off the list
    DECLARE @off sysname = NULL, @carrier sysname, @healthy int = (SELECT COUNT(*) FROM @n WHERE Healthy = 1),
            @reason nvarchar(400);

    SELECT TOP (1) @off = NodeName FROM @n WHERE Healthy = 1 AND IsRunning = 1 ORDER BY WindowNo;

    IF @off IS NULL
    BEGIN
        SELECT TOP (1) @off = n.NodeName
        FROM bkp.FullWindow AS w
        JOIN @n AS n ON n.WindowNo = w.WindowNo
        WHERE w.DayNo = @day AND @t >= w.OffAt AND @t < w.BackAt
          AND n.Healthy = 1
          AND NOT (ISNULL(n.DoneDate, '19000101') = @today AND ISNULL(n.DoneWindow, 0) = w.WindowNo)
        ORDER BY w.WindowNo;

        -- Rule 5.3: never leave the sessions to a node that runs CHECKDB
        SET @carrier = ISNULL((SELECT TOP (1) NodeName FROM @n WHERE Healthy = 1 AND NodeName <> @off), @@SERVERNAME);
        IF @off IS NOT NULL
           AND EXISTS (SELECT 1 FROM bkp.FixedJob
                       WHERE DayNo = @day AND NotAlone = 1 AND NodeName = @carrier
                         AND @t >= DATEADD(MINUTE, -15, StartAt) AND @t < LongestEnd)
            SET @off = NULL;
    END;

    -- Wanted lists. Entries with the same priority share the sessions in turn.
    DECLARE @want TABLE (ForReplica sysname, Priority int, Target sysname, PRIMARY KEY (ForReplica, Target));

    INSERT @want (ForReplica, Priority, Target)
    SELECT @@SERVERNAME, 1, NodeName FROM @n WHERE Healthy = 1 AND NodeName <> ISNULL(@off, N'');
    INSERT @want (ForReplica, Priority, Target)
    SELECT @@SERVERNAME,
           CASE WHEN @healthy = 0 OR @healthy = 1 THEN 1 ELSE 2 END,
           @@SERVERNAME;

    -- The other replicas use their own list after a failover: start from an even share
    INSERT @want (ForReplica, Priority, Target)
    SELECT n.NodeName, CASE WHEN d.NodeName = n.NodeName THEN 2 ELSE 1 END, d.NodeName
    FROM @n AS n CROSS JOIN bkp.Node AS d
    WHERE n.Healthy = 1;

    SET @reason = CASE WHEN @off IS NOT NULL AND @healthy = 2 THEN N'Full backup window of ' + @off
                       WHEN @off IS NOT NULL THEN N'Full backup window of ' + @off + N', other secondary out of service'
                       WHEN @healthy = 2 THEN N'Both secondaries share'
                       WHEN @healthy = 1 THEN N'One secondary out of service, primary shares'
                       ELSE N'Both secondaries out of service' END;

    -- Compare and change
    DECLARE @replica sysname, @new nvarchar(1000), @old nvarchar(1000), @id bigint, @failed nvarchar(2000) = NULL;
    DECLARE r CURSOR LOCAL STATIC FOR
        SELECT ForReplica FROM @want GROUP BY ForReplica
        ORDER BY CASE WHEN ForReplica = @@SERVERNAME THEN 0 ELSE 1 END, ForReplica;
    OPEN r;
    FETCH NEXT FROM r INTO @replica;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SELECT @new = NULL, @old = NULL;
        SELECT @new = STRING_AGG(x.Grp, N',') WITHIN GROUP (ORDER BY x.Priority)
        FROM (SELECT Priority,
                     Grp = CASE WHEN COUNT(*) = 1 THEN N'' ELSE N'(' END
                         + STRING_AGG(N'N''' + Target + N'''', N',') WITHIN GROUP (ORDER BY Target)
                         + CASE WHEN COUNT(*) = 1 THEN N'' ELSE N')' END
              FROM @want WHERE ForReplica = @replica GROUP BY Priority) AS x;
        SELECT @old = STRING_AGG(x.Grp, N',') WITHIN GROUP (ORDER BY x.Priority)
        FROM (SELECT Priority,
                     Grp = CASE WHEN COUNT(*) = 1 THEN N'' ELSE N'(' END
                         + STRING_AGG(N'N''' + Target + N'''', N',') WITHIN GROUP (ORDER BY Target)
                         + CASE WHEN COUNT(*) = 1 THEN N'' ELSE N')' END
              FROM bkp.RoutingNow WHERE ForReplica = @replica GROUP BY Priority) AS x;

        IF @WhatIf = 1
            SELECT AsOf = @now, Replica = @replica, ListNow = @old, ListWanted = @new,
                   Reason = CASE WHEN @replica = @@SERVERNAME THEN @reason ELSE N'Used only after a failover' END;
        ELSE IF ISNULL(@old, N'') <> @new
        BEGIN
            INSERT bkp.RoutingLog (NodeName, ReplicaName, OldList, NewList, Reason, StartedAt)
            VALUES (@@SERVERNAME, @replica, @old, @new,
                    CASE WHEN @replica = @@SERVERNAME THEN @reason ELSE N'Reset for use after a failover' END,
                    SYSDATETIME());
            SET @id = SCOPE_IDENTITY();
            SET @sql = N'ALTER AVAILABILITY GROUP [HLAG01] MODIFY REPLICA ON N''' + @replica
                     + N''' WITH (PRIMARY_ROLE (READ_ONLY_ROUTING_LIST = (' + @new + N')));';
            BEGIN TRY
                EXEC master.sys.sp_executesql @sql;
                UPDATE bkp.RoutingLog SET FinishedAt = SYSDATETIME(), Result = 'OK', Detail = NULLIF(@warn, N'')
                WHERE RoutingLogID = @id;
            END TRY
            BEGIN CATCH
                SET @failed = ISNULL(@failed, N'') + N' ' + @replica + N': ' + LEFT(ERROR_MESSAGE(), 500);
                UPDATE bkp.RoutingLog
                SET FinishedAt = SYSDATETIME(), Result = 'FAILED', Detail = LEFT(ERROR_MESSAGE() + @warn, 2000)
                WHERE RoutingLogID = @id;
            END CATCH;
        END;
        FETCH NEXT FROM r INTO @replica;
    END;
    CLOSE r; DEALLOCATE r;

    -- This job runs every minute: fail it (and send mail) for the first failure in an hour only
    IF @failed IS NOT NULL
       AND NOT EXISTS (SELECT 1 FROM bkp.RoutingLog
                       WHERE Result = 'FAILED' AND StartedAt >= DATEADD(MINUTE, -60, @now) AND StartedAt < @now)
    BEGIN
        SET @failed = N'Read routing could not be changed.' + @failed;
        THROW 51001, @failed, 1;
    END;
END;
GO

/* =====================================================================
   6. Full backups
      Started every 5 minutes; does nothing unless this node's window is
      open, the node has been off the routing list for 15 minutes and
      work is left. Backups on a secondary have to be COPY_ONLY; the log
      chain is not affected and restores work in the usual way.

      Order in a window:
        1 Tier 1 of this window
        2 Tier 1 that nobody completed today (rule 3.4, or a late return)
        3 Tier 2   4 today's Tier 3   5 a Tier 3 missed earlier this week
      A failed backup is tried once more at the end. A backup that would
      pass LatestFinish or meet a fixed job is not started.
   ===================================================================== */
CREATE OR ALTER PROCEDURE bkp.usp_Full
    @WhatIf bit = 0,
    @AsOf   datetime2(0) = NULL      -- for @WhatIf only
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @role tinyint = bkp.fn_LocalRole();
    DECLARE @now datetime2(0) = CASE WHEN @WhatIf = 1 THEN ISNULL(@AsOf, SYSDATETIME()) ELSE SYSDATETIME() END;
    DECLARE @today date = CAST(@now AS date);
    DECLARE @day0 datetime2(0) = CAST(@today AS datetime2(0));
    DECLARE @day int = DATEDIFF(DAY, '19000107', @today) % 7;     -- 0 = Sunday

    DECLARE @windowNo tinyint, @files tinyint, @rate decimal(6,2), @solo bit = 0;
    SELECT @windowNo = WindowNo, @files = FullFiles, @rate = FullRateGBMin
    FROM bkp.NodeRole WHERE NodeName = @@SERVERNAME;

    IF @role = 1
    BEGIN
        -- Rule 3.1: the primary only if both secondaries have been out for 15 minutes.
        -- It then does both windows, with 2 files to be gentle on the live node.
        IF EXISTS (SELECT 1 FROM bkp.NodeRole
                   WHERE WindowNo > 0 AND (OutSince IS NULL OR OutSince > DATEADD(MINUTE, -15, SYSDATETIME())))
        BEGIN
            IF @WhatIf = 1 PRINT N'This node is primary and a secondary is in service: no full backups here.';
            RETURN;
        END;
        SELECT @solo = 1, @files = 2, @rate = 12.0, @windowNo = NULL;
    END
    ELSE IF @role <> 2 OR @windowNo IS NULL
        RETURN;

    DECLARE @startAt datetime2(0), @latest datetime2(0);
    DECLARE @openWindow tinyint;
    SELECT TOP (1) @openWindow = WindowNo,
           @startAt = DATEADD(SECOND, DATEDIFF(SECOND, '00:00:00', StartAt), @day0),
           @latest  = DATEADD(SECOND, DATEDIFF(SECOND, '00:00:00', LatestFinish), @day0)
    FROM bkp.FullWindow
    WHERE DayNo = @day AND (@windowNo IS NULL OR WindowNo = @windowNo)
      AND CAST(@now AS time(0)) >= StartAt AND CAST(@now AS time(0)) < LatestFinish
    ORDER BY WindowNo;
    IF @startAt IS NULL
    BEGIN
        IF @WhatIf = 1 PRINT N'No full backup window is open on this node at that time.';
        RETURN;
    END;
    SET @windowNo = @openWindow;

    IF @WhatIf = 0
    BEGIN
        IF EXISTS (SELECT 1 FROM bkp.LocalState WHERE DoneDate = @today AND DoneWindow = @windowNo) RETURN;

        IF @solo = 0
        BEGIN
            -- Rules 3.2 and 4.3: off the list for a full 15 minutes
            DECLARE @offSince datetime2(0) = (SELECT OffListSince FROM bkp.LocalState);
            DECLARE @wait int = 900 - DATEDIFF(SECOND, @offSince, SYSDATETIME());
            IF @offSince IS NULL OR @wait > 240 RETURN;       -- the next run, in 5 minutes, looks again
            IF @wait > 0
            BEGIN
                DECLARE @delay char(8) = CONVERT(char(8), DATEADD(SECOND, @wait, CAST('00:00:00' AS time(0))), 108);
                WAITFOR DELAY @delay;
            END;
            IF bkp.fn_LocalRole() <> 2 OR (SELECT OffListSince FROM bkp.LocalState) IS NULL RETURN;

            -- Application sessions still here? Give them up to 10 minutes more.
            DECLARE @left int = (SELECT COUNT(*) FROM sys.dm_exec_sessions
                                 WHERE is_user_process = 1 AND session_id <> @@SPID
                                   AND database_id = DB_ID(N'HL_Core')
                                   AND ISNULL(host_name, N'') NOT IN (SELECT NodeName FROM bkp.Node));
            IF @left > 0 AND SYSDATETIME() < DATEADD(MINUTE, 10, @startAt) RETURN;
        END;

        DECLARE @rc int;      -- rule 3.5: one full backup at a time on this node
        EXEC @rc = sys.sp_getapplock @Resource = N'HL Backup - Full', @LockMode = N'Exclusive',
                                     @LockOwner = N'Session', @LockTimeout = 0;
        IF @rc < 0 RETURN;

        UPDATE s SET RunSessionID = @@SPID, RunLoginTime = e.login_time
        FROM bkp.LocalState AS s JOIN sys.dm_exec_sessions AS e ON e.session_id = @@SPID;
        UPDATE bkp.BackupLog SET FinishedAt = SYSDATETIME(), Result = 'ABANDONED', Detail = N'Interrupted: node, Agent or role change'
        WHERE Kind = 'FULL' AND FinishedAt IS NULL;
    END;

    DECLARE @problems nvarchar(2000) = N'', @roleChanged bit = 0;

    BEGIN TRY
        -- Full backups completed in the last 8 days, from every node that answers
        CREATE TABLE #done (DatabaseName sysname COLLATE DATABASE_DEFAULT NOT NULL,
                            StartedAt datetime2(0) NOT NULL, SizeGB decimal(9,1) NULL);
        DECLARE @since datetime2(0) = DATEADD(DAY, -8, @day0), @node sysname, @sql nvarchar(max);
        DECLARE p CURSOR LOCAL STATIC FOR SELECT NodeName FROM bkp.Node;
        OPEN p;
        FETCH NEXT FROM p INTO @node;
        WHILE @@FETCH_STATUS = 0
        BEGIN
            SET @sql = N'INSERT #done (DatabaseName, StartedAt, SizeGB) SELECT DatabaseName, StartedAt, SizeGB FROM '
                     + CASE WHEN @node = @@SERVERNAME THEN N'' ELSE QUOTENAME(@node) + N'.' END
                     + N'DBAUtil.bkp.BackupLog WHERE Kind = ''FULL'' AND Result = ''OK'' AND StartedAt >= @since;';
            BEGIN TRY
                EXEC sys.sp_executesql @sql, N'@since datetime2(0)', @since = @since;
            END TRY
            BEGIN CATCH       -- node out of service: its backups count as not done
                PRINT N'Backup log of ' + @node + N' not read: ' + ERROR_MESSAGE();
            END CATCH;
            FETCH NEXT FROM p INTO @node;
        END;
        CLOSE p; DEALLOCATE p;

        -- What this window has to do
        DECLARE @installed date = (SELECT InstalledOn FROM bkp.LocalState);
        DECLARE @due TABLE (DatabaseName sysname PRIMARY KEY, Grp tinyint, RunOrder smallint, InGroup bit,
                            EstSec int, Attempts tinyint, Finished bit);
        INSERT @due (DatabaseName, Grp, RunOrder, InGroup, EstSec, Attempts, Finished)
        SELECT d.DatabaseName, g.Grp, d.RunOrder, d.InGroup,
               CEILING(60.0 * COALESCE((SELECT TOP (1) x.SizeGB FROM #done AS x
                                        WHERE x.DatabaseName = d.DatabaseName AND x.SizeGB IS NOT NULL
                                        ORDER BY x.StartedAt DESC),
                                       d.SizeGB + d.GrowthGBMonth * DATEDIFF(DAY, '20260208', @today) / 30.4) / @rate),
               (SELECT COUNT(*) FROM bkp.BackupLog AS b
                WHERE b.Kind = 'FULL' AND b.DatabaseName = d.DatabaseName
                  AND b.StartedAt >= @startAt AND b.Result IN ('FAILED', 'ABANDONED')), 0
        FROM bkp.DatabasePlan AS d
        JOIN sys.databases AS s ON s.name = d.DatabaseName AND s.state = 0
             AND ((d.InGroup = 1 AND s.replica_id IS NOT NULL) OR (d.InGroup = 0 AND s.replica_id IS NULL))
        CROSS APPLY (SELECT SchedDate = CASE WHEN d.FullDay IS NULL THEN @today
                                             ELSE DATEADD(DAY, -((@day - d.FullDay + 7) % 7), @today) END) AS sd
        CROSS APPLY (SELECT Grp = CASE WHEN d.Tier = 1 AND d.WindowNo = @windowNo THEN 1
                                       WHEN d.Tier = 1 AND @windowNo = 2          THEN 2
                                       WHEN d.WindowNo <> @windowNo               THEN 0
                                       WHEN d.Tier = 2                            THEN 3
                                       WHEN sd.SchedDate = @today                 THEN 4
                                       ELSE 5 END) AS g
        WHERE g.Grp > 0
          AND (d.FullDay IS NULL OR sd.SchedDate > @installed)   -- the old job did Tier 3 on the first day
          AND NOT EXISTS (SELECT 1 FROM #done AS x
                          WHERE x.DatabaseName = d.DatabaseName AND x.StartedAt >= CAST(sd.SchedDate AS datetime2(0)));

        -- The node that carries the sessions meanwhile (rule 5.3)
        DECLARE @carrier sysname =
            (SELECT TOP (1) r.Target FROM bkp.RoutingNow AS r
             JOIN bkp.NodeRole AS p ON p.NodeName = r.ForReplica AND p.WindowNo = 0
             WHERE r.Target <> @@SERVERNAME ORDER BY r.Priority, r.Target);

        DECLARE @db sysname, @inGroup bit, @est int, @grp tinyint, @id bigint, @i int,
                @dir nvarchar(400), @stamp char(15), @t0 datetime2(0), @size decimal(9,1), @err nvarchar(1500);
        DECLARE @plan TABLE (Seq int IDENTITY(1,1), DatabaseName sysname, Grp tinyint,
                             StartsAt datetime2(0), ExpectedFinish datetime2(0));

        WHILE 1 = 1
        BEGIN
            IF @WhatIf = 0
            BEGIN
                SET @now = SYSDATETIME();
                IF bkp.fn_LocalRole() <> @role BEGIN SET @roleChanged = 1; BREAK; END;
                -- As stand-in on the primary, stop as soon as a secondary is back
                IF @solo = 1 AND EXISTS (SELECT 1 FROM bkp.NodeRole WHERE WindowNo > 0 AND OutSince IS NULL)
                BEGIN SET @roleChanged = 1; BREAK; END;
            END;

            SET @db = NULL;
            SELECT TOP (1) @db = d.DatabaseName, @inGroup = d.InGroup, @est = d.EstSec, @grp = d.Grp
            FROM @due AS d
            WHERE d.Finished = 0 AND d.Attempts < 2
              AND DATEADD(SECOND, d.EstSec, @now) <= @latest
              AND NOT EXISTS (
                    SELECT 1 FROM bkp.FixedJob AS f
                    WHERE f.DayNo = @day
                      AND @now < DATEADD(SECOND, DATEDIFF(SECOND, '00:00:00', f.LongestEnd), @day0)
                      AND (   ((f.NodeName IS NULL OR f.NodeName = @@SERVERNAME)
                               AND DATEADD(SECOND, d.EstSec, @now)
                                   > DATEADD(SECOND, DATEDIFF(SECOND, '00:00:00', f.StartAt), @day0))
                           OR (f.NodeName = @carrier AND f.NotAlone = 1       -- plus 15 minutes to return
                               AND DATEADD(SECOND, d.EstSec + 900, @now)
                                   > DATEADD(SECOND, DATEDIFF(SECOND, '00:00:00', f.StartAt), @day0))))
            ORDER BY d.Attempts, d.Grp, d.RunOrder;
            IF @db IS NULL BREAK;

            IF @WhatIf = 1
            BEGIN
                INSERT @plan (DatabaseName, Grp, StartsAt, ExpectedFinish)
                VALUES (@db, @grp, @now, DATEADD(SECOND, @est, @now));
                UPDATE @due SET Finished = 1 WHERE DatabaseName = @db;
                SET @now = DATEADD(SECOND, @est + 5, @now);
                CONTINUE;
            END;

            SET @t0    = SYSDATETIME();

… (the rest is in the original file)
```

## HLAG01\_weekly\_backup\_schedule.xlsx

[Open the file](output/HLAG01_weekly_backup_schedule.xlsx) · Excel workbook, 62 KB

**Sheet: Summary**

| HLAG01 weekly backup schedule |   |   |   |   |   |
|---|---|---|---|---|---|
| HangarLog. Built to DBS-07 Rev. 4, from database sizes of February 8, 2026 and session logs of January 12 to February 8, 2026. |   |   |   |   |   |
| All full backups move to the early morning and late morning, outside the overnight hours when line crews sign off aircraft. HangarLog is no longer put in read-only mode. |   |   |   |   |   |
| The two windows |   |   |   |   |   |
|   | GSO-SQL02 | GSO-SQL03 | Remark |   |   |
| Databases | Tier 1 daily, Tier 3 weekly | Tier 2 daily, HL\_Training weekly |   |   |   |
| Off the routing list from | 05:00 | 08:00 (Sat 07:15) | The other node carries all sessions |   |   |
| First full backup | 05:15 | 08:15 (Sat 07:30) |   |   |   |
| Latest finish | 07:45 (Sat 07:00) | 12:55 (Sat 10:15) | No backup is started that would end later |   |   |
| Latest expected finish today | 06:58 | 10:21 |   |   |   |
| Latest expected finish in 6 months | 07:27 | 10:36 |   |   |   |
| Read per week today (GB) | 10941 | 10272 | Similar shares on both nodes |   |   |
| Highest load against the DBS-07 limits |   |   |   |   |   |
| Measure | GSO-SQL02 | Limit | GSO-SQL03 | Limit | Remark |
| Read-only sessions, hourly peak | 860 | 900 | 590 | 640 | Today SQL02 alone peaks at 1,179, above its rating |
| Commit latency on the primary (ms) | 7.9 | 10 | 2.9 | 10 | 4 files on SQL02, 2 on SQL03; December tests |
| Redo delay on the node (seconds) | 6 | 60 | 38 | 60 | 8 files on SQL02 or 4 on SQL03 would break a limit |
| Tightest window today (minutes) | 103.438 | 150 | 122.25 | 165 | Limit = minutes available; SQL02 Sunday, SQL03 Saturday |
| Tightest window in 6 months (minutes) | 132.353 | 150 | 137.25 | 165 | Same days |
| Points to know |   |   |   |   |   |
| •  Why not at night: between 22:00 and 03:00 there are up to 1,179 sessions, more than either secondary may carry alone (900 and 640). |   |   |   |   |   |
| •  Tightest hour: on weekdays at 10:00 SQL02 may carry 860 of its 900 sessions while SQL03 runs its backups. About 4% more sessions would reach the limit. |   |   |   |   |   |
| •  Tier 1 log backups now continue every 15 minutes through the night. Until now they stopped while HangarLog was read-only: about 2 hours a night, over 5 on Sundays. |   |   |   |   |   |
| •  Growth is largest in HL\_Docs\_2026 (64 GB a month). The schedule holds for six months; review it in September 2026 and again when HL\_Docs\_2027 opens in January. |   |   |   |   |   |
| •  After a failover, GSO-SQL01 takes the place of GSO-SQL02 everywhere in this workbook. Times stay the same. |   |   |   |   |   |

**Sheet: Week at a glance**

| Week at a glance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Full backup windows and the fixed jobs they avoid. Each cell is 15 minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Node | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
| Monday | GSO-SQL02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-SQL03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-BK01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tuesday | GSO-SQL02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-SQL03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-BK01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wednesday | GSO-SQL02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-SQL03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-BK01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thursday | GSO-SQL02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-SQL03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-BK01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Friday | GSO-SQL02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-SQL03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-BK01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Saturday | GSO-SQL02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-SQL03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-BK01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sunday | GSO-SQL02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-SQL03 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | GSO-BK01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Full backups, expected today |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Extra time needed with six months of growth |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Rest of the window: node off the routing list at most this long |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | CHECKDB (longest run) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | BI extract (longest run) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | BK01 off-site copy (longest run) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | BK01 clean-up (longest run) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tier 3 databases by day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Monday |   | HL\_Docs\_2023 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tuesday |   | HL\_Docs\_2022 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wednesday |   | HL\_Docs\_2021, HL\_Legacy\_V3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thursday |   | HL\_Docs\_PRE2020, HL\_Docs\_2020 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Friday |   | HL\_Audit\_Arch |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Saturday |   | None |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sunday |   | HL\_Docs\_2024, HL\_Training (on SQL03) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tier 1 is backed up daily on SQL02, Tier 2 daily on SQL03. Log backups run all day and are not shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Full backups**

| Full backup schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per backup. Expected times follow from size and the tested speed of the node; each backup starts 5 seconds after the one before. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Node | Order | Database | Tier | Files | Size today (GB) | Minutes today | Start today | Finish today | Size in 6 months | Minutes in 6 months | Start in 6 months | Finish in 6 months |
| Monday | GSO-SQL02 | 1 | HL\_Core | 1 | 4 | 418 | 23.6158 | 05:15 | 05:38 | 472 | 26.6667 | 05:15 | 05:41 |
| Monday | GSO-SQL02 | 2 | HL\_Sign | 1 | 4 | 74 | 4.1808 | 05:38 | 05:42 | 92 | 5.1977 | 05:41 | 05:46 |
| Monday | GSO-SQL02 | 3 | HL\_Compliance | 1 | 4 | 186 | 10.5085 | 05:42 | 05:53 | 216 | 12.2034 | 05:47 | 05:59 |
| Monday | GSO-SQL02 | 4 | HL\_Parts | 1 | 4 | 238 | 13.4463 | 05:53 | 06:07 | 262 | 14.8023 | 05:59 | 06:14 |
| Monday | GSO-SQL02 | 5 | HL\_Identity | 1 | 4 | 12 | 0.678 | 06:07 | 06:07 | 13.8 | 0.7797 | 06:14 | 06:14 |
| Monday | GSO-SQL02 | 6 | HL\_Docs\_2026 | 1 | 4 | 88 | 4.9718 | 06:07 | 06:12 | 472 | 26.6667 | 06:15 | 06:41 |
| Monday | GSO-SQL02 | 7 | HL\_Docs\_2023 | 3 | 4 | 745 | 42.0904 | 06:12 | 06:54 | 745 | 42.0904 | 06:41 | 07:23 |
| Monday | GSO-SQL03 | 1 | HL\_Docs\_2025 | 2 | 2 | 752 | 62.6667 | 08:15 | 09:17 | 776 | 64.6667 | 08:15 | 09:19 |
| Monday | GSO-SQL03 | 2 | HL\_Audit | 2 | 2 | 264 | 22 | 09:17 | 09:39 | 330 | 27.5 | 09:19 | 09:47 |
| Monday | GSO-SQL03 | 3 | HL\_Report | 2 | 2 | 196 | 16.3333 | 09:39 | 09:56 | 232 | 19.3333 | 09:47 | 10:06 |
| Monday | GSO-SQL03 | 4 | HL\_Messaging | 2 | 2 | 41 | 3.4167 | 09:56 | 09:59 | 53 | 4.4167 | 10:06 | 10:11 |
| Monday | GSO-SQL03 | 5 | HL\_T\_BlueRidge | 2 | 2 | 83 | 6.9167 | 09:59 | 10:06 | 101 | 8.4167 | 10:11 | 10:19 |
| Monday | GSO-SQL03 | 6 | HL\_T\_Sandhills | 2 | 2 | 58 | 4.8333 | 10:06 | 10:11 | 70 | 5.8333 | 10:19 | 10:25 |
| Monday | GSO-SQL03 | 7 | HL\_T\_Tidewater | 2 | 2 | 37 | 3.0833 | 10:11 | 10:14 | 43 | 3.5833 | 10:25 | 10:29 |
| Monday | GSO-SQL03 | 8 | HL\_T\_Catawba | 2 | 2 | 29 | 2.4167 | 10:14 | 10:17 | 35 | 2.9167 | 10:29 | 10:32 |
| Tuesday | GSO-SQL02 | 1 | HL\_Core | 1 | 4 | 418 | 23.6158 | 05:15 | 05:38 | 472 | 26.6667 | 05:15 | 05:41 |
| Tuesday | GSO-SQL02 | 2 | HL\_Sign | 1 | 4 | 74 | 4.1808 | 05:38 | 05:42 | 92 | 5.1977 | 05:41 | 05:46 |
| Tuesday | GSO-SQL02 | 3 | HL\_Compliance | 1 | 4 | 186 | 10.5085 | 05:42 | 05:53 | 216 | 12.2034 | 05:47 | 05:59 |
| Tuesday | GSO-SQL02 | 4 | HL\_Parts | 1 | 4 | 238 | 13.4463 | 05:53 | 06:07 | 262 | 14.8023 | 05:59 | 06:14 |
| Tuesday | GSO-SQL02 | 5 | HL\_Identity | 1 | 4 | 12 | 0.678 | 06:07 | 06:07 | 13.8 | 0.7797 | 06:14 | 06:14 |
| Tuesday | GSO-SQL02 | 6 | HL\_Docs\_2026 | 1 | 4 | 88 | 4.9718 | 06:07 | 06:12 | 472 | 26.6667 | 06:15 | 06:41 |
| Tuesday | GSO-SQL02 | 7 | HL\_Docs\_2022 | 3 | 4 | 612 | 34.5763 | 06:12 | 06:47 | 612 | 34.5763 | 06:41 | 07:16 |
| Tuesday | GSO-SQL03 | 1 | HL\_Docs\_2025 | 2 | 2 | 752 | 62.6667 | 08:15 | 09:17 | 776 | 64.6667 | 08:15 | 09:19 |
| Tuesday | GSO-SQL03 | 2 | HL\_Audit | 2 | 2 | 264 | 22 | 09:17 | 09:39 | 330 | 27.5 | 09:19 | 09:47 |
| Tuesday | GSO-SQL03 | 3 | HL\_Report | 2 | 2 | 196 | 16.3333 | 09:39 | 09:56 | 232 | 19.3333 | 09:47 | 10:06 |
| Tuesday | GSO-SQL03 | 4 | HL\_Messaging | 2 | 2 | 41 | 3.4167 | 09:56 | 09:59 | 53 | 4.4167 | 10:06 | 10:11 |
| Tuesday | GSO-SQL03 | 5 | HL\_T\_BlueRidge | 2 | 2 | 83 | 6.9167 | 09:59 | 10:06 | 101 | 8.4167 | 10:11 | 10:19 |
| Tuesday | GSO-SQL03 | 6 | HL\_T\_Sandhills | 2 | 2 | 58 | 4.8333 | 10:06 | 10:11 | 70 | 5.8333 | 10:19 | 10:25 |
| Tuesday | GSO-SQL03 | 7 | HL\_T\_Tidewater | 2 | 2 | 37 | 3.0833 | 10:11 | 10:14 | 43 | 3.5833 | 10:25 | 10:29 |
| Tuesday | GSO-SQL03 | 8 | HL\_T\_Catawba | 2 | 2 | 29 | 2.4167 | 10:14 | 10:17 | 35 | 2.9167 | 10:29 | 10:32 |
| Wednesday | GSO-SQL02 | 1 | HL\_Core | 1 | 4 | 418 | 23.6158 | 05:15 | 05:38 | 472 | 26.6667 | 05:15 | 05:41 |
| Wednesday | GSO-SQL02 | 2 | HL\_Sign | 1 | 4 | 74 | 4.1808 | 05:38 | 05:42 | 92 | 5.1977 | 05:41 | 05:46 |
| Wednesday | GSO-SQL02 | 3 | HL\_Compliance | 1 | 4 | 186 | 10.5085 | 05:42 | 05:53 | 216 | 12.2034 | 05:47 | 05:59 |
| Wednesday | GSO-SQL02 | 4 | HL\_Parts | 1 | 4 | 238 | 13.4463 | 05:53 | 06:07 | 262 | 14.8023 | 05:59 | 06:14 |
| Wednesday | GSO-SQL02 | 5 | HL\_Identity | 1 | 4 | 12 | 0.678 | 06:07 | 06:07 | 13.8 | 0.7797 | 06:14 | 06:14 |
| Wednesday | GSO-SQL02 | 6 | HL\_Docs\_2026 | 1 | 4 | 88 | 4.9718 | 06:07 | 06:12 | 472 | 26.6667 | 06:15 | 06:41 |
| Wednesday | GSO-SQL02 | 7 | HL\_Docs\_2021 | 3 | 4 | 498 | 28.1356 | 06:12 | 06:41 | 498 | 28.1356 | 06:41 | 07:09 |
| Wednesday | GSO-SQL02 | 8 | HL\_Legacy\_V3 | 3 | 4 | 127 | 7.1751 | 06:41 | 06:48 | 127 | 7.1751 | 07:10 | 07:17 |
| Wednesday | GSO-SQL03 | 1 | HL\_Docs\_2025 | 2 | 2 | 752 | 62.6667 | 08:15 | 09:17 | 776 | 64.6667 | 08:15 | 09:19 |
| Wednesday | GSO-SQL03 | 2 | HL\_Audit | 2 | 2 | 264 | 22 | 09:17 | 09:39 | 330 | 27.5 | 09:19 | 09:47 |
| Wednesday | GSO-SQL03 | 3 | HL\_Report | 2 | 2 | 196 | 16.3333 | 09:39 | 09:56 | 232 | 19.3333 | 09:47 | 10:06 |
| Wednesday | GSO-SQL03 | 4 | HL\_Messaging | 2 | 2 | 41 | 3.4167 | 09:56 | 09:59 | 53 | 4.4167 | 10:06 | 10:11 |
| Wednesday | GSO-SQL03 | 5 | HL\_T\_BlueRidge | 2 | 2 | 83 | 6.9167 | 09:59 | 10:06 | 101 | 8.4167 | 10:11 | 10:19 |
| Wednesday | GSO-SQL03 | 6 | HL\_T\_Sandhills | 2 | 2 | 58 | 4.8333 | 10:06 | 10:11 | 70 | 5.8333 | 10:19 | 10:25 |
| Wednesday | GSO-SQL03 | 7 | HL\_T\_Tidewater | 2 | 2 | 37 | 3.0833 | 10:11 | 10:14 | 43 | 3.5833 | 10:25 | 10:29 |
| Wednesday | GSO-SQL03 | 8 | HL\_T\_Catawba | 2 | 2 | 29 | 2.4167 | 10:14 | 10:17 | 35 | 2.9167 | 10:29 | 10:32 |
| Thursday | GSO-SQL02 | 1 | HL\_Core | 1 | 4 | 418 | 23.6158 | 05:15 | 05:38 | 472 | 26.6667 | 05:15 | 05:41 |
| Thursday | GSO-SQL02 | 2 | HL\_Sign | 1 | 4 | 74 | 4.1808 | 05:38 | 05:42 | 92 | 5.1977 | 05:41 | 05:46 |
| Thursday | GSO-SQL02 | 3 | HL\_Compliance | 1 | 4 | 186 | 10.5085 | 05:42 | 05:53 | 216 | 12.2034 | 05:47 | 05:59 |
| Thursday | GSO-SQL02 | 4 | HL\_Parts | 1 | 4 | 238 | 13.4463 | 05:53 | 06:07 | 262 | 14.8023 | 05:59 | 06:14 |
| Thursday | GSO-SQL02 | 5 | HL\_Identity | 1 | 4 | 12 | 0.678 | 06:07 | 06:07 | 13.8 | 0.7797 | 06:14 | 06:14 |
| Thursday | GSO-SQL02 | 6 | HL\_Docs\_2026 | 1 | 4 | 88 | 4.9718 | 06:07 | 06:12 | 472 | 26.6667 | 06:15 | 06:41 |
| Thursday | GSO-SQL02 | 7 | HL\_Docs\_PRE2020 | 3 | 4 | 411 | 23.2203 | 06:12 | 06:36 | 411 | 23.2203 | 06:41 | 07:05 |
| Thursday | GSO-SQL02 | 8 | HL\_Docs\_2020 | 3 | 4 | 344 | 19.435 | 06:36 | 06:55 | 344 | 19.435 | 07:05 | 07:24 |
| Thursday | GSO-SQL03 | 1 | HL\_Docs\_2025 | 2 | 2 | 752 | 62.6667 | 08:15 | 09:17 | 776 | 64.6667 | 08:15 | 09:19 |
| Thursday | GSO-SQL03 | 2 | HL\_Audit | 2 | 2 | 264 | 22 | 09:17 | 09:39 | 330 | 27.5 | 09:19 | 09:47 |
| Thursday | GSO-SQL03 | 3 | HL\_Report | 2 | 2 | 196 | 16.3333 | 09:39 | 09:56 | 232 | 19.3333 | 09:47 | 10:06 |

… (53 more rows in the original file)

**Sheet: Log backups**

| Log backup schedule |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Every day, around the clock, also while full backups run. Start times are minutes past each hour. |   |   |   |   |   |   |   |   |   |   |
| Database | Tier | Every | Minutes past the hour | Backups per day | Usual node | If that node is out | Expected finish | Log (GB per day) | Average size (MB) | Folder on GSO-BK01 |
| HL\_Core | 1 | 15 | :00  :15  :30  :45 | 96 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 31 | 330.667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Core\\LOG |
| HL\_Sign | 1 | 15 | :00  :15  :30  :45 | 96 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 9 | 96 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Sign\\LOG |
| HL\_Compliance | 1 | 15 | :00  :15  :30  :45 | 96 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 7 | 74.6667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Compliance\\LOG |
| HL\_Parts | 1 | 15 | :00  :15  :30  :45 | 96 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 8 | 85.3333 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Parts\\LOG |
| HL\_Identity | 1 | 15 | :00  :15  :30  :45 | 96 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 1 | 10.6667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Identity\\LOG |
| HL\_Docs\_2026 | 1 | 15 | :00  :15  :30  :45 | 96 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 3 | 32 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Docs\_2026\\LOG |
| HL\_Docs\_2025 | 2 | 30 | :05  :35 | 48 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 1 | 21.3333 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Docs\_2025\\LOG |
| HL\_Audit | 2 | 30 | :05  :35 | 48 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 12 | 256 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Audit\\LOG |
| HL\_Report | 2 | 30 | :05  :35 | 48 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 5 | 106.667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Report\\LOG |
| HL\_Messaging | 2 | 30 | :05  :35 | 48 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 3 | 64 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Messaging\\LOG |
| HL\_T\_BlueRidge | 2 | 30 | :05  :35 | 48 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 2 | 42.6667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_T\_BlueRidge\\LOG |
| HL\_T\_Sandhills | 2 | 30 | :05  :35 | 48 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 2 | 42.6667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_T\_Sandhills\\LOG |
| HL\_T\_Tidewater | 2 | 30 | :05  :35 | 48 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 1 | 21.3333 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_T\_Tidewater\\LOG |
| HL\_T\_Catawba | 2 | 30 | :05  :35 | 48 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 1 | 21.3333 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_T\_Catawba\\LOG |
| HL\_Docs\_2024 | 3 | 60 | :10 | 24 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 0.1 | 4.2667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Docs\_2024\\LOG |
| HL\_Docs\_2023 | 3 | 60 | :10 | 24 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 0.1 | 4.2667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Docs\_2023\\LOG |
| HL\_Docs\_2022 | 3 | 60 | :10 | 24 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 0.1 | 4.2667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Docs\_2022\\LOG |
| HL\_Docs\_2021 | 3 | 60 | :10 | 24 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 0.1 | 4.2667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Docs\_2021\\LOG |
| HL\_Docs\_PRE2020 | 3 | 60 | :10 | 24 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 0.1 | 4.2667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Docs\_PRE2020\\LOG |
| HL\_Audit\_Arch | 3 | 60 | :10 | 24 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 0.1 | 4.2667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Audit\_Arch\\LOG |
| HL\_Legacy\_V3 | 3 | 60 | :10 | 24 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 0.1 | 4.2667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Legacy\_V3\\LOG |
| HL\_Docs\_2020 | 3 | 60 | :10 | 24 | GSO-SQL02 | GSO-SQL03 | Within 1 min | 0.1 | 4.2667 | \\\\GSO-BK01\\sqlbackup\\HLAG01\\HL\_Docs\_2020\\LOG |
| Total |   |   |   | 1152 |   |   |   | 86.8 |   |   |
| GSO-SQL02 stands for "the secondary of the SQL01/SQL02 pair"; after a failover it is GSO-SQL01. It is synchronous, so it always has the newest log. |   |   |   |   |   |   |   |   |   |   |
| Expected finish: today's job backs up all 22 logs, one after the other, in under 1 minute (inventory, January average). |   |   |   |   |   |   |   |   |   |   |
| No log backups: HL\_Training (SIMPLE recovery model) and HL\_Conv\_2018 (SIMPLE, offline). |   |   |   |   |   |   |   |   |   |   |
| If both secondaries are out, the primary takes the log backups. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Session load**

| Read-only sessions on each node, hour by hour |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Highest hourly peak in the last four weeks, against the node ratings. A backup window counts until its latest end, even if the backups finish earlier. |   |   |   |   |   |   |   |   |   |   |
| Monday to Friday |   |   |   |   |   |   |   |   |   |   |
| Hour | All sessions, peak | Who carries them | GSO-SQL02 sessions | Limit | Used | GSO-SQL03 sessions | Limit | Used | Within limits | Note |
| 00:00 | 1137 | Shared evenly | 569 | 900 | 0.6322 | 569 | 640 | 0.8891 | OK |   |
| 01:00 | 1179 | Shared evenly | 590 | 900 | 0.6556 | 590 | 640 | 0.9219 | OK |   |
| 02:00 | 1096 | Shared evenly | 548 | 900 | 0.6089 | 548 | 640 | 0.8562 | OK |   |
| 03:00 | 960 | Shared evenly | 480 | 900 | 0.5333 | 480 | 640 | 0.75 | OK |   |
| 04:00 | 790 | Shared evenly | 395 | 900 | 0.4389 | 395 | 640 | 0.6172 | OK |   |
| 05:00 | 575 | SQL03; SQL02 in window | 0 | 900 | 0 | 575 | 640 | 0.8984 | OK |   |
| 06:00 | 493 | SQL03; SQL02 in window | 0 | 900 | 0 | 493 | 640 | 0.7703 | OK |   |
| 07:00 | 589 | SQL03; SQL02 in window | 0 | 900 | 0 | 589 | 640 | 0.9203 | OK |   |
| 08:00 | 745 | SQL02; SQL03 in window | 745 | 900 | 0.8278 | 0 | 640 | 0 | OK |   |
| 09:00 | 822 | SQL02; SQL03 in window | 822 | 900 | 0.9133 | 0 | 640 | 0 | OK |   |
| 10:00 | 860 | SQL02; SQL03 in window | 860 | 900 | 0.9556 | 0 | 640 | 0 | OK |   |
| 11:00 | 827 | SQL02; SQL03 in window | 827 | 900 | 0.9189 | 0 | 640 | 0 | OK |   |
| 12:00 | 749 | SQL02; SQL03 in window | 749 | 900 | 0.8322 | 0 | 640 | 0 | OK |   |
| 13:00 | 811 | SQL02; SQL03 in window | 811 | 900 | 0.9011 | 0 | 640 | 0 | OK | Until 13:10 at latest |
| 14:00 | 846 | Shared evenly | 423 | 900 | 0.47 | 423 | 640 | 0.6609 | OK |   |
| 15:00 | 785 | Shared evenly | 393 | 900 | 0.4367 | 393 | 640 | 0.6141 | OK |   |
| 16:00 | 706 | Shared evenly | 353 | 900 | 0.3922 | 353 | 640 | 0.5516 | OK |   |
| 17:00 | 573 | Shared evenly | 287 | 900 | 0.3189 | 287 | 640 | 0.4484 | OK |   |
| 18:00 | 489 | Shared evenly | 245 | 900 | 0.2722 | 245 | 640 | 0.3828 | OK |   |
| 19:00 | 605 | Shared evenly | 303 | 900 | 0.3367 | 303 | 640 | 0.4734 | OK |   |
| 20:00 | 810 | Shared evenly | 405 | 900 | 0.45 | 405 | 640 | 0.6328 | OK |   |
| 21:00 | 951 | Shared evenly | 476 | 900 | 0.5289 | 476 | 640 | 0.7438 | OK |   |
| 22:00 | 1071 | Shared evenly | 536 | 900 | 0.5956 | 536 | 640 | 0.8375 | OK |   |
| 23:00 | 1113 | Shared evenly | 557 | 900 | 0.6189 | 557 | 640 | 0.8703 | OK |   |
| Highest | 1179 |   | 860 |   | 0.9556 | 590 |   | 0.9219 |   |   |
| Saturday |   |   |   |   |   |   |   |   |   |   |
| Hour | All sessions, peak | Who carries them | GSO-SQL02 sessions | Limit | Used | GSO-SQL03 sessions | Limit | Used | Within limits | Note |
| 00:00 | 1025 | Shared evenly | 513 | 900 | 0.57 | 513 | 640 | 0.8016 | OK |   |
| 01:00 | 1056 | Shared evenly | 528 | 900 | 0.5867 | 528 | 640 | 0.825 | OK |   |
| 02:00 | 986 | Shared evenly | 493 | 900 | 0.5478 | 493 | 640 | 0.7703 | OK |   |
| 03:00 | 845 | Shared evenly | 423 | 900 | 0.47 | 423 | 640 | 0.6609 | OK |   |
| 04:00 | 722 | Shared evenly | 361 | 900 | 0.4011 | 361 | 640 | 0.5641 | OK |   |
| 05:00 | 516 | SQL03; SQL02 in window | 0 | 900 | 0 | 516 | 640 | 0.8063 | OK |   |
| 06:00 | 429 | SQL03; SQL02 in window | 0 | 900 | 0 | 429 | 640 | 0.6703 | OK |   |
| 07:00 | 441 | SQL03, then SQL02 | 441 | 900 | 0.49 | 441 | 640 | 0.6891 | OK | Change-over 07:15 |
| 08:00 | 480 | SQL02; SQL03 in window | 480 | 900 | 0.5333 | 0 | 640 | 0 | OK |   |
| 09:00 | 518 | SQL02; SQL03 in window | 518 | 900 | 0.5756 | 0 | 640 | 0 | OK |   |
| 10:00 | 537 | SQL02; SQL03 in window | 537 | 900 | 0.5967 | 0 | 640 | 0 | OK | Until 10:30 at latest |
| 11:00 | 532 | Shared evenly | 266 | 900 | 0.2956 | 266 | 640 | 0.4156 | OK | CHECKDB SQL02 |
| 12:00 | 512 | Shared evenly | 256 | 900 | 0.2844 | 256 | 640 | 0.4 | OK | CHECKDB SQL02 |
| 13:00 | 513 | Shared evenly | 257 | 900 | 0.2856 | 257 | 640 | 0.4016 | OK | CHECKDB SQL02 |
| 14:00 | 533 | Shared evenly | 267 | 900 | 0.2967 | 267 | 640 | 0.4172 | OK | CHECKDB SQL02 |
| 15:00 | 512 | Shared evenly | 256 | 900 | 0.2844 | 256 | 640 | 0.4 | OK |   |
| 16:00 | 482 | Shared evenly | 241 | 900 | 0.2678 | 241 | 640 | 0.3766 | OK |   |
| 17:00 | 445 | Shared evenly | 223 | 900 | 0.2478 | 223 | 640 | 0.3484 | OK |   |
| 18:00 | 433 | Shared evenly | 217 | 900 | 0.2411 | 217 | 640 | 0.3391 | OK |   |
| 19:00 | 534 | Shared evenly | 267 | 900 | 0.2967 | 267 | 640 | 0.4172 | OK |   |
| 20:00 | 706 | Shared evenly | 353 | 900 | 0.3922 | 353 | 640 | 0.5516 | OK |   |
| 21:00 | 829 | Shared evenly | 415 | 900 | 0.4611 | 415 | 640 | 0.6484 | OK |   |
| 22:00 | 942 | Shared evenly | 471 | 900 | 0.5233 | 471 | 640 | 0.7359 | OK |   |
| 23:00 | 1006 | Shared evenly | 503 | 900 | 0.5589 | 503 | 640 | 0.7859 | OK |   |
| Highest | 1056 |   | 537 |   | 0.5967 | 528 |   | 0.825 |   |   |
| Sunday |   |   |   |   |   |   |   |   |   |   |
| Hour | All sessions, peak | Who carries them | GSO-SQL02 sessions | Limit | Used | GSO-SQL03 sessions | Limit | Used | Within limits | Note |
| 00:00 | 1025 | Shared evenly | 513 | 900 | 0.57 | 513 | 640 | 0.8016 | OK |   |
| 01:00 | 1056 | Shared evenly | 528 | 900 | 0.5867 | 528 | 640 | 0.825 | OK |   |

… (32 more rows in the original file)

**Sheet: Window fit**

| Full backup windows: time needed and time available |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Minutes of full backups in each window, today and with six months of growth. |   |   |   |   |   |   |   |   |   |   |
| Day | Node | Off routing list | First full | Latest finish | Minutes available | Minutes needed today | Expected finish today | Minutes needed in 6 months | Expected finish in 6 months | Minutes spare in 6 months |
| Monday | GSO-SQL02 | 05:00 | 05:15 | 07:45 | 150 | 99.9915 | 06:54 | 128.907 | 07:23 | 21.0932 |
| Monday | GSO-SQL03 | 08:00 | 08:15 | 12:55 | 280 | 122.25 | 10:17 | 137.25 | 10:32 | 142.75 |
| Tuesday | GSO-SQL02 | 05:00 | 05:15 | 07:45 | 150 | 92.4774 | 06:47 | 121.393 | 07:16 | 28.6073 |
| Tuesday | GSO-SQL03 | 08:00 | 08:15 | 12:55 | 280 | 122.25 | 10:17 | 137.25 | 10:32 | 142.75 |
| Wednesday | GSO-SQL02 | 05:00 | 05:15 | 07:45 | 150 | 93.2952 | 06:48 | 122.21 | 07:17 | 27.7895 |
| Wednesday | GSO-SQL03 | 08:00 | 08:15 | 12:55 | 280 | 122.25 | 10:17 | 137.25 | 10:32 | 142.75 |
| Thursday | GSO-SQL02 | 05:00 | 05:15 | 07:45 | 150 | 100.64 | 06:55 | 129.555 | 07:24 | 20.4449 |
| Thursday | GSO-SQL03 | 08:00 | 08:15 | 12:55 | 280 | 122.25 | 10:17 | 137.25 | 10:32 | 142.75 |
| Friday | GSO-SQL02 | 05:00 | 05:15 | 07:45 | 150 | 74.0593 | 06:29 | 102.975 | 06:57 | 47.0254 |
| Friday | GSO-SQL03 | 08:00 | 08:15 | 12:55 | 280 | 122.25 | 10:17 | 137.25 | 10:32 | 142.75 |
| Saturday | GSO-SQL02 | 05:00 | 05:15 | 07:00 | 105 | 57.8178 | 06:12 | 86.7331 | 06:41 | 18.2669 |
| Saturday | GSO-SQL03 | 07:15 | 07:30 | 10:15 | 165 | 122.25 | 09:32 | 137.25 | 09:47 | 27.75 |
| Sunday | GSO-SQL02 | 05:00 | 05:15 | 07:45 | 150 | 103.438 | 06:58 | 132.353 | 07:27 | 17.6469 |
| Sunday | GSO-SQL03 | 08:00 | 08:15 | 12:55 | 280 | 126.667 | 10:21 | 141.667 | 10:36 | 138.333 |
| A node is back on the routing list a minute or two after its last full backup, and at the latest 15 minutes after "Latest finish". |   |   |   |   |   |   |   |   |   |   |
| Saturday is shorter on both nodes: CHECKDB on SQL02 starts at 10:30, and SQL02 may not carry all sessions alone during it (rule 5.3). |   |   |   |   |   |   |   |   |   |   |
| The other days end before the BK01 off-site copy at 13:00. |   |   |   |   |   |   |   |   |   |   |
| If one secondary is out of service (rule 3.4) |   |   |   |   |   |   |   |   |   |   |
| Out | Runs fulls | Days | First full | Latest finish | Minutes available | Minutes needed today | Expected finish today | Minutes needed in 6 months | Expected finish in 6 months | Minutes spare in 6 months |
| GSO-SQL02 | GSO-SQL03 | Sunday | 08:15 | 12:55 | 280 | 211.833 | 11:46 | 269.483 | 12:44 | 10.5167 |
| GSO-SQL02 | GSO-SQL03 | Mon to Fri | 08:15 | 12:55 | 280 | 207.417 | 11:42 | 265.067 | 12:40 | 14.9333 |
| GSO-SQL02 | GSO-SQL03 | Saturday | 07:30 | 12:55 | 325 | 207.417 | 10:57 | 265.067 | 11:55 | 59.9333 |
| GSO-SQL03 | GSO-SQL02 | Sun to Fri | 05:15 | 07:45 | 150 | 103.438 | 06:58 | 132.353 | 07:27 | 17.6469 |
| GSO-SQL03 | GSO-SQL02 | Saturday | 05:15 | 07:00 | 105 | 57.8178 | 06:12 | 86.7331 | 06:41 | 18.2669 |
| SQL02 out: SQL03 runs all Tier 1 first, then its own Tier 2. SQL02's Tier 3 waits. SQL03 out: SQL02 runs its normal list; Tier 2 waits. |   |   |   |   |   |   |   |   |   |   |
| Exception: if SQL01 is out while SQL02 is primary, Saturday still ends at 10:15 (CHECKDB on SQL02). All Tier 1 fits; part of Tier 2 moves to Sunday. |   |   |   |   |   |   |   |   |   |   |
| Both secondaries out: the primary takes over log backups at once and full backups after 15 minutes. At night it would then exceed 900 sessions; DBS-07 gives no rule for that. |   |   |   |   |   |   |   |   |   |   |
| Growth after six months |   |   |   |   |   |   |   |   |   |   |
| At the inventory growth rates the normal schedule fits until about November 2026, and the case with SQL02 out until about September 2026. |   |   |   |   |   |   |   |   |   |   |
| Review the schedule in September 2026, and again when HL\_Docs\_2027 opens in January. |   |   |   |   |   |   |   |   |   |   |

**Sheet: DBS-07 check**

| Check against DBS-07 Rev. 4 |   |   |   |
|---|---|---|---|
| Figures are taken from the other sheets. |   |   |   |
| Rule | Requires | How it is met | Met |
| 1 | No backup puts HangarLog in read-only mode | The old full backup job and its procedure are removed. The new ones never call SetServiceMode. | OK |
| 2 | Tier 1 and 2 daily, Tier 3 weekly | Full backups sheet: 14 daily and 9 weekly databases. | OK |
| 2 | Logs every 15, 30 and 60 minutes, also during fulls | Log backups sheet: separate jobs for each tier, independent of the full backups. | OK |
| 3.1 | Backups on the secondaries; primary only if both are out | Each job checks the current role. The group's backup preference changes from Primary to Secondary. | OK |
| 3.2 | No read-only sessions on a node during its fulls; never two at once | The primary takes one node at a time off the list. A node starts only when it is off; it returns only when its fulls are done. | OK |
| 3.3 | Sessions shared evenly at other times | Both secondaries have the same place in the routing list. | OK |
| 3.4 | One secondary out | Window fit and Session load sheets, lower tables. One Saturday exception for Tier 2 is noted there. | OK |
| 3.5 | One full backup at a time per node | One job per node, one database after another, with a lock. | OK |
| 4 | Sessions: 900 on SQL01/SQL02, 640 on SQL03 | Highest: SQL02 860, SQL03 590 | OK |
| 4 | Commit latency 10 ms | Tests: 7.9 ms with 4 files on SQL02, 2.9 ms with 2 files on SQL03. Set by the number of files, so it is taken to stay the same as databases grow. | OK |
| 4 | Redo delay 60 seconds | Tests: 6 s with 4 files on SQL02, 38 s with 2 files on SQL03 | OK |
| 4.2 | Highest hourly peak of the latest four weeks | Session data sheet: January 12 to February 8, weekdays and weekend days apart. | OK |
| 4.3 | 15 minutes to leave, 15 to return, inside hours the other node can carry | Window fit: first full is 15 minutes after the node leaves; every window hour is in the Session load sheet with the full peak on the other node. | OK |
| 4.4 | Windows hold today's sizes and six months of growth | Smallest spare time in six months: 18 minutes | OK |
| 5.1 | No fulls during the off-site copy or the clean-up | All fulls end by 12:55. The copy starts at 13:00, the Wednesday clean-up at 18:00. | OK |
| 5.2 | No fulls on a node during its CHECKDB or BI extract | SQL03 starts at 07:30 or later; the extract ends by 05:42. CHECKDB runs at 10:30 on Saturday (SQL02) and 14:00 on Sunday (SQL03). | OK |
| 5.3 | A node running CHECKDB never carries all sessions alone | SQL03 is back on the list by 10:30 on Saturday. SQL02 is back by 08:00 on Sunday. | OK |
| 6 | Script conventions | Schema bkp in DBAUtil; job names start with "HL Backup - "; owner sa; mail to DBA On Call; file names as in 6.3; both logs kept; can be run again. | OK |

**Sheet: Databases and settings**

| Databases and settings |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Shaded cells are inputs; all other sheets calculate from them. The SQL script holds its own copy of the sizes, speeds and windows. |   |   |   |   |   |   |   |   |   |
| Settings |   |   |   |   |   |   |   |   |   |
| Months of growth |   |   | 6 |   |   |   |   |   |   |
| Seconds between two full backups |   |   | 5 | 2.5 on average in the backup history |   |   |   |   |   |
| SQL01 or SQL02: files per full backup |   |   | 4 |   |   |   |   |   |   |
| SQL01 or SQL02: speed, GB per minute |   |   | 17.7 | Test of Dec 11, 2025: 745 GB in 42 min |   |   |   |   |   |
| SQL03: files per full backup |   |   | 2 |   |   |   |   |   |   |
| SQL03: speed, GB per minute |   |   | 12 | Test of Dec 17, 2025: 745 GB in 62 min |   |   |   |   |   |
| Rated sessions, SQL01 and SQL02 |   |   | 900 | DBS-07 section 4 |   |   |   |   |   |
| Rated sessions, SQL03 |   |   | 640 | DBS-07 section 4 |   |   |   |   |   |
| Databases |   |   |   |   |   |   |   |   |   |
| Database | Tier | Recovery | Size today (GB) | Growth (GB per month) | Size in 6 months (GB) | Log (GB per day) | Full backup | Usual node | Note |
| HL\_Core | 1 | FULL | 418 | 9 | 472 | 31 | Daily | GSO-SQL02 |   |
| HL\_Sign | 1 | FULL | 74 | 3 | 92 | 9 | Daily | GSO-SQL02 |   |
| HL\_Compliance | 1 | FULL | 186 | 5 | 216 | 7 | Daily | GSO-SQL02 |   |
| HL\_Parts | 1 | FULL | 238 | 4 | 262 | 8 | Daily | GSO-SQL02 |   |
| HL\_Identity | 1 | FULL | 12 | 0.3 | 13.8 | 1 | Daily | GSO-SQL02 |   |
| HL\_Docs\_2026 | 1 | FULL | 88 | 64 | 472 | 3 | Daily | GSO-SQL02 | Grows 64 GB a month |
| HL\_Docs\_2025 | 2 | FULL | 752 | 4 | 776 | 1 | Daily | GSO-SQL03 |   |
| HL\_Audit | 2 | FULL | 264 | 11 | 330 | 12 | Daily | GSO-SQL03 |   |
| HL\_Report | 2 | FULL | 196 | 6 | 232 | 5 | Daily | GSO-SQL03 |   |
| HL\_Messaging | 2 | FULL | 41 | 2 | 53 | 3 | Daily | GSO-SQL03 |   |
| HL\_T\_BlueRidge | 2 | FULL | 83 | 3 | 101 | 2 | Daily | GSO-SQL03 |   |
| HL\_T\_Sandhills | 2 | FULL | 58 | 2 | 70 | 2 | Daily | GSO-SQL03 |   |
| HL\_T\_Tidewater | 2 | FULL | 37 | 1 | 43 | 1 | Daily | GSO-SQL03 |   |
| HL\_T\_Catawba | 2 | FULL | 29 | 1 | 35 | 1 | Daily | GSO-SQL03 |   |
| HL\_Docs\_2024 | 3 | FULL | 806 | 0 | 806 | 0.1 | Sunday | GSO-SQL02 |   |
| HL\_Docs\_2023 | 3 | FULL | 745 | 0 | 745 | 0.1 | Monday | GSO-SQL02 |   |
| HL\_Docs\_2022 | 3 | FULL | 612 | 0 | 612 | 0.1 | Tuesday | GSO-SQL02 |   |
| HL\_Docs\_2021 | 3 | FULL | 498 | 0 | 498 | 0.1 | Wednesday | GSO-SQL02 |   |
| HL\_Docs\_2020 | 3 | FULL | 344 | 0 | 344 | 0.1 | Thursday | GSO-SQL02 |   |
| HL\_Docs\_PRE2020 | 3 | FULL | 411 | 0 | 411 | 0.1 | Thursday | GSO-SQL02 |   |
| HL\_Audit\_Arch | 3 | FULL | 286 | 0 | 286 | 0.1 | Friday | GSO-SQL02 |   |
| HL\_Legacy\_V3 | 3 | FULL | 127 | 0 | 127 | 0.1 | Wednesday | GSO-SQL02 |   |
| HL\_Training | 3 | SIMPLE | 52 | 0 | 52 |   | Sunday | GSO-SQL03 | SQL03 only; no log backups (SIMPLE) |
| HL\_Conv\_2018 |   | SIMPLE | 96 | 0 | 96 |   | None | GSO-SQL01 | Offline since 2021; no backups taken |
| Total backed up |   |   | 6357 |   | 7048.8 | 86.8 |   |   |   |
| December 2025 tests: why 4 files and 2 files |   |   |   |   |   |   |   |   |   |
| Node | Files | Minutes | Commit latency (ms) | Limit (ms) | Redo delay (s) | Limit (s) | Result |   |   |
| GSO-SQL02 | 1 | 105 | 3.1 | 10 | 2 | 60 | OK |   |   |
| GSO-SQL02 | 2 | 60 | 4.8 | 10 | 3 | 60 | OK |   |   |
| GSO-SQL02 | 4 | 42 | 7.9 | 10 | 6 | 60 | OK - used |   |   |
| GSO-SQL02 | 8 | 37 | 21.4 | 10 | 11 | 60 | OVER |   |   |
| GSO-SQL03 | 1 | 113 | 2.8 | 10 | 12 | 60 | OK |   |   |
| GSO-SQL03 | 2 | 62 | 2.9 | 10 | 38 | 60 | OK - used |   |   |
| GSO-SQL03 | 4 | 48 | 3 | 10 | 214 | 60 | OVER |   |   |
| GSO-SQL03 | 8 | 46 | 3.1 | 10 | 390 | 60 | OVER |   |   |

**Sheet: Session data**

| Read-only sessions: hourly peak, all nodes together |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the session log. All sessions were on GSO-SQL02. Blank: no data was logged on Sunday January 25, 14:00 to 15:59. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hour | Weekday peak | Weekend peak | 2026-01-12 | 2026-01-13 | 2026-01-14 | 2026-01-15 | 2026-01-16 | 2026-01-17 | 2026-01-18 | 2026-01-19 | 2026-01-20 | 2026-01-21 | 2026-01-22 | 2026-01-23 | 2026-01-24 |
| 00:00 | 1137 | 1025 | 1117 | 1135 | 1129 | 1075 | 1109 | 1000 | 1019 | 1079 | 1117 | 1110 | 1099 | 1112 | 966 |
| 01:00 | 1179 | 1056 | 1108 | 1137 | 1153 | 1123 | 1110 | 990 | 1044 | 1099 | 1131 | 1179 | 1156 | 1143 | 996 |
| 02:00 | 1096 | 986 | 1041 | 1057 | 1096 | 1026 | 1085 | 950 | 964 | 1070 | 1054 | 1063 | 1062 | 1057 | 934 |
| 03:00 | 960 | 845 | 926 | 946 | 939 | 924 | 960 | 795 | 831 | 946 | 925 | 936 | 956 | 936 | 821 |
| 04:00 | 790 | 722 | 770 | 762 | 779 | 755 | 768 | 692 | 722 | 748 | 772 | 766 | 767 | 768 | 687 |
| 05:00 | 575 | 516 | 561 | 553 | 550 | 553 | 562 | 496 | 499 | 555 | 568 | 560 | 555 | 542 | 494 |
| 06:00 | 493 | 429 | 461 | 488 | 488 | 474 | 478 | 414 | 429 | 473 | 485 | 493 | 472 | 479 | 421 |
| 07:00 | 589 | 441 | 587 | 566 | 565 | 562 | 574 | 409 | 434 | 574 | 570 | 580 | 580 | 566 | 417 |
| 08:00 | 745 | 480 | 697 | 726 | 714 | 708 | 714 | 454 | 464 | 692 | 714 | 733 | 745 | 712 | 469 |
| 09:00 | 822 | 518 | 781 | 810 | 797 | 779 | 775 | 485 | 511 | 805 | 807 | 822 | 806 | 803 | 498 |
| 10:00 | 860 | 537 | 842 | 819 | 848 | 827 | 821 | 517 | 521 | 825 | 817 | 843 | 854 | 823 | 509 |
| 11:00 | 827 | 532 | 793 | 793 | 812 | 785 | 794 | 511 | 508 | 790 | 787 | 810 | 821 | 811 | 508 |
| 12:00 | 749 | 512 | 749 | 741 | 724 | 734 | 713 | 483 | 512 | 736 | 749 | 736 | 729 | 738 | 493 |
| 13:00 | 811 | 513 | 761 | 772 | 772 | 781 | 797 | 502 | 513 | 785 | 797 | 805 | 803 | 771 | 508 |
| 14:00 | 846 | 533 | 827 | 834 | 800 | 813 | 792 | 508 | 513 | 800 | 838 | 818 | 831 | 828 | 499 |
| 15:00 | 785 | 512 | 769 | 746 | 760 | 759 | 752 | 495 | 493 | 741 | 750 | 760 | 785 | 753 | 502 |
| 16:00 | 706 | 482 | 673 | 701 | 706 | 683 | 667 | 447 | 482 | 663 | 690 | 688 | 691 | 676 | 452 |
| 17:00 | 573 | 445 | 539 | 559 | 550 | 536 | 556 | 416 | 438 | 553 | 544 | 560 | 569 | 534 | 424 |
| 18:00 | 489 | 433 | 475 | 474 | 487 | 460 | 477 | 429 | 426 | 473 | 475 | 489 | 468 | 459 | 431 |
| 19:00 | 605 | 534 | 585 | 589 | 589 | 563 | 567 | 495 | 517 | 584 | 563 | 578 | 589 | 570 | 496 |
| 20:00 | 810 | 706 | 794 | 769 | 802 | 765 | 760 | 655 | 706 | 766 | 779 | 778 | 783 | 781 | 681 |
| 21:00 | 951 | 829 | 934 | 896 | 925 | 925 | 939 | 782 | 829 | 932 | 913 | 951 | 939 | 911 | 797 |
| 22:00 | 1071 | 942 | 1015 | 1044 | 1020 | 1003 | 1036 | 914 | 942 | 1000 | 1017 | 1036 | 1053 | 1043 | 900 |
| 23:00 | 1113 | 1006 | 1081 | 1080 | 1071 | 1044 | 1104 | 972 | 1006 | 1092 | 1079 | 1105 | 1083 | 1045 | 938 |

… (more columns in the original file)
