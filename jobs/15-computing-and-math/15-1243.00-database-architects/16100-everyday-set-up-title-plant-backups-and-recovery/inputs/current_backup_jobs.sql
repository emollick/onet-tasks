/*  WRP-SQL1  -  backup jobs as they stand 12/8/2026
    Scripted from SSMS (Script Job as > CREATE To).  J. Hunter
    Written 2017 by the previous administrator, log job added 2022.  */
USE [msdb]
GO

/****** Object:  Job [WRP Nightly Full Backup]    Script Date: 12/8/2026 9:22:41 AM ******/
BEGIN TRANSACTION
DECLARE @ReturnCode INT
SELECT @ReturnCode = 0
DECLARE @jobId BINARY(16)
EXEC @ReturnCode = msdb.dbo.sp_add_job @job_name=N'WRP Nightly Full Backup',
        @enabled=1, @notify_level_eventlog=2, @notify_level_email=0,
        @description=N'Full backup of everything to B:. Nightly.',
        @category_name=N'Database Maintenance', @owner_login_name=N'sa', @job_id = @jobId OUTPUT
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Backup all',
        @step_id=1, @cmdexec_success_code=0, @on_success_action=1, @on_fail_action=2,
        @retry_attempts=0, @subsystem=N'TSQL', @database_name=N'master',
        @command=N'DECLARE @d sysname, @f nvarchar(400), @s varchar(20)
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
  SELECT name FROM sys.databases
  WHERE name NOT IN (''tempdb'',''PlantStage'',''ReportServerTempDB'') AND state = 0
  ORDER BY CASE WHEN database_id <= 4 THEN 0 WHEN name = ''DocImages'' THEN 2 ELSE 1 END, name
