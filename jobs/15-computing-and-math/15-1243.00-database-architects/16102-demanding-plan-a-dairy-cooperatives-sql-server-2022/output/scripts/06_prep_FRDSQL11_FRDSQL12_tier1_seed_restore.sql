/* ==============================================================================================
   06_prep_FRDSQL11_FRDSQL12_tier1_seed_restore.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11 and then FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        9 June from about 22:50 on FRDSQL11 and 10 June on FRDSQL12, when the files have arrived in X:\Seed. Also for rehearsals 3 and 4
   Run by      F. Luna
   Allow       3 h 01 min on FRDSQL11 (56 + 24 + 101, rehearsal 2). FRDSQL12 has not been timed
   Purpose     Restores the three seed backups and leaves them restoring. Both servers then
               follow FRDSQL01 from the log backups it already takes. Run on FRDSQL11, then
               on FRDSQL12.
   Stop if     a restore fails with message 33111 (certificate) or the log shipping restore
               job reports a gap.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(NewServer)' = N'$' + N'(NewServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(NewServer)', N'$(DrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

IF NOT EXISTS (SELECT 1 FROM sys.certificates WHERE name = N'FRD_TDE_2021') THROW 51040, 'TDE certificate missing. Run script 03 first.', 1;
GO
/* Remove log shipping left over from a rehearsal */
DECLARE @d sysname, @p sysname, @s sysname;
DECLARE a CURSOR LOCAL STATIC FOR SELECT secondary_database FROM msdb.dbo.log_shipping_secondary_databases;
OPEN a; FETCH NEXT FROM a INTO @d;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC master.dbo.sp_delete_log_shipping_secondary_database @secondary_database = @d; FETCH NEXT FROM a INTO @d; END;
CLOSE a; DEALLOCATE a;
DECLARE b CURSOR LOCAL STATIC FOR SELECT primary_server, primary_database FROM msdb.dbo.log_shipping_secondary;
OPEN b; FETCH NEXT FROM b INTO @p, @d;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC master.dbo.sp_delete_log_shipping_secondary_primary @primary_server = @p, @primary_database = @d; FETCH NEXT FROM b INTO @p, @d; END;
CLOSE b; DEALLOCATE b;
DECLARE e CURSOR LOCAL STATIC FOR SELECT p.primary_database, s.secondary_server FROM msdb.dbo.log_shipping_primary_databases p JOIN msdb.dbo.log_shipping_primary_secondaries s ON s.primary_id = p.primary_id;
OPEN e; FETCH NEXT FROM e INTO @d, @s;
WHILE @@FETCH_STATUS = 0
BEGIN
    EXEC master.dbo.sp_delete_log_shipping_primary_secondary @primary_database = @d, @secondary_server = @s, @secondary_database = @d;
    EXEC master.dbo.sp_delete_log_shipping_primary_database @database = @d;
    FETCH NEXT FROM e INTO @d, @s;
END;
CLOSE e; DEALLOCATE e;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  MilkTrack';
IF DATABASEPROPERTYEX(N'MilkTrack', 'Status') = N'ONLINE' ALTER DATABASE MilkTrack SET OFFLINE WITH ROLLBACK IMMEDIATE;      -- left from a rehearsal
RESTORE DATABASE MilkTrack FROM
     DISK = N'X:\Seed\MilkTrack_seed_1.bak',
     DISK = N'X:\Seed\MilkTrack_seed_2.bak',
     DISK = N'X:\Seed\MilkTrack_seed_3.bak',
     DISK = N'X:\Seed\MilkTrack_seed_4.bak',
     DISK = N'X:\Seed\MilkTrack_seed_5.bak',
     DISK = N'X:\Seed\MilkTrack_seed_6.bak',
     DISK = N'X:\Seed\MilkTrack_seed_7.bak',
     DISK = N'X:\Seed\MilkTrack_seed_8.bak'
WITH MOVE N'MilkTrack_Primary' TO N'E:\SQLData\MilkTrack.mdf',
     MOVE N'MilkTrack_Data1' TO N'E:\SQLData\MilkTrack_1.ndf',
     MOVE N'MilkTrack_Data2' TO N'E:\SQLData\MilkTrack_2.ndf',
     MOVE N'MilkTrack_Images' TO N'E:\SQLData\MilkTrack_Img.ndf',
     MOVE N'MilkTrack_Log' TO N'L:\SQLLog\MilkTrack_log.ldf',
     NORECOVERY, REPLACE, CHECKSUM, STATS = 10;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  ProducerPay';
IF DATABASEPROPERTYEX(N'ProducerPay', 'Status') = N'ONLINE' ALTER DATABASE ProducerPay SET OFFLINE WITH ROLLBACK IMMEDIATE;      -- left from a rehearsal
RESTORE DATABASE ProducerPay FROM
     DISK = N'X:\Seed\ProducerPay_seed_1.bak',
     DISK = N'X:\Seed\ProducerPay_seed_2.bak',
     DISK = N'X:\Seed\ProducerPay_seed_3.bak',
     DISK = N'X:\Seed\ProducerPay_seed_4.bak',
     DISK = N'X:\Seed\ProducerPay_seed_5.bak',
     DISK = N'X:\Seed\ProducerPay_seed_6.bak',
     DISK = N'X:\Seed\ProducerPay_seed_7.bak',
     DISK = N'X:\Seed\ProducerPay_seed_8.bak'
