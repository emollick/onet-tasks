# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-0826-14.sql

[Open the file](output/CHG-0826-14.sql) · SQL code, 40 KB

```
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


… (the rest is in the original file)
```

## Cover\_note.docx

[Open the file](output/Cover_note.docx) · Word document, 39 KB

**To:** Maxine Graham **From:** Jacob Greene **Date:** August 13, 2026 **Ticket:** 48117

**Please call Ms. Pruitt today rather than Friday.** Ten affected finished lots, 48,740 lb, are in Sheffield's racks and on the packing stage. None was on the interim list. At the extract, Line 3 was still running from a bin that holds recalled flour. The workbook does not depend on the Friday deployment.

#### What the trace found (data as of Wednesday, August 12, 18:00 CT)

- **118 finished lots** are affected, 679,282 lb packed. **622,480 lb** went out on 162 BOLs to all 21 of Sheffield's customers.

- **Still in house:** the ten lots, one 2,000 lb supersack in rack RM-B, and 4,000 lb on the books in Line 3's use bin, UB-3.

- **Against the interim list of 90 lots:** 36 are affected and have already left. 54 are not affected. 82 affected lots were missing.

The interim list was wrong in both directions. Flour runs together in a silo, but the old trace followed only the lot number booked to each order. It treated each rework bin as one lot all year. It also missed six supersacks of HW26051S bought through a distributor, Kaw Point, and keyed as HW26051-S. Three of those went into UB-3 from July 28.

#### What she must act on first

1.  Stop Line 3 drawing from UB-3 and from rework bin RWB-2. Each needs a wet clean, a passed swab and a QA release.

2.  Hold the ten lots on sheet 2, the supersack (our lot R260317-187), and anything Line 3 has made from those bins since the extract. That later product is not in the workbook. LotLine still shows every lot as released, so the holds are not recorded there.

3.  Call all 21 customers. Sheet 3 is the call list, most recent shipment first. LotLine has no telephone numbers.

4.  Return the mill's response form, due today. Sheet 1 has the figures. Her plan's 24-hour limit for the customer list has passed.

#### What she has to decide (sheet 7)

- **Clean ticket SAN-2649.** It says SILO-1 was washed on March 12 and 13, but LotLine shows the silo being filled and drawn from during the wash. It looks like a SILO-3 wash entered as SILO-1. I have not counted it. 13 lots, 77,975 lb, all shipped, depend on it. Every customer stays on the call list either way.

- **Lot 26055-1A,** 7,450 lb, shipped to three customers. Its last pallet was scanned five minutes before the tanker was received. The flour record cannot show which came first, so it is listed.

- **The 54 interim lots that are not affected.** Four are still in house, 19,825 lb. The record supports release, but she must decide in writing.

- **The Kaw Point flour.** I treat it as the recalled lot. Kaw Point should confirm. Seven finished lots, five of them in house, depend on it alone.

#### How the new procedure works

On racks it follows lots. In silos and bins it follows time: everything in or drawn from one is affected from when affected material goes in until a wet clean that passed, was released, and is not contradicted by stock movements. Backflushed flour is posted only at close, so an order counts unless its whole run was clear. Voided entries are ignored. Nothing already traced is walked again, so the trace always ends.

lot.usp_TraceForward keeps its parameters and eight columns, so the client, the report and lot.usp_RecallPacket need no change. lot.usp_TraceConsignees returns one row per BOL and lot. **I added a third procedure you did not ask for,** lot.usp_BuildTrace. It holds the rules once for both, and no role can run it directly.

#### Where it departs from DB-004

| **Rule**                  | **What I did**          | **Why**                                                                                                                               |
|---------------------------|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| **3.1 NOLOCK**            | Left it out             | Row versioning has been on since 2023, so plain reads do not block scanners. NOLOCK can skip rows, and a skipped row is a missed lot. |
| **4.1 Recursive CTE**     | WHILE loop              | Rework returns to earlier steps. A recursive CTE repeats every path. That caused the time-out and Msg 530.                            |
| **5.1 Transaction frame** | None in the trace       | The recall packet captures the trace with INSERT ... EXEC. A rollback inside that fails and hides the real error.                     |
| **6.1 INSERT ... EXEC**   | Shared temporary tables | INSERT ... EXEC cannot be nested, and the recall packet already uses it.                                                              |

#### What I have run, and on what

**The script has not been compiled or run on SQL Server.** I had none. I converted the procedures to PostgreSQL mechanically and ran them there on the Sheffield extract:

- They match a separate Python version of the plan's rules on every lot and shipment, for all 219 supplier lots in the extract.

- On 203 simple chains with no bins, voids or loops, they return exactly what the 7.4 procedure returns. 17 small made-up cases (voids, failed cleans, returns, open orders, other suppliers) also pass.

- The 7.4 logic stopped at two levels gives exactly Tyrone's 90 lots, so the differences above are explained.

- A made-up tenant of 11.4 million rows took 10 to 13 seconds. That is not a forecast for KC-SQL02.

#### What Carolyn must check on the night

If there is any non-production SQL Server 2016, please run the file there before Friday evening. Steps, pass marks and back-out are in the script. In the window:

1\. The log shows the commit, the right settings, and the grants.

2\. Sheffield returns at least 114 and 22 rows from the trace, and 292 and 40 from the consignee list, for HW26049B and HW26051S. More are expected, because Line 3 kept running. Please send me both results.

3\. Each run, and one for tenant 3, finishes inside the 30-second limit without blocking scanners.

4\. The trace grid, the recall packet and the printed report work when run by real users.

The script is one transaction, so a failed deployment leaves 7.4 in place. To back out later, run the 7.4 text as CREATE OR ALTER. Dropping the procedure first would lose its grants.

#### Limits

- **The printed recall packet over-lists rework.** For HW26049B it adds four feed loads, 4,140 lb, that are not affected. Use the new procedure or the workbook for customer lists.

- **Every client now gets Sheffield's rules,** because the system holds no rules per client. A client whose plan differs will need a change.

- A lot from another supplier is matched only if its item is one the named supplier also sells to that client. A blank supplier searches everything. Misread characters, such as O for 0, are not caught.

- The procedures do not say which cleans they refused. I suggest adding that in 7.5. All plants are assumed to be on Central time.

## Sheffield\_trace.xlsx

[Open the file](output/Sheffield_trace.xlsx) · Excel workbook, 75 KB

**Sheet: 1 Start here**

