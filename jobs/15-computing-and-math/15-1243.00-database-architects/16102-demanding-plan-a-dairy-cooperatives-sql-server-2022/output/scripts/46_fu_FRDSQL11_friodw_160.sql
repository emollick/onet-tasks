/* ==============================================================================================
   46_fu_FRDSQL11_friodw_160.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Monday 20 July 2026, 07:30, after the nightly load (no freeze)
   Run by      F. Luna. Checked by T. Brooks
   Allow       2 minutes, then two nights of observation
   Purpose     Raises FrioDW from compatibility level 130 to 160. In rehearsal 2 the load
               used 15 percent less processor time at 160 and no statement got slower by more
               than 10 percent. Set Action to REVERT to go back.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar Action "APPLY"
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

IF N'$(Action)' NOT IN (N'APPLY', N'REVERT') BEGIN RAISERROR('Action must be APPLY or REVERT.', 16, 1); SET NOEXEC ON; END;
GO
USE master;
IF N'$(Action)' = N'APPLY' ALTER DATABASE FrioDW SET COMPATIBILITY_LEVEL = 160; ELSE ALTER DATABASE FrioDW SET COMPATIBILITY_LEVEL = 130;
SELECT name, compatibility_level FROM sys.databases WHERE name = N'FrioDW';
GO
/* Duration of the last 14 nightly loads, hh:mm:ss */
SELECT TOP (14) h.run_date, STUFF(STUFF(RIGHT('000000' + CAST(h.run_duration AS varchar(6)), 6), 5, 0, ':'), 3, 0, ':') AS duration, h.run_status
FROM msdb.dbo.sysjobhistory h JOIN msdb.dbo.sysjobs j ON j.job_id = h.job_id WHERE j.name = N'DW - Nightly load' AND h.step_id = 0 ORDER BY h.instance_id DESC;
GO
