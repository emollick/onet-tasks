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
            SET @stamp = CONVERT(char(8), @t0, 112) + '_' + REPLACE(CONVERT(char(8), @t0, 108), ':', '');
            SET @dir   = N'\\GSO-BK01\sqlbackup\' + CASE WHEN @inGroup = 1 THEN N'HLAG01' ELSE @@SERVERNAME END
                       + N'\' + @db + N'\FULL';
            SET @sql = N'BACKUP DATABASE ' + QUOTENAME(@db) + N' TO ';
            SET @i = 1;
            WHILE @i <= @files
            BEGIN
                SET @sql += CASE WHEN @i > 1 THEN N', ' ELSE N'' END
                          + N'DISK = N''' + @dir + N'\' + @db + N'_FULL_' + @stamp + N'_' + @@SERVERNAME
                          + N'_' + CAST(@i AS nvarchar(2)) + N'of' + CAST(@files AS nvarchar(2)) + N'.bak''';
                SET @i += 1;
            END;
            SET @sql += N' WITH ' + CASE WHEN @inGroup = 1 THEN N'COPY_ONLY, ' ELSE N'' END
                      + N'COMPRESSION, CHECKSUM, INIT, STATS = 10;';

            INSERT bkp.BackupLog (NodeName, DatabaseName, Kind, StartedAt, Files)
            VALUES (@@SERVERNAME, @db, 'FULL', @t0, @files);
            SET @id = SCOPE_IDENTITY();

            BEGIN TRY
                EXEC master.dbo.xp_create_subdir @dir;
                EXEC sys.sp_executesql @sql;
                SET @size = (SELECT TOP (1) backup_size / 1073741824.0 FROM msdb.dbo.backupset
                             WHERE database_name = @db AND type = 'D' ORDER BY backup_set_id DESC);
                UPDATE bkp.BackupLog SET FinishedAt = SYSDATETIME(), Result = 'OK', SizeGB = @size,
                       Detail = CASE WHEN @left > 0
                                     THEN N'WARNING: ' + CAST(@left AS nvarchar(10))
                                          + N' session(s) still in HL_Core on this node when the window started' END
                WHERE BackupLogID = @id;
                UPDATE @due SET Finished = 1 WHERE DatabaseName = @db;
            END TRY
            BEGIN CATCH
                SET @err = LEFT(ERROR_MESSAGE(), 1000) + N' (cause: SQL Server error log on ' + @@SERVERNAME + N')';
                UPDATE bkp.BackupLog SET FinishedAt = SYSDATETIME(), Result = 'FAILED', Detail = @err
                WHERE BackupLogID = @id;
                UPDATE @due SET Attempts += 1 WHERE DatabaseName = @db;
                SET @problems = LEFT(@problems + N' FAILED ' + @db + N'.', 2000);
            END CATCH;
        END;

        IF @WhatIf = 1
        BEGIN
            SELECT Node = @@SERVERNAME, WindowNo = @windowNo, Files = @files, p.Seq, p.DatabaseName,
                   Why = CHOOSE(p.Grp, N'Tier 1', N'Tier 1 not done today', N'Tier 2', N'Tier 3, today', N'Tier 3, missed'),
                   p.StartsAt, p.ExpectedFinish
            FROM @plan AS p ORDER BY p.Seq;
            SELECT NotPlanned = DatabaseName, EstMinutes = EstSec / 60.0 FROM @due WHERE Finished = 0;
            RETURN;
        END;

        IF @roleChanged = 0
        BEGIN
            -- Due, not failed, but no room left in the window
            INSERT bkp.BackupLog (NodeName, DatabaseName, Kind, StartedAt, FinishedAt, Result, Detail)
            SELECT @@SERVERNAME, DatabaseName, 'FULL', SYSDATETIME(), SYSDATETIME(), 'SKIPPED',
                   N'Would not have finished in the window'
            FROM @due WHERE Finished = 0 AND Attempts < 2;
            SELECT @problems = LEFT(@problems + N' NOT RUN ' + DatabaseName + N'.', 2000)
            FROM @due WHERE Finished = 0 AND Attempts < 2;
            -- Tells the primary that this node can take sessions again
            UPDATE bkp.LocalState SET DoneDate = @today, DoneWindow = @windowNo;
        END;
        UPDATE bkp.LocalState SET RunSessionID = NULL, RunLoginTime = NULL;
        EXEC sys.sp_releaseapplock @Resource = N'HL Backup - Full', @LockOwner = N'Session';
    END TRY
    BEGIN CATCH
        IF @WhatIf = 0
        BEGIN
            UPDATE bkp.LocalState SET RunSessionID = NULL, RunLoginTime = NULL;
            IF APPLOCK_MODE(N'public', N'HL Backup - Full', N'Session') <> N'NoLock'
                EXEC sys.sp_releaseapplock @Resource = N'HL Backup - Full', @LockOwner = N'Session';
        END;
        THROW;
    END CATCH;

    IF @problems <> N''
    BEGIN
        SET @problems = LEFT(N'Full backups on ' + @@SERVERNAME + N':' + @problems + N' See DBAUtil.bkp.BackupLog.', 2000);
        THROW 51002, @problems, 1;
    END;
