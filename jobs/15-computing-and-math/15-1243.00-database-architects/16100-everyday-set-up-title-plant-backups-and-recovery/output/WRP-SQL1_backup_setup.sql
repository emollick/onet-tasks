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
                             AND f.kind = 'FULL' AND f.verified_at IS NOT NULL AND f.copied_at IS NOT NULL))
        THEN 0 ELSE 1 END AS may_go;
END;
GO
/* ---- 6.4  The watch (6.2).  Job WRP C7, every 5 minutes, so nothing is late by more than 5 minutes plus mail.
            Age is counted from the START of the newest backup that has reached the Vault.
            A fault is mailed when first seen and again every hour until it is cured. ---- */
CREATE OR ALTER PROCEDURE wrp.usp_Watch
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @now datetimeoffset(0) = SYSDATETIMEOFFSET(), @setup datetimeoffset(0), @list nvarchar(max), @n int,
            @first date = DATEFROMPARTS(YEAR(GETDATE()), MONTH(GETDATE()), 1), @month_end date;
    SELECT @setup = MIN(first_run_at) FROM wrp.Setup;
    SET @month_end = DATEADD(day, -1, @first);
    DECLARE @fault TABLE (alert_key nvarchar(200) NOT NULL PRIMARY KEY, message nvarchar(1000) NOT NULL);

    -- Newest log backup of a Class A database at the Vault is more than 15 minutes old.
    -- Before the first log: count from the end of the first full, or from six hours after setup if there is none.
    INSERT @fault
    SELECT N'LOG ' + c.database_name,
           CONCAT(c.database_name, N': newest log backup at the Vault is more than 15 minutes old. Counted from ', CONVERT(nvarchar(40), x.since), N'.')
    FROM wrp.DatabaseClass AS c
    CROSS APPLY (SELECT COALESCE(MAX(CASE WHEN f.kind = 'LOG' AND f.copied_at IS NOT NULL THEN f.started_at END),
                                 MIN(CASE WHEN f.kind = 'FULL' THEN f.finished_at END),
                                 DATEADD(hour, 6, @setup)) AS since
                 FROM wrp.BackupFile AS f WHERE f.database_name = c.database_name) AS x
    WHERE c.class = 'A' AND DATEDIFF(second, x.since, @now) > 900;

    -- Newest full or differential of a Class A or B database (or full of a system database) at the Vault: over 26 hours.
    INSERT @fault
    SELECT N'DATA ' + c.database_name,
           CONCAT(c.database_name, N': newest full or differential at the Vault is more than 26 hours old. Counted from ', CONVERT(nvarchar(40), x.since), N'.')
    FROM wrp.DatabaseClass AS c
    CROSS APPLY (SELECT ISNULL(MAX(f.started_at), @setup) AS since FROM wrp.BackupFile AS f
                 WHERE f.database_name = c.database_name AND f.kind IN ('FULL', 'DIFF') AND f.copied_at IS NOT NULL) AS x
    WHERE c.class IN ('A', 'B', 'S') AND DATEDIFF(second, x.since, @now) > 26 * 3600;

    -- The weekly check and full did not run, or did not end clean (3.4).
    INSERT @fault
    SELECT N'WEEKLY ' + c.database_name, c.database_name + N': no clean weekly CHECKDB and full in the last 8 days.'
    FROM wrp.DatabaseClass AS c
    CROSS APPLY (SELECT ISNULL(MAX(f.started_at), @setup) AS since FROM wrp.BackupFile AS f
                 WHERE f.database_name = c.database_name AND f.kind = 'FULL' AND f.checkdb_ok = 1 AND f.verified_at IS NOT NULL) AS x
    WHERE c.class IN ('A', 'B') AND DATEDIFF(hour, x.since, @now) > 192;

    -- The Month-End Copy is not at the Vault by 08:00 on the 1st (5.3).  Repeats for three days.
    IF CONVERT(date, @setup) <= @month_end AND GETDATE() BETWEEN DATEADD(hour, 8, CONVERT(datetime, @first)) AND DATEADD(hour, 80, CONVERT(datetime, @first))
        INSERT @fault
        SELECT N'MONTHEND ' + c.database_name,
               CONCAT(c.database_name, N': the Month-End Copy for ', @month_end, N' is not at the Vault. See the note at usp_MonthEndCopy to catch up.')
        FROM wrp.DatabaseClass AS c
        WHERE c.class IN ('A', 'B')
          AND NOT EXISTS (SELECT 1 FROM wrp.BackupFile AS f WHERE f.database_name = c.database_name
                            AND f.kind = 'MONTHEND' AND f.month_end = @month_end AND f.copied_at IS NOT NULL);

    -- A full or differential has not reached the Vault within 6 hours of being completed (4.3).
    INSERT @fault
    SELECT CONCAT(N'SLOW ', f.file_id), f.local_path + N': completed more than 6 hours ago and still not at the Vault.'
    FROM wrp.BackupFile AS f
    WHERE f.kind <> 'LOG' AND f.copied_at IS NULL AND f.error_text IS NULL AND f.local_deleted_at IS NULL
      AND f.finished_at < DATEADD(hour, -6, @now);

    -- A backup was cut off, as on November 19 when the server restarted: it has no end, and SQL Server started after it.
    DECLARE @cut TABLE (file_id int, local_path nvarchar(260));
    UPDATE f SET error_text = N'Cut off: the server restarted while this was running.'
    OUTPUT inserted.file_id, inserted.local_path INTO @cut
    FROM wrp.BackupFile AS f
    WHERE f.error_text IS NULL
      AND (f.finished_at IS NULL OR (f.kind <> 'LOG' AND f.verified_at IS NULL))
      AND CONVERT(datetime, SWITCHOFFSET(f.started_at, DATENAME(TZoffset, @now))) < (SELECT sqlserver_start_time FROM sys.dm_os_sys_info);
    INSERT @fault
    SELECT CONCAT(N'CUT ', file_id), local_path + N': cut off by a restart. Start the same job again in the next quiet period.' FROM @cut;

    -- Mail what is new, or was last mailed an hour ago.
    DELETE s FROM wrp.AlertState AS s WHERE NOT EXISTS (SELECT 1 FROM @fault AS t WHERE t.alert_key = s.alert_key);
    SELECT @list = STRING_AGG(CONVERT(nvarchar(max), t.message), NCHAR(13) + NCHAR(10)), @n = COUNT(*)
    FROM @fault AS t LEFT JOIN wrp.AlertState AS s ON s.alert_key = t.alert_key
    WHERE s.alert_key IS NULL OR s.last_sent <= DATEADD(minute, -59, @now);
    IF @n > 0
    BEGIN
        EXEC wrp.usp_ReportFailure N'Backup overdue or incomplete', N'', @list;
        UPDATE s SET last_sent = @now FROM wrp.AlertState AS s
        WHERE s.last_sent <= DATEADD(minute, -59, @now);
        INSERT wrp.AlertState (alert_key, last_sent)
        SELECT t.alert_key, @now FROM @fault AS t
        WHERE NOT EXISTS (SELECT 1 FROM wrp.AlertState AS s WHERE s.alert_key = t.alert_key);
    END;
