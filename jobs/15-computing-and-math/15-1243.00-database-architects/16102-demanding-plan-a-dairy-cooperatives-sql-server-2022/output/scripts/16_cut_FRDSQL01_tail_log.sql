/* ==============================================================================================
   16_cut_FRDSQL01_tail_log.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 00:20
   Run by      T. Brooks. Checked by C. Guzman
   Allow       11 minutes together with the restore in script 17 (4 + 2 + 5, rehearsal 2)
   Purpose     Ends the remaining sessions and takes the last log backup WITH NORECOVERY.
               From here FRDSQL01 accepts no change, and everything committed before the stop
               is in the three tail files. FrioDW stays online there.
   Stop if     a tail backup fails. Run script 33 to put FRDSQL01 back in service.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldServer "FRDSQL01"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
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

/* Figures to compare with script 17. Write them in the runbook. */
SELECT 'MilkTrack' AS db, (SELECT MAX(TicketId) FROM MilkTrack.dbo.ScaleTicket) AS last_id, (SELECT TOP (1) TicketNo FROM MilkTrack.dbo.ScaleTicket ORDER BY TicketId DESC) AS last_ticket
UNION ALL SELECT 'LotTrace', IDENT_CURRENT('LotTrace.dbo.InventoryMovement'), NULL
UNION ALL SELECT 'ProducerPay', (SELECT MAX(SettlementTicketId) FROM ProducerPay.dbo.SettlementTicket), NULL;
GO
USE master;
DECLARE @k nvarchar(max) = N'', @db sysname;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT n FROM (VALUES (N'MilkTrack'), (N'ProducerPay'), (N'LotTrace')) v(n);
OPEN c; FETCH NEXT FROM c INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @k = N'ALTER DATABASE ' + QUOTENAME(@db) + N' SET RESTRICTED_USER WITH ROLLBACK IMMEDIATE;';
    EXEC sys.sp_executesql @k;
    SET @k = N'';
    SELECT @k += N'KILL ' + CAST(session_id AS nvarchar(10)) + N';' FROM sys.dm_exec_sessions WHERE is_user_process = 1 AND database_id = DB_ID(@db) AND session_id <> @@SPID;
    IF @k <> N'' EXEC sys.sp_executesql @k;
    FETCH NEXT FROM c INTO @db;
END;
CLOSE c; DEALLOCATE c;
GO
BACKUP LOG MilkTrack TO DISK = N'$(Share)\MilkTrack_tail.trn' WITH NORECOVERY, INIT, FORMAT, CHECKSUM, COMPRESSION;
BACKUP LOG ProducerPay TO DISK = N'$(Share)\ProducerPay_tail.trn' WITH NORECOVERY, INIT, FORMAT, CHECKSUM, COMPRESSION;
BACKUP LOG LotTrace TO DISK = N'$(Share)\LotTrace_tail.trn' WITH NORECOVERY, INIT, FORMAT, CHECKSUM, COMPRESSION;
GO
SELECT name, state_desc FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW');      -- RESTORING three times, FrioDW ONLINE
PRINT 'Tail backups complete. Go on with script 17 on FRDSQL11 and script 18 on FRDSQL12.';
GO
