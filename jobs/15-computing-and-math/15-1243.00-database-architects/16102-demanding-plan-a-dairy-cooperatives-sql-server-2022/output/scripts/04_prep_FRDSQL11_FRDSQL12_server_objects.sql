/* ==============================================================================================
   04_prep_FRDSQL11_FRDSQL12_server_objects.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11 and then FRDSQL12  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        2 April 2026. Run again on 18 June after script 01 has been repeated
   Run by      F. Luna
   Allow       10 minutes for each server
   Purpose     Restores DBAdmin. Creates logins, mail, linked servers, the trusted assembly,
               maintenance procedures that suit Standard Edition, the Tier 1 register and all
               Agent jobs (disabled). Safe to run more than once. Run on FRDSQL11, then on
               FRDSQL12.
   Fill in     PwdEdiApp, PwdPortalRo, PwdDwReader. Nothing else.
   ============================================================================================== */
:on error exit
:setvar DrServer "FRDSQL12"
:setvar NewServer "FRDSQL11"
:setvar Share "\\frdbk01\sqlbackup\CR-2026-0117"
:setvar PwdLinkHr "NOT-USED"
:setvar PwdLinkEdi "NOT-USED"
:setvar PwdLinkLab "NOT-USED"
:setvar PwdEdiApp "<<vault SQL-0117, entry edi_app>>"
:setvar PwdPortalRo "<<vault SQL-0117, entry portal_ro>>"
:setvar PwdDwReader "<<vault SQL-0117, entry dw_reader>>"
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
IF N'$(PwdEdiApp)' LIKE N'<<%' OR N'$(PwdPortalRo)' LIKE N'<<%' OR N'$(PwdDwReader)' LIKE N'<<%'
BEGIN RAISERROR('Fill in the password lines at the top from the vault first. Nothing was changed.', 16, 1); SET NOEXEC ON; END;
GO

/* 1. DBAdmin, with what script 01 recorded */
USE master;
IF DB_ID(N'DBAdmin') IS NOT NULL ALTER DATABASE DBAdmin SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
RESTORE DATABASE DBAdmin FROM DISK = N'$(Share)\DBAdmin_capture.bak'
WITH MOVE N'DBAdmin' TO N'E:\SQLData\DBAdmin.mdf', MOVE N'DBAdmin_log' TO N'L:\SQLLog\DBAdmin_log.ldf', REPLACE, RECOVERY, CHECKSUM;
ALTER DATABASE DBAdmin SET MULTI_USER;
ALTER AUTHORIZATION ON DATABASE::DBAdmin TO sa;
ALTER DATABASE DBAdmin SET TRUSTWORTHY OFF;
DBCC CHECKDB (N'DBAdmin') WITH PHYSICAL_ONLY, NO_INFOMSGS;
GO
/* 2. Logins with their old SIDs */
USE master;
DECLARE @n sysname, @sid varbinary(85), @t char(1), @dis bit, @ddb sysname, @lang sysname, @pol bit, @exp bit, @pwd nvarchar(256), @sql nvarchar(max), @m nvarchar(400);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
    SELECT name, sid, type, is_disabled, default_database_name, default_language_name, is_policy_checked, is_expiration_checked FROM DBAdmin.cr0117.Logins ORDER BY type, name;
