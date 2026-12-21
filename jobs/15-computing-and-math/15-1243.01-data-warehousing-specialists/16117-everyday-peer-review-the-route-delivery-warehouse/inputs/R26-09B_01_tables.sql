/* =====================================================================================
   Release   : R26-09B  Route Delivery and Linen Loss
   Script    : 01 of 03 - tables, unknown members, watermark row
   Author    : Abebe Peterson, Sabine Fork Data Partners
   Run order : 01 tables, 02 load procs, 03 mart view
   Needs     : schemas stg, dw, etl, mart; dw.DimDate; etl.LoadWatermark (all in PROD now)

   Change history
   2026-08-24  AP  First cut from design spec v1.2
   2026-09-02  AP  Added indexes for the loss view, page compression on the fact
   2026-09-04  AP  Rollback block moved to the end of this script
   ===================================================================================== */
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

/* -------------------------------------------------------------------------------------
   dw.DimCustomerSite   Type 2. One row per delivery site per version.
   ------------------------------------------------------------------------------------- */
CREATE TABLE dw.DimCustomerSite
(
    SiteKey             int IDENTITY(1,1)   NOT NULL,
    SiteId              varchar(10)         NOT NULL,
    CustomerNbr         varchar(10)         NOT NULL,
    SiteName            varchar(80)         NOT NULL,
    CityName            varchar(40)         NULL,
    StateCd             char(2)             NULL,
    PostalCd            varchar(10)         NULL,
    SiteStatusCd        char(1)             NOT NULL,
    SegmentCd           char(3)             NOT NULL,
    HomePlantCd         char(3)             NOT NULL,
    RouteNbr            varchar(6)          NULL,
    PriceGroupCd        varchar(4)          NOT NULL,
    LossAllowancePct    decimal(5,2)        NULL,
    RowStartDate        date                NOT NULL,
    RowEndDate          date                NOT NULL,
    IsCurrent           bit                 NOT NULL,
    InsertBatchId       int                 NOT NULL,
    UpdateBatchId       int                 NULL,
    InsertDtm           datetime2(0)        NOT NULL
        CONSTRAINT DF_DimCustomerSite_InsertDtm DEFAULT (SYSDATETIME()),
    UpdateDtm           datetime2(0)        NULL,
    CONSTRAINT PK_DimCustomerSite PRIMARY KEY CLUSTERED (SiteKey),
    CONSTRAINT UQ_DimCustomerSite_SiteId_RowStartDate UNIQUE (SiteId, RowStartDate)
);
GO

/* -------------------------------------------------------------------------------------
   dw.DimLinenItem   Type 1. One row per item number.
   ------------------------------------------------------------------------------------- */
CREATE TABLE dw.DimLinenItem
(
    ItemKey             int IDENTITY(1,1)   NOT NULL,
    ItemNbr             varchar(12)         NOT NULL,
    ItemDesc            varchar(60)         NOT NULL,
    CategoryCd          char(3)             NOT NULL,
    StdWeightLb         decimal(6,3)        NOT NULL,
    ReplacementCostAmt  decimal(9,2)        NOT NULL,
    RfidFlag            char(1)             NOT NULL,
    InsertBatchId       int                 NOT NULL,
    UpdateBatchId       int                 NULL,
    InsertDtm           datetime2(0)        NOT NULL
        CONSTRAINT DF_DimLinenItem_InsertDtm DEFAULT (SYSDATETIME()),
    UpdateDtm           datetime2(0)        NULL,
    CONSTRAINT PK_DimLinenItem PRIMARY KEY CLUSTERED (ItemKey),
    CONSTRAINT UQ_DimLinenItem_ItemNbr UNIQUE (ItemNbr)
);
GO

/* -------------------------------------------------------------------------------------
   dw.FactDeliveryLine   One row per plant, ticket and line.
   ------------------------------------------------------------------------------------- */
