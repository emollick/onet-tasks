# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FV-2025-118\_Schedule\_C.pdf

[Open the file](inputs/FV-2025-118_Schedule_C.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
FVP / North Raccoon Pork, LLC   Supply Agreement FV-2025-118   Schedule C
Page 1
SCHEDULE C
Origin Records and Data Exchange, Open Pen Program
to Supply Agreement FV-2025-118 between Floyd Valley Packing Company, Sioux City, Iowa ("FVP") and
North Raccoon Pork, LLC, Sac City, Iowa ("Supplier"), signed December 18, 2025. First program delivery:
July 6, 2026.
1. Definitions
1.1 Sow Farm of Origin: the sow farm from which a pig was weaned.
1.2 Certificate: an Open Pen certificate issued to a sow farm by a certifier accepted by FVP, with a first and
last day of validity.
1.3 Wean Date: the date a pig left its Sow Farm of Origin.
1.4 Group: pigs kept and recorded together at one site. Load: the hogs delivered to FVP under one load
ticket.
2. Eligibility
2.1 A Load is eligible for the Program only if every Sow Farm of Origin represented in the Load held a valid
Certificate on every Wean Date represented in the Load. No tolerance applies.
2.2 A Certificate that is suspended is not valid from the first day of the suspension until the day it is
reinstated. Suspension or expiry does not affect pigs weaned before it.
2.3 A Load that is not eligible is settled as a regular Load.
3. Origin Statement
3.1 Supplier sends FVP one Origin Statement for each Program Load by 10:00 a.m. on the business day after
delivery, as a CSV file and a PDF copy.
3.2 The statement shows the load ticket, delivery date, head, finishing site Premises ID and, for each Sow
Farm of Origin: Premises ID, Certificate number or numbers, percent of head, and first and last Wean Date.
3.3 Percent of head is worked out from head received. A Group takes the percentages of everything received
into it on or before the date of the Load, weighted by head received. Where a Group received pigs from
another Group, the sending Group's percentages on the date of that movement carry forward. No adjustment
is made for deaths, culls or earlier sales. Percentages are shown to one decimal.
3.4 If Supplier's records change after a statement is sent so that a farm, a Certificate, a Wean Date or a
percentage (by 1.0 point or more) is different, Supplier sends a corrected statement with the next version
number within 2 business days. Supplier keeps every version with the date and time sent.
4. Trace requests
4.1 On request for a delivered Program Load, Supplier provides within 4 business hours the complete chain
of Groups, movements, Wean Dates and Certificates behind the Load.
4.2 FVP may make up to 12 requests in a calendar year, including those made in the conformance test.

--- page 2 of 3 ---
FVP / North Raccoon Pork, LLC   Supply Agreement FV-2025-118   Schedule C
Page 2
5. Carcass detail file
5.1 FVP posts carcass detail for all Supplier Loads, Program and regular, to the Supplier folder on its SFTP
server by 1:00 a.m. after each kill day. Kill days are Monday to Friday and some Saturdays. There is one file
for each plant shift and kill line, five to seven a day.
5.2 FVP may resend a file within 10 calendar days. A resent file carries the same FileID and a higher
FileVersion, and replaces the earlier file completely.
5.3 File layout 2.1, comma separated, one header row:
Field
Type
Remarks
FileID
char(12)
Plant, kill date, shift, line
FileVersion
smallint
1 = first sent
KillDate
date
LotNo
int
FVP lot, unique within a kill date
LoadTicket
varchar(14)
Supplier load ticket as keyed at the dock
PremisesID
char(7)
Site the load came from
TattooNo
varchar(6)
CarcassSeq
int
Unique within FileID
HotCarcassWt
decimal(5,1)
Pounds
BackfatIn
decimal(4,2)
Inches
LoinDepthIn
decimal(4,2)
Inches
LeanPct
decimal(4,1)
GradeCode
char(2)
Grid cell, Schedule B
DefectCode
char(3)
Blank if none; up to one code
TrimLb
decimal(5,1)
BasePriceCwt
decimal(7,3)
Dollars per cwt carcass
LeanPremCwt
decimal(7,3)
SortDiscCwt
decimal(7,3)
ProgramPremCwt
decimal(7,3)
Zero on regular Loads
NetAmt
decimal(9,2)
Dollars for this carcass
5.4 Condemned hogs and hogs dead on arrival are not in the carcass file. They appear as head counts on the
settlement.
6. Records
6.1 Supplier keeps Origin Statements and the records behind them, including movements, Wean Dates and
Certificates, for 5 years after the date of delivery.
6.2 FVP or its auditor may review these records at Supplier's office on 5 business days' notice.
7. Confidentiality
7.1 Supplier identifies sites to FVP by Premises ID. Supplier is not required to name its contract growers.
7.2 Prices and premiums are confidential to both parties.

--- page 3 of 3 ---
FVP / North Raccoon Pork, LLC   Supply Agreement FV-2025-118   Schedule C
Page 3
8. Conformance test
8.1 Between June 1 and June 12, 2026 Supplier sends Origin Statements for five Loads chosen by FVP from
the previous 60 days, and answers one timed trace request. The Loads chosen need not be eligible Loads.
The test is passed when all six are correct.
```

## IS-DW-004\_warehouse\_standards.docx

[Open the file](inputs/IS-DW-004_warehouse_standards.docx) · Word document, 38 KB

#### Data Warehouse Standards

North Raccoon Pork, LLC \| Information Systems \| Document IS-DW-004, revision 6 \| Effective 1 September 2025 \| Owner: M. Delgado

##### 1. Layers

- stg: last night's data as it came from the source. Nothing reads stg except the load.

- dw: dimensional tables. Business rules are applied here once and nowhere else.

- rpt: views. Power BI, Excel and SSRS read rpt only. No report query may calculate a business rule that dw already holds.

##### 2. Modeling

- State the grain of every fact table in one sentence before anything is built.

- Facts of different grain do not share a table.

- Use the shared dimensions (Date, Site, Group, Packer). A second version of a shared dimension needs a written reason.

- Choose Type 1 or Type 2 for each attribute, not for each table. The business owner of the attribute signs the choice.

- An estimate or allocated number is named as one: the column ends in Est or Alloc.

##### 3. Keys and names

- Integer surrogate key on every dimension, named \<Table\>Key. Source keys are kept as \<Source\>Code or \<Source\>No.

- Type 2 tables carry RowEffectiveFrom, RowEffectiveTo (inclusive, 9999-12-31 when open) and IsCurrent.

- Unknown member is key -1. Facts are never dropped for a missing look-up; they load to -1 and are listed.

- Every dw table carries LoadRunID.

##### 4. Loads

- A load can be run again for the same night with the same result.

- Replace by a natural unit (file, kill day, group, load), not row by row.

- The nightly job is planned to finish by 04:30 on a normal night. 05:00 is the limit, not the plan.

- Each source has a short rule set (counts, keys, totals). A failed rule lists the rows and does not stop the job unless it is marked critical.

##### 5. Storage

- Page compression on dw tables over 100,000 rows.

- Partitioning and columnstore need a stated reason: row count, purge method or scan pattern. Below 10 million rows the usual answer is neither.

- Size new tables for the full retention period and add 30 percent.

##### 6. Retention

| Data                                               | Keep for                                           | Counted from                              |
|----------------------------------------------------|----------------------------------------------------|-------------------------------------------|
| Settlement and anything that supports a settlement | 7 years                                            | End of the calendar year of the load      |
| Pig movements and groups                           | 7 years                                            | End of the calendar year the group closes |
| Customer program records                           | As the agreement says, or the line above if longer |                                           |
| Barn readings                                      | 6 years                                            | Reading date                              |
| Staging copies of outside files, as received       | 13 months                                          | Date received                             |

##### 7. Access

| Class          | What is in it                                                                                                          | Who                                           |
|----------------|------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| A - Restricted | Grower names with pay, grower contracts, packer price and premium                                                      | Accounting, Grower Accounting, executive team |
| B - Internal   | Production results by site, group and load, without price                                                              | All salaried staff                            |
| C - Shareable  | What an agreement says we give an outside party. Sent out as a file or printed statement from an rpt view made for it. | Named outside party                           |

Access is given to database roles, never to people. Outside parties do not get a login.

##### 8. Planning hours

Use these for plans that go to the steering committee. They come from the last nine warehouse projects. Add 25 percent to the total for system test and release.

| Work                                                                              | Done by          | Hours |
|-----------------------------------------------------------------------------------|------------------|-------|
| New source into stg                                                               | Load developer   | 16    |
| New dimension or status-history table                                             | Load developer   | 20    |
| New fact table                                                                    | Load developer   | 40    |
| Bridge or hierarchy table with a recursive load                                   | Load developer   | 48    |
| Change an existing dimension from Type 1 to Type 2, including re-keying its facts | Load developer   | 40    |
| Change a full reload to changed rows only, per target or source table             | Load developer   | 28    |
| Rule set for one source                                                           | Load developer   | 10    |
| Backfill, per source per calendar year                                            | Load developer   | 6     |
| rpt view with its role                                                            | Load developer   | 8     |
| New report                                                                        | Report developer | 24    |
| New outbound statement or file, with log of what was sent                         | Report developer | 32    |
| Change to an existing report                                                      | Report developer | 10    |

## NRPDW\_current\_schema.sql

[Open the file](inputs/NRPDW_current_schema.sql) · SQL code, 7 KB

```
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
```

## nightly\_job\_history.csv

[Open the file](inputs/nightly_job_history.csv) · CSV table, 65 KB

| RunDate | JobName | StepNo | StepName | StartTime | EndTime | DurationMin | RowsRead | RowsWritten | Status |
|---|---|---|---|---|---|---|---|---|---|
| 2025-11-17 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-17 22:00:00 | 2025-11-17 22:01:57 | 1.9 | 3665 | 3665 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-17 22:02:02 | 2025-11-17 22:05:08 | 3.1 | 24557 | 24557 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-17 22:05:14 | 2025-11-17 23:50:28 | 105.2 | 2492300 | 2492300 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-17 23:50:37 | 2025-11-18 00:39:43 | 49.1 | 431870 | 431870 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-18 00:39:48 | 2025-11-18 01:22:19 | 42.5 | 243795 | 243795 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-18 01:22:21 | 2025-11-18 01:27:34 | 5.2 | 18640 | 18640 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-18 01:27:40 | 2025-11-18 01:34:13 | 6.5 | 2400 | 2400 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-18 01:34:17 | 2025-11-18 02:17:14 | 43.0 | 2492300 | 2492300 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-18 02:17:19 | 2025-11-18 03:40:06 | 82.8 | 462900 | 462900 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-18 03:40:10 | 2025-11-18 04:02:15 | 22.1 | 3239 | 3239 | OK |
| 2025-11-17 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-18 04:02:22 | 2025-11-18 04:23:22 | 21.0 | 0 | 0 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-18 22:00:00 | 2025-11-18 22:01:58 | 2.0 | 3666 | 3666 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-18 22:02:03 | 2025-11-18 22:05:03 | 3.0 | 24568 | 24568 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-18 22:05:06 | 2025-11-18 23:45:12 | 100.1 | 2493285 | 2493285 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-18 23:45:21 | 2025-11-19 00:29:18 | 44.0 | 432038 | 432038 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-19 00:29:21 | 2025-11-19 01:16:02 | 46.7 | 244356 | 244356 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-19 01:16:07 | 2025-11-19 01:21:09 | 5.0 | 18647 | 18647 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-19 01:21:12 | 2025-11-19 01:26:51 | 5.7 | 2400 | 2400 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-19 01:27:00 | 2025-11-19 02:11:00 | 44.0 | 2493285 | 2493285 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-19 02:11:03 | 2025-11-19 03:34:01 | 83.0 | 463086 | 463086 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-19 03:34:07 | 2025-11-19 03:55:06 | 21.0 | 3240 | 3240 | OK |
| 2025-11-18 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-19 03:55:09 | 2025-11-19 04:16:48 | 21.6 | 0 | 0 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-19 22:00:00 | 2025-11-19 22:02:00 | 2.0 | 3667 | 3667 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-19 22:02:08 | 2025-11-19 22:05:09 | 3.0 | 24579 | 24579 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-19 22:05:14 | 2025-11-19 23:35:03 | 89.8 | 2494270 | 2494270 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-19 23:35:08 | 2025-11-20 00:17:09 | 42.0 | 432206 | 432206 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-20 00:17:13 | 2025-11-20 01:00:54 | 43.7 | 241630 | 241630 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-20 01:00:56 | 2025-11-20 01:05:48 | 4.9 | 18654 | 18654 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-20 01:05:50 | 2025-11-20 01:11:49 | 6.0 | 2401 | 2401 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-20 01:11:56 | 2025-11-20 01:54:22 | 42.4 | 2494270 | 2494270 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-20 01:54:30 | 2025-11-20 03:30:10 | 95.7 | 463272 | 463272 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-20 03:30:19 | 2025-11-20 03:54:02 | 23.7 | 3241 | 3241 | OK |
| 2025-11-19 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-20 03:54:04 | 2025-11-20 04:14:26 | 20.4 | 0 | 0 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-20 22:00:00 | 2025-11-20 22:01:58 | 2.0 | 3668 | 3668 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-20 22:02:00 | 2025-11-20 22:04:58 | 3.0 | 24590 | 24590 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-20 22:05:07 | 2025-11-20 23:45:08 | 100.0 | 2495255 | 2495255 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-20 23:45:16 | 2025-11-21 00:24:50 | 39.6 | 432374 | 432374 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-21 00:24:52 | 2025-11-21 01:08:42 | 43.8 | 242564 | 242564 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-21 01:08:44 | 2025-11-21 01:13:29 | 4.8 | 18661 | 18661 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-21 01:13:38 | 2025-11-21 01:19:14 | 5.6 | 2402 | 2402 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-21 01:19:17 | 2025-11-21 02:02:18 | 43.0 | 2495255 | 2495255 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-21 02:02:21 | 2025-11-21 03:20:50 | 78.5 | 463458 | 463458 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-21 03:20:54 | 2025-11-21 03:42:04 | 21.2 | 3242 | 3242 | OK |
| 2025-11-20 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-21 03:42:07 | 2025-11-21 04:02:45 | 20.6 | 0 | 0 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-21 22:00:00 | 2025-11-21 22:02:01 | 2.0 | 3670 | 3670 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-21 22:02:06 | 2025-11-21 22:05:01 | 2.9 | 24601 | 24601 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-21 22:05:09 | 2025-11-21 23:37:45 | 92.6 | 2496240 | 2496240 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-21 23:37:54 | 2025-11-22 00:19:04 | 41.2 | 432542 | 432542 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 5 | STG\_BARNCTRL | 2025-11-22 00:19:07 | 2025-11-22 01:03:10 | 44.0 | 238349 | 238349 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 6 | STG\_SETTLEMENT | 2025-11-22 01:03:16 | 2025-11-22 01:08:18 | 5.0 | 18668 | 18668 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 7 | DIM\_LOAD | 2025-11-22 01:08:24 | 2025-11-22 01:14:17 | 5.9 | 2403 | 2403 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 8 | FACT\_SOWEVENT | 2025-11-22 01:14:26 | 2025-11-22 01:56:59 | 42.5 | 2496240 | 2496240 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 9 | FACT\_GROUPDAILY | 2025-11-22 01:57:02 | 2025-11-22 03:30:47 | 93.8 | 463644 | 463644 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 10 | FACT\_CLOSEOUT | 2025-11-22 03:30:49 | 2025-11-22 03:53:12 | 22.4 | 3244 | 3244 | OK |
| 2025-11-21 | NRPDW\_NIGHTLY | 11 | INDEX\_STATS | 2025-11-22 03:53:15 | 2025-11-22 04:14:07 | 20.9 | 0 | 0 | OK |
| 2025-11-22 | NRPDW\_NIGHTLY | 1 | STG\_SITE\_GROUP | 2025-11-22 22:00:00 | 2025-11-22 22:01:55 | 1.9 | 3671 | 3671 | OK |
| 2025-11-22 | NRPDW\_NIGHTLY | 2 | STG\_PIGMOVE | 2025-11-22 22:01:59 | 2025-11-22 22:04:47 | 2.8 | 24612 | 24612 | OK |
| 2025-11-22 | NRPDW\_NIGHTLY | 3 | STG\_SOWEVENT | 2025-11-22 22:04:50 | 2025-11-22 23:44:31 | 99.7 | 2497225 | 2497225 | OK |
| 2025-11-22 | NRPDW\_NIGHTLY | 4 | STG\_FEED | 2025-11-22 23:44:40 | 2025-11-23 00:26:50 | 42.2 | 432710 | 432710 | OK |

… (603 more rows in the original file)

## open\_pen\_requirements.xlsx

[Open the file](inputs/open_pen_requirements.xlsx) · Excel workbook, 7 KB

**Sheet: Requirements**

| Open Pen program - warehouse requirements, from workshops 2, 4 and 9 December 2025 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ID | Department | Asked by | Requirement | Level of detail | When it has to be ready | Priority | Needed by | Remarks |
| R-01 | Compliance | L. Schmidt | Origin statement for every program load: sow farm premises ID, certificate number, percent of head by sow farm, first and last wean date. | Every FVP program load | 10:00 the business day after delivery | Must | 6 Jul 2026 | Schedule C section 3 sets the content and the percent rule. |
| R-02 | Compliance | L. Schmidt | Trace back from any delivered program load to every group, wean movement and certificate behind it. | Load to wean movement | 4 business hours from request | Must | 6 Jul 2026 | Today this takes Lauren about a day per load in Excel. |
| R-03 | Compliance | L. Schmidt | Certificate status is judged on the wean date. A later suspension, lapse or renewal must not change the answer for pigs already weaned. | Sow farm by day | Nightly | Must | 6 Jul 2026 |   |
| R-04 | Production | N. Spencer | Each morning, a list of open finishing and wean-to-finish groups showing whether a load cut from the group today would qualify, and if not, which farm and wean date is the reason. | Open group | 05:30 daily | Must | 6 Jul 2026 | Dispatch builds the week from this. Roy needs the same list before he moves tail-enders. |
| R-05 | Accounting | J. Soto | Carcass-level results for every FVP load: hot carcass weight, backfat, loin depth, lean, grade, defects, trim, price parts. | Carcass | Morning after the file arrives | Must | First settlement, week of 6 Jul 2026 | All FVP loads, not only program loads. |
| R-06 | Accounting | J. Soto | Carcass detail ties to the settlement for each load: head exactly, dollars within \$1.00. Loads that do not tie are listed. | Load | Daily | Must | First settlement, week of 6 Jul 2026 | Settlement stays the book of record for dollars. |
| R-07 | Compliance | L. Schmidt | Keep what was sent to FVP, when, and on what data. If a movement is corrected later, show which statements are affected and reissue them. | Statement and version | Nightly | Must | 6 Jul 2026 | See Schedule C 3.4. |
| R-08 | All | M. Delgado | Morning reports are not late because of this work. Nightly job done by 05:00. | Nightly job | 05:00 | Must | From first release |   |
| R-09 | Compliance | L. Schmidt | FVP and its auditor never see grower names or grower pay. | n/a | n/a | Must | From first release | Premises ID is all right to share. |
| R-10 | Accounting | J. Soto | Retention to meet Schedule C and our own schedule. | n/a | n/a | Must | From first release | See standards section 6. |
| R-11 | Production | N. Spencer | Carcass results by finishing site and group, with history from January 2024. | Load, rolled up to group and site | Weekly | Should | Fall 2026 | FVP paperwork does not say which pen or barn a carcass came from. Group is as low as we can go. |
| R-12 | Production | N. Spencer | Carcass results by sow farm. | Sow farm by month | Monthly | Should | Fall 2026 | Most loads are mixed. Nancy accepts that this is an estimate for mixed loads. |
| R-13 | Grower Accounting | L. Marquez | Closeouts stay with the grower who had the site when the group was placed. Today they jump to the new grower when a site changes hands. | Site by day | Nightly | Should | Before September closeout bonuses | 11 sites changed grower in 2025. |
| R-14 | Accounting | J. Soto | Same carcass reporting for Siouxland Prime Pork. | Carcass | n/a | Later | Not set | SPP sends load totals only and has no date for carcass files. Do not block it. |
| R-15 | Feed | R. Tucker | Feed and medicated feed tickets behind a market load. | Load to feed ticket | On request | Later | 2027 | Feed tickets already carry the group code. |
| R-16 | Production | N. Spencer | Barn temperature and humidity next to carcass defects. | Group by day | Monthly | Later | 2027 |   |
| Agreed by L. Schmidt, N. Spencer, J. Soto, R. Tucker and L. Marquez, 8 January 2026. |   |   |   |   |   |   |   |   |

## pigmove\_extract\_2024-07\_to\_2025-12.csv

[Open the file](inputs/pigmove_extract_2024-07_to_2025-12.csv) · CSV table, 511 KB

| MoveID | MoveDate | MoveType | FromSite | FromGroup | ToSite | ToGroup | HeadShipped | HeadReceived | AvgWtLb | LoadTicket | BuyerCode | EnteredDate | LastModified | VoidFlag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 19085 | 2024-07-01 | WN | SF05 |   | N15 | N2426-04 | 474 | 474 | 12.9 |   |   | 2024-07-01 | 2024-07-01 | N |
| 19086 | 2024-07-01 | WN | SF07 |   | N06 | N2426-06 | 584 | 583 | 12.9 |   |   | 2024-07-01 | 2024-07-01 | N |
| 19087 | 2024-07-01 | NF | N18 | N2418-11 | F171 | F2426-08 | 777 | 777 | 48.8 |   |   | 2024-07-01 | 2024-07-01 | N |
| 19088 | 2024-07-01 | NF | N18 | N2418-11 | F172 | F2427-02 | 1200 | 1200 | 50.8 |   |   | 2024-07-01 | 2024-07-01 | N |
| 19089 | 2024-07-01 | NF | N18 | N2418-11 | F102 | F2427-03 | 368 | 366 | 50.5 |   |   | 2024-07-01 | 2024-07-01 | N |
| 19090 | 2024-07-01 | MK | W34 | W2351-03 |   |   | 170 | 170 | 288.6 | LT-24-00244 | FVP | 2024-07-01 | 2024-07-01 | N |
| 19091 | 2024-07-01 | MK | W35 | W2352-03 |   |   | 172 | 172 | 291.6 | LT-24-00245 | SPP | 2024-07-01 | 2024-07-01 | N |
| 19092 | 2024-07-01 | MK | W36 | W2352-06 |   |   | 164 | 164 | 286.2 | LT-24-00246 | FVP | 2024-07-01 | 2024-07-01 | N |
| 19093 | 2024-07-01 | MK | W36 | W2352-06 |   |   | 170 | 170 | 279.2 | LT-24-00247 | SPP | 2024-07-01 | 2024-07-01 | N |
| 19094 | 2024-07-01 | MK | W38 | W2402-04 |   |   | 167 | 167 | 283.5 | LT-24-00248 | FVP | 2024-07-01 | 2024-07-01 | N |
| 19095 | 2024-07-01 | MK | W40 | W2403-02 |   |   | 175 | 175 | 283.3 | LT-24-00249 | SPP | 2024-07-01 | 2024-07-01 | N |
| 19096 | 2024-07-01 | MK | W40 | W2403-02 |   |   | 170 | 170 | 289.3 | LT-24-00250 | FVP | 2024-07-01 | 2024-07-01 | N |
| 19097 | 2024-07-01 | MK | W62 | W2403-03 |   |   | 172 | 171 | 287.5 | LT-24-00251 | FVP | 2024-07-01 | 2024-07-07 | N |
| 19098 | 2024-07-01 | MK | W62 | W2403-03 |   |   | 163 | 163 | 283.9 | LT-24-00252 | SPP | 2024-07-01 | 2024-07-01 | N |
| 19099 | 2024-07-01 | MK | F110 | F2407-04 |   |   | 121 | 121 | 264.8 | LT-24-00253 | FVP | 2024-07-01 | 2024-07-01 | N |
| 19100 | 2024-07-01 | MK | F130 | F2408-05 |   |   | 137 | 137 | 282.1 | LT-24-00254 | FVP | 2024-07-01 | 2024-07-01 | N |
| 19101 | 2024-07-01 | MK | F133 | F2409-07 |   |   | 174 | 174 | 281.6 | LT-24-00256 | FVP | 2024-07-01 | 2024-07-01 | N |
| 19102 | 2024-07-01 | MK | F185 | F2409-09 |   |   | 170 | 170 | 285.8 | LT-24-00257 | SPP | 2024-07-01 | 2024-07-01 | N |
| 19103 | 2024-07-01 | MK | F123 | F2410-02 |   |   | 175 | 175 | 284.8 | LT-24-00258 | FVP | 2024-07-01 | 2024-07-01 | N |
| 19104 | 2024-07-01 | MK | F118 | F2410-06 |   |   | 164 | 164 | 278.3 | LT-24-00259 | FVP | 2024-07-01 | 2024-07-01 | N |
| 19105 | 2024-07-01 | MK | F176 | F2411-04 |   |   | 172 | 172 | 284.9 | LT-24-00260 | SPP | 2024-07-01 | 2024-07-01 | N |
| 19106 | 2024-07-01 | WN | SF01 |   | N06 | N2426-06 | 461 | 461 | 13.0 |   |   | 2024-07-02 | 2024-07-02 | N |
| 19107 | 2024-07-01 | WN | SF02 |   | N11 | N2427-01 | 713 | 711 | 12.3 |   |   | 2024-07-02 | 2024-07-02 | N |
| 19108 | 2024-07-01 | MK | F114 | F2408-08 |   |   | 174 | 174 | 291.1 | LT-24-00255 | FVP | 2024-07-02 | 2024-07-02 | N |
| 19109 | 2024-07-02 | WN | SF03 |   | N15 | N2426-04 | 366 | 363 | 13.0 |   |   | 2024-07-02 | 2024-07-02 | N |
| 19110 | 2024-07-02 | WN | SF04 |   | N11 | N2427-01 | 773 | 773 | 13.4 |   |   | 2024-07-02 | 2024-07-02 | N |
| 19111 | 2024-07-02 | WN | SF06 |   | N15 | N2426-04 | 597 | 596 | 12.7 |   |   | 2024-07-02 | 2024-07-02 | N |
| 19112 | 2024-07-02 | MK | W33 | W2350-03 |   |   | 167 | 166 | 280.6 | LT-24-00261 | SPP | 2024-07-02 | 2024-07-02 | N |
| 19113 | 2024-07-02 | CU | W33 | W2350-03 |   |   | 3 | 3 | 214.1 | LT-24-00262 | WLC | 2024-07-02 | 2024-07-02 | N |
| 19114 | 2024-07-02 | MK | W37 | W2402-03 |   |   | 163 | 163 | 278.1 | LT-24-00263 | FVP | 2024-07-02 | 2024-07-02 | N |
| 19115 | 2024-07-02 | MK | F112 | F2408-02 |   |   | 134 | 134 | 289.6 | LT-24-00264 | SPP | 2024-07-02 | 2024-07-02 | N |
| 19116 | 2024-07-02 | MK | F117 | F2409-06 |   |   | 174 | 174 | 287.0 | LT-24-00265 | SPP | 2024-07-02 | 2024-07-02 | N |
| 19117 | 2024-07-02 | MK | F162 | F2410-05 |   |   | 174 | 173 | 279.6 | LT-24-00266 | FVP | 2024-07-02 | 2024-07-02 | N |
| 19118 | 2024-07-03 | WN | SF08 |   | N16 | N2427-04 | 610 | 608 | 12.5 |   |   | 2024-07-03 | 2024-07-03 | N |
| 19119 | 2024-07-03 | TR | F113 | F2408-07 | F117 | F2409-06 | 122 | 121 | 244.3 |   |   | 2024-07-03 | 2024-07-03 | N |
| 19120 | 2024-07-03 | NF | N34 | N2418-12 | F102 | F2427-03 | 834 | 834 | 55.7 |   |   | 2024-07-03 | 2024-07-03 | N |
| 19121 | 2024-07-03 | NF | N34 | N2418-12 | F173 | F2427-05 | 282 | 281 | 53.9 |   |   | 2024-07-03 | 2024-07-03 | N |
| 19122 | 2024-07-03 | MK | F146 | F2408-14 |   |   | 165 | 165 | 285.9 | LT-24-00267 | FVP | 2024-07-03 | 2024-07-03 | N |
| 19123 | 2024-07-03 | MK | F221 | F2409-08 |   |   | 174 | 173 | 283.0 | LT-24-00268 | FVP | 2024-07-03 | 2024-07-03 | N |
| 19124 | 2024-07-04 | WN | SF01 |   | N20 | N2427-06 | 406 | 406 | 13.1 |   |   | 2024-07-04 | 2024-07-04 | N |
| 19125 | 2024-07-04 | WN | SF02 |   | N08 | N2426-07 | 658 | 655 | 12.8 |   |   | 2024-07-04 | 2024-07-04 | N |
| 19126 | 2024-07-04 | WN | SF05 |   | N20 | N2427-06 | 511 | 511 | 14.1 |   |   | 2024-07-04 | 2024-07-04 | N |
| 19127 | 2024-07-04 | WN | SF07 |   | N11 | N2427-01 | 572 | 572 | 13.3 |   |   | 2024-07-04 | 2024-07-04 | N |
| 19128 | 2024-07-04 | NF | N22 | N2419-02 | F173 | F2427-05 | 919 | 918 | 53.6 |   |   | 2024-07-04 | 2024-07-04 | N |
| 19129 | 2024-07-04 | NF | N22 | N2419-02 | F179 | F2427-07 | 1197 | 1197 | 53.2 |   |   | 2024-07-04 | 2024-07-04 | N |
| 19130 | 2024-07-04 | MK | W35 | W2352-03 |   |   | 165 | 165 | 289.0 | LT-24-00270 | SPP | 2024-07-04 | 2024-07-04 | N |
| 19131 | 2024-07-04 | MK | W38 | W2402-04 |   |   | 167 | 166 | 283.9 | LT-24-00271 | FVP | 2024-07-04 | 2024-07-04 | N |
| 19132 | 2024-07-04 | MK | F115 | F2408-10 |   |   | 163 | 163 | 284.6 | LT-24-00272 | SPP | 2024-07-04 | 2024-07-04 | N |
| 19133 | 2024-07-04 | MK | F133 | F2409-07 |   |   | 170 | 170 | 274.1 | LT-24-00273 | SPP | 2024-07-04 | 2024-07-04 | N |
| 19134 | 2024-07-04 | MK | F157 | F2410-03 |   |   | 174 | 174 | 281.4 | LT-24-00274 | FVP | 2024-07-04 | 2024-07-04 | N |
| 19135 | 2024-07-04 | MK | F118 | F2410-06 |   |   | 171 | 170 | 282.2 | LT-24-00275 | FVP | 2024-07-04 | 2024-07-04 | N |
| 19136 | 2024-07-04 | MK | F119 | F2412-02 |   |   | 168 | 168 | 281.2 | LT-24-00276 | FVP | 2024-07-04 | 2024-07-04 | N |
| 19137 | 2024-07-04 | MK | W34 | W2351-03 |   |   | 172 | 172 | 291.2 | LT-24-00269 | FVP | 2024-07-05 | 2024-07-05 | N |
| 19138 | 2024-07-05 | WN | SF03 |   | N20 | N2427-06 | 429 | 428 | 13.3 |   |   | 2024-07-05 | 2024-07-05 | N |
| 19139 | 2024-07-05 | WN | SF04 |   | N20 | N2427-06 | 728 | 725 | 13.2 |   |   | 2024-07-05 | 2024-07-05 | N |
| 19140 | 2024-07-05 | WN | SF08 |   | N16 | N2427-04 | 609 | 609 | 13.6 |   |   | 2024-07-05 | 2024-07-05 | N |
| 19141 | 2024-07-05 | NF | N23 | N2420-07 | F184 | F2427-09 | 1111 | 1111 | 51.6 |   |   | 2024-07-05 | 2024-07-23 | N |
| 19142 | 2024-07-05 | MK | W36 | W2352-06 |   |   | 168 | 167 | 294.9 | LT-24-00277 | SPP | 2024-07-05 | 2024-07-16 | N |
| 19143 | 2024-07-05 | MK | W36 | W2352-06 |   |   | 173 | 173 | 279.2 | LT-24-00278 | FVP | 2024-07-05 | 2024-07-05 | N |

… (5,901 more rows in the original file)

## source\_and\_server\_profile.xlsx

[Open the file](inputs/source_and_server_profile.xlsx) · Excel workbook, 15 KB

**Sheet: Source tables**

| Source table profile - taken 12 Jan 2026 (C. Marshall) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Source system | Table / file | What a row is | Rows today | Rows added 2025 | Change marker | How it is loaded now | Notes |
| HerdTrack (sow system, vendor-hosted, read over VPN) | SOWEVENT | One event on one sow: breed, farrow, wean, remove | 2547460 | 359525 | LASTMOD, trustworthy since 2021 | Full copy nightly | Slow because of the VPN pull, not the size of the table. |
| GroupTrac (pig flow, on site) | PIGMOVE | One movement of pigs between two sites, or off a site to a buyer | 25173 | 3949 | LastModified; voids are flagged, never deleted | Full copy nightly | Extract supplied for moves dated Jul 2024 to Dec 2025. See Move codes sheet. |
| GroupTrac | PIGGROUP | One group of pigs at one site from first placement to close | 3502 | 475 | LastModified | Full copy nightly | Close date filled when head reaches zero. |
| GroupTrac | SITE | One site (sow farm, nursery, finisher, wean-to-finish) | 236 | 3 | None | Full copy nightly | Current values only. 11 sites changed contract grower in 2025; the old grower name is not kept here. Change dates are in the contract file in Grower Accounting. |
| MillMate (feed mill) | FEEDTKT | One bin drop on one feed ticket | 441278 | 61390 | TICKET\_DT; tickets are not edited after 3 days | Full copy nightly |   |
| BarnLink (controllers) | READING | One sensor reading, hourly roll-up | 528700000 | 88060000 | READ\_TS | Previous day only | Kept 6 years in the warehouse. The first purge is due this month. |
| Settlement (Accounting) | LOADSETTLE | One settled market load | 19032 | 2660 | POST\_DT | Full copy nightly | Includes both packers and cull buyer. |
| Compliance (Lauren) | Open Pen certificates | One certificate period for one sow farm | 6 | 5 | None - kept in a workbook | Not loaded | See Certificates sheet. Lauren will keep the list; we need a controlled way to take it in. |
| Floyd Valley Packing (FVP) | Carcass detail file, layout 2.1 | One carcass | 0 | 275376 | FileID + FileVersion | Not loaded | Rows added 2025 = carcasses FVP would have sent for 2025. FVP will supply 2024 (264,918 carcasses) and 2025 in layout 2.1, available from 2 Mar 2026. |

**Sheet: Move codes**

| GroupTrac PIGMOVE - columns and codes |   |
|---|---|
| Column / code | Meaning |
| WN | Weaned pigs from a sow farm into a nursery or wean-to-finish group. FromGroup is blank; FromSite is the sow farm. MoveDate is the wean date. |
| NF | Nursery to finisher |
| TR | Tail-enders moved from a group that is closing into another group that is already marketing |
| MK | Market load to a packer. LoadTicket is filled, ToSite and ToGroup are blank. |
| CU | Cull load |
| BuyerCode | FVP = Floyd Valley Packing Company. SPP = Siouxland Prime Pork. WLC = Wall Lake Cull Market. |
| Site codes | SFnn sow farm, Nnn nursery, Fnnn finisher, Wnn wean-to-finish |
| Group codes | Site type, two-digit year and ISO week of first placement, then a sequence: F2532-07 |
| HeadShipped / HeadReceived | Difference is dead on arrival. HeadReceived is the count that goes into the receiving group. |
| VoidFlag | Y = entered wrong and cancelled. The right movement is entered under its own MoveID. Ignore Y rows. |
| EnteredDate | Date the movement was keyed. Barn crews key from paper tickets. |
| LastModified | Date of the last edit. Head counts, weights and dates do get edited after the fact. |
| Coverage | Origins are complete for market loads dated 1 Apr 2025 or later. Earlier loads can reach back past the start of the extract. |

**Sheet: Certificates**

| Open Pen sow farm certificates - list kept by L. Schmidt, as of 14 Jan 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Certificate no. | Sow farm | Active from | Active through | Status today | Remarks |
| OPA-1147 | SF04 | 2025-01-13 | 2026-01-12 | Expired | Renewed as OPA-1209 |
| OPA-1152 | SF02 | 2025-02-10 | 2026-02-09 | Active | Renewal inspection booked 27 Jan 2026 |
| OPA-1158 | SF07 | 2025-03-17 | 2025-06-05 | Suspended | Suspended from 6 Jun 2025: pens short of required space after gate change |
| OPA-1158-R | SF07 | 2025-07-11 | 2026-03-16 | Active | Reinstated 11 Jul 2025 after re-inspection |
| OPA-1163 | SF05 | 2025-04-28 | 2026-04-27 | Active |   |
| OPA-1209 | SF04 | 2026-01-13 | 2027-01-12 | Active | Renewal of OPA-1147 |
| Active from and Active through are both inclusive. A farm with no row for a date was not certified on that date. |   |   |   |   |   |
| SF08: conversion under way, inspection expected April 2026. SF01, SF03 and SF06: no plans to convert before 2027. |   |   |   |   |   |

**Sheet: Sow farms**

| Sow farms |   |   |   |   |
|---|---|---|---|---|
| Site code | Name | Premises ID | Sow inventory | IsOpenPen in dw.DimSite today |
| SF01 | Lake View | 00K4X7P | 1650 | 0 |
| SF02 | Cedar Bend | 00M2R9D | 2400 | 1 |
| SF03 | Auburn East | 00J8T3W | 1450 | 0 |
| SF04 | Indian Creek | 00N5C6H | 2800 | 1 |
| SF05 | Early South | 00L9V2K | 1900 | 1 |
| SF06 | Nemaha | 00H3F8Q | 2000 | 0 |
| SF07 | Wall Lake | 00P6B4R | 2100 | 1 |
| SF08 | Schaller | 00K7D5Z | 2100 | 0 |

**Sheet: Key checks**

| How the keys line up between systems |   |   |   |
|---|---|---|---|
| Join | Checked on | Result | What was found |
| FVP LoadTicket to GroupTrac LoadTicket | FVP loads Jul-Dec 2025 | 97.9% match as received; 99.8% after clean-up | FVP drops the hyphens (LT2502457) and sometimes the leading zeros (LT-25-2457). The last 0.2% were mis-keyed at the dock and were matched by hand on kill date and head count. |
| FVP PremisesID to SITE | Same | 100% | Premises ID is unique per site in GroupTrac. Two sites were issued new Premises IDs in 2024; old IDs are in SITE.NOTES. |
| FVP TattooNo to site | Same | 94.1% | Tattoos get swapped between sites. Do not use as a key. |
| MillMate SITE\_NO to SITE | All 2025 tickets | 99.6% | MillMate uses a 4-digit number; map is dw.SiteMap. |
| HerdTrack FARM\_ID to SITE | All | 100% | Numeric 1-8 to SF01-SF08, map is dw.SiteMap. |
| LOADSETTLE LoadTicket to GroupTrac LoadTicket | All 2025 loads | 100% |   |
| PIGGROUP.SourceSowFarm | Closed groups 2025 | Always filled | Holds one farm only: the farm that sent the most pigs in the first placement week. Keyed by hand at placement. |

**Sheet: Warehouse tables**

| NRPDW tables - rows and space, 12 Jan 2026 |   |   |   |   |
|---|---|---|---|---|
| Table | Rows | Data GB | Index GB | Load pattern |
| dw.FactBarnReading | 528700000 | 31.8 | 6.1 | Previous day added. Clustered columnstore. |
| dw.FactSowEvent | 2547460 | 0.6 | 0.5 | Truncate and reload |
| dw.FactFeedDelivery | 441278 | 0.1 | 0.1 | Truncate and reload |
| dw.FactGroupDaily | 473316 | 0.1 | 0.1 | Rebuilt for every group since Jan 2019, one group at a time (cursor) |
| dw.FactCloseout | 3312 | 0.01 | 0.01 | Truncate and reload |
| dw.FactLoadSale | 19032 | 0.01 | 0.01 | Truncate and reload |
| dw.Dim tables (all) | 9800 | 0.02 | 0.02 | Updated in place |
| stg schema (all) | 91500000 | 7.9 | 0.4 | Barn readings kept 1 year; the rest are last night only |

**Sheet: Server**

| Warehouse server |   |
|---|---|
| Item | Value |
| Server | NRPSQL02, virtual machine, Sac City office |
| Version | SQL Server 2022 Standard Edition, CU 21, Windows Server 2022 |
| Processor and memory | 8 virtual cores, 96 GB RAM, max server memory 84 GB |
| Data drive | 250 GB, 136 GB free on 12 Jan 2026 |
| What is on the data drive | NRPDW about 48 GB; Power BI Report Server, SSRS and archive databases about 66 GB |
| Log drive / tempdb drive | 80 GB / 60 GB |
| Growth of data drive, last 12 months | 7.4 GB, nearly all barn readings |
| Recovery | Full; log backups hourly from 06:00 to 21:00 |
| Nightly job | Starts 22:00. Full backup starts 05:00 and has to have the drive to itself. Reports refresh at 05:30. |
| Test server | NRPSQL-T, same size. Refreshed from production on the first Monday of the month. |
| Clients | Power BI (reports), Excel, SSRS for anything printed or sent out |
| Load tooling | SSIS packages and T-SQL procedures under SQL Agent |

**Sheet: Pilot timings**

| Pilot runs on NRPSQL-T, 6-9 Jan 2026 (average of three runs each) |   |   |
|---|---|---|
| What was run | Minutes | Notes |
| Stage one kill day of FVP carcass files | 2 | 5 to 7 files |
| Load one kill day to a trial carcass table with key look-ups | 4 |   |
| Load certificate list | 1 |   |
| Work out sow-farm shares for every group since Jan 2019 | 23 | Recursive query over PIGMOVE |
| Same, only groups open or touched in the last 60 days | 3 | Includes following changes through to the groups they were moved into |
| FACT\_GROUPDAILY rewritten as one set-based statement, groups open or closed in the last 60 days | 12 | Replaces the step that runs now. Matched the old result to the head on 3 test nights. |
| STG\_SOWEVENT pulling by LASTMOD, last 7 days | 9 | Replaces the full copy. Needs a weekly full compare for deletes, about 100 minutes. |
| FACT\_SOWEVENT merging those changes | 5 | Replaces truncate and reload |
| Eligibility list and origin statement tables | 2 |   |
| Space, trial load of FVP carcass detail for July to December 2025: |   |   |
| Rows loaded | 141644 |   |
| Raw CSV files, MB | 31.9 |   |
| Table, no compression, MB | 43.5 |   |
| Table, page compression, MB | 19 |   |
| Table, clustered columnstore, MB | 7.8 |   |
| Each nonclustered index, page compression, MB | 2.8 |   |

## steering\_minutes\_2026-01-13.docx

[Open the file](inputs/steering_minutes_2026-01-13.docx) · Word document, 38 KB

#### Data Steering Committee - Minutes

Tuesday 13 January 2026, 1:30 p.m., Sac City office, conference room B

Present: Jack Soto (CFO, chair), Marilyn Delgado (Information Systems), Nancy Spencer (Production), Roy Tucker (Feed and Dispatch), Lauren Schmidt (Compliance), Linda Marquez (Grower Accounting, minutes). James Hussain was at the Schaller remodel walk-through.

##### 1. Floyd Valley Open Pen agreement

Jack reported that the agreement was signed on 18 December. First program loads deliver Monday 6 July 2026. We start at about 2,900 program head a week from Indian Creek, Cedar Bend, Early South and Wall Lake. Schaller joins when it is certified. Total head to Floyd Valley, program and regular together, is planned at 340,000 a year from July 2026, up from about 277,000 in 2025. A load that fails on origin is paid as a regular load, and three failed statements in a quarter puts us on review.

Nancy said Production will fill program groups from certified farms only, starting with pigs weaned the week of 5 January. She does not expect the flow to be perfect and tail-enders will still be combined.

##### 2. Warehouse

- The committee accepts the requirements list of 8 January. Must items are in place for 6 July. Should items follow. Later items are not scheduled.

- Marilyn will bring a database strategy to the meeting on Thursday 29 January. The committee will approve or turn down the approach and the dates at that meeting.

- No new server, edition change or cloud move before fiscal 2027 (begins 1 October 2026). The work fits on what we have.

- Up to \$19,000 is set aside for outside load development at \$95 an hour, not available before 2 March. Jack wants to see the hours before any of it is spent.

##### 3. People and dates

| Who                               | Time for this work              | Remarks                                            |
|-----------------------------------|---------------------------------|----------------------------------------------------|
| Cheyenne Marshall, load developer | 22 hours a week from 2 February | None 30 March to 10 April (general ledger upgrade) |
| Juan Fuller, report developer     | 14 hours a week from 2 February | None 30 March to 10 April                          |
| James Hussain, database architect | As needed                       | Design, reviews, sign-off of each release          |

- General ledger upgrade: 30 March to 10 April. No warehouse releases in those two weeks.

- Floyd Valley conformance test: 1 to 12 June. Five sample origin statements and one timed trace.

- Warehouse releases go in on Thursdays. Last release before the start is Thursday 25 June.

- September closeout bonuses are calculated from 8 September. Linda asked that the grower-change problem be fixed by then.

##### 4. Nightly job

Roy asked why the morning feed report was late twice, on 9 December and 4 January. Marilyn said the sow system pull failed and had to run again on both nights. Cheyenne has tried some changes on the test server. Marilyn asked that the strategy deal with the length of the nightly job for the whole first year of the program and not only for July.

##### 5. Next meeting

Thursday 29 January 2026, 1:30 p.m.