END;
GO

/* =====================================================================
   7. Log backups. One node takes them at any moment: the preferred backup
      replica (section 10). They also run during full backups. A database
      added to the group but not yet to section 3d is treated as Tier 1.
   ===================================================================== */
CREATE OR ALTER PROCEDURE bkp.usp_Log
    @Tier tinyint
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @db sysname, @dir nvarchar(400), @file nvarchar(800), @stamp char(15), @t0 datetime2(0),
            @id bigint, @problems nvarchar(2000) = N'';

    DECLARE c CURSOR LOCAL STATIC FOR
        SELECT s.name
        FROM sys.databases AS s
        LEFT JOIN bkp.DatabasePlan AS d ON d.DatabaseName = s.name
        WHERE s.replica_id IS NOT NULL
          AND s.state = 0
          AND s.recovery_model_desc = N'FULL'
          AND ISNULL(d.Tier, 1) = @Tier
          AND sys.fn_hadr_backup_is_preferred_replica(s.name) = 1
        ORDER BY ISNULL(d.RunOrder, 999), s.name;
    OPEN c;
    FETCH NEXT FROM c INTO @db;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SET @t0    = SYSDATETIME();
        SET @stamp = CONVERT(char(8), @t0, 112) + '_' + REPLACE(CONVERT(char(8), @t0, 108), ':', '');
        SET @dir   = N'\\GSO-BK01\sqlbackup\HLAG01\' + @db + N'\LOG';
        SET @file  = @dir + N'\' + @db + N'_LOG_' + @stamp + N'_' + @@SERVERNAME + N'_1of1.trn';
        INSERT bkp.BackupLog (NodeName, DatabaseName, Kind, StartedAt, Files)
        VALUES (@@SERVERNAME, @db, 'LOG', @t0, 1);
        SET @id = SCOPE_IDENTITY();
        BEGIN TRY
            EXEC master.dbo.xp_create_subdir @dir;
            BACKUP LOG @db TO DISK = @file WITH COMPRESSION, CHECKSUM, INIT;
            UPDATE bkp.BackupLog SET FinishedAt = SYSDATETIME(), Result = 'OK' WHERE BackupLogID = @id;
        END TRY
        BEGIN CATCH
            UPDATE bkp.BackupLog SET FinishedAt = SYSDATETIME(), Result = 'FAILED',
                   Detail = LEFT(ERROR_MESSAGE(), 1000) + N' (cause: SQL Server error log on ' + @@SERVERNAME + N')'
            WHERE BackupLogID = @id;
            SET @problems = LEFT(@problems + N' ' + @db, 1500);
        END CATCH;
        FETCH NEXT FROM c INTO @db;
    END;
    CLOSE c; DEALLOCATE c;

    IF @problems <> N''
    BEGIN
        SET @problems = N'Log backup failed on ' + @@SERVERNAME + N':' + @problems + N'. See DBAUtil.bkp.BackupLog.';
        THROW 51003, @problems, 1;
    END;
END;
GO

/* =====================================================================
   8. Daily check on the primary: fails, and so sends mail, if a backup
      that was due is missing or a database is not in the plan.
   ===================================================================== */
