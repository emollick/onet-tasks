# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## backup\_jobs\_new.sql

[Open the file](output/backup_jobs_new.sql) · SQL code, 60 KB

```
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

… (the rest is in the original file)
```

## backup\_schedule.xlsx

[Open the file](output/backup_schedule.xlsx) · Excel workbook, 89 KB

**Sheet: Summary**

| Backup schedule: does it fit, and does it meet DBSTD-014? |   |   |   |   |   |
|---|---|---|---|---|---|
| Every figure here is a formula on the sheet named beside it. |   |   |   |   |   |
| Question | Result | Limit | Spare | OK? | Where, and what it means |
| RKF-SQL01 storage, highest hour, MB/s | 895 | 910 | 15 | OK | Load check. No full backups here while it carries the boards |
| RKF-SQL02 storage, highest hour, MB/s | 564 | 570 | 6 | OK | Load check, including the 1st and 2nd of the month. An ordinary evening is about 40 lower |
| BEL-SQL03 storage, highest hour, MB/s | 433 | 440 | 7 | OK | Load check |
| SignalCore restore at the worst moment, min | 231.505 | 240 | 8.4949 | OK | Restore time. The tightest number in the plan |
| All ten databases inside their restore limit | 10 | 10 | 0 | OK | Restore time |
| Class S log interval, min | 4 | 5 | 1 | OK | Weekly schedule. B 10 of 15, C 30 of 60 |
| rkf-repo1, highest day to the end of 2027, TB | 53.6584 | 54.4 | 0.7416 | OK | Capacity. Around 5 December, while old and new files overlap |
| bel-repo1, highest day to the end of 2027, TB | 51.6442 | 61.2 | 9.5558 | OK | Capacity |
| WAN hours a day for logs and system backups | 2.5347 | 24 | 21.4653 | OK | WAN. Fulls no longer cross |
| Evening backup time used, RKF-SQL02, busiest evening, min | 165 | 240 | 75 | OK | Window 20:00-24:00 |
| Evening backup time used, BEL-SQL03, busiest evening, min | 137 | 160 | 23 | OK | From 21:20 to 24:00 |
| Manual mode, hours a week | 0 | 0 |   | OK | 4 hours a week today |
| Who does what |   |   |   |   |   |
| Server | Work |   |   |   | When |
| RKF-SQL01 (boards) | Log backups of its own databases, system backups. No fulls |   |   |   | All day, every 4 to 30 minutes |
| RKF-SQL02 | The Rockford copy of every full. Log backups of billing, portal, documents |   |   |   | Evenings 20:00-24:00, weekend days |
| BEL-SQL03 | The Belvidere copy of every full |   |   |   | 21:20-24:00, Saturday from 06:00 |
| What the result rests on |   |   |   |   |   |
| •  The code and the server-out cases have been checked on paper and by simulation, not on a SQL Server. |   |   |   |   |   |
| •  Three settings outside SQL Server have to be changed first: image jobs 31 and 32, the repository copy job, the purge. See Cutover and tests. |   |   |   |   |   |
| •  SignalCore has 8 minutes to spare on a 4 hour limit, measured in one drill. At today's growth that lasts about a year. Re-check it at every drill. |   |   |   |   |   |
| •  The first night after a Rockford server is lost without warning, a SignalCore restore could take up to about 4 h 26 min. See Server out. |   |   |   |   |   |

**Sheet: Weekly schedule**

| Weekly schedule |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Normal roles: RKF-SQL01 carries the boards, RKF-SQL02 carries billing and the portal. Times are local. |   |   |   |   |   |   |   |   |   |   |   |
| Full backups |   |   |   |   |   |   |   |   |   |   |   |
| Database | For site | Server | Days | Start | Stripes | MB/s | GB read | Expected minutes | Ends | Keep days | Remark |
| SignalCore | Rockford | RKF-SQL02 | Sun, Mon, Tue, Wed, Thu, Fri | 20:00 | 2 | 214 | 1480 | 116 | 21:56 | 37 | Not on the 1st, when BILL-MONTHLY runs |
| SignalCore | Rockford | RKF-SQL02 | Sat | 10:00 | 2 | 214 | 1480 | 116 | 11:56 | 37 | After index set A (07:00-09:00) |
| SignalCore | Rockford | RKF-SQL02 | Sun | 04:50 | 2 | 214 | 1480 | 116 | 06:46 | 37 | Extra one, before index set B (08:00-10:00) |
| SignalCore | Rockford | RKF-SQL02 | 1st and 2nd of the month | 04:50 | 2 | 214 | 1480 | 116 | 06:46 | 37 | In place of the evening of the 1st. If the 1st is a Sunday, 15:30 as well |
| AccountMaster | Rockford | RKF-SQL02 | Mon, Thu | 22:00 | 2 | 214 | 340 | 27 | 22:27 | 42 |   |
| ReceiverGateway | Rockford | RKF-SQL02 | Mon, Thu | 22:27 | 2 | 214 | 45 | 4 | 22:31 | 42 | Straight after AccountMaster |
| DealerPortal | Rockford | RKF-SQL02 | Tue | 22:00 | 2 | 214 | 260 | 21 | 22:21 | 45 |   |
| BillingGP | Rockford | RKF-SQL02 | Tue | 22:21 | 2 | 214 | 210 | 17 | 22:38 | 45 | Straight after |
| Workforce | Rockford | RKF-SQL02 | Tue | 22:38 | 2 | 214 | 35 | 3 | 22:41 | 45 | Straight after |
| DealerReports | Rockford | RKF-SQL02 | Fri | 22:00 | 2 | 214 | 620 | 49 | 22:49 | 35 |   |
| SignalHistory | Rockford | RKF-SQL02 | Every 4th Sat from 7 Nov | 12:00 | 2 | 214 | 3900 | 304 | 17:04 | 70 | 7 Nov, 5 Dec, 2 Jan, ... |
| VoiceLog | Rockford | RKF-SQL02 | Every 4th Sat from 21 Nov | 12:00 | 2 | 214 | 2300 | 180 | 15:00 | 70 | First one Sun 8 Nov 10:30 |
| DocVault | Rockford | RKF-SQL02 | Every 4th Sat from 28 Nov | 12:00 | 2 | 214 | 1150 | 90 | 13:30 | 70 | First one Sun 8 Nov, after VoiceLog |
| SignalCore | Belvidere | BEL-SQL03 | Every day | 21:20 | 4 | 258 | 1480 | 96 | 22:56 | 37 |   |
| AccountMaster | Belvidere | BEL-SQL03 | Mon, Thu | 22:56 | 4 | 258 | 340 | 22 | 23:18 | 42 | Straight after SignalCore |
| ReceiverGateway | Belvidere | BEL-SQL03 | Mon, Thu | 23:18 | 4 | 258 | 45 | 3 | 23:21 | 42 | Straight after |
| DealerPortal | Belvidere | BEL-SQL03 | Tue | 22:56 | 4 | 258 | 260 | 17 | 23:13 | 45 | Straight after SignalCore |
| BillingGP | Belvidere | BEL-SQL03 | Tue | 23:13 | 4 | 258 | 210 | 14 | 23:27 | 45 | Straight after |
| Workforce | Belvidere | BEL-SQL03 | Tue | 23:27 | 4 | 258 | 35 | 3 | 23:30 | 45 | Straight after |
| DealerReports | Belvidere | BEL-SQL03 | Fri | 22:56 | 4 | 258 | 620 | 41 | 23:37 | 35 | Straight after SignalCore |
| SignalHistory | Belvidere | BEL-SQL03 | Every 4th Sat from 7 Nov | 06:00 | 2 | 135 | 3900 | 482 | 14:02 | 70 | Light weekend day, reports still read here |
| VoiceLog | Belvidere | BEL-SQL03 | Every 4th Sat from 21 Nov | 06:00 | 2 | 135 | 2300 | 284 | 10:44 | 70 | First one Sat 7 Nov, after SignalHistory |
| DocVault | Belvidere | BEL-SQL03 | Every 4th Sat from 28 Nov | 06:00 | 2 | 135 | 1150 | 142 | 08:22 | 70 | First one Sun 8 Nov 12:00 |
| All fulls are copy-only with checksum. Rockford copies go to \\\\rkf-repo1\\sqlbak\\\_full, Belvidere copies to \\\\bel-repo1\\sqlbak\\\_full. They are made separately and never cross the WAN. If the boards are on RKF-SQL02, RKF-SQL01 takes over every Rockford line by itself at 2 stripes; SignalCore then … |   |   |   |   |   |   |   |   |   |   |   |
| A backup that is missed stays due. RKF-SQL02 may also use Mon-Sat 04:50-07:00, Sat 10:00-19:00 and Sun 10:30-19:00; BEL-SQL03 Sat 06:00-20:00 and Sun 12:00-20:00. No full starts unless it is expected to end inside the window. |   |   |   |   |   |   |   |   |   |   |   |
| Log backups |   |   |   |   |   |   |   |   |   |   |   |
| Database | Class | Server | Days | Every min | Stripes | MB/s | Average GB | Expected seconds | Busiest, seconds | Keep days | Remark |
| SignalCore | S | RKF-SQL01 | Every day, all day | 4 | 1 | 250 | 0.5756 | 3 | 13 | 37 | Busiest is index maintenance |
| AccountMaster | S | RKF-SQL01 | Every day, all day | 4 | 1 | 250 | 0.0589 | 1 | 1 | 42 |   |
| ReceiverGateway | S | RKF-SQL01 | Every day, all day | 4 | 1 | 250 | 0.1606 | 1 | 2 | 42 |   |
| DealerPortal | B | RKF-SQL02 | Every day, all day | 10 | 1 | 250 | 0.0792 | 1 | 1 | 45 |   |
| BillingGP | B | RKF-SQL02 | Every day, all day | 10 | 1 | 250 | 0.0708 | 1 | 9 | 45 | Busiest is BILL-MONTHLY |
| Workforce | B | RKF-SQL02 | Every day, all day | 10 | 1 | 250 | 0.0111 | 1 | 1 | 45 |   |
| SignalHistory | C | RKF-SQL01 | Every day, all day | 30 | 1 | 250 | 0.9354 | 4 | 4 | 70 |   |
| VoiceLog | C | RKF-SQL01 | Every day, all day | 30 | 1 | 250 | 0.5604 | 3 | 4 | 70 |   |
| DocVault | C | RKF-SQL02 | Every day, all day | 30 | 1 | 250 | 0.2042 | 1 | 2 | 70 |   |
| DealerReports | D | RKF-SQL02 | Every day, all day | 30 | 1 | 250 | 0.8313 | 4 | 39 | 35 | Busiest is RPT-ETL |
| Logs are taken on whichever server is primary for the database, so this moves by itself when roles swap. They go to \\sqlbak\\\_log at that server's site, and the repository copy job carries them to the other site. Every 4 minutes rather than 5 leaves room for the backup itself and for two databases … |   |   |   |   |   |   |   |   |   |   |   |
| System and local databases |   |   |   |   |   |   |   |   |   |   |   |
| Databases | For site | Server | Days | Start | Stripes | MB/s | GB read | Expected minutes | Ends | Keep days | Remark |
| master, model, msdb, DBAdmin, MapCache | Rockford | RKF-SQL01 | Every day | 22:50 | 1 | 75 | 10 | 3 | 22:53 | 37 | MapCache has a 24 hour limit and gets one a week today |
| master, model, msdb, DBAdmin, SSISDB | Rockford | RKF-SQL02 | Every day | 22:50 | 1 | 110 | 18 | 3 | 22:53 | 37 | None of these is backed up today |
| master, model, msdb, DBAdmin | Belvidere | BEL-SQL03 | Every day | 20:50 | 1 | 70 | 4 | 1 | 20:51 | 37 | None of these is backed up today |