OPEN c
FETCH NEXT FROM c INTO @d
WHILE @@FETCH_STATUS = 0
BEGIN
  SET @s = CONVERT(char(8),GETDATE(),112) + ''_'' + REPLACE(CONVERT(char(5),GETDATE(),108),'':'','''')
  SET @f = N''B:\SQLBackup\'' + @d + N''\'' + @d + N''_FULL_'' + @s + N''.bak''
  BACKUP DATABASE @d TO DISK = @f WITH INIT, COMPRESSION, STATS = 10
  FETCH NEXT FROM c INTO @d
END
CLOSE c DEALLOCATE c'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'Nightly 2300',
        @enabled=1, @freq_type=4, @freq_interval=1, @freq_subday_type=1,
        @active_start_date=20170904, @active_start_time=230000
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
COMMIT TRANSACTION
GOTO EndSave
QuitWithRollback:
    IF (@@TRANCOUNT > 0) ROLLBACK TRANSACTION
EndSave:
GO

/****** Object:  Job [WRP Hourly Log Backup]    Script Date: 12/8/2026 9:23:05 AM ******/
BEGIN TRANSACTION
DECLARE @ReturnCode INT
SELECT @ReturnCode = 0
DECLARE @jobId BINARY(16)
EXEC @ReturnCode = msdb.dbo.sp_add_job @job_name=N'WRP Hourly Log Backup',
        @enabled=1, @notify_level_eventlog=2, @notify_level_email=0,
        @description=N'Hourly log backup.',
        @category_name=N'Database Maintenance', @owner_login_name=N'sa', @job_id = @jobId OUTPUT
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Log backup',
        @step_id=1, @cmdexec_success_code=0, @on_success_action=1, @on_fail_action=2,
        @retry_attempts=0, @subsystem=N'TSQL', @database_name=N'master',
        @command=N'DECLARE @d sysname, @f nvarchar(400), @s varchar(20)
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
  SELECT name FROM sys.databases
  WHERE database_id > 4 AND recovery_model_desc <> ''SIMPLE'' AND state = 0 ORDER BY name
OPEN c
FETCH NEXT FROM c INTO @d
WHILE @@FETCH_STATUS = 0
BEGIN
  SET @s = CONVERT(char(8),GETDATE(),112) + ''_'' + REPLACE(CONVERT(char(5),GETDATE(),108),'':'','''')
  SET @f = N''B:\SQLBackup\'' + @d + N''\'' + @d + N''_LOG_'' + @s + N''.trn''
  BACKUP LOG @d TO DISK = @f WITH INIT, COMPRESSION
  FETCH NEXT FROM c INTO @d
END
CLOSE c DEALLOCATE c'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'Hourly',
        @enabled=1, @freq_type=4, @freq_interval=1, @freq_subday_type=8, @freq_subday_interval=1,
        @active_start_date=20220314, @active_start_time=0, @active_end_time=235959
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
EXEC @ReturnCode = msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
IF (@@ERROR <> 0 OR @ReturnCode <> 0) GOTO QuitWithRollback
COMMIT TRANSACTION
GOTO EndSave
QuitWithRollback:
    IF (@@TRANCOUNT > 0) ROLLBACK TRANSACTION
EndSave:
GO

/****** Object:  Job [WRP Backup Cleanup]    Script Date: 12/8/2026 9:23:30 AM ******/
DECLARE @jobId BINARY(16)
EXEC msdb.dbo.sp_add_job @job_name=N'WRP Backup Cleanup', @enabled=1, @notify_level_eventlog=2,
        @notify_level_email=0, @description=N'Delete .bak and .trn older than 5 days.',
        @category_name=N'Database Maintenance', @owner_login_name=N'sa', @job_id = @jobId OUTPUT
EXEC msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'Delete old files', @step_id=1,
        @on_success_action=1, @on_fail_action=2, @subsystem=N'TSQL', @database_name=N'master',
        @command=N'DECLARE @cut datetime = DATEADD(day,-5,GETDATE())
EXEC master.dbo.xp_delete_file 0, N''B:\SQLBackup'', N''bak'', @cut, 1
EXEC master.dbo.xp_delete_file 0, N''B:\SQLBackup'', N''trn'', @cut, 1'
EXEC msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'Nightly 2200', @enabled=1,
        @freq_type=4, @freq_interval=1, @freq_subday_type=1,
        @active_start_date=20170904, @active_start_time=220000
EXEC msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
GO

/****** Object:  Job [WRP CheckDB]    Script Date: 12/8/2026 9:23:52 AM ******/
DECLARE @jobId BINARY(16)
EXEC msdb.dbo.sp_add_job @job_name=N'WRP CheckDB', @enabled=1, @notify_level_eventlog=2,
        @notify_level_email=0, @description=N'Integrity check, first Sunday.',
        @category_name=N'Database Maintenance', @owner_login_name=N'sa', @job_id = @jobId OUTPUT
EXEC msdb.dbo.sp_add_jobstep @job_id=@jobId, @step_name=N'CheckDB all', @step_id=1,
        @on_success_action=1, @on_fail_action=2, @subsystem=N'TSQL', @database_name=N'master',
        @command=N'DECLARE @d sysname
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
  SELECT name FROM sys.databases WHERE database_id > 4 AND state = 0 ORDER BY name
OPEN c
FETCH NEXT FROM c INTO @d
WHILE @@FETCH_STATUS = 0
BEGIN
  DBCC CHECKDB (@d) WITH NO_INFOMSGS, ALL_ERRORMSGS
  FETCH NEXT FROM c INTO @d
END
CLOSE c DEALLOCATE c'
EXEC msdb.dbo.sp_add_jobschedule @job_id=@jobId, @name=N'First Sunday 0500', @enabled=1,
        @freq_type=32, @freq_interval=1, @freq_relative_interval=1, @freq_recurrence_factor=1,
        @active_start_date=20170904, @active_start_time=50000
EXEC msdb.dbo.sp_add_jobserver @job_id = @jobId, @server_name = N'(local)'
GO
