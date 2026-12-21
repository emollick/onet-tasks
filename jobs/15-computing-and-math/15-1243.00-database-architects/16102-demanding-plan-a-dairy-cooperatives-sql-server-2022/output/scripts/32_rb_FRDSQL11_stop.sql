/* ==============================================================================================
   32_rb_FRDSQL11_stop.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if N. Pruitt has decided on rollback. First step of the rollback, after the applications are stopped
   Run by      T. Brooks. Checked by C. Guzman
   Allow       2 minutes (inside the first 12 minutes of the rollback)
   Purpose     Stops all jobs on FRDSQL11 and takes the three Tier 1 databases offline, so
               that nobody can write in two places.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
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

DECLARE @j sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM msdb.dbo.sysjobs WHERE enabled = 1;
OPEN c; FETCH NEXT FROM c INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 0; FETCH NEXT FROM c INTO @j; END;
CLOSE c; DEALLOCATE c;
GO
USE master;
IF DATABASEPROPERTYEX(N'MilkTrack',   'Status') = N'ONLINE' ALTER DATABASE MilkTrack   SET OFFLINE WITH ROLLBACK IMMEDIATE;
IF DATABASEPROPERTYEX(N'ProducerPay', 'Status') = N'ONLINE' ALTER DATABASE ProducerPay SET OFFLINE WITH ROLLBACK IMMEDIATE;
IF DATABASEPROPERTYEX(N'LotTrace',    'Status') = N'ONLINE' ALTER DATABASE LotTrace    SET OFFLINE WITH ROLLBACK IMMEDIATE;
SELECT name, state_desc FROM sys.databases WHERE database_id > 4;
GO
