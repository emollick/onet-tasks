/* ==============================================================================================
   13_cut_FRDSQL01_dispatch_plan.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Saturday 20 June 2026, 22:30
   Run by      T. Brooks
   Allow       42 minutes (4 + 33 + 5, production average of February)
   Purpose     Writes the dispatch plan for Sunday before the outage starts, because the
               01:30 load cannot run during it. The load procedure deletes the day before it
               inserts, so the full load of Saturday can follow later without duplicates.
   Stop if     the number of routes is zero or far from the day before. Do not start the
               outage without a plan on paper for A. Freeman.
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
DECLARE @plan date = '$(CutoverDate)', @load date = DATEADD(DAY, -1, CAST('$(CutoverDate)' AS date));
IF EXISTS (SELECT 1 FROM dbo.DispatchPlan WHERE PlanDate = @plan) BEGIN RAISERROR('A plan for this date exists already. Go on with script 14.', 16, 1); SET NOEXEC ON; END;
EXEC etl.usp_LoadDimProducer;
EXEC etl.usp_LoadFactIntake @LoadDate = @load;
INSERT dbo.DispatchPlan (PlanDate, RouteId, ExpectedLb, GeneratedAt)
SELECT @plan, RouteKey, AVG(NetLb * 1.0), SYSDATETIME() FROM dbo.FactIntake
WHERE  DateKey > CONVERT(int, CONVERT(char(8), DATEADD(DAY, -28, @load), 112)) GROUP BY RouteKey;
GO
DECLARE @plan date = '$(CutoverDate)';
SELECT COUNT(*) AS Routes, SUM(ExpectedLb) AS ExpectedLb FROM FrioDW.dbo.DispatchPlan WHERE PlanDate = @plan;                          -- compare with the day before
SELECT COUNT(*) AS RoutesDayBefore, SUM(ExpectedLb) AS ExpectedLb FROM FrioDW.dbo.DispatchPlan WHERE PlanDate = DATEADD(DAY, -1, @plan);
SELECT RouteId, ExpectedLb FROM FrioDW.dbo.DispatchPlan WHERE PlanDate = @plan ORDER BY RouteId;                                       -- print this and give it to A. Freeman
GO
