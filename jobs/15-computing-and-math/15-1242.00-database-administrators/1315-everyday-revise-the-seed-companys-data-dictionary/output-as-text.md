# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEEDOPS\_Data\_Dictionary\_v3.7.xlsx

[Open the file](output/SEEDOPS_Data_Dictionary_v3.7.xlsx) · Excel workbook, 43 KB

**Sheet: About**

| Kuna Bench Seed Company |   |   |   |   |
|---|---|---|---|---|
| SEEDOPS Data Dictionary |   |   |   |   |
| Version | 3.7 |   |   |   |
| Published | 2026-01-26 |   |   |   |
| Database | SEEDOPS (SQL Server 2019) |   |   |   |
| Standard | DG-STD-02 Data Dictionary Standard, revision 3 |   |   |   |
| Contact | dba@kunabenchseed.com |   |   |   |
| Sheets |   |   |   |   |
| Business Terms | What the company means by its shared terms |   |   |   |
| Tables | What one row of each table stands for |   |   |   |
| Elements | Every column, with its definition, type, rule and steward |   |   |   |
| Code Sets | Every code value and its meaning |   |   |   |
| Change Log | Every change since version 3.4 (earlier log archived) |   |   |   |
| Version history |   |   |   |   |
| Version | Published | Summary | Prepared by | Approved by |
| 3.4 | 2024-04-08 | Carryover lot added; noxious weed seed and field acres redefined. | Lars Sanchez | Noah Santos |
| 3.5 | 2025-02-03 | R2025.01 schema changes; on-time shipment indicator added. | Lars Sanchez | Noah Santos |
| 3.6 | 2025-07-14 | Seed treatment, committed weight and location capacity redefined. | Lars Sanchez | Noah Santos |
| 3.7 | 2026-01-26 | R2026.01 schema changes and January council decisions: crop year, active grower, weights, germination, lot status, holds, organic certification, retest and ship dates, quality stewardship; credit hold added (H2025.11). | Database Administration |   |

**Sheet: Business Terms**

| Term ID | Term | Definition | Synonyms | Subject Area | Steward | Status | Since | Last Changed | Notes |
|---|---|---|---|---|---|---|---|---|---|
| BT-001 | Account class | Grouping of customers that decides which price list and payment terms apply. | Price class | Sales | Lauren Padilla | Current | 3.2 | 3.2 |   |
| BT-002 | Active grower | Grower who holds at least one production contract that is Executed or Completed and whose crop year is no earlier than two years before the current crop year. | Current grower | Grower | Alexis Edwards | Current | 3.2 | 3.7 |   |
| BT-003 | Carryover lot | Seed lot that has on-hand weight and a crop year two or more years before the current crop year. | Old-crop lot | Inventory | Otis Le | Current | 3.4 | 3.7 |   |
| BT-004 | Crop year | Calendar year in which a seed crop is harvested or, until it is harvested, the calendar year in which harvest is planned. The current crop year is the calendar year now in progress. | Contract year | Grower | Alexis Edwards | Current | 3.2 | 3.7 |   |
| BT-005 | Clean weight | Pounds of seed left in a lot when conditioning is finished, before any seed treatment is applied. | Usable weight, clean-out weight | Inventory | Otis Le | Current | 3.2 | 3.7 |   |
| BT-006 | Conditioning | Cleaning, sizing and sorting of field-run seed to remove chaff, dirt, weed seed and damaged seed; what is left is the clean weight. | Milling, cleaning | Inventory | Otis Le | Current | 3.2 | 3.7 |   |
| BT-007 | Germination percentage | Percentage of pure seeds, to two decimals, that produce normal seedlings in a laboratory test under standard conditions; hard seed and dormant seed are not counted. | Germ | Quality | Abebe Duncan | Current | 3.2 | 3.7 |   |
| BT-008 | Hold | Restriction placed on a seed lot for one stated reason; a lot may have more than one at a time. While the hold is open, from the time it is placed until the time it is released, the lot may not be allocated or shipped. | Quarantine | Inventory | Otis Le | Current | 3.2 | 3.7 |   |
| BT-009 | Net received weight | Gross scale weight of a load of seed less the tare weight of its truck or container, in pounds, before any deduction for moisture and before conditioning. | Dirt weight, field-run weight | Grower | Alexis Edwards | Current | 3.2 | 3.7 |   |
| BT-010 | On-hand weight | Pounds of a seed lot that are physically in the company's warehouses, without the weight of containers and whatever the lot status. Seed committed to orders but not yet shipped is included. | Stock, inventory weight | Inventory | Otis Le | Current | 3.2 | 3.7 |   |
| BT-011 | Organic certification status | Standing of a seed lot under the USDA National Organic Program. | Organic | Inventory | Otis Le | Current | 3.2 | 3.7 |   |
| BT-012 | Production contract | Agreement under which a grower raises a seed crop of one variety on a named field for the company in one crop year. | Grow-out contract | Grower | Alexis Edwards | Current | 3.2 | 3.2 |   |
| BT-013 | Proprietary variety | Variety whose seed only the company, or a party it licenses, may produce and sell. | House variety | Reference | Douglas Kaplan | Current | 3.2 | 3.2 |   |
| BT-014 | Pure live seed percentage | Percentage of a seed lot's weight that is pure, viable seed, found by multiplying the purity percentage by the total viable percentage. | PLS | Quality | Abebe Duncan | Current | 3.2 | 3.7 |   |
| BT-015 | Purity percentage | Percentage by weight of a sample that is seed of the named crop and variety, free of inert matter, weed seed and other crop seed. | Pure seed | Quality | Abebe Duncan | Current | 3.2 | 3.7 |   |
| BT-016 | Retest due date | Last day of the sixth month after the month in which a lot's latest warm germination test was completed. | Germ expiry | Quality | Abebe Duncan | Current | 3.2 | 3.7 |   |
| BT-017 | Seed lot | Quantity of seed of one variety, uniform within accepted tolerances, that is identified by one lot number. | Lot | Inventory | Otis Le | Current | 3.2 | 3.2 |   |
| BT-018 | Ship date | Date on which the carrier signs the bill of lading for a sales order. |   | Sales | Lauren Padilla | Current | 3.2 | 3.7 |   |
| BT-019 | Seed treatment | Fungicide, insecticide, coating or other material applied to conditioned seed. | Treatment | Inventory | Otis Le | Current | 3.2 | 3.6 |   |
| BT-020 | Noxious weed seed | Seed of a weed species that the State of Idaho or a destination state lists as noxious. | Noxious | Quality | Abebe Duncan | Current | 3.2 | 3.7 |   |
| BT-021 | Available weight | On-hand weight of a seed lot, in pounds, less the weight committed to orders but not yet shipped, when the lot has status Available. For a lot in any other status it is zero. |   | Inventory | Otis Le | Current | 3.7 | 3.7 |   |
| BT-022 | Total viable percentage | Percentage of pure seeds in a laboratory test that germinate, are hard or are dormant. Hard seed has not taken up water by the end of the test; dormant seed has taken up water without germinating, but a further test shows it to be alive. |   | Quality | Abebe Duncan | Current | 3.7 | 3.7 |   |

