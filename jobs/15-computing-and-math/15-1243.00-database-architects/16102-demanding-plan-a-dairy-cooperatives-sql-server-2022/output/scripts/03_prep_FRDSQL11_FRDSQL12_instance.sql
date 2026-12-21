/* ==============================================================================================
   03_prep_FRDSQL11_FRDSQL12_instance.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11 and then FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        2 April 2026, after SQL Server 2022 Standard is installed
   Run by      F. Luna
   Allow       10 minutes for each server, then restart the SQL Server service
   Purpose     Checks edition, collation and the number of cores in use. Sets instance
               options, default paths and tempdb. Installs the TDE certificate. Run on
               FRDSQL11, then on FRDSQL12.
   Stop if     any check in part 1 fails. Correct the build before anything else is
               installed.
   Fill in     PwdMasterKeyNew, PwdTdeFile. Nothing else.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
:setvar KeyShare "\\frdsafe01\keys\sql\CR-2026-0117"
:setvar PwdMasterKeyNew "<<vault SQL-0117, entry MASTER-DMK-2022>>"
:setvar PwdTdeFile "<<vault SQL-0117, entry TDE-FILE>>"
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
IF N'$(PwdMasterKeyNew)' LIKE N'<<%' OR N'$(PwdTdeFile)' LIKE N'<<%'
BEGIN RAISERROR('Fill in the password lines at the top from the vault first. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

/* 1. The build. Standard Edition uses at most 4 sockets or 24 cores, whichever is less: 16 sockets x 1 core would give only 4 cores. */
DECLARE @new bit = CASE WHEN CAST(SERVERPROPERTY('MachineName') AS sysname) = N'$(NewServer)' THEN 1 ELSE 0 END, @cores int, @online int, @sockets int, @m nvarchar(400);
SELECT @cores = cpu_count, @sockets = socket_count FROM sys.dm_os_sys_info;
SELECT @online = COUNT(*) FROM sys.dm_os_schedulers WHERE status = N'VISIBLE ONLINE';
SELECT SERVERPROPERTY('Edition') AS Edition, SERVERPROPERTY('ProductVersion') AS Build, @sockets AS Sockets, @cores AS Cores, @online AS CoresInUse, SERVERPROPERTY('Collation') AS Collation;
IF CAST(SERVERPROPERTY('Edition') AS nvarchar(100)) NOT LIKE N'Standard Edition%' THROW 51020, 'Not Standard Edition. The rehearsal must run on the edition that was bought.', 1;
IF CAST(SERVERPROPERTY('ProductMajorVersion') AS int) <> 16 THROW 51021, 'Not SQL Server 2022.', 1;
IF CAST(SERVERPROPERTY('Collation') AS nvarchar(100)) <> N'SQL_Latin1_General_CP1_CI_AS' THROW 51022, 'Wrong server collation. Reinstall with /SQLCOLLATION=SQL_Latin1_General_CP1_CI_AS.', 1;
IF @online <> IIF(@new = 1, 16, 8)
BEGIN
    SET @m = CONCAT(N'SQL Server is using ', @online, N' cores of ', IIF(@new = 1, 16, 8), N'. C. Guzman must set 1 socket x ', IIF(@new = 1, 16, 8), N' cores and turn CPU hot add off.');
    THROW 51023, @m, 1;
