/*  RentalDB  -  scripted from BCR-SQL01, 2026-06-12 09:41
    Objects touched by the counter, the dock and the nightly jobs.
    Grants, extended properties and unrelated tables left out.
    Compatibility level 150, collation SQL_Latin1_General_CP1_CI_AS            */
USE RentalDB;
GO

/* ---------------------------------------------------------------- tables -- */
CREATE TABLE dbo.Site (
    SiteID            tinyint       NOT NULL CONSTRAINT PK_Site PRIMARY KEY CLUSTERED,
    SiteCode          char(3)       NOT NULL,      -- NHW, SCV, SPD
    SiteName          varchar(40)   NOT NULL
);
GO
CREATE TABLE dbo.EquipType (
    TypeID            int           NOT NULL CONSTRAINT PK_EquipType PRIMARY KEY CLUSTERED,
    Descr             varchar(80)   NOT NULL,
    Category          varchar(6)    NOT NULL,
    ListDayRate       decimal(9,2)  NOT NULL,
    ReplacementCost   decimal(12,2) NOT NULL
);
GO
CREATE TABLE dbo.Customer (
    CustomerID        int           NOT NULL CONSTRAINT PK_Customer PRIMARY KEY CLUSTERED,
    CustName          varchar(80)   NOT NULL,
    Terms             varchar(6)    NOT NULL,
    CreditLimit       decimal(12,2) NOT NULL,
    OpenBalance       decimal(12,2) NOT NULL CONSTRAINT DF_Customer_Bal DEFAULT (0),
    CreditHold        bit           NOT NULL CONSTRAINT DF_Customer_Hold DEFAULT (0),
    HoldReason        varchar(20)   NULL,          -- OVER LIMIT, COI EXPIRED, NSF CHECK, LEGAL
    InsuranceExp      date          NULL
);
GO
CREATE TABLE dbo.RentalOrder (
    OrderID           int           NOT NULL CONSTRAINT PK_RentalOrder PRIMARY KEY CLUSTERED,
    CustomerID        int           NOT NULL CONSTRAINT FK_RentalOrder_Customer REFERENCES dbo.Customer(CustomerID),
    SiteID            tinyint       NOT NULL CONSTRAINT FK_RentalOrder_Site REFERENCES dbo.Site(SiteID),
    JobName           varchar(40)   NULL,
    OrderStatus       char(3)       NOT NULL CONSTRAINT CK_RentalOrder_Status CHECK (OrderStatus IN ('RES','OUT','CLS','CAN')),
    PickupAt          datetime2(0)  NOT NULL,
    DueBackAt         datetime2(0)  NOT NULL,
    DaysPerWeek       tinyint       NOT NULL
);
CREATE INDEX IX_RentalOrder_Customer ON dbo.RentalOrder (CustomerID, OrderStatus);
CREATE INDEX IX_RentalOrder_Pickup   ON dbo.RentalOrder (PickupAt) INCLUDE (OrderStatus, CustomerID, SiteID);
GO
CREATE TABLE dbo.Asset (
    AssetID           int           NOT NULL CONSTRAINT PK_Asset PRIMARY KEY CLUSTERED,
    Barcode           varchar(12)   NOT NULL,
    TypeID            int           NOT NULL CONSTRAINT FK_Asset_Type REFERENCES dbo.EquipType(TypeID),
    SiteID            tinyint       NOT NULL CONSTRAINT FK_Asset_Site REFERENCES dbo.Site(SiteID),
    AssetStatus       varchar(4)    NOT NULL CONSTRAINT CK_Asset_Status CHECK (AssetStatus IN ('IN','OUT','QC','REP','LOST')),
    CurrentOrderLineID int          NULL,
    LastMoveAt        datetime2(0)  NULL
);
CREATE UNIQUE INDEX UX_Asset_Barcode ON dbo.Asset (Barcode);
CREATE INDEX IX_Asset_TypeSite ON dbo.Asset (TypeID, SiteID, AssetStatus);
GO
CREATE TABLE dbo.OrderLine (
    OrderLineID       int IDENTITY(1,1) NOT NULL CONSTRAINT PK_OrderLine PRIMARY KEY CLUSTERED,
    OrderID           int           NOT NULL CONSTRAINT FK_OrderLine_Order REFERENCES dbo.RentalOrder(OrderID),
    TypeID            int           NOT NULL CONSTRAINT FK_OrderLine_Type REFERENCES dbo.EquipType(TypeID),
    AssetID           int           NULL     CONSTRAINT FK_OrderLine_Asset REFERENCES dbo.Asset(AssetID),
    DayRate           decimal(9,2)  NOT NULL,
    DiscPct           decimal(5,2)  NOT NULL CONSTRAINT DF_OrderLine_Disc DEFAULT (0),
    LineStatus        varchar(4)    NOT NULL
        CONSTRAINT CK_OrderLine_Status CHECK (LineStatus IN ('RES','OUT','RET','LND','CAN','LATE')),  -- LATE added 2026-05-19, CR-2217
    CheckedOutAt      datetime2(0)  NULL,
    DueBackAt         datetime2(0)  NOT NULL,
    ReturnedAt        datetime2(0)  NULL,
    DaysBilledThisWk  tinyint       NOT NULL CONSTRAINT DF_OrderLine_Days DEFAULT (0)
);
CREATE INDEX IX_OrderLine_Order  ON dbo.OrderLine (OrderID, LineStatus);
CREATE INDEX IX_OrderLine_Open   ON dbo.OrderLine (AssetID, CheckedOutAt)
       INCLUDE (OrderID, TypeID, DueBackAt, DaysBilledThisWk) WHERE LineStatus = 'OUT';