CREATE OR ALTER PROCEDURE bkp.usp_Check
AS
BEGIN
    SET NOCOUNT ON;

    DELETE bkp.BackupLog  WHERE StartedAt < DATEADD(DAY, -400, SYSDATETIME());
    DELETE bkp.RoutingLog WHERE StartedAt < DATEADD(DAY, -400, SYSDATETIME());

    IF bkp.fn_LocalRole() <> 1 RETURN;

    DECLARE @now datetime2(0) = SYSDATETIME(), @problems nvarchar(2000) = N'';
    DECLARE @today date = CAST(@now AS date), @installed date = (SELECT InstalledOn FROM bkp.LocalState);
    DECLARE @day int = DATEDIFF(DAY, '19000107', @today) % 7;
    DECLARE @since datetime2(0) = DATEADD(DAY, -8, CAST(@today AS datetime2(0))), @node sysname, @sql nvarchar(max);

    CREATE TABLE #ok (DatabaseName sysname COLLATE DATABASE_DEFAULT NOT NULL,
                      Kind varchar(4) COLLATE DATABASE_DEFAULT NOT NULL, LastStart datetime2(0) NOT NULL);
    DECLARE p CURSOR LOCAL STATIC FOR SELECT NodeName FROM bkp.Node;
    OPEN p;
    FETCH NEXT FROM p INTO @node;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SET @sql = N'INSERT #ok (DatabaseName, Kind, LastStart) SELECT DatabaseName, Kind, MAX(StartedAt) FROM '
                 + CASE WHEN @node = @@SERVERNAME THEN N'' ELSE QUOTENAME(@node) + N'.' END
                 + N'DBAUtil.bkp.BackupLog WHERE Result = ''OK'' AND StartedAt >= @since GROUP BY DatabaseName, Kind;';
        BEGIN TRY
            EXEC sys.sp_executesql @sql, N'@since datetime2(0)', @since = @since;
        END TRY
        BEGIN CATCH
            SET @problems += N' Backup log of ' + @node + N' could not be read.';
        END CATCH;
        FETCH NEXT FROM p INTO @node;
    END;
    CLOSE p; DEALLOCATE p;

    SELECT @problems = LEFT(@problems + N' No full since ' + CONVERT(nvarchar(10), sd.SchedDate, 120) + N': '
                            + d.DatabaseName + N'.', 1900)
    FROM bkp.DatabasePlan AS d
    CROSS APPLY (SELECT SchedDate = CASE WHEN d.FullDay IS NULL THEN @today
                                         ELSE DATEADD(DAY, -((@day - d.FullDay + 7) % 7), @today) END) AS sd
    WHERE (d.FullDay IS NULL OR sd.SchedDate > @installed)
      AND NOT EXISTS (SELECT 1 FROM #ok AS k WHERE k.DatabaseName = d.DatabaseName AND k.Kind = 'FULL'
                        AND k.LastStart >= CAST(sd.SchedDate AS datetime2(0)));

    SELECT @problems = LEFT(@problems + N' Log backup late: ' + s.name + N'.', 1900)
    FROM sys.databases AS s
    LEFT JOIN bkp.DatabasePlan AS d ON d.DatabaseName = s.name
    WHERE s.replica_id IS NOT NULL AND s.recovery_model_desc = N'FULL'
      AND NOT EXISTS (SELECT 1 FROM #ok AS k WHERE k.DatabaseName = s.name AND k.Kind = 'LOG'
                        AND k.LastStart >= DATEADD(MINUTE, -5 - 2 * CASE ISNULL(d.Tier, 1) WHEN 1 THEN 15 WHEN 2 THEN 30 ELSE 60 END, @now));

    SELECT @problems = LEFT(@problems + N' Not in bkp.DatabasePlan, so no full backups: ' + s.name + N'.', 1900)
    FROM sys.databases AS s
    WHERE s.replica_id IS NOT NULL
      AND NOT EXISTS (SELECT 1 FROM bkp.DatabasePlan AS d WHERE d.DatabaseName = s.name);

    IF @problems <> N''
    BEGIN
        SET @problems = N'HangarLog backup check:' + @problems;
        THROW 51004, @problems, 1;
    END;
END;
GO

/* =====================================================================
   9. Agent jobs. Existing ones are updated in place, not recreated, so a
      re-run does not stop a running backup or enable a disabled job.
   ===================================================================== */
CREATE OR ALTER PROCEDURE bkp.usp_SetJob
    @Job sysname, @Command nvarchar(400), @About nvarchar(400),
    @SubdayType int,           -- 4 = every @Interval minutes, 1 = once a day
    @Interval int,
    @StartTime int             -- hhmmss
