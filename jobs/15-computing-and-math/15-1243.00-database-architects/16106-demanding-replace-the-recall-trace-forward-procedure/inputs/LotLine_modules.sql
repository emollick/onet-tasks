/* ---------------------------------------------------------------------------
   LotLine   release 7.4   module text
   Pulled from sys.sql_modules on KC-SQL02.LotLine  2026-08-12 19:11 CT  C. Moore
--------------------------------------------------------------------------- */

-- ==========================================================================
-- lot.usp_TraceForward
-- 2016-11-02  JTW  Created
-- 2019-04-18  JTW  DB-004 pass: NOLOCK added
-- 2026-03-06  SB   Run logging (lot.TraceRun)
-- ==========================================================================
CREATE PROCEDURE lot.usp_TraceForward
    @TenantID        int,
    @SupplierID      int,
    @SupplierLotCode varchar(30)
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @RunID bigint, @Lots int;

    INSERT INTO lot.TraceRun (TenantID, SupplierID, SupplierLotCode)
    VALUES (@TenantID, @SupplierID, @SupplierLotCode);
    SET @RunID = SCOPE_IDENTITY();

    WITH Walk AS (
        SELECT 0 AS LevelNo, l.LotID
        FROM   inv.Lot AS l WITH (NOLOCK)
        WHERE  l.TenantID = @TenantID
          AND  l.SupplierID = @SupplierID
          AND  l.SupplierLotCode = @SupplierLotCode
        UNION ALL
        SELECT w.LevelNo + 1, p.LotID
        FROM   Walk AS w
        JOIN   inv.InvTxn AS i WITH (NOLOCK)
               ON i.TenantID = @TenantID AND i.LotID = w.LotID AND i.TxnType = 'ISS'
        JOIN   inv.InvTxn AS p WITH (NOLOCK)
               ON p.TenantID = @TenantID AND p.WorkOrderID = i.WorkOrderID AND p.TxnType = 'PRD'
    )
    SELECT   MIN(w.LevelNo) AS LevelNo, w.LotID
    INTO     #Hit
    FROM     Walk AS w
    GROUP BY w.LotID
    OPTION   (MAXRECURSION 100);
    SET @Lots = @@ROWCOUNT;

    SELECT   h.LevelNo,
             h.LotID,
             l.LotCode,
             it.ItemCode,
             it.Description AS ItemDescription,
             CAST(SUM(CASE WHEN t.TxnType IN ('RCV','PRD') THEN  t.Qty * u.LbPerUom ELSE 0 END) AS decimal(18,2)) AS QtyProducedLb,
             CAST(SUM(CASE WHEN t.TxnType = 'SHP'          THEN -t.Qty * u.LbPerUom ELSE 0 END) AS decimal(18,2)) AS QtyShippedLb,
             CAST(SUM(t.Qty * u.LbPerUom) AS decimal(18,2)) AS QtyOnHandLb
    FROM     #Hit AS h
    JOIN     inv.Lot AS l WITH (NOLOCK)     ON l.TenantID = @TenantID AND l.LotID = h.LotID
    JOIN     ref.Item AS it WITH (NOLOCK)   ON it.TenantID = @TenantID AND it.ItemID = l.ItemID
    JOIN     inv.InvTxn AS t WITH (NOLOCK)  ON t.TenantID = @TenantID AND t.LotID = h.LotID
    JOIN     ref.ItemUom AS u WITH (NOLOCK) ON u.TenantID = @TenantID AND u.ItemID = l.ItemID AND u.Uom = t.Uom
    GROUP BY h.LevelNo, h.LotID, l.LotCode, it.ItemCode, it.Description
    ORDER BY h.LevelNo, l.LotCode;

    UPDATE lot.TraceRun
    SET    EndedUtc = SYSUTCDATETIME(), LotCount = @Lots
    WHERE  TraceRunID = @RunID;
END
GO

