/* ==============================================================================================
   21_cut_FRDSQL11_technical_checks.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Sunday 21 June 2026, directly after script 20 (inside the same 15 minutes)
   Run by      T. Brooks. Checked by C. Guzman
   Allow       3 minutes
   Purpose     One PASS or FAIL for each thing that rehearsal 2 could not test or that is
               known to break on the new platform. Test writes are rolled back.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar CutoverDate "2026-06-21"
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

CREATE TABLE #c (Item nvarchar(160), Found nvarchar(400), Result varchar(5));
DECLARE @n int, @ok int, @m nvarchar(400), @run int, @prod int, @vat int, @op int, @lot bigint;
INSERT #c SELECT N'Compatibility level unchanged, ' + d.name, CAST(d.compatibility_level AS nvarchar(5)), IIF(d.compatibility_level = i.compatibility_level, 'PASS', 'FAIL') FROM sys.databases d JOIN DBAdmin.cr0117.DatabaseInfo i ON i.name = d.name COLLATE DATABASE_DEFAULT WHERE d.name <> N'DBAdmin';
INSERT #c SELECT N'Row versioning unchanged, ' + d.name, CONCAT(d.snapshot_isolation_state_desc, N' / RCSI ', d.is_read_committed_snapshot_on), IIF(d.snapshot_isolation_state = i.snapshot_isolation_state AND d.is_read_committed_snapshot_on = i.is_read_committed_snapshot_on, 'PASS', 'FAIL') FROM sys.databases d JOIN DBAdmin.cr0117.DatabaseInfo i ON i.name = d.name COLLATE DATABASE_DEFAULT WHERE d.name IN (N'MilkTrack', N'LotTrace');
INSERT #c SELECT N'TRUSTWORTHY off', CAST(COUNT(*) AS nvarchar(5)) + N' databases on', IIF(COUNT(*) = 0, 'PASS', 'FAIL') FROM sys.databases WHERE is_trustworthy_on = 1 AND name <> N'msdb';
INSERT #c SELECT N'ProducerPay encrypted at rest', CAST(MAX(encryption_state) AS nvarchar(5)), IIF(MAX(encryption_state) = 3, 'PASS', 'FAIL') FROM sys.dm_database_encryption_keys WHERE database_id = DB_ID(N'ProducerPay');
/* Scale parser on the last 50 real scale strings */
BEGIN TRY
    SELECT @n = COUNT(*), @ok = SUM(CASE WHEN f.GrossLb = t.GrossLb AND f.TruckNo = t.TruckNo COLLATE DATABASE_DEFAULT THEN 1 ELSE 0 END)
    FROM (SELECT TOP (50) RawScaleString, GrossLb, TruckNo FROM MilkTrack.dbo.ScaleTicket WHERE RawScaleString IS NOT NULL ORDER BY TicketId DESC) t CROSS APPLY MilkTrack.dbo.fn_ParseScaleString(t.RawScaleString) f;
    INSERT #c VALUES (N'Scale parser returns the stored weight and truck', CONCAT(@ok, N' of ', @n), IIF(@n > 0 AND @ok = @n, 'PASS', 'FAIL'));
END TRY BEGIN CATCH INSERT #c VALUES (N'Scale parser returns the stored weight and truck', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
/* A vat fill writes from LotTrace into MilkTrack. Tested as the service account, then rolled back */
BEGIN TRY
    SELECT TOP (1) @vat = VatId FROM LotTrace.dbo.SiloDraw ORDER BY SiloDrawId DESC;
    SELECT TOP (1) @op = OperatorId FROM LotTrace.dbo.MakeStep WHERE VatId = @vat;
    BEGIN TRAN;
    EXECUTE AS LOGIN = N'FRD\svc_lot';
    EXEC LotTrace.dbo.usp_RecordMakeStep @VatId = @vat, @StepCode = 'FILL', @Value = 1, @OperatorId = @op;
    REVERT;
    SELECT @n = COUNT(*) FROM MilkTrack.dbo.SiloMovement WHERE SourceCode = 'VAT' AND MovementTime > DATEADD(MINUTE, -1, SYSDATETIME());
    ROLLBACK;
    INSERT #c VALUES (N'Vat fill reaches the silo ledger (rolled back)', CAST(@n AS nvarchar(5)), IIF(@n >= 1, 'PASS', 'FAIL'));
