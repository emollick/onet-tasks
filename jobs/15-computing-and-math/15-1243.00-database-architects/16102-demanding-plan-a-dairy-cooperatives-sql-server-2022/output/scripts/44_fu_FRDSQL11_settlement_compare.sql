/* ==============================================================================================
   44_fu_FRDSQL11_settlement_compare.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Monday 22 June 2026, 09:00. Also in rehearsals 3 and 4, and before any later change to ProducerPay
   Run by      T. Brooks, with B. Contreras
   Allow       about 45 minutes
   Purpose     Runs a TRIAL settlement for a month that has been paid and compares every line
               with the final run that was paid on the old server. Must show no difference.
               At compatibility level 160 rehearsal 2 paid 1,229 of 3,697 lines.
   Stop if     any line differs. Tell B. Contreras and N. Pruitt at once.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar PayPeriod "2026-05"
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

USE ProducerPay;
DECLARE @paid int = (SELECT MAX(RunId) FROM dbo.SettlementRun WHERE PayPeriod = '$(PayPeriod)' AND RunType = 'F' AND StatusCode = 'OK'), @trial int, @diff int;
IF @paid IS NULL THROW 51070, 'No final run for this month.', 1;
EXEC dbo.usp_BuildSettlement @PayPeriod = '$(PayPeriod)', @RunType = 'T', @RunId = @trial OUTPUT;
SELECT RunId, COUNT(*) AS Lines, COUNT(DISTINCT ProducerId) AS Producers, SUM(NetCwt) AS NetCwt, SUM(GrossPay) AS GrossPay FROM dbo.SettlementLine WHERE RunId IN (@paid, @trial) GROUP BY RunId;
SELECT * INTO #d FROM (
    (SELECT 'paid, not in trial' AS side, SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay FROM dbo.SettlementLine WHERE RunId = @paid
     EXCEPT SELECT 'paid, not in trial', SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay FROM dbo.SettlementLine WHERE RunId = @trial)
    UNION ALL
    (SELECT 'in trial, not paid', SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay FROM dbo.SettlementLine WHERE RunId = @trial
     EXCEPT SELECT 'in trial, not paid', SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay FROM dbo.SettlementLine WHERE RunId = @paid)) z;
SET @diff = @@ROWCOUNT;
SELECT TOP (200) * FROM #d ORDER BY SettlementTicketId, side;
EXEC dbo.usp_ReconcileTickets @PayPeriod = '$(PayPeriod)';      -- normally about a dozen hand tickets from Bovina
IF @diff = 0 PRINT 'EQUAL. The new server pays the same as the old one.'; ELSE THROW 51071, 'The trial differs from the paid run. ProducerPay must not be used for payments.', 1;
GO
