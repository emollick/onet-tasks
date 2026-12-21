/* ==============================================================================================
   33_rb_FRDSQL01_recover.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if N. Pruitt has decided on rollback. Directly after script 32
   Run by      T. Brooks. Checked by C. Guzman
   Allow       12 minutes together with script 32 (rehearsal 2)
   Purpose     Recovers the three databases on FRDSQL01 from the state of the tail log
               backup. Every transaction committed before 00:20 is there. Turns the jobs on
               again. C. Guzman moves the alias back at the same time.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar WeekendCancelled "NO"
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

IF N'$(WeekendCancelled)' NOT IN (N'NO', N'YES') BEGIN RAISERROR('WeekendCancelled must be NO or YES.', 16, 1); SET NOEXEC ON; END;
GO
USE master;
DECLARE @db sysname, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace') AND state_desc = N'RESTORING' AND N'$(WeekendCancelled)' = N'NO';
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'RESTORE DATABASE ' + QUOTENAME(@db) + N' WITH RECOVERY;';
    EXEC sys.sp_executesql @sql;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
GO
/* Options as they were before the change. FRDSQL01 was built before 1 October 2025 and its scale parser needs TRUSTWORTHY there. */
DECLARE @sql nvarchar(max) = N'';
SELECT @sql += N'ALTER DATABASE ' + QUOTENAME(i.name) + N' SET MULTI_USER; ALTER DATABASE ' + QUOTENAME(i.name) + N' SET TRUSTWORTHY ' + IIF(i.is_trustworthy_on = 1, N'ON', N'OFF')
       + N'; ALTER AUTHORIZATION ON DATABASE::' + QUOTENAME(i.name) + N' TO ' + QUOTENAME(i.owner_name) + N';'
FROM DBAdmin.cr0117.DatabaseInfo i JOIN sys.databases d ON d.name = i.name COLLATE DATABASE_DEFAULT WHERE i.name IN (N'MilkTrack', N'ProducerPay', N'LotTrace') AND d.state_desc = N'ONLINE';
EXEC sys.sp_executesql @sql;
GO
DECLARE @j sysname;
DECLARE e CURSOR LOCAL FAST_FORWARD FOR
    SELECT name FROM DBAdmin.cr0117.Jobs WHERE enabled = 1
    UNION SELECT name COLLATE DATABASE_DEFAULT FROM msdb.dbo.sysjobs WHERE name LIKE N'LSBackup[_]%' OR name = N'LSAlert_FRDSQL01';
OPEN e; FETCH NEXT FROM e INTO @j;
WHILE @@FETCH_STATUS = 0 BEGIN IF EXISTS (SELECT 1 FROM msdb.dbo.sysjobs WHERE name = @j) EXEC msdb.dbo.sp_update_job @job_name = @j, @enabled = 1; FETCH NEXT FROM e INTO @j; END;
CLOSE e; DEALLOCATE e;
GO
SELECT name, state_desc, user_access_desc, is_trustworthy_on, compatibility_level FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW');
SELECT MAX(TicketId) AS last_id FROM MilkTrack.dbo.ScaleTicket;      -- equals the figure noted at script 16
PRINT 'FRDSQL01 is ready. Move the alias back, then start the applications. Script 34 follows on FRDSQLDR.';
GO