END;
GO

/* =====================================================================================================
   7.  COPYING AND DELETING: the file work.
       PowerShell job steps, run by SQL Server Agent as WRP\svc_sqlagent (no xp_cmdshell, 3.1).
       A file is copied by robocopy into \_incoming\, its size compared, and only then moved into its folder.
       The move is instant, so a file seen in its folder at Fort Wayne is always whole.
       Logs and large files have separate jobs, so a two-hour image copy never holds up a log (4.3).
       Deletion is in the large-file job and not in a third one because Agent runs only two PowerShell steps
       at a time by default; a third could make the log copy wait.
       "#NOSQLPS" must stay the first line.  Do not write a dollar sign followed by an opening bracket in
       these steps: sqlcmd and SQL Server Agent would both take it for one of their own variables.
   ===================================================================================================== */
PRINT N'7. Copy and deletion steps';
IF OBJECT_ID(N'tempdb..#Step') IS NOT NULL DROP TABLE #Step;
CREATE TABLE #Step (step varchar(8) NOT NULL PRIMARY KEY, command nvarchar(max) NOT NULL);

DECLARE @open nvarchar(max) = N'#NOSQLPS
$ErrorActionPreference = "Stop"
Set-Location C:\
$queue = "@@QUEUE@@"
$inbox = "\\FW-VAULT1\sqlvault\WRP-SQL1\_incoming\" + $queue
$bad = @()
$cn = New-Object System.Data.SqlClient.SqlConnection "Server=(local);Database=msdb;Integrated Security=SSPI;Application Name=WRP backup copy"
$cn.Open()
function New-Call([string]$proc, [hashtable]$values) {
    $c = $cn.CreateCommand(); $c.CommandType = "StoredProcedure"; $c.CommandText = $proc; $c.CommandTimeout = 300
    foreach ($k in $values.Keys) { [void]$c.Parameters.AddWithValue("@" + $k, $values[$k]) }
    return $c
}
function Get-Rows([string]$proc, [hashtable]$values) {
    $c = New-Call $proc $values
    $t = New-Object System.Data.DataTable
    $r = $c.ExecuteReader(); $t.Load($r); $r.Close()
    return ,$t
}
function Invoke-Proc([string]$proc, [hashtable]$values) {
    $c = New-Call $proc $values
    [void]$c.ExecuteNonQuery()
}