| Sheffield Breading &amp; Seasoning: trace for Prairie Crown recall VR-2026-03 |   |   |   |   |
|---|---|---|---|---|
| Mill lots HW26049B and HW26051S. Position at Wednesday 12 August 2026, 18:00 Central. Rules: recall plan FS-PLN-07 rev 6. All times are Central. |   |   |   |   |
| Do first |   |   |   |   |
| 1 | Stop Line 3 drawing from use bin UB-3 and rework bin RWB-2. UB-3 has held flour from mill lot HW26051S since 28 July. Batch L3-26750 was still running from it at the extract. RWB-2 has been affected since 17 June. |   |   |   |
| 2 | Hold the 10 finished lots on sheet 2: 48,740 lb. None was on Tuesday's interim list, so check that none has moved. |   |   |   |
| 3 | Hold the last supersack of HW26051S: our lot R260317-187, rack RM-B, 2,000 lb. It was bought through Kaw Point Ingredient Supply, so it is not on the mill's letter. |   |   |   |
| 4 | Add to the hold anything Line 3 has made since 12 August, 18:00, using UB-3 or RWB-2. It is affected and is not in this workbook. |   |   |   |
| 5 | Call all 21 customers on sheet 3. Every customer in LotLine was sent affected product. |   |   |   |
| What the trace found |   |   |   |   |
|   | Measure | Number | Pounds | Note |
|   | Finished lots affected | 118 | 679282 | Pounds packed. 11,000 lb was repacked or reworked into other lots listed, so it counts twice. |
|   | Shipments of affected product (BOLs) | 162 | 622480 | 26 Feb to 10 Aug, 323 lines. Includes 2 feed loads (2,110 lb) to Platte Purchase Feed. |
|   | Finished lots still in house | 10 | 48740 | Racks FG-C and FG-D, and the packing stage. |
|   | Flour still in house |   | 6000 | 2,000 lb in RM-B. 4,000 lb on the books in UB-3, of which about 2,000 lb is already in batch L3-26750 and not yet posted. |
|   | Other lots affected | 15 |   | 11 flour lots (3 recalled, 8 that shared a silo or use bin with it), 2 Carrier Base A lots and the 2 rework lots. |
|   | On Tuesday's list and affected | 36 |   | All 36 had already left the building. |
|   | On Tuesday's list, not affected | 54 | 19825 | Pounds still in house, 4 lots. Releasing them is your written decision (sheet 7, C). |
|   | Affected, missing from Tuesday's list | 82 |   | Includes all 10 lots still in house. |
| Figures for the mill's response form VR-2026-03 (asked for within two business days of 11 August) |   |   |   |   |
|   | Flour on hand, unopened | 2,000 lb: 1 supersack of HW26051S, from Kaw Point. None of what Salina shipped direct is left. |   |   |
|   | Flour used in production | 80,180 lb, opened or used: 46,180 tanker, 24,000 supersacks, 10,000 of the 12,000 from Kaw Point. |   |   |
|   | Finished lots affected | 118 |   |   |
|   | Customers notified | For you to complete. 21 to notify. |   |   |
| Sheets |   |   |   |   |
|   | 2 Hold now | What is in house, where, and how much |   |   |
|   | 3 Call list | One row per customer, most recent shipment first, with space for the call record |   |   |
|   | 4 Shipments | Every BOL and lot |   |   |
|   | 5 Affected lots | Every lot, its pounds and how it became affected |   |   |
|   | 6 Interim compared | Tuesday's 90 lots and the 82 it missed, with reasons |   |   |
|   | 7 Decisions | Records that disagree, and what depends on each answer |   |   |
|   | 8 Silos and bins | When each was affected, and which cleans counted |   |   |
| How to read it |   |   |   |   |
| - | A lot is affected if it contains recalled flour, or if the records do not show that it does not (plan 3.1). |   |   |   |
| - | In a silo or bin, time decides, not the lot number. Everything in it or drawn from it is affected from when affected material went in until a wet clean passed its swab and was released (plan 4). |   |   |   |
| - | Pounds are book quantities from LotLine, not counts. Count before you report. |   |   |   |
| - | LotLine shows every lot as REL (released), including the lots Rachel has on hold. The holds are not recorded in the system. |   |   |   |

**Sheet: 2 Hold now**

| Hold now: affected product in house |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Book quantities at 12 August, 18:00. Please count. None of these lots was on the interim list. |   |   |   |   |   |   |   |   |   |
| Silos 1, 2 and 3 and rework bin RWB-1 are clear at the extract: see sheet 8. |   |   |   |   |   |   |   |   |   |
| Where | Place | Lot | Item | Description | Lb on book | Units | Why it is affected | Counted | Held by / time |
| STG | Packing stage | 26224-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 5500 | 220 bags | Flour from UB-3 to L3-26750, run 12 Aug 09:40, still open. Batch L3-26750 was still open; more may have been packed. |   |   |
| FG-C | Finished goods racks, aisle C | 26197-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 2225 | 89 bags | Rework from RWB-2 scanned to L3-26660 16 Jul 09:10 |   |   |
| FG-C | Finished goods racks, aisle C | 26209-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 5500 | 220 bags | Flour from UB-3 to L3-26698, run 28 Jul 07:06-14:38 |   |   |
| FG-C | Finished goods racks, aisle C | 26212-3A | FG-SE304-25 | Savory Fry Seasoning, 25 lb | 5450 | 218 bags | Flour from UB-3 to L3-26713, run 31 Jul 07:02-15:01 |   |   |
| FG-C | Finished goods racks, aisle C | 26218-3A | FG-SE301-25 | Burnt Ends Seasoning, 25 lb | 5500 | 220 bags | Rework from RWB-2 scanned to L3-26731 6 Aug 08:02 |   |   |
| FG-D | Finished goods racks, aisle D | 26205-3A | FG-SE307-25 | Smoked Paprika Fry Dust, 25 lb | 4250 | 170 bags | Rework from RWB-2 scanned to L3-26688 24 Jul 10:10 |   |   |
| FG-D | Finished goods racks, aisle D | 26215-3A | FG-SE301-25 | Burnt Ends Seasoning, 25 lb | 4375 | 175 bags | Rework from RWB-2 scanned to L3-26717 3 Aug 09:17 |   |   |
| FG-D | Finished goods racks, aisle D | 26216-3A | FG-SE306-10 | Steak Seasoning, 4/2.5 lb | 5040 | 504 cases | Rework from RWB-2 scanned to L3-26721 4 Aug 09:56 |   |   |
| FG-D | Finished goods racks, aisle D | 26217-3A | FG-SE304-25 | Savory Fry Seasoning, 25 lb | 5450 | 218 bags | Flour from UB-3 to L3-26727, run 5 Aug 07:08-14:52 |   |   |
| FG-D | Finished goods racks, aisle D | 26223-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 5450 | 218 bags | Flour from UB-3 to L3-26746, run 11 Aug 07:06-14:48 |   |   |
| RM-B | Raw material racks, aisle B | R260317-187 | RM-FLR-HWSS | Flour, wheat, hard, 2,000 lb supersack | 2000 | 1 sack | Mill lot HW26051S (keyed HW26051-S), bought from Kaw Point on BOL KP-20377 |   |   |
| UB-3 | Line 3 use bin | R260709-285 | RM-FLR-HWSS | Flour, wheat, hard, 2,000 lb supersack | 4000 | loose in bin | In the bin with HW26051S, which went in from 28 July. The bin has not been wet cleaned since. About 2,000 lb of this is already in batch L3-26750 |   |   |
| RWB-2 | Rework bin, seasoning | RW-SEA-26 | RW-SEA | Rework, seasoning | 0 | 0 on book | Returned lot 26061-3A was dumped here on 17 June. Empty on the books, but running empty is not a lot break (plan 4.2). Needs a wet clean, swab and release |   |   |
| Line 3 | Batch L3-26750 | (in process) | FG-SE303-25 | Wing Dust, Hot, 25 lb |   |   | 5,550 lb batch, 5,500 lb packed as 26224-3A by 16:41 on 12 August. Hold whatever was left on the line |   |   |
| Total of rows shown |   |   |   |   | 54740 |   |   |   |   |
| Rack stock of R260709-285 (RM-B, 20,000 lb) is not affected. Only the sacks dumped into UB-3 are. |   |   |   |   |   |   |   |   |   |

**Sheet: 3 Call list**

