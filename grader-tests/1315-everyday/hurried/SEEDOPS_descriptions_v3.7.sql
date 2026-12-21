/* =====================================================================
   SEEDOPS data dictionary 3.7: column descriptions (DG-STD-02, section 6)
   Database    : SEEDOPS (SQL Server 2019)
   Prepared by : Database Administration
   Publication : 2026-01-26

   Sets MS_Description to the dictionary definition on every column where
   it is missing or differs. Columns that already match are not touched.
   Changes nothing else. Safe to run again: a second run changes 0 columns.

   All 154 columns are listed and compared when the script runs.
   Expected against the 2026-01-15 catalog extract:
   21 added, 21 updated, 112 left alone. Those lines are marked below.
   If a listed column is not in the database, nothing is changed.
   ===================================================================== */
USE SEEDOPS;
GO
SET NOCOUNT ON;
SET XACT_ABORT ON;

DECLARE @d TABLE (
    SchemaName sysname NOT NULL,
    TableName  sysname NOT NULL,
    ColumnName sysname NOT NULL,
    Descr      nvarchar(300) NOT NULL,
    PRIMARY KEY (SchemaName, TableName, ColumnName)
);

INSERT @d (SchemaName, TableName, ColumnName, Descr) VALUES
    (N'ref', N'Crop', N'CropId', N'System-assigned number that identifies a crop kind.'),
    (N'ref', N'Crop', N'CropCd', N'Three-letter company abbreviation for the crop kind, as printed in lot numbers.'),
    (N'ref', N'Crop', N'CropName', N'Common English name of the crop kind.'),
    (N'ref', N'Crop', N'BotanicalName', N'Genus and species of the crop kind.'),
    (N'ref', N'Crop', N'IsBiennial', N'Indicator that the crop is planted in one calendar year and harvested in the next.'),
    (N'ref', N'Crop', N'MinGermPct', N'Lowest germination percentage at which a lot of the crop may be sold.'),  -- differs on 2026-01-15
    (N'ref', N'Crop', N'MinPurityPct', N'Lowest purity percentage at which a lot of the crop may be sold.'),
    (N'ref', N'Variety', N'VarietyId', N'System-assigned number that identifies a variety.'),
    (N'ref', N'Variety', N'CropId', N'Crop kind the variety belongs to.'),
    (N'ref', N'Variety', N'VarietyCd', N'Short company code for the variety, used on field maps and labels.'),
    (N'ref', N'Variety', N'VarietyName', N'Variety name.'),
    (N'ref', N'Variety', N'IsProprietary', N'Indicator that only the company, or a party it licenses, may produce and sell seed of the variety.'),
    (N'ref', N'Variety', N'PvpNo', N'Number of the U.S. Plant Variety Protection certificate issued for the variety.'),
    (N'ref', N'Variety', N'SeedsPerLb', N'Average count of untreated seeds in one pound of the variety.'),
    (N'ref', N'Variety', N'ReleaseYear', N'Calendar year in which the company first offered the variety for sale.'),
    (N'ref', N'CodeValue', N'CodeSetName', N'Name of the code set the code belongs to.'),
    (N'ref', N'CodeValue', N'CodeValue', N'Code as it is stored in the tables that use the code set.'),
    (N'ref', N'CodeValue', N'CodeDesc', N'Short label shown for the code on screens and reports.'),
    (N'ref', N'CodeValue', N'IsActive', N'Indicator that the code may still be chosen on new records.'),
    (N'ref', N'CodeValue', N'SortOrder', N'Position of the code in pick lists.'),  -- missing on 2026-01-15
    (N'grw', N'Grower', N'GrowerId', N'System-assigned number that identifies a grower.'),
    (N'grw', N'Grower', N'GrowerNo', N'Six-character number printed on the grower''s contracts and settlement statements.'),
    (N'grw', N'Grower', N'GrowerName', N'Legal name of the grower or farm business, as it appears on the contract.'),
    (N'grw', N'Grower', N'ContactName', N'Person the field staff call first about the grower''s contracts.'),
    (N'grw', N'Grower', N'Phone', N'Grower phone.'),
    (N'grw', N'Grower', N'Email', N'Email address to which contracts and settlement statements are sent.'),
    (N'grw', N'Grower', N'City', N'City of the grower''s mailing address.'),
    (N'grw', N'Grower', N'StateCd', N'Two-letter postal abbreviation of the state in the grower''s mailing address.'),
    (N'grw', N'Grower', N'IsActive', N'Indicator that the grower holds at least one production contract that is Executed or Completed and whose crop year is no earlier than two years before the current crop year.'),  -- differs on 2026-01-15
    (N'grw', N'Grower', N'W9ReceivedDate', N'Date on which Accounting received the grower''s current IRS Form W-9.'),
    (N'grw', N'Grower', N'CreatedDtm', N'Mountain time at which the grower record was created.'),
    (N'grw', N'Field', N'FieldId', N'System-assigned number that identifies a field.'),
    (N'grw', N'Field', N'GrowerId', N'Grower who farms the field.'),
    (N'grw', N'Field', N'FieldName', N'Name the grower uses for the field.'),
    (N'grw', N'Field', N'CountyName', N'County in which the field lies.'),
    (N'grw', N'Field', N'FsaFarmNo', N'Farm number assigned by the USDA Farm Service Agency.'),
    (N'grw', N'Field', N'FsaTractNo', N'Tract number assigned by the USDA Farm Service Agency within the farm number.'),  -- missing on 2026-01-15
    (N'grw', N'Field', N'Acres', N'Area of the field in acres, as measured by the field staff.'),
    (N'grw', N'Field', N'IrrigationCd', N'Method by which the field is irrigated, from code set IRRIG.'),
    (N'grw', N'ProductionContract', N'ContractId', N'System-assigned number that identifies a production contract.'),
    (N'grw', N'ProductionContract', N'ContractNo', N'Nine-character number printed on the production contract.'),
    (N'grw', N'ProductionContract', N'GrowerId', N'Grower who signs the contract.'),
    (N'grw', N'ProductionContract', N'FieldId', N'Field on which the crop is to be grown.'),
    (N'grw', N'ProductionContract', N'VarietyId', N'Variety to be grown under the contract.'),
    (N'grw', N'ProductionContract', N'CropYear', N'Calendar year in which the contracted crop is harvested or, before harvest, is planned to be harvested.'),  -- differs on 2026-01-15
    (N'grw', N'ProductionContract', N'ContractStatusCd', N'Stage the contract has reached, from code set CONSTAT.'),
    (N'grw', N'ProductionContract', N'ContractAcres', N'Acres the grower agrees to plant under the contract.'),
    (N'grw', N'ProductionContract', N'SignedDate', N'Date on which the second of the two parties signed the contract.'),
    (N'grw', N'ProductionContract', N'PlantedDate', N'Date on which planting or transplanting of the contracted field was finished.'),
    (N'grw', N'ProductionContract', N'PricePerCleanLb', N'Price in U.S. dollars paid to the grower for each pound of clean weight.'),  -- differs on 2026-01-15
    (N'grw', N'ProductionContract', N'TargetYieldLbAcre', N'Clean weight, in pounds per acre, that the contract expects the field to produce.'),  -- differs on 2026-01-15
    (N'grw', N'HarvestReceipt', N'ReceiptId', N'System-assigned number that identifies a harvest receipt.'),
    (N'grw', N'HarvestReceipt', N'ReceiptNo', N'Number printed on the receiving site''s scale ticket.'),
    (N'grw', N'HarvestReceipt', N'ContractId', N'Production contract the load was delivered against.'),
    (N'grw', N'HarvestReceipt', N'SeedLotId', N'Seed lot into which the load was placed.'),
    (N'grw', N'HarvestReceipt', N'CropYear', N'Calendar year in which the delivered crop was harvested.'),  -- differs on 2026-01-15
    (N'grw', N'HarvestReceipt', N'ReceivedDtm', N'Mountain time at which the loaded truck was weighed in.'),
    (N'grw', N'HarvestReceipt', N'GrossLb', N'Weight in pounds of the loaded truck or container, as printed on the scale ticket.'),
    (N'grw', N'HarvestReceipt', N'TareLb', N'Weight in pounds of the empty truck or container, as printed on the scale ticket.'),
    (N'grw', N'HarvestReceipt', N'NetLb', N'Net received weight of the load in pounds: gross scale weight less the tare of the truck or container, before any deduction for moisture and before conditioning.'),  -- differs on 2026-01-15
    (N'grw', N'HarvestReceipt', N'MoisturePct', N'Moisture in the load at receipt, as a percentage of its net received weight.'),  -- differs on 2026-01-15
    (N'inv', N'Location', N'LocationId', N'System-assigned number that identifies a storage location.'),
    (N'inv', N'Location', N'LocationCd', N'Code posted on the bay, cooler or bin area.'),
    (N'inv', N'Location', N'LocationName', N'Location name.'),
    (N'inv', N'Location', N'SiteCd', N'Company site at which the location lies, from code set SITE.'),
    (N'inv', N'Location', N'IsClimateControlled', N'Indicator that the temperature and humidity of the location are held within seed storage limits.'),
    (N'inv', N'Location', N'CapacityLb', N'Most seed, in pounds, that may be stored in the location under the fire plan.'),  -- differs on 2026-01-15
    (N'inv', N'SeedLot', N'SeedLotId', N'System-assigned number that identifies a seed lot.'),
    (N'inv', N'SeedLot', N'LotNo', N'Number printed on every container and label of the lot.'),
    (N'inv', N'SeedLot', N'VarietyId', N'Variety of the seed in the lot.'),
    (N'inv', N'SeedLot', N'CropYear', N'Calendar year in which the seed in the lot was harvested.'),  -- differs on 2026-01-15
    (N'inv', N'SeedLot', N'LotStatusCd', N'Stage the lot has reached between receipt and final use, from code set LOTSTAT.'),
    (N'inv', N'SeedLot', N'ParentLotId', N'Seed lot from which this lot was split or blended.'),
    (N'inv', N'SeedLot', N'LocationId', N'Storage location that holds the lot now.'),
    (N'inv', N'SeedLot', N'CleanLb', N'Pounds of seed left in the lot when conditioning is finished, before any seed treatment is applied.'),  -- differs on 2026-01-15
    (N'inv', N'SeedLot', N'OnHandLb', N'Pounds of the lot physically in company warehouses, without the weight of containers. It includes seed committed to orders but not yet shipped, whatever the lot status.'),  -- differs on 2026-01-15
    (N'inv', N'SeedLot', N'CommittedLb', N'Pounds of the lot allocated to sales order lines that have not shipped.'),
    (N'inv', N'SeedLot', N'PlsPct', N'Percentage of the lot''s weight that is pure seed and viable, whether it germinates or is hard or dormant, found by multiplying purity by total viable percentage.'),  -- differs on 2026-01-15
    (N'inv', N'SeedLot', N'IsOrganic', N'Indicator that the organic certification status of the lot is Certified organic. Transitional and Conventional lots are not marked.'),  -- differs on 2026-01-15
    (N'inv', N'SeedLot', N'TreatmentCd', N'Material applied to the seed after conditioning, from code set TREAT.'),  -- differs on 2026-01-15
    (N'inv', N'SeedLot', N'ConditionedDate', N'Date on which conditioning of the lot was finished.'),
    (N'inv', N'SeedLot', N'RetestDueDate', N'Last day of the sixth month after the month in which the lot''s latest warm germination test was completed.'),  -- differs on 2026-01-15
    (N'inv', N'SeedLot', N'IsCarryover', N'Indicator that the lot is a carryover lot: one with on-hand weight whose crop year is two or more years before the current crop year.'),  -- missing on 2026-01-15
    (N'inv', N'SeedLot', N'AvailableLb', N'On-hand weight less committed weight of the lot, in pounds, when its status is Available, and zero in any other status. It is the only weight Sales quotes from.'),  -- missing on 2026-01-15
    (N'inv', N'SeedLot', N'OrganicCertCd', N'Standing of the lot under the USDA National Organic Program, from code set ORGCERT.'),  -- missing on 2026-01-15
    (N'inv', N'LotTransaction', N'LotTxnId', N'System-assigned number that identifies a lot transaction.'),
    (N'inv', N'LotTransaction', N'SeedLotId', N'Seed lot whose weight or location the transaction changes.'),
    (N'inv', N'LotTransaction', N'TxnTypeCd', N'Kind of movement or adjustment, from code set TXNTYPE.'),
    (N'inv', N'LotTransaction', N'QtyLb', N'Pounds added to the lot by the transaction, negative when weight leaves the lot.'),
    (N'inv', N'LotTransaction', N'TxnDtm', N'Mountain time at which the transaction took effect.'),
    (N'inv', N'LotTransaction', N'FromLocationId', N'Storage location the seed left.'),
    (N'inv', N'LotTransaction', N'ToLocationId', N'Storage location the seed entered.'),
    (N'inv', N'LotTransaction', N'RefDocNo', N'Number of the receipt, work order or sales order that caused the transaction.'),
    (N'inv', N'LotTransaction', N'EnteredBy', N'Network login of the person or job that entered the transaction.'),
    (N'inv', N'LotHold', N'LotHoldId', N'System-assigned number that identifies a hold.'),  -- missing on 2026-01-15
    (N'inv', N'LotHold', N'SeedLotId', N'Seed lot on which the hold is placed.'),  -- missing on 2026-01-15
    (N'inv', N'LotHold', N'HoldReasonCd', N'Stated reason for which the hold was placed, from code set HOLDRSN.'),  -- missing on 2026-01-15
    (N'inv', N'LotHold', N'PlacedDtm', N'Mountain time at which the hold was placed on the lot.'),  -- missing on 2026-01-15
    (N'inv', N'LotHold', N'PlacedBy', N'Network login of the person who placed the hold.'),  -- missing on 2026-01-15
    (N'inv', N'LotHold', N'ReleasedDtm', N'Mountain time at which the hold was released, blank while the hold is open.'),  -- missing on 2026-01-15
    (N'inv', N'LotHold', N'ReleasedBy', N'Network login of the person who released the hold, blank while the hold is open.'),  -- missing on 2026-01-15
    (N'inv', N'LotHold', N'HoldNote', N'Free-text account of what was found and what must happen before the hold can be released.'),  -- missing on 2026-01-15
    (N'qa', N'GermTest', N'GermTestId', N'System-assigned number that identifies a germination or vigor test.'),
    (N'qa', N'GermTest', N'SeedLotId', N'Seed lot from which the sample was drawn.'),
    (N'qa', N'GermTest', N'LabTestNo', N'Number the seed laboratory writes on the sample envelope and the test card.'),
    (N'qa', N'GermTest', N'TestTypeCd', N'Method used for the test, from code set GERMTYPE.'),
    (N'qa', N'GermTest', N'SampledDate', N'Date on which the sample was drawn from the lot.'),
    (N'qa', N'GermTest', N'CompletedDate', N'Date on which the final seedling count was recorded.'),
    (N'qa', N'GermTest', N'GermPct', N'Percentage of pure seeds in the sample, to two decimals, that produced normal seedlings, leaving out hard seed and dormant seed.'),  -- differs on 2026-01-15
    (N'qa', N'GermTest', N'AbnormalPct', N'Percentage of pure seeds in the sample that produced abnormal seedlings.'),
    (N'qa', N'GermTest', N'DeadPct', N'Percentage of pure seeds in the sample that were dead at the final count.'),
    (N'qa', N'GermTest', N'AnalystInit', N'Initials of the seed analyst who made the final count.'),
    (N'qa', N'GermTest', N'IsRetest', N'Indicator that the lot had an earlier completed test of the same type.'),
    (N'qa', N'GermTest', N'HardSeedPct', N'Percentage of pure seeds in the sample that had not taken up water by the end of the test.'),  -- missing on 2026-01-15
    (N'qa', N'GermTest', N'DormantPct', N'Percentage of pure seeds in the sample that took up water and did not germinate but were shown to be alive by a further test.'),  -- missing on 2026-01-15
    (N'qa', N'GermTest', N'TotalViablePct', N'Percentage of pure seeds in the sample that were alive: germination plus hard seed plus dormant seed.'),  -- missing on 2026-01-15
    (N'qa', N'PurityTest', N'PurityTestId', N'System-assigned number that identifies a purity analysis.'),
    (N'qa', N'PurityTest', N'SeedLotId', N'Seed lot from which the sample was drawn.'),
    (N'qa', N'PurityTest', N'CompletedDate', N'Date on which the seed analyst signed the purity analysis.'),
    (N'qa', N'PurityTest', N'PurePct', N'Percentage by weight of the sample that is seed of the named crop and variety.'),
    (N'qa', N'PurityTest', N'InertPct', N'Percentage by weight of the sample that is chaff, soil, stones or broken seed.'),  -- missing on 2026-01-15
    (N'qa', N'PurityTest', N'OtherCropPct', N'Percentage by weight of the sample that is seed of another crop or variety.'),
    (N'qa', N'PurityTest', N'WeedPct', N'Percentage by weight of the sample that is weed seed.'),
    (N'qa', N'PurityTest', N'NoxiousCount', N'Number of noxious weed seeds found in one pound of the lot.'),
    (N'sal', N'Customer', N'CustomerId', N'System-assigned number that identifies a customer.'),
    (N'sal', N'Customer', N'CustomerNo', N'Number printed on the customer''s order confirmations and invoices.'),
    (N'sal', N'Customer', N'CustomerName', N'Legal name of the customer, as used on invoices.'),
    (N'sal', N'Customer', N'CustomerTypeCd', N'Place of the customer in the seed trade, from code set CUSTTYPE.'),
    (N'sal', N'Customer', N'AccountClassCd', N'Price and payment terms group of the customer, from code set ACCTCLS.'),
    (N'sal', N'Customer', N'CountryCd', N'Two-letter ISO 3166-1 code of the country in the customer''s billing address.'),
    (N'sal', N'Customer', N'CreditLimit', N'Most the customer may owe the company at one time, in U.S. dollars.'),
    (N'sal', N'Customer', N'SalesRepName', N'Company sales representative assigned to the customer.'),  -- missing on 2026-01-15
    (N'sal', N'Customer', N'IsCreditHold', N'Indicator that Accounting has barred the customer''s orders from being allocated or shipped.'),  -- differs on 2026-01-15
    (N'sal', N'SalesOrder', N'SalesOrderId', N'System-assigned number that identifies a sales order.'),
    (N'sal', N'SalesOrder', N'OrderNo', N'Number printed on the order confirmation.'),
    (N'sal', N'SalesOrder', N'CustomerId', N'Customer who placed the order.'),
    (N'sal', N'SalesOrder', N'CustomerPoNo', N'Purchase order number given by the customer.'),  -- missing on 2026-01-15
    (N'sal', N'SalesOrder', N'OrderDate', N'Date on which the company accepted the order.'),
    (N'sal', N'SalesOrder', N'OrderStatusCd', N'Stage the order has reached, from code set ORDSTAT.'),
    (N'sal', N'SalesOrder', N'RequestedDate', N'Date by which the customer asks to receive the order.'),
    (N'sal', N'SalesOrder', N'PromiseDate', N'Latest date on which the company has promised to ship the order.'),
    (N'sal', N'SalesOrder', N'ShipDate', N'Date on which the carrier signs the bill of lading for the order.'),  -- differs on 2026-01-15
    (N'sal', N'SalesOrder', N'InvoiceDate', N'Date printed on the invoice for the order.'),
    (N'sal', N'SalesOrder', N'IsOnTime', N'Indicator that the ship date of the order is on or before its promise date.'),  -- missing on 2026-01-15
    (N'sal', N'SalesOrder', N'BolNo', N'Number the carrier gives the bill of lading for the order, taken from the signed copy.'),  -- missing on 2026-01-15
    (N'sal', N'SalesOrderLine', N'SalesOrderLineId', N'System-assigned number that identifies a sales order line.'),
    (N'sal', N'SalesOrderLine', N'SalesOrderId', N'Sales order the line belongs to.'),
    (N'sal', N'SalesOrderLine', N'LineNbr', N'Position of the line on the order, counted from 1.'),
    (N'sal', N'SalesOrderLine', N'VarietyId', N'Variety ordered.'),
    (N'sal', N'SalesOrderLine', N'SeedLotId', N'Seed lot allocated to the line.'),
    (N'sal', N'SalesOrderLine', N'OrderedLb', N'Pounds of seed the customer ordered on the line.'),
    (N'sal', N'SalesOrderLine', N'ShippedLb', N'Pounds of seed shown for the line on the signed bill of lading.'),  -- differs on 2026-01-15
    (N'sal', N'SalesOrderLine', N'PricePerLb', N'Selling price in U.S. dollars for each pound of seed on the line.'),
    (N'sal', N'SalesOrderLine', N'RequiredPlsPct', N'Lowest pure live seed percentage, found by multiplying purity by total viable percentage, that the customer will accept on the line.');  -- differs on 2026-01-15

