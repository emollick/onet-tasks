/* ============================================================================
   backup_jobs_new.sql          SQL Server 2022, RKF-SQL01 / RKF-SQL02 / BEL-SQL03

   Run the WHOLE script, unchanged, on ALL THREE servers (sysadmin). It is the
   same everywhere: each server works out for itself what it has to do, from the
   roles and reachability it sees at that moment.

   NOT YET RUN ON A SQL SERVER. It was written without one to hand. Test it
   first; the steps are on the "Cutover and tests" sheet of the workbook.

   It installs switched off:
     - setting Enabled = 0 (report only: nothing is backed up)
     - all new Agent jobs (names start with BK2-) are disabled
     - the old jobs (BKP-*) are not touched
   Section 8 has the go-live and the way back, commented out.

   THE RULES IN ONE PLACE
   1. Full backups are COPY_ONLY and never run on the server that is primary for
      AG_SIGNAL (the one carrying the operator boards), whichever server that is.
   2. Rockford set:   the Rockford server that does not carry the boards,
                      to \\rkf-repo1. Normally RKF-SQL02.
      Belvidere set:  BEL-SQL03, to \\bel-repo1.
   3. If a site has no server able to do its set for 15 minutes, the other
      site's server writes it across the WAN ("cover"). Class C is left out of
      cover: those files are too big for the circuit and can wait.
   4. Log backups run on the primary of each database, wherever that is. A
      secondary can be behind, and that would use up the 5 minute allowance.
   5. No differentials. SQL Server 2022 allows them only on the primary, and a
      COPY_ONLY full cannot be their base.
   6. A brake watches log write time (Rockford) or lag (Belvidere) while a full
      is running and stops the backup if it starts to hurt.

   FOLDERS under \\<repo>\sqlbak
     _full\<database>\   written separately at each site; NOT to be copied
     _log\<database>\    copied to the other site by the repository copy job
     _sys\<server>\      copied to the other site by the repository copy job

   SECTIONS
     1 tables   2 settings and schedule   3 views, functions   4 procedures
     5 linked servers   6 Agent jobs   7 checks to run by hand   8 go-live, way back
   ============================================================================ */
SET NOCOUNT ON;
SET QUOTED_IDENTIFIER ON;
SET ANSI_NULLS ON;
GO
DECLARE @here sysname = UPPER(@@SERVERNAME);
IF @here NOT IN (N'RKF-SQL01', N'RKF-SQL02', N'BEL-SQL03')
BEGIN
    RAISERROR('Wrong server: %s. Stopping here.', 16, 1, @here);
    SET NOEXEC ON;      -- nothing below is executed on an unexpected server
END;
GO
USE DBAdmin;
GO
IF SCHEMA_ID(N'bkp') IS NULL EXEC (N'CREATE SCHEMA bkp AUTHORIZATION dbo;');
GO

/* ============================================================================
   1. TABLES   (DBAdmin is local to each server and not in an availability group)
   ============================================================================ */
IF OBJECT_ID(N'bkp.Setting') IS NULL
CREATE TABLE bkp.Setting
(
    Name  varchar(40)    NOT NULL CONSTRAINT PK_Setting PRIMARY KEY,
    Value nvarchar(200)  NOT NULL,
    Note  nvarchar(300)  NULL
);

IF OBJECT_ID(N'bkp.Site') IS NULL
CREATE TABLE bkp.Site
(
    Site     char(3)       NOT NULL CONSTRAINT PK_Site PRIMARY KEY,
    RepoRoot nvarchar(200) NOT NULL
);

IF OBJECT_ID(N'bkp.Server') IS NULL
CREATE TABLE bkp.Server
(
    ServerName     sysname NOT NULL CONSTRAINT PK_Server PRIMARY KEY,
    Site           char(3) NOT NULL CONSTRAINT FK_Server_Site REFERENCES bkp.Site(Site),
    Preference     tinyint NOT NULL,   -- lowest wins when two servers at a site could both do it
    LinkName       sysname NOT NULL,   -- linked server created in section 5
    CoverStripeCut tinyint NOT NULL    -- stripes to give up on own fulls while covering the other site
);

-- when a server may run full backups, and how fast
IF OBJECT_ID(N'bkp.ServerWindow') IS NULL
CREATE TABLE bkp.ServerWindow
(
    WindowId   int IDENTITY(1,1) NOT NULL CONSTRAINT PK_ServerWindow PRIMARY KEY,
    ServerName sysname  NOT NULL CONSTRAINT FK_ServerWindow_Server REFERENCES bkp.Server(ServerName),
    DowMask    tinyint  NOT NULL,      -- Mon 1, Tue 2, Wed 4, Thu 8, Fri 16, Sat 32, Sun 64
    StartMin   smallint NOT NULL,      -- minutes after midnight, local
    EndMin     smallint NOT NULL,      -- 1440 = midnight. A backup must be expected to END by then
    Stripes    tinyint  NOT NULL,
    CONSTRAINT CK_ServerWindow CHECK (StartMin < EndMin AND EndMin <= 1440)
);

-- read speed by server and stripes: Griffin trials; RKF-SQL01 worked out from its 4 and 8 stripe runs
IF OBJECT_ID(N'bkp.ServerRate') IS NULL
CREATE TABLE bkp.ServerRate
(
    ServerName sysname NOT NULL CONSTRAINT FK_ServerRate_Server REFERENCES bkp.Server(ServerName),
    Stripes    tinyint NOT NULL,
    MBps       int     NOT NULL,
    CONSTRAINT PK_ServerRate PRIMARY KEY (ServerName, Stripes)
);

IF OBJECT_ID(N'bkp.DatabasePlan') IS NULL
CREATE TABLE bkp.DatabasePlan
(
    DatabaseName  sysname  NOT NULL CONSTRAINT PK_DatabasePlan PRIMARY KEY,
    Class         char(1)  NOT NULL,   -- DBSTD-014 section 3
    Priority      tinyint  NOT NULL,   -- order of work, 1 first
    LogEveryMin   smallint NOT NULL,   -- which log job takes it
    RpoMin        smallint NOT NULL,   -- from the standard; used by the check job
    UsedGB        int      NOT NULL,   -- starting estimate; later the size of the last full is used
    CoverOverWan  bit      NOT NULL,   -- may be sent over the WAN when the other site has no server for it
    FullLateHours int      NOT NULL    -- check job complains when the newest full is older than this
);

-- when each full is due, per site
IF OBJECT_ID(N'bkp.FullSchedule') IS NULL
CREATE TABLE bkp.FullSchedule
(
    ScheduleId   int IDENTITY(1,1) NOT NULL CONSTRAINT PK_FullSchedule PRIMARY KEY,
    Site         char(3)  NOT NULL CONSTRAINT FK_FullSchedule_Site REFERENCES bkp.Site(Site),
    DatabaseName sysname  NOT NULL CONSTRAINT FK_FullSchedule_Db REFERENCES bkp.DatabasePlan(DatabaseName),
    DowMask      tinyint  NOT NULL,
    StartMin     smallint NOT NULL,
    MonthRule    varchar(5) NOT NULL CONSTRAINT DF_FullSchedule_Rule DEFAULT ('ANY')
                 CONSTRAINT CK_FullSchedule_Rule CHECK (MonthRule IN ('ANY', 'NOT1', 'DAY1', 'DAY2')),
    AnchorDate   date     NULL,        -- with IntervalDays: every n days counted from this date
    IntervalDays smallint NULL,
    OnlyDate     date     NULL,        -- one-off
    Active       bit      NOT NULL CONSTRAINT DF_FullSchedule_Active DEFAULT (1)
);

-- times in the month when a site's fulls must not run
IF OBJECT_ID(N'bkp.Blackout') IS NULL
CREATE TABLE bkp.Blackout
(
    BlackoutId  int IDENTITY(1,1) NOT NULL CONSTRAINT PK_Blackout PRIMARY KEY,
    Site        char(3)       NOT NULL CONSTRAINT FK_Blackout_Site REFERENCES bkp.Site(Site),
    DayOfMonth  tinyint       NOT NULL,
    StartMin    smallint      NOT NULL,
    DurationMin smallint      NOT NULL,
    Reason      nvarchar(200) NOT NULL
);

-- Agent jobs that must finish before a site's full may start (checked on every reachable server)
IF OBJECT_ID(N'bkp.BlockingJob') IS NULL
CREATE TABLE bkp.BlockingJob
(
    Site    char(3) NOT NULL CONSTRAINT FK_BlockingJob_Site REFERENCES bkp.Site(Site),
    JobName sysname NOT NULL,
    CONSTRAINT PK_BlockingJob PRIMARY KEY (Site, JobName)
);

-- what this server last knew about every server, itself included
IF OBJECT_ID(N'bkp.PeerState') IS NULL
CREATE TABLE bkp.PeerState
(
    ServerName       sysname      NOT NULL CONSTRAINT PK_PeerState PRIMARY KEY,
    Reachable        bit          NOT NULL,
    SignalRole       tinyint      NULL,   -- 1 primary, 2 secondary, 0 resolving
    BizRole          tinyint      NULL,
    BlockingJob      sysname      NULL,
    CheckedUtc       datetime2(0) NOT NULL,
    LastReachableUtc datetime2(0) NULL
);

-- since when a site has had nobody able to run its fulls
IF OBJECT_ID(N'bkp.SiteWatch') IS NULL
CREATE TABLE bkp.SiteWatch
(
    Site             char(3)      NOT NULL CONSTRAINT PK_SiteWatch PRIMARY KEY,
    NoRunnerSinceUtc datetime2(0) NULL
);

