/* ==============================================================================================
   20_cut_FRDSQL11_configure.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, 01:49
   Run by      T. Brooks. B. Contreras opens the envelope. Checked by C. Guzman
   Allow       15 minutes (rehearsal 2)
   Purpose     Owners, database options, login mapping, the ProducerPay master key, Query
               Store and the warehouse intake load. Compatibility levels are left exactly as
               they were: 110, 120 and 130.
   Fill in     PwdPpayMasterKey. Nothing else.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar PwdPpayMasterKey "<<sealed envelope, B. Contreras>>"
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
IF N'$(PwdPpayMasterKey)' LIKE N'<<%'
BEGIN RAISERROR('Fill in the password lines at the top from the vault first. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

/* 1. Owners and options as on FRDSQL01, except TRUSTWORTHY, which stays OFF (DBS-07 8.2) */
DECLARE @db sysname, @o sysname, @cl tinyint, @sql nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR SELECT name, owner_name, compatibility_level FROM DBAdmin.cr0117.DatabaseInfo WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace');
OPEN c; FETCH NEXT FROM c INTO @db, @o, @cl;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'ALTER AUTHORIZATION ON DATABASE::' + QUOTENAME(@db) + N' TO ' + QUOTENAME(@o) + N';
    ALTER DATABASE ' + QUOTENAME(@db) + N' SET TRUSTWORTHY OFF;
    ALTER DATABASE ' + QUOTENAME(@db) + N' SET COMPATIBILITY_LEVEL = ' + CAST(@cl AS nvarchar(3)) + N';
    ALTER DATABASE ' + QUOTENAME(@db) + N' SET QUERY_STORE = ON (OPERATION_MODE = READ_WRITE, QUERY_CAPTURE_MODE = AUTO, MAX_STORAGE_SIZE_MB = 4096, INTERVAL_LENGTH_MINUTES = 60, CLEANUP_POLICY = (STALE_QUERY_THRESHOLD_DAYS = 60));';
    EXEC sys.sp_executesql @sql;
    FETCH NEXT FROM c INTO @db, @o, @cl;
END;
CLOSE c; DEALLOCATE c;
GO
/* 2. The ProducerPay master key is tied to the old server. Without this step the ACH export cannot read account numbers. */
USE ProducerPay;
OPEN MASTER KEY DECRYPTION BY PASSWORD = N'$(PwdPpayMasterKey)';
ALTER MASTER KEY ADD ENCRYPTION BY SERVICE MASTER KEY;
CLOSE MASTER KEY;
GO
/* 3. Users without a matching login. The SIDs were kept, so this should list nothing. */
DECLARE @sql nvarchar(max) = N'';
SELECT @sql += N'SELECT ''' + name + N''' AS db, p.name COLLATE DATABASE_DEFAULT AS user_without_login FROM ' + QUOTENAME(name) + N'.sys.database_principals p
WHERE p.type IN (''S'', ''U'', ''G'') AND p.authentication_type IN (1, 3) AND p.principal_id > 4 AND NOT EXISTS (SELECT 1 FROM sys.server_principals s WHERE s.sid = p.sid) UNION ALL '
FROM sys.databases WHERE name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW');
SET @sql = LEFT(@sql, LEN(@sql) - 10) + N';';
EXEC sys.sp_executesql @sql;
/* 4. Default databases of the logins */
SET @sql = N'';
SELECT @sql += N'ALTER LOGIN ' + QUOTENAME(name) + N' WITH DEFAULT_DATABASE = ' + QUOTENAME(default_database_name) + N';' FROM DBAdmin.cr0117.Logins WHERE DB_ID(default_database_name) IS NOT NULL AND default_database_name <> N'master';
EXEC sys.sp_executesql @sql;
GO
USE FrioDW;
GO
/* 5. Warehouse intake load. It names MilkTrack, so it can only be installed now that MilkTrack is online.
   As before, without the 400-day total of FactSiloReading. That total was joined but none of its columns was used, so the rows loaded are the same. */
ALTER PROCEDURE etl.usp_LoadFactIntake @LoadDate date
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DELETE dbo.FactIntake WHERE DateKey = CONVERT(int, CONVERT(char(8), @LoadDate, 112));
INSERT dbo.FactIntake (DateKey, TicketNo, ProducerKey, HaulerKey, RouteKey, SiloId, NetLb, TemperatureF, TurnMinutes)
SELECT CONVERT(int, CONVERT(char(8), t.WeighInTime, 112)), t.TicketNo, p.ProducerKey, t.HaulerId, t.RouteId, t.SiloId, t.NetLb, t.TemperatureF, DATEDIFF(MINUTE, t.WeighInTime, t.WeighOutTime)
FROM   MilkTrack.dbo.ScaleTicket t JOIN dbo.DimProducer p ON p.ProducerId = t.ProducerId
WHERE  t.WeighInTime >= @LoadDate AND t.WeighInTime < DATEADD(DAY, 1, @LoadDate);
GO
USE master;
GO
/* 6. Open for the business owners' checks. The alias still points to FRDSQL01, so nobody else arrives. */
ALTER DATABASE MilkTrack SET MULTI_USER; ALTER DATABASE ProducerPay SET MULTI_USER; ALTER DATABASE LotTrace SET MULTI_USER;
PRINT 'Configuration complete. Run script 21.';
GO