WITH MOVE N'PPAY_dat' TO N'E:\SQLData\ProducerPay.mdf',
     MOVE N'PPAY_log' TO N'L:\SQLLog\ProducerPay_log.ldf',
     NORECOVERY, REPLACE, CHECKSUM, STATS = 10;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  LotTrace';
IF DATABASEPROPERTYEX(N'LotTrace', 'Status') = N'ONLINE' ALTER DATABASE LotTrace SET OFFLINE WITH ROLLBACK IMMEDIATE;      -- left from a rehearsal
RESTORE DATABASE LotTrace FROM
     DISK = N'X:\Seed\LotTrace_seed_1.bak',
     DISK = N'X:\Seed\LotTrace_seed_2.bak',
     DISK = N'X:\Seed\LotTrace_seed_3.bak',
     DISK = N'X:\Seed\LotTrace_seed_4.bak',
     DISK = N'X:\Seed\LotTrace_seed_5.bak',
     DISK = N'X:\Seed\LotTrace_seed_6.bak',
     DISK = N'X:\Seed\LotTrace_seed_7.bak',
     DISK = N'X:\Seed\LotTrace_seed_8.bak'
WITH MOVE N'LotTrace_Primary' TO N'E:\SQLData\LotTrace.mdf',
     MOVE N'LotTrace_Mv2020' TO N'E:\SQLData\LotTrace_Mv2020.ndf',
     MOVE N'LotTrace_Mv2021' TO N'E:\SQLData\LotTrace_Mv2021.ndf',
     MOVE N'LotTrace_Mv2022' TO N'E:\SQLData\LotTrace_Mv2022.ndf',
     MOVE N'LotTrace_Mv2023' TO N'E:\SQLData\LotTrace_Mv2023.ndf',
     MOVE N'LotTrace_Mv2024' TO N'E:\SQLData\LotTrace_Mv2024.ndf',
     MOVE N'LotTrace_Mv2025' TO N'E:\SQLData\LotTrace_Mv2025.ndf',
     MOVE N'LotTrace_Mv2026' TO N'E:\SQLData\LotTrace_Mv2026.ndf',
     MOVE N'LotTrace_Idx' TO N'E:\SQLData\LotTrace_Idx.ndf',
     MOVE N'LotTrace_Log' TO N'L:\SQLLog\LotTrace_log.ldf',
     NORECOVERY, REPLACE, CHECKSUM, STATS = 10;
GO
/* Log shipping secondaries. They read the log backups that FRDSQL01 already takes every 15 minutes. Nothing changes on FRDSQL01. */
DECLARE @db sysname, @src nvarchar(500), @cj sysname, @rj sysname, @cid uniqueidentifier, @rid uniqueidentifier, @sec uniqueidentifier, @sch int, @sn sysname, @p sysname = N'$(OldServer)';
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT primary_database, backup_share FROM DBAdmin.cr0117.LogShipping;
OPEN c; FETCH NEXT FROM c INTO @db, @src;
WHILE @@FETCH_STATUS = 0
BEGIN
    SELECT @cj = N'LSCopy_' + @p + N'_' + @db, @rj = N'LSRestore_' + @p + N'_' + @db, @cid = NULL, @rid = NULL, @sec = NULL;
    EXEC master.dbo.sp_add_log_shipping_secondary_primary @primary_server = @p, @primary_database = @db,
         @backup_source_directory = @src, @backup_destination_directory = N'X:\LSCopy', @copy_job_name = @cj, @restore_job_name = @rj,
         @file_retention_period = 4320, @overwrite = 1, @copy_job_id = @cid OUTPUT, @restore_job_id = @rid OUTPUT, @secondary_id = @sec OUTPUT;
    EXEC master.dbo.sp_add_log_shipping_secondary_database @secondary_database = @db, @primary_server = @p, @primary_database = @db,
         @restore_delay = 0, @restore_mode = 0, @disconnect_users = 0, @restore_threshold = 60, @threshold_alert_enabled = 1,
         @history_retention_period = 20160, @overwrite = 1;
    SET @sn = N'Every 15 min copy ' + @db;
    EXEC msdb.dbo.sp_add_jobschedule @job_id = @cid, @name = @sn, @enabled = 1, @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15, @active_start_time = 000300, @active_end_time = 235959;
    SET @sn = N'Every 15 min restore ' + @db;
    EXEC msdb.dbo.sp_add_jobschedule @job_id = @rid, @name = @sn, @enabled = 1, @freq_type = 4, @freq_interval = 1, @freq_subday_type = 4, @freq_subday_interval = 15, @active_start_time = 000600, @active_end_time = 235959;
    EXEC msdb.dbo.sp_update_job @job_id = @cid, @enabled = 1;
    EXEC msdb.dbo.sp_update_job @job_id = @rid, @enabled = 1;
    FETCH NEXT FROM c INTO @db, @src;
END;
CLOSE c; DEALLOCATE c;
GO
SELECT name, state_desc FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace');      -- RESTORING
SELECT secondary_database, last_copied_file, last_restored_file, last_restored_date FROM msdb.dbo.log_shipping_monitor_secondary;
PRINT 'Seed restore complete. After the first hour last_restored_date must stay within 45 minutes of now.';
GO
