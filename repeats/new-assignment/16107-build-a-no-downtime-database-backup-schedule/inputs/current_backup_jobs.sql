/* ---------------------------------------------------------------------
   HangarLog backup jobs now in production
   Scripted 2/9/2026 from GSO-SQL01. Jobs 1 and 2 exist on all three nodes
   and exit unless the node is primary. Job 3 exists on GSO-SQL03 only.

   2019-08-11  JR   first version (SQL01 standalone)
   2021-10-02  CM   availability group; primary check added
   2024-03-09  CM   Tier 3 on Sundays only
   --------------------------------------------------------------------- */

-- Run log, already present in DBAUtil on each node:
--   dbo.JobLog (JobLogID int identity, NodeName sysname, JobName sysname,
--               DatabaseName sysname null, StartedAt datetime2(0),
--               FinishedAt datetime2(0) null, Result varchar(20) null,
--               Detail nvarchar(2000) null)

USE DBAUtil;
GO
CREATE OR ALTER PROCEDURE dbo.usp_NightlyFull
AS
BEGIN
    SET NOCOUNT ON;

    IF ISNULL(sys.fn_hadr_is_primary_replica(N'HL_Core'), 0) <> 1
        RETURN;

    DECLARE @db sysname, @dir nvarchar(400), @stamp char(15),
            @sql nvarchar(max), @i int, @id int;

    -- Technicians can look at cards but cannot sign off from here on
    EXEC HL_Core.app.SetServiceMode @Mode = N'READONLY', @Reason = N'Nightly backup';

    BEGIN TRY
        DECLARE c CURSOR LOCAL FAST_FORWARD FOR
            SELECT d.name
            FROM sys.databases AS d
            LEFT JOIN dbo.Tier3List AS t ON t.DatabaseName = d.name
            WHERE d.replica_id IS NOT NULL
              AND (t.DatabaseName IS NULL OR DATENAME(weekday, GETDATE()) = N'Sunday')
            ORDER BY CASE WHEN t.DatabaseName IS NULL THEN 0 ELSE 1 END, d.name;
        OPEN c;
        FETCH NEXT FROM c INTO @db;
        WHILE @@FETCH_STATUS = 0
        BEGIN
            SET @dir   = N'\\GSO-BK01\sqlbackup\HLAG01\' + @db + N'\FULL';
            SET @stamp = FORMAT(GETDATE(), 'yyyyMMdd_HHmmss');
            EXEC master.dbo.xp_create_subdir @dir;

            SET @sql = N'BACKUP DATABASE ' + QUOTENAME(@db) + N' TO ';
            SET @i = 1;
            WHILE @i <= 8
            BEGIN
                SET @sql += CASE WHEN @i > 1 THEN N', ' ELSE N'' END
                          + N'DISK = N''' + @dir + N'\' + @db + N'_FULL_' + @stamp + N'_'
                          + @@SERVERNAME + N'_' + CAST(@i AS nvarchar(2)) + N'of8.bak''';
                SET @i += 1;
            END;
            SET @sql += N' WITH COMPRESSION, CHECKSUM, INIT, STATS = 10;';

            INSERT dbo.JobLog (NodeName, JobName, DatabaseName, StartedAt)
            VALUES (@@SERVERNAME, N'HL Nightly Full Backup', @db, SYSDATETIME());
            SET @id = SCOPE_IDENTITY();

            EXEC sys.sp_executesql @sql;

            UPDATE dbo.JobLog SET FinishedAt = SYSDATETIME(), Result = 'OK'
            WHERE JobLogID = @id;

            FETCH NEXT FROM c INTO @db;
        END;
        CLOSE c; DEALLOCATE c;
    END TRY
    BEGIN CATCH
        UPDATE dbo.JobLog SET FinishedAt = SYSDATETIME(), Result = 'FAILED', Detail = ERROR_MESSAGE()
        WHERE JobLogID = @id;
        EXEC HL_Core.app.SetServiceMode @Mode = N'NORMAL', @Reason = N'Nightly backup failed';
        THROW;
    END CATCH;

    EXEC HL_Core.app.SetServiceMode @Mode = N'NORMAL', @Reason = N'Nightly backup done';
END;
GO