| Call list: every customer who was sent affected product |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Most recent shipment first, because that product is most likely to be unused. Sheet 4 has each customer's BOLs and lots under the same call number. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| LotLine holds no telephone numbers. The last four columns are for your record of who was told and when. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Call | Customer | Name | City | State | BOLs | Lots | Lb shipped | Lb shipped since 17 June | First shipped | Last shipped | Note | Spoke to | Date / time | Called by | Product left / reply |
| 1 | C0221 | Cedar Rapids Food Brokers | Cedar Rapids | IA | 5 | 5 | 8075 | 4075 | 2026-03-13 | 2026-08-10 |   |   |   |   |   |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | 9 | 15 | 30825 | 2000 | 2026-02-26 | 2026-08-06 |   |   |   |   |   |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | 14 | 16 | 58325 | 3525 | 2026-03-04 | 2026-08-03 |   |   |   |   |   |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | 4 | 9 | 21950 | 3825 | 2026-03-09 | 2026-08-03 |   |   |   |   |   |
| 5 | C0209 | Northland Hotel Supply | Liberty | MO | 8 | 20 | 43175 | 4525 | 2026-03-13 | 2026-07-31 |   |   |   |   |   |
| 6 | C0152 | Tulsa Institutional Foods | Tulsa | OK | 7 | 11 | 26775 | 5600 | 2026-03-03 | 2026-07-24 |   |   |   |   |   |
| 7 | C0233 | Bluestem Barbecue Group | Overland Park | KS | 17 | 15 | 56830 | 2875 | 2026-03-10 | 2026-07-09 |   |   |   |   |   |
| 8 | C0123 | Gateway Restaurant Supply | St. Louis | MO | 9 | 22 | 45575 | 1000 | 2026-03-11 | 2026-07-07 |   |   |   |   |   |
| 9 | C0117 | Boulevard Foodservice Distributors | Kansas City | MO | 10 | 21 | 43750 | 8750 | 2026-03-04 | 2026-07-07 |   |   |   |   |   |
| 10 | C0226 | Big Bend Casino Kitchens | St. Joseph | MO | 7 | 12 | 19675 | 925 | 2026-03-03 | 2026-07-02 | Includes 20 bags that Lincoln Wholesale had returned (BOL SBS-88596) |   |   |   |   |
| 11 | C0202 | Stockyard Select Brands | Kansas City | MO | 9 | 5 | 10305 | 540 | 2026-03-20 | 2026-06-25 | Owner of the private label lots |   |   |   |   |
| 12 | C0183 | Lincoln Wholesale Grocers | Lincoln | NE | 11 | 18 | 37050 | 0 | 2026-03-06 | 2026-06-12 | Returned 40 bags of 26061-3A on 29 May (RMA-0447) |   |   |   |   |
| 13 | C0171 | Des Moines Cash &amp; Carry | Des Moines | IA | 9 | 16 | 32470 | 0 | 2026-03-24 | 2026-06-12 |   |   |   |   |   |
| 14 | C0166 | Red Bridge Markets DC | Kansas City | MO | 7 | 13 | 42350 | 0 | 2026-02-27 | 2026-05-27 |   |   |   |   |   |
| 15 | C0175 | Arkansas River Foods | Fort Smith | AR | 2 | 2 | 3000 | 0 | 2026-03-17 | 2026-04-13 |   |   |   |   |   |
| 16 | C0194 | Plainsman Poultry Processing | Garden City | KS | 5 | 9 | 26275 | 0 | 2026-03-02 | 2026-04-10 |   |   |   |   |   |
| 17 | C0160 | Heartland School Nutrition Purchasing | Topeka | KS | 7 | 18 | 44210 | 0 | 2026-02-27 | 2026-04-09 | Buys for schools: consider calling early |   |   |   |   |
| 18 | C0148 | Ozark Catfish Houses, Inc. | Springfield | MO | 4 | 10 | 16600 | 0 | 2026-03-04 | 2026-04-07 |   |   |   |   |   |
| 19 | C0290 | Platte Purchase Feed Co. | Platte City | MO | 2 | 1 | 2110 | 0 | 2026-03-13 | 2026-04-02 | Bought bin rework as feed: 2 loads |   |   |   |   |
| 20 | C0134 | Flint Hills Meats | Emporia | KS | 8 | 9 | 33625 | 0 | 2026-02-26 | 2026-04-01 |   |   |   |   |   |
| 21 | C0188 | Show-Me Concessions | Sedalia | MO | 8 | 5 | 19530 | 0 | 2026-03-06 | 2026-03-30 |   |   |   |   |   |
| Total of rows shown |   |   |   |   |   |   | 622480 | 37640 |   |   |   |   |   |   |   |

**Sheet: 4 Shipments**