END;
GO
/* 2. Instance options. Options not listed stay at the vendor default, including clr strict security = 1 (DBS-07 8.2). */
EXEC sys.sp_configure N'show advanced options', 1; RECONFIGURE;
DECLARE @mem int = CASE WHEN CAST(SERVERPROPERTY('MachineName') AS sysname) = N'$(NewServer)' THEN 172032 ELSE 112640 END;
EXEC sys.sp_configure N'max server memory (MB)', @mem;
EXEC sys.sp_configure N'min server memory (MB)', 0;
EXEC sys.sp_configure N'max degree of parallelism', 8;
EXEC sys.sp_configure N'cost threshold for parallelism', 30;
EXEC sys.sp_configure N'optimize for ad hoc workloads', 1;
EXEC sys.sp_configure N'fill factor (%)', 90;
EXEC sys.sp_configure N'backup compression default', 1;
EXEC sys.sp_configure N'backup checksum default', 1;
EXEC sys.sp_configure N'blocked process threshold (s)', 15;
EXEC sys.sp_configure N'clr enabled', 1;
EXEC sys.sp_configure N'cross db ownership chaining', 1;     -- as today: trg_SiloDraw_ai writes from LotTrace into MilkTrack
EXEC sys.sp_configure N'Database Mail XPs', 1;
EXEC sys.sp_configure N'remote admin connections', 1;
EXEC sys.sp_configure N'remote query timeout (s)', 600;
RECONFIGURE;
IF NOT EXISTS (SELECT 1 FROM sys.configurations WHERE name = N'clr strict security' AND value_in_use = 1) THROW 51024, 'clr strict security must stay at 1 (DBS-07 8.2).', 1;
GO
/* 3. Default paths. The backup folder carries the new server name. */
DECLARE @bk nvarchar(260) = N'\\frdbk01\sqlbackup\' + CAST(SERVERPROPERTY('MachineName') AS sysname);
EXEC master.sys.xp_create_subdir N'E:\SQLData';
EXEC master.sys.xp_create_subdir N'J:\SQLDataDW';
EXEC master.sys.xp_create_subdir N'L:\SQLLog';
EXEC master.sys.xp_create_subdir N'X:\LSCopy';
EXEC master.sys.xp_create_subdir @bk;
EXEC master.dbo.xp_instance_regwrite N'HKEY_LOCAL_MACHINE', N'Software\Microsoft\MSSQLServer\MSSQLServer', N'DefaultData', N'REG_SZ', N'E:\SQLData';
EXEC master.dbo.xp_instance_regwrite N'HKEY_LOCAL_MACHINE', N'Software\Microsoft\MSSQLServer\MSSQLServer', N'DefaultLog',  N'REG_SZ', N'L:\SQLLog';
EXEC master.dbo.xp_instance_regwrite N'HKEY_LOCAL_MACHINE', N'Software\Microsoft\MSSQLServer\MSSQLServer', N'BackupDirectory', N'REG_SZ', @bk;
GO
/* 4. tempdb: 8 equal data files and one log on T: */
DECLARE @mb int = CASE WHEN CAST(SERVERPROPERTY('MachineName') AS sysname) = N'$(NewServer)' THEN 40960 ELSE 20480 END,
        @i int = 1, @name sysname, @sql nvarchar(max);
EXEC master.sys.xp_create_subdir N'T:\TempDB';
WHILE @i <= 8
BEGIN
    SET @name = NULL;
    SELECT @name = name FROM (SELECT name, ROW_NUMBER() OVER (ORDER BY file_id) AS rn FROM tempdb.sys.database_files WHERE type = 0) f WHERE f.rn = @i;
    IF @name IS NULL
        SET @sql = CONCAT(N'ALTER DATABASE tempdb ADD FILE (NAME = N''tempdev', @i, N''', FILENAME = N''T:\TempDB\tempdb', @i, N'.ndf'', SIZE = ', @mb, N'MB, FILEGROWTH = 1024MB);');
    ELSE
        SET @sql = CONCAT(N'ALTER DATABASE tempdb MODIFY FILE (NAME = ', QUOTENAME(@name), N', FILENAME = N''T:\TempDB\tempdb', @i, IIF(@i = 1, N'.mdf', N'.ndf'), N''', SIZE = ', @mb, N'MB, FILEGROWTH = 1024MB);');
    EXEC sys.sp_executesql @sql;
    SET @i += 1;
END;
SELECT @name = name FROM tempdb.sys.database_files WHERE type = 1;
SET @sql = CONCAT(N'ALTER DATABASE tempdb MODIFY FILE (NAME = ', QUOTENAME(@name), N', FILENAME = N''T:\TempDB\templog.ldf'', SIZE = ', @mb, N'MB, FILEGROWTH = 1024MB);');
EXEC sys.sp_executesql @sql;
GO
/* 5. TDE certificate. Without it ProducerPay cannot be restored (message 33111, rehearsal 1). */
USE master;
IF NOT EXISTS (SELECT 1 FROM sys.symmetric_keys WHERE name = N'##MS_DatabaseMasterKey##')
    CREATE MASTER KEY ENCRYPTION BY PASSWORD = N'$(PwdMasterKeyNew)';
IF NOT EXISTS (SELECT 1 FROM sys.certificates WHERE name = N'FRD_TDE_2021')
    CREATE CERTIFICATE FRD_TDE_2021 FROM FILE = N'$(KeyShare)\2026-04\FRD_TDE_2021.cer'
        WITH PRIVATE KEY (FILE = N'$(KeyShare)\2026-04\FRD_TDE_2021.pvk', DECRYPTION BY PASSWORD = N'$(PwdTdeFile)');
SELECT name, thumbprint, pvt_key_encryption_type_desc FROM sys.certificates WHERE name = N'FRD_TDE_2021';   -- thumbprint must equal the one printed by script 02
DECLARE @f nvarchar(400) = N'BACKUP MASTER KEY TO FILE = N''$(KeyShare)\2026-04\master_dmk_' + CAST(SERVERPROPERTY('MachineName') AS sysname)
      + N'_' + FORMAT(SYSDATETIME(), N'yyyyMMddHHmmss') + N'.key'' ENCRYPTION BY PASSWORD = N''$(PwdTdeFile)'';';
EXEC sys.sp_executesql @f;
PRINT 'Instance settings complete. Restart the SQL Server service, then check that tempdb has 8 data files on T:.';
GO
