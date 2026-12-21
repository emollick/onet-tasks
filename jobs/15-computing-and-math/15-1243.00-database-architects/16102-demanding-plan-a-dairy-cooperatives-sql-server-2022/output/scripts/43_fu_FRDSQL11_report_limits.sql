/* ==============================================================================================
   43_fu_FRDSQL11_report_limits.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 20:00, and Monday 22 June, 17:00. Not from 23 June (freeze F3)
   Run by      T. Brooks
   Allow       2 minutes
   Purpose     Resource Governor does not exist in Standard Edition 2022. Since 2019 it has
               kept reports from slowing the scale house. This script gives every report
               statement seen so far the same limits for parallelism (4) and memory grant (15
               percent) through Query Store hints. The processor cap of 35 percent has no
               substitute.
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
DECLARE @db sysname, @sql nvarchar(max);
DECLARE d CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace'), (N'FrioDW')) v(n);
OPEN d; FETCH NEXT FROM d INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'USE ' + QUOTENAME(@db) + N';
    DECLARE @q bigint, @n int = 0;
    DECLARE c CURSOR LOCAL STATIC FOR SELECT q.query_id FROM sys.query_store_query q WHERE q.object_id > 0 AND OBJECT_SCHEMA_NAME(q.object_id) = N''rpt''
        AND ((@a = N''APPLY'' AND NOT EXISTS (SELECT 1 FROM sys.query_store_query_hints h WHERE h.query_id = q.query_id)) OR (@a = N''REVERT'' AND EXISTS (SELECT 1 FROM sys.query_store_query_hints h WHERE h.query_id = q.query_id)));
    OPEN c; FETCH NEXT FROM c INTO @q;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        IF @a = N''APPLY'' EXEC sys.sp_query_store_set_hints @query_id = @q, @query_hints = N''OPTION (MAXDOP 4, MAX_GRANT_PERCENT = 15)'';
        ELSE EXEC sys.sp_query_store_clear_hints @query_id = @q;
        SET @n += 1;
        FETCH NEXT FROM c INTO @q;
    END;
    CLOSE c; DEALLOCATE c;
    PRINT DB_NAME() + N'': '' + CAST(@n AS nvarchar(10)) + N'' report statements changed'';';
    EXEC sys.sp_executesql @sql, N'@a nvarchar(10)', N'$(Action)';
    FETCH NEXT FROM d INTO @db;
END;
CLOSE d; DEALLOCATE d;
GO
