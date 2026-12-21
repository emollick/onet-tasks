/* ==============================================================================================
   05_prep_FRDSQL01_tier1_seed_backup.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Tuesday 9 June 2026, 18:00 (no freeze that day). Also for rehearsals 3 and 4
   Run by      F. Luna
   Allow       2 h 42 min (48 + 26 + 88, rehearsal 2)
   Purpose     Full backups of the three Tier 1 databases, 8 files each, to start the copies
               at Friona and Amarillo. COPY_ONLY leaves the differential chain and the
               present log shipping alone.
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

EXEC master.sys.xp_create_subdir N'$(Share)';
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  MilkTrack';
BACKUP DATABASE MilkTrack TO
     DISK = N'$(Share)\MilkTrack_seed_1.bak',
     DISK = N'$(Share)\MilkTrack_seed_2.bak',
     DISK = N'$(Share)\MilkTrack_seed_3.bak',
     DISK = N'$(Share)\MilkTrack_seed_4.bak',
     DISK = N'$(Share)\MilkTrack_seed_5.bak',
     DISK = N'$(Share)\MilkTrack_seed_6.bak',
     DISK = N'$(Share)\MilkTrack_seed_7.bak',
     DISK = N'$(Share)\MilkTrack_seed_8.bak'
WITH COPY_ONLY, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  ProducerPay';
BACKUP DATABASE ProducerPay TO
     DISK = N'$(Share)\ProducerPay_seed_1.bak',
     DISK = N'$(Share)\ProducerPay_seed_2.bak',
     DISK = N'$(Share)\ProducerPay_seed_3.bak',
     DISK = N'$(Share)\ProducerPay_seed_4.bak',
     DISK = N'$(Share)\ProducerPay_seed_5.bak',
     DISK = N'$(Share)\ProducerPay_seed_6.bak',
     DISK = N'$(Share)\ProducerPay_seed_7.bak',
     DISK = N'$(Share)\ProducerPay_seed_8.bak'
WITH COPY_ONLY, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  LotTrace';
BACKUP DATABASE LotTrace TO
     DISK = N'$(Share)\LotTrace_seed_1.bak',
     DISK = N'$(Share)\LotTrace_seed_2.bak',
     DISK = N'$(Share)\LotTrace_seed_3.bak',
     DISK = N'$(Share)\LotTrace_seed_4.bak',
     DISK = N'$(Share)\LotTrace_seed_5.bak',
     DISK = N'$(Share)\LotTrace_seed_6.bak',
     DISK = N'$(Share)\LotTrace_seed_7.bak',
     DISK = N'$(Share)\LotTrace_seed_8.bak'
WITH COPY_ONLY, INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 10;
GO
PRINT 'Seed backups complete. C. Guzman now copies them to X:\Seed on FRDSQL11 and FRDSQL12.';
GO
