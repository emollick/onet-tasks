/* =====================================================================
   Script      : SEEDOPS_descriptions_v3.7.sql
   Database    : SEEDOPS  (SQL Server 2019)
   Purpose     : Bring the column descriptions (MS_Description) into line
                 with SEEDOPS Data Dictionary version 3.7, as DG-STD-02
                 section 6 requires.
   Prepared by : Database Administration
   Run         : On publication of version 3.7, Monday 2026-01-26, after
                 the version has been approved.

   Covers      : The 42 columns whose description in the catalog extract
                 of 2026-01-15 was missing (21) or differed from
                 version 3.7 (21). The other 112 columns already
                 match and are not listed.

   Effect      : Adds or updates MS_Description on those columns only.
                 No data, data type, constraint or other property changes.
                 Each description is compared with the live database
                 first, and one that already matches is left alone, so a
                 second run changes nothing.
   Safety      : Stops before any change if a listed column is missing.
                 All changes are made in one transaction.
   Output      : 1. One line for each listed column: ADDED, UPDATED or
                    ALREADY CORRECT.
                 2. Any column in the database that still has no
                    description. Expected: no rows.
   ===================================================================== */
USE SEEDOPS;
GO
SET NOCOUNT ON;
SET XACT_ABORT ON;

DECLARE @Desc TABLE (
    RowNo       int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    SchemaName  sysname           NOT NULL,
    TableName   sysname           NOT NULL,
    ColumnName  sysname           NOT NULL,
    Definition  nvarchar(300)     NOT NULL,
    ActionTaken varchar(15)       NOT NULL DEFAULT ('ALREADY CORRECT'),
    UNIQUE (SchemaName, TableName, ColumnName)
);