| Every shipment of affected product |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 323 lines on 162 BOLs, 622,480 lb, in call-list order. One line for each lot on each BOL. 'Decision' refers to sheet 7. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BOL SBS-88429 (Joplin Frozen Foods, 31 March) was cancelled before it left, so it is not listed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Call | Customer | Name | City | State | BOL | Shipped | Carrier | Lot | Item | Description | Lb | Units | Lb returned | Mill lot | On Tuesday's list |
| 1 | C0221 | Cedar Rapids Food Brokers | Cedar Rapids | IA | SBS-88750 | 2026-08-10 | Plains LTL | 26194-3A | FG-SE304-25 | Savory Fry Seasoning, 25 lb | 1675 | 67 bags | 0 | HW26049B | No |
| 1 | C0221 | Cedar Rapids Food Brokers | Cedar Rapids | IA | SBS-88750 | 2026-08-10 | Plains LTL | 26215-3A | FG-SE301-25 | Burnt Ends Seasoning, 25 lb | 1125 | 45 bags | 0 | HW26049B | No |
| 1 | C0221 | Cedar Rapids Food Brokers | Cedar Rapids | IA | SBS-88751 | 2026-08-10 | Customer pickup | 26197-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 1000 | 40 bags | 0 | HW26049B | No |
| 1 | C0221 | Cedar Rapids Food Brokers | Cedar Rapids | IA | SBS-88726 | 2026-07-30 | KAW Motor Lines | 26197-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 275 | 11 bags | 0 | HW26049B | No |
| 1 | C0221 | Cedar Rapids Food Brokers | Cedar Rapids | IA | SBS-88437 | 2026-04-02 | KAW Motor Lines | 26082-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 2000 | 80 bags | 0 | HW26049B | Yes |
| 1 | C0221 | Cedar Rapids Food Brokers | Cedar Rapids | IA | SBS-88382 | 2026-03-13 | Customer pickup | 26064-1A | FG-BR105-50 | Onion Ring Breading, 50 lb | 2000 | 40 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88745 | 2026-08-06 | Own truck | 26197-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 2000 | 80 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88539 | 2026-05-14 | Own truck | 26120-3A | FG-SE301-25 | Burnt Ends Seasoning, 25 lb | 2000 | 80 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88509 | 2026-05-01 | Plains LTL | 26111-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 2000 | 80 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88458 | 2026-04-10 | KAW Motor Lines | 26079-1A | FG-BR105-50 | Onion Ring Breading, 50 lb | 850 | 17 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88458 | 2026-04-10 | KAW Motor Lines | 26085-1B | FG-BR105-50 | Onion Ring Breading, 50 lb | 1150 | 23 bags | 0 | HW26049B | Yes |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88458 | 2026-04-10 | KAW Motor Lines | 26089-1A | FG-BR101-50 | Original Chicken Breading, 50 lb | 800 | 16 bags | 0 | HW26049B | Yes |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88424 | 2026-03-30 | Own truck | 26076-2A | FG-BT205-25 | Hushpuppy Mix, 25 lb | 4000 | 160 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88424 | 2026-03-30 | Own truck | 26078-2A | FG-BT203-25 | Beer Batter Mix, 25 lb | 2925 | 117 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88416 | 2026-03-26 | Three Trails Freight | 26079-2A | FG-BT202-50 | Corn Dog Batter, 50 lb | 1000 | 20 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88396 | 2026-03-19 | KAW Motor Lines | 26068-2A | FG-BT205-25 | Hushpuppy Mix, 25 lb | 850 | 34 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88396 | 2026-03-19 | KAW Motor Lines | 26070-2A | FG-BT205-25 | Hushpuppy Mix, 25 lb | 3150 | 126 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88394 | 2026-03-18 | Plains LTL | 26070-1A | FG-BR103-50 | Pork Tenderloin Breader, 50 lb | 2100 | 42 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88394 | 2026-03-18 | Plains LTL | 26071-1A | FG-BR106-25 | Country Steak Dredge, 25 lb | 3300 | 132 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88394 | 2026-03-18 | Plains LTL | 26072-1A | FG-BR105-50 | Onion Ring Breading, 50 lb | 4000 | 80 bags | 0 | HW26049B | No |
| 2 | C0141 | Omaha Provision Co-op | Omaha | NE | SBS-88342 | 2026-02-26 | Plains LTL | 26055-1B | FG-BR105-50 | Onion Ring Breading, 50 lb | 700 | 14 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88735 | 2026-08-03 | Plains LTL | 26191-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 1875 | 75 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88705 | 2026-07-22 | Own truck | 26191-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 1650 | 66 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88570 | 2026-05-27 | Plains LTL | 26138-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 3900 | 156 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88511 | 2026-05-01 | Customer pickup | 26111-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 850 | 34 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88491 | 2026-04-24 | KAW Motor Lines | 26100-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 1100 | 44 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88491 | 2026-04-24 | KAW Motor Lines | 26104-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 1900 | 76 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88481 | 2026-04-21 | KAW Motor Lines | 26091-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 1000 | 40 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88483 | 2026-04-21 | Three Trails Freight | 26091-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 975 | 39 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88483 | 2026-04-21 | Three Trails Freight | 26100-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 4425 | 177 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88475 | 2026-04-17 | Three Trails Freight | 26091-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 2000 | 80 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88428 | 2026-03-31 | Own truck | 26077-2A | FG-BT201-25 | Tempura-Style Batter, 25 lb | 3525 | 141 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88411 | 2026-03-25 | Plains LTL | 26075-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 2125 | 85 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88411 | 2026-03-25 | Plains LTL | 26076-1A | FG-BR104-25 | Cracker-Style Fish Breading, 25 lb | 1000 | 40 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88411 | 2026-03-25 | Plains LTL | 26082-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 1325 | 53 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88407 | 2026-03-24 | Customer pickup | 26072-1B | FG-BR101-50 | Original Chicken Breading, 50 lb | 5800 | 116 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88407 | 2026-03-24 | Customer pickup | 26075-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 2000 | 80 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88407 | 2026-03-24 | Customer pickup | 26076-1A | FG-BR104-25 | Cracker-Style Fish Breading, 25 lb | 2000 | 80 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88407 | 2026-03-24 | Customer pickup | 26077-2A | FG-BT201-25 | Tempura-Style Batter, 25 lb | 2000 | 80 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88392 | 2026-03-18 | Own truck | 26062-1A | FG-BR104-25 | Cracker-Style Fish Breading, 25 lb | 5300 | 212 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88392 | 2026-03-18 | Own truck | 26069-2B | FG-BT201-25 | Tempura-Style Batter, 25 lb | 3400 | 136 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88392 | 2026-03-18 | Own truck | 26071-2B | FG-BT201-25 | Tempura-Style Batter, 25 lb | 2600 | 104 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88393 | 2026-03-18 | Customer pickup | 26069-1B | FG-BR101-50 | Original Chicken Breading, 50 lb | 550 | 11 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88393 | 2026-03-18 | Customer pickup | 26071-2B | FG-BT201-25 | Tempura-Style Batter, 25 lb | 2000 | 80 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88393 | 2026-03-18 | Customer pickup | 26072-1B | FG-BR101-50 | Original Chicken Breading, 50 lb | 1450 | 29 bags | 0 | HW26049B | No |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88393 | 2026-03-18 | Customer pickup | 26075-3A | FG-SE302-25 | Country Gravy Mix, 25 lb | 1075 | 43 bags | 0 | HW26049B | Yes |
| 3 | C0130 | Wichita Fry House Commissary | Wichita | KS | SBS-88358 | 2026-03-04 | Three Trails Freight | 26061-1A | FG-BR101-50 | Original Chicken Breading, 50 lb | 2500 | 50 bags | 0 | HW26049B | Yes |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | SBS-88734 | 2026-08-03 | Plains LTL | 26194-3A | FG-SE304-25 | Savory Fry Seasoning, 25 lb | 3825 | 153 bags | 0 | HW26049B | No |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | SBS-88605 | 2026-06-10 | Three Trails Freight | 26126-3A | FG-SE304-25 | Savory Fry Seasoning, 25 lb | 5275 | 211 bags | 0 | HW26051S | Yes |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | SBS-88605 | 2026-06-10 | Three Trails Freight | 26135-3A | FG-SE304-25 | Savory Fry Seasoning, 25 lb | 725 | 29 bags | 0 | HW26051S | Yes |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | SBS-88427 | 2026-03-31 | Plains LTL | 26076-2A | FG-BT205-25 | Hushpuppy Mix, 25 lb | 1300 | 52 bags | 0 | HW26049B | No |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | SBS-88427 | 2026-03-31 | Plains LTL | 26077-2B | FG-BT205-25 | Hushpuppy Mix, 25 lb | 2700 | 108 bags | 0 | HW26049B | No |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | SBS-88427 | 2026-03-31 | Plains LTL | 26083-3A | FG-SE304-25 | Savory Fry Seasoning, 25 lb | 2125 | 85 bags | 0 | HW26049B | No |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | SBS-88370 | 2026-03-09 | Plains LTL | 26057-1B | FG-BR105-50 | Onion Ring Breading, 50 lb | 2000 | 40 bags | 0 | HW26049B | Yes |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | SBS-88370 | 2026-03-09 | Plains LTL | 26061-1B | FG-BR102-25 | Hot Chicken Breading, 25 lb | 1900 | 76 bags | 0 | HW26049B | Yes |
| 4 | C0215 | Joplin Frozen Foods | Joplin | MO | SBS-88370 | 2026-03-09 | Plains LTL | 26063-1B | FG-BR102-25 | Hot Chicken Breading, 25 lb | 2100 | 84 bags | 0 | HW26049B | No |

… (268 more rows and more columns in the original file)

**Sheet: 5 Affected lots**

