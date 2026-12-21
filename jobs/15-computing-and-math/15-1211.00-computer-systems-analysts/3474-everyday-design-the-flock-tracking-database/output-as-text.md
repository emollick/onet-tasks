# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FlockTracking\_v1.0\_Create.sql

[Open the file](output/FlockTracking_v1.0_Create.sql) · SQL code, 58 KB

```
/* ============================================================================
   Flock Tracking, version 1.0, 01/22/2026
   Create script for SQL Server 2022. Coonewah Foods, IS-STD-014 rev 6.

   Run top to bottom on an empty database. It does not create the database.
   Order: schema, code tables, master tables, transaction tables (with their
   keys and checks), indexes, triggers, code rows.

   Names, types and keys match the ERD and the data dictionary of the same
   version. Business meaning of every table and column is in the dictionary.

   Loading the old trackers
     1. Load a closed flock as 'Sold', load its tickets, counts and visits, then
        set it to 'Closed'. The triggers lock a closed flock.
     2. BULK INSERT and bcp skip triggers unless FIRE_TRIGGERS is on. Turn it on.
   ============================================================================ */
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
SET NOCOUNT ON;
GO
IF SCHEMA_ID('flk') IS NOT NULL
BEGIN
    RAISERROR ('Schema flk is already in this database. Run this script on an empty database.', 16, 1);
    SET NOEXEC ON;
END;
GO
CREATE SCHEMA flk AUTHORIZATION dbo;
GO


/* ---------------------------- CODE TABLES ---------------------------- */

-- Where a flock stands, from the schedule to closeout.
CREATE TABLE flk.FlockStatus
(
    FlockStatusCode  varchar(10)   NOT NULL,
    Description      nvarchar(80)  NOT NULL,
    IsActive         bit           NOT NULL
        CONSTRAINT DF_FlockStatus_IsActive DEFAULT (1),
    CONSTRAINT PK_FlockStatus PRIMARY KEY CLUSTERED (FlockStatusCode)
);
GO

-- Size of bird a flock is grown for, with its target weight and age.
CREATE TABLE flk.BirdProgram
(
    BirdProgramCode  varchar(4)    NOT NULL,
    Description      nvarchar(80)  NOT NULL,
    TargetWeightLb   decimal(4,2)  NOT NULL,
    TargetAgeDays    smallint      NOT NULL,
    IsActive         bit           NOT NULL
        CONSTRAINT DF_BirdProgram_IsActive DEFAULT (1),
    CONSTRAINT PK_BirdProgram PRIMARY KEY CLUSTERED (BirdProgramCode),
    CONSTRAINT CK_BirdProgram_Targets CHECK (TargetWeightLb > 0 AND TargetAgeDays > 0)
);
GO

-- Kind of feed hauled to a bin.
CREATE TABLE flk.FeedType
(
    FeedTypeCode  varchar(2)    NOT NULL,
    Description   nvarchar(80)  NOT NULL,
    FeedingOrder  tinyint       NOT NULL,
    IsActive      bit           NOT NULL
        CONSTRAINT DF_FeedType_IsActive DEFAULT (1),
    CONSTRAINT PK_FeedType PRIMARY KEY CLUSTERED (FeedTypeCode),
    CONSTRAINT UQ_FeedType_FeedingOrder UNIQUE (FeedingOrder)
);
GO

-- Genetic strain of the chicks on a chick ticket.
CREATE TABLE flk.BirdStrain
(
    BirdStrainCode  varchar(5)    NOT NULL,
    Description     nvarchar(80)  NOT NULL,
    IsActive        bit           NOT NULL
        CONSTRAINT DF_BirdStrain_IsActive DEFAULT (1),
    CONSTRAINT PK_BirdStrain PRIMARY KEY CLUSTERED (BirdStrainCode)
);
GO

-- Reason for a service visit, the Type of visit boxes on the LP-14.
CREATE TABLE flk.VisitType
(
    VisitTypeCode  varchar(2)    NOT NULL,
    Description    nvarchar(80)  NOT NULL,
    IsActive       bit           NOT NULL
        CONSTRAINT DF_VisitType_IsActive DEFAULT (1),
    CONSTRAINT PK_VisitType PRIMARY KEY CLUSTERED (VisitTypeCode)
);
GO

-- Litter condition scale printed at the bottom of the LP-14.
CREATE TABLE flk.LitterScore
(
    LitterScoreCode  varchar(1)    NOT NULL,
    Description      nvarchar(80)  NOT NULL,
    IsActive         bit           NOT NULL
        CONSTRAINT DF_LitterScore_IsActive DEFAULT (1),
    CONSTRAINT PK_LitterScore PRIMARY KEY CLUSTERED (LitterScoreCode)
);
GO

-- How a house is ventilated.
CREATE TABLE flk.VentilationType
(
    VentilationTypeCode  varchar(2)    NOT NULL,
    Description          nvarchar(80)  NOT NULL,
    IsActive             bit           NOT NULL
        CONSTRAINT DF_VentilationType_IsActive DEFAULT (1),
    CONSTRAINT PK_VentilationType PRIMARY KEY CLUSTERED (VentilationTypeCode)
);
GO


/* ---------------------------- MASTER TABLES ---------------------------- */

-- One of the three live production complexes. Each has one hatchery, one feed mill and one plant, all called by the complex code.
CREATE TABLE flk.Complex
(
    ComplexID    int IDENTITY(1,1)  NOT NULL,
    ComplexCode  varchar(3)         NOT NULL,
    ComplexName  nvarchar(40)       NOT NULL,
    FlockPrefix  varchar(1)         NOT NULL,
    IsActive     bit                NOT NULL
        CONSTRAINT DF_Complex_IsActive DEFAULT (1),
    CreatedBy    nvarchar(60)       NOT NULL
        CONSTRAINT DF_Complex_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt    datetime2(0)       NOT NULL
        CONSTRAINT DF_Complex_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy   nvarchar(60)       NULL,
    ModifiedAt   datetime2(0)       NULL,
    CONSTRAINT PK_Complex PRIMARY KEY CLUSTERED (ComplexID),
    CONSTRAINT UQ_Complex_ComplexCode UNIQUE (ComplexCode),
    CONSTRAINT UQ_Complex_FlockPrefix UNIQUE (FlockPrefix),
    CONSTRAINT CK_Complex_FlockPrefix CHECK (FlockPrefix LIKE '[A-Z]')
);
GO

-- Whoever signs the grower contract, a person or an LLC. A grower can have more than one farm.
CREATE TABLE flk.Grower
(
    GrowerID          int IDENTITY(1,1)  NOT NULL,
    GrowerNo          varchar(6)         NOT NULL,
    GrowerName        nvarchar(80)       NOT NULL,
    ContactName       nvarchar(60)       NULL,
    MailingAddress    nvarchar(100)      NULL,
    MailingCity       nvarchar(40)       NULL,
    MailingStateCode  varchar(2)         NULL,
    MailingZipCode    varchar(10)        NULL,
    Phone             varchar(20)        NOT NULL,
    Email             nvarchar(100)      NULL,
    IsActive          bit                NOT NULL
        CONSTRAINT DF_Grower_IsActive DEFAULT (1),
    CreatedBy         nvarchar(60)       NOT NULL
        CONSTRAINT DF_Grower_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt         datetime2(0)       NOT NULL
        CONSTRAINT DF_Grower_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy        nvarchar(60)       NULL,
    ModifiedAt        datetime2(0)       NULL,
    CONSTRAINT PK_Grower PRIMARY KEY CLUSTERED (GrowerID),
    CONSTRAINT UQ_Grower_GrowerNo UNIQUE (GrowerNo),
    CONSTRAINT CK_Grower_GrowerNo CHECK (GrowerNo LIKE '[0-9][0-9][0-9][0-9][0-9][0-9]')
);
GO

-- Anyone who makes service visits. Most are field techs. A supervisor who covers visits needs a row too.
CREATE TABLE flk.ServiceTech
(
    ServiceTechID  int IDENTITY(1,1)  NOT NULL,
    EmployeeNo     varchar(10)        NOT NULL,
    FirstName      nvarchar(40)       NOT NULL,
    LastName       nvarchar(40)       NOT NULL,
    Phone          varchar(20)        NULL,
    ComplexID      int                NOT NULL,
    IsActive       bit                NOT NULL
        CONSTRAINT DF_ServiceTech_IsActive DEFAULT (1),
    CreatedBy      nvarchar(60)       NOT NULL
        CONSTRAINT DF_ServiceTech_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt      datetime2(0)       NOT NULL
        CONSTRAINT DF_ServiceTech_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy     nvarchar(60)       NULL,
    ModifiedAt     datetime2(0)       NULL,
    CONSTRAINT PK_ServiceTech PRIMARY KEY CLUSTERED (ServiceTechID),
    CONSTRAINT UQ_ServiceTech_EmployeeNo UNIQUE (EmployeeNo),
    CONSTRAINT FK_ServiceTech_Complex FOREIGN KEY (ComplexID)
        REFERENCES flk.Complex (ComplexID)
);
GO

-- A place with poultry houses on it. The farm number stays with the place when it sells.
CREATE TABLE flk.Farm
(
    FarmID         int IDENTITY(1,1)  NOT NULL,
    FarmNo         varchar(4)         NOT NULL,
    FarmName       nvarchar(60)       NOT NULL,
    ComplexID      int                NOT NULL,
    ServiceTechID  int                NOT NULL,
    RoadAddress    nvarchar(100)      NOT NULL,
    Town           nvarchar(40)       NOT NULL,
    County         nvarchar(40)       NOT NULL,
    StateCode      varchar(2)         NOT NULL,
    ZipCode        varchar(10)        NOT NULL,
    GateLatitude   decimal(9,6)       NULL,
    GateLongitude  decimal(9,6)       NULL,
    Remarks        nvarchar(200)      NULL,
    IsActive       bit                NOT NULL
        CONSTRAINT DF_Farm_IsActive DEFAULT (1),
    CreatedBy      nvarchar(60)       NOT NULL
        CONSTRAINT DF_Farm_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt      datetime2(0)       NOT NULL
        CONSTRAINT DF_Farm_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy     nvarchar(60)       NULL,
    ModifiedAt     datetime2(0)       NULL,
    CONSTRAINT PK_Farm PRIMARY KEY CLUSTERED (FarmID),
    CONSTRAINT UQ_Farm_FarmNo UNIQUE (FarmNo),
    CONSTRAINT FK_Farm_Complex FOREIGN KEY (ComplexID)
        REFERENCES flk.Complex (ComplexID),
    CONSTRAINT FK_Farm_ServiceTech FOREIGN KEY (ServiceTechID)
        REFERENCES flk.ServiceTech (ServiceTechID),
    CONSTRAINT CK_Farm_FarmNo CHECK (FarmNo LIKE '[0-9][0-9][0-9][0-9]'),
    CONSTRAINT CK_Farm_Gate CHECK ((GateLatitude IS NULL AND GateLongitude IS NULL)
            OR (GateLatitude IS NOT NULL AND GateLongitude IS NOT NULL
                AND GateLatitude BETWEEN -90 AND 90 AND GateLongitude BETWEEN -180 AND 180))
);
GO

-- Contract that ties one grower to one farm for a span of dates. A sale or a renewal is a new row, and the old one is kept.
CREATE TABLE flk.GrowerContract
(
    GrowerContractID  int IDENTITY(1,1)  NOT NULL,
    ContractNo        varchar(10)        NOT NULL,
    GrowerID          int                NOT NULL,
    FarmID            int                NOT NULL,
    StartDate         date               NOT NULL,
    EndDate           date               NOT NULL,
    CreatedBy         nvarchar(60)       NOT NULL
        CONSTRAINT DF_GrowerContract_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt         datetime2(0)       NOT NULL
        CONSTRAINT DF_GrowerContract_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy        nvarchar(60)       NULL,
    ModifiedAt        datetime2(0)       NULL,
    CONSTRAINT PK_GrowerContract PRIMARY KEY CLUSTERED (GrowerContractID),
    CONSTRAINT UQ_GrowerContract_ContractNo UNIQUE (ContractNo),
    CONSTRAINT FK_GrowerContract_Grower FOREIGN KEY (GrowerID)
        REFERENCES flk.Grower (GrowerID),
    CONSTRAINT FK_GrowerContract_Farm FOREIGN KEY (FarmID)
        REFERENCES flk.Farm (FarmID),
    CONSTRAINT CK_GrowerContract_Dates CHECK (EndDate >= StartDate)
);
GO

-- A poultry house. Houses are numbered from 1 on each farm, so a house number means nothing without the farm.
CREATE TABLE flk.House
(
    HouseID              int IDENTITY(1,1)  NOT NULL,
    FarmID               int                NOT NULL,
    HouseNo              tinyint            NOT NULL,
    WidthFt              decimal(5,1)       NOT NULL,
    LengthFt             decimal(5,1)       NOT NULL,
    MeasuredSqFt         decimal(8,1)       NOT NULL,
    YearBuilt            smallint           NOT NULL,
    VentilationTypeCode  varchar(2)         NOT NULL,
    IsInService          bit                NOT NULL
        CONSTRAINT DF_House_IsInService DEFAULT (1),
    CreatedBy            nvarchar(60)       NOT NULL
        CONSTRAINT DF_House_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt            datetime2(0)       NOT NULL
        CONSTRAINT DF_House_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy           nvarchar(60)       NULL,
    ModifiedAt           datetime2(0)       NULL,
    CONSTRAINT PK_House PRIMARY KEY CLUSTERED (HouseID),
    CONSTRAINT UQ_House_FarmID_HouseNo UNIQUE (FarmID, HouseNo),
    CONSTRAINT FK_House_Farm FOREIGN KEY (FarmID)
        REFERENCES flk.Farm (FarmID),
    CONSTRAINT FK_House_VentilationType FOREIGN KEY (VentilationTypeCode)
        REFERENCES flk.VentilationType (VentilationTypeCode),
    CONSTRAINT CK_House_HouseNo CHECK (HouseNo >= 1),
    CONSTRAINT CK_House_Size CHECK (WidthFt > 0 AND LengthFt > 0 AND MeasuredSqFt > 0),
    CONSTRAINT CK_House_YearBuilt CHECK (YearBuilt BETWEEN 1900 AND 2100)
);
GO

-- A feed bin on a farm. Most feed one house. Some on older farms sit between two houses and feed both.
CREATE TABLE flk.FeedBin
(
    FeedBinID   int IDENTITY(1,1)  NOT NULL,
    FarmID      int                NOT NULL,
    BinLabel    varchar(5)         NOT NULL,
    CapacityLb  int                NULL,
    IsActive    bit                NOT NULL
        CONSTRAINT DF_FeedBin_IsActive DEFAULT (1),
    CreatedBy   nvarchar(60)       NOT NULL
        CONSTRAINT DF_FeedBin_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt   datetime2(0)       NOT NULL
        CONSTRAINT DF_FeedBin_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy  nvarchar(60)       NULL,
    ModifiedAt  datetime2(0)       NULL,
    CONSTRAINT PK_FeedBin PRIMARY KEY CLUSTERED (FeedBinID),
    CONSTRAINT UQ_FeedBin_FarmID_BinLabel UNIQUE (FarmID, BinLabel),
    CONSTRAINT FK_FeedBin_Farm FOREIGN KEY (FarmID)
        REFERENCES flk.Farm (FarmID),
    CONSTRAINT CK_FeedBin_CapacityLb CHECK (CapacityLb > 0)
);
GO

-- Which houses a bin feeds. Bin 2/3 at farm 1109 has two rows, one for House 2 and one for House 3.
CREATE TABLE flk.FeedBinHouse
(
    FeedBinID   int           NOT NULL,
    HouseID     int           NOT NULL,
    CreatedBy   nvarchar(60)  NOT NULL
        CONSTRAINT DF_FeedBinHouse_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt   datetime2(0)  NOT NULL
        CONSTRAINT DF_FeedBinHouse_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy  nvarchar(60)  NULL,
    ModifiedAt  datetime2(0)  NULL,
    CONSTRAINT PK_FeedBinHouse PRIMARY KEY CLUSTERED (FeedBinID, HouseID),
    CONSTRAINT FK_FeedBinHouse_FeedBin FOREIGN KEY (FeedBinID)
        REFERENCES flk.FeedBin (FeedBinID),
    CONSTRAINT FK_FeedBinHouse_House FOREIGN KEY (HouseID)
        REFERENCES flk.House (HouseID)
);
GO

-- A crew that catches and loads birds.
CREATE TABLE flk.CatchCrew
(
    CatchCrewID  int IDENTITY(1,1)  NOT NULL,
    CrewCode     varchar(5)         NOT NULL,
    CrewName     nvarchar(60)       NOT NULL,
    IsContract   bit                NOT NULL,
    IsActive     bit                NOT NULL
        CONSTRAINT DF_CatchCrew_IsActive DEFAULT (1),
    CreatedBy    nvarchar(60)       NOT NULL
        CONSTRAINT DF_CatchCrew_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt    datetime2(0)       NOT NULL
        CONSTRAINT DF_CatchCrew_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy   nvarchar(60)       NULL,
    ModifiedAt   datetime2(0)       NULL,
    CONSTRAINT PK_CatchCrew PRIMARY KEY CLUSTERED (CatchCrewID),
    CONSTRAINT UQ_CatchCrew_CrewCode UNIQUE (CrewCode)
);
GO


/* ---------------------------- TRANSACTION TABLES ---------------------------- */

-- The birds placed on a farm together and settled together. Farm and grower come from the contract. Real place and catch dates come from the chick tickets and loads.
CREATE TABLE flk.Flock
(
    FlockID           int IDENTITY(1,1)  NOT NULL,
    FlockNo           varchar(9)         NOT NULL,
    GrowerContractID  int                NOT NULL,
    BirdProgramCode   varchar(4)         NOT NULL,
    FlockStatusCode   varchar(10)        NOT NULL
        CONSTRAINT DF_Flock_FlockStatusCode DEFAULT ('Sched'),
    PlannedPlaceDate  date               NOT NULL,
    PlannedCatchDate  date               NOT NULL,
    ClosedBy          nvarchar(60)       NULL,
    ClosedAt          datetime2(0)       NULL,
    Remarks           nvarchar(200)      NULL,
    CreatedBy         nvarchar(60)       NOT NULL
        CONSTRAINT DF_Flock_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt         datetime2(0)       NOT NULL
        CONSTRAINT DF_Flock_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy        nvarchar(60)       NULL,
    ModifiedAt        datetime2(0)       NULL,
    CONSTRAINT PK_Flock PRIMARY KEY CLUSTERED (FlockID),
    CONSTRAINT UQ_Flock_FlockNo UNIQUE (FlockNo),
    CONSTRAINT FK_Flock_GrowerContract FOREIGN KEY (GrowerContractID)
        REFERENCES flk.GrowerContract (GrowerContractID),
    CONSTRAINT FK_Flock_BirdProgram FOREIGN KEY (BirdProgramCode)
        REFERENCES flk.BirdProgram (BirdProgramCode),
    CONSTRAINT FK_Flock_FlockStatus FOREIGN KEY (FlockStatusCode)
        REFERENCES flk.FlockStatus (FlockStatusCode),
    CONSTRAINT CK_Flock_FlockNo CHECK (FlockNo LIKE '[A-Z]-[0-9][0-9]-[0-9][0-9][0-9][0-9]'),
    CONSTRAINT CK_Flock_PlannedDates CHECK (PlannedCatchDate > PlannedPlaceDate),
    CONSTRAINT CK_Flock_Closed CHECK ((FlockStatusCode =  'Closed' AND ClosedBy IS NOT NULL AND ClosedAt IS NOT NULL)
            OR (FlockStatusCode <> 'Closed' AND ClosedBy IS NULL AND ClosedAt IS NULL))
);
GO

-- A house a flock is in, with the head planned for it. Head placed, dead and sold by house all hang off this row.
CREATE TABLE flk.FlockHouse
(
    FlockHouseID  int IDENTITY(1,1)  NOT NULL,
    FlockID       int                NOT NULL,
    HouseID       int                NOT NULL,
    PlannedHead   int                NOT NULL,
    MeasuredSqFt  decimal(8,1)       NOT NULL,
    CreatedBy     nvarchar(60)       NOT NULL
        CONSTRAINT DF_FlockHouse_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt     datetime2(0)       NOT NULL
        CONSTRAINT DF_FlockHouse_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy    nvarchar(60)       NULL,
    ModifiedAt    datetime2(0)       NULL,
    CONSTRAINT PK_FlockHouse PRIMARY KEY CLUSTERED (FlockHouseID),
    CONSTRAINT UQ_FlockHouse_FlockID_HouseID UNIQUE (FlockID, HouseID),
    CONSTRAINT FK_FlockHouse_Flock FOREIGN KEY (FlockID)
        REFERENCES flk.Flock (FlockID),
    CONSTRAINT FK_FlockHouse_House FOREIGN KEY (HouseID)
        REFERENCES flk.House (HouseID),
    CONSTRAINT CK_FlockHouse_PlannedHead CHECK (PlannedHead >= 0),
    CONSTRAINT CK_FlockHouse_MeasuredSqFt CHECK (MeasuredSqFt > 0)
);
GO

-- One truckload of chicks from one hatchery to one flock on one day.
CREATE TABLE flk.ChickTicket
(
    ChickTicketID      int IDENTITY(1,1)  NOT NULL,
    HatcheryComplexID  int                NOT NULL,
    TicketNo           varchar(10)        NOT NULL,
    TicketDate         date               NOT NULL,
    FlockID            int                NOT NULL,
    BirdStrainCode     varchar(5)         NOT NULL,
    TruckNo            varchar(10)        NULL,
    DriverNo           varchar(10)        NULL,
    DeadOnTruckHead    int                NOT NULL,
    CreatedBy          nvarchar(60)       NOT NULL
        CONSTRAINT DF_ChickTicket_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt          datetime2(0)       NOT NULL
        CONSTRAINT DF_ChickTicket_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy         nvarchar(60)       NULL,
    ModifiedAt         datetime2(0)       NULL,
    CONSTRAINT PK_ChickTicket PRIMARY KEY CLUSTERED (ChickTicketID),
    CONSTRAINT UQ_ChickTicket_HatcheryComplexID_TicketNo UNIQUE (HatcheryComplexID, TicketNo),
    CONSTRAINT FK_ChickTicket_Complex FOREIGN KEY (HatcheryComplexID)
        REFERENCES flk.Complex (ComplexID),
    CONSTRAINT FK_ChickTicket_Flock FOREIGN KEY (FlockID)
        REFERENCES flk.Flock (FlockID),
    CONSTRAINT FK_ChickTicket_BirdStrain FOREIGN KEY (BirdStrainCode)
        REFERENCES flk.BirdStrain (BirdStrainCode),
    CONSTRAINT CK_ChickTicket_DeadOnTruckHead CHECK (DeadOnTruckHead >= 0)
);
GO

-- Head off one chick ticket put in one house. A house filled off two tickets has two rows, and head placed is the sum.
CREATE TABLE flk.ChickTicketHouse
(
    ChickTicketHouseID  int IDENTITY(1,1)  NOT NULL,
    ChickTicketID       int                NOT NULL,
    FlockHouseID        int                NOT NULL,
    PlacedHead          int                NOT NULL,
    CreatedBy           nvarchar(60)       NOT NULL
        CONSTRAINT DF_ChickTicketHouse_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt           datetime2(0)       NOT NULL
        CONSTRAINT DF_ChickTicketHouse_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy          nvarchar(60)       NULL,
    ModifiedAt          datetime2(0)       NULL,
    CONSTRAINT PK_ChickTicketHouse PRIMARY KEY CLUSTERED (ChickTicketHouseID),
    CONSTRAINT UQ_ChickTicketHouse_ChickTicketID_FlockHouseID UNIQUE (ChickTicketID, FlockHouseID),
    CONSTRAINT FK_ChickTicketHouse_ChickTicket FOREIGN KEY (ChickTicketID)
        REFERENCES flk.ChickTicket (ChickTicketID),
    CONSTRAINT FK_ChickTicketHouse_FlockHouse FOREIGN KEY (FlockHouseID)
        REFERENCES flk.FlockHouse (FlockHouseID),
    CONSTRAINT CK_ChickTicketHouse_PlacedHead CHECK (PlacedHead > 0)
);
GO

-- One feed truck from one mill to one flock, or one pickup of leftover feed from one flock.
CREATE TABLE flk.FeedTicket
(
    FeedTicketID   int IDENTITY(1,1)  NOT NULL,
    MillComplexID  int                NOT NULL,
    TicketNo       varchar(10)        NOT NULL,
    TicketDate     date               NOT NULL,
    FlockID        int                NOT NULL,
    IsPickup       bit                NOT NULL
        CONSTRAINT DF_FeedTicket_IsPickup DEFAULT (0),
    TruckNo        varchar(10)        NOT NULL,
    DriverNo       varchar(10)        NOT NULL,
    CreatedBy      nvarchar(60)       NOT NULL
        CONSTRAINT DF_FeedTicket_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt      datetime2(0)       NOT NULL
        CONSTRAINT DF_FeedTicket_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy     nvarchar(60)       NULL,
    ModifiedAt     datetime2(0)       NULL,
    CONSTRAINT PK_FeedTicket PRIMARY KEY CLUSTERED (FeedTicketID),
    CONSTRAINT UQ_FeedTicket_MillComplexID_TicketNo_TicketDate UNIQUE (MillComplexID, TicketNo, TicketDate),
    CONSTRAINT FK_FeedTicket_Complex FOREIGN KEY (MillComplexID)
        REFERENCES flk.Complex (ComplexID),
    CONSTRAINT FK_FeedTicket_Flock FOREIGN KEY (FlockID)
        REFERENCES flk.Flock (FlockID)
);
GO

-- One drop on a feed ticket: one bin, one feed type and the pounds. The same bin can be on a ticket twice.
CREATE TABLE flk.FeedTicketDrop
(
    FeedTicketDropID  int IDENTITY(1,1)  NOT NULL,
    FeedTicketID      int                NOT NULL,
    DropNo            tinyint            NOT NULL,
    FeedBinID         int                NOT NULL,
    FeedTypeCode      varchar(2)         NOT NULL,
    FeedLb            int                NOT NULL,
    CreatedBy         nvarchar(60)       NOT NULL
        CONSTRAINT DF_FeedTicketDrop_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt         datetime2(0)       NOT NULL
        CONSTRAINT DF_FeedTicketDrop_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy        nvarchar(60)       NULL,
    ModifiedAt        datetime2(0)       NULL,
    CONSTRAINT PK_FeedTicketDrop PRIMARY KEY CLUSTERED (FeedTicketDropID),
    CONSTRAINT UQ_FeedTicketDrop_FeedTicketID_DropNo UNIQUE (FeedTicketID, DropNo),
    CONSTRAINT FK_FeedTicketDrop_FeedTicket FOREIGN KEY (FeedTicketID)
        REFERENCES flk.FeedTicket (FeedTicketID),
    CONSTRAINT FK_FeedTicketDrop_FeedBin FOREIGN KEY (FeedBinID)
        REFERENCES flk.FeedBin (FeedBinID),
    CONSTRAINT FK_FeedTicketDrop_FeedType FOREIGN KEY (FeedTypeCode)
        REFERENCES flk.FeedType (FeedTypeCode),
    CONSTRAINT CK_FeedTicketDrop_DropNo CHECK (DropNo BETWEEN 1 AND 4),
    CONSTRAINT CK_FeedTicketDrop_FeedLb CHECK (FeedLb > 0)
);
GO

-- Dead and culled birds in one house on one day, off the house card on the back of the LP-14.
CREATE TABLE flk.MortalityCount
(
    MortalityCountID  int IDENTITY(1,1)  NOT NULL,
    FlockHouseID      int                NOT NULL,
    MortalityDate     date               NOT NULL,
    DeadHead          int                NOT NULL,
    CulledHead        int                NOT NULL,
    IsWeeklyTotal     bit                NOT NULL
        CONSTRAINT DF_MortalityCount_IsWeeklyTotal DEFAULT (0),
    CreatedBy         nvarchar(60)       NOT NULL
        CONSTRAINT DF_MortalityCount_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt         datetime2(0)       NOT NULL
        CONSTRAINT DF_MortalityCount_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy        nvarchar(60)       NULL,
    ModifiedAt        datetime2(0)       NULL,
    CONSTRAINT PK_MortalityCount PRIMARY KEY CLUSTERED (MortalityCountID),
    CONSTRAINT UQ_MortalityCount_FlockHouseID_MortalityDate UNIQUE (FlockHouseID, MortalityDate),
    CONSTRAINT FK_MortalityCount_FlockHouse FOREIGN KEY (FlockHouseID)
        REFERENCES flk.FlockHouse (FlockHouseID),
    CONSTRAINT CK_MortalityCount_Head CHECK (DeadHead >= 0 AND CulledHead >= 0),
    CONSTRAINT CK_MortalityCount_WeeklyTotal CHECK (IsWeeklyTotal = 0 OR CulledHead = 0)
);
GO

-- One visit to one flock by one tech, the front of one LP-14. A second sheet for a ten-house farm is the same visit.
CREATE TABLE flk.ServiceVisit
(
    ServiceVisitID  int IDENTITY(1,1)  NOT NULL,
    FlockID         int                NOT NULL,
    ServiceTechID   int                NOT NULL,
    VisitTypeCode   varchar(2)         NOT NULL,
    ArrivedAt       datetime2(0)       NOT NULL,
    DepartedAt      datetime2(0)       NULL,
    Comments        nvarchar(400)      NULL,
    CreatedBy       nvarchar(60)       NOT NULL
        CONSTRAINT DF_ServiceVisit_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt       datetime2(0)       NOT NULL
        CONSTRAINT DF_ServiceVisit_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy      nvarchar(60)       NULL,
    ModifiedAt      datetime2(0)       NULL,
    CONSTRAINT PK_ServiceVisit PRIMARY KEY CLUSTERED (ServiceVisitID),
    CONSTRAINT UQ_ServiceVisit_FlockID_ArrivedAt UNIQUE (FlockID, ArrivedAt),
    CONSTRAINT FK_ServiceVisit_Flock FOREIGN KEY (FlockID)
        REFERENCES flk.Flock (FlockID),
    CONSTRAINT FK_ServiceVisit_ServiceTech FOREIGN KEY (ServiceTechID)
        REFERENCES flk.ServiceTech (ServiceTechID),
    CONSTRAINT FK_ServiceVisit_VisitType FOREIGN KEY (VisitTypeCode)
        REFERENCES flk.VisitType (VisitTypeCode),
    CONSTRAINT CK_ServiceVisit_Times CHECK (DepartedAt > ArrivedAt)
);
GO

-- Readings taken in one house on one visit, one line of the LP-14 house readings.
CREATE TABLE flk.HouseReading
(
    HouseReadingID   int IDENTITY(1,1)  NOT NULL,
    ServiceVisitID   int                NOT NULL,
    FlockHouseID     int                NOT NULL,
    TemperatureF     decimal(4,1)       NOT NULL,
    HumidityPct      decimal(4,1)       NULL,
    AmmoniaPpm       decimal(5,1)       NOT NULL,
    LitterScoreCode  varchar(1)         NOT NULL,
    AverageWeightLb  decimal(4,2)       NULL,
    WaterMeterGal    decimal(9,0)       NULL,
    Remarks          nvarchar(200)      NULL,
    CreatedBy        nvarchar(60)       NOT NULL
        CONSTRAINT DF_HouseReading_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt        datetime2(0)       NOT NULL
        CONSTRAINT DF_HouseReading_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy       nvarchar(60)       NULL,
    ModifiedAt       datetime2(0)       NULL,
    CONSTRAINT PK_HouseReading PRIMARY KEY CLUSTERED (HouseReadingID),
    CONSTRAINT UQ_HouseReading_ServiceVisitID_FlockHouseID UNIQUE (ServiceVisitID, FlockHouseID),
    CONSTRAINT FK_HouseReading_ServiceVisit FOREIGN KEY (ServiceVisitID)
        REFERENCES flk.ServiceVisit (ServiceVisitID),
    CONSTRAINT FK_HouseReading_FlockHouse FOREIGN KEY (FlockHouseID)
        REFERENCES flk.FlockHouse (FlockHouseID),
    CONSTRAINT FK_HouseReading_LitterScore FOREIGN KEY (LitterScoreCode)
        REFERENCES flk.LitterScore (LitterScoreCode),
    CONSTRAINT CK_HouseReading_HumidityPct CHECK (HumidityPct BETWEEN 0 AND 100),
    CONSTRAINT CK_HouseReading_Values CHECK (AmmoniaPpm >= 0 AND AverageWeightLb > 0 AND WaterMeterGal >= 0)
);
GO

-- Something that needs doing, written up on a visit. Any number to a visit, each for one house or the whole farm.
CREATE TABLE flk.FollowUpItem
(
    FollowUpItemID  int IDENTITY(1,1)  NOT NULL,
    ServiceVisitID  int                NOT NULL,
    ItemNo          tinyint            NOT NULL,
    FlockHouseID    int                NULL,
    ItemText        nvarchar(200)      NOT NULL,
    DueDate         date               NOT NULL,
    DoneDate        date               NULL,
    CreatedBy       nvarchar(60)       NOT NULL
        CONSTRAINT DF_FollowUpItem_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt       datetime2(0)       NOT NULL
        CONSTRAINT DF_FollowUpItem_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy      nvarchar(60)       NULL,
    ModifiedAt      datetime2(0)       NULL,
    CONSTRAINT PK_FollowUpItem PRIMARY KEY CLUSTERED (FollowUpItemID),
    CONSTRAINT UQ_FollowUpItem_ServiceVisitID_ItemNo UNIQUE (ServiceVisitID, ItemNo),
    CONSTRAINT FK_FollowUpItem_ServiceVisit FOREIGN KEY (ServiceVisitID)
        REFERENCES flk.ServiceVisit (ServiceVisitID),
    CONSTRAINT FK_FollowUpItem_FlockHouse FOREIGN KEY (FlockHouseID)
        REFERENCES flk.FlockHouse (FlockHouseID),
    CONSTRAINT CK_FollowUpItem_ItemNo CHECK (ItemNo >= 1)
);
GO

-- One trailer of birds from one flock to one plant, caught by one crew, with the plant scale and plant numbers.
CREATE TABLE flk.LiveHaulLoad
(
    LiveHaulLoadID  int IDENTITY(1,1)  NOT NULL,
    PlantComplexID  int                NOT NULL,
    TicketNo        varchar(10)        NOT NULL,
    LoadDate        date               NOT NULL,
    FlockID         int                NOT NULL,
    CatchCrewID     int                NOT NULL,
    TruckNo         varchar(10)        NOT NULL,
    TrailerNo       varchar(10)        NOT NULL,
    GrossLb         int                NOT NULL,
    TareLb          int                NOT NULL,
    DoaHead         int                NULL,
    CondemnedHead   int                NULL,
    CondemnedLb     int                NULL,
    Remarks         nvarchar(200)      NULL,
    CreatedBy       nvarchar(60)       NOT NULL
        CONSTRAINT DF_LiveHaulLoad_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt       datetime2(0)       NOT NULL
        CONSTRAINT DF_LiveHaulLoad_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy      nvarchar(60)       NULL,
    ModifiedAt      datetime2(0)       NULL,
    CONSTRAINT PK_LiveHaulLoad PRIMARY KEY CLUSTERED (LiveHaulLoadID),
    CONSTRAINT UQ_LiveHaulLoad_PlantComplexID_TicketNo_LoadDate UNIQUE (PlantComplexID, TicketNo, LoadDate),
    CONSTRAINT FK_LiveHaulLoad_Complex FOREIGN KEY (PlantComplexID)
        REFERENCES flk.Complex (ComplexID),
    CONSTRAINT FK_LiveHaulLoad_Flock FOREIGN KEY (FlockID)
        REFERENCES flk.Flock (FlockID),
    CONSTRAINT FK_LiveHaulLoad_CatchCrew FOREIGN KEY (CatchCrewID)
        REFERENCES flk.CatchCrew (CatchCrewID),
    CONSTRAINT CK_LiveHaulLoad_Weights CHECK (TareLb > 0 AND GrossLb > TareLb),
    CONSTRAINT CK_LiveHaulLoad_PlantNumbers CHECK (DoaHead >= 0 AND CondemnedHead >= 0 AND CondemnedLb >= 0)
);
GO

-- Head caught out of one house for one load, off the catch sheet.
CREATE TABLE flk.LiveHaulLoadHouse
(
    LiveHaulLoadHouseID  int IDENTITY(1,1)  NOT NULL,
    LiveHaulLoadID       int                NOT NULL,
    FlockHouseID         int                NOT NULL,
    CaughtHead           int                NOT NULL,
    CreatedBy            nvarchar(60)       NOT NULL
        CONSTRAINT DF_LiveHaulLoadHouse_CreatedBy DEFAULT (ORIGINAL_LOGIN()),
    CreatedAt            datetime2(0)       NOT NULL
        CONSTRAINT DF_LiveHaulLoadHouse_CreatedAt DEFAULT (SYSDATETIME()),
    ModifiedBy           nvarchar(60)       NULL,
    ModifiedAt           datetime2(0)       NULL,
    CONSTRAINT PK_LiveHaulLoadHouse PRIMARY KEY CLUSTERED (LiveHaulLoadHouseID),
    CONSTRAINT UQ_LiveHaulLoadHouse_LiveHaulLoadID_FlockHouseID UNIQUE (LiveHaulLoadID, FlockHouseID),
    CONSTRAINT FK_LiveHaulLoadHouse_LiveHaulLoad FOREIGN KEY (LiveHaulLoadID)
        REFERENCES flk.LiveHaulLoad (LiveHaulLoadID),
    CONSTRAINT FK_LiveHaulLoadHouse_FlockHouse FOREIGN KEY (FlockHouseID)
        REFERENCES flk.FlockHouse (FlockHouseID),
    CONSTRAINT CK_LiveHaulLoadHouse_CaughtHead CHECK (CaughtHead > 0)
);
GO


/* ---------------------------- INDEXES ---------------------------- */
-- Every foreign key that does not already lead a primary key, unique key or other index, plus report indexes.

CREATE INDEX IX_ServiceTech_ComplexID ON flk.ServiceTech (ComplexID);
CREATE INDEX IX_Farm_ComplexID ON flk.Farm (ComplexID);
CREATE INDEX IX_Farm_ServiceTechID ON flk.Farm (ServiceTechID);
CREATE INDEX IX_GrowerContract_FarmID_StartDate ON flk.GrowerContract (FarmID, StartDate);
CREATE INDEX IX_GrowerContract_GrowerID ON flk.GrowerContract (GrowerID);
CREATE INDEX IX_House_VentilationTypeCode ON flk.House (VentilationTypeCode);
CREATE INDEX IX_FeedBinHouse_HouseID ON flk.FeedBinHouse (HouseID);
CREATE INDEX IX_Flock_PlannedPlaceDate ON flk.Flock (PlannedPlaceDate);
CREATE INDEX IX_Flock_GrowerContractID ON flk.Flock (GrowerContractID);
CREATE INDEX IX_Flock_BirdProgramCode ON flk.Flock (BirdProgramCode);
CREATE INDEX IX_Flock_FlockStatusCode ON flk.Flock (FlockStatusCode);
CREATE INDEX IX_FlockHouse_HouseID ON flk.FlockHouse (HouseID);
CREATE INDEX IX_ChickTicket_FlockID_TicketDate ON flk.ChickTicket (FlockID, TicketDate);
CREATE INDEX IX_ChickTicket_BirdStrainCode ON flk.ChickTicket (BirdStrainCode);
CREATE INDEX IX_ChickTicketHouse_FlockHouseID ON flk.ChickTicketHouse (FlockHouseID);
CREATE INDEX IX_FeedTicket_TicketDate ON flk.FeedTicket (TicketDate);
CREATE INDEX IX_FeedTicket_FlockID ON flk.FeedTicket (FlockID);
CREATE INDEX IX_FeedTicketDrop_FeedBinID ON flk.FeedTicketDrop (FeedBinID);
CREATE INDEX IX_FeedTicketDrop_FeedTypeCode ON flk.FeedTicketDrop (FeedTypeCode);
CREATE INDEX IX_ServiceVisit_ServiceTechID ON flk.ServiceVisit (ServiceTechID);
CREATE INDEX IX_ServiceVisit_VisitTypeCode ON flk.ServiceVisit (VisitTypeCode);
CREATE INDEX IX_HouseReading_FlockHouseID ON flk.HouseReading (FlockHouseID);
CREATE INDEX IX_HouseReading_LitterScoreCode ON flk.HouseReading (LitterScoreCode);
CREATE INDEX IX_FollowUpItem_DoneDate_DueDate ON flk.FollowUpItem (DoneDate, DueDate);
CREATE INDEX IX_FollowUpItem_FlockHouseID ON flk.FollowUpItem (FlockHouseID);
CREATE INDEX IX_LiveHaulLoad_FlockID_LoadDate ON flk.LiveHaulLoad (FlockID, LoadDate);
CREATE INDEX IX_LiveHaulLoad_CatchCrewID ON flk.LiveHaulLoad (CatchCrewID);
CREATE INDEX IX_LiveHaulLoadHouse_FlockHouseID ON flk.LiveHaulLoadHouse (FlockHouseID);
GO


/* ---------------------------- TRIGGERS ----------------------------
   Rules that reach across tables. Each one is listed on the Rules tab of the dictionary.
   A closed flock unlocks for DELETE only, seven years after it was closed, so it can be purged. */
GO

-- A farm keeps its number and its complex for good.
CREATE TRIGGER flk.TR_Farm_Fixed
ON flk.Farm
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1 FROM inserted AS i JOIN deleted AS d ON d.FarmID = i.FarmID WHERE i.FarmNo <> d.FarmNo OR i.ComplexID <> d.ComplexID)
        THROW 50010, 'A farm keeps its number and its complex for good.', 1;
END;
GO

-- A house stays on its farm under its number.
CREATE TRIGGER flk.TR_House_Fixed
ON flk.House
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1 FROM inserted AS i JOIN deleted AS d ON d.HouseID = i.HouseID WHERE i.FarmID <> d.FarmID OR i.HouseNo <> d.HouseNo)
        THROW 50010, 'A house keeps its farm and house number.', 1;
END;
GO

-- A bin stays on its farm.
CREATE TRIGGER flk.TR_FeedBin_Fixed
ON flk.FeedBin
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1 FROM inserted AS i JOIN deleted AS d ON d.FeedBinID = i.FeedBinID WHERE i.FarmID <> d.FarmID)
        THROW 50010, 'A feed bin stays on its farm.', 1;
END;
GO

-- A bin only feeds houses on its own farm.
CREATE TRIGGER flk.TR_FeedBinHouse_SameFarm
ON flk.FeedBinHouse
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.FeedBin AS b ON b.FeedBinID = i.FeedBinID
               JOIN flk.House   AS h ON h.HouseID   = i.HouseID
               WHERE b.FarmID <> h.FarmID)
        THROW 50011, 'A feed bin can only feed houses on its own farm.', 1;
END;
GO

-- Targets hold still once a flock has used the program. A new target is a new code.
CREATE TRIGGER flk.TR_BirdProgram_Targets
ON flk.BirdProgram
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN deleted AS d ON d.BirdProgramCode = i.BirdProgramCode
               WHERE (i.TargetWeightLb <> d.TargetWeightLb OR i.TargetAgeDays <> d.TargetAgeDays)
                 AND EXISTS (SELECT 1 FROM flk.Flock AS f WHERE f.BirdProgramCode = i.BirdProgramCode))
        THROW 50012, 'Flocks already use this program. Add a new program code for the new target.', 1;
END;
GO

-- One contract in force on a farm at a time. A contract with flocks keeps its farm, its grower and the days those flocks were placed.
CREATE TRIGGER flk.TR_GrowerContract_Rules
ON flk.GrowerContract
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.GrowerContract AS c
                 ON c.FarmID = i.FarmID
                AND c.GrowerContractID <> i.GrowerContractID
                AND c.StartDate <= i.EndDate
                AND i.StartDate <= c.EndDate)
        THROW 50020, 'The farm already has a contract in force for some of those dates.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN deleted AS d ON d.GrowerContractID = i.GrowerContractID
               WHERE (i.FarmID <> d.FarmID OR i.GrowerID <> d.GrowerID)
                 AND EXISTS (SELECT 1 FROM flk.Flock AS f WHERE f.GrowerContractID = i.GrowerContractID))
        THROW 50021, 'Flocks already use this contract. A new grower or farm needs a new contract.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.Flock AS f ON f.GrowerContractID = i.GrowerContractID
               JOIN (SELECT t.FlockID, MIN(t.TicketDate) AS PlacedDate
                     FROM flk.ChickTicket AS t
                     GROUP BY t.FlockID) AS p ON p.FlockID = f.FlockID
               WHERE p.PlacedDate NOT BETWEEN i.StartDate AND i.EndDate)
        THROW 50022, 'Those dates would leave out a day a flock was placed under this contract.', 1;
END;
GO

-- Flock rules: closed is final, planned numbers hold, contract in force on the placed date, one flock in a house at a time.
CREATE TRIGGER flk.TR_Flock_Rules
ON flk.Flock
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1 FROM deleted AS d
               WHERE d.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR d.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Flock: the flock is closed. Nothing about a closed flock changes.', 1;
    IF NOT EXISTS (SELECT 1 FROM inserted) RETURN;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN deleted AS d ON d.FlockID = i.FlockID
               WHERE i.FlockNo <> d.FlockNo
                  OR (d.FlockStatusCode <> 'Sched'
                      AND (i.PlannedPlaceDate <> d.PlannedPlaceDate OR i.PlannedCatchDate <> d.PlannedCatchDate)))
        THROW 50030, 'The flock number never changes, and the planned dates do not change once the flock is off the schedule.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i

… (the rest is in the original file)
```

