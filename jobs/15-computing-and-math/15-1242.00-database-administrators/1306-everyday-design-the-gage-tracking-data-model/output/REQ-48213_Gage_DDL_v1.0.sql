/*  REQ-48213  Gage tracking data model, version 1.0
    Creates schema gage in PlantOps: 14 tables, constraints, indexes and code values.
    SQL Server 2019, compatibility level 150.  Prepared per DBA-STD-04 Rev 5.

    Run once, top to bottom, on a database that already has the shared dbo tables.
    Run it with sqlcmd -b so that it stops at the first error.
    Foreign keys use the default NO ACTION on delete and update.
    Change the USE line if the copy you run it on has another name.

    QUOTED_IDENTIFIER must be ON for this script and for anything that writes to
    gage.GageInterval or gage.CribCheckout, because both have filtered unique indexes.
    sqlcmd has it OFF unless started with -I, so it is set here.
*/
USE PlantOps;
GO
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
SET NOCOUNT ON;
GO

CREATE SCHEMA gage;
GO

/* ---------- 1. Tables ---------- */

-- Manufacturer: one gage maker
CREATE TABLE gage.Manufacturer (
    ManufacturerID                int IDENTITY(1,1)  NOT NULL,
    ManufacturerCode              varchar(10)        NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_Manufacturer_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_Manufacturer_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_Manufacturer_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_Manufacturer PRIMARY KEY CLUSTERED (ManufacturerID),
    CONSTRAINT UQ_Manufacturer_ManufacturerCode UNIQUE (ManufacturerCode),
    CONSTRAINT UQ_Manufacturer_Description UNIQUE (Description)
);
GO

-- UnitOfMeasure: one unit
CREATE TABLE gage.UnitOfMeasure (
    UnitOfMeasureID               int IDENTITY(1,1)  NOT NULL,
    UnitOfMeasureCode             varchar(10)        NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_UnitOfMeasure_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_UnitOfMeasure_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_UnitOfMeasure_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_UnitOfMeasure PRIMARY KEY CLUSTERED (UnitOfMeasureID),
    CONSTRAINT UQ_UnitOfMeasure_UnitOfMeasureCode UNIQUE (UnitOfMeasureCode)
);
GO

-- GageStatus: one status
CREATE TABLE gage.GageStatus (
    GageStatusID                  int IDENTITY(1,1)  NOT NULL,
    GageStatusCode                varchar(5)         NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    IsIssuable                    bit                NOT NULL CONSTRAINT DF_GageStatus_IsIssuable DEFAULT (0),
    IsActive                      bit                NOT NULL CONSTRAINT DF_GageStatus_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_GageStatus_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_GageStatus_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_GageStatus PRIMARY KEY CLUSTERED (GageStatusID),
    CONSTRAINT UQ_GageStatus_GageStatusCode UNIQUE (GageStatusCode)
);
GO

-- CalibrationProcedure: one procedure
CREATE TABLE gage.CalibrationProcedure (
    CalibrationProcedureID        int IDENTITY(1,1)  NOT NULL,
    ProcedureNo                   varchar(10)        NOT NULL,
    Description                   nvarchar(100)      NOT NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_CalibrationProcedure_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_CalibrationProcedure_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_CalibrationProcedure_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_CalibrationProcedure PRIMARY KEY CLUSTERED (CalibrationProcedureID),
    CONSTRAINT UQ_CalibrationProcedure_ProcedureNo UNIQUE (ProcedureNo)
);
GO

-- OutsideLaboratory: one outside calibration lab
CREATE TABLE gage.OutsideLaboratory (
    OutsideLaboratoryID           int IDENTITY(1,1)  NOT NULL,
    SupplierID                    int                NOT NULL,
    LaboratoryCode                varchar(5)         NOT NULL,
    AccreditationCertificateNo    varchar(20)        NOT NULL,
    AccreditationExpirationDate   date               NOT NULL,
    ServiceDescription            nvarchar(100)      NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_OutsideLaboratory_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_OutsideLaboratory_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_OutsideLaboratory_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_OutsideLaboratory PRIMARY KEY CLUSTERED (OutsideLaboratoryID),
    CONSTRAINT UQ_OutsideLaboratory_SupplierID UNIQUE (SupplierID),
    CONSTRAINT UQ_OutsideLaboratory_LaboratoryCode UNIQUE (LaboratoryCode),
    CONSTRAINT FK_OutsideLaboratory_Supplier FOREIGN KEY (SupplierID) REFERENCES dbo.Supplier (SupplierID)
);
GO

