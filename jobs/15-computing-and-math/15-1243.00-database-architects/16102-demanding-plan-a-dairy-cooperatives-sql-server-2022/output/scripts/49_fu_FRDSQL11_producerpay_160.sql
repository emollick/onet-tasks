/* ==============================================================================================
   49_fu_FRDSQL11_producerpay_160.sql
   Change      CR-2026-0117, upgrade of FRDSQL01 to SQL Server 2022
   Run on      FRDSQL11  (SQLCMD mode, or sqlcmd.exe -E -i)
   When        Friday 18 September 2026, 18:00, and only if B. Contreras has signed the comparison on the test server
   Run by      T. Brooks. Checked by F. Luna, with B. Contreras
   Allow       about 1 hour
   Purpose     Corrects the settlement procedures and then raises ProducerPay from
               compatibility level 120 to 160. From level 130 SQL Server converts datetime to
               datetime2 exactly (.003 becomes .0033333), so WeighOutTime in the two
               databases is no longer equal and two thirds of the lines are lost. If the
               trial settlement differs, the script goes back to 120 by itself.
   Fill in     Nothing.
   ============================================================================================== */
:on error exit
:setvar NewServer "FRDSQL11"
:setvar PayPeriod "2026-08"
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
GO
CREATE OR ALTER PROCEDURE dbo.usp_ImportTickets @PayPeriod char(7)
AS
/* Runs daily 04:40 - job PPAY - Import tickets. Split loads are halved by route office after import.
   CR-2026-0117: times are compared as datetime, so the result does not depend on the compatibility level. */
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @from datetime = CAST(@PayPeriod + '-01' AS datetime);
INSERT dbo.SettlementTicket (PayPeriod, ProducerId, TruckNo, WeighOutTime, NetLb)
SELECT @PayPeriod, t.ProducerId, t.TruckNo, t.WeighOutTime, t.NetLb
FROM   MilkTrack.dbo.ScaleTicket t
WHERE  t.WeighOutTime >= @from AND t.WeighOutTime < DATEADD(MONTH, 1, @from) AND t.StatusCode = 'CL'
  AND  t.WeighOutTime > (SELECT CAST(ISNULL(MAX(LastWeighOut), '19000101') AS datetime) FROM dbo.ImportWatermark WHERE PayPeriod = @PayPeriod);
UPDATE dbo.ImportWatermark SET LastWeighOut = (SELECT MAX(WeighOutTime) FROM MilkTrack.dbo.ScaleTicket WHERE StatusCode = 'CL'), UpdatedAt = SYSDATETIME() WHERE PayPeriod = @PayPeriod;
GO
CREATE OR ALTER PROCEDURE dbo.usp_BuildSettlement @PayPeriod char(7), @RunType char(1), @RunId int OUTPUT   -- T trial, F final
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
INSERT dbo.SettlementRun (PayPeriod, RunType, StartedAt, StartedBy) VALUES (@PayPeriod, @RunType, SYSDATETIME(), SUSER_SNAME());
SET @RunId = SCOPE_IDENTITY();

INSERT dbo.SettlementLine (RunId, SettlementTicketId, ProducerId, NetCwt, ButterfatLb, ProteinLb, OtherSolidsLb, SccAdj, GrossPay)
SELECT @RunId, st.SettlementTicketId, st.ProducerId,
       st.NetLb * st.SplitPct / 10000.0,
       st.NetLb * st.SplitPct / 100.0 * fat.ResultValue / 100.0,
       st.NetLb * st.SplitPct / 100.0 * pro.ResultValue / 100.0,
       st.NetLb * st.SplitPct / 100.0 * oso.ResultValue / 100.0,
       (350.0 - scc.ResultValue) * pr.SccRate,
       st.NetLb * st.SplitPct / 100.0 * ( fat.ResultValue / 100.0 * pr.FatPrice + pro.ResultValue / 100.0 * pr.ProteinPrice + oso.ResultValue / 100.0 * pr.OtherSolidsPrice )
         + st.NetLb * st.SplitPct / 10000.0 * ( pr.ProducerPriceDiff + (350.0 - scc.ResultValue) * pr.SccRate )