CREATE TABLE dw.FactDeliveryLine
(
    DeliveryLineKey     bigint IDENTITY(1,1) NOT NULL,
    DeliveryDateKey     int                 NOT NULL,
    SiteKey             int                 NOT NULL,
    ItemKey             int                 NOT NULL,
    PlantCd             char(3)             NOT NULL,
    TicketNbr           varchar(10)         NOT NULL,
    LineNbr             smallint            NOT NULL,
    QtyDelivered        int                 NOT NULL,
    QtyReturned         int                 NOT NULL,
    QtyLost             int                 NOT NULL,
    PriceUomCd          char(2)             NOT NULL,
    UnitPriceAmt        decimal(9,4)        NOT NULL,
    ExtendedAmt         decimal(12,2)       NOT NULL,
    UnitReplCostAmt     decimal(9,2)        NOT NULL,
    LossValueAmt        float               NOT NULL,
    InsertBatchId       int                 NOT NULL,
    UpdateBatchId       int                 NULL,
    InsertDtm           datetime2(0)        NOT NULL
        CONSTRAINT DF_FactDeliveryLine_InsertDtm DEFAULT (SYSDATETIME()),
    UpdateDtm           datetime2(0)        NULL,
    CONSTRAINT PK_FactDeliveryLine PRIMARY KEY CLUSTERED (DeliveryLineKey),
    CONSTRAINT FK_FactDeliveryLine_DimDate
        FOREIGN KEY (DeliveryDateKey) REFERENCES dw.DimDate (DateKey),
    CONSTRAINT FK_FactDeliveryLine_DimCustomerSite
        FOREIGN KEY (SiteKey) REFERENCES dw.DimCustomerSite (SiteKey),
    CONSTRAINT FK_FactDeliveryLine_DimLinenItem
        FOREIGN KEY (ItemKey) REFERENCES dw.DimLinenItem (ItemKey)
)
WITH (DATA_COMPRESSION = PAGE);
GO

CREATE NONCLUSTERED INDEX IX_FactDeliveryLine_DeliveryDateKey
    ON dw.FactDeliveryLine (DeliveryDateKey)
    INCLUDE (SiteKey, QtyDelivered, QtyLost, LossValueAmt)
    WITH (DATA_COMPRESSION = PAGE);

CREATE NONCLUSTERED INDEX idx_fact_site
    ON dw.FactDeliveryLine (SiteKey)
    WITH (DATA_COMPRESSION = PAGE);
GO

/* -------------------------------------------------------------------------------------
   Unknown members (key -1)
   ------------------------------------------------------------------------------------- */
SET IDENTITY_INSERT dw.DimCustomerSite ON;
INSERT INTO dw.DimCustomerSite
    (SiteKey, SiteId, CustomerNbr, SiteName, SiteStatusCd, SegmentCd, HomePlantCd,
     PriceGroupCd, RowStartDate, RowEndDate, IsCurrent, InsertBatchId)
VALUES
    (-1, 'UNKNOWN', 'UNKNOWN', 'Unknown site', 'U', 'UNK', 'UNK',
     'UNK', '1900-01-01', '9999-12-31', 1, 0);
SET IDENTITY_INSERT dw.DimCustomerSite OFF;

SET IDENTITY_INSERT dw.DimLinenItem ON;
INSERT INTO dw.DimLinenItem
    (ItemKey, ItemNbr, ItemDesc, CategoryCd, StdWeightLb, ReplacementCostAmt, RfidFlag, InsertBatchId)
VALUES
    (-1, 'UNKNOWN', 'Unknown item', 'UNK', 0, 0, 'N', 0);
SET IDENTITY_INSERT dw.DimLinenItem OFF;
GO

/* -------------------------------------------------------------------------------------
   Watermark row. 1900-01-01 makes the first run take everything in stage.
   ------------------------------------------------------------------------------------- */
IF NOT EXISTS (SELECT 1 FROM etl.LoadWatermark WHERE ProcessName = 'FactDeliveryLine')
    INSERT INTO etl.LoadWatermark (ProcessName, WatermarkDtm)
    VALUES ('FactDeliveryLine', '1900-01-01');
GO

/* =====================================================================================
   ROLLBACK R26-09B  - run by hand, in this order
   -------------------------------------------------------------------------------------
   DROP VIEW IF EXISTS mart.vw_SiteLossMonthly;
   DROP PROCEDURE IF EXISTS etl.usp_Load_FactDeliveryLine;
   DROP PROCEDURE IF EXISTS etl.usp_Load_DimLinenItem;
   DROP PROCEDURE IF EXISTS etl.usp_Load_DimCustomerSite;
   DROP TABLE IF EXISTS dw.FactDeliveryLine;
   DROP TABLE IF EXISTS dw.DimLinenItem;
   DROP TABLE IF EXISTS dw.DimCustomerSite;
   DELETE FROM etl.LoadWatermark WHERE ProcessName = 'FactDeliveryLine';
   ===================================================================================== */
