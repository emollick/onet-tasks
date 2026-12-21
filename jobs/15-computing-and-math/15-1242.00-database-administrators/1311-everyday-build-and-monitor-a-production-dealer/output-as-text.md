# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_create\_BR\_LORDSHIP.sql

[Open the file](output/01_create_BR_LORDSHIP.sql) · SQL code, 14 KB

```
/* ---------------------------------------------------------------------------
   Change  : CR-2611-07
   Server  : ACFS-SQL03
   File    : 01_create_BR_LORDSHIP.sql
   Purpose : Creates the empty production database BR_LORDSHIP (Lordship Fuel
             & Burner Service) with its filegroups, files and options, then
             takes and verifies the first full backup. ACFS-DB-07 rev D and
             BurnRate 8.4.2 requirements.
   Order   : 1. 01_create_BR_LORDSHIP.sql      <- this file
             2. BurnRate_8.4.2_schema.sql      (D. Johnson)
             3. 02_monitoring_SQL03.sql
             4. 03_check_BR_LORDSHIP.sql
   Author  : M. Delgado
   Date    : 2026-11-17

   Run     : sqlcmd -S ACFS-SQL03 -E -b -i 01_create_BR_LORDSHIP.sql
             Needs sysadmin. Expect about a minute, plus up to three minutes
             if it has to wait for the log backup job (see section 2).

   It stops before changing anything if it is on another server, if
   BR_LORDSHIP already exists, or if a volume would end up under 25% free.

   If it stops AFTER creating the database (for example the backup fails), fix
   the cause, drop the still-empty database and run this file again:
       DROP DATABASE [BR_LORDSHIP];
   Do that only before the schema script and the data load have run.

   ---------------------------------------------------------------------------
   SIZING   DB-07 section 3, 36 months from the trial load of 12 Nov 2026
   ---------------------------------------------------------------------------
   1 GB = 1,024 MB = 131,072 pages of 8 KB.

   Filegroup   Trial      Trial  Month-36    Month-36  / 0.80   File size
               pages      GB     pages       GB        GB
   ---------   ---------  -----  ----------  --------  -------  ------------
   PRIMARY     not sized from the load (DB-07 section 2)        1 x 4 GB
   FG_DATA       530,262   4.05     728,913      5.56     6.95  1 x 7 GB
   FG_INDEX      168,764   1.29     236,917      1.81     2.26  1 x 3 GB
   FG_HIST       394,826   3.01     826,012      6.30     7.88  1 x 8 GB
   FG_DOC      9,416,182  71.84  17,139,640    130.77   163.46  3 x 55 GB
   Log         25% of (5.56 + 1.81) = 1.84 GB, under the 8 GB   1 x 8 GB
               minimum

   FG_DOC: 163.46 GB is over the 64 GB limit for one file. Two files would be
   81.73 GB each, still over. Three are 54.49 GB each, rounded up to 55 GB.

   Maximum size: 150% of initial for data files, four times initial for the log.

   Working by table. Pages are used_pages, all indexes of the table in that
   filegroup. Month-36 pages = trial pages x month-36 rows / trial rows.

   Table                     Trial    Month-36  Rows     Pages, trial -> month 36
                              rows        rows  from
   ---------------------  ----------  ----------  -------  ----------------------------
   ref (4 tables)             10,306      12,496  3 years  DATA      75 ->      89
   ops.Truck, ops.Driver         118         148  3 years  DATA       6 ->       8
   cust.Account               21,480      24,180  3 years  DATA   3,592 ->   4,044
                                                           INDEX    442 ->     498
   cust.Tank                  24,310      27,160  3 years  DATA   1,285 ->   1,436
                                                           INDEX    180 ->     201
   cust.PricePlan             39,600      58,800  3 years  DATA     994 ->   1,476
                                                           INDEX    114 ->     169
   ops.Delivery            1,104,600   1,392,600  3 years  DATA  58,368 ->  73,586
                                                           INDEX 16,432 ->  20,716
   ops.DeliveryLine        1,690,300   2,131,300  3 years  DATA  28,271 ->  35,647
                                                           INDEX  6,923 ->   8,729
   ops.DeliveryForecast    6,184,200  12,483,000  keep 24  DATA  68,174 -> 137,611
                                                           INDEX 27,695 ->  55,903
   ops.RouteStop           1,322,700   1,676,700  3 years  DATA  24,577 ->  31,155
                                                           INDEX  5,090 ->   6,452
   ops.ServiceCall           268,400     340,400  3 years  DATA  44,898 ->  56,942
                                                           INDEX  1,999 ->   2,535
   ops.ServicePart           711,900     900,900  3 years  DATA  12,533 ->  15,860
                                                           INDEX  1,824 ->   2,308
   fin.Invoice             1,521,800   1,923,800  3 years  DATA  49,246 ->  62,255
                                                           INDEX 15,227 ->  19,249
   fin.InvoiceLine         4,103,600   5,189,600  3 years  DATA  77,720 ->  98,288
                                                           INDEX 23,144 ->  29,269
   fin.Payment             1,893,500   2,406,500  3 years  DATA  43,174 ->  54,871
                                                           INDEX 16,529 ->  21,007
   fin.ArLedger            6,807,200   8,637,200  3 years  DATA 105,108 -> 133,364
                                                           INDEX 48,774 ->  61,886
   hist.TankReading       22,914,600  68,328,000  keep 24  HIST 135,108 -> 402,872
   hist.TruckPing         13,102,900  14,929,200  keep 13  HIST  53,667 ->  61,147
   hist.AuditLog           8,117,300  14,417,300  3 years  HIST 198,308 -> 352,219
   hist.KFactorHistory     1,098,200   1,386,200  3 years  HIST   7,743 ->   9,774
   doc.DocumentMeta          438,900     798,900  3 years  DATA  12,241 ->  22,281
                                                           INDEX  4,391 ->   7,993
   doc.DocumentImage         438,900     798,900  3 years  DOC 9,416,182 -> 17,139,640

   "3 years" = trial rows + 3 x new rows a year.
   "keep n"  = new rows a year x n / 12, used where it is the smaller figure.
   hist.AuditLog is kept 84 months, but that is 14,700,000 rows, more than
   three years' growth reaches, so the 3-year figure is the one used.

   Volumes (size and free from the 13 Nov 2026 inventory; minimum 25% free)
   Volume  Size    Free now  New files  Free after     If all files reach max
   ------  ------  --------  ---------  -------------  ----------------------
   D:      200 GB  189 GB     14 GB     175 GB, 87.5%  168.0 GB, 84.0%
   H:      400 GB  399 GB    173 GB     226 GB, 56.5%  139.5 GB, 34.9%
   L:       60 GB   57 GB      8 GB      49 GB, 81.7%   25.0 GB, 41.7%
   --------------------------------------------------------------------------- */

SET NOCOUNT ON;
SET QUOTED_IDENTIFIER ON;
SET ANSI_NULLS ON;
GO
USE [master];
GO

/* ---------------------------------------------------------------------------
   1. Checks. Nothing has changed yet. Any failure raises an error, which ends
      sqlcmd -b. NOEXEC also switches off every later batch, in case the file
      is ever run without -b.
   --------------------------------------------------------------------------- */
DECLARE @Server nvarchar(128) = CAST(SERVERPROPERTY('ServerName') AS nvarchar(128));

IF @Server <> N'ACFS-SQL03'
BEGIN
    RAISERROR(N'STOPPED, nothing changed: this is %s, not ACFS-SQL03.', 16, 1, @Server);
    SET NOEXEC ON;
END;

IF DB_ID(N'BR_LORDSHIP') IS NOT NULL
BEGIN
    RAISERROR(N'STOPPED, nothing changed: BR_LORDSHIP already exists on this server.', 16, 1);
    SET NOEXEC ON;
END;
GO

-- Free space needed = new files + 25 percent of the volume, both in MB.
-- Volume sizes are from the inventory: D: 200 GB, H: 400 GB, L: 60 GB.
DECLARE @Drive table (DriveLetter char(1) NOT NULL, FreeMB bigint NOT NULL);
DECLARE @Short nvarchar(400);

INSERT @Drive (DriveLetter, FreeMB)
EXEC master.dbo.xp_fixeddrives;

SELECT @Short = STRING_AGG(CONCAT(n.DriveLetter, N': needs ', n.NeedMB, N' MB free, has ', ISNULL(d.FreeMB, 0)), N'; ')
FROM (VALUES ('D', (4 + 7 + 3)  * 1024 + 200 * 1024 / 4),
             ('H', (8 + 3 * 55) * 1024 + 400 * 1024 / 4),
             ('L', 8            * 1024 +  60 * 1024 / 4)) AS n (DriveLetter, NeedMB)
LEFT JOIN @Drive AS d ON d.DriveLetter = n.DriveLetter
WHERE ISNULL(d.FreeMB, 0) < n.NeedMB;

IF @Short IS NOT NULL
BEGIN
    RAISERROR(N'STOPPED, nothing changed: not enough room. %s', 16, 1, @Short);
    SET NOEXEC ON;
END;
GO

/* ---------------------------------------------------------------------------
   2. Keep clear of the log backup job
      "ACFS Backup - Log" runs every 15 minutes and picks up every database not
      in SIMPLE. If it starts between CREATE DATABASE and the first full backup
      it fails on this database, because there is no full backup to build on.
      So do not start in the two minutes before a quarter hour or the minute
      after it.
      Two minutes: the files are created instantly (instant file initialization
      is on); only the 8 GB log has to be zeroed, which is seconds on NVMe.
      Assumes the job runs on :00, :15, :30 and :45.
   --------------------------------------------------------------------------- */
IF DATEPART(MINUTE, GETDATE()) % 15 IN (13, 14, 0)
    RAISERROR(N'Waiting for the quarter-hour log backup to go by. Up to 3 minutes.', 0, 1) WITH NOWAIT;

WHILE DATEPART(MINUTE, GETDATE()) % 15 IN (13, 14, 0)
    WAITFOR DELAY '00:00:05';   -- 5 seconds: only how often the clock is looked at
GO

/* ---------------------------------------------------------------------------
   3. Database, filegroups and files      DB-07 sections 1, 2 and 3
   --------------------------------------------------------------------------- */
RAISERROR(N'Creating BR_LORDSHIP...', 0, 1) WITH NOWAIT;

CREATE DATABASE [BR_LORDSHIP]
ON PRIMARY
    (NAME = N'BR_LORDSHIP_PRIMARY_01', FILENAME = N'D:\SQLData\BR_LORDSHIP_PRIMARY_01.mdf',
     SIZE = 4096 MB,  MAXSIZE = 6144 MB,  FILEGROWTH = 1024 MB),
FILEGROUP [FG_DATA]
    (NAME = N'BR_LORDSHIP_DATA_01', FILENAME = N'D:\SQLData\BR_LORDSHIP_DATA_01.ndf',
     SIZE = 7168 MB,  MAXSIZE = 10752 MB, FILEGROWTH = 1024 MB),
FILEGROUP [FG_INDEX]
    (NAME = N'BR_LORDSHIP_INDEX_01', FILENAME = N'D:\SQLData\BR_LORDSHIP_INDEX_01.ndf',
     SIZE = 3072 MB,  MAXSIZE = 4608 MB,  FILEGROWTH = 1024 MB),
FILEGROUP [FG_HIST]
    (NAME = N'BR_LORDSHIP_HIST_01', FILENAME = N'H:\SQLData\BR_LORDSHIP_HIST_01.ndf',
     SIZE = 8192 MB,  MAXSIZE = 12288 MB, FILEGROWTH = 1024 MB),
FILEGROUP [FG_DOC]
    (NAME = N'BR_LORDSHIP_DOC_01', FILENAME = N'H:\SQLData\BR_LORDSHIP_DOC_01.ndf',
     SIZE = 56320 MB, MAXSIZE = 84480 MB, FILEGROWTH = 2048 MB),
    (NAME = N'BR_LORDSHIP_DOC_02', FILENAME = N'H:\SQLData\BR_LORDSHIP_DOC_02.ndf',
     SIZE = 56320 MB, MAXSIZE = 84480 MB, FILEGROWTH = 2048 MB),
    (NAME = N'BR_LORDSHIP_DOC_03', FILENAME = N'H:\SQLData\BR_LORDSHIP_DOC_03.ndf',
     SIZE = 56320 MB, MAXSIZE = 84480 MB, FILEGROWTH = 2048 MB)
LOG ON
    (NAME = N'BR_LORDSHIP_LOG_01', FILENAME = N'L:\SQLLog\BR_LORDSHIP_LOG_01.ldf',
     SIZE = 8192 MB,  MAXSIZE = 32768 MB, FILEGROWTH = 1024 MB)
COLLATE SQL_Latin1_General_CP1_CI_AS;
GO

-- BurnRate 8.4.2 item 6 and DB-07 section 4: user objects go to FG_DATA by default.
ALTER DATABASE [BR_LORDSHIP] MODIFY FILEGROUP [FG_DATA] DEFAULT;

-- DB-07 section 3: a filegroup with more than one file grows them together.
ALTER DATABASE [BR_LORDSHIP] MODIFY FILEGROUP [FG_DOC] AUTOGROW_ALL_FILES;
GO

/* ---------------------------------------------------------------------------
   4. Options. All written out, nothing left to model.
   --------------------------------------------------------------------------- */
-- BurnRate 8.4.2 requirements, items 1, 3 and 5
ALTER DATABASE [BR_LORDSHIP] SET COMPATIBILITY_LEVEL = 150;     -- 8.4 is not tested at 160
ALTER DATABASE [BR_LORDSHIP] SET READ_COMMITTED_SNAPSHOT ON WITH ROLLBACK IMMEDIATE;
ALTER DATABASE [BR_LORDSHIP] SET ALLOW_SNAPSHOT_ISOLATION OFF;
ALTER DATABASE [BR_LORDSHIP] SET AUTO_CREATE_STATISTICS ON;
ALTER DATABASE [BR_LORDSHIP] SET AUTO_UPDATE_STATISTICS ON;
ALTER DATABASE [BR_LORDSHIP] SET AUTO_UPDATE_STATISTICS_ASYNC ON;

-- DB-07 section 4
ALTER DATABASE [BR_LORDSHIP] SET RECOVERY FULL;
ALTER DATABASE [BR_LORDSHIP] SET PAGE_VERIFY CHECKSUM;
ALTER DATABASE [BR_LORDSHIP] SET AUTO_CLOSE OFF;
ALTER DATABASE [BR_LORDSHIP] SET AUTO_SHRINK OFF;
ALTER DATABASE [BR_LORDSHIP] SET TARGET_RECOVERY_TIME = 60 SECONDS;
ALTER DATABASE [BR_LORDSHIP] SET DELAYED_DURABILITY = DISABLED;
ALTER DATABASE [BR_LORDSHIP] SET TRUSTWORTHY OFF;
ALTER DATABASE [BR_LORDSHIP] SET DB_CHAINING OFF;

ALTER DATABASE [BR_LORDSHIP] SET QUERY_STORE = ON
(
    OPERATION_MODE              = READ_WRITE,
    QUERY_CAPTURE_MODE          = AUTO,
    MAX_STORAGE_SIZE_MB         = 2048,
    CLEANUP_POLICY              = (STALE_QUERY_THRESHOLD_DAYS = 30),
    INTERVAL_LENGTH_MINUTES     = 60,
    DATA_FLUSH_INTERVAL_SECONDS = 900,      -- 15 minutes
    SIZE_BASED_CLEANUP_MODE     = AUTO,
    WAIT_STATS_CAPTURE_MODE     = ON
);

ALTER AUTHORIZATION ON DATABASE::[BR_LORDSHIP] TO [sa];
GO

-- BurnRate 8.4.2 requirements, items 1 and 4. These are set inside the database.
USE [BR_LORDSHIP];
GO
ALTER DATABASE SCOPED CONFIGURATION SET MAXDOP = 4;
ALTER DATABASE SCOPED CONFIGURATION SET LEGACY_CARDINALITY_ESTIMATION = OFF;
GO
USE [master];
GO

/* ---------------------------------------------------------------------------
   5. First full backup, then prove it can be read      DB-07 section 5
   --------------------------------------------------------------------------- */
DECLARE @File nvarchar(260) =
    N'B:\SQLBackup\BR_LORDSHIP_FULL_' + FORMAT(GETDATE(), 'yyyyMMdd_HHmm') + N'.bak';

RAISERROR(N'First full backup to %s', 0, 1, @File) WITH NOWAIT;

BACKUP DATABASE [BR_LORDSHIP]
    TO DISK = @File
    WITH COMPRESSION, CHECKSUM, INIT,
         NAME = N'BR_LORDSHIP first full backup, CR-2611-07';

RESTORE VERIFYONLY FROM DISK = @File WITH CHECKSUM;
GO

PRINT 'BR_LORDSHIP created, set and backed up. Next: BurnRate_8.4.2_schema.sql.';
GO
SET NOEXEC OFF;
GO
```

