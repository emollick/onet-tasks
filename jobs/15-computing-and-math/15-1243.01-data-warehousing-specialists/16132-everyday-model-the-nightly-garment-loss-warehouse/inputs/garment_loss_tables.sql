/* ------------------------------------------------------------------
   Garment Loss subject area (PM-07) - target tables
   Server DW-SQL01, database HLU_DW.  Deployed to DEV 2026-02-09.
   Author: Elijah Ray
   Existing and unchanged: DW.DimDate, DW.DimPlant, DW.DimCustomer (P150),
   DW.DimRoute (P151), and the shared etl.* tables.
   Landing (LND) and staging (STG) tables are left to the developer.
   ------------------------------------------------------------------ */

-- ===== Dimensions and reference =====================================

-- Current state only. Wearers deleted in RAS are kept here and flagged.
CREATE TABLE DW.DimWearer (
    WearerKey        int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    WearerNo         int           NOT NULL UNIQUE,
    CustomerKey      int           NOT NULL REFERENCES DW.DimCustomer(CustomerKey),
    WearerName       nvarchar(80)  NOT NULL,
    StatusCode       char(1)       NOT NULL,          -- A, H, T
    IsDeletedInRas   bit           NOT NULL DEFAULT 0,
    UpdatedBatchId   int           NOT NULL
);

-- Type 2 on WearerKey and StatusCode. TagEpc and Size are overwritten.
CREATE TABLE DW.DimGarment (
    GarmentKey       int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    GarmentId        bigint        NOT NULL,
    WearerKey        int           NOT NULL REFERENCES DW.DimWearer(WearerKey),
    ItemNo           varchar(12)   NOT NULL,
    Size             varchar(10)   NULL,
    TagEpc           char(24)      NULL,
    StatusCode       char(2)       NOT NULL,          -- IS in service, RT retired, ST stock
    ValidFrom        datetime2(0)  NOT NULL,
    ValidTo          datetime2(0)  NOT NULL,
    IsCurrent        bit           NOT NULL,
    BatchId          int           NOT NULL
);

CREATE TABLE DW.RefLossPolicy (
    AcctClass        char(2)       NOT NULL,
    DaysToLost       smallint      NOT NULL,
    IsCharged        bit           NOT NULL,
    InForceFrom      date          NOT NULL,
    UpdatedBatchId   int           NOT NULL,
    PRIMARY KEY (AcctClass, InForceFrom)
);

-- ===== Facts ========================================================

-- Grain: one row per stop line. A corrected stop replaces the earlier version.
CREATE TABLE DW.FactStopDelivery (
    StopId           bigint        NOT NULL,
    LineNum          smallint      NOT NULL,
    RouteDateKey     int           NOT NULL REFERENCES DW.DimDate(DateKey),
    RouteKey         int           NOT NULL REFERENCES DW.DimRoute(RouteKey),
    CustomerKey      int           NOT NULL REFERENCES DW.DimCustomer(CustomerKey),
    StopNo           smallint      NOT NULL,
    StopStatus       char(1)       NOT NULL,          -- D, P, S, R
    ItemNo           varchar(12)   NOT NULL,
    QtyExpected      int           NOT NULL,
    QtyDelivered     int           NOT NULL,
    QtyPickedUp      int           NOT NULL,
    SyncedAt         datetime2(0)  NOT NULL,
    BatchId          int           NOT NULL,
    PRIMARY KEY (StopId, LineNum)
);

-- Grain: one row per read, after repeat reads are removed.
CREATE TABLE DW.FactGarmentScan (
    GarmentKey       int           NOT NULL REFERENCES DW.DimGarment(GarmentKey),
    PlantKey         int           NOT NULL REFERENCES DW.DimPlant(PlantKey),
    ReadPoint        char(2)       NOT NULL,          -- SI, CO, LO
    ReadTs           datetime2(0)  NOT NULL,
    ReadDateKey      int           NOT NULL REFERENCES DW.DimDate(DateKey),
    RouteKey         int           NULL REFERENCES DW.DimRoute(RouteKey),      -- LO only
    StopNo           smallint      NULL,                                      -- LO only
    RouteDateKey     int           NULL,                                      -- LO only
    SourceFile       varchar(40)   NOT NULL,
    BatchId          int           NOT NULL,
    PRIMARY KEY (GarmentKey, ReadPoint, ReadTs)
);

