/* =====================================================================
   TRACE release 7.4.0        Change: CHG0091377
   Target : PGHSQL-TRC01\PROD  database TRACE
   Window : Sat 27 Jun 2026 22:00 - Sun 28 Jun 2026 02:00 ET
   Built by: W. Griffin       Run by: B. Sanders (DBA on call)
   ---------------------------------------------------------------------
   1  longer serial numbers
   2  installs done outside our shops
   3  carrier lookup retired
   4  recalls with more than one heat lot
   5  legacy warranty claims from the old Greensburg system
   6  genealogy backfill, Altoona paper records
   7  odds and ends
   8  drop the old recall column   ** pulled from this window, see bottom **
   ===================================================================== */
USE [TRACE]
GO
SET XACT_ABORT ON
GO

PRINT '1 serial number length'
ALTER TABLE core.Unit ALTER COLUMN SerialNo varchar(30) NOT NULL
GO

PRINT '2 installed site'
ALTER TABLE field.Installation DROP CONSTRAINT FK_Installation_Site
GO
ALTER TABLE field.Installation ALTER COLUMN InstalledSiteCd char(4) NULL
GO
ALTER TABLE field.Installation WITH CHECK ADD CONSTRAINT FK_Installation_Site FOREIGN KEY (InstalledSiteCd) REFERENCES ref.Site (SiteCd)
GO

PRINT '3 carrier'
ALTER TABLE ops.Shipment ADD CarrierNm varchar(60) NULL
GO
UPDATE s SET CarrierNm = c.CarrierNm FROM ops.Shipment s JOIN ref.Carrier c ON c.CarrierId = s.CarrierId
GO
ALTER TABLE ops.Shipment DROP CONSTRAINT FK_Shipment_Carrier
GO
ALTER TABLE ops.Shipment DROP COLUMN CarrierId
GO
DROP TABLE ref.Carrier
GO

PRINT '4 recall heat lots'
CREATE TABLE qa.RecallHeatLot (
    RecallId    int  NOT NULL,
    HeatLotId   int  NOT NULL,
    AddedDt     date NOT NULL,
    WithdrawnDt date NULL,
    CONSTRAINT PK_RecallHeatLot PRIMARY KEY CLUSTERED (RecallId, HeatLotId),
    CONSTRAINT FK_RecallHeatLot_Recall  FOREIGN KEY (RecallId)  REFERENCES qa.Recall (RecallId) ON DELETE CASCADE,
    CONSTRAINT FK_RecallHeatLot_HeatLot FOREIGN KEY (HeatLotId) REFERENCES core.HeatLot (HeatLotId)
)
GO
INSERT qa.RecallHeatLot (RecallId, HeatLotId, AddedDt) SELECT RecallId, HeatLotId, IssuedDt FROM qa.Recall
GO
-- screens write to the new table from 7.4 on and leave this one empty
ALTER TABLE qa.Recall DROP CONSTRAINT FK_Recall_HeatLot
GO
ALTER TABLE qa.Recall ALTER COLUMN HeatLotId int NULL
GO
ALTER TABLE qa.Recall WITH CHECK ADD CONSTRAINT FK_Recall_HeatLot FOREIGN KEY (HeatLotId) REFERENCES core.HeatLot (HeatLotId)
GO

PRINT '5 legacy claims'
-- stg.LegacyClaim was bulk loaded Friday, 118 rows
ALTER TABLE field.WarrantyClaim NOCHECK CONSTRAINT FK_WarrantyClaim_Unit
GO
INSERT field.ReturnAuth (RaNo, CustomerId, StatusCd, IssuedDt)
SELECT 'PH-L' + SUBSTRING(ClaimNo, 3, 8), CustomerId, 'PH', CAST(SYSDATETIME() AS date) FROM stg.LegacyClaim
GO
INSERT field.WarrantyClaim (ClaimNo, CustomerId, UnitId, ReturnAuthId, FailureDt, ReceivedDt, ClaimAmt, StatusCd)
SELECT l.ClaimNo, l.CustomerId, l.OldUnitId, r.ReturnAuthId, l.FailureDt, l.ReceivedDt, l.ClaimAmt, 'P'
FROM   stg.LegacyClaim l JOIN field.ReturnAuth r ON r.RaNo = 'PH-L' + SUBSTRING(l.ClaimNo, 3, 8)
GO
ALTER TABLE field.WarrantyClaim CHECK CONSTRAINT FK_WarrantyClaim_Unit
GO

PRINT '6 genealogy backfill'
DISABLE TRIGGER core.trg_UnitGenealogy_OneParent ON core.UnitGenealogy
GO
INSERT core.UnitGenealogy (ParentUnitId, ChildUnitId, AssembledDt, RemovedDt, PositionCd, AssembledByUserId)
SELECT b.ParentUnitId, b.ChildUnitId, b.AssembledDt, b.RemovedDt, b.PositionCd, 1
FROM   stg.AltoonaGenealogy b
WHERE  NOT EXISTS (SELECT 1 FROM core.UnitGenealogy g WHERE g.ParentUnitId = b.ParentUnitId AND g.ChildUnitId = b.ChildUnitId AND g.AssembledDt = b.AssembledDt)
GO
DROP TABLE stg.AltoonaGenealogy
GO

PRINT '7 odds and ends'
ALTER TABLE eng.Part DROP COLUMN LegacyPartNo
GO
ALTER TABLE field.InspectionReport ADD NcrNo varchar(12) NULL   -- typed in by the field desk when they open an NCR off a report
GO

/* 8  pulled from the window, reports still read it. goes in 7.5
ALTER TABLE qa.Recall DROP CONSTRAINT FK_Recall_HeatLot
GO
ALTER TABLE qa.Recall DROP COLUMN HeatLotId
GO
*/

PRINT '7.4.0 complete'
GO
/* run log
   22:06 start   22:07 step 1   22:09 step 2   22:15 step 3   22:16 step 4
   22:31 step 5  (118 + 118 rows)   22:48 step 6   22:49 step 7
   22:50 complete, app pools restarted, smoke test OK   B.S.
*/
