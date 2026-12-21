/* ==============================================================================================
   07_prep_FRDSQL01_lottrace_noexpand.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Wednesday 10 June 2026, 14:00 (no freeze). Earlier on the rehearsal copy
   Run by      F. Luna. Checked by T. Brooks
   Allow       2 minutes
   Purpose     Adds WITH (NOEXPAND) where procedures read the lot balance view. Enterprise
               Edition finds the view index by itself. Standard Edition does not, and every
               handheld scan would add up movements from InventoryMovement (413 million
               rows). Results are the same on either edition, so the change is made and
               proved on FRDSQL01 first.
   Stop if     the last query returns a procedure. It needs the same correction before the
               move.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar Action "APPLY"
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

IF N'$(Action)' NOT IN (N'APPLY', N'REVERT') BEGIN RAISERROR('Action must be APPLY or REVERT.', 16, 1); SET NOEXEC ON; END;
GO
USE LotTrace;
GO
DECLARE @x nvarchar(40) = IIF(N'$(Action)' = N'APPLY', N' WITH (NOEXPAND)', N''), @sql nvarchar(max);
SET @sql = N'
ALTER PROCEDURE dbo.usp_GetLotBalance @LotId bigint
AS
/* Called by every handheld scan. NOEXPAND: CR-2026-0117, needed on Standard Edition */
SET NOCOUNT ON;
SELECT b.LocationId, b.QtyLb, b.Cases
FROM   dbo.vwLotBalance b' + @x + N'
WHERE  b.LotId = @LotId AND b.Cases <> 0;';
EXEC sys.sp_executesql @sql;
SET @sql = N'
ALTER PROCEDURE dbo.usp_ReleaseLot @LotId bigint, @ReleasedBy int
AS
/* NOEXPAND: CR-2026-0117, needed on Standard Edition */
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @cases int;
IF EXISTS (SELECT 1 FROM dbo.LotHold WHERE LotId = @LotId AND ClearedAt IS NULL)
    THROW 50210, ''Lot is on hold'', 1;
SELECT @cases = SUM(b.Cases) FROM dbo.vwLotBalance b' + @x + N' WHERE b.LotId = @LotId;
IF ISNULL(@cases, 0) = 0 THROW 50211, ''Lot has no balance'', 1;
UPDATE dbo.Lot SET StatusCode = ''RL'', ReleasedAt = SYSDATETIME(), ReleasedBy = @ReleasedBy, ReleasedCases = @cases WHERE LotId = @LotId;';
EXEC sys.sp_executesql @sql;
SET @sql = N'
ALTER PROCEDURE rpt.usp_HoldAging
AS
/* NOEXPAND: CR-2026-0117, needed on Standard Edition */
SET NOCOUNT ON;
SELECT h.HoldReason, COUNT(*) AS Lots, SUM(b.Cases) AS Cases, MAX(DATEDIFF(DAY, h.PlacedAt, SYSDATETIME())) AS OldestDays
FROM   dbo.LotHold h JOIN dbo.vwLotBalance b' + @x + N' ON b.LotId = h.LotId
WHERE  h.ClearedAt IS NULL GROUP BY h.HoldReason;';
EXEC sys.sp_executesql @sql;
GO
/* Proof: a busy lot, and the reads of the last call. Baseline is 9 logical reads. */
DECLARE @lot bigint = (SELECT TOP (1) LotId FROM dbo.InventoryMovement WHERE MovedAt > DATEADD(HOUR, -6, SYSDATETIME()) ORDER BY MovedAt DESC);
EXEC dbo.usp_GetLotBalance @LotId = @lot;
SELECT last_logical_reads, last_elapsed_time AS last_elapsed_us FROM sys.dm_exec_procedure_stats WHERE database_id = DB_ID() AND object_id = OBJECT_ID(N'dbo.usp_GetLotBalance');
SELECT QUOTENAME(OBJECT_SCHEMA_NAME(object_id)) + N'.' + QUOTENAME(OBJECT_NAME(object_id)) AS still_without_noexpand
FROM   sys.sql_modules WHERE definition LIKE N'%vwLotBalance%' AND definition NOT LIKE N'%NOEXPAND%' AND object_id <> OBJECT_ID(N'dbo.vwLotBalance');   -- expect no rows
GO