-- ==========================================================================
-- lot.usp_RecallPacket
-- Called by the desktop client, Recall > Print packet
-- 2017-02-20  JTW  Created
-- 2021-08-09  SB   Packet header and lots saved
-- ==========================================================================
CREATE PROCEDURE lot.usp_RecallPacket
    @TenantID        int,
    @SupplierID      int,
    @SupplierLotCode varchar(30),
    @RequestedBy     varchar(60)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @PacketID int;

    CREATE TABLE #Trace (
        LevelNo         int,
        LotID           int,
        LotCode         varchar(20),
        ItemCode        varchar(20),
        ItemDescription varchar(80),
        QtyProducedLb   decimal(18,2),
        QtyShippedLb    decimal(18,2),
        QtyOnHandLb     decimal(18,2)
    );

    BEGIN TRY
        BEGIN TRANSACTION;

        INSERT INTO lot.RecallPacket (TenantID, SupplierID, SupplierLotCode, RequestedBy)
        VALUES (@TenantID, @SupplierID, @SupplierLotCode, @RequestedBy);
        SET @PacketID = SCOPE_IDENTITY();

        INSERT INTO #Trace
        EXEC lot.usp_TraceForward @TenantID, @SupplierID, @SupplierLotCode;

        INSERT INTO lot.RecallPacketLot (PacketID, LotID, LevelNo, QtyProducedLb, QtyShippedLb, QtyOnHandLb)
        SELECT @PacketID, LotID, LevelNo, QtyProducedLb, QtyShippedLb, QtyOnHandLb
        FROM   #Trace;

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;
        THROW;
    END CATCH;

    SELECT   c.CustomerNo, c.CustomerName, c.City, c.State,
             s.BOLNo, s.ShipDate, r.ItemCode, r.LotCode,
             SUM(-t.Qty * u.LbPerUom) AS ShippedLb
    FROM     #Trace AS r
    JOIN     inv.Lot AS l       ON l.TenantID = @TenantID AND l.LotID = r.LotID
    JOIN     inv.InvTxn AS t    ON t.TenantID = @TenantID AND t.LotID = r.LotID AND t.TxnType = 'SHP'
    JOIN     ref.ItemUom AS u   ON u.TenantID = @TenantID AND u.ItemID = l.ItemID AND u.Uom = t.Uom
    JOIN     inv.Shipment AS s  ON s.TenantID = @TenantID AND s.ShipmentID = t.ShipmentID
    JOIN     ref.Customer AS c  ON c.TenantID = @TenantID AND c.CustomerID = s.CustomerID
    GROUP BY c.CustomerNo, c.CustomerName, c.City, c.State, s.BOLNo, s.ShipDate, r.ItemCode, r.LotCode
    HAVING   SUM(t.Qty) <> 0
    ORDER BY c.CustomerName, s.ShipDate, s.BOLNo, r.LotCode;
END
GO

-- ==========================================================================
-- inv.usp_CloseWorkOrder
-- Posts backflushed material and closes the order.
-- 2015-05-11  JTW  Created
-- 2022-01-27  SB   Set-based; running total replaces the lot cursor
-- ==========================================================================
CREATE PROCEDURE inv.usp_CloseWorkOrder
    @TenantID    int,
    @WorkOrderID int,
    @UserName    varchar(30) = 'svc_close'
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @Now datetime2(0) = SYSUTCDATETIME();

    BEGIN TRY
        BEGIN TRANSACTION;

        -- oldest book balance first, as many lots as it takes
        WITH Book AS (
            SELECT   m.LineNum, m.ItemID, m.SourceLocationID, t.LotID, l.CreatedUtc,
                     inv.fn_NetPlannedLb(@TenantID, @WorkOrderID, m.LineNum) AS NeedLb,
                     SUM(t.Qty * u.LbPerUom) AS BookLb
            FROM     inv.WorkOrderMaterial AS m
            JOIN     inv.InvTxn AS t  ON t.TenantID = m.TenantID AND t.LocationID = m.SourceLocationID
            JOIN     inv.Lot AS l     ON l.TenantID = t.TenantID AND l.LotID = t.LotID AND l.ItemID = m.ItemID
            JOIN     ref.ItemUom AS u ON u.TenantID = t.TenantID AND u.ItemID = l.ItemID AND u.Uom = t.Uom
            WHERE    m.TenantID = @TenantID AND m.WorkOrderID = @WorkOrderID AND m.IssueMethod = 'B'
            GROUP BY m.LineNum, m.ItemID, m.SourceLocationID, t.LotID, l.CreatedUtc
            HAVING   SUM(t.Qty * u.LbPerUom) > 0
        ), Run AS (
            SELECT *, SUM(BookLb) OVER (PARTITION BY LineNum ORDER BY CreatedUtc, LotID
                                        ROWS UNBOUNDED PRECEDING) - BookLb AS PriorLb
            FROM   Book
        )
        INSERT INTO inv.InvTxn (TenantID, TxnType, LotID, LocationID, WorkOrderID, Qty, Uom, TxnUtc, IssueMethod, UserName)
        SELECT @TenantID, 'ISS', LotID, SourceLocationID, @WorkOrderID,
               -CASE WHEN NeedLb - PriorLb < BookLb THEN NeedLb - PriorLb ELSE BookLb END,
               'LB', @Now, 'B', @UserName
        FROM   Run
        WHERE  PriorLb < NeedLb;

        UPDATE inv.WorkOrder
        SET    CloseUtc = @Now, Status = 'CLOSED'
        WHERE  TenantID = @TenantID AND WorkOrderID = @WorkOrderID AND Status = 'OPEN';

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF XACT_STATE() <> 0 ROLLBACK TRANSACTION;
        THROW;
    END CATCH;