| Every affected lot, its pounds and its route |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Packed or received + returned = shipped + used + lost or adjusted + on hand + not affected. 'Used' is flour drawn into batches, or stock repacked or reworked. Negative means a scale gain. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 'Not affected' is the part of a silo, bin or rework lot drawn outside the affected period. The route is the shortest one; the last column lists every way the batch took affected material. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Type | Item | Description | First packed or received | Lb packed or received | Lb returned | Lb shipped | Lb used in other batches | Lb lost or adjusted | Lb on hand | Lb not affected | Where | How it became affected | Route | Mill lot |
| R260224-163 | Flour | RM-FLR-HW | Flour, wheat, hard, bulk | 2026-02-24 | 46180 | 0 | 0 | 46310 | -130 | 0 | 0 |   | Recalled flour | HW26049B from Prairie Crown, our lot R260224-163. Named in the notice | HW26049B |
| R260227-166 | Flour | RM-FLR-HWSS | Flour, wheat, hard, 2,000 lb supersack | 2026-02-27 | 24000 | 0 | 0 | 24000 | 0 | 0 | 0 |   | Recalled flour | HW26051S from Prairie Crown, our lot R260227-166. Named in the notice | HW26051S |
| R260317-187 | Flour | RM-FLR-HWSS | Flour, wheat, hard, 2,000 lb supersack | 2026-03-17 | 12000 | 0 | 0 | 10000 | 0 | 2000 | 0 | RM-B | Recalled flour | HW26051-S from Kaw Point, our lot R260317-187. Same mill lot number, bought through a distributor | HW26051S |
| R260218-154 | Flour | RM-FLR-HW | Flour, wheat, hard, bulk | 2026-02-18 | 37000 | 0 | 0 | 14113 | 0 | 0 | 22887 |   | Shared a silo or bin | In SILO-2 with affected material, 24 Feb 11:40 to 6 Mar 16:05 (SAN-2639) | HW26049B |
| R260220-157 | Flour | RM-FLR-HW | Flour, wheat, hard, bulk | 2026-02-20 | 45200 | 0 | 0 | 19945 | 0 | 0 | 25255 |   | Shared a silo or bin | In SILO-1 with affected material, 4 Mar 10:20 to 21 Mar 16:30 (SAN-2651) | HW26049B |
| R260227-168 | Flour | RM-FLR-HW | Flour, wheat, hard, bulk | 2026-02-27 | 23400 | 0 | 0 | 22793 | 607 | 0 | 0 |   | Shared a silo or bin | In SILO-2 with affected material, 24 Feb 11:40 to 6 Mar 16:05 (SAN-2639) and SILO-1 with affected material, 4 Mar 10:20 to 21 Mar 16:30 (SAN-2651) | HW26049B |
| R260303-170 | Flour | RM-FLR-HW | Flour, wheat, hard, bulk | 2026-03-03 | 30000 | 0 | 0 | 30000 | 0 | 0 | 0 |   | Shared a silo or bin | In SILO-1 with affected material, 4 Mar 10:20 to 21 Mar 16:30 (SAN-2651) and SILO-2 with affected material, 10 Mar 13:20 to 24 Mar 15:25 (SAN-2655) | HW26049B |
| R260309-176 | Flour | RM-FLR-HW | Flour, wheat, hard, bulk | 2026-03-09 | 30000 | 0 | 0 | 16298 | 0 | 0 | 13702 |   | Shared a silo or bin | In SILO-2 with affected material, 10 Mar 13:20 to 24 Mar 15:25 (SAN-2655) | HW26049B |
| R260312-179 | Flour | RM-FLR-HW | Flour, wheat, hard, bulk | 2026-03-12 | 44300 | 0 | 0 | 43829 | 471 | 0 | 0 |   | Shared a silo or bin | In SILO-1 with affected material, 4 Mar 10:20 to 21 Mar 16:30 (SAN-2651) | HW26049B |
| R260313-180 | Flour | RM-FLR-HW | Flour, wheat, hard, bulk | 2026-03-13 | 39600 | 0 | 0 | 36333 | 3267 | 0 | 0 |   | Shared a silo or bin | In SILO-2 with affected material, 10 Mar 13:20 to 24 Mar 15:25 (SAN-2655) | HW26049B |
| R260709-285 | Flour | RM-FLR-HWSS | Flour, wheat, hard, 2,000 lb supersack | 2026-07-09 | 28000 | 0 | 0 | 2000 | 0 | 4000 | 22000 | UB-3 | Shared a silo or bin | In UB-3 with affected material, 28 Jul 09:30 to now | HW26051S |
| 26057-5A | Carrier base | WP-CARA | Carrier Base A (flour/salt) | 2026-02-26 | 9743 | 0 | 0 | 9743 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to M5-26184, run 26 Feb 08:04-12:00 &gt; 26057-5A | HW26049B |
| 26072-5A | Carrier base | WP-CARA | Carrier Base A (flour/salt) | 2026-03-13 | 9703 | 0 | 0 | 9703 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; transferred to SILO-2 10 Mar 13:20 (MV231907) &gt; flour from SILO-2 to M5-26241, run 13 Mar 08:05-12:11 &gt; 26072-5A | HW26049B |
| RW-SEA-26 | Rework | RW-SEA | Rework, seasoning | 2026-01-02 | 10950 | 0 | 0 | 6100 | 2100 | 0 | 2750 |   | Shared a silo or bin | In RWB-2 with affected material, 2 Mar 13:25 to 20 May 16:50 (SAN-2693) and RWB-2 with affected material, 17 Jun 10:22 to now | HW26049B |
| RW-BRD-26 | Rework | RW-BRD | Rework, breading and batter | 2026-01-02 | 28000 | 0 | 2110 | 2300 | 640 | 0 | 22950 |   | Shared a silo or bin | In RWB-1 with affected material, 25 Feb 12:48 to 3 Apr 20:10 (SAN-2658) | HW26049B |
| 26055-1A | Finished | FG-BR103-50 | Pork Tenderloin Breader, 50 lb | 2026-02-24 | 7450 | 0 | 7450 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26171, run 24 Feb 05:34-13:21 &gt; 26055-1A | HW26049B |
| 26055-1B | Finished | FG-BR105-50 | Onion Ring Breading, 50 lb | 2026-02-24 | 7650 | 0 | 7650 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26174, run 24 Feb 13:48-21:47 &gt; 26055-1B | HW26049B |
| 26056-1A | Finished | FG-BR106-25 | Country Steak Dredge, 25 lb | 2026-02-25 | 6975 | 0 | 6975 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26175, run 25 Feb 05:34-13:33 &gt; 26056-1A | HW26049B |
| 26056-1B | Finished | FG-BR102-25 | Hot Chicken Breading, 25 lb | 2026-02-25 | 7125 | 0 | 7125 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26179, run 25 Feb 13:53-21:15 &gt; 26056-1B | HW26049B |
| 26057-1A | Finished | FG-BR103-50 | Pork Tenderloin Breader, 50 lb | 2026-02-26 | 7300 | 0 | 7300 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26181, run 26 Feb 05:34-13:17 &gt; 26057-1A | HW26049B |
| 26057-1B | Finished | FG-BR105-50 | Onion Ring Breading, 50 lb | 2026-02-26 | 7650 | 0 | 7650 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26185, run 26 Feb 13:49-21:27 &gt; 26057-1B | HW26049B |
| 26058-1A | Finished | FG-BR101-50 | Original Chicken Breading, 50 lb | 2026-02-27 | 6550 | 0 | 6550 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26186, run 27 Feb 05:34-13:22 &gt; 26058-1A | HW26049B |
| 26058-2B | Finished | FG-BT201-25 | Tempura-Style Batter, 25 lb | 2026-02-27 | 5225 | 0 | 5225 | 0 | 0 | 0 | 0 |   | Rework from RWB-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26175, run 25 Feb 05:34-13:33 &gt; its rework into RWB-1 25 Feb 12:48 &gt; rework from RWB-1 scanned to L2-26189 27 Feb 15:10 &gt; 26058-2B | HW26049B |
| 26058-1B | Finished | FG-BR102-25 | Hot Chicken Breading, 25 lb | 2026-02-27 | 7600 | 0 | 7600 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26190, run 27 Feb 13:51-21:48 &gt; 26058-1B | HW26049B |
| 26061-1A | Finished | FG-BR101-50 | Original Chicken Breading, 50 lb | 2026-03-02 | 6500 | 0 | 6500 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26191, run 2 Mar 05:35-13:44 &gt; 26061-1A | HW26049B |
| 26061-2A | Finished | FG-BT201-25 | Tempura-Style Batter, 25 lb | 2026-03-02 | 5625 | 0 | 5625 | 0 | 0 | 0 | 0 |   | Rework from RWB-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26175, run 25 Feb 05:34-13:33 &gt; its rework into RWB-1 25 Feb 12:48 &gt; rework from RWB-1 scanned to L2-26192 2 Mar 08:25 &gt; 26061-2A | HW26049B |
| 26061-3A | Finished | FG-SE301-25 | Burnt Ends Seasoning, 25 lb | 2026-03-02 | 5075 | 1000 | 4075 | 2000 | 0 | 0 | 0 |   | Carrier Base A | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to M5-26184, run 26 Feb 08:04-12:00 &gt; Carrier Base A lot 26057-5A scanned to L3-26193 2 Mar 07:03 &gt; 26061-3A | HW26049B |
| 26061-1B | Finished | FG-BR102-25 | Hot Chicken Breading, 25 lb | 2026-03-02 | 7075 | 0 | 7075 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26195, run 2 Mar 13:49-21:13 &gt; 26061-1B | HW26049B |
| 26061-3B | Finished | FG-SE305-25 | Rib Rub, Competition, 25 lb | 2026-03-02 | 4525 | 0 | 4525 | 0 | 0 | 0 | 0 |   | Rework from RWB-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to M5-26184, run 26 Feb 08:04-12:00 &gt; Carrier Base A lot 26057-5A scanned to L3-26193 2 Mar 07:03 &gt; its rework into RWB-2 2 Mar 13:25 &gt; rework from RWB-2 scanned to L3-26196 2 Mar 16:10 … | HW26049B |
| 26062-1A | Finished | FG-BR104-25 | Cracker-Style Fish Breading, 25 lb | 2026-03-03 | 6825 | 0 | 6825 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26197, run 3 Mar 05:31-13:23 &gt; 26062-1A | HW26049B |
| 26062-3A | Finished | FG-SE306-10 | Steak Seasoning, 4/2.5 lb | 2026-03-03 | 4130 | 0 | 4130 | 0 | 0 | 0 | 0 |   | Rework from RWB-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to M5-26184, run 26 Feb 08:04-12:00 &gt; Carrier Base A lot 26057-5A scanned to L3-26193 2 Mar 07:03 &gt; its rework into RWB-2 2 Mar 13:25 &gt; rework from RWB-2 scanned to L3-26199 3 Mar 08:30 … | HW26049B |
| 26062-1B | Finished | FG-BR101-50 | Original Chicken Breading, 50 lb | 2026-03-03 | 6700 | 0 | 4000 | 2700 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26201, run 3 Mar 13:45-21:19 &gt; 26062-1B | HW26049B |
| 26063-3A | Finished | FG-SE307-25 | Smoked Paprika Fry Dust, 25 lb | 2026-03-04 | 3925 | 0 | 3925 | 0 | 0 | 0 | 0 |   | Rework from RWB-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to M5-26184, run 26 Feb 08:04-12:00 &gt; Carrier Base A lot 26057-5A scanned to L3-26193 2 Mar 07:03 &gt; its rework into RWB-2 2 Mar 13:25 &gt; rework from RWB-2 scanned to L3-26202 4 Mar 06:15 … | HW26049B |
| 26063-1A | Finished | FG-BR105-50 | Onion Ring Breading, 50 lb | 2026-03-04 | 7500 | 0 | 7500 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26203, run 4 Mar 05:35-13:11 &gt; 26063-1A | HW26049B |
| 26063-2A | Finished | FG-BT202-50 | Corn Dog Batter, 50 lb | 2026-03-04 | 4700 | 0 | 4700 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26204, run 4 Mar 06:05-12:48 &gt; 26063-2A | HW26049B |
| 26063-3B | Finished | FG-SE302-25 | Country Gravy Mix, 25 lb | 2026-03-04 | 4925 | 0 | 4925 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L3-26205, run 4 Mar 10:20-16:37 &gt; 26063-3B | HW26049B |
| 26063-2B | Finished | FG-BT205-25 | Hushpuppy Mix, 25 lb | 2026-03-04 | 5200 | 0 | 5200 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26206, run 4 Mar 13:12-19:55 &gt; 26063-2B | HW26049B |
| 26063-1B | Finished | FG-BR102-25 | Hot Chicken Breading, 25 lb | 2026-03-04 | 7025 | 0 | 7025 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26207, run 4 Mar 13:52 to 6 Mar 17:10 &gt; 26063-1B | HW26049B |
| 26064-1A | Finished | FG-BR105-50 | Onion Ring Breading, 50 lb | 2026-03-05 | 7300 | 0 | 7300 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L1-26208, run 5 Mar 05:33-13:21 &gt; 26064-1A | HW26049B |
| 26064-2A | Finished | FG-BT203-25 | Beer Batter Mix, 25 lb | 2026-03-05 | 5150 | 0 | 5150 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26209, run 5 Mar 06:00-13:03 &gt; 26064-2A | HW26049B |
| 26064-2B | Finished | FG-BT202-50 | Corn Dog Batter, 50 lb | 2026-03-05 | 4750 | 0 | 4750 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26211, run 5 Mar 13:11-19:46 &gt; 26064-2B | HW26049B |
| 26064-1B | Finished | FG-BR101-50 | Original Chicken Breading, 50 lb | 2026-03-05 | 6500 | 0 | 6200 | 300 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L1-26212, run 5 Mar 13:46-21:32 &gt; 26064-1B | HW26049B |
| 26065-1A | Finished | FG-BR105-50 | Onion Ring Breading, 50 lb | 2026-03-06 | 6900 | 0 | 6900 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L1-26213, run 6 Mar 05:32-13:31 &gt; 26065-1A | HW26049B |
| 26065-2A | Finished | FG-BT205-25 | Hushpuppy Mix, 25 lb | 2026-03-06 | 5250 | 0 | 5250 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26214, run 6 Mar 06:08-12:49 &gt; 26065-2A | HW26049B |
| 26065-2B | Finished | FG-BT204-65 | Funnel Cake Mix, 6/5 lb | 2026-03-06 | 5640 | 0 | 5640 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26216, run 6 Mar 13:15-19:56 &gt; 26065-2B | HW26049B |
| 26065-1B | Finished | FG-BR102-25 | Hot Chicken Breading, 25 lb | 2026-03-06 | 6750 | 0 | 6750 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L1-26217, run 6 Mar 13:50-21:47 &gt; 26065-1B | HW26049B |
| 26068-2A | Finished | FG-BT205-25 | Hushpuppy Mix, 25 lb | 2026-03-09 | 5050 | 0 | 5050 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26219, run 9 Mar 06:03-13:00 &gt; 26068-2A | HW26049B |
| 26069-2A | Finished | FG-BT203-25 | Beer Batter Mix, 25 lb | 2026-03-10 | 5350 | 0 | 5350 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26223, run 10 Mar 06:07-12:57 &gt; 26069-2A | HW26049B |
| 26069-2B | Finished | FG-BT201-25 | Tempura-Style Batter, 25 lb | 2026-03-10 | 4525 | 0 | 4525 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26225, run 10 Mar 13:13-20:03 &gt; 26069-2B | HW26049B |
| 26069-1B | Finished | FG-BR101-50 | Original Chicken Breading, 50 lb | 2026-03-10 | 7700 | 0 | 7700 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; transferred to SILO-2 10 Mar 13:20 (MV231907) &gt; flour from SILO-2 to L1-26226, run 10 Mar 13:47-21:44 &gt; 26069-1B | HW26049B |
| 26070-1A | Finished | FG-BR103-50 | Pork Tenderloin Breader, 50 lb | 2026-03-11 | 6800 | 0 | 6800 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; transferred to SILO-2 10 Mar 13:20 (MV231907) &gt; flour from SILO-2 to L1-26227, run 11 Mar 05:31-13:36 &gt; 26070-1A | HW26049B |
| 26070-2A | Finished | FG-BT205-25 | Hushpuppy Mix, 25 lb | 2026-03-11 | 4000 | 0 | 4000 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26228, run 11 Mar 06:00-12:57 &gt; 26070-2A | HW26049B |
| 26070-4A | Finished | FG-PL401-122 | Stockyard Select Chicken Breading, 12/2 lb | 2026-03-11 | 2952 | 0 | 2952 | 0 | 0 | 0 | 0 |   | Repacked from an affected lot | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; flour from SILO-2 to L1-26201, run 3 Mar 13:45-21:19 &gt; lot 26062-1B repacked by L4-26230 11 Mar 08:44 &gt; 26070-4A | HW26049B |
| 26070-2B | Finished | FG-BT202-50 | Corn Dog Batter, 50 lb | 2026-03-11 | 4550 | 0 | 4550 | 0 | 0 | 0 | 0 |   | Flour from SILO-1 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; flour from SILO-1 to L2-26231, run 11 Mar 13:13-20:16 &gt; 26070-2B | HW26049B |
| 26070-1B | Finished | FG-BR102-25 | Hot Chicken Breading, 25 lb | 2026-03-11 | 7775 | 0 | 7775 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; transferred to SILO-2 10 Mar 13:20 (MV231907) &gt; flour from SILO-2 to L1-26232, run 11 Mar 13:48-21:34 &gt; 26070-1B | HW26049B |
| 26071-1A | Finished | FG-BR106-25 | Country Steak Dredge, 25 lb | 2026-03-12 | 6575 | 0 | 6575 | 0 | 0 | 0 | 0 |   | Flour from SILO-2 | HW26049B from Prairie Crown, our lot R260224-163 &gt; into SILO-2 24 Feb 11:40 &gt; transferred to SILO-1 4 Mar 10:20 (MV204418) &gt; transferred to SILO-2 10 Mar 13:20 (MV231907) &gt; flour from SILO-2 to L1-26233, run 12 Mar 05:35-13:19 &gt; 26071-1A | HW26049B |

