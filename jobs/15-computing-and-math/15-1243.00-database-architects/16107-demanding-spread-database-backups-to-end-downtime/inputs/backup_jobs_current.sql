/* backup_jobs_current.sql
   Scripted from RKF-SQL01 and RKF-SQL02 2026-10-12. hgriffin
   Procedure lives in DBAdmin on each server (DBAdmin is local, 1 GB, SIMPLE, not in an AG).
   BEL-SQL03 has the DBAdmin database but no backup jobs.
*/
USE DBAdmin;
GO
CREATE OR ALTER PROCEDURE dbo.usp_BackupDb
    @DatabaseName sysname,
    @BackupType   char(4),            -- FULL, DIFF, LOG
    @Stripes      tinyint = 1,
    @Root         nvarchar(200) = N'\\rkf-repo1\sqlbak'
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @role tinyint, @stamp varchar(13), @ext varchar(4), @sql nvarchar(max), @files nvarchar(max) = N'', @i tinyint = 1;

    -- only run where the database is primary (NULL = not in an AG)
    SELECT @role = rs.role
    FROM sys.databases d
    LEFT JOIN sys.dm_hadr_availability_replica_states rs ON rs.replica_id = d.replica_id AND rs.is_local = 1
    WHERE d.name = @DatabaseName;
    IF @role = 2
    BEGIN
        PRINT @DatabaseName + N' is secondary here, skipping';
        RETURN 0;
    END;

    SET @stamp = CONVERT(char(8), GETDATE(), 112) + '_' + REPLACE(CONVERT(char(5), GETDATE(), 108), ':', '');
    SET @ext = CASE WHEN @BackupType = 'LOG' THEN '.trn' ELSE '.bak' END;
    WHILE @i <= @Stripes
    BEGIN
        SET @files += CASE WHEN @i > 1 THEN N', ' ELSE N'' END
            + N'DISK = N''' + @Root + N'\' + @DatabaseName + N'\' + RTRIM(@BackupType) + N'_' + @stamp
            + CASE WHEN @Stripes > 1 THEN N'_' + CAST(@i AS nvarchar(3)) ELSE N'' END + @ext + N'''';
        SET @i += 1;
    END;
    SET @sql = CASE WHEN @BackupType = 'LOG' THEN N'BACKUP LOG ' ELSE N'BACKUP DATABASE ' END
        + QUOTENAME(@DatabaseName) + N' TO ' + @files
        + N' WITH COMPRESSION, CHECKSUM, INIT, FORMAT'
        + CASE WHEN @BackupType = 'DIFF' THEN N', DIFFERENTIAL' ELSE N'' END + N';';
    EXEC sys.sp_executesql @sql;
END;
GO

/* ---------- Agent job steps, RKF-SQL01 ---------- */
-- BKP-FULL-SIGNAL   Sun 01:00
EXEC DBAdmin.dbo.usp_BackupDb N'SignalCore',      'FULL', 8;
EXEC DBAdmin.dbo.usp_BackupDb N'AccountMaster',   'FULL', 8;
EXEC DBAdmin.dbo.usp_BackupDb N'ReceiverGateway', 'FULL', 8;
EXEC DBAdmin.dbo.usp_BackupDb N'VoiceLog',        'FULL', 8;
EXEC DBAdmin.dbo.usp_BackupDb N'MapCache',        'FULL', 8;
-- BKP-FULL-SIGNALHIST   Sat 01:00
EXEC DBAdmin.dbo.usp_BackupDb N'SignalHistory',   'FULL', 8;
-- BKP-DIFF   01:00 on the nights each database has no full, 4 stripes
EXEC DBAdmin.dbo.usp_BackupDb N'SignalCore',      'DIFF', 4;
EXEC DBAdmin.dbo.usp_BackupDb N'AccountMaster',   'DIFF', 4;
EXEC DBAdmin.dbo.usp_BackupDb N'ReceiverGateway', 'DIFF', 4;
EXEC DBAdmin.dbo.usp_BackupDb N'VoiceLog',        'DIFF', 4;
EXEC DBAdmin.dbo.usp_BackupDb N'SignalHistory',   'DIFF', 4;
-- BKP-LOG-S   every 15 min: SignalCore, AccountMaster, ReceiverGateway
-- BKP-LOG-C   every 60 min: VoiceLog, SignalHistory
EXEC DBAdmin.dbo.usp_BackupDb N'SignalCore',      'LOG';   -- and so on, one step per database
-- BKP-SYSTEM  daily 00:30
BACKUP DATABASE master TO DISK = N'\\rkf-repo1\sqlbak\_system\RKF-SQL01_master.bak' WITH COMPRESSION, CHECKSUM, INIT, FORMAT;
BACKUP DATABASE msdb   TO DISK = N'\\rkf-repo1\sqlbak\_system\RKF-SQL01_msdb.bak'   WITH COMPRESSION, CHECKSUM, INIT, FORMAT;

/* ---------- Agent job steps, RKF-SQL02 ---------- */
-- BKP-FULL-BIZ   Sun 01:00, 8 stripes: DealerPortal, BillingGP, Workforce, DocVault, DealerReports
EXEC DBAdmin.dbo.usp_BackupDb N'DealerPortal',    'FULL', 8;   -- and so on
-- BKP-DIFF   Mon-Sat 01:00, 4 stripes: same five
EXEC DBAdmin.dbo.usp_BackupDb N'DealerPortal',    'DIFF', 4;   -- and so on
-- BKP-LOG-B   every 30 min: DealerPortal, BillingGP, Workforce
-- BKP-LOG-CD  every 60 min: DocVault, DealerReports
EXEC DBAdmin.dbo.usp_BackupDb N'DealerPortal',    'LOG';   -- and so on

/* ---------- Availability group settings ---------- */
SELECT ag.name, ag.automated_backup_preference_desc, ar.replica_server_name, ar.availability_mode_desc,
       ar.failover_mode_desc, ar.backup_priority, ar.session_timeout, ar.secondary_role_allow_connections_desc
FROM sys.availability_groups ag JOIN sys.availability_replicas ar ON ar.group_id = ag.group_id;
/*
AG_SIGNAL  PRIMARY  RKF-SQL01  SYNCHRONOUS_COMMIT   AUTOMATIC  50  10  NO
AG_SIGNAL  PRIMARY  RKF-SQL02  SYNCHRONOUS_COMMIT   AUTOMATIC  50  10  NO
AG_SIGNAL  PRIMARY  BEL-SQL03  ASYNCHRONOUS_COMMIT  MANUAL     50  10  ALL
AG_BIZ     PRIMARY  RKF-SQL01  SYNCHRONOUS_COMMIT   AUTOMATIC  50  10  NO
AG_BIZ     PRIMARY  RKF-SQL02  SYNCHRONOUS_COMMIT   AUTOMATIC  50  10  NO
AG_BIZ     PRIMARY  BEL-SQL03  ASYNCHRONOUS_COMMIT  MANUAL     50  10  ALL
*/
