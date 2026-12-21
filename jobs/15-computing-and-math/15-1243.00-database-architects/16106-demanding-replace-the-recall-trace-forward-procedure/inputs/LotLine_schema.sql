/* ---------------------------------------------------------------------------
   LotLine   release 7.4   schema script (tables, keys, indexes)
   Scripted from KC-SQL02.LotLine  2026-08-12 19:06 CT   C. Moore
   Only objects used by inventory, sanitation and recall are included.
   All tenants share these tables. Keys are unique within a tenant.
--------------------------------------------------------------------------- */
CREATE SCHEMA ref;
GO
CREATE SCHEMA inv;
GO
CREATE SCHEMA san;
GO
CREATE SCHEMA lot;
GO

CREATE TABLE ref.Item (
    TenantID        int           NOT NULL,
    ItemID          int           NOT NULL,
    ItemCode        varchar(20)   NOT NULL,
    Description     varchar(80)   NOT NULL,
    ItemType        varchar(3)    NOT NULL,   -- RM, WIP, RW (rework), FG
    StockUom        varchar(4)    NOT NULL,
    CONSTRAINT PK_Item PRIMARY KEY CLUSTERED (TenantID, ItemID)
);
CREATE TABLE ref.ItemUom (
    TenantID        int           NOT NULL,
    ItemID          int           NOT NULL,
    Uom             varchar(4)    NOT NULL,
    LbPerUom        decimal(12,4) NOT NULL,
    CONSTRAINT PK_ItemUom PRIMARY KEY CLUSTERED (TenantID, ItemID, Uom)
);
CREATE TABLE ref.Location (
    TenantID        int           NOT NULL,
    LocationID      int           NOT NULL,
    LocationCode    varchar(12)   NOT NULL,
    Description     varchar(80)   NULL,
    LocationType    varchar(6)    NOT NULL,   -- RACK, SILO, BIN, 3PL
    IsShared        bit           NOT NULL CONSTRAINT DF_Location_IsShared DEFAULT (0),
                                              -- 1 = silo or bin, contents run together
    CONSTRAINT PK_Location PRIMARY KEY CLUSTERED (TenantID, LocationID)
);
CREATE TABLE ref.Supplier (
    TenantID        int           NOT NULL,
    SupplierID      int           NOT NULL,
    SupplierCode    varchar(12)   NOT NULL,
    SupplierName    varchar(80)   NOT NULL,
    City            varchar(60)   NULL,
    CONSTRAINT PK_Supplier PRIMARY KEY CLUSTERED (TenantID, SupplierID)
);
CREATE TABLE ref.Customer (
    TenantID        int           NOT NULL,
    CustomerID      int           NOT NULL,
    CustomerNo      varchar(12)   NOT NULL,
    CustomerName    varchar(80)   NOT NULL,
    City            varchar(60)   NULL,
    State           char(2)       NULL,
    CONSTRAINT PK_Customer PRIMARY KEY CLUSTERED (TenantID, CustomerID)
);
GO

CREATE TABLE inv.Lot (
    TenantID        int           NOT NULL,
    LotID           int           NOT NULL,   -- numbered per tenant
    ItemID          int           NOT NULL,
    LotCode         varchar(20)   NOT NULL,
    SupplierID      int           NULL,       -- who we bought it from
    SupplierLotCode varchar(30)   NULL,       -- as keyed at the dock
    SupplierBOL     varchar(20)   NULL,
    CreatedUtc      datetime2(0)  NOT NULL,
    QAStatus        varchar(4)    NOT NULL,
    CONSTRAINT PK_Lot PRIMARY KEY CLUSTERED (TenantID, LotID)
);
CREATE INDEX IX_Lot_SupplierLot ON inv.Lot (TenantID, SupplierID, SupplierLotCode);

CREATE TABLE inv.WorkOrder (
    TenantID        int           NOT NULL,
    WorkOrderID     int           NOT NULL,   -- numbered per tenant
    WONo            varchar(12)   NOT NULL,
    ItemID          int           NOT NULL,
    LineCode        varchar(4)    NOT NULL,
    BatchLb         decimal(12,2) NOT NULL,
    StartUtc        datetime2(0)  NOT NULL,   -- operator presses Start
    CloseUtc        datetime2(0)  NULL,       -- supervisor closes the order
    Status          varchar(8)    NOT NULL,   -- OPEN, CLOSED
    CONSTRAINT PK_WorkOrder PRIMARY KEY CLUSTERED (TenantID, WorkOrderID)
);
CREATE INDEX IX_WorkOrder_Start ON inv.WorkOrder (TenantID, StartUtc) INCLUDE (CloseUtc, Status);

CREATE TABLE inv.WorkOrderMaterial (
    TenantID         int           NOT NULL,
    WorkOrderID      int           NOT NULL,
    LineNum          smallint      NOT NULL,
    ItemID           int           NOT NULL,
    PlannedLb        decimal(12,2) NOT NULL,
    IssueMethod      char(1)       NOT NULL,  -- S = scanned, B = backflushed
    SourceLocationID int           NOT NULL,
    CONSTRAINT PK_WorkOrderMaterial PRIMARY KEY CLUSTERED (TenantID, WorkOrderID, LineNum)
);

