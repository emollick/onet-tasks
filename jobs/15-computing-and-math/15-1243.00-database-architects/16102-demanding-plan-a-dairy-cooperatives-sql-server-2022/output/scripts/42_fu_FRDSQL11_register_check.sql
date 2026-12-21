/* ==============================================================================================
   42_fu_FRDSQL11_register_check.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        21 June at 06:00, 12:00 and 18:00, then daily to 24 June. Again after each change of compatibility level
   Run by      T. Brooks. F. Luna from 29 June
   Allow       1 minute
   Purpose     Compares the fifteen registered statements with the production baseline
               (DBS-07 7.1) and shows the Enterprise features in use, log shipping and disk
               delays.
   Stop if     a statement shows OVER LIMIT with more than 100 executions. Look at its plans
               in Query Store and force the earlier plan, or call N. Pruitt.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Since "2026-06-21T03:30:00"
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

EXEC DBAdmin.cr0117.usp_CheckRegister @Since = '$(Since)', @FailPct = 15;
GO
SELECT primary_database, last_backup_date, DATEDIFF(MINUTE, last_backup_date, GETDATE()) AS minutes_old FROM msdb.dbo.log_shipping_monitor_primary;
SELECT DB_NAME(s.database_id) AS db, f.physical_name, s.num_of_reads, s.io_stall_read_ms / NULLIF(s.num_of_reads, 0) AS avg_read_ms, s.io_stall_write_ms / NULLIF(s.num_of_writes, 0) AS avg_write_ms
FROM sys.dm_io_virtual_file_stats(NULL, NULL) s JOIN sys.master_files f ON f.database_id = s.database_id AND f.file_id = s.file_id WHERE s.num_of_reads > 1000 ORDER BY avg_read_ms DESC;
SELECT cntr_value AS page_life_expectancy_s FROM sys.dm_os_performance_counters WHERE counter_name = N'Page life expectancy' AND object_name LIKE N'%Buffer Manager%';
GO
