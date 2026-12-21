/*
   Server      FRDSQL01
   Extract     Programmable objects, CR-2026-0117
   Scripted    2026-03-05 16:42 by FRD\fluna (scripted from sys.sql_modules, sys.assemblies, sys.tables)
   Included    master      logon / classifier functions
               DBAdmin     maintenance procedures
               MilkTrack   tables used by intake, Tier 1 procedures, rpt schema, frequently called procedures
               ProducerPay tables used by settlement, dbo and rpt schemas
               LotTrace    tables used by lot balance, Tier 1 procedures, triggers, rpt schema
               FrioDW      etl schema
   Permissions, extended properties and SET options omitted.
*/


/* ============================================================================
   DATABASE  master
   SQL Server 2016, compatibility level 130
   ============================================================================ */
USE [master];
GO

-- SQL_SCALAR_FUNCTION   dbo.fn_rg_classifier                        modify_date 2019-11-18
CREATE FUNCTION dbo.fn_rg_classifier() RETURNS sysname WITH SCHEMABINDING
AS
BEGIN
    DECLARE @g sysname = N'default';
    IF SUSER_SNAME() IN (N'FRD\svc_reports', N'FRD\svc_powerbi') SET @g = N'wgReporting';
    IF SUSER_SNAME() = N'FRD\svc_dwload'                          SET @g = N'wgLoad';
    RETURN @g;
END
GO


/* ============================================================================
   DATABASE  DBAdmin
   compatibility level 130
   ============================================================================ */
USE [DBAdmin];
GO

-- USER_TABLE            dbo.MaintIndexList                          modify_date 2018-02-06
CREATE TABLE dbo.MaintIndexList
( DatabaseName   sysname      NOT NULL,
  SchemaName     sysname      NOT NULL,
  TableName      sysname      NOT NULL,
  IndexName      sysname      NOT NULL,
  RebuildPct     tinyint      NOT NULL DEFAULT (30),
  ReorgPct       tinyint      NOT NULL DEFAULT (10),
  MaxDop         tinyint      NOT NULL DEFAULT (4),
  IsActive       bit          NOT NULL DEFAULT (1),
  CONSTRAINT PK_MaintIndexList PRIMARY KEY (DatabaseName, SchemaName, TableName, IndexName) );
GO

-- SQL_STORED_PROCEDURE  dbo.usp_IndexMaint                          modify_date 2021-08-30
CREATE PROCEDURE dbo.usp_IndexMaint
    @DatabaseName sysname,
    @MaxMinutes   int = 180
AS
/* Called nightly by job DBA - Index maintenance. FL 2021-08: max duration 1 min so label printing is not held up */
SET NOCOUNT ON;
DECLARE @sql nvarchar(max), @start datetime2(0) = SYSDATETIME(), @s sysname, @t sysname, @i sysname,
        @frag float, @rebuild tinyint, @reorg tinyint, @dop tinyint;
DECLARE c CURSOR LOCAL FAST_FORWARD FOR
    SELECT SchemaName, TableName, IndexName, RebuildPct, ReorgPct, MaxDop
    FROM   dbo.MaintIndexList WHERE DatabaseName = @DatabaseName AND IsActive = 1;
OPEN c;
FETCH NEXT FROM c INTO @s, @t, @i, @rebuild, @reorg, @dop;
WHILE @@FETCH_STATUS = 0 AND DATEDIFF(MINUTE, @start, SYSDATETIME()) < @MaxMinutes
BEGIN
    EXEC dbo.usp_GetFragmentation @DatabaseName, @s, @t, @i, @frag OUTPUT;
    SET @sql = NULL;
    IF @frag >= @rebuild
        SET @sql = N'ALTER INDEX ' + QUOTENAME(@i) + N' ON ' + QUOTENAME(@DatabaseName) + N'.' + QUOTENAME(@s) + N'.' + QUOTENAME(@t)
                 + N' REBUILD WITH (ONLINE = ON (WAIT_AT_LOW_PRIORITY (MAX_DURATION = 1 MINUTES, ABORT_AFTER_WAIT = SELF)),'
                 + N' SORT_IN_TEMPDB = ON, DATA_COMPRESSION = PAGE, MAXDOP = ' + CAST(@dop AS nvarchar(3)) + N');';
    ELSE IF @frag >= @reorg
        SET @sql = N'ALTER INDEX ' + QUOTENAME(@i) + N' ON ' + QUOTENAME(@DatabaseName) + N'.' + QUOTENAME(@s) + N'.' + QUOTENAME(@t) + N' REORGANIZE;';
    IF @sql IS NOT NULL
    BEGIN
        INSERT dbo.MaintLog (DatabaseName, IndexName, Frag, Command, StartTime) VALUES (@DatabaseName, @i, @frag, @sql, SYSDATETIME());
        EXEC sys.sp_executesql @sql;
        UPDATE dbo.MaintLog SET EndTime = SYSDATETIME() WHERE LogId = SCOPE_IDENTITY();
    END;
    FETCH NEXT FROM c INTO @s, @t, @i, @rebuild, @reorg, @dop;
END;
CLOSE c; DEALLOCATE c;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetFragmentation                    modify_date 2018-02-06
CREATE PROCEDURE dbo.usp_GetFragmentation
    @DatabaseName sysname, @SchemaName sysname, @TableName sysname, @IndexName sysname, @Frag float OUTPUT
AS
SET NOCOUNT ON;
DECLARE @sql nvarchar(max) = N'SELECT @f = MAX(p.avg_fragmentation_in_percent)
FROM ' + QUOTENAME(@DatabaseName) + N'.sys.indexes i
CROSS APPLY sys.dm_db_index_physical_stats(DB_ID(@d), i.object_id, i.index_id, NULL, ''LIMITED'') p
WHERE i.name = @i AND i.object_id = OBJECT_ID(QUOTENAME(@d) + N''.'' + QUOTENAME(@s) + N''.'' + QUOTENAME(@t));';
EXEC sys.sp_executesql @sql, N'@d sysname, @s sysname, @t sysname, @i sysname, @f float OUTPUT',
     @DatabaseName, @SchemaName, @TableName, @IndexName, @Frag OUTPUT;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_StatsMaint                          modify_date 2018-02-06
CREATE PROCEDURE dbo.usp_StatsMaint @DatabaseName sysname
AS
SET NOCOUNT ON;
DECLARE @sql nvarchar(max) = N'USE ' + QUOTENAME(@DatabaseName) + N'; EXEC sys.sp_updatestats;';
EXEC sys.sp_executesql @sql;
GO


/* ============================================================================
   DATABASE  MilkTrack
   compatibility level 110
   ============================================================================ */
USE [MilkTrack];
GO