**Sheet: Calendar**

| Every full backup, 2 November to 6 December 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Worked out by running the schedule rows in backup\_jobs\_new.sql day by day with normal roles. Yellow: something different from the weekly pattern. |   |   |   |   |   |   |   |   |   |   |   |
| Day | Date | Start | Ends | Server | For site | Database | Stripes | MB/s | GB read | Expected minutes | Remark |
| Mon | 2026-11-02 | 2026-11-02 20:00 | 2026-11-02 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1485.1 | 116 |   |
| Mon | 2026-11-02 | 2026-11-02 21:20 | 2026-11-02 22:56 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1485.1 | 96 |   |
| Mon | 2026-11-02 | 2026-11-02 22:00 | 2026-11-02 22:27 | RKF-SQL02 | Rockford | AccountMaster | 2 | 214 | 340 | 27 |   |
| Mon | 2026-11-02 | 2026-11-02 22:27 | 2026-11-02 22:31 | RKF-SQL02 | Rockford | ReceiverGateway | 2 | 214 | 45 | 4 |   |
| Mon | 2026-11-02 | 2026-11-02 22:56 | 2026-11-02 23:18 | BEL-SQL03 | Belvidere | AccountMaster | 4 | 258 | 340 | 22 |   |
| Mon | 2026-11-02 | 2026-11-02 23:18 | 2026-11-02 23:21 | BEL-SQL03 | Belvidere | ReceiverGateway | 4 | 258 | 45 | 3 |   |
| Tue | 2026-11-03 | 2026-11-03 20:00 | 2026-11-03 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1485.3 | 116 |   |
| Tue | 2026-11-03 | 2026-11-03 21:20 | 2026-11-03 22:56 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1485.3 | 96 |   |
| Tue | 2026-11-03 | 2026-11-03 22:00 | 2026-11-03 22:21 | RKF-SQL02 | Rockford | DealerPortal | 2 | 214 | 260 | 21 |   |
| Tue | 2026-11-03 | 2026-11-03 22:21 | 2026-11-03 22:38 | RKF-SQL02 | Rockford | BillingGP | 2 | 214 | 210 | 17 |   |
| Tue | 2026-11-03 | 2026-11-03 22:38 | 2026-11-03 22:41 | RKF-SQL02 | Rockford | Workforce | 2 | 214 | 35 | 3 |   |
| Tue | 2026-11-03 | 2026-11-03 22:56 | 2026-11-03 23:13 | BEL-SQL03 | Belvidere | DealerPortal | 4 | 258 | 260 | 17 |   |
| Tue | 2026-11-03 | 2026-11-03 23:13 | 2026-11-03 23:27 | BEL-SQL03 | Belvidere | BillingGP | 4 | 258 | 210 | 14 |   |
| Tue | 2026-11-03 | 2026-11-03 23:27 | 2026-11-03 23:30 | BEL-SQL03 | Belvidere | Workforce | 4 | 258 | 35 | 3 |   |
| Wed | 2026-11-04 | 2026-11-04 20:00 | 2026-11-04 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1485.5 | 116 |   |
| Wed | 2026-11-04 | 2026-11-04 21:20 | 2026-11-04 22:56 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1485.5 | 96 |   |
| Thu | 2026-11-05 | 2026-11-05 20:00 | 2026-11-05 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1485.8 | 116 |   |
| Thu | 2026-11-05 | 2026-11-05 21:20 | 2026-11-05 22:56 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1485.8 | 96 |   |
| Thu | 2026-11-05 | 2026-11-05 22:00 | 2026-11-05 22:27 | RKF-SQL02 | Rockford | AccountMaster | 2 | 214 | 340 | 27 |   |
| Thu | 2026-11-05 | 2026-11-05 22:27 | 2026-11-05 22:31 | RKF-SQL02 | Rockford | ReceiverGateway | 2 | 214 | 45 | 4 |   |
| Thu | 2026-11-05 | 2026-11-05 22:56 | 2026-11-05 23:18 | BEL-SQL03 | Belvidere | AccountMaster | 4 | 258 | 340 | 22 |   |
| Thu | 2026-11-05 | 2026-11-05 23:18 | 2026-11-05 23:21 | BEL-SQL03 | Belvidere | ReceiverGateway | 4 | 258 | 45 | 3 |   |
| Fri | 2026-11-06 | 2026-11-06 20:00 | 2026-11-06 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1486 | 116 |   |
| Fri | 2026-11-06 | 2026-11-06 21:20 | 2026-11-06 22:56 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1486 | 96 |   |
| Fri | 2026-11-06 | 2026-11-06 22:00 | 2026-11-06 22:49 | RKF-SQL02 | Rockford | DealerReports | 2 | 214 | 620 | 49 |   |
| Fri | 2026-11-06 | 2026-11-06 22:56 | 2026-11-06 23:37 | BEL-SQL03 | Belvidere | DealerReports | 4 | 258 | 620 | 41 |   |
| Sat | 2026-11-07 | 2026-11-07 06:00 | 2026-11-07 14:07 | BEL-SQL03 | Belvidere | SignalHistory | 2 | 135 | 3940.5 | 487 | First full under the new plan |
| Sat | 2026-11-07 | 2026-11-07 10:00 | 2026-11-07 11:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1486.2 | 116 |   |
| Sat | 2026-11-07 | 2026-11-07 12:00 | 2026-11-07 17:07 | RKF-SQL02 | Rockford | SignalHistory | 2 | 214 | 3940.5 | 307 | First full under the new plan |
| Sat | 2026-11-07 | 2026-11-07 14:07 | 2026-11-07 18:54 | BEL-SQL03 | Belvidere | VoiceLog | 2 | 135 | 2324.3 | 287 | First full under the new plan |
| Sat | 2026-11-07 | 2026-11-07 21:20 | 2026-11-07 22:57 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1486.2 | 97 |   |
| Sun | 2026-11-08 | 2026-11-08 04:50 | 2026-11-08 06:46 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1486.4 | 116 |   |
| Sun | 2026-11-08 | 2026-11-08 10:30 | 2026-11-08 13:32 | RKF-SQL02 | Rockford | VoiceLog | 2 | 214 | 2325.2 | 182 | First full under the new plan |
| Sun | 2026-11-08 | 2026-11-08 12:00 | 2026-11-08 14:24 | BEL-SQL03 | Belvidere | DocVault | 2 | 135 | 1161.2 | 144 | First full under the new plan |
| Sun | 2026-11-08 | 2026-11-08 13:32 | 2026-11-08 15:03 | RKF-SQL02 | Rockford | DocVault | 2 | 214 | 1161.2 | 91 | First full under the new plan |
| Sun | 2026-11-08 | 2026-11-08 20:00 | 2026-11-08 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1486.4 | 116 |   |
| Sun | 2026-11-08 | 2026-11-08 21:20 | 2026-11-08 22:57 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1486.4 | 97 |   |
| Mon | 2026-11-09 | 2026-11-09 20:00 | 2026-11-09 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1486.7 | 116 |   |
| Mon | 2026-11-09 | 2026-11-09 21:20 | 2026-11-09 22:57 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1486.7 | 97 |   |
| Mon | 2026-11-09 | 2026-11-09 22:00 | 2026-11-09 22:27 | RKF-SQL02 | Rockford | AccountMaster | 2 | 214 | 340 | 27 |   |
| Mon | 2026-11-09 | 2026-11-09 22:27 | 2026-11-09 22:31 | RKF-SQL02 | Rockford | ReceiverGateway | 2 | 214 | 45 | 4 |   |
| Mon | 2026-11-09 | 2026-11-09 22:57 | 2026-11-09 23:19 | BEL-SQL03 | Belvidere | AccountMaster | 4 | 258 | 340 | 22 |   |
| Mon | 2026-11-09 | 2026-11-09 23:19 | 2026-11-09 23:22 | BEL-SQL03 | Belvidere | ReceiverGateway | 4 | 258 | 45 | 3 |   |
| Tue | 2026-11-10 | 2026-11-10 20:00 | 2026-11-10 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1486.9 | 116 |   |
| Tue | 2026-11-10 | 2026-11-10 21:20 | 2026-11-10 22:57 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1486.9 | 97 |   |
| Tue | 2026-11-10 | 2026-11-10 22:00 | 2026-11-10 22:21 | RKF-SQL02 | Rockford | DealerPortal | 2 | 214 | 260 | 21 |   |
| Tue | 2026-11-10 | 2026-11-10 22:21 | 2026-11-10 22:38 | RKF-SQL02 | Rockford | BillingGP | 2 | 214 | 210 | 17 |   |
| Tue | 2026-11-10 | 2026-11-10 22:38 | 2026-11-10 22:41 | RKF-SQL02 | Rockford | Workforce | 2 | 214 | 35 | 3 |   |
| Tue | 2026-11-10 | 2026-11-10 22:57 | 2026-11-10 23:14 | BEL-SQL03 | Belvidere | DealerPortal | 4 | 258 | 260 | 17 |   |
| Tue | 2026-11-10 | 2026-11-10 23:14 | 2026-11-10 23:28 | BEL-SQL03 | Belvidere | BillingGP | 4 | 258 | 210 | 14 |   |
| Tue | 2026-11-10 | 2026-11-10 23:28 | 2026-11-10 23:31 | BEL-SQL03 | Belvidere | Workforce | 4 | 258 | 35 | 3 |   |
| Wed | 2026-11-11 | 2026-11-11 20:00 | 2026-11-11 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1487.1 | 116 |   |
| Wed | 2026-11-11 | 2026-11-11 21:20 | 2026-11-11 22:57 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1487.1 | 97 |   |
| Thu | 2026-11-12 | 2026-11-12 20:00 | 2026-11-12 21:56 | RKF-SQL02 | Rockford | SignalCore | 2 | 214 | 1487.4 | 116 |   |
| Thu | 2026-11-12 | 2026-11-12 21:20 | 2026-11-12 22:57 | BEL-SQL03 | Belvidere | SignalCore | 4 | 258 | 1487.4 | 97 |   |
| Thu | 2026-11-12 | 2026-11-12 22:00 | 2026-11-12 22:27 | RKF-SQL02 | Rockford | AccountMaster | 2 | 214 | 340 | 27 |   |
| Thu | 2026-11-12 | 2026-11-12 22:27 | 2026-11-12 22:31 | RKF-SQL02 | Rockford | ReceiverGateway | 2 | 214 | 45 | 4 |   |