-- every backup taken by these jobs. Each server also keeps a copy of its peers' rows,
-- so that it still knows what was done when a peer disappears.
IF OBJECT_ID(N'bkp.BackupRun') IS NULL
BEGIN
    CREATE TABLE bkp.BackupRun
    (
        RunKey       uniqueidentifier NOT NULL CONSTRAINT PK_BackupRun PRIMARY KEY NONCLUSTERED,
        ServerName   sysname        NOT NULL,
        SetSite      char(3)        NULL,      -- fulls: the site this full belongs to
        DatabaseName sysname        NOT NULL,
        BackupType   char(4)        NOT NULL,  -- FULL, LOG, SYS
        Stripes      tinyint        NOT NULL,
        IsCover      bit            NOT NULL,
        StartUtc     datetime2(0)   NOT NULL,
        FinishUtc    datetime2(0)   NULL,
        Status       varchar(10)    NOT NULL,  -- RUNNING, SUCCESS, FAILED, BRAKED
        SessionId    smallint       NULL,
        SizeMB       decimal(18,1)  NULL,
        CompressedMB decimal(18,1)  NULL,
        FirstFile    nvarchar(400)  NULL,
        ErrorMessage nvarchar(2000) NULL
    );
    CREATE CLUSTERED INDEX CX_BackupRun ON bkp.BackupRun (StartUtc);
    CREATE INDEX IX_BackupRun_Find ON bkp.BackupRun (DatabaseName, BackupType, Status, StartUtc) INCLUDE (SetSite, ServerName, FinishUtc);
END;
GO

/* ============================================================================
   2. SETTINGS AND SCHEDULE
   Changing the plan means changing these rows, on all three servers.
   Re-running the script puts them back to what is written here. "Enabled" and
   "AlertOperator" keep their current value.
   ============================================================================ */
DELETE FROM bkp.FullSchedule;
DELETE FROM bkp.ServerWindow;
DELETE FROM bkp.ServerRate;
DELETE FROM bkp.Blackout;
DELETE FROM bkp.BlockingJob;
DELETE FROM bkp.DatabasePlan;
DELETE FROM bkp.Server;
DELETE FROM bkp.Site;
DELETE FROM bkp.Setting WHERE Name NOT IN ('Enabled', 'AlertOperator', 'BackoffUntilUtc');

INSERT bkp.Setting (Name, Value, Note)
SELECT v.Name, v.Value, v.Note
FROM (VALUES
    ('Enabled',            N'0',   N'0 report only, 1 live'),
    ('AlertOperator',      N'',    N'Name of an existing SQL Agent operator, told when a BK2 job fails. Blank: event log only'),
    ('BackoffUntilUtc',    N'2000-01-01T00:00:00', N'Set by the brake. No full starts before this'),
    ('TimeZone',           N'Central Standard Time', N'Windows name, covers summer time too'),
    ('BrakeLogWriteMs',    N'5',   N'Normal is about 2. The boards went over 800 ms when this passed 10'),
    ('BrakeLagMinOwn',     N'10',  N'Belvidere, own fulls. Normal then is 1 to 2, or 8 during index maintenance'),
    ('BrakeLagMinCover',   N'14',  N'Belvidere, cover over the WAN. Normal reaches 12.6 between 01:00 and 04:00'),
    ('BrakeBackoffMin',    N'45',  N'Pause after the brake has stopped a backup'),
    ('CoverAfterMin',      N'15',  N'How long a site must be without a server before the other one covers'),
    ('CoverMBps',          N'50',  N'Read speed when the WAN is the limit: 17.5 MB/s of compressed file, 35% ratio')
) AS v(Name, Value, Note)
WHERE NOT EXISTS (SELECT 1 FROM bkp.Setting s WHERE s.Name = v.Name);

INSERT bkp.Site (Site, RepoRoot) VALUES
    ('RKF', N'\\rkf-repo1\sqlbak'),
    ('BEL', N'\\bel-repo1\sqlbak');

INSERT bkp.Server (ServerName, Site, Preference, LinkName, CoverStripeCut) VALUES
    (N'RKF-SQL02', 'RKF', 1, N'BK2_RKF_SQL02', 0),
    (N'RKF-SQL01', 'RKF', 2, N'BK2_RKF_SQL01', 0),
    (N'BEL-SQL03', 'BEL', 1, N'BK2_BEL_SQL03', 1);

INSERT bkp.ServerRate (ServerName, Stripes, MBps) VALUES
    (N'RKF-SQL02', 1, 110), (N'RKF-SQL02', 2, 214), (N'RKF-SQL02', 3, 304),
    (N'RKF-SQL01', 1,  75), (N'RKF-SQL01', 2, 150), (N'RKF-SQL01', 3, 225),
    (N'BEL-SQL03', 1,  70), (N'BEL-SQL03', 2, 135), (N'BEL-SQL03', 3, 200), (N'BEL-SQL03', 4, 258);

-- Rockford windows. Both Rockford servers have the same ones; only the one without the boards uses them.
INSERT bkp.ServerWindow (ServerName, DowMask, StartMin, EndMin, Stripes)
SELECT s.ServerName, w.DowMask, w.StartMin, w.EndMin, 2
FROM (VALUES (N'RKF-SQL02'), (N'RKF-SQL01')) AS s(ServerName)
CROSS JOIN (VALUES
    (127, 1200, 1440),    -- every evening 20:00-24:00
    ( 63,  290,  420),    -- Mon-Sat       04:50-07:00
    ( 64,  290,  480),    -- Sun           04:50-08:00, index maintenance follows
    ( 32,  600, 1140),    -- Sat           10:00-19:00, after index maintenance
    ( 64,  630, 1140)     -- Sun           10:30-19:00, after index maintenance
) AS w(DowMask, StartMin, EndMin);

INSERT bkp.ServerWindow (ServerName, DowMask, StartMin, EndMin, Stripes) VALUES
    (N'BEL-SQL03', 127, 1280, 1440, 4),   -- every night 21:20-24:00. Must not open before SignalCore is due,
                                          -- or a catch-up at 21:00 would not count for 21:20
    (N'BEL-SQL03',  32,  360, 1200, 2),   -- Sat         06:00-20:00
    (N'BEL-SQL03',  64,  720, 1200, 2);   -- Sun         12:00-20:00, after CHECKDB-WEEKLY

INSERT bkp.DatabasePlan (DatabaseName, Class, Priority, LogEveryMin, RpoMin, UsedGB, CoverOverWan, FullLateHours) VALUES
    (N'SignalCore',      'S', 1,   4,    5, 1480, 1,  26),
    (N'AccountMaster',   'S', 2,   4,    5,  340, 1, 126),
    (N'ReceiverGateway', 'S', 3,   4,    5,   45, 1, 126),
    (N'DealerPortal',    'B', 4,  10,   15,  260, 1, 200),
    (N'BillingGP',       'B', 5,  10,   15,  210, 1, 200),
    (N'Workforce',       'B', 6,  10,   15,   35, 1, 200),
    (N'SignalHistory',   'C', 7,  30,   60, 3900, 0, 720),
    (N'VoiceLog',        'C', 8,  30,   60, 2300, 0, 720),
    (N'DocVault',        'C', 9,  30,   60, 1150, 0, 720),
    (N'DealerReports',   'D', 10, 30, 1440,  620, 1, 200);

-- Rockford set
INSERT bkp.FullSchedule (Site, DatabaseName, DowMask, StartMin, MonthRule, AnchorDate, IntervalDays, OnlyDate) VALUES
    ('RKF', N'SignalCore',       95, 1200, 'NOT1', NULL, NULL, NULL),          -- Sun-Fri 20:00, not on the 1st (BILL-MONTHLY)
    ('RKF', N'SignalCore',       32,  600, 'ANY',  NULL, NULL, NULL),          -- Sat 10:00, after index set A
    ('RKF', N'SignalCore',       64,  290, 'ANY',  NULL, NULL, NULL),          -- Sun 04:50, before index set B
    ('RKF', N'SignalCore',       31,  290, 'DAY1', NULL, NULL, NULL),          -- 1st, Mon-Fri 04:50
    ('RKF', N'SignalCore',       63,  290, 'DAY2', NULL, NULL, NULL),          -- 2nd, Mon-Sat 04:50
    ('RKF', N'SignalCore',       64,  930, 'DAY1', NULL, NULL, NULL),          -- 1st on a Sunday, 15:30
    ('RKF', N'AccountMaster',     9, 1320, 'ANY',  NULL, NULL, NULL),          -- Mon, Thu 22:00
    ('RKF', N'ReceiverGateway',   9, 1320, 'ANY',  NULL, NULL, NULL),
    ('RKF', N'DealerPortal',      2, 1320, 'ANY',  NULL, NULL, NULL),          -- Tue 22:00
    ('RKF', N'BillingGP',         2, 1320, 'ANY',  NULL, NULL, NULL),
    ('RKF', N'Workforce',         2, 1320, 'ANY',  NULL, NULL, NULL),
    ('RKF', N'DealerReports',    16, 1320, 'ANY',  NULL, NULL, NULL),          -- Fri 22:00
    ('RKF', N'SignalHistory',    32,  720, 'ANY',  '20261107', 28, NULL),      -- every 4th Sat 12:00
    ('RKF', N'VoiceLog',         32,  720, 'ANY',  '20261121', 28, NULL),
    ('RKF', N'DocVault',         32,  720, 'ANY',  '20261128', 28, NULL),
    ('RKF', N'VoiceLog',         64,  630, 'ANY',  NULL, NULL, '20261108'),    -- first ones, Sun 8 Nov 10:30
    ('RKF', N'DocVault',         64,  630, 'ANY',  NULL, NULL, '20261108');