## FlockTracking\_v1.0\_DataDictionary.xlsx

[Open the file](output/FlockTracking_v1.0_DataDictionary.xlsx) · Excel workbook, 44 KB

**Sheet: Tables**

| Flock Tracking, version 1.0, 01/22/2026 |   |   |   |   |
|---|---|---|---|---|
| 28 tables in schema flk. A code table's code, and a join table's pair, is both its primary key and its natural key. |   |   |   |   |
| Table | Definition | Type | Primary key | Natural key |
| FlockStatus | Where a flock stands, from the schedule to closeout. | Code | FlockStatusCode | FlockStatusCode |
| BirdProgram | Size of bird a flock is grown for, with its target weight and age. | Code | BirdProgramCode | BirdProgramCode |
| FeedType | Kind of feed hauled to a bin. | Code | FeedTypeCode | FeedTypeCode |
| BirdStrain | Genetic strain of the chicks on a chick ticket. | Code | BirdStrainCode | BirdStrainCode |
| VisitType | Reason for a service visit, the Type of visit boxes on the LP-14. | Code | VisitTypeCode | VisitTypeCode |
| LitterScore | Litter condition scale printed at the bottom of the LP-14. | Code | LitterScoreCode | LitterScoreCode |
| VentilationType | How a house is ventilated. | Code | VentilationTypeCode | VentilationTypeCode |
| Complex | One of the three live production complexes. Each has one hatchery, one feed mill and one plant, all called by the complex code. | Master | ComplexID | ComplexCode |
| Grower | Whoever signs the grower contract, a person or an LLC. A grower can have more than one farm. | Master | GrowerID | GrowerNo |
| ServiceTech | Anyone who makes service visits. Most are field techs. A supervisor who covers visits needs a row too. | Master | ServiceTechID | EmployeeNo |
| Farm | A place with poultry houses on it. The farm number stays with the place when it sells. | Master | FarmID | FarmNo |
| GrowerContract | Contract that ties one grower to one farm for a span of dates. A sale or a renewal is a new row, and the old one is kept. | Master | GrowerContractID | ContractNo |
| House | A poultry house. Houses are numbered from 1 on each farm, so a house number means nothing without the farm. | Master | HouseID | FarmID, HouseNo |
| FeedBin | A feed bin on a farm. Most feed one house. Some on older farms sit between two houses and feed both. | Master | FeedBinID | FarmID, BinLabel |
| FeedBinHouse | Which houses a bin feeds. Bin 2/3 at farm 1109 has two rows, one for House 2 and one for House 3. | Join | FeedBinID, HouseID | FeedBinID, HouseID |
| CatchCrew | A crew that catches and loads birds. | Master | CatchCrewID | CrewCode |
| Flock | The birds placed on a farm together and settled together. Farm and grower come from the contract. Real place and catch dates come from the chick tickets and loads. | Transaction | FlockID | FlockNo |
| FlockHouse | A house a flock is in, with the head planned for it. Head placed, dead and sold by house all hang off this row. | Transaction | FlockHouseID | FlockID, HouseID |
| ChickTicket | One truckload of chicks from one hatchery to one flock on one day. | Transaction | ChickTicketID | HatcheryComplexID, TicketNo |
| ChickTicketHouse | Head off one chick ticket put in one house. A house filled off two tickets has two rows, and head placed is the sum. | Transaction | ChickTicketHouseID | ChickTicketID, FlockHouseID |
| FeedTicket | One feed truck from one mill to one flock, or one pickup of leftover feed from one flock. | Transaction | FeedTicketID | MillComplexID, TicketNo, TicketDate |
| FeedTicketDrop | One drop on a feed ticket: one bin, one feed type and the pounds. The same bin can be on a ticket twice. | Transaction | FeedTicketDropID | FeedTicketID, DropNo |
| MortalityCount | Dead and culled birds in one house on one day, off the house card on the back of the LP-14. | Transaction | MortalityCountID | FlockHouseID, MortalityDate |
| ServiceVisit | One visit to one flock by one tech, the front of one LP-14. A second sheet for a ten-house farm is the same visit. | Transaction | ServiceVisitID | FlockID, ArrivedAt |
| HouseReading | Readings taken in one house on one visit, one line of the LP-14 house readings. | Transaction | HouseReadingID | ServiceVisitID, FlockHouseID |
| FollowUpItem | Something that needs doing, written up on a visit. Any number to a visit, each for one house or the whole farm. | Transaction | FollowUpItemID | ServiceVisitID, ItemNo |
| LiveHaulLoad | One trailer of birds from one flock to one plant, caught by one crew, with the plant scale and plant numbers. | Transaction | LiveHaulLoadID | PlantComplexID, TicketNo, LoadDate |
| LiveHaulLoadHouse | Head caught out of one house for one load, off the catch sheet. | Transaction | LiveHaulLoadHouseID | LiveHaulLoadID, FlockHouseID |