# ---- Copy until the queue is empty (4.3)
$skip = "0"
while ($bad.Count -lt 3) {
    $t = Get-Rows "wrp.usp_NextCopy" @{ Queue = [string]$queue; Skip = [string]$skip }
    if ($t.Rows.Count -eq 0) { break }
    $id  = [int]$t.Rows[0]["file_id"]
    $src = [string]$t.Rows[0]["local_path"]
    $dst = [string]$t.Rows[0]["vault_path"]
    try {
        $name = [IO.Path]::GetFileName($src)
        $part = [IO.Path]::Combine($inbox, $name)
        [void][IO.Directory]::CreateDirectory($inbox)
        [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($dst))
        & robocopy.exe ([IO.Path]::GetDirectoryName($src)) $inbox $name /R:1 /W:5 /NP /NJH /NJS /NDL | Out-Null
        if ($LASTEXITCODE -ge 8) { throw ("robocopy ended with code " + $LASTEXITCODE) }
        $size = (New-Object IO.FileInfo $src).Length
        if ((New-Object IO.FileInfo $part).Length -ne $size) { throw "the size at the Vault is not the size on the server" }
        if ([IO.File]::Exists($dst)) { [IO.File]::Delete($dst) }
        [IO.File]::Move($part, $dst)
        Invoke-Proc "wrp.usp_MarkCopied" @{ FileId = [int]$id }
    } catch {
        $bad += ("Copy of " + $src + ": " + $_.Exception.Message)
        $skip = $skip + "," + $id
    }
}
';
DECLARE @delete nvarchar(max) = N'
# ---- Delete files no longer needed (5.4)
$t = Get-Rows "wrp.usp_DeletionList" @{}
foreach ($row in $t.Rows) {
    try {
        [IO.File]::Delete([string]$row["path"])      # no error if it is already gone; an error if the folder cannot be reached
        Invoke-Proc "wrp.usp_MarkDeleted" @{ FileId = [int]$row["file_id"]; Site = [string]$row["site"] }
    } catch { $bad += ("Deletion of " + [string]$row["path"] + ": " + $_.Exception.Message) }
}

# ---- Files left by the old, unencrypted jobs (3.3). Same five days as before, and only once every database has a
#      verified new full at the Vault. By December 25 they are all gone and this finds nothing more to do.
$t = Get-Rows "wrp.usp_OldFilesMayGo" @{}
if ([int]$t.Rows[0]["may_go"] -eq 1) {
    $cut = [DateTime]::Now.AddDays(-5)
    foreach ($d in "master","model","msdb","PlantIndex","GeneralIndex","DocImages","OrderDesk","StarterFiles","ReportServer") {
        $dir = "B:\SQLBackup\" + $d
        if ([IO.Directory]::Exists($dir)) {
            foreach ($f in [IO.Directory]::GetFiles($dir)) {
                $ext = [IO.Path]::GetExtension($f)
                if (($ext -eq ".bak" -or $ext -eq ".trn") -and [IO.File]::GetLastWriteTime($f) -lt $cut) {
                    try { [IO.File]::Delete($f) } catch { $bad += ("Deletion of " + $f + ": " + $_.Exception.Message) }
                }
            }
        }
    }
    # The November restore test left unencrypted backups here; the site notes of 12/8/2026 say they can be deleted.
    if ([IO.Directory]::Exists("\\FW-VAULT1\sqlvault\test1114")) {
        try { [IO.Directory]::Delete("\\FW-VAULT1\sqlvault\test1114", $true) }
        catch { $bad += ("Deletion of test1114: " + $_.Exception.Message) }
    }
}
';
DECLARE @close nvarchar(max) = N'
# ---- Tell the operator at once, then fail the job (6.1)
if ($bad.Count -gt 0) {
    $text = [string]::Join([Environment]::NewLine, [string[]]$bad)
    Invoke-Proc "wrp.usp_ReportFailure" @{ What = "Copy or deletion failed"; DatabaseName = ""; Detail = [string]$text }
    $cn.Close()
    throw $text
}
$cn.Close()
';
INSERT #Step VALUES ('LOG',   REPLACE(@open, N'@@QUEUE@@', N'LOG') + @close),
                    ('LARGE', REPLACE(@open, N'@@QUEUE@@', N'LARGE') + @delete + @close);