INSERT @Desc (SchemaName, TableName, ColumnName, Definition) VALUES
    -- grw.Field
    (N'grw', N'Field', N'FsaTractNo',
        N'Tract number assigned by the USDA Farm Service Agency within the farm number.'),
    -- grw.Grower
    (N'grw', N'Grower', N'IsActive',
        N'Indicator that the grower holds at least one production contract that is Executed or Completed and whose crop year is no earlier than two years before the current crop year.'),
    -- grw.HarvestReceipt
    (N'grw', N'HarvestReceipt', N'CropYear',
        N'Calendar year in which the delivered crop was harvested.'),
    (N'grw', N'HarvestReceipt', N'NetLb',
        N'Gross scale weight of the load less the tare weight of its truck or container, in pounds, before any deduction for moisture and before conditioning.'),
    (N'grw', N'HarvestReceipt', N'MoisturePct',
        N'Moisture in the load at receipt, as a percentage of its net received weight.'),
    -- grw.ProductionContract
    (N'grw', N'ProductionContract', N'CropYear',
        N'Calendar year in which the contracted crop is harvested or, until it is harvested, the calendar year in which harvest is planned.'),
    (N'grw', N'ProductionContract', N'PricePerCleanLb',
        N'Price in U.S. dollars paid to the grower for each pound of clean weight.'),
    (N'grw', N'ProductionContract', N'TargetYieldLbAcre',
        N'Clean weight, in pounds per acre, that the contract expects the field to produce.'),
    -- inv.Location
    (N'inv', N'Location', N'CapacityLb',
        N'Most seed, in pounds, that may be stored in the location under the fire plan.'),
    -- inv.LotHold
    (N'inv', N'LotHold', N'LotHoldId',
        N'System-assigned number that identifies a hold.'),
    (N'inv', N'LotHold', N'SeedLotId',
        N'Seed lot on which the hold was placed.'),
    (N'inv', N'LotHold', N'HoldReasonCd',
        N'Reason for which the hold was placed, from code set HOLDRSN.'),
    (N'inv', N'LotHold', N'PlacedDtm',
        N'Mountain time at which the hold was placed on the lot and became open.'),
    (N'inv', N'LotHold', N'PlacedBy',
        N'Network login of the person who placed the hold.'),
    (N'inv', N'LotHold', N'ReleasedDtm',
        N'Mountain time at which the hold was released; blank while the hold is open.'),
    (N'inv', N'LotHold', N'ReleasedBy',
        N'Network login of the person who released the hold; blank while the hold is open.'),
    (N'inv', N'LotHold', N'HoldNote',
        N'Explanation of the problem that led to the hold and of the steps needed before it can be released.'),
    -- inv.SeedLot
    (N'inv', N'SeedLot', N'CropYear',
        N'Calendar year in which the seed in the lot was harvested.'),
    (N'inv', N'SeedLot', N'CleanLb',
        N'Pounds of seed left in the lot when conditioning is finished, before any seed treatment is applied.'),
    (N'inv', N'SeedLot', N'OnHandLb',
        N'Pounds of the lot that are physically in the company''s warehouses, without the weight of containers and whatever the lot status. Seed committed to orders but not yet shipped is included.'),
    (N'inv', N'SeedLot', N'PlsPct',
        N'Percentage of the lot''s weight that is pure, viable seed, counting hard seed and dormant seed as viable along with seed that germinates.'),
    (N'inv', N'SeedLot', N'IsOrganic',
        N'Indicator that the organic certification status of the lot is Certified organic, not Transitional or Conventional.'),
    (N'inv', N'SeedLot', N'TreatmentCd',
        N'Material applied to the seed after conditioning, from code set TREAT.'),
    (N'inv', N'SeedLot', N'RetestDueDate',
        N'Last day of the sixth month after the month in which the lot''s latest warm germination test was completed.'),
    (N'inv', N'SeedLot', N'AvailableLb',
        N'On-hand weight of the lot, in pounds, less the weight committed to orders but not yet shipped, when the lot has status Available. For a lot in any other status it is zero.'),
    (N'inv', N'SeedLot', N'IsCarryover',
        N'Indicator that the lot has on-hand weight and a crop year two or more years before the current crop year.'),
    (N'inv', N'SeedLot', N'OrganicCertCd',
        N'Standing of the lot under the USDA National Organic Program, from code set ORGCERT.'),
    -- qa.GermTest
    (N'qa', N'GermTest', N'GermPct',
        N'Percentage of pure seeds in the sample, to two decimals, that produced normal seedlings; hard seed and dormant seed are not counted.'),
    (N'qa', N'GermTest', N'HardSeedPct',
        N'Percentage of pure seeds in the sample that had not taken up water by the end of the test; blank when the crop has neither hard nor dormant seed.'),
    (N'qa', N'GermTest', N'DormantPct',
        N'Percentage of pure seeds in the sample that took up water without germinating but were shown by a further test to be alive; blank when the crop has neither hard nor dormant seed.'),
    (N'qa', N'GermTest', N'TotalViablePct',
        N'Percentage of pure seeds in the sample that germinated, were hard or were dormant.'),
    -- qa.PurityTest
    (N'qa', N'PurityTest', N'InertPct',
        N'Percentage by weight of the sample that is chaff, soil, stones or broken seed.'),
    -- ref.CodeValue
    (N'ref', N'CodeValue', N'SortOrder',
        N'Position of the code in pick lists.'),
    -- ref.Crop
    (N'ref', N'Crop', N'MinGermPct',
        N'Lowest germination percentage, to two decimals, at which a lot of the crop may be sold.'),
    -- sal.Customer
    (N'sal', N'Customer', N'SalesRepName',
        N'Company sales representative assigned to the customer.'),
    (N'sal', N'Customer', N'IsCreditHold',
        N'Indicator that Accounting has barred the customer''s orders from being allocated or shipped for credit reasons.'),
    -- sal.SalesOrder
    (N'sal', N'SalesOrder', N'CustomerPoNo',
        N'Purchase order number given by the customer.'),
    (N'sal', N'SalesOrder', N'ShipDate',
        N'Date on which the carrier signed the bill of lading for the order.'),
    (N'sal', N'SalesOrder', N'BolNo',
        N'Carrier''s number on the signed bill of lading for the order.'),
    (N'sal', N'SalesOrder', N'IsOnTime',
        N'Indicator that the ship date of the order is on or before its promise date.'),
    -- sal.SalesOrderLine
    (N'sal', N'SalesOrderLine', N'ShippedLb',
        N'Pounds of seed on the signed bill of lading for the line.'),
    (N'sal', N'SalesOrderLine', N'RequiredPlsPct',
        N'Lowest pure live seed percentage that the customer will accept on the line.');

/* ---------------------------------------------------------------------
   Every listed column must exist. Otherwise stop before any change.
   --------------------------------------------------------------------- */
IF EXISTS (
    SELECT 1
    FROM   @Desc AS d
    WHERE  NOT EXISTS (
               SELECT 1
               FROM   sys.schemas AS s
               JOIN   sys.tables  AS t ON t.schema_id = s.schema_id
               JOIN   sys.columns AS c ON c.object_id = t.object_id
               WHERE  s.name = d.SchemaName
               AND    t.name = d.TableName
               AND    c.name = d.ColumnName))