**Sheet: Columns**

| Flock Tracking, version 1.0, 01/22/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Audit columns are the same on every table except code tables and are listed once, at the bottom. Where a blank is allowed the definition says why. |   |   |   |   |   |   |   |
| Table | Column | Definition | Data type | Null allowed | Key | References | Allowed values or example |
| FlockStatus | FlockStatusCode | Status code, same codes the trackers use. | varchar(10) | No | PK |   | Sched, Growing, Catching, Sold, Closed, Cancelled |
| FlockStatus | Description | What the status means. | nvarchar(80) | No |   |   | On the schedule, no chicks yet |
| FlockStatus | IsActive | 1 while the code is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| BirdProgram | BirdProgramCode | Program code. | varchar(4) | No | PK |   | SB, TP, BB |
| BirdProgram | Description | Program name. | nvarchar(80) | No |   |   | Small bird |
| BirdProgram | TargetWeightLb | Target live weight at catch, pounds a bird. Fixed once a flock has used the program; a new target is a new code. | decimal(4,2) | No |   |   | 6.25 |
| BirdProgram | TargetAgeDays | Target age at catch, in days. Fixed once a flock has used the program. | smallint | No |   |   | 47 |
| BirdProgram | IsActive | 1 while the code is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| FeedType | FeedTypeCode | Feed code printed on the mill ticket. | varchar(2) | No | PK |   | S, G, F, W |
| FeedType | Description | Feed name. | nvarchar(80) | No |   |   | Starter crumble |
| FeedType | FeedingOrder | Order the feeds are fed in, which is the order the closeout lists them. | tinyint | No | UQ |   | 1 = Starter, 4 = Withdrawal |
| FeedType | IsActive | 1 while the code is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| BirdStrain | BirdStrainCode | Strain code printed on the chick ticket. | varchar(5) | No | PK |   | R708, C500, R308 |
| BirdStrain | Description | Strain name. | nvarchar(80) | No |   |   | Ross 708 |
| BirdStrain | IsActive | 1 while the code is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| VisitType | VisitTypeCode | Visit type code. | varchar(2) | No | PK |   | P, W, C, F |
| VisitType | Description | Visit type name. | nvarchar(80) | No |   |   | Pre-placement |
| VisitType | IsActive | 1 while the code is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| LitterScore | LitterScoreCode | Litter score, 1 is best. | varchar(1) | No | PK |   | 1, 2, 3, 4, 5 |
| LitterScore | Description | What the score means. | nvarchar(80) | No |   |   | Dry, loose |
| LitterScore | IsActive | 1 while the code is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| VentilationType | VentilationTypeCode | Ventilation code. | varchar(2) | No | PK |   | TV, CC |
| VentilationType | Description | Ventilation name. | nvarchar(80) | No |   |   | Tunnel |
| VentilationType | IsActive | 1 while the code is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| Complex | ComplexID | Row number for the complex. | int IDENTITY(1,1) | No | PK |   | Assigned by SQL Server |
| Complex | ComplexCode | Complex code. The hatchery, mill and plant go by the same code. | varchar(3) | No | UQ |   | NET, OKO, RSV |
| Complex | ComplexName | Complex name. | nvarchar(40) | No |   |   | Nettleton |
| Complex | FlockPrefix | Letter that starts the flock numbers for this complex. | varchar(1) | No | UQ |   | N, K (Okolona), R |
| Complex | IsActive | 1 while the complex is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| Grower | GrowerID | Row number for the grower. | int IDENTITY(1,1) | No | PK |   | Assigned by SQL Server |
| Grower | GrowerNo | Six-digit grower number. Same number as the vendor number in AP. | varchar(6) | No | UQ |   | 204233 |
| Grower | GrowerName | Name on the contract. | nvarchar(80) | No |   |   | Evergreen Road Farms LLC |
| Grower | ContactName | Person to call. Can be blank: Not in the trackers. AP fills it in after the load. | nvarchar(60) | Yes |   |   |   |
| Grower | MailingAddress | Mailing street address or box. Can be blank: Not in the trackers. AP fills it in after the load. | nvarchar(100) | Yes |   |   |   |
| Grower | MailingCity | Mailing city. Can be blank: Not in the trackers. AP fills it in after the load. | nvarchar(40) | Yes |   |   |   |
| Grower | MailingStateCode | Mailing state. Can be blank: Not in the trackers. AP fills it in after the load. | varchar(2) | Yes |   |   | MS |
| Grower | MailingZipCode | Mailing ZIP code. Can be blank: Not in the trackers. AP fills it in after the load. | varchar(10) | Yes |   |   | 38858 |
| Grower | Phone | Grower phone number. | varchar(20) | No |   |   | 662-555-0161 |
| Grower | Email | Grower e-mail address. Can be blank: Not in the trackers. AP fills it in after the load. Some growers may not have one. | nvarchar(100) | Yes |   |   |   |
| Grower | IsActive | 1 while the grower is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| ServiceTech | ServiceTechID | Row number for the tech. | int IDENTITY(1,1) | No | PK |   | Assigned by SQL Server |
| ServiceTech | EmployeeNo | HR employee number. | varchar(10) | No | UQ |   | From HR |
| ServiceTech | FirstName | First name. | nvarchar(40) | No |   |   | Jorge |
| ServiceTech | LastName | Last name. | nvarchar(40) | No |   |   | Arnold |
| ServiceTech | Phone | Tech phone number. Can be blank: Not in the trackers. Filled in from the HR list, or after the load. | varchar(20) | Yes |   |   | 662-555-0100 |
| ServiceTech | ComplexID | Complex the tech works out of. | int | No | FK | Complex.ComplexID | NET |
| ServiceTech | IsActive | 1 while the tech is in use. Set to 0 instead of deleting the row. | bit | No |   |   | 0 or 1 |
| Farm | FarmID | Row number for the farm. | int IDENTITY(1,1) | No | PK |   | Assigned by SQL Server |
| Farm | FarmNo | Four-digit farm number. No two farms in the company share one. | varchar(4) | No | UQ |   | 1131 |
| Farm | FarmName | Farm name. | nvarchar(60) | No |   |   | Evergreen |
| Farm | ComplexID | Complex the farm belongs to. Never changes. | int | No | FK | Complex.ComplexID | NET |
| Farm | ServiceTechID | Tech assigned to the farm now. No history is kept; each visit says who went. | int | No | FK | ServiceTech.ServiceTechID | Jorge Arnold |
| Farm | RoadAddress | Road address of the farm. | nvarchar(100) | No |   |   | 1742 Evergreen Rd |
| Farm | Town | Town in the road address. | nvarchar(40) | No |   |   | Nettleton |
| Farm | County | County the farm is in. | nvarchar(40) | No |   |   | Itawamba |
| Farm | StateCode | State the farm is in. | varchar(2) | No |   |   | MS, AL |
| Farm | ZipCode | ZIP code of the road address. | varchar(10) | No |   |   | 38858 |