-- USER_TABLE            dbo.ScaleTicket                             modify_date 2022-05-11
CREATE TABLE dbo.ScaleTicket
( TicketId        bigint IDENTITY(1,1) NOT NULL,
  TicketNo        char(11)       NOT NULL,
  HaulerId        int            NOT NULL,
  TruckNo         varchar(12)    NOT NULL,
  RouteId         int            NOT NULL,
  ProducerId      int            NOT NULL,
  WeighInTime     datetime       NOT NULL,
  WeighOutTime    datetime       NULL,
  GrossLb         int            NOT NULL,
  TareLb          int            NULL,
  NetLb           AS (GrossLb - TareLb) PERSISTED,
  TemperatureF    decimal(4,1)   NULL,
  SiloId          smallint       NULL,
  AntibioticResult char(1)       NULL,   -- N negative, P positive, I inhibited / retest
  StatusCode      char(2)        NOT NULL DEFAULT ('OP'),
  RawScaleString  varchar(200)   NULL,
  CONSTRAINT PK_ScaleTicket PRIMARY KEY CLUSTERED (TicketId) );
CREATE UNIQUE INDEX UX_ScaleTicket_No ON dbo.ScaleTicket (TicketNo);
CREATE INDEX IX_ScaleTicket_TruckOut ON dbo.ScaleTicket (TruckNo, WeighOutTime) INCLUDE (ProducerId, NetLb, SiloId, StatusCode);
GO

-- USER_TABLE            dbo.ComponentTest                           modify_date 2019-03-22
CREATE TABLE dbo.ComponentTest
( TestId bigint IDENTITY(1,1) NOT NULL CONSTRAINT PK_ComponentTest PRIMARY KEY,
  TicketId bigint NOT NULL, ProducerId int NOT NULL, ComponentCode char(3) NOT NULL,  -- FAT PRO OSO SCC
  ResultValue decimal(9,4) NOT NULL, TestedAt datetime NOT NULL, InstrumentId smallint NOT NULL );
GO

-- CLR_TABLE_VALUED_FUNCTIONdbo.fn_ParseScaleString                     modify_date 2017-06-14
CREATE FUNCTION dbo.fn_ParseScaleString (@raw nvarchar(200))
RETURNS TABLE (GrossLb int, TruckNo nvarchar(12), ScaleId int, StableFlag bit)
AS EXTERNAL NAME ScaleTicketParser.[FrioDraw.Scale.Parser].ParseIndicator;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_InsertScaleTicket                   modify_date 2022-05-11
CREATE PROCEDURE dbo.usp_InsertScaleTicket
    @RawScaleString varchar(200), @HaulerId int, @RouteId int, @ProducerId int, @TicketNo char(11) OUTPUT
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @GrossLb int, @TruckNo varchar(12), @Stable bit;
SELECT @GrossLb = GrossLb, @TruckNo = TruckNo, @Stable = StableFlag FROM dbo.fn_ParseScaleString(@RawScaleString);
IF @Stable = 0 OR @GrossLb IS NULL
    THROW 50110, 'Scale indicator not stable - reweigh', 1;
SET @TicketNo = 'R' + CONVERT(char(6), GETDATE(), 12) + RIGHT('000' + CAST(NEXT VALUE FOR dbo.sqTicket AS varchar(4)), 4);
INSERT dbo.ScaleTicket (TicketNo, HaulerId, TruckNo, RouteId, ProducerId, WeighInTime, GrossLb, RawScaleString)
VALUES (@TicketNo, @HaulerId, @TruckNo, @RouteId, @ProducerId, GETDATE(), @GrossLb, @RawScaleString);
GO

-- SQL_STORED_PROCEDURE  dbo.usp_AssignSilo                          modify_date 2023-01-19
CREATE PROCEDURE dbo.usp_AssignSilo @TicketId bigint, @SiloId smallint OUTPUT
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @lb int = (SELECT GrossLb - 26500 FROM dbo.ScaleTicket WHERE TicketId = @TicketId);
SELECT TOP (1) @SiloId = s.SiloId
FROM   dbo.Silo s
JOIN   dbo.SiloMovement mv ON mv.SiloId = s.SiloId AND mv.MovementTime >= s.LastCipTime
LEFT JOIN dbo.SiloHold h   ON h.SiloId = s.SiloId AND h.ReleasedAt IS NULL
WHERE  s.ProductCode = 'RAW' AND h.SiloId IS NULL AND s.LastCipTime > DATEADD(HOUR, -72, GETDATE())
GROUP  BY s.SiloId, s.CapacityLb
HAVING s.CapacityLb - SUM(mv.QtyLb) >= @lb
ORDER  BY s.CapacityLb - SUM(mv.QtyLb);
IF @SiloId IS NULL THROW 50121, 'No silo with sufficient headroom', 1;
UPDATE dbo.ScaleTicket SET SiloId = @SiloId, StatusCode = 'AS' WHERE TicketId = @TicketId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_TankerQueue                         modify_date 2021-10-04
CREATE PROCEDURE dbo.usp_TankerQueue @BayGroup char(1) = NULL
AS
SET NOCOUNT ON;
SELECT t.TicketNo, t.TruckNo, h.HaulerName, r.RouteCode, t.WeighInTime, DATEDIFF(MINUTE, t.WeighInTime, GETDATE()) AS WaitMin,
       t.AntibioticResult, t.SiloId, t.StatusCode
FROM   dbo.ScaleTicket t
JOIN   dbo.Hauler h ON h.HaulerId = t.HaulerId
JOIN   dbo.Route r  ON r.RouteId = t.RouteId
WHERE  t.StatusCode IN ('OP','AS','TS') AND t.WeighInTime > DATEADD(HOUR, -18, GETDATE())
  AND (@BayGroup IS NULL OR r.BayGroup = @BayGroup)
ORDER  BY t.WeighInTime;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetOpenTickets                      modify_date 2021-10-04
CREATE PROCEDURE dbo.usp_GetOpenTickets @HaulerId int = NULL
AS
SET NOCOUNT ON;
SELECT t.TicketId, t.TicketNo, t.TruckNo, p.ProducerName, t.GrossLb, t.TemperatureF, t.AntibioticResult
FROM   dbo.ScaleTicket t
JOIN   dbo.Producer p ON p.ProducerId = t.ProducerId
LEFT JOIN dbo.LabSample ls ON ls.TicketId = t.TicketId AND ls.SampleType = 'TK'
WHERE  t.WeighOutTime IS NULL AND (@HaulerId IS NULL OR t.HaulerId = @HaulerId)
ORDER  BY t.TicketId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_RecordAntibioticTest                modify_date 2020-07-30
CREATE PROCEDURE dbo.usp_RecordAntibioticTest @TicketId bigint, @Result char(1), @KitLot varchar(20), @TestedBy int
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
BEGIN TRAN;
    UPDATE dbo.ScaleTicket SET AntibioticResult = @Result, StatusCode = CASE @Result WHEN 'N' THEN 'TS' ELSE 'RJ' END WHERE TicketId = @TicketId;
    INSERT dbo.AntibioticTest (TicketId, Result, KitLot, TestedBy, TestedAt) VALUES (@TicketId, @Result, @KitLot, @TestedBy, GETDATE());
