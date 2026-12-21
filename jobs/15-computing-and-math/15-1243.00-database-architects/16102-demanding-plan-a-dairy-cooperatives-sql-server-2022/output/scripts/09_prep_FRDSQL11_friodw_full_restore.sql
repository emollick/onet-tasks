/* ==============================================================================================
   09_prep_FRDSQL11_friodw_full_restore.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Thursday 18 June 2026, about 16:40, when the files are in X:\Seed (copy 2 h 17 min)
   Run by      F. Luna
   Allow       2 h 48 min (rehearsal 2)
   Purpose     Restores the full backup of FrioDW and leaves it restoring, ready for the
               differential.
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

IF DATABASEPROPERTYEX(N'FrioDW', 'Status') = N'ONLINE' ALTER DATABASE FrioDW SET OFFLINE WITH ROLLBACK IMMEDIATE;      -- left from a rehearsal
RESTORE DATABASE FrioDW FROM
     DISK = N'X:\Seed\FrioDW_full_1.bak',
     DISK = N'X:\Seed\FrioDW_full_2.bak',
     DISK = N'X:\Seed\FrioDW_full_3.bak',
     DISK = N'X:\Seed\FrioDW_full_4.bak',
     DISK = N'X:\Seed\FrioDW_full_5.bak',
     DISK = N'X:\Seed\FrioDW_full_6.bak',
     DISK = N'X:\Seed\FrioDW_full_7.bak',
     DISK = N'X:\Seed\FrioDW_full_8.bak'
WITH MOVE N'FrioDW_Primary' TO N'J:\SQLDataDW\FrioDW.mdf',
     MOVE N'FrioDW_F1' TO N'J:\SQLDataDW\FrioDW_F1.ndf',
     MOVE N'FrioDW_F2' TO N'J:\SQLDataDW\FrioDW_F2.ndf',
     MOVE N'FrioDW_F3' TO N'J:\SQLDataDW\FrioDW_F3.ndf',
     MOVE N'FrioDW_F4' TO N'J:\SQLDataDW\FrioDW_F4.ndf',
     MOVE N'FrioDW_F5' TO N'J:\SQLDataDW\FrioDW_F5.ndf',
     MOVE N'FrioDW_F6' TO N'J:\SQLDataDW\FrioDW_F6.ndf',
     MOVE N'FrioDW_F7' TO N'J:\SQLDataDW\FrioDW_F7.ndf',
     MOVE N'FrioDW_F8' TO N'J:\SQLDataDW\FrioDW_F8.ndf',
     MOVE N'FrioDW_Log' TO N'L:\SQLLog\FrioDW_log.ldf',
     NORECOVERY, REPLACE, CHECKSUM, STATS = 5;
PRINT 'FrioDW is restoring and waits for the differential on Saturday.';
GO
