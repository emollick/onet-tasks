/* ==============================================================================================
   01_prep_FRDSQL01_capture.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL01  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        1 April 2026. Run again at 09:00 on Thursday 18 June so that late changes are picked up
   Run by      F. Luna
   Allow       5 minutes
   Purpose     Records logins, jobs, mail, linked servers, settings, log shipping paths and
               the CLR assembly hash in DBAdmin, schema cr0117, then backs DBAdmin up for
               scripts 03 and 04. Also lists code that needs Enterprise Edition. Reads the
               four business databases, changes none of them.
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

USE DBAdmin;
GO
IF SCHEMA_ID(N'cr0117') IS NULL EXEC (N'CREATE SCHEMA cr0117;');
GO
DROP TABLE IF EXISTS cr0117.ServerConfig, cr0117.DatabaseInfo, cr0117.Logins, cr0117.LoginRoles, cr0117.LoginPerms, cr0117.Operators,
    cr0117.Jobs, cr0117.JobSteps, cr0117.JobSchedules, cr0117.MailAccount, cr0117.MailProfile, cr0117.LinkedServers, cr0117.LinkedLogins,
    cr0117.LogShipping, cr0117.TrustedAssembly, cr0117.CodeFindings;
GO
SELECT name, CAST(value AS bigint) AS value, CAST(value_in_use AS bigint) AS value_in_use
INTO   cr0117.ServerConfig FROM sys.configurations;

SELECT d.name, SUSER_SNAME(d.owner_sid) AS owner_name, d.compatibility_level, d.recovery_model_desc, d.snapshot_isolation_state,
       d.is_read_committed_snapshot_on, d.is_trustworthy_on, d.is_db_chaining_on, d.is_encrypted, d.page_verify_option_desc, d.collation_name
INTO   cr0117.DatabaseInfo FROM sys.databases d WHERE d.name IN (N'MilkTrack', N'ProducerPay', N'LotTrace', N'FrioDW', N'DBAdmin');

/* Logins. SIDs are kept so that database users still match after the restore. Password hashes are NOT stored (DBS-07 8.3). */
SELECT p.name, p.sid, p.type, p.is_disabled, p.default_database_name, p.default_language_name, l.is_policy_checked, l.is_expiration_checked
INTO   cr0117.Logins
FROM   sys.server_principals p LEFT JOIN sys.sql_logins l ON l.principal_id = p.principal_id
WHERE  p.type IN ('S','U','G') AND p.name NOT LIKE N'##%' AND p.name NOT LIKE N'NT %' AND p.sid <> 0x01
  AND  p.name NOT IN (N'FRD\svc_sql01', N'FRD\svc_sqlagt01');   -- service accounts of the old server are not carried over

SELECT r.name AS role_name, m.name AS member_name
INTO   cr0117.LoginRoles
FROM   sys.server_role_members rm JOIN sys.server_principals r ON r.principal_id = rm.role_principal_id
JOIN   sys.server_principals m ON m.principal_id = rm.member_principal_id
JOIN   cr0117.Logins c ON c.name = m.name COLLATE DATABASE_DEFAULT;

SELECT sp.state_desc, sp.permission_name, g.name AS grantee
INTO   cr0117.LoginPerms
FROM   sys.server_permissions sp JOIN sys.server_principals g ON g.principal_id = sp.grantee_principal_id
JOIN   cr0117.Logins c ON c.name = g.name COLLATE DATABASE_DEFAULT
WHERE  sp.class = 100;

SELECT name, enabled, email_address INTO cr0117.Operators FROM msdb.dbo.sysoperators;

/* Agent jobs, except the log shipping jobs (rebuilt) and the index job replaced in 2018 */
SELECT j.job_id, j.name, j.enabled, j.description, j.start_step_id, SUSER_SNAME(j.owner_sid) AS owner_name, c.name AS category_name,
       j.notify_level_email, o.name AS email_operator
INTO   cr0117.Jobs
FROM   msdb.dbo.sysjobs j JOIN msdb.dbo.syscategories c ON c.category_id = j.category_id
LEFT JOIN msdb.dbo.sysoperators o ON o.id = j.notify_email_operator_id
WHERE  j.name NOT LIKE N'LS%' AND j.name <> N'OLD - Reindex all';

SELECT s.job_id, s.step_id, s.step_name, s.subsystem, s.command, s.on_success_action, s.on_success_step_id, s.on_fail_action, s.on_fail_step_id,
       s.retry_attempts, s.retry_interval, s.database_name, s.database_user_name, s.output_file_name, s.flags, x.name AS proxy_name
INTO   cr0117.JobSteps
FROM   msdb.dbo.sysjobsteps s JOIN cr0117.Jobs j ON j.job_id = s.job_id LEFT JOIN msdb.dbo.sysproxies x ON x.proxy_id = s.proxy_id;

SELECT js.job_id, s.schedule_id, s.name, s.enabled, s.freq_type, s.freq_interval, s.freq_subday_type, s.freq_subday_interval,
       s.freq_relative_interval, s.freq_recurrence_factor, s.active_start_date, s.active_end_date, s.active_start_time, s.active_end_time
INTO   cr0117.JobSchedules
FROM   msdb.dbo.sysjobschedules js JOIN msdb.dbo.sysschedules s ON s.schedule_id = js.schedule_id JOIN cr0117.Jobs j ON j.job_id = js.job_id;