CREATE INDEX IX_OrderLine_TypeDue ON dbo.OrderLine (TypeID, LineStatus, DueBackAt) INCLUDE (OrderID);
GO
CREATE TABLE dbo.OrderLineHist (
    HistID            bigint IDENTITY(1,1) NOT NULL CONSTRAINT PK_OrderLineHist PRIMARY KEY CLUSTERED,
    OrderLineID       int           NOT NULL,
    OldStatus         varchar(4)    NOT NULL,
    OldDaysBilled     tinyint       NOT NULL,
    OldReturnedAt     datetime2(0)  NULL,
    ChangedAt         datetime2(0)  NOT NULL,
    ChangedBy         nvarchar(128) NOT NULL
);
CREATE INDEX IX_OrderLineHist_Line ON dbo.OrderLineHist (OrderLineID, ChangedAt);
GO
CREATE TABLE dbo.Charge (
    ChargeID          bigint IDENTITY(1,1) NOT NULL CONSTRAINT PK_Charge PRIMARY KEY CLUSTERED,
    OrderLineID       int           NULL     CONSTRAINT FK_Charge_Line REFERENCES dbo.OrderLine(OrderLineID),
    OrderID           int           NOT NULL CONSTRAINT FK_Charge_Order REFERENCES dbo.RentalOrder(OrderID),
    CustomerID        int           NOT NULL CONSTRAINT FK_Charge_Customer REFERENCES dbo.Customer(CustomerID),
    ChargeDate        date          NOT NULL,
    ChargeType        char(3)       NOT NULL,      -- DAY, LND, EXP, ADJ, DLV
    Amount            decimal(12,2) NOT NULL,
    CreatedAt         datetime2(0)  NOT NULL CONSTRAINT DF_Charge_At DEFAULT (SYSDATETIME()),
    CreatedBy         varchar(30)   NOT NULL
);
CREATE INDEX IX_Charge_Date ON dbo.Charge (ChargeDate, ChargeType) INCLUDE (CustomerID, Amount);
CREATE INDEX IX_Charge_Line ON dbo.Charge (OrderLineID, ChargeDate);
GO
CREATE TABLE dbo.ScanStaging (
    ScanID            int IDENTITY(1,1) NOT NULL CONSTRAINT PK_ScanStaging PRIMARY KEY CLUSTERED,
    Barcode           varchar(12)   NOT NULL,
    SiteID            tinyint       NOT NULL,
    DockDoor          varchar(6)    NOT NULL,
    ScannedAt         datetime2(0)  NOT NULL,
    ConditionCode     char(2)       NOT NULL,      -- OK, DM
    HandheldID        varchar(6)    NOT NULL,
    ProcessedFlag     char(1)       NOT NULL CONSTRAINT DF_Scan_Flag DEFAULT ('N')
);
CREATE INDEX IX_Scan_Flag ON dbo.ScanStaging (ProcessedFlag, Barcode);
GO
CREATE TABLE dbo.AvailabilityCalendar (
    TypeID            int           NOT NULL,
    SiteID            tinyint       NOT NULL,
    CalDate           date          NOT NULL,
    QtyOwned          smallint      NOT NULL,
    QtyOut            smallint      NOT NULL,
    QtyReserved       smallint      NOT NULL,
    QtyAvail          smallint      NOT NULL,
    RefreshedAt       datetime2(0)  NOT NULL,
    CONSTRAINT PK_AvailabilityCalendar PRIMARY KEY CLUSTERED (TypeID, SiteID, CalDate)
);
CREATE INDEX IX_Avail_Date ON dbo.AvailabilityCalendar (CalDate, SiteID) INCLUDE (QtyAvail);
CREATE INDEX IX_Avail_Short ON dbo.AvailabilityCalendar (SiteID, CalDate, QtyAvail);
GO
/* new for Nightly Close, created 2026-05-19 with CR-2217, empty */
CREATE TABLE dbo.ScanReject (
    RejectID          int IDENTITY(1,1) NOT NULL CONSTRAINT PK_ScanReject PRIMARY KEY CLUSTERED,
    ScanID            int           NOT NULL,
    Reason            varchar(20)   NOT NULL,
    LoggedAt          datetime2(0)  NOT NULL CONSTRAINT DF_Reject_At DEFAULT (SYSDATETIME())
);
CREATE TABLE dbo.MailQueue (
    MailID            int IDENTITY(1,1) NOT NULL CONSTRAINT PK_MailQueue PRIMARY KEY CLUSTERED,
    OrderLineID       int           NOT NULL,
    Template          varchar(20)   NOT NULL,
    QueuedAt          datetime2(0)  NOT NULL CONSTRAINT DF_Mail_At DEFAULT (SYSDATETIME()),
    SentAt            datetime2(0)  NULL           -- mailer service polls every 60 seconds
);
CREATE TABLE dbo.BatchLog (
    LogID             int IDENTITY(1,1) NOT NULL CONSTRAINT PK_BatchLog PRIMARY KEY CLUSTERED,
    JobName           varchar(30)   NOT NULL,
    PageCode          varchar(6)    NULL,
    StartedAt         datetime2(0)  NULL,
    EndedAt           datetime2(0)  NULL,
    ErrNumber         int           NULL,
    Msg               nvarchar(2000) NULL
);
GO