BEGIN
    SELECT d.SchemaName, d.TableName, d.ColumnName, 'NOT IN DATABASE' AS Problem
    FROM   @Desc AS d
    WHERE  NOT EXISTS (
               SELECT 1
               FROM   sys.schemas AS s
               JOIN   sys.tables  AS t ON t.schema_id = s.schema_id
               JOIN   sys.columns AS c ON c.object_id = t.object_id
               WHERE  s.name = d.SchemaName
               AND    t.name = d.TableName
               AND    c.name = d.ColumnName)
    ORDER BY d.RowNo;
    THROW 50001, 'A listed column is not in this database. Nothing was changed.', 1;
END;

/* ---------------------------------------------------------------------
   Decide what each column needs. The comparison is exact: case and
   trailing spaces count.
   --------------------------------------------------------------------- */
UPDATE d
SET    ActionTaken = CASE WHEN ep.name IS NULL THEN 'ADDED' ELSE 'UPDATED' END
FROM   @Desc AS d
JOIN   sys.schemas AS s ON s.name = d.SchemaName
JOIN   sys.tables  AS t ON t.schema_id = s.schema_id AND t.name = d.TableName
JOIN   sys.columns AS c ON c.object_id = t.object_id AND c.name = d.ColumnName
LEFT JOIN sys.extended_properties AS ep
       ON  ep.class    = 1
       AND ep.major_id = c.object_id
       AND ep.minor_id = c.column_id
       AND ep.name     = N'MS_Description'
WHERE  ep.name IS NULL
OR     ep.value IS NULL
OR     CONVERT(nvarchar(4000), ep.value) COLLATE Latin1_General_BIN2
       <> d.Definition COLLATE Latin1_General_BIN2
OR     DATALENGTH(CONVERT(nvarchar(4000), ep.value)) <> DATALENGTH(d.Definition);

/* ---------------------------------------------------------------------
   Make the changes.
   --------------------------------------------------------------------- */
DECLARE @SchemaName sysname, @TableName sysname, @ColumnName sysname,
        @Definition nvarchar(300), @ActionTaken varchar(15);

BEGIN TRY
    BEGIN TRANSACTION;

    DECLARE desc_cur CURSOR LOCAL STATIC READ_ONLY FORWARD_ONLY FOR
        SELECT SchemaName, TableName, ColumnName, Definition, ActionTaken
        FROM   @Desc
        WHERE  ActionTaken IN ('ADDED', 'UPDATED')
        ORDER BY RowNo;

    OPEN desc_cur;
    FETCH NEXT FROM desc_cur
        INTO @SchemaName, @TableName, @ColumnName, @Definition, @ActionTaken;

    WHILE @@FETCH_STATUS = 0
    BEGIN
        IF @ActionTaken = 'ADDED'
            EXEC sys.sp_addextendedproperty
                 @name       = N'MS_Description', @value      = @Definition,
                 @level0type = N'SCHEMA',         @level0name = @SchemaName,
                 @level1type = N'TABLE',          @level1name = @TableName,
                 @level2type = N'COLUMN',         @level2name = @ColumnName;
        ELSE
            EXEC sys.sp_updateextendedproperty
                 @name       = N'MS_Description', @value      = @Definition,
                 @level0type = N'SCHEMA',         @level0name = @SchemaName,
                 @level1type = N'TABLE',          @level1name = @TableName,
                 @level2type = N'COLUMN',         @level2name = @ColumnName;

        FETCH NEXT FROM desc_cur
            INTO @SchemaName, @TableName, @ColumnName, @Definition, @ActionTaken;
    END;

    CLOSE desc_cur;
    DEALLOCATE desc_cur;

    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    THROW;
END CATCH;

/* ---------------------------------------------------------------------
   Result 1: what was done. First run against the 2026-01-15 state:
   21 ADDED, 21 UPDATED. Second run: 42 ALREADY CORRECT.
   --------------------------------------------------------------------- */
SELECT SchemaName, TableName, ColumnName, ActionTaken
FROM   @Desc
ORDER BY RowNo;

/* ---------------------------------------------------------------------
   Result 2: columns in the dictionary's schemas that still have no
   description. Expected: no rows.
   --------------------------------------------------------------------- */
SELECT s.name AS SchemaName, t.name AS TableName, c.name AS ColumnName
FROM   sys.schemas AS s
JOIN   sys.tables  AS t ON t.schema_id = s.schema_id
JOIN   sys.columns AS c ON c.object_id = t.object_id
WHERE  s.name IN (N'ref', N'grw', N'inv', N'qa', N'sal')
AND    NOT EXISTS (
           SELECT 1
           FROM   sys.extended_properties AS ep
           WHERE  ep.class    = 1
           AND    ep.major_id = c.object_id
           AND    ep.minor_id = c.column_id
           AND    ep.name     = N'MS_Description'
           AND    ep.value IS NOT NULL)
ORDER BY s.name, t.name, c.column_id;
GO
