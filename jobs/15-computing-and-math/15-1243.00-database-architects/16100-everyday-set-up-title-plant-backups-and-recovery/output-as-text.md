# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## WRP-SQL1\_backup\_setup.sql

[Open the file](output/WRP-SQL1_backup_setup.sql) · SQL code, 61 KB

```
/* =====================================================================================================
   WRP-SQL1_backup_setup.sql
   White River Title Plant, LLC.  Backup setup for WRP-SQL1 under Agreement MST-2027-014, Schedule C.

   Sets up everything Schedule C asks for on WRP-SQL1 and retires the four old backup jobs.
   Run on WRP-SQL1 only, on a Sunday between 08:00 and 18:00 (planned: Sunday, December 20, 2026).

   BEFORE YOU RUN IT
     1. In Bitwarden, collection "SQL", make two entries and generate a password of 20 to 64 characters in
        each. Use letters, digits and  - _ . !  only (quotes, spaces and $ upset sqlcmd).
            WRP-SQL1 master key
            WRP_BackupCert private key
     2. Sign in to WRP-SQL1 as WRP\jhunter, WRP\sfreeman or WRP\ahunt.

   HOW TO RUN IT  (Windows PowerShell, in the folder that holds this file; the passwords are asked for and
   are not shown, saved or put on a command line)

     $env:WRP_MASTERKEY_PW = [Net.NetworkCredential]::new("", (Read-Host "WRP-SQL1 master key" -AsSecureString)).Password
     $env:WRP_CERTKEY_PW   = [Net.NetworkCredential]::new("", (Read-Host "WRP_BackupCert private key" -AsSecureString)).Password
     sqlcmd -S WRP-SQL1 -E -C -I -b -i .\WRP-SQL1_backup_setup.sql -o .\setup_log.txt
     "Exit code $LASTEXITCODE (0 is good)";  Get-Content .\setup_log.txt
     Remove-Item Env:WRP_MASTERKEY_PW, Env:WRP_CERTKEY_PW

   The script takes a minute or two. It ends by starting the first check-and-full run (job WRP C4), which
   works on by itself for about 5 hours; its copies reach Fort Wayne about 3 hours later.

   RUNNING IT AGAIN is safe. Existing keys, records and backups are kept; procedures are refreshed; the jobs
   are rebuilt to the same definition; the first run is not repeated once every database has a good full.
   It declines to run while one of its own long jobs is running.

   IF IT STOPS WITH AN ERROR before section 8, the old jobs are still in place and nothing that runs has
   changed. Section 8 makes the change of jobs in one transaction. Correct the cause and run it again.

   WHERE EACH CLAUSE IS MET
     2.1  classes ................ section 4 (wrp.DatabaseClass); FULL recovery for Class A, section 8
     2.2  Second Site ............ a file counts only when copied_at is set (6.2, 7.1)
     3.1  native, Agent, no xp_cmdshell ... sections 1 and 8
     3.2  compressed, checksums, verified . 5.4 usp_BackupOne
     3.3  AES-256, key apart ..... section 2, 5.4
     3.4  weekly CHECKDB first ... 5.7 usp_WeeklyCheckAndFull
     3.5  file names ............. 5.4
     4.1  quiet hours ............ section 4 (wrp.ClosedPeriod), 5.2, 5.3, schedules in section 8
     4.2  logs at all hours ...... job WRP C1, every 5 minutes
     4.3  copies ................. jobs WRP C2 (logs) and WRP C6 (large files), kept separate; section 7
     5.1, 5.2, 5.3, 5.4  keeping and deleting ... 6.3 usp_DeletionList, section 7, 5.8 usp_MonthEndCopy
     6.1  failure e-mail ......... 5.1 usp_ReportFailure, and the notify setting on every job
     6.2  missing-backup e-mail .. 6.4 usp_Watch, job WRP C7, every 5 minutes

   FILES                B:\SQLBackup\WRP-SQL1\<database>\<FULL|DIFF|LOG|MONTHEND>\
                        \\FW-VAULT1\sqlvault\WRP-SQL1\<database>\<FULL|DIFF|LOG|MONTHEND>\
     Full and log       WRP-SQL1_PlantIndex_FULL_20261220_091204-0500.bak
     Differential       WRP-SQL1_PlantIndex_DIFF_20261221_223140-0500_on_20261220_091204-0500.bak
     The last part of the time is the offset from UTC. It keeps names unique and in order on the November
     night when the clock repeats an hour. "_on_" names the full a differential needs, so the chain can be
     read from the folder alone when WRP-SQL1 and its records are gone.

   RECORDS are kept in schema wrp inside msdb, not in a new database, because Schedule C puts every database
   on this server in a class and msdb is already backed up every night.
   ===================================================================================================== */
:on error exit
GO
SET NOCOUNT ON;
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO
/* Stop a run from plain SSMS, where the two passwords are never filled in. */
IF N'$(WRP_MASTERKEY_PW)' LIKE N'$[(]%' OR N'$(WRP_CERTKEY_PW)' LIKE N'$[(]%'
BEGIN
    RAISERROR(N'STOPPED: run this with sqlcmd as described at the top. Nothing was changed.', 16, 1);
    SET NOEXEC ON;
END;
GO

/* =====================================================================================================
   1.  CHECKS.  Nothing is changed in this section.
   ===================================================================================================== */
USE master;
GO
PRINT N'1. Checks';
DECLARE @problem nvarchar(2000) = N'', @path nvarchar(260);

IF CONVERT(nvarchar(128), SERVERPROPERTY('ServerName')) <> N'WRP-SQL1'
    SET @problem += N' This server is not WRP-SQL1.';
IF IS_SRVROLEMEMBER(N'sysadmin') <> 1
    SET @problem += N' You are not signed in as a sysadmin.';
IF LEN(N'$(WRP_MASTERKEY_PW)') < 20 OR LEN(N'$(WRP_CERTKEY_PW)') < 20
    SET @problem += N' Both passwords must be at least 20 characters.';

-- 3.1: xp_cmdshell stays off. This script does not touch it and will not proceed if somebody turned it on.
IF EXISTS (SELECT 1 FROM sys.configurations WHERE name = N'xp_cmdshell' AND CONVERT(int, value_in_use) <> 0)
    SET @problem += N' xp_cmdshell is on; Schedule C 3.1 requires it off.';

IF NOT EXISTS (SELECT 1 FROM sys.dm_server_services
               WHERE servicename LIKE N'SQL Server Agent%' AND status_desc = N'Running')
    SET @problem += N' SQL Server Agent is not running.';
IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysoperators WHERE name = N'WRP On-Call' AND enabled = 1)
    SET @problem += N' Agent operator WRP On-Call is missing or disabled.';
IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysmail_profile WHERE name = N'WRP Alerts')
    SET @problem += N' Database Mail profile WRP Alerts is missing.';

SELECT @problem += N' Database ' + v.name + N' is missing or not online.'
FROM (VALUES (N'PlantIndex'), (N'GeneralIndex'), (N'DocImages'), (N'OrderDesk'),
             (N'StarterFiles'), (N'ReportServer')) AS v(name)
WHERE NOT EXISTS (SELECT 1 FROM sys.databases AS d WHERE d.name = v.name AND d.state = 0);

-- The folders, seen through the SQL Server service account (WRP\svc_sqlengine).
DECLARE @seen TABLE (file_exists int, is_directory int, parent_exists int);
DECLARE folder_list CURSOR LOCAL FAST_FORWARD FOR
    SELECT p FROM (VALUES (N'B:\SQLBackup'), (N'\\FW-VAULT1\sqlvault'), (N'\\FW-VAULT1\sqlkeys$')) AS v(p);
OPEN folder_list;
FETCH NEXT FROM folder_list INTO @path;
WHILE @@FETCH_STATUS = 0
BEGIN
    DELETE @seen;
    INSERT @seen EXEC master.sys.xp_fileexist @path;
    IF NOT EXISTS (SELECT 1 FROM @seen WHERE is_directory = 1)
        SET @problem += N' Folder ' + @path + N' cannot be reached by the SQL Server service account.';
    FETCH NEXT FROM folder_list INTO @path;
END;
CLOSE folder_list;
DEALLOCATE folder_list;

-- On a second run: do not rebuild a job that is in the middle of hours of work.
SELECT @problem += N' Job ' + j.name + N' is running; run this script again when it has finished.'
FROM msdb.dbo.sysjobs AS j
JOIN msdb.dbo.sysjobactivity AS a ON a.job_id = j.job_id
WHERE a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
  AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL
  AND j.name IN (N'WRP C3 Nightly Backup', N'WRP C4 Weekly Check and Full', N'WRP C5 Month-End Copy',
                 N'WRP C6 Large Copy and Cleanup', N'WRP Nightly Full Backup', N'WRP CheckDB');

IF @problem <> N''
BEGIN
    SET @problem = N'STOPPED, nothing was changed.' + @problem;
    RAISERROR(N'%s', 16, 1, @problem);
END;
GO

/* =====================================================================================================
   2.  ENCRYPTION KEY  (3.3)
       The certificate encrypts every backup. It is exported to \\FW-VAULT1\sqlkeys$, which is at the Second
       Site on a different volume and share from the backup files. Without those two files and the password in
       Bitwarden no backup can be read, so do not delete any of them while a backup made with it is kept.
       EXPIRY_DATE is set on purpose: the default is one year, and SQL Server refuses to encrypt a backup
       with an expired certificate.
   ===================================================================================================== */
PRINT N'2. Encryption key';
IF NOT EXISTS (SELECT 1 FROM sys.symmetric_keys WHERE name = N'##MS_DatabaseMasterKey##')
    CREATE MASTER KEY ENCRYPTION BY PASSWORD = N'$(WRP_MASTERKEY_PW)';
GO
DECLARE @cer_there int, @pvk_there int, @cert_here bit = 0;
EXEC master.sys.xp_fileexist N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.cer', @cer_there OUTPUT;
EXEC master.sys.xp_fileexist N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.pvk', @pvk_there OUTPUT;
IF EXISTS (SELECT 1 FROM sys.certificates WHERE name = N'WRP_BackupCert') SET @cert_here = 1;

IF @cer_there <> @pvk_there
    RAISERROR(N'STOPPED: only one of WRP_BackupCert.cer and .pvk is in \\FW-VAULT1\sqlkeys$. Move it aside, then run again.', 16, 1);
ELSE IF @cert_here = 1 AND @cer_there = 1
    PRINT N'   Certificate and exported key are already in place.';
ELSE IF @cert_here = 0 AND @cer_there = 1
BEGIN   -- WRP-SQL1 has been rebuilt: take the same key back, do not make a second one.
    CREATE CERTIFICATE WRP_BackupCert
        FROM FILE = N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.cer'
        WITH PRIVATE KEY (FILE = N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.pvk',
                          DECRYPTION BY PASSWORD = N'$(WRP_CERTKEY_PW)');
    PRINT N'   Certificate restored from \\FW-VAULT1\sqlkeys$.';
END
ELSE
BEGIN
    IF @cert_here = 0
        CREATE CERTIFICATE WRP_BackupCert
            WITH SUBJECT = N'WRP-SQL1 backup encryption, Schedule C 3.3', EXPIRY_DATE = '20361231';
    BACKUP CERTIFICATE WRP_BackupCert
        TO FILE = N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.cer'
        WITH PRIVATE KEY (FILE = N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.pvk',
                          ENCRYPTION BY PASSWORD = N'$(WRP_CERTKEY_PW)');
    PRINT N'   Certificate exported to \\FW-VAULT1\sqlkeys$.';
END;
GO

/* =====================================================================================================
   3.  TABLES, in msdb, schema wrp
   ===================================================================================================== */
USE msdb;
GO
PRINT N'3. Tables';
IF SCHEMA_ID(N'wrp') IS NULL EXEC (N'CREATE SCHEMA wrp AUTHORIZATION dbo;');
GO
IF OBJECT_ID(N'wrp.DatabaseClass') IS NULL
CREATE TABLE wrp.DatabaseClass                      -- 2.1
(
    database_name sysname NOT NULL CONSTRAINT PK_wrp_DatabaseClass PRIMARY KEY,
    class         char(1) NOT NULL CONSTRAINT CK_wrp_class CHECK (class IN ('A', 'B', 'C', 'S')),  -- S = System
    run_order     int     NOT NULL,                 -- order in the weekly run
    checkdb_min   int     NOT NULL,                 -- minutes to allow, with margin; see section 4
    full_min      int     NOT NULL,                 -- full backup plus verification
    diff_min      int     NOT NULL                  -- differential plus verification
);
IF OBJECT_ID(N'wrp.ClosedPeriod') IS NULL
CREATE TABLE wrp.ClosedPeriod                       -- 4.1
(
    weekday_no int NOT NULL,                        -- 0 = Monday ... 6 = Sunday
    from_min   int NOT NULL,                        -- minutes after midnight
    to_min     int NOT NULL,
    reason     nvarchar(60) NOT NULL,
    CONSTRAINT PK_wrp_ClosedPeriod PRIMARY KEY (weekday_no, from_min)
);
IF OBJECT_ID(N'wrp.BackupFile') IS NULL
BEGIN
    CREATE TABLE wrp.BackupFile                     -- one row for each file: what was taken, verified, copied, deleted
    (
        file_id          int IDENTITY NOT NULL CONSTRAINT PK_wrp_BackupFile PRIMARY KEY,
        database_name    sysname       NOT NULL,
        kind             varchar(8)    NOT NULL CONSTRAINT CK_wrp_kind CHECK (kind IN ('FULL', 'DIFF', 'LOG', 'MONTHEND')),
        stamp            varchar(20)   NOT NULL,    -- the date and time in the file name
        month_end        date          NULL,        -- MONTHEND only: the month-end it stands for
        local_path       nvarchar(260) NOT NULL,
        vault_path       nvarchar(260) NOT NULL,
        started_at       datetimeoffset(0) NOT NULL,
        finished_at      datetimeoffset(0) NULL,
        checkpoint_lsn   numeric(25, 0) NULL,       -- ties a differential to its full
        size_bytes       bigint        NULL,
        checkdb_ok       bit           NULL,        -- FULL only: DBCC CHECKDB was clean just before it
        verified_at      datetimeoffset(0) NULL,    -- 3.2
        copied_at        datetimeoffset(0) NULL,    -- 2.2: at the Second Site, complete
        local_deleted_at datetimeoffset(0) NULL,
        vault_deleted_at datetimeoffset(0) NULL,
        error_text       nvarchar(2000) NULL
    );
    CREATE INDEX IX_wrp_BackupFile_db   ON wrp.BackupFile (database_name, kind, started_at);
    CREATE INDEX IX_wrp_BackupFile_copy ON wrp.BackupFile (copied_at, kind);
END;
IF OBJECT_ID(N'wrp.AlertState') IS NULL
CREATE TABLE wrp.AlertState                         -- 6.2: what the on-call operator has already been told
(
    alert_key nvarchar(200) NOT NULL CONSTRAINT PK_wrp_AlertState PRIMARY KEY,
    last_sent datetimeoffset(0) NOT NULL
);
IF OBJECT_ID(N'wrp.Setup') IS NULL
BEGIN
    CREATE TABLE wrp.Setup (first_run_at datetimeoffset(0) NOT NULL);
    INSERT wrp.Setup VALUES (SYSDATETIMEOFFSET());
END;
GO

/* =====================================================================================================
   4.  CLASSES (2.1) AND QUIET HOURS (4.1)
       Minutes allowed are the longest times measured up to 12/8/2026, scaled to each database's size, with
       room for encryption and a year's growth. They are used only to decide whether a piece of work still
       fits before the next closed period.
         CHECKDB, all user databases: longest run 2:11 for 1,246 GB, or 6.3 s per GB.
         Full backup, longest since 11/2: DocImages 43 min, PlantIndex 16, GeneralIndex 5, StarterFiles 4,
         OrderDesk 3. Verification is allowed the same time again.
   ===================================================================================================== */
PRINT N'4. Classes and quiet hours';
DELETE wrp.DatabaseClass;
INSERT wrp.DatabaseClass (database_name, class, run_order, checkdb_min, full_min, diff_min) VALUES
    (N'OrderDesk',          'A', 1,  10,  10, 10),  -- first, so that its log chain starts soonest on December 20
    (N'GeneralIndex',       'A', 2,  15,  20, 10),
    (N'PlantIndex',         'A', 3,  50,  50, 15),
    (N'StarterFiles',       'B', 4,  10,  15,  5),
    (N'ReportServer',       'B', 5,   3,   5,  3),
    (N'DocImages',          'A', 6, 100, 130, 10),  -- last and largest
    (N'master',             'S', 7,   0,   2,  0),  -- master cannot have a differential; all three get a nightly full
    (N'model',              'S', 8,   0,   2,  0),
    (N'msdb',               'S', 9,   0,   5,  0),
    (N'PlantStage',         'C', 0,   0,   0,  0),  -- Class C: no data backup; re-created empty
    (N'ReportServerTempDB', 'C', 0,   0,   0,  0);

DELETE wrp.ClosedPeriod;
INSERT wrp.ClosedPeriod (weekday_no, from_min, to_min, reason)
SELECT d, 390, 1110, N'Service hours 06:30-18:30' FROM (VALUES (0), (1), (2), (3), (4)) AS v(d)
UNION ALL
SELECT d, 1140, 1335, N'County load 19:00-22:15'  FROM (VALUES (0), (1), (2), (3), (4)) AS v(d)
UNION ALL SELECT 5, 450, 780, N'Service hours 07:30-13:00'
UNION ALL SELECT 6,  60, 240, N'Index maintenance 01:00-04:00';
GO

/* =====================================================================================================
   5.  TAKING BACKUPS
   ===================================================================================================== */
PRINT N'5. Backup procedures';
GO
/* ---- 5.1  E-mail the on-call operator as soon as something fails (6.1) ---- */
CREATE OR ALTER PROCEDURE wrp.usp_ReportFailure
    @What nvarchar(100), @DatabaseName nvarchar(128), @Detail nvarchar(max)
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @subject nvarchar(250) = LEFT(N'WRP-SQL1: ' + @What + N' ' + @DatabaseName, 250),
            @body nvarchar(max) = @What + N' ' + @DatabaseName + NCHAR(13) + NCHAR(10) + @Detail + NCHAR(13) + NCHAR(10)
                + N'Time: ' + CONVERT(nvarchar(40), SYSDATETIMEOFFSET()) + NCHAR(13) + NCHAR(10)
                + N'The first cause is in the SQL Server error log on WRP-SQL1 and in the job history (jobs WRP C1 to C7).';
    PRINT @body;
    BEGIN TRY
        EXEC msdb.dbo.sp_notify_operator @profile_name = N'WRP Alerts', @name = N'WRP On-Call',
             @subject = @subject, @body = @body;
    END TRY
    BEGIN CATCH     -- Mail is down. Leave a trace; the calling job still fails and is recorded.
        RAISERROR(N'WRP backup alert could not be mailed: %s', 10, 1, @subject) WITH LOG;
    END CATCH;
END;
GO
/* ---- 5.2  Is a job running now? ---- */
CREATE OR ALTER FUNCTION wrp.fn_JobRunning (@JobName sysname) RETURNS bit
AS
BEGIN
    RETURN CASE WHEN EXISTS
        (SELECT 1 FROM msdb.dbo.sysjobs AS j
         JOIN msdb.dbo.sysjobactivity AS a ON a.job_id = j.job_id
         WHERE j.name = @JobName
           AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
           AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
        THEN 1 ELSE 0 END;
END;
GO
/* Minutes from @At until the next closed period; 0 inside one. Does not depend on language or DATEFIRST:
   January 1, 1900 was a Monday. */
CREATE OR ALTER FUNCTION wrp.fn_MinutesFree (@At datetime) RETURNS int
AS
BEGIN
    DECLARE @next datetime;
    SELECT @next = MIN(CASE WHEN c.starts <= @At THEN @At ELSE c.starts END)
    FROM (SELECT DATEADD(minute, p.from_min, d.day0) AS starts, DATEADD(minute, p.to_min, d.day0) AS ends
          FROM (SELECT DATEADD(day, n.i, CONVERT(datetime, CONVERT(date, @At))) AS day0
                FROM (VALUES (0), (1), (2), (3)) AS n(i)) AS d
          JOIN wrp.ClosedPeriod AS p ON p.weekday_no = DATEDIFF(day, '19000101', d.day0) % 7) AS c
    WHERE c.ends > @At;
    RETURN DATEDIFF(minute, @At, @next);
END;
GO
/* ---- 5.3  Before each long piece of work: wait for the county load and index maintenance to end, then
            check that the work fits before the next closed period (4.1).  Returns 0 = go, 1 = do not start ---- */
CREATE OR ALTER PROCEDURE wrp.usp_WaitForTurn
    @What nvarchar(100), @DatabaseName sysname, @NeedMinutes int
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @free int = wrp.fn_MinutesFree(GETDATE()), @text nvarchar(400);
    WHILE @free >= @NeedMinutes
          AND (wrp.fn_JobRunning(N'WRP County Load') = 1 OR wrp.fn_JobRunning(N'WRP Index Maintenance') = 1)
    BEGIN
        WAITFOR DELAY '00:01:00';
        SET @free = wrp.fn_MinutesFree(GETDATE());
    END;
    IF @free >= @NeedMinutes RETURN 0;
    SET @text = CONCAT(N'Not started: it needs up to ', @NeedMinutes, N' minutes and ', @free,
                       N' are left before service hours, the county load or index maintenance (Schedule C 4.1). ',
                       N'Start the same job by hand in the next quiet period; it does only what is missing.');
    EXEC wrp.usp_ReportFailure @What, @DatabaseName, @text;
    RETURN 1;
END;
GO
/* ---- 5.4  Take one backup, record it and verify it (3.2, 3.3, 3.5).  Returns 0 = good, 1 = failed ---- */
CREATE OR ALTER PROCEDURE wrp.usp_BackupOne
    @DatabaseName sysname, @Kind varchar(8), @CheckDbOk bit = NULL, @BaseStamp varchar(20) = NULL, @MonthEnd date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @now datetimeoffset(0) = SYSDATETIMEOFFSET(), @clock datetime, @stamp varchar(20), @name nvarchar(128),
            @folder nvarchar(200), @local nvarchar(260), @vault nvarchar(260), @id int, @text nvarchar(2000), @what nvarchar(100);

    SET @clock = CONVERT(datetime, @now);                                    -- local time, as on the wall
    SET @stamp = CONVERT(char(8), @clock, 112) + '_' + REPLACE(CONVERT(char(8), @clock, 108), ':', '')
               + REPLACE(DATENAME(TZoffset, @now), ':', '');                 -- 20261220_091204-0500
    SET @name  = N'WRP-SQL1_' + @DatabaseName + N'_' + @Kind + N'_' + @stamp
               + CASE WHEN @Kind = 'DIFF' THEN N'_on_' + @BaseStamp ELSE N'' END
               + CASE WHEN @Kind = 'LOG' THEN N'.trn' ELSE N'.bak' END;
    SET @folder = N'\WRP-SQL1\' + @DatabaseName + N'\' + @Kind;
    SET @local = N'B:\SQLBackup' + @folder + N'\' + @name;
    SET @vault = N'\\FW-VAULT1\sqlvault' + @folder + N'\' + @name;
    SET @folder = N'B:\SQLBackup' + @folder;
    SET @what  = @Kind + N' backup failed:';

    INSERT wrp.BackupFile (database_name, kind, stamp, month_end, local_path, vault_path, started_at, checkdb_ok)
    VALUES (@DatabaseName, @Kind, @stamp, @MonthEnd, @local, @vault, @now, @CheckDbOk);
    SET @id = SCOPE_IDENTITY();

    BEGIN TRY
        EXEC master.sys.xp_create_subdir @folder;

        IF @Kind = 'FULL'
            BACKUP DATABASE @DatabaseName TO DISK = @local
            WITH FORMAT, INIT, COMPRESSION, CHECKSUM, NAME = @name,
                 ENCRYPTION (ALGORITHM = AES_256, SERVER CERTIFICATE = WRP_BackupCert);
        ELSE IF @Kind = 'DIFF'
            BACKUP DATABASE @DatabaseName TO DISK = @local
            WITH DIFFERENTIAL, FORMAT, INIT, COMPRESSION, CHECKSUM, NAME = @name,
                 ENCRYPTION (ALGORITHM = AES_256, SERVER CERTIFICATE = WRP_BackupCert);
        ELSE IF @Kind = 'MONTHEND'      -- COPY_ONLY: must not become the base of the week's differentials
            BACKUP DATABASE @DatabaseName TO DISK = @local
            WITH COPY_ONLY, FORMAT, INIT, COMPRESSION, CHECKSUM, NAME = @name,
                 ENCRYPTION (ALGORITHM = AES_256, SERVER CERTIFICATE = WRP_BackupCert);
        ELSE
            BACKUP LOG @DatabaseName TO DISK = @local
            WITH FORMAT, INIT, COMPRESSION, CHECKSUM, NAME = @name,
                 ENCRYPTION (ALGORITHM = AES_256, SERVER CERTIFICATE = WRP_BackupCert);

        UPDATE f
        SET finished_at = SYSDATETIMEOFFSET(), checkpoint_lsn = s.checkpoint_lsn, size_bytes = s.compressed_backup_size
        FROM wrp.BackupFile AS f
        OUTER APPLY (SELECT TOP (1) bs.checkpoint_lsn, bs.compressed_backup_size
                     FROM msdb.dbo.backupmediafamily AS mf
                     JOIN msdb.dbo.backupset AS bs ON bs.media_set_id = mf.media_set_id
                     WHERE mf.physical_device_name = @local
                     ORDER BY bs.backup_set_id DESC) AS s
        WHERE f.file_id = @id;

        IF @Kind <> 'LOG'               -- 3.2: every full and differential is verified after it is written
        BEGIN
            SET @what = @Kind + N' verification failed:';
            RESTORE VERIFYONLY FROM DISK = @local WITH CHECKSUM;
            UPDATE wrp.BackupFile SET verified_at = SYSDATETIMEOFFSET() WHERE file_id = @id;
        END;
        RETURN 0;
    END TRY
    BEGIN CATCH
        SET @text = LEFT(CONCAT(N'File: ', @local, N'. Error ', ERROR_NUMBER(), N': ', ERROR_MESSAGE()), 2000);
        UPDATE wrp.BackupFile SET error_text = @text WHERE file_id = @id;
        EXEC wrp.usp_ReportFailure @what, @DatabaseName, @text;
        RETURN 1;
    END CATCH;
END;
GO
/* ---- 5.5  Log backups, Class A (2.1: 15 minutes; 4.2: all hours).  Job WRP C1, every 5 minutes ---- */
CREATE OR ALTER PROCEDURE wrp.usp_LogBackups
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @db sysname, @model nvarchar(60), @chain numeric(25, 0), @rc int, @failed int = 0, @text nvarchar(400);

    -- If the server stopped between the end of a log backup and our note of it, the file is good and the chain
    -- needs it. SQL Server's own history knows: put our record right so that the file is copied and kept.
    IF EXISTS (SELECT 1 FROM wrp.BackupFile WHERE kind = 'LOG' AND finished_at IS NULL AND local_deleted_at IS NULL)
        UPDATE f SET finished_at = SYSDATETIMEOFFSET(), size_bytes = bs.compressed_backup_size, error_text = NULL
        FROM wrp.BackupFile AS f
        JOIN msdb.dbo.backupmediafamily AS mf ON mf.physical_device_name = f.local_path
        JOIN msdb.dbo.backupset AS bs ON bs.media_set_id = mf.media_set_id
        WHERE f.kind = 'LOG' AND f.finished_at IS NULL AND f.local_deleted_at IS NULL;

    DECLARE dbs CURSOR LOCAL STATIC FOR
        SELECT c.database_name, d.recovery_model_desc, r.last_log_backup_lsn
        FROM wrp.DatabaseClass AS c
        LEFT JOIN sys.databases AS d ON d.name = c.database_name
        LEFT JOIN sys.database_recovery_status AS r ON r.database_id = d.database_id
        WHERE c.class = 'A' ORDER BY c.run_order;
    OPEN dbs;
    FETCH NEXT FROM dbs INTO @db, @model, @chain;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        IF @model IS NULL OR @model <> N'FULL'
        BEGIN   -- BULK_LOGGED would allow log backups but not a restore to any point in time (5.1)
            SET @text = CONCAT(N'The recovery model is ', ISNULL(@model, N'unknown'), N'. Class A needs FULL. Set it back to FULL, ',
                               N'then start job WRP C3 Nightly Backup in the next quiet period.');
            EXEC wrp.usp_ReportFailure N'LOG backup failed:', @db, @text;
            SET @failed += 1;
        END
        ELSE IF @chain IS NULL
             AND NOT EXISTS (SELECT 1 FROM wrp.BackupFile WHERE database_name = @db AND kind = 'FULL' AND finished_at IS NOT NULL)
            PRINT @db + N': waiting for its first full backup.';     -- OrderDesk, for the first minutes on December 20
        ELSE
        BEGIN
            EXEC @rc = wrp.usp_BackupOne @db, 'LOG';
            SET @failed += @rc;
        END;
        FETCH NEXT FROM dbs INTO @db, @model, @chain;
    END;
    CLOSE dbs;
    DEALLOCATE dbs;

    -- 4.3: copied as soon as taken. If WRP C2 is already running it picks these files up itself.
    IF wrp.fn_JobRunning(N'WRP C2 Log Copy') = 0
    BEGIN TRY
        EXEC msdb.dbo.sp_start_job @job_name = N'WRP C2 Log Copy', @output_flag = 0;
    END TRY
    BEGIN CATCH
        PRINT N'WRP C2 Log Copy was already starting.';               -- it also runs on its own schedule
    END CATCH;

    IF @failed > 0 THROW 51001, N'At least one log backup failed; see the messages above.', 1;
END;
GO
/* ---- 5.6  Nightly: fulls of the system databases, differentials of Class B and A.  Job WRP C3, 22:30 daily.
            Sunday is included: the 26-hour limit would not hold from Sunday morning to Monday night. ---- */
CREATE OR ALTER PROCEDURE wrp.usp_NightlyBackup
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @db sysname, @class char(1), @need_full int, @need_diff int, @need int, @kind varchar(8),
            @base varchar(20), @rc int, @failed int = 0;

    -- Only one of WRP C3, C4 and C5 works at a time.
    EXEC @rc = sp_getapplock @Resource = N'wrp_heavy', @LockMode = 'Exclusive', @LockOwner = 'Session', @LockTimeout = 21600000;
    IF @rc < 0 THROW 51002, N'Another backup job has held on for six hours.', 1;

    DECLARE dbs CURSOR LOCAL STATIC FOR
        SELECT database_name, class, full_min, diff_min FROM wrp.DatabaseClass
        WHERE class IN ('S', 'B', 'A')
        ORDER BY CASE class WHEN 'S' THEN 1 WHEN 'B' THEN 2 ELSE 3 END, run_order;
    OPEN dbs;
    FETCH NEXT FROM dbs INTO @db, @class, @need_full, @need_diff;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SELECT @kind = 'FULL', @need = @need_full, @base = NULL;
        IF @class <> 'S'
        BEGIN
            -- A differential is of use only if the full it rests on is one of ours and was verified.
            SELECT TOP (1) @base = f.stamp
            FROM sys.master_files AS m
            JOIN wrp.BackupFile AS f ON f.checkpoint_lsn = m.differential_base_lsn
            WHERE m.database_id = DB_ID(@db) AND m.file_id = 1
              AND f.database_name = @db AND f.kind = 'FULL' AND f.verified_at IS NOT NULL
            ORDER BY f.started_at DESC;
            IF @base IS NOT NULL
                SELECT @kind = 'DIFF', @need = @need_diff;
            ELSE
                EXEC wrp.usp_ReportFailure N'Differential replaced by a full:', @db,
                     N'No good full of ours is the base: either the weekly full failed or somebody took a full without COPY_ONLY. A new full is being taken now. No other action is needed.';
        END;
        EXEC @rc = wrp.usp_WaitForTurn N'Nightly backup', @db, @need;
        IF @rc = 0 EXEC @rc = wrp.usp_BackupOne @DatabaseName = @db, @Kind = @kind, @BaseStamp = @base;
        SET @failed += @rc;
        FETCH NEXT FROM dbs INTO @db, @class, @need_full, @need_diff;
    END;
    CLOSE dbs;
    DEALLOCATE dbs;
    EXEC sp_releaseapplock @Resource = N'wrp_heavy', @LockOwner = 'Session';
    IF @failed > 0 THROW 51003, N'At least one nightly backup failed; see the messages above.', 1;
END;
GO
/* ---- 5.7  Weekly: DBCC CHECKDB, then the full, one database after another (3.4).  Job WRP C4, Sunday 04:15.
            After index maintenance on purpose: a full taken before it would leave about 135 GB of rebuilt
            pages in every differential of the week. Databases already done since Sunday 00:00 are skipped,
            so the job can be started again by hand after a failure. ---- */
CREATE OR ALTER PROCEDURE wrp.usp_WeeklyCheckAndFull
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @db sysname, @need_check int, @need_full int, @rc int, @ok bit, @began datetime, @text nvarchar(2000), @failed int = 0,
            @week date = DATEADD(day, -((DATEDIFF(day, '19000101', GETDATE()) + 1) % 7), CONVERT(date, GETDATE()));  -- latest Sunday

    EXEC @rc = sp_getapplock @Resource = N'wrp_heavy', @LockMode = 'Exclusive', @LockOwner = 'Session', @LockTimeout = 21600000;
    IF @rc < 0 THROW 51002, N'Another backup job has held on for six hours.', 1;

    DECLARE dbs CURSOR LOCAL STATIC FOR
        SELECT c.database_name, c.checkdb_min, c.full_min FROM wrp.DatabaseClass AS c
        WHERE c.class IN ('A', 'B')
          AND NOT EXISTS (SELECT 1 FROM wrp.BackupFile AS f
                          WHERE f.database_name = c.database_name AND f.kind = 'FULL' AND f.checkdb_ok = 1
                            AND f.verified_at IS NOT NULL AND CONVERT(date, f.started_at) >= @week)
        ORDER BY c.run_order;
    OPEN dbs;
    FETCH NEXT FROM dbs INTO @db, @need_check, @need_full;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SET @ok = 0;
        EXEC @rc = wrp.usp_WaitForTurn N'Weekly DBCC CHECKDB', @db, @need_check;
        IF @rc = 0
        BEGIN
            SELECT @began = GETDATE(), @text = N'';
            BEGIN TRY
                DBCC CHECKDB (@db) WITH NO_INFOMSGS, ALL_ERRORMSGS;
            END TRY
            BEGIN CATCH
                SET @text = CONCAT(N'Error ', ERROR_NUMBER(), N': ', ERROR_MESSAGE());
            END CATCH;
            -- SQL Server moves this date only after a clean, complete CHECKDB. It is the test, not the absence of an error.
            IF @text = N'' AND CONVERT(datetime, DATABASEPROPERTYEX(@db, 'LastGoodCheckDbTime')) >= DATEADD(second, -2, @began)
                SET @ok = 1;
            ELSE
            BEGIN
                SET @text = LEFT(N'DBCC CHECKDB did not end clean. ' + @text
                          + N' A full is still taken, and no older full is deleted until a clean one is 14 days old. Call the database architect.', 2000);
                EXEC wrp.usp_ReportFailure N'DBCC CHECKDB failed:', @db, @text;
            END;
        END;
        IF @ok = 0 SET @failed += 1;

        EXEC @rc = wrp.usp_WaitForTurn N'Weekly full backup', @db, @need_full;
        IF @rc = 0 EXEC @rc = wrp.usp_BackupOne @DatabaseName = @db, @Kind = 'FULL', @CheckDbOk = @ok;
        SET @failed += @rc;
        FETCH NEXT FROM dbs INTO @db, @need_check, @need_full;
    END;
    CLOSE dbs;
    DEALLOCATE dbs;
    EXEC sp_releaseapplock @Resource = N'wrp_heavy', @LockOwner = 'Session';
    IF @failed > 0 THROW 51004, N'At least one weekly check or full failed; see the messages above.', 1;
END;
GO
/* ---- 5.8  Month-End Copy (5.3).  Job WRP C5: last day of the month at 22:45, after the county load.
            When the last day is a Saturday there is no load, and index maintenance begins at 01:00, so a second
            schedule starts it at 14:00 on Saturdays; on other Saturdays it ends at once.
            The file is written and verified on B:, copied to the Vault by WRP C6, then deleted from B:.
            To catch up a missed copy, in a quiet period:
                EXEC msdb.wrp.usp_MonthEndCopy @ForDate = '20270131';     -- the month-end that was missed ---- */
CREATE OR ALTER PROCEDURE wrp.usp_MonthEndCopy
    @ForDate date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @db sysname, @need int, @rc int, @failed int = 0, @today date = CONVERT(date, GETDATE());
    IF @ForDate IS NULL
    BEGIN
        IF @today <> EOMONTH(@today) RETURN;
        SET @ForDate = @today;
    END;
    IF @ForDate <> EOMONTH(@ForDate) OR @ForDate > @today
        THROW 51005, N'@ForDate must be the last day of a month and not in the future.', 1;

    EXEC @rc = sp_getapplock @Resource = N'wrp_heavy', @LockMode = 'Exclusive', @LockOwner = 'Session', @LockTimeout = 21600000;
    IF @rc < 0 THROW 51002, N'Another backup job has held on for six hours.', 1;

    DECLARE dbs CURSOR LOCAL STATIC FOR
        SELECT c.database_name, c.full_min FROM wrp.DatabaseClass AS c
        WHERE c.class IN ('A', 'B')
          AND NOT EXISTS (SELECT 1 FROM wrp.BackupFile AS f WHERE f.database_name = c.database_name
                            AND f.kind = 'MONTHEND' AND f.month_end = @ForDate AND f.verified_at IS NOT NULL)
        ORDER BY c.run_order;
    OPEN dbs;
    FETCH NEXT FROM dbs INTO @db, @need;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        EXEC @rc = wrp.usp_WaitForTurn N'Month-End Copy', @db, @need;
        IF @rc = 0 EXEC @rc = wrp.usp_BackupOne @DatabaseName = @db, @Kind = 'MONTHEND', @MonthEnd = @ForDate;
        SET @failed += @rc;
        FETCH NEXT FROM dbs INTO @db, @need;
    END;
    CLOSE dbs;
    DEALLOCATE dbs;
    EXEC sp_releaseapplock @Resource = N'wrp_heavy', @LockOwner = 'Session';
    IF @failed > 0 THROW 51006, N'At least one Month-End Copy failed; see the messages above.', 1;
END;
GO

/* =====================================================================================================
   6.  COPYING, DELETING AND WATCHING: the decisions.  (Section 7 moves and deletes the files.)
   ===================================================================================================== */
PRINT N'6. Copy, deletion and watch procedures';
GO
/* ---- 6.1  The next file to copy.  Queue LOG: logs, oldest first.  Queue LARGE: everything else once
            verified; system and Class B first, then differentials, fulls, month-ends, smallest first ---- */
CREATE OR ALTER PROCEDURE wrp.usp_NextCopy
    @Queue varchar(8), @Skip nvarchar(max) = N'0'
AS
BEGIN
    SET NOCOUNT ON;
    SELECT TOP (1) f.file_id, f.local_path, f.vault_path
    FROM wrp.BackupFile AS f
    JOIN wrp.DatabaseClass AS c ON c.database_name = f.database_name
    WHERE f.copied_at IS NULL AND f.finished_at IS NOT NULL AND f.error_text IS NULL AND f.local_deleted_at IS NULL
      AND (   (@Queue = 'LOG'   AND f.kind =  'LOG')
           OR (@Queue = 'LARGE' AND f.kind <> 'LOG' AND f.verified_at IS NOT NULL))
      AND f.file_id NOT IN (SELECT CONVERT(int, value) FROM STRING_SPLIT(@Skip, N','))
    ORDER BY CASE WHEN f.kind = 'LOG' THEN 0 WHEN c.class <> 'A' THEN 1 ELSE 2 END,
             CASE f.kind WHEN 'LOG' THEN 0 WHEN 'DIFF' THEN 1 WHEN 'FULL' THEN 2 ELSE 3 END,
             CASE WHEN f.kind = 'LOG' THEN f.file_id ELSE f.size_bytes END;
END;
GO
/* ---- 6.2  The file is whole and in its final folder at the Second Site (2.2) ---- */
CREATE OR ALTER PROCEDURE wrp.usp_MarkCopied @FileId int
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE wrp.BackupFile SET copied_at = SYSDATETIMEOFFSET() WHERE file_id = @FileId;
END;
GO
/* ---- 6.3  Files no longer needed (5.1 to 5.4).
            For each database and each site, find the newest clean, verified full that is at least 14 days old.
            It can start a restore to any moment of the last 14 days. Everything finished before it began may
            go; it and everything after it stays. That is 14 to 21 days of files, and at most four fulls.
            The rule looks at what exists, not at file dates alone: if fulls stop, deleting stops.
            First Site files are never deleted before they are at the Second Site.
            Month-End Copies leave B: once at the Vault, and leave the Vault after 13 months. ---- */
CREATE OR ALTER PROCEDURE wrp.usp_DeletionList
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @now datetimeoffset(0) = SYSDATETIMEOFFSET();

    DELETE wrp.BackupFile                           -- keep the record table small: rows whose files are long gone
    WHERE local_deleted_at < DATEADD(day, -60, @now)
      AND (vault_deleted_at < DATEADD(day, -60, @now) OR (copied_at IS NULL AND error_text IS NOT NULL));

    WITH good_full AS
    (
        SELECT f.database_name, f.started_at, f.copied_at, f.local_deleted_at, f.vault_deleted_at
        FROM wrp.BackupFile AS f
        JOIN wrp.DatabaseClass AS c ON c.database_name = f.database_name
        WHERE f.kind = 'FULL' AND f.verified_at IS NOT NULL AND (f.checkdb_ok = 1 OR c.class = 'S')
          AND f.finished_at <= DATEADD(day, -14, @now)
    ),
    anchor AS
    (
        SELECT database_name, 'FIRST' AS site, MAX(started_at) AS keep_from FROM good_full
        WHERE local_deleted_at IS NULL GROUP BY database_name
        UNION ALL
        SELECT database_name, 'SECOND', MAX(started_at) FROM good_full
        WHERE copied_at IS NOT NULL AND vault_deleted_at IS NULL GROUP BY database_name
    )
    SELECT f.file_id, 'FIRST' AS site, f.local_path AS path
    FROM wrp.BackupFile AS f
    JOIN anchor AS a ON a.database_name = f.database_name AND a.site = 'FIRST'
    WHERE f.kind <> 'MONTHEND' AND f.finished_at < a.keep_from AND f.copied_at IS NOT NULL AND f.local_deleted_at IS NULL
    UNION ALL
    SELECT f.file_id, 'SECOND', f.vault_path
    FROM wrp.BackupFile AS f
    JOIN anchor AS a ON a.database_name = f.database_name AND a.site = 'SECOND'
    WHERE f.kind <> 'MONTHEND' AND f.finished_at < a.keep_from AND f.copied_at IS NOT NULL AND f.vault_deleted_at IS NULL
    UNION ALL
    SELECT file_id, 'FIRST', local_path FROM wrp.BackupFile
    WHERE kind = 'MONTHEND' AND copied_at IS NOT NULL AND local_deleted_at IS NULL
    UNION ALL
    SELECT file_id, 'SECOND', vault_path FROM wrp.BackupFile
    WHERE kind = 'MONTHEND' AND copied_at IS NOT NULL AND vault_deleted_at IS NULL
      AND month_end < DATEADD(month, -13, CONVERT(date, @now))
    UNION ALL
    SELECT file_id, 'FIRST', local_path FROM wrp.BackupFile      -- what a failed backup left behind, after a day
    WHERE error_text IS NOT NULL AND copied_at IS NULL AND local_deleted_at IS NULL AND started_at < DATEADD(day, -1, @now);
END;
GO
CREATE OR ALTER PROCEDURE wrp.usp_MarkDeleted @FileId int, @Site varchar(6)
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE wrp.BackupFile
    SET local_deleted_at = CASE WHEN @Site = 'FIRST'  THEN SYSDATETIMEOFFSET() ELSE local_deleted_at END,
        vault_deleted_at = CASE WHEN @Site = 'SECOND' THEN SYSDATETIMEOFFSET() ELSE vault_deleted_at END
    WHERE file_id = @FileId;
END;
GO
/* May the files of the old jobs go?  Only when every Class A and B database has a verified new full at the Vault. */
CREATE OR ALTER PROCEDURE wrp.usp_OldFilesMayGo
AS
BEGIN
    SET NOCOUNT ON;
    SELECT CASE WHEN EXISTS
        (SELECT 1 FROM wrp.DatabaseClass AS c WHERE c.class IN ('A', 'B')
           AND NOT EXISTS (SELECT 1 FROM wrp.BackupFile AS f WHERE f.database_name = c.database_name

… (the rest is in the original file)
```

