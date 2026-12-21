/* ---------------------------------------------------------------------------
   BurnRate 8.4.2   schema build
   Ash Creek Fuel Systems LLC
   File    : BurnRate_8.4.2_schema.sql
   Author  : D. Johnson
   Date    : 2026-11-10

   Builds all tables and indexes in an EMPTY dealer database.
   The database and its filegroups must already be there. This script does
   not create either one and stops if a filegroup is missing.

   sqlcmd -S ACFS-SQL03 -E -b -v DbName="BR_LORDSHIP" -i BurnRate_8.4.2_schema.sql
   --------------------------------------------------------------------------- */
:on error exit
USE [$(DbName)];
GO
SET ANSI_NULLS, QUOTED_IDENTIFIER, ANSI_PADDING, ANSI_WARNINGS, ARITHABORT, CONCAT_NULL_YIELDS_NULL ON;
SET NUMERIC_ROUNDABORT OFF;
SET NOCOUNT ON;
GO
IF (SELECT COUNT(*) FROM sys.filegroups WHERE name IN (N'FG_DATA', N'FG_INDEX', N'FG_HIST', N'FG_DOC')) <> 4
    THROW 50001, 'BurnRate build: one or more of FG_DATA, FG_INDEX, FG_HIST, FG_DOC is missing.', 1;
IF EXISTS (SELECT 1 FROM sys.tables WHERE is_ms_shipped = 0)
    THROW 50002, 'BurnRate build: database is not empty.', 1;
GO

CREATE SCHEMA [ref] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [ops] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [cust] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [fin] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [hist] AUTHORIZATION [dbo];
GO
CREATE SCHEMA [doc] AUTHORIZATION [dbo];
GO