CREATE TABLE inv.Shipment (
    TenantID        int           NOT NULL,
    ShipmentID      int           NOT NULL,
    BOLNo           varchar(20)   NOT NULL,
    CustomerID      int           NOT NULL,
    ShipDate        date          NOT NULL,   -- date printed on the BOL
    Carrier         varchar(60)   NULL,
    Status          varchar(8)    NOT NULL,
    CONSTRAINT PK_Shipment PRIMARY KEY CLUSTERED (TenantID, ShipmentID)
);

CREATE TABLE inv.InvTxn (
    TenantID        int           NOT NULL,
    TxnID           bigint        NOT NULL IDENTITY(1,1),
    TxnType         char(3)       NOT NULL,   -- OPN RCV ISS PRD MOV ADJ SHP RTN
    LotID           int           NOT NULL,
    LocationID      int           NOT NULL,
    WorkOrderID     int           NULL,
    ShipmentID      int           NULL,
    Qty             decimal(14,4) NOT NULL,   -- signed: in is plus, out is minus
    Uom             varchar(4)    NOT NULL,
    TxnUtc          datetime2(0)  NOT NULL,
    IssueMethod     char(1)       NULL,       -- ISS only
    VoidOfTxnID     bigint        NULL,
    RefNo           varchar(30)   NULL,
    UserName        varchar(30)   NOT NULL,
    CONSTRAINT PK_InvTxn PRIMARY KEY CLUSTERED (TenantID, TxnID)
);
CREATE INDEX IX_InvTxn_Lot ON inv.InvTxn (TenantID, LotID, TxnType)
    INCLUDE (WorkOrderID, ShipmentID, LocationID, Qty, Uom, TxnUtc);
CREATE INDEX IX_InvTxn_WorkOrder ON inv.InvTxn (TenantID, WorkOrderID, TxnType)
    INCLUDE (LotID, LocationID, Qty, Uom);
CREATE INDEX IX_InvTxn_TxnUtc ON inv.InvTxn (TenantID, TxnUtc);
GO

CREATE TABLE san.CleanLog (
    TenantID        int           NOT NULL,
    CleanID         int           NOT NULL,
    TicketNo        varchar(12)   NOT NULL,
    LocationID      int           NOT NULL,
    CleanType       varchar(4)    NOT NULL,   -- DRY, WET
    StartedAt       datetime      NOT NULL,
    CompletedAt     datetime      NULL,
    PerformedBy     varchar(60)   NULL,
    SwabResult      varchar(20)   NULL,
    ReleasedBy      varchar(40)   NULL,
    ReleasedAt      datetime      NULL,
    Remarks         varchar(200)  NULL,
    CONSTRAINT PK_CleanLog PRIMARY KEY CLUSTERED (TenantID, CleanID)
);
GO

CREATE TABLE lot.TraceRun (                    -- one row per trace, kept 3 years
    TraceRunID      bigint        NOT NULL IDENTITY(1,1),
    TenantID        int           NOT NULL,
    SupplierID      int           NULL,
    SupplierLotCode varchar(30)   NOT NULL,
    RunBy           sysname       NOT NULL CONSTRAINT DF_TraceRun_RunBy DEFAULT (ORIGINAL_LOGIN()),
    StartedUtc      datetime2(3)  NOT NULL CONSTRAINT DF_TraceRun_Started DEFAULT (SYSUTCDATETIME()),
    EndedUtc        datetime2(3)  NULL,
    LotCount        int           NULL,
    CONSTRAINT PK_TraceRun PRIMARY KEY CLUSTERED (TraceRunID)
);
CREATE INDEX IX_TraceRun_Running ON lot.TraceRun (TenantID, StartedUtc)
    WHERE EndedUtc IS NULL;                    -- monitoring page, added 2026-03

CREATE TABLE lot.RecallPacket (
    PacketID        int           NOT NULL IDENTITY(1,1),
    TenantID        int           NOT NULL,
    SupplierID      int           NULL,
    SupplierLotCode varchar(30)   NOT NULL,
    RequestedBy     varchar(60)   NOT NULL,
    CreatedUtc      datetime2(0)  NOT NULL CONSTRAINT DF_RecallPacket_Created DEFAULT (SYSUTCDATETIME()),
    CONSTRAINT PK_RecallPacket PRIMARY KEY CLUSTERED (PacketID)
);
CREATE TABLE lot.RecallPacketLot (
    PacketID        int           NOT NULL,
    LotID           int           NOT NULL,
    LevelNo         int           NOT NULL,
    QtyProducedLb   decimal(18,2) NULL,
    QtyShippedLb    decimal(18,2) NULL,
    QtyOnHandLb     decimal(18,2) NULL,
    CONSTRAINT PK_RecallPacketLot PRIMARY KEY CLUSTERED (PacketID, LotID),
    CONSTRAINT FK_RecallPacketLot_Packet FOREIGN KEY (PacketID) REFERENCES lot.RecallPacket (PacketID)
);
GO