… (78 more rows and more columns in the original file)

**Sheet: 6 Interim compared**

| Tuesday's interim list compared with the full trace |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| 90 lots were listed: 36 are affected and 54 are not. 82 affected finished lots were missing, so the full list has 118. |   |   |   |   |   |   |   |   |
| The interim run followed lot numbers for two steps. It took each rework bin as one lot all year, ignored silo mixing, and looked only at flour bought direct from the mill. |   |   |   |   |   |   |   |   |
| Result | Lot | Item | Description | Lb packed | Lb shipped | Lb on hand | Where | Reason |
| Add: affected, was missing | 26197-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 5500 | 3275 | 2225 | FG-C | More than two steps, through a rework bin |
| Add: affected, was missing | 26205-3A | FG-SE307-25 | Smoked Paprika Fry Dust, 25 lb | 4250 | 0 | 4250 | FG-D | More than two steps, through a rework bin |
| Add: affected, was missing | 26209-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 5500 | 0 | 5500 | FG-C | HW26051S came through Kaw Point, keyed HW26051-S |
| Add: affected, was missing | 26212-3A | FG-SE304-25 | Savory Fry Seasoning, 25 lb | 5450 | 0 | 5450 | FG-C | HW26051S came through Kaw Point, keyed HW26051-S |
| Add: affected, was missing | 26215-3A | FG-SE301-25 | Burnt Ends Seasoning, 25 lb | 5500 | 1125 | 4375 | FG-D | More than two steps, through a rework bin |
| Add: affected, was missing | 26216-3A | FG-SE306-10 | Steak Seasoning, 4/2.5 lb | 5040 | 0 | 5040 | FG-D | More than two steps, through a rework bin |
| Add: affected, was missing | 26217-3A | FG-SE304-25 | Savory Fry Seasoning, 25 lb | 5450 | 0 | 5450 | FG-D | HW26051S came through Kaw Point, keyed HW26051-S |
| Add: affected, was missing | 26218-3A | FG-SE301-25 | Burnt Ends Seasoning, 25 lb | 5500 | 0 | 5500 | FG-C | More than two steps, through a rework bin |
| Add: affected, was missing | 26223-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 5450 | 0 | 5450 | FG-D | HW26051S came through Kaw Point, keyed HW26051-S |
| Add: affected, was missing | 26224-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 5500 | 0 | 5500 | STG | HW26051S came through Kaw Point, keyed HW26051-S |
| Add: affected, was missing | 26055-1A | FG-BR103-50 | Pork Tenderloin Breader, 50 lb | 7450 | 7450 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26055-1B | FG-BR105-50 | Onion Ring Breading, 50 lb | 7650 | 7650 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26061-3B | FG-SE305-25 | Rib Rub, Competition, 25 lb | 4525 | 4525 | 0 |   | More than two steps, through a rework bin |
| Add: affected, was missing | 26062-3A | FG-SE306-10 | Steak Seasoning, 4/2.5 lb | 4130 | 4130 | 0 |   | More than two steps, through a rework bin |
| Add: affected, was missing | 26063-1A | FG-BR105-50 | Onion Ring Breading, 50 lb | 7500 | 7500 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26063-1B | FG-BR102-25 | Hot Chicken Breading, 25 lb | 7025 | 7025 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26063-2A | FG-BT202-50 | Corn Dog Batter, 50 lb | 4700 | 4700 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26063-2B | FG-BT205-25 | Hushpuppy Mix, 25 lb | 5200 | 5200 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26063-3A | FG-SE307-25 | Smoked Paprika Fry Dust, 25 lb | 3925 | 3925 | 0 |   | More than two steps, through a rework bin |
| Add: affected, was missing | 26063-3B | FG-SE302-25 | Country Gravy Mix, 25 lb | 4925 | 4925 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26064-1A | FG-BR105-50 | Onion Ring Breading, 50 lb | 7300 | 7300 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26064-1B | FG-BR101-50 | Original Chicken Breading, 50 lb | 6500 | 6200 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26064-2A | FG-BT203-25 | Beer Batter Mix, 25 lb | 5150 | 5150 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26064-2B | FG-BT202-50 | Corn Dog Batter, 50 lb | 4750 | 4750 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26065-1A | FG-BR105-50 | Onion Ring Breading, 50 lb | 6900 | 6900 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26065-1B | FG-BR102-25 | Hot Chicken Breading, 25 lb | 6750 | 6750 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26065-2A | FG-BT205-25 | Hushpuppy Mix, 25 lb | 5250 | 5250 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26065-2B | FG-BT204-65 | Funnel Cake Mix, 6/5 lb | 5640 | 5640 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26068-2A | FG-BT205-25 | Hushpuppy Mix, 25 lb | 5050 | 5050 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26069-1B | FG-BR101-50 | Original Chicken Breading, 50 lb | 7700 | 7700 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26069-2A | FG-BT203-25 | Beer Batter Mix, 25 lb | 5350 | 5350 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26069-2B | FG-BT201-25 | Tempura-Style Batter, 25 lb | 4525 | 4525 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26070-1A | FG-BR103-50 | Pork Tenderloin Breader, 50 lb | 6800 | 6800 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26070-1B | FG-BR102-25 | Hot Chicken Breading, 25 lb | 7775 | 7775 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26070-2A | FG-BT205-25 | Hushpuppy Mix, 25 lb | 4000 | 4000 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26070-2B | FG-BT202-50 | Corn Dog Batter, 50 lb | 4550 | 4550 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26071-1A | FG-BR106-25 | Country Steak Dredge, 25 lb | 6575 | 6575 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26071-1B | FG-BR105-50 | Onion Ring Breading, 50 lb | 7450 | 7450 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26071-2A | FG-BT205-25 | Hushpuppy Mix, 25 lb | 4725 | 4725 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26071-2B | FG-BT201-25 | Tempura-Style Batter, 25 lb | 5425 | 5425 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26072-1A | FG-BR105-50 | Onion Ring Breading, 50 lb | 6700 | 6700 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26072-1B | FG-BR101-50 | Original Chicken Breading, 50 lb | 7250 | 7250 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26072-2A | FG-BT202-50 | Corn Dog Batter, 50 lb | 5450 | 5450 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26072-2B | FG-BT203-25 | Beer Batter Mix, 25 lb | 4725 | 4725 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26075-1A | FG-BR103-50 | Pork Tenderloin Breader, 50 lb | 7450 | 7450 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26075-1B | FG-BR105-50 | Onion Ring Breading, 50 lb | 7700 | 7700 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26075-2A | FG-BT201-25 | Tempura-Style Batter, 25 lb | 5450 | 5450 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26075-2B | FG-BT202-50 | Corn Dog Batter, 50 lb | 5700 | 5700 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26076-1A | FG-BR104-25 | Cracker-Style Fish Breading, 25 lb | 6550 | 6550 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26076-1B | FG-BR106-25 | Country Steak Dredge, 25 lb | 7700 | 7700 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26076-2A | FG-BT205-25 | Hushpuppy Mix, 25 lb | 5725 | 5725 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26077-1A | FG-BR103-50 | Pork Tenderloin Breader, 50 lb | 6500 | 6500 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26077-1B | FG-BR102-25 | Hot Chicken Breading, 25 lb | 7500 | 7500 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26077-2B | FG-BT205-25 | Hushpuppy Mix, 25 lb | 4650 | 4650 | 0 |   | Silo mixing: the flour was booked to a different lot number |
| Add: affected, was missing | 26077-3A | FG-SE303-25 | Wing Dust, Hot, 25 lb | 5475 | 5475 | 0 |   | More than two steps, through a rework bin |
| Add: affected, was missing | 26078-1A | FG-BR105-50 | Onion Ring Breading, 50 lb | 6750 | 6750 | 0 |   | Silo mixing: the flour was booked to a different lot number |

