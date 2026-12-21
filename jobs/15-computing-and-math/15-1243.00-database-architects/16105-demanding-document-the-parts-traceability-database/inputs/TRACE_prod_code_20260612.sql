USE [TRACE]
GO
/****** Scripted from PGHSQL-TRC01\PROD, database TRACE    Script Date: 6/12/2026 7:51:40 AM ******/
/****** Generate Scripts: functions, views, stored procedures, triggers ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO

/****** Object:  UserDefinedFunction [field].[fn_CarNumber] ******/
CREATE FUNCTION [field].[fn_CarNumber] (@CarNo char(6))
RETURNS int
WITH SCHEMABINDING
AS
BEGIN
    -- roads send it zero filled, blank filled, left or right. anything with a letter comes back NULL
    RETURN TRY_CONVERT(int, NULLIF(LTRIM(RTRIM(@CarNo)), ''));
END
GO

/****** Object:  View [core].[vw_CurrentStatus] ******/
CREATE VIEW [core].[vw_CurrentStatus]
AS
SELECT  u.UnitId, u.PartNo, u.SerialNo, s.StatusCd, cv.CodeDesc AS StatusDesc, s.LocationSiteCd, s.ChangedDt
FROM    core.Unit u
LEFT JOIN core.UnitStatus s   ON s.UnitId = u.UnitId
LEFT JOIN ref.CodeValue cv    ON cv.CodeSetNm = 'UNIT_STAT' AND cv.CodeVal = s.StatusCd
GO

/****** Object:  View [core].[vw_UnitLabel] ******/
CREATE VIEW [core].[vw_UnitLabel]
AS
SELECT  u.UnitId, u.PartNo, u.RevCd, u.SerialNo, p.PartDesc, p.PartClassCd,
        v.BrakeTypeCd, v.PortionCd, v.COTSDueDt,
        w.WheelDiaIn, w.BackToBackMm,
        b.BearingClassCd, b.GreaseTypeCd,
        x.RadioId, x.FirmwareVer
FROM    core.Unit u
JOIN    eng.Part p               ON p.PartNo = u.PartNo
LEFT JOIN core.ValveUnit v       ON v.UnitId = u.UnitId
LEFT JOIN core.WheelsetUnit w    ON w.UnitId = u.UnitId
LEFT JOIN core.BearingUnit b     ON b.UnitId = u.UnitId
LEFT JOIN core.SensorUnit x      ON x.UnitId = u.UnitId
GO

/****** Object:  View [field].[vw_CurrentInstallation] ******/
CREATE VIEW [field].[vw_CurrentInstallation]
AS
SELECT  i.InstallationId, i.UnitId, u.PartNo, u.SerialNo, i.CarId, c.ReportingMark, c.CarNumber,
        i.PositionCd, i.InstalledDt, i.InstalledSiteCd, c.OwnerCustomerId
FROM    field.Installation i
JOIN    core.Unit u  ON u.UnitId = i.UnitId
JOIN    field.Car c  ON c.CarId  = i.CarId
WHERE   i.RemovedDt IS NULL
GO

/****** Object:  View [field].[vw_InspectionCar] ******/
CREATE VIEW [field].[vw_InspectionCar]
AS
SELECT  r.InspectionReportId, r.SourceRailroadNm, r.InspectedDt, r.DefectCd, r.PositionCd, r.RemarkTxt,
        r.CarInitial, r.CarNo, c.CarId, c.OwnerCustomerId
FROM    field.InspectionReport r
LEFT JOIN field.Car c
       ON  c.ReportingMark = RTRIM(r.CarInitial)
       AND c.CarNumber     = field.fn_CarNumber(r.CarNo)
GO

/****** Object:  View [ops].[vw_TestRunDetail] ******/
CREATE VIEW [ops].[vw_TestRunDetail]
AS
SELECT  t.TestRunId, t.UnitId, t.SiteCd, t.ProcedureNo, t.RevNo, tp.ProcedureTitle,
        t.TestedDt, t.ResultCd, e.LastNm AS TesterLastNm, e.FirstNm AS TesterFirstNm,
        rd.CharSeq, tc.CharName, rd.ReadingVal, tc.LowerLimit, tc.UpperLimit, tc.UomCd, rd.PassInd
