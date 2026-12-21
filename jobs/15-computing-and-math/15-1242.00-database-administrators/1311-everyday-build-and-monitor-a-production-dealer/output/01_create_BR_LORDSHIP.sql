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