COMMIT;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_SiloLevels                          modify_date 2021-10-04
CREATE PROCEDURE dbo.usp_SiloLevels
AS
SET NOCOUNT ON;
SELECT s.SiloId, s.SiloName, s.ProductCode, s.CapacityLb, SUM(mv.QtyLb) AS OnHandLb, s.LastCipTime
FROM   dbo.Silo s
LEFT JOIN dbo.SiloMovement mv ON mv.SiloId = s.SiloId AND mv.MovementTime >= s.LastCipTime
WHERE  s.IsActive = 1
GROUP  BY s.SiloId, s.SiloName, s.ProductCode, s.CapacityLb, s.LastCipTime
ORDER  BY s.SiloId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetProducer                         modify_date 2016-04-09
CREATE PROCEDURE dbo.usp_GetProducer
    @ProducerId int
AS
SET NOCOUNT ON;
SELECT ProducerId,
       ProducerNo,
       ProducerName,
       PermitNo,
       County,
       StateCode,
       IsActive,
       StartDate
FROM   dbo.Producer
WHERE  ProducerId = @ProducerId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetHauler                           modify_date 2016-04-09
CREATE PROCEDURE dbo.usp_GetHauler
    @HaulerId int
AS
SET NOCOUNT ON;
SELECT HaulerId,
       HaulerName,
       DotNumber,
       Phone,
       IsActive
FROM   dbo.Hauler
WHERE  HaulerId = @HaulerId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetLabSample                        modify_date 2018-09-12
CREATE PROCEDURE dbo.usp_GetLabSample
    @SampleId bigint
AS
SET NOCOUNT ON;
SELECT SampleId,
       TicketId,
       SampleType,
       CollectedAt,
       BottleNo,
       InstrumentFileId
FROM   dbo.LabSample
WHERE  SampleId = @SampleId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_WashTagLookup                       modify_date 2018-09-12
CREATE PROCEDURE dbo.usp_WashTagLookup
    @TruckNo varchar(12)
AS
SET NOCOUNT ON;
SELECT WashTagId,
       TruckNo,
       WashedAt,
       WashStation,
       SealNo
FROM   dbo.WashTag
WHERE  TruckNo = @TruckNo
  AND  WashedAt > DATEADD(HOUR, -72, GETDATE());
GO

-- SQL_SCALAR_FUNCTION   dbo.fn_ComponentAvg                         modify_date 2016-04-09
CREATE FUNCTION dbo.fn_ComponentAvg (@ProducerId int, @Code char(3), @From datetime, @To datetime) RETURNS decimal(9,4)
AS
BEGIN
    DECLARE @v decimal(9,4);
    SELECT @v = AVG(ResultValue) FROM dbo.ComponentTest
    WHERE ProducerId = @ProducerId AND ComponentCode = @Code AND TestedAt >= @From AND TestedAt < @To;
    RETURN ISNULL(@v, 0);
END
GO

-- SQL_STORED_PROCEDURE  dbo.usp_ComponentAverages                   modify_date 2020-12-01
CREATE PROCEDURE dbo.usp_ComponentAverages @From datetime, @To datetime
AS
SET NOCOUNT ON;
SELECT p.ProducerId, p.ProducerNo, p.ProducerName,
       dbo.fn_ComponentAvg(p.ProducerId, 'FAT', @From, @To) AS Butterfat,
       dbo.fn_ComponentAvg(p.ProducerId, 'PRO', @From, @To) AS Protein,
       dbo.fn_ComponentAvg(p.ProducerId, 'OSO', @From, @To) AS OtherSolids,
       dbo.fn_ComponentAvg(p.ProducerId, 'SCC', @From, @To) AS SomaticCells
FROM   dbo.Producer p WHERE p.IsActive = 1;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_ShiftIntakeSummary                  modify_date 2022-02-17
CREATE PROCEDURE rpt.usp_ShiftIntakeSummary @From datetime, @To datetime
AS
SET NOCOUNT ON;
SELECT CAST(t.WeighInTime AS date) AS IntakeDate,
       CASE WHEN DATEPART(HOUR, t.WeighInTime) BETWEEN 6 AND 17 THEN 'D' ELSE 'N' END AS ShiftCode,
       COUNT(*) AS Loads, SUM(t.NetLb) AS NetLb, AVG(t.TemperatureF) AS AvgTempF,
       AVG(DATEDIFF(MINUTE, t.WeighInTime, t.WeighOutTime) * 1.0) AS AvgTurnMin,
       SUM(CASE WHEN t.StatusCode = 'RJ' THEN 1 ELSE 0 END) AS Rejected
FROM   dbo.ScaleTicket t
WHERE  t.WeighInTime >= @From AND t.WeighInTime < @To
GROUP  BY CAST(t.WeighInTime AS date), CASE WHEN DATEPART(HOUR, t.WeighInTime) BETWEEN 6 AND 17 THEN 'D' ELSE 'N' END
ORDER  BY IntakeDate, ShiftCode;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_IntakeVsForecast                    modify_date 2023-06-06
CREATE PROCEDURE rpt.usp_IntakeVsForecast @WeekStart date
AS
SET NOCOUNT ON;
SELECT f.ForecastDate, f.ForecastLb, x.ActualLb, x.ActualLb - f.ForecastLb AS VarianceLb
FROM   FrioDW.dbo.FactMilkForecast f
LEFT JOIN ( SELECT CAST(WeighInTime AS date) AS d, SUM(NetLb) AS ActualLb FROM dbo.ScaleTicket
            WHERE WeighInTime >= @WeekStart AND WeighInTime < DATEADD(DAY, 7, @WeekStart) GROUP BY CAST(WeighInTime AS date) ) x ON x.d = f.ForecastDate