… (113 more rows in the original file)

**Sheet: Load check**

| Hour by hour: is every storage array under its safe limit? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Week of 2 November, the heaviest one, because all three large databases get their first full. Storage traffic in MB/s. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | RKF-SQL01 (boards) |   |   |   |   | RKF-SQL02 |   |   |   |   | BEL-SQL03 |   |   |
| Day | Date | Hour | Usual load | Index work | Backup | Total | Under limit? | Usual load | Index work | Backup | Total | Under limit? | Usual load | Index work | Backup |
| Mon | 2026-11-02 | 2026-11-02 | 853 | 0 | 0 | 853 | OK | 331 | 0 | 0 | 331 | OK | 195 | 0 | 0 |
| Mon | 2026-11-02 01:00 | 2026-11-02 01:00 | 886 | 0 | 0 | 886 | OK | 396 | 0 | 0 | 396 | OK | 197 | 0 | 0 |
| Mon | 2026-11-02 02:00 | 2026-11-02 02:00 | 891 | 0 | 0 | 891 | OK | 404 | 0 | 0 | 404 | OK | 206 | 0 | 0 |
| Mon | 2026-11-02 03:00 | 2026-11-02 03:00 | 885 | 0 | 0 | 885 | OK | 384 | 0 | 0 | 384 | OK | 198 | 0 | 0 |
| Mon | 2026-11-02 04:00 | 2026-11-02 04:00 | 854 | 0 | 0 | 854 | OK | 326 | 0 | 0 | 326 | OK | 292 | 0 | 0 |
| Mon | 2026-11-02 05:00 | 2026-11-02 05:00 | 834 | 0 | 0 | 834 | OK | 289 | 0 | 0 | 289 | OK | 293 | 0 | 0 |
| Mon | 2026-11-02 06:00 | 2026-11-02 06:00 | 839 | 0 | 0 | 839 | OK | 350 | 0 | 0 | 350 | OK | 330 | 0 | 0 |
| Mon | 2026-11-02 07:00 | 2026-11-02 07:00 | 854 | 0 | 0 | 854 | OK | 387 | 0 | 0 | 387 | OK | 340 | 0 | 0 |
| Mon | 2026-11-02 08:00 | 2026-11-02 08:00 | 858 | 0 | 0 | 858 | OK | 431 | 0 | 0 | 431 | OK | 339 | 0 | 0 |
| Mon | 2026-11-02 09:00 | 2026-11-02 09:00 | 863 | 0 | 0 | 863 | OK | 455 | 0 | 0 | 455 | OK | 349 | 0 | 0 |
| Mon | 2026-11-02 10:00 | 2026-11-02 10:00 | 858 | 0 | 0 | 858 | OK | 442 | 0 | 0 | 442 | OK | 340 | 0 | 0 |
| Mon | 2026-11-02 11:00 | 2026-11-02 11:00 | 858 | 0 | 0 | 858 | OK | 433 | 0 | 0 | 433 | OK | 333 | 0 | 0 |
| Mon | 2026-11-02 12:00 | 2026-11-02 12:00 | 860 | 0 | 0 | 860 | OK | 406 | 0 | 0 | 406 | OK | 329 | 0 | 0 |
| Mon | 2026-11-02 13:00 | 2026-11-02 13:00 | 862 | 0 | 0 | 862 | OK | 440 | 0 | 0 | 440 | OK | 340 | 0 | 0 |
| Mon | 2026-11-02 14:00 | 2026-11-02 14:00 | 857 | 0 | 0 | 857 | OK | 446 | 0 | 0 | 446 | OK | 344 | 0 | 0 |
| Mon | 2026-11-02 15:00 | 2026-11-02 15:00 | 859 | 0 | 0 | 859 | OK | 433 | 0 | 0 | 433 | OK | 337 | 0 | 0 |
| Mon | 2026-11-02 16:00 | 2026-11-02 16:00 | 856 | 0 | 0 | 856 | OK | 421 | 0 | 0 | 421 | OK | 329 | 0 | 0 |
| Mon | 2026-11-02 17:00 | 2026-11-02 17:00 | 872 | 0 | 0 | 872 | OK | 449 | 0 | 0 | 449 | OK | 329 | 0 | 0 |
| Mon | 2026-11-02 18:00 | 2026-11-02 18:00 | 865 | 0 | 0 | 865 | OK | 435 | 0 | 0 | 435 | OK | 312 | 0 | 0 |
| Mon | 2026-11-02 19:00 | 2026-11-02 19:00 | 853 | 0 | 0 | 853 | OK | 383 | 0 | 0 | 383 | OK | 290 | 0 | 0 |
| Mon | 2026-11-02 20:00 | 2026-11-02 20:00 | 824 | 0 | 0 | 824 | OK | 307 | 0 | 214 | 521 | OK | 233 | 0 | 0 |
| Mon | 2026-11-02 21:00 | 2026-11-02 21:00 | 813 | 0 | 0 | 813 | OK | 243 | 0 | 214 | 457 | OK | 164 | 0 | 258 |
| Mon | 2026-11-02 22:00 | 2026-11-02 22:00 | 809 | 0 | 75 | 884 | OK | 231 | 0 | 214 | 445 | OK | 159 | 0 | 258 |
| Mon | 2026-11-02 23:00 | 2026-11-02 23:00 | 829 | 0 | 0 | 829 | OK | 267 | 0 | 0 | 267 | OK | 169 | 0 | 258 |
| Tue | 2026-11-03 | 2026-11-03 | 863 | 0 | 0 | 863 | OK | 331 | 0 | 0 | 331 | OK | 185 | 0 | 0 |
| Tue | 2026-11-03 01:00 | 2026-11-03 01:00 | 884 | 0 | 0 | 884 | OK | 393 | 0 | 0 | 393 | OK | 193 | 0 | 0 |
| Tue | 2026-11-03 02:00 | 2026-11-03 02:00 | 888 | 0 | 0 | 888 | OK | 396 | 0 | 0 | 396 | OK | 208 | 0 | 0 |
| Tue | 2026-11-03 03:00 | 2026-11-03 03:00 | 886 | 0 | 0 | 886 | OK | 383 | 0 | 0 | 383 | OK | 198 | 0 | 0 |
| Tue | 2026-11-03 04:00 | 2026-11-03 04:00 | 855 | 0 | 0 | 855 | OK | 327 | 0 | 0 | 327 | OK | 298 | 0 | 0 |
| Tue | 2026-11-03 05:00 | 2026-11-03 05:00 | 829 | 0 | 0 | 829 | OK | 285 | 0 | 0 | 285 | OK | 292 | 0 | 0 |
| Tue | 2026-11-03 06:00 | 2026-11-03 06:00 | 841 | 0 | 0 | 841 | OK | 350 | 0 | 0 | 350 | OK | 322 | 0 | 0 |
| Tue | 2026-11-03 07:00 | 2026-11-03 07:00 | 850 | 0 | 0 | 850 | OK | 381 | 0 | 0 | 381 | OK | 335 | 0 | 0 |
| Tue | 2026-11-03 08:00 | 2026-11-03 08:00 | 862 | 0 | 0 | 862 | OK | 435 | 0 | 0 | 435 | OK | 342 | 0 | 0 |
| Tue | 2026-11-03 09:00 | 2026-11-03 09:00 | 862 | 0 | 0 | 862 | OK | 452 | 0 | 0 | 452 | OK | 349 | 0 | 0 |
| Tue | 2026-11-03 10:00 | 2026-11-03 10:00 | 858 | 0 | 0 | 858 | OK | 439 | 0 | 0 | 439 | OK | 346 | 0 | 0 |
| Tue | 2026-11-03 11:00 | 2026-11-03 11:00 | 859 | 0 | 0 | 859 | OK | 436 | 0 | 0 | 436 | OK | 336 | 0 | 0 |
| Tue | 2026-11-03 12:00 | 2026-11-03 12:00 | 858 | 0 | 0 | 858 | OK | 407 | 0 | 0 | 407 | OK | 335 | 0 | 0 |
| Tue | 2026-11-03 13:00 | 2026-11-03 13:00 | 856 | 0 | 0 | 856 | OK | 436 | 0 | 0 | 436 | OK | 344 | 0 | 0 |
| Tue | 2026-11-03 14:00 | 2026-11-03 14:00 | 858 | 0 | 0 | 858 | OK | 448 | 0 | 0 | 448 | OK | 344 | 0 | 0 |
| Tue | 2026-11-03 15:00 | 2026-11-03 15:00 | 858 | 0 | 0 | 858 | OK | 430 | 0 | 0 | 430 | OK | 339 | 0 | 0 |
| Tue | 2026-11-03 16:00 | 2026-11-03 16:00 | 860 | 0 | 0 | 860 | OK | 421 | 0 | 0 | 421 | OK | 332 | 0 | 0 |
| Tue | 2026-11-03 17:00 | 2026-11-03 17:00 | 871 | 0 | 0 | 871 | OK | 455 | 0 | 0 | 455 | OK | 324 | 0 | 0 |
| Tue | 2026-11-03 18:00 | 2026-11-03 18:00 | 866 | 0 | 0 | 866 | OK | 437 | 0 | 0 | 437 | OK | 312 | 0 | 0 |
| Tue | 2026-11-03 19:00 | 2026-11-03 19:00 | 852 | 0 | 0 | 852 | OK | 380 | 0 | 0 | 380 | OK | 294 | 0 | 0 |
| Tue | 2026-11-03 20:00 | 2026-11-03 20:00 | 824 | 0 | 0 | 824 | OK | 302 | 0 | 214 | 516 | OK | 240 | 0 | 0 |
| Tue | 2026-11-03 21:00 | 2026-11-03 21:00 | 817 | 0 | 0 | 817 | OK | 243 | 0 | 214 | 457 | OK | 164 | 0 | 258 |
| Tue | 2026-11-03 22:00 | 2026-11-03 22:00 | 814 | 0 | 75 | 889 | OK | 237 | 0 | 214 | 451 | OK | 159 | 0 | 258 |
| Tue | 2026-11-03 23:00 | 2026-11-03 23:00 | 832 | 0 | 0 | 832 | OK | 267 | 0 | 0 | 267 | OK | 175 | 0 | 258 |
| Wed | 2026-11-04 | 2026-11-04 | 856 | 0 | 0 | 856 | OK | 329 | 0 | 0 | 329 | OK | 191 | 0 | 0 |
| Wed | 2026-11-04 01:00 | 2026-11-04 01:00 | 873 | 0 | 0 | 873 | OK | 396 | 0 | 0 | 396 | OK | 204 | 0 | 0 |
| Wed | 2026-11-04 02:00 | 2026-11-04 02:00 | 889 | 0 | 0 | 889 | OK | 402 | 0 | 0 | 402 | OK | 206 | 0 | 0 |
| Wed | 2026-11-04 03:00 | 2026-11-04 03:00 | 879 | 0 | 0 | 879 | OK | 384 | 0 | 0 | 384 | OK | 196 | 0 | 0 |
| Wed | 2026-11-04 04:00 | 2026-11-04 04:00 | 851 | 0 | 0 | 851 | OK | 324 | 0 | 0 | 324 | OK | 300 | 0 | 0 |
| Wed | 2026-11-04 05:00 | 2026-11-04 05:00 | 831 | 0 | 0 | 831 | OK | 285 | 0 | 0 | 285 | OK | 290 | 0 | 0 |
| Wed | 2026-11-04 06:00 | 2026-11-04 06:00 | 842 | 0 | 0 | 842 | OK | 346 | 0 | 0 | 346 | OK | 324 | 0 | 0 |
| Wed | 2026-11-04 07:00 | 2026-11-04 07:00 | 854 | 0 | 0 | 854 | OK | 387 | 0 | 0 | 387 | OK | 339 | 0 | 0 |