END TRY BEGIN CATCH SET @m = LEFT(ERROR_MESSAGE(), 400); IF SUSER_SNAME() = N'FRD\svc_lot' REVERT; IF @@TRANCOUNT > 0 ROLLBACK; INSERT #c VALUES (N'Vat fill reaches the silo ledger (rolled back)', @m, 'FAIL'); END CATCH;
/* Handheld scan uses the view index: 9 reads at the baseline */
SELECT TOP (1) @lot = LotId FROM LotTrace.dbo.vwLotBalance WITH (NOEXPAND) WHERE Cases > 0 ORDER BY LotId DESC;
EXEC LotTrace.dbo.usp_GetLotBalance @LotId = @lot;
SELECT @n = last_logical_reads FROM sys.dm_exec_procedure_stats WHERE database_id = DB_ID(N'LotTrace') AND object_id = OBJECT_ID(N'LotTrace.dbo.usp_GetLotBalance');
INSERT #c VALUES (N'Handheld lot balance, logical reads', CAST(@n AS nvarchar(20)), IIF(@n <= 50, 'PASS', 'FAIL'));
/* LotTrace to MilkTrack, as the trace procedures read it */
BEGIN TRY
    SELECT @n = COUNT(*) FROM LotTrace.dbo.SiloDraw d JOIN MilkTrack.dbo.ScaleTicket t ON t.SiloId = d.SiloId WHERE d.SiloDrawId = (SELECT MAX(SiloDrawId) FROM LotTrace.dbo.SiloDraw) AND t.WeighInTime > DATEADD(HOUR, -72, d.DrawnAt);
    INSERT #c VALUES (N'LotTrace reads MilkTrack', CAST(@n AS nvarchar(10)) + N' tickets', IIF(@n > 0, 'PASS', 'WARN'));
END TRY BEGIN CATCH INSERT #c VALUES (N'LotTrace reads MilkTrack', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
/* Producer statement: reaches FrioDW through the HistoryDb setting, which no dependency list shows */
BEGIN TRY
    SELECT @run = MAX(RunId) FROM ProducerPay.dbo.SettlementRun WHERE RunType = 'F' AND StatusCode = 'OK';
    SELECT TOP (1) @prod = ProducerId FROM ProducerPay.dbo.SettlementLine WHERE RunId = @run;
    EXEC ProducerPay.rpt.usp_ProducerStatement @RunId = @run, @ProducerId = @prod, @ShowHistory = 1;
    INSERT #c VALUES (N'Producer statement with history from FrioDW', CONCAT(N'run ', @run, N', producer ', @prod), 'PASS');
END TRY BEGIN CATCH INSERT #c VALUES (N'Producer statement with history from FrioDW', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
/* Dispatch plan for this morning is here */
INSERT #c SELECT N'Dispatch plan for $(CutoverDate) on FRDSQL11', CAST(COUNT(*) AS nvarchar(10)) + N' routes', IIF(COUNT(*) > 0, 'PASS', 'FAIL') FROM FrioDW.dbo.DispatchPlan WHERE PlanDate = '$(CutoverDate)';
INSERT #c SELECT N'Agent jobs present, all disabled', CONCAT(COUNT(*), N' jobs, ', SUM(CAST(s.enabled AS int)), N' enabled'), IIF(SUM(CAST(s.enabled AS int)) = 0, 'PASS', 'FAIL') FROM msdb.dbo.sysjobs s JOIN DBAdmin.cr0117.Jobs j ON j.name = s.name COLLATE DATABASE_DEFAULT;
BEGIN TRY EXEC sys.sp_testlinkedserver N'FRDHR';  INSERT #c VALUES (N'Linked server FRDHR', N'answers', 'PASS');  END TRY BEGIN CATCH INSERT #c VALUES (N'Linked server FRDHR', LEFT(ERROR_MESSAGE(), 400), 'FAIL');  END CATCH;
BEGIN TRY EXEC sys.sp_testlinkedserver N'FRDEDI'; INSERT #c VALUES (N'Linked server FRDEDI', N'answers', 'PASS'); END TRY BEGIN CATCH INSERT #c VALUES (N'Linked server FRDEDI', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
BEGIN TRY EXEC sys.sp_testlinkedserver N'FRDLAB'; INSERT #c VALUES (N'Linked server FRDLAB', N'answers', 'PASS'); END TRY BEGIN CATCH INSERT #c VALUES (N'Linked server FRDLAB', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
SELECT * INTO ##cr0117_checks FROM #c;
GO
/* Bank details can be decrypted. Only counts are shown. */
USE ProducerPay;
BEGIN TRY
    OPEN SYMMETRIC KEY skBank DECRYPTION BY CERTIFICATE certBank;
    INSERT ##cr0117_checks SELECT N'Bank account numbers readable for the ACH file', CONCAT(SUM(CASE WHEN DecryptByKey(AccountNoEnc) IS NOT NULL THEN 1 ELSE 0 END), N' of ', COUNT(*)), IIF(SUM(CASE WHEN DecryptByKey(AccountNoEnc) IS NULL THEN 1 ELSE 0 END) = 0, 'PASS', 'FAIL') FROM dbo.ProducerBank WHERE AccountNoEnc IS NOT NULL;
    CLOSE SYMMETRIC KEY skBank;
END TRY BEGIN CATCH INSERT ##cr0117_checks VALUES (N'Bank account numbers readable for the ACH file', LEFT(ERROR_MESSAGE(), 400), 'FAIL'); END CATCH;
GO
SELECT * FROM ##cr0117_checks ORDER BY CASE Result WHEN 'FAIL' THEN 0 WHEN 'WARN' THEN 1 ELSE 2 END, Item;
IF EXISTS (SELECT 1 FROM ##cr0117_checks WHERE Result = 'FAIL') PRINT 'FAIL found. Correct it, or call decision point D4.'; ELSE PRINT 'All technical checks passed. Business owners may begin.';
DROP TABLE ##cr0117_checks;
GO