GO

/* =====================================================================================================
   8.  THE CHANGE OF JOBS.  Everything above was preparation.
   ===================================================================================================== */
PRINT N'8. Change of jobs';
IF OBJECT_ID(N'tempdb..#MakeJob') IS NOT NULL DROP PROCEDURE #MakeJob;
GO
/* One job, one step. Every job mails WRP On-Call if it fails (6.1), over and above the mail its procedure sends. */
CREATE PROCEDURE #MakeJob
    @name sysname, @about nvarchar(512), @subsystem nvarchar(40), @command nvarchar(max)
AS
BEGIN
    DECLARE @owner sysname = SUSER_SNAME(0x01), @in_db sysname = CASE WHEN @subsystem = N'TSQL' THEN N'msdb' END;
    IF EXISTS (SELECT 1 FROM msdb.dbo.sysjobs WHERE name = @name)
        EXEC msdb.dbo.sp_delete_job @job_name = @name, @delete_unused_schedule = 1;
    EXEC msdb.dbo.sp_add_job @job_name = @name, @enabled = 1, @description = @about, @owner_login_name = @owner,
         @category_name = N'Database Maintenance', @notify_level_eventlog = 2,
         @notify_level_email = 2, @notify_email_operator_name = N'WRP On-Call';
    EXEC msdb.dbo.sp_add_jobstep @job_name = @name, @step_id = 1, @step_name = N'Run', @subsystem = @subsystem,
         @command = @command, @database_name = @in_db, @on_success_action = 1, @on_fail_action = 2, @retry_attempts = 0;
    EXEC msdb.dbo.sp_add_jobserver @job_name = @name;
END;
GO
/* 8.1  FULL recovery for every Class A database (2.1, 5.1).  OrderDesk is SIMPLE today: it has had no log backups
        at all and could lose a day. DocImages is BULK_LOGGED, which does not allow a restore to any point in
        time. The others are FULL already. Each change takes a moment and disconnects nobody. */
DECLARE @db sysname, @sql nvarchar(400);
DECLARE dbs CURSOR LOCAL STATIC FOR
    SELECT d.name FROM sys.databases AS d JOIN wrp.DatabaseClass AS c ON c.database_name = d.name
    WHERE c.class = 'A' AND d.recovery_model_desc <> N'FULL';
OPEN dbs;
FETCH NEXT FROM dbs INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'ALTER DATABASE ' + QUOTENAME(@db) + N' SET RECOVERY FULL;';
    EXEC (@sql);
    PRINT N'   ' + @db + N' set to FULL recovery.';
    FETCH NEXT FROM dbs INTO @db;
END;
CLOSE dbs;
DEALLOCATE dbs;
GO
/* 8.2  Let a short job that is running at this moment finish (up to 10 minutes). */
DECLARE @waits int = 0;
WHILE @waits < 60 AND 1 IN (wrp.fn_JobRunning(N'WRP Hourly Log Backup'), wrp.fn_JobRunning(N'WRP Backup Cleanup'),
                            wrp.fn_JobRunning(N'WRP C1 Log Backup'), wrp.fn_JobRunning(N'WRP C2 Log Copy'),
                            wrp.fn_JobRunning(N'WRP C6 Large Copy and Cleanup'), wrp.fn_JobRunning(N'WRP C7 Watch'))
BEGIN
    WAITFOR DELAY '00:00:10';
    SET @waits += 1;
END;
IF @waits >= 60 RAISERROR(N'STOPPED: a backup job has been running for 10 minutes. The jobs are unchanged. Run this script again later.', 16, 1);
GO
/* 8.3  Old jobs out, new jobs in, as one transaction.  The old jobs must go: the old cleanup would delete the new
        files after 5 days, the old nightly full would spoil the differentials, and the old hourly log backup
        would take pieces of the log that never reach Fort Wayne.  Their text is kept in current_backup_jobs.sql.
        "zz_old tape copy" is disabled, has no schedule, and is left alone. */
DECLARE @old sysname, @copy_log nvarchar(max), @copy_large nvarchar(max);
SELECT @copy_log = command FROM #Step WHERE step = 'LOG';
SELECT @copy_large = command FROM #Step WHERE step = 'LARGE';