**Sheet: Tables**

| Table | Subject Area | Definition | Steward | Status | Since | Last Changed | Notes |
|---|---|---|---|---|---|---|---|
| ref.Crop | Reference | One row for each crop kind the company produces or sells. | Douglas Kaplan | Current | 3.0 | 3.0 |   |
| ref.Variety | Reference | One row for each variety or hybrid the company produces or sells. | Douglas Kaplan | Current | 3.0 | 3.0 |   |
| ref.CodeValue | Reference | One row for each code in each code set used by SEEDOPS. | Douglas Kaplan | Current | 3.2 | 3.2 |   |
| grw.Grower | Grower | One row for each grower or farm business the company contracts with. | Alexis Edwards | Current | 3.0 | 3.0 |   |
| grw.Field | Grower | One row for each grower field that has been offered or used for seed production. | Alexis Edwards | Current | 3.0 | 3.0 |   |
| grw.ProductionContract | Grower | One row for each production contract between the company and a grower. | Alexis Edwards | Current | 3.0 | 3.0 |   |
| grw.HarvestReceipt | Grower | One row for each load of field-run seed weighed in at a company receiving site. | Alexis Edwards | Current | 3.0 | 3.0 |   |
| inv.Location | Inventory | One row for each warehouse bay, cooler or bin area where seed can be stored. | Otis Le | Current | 3.0 | 3.0 |   |
| inv.SeedLot | Inventory | One row for each seed lot, from receipt until it is depleted or discarded. | Otis Le | Current | 3.0 | 3.0 |   |
| inv.LotTransaction | Inventory | One row for each movement or adjustment of weight in a seed lot. | Otis Le | Current | 3.0 | 3.0 |   |
| inv.LotHold | Inventory | One row for each hold placed on a seed lot, whether the hold is open or released. | Otis Le | Current | 3.7 | 3.7 |   |
| qa.GermTest | Quality | One row for each germination or vigor test run on a seed lot. | Abebe Duncan | Current | 3.0 | 3.7 |   |
| qa.PurityTest | Quality | One row for each purity analysis run on a seed lot. | Abebe Duncan | Current | 3.0 | 3.7 |   |
| sal.Customer | Sales | One row for each company or person that buys seed. | Lauren Padilla | Current | 3.0 | 3.0 |   |
| sal.SalesOrder | Sales | One row for each customer order. | Lauren Padilla | Current | 3.0 | 3.0 |   |
| sal.SalesOrderLine | Sales | One row for each variety and lot requested on a customer order. | Lauren Padilla | Current | 3.0 | 3.0 |   |

**Sheet: Elements**

