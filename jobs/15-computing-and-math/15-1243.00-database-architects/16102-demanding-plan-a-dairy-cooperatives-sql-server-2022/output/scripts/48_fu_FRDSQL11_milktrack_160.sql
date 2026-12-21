/* ==============================================================================================
   48_fu_FRDSQL11_milktrack_160.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Tuesday 18 August 2026, 02:00 (no freeze until 23 August)
   Run by      T. Brooks. Checked by F. Luna
   Allow       2 minutes, then five days of observation
   Purpose     Raises MilkTrack from compatibility level 110 to 160 and keeps the older
               estimator for the whole database. With the new estimator four scale house
               statements were 61 to 286 percent slower in rehearsal 2. Set Action to REVERT
               to go back.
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
/* The estimator is set first, so that there is no moment at 160 with the new one */
USE MilkTrack;
IF N'$(Action)' = N'APPLY' ALTER DATABASE SCOPED CONFIGURATION SET LEGACY_CARDINALITY_ESTIMATION = ON;
GO
USE master;
IF N'$(Action)' = N'APPLY' ALTER DATABASE MilkTrack SET COMPATIBILITY_LEVEL = 160; ELSE ALTER DATABASE MilkTrack SET COMPATIBILITY_LEVEL = 110;
GO
USE MilkTrack;
IF N'$(Action)' = N'REVERT' ALTER DATABASE SCOPED CONFIGURATION SET LEGACY_CARDINALITY_ESTIMATION = OFF;
SELECT name, compatibility_level, SYSDATETIME() AS changed_at FROM sys.databases WHERE name = N'MilkTrack';
SELECT name, value FROM sys.database_scoped_configurations WHERE name = N'LEGACY_CARDINALITY_ESTIMATION';
PRINT 'Run script 42 with Since set to the time shown, after 15 minutes, 1, 8 and 24 hours and daily. One statement OVER LIMIT: run this script with REVERT.';
GO
