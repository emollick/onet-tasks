/* ==============================================================================================
   19_cut_FRDSQL11_checkdb.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 00:40
   Run by      T. Brooks
   Allow       69 minutes (22 + 8 + 39, rehearsal 2 on Developer Edition). Rehearsal 3 gives the figure for Standard Edition
   Purpose     DBCC CHECKDB WITH PHYSICAL_ONLY on the three databases, one after the other
               (DBS-07 4.2). FrioDW was checked on Saturday.
   Stop if     any error is reported, or the checks are not finished by 02:08. Call decision
               point D4.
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

PRINT CONVERT(char(8), GETDATE(), 108) + '  MilkTrack';
DBCC CHECKDB (N'MilkTrack') WITH PHYSICAL_ONLY, NO_INFOMSGS;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  ProducerPay';
DBCC CHECKDB (N'ProducerPay') WITH PHYSICAL_ONLY, NO_INFOMSGS;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  LotTrace';
DBCC CHECKDB (N'LotTrace') WITH PHYSICAL_ONLY, NO_INFOMSGS;
GO
PRINT CONVERT(char(8), GETDATE(), 108) + '  All three clean.';
GO