| Element ID | Subject Area | Table | Column | Business Name | Definition | Term ID | Data Type | Nullable | Key | Code Set | Derivation Rule | Steward | Status | Since | Last Changed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E-0001 | Reference | ref.Crop | CropId | Crop Identifier | System-assigned number that identifies a crop kind. |   | int | N | PK |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0002 | Reference | ref.Crop | CropCd | Crop Code | Three-letter company abbreviation for the crop kind, as printed in lot numbers. |   | char(3) | N |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0003 | Reference | ref.Crop | CropName | Crop Name | Common English name of the crop kind. |   | varchar(40) | N |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0004 | Reference | ref.Crop | BotanicalName | Botanical Name | Genus and species of the crop kind. |   | varchar(80) | N |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0005 | Reference | ref.Crop | IsBiennial | Biennial Crop Indicator | Indicator that the crop is planted in one calendar year and harvested in the next. |   | bit | N |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0006 | Reference | ref.Crop | MinGermPct | Minimum Germination | Lowest germination percentage, to two decimals, at which a lot of the crop may be sold. | BT-007 | decimal(5,2) | N |   |   |   | Abebe Duncan | Current | 3.0 | 3.7 |
| E-0007 | Reference | ref.Crop | MinPurityPct | Minimum Purity | Lowest purity percentage at which a lot of the crop may be sold. | BT-015 | decimal(5,2) | N |   |   |   | Abebe Duncan | Current | 3.0 | 3.7 |
| E-0008 | Reference | ref.Variety | VarietyId | Variety Identifier | System-assigned number that identifies a variety. |   | int | N | PK |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0009 | Reference | ref.Variety | CropId | Crop Identifier | Crop kind the variety belongs to. |   | int | N | FK |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0010 | Reference | ref.Variety | VarietyCd | Variety Code | Short company code for the variety, used on field maps and labels. |   | varchar(12) | N |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0011 | Reference | ref.Variety | VarietyName | Variety Name | Variety name. |   | nvarchar(60) | N |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0012 | Reference | ref.Variety | IsProprietary | Proprietary Variety Indicator | Indicator that only the company, or a party it licenses, may produce and sell seed of the variety. | BT-013 | bit | N |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0013 | Reference | ref.Variety | PvpNo | Plant Variety Protection Number | Number of the U.S. Plant Variety Protection certificate issued for the variety. |   | varchar(12) | Y |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0014 | Reference | ref.Variety | SeedsPerLb | Seeds per Pound | Average count of untreated seeds in one pound of the variety. |   | int | Y |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0015 | Reference | ref.Variety | ReleaseYear | Variety Release Year | Calendar year in which the company first offered the variety for sale. |   | smallint | Y |   |   |   | Douglas Kaplan | Current | 3.0 | 3.0 |
| E-0016 | Reference | ref.CodeValue | CodeSetName | Code Set Name | Name of the code set the code belongs to. |   | varchar(12) | N | PK |   |   | Douglas Kaplan | Current | 3.2 | 3.2 |
| E-0017 | Reference | ref.CodeValue | CodeValue | Code Value | Code as it is stored in the tables that use the code set. |   | varchar(6) | N | PK |   |   | Douglas Kaplan | Current | 3.2 | 3.2 |
| E-0018 | Reference | ref.CodeValue | CodeDesc | Code Description | Short label shown for the code on screens and reports. |   | varchar(60) | N |   |   |   | Douglas Kaplan | Current | 3.2 | 3.2 |
| E-0019 | Reference | ref.CodeValue | IsActive | Active Code Indicator | Indicator that the code may still be chosen on new records. |   | bit | N |   |   |   | Douglas Kaplan | Current | 3.2 | 3.2 |
| E-0020 | Reference | ref.CodeValue | SortOrder | Sort Order | Position of the code in pick lists. |   | smallint | N |   |   |   | Douglas Kaplan | Current | 3.2 | 3.2 |
| E-0021 | Grower | grw.Grower | GrowerId | Grower Identifier | System-assigned number that identifies a grower. |   | int | N | PK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0022 | Grower | grw.Grower | GrowerNo | Grower Number | Six-character number printed on the grower's contracts and settlement statements. |   | char(6) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0023 | Grower | grw.Grower | GrowerName | Grower Name | Legal name of the grower or farm business, as it appears on the contract. |   | nvarchar(80) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.7 |
| E-0024 | Grower | grw.Grower | ContactName | Grower Contact Name | Person the field staff call first about the grower's contracts. |   | nvarchar(60) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0025 | Grower | grw.Grower | Phone | Grower Phone | Grower phone. |   | varchar(20) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0026 | Grower | grw.Grower | PagerNo | Grower Pager Number | Pager number of the grower's contact person. |   | varchar(20) | Y |   |   |   | Alexis Edwards | Retired | 3.0 | 3.4 |
| E-0027 | Grower | grw.Grower | Email | Grower Email | Email address to which contracts and settlement statements are sent. |   | varchar(100) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0028 | Grower | grw.Grower | City | Grower City | City of the grower's mailing address. |   | varchar(40) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0029 | Grower | grw.Grower | StateCd | Grower State | Two-letter postal abbreviation of the state in the grower's mailing address. |   | char(2) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0030 | Grower | grw.Grower | IsActive | Active Grower Indicator | Indicator that the grower holds at least one production contract that is Executed or Completed and whose crop year is no earlier than two years before the current crop year. | BT-002 | bit | N |   |   | 1 when any ProductionContract row for the grower has ContractStatusCd 'EXE' or 'CMP' and CropYear &gt;= current calendar year - 2, otherwise 0. Set nightly by grw.usp\_SetGrowerActive. | Alexis Edwards | Current | 3.0 | 3.7 |
| E-0140 | Grower | grw.Grower | W9ReceivedDate | W-9 Received Date | Date on which Accounting received the grower's current IRS Form W-9. |   | date | Y |   |   |   | Alexis Edwards | Current | 3.3 | 3.3 |
| E-0031 | Grower | grw.Grower | CreatedDtm | Grower Created Timestamp | Mountain time at which the grower record was created. |   | datetime2(0) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0032 | Grower | grw.Field | FieldId | Field Identifier | System-assigned number that identifies a field. |   | int | N | PK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0033 | Grower | grw.Field | GrowerId | Grower Identifier | Grower who farms the field. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0034 | Grower | grw.Field | FieldName | Field Name | Name the grower uses for the field. |   | nvarchar(60) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0035 | Grower | grw.Field | CountyName | County Name | County in which the field lies. |   | varchar(30) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0036 | Grower | grw.Field | FsaFarmNo | FSA Farm Number | Farm number assigned by the USDA Farm Service Agency. |   | varchar(10) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0037 | Grower | grw.Field | FsaTractNo | FSA Tract Number | Tract number assigned by the USDA Farm Service Agency within the farm number. |   | varchar(10) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.7 |
| E-0038 | Grower | grw.Field | Acres | Field Acres | Area of the field in acres, as measured by the field staff. |   | decimal(7,2) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.4 |
| E-0039 | Grower | grw.Field | IrrigationCd | Irrigation Method Code | Method by which the field is irrigated, from code set IRRIG. |   | char(1) | N |   | IRRIG |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0040 | Grower | grw.ProductionContract | ContractId | Contract Identifier | System-assigned number that identifies a production contract. |   | int | N | PK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0041 | Grower | grw.ProductionContract | ContractNo | Contract Number | Nine-character number printed on the production contract. | BT-012 | char(9) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0042 | Grower | grw.ProductionContract | GrowerId | Grower Identifier | Grower who signs the contract. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0043 | Grower | grw.ProductionContract | FieldId | Field Identifier | Field on which the crop is to be grown. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0044 | Grower | grw.ProductionContract | VarietyId | Variety Identifier | Variety to be grown under the contract. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0045 | Grower | grw.ProductionContract | CropYear | Contract Crop Year | Calendar year in which the contracted crop is harvested or, until it is harvested, the calendar year in which harvest is planned. | BT-004 | smallint | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.7 |
| E-0046 | Grower | grw.ProductionContract | ContractStatusCd | Contract Status Code | Stage the contract has reached, from code set CONSTAT. |   | char(3) | N |   | CONSTAT |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0047 | Grower | grw.ProductionContract | ContractAcres | Contracted Acres | Acres the grower agrees to plant under the contract. |   | decimal(7,2) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0048 | Grower | grw.ProductionContract | SignedDate | Contract Signed Date | Date on which the second of the two parties signed the contract. |   | date | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0049 | Grower | grw.ProductionContract | PlantedDate | Planted Date | Date on which planting or transplanting of the contracted field was finished. |   | date | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0050 | Grower | grw.ProductionContract | PricePerCleanLb | Grower Price per Pound | Price in U.S. dollars paid to the grower for each pound of clean weight. | BT-005 | decimal(9,4) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.7 |
| E-0051 | Grower | grw.ProductionContract | TargetYieldLbAcre | Target Yield | Clean weight, in pounds per acre, that the contract expects the field to produce. | BT-005 | int | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.7 |
| E-0052 | Grower | grw.HarvestReceipt | ReceiptId | Receipt Identifier | System-assigned number that identifies a harvest receipt. |   | int | N | PK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0053 | Grower | grw.HarvestReceipt | ReceiptNo | Receipt Number | Number printed on the receiving site's scale ticket. |   | varchar(12) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0054 | Grower | grw.HarvestReceipt | ContractId | Contract Identifier | Production contract the load was delivered against. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0055 | Grower | grw.HarvestReceipt | SeedLotId | Seed Lot Identifier | Seed lot into which the load was placed. |   | int | Y | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0056 | Grower | grw.HarvestReceipt | CropYear | Receipt Crop Year | Calendar year in which the delivered crop was harvested. | BT-004 | smallint | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.7 |
| E-0057 | Grower | grw.HarvestReceipt | ReceivedDtm | Received Timestamp | Mountain time at which the loaded truck was weighed in. |   | datetime2(0) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0058 | Grower | grw.HarvestReceipt | GrossLb | Gross Weight | Weight in pounds of the loaded truck or container, as printed on the scale ticket. |   | int | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |

… (99 more rows and more columns in the original file)

**Sheet: Code Sets**

| Code Set | Code | Label | Definition | Used By | Steward | Status | Since | Last Changed | Notes |
|---|---|---|---|---|---|---|---|---|---|
| ACCTCLS | A | Contract pricing | Customer on a negotiated annual price agreement. | sal.Customer.AccountClassCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ACCTCLS | B | List, net 30 | Customer on the published price list with payment due in 30 days. | sal.Customer.AccountClassCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ACCTCLS | C | List, prepaid | Customer on the published price list who pays before shipment. | sal.Customer.AccountClassCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| CONSTAT | DRF | Draft | Contract being written and not yet sent to the grower. | grw.ProductionContract.ContractStatusCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| CONSTAT | SNT | Sent | Contract sent to the grower and not yet signed by both parties. | grw.ProductionContract.ContractStatusCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| CONSTAT | EXE | Executed | Contract signed by both parties and not yet settled. | grw.ProductionContract.ContractStatusCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| CONSTAT | CMP | Completed | Contract settled, with all seed received and the grower paid. | grw.ProductionContract.ContractStatusCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| CONSTAT | CAN | Cancelled | Contract ended by either party before any seed was received. | grw.ProductionContract.ContractStatusCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| CUSTTYPE | CG | Commercial grower | Farm that plants the seed to raise a crop. | sal.Customer.CustomerTypeCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| CUSTTYPE | DL | Dealer | Business that resells the seed in the company's packages. | sal.Customer.CustomerTypeCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| CUSTTYPE | PK | Packet company | Business that repacks the seed under its own label. | sal.Customer.CustomerTypeCd | Lauren Padilla | Current | 3.2 | 3.5 |   |
| CUSTTYPE | SC | Seed company | Seed producer or wholesaler that buys in bulk. | sal.Customer.CustomerTypeCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| GERMTYPE | WG | Warm germination | Standard germination test under the temperature and count days set for the crop. | qa.GermTest.TestTypeCd | Abebe Duncan | Current | 3.2 | 3.7 |   |
| GERMTYPE | CT | Cold test | Vigor test in cold, wet soil, used for sweet corn and beans. | qa.GermTest.TestTypeCd | Abebe Duncan | Current | 3.2 | 3.7 |   |
| GERMTYPE | TZ | Tetrazolium | Quick chemical stain test of seed viability. | qa.GermTest.TestTypeCd | Abebe Duncan | Current | 3.2 | 3.7 |   |
| HOLDRSN | GERM | Germination | Germination percentage below the minimum germination for the crop. | inv.LotHold.HoldReasonCd | Abebe Duncan | Current | 3.7 | 3.7 |   |
| HOLDRSN | PURE | Purity | Purity percentage below the minimum purity for the crop, or noxious weed seed found in the lot. | inv.LotHold.HoldReasonCd | Abebe Duncan | Current | 3.7 | 3.7 |   |
| HOLDRSN | PHYT | Phytosanitary | Phytosanitary certificate still outstanding, or the disease test or field inspection result on which it depends. | inv.LotHold.HoldReasonCd | Abebe Duncan | Current | 3.7 | 3.7 |   |
| HOLDRSN | WGHT | Weight discrepancy | Difference, still under investigation, between the recorded weight of the lot and the weight found on the scale or at a count. | inv.LotHold.HoldReasonCd | Abebe Duncan | Current | 3.7 | 3.7 |   |
| HOLDRSN | CUST | Customer hold | Lot reserved for one customer until that customer approves a sample. | inv.LotHold.HoldReasonCd | Abebe Duncan | Current | 3.7 | 3.7 |   |
| IRRIG | D | Drip | Water applied through buried or surface drip tape. | grw.Field.IrrigationCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| IRRIG | F | Furrow | Water run between rows from a ditch or gated pipe. | grw.Field.IrrigationCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| IRRIG | S | Sprinkler | Water applied by hand line, wheel line, solid set or pivot. | grw.Field.IrrigationCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| LOTSTAT | RCV | Received | Field-run lot weighed in and waiting for conditioning. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| LOTSTAT | CND | In conditioning | Lot being cleaned, sized or sorted. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| LOTSTAT | TST | Awaiting test | Conditioned lot waiting for its first test results, or lot whose retest due date has passed. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.7 |   |
| LOTSTAT | AVL | Available | Lot that meets the minimum germination and minimum purity for its crop, has no open hold and is not past its retest due date. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.7 |   |
| LOTSTAT | HLD | On hold | Lot with at least one open hold. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.7 |   |
| LOTSTAT | OLD | Carryover | Lot still in inventory after the end of the fiscal year in which it was received. | inv.SeedLot.LotStatusCd | Otis Le | Retired | 3.4 | 3.7 | Retired in R2026.01. Replaced by inv.SeedLot.IsCarryover. |
| LOTSTAT | DEP | Depleted | Lot with no weight left after shipment or repacking. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| LOTSTAT | DSC | Discarded | Lot destroyed or sold as non-seed grain or feed. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| ORDSTAT | OPN | Open | Order accepted, with no lot allocated yet. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ORDSTAT | ALC | Allocated | Order with a seed lot allocated to every line. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ORDSTAT | SHP | Shipped | Order for which the carrier has signed the bill of lading, whether or not it has been invoiced. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.7 |   |
| ORDSTAT | CLS | Closed | Shipped order paid in full. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ORDSTAT | CAN | Cancelled | Order cancelled before shipment. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ORGCERT | OG | Certified organic | Lot grown on certified organic land by a grower whose current organic certificate is on file. | inv.SeedLot.OrganicCertCd | Otis Le | Current | 3.7 | 3.7 |   |
| ORGCERT | TR | Transitional | Lot from land that has been under organic management for less than the 36 months that certification requires; the seed may not be sold or labeled as organic. | inv.SeedLot.OrganicCertCd | Otis Le | Current | 3.7 | 3.7 |   |
| ORGCERT | CV | Conventional | Lot that is neither certified organic nor transitional. | inv.SeedLot.OrganicCertCd | Otis Le | Current | 3.7 | 3.7 |   |
| SITE | BOI | Boise | Headquarters warehouse and seed laboratory, Boise. | inv.Location.SiteCd | Otis Le | Current | 3.2 | 3.6 |   |
| SITE | CAL | Caldwell | Conditioning plant and bulk warehouse, Caldwell. | inv.Location.SiteCd | Otis Le | Current | 3.2 | 3.6 |   |
| SITE | ONT | Ontario | Receiving station, Ontario, Oregon. | inv.Location.SiteCd | Otis Le | Current | 3.2 | 3.6 |   |
| TREAT | NONE | Untreated | No material applied after conditioning. | inv.SeedLot.TreatmentCd | Otis Le | Current | 3.2 | 3.2 |   |
| TREAT | FUNG | Fungicide | Fungicide only. | inv.SeedLot.TreatmentCd | Otis Le | Current | 3.2 | 3.2 |   |
| TREAT | FUIN | Fungicide and insecticide | Fungicide and insecticide applied together. | inv.SeedLot.TreatmentCd | Otis Le | Current | 3.2 | 3.2 |   |
| TREAT | PELL | Pelleted | Clay or polymer coating that gives the seed a uniform size and shape. | inv.SeedLot.TreatmentCd | Otis Le | Current | 3.5 | 3.5 |   |
| TREAT | BIOL | Biological | Live microbial product, such as an inoculant, applied without any chemical. | inv.SeedLot.TreatmentCd | Otis Le | Current | 3.7 | 3.7 |   |
| TXNTYPE | RCV | Receipt | Field-run seed added to the lot from a harvest receipt. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.2 |   |
| TXNTYPE | CND | Conditioning loss | Weight removed from the lot when conditioning is finished and the clean weight is known. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.7 |   |
| TXNTYPE | TRF | Transfer | Seed moved between storage locations with no change in weight. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.2 |   |
| TXNTYPE | ADJ | Adjustment | Correction after a physical count or a weighing error. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.2 |   |
| TXNTYPE | SHP | Shipment | Weight removed from the lot when the carrier signs the bill of lading for the order. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.7 |   |
| TXNTYPE | DSC | Discard | Weight removed from the lot because the seed was destroyed or sold as non-seed. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.2 |   |