SELECT a.name, a.description, a.email_address, a.display_name, a.replyto_address, s.servername, s.port, s.username, s.use_default_credentials, s.enable_ssl
INTO   cr0117.MailAccount FROM msdb.dbo.sysmail_account a JOIN msdb.dbo.sysmail_server s ON s.account_id = a.account_id;
SELECT p.name AS profile_name, p.description, a.name AS account_name, pa.sequence_number
INTO   cr0117.MailProfile FROM msdb.dbo.sysmail_profile p JOIN msdb.dbo.sysmail_profileaccount pa ON pa.profile_id = p.profile_id
JOIN   msdb.dbo.sysmail_account a ON a.account_id = pa.account_id;

SELECT s.server_id, s.name, s.product, s.provider, s.data_source, s.catalog, s.is_rpc_out_enabled, s.is_data_access_enabled, s.is_collation_compatible
INTO   cr0117.LinkedServers FROM sys.servers s WHERE s.is_linked = 1 AND s.name IN (N'FRDHR', N'FRDEDI', N'FRDLAB');
SELECT s.name AS server_name, l.local_principal_id, p.name AS local_login, l.uses_self_credential, l.remote_name
INTO   cr0117.LinkedLogins
FROM   sys.linked_logins l JOIN sys.servers s ON s.server_id = l.server_id LEFT JOIN sys.server_principals p ON p.principal_id = l.local_principal_id
WHERE  s.is_linked = 1 AND s.name IN (N'FRDHR', N'FRDEDI', N'FRDLAB');

SELECT primary_database, backup_directory, backup_share, backup_retention_period
INTO   cr0117.LogShipping FROM msdb.dbo.log_shipping_primary_databases WHERE primary_database IN (N'MilkTrack', N'ProducerPay', N'LotTrace');
IF (SELECT COUNT(*) FROM cr0117.LogShipping) <> 3 THROW 51010, 'Expected three log shipping primaries. Check msdb.dbo.log_shipping_primary_databases.', 1;

/* SHA2-512 of the scale parser, for sys.sp_add_trusted_assembly on the new server */
SELECT a.name, a.clr_name, a.permission_set_desc, CAST(HASHBYTES(N'SHA2_512', f.content) AS varbinary(64)) AS hash_sha2_512
INTO   cr0117.TrustedAssembly
FROM   MilkTrack.sys.assemblies a JOIN MilkTrack.sys.assembly_files f ON f.assembly_id = a.assembly_id AND f.file_id = 1
WHERE  a.is_user_defined = 1;
GO
/* Code that will not work, or will work differently, on Standard Edition or on SQL Server 2022 */
CREATE TABLE cr0117.CodeFindings (DatabaseName sysname, ObjectName nvarchar(300), Finding nvarchar(200));
DECLARE @db sysname, @sql nvarchar(max);
DECLARE d CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM cr0117.DatabaseInfo;
OPEN d; FETCH NEXT FROM d INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'USE ' + QUOTENAME(@db) + N';
    INSERT DBAdmin.cr0117.CodeFindings
    SELECT DB_NAME(), QUOTENAME(OBJECT_SCHEMA_NAME(m.object_id)) + N''.'' + QUOTENAME(OBJECT_NAME(m.object_id)), v.f
    FROM   sys.sql_modules m
    CROSS APPLY (VALUES
        (CASE WHEN DB_NAME() = N''LotTrace'' AND m.definition LIKE N''%vwLotBalance%'' AND m.definition NOT LIKE N''%NOEXPAND%'' AND OBJECT_NAME(m.object_id) <> N''vwLotBalance''
              THEN N''Uses vwLotBalance without NOEXPAND: would read InventoryMovement on Standard Edition'' END),
        (CASE WHEN m.definition LIKE N''%ONLINE = ON%'' OR m.definition LIKE N''%ONLINE=ON%'' THEN N''Online index operation: Enterprise Edition only'' END),
        (CASE WHEN m.definition LIKE N''%SQLNCLI%'' THEN N''Names the Native Client provider, which SQL Server 2022 does not install'' END),
        (CASE WHEN m.definition LIKE N''%RESOURCE POOL%'' OR m.definition LIKE N''%WORKLOAD GROUP%'' THEN N''Resource Governor: Enterprise Edition only'' END)) v(f)
    WHERE v.f IS NOT NULL;';
    EXEC sys.sp_executesql @sql;
    FETCH NEXT FROM d INTO @db;
END;
CLOSE d; DEALLOCATE d;
SELECT * FROM cr0117.CodeFindings ORDER BY DatabaseName, ObjectName;   -- expect usp_GetLotBalance, usp_ReleaseLot, usp_HoldAging, usp_IndexMaint. Report any other to T. Brooks
SELECT name FROM cr0117.Logins WHERE type = 'S';                        -- expect edi_app, portal_ro, dw_reader
SELECT j.name, s.step_name, s.subsystem, s.proxy_name FROM cr0117.JobSteps s JOIN cr0117.Jobs j ON j.job_id = s.job_id WHERE s.subsystem <> N'TSQL' OR s.proxy_name IS NOT NULL;
GO
EXEC master.sys.xp_create_subdir N'$(Share)';
BACKUP DATABASE DBAdmin TO DISK = N'$(Share)\DBAdmin_capture.bak' WITH COPY_ONLY, INIT, FORMAT, CHECKSUM, COMPRESSION;
PRINT 'Capture complete.';
GO