FROM    ops.TestRun t
LEFT JOIN hr.Employee e            ON e.BadgeNo = t.TesterId
LEFT JOIN eng.TestProcedure tp     ON tp.ProcedureNo = t.ProcedureNo AND tp.RevNo = t.RevNo
LEFT JOIN ops.TestReading rd       ON rd.TestRunId = t.TestRunId
LEFT JOIN eng.TestCharacteristic tc ON tc.ProcedureNo = t.ProcedureNo AND tc.RevNo = t.RevNo AND tc.CharSeq = rd.CharSeq
GO

/****** Object:  View [qa].[vw_OpenHold] ******/
CREATE VIEW [qa].[vw_OpenHold]
AS
SELECT  h.HoldId, h.SubjectTypeCd, h.ReasonTxt, h.PlacedDt, pu.DisplayNm AS PlacedBy,
        u.PartNo, u.SerialNo, l.HeatNo, s.ShipmentNo
FROM    qa.Hold h
JOIN    sec.AppUser pu       ON pu.UserId = h.PlacedByUserId
LEFT JOIN core.Unit u        ON h.SubjectTypeCd = 'U' AND u.UnitId     = h.SubjectId
LEFT JOIN core.HeatLot l     ON h.SubjectTypeCd = 'L' AND l.HeatLotId  = h.SubjectId
LEFT JOIN ops.Shipment s     ON h.SubjectTypeCd = 'S' AND s.ShipmentId = h.SubjectId
WHERE   h.ReleasedDt IS NULL
GO

/****** Object:  View [qa].[vw_ActionList] ******/
CREATE VIEW [qa].[vw_ActionList]
AS
SELECT  n.NcrNo, n.DefectCd, a.ActionSeq, a.ActionTxt, o.DisplayNm AS ActionOwner, o.LoginNm, a.DueDt
FROM    qa.NcrAction a
JOIN    qa.Nonconformance n  ON n.NcrId = a.NcrId
JOIN    sec.AppUser o        ON o.UserId = a.OwnerId
WHERE   a.DoneDt IS NULL
GO

/****** Object:  StoredProcedure [core].[usp_UnitCreate] ******/
CREATE PROCEDURE [core].[usp_UnitCreate]
    @PartNo varchar(18), @SerialNo varchar(20), @SiteCd char(4), @BuiltDt date, @WorkOrderId int = NULL,
    @BrakeTypeCd varchar(4) = NULL, @PortionCd char(1) = NULL,
    @WheelDiaIn decimal(6,3) = NULL, @BackToBack decimal(8,3) = NULL,
    @BearingClassCd varchar(4) = NULL, @LateralPlayIn decimal(6,4) = NULL,
    @FirmwareVer varchar(12) = NULL, @RadioId varchar(16) = NULL,
    @UnitId int OUTPUT
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @Class varchar(4), @Smart bit, @Rev varchar(3);
SELECT @Class = PartClassCd, @Smart = SmartInd FROM eng.Part WHERE PartNo = @PartNo;
SELECT TOP (1) @Rev = RevCd FROM eng.PartRevision WHERE PartNo = @PartNo AND EffectiveDt <= @BuiltDt ORDER BY EffectiveDt DESC;

BEGIN TRAN;
    INSERT core.Unit (SerialNo, PartNo, RevCd, MfgSiteCd, BuiltDt, WorkOrderId)
    VALUES (@SerialNo, @PartNo, @Rev, @SiteCd, @BuiltDt, @WorkOrderId);
    SET @UnitId = SCOPE_IDENTITY();

    IF @Class IN ('VLV','PTN')
        INSERT core.ValveUnit (UnitId, BrakeTypeCd, PortionCd, COTSDueDt)
        VALUES (@UnitId, @BrakeTypeCd, @PortionCd, CASE WHEN @Class = 'VLV' THEN DATEADD(year, 12, @BuiltDt) END);

    IF @Class = 'WST'
        INSERT core.WheelsetUnit (UnitId, WheelDiaIn, BackToBackMm, GaugeCd, MountPressDt)
        VALUES (@UnitId, @WheelDiaIn, @BackToBack, 'STD', @BuiltDt);

    IF @Class = 'BRG'
        INSERT core.BearingUnit (UnitId, BearingClassCd, LateralPlayIn)
        VALUES (@UnitId, @BearingClassCd, @LateralPlayIn);

    IF @Class = 'SNS' OR @Smart = 1
        INSERT core.SensorUnit (UnitId, FirmwareVer, RadioId, BatteryInstallDt)
        VALUES (@UnitId, @FirmwareVer, @RadioId, @BuiltDt);
