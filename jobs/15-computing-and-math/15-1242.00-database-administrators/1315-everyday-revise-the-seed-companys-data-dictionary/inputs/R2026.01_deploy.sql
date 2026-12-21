/* =====================================================================
   Release   : R2026.01
   Database  : SEEDOPS  (KBSQL01, SQL Server 2019)
   Author    : Jin Gordon
   Reviewed  : Lars Sanchez
   Deployed  : Saturday 2026-01-10, 06:15-07:02 MT.  No errors.
   Tickets   : SEED-1388, 1402, 1407, 1411, 1412, 1415, 1419, 1423, 1426, 1430
   Section 11 is hotfix H2025.11 (deployed 2025-11-18), kept here for the
   record because it went in after dictionary v3.6 and was never documented.
   ===================================================================== */
USE SEEDOPS;
GO
SET XACT_ABORT ON;
GO

/* ---------------------------------------------------------------------
   1. SEED-1388  Lab percentages to two decimals
   The lab averages four replicates of 100 seeds, so whole percents were
   losing information. MinGermPct goes along so the comparison is like
   for like.
   --------------------------------------------------------------------- */
ALTER TABLE ref.Crop    ALTER COLUMN MinGermPct  decimal(5,2) NOT NULL;
ALTER TABLE qa.GermTest ALTER COLUMN GermPct     decimal(5,2) NULL;
ALTER TABLE qa.GermTest ALTER COLUMN AbnormalPct decimal(5,2) NULL;
ALTER TABLE qa.GermTest ALTER COLUMN DeadPct     decimal(5,2) NULL;
GO

/* ---------------------------------------------------------------------
   2. SEED-1402  Hard seed, dormant seed, total viable
   HardSeedPct : seeds still hard at final count, never took up water
                 (alfalfa, clover, some beans). Analyst counts them.
   DormantPct  : seeds that took up water, did not sprout, and were then
                 shown to be alive with a TZ stain. Analyst counts them.
   Both NULL where the crop has neither.
   --------------------------------------------------------------------- */
ALTER TABLE qa.GermTest ADD
    HardSeedPct decimal(5,2) NULL,
    DormantPct  decimal(5,2) NULL;
GO
ALTER TABLE qa.GermTest ADD
    TotalViablePct AS CONVERT(decimal(5,2),
        GermPct + ISNULL(HardSeedPct,0) + ISNULL(DormantPct,0)) PERSISTED;
GO

/* ---------------------------------------------------------------------
   3. SEED-1407  Lot and order weights to two decimals
   Scale tickets (grw.HarvestReceipt) stay in whole pounds.
   IsCarryover depends on OnHandLb from this release on, so it is dropped
   here and created again in section 5.
   --------------------------------------------------------------------- */
ALTER TABLE inv.SeedLot DROP COLUMN IsCarryover;
ALTER TABLE inv.SeedLot DROP CONSTRAINT DF_SeedLot_OnHandLb;
ALTER TABLE inv.SeedLot DROP CONSTRAINT DF_SeedLot_CommittedLb;
GO
ALTER TABLE inv.SeedLot        ALTER COLUMN CleanLb     decimal(12,2) NULL;
ALTER TABLE inv.SeedLot        ALTER COLUMN OnHandLb    decimal(12,2) NOT NULL;
ALTER TABLE inv.SeedLot        ALTER COLUMN CommittedLb decimal(12,2) NOT NULL;
ALTER TABLE inv.LotTransaction ALTER COLUMN QtyLb       decimal(12,2) NOT NULL;
ALTER TABLE sal.SalesOrderLine ALTER COLUMN OrderedLb   decimal(12,2) NOT NULL;
ALTER TABLE sal.SalesOrderLine ALTER COLUMN ShippedLb   decimal(12,2) NULL;
GO
ALTER TABLE inv.SeedLot ADD CONSTRAINT DF_SeedLot_OnHandLb    DEFAULT (0) FOR OnHandLb;
ALTER TABLE inv.SeedLot ADD CONSTRAINT DF_SeedLot_CommittedLb DEFAULT (0) FOR CommittedLb;
GO