CREATE OR ALTER PROCEDURE dbo.usp_LogBackup15
AS
BEGIN
    SET NOCOUNT ON;
    IF ISNULL(sys.fn_hadr_is_primary_replica(N'HL_Core'), 0) <> 1 RETURN;
    IF EXISTS (SELECT 1 FROM HL_Core.app.ServiceMode WHERE CurrentMode = N'READONLY') RETURN;

    DECLARE @db sysname, @dir nvarchar(400), @file nvarchar(600);
    DECLARE c CURSOR LOCAL FAST_FORWARD FOR
        SELECT name FROM sys.databases
        WHERE replica_id IS NOT NULL AND recovery_model_desc = N'FULL';
    OPEN c;
    FETCH NEXT FROM c INTO @db;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SET @dir  = N'\\GSO-BK01\sqlbackup\HLAG01\' + @db + N'\LOG';
        SET @file = @dir + N'\' + @db + N'_LOG_' + FORMAT(GETDATE(), 'yyyyMMdd_HHmmss')
                  + N'_' + @@SERVERNAME + N'_1of1.trn';
        EXEC master.dbo.xp_create_subdir @dir;
        BACKUP LOG @db TO DISK = @file WITH COMPRESSION, CHECKSUM, INIT;
        FETCH NEXT FROM c INTO @db;
    END;
    CLOSE c; DEALLOCATE c;
END;
GO

USE msdb;
GO
-- 1. Nightly full
EXEC dbo.sp_add_job @job_name = N'HL Nightly Full Backup', @enabled = 1,
     @owner_login_name = N'sa', @notify_level_email = 2,
     @notify_email_operator_name = N'DBA On Call';
EXEC dbo.sp_add_jobstep @job_name = N'HL Nightly Full Backup', @step_name = N'Run',
     @subsystem = N'TSQL', @database_name = N'DBAUtil',
     @command = N'EXEC dbo.usp_NightlyFull;';
EXEC dbo.sp_add_jobschedule @job_name = N'HL Nightly Full Backup', @name = N'Daily 0030',
     @freq_type = 4, @freq_interval = 1, @active_start_time = 3000;
EXEC dbo.sp_add_jobserver @job_name = N'HL Nightly Full Backup';
GO
-- 2. Log backups
EXEC dbo.sp_add_job @job_name = N'HL Log Backup 15 Min', @enabled = 1,
     @owner_login_name = N'sa', @notify_level_email = 2,
     @notify_email_operator_name = N'DBA On Call';
EXEC dbo.sp_add_jobstep @job_name = N'HL Log Backup 15 Min', @step_name = N'Run',
     @subsystem = N'TSQL', @database_name = N'DBAUtil',
     @command = N'EXEC dbo.usp_LogBackup15;';
EXEC dbo.sp_add_jobschedule @job_name = N'HL Log Backup 15 Min', @name = N'Every 15 min',
     @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15,
     @active_start_time = 0;
EXEC dbo.sp_add_jobserver @job_name = N'HL Log Backup 15 Min';
GO
-- 3. Training copy, GSO-SQL03 only
IF @@SERVERNAME = N'GSO-SQL03'
BEGIN
    EXEC dbo.sp_add_job @job_name = N'HL Training Weekly Full', @enabled = 1,
         @owner_login_name = N'sa', @notify_level_email = 2,
         @notify_email_operator_name = N'DBA On Call';
    EXEC dbo.sp_add_jobstep @job_name = N'HL Training Weekly Full', @step_name = N'Run',
         @subsystem = N'TSQL', @database_name = N'master',
         @command = N'DECLARE @f nvarchar(400) = N''\\GSO-BK01\sqlbackup\GSO-SQL03\HL_Training\FULL\HL_Training_FULL_''
    + FORMAT(GETDATE(), ''yyyyMMdd_HHmmss'') + N''_GSO-SQL03_1of1.bak'';
BACKUP DATABASE HL_Training TO DISK = @f WITH COMPRESSION, CHECKSUM, INIT;';
    EXEC dbo.sp_add_jobschedule @job_name = N'HL Training Weekly Full', @name = N'Sunday 0300',
         @freq_type = 8, @freq_interval = 1, @freq_recurrence_factor = 1, @active_start_time = 30000;
    EXEC dbo.sp_add_jobserver @job_name = N'HL Training Weekly Full';
END;
GO
