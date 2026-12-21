/* ==============================================================================================
   11_cut_FRDSQL01_friodw_differential.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Saturday 20 June 2026, 07:00, after the nightly load and the 06:15 extracts have finished
   Run by      C. Guzman
   Allow       38 minutes (rehearsal 2)
   Purpose     Takes the differential of FrioDW. Readers carry on undisturbed on FRDSQL01.
               Stops the index, statistics and nightly load jobs for the night so that the
               last log backups stay small.
   Stop if     a DW job is still running, or the backup fails. If the weekend is called off,
               run script 33 with WeekendCancelled set to YES: it only turns the jobs on
               again.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF EXISTS (SELECT 1 FROM msdb.dbo.sysjobactivity a JOIN msdb.dbo.sysjobs j ON j.job_id = a.job_id
           WHERE a.session_id = (SELECT MAX(session_id) FROM msdb.dbo.syssessions) AND a.start_execution_date IS NOT NULL AND a.stop_execution_date IS NULL AND j.name LIKE N'DW - %')
BEGIN RAISERROR('A DW job is still running. Wait for it and run again.', 16, 1); SET NOEXEC ON; END;
GO
DECLARE @j sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM msdb.dbo.sysjobs WHERE enabled = 1 AND (name LIKE N'DBA - Index maintenance%' OR name IN (N'DBA - Statistics', N'DW - Nightly load', N'DW - Refresh extracts', N'DW - Columnstore reorganize'));
OPEN c; FETCH NEXT FROM c INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 0; PRINT 'Disabled: ' + @j; FETCH NEXT FROM c INTO @j; END;
CLOSE c; DEALLOCATE c;
GO
BACKUP DATABASE FrioDW TO DISK = N'$(Share)\FrioDW_diff.bak' WITH DIFFERENTIAL, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
PRINT 'Differential complete. Copy it to X:\Seed on FRDSQL11.';
GO
