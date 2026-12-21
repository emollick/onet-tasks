/* ==============================================================================================
   24_cut_FRDSQL12_logshipping_secondary.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 03:20, after script 23. The latest time is 07:09 (DBS-07 6.1, four hours after release)
   Run by      T. Brooks
   Allow       15 minutes
   Purpose     Points the Amarillo copies at the log backups of FRDSQL11 and applies the
               first ones. The first file carries the version upgrade.
   Stop if     no file has been restored by 05:00. Call N. Pruitt: after 07:09 the company is
               outside DBS-07 6.1.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar OldServer "FRDSQL01"
:setvar NewServer "FRDSQL11"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(DrServer)' = N'$' + N'(DrServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

CREATE OR ALTER PROCEDURE #RunJob @Job sysname
AS
BEGIN
    /* Starts an Agent job, waits for it to end and fails if it failed. */
    SET NOCOUNT ON;
    DECLARE @id uniqueidentifier = (SELECT job_id FROM msdb.dbo.sysjobs WHERE name = @Job),
            @since datetime = DATEADD(SECOND, -2, GETDATE()), @last int, @status int, @msg nvarchar(400), @n int = 0;
    IF @id IS NULL BEGIN SET @msg = N'Job not found: ' + @Job; THROW 51001, @msg, 1; END;
    /* let a run that is already in progress finish */
    WHILE EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a
                  WHERE a.job_id = @id AND a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions)
                    AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL)
        WAITFOR DELAY '00:00:03';
    SELECT @last = ISNULL(MAX(instance_id), 0) FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0;
    EXEC msdb.dbo.sp_start_job @job_id = @id, @output_flag = 0;
    WHILE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobhistory WHERE job_id = @id AND step_id = 0 AND instance_id > @last)
    BEGIN
        WAITFOR DELAY '00:00:03';
        SET @n += 1;
        IF @n > 1200 BEGIN SET @msg = N'Job has run for more than an hour: ' + @Job; THROW 51002, @msg, 1; END;
    END;
    SELECT TOP (1) @status = run_status FROM msdb.dbo.sysjobhistory
    WHERE  job_id = @id AND step_id = 0 AND instance_id > @last ORDER BY instance_id DESC;
    IF @status <> 1 BEGIN SET @msg = N'Job did not succeed: ' + @Job; THROW 51003, @msg, 1; END;
    PRINT CONVERT(char(8), GETDATE(), 108) + N'  ' + @Job + N' finished';
END;
GO

DECLARE @db sysname;
DECLARE o CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN o; FETCH NEXT FROM o INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF EXISTS (SELECT 1 FROM msdb.dbo.log_shipping_secondary_databases WHERE secondary_database = @db) EXEC master.dbo.sp_delete_log_shipping_secondary_database @secondary_database = @db;
    IF EXISTS (SELECT 1 FROM msdb.dbo.log_shipping_secondary WHERE primary_server = N'$(OldServer)' AND primary_database = @db) EXEC master.dbo.sp_delete_log_shipping_secondary_primary @primary_server = N'$(OldServer)', @primary_database = @db;
    FETCH NEXT FROM o INTO @db;
END;
CLOSE o; DEALLOCATE o;
GO
/* Log shipping secondaries. From now on they read the log backups of FRDSQL11. */
DECLARE @db sysname, @src nvarchar(500), @cj sysname, @rj sysname, @cid uniqueidentifier, @rid uniqueidentifier, @sec uniqueidentifier, @sch int, @sn sysname, @p sysname = N'$(NewServer)';
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT n, N'\\frdbk01\sqlbackup\$(NewServer)\logship' FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN c; FETCH NEXT FROM c INTO @db, @src;
WHILE @@FETCH_STATUS = 0
BEGIN
    SELECT @cj = N'LSCopy_' + @p + N'_' + @db, @rj = N'LSRestore_' + @p + N'_' + @db, @cid = NULL, @rid = NULL, @sec = NULL;
    EXEC master.dbo.sp_add_log_shipping_secondary_primary @primary_server = @p, @primary_database = @db,
         @backup_source_directory = @src, @backup_destination_directory = N'X:\LSCopy', @copy_job_name = @cj, @restore_job_name = @rj,
         @file_retention_period = 4320, @overwrite = 1, @copy_job_id = @cid OUTPUT, @restore_job_id = @rid OUTPUT, @secondary_id = @sec OUTPUT;
    EXEC master.dbo.sp_add_log_shipping_secondary_database @secondary_database = @db, @primary_server = @p, @primary_database = @db,
         @restore_delay = 0, @restore_mode = 0, @disconnect_users = 0, @restore_threshold = 60, @threshold_alert_enabled = 1,
         @history_retention_period = 20160, @overwrite = 1;
    SET @sn = N'Every 15 min copy ' + @db;
    EXEC msdb.dbo.sp_add_jobschedule @job_id = @cid, @name = @sn, @enabled = 1, @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15, @active_start_time = 000300, @active_end_time = 235959;
    SET @sn = N'Every 15 min restore ' + @db;
    EXEC msdb.dbo.sp_add_jobschedule @job_id = @rid, @name = @sn, @enabled = 1, @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15, @active_start_time = 000600, @active_end_time = 235959;
    EXEC msdb.dbo.sp_update_job @job_id = @cid, @enabled = 1;
    EXEC msdb.dbo.sp_update_job @job_id = @rid, @enabled = 1;
    FETCH NEXT FROM c INTO @db, @src;
END;
CLOSE c; DEALLOCATE c;
GO
EXEC #RunJob N'LSCopy_$(NewServer)_MilkTrack';      EXEC #RunJob N'LSRestore_$(NewServer)_MilkTrack';
EXEC #RunJob N'LSCopy_$(NewServer)_ProducerPay';    EXEC #RunJob N'LSRestore_$(NewServer)_ProducerPay';
EXEC #RunJob N'LSCopy_$(NewServer)_LotTrace';       EXEC #RunJob N'LSRestore_$(NewServer)_LotTrace';
GO
SELECT secondary_database, last_restored_file, last_restored_date, last_restored_latency FROM msdb.dbo.log_shipping_monitor_secondary WHERE primary_server = N'$(NewServer)';      -- three rows, files dated after release
GO