/* -------------------------------------------------------------- triggers -- */
CREATE TRIGGER dbo.trg_OrderLine_AU ON dbo.OrderLine AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.OrderLineHist (OrderLineID, OldStatus, OldDaysBilled, OldReturnedAt, ChangedAt, ChangedBy)
    SELECT d.OrderLineID, d.LineStatus, d.DaysBilledThisWk, d.ReturnedAt, SYSDATETIME(), SUSER_SNAME()
    FROM deleted d;
END
GO
CREATE TRIGGER dbo.trg_Charge_AI ON dbo.Charge AFTER INSERT
AS
BEGIN
    -- 2014-09-03 rl
    SET NOCOUNT ON;
    DECLARE @CustomerID int, @Amount decimal(12,2);
    SELECT @CustomerID = CustomerID, @Amount = Amount FROM inserted;

    UPDATE dbo.Customer
       SET OpenBalance = OpenBalance + @Amount
     WHERE CustomerID = @CustomerID;
END
GO

/* ------------------------------------------------------ dock and counter -- */
CREATE PROCEDURE dbo.usp_DockScan
    @Barcode varchar(12), @SiteID tinyint, @DockDoor varchar(6), @ConditionCode char(2), @HandheldID varchar(6)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.ScanStaging (Barcode, SiteID, DockDoor, ScannedAt, ConditionCode, HandheldID)
    VALUES (@Barcode, @SiteID, @DockDoor, SYSDATETIME(), @ConditionCode, @HandheldID);