… (123 more rows and more columns in the original file)

**Sheet: Restore time**

| How long would a restore take at the worst moment? |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Restored at Rockford from rkf-repo1, one database at a time (DBSTD-014 section 3.1). Speeds from drill RD-2026-2. |   |   |   |   |   |   |   |   |   |   |   |
| Database | Class | Used GB | Restore the full, min | Longest gap between fulls, days | Log to replay, GB | Replay the log, min | Fixed steps, min | Total, min | Limit, min | Spare, min | OK? |
| SignalCore | S | 1480 | 126.391 | 1 | 193.101 | 70.1139 | 35 | 231.505 | 240 | 8.4949 | OK |
| AccountMaster | S | 340 | 29.0358 | 5 | 110 | 39.9405 | 35 | 103.976 | 240 | 136.024 | OK |
| ReceiverGateway | S | 45 | 3.843 | 5 | 300.3 | 109.037 | 35 | 147.881 | 240 | 92.1195 | OK |
| DealerPortal | B | 260 | 22.2039 | 8 | 93.8 | 34.0583 | 35 | 91.2622 | 480 | 388.738 | OK |
| BillingGP | B | 210 | 17.9339 | 8 | 120.3 | 43.6804 | 35 | 96.6142 | 480 | 383.386 | OK |
| Workforce | B | 35 | 2.989 | 8 | 13.4 | 4.8655 | 35 | 42.8545 | 480 | 437.146 | OK |
| SignalHistory | C | 3900 | 333.058 | 28 | 1257 | 456.411 | 35 | 824.469 | 1440 | 615.531 | OK |
| VoiceLog | C | 2300 | 196.419 | 28 | 754 | 273.774 | 35 | 505.192 | 1440 | 934.808 | OK |
| DocVault | C | 1150 | 98.2094 | 28 | 273 | 99.125 | 35 | 232.334 | 1440 | 1207.67 | OK |
| DealerReports | D | 620 | 52.9477 | 8 | 320.2 | 116.263 | 35 | 204.211 | 2880 | 2675.79 | OK |
| Worst moment = just before the next full is finished, so all the log since the last one has to be replayed. MapCache is downloaded again from the vendor in about a day, against a 48 hour limit, or restored from the daily backup in minutes. |   |   |   |   |   |   |   |   |   |   |   |
| The gap for AccountMaster, DealerPortal and the others includes the day they move on when the 1st of the month is in the way. Recovery to points 15 to 35 days back uses the same files and the same time, against 24 hours (S, B) and 48 hours (C). |   |   |   |   |   |   |   |   |   |   |   |
| SignalCore, Rockford: log between one full and the next, first week |   |   |   |   |   |   |   |   |   |   |   |
| Full |   | Last full ended |   | This full ends | Log GB between | Restore total, min |   |   |   |   |   |
| Tue 3 Nov |   | 2026-11-02 21:56 |   | 2026-11-03 21:56 | 190.87 | 230.695 |   |   |   |   |   |
| Wed 4 Nov |   | 2026-11-03 21:56 |   | 2026-11-04 21:56 | 190.492 | 230.558 |   |   |   |   |   |
| Thu 5 Nov |   | 2026-11-04 21:56 |   | 2026-11-05 21:56 | 190.838 | 230.684 |   |   |   |   |   |
| Fri 6 Nov |   | 2026-11-05 21:56 |   | 2026-11-06 21:56 | 190.641 | 230.612 |   |   |   |   |   |
| Sat 7 Nov |   | 2026-11-06 21:56 |   | 2026-11-07 11:56 | 193.101 | 231.505 |   |   |   |   |   |
| Sun 8 Nov |   | 2026-11-07 11:56 |   | 2026-11-08 06:46 | 139.534 | 212.055 |   |   |   |   |   |
| Sun 8 Nov |   | 2026-11-08 06:46 |   | 2026-11-08 21:56 | 171.674 | 223.725 |   |   |   |   |   |
| How long the SignalCore margin lasts |   |   |   |   |   |   |   |   |   |   |   |
| Log that would use up the 4 hours, GB |   |   |   |   | 216.496 |   |   |   |   |   |   |
| Minutes added per year by SignalCore growing at today's rate |   |   |   |   | 7.1693 |   |   |   |   |   |   |
| Years until the margin is gone, log volume unchanged |   |   |   |   | 1.1849 |   |   |   |   |   |   |
| Same, if log volume also grows 5% a year |   |   |   |   | 0.7958 |   |   |   |   |   |   |
| The margin rests on one drill. That drill restored a full in 8 files; the new Rockford fulls are 2 files, and whether they come back at the same speed has not been measured. Test it first in the November drill. |   |   |   |   |   |   |   |   |   |   |   |
| For comparison, the old plan at the end of a week: full plus six to seven days of log is about 11 hours for SignalCore, and since 19 August the log chain has been broken every morning, so it could not be finished at all. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Capacity**

