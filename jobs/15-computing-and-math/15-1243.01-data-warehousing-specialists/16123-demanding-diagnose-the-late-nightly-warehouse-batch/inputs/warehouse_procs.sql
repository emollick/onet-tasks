/* ============================================================================
   NDW build procedures, scripted from DWPRD01.NDW  2026-02-16 08:31  T.Murray
   Three build procedures and the two event tables.
   ============================================================================ */

CREATE TABLE dbo.FACT_LINE_EVENT
(
    OrderLineKey   bigint        NOT NULL,
    EventSeq       smallint      NOT NULL,
    EventDate      date          NOT NULL,   -- batch date of the order night
    EventTypeKey   smallint      NOT NULL,   -- pick, short, sub, load, deliver, credit ...
    ItemKey        int           NOT NULL,
    LocationKey    smallint      NOT NULL,
    CustomerKey    int           NOT NULL,
    Cases          decimal(9,2)  NULL,
    CatchWeightLb  decimal(9,3)  NULL,
    ExtAmount      decimal(12,4) NULL,
    LoadRunId      int           NOT NULL,
    CONSTRAINT PK_FACT_LINE_EVENT PRIMARY KEY CLUSTERED (OrderLineKey, EventSeq, EventDate)
) ON psEventMonth (EventDate) WITH (DATA_COMPRESSION = PAGE);
GO
CREATE TABLE dbo.FACT_CASE_SCAN
(
    ScanKey        bigint        NOT NULL,
    EventDate      date          NOT NULL,
    OrderLineKey   bigint        NOT NULL,
    ItemKey        int           NOT NULL,
    LocationKey    smallint      NOT NULL,
    ScanPoint      char(2)       NOT NULL,
    CasesScanned   smallint      NOT NULL,
    LoadRunId      int           NOT NULL,
    CONSTRAINT PK_FACT_CASE_SCAN PRIMARY KEY CLUSTERED (ScanKey, EventDate)
) ON psEventMonth (EventDate) WITH (DATA_COMPRESSION = PAGE);
GO

