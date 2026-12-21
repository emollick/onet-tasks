/* ---------------------------------------------------------------------------
   Change  : CR-2611-07
   Server  : ACFS-SQL03
   File    : 03_check_BR_LORDSHIP.sql
   Purpose : Proves BR_LORDSHIP and the server monitoring match ACFS-DB-07
             rev D, the BurnRate 8.4.2 requirements and watch list rev 3.
             One row for each item: item, expected, actual, PASS or FAIL.
   Order   : 1. 01_create_BR_LORDSHIP.sql
             2. BurnRate_8.4.2_schema.sql      (D. Johnson)
             3. 02_monitoring_SQL03.sql
             4. 03_check_BR_LORDSHIP.sql      <- this file
   Author  : M. Delgado
   Date    : 2026-11-17

   Run     : sqlcmd -S ACFS-SQL03 -E -b -w 250 -i 03_check_BR_LORDSHIP.sql -o 03_check_BR_LORDSHIP.txt
             -w 250 keeps each row on one line. Needs sysadmin. Takes seconds.
             Run it within 10 minutes of 02, or any time once the jobs are on
             schedule.

   It changes nothing. It writes only to its own temporary tables.

   An item that is missing, or cannot be read, is a FAIL with the actual shown as
   "not found". The last line gives the number of items and of FAILs.

   File sizes are checked against the build. A FAIL there months from now means
   the file has grown.
   --------------------------------------------------------------------------- */

SET NOCOUNT ON;
SET QUOTED_IDENTIFIER ON;
SET ANSI_NULLS ON;
GO
USE [master];
GO
DROP TABLE IF EXISTS #Expected;
DROP TABLE IF EXISTS #Actual;
DROP TABLE IF EXISTS #Job;
DROP TABLE IF EXISTS #Answer;

CREATE TABLE #Expected (
    Seq       int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    Item      nvarchar(100) NOT NULL UNIQUE,
    Expected  nvarchar(200) NOT NULL);

-- Passed is filled only where the test is not "the same as expected", such as
-- "at least 25% free". Otherwise actual has to equal expected.
CREATE TABLE #Actual (
    Item      nvarchar(100) NOT NULL,
    Actual    nvarchar(400) NULL,
    Passed    bit NULL);
GO

/* ---------------------------------------------------------------------------
   1. What should be there
   --------------------------------------------------------------------------- */