… (125 more rows in the original file)

**Sheet: Rules**

| Flock Tracking, version 1.0, 01/22/2026 |   |   |   |   |
|---|---|---|---|---|
| How each rule from the sessions is held. "Application" means the screens, the overnight loads or the reports have to do it. |   |   |   |   |
| No. | Rule in plain words | Tables involved | How enforced | Where |
|   | Farms, growers and contracts |   |   |   |
| 1 | A farm belongs to one complex for good, and keeps its number when it sells. | Farm, Complex | Trigger | FK\_Farm\_Complex, TR\_Farm\_Fixed |
| 2 | No two farms in the company share a number. Farm numbers are four digits and grower numbers are six. | Farm, Grower | Unique, Check | UQ\_Farm\_FarmNo, UQ\_Grower\_GrowerNo, CK\_Farm\_FarmNo, CK\_Grower\_GrowerNo |
| 3 | A contract ties one grower to one farm. A sale or renewal is a new contract with a new number, and the old one stays. | GrowerContract | Unique, Trigger | UQ\_GrowerContract\_ContractNo. TR\_GrowerContract\_Rules stops a contract with flocks from changing grower or farm. |
| 4 | Only one contract is in force on a farm at a time. | GrowerContract | Trigger | TR\_GrowerContract\_Rules stops overlapping dates on a farm. |
| 5 | A flock goes with the contract in force on the day the birds are placed, and stays with it. | Flock, GrowerContract, ChickTicket | Key, Trigger | FK\_Flock\_GrowerContract holds the contract. Triggers on Flock, ChickTicket and GrowerContract check it against the first chick ticket date. While a flock is only scheduled the contract can still be changed. |
| 6 | Each farm has one service tech, the current one. No history. | Farm, ServiceTech | Key | FK\_Farm\_ServiceTech |
| 7 | Master and code rows are never deleted. They are made inactive. | All master and code tables | Key, Application | No cascading deletes, so a row in use cannot be deleted. The application offers no delete for these tables. A contract is made inactive by its end date. |
|   | Houses and bins |   |   |   |
| 8 | Houses are numbered from 1 on each farm. | House | Unique, Check, Trigger | UQ\_House\_FarmID\_HouseNo, CK\_House\_HouseNo. TR\_House\_Fixed keeps a house from moving to another farm or number. |
| 9 | A house can be out of service and keeps its history. | House | Application | IsInService = 0. The application leaves it off new schedules. Not a trigger, because the old flocks in 1136 House 5 have to load. |
| 10 | A bin label is only good on its farm. A bin can feed one house or two, all on its own farm. | FeedBin, FeedBinHouse | Unique, Trigger | UQ\_FeedBin\_FarmID\_BinLabel, TR\_FeedBinHouse\_SameFarm, TR\_FeedBin\_Fixed |
| 11 | Every house draws from two bins. | FeedBinHouse | Application | Warning on the house screen. Not forced, since bins get set up one at a time. |
|   | Flocks and the schedule |   |   |   |
| 12 | A flock number is complex letter, two-digit year and four-digit sequence. It is never reused. | Flock, Complex | Unique, Check, Trigger | UQ\_Flock\_FlockNo, CK\_Flock\_FlockNo, TR\_Flock\_Rules (letter matches the complex). The application hands out the next number. Cancelled flocks keep theirs. |
| 13 | All houses in a flock are on the farm the contract covers. | Flock, FlockHouse, House, GrowerContract | Trigger | TR\_Flock\_Rules, TR\_FlockHouse\_Rules |
| 14 | A house has only one flock in it at a time. A farm can run two flocks in different houses. | Flock, FlockHouse | Unique, Trigger | UQ\_FlockHouse\_FlockID\_HouseID. Triggers stop a flock from going to Growing or Catching while another Growing or Catching flock has the same house. The next flock can be on the schedule before the last one is caught. |
| 15 | Planned numbers stay put after the real ones come in. | Flock, FlockHouse | Trigger | TR\_Flock\_Rules, TR\_FlockHouse\_Rules. Planned dates and head only change while the status is Sched. |
| 16 | Target weight and age come from the program, and an old closeout keeps the targets it was grown to. | BirdProgram, Flock | Key, Trigger | FK\_Flock\_BirdProgram. TR\_BirdProgram\_Targets stops a target from changing once a flock has used it. A new target is a new program code. |
| 17 | Status goes Sched, Growing, Catching, Sold, Closed. | Flock, FlockStatus | Key, Application | FK\_Flock\_FlockStatus. The application moves it along. |
| 18 | A flock can be cancelled only before chicks arrive. | Flock, ChickTicket | Trigger | TR\_Flock\_Rules, TR\_ChickTicket\_Rules |
|   | Chicks and feed |   |   |   |
| 19 | Ticket numbers are only good within the hatchery, mill or plant that printed them. | ChickTicket, FeedTicket, LiveHaulLoad, Complex | Unique | UQ\_ChickTicket\_HatcheryComplexID\_TicketNo, UQ\_FeedTicket\_MillComplexID\_TicketNo\_TicketDate, UQ\_LiveHaulLoad\_PlantComplexID\_TicketNo\_LoadDate |
| 20 | Feed and load ticket numbers start over inside the 7 years we keep them, or close to it. Nettleton prints 22,410 feed tickets a year, so five digits last about 4 1/2 years, and 12,740 loads a year last about 7.8. | FeedTicket, LiveHaulLoad | Unique, Trigger | The date is part of the unique key so the second time around can load. TR\_FeedTicket\_Rules and TR\_LiveHaulLoad\_Rules still turn away the same number at the same place within a year. Chick tickets last about 70 years and do not need it. |
| 21 | A chick ticket is one hatchery, one flock, one date and one strain. A flock can take tickets from another complex's hatchery. | ChickTicket | Key | FK\_ChickTicket\_Complex, FK\_ChickTicket\_Flock, FK\_ChickTicket\_BirdStrain |
| 22 | A house can be filled off two tickets. Head placed is the sum. Dead on the truck is already out of it. | ChickTicket, ChickTicketHouse | Unique | UQ\_ChickTicketHouse\_ChickTicketID\_FlockHouseID. Head placed is figured, not stored. |
| 23 | A feed ticket is one mill and one flock, with up to four drops. The same bin can be on it twice. | FeedTicket, FeedTicketDrop | Unique, Check | UQ\_FeedTicketDrop\_FeedTicketID\_DropNo, CK\_FeedTicketDrop\_DropNo |
| 24 | Feed goes to a bin that feeds one of the flock's houses. | FeedTicketDrop, FeedBinHouse, FlockHouse | Trigger | TR\_FeedTicketDrop\_Rules, TR\_FeedTicket\_Rules. This keeps feed at 1140 on the right one of its two flocks. |
| 25 | Feed can be charged to a flock that is still only scheduled. | FeedTicket, Flock | Key | FK\_FeedTicket\_Flock. Nothing ties feed to status except the closed lock. |
| 26 | Leftover feed is picked up on its own ticket. If it goes to another farm, that is a second ticket for the other flock. | FeedTicket, FeedTicketDrop | Check | FeedTicket.IsPickup. CK\_FeedTicketDrop\_FeedLb keeps pounds positive. Net feed is deliveries less pickups. |
|   | Visits and mortality |   |   |   |
| 27 | One visit per flock per LP-14. A flock can have two visits in a day. A second sheet is the same visit. | ServiceVisit | Unique | UQ\_ServiceVisit\_FlockID\_ArrivedAt |
| 28 | One reading per house per visit, and the house has to be in the flock visited. | HouseReading, ServiceVisit, FlockHouse | Unique, Trigger | UQ\_HouseReading\_ServiceVisitID\_FlockHouseID, TR\_HouseReading\_Rules, TR\_ServiceVisit\_Rules |
| 29 | No bird weights on a pre-placement visit. | HouseReading, ServiceVisit | Trigger | TR\_HouseReading\_Rules, TR\_ServiceVisit\_Rules |
| 30 | Humidity and water meter are taken on every new visit. Old visits stay blank. Weights are taken on every visit but pre-placement. | HouseReading | Application | The columns allow a blank for the old visits. The tablet requires them. |
| 31 | Any number of follow-up items on a visit, each for one house or the whole farm. | FollowUpItem | Unique, Trigger | UQ\_FollowUpItem\_ServiceVisitID\_ItemNo. Blank FlockHouseID is the whole farm. TR\_FollowUpItem\_Rules checks the house. |
| 32 | Dead and culled are counted for every house every day, separately. | MortalityCount | Unique, Check | UQ\_MortalityCount\_FlockHouseID\_MortalityDate, CK\_MortalityCount\_Head |
| 33 | Weekly totals from the trackers are marked so nobody reads one as a bad day. | MortalityCount | Check | IsWeeklyTotal = 1, CK\_MortalityCount\_WeeklyTotal. For flocks growing at go-live, daily counts start the day after the last weekly total, or the birds count twice. |
|   | Live haul |   |   |   |
| 34 | A load is one trailer, one flock, one plant and one crew. It can go to another complex's plant. | LiveHaulLoad | Key | FK\_LiveHaulLoad\_Flock, FK\_LiveHaulLoad\_Complex, FK\_LiveHaulLoad\_CatchCrew |
| 35 | Weight is for the whole trailer. Head is by house. | LiveHaulLoad, LiveHaulLoadHouse | Unique, Check | CK\_LiveHaulLoad\_Weights, UQ\_LiveHaulLoadHouse\_LiveHaulLoadID\_FlockHouseID |
| 36 | DOA and condemned stay blank until the plant sends them. Blank is not zero. | LiveHaulLoad | Application | The three columns allow a blank and have no default. A load with any of them blank is on the waiting list. |
| 37 | Crew codes do not repeat between complexes. | CatchCrew | Unique | UQ\_CatchCrew\_CrewCode |
| 38 | Houses on chick tickets and loads belong to the same flock as the ticket. | ChickTicketHouse, LiveHaulLoadHouse, FlockHouse | Trigger | TR\_ChickTicketHouse\_Rules, TR\_LiveHaulLoadHouse\_Rules, TR\_ChickTicket\_Rules, TR\_LiveHaulLoad\_Rules |
|   | Closeout |   |   |   |
| 39 | A flock closes when the plant numbers and the last feed pickup are in. We record who and when. | Flock, LiveHaulLoad | Check, Trigger, Application | CK\_Flock\_Closed, TR\_Flock\_Rules (no load still waiting). Nothing in the data says a feed pickup is still coming, so the closeout screen asks. |
| 40 | After a flock is closed nothing about it changes. | Flock and every table under it | Trigger | TR\_Flock\_Rules, TR\_FlockHouse\_Rules, TR\_ChickTicket\_Rules, TR\_ChickTicketHouse\_Rules, TR\_FeedTicket\_Rules, TR\_FeedTicketDrop\_Rules, TR\_MortalityCount\_Rules, TR\_ServiceVisit\_Rules, TR\_HouseReading\_Rules, TR\_FollowUpItem\_Rules, TR\_LiveHaulLoad\_Rules, TR\_LiveHaulLoadHouse\_Rules. One exception: the … |
| 41 | A closed flock is kept 7 years, then it can go. | Flock and every table under it | Trigger, Application | The closed lock lets go for deletes only, 7 years after ClosedAt. A purge job deletes the lines first and the flock last. |
|   | Every table |   |   |   |
| 42 | A flock has at least one house. A ticket or load has at least one line, and a visit at least one reading. A farm has a house and a contract. | Flock, FlockHouse, the tickets, ServiceVisit, Farm | Application | These are the "one or more" ends on the ERD. SQL Server cannot require a child row, so the save screen and the overnight load do. |
| 43 | Numbers and dates have to make sense: no negative head or pounds, an end after a start, gross over tare. | Most tables | Check | CK\_BirdProgram\_Targets, CK\_Complex\_FlockPrefix, CK\_Farm\_Gate, CK\_GrowerContract\_Dates, CK\_House\_Size, CK\_House\_YearBuilt, CK\_FeedBin\_CapacityLb, CK\_Flock\_PlannedDates, CK\_FlockHouse\_PlannedHead, CK\_FlockHouse\_MeasuredSqFt, CK\_ChickTicket\_DeadOnTruckHead, CK\_ChickTicketHouse\_PlacedHead, … |
|   | Figured for the closeout, not stored |   |   |   |
| 44 | Placed date is the first chick ticket date. Caught is the first and last load date. | ChickTicket, LiveHaulLoad | Application | Report query |
| 45 | Net pounds = gross less tare. Net feed = deliveries less pickups. | LiveHaulLoad, FeedTicket, FeedTicketDrop | Application | Report query |
| 46 | Average weight = net pounds / head sold. Feed conversion = net feed / net pounds. Livability = head sold / head placed. | LiveHaulLoad, LiveHaulLoadHouse, FeedTicketDrop, ChickTicketHouse | Application | Report query |
| 47 | Average age = days from placed date to each load date, weighted by the head on the load. | ChickTicket, LiveHaulLoad, LiveHaulLoadHouse | Application | Report query |
| 48 | Pounds per square foot = net pounds / measured square feet of the houses that took chicks. | LiveHaulLoad, FlockHouse | Application | Report query, using FlockHouse.MeasuredSqFt |

