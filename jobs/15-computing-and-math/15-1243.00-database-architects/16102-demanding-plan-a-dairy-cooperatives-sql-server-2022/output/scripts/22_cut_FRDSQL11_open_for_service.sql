/* ==============================================================================================
   22_cut_FRDSQL11_open_for_service.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 02:49, after the alias has moved and before the applications start
   Run by      T. Brooks. Checked by C. Guzman
   Allow       2 minutes (inside the 20 minutes of the start step)
   Purpose     Notes the last identity value of every Tier 1 table, so that rows entered
               after release can be found if the company has to go back. Then enables the
               Agent jobs as they were on FRDSQL01. Two jobs wait for script 41.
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

USE DBAdmin;
DROP TABLE IF EXISTS cr0117.Watermark;
CREATE TABLE cr0117.Watermark (DatabaseName sysname, SchemaName sysname, TableName sysname, IdentityColumn sysname, LastValue bigint, TakenAt datetime2(0) DEFAULT SYSDATETIME());
DECLARE @db sysname, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'INSERT DBAdmin.cr0117.Watermark (DatabaseName, SchemaName, TableName, IdentityColumn, LastValue)
    SELECT N''' + @db + N''', s.name, t.name, i.name, ISNULL(CAST(i.last_value AS bigint), 0) FROM ' + QUOTENAME(@db) + N'.sys.identity_columns i JOIN ' + QUOTENAME(@db) + N'.sys.tables t ON t.object_id = i.object_id JOIN ' + QUOTENAME(@db) + N'.sys.schemas s ON s.schema_id = t.schema_id;';
    EXEC sys.sp_executesql @sql;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
SELECT DatabaseName, COUNT(*) AS tables_noted FROM cr0117.Watermark GROUP BY DatabaseName;
GO
DECLARE @j sysname;
DECLARE e CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM DBAdmin.cr0117.Jobs WHERE enabled = 1 AND name NOT IN (N'PPAY - Import tickets', N'DW - Refresh extracts');
OPEN e; FETCH NEXT FROM e INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 1; FETCH NEXT FROM e INTO @j; END;
CLOSE e; DEALLOCATE e;
SELECT name, enabled FROM msdb.dbo.sysjobs ORDER BY enabled DESC, name;
PRINT 'Open for service. Applications may start.';
GO
