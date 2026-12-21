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
               JOIN flk.GrowerContract AS c ON c.GrowerContractID = i.GrowerContractID
               JOIN flk.Farm           AS m ON m.FarmID    = c.FarmID
               JOIN flk.Complex        AS x ON x.ComplexID = m.ComplexID
               WHERE LEFT(i.FlockNo, 1) <> x.FlockPrefix)
        THROW 50031, 'The flock number has the wrong letter for the farm''s complex.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.GrowerContract AS c  ON c.GrowerContractID = i.GrowerContractID
               JOIN flk.FlockHouse     AS fh ON fh.FlockID = i.FlockID
               JOIN flk.House          AS h  ON h.HouseID  = fh.HouseID
               WHERE h.FarmID <> c.FarmID)
        THROW 50032, 'The contract is for a different farm than the flock''s houses.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.Flock          AS f ON f.FlockID = i.FlockID
               JOIN flk.GrowerContract AS c ON c.GrowerContractID = f.GrowerContractID
               CROSS APPLY (SELECT MIN(t.TicketDate) AS PlacedDate
                            FROM flk.ChickTicket AS t WHERE t.FlockID = f.FlockID) AS p
               WHERE p.PlacedDate NOT BETWEEN c.StartDate AND c.EndDate)
        THROW 50033, 'The contract was not in force on the day the birds were placed.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               WHERE i.FlockStatusCode = 'Cancelled'
                 AND EXISTS (SELECT 1 FROM flk.ChickTicket AS t WHERE t.FlockID = i.FlockID))
        THROW 50034, 'A flock can only be cancelled before chicks arrive.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.LiveHaulLoad AS l ON l.FlockID = i.FlockID
               WHERE i.FlockStatusCode = 'Closed'
                 AND (l.DoaHead IS NULL OR l.CondemnedHead IS NULL OR l.CondemnedLb IS NULL))
        THROW 50035, 'The flock still has loads waiting on plant numbers.', 1;
    IF EXISTS (SELECT 1 FROM flk.FlockHouse AS a
               JOIN flk.Flock      AS fa ON fa.FlockID = a.FlockID AND fa.FlockStatusCode IN ('Growing', 'Catching')
               JOIN flk.FlockHouse AS b  ON b.HouseID  = a.HouseID AND b.FlockID <> a.FlockID
               JOIN flk.Flock      AS fb ON fb.FlockID = b.FlockID AND fb.FlockStatusCode IN ('Growing', 'Catching')
               WHERE a.FlockID IN (SELECT FlockID FROM inserted))
        THROW 50036, 'Another flock is still in one of those houses.', 1;
END;
GO

-- Houses in a flock: same farm as the contract, one flock at a time, planned head and measured square feet hold once chicks come.
CREATE TRIGGER flk.TR_FlockHouse_Rules
ON flk.FlockHouse
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT FlockID FROM inserted UNION SELECT FlockID FROM deleted) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Flock house: the flock is closed. Nothing about a closed flock changes.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.Flock          AS f ON f.FlockID = i.FlockID
               JOIN flk.GrowerContract AS c ON c.GrowerContractID = f.GrowerContractID
               JOIN flk.House          AS h ON h.HouseID = i.HouseID
               WHERE h.FarmID <> c.FarmID)
        THROW 50032, 'The house is not on the flock''s farm.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN deleted   AS d ON d.FlockHouseID = i.FlockHouseID
               JOIN flk.Flock AS f ON f.FlockID = d.FlockID
               WHERE i.FlockID <> d.FlockID OR i.HouseID <> d.HouseID
                  OR (f.FlockStatusCode <> 'Sched'
                      AND (i.PlannedHead <> d.PlannedHead OR i.MeasuredSqFt <> d.MeasuredSqFt)))
        THROW 50030, 'Planned head and square feet do not change once the flock is off the schedule. To change the house, remove the row and add another.', 1;
    IF EXISTS (SELECT 1 FROM flk.FlockHouse AS a
               JOIN flk.Flock      AS fa ON fa.FlockID = a.FlockID AND fa.FlockStatusCode IN ('Growing', 'Catching')
               JOIN flk.FlockHouse AS b  ON b.HouseID  = a.HouseID AND b.FlockID <> a.FlockID
               JOIN flk.Flock      AS fb ON fb.FlockID = b.FlockID AND fb.FlockStatusCode IN ('Growing', 'Catching')
               WHERE a.FlockID IN (SELECT FlockID FROM inserted))
        THROW 50036, 'Another flock is still in one of those houses.', 1;