COMMIT;
GO

/****** Object:  StoredProcedure [core].[usp_ComponentFit] ******/
CREATE PROCEDURE [core].[usp_ComponentFit]
    @ParentUnitId int, @ChildUnitId int, @FitDt date, @PositionCd varchar(4), @UserId int
AS
SET NOCOUNT ON;
INSERT core.UnitGenealogy (ParentUnitId, ChildUnitId, AssembledDt, PositionCd, AssembledByUserId)
VALUES (@ParentUnitId, @ChildUnitId, @FitDt, @PositionCd, @UserId);
UPDATE core.UnitStatus SET StatusCd = 'ASSY', ChangedByUserId = @UserId, ChangedDt = SYSDATETIME() WHERE UnitId = @ChildUnitId;
GO

/****** Object:  StoredProcedure [core].[usp_ComponentRemove] ******/
CREATE PROCEDURE [core].[usp_ComponentRemove]
    @ParentUnitId int, @ChildUnitId int, @RemoveDt date, @UserId int
AS
SET NOCOUNT ON;
UPDATE core.UnitGenealogy SET RemovedDt = @RemoveDt
WHERE  ParentUnitId = @ParentUnitId AND ChildUnitId = @ChildUnitId AND RemovedDt IS NULL;
UPDATE core.UnitStatus SET StatusCd = 'SHOP', ChangedByUserId = @UserId, ChangedDt = SYSDATETIME() WHERE UnitId = @ChildUnitId;
GO

/****** Object:  StoredProcedure [ops].[usp_BenchTestPost] ******/
CREATE PROCEDURE [ops].[usp_BenchTestPost]
    @UnitId int, @SiteCd char(4), @ProcedureNo varchar(12), @WorkOrderId int, @OpSeq smallint, @BadgeScan int, @ResultCd char(1), @TestRunId int OUTPUT
AS
SET NOCOUNT ON;
DECLARE @Rev smallint = (SELECT MAX(RevNo) FROM eng.TestProcedure WHERE ProcedureNo = @ProcedureNo AND RetiredDt IS NULL);
INSERT ops.TestRun (UnitId, SiteCd, ProcedureNo, RevNo, WorkOrderId, OpSeq, TesterId, TestedDt, ResultCd)
VALUES (@UnitId, @SiteCd, @ProcedureNo, @Rev, @WorkOrderId, @OpSeq, @BadgeScan, SYSDATETIME(), @ResultCd);
SET @TestRunId = SCOPE_IDENTITY();
GO

/****** Object:  StoredProcedure [ops].[usp_ServiceTestPost] ******/
CREATE PROCEDURE [ops].[usp_ServiceTestPost]
    @UnitId int, @SiteCd char(4), @ProcedureTxt varchar(12), @RevNo smallint = NULL, @BadgeScan int, @ResultCd char(1), @TestRunId int OUTPUT
AS
SET NOCOUNT ON;
-- service centers key the procedure by hand, rev only if it is on the card
INSERT ops.TestRun (UnitId, SiteCd, ProcedureNo, RevNo, TesterId, TestedDt, ResultCd)
VALUES (@UnitId, @SiteCd, UPPER(@ProcedureTxt), @RevNo, @BadgeScan, SYSDATETIME(), @ResultCd);
SET @TestRunId = SCOPE_IDENTITY();
GO

/****** Object:  StoredProcedure [field].[usp_UnitInstall] ******/
CREATE PROCEDURE [field].[usp_UnitInstall]
    @UnitId int, @CarId int, @PositionCd varchar(4), @InstalledDt date, @SiteCd char(4), @UserId int
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
BEGIN TRAN;
    INSERT field.Installation (UnitId, CarId, PositionCd, InstalledDt, InstalledSiteCd)
    VALUES (@UnitId, @CarId, @PositionCd, @InstalledDt, @SiteCd);
    UPDATE u SET CurrentCustomerId = c.OwnerCustomerId
    FROM core.Unit u JOIN field.Car c ON c.CarId = @CarId WHERE u.UnitId = @UnitId;
    UPDATE core.UnitStatus SET StatusCd = 'INST', LocationSiteCd = NULL, ChangedByUserId = @UserId, ChangedDt = SYSDATETIME() WHERE UnitId = @UnitId;