/* 3b. Available weight, so Sales stops doing the subtraction in Excel */
ALTER TABLE inv.SeedLot ADD
    AvailableLb AS ISNULL(CONVERT(decimal(12,2),
        CASE WHEN LotStatusCd = 'AVL' THEN OnHandLb - CommittedLb ELSE 0 END),0) PERSISTED;
GO

/* ---------------------------------------------------------------------
   4. SEED-1411  Crop year = calendar year of harvest
   All rows recalculated: contracts from PlantedDate + ref.Crop.IsBiennial
   (or planned planting where not planted yet), receipts and lots from
   their contract. 2,246 contracts checked by Contracts 2026-01-11.
   --------------------------------------------------------------------- */
EXEC grw.usp_BackfillCropYear @Commit = 1;
GO

/* ---------------------------------------------------------------------
   5. SEED-1412  Lot status OLD goes away, carryover comes from crop year
   61 lots were on OLD: 52 moved to AVL, 9 to TST (retest overdue).
   --------------------------------------------------------------------- */
UPDATE l
SET    LotStatusCd = CASE WHEN l.RetestDueDate >= CAST(SYSDATETIME() AS date)
                          THEN 'AVL' ELSE 'TST' END
FROM   inv.SeedLot AS l
WHERE  l.LotStatusCd = 'OLD';

UPDATE ref.CodeValue SET IsActive = 0
WHERE  CodeSetName = 'LOTSTAT' AND CodeValue = 'OLD';
GO
ALTER TABLE inv.SeedLot ADD
    IsCarryover AS CONVERT(bit,
        CASE WHEN CropYear <= DATEPART(year, GETDATE()) - 2 AND OnHandLb > 0
             THEN 1 ELSE 0 END);
GO

/* ---------------------------------------------------------------------
   6. SEED-1415  Lot holds get their own table
   One row per hold. A lot can have several open at once.
   --------------------------------------------------------------------- */
CREATE TABLE inv.LotHold (
    LotHoldId    int IDENTITY(1,1) NOT NULL CONSTRAINT PK_LotHold PRIMARY KEY,
    SeedLotId    int            NOT NULL CONSTRAINT FK_LotHold_SeedLot REFERENCES inv.SeedLot (SeedLotId),
    HoldReasonCd char(4)        NOT NULL,   -- code set HOLDRSN
    PlacedDtm    datetime2(0)   NOT NULL CONSTRAINT DF_LotHold_PlacedDtm DEFAULT (sysdatetime()), -- server clock, Mountain
    PlacedBy     varchar(30)    NOT NULL,   -- network login, whoever put it on
    ReleasedDtm  datetime2(0)   NULL,       -- NULL = hold is still open
    ReleasedBy   varchar(30)    NULL,       -- network login, whoever took it off
    HoldNote     nvarchar(400)  NULL        -- free text: what was found, what has to happen before release
);
INSERT ref.CodeValue (CodeSetName, CodeValue, CodeDesc, IsActive, SortOrder) VALUES
    ('HOLDRSN','GERM','Germination',1,10),
    ('HOLDRSN','PURE','Purity',1,20),
    ('HOLDRSN','PHYT','Phytosanitary',1,30),
    ('HOLDRSN','WGHT','Weight discrepancy',1,40),
    ('HOLDRSN','CUST','Customer hold',1,50);
GO

/* ---------------------------------------------------------------------
   7. SEED-1419  Organic certification code replaces IsOrganic
   Backfill: IsOrganic = 1 -> OG, except 41 lots Grower Services listed
   as transitional -> TR. Everything else CV.
   IsOrganic stays until R2026.07 because the label printer and two
   Crystal reports read it. trg_SeedLot_Organic keeps it at 1 for OG and
   0 for TR and CV. Nothing else may write to it.
   --------------------------------------------------------------------- */
ALTER TABLE inv.SeedLot ADD
    OrganicCertCd char(2) NOT NULL CONSTRAINT DF_SeedLot_OrganicCertCd DEFAULT ('CV');   -- code set ORGCERT
GO
INSERT ref.CodeValue (CodeSetName, CodeValue, CodeDesc, IsActive, SortOrder) VALUES
    ('ORGCERT','OG','Certified organic',1,10),
    ('ORGCERT','TR','Transitional',1,20),
    ('ORGCERT','CV','Conventional',1,30);
EXEC inv.usp_BackfillOrganicCert @Commit = 1;
GO

