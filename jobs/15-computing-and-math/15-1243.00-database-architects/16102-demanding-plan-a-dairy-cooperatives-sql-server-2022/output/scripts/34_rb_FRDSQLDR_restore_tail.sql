/* ==============================================================================================
   34_rb_FRDSQLDR_restore_tail.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQLDR  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Only if N. Pruitt has decided on rollback. After script 33, within the hour
   Run by      C. Guzman
   Allow       10 minutes
   Purpose     Applies the tail log backups to the old copy at Amarillo. Without this the
               next log backups of FRDSQL01 would not fit and the copy would stop.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar OldDrServer "FRDSQLDR"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldDrServer)' = N'$' + N'(OldDrServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldDrServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

/* The restore jobs on this server apply everything up to the tail first. Run them by hand if a gap (message 4305) is reported. */
RESTORE LOG MilkTrack   FROM DISK = N'$(Share)\MilkTrack_tail.trn'   WITH NORECOVERY;
RESTORE LOG ProducerPay FROM DISK = N'$(Share)\ProducerPay_tail.trn' WITH NORECOVERY;
RESTORE LOG LotTrace    FROM DISK = N'$(Share)\LotTrace_tail.trn'    WITH NORECOVERY;
SELECT destination_database_name, MAX(restore_date) AS last_restore FROM msdb.dbo.restorehistory WHERE restore_type = 'L' GROUP BY destination_database_name;
PRINT 'Check after 30 minutes that the log shipping restore jobs go on.';
GO