COMMIT;
GO

/****** Object:  StoredProcedure [field].[usp_ShopActionPost] ******/
CREATE PROCEDURE [field].[usp_ShopActionPost]
    @ShopVisitId int, @ActionCd varchar(4), @UnitId int = NULL, @ReplacementUnitId int = NULL, @LaborHrs decimal(5,2) = NULL
AS
SET NOCOUNT ON;
DECLARE @Seq smallint = ISNULL((SELECT MAX(ActionSeq) FROM field.ShopVisitAction WHERE ShopVisitId = @ShopVisitId), 0) + 1;
IF ISNULL(@ReplacementUnitId, 0) <> 0 AND NOT EXISTS (SELECT 1 FROM core.Unit WHERE UnitId = @ReplacementUnitId)
BEGIN
    ;THROW 50021, 'Replacement unit not on file.', 1;
END
INSERT field.ShopVisitAction (ShopVisitId, ActionSeq, ActionCd, UnitId, ReplacementUnitId, LaborHrs)
VALUES (@ShopVisitId, @Seq, @ActionCd, @UnitId, ISNULL(@ReplacementUnitId, 0), @LaborHrs);
GO

/****** Object:  StoredProcedure [field].[usp_RaUnitFind] ******/
CREATE PROCEDURE [field].[usp_RaUnitFind] @RaNo varchar(12)
AS
SET NOCOUNT ON;
SELECT r.RaNo, r.CustomerId, r.PartNo, r.SerialNo, u.UnitId, u.BuiltDt
FROM   field.ReturnAuth r
LEFT JOIN core.Unit u ON u.PartNo = r.PartNo AND u.SerialNo = r.SerialNo
WHERE  r.RaNo = @RaNo;
GO

/****** Object:  StoredProcedure [field].[usp_ClaimCreate] ******/
CREATE PROCEDURE [field].[usp_ClaimCreate]
    @CustomerId int, @UnitId int, @RaId int = NULL, @FailureDt date = NULL, @ReceivedDt date, @ClaimAmt decimal(10,2), @ClaimNo varchar(12)
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
BEGIN TRAN;
    IF @RaId IS NULL
    BEGIN
        INSERT field.ReturnAuth (RaNo, CustomerId, StatusCd, IssuedDt)
        VALUES ('PH-' + SUBSTRING(@ClaimNo, 4, 9), @CustomerId, 'PH', @ReceivedDt);
        SET @RaId = SCOPE_IDENTITY();
    END
    INSERT field.WarrantyClaim (ClaimNo, CustomerId, UnitId, ReturnAuthId, FailureDt, ReceivedDt, ClaimAmt, StatusCd)
    VALUES (@ClaimNo, @CustomerId, @UnitId, @RaId, COALESCE(@FailureDt, @ReceivedDt), @ReceivedDt, @ClaimAmt, 'N');
COMMIT;
GO

/****** Object:  StoredProcedure [qa].[usp_HoldPlace] ******/
CREATE PROCEDURE [qa].[usp_HoldPlace]
    @SubjectTypeCd char(1), @SubjectId int, @ReasonTxt varchar(120), @UserId int
AS
SET NOCOUNT ON;
IF   (@SubjectTypeCd = 'U' AND NOT EXISTS (SELECT 1 FROM core.Unit     WHERE UnitId     = @SubjectId))
  OR (@SubjectTypeCd = 'L' AND NOT EXISTS (SELECT 1 FROM core.HeatLot  WHERE HeatLotId  = @SubjectId))
  OR (@SubjectTypeCd = 'S' AND NOT EXISTS (SELECT 1 FROM ops.Shipment  WHERE ShipmentId = @SubjectId))
BEGIN
    ;THROW 50031, 'Nothing on file with that id.', 1;