FROM   dbo.SettlementTicket st
JOIN   MilkTrack.dbo.ScaleTicket t     ON t.TruckNo = st.TruckNo AND t.WeighOutTime = CAST(st.WeighOutTime AS datetime)      -- CR-2026-0117
JOIN   MilkTrack.dbo.ComponentTest fat ON fat.TicketId = t.TicketId AND fat.ProducerId = st.ProducerId AND fat.ComponentCode = 'FAT'
JOIN   MilkTrack.dbo.ComponentTest pro ON pro.TicketId = t.TicketId AND pro.ProducerId = st.ProducerId AND pro.ComponentCode = 'PRO'
JOIN   MilkTrack.dbo.ComponentTest oso ON oso.TicketId = t.TicketId AND oso.ProducerId = st.ProducerId AND oso.ComponentCode = 'OSO'
JOIN   MilkTrack.dbo.ComponentTest scc ON scc.TicketId = t.TicketId AND scc.ProducerId = st.ProducerId AND scc.ComponentCode = 'SCC'
JOIN   dbo.ComponentPrice pr           ON pr.PayPeriod = st.PayPeriod
WHERE  st.PayPeriod = @PayPeriod;

UPDATE dbo.SettlementRun SET FinishedAt = SYSDATETIME(), LineCount = @@ROWCOUNT, StatusCode = 'OK' WHERE RunId = @RunId;
GO
CREATE OR ALTER PROCEDURE dbo.usp_ReconcileTickets @PayPeriod char(7)
AS
/* Lists settlement tickets with no scale ticket. Normally a dozen or so, hand tickets from Bovina receiving point. */
SET NOCOUNT ON;
SELECT st.SettlementTicketId, st.ProducerId, st.TruckNo, st.WeighOutTime, st.NetLb
FROM   dbo.SettlementTicket st
WHERE  st.PayPeriod = @PayPeriod
  AND  NOT EXISTS (SELECT 1 FROM MilkTrack.dbo.ScaleTicket t WHERE t.TruckNo = st.TruckNo AND t.WeighOutTime = CAST(st.WeighOutTime AS datetime))      -- CR-2026-0117
ORDER  BY st.ProducerId, st.WeighOutTime;
GO
USE master;
ALTER DATABASE ProducerPay SET COMPATIBILITY_LEVEL = 160;
GO
USE ProducerPay;
DECLARE @paid int = (SELECT MAX(RunId) FROM dbo.SettlementRun WHERE PayPeriod = '$(PayPeriod)' AND RunType = 'F' AND StatusCode = 'OK'), @trial int, @bad int = 1, @why nvarchar(400) = N'';
BEGIN TRY
    EXEC dbo.usp_BuildSettlement @PayPeriod = '$(PayPeriod)', @RunType = 'T', @RunId = @trial OUTPUT;
    SELECT RunId, COUNT(*) AS Lines, SUM(GrossPay) AS GrossPay FROM dbo.SettlementLine WHERE RunId IN (@paid, @trial) GROUP BY RunId;
    SELECT @bad = COUNT(*) FROM dbo.SettlementLine a LEFT JOIN dbo.SettlementLine b ON b.RunId = @trial AND b.SettlementTicketId = a.SettlementTicketId
    WHERE a.RunId = @paid AND (b.RunId IS NULL OR a.GrossPay <> b.GrossPay OR a.NetCwt <> b.NetCwt);      -- paid, but missing or different in the trial
    SELECT @bad += COUNT(*) FROM dbo.SettlementLine b WHERE b.RunId = @trial AND NOT EXISTS (SELECT 1 FROM dbo.SettlementLine a WHERE a.RunId = @paid AND a.SettlementTicketId = b.SettlementTicketId);      -- in the trial, but never paid
END TRY
BEGIN CATCH SET @why = LEFT(ERROR_MESSAGE(), 400); IF @@TRANCOUNT > 0 ROLLBACK; END CATCH;
IF @bad > 0 OR @paid IS NULL
BEGIN
    ALTER DATABASE ProducerPay SET COMPATIBILITY_LEVEL = 120;
    RAISERROR('Trial settlement differs or failed. ProducerPay is back at 120. %s', 16, 1, @why);
END
ELSE PRINT 'EQUAL. ProducerPay stays at 160. Run script 42 daily until 22 September.';
GO