| Repository space |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5.3: at or below 85% of usable. TB = 1,000 GB, as in the inventory. |   |   |   |   |   |   |   |   |   |   |   |
| Database | Full file GB | Rockford fulls a month | Belvidere fulls a month | Keep days | Log file GB a day | Rockford TB | Belvidere TB |   |   |   |   |
| SignalCore | 517.8 | 35.7619 | 30.4167 | 37 | 82.9 | 25.5927 | 22.2259 |   |   |   |   |
| AccountMaster | 102.1 | 8.6905 | 8.6905 | 42 | 8.5 | 1.5822 | 1.5822 |   |   |   |   |
| ReceiverGateway | 18 | 8.6905 | 8.6905 | 42 | 23.1 | 1.1862 | 1.1862 |   |   |   |   |
| DealerPortal | 91.2 | 4.3452 | 4.3452 | 45 | 4.6 | 0.7933 | 0.7933 |   |   |   |   |
| BillingGP | 59.2 | 4.3452 | 4.3452 | 45 | 4.1 | 0.5651 | 0.5651 |   |   |   |   |
| Workforce | 11.5 | 4.3452 | 4.3452 | 45 | 0.6 | 0.1009 | 0.1009 |   |   |   |   |
| SignalHistory | 1170.3 | 1.0863 | 1.0863 | 70 | 18 | 4.1857 | 4.1857 |   |   |   |   |
| VoiceLog | 2240.2 | 1.0863 | 1.0863 | 70 | 10.8 | 6.3565 | 6.3565 |   |   |   |   |
| DocVault | 969.2 | 1.0863 | 1.0863 | 70 | 3.9 | 2.696 | 2.696 |   |   |   |   |
| DealerReports | 154.7 | 4.3452 | 4.3452 | 35 | 16 | 1.3335 | 1.3335 |   |   |   |   |
| System, MapCache, SSISDB | 10 | 30.4167 | 30.4167 | 37 |   | 0.37 | 0.37 |   |   |   |   |
| Other files already there |   |   |   |   |   | 2.7 | 3.2 |   |   |   |   |
| Average once settled |   |   |   |   |   | 47.4622 | 44.5953 |   |   |   |   |
| Ceiling, 85% |   |   |   |   |   | 54.4 | 61.2 |   |   |   |   |
| Share of usable |   |   |   |   |   | 0.7416 | 0.6194 |   |   |   |   |
| Keep days = 35 + the longest gap between fulls + at least one. The purge works file by file, so a full has to stay until the next one is itself 35 days old; otherwise the oldest days cannot be restored. Class C has a week extra in case a weekend is missed. "Other" is what is left of today's usage … |   |   |   |   |   |   |   |   |   |   |   |
| Week by week, through the changeover (TB) |   |   |   |   |   |   |   |   |   |   |   |
| Week ending | Rockford total | Old files | SignalCore fulls | Class C fulls | Other fulls | New logs | Other | Rockford ceiling | Rockford OK? | Belvidere total | Belvidere OK? |
| 2026-10-18 | 44.4611 | 41.8075 | 0 | 0 | 0 | 0 | 2.6535 | 54.4 | OK | 44.9611 | OK |
| 2026-10-25 | 44.5221 | 41.8685 | 0 | 0 | 0 | 0 | 2.6535 | 54.4 | OK | 45.0221 | OK |
| 2026-11-01 | 44.5221 | 41.8685 | 0 | 0 | 0 | 0 | 2.6535 | 54.4 | OK | 45.0221 | OK |
| 2026-11-08 | 45.1495 | 31.5567 | 4.6783 | 4.4256 | 0.5568 | 1.2786 | 2.6535 | 54.4 | OK | 45.0024 | OK |
| 2026-11-15 | 46.1893 | 28.5249 | 7.2798 | 4.4256 | 1.1136 | 2.1918 | 2.6535 | 54.4 | OK | 45.6496 | OK |
| 2026-11-22 | 49.5067 | 21.6363 | 13.0093 | 6.7015 | 1.6704 | 3.8356 | 2.6535 | 54.4 | OK | 47.9253 | OK |
| 2026-11-29 | 53.2257 | 19.5884 | 16.1381 | 7.6869 | 2.2272 | 4.9315 | 2.6535 | 54.4 | OK | 51.6442 | OK |
| 2026-12-06 | 53.6584 | 12.2931 | 20.8357 | 8.882 | 2.784 | 6.2101 | 2.6535 | 54.4 | OK | 51.0332 | OK |
| 2026-12-13 | 50.6586 | 6.4061 | 22.9252 | 8.882 | 3.066 | 6.7259 | 2.6535 | 54.4 | OK | 47.5111 | OK |
| 2026-12-20 | 47.3707 | 0 | 22.9676 | 11.1824 | 3.1861 | 7.3811 | 2.6535 | 54.4 | OK | 44.2165 | OK |
| 2026-12-27 | 48.6186 | 0 | 22.9919 | 12.1772 | 3.1861 | 7.61 | 2.6535 | 54.4 | OK | 45.4611 | OK |
| 2027-01-03 | 50.6039 | 0 | 23.5406 | 13.3849 | 3.1861 | 7.8388 | 2.6535 | 54.4 | OK | 46.9185 | OK |
| 2027-01-10 | 50.6396 | 0 | 23.5435 | 13.3849 | 3.1861 | 7.8716 | 2.6535 | 54.4 | OK | 47.2231 | OK |
| 2027-02-07 | 48.4325 | 0 | 23.1304 | 11.2328 | 3.348 | 8.0678 | 2.6535 | 54.4 | OK | 45.2526 | OK |
| 2027-03-07 | 48.6471 | 0 | 23.2298 | 11.348 | 3.348 | 8.0678 | 2.6535 | 54.4 | OK | 45.4511 | OK |
| 2027-04-04 | 48.7027 | 0 | 23.3322 | 11.4631 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 45.6497 | OK |
| 2027-05-02 | 48.9022 | 0 | 23.4165 | 11.5783 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 45.8483 | OK |
| 2027-05-30 | 48.5825 | 0 | 22.9817 | 11.6935 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 46.0468 | OK |
| 2027-06-27 | 49.3313 | 0 | 23.6152 | 11.8086 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 46.2454 | OK |
| 2027-07-25 | 49.5458 | 0 | 23.7146 | 11.9238 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 46.444 | OK |
| 2027-08-22 | 49.7603 | 0 | 23.814 | 12.0389 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 46.6425 | OK |
| 2027-09-19 | 49.9749 | 0 | 23.9134 | 12.1541 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 46.8411 | OK |
| 2027-10-17 | 50.1894 | 0 | 24.0128 | 12.2693 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 47.0396 | OK |
| 2027-11-14 | 50.404 | 0 | 24.1122 | 12.3844 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 47.2382 | OK |
| 2027-12-12 | 51.1675 | 0 | 24.7605 | 12.4996 | 3.1861 | 8.0678 | 2.6535 | 54.4 | OK | 47.4368 | OK |
| Highest day of each week (every fourth week from January 2027), with databases growing as in the export. The projection counts files day by day from the old and new schedules. It assumes the old fulls from 14 October on are held 43 days instead of 35, so that the 35 day history has no hole during … |   |   |   |   |   |   |   |   |   |   |   |

(1 chart on this sheet)

**Sheet: WAN**