## WRP\_recovery\_runbook.docx

[Open the file](output/WRP_recovery_runbook.docx) · Word document, 62 KB

White River Title Plant, LLC. Agreement MST-2027-014, Schedule C, section 7. Version for review, December 17, 2026. **Event A, loss of Indianapolis: page [3](#event-a.-indianapolis-is-lost-bring-everyone-up-in-fort-wayne). Event B, one database to a point in time: page [10](#event-b.-bring-back-one-class-a-database-to-a-chosen-time-beside-the-live-one).**

[TABLE]

**Space the backups will use, in GB, at each month shown just before old files are deleted**

| **At the end of**  | **One full set** | **Month-End Copies** | **They take** | **Weekly fulls kept** | **Fort Wayne vault: used** | **Free of 18,432** | **B: in Indianapolis: used** | **Free of 5,588** |
|--------------------|------------------|----------------------|---------------|-----------------------|----------------------------|--------------------|------------------------------|-------------------|
| December 31, 2026  | 774              | 1                    | 774           | 2                     | 2,626                      | 15,806             | 2,580                        | 3,008             |
| March 31, 2027     | 797              | 4                    | 3,143         | 4                     | 6,763                      | 11,669             | 4,371                        | 1,217             |
| June 30, 2027      | 821              | 7                    | 5,582         | 4                     | 9,298                      | 9,134              | 4,491                        | 1,097             |
| September 30, 2027 | 845              | 10                   | 8,092         | 4                     | 11,904                     | 6,528              | 4,611                        | 977               |
| December 31, 2027  | 868              | 13                   | 10,673        | 4                     | 14,577                     | 3,855              | 4,726                        | 862               |

##### How the figures were worked out

**Data lost.** Class A: 5 min between log backups, plus at most 33 s to take and copy them. The heaviest five minutes are during Sunday index maintenance: 39,373 MB of log an hour is 3,281 MB, which takes 11 s to back up (289 MB/s measured), becomes 728 MB, takes 8 s to copy at 88 MB/s, and 14 s is allowed for starting the copy and four files. Class B and system: 24 h between 22:30 runs, plus up to 10 min until the copy is at Fort Wayne.

**Time to restore** (seconds, then minutes with 10% added because the November test read unencrypted backups and decryption has not been timed):

| **Database** | **Case** | **Full: GB x seconds per GB** | **Differential: GB** | **Logs: files x 1 s + GB** | **Seconds** | **Min + 10%** |
|--------------|----------|-------------------------------|----------------------|----------------------------|-------------|---------------|
| OrderDesk    | Expected | 47.8 x 5.44 = 260             | 2.7 / 95 MB/s = 29   | 162 + 0.8 / 92 MB/s = 171  | 460         | 9             |
| OrderDesk    | Longest  | 57.3 x 5.44 = 312             | 9.1 / 95 MB/s = 99   | 290 + 6.8 / 92 MB/s = 366  | 776         | 15            |
| GeneralIndex | Expected | 96.2 x 5.08 = 488             | 3.7 / 95 MB/s = 40   | 162 + 0.2 / 92 MB/s = 164  | 693         | 13            |
| GeneralIndex | Longest  | 104.1 x 5.08 = 529            | 12.0 / 95 MB/s = 129 | 290 + 18.0 / 92 MB/s = 490 | 1,148       | 22            |
| PlantIndex   | Expected | 312.4 x 4.84 = 1,512          | 14.3 / 95 MB/s = 155 | 162 + 0.6 / 92 MB/s = 169  | 1,836       | 34            |
| PlantIndex   | Longest  | 340.2 x 4.84 = 1,647          | 45.5 / 95 MB/s = 490 | 290 + 62.9 / 92 MB/s = 990 | 3,127       | 58            |
| DocImages    | Expected | 641.0 x 4.98 = 3,194          | 1.1 / 95 MB/s = 12   | 162 + 0.1 / 92 MB/s = 163  | 3,369       | 62            |
| DocImages    | Longest  | 731.7 x 4.98 = 3,646          | 3.5 / 95 MB/s = 38   | 290 + 0.8 / 92 MB/s = 299  | 3,983       | 74            |
| StarterFiles | Expected | 58.3 x 5.44 = 317             | 0.6 / 95 MB/s = 7    | none                       | 324         | 6             |
| StarterFiles | Longest  | 61.0 x 5.44 = 332             | 2.5 / 95 MB/s = 27   | none                       | 359         | 7             |
| ReportServer | Expected | 1.9 x 5.44 = 10               | 0.1 / 95 MB/s = 1    | none                       | 12          | 1             |
| ReportServer | Longest  | 2.4 x 5.44 = 13               | 0.5 / 95 MB/s = 5    | none                       | 18          | 1             |

- **Expected** is noon on a Wednesday at December 2026 sizes: the full, two days of changes, and the 162 log backups since 22:30. **Longest** takes the worst of everything at once at December 31, 2027 sizes: six days of changes, a whole day of log files (290) and all the log of a Sunday index maintenance.

- Seconds per GB are clock times from the restore test of November 14 (PlantIndex 1,504 s for 310.7 GB). Restores run one after another, because the test showed R: is the limit. Each log file costs 1 s to open and close. The two Class B databases take the slowest rate measured. Differentials were not in the test, so they are given the log rate, under half the rate of a full.

- **All of Class A**: 16 min to declare, sign in and check; 118 min for the four restores (9 + 13 + 34 + 62); 18 min to check, test and open = 2 h 32 min. Longest: 21 + 169 + 19 = 3 h 29 min, which is 31 min inside the limit.

**Space** (last line of the table). One full set is 768 GB compressed today and grows 94 GB a year at the rate of the last 35 days. Encryption adds next to nothing. Fort Wayne on December 31, 2027: 13 Month-End Copies 10,673 + 4 weekly fulls 3,472 + 3 weeks of differentials at 90 = 270 + 3 weeks of logs at 38 = 114 + system databases 2 + other files on the share 46 = 14,577 GB. Indianapolis: 4 fulls 3,472 + one Month-End Copy waiting to be copied 868 + 270 + 114 + 2 = 4,726 GB. Four fulls is the peak, on a Sunday; three is usual. The figures assume that the old backups on B: and the test1114 folder on the vault are gone; the setup deletes both by December 25. Until then B: has 1,732 GB free and needs about 900.

**The first two weeks.** No backup has been going to Fort Wayne, so the 14-day window starts with the first full on December 20. On January 1 a database can be taken back to December 20; the full 14 days are there from the afternoon of Sunday, January 3, 2027.

#### Event A. Indianapolis is lost: bring everyone up in Fort Wayne

Use this when the server room, or WRP-SQL1 itself, is gone and will not be back in time. All commands are typed in one Windows PowerShell window on WRP-SQLDR1 unless the step says otherwise. Copy them from this document; lines that wrap here are one line.

**The steps on one page.** Times are minutes. The clock is the time since the disaster was declared.

| **Step** | **What**                                     | **Who**                       | **Expected** | **Longest** | **Clock** | **Clock, longest** |
|----------|----------------------------------------------|-------------------------------|--------------|-------------|-----------|--------------------|
| A1       | Declare the disaster                         | Josiah Hunter, or Emeka Evans | 5            | 5           | 0:05      | 0:05               |
| A2       | Sign in to WRP-SQLDR1                        | Sergio Freeman                | 5            | 10          | 0:10      | 0:15               |
| A3       | Load the restore commands and check          | Sergio                        | 3            | 3           | 0:13      | 0:18               |
| A4       | Keep clients out; look at what there is      | Sergio                        | 3            | 3           | 0:16      | 0:21               |
| A5       | Restore OrderDesk                            | Sergio                        | 9            | 15          | 0:25      | 0:36               |
| A6       | Restore GeneralIndex                         | Sergio                        | 13           | 22          | 0:38      | 0:58               |
| A7       | Restore PlantIndex                           | Sergio                        | 34           | 58          | 1:12      | 1:56               |
| A8       | Restore DocImages                            | Sergio                        | 62           | 74          | 2:14      | 3:10               |
| A9       | Point plantsql at Fort Wayne (during A8)     | Sergio                        | \(5\)        | \(5\)       | 2:14      | 3:10               |
| A10      | Owners, logins, recovery model               | Sergio                        | 3            | 3           | 2:17      | 3:13               |
| A11      | Start log backups in Fort Wayne              | Sergio                        | 2            | 2           | 2:19      | 3:15               |
| A12      | Test                                         | Cheyenne Turner               | 10           | 10          | 2:29      | 3:25               |
| A13      | Let clients in; tell Monon                   | Sergio, Josiah                | 3            | 4           | 2:32      | 3:29               |
|          | **Class A is open. The 4-hour clock stops.** |                               |              |             | **2:32**  | **3:29**           |
| A14      | Class B, ReportServerTempDB, PlantStage      | Sergio                        | 12           | 18          | 2:44      | 3:47               |
| A15      | Turn on the scheduled jobs                   | Sergio                        | 5            | 5           |           |                    |
| A16      | Full backups that night; keep WRP-SQL1 off   | Sergio, Andrew Hunt           | 10           | 10          |           |                    |

**People**

| **Name**        | **Part in a recovery**                                    | **Phone**    |
|-----------------|-----------------------------------------------------------|--------------|
| Josiah Hunter   | Declares; speaks for White River to clients               | 317-555-0141 |
| Emeka Evans     | Declares if Josiah cannot be reached                      | 317-555-0140 |
| Sergio Freeman  | Does the restore                                          | 317-555-0144 |
| Andrew Hunt     | Second on call                                            | 317-555-0146 |
| Cheyenne Turner | Checks searches and posting                               | 317-555-0143 |
| Joseph Sorensen | Summit City Colo, hands in the cage (Cage 14), 24 hours   | 260-555-0118 |
| Ruben Burns     | Monon service desk; is told of the move and the reopening | 317-555-0172 |

##### A1 Declare the disaster

**Who:** Josiah Hunter. Emeka Evans if Josiah cannot be reached. **Time:** 5 min

From any computer that can still reach our network, check that WRP-SQL1 really does not answer. Then decide. Write down the time: the 4 hours run from here. Call Sergio, then Cheyenne, then Ruben Burns at Monon.

| Test-NetConnection wrp-sql1.whiteriverplant.local -Port 1433 |
|--------------------------------------------------------------|

**It worked when** TcpTestSucceeded is False, the time of the declaration is written down, and Sergio has answered.

If Sergio does not answer in 5 minutes, call Andrew Hunt and have him do Sergio's steps.

##### A2 Sign in to WRP-SQLDR1

**Who:** Sergio **Time:** 5 min (longest 10 min)

Sign in as WRP\sfreeman. WRP-DC2 in the same cage checks the password, so this works with Indianapolis dark.

| mstsc /v:wrp-sqldr1.whiteriverplant.local |
|-------------------------------------------|

**It worked when** you see the desktop of WRP-SQLDR1.

If you cannot connect, call Joseph Sorensen at Summit City Colo and ask him to open the console of WRP-SQLDR1 in Cage 14.

##### A3 Load the restore commands and check

**Who:** Sergio **Time:** 3 min

Right-click Windows PowerShell, choose **Run as administrator**. The second line starts with a dot and a space.

[TABLE]

**It worked when** it prints Backup key **OK**, Vault **OK**, at least 1,700 GB free on R: and 200 GB on S:, and Databases here **none**.

**No C:\WRP\WRP_Restore.ps1?** Use . \\FW-VAULT1\sqlvault\build\WRP_Restore.ps1, or copy Appendix A into Notepad and save it at that path.

**Backup key missing?** Open Bitwarden, collection "SQL", then run Install-WrpBackupKey. It asks for the entries **WRP-SQLDR1 master key** and **WRP_BackupCert private key**, and shows the key when it is in.

**A copy from Event B is still there?** Remove it, with its own name: Invoke-WrpSql 'DROP DATABASE \[PlantIndex_Recovered\]'

##### A4 Keep clients out, and look at what there is

**Who:** Sergio **Time:** 3 min

The two Monon logins are switched off so that nobody works in a database that has not been tested. Show-WrpPlan only reads; it prints the files it will use.

[TABLE]

**It worked when** each of the four databases shows a full, a differential and logs. "Data up to" should be within 6 minutes of the loss. Write down the four times and tell Josiah: work entered after them is lost. (From Sunday morning until 22:30 there is no differential on the new full. That is right.)

##### A5 Restore OrderDesk

**Who:** Sergio **Time:** 9 min (longest 15 min)

First because it is small: it proves the key, the vault and the files within ten minutes.

| Restore-WrpDatabase -Database OrderDesk |
|-----------------------------------------|

It runs this, with the newest files (here, for a loss on Tuesday, December 29, 2026 at 14:12):

[TABLE]

**It worked when** the last lines say OrderDesk is ONLINE and "Data up to" the time from A4.

##### A6 Restore GeneralIndex

**Who:** Sergio **Time:** 13 min (longest 22 min)

| Restore-WrpDatabase -Database GeneralIndex |
|--------------------------------------------|

It runs this, with the newest files (here, for a loss on Tuesday, December 29, 2026 at 14:12):

[TABLE]

**It worked when** the last lines say GeneralIndex is ONLINE and "Data up to" the time from A4.

##### A7 Restore PlantIndex

**Who:** Sergio **Time:** 34 min (longest 58 min)

| Restore-WrpDatabase -Database PlantIndex |
|------------------------------------------|

It runs this, with the newest files (here, for a loss on Tuesday, December 29, 2026 at 14:12):

[TABLE]

**It worked when** the last lines say PlantIndex is ONLINE and "Data up to" the time from A4.

##### A8 Restore DocImages

**Who:** Sergio **Time:** 1 h 02 min (longest 1 h 14 min)

The longest. Start it, then do A9 in the meantime.

| Restore-WrpDatabase -Database DocImages |
|-----------------------------------------|

It runs this, with the newest files (here, for a loss on Tuesday, December 29, 2026 at 14:12):

[TABLE]

**It worked when** the last lines say DocImages is ONLINE and "Data up to" the time from A4.

**Watching a restore.** In a second PowerShell window, load the commands as in A3 and run Show-WrpProgress.

**If a restore stops.** Read the last red lines, then:

- **It stopped in the logs** (network fault, or similar): go on from there with Restore-WrpDatabase -Database PlantIndex -LogsOnly. Logs already in are skipped.

- **"A log file is missing BEFORE this one"**: nothing later can be used. Finish with what is in: Invoke-WrpSql 'RESTORE DATABASE \[PlantIndex\] WITH RECOVERY;' Tell Josiah the time in the name of the last log that went in.

- **The full or differential cannot be read**: Invoke-WrpSql 'DROP DATABASE \[PlantIndex\]', then use the week before with Restore-WrpDatabase -Database PlantIndex -FullBefore '2026-12-27' (the date of the bad full), or leave out the differential with -NoDiff. Either loses no data but adds up to 45 minutes of log files for that database; tell Josiah.

- **The command itself will not run**: Restore-WrpDatabase -Database PlantIndex -ScriptOnly \| Set-Content C:\WRP\PlantIndex.sql writes every statement with its file name. Open the file in SSMS on WRP-SQLDR1 and execute it. Message 4326 ("too early to apply") on the first few logs is harmless.

After 20 minutes without progress on any of these, call Andrew Hunt.

##### A9 Point plantsql at Fort Wayne

**Who:** Sergio, while A8 runs **Time:** 5 min, inside A8

Every application and both client connections use the name plantsql.whiteriverplant.local. Sign in to WRP-DC2 (mstsc /v:wrp-dc2.whiteriverplant.local), open Windows PowerShell as administrator, and run:

[TABLE]

**It worked when** the last command shows NameHost wrp-sqldr1.whiteriverplant.local. Computers follow within 60 seconds.

**If it turns out that WRP-SQL1 is alive and the disaster is called off before A13:** run the same three lines with wrp-sql1.whiteriverplant.local in the second.

##### A10 Owners, logins and recovery model

**Who:** Sergio **Time:** 3 min

A restored database belongs to whoever restored it. This gives each its owner from WRP-SQL1 and checks that the client logins match.

[TABLE]

**It worked when** four databases are ONLINE, FULL and MULTI_USER, and each of the two client users has the login of the same name beside it.

**A login is blank?** Invoke-WrpSql 'USE OrderDesk; ALTER USER monon_orders WITH LOGIN = monon_orders;' (or PlantIndex and monon_search; then also GeneralIndex, DocImages and StarterFiles).

##### A11 Start log backups in Fort Wayne

**Who:** Sergio **Time:** 2 min

New orders need protecting from the first minute. This makes two Agent jobs on WRP-SQLDR1 that write to \\FW-VAULT1\sqlvault\WRP-SQLDR1: logs every 5 minutes from now, fulls tonight at 22:30.

[TABLE]

**It worked when** a file named WRP-SQLDR1_OrderDesk_LOG\_...trn is listed (repeat the second line after a minute).

If there is no file after 6 minutes, go on with A12 and call Andrew.

##### A12 Test

**Who:** Cheyenne Turner, on the telephone with Sergio **Time:** 10 min

With the plant's own programs, as on any day. They now reach Fort Wayne. If a program was open, close and reopen it.

**It worked when** all five are right:

1.  A tract search and a grantor/grantee search return results (PlantIndex).

2.  A name search returns results (GeneralIndex).

3.  A recent document image opens (DocImages).

4.  A test order can be entered, found and cancelled (OrderDesk).

5.  The last posting and the last order agree with the "Data up to" times from A4 and with the latest posting report she has.

To prove that she is connected to Fort Wayne, Sergio runs this and reads her the list. Her login or computer should be in it.

| Show-WrpSql "SELECT login_name, host_name, program_name FROM sys.dm_exec_sessions WHERE is_user_process = 1 ORDER BY login_time DESC" |
|---------------------------------------------------------------------------------------------------------------------------------------|

If something is wrong, do not go on to A13. Call Andrew and Josiah.

##### A13 Let clients in, and tell Monon

**Who:** Sergio, then Josiah **Time:** 3 min (longest 4 min)

Sergio runs the command and calls Josiah. Josiah calls Ruben Burns: Monon is on the Fort Wayne server, it is open, and orders entered after the "Data up to" time of OrderDesk have to be entered again.

| Invoke-WrpSql 'ALTER LOGIN monon_search ENABLE; ALTER LOGIN monon_orders ENABLE;' |
|-----------------------------------------------------------------------------------|

**It worked when** Ruben confirms that a Monon search and a Monon order go through. **Write down the time. The 4-hour clock stops here.**

**Monon cannot connect but Cheyenne can?** Their computers still hold the old address: ask Ruben to run ipconfig /flushdns and to reconnect.

##### A14 Class B, and the two databases that are made empty

**Who:** Sergio **Time:** 12 min (longest 18 min)

[TABLE]

For StarterFiles and ReportServer this runs:

[TABLE]

Then the two Class C databases, from the scripts on the vault:

[TABLE]

**It worked when** eight databases are listed, all ONLINE, and Cheyenne can open a starter file.

For reports, restore the SSRS key on the report server with the key backup and password in Bitwarden, then open one report. This is only possible where Reporting Services is installed; see P5.

##### A15 Turn on the scheduled jobs

**Who:** Sergio **Time:** 5 min

They are on WRP-SQLDR1 already, switched off.

[TABLE]

**It worked when** all four show enabled 1.

**If the loss came during or after a county load (19:00 to 22:05),** ask Cheyenne which counties are missing. The county files are kept on the vault for 90 days. Run the load again with Invoke-WrpSql "EXEC msdb.dbo.sp_start_job @job_name = N'WRP County Load'".

##### A16 Full backups that night; keep WRP-SQL1 off

**Who:** Sergio. Andrew Hunt from the next morning. **Time:** 10 min

At 22:30 the job WRP DR Full Backup writes a full of every database; allow 2 hours. Look at it before you go to bed, or first thing.

**If Indianapolis comes back, do not let WRP-SQL1 start on the network.** It would run the county load and the order export a second time. Going home is planned work, done later by Andrew.

| Show-WrpSql "SELECT database_name, type, backup_finish_date FROM msdb.dbo.backupset WHERE server_name = 'WRP-SQLDR1' AND type = 'D' ORDER BY backup_finish_date DESC" |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**It worked when** six databases show a full from tonight. Until Indianapolis is replaced, the database and its backups are both in Cage 14; tell Josiah so.

#### Event B. Bring back one Class A database to a chosen time, beside the live one

Use this when something was deleted or changed by mistake and the right data has to be fetched from before. The database is restored on WRP-SQLDR1 under a new name. WRP-SQL1 is not touched: nobody is disconnected and plantsql stays where it is. The example is PlantIndex as it was on Tuesday, December 29, 2026 at 14:05.

**Expected time for the restore, B4.** The other steps add about 15 minutes.

[TABLE]

##### B1 Agree on the database and the time

**Who:** Josiah Hunter, with the person who asks **Time:** 5 min

Write down the database, the last moment at which the data was still right (Indianapolis clock), and who will check the copy. The time must be within the last 14 days and at least 6 minutes ago.

**It worked when** all three are written down. If the exact moment is not known, take one that is surely early enough.

##### B2 Sign in, load the commands and check

**Who:** Sergio Freeman **Time:** 5 min

The first line from your own computer, the rest in PowerShell (Run as administrator) on WRP-SQLDR1.

[TABLE]

**It worked when** it prints Backup key **OK**, Vault **OK**, at least 900 GB free on R: and 70 GB on S:. If not, see A3.

If Databases here lists PlantIndex or OrderDesk without "\_Recovered", this server is in use after a disaster. Stop and call Andrew.

##### B3 Look at what will be restored

**Who:** Sergio **Time:** 2 min

| Show-WrpPlan -Database PlantIndex -StopAt '2026-12-29 14:05:00' |
|-----------------------------------------------------------------|

**It worked when** it prints a full, a differential where there is one, logs, and data up to 2026-12-29 14:05:00 -05:00.

"The log that covers ... is not at the Vault yet": wait 6 minutes and repeat. "No usable full backup": the time is older than the 14 days; tell Josiah. Only a Month-End Copy can help then, and it goes back to one moment only.

##### B4 Restore the copy

**Who:** Sergio **Time:** see the table above

Run the one line for your database, with your time.

[TABLE]

For PlantIndex it runs the following. The others are the same with their own files, as in A5 to A8, and the new names in the table above.

[TABLE]

**It worked when** the last lines say PlantIndex_Recovered is ONLINE and Data up to 2026-12-29 14:05:00. If it stops, use "If a restore stops" after A8, adding the same -As and -StopAt.

##### B5 Make the copy read-only and prove the live one was not touched

**Who:** Sergio **Time:** 2 min

[TABLE]

**It worked when** the copy is ONLINE with is_read_only True, and PlantIndex on WRP-SQL1 is ONLINE and MULTI_USER.

##### B6 Check the content and hand it over

**Who:** The person who asked, with Sergio **Time:** 5 min or more

In SSMS connect to **wrp-sqldr1.whiteriverplant.local** and open the copy. Look for the records that were lost. Staff who can read PlantIndex can read the copy with the same login.

**It worked when** the person who asked confirms that the records are there as they should be. Andrew Hunt decides how they go back into the live database; that is not part of this runbook.

**Wrong moment?** A copy cannot be moved to another time. Drop it (B7) and repeat B3 and B4 with the new time.

##### B7 Remove the copy

**Who:** Sergio **Time:** 1 min

When Josiah says that it is no longer needed, and within a week. WRP-SQLDR1 has to be empty for Event A.

[TABLE]

**It worked when** it prints Databases here **none**.

#### System databases, if they are needed

Event A does not need them: WRP-SQLDR1 has its own master, model and msdb, the logins were matched on November 14, 2026 and the jobs are there. If a job or a piece of history from WRP-SQL1 is missing, Sergio restores last night's msdb under another name (5 minutes) and reads it there. For master or model use the other folder name and the file names master/mastlog or modeldev/modellog.

[TABLE]

It worked when the jobs of WRP-SQL1 are listed. Remove it afterwards with Invoke-WrpSql 'DROP DATABASE \[msdb_WRPSQL1\]'.

#### Preparation, before January 1

Events A and B depend on these. Tick each with a date.

[TABLE]

#### Keeping this runbook true

- **Any change** to this runbook or to the setup script is sent to Monon within 10 days (Schedule C 8.1).

- **A backup taken by hand** on WRP-SQL1 is always WITH COPY_ONLY. Any other full spoils the differentials of the week; the nightly job then takes new fulls and says so by e-mail.

- **Windows updates**: restart WRP-SQL1 on Sunday after 14:00, when the weekly jobs are over. The restart of November 19 cut a backup off.

- **A new database, or a new file in one**, must be added to the setup script (section 4) and to the list at the top of Appendix A.

- **Sunday, November 7, 2027, 01:00 to 02:00**: the clock repeats an hour, and SQL Server Agent can pause its schedules until it has passed. Sergio checks WRP C1 at the second 01:10. If it has stopped, he runs this in SSMS on WRP-SQL1 until 02:05: DECLARE @i int = 0; WHILE @i \< 12 BEGIN EXEC msdb.wrp.usp_LogBackups; WAITFOR DELAY '00:05:00'; SET @i += 1; END;

- **Space**: check B: and the vault against the table every quarter. Growth is about 94 GB a year for each full set kept.

- **The key**: the certificate runs to December 31, 2036. Never delete the two files in \\FW-VAULT1\sqlkeys\$ or their Bitwarden entry while any backup made with them is kept.

#### Appendix A. C:\WRP\WRP_Restore.ps1

The commands used above, in full. Copy everything in the box. Loading the file changes nothing.

[TABLE]