WHERE  f.ForecastDate >= @WeekStart AND f.ForecastDate < DATEADD(DAY, 7, @WeekStart)
ORDER  BY f.ForecastDate;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_RejectedLoads12Mo                   modify_date 2020-07-30
CREATE PROCEDURE rpt.usp_RejectedLoads12Mo
AS
SET NOCOUNT ON;
SELECT p.ProducerNo, p.ProducerName, COUNT(*) AS Loads, SUM(CASE WHEN t.StatusCode='RJ' THEN 1 ELSE 0 END) AS Rejected, SUM(CASE WHEN t.StatusCode='RJ' THEN t.NetLb ELSE 0 END) AS RejectedLb
FROM   dbo.ScaleTicket t JOIN dbo.Producer p ON p.ProducerId = t.ProducerId
WHERE  t.WeighInTime >= DATEADD(MONTH, -12, GETDATE())
GROUP  BY p.ProducerNo, p.ProducerName HAVING SUM(CASE WHEN t.StatusCode='RJ' THEN 1 ELSE 0 END) > 0;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_HaulerScorecard                     modify_date 2021-03-15
CREATE PROCEDURE rpt.usp_HaulerScorecard @Month date
AS
SET NOCOUNT ON;
SELECT h.HaulerName, COUNT(*) AS Loads, AVG(t.TemperatureF) AS AvgTempF, MAX(t.TemperatureF) AS MaxTempF,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY DATEDIFF(MINUTE, t.WeighInTime, t.WeighOutTime)) OVER (PARTITION BY h.HaulerName) AS MedianTurnMin
INTO   #s
FROM   dbo.ScaleTicket t JOIN dbo.Hauler h ON h.HaulerId = t.HaulerId
WHERE  t.WeighInTime >= @Month AND t.WeighInTime < DATEADD(MONTH, 1, @Month)
GROUP  BY h.HaulerName, t.WeighInTime, t.WeighOutTime;
SELECT HaulerName, SUM(Loads) AS Loads, AVG(AvgTempF) AS AvgTempF, MAX(MaxTempF) AS MaxTempF, MAX(MedianTurnMin) AS MedianTurnMin FROM #s GROUP BY HaulerName;
GO


/* ============================================================================
   DATABASE  ProducerPay
   compatibility level 120, TDE
   ============================================================================ */
USE [ProducerPay];
GO

-- USER_TABLE            dbo.SettlementTicket                        modify_date 2020-10-26
CREATE TABLE dbo.SettlementTicket
( SettlementTicketId bigint IDENTITY(1,1) NOT NULL,
  PayPeriod       char(7)        NOT NULL,          -- yyyy-mm
  ProducerId      int            NOT NULL,
  TruckNo         varchar(12)    NOT NULL,
  WeighOutTime    datetime2(7)   NOT NULL,
  NetLb           int            NOT NULL,
  SplitPct        decimal(5,2)   NOT NULL DEFAULT (100),
  AssignedTo      int            NULL,
  ImportedAt      datetime2(0)   NOT NULL DEFAULT (SYSDATETIME()),
  CONSTRAINT PK_SettlementTicket PRIMARY KEY CLUSTERED (PayPeriod, SettlementTicketId) );
CREATE INDEX IX_SettlementTicket_Truck ON dbo.SettlementTicket (TruckNo, WeighOutTime);
GO

-- USER_TABLE            dbo.SettlementLine                          modify_date 2020-10-26
CREATE TABLE dbo.SettlementLine
( RunId int NOT NULL, SettlementTicketId bigint NOT NULL, ProducerId int NOT NULL, NetCwt decimal(12,4) NOT NULL,
  ButterfatLb decimal(12,4) NOT NULL, ProteinLb decimal(12,4) NOT NULL, OtherSolidsLb decimal(12,4) NOT NULL,
  SccAdj decimal(9,5) NOT NULL, GrossPay money NOT NULL,
  CONSTRAINT PK_SettlementLine PRIMARY KEY (RunId, SettlementTicketId) );
GO

-- SQL_STORED_PROCEDURE  dbo.usp_ImportTickets                       modify_date 2020-10-26
CREATE PROCEDURE dbo.usp_ImportTickets @PayPeriod char(7)
AS
/* Runs daily 04:40 - job PPAY - Import tickets. Split loads are halved by route office after import. */
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @from datetime = CAST(@PayPeriod + '-01' AS datetime);
INSERT dbo.SettlementTicket (PayPeriod, ProducerId, TruckNo, WeighOutTime, NetLb)
SELECT @PayPeriod, t.ProducerId, t.TruckNo, t.WeighOutTime, t.NetLb
FROM   MilkTrack.dbo.ScaleTicket t
WHERE  t.WeighOutTime >= @from AND t.WeighOutTime < DATEADD(MONTH, 1, @from) AND t.StatusCode = 'CL'
  AND  t.WeighOutTime > (SELECT ISNULL(MAX(LastWeighOut), '19000101') FROM dbo.ImportWatermark WHERE PayPeriod = @PayPeriod);
UPDATE dbo.ImportWatermark SET LastWeighOut = (SELECT MAX(WeighOutTime) FROM MilkTrack.dbo.ScaleTicket WHERE StatusCode = 'CL'), UpdatedAt = SYSDATETIME() WHERE PayPeriod = @PayPeriod;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_BuildSettlement                     modify_date 2023-11-08
CREATE PROCEDURE dbo.usp_BuildSettlement @PayPeriod char(7), @RunType char(1), @RunId int OUTPUT   -- T trial, F final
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
JOIN   MilkTrack.dbo.ScaleTicket t     ON t.TruckNo = st.TruckNo AND t.WeighOutTime = st.WeighOutTime
JOIN   MilkTrack.dbo.ComponentTest fat ON fat.TicketId = t.TicketId AND fat.ProducerId = st.ProducerId AND fat.ComponentCode = 'FAT'
JOIN   MilkTrack.dbo.ComponentTest pro ON pro.TicketId = t.TicketId AND pro.ProducerId = st.ProducerId AND pro.ComponentCode = 'PRO'
JOIN   MilkTrack.dbo.ComponentTest oso ON oso.TicketId = t.TicketId AND oso.ProducerId = st.ProducerId AND oso.ComponentCode = 'OSO'
JOIN   MilkTrack.dbo.ComponentTest scc ON scc.TicketId = t.TicketId AND scc.ProducerId = st.ProducerId AND scc.ComponentCode = 'SCC'
JOIN   dbo.ComponentPrice pr           ON pr.PayPeriod = st.PayPeriod
WHERE  st.PayPeriod = @PayPeriod;

UPDATE dbo.SettlementRun SET FinishedAt = SYSDATETIME(), LineCount = @@ROWCOUNT, StatusCode = 'OK' WHERE RunId = @RunId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_ReconcileTickets                    modify_date 2023-11-08
CREATE PROCEDURE dbo.usp_ReconcileTickets @PayPeriod char(7)
AS
/* Lists settlement tickets with no scale ticket. Normally a dozen or so, hand tickets from Bovina receiving point. */
SET NOCOUNT ON;
SELECT st.SettlementTicketId, st.ProducerId, st.TruckNo, st.WeighOutTime, st.NetLb
FROM   dbo.SettlementTicket st
WHERE  st.PayPeriod = @PayPeriod
  AND  NOT EXISTS (SELECT 1 FROM MilkTrack.dbo.ScaleTicket t WHERE t.TruckNo = st.TruckNo AND t.WeighOutTime = st.WeighOutTime)