… (1 more rows in the original file)

**Sheet: Source Map**

| Flock Tracking, version 1.0, 01/22/2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Every column on every tab of the Flock Tracker, in tracker order. Built from Nettleton route 4. Okolona and Russellville use the same layout. |   |   |   |   |   |
| Tracker sheet | Sheet column | Tracker heading | Target table | Target column | Conversion note |
| Flocks | A | Flock No | Flock | FlockNo | As is. A "(2)" line is the same flock, so drop the "(2)" and add no second flock row. On a "(2)" line H1 is House 9 and H2 is House 10. Only flocks placed July 1, 2025 or later, plus what is on the schedule. |
| Flocks | B | Status | Flock | FlockStatusCode | Same codes. Load a Closed flock as Sold, load its tickets, counts and visits, then set it to Closed. |
| Flocks | C | Farm | Not carried over |   | Farm comes from the contract. Use it with H1 to H8 to find the house, and to check that the contract is for the same farm. |
| Flocks | D | Farm Name | Not carried over |   | Copy of the Farms tab. Comes over from there. |
| Flocks | E | Grower No | Not carried over |   | Grower comes from the contract. Use it as a check. |
| Flocks | F | Grower | Not carried over |   | Copy of the Farms tab. Comes over from there. |
| Flocks | G | Contract No | Flock | GrowerContractID | Look up GrowerContract by ContractNo. This is what keeps N-25-0597 with Evergreen Road Farms after the sale. |
| Flocks | H | Prog | Flock | BirdProgramCode | Same codes. |
| Flocks | I | Tech | Not carried over |   | Same as Tech on the Farms tab, which fills Farm.ServiceTechID. Who went on each visit comes from the Visits tab. |
| Flocks | J | Hatch | Not carried over |   | Comes off each chick ticket. Four flocks on this route took chicks from two hatcheries (0581, 0615, 0628, 0663) and this column only shows one. |
| Flocks | K | Strain | Not carried over |   | Comes off each chick ticket. Three flocks here have two strains (0581, 0628, 0663) and this column only shows one. |
| Flocks | L | Date Placed | Flock | PlannedPlaceDate | On a Sched line it is already the planned date. On every other line it is the real one, used as the planned one because old flocks have no plan. The real placed date is not stored again: it is the first chick ticket date. |
| Flocks | M to T | H1 to H8 | FlockHouse | PlannedHead | One FlockHouse row for each house with a number in it, HouseID looked up by farm and house ("(2)" lines: add 8 to the column number). On a Sched line it is the planned head. On every other line it is head placed, used as the planned head. Head placed itself comes from the Chicks tab. |
| Flocks | U | Total Head | Not carried over |   | Added up from H1 to H8. |
| Flocks | V | Mort | Not carried over |   | Added up from the Mortality tab. |
| Flocks | W | Catch Start | Flock | PlannedCatchDate | Use the first load date on LiveHaul, not this column: N-25-0756 is catching and has 7 loads but this is still blank. No loads yet: placed date plus the program days. The real first catch date is not stored again. |
| Flocks | X | Catch End | Not carried over |   | Figured: last load date. |
| Flocks | Y | Head Sold | Not carried over |   | Added up from LiveHaul. |
| Flocks | Z | Live Lbs | Not carried over |   | Added up from LiveHaul. |
| Flocks | AA | Feed Lbs | Not carried over |   | Added up from Feed, less pickups. |
| Flocks | AB | Avg Wt | Not carried over |   | Figured: live pounds / head sold. |
| Flocks | AC | Liv % | Not carried over |   | Figured: head sold / head placed. |
| Flocks | AD | FCR | Not carried over |   | Figured: feed pounds / live pounds. |
| Flocks | AE | DOA | Not carried over |   | Added up from LiveHaul. |
| Flocks | AF | Cond Head | Not carried over |   | Added up from LiveHaul. |
| Flocks | AG | Cond Lbs | Not carried over |   | Added up from LiveHaul. |
| Flocks | AH | Closed | Flock | ClosedAt | Date only in the tracker, so the time comes over as 00:00:00. |
| Flocks | AI | Closed By | Flock | ClosedBy | LS becomes L. Scott. Initials in the other two trackers need names. |
| Flocks | AJ | Remarks | Flock | Remarks | As is, except "houses 9 &amp; 10" and "planned head", which the tables already say. |
| Farms | A | Farm | Farm | FarmNo | Number to text. 1131 is on two lines because it has two contracts. It is one farm row. |
| Farms | B | Farm Name | Farm | FarmName | As is. |
| Farms | C | Address | Farm | RoadAddress | As is. |
| Farms | D | Town | Farm | Town | As is. |
| Farms | E | St | Farm | StateCode | As is. |
| Farms | F | Zip | Farm | ZipCode | Number to text. |
| Farms | G | County | Farm | County | As is. |
| Farms | H | Grower No | Grower | GrowerNo | Number to text. One grower row per number; 204118 has two farms. |
| Farms | H | Grower No | GrowerContract | GrowerID | Look up Grower by GrowerNo. |
| Farms | I | Grower | Grower | GrowerName | As is. |
| Farms | J | Phone | Grower | Phone | As is. It is the grower's phone. |
| Farms | K | Contract No | GrowerContract | ContractNo | As is. One contract row per line on this tab, FarmID looked up from Farm. |
| Farms | L | Contract Start | GrowerContract | StartDate | As is. |
| Farms | M | Contract End | GrowerContract | EndDate | As is. |
| Farms | N | Houses | Not carried over |   | Figured: count of the farm's House rows. |
| Farms | O | Tech | Farm | ServiceTechID | Look up ServiceTech. The tracker has "J Arnold"; the tech list needs the full name and HR employee number first. |
| Farms | P | Route | Not carried over |   | Not in the session notes. On this sheet route 4 is simply Jorge's farms, and Farm.ServiceTechID gives that list. Lisa to confirm before the review. |
| Farms | Q | Remarks | Farm | Remarks | As is, except the sale notes on the two 1131 lines, which the two contracts already show. |
| Houses | A | Farm | House | FarmID | Look up Farm by FarmNo. |
| Houses | B | House | House | HouseNo | As is. |
| Houses | C | Width | House | WidthFt | As is. |
| Houses | D | Length | House | LengthFt | As is. |
| Houses | E | Sq Ft | House | MeasuredSqFt | As is. Do not refigure it from width and length: 5 houses here are less (1113 H1 and H4, 1122 H1 and H4, 1149 H2). |
| Houses | E | Sq Ft | FlockHouse | MeasuredSqFt | Same number, copied to each flock that was in the house. |
| Houses | F | Year Built | House | YearBuilt | As is. |
| Houses | G | Vent | House | VentilationTypeCode | Same codes. |
| Houses | H | Bins | FeedBin | BinLabel | Split at the comma, not at the slash. One bin row for each label on a farm. "2/3" at 1109 is on two lines but is one bin. |
| Houses | H | Bins | FeedBinHouse | FeedBinID, HouseID | One row for each bin and house pair. Bin 2/3 gets two, House 2 and House 3. |