END
GO
CREATE PROCEDURE dbo.usp_CheckoutLine
    @OrderID int, @Barcode varchar(12), @DayRate decimal(9,2), @DiscPct decimal(5,2), @NewLineID int OUTPUT
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    DECLARE @AssetID int, @TypeID int, @Status varchar(4), @Due datetime2(0);

    SELECT @Due = DueBackAt FROM dbo.RentalOrder WHERE OrderID = @OrderID;

    BEGIN TRAN;
        SELECT @AssetID = AssetID, @TypeID = TypeID, @Status = AssetStatus
        FROM dbo.Asset WHERE Barcode = @Barcode;

        -- OUT is allowed if the dock has already scanned it back in.
        -- The earlier line stays OUT until the close posts the scan.
        IF @Status NOT IN ('IN')
           AND NOT (@Status = 'OUT' AND EXISTS (SELECT 1 FROM dbo.ScanStaging
                                                WHERE Barcode = @Barcode AND ProcessedFlag = 'N'))
        BEGIN
            ROLLBACK; RAISERROR('Item is not available to check out.', 16, 1); RETURN 1;
        END

        INSERT dbo.OrderLine (OrderID, TypeID, AssetID, DayRate, DiscPct, LineStatus, CheckedOutAt, DueBackAt)
        VALUES (@OrderID, @TypeID, @AssetID, @DayRate, @DiscPct, 'OUT', SYSDATETIME(), @Due);
        SET @NewLineID = SCOPE_IDENTITY();

        UPDATE dbo.RentalOrder SET OrderStatus = 'OUT' WHERE OrderID = @OrderID AND OrderStatus = 'RES';

        UPDATE dbo.Asset
           SET AssetStatus = 'OUT', CurrentOrderLineID = @NewLineID, LastMoveAt = SYSDATETIME()
         WHERE AssetID = @AssetID;
    COMMIT;
END
GO
CREATE PROCEDURE dbo.usp_AddCounterCharge            -- expendables, delivery, adjustments: one call per charge
    @OrderID int, @OrderLineID int = NULL, @ChargeType char(3), @Amount decimal(12,2), @User varchar(30)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.Charge (OrderLineID, OrderID, CustomerID, ChargeDate, ChargeType, Amount, CreatedBy)
    SELECT @OrderLineID, o.OrderID, o.CustomerID, CAST(GETDATE() AS date), @ChargeType, @Amount, @User
    FROM dbo.RentalOrder o WHERE o.OrderID = @OrderID;
END
GO
CREATE PROCEDURE dbo.usp_CounterOpenItems            -- "what does this customer still have"
    @CustomerID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT o.OrderID, o.JobName, l.OrderLineID, a.Barcode, t.Descr, l.CheckedOutAt, l.DueBackAt
    FROM dbo.OrderLine l
    JOIN dbo.RentalOrder o ON o.OrderID = l.OrderID
    JOIN dbo.Asset a       ON a.AssetID = l.AssetID
    JOIN dbo.EquipType t   ON t.TypeID  = l.TypeID
    WHERE o.CustomerID = @CustomerID AND l.LineStatus = 'OUT'
    ORDER BY l.DueBackAt;
END
GO

/* ------------------------------------------------------------ job procs -- */
CREATE PROCEDURE dbo.usp_WeekReset                   -- job WK_RESET
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE dbo.OrderLine SET DaysBilledThisWk = 0
    WHERE LineStatus = 'OUT' AND DaysBilledThisWk > 0;
END
GO
CREATE PROCEDURE dbo.usp_WebAvailFeed                -- job WEB_AVAIL_FEED
AS
BEGIN
    SET NOCOUNT ON;
    SELECT TypeID, SiteID, CalDate, QtyAvail
    FROM dbo.AvailabilityCalendar
    WHERE CalDate BETWEEN CAST(GETDATE() AS date) AND DATEADD(day, 179, CAST(GETDATE() AS date))
    ORDER BY TypeID, SiteID, CalDate;