ORDER  BY st.ProducerId, st.WeighOutTime;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_PostAdvance                         modify_date 2021-04-19
CREATE PROCEDURE dbo.usp_PostAdvance @PayPeriod char(7), @RatePerCwt decimal(7,4)
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
INSERT dbo.ProducerLedger (ProducerId, PayPeriod, EntryType, Amount, PostedAt)
SELECT st.ProducerId, @PayPeriod, 'ADV', SUM(st.NetLb * st.SplitPct / 10000.0) * @RatePerCwt, SYSDATETIME()
FROM   dbo.SettlementTicket st
WHERE  st.PayPeriod = @PayPeriod AND st.WeighOutTime < DATEADD(DAY, 15, CAST(@PayPeriod + '-01' AS date))
GROUP  BY st.ProducerId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_ApplyDeductions                     modify_date 2022-01-05
CREATE PROCEDURE dbo.usp_ApplyDeductions @RunId int
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
INSERT dbo.SettlementDeduction (RunId, ProducerId, DeductionCode, Amount)
SELECT @RunId, s.ProducerId, d.DeductionCode,
       CASE d.Basis WHEN 'CWT' THEN s.Cwt * d.Rate WHEN 'PCT' THEN s.Gross * d.Rate / 100.0 ELSE d.Rate END
FROM ( SELECT ProducerId, SUM(NetCwt) AS Cwt, SUM(GrossPay) AS Gross FROM dbo.SettlementLine WHERE RunId = @RunId GROUP BY ProducerId ) s
JOIN   dbo.ProducerDeduction d ON d.ProducerId = s.ProducerId AND d.IsActive = 1;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_ExportAch                           modify_date 2022-01-05
CREATE PROCEDURE dbo.usp_ExportAch @RunId int
AS
SET NOCOUNT ON;
OPEN SYMMETRIC KEY skBank DECRYPTION BY CERTIFICATE certBank;
SELECT b.RoutingNo, CAST(DecryptByKey(b.AccountNoEnc) AS varchar(20)) AS AccountNo, n.NetPay, p.ProducerNo
FROM   dbo.vwNetPay n JOIN dbo.ProducerBank b ON b.ProducerId = n.ProducerId JOIN dbo.Producer p ON p.ProducerId = n.ProducerId
WHERE  n.RunId = @RunId AND n.NetPay > 0;
CLOSE SYMMETRIC KEY skBank;
GO

-- VIEW                  dbo.vw_ProducerQuality13Mo                  modify_date 2022-08-23
CREATE VIEW dbo.vw_ProducerQuality13Mo
AS
SELECT dp.ProducerId, d.CalendarMonth, AVG(f.Butterfat) AS Butterfat, AVG(f.Protein) AS Protein, AVG(f.SomaticCells) AS SomaticCells
FROM   FrioDW.dbo.FactComponentTest f
JOIN   FrioDW.dbo.DimProducer dp ON dp.ProducerKey = f.ProducerKey
JOIN   FrioDW.dbo.DimDate d      ON d.DateKey = f.DateKey
WHERE  d.CalendarDate >= DATEADD(MONTH, -13, CAST(GETDATE() AS date))
GROUP  BY dp.ProducerId, d.CalendarMonth;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetProducerBalance                  modify_date 2019-05-14
CREATE PROCEDURE dbo.usp_GetProducerBalance
    @ProducerId int
AS
SET NOCOUNT ON;
SELECT ProducerId,
       PayPeriod,
       AdvanceAmt,
       FinalAmt,
       DeductionAmt,
       BalanceAmt
FROM   dbo.vwProducerBalance
WHERE  ProducerId = @ProducerId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_AssignmentHolders                   modify_date 2019-05-14
CREATE PROCEDURE dbo.usp_AssignmentHolders @PayPeriod char(7)
AS
SET NOCOUNT ON;
SELECT a.HolderName, a.ProducerId, a.Priority, a.MaxAmount, a.RatePerCwt FROM dbo.Assignment a
WHERE  a.EffectiveFrom <= CAST(@PayPeriod + '-01' AS date) AND (a.EffectiveTo IS NULL OR a.EffectiveTo >= CAST(@PayPeriod + '-01' AS date))
ORDER  BY a.ProducerId, a.Priority;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_DeductionRegister                   modify_date 2022-01-05
CREATE PROCEDURE rpt.usp_DeductionRegister @From char(7), @To char(7)
AS
SET NOCOUNT ON;
SELECT r.PayPeriod, d.DeductionCode, c.Description, COUNT(DISTINCT d.ProducerId) AS Producers, SUM(d.Amount) AS Amount
FROM   dbo.SettlementDeduction d
JOIN   dbo.SettlementRun r ON r.RunId = d.RunId AND r.RunType = 'F'
JOIN   dbo.DeductionCode c ON c.DeductionCode = d.DeductionCode
WHERE  r.PayPeriod BETWEEN @From AND @To
GROUP  BY r.PayPeriod, d.DeductionCode, c.Description ORDER BY r.PayPeriod, d.DeductionCode;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_ProducerStatement                   modify_date 2024-02-13
CREATE PROCEDURE rpt.usp_ProducerStatement @RunId int, @ProducerId int, @ShowHistory bit = 1
AS
/* Printed statement mailed with the final settlement. @ShowHistory adds the quality graph. */
SET NOCOUNT ON;
DECLARE @sql nvarchar(max) = N'
SELECT l.ProducerId, SUM(l.NetCwt) AS Cwt, SUM(l.ButterfatLb) AS FatLb, SUM(l.ProteinLb) AS ProLb, SUM(l.OtherSolidsLb) AS OsLb, SUM(l.GrossPay) AS Gross
FROM dbo.SettlementLine l WHERE l.RunId = @r AND l.ProducerId = @p GROUP BY l.ProducerId;';
IF @ShowHistory = 1
    SET @sql += N'
SELECT CalendarMonth, Butterfat, Protein, SomaticCells, HerdRank FROM ' + QUOTENAME(dbo.fn_Setting(N'HistoryDb')) + N'.rpt.vwProducerRank WHERE ProducerId = @p ORDER BY CalendarMonth;';
EXEC sys.sp_executesql @sql, N'@r int, @p int', @RunId, @ProducerId;
GO

-- SQL_SCALAR_FUNCTION   dbo.fn_Setting                              modify_date 2019-05-14
CREATE FUNCTION dbo.fn_Setting (@Name nvarchar(60)) RETURNS nvarchar(400)
AS
BEGIN
    RETURN (SELECT SettingValue FROM dbo.AppSetting WHERE SettingName = @Name);
END
GO

-- USER_TABLE            dbo.AppSetting (data)                       modify_date 2024-02-13
/* 9 rows
   SettingName         SettingValue
   ------------------  ------------------------------------------
   AchFileShare        \\frdfs02\ach\out
   AdvanceCutoffDay    15
   HistoryDb           FrioDW
   OrderNo             126
   PayrollContact      producerpay@friodrawdairy.coop
   PrintQueue          \\frdprt01\PPAY-CHK
   StatementLogo       \\frdfs02\brand\statement.png
   TrialLabel          TRIAL - NOT FOR PAYMENT
   ZeroPayHold         1
*/
GO


/* ============================================================================
   DATABASE  LotTrace
   compatibility level 130
   ============================================================================ */
