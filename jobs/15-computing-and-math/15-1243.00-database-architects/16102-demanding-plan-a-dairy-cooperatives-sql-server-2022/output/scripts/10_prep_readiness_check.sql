/* ==============================================================================================
   10_prep_readiness_check.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01 and then FRDSQL11 and then FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Thursday 18 June 2026, 14:00, and Saturday 20 June, 21:30
   Run by      T. Brooks
   Allow       2 minutes on each server
   Purpose     Go or no-go facts for each server in one table. Changes nothing. Run on
               FRDSQL01, FRDSQL11 and FRDSQL12.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
:setvar CutoverDate "2026-06-21"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)', N'$(NewServer)', N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

DECLARE @me sysname = CAST(SERVERPROPERTY('MachineName') AS sysname), @cut datetime = '$(CutoverDate)';
CREATE TABLE #c (Item nvarchar(120), Found nvarchar(300), Result varchar(5));
IF @me = N'$(OldServer)'
BEGIN
    /* DBS-07 4.2: full CHECKDB within seven days before the change. The Sunday 13:30 job runs the full check. */
    INSERT #c SELECT N'Last clean CHECKDB, ' + name, CONVERT(nvarchar(30), CAST(DATABASEPROPERTYEX(name, 'LastGoodCheckDbTime') AS datetime), 120),
           IIF(CAST(DATABASEPROPERTYEX(name, 'LastGoodCheckDbTime') AS datetime) >= DATEADD(DAY, -7, @cut), 'PASS', 'FAIL')
    FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW');
    INSERT #c SELECT N'Last log backup, ' + d.name, CONVERT(nvarchar(30), MAX(b.backup_finish_date), 120), IIF(MAX(b.backup_finish_date) > DATEADD(MINUTE, -20, GETDATE()), 'PASS', 'FAIL')
    FROM sys.databases d LEFT JOIN msdb.dbo.backupset b ON b.database_name = d.name AND b.type = 'L' WHERE d.name IN (N'MilkTrack', N'ProducerPay', N'LotTrace') GROUP BY d.name;
    INSERT #c SELECT N'Lot balance code corrected (script 07)', CAST(COUNT(*) AS nvarchar(10)) + N' modules without NOEXPAND', IIF(COUNT(*) = 0, 'PASS', 'FAIL')
    FROM LotTrace.sys.sql_modules WHERE definition LIKE N'%vwLotBalance%' AND definition NOT LIKE N'%NOEXPAND%' AND definition NOT LIKE N'%CREATE VIEW dbo.vwLotBalance%';
    INSERT #c SELECT N'Open transaction older than 30 minutes', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 0, 'PASS', 'WARN') FROM sys.dm_tran_active_transactions t JOIN sys.dm_tran_session_transactions s ON s.transaction_id = t.transaction_id WHERE s.is_user_transaction = 1 AND t.transaction_begin_time < DATEADD(MINUTE, -30, GETDATE());
END
ELSE
BEGIN
    DECLARE @want int = IIF(@me = N'$(NewServer)', 16, 8), @on int = (SELECT COUNT(*) FROM sys.dm_os_schedulers WHERE status = N'VISIBLE ONLINE');
    INSERT #c VALUES (N'Cores in use by SQL Server', CAST(@on AS nvarchar(10)), IIF(@on = @want, 'PASS', 'FAIL'));
    INSERT #c VALUES (N'Edition and build', CAST(SERVERPROPERTY('Edition') AS nvarchar(60)) + N' ' + CAST(SERVERPROPERTY('ProductVersion') AS nvarchar(30)), IIF(CAST(SERVERPROPERTY('Edition') AS nvarchar(60)) LIKE N'Standard%', 'PASS', 'FAIL'));
    INSERT #c SELECT N'TDE certificate', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 1, 'PASS', 'FAIL') FROM master.sys.certificates WHERE name = N'FRD_TDE_2021';
    INSERT #c SELECT N'Scale parser trusted', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) >= 1, 'PASS', 'FAIL') FROM sys.trusted_assemblies t JOIN DBAdmin.cr0117.TrustedAssembly c ON c.hash_sha2_512 = t.[hash];
    INSERT #c SELECT N'Copy of ' + v.n, ISNULL(d.state_desc, N'missing'), IIF(d.state_desc = N'RESTORING' OR (v.n = N'FrioDW' AND d.state_desc = N'ONLINE'), 'PASS', IIF(v.n = N'FrioDW', IIF(@me = N'$(NewServer)', 'WARN', 'n/a'), 'FAIL'))      -- FrioDW arrives on Thursday evening
    FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace'), (N'FrioDW')) v(n) LEFT JOIN sys.databases d ON d.name = v.n;
    INSERT #c SELECT N'Log shipping behind, ' + secondary_database, CONCAT(DATEDIFF(MINUTE, last_restored_date, GETDATE()), N' min, latency ', last_restored_latency, N' min'),
           IIF(DATEDIFF(MINUTE, last_restored_date, GETDATE()) <= 45 AND last_restored_latency <= 45, 'PASS', 'FAIL') FROM msdb.dbo.log_shipping_monitor_secondary WHERE primary_server = N'$(OldServer)';
    INSERT #c SELECT N'Logins missing', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 0, 'PASS', 'FAIL') FROM DBAdmin.cr0117.Logins l WHERE NOT EXISTS (SELECT 1 FROM sys.server_principals p WHERE p.name = l.name COLLATE DATABASE_DEFAULT AND p.sid = l.sid);
    INSERT #c SELECT N'Jobs missing', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 0, 'PASS', 'FAIL') FROM DBAdmin.cr0117.Jobs j WHERE NOT EXISTS (SELECT 1 FROM msdb.dbo.sysjobs s WHERE s.name = j.name COLLATE DATABASE_DEFAULT);
    INSERT #c SELECT N'Business jobs enabled too early', CAST(COUNT(*) AS nvarchar(10)), IIF(COUNT(*) = 0, 'PASS', 'FAIL') FROM msdb.dbo.sysjobs s JOIN DBAdmin.cr0117.Jobs j ON j.name = s.name COLLATE DATABASE_DEFAULT WHERE s.enabled = 1;
    INSERT #c SELECT N'Free space on ' + v.volume_mount_point, CONCAT(MIN(v.available_bytes) / 1073741824, N' GB'), IIF(MIN(v.available_bytes) / 1073741824 > 50, 'PASS', 'FAIL')
    FROM sys.master_files f CROSS APPLY sys.dm_os_volume_stats(f.database_id, f.file_id) v GROUP BY v.volume_mount_point;
END;
SELECT @me AS Server, * FROM #c ORDER BY CASE Result WHEN 'FAIL' THEN 0 WHEN 'WARN' THEN 1 ELSE 2 END, Item;
IF EXISTS (SELECT 1 FROM #c WHERE Result = 'FAIL') PRINT 'NOT READY. Every FAIL must be cleared or accepted by N. Pruitt.'; ELSE PRINT 'READY.';
GO