AS
BEGIN
    SET NOCOUNT ON;
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobs WHERE name = @Job)
        EXEC msdb.dbo.sp_add_job @job_name = @Job, @enabled = 1, @description = @About,
             @owner_login_name = N'sa', @notify_level_email = 2, @notify_email_operator_name = N'DBA On Call';
    ELSE
        EXEC msdb.dbo.sp_update_job @job_name = @Job, @description = @About,
             @owner_login_name = N'sa', @notify_level_email = 2, @notify_email_operator_name = N'DBA On Call';

    DECLARE @jobid uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Job);

    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobsteps WHERE job_id = @jobid AND step_id = 1)
        EXEC msdb.dbo.sp_add_jobstep @job_id = @jobid, @step_name = N'Run', @subsystem = N'TSQL',
             @database_name = N'DBAUtil', @command = @Command;
    ELSE
        EXEC msdb.dbo.sp_update_jobstep @job_id = @jobid, @step_id = 1, @database_name = N'DBAUtil', @command = @Command;

    DECLARE @sched int = (SELECT MIN(schedule_id) FROM msdb.dbo.sysjobschedules WHERE job_id = @jobid);
    IF @sched IS NULL
        EXEC msdb.dbo.sp_add_jobschedule @job_id = @jobid, @name = @Job, @enabled = 1, @freq_type = 4, @freq_interval = 1,
             @freq_subday_type = @SubdayType, @freq_subday_interval = @Interval, @active_start_time = @StartTime;
    ELSE
        EXEC msdb.dbo.sp_update_schedule @schedule_id = @sched, @freq_type = 4, @freq_interval = 1,
             @freq_subday_type = @SubdayType, @freq_subday_interval = @Interval, @active_start_time = @StartTime;

    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobservers WHERE job_id = @jobid)
        EXEC msdb.dbo.sp_add_jobserver @job_id = @jobid, @server_name = N'(local)';
END;
GO
EXEC bkp.usp_SetJob N'HL Backup - Read Routing', N'EXEC bkp.usp_Route;',
     N'DBS-07 section 3. Sets the read-only routing lists; acts on the primary.', 4, 1, 0;
EXEC bkp.usp_SetJob N'HL Backup - Full', N'EXEC bkp.usp_Full;',
     N'DBS-07 section 3. Full backups; acts on a secondary inside its window.', 4, 5, 0;
EXEC bkp.usp_SetJob N'HL Backup - Log Tier 1', N'EXEC bkp.usp_Log @Tier = 1;',
     N'DBS-07 section 2. Every 15 minutes: :00 :15 :30 :45', 4, 15, 0;
EXEC bkp.usp_SetJob N'HL Backup - Log Tier 2', N'EXEC bkp.usp_Log @Tier = 2;',
     N'DBS-07 section 2. Every 30 minutes: :05 :35', 4, 30, 500;
EXEC bkp.usp_SetJob N'HL Backup - Log Tier 3', N'EXEC bkp.usp_Log @Tier = 3;',
     N'DBS-07 section 2. Every 60 minutes: :10', 4, 60, 1000;
EXEC bkp.usp_SetJob N'HL Backup - Daily Check', N'EXEC bkp.usp_Check;',
     N'Mails DBA On Call if a backup is missing; acts on the primary.', 1, 0, 133000;
GO
IF (SELECT COUNT(*) FROM msdb.dbo.sysjobs AS j
    JOIN msdb.dbo.sysjobservers AS s ON s.job_id = j.job_id
    JOIN msdb.dbo.sysjobschedules AS c ON c.job_id = j.job_id
    WHERE j.name LIKE N'HL Backup - %') < 6
BEGIN
    RAISERROR (N'STOPPED. The new jobs were not all created. The old jobs have been left in place.', 16, 1);
    SET NOEXEC ON;
END;
GO

/* =====================================================================
   10. Availability group. Only the primary can change it, for all nodes.
   ===================================================================== */