USE [LotTrace];
GO

-- USER_TABLE            dbo.InventoryMovement                       modify_date 2021-06-02
CREATE TABLE dbo.InventoryMovement
( MovementId bigint IDENTITY(1,1) NOT NULL, LotId bigint NOT NULL, LocationId int NOT NULL, MovementType char(2) NOT NULL,
  QtyLb decimal(14,3) NOT NULL, Cases int NOT NULL, MovedAt datetime2(3) NOT NULL, MovedBy int NOT NULL, SourceRef varchar(40) NULL,
  CONSTRAINT PK_InventoryMovement PRIMARY KEY CLUSTERED (MovedAt, MovementId) ON psMonth (MovedAt) );
GO

-- VIEW                  dbo.vwLotBalance                            modify_date 2021-06-02
CREATE VIEW dbo.vwLotBalance WITH SCHEMABINDING
AS
SELECT LotId, LocationId, SUM(QtyLb) AS QtyLb, SUM(Cases) AS Cases, COUNT_BIG(*) AS MovementCount
FROM   dbo.InventoryMovement
GROUP  BY LotId, LocationId;
GO
CREATE UNIQUE CLUSTERED INDEX UCX_vwLotBalance ON dbo.vwLotBalance (LotId, LocationId) WITH (DATA_COMPRESSION = PAGE);
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetLotBalance                       modify_date 2021-06-02
CREATE PROCEDURE dbo.usp_GetLotBalance @LotId bigint
AS
/* Called by every handheld scan */
SET NOCOUNT ON;
SELECT b.LocationId, b.QtyLb, b.Cases
FROM   dbo.vwLotBalance b
WHERE  b.LotId = @LotId AND b.Cases <> 0;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_ReleaseLot                          modify_date 2023-04-27
CREATE PROCEDURE dbo.usp_ReleaseLot @LotId bigint, @ReleasedBy int
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @cases int;
IF EXISTS (SELECT 1 FROM dbo.LotHold WHERE LotId = @LotId AND ClearedAt IS NULL)
    THROW 50210, 'Lot is on hold', 1;
SELECT @cases = SUM(b.Cases) FROM dbo.vwLotBalance b WHERE b.LotId = @LotId;
IF ISNULL(@cases, 0) = 0 THROW 50211, 'Lot has no balance', 1;
UPDATE dbo.Lot SET StatusCode = 'RL', ReleasedAt = SYSDATETIME(), ReleasedBy = @ReleasedBy, ReleasedCases = @cases WHERE LotId = @LotId;
GO

-- SQL_SCALAR_FUNCTION   dbo.fn_ShelfLifeDays                        modify_date 2018-03-01
CREATE FUNCTION dbo.fn_ShelfLifeDays (@ItemId int, @CustomerId int) RETURNS int
AS
BEGIN
    DECLARE @d int;
    SELECT @d = ShelfDays FROM dbo.CustomerShelfLife WHERE ItemId = @ItemId AND CustomerId = @CustomerId;
    IF @d IS NULL SELECT @d = ShelfDays FROM dbo.Item WHERE ItemId = @ItemId;
    RETURN @d;
END
GO

-- SQL_STORED_PROCEDURE  dbo.usp_PrintCaseLabel                      modify_date 2022-11-29
CREATE PROCEDURE dbo.usp_PrintCaseLabel @LotId bigint, @CustomerId int, @LineId smallint
AS
SET NOCOUNT ON;
SELECT i.ItemCode, i.LabelText, i.GTIN, l.LotCode, l.MadeOn,
       DATEADD(DAY, dbo.fn_ShelfLifeDays(i.ItemId, @CustomerId), l.MadeOn) AS BestBy, pl.PrinterName
FROM   dbo.Lot l JOIN dbo.Item i ON i.ItemId = l.ItemId JOIN dbo.PackLine pl ON pl.LineId = @LineId
WHERE  l.LotId = @LotId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_RecordMakeStep                      modify_date 2021-12-07
CREATE PROCEDURE dbo.usp_RecordMakeStep @VatId int, @StepCode char(4), @Value decimal(9,3), @OperatorId int
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
INSERT dbo.MakeStep (VatId, StepCode, StepValue, OperatorId, RecordedAt) VALUES (@VatId, @StepCode, @Value, @OperatorId, SYSDATETIME());
IF @StepCode = 'FILL'
    INSERT dbo.SiloDraw (VatId, SiloId, QtyLb, DrawnAt) SELECT @VatId, v.SiloId, @Value, SYSDATETIME() FROM dbo.Vat v WHERE v.VatId = @VatId;
GO

-- SQL_TRIGGER           dbo.trg_SiloDraw_ai                         modify_date 2021-12-07
CREATE TRIGGER dbo.trg_SiloDraw_ai ON dbo.SiloDraw AFTER INSERT
AS
SET NOCOUNT ON;
INSERT MilkTrack.dbo.SiloMovement (SiloId, MovementTime, QtyLb, SourceCode, SourceId)
SELECT i.SiloId, i.DrawnAt, -i.QtyLb, 'VAT', i.SiloDrawId FROM inserted i;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_TraceForward                        modify_date 2024-06-18
CREATE PROCEDURE dbo.usp_TraceForward @TicketNo char(11)
AS
/* Milk load -> silo -> vat -> lot -> shipment. Used for mock recall, two-hour target. */
SET NOCOUNT ON;
DECLARE @Vats TABLE (VatId int PRIMARY KEY, SiloId smallint, FilledAt datetime2(3));
INSERT @Vats
SELECT DISTINCT d.VatId, d.SiloId, d.DrawnAt
FROM   MilkTrack.dbo.ScaleTicket t
JOIN   dbo.SiloDraw d ON d.SiloId = t.SiloId AND d.DrawnAt >= t.WeighInTime AND d.DrawnAt < DATEADD(HOUR, 72, t.WeighInTime)
WHERE  t.TicketNo = @TicketNo;
SELECT l.LotCode, i.ItemCode, s.ShipmentNo, s.CustomerId, s.ShippedAt, sl.Cases, dbo.fn_ShelfLifeDays(l.ItemId, s.CustomerId) AS ShelfDays
FROM   @Vats v
JOIN   dbo.LotVat lv ON lv.VatId = v.VatId
JOIN   dbo.Lot l     ON l.LotId = lv.LotId
JOIN   dbo.Item i    ON i.ItemId = l.ItemId
LEFT JOIN dbo.ShipmentLine sl ON sl.LotId = l.LotId
LEFT JOIN dbo.Shipment s      ON s.ShipmentId = sl.ShipmentId
ORDER  BY l.LotCode, s.ShippedAt;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_TraceBack                           modify_date 2024-06-18
CREATE PROCEDURE dbo.usp_TraceBack @LotCode varchar(20)
AS
SET NOCOUNT ON;
SELECT l.LotCode, lv.VatId, d.SiloId, t.TicketNo, t.ProducerId, t.TruckNo, t.WeighInTime, t.AntibioticResult
FROM   dbo.Lot l
JOIN   dbo.LotVat lv  ON lv.LotId = l.LotId
JOIN   dbo.SiloDraw d ON d.VatId = lv.VatId
JOIN   MilkTrack.dbo.ScaleTicket t ON t.SiloId = d.SiloId AND t.WeighInTime <= d.DrawnAt AND t.WeighInTime > DATEADD(HOUR, -72, d.DrawnAt)
WHERE  l.LotCode = @LotCode
ORDER  BY lv.VatId, t.WeighInTime;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetVat                              modify_date 2018-03-01
CREATE PROCEDURE dbo.usp_GetVat
    @VatId int
