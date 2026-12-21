/* ==============================================================================================
   45_fu_FRDSQL11_lottrace_160.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 19 July 2026, 00:15 (no freeze, packaging lines down)
   Run by      T. Brooks. Checked by F. Luna
   Allow       5 minutes, then a week of observation
   Purpose     Raises LotTrace from compatibility level 130 to 160. usp_TraceBack was 61
               percent slower at 160. With the older estimator (run R3) it was 5 percent
               faster than today, so a hint gives it that estimator. Set Action to REVERT to
               go back.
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
IF N'$(Action)' = N'APPLY' AND EXISTS (SELECT 1 FROM sys.databases WHERE name = N'LotTrace' AND compatibility_level <> 130) BEGIN RAISERROR('LotTrace is not at 130. Nothing changed.', 16, 1); SET NOEXEC ON; END;
GO
USE LotTrace;
GO
DECLARE @sql nvarchar(max) = N'
ALTER PROCEDURE dbo.usp_TraceBack @LotCode varchar(20)
AS
SET NOCOUNT ON;
SELECT l.LotCode, lv.VatId, d.SiloId, t.TicketNo, t.ProducerId, t.TruckNo, t.WeighInTime, t.AntibioticResult
FROM   dbo.Lot l
JOIN   dbo.LotVat lv  ON lv.LotId = l.LotId
JOIN   dbo.SiloDraw d ON d.VatId = lv.VatId
JOIN   MilkTrack.dbo.ScaleTicket t ON t.SiloId = d.SiloId AND t.WeighInTime <= d.DrawnAt AND t.WeighInTime > DATEADD(HOUR, -72, d.DrawnAt)
WHERE  l.LotCode = @LotCode
ORDER  BY lv.VatId, t.WeighInTime' + IIF(N'$(Action)' = N'APPLY', N'
OPTION (USE HINT (''FORCE_LEGACY_CARDINALITY_ESTIMATION''));      -- CR-2026-0117', N';');
EXEC sys.sp_executesql @sql;
GO
USE master;
IF N'$(Action)' = N'APPLY' ALTER DATABASE LotTrace SET COMPATIBILITY_LEVEL = 160; ELSE ALTER DATABASE LotTrace SET COMPATIBILITY_LEVEL = 130;
SELECT name, compatibility_level, SYSDATETIME() AS changed_at FROM sys.databases WHERE name = N'LotTrace';
PRINT 'Run script 42 with Since set to the time shown, after 1, 8 and 24 hours and daily for a week. One statement OVER LIMIT: run this script with REVERT.';
GO
