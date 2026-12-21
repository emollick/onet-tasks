/* NRPDW - dw schema as of 12 Jan 2026. Scripted from NRPSQL02 by C. Marshall.
   stg tables mirror their sources and are left out. Comments are ours.        */

CREATE TABLE dw.DimDate (
    DateKey            int           NOT NULL PRIMARY KEY,      -- yyyymmdd
    CalendarDate       date          NOT NULL,
    IsoYear            smallint      NOT NULL,
    IsoWeek            tinyint       NOT NULL,
    FiscalYear         smallint      NOT NULL,                  -- starts 1 Oct
    FiscalPeriod       tinyint       NOT NULL
);

-- Type 1 throughout. The nightly load overwrites every column.
CREATE TABLE dw.DimSite (
    SiteKey            int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    SiteCode           varchar(6)    NOT NULL UNIQUE,           -- SF04, N16, F107, W82
    SiteName           varchar(40)   NOT NULL,
    SiteType           char(1)       NOT NULL,                  -- S, N, F, W
    PremisesID         char(7)       NULL,
    GrowerName         varchar(60)   NULL,
    ContractNo         varchar(12)   NULL,
    County             varchar(20)   NULL,
    BarnCount          tinyint       NULL,
    HeadSpaces         int           NULL,
    IsOpenPen          bit           NOT NULL DEFAULT 0,        -- added Mar 2025, set by hand from Lauren's list
    LoadRunID          int           NOT NULL
);

CREATE TABLE dw.SiteMap (                                       -- source site numbers to SiteKey
    SourceSystem       varchar(12)   NOT NULL,                  -- HERDTRACK, MILLMATE, BARNLINK
    SourceSiteNo       varchar(12)   NOT NULL,
    SiteKey            int           NOT NULL REFERENCES dw.DimSite (SiteKey),
    CONSTRAINT PK_SiteMap PRIMARY KEY (SourceSystem, SourceSiteNo)
);

CREATE TABLE dw.DimGroup (
    GroupKey           int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    GroupCode          varchar(12)   NOT NULL UNIQUE,           -- F2532-07
    GroupType          char(1)       NOT NULL,                  -- N, F, W
    SiteKey            int           NOT NULL REFERENCES dw.DimSite (SiteKey),
    SourceSowFarm      varchar(6)    NULL,                      -- from PIGGROUP, one farm
    StartDate          date          NOT NULL,
    CloseDate          date          NULL,
    LoadRunID          int           NOT NULL
);

CREATE TABLE dw.DimPacker (
    PackerKey          int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    BuyerCode          char(3)       NOT NULL UNIQUE,           -- FVP, SPP, WLC
    PackerName         varchar(40)   NOT NULL
);

CREATE TABLE dw.DimRation (
    RationKey          int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    RationCode         varchar(10)   NOT NULL UNIQUE,
    RationName         varchar(40)   NOT NULL,
    IsMedicated        bit           NOT NULL
);

-- One row per sow event.
CREATE TABLE dw.FactSowEvent (
    SowEventKey        bigint IDENTITY(1,1) NOT NULL PRIMARY KEY,
    DateKey            int           NOT NULL,
    SiteKey            int           NOT NULL,
    HerdTrackEventID   bigint        NOT NULL,
    SowTag             varchar(12)   NOT NULL,
    EventCode          char(3)       NOT NULL,                  -- BRD, FAR, WEA, REM, ...
    PigsCount          smallint      NULL,
    LoadRunID          int           NOT NULL
);

-- One row per bin drop on a feed ticket.
CREATE TABLE dw.FactFeedDelivery (
    FeedDeliveryKey    int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    DateKey            int           NOT NULL,
    SiteKey            int           NOT NULL,
    GroupKey           int           NOT NULL,
    RationKey          int           NOT NULL,
    TicketNo           varchar(12)   NOT NULL,
    BinNo              tinyint       NOT NULL,
    PoundsDelivered    int           NOT NULL,
    CostAmt            decimal(9,2)  NOT NULL,
    LoadRunID          int           NOT NULL
);

-- One row per group per day, from first placement to close. Built from PIGMOVE and barn sheets
-- by dw.usp_BuildGroupDaily, which loops over every group since Jan 2019 each night.
CREATE TABLE dw.FactGroupDaily (
    GroupKey           int           NOT NULL,
    DateKey            int           NOT NULL,
    SiteKey            int           NOT NULL,
    HeadIn             int           NOT NULL,
    HeadOut            int           NOT NULL,
    HeadDead           int           NOT NULL,
    HeadOnHand         int           NOT NULL,
    LoadRunID          int           NOT NULL,
    CONSTRAINT PK_FactGroupDaily PRIMARY KEY (GroupKey, DateKey)
);

-- One row per market or cull load, from LOADSETTLE.
CREATE TABLE dw.FactLoadSale (
    LoadSaleKey        int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    LoadTicket         varchar(14)   NOT NULL UNIQUE,           -- LT-25-02457
    ShipDateKey        int           NOT NULL,
    GroupKey           int           NOT NULL,                  -- a load is cut from one group
    SiteKey            int           NOT NULL,
    PackerKey          int           NOT NULL,
    HeadShipped        smallint      NOT NULL,
    HeadSettled        smallint      NOT NULL,
    HeadCondemnedDead  smallint      NOT NULL,
    LiveWtLb           int           NOT NULL,
    HotCarcassWtLb     decimal(9,1)  NULL,
    GrossAmt           decimal(11,2) NOT NULL,
    PremiumAmt         decimal(11,2) NOT NULL,
    NetAmt             decimal(11,2) NOT NULL,
    LoadRunID          int           NOT NULL
);

-- One row per closed group. Rebuilt nightly. Grower comes from DimSite at run time.
CREATE TABLE dw.FactCloseout (
    GroupKey           int           NOT NULL PRIMARY KEY,
    SiteKey            int           NOT NULL,
    CloseDateKey       int           NOT NULL,
    HeadPlaced         int           NOT NULL,
    HeadSold           int           NOT NULL,
    MortalityPct       decimal(5,2)  NOT NULL,
    AvgDailyGainLb     decimal(5,3)  NULL,
    FeedPerGain        decimal(5,3)  NULL,
    FeedCostAmt        decimal(11,2) NOT NULL,
    GrowerPayAmt       decimal(11,2) NOT NULL,
    LoadRunID          int           NOT NULL
);

-- One row per sensor per hour. Clustered columnstore, partitioned by month on DateKey.
CREATE TABLE dw.FactBarnReading (
    DateKey            int           NOT NULL,
    HourNo             tinyint       NOT NULL,
    SiteKey            int           NOT NULL,
    GroupKey           int           NOT NULL,
    BarnNo             tinyint       NOT NULL,
    SensorCode         varchar(8)    NOT NULL,
    ReadingValue       decimal(9,3)  NOT NULL,
    LoadRunID          int           NOT NULL
);

-- rpt views in use: rpt.vCloseout, rpt.vGroupInventory, rpt.vFeedBySite, rpt.vSowFarmWeek,
-- rpt.vLoadSale, rpt.vBarnHourly. vLoadSale shows IsOpenPen of DimSite for DimGroup.SourceSowFarm
-- as "Open Pen load".