AS
SET NOCOUNT ON;
SELECT VatId,
       VatNo,
       SiloId,
       FilledAt,
       CultureLot,
       RennetLot,
       StatusCode
FROM   dbo.Vat
WHERE  VatId = @VatId;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_GetPallet                           modify_date 2018-03-01
CREATE PROCEDURE dbo.usp_GetPallet
    @Sscc char(18)
AS
SET NOCOUNT ON;
SELECT PalletId,
       Sscc,
       LotId,
       Cases,
       LocationId,
       StretchWrapAt
FROM   dbo.Pallet
WHERE  Sscc = @Sscc;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_MovePallet                          modify_date 2020-09-15
CREATE PROCEDURE dbo.usp_MovePallet @Sscc char(18), @ToLocationId int, @MovedBy int
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
BEGIN TRAN;
    DECLARE @LotId bigint, @From int, @Cases int, @Lb decimal(14,3);
    SELECT @LotId = LotId, @From = LocationId, @Cases = Cases, @Lb = NetLb FROM dbo.Pallet WITH (UPDLOCK) WHERE Sscc = @Sscc;
    INSERT dbo.InventoryMovement (LotId, LocationId, MovementType, QtyLb, Cases, MovedAt, MovedBy, SourceRef)
    VALUES (@LotId, @From, 'TO', -@Lb, -@Cases, SYSDATETIME(), @MovedBy, @Sscc), (@LotId, @ToLocationId, 'TI', @Lb, @Cases, SYSDATETIME(), @MovedBy, @Sscc);
    UPDATE dbo.Pallet SET LocationId = @ToLocationId WHERE Sscc = @Sscc;
COMMIT;
GO

-- SQL_STORED_PROCEDURE  dbo.usp_AllocatePallets                     modify_date 2023-02-02
CREATE PROCEDURE dbo.usp_AllocatePallets @ShipmentId int
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @need TABLE (ItemId int PRIMARY KEY, Cases int NOT NULL);
INSERT @need SELECT ItemId, SUM(CasesOrdered) FROM dbo.ShipmentOrder WHERE ShipmentId = @ShipmentId GROUP BY ItemId;
INSERT dbo.PalletAllocation (ShipmentId, PalletId)
SELECT @ShipmentId, q.PalletId
FROM ( SELECT p.PalletId, n.Cases AS Need, SUM(p.Cases) OVER (PARTITION BY l.ItemId ORDER BY l.MadeOn, p.PalletId ROWS UNBOUNDED PRECEDING) - p.Cases AS Before
       FROM @need n JOIN dbo.Lot l ON l.ItemId = n.ItemId AND l.StatusCode = 'RL' JOIN dbo.Pallet p ON p.LotId = l.LotId
       WHERE NOT EXISTS (SELECT 1 FROM dbo.PalletAllocation a WHERE a.PalletId = p.PalletId) ) q
WHERE  q.Before < q.Need;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_InventoryByAge                      modify_date 2021-06-02
CREATE PROCEDURE rpt.usp_InventoryByAge @AsOf date
AS
SET NOCOUNT ON;
SELECT i.ItemCode, DATEDIFF(DAY, l.MadeOn, @AsOf) / 30 AS AgeMonths, SUM(b.Cases) AS Cases, SUM(b.QtyLb) AS QtyLb
FROM   dbo.vwLotBalance b WITH (NOEXPAND)
JOIN   dbo.Lot l ON l.LotId = b.LotId JOIN dbo.Item i ON i.ItemId = l.ItemId
WHERE  b.Cases > 0 GROUP BY i.ItemCode, DATEDIFF(DAY, l.MadeOn, @AsOf) / 30;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_YieldByVat                          modify_date 2022-03-09
CREATE PROCEDURE rpt.usp_YieldByVat @From date, @To date
AS
SET NOCOUNT ON;
SELECT v.VatId, v.VatNo, SUM(d.QtyLb) AS MilkLb, o.CheeseLb, o.CheeseLb * 100.0 / NULLIF(SUM(d.QtyLb), 0) AS YieldPct
FROM   dbo.Vat v JOIN dbo.SiloDraw d ON d.VatId = v.VatId
CROSS APPLY (SELECT SUM(lv.NetLb) AS CheeseLb FROM dbo.LotVat lv WHERE lv.VatId = v.VatId) o
WHERE  v.FilledAt >= @From AND v.FilledAt < @To GROUP BY v.VatId, v.VatNo, o.CheeseLb;
GO

-- SQL_STORED_PROCEDURE  rpt.usp_HoldAging                           modify_date 2022-03-09
CREATE PROCEDURE rpt.usp_HoldAging
AS
SET NOCOUNT ON;
SELECT h.HoldReason, COUNT(*) AS Lots, SUM(b.Cases) AS Cases, MAX(DATEDIFF(DAY, h.PlacedAt, SYSDATETIME())) AS OldestDays
FROM   dbo.LotHold h JOIN dbo.vwLotBalance b ON b.LotId = h.LotId
WHERE  h.ClearedAt IS NULL GROUP BY h.HoldReason;
GO


/* ============================================================================
   DATABASE  FrioDW
   compatibility level 130
   ============================================================================ */
USE [FrioDW];
GO

-- SQL_STORED_PROCEDURE  etl.usp_LoadDimProducer                     modify_date 2021-01-27
CREATE PROCEDURE etl.usp_LoadDimProducer
AS
SET NOCOUNT ON;
MERGE dbo.DimProducer AS d
USING (SELECT ProducerId, ProducerNo, ProducerName, StateCode, PayClass, IsActive FROM ProducerPay.dbo.Producer) AS s ON s.ProducerId = d.ProducerId
WHEN MATCHED AND (d.ProducerName <> s.ProducerName OR d.PayClass <> s.PayClass OR d.IsActive <> s.IsActive)
     THEN UPDATE SET ProducerName = s.ProducerName, PayClass = s.PayClass, IsActive = s.IsActive, UpdatedAt = SYSDATETIME()
WHEN NOT MATCHED THEN INSERT (ProducerId, ProducerNo, ProducerName, StateCode, PayClass, IsActive) VALUES (s.ProducerId, s.ProducerNo, s.ProducerName, s.StateCode, s.PayClass, s.IsActive);
GO