| The circuit between the sites |   |   |   |   |   |
|---|---|---|---|---|---|
| Backup copy class: 160 Mbps, both directions together = 20 MB/s. |   |   |   |   |   |
| What crosses | GB a day | Hours a day | Share of the day | OK? | Remark |
| Log files, all databases, average day | 172.5 | 2.3958 | 0.0998 | OK | New plan: the only regular traffic, with the next line |
| System, MapCache and SSISDB backups | 10 | 0.1389 | 0.0058 |   | Upper estimate |
| Busiest hour seen for logs (1 Oct 22:00), GB in the hour | 26.4 | 0.3667 | 0.3667 | OK | Share of that hour. Index maintenance and billing together; they no longer meet |
| Largest single log file (RPT-ETL), GB | 8 | 0.1111 | 6.6667 | OK | Minutes to cross, limit 30 (5.1). Half this size with 30 minute logs |
| Why fulls are made twice instead of being copied |   |   |   |   |   |
| Full backup | File GB | Hours to cross | Over 24 hours? | Logs held up over 30 min? | Remark |
| VoiceLog | 2240.2 | 31.1139 | yes | yes | Cannot meet 5.2 by copying, whatever the time |
| SignalHistory | 1170.3 | 16.2542 | no | yes |   |
| DocVault | 969.2 | 13.4611 | no | yes |   |
| SignalCore | 517.8 | 7.1917 | no | yes |   |
| DealerReports | 154.7 | 2.1486 | no | yes |   |
| AccountMaster | 102.1 | 1.4181 | no | yes |   |
| The copy job sends the oldest file first. While a large full is crossing, every log backup waits behind it. That is what happens every weekend today: the weekend fulls come to about 5.3 TB, or 74 hours of sending, so by the numbers logs reach Belvidere days late instead of within 30 minutes. |   |   |   |   |   |
| Cover: one site writes the other's full over the WAN |   |   |   |   |   |
| Full backup | File GB | Hours |   |   | Remark |
| SignalCore | 517.8 | 8.219 |   |   | Every night while a server is out |
| DealerReports | 154.7 | 2.4556 |   |   |   |
| AccountMaster | 102.1 | 1.6206 |   |   |   |
| DealerPortal | 91.2 | 1.4476 |   |   |   |
| BillingGP | 59.2 | 0.9397 |   |   |   |
| ReceiverGateway | 18 | 0.2857 |   |   |   |
| Workforce | 11.5 | 0.1825 |   |   |   |
| Class C is left out of cover: 16 to 36 hours each. Those three have a 24 hour restore limit and can wait for weeks. Assumes a backup written straight from one site to the other's repository travels in the backup copy class; Andre should confirm. |   |   |   |   |   |

**Sheet: Standard check**

| DBSTD-014, clause by clause |   |   |   |   |   |
|---|---|---|---|---|---|
| Clause | What it asks | Today | New plan | Meets it? | Proof |
| 2 | System databases and server settings recoverable to the previous day, every server | Only RKF-SQL01 (master, msdb). RKF-SQL02, BEL-SQL03 and the SSIS catalog are not backed up | All three servers, daily at 22:50 (BEL-SQL03 20:50), SSISDB included | OK | Weekly schedule |
| 3 RPO | Class S 5 min, B 15, C 60, D 24 h; log interval no longer than that | 15, 30 and 60 min for S, B, C. Every morning about 03:41 and 04:16 the image jobs take a log backup to nowhere, which breaks the chain. MapCache weekly | Logs every 4, 10 and 30 min, taken on the primary so nothing is behind. MapCache daily | OK | Weekly schedule |
| 3.1 RTO | S 4 h, B 8 h, C 24 h, D 48 h, at the worst moment | SignalCore about 11 h at the end of a week, if the chain were whole | SignalCore 3 h 52 min at worst. All others well inside | OK | Restore time |
| 3.2 | Same limits for any point in 14 days; 24 h or 48 h for older | Not possible past the first broken log | Same files, same times | OK | Restore time |
| 3.3 | The age of the data counts | Met: logs come from the primaries | Met: still the primaries. Belvidere is up to 12.6 min behind at night and is not used for logs | OK | perf export |
| 4 | S, B, C: any point in 35 days. D: last two fulls | Files are purged at 35 days, so the oldest full may be missing for up to a week | Fulls and logs kept 35 days plus the gap between fulls. Complete from about 22 November, see Cutover | OK | Capacity |
| 5.1 | Each site can recover everything alone; logs at the other site within 30 min | By the numbers, logs wait behind the weekend fulls for up to three days | Full set made at each site. Logs have the circuit to themselves, minutes | OK | WAN |
| 5.2 | Newest full at one site no more than 24 h older than at the other | VoiceLog needs 31 h to cross | Both made within 24 h: SignalCore always, others at most 23 h apart (on the 1st of the month), usually under 5 h | OK | Calendar |
| 5.3 | Repositories at or under 85% | 68% and 61% | Rockford peaks at 84% on 5 December, then 74% to 80%. Belvidere at most 72% | OK | Capacity |
| 6.1 | Acknowledgement under 800 ms every hour; no stall over 5 s from maintenance | Over 4 s at 01:00 on weeknights; a stall of 6 to 18 s at 03:40 and again at 04:15 every night | No full where the boards are, storage under its limit every hour, images no longer touch SQL Server | OK | Load check |
| 6.2 | Manual mode is downtime | 2 h Saturday and 2 h Sunday | None | OK | Memo |
| 6.3 | Belvidere no more than 15 min behind from maintenance | Met, except during two of the trials | Fulls only at hours when the same load left it 1 to 6 min behind | OK | Load check |
| 7 | Checksums; one database per class restored each quarter; images weekly | September drill not done, moved to November. Images daily | Checksums on everything. Images stay daily, C: drive only. The November drill becomes the proof of this plan | OK | Cutover and tests |
| 8 | Job owners agree to moves; exceptions approved by the VP of Operations |   | Image jobs: Andre. Index maintenance: the DBA team. Exception for an unplanned server loss goes to Debra | Asked | Memo |
| How two clauses were read. 3.3: the interval is held under the limit with room for the backup itself. 5.2: whenever a new full is finished at one site, its partner at the other site must be finished within 24 hours; read any more strictly, no weekly backup could ever comply. Judith Lawson should … |   |   |   |   |   |

**Sheet: Server out**

| What the jobs do when a server is out or roles are swapped |   |   |   |   |   |
|---|---|---|---|---|---|
| Worked out by running the same rules as the procedure against each case. Not yet tried on real servers. |   |   |   |   |   |
| Case | Rockford set | Belvidere set | SignalCore worst restore, min | Within 4 h? | Remark |
| Normal | RKF-SQL02 | BEL-SQL03 | 232 | OK | Margin 8 minutes |
| Roles swapped, planned (patching, third Wednesday) | RKF-SQL01 takes over, 2 stripes, SignalCore 165 min | BEL-SQL03, no change | 233 | OK | Assumes Rockford patching starts after 22:00 and BEL-SQL03 after 23:00, when that night's SignalCore is done |
| Surprise swap in the middle of a full (as on 24 September, but at 20:40) | The running backup dies with the swap. RKF-SQL01 starts again within 10 minutes | BEL-SQL03, no change | 234 | OK | For about half an hour Belvidere's copy is 25 h newer than Rockford's |
| RKF-SQL02 out before 20:00 | BEL-SQL03 writes SignalCore across the WAN, about 8 h a night, then the smaller ones. Class C waits | BEL-SQL03 at 3 stripes instead of 4 | 256 | NO | First night only, between about 01:20 and 04:20. After that 231 |
| RKF-SQL02 out at 21:50, just before its full ends | As above, started when Belvidere's own set is done | As above | 266 | NO | The worst case: first night only, between about 01:20 and 07:50 |
| RKF-SQL01 out | Boards fail over to RKF-SQL02, which then runs no fulls. Otherwise as for RKF-SQL02 out | As above | 256 | NO | As above |
| BEL-SQL03 out | RKF-SQL02, no change | RKF-SQL02 writes them across the WAN after its own, about 8 h for SignalCore | 231 | OK | Storage stays under its limit. If Belvidere is out for more than a day, watch the log drives on the primaries: the log cannot be cleared until it has been sent |
| Rockford lost, Belvidere forced primary | None until a Rockford server is back | None: Belvidere now carries the boards | n/a | n/a | Logs go on, to bel-repo1. The check job reports the missing fulls |
| In every case log backups carry on at 4, 10 and 30 minutes on whichever server is primary. If the near repository cannot be reached they go to the other one. |   |   |   |   |   |
| The decision is made again before every database, every 10 minutes: who carries the boards, who answers, what is still due. Cover starts after a site has been without a server for 15 minutes. If two servers are up but cannot see each other, the worst that happens is that a full is made twice. |   |   |   |   |   |
| A brake checks every minute while a full is running. It stops the backup when log writes pass 5 ms at Rockford, or when Belvidere falls 10 minutes behind (14 during cover), waits 45 minutes and tries again. |   |   |   |   |   |

**Sheet: Cutover and tests**

