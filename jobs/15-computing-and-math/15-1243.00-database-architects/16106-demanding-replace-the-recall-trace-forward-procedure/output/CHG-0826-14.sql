/* ===========================================================================
   CHG-0826-14   LotLine 7.4   Recall trace
   Window   Friday 14 Aug 2026, 18:00 to 18:30 CT
   Run as   sqlcmd -S KC-SQL02 -d LotLine -E -b -i CHG-0826-14.sql -o CHG-0826-14.log

   Objects
     lot.usp_BuildTrace       new       finds affected lots, bins and shipments;
                                        called only by the two procedures below
     lot.usp_TraceConsignees  new       every shipment of affected product
     lot.usp_TraceForward     replaced  same parameters, same eight columns

   No table, column, index or database setting is changed. The file can be run
   twice. Everything is in one transaction: if any part fails, nothing changes.

   STATUS BEFORE THE WINDOW: this file has NOT been compiled or run on SQL
   Server. See the cover note for what was tested and what to check on the night.

   Back-out
     1. SET ANSI_NULLS ON; SET QUOTED_IDENTIFIER ON; GO
     2. Run the 7.4 text of lot.usp_TraceForward with CREATE changed to
        CREATE OR ALTER. Do not drop it first: dropping loses the grants.
     3. DROP PROCEDURE lot.usp_TraceConsignees; DROP PROCEDURE lot.usp_BuildTrace;
   =========================================================================== */

-- sqlcmd connects with QUOTED_IDENTIFIER OFF, and the setting is stored with each
-- procedure. lot.TraceRun has a filtered index (IX_TraceRun_Running), so a
-- procedure created with it OFF would fail on its first insert (Msg 1934).
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
SET ANSI_PADDING ON;
SET ANSI_WARNINGS ON;
SET ARITHABORT ON;
SET CONCAT_NULL_YIELDS_NULL ON;
SET NUMERIC_ROUNDABORT OFF;
SET NOCOUNT ON;
SET XACT_ABORT ON;
SET LOCK_TIMEOUT 20000;
GO

-- --------------------------------------------------------------------------
-- Checks before anything is changed
-- --------------------------------------------------------------------------
IF OBJECT_ID('lot.usp_TraceForward', 'P') IS NULL OR OBJECT_ID('san.CleanLog', 'U') IS NULL
    THROW 50030, 'CHG-0826-14: lot.usp_TraceForward or san.CleanLog not found. Wrong database?', 1;

-- The roles that run the trace have no rights on the tables. They rely on the
-- procedures and the tables having one owner. The trace now also reads san.
IF (SELECT COUNT(DISTINCT s.principal_id)
    FROM   sys.schemas AS s
    WHERE  s.name IN ('lot', 'inv', 'ref', 'san')) <> 1
   OR EXISTS (SELECT 1
              FROM   sys.objects AS o
              JOIN   sys.schemas AS s ON s.schema_id = o.schema_id
              WHERE  s.name IN ('lot', 'inv', 'ref', 'san')
                AND  o.type IN ('U', 'P')
                AND  o.principal_id IS NOT NULL
                AND  o.principal_id <> s.principal_id)
    THROW 50030, 'CHG-0826-14: schemas lot, inv, ref, san do not share one owner. Callers would be refused.', 1;

-- These procedures read without NOLOCK and rely on this setting not to block.
IF (SELECT d.is_read_committed_snapshot_on FROM sys.databases AS d WHERE d.database_id = DB_ID()) <> 1
    THROW 50030, 'CHG-0826-14: READ_COMMITTED_SNAPSHOT is off. Do not deploy: the trace would block scanners.', 1;
GO

BEGIN TRANSACTION;
GO