-- SQL_STORED_PROCEDURE  etl.usp_LoadDimLot                          modify_date 2021-01-27
CREATE PROCEDURE etl.usp_LoadDimLot
AS
SET NOCOUNT ON;
INSERT dbo.DimLot (LotId, LotCode, ItemCode, MadeOn, StatusCode)
SELECT l.LotId, l.LotCode, i.ItemCode, l.MadeOn, l.StatusCode FROM LotTrace.dbo.Lot l JOIN LotTrace.dbo.Item i ON i.ItemId = l.ItemId
WHERE  NOT EXISTS (SELECT 1 FROM dbo.DimLot d WHERE d.LotId = l.LotId);
GO

-- SQL_STORED_PROCEDURE  etl.usp_LoadFactIntake                      modify_date 2021-01-27
CREATE PROCEDURE etl.usp_LoadFactIntake @LoadDate date
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DELETE dbo.FactIntake WHERE DateKey = CONVERT(int, CONVERT(char(8), @LoadDate, 112));
SELECT SiloId, SUM(QtyLb) AS Lb INTO #silo FROM dbo.FactSiloReading WHERE ReadDate BETWEEN DATEADD(DAY, -400, @LoadDate) AND @LoadDate GROUP BY SiloId;
INSERT dbo.FactIntake (DateKey, TicketNo, ProducerKey, HaulerKey, RouteKey, SiloId, NetLb, TemperatureF, TurnMinutes)
SELECT CONVERT(int, CONVERT(char(8), t.WeighInTime, 112)), t.TicketNo, p.ProducerKey, t.HaulerId, t.RouteId, t.SiloId, t.NetLb, t.TemperatureF, DATEDIFF(MINUTE, t.WeighInTime, t.WeighOutTime)
FROM   MilkTrack.dbo.ScaleTicket t JOIN dbo.DimProducer p ON p.ProducerId = t.ProducerId LEFT JOIN #silo s ON s.SiloId = t.SiloId
WHERE  t.WeighInTime >= @LoadDate AND t.WeighInTime < DATEADD(DAY, 1, @LoadDate);
GO

-- SQL_STORED_PROCEDURE  etl.usp_LoadFactComponentTest               modify_date 2021-01-27
CREATE PROCEDURE etl.usp_LoadFactComponentTest @LoadDate date
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
INSERT dbo.FactComponentTest (DateKey, ProducerKey, TicketNo, Butterfat, Protein, OtherSolids, SomaticCells)
SELECT CONVERT(int, CONVERT(char(8), x.TestedAt, 112)), p.ProducerKey, x.TicketNo, x.FAT, x.PRO, x.OSO, x.SCC
FROM ( SELECT c.ProducerId, t.TicketNo, c.TestedAt, c.ComponentCode, c.ResultValue FROM MilkTrack.dbo.ComponentTest c
       JOIN MilkTrack.dbo.ScaleTicket t ON t.TicketId = c.TicketId WHERE c.TestedAt >= @LoadDate AND c.TestedAt < DATEADD(DAY, 1, @LoadDate) ) q
PIVOT (MAX(ResultValue) FOR ComponentCode IN (FAT, PRO, OSO, SCC)) x
JOIN   dbo.DimProducer p ON p.ProducerId = x.ProducerId;
GO

-- SQL_STORED_PROCEDURE  etl.usp_LoadFactLotMovement                 modify_date 2022-10-12
CREATE PROCEDURE etl.usp_LoadFactLotMovement @LoadDate date
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
INSERT dbo.FactLotMovement WITH (TABLOCK) (DateKey, LotKey, LocationId, MovementType, QtyLb, Cases)
SELECT CONVERT(int, CONVERT(char(8), m.MovedAt, 112)), d.LotKey, m.LocationId, m.MovementType, SUM(m.QtyLb), SUM(m.Cases)
FROM   LotTrace.dbo.InventoryMovement m JOIN dbo.DimLot d ON d.LotId = m.LotId
WHERE  m.MovedAt >= @LoadDate AND m.MovedAt < DATEADD(DAY, 1, @LoadDate)
GROUP  BY CONVERT(int, CONVERT(char(8), m.MovedAt, 112)), d.LotKey, m.LocationId, m.MovementType;
GO

-- SQL_STORED_PROCEDURE  etl.usp_LoadFactSettlement                  modify_date 2021-01-27
CREATE PROCEDURE etl.usp_LoadFactSettlement
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @run int = (SELECT MAX(RunId) FROM ProducerPay.dbo.SettlementRun WHERE RunType = 'F' AND StatusCode = 'OK');
IF EXISTS (SELECT 1 FROM dbo.FactSettlement WHERE RunId = @run) RETURN;
INSERT dbo.FactSettlement (RunId, ProducerKey, NetCwt, GrossPay)
SELECT l.RunId, p.ProducerKey, SUM(l.NetCwt), SUM(l.GrossPay) FROM ProducerPay.dbo.SettlementLine l JOIN dbo.DimProducer p ON p.ProducerId = l.ProducerId WHERE l.RunId = @run GROUP BY l.RunId, p.ProducerKey;
GO

-- SQL_STORED_PROCEDURE  etl.usp_RebuildAggregates                   modify_date 2022-10-12
CREATE PROCEDURE etl.usp_RebuildAggregates
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
TRUNCATE TABLE dbo.AggDailyPosition;
INSERT dbo.AggDailyPosition WITH (TABLOCK) (DateKey, ItemCode, LocationId, QtyLb, Cases)
SELECT f.DateKey, l.ItemCode, f.LocationId, SUM(SUM(f.QtyLb)) OVER (PARTITION BY l.ItemCode, f.LocationId ORDER BY f.DateKey), SUM(SUM(f.Cases)) OVER (PARTITION BY l.ItemCode, f.LocationId ORDER BY f.DateKey)
FROM   dbo.FactLotMovement f JOIN dbo.DimLot l ON l.LotKey = f.LotKey
GROUP  BY f.DateKey, l.ItemCode, f.LocationId;
GO

-- SQL_STORED_PROCEDURE  etl.usp_CloseLoad                           modify_date 2021-01-27
CREATE PROCEDURE etl.usp_CloseLoad @LoadDate date
AS
SET NOCOUNT ON;
UPDATE etl.LoadControl SET FinishedAt = SYSDATETIME(), StatusCode = 'OK' WHERE LoadDate = @LoadDate;
INSERT dbo.DispatchPlan (PlanDate, RouteId, ExpectedLb, GeneratedAt)
SELECT DATEADD(DAY, 1, @LoadDate), RouteKey, AVG(NetLb * 1.0), SYSDATETIME() FROM dbo.FactIntake WHERE DateKey > CONVERT(int, CONVERT(char(8), DATEADD(DAY, -28, @LoadDate), 112)) GROUP BY RouteKey;
GO

-- end of extract