BEGIN TRY
    BEGIN TRANSACTION;

    DECLARE old_jobs CURSOR LOCAL STATIC FOR
        SELECT name FROM msdb.dbo.sysjobs
        WHERE name IN (N'WRP Nightly Full Backup', N'WRP Hourly Log Backup', N'WRP Backup Cleanup', N'WRP CheckDB');
    OPEN old_jobs;
    FETCH NEXT FROM old_jobs INTO @old;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        EXEC msdb.dbo.sp_delete_job @job_name = @old, @delete_unused_schedule = 1;
        PRINT N'   Retired: ' + @old;
        FETCH NEXT FROM old_jobs INTO @old;
    END;
    CLOSE old_jobs;
    DEALLOCATE old_jobs;

    -- 4.2 and 2.1: every 5 minutes, day and night, so that one failed run still leaves us inside 15 minutes
    EXEC #MakeJob N'WRP C1 Log Backup', N'Schedule C 2.1, 4.2. Log backups of the four Class A databases, every 5 minutes.',
         N'TSQL', N'EXEC msdb.wrp.usp_LogBackups;';
    EXEC msdb.dbo.sp_add_jobschedule @job_name = N'WRP C1 Log Backup', @name = N'C1 every 5 minutes',
         @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 5, @active_start_time = 0;

    -- 4.3: started by C1 each time; its own schedule is the safety net
    EXEC #MakeJob N'WRP C2 Log Copy', N'Schedule C 4.3. Copies log backups to the Vault as soon as they are taken. Started by WRP C1.',
         N'PowerShell', @copy_log;
    EXEC msdb.dbo.sp_add_jobschedule @job_name = N'WRP C2 Log Copy', @name = N'C2 every 5 minutes, offset',
         @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 5, @active_start_time = 230;

    -- 4.1: 22:30, after the latest county load this quarter (22:05); waits if the load is still running
    EXEC #MakeJob N'WRP C3 Nightly Backup', N'Schedule C 2.1, 5.2. Fulls of master, model, msdb; differentials of Class B and Class A.',
         N'TSQL', N'EXEC msdb.wrp.usp_NightlyBackup;';
    EXEC msdb.dbo.sp_add_jobschedule @job_name = N'WRP C3 Nightly Backup', @name = N'C3 daily 22:30',
         @freq_type = 4, @freq_interval = 1, @freq_subday_type = 1, @active_start_time = 223000;

    -- 3.4 and 4.1: Sunday 04:15, after index maintenance (done before 04:00); waits if it is still running
    EXEC #MakeJob N'WRP C4 Weekly Check and Full', N'Schedule C 3.4, 5.1, 5.2. DBCC CHECKDB, then full backup, of Class A and Class B.',
         N'TSQL', N'EXEC msdb.wrp.usp_WeeklyCheckAndFull;';
    EXEC msdb.dbo.sp_add_jobschedule @job_name = N'WRP C4 Weekly Check and Full', @name = N'C4 Sunday 04:15',
         @freq_type = 8, @freq_interval = 1, @freq_recurrence_factor = 1, @freq_subday_type = 1, @active_start_time = 41500;

    -- 5.3: last day of the month 22:45 (freq_type 32, interval 8 = day, relative 16 = last); Saturdays 14:00, see 5.8
    EXEC #MakeJob N'WRP C5 Month-End Copy', N'Schedule C 5.3. Copy-only fulls of Class A and Class B, kept 13 months at the Vault.',
         N'TSQL', N'EXEC msdb.wrp.usp_MonthEndCopy;';
    EXEC msdb.dbo.sp_add_jobschedule @job_name = N'WRP C5 Month-End Copy', @name = N'C5 last day 22:45',
         @freq_type = 32, @freq_interval = 8, @freq_relative_interval = 16, @freq_recurrence_factor = 1, @freq_subday_type = 1,
         @active_start_time = 224500;
    EXEC msdb.dbo.sp_add_jobschedule @job_name = N'WRP C5 Month-End Copy', @name = N'C5 Saturday 14:00, acts only on a last day',
         @freq_type = 8, @freq_interval = 64, @freq_recurrence_factor = 1, @freq_subday_type = 1, @active_start_time = 140000;

    -- 4.3 and 5.4: looks every 5 minutes; a run lasts as long as there is something to copy
    EXEC #MakeJob N'WRP C6 Large Copy and Cleanup', N'Schedule C 4.3, 5.4. Copies fulls, differentials and month-ends to the Vault; deletes files no longer needed.',
         N'PowerShell', @copy_large;
    EXEC msdb.dbo.sp_add_jobschedule @job_name = N'WRP C6 Large Copy and Cleanup', @name = N'C6 every 5 minutes',
         @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 5, @active_start_time = 400;

    -- 6.2
    EXEC #MakeJob N'WRP C7 Watch', N'Schedule C 6.2. Mails WRP On-Call about backups that are overdue or did not run.',
         N'TSQL', N'EXEC msdb.wrp.usp_Watch;';
    EXEC msdb.dbo.sp_add_jobschedule @job_name = N'WRP C7 Watch', @name = N'C7 every 5 minutes',
         @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 5, @active_start_time = 100;

    COMMIT TRANSACTION;
    PRINT N'   New jobs WRP C1 to C7 are in place.';
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    PRINT N'STOPPED: the jobs are as they were before. OrderDesk and DocImages stay in FULL recovery, which does no harm.';
    THROW;
