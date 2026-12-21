/*  PlantOps  (PPC-SQLPRD02, SQL Server 2019, compatibility level 150)
    Schema-only extract of the dbo tables shared across applications.
    Scripted 12/10/2026 by Database Services.  Row counts are from the same day.
*/
USE PlantOps;
GO

-- 3 rows.  BPT Bridgeport, STR Stratford, SHL Shelton warehouse
CREATE TABLE dbo.Site (
    SiteID               int            IDENTITY(1,1) NOT NULL,
    SiteCode             char(3)        NOT NULL,
    SiteName             nvarchar(60)   NOT NULL,
    City                 nvarchar(40)   NOT NULL,
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Site_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Site_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Site PRIMARY KEY CLUSTERED (SiteID),
    CONSTRAINT UQ_Site_SiteCode UNIQUE (SiteCode)
);
GO

-- 41 rows
CREATE TABLE dbo.Department (
    DepartmentID         int            IDENTITY(1,1) NOT NULL,
    DepartmentNo         char(3)        NOT NULL,
    DepartmentName       nvarchar(60)   NOT NULL,
    SiteID               int            NOT NULL,
    IsActive             bit            NOT NULL CONSTRAINT DF_Department_IsActive DEFAULT (1),
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Department_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Department_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Department PRIMARY KEY CLUSTERED (DepartmentID),
    CONSTRAINT UQ_Department_DepartmentNo UNIQUE (DepartmentNo),
    CONSTRAINT FK_Department_Site FOREIGN KEY (SiteID) REFERENCES dbo.Site (SiteID)
);
GO

-- 4,207 rows, 1,386 current.  Leavers are kept, badge numbers are not reused
CREATE TABLE dbo.Employee (
    EmployeeID           int            IDENTITY(1,1) NOT NULL,
    BadgeNo              char(5)        NOT NULL,
    FirstName            nvarchar(40)   NOT NULL,
    LastName             nvarchar(40)   NOT NULL,
    DepartmentID         int            NOT NULL,
    HireDate             date           NOT NULL,
    TerminationDate      date           NULL,
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Employee_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Employee_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Employee PRIMARY KEY CLUSTERED (EmployeeID),
    CONSTRAINT UQ_Employee_BadgeNo UNIQUE (BadgeNo),
    CONSTRAINT FK_Employee_Department FOREIGN KEY (DepartmentID) REFERENCES dbo.Department (DepartmentID)
);
GO

-- 2,918 rows.  LocationCode is the barcode on the bin or bench
CREATE TABLE dbo.Location (
    LocationID           int            IDENTITY(1,1) NOT NULL,
    LocationCode         varchar(20)    NOT NULL,
    LocationName         nvarchar(60)   NOT NULL,
    SiteID               int            NOT NULL,
    LocationType         varchar(10)    NOT NULL CONSTRAINT CK_Location_LocationType CHECK (LocationType IN ('CRIB','FLOOR','LAB','STORES')),
    IsActive             bit            NOT NULL CONSTRAINT DF_Location_IsActive DEFAULT (1),
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Location_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Location_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Location PRIMARY KEY CLUSTERED (LocationID),
    CONSTRAINT UQ_Location_LocationCode UNIQUE (LocationCode),
    CONSTRAINT FK_Location_Site FOREIGN KEY (SiteID) REFERENCES dbo.Site (SiteID)
);
GO

-- 3,164 rows
CREATE TABLE dbo.Supplier (
    SupplierID           int            IDENTITY(1,1) NOT NULL,
    VendorNo             varchar(10)    NOT NULL,
    SupplierName         nvarchar(100)  NOT NULL,
    City                 nvarchar(40)   NULL,
    StateCode            char(2)        NULL,
    IsApproved           bit            NOT NULL CONSTRAINT DF_Supplier_IsApproved DEFAULT (0),
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Supplier_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Supplier_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Supplier PRIMARY KEY CLUSTERED (SupplierID),
    CONSTRAINT UQ_Supplier_VendorNo UNIQUE (VendorNo)
);
GO

-- 18,530 rows
CREATE TABLE dbo.Part (
    PartID               int            IDENTITY(1,1) NOT NULL,
    PartNo               varchar(30)    NOT NULL,
    PartRevision         varchar(4)     NOT NULL,
    PartDescription      nvarchar(100)  NOT NULL,
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Part_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Part_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Part PRIMARY KEY CLUSTERED (PartID),
    CONSTRAINT UQ_Part_PartNo_PartRevision UNIQUE (PartNo, PartRevision)
);
GO

-- 96,400 rows.  WorkOrderNo is the job number on the traveler, J + yymm + sequence
CREATE TABLE dbo.WorkOrder (
    WorkOrderID          int            IDENTITY(1,1) NOT NULL,
    WorkOrderNo          varchar(10)    NOT NULL,
    PartID               int            NOT NULL,
    DepartmentID         int            NOT NULL,
    OrderQty             int            NOT NULL CONSTRAINT CK_WorkOrder_OrderQty CHECK (OrderQty > 0),
    ReleaseDate          date           NOT NULL,
    CloseDate            date           NULL,
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_WorkOrder_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_WorkOrder_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_WorkOrder PRIMARY KEY CLUSTERED (WorkOrderID),
    CONSTRAINT UQ_WorkOrder_WorkOrderNo UNIQUE (WorkOrderNo),
    CONSTRAINT FK_WorkOrder_Part FOREIGN KEY (PartID) REFERENCES dbo.Part (PartID),
    CONSTRAINT FK_WorkOrder_Department FOREIGN KEY (DepartmentID) REFERENCES dbo.Department (DepartmentID)
);
GO

CREATE INDEX IX_Department_SiteID ON dbo.Department (SiteID);
CREATE INDEX IX_Employee_DepartmentID ON dbo.Employee (DepartmentID);
CREATE INDEX IX_Location_SiteID ON dbo.Location (SiteID);
CREATE INDEX IX_WorkOrder_PartID ON dbo.WorkOrder (PartID);
CREATE INDEX IX_WorkOrder_DepartmentID ON dbo.WorkOrder (DepartmentID);
GO