**Sheet: Change Log**

| Change ID | Version | Date | Entry Type | Entry | Attribute | Old Value | New Value | Authority |
|---|---|---|---|---|---|---|---|---|
| CHG-0187 | 3.4 | 2024-04-08 | Element | grw.Grower.PagerNo | Status | Current | Retired | R2024.03 |
| CHG-0188 | 3.4 | 2024-04-08 | Element | inv.SeedLot.IsCarryover | Entry added |   |   | DGC-2024-02 |
| CHG-0189 | 3.4 | 2024-04-08 | Term | BT-003 Carryover lot | Entry added |   |   | DGC-2024-02 |
| CHG-0190 | 3.4 | 2024-04-08 | Code | LOTSTAT.OLD | Entry added |   |   | DGC-2024-02 |
| CHG-0191 | 3.4 | 2024-04-08 | Element | grw.Field.Acres | Definition | Acres in the field. | Area of the field in acres, as measured by the field staff. | DGC-2024-03 |
| CHG-0192 | 3.4 | 2024-04-08 | Element | qa.PurityTest.NoxiousCount | Definition | Noxious weed seeds found. | Number of noxious weed seeds found in one pound of the lot. | DGC-2024-04 |
| CHG-0193 | 3.4 | 2024-04-08 | Term | BT-020 Noxious weed seed | Definition | Seed of a weed on the Idaho noxious list. | Seed of a weed species that the State of Idaho or a destination state lists as noxious. | DGC-2024-04 |
| CHG-0194 | 3.5 | 2025-02-03 | Element | sal.Customer.SalesRegionCd | Status | Current | Retired | R2025.01 |
| CHG-0195 | 3.5 | 2025-02-03 | Element | sal.Customer.SalesRepName | Entry added |   |   | R2025.01 |
| CHG-0196 | 3.5 | 2025-02-03 | Element | sal.SalesOrder.IsOnTime | Entry added |   |   | DGC-2025-01 |
| CHG-0197 | 3.5 | 2025-02-03 | Element | sal.SalesOrder.PromiseDate | Definition | Date promised to the customer. | Latest date on which the company has promised to ship the order. | DGC-2025-01 |
| CHG-0198 | 3.5 | 2025-02-03 | Element | sal.Customer.CustomerName | Data Type | varchar(60) | nvarchar(80) | R2025.01 |
| CHG-0199 | 3.5 | 2025-02-03 | Code | TREAT.PELL | Entry added |   |   | R2025.01 |
| CHG-0200 | 3.5 | 2025-02-03 | Code | CUSTTYPE.PK | Definition | Packet seed seller. | Business that repacks the seed under its own label. | DGC-2025-02 |
| CHG-0201 | 3.6 | 2025-07-14 | Element | inv.Location.CapacityLb | Definition | Capacity in pounds. | Most seed, in pounds, that may be stored in the location under the fire plan. | DGC-2025-06 |
| CHG-0202 | 3.6 | 2025-07-14 | Element | inv.SeedLot.CommittedLb | Definition | Pounds on order. | Pounds of the lot allocated to sales order lines that have not shipped. | DGC-2025-07 |
| CHG-0203 | 3.6 | 2025-07-14 | Element | sal.SalesOrder.PromiseDate | Business Name | Promised Delivery Date | Promise Date | DGC-2025-08 |
| CHG-0204 | 3.6 | 2025-07-14 | Term | BT-019 Seed treatment | Definition | Chemical applied to seed. | Fungicide, insecticide, coating or other material applied to conditioned seed. | DGC-2025-09 |
| CHG-0205 | 3.6 | 2025-07-14 | Element | inv.SeedLot.TreatmentCd | Definition | Chemical applied to the lot, from code set TREAT. | Material applied to the seed after conditioning, from code set TREAT. | DGC-2025-09 |
| CHG-0206 | 3.6 | 2025-07-14 | Code | SITE (3 codes) | Steward | Douglas Kaplan | Otis Le | DGC-2025-10 |
| CHG-0207 | 3.7 | 2026-01-26 | Term | BT-002 Active grower | Definition | Grower who has signed at least one production contract, of any status, in the last five fiscal years. | Grower who holds at least one production contract that is Executed or Completed and whose crop year is no earlier than two years before the current crop year. | DGC-2026-02 |
| CHG-0208 | 3.7 | 2026-01-26 | Term | BT-003 Carryover lot | Definition | Seed lot still in inventory after the end of the fiscal year in which it was received, shown by lot status OLD. | Seed lot that has on-hand weight and a crop year two or more years before the current crop year. | DGC-2026-05 |
| CHG-0209 | 3.7 | 2026-01-26 | Term | BT-004 Crop year | Definition | Company fiscal year, July 1 through June 30, in which a seed crop is planted. | Calendar year in which a seed crop is harvested or, until it is harvested, the calendar year in which harvest is planned. The current crop year is the calendar year now in progress. | DGC-2026-01 |
| CHG-0210 | 3.7 | 2026-01-26 | Term | BT-005 Clean weight | Term | Usable weight | Clean weight | DGC-2026-03 |
| CHG-0211 | 3.7 | 2026-01-26 | Term | BT-005 Clean weight | Definition | Pounds of seed left after cleaning. | Pounds of seed left in a lot when conditioning is finished, before any seed treatment is applied. | DGC-2026-03 |
| CHG-0212 | 3.7 | 2026-01-26 | Term | BT-005 Clean weight | Synonyms | Clean-out weight | Usable weight, clean-out weight | DGC-2026-03 |
| CHG-0213 | 3.7 | 2026-01-26 | Term | BT-006 Conditioning | Definition | Cleaning, sizing and sorting of field-run seed to remove chaff, dirt, weed seed and damaged seed; what is left is the usable weight. | Cleaning, sizing and sorting of field-run seed to remove chaff, dirt, weed seed and damaged seed; what is left is the clean weight. | DGC-2026-03 |
| CHG-0214 | 3.7 | 2026-01-26 | Term | BT-007 Germination percentage | Definition | Percentage of pure seeds, to the whole percent, that produce normal seedlings in a laboratory test under standard conditions. | Percentage of pure seeds, to two decimals, that produce normal seedlings in a laboratory test under standard conditions; hard seed and dormant seed are not counted. | DGC-2026-04 |
| CHG-0215 | 3.7 | 2026-01-26 | Term | BT-008 Hold | Definition | Restriction that stops a seed lot from being shipped. | Restriction placed on a seed lot for one stated reason; a lot may have more than one at a time. While the hold is open, from the time it is placed until the time it is released, the lot may not be allocated or shipped. | DGC-2026-06 |
| CHG-0216 | 3.7 | 2026-01-26 | Term | BT-009 Net received weight | Term | Dirt weight | Net received weight | DGC-2026-03 |
| CHG-0217 | 3.7 | 2026-01-26 | Term | BT-009 Net received weight | Definition | Pounds of seed delivered by the grower. | Gross scale weight of a load of seed less the tare weight of its truck or container, in pounds, before any deduction for moisture and before conditioning. | DGC-2026-03 |
| CHG-0218 | 3.7 | 2026-01-26 | Term | BT-009 Net received weight | Synonyms | Field-run weight | Dirt weight, field-run weight | DGC-2026-03 |
| CHG-0219 | 3.7 | 2026-01-26 | Term | BT-010 On-hand weight | Definition | Pounds of a seed lot that can be sold. | Pounds of a seed lot that are physically in the company's warehouses, without the weight of containers and whatever the lot status. Seed committed to orders but not yet shipped is included. | DGC-2026-03 |
| CHG-0220 | 3.7 | 2026-01-26 | Term | BT-011 Organic certification status | Term | Organic lot | Organic certification status | DGC-2026-07 |
| CHG-0221 | 3.7 | 2026-01-26 | Term | BT-011 Organic certification status | Definition | Seed lot that was grown organically. | Standing of a seed lot under the USDA National Organic Program. | DGC-2026-07 |
| CHG-0222 | 3.7 | 2026-01-26 | Term | BT-014 Pure live seed percentage | Definition | Percentage of a seed lot's weight that is pure seed that germinates, found by multiplying purity by germination. | Percentage of a seed lot's weight that is pure, viable seed, found by multiplying the purity percentage by the total viable percentage. | DGC-2026-04 |
| CHG-0223 | 3.7 | 2026-01-26 | Term | BT-016 Retest due date | Definition | Last day of the ninth month after the month in which a lot's latest germination test was completed. | Last day of the sixth month after the month in which a lot's latest warm germination test was completed. | DGC-2026-08 |
| CHG-0224 | 3.7 | 2026-01-26 | Term | BT-018 Ship date | Definition | Date on which a sales order is invoiced. | Date on which the carrier signs the bill of lading for a sales order. | DGC-2026-09 |
| CHG-0225 | 3.7 | 2026-01-26 | Term | BT-018 Ship date | Synonyms | Invoice date |   | DGC-2026-09 |
| CHG-0226 | 3.7 | 2026-01-26 | Term | BT-021 Available weight | Entry added |   |   | DGC-2026-03 |
| CHG-0227 | 3.7 | 2026-01-26 | Term | BT-022 Total viable percentage | Entry added |   |   | DGC-2026-04 |
| CHG-0228 | 3.7 | 2026-01-26 | Term | All entries of Layla Bell (5 terms) | Steward | Layla Bell | Abebe Duncan | DGC-2026-10 |
| CHG-0229 | 3.7 | 2026-01-26 | Table | inv.LotHold | Entry added |   |   | DGC-2026-06; R2026.01 |
| CHG-0230 | 3.7 | 2026-01-26 | Table | All entries of Layla Bell (2 tables) | Steward | Layla Bell | Abebe Duncan | DGC-2026-10 |
| CHG-0231 | 3.7 | 2026-01-26 | Element | ref.Crop.MinGermPct | Definition | Lowest germination percentage, in whole percent, at which a lot of the crop may be sold. | Lowest germination percentage, to two decimals, at which a lot of the crop may be sold. | DGC-2026-04; R2026.01 |
| CHG-0232 | 3.7 | 2026-01-26 | Element | ref.Crop.MinGermPct | Data Type | tinyint | decimal(5,2) | R2026.01 |
| CHG-0233 | 3.7 | 2026-01-26 | Element | grw.Grower.GrowerName | Data Type | varchar(40) | nvarchar(80) | R2026.01 |
| CHG-0234 | 3.7 | 2026-01-26 | Element | grw.Grower.IsActive | Definition | Indicator that the grower has signed at least one production contract, of any status, in the last five fiscal years. | Indicator that the grower holds at least one production contract that is Executed or Completed and whose crop year is no earlier than two years before the current crop year. | DGC-2026-02 |
| CHG-0235 | 3.7 | 2026-01-26 | Element | grw.Grower.IsActive | Derivation Rule | 1 when any ProductionContract row for the grower has SignedDate in the last five fiscal years, otherwise 0. Set nightly by grw.usp\_SetGrowerActive. | 1 when any ProductionContract row for the grower has ContractStatusCd 'EXE' or 'CMP' and CropYear &gt;= current calendar year - 2, otherwise 0. Set nightly by grw.usp\_SetGrowerActive. | DGC-2026-02; R2026.01 |
| CHG-0236 | 3.7 | 2026-01-26 | Element | grw.Field.FsaTractNo | Nullable | Y | N | R2026.01 |
| CHG-0237 | 3.7 | 2026-01-26 | Element | grw.ProductionContract.CropYear | Definition | Company fiscal year, July 1 through June 30, in which the contracted crop is planted. | Calendar year in which the contracted crop is harvested or, until it is harvested, the calendar year in which harvest is planned. | DGC-2026-01 |
| CHG-0238 | 3.7 | 2026-01-26 | Element | grw.ProductionContract.PricePerCleanLb | Definition | Price in U.S. dollars paid to the grower for each pound of usable weight. | Price in U.S. dollars paid to the grower for each pound of clean weight. | DGC-2026-03 |
| CHG-0239 | 3.7 | 2026-01-26 | Element | grw.ProductionContract.TargetYieldLbAcre | Definition | Usable weight, in pounds per acre, that the contract expects the field to produce. | Clean weight, in pounds per acre, that the contract expects the field to produce. | DGC-2026-03 |
| CHG-0240 | 3.7 | 2026-01-26 | Element | grw.HarvestReceipt.CropYear | Definition | Fiscal year in which the delivered crop was planted. | Calendar year in which the delivered crop was harvested. | DGC-2026-01 |
| CHG-0241 | 3.7 | 2026-01-26 | Element | grw.HarvestReceipt.NetLb | Business Name | Load Dirt Weight | Load Net Received Weight | DGC-2026-03 |
| CHG-0242 | 3.7 | 2026-01-26 | Element | grw.HarvestReceipt.NetLb | Definition | Dirt weight of the load in pounds. | Gross scale weight of the load less the tare weight of its truck or container, in pounds, before any deduction for moisture and before conditioning. | DGC-2026-03 |
| CHG-0243 | 3.7 | 2026-01-26 | Element | grw.HarvestReceipt.MoisturePct | Definition | Moisture in the load at receipt, as a percentage of its dirt weight. | Moisture in the load at receipt, as a percentage of its net received weight. | DGC-2026-03 |
| CHG-0244 | 3.7 | 2026-01-26 | Element | inv.SeedLot.CropYear | Definition | Fiscal year of the contract under which the lot was grown. | Calendar year in which the seed in the lot was harvested. | DGC-2026-01 |
| CHG-0245 | 3.7 | 2026-01-26 | Element | inv.SeedLot.BinNo | Status | Current | Retired | R2026.01 |

… (61 more rows in the original file)

## SEEDOPS\_descriptions\_v3.7.sql

[Open the file](output/SEEDOPS_descriptions_v3.7.sql) · SQL code, 14 KB

```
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
```