INSERT #Expected (Item, Expected)
SELECT v.Item, v.Expected
FROM (VALUES
    -- Build: DB-07 sections 1 to 5
    ( 1, N'Server',                                  N'ACFS-SQL03'),
    ( 2, N'Database state',                          N'ONLINE, MULTI_USER, read-write'),
    ( 3, N'Owner',                                   N'sa'),
    ( 4, N'Recovery model',                          N'FULL'),
    ( 5, N'Page verify',                             N'CHECKSUM'),
    ( 6, N'Auto close',                              N'OFF'),
    ( 7, N'Auto shrink',                             N'OFF'),
    ( 8, N'Target recovery time',                    N'60 seconds'),
    ( 9, N'Delayed durability',                      N'DISABLED'),
    (10, N'Trustworthy',                             N'OFF'),
    (11, N'Cross-database chaining',                 N'OFF'),
    (12, N'Query Store state',                       N'READ_WRITE'),
    (13, N'Query Store capture',                     N'AUTO'),
    (14, N'Query Store size',                        N'2048 MB'),
    (15, N'Query Store keep',                        N'30 days'),
    (16, N'Query Store interval',                    N'60 minutes'),
    (17, N'Query Store flush',                       N'15 minutes'),
    (18, N'Query Store size-based cleanup',          N'AUTO'),
    (19, N'Query Store wait statistics',             N'ON'),
    (20, N'Files in the database',                   N'7 data, 1 log'),
    (21, N'BR_LORDSHIP_PRIMARY_01 place',            N'PRIMARY, D:\SQLData\BR_LORDSHIP_PRIMARY_01.mdf'),
    (22, N'BR_LORDSHIP_PRIMARY_01 size',             N'4096 MB, grows 1024 MB, maximum 6144 MB'),
    (23, N'BR_LORDSHIP_DATA_01 place',               N'FG_DATA, D:\SQLData\BR_LORDSHIP_DATA_01.ndf'),
    (24, N'BR_LORDSHIP_DATA_01 size',                N'7168 MB, grows 1024 MB, maximum 10752 MB'),
    (25, N'BR_LORDSHIP_INDEX_01 place',              N'FG_INDEX, D:\SQLData\BR_LORDSHIP_INDEX_01.ndf'),
    (26, N'BR_LORDSHIP_INDEX_01 size',               N'3072 MB, grows 1024 MB, maximum 4608 MB'),
    (27, N'BR_LORDSHIP_HIST_01 place',               N'FG_HIST, H:\SQLData\BR_LORDSHIP_HIST_01.ndf'),
    (28, N'BR_LORDSHIP_HIST_01 size',                N'8192 MB, grows 1024 MB, maximum 12288 MB'),
    (29, N'BR_LORDSHIP_DOC_01 place',                N'FG_DOC, H:\SQLData\BR_LORDSHIP_DOC_01.ndf'),
    (30, N'BR_LORDSHIP_DOC_01 size',                 N'56320 MB, grows 2048 MB, maximum 84480 MB'),
    (31, N'BR_LORDSHIP_DOC_02 place',                N'FG_DOC, H:\SQLData\BR_LORDSHIP_DOC_02.ndf'),
    (32, N'BR_LORDSHIP_DOC_02 size',                 N'56320 MB, grows 2048 MB, maximum 84480 MB'),
    (33, N'BR_LORDSHIP_DOC_03 place',                N'FG_DOC, H:\SQLData\BR_LORDSHIP_DOC_03.ndf'),
    (34, N'BR_LORDSHIP_DOC_03 size',                 N'56320 MB, grows 2048 MB, maximum 84480 MB'),
    (35, N'BR_LORDSHIP_LOG_01 place',                N'LOG, L:\SQLLog\BR_LORDSHIP_LOG_01.ldf'),
    (36, N'BR_LORDSHIP_LOG_01 size',                 N'8192 MB, grows 1024 MB, maximum 32768 MB'),
    (37, N'FG_DOC files grow together',              N'yes'),
    (38, N'Volume D: free',                          N'at least 25%'),
    (39, N'Volume H: free',                          N'at least 25%'),
    (40, N'Volume L: free',                          N'at least 25%'),
    (41, N'Volume B: free',                          N'at least 204800 MB (25% of 800 GB)'),
    (42, N'First full backup: file',                 N'B:\SQLBackup\BR_LORDSHIP_FULL_yyyymmdd_hhmm.bak'),
    (43, N'First full backup: compressed, checksum', N'yes, yes'),
    (44, N'Log backups have a full to build on',     N'yes'),
    -- BurnRate 8.4.2 requirements
    (50, N'8.4.2 item 1: compatibility level',       N'150'),
    (51, N'8.4.2 item 1: legacy cardinality estimator', N'OFF'),
    (52, N'8.4.2 item 2: collation',                 N'SQL_Latin1_General_CP1_CI_AS'),
    (53, N'8.4.2 item 3: read committed snapshot',   N'ON'),
    (54, N'8.4.2 item 3: snapshot isolation',        N'OFF'),
    (55, N'8.4.2 item 4: MAXDOP on the database',    N'4'),
    (56, N'8.4.2 item 5: auto create statistics',    N'ON'),
    (57, N'8.4.2 item 5: auto update statistics',    N'ON'),
    (58, N'8.4.2 item 5: update asynchronously',     N'ON'),
    (59, N'8.4.2 item 6: default filegroup',         N'FG_DATA'),
    (60, N'8.4.2 item 6: filegroups',                N'FG_DATA, FG_DOC, FG_HIST, FG_INDEX, PRIMARY'),
    -- Index counts are from BurnRate_8.4.2_schema.sql
    (61, N'8.4.2 schema version',                    N'8.4.2'),
    (62, N'8.4.2 item 6: indexes in FG_DATA',        N'20 clustered, 0 nonclustered'),
    (63, N'8.4.2 item 6: indexes in FG_INDEX',       N'0 clustered, 23 nonclustered'),
    (64, N'8.4.2 item 6: indexes in FG_HIST',        N'4 clustered, 3 nonclustered'),
    (65, N'8.4.2 item 6: indexes in FG_DOC',         N'1 clustered, 0 nonclustered'),
    (66, N'8.4.2 item 6: indexes in PRIMARY',        N'0 clustered, 0 nonclustered'),
    (67, N'8.4.2 item 6: hist indexes outside FG_HIST', N'0'),
    (68, N'8.4.2 item 6: FG_HIST not page compressed', N'0'),
    (69, N'8.4.2 item 6: scans stored in',           N'FG_DOC'),
    -- Monitoring: where it lives and who hears about it
    (100, N'Monitoring in DBAdmin, schema mon',      N'yes'),
    (101, N'Monitoring objects in BR_LORDSHIP',      N'0'),
    (102, N'Operator DBA Weekday',                   N'enabled, dba@ashcreekfuelsys.com'),
    (103, N'Operator DBA OnCall',                    N'enabled, oncall-page@ashcreekfuelsys.com'),
    (104, N'Test mail to DBA Weekday',               N'sent'),
    -- Limits: watch list columns E and F, and the numbers in its notes
    (110, N'M01 limit: Percent free',                N'warn 15, page 8, rule none'),
    (111, N'M02 limit: Percent free',                N'warn 20, page 10, rule none'),
    (112, N'M02 limit: Percent free, tempdb',        N'warn none, page none, rule none'),
    (113, N'M03 limit: Percent used',                N'warn 60, page 80, rule none'),
    (114, N'M04 limit: Seconds blocked',             N'warn 30, page 120, rule none'),
    (115, N'M05 limit: Data file read ms',           N'warn 20, page none, rule none'),
    (116, N'M05 limit: Log file write ms',           N'warn 5, page none, rule none'),
    (117, N'M05 limit: Least I/Os to alert',         N'warn none, page none, rule 500'),
    (118, N'M06 limit: Wait types kept',             N'warn none, page none, rule 20'),
    (119, N'M07 limit: Page life seconds',           N'warn 3000, page none, rule none'),
    (120, N'M07 limit: Grants pending',              N'warn 0, page none, rule none'),
    (121, N'M07 limit: Samples running',             N'warn none, page none, rule 3'),
    (122, N'M07 limit: Quiet minutes at restart',    N'warn none, page none, rule 60'),
    (123, N'M08 limit: Queries kept',                N'warn none, page none, rule 25'),
    (124, N'M09 limit: Full backup hours',           N'warn none, page 26, rule none'),
    (125, N'M09 limit: Log backup minutes',          N'warn none, page 30, rule none'),
    (126, N'M09 limit: New database minutes',        N'warn none, page none, rule 60'),
    (127, N'M10 limit: Minutes between pages',       N'warn none, page none, rule 15'),
    (128, N'ALL limit: Minutes before repeat',       N'warn none, page none, rule 60'),
    (129, N'Limits not on the watch list',           N'0'),
    -- Keep periods: watch list column G
    (130, N'M01 keep: FileSpace',                    N'25 months'),
    (131, N'M02 keep: VolumeSpace',                  N'25 months'),
    (132, N'M03 keep: LogUse',                       N'90 days'),
    (133, N'M04 keep: Blocking',                     N'90 days'),
    (134, N'M05 keep: DiskResponse',                 N'90 days'),
    (135, N'M06 keep: Waits',                        N'90 days'),
    (136, N'M07 keep: Memory',                       N'90 days'),
    (137, N'M08 keep: HeavyQuery',                   N'90 days'),
    (138, N'M09 keep: BackupAge',                    N'90 days'),
    (139, N'ALL keep: AlertLog',                     N'90 days'),
    -- Jobs: how often, what they run, set-up, and that they work
    (140, N'M04 job: Blocking, when',                N'every 1 minute'),
    (141, N'M04 job: Blocking, runs',                N'EXEC mon.CollectBlocking;'),
    (142, N'M04 job: Blocking, set-up',              N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (143, N'M04 job: Blocking, last run',            N'succeeded'),
    (144, N'M03 M07 job: Log and memory, when',      N'every 5 minutes'),
    (145, N'M03 M07 job: Log and memory, runs',      N'EXEC mon.RunBoth N''mon.CollectLogUse'', N''mon.CollectMemory'';'),
    (146, N'M03 M07 job: Log and memory, set-up',    N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (147, N'M03 M07 job: Log and memory, last run',  N'succeeded'),
    (148, N'M05 M06 job: Disk and waits, when',      N'every 15 minutes'),
    (149, N'M05 M06 job: Disk and waits, runs',      N'EXEC mon.RunBoth N''mon.CollectDiskResponse'', N''mon.CollectWaits'';'),
    (150, N'M05 M06 job: Disk and waits, set-up',    N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (151, N'M05 M06 job: Disk and waits, last run',  N'succeeded'),
    (152, N'M09 job: Backup age, when',              N'every 15 minutes'),
    (153, N'M09 job: Backup age, runs',              N'EXEC mon.CollectBackupAge;'),
    (154, N'M09 job: Backup age, set-up',            N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (155, N'M09 job: Backup age, last run',          N'succeeded'),
    (156, N'M01 M02 job: Space, when',               N'every 1 hour'),
    (157, N'M01 M02 job: Space, runs',               N'EXEC mon.RunBoth N''mon.CollectFileSpace'', N''mon.CollectVolumeSpace'';'),
    (158, N'M01 M02 job: Space, set-up',             N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (159, N'M01 M02 job: Space, last run',           N'succeeded'),
    (160, N'M08 job: Heaviest queries, when',        N'daily at 05:30'),
    (161, N'M08 job: Heaviest queries, runs',        N'EXEC mon.CollectHeavyQueries;'),
    (162, N'M08 job: Heaviest queries, set-up',      N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (163, N'M08 job: Heaviest queries, last run',    N'succeeded'),
    (164, N'Keep job: Purge, when',                  N'daily at 04:45'),
    (165, N'Keep job: Purge, runs',                  N'EXEC mon.PurgeHistory;'),
    (166, N'Keep job: Purge, set-up',                N'sa, ACFS Monitoring, failure mail to DBA Weekday'),
    (167, N'Keep job: Purge, last run',              N'succeeded'),
    -- Collecting: nothing that should be sampled has been missed
    (170, N'M01 data files with no recent sample',   N'0'),
    (171, N'M02 volumes with no recent sample',      N'0'),
    (172, N'M02 volume T: marked as tempdb only',    N'yes'),
    (173, N'M03 databases with no recent sample',    N'0'),
    (174, N'M04 last good run',                      N'within 3 minutes'),
    (175, N'M05 files with no recent counters',      N'0'),
    (176, N'M06 wait types with recent counters',    N'at least 1'),
    (177, N'M07 last sample',                        N'within 10 minutes'),
    (178, N'M08 last good run',                      N'within 25 hours'),
    (179, N'M09 databases with no recent sample',    N'0'),
    -- M10: Agent alerts
    (180, N'M10 alert: error 823',                   N'enabled, 900 s between pages, mails DBA OnCall'),
    (181, N'M10 alert: error 824',                   N'enabled, 900 s between pages, mails DBA OnCall'),
    (182, N'M10 alert: error 825',                   N'enabled, 900 s between pages, mails DBA OnCall'),
    (183, N'M10 alert: error 9002',                  N'enabled, 900 s between pages, mails DBA OnCall'),
    (184, N'M10 alert: error 1101',                  N'enabled, 900 s between pages, mails DBA OnCall'),
    (185, N'M10 alert: error 1105',                  N'enabled, 900 s between pages, mails DBA OnCall'),
    (186, N'M10 alert: severity 19',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (187, N'M10 alert: severity 20',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (188, N'M10 alert: severity 21',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (189, N'M10 alert: severity 22',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (190, N'M10 alert: severity 23',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (191, N'M10 alert: severity 24',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (192, N'M10 alert: severity 25',                 N'enabled, 900 s between pages, mails DBA OnCall'),
    (193, N'M10 errors not written to the event log', N'none')      -- an Agent alert only sees what is logged
) AS v (Seq, Item, Expected)
ORDER BY v.Seq;
GO

/* ---------------------------------------------------------------------------
   2. What is there: the database
      Anything inside BR_LORDSHIP or schema mon is read through dynamic SQL, so
      that if it is missing the items come out as FAIL and the script carries on.
      COLLATE DATABASE_DEFAULT: some system views return text in a collation of
      their own, which cannot be mixed with other text without it.
   --------------------------------------------------------------------------- */
INSERT #Actual (Item, Actual)
VALUES (N'Server', CAST(SERVERPROPERTY('ServerName') AS nvarchar(128)));

INSERT #Actual (Item, Actual)
SELECT v.Item, v.Actual
FROM sys.databases AS d
CROSS APPLY (VALUES
    (N'Database state', CONCAT(d.state_desc COLLATE DATABASE_DEFAULT, N', ', d.user_access_desc COLLATE DATABASE_DEFAULT, CASE d.is_read_only WHEN 0 THEN N', read-write' ELSE N', read-only' END)),
    (N'Owner',                                          SUSER_SNAME(d.owner_sid) COLLATE DATABASE_DEFAULT),
    (N'Recovery model',                                 d.recovery_model_desc COLLATE DATABASE_DEFAULT),
    (N'Page verify',                                    d.page_verify_option_desc COLLATE DATABASE_DEFAULT),
    (N'Auto close',                                     CASE d.is_auto_close_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'Auto shrink',                                    CASE d.is_auto_shrink_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'Target recovery time',                           CONCAT(d.target_recovery_time_in_seconds, N' seconds')),
    (N'Delayed durability',                             d.delayed_durability_desc COLLATE DATABASE_DEFAULT),
    (N'Trustworthy',                                    CASE d.is_trustworthy_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'Cross-database chaining',                        CASE d.is_db_chaining_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'8.4.2 item 1: compatibility level',              CONVERT(nvarchar(10), d.compatibility_level)),
    (N'8.4.2 item 2: collation',                        d.collation_name COLLATE DATABASE_DEFAULT),
    (N'8.4.2 item 3: read committed snapshot',          CASE d.is_read_committed_snapshot_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'8.4.2 item 3: snapshot isolation',               d.snapshot_isolation_state_desc COLLATE DATABASE_DEFAULT),
    (N'8.4.2 item 5: auto create statistics',           CASE d.is_auto_create_stats_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'8.4.2 item 5: auto update statistics',           CASE d.is_auto_update_stats_on WHEN 1 THEN N'ON' ELSE N'OFF' END),
    (N'8.4.2 item 5: update asynchronously',            CASE d.is_auto_update_stats_async_on WHEN 1 THEN N'ON' ELSE N'OFF' END)
) AS v (Item, Actual)
WHERE d.name = N'BR_LORDSHIP';
GO

BEGIN TRY
    INSERT #Actual (Item, Actual)
    EXEC (N'
    USE [BR_LORDSHIP];

    SELECT v.Item, v.Actual
    FROM sys.database_query_store_options AS q
    CROSS APPLY (VALUES
        (N''Query Store state'',              q.actual_state_desc COLLATE DATABASE_DEFAULT),
        (N''Query Store capture'',            q.query_capture_mode_desc COLLATE DATABASE_DEFAULT),
        (N''Query Store size'',               CONCAT(q.max_storage_size_mb, N'' MB'')),
        (N''Query Store keep'',               CONCAT(q.stale_query_threshold_days, N'' days'')),
        (N''Query Store interval'',           CONCAT(q.interval_length_minutes, N'' minutes'')),
        (N''Query Store flush'',              CONCAT(q.flush_interval_seconds / 60, N'' minutes'')),
        (N''Query Store size-based cleanup'', q.size_based_cleanup_mode_desc COLLATE DATABASE_DEFAULT),
        (N''Query Store wait statistics'',    q.wait_stats_capture_mode_desc COLLATE DATABASE_DEFAULT)
    ) AS v (Item, Actual);

    SELECT CASE c.name WHEN N''MAXDOP'' THEN N''8.4.2 item 4: MAXDOP on the database''
                       ELSE N''8.4.2 item 1: legacy cardinality estimator'' END,
           CASE WHEN c.name = N''MAXDOP'' THEN CONVERT(nvarchar(20), c.value)
                WHEN CONVERT(int, c.value) = 0 THEN N''OFF'' ELSE N''ON'' END
    FROM sys.database_scoped_configurations AS c
    WHERE c.name IN (N''MAXDOP'', N''LEGACY_CARDINALITY_ESTIMATION'');

    SELECT N''Files in the database'',
           CONCAT(SUM(CASE WHEN f.type = 0 THEN 1 ELSE 0 END), N'' data, '', SUM(CASE WHEN f.type = 1 THEN 1 ELSE 0 END), N'' log'')
    FROM sys.database_files AS f;

    SELECT CONCAT(f.name, N'' place''), CONCAT(ISNULL(g.name COLLATE DATABASE_DEFAULT, f.type_desc COLLATE DATABASE_DEFAULT), N'', '', f.physical_name COLLATE DATABASE_DEFAULT)
    FROM sys.database_files AS f
    LEFT JOIN sys.filegroups AS g ON g.data_space_id = f.data_space_id;

    -- 8 KB pages, 128 to the MB
    SELECT CONCAT(f.name, N'' size''),
           CONCAT(f.size / 128, N'' MB, grows '',
                  CASE f.is_percent_growth WHEN 1 THEN CONCAT(f.growth, N''%'') ELSE CONCAT(f.growth / 128, N'' MB'') END,
                  N'', maximum '', CASE f.max_size WHEN -1 THEN N''not set'' ELSE CONCAT(f.max_size / 128, N'' MB'') END)
    FROM sys.database_files AS f;

    SELECT N''FG_DOC files grow together'', CASE g.is_autogrow_all_files WHEN 1 THEN N''yes'' ELSE N''no'' END
    FROM sys.filegroups AS g WHERE g.name = N''FG_DOC'';

    SELECT N''8.4.2 item 6: default filegroup'', CONVERT(nvarchar(128), g.name)
    FROM sys.filegroups AS g WHERE g.is_default = 1;

    SELECT N''8.4.2 item 6: filegroups'', STRING_AGG(CONVERT(nvarchar(128), g.name), N'', '') WITHIN GROUP (ORDER BY g.name)
    FROM sys.filegroups AS g;

    -- index type 1 is clustered, 2 nonclustered; 0 would be a table with no
    -- clustered index, and is counted with the clustered ones
    SELECT CONCAT(N''8.4.2 item 6: indexes in '', g.name),
           CONCAT(SUM(CASE WHEN i.type IN (0, 1) THEN 1 ELSE 0 END), N'' clustered, '',
                  SUM(CASE WHEN i.type = 2 THEN 1 ELSE 0 END), N'' nonclustered'')
    FROM sys.filegroups AS g
    LEFT JOIN (SELECT x.type, x.data_space_id FROM sys.indexes AS x
               JOIN sys.tables AS t ON t.object_id = x.object_id AND t.is_ms_shipped = 0) AS i
           ON i.data_space_id = g.data_space_id
    GROUP BY g.name;

    SELECT N''8.4.2 item 6: scans stored in'', CONVERT(nvarchar(128), g.name)
    FROM sys.tables AS t
    JOIN sys.data_spaces AS g ON g.data_space_id = t.lob_data_space_id
    WHERE t.object_id = OBJECT_ID(N''doc.DocumentImage'');

    SELECT N''Monitoring objects in BR_LORDSHIP'', CONVERT(nvarchar(10), COUNT(*))
    FROM sys.objects AS o WHERE o.schema_id = SCHEMA_ID(N''mon'');
    ');
END TRY
BEGIN CATCH
    PRINT CONCAT('Database options and files could not be read: ', ERROR_MESSAGE());
END CATCH;
GO

-- These need the BurnRate schema to be in place.
BEGIN TRY
    INSERT #Actual (Item, Actual)
    EXEC (N'
    USE [BR_LORDSHIP];

    SELECT TOP (1) N''8.4.2 schema version'', CONVERT(nvarchar(12), s.VersionNo)
    FROM ref.SchemaVersion AS s ORDER BY s.AppliedAt DESC;

    -- With no hist tables at all these two return nothing, and so FAIL.
    SELECT N''8.4.2 item 6: hist indexes outside FG_HIST'',
           CONVERT(nvarchar(10), SUM(CASE WHEN g.name = N''FG_HIST'' THEN 0 ELSE 1 END))
    FROM sys.tables AS t
    JOIN sys.indexes AS i ON i.object_id = t.object_id
    JOIN sys.data_spaces AS g ON g.data_space_id = i.data_space_id
    WHERE t.schema_id = SCHEMA_ID(N''hist'');

    SELECT N''8.4.2 item 6: FG_HIST not page compressed'',
           CONVERT(nvarchar(10), SUM(CASE WHEN p.data_compression_desc = N''PAGE'' THEN 0 ELSE 1 END))
    FROM sys.indexes AS i
    JOIN sys.data_spaces AS g ON g.data_space_id = i.data_space_id AND g.name = N''FG_HIST''
    JOIN sys.partitions AS p ON p.object_id = i.object_id AND p.index_id = i.index_id;
    ');
END TRY
BEGIN CATCH
    PRINT CONCAT('BurnRate schema could not be read: ', ERROR_MESSAGE());
END CATCH;
GO

-- Volumes that hold the database files
INSERT #Actual (Item, Actual, Passed)
SELECT CONCAT(N'Volume ', LEFT(v.volume_mount_point, 2), N' free'),
       CONCAT(CONVERT(decimal(5,1), 100.0 * MIN(v.available_bytes) / MAX(v.total_bytes)), N'%'),
       CASE WHEN 100.0 * MIN(v.available_bytes) / MAX(v.total_bytes) >= 25 THEN 1 ELSE 0 END
FROM sys.master_files AS f
CROSS APPLY sys.dm_os_volume_stats(f.database_id, f.file_id) AS v
WHERE f.database_id = DB_ID(N'BR_LORDSHIP')
GROUP BY v.volume_mount_point;

-- B: holds no database file, so only its free space can be read. Its size, 800 GB,
-- is from the 13 Nov 2026 inventory.
DECLARE @Drive table (DriveLetter char(1) NOT NULL, FreeMB bigint NOT NULL);
INSERT @Drive (DriveLetter, FreeMB)
EXEC master.dbo.xp_fixeddrives;

INSERT #Actual (Item, Actual, Passed)
SELECT N'Volume B: free', CONCAT(FreeMB, N' MB'), CASE WHEN FreeMB >= 204800 THEN 1 ELSE 0 END
FROM @Drive WHERE DriveLetter = 'B';
GO

-- First full backup of this database, and the start of its log chain
INSERT #Actual (Item, Actual, Passed)
SELECT v.Item, v.Actual, v.Passed
FROM (SELECT TOP (1) m.physical_device_name, s.has_backup_checksums, s.backup_size, s.compressed_backup_size
      FROM sys.databases AS d
      JOIN msdb.dbo.backupset AS s ON s.database_name = d.name AND s.type = 'D' AND s.backup_finish_date >= d.create_date
      JOIN msdb.dbo.backupmediafamily AS m ON m.media_set_id = s.media_set_id
      WHERE d.name = N'BR_LORDSHIP'
      ORDER BY s.backup_finish_date, s.backup_set_id) AS b
CROSS APPLY (VALUES
    (N'First full backup: file', CONVERT(nvarchar(260), b.physical_device_name),
        CASE WHEN b.physical_device_name LIKE N'B:\SQLBackup\BR[_]LORDSHIP[_]FULL[_][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][_][0-9][0-9][0-9][0-9].bak'
             THEN 1 ELSE 0 END),
    (N'First full backup: compressed, checksum',
        CONCAT(CASE WHEN b.compressed_backup_size < b.backup_size THEN N'yes' ELSE N'no' END, N', ',
               CASE b.has_backup_checksums WHEN 1 THEN N'yes' ELSE N'no' END),
        CASE WHEN b.compressed_backup_size < b.backup_size AND b.has_backup_checksums = 1 THEN 1 ELSE 0 END)
) AS v (Item, Actual, Passed);

INSERT #Actual (Item, Actual)
SELECT N'Log backups have a full to build on', CASE WHEN r.last_log_backup_lsn IS NULL THEN N'no' ELSE N'yes' END
FROM sys.database_recovery_status AS r
WHERE r.database_id = DB_ID(N'BR_LORDSHIP');
GO

/* ---------------------------------------------------------------------------
   3. What is there: the monitoring
   --------------------------------------------------------------------------- */
INSERT #Actual (Item, Actual)
SELECT CONCAT(N'Operator ', o.name), CONCAT(CASE o.enabled WHEN 1 THEN N'enabled, ' ELSE N'disabled, ' END, o.email_address)
FROM msdb.dbo.sysoperators AS o
WHERE o.name IN (N'DBA Weekday', N'DBA OnCall');

INSERT #Actual (Item, Actual)
SELECT TOP (1) N'Test mail to DBA Weekday', m.sent_status
FROM msdb.dbo.sysmail_allitems AS m
WHERE m.subject LIKE N'%WARN TST TEST%'
ORDER BY m.mailitem_id DESC;

BEGIN TRY
    INSERT #Actual (Item, Actual)
    EXEC (N'
    USE [DBAdmin];

    SELECT N''Monitoring in DBAdmin, schema mon'', CASE WHEN SCHEMA_ID(N''mon'') IS NULL THEN N''no'' ELSE N''yes'' END;

    SELECT CONCAT(l.ItemNo, N'' limit: '', l.LimitName, CASE WHEN l.DatabaseName <> N''*'' THEN N'', '' + l.DatabaseName END),
           CONCAT(N''warn '',   ISNULL(CONVERT(nvarchar(20), CONVERT(float, l.WarnAt)),    N''none''),
                  N'', page '', ISNULL(CONVERT(nvarchar(20), CONVERT(float, l.PageAt)),    N''none''),
                  N'', rule '', ISNULL(CONVERT(nvarchar(20), CONVERT(float, l.RuleValue)), N''none''))
    FROM mon.Limit AS l;

    SELECT CONCAT(k.ItemNo, N'' keep: '', k.TableName), CONCAT(k.KeepFor, N'' '', k.KeepUnit)
    FROM mon.KeepPeriod AS k;

    -- Recent = the watch list interval plus 5 minutes for the job to start and finish.
    SELECT N''M01 data files with no recent sample'', CONVERT(nvarchar(10), COUNT(*))
    FROM sys.master_files AS f
    JOIN mon.UserDatabase AS d ON d.database_id = f.database_id
    WHERE f.type = 0
      AND NOT EXISTS (SELECT 1 FROM mon.FileSpace AS s
                      WHERE s.DatabaseName = d.name COLLATE DATABASE_DEFAULT AND s.FileId = f.file_id
                        AND s.SampledAt > DATEADD(MINUTE, -65, SYSDATETIMEOFFSET()));

    SELECT N''M02 volumes with no recent sample'', CONVERT(nvarchar(10), COUNT(DISTINCT v.volume_mount_point))
    FROM sys.master_files AS f
    CROSS APPLY sys.dm_os_volume_stats(f.database_id, f.file_id) AS v
    WHERE NOT EXISTS (SELECT 1 FROM mon.VolumeSpace AS s
                      WHERE s.Volume = v.volume_mount_point COLLATE DATABASE_DEFAULT
                        AND s.SampledAt > DATEADD(MINUTE, -65, SYSDATETIMEOFFSET()));

    SELECT TOP (1) N''M02 volume T: marked as tempdb only'', CASE s.OnlyHoldsTempdb WHEN 1 THEN N''yes'' ELSE N''no'' END
    FROM mon.VolumeSpace AS s WHERE s.Volume LIKE N''T:%'' ORDER BY s.SampledAt DESC;

    SELECT N''M03 databases with no recent sample'', CONVERT(nvarchar(10), COUNT(*))
    FROM mon.UserDatabase AS d
    WHERE NOT EXISTS (SELECT 1 FROM mon.LogUse AS s
                      WHERE s.DatabaseName = d.name COLLATE DATABASE_DEFAULT AND s.SampledAt > DATEADD(MINUTE, -10, SYSDATETIMEOFFSET()));

    SELECT N''M05 files with no recent counters'', CONVERT(nvarchar(10), COUNT(*))
    FROM sys.master_files AS f
    JOIN mon.UserDatabase AS d ON d.database_id = f.database_id
    WHERE f.type IN (0, 1)
      AND NOT EXISTS (SELECT 1 FROM mon.DiskLastSample AS s
                      WHERE s.DatabaseName = d.name COLLATE DATABASE_DEFAULT AND s.FileId = f.file_id
                        AND s.SampledAt > DATEADD(MINUTE, -20, SYSDATETIMEOFFSET()));

    SELECT N''M09 databases with no recent sample'', CONVERT(nvarchar(10), COUNT(*))
    FROM mon.UserDatabase AS d
    WHERE NOT EXISTS (SELECT 1 FROM mon.BackupAge AS s
                      WHERE s.DatabaseName = d.name COLLATE DATABASE_DEFAULT AND s.SampledAt > DATEADD(MINUTE, -20, SYSDATETIMEOFFSET()));
    ');

    INSERT #Actual (Item, Actual, Passed)
    EXEC (N'
    USE [DBAdmin];

    SELECT N''M06 wait types with recent counters'', CONVERT(nvarchar(10), COUNT(*)), CASE WHEN COUNT(*) > 0 THEN 1 ELSE 0 END
    FROM mon.WaitsLastSample AS s WHERE s.SampledAt > DATEADD(MINUTE, -20, SYSDATETIMEOFFSET());

    SELECT TOP (1) N''M07 last sample'', CONCAT(DATEDIFF(MINUTE, s.SampledAt, SYSDATETIMEOFFSET()), N'' minutes ago''),
           CASE WHEN DATEDIFF(MINUTE, s.SampledAt, SYSDATETIMEOFFSET()) <= 10 THEN 1 ELSE 0 END
    FROM mon.Memory AS s ORDER BY s.SampledAt DESC;
    ');
END TRY
BEGIN CATCH
    PRINT CONCAT('Monitoring tables could not be read: ', ERROR_MESSAGE());
END CATCH;

INSERT #Actual (Item, Actual)
SELECT N'Limits not on the watch list', CONVERT(nvarchar(10), COUNT(*))
FROM #Actual AS a
WHERE a.Item LIKE N'___ limit: %'
  AND NOT EXISTS (SELECT 1 FROM #Expected AS e WHERE e.Item = a.Item);
GO

-- Jobs
SELECT n.Label, j.job_id, j.enabled, SUSER_SNAME(j.owner_sid) AS OwnerName, c.name AS CategoryName,
       j.notify_level_email, o.name AS FailureOperator, st.command, st.database_name, sc.ScheduleText,
       h.run_status, g.LastGood
INTO #Job
FROM (VALUES
    (N'M04 job: Blocking',           N'ACFS Mon - Blocking'),
    (N'M03 M07 job: Log and memory', N'ACFS Mon - Log and memory'),
    (N'M05 M06 job: Disk and waits', N'ACFS Mon - Disk and waits'),
    (N'M09 job: Backup age',         N'ACFS Mon - Backup age'),
    (N'M01 M02 job: Space',          N'ACFS Mon - Space'),
    (N'M08 job: Heaviest queries',   N'ACFS Mon - Heaviest queries'),
    (N'Keep job: Purge',             N'ACFS Mon - Purge')
) AS n (Label, JobName)
JOIN msdb.dbo.sysjobs AS j ON j.name = n.JobName
LEFT JOIN msdb.dbo.syscategories AS c ON c.category_id = j.category_id
LEFT JOIN msdb.dbo.sysoperators AS o ON o.id = j.notify_email_operator_id
LEFT JOIN msdb.dbo.sysjobsteps AS st ON st.job_id = j.job_id AND st.step_id = 1
OUTER APPLY (SELECT STRING_AGG(CONVERT(nvarchar(200),
                        CASE WHEN s.enabled = 0 THEN N'schedule disabled'
                             WHEN s.freq_type <> 4 OR s.freq_interval <> 1 THEN N'not every day'
                             WHEN s.freq_subday_type = 4 THEN CONCAT(N'every ', s.freq_subday_interval, CASE s.freq_subday_interval WHEN 1 THEN N' minute' ELSE N' minutes' END)
                             WHEN s.freq_subday_type = 8 THEN CONCAT(N'every ', s.freq_subday_interval, CASE s.freq_subday_interval WHEN 1 THEN N' hour' ELSE N' hours' END)
                             -- active_start_time is hhmmss as a number
                             WHEN s.freq_subday_type = 1 THEN CONCAT(N'daily at ', RIGHT(CONCAT(N'0', s.active_start_time / 10000), 2), N':',
                                                                     RIGHT(CONCAT(N'0', s.active_start_time / 100 % 100), 2))
                             ELSE N'other' END), N' and ') AS ScheduleText
             FROM msdb.dbo.sysjobschedules AS js
             JOIN msdb.dbo.sysschedules AS s ON s.schedule_id = js.schedule_id
             WHERE js.job_id = j.job_id) AS sc
-- step 0 is the outcome of the whole job; run_status 1 is success
OUTER APPLY (SELECT TOP (1) x.run_status FROM msdb.dbo.sysjobhistory AS x
             WHERE x.job_id = j.job_id AND x.step_id = 0 ORDER BY x.instance_id DESC) AS h
OUTER APPLY (SELECT TOP (1) msdb.dbo.agent_datetime(x.run_date, x.run_time) AS LastGood FROM msdb.dbo.sysjobhistory AS x
             WHERE x.job_id = j.job_id AND x.step_id = 0 AND x.run_status = 1 ORDER BY x.instance_id DESC) AS g;

INSERT #Actual (Item, Actual)
SELECT CONCAT(j.Label, v.Part), v.Actual
FROM #Job AS j
CROSS APPLY (VALUES
    (N', when',     CASE j.enabled WHEN 1 THEN j.ScheduleText ELSE N'job disabled' END),
    (N', runs',     CASE j.database_name WHEN N'DBAdmin' THEN CONVERT(nvarchar(400), j.command) ELSE CONCAT(N'in database ', j.database_name) END),
    (N', set-up',   CONCAT(j.OwnerName, N', ', j.CategoryName, N', ',
                           CASE j.notify_level_email WHEN 2 THEN CONCAT(N'failure mail to ', j.FailureOperator) ELSE N'no failure mail' END)),
    (N', last run', CASE j.run_status WHEN 1 THEN N'succeeded' WHEN 0 THEN N'FAILED, see job history' WHEN 3 THEN N'cancelled' ELSE N'has not run' END)
) AS v (Part, Actual);

INSERT #Actual (Item, Actual, Passed)
SELECT v.Item, CONCAT(DATEDIFF(MINUTE, j.LastGood, GETDATE()), N' minutes ago'),
       CASE WHEN DATEDIFF(MINUTE, j.LastGood, GETDATE()) <= v.MostMinutes THEN 1 ELSE 0 END
FROM #Job AS j
JOIN (VALUES (N'M04 job: Blocking',         N'M04 last good run', 3),           -- every minute, plus two to spare
             (N'M08 job: Heaviest queries', N'M08 last good run', 25 * 60)      -- daily, plus an hour to spare
     ) AS v (Label, Item, MostMinutes) ON v.Label = j.Label
WHERE j.LastGood IS NOT NULL;
GO

-- Agent alerts
INSERT #Actual (Item, Actual)
SELECT CASE WHEN a.message_id > 0 THEN CONCAT(N'M10 alert: error ', a.message_id) ELSE CONCAT(N'M10 alert: severity ', a.severity) END,
       CONCAT(CASE a.enabled WHEN 1 THEN N'enabled, ' ELSE N'disabled, ' END, a.delay_between_responses, N' s between pages, ',
              CASE WHEN EXISTS (SELECT 1 FROM msdb.dbo.sysnotifications AS n
                                JOIN msdb.dbo.sysoperators AS o ON o.id = n.operator_id
                                WHERE n.alert_id = a.id AND o.name = N'DBA OnCall' AND n.notification_method & 1 = 1)      -- bit 1 is email
                   THEN N'mails DBA OnCall' ELSE N'does not mail DBA OnCall' END)
FROM msdb.dbo.sysalerts AS a
WHERE a.name LIKE N'ACFS Mon - %';

INSERT #Actual (Item, Actual)
SELECT N'M10 errors not written to the event log', ISNULL(STRING_AGG(CONVERT(nvarchar(10), m.message_id), N', '), N'none')
FROM sys.messages AS m
WHERE m.message_id IN (823, 824, 825, 1101, 1105, 9002)
  AND m.language_id = 1033          -- US English
  AND m.is_event_logged = 0;
GO

/* ---------------------------------------------------------------------------
   4. The answer
   --------------------------------------------------------------------------- */
SELECT e.Seq, e.Item, e.Expected, ISNULL(a.Actual, N'not found') AS Actual,
       CASE WHEN a.Passed = 1 OR (a.Passed IS NULL AND a.Actual = e.Expected) THEN 'PASS' ELSE 'FAIL' END AS Result
INTO #Answer
FROM #Expected AS e
OUTER APPLY (SELECT TOP (1) x.Actual, x.Passed FROM #Actual AS x WHERE x.Item = e.Item) AS a;

SELECT CONVERT(varchar(52), Item)     AS [Item],
       CONVERT(varchar(80), Expected) AS [Expected],
       CONVERT(varchar(80), Actual)   AS [Actual],
       Result                         AS [Result]
FROM #Answer
ORDER BY Seq;

DECLARE @Items int, @Fails int;
SELECT @Items = COUNT(*), @Fails = SUM(CASE WHEN Result = 'FAIL' THEN 1 ELSE 0 END) FROM #Answer;
PRINT CONCAT(@Items, ' items, ', @Fails, ' FAIL.');
GO