END
INSERT qa.Hold (SubjectTypeCd, SubjectId, ReasonTxt, PlacedByUserId) VALUES (@SubjectTypeCd, @SubjectId, @ReasonTxt, @UserId);
GO

/****** Object:  StoredProcedure [qa].[usp_NcrActionAdd] ******/
CREATE PROCEDURE [qa].[usp_NcrActionAdd]
    @NcrId int, @ActionTxt varchar(200), @OwnerLogin varchar(40), @DueDt date
AS
SET NOCOUNT ON;
DECLARE @Owner int = (SELECT UserId FROM sec.AppUser WHERE LoginNm = @OwnerLogin AND ActiveInd = 1);
DECLARE @Seq smallint = ISNULL((SELECT MAX(ActionSeq) FROM qa.NcrAction WHERE NcrId = @NcrId), 0) + 1;
INSERT qa.NcrAction (NcrId, ActionSeq, ActionTxt, OwnerId, DueDt) VALUES (@NcrId, @Seq, @ActionTxt, @Owner, @DueDt);
GO

/****** Object:  StoredProcedure [qa].[usp_RecallExpand] ******/
CREATE PROCEDURE [qa].[usp_RecallExpand]
AS
SET NOCOUNT ON;
-- nightly 01:30. adds anything new, never takes anything off
INSERT qa.RecallUnit (RecallId, UnitId, AddedDt)
SELECT r.RecallId, lc.UnitId, CAST(SYSDATETIME() AS date)
FROM   qa.Recall r
JOIN   ops.LotConsumption lc ON lc.HeatLotId = r.HeatLotId
WHERE  r.ClosedDt IS NULL
AND    NOT EXISTS (SELECT 1 FROM qa.RecallUnit x WHERE x.RecallId = r.RecallId AND x.UnitId = lc.UnitId);
GO

/****** Object:  StoredProcedure [ops].[usp_PurgeOldWorkOrders] ******/
CREATE PROCEDURE [ops].[usp_PurgeOldWorkOrders] @KeepYears int = 7
AS
SET NOCOUNT ON; SET XACT_ABORT ON;
DECLARE @Cut date = DATEADD(year, -@KeepYears, CAST(SYSDATETIME() AS date));
SELECT WorkOrderId INTO #wo FROM ops.WorkOrder WHERE ClosedDt < @Cut;
BEGIN TRAN;
    UPDATE t SET WorkOrderId = NULL, OpSeq = NULL FROM ops.TestRun t JOIN #wo w ON w.WorkOrderId = t.WorkOrderId;
    DELETE o FROM ops.WorkOrder o JOIN #wo w ON w.WorkOrderId = o.WorkOrderId;
COMMIT;
GO

/****** Object:  Trigger [core].[trg_Unit_InsertStatus] ******/
CREATE TRIGGER [core].[trg_Unit_InsertStatus] ON [core].[Unit]
AFTER INSERT
AS
SET NOCOUNT ON;
INSERT core.UnitStatus (UnitId, StatusCd, LocationSiteCd, ChangedByUserId)
SELECT i.UnitId, 'WIP', i.MfgSiteCd, ISNULL((SELECT UserId FROM sec.AppUser WHERE LoginNm = SUSER_SNAME()), 1) FROM inserted i;
GO
ALTER TABLE [core].[Unit] ENABLE TRIGGER [trg_Unit_InsertStatus]
GO

/****** Object:  Trigger [core].[trg_UnitGenealogy_OneParent] ******/
CREATE TRIGGER [core].[trg_UnitGenealogy_OneParent] ON [core].[UnitGenealogy]
AFTER INSERT, UPDATE
AS
SET NOCOUNT ON;
IF EXISTS (SELECT 1 FROM core.UnitGenealogy g
           WHERE g.RemovedDt IS NULL AND g.ChildUnitId IN (SELECT ChildUnitId FROM inserted)
           GROUP BY g.ChildUnitId HAVING COUNT(*) > 1)
BEGIN
    ROLLBACK TRAN;
    THROW 50011, 'Unit is already built into another assembly.', 1;
END
GO
ALTER TABLE [core].[UnitGenealogy] ENABLE TRIGGER [trg_UnitGenealogy_OneParent]
GO