/* ---------------------------------------------------------------------
   8. SEED-1423  Active grower, PLS and retest rules in the procedures
   --------------------------------------------------------------------- */
CREATE OR ALTER PROCEDURE grw.usp_SetGrowerActive AS   -- SQL Agent, nightly 01:30
BEGIN
    SET NOCOUNT ON;
    UPDATE g
    SET    IsActive = CASE WHEN EXISTS (
               SELECT 1 FROM grw.ProductionContract AS c
               WHERE  c.GrowerId = g.GrowerId
               AND    c.ContractStatusCd IN ('EXE','CMP')
               AND    c.CropYear >= DATEPART(year, GETDATE()) - 2) THEN 1 ELSE 0 END
    FROM   grw.Grower AS g;
END
GO
CREATE OR ALTER PROCEDURE qa.usp_RecalcLotQuality @SeedLotId int AS
BEGIN
    SET NOCOUNT ON;
    UPDATE l
    SET    PlsPct        = CONVERT(decimal(5,2), p.PurePct * t.TotalViablePct / 100),
           RetestDueDate = EOMONTH(t.CompletedDate, 6)
    FROM   inv.SeedLot AS l
    OUTER APPLY (SELECT TOP (1) PurePct FROM qa.PurityTest
                 WHERE SeedLotId = l.SeedLotId AND CompletedDate IS NOT NULL
                 ORDER BY CompletedDate DESC, PurityTestId DESC) AS p
    OUTER APPLY (SELECT TOP (1) TotalViablePct, CompletedDate FROM qa.GermTest
                 WHERE SeedLotId = l.SeedLotId AND CompletedDate IS NOT NULL AND TestTypeCd = 'WG'
                 ORDER BY CompletedDate DESC, GermTestId DESC) AS t
    WHERE  l.SeedLotId = @SeedLotId;
END
GO
EXEC qa.usp_RecalcAllLots @Commit = 1;   -- every lot; AVL lots past the new retest date then moved to TST
GO

/* ---------------------------------------------------------------------
   9. SEED-1426  Ship date from the bill of lading
   BolNo : carrier's bill of lading number, keyed by Shipping from the
           signed copy. One per order.
   --------------------------------------------------------------------- */
ALTER TABLE sal.SalesOrder ADD BolNo varchar(20) NULL;
ALTER TABLE sal.SalesOrder DROP COLUMN IsOnTime;
GO
ALTER TABLE sal.SalesOrder ADD
    IsOnTime AS CONVERT(bit, CASE WHEN ShipDate <= PromiseDate THEN 1 ELSE 0 END);
GO
EXEC sal.usp_BackfillShipDate @Commit = 1;   -- from scanned BOLs, orders since 2023-01-01; older orders had same-day invoicing
GO

/* ---------------------------------------------------------------------
   10. SEED-1430  Housekeeping
   --------------------------------------------------------------------- */
ALTER TABLE inv.SeedLot  DROP COLUMN BinNo;        -- bins relabelled with location codes in Nov; LocationId does this job now
ALTER TABLE sal.Customer DROP COLUMN FaxNo;        -- nobody has faxed a confirmation since 2021; nothing replaces it
ALTER TABLE grw.Grower   ALTER COLUMN GrowerName nvarchar(80) NOT NULL;   -- longer LLC names, accented letters
ALTER TABLE grw.Field    ALTER COLUMN FsaTractNo varchar(10)  NOT NULL;   -- blanks filled in by Grower Services
INSERT ref.CodeValue (CodeSetName, CodeValue, CodeDesc, IsActive, SortOrder) VALUES
    ('TREAT','BIOL','Biological',1,50);            -- live microbial product (inoculant, Bacillus, Trichoderma) and no chemical
GO

/* ---------------------------------------------------------------------
   11. H2025.11 (deployed 2025-11-18)  SEED-1371  Credit hold
   Accounting sets this by hand. While it is 1 no order for the customer
   can be allocated or shipped. Has nothing to do with lot holds.
   ---------------------------------------------------------------------
ALTER TABLE sal.Customer ADD
    IsCreditHold bit NOT NULL CONSTRAINT DF_Customer_IsCreditHold DEFAULT (0);
GO
   --------------------------------------------------------------------- */
