/* ==============================================================================================
   47_fu_FRDSQL01_final_backup.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Tuesday 21 July 2026, 08:00 (decision D5, 30 days after the move)
   Run by      F. Luna
   Allow       about 5 hours
   Purpose     Recovers the old databases for the last time, sets them read-only and writes
               the final backups, which are kept seven years (DBS-07 6.2). After this
               FRDSQL01 can be switched off. Do not run it while going back is still
               possible.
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

IF GETDATE() < DATEADD(DAY, 30, CAST('$(CutoverDate)' AS datetime)) BEGIN RAISERROR('Too early: 30 days have not passed.', 16, 1); SET NOEXEC ON; END;
GO
USE master;
EXEC master.sys.xp_create_subdir N'\\frdbk01\sqlbackup\RETIRED_FRDSQL01_keep_7_years';
DECLARE @db sysname, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW', N'DBAdmin', N'master', N'msdb') ORDER BY database_id;
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF DATABASEPROPERTYEX(@db, 'Status') = N'RESTORING' BEGIN SET @sql = N'RESTORE DATABASE ' + QUOTENAME(@db) + N' WITH RECOVERY;'; EXEC sys.sp_executesql @sql; END;
    IF @db NOT IN (N'master', N'msdb', N'DBAdmin') BEGIN SET @sql = N'ALTER DATABASE ' + QUOTENAME(@db) + N' SET READ_ONLY WITH ROLLBACK IMMEDIATE;'; EXEC sys.sp_executesql @sql; END;
    SET @sql = N'BACKUP DATABASE ' + QUOTENAME(@db) + N' TO DISK = N''\\frdbk01\sqlbackup\RETIRED_FRDSQL01_keep_7_years\' + @db + N'_final.bak'' WITH COPY_ONLY, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
    RESTORE VERIFYONLY FROM DISK = N''\\frdbk01\sqlbackup\RETIRED_FRDSQL01_keep_7_years\' + @db + N'_final.bak'' WITH CHECKSUM;';
    EXEC sys.sp_executesql @sql;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
PRINT 'Final backups written and verified. Keep certificate FRD_TDE_2021 and its password for the same seven years: without it the ProducerPay backup cannot be read.';
GO