| Jobs that move, cutover steps, tests |   |   |   |   |
|---|---|---|---|---|
| Jobs that have to move or change |   |   |   |   |
|   | Owner | What | When | Why |
| 1 | Andre Foster | Image jobs 31 and 32 (RKF-SQL01, RKF-SQL02): back to C: only, with SQL Server left alone, as job 33 is. In the export: guestProcessing off, sqlLogHandling leaveAlone, disks D and L excluded. Times can stay | Now, this week | They freeze all boards at 03:40 and 04:15, caused the failover on 24 September, and break the log chain every morning. Andre turned this on for audit request AR-2026-17, so Judith needs to know. DBSTD-014 section 7 says images are for the operating system |
| 2 | Andre Foster (please confirm owner) | Repository copy job: leave out \\sqlbak\\\_full at both sites | Before 2 Nov | Otherwise the fulls cross the WAN and hold up the logs. Without this the plan does not work |
| 3 | Andre Foster (please confirm owner) | Purge: keep \\\_full and \\\_log by database for the days on Weekly schedule. Hold every file written from 14 Oct to 2 Nov in the old folders for 43 days | Hold: before 18 Nov. Rest: before 2 Nov | A full must outlive the logs that need it |
| 4 | Hector Griffin's job, your team | SC-INDEX-MAINT set A: from Tue 21:00 to Sat 07:00. Set B: from Thu 21:00 to Sun 08:00 | From Sat 31 Oct | It is what made the 22 September trial bad. Each set also adds about 86 GB of log, which would push SignalCore over 4 h if it fell between two weekday fulls |
| 5 | Andre Foster | Patching, third Wednesday: start after 22:00 at Rockford, after 23:00 for BEL-SQL03 | From 18 Nov | So that the evening's SignalCore fulls are finished |
| Not moved: BILL-MONTHLY, RPT-ETL, CHECKDB-WEEKLY, image jobs 33 and 40. |   |   |   |   |
| Steps |   |   |   |   |
|   | Date | What | Who | How we know it worked |
| 1 | Tue 13 - Wed 14 Oct | Change image jobs 31 and 32 | Andre | No "I/O is frozen" in the error log at 03:40 and 04:15 next morning; no log backup to NUL in msdb |
| 2 | Wed 14 Oct 21:00 | After step 1, one copy-only full of SignalCore on RKF-SQL02, 2 stripes, then AccountMaster, ReceiverGateway and the class B three. Same as the good trial of 23 September. This starts a whole log chain again | DBA | Finished by about midnight, boards normal |
| 3 | By Wed 21 Oct | Install backup\_jobs\_new.sql on all three servers. It stays in report-only mode, so it is there to watch the patching swap that night | DBA | Section 7 of the script gives the right server for each role, before, during and after the swap |
| 4 | 19 - 30 Oct | Tests below. Purge, hold and copy job settings | DBA, Andre | Table below |
| 5 | Sat 31 Oct, Sun 1 Nov | Index maintenance at its new times. Last manual mode. The clocks go back on 1 Nov | DBA, floor | Ack normal during index maintenance |
| 6 | Mon 2 Nov, daytime | Go-live block in section 8 of the script on all three servers. First SignalCore full 20:00 | DBA | v\_Status shows a full at each site by 23:00 and logs within 4 minutes |
| 7 | Sat 7 - Sun 8 Nov | First fulls of SignalHistory, VoiceLog and DocVault. No manual mode | DBA, floor told | Calendar |
| 8 | Mon 9 Nov on | Hector back. November restore drill, SignalCore first | Hector, Judith | SignalCore under 4 h from a 2 file full |
| 9 | Wed 18 Nov | First patching swap with the jobs live | Andre, DBA | RKF-SQL01 takes the Rockford set on Thursday if roles are still swapped |
| 10 | About 22 Nov | 35 days of unbroken history for the first time since August | DBA |   |
| Tests, in report-only mode unless marked live |   |   |   |   |
|   | Test | How | Where | Pass |
| 1 | Script installs | Run it twice on a test instance, then on the three servers | All | No errors, nine BK2 jobs, all disabled |
| 2 | Servers see each other | usp\_RefreshPeers, then PeerState | All | Three rows, Reachable = 1, right roles. If not: login of the Agent account, or the provider line in section 5 |
| 3 | Who does what | fn\_SiteRunner for both sites, normal and during the 21 Oct swap | All | Never the server with the boards |
| 4 | Due list | fn\_DueFulls for dates on the Calendar sheet, also the 1st and 2nd | All | Same databases and times |
| 5 | Server out | Disable a linked server login for 20 minutes | All | Cover lists the missing set after 15 minutes, not before |
| 6 | One small full, live | usp\_BackupFull for Workforce | Both sites | File in \_full, not copied to the other site after an hour |
| 7 | Log backup, live | Run only together with disabling the old log job for that class | Primary | File in \_log, at the other site within 30 minutes |
| 8 | Brake, live | Set BrakeLogWriteMs to 0.1 during a small full, then put it back to 5 | RKF-SQL02 | Backup stops within two minutes and is due again |
| 9 | Belvidere lag reading | Compare the brake's last\_commit\_time figure with the usual lag monitor | BEL-SQL03 | Within a minute |
| 10 | Foreign backup alarm | usp\_Check after go-live on a morning | RKF-SQL01 | Silent if jobs 31 and 32 are right |
| 11 | Alerts | Put an Agent operator name in setting AlertOperator and run the script again | All | Failed job reaches a person |
| 12 | Restore script | Hector's drill script has to read the new folders and names | Drill | Restore list right first time |
| Commands for step 2 (RKF-SQL02) |   |   |   |   |
| BACKUP DATABASE SignalCore TO DISK = N'\\\\rkf-repo1\\sqlbak\\SignalCore\\FULL\_20261014\_2100\_1.bak', DISK = N'\\\\rkf-repo1\\sqlbak\\SignalCore\\FULL\_20261014\_2100\_2.bak' WITH COPY\_ONLY, COMPRESSION, CHECKSUM, FORMAT, INIT; |   |   |   |   |
| Then the same for AccountMaster, ReceiverGateway, DealerPortal, BillingGP and Workforce, one after another; the last one ends at about midnight. Do not run it on a Tuesday or Thursday evening while index maintenance is still there. |   |   |   |   |

**Sheet: Choices**

