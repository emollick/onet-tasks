# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DG-STD-02\_Data\_Dictionary\_Standard\_rev3.pdf

[Open the file](inputs/DG-STD-02_Data_Dictionary_Standard_rev3.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
DG-STD-02 Data Dictionary Standard, revision 3
Page 1
DG-STD-02 Data Dictionary Standard
Kuna Bench Seed Company. Revision 3, effective March 3, 2025. Owner: Noah Santos, Database
Administration.
1. Purpose
The SEEDOPS data dictionary is the company’s official statement of what its data means. Where a
report, a screen or a procedure disagrees with it, the dictionary is right until the Data Governance
Council changes it. The council decides meaning. Database Administration writes the entries and
publishes them.
2. Writing definitions
2.1
Start with a noun phrase that says what the thing is. Do not start with “This column”, “Contains” or
“Used for”. A single sentence is best; two is the limit.
2.2
Say more than the name says. “Contract date: the date of the contract” is not a definition.
2.3
For a quantity, give the unit. For a date or time, name the event that sets it. For an indicator, say
what is true when it is 1. For a percentage, say what it is a percentage of.
2.4
For a coded column, name the code set. Do not list the codes; each code has its own definition in
Code Sets.
2.5
Keep formulas, job names and column names in Derivation Rule, not in the definition. The
definition says what the result means to the business.
2.6
Use the preferred term from Business Terms, never a synonym. An element or code that carries
a business term takes the meaning from that term’s definition, in the same words as far as they
fit.
2.7
Leave history out. The definition says what the data means now. What it used to mean is in the
Change Log.
2.8
Keep a definition to 300 characters or fewer, in plain text, ending with a period.
Entry
Not accepted
Accepted
grw.Field.Acres
Acres in the field.
Area of the field in acres, as measured by the
field staff.
sal.SalesOrder.PromiseDate
Date promised to the
customer.
Latest date on which the company has
promised to ship the order.
sal.SalesOrder.OrderStatusCd
OPN, ALC, SHP, CLS or CAN.
Stage the order has reached, from code set
ORDSTAT.
3. Other attributes
3.1
Data Type and Nullable follow the production catalog. Write types as they are declared, for
example nvarchar(80) or decimal(9,4).
3.2
Key shows PK or FK. Term ID is filled in when the element carries a business term. Code Set is
filled in for every coded column. Derivation Rule is filled in for every computed column and every
column that a procedure sets by rule.

--- page 2 of 2 ---
DG-STD-02 Data Dictionary Standard, revision 3
Page 2
3.3
Business Name uses the preferred term and is unique within its table.
3.4
New entries take the next free number in their series. Numbers are never reused or reassigned.
New elements go with the other columns of their table.
3.5
The steward is the steward of the subject area unless the council names someone else.
4. Status
Status
Meaning
Current
In use.
Deprecated
Still in the database but to be removed. Notes names the replacement and the release in
which the entry will go. The definition still has to be right.
Retired
No longer in the database or no longer allowed. The row stays where it is, with its definition as
it stood. Notes gives the release and the replacement, or says there is none.
No row is ever deleted.
5. Versions and the Change Log
5.1
A round of council decisions or a schema release raises the version by 0.1. A new subject area
raises it to the next whole number.
5.2
Since is the version in which an entry first appeared. Last Changed is the version in which any
attribute of the entry last changed. Entries that did not change keep their old value.
5.3
The Change Log gets one row for each attribute changed, with the old value, the new value and
the authority (council decision number, release or hotfix number). Where two authorities apply,
give both. Notes, Since and Last Changed are not logged.
5.4
A new entry gets one row, with “Entry added” as the attribute and the old and new values left
blank.
5.5
Where the same change is made to a whole group of entries, such as a handover between
stewards, log it with one row for each sheet affected and give the number of entries in the Entry
column.
5.6
The date of a log row is the publication date of the version.
5.7
Add a line to Version history on the About sheet. Approved by stays blank until the DBA manager
has signed off.
6. Descriptions in the database
6.1
Every column in the database carries its dictionary definition, word for word, as the extended
property MS_Description. This is what developers and report writers see in their tools. Only
column definitions are kept there; terms, tables and codes are in the dictionary alone.
6.2
Each version goes out with a T-SQL script that brings the database into line with it. The script
sets MS_Description on every column where the description is missing or differs from the
dictionary, and leaves the others alone. It changes nothing else, and it can be run twice without
an error.
```

## DGC\_Minutes\_2026-01-06.docx

[Open the file](inputs/DGC_Minutes_2026-01-06.docx) · Word document, 40 KB

**Kuna Bench Seed Company**

| **Meeting**  | Tuesday, January 6, 2026, 1:30 to 3:10 p.m., Boise lab conference room                                                                                                                                              |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Chair**    | Douglas Kaplan, Operations                                                                                                                                                                                          |
| **Present**  | Alexis Edwards (Grower Services), Otis Le (Inventory and Warehousing), Layla Bell (Quality), Abebe Duncan (Quality), Lauren Padilla (Sales Operations), Noah Santos (IT, DBA manager), Jin Gordon (IT, development) |
| **Minutes**  | Lars Sanchez, DBA                                                                                                                                                                                                   |
| **Approved** | By email vote, January 9, 2026, all in favor                                                                                                                                                                        |

The council settled these points in the December working sessions so that development could build release R2026.01. This meeting ratified them. What is recorded here is the meaning. The wording of the dictionary entries is left to Database Administration under DG-STD-02.

#### Decisions

##### DGC-2026-01 Crop year

Grower Services and the warehouse have been using two different years. Onions planted in August 2024 and harvested in August 2025 were in one fiscal year for the contract and another for the lot. From now on the crop year is the calendar year in which the seed is harvested. When the crop was planted and when the contract was signed make no difference. Carrots planted in August 2025 for harvest in September 2026 are crop year 2026. Before harvest, the planned harvest year is used.

The current crop year is the calendar year we are in. It changes on January 1.

Existing rows have been recalculated, so the one meaning holds for every row, old or new. It applies wherever the dictionary speaks of a crop year.

##### DGC-2026-02 Active grower

A grower is active when they hold at least one production contract that is Executed or Completed and whose crop year is no earlier than two years before the current crop year. In 2026 that means crop years 2024, 2025, 2026 and any later year already contracted. Drafts, unsigned and cancelled contracts no longer count.

##### DGC-2026-03 Weights

All weights are in pounds. Otis asked for one name for each weight and an end to the old ones in anything the company publishes.

- **Net received weight:** replaces “dirt weight”. The gross scale weight of a load less the tare of the truck or container, before any deduction for moisture and before conditioning. “Dirt weight” and “field-run weight” stay on as synonyms only.

- **Clean weight:** replaces “usable weight”. What is left of a lot when conditioning is finished, before any treatment or coating goes on. “Usable weight” and “clean-out weight” stay on as synonyms only.

- **On-hand weight:** everything of the lot that is physically in our warehouses, without the weight of its containers. It includes seed already committed to orders but not yet shipped, and it does not depend on lot status. A lot on hold still has an on-hand weight.

- **Available weight:** a new term. On-hand weight less committed weight for a lot in status Available. For a lot in any other status it is zero. Lauren wants this to be the only figure Sales quotes from.

Every entry that uses one of the two replaced names is to use the new one.

##### DGC-2026-04 Germination, total viable and pure live seed

Germination percentage counts normal seedlings only. It leaves out hard seed and dormant seed. The lab now reports it to two decimals rather than to the whole percent.

Total viable percentage is a new term: germination plus hard seed plus dormant seed. Hard seeds are those that have not taken up water by the end of the test. Dormant seeds are those that took up water and did not germinate but are shown to be alive by a further test.

Pure live seed percentage is now purity multiplied by total viable, not by germination alone. This matters for alfalfa and clover. Onion, carrot and sweet corn do not change. The same meaning applies to what a customer asks for on an order.

Minimum germination for a crop is still judged against germination, not total viable.

##### DGC-2026-05 Lot status and carryover

- **Available:** the lot has met the crop’s minimum germination and minimum purity, has no open hold, and is not past its retest due date.

- **Awaiting test:** now covers two cases, a conditioned lot waiting for its first results and a lot whose retest due date has passed.

- **On hold:** the lot has at least one open hold. The reason is kept with the hold, not in the status.

- **Carryover:** status OLD is retired. Being carryover is a matter of age and not of status. A carryover lot is one with weight on hand whose crop year is two or more years before the current crop year. Seed harvested in 2025 is not carryover during 2026; it becomes carryover on January 1, 2027.

Received, In conditioning, Depleted and Discarded stay as they are.

##### DGC-2026-06 Holds and hold reasons

A hold is a restriction placed on a lot for one stated reason. While it is open the lot may not be allocated or shipped. It is open from the time it is placed until the time it is released. A lot may have more than one open hold. The reasons are:

- **GERM:** germination is below the minimum for the crop.

- **PURE:** purity is below the minimum for the crop, or noxious weed seed was found.

- **PHYT:** waiting for a phytosanitary certificate, or for the disease test or field inspection result the certificate depends on.

- **WGHT:** the weight on record and the weight found on the scale or at a count do not agree, and the difference is being looked into.

- **CUST:** set aside for one customer until that customer approves a sample.

The LotHold table and its columns belong to Otis. The hold reason codes belong to Quality.

##### DGC-2026-07 Organic certification

Yes or no is not enough, because seed from land in transition is sold differently. The term “Organic lot” becomes “Organic certification status”: the standing of a lot under the USDA National Organic Program. “Organic” stays as a synonym. There are three codes, all owned by Otis:

- **OG, Certified organic:** grown on certified organic land, with the grower’s current certificate on file.

- **TR, Transitional:** grown on land under organic management that has not yet completed the 36 months needed for certification. May not be sold or labeled as organic.

- **CV, Conventional:** every other lot.

The old yes/no column stays until R2026.07 for the label printer and is read-only. It is yes for certified organic lots and no for transitional and conventional lots. Nobody is to build anything new on it.

##### DGC-2026-08 Retest due date

Shortened from nine months to six. The retest due date is the last day of the sixth month after the month in which the lot’s latest warm germination test was completed. A test completed on January 14, 2026 gives July 31, 2026.

##### DGC-2026-09 Ship date

The ship date is the date on which the carrier signs the bill of lading, which is when the seed leaves our hands. It is no longer the invoice date. “Invoice date” is therefore not a synonym for it. Four things follow from the same event:

- **On-time:** an order is on time when its ship date is on or before its promise date.

- **Shipped order status:** the order takes this status when the bill of lading is signed, whether or not it has been invoiced.

- **Shipped weight:** the pounds on the signed bill of lading for the line, not the pounds invoiced.

- **Shipment transaction:** the weight comes off the lot when the bill of lading is signed.

##### DGC-2026-10 Quality stewardship

Layla Bell moves to plant breeding on January 26. Abebe Duncan takes over as steward of every dictionary entry that now shows Layla, whatever sheet or subject area it is in, and is steward of the new quality entries from this round.

#### Deferred

Account class. Lauren proposed splitting class B into two payment terms. Accounting has not agreed. Back on the agenda in April. The current entries stand.

#### Next meeting

Tuesday, April 7, 2026, 1:30 p.m.

## R2026.01\_deploy.sql

[Open the file](inputs/R2026.01_deploy.sql) · SQL code, 10 KB

```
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
```

## SEEDOPS\_Data\_Dictionary\_v3.6.xlsx

[Open the file](inputs/SEEDOPS_Data_Dictionary_v3.6.xlsx) · Excel workbook, 32 KB

**Sheet: About**

| Kuna Bench Seed Company |   |   |   |   |
|---|---|---|---|---|
| SEEDOPS Data Dictionary |   |   |   |   |
| Version | 3.6 |   |   |   |
| Published | 2025-07-14 |   |   |   |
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

**Sheet: Business Terms**

| Term ID | Term | Definition | Synonyms | Subject Area | Steward | Status | Since | Last Changed | Notes |
|---|---|---|---|---|---|---|---|---|---|
| BT-001 | Account class | Grouping of customers that decides which price list and payment terms apply. | Price class | Sales | Lauren Padilla | Current | 3.2 | 3.2 |   |
| BT-002 | Active grower | Grower who has signed at least one production contract, of any status, in the last five fiscal years. | Current grower | Grower | Alexis Edwards | Current | 3.2 | 3.2 |   |
| BT-003 | Carryover lot | Seed lot still in inventory after the end of the fiscal year in which it was received, shown by lot status OLD. | Old-crop lot | Inventory | Otis Le | Current | 3.4 | 3.4 |   |
| BT-004 | Crop year | Company fiscal year, July 1 through June 30, in which a seed crop is planted. | Contract year | Grower | Alexis Edwards | Current | 3.2 | 3.2 |   |
| BT-005 | Usable weight | Pounds of seed left after cleaning. | Clean-out weight | Inventory | Otis Le | Current | 3.2 | 3.2 |   |
| BT-006 | Conditioning | Cleaning, sizing and sorting of field-run seed to remove chaff, dirt, weed seed and damaged seed; what is left is the usable weight. | Milling, cleaning | Inventory | Otis Le | Current | 3.2 | 3.2 |   |
| BT-007 | Germination percentage | Percentage of pure seeds, to the whole percent, that produce normal seedlings in a laboratory test under standard conditions. | Germ | Quality | Layla Bell | Current | 3.2 | 3.2 |   |
| BT-008 | Hold | Restriction that stops a seed lot from being shipped. | Quarantine | Inventory | Otis Le | Current | 3.2 | 3.2 |   |
| BT-009 | Dirt weight | Pounds of seed delivered by the grower. | Field-run weight | Grower | Alexis Edwards | Current | 3.2 | 3.2 |   |
| BT-010 | On-hand weight | Pounds of a seed lot that can be sold. | Stock, inventory weight | Inventory | Otis Le | Current | 3.2 | 3.2 |   |
| BT-011 | Organic lot | Seed lot that was grown organically. | Organic | Inventory | Otis Le | Current | 3.2 | 3.2 |   |
| BT-012 | Production contract | Agreement under which a grower raises a seed crop of one variety on a named field for the company in one crop year. | Grow-out contract | Grower | Alexis Edwards | Current | 3.2 | 3.2 |   |
| BT-013 | Proprietary variety | Variety whose seed only the company, or a party it licenses, may produce and sell. | House variety | Reference | Douglas Kaplan | Current | 3.2 | 3.2 |   |
| BT-014 | Pure live seed percentage | Percentage of a seed lot's weight that is pure seed that germinates, found by multiplying purity by germination. | PLS | Quality | Layla Bell | Current | 3.2 | 3.2 |   |
| BT-015 | Purity percentage | Percentage by weight of a sample that is seed of the named crop and variety, free of inert matter, weed seed and other crop seed. | Pure seed | Quality | Layla Bell | Current | 3.2 | 3.2 |   |
| BT-016 | Retest due date | Last day of the ninth month after the month in which a lot's latest germination test was completed. | Germ expiry | Quality | Layla Bell | Current | 3.2 | 3.2 |   |
| BT-017 | Seed lot | Quantity of seed of one variety, uniform within accepted tolerances, that is identified by one lot number. | Lot | Inventory | Otis Le | Current | 3.2 | 3.2 |   |
| BT-018 | Ship date | Date on which a sales order is invoiced. | Invoice date | Sales | Lauren Padilla | Current | 3.2 | 3.2 |   |
| BT-019 | Seed treatment | Fungicide, insecticide, coating or other material applied to conditioned seed. | Treatment | Inventory | Otis Le | Current | 3.2 | 3.6 |   |
| BT-020 | Noxious weed seed | Seed of a weed species that the State of Idaho or a destination state lists as noxious. | Noxious | Quality | Layla Bell | Current | 3.2 | 3.4 |   |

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
| qa.GermTest | Quality | One row for each germination or vigor test run on a seed lot. | Layla Bell | Current | 3.0 | 3.0 |   |
| qa.PurityTest | Quality | One row for each purity analysis run on a seed lot. | Layla Bell | Current | 3.0 | 3.0 |   |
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
| E-0006 | Reference | ref.Crop | MinGermPct | Minimum Germination | Lowest germination percentage, in whole percent, at which a lot of the crop may be sold. | BT-007 | tinyint | N |   |   |   | Layla Bell | Current | 3.0 | 3.0 |
| E-0007 | Reference | ref.Crop | MinPurityPct | Minimum Purity | Lowest purity percentage at which a lot of the crop may be sold. | BT-015 | decimal(5,2) | N |   |   |   | Layla Bell | Current | 3.0 | 3.0 |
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
| E-0023 | Grower | grw.Grower | GrowerName | Grower Name | Legal name of the grower or farm business, as it appears on the contract. |   | varchar(40) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0024 | Grower | grw.Grower | ContactName | Grower Contact Name | Person the field staff call first about the grower's contracts. |   | nvarchar(60) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0025 | Grower | grw.Grower | Phone | Grower Phone | Grower phone. |   | varchar(20) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0026 | Grower | grw.Grower | PagerNo | Grower Pager Number | Pager number of the grower's contact person. |   | varchar(20) | Y |   |   |   | Alexis Edwards | Retired | 3.0 | 3.4 |
| E-0027 | Grower | grw.Grower | Email | Grower Email | Email address to which contracts and settlement statements are sent. |   | varchar(100) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0028 | Grower | grw.Grower | City | Grower City | City of the grower's mailing address. |   | varchar(40) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0029 | Grower | grw.Grower | StateCd | Grower State | Two-letter postal abbreviation of the state in the grower's mailing address. |   | char(2) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0030 | Grower | grw.Grower | IsActive | Active Grower Indicator | Indicator that the grower has signed at least one production contract, of any status, in the last five fiscal years. | BT-002 | bit | N |   |   | 1 when any ProductionContract row for the grower has SignedDate in the last five fiscal years, otherwise 0. Set nightly by grw.usp\_SetGrowerActive. | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0140 | Grower | grw.Grower | W9ReceivedDate | W-9 Received Date | Date on which Accounting received the grower's current IRS Form W-9. |   | date | Y |   |   |   | Alexis Edwards | Current | 3.3 | 3.3 |
| E-0031 | Grower | grw.Grower | CreatedDtm | Grower Created Timestamp | Mountain time at which the grower record was created. |   | datetime2(0) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0032 | Grower | grw.Field | FieldId | Field Identifier | System-assigned number that identifies a field. |   | int | N | PK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0033 | Grower | grw.Field | GrowerId | Grower Identifier | Grower who farms the field. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0034 | Grower | grw.Field | FieldName | Field Name | Name the grower uses for the field. |   | nvarchar(60) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0035 | Grower | grw.Field | CountyName | County Name | County in which the field lies. |   | varchar(30) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0036 | Grower | grw.Field | FsaFarmNo | FSA Farm Number | Farm number assigned by the USDA Farm Service Agency. |   | varchar(10) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0037 | Grower | grw.Field | FsaTractNo | FSA Tract Number | Tract number assigned by the USDA Farm Service Agency within the farm number. |   | varchar(10) | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0038 | Grower | grw.Field | Acres | Field Acres | Area of the field in acres, as measured by the field staff. |   | decimal(7,2) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.4 |
| E-0039 | Grower | grw.Field | IrrigationCd | Irrigation Method Code | Method by which the field is irrigated, from code set IRRIG. |   | char(1) | N |   | IRRIG |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0040 | Grower | grw.ProductionContract | ContractId | Contract Identifier | System-assigned number that identifies a production contract. |   | int | N | PK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0041 | Grower | grw.ProductionContract | ContractNo | Contract Number | Nine-character number printed on the production contract. | BT-012 | char(9) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0042 | Grower | grw.ProductionContract | GrowerId | Grower Identifier | Grower who signs the contract. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0043 | Grower | grw.ProductionContract | FieldId | Field Identifier | Field on which the crop is to be grown. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0044 | Grower | grw.ProductionContract | VarietyId | Variety Identifier | Variety to be grown under the contract. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0045 | Grower | grw.ProductionContract | CropYear | Contract Crop Year | Company fiscal year, July 1 through June 30, in which the contracted crop is planted. | BT-004 | smallint | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0046 | Grower | grw.ProductionContract | ContractStatusCd | Contract Status Code | Stage the contract has reached, from code set CONSTAT. |   | char(3) | N |   | CONSTAT |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0047 | Grower | grw.ProductionContract | ContractAcres | Contracted Acres | Acres the grower agrees to plant under the contract. |   | decimal(7,2) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0048 | Grower | grw.ProductionContract | SignedDate | Contract Signed Date | Date on which the second of the two parties signed the contract. |   | date | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0049 | Grower | grw.ProductionContract | PlantedDate | Planted Date | Date on which planting or transplanting of the contracted field was finished. |   | date | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0050 | Grower | grw.ProductionContract | PricePerCleanLb | Grower Price per Pound | Price in U.S. dollars paid to the grower for each pound of usable weight. | BT-005 | decimal(9,4) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0051 | Grower | grw.ProductionContract | TargetYieldLbAcre | Target Yield | Usable weight, in pounds per acre, that the contract expects the field to produce. | BT-005 | int | Y |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0052 | Grower | grw.HarvestReceipt | ReceiptId | Receipt Identifier | System-assigned number that identifies a harvest receipt. |   | int | N | PK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0053 | Grower | grw.HarvestReceipt | ReceiptNo | Receipt Number | Number printed on the receiving site's scale ticket. |   | varchar(12) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0054 | Grower | grw.HarvestReceipt | ContractId | Contract Identifier | Production contract the load was delivered against. |   | int | N | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0055 | Grower | grw.HarvestReceipt | SeedLotId | Seed Lot Identifier | Seed lot into which the load was placed. |   | int | Y | FK |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0056 | Grower | grw.HarvestReceipt | CropYear | Receipt Crop Year | Fiscal year in which the delivered crop was planted. | BT-004 | smallint | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0057 | Grower | grw.HarvestReceipt | ReceivedDtm | Received Timestamp | Mountain time at which the loaded truck was weighed in. |   | datetime2(0) | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |
| E-0058 | Grower | grw.HarvestReceipt | GrossLb | Gross Weight | Weight in pounds of the loaded truck or container, as printed on the scale ticket. |   | int | N |   |   |   | Alexis Edwards | Current | 3.0 | 3.0 |

… (84 more rows and more columns in the original file)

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
| GERMTYPE | WG | Warm germination | Standard germination test under the temperature and count days set for the crop. | qa.GermTest.TestTypeCd | Layla Bell | Current | 3.2 | 3.2 |   |
| GERMTYPE | CT | Cold test | Vigor test in cold, wet soil, used for sweet corn and beans. | qa.GermTest.TestTypeCd | Layla Bell | Current | 3.2 | 3.2 |   |
| GERMTYPE | TZ | Tetrazolium | Quick chemical stain test of seed viability. | qa.GermTest.TestTypeCd | Layla Bell | Current | 3.2 | 3.2 |   |
| IRRIG | D | Drip | Water applied through buried or surface drip tape. | grw.Field.IrrigationCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| IRRIG | F | Furrow | Water run between rows from a ditch or gated pipe. | grw.Field.IrrigationCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| IRRIG | S | Sprinkler | Water applied by hand line, wheel line, solid set or pivot. | grw.Field.IrrigationCd | Alexis Edwards | Current | 3.2 | 3.2 |   |
| LOTSTAT | RCV | Received | Field-run lot weighed in and waiting for conditioning. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| LOTSTAT | CND | In conditioning | Lot being cleaned, sized or sorted. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| LOTSTAT | TST | Awaiting test | Conditioned lot waiting for its first test results. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| LOTSTAT | AVL | Available | Lot in inventory that can be sold. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| LOTSTAT | HLD | On hold | Lot that may not be shipped. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| LOTSTAT | OLD | Carryover | Lot still in inventory after the end of the fiscal year in which it was received. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.4 | 3.4 |   |
| LOTSTAT | DEP | Depleted | Lot with no weight left after shipment or repacking. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| LOTSTAT | DSC | Discarded | Lot destroyed or sold as non-seed grain or feed. | inv.SeedLot.LotStatusCd | Otis Le | Current | 3.2 | 3.2 |   |
| ORDSTAT | OPN | Open | Order accepted, with no lot allocated yet. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ORDSTAT | ALC | Allocated | Order with a seed lot allocated to every line. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ORDSTAT | SHP | Shipped | Order that has been invoiced. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ORDSTAT | CLS | Closed | Shipped order paid in full. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| ORDSTAT | CAN | Cancelled | Order cancelled before shipment. | sal.SalesOrder.OrderStatusCd | Lauren Padilla | Current | 3.2 | 3.2 |   |
| SITE | BOI | Boise | Headquarters warehouse and seed laboratory, Boise. | inv.Location.SiteCd | Otis Le | Current | 3.2 | 3.6 |   |
| SITE | CAL | Caldwell | Conditioning plant and bulk warehouse, Caldwell. | inv.Location.SiteCd | Otis Le | Current | 3.2 | 3.6 |   |
| SITE | ONT | Ontario | Receiving station, Ontario, Oregon. | inv.Location.SiteCd | Otis Le | Current | 3.2 | 3.6 |   |
| TREAT | NONE | Untreated | No material applied after conditioning. | inv.SeedLot.TreatmentCd | Otis Le | Current | 3.2 | 3.2 |   |
| TREAT | FUNG | Fungicide | Fungicide only. | inv.SeedLot.TreatmentCd | Otis Le | Current | 3.2 | 3.2 |   |
| TREAT | FUIN | Fungicide and insecticide | Fungicide and insecticide applied together. | inv.SeedLot.TreatmentCd | Otis Le | Current | 3.2 | 3.2 |   |
| TREAT | PELL | Pelleted | Clay or polymer coating that gives the seed a uniform size and shape. | inv.SeedLot.TreatmentCd | Otis Le | Current | 3.5 | 3.5 |   |
| TXNTYPE | RCV | Receipt | Field-run seed added to the lot from a harvest receipt. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.2 |   |
| TXNTYPE | CND | Conditioning loss | Weight removed from the lot when conditioning is finished and the usable weight is known. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.2 |   |
| TXNTYPE | TRF | Transfer | Seed moved between storage locations with no change in weight. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.2 |   |
| TXNTYPE | ADJ | Adjustment | Correction after a physical count or a weighing error. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.2 |   |
| TXNTYPE | SHP | Shipment | Weight removed from the lot when the order is invoiced. | inv.LotTransaction.TxnTypeCd | Otis Le | Current | 3.2 | 3.2 |   |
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

## catalog\_columns\_2026-01-15.csv

[Open the file](inputs/catalog_columns_2026-01-15.csv) · CSV table, 16 KB

| schema\_name | table\_name | column\_id | column\_name | type\_name | max\_length | precision | scale | is\_nullable | is\_identity | is\_primary\_key | fk\_references | default\_definition | is\_computed | computed\_definition | ms\_description |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| grw | Field | 1 | FieldId | int | 4 | 10 | 0 | 0 | 1 | 1 |   |   | 0 |   | System-assigned number that identifies a field. |
| grw | Field | 2 | GrowerId | int | 4 | 10 | 0 | 0 | 0 | 0 | grw.Grower |   | 0 |   | Grower who farms the field. |
| grw | Field | 3 | FieldName | nvarchar | 120 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Name the grower uses for the field. |
| grw | Field | 4 | CountyName | varchar | 30 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | County in which the field lies. |
| grw | Field | 5 | FsaFarmNo | varchar | 10 | 0 | 0 | 1 | 0 | 0 |   |   | 0 |   | Farm number assigned by the USDA Farm Service Agency. |
| grw | Field | 6 | FsaTractNo | varchar | 10 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | NULL |
| grw | Field | 7 | Acres | decimal | 5 | 7 | 2 | 0 | 0 | 0 |   |   | 0 |   | Area of the field in acres, as measured by the field staff. |
| grw | Field | 8 | IrrigationCd | char | 1 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Method by which the field is irrigated, from code set IRRIG. |
| grw | Grower | 1 | GrowerId | int | 4 | 10 | 0 | 0 | 1 | 1 |   |   | 0 |   | System-assigned number that identifies a grower. |
| grw | Grower | 2 | GrowerNo | char | 6 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Six-character number printed on the grower's contracts and settlement statements. |
| grw | Grower | 3 | GrowerName | nvarchar | 160 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Legal name of the grower or farm business, as it appears on the contract. |
| grw | Grower | 4 | ContactName | nvarchar | 120 | 0 | 0 | 1 | 0 | 0 |   |   | 0 |   | Person the field staff call first about the grower's contracts. |
| grw | Grower | 5 | Phone | varchar | 20 | 0 | 0 | 1 | 0 | 0 |   |   | 0 |   | Grower phone. |
| grw | Grower | 7 | Email | varchar | 100 | 0 | 0 | 1 | 0 | 0 |   |   | 0 |   | Email address to which contracts and settlement statements are sent. |
| grw | Grower | 8 | City | varchar | 40 | 0 | 0 | 1 | 0 | 0 |   |   | 0 |   | City of the grower's mailing address. |
| grw | Grower | 9 | StateCd | char | 2 | 0 | 0 | 1 | 0 | 0 |   |   | 0 |   | Two-letter postal abbreviation of the state in the grower's mailing address. |
| grw | Grower | 10 | IsActive | bit | 1 | 1 | 0 | 0 | 0 | 0 |   | ((0)) | 0 |   | Indicator that the grower has signed at least one production contract, of any status, in the last five fiscal years. |
| grw | Grower | 11 | W9ReceivedDate | date | 3 | 10 | 0 | 1 | 0 | 0 |   |   | 0 |   | Date on which Accounting received the grower's current IRS Form W-9. |
| grw | Grower | 12 | CreatedDtm | datetime2 | 6 | 19 | 0 | 0 | 0 | 0 |   | (sysdatetime()) | 0 |   | Mountain time at which the grower record was created. |
| grw | HarvestReceipt | 1 | ReceiptId | int | 4 | 10 | 0 | 0 | 1 | 1 |   |   | 0 |   | System-assigned number that identifies a harvest receipt. |
| grw | HarvestReceipt | 2 | ReceiptNo | varchar | 12 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Number printed on the receiving site's scale ticket. |
| grw | HarvestReceipt | 3 | ContractId | int | 4 | 10 | 0 | 0 | 0 | 0 | grw.ProductionContract |   | 0 |   | Production contract the load was delivered against. |
| grw | HarvestReceipt | 4 | SeedLotId | int | 4 | 10 | 0 | 1 | 0 | 0 | inv.SeedLot |   | 0 |   | Seed lot into which the load was placed. |
| grw | HarvestReceipt | 5 | CropYear | smallint | 2 | 5 | 0 | 0 | 0 | 0 |   |   | 0 |   | Fiscal year in which the delivered crop was planted. |
| grw | HarvestReceipt | 6 | ReceivedDtm | datetime2 | 6 | 19 | 0 | 0 | 0 | 0 |   |   | 0 |   | Mountain time at which the loaded truck was weighed in. |
| grw | HarvestReceipt | 7 | GrossLb | int | 4 | 10 | 0 | 0 | 0 | 0 |   |   | 0 |   | Weight in pounds of the loaded truck or container, as printed on the scale ticket. |
| grw | HarvestReceipt | 8 | TareLb | int | 4 | 10 | 0 | 0 | 0 | 0 |   |   | 0 |   | Weight in pounds of the empty truck or container, as printed on the scale ticket. |
| grw | HarvestReceipt | 9 | NetLb | int | 4 | 10 | 0 | 1 | 0 | 0 |   |   | 1 | (\[GrossLb\]-\[TareLb\]) | Dirt weight of the load in pounds. |
| grw | HarvestReceipt | 10 | MoisturePct | decimal | 5 | 4 | 1 | 1 | 0 | 0 |   |   | 0 |   | Moisture in the load at receipt, as a percentage of its dirt weight. |
| grw | ProductionContract | 1 | ContractId | int | 4 | 10 | 0 | 0 | 1 | 1 |   |   | 0 |   | System-assigned number that identifies a production contract. |
| grw | ProductionContract | 2 | ContractNo | char | 9 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Nine-character number printed on the production contract. |
| grw | ProductionContract | 3 | GrowerId | int | 4 | 10 | 0 | 0 | 0 | 0 | grw.Grower |   | 0 |   | Grower who signs the contract. |
| grw | ProductionContract | 4 | FieldId | int | 4 | 10 | 0 | 0 | 0 | 0 | grw.Field |   | 0 |   | Field on which the crop is to be grown. |
| grw | ProductionContract | 5 | VarietyId | int | 4 | 10 | 0 | 0 | 0 | 0 | ref.Variety |   | 0 |   | Variety to be grown under the contract. |
| grw | ProductionContract | 6 | CropYear | smallint | 2 | 5 | 0 | 0 | 0 | 0 |   |   | 0 |   | Company fiscal year, July 1 through June 30, in which the contracted crop is planted. |
| grw | ProductionContract | 7 | ContractStatusCd | char | 3 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Stage the contract has reached, from code set CONSTAT. |
| grw | ProductionContract | 8 | ContractAcres | decimal | 5 | 7 | 2 | 0 | 0 | 0 |   |   | 0 |   | Acres the grower agrees to plant under the contract. |
| grw | ProductionContract | 9 | SignedDate | date | 3 | 10 | 0 | 1 | 0 | 0 |   |   | 0 |   | Date on which the second of the two parties signed the contract. |
| grw | ProductionContract | 10 | PlantedDate | date | 3 | 10 | 0 | 1 | 0 | 0 |   |   | 0 |   | Date on which planting or transplanting of the contracted field was finished. |
| grw | ProductionContract | 11 | PricePerCleanLb | decimal | 5 | 9 | 4 | 0 | 0 | 0 |   |   | 0 |   | Price in U.S. dollars paid to the grower for each pound of usable weight. |
| grw | ProductionContract | 12 | TargetYieldLbAcre | int | 4 | 10 | 0 | 1 | 0 | 0 |   |   | 0 |   | Usable weight, in pounds per acre, that the contract expects the field to produce. |
| inv | Location | 1 | LocationId | int | 4 | 10 | 0 | 0 | 1 | 1 |   |   | 0 |   | System-assigned number that identifies a storage location. |
| inv | Location | 2 | LocationCd | varchar | 10 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Code posted on the bay, cooler or bin area. |
| inv | Location | 3 | LocationName | varchar | 40 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Location name. |
| inv | Location | 4 | SiteCd | char | 3 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Company site at which the location lies, from code set SITE. |
| inv | Location | 5 | IsClimateControlled | bit | 1 | 1 | 0 | 0 | 0 | 0 |   | ((0)) | 0 |   | Indicator that the temperature and humidity of the location are held within seed storage limits. |
| inv | Location | 6 | CapacityLb | int | 4 | 10 | 0 | 1 | 0 | 0 |   |   | 0 |   | Capacity in pounds. |
| inv | LotHold | 1 | LotHoldId | int | 4 | 10 | 0 | 0 | 1 | 1 |   |   | 0 |   | NULL |
| inv | LotHold | 2 | SeedLotId | int | 4 | 10 | 0 | 0 | 0 | 0 | inv.SeedLot |   | 0 |   | NULL |
| inv | LotHold | 3 | HoldReasonCd | char | 4 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | NULL |
| inv | LotHold | 4 | PlacedDtm | datetime2 | 6 | 19 | 0 | 0 | 0 | 0 |   | (sysdatetime()) | 0 |   | NULL |
| inv | LotHold | 5 | PlacedBy | varchar | 30 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | NULL |
| inv | LotHold | 6 | ReleasedDtm | datetime2 | 6 | 19 | 0 | 1 | 0 | 0 |   |   | 0 |   | NULL |
| inv | LotHold | 7 | ReleasedBy | varchar | 30 | 0 | 0 | 1 | 0 | 0 |   |   | 0 |   | NULL |
| inv | LotHold | 8 | HoldNote | nvarchar | 800 | 0 | 0 | 1 | 0 | 0 |   |   | 0 |   | NULL |
| inv | LotTransaction | 1 | LotTxnId | bigint | 8 | 19 | 0 | 0 | 1 | 1 |   |   | 0 |   | System-assigned number that identifies a lot transaction. |
| inv | LotTransaction | 2 | SeedLotId | int | 4 | 10 | 0 | 0 | 0 | 0 | inv.SeedLot |   | 0 |   | Seed lot whose weight or location the transaction changes. |
| inv | LotTransaction | 3 | TxnTypeCd | char | 3 | 0 | 0 | 0 | 0 | 0 |   |   | 0 |   | Kind of movement or adjustment, from code set TXNTYPE. |
| inv | LotTransaction | 4 | QtyLb | decimal | 9 | 12 | 2 | 0 | 0 | 0 |   |   | 0 |   | Pounds added to the lot by the transaction, negative when weight leaves the lot. |

… (95 more rows in the original file)

## code\_values\_2026-01-15.csv

[Open the file](inputs/code_values_2026-01-15.csv) · CSV table, 3 KB

| CodeSetName | CodeValue | CodeDesc | IsActive | SortOrder | used\_by | rows\_in\_use |
|---|---|---|---|---|---|---|
| ACCTCLS | A | Contract pricing | 1 | 10 | sal.Customer.AccountClassCd | 88 |
| ACCTCLS | B | List, net 30 | 1 | 20 | sal.Customer.AccountClassCd | 523 |
| ACCTCLS | C | List, prepaid | 1 | 30 | sal.Customer.AccountClassCd | 304 |
| CONSTAT | DRF | Draft | 1 | 10 | grw.ProductionContract.ContractStatusCd | 38 |
| CONSTAT | SNT | Sent | 1 | 20 | grw.ProductionContract.ContractStatusCd | 64 |
| CONSTAT | EXE | Executed | 1 | 30 | grw.ProductionContract.ContractStatusCd | 171 |
| CONSTAT | CMP | Completed | 1 | 40 | grw.ProductionContract.ContractStatusCd | 1846 |
| CONSTAT | CAN | Cancelled | 1 | 50 | grw.ProductionContract.ContractStatusCd | 127 |
| CUSTTYPE | CG | Commercial grower | 1 | 10 | sal.Customer.CustomerTypeCd | 412 |
| CUSTTYPE | DL | Dealer | 1 | 20 | sal.Customer.CustomerTypeCd | 286 |
| CUSTTYPE | PK | Packet company | 1 | 30 | sal.Customer.CustomerTypeCd | 93 |
| CUSTTYPE | SC | Seed company | 1 | 40 | sal.Customer.CustomerTypeCd | 124 |
| GERMTYPE | WG | Warm germination | 1 | 10 | qa.GermTest.TestTypeCd | 9418 |
| GERMTYPE | CT | Cold test | 1 | 20 | qa.GermTest.TestTypeCd | 1277 |
| GERMTYPE | TZ | Tetrazolium | 1 | 30 | qa.GermTest.TestTypeCd | 655 |
| HOLDRSN | GERM | Germination | 1 | 10 | inv.LotHold.HoldReasonCd | 11 |
| HOLDRSN | PURE | Purity | 1 | 20 | inv.LotHold.HoldReasonCd | 6 |
| HOLDRSN | PHYT | Phytosanitary | 1 | 30 | inv.LotHold.HoldReasonCd | 9 |
| HOLDRSN | WGHT | Weight discrepancy | 1 | 40 | inv.LotHold.HoldReasonCd | 2 |
| HOLDRSN | CUST | Customer hold | 1 | 50 | inv.LotHold.HoldReasonCd | 5 |
| IRRIG | D | Drip | 1 | 10 | grw.Field.IrrigationCd | 418 |
| IRRIG | F | Furrow | 1 | 20 | grw.Field.IrrigationCd | 537 |
| IRRIG | S | Sprinkler | 1 | 30 | grw.Field.IrrigationCd | 296 |
| LOTSTAT | RCV | Received | 1 | 10 | inv.SeedLot.LotStatusCd | 46 |
| LOTSTAT | CND | In conditioning | 1 | 20 | inv.SeedLot.LotStatusCd | 17 |
| LOTSTAT | TST | Awaiting test | 1 | 30 | inv.SeedLot.LotStatusCd | 58 |
| LOTSTAT | AVL | Available | 1 | 40 | inv.SeedLot.LotStatusCd | 734 |
| LOTSTAT | HLD | On hold | 1 | 50 | inv.SeedLot.LotStatusCd | 29 |
| LOTSTAT | OLD | Carryover | 0 | 60 | inv.SeedLot.LotStatusCd | 0 |
| LOTSTAT | DEP | Depleted | 1 | 70 | inv.SeedLot.LotStatusCd | 4903 |
| LOTSTAT | DSC | Discarded | 1 | 80 | inv.SeedLot.LotStatusCd | 212 |
| ORDSTAT | OPN | Open | 1 | 10 | sal.SalesOrder.OrderStatusCd | 143 |
| ORDSTAT | ALC | Allocated | 1 | 20 | sal.SalesOrder.OrderStatusCd | 87 |
| ORDSTAT | SHP | Shipped | 1 | 30 | sal.SalesOrder.OrderStatusCd | 216 |
| ORDSTAT | CLS | Closed | 1 | 40 | sal.SalesOrder.OrderStatusCd | 11874 |
| ORDSTAT | CAN | Cancelled | 1 | 50 | sal.SalesOrder.OrderStatusCd | 402 |
| ORGCERT | OG | Certified organic | 1 | 10 | inv.SeedLot.OrganicCertCd | 318 |
| ORGCERT | TR | Transitional | 1 | 20 | inv.SeedLot.OrganicCertCd | 41 |
| ORGCERT | CV | Conventional | 1 | 30 | inv.SeedLot.OrganicCertCd | 5640 |
| SITE | BOI | Boise | 1 | 10 | inv.Location.SiteCd | 42 |
| SITE | CAL | Caldwell | 1 | 20 | inv.Location.SiteCd | 66 |
| SITE | ONT | Ontario | 1 | 30 | inv.Location.SiteCd | 15 |
| TREAT | NONE | Untreated | 1 | 10 | inv.SeedLot.TreatmentCd | 2921 |
| TREAT | FUNG | Fungicide | 1 | 20 | inv.SeedLot.TreatmentCd | 1987 |
| TREAT | FUIN | Fungicide and insecticide | 1 | 30 | inv.SeedLot.TreatmentCd | 811 |
| TREAT | PELL | Pelleted | 1 | 40 | inv.SeedLot.TreatmentCd | 203 |
| TREAT | BIOL | Biological | 1 | 50 | inv.SeedLot.TreatmentCd | 14 |
| TXNTYPE | RCV | Receipt | 1 | 10 | inv.LotTransaction.TxnTypeCd | 8120 |
| TXNTYPE | CND | Conditioning loss | 1 | 20 | inv.LotTransaction.TxnTypeCd | 5894 |
| TXNTYPE | TRF | Transfer | 1 | 30 | inv.LotTransaction.TxnTypeCd | 21377 |
| TXNTYPE | ADJ | Adjustment | 1 | 40 | inv.LotTransaction.TxnTypeCd | 1362 |
| TXNTYPE | SHP | Shipment | 1 | 50 | inv.LotTransaction.TxnTypeCd | 30245 |
| TXNTYPE | DSC | Discard | 1 | 60 | inv.LotTransaction.TxnTypeCd | 231 |