END
GO
CREATE PROCEDURE dbo.usp_ARExport                    -- job AR_EXPORT
AS
BEGIN
    SET NOCOUNT ON;
    SELECT c.ChargeID, c.CustomerID, c.OrderID, c.ChargeType, c.ChargeDate, c.Amount
    FROM dbo.Charge c
    WHERE c.ChargeDate = DATEADD(day, -1, CAST(GETDATE() AS date))
    ORDER BY c.CustomerID, c.ChargeID;
END
GO
CREATE PROCEDURE dbo.usp_PickTickets                 -- job PICK_TICKETS
AS
BEGIN
    SET NOCOUNT ON;
    SELECT o.SiteID, o.OrderID, c.CustName, o.JobName, o.PickupAt, t.Descr, COUNT(*) AS Qty
    FROM dbo.RentalOrder o
    JOIN dbo.Customer  c ON c.CustomerID = o.CustomerID
    JOIN dbo.OrderLine l ON l.OrderID = o.OrderID AND l.LineStatus = 'RES'
    JOIN dbo.EquipType t ON t.TypeID = l.TypeID
    WHERE o.OrderStatus = 'RES'
      AND o.PickupAt >= CAST(GETDATE() AS date)
      AND o.PickupAt <  DATEADD(day, 1, CAST(GETDATE() AS date))
      AND c.CreditHold = 0
    GROUP BY o.SiteID, o.OrderID, c.CustName, o.JobName, o.PickupAt, t.Descr
    ORDER BY o.SiteID, o.PickupAt, o.OrderID;
END
GO
CREATE PROCEDURE dbo.usp_AvailFullRebuild            -- job AVAIL_FULL_SUNDAY
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    DECLARE @today date = CAST(GETDATE() AS date), @from int, @max int;
    SELECT @from = MIN(TypeID), @max = MAX(TypeID) FROM dbo.EquipType;

    WHILE @from <= @max                              -- 37 types x 3 sites x 180 days, about 20,000 rows a pass
    BEGIN
        BEGIN TRAN;
        DELETE dbo.AvailabilityCalendar WHERE TypeID BETWEEN @from AND @from + 36;

        INSERT dbo.AvailabilityCalendar (TypeID, SiteID, CalDate, QtyOwned, QtyOut, QtyReserved, QtyAvail, RefreshedAt)
        SELECT t.TypeID, s.SiteID, d.CalDate, ow.n, ou.n, rs.n, ow.n - ou.n - rs.n, SYSDATETIME()
        FROM dbo.EquipType t
        CROSS JOIN dbo.Site s
        CROSS JOIN (SELECT TOP (180) DATEADD(day, ROW_NUMBER() OVER (ORDER BY object_id) - 1, @today) AS CalDate
                    FROM sys.all_objects) d
        CROSS APPLY (SELECT COUNT(*) n FROM dbo.Asset a
                     WHERE a.TypeID = t.TypeID AND a.SiteID = s.SiteID AND a.AssetStatus <> 'LOST') ow
        CROSS APPLY (SELECT COUNT(*) n FROM dbo.OrderLine l JOIN dbo.RentalOrder o ON o.OrderID = l.OrderID
                     WHERE l.TypeID = t.TypeID AND o.SiteID = s.SiteID AND l.LineStatus = 'OUT'
                       AND (l.DueBackAt >= d.CalDate OR l.DueBackAt < @today)) ou
        CROSS APPLY (SELECT COUNT(*) n FROM dbo.OrderLine l JOIN dbo.RentalOrder o ON o.OrderID = l.OrderID
                     WHERE l.TypeID = t.TypeID AND o.SiteID = s.SiteID AND l.LineStatus = 'RES'
                       AND d.CalDate BETWEEN CAST(o.PickupAt AS date) AND CAST(o.DueBackAt AS date)) rs
        WHERE t.TypeID BETWEEN @from AND @from + 36;
        COMMIT;
        SET @from += 37;
    END
END
GO
