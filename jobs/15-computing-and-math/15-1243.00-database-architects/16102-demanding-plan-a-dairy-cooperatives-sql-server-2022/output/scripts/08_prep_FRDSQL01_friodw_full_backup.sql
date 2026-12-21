/* ==============================================================================================
   08_prep_FRDSQL01_friodw_full_backup.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Thursday 18 June 2026, 12:00 (no freeze)
   Run by      F. Luna
   Allow       2 h 20 min (rehearsal 2)
   Purpose     Full backup of FrioDW in 8 files. It is the base for the differential of
               Saturday 20 June. FrioDW has no differential job, so no other backup depends
               on the old base. FrioDW stays in SIMPLE recovery.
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

BACKUP DATABASE FrioDW TO
     DISK = N'$(Share)\FrioDW_full_1.bak',
     DISK = N'$(Share)\FrioDW_full_2.bak',
     DISK = N'$(Share)\FrioDW_full_3.bak',
     DISK = N'$(Share)\FrioDW_full_4.bak',
     DISK = N'$(Share)\FrioDW_full_5.bak',
     DISK = N'$(Share)\FrioDW_full_6.bak',
     DISK = N'$(Share)\FrioDW_full_7.bak',
     DISK = N'$(Share)\FrioDW_full_8.bak'
WITH INIT, FORMAT, CHECKSUM, COMPRESSION, STATS = 5;
PRINT 'FrioDW full backup complete. C. Guzman now copies it to X:\Seed on FRDSQL11. Take no other full backup of FrioDW before script 11.';
GO
