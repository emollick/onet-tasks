/* =====================================================================================
   WRP-SQL1_backup_setup.sql
   Backup, verification, copy, retention and monitoring for WRP-SQL1
   Schedule C, Agreement No. MST-2027-014 (Monon Settlement & Title, Inc.)

   RUN ON   WRP-SQL1 only, as a sysadmin, Sunday December 20, 2026, 08:00 - 18:00.
            Start as early in that window as you can: the first full backups begin at
            once and take about five hours.

   HOW TO RUN IT.  Not from an ordinary SSMS window: the two passwords are supplied as
   environment variables, so they are never in this file, a command line or a job.
   Generate both first and save them in Bitwarden, collection "SQL", as
        "WRP-SQL1 master key"   and   "WRP backup certificate key file"
   (16+ characters, mixed; no quote marks and no dollar signs). Then, in Windows
   PowerShell on WRP-SQL1, in the folder that holds this file:

     $env:WRP_DMK_PWD = [Net.NetworkCredential]::new('',(Read-Host 'Master key' -AsSecureString)).Password
     $env:WRP_KEY_PWD = [Net.NetworkCredential]::new('',(Read-Host 'Key file'   -AsSecureString)).Password
     sqlcmd -S WRP-SQL1 -E -C -b -I -i .\WRP-SQL1_backup_setup.sql -o .\setup_result.txt
     Remove-Item Env:\WRP_DMK_PWD, Env:\WRP_KEY_PWD

   It stops at the first error. A good run ends "SETUP FINISHED" in setup_result.txt.

   SAFE TO RUN AGAIN.  The certificate, keys and backup records are kept; procedures and
   jobs are replaced; a job that is running at that moment is left alone. The first full
   backup is started only when there is no verified full yet.

   CLAUSE        WHERE
   2.1, 2.2      Part 3 (class table), Part 4 (recovery models), Part 8 job 1
   3.1           Native BACKUP run by Agent; nothing here turns on xp_cmdshell
   3.2, 3.3, 3.5 Part 2 (certificate), Part 5 wrp.TakeBackup
   3.4           Part 5 wrp.WeeklyFull
   4.1           Part 5 wrp.MinutesToBlock, wrp.WaitForWindow
   4.2, 4.3      Part 6, Part 8 jobs 1 and 4
   5.1 - 5.4     Part 5 wrp.Nightly (month-end), Part 7 (retention), Part 8 job 5
   6.1           Part 8: every job e-mails the operator when it fails
   6.2           Part 7 wrp.Watchdog, Part 8 job 6

   WHEN THINGS RUN
     every 5 min          log backup of the four Class A databases, then copy to the vault
     Sunday 04:15         per database: CHECKDB, full backup, verify
     Sun-Fri 22:30        differentials (Class A, B), fulls of master, model, msdb, verify;
     Saturday 19:00         plus the Month-End Copy when it is the last day of the month.
                            Saturday is earlier so that a month-end ends before Sunday 01:00
     every 10 min         copy of finished, verified full and differential files
     daily 05:00          deletion
     every 5 min          watchdog

   Tables and procedures live in schema wrp in msdb, so no database is added that
   Schedule C does not list, and msdb is itself backed up nightly.
   ===================================================================================== */
:ON ERROR EXIT
SET NOCOUNT ON;
SET QUOTED_IDENTIFIER ON;
SET ANSI_NULLS ON;
GO

/* ---------------------------------------------------------------- Part 1. Checks first
   Nothing has been changed if one of these stops the script. */
USE master;
GO
IF @@SERVERNAME <> N'WRP-SQL1'
    RAISERROR('This is not WRP-SQL1. Stopped.',16,1);
IF IS_SRVROLEMEMBER('sysadmin') <> 1
    RAISERROR('Run this as a sysadmin. Stopped.',16,1);
GO
IF EXISTS (SELECT 1 FROM (VALUES (N'PlantIndex'),(N'GeneralIndex'),(N'DocImages'),(N'OrderDesk'),
                                 (N'StarterFiles'),(N'ReportServer')) v(n)
           WHERE NOT EXISTS (SELECT 1 FROM sys.databases d WHERE d.name = v.n AND d.state = 0))
    RAISERROR('A Class A or B database is missing or not online. Stopped.',16,1);
IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysoperators WHERE name = N'WRP On-Call' AND enabled = 1)
    RAISERROR('Operator WRP On-Call is missing or disabled. Stopped.',16,1);
IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysmail_profile WHERE name = N'WRP Alerts')
    RAISERROR('Database Mail profile WRP Alerts is missing. Stopped.',16,1);
IF NOT EXISTS (SELECT 1 FROM sys.dm_os_file_exists(N'B:\SQLBackup') WHERE file_is_a_directory = 1)
    RAISERROR('B:\SQLBackup cannot be read. Stopped.',16,1);
IF NOT EXISTS (SELECT 1 FROM sys.dm_os_file_exists(N'\\FW-VAULT1\sqlvault') WHERE file_is_a_directory = 1)
    RAISERROR('\\FW-VAULT1\sqlvault cannot be reached. Stopped.',16,1);