END CATCH;
GO

/* =====================================================================================================
   9.  FIRST RUN AND REPORT
       The differentials and logs need an encrypted full to rest on, so the first check-and-full starts now
       rather than next Sunday. It is started only while a database still lacks its first full, and only if
       ten clear hours remain before service hours or the county load (it needs about five).
   ===================================================================================================== */
PRINT N'9. First run';
DECLARE @free int = wrp.fn_MinutesFree(GETDATE());
IF NOT EXISTS (SELECT 1 FROM wrp.DatabaseClass AS c WHERE c.class IN ('A', 'B')
               AND NOT EXISTS (SELECT 1 FROM wrp.BackupFile AS f WHERE f.database_name = c.database_name
                                 AND f.kind = 'FULL' AND f.verified_at IS NOT NULL))
    PRINT N'   Every Class A and Class B database already has a verified full. Nothing to start.';
ELSE IF @free >= 600
BEGIN
    EXEC msdb.dbo.sp_start_job @job_name = N'WRP C4 Weekly Check and Full', @output_flag = 0;
    PRINT N'   Started WRP C4 Weekly Check and Full. Allow about 5 hours, and 3 more for the copies.';
END
ELSE
    PRINT N'   NOT STARTED: fewer than ten clear hours are left. Start job WRP C4 Weekly Check and Full by hand on Sunday between 04:15 and 18:00. Until then OrderDesk has no log backups.';

PRINT N'   Certificate thumbprint (the runbook compares it on WRP-SQLDR1):';
SELECT name, CONVERT(varchar(42), thumbprint, 1) AS thumbprint, expiry_date FROM master.sys.certificates WHERE name = N'WRP_BackupCert';

-- The same route every alert takes. If this does not arrive, 6.1 and 6.2 are not met: put the mail right first.
BEGIN TRY
    EXEC msdb.dbo.sp_notify_operator @profile_name = N'WRP Alerts', @name = N'WRP On-Call',
         @subject = N'WRP-SQL1: Schedule C backup setup finished (test of the alert route)',
         @body = N'The setup script has finished on WRP-SQL1. Please reply to confirm that this reached the on-call operator.';
    PRINT N'   Test e-mail sent to WRP On-Call.';
END TRY
BEGIN CATCH
    PRINT N'   THE TEST E-MAIL COULD NOT BE SENT: ' + ERROR_MESSAGE();
END CATCH;
PRINT N'Setup finished.';
GO
SET NOEXEC OFF;
GO

/* =====================================================================================================
   TO SEE HOW THINGS STAND at any time (run by hand):

     SELECT database_name, kind, started_at, finished_at, checkdb_ok, verified_at, copied_at, size_bytes / 1073741824.0 AS gb
     FROM msdb.wrp.BackupFile WHERE kind <> 'LOG' ORDER BY file_id DESC;

     SELECT database_name, MAX(started_at) AS newest_log_at_vault
     FROM msdb.wrp.BackupFile WHERE kind = 'LOG' AND copied_at IS NOT NULL GROUP BY database_name;

     SELECT database_name, type, backup_start_date, has_backup_checksums, key_algorithm, encryptor_type, is_copy_only
     FROM msdb.dbo.backupset WHERE backup_start_date > DATEADD(day, -2, GETDATE()) ORDER BY backup_set_id DESC;

   ANY BACKUP TAKEN BY HAND must use WITH COPY_ONLY.
   ===================================================================================================== */