END;
GO

-- Chick tickets: closed lock, no chicks on a cancelled flock, contract in force on the placed date, lines match the flock.
CREATE TRIGGER flk.TR_ChickTicket_Rules
ON flk.ChickTicket
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT FlockID FROM inserted UNION SELECT FlockID FROM deleted) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Chick ticket: the flock is closed. Nothing about a closed flock changes.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.Flock AS f ON f.FlockID = i.FlockID
               WHERE f.FlockStatusCode = 'Cancelled')
        THROW 50034, 'The flock is cancelled. It cannot take chicks.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.Flock          AS f ON f.FlockID = i.FlockID
               JOIN flk.GrowerContract AS c ON c.GrowerContractID = f.GrowerContractID
               CROSS APPLY (SELECT MIN(t.TicketDate) AS PlacedDate
                            FROM flk.ChickTicket AS t WHERE t.FlockID = f.FlockID) AS p
               WHERE p.PlacedDate NOT BETWEEN c.StartDate AND c.EndDate)
        THROW 50033, 'The contract was not in force on the day the birds were placed.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.ChickTicketHouse AS l  ON l.ChickTicketID = i.ChickTicketID
               JOIN flk.FlockHouse       AS fh ON fh.FlockHouseID = l.FlockHouseID
               WHERE fh.FlockID <> i.FlockID)
        THROW 50040, 'The ticket has houses from another flock.', 1;
END;
GO

-- Chick ticket line: closed lock, and the house belongs to the same flock.
CREATE TRIGGER flk.TR_ChickTicketHouse_Rules
ON flk.ChickTicketHouse
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT p.FlockID
                     FROM (SELECT ChickTicketID FROM inserted UNION SELECT ChickTicketID FROM deleted) AS k
                     JOIN flk.ChickTicket AS p ON p.ChickTicketID = k.ChickTicketID) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Chick ticket line: the flock is closed. Nothing about a closed flock changes.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.ChickTicket AS p ON p.ChickTicketID = i.ChickTicketID
               JOIN flk.FlockHouse AS fh ON fh.FlockHouseID = i.FlockHouseID
               WHERE fh.FlockID <> p.FlockID)
        THROW 50040, 'Chick ticket line: the house is not in that flock.', 1;
END;
GO

-- Feed tickets: closed lock, ticket number not used twice in a year, bins match the flock.
CREATE TRIGGER flk.TR_FeedTicket_Rules
ON flk.FeedTicket
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT FlockID FROM inserted UNION SELECT FlockID FROM deleted) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Feed ticket: the flock is closed. Nothing about a closed flock changes.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.FeedTicket AS t
                 ON t.MillComplexID = i.MillComplexID
                AND t.TicketNo = i.TicketNo
                AND t.FeedTicketID <> i.FeedTicketID
                AND ABS(DATEDIFF(DAY, t.TicketDate, i.TicketDate)) < 365)
        THROW 50041, 'That feed ticket number was already used there within a year.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS t
               JOIN flk.FeedTicketDrop AS dr ON dr.FeedTicketID = t.FeedTicketID
               WHERE NOT EXISTS (SELECT 1 FROM flk.FeedBinHouse AS bh
                                 JOIN flk.FlockHouse AS fh ON fh.HouseID = bh.HouseID
                                 WHERE bh.FeedBinID = dr.FeedBinID AND fh.FlockID = t.FlockID))
        THROW 50042, 'The ticket has bins that do not feed a house in that flock.', 1;
END;
GO

-- Feed drops: closed lock, and the bin feeds a house in the flock.
CREATE TRIGGER flk.TR_FeedTicketDrop_Rules
ON flk.FeedTicketDrop
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT p.FlockID
                     FROM (SELECT FeedTicketID FROM inserted UNION SELECT FeedTicketID FROM deleted) AS k
                     JOIN flk.FeedTicket AS p ON p.FeedTicketID = k.FeedTicketID) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Feed drop: the flock is closed. Nothing about a closed flock changes.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS dr
               JOIN flk.FeedTicket AS t ON t.FeedTicketID = dr.FeedTicketID
               WHERE NOT EXISTS (SELECT 1 FROM flk.FeedBinHouse AS bh
                                 JOIN flk.FlockHouse AS fh ON fh.HouseID = bh.HouseID
                                 WHERE bh.FeedBinID = dr.FeedBinID AND fh.FlockID = t.FlockID))
        THROW 50042, 'The bin does not feed a house in that flock.', 1;
