/* ==============================================================================================
   14_cut_FRDSQL11_dispatch_plan_copy.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Saturday 20 June 2026, 23:15. Run it in a remote desktop session on FRDSQL11, so that the sign-in passes to FRDSQL01
   Run by      T. Brooks
   Allow       5 minutes
   Purpose     Copies the Sunday plan to FrioDW on FRDSQL11, so that the board has it when
               the alias moves. Then compares row counts of every FrioDW table on both
               servers.
   Stop if     a table other than FactIntake or DimProducer differs. Something else writes to
               FrioDW: find it before midnight, or copy those rows.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
:setvar CutoverDate "2026-06-21"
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

IF NOT EXISTS (SELECT 1 FROM sys.servers WHERE name = N'CR0117_OLD')
BEGIN
    EXEC sys.sp_addlinkedserver @server = N'CR0117_OLD', @srvproduct = N'', @provider = N'MSOLEDBSQL', @datasrc = N'$(OldServer)';
    EXEC sys.sp_addlinkedsrvlogin @rmtsrvname = N'CR0117_OLD', @useself = 'true', @locallogin = NULL;
END;
GO
USE FrioDW;
SET XACT_ABORT ON;
SELECT RouteId, ExpectedLb, GeneratedAt INTO #p FROM CR0117_OLD.FrioDW.dbo.DispatchPlan WHERE PlanDate = '$(CutoverDate)';
IF @@ROWCOUNT = 0 THROW 51060, 'No plan for this date on FRDSQL01. Run script 13 first.', 1;
BEGIN TRAN;
    DELETE dbo.DispatchPlan WHERE PlanDate = '$(CutoverDate)';
    INSERT dbo.DispatchPlan (PlanDate, RouteId, ExpectedLb, GeneratedAt) SELECT '$(CutoverDate)', RouteId, ExpectedLb, GeneratedAt FROM #p;
COMMIT;
SELECT COUNT(*) AS Routes, SUM(ExpectedLb) AS ExpectedLb FROM dbo.DispatchPlan WHERE PlanDate = '$(CutoverDate)';      -- same figures as script 13
GO
/* Anything written to FrioDW on FRDSQL01 since the differential shows here. Expected: FactIntake only, and perhaps a new producer in DimProducer. */
WITH n AS (SELECT s.name + N'.' + t.name AS tbl, SUM(p.rows) AS r FROM sys.tables t JOIN sys.schemas s ON s.schema_id = t.schema_id JOIN sys.partitions p ON p.object_id = t.object_id AND p.index_id IN (0, 1) GROUP BY s.name, t.name),
     o AS (SELECT s.name + N'.' + t.name AS tbl, SUM(p.rows) AS r FROM CR0117_OLD.FrioDW.sys.tables t JOIN CR0117_OLD.FrioDW.sys.schemas s ON s.schema_id = t.schema_id JOIN CR0117_OLD.FrioDW.sys.partitions p ON p.object_id = t.object_id AND p.index_id IN (0, 1) GROUP BY s.name, t.name)
SELECT COALESCE(n.tbl, o.tbl) AS TableName, o.r AS RowsOld, n.r AS RowsNew, o.r - n.r AS Difference
FROM n FULL JOIN o ON o.tbl = n.tbl WHERE ISNULL(n.r, -1) <> ISNULL(o.r, -1) ORDER BY 1;
GO