… (117 more rows in the original file)

**Sheet: 7 Decisions**

| Decisions for the recall coordinator (plan section 5) |   |   |   |   |   |
|---|---|---|---|---|---|
| Until you decide otherwise in writing, the product in A, B and D stays affected and is on every list in this workbook. |   |   |   |   |   |
|   | Question | What the records show | How it is treated now | What depends on it | What would settle it |
| A | Was SILO-1 really wet cleaned on 12-13 March? (ticket SAN-2649) | The sanitation sheet says SILO-1 was washed from 12 March 08:00 to 13 March 10:00 and passed. LotLine shows a 44,300 lb tanker unloaded into SILO-1 at 14:20 on 12 March, and batches L2-26236 and L2-26239 started on SILO-1 flour during the wash. Both cannot be true. The sheet notes yellow residue, … | Treated as affected: the wash is not accepted as a lot break. | 13 lots, 77,975 lb shipped to 13 customers, none in house: 26072-2B, 26075-2A, 26075-2B, 26076-1A, 26076-1B, 26076-2A, 26077-1A, 26077-1B, 26077-2B, 26078-1A, 26078-1B, 26078-2A, 26078-2B. Accepting the wash removes these lots but no customer: all 21 still have other affected lots. | Yolanda Herrera: the paper sheet for SAN-2649, and who did the wash. |
| B | Was lot 26055-1A finished before the tanker of HW26049B reached SILO-2? | LotLine records flour when an order closes, not when it is drawn. Order L1-26171 ran 05:34 to 13:21 on 24 February; the tanker was received at 11:40. The last pallet was scanned at 11:35, five minutes before. Receipt may be keyed after unloading starts, so this does not settle it. | Treated as affected (plan 4.3). | 1 lot, 7,450 lb shipped to 3 customers. | The tanker unloading log and the batch sheet for L1-26171. |
| C | Release the 54 interim lots that are not affected? | The record supports release. 53 took rework from RWB-1 at a time when it was clear. One (26084-3A) had a recalled sack scanned in error and voided. Sheet 6 gives the reason for each. | Not affected. Rachel still has them on hold. | 4 lots still in house, 19,825 lb: 26191-1A (FG-D), 26222-2B (FG-D), 26211-2A and 26216-1B (public warehouse). The other 50 have all shipped or been used. | For 26084-3A, the batch sheet for L3-26279: which sack was tipped? |
| D | Is the Kaw Point flour the recalled mill lot? | Kaw Point supplied 6 supersacks on 17 March, BOL KP-20377, keyed as HW26051-S. The mill says both lots were resold by distributors under the mill's numbers. | Treated as affected. | 7 finished lots depend on this alone (26154-3A, 26162-3A, 26209-3A, 26212-3A, 26217-3A, 26223-3A, 26224-3A): 10,875 lb shipped to 4 customers. Also the sack in RM-B and the flour in UB-3. | Kaw Point: confirm the lot. I would not release anything while waiting. |