IF NOT EXISTS (SELECT 1 FROM sys.certificates WHERE name = N'WRP_BackupCert')
   AND EXISTS (SELECT 1 FROM sys.dm_os_file_exists(N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.pvk') WHERE file_exists = 1)
    RAISERROR('Key files exist but the certificate does not. Restore it from the key files; do not make a new one. Stopped.',16,1);
GO

/* ------------------------------------------- Part 2. Master key and certificate (3.3)
   The key files go to \\FW-VAULT1\sqlkeys$, a different share and volume from the backup
   files. The runbook, section 2, installs the certificate on WRP-SQLDR1. Without it no
   backup can be restored there. */
IF NOT EXISTS (SELECT 1 FROM sys.symmetric_keys WHERE name = N'##MS_DatabaseMasterKey##')
    CREATE MASTER KEY ENCRYPTION BY PASSWORD = N'$(WRP_DMK_PWD)';
GO
IF NOT EXISTS (SELECT 1 FROM sys.certificates WHERE name = N'WRP_BackupCert')
    CREATE CERTIFICATE WRP_BackupCert
        WITH SUBJECT = N'WRP-SQL1 backup encryption', EXPIRY_DATE = N'20361231';
GO
IF NOT EXISTS (SELECT 1 FROM sys.dm_os_file_exists(N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.pvk') WHERE file_exists = 1)
    BACKUP CERTIFICATE WRP_BackupCert
        TO FILE = N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.cer'
        WITH PRIVATE KEY (FILE = N'\\FW-VAULT1\sqlkeys$\WRP_BackupCert.pvk',
                          ENCRYPTION BY PASSWORD = N'$(WRP_KEY_PWD)');
GO

/* ------------------------------------------------ Part 3. Classes and records (2.1) */
USE msdb;
GO
IF SCHEMA_ID(N'wrp') IS NULL EXEC (N'CREATE SCHEMA wrp AUTHORIZATION dbo');
GO
/* Minutes are measured times with room added; wrp.WaitForWindow uses them to decide
   whether a piece of work can finish before the next closed period. */
IF OBJECT_ID(N'wrp.DatabaseConfig') IS NULL
CREATE TABLE wrp.DatabaseConfig
(   DatabaseName sysname NOT NULL PRIMARY KEY,
    Class        char(1) NOT NULL,         -- A, B, or S for system
    WeeklyOrder  int     NOT NULL,         -- OrderDesk first: its log backups cannot start before its first full
    NightlyOrder int     NOT NULL,         -- Class B first, to keep inside its 26 hours
    CheckMin     int     NOT NULL,
    FullMin      int     NOT NULL,         -- full backup plus verify
    DiffMin      int     NOT NULL,         -- differential plus verify
    LogMonitorFrom  datetimeoffset(0) NOT NULL,   -- grace on the first day only
    DataMonitorFrom datetimeoffset(0) NOT NULL );
GO
MERGE wrp.DatabaseConfig AS t
USING (VALUES (N'OrderDesk',   'A',1,6, 12, 10,10),
              (N'StarterFiles','B',2,1, 15, 12,10),
              (N'ReportServer','B',3,2,  3,  4, 4),
              (N'GeneralIndex','A',4,7, 20, 16,15),
              (N'PlantIndex',  'A',5,8, 60, 50,30),
              (N'DocImages',   'A',6,9,120,130,20),
              (N'master',      'S',0,3,  0,  2, 2),
              (N'model',       'S',0,4,  0,  2, 2),
              (N'msdb',        'S',0,5,  0,  4, 4)) AS s (n,c,w,o,ck,f,d)
   ON t.DatabaseName = s.n
WHEN MATCHED THEN UPDATE SET Class=s.c, WeeklyOrder=s.w, NightlyOrder=s.o, CheckMin=s.ck, FullMin=s.f, DiffMin=s.d
WHEN NOT MATCHED THEN INSERT VALUES (s.n,s.c,s.w,s.o,s.ck,s.f,s.d,
        DATEADD(MINUTE,60,SYSDATETIMEOFFSET()), SYSDATETIMEOFFSET());
GO
/* One row per backup file. StartedAt is the moment the data is counted from. */
IF OBJECT_ID(N'wrp.BackupLog') IS NULL
BEGIN
    CREATE TABLE wrp.BackupLog
    (   BackupId     int IDENTITY PRIMARY KEY,
        DatabaseName sysname       NOT NULL,
        Kind         varchar(8)    NOT NULL,   -- FULL, DIFF, LOG, MONTHEND
        StartedAt    datetimeoffset(0) NOT NULL,
        FinishedAt   datetimeoffset(0) NULL,
        VerifiedAt   datetimeoffset(0) NULL,
        FileName     nvarchar(200) NOT NULL,
        LocalPath    nvarchar(400) NOT NULL,
        Status       varchar(8)    NOT NULL,   -- RUNNING, OK, FAILED
        CopiedAt       datetimeoffset(0) NULL,
        LocalDeletedAt datetimeoffset(0) NULL,
        VaultDeletedAt datetimeoffset(0) NULL );
    CREATE INDEX IX_BackupLog ON wrp.BackupLog (DatabaseName, Kind, StartedAt) INCLUDE (Status, CopiedAt);
END;
IF OBJECT_ID(N'wrp.IntegrityLog') IS NULL
    CREATE TABLE wrp.IntegrityLog
    (   CheckId int IDENTITY PRIMARY KEY, DatabaseName sysname NOT NULL,
        StartedAt datetimeoffset(0) NOT NULL, FinishedAt datetimeoffset(0) NULL, Status varchar(8) NOT NULL );
IF OBJECT_ID(N'wrp.AlertState') IS NULL
    CREATE TABLE wrp.AlertState (AlertKey nvarchar(200) NOT NULL PRIMARY KEY, LastSent datetimeoffset(0) NOT NULL);
GO

/* ----------------------------------------------- Part 4. Recovery models (2.1, 5.1)
   OrderDesk was SIMPLE: no log backups were possible, so a day's orders could be lost.
   DocImages was BULK_LOGGED: a log that holds a bulk load cannot be restored to a point
   inside it. Both must be FULL for 15 minutes and point in time to hold. */
IF (SELECT recovery_model FROM sys.databases WHERE name = N'OrderDesk') <> 1
    ALTER DATABASE OrderDesk SET RECOVERY FULL;
IF (SELECT recovery_model FROM sys.databases WHERE name = N'DocImages') <> 1
    ALTER DATABASE DocImages SET RECOVERY FULL;
GO
DECLARE @p nvarchar(400), @n sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT DatabaseName FROM wrp.DatabaseConfig;
OPEN c; FETCH NEXT FROM c INTO @n;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @p = N'B:\SQLBackup\WRP-SQL1\' + @n;
    EXEC master.dbo.xp_create_subdir @p;        -- no error if it is already there
    FETCH NEXT FROM c INTO @n;
END;
CLOSE c; DEALLOCATE c;
GO

/* ------------------------------------------------------- Part 5. Taking the backups */
CREATE OR ALTER FUNCTION wrp.JobRunning (@Job sysname) RETURNS bit AS
BEGIN
    RETURN CASE WHEN EXISTS
      (SELECT 1 FROM dbo.sysjobactivity a JOIN dbo.sysjobs j ON j.job_id = a.job_id
       WHERE j.name = @Job AND a.session_id = (SELECT MAX(session_id) FROM dbo.syssessions)
         AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL) THEN 1 ELSE 0 END;
END;
GO
/* Clause 4.1. Minutes until the next closed period; 0 = closed now.
   Closed: Mon-Fri 06:30-19:05 (service hours, then room for the 19:00 load to start),
   Sat 07:30-13:00, Sun 01:00-01:05 (room for index maintenance to start).
   The load and maintenance themselves are waited for in wrp.WaitForWindow.
   Day number 0 = Monday, whatever the language setting. */
CREATE OR ALTER FUNCTION wrp.MinutesToBlock (@t datetime2(0)) RETURNS int AS
BEGIN
    DECLARE @d0 datetime2(0) = CONVERT(date,@t), @r int;
    SELECT @r = MIN(CASE WHEN @t >= x.s THEN 0 ELSE DATEDIFF(MINUTE,@t,x.s) END)
    FROM (SELECT DATEADD(MINUTE,b.f,DATEADD(DAY,o.n,@d0)) AS s, DATEADD(MINUTE,b.u,DATEADD(DAY,o.n,@d0)) AS e
          FROM (VALUES (0),(1),(2),(3),(4),(5),(6),(7)) o(n)
          JOIN (VALUES (0,390,1145),(1,390,1145),(2,390,1145),(3,390,1145),(4,390,1145),
                       (5,450,780),(6,60,65)) b(dow,f,u)
            ON b.dow = DATEDIFF(DAY,'19000101',DATEADD(DAY,o.n,@d0)) % 7) x
    WHERE x.e > @t;
    RETURN @r;
END;
GO
/* Waits for the county load or index maintenance, then checks that @Need minutes are
   left. @Ok = 0 means do not start: the caller reports it and the job fails by e-mail. */
CREATE OR ALTER PROCEDURE wrp.WaitForWindow @Need int, @Ok bit OUTPUT AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @m int, @dow int, @now datetime2(0), @waited int = 0;
    SET @Ok = 0;
    WHILE @waited < 600
    BEGIN
        SET @now = SYSDATETIME();
        SET @m   = wrp.MinutesToBlock(@now);
        SET @dow = DATEDIFF(DAY,'19000101',@now) % 7;
        IF wrp.JobRunning(N'WRP County Load') = 0 AND wrp.JobRunning(N'WRP Index Maintenance') = 0
        BEGIN
            IF @m >= @Need BEGIN SET @Ok = 1; RETURN; END;
            /* closed only because the load or maintenance is about to start: wait for it */
            IF NOT (@m = 0 AND (   (@dow < 5 AND CONVERT(time(0),@now) >= '18:30')
                                OR (@dow = 6 AND CONVERT(time(0),@now) <  '01:05')))
                RETURN;
        END;
        WAITFOR DELAY '00:01:00';
        SET @waited += 1;
    END;
END;
GO
/* One backup of one database. Compressed, checksummed, AES-256, verified (3.2, 3.3).
   Name: server_database_type_yyyymmdd_hhmmss-utcoffset (3.5). The offset keeps names
   distinct and in order in the hour that repeats each November.
   Errors are tested with @@ERROR, not TRY/CATCH, so that the real message reaches the
   job history and not only 3013. */
CREATE OR ALTER PROCEDURE wrp.TakeBackup @Db sysname, @Kind varchar(8), @Rc int OUTPUT AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @need int, @ok bit, @t datetimeoffset(0), @file nvarchar(200), @path nvarchar(400),
            @sql nvarchar(max), @id int, @e int;
    SET @Rc = 1;
    IF @Kind <> 'LOG'                                           -- log backups run at all hours (4.2)
    BEGIN
        SELECT @need = CASE WHEN @Kind = 'DIFF' THEN DiffMin ELSE FullMin END
        FROM wrp.DatabaseConfig WHERE DatabaseName = @Db;
        EXEC wrp.WaitForWindow @need, @ok OUTPUT;
        IF @ok = 0
        BEGIN
            RAISERROR('%s %s was not started: it would run into a closed period (clause 4.1).',16,1,@Db,@Kind);
            RETURN;
        END;
    END;
    SET @t = SYSDATETIMEOFFSET();
    SET @file = N'WRP-SQL1_' + @Db + N'_' + @Kind + N'_' + CONVERT(char(8),@t,112) + N'_'
              + REPLACE(CONVERT(char(8),@t,108),':','') + REPLACE(DATENAME(TZOFFSET,@t),':','')
              + CASE WHEN @Kind = 'LOG' THEN N'.trn' ELSE N'.bak' END;
    SET @path = N'B:\SQLBackup\WRP-SQL1\' + @Db + N'\' + @file;
    INSERT wrp.BackupLog (DatabaseName,Kind,StartedAt,FileName,LocalPath,Status)
    VALUES (@Db,@Kind,@t,@file,@path,'RUNNING');
    SET @id = SCOPE_IDENTITY();

    SET @sql = N'BACKUP ' + CASE WHEN @Kind = 'LOG' THEN N'LOG ' ELSE N'DATABASE ' END + QUOTENAME(@Db)
             + N' TO DISK = @p WITH INIT, FORMAT, CHECKSUM, COMPRESSION,'
             + N' ENCRYPTION (ALGORITHM = AES_256, SERVER CERTIFICATE = WRP_BackupCert)'
             + CASE @Kind WHEN 'DIFF'     THEN N', DIFFERENTIAL'
                          WHEN 'MONTHEND' THEN N', COPY_ONLY'   -- leaves the week's differentials based on Sunday's full
                          ELSE N'' END + N';';
    EXEC @e = sp_executesql @sql, N'@p nvarchar(400)', @p = @path;
    SELECT @e = CASE WHEN @@ERROR <> 0 THEN @@ERROR ELSE ISNULL(@e,1) END;
    UPDATE wrp.BackupLog SET FinishedAt = SYSDATETIMEOFFSET(),
           Status = CASE WHEN @e <> 0 THEN 'FAILED' WHEN @Kind = 'LOG' THEN 'OK' ELSE 'RUNNING' END
    WHERE BackupId = @id;
    IF @e <> 0 RETURN;

    IF @Kind <> 'LOG'
    BEGIN
        EXEC @e = sp_executesql N'RESTORE VERIFYONLY FROM DISK = @p WITH CHECKSUM;', N'@p nvarchar(400)', @p = @path;
        SELECT @e = CASE WHEN @@ERROR <> 0 THEN @@ERROR ELSE ISNULL(@e,1) END;
        UPDATE wrp.BackupLog SET Status = CASE WHEN @e = 0 THEN 'OK' ELSE 'FAILED' END,
               VerifiedAt = CASE WHEN @e = 0 THEN SYSDATETIMEOFFSET() END
        WHERE BackupId = @id;
        IF @e <> 0 RETURN;
    END;
    SET @Rc = 0;
END;
GO
/* Every 5 minutes. One database failing does not stop the others. */
CREATE OR ALTER PROCEDURE wrp.LogBackups AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @d sysname, @rc int, @bad int = 0;
    DECLARE c CURSOR LOCAL FAST_FORWARD FOR
        SELECT DatabaseName FROM wrp.DatabaseConfig WHERE Class = 'A' ORDER BY NightlyOrder;
    OPEN c; FETCH NEXT FROM c INTO @d;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        /* Null until the first full after a change from SIMPLE. If it lasts, wrp.Watchdog reports it. */
        IF (SELECT last_log_backup_lsn FROM sys.database_recovery_status WHERE database_id = DB_ID(@d)) IS NULL
            PRINT @d + N': no full backup yet to start the log chain; skipped.';
        ELSE
        BEGIN
            EXEC wrp.TakeBackup @d, 'LOG', @rc OUTPUT;
            IF @rc <> 0 SET @bad += 1;
        END;
        FETCH NEXT FROM c INTO @d;
    END;
    CLOSE c; DEALLOCATE c;
    IF @bad > 0 RAISERROR('%d log backup(s) failed.',16,1,@bad);
END;
GO
/* Last step of the log job: the copy step must run even when a backup failed, so the
   failure is raised again here to make the job fail and send its e-mail (6.1). */
CREATE OR ALTER PROCEDURE wrp.ReportLogFailures AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @list nvarchar(400);
    SELECT @list = STRING_AGG(c.DatabaseName, N', ')
    FROM wrp.DatabaseConfig c
    CROSS APPLY (SELECT TOP (1) b.Status FROM wrp.BackupLog b
                 WHERE b.DatabaseName = c.DatabaseName AND b.Kind = 'LOG' ORDER BY b.BackupId DESC) x
    WHERE c.Class = 'A' AND x.Status = 'FAILED';
    IF @list IS NOT NULL RAISERROR('Latest log backup failed for: %s',16,1,@list);
END;
GO
/* Sunday. CHECKDB, then full, then verify, one database at a time (3.4).
   If CHECKDB finds damage the backup is still taken and the operator is told: the
   earlier fulls are still held, and a copy of a damaged database is better than none. */
CREATE OR ALTER PROCEDURE wrp.WeeklyFull AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @d sysname, @need int, @ok bit, @e int, @id int, @rc int, @bad int = 0, @sql nvarchar(400);
    EXEC @rc = sp_getapplock @Resource = N'WRP_DATA_BACKUP', @LockMode = 'Exclusive', @LockOwner = 'Session', @LockTimeout = 21600000;
    IF @rc < 0 BEGIN RAISERROR('Another full or differential run has held the lock for 6 hours.',16,1); RETURN; END;
    DECLARE c CURSOR LOCAL FAST_FORWARD FOR
        SELECT DatabaseName, CheckMin FROM wrp.DatabaseConfig WHERE Class IN ('A','B') ORDER BY WeeklyOrder;
    OPEN c; FETCH NEXT FROM c INTO @d, @need;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        EXEC wrp.WaitForWindow @need, @ok OUTPUT;
        IF @ok = 0
        BEGIN
            RAISERROR('CHECKDB of %s was not started: it would run into a closed period. Its full was not taken either.',16,1,@d);
            SET @bad += 1;
        END
        ELSE
        BEGIN
            INSERT wrp.IntegrityLog (DatabaseName,StartedAt,Status) VALUES (@d,SYSDATETIMEOFFSET(),'RUNNING');
            SET @id = SCOPE_IDENTITY();
            SET @sql = N'DBCC CHECKDB (' + QUOTENAME(@d) + N') WITH NO_INFOMSGS, ALL_ERRORMSGS;';
            EXEC @e = sp_executesql @sql;
            SELECT @e = CASE WHEN @@ERROR <> 0 THEN @@ERROR ELSE ISNULL(@e,1) END;
            UPDATE wrp.IntegrityLog SET FinishedAt = SYSDATETIMEOFFSET(), Status = CASE WHEN @e = 0 THEN 'OK' ELSE 'FAILED' END
            WHERE CheckId = @id;
            IF @e <> 0 SET @bad += 1;
            EXEC wrp.TakeBackup @d, 'FULL', @rc OUTPUT;
            IF @rc <> 0 SET @bad += 1;
        END;
        FETCH NEXT FROM c INTO @d, @need;
    END;
    CLOSE c; DEALLOCATE c;
    EXEC sp_releaseapplock @Resource = N'WRP_DATA_BACKUP', @LockOwner = 'Session';
    IF @bad > 0 RAISERROR('Weekly run: %d check(s) or backup(s) failed or did not run.',16,1,@bad);
END;
GO
/* Nightly. Differentials for A and B, fulls for the system databases, and on the last
   calendar day of the month the Month-End Copy (5.3).
   A differential is useless without the full it is based on. If the newest full that
   SQL Server knows of is not one of ours, verified (someone took a full without
   COPY_ONLY, or Sunday's failed), a new full is taken in its place and reported.
   To repeat a missed month-end copy:  EXEC wrp.Nightly @MonthEnd = '20261231' */
CREATE OR ALTER PROCEDURE wrp.Nightly @MonthEnd date = NULL AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @d sysname, @class char(1), @kind varchar(8), @rc int, @bad int = 0, @rebased int = 0,
            @today date = SYSDATETIME();         -- fixed here, in case waiting runs past midnight
    IF @MonthEnd IS NULL AND @today = EOMONTH(@today) SET @MonthEnd = @today;
    EXEC @rc = sp_getapplock @Resource = N'WRP_DATA_BACKUP', @LockMode = 'Exclusive', @LockOwner = 'Session', @LockTimeout = 21600000;
    IF @rc < 0 BEGIN RAISERROR('Another full or differential run has held the lock for 6 hours.',16,1); RETURN; END;

    DECLARE c CURSOR LOCAL FAST_FORWARD FOR
        SELECT DatabaseName, Class FROM wrp.DatabaseConfig ORDER BY NightlyOrder;
    OPEN c; FETCH NEXT FROM c INTO @d, @class;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SET @kind = 'FULL';
        IF @class <> 'S'
        BEGIN
            IF EXISTS (SELECT 1 FROM
                  (SELECT TOP (1) m.physical_device_name AS p
                   FROM dbo.backupset s JOIN dbo.backupmediafamily m ON m.media_set_id = s.media_set_id
                   WHERE s.database_name = @d AND s.type = 'D' AND s.is_copy_only = 0
                   ORDER BY s.backup_finish_date DESC, s.backup_set_id DESC) n
                JOIN wrp.BackupLog b ON b.LocalPath = n.p AND b.Kind = 'FULL' AND b.Status = 'OK')
                SET @kind = 'DIFF';
            ELSE
            BEGIN
                SET @rebased += 1;
                PRINT @d + N': latest full is not a verified one of ours; taking a full instead of a differential.';
            END;
        END;
        EXEC wrp.TakeBackup @d, @kind, @rc OUTPUT;
        IF @rc <> 0 SET @bad += 1;
        FETCH NEXT FROM c INTO @d, @class;
    END;
    CLOSE c; DEALLOCATE c;

    IF @MonthEnd IS NOT NULL
    BEGIN
        DECLARE m CURSOR LOCAL FAST_FORWARD FOR
            SELECT DatabaseName FROM wrp.DatabaseConfig k
            WHERE Class IN ('A','B') AND NOT EXISTS
                  (SELECT 1 FROM wrp.BackupLog b WHERE b.DatabaseName = k.DatabaseName AND b.Kind = 'MONTHEND'
                     AND b.Status = 'OK' AND CONVERT(date,b.StartedAt) BETWEEN @MonthEnd AND DATEADD(DAY,5,@MonthEnd))
            ORDER BY NightlyOrder;
        OPEN m; FETCH NEXT FROM m INTO @d;
        WHILE @@FETCH_STATUS = 0
        BEGIN
            EXEC wrp.TakeBackup @d, 'MONTHEND', @rc OUTPUT;
            IF @rc <> 0 SET @bad += 1;
            FETCH NEXT FROM m INTO @d;
        END;
        CLOSE m; DEALLOCATE m;
    END;
    EXEC sp_releaseapplock @Resource = N'WRP_DATA_BACKUP', @LockOwner = 'Session';
    IF @bad > 0 OR @rebased > 0
        RAISERROR('Nightly run: %d backup(s) failed or did not run; %d full(s) taken in place of differentials.',16,1,@bad,@rebased);
END;
GO

/* ------------------------------------------------------ Part 6. Copying (2.2, 4.3)
   Two lanes in two jobs, so a large file cannot hold up a log. A file not yet copied is
   picked up again on the next run, so an outage of the line mends itself.
   A differential is not copied before the full it rests on. */
CREATE OR ALTER PROCEDURE wrp.GetCopyList @Lane varchar(5) AS
BEGIN
    SET NOCOUNT ON;
    SELECT b.BackupId, b.FileName, b.LocalPath, N'\\FW-VAULT1\sqlvault\WRP-SQL1\' + b.DatabaseName AS VaultDir
    FROM wrp.BackupLog b
    WHERE b.Status = 'OK' AND b.CopiedAt IS NULL AND b.LocalDeletedAt IS NULL
      AND (   (@Lane = 'LOG'   AND b.Kind = 'LOG')
           OR (@Lane = 'LARGE' AND b.Kind IN ('FULL','MONTHEND'))
           OR (@Lane = 'LARGE' AND b.Kind = 'DIFF'
               AND (SELECT TOP (1) f.CopiedAt FROM wrp.BackupLog f
                    WHERE f.DatabaseName = b.DatabaseName AND f.Kind = 'FULL' AND f.Status = 'OK'
                      AND f.StartedAt < b.StartedAt ORDER BY f.StartedAt DESC) IS NOT NULL))
    ORDER BY b.StartedAt, b.BackupId;
END;
GO
CREATE OR ALTER PROCEDURE wrp.MarkCopied @BackupId int AS
    UPDATE wrp.BackupLog SET CopiedAt = SYSDATETIMEOFFSET() WHERE BackupId = @BackupId;
GO

/* ------------------------------------------- Part 7. Retention and watchdog (5, 6.2)
   A point 14 days back needs the full BEFORE that point and everything since. So for
   each database and each site we find the newest verified full that finished at least
   15 days ago (one day to spare) and delete only what is older than it. If fulls stop
   succeeding, deletion stops too. With Sunday fulls, files are held up to 22 days.
   Month-End Copies: 13 months at the vault; on B: only until they have been copied. */
CREATE OR ALTER PROCEDURE wrp.GetDeleteList AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @now datetimeoffset(0) = SYSDATETIMEOFFSET();
    UPDATE wrp.BackupLog SET Status = 'FAILED' WHERE Status = 'RUNNING' AND StartedAt < DATEADD(DAY,-1,@now); -- server stopped mid-backup
    WITH keep AS
    (   SELECT c.DatabaseName,
               (SELECT MAX(f.StartedAt) FROM wrp.BackupLog f WHERE f.DatabaseName = c.DatabaseName AND f.Kind = 'FULL'
                   AND f.Status = 'OK' AND f.LocalDeletedAt IS NULL AND f.FinishedAt <= DATEADD(DAY,-15,@now)) AS LocalFrom,
               (SELECT MAX(f.StartedAt) FROM wrp.BackupLog f WHERE f.DatabaseName = c.DatabaseName AND f.Kind = 'FULL'
                   AND f.Status = 'OK' AND f.CopiedAt IS NOT NULL AND f.VaultDeletedAt IS NULL
                   AND f.FinishedAt <= DATEADD(DAY,-15,@now)) AS VaultFrom
        FROM wrp.DatabaseConfig c )
    SELECT b.BackupId, 'LOCAL' AS Site, b.LocalPath AS Path
    FROM wrp.BackupLog b JOIN keep k ON k.DatabaseName = b.DatabaseName
    WHERE b.LocalDeletedAt IS NULL
      AND (   (b.Status = 'OK' AND b.Kind <> 'MONTHEND' AND b.FinishedAt < k.LocalFrom)
           OR (b.Status = 'OK' AND b.Kind =  'MONTHEND' AND b.CopiedAt IS NOT NULL)
           OR (b.Status = 'FAILED' AND b.StartedAt < DATEADD(DAY,-2,@now)))
    UNION ALL
    SELECT b.BackupId, 'VAULT', N'\\FW-VAULT1\sqlvault\WRP-SQL1\' + b.DatabaseName + N'\' + b.FileName
    FROM wrp.BackupLog b JOIN keep k ON k.DatabaseName = b.DatabaseName
    WHERE b.CopiedAt IS NOT NULL AND b.VaultDeletedAt IS NULL
      AND (   (b.Kind <> 'MONTHEND' AND b.FinishedAt < k.VaultFrom)
           OR (b.Kind =  'MONTHEND' AND b.StartedAt < DATEADD(MONTH,-13,@now)));
END;
GO
CREATE OR ALTER PROCEDURE wrp.MarkDeleted @BackupId int, @Site varchar(5) AS
    UPDATE wrp.BackupLog
    SET LocalDeletedAt = CASE WHEN @Site = 'LOCAL' THEN SYSDATETIMEOFFSET() ELSE LocalDeletedAt END,
        VaultDeletedAt = CASE WHEN @Site = 'VAULT' THEN SYSDATETIMEOFFSET() ELSE VaultDeletedAt END
    WHERE BackupId = @BackupId;
GO
/* 1 when every Class A and B database has a verified full at the vault. Until then the
   old job's files on B: are not touched. After that they go at 5 days old, as before. */
CREATE OR ALTER PROCEDURE wrp.OldFilesMayGo AS
    SELECT CASE WHEN EXISTS (SELECT 1 FROM wrp.DatabaseConfig c WHERE c.Class IN ('A','B') AND NOT EXISTS
        (SELECT 1 FROM wrp.BackupLog b WHERE b.DatabaseName = c.DatabaseName AND b.Kind = 'FULL'
           AND b.Status = 'OK' AND b.CopiedAt IS NOT NULL)) THEN 0 ELSE 1 END AS Ok;
GO
CREATE OR ALTER PROCEDURE wrp.TrimHistory AS
BEGIN
    DECLARE @old datetime = DATEADD(DAY,-60,GETDATE());
    EXEC dbo.sp_delete_backuphistory @oldest_date = @old;
    DELETE wrp.BackupLog WHERE StartedAt < DATEADD(MONTH,-14,SYSDATETIMEOFFSET()) AND LocalDeletedAt IS NOT NULL
        AND (VaultDeletedAt IS NOT NULL OR CopiedAt IS NULL);
END;
GO
/* Clause 6.2. Works from what reached the vault, so it catches a job that never ran, a
   disabled job, a stuck copy and a line that is down. Age counts from the START of the
   backup. Runs every 5 minutes, so the mail goes within 10. The same alert repeats
   hourly while it lasts. */
CREATE OR ALTER PROCEDURE wrp.Watchdog AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @now datetimeoffset(0) = SYSDATETIMEOFFSET(), @body nvarchar(max), @to nvarchar(200), @rc int,
            @lastEom date = EOMONTH(SYSDATETIME(),-1);
    DECLARE @a TABLE (AlertKey nvarchar(200) PRIMARY KEY, Txt nvarchar(500));

    INSERT @a
    SELECT N'LOG ' + c.DatabaseName, c.DatabaseName + N': newest log backup at the vault is more than 15 minutes old. Started '
           + ISNULL(CONVERT(nvarchar(30),x.s,120), N'(none yet)')
    FROM wrp.DatabaseConfig c
    OUTER APPLY (SELECT MAX(StartedAt) s FROM wrp.BackupLog b
                 WHERE b.DatabaseName = c.DatabaseName AND b.Kind = 'LOG' AND b.CopiedAt IS NOT NULL) x
    WHERE c.Class = 'A' AND c.LogMonitorFrom < @now
      AND DATEDIFF(SECOND, ISNULL(x.s,c.LogMonitorFrom), @now) > 900;

    INSERT @a
    SELECT N'DATA ' + c.DatabaseName, c.DatabaseName + N': newest full or differential at the vault is more than 26 hours old. Started '
           + ISNULL(CONVERT(nvarchar(30),x.s,120), N'(none yet)')
    FROM wrp.DatabaseConfig c
    OUTER APPLY (SELECT MAX(StartedAt) s FROM wrp.BackupLog b
                 WHERE b.DatabaseName = c.DatabaseName AND b.Kind <> 'LOG' AND b.CopiedAt IS NOT NULL) x
    WHERE DATEDIFF(SECOND, ISNULL(x.s,c.DataMonitorFrom), @now) > 93600;

    INSERT @a
    SELECT N'SLOWCOPY ' + FileName, FileName + N': finished more than 6 hours ago and not yet at the vault (4.3).'
    FROM wrp.BackupLog WHERE Kind <> 'LOG' AND Status = 'OK' AND CopiedAt IS NULL AND LocalDeletedAt IS NULL
      AND FinishedAt < DATEADD(HOUR,-6,@now);

    INSERT @a
    SELECT N'WEEK ' + c.DatabaseName, c.DatabaseName + N': no good weekly full, or no clean integrity check, in 8 days (3.4).'
    FROM wrp.DatabaseConfig c
    WHERE c.Class IN ('A','B') AND c.DataMonitorFrom < DATEADD(DAY,-8,@now)
      AND (   NOT EXISTS (SELECT 1 FROM wrp.BackupLog b WHERE b.DatabaseName = c.DatabaseName AND b.Kind = 'FULL'
                            AND b.Status = 'OK' AND b.StartedAt > DATEADD(DAY,-8,@now))
           OR NOT EXISTS (SELECT 1 FROM wrp.IntegrityLog i WHERE i.DatabaseName = c.DatabaseName
                            AND i.Status = 'OK' AND i.StartedAt > DATEADD(DAY,-8,@now)));

    INSERT @a
    SELECT N'MONTHEND ' + c.DatabaseName, c.DatabaseName + N': Month-End Copy for ' + CONVERT(nvarchar(10),@lastEom,120)
           + N' is not at the vault (5.3). Tonight, after the load: EXEC msdb.wrp.Nightly @MonthEnd = ''' + CONVERT(char(8),@lastEom,112) + N''''
    FROM wrp.DatabaseConfig c
    WHERE c.Class IN ('A','B') AND CONVERT(date,c.DataMonitorFrom) <= @lastEom
      AND SYSDATETIME() > DATEADD(HOUR,36,CONVERT(datetime2(0),@lastEom))        -- from noon on the 1st
      AND NOT EXISTS (SELECT 1 FROM wrp.BackupLog b WHERE b.DatabaseName = c.DatabaseName AND b.Kind = 'MONTHEND'
                        AND b.CopiedAt IS NOT NULL AND CONVERT(date,b.StartedAt) BETWEEN @lastEom AND DATEADD(DAY,5,@lastEom));

    DELETE s FROM wrp.AlertState s WHERE NOT EXISTS (SELECT 1 FROM @a a WHERE a.AlertKey = s.AlertKey);
    DELETE a FROM @a a JOIN wrp.AlertState s ON s.AlertKey = a.AlertKey WHERE s.LastSent > DATEADD(MINUTE,-60,@now);
    IF NOT EXISTS (SELECT 1 FROM @a) RETURN;

    SELECT @body = STRING_AGG(CONVERT(nvarchar(max),Txt), NCHAR(13)+NCHAR(10)) FROM @a;
    SELECT @to = email_address FROM dbo.sysoperators WHERE name = N'WRP On-Call';
    EXEC @rc = dbo.sp_send_dbmail @profile_name = N'WRP Alerts', @recipients = @to,
         @subject = N'WRP-SQL1 BACKUP ALERT: protection is out of date', @body = @body, @importance = 'High';
    IF @rc <> 0 BEGIN RAISERROR('The watchdog could not send its mail.',16,1); RETURN; END;
    UPDATE s SET LastSent = @now FROM wrp.AlertState s JOIN @a a ON a.AlertKey = s.AlertKey;
    INSERT wrp.AlertState SELECT AlertKey, @now FROM @a a WHERE NOT EXISTS (SELECT 1 FROM wrp.AlertState s WHERE s.AlertKey = a.AlertKey);
END;
GO

/* ------------------------------------------------------------------ Part 8. Agent jobs
   All owned by sa, so steps run as WRP\svc_sqlagent, which has modify rights on both
   backup folders. notify_level_email = 2: mail to WRP On-Call on failure (6.1).
   T-SQL is called through sqlcmd because a native T-SQL step stops at its first error
   and the remaining databases would be missed. #StartJob replaces a job unless it is
   running; @Make = 0 then means leave it as it is. */
CREATE PROCEDURE #StartJob @Job sysname, @Desc nvarchar(500), @Make bit OUTPUT AS
BEGIN
    SET NOCOUNT ON;
    SET @Make = 1;
    IF msdb.wrp.JobRunning(@Job) = 1
    BEGIN
        SET @Make = 0;
        PRINT @Job + N' is running now; left as it is.';
        RETURN;
    END;
    IF EXISTS (SELECT 1 FROM msdb.dbo.sysjobs WHERE name = @Job)
        EXEC msdb.dbo.sp_delete_job @job_name = @Job, @delete_history = 0;
    EXEC msdb.dbo.sp_add_job @job_name = @Job, @enabled = 1, @description = @Desc, @owner_login_name = N'sa',
         @category_name = N'Database Maintenance', @notify_level_eventlog = 2,
         @notify_level_email = 2, @notify_email_operator_name = N'WRP On-Call';
    EXEC msdb.dbo.sp_add_jobserver @job_name = @Job, @server_name = N'(local)';
END;
GO

/* The copy script, used by jobs 1 and 4. It copies into _incoming and then renames, so a
   half-copied file is never found under its real name. robocopy codes 8 and up are errors.
   (Do not use a dollar sign followed by a bracket in this text: Agent and sqlcmd would
   both take it for one of their own variables.) */
CREATE TABLE #Ps (Name varchar(10) PRIMARY KEY, Body nvarchar(max));
INSERT #Ps VALUES ('COPY', N'
$ErrorActionPreference = ''Stop''
Set-Location C:\
$lane = ''@@LANE@@''
$inc = ''\\FW-VAULT1\sqlvault\WRP-SQL1\_incoming\'' + $lane
$cn = New-Object System.Data.SqlClient.SqlConnection ''Server=WRP-SQL1;Database=msdb;Integrated Security=SSPI;TrustServerCertificate=True''
$cn.Open()
$cmd = $cn.CreateCommand()
$cmd.CommandText = "EXEC wrp.GetCopyList @Lane = ''$lane''"
$list = New-Object System.Data.DataTable
$list.Load($cmd.ExecuteReader())
$bad = 0
if ($list.Rows.Count -gt 0) { New-Item -ItemType Directory -Force -Path $inc | Out-Null }
foreach ($r in $list.Rows) {
  try {
    $src = Get-Item -LiteralPath $r.LocalPath
    New-Item -ItemType Directory -Force -Path $r.VaultDir | Out-Null
    & robocopy.exe $src.DirectoryName $inc $r.FileName /J /R:1 /W:5 /NP /NJH /NJS | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "robocopy code $LASTEXITCODE" }
    $tmp = Join-Path $inc $r.FileName
    $got = Get-Item -LiteralPath $tmp
    if ($got.Length -ne $src.Length) { throw ''size differs after the copy'' }
    $final = Join-Path $r.VaultDir $r.FileName
    Move-Item -LiteralPath $tmp -Destination $final -Force
    $cmd.CommandText = "EXEC wrp.MarkCopied @BackupId = " + $r.BackupId
    [void]$cmd.ExecuteNonQuery()
  } catch {
    $bad = $bad + 1
    Write-Output ("FAILED " + $r.FileName + ": " + $_.Exception.Message)
    if ($bad -ge 3) { break }
  }
}
$cn.Close()
if ($bad -gt 0) { throw "$bad file(s) could not be copied to the vault." }
'), ('DELETE', N'
$ErrorActionPreference = ''Stop''
Set-Location C:\
$cn = New-Object System.Data.SqlClient.SqlConnection ''Server=WRP-SQL1;Database=msdb;Integrated Security=SSPI;TrustServerCertificate=True''
$cn.Open()
$cmd = $cn.CreateCommand()
$cmd.CommandTimeout = 600
$cmd.CommandText = ''EXEC wrp.GetDeleteList''
$list = New-Object System.Data.DataTable
$list.Load($cmd.ExecuteReader())
$bad = 0
foreach ($root in ''B:\SQLBackup\WRP-SQL1'', ''\\FW-VAULT1\sqlvault\WRP-SQL1'') {
  if (-not (Test-Path -LiteralPath $root)) { throw "$root cannot be reached; nothing deleted." }
}
foreach ($r in $list.Rows) {
  try {
    if (Test-Path -LiteralPath $r.Path) { Remove-Item -LiteralPath $r.Path -Force }
    $cmd.CommandText = "EXEC wrp.MarkDeleted @BackupId = " + $r.BackupId + ", @Site = ''" + $r.Site + "''"
    [void]$cmd.ExecuteNonQuery()
  } catch { $bad = $bad + 1; Write-Output ("FAILED " + $r.Path + ": " + $_.Exception.Message) }
}
# files left by the old jobs
$cmd.CommandText = ''EXEC wrp.OldFilesMayGo''
if ($cmd.ExecuteScalar() -eq 1) {
  $limit = [DateTime]::Now.AddDays(-5)
  $old = Get-ChildItem -LiteralPath ''B:\SQLBackup'' -Recurse -File | Where-Object {
    $_.FullName -notlike ''B:\SQLBackup\WRP-SQL1\*'' -and (''.bak'',''.trn'') -contains $_.Extension -and $_.LastWriteTime -lt $limit }
  foreach ($f in $old) {
    try { Remove-Item -LiteralPath $f.FullName -Force }
    catch { $bad = $bad + 1; Write-Output ("FAILED " + $f.FullName + ": " + $_.Exception.Message) }
  }
}
$cmd.CommandText = ''EXEC wrp.TrimHistory''
[void]$cmd.ExecuteNonQuery()
$cn.Close()
if ($bad -gt 0) { throw "$bad file(s) could not be deleted." }
');
GO

/* Job 1. Logs every 5 minutes, so that with the copy the loss stays well under 15 (2.1, 4.2, 4.3) */
DECLARE @mk bit, @ps nvarchar(max);
SELECT @ps = REPLACE(Body,N'@@LANE@@',N'LOG') FROM #Ps WHERE Name = 'COPY';
EXEC #StartJob N'WRP BK 1 Log Backup and Copy', N'Schedule C 2.1, 4.2, 4.3. Every 5 minutes.', @mk OUTPUT;
IF @mk = 1
BEGIN
    EXEC dbo.sp_add_jobstep @job_name = N'WRP BK 1 Log Backup and Copy', @step_id = 1, @step_name = N'Back up logs', @subsystem = N'CmdExec',
         @command = N'sqlcmd -S WRP-SQL1 -E -C -d msdb -b -I -Q "EXEC wrp.LogBackups"', @on_success_action = 3, @on_fail_action = 3;
    EXEC dbo.sp_add_jobstep @job_name = N'WRP BK 1 Log Backup and Copy', @step_id = 2, @step_name = N'Copy logs to vault', @subsystem = N'PowerShell',
         @command = @ps, @on_success_action = 3, @on_fail_action = 2;
    EXEC dbo.sp_add_jobstep @job_name = N'WRP BK 1 Log Backup and Copy', @step_id = 3, @step_name = N'Report backup failures', @subsystem = N'CmdExec',
         @command = N'sqlcmd -S WRP-SQL1 -E -C -d msdb -b -I -Q "EXEC wrp.ReportLogFailures"', @on_success_action = 1, @on_fail_action = 2;
    EXEC dbo.sp_add_jobschedule @job_name = N'WRP BK 1 Log Backup and Copy', @name = N'Every 5 minutes', @freq_type = 4, @freq_interval = 1,
         @freq_subday_type = 4, @freq_subday_interval = 5, @active_start_time = 0, @active_end_time = 235959;
END;
GO
/* Job 2. Sunday 04:15, after index maintenance (01:00, done before 04:00). Taken before it,
   every differential of the week would carry the rebuilt indexes, about 135 GB. */
DECLARE @mk bit;
EXEC #StartJob N'WRP BK 2 Weekly Check and Full', N'Schedule C 3.2, 3.4, 4.1. Sunday 04:15.', @mk OUTPUT;
IF @mk = 1
BEGIN
    EXEC dbo.sp_add_jobstep @job_name = N'WRP BK 2 Weekly Check and Full', @step_id = 1, @step_name = N'CHECKDB, full, verify', @subsystem = N'CmdExec',
         @command = N'sqlcmd -S WRP-SQL1 -E -C -d msdb -b -I -Q "EXEC wrp.WeeklyFull"';
    EXEC dbo.sp_add_jobschedule @job_name = N'WRP BK 2 Weekly Check and Full', @name = N'Sunday 0415', @freq_type = 8, @freq_interval = 1,
         @freq_recurrence_factor = 1, @freq_subday_type = 1, @active_start_time = 41500;
END;
GO
/* Job 3. Sunday night is included: without it Class B would go 42 hours, Sunday to Monday. */
DECLARE @mk bit;
EXEC #StartJob N'WRP BK 3 Nightly and Month-End', N'Schedule C 2.1, 4.1, 5.3. Sun-Fri 22:30, Sat 19:00.', @mk OUTPUT;
IF @mk = 1
BEGIN
    EXEC dbo.sp_add_jobstep @job_name = N'WRP BK 3 Nightly and Month-End', @step_id = 1, @step_name = N'Differentials, system fulls, month-end', @subsystem = N'CmdExec',
         @command = N'sqlcmd -S WRP-SQL1 -E -C -d msdb -b -I -Q "EXEC wrp.Nightly"';
    EXEC dbo.sp_add_jobschedule @job_name = N'WRP BK 3 Nightly and Month-End', @name = N'Sun-Fri 2230', @freq_type = 8, @freq_interval = 63,
         @freq_recurrence_factor = 1, @freq_subday_type = 1, @active_start_time = 223000;
    EXEC dbo.sp_add_jobschedule @job_name = N'WRP BK 3 Nightly and Month-End', @name = N'Saturday 1900', @freq_type = 8, @freq_interval = 64,
         @freq_recurrence_factor = 1, @freq_subday_type = 1, @active_start_time = 190000;
END;
GO
/* Job 4. Large files, in their own lane (4.3) */
DECLARE @mk bit, @ps nvarchar(max);
SELECT @ps = REPLACE(Body,N'@@LANE@@',N'LARGE') FROM #Ps WHERE Name = 'COPY';
EXEC #StartJob N'WRP BK 4 Copy Full and Diff', N'Schedule C 4.3. Every 10 minutes.', @mk OUTPUT;
IF @mk = 1
BEGIN
    EXEC dbo.sp_add_jobstep @job_name = N'WRP BK 4 Copy Full and Diff', @step_id = 1, @step_name = N'Copy to vault', @subsystem = N'PowerShell', @command = @ps;
    EXEC dbo.sp_add_jobschedule @job_name = N'WRP BK 4 Copy Full and Diff', @name = N'Every 10 minutes', @freq_type = 4, @freq_interval = 1,
         @freq_subday_type = 4, @freq_subday_interval = 10, @active_start_time = 300, @active_end_time = 235959;
END;
GO
/* Job 5. Deletion (5.4) */
DECLARE @mk bit, @ps nvarchar(max);
SELECT @ps = Body FROM #Ps WHERE Name = 'DELETE';
EXEC #StartJob N'WRP BK 5 Delete Expired', N'Schedule C 5.1 to 5.4. Daily 05:00.', @mk OUTPUT;
IF @mk = 1
BEGIN
    EXEC dbo.sp_add_jobstep @job_name = N'WRP BK 5 Delete Expired', @step_id = 1, @step_name = N'Delete at both sites', @subsystem = N'PowerShell', @command = @ps;
    EXEC dbo.sp_add_jobschedule @job_name = N'WRP BK 5 Delete Expired', @name = N'Daily 0500', @freq_type = 4, @freq_interval = 1,
         @freq_subday_type = 1, @active_start_time = 50000;
END;
GO
/* Job 6. Watchdog (6.2) */
DECLARE @mk bit;
EXEC #StartJob N'WRP BK 6 Watchdog', N'Schedule C 6.2. Every 5 minutes.', @mk OUTPUT;
IF @mk = 1
BEGIN
    EXEC dbo.sp_add_jobstep @job_name = N'WRP BK 6 Watchdog', @step_id = 1, @step_name = N'Check age at the vault', @subsystem = N'CmdExec',
         @command = N'sqlcmd -S WRP-SQL1 -E -C -d msdb -b -I -Q "EXEC wrp.Watchdog"';
    EXEC dbo.sp_add_jobschedule @job_name = N'WRP BK 6 Watchdog', @name = N'Every 5 minutes', @freq_type = 4, @freq_interval = 1,
         @freq_subday_type = 4, @freq_subday_interval = 5, @active_start_time = 200, @active_end_time = 235959;
END;
GO

/* ---------------------------------------------------------- Part 9. Retire the old jobs
   Deleted only now that the new ones exist. Their text is kept in current_backup_jobs.sql.
   "zz_old tape copy" is disabled, has no schedule and is not touched. */
DECLARE @j sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
    SELECT name FROM dbo.sysjobs
    WHERE name IN (N'WRP Nightly Full Backup',N'WRP Hourly Log Backup',N'WRP Backup Cleanup',N'WRP CheckDB');
OPEN c; FETCH NEXT FROM c INTO @j;
WHILE @@FETCH_STATUS = 0
BEGIN
    EXEC dbo.sp_delete_job @job_name = @j, @delete_history = 0;
    PRINT N'Retired: ' + @j;
    FETCH NEXT FROM c INTO @j;
END;
CLOSE c; DEALLOCATE c;
GO

/* --------------------------------------------------------- Part 10. First full backups
   Started now, so that the new chain begins today. OrderDesk comes first; its log
   backups begin by themselves once its full is done. */
IF EXISTS (SELECT 1 FROM wrp.DatabaseConfig c WHERE c.Class IN ('A','B') AND NOT EXISTS
           (SELECT 1 FROM wrp.BackupLog b WHERE b.DatabaseName = c.DatabaseName AND b.Kind = 'FULL' AND b.Status = 'OK'))
BEGIN
    IF wrp.JobRunning(N'WRP BK 2 Weekly Check and Full') = 1
        PRINT N'The first full backups are already running.';
    ELSE IF wrp.MinutesToBlock(SYSDATETIME()) >= 600
        EXEC dbo.sp_start_job @job_name = N'WRP BK 2 Weekly Check and Full';
    ELSE
        RAISERROR('Fewer than 10 hours are open before the next closed period, so the first fulls were NOT started. Start job WRP BK 2 on Sunday after 04:00.',16,1);
END;
GO
SELECT name AS job_name, enabled FROM dbo.sysjobs WHERE name LIKE N'WRP%' ORDER BY name;
SELECT name AS database_name, recovery_model_desc FROM sys.databases ORDER BY name;
SELECT name, expiry_date, pvt_key_encryption_type_desc FROM master.sys.certificates WHERE name = N'WRP_BackupCert';
PRINT 'SETUP FINISHED';
GO