## 02\_monitoring\_SQL03.sql

[Open the file](output/02_monitoring_SQL03.sql) · SQL code, 64 KB

```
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

… (the rest is in the original file)
```

## 03\_check\_BR\_LORDSHIP.sql

[Open the file](output/03_check_BR_LORDSHIP.sql) · SQL code, 36 KB

```
/* ---------------------------------------------------------------------------
   Change  : CR-2611-07
   Server  : ACFS-SQL03
   File    : 03_check_BR_LORDSHIP.sql
   Purpose : Proves BR_LORDSHIP and the server monitoring match ACFS-DB-07
             rev D, the BurnRate 8.4.2 requirements and watch list rev 3.
             One row for each item: item, expected, actual, PASS or FAIL.
   Order   : 1. 01_create_BR_LORDSHIP.sql
             2. BurnRate_8.4.2_schema.sql      (D. Johnson)
             3. 02_monitoring_SQL03.sql
             4. 03_check_BR_LORDSHIP.sql      <- this file
   Author  : M. Delgado
   Date    : 2026-11-17

   Run     : sqlcmd -S ACFS-SQL03 -E -b -w 250 -i 03_check_BR_LORDSHIP.sql -o 03_check_BR_LORDSHIP.txt
             -w 250 keeps each row on one line. Needs sysadmin. Takes seconds.
             Run it within 10 minutes of 02, or any time once the jobs are on
             schedule.

   It changes nothing. It writes only to its own temporary tables.

   An item that is missing, or cannot be read, is a FAIL with the actual shown as
   "not found". The last line gives the number of items and of FAILs.

   File sizes are checked against the build. A FAIL there months from now means
   the file has grown.
   --------------------------------------------------------------------------- */

SET NOCOUNT ON;
SET QUOTED_IDENTIFIER ON;
SET ANSI_NULLS ON;
GO
USE [master];
GO
DROP TABLE IF EXISTS #Expected;
DROP TABLE IF EXISTS #Actual;
DROP TABLE IF EXISTS #Job;
DROP TABLE IF EXISTS #Answer;

CREATE TABLE #Expected (
    Seq       int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    Item      nvarchar(100) NOT NULL UNIQUE,
    Expected  nvarchar(200) NOT NULL);

-- Passed is filled only where the test is not "the same as expected", such as
-- "at least 25% free". Otherwise actual has to equal expected.
CREATE TABLE #Actual (
    Item      nvarchar(100) NOT NULL,
    Actual    nvarchar(400) NULL,
    Passed    bit NULL);
GO

/* ---------------------------------------------------------------------------
   1. What should be there
   --------------------------------------------------------------------------- */
INSERT #Expected (Item, Expected)
SELECT v.Item, v.Expected
FROM (VALUES
    -- Build: DB-07 sections 1 to 5
    ( 1, N'Server',                                  N'ACFS-SQL03'),
    ( 2, N'Database state',                          N'ONLINE, MULTI_USER, read-write'),
    ( 3, N'Owner',                                   N'sa'),
    ( 4, N'Recovery model',                          N'FULL'),
    ( 5, N'Page verify',                             N'CHECKSUM'),
    ( 6, N'Auto close',                              N'OFF'),
    ( 7, N'Auto shrink',                             N'OFF'),
    ( 8, N'Target recovery time',                    N'60 seconds'),
    ( 9, N'Delayed durability',                      N'DISABLED'),
    (10, N'Trustworthy',                             N'OFF'),
    (11, N'Cross-database chaining',                 N'OFF'),
    (12, N'Query Store state',                       N'READ_WRITE'),
    (13, N'Query Store capture',                     N'AUTO'),
    (14, N'Query Store size',                        N'2048 MB'),
    (15, N'Query Store keep',                        N'30 days'),
    (16, N'Query Store interval',                    N'60 minutes'),
    (17, N'Query Store flush',                       N'15 minutes'),
    (18, N'Query Store size-based cleanup',          N'AUTO'),
    (19, N'Query Store wait statistics',             N'ON'),
    (20, N'Files in the database',                   N'7 data, 1 log'),
    (21, N'BR_LORDSHIP_PRIMARY_01 place',            N'PRIMARY, D:\SQLData\BR_LORDSHIP_PRIMARY_01.mdf'),
    (22, N'BR_LORDSHIP_PRIMARY_01 size',             N'4096 MB, grows 1024 MB, maximum 6144 MB'),
    (23, N'BR_LORDSHIP_DATA_01 place',               N'FG_DATA, D:\SQLData\BR_LORDSHIP_DATA_01.ndf'),
    (24, N'BR_LORDSHIP_DATA_01 size',                N'7168 MB, grows 1024 MB, maximum 10752 MB'),
    (25, N'BR_LORDSHIP_INDEX_01 place',              N'FG_INDEX, D:\SQLData\BR_LORDSHIP_INDEX_01.ndf'),
    (26, N'BR_LORDSHIP_INDEX_01 size',               N'3072 MB, grows 1024 MB, maximum 4608 MB'),
    (27, N'BR_LORDSHIP_HIST_01 place',               N'FG_HIST, H:\SQLData\BR_LORDSHIP_HIST_01.ndf'),
    (28, N'BR_LORDSHIP_HIST_01 size',                N'8192 MB, grows 1024 MB, maximum 12288 MB'),
    (29, N'BR_LORDSHIP_DOC_01 place',                N'FG_DOC, H:\SQLData\BR_LORDSHIP_DOC_01.ndf'),
    (30, N'BR_LORDSHIP_DOC_01 size',                 N'56320 MB, grows 2048 MB, maximum 84480 MB'),
    (31, N'BR_LORDSHIP_DOC_02 place',                N'FG_DOC, H:\SQLData\BR_LORDSHIP_DOC_02.ndf'),
    (32, N'BR_LORDSHIP_DOC_02 size',                 N'56320 MB, grows 2048 MB, maximum 84480 MB'),
    (33, N'BR_LORDSHIP_DOC_03 place',                N'FG_DOC, H:\SQLData\BR_LORDSHIP_DOC_03.ndf'),
    (34, N'BR_LORDSHIP_DOC_03 size',                 N'56320 MB, grows 2048 MB, maximum 84480 MB'),
    (35, N'BR_LORDSHIP_LOG_01 place',                N'LOG, L:\SQLLog\BR_LORDSHIP_LOG_01.ldf'),
    (36, N'BR_LORDSHIP_LOG_01 size',                 N'8192 MB, grows 1024 MB, maximum 32768 MB'),
    (37, N'FG_DOC files grow together',              N'yes'),
    (38, N'Volume D: free',                          N'at least 25%'),
    (39, N'Volume H: free',                          N'at least 25%'),
    (40, N'Volume L: free',                          N'at least 25%'),
    (41, N'Volume B: free',                          N'at least 204800 MB (25% of 800 GB)'),
    (42, N'First full backup: file',                 N'B:\SQLBackup\BR_LORDSHIP_FULL_yyyymmdd_hhmm.bak'),
    (43, N'First full backup: compressed, checksum', N'yes, yes'),
    (44, N'Log backups have a full to build on',     N'yes'),
    -- BurnRate 8.4.2 requirements
    (50, N'8.4.2 item 1: compatibility level',       N'150'),
    (51, N'8.4.2 item 1: legacy cardinality estimator', N'OFF'),
    (52, N'8.4.2 item 2: collation',                 N'SQL_Latin1_General_CP1_CI_AS'),
    (53, N'8.4.2 item 3: read committed snapshot',   N'ON'),
    (54, N'8.4.2 item 3: snapshot isolation',        N'OFF'),
    (55, N'8.4.2 item 4: MAXDOP on the database',    N'4'),
    (56, N'8.4.2 item 5: auto create statistics',    N'ON'),
    (57, N'8.4.2 item 5: auto update statistics',    N'ON'),
    (58, N'8.4.2 item 5: update asynchronously',     N'ON'),
    (59, N'8.4.2 item 6: default filegroup',         N'FG_DATA'),
    (60, N'8.4.2 item 6: filegroups',                N'FG_DATA, FG_DOC, FG_HIST, FG_INDEX, PRIMARY'),
    -- Index counts are from BurnRate_8.4.2_schema.sql
    (61, N'8.4.2 schema version',                    N'8.4.2'),
    (62, N'8.4.2 item 6: indexes in FG_DATA',        N'20 clustered, 0 nonclustered'),
    (63, N'8.4.2 item 6: indexes in FG_INDEX',       N'0 clustered, 23 nonclustered'),
    (64, N'8.4.2 item 6: indexes in FG_HIST',        N'4 clustered, 3 nonclustered'),
    (65, N'8.4.2 item 6: indexes in FG_DOC',         N'1 clustered, 0 nonclustered'),
    (66, N'8.4.2 item 6: indexes in PRIMARY',        N'0 clustered, 0 nonclustered'),
    (67, N'8.4.2 item 6: hist indexes outside FG_HIST', N'0'),
    (68, N'8.4.2 item 6: FG_HIST not page compressed', N'0'),
    (69, N'8.4.2 item 6: scans stored in',           N'FG_DOC'),
    -- Monitoring: where it lives and who hears about it
    (100, N'Monitoring in DBAdmin, schema mon',      N'yes'),
    (101, N'Monitoring objects in BR_LORDSHIP',      N'0'),
    (102, N'Operator DBA Weekday',                   N'enabled, dba@ashcreekfuelsys.com'),
    (103, N'Operator DBA OnCall',                    N'enabled, oncall-page@ashcreekfuelsys.com'),
    (104, N'Test mail to DBA Weekday',               N'sent'),
    -- Limits: watch list columns E and F, and the numbers in its notes
    (110, N'M01 limit: Percent free',                N'warn 15, page 8, rule none'),
    (111, N'M02 limit: Percent free',                N'warn 20, page 10, rule none'),
    (112, N'M02 limit: Percent free, tempdb',        N'warn none, page none, rule none'),
    (113, N'M03 limit: Percent used',                N'warn 60, page 80, rule none'),
    (114, N'M04 limit: Seconds blocked',             N'warn 30, page 120, rule none'),
    (115, N'M05 limit: Data file read ms',           N'warn 20, page none, rule none'),
    (116, N'M05 limit: Log file write ms',           N'warn 5, page none, rule none'),
    (117, N'M05 limit: Least I/Os to alert',         N'warn none, page none, rule 500'),
    (118, N'M06 limit: Wait types kept',             N'warn none, page none, rule 20'),
    (119, N'M07 limit: Page life seconds',           N'warn 3000, page none, rule none'),
    (120, N'M07 limit: Grants pending',              N'warn 0, page none, rule none'),
    (121, N'M07 limit: Samples running',             N'warn none, page none, rule 3'),
    (122, N'M07 limit: Quiet minutes at restart',    N'warn none, page none, rule 60'),
    (123, N'M08 limit: Queries kept',                N'warn none, page none, rule 25'),
    (124, N'M09 limit: Full backup hours',           N'warn none, page 26, rule none'),
    (125, N'M09 limit: Log backup minutes',          N'warn none, page 30, rule none'),
    (126, N'M09 limit: New database minutes',        N'warn none, page none, rule 60'),
    (127, N'M10 limit: Minutes between pages',       N'warn none, page none, rule 15'),
    (128, N'ALL limit: Minutes before repeat',       N'warn none, page none, rule 60'),
    (129, N'Limits not on the watch list',           N'0'),
    -- Keep periods: watch list column G
    (130, N'M01 keep: FileSpace',                    N'25 months'),
    (131, N'M02 keep: VolumeSpace',                  N'25 months'),
    (132, N'M03 keep: LogUse',                       N'90 days'),
    (133, N'M04 keep: Blocking',                     N'90 days'),
    (134, N'M05 keep: DiskResponse',                 N'90 days'),
    (135, N'M06 keep: Waits',                        N'90 days'),
    (136, N'M07 keep: Memory',                       N'90 days'),
    (137, N'M08 keep: HeavyQuery',                   N'90 days'),
    (138, N'M09 keep: BackupAge',                    N'90 days'),
    (139, N'ALL keep: AlertLog',                     N'90 days'),
    -- Jobs: how often, what they run, set-up, and that they work
    (140, N'M04 job: Blocking, when',                N'every 1 minute'),
    (141, N'M04 job: Blocking, runs',                N'EXEC mon.CollectBlocking;'),
    (142, N'M04 job: Blocking, set-up',              N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (143, N'M04 job: Blocking, last run',            N'succeeded'),
    (144, N'M03 M07 job: Log and memory, when',      N'every 5 minutes'),
    (145, N'M03 M07 job: Log and memory, runs',      N'EXEC mon.RunBoth N''mon.CollectLogUse'', N''mon.CollectMemory'';'),
    (146, N'M03 M07 job: Log and memory, set-up',    N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (147, N'M03 M07 job: Log and memory, last run',  N'succeeded'),
    (148, N'M05 M06 job: Disk and waits, when',      N'every 15 minutes'),
    (149, N'M05 M06 job: Disk and waits, runs',      N'EXEC mon.RunBoth N''mon.CollectDiskResponse'', N''mon.CollectWaits'';'),
    (150, N'M05 M06 job: Disk and waits, set-up',    N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (151, N'M05 M06 job: Disk and waits, last run',  N'succeeded'),
    (152, N'M09 job: Backup age, when',              N'every 15 minutes'),
    (153, N'M09 job: Backup age, runs',              N'EXEC mon.CollectBackupAge;'),
    (154, N'M09 job: Backup age, set-up',            N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (155, N'M09 job: Backup age, last run',          N'succeeded'),
    (156, N'M01 M02 job: Space, when',               N'every 1 hour'),
    (157, N'M01 M02 job: Space, runs',               N'EXEC mon.RunBoth N''mon.CollectFileSpace'', N''mon.CollectVolumeSpace'';'),
    (158, N'M01 M02 job: Space, set-up',             N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (159, N'M01 M02 job: Space, last run',           N'succeeded'),
    (160, N'M08 job: Heaviest queries, when',        N'daily at 05:30'),
    (161, N'M08 job: Heaviest queries, runs',        N'EXEC mon.CollectHeavyQueries;'),
    (162, N'M08 job: Heaviest queries, set-up',      N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (163, N'M08 job: Heaviest queries, last run',    N'succeeded'),
    (164, N'Keep job: Purge, when',                  N'daily at 04:45'),
    (165, N'Keep job: Purge, runs',                  N'EXEC mon.PurgeHistory;'),
    (166, N'Keep job: Purge, set-up',                N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (167, N'Keep job: Purge, last run',              N'succeeded'),
    -- Collecting: nothing that should be sampled has been missed
    (170, N'M01 data files with no recent sample',   N'0'),
    (171, N'M02 volumes with no recent sample',      N'0'),
    (172, N'M02 volume T: marked as tempdb only',    N'yes'),
    (173, N'M03 databases with no recent sample',    N'0'),
    (174, N'M04 last good run',                      N'within 3 minutes'),
    (175, N'M05 files with no recent counters',      N'0'),
    (176, N'M06 wait types with recent counters',    N'at least 1'),
    (177, N'M07 last sample',                        N'within 10 minutes'),
    (178, N'M08 last good run',                      N'within 25 hours'),
    (179, N'M09 databases with no recent sample',    N'0'),
    -- M10: Agent alerts
    (180, N'M10 alert: error 823',                   N'enabled, 900 s between pages, mails DBA OnCall'),
    (181, N'M10 alert: error 824',                   N'enabled, 900 s between pages, mails DBA OnCall'),
    (182, N'M10 alert: error 825',                   N'enabled, 900 s between pages, mails DBA OnCall'),
    (183, N'M10 alert: error 9002',                  N'enabled, 900 s between pages, mails DBA OnCall'),
    (184, N'M10 alert: error 1101',                  N'enabled, 900 s between pages, mails DBA OnCall'),
    (185, N'M10 alert: error 1105',                  N'enabled, 900 s between pages, mails DBA OnCall'),
    (186, N'M10 alert: severity 19',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (187, N'M10 alert: severity 20',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (188, N'M10 alert: severity 21',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (189, N'M10 alert: severity 22',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (190, N'M10 alert: severity 23',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (191, N'M10 alert: severity 24',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (192, N'M10 alert: severity 25',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (193, N'M10 errors not written to the event log', N'none')      -- an Agent alert only sees what is logged
) AS v (Seq, Item, Expected)
ORDER BY v.Seq;
GO

/* ---------------------------------------------------------------------------
   2. What is there: the database
      Anything inside BR_LORDSHIP or schema mon is read through dynamic SQL, so
      that if it is missing the items come out as FAIL and the script carries on.
      COLLATE DATABASE_DEFAULT: some system views return text in a collation of
      their own, which cannot be mixed with other text without it.
   --------------------------------------------------------------------------- */
INSERT #Actual (Item, Actual)
VALUES (N'Server', CAST(SERVERPROPERTY('ServerName') AS nvarchar(128)));

INSERT #Actual (Item, Actual)
SELECT v.Item, v.Actual
FROM sys.databases AS d
CROSS APPLY (VALUES
    (N'Database state', CONCAT(d.state_desc COLLATE DATABASE_DEFAULT, N', ', d.user_access_desc COLLATE DATABASE_DEFAULT, CASE d.is_read_only WHEN 0 THEN N', read-write' ELSE N', read-only' END)),
    (N'Owner',                                          SUSER_SNAME(d.owner_sid) COLLATE DATABASE_DEFAULT),
    (N'Recovery model',                                 d.recovery_model_desc COLLATE DATABASE_DEFAULT),
    (N'Page verify',                                    d.page_verify_option_desc COLLATE DATABASE_DEFAULT),
    (N'Auto close',                                     CASE d.is_auto_close_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'Auto shrink',                                    CASE d.is_auto_shrink_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'Target recovery time',                           CONCAT(d.target_recovery_time_in_seconds, N' seconds')),
    (N'Delayed durability',                             d.delayed_durability_desc COLLATE DATABASE_DEFAULT),
    (N'Trustworthy',                                    CASE d.is_trustworthy_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'Cross-database chaining',                        CASE d.is_db_chaining_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'8.4.2 item 1: compatibility level',              CONVERT(nvarchar(10), d.compatibility_level)),
    (N'8.4.2 item 2: collation',                        d.collation_name COLLATE DATABASE_DEFAULT),
    (N'8.4.2 item 3: read committed snapshot',          CASE d.is_read_committed_snapshot_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'8.4.2 item 3: snapshot isolation',               d.snapshot_isolation_state_desc COLLATE DATABASE_DEFAULT),
    (N'8.4.2 item 5: auto create statistics',           CASE d.is_auto_create_stats_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'8.4.2 item 5: auto update statistics',           CASE d.is_auto_update_stats_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'8.4.2 item 5: update asynchronously',            CASE d.is_auto_update_stats_async_on WHEN 1 THEN N'ON' ELSE N'OFF' END)
) AS v (Item, Actual)
WHERE d.name = N'BR_LORDSHIP';
GO

BEGIN TRY
    INSERT #Actual (Item, Actual)
    EXEC (N'
    USE [BR_LORDSHIP];

    SELECT v.Item, v.Actual
    FROM sys.database_query_store_options AS q
    CROSS APPLY (VALUES
        (N''Query Store state'',              q.actual_state_desc COLLATE DATABASE_DEFAULT),
        (N''Query Store capture'',            q.query_capture_mode_desc COLLATE DATABASE_DEFAULT),
        (N''Query Store size'',               CONCAT(q.max_storage_size_mb, N'' MB'')),
        (N''Query Store keep'',               CONCAT(q.stale_query_threshold_days, N'' days'')),
        (N''Query Store interval'',           CONCAT(q.interval_length_minutes, N'' minutes'')),
        (N''Query Store flush'',              CONCAT(q.flush_interval_seconds / 60, N'' minutes'')),
        (N''Query Store size-based cleanup'', q.size_based_cleanup_mode_desc COLLATE DATABASE_DEFAULT),
        (N''Query Store wait statistics'',    q.wait_stats_capture_mode_desc COLLATE DATABASE_DEFAULT)
    ) AS v (Item, Actual);

    SELECT CASE c.name WHEN N''MAXDOP'' THEN N''8.4.2 item 4: MAXDOP on the database''
                       ELSE N''8.4.2 item 1: legacy cardinality estimator'' END,
           CASE WHEN c.name = N''MAXDOP'' THEN CONVERT(nvarchar(20), c.value)
                WHEN CONVERT(int, c.value) = 0 THEN N''OFF'' ELSE N''ON'' END
    FROM sys.database_scoped_configurations AS c
    WHERE c.name IN (N''MAXDOP'', N''LEGACY_CARDINALITY_ESTIMATION'');

    SELECT N''Files in the database'',
           CONCAT(SUM(CASE WHEN f.type = 0 THEN 1 ELSE 0 END), N'' data, '', SUM(CASE WHEN f.type = 1 THEN 1 ELSE 0 END), N'' log'')
    FROM sys.database_files AS f;

    SELECT CONCAT(f.name, N'' place''), CONCAT(ISNULL(g.name COLLATE DATABASE_DEFAULT, f.type_desc COLLATE DATABASE_DEFAULT), N'', '', f.physical_name COLLATE DATABASE_DEFAULT)
    FROM sys.database_files AS f
    LEFT JOIN sys.filegroups AS g ON g.data_space_id = f.data_space_id;

    -- 8 KB pages, 128 to the MB
    SELECT CONCAT(f.name, N'' size''),
           CONCAT(f.size / 128, N'' MB, grows '',
                  CASE f.is_percent_growth WHEN 1 THEN CONCAT(f.growth, N''%'') ELSE CONCAT(f.growth / 128, N'' MB'') END,
                  N'', maximum '', CASE f.max_size WHEN -1 THEN N''not set'' ELSE CONCAT(f.max_size / 128, N'' MB'') END)
    FROM sys.database_files AS f;

    SELECT N''FG_DOC files grow together'', CASE g.is_autogrow_all_files WHEN 1 THEN N''yes'' ELSE N''no'' END
    FROM sys.filegroups AS g WHERE g.name = N''FG_DOC'';

    SELECT N''8.4.2 item 6: default filegroup'', CONVERT(nvarchar(128), g.name)
    FROM sys.filegroups AS g WHERE g.is_default = 1;

    SELECT N''8.4.2 item 6: filegroups'', STRING_AGG(CONVERT(nvarchar(128), g.name), N'', '') WITHIN GROUP (ORDER BY g.name)
    FROM sys.filegroups AS g;

    -- index type 1 is clustered, 2 nonclustered; 0 would be a table with no
    -- clustered index, and is counted with the clustered ones
    SELECT CONCAT(N''8.4.2 item 6: indexes in '', g.name),
           CONCAT(SUM(CASE WHEN i.type IN (0, 1) THEN 1 ELSE 0 END), N'' clustered, '',
                  SUM(CASE WHEN i.type = 2 THEN 1 ELSE 0 END), N'' nonclustered'')
    FROM sys.filegroups AS g
    LEFT JOIN (SELECT x.type, x.data_space_id FROM sys.indexes AS x
               JOIN sys.tables AS t ON t.object_id = x.object_id AND t.is_ms_shipped = 0) AS i
           ON i.data_space_id = g.data_space_id
    GROUP BY g.name;

    SELECT N''8.4.2 item 6: scans stored in'', CONVERT(nvarchar(128), g.name)
    FROM sys.tables AS t
    JOIN sys.data_spaces AS g ON g.data_space_id = t.lob_data_space_id
    WHERE t.object_id = OBJECT_ID(N''doc.DocumentImage'');

    SELECT N''Monitoring objects in BR_LORDSHIP'', CONVERT(nvarchar(10), COUNT(*))
    FROM sys.objects AS o WHERE o.schema_id = SCHEMA_ID(N''mon'');
    ');
END TRY
BEGIN CATCH
    PRINT CONCAT('Database options and files could not be read: ', ERROR_MESSAGE());
END CATCH;
GO

-- These need the BurnRate schema to be in place.
BEGIN TRY
    INSERT #Actual (Item, Actual)
    EXEC (N'
    USE [BR_LORDSHIP];

    SELECT TOP (1) N''8.4.2 schema version'', CONVERT(nvarchar(12), s.VersionNo)
    FROM ref.SchemaVersion AS s ORDER BY s.AppliedAt DESC;

    -- With no hist tables at all these two return nothing, and so FAIL.
    SELECT N''8.4.2 item 6: hist indexes outside FG_HIST'',
           CONVERT(nvarchar(10), SUM(CASE WHEN g.name = N''FG_HIST'' THEN 0 ELSE 1 END))
    FROM sys.tables AS t
    JOIN sys.indexes AS i ON i.object_id = t.object_id
    JOIN sys.data_spaces AS g ON g.data_space_id = i.data_space_id
    WHERE t.schema_id = SCHEMA_ID(N''hist'');

    SELECT N''8.4.2 item 6: FG_HIST not page compressed'',
           CONVERT(nvarchar(10), SUM(CASE WHEN p.data_compression_desc = N''PAGE'' THEN 0 ELSE 1 END))
    FROM sys.indexes AS i
    JOIN sys.data_spaces AS g ON g.data_space_id = i.data_space_id AND g.name = N''FG_HIST''
    JOIN sys.partitions AS p ON p.object_id = i.object_id AND p.index_id = i.index_id;
    ');
END TRY
BEGIN CATCH
    PRINT CONCAT('BurnRate schema could not be read: ', ERROR_MESSAGE());
END CATCH;
GO

-- Volumes that hold the database files
INSERT #Actual (Item, Actual, Passed)
SELECT CONCAT(N'Volume ', LEFT(v.volume_mount_point, 2), N' free'),
       CONCAT(CONVERT(decimal(5,1), 100.0 * MIN(v.available_bytes) / MAX(v.total_bytes)), N'%'),
       CASE WHEN 100.0 * MIN(v.available_bytes) / MAX(v.total_bytes) >= 25 THEN 1 ELSE 0 END
FROM sys.master_files AS f
CROSS APPLY sys.dm_os_volume_stats(f.database_id, f.file_id) AS v
WHERE f.database_id = DB_ID(N'BR_LORDSHIP')
GROUP BY v.volume_mount_point;

-- B: holds no database file, so only its free space can be read. Its size, 800 GB,
-- is from the 13 Nov 2026 inventory.
DECLARE @Drive table (DriveLetter char(1) NOT NULL, FreeMB bigint NOT NULL);
INSERT @Drive (DriveLetter, FreeMB)
EXEC master.dbo.xp_fixeddrives;

INSERT #Actual (Item, Actual, Passed)
SELECT N'Volume B: free', CONCAT(FreeMB, N' MB'), CASE WHEN FreeMB >= 204800 THEN 1 ELSE 0 END
FROM @Drive WHERE DriveLetter = 'B';
GO

-- First full backup of this database, and the start of its log chain
INSERT #Actual (Item, Actual, Passed)
SELECT v.Item, v.Actual, v.Passed
FROM (SELECT TOP (1) m.physical_device_name, s.has_backup_checksums, s.backup_size, s.compressed_backup_size
      FROM sys.databases AS d
      JOIN msdb.dbo.backupset AS s ON s.database_name = d.name AND s.type = 'D' AND s.backup_finish_date >= d.create_date
      JOIN msdb.dbo.backupmediafamily AS m ON m.media_set_id = s.media_set_id
      WHERE d.name = N'BR_LORDSHIP'
      ORDER BY s.backup_finish_date, s.backup_set_id) AS b
CROSS APPLY (VALUES
    (N'First full backup: file', CONVERT(nvarchar(260), b.physical_device_name),
        CASE WHEN b.physical_device_name LIKE N'B:\SQLBackup\BR[_]LORDSHIP[_]FULL[_][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][_][0-9][0-9][0-9][0-9].bak'
             THEN 1 ELSE 0 END),
    (N'First full backup: compressed, checksum',
        CONCAT(CASE WHEN b.compressed_backup_size < b.backup_size THEN N'yes' ELSE N'no' END, N', ',
               CASE b.has_backup_checksums WHEN 1 THEN N'yes' ELSE N'no' END),
        CASE WHEN b.compressed_backup_size < b.backup_size AND b.has_backup_checksums = 1 THEN 1 ELSE 0 END)
) AS v (Item, Actual, Passed);

INSERT #Actual (Item, Actual)
SELECT N'Log backups have a full to build on', CASE WHEN r.last_log_backup_lsn IS NULL THEN N'no' ELSE N'yes' END
FROM sys.database_recovery_status AS r
WHERE r.database_id = DB_ID(N'BR_LORDSHIP');
GO

/* ---------------------------------------------------------------------------
   3. What is there: the monitoring
   --------------------------------------------------------------------------- */
INSERT #Actual (Item, Actual)
SELECT CONCAT(N'Operator ', o.name), CONCAT(CASE o.enabled WHEN 1 THEN N'enabled, ' ELSE N'disabled, ' END, o.email_address)
FROM msdb.dbo.sysoperators AS o
WHERE o.name IN (N'DBA Weekday', N'DBA OnCall');

INSERT #Actual (Item, Actual)
SELECT TOP (1) N'Test mail to DBA Weekday', m.sent_status
FROM msdb.dbo.sysmail_allitems AS m
WHERE m.subject LIKE N'%WARN TST TEST%'
ORDER BY m.mailitem_id DESC;

BEGIN TRY
    INSERT #Actual (Item, Actual)
    EXEC (N'
    USE [DBAdmin];

    SELECT N''Monitoring in DBAdmin, schema mon'', CASE WHEN SCHEMA_ID(N''mon'') IS NULL THEN N''no'' ELSE N''yes'' END;

    SELECT CONCAT(l.ItemNo, N'' limit: '', l.LimitName, CASE WHEN l.DatabaseName <> N''*'' THEN N'', '' + l.DatabaseName END),
           CONCAT(N''warn '',   ISNULL(CONVERT(nvarchar(20), CONVERT(float, l.WarnAt)),    N''none''),
                  N'', page '', ISNULL(CONVERT(nvarchar(20), CONVERT(float, l.PageAt)),    N''none''),
                  N'', rule '', ISNULL(CONVERT(nvarchar(20), CONVERT(float, l.RuleValue)), N''none''))
    FROM mon.Limit AS l;

    SELECT CONCAT(k.ItemNo, N'' keep: '', k.TableName), CONCAT(k.KeepFor, N'' '', k.KeepUnit)
    FROM mon.KeepPeriod AS k;

    -- Recent = the watch list interval plus 5 minutes for the job to start and finish.
    SELECT N''M01 data files with no recent sample'', CONVERT(nvarchar(10), COUNT(*))
    FROM sys.master_files AS f
    JOIN mon.UserDatabase AS d ON d.database_id = f.database_id
    WHERE f.type = 0
      AND NOT EXISTS (SELECT 1 FROM mon.FileSpace AS s
                      WHERE s.DatabaseName = d.name COLLATE DATABASE_DEFAULT AND s.FileId = f.file_id
                        AND s.SampledAt > DATEADD(MINUTE, -65, SYSDATETIMEOFFSET()));

    SELECT N''M02 volumes with no recent sample'', CONVERT(nvarchar(10), COUNT(DISTINCT v.volume_mount_point))
    FROM sys.master_files AS f
    CROSS APPLY sys.dm_os_volume_stats(f.database_id, f.file_id) AS v
    WHERE NOT EXISTS (SELECT 1 FROM mon.VolumeSpace AS s
                      WHERE s.Volume = v.volume_mount_point COLLATE DATABASE_DEFAULT
                        AND s.SampledAt > DATEADD(MINUTE, -65, SYSDATETIMEOFFSET()));

    SELECT TOP (1) N''M02 volume T: marked as tempdb only'', CASE s.OnlyHoldsTempdb WHEN 1 THEN N''yes'' ELSE N''no'' END
    FROM mon.VolumeSpace AS s WHERE s.Volume LIKE N''T:%'' ORDER BY s.SampledAt DESC;

    SELECT N''M03 databases with no recent sample'', CONVERT(nvarchar(10), COUNT(*))
    FROM mon.UserDatabase AS d
    WHERE NOT EXISTS (SELECT 1 FROM mon.LogUse AS s
                      WHERE s.DatabaseName = d.name COLLATE DATABASE_DEFAULT AND s.SampledAt > DATEADD(MINUTE, -10, SYSDATETIMEOFFSET()));

    SELECT N''M05 files with no recent counters'', CONVERT(nvarchar(10), COUNT(*))
    FROM sys.master_files AS f
    JOIN mon.UserDatabase AS d ON d.database_id = f.database_id
    WHERE f.type IN (0, 1)
      AND NOT EXISTS (SELECT 1 FROM mon.DiskLastSample AS s
                      WHERE s.DatabaseName = d.name COLLATE DATABASE_DEFAULT AND s.FileId = f.file_id
                        AND s.SampledAt > DATEADD(MINUTE, -20, SYSDATETIMEOFFSET()));

    SELECT N''M09 databases with no recent sample'', CONVERT(nvarchar(10), COUNT(*))
    FROM mon.UserDatabase AS d
    WHERE NOT EXISTS (SELECT 1 FROM mon.BackupAge AS s
                      WHERE s.DatabaseName = d.name COLLATE DATABASE_DEFAULT AND s.SampledAt > DATEADD(MINUTE, -20, SYSDATETIMEOFFSET()));
    ');

    INSERT #Actual (Item, Actual, Passed)
    EXEC (N'
    USE [DBAdmin];

    SELECT N''M06 wait types with recent counters'', CONVERT(nvarchar(10), COUNT(*)), CASE WHEN COUNT(*) > 0 THEN 1 ELSE 0 END
    FROM mon.WaitsLastSample AS s WHERE s.SampledAt > DATEADD(MINUTE, -20, SYSDATETIMEOFFSET());

    SELECT TOP (1) N''M07 last sample'', CONCAT(DATEDIFF(MINUTE, s.SampledAt, SYSDATETIMEOFFSET()), N'' minutes ago''),
           CASE WHEN DATEDIFF(MINUTE, s.SampledAt, SYSDATETIMEOFFSET()) <= 10 THEN 1 ELSE 0 END
    FROM mon.Memory AS s ORDER BY s.SampledAt DESC;
    ');
END TRY
BEGIN CATCH
    PRINT CONCAT('Monitoring tables could not be read: ', ERROR_MESSAGE());
END CATCH;

INSERT #Actual (Item, Actual)
SELECT N'Limits not on the watch list', CONVERT(nvarchar(10), COUNT(*))
FROM #Actual AS a
WHERE a.Item LIKE N'___ limit: %'
  AND NOT EXISTS (SELECT 1 FROM #Expected AS e WHERE e.Item = a.Item);
GO

-- Jobs
SELECT n.Label, j.job_id, j.enabled, SUSER_SNAME(j.owner_sid) AS OwnerName, c.name AS CategoryName,
       j.notify_level_email, o.name AS FailureOperator, st.command, st.database_name, sc.ScheduleText,
       h.run_status, g.LastGood
INTO #Job
FROM (VALUES
    (N'M04 job: Blocking',           N'ACFS Mon - Blocking'),
    (N'M03 M07 job: Log and memory', N'ACFS Mon - Log and memory'),
    (N'M05 M06 job: Disk and waits', N'ACFS Mon - Disk and waits'),
    (N'M09 job: Backup age',         N'ACFS Mon - Backup age'),
    (N'M01 M02 job: Space',          N'ACFS Mon - Space'),
    (N'M08 job: Heaviest queries',   N'ACFS Mon - Heaviest queries'),
    (N'Keep job: Purge',             N'ACFS Mon - Purge')
) AS n (Label, JobName)
JOIN msdb.dbo.sysjobs AS j ON j.name = n.JobName
LEFT JOIN msdb.dbo.syscategories AS c ON c.category_id = j.category_id
LEFT JOIN msdb.dbo.sysoperators AS o ON o.id = j.notify_email_operator_id
LEFT JOIN msdb.dbo.sysjobsteps AS st ON st.job_id = j.job_id AND st.step_id = 1
OUTER APPLY (SELECT STRING_AGG(CONVERT(nvarchar(200),
                        CASE WHEN s.enabled = 0 THEN N'schedule disabled'
                             WHEN s.freq_type <> 4 OR s.freq_interval <> 1 THEN N'not every day'
                             WHEN s.freq_subday_type = 4 THEN CONCAT(N'every ', s.freq_subday_interval, CASE s.freq_subday_interval WHEN 1 THEN N' minute' ELSE N' minutes' END)
                             WHEN s.freq_subday_type = 8 THEN CONCAT(N'every ', s.freq_subday_interval, CASE s.freq_subday_interval WHEN 1 THEN N' hour' ELSE N' hours' END)
                             -- active_start_time is hhmmss as a number
                             WHEN s.freq_subday_type = 1 THEN CONCAT(N'daily at ', RIGHT(CONCAT(N'0', s.active_start_time / 10000), 2), N':',
                                                                     RIGHT(CONCAT(N'0', s.active_start_time / 100 % 100), 2))
                             ELSE N'other' END), N' and ') AS ScheduleText
             FROM msdb.dbo.sysjobschedules AS js
             JOIN msdb.dbo.sysschedules AS s ON s.schedule_id = js.schedule_id
             WHERE js.job_id = j.job_id) AS sc
-- step 0 is the outcome of the whole job; run_status 1 is success
OUTER APPLY (SELECT TOP (1) x.run_status FROM msdb.dbo.sysjobhistory AS x
             WHERE x.job_id = j.job_id AND x.step_id = 0 ORDER BY x.instance_id DESC) AS h
OUTER APPLY (SELECT TOP (1) msdb.dbo.agent_datetime(x.run_date, x.run_time) AS LastGood FROM msdb.dbo.sysjobhistory AS x
             WHERE x.job_id = j.job_id AND x.step_id = 0 AND x.run_status = 1 ORDER BY x.instance_id DESC) AS g;

INSERT #Actual (Item, Actual)
SELECT CONCAT(j.Label, v.Part), v.Actual
FROM #Job AS j
CROSS APPLY (VALUES
    (N', when',     CASE j.enabled WHEN 1 THEN j.ScheduleText ELSE N'job disabled' END),
    (N', runs',     CASE j.database_name WHEN N'DBAdmin' THEN CONVERT(nvarchar(400), j.command) ELSE CONCAT(N'in database ', j.database_name) END),
    (N', set-up',   CONCAT(j.OwnerName, N', ', j.CategoryName, N', ',
                           CASE j.notify_level_email WHEN 2 THEN CONCAT(N'failure mail to ', j.FailureOperator) ELSE N'no failure mail' END)),
    (N', last run', CASE j.run_status WHEN 1 THEN N'succeeded' WHEN 0 THEN N'FAILED, see job history' WHEN 3 THEN N'cancelled' ELSE N'has not run' END)
) AS v (Part, Actual);

INSERT #Actual (Item, Actual, Passed)
SELECT v.Item, CONCAT(DATEDIFF(MINUTE, j.LastGood, GETDATE()), N' minutes ago'),
       CASE WHEN DATEDIFF(MINUTE, j.LastGood, GETDATE()) <= v.MostMinutes THEN 1 ELSE 0 END
FROM #Job AS j
JOIN (VALUES (N'M04 job: Blocking',         N'M04 last good run', 3),           -- every minute, plus two to spare
             (N'M08 job: Heaviest queries', N'M08 last good run', 25 * 60)      -- daily, plus an hour to spare
     ) AS v (Label, Item, MostMinutes) ON v.Label = j.Label
WHERE j.LastGood IS NOT NULL;
GO

-- Agent alerts
INSERT #Actual (Item, Actual)
SELECT CASE WHEN a.message_id > 0 THEN CONCAT(N'M10 alert: error ', a.message_id) ELSE CONCAT(N'M10 alert: severity ', a.severity) END,
       CONCAT(CASE a.enabled WHEN 1 THEN N'enabled, ' ELSE N'disabled, ' END, a.delay_between_responses, N' s between pages, ',
              CASE WHEN EXISTS (SELECT 1 FROM msdb.dbo.sysnotifications AS n
                                JOIN msdb.dbo.sysoperators AS o ON o.id = n.operator_id
                                WHERE n.alert_id = a.id AND o.name = N'DBA OnCall' AND n.notification_method & 1 = 1)      -- bit 1 is email
                   THEN N'mails DBA OnCall' ELSE N'does not mail DBA OnCall' END)
FROM msdb.dbo.sysalerts AS a
WHERE a.name LIKE N'ACFS Mon - %';

INSERT #Actual (Item, Actual)
SELECT N'M10 errors not written to the event log', ISNULL(STRING_AGG(CONVERT(nvarchar(10), m.message_id), N', '), N'none')
FROM sys.messages AS m
WHERE m.message_id IN (823, 824, 825, 1101, 1105, 9002)
  AND m.language_id = 1033          -- US English
  AND m.is_event_logged = 0;
GO

/* ---------------------------------------------------------------------------
   4. The answer
   --------------------------------------------------------------------------- */
SELECT e.Seq, e.Item, e.Expected, ISNULL(a.Actual, N'not found') AS Actual,
       CASE WHEN a.Passed = 1 OR (a.Passed IS NULL AND a.Actual = e.Expected) THEN 'PASS' ELSE 'FAIL' END AS Result
INTO #Answer
FROM #Expected AS e
OUTER APPLY (SELECT TOP (1) x.Actual, x.Passed FROM #Actual AS x WHERE x.Item = e.Item) AS a;

SELECT CONVERT(varchar(52), Item)     AS [Item],
       CONVERT(varchar(80), Expected) AS [Expected],
       CONVERT(varchar(80), Actual)   AS [Actual],
       Result                         AS [Result]
FROM #Answer
ORDER BY Seq;

DECLARE @Items int, @Fails int;
SELECT @Items = COUNT(*), @Fails = SUM(CASE WHEN Result = 'FAIL' THEN 1 ELSE 0 END) FROM #Answer;
PRINT CONCAT(@Items, ' items, ', @Fails, ' FAIL.');
GO
```