**Sheet: 8 Silos and bins**

| When each silo and bin was affected |   |   |   |   |   |
|---|---|---|---|---|---|
| Affected from the first affected material going in until a wet clean is released. |   |   |   |   |   |
| Silo or bin | Affected from | What went in | Affected until | Ended by | Batches that drew from it |
| RWB-1 | 25 Feb 12:48 | Rework from L1-26175 | 3 Apr 20:10 | SAN-2658 | 7 |
| RWB-2 | 2 Mar 13:25 | Rework from L3-26193 | 20 May 16:50 | SAN-2693 | 16 |
| RWB-2 | 17 Jun 10:22 | Returned lot 26061-3A dumped by RW-26560 | Still affected | None yet: needs a wet clean, swab and QA release | 9 |
| SILO-1 | 4 Mar 10:20 | 9,400 lb moved from SILO-2, MV204418 | 21 Mar 16:30 | SAN-2651 | 32 |
| SILO-2 | 24 Feb 11:40 | HW26049B (R260224-163) put in | 6 Mar 16:05 | SAN-2639 | 16 |
| SILO-2 | 10 Mar 13:20 | 8,000 lb moved from SILO-1, MV231907 | 24 Mar 15:25 | SAN-2655 | 13 |
| SILO-3 | Not affected | No affected material went in |   |   | 0 |
| UB-3 | 28 Jul 09:30 | HW26051-S (R260317-187) put in | Still affected | None yet: needs a wet clean, swab and QA release | 5 |
| Wet cleans on file |   |   |   |   |   |
| Silo or bin | Started | Ticket and swab | Released | Result |   |
| SILO-2 | 5 Mar 07:00 | SAN-2639, PASS 8 RLU | 6 Mar 16:05 | Counts as a lot break |   |
| SILO-1 | 12 Mar 08:00 | SAN-2649, PASS 11 RLU | 13 Mar 10:40 | Does not count: SILO-1 was filled and drawn from during the wash (sheet 7, A) |   |
| SILO-1 | 20 Mar 06:00 | SAN-2651, PASS 6 RLU | 21 Mar 16:30 | Counts as a lot break |   |
| SILO-2 | 23 Mar 06:00 | SAN-2655, PASS 9 RLU | 24 Mar 15:25 | Counts as a lot break |   |
| RWB-1 | 3 Apr 18:10 | SAN-2658, PASS 4 RLU | 3 Apr 20:10 | Counts as a lot break |   |
| RWB-2 | 24 Apr 15:40 | SAN-2676, FAIL 412 RLU | Not released | Does not count: failed its swab and was not released |   |
| RWB-2 | 20 May 15:10 | SAN-2693, PASS 7 RLU | 20 May 16:50 | Counts as a lot break |   |
| UB-3 | 2 Jul 09:00 | SAN-2712, PASS 3 RLU | 2 Jul 11:15 | Counts as a lot break |   |
| RWB-1 | 10 Jul 18:20 | SAN-2725, PASS 5 RLU | 10 Jul 20:15 | Counts as a lot break |   |