-- ref.SchemaVersion
CREATE TABLE ref.SchemaVersion (
    VersionNo  varchar(12)               NOT NULL,
    AppliedAt  datetime2(0)              NOT NULL,
    AppliedBy  varchar(60)               NOT NULL,
    CONSTRAINT PK_SchemaVersion PRIMARY KEY CLUSTERED (VersionNo) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ref.ZipZone
CREATE TABLE ref.ZipZone (
    ZipZoneId   int IDENTITY(1,1)         NOT NULL,
    ZipCode     char(5)                   NOT NULL,
    ZoneCode    varchar(8)                NOT NULL,
    Town        varchar(40)               NOT NULL,
    BranchCode  char(2)                   NOT NULL,
    CONSTRAINT PK_ZipZone PRIMARY KEY CLUSTERED (ZipZoneId) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ref.TaxRate
CREATE TABLE ref.TaxRate (
    TaxRateId      int IDENTITY(1,1)         NOT NULL,
    TaxCode        varchar(10)               NOT NULL,
    EffectiveFrom  date                      NOT NULL,
    RatePct        decimal(7,4)              NOT NULL,
    CONSTRAINT PK_TaxRate PRIMARY KEY CLUSTERED (TaxRateId) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ref.DegreeDay
CREATE TABLE ref.DegreeDay (
    StationCode  char(4)                   NOT NULL,
    ReadingDate  date                      NOT NULL,
    HighF        smallint                  NOT NULL,
    LowF         smallint                  NOT NULL,
    DegreeDays   decimal(5,1)              NOT NULL,
    IsEstimated  bit                       NOT NULL,
    CONSTRAINT PK_DegreeDay PRIMARY KEY CLUSTERED (StationCode, ReadingDate) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ops.Truck
CREATE TABLE ops.Truck (
    TruckId      int IDENTITY(1,1)         NOT NULL,
    UnitNo       varchar(10)               NOT NULL,
    BranchCode   char(2)                   NOT NULL,
    CapacityGal  int                       NOT NULL,
    MeterSerial  varchar(30)               NOT NULL,
    IsActive     bit                       NOT NULL,
    CONSTRAINT PK_Truck PRIMARY KEY CLUSTERED (TruckId) ON [FG_DATA]
) ON [FG_DATA];
GO

-- ops.Driver
CREATE TABLE ops.Driver (
    DriverId    int IDENTITY(1,1)         NOT NULL,
    FullName    nvarchar(80)              NOT NULL,
    BranchCode  char(2)                   NOT NULL,
    CdlExpires  date                      NOT NULL,
    IsActive    bit                       NOT NULL,
    CONSTRAINT PK_Driver PRIMARY KEY CLUSTERED (DriverId) ON [FG_DATA]
) ON [FG_DATA];
GO

-- cust.Account
CREATE TABLE cust.Account (
    AccountId     int IDENTITY(1,1)         NOT NULL,
    AccountNo     varchar(12)               NOT NULL,
    BranchCode    char(2)                   NOT NULL,
    DisplayName   nvarchar(120)             NOT NULL,
    ServiceAddr1  nvarchar(100)             NOT NULL,
    ServiceAddr2  nvarchar(60)              NULL,
    ZipCode       char(5)                   NOT NULL,
    Phone1        varchar(20)               NULL,
    Email         varchar(120)              NULL,
    StatusCode    char(1)                   NOT NULL,
    CreditCode    char(2)                   NOT NULL,
    Notes         nvarchar(1000)            NULL,
    OpenedOn      date                      NOT NULL,
    RowVer        rowversion                NOT NULL,
    CONSTRAINT PK_Account PRIMARY KEY CLUSTERED (AccountId) ON [FG_DATA]
) ON [FG_DATA];
CREATE UNIQUE NONCLUSTERED INDEX UX_Account_AccountNo ON cust.Account (AccountNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Account_Name ON cust.Account (DisplayName) INCLUDE (AccountNo, StatusCode) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Account_Zip ON cust.Account (ZipCode, StatusCode) ON [FG_INDEX];
GO

-- cust.Tank
CREATE TABLE cust.Tank (
    TankId          int IDENTITY(1,1)         NOT NULL,
    AccountId       int                       NOT NULL,
    TankNo          tinyint                   NOT NULL,
    ProductCode     varchar(6)                NOT NULL,
    CapacityGal     smallint                  NOT NULL,
    KFactor         decimal(7,3)              NOT NULL,
    HotWaterGalDay  decimal(5,2)              NOT NULL,
    MonitorSerial   varchar(20)               NULL,
    Location        nvarchar(200)             NULL,
    InstalledOn     date                      NULL,
    RowVer          rowversion                NOT NULL,
    CONSTRAINT PK_Tank PRIMARY KEY CLUSTERED (TankId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_Tank_Account ON cust.Tank (AccountId, TankNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Tank_Monitor ON cust.Tank (MonitorSerial) INCLUDE (TankId) ON [FG_INDEX];
GO

-- cust.PricePlan
CREATE TABLE cust.PricePlan (
    PricePlanId        int IDENTITY(1,1)         NOT NULL,
    AccountId          int                       NOT NULL,
    PlanCode           varchar(8)                NOT NULL,
    SeasonYear         smallint                  NOT NULL,
    CapPrice           decimal(9,4)              NULL,
    FixedPrice         decimal(9,4)              NULL,
    GallonsContracted  int                       NOT NULL,
    StartsOn           date                      NOT NULL,
    EndsOn             date                      NOT NULL,
    CONSTRAINT PK_PricePlan PRIMARY KEY CLUSTERED (PricePlanId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_PricePlan_Account ON cust.PricePlan (AccountId, SeasonYear) ON [FG_INDEX];
GO

-- ops.Delivery
CREATE TABLE ops.Delivery (
    DeliveryId   bigint IDENTITY(1,1)      NOT NULL,
    TankId       int                       NOT NULL,
    AccountId    int                       NOT NULL,
    TruckId      int                       NOT NULL,
    DriverId     int                       NOT NULL,
    TicketNo     varchar(14)               NOT NULL,
    DeliveredAt  datetime2(0)              NOT NULL,
    Gallons      decimal(8,1)              NOT NULL,
    PriceGal     decimal(9,4)              NOT NULL,
    StickBefore  decimal(5,1)              NULL,
    StickAfter   decimal(5,1)              NULL,
    StatusCode   char(1)                   NOT NULL,
    DriverNote   nvarchar(400)             NULL,
    RowVer       rowversion                NOT NULL,
    CONSTRAINT PK_Delivery PRIMARY KEY CLUSTERED (DeliveryId) ON [FG_DATA]
) ON [FG_DATA];
CREATE UNIQUE NONCLUSTERED INDEX UX_Delivery_Ticket ON ops.Delivery (TicketNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Delivery_Tank_Date ON ops.Delivery (TankId, DeliveredAt) INCLUDE (Gallons) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Delivery_Account_Date ON ops.Delivery (AccountId, DeliveredAt) INCLUDE (Gallons, PriceGal, StatusCode) ON [FG_INDEX];
GO

-- ops.DeliveryLine
CREATE TABLE ops.DeliveryLine (
    DeliveryLineId  bigint IDENTITY(1,1)      NOT NULL,
    DeliveryId      bigint                    NOT NULL,
    ItemCode        varchar(12)               NOT NULL,
    Qty             decimal(10,2)             NOT NULL,
    UnitPrice       decimal(9,4)              NOT NULL,
    TaxCode         varchar(10)               NOT NULL,
    LineAmt         decimal(11,2)             NOT NULL,
    Memo            nvarchar(100)             NULL,
    CONSTRAINT PK_DeliveryLine PRIMARY KEY CLUSTERED (DeliveryLineId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_DeliveryLine_Delivery ON ops.DeliveryLine (DeliveryId) INCLUDE (LineAmt) ON [FG_INDEX];
GO

-- ops.DeliveryForecast
CREATE TABLE ops.DeliveryForecast (
    TankId          int                       NOT NULL,
    ForecastDate    date                      NOT NULL,
    DegreeDaysUsed  decimal(7,1)              NOT NULL,
    GallonsBurned   decimal(8,1)              NOT NULL,
    GallonsLeft     decimal(8,1)              NOT NULL,
    KFactorUsed     decimal(7,3)              NOT NULL,
    DaysToReserve   smallint                  NOT NULL,
    Priority        tinyint                   NOT NULL,
    CalcAt          datetime2(0)              NOT NULL,
    RunId           int                       NOT NULL,
    CONSTRAINT PK_DeliveryForecast PRIMARY KEY CLUSTERED (TankId, ForecastDate) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_DeliveryForecast_Date ON ops.DeliveryForecast (ForecastDate, Priority) INCLUDE (TankId, GallonsLeft, DaysToReserve) ON [FG_INDEX];
GO

-- ops.RouteStop
CREATE TABLE ops.RouteStop (
    RouteStopId  bigint IDENTITY(1,1)      NOT NULL,
    RouteDate    date                      NOT NULL,
    TruckId      int                       NOT NULL,
    StopSeq      smallint                  NOT NULL,
    TankId       int                       NOT NULL,
    DeliveryId   bigint                    NULL,
    PlannedGal   decimal(8,1)              NOT NULL,
    EtaAt        datetime2(0)              NULL,
    SkipReason   varchar(40)               NULL,
    CONSTRAINT PK_RouteStop PRIMARY KEY CLUSTERED (RouteStopId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_RouteStop_Date_Truck ON ops.RouteStop (RouteDate, TruckId, StopSeq) ON [FG_INDEX];
GO

-- ops.ServiceCall
CREATE TABLE ops.ServiceCall (
    ServiceCallId  int IDENTITY(1,1)         NOT NULL,
    AccountId      int                       NOT NULL,
    CallNo         varchar(12)               NOT NULL,
    OpenedAt       datetime2(0)              NOT NULL,
    ClosedAt       datetime2(0)              NULL,
    TechId         int                       NULL,
    ProblemCode    varchar(8)                NOT NULL,
    Complaint      nvarchar(500)             NULL,
    WorkDone       nvarchar(1500)            NULL,
    StatusCode     char(1)                   NOT NULL,
    RowVer         rowversion                NOT NULL,
    CONSTRAINT PK_ServiceCall PRIMARY KEY CLUSTERED (ServiceCallId) ON [FG_DATA]
) ON [FG_DATA];
CREATE UNIQUE NONCLUSTERED INDEX UX_ServiceCall_CallNo ON ops.ServiceCall (CallNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_ServiceCall_Account ON ops.ServiceCall (AccountId, OpenedAt) INCLUDE (StatusCode) ON [FG_INDEX];
GO

-- ops.ServicePart
CREATE TABLE ops.ServicePart (
    ServicePartId  int IDENTITY(1,1)         NOT NULL,
    ServiceCallId  int                       NOT NULL,
    PartNo         varchar(24)               NOT NULL,
    Descr          nvarchar(60)              NOT NULL,
    Qty            decimal(8,2)              NOT NULL,
    UnitPrice      decimal(9,4)              NOT NULL,
    CONSTRAINT PK_ServicePart PRIMARY KEY CLUSTERED (ServicePartId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_ServicePart_Call ON ops.ServicePart (ServiceCallId) ON [FG_INDEX];
GO

-- fin.Invoice
CREATE TABLE fin.Invoice (
    InvoiceId    bigint IDENTITY(1,1)      NOT NULL,
    AccountId    int                       NOT NULL,
    InvoiceNo    varchar(14)               NOT NULL,
    InvoiceDate  date                      NOT NULL,
    DueDate      date                      NOT NULL,
    SourceCode   char(1)                   NOT NULL,
    SourceId     bigint                    NOT NULL,
    SubTotal     decimal(11,2)             NOT NULL,
    TaxAmt       decimal(9,2)              NOT NULL,
    TotalAmt     decimal(11,2)             NOT NULL,
    OpenAmt      decimal(11,2)             NOT NULL,
    Memo         nvarchar(200)             NULL,
    RowVer       rowversion                NOT NULL,
    CONSTRAINT PK_Invoice PRIMARY KEY CLUSTERED (InvoiceId) ON [FG_DATA]
) ON [FG_DATA];
CREATE UNIQUE NONCLUSTERED INDEX UX_Invoice_InvoiceNo ON fin.Invoice (InvoiceNo) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Invoice_Account_Date ON fin.Invoice (AccountId, InvoiceDate) INCLUDE (TotalAmt, OpenAmt) ON [FG_INDEX];
GO

-- fin.InvoiceLine
CREATE TABLE fin.InvoiceLine (
    InvoiceLineId  bigint IDENTITY(1,1)      NOT NULL,
    InvoiceId      bigint                    NOT NULL,
    GlCode         varchar(12)               NOT NULL,
    Descr          nvarchar(60)              NOT NULL,
    Qty            decimal(10,2)             NOT NULL,
    UnitPrice      decimal(9,4)              NOT NULL,
    LineAmt        decimal(11,2)             NOT NULL,
    CONSTRAINT PK_InvoiceLine PRIMARY KEY CLUSTERED (InvoiceLineId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_InvoiceLine_Invoice ON fin.InvoiceLine (InvoiceId) INCLUDE (GlCode, LineAmt) ON [FG_INDEX];
GO

-- fin.Payment
CREATE TABLE fin.Payment (
    PaymentId   bigint IDENTITY(1,1)      NOT NULL,
    AccountId   int                       NOT NULL,
    ReceivedOn  date                      NOT NULL,
    MethodCode  varchar(4)                NOT NULL,
    Amount      decimal(11,2)             NOT NULL,
    BatchNo     varchar(14)               NOT NULL,
    CheckNo     varchar(20)               NULL,
    PostedAt    datetime2(0)              NOT NULL,
    Memo        nvarchar(100)             NULL,
    CONSTRAINT PK_Payment PRIMARY KEY CLUSTERED (PaymentId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_Payment_Account ON fin.Payment (AccountId, ReceivedOn) INCLUDE (Amount) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_Payment_Batch ON fin.Payment (BatchNo) ON [FG_INDEX];
GO

-- fin.ArLedger
CREATE TABLE fin.ArLedger (
    ArLedgerId   bigint IDENTITY(1,1)      NOT NULL,
    AccountId    int                       NOT NULL,
    PostedAt     datetime2(0)              NOT NULL,
    EntryType    char(2)                   NOT NULL,
    RefId        bigint                    NOT NULL,
    Debit        decimal(11,2)             NOT NULL,
    Credit       decimal(11,2)             NOT NULL,
    Balance      decimal(11,2)             NOT NULL,
    AgingBucket  tinyint                   NOT NULL,
    Memo         nvarchar(60)              NULL,
    CONSTRAINT PK_ArLedger PRIMARY KEY CLUSTERED (ArLedgerId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_ArLedger_Account ON fin.ArLedger (AccountId, PostedAt) INCLUDE (Debit, Credit, Balance) ON [FG_INDEX];
GO

-- hist.TankReading
CREATE TABLE hist.TankReading (
    TankId     int                       NOT NULL,
    ReadAt     datetime2(0)              NOT NULL,
    LevelPct   decimal(5,2)              NOT NULL,
    TempF      smallint                  NOT NULL,
    BatteryMv  smallint                  NOT NULL,
    SignalDb   smallint                  NOT NULL,
    AlarmCode  tinyint                   NOT NULL,
    CONSTRAINT PK_TankReading PRIMARY KEY CLUSTERED (TankId, ReadAt) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST]
) ON [FG_HIST];
CREATE NONCLUSTERED INDEX IX_TankReading_ReadAt ON hist.TankReading (ReadAt, AlarmCode) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST];
GO

-- hist.TruckPing
CREATE TABLE hist.TruckPing (
    TruckId   int                       NOT NULL,
    PingAt    datetime2(0)              NOT NULL,
    Lat       decimal(9,6)              NOT NULL,
    Lon       decimal(9,6)              NOT NULL,
    SpeedMph  tinyint                   NOT NULL,
    PtoOn     bit                       NOT NULL,
    CONSTRAINT PK_TruckPing PRIMARY KEY CLUSTERED (TruckId, PingAt) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST]
) ON [FG_HIST];
GO

-- hist.AuditLog
CREATE TABLE hist.AuditLog (
    AuditId     bigint                    NOT NULL,
    ChangedAt   datetime2(3)              NOT NULL,
    ChangedBy   varchar(60)               NOT NULL,
    TableName   varchar(60)               NOT NULL,
    KeyValue    varchar(40)               NOT NULL,
    ActionCode  char(1)                   NOT NULL,
    OldValues   nvarchar(1000)            NULL,
    NewValues   nvarchar(1000)            NULL,
    CONSTRAINT PK_AuditLog PRIMARY KEY CLUSTERED (AuditId) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST]
) ON [FG_HIST];
CREATE NONCLUSTERED INDEX IX_AuditLog_Table_Key ON hist.AuditLog (TableName, KeyValue, ChangedAt) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST];
GO

-- hist.KFactorHistory
CREATE TABLE hist.KFactorHistory (
    KFactorHistoryId  bigint IDENTITY(1,1)      NOT NULL,
    TankId            int                       NOT NULL,
    ChangedOn         date                      NOT NULL,
    OldK              decimal(7,3)              NOT NULL,
    NewK              decimal(7,3)              NOT NULL,
    DeliveryId        bigint                    NULL,
    CONSTRAINT PK_KFactorHistory PRIMARY KEY CLUSTERED (KFactorHistoryId) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST]
) ON [FG_HIST];
CREATE NONCLUSTERED INDEX IX_KFactorHistory_Tank ON hist.KFactorHistory (TankId, ChangedOn) WITH (DATA_COMPRESSION = PAGE) ON [FG_HIST];
GO

-- doc.DocumentMeta
CREATE TABLE doc.DocumentMeta (
    DocumentId  bigint                    NOT NULL,
    AccountId   int                       NOT NULL,
    DocType     varchar(8)                NOT NULL,
    RefId       bigint                    NOT NULL,
    FileName    nvarchar(80)              NOT NULL,
    CapturedAt  datetime2(0)              NOT NULL,
    SizeBytes   int                       NOT NULL,
    Sha256      binary(32)                NOT NULL,
    CONSTRAINT PK_DocumentMeta PRIMARY KEY CLUSTERED (DocumentId) ON [FG_DATA]
) ON [FG_DATA];
CREATE NONCLUSTERED INDEX IX_DocumentMeta_Account ON doc.DocumentMeta (AccountId, DocType, CapturedAt) INCLUDE (RefId) ON [FG_INDEX];
CREATE NONCLUSTERED INDEX IX_DocumentMeta_Ref ON doc.DocumentMeta (DocType, RefId) ON [FG_INDEX];
GO

-- doc.DocumentImage
CREATE TABLE doc.DocumentImage (
    DocumentId   bigint                    NOT NULL,
    ContentType  varchar(40)               NOT NULL,
    Content      varbinary(max)            NOT NULL,
    CONSTRAINT PK_DocumentImage PRIMARY KEY CLUSTERED (DocumentId) ON [FG_DOC]
) ON [FG_DOC] TEXTIMAGE_ON [FG_DOC];
GO

-- foreign keys
ALTER TABLE cust.Tank WITH CHECK ADD CONSTRAINT FK_Tank_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE cust.PricePlan WITH CHECK ADD CONSTRAINT FK_PricePlan_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE ops.Delivery WITH CHECK ADD CONSTRAINT FK_Delivery_Tank FOREIGN KEY (TankId) REFERENCES cust.Tank (TankId);
ALTER TABLE ops.Delivery WITH CHECK ADD CONSTRAINT FK_Delivery_Truck FOREIGN KEY (TruckId) REFERENCES ops.Truck (TruckId);
ALTER TABLE ops.Delivery WITH CHECK ADD CONSTRAINT FK_Delivery_Driver FOREIGN KEY (DriverId) REFERENCES ops.Driver (DriverId);
ALTER TABLE ops.DeliveryLine WITH CHECK ADD CONSTRAINT FK_DeliveryLine_Delivery FOREIGN KEY (DeliveryId) REFERENCES ops.Delivery (DeliveryId);
ALTER TABLE ops.ServiceCall WITH CHECK ADD CONSTRAINT FK_ServiceCall_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE ops.ServicePart WITH CHECK ADD CONSTRAINT FK_ServicePart_ServiceCall FOREIGN KEY (ServiceCallId) REFERENCES ops.ServiceCall (ServiceCallId);
ALTER TABLE fin.Invoice WITH CHECK ADD CONSTRAINT FK_Invoice_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE fin.InvoiceLine WITH CHECK ADD CONSTRAINT FK_InvoiceLine_Invoice FOREIGN KEY (InvoiceId) REFERENCES fin.Invoice (InvoiceId);
ALTER TABLE fin.Payment WITH CHECK ADD CONSTRAINT FK_Payment_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE fin.ArLedger WITH CHECK ADD CONSTRAINT FK_ArLedger_Account FOREIGN KEY (AccountId) REFERENCES cust.Account (AccountId);
ALTER TABLE doc.DocumentImage WITH CHECK ADD CONSTRAINT FK_DocumentImage_DocumentMeta FOREIGN KEY (DocumentId) REFERENCES doc.DocumentMeta (DocumentId);
GO

INSERT ref.SchemaVersion (VersionNo, AppliedAt, AppliedBy) VALUES ('8.4.2', SYSDATETIME(), ORIGINAL_LOGIN());
GO
PRINT 'BurnRate 8.4.2 schema build finished in ' + DB_NAME() + '.';
GO