… (74 more rows in the original file)

**Sheet: Volumes**

| Flock Tracking, version 1.0, 01/22/2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Counts from Live Production 2025 volumes (G. Long, 1/12/26), taking 2025 as a normal year and 7 years kept. MB = rows x row bytes x 1.5 / 1,048,576. |   |   |   |   |   |   |
| Table | Rows per year or standing count | Rows at full retention | Average row bytes | MB at full retention | How the count was figured | How the row bytes were figured |
| FlockStatus | 6 | 6 | 96 | 0.0008 | Standing count. Rows the create script loads. | 1 fixed + 85 variable at half length + 10 overhead |
| BirdProgram | 3 | 3 | 100 | 0.0004 | Standing count. Rows the create script loads. | 8 fixed + 82 variable at half length + 10 overhead |
| FeedType | 4 | 4 | 93 | 0.0005 | Standing count. Rows the create script loads. | 2 fixed + 81 variable at half length + 10 overhead |
| BirdStrain | 3 | 3 | 94 | 0.0004 | Standing count. Rows the create script loads. | 1 fixed + 82.5 variable at half length + 10 overhead |
| VisitType | 4 | 4 | 92 | 0.0005 | Standing count. Rows the create script loads. | 1 fixed + 81 variable at half length + 10 overhead |
| LitterScore | 5 | 5 | 92 | 0.0007 | Standing count. Rows the create script loads. | 1 fixed + 80.5 variable at half length + 10 overhead |
| VentilationType | 2 | 2 | 92 | 0.0003 | Standing count. Rows the create script loads. | 1 fixed + 81 variable at half length + 10 overhead |
| Complex | 3 | 3 | 189 | 0.0008 | Standing count. | 17 fixed + 162 variable at half length + 10 overhead |
| Grower | 352 | 352 | 546 | 0.2749 | Standing count. Growers under contract 12/31/25. | 17 fixed + 519 variable at half length + 10 overhead |
| ServiceTech | 26 | 26 | 246 | 0.0091 | Standing count. A supervisor who covers visits adds a row or two. | 21 fixed + 215 variable at half length + 10 overhead |
| Farm | 390 | 390 | 613 | 0.342 | Standing count. | 35 fixed + 568 variable at half length + 10 overhead |
| GrowerContract | 390 | 810 | 165 | 0.1912 | Standing count, one in force per farm. 60 new or renewed a year (24 + 17 + 19) and old ones are kept, so full retention adds 60 x 7. | 30 fixed + 125 variable at half length + 10 overhead |
| House | 1968 | 1968 | 170 | 0.4786 | Standing count of houses in service. Houses out of service add a few. | 39 fixed + 121 variable at half length + 10 overhead |
| FeedBin | 3892 | 3892 | 158 | 0.8797 | Standing count. | 25 fixed + 122.5 variable at half length + 10 overhead |
| FeedBinHouse | 3936 | 3936 | 150 | 0.8446 | Standing count. Every house draws from two bins. Same as 3,892 bins plus 44 shared ones counted twice. | 20 fixed + 120 variable at half length + 10 overhead |
| CatchCrew | 15 | 15 | 211 | 0.0045 | Standing count. | 18 fixed + 182.5 variable at half length + 10 overhead |
| Flock | 2222 | 15554 | 434 | 9.6566 | Flocks placed. Cancelled flocks add a few. | 32 fixed + 391.5 variable at half length + 10 overhead |
| FlockHouse | 10608 | 74256 | 163 | 17.3145 | Houses in service x turns, by complex: 744 x 5.5, 504 x 6.5, 720 x 4.5. | 33 fixed + 120 variable at half length + 10 overhead |
| ChickTicket | 3491 | 24437 | 179 | 6.2574 | Chick tickets. | 31 fixed + 137.5 variable at half length + 10 overhead |
| ChickTicketHouse | 11138 | 77966 | 158 | 17.6219 | House placements x 1.05. 5% of houses come off two tickets. | 28 fixed + 120 variable at half length + 10 overhead |
| FeedTicket | 57100 | 399700 | 173 | 98.9172 | Feed tickets, deliveries and pickups. | 28 fixed + 135 variable at half length + 10 overhead |
| FeedTicketDrop | 142750 | 999250 | 160 | 228.71 | Feed tickets x 2.5 drops. | 29 fixed + 121 variable at half length + 10 overhead |
| MortalityCount | 511212 | 3578484 | 162 | 829.288 | House placements x days in the house, by complex: 4,092 x 47, 3,276 x 38, 3,240 x 60. One row per house per day. | 32 fixed + 120 variable at half length + 10 overhead |
| ServiceVisit | 18264 | 127848 | 567 | 103.698 | Flocks x visits per flock, by complex: 847 x 8, 754 x 7, 621 x 10. | 36 fixed + 521 variable at half length + 10 overhead |
| HouseReading | 88068 | 616476 | 380 | 335.113 | House placements x visits per flock, by complex: 4,092 x 8, 3,276 x 7, 3,240 x 10. Every house gets a reading each visit. | 49 fixed + 320.5 variable at half length + 10 overhead |
| FollowUpItem | 27396 | 191772 | 361 | 99.0339 | Visits x 1.5 items. | 31 fixed + 320 variable at half length + 10 overhead |
| LiveHaulLoad | 32340 | 226380 | 396 | 128.24 | Live haul loads. | 51 fixed + 335 variable at half length + 10 overhead |
| LiveHaulLoadHouse | 40425 | 282975 | 158 | 63.9582 | Loads x 1.25 houses. | 28 fixed + 120 variable at half length + 10 overhead |
| Total |   | 6626517 |   | 1940.84 | About 2 GB for the whole database at full retention. No table comes near 100 million rows, so every key is int. | nvarchar counts 2 bytes a character. Audit columns are in the count on every table but code tables. |