OPEN c; FETCH NEXT FROM c INTO @n, @sid, @t, @dis, @ddb, @lang, @pol, @exp;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = NULL;
    IF EXISTS (SELECT 1 FROM sys.server_principals WHERE name = @n)
    BEGIN
        IF (SELECT sid FROM sys.server_principals WHERE name = @n) <> @sid
        BEGIN SET @m = N'Login exists with another SID: ' + @n + N'. Drop it and run again.'; THROW 51030, @m, 1; END;
    END
    ELSE IF @t IN ('U','G')
        SET @sql = N'CREATE LOGIN ' + QUOTENAME(@n) + N' FROM WINDOWS WITH DEFAULT_DATABASE = [master];';
    ELSE
    BEGIN
        SET @pwd = CASE @n WHEN N'edi_app' THEN N'$(PwdEdiApp)' WHEN N'portal_ro' THEN N'$(PwdPortalRo)' WHEN N'dw_reader' THEN N'$(PwdDwReader)' END;
        IF @pwd IS NULL
        BEGIN SET @m = N'SQL login not in the 6 March inventory: ' + @n + N'. Add a password line for it, or have T. Brooks confirm that it is not needed.'; THROW 51031, @m, 1; END;
        SET @sql = N'CREATE LOGIN ' + QUOTENAME(@n) + N' WITH PASSWORD = N''' + REPLACE(@pwd, N'''', N'''''') + N''', SID = ' + CONVERT(nvarchar(200), @sid, 1)
                 + N', DEFAULT_DATABASE = [master], CHECK_POLICY = ' + IIF(@pol = 1, N'ON', N'OFF') + N', CHECK_EXPIRATION = ' + IIF(@exp = 1, N'ON', N'OFF') + N';';
    END;
    IF @sql IS NOT NULL EXEC sys.sp_executesql @sql;
    IF @dis = 1 BEGIN SET @sql = N'ALTER LOGIN ' + QUOTENAME(@n) + N' DISABLE;'; EXEC sys.sp_executesql @sql; END;
    FETCH NEXT FROM c INTO @n, @sid, @t, @dis, @ddb, @lang, @pol, @exp;
END;
CLOSE c; DEALLOCATE c;
/* The default database is set by script 20, when the business databases are online. */
ALTER LOGIN sa DISABLE;
GO
DECLARE @sql nvarchar(max) = N'';
SELECT @sql += N'IF IS_SRVROLEMEMBER(N''' + role_name + N''', N''' + member_name + N''') = 0 ALTER SERVER ROLE ' + QUOTENAME(role_name) + N' ADD MEMBER ' + QUOTENAME(member_name) + N';' + NCHAR(10)
FROM DBAdmin.cr0117.LoginRoles WHERE role_name <> N'public';
SELECT @sql += CASE state_desc WHEN N'DENY' THEN N'DENY ' ELSE N'GRANT ' END + permission_name COLLATE DATABASE_DEFAULT + N' TO ' + QUOTENAME(grantee)
       + CASE state_desc WHEN N'GRANT_WITH_GRANT_OPTION' THEN N' WITH GRANT OPTION' ELSE N'' END + N';' + NCHAR(10)
FROM DBAdmin.cr0117.LoginPerms WHERE permission_name <> N'CONNECT SQL';
EXEC sys.sp_executesql @sql;
GO
/* 3. Mail and operators */
EXEC msdb.dbo.sp_set_sqlagent_properties @email_save_in_sent_folder = 1, @databasemail_profile = N'FRD-Notify', @use_databasemail = 1;
DECLARE @a sysname, @d nvarchar(256), @e nvarchar(128), @dn nvarchar(128), @r nvarchar(128), @s sysname, @p int, @cred bit, @ssl bit, @seq int, @prof sysname;
DECLARE a CURSOR LOCAL FAST_FORWARD FOR SELECT name, description, email_address, display_name, replyto_address, servername, port, use_default_credentials, enable_ssl FROM DBAdmin.cr0117.MailAccount;
OPEN a; FETCH NEXT FROM a INTO @a, @d, @e, @dn, @r, @s, @p, @cred, @ssl;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysmail_account WHERE name = @a)
        EXEC msdb.dbo.sysmail_add_account_sp @account_name = @a, @description = @d, @email_address = @e, @display_name = @dn, @replyto_address = @r,
             @mailserver_name = @s, @port = @p, @use_default_credentials = @cred, @enable_ssl = @ssl;
    FETCH NEXT FROM a INTO @a, @d, @e, @dn, @r, @s, @p, @cred, @ssl;
END;
CLOSE a; DEALLOCATE a;
DECLARE p CURSOR LOCAL FAST_FORWARD FOR SELECT profile_name, description, account_name, sequence_number FROM DBAdmin.cr0117.MailProfile ORDER BY profile_name, sequence_number;
OPEN p; FETCH NEXT FROM p INTO @prof, @d, @a, @seq;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysmail_profile WHERE name = @prof)
    BEGIN
        EXEC msdb.dbo.sysmail_add_profile_sp @profile_name = @prof, @description = @d;
        EXEC msdb.dbo.sysmail_add_principalprofile_sp @profile_name = @prof, @principal_name = N'public', @is_default = 0;
    END;
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysmail_profileaccount pa JOIN msdb.dbo.sysmail_profile pr ON pr.profile_id = pa.profile_id JOIN msdb.dbo.sysmail_account ac ON ac.account_id = pa.account_id
                   WHERE pr.name = @prof AND ac.name = @a)
        EXEC msdb.dbo.sysmail_add_profileaccount_sp @profile_name = @prof, @account_name = @a, @sequence_number = @seq;
    FETCH NEXT FROM p INTO @prof, @d, @a, @seq;
END;
CLOSE p; DEALLOCATE p;
IF EXISTS (SELECT 1 FROM DBAdmin.cr0117.MailAccount WHERE username IS NOT NULL) PRINT 'NOTE: a mail account signs in with a password. Set it in Database Mail from the vault.';
DECLARE @op sysname, @em nvarchar(100), @en tinyint;
DECLARE o CURSOR LOCAL FAST_FORWARD FOR SELECT name, email_address, enabled FROM DBAdmin.cr0117.Operators;
OPEN o; FETCH NEXT FROM o INTO @op, @em, @en;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.sysoperators WHERE name = @op) EXEC msdb.dbo.sp_add_operator @name = @op, @enabled = @en, @email_address = @em;
    FETCH NEXT FROM o INTO @op, @em, @en;
END;
CLOSE o; DEALLOCATE o;
GO
/* 4. Linked servers. SQLNCLI11 does not come with SQL Server 2022, so FRDHR and FRDEDI use MSOLEDBSQL. FRDLAB needs the 64-bit FossLab DSN on this server first. */
DECLARE @s sysname, @sql nvarchar(max);
DECLARE l CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM sys.servers WHERE is_linked = 1 AND name IN (N'FRDHR', N'FRDEDI', N'FRDLAB');
OPEN l; FETCH NEXT FROM l INTO @s;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC sys.sp_dropserver @server = @s, @droplogins = 'droplogins'; FETCH NEXT FROM l INTO @s; END;
CLOSE l; DEALLOCATE l;
EXEC master.dbo.sp_MSset_oledb_prop N'MSOLEDBSQL', N'AllowInProcess', 1;
EXEC sys.sp_addlinkedserver @server = N'FRDHR',  @srvproduct = N'', @provider = N'MSOLEDBSQL', @datasrc = N'frdhr01.friodrawdairy.coop',  @catalog = N'BadgeAdmin';
EXEC sys.sp_addlinkedserver @server = N'FRDEDI', @srvproduct = N'', @provider = N'MSOLEDBSQL', @datasrc = N'frdedi02.friodrawdairy.coop', @catalog = N'EdiOut';
EXEC sys.sp_addlinkedserver @server = N'FRDLAB', @srvproduct = N'', @provider = N'MSDASQL',    @datasrc = N'FossLab';
DECLARE @opt nvarchar(5), @data nvarchar(5), @coll nvarchar(5);
DECLARE v CURSOR LOCAL FAST_FORWARD FOR SELECT name, IIF(is_rpc_out_enabled = 1, N'true', N'false'), IIF(is_data_access_enabled = 1, N'true', N'false'), IIF(is_collation_compatible = 1, N'true', N'false') FROM DBAdmin.cr0117.LinkedServers;
OPEN v; FETCH NEXT FROM v INTO @s, @opt, @data, @coll;
WHILE @@FETCH_STATUS = 0
BEGIN
    EXEC sys.sp_serveroption @server = @s, @optname = 'rpc out', @optvalue = @opt;
    EXEC sys.sp_serveroption @server = @s, @optname = 'data access', @optvalue = @data;
    EXEC sys.sp_serveroption @server = @s, @optname = 'collation compatible', @optvalue = @coll;
    FETCH NEXT FROM v INTO @s, @opt, @data, @coll;
END;
CLOSE v; DEALLOCATE v;
/* the same login mappings as today */
DECLARE @loc sysname, @self bit, @rem sysname, @rp nvarchar(256), @all int, @selftxt varchar(8), @m nvarchar(400);
DECLARE g CURSOR LOCAL FAST_FORWARD FOR SELECT server_name, local_login, uses_self_credential, remote_name, local_principal_id FROM DBAdmin.cr0117.LinkedLogins;
OPEN g; FETCH NEXT FROM g INTO @s, @loc, @self, @rem, @all;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF @all = 0 SET @loc = NULL;
    SET @rp = CASE @s WHEN N'FRDHR' THEN N'$(PwdLinkHr)' WHEN N'FRDEDI' THEN N'$(PwdLinkEdi)' ELSE N'$(PwdLinkLab)' END;
    IF @self = 0 AND @rem IS NOT NULL AND @rp = N'NOT-USED'
    BEGIN SET @m = N'Linked server ' + @s + N' signs in as ' + @rem + N'. Put its password from the vault in the line at the top.'; THROW 51032, @m, 1; END;
    SET @selftxt = IIF(@self = 1, 'true', 'false');
    IF @self = 1 OR @rem IS NULL EXEC sys.sp_addlinkedsrvlogin @rmtsrvname = @s, @useself = @selftxt, @locallogin = @loc;
    ELSE EXEC sys.sp_addlinkedsrvlogin @rmtsrvname = @s, @useself = 'false', @locallogin = @loc, @rmtuser = @rem, @rmtpassword = @rp;
    FETCH NEXT FROM g INTO @s, @loc, @self, @rem, @all;
END;
CLOSE g; DEALLOCATE g;
BEGIN TRY EXEC sys.sp_testlinkedserver N'FRDHR';  PRINT 'FRDHR  answers';  END TRY BEGIN CATCH PRINT 'FRDHR  FAILS: '  + ERROR_MESSAGE(); END CATCH;
BEGIN TRY EXEC sys.sp_testlinkedserver N'FRDEDI'; PRINT 'FRDEDI answers';  END TRY BEGIN CATCH PRINT 'FRDEDI FAILS: ' + ERROR_MESSAGE(); END CATCH;
BEGIN TRY EXEC sys.sp_testlinkedserver N'FRDLAB'; PRINT 'FRDLAB answers';  END TRY BEGIN CATCH PRINT 'FRDLAB FAILS: ' + ERROR_MESSAGE(); END CATCH;
GO
/* 5. The scale parser. It is unsigned and clr strict security is on, so it is trusted by its hash. TRUSTWORTHY is not used (DBS-07 8.2). */
DECLARE @h varbinary(64), @d nvarchar(4000);
DECLARE t CURSOR LOCAL FAST_FORWARD FOR SELECT hash_sha2_512, clr_name FROM DBAdmin.cr0117.TrustedAssembly;
OPEN t; FETCH NEXT FROM t INTO @h, @d;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF NOT EXISTS (SELECT 1 FROM sys.trusted_assemblies WHERE [hash] = @h) EXEC sys.sp_add_trusted_assembly @hash = @h, @description = @d;
    FETCH NEXT FROM t INTO @h, @d;
END;
CLOSE t; DEALLOCATE t;
SELECT description, create_date FROM sys.trusted_assemblies;
GO
/* 6. Index maintenance for Standard Edition. Online rebuild is an Enterprise feature: the old procedure would stop at its first rebuild. */
USE DBAdmin;
GO
CREATE OR ALTER PROCEDURE dbo.usp_IndexMaint
    @DatabaseName sysname,
    @MaxMinutes   int = 180,
    @AllowOffline bit = 0
AS
/* CR-2026-0117. On Standard Edition the default is REORGANIZE, which does not lock users out, followed by a statistics update.
   @AllowOffline = 1 rebuilds OFFLINE and blocks the table: use it only in an agreed outage. */
SET NOCOUNT ON;
DECLARE @sql nvarchar(max), @start datetime2(0) = SYSDATETIME(), @s sysname, @t sysname, @i sysname,
        @frag float, @rebuild tinyint, @reorg tinyint, @dop tinyint, @log int,
        @ent bit = IIF(CAST(SERVERPROPERTY('EngineEdition') AS int) = 3, 1, 0), @tbl nvarchar(600), @stats nvarchar(max);
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
    SELECT SchemaName, TableName, IndexName, RebuildPct, ReorgPct, MaxDop
    FROM   dbo.MaintIndexList WHERE DatabaseName = @DatabaseName AND IsActive = 1;
OPEN c;
FETCH NEXT FROM c INTO @s, @t, @i, @rebuild, @reorg, @dop;
WHILE @@FETCH_STATUS = 0 AND DATEDIFF(MINUTE, @start, SYSDATETIME()) < @MaxMinutes
BEGIN
    EXEC dbo.usp_GetFragmentation @DatabaseName, @s, @t, @i, @frag OUTPUT;
    SELECT @sql = NULL, @stats = NULL, @tbl = QUOTENAME(@DatabaseName) + N'.' + QUOTENAME(@s) + N'.' + QUOTENAME(@t);
    IF @frag >= @rebuild AND @ent = 1
        SET @sql = N'ALTER INDEX ' + QUOTENAME(@i) + N' ON ' + @tbl
                 + N' REBUILD WITH (ONLINE = ON (WAIT_AT_LOW_PRIORITY (MAX_DURATION = 1 MINUTES, ABORT_AFTER_WAIT = SELF)),'
                 + N' SORT_IN_TEMPDB = ON, DATA_COMPRESSION = PAGE, MAXDOP = ' + CAST(@dop AS nvarchar(3)) + N');';
    ELSE IF @frag >= @rebuild AND @AllowOffline = 1
        SET @sql = N'ALTER INDEX ' + QUOTENAME(@i) + N' ON ' + @tbl + N' REBUILD WITH (SORT_IN_TEMPDB = ON, DATA_COMPRESSION = PAGE);';
    ELSE IF @frag >= @reorg
        SELECT @sql = N'ALTER INDEX ' + QUOTENAME(@i) + N' ON ' + @tbl + N' REORGANIZE;',
               @stats = N'UPDATE STATISTICS ' + @tbl + N' ' + QUOTENAME(@i) + N';';
    IF @sql IS NOT NULL
    BEGIN
        INSERT dbo.MaintLog (DatabaseName, IndexName, Frag, Command, StartTime) VALUES (@DatabaseName, @i, @frag, @sql, SYSDATETIME());
        SET @log = SCOPE_IDENTITY();
        BEGIN TRY
            EXEC sys.sp_executesql @sql;
            IF @stats IS NOT NULL EXEC sys.sp_executesql @stats;
            UPDATE dbo.MaintLog SET EndTime = SYSDATETIME() WHERE LogId = @log;
        END TRY
        BEGIN CATCH
            PRINT CONCAT(N'Index ', @i, N' not maintained: ', ERROR_MESSAGE());     -- EndTime stays NULL. Go on to the next index
        END CATCH;
    END;
    FETCH NEXT FROM c INTO @s, @t, @i, @rebuild, @reorg, @dop;
END;
CLOSE c; DEALLOCATE c;
GO
/* 7. Tier 1 statement register with the production baseline of 9 to 15 February (DBS-07 7.1) */
DROP TABLE IF EXISTS cr0117.Tier1Register;
CREATE TABLE cr0117.Tier1Register
( DatabaseName sysname NOT NULL, ObjectName nvarchar(200) NOT NULL, StatementNo int NOT NULL, QueryHash binary(8) NOT NULL,
  BaselineMs decimal(18,3) NOT NULL, TextPattern nvarchar(200) NULL,   -- used when the statement was edited and its hash has changed
  CONSTRAINT PK_Tier1Register PRIMARY KEY (DatabaseName, ObjectName, StatementNo) );
INSERT cr0117.Tier1Register VALUES
    (N'MilkTrack', N'dbo.usp_InsertScaleTicket', 1, 0x1003C6EEDF4531A8, 38.4, NULL),
    (N'MilkTrack', N'dbo.usp_AssignSilo', 2, 0x89DF8C6E8AEF6488, 212.6, NULL),
    (N'MilkTrack', N'dbo.usp_TankerQueue', 1, 0x9D2A5709F2F38425, 64.2, NULL),
    (N'MilkTrack', N'dbo.usp_GetOpenTickets', 1, 0x22FE4C8084F04DE2, 48.9, NULL),
    (N'MilkTrack', N'dbo.usp_RecordAntibioticTest', 1, 0x47A3FF339FBE956D, 22.7, NULL),
    (N'MilkTrack', N'dbo.usp_SiloLevels', 1, 0x7CD517D5C2F999F5, 91.3, NULL),
    (N'LotTrace', N'dbo.usp_GetLotBalance', 1, 0x08B38AD075254D6D, 3.8, N'%FROM%vwLotBalance%'),
    (N'LotTrace', N'dbo.usp_ReleaseLot', 2, 0x19AC3EEDF3E66DB9, 5.1, N'%SUM(b.Cases)%vwLotBalance%'),
    (N'LotTrace', N'dbo.usp_PrintCaseLabel', 1, 0xF95504E8F36FFF89, 71.5, NULL),
    (N'LotTrace', N'dbo.usp_RecordMakeStep', 1, 0x3FBED2576E89B5A4, 12.9, NULL),
    (N'LotTrace', N'dbo.usp_TraceForward', 3, 0x7D78700E29C7168F, 48210.0, NULL),
    (N'LotTrace', N'dbo.usp_TraceBack', 3, 0xF9DCE9047EFF3BC2, 36540.0, N'%WHERE%l.LotCode = @LotCode%'),
    (N'ProducerPay', N'dbo.usp_BuildSettlement', 2, 0xF885F068D938A864, 2296000.0, N'%INSERT%SettlementLine%'),
    (N'ProducerPay', N'dbo.usp_ReconcileTickets', 1, 0x5BE2C054F1A16220, 268400.0, N'%NOT EXISTS%ScaleTicket%'),
    (N'ProducerPay', N'dbo.usp_ApplyDeductions', 1, 0xE39FEE887181A2AE, 139400.0, NULL);
GO
CREATE OR ALTER PROCEDURE cr0117.usp_CheckRegister @Since datetime2(0), @FailPct decimal(6,2) = 15
AS
/* Average duration of each registered statement since @Since against its baseline. Needs Query Store. */
SET NOCOUNT ON;
CREATE TABLE #r (DatabaseName sysname, ObjectName nvarchar(200), StatementNo int, Executions bigint, AvgMs decimal(18,3));
DECLARE @db sysname, @sql nvarchar(max);
DECLARE d CURSOR LOCAL FAST_FORWARD FOR SELECT DISTINCT DatabaseName FROM cr0117.Tier1Register WHERE DB_ID(DatabaseName) IS NOT NULL;
OPEN d; FETCH NEXT FROM d INTO @db;
WHILE @@FETCH_STATUS = 0
BEGIN
    SET @sql = N'USE ' + QUOTENAME(@db) + N';
    SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
    EXEC sys.sp_query_store_flush_db;
    INSERT #r
    SELECT t.DatabaseName, t.ObjectName, t.StatementNo, SUM(rs.count_executions), SUM(rs.avg_duration * rs.count_executions) / NULLIF(SUM(rs.count_executions), 0) / 1000.0
    FROM   DBAdmin.cr0117.Tier1Register t
    JOIN   sys.query_store_query q ON q.object_id = OBJECT_ID(t.ObjectName)
    JOIN   sys.query_store_query_text x ON x.query_text_id = q.query_text_id
    JOIN   sys.query_store_plan p ON p.query_id = q.query_id
    JOIN   sys.query_store_runtime_stats rs ON rs.plan_id = p.plan_id
    JOIN   sys.query_store_runtime_stats_interval i ON i.runtime_stats_interval_id = rs.runtime_stats_interval_id
    WHERE  t.DatabaseName = DB_NAME() AND i.start_time >= (@since AT TIME ZONE ''Central Standard Time'')
      AND  (q.query_hash = t.QueryHash OR x.query_sql_text LIKE t.TextPattern)
    GROUP  BY t.DatabaseName, t.ObjectName, t.StatementNo;';
    EXEC sys.sp_executesql @sql, N'@since datetime2(0)', @Since;
    FETCH NEXT FROM d INTO @db;
END;
CLOSE d; DEALLOCATE d;
SELECT t.DatabaseName, t.ObjectName, t.StatementNo, t.BaselineMs, r.AvgMs, r.Executions,
       CAST((r.AvgMs / t.BaselineMs - 1) * 100 AS decimal(9,1)) AS ChangePct,
       CASE WHEN r.AvgMs IS NULL THEN 'not run yet' WHEN r.AvgMs > t.BaselineMs * (1 + @FailPct / 100) THEN 'OVER LIMIT' ELSE 'within limit' END AS Result
FROM   cr0117.Tier1Register t LEFT JOIN #r r ON r.DatabaseName = t.DatabaseName AND r.ObjectName = t.ObjectName AND r.StatementNo = t.StatementNo
ORDER  BY CASE WHEN r.AvgMs > t.BaselineMs * (1 + @FailPct / 100) THEN 0 ELSE 1 END, t.DatabaseName, t.ObjectName;
GO
/* 8. Agent jobs, all disabled. Script 22 enables them at release, as they were on FRDSQL01. */
USE msdb;
DECLARE @jid uniqueidentifier, @nid uniqueidentifier, @n sysname, @desc nvarchar(512), @ss int, @own sysname, @cat sysname, @nl int, @eop sysname, @shift int, @old sysname, @m nvarchar(400);
DECLARE x CURSOR LOCAL FAST_FORWARD FOR SELECT name FROM msdb.dbo.sysjobs WHERE name IN (SELECT name FROM DBAdmin.cr0117.Jobs);
OPEN x; FETCH NEXT FROM x INTO @old;
WHILE @@FETCH_STATUS = 0 BEGIN EXEC msdb.dbo.sp_delete_job @job_name = @old, @delete_unused_schedule = 1; FETCH NEXT FROM x INTO @old; END;
CLOSE x; DEALLOCATE x;
DECLARE j CURSOR LOCAL FAST_FORWARD FOR SELECT job_id, name, description, start_step_id, owner_name, category_name, notify_level_email, email_operator FROM DBAdmin.cr0117.Jobs ORDER BY name;
OPEN j; FETCH NEXT FROM j INTO @jid, @n, @desc, @ss, @own, @cat, @nl, @eop;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF @own IS NULL OR NOT EXISTS (SELECT 1 FROM sys.server_principals WHERE name = @own)
    BEGIN SET @m = N'Job owner has no login on this server: ' + @n; THROW 51033, @m, 1; END;
    IF NOT EXISTS (SELECT 1 FROM msdb.dbo.syscategories WHERE name = @cat AND category_class = 1) EXEC msdb.dbo.sp_add_category @class = N'JOB', @type = N'LOCAL', @name = @cat;
    SET @nid = NULL;
    IF @eop IS NULL SET @nl = 0;
    EXEC msdb.dbo.sp_add_job @job_name = @n, @enabled = 0, @description = @desc, @category_name = @cat, @owner_login_name = @own,
         @notify_level_email = @nl, @notify_email_operator_name = @eop, @job_id = @nid OUTPUT;
    /* The nightly load gets a first step that writes the dispatch plan before the long steps begin */
    SET @shift = IIF(@n = N'DW - Nightly load', 1, 0);
    IF @shift = 1
        EXEC msdb.dbo.sp_add_jobstep @job_id = @nid, @step_id = 1, @step_name = N'Dispatch plan first', @subsystem = N'TSQL', @database_name = N'FrioDW',
             @command = N'DECLARE @d date = CAST(DATEADD(DAY, -1, GETDATE()) AS date); EXEC etl.usp_DispatchPlanFirst @LoadDate = @d;',
             @on_success_action = 3, @on_fail_action = 3, @retry_attempts = 1, @retry_interval = 2;
    DECLARE @id int, @sn sysname, @sub nvarchar(40), @cmd nvarchar(max), @sa tinyint, @sid int, @fa tinyint, @fid int, @ra int, @ri int, @db sysname, @du sysname, @out nvarchar(200), @fl int, @px sysname;
    DECLARE k CURSOR LOCAL FAST_FORWARD FOR
        SELECT step_id, step_name, subsystem, command, on_success_action, on_success_step_id, on_fail_action, on_fail_step_id, retry_attempts, retry_interval, database_name, database_user_name, output_file_name, flags, proxy_name
        FROM DBAdmin.cr0117.JobSteps WHERE job_id = @jid ORDER BY step_id;
    OPEN k; FETCH NEXT FROM k INTO @id, @sn, @sub, @cmd, @sa, @sid, @fa, @fid, @ra, @ri, @db, @du, @out, @fl, @px;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        SET @id += @shift;
        IF @sid > 0 SET @sid += @shift;
        IF @fid > 0 SET @fid += @shift;
        SET @cmd = REPLACE(@cmd, N'\sqlbackup\FRDSQL01', N'\sqlbackup\' + CAST(SERVERPROPERTY('MachineName') AS sysname));
        IF @out LIKE N'_:\%' BEGIN PRINT N'Output file dropped from job step: ' + @n + N' / ' + @sn + N' (' + @out + N')'; SELECT @out = NULL, @fl = @fl & ~2; END;
        IF @px IS NOT NULL AND NOT EXISTS (SELECT 1 FROM msdb.dbo.sysproxies WHERE name = @px)
        BEGIN SET @m = N'Create proxy ' + @px + N' from the vault entry first. Needed by job ' + @n; THROW 51034, @m, 1; END;
        IF @cmd LIKE N'%FRDSQL01%' PRINT N'CHECK: job ' + @n + N', step ' + @sn + N' still names FRDSQL01.';
        EXEC msdb.dbo.sp_add_jobstep @job_id = @nid, @step_id = @id, @step_name = @sn, @subsystem = @sub, @command = @cmd, @on_success_action = @sa, @on_success_step_id = @sid,
             @on_fail_action = @fa, @on_fail_step_id = @fid, @retry_attempts = @ra, @retry_interval = @ri, @database_name = @db, @database_user_name = @du,
             @output_file_name = @out, @flags = @fl, @proxy_name = @px;
        FETCH NEXT FROM k INTO @id, @sn, @sub, @cmd, @sa, @sid, @fa, @fid, @ra, @ri, @db, @du, @out, @fl, @px;
    END;
    CLOSE k; DEALLOCATE k;
    IF @shift = 0 EXEC msdb.dbo.sp_update_job @job_id = @nid, @start_step_id = @ss;
    DECLARE @sch sysname, @en int, @ft int, @fi int, @fst int, @fsi int, @fri int, @frf int, @asd int, @aed int, @ast int, @aet int;
    DECLARE h CURSOR LOCAL FAST_FORWARD FOR
        SELECT name, enabled, freq_type, freq_interval, freq_subday_type, freq_subday_interval, freq_relative_interval, freq_recurrence_factor, active_start_date, active_end_date, active_start_time, active_end_time
        FROM DBAdmin.cr0117.JobSchedules WHERE job_id = @jid;
    OPEN h; FETCH NEXT FROM h INTO @sch, @en, @ft, @fi, @fst, @fsi, @fri, @frf, @asd, @aed, @ast, @aet;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        EXEC msdb.dbo.sp_add_jobschedule @job_id = @nid, @name = @sch, @enabled = @en, @freq_type = @ft, @freq_interval = @fi, @freq_subday_type = @fst, @freq_subday_interval = @fsi,
             @freq_relative_interval = @fri, @freq_recurrence_factor = @frf, @active_start_date = @asd, @active_end_date = @aed, @active_start_time = @ast, @active_end_time = @aet;
        FETCH NEXT FROM h INTO @sch, @en, @ft, @fi, @fst, @fsi, @fri, @frf, @asd, @aed, @ast, @aet;
    END;
    CLOSE h; DEALLOCATE h;
    EXEC msdb.dbo.sp_add_jobserver @job_id = @nid, @server_name = N'(local)';
    FETCH NEXT FROM j INTO @jid, @n, @desc, @ss, @own, @cat, @nl, @eop;
END;
CLOSE j; DEALLOCATE j;
SELECT j.name, SUSER_SNAME(j.owner_sid) AS owner, j.enabled, (SELECT COUNT(*) FROM msdb.dbo.sysjobsteps s WHERE s.job_id = j.job_id) AS steps FROM msdb.dbo.sysjobs j ORDER BY j.name;
PRINT 'Server objects complete. Every job must show enabled = 0.';
GO