| What was weighed, and Hector's trials explained |   |   |
|---|---|---|
| Option | What speaks for it | Why it was not used, or what was kept |
| Send everything to Belvidere, 02:00, SECONDARY\_ONLY (Hector's idea) | One setting, little code, primaries left alone. Belvidere does have room at 21:00 to 24:00, and the plan uses that | 02:00 is the busiest hour for signals, not the quietest, and Belvidere is already 10 to 12 min behind then, so logs taken there would miss the 5 min limit. Differentials do not run on a secondary in SQL Server 2022. VoiceLog needs 31 h to cross to Rockford |
| Keep weekly full plus nightly differential | Small files | A differential has to run on the primary, at 300 MB/s on storage with under 100 to spare. Since 19 August they have also been worthless: each one is based on the image job's snapshot, not on our full |
| SignalCore full once a day, seven a week | Saves space | Each index maintenance set adds 86 GB of log. With it, restore takes about 4 h 20 min. Eight a week, with the extra one at the weekend between the two sets, keeps it under |
| SignalCore full every 12 hours | Restore under 3 h 30 min | Rockford would need 68 TB against a ceiling of 54.4. Files cannot be deleted before 35 days |
| SignalHistory, VoiceLog, DocVault every week or every two weeks | Shorter log chains | Weekly needs 68 TB, two-weekly 55 to 58 TB. Every four weeks fits, and restores in 14 h against 24 h |
| 3 stripes on RKF-SQL02 | 83 min instead of 116 for SignalCore; two trials were fine | Leaves 35 to 60 MB/s before trouble starts. 2 stripes leaves about 80 on an ordinary evening, and there is time |
| SignalCore from RKF-SQL02 at 1 stripe on billing evenings | Keeps one time of day | Goes over the limit when billing is at its height. 04:50 on the 1st and 2nd instead |
| Log backups on a secondary | Takes the last backup work off the boards' server | They already run on the primary without showing in the acknowledgement times: 350 to 470 ms. On the primary they need no agreement between servers |
| Hector's trials |   |   |
| Trial | Load on that array | What happened |
| Tue 22 Sep 21:00, RKF-SQL02, 2 stripes | 216 backup + 438 other = 654 MB/s. Index maintenance was running (Tue and Thu 21:00) | Log writes 38 ms, ack 1,990 ms |
| Wed 23 Sep 21:00, RKF-SQL02, 2 stripes | 214 + 233 = 447 | Log writes 2 ms, ack 345 ms. Same server and settings: the difference was index maintenance, not luck |
| Fri 25 Sep 21:00, RKF-SQL02, 4 stripes | 388 + 239 = 627 | Ack 1,239 ms |
| Mon 28 Sep 02:00, RKF-SQL02, 2 stripes | 214 + 404 = 618 | Ack 1,073 ms |
| Tue 29 Sep 22:30, BEL-SQL03, 8 stripes | 431 + 188 = 619 | Belvidere 33 min behind |
| Wed 30 Sep 21:30, RKF-SQL02, 3 stripes | 305 + 235 = 540 | Fine |
| Mon 5 Oct 22:30, BEL-SQL03, 4 stripes | 258 + 169 = 427 | Fine |
| Wed 7 Oct 22:00, RKF-SQL02, 3 stripes | 306 + 259 = 565 | Fine |
| Thu 8 Oct 09:30, BEL-SQL03, 4 stripes | 259 + 339 = 598 | Belvidere 23 min behind, dealer reports stale |
| RKF-SQL02 goes wrong above about 600 MB/s in total, BEL-SQL03 somewhere between 442 and 592. Boards slow down when RKF-SQL02 does because every signal is written there too before it is acknowledged. |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Yellow cells are typed in; the other sheets read them. Source beside each. |   |   |   |   |   |   |   |   |   |
| Databases |   |   |   |   |   |   |   |   |   |
| Database | Class | Used GB | Full file GB | Log GB a day, average | Log GB in the worst stretch | That stretch, days | Growth GB a day | Log file GB a day | Source |
| SignalCore | S | 1480 | 517.8 | 207.2 |   |   | 0.23 | 82.9 | msdb export; worst stretch is worked out on Restore time |
| AccountMaster | S | 340 | 102.1 | 21.2 | 110 | 5 | 0.02 | 8.5 | Inventory (used); msdb export 21 Sep-11 Oct |
| ReceiverGateway | S | 45 | 18 | 57.8 | 300.3 | 5 | 0.02 | 23.1 | Inventory (used); msdb export 21 Sep-11 Oct |
| DealerPortal | B | 260 | 91.2 | 11.4 | 93.8 | 8 | 0.02 | 4.6 | Inventory (used); msdb export 21 Sep-11 Oct |
| BillingGP | B | 210 | 59.2 | 10.2 | 120.3 | 8 | 0.02 | 4.1 | msdb export, stretch includes BILL-MONTHLY |
| Workforce | B | 35 | 11.5 | 1.6 | 13.4 | 8 | 0.02 | 0.6 | Inventory (used); msdb export 21 Sep-11 Oct |
| SignalHistory | C | 3900 | 1170.3 | 44.9 | 1257 | 28 | 1.5 | 18 | Inventory (used); msdb export 21 Sep-11 Oct |
| VoiceLog | C | 2300 | 2240.2 | 26.9 | 754 | 28 | 0.9 | 10.8 | Inventory (used); msdb export 21 Sep-11 Oct |
| DocVault | C | 1150 | 969.2 | 9.8 | 273 | 28 | 0.4 | 3.9 | Inventory (used); msdb export 21 Sep-11 Oct |
| DealerReports | D | 620 | 154.7 | 39.9 | 320.2 | 8 | 0.02 | 16 | Inventory (used); msdb export 21 Sep-11 Oct |
| Storage arrays, MB/s (all traffic, 95th percentile of one-minute samples) |   |   |   |   |   |   |   |   |   |
| Server | Highest hour with normal log writes | Lowest hour with trouble | Limit used here | Index maintenance adds | Supplier figure |   |   |   | What the trouble looked like |
| RKF-SQL01 | 910 | 1173 | 910 | 87 | 1600 |   |   |   | Diffs at 01:00: log writes 90 ms, acknowledgement over 4 seconds. One 5 ms hour at 916 on 1 October, when RKF-SQL02 was over its own limit |
| RKF-SQL02 | 586 | 601 | 570 | 202 | 1100 |   |   |   | Log writes 3 ms at 601, 10 ms at 610, 38 ms at 654. Boards wait for this server too, because it is the synchronous copy |
| BEL-SQL03 | 442 | 592 | 440 | 35 | 750 |   |   |   | Belvidere 22 to 33 minutes behind |
| Backup read speed by stripes, MB/s |   |   |   |   |   |   |   |   |   |
| Server | 1 | 2 | 3 | 4 | 8 |   |   |   | Source |
| RKF-SQL01 | 75 | 150 | 225 | 300 | 620 |   |   |   | 4 and 8 measured (nightly diffs, weekend fulls); 1 to 3 in proportion, not tried |
| RKF-SQL02 | 110 | 214 | 304 | 388 | 640 |   |   |   | Trials in the msdb export |
| BEL-SQL03 | 70 | 135 | 200 | 258 | 432 |   |   |   | Trials; 1 to 3 from Hector's table |
| Other figures |   |   |   |   |   |   |   |   |   |
| Figure | Value | Unit |   |   |   |   |   |   | Source |
| Restore speed, fulls | 11.7097 | GB/min |   |   |   |   |   |   | Drill RD-2026-2, scenario 1. The repository was the limit; scenarios 2 and 3 agree |
| Restore speed, logs | 2.7541 | GB/min |   |   |   |   |   |   | Drill, scenario 1; scenario 2 agrees |
| Fixed restore steps | 35 | min |   |   |   |   |   |   | Drill: 15 + 8 + 12; scenarios 2 and 3 had 34 and 35 |
| WAN backup class | 20 | MB/s |   |   |   |   |   |   | Inventory |
| WAN left for a cover backup | 17.5 | MB/s |   |   |   |   |   |   | 20 less the log files going the same way |
| rkf-repo1 usable | 64 | TB |   |   |   |   |   |   | Inventory |
| rkf-repo1 used 12 Oct | 43.6 | TB |   |   |   |   |   |   | Inventory |
| bel-repo1 usable | 72 | TB |   |   |   |   |   |   | Inventory |
| bel-repo1 used 12 Oct | 44.1 | TB |   |   |   |   |   |   | Inventory |
| Space ceiling | 0.85 |   |   |   |   |   |   |   | DBSTD-014 5.3 |
| Log in one index maintenance set | 86 | GB |   |   |   |   |   |   | SignalCore, Tue and Thu against Mon, Wed, Fri |
| Log backup read speed | 250 | MB/s |   |   |   |   |   |   | msdb export, log backups over 2 GB |

## memo\_debra\_willis.docx

[Open the file](output/memo_debra_willis.docx) · Word document, 39 KB

**To:** Debra Willis, VP Operations

**From:** Russell Davis, IT Director

**Date:** October 13, 2026

**Subject:** Ending manual mode and the slow boards

I am asking you to approve a new backup schedule, starting **Monday, November 2**. The last manual mode for backups would be early Sunday, November 1. After that the floor has no more paper cards for backups, no slow spell at 1:00, and no freezes at 3:40 and 4:15. It needs no new equipment, storage or software. There are three decisions for you on page 2.

#### One problem that cannot wait for November

While working on this we found that our recovery for the signal system has been broken since August 19. On that day the nightly images of our two Rockford servers were widened for an audit request. Since then the image job has thrown away a small piece of each database's history every morning, and recovery by the minute stops at that gap. If signal data were damaged or wrongly deleted today, we could lose up to a day of it. Our standard allows 5 minutes. The boards themselves and the live signals are not affected.

The fix is to set the image job back to what it was before August 19. It is a settings change and I am asking Andre Foster to make it this week. Judith Lawson has to know, because the change was made for the audit. It also ends the 3:40 and 4:15 freezes right away.

#### What caused Bruce's three problems, and what changes

| **What the floor sees**                                             | **Why**                                                                                           | **What changes**                                                                                                                  |
|---------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| **Manual mode, two hours on Saturday and Sunday nights**            | Full copies of the databases are made on the same server that runs the boards                     | They move to the second Rockford server and to Belvidere, in the evening and on weekend days, at a speed the boards do not notice |
| **Slow boards at 1:00 on weeknights, 10 to 15 minutes**             | Smaller nightly copies, on the same server, as the test signals come in                           | They are dropped. A daily full copy of the signal system replaces them                                                            |
| **Freezes at 3:40 and again at 4:15, 6 to 18 seconds, every night** | The server images, not the backups. One of these freezes also threw everybody out on September 24 | The images no longer touch the databases                                                                                          |

#### What the floor will see

- **This week:** the freezes stop, once the image job is changed.

- **Until November 1:** the slow spell at 1:00 and manual mode continue, on the weekends of October 17, 24 and 31.

- **From November 2:** nothing. Evening backups run from 8:00 p.m. to midnight on the other servers. If one ever starts to slow the boards, it is stopped by itself within about two minutes and tried again later.

- **Still the same:** on patching night, the third Wednesday, everyone is logged out for a moment when the boards move to the other server.

If the boards are slow after November 2, Bruce's team should call IT at once, at any hour. It should no longer be put down to backups.

#### If a server is out

The backup jobs look at the situation again every ten minutes and adapt without anyone stepping in. They never make full copies on the server running the boards.

| **What is out**                                              | **The boards**              | **The backups**                                                                                                                                                                                          |
|--------------------------------------------------------------|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Nothing, but the two Rockford servers have swapped roles** | Run on the other server     | The server without the boards takes over the copies                                                                                                                                                      |
| **Either Rockford server**                                   | Run on the one that is left | Belvidere makes Rockford's copies and sends them over the circuit between the sites. The signal system takes about 8 hours a night. The three largest databases wait, which the standard leaves room for |
| **Belvidere**                                                | No change                   | The second Rockford server makes both copies of everything but the three largest databases                                                                                                               |

#### Decisions for you

**1. Approve the new schedule from November 2.** I recommend it, on one condition: the new jobs have not been run on our servers yet. They will be tested from October 19. If the tests or Andre's changes are not finished by Friday, October 30, I would keep manual mode for another weekend and come back to you with a new date.

**2. Approve an exception for the first night after a Rockford server fails without warning.** The standard says the signal system can be restored within 4 hours. In normal running and on planned patching nights we meet that. On that one night, between about 1:20 and 8:00 a.m. at the latest, it could take up to 4 hours 30 minutes, and the two sites' copies could be up to 26 hours apart instead of 24. The only ways round it are making a copy on the server with the boards, which would slow them, or buying equipment. I recommend approving it until **June 30, 2027**.

**3. Approve an exception for where we are now.** Until the image job is fixed we could lose up to a day, and even after that we save signal history only every 15 minutes, not every 5, until the new schedule starts. Nor can we restore the signal system in 4 hours on every day of the week. The full 35 days of history will be back about November 22. I recommend approving it until **November 30, 2026**.

#### What you should know before you sign

The tightest figure is that 4 hour limit. At the worst moment of the day we calculate 3 hours 52 minutes, so 8 minutes to spare, based on the speeds in June's restore drill. The new copies are laid out a little differently from the ones used in June, so the November drill has to confirm it. As the database grows, the 8 minutes will be used up in about a year. We will need another answer before then, and I will bring you one by next summer.

Two other jobs move with this plan. Database tune-up work goes from Tuesday and Thursday evenings to Saturday and Sunday mornings between 7:00 and 10:00, when signal traffic is low. Patching at Rockford starts no earlier than 10:00 p.m. Month-end billing, dealer reports and the statement file for the printer stay as they are.

#### Approval

| 1\. New schedule from November 2                                    | ☐ Approved | ☐ Not approved |
|---------------------------------------------------------------------|------------|----------------|
| 2\. Exception, first night after a server failure, to June 30, 2027 | ☐ Approved | ☐ Not approved |
| 3\. Exception, present state, to November 30, 2026                  | ☐ Approved | ☐ Not approved |

Debra Willis \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