END;
GO

-- Mortality: closed lock.
CREATE TRIGGER flk.TR_MortalityCount_Rules
ON flk.MortalityCount
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT p.FlockID
                     FROM (SELECT FlockHouseID FROM inserted UNION SELECT FlockHouseID FROM deleted) AS k
                     JOIN flk.FlockHouse AS p ON p.FlockHouseID = k.FlockHouseID) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Mortality: the flock is closed. Nothing about a closed flock changes.', 1;
END;
GO

-- Visits: closed lock, readings match the flock, no weights on a pre-placement visit.
CREATE TRIGGER flk.TR_ServiceVisit_Rules
ON flk.ServiceVisit
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT FlockID FROM inserted UNION SELECT FlockID FROM deleted) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Service visit: the flock is closed. Nothing about a closed flock changes.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.FlockHouse AS fh ON fh.FlockHouseID IN
                    (SELECT r.FlockHouseID FROM flk.HouseReading AS r WHERE r.ServiceVisitID = i.ServiceVisitID
                     UNION ALL
                     SELECT u.FlockHouseID FROM flk.FollowUpItem AS u WHERE u.ServiceVisitID = i.ServiceVisitID)
               WHERE fh.FlockID <> i.FlockID)
        THROW 50040, 'The visit has houses from another flock.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS v
               JOIN flk.HouseReading AS r ON r.ServiceVisitID = v.ServiceVisitID
               WHERE v.VisitTypeCode = 'P' AND r.AverageWeightLb IS NOT NULL)
        THROW 50043, 'There are no bird weights on a pre-placement visit.', 1;
END;
GO

-- House reading: closed lock, and the house belongs to the same flock.
CREATE TRIGGER flk.TR_HouseReading_Rules
ON flk.HouseReading
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT p.FlockID
                     FROM (SELECT ServiceVisitID FROM inserted UNION SELECT ServiceVisitID FROM deleted) AS k
                     JOIN flk.ServiceVisit AS p ON p.ServiceVisitID = k.ServiceVisitID) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'House reading: the flock is closed. Nothing about a closed flock changes.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.ServiceVisit AS p ON p.ServiceVisitID = i.ServiceVisitID
               JOIN flk.FlockHouse AS fh ON fh.FlockHouseID = i.FlockHouseID
               WHERE fh.FlockID <> p.FlockID)
        THROW 50040, 'House reading: the house is not in that flock.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS r
               JOIN flk.ServiceVisit AS v ON v.ServiceVisitID = r.ServiceVisitID
               WHERE v.VisitTypeCode = 'P' AND r.AverageWeightLb IS NOT NULL)
        THROW 50043, 'There are no bird weights on a pre-placement visit.', 1;
END;
GO

-- Follow-up items: house in the same flock. After closeout the only thing that can change is the done date.
CREATE TRIGGER flk.TR_FollowUpItem_Rules
ON flk.FollowUpItem
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT ServiceVisitID, ItemNo, FlockHouseID, ItemText, DueDate FROM inserted
                     EXCEPT
                     SELECT ServiceVisitID, ItemNo, FlockHouseID, ItemText, DueDate FROM deleted
                     UNION ALL
                     SELECT d.ServiceVisitID, d.ItemNo, d.FlockHouseID, d.ItemText, d.DueDate
                     FROM deleted AS d
                     WHERE NOT EXISTS (SELECT 1 FROM inserted AS i WHERE i.FollowUpItemID = d.FollowUpItemID)) AS k
               JOIN flk.ServiceVisit AS v ON v.ServiceVisitID = k.ServiceVisitID
               JOIN flk.Flock        AS f ON f.FlockID = v.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Follow-up item: the flock is closed. Only the done date can be filled in.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.ServiceVisit AS v  ON v.ServiceVisitID = i.ServiceVisitID
               JOIN flk.FlockHouse   AS fh ON fh.FlockHouseID  = i.FlockHouseID
               WHERE fh.FlockID <> v.FlockID)
        THROW 50040, 'Follow-up item: the house is not in that flock.', 1;
END;
GO