-- GageType: one gage type
CREATE TABLE gage.GageType (
    GageTypeID                    int IDENTITY(1,1)  NOT NULL,
    GageTypeCode                  varchar(5)         NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    DefaultIntervalBasisCode      varchar(3)         NOT NULL,
    DefaultIntervalMonths         int                NULL,
    CalibrationProcedureID        int                NULL,
    UsualOutsideLaboratoryID      int                NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_GageType_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_GageType_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_GageType_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_GageType PRIMARY KEY CLUSTERED (GageTypeID),
    CONSTRAINT UQ_GageType_GageTypeCode UNIQUE (GageTypeCode),
    CONSTRAINT FK_GageType_CalibrationProcedure FOREIGN KEY (CalibrationProcedureID) REFERENCES gage.CalibrationProcedure (CalibrationProcedureID),
    CONSTRAINT FK_GageType_OutsideLaboratory_Usual FOREIGN KEY (UsualOutsideLaboratoryID) REFERENCES gage.OutsideLaboratory (OutsideLaboratoryID),
    CONSTRAINT CK_GageType_DefaultInterval CHECK ((DefaultIntervalBasisCode = 'MON' AND DefaultIntervalMonths IS NOT NULL AND DefaultIntervalMonths > 0)
          OR (DefaultIntervalBasisCode IN ('CBU', 'REF') AND DefaultIntervalMonths IS NULL)),
    CONSTRAINT CK_GageType_DefaultIntervalBasisCode CHECK (DefaultIntervalBasisCode IN ('MON', 'CBU', 'REF'))
);
GO

-- Gage: one gage ID
CREATE TABLE gage.Gage (
    GageID                        int IDENTITY(1,1)  NOT NULL,
    GageNo                        varchar(10)        NOT NULL,
    GageTypeID                    int                NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    ManufacturerID                int                NOT NULL,
    ModelNo                       varchar(30)        NULL,
    SerialNo                      varchar(30)        NULL,
    RangeMin                      decimal(12,6)      NULL,
    RangeMax                      decimal(12,6)      NULL,
    SizeText                      nvarchar(30)       NULL,
    Resolution                    decimal(12,6)      NULL,
    LabelToleranceText            nvarchar(30)       NULL,
    UnitOfMeasureID               int                NOT NULL,
    OwningDepartmentID            int                NOT NULL,
    HomeLocationID                int                NOT NULL,
    UsualOutsideLaboratoryID      int                NULL,
    GageStatusCode                varchar(5)         NOT NULL,
    StatusDate                    date               NOT NULL,
    RestrictionText               nvarchar(100)      NULL,
    AcquisitionDate               date               NULL,
    Remarks                       nvarchar(255)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_Gage_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_Gage_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_Gage PRIMARY KEY CLUSTERED (GageID),
    CONSTRAINT UQ_Gage_GageNo UNIQUE (GageNo),
    CONSTRAINT FK_Gage_GageType FOREIGN KEY (GageTypeID) REFERENCES gage.GageType (GageTypeID),
    CONSTRAINT FK_Gage_Manufacturer FOREIGN KEY (ManufacturerID) REFERENCES gage.Manufacturer (ManufacturerID),
    CONSTRAINT FK_Gage_UnitOfMeasure FOREIGN KEY (UnitOfMeasureID) REFERENCES gage.UnitOfMeasure (UnitOfMeasureID),
    CONSTRAINT FK_Gage_Department_Owning FOREIGN KEY (OwningDepartmentID) REFERENCES dbo.Department (DepartmentID),
    CONSTRAINT FK_Gage_Location_Home FOREIGN KEY (HomeLocationID) REFERENCES dbo.Location (LocationID),
    CONSTRAINT FK_Gage_OutsideLaboratory_Usual FOREIGN KEY (UsualOutsideLaboratoryID) REFERENCES gage.OutsideLaboratory (OutsideLaboratoryID),
    CONSTRAINT FK_Gage_GageStatus FOREIGN KEY (GageStatusCode) REFERENCES gage.GageStatus (GageStatusCode),
    CONSTRAINT CK_Gage_Range CHECK ((RangeMin IS NULL AND RangeMax IS NULL)
          OR (RangeMin IS NOT NULL AND RangeMax IS NOT NULL AND RangeMin <= RangeMax)),
    CONSTRAINT CK_Gage_RangeOrSize CHECK (RangeMin IS NOT NULL OR SizeText IS NOT NULL),
    CONSTRAINT CK_Gage_Restriction CHECK (GageStatusCode <> 'LTD' OR (RestrictionText IS NOT NULL AND LEN(RestrictionText) > 0)),
    CONSTRAINT CK_Gage_Resolution CHECK (Resolution > 0)
);
GO

