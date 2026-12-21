/* ==============================================================================================
   41_fu_FRDSQL11_sunday_jobs.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026. Action LOAD at 03:45. Action IMPORT when A. Freeman says that all paper tickets are in. Action EXTRACTS when the load has ended
   Run by      T. Brooks
   Allow       LOAD runs about 4 to 5.5 hours by itself. The others take 5 minutes
   Purpose     Starts the jobs that could not run in the night and turns on the two that were
               held back. The nightly load finds the plan for Sunday in place and does not
               change it.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Action "LOAD"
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

IF N'$(Action)' NOT IN (N'LOAD', N'IMPORT', N'EXTRACTS') BEGIN RAISERROR('Action must be LOAD, IMPORT or EXTRACTS.', 16, 1); SET NOEXEC ON; END;
GO
USE msdb;
IF N'$(Action)' = N'LOAD' EXEC msdb.dbo.sp_start_job @job_name = N'DW - Nightly load';
IF N'$(Action)' = N'IMPORT'
BEGIN
    EXEC msdb.dbo.sp_update_job @job_name = N'PPAY - Import tickets', @enabled = 1;
    EXEC msdb.dbo.sp_start_job  @job_name = N'PPAY - Import tickets';
END;
IF N'$(Action)' = N'EXTRACTS'
BEGIN
    EXEC msdb.dbo.sp_update_job @job_name = N'DW - Refresh extracts', @enabled = 1;
    EXEC msdb.dbo.sp_start_job  @job_name = N'DW - Refresh extracts';
END;
GO
/* State of the jobs that matter on the first days */
SELECT j.name, j.enabled, h.run_date, h.run_time, h.run_duration, CASE h.run_status WHEN 1 THEN 'succeeded' WHEN 0 THEN 'FAILED' WHEN 3 THEN 'cancelled' ELSE 'no run yet' END AS last_result
FROM msdb.dbo.sysjobs j OUTER APPLY (SELECT TOP (1) * FROM msdb.dbo.sysjobhistory x WHERE x.job_id = j.job_id AND x.step_id = 0 ORDER BY x.instance_id DESC) h ORDER BY j.name;
SELECT PlanDate, COUNT(*) AS Routes, MIN(GeneratedAt) AS FirstWritten FROM FrioDW.dbo.DispatchPlan WHERE PlanDate >= DATEADD(DAY, -1, CAST(GETDATE() AS date)) GROUP BY PlanDate ORDER BY PlanDate;
GO
