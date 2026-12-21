/* ==============================================================================================
   23_cut_FRDSQL11_logshipping_primary.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 03:10, directly after release
   Run by      T. Brooks
   Allow       10 minutes
   Purpose     Starts log backups every 15 minutes on FRDSQL11 for the three Tier 1 databases
               and takes the first ones. No full backup is needed: the log chain goes on from
               the restored databases.
   Stop if     a log backup fails. ProducerPay, MilkTrack and LotTrace would run without a
               second copy.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
:setvar DrServer "FRDSQL12"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)')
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

DECLARE @db sysname, @bj sysname, @sn sysname, @jid uniqueidentifier, @pid uniqueidentifier, @share nvarchar(260) = N'\\frdbk01\sqlbackup\$(NewServer)\logship';
EXEC master.sys.xp_create_subdir @share;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    /* this server was a secondary of FRDSQL01 until tonight */
    IF EXISTS (SELECT 1 FROM msdb.dbo.log_shipping_secondary_databases WHERE secondary_database = @db) EXEC master.dbo.sp_delete_log_shipping_secondary_database @secondary_database = @db;
    IF EXISTS (SELECT 1 FROM msdb.dbo.log_shipping_secondary WHERE primary_server = N'$(OldServer)' AND primary_database = @db) EXEC master.dbo.sp_delete_log_shipping_secondary_primary @primary_server = N'$(OldServer)', @primary_database = @db;
    SELECT @bj = N'LSBackup_' + @db, @jid = NULL, @pid = NULL;
    EXEC master.dbo.sp_add_log_shipping_primary_database @database = @db, @backup_directory = @share, @backup_share = @share, @backup_job_name = @bj,
         @backup_retention_period = 10080, @backup_compression = 1, @backup_threshold = 60, @threshold_alert_enabled = 1, @history_retention_period = 20160,
         @backup_job_id = @jid OUTPUT, @primary_id = @pid OUTPUT, @overwrite = 1;
    SET @sn = N'Every 15 min ' + @db;
    EXEC msdb.dbo.sp_add_jobschedule @job_id = @jid, @name = @sn, @enabled = 1, @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15, @active_start_time = 0, @active_end_time = 235959;
    EXEC msdb.dbo.sp_update_job @job_id = @jid, @enabled = 1;
    EXEC master.dbo.sp_add_log_shipping_primary_secondary @primary_database = @db, @secondary_server = N'$(DrServer)', @secondary_database = @db, @overwrite = 1;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
EXEC master.dbo.sp_add_log_shipping_alert_job;
GO
EXEC #RunJob N'LSBackup_MilkTrack';
EXEC #RunJob N'LSBackup_ProducerPay';
EXEC #RunJob N'LSBackup_LotTrace';
GO
SELECT database_name, MAX(backup_finish_date) AS last_log_backup FROM msdb.dbo.backupset WHERE type = 'L' AND server_name = @@SERVERNAME GROUP BY database_name;
PRINT 'Log backups run on FRDSQL11. Go on with script 24 on FRDSQL12.';
GO