-- Belvidere set
INSERT bkp.FullSchedule (Site, DatabaseName, DowMask, StartMin, MonthRule, AnchorDate, IntervalDays, OnlyDate) VALUES
    ('BEL', N'SignalCore',      127, 1280, 'ANY',  NULL, NULL, NULL),          -- every night 21:20
    ('BEL', N'AccountMaster',     9, 1290, 'ANY',  NULL, NULL, NULL),          -- Mon, Thu, follows SignalCore
    ('BEL', N'ReceiverGateway',   9, 1290, 'ANY',  NULL, NULL, NULL),
    ('BEL', N'DealerPortal',      2, 1290, 'ANY',  NULL, NULL, NULL),          -- Tue
    ('BEL', N'BillingGP',         2, 1290, 'ANY',  NULL, NULL, NULL),
    ('BEL', N'Workforce',         2, 1290, 'ANY',  NULL, NULL, NULL),
    ('BEL', N'DealerReports',    16, 1290, 'ANY',  NULL, NULL, NULL),          -- Fri
    ('BEL', N'SignalHistory',    32,  360, 'ANY',  '20261107', 28, NULL),      -- every 4th Sat 06:00
    ('BEL', N'VoiceLog',         32,  360, 'ANY',  '20261121', 28, NULL),
    ('BEL', N'DocVault',         32,  360, 'ANY',  '20261128', 28, NULL),
    ('BEL', N'VoiceLog',         32,  840, 'ANY',  NULL, NULL, '20261107'),    -- first ones
    ('BEL', N'DocVault',         64,  720, 'ANY',  NULL, NULL, '20261108');

INSERT bkp.Blackout (Site, DayOfMonth, StartMin, DurationMin, Reason) VALUES
    ('RKF', 1, 1185, 375, N'BILL-MONTHLY, 20:00 on the 1st for about 5 hours');

INSERT bkp.BlockingJob (Site, JobName) VALUES
    ('RKF', N'SC-INDEX-MAINT'),
    ('RKF', N'BILL-MONTHLY');

INSERT bkp.SiteWatch (Site, NoRunnerSinceUtc)
SELECT s.Site, NULL FROM bkp.Site s WHERE NOT EXISTS (SELECT 1 FROM bkp.SiteWatch w WHERE w.Site = s.Site);
GO

/* ============================================================================
   3. VIEWS AND FUNCTIONS
   ============================================================================ */
-- What this server says about itself. The other two read it over the linked servers.
CREATE OR ALTER VIEW bkp.v_LocalState
AS
SELECT
    CAST(UPPER(@@SERVERNAME) AS sysname) AS ServerName,
    (SELECT MAX(rs.role) FROM sys.dm_hadr_availability_replica_states rs
       JOIN sys.availability_groups ag ON ag.group_id = rs.group_id
      WHERE rs.is_local = 1 AND ag.name = N'AG_SIGNAL') AS SignalRole,
    (SELECT MAX(rs.role) FROM sys.dm_hadr_availability_replica_states rs
       JOIN sys.availability_groups ag ON ag.group_id = rs.group_id
      WHERE rs.is_local = 1 AND ag.name = N'AG_BIZ') AS BizRole,
    (SELECT MIN(j.name)
       FROM msdb.dbo.sysjobactivity a
       JOIN msdb.dbo.sysjobs j ON j.job_id = a.job_id
      WHERE a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
        AND a.start_execution_date IS NOT NULL
        AND a.stop_execution_date IS NULL
        AND j.name IN (SELECT JobName COLLATE DATABASE_DEFAULT FROM bkp.BlockingJob)) AS BlockingJob;
GO

CREATE OR ALTER FUNCTION bkp.fn_Setting (@Name varchar(40))
RETURNS nvarchar(200)
AS
BEGIN
    RETURN (SELECT Value FROM bkp.Setting WHERE Name = @Name);
END;
GO

-- Which server carries the boards. First whoever says "I am primary"; if nobody reachable
-- says so, what the cluster has told this server. NULL means unknown: no full is started then.
CREATE OR ALTER FUNCTION bkp.fn_SignalPrimary ()
RETURNS sysname
AS
BEGIN
    DECLARE @p sysname;
    SELECT @p = MAX(ServerName) FROM bkp.PeerState WHERE Reachable = 1 AND SignalRole = 1;
    IF @p IS NULL
        SELECT @p = MAX(UPPER(gs.primary_replica))
        FROM sys.dm_hadr_availability_group_states gs
        JOIN sys.availability_groups ag ON ag.group_id = gs.group_id
        WHERE ag.name = N'AG_SIGNAL' AND gs.primary_replica <> N'';
    RETURN @p;
END;
GO

-- Which server runs a site's fulls right now. NULL: nobody at that site can.
CREATE OR ALTER FUNCTION bkp.fn_SiteRunner (@Site char(3))
RETURNS sysname
AS
BEGIN
    DECLARE @r sysname, @primary sysname = bkp.fn_SignalPrimary();
    IF @primary IS NULL RETURN NULL;
    SELECT TOP (1) @r = s.ServerName
    FROM bkp.Server s
    JOIN bkp.PeerState ps ON ps.ServerName = s.ServerName
    WHERE s.Site = @Site AND ps.Reachable = 1 AND s.ServerName <> @primary
    ORDER BY s.Preference;
    RETURN @r;
END;
GO

-- Fulls that are due for a site: the latest scheduled time has passed, and no good full of that
-- database has been started for that site since. A missed backup therefore stays due until it is done.
CREATE OR ALTER FUNCTION bkp.fn_DueFulls (@Site char(3), @NowLocal datetime2(0))
RETURNS TABLE
AS
RETURN
WITH days AS
(
    SELECT TOP (36) CAST(DATEADD(DAY, 1 - ROW_NUMBER() OVER (ORDER BY (SELECT NULL)), @NowLocal) AS date) AS d
    FROM sys.all_columns
),
occ AS
(
    SELECT fs.DatabaseName, MAX(DATEADD(MINUTE, fs.StartMin, CAST(dy.d AS datetime2(0)))) AS DueLocal
    FROM bkp.FullSchedule fs
    CROSS JOIN days dy
    WHERE fs.Site = @Site
      AND fs.Active = 1
      AND DATEADD(MINUTE, fs.StartMin, CAST(dy.d AS datetime2(0))) <= @NowLocal
      -- 1900-01-01 was a Monday, so this does not depend on DATEFIRST
      AND (fs.DowMask & POWER(2, DATEDIFF(DAY, '19000101', dy.d) % 7)) <> 0
      AND (fs.MonthRule = 'ANY'
           OR (fs.MonthRule = 'NOT1' AND DAY(dy.d) <> 1)
           OR (fs.MonthRule = 'DAY1' AND DAY(dy.d) = 1)
           OR (fs.MonthRule = 'DAY2' AND DAY(dy.d) = 2))
      AND (fs.OnlyDate IS NULL OR fs.OnlyDate = dy.d)
      AND (fs.AnchorDate IS NULL
           OR (dy.d >= fs.AnchorDate AND DATEDIFF(DAY, fs.AnchorDate, dy.d) % fs.IntervalDays = 0))
    GROUP BY fs.DatabaseName
),
occu AS
(
    SELECT o.DatabaseName, o.DueLocal,
           CAST(o.DueLocal AT TIME ZONE tz.Value AT TIME ZONE 'UTC' AS datetime2(0)) AS DueUtc
    FROM occ o
    CROSS JOIN (SELECT Value FROM bkp.Setting WHERE Name = 'TimeZone') tz
)
SELECT o.DatabaseName, o.DueLocal, o.DueUtc, dp.Priority, dp.CoverOverWan,
       CASE WHEN ls.SizeMB > dp.UsedGB * 1000.0 THEN ls.SizeMB ELSE dp.UsedGB * 1000.0 END AS EstMB
FROM occu o
JOIN bkp.DatabasePlan dp ON dp.DatabaseName = o.DatabaseName
OUTER APPLY (SELECT TOP (1) r.SizeMB FROM bkp.BackupRun r
             WHERE r.DatabaseName = o.DatabaseName AND r.BackupType = 'FULL' AND r.Status = 'SUCCESS'
             ORDER BY r.StartUtc DESC) ls
WHERE NOT EXISTS (SELECT 1 FROM bkp.BackupRun r
                  WHERE r.DatabaseName = o.DatabaseName AND r.SetSite = @Site AND r.BackupType = 'FULL'
                    AND r.Status = 'SUCCESS' AND r.StartUtc >= DATEADD(MINUTE, -5, o.DueUtc))
  AND NOT EXISTS (SELECT 1 FROM bkp.BackupRun r
                  JOIN bkp.PeerState ps ON ps.ServerName = r.ServerName AND ps.Reachable = 1
                  WHERE r.DatabaseName = o.DatabaseName AND r.SetSite = @Site AND r.BackupType = 'FULL'
                    AND r.Status = 'RUNNING');
GO

/* ============================================================================
   4. PROCEDURES
   ============================================================================ */