-- ==========================================================================
-- lot.usp_BuildTrace
-- 2026-08-13  JG   Created (CHG-0826-14)
--
-- The one copy of the trace logic. Fills three temporary tables created by the
-- caller: #TraceLot, #TraceBin, #TraceShip. Returns no rows. No role is granted
-- EXECUTE; it is reached only through lot.usp_TraceForward and
-- lot.usp_TraceConsignees.
--
-- What is affected (Sheffield FS-PLN-07 rev 6, sections 3 to 5)
--   Lot      A recalled lot, or anything an affected order was packed under. All
--            of the lot is affected, whichever order packed it.
--   Order    Took any affected lot, or drew from a silo or bin in an affected
--            period. All of its output is affected, rework included.
--   Bin      A location with IsShared = 1. Affected from the time affected
--            material enters until QA releases a wet clean that was started
--            after that and passed its swab. Lots are not kept apart there, so
--            the lot on a bin transaction is ignored; only the time counts.
--   Clean    Not accepted as a lot break if LotLine shows the bin being filled
--            or drawn from between its start and completion: both records cannot
--            be true, so the product stays affected.
--   Draw     A scanned draw is placed at its scan. A backflushed draw is posted
--            at close, so it could have happened at any time from Start to
--            Close; it is affected unless that whole period is clear. Open
--            orders have posted no backflush yet, so the plan lines are read.
--   Void     A voided row never happened. A voided void is live again.
--
-- Supplier lot code: compared without spaces, dashes, dots, slashes and
-- underscores, because it is keyed by hand at the dock. Lots bought from anyone
-- else are included if the code matches and the item is one that the named
-- supplier also supplies (or has never supplied anything), because mills sell
-- through distributors. @SupplierID NULL searches every supplier and item.
--
-- Local time: san.CleanLog holds clock times from a paper sheet. All plants are
-- on Central time (DB-004 8.1). A plant elsewhere needs a time zone per tenant.
--
-- Departures from DB-004
--   3.1  No NOLOCK. The database has had READ_COMMITTED_SNAPSHOT on since
--        15 Oct 2023, so these reads do not block scanners, and NOLOCK can skip
--        or double-count rows. A recall list cannot have rows missing.
--   4.1  WHILE loop, not a recursive CTE. Rework returns to earlier orders, so
--        the chain has loops. A recursive CTE cannot see what it has already
--        visited and follows every path: that is the time-out and Msg 530.
--   5.1  No BEGIN TRANSACTION / ROLLBACK frame. lot.usp_RecallPacket calls the
--        trace by INSERT...EXEC, where ROLLBACK is not allowed (Msg 3915) and
--        would hide the real error. The only permanent writes are two
--        single-row statements on the run log. A frame would also hide a running
--        trace from the monitoring page. Errors pass to the caller.
--   6.1  Shared through temporary tables, not INSERT...EXEC, which cannot be
--        nested (Msg 8164) and lot.usp_RecallPacket already uses it. The eight
--        columns also cannot say which part of a bin lot is affected.
-- ==========================================================================
CREATE OR ALTER PROCEDURE lot.usp_BuildTrace
    @TenantID        int,
    @SupplierID      int,
    @SupplierLotCode varchar(30)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @RunID      bigint;
    DECLARE @PassNo     int = 0;
    DECLARE @LotCount   int;
    DECLARE @Code       varchar(30);
    DECLARE @LoadFrom   datetime2(0);                          -- bins wanted from here
    DECLARE @LoadedFrom datetime2(0) = NULL;                   -- bins loaded from here
    DECLARE @Always     datetime2(0) = CAST('1900-01-01' AS datetime2(0));
    DECLARE @NoEnd      datetime2(0) = CAST('9999-12-31' AS datetime2(0));

    IF OBJECT_ID('tempdb..#TraceLot') IS NULL OR OBJECT_ID('tempdb..#TraceBin') IS NULL
       OR OBJECT_ID('tempdb..#TraceShip') IS NULL
        THROW 50031, 'lot.usp_BuildTrace is called only by the trace procedures.', 1;

    INSERT INTO lot.TraceRun (TenantID, SupplierID, SupplierLotCode)
    VALUES (@TenantID, @SupplierID, @SupplierLotCode);
    SET @RunID = SCOPE_IDENTITY();

    CREATE TABLE #Shared (
        LocationID    int          NOT NULL PRIMARY KEY
    );
    CREATE TABLE #TraceOrder (
        WorkOrderID   int          NOT NULL PRIMARY KEY,
        PassNo        int          NOT NULL
    );
    CREATE TABLE #FoundLot (
        LotID         int          NOT NULL,
        FromUtc       datetime2(0) NOT NULL
    );
    CREATE TABLE #Entry (                                      -- affected material going into a bin
        LocationID    int          NOT NULL,
        TxnID         bigint       NOT NULL,
        EnterUtc      datetime2(0) NOT NULL,
        LevelNo       int          NOT NULL,
        FromBin       int          NOT NULL
    );
    CREATE TABLE #Span (
        LocationID    int          NOT NULL,
        CleanID       int          NOT NULL,
        EnterUtc      datetime2(0) NOT NULL,
        ClearUtc      datetime2(0) NOT NULL,
        LevelNo       int          NOT NULL
    );
    CREATE TABLE #BinTxn (                                     -- live transactions at silos and bins
        TxnID         bigint       NOT NULL PRIMARY KEY NONCLUSTERED,
        TxnType       char(3)      COLLATE DATABASE_DEFAULT NOT NULL,
        LotID         int          NOT NULL,
        LocationID    int          NOT NULL,
        WorkOrderID   int          NULL,
        ShipmentID    int          NULL,
        Qty           decimal(14,4) NOT NULL,
        Uom           varchar(4)   COLLATE DATABASE_DEFAULT NOT NULL,
        TxnUtc        datetime2(0) NOT NULL,
        IssueMethod   char(1)      COLLATE DATABASE_DEFAULT NULL,
        VoidOfTxnID   bigint       NULL,
        RefNo         varchar(30)  COLLATE DATABASE_DEFAULT NULL,
        INDEX IX_BinTxn CLUSTERED (LocationID, TxnUtc)
    );
    CREATE TABLE #VoidRow (
        TxnID         bigint       NOT NULL PRIMARY KEY,
        VoidOfTxnID   bigint       NOT NULL
    );
    CREATE TABLE #BinDraw (                                    -- orders that drew from a bin, and when
        LocationID    int          NOT NULL,
        WorkOrderID   int          NOT NULL,
        FromUtc       datetime2(0) NOT NULL,
        ToUtc         datetime2(0) NOT NULL,
        INDEX IX_BinDraw CLUSTERED (LocationID, FromUtc)
    );
    CREATE TABLE #BinOut (                                     -- moved out of a bin, or shipped and returned
        LocationID    int          NOT NULL,
        OutUtc        datetime2(0) NOT NULL,
        LotID         int          NOT NULL,
        ToTxnID       bigint       NOT NULL,
        ToLocationID  int          NOT NULL,
        ToUtc         datetime2(0) NOT NULL
    );
    CREATE TABLE #LotBreak (
        LocationID    int          NOT NULL,
        CleanID       int          NOT NULL,
        StartedUtc    datetime2(0) NOT NULL,
        ReleasedUtc   datetime2(0) NOT NULL
    );

    INSERT INTO #Shared (LocationID)
    SELECT c.LocationID
    FROM   ref.Location AS c
    WHERE  c.TenantID = @TenantID
      AND  c.IsShared = 1;

    -- ---- The recalled lots -----------------------------------------------
    SET @Code = REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(@SupplierLotCode,
                ' ', ''), CHAR(9), ''), '-', ''), '.', ''), '/', ''), '_', '');

    INSERT INTO #TraceLot (LotID, LevelNo, FromUtc, PassNo)
    SELECT l.LotID, 0, @Always, 0
    FROM   inv.Lot AS l
    WHERE  l.TenantID = @TenantID
      AND  REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(l.SupplierLotCode,
           ' ', ''), CHAR(9), ''), '-', ''), '.', ''), '/', ''), '_', '') = @Code
      AND  @Code <> ''
      AND  (   @SupplierID IS NULL
            OR l.SupplierID = @SupplierID
            OR l.SupplierID IS NULL
            OR EXISTS (SELECT 1
                       FROM   inv.Lot AS o
                       WHERE  o.TenantID = @TenantID
                         AND  o.SupplierID = @SupplierID
                         AND  o.ItemID = l.ItemID)
            OR NOT EXISTS (SELECT 1
                           FROM   inv.Lot AS o
                           WHERE  o.TenantID = @TenantID
                             AND  o.SupplierID = @SupplierID))
    OPTION (RECOMPILE);

    SELECT @LoadFrom = MIN(t.TxnUtc)
    FROM   #TraceLot AS h
    JOIN   inv.InvTxn AS t
           ON t.TenantID = @TenantID AND t.LotID = h.LotID
    OPTION (RECOMPILE);

    -- ---- Follow it forward, one pass per production step -------------------
    -- Each lot and order is taken up once. A lot or bin is taken up again only
    -- if it proves to have been affected from an earlier time, so the loop ends.
    WHILE EXISTS (SELECT 1 FROM #TraceLot AS h WHERE h.PassNo = @PassNo)
       OR EXISTS (SELECT 1 FROM #TraceOrder AS w WHERE w.PassNo = @PassNo)
       OR EXISTS (SELECT 1 FROM #Entry AS e)
    BEGIN
        -- 1. Affected material going into silos and bins
        INSERT INTO #Entry (LocationID, TxnID, EnterUtc, LevelNo, FromBin)
        SELECT t.LocationID, t.TxnID, t.TxnUtc, h.LevelNo, 0
        FROM   #TraceLot AS h
        JOIN   inv.InvTxn AS t
               ON t.TenantID = @TenantID AND t.LotID = h.LotID
        JOIN   #Shared AS s
               ON s.LocationID = t.LocationID
        WHERE  h.PassNo = @PassNo
          AND  t.Qty > 0
          AND  (   (h.FromUtc = @Always AND t.TxnType IN ('OPN', 'RCV', 'PRD', 'MOV', 'RTN'))
                OR (t.TxnUtc >= h.FromUtc AND t.TxnType IN ('MOV', 'RTN')))
        OPTION (RECOMPILE);

        INSERT INTO #Entry (LocationID, TxnID, EnterUtc, LevelNo, FromBin)
        SELECT t.LocationID, t.TxnID, t.TxnUtc, w.PassNo, 0
        FROM   #TraceOrder AS w
        JOIN   inv.InvTxn AS t
               ON t.TenantID = @TenantID AND t.WorkOrderID = w.WorkOrderID AND t.TxnType = 'PRD'
        JOIN   #Shared AS s
               ON s.LocationID = t.LocationID
        WHERE  w.PassNo = @PassNo
          AND  t.Qty > 0
        OPTION (RECOMPILE);

        -- 2. Load silo and bin history the first time it is needed. LocationID is
        --    not indexed, so this reads the tenant's transactions once. It is
        --    repeated only if an earlier entry turns up.
        IF EXISTS (SELECT 1 FROM #Entry AS e WHERE e.EnterUtc < @LoadFrom)
            SELECT @LoadFrom = MIN(e.EnterUtc) FROM #Entry AS e;

        IF EXISTS (SELECT 1 FROM #Entry AS e) AND (@LoadedFrom IS NULL OR @LoadFrom < @LoadedFrom)
        BEGIN
            SET @LoadedFrom = @LoadFrom;
            TRUNCATE TABLE #BinTxn;
            TRUNCATE TABLE #VoidRow;
            TRUNCATE TABLE #BinDraw;
            TRUNCATE TABLE #BinOut;
            TRUNCATE TABLE #LotBreak;

            INSERT INTO #BinTxn (TxnID, TxnType, LotID, LocationID, WorkOrderID, ShipmentID,
                                 Qty, Uom, TxnUtc, IssueMethod, VoidOfTxnID, RefNo)
            SELECT t.TxnID, t.TxnType, t.LotID, t.LocationID, t.WorkOrderID, t.ShipmentID,
                   t.Qty, t.Uom, t.TxnUtc, t.IssueMethod, t.VoidOfTxnID, t.RefNo
            FROM   inv.InvTxn AS t
            JOIN   #Shared AS s
                   ON s.LocationID = t.LocationID
            WHERE  t.TenantID = @TenantID
              AND  t.TxnUtc >= @LoadedFrom
            OPTION (RECOMPILE);

            -- Voids. An original is dead if the chain of voids on it is odd:
            -- void = dead, void of the void = live. Each row is voided at most
            -- once, so this is a straight chain.
            INSERT INTO #VoidRow (TxnID, VoidOfTxnID)
            SELECT b.TxnID, b.VoidOfTxnID
            FROM   #BinTxn AS b
            WHERE  b.VoidOfTxnID IS NOT NULL;

            WITH Chain AS (
                SELECT v.VoidOfTxnID AS RootID, v.TxnID, 1 AS Depth
                FROM   #VoidRow AS v
                JOIN   #BinTxn AS r
                       ON r.TxnID = v.VoidOfTxnID AND r.VoidOfTxnID IS NULL
                UNION ALL
                SELECT c.RootID, v.TxnID, c.Depth + 1
                FROM   Chain AS c
                JOIN   #VoidRow AS v
                       ON v.VoidOfTxnID = c.TxnID
            )
            DELETE FROM #BinTxn
            WHERE  VoidOfTxnID IS NOT NULL
               OR  TxnID IN (SELECT c.RootID FROM Chain AS c GROUP BY c.RootID HAVING MAX(c.Depth) % 2 = 1);

            INSERT INTO #BinDraw (LocationID, WorkOrderID, FromUtc, ToUtc)
            SELECT b.LocationID, b.WorkOrderID, b.TxnUtc, b.TxnUtc          -- scanned
            FROM   #BinTxn AS b
            WHERE  b.TxnType = 'ISS'
              AND  b.IssueMethod = 'S'
              AND  b.WorkOrderID IS NOT NULL
            UNION
            SELECT b.LocationID, b.WorkOrderID, w.StartUtc, ISNULL(w.CloseUtc, @NoEnd)   -- backflush posted
            FROM   #BinTxn AS b
            JOIN   inv.WorkOrder AS w
                   ON w.TenantID = @TenantID AND w.WorkOrderID = b.WorkOrderID
            WHERE  b.TxnType = 'ISS'
              AND  ISNULL(b.IssueMethod, 'B') <> 'S'
            UNION
            SELECT m.SourceLocationID, m.WorkOrderID, w.StartUtc, ISNULL(w.CloseUtc, @NoEnd)  -- backflush planned
            FROM   inv.WorkOrder AS w
            JOIN   inv.WorkOrderMaterial AS m
                   ON m.TenantID = @TenantID AND m.WorkOrderID = w.WorkOrderID AND m.IssueMethod = 'B'
            JOIN   #Shared AS s
                   ON s.LocationID = m.SourceLocationID
            WHERE  w.TenantID = @TenantID
              AND  (w.CloseUtc IS NULL OR w.CloseUtc >= @LoadedFrom)
            OPTION (RECOMPILE);

            -- The other half of each move out of a bin, and goods shipped from a
            -- bin that came back.
            INSERT INTO #BinOut (LocationID, OutUtc, LotID, ToTxnID, ToLocationID, ToUtc)
            SELECT b.LocationID, b.TxnUtc, d.LotID, d.TxnID, d.LocationID, d.TxnUtc
            FROM   #BinTxn AS b
            JOIN   inv.InvTxn AS d
                   ON d.TenantID = @TenantID AND d.LotID = b.LotID AND d.TxnType = 'MOV'
                  AND d.TxnUtc = b.TxnUtc AND d.Qty = -b.Qty AND d.Uom = b.Uom
                  AND d.LocationID <> b.LocationID AND ISNULL(d.RefNo, '') = ISNULL(b.RefNo, '')
            WHERE  b.TxnType = 'MOV'
              AND  b.Qty < 0
            UNION ALL
            SELECT b.LocationID, b.TxnUtc, d.LotID, d.TxnID, d.LocationID, d.TxnUtc
            FROM   #BinTxn AS b
            JOIN   inv.InvTxn AS d
                   ON d.TenantID = @TenantID AND d.LotID = b.LotID AND d.TxnType = 'RTN'
                  AND d.Qty > 0 AND d.TxnUtc >= b.TxnUtc
                  AND (d.ShipmentID = b.ShipmentID OR d.ShipmentID IS NULL)
            WHERE  b.TxnType = 'SHP'
              AND  b.Qty < 0
            OPTION (RECOMPILE);

            -- Wet cleans that count as a lot break
            INSERT INTO #LotBreak (LocationID, CleanID, StartedUtc, ReleasedUtc)
            SELECT k.LocationID, k.CleanID, k.StartedUtc, k.ReleasedUtc
            FROM  (SELECT c.LocationID,
                          c.CleanID,
                          CAST(c.StartedAt   AT TIME ZONE 'Central Standard Time' AT TIME ZONE 'UTC' AS datetime2(0)) AS StartedUtc,
                          CAST(c.CompletedAt AT TIME ZONE 'Central Standard Time' AT TIME ZONE 'UTC' AS datetime2(0)) AS CompletedUtc,
                          CAST(c.ReleasedAt  AT TIME ZONE 'Central Standard Time' AT TIME ZONE 'UTC' AS datetime2(0)) AS ReleasedUtc
                   FROM   san.CleanLog AS c
                   WHERE  c.TenantID = @TenantID
                     AND  c.CleanType = 'WET'
                     AND  c.SwabResult LIKE 'PASS%'
                     AND  c.CompletedAt >= c.StartedAt
                     AND  c.ReleasedAt >= c.CompletedAt) AS k
            WHERE  k.StartedUtc >= @LoadedFrom
              AND  NOT EXISTS (SELECT 1
                               FROM   #BinTxn AS b
                               WHERE  b.LocationID = k.LocationID
                                 AND  b.TxnUtc >= k.StartedUtc
                                 AND  b.TxnUtc < k.CompletedUtc
                                 AND  b.TxnType NOT IN ('ADJ', 'ISS'))
              AND  NOT EXISTS (SELECT 1
                               FROM   #BinDraw AS d
                               WHERE  d.LocationID = k.LocationID
                                 AND  d.FromUtc >= k.StartedUtc
                                 AND  d.FromUtc < k.CompletedUtc)
            OPTION (RECOMPILE);
        END;

        -- 3. Open the affected period, or start it earlier. Voided entries are
        --    dropped. A move between two bins counts only when the first bin was
        --    affected at the time (step 6).
        DELETE FROM #Entry
        WHERE  NOT EXISTS (SELECT 1 FROM #BinTxn AS b WHERE b.TxnID = #Entry.TxnID)
           OR  (FromBin = 0
                AND EXISTS (SELECT 1
                            FROM   #BinOut AS o
                            JOIN   #BinTxn AS b
                                   ON b.TxnID = o.ToTxnID AND b.TxnType = 'MOV'
                            WHERE  o.ToTxnID = #Entry.TxnID));

        INSERT INTO #Span (LocationID, CleanID, EnterUtc, ClearUtc, LevelNo)
        SELECT e.LocationID, ISNULL(k.CleanID, -1), MIN(e.EnterUtc),
               MIN(ISNULL(k.ReleasedUtc, @NoEnd)), MIN(e.LevelNo)
        FROM   #Entry AS e
        OUTER APPLY (SELECT TOP (1) r.CleanID, r.ReleasedUtc
                     FROM   #LotBreak AS r
                     WHERE  r.LocationID = e.LocationID
                       AND  r.StartedUtc >= e.EnterUtc
                     ORDER BY r.StartedUtc, r.CleanID) AS k
        GROUP BY e.LocationID, ISNULL(k.CleanID, -1);

        UPDATE #TraceBin
        SET    EnterUtc = (SELECT s.EnterUtc
                           FROM   #Span AS s
                           WHERE  s.LocationID = #TraceBin.LocationID AND s.CleanID = #TraceBin.CleanID),
               PassNo   = @PassNo
        WHERE  EXISTS (SELECT 1
                       FROM   #Span AS s
                       WHERE  s.LocationID = #TraceBin.LocationID AND s.CleanID = #TraceBin.CleanID
                         AND  s.EnterUtc < #TraceBin.EnterUtc);

        INSERT INTO #TraceBin (LocationID, CleanID, LevelNo, EnterUtc, ClearUtc, PassNo)
        SELECT s.LocationID, s.CleanID, s.LevelNo, s.EnterUtc, s.ClearUtc, @PassNo
        FROM   #Span AS s
        WHERE  NOT EXISTS (SELECT 1
                           FROM   #TraceBin AS b
                           WHERE  b.LocationID = s.LocationID AND b.CleanID = s.CleanID);

        TRUNCATE TABLE #Entry;
        TRUNCATE TABLE #Span;

        -- 4. Orders that took an affected lot from a rack, or drew from an affected bin
        INSERT INTO #TraceOrder (WorkOrderID, PassNo)
        SELECT DISTINCT x.WorkOrderID, @PassNo + 1
        FROM  (SELECT t.WorkOrderID
               FROM   #TraceLot AS h
               JOIN   inv.InvTxn AS t
                      ON t.TenantID = @TenantID AND t.LotID = h.LotID AND t.TxnType = 'ISS'
               WHERE  h.PassNo = @PassNo
                 AND  t.WorkOrderID IS NOT NULL
                 AND  NOT EXISTS (SELECT 1 FROM #Shared AS s WHERE s.LocationID = t.LocationID)
               GROUP BY t.LotID, t.WorkOrderID, t.Uom, h.FromUtc
               HAVING SUM(t.Qty) < 0 AND MAX(t.TxnUtc) >= h.FromUtc          -- voids net to nothing
               UNION ALL
               SELECT d.WorkOrderID
               FROM   #TraceBin AS b
               JOIN   #BinDraw AS d
                      ON d.LocationID = b.LocationID
                     AND d.FromUtc < b.ClearUtc AND d.ToUtc >= b.EnterUtc
               WHERE  b.PassNo = @PassNo) AS x
        WHERE  NOT EXISTS (SELECT 1 FROM #TraceOrder AS w WHERE w.WorkOrderID = x.WorkOrderID)
        OPTION (RECOMPILE);

        -- 5. Lots those orders were packed under, and lots moved out of an affected bin
        INSERT INTO #FoundLot (LotID, FromUtc)
        SELECT t.LotID, @Always
        FROM   #TraceOrder AS w
        JOIN   inv.InvTxn AS t
               ON t.TenantID = @TenantID AND t.WorkOrderID = w.WorkOrderID AND t.TxnType = 'PRD'
        WHERE  w.PassNo = @PassNo + 1
          AND  NOT EXISTS (SELECT 1 FROM #Shared AS s WHERE s.LocationID = t.LocationID)
        GROUP BY t.LotID, t.WorkOrderID, t.Uom
        HAVING SUM(t.Qty) > 0
        OPTION (RECOMPILE);

        -- Anything else made here under the same lot code (plan 3.2)
        INSERT INTO #FoundLot (LotID, FromUtc)
        SELECT DISTINCT n.LotID, @Always
        FROM   #FoundLot AS f
        JOIN   inv.Lot AS l
               ON l.TenantID = @TenantID AND l.LotID = f.LotID
        JOIN   inv.Lot AS n
               ON n.TenantID = @TenantID AND n.LotCode = l.LotCode AND n.LotID <> l.LotID
        WHERE  n.SupplierID IS NULL
          AND  n.SupplierLotCode IS NULL
        OPTION (RECOMPILE);

        INSERT INTO #FoundLot (LotID, FromUtc)
        SELECT o.LotID, o.ToUtc
        FROM   #TraceBin AS b
        JOIN   #BinOut AS o
               ON o.LocationID = b.LocationID
              AND o.OutUtc >= b.EnterUtc AND o.OutUtc < b.ClearUtc
        WHERE  b.PassNo = @PassNo
          AND  NOT EXISTS (SELECT 1 FROM #Shared AS s WHERE s.LocationID = o.ToLocationID);

        UPDATE #TraceLot
        SET    FromUtc = (SELECT MIN(f.FromUtc) FROM #FoundLot AS f WHERE f.LotID = #TraceLot.LotID),
               PassNo  = @PassNo + 1
        WHERE  EXISTS (SELECT 1
                       FROM   #FoundLot AS f
                       WHERE  f.LotID = #TraceLot.LotID AND f.FromUtc < #TraceLot.FromUtc);

        INSERT INTO #TraceLot (LotID, LevelNo, FromUtc, PassNo)
        SELECT f.LotID, @PassNo + 1, MIN(f.FromUtc), @PassNo + 1
        FROM   #FoundLot AS f
        WHERE  NOT EXISTS (SELECT 1 FROM #TraceLot AS h WHERE h.LotID = f.LotID)
        GROUP BY f.LotID;

        TRUNCATE TABLE #FoundLot;

        -- 6. Moves from an affected bin into another bin: taken up on the next pass
        INSERT INTO #Entry (LocationID, TxnID, EnterUtc, LevelNo, FromBin)
        SELECT o.ToLocationID, o.ToTxnID, o.ToUtc, @PassNo + 1, 1
        FROM   #TraceBin AS b
        JOIN   #BinOut AS o
               ON o.LocationID = b.LocationID
              AND o.OutUtc >= b.EnterUtc AND o.OutUtc < b.ClearUtc
        JOIN   #Shared AS s
               ON s.LocationID = o.ToLocationID
        WHERE  b.PassNo = @PassNo;

        SET @PassNo = @PassNo + 1;
    END;

    -- ---- Lots affected only while in a silo or bin --------------------------
    -- FromUtc = @NoEnd: stock of the same lot on a rack is not affected.
    INSERT INTO #TraceLot (LotID, LevelNo, FromUtc, PassNo)
    SELECT x.LotID, MIN(x.LevelNo), @NoEnd, @PassNo
    FROM  (SELECT t.LotID, b.LevelNo + 1 AS LevelNo
           FROM   #TraceBin AS b
           JOIN   #BinTxn AS t
                  ON t.LocationID = b.LocationID
                 AND t.TxnUtc >= b.EnterUtc AND t.TxnUtc < b.ClearUtc
           UNION ALL
           SELECT t.LotID, b.LevelNo + 1                                    -- already in it on the books
           FROM   #TraceBin AS b
           JOIN   inv.InvTxn AS t
                  ON t.TenantID = @TenantID AND t.LocationID = b.LocationID AND t.TxnUtc < b.EnterUtc
           JOIN   inv.Lot AS l
                  ON l.TenantID = @TenantID AND l.LotID = t.LotID
           LEFT JOIN ref.ItemUom AS u
                  ON u.TenantID = @TenantID AND u.ItemID = l.ItemID AND u.Uom = t.Uom
           GROUP BY b.LocationID, b.CleanID, b.LevelNo, t.LotID
           HAVING SUM(t.Qty * ISNULL(u.LbPerUom, 1)) > 0) AS x
    WHERE  NOT EXISTS (SELECT 1 FROM #TraceLot AS h WHERE h.LotID = x.LotID)
    GROUP BY x.LotID
    OPTION (RECOMPILE);

    -- ---- Shipments ----------------------------------------------------------
    -- Cancelled loads net to nothing and drop out. From a bin, only loads drawn
    -- in an affected period are kept.
    INSERT INTO #TraceShip (LotID, ShipmentID, LocationID, ShippedLb)
    SELECT x.LotID, x.ShipmentID, x.LocationID, x.ShippedLb
    FROM  (SELECT h.LotID,
                  h.FromUtc,
                  t.ShipmentID,
                  t.LocationID,
                  MIN(t.TxnUtc) AS FirstUtc,
                  MAX(t.TxnUtc) AS LastUtc,
                  SUM(-t.Qty * ISNULL(u.LbPerUom, 0)) AS ShippedLb
           FROM   #TraceLot AS h
           JOIN   inv.InvTxn AS t
                  ON t.TenantID = @TenantID AND t.LotID = h.LotID AND t.TxnType = 'SHP'
           JOIN   inv.Lot AS l
                  ON l.TenantID = @TenantID AND l.LotID = h.LotID
           LEFT JOIN ref.ItemUom AS u
                  ON u.TenantID = @TenantID AND u.ItemID = l.ItemID AND u.Uom = t.Uom
           GROUP BY h.LotID, h.FromUtc, t.ShipmentID, t.LocationID
           HAVING SUM(t.Qty) < 0) AS x
    WHERE  (    x.LastUtc >= x.FromUtc
            AND NOT EXISTS (SELECT 1 FROM #Shared AS s WHERE s.LocationID = x.LocationID))
       OR  EXISTS (SELECT 1
                   FROM   #TraceBin AS b
                   WHERE  b.LocationID = x.LocationID
                     AND  x.FirstUtc < b.ClearUtc AND x.LastUtc >= b.EnterUtc)
    OPTION (RECOMPILE);

    SELECT @LotCount = COUNT(*) FROM #TraceLot AS h;

    UPDATE lot.TraceRun
    SET    EndedUtc = SYSUTCDATETIME(), LotCount = @LotCount
    WHERE  TraceRunID = @RunID;
END;
GO

-- ==========================================================================
-- lot.usp_TraceConsignees
-- 2026-08-13  JG   Created (CHG-0826-14)
--
-- Every shipment of affected product: one row per BOL and lot. Same inputs as
-- lot.usp_TraceForward; run it once for each lot code on a notice. Includes
-- feed and by-product loads and goods re-sent after a return. Cancelled loads
-- are not listed. ReturnedLb is what came back against that BOL and lot.
-- ShippedLb totals agree with QtyShippedLb in lot.usp_TraceForward.
-- Departs from DB-004 3.1 and 6.1: see lot.usp_BuildTrace.
-- It cannot be captured with INSERT...EXEC by a procedure that is itself
-- captured that way (Msg 8164).
-- ==========================================================================
CREATE OR ALTER PROCEDURE lot.usp_TraceConsignees
    @TenantID        int,
    @SupplierID      int,
    @SupplierLotCode varchar(30)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    CREATE TABLE #TraceLot (
        LotID      int          NOT NULL PRIMARY KEY,
        LevelNo    int          NOT NULL,
        FromUtc    datetime2(0) NOT NULL,
        PassNo     int          NOT NULL
    );
    CREATE TABLE #TraceBin (
        LocationID int          NOT NULL,
        CleanID    int          NOT NULL,
        LevelNo    int          NOT NULL,
        EnterUtc   datetime2(0) NOT NULL,
        ClearUtc   datetime2(0) NOT NULL,
        PassNo     int          NOT NULL,
        PRIMARY KEY (LocationID, CleanID)
    );
    CREATE TABLE #TraceShip (
        LotID      int          NOT NULL,
        ShipmentID int          NULL,
        LocationID int          NOT NULL,
        ShippedLb  decimal(18,4) NOT NULL
    );

    EXEC lot.usp_BuildTrace @TenantID, @SupplierID, @SupplierLotCode;

    SELECT   c.CustomerNo,
             c.CustomerName,
             c.City,
             c.State,
             s.BOLNo,
             s.ShipDate,
             s.Carrier,
             it.ItemCode,
             it.Description AS ItemDescription,
             l.LotCode,
             x.LotID,
             h.LevelNo,
             CAST(x.ShippedLb AS decimal(18,2)) AS ShippedLb,
             CAST(ISNULL(r.ReturnedLb, 0) AS decimal(18,2)) AS ReturnedLb
    FROM    (SELECT p.LotID, p.ShipmentID, SUM(p.ShippedLb) AS ShippedLb
             FROM   #TraceShip AS p
             GROUP BY p.LotID, p.ShipmentID) AS x
    JOIN     #TraceLot AS h
             ON h.LotID = x.LotID
    JOIN     inv.Lot AS l
             ON l.TenantID = @TenantID AND l.LotID = x.LotID
    JOIN     ref.Item AS it
             ON it.TenantID = @TenantID AND it.ItemID = l.ItemID
    LEFT JOIN inv.Shipment AS s                  -- LEFT: a load with no header or customer still shows
             ON s.TenantID = @TenantID AND s.ShipmentID = x.ShipmentID
    LEFT JOIN ref.Customer AS c
             ON c.TenantID = @TenantID AND c.CustomerID = s.CustomerID
    OUTER APPLY (SELECT SUM(t.Qty * ISNULL(u.LbPerUom, 0)) AS ReturnedLb
                 FROM   inv.InvTxn AS t
                 LEFT JOIN ref.ItemUom AS u
                        ON u.TenantID = @TenantID AND u.ItemID = l.ItemID AND u.Uom = t.Uom
                 WHERE  t.TenantID = @TenantID
                   AND  t.LotID = x.LotID
                   AND  t.TxnType = 'RTN'
                   AND  t.ShipmentID = x.ShipmentID) AS r
    ORDER BY c.CustomerName, s.ShipDate, s.BOLNo, l.LotCode
    OPTION (RECOMPILE);
END;
GO

-- ==========================================================================
-- lot.usp_TraceForward
-- 2016-11-02  JTW  Created
-- 2019-04-18  JTW  DB-004 pass: NOLOCK added
-- 2026-03-06  SB   Run logging (lot.TraceRun)
-- 2026-08-13  JG   CHG-0826-14: rewritten on lot.usp_BuildTrace. Finishes on
--                  rework loops; follows silos and bins by time; nets voids;
--                  finds resold lots and lot codes keyed differently.
--
-- Contract unchanged: same parameters, same eight columns, order and types, one
-- row per lot. Called by the 7.4 desktop client (reads by position), Recall
-- Summary.rpt and lot.usp_RecallPacket (INSERT...EXEC).
--   LevelNo        steps from the recalled lot
--   QtyProducedLb  pounds received or packed, whole lot. Opening balances are
--                  now counted; they used to show as 0.
--   QtyShippedLb   affected pounds shipped
--   QtyOnHandLb    affected pounds on the books now
-- For a lot that was affected only while in a silo or bin, shipped and on hand
-- cover that part alone, so clean rack stock of the same lot is not held.
-- Departs from DB-004 3.1 and 6.1: see lot.usp_BuildTrace.
-- ==========================================================================
CREATE OR ALTER PROCEDURE lot.usp_TraceForward
    @TenantID        int,
    @SupplierID      int,
    @SupplierLotCode varchar(30)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @NoEnd datetime2(0) = CAST('9999-12-31' AS datetime2(0));

    CREATE TABLE #TraceLot (
        LotID      int          NOT NULL PRIMARY KEY,
        LevelNo    int          NOT NULL,
        FromUtc    datetime2(0) NOT NULL,
        PassNo     int          NOT NULL
    );
    CREATE TABLE #TraceBin (
        LocationID int          NOT NULL,
        CleanID    int          NOT NULL,
        LevelNo    int          NOT NULL,
        EnterUtc   datetime2(0) NOT NULL,
        ClearUtc   datetime2(0) NOT NULL,
        PassNo     int          NOT NULL,
        PRIMARY KEY (LocationID, CleanID)
    );
    CREATE TABLE #TraceShip (
        LotID      int          NOT NULL,
        ShipmentID int          NULL,
        LocationID int          NOT NULL,
        ShippedLb  decimal(18,4) NOT NULL
    );

    EXEC lot.usp_BuildTrace @TenantID, @SupplierID, @SupplierLotCode;

    SELECT   h.LevelNo,
             h.LotID,
             l.LotCode,
             it.ItemCode,
             it.Description AS ItemDescription,
             CAST(ISNULL(q.ProducedLb, 0) AS decimal(18,2)) AS QtyProducedLb,
             CAST(ISNULL(p.ShippedLb, 0)  AS decimal(18,2)) AS QtyShippedLb,
             CAST(ISNULL(q.OnHandLb, 0)   AS decimal(18,2)) AS QtyOnHandLb
    FROM     #TraceLot AS h
    JOIN     inv.Lot AS l
             ON l.TenantID = @TenantID AND l.LotID = h.LotID
    JOIN     ref.Item AS it
             ON it.TenantID = @TenantID AND it.ItemID = l.ItemID
    LEFT JOIN (SELECT g.LotID,
                      SUM(CASE WHEN t.TxnType IN ('OPN', 'RCV', 'PRD')
                               THEN t.Qty * ISNULL(u.LbPerUom, 0) ELSE 0 END) AS ProducedLb,
                      SUM(CASE WHEN ISNULL(c.IsShared, 0) = 0 AND g.FromUtc < @NoEnd
                               THEN t.Qty * ISNULL(u.LbPerUom, 0)            -- on a rack
                               WHEN c.IsShared = 1 AND b.LocationID IS NOT NULL
                               THEN t.Qty * ISNULL(u.LbPerUom, 0)            -- in a bin still affected
                               ELSE 0 END) AS OnHandLb
               FROM   #TraceLot AS g
               JOIN   inv.InvTxn AS t
                      ON t.TenantID = @TenantID AND t.LotID = g.LotID
               JOIN   inv.Lot AS k
                      ON k.TenantID = @TenantID AND k.LotID = g.LotID
               LEFT JOIN ref.ItemUom AS u
                      ON u.TenantID = @TenantID AND u.ItemID = k.ItemID AND u.Uom = t.Uom
               LEFT JOIN ref.Location AS c
                      ON c.TenantID = @TenantID AND c.LocationID = t.LocationID
               LEFT JOIN #TraceBin AS b
                      ON b.LocationID = t.LocationID AND b.ClearUtc = @NoEnd
               GROUP BY g.LotID) AS q
             ON q.LotID = h.LotID
    LEFT JOIN (SELECT x.LotID, SUM(x.ShippedLb) AS ShippedLb
               FROM   #TraceShip AS x
               GROUP BY x.LotID) AS p
             ON p.LotID = h.LotID
    ORDER BY h.LevelNo, l.LotCode
    OPTION (RECOMPILE);
END;
GO

-- CREATE OR ALTER keeps the existing grants on lot.usp_TraceForward.
GRANT EXECUTE ON OBJECT::lot.usp_TraceConsignees TO LotLineApp, LotLineReports, Support_RO;
GO

-- --------------------------------------------------------------------------
-- Checks before the commit. A failure here undoes everything.
-- --------------------------------------------------------------------------
IF @@TRANCOUNT <> 1
    THROW 50030, 'CHG-0826-14: the transaction was lost. Check the log above; nothing has been committed here.', 1;

IF (SELECT COUNT(*)
    FROM   sys.sql_modules AS m
    WHERE  m.object_id IN (OBJECT_ID('lot.usp_BuildTrace'), OBJECT_ID('lot.usp_TraceConsignees'),
                           OBJECT_ID('lot.usp_TraceForward'))
      AND  m.uses_quoted_identifier = 1
      AND  m.uses_ansi_nulls = 1) <> 3
    THROW 50030, 'CHG-0826-14: a procedure is missing or was created with the wrong SET options.', 1;

IF (SELECT COUNT(*)
    FROM   sys.database_permissions AS p
    JOIN   sys.database_principals AS r ON r.principal_id = p.grantee_principal_id
    WHERE  p.class = 1
      AND  p.major_id = OBJECT_ID('lot.usp_TraceConsignees')
      AND  p.type = 'EX'
      AND  p.state IN ('G', 'W')
      AND  r.name IN ('LotLineApp', 'LotLineReports', 'Support_RO')) <> 3
    THROW 50030, 'CHG-0826-14: a role is missing EXECUTE on lot.usp_TraceConsignees.', 1;

COMMIT TRANSACTION;
PRINT 'CHG-0826-14 committed.';
GO

-- For the log
SELECT   CAST(SCHEMA_NAME(o.schema_id) + '.' + o.name AS varchar(40)) AS ObjectName,
         m.uses_ansi_nulls, m.uses_quoted_identifier, o.create_date, o.modify_date
FROM     sys.objects AS o
JOIN     sys.sql_modules AS m ON m.object_id = o.object_id
WHERE    o.object_id IN (OBJECT_ID('lot.usp_BuildTrace'), OBJECT_ID('lot.usp_TraceConsignees'),
                         OBJECT_ID('lot.usp_TraceForward'), OBJECT_ID('lot.usp_RecallPacket'))
ORDER BY ObjectName;
GO

SELECT   CAST(OBJECT_NAME(p.major_id) AS varchar(30)) AS ProcedureName,
         CAST(r.name AS varchar(30)) AS RoleName, p.permission_name, p.state_desc
FROM     sys.database_permissions AS p
JOIN     sys.database_principals AS r ON r.principal_id = p.grantee_principal_id
WHERE    p.class = 1
  AND    p.major_id IN (OBJECT_ID('lot.usp_TraceForward'), OBJECT_ID('lot.usp_TraceConsignees'),
                        OBJECT_ID('lot.usp_RecallPacket'))
ORDER BY ProcedureName, RoleName;
GO

/* ---------------------------------------------------------------------------
   Checks on the night, after "CHG-0826-14 committed." Use sqlcmd with -I, or
   SSMS. Every run writes one row to lot.TraceRun, as it does today.

   1. Log: four procedures, both flags 1. TraceForward and TraceConsignees:
      LotLineApp, LotLineReports, Support_RO. RecallPacket: LotLineApp, Support_RO.

   2. Sheffield, tenant 14, supplier 22. Expected rows on the 12 Aug extract:
                                              HW26049B    HW26051S
        EXEC lot.usp_TraceForward 14, 22, ...      114          22
        EXEC lot.usp_TraceConsignees 14, 22, ...   292          40
      More rows are expected by Friday, because Line 3 kept running. A lot on
      sheet 5 of Sheffield_trace.xlsx that is missing here is a failure. Send
      both results to J. Greene either way: they extend the workbook.

   3. Time each run. The callers give up at 30 seconds. Then time a recent bulk
      or silo lot for tenant 3, the largest:
        SELECT TOP (5) l.SupplierID, l.SupplierLotCode, l.CreatedUtc
        FROM   inv.Lot AS l
        JOIN   inv.InvTxn AS t ON t.TenantID = l.TenantID AND t.LotID = l.LotID AND t.TxnType = 'RCV'
        JOIN   ref.Location AS c ON c.TenantID = t.TenantID AND c.LocationID = t.LocationID AND c.IsShared = 1
        WHERE  l.TenantID = 3 AND l.CreatedUtc < DATEADD(MONTH, -2, SYSUTCDATETIME())
        ORDER BY l.CreatedUtc DESC;
      Watch blocking while it runs. Scanners should not wait.

   4. As real users, not as the deployment account: the trace grid in the desktop
      client, Recall > Print packet, and Recall Summary.rpt, all for HW26051S.
      Print packet saves a packet, as it does today.

   5. SELECT TOP (10) * FROM lot.TraceRun ORDER BY TraceRunID DESC;
      Every run above has EndedUtc and LotCount filled in.

   Back out if 1, 2, 4 or 5 fails, or if scanners are blocked. If only tenant 3
   is slow, leave it in: run that trace by hand with no time limit and tell
   J. Greene.
   --------------------------------------------------------------------------- */
