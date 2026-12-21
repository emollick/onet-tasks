/* ==============================================================================================
   35_rb_FRDSQL01_warehouse_load.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if N. Pruitt has decided on rollback on the Sunday. After the applications run again
   Run by      T. Brooks
   Allow       2 h 00 min
   Purpose     Loads Saturday into FrioDW on FRDSQL01. It leaves the dispatch plan alone: the
               one written at 22:30 is already on the board, and etl.usp_CloseLoad would add
               it a second time. From Monday 01:30 the normal job runs.
   Stop if     the job DW - Nightly load has already run for this date. The component and
               movement loads would then add the rows twice.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar CutoverDate "2026-06-21"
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

USE FrioDW;
DECLARE @d date = DATEADD(DAY, -1, CAST('$(CutoverDate)' AS date));
EXEC etl.usp_LoadDimProducer;
EXEC etl.usp_LoadDimLot;
EXEC etl.usp_LoadFactIntake        @LoadDate = @d;
EXEC etl.usp_LoadFactComponentTest @LoadDate = @d;
EXEC etl.usp_LoadFactLotMovement   @LoadDate = @d;
EXEC etl.usp_LoadFactSettlement;
EXEC etl.usp_RebuildAggregates;
UPDATE etl.LoadControl SET FinishedAt = SYSDATETIME(), StatusCode = 'OK' WHERE LoadDate = @d;
IF @@ROWCOUNT = 0 PRINT 'NOTE: LoadControl has no row for this date. The job normally creates it. Add one by hand, copied from the day before.';
GO