USE master;
GO
IF DBAUtil.bkp.fn_LocalRole() = 1
BEGIN
    DECLARE @sql nvarchar(max) = N'';

    IF EXISTS (SELECT 1 FROM sys.availability_groups WHERE name = N'HLAG01' AND automated_backup_preference_desc <> N'SECONDARY')
        SET @sql = N'ALTER AVAILABILITY GROUP [HLAG01] SET (AUTOMATED_BACKUP_PREFERENCE = SECONDARY);';

    -- The SQL01/SQL02 pair is synchronous, so its secondary always has the newest log
    SELECT @sql += N' ALTER AVAILABILITY GROUP [HLAG01] MODIFY REPLICA ON N''' + r.replica_server_name
                 + N''' WITH (BACKUP_PRIORITY = ' + CASE n.WindowRank WHEN 1 THEN N'60' ELSE N'40' END + N');'
    FROM sys.availability_replicas AS r
    JOIN sys.availability_groups AS g ON g.group_id = r.group_id AND g.name = N'HLAG01'
    JOIN DBAUtil.bkp.Node AS n ON n.NodeName = r.replica_server_name
    WHERE r.backup_priority <> CASE n.WindowRank WHEN 1 THEN 60 ELSE 40 END;

    IF @sql <> N'' EXEC sys.sp_executesql @sql;

    EXEC DBAUtil.bkp.usp_Route;      -- sets all routing lists for this moment
END;
GO
IF DBAUtil.bkp.fn_LocalRole() = 1
   AND (   NOT EXISTS (SELECT 1 FROM sys.availability_groups
                       WHERE name = N'HLAG01' AND automated_backup_preference_desc = N'SECONDARY')
        OR NOT EXISTS (SELECT 1 FROM DBAUtil.bkp.RoutingNow WHERE ForReplica = @@SERVERNAME AND Target = @@SERVERNAME))
BEGIN
    RAISERROR (N'STOPPED. The availability group was not fully changed; see the message above. The old jobs have been left in place.', 16, 1);
    SET NOEXEC ON;
END;
GO

/* =====================================================================
   11. Retire the old jobs and the two procedures they ran. Their job
       history and the tables dbo.JobLog and dbo.Tier3List are kept.
   ===================================================================== */
DECLARE @job sysname;
DECLARE o CURSOR LOCAL STATIC FOR
    SELECT name FROM msdb.dbo.sysjobs
    WHERE name IN (N'HL Nightly Full Backup', N'HL Log Backup 15 Min', N'HL Training Weekly Full');
OPEN o;
FETCH NEXT FROM o INTO @job;
WHILE @@FETCH_STATUS = 0
BEGIN
    EXEC msdb.dbo.sp_delete_job @job_name = @job, @delete_history = 0;
    PRINT N'Removed job ' + @job;
    FETCH NEXT FROM o INTO @job;
END;
CLOSE o; DEALLOCATE o;
GO
USE DBAUtil;
GO
DROP PROCEDURE IF EXISTS dbo.usp_NightlyFull;      -- this one put HangarLog in read-only mode
DROP PROCEDURE IF EXISTS dbo.usp_LogBackup15;
GO

/* =====================================================================
   12. Result
   ===================================================================== */
SELECT Node = NodeName, RoleNow = CASE WindowNo WHEN 0 THEN N'Primary' ELSE N'Secondary, window ' + CAST(WindowNo AS nvarchar(2)) END,
       FullFiles, FullRateGBMin
FROM bkp.NodeRole ORDER BY NodeName;
SELECT ForReplica, Priority, Target FROM bkp.RoutingNow ORDER BY ForReplica, Priority, Target;
SELECT Job = name, Enabled = enabled FROM msdb.dbo.sysjobs WHERE name LIKE N'HL %' ORDER BY name;
PRINT N'Finished on ' + @@SERVERNAME + N'.';
GO
SET NOEXEC OFF;
GO

/* =====================================================================
   TO GO BACK TO THE OLD JOBS (not run by this script)
   1. On each node:
        DECLARE @s nvarchar(max) = N'';
        SELECT @s += N'EXEC msdb.dbo.sp_delete_job @job_name = N''' + name + N''';'
        FROM msdb.dbo.sysjobs WHERE name LIKE N'HL Backup - %';
        EXEC (@s);
   2. On the primary:
        ALTER AVAILABILITY GROUP [HLAG01] SET (AUTOMATED_BACKUP_PREFERENCE = PRIMARY);
        and set the routing lists back from HLAG01_availability_group.sql.
   3. On each node: run current_backup_jobs.sql.
   The log chain is not broken by going back.
   ===================================================================== */
