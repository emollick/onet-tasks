/* ==============================================================================================
   02_prep_key_backup.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01 and then FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        1 April 2026 on FRDSQL01. After the change, 22 June, on FRDSQL11 with KeySet set to 2026-06 (DBS-07 8.1)
   Run by      F. Luna in April, T. Brooks in June, with B. Contreras (holds the envelope and the second signature on frdsafe01)
   Allow       5 minutes
   Purpose     Backs up the TDE certificate, the ProducerPay master key and certBank with
               their private keys. Each run writes a new set of files. Restoring ProducerPay
               on FRDSQL11 and FRDSQL12 in script 06 is the test of the certificate.
   Fill in     PwdTdeFile, PwdPpayMasterKey. Nothing else.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar OldServer "FRDSQL01"
:setvar KeyShare "\\frdsafe01\keys\sql\CR-2026-0117"
:setvar KeySet "2026-04"
:setvar PwdTdeFile "<<vault SQL-0117, entry TDE-FILE>>"
:setvar PwdPpayMasterKey "<<sealed envelope, B. Contreras>>"
GO
SET NOCOUNT ON; SET XACT_ABORT ON; SET QUOTED_IDENTIFIER ON; SET ANSI_NULLS ON; SET ANSI_WARNINGS ON; SET ANSI_PADDING ON;
SET CONCAT_NULL_YIELDS_NULL ON; SET ARITHABORT ON; SET NUMERIC_ROUNDABORT OFF;
IF N'$(OldServer)' = N'$' + N'(OldServer)'
BEGIN RAISERROR('Turn on SQLCMD mode (Query menu) and run again. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO
IF CAST(SERVERPROPERTY('MachineName') AS sysname) NOT IN (N'$(OldServer)', N'$(NewServer)')
BEGIN RAISERROR('Wrong server for this script. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF IS_SRVROLEMEMBER('sysadmin') <> 1
BEGIN RAISERROR('Sign in with a sysadmin account. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
IF N'$(PwdTdeFile)' LIKE N'<<%' OR N'$(PwdPpayMasterKey)' LIKE N'<<%'
BEGIN RAISERROR('Fill in the password lines at the top from the vault first. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

EXEC master.sys.xp_create_subdir N'$(KeyShare)\$(KeySet)';
GO
USE master;
BACKUP CERTIFICATE FRD_TDE_2021 TO FILE = N'$(KeyShare)\$(KeySet)\FRD_TDE_2021.cer'
    WITH PRIVATE KEY (FILE = N'$(KeyShare)\$(KeySet)\FRD_TDE_2021.pvk', ENCRYPTION BY PASSWORD = N'$(PwdTdeFile)');
GO
USE ProducerPay;
OPEN MASTER KEY DECRYPTION BY PASSWORD = N'$(PwdPpayMasterKey)';     -- proves that the password in the envelope is the right one
BACKUP MASTER KEY TO FILE = N'$(KeyShare)\$(KeySet)\ProducerPay_dmk.key' ENCRYPTION BY PASSWORD = N'$(PwdTdeFile)';
BACKUP CERTIFICATE certBank TO FILE = N'$(KeyShare)\$(KeySet)\certBank.cer'
    WITH PRIVATE KEY (FILE = N'$(KeyShare)\$(KeySet)\certBank.pvk', ENCRYPTION BY PASSWORD = N'$(PwdTdeFile)');
CLOSE MASTER KEY;
GO
SELECT name, subject, expiry_date, pvt_key_encryption_type_desc, thumbprint FROM master.sys.certificates WHERE name = N'FRD_TDE_2021';
PRINT 'Key backup complete. Seal the envelope again.';
GO