IF EXISTS (SELECT 1 FROM @d AS d
           WHERE COLUMNPROPERTY(OBJECT_ID(QUOTENAME(d.SchemaName) + N'.' + QUOTENAME(d.TableName), N'U'),
                                d.ColumnName, 'ColumnId') IS NULL)
    THROW 50001, N'A column listed in this script is not in the database. Nothing was changed.', 1;

DECLARE @s sysname, @t sysname, @c sysname, @new nvarchar(300), @isNew bit,
        @added int = 0, @updated int = 0;

DECLARE cur CURSOR LOCAL STATIC FORWARD_ONLY READ_ONLY FOR
    SELECT d.SchemaName, d.TableName, d.ColumnName, d.Descr,
           CASE WHEN ep.major_id IS NULL THEN 1 ELSE 0 END
    FROM   @d AS d
    JOIN   sys.schemas AS s ON s.name = d.SchemaName
    JOIN   sys.tables  AS t ON t.schema_id = s.schema_id AND t.name = d.TableName
    JOIN   sys.columns AS c ON c.object_id = t.object_id AND c.name = d.ColumnName
    LEFT JOIN sys.extended_properties AS ep
           ON  ep.class = 1 AND ep.major_id = c.object_id
           AND ep.minor_id = c.column_id AND ep.name = N'MS_Description'
    WHERE  ep.major_id IS NULL
       OR  ep.value IS NULL
       OR  CONVERT(varbinary(8000), CONVERT(nvarchar(4000), ep.value))
           <> CONVERT(varbinary(8000), CONVERT(nvarchar(4000), d.Descr));  -- exact, case-sensitive

BEGIN TRANSACTION;
OPEN cur;
FETCH NEXT FROM cur INTO @s, @t, @c, @new, @isNew;
WHILE @@FETCH_STATUS = 0
BEGIN
    IF @isNew = 1
    BEGIN
        EXEC sys.sp_addextendedproperty
             @name = N'MS_Description', @value = @new,
             @level0type = N'SCHEMA', @level0name = @s,
             @level1type = N'TABLE',  @level1name = @t,
             @level2type = N'COLUMN', @level2name = @c;
        SET @added += 1;
    END
    ELSE
    BEGIN
        EXEC sys.sp_updateextendedproperty
             @name = N'MS_Description', @value = @new,
             @level0type = N'SCHEMA', @level0name = @s,
             @level1type = N'TABLE',  @level1name = @t,
             @level2type = N'COLUMN', @level2name = @c;
        SET @updated += 1;
    END;
    FETCH NEXT FROM cur INTO @s, @t, @c, @new, @isNew;
END;
CLOSE cur;
DEALLOCATE cur;
COMMIT TRANSACTION;

PRINT CONCAT(N'Descriptions added: ', @added, N'; updated: ', @updated, N'.');
GO