-- Loads: closed lock, ticket number not used twice in a year, lines match the flock.
CREATE TRIGGER flk.TR_LiveHaulLoad_Rules
ON flk.LiveHaulLoad
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT FlockID FROM inserted UNION SELECT FlockID FROM deleted) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Live haul load: the flock is closed. Nothing about a closed flock changes.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.LiveHaulLoad AS t
                 ON t.PlantComplexID = i.PlantComplexID
                AND t.TicketNo = i.TicketNo
                AND t.LiveHaulLoadID <> i.LiveHaulLoadID
                AND ABS(DATEDIFF(DAY, t.LoadDate, i.LoadDate)) < 365)
        THROW 50041, 'That load ticket number was already used there within a year.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.LiveHaulLoadHouse AS l  ON l.LiveHaulLoadID = i.LiveHaulLoadID
               JOIN flk.FlockHouse        AS fh ON fh.FlockHouseID  = l.FlockHouseID
               WHERE fh.FlockID <> i.FlockID)
        THROW 50040, 'The load has houses from another flock.', 1;
END;
GO

-- Load line: closed lock, and the house belongs to the same flock.
CREATE TRIGGER flk.TR_LiveHaulLoadHouse_Rules
ON flk.LiveHaulLoadHouse
AFTER INSERT, UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1
               FROM (SELECT p.FlockID
                     FROM (SELECT LiveHaulLoadID FROM inserted UNION SELECT LiveHaulLoadID FROM deleted) AS k
                     JOIN flk.LiveHaulLoad AS p ON p.LiveHaulLoadID = k.LiveHaulLoadID) AS x
               JOIN flk.Flock AS f ON f.FlockID = x.FlockID
               WHERE f.FlockStatusCode = 'Closed'
                 AND (EXISTS (SELECT 1 FROM inserted) OR f.ClosedAt > DATEADD(YEAR, -7, SYSDATETIME())))
        THROW 50001, 'Load line: the flock is closed. Nothing about a closed flock changes.', 1;
    IF EXISTS (SELECT 1 FROM inserted AS i
               JOIN flk.LiveHaulLoad AS p ON p.LiveHaulLoadID = i.LiveHaulLoadID
               JOIN flk.FlockHouse AS fh ON fh.FlockHouseID = i.FlockHouseID
               WHERE fh.FlockID <> p.FlockID)
        THROW 50040, 'Load line: the house is not in that flock.', 1;
END;
GO


/* ---------------------------- CODE ROWS ---------------------------- */

INSERT INTO flk.FlockStatus (FlockStatusCode, Description)
VALUES
    ('Sched', N'On the schedule, no chicks yet'),
    ('Growing', N'Chicks in the houses'),
    ('Catching', N'Catch has started'),
    ('Sold', N'All birds caught, waiting on plant numbers or final feed pickup'),
    ('Closed', N'Closed out by office, no more changes'),
    ('Cancelled', N'Pulled off the schedule before chicks came');
GO

INSERT INTO flk.BirdProgram (BirdProgramCode, Description, TargetWeightLb, TargetAgeDays)
VALUES
    ('SB', N'Small bird', 4.40, 38),
    ('TP', N'Tray pack', 6.25, 47),
    ('BB', N'Big bird', 8.80, 60);
GO

INSERT INTO flk.FeedType (FeedTypeCode, Description, FeedingOrder)
VALUES
    ('S', N'Starter crumble', 1),
    ('G', N'Grower pellet', 2),
    ('F', N'Finisher pellet', 3),
    ('W', N'Withdrawal pellet', 4);
GO

INSERT INTO flk.BirdStrain (BirdStrainCode, Description)
VALUES
    ('R708', N'Ross 708'),
    ('C500', N'Cobb 500'),
    ('R308', N'Ross 308');
GO

INSERT INTO flk.VisitType (VisitTypeCode, Description)
VALUES
    ('P', N'Pre-placement'),
    ('W', N'Weekly'),
    ('C', N'Pre-catch'),
    ('F', N'Follow-up');
GO

INSERT INTO flk.LitterScore (LitterScoreCode, Description)
VALUES
    ('1', N'Dry, loose'),
    ('2', N'Slightly damp, loose'),
    ('3', N'Damp, some cake'),
    ('4', N'Wet, caked under lines'),
    ('5', N'Wet, caked over most of house');
GO

INSERT INTO flk.VentilationType (VentilationTypeCode, Description)
VALUES
    ('TV', N'Tunnel'),
    ('CC', N'Curtain sided');
GO

INSERT INTO flk.Complex (ComplexCode, ComplexName, FlockPrefix)
VALUES
    ('NET', N'Nettleton', 'N'),
    ('OKO', N'Okolona', 'K'),
    ('RSV', N'Russellville', 'R');
GO

SET NOEXEC OFF;
GO