-- GageInterval: one gage for one period on one interval
CREATE TABLE gage.GageInterval (
    GageIntervalID                int IDENTITY(1,1)  NOT NULL,
    GageID                        int                NOT NULL,
    IntervalBasisCode             varchar(3)         NOT NULL,
    IntervalMonths                int                NULL,
    EffectiveFromDate             date               NOT NULL,
    EffectiveToDate               date               NULL,
    ApprovedByEmployeeID          int                NULL,
    ChangeReason                  nvarchar(255)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_GageInterval_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_GageInterval_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_GageInterval PRIMARY KEY CLUSTERED (GageIntervalID),
    CONSTRAINT UQ_GageInterval_GageID_EffectiveFromDate UNIQUE (GageID, EffectiveFromDate),
    CONSTRAINT FK_GageInterval_Gage FOREIGN KEY (GageID) REFERENCES gage.Gage (GageID),
    CONSTRAINT FK_GageInterval_Employee_ApprovedBy FOREIGN KEY (ApprovedByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT CK_GageInterval_IntervalBasisCode CHECK (IntervalBasisCode IN ('MON', 'CBU', 'REF')),
    CONSTRAINT CK_GageInterval_Interval CHECK ((IntervalBasisCode = 'MON' AND IntervalMonths IS NOT NULL AND IntervalMonths > 0)
          OR (IntervalBasisCode IN ('CBU', 'REF') AND IntervalMonths IS NULL)),
    CONSTRAINT CK_GageInterval_EffectiveDates CHECK (EffectiveToDate >= EffectiveFromDate),
    CONSTRAINT CK_GageInterval_Approval CHECK ((ApprovedByEmployeeID IS NULL AND ChangeReason IS NULL)
          OR (ApprovedByEmployeeID IS NOT NULL AND ChangeReason IS NOT NULL))
);
GO

-- Calibration: one calibration of one gage
CREATE TABLE gage.Calibration (
    CalibrationID                 int IDENTITY(1,1)  NOT NULL,
    CalRecordNo                   varchar(10)        NOT NULL,
    GageID                        int                NOT NULL,
    CalibrationDate               date               NOT NULL,
    CalibratedByEmployeeID        int                NULL,
    OutsideLaboratoryID           int                NULL,
    AsFoundResult                 varchar(3)         NOT NULL,
    AsLeftResult                  varchar(3)         NOT NULL,
    CalibrationProcedureID        int                NULL,
    ProcedureRevision             varchar(4)         NULL,
    ReadingUnitOfMeasureID        int                NULL,
    TemperatureFahrenheit         decimal(12,6)      NULL,
    RHPercent                     decimal(12,6)      NULL,
    ReviewedByEmployeeID          int                NULL,
    ReviewDate                    date               NULL,
    LaboratoryCertificateNo       varchar(30)        NULL,
    PONo                          varchar(20)        NULL,
    CostAmount                    decimal(12,2)      NULL,
    Remarks                       nvarchar(255)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_Calibration_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_Calibration_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_Calibration PRIMARY KEY CLUSTERED (CalibrationID),
    CONSTRAINT UQ_Calibration_CalRecordNo UNIQUE (CalRecordNo),
    CONSTRAINT FK_Calibration_Gage FOREIGN KEY (GageID) REFERENCES gage.Gage (GageID),
    CONSTRAINT FK_Calibration_Employee_CalibratedBy FOREIGN KEY (CalibratedByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT FK_Calibration_OutsideLaboratory FOREIGN KEY (OutsideLaboratoryID) REFERENCES gage.OutsideLaboratory (OutsideLaboratoryID),
    CONSTRAINT FK_Calibration_CalibrationProcedure FOREIGN KEY (CalibrationProcedureID) REFERENCES gage.CalibrationProcedure (CalibrationProcedureID),
    CONSTRAINT FK_Calibration_UnitOfMeasure_Reading FOREIGN KEY (ReadingUnitOfMeasureID) REFERENCES gage.UnitOfMeasure (UnitOfMeasureID),
    CONSTRAINT FK_Calibration_Employee_ReviewedBy FOREIGN KEY (ReviewedByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT CK_Calibration_AsFoundResult CHECK (AsFoundResult IN ('IN', 'OUT')),
    CONSTRAINT CK_Calibration_AsLeftResult CHECK (AsLeftResult IN ('IN', 'OUT')),
    CONSTRAINT CK_Calibration_InHouseOrOutside CHECK ((CalibratedByEmployeeID IS NOT NULL AND OutsideLaboratoryID IS NULL
              AND LaboratoryCertificateNo IS NULL AND PONo IS NULL AND CostAmount IS NULL)
          OR (CalibratedByEmployeeID IS NULL AND OutsideLaboratoryID IS NOT NULL
              AND LaboratoryCertificateNo IS NOT NULL AND PONo IS NOT NULL AND CostAmount IS NOT NULL
              AND CalibrationProcedureID IS NULL AND ProcedureRevision IS NULL AND ReadingUnitOfMeasureID IS NULL
              AND TemperatureFahrenheit IS NULL AND RHPercent IS NULL
              AND ReviewedByEmployeeID IS NULL AND ReviewDate IS NULL)),
    CONSTRAINT CK_Calibration_Procedure CHECK ((CalibrationProcedureID IS NULL AND ProcedureRevision IS NULL)
          OR (CalibrationProcedureID IS NOT NULL AND ProcedureRevision IS NOT NULL)),
    CONSTRAINT CK_Calibration_Review CHECK ((ReviewedByEmployeeID IS NULL AND ReviewDate IS NULL)
          OR (ReviewedByEmployeeID IS NOT NULL AND ReviewDate IS NOT NULL AND ReviewDate >= CalibrationDate)),
    CONSTRAINT CK_Calibration_CostAmount CHECK (CostAmount >= 0)
);
GO

-- CalibrationStandard: one standard used on one calibration
CREATE TABLE gage.CalibrationStandard (
    CalibrationID                 int                NOT NULL,
    StandardGageID                int                NOT NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_CalibrationStandard_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_CalibrationStandard_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_CalibrationStandard PRIMARY KEY CLUSTERED (CalibrationID, StandardGageID),
    CONSTRAINT FK_CalibrationStandard_Calibration FOREIGN KEY (CalibrationID) REFERENCES gage.Calibration (CalibrationID),
    CONSTRAINT FK_CalibrationStandard_Gage_Standard FOREIGN KEY (StandardGageID) REFERENCES gage.Gage (GageID)
);
GO

-- CalibrationTestPoint: one test point on one in-house calibration
CREATE TABLE gage.CalibrationTestPoint (
    CalibrationTestPointID        int IDENTITY(1,1)  NOT NULL,
    CalibrationID                 int                NOT NULL,
    TestPointNo                   int                NOT NULL,
    Characteristic                nvarchar(60)       NOT NULL,
    NominalValue                  decimal(12,6)      NOT NULL,
    ToleranceMinus                decimal(12,6)      NOT NULL,
    TolerancePlus                 decimal(12,6)      NOT NULL,
    AsFoundReading                decimal(12,6)      NOT NULL,
    AsLeftReading                 decimal(12,6)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_CalibrationTestPoint_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_CalibrationTestPoint_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_CalibrationTestPoint PRIMARY KEY CLUSTERED (CalibrationTestPointID),
    CONSTRAINT UQ_CalibrationTestPoint_CalibrationID_TestPointNo UNIQUE (CalibrationID, TestPointNo),
    CONSTRAINT FK_CalibrationTestPoint_Calibration FOREIGN KEY (CalibrationID) REFERENCES gage.Calibration (CalibrationID),
    CONSTRAINT CK_CalibrationTestPoint_TestPointNo CHECK (TestPointNo > 0),
    CONSTRAINT CK_CalibrationTestPoint_Tolerance CHECK (ToleranceMinus >= 0 AND TolerancePlus >= 0)
);
GO

-- OutOfToleranceNotice: one OOT notice, for one calibration
CREATE TABLE gage.OutOfToleranceNotice (
    OutOfToleranceNoticeID        int IDENTITY(1,1)  NOT NULL,
    NoticeNo                      varchar(15)        NOT NULL,
    CalibrationID                 int                NOT NULL,
    OpenedDate                    date               NOT NULL,
    FoundDescription              nvarchar(100)      NOT NULL,
    QualityEngineerEmployeeID     int                NOT NULL,
    ClosedDate                    date               NULL,
    Remarks                       nvarchar(255)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_OutOfToleranceNotice_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_OutOfToleranceNotice_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_OutOfToleranceNotice PRIMARY KEY CLUSTERED (OutOfToleranceNoticeID),
    CONSTRAINT UQ_OutOfToleranceNotice_NoticeNo UNIQUE (NoticeNo),
    CONSTRAINT UQ_OutOfToleranceNotice_CalibrationID UNIQUE (CalibrationID),
    CONSTRAINT FK_OutOfToleranceNotice_Calibration FOREIGN KEY (CalibrationID) REFERENCES gage.Calibration (CalibrationID),
    CONSTRAINT FK_OutOfToleranceNotice_Employee_QualityEngineer FOREIGN KEY (QualityEngineerEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT CK_OutOfToleranceNotice_ClosedDate CHECK (ClosedDate >= OpenedDate)
);
GO

-- OutOfToleranceJob: one job on one OOT notice
CREATE TABLE gage.OutOfToleranceJob (
    OutOfToleranceJobID           int IDENTITY(1,1)  NOT NULL,
    OutOfToleranceNoticeID        int                NOT NULL,
    WorkOrderID                   int                NOT NULL,
    DispositionCode               varchar(2)         NULL,
    DispositionDate               date               NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_OutOfToleranceJob_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_OutOfToleranceJob_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_OutOfToleranceJob PRIMARY KEY CLUSTERED (OutOfToleranceJobID),
    CONSTRAINT UQ_OutOfToleranceJob_OutOfToleranceNoticeID_WorkOrderID UNIQUE (OutOfToleranceNoticeID, WorkOrderID),
    CONSTRAINT FK_OutOfToleranceJob_OutOfToleranceNotice FOREIGN KEY (OutOfToleranceNoticeID) REFERENCES gage.OutOfToleranceNotice (OutOfToleranceNoticeID),
    CONSTRAINT FK_OutOfToleranceJob_WorkOrder FOREIGN KEY (WorkOrderID) REFERENCES dbo.WorkOrder (WorkOrderID),
    CONSTRAINT CK_OutOfToleranceJob_DispositionCode CHECK (DispositionCode IN ('NI', 'RI', 'RJ', 'CN')),
    CONSTRAINT CK_OutOfToleranceJob_DispositionDate CHECK (DispositionDate IS NULL OR DispositionCode IS NOT NULL)
);
GO

-- CribCheckout: one checkout of one gage, with its return
CREATE TABLE gage.CribCheckout (
    CribCheckoutID                int IDENTITY(1,1)  NOT NULL,
    GageID                        int                NOT NULL,
    CheckoutDateTime              datetime2(0)       NOT NULL,
    CheckedOutByEmployeeID        int                NOT NULL,
    WorkOrderID                   int                NULL,
    ReturnDateTime                datetime2(0)       NULL,
    ReturnedByEmployeeID          int                NULL,
    ReturnConditionCode           varchar(3)         NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_CribCheckout_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_CribCheckout_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_CribCheckout PRIMARY KEY CLUSTERED (CribCheckoutID),
    CONSTRAINT UQ_CribCheckout_GageID_CheckoutDateTime UNIQUE (GageID, CheckoutDateTime),
    CONSTRAINT FK_CribCheckout_Gage FOREIGN KEY (GageID) REFERENCES gage.Gage (GageID),
    CONSTRAINT FK_CribCheckout_Employee_CheckedOutBy FOREIGN KEY (CheckedOutByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT FK_CribCheckout_WorkOrder FOREIGN KEY (WorkOrderID) REFERENCES dbo.WorkOrder (WorkOrderID),
    CONSTRAINT FK_CribCheckout_Employee_ReturnedBy FOREIGN KEY (ReturnedByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT CK_CribCheckout_ReturnConditionCode CHECK (ReturnConditionCode IN ('OK', 'DRP', 'DMG')),
    CONSTRAINT CK_CribCheckout_Return CHECK ((ReturnDateTime IS NULL AND ReturnedByEmployeeID IS NULL AND ReturnConditionCode IS NULL)
          OR (ReturnDateTime IS NOT NULL AND ReturnedByEmployeeID IS NOT NULL AND ReturnConditionCode IS NOT NULL AND ReturnDateTime >= CheckoutDateTime))
);
GO

/* ---------- 2. Indexes ----------
   Every foreign key is the first column of an index here or of a key above. */

CREATE INDEX IX_GageType_CalibrationProcedureID ON gage.GageType (CalibrationProcedureID);
CREATE INDEX IX_GageType_UsualOutsideLaboratoryID ON gage.GageType (UsualOutsideLaboratoryID);
CREATE INDEX IX_Gage_GageTypeID_RangeMin_RangeMax ON gage.Gage (GageTypeID, RangeMin, RangeMax);
CREATE INDEX IX_Gage_ManufacturerID ON gage.Gage (ManufacturerID);
CREATE INDEX IX_Gage_UnitOfMeasureID ON gage.Gage (UnitOfMeasureID);
CREATE INDEX IX_Gage_OwningDepartmentID ON gage.Gage (OwningDepartmentID);
CREATE INDEX IX_Gage_HomeLocationID ON gage.Gage (HomeLocationID);
CREATE INDEX IX_Gage_UsualOutsideLaboratoryID ON gage.Gage (UsualOutsideLaboratoryID);
CREATE INDEX IX_Gage_GageStatusCode ON gage.Gage (GageStatusCode);
CREATE INDEX IX_GageInterval_ApprovedByEmployeeID ON gage.GageInterval (ApprovedByEmployeeID);
-- One current row per gage
CREATE UNIQUE INDEX UX_GageInterval_OneCurrent ON gage.GageInterval (GageID) WHERE EffectiveToDate IS NULL;
CREATE INDEX IX_Calibration_GageID_CalibrationDate ON gage.Calibration (GageID, CalibrationDate);
CREATE INDEX IX_Calibration_CalibratedByEmployeeID ON gage.Calibration (CalibratedByEmployeeID);
CREATE INDEX IX_Calibration_OutsideLaboratoryID_CalibrationDate ON gage.Calibration (OutsideLaboratoryID, CalibrationDate);
CREATE INDEX IX_Calibration_CalibrationProcedureID ON gage.Calibration (CalibrationProcedureID);
CREATE INDEX IX_Calibration_ReadingUnitOfMeasureID ON gage.Calibration (ReadingUnitOfMeasureID);
CREATE INDEX IX_Calibration_ReviewedByEmployeeID ON gage.Calibration (ReviewedByEmployeeID);
CREATE INDEX IX_CalibrationStandard_StandardGageID ON gage.CalibrationStandard (StandardGageID);
CREATE INDEX IX_OutOfToleranceNotice_QualityEngineerEmployeeID ON gage.OutOfToleranceNotice (QualityEngineerEmployeeID);
CREATE INDEX IX_OutOfToleranceJob_WorkOrderID ON gage.OutOfToleranceJob (WorkOrderID);
CREATE INDEX IX_CribCheckout_CheckedOutByEmployeeID ON gage.CribCheckout (CheckedOutByEmployeeID);
CREATE INDEX IX_CribCheckout_WorkOrderID ON gage.CribCheckout (WorkOrderID);
CREATE INDEX IX_CribCheckout_ReturnedByEmployeeID ON gage.CribCheckout (ReturnedByEmployeeID);
-- A gage can only be out to one person at a time
CREATE UNIQUE INDEX UX_CribCheckout_OneOpen ON gage.CribCheckout (GageID) WHERE ReturnDateTime IS NULL;
GO

/* ---------- 3. Code values ---------- */

INSERT INTO gage.Manufacturer (ManufacturerCode, Description) VALUES
    ('MITUTOYO', N'Mitutoyo'),
    ('STARRETT', N'Starrett'),
    ('VERMONT', N'Vermont Gage'),
    ('MEYER', N'Meyer Gage'),
    ('CDI', N'CDI'),
    ('ASHCROFT', N'Ashcroft'),
    ('INTERAPID', N'Interapid'),
    ('FOWLER', N'Fowler'),
    ('BROWNSHARP', N'Brown & Sharpe'),
    ('SNAPON', N'Snap-on'),
    ('PRATTWHIT', N'Pratt & Whitney');
GO

INSERT INTO gage.UnitOfMeasure (UnitOfMeasureCode, Description) VALUES
    ('in', N'Inch'),
    ('mm', N'Millimeter'),
    ('psi', N'Pounds per square inch'),
    ('in-lb', N'Inch-pound'),
    ('ft-lb', N'Foot-pound');
GO

INSERT INTO gage.GageStatus (GageStatusCode, Description, IsIssuable) VALUES
    ('ACT', N'Active, OK to use', 1),
    ('LTD', N'Limited use, restriction on sticker', 1),
    ('LAB', N'In the lab for cal', 0),
    ('OUT', N'Out at outside lab', 0),
    ('HOLD', N'Do not use, waiting on lab or QE', 0),
    ('LOST', N'Not found', 0),
    ('RET', N'Retired / scrapped', 0);
GO

INSERT INTO gage.CalibrationProcedure (ProcedureNo, Description) VALUES
    ('CP-02', N'Micrometer, outside'),
    ('CP-03', N'Caliper, dial/digital'),
    ('CP-04', N'Indicator, dial/test'),
    ('CP-05', N'Height gage'),
    ('CP-06', N'Bore gage'),
    ('CP-07', N'Micrometer, depth'),
    ('CP-08', N'Plug gage, plain GO/NOGO; Pin gage set'),
    ('CP-09', N'Plug gage, thread GO/NOGO');
GO

-- UsualOutsideLaboratoryID stays NULL: the labs are loaded later, from dbo.Supplier
INSERT INTO gage.GageType (GageTypeCode, Description, DefaultIntervalBasisCode, DefaultIntervalMonths, CalibrationProcedureID)
SELECT v.GageTypeCode, v.Description, v.DefaultIntervalBasisCode, v.DefaultIntervalMonths, p.CalibrationProcedureID
FROM (VALUES
    ('MIC', N'Micrometer, outside', 'MON', 12, 'CP-02'),
    ('CAL', N'Caliper, dial/digital', 'MON', 6, 'CP-03'),
    ('IND', N'Indicator, dial/test', 'MON', 12, 'CP-04'),
    ('HTG', N'Height gage', 'MON', 12, 'CP-05'),
    ('BOR', N'Bore gage', 'MON', 6, 'CP-06'),
    ('DEP', N'Micrometer, depth', 'MON', 12, 'CP-07'),
    ('PLG', N'Plug gage, plain GO/NOGO', 'MON', 12, 'CP-08'),
    ('TPG', N'Plug gage, thread GO/NOGO', 'MON', 12, 'CP-09'),
    ('TRG', N'Ring gage, thread GO/NOGO', 'MON', 12, NULL),
    ('TRQ', N'Torque wrench', 'MON', 6, NULL),
    ('PRG', N'Pressure gauge', 'MON', 12, NULL),
    ('PIN', N'Pin gage set', 'MON', 12, 'CP-08'),
    ('SRF', N'Surface plate', 'MON', 36, NULL),
    ('SCL', N'Scale / rule', 'REF', NULL, NULL),
    ('STD', N'Reference standard', 'MON', 12, NULL)
) AS v (GageTypeCode, Description, DefaultIntervalBasisCode, DefaultIntervalMonths, ProcedureNo)
LEFT JOIN gage.CalibrationProcedure AS p ON p.ProcedureNo = v.ProcedureNo;
GO