## FlockTracking\_v1.0\_ERD.pdf

[Open the file](output/FlockTracking_v1.0_ERD.pdf) · PDF, 61 KB

```
Flock Tracking: entity relationship diagram
Version 1.0, 01/22/2026
Coonewah Foods. SQL Server 2022, schema flk. Physical model, page 1 of 1
Grower
PK
GrowerID
int identity
NK
GrowerNo
varchar(6)
GrowerName
nvarchar(80)
ContactName
nvarchar(60) null
MailingAddress
nvarchar(100) null
MailingCity
nvarchar(40) null
MailingStateCode
varchar(2) null
MailingZipCode
varchar(10) null
Phone
varchar(20)
Email
nvarchar(100) null
IsActive
bit
ServiceTech
PK
ServiceTechID
int identity
NK
EmployeeNo
varchar(10)
FirstName
nvarchar(40)
LastName
nvarchar(40)
Phone
varchar(20) null
FK
ComplexID
int
IsActive
bit
Complex
PK
ComplexID
int identity
NK
ComplexCode
varchar(3)
ComplexName
nvarchar(40)
FlockPrefix
varchar(1)
IsActive
bit
CatchCrew
PK
CatchCrewID
int identity
NK
CrewCode
varchar(5)
CrewName
nvarchar(60)
IsContract
bit
IsActive
bit
GrowerContract
PK
GrowerContractID
int identity
NK
ContractNo
varchar(10)
FK
GrowerID
int
FK
FarmID
int
StartDate
date
EndDate
date
Farm
PK
FarmID
int identity
NK
FarmNo
varchar(4)
FarmName
nvarchar(60)
FK
ComplexID
int
FK
ServiceTechID
int
RoadAddress
nvarchar(100)
Town
nvarchar(40)
County
nvarchar(40)
StateCode
varchar(2)
ZipCode
varchar(10)
GateLatitude
decimal(9,6) null
GateLongitude
decimal(9,6) null
Remarks
nvarchar(200) null
IsActive
bit
House
PK
HouseID
int identity
FK NK
FarmID
int
NK
HouseNo
tinyint
WidthFt
decimal(5,1)
LengthFt
decimal(5,1)
MeasuredSqFt
decimal(8,1)
YearBuilt
smallint
FK
VentilationTypeCode
varchar(2)
IsInService
bit
VentilationType
PK NK
VentilationTypeCode
varchar(2)
Description
nvarchar(80)
IsActive
bit
BirdProgram
PK NK
BirdProgramCode
varchar(4)
Description
nvarchar(80)
TargetWeightLb
decimal(4,2)
TargetAgeDays
smallint
IsActive
bit
Flock
PK
FlockID
int identity
NK
FlockNo
varchar(9)
FK
GrowerContractID
int
FK
BirdProgramCode
varchar(4)
FK
FlockStatusCode
varchar(10)
PlannedPlaceDate
date
PlannedCatchDate
date
ClosedBy
nvarchar(60) null
ClosedAt
datetime2(0) null
Remarks
nvarchar(200) null
FlockStatus
PK NK
FlockStatusCode
varchar(10)
Description
nvarchar(80)
IsActive
bit
FlockHouse
PK
FlockHouseID
int identity
FK NK
FlockID
int
FK NK
HouseID
int
PlannedHead
int
MeasuredSqFt
decimal(8,1)
FeedBin
PK
FeedBinID
int identity
FK NK
FarmID
int
NK
BinLabel
varchar(5)
CapacityLb
int null
IsActive
bit
FeedBinHouse
PK FK
FeedBinID
int
PK FK
HouseID
int
ChickTicket
PK
ChickTicketID
int identity
FK NK
HatcheryComplexID
int
NK
TicketNo
varchar(10)
TicketDate
date
FK
FlockID
int
FK
BirdStrainCode
varchar(5)
TruckNo
varchar(10) null
DriverNo
varchar(10) null
DeadOnTruckHead
int
FeedTicket
PK
FeedTicketID
int identity
FK NK
MillComplexID
int
NK
TicketNo
varchar(10)
NK
TicketDate
date
FK
FlockID
int
IsPickup
bit
TruckNo
varchar(10)
DriverNo
varchar(10)
ServiceVisit
PK
ServiceVisitID
int identity
FK NK
FlockID
int
FK
ServiceTechID
int
FK
VisitTypeCode
varchar(2)
NK
ArrivedAt
datetime2(0)
DepartedAt
datetime2(0) null
Comments
nvarchar(400) null
LiveHaulLoad
PK
LiveHaulLoadID
int identity
FK NK
PlantComplexID
int
NK
TicketNo
varchar(10)
NK
LoadDate
date
FK
FlockID
int
FK
CatchCrewID
int
TruckNo
varchar(10)
TrailerNo
varchar(10)
GrossLb
int
TareLb
int
DoaHead
int null
CondemnedHead
int null
CondemnedLb
int null
Remarks
nvarchar(200) null
ChickTicketHouse
PK
ChickTicketHouseID
int identity
FK NK
ChickTicketID
int
FK NK
FlockHouseID
int
PlacedHead
int
FeedTicketDrop
PK
FeedTicketDropID
int identity
FK NK
FeedTicketID
int
NK
DropNo
tinyint
FK
FeedBinID
int
FK
FeedTypeCode
varchar(2)
FeedLb
int
MortalityCount
PK
MortalityCountID
int identity
FK NK
FlockHouseID
int
NK
MortalityDate
date
DeadHead
int
CulledHead
int
IsWeeklyTotal
bit
HouseReading
PK
HouseReadingID
int identity
FK NK
ServiceVisitID
int
FK NK
FlockHouseID
int
TemperatureF
decimal(4,1)
HumidityPct
decimal(4,1) null
AmmoniaPpm
decimal(5,1)
FK
LitterScoreCode
varchar(1)
AverageWeightLb
decimal(4,2) null
WaterMeterGal
decimal(9,0) null
Remarks
nvarchar(200) null
FollowUpItem
PK
FollowUpItemID
int identity
FK NK
ServiceVisitID
int
NK
ItemNo
tinyint
FK
FlockHouseID
int null
ItemText
nvarchar(200)
DueDate
date
DoneDate
date null
LiveHaulLoadHouse
PK
LiveHaulLoadHouseID
int identity
FK NK
LiveHaulLoadID
int
FK NK
FlockHouseID
int
CaughtHead
int
BirdStrain
PK NK
BirdStrainCode
varchar(5)
Description
nvarchar(80)
IsActive
bit
FeedType
PK NK
FeedTypeCode
varchar(2)
Description
nvarchar(80)
FeedingOrder
tinyint
IsActive
bit
VisitType
PK NK
VisitTypeCode
varchar(2)
Description
nvarchar(80)
IsActive
bit
LitterScore
PK NK
LitterScoreCode
varchar(1)
Description
nvarchar(80)
IsActive
bit
How to read it
exactly one
zero or one
one or more
zero or more
Code table
Master or join table
Transaction table
PK primary key, FK foreign key,
NK natural key (unique constraint)
null: a blank is allowed
Audit columns are left off. Every table but
the code tables has CreatedBy, CreatedAt,
ModifiedBy and ModifiedAt.
"One or more" at the many end is held by
the application, not by a constraint.
```