-- Ask the other two servers how they are, and copy their recent history here.
CREATE OR ALTER PROCEDURE bkp.usp_RefreshPeers
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @rc int, @srv sysname, @link sysname, @sql nvarchar(max), @try tinyint, @ok bit, @now datetime2(0);

    EXEC @rc = sys.sp_getapplock @Resource = N'bkp_refresh', @LockMode = 'Exclusive', @LockOwner = 'Session', @LockTimeout = 120000;
    IF @rc < 0 RETURN 0;        -- another job has been at it for two minutes; use what is there

    CREATE TABLE #s (ServerName sysname, SignalRole tinyint NULL, BizRole tinyint NULL, BlockingJob sysname NULL);
    CREATE TABLE #h
    (
        RunKey uniqueidentifier, ServerName sysname, SetSite char(3) NULL, DatabaseName sysname, BackupType char(4), Stripes tinyint,
        IsCover bit, StartUtc datetime2(0), FinishUtc datetime2(0) NULL, Status varchar(10), SessionId smallint NULL,
        SizeMB decimal(18,1) NULL, CompressedMB decimal(18,1) NULL, FirstFile nvarchar(400) NULL, ErrorMessage nvarchar(2000) NULL
    );

    DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT ServerName, LinkName FROM bkp.Server ORDER BY ServerName;
    OPEN c;
    FETCH NEXT FROM c INTO @srv, @link;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        TRUNCATE TABLE #s;
        TRUNCATE TABLE #h;
        SET @ok = 0;

        IF @srv = UPPER(@@SERVERNAME)
        BEGIN
            INSERT #s SELECT ServerName, SignalRole, BizRole, BlockingJob FROM bkp.v_LocalState;
            SET @ok = 1;
        END
        ELSE
        BEGIN
            SET @try = 1;
            WHILE @try <= 3 AND @ok = 0
            BEGIN
                BEGIN TRY
                    TRUNCATE TABLE #s;
                    TRUNCATE TABLE #h;
                    SET @sql = N'INSERT #s SELECT ServerName, SignalRole, BizRole, BlockingJob FROM '
                             + QUOTENAME(@link) + N'.DBAdmin.bkp.v_LocalState;';
                    EXEC sys.sp_executesql @sql;
                    SET @sql = N'INSERT #h SELECT RunKey, ServerName, SetSite, DatabaseName, BackupType, Stripes, IsCover, StartUtc,
                                        FinishUtc, Status, SessionId, SizeMB, CompressedMB, FirstFile, ErrorMessage
                                 FROM ' + QUOTENAME(@link) + N'.DBAdmin.bkp.BackupRun
                                 WHERE ServerName = @srv
                                   AND StartUtc > CASE WHEN BackupType = ''FULL'' THEN @since ELSE @sinceLog END;';
                    DECLARE @since datetime2(0) = DATEADD(DAY, -40, SYSUTCDATETIME()), @sinceLog datetime2(0) = DATEADD(HOUR, -3, SYSUTCDATETIME());
                    EXEC sys.sp_executesql @sql, N'@srv sysname, @since datetime2(0), @sinceLog datetime2(0)',
                         @srv = @srv, @since = @since, @sinceLog = @sinceLog;
                    IF EXISTS (SELECT 1 FROM #s) SET @ok = 1;
                END TRY
                BEGIN CATCH
                    IF @try < 3 WAITFOR DELAY '00:00:05';
                END CATCH;
                SET @try += 1;
            END;
        END;

        SET @now = SYSUTCDATETIME();
        IF @ok = 1
        BEGIN
            UPDATE ps SET Reachable = 1, SignalRole = s.SignalRole, BizRole = s.BizRole, BlockingJob = s.BlockingJob,
                          CheckedUtc = @now, LastReachableUtc = @now
            FROM bkp.PeerState ps CROSS JOIN #s s WHERE ps.ServerName = @srv;
            IF @@ROWCOUNT = 0
                INSERT bkp.PeerState (ServerName, Reachable, SignalRole, BizRole, BlockingJob, CheckedUtc, LastReachableUtc)
                SELECT @srv, 1, SignalRole, BizRole, BlockingJob, @now, @now FROM #s;

            UPDATE r SET FinishUtc = h.FinishUtc, Status = h.Status, SizeMB = h.SizeMB, CompressedMB = h.CompressedMB, ErrorMessage = h.ErrorMessage
            FROM bkp.BackupRun r JOIN #h h ON h.RunKey = r.RunKey
            WHERE r.Status <> h.Status;
            INSERT bkp.BackupRun (RunKey, ServerName, SetSite, DatabaseName, BackupType, Stripes, IsCover, StartUtc, FinishUtc, Status,
                                  SessionId, SizeMB, CompressedMB, FirstFile, ErrorMessage)
            SELECT h.RunKey, h.ServerName, h.SetSite, h.DatabaseName, h.BackupType, h.Stripes, h.IsCover, h.StartUtc, h.FinishUtc, h.Status,
                   h.SessionId, h.SizeMB, h.CompressedMB, h.FirstFile, h.ErrorMessage
            FROM #h h WHERE NOT EXISTS (SELECT 1 FROM bkp.BackupRun r WHERE r.RunKey = h.RunKey);
        END
        ELSE
        BEGIN
            UPDATE bkp.PeerState SET Reachable = 0, SignalRole = NULL, BizRole = NULL, BlockingJob = NULL, CheckedUtc = @now WHERE ServerName = @srv;
            IF @@ROWCOUNT = 0
                INSERT bkp.PeerState (ServerName, Reachable, CheckedUtc) VALUES (@srv, 0, @now);
        END;
        FETCH NEXT FROM c INTO @srv, @link;
    END;
    CLOSE c; DEALLOCATE c;

    -- remember since when a site has had nobody for its fulls
    UPDATE w SET NoRunnerSinceUtc = CASE WHEN bkp.fn_SiteRunner(w.Site) IS NOT NULL THEN NULL
                                         ELSE ISNULL(w.NoRunnerSinceUtc, SYSUTCDATETIME()) END
    FROM bkp.SiteWatch w;

    EXEC sys.sp_releaseapplock @Resource = N'bkp_refresh', @LockOwner = 'Session';
    RETURN 0;
END;
GO

-- One full backup. Returns 0 when it worked.
CREATE OR ALTER PROCEDURE bkp.usp_BackupFull
    @DatabaseName sysname,
    @SetSite      char(3),          -- the site this copy is for; decides the repository
    @Stripes      tinyint,
    @IsCover      bit = 0
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @utc datetime2(0) = SYSUTCDATETIME(), @key uniqueidentifier = NEWID(), @i tinyint = 1, @dir nvarchar(300), @base nvarchar(380),
            @first nvarchar(400), @sql nvarchar(max), @files nvarchar(max) = N'', @msg nvarchar(2000);

    IF NOT EXISTS (SELECT 1 FROM sys.databases WHERE name = @DatabaseName AND state_desc = N'ONLINE')
    BEGIN
        RAISERROR('%s is not online here, full backup skipped', 10, 1, @DatabaseName) WITH LOG;
        RETURN 1;
    END;
    -- a secondary that is suspended or not connected would give an old copy
    IF EXISTS (SELECT 1 FROM sys.dm_hadr_database_replica_states rs
               WHERE rs.is_local = 1 AND rs.database_id = DB_ID(@DatabaseName)
                 AND (rs.is_suspended = 1 OR rs.synchronization_state NOT IN (1, 2)))
    BEGIN
        RAISERROR('%s is not synchronizing here, full backup skipped', 10, 1, @DatabaseName) WITH LOG;
        RETURN 1;
    END;

    SELECT @dir = RepoRoot + N'\_full\' + @DatabaseName FROM bkp.Site WHERE Site = @SetSite;
    -- UTC in the name: local time repeats an hour when the clocks go back
    SET @base = @dir + N'\FULL_' + CONVERT(char(8), @utc, 112) + N'T' + REPLACE(CONVERT(char(8), @utc, 108), ':', '') + N'Z_' + UPPER(@@SERVERNAME);
    WHILE @i <= @Stripes
    BEGIN
        SET @files += CASE WHEN @i > 1 THEN N', ' ELSE N'' END + N'DISK = N''' + @base + N'_' + CAST(@i AS nvarchar(3)) + N'.bak''';
        SET @i += 1;
    END;
    SET @first = @base + N'_1.bak';
    SET @sql = N'BACKUP DATABASE ' + QUOTENAME(@DatabaseName) + N' TO ' + @files
             + N' WITH COPY_ONLY, COMPRESSION, CHECKSUM, FORMAT, INIT, STATS = 10;';

    INSERT bkp.BackupRun (RunKey, ServerName, SetSite, DatabaseName, BackupType, Stripes, IsCover, StartUtc, Status, SessionId, FirstFile)
    VALUES (@key, UPPER(@@SERVERNAME), @SetSite, @DatabaseName, 'FULL', @Stripes, @IsCover, @utc, 'RUNNING', @@SPID, @first);

    BEGIN TRY
        EXEC master.sys.xp_create_subdir @dir;
        EXEC sys.sp_executesql @sql;
        UPDATE r SET Status = 'SUCCESS', FinishUtc = SYSUTCDATETIME(), SizeMB = x.SizeMB, CompressedMB = x.CompressedMB
        FROM bkp.BackupRun r
        OUTER APPLY (SELECT TOP (1) bs.backup_size / 1000000.0 AS SizeMB, bs.compressed_backup_size / 1000000.0 AS CompressedMB
                     FROM msdb.dbo.backupset bs JOIN msdb.dbo.backupmediafamily mf ON mf.media_set_id = bs.media_set_id
                     WHERE mf.physical_device_name = @first ORDER BY bs.backup_set_id DESC) x
        WHERE r.RunKey = @key;
        RETURN 0;
    END TRY
    BEGIN CATCH
        SET @msg = LEFT(ERROR_MESSAGE(), 1900);
        UPDATE bkp.BackupRun SET Status = 'FAILED', FinishUtc = SYSUTCDATETIME(), ErrorMessage = @msg WHERE RunKey = @key AND Status = 'RUNNING';
        RAISERROR('Full backup of %s failed: %s', 10, 1, @DatabaseName, @msg) WITH LOG;
        RETURN 1;
    END CATCH;
END;
GO

/* Called every 10 minutes on every server.
   @Mode OWN    do this site's set, if this server is the one to do it
   @Mode COVER  do the other site's set over the WAN, if nobody there can
   Goes on until nothing more is due or fits. Looks at roles, windows and peers again before each database. */
CREATE OR ALTER PROCEDURE bkp.usp_RunFulls
    @Mode varchar(5) = 'OWN'
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @me sysname = UPPER(@@SERVERNAME), @mySite char(3), @setSite char(3), @primary sysname, @runner sysname,
            @now datetime2(0), @min int, @dowBit int, @endMin int, @stripes tinyint, @mbps int, @db sysname, @rc int, @failed int = 0,
            @untilMin int, @since datetime2(0), @live bit = CASE WHEN bkp.fn_Setting('Enabled') = N'1' THEN 1 ELSE 0 END;

    SELECT @mySite = Site FROM bkp.Server WHERE ServerName = @me;
    SELECT @setSite = CASE WHEN @Mode = 'OWN' THEN @mySite ELSE (SELECT TOP (1) Site FROM bkp.Site WHERE Site <> @mySite) END;

    -- rows left over from a session that died (restart, failover)
    UPDATE r SET Status = 'FAILED', FinishUtc = SYSUTCDATETIME(), ErrorMessage = N'Session ended before the backup did'
    FROM bkp.BackupRun r
    WHERE r.ServerName = @me AND r.BackupType = 'FULL' AND r.Status = 'RUNNING'
      AND r.IsCover = CASE WHEN @Mode = 'OWN' THEN 0 ELSE 1 END
      AND NOT EXISTS (SELECT 1 FROM sys.dm_exec_requests q WHERE q.session_id = r.SessionId AND q.command LIKE N'BACKUP DATABASE%');

    WHILE 1 = 1
    BEGIN
        EXEC bkp.usp_RefreshPeers;
        IF SYSUTCDATETIME() < CONVERT(datetime2(0), bkp.fn_Setting('BackoffUntilUtc'), 126) BREAK;

        SET @primary = bkp.fn_SignalPrimary();
        IF @primary IS NULL
        BEGIN
            RAISERROR('Cannot tell which server carries the boards. No full backup started.', 10, 1) WITH LOG;
            BREAK;
        END;
        IF @primary = @me BREAK;                                   -- rule 1

        SET @now = SYSDATETIME();
        SET @min = DATEDIFF(MINUTE, CAST(CAST(@now AS date) AS datetime2(0)), @now);
        SET @dowBit = POWER(2, DATEDIFF(DAY, '19000101', CAST(@now AS date)) % 7);
        SELECT @endMin = NULL, @stripes = NULL, @mbps = NULL, @db = NULL, @untilMin = NULL;

        IF @Mode = 'OWN'
        BEGIN
            SET @runner = bkp.fn_SiteRunner(@mySite);
            IF @runner IS NULL OR @runner <> @me BREAK;            -- someone else's turn

            SELECT TOP (1) @endMin = EndMin, @stripes = Stripes
            FROM bkp.ServerWindow
            WHERE ServerName = @me AND (DowMask & @dowBit) <> 0 AND @min >= StartMin AND @min < EndMin
            ORDER BY EndMin DESC;
            IF @endMin IS NULL BREAK;                              -- outside this server's windows

            IF EXISTS (SELECT 1 FROM bkp.PeerState ps JOIN bkp.BlockingJob bj ON bj.JobName = ps.BlockingJob AND bj.Site = @mySite
                       WHERE ps.Reachable = 1) BREAK;              -- index maintenance or billing is running

            -- give up a stripe while covering for the other site
            IF EXISTS (SELECT 1 FROM bkp.BackupRun WHERE ServerName = @me AND BackupType = 'FULL' AND Status = 'RUNNING' AND IsCover = 1)
                SELECT @stripes = @stripes - CoverStripeCut FROM bkp.Server WHERE ServerName = @me;
            SELECT @mbps = MBps FROM bkp.ServerRate WHERE ServerName = @me AND Stripes = @stripes;
        END
        ELSE
        BEGIN
            -- cover: only if this server is its own site's runner, the other site has had none for a while,
            -- and no own full is running here
            IF bkp.fn_SiteRunner(@mySite) IS NULL OR bkp.fn_SiteRunner(@mySite) <> @me BREAK;
            IF bkp.fn_SiteRunner(@setSite) IS NOT NULL BREAK;
            SELECT @since = NoRunnerSinceUtc FROM bkp.SiteWatch WHERE Site = @setSite;
            IF @since IS NULL OR DATEDIFF(MINUTE, @since, SYSUTCDATETIME()) < CAST(bkp.fn_Setting('CoverAfterMin') AS int) BREAK;
            IF EXISTS (SELECT 1 FROM bkp.BackupRun WHERE ServerName = @me AND BackupType = 'FULL' AND Status = 'RUNNING' AND IsCover = 0) BREAK;
            SELECT @stripes = 1, @mbps = CAST(bkp.fn_Setting('CoverMBps') AS int), @endMin = 100000;
        END;

        -- time left before the next blackout of the site whose server this is (only the 1st of the month today)
        SELECT @untilMin = MIN(DATEDIFF(MINUTE, @now, b.s))
        FROM (SELECT DATEADD(MINUTE, bo.StartMin, CAST(DATEFROMPARTS(YEAR(m.d), MONTH(m.d), bo.DayOfMonth) AS datetime2(0))) AS s, bo.DurationMin
              FROM bkp.Blackout bo
              CROSS APPLY (VALUES (@now), (DATEADD(MONTH, 1, DATEFROMPARTS(YEAR(@now), MONTH(@now), 1)))) AS m(d)
              WHERE bo.Site = @mySite) b
        WHERE DATEADD(MINUTE, b.DurationMin, b.s) > @now;          -- negative: in a blackout now
        IF @untilMin <= 0 BREAK;
        SET @untilMin = ISNULL(@untilMin, 100000);

        IF @live = 0
        BEGIN
            -- report only: show what would have been done, then stop
            SELECT @me AS RunsHere, @Mode AS Mode, @setSite AS ForSite, d.DatabaseName, d.DueLocal, @stripes AS Stripes,
                   CAST(d.EstMB / @mbps / 60 AS int) AS ExpectedMinutes
            FROM bkp.fn_DueFulls(@setSite, @now) d
            WHERE @Mode = 'OWN' OR d.CoverOverWan = 1
            ORDER BY d.Priority;
            BREAK;
        END;

        SELECT TOP (1) @db = d.DatabaseName
        FROM bkp.fn_DueFulls(@setSite, @now) d
        WHERE (@Mode = 'OWN' OR d.CoverOverWan = 1)
          AND @min + CEILING(d.EstMB / @mbps / 60) <= @endMin
          AND CEILING(d.EstMB / @mbps / 60) < @untilMin
          AND (SELECT COUNT(*) FROM bkp.BackupRun r
               WHERE r.DatabaseName = d.DatabaseName AND r.SetSite = @setSite AND r.ServerName = @me AND r.BackupType = 'FULL'
                 AND r.Status = 'FAILED' AND r.StartUtc > DATEADD(HOUR, -2, SYSUTCDATETIME())) < 3
        ORDER BY d.Priority;
        IF @db IS NULL BREAK;                                      -- nothing due, or nothing that fits

        DECLARE @cov bit = CASE WHEN @Mode = 'COVER' THEN 1 ELSE 0 END;
        EXEC @rc = bkp.usp_BackupFull @DatabaseName = @db, @SetSite = @setSite, @Stripes = @stripes, @IsCover = @cov;
        IF @rc <> 0
        BEGIN
            SET @failed += 1;
            BREAK;                                                 -- the job shows as failed and tries again in 10 minutes
        END;
    END;

    IF @failed > 0 RAISERROR('A full backup failed. See DBAdmin.bkp.BackupRun.', 16, 1) WITH LOG;
    RETURN @failed;
END;
GO

-- Log backups of every database that is primary here. Same procedure, three jobs (4, 10, 30 minutes).
CREATE OR ALTER PROCEDURE bkp.usp_RunLogs
    @EveryMin smallint
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @me sysname = UPPER(@@SERVERNAME), @mySite char(3), @db sysname, @rc int, @utc datetime2(0), @fin datetime2(0), @dir nvarchar(300), @file nvarchar(400),
            @sql nvarchar(max), @msg nvarchar(2000), @failed int = 0, @attempt tinyint, @done bit, @lock nvarchar(255), @mb decimal(18,1), @cmb decimal(18,1);

    IF bkp.fn_Setting('Enabled') <> N'1'
    BEGIN
        SELECT @me AS RunsHere, DatabaseName, LogEveryMin FROM bkp.DatabasePlan
        WHERE LogEveryMin = @EveryMin AND sys.fn_hadr_is_primary_replica(DatabaseName) = 1 ORDER BY Priority;
        RETURN 0;
    END;
    SELECT @mySite = Site FROM bkp.Server WHERE ServerName = @me;

    DECLARE c CURSOR LOCAL STATIC FOR SELECT DatabaseName FROM bkp.DatabasePlan WHERE LogEveryMin = @EveryMin ORDER BY Priority;
    OPEN c;
    FETCH NEXT FROM c INTO @db;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SET @lock = N'bkp_log_' + @db;
        IF sys.fn_hadr_is_primary_replica(@db) = 1
        BEGIN
            EXEC @rc = sys.sp_getapplock @Resource = @lock, @LockMode = 'Exclusive', @LockOwner = 'Session', @LockTimeout = 0;
            IF @rc >= 0
            BEGIN
                SELECT @attempt = 1, @done = 0, @msg = NULL;
                WHILE @attempt <= 2 AND @done = 0
                BEGIN
                    -- second attempt goes to the other site's repository, in case ours cannot be reached
                    SELECT @dir = RepoRoot + N'\_log\' + @db FROM bkp.Site
                    WHERE (@attempt = 1 AND Site = @mySite) OR (@attempt = 2 AND Site <> @mySite);
                    SET @utc = SYSUTCDATETIME();
                    SET @file = @dir + N'\LOG_' + CONVERT(char(8), @utc, 112) + N'T' + REPLACE(CONVERT(char(8), @utc, 108), ':', '') + N'Z_' + @me + N'.trn';
                    SET @sql = N'BACKUP LOG ' + QUOTENAME(@db) + N' TO DISK = N''' + @file + N''' WITH COMPRESSION, CHECKSUM, FORMAT, INIT;';
                    BEGIN TRY
                        EXEC master.sys.xp_create_subdir @dir;
                        EXEC sys.sp_executesql @sql;
                        SET @done = 1;
                    END TRY
                    BEGIN CATCH
                        SET @msg = LEFT(ERROR_MESSAGE(), 1900);
                    END CATCH;
                    SET @fin = SYSUTCDATETIME();
                    SELECT @mb = NULL, @cmb = NULL;
                    IF @done = 1
                        SELECT TOP (1) @mb = bs.backup_size / 1000000.0, @cmb = bs.compressed_backup_size / 1000000.0
                        FROM msdb.dbo.backupset bs JOIN msdb.dbo.backupmediafamily mf ON mf.media_set_id = bs.media_set_id
                        WHERE mf.physical_device_name = @file ORDER BY bs.backup_set_id DESC;
                    INSERT bkp.BackupRun (RunKey, ServerName, SetSite, DatabaseName, BackupType, Stripes, IsCover, StartUtc, FinishUtc, Status, SizeMB, CompressedMB, FirstFile, ErrorMessage)
                    VALUES (NEWID(), @me, NULL, @db, 'LOG', 1, 0, @utc, @fin,
                            CASE WHEN @done = 1 THEN 'SUCCESS' ELSE 'FAILED' END, @mb, @cmb, @file, CASE WHEN @done = 1 THEN NULL ELSE @msg END);
                    SET @attempt += 1;
                END;
                IF @done = 0
                BEGIN
                    SET @failed += 1;
                    RAISERROR('Log backup of %s failed to both repositories: %s', 10, 1, @db, @msg) WITH LOG;
                END;
                EXEC sys.sp_releaseapplock @Resource = @lock, @LockOwner = 'Session';
            END;
        END;
        FETCH NEXT FROM c INTO @db;
    END;
    CLOSE c; DEALLOCATE c;

    IF @failed > 0 RAISERROR('A log backup failed. See DBAdmin.bkp.BackupRun.', 16, 1) WITH LOG;
    RETURN @failed;
END;
GO

-- The night the clocks go back, SQL Server Agent stands still for the repeated hour. This runs from 00:55
-- every Sunday, ends at once on all but that one, and then takes the log backups itself until it is over.
CREATE OR ALTER PROCEDURE bkp.usp_ClockChangeLogs
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @tz nvarchar(200) = bkp.fn_Setting('TimeZone'), @utc datetime2(0) = SYSUTCDATETIME(), @o1 int, @o2 int, @pass int = 0, @end datetime2(0);
    SET @o1 = DATEPART(TZOFFSET, CAST(@utc AS datetime2(0)) AT TIME ZONE 'UTC' AT TIME ZONE @tz);
    SET @o2 = DATEPART(TZOFFSET, DATEADD(HOUR, 3, @utc) AT TIME ZONE 'UTC' AT TIME ZONE @tz);
    IF @o2 >= @o1 RETURN 0;
    SET @end = DATEADD(MINUTE, 190, @utc);
    WHILE SYSUTCDATETIME() < @end
    BEGIN
        BEGIN TRY EXEC bkp.usp_RunLogs @EveryMin = 4; END TRY BEGIN CATCH PRINT ERROR_MESSAGE(); END CATCH;
        IF @pass % 2 = 1
        BEGIN
            BEGIN TRY EXEC bkp.usp_RunLogs @EveryMin = 10; END TRY BEGIN CATCH PRINT ERROR_MESSAGE(); END CATCH;
        END;
        IF @pass % 8 = 7
        BEGIN
            BEGIN TRY EXEC bkp.usp_RunLogs @EveryMin = 30; END TRY BEGIN CATCH PRINT ERROR_MESSAGE(); END CATCH;
        END;
        SET @pass += 1;
        WAITFOR DELAY '00:03:30';
    END;
    RETURN 0;
END;
GO

-- Daily, every server: system databases, DBAdmin, and anything else local that is in no availability
-- group (MapCache on RKF-SQL01, SSISDB on RKF-SQL02). One stripe. Then tidies history.
CREATE OR ALTER PROCEDURE bkp.usp_RunSystem
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @me sysname = UPPER(@@SERVERNAME), @mySite char(3), @db sysname, @utc datetime2(0), @dir nvarchar(300), @file nvarchar(400), @sql nvarchar(max),
            @failed int = 0, @msg nvarchar(2000), @attempt tinyint, @done bit, @old datetime;
    SELECT @mySite = Site FROM bkp.Server WHERE ServerName = @me;
    IF bkp.fn_Setting('Enabled') <> N'1'
    BEGIN
        SELECT @me AS RunsHere, name AS DatabaseName FROM sys.databases WHERE name <> N'tempdb' AND replica_id IS NULL AND source_database_id IS NULL AND state_desc = N'ONLINE';
        RETURN 0;
    END;

    DECLARE c CURSOR LOCAL STATIC FOR
        SELECT name FROM sys.databases
        WHERE name <> N'tempdb' AND replica_id IS NULL AND source_database_id IS NULL AND state_desc = N'ONLINE'
          AND name NOT IN (SELECT DatabaseName COLLATE DATABASE_DEFAULT FROM bkp.DatabasePlan)
        ORDER BY database_id;
    OPEN c;
    FETCH NEXT FROM c INTO @db;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SELECT @attempt = 1, @done = 0;
        WHILE @attempt <= 2 AND @done = 0
        BEGIN
            SELECT @dir = RepoRoot + N'\_sys\' + @me FROM bkp.Site WHERE (@attempt = 1 AND Site = @mySite) OR (@attempt = 2 AND Site <> @mySite);
            SET @utc = SYSUTCDATETIME();
            SET @file = @dir + N'\' + @db + N'_' + CONVERT(char(8), @utc, 112) + N'T' + REPLACE(CONVERT(char(8), @utc, 108), ':', '') + N'Z.bak';
            SET @sql = N'BACKUP DATABASE ' + QUOTENAME(@db) + N' TO DISK = N''' + @file + N''' WITH COPY_ONLY, COMPRESSION, CHECKSUM, FORMAT, INIT;';
            SET @msg = NULL;
            BEGIN TRY
                EXEC master.sys.xp_create_subdir @dir;
                EXEC sys.sp_executesql @sql;
                SET @done = 1;
            END TRY
            BEGIN CATCH
                SET @msg = LEFT(ERROR_MESSAGE(), 1900);
            END CATCH;
            INSERT bkp.BackupRun (RunKey, ServerName, SetSite, DatabaseName, BackupType, Stripes, IsCover, StartUtc, FinishUtc, Status, FirstFile, ErrorMessage)
            VALUES (NEWID(), @me, NULL, @db, 'SYS', 1, 0, @utc, SYSUTCDATETIME(), CASE WHEN @done = 1 THEN 'SUCCESS' ELSE 'FAILED' END, @file, @msg);
            SET @attempt += 1;
        END;
        IF @done = 0
        BEGIN
            SET @failed += 1;
            RAISERROR('Backup of %s failed: %s', 10, 1, @db, @msg) WITH LOG;
        END;
        FETCH NEXT FROM c INTO @db;
    END;
    CLOSE c; DEALLOCATE c;

    DELETE FROM bkp.BackupRun WHERE StartUtc < DATEADD(DAY, -120, SYSUTCDATETIME())
                                 OR (BackupType = 'LOG' AND StartUtc < DATEADD(DAY, -14, SYSUTCDATETIME()));
    SET @old = DATEADD(DAY, -120, GETDATE());
    EXEC msdb.dbo.sp_delete_backuphistory @oldest_date = @old;

    IF @failed > 0 RAISERROR('A system backup failed. See DBAdmin.bkp.BackupRun.', 16, 1) WITH LOG;
    RETURN @failed;
END;
GO

/* Every minute. Does nothing unless a full is running here. Stops it when
     - this server has become the one that carries the boards, or
     - Rockford: log writes are slow, twice in a row, 20 seconds apart
     - Belvidere: it is falling behind, twice in a row
   The backup is safe to stop: it is COPY_ONLY, it stays due, and it is tried again later. */
CREATE OR ALTER PROCEDURE bkp.usp_Brake
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @me sysname = UPPER(@@SERVERNAME), @site char(3), @n tinyint = 0, @bad tinyint = 0, @ms decimal(18,2), @lag decimal(18,2), @limit decimal(18,2),
            @why nvarchar(300), @spid smallint, @key uniqueidentifier, @db sysname, @sql nvarchar(100), @cover bit;

    IF NOT EXISTS (SELECT 1 FROM bkp.BackupRun WHERE ServerName = @me AND BackupType = 'FULL' AND Status = 'RUNNING') RETURN 0;
    SELECT @site = Site FROM bkp.Server WHERE ServerName = @me;
    SELECT @cover = CASE WHEN MIN(CAST(IsCover AS int)) = 1 THEN 1 ELSE 0 END
    FROM bkp.BackupRun WHERE ServerName = @me AND BackupType = 'FULL' AND Status = 'RUNNING';

    IF (SELECT SignalRole FROM bkp.v_LocalState) = 1 SET @why = N'this server now carries the boards';

    IF @why IS NULL AND @site = 'RKF'
    BEGIN
        SET @limit = CAST(bkp.fn_Setting('BrakeLogWriteMs') AS decimal(18,2));
        CREATE TABLE #v (n tinyint, database_id int, file_id int, w bigint, stall bigint);
        WHILE @n <= 2
        BEGIN
            INSERT #v SELECT @n, vs.database_id, vs.file_id, vs.num_of_writes, vs.io_stall_write_ms
            FROM sys.dm_io_virtual_file_stats(NULL, NULL) vs
            JOIN sys.master_files mf ON mf.database_id = vs.database_id AND mf.file_id = vs.file_id AND mf.type = 1
            JOIN sys.databases d ON d.database_id = vs.database_id AND d.replica_id IS NOT NULL;
            IF @n > 0
            BEGIN
                SET @ms = NULL;
                SELECT @ms = SUM(b.stall - a.stall) * 1.0 / NULLIF(SUM(b.w - a.w), 0)
                FROM #v a JOIN #v b ON b.database_id = a.database_id AND b.file_id = a.file_id AND a.n = @n - 1 AND b.n = @n;
                IF @ms > @limit SET @bad += 1;
            END;
            SET @n += 1;
            IF @n <= 2 WAITFOR DELAY '00:00:20';
        END;
        IF @bad = 2 SET @why = N'log writes at ' + CAST(@ms AS nvarchar(20)) + N' ms';
    END;

    IF @why IS NULL AND @site = 'BEL'
    BEGIN
        SET @limit = CAST(bkp.fn_Setting(CASE WHEN @cover = 1 THEN 'BrakeLagMinCover' ELSE 'BrakeLagMinOwn' END) AS decimal(18,2));
        WHILE @n < 2
        BEGIN
            SET @lag = NULL;
            -- last_commit_time is the primary's clock at the last commit that has arrived here.
            SELECT @lag = DATEDIFF(SECOND, rs.last_commit_time, GETDATE()) / 60.0
            FROM sys.dm_hadr_database_replica_states rs
            WHERE rs.is_local = 1 AND rs.database_id = DB_ID(N'SignalCore');
            IF @lag > @limit SET @bad += 1;
            SET @n += 1;
            IF @n < 2 WAITFOR DELAY '00:00:20';
        END;
        IF @bad = 2 SET @why = N'Belvidere ' + CAST(CAST(@lag AS decimal(9,1)) AS nvarchar(20)) + N' minutes behind';
    END;

    IF @why IS NULL RETURN 0;

    DECLARE c CURSOR LOCAL STATIC FOR
        SELECT r.RunKey, r.SessionId, r.DatabaseName
        FROM bkp.BackupRun r JOIN sys.dm_exec_requests q ON q.session_id = r.SessionId AND q.command LIKE N'BACKUP DATABASE%'
        WHERE r.ServerName = @me AND r.BackupType = 'FULL' AND r.Status = 'RUNNING';
    OPEN c;
    FETCH NEXT FROM c INTO @key, @spid, @db;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        UPDATE bkp.BackupRun SET Status = 'BRAKED', FinishUtc = SYSUTCDATETIME(), ErrorMessage = @why WHERE RunKey = @key;
        UPDATE bkp.Setting SET Value = CONVERT(nvarchar(30), DATEADD(MINUTE, CAST(bkp.fn_Setting('BrakeBackoffMin') AS int), SYSUTCDATETIME()), 126)
        WHERE Name = 'BackoffUntilUtc';
        SET @sql = N'KILL ' + CAST(@spid AS nvarchar(10)) + N';';
        BEGIN TRY EXEC (@sql); END TRY BEGIN CATCH PRINT ERROR_MESSAGE(); END CATCH;
        RAISERROR('Brake: full backup of %s stopped, %s', 10, 1, @db, @why) WITH LOG;
        FETCH NEXT FROM c INTO @key, @spid, @db;
    END;
    CLOSE c; DEALLOCATE c;
    RETURN 0;
END;
GO

/* Every 5 minutes. Fails (so that the operator is told and the event log has it) when
     1 a log backup is older than the class allows, for databases that are primary here
     2 a full is late at either site (reported by the server that carries the boards)
     3 something other than these jobs has taken a log backup or a non-copy full. That is what the server
       images did from 19 August: their log backups went to NUL and broke the chain. */
CREATE OR ALTER PROCEDURE bkp.usp_Check
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @me sysname = UPPER(@@SERVERNAME), @txt nvarchar(2000) = N'';
    EXEC bkp.usp_RefreshPeers;
    IF bkp.fn_Setting('Enabled') <> N'1' RETURN 0;

    SELECT @txt += p.DatabaseName + N': last log backup ' + ISNULL(CAST(DATEDIFF(MINUTE, l.last, SYSUTCDATETIME()) AS nvarchar(20)) + N' min ago', N'never')
                 + N', limit ' + CAST(p.RpoMin AS nvarchar(10)) + N'. '
    FROM bkp.DatabasePlan p
    CROSS APPLY (SELECT MAX(r.StartUtc) AS last FROM bkp.BackupRun r WHERE r.DatabaseName = p.DatabaseName AND r.BackupType = 'LOG' AND r.Status = 'SUCCESS') l
    WHERE sys.fn_hadr_is_primary_replica(p.DatabaseName) = 1
      AND (l.last IS NULL OR DATEDIFF(SECOND, l.last, SYSUTCDATETIME()) > p.RpoMin * 60);

    IF bkp.fn_SignalPrimary() = @me
        SELECT @txt += p.DatabaseName + N': newest full at ' + s.Site + N' is late. '
        FROM bkp.DatabasePlan p
        CROSS JOIN bkp.Site s
        CROSS APPLY (SELECT MAX(r.FinishUtc) AS last FROM bkp.BackupRun r
                     WHERE r.DatabaseName = p.DatabaseName AND r.SetSite = s.Site AND r.BackupType = 'FULL' AND r.Status = 'SUCCESS') f
        WHERE f.last IS NOT NULL AND DATEDIFF(MINUTE, f.last, SYSUTCDATETIME()) > p.FullLateHours * 60;

    SELECT @txt += x.database_name + N': ' + CASE x.type WHEN 'L' THEN N'log' ELSE N'full' END + N' backup by ' + ISNULL(x.user_name, N'?')
                 + N' outside these jobs at ' + CONVERT(nvarchar(16), x.t, 120) + N'. '
    FROM (SELECT bs.database_name, bs.type, MAX(bs.user_name) AS user_name, MAX(bs.backup_start_date) AS t
          FROM msdb.dbo.backupset bs
          JOIN msdb.dbo.backupmediafamily mf ON mf.media_set_id = bs.media_set_id
          JOIN bkp.DatabasePlan p ON p.DatabaseName = bs.database_name COLLATE DATABASE_DEFAULT
          WHERE bs.backup_start_date > DATEADD(HOUR, -12, GETDATE())
            AND ((bs.type = 'L' AND mf.physical_device_name NOT LIKE N'%\sqlbak\%')
                 OR (bs.type = 'D' AND bs.is_copy_only = 0))
          GROUP BY bs.database_name, bs.type) x;

    IF @txt <> N'' RAISERROR('Backup check on %s: %s', 16, 1, @me, @txt) WITH LOG;
    RETURN 0;
END;
GO

-- For people: newest full at each site, and newest log backup.
CREATE OR ALTER VIEW bkp.v_Status
AS
SELECT p.DatabaseName, p.Class,
       (SELECT MAX(FinishUtc) FROM bkp.BackupRun r WHERE r.DatabaseName = p.DatabaseName AND r.SetSite = 'RKF' AND r.BackupType = 'FULL' AND r.Status = 'SUCCESS') AS NewestFullRockfordUtc,
       (SELECT MAX(FinishUtc) FROM bkp.BackupRun r WHERE r.DatabaseName = p.DatabaseName AND r.SetSite = 'BEL' AND r.BackupType = 'FULL' AND r.Status = 'SUCCESS') AS NewestFullBelvidereUtc,
       (SELECT MAX(StartUtc)  FROM bkp.BackupRun r WHERE r.DatabaseName = p.DatabaseName AND r.BackupType = 'LOG' AND r.Status = 'SUCCESS') AS NewestLogUtc
FROM bkp.DatabasePlan p;
GO

/* ============================================================================
   5. LINKED SERVERS  (read only use; the Agent service account must be able to
      log in to the other two servers and read DBAdmin and msdb there)
   ============================================================================ */
DECLARE @srv sysname, @link sysname;
DECLARE c CURSOR LOCAL STATIC FOR SELECT ServerName, LinkName FROM bkp.Server WHERE ServerName <> UPPER(@@SERVERNAME);
OPEN c;
FETCH NEXT FROM c INTO @srv, @link;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF NOT EXISTS (SELECT 1 FROM sys.servers WHERE name = @link)
        EXEC master.sys.sp_addlinkedserver @server = @link, @srvproduct = N'', @provider = N'MSOLEDBSQL', @datasrc = @srv,
             @provstr = N'TrustServerCertificate=yes';
    EXEC master.sys.sp_serveroption @server = @link, @optname = 'connect timeout', @optvalue = '5';
    EXEC master.sys.sp_serveroption @server = @link, @optname = 'query timeout',   @optvalue = '30';
    FETCH NEXT FROM c INTO @srv, @link;
END;
CLOSE c; DEALLOCATE c;
GO

/* ============================================================================
   6. AGENT JOBS   same nine on every server, created disabled
   ============================================================================ */
DECLARE @jobs TABLE (n int IDENTITY(1,1), name sysname, cmd nvarchar(400), everyMin int NULL, dailyAt int NULL, sundayOnly bit, startAt int, descr nvarchar(300));
INSERT @jobs (name, cmd, everyMin, dailyAt, sundayOnly, startAt, descr) VALUES
    (N'BK2-LOG-S',        N'EXEC bkp.usp_RunLogs @EveryMin = 4;',          4, NULL, 0,     0, N'Class S log backups, on the primary'),
    (N'BK2-LOG-B',        N'EXEC bkp.usp_RunLogs @EveryMin = 10;',        10, NULL, 0,   100, N'Class B log backups, on the primary'),
    (N'BK2-LOG-CD',       N'EXEC bkp.usp_RunLogs @EveryMin = 30;',        30, NULL, 0,   200, N'Class C and D log backups, on the primary'),
    (N'BK2-FULL',         N'EXEC bkp.usp_RunFulls @Mode = ''OWN'';',      10, NULL, 0,     0, N'Full backups for this site, if this server is the one to do them'),
    (N'BK2-FULL-COVER',   N'EXEC bkp.usp_RunFulls @Mode = ''COVER'';',    10, NULL, 0,   500, N'Full backups for the other site when it has no server for them'),
    (N'BK2-BRAKE',        N'EXEC bkp.usp_Brake;',                          1, NULL, 0,    30, N'Stops a full backup that slows the boards or Belvidere'),
    (N'BK2-CHECK',        N'EXEC bkp.usp_Check;',                          5, NULL, 0,   330, N'Fails when a backup is late or something else touches the log chain'),
    (N'BK2-SYSTEM',       N'EXEC bkp.usp_RunSystem;',                   NULL,
                          CASE WHEN UPPER(@@SERVERNAME) = N'BEL-SQL03' THEN 205000 ELSE 225000 END, 0, 0,   -- times when no full is due to be running
                          N'System and local databases, daily'),
    (N'BK2-CLOCK-CHANGE', N'EXEC bkp.usp_ClockChangeLogs;',             NULL, 5500, 1,  0, N'Log backups through the repeated hour when the clocks go back');

DECLARE @i int = 1, @name sysname, @cmd nvarchar(400), @every int, @at int, @sun bit, @start int, @descr nvarchar(300), @jid uniqueidentifier,
        @op sysname = NULLIF(bkp.fn_Setting('AlertOperator'), N''), @mail int, @sa sysname = SUSER_SNAME(0x01), @ftype int, @fint int, @fsub int, @fsubint int, @st int, @frec int;
IF @op IS NOT NULL AND NOT EXISTS (SELECT 1 FROM msdb.dbo.sysoperators WHERE name = @op)
BEGIN
    PRINT N'Operator ' + @op + N' does not exist, jobs will only write to the event log.';
    SET @op = NULL;
END;
SET @mail = CASE WHEN @op IS NULL THEN 0 ELSE 2 END;

WHILE @i <= (SELECT MAX(n) FROM @jobs)
BEGIN
    SELECT @name = name, @cmd = cmd, @every = everyMin, @at = dailyAt, @sun = sundayOnly, @start = startAt, @descr = descr FROM @jobs WHERE n = @i;
    IF EXISTS (SELECT 1 FROM msdb.dbo.sysjobs WHERE name = @name) EXEC msdb.dbo.sp_delete_job @job_name = @name, @delete_unused_schedule = 1;
    SET @jid = NULL;
    EXEC msdb.dbo.sp_add_job @job_name = @name, @enabled = 0, @description = @descr, @owner_login_name = @sa,
         @notify_level_eventlog = 2, @notify_level_email = @mail, @notify_email_operator_name = @op, @job_id = @jid OUTPUT;
    EXEC msdb.dbo.sp_add_jobstep @job_id = @jid, @step_name = N'run', @subsystem = N'TSQL', @database_name = N'DBAdmin', @command = @cmd,
         @on_success_action = 1, @on_fail_action = 2;
    SELECT @ftype   = CASE WHEN @sun = 1 THEN 8 ELSE 4 END,         -- weekly or daily
           @fint    = 1,                                            -- Sunday, or every 1 day
           @frec    = CASE WHEN @sun = 1 THEN 1 ELSE 0 END,
           @fsub    = CASE WHEN @every IS NULL THEN 1 ELSE 4 END,   -- at a time, or every n minutes
           @fsubint = ISNULL(@every, 0),
           @st      = ISNULL(@at, @start);                          -- HHMMSS
    EXEC msdb.dbo.sp_add_jobschedule @job_id = @jid, @name = @name, @enabled = 1, @freq_type = @ftype, @freq_interval = @fint,
         @freq_recurrence_factor = @frec, @freq_subday_type = @fsub, @freq_subday_interval = @fsubint, @active_start_time = @st;
    EXEC msdb.dbo.sp_add_jobserver @job_id = @jid, @server_name = N'(local)';
    SET @i += 1;
END;
GO
-- a re-run of the script on a live server must not leave it without jobs
IF bkp.fn_Setting('Enabled') = N'1'
BEGIN
    DECLARE @n sysname;
    DECLARE c CURSOR LOCAL STATIC FOR SELECT name FROM msdb.dbo.sysjobs WHERE name LIKE N'BK2-%';
    OPEN c; FETCH NEXT FROM c INTO @n;
    WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @n, @enabled = 1; FETCH NEXT FROM c INTO @n; END;
    CLOSE c; DEALLOCATE c;
END;
GO

/* ============================================================================
   7. CHECKS TO RUN BY HAND   (safe at any time, change nothing but PeerState)
   ============================================================================ */
/*
EXEC DBAdmin.bkp.usp_RefreshPeers;
SELECT * FROM DBAdmin.bkp.PeerState;                                   -- can it see the others, who has which role
SELECT DBAdmin.bkp.fn_SignalPrimary() AS Boards, DBAdmin.bkp.fn_SiteRunner('RKF') AS RockfordSet, DBAdmin.bkp.fn_SiteRunner('BEL') AS BelvidereSet;
SELECT * FROM DBAdmin.bkp.fn_DueFulls('RKF', '2026-11-07T10:00:00');   -- what is due at any moment you like
SELECT * FROM DBAdmin.bkp.fn_DueFulls('BEL', '2026-11-07T06:00:00');
EXEC DBAdmin.bkp.usp_RunFulls @Mode = 'OWN';                           -- with Enabled = 0: lists only
SELECT * FROM DBAdmin.bkp.v_Status;

-- one database by hand, live (RKF-SQL02, in an evening window):
-- EXEC DBAdmin.bkp.usp_BackupFull @DatabaseName = N'Workforce', @SetSite = 'RKF', @Stripes = 2;
*/

/* ============================================================================
   8. GO-LIVE AND WAY BACK
   Before go-live, three things outside SQL Server must be in place:
     a. Image jobs 31 and 32 no longer touch SQL Server (like job 33)
     b. The repository copy job leaves out \sqlbak\_full
     c. Purge keeps _full and _log for the days on the "Capacity" sheet
   ============================================================================ */
/* ---- GO-LIVE: run on each server, RKF-SQL01 first, then RKF-SQL02, then BEL-SQL03, within a few minutes
UPDATE DBAdmin.bkp.Setting SET Value = N'1' WHERE Name = 'Enabled';
DECLARE @n sysname;
DECLARE c CURSOR LOCAL STATIC FOR SELECT name FROM msdb.dbo.sysjobs WHERE name LIKE N'BK2-%' OR name LIKE N'BKP-%';
OPEN c; FETCH NEXT FROM c INTO @n;
WHILE @@FETCH_STATUS = 0
BEGIN
    DECLARE @on tinyint = CASE WHEN @n LIKE N'BK2-%' THEN 1 ELSE 0 END;      -- new on, old off (kept, not deleted)
    EXEC msdb.dbo.sp_update_job @job_name = @n, @enabled = @on;
    FETCH NEXT FROM c INTO @n;
END;
CLOSE c; DEALLOCATE c;
*/
/* ---- WAY BACK: run on each server
UPDATE DBAdmin.bkp.Setting SET Value = N'0' WHERE Name = 'Enabled';
DECLARE @n sysname;
DECLARE c CURSOR LOCAL STATIC FOR SELECT name FROM msdb.dbo.sysjobs WHERE name LIKE N'BK2-%' OR name LIKE N'BKP-%';
OPEN c; FETCH NEXT FROM c INTO @n;
WHILE @@FETCH_STATUS = 0
BEGIN
    DECLARE @on tinyint = CASE WHEN @n LIKE N'BK2-%' THEN 0 ELSE 1 END;
    EXEC msdb.dbo.sp_update_job @job_name = @n, @enabled = @on;
    FETCH NEXT FROM c INTO @n;
END;
CLOSE c; DEALLOCATE c;
-- The old weekend fulls slow the boards: manual mode 01:00-03:00 Saturday and Sunday comes back with them.
*/
SET NOEXEC OFF;
GO