END
GO

-- ==========================================================================
-- inv.usp_MoveStock
-- 2015-06-30  JTW  Created
-- 2018-10-12  JTW  Silo and bin moves: lot defaults to oldest on book
-- ==========================================================================
CREATE PROCEDURE inv.usp_MoveStock
    @TenantID int, @FromLocationID int, @ToLocationID int,
    @Qty decimal(14,4), @Uom varchar(4), @ItemID int,
    @LotID int = NULL, @RefNo varchar(30), @UserName varchar(30)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @Now datetime2(0) = SYSUTCDATETIME();

    IF @LotID IS NULL
        SELECT TOP (1) @LotID = t.LotID
        FROM   inv.InvTxn AS t
        JOIN   inv.Lot AS l ON l.TenantID = t.TenantID AND l.LotID = t.LotID AND l.ItemID = @ItemID
        WHERE  t.TenantID = @TenantID AND t.LocationID = @FromLocationID
        GROUP BY t.LotID, l.CreatedUtc
        HAVING SUM(t.Qty) > 0
        ORDER BY l.CreatedUtc, t.LotID;

    INSERT INTO inv.InvTxn (TenantID, TxnType, LotID, LocationID, Qty, Uom, TxnUtc, RefNo, UserName)
    VALUES (@TenantID, 'MOV', @LotID, @FromLocationID, -@Qty, @Uom, @Now, @RefNo, @UserName),
           (@TenantID, 'MOV', @LotID, @ToLocationID,    @Qty, @Uom, @Now, @RefNo, @UserName);
END
GO

-- ==========================================================================
-- inv.usp_VoidTxn
-- Posts the mirror of any posted row. The original is never changed.
-- 2016-01-14  JTW  Created
-- ==========================================================================
CREATE PROCEDURE inv.usp_VoidTxn
    @TenantID int, @TxnID bigint, @Reason varchar(30), @UserName varchar(30)
AS
BEGIN
    SET NOCOUNT ON;

    IF EXISTS (SELECT 1 FROM inv.InvTxn WHERE TenantID = @TenantID AND VoidOfTxnID = @TxnID)
        THROW 50021, 'Transaction has already been voided.', 1;

    INSERT INTO inv.InvTxn (TenantID, TxnType, LotID, LocationID, WorkOrderID, ShipmentID, Qty, Uom,
                            TxnUtc, IssueMethod, VoidOfTxnID, RefNo, UserName)
    SELECT TenantID, TxnType, LotID, LocationID, WorkOrderID, ShipmentID, -Qty, Uom,
           SYSUTCDATETIME(), IssueMethod, TxnID, @Reason, @UserName
    FROM   inv.InvTxn
    WHERE  TenantID = @TenantID AND TxnID = @TxnID;
END
GO

-- ==========================================================================
-- san.usp_PostCleanSheet
-- Keyed in the QA office from the paper sanitation sheet, usually next day.
-- 2019-09-03  SB   Created
-- ==========================================================================
CREATE PROCEDURE san.usp_PostCleanSheet
    @TenantID int, @TicketNo varchar(12), @LocationCode varchar(12), @CleanType varchar(4),
    @StartedAt datetime, @CompletedAt datetime,      -- clock times as written on the sheet
    @PerformedBy varchar(60), @SwabResult varchar(20) = NULL,
    @ReleasedBy varchar(40) = NULL, @ReleasedAt datetime = NULL, @Remarks varchar(200) = NULL
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO san.CleanLog (TenantID, CleanID, TicketNo, LocationID, CleanType, StartedAt, CompletedAt,
                              PerformedBy, SwabResult, ReleasedBy, ReleasedAt, Remarks)
    SELECT @TenantID,
           ISNULL((SELECT MAX(CleanID) FROM san.CleanLog WITH (UPDLOCK, HOLDLOCK) WHERE TenantID = @TenantID), 0) + 1,
           @TicketNo, LocationID, @CleanType, @StartedAt, @CompletedAt,
           @PerformedBy, @SwabResult, @ReleasedBy, @ReleasedAt, @Remarks
    FROM   ref.Location
    WHERE  TenantID = @TenantID AND LocationCode = @LocationCode;
END
GO