/* ---------------------------------------------------------------------------
   NA010  A_ITEM_DAY
   2023-08-14 RV  created
   2024-01-09 RV  read the open month by partition number, was a full scan
   --------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_A_ITEM_DAY @BatchDate date
AS
BEGIN
    SET NOCOUNT, XACT_ABORT ON;

    TRUNCATE TABLE NDW_STAGE.wrk.ItemDay;

    INSERT NDW_STAGE.wrk.ItemDay WITH (TABLOCK)
           (ItemKey, LocationKey, EventDate, CasesOrdered, CasesShipped, CasesShort, CasesCredited, NetAmount)
    SELECT e.ItemKey, e.LocationKey, e.EventDate,
           SUM(CASE WHEN t.EventGroup = 'ORD' THEN e.Cases ELSE 0 END),
           SUM(CASE WHEN t.EventGroup = 'SHP' THEN e.Cases ELSE 0 END),
           SUM(CASE WHEN t.EventGroup = 'SHT' THEN e.Cases ELSE 0 END),
           SUM(CASE WHEN t.EventGroup = 'CRD' THEN e.Cases ELSE 0 END),
           SUM(e.ExtAmount * t.AmountSign)
    FROM   dbo.FACT_LINE_EVENT e
    JOIN   dbo.DIM_EVENT_TYPE  t ON t.EventTypeKey = e.EventTypeKey
    WHERE  $PARTITION.pfEventMonth(e.EventDate) = $PARTITION.pfEventMonth(@BatchDate)   -- open month
    GROUP BY e.ItemKey, e.LocationKey, e.EventDate;

    MERGE dbo.AGG_ITEM_DAY AS tgt
    USING NDW_STAGE.wrk.ItemDay AS src
       ON  tgt.EventDate = src.EventDate AND tgt.ItemKey = src.ItemKey AND tgt.LocationKey = src.LocationKey
    WHEN MATCHED THEN UPDATE SET
         CasesOrdered = src.CasesOrdered, CasesShipped = src.CasesShipped, CasesShort = src.CasesShort,
         CasesCredited = src.CasesCredited, NetAmount = src.NetAmount, UpdatedOn = SYSDATETIME()
    WHEN NOT MATCHED BY TARGET THEN
         INSERT (ItemKey, LocationKey, EventDate, CasesOrdered, CasesShipped, CasesShort, CasesCredited, NetAmount, UpdatedOn)
         VALUES (src.ItemKey, src.LocationKey, src.EventDate, src.CasesOrdered, src.CasesShipped, src.CasesShort,
                 src.CasesCredited, src.NetAmount, SYSDATETIME());

    EXEC etl.usp_LogRows @Job = 'NA010', @BatchDate = @BatchDate, @Rows = @@ROWCOUNT;
END
GO

/* ---------------------------------------------------------------------------
   NA020  A_FILL_RATE      same open-month pattern as NA010
   2026-01-28 RV  26.02 fill rate rounds to one decimal
   --------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_A_FILL_RATE @BatchDate date
AS
BEGIN
    SET NOCOUNT, XACT_ABORT ON;

    TRUNCATE TABLE NDW_STAGE.wrk.FillRate;

    INSERT NDW_STAGE.wrk.FillRate WITH (TABLOCK) (ItemKey, LocationKey, EventDate, CasesLoaded, CasesPicked, FillPct)
    SELECT s.ItemKey, s.LocationKey, s.EventDate,
           SUM(CASE WHEN s.ScanPoint = 'LD' THEN s.CasesScanned ELSE 0 END),
           SUM(CASE WHEN s.ScanPoint = 'PK' THEN s.CasesScanned ELSE 0 END),
           ROUND(100.0 * SUM(CASE WHEN s.ScanPoint = 'LD' THEN s.CasesScanned ELSE 0 END)
                 / NULLIF(SUM(CASE WHEN s.ScanPoint = 'PK' THEN s.CasesScanned ELSE 0 END), 0), 1)
    FROM   dbo.FACT_CASE_SCAN s
    WHERE  $PARTITION.pfEventMonth(s.EventDate) = $PARTITION.pfEventMonth(@BatchDate)
    GROUP BY s.ItemKey, s.LocationKey, s.EventDate;

    MERGE dbo.AGG_FILL_RATE AS tgt
    USING NDW_STAGE.wrk.FillRate AS src
       ON  tgt.EventDate = src.EventDate AND tgt.ItemKey = src.ItemKey AND tgt.LocationKey = src.LocationKey
    WHEN MATCHED THEN UPDATE SET CasesLoaded = src.CasesLoaded, CasesPicked = src.CasesPicked, FillPct = src.FillPct
    WHEN NOT MATCHED BY TARGET THEN
         INSERT (ItemKey, LocationKey, EventDate, CasesLoaded, CasesPicked, FillPct)
         VALUES (src.ItemKey, src.LocationKey, src.EventDate, src.CasesLoaded, src.CasesPicked, src.FillPct);

    EXEC etl.usp_LogRows @Job = 'NA020', @BatchDate = @BatchDate, @Rows = @@ROWCOUNT;
END
GO

/* ---------------------------------------------------------------------------
   NM010  M_DEMAND_SIGNAL
   56-day history for every item, building and customer group ordered tonight:
   moving averages, weekday index, outlier trim.
   --------------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE etl.usp_M_DEMAND_SIGNAL @BatchDate date
AS
BEGIN
    SET NOCOUNT, XACT_ABORT ON;

    SELECT DISTINCT ItemKey, LocationKey, CustomerGroupKey
    INTO   #touched
    FROM   NDW_STAGE.oms.ORDER_LINE
    WHERE  BatchDate = @BatchDate;

    SELECT a.ItemKey, a.LocationKey, a.EventDate, a.CasesOrdered, a.CasesShort, c.CustomerGroupKey,
           c.ShareOfCases * a.CasesOrdered AS GroupCases
    INTO   #hist
    FROM   dbo.AGG_ITEM_DAY a
    JOIN   dbo.BRIDGE_ITEM_GROUP c ON c.ItemKey = a.ItemKey AND c.LocationKey = a.LocationKey
    JOIN   #touched t ON t.ItemKey = c.ItemKey AND t.LocationKey = c.LocationKey AND t.CustomerGroupKey = c.CustomerGroupKey
    WHERE  a.EventDate > DATEADD(DAY, -56, @BatchDate) AND a.EventDate <= @BatchDate;

    CREATE CLUSTERED INDEX cx ON #hist (ItemKey, LocationKey, CustomerGroupKey, EventDate);

    SELECT h.*,
           AVG(GroupCases)  OVER (PARTITION BY ItemKey, LocationKey, CustomerGroupKey ORDER BY EventDate ROWS 6  PRECEDING) AS Avg7,
           AVG(GroupCases)  OVER (PARTITION BY ItemKey, LocationKey, CustomerGroupKey ORDER BY EventDate ROWS 27 PRECEDING) AS Avg28,
           STDEV(GroupCases)OVER (PARTITION BY ItemKey, LocationKey, CustomerGroupKey ORDER BY EventDate ROWS 27 PRECEDING) AS Sd28,
           PERCENTILE_CONT(0.9) WITHIN GROUP (ORDER BY GroupCases) OVER (PARTITION BY ItemKey, LocationKey, DATEPART(WEEKDAY, EventDate)) AS P90Wd
    INTO   #signal
    FROM   #hist h;

    DELETE d
    FROM   mart.DEMAND_SIGNAL d
    JOIN   (SELECT DISTINCT ItemKey, LocationKey FROM #touched) t ON t.ItemKey = d.ItemKey AND t.LocationKey = d.LocationKey;

    INSERT mart.DEMAND_SIGNAL WITH (TABLOCK) (ItemKey, LocationKey, SignalDate, BaseCases, PeakCases, WeekdayIndex, OutlierDays)
    SELECT ItemKey, LocationKey, @BatchDate,
           SUM(CASE WHEN EventDate = @BatchDate THEN Avg28 END),
           MAX(P90Wd),
           SUM(CASE WHEN EventDate = @BatchDate THEN Avg7 END) / NULLIF(SUM(CASE WHEN EventDate = @BatchDate THEN Avg28 END), 0),
           COUNT(DISTINCT CASE WHEN GroupCases > Avg28 + 3 * Sd28 THEN EventDate END)
    FROM   #signal
    GROUP BY ItemKey, LocationKey;

    EXEC etl.usp_LogRows @Job = 'NM010', @BatchDate = @BatchDate, @Rows = @@ROWCOUNT;
END
GO