-- Grain: one row per garment per trip (load-out to next soil-in). Accumulating.
CREATE TABLE DW.FactGarmentCycle (
    CycleKey         bigint IDENTITY(1,1) NOT NULL PRIMARY KEY,
    GarmentId        bigint        NOT NULL,
    GarmentKey       int           NOT NULL REFERENCES DW.DimGarment(GarmentKey),
    WearerKey        int           NOT NULL REFERENCES DW.DimWearer(WearerKey),
    CustomerKey      int           NOT NULL REFERENCES DW.DimCustomer(CustomerKey),
    RouteKey         int           NOT NULL REFERENCES DW.DimRoute(RouteKey),
    StopId           bigint        NULL,               -- null until the stop syncs
    LoadOutTs        datetime2(0)  NOT NULL,
    OutDate          date          NOT NULL,           -- route date, clock start
    DeliveryStatus   char(1)       NULL,               -- D, P, S, R; null = assumed delivered
    SoilInTs         datetime2(0)  NULL,               -- clock stop
    CleanOutTs       datetime2(0)  NULL,
    UpdatedBatchId   int           NOT NULL,
    UNIQUE (GarmentId, LoadOutTs)
);

-- Grain: one row per open trip 14 or more days out, per calendar day.
CREATE TABLE DW.FactGarmentLossDaily (
    SnapshotDateKey  int           NOT NULL REFERENCES DW.DimDate(DateKey),
    CycleKey         bigint        NOT NULL REFERENCES DW.FactGarmentCycle(CycleKey),
    CustomerKey      int           NOT NULL REFERENCES DW.DimCustomer(CustomerKey),
    WearerKey        int           NOT NULL REFERENCES DW.DimWearer(WearerKey),
    RouteKey         int           NOT NULL REFERENCES DW.DimRoute(RouteKey),
    DaysOut          smallint      NOT NULL,
    IsMissing        bit           NOT NULL,
    IsLost           bit           NOT NULL,
    IsOnHold         bit           NOT NULL,
    BatchId          int           NOT NULL,
    PRIMARY KEY (SnapshotDateKey, CycleKey)
);

-- Grain: one row per loss charge or found credit sent to RAS.
CREATE TABLE DW.FactLossCharge (
    LossChargeKey    int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    CycleKey         bigint        NOT NULL REFERENCES DW.FactGarmentCycle(CycleKey),
    RecType          char(1)       NOT NULL,           -- L, F
    FileId           char(8)       NOT NULL,           -- LRyyyyww
    OrigFileId       char(8)       NULL,               -- F only
    DaysOut          smallint      NULL,
    ImportStatus     char(1)       NOT NULL DEFAULT 'P', -- P pending, A accepted, R rejected
    ImportReason     varchar(60)   NULL,
    BatchId          int           NOT NULL,
    UNIQUE (CycleKey, RecType, FileId)
);

-- ===== Marts ========================================================

-- Rows for the next route day only. Rebuilt every night.
CREATE TABLE MART.RouteException (
    RouteDate        date          NOT NULL,
    DepotCode        char(3)       NOT NULL,           -- MPL, STC, DUL
    RouteNo          varchar(5)    NOT NULL,
    StopNo           smallint      NOT NULL,
    CustNo           int           NOT NULL,
    ExceptionType    char(2)       NOT NULL,           -- MG missing garment, SH short last stop
    WearerName       nvarchar(80)  NULL,
    GarmentId        bigint        NULL,
    ItemNo           varchar(12)   NULL,
    DaysOut          smallint      NULL,
    QtyShort         int           NULL,
    MissingPlants    varchar(20)   NULL                -- plants with no file tonight
);

-- Last 53 weeks, Sunday-Saturday. Feeds the Garment Loss dataset.
CREATE TABLE MART.LossByCustomerWeek (
    WeekStartDate    date          NOT NULL,
    CustNo           int           NOT NULL,
    WearerNo         int           NOT NULL,
    GarmentsMissing  int           NOT NULL,
    GarmentsLost     int           NOT NULL,
    GarmentsCharged  int           NOT NULL,
    GarmentsFound    int           NOT NULL,
    MissingPlants    varchar(20)   NULL,
    PRIMARY KEY (WeekStartDate, CustNo, WearerNo)
);
GO
