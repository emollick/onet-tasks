# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## design\_note.docx

[Open the file](output/design_note.docx) · Word document, 42 KB

To Peggy Gibson, for the whole group. October 23, 2026.  
Goes with milk_ddl.sql, milk_pilot.sqlite and standing_answers.xlsx.

#### In short

- **Nothing is ever overwritten.** A changed ticket or a lab rerun goes in as a new row, booked in the next final to go out. Field staff see one number, the latest. Audit can pull any final exactly as it was issued.

- **The pilot ties to July.** Its July final matches Anita’s July register for all 62 members: pounds, butterfat, protein and other solids. August is ready for Anita to check.

- **Five people get something different from what they asked for:** Josh, Diane, Keisha, Willie and George. Section 4 says what and why.

- **George has two things to do before running the script:** set the July, August and September 2026 filegroups writable, and sign off on ordinary row storage for the facts (section 5).

#### 1. What one row means

| **Table**          | **One row is**                                                                                                                                                                                                    |
|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| fact_pickup        | One tank pumped onto a load, per version. The first version is the ticket with its first lab result. Each later ticket change or rerun adds a version. Pounds and the tests they are paid on sit on the same row. |
| fact_lab_result    | One result the lab sent for one sample. A rerun is another row.                                                                                                                                                   |
| fact_plant_receipt | One delivery across a plant scale. A load dropped at two plants is two rows.                                                                                                                                      |
| fact_settlement    | One line of a final as issued: one final, one month of milk, one member, one payee. If the month of milk is earlier than the final, the line is a prior-period adjustment (PPA).                                  |
| dim_member         | One membership, not one member number.                                                                                                                                                                            |
| dim_farm           | One farm, meaning one state dairy permit, whoever owns it, as it stands today.                                                                                                                                    |
| dim_farm_history   | One farm for one stretch of dates when its name, place, district and field rep stayed the same.                                                                                                                   |
| dim_payee          | One payee.                                                                                                                                                                                                        |
| brg_member_farm    | One member shipping from one farm for one stretch of dates.                                                                                                                                                       |
| brg_payee_split    | One line of a payee split set, as payroll keyed it.                                                                                                                                                               |
| Small lists        | One row per day, monthly final, district, hauler or plant: dim_date, dim_settlement, dim_district, dim_hauler, dim_plant.                                                                                         |

Nobody has to read these directly. Reports go through 23 views, which do the joining.

#### 2. How one change travels

Salmon River Holsteins, pickup of July 18, load 418609. Four rows in fact_pickup, none edited:

| **Version** | **What happened**                       | **Pounds** | **Butterfat** | **Booked in**         |
|-------------|-----------------------------------------|------------|---------------|-----------------------|
| 1           | Ticket posted July 19, first lab result | 7,745      | 4.07%         | July final            |
| 2           | Ticket weight changed August 20         | 7,365      | 4.07%         | August final (PPA)    |
| 3           | Lab rerun September 8                   | 7,365      | 4.34%         | August final (PPA)    |
| 4           | Ticket weight changed September 21      | 7,885      | 4.34%         | September final (PPA) |

A field rep sees 7,885 pounds at 4.34%. The August register still shows what we knew on September 15.

#### 3. The calls, and why

1.  **Months are split by the final a row was booked in, not by pickup date.** George closes August two business days after its cutoff and will not reopen it, yet August tickets keep changing. Booking the change in September’s final lets both be true. It is also how PP-07 already handles PPAs.

2.  **The register is stored, not worked out on demand.** When a final goes out, its lines are saved with the names as printed. A check view works every issued final out again from the pickups and lists any difference. Today it lists none.

3.  **A member is a membership.** Number 2217 was Pigeon Hill Farm until July 31 and is Milton Crossing Farm from September 1. The August final owed 162 pounds of July milk to Pigeon Hill. Going by number would have handed it to Milton Crossing.

4.  **A farm’s district is looked up by pickup date.** Moira Station moved to D1 effective August 1, but that was keyed on September 21, after August had closed. The lookup puts its August milk in D1 without touching a closed month.

5.  **Splits keep both dates:** the pickup date they start and when they were keyed. Cold Hollow’s new split starts August 1 but was keyed September 22, so the August final stands and the move waits for September.

6.  **A pickup is not stored until its lab result is in.** The database enforces this. In the pilot every pickup had a result; about a third had it one night after the ticket.

7.  **Each sample counts once for cell count,** even when its tank filled two trucks. Counting by truck would put Lincoln Corners at 406 and over the export limit. Counting by sample it is 385, and OK.

8.  **Lab times are UTC and cutoffs are Burlington time.** Everything is compared in UTC. One July rerun landed at 5:48 pm on cutoff day, so it is on the August final, not July’s.

#### 4. Who isn’t getting what they asked for

| **Who**    | **Asked for**                                                        | **Gets instead**                                                                                                                                                                              | **Why**                                                                                                                                                                                                                                                                                                                       |
|------------|----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Josh**   | New lab numbers and weights to replace the old ones                  | v_pickup_current: one row per pickup, latest ticket, latest test, no versions showing                                                                                                         | PP-07 and Audit both need the old number kept. Reps never see it.                                                                                                                                                                                                                                                             |
| **Diane**  | One table, one row per farm per month, with payee and plant          | v_finance_month: one table, no joins, one row per farm, month, member, payee and plant                                                                                                        | In August, 27 of 62 farms had more than one payee and 52 shipped to more than one plant. One row per farm can’t hold that without counting pounds twice. These rows add up correctly by payee and by plant. Work out tests as pounds over pounds; never average the percents. Over/short by farm is only a share of the load. |
| **Keisha** | A real foreign key from each pickup to the lab result it was paid on | The test values are on the pickup row and cannot be blank. v_check_lab lists any row that disagrees with the lab’s own record. Every other key she asked for is there: 15 primary, 23 foreign | SQL Server will not move an old month out of a table that another table points to. I tried it and it refused. Retention depends on that move, with constraints left on. The comparison to the lab’s record is a report, not a lock.                                                                                           |
| **Willie** | Every column brought across                                          | Every column but three: payee tax ID, bank routing number, bank account                                                                                                                       | Nobody asked for them, dollars are out of scope, and 14 of the 72 tax IDs look like Social Security numbers. The rest came across because a closed month can’t be filled in later.                                                                                                                                            |
| **George** | Columnstore for facts                                                | Compressed row storage; his sign-off needed                                                                                                                                                   | See section 5. The months are too small for columnstore.                                                                                                                                                                                                                                                                      |

**As asked:** Anita gets the register by member and by payee, plus what is waiting for the next final. Vincent gets over/short by hauler and by plant. Lisa gets all seven questions. Keisha can pull the August 2026 final, by member and payee, until September 2033. Josh also gets districts on the old map, next to district at pickup and district now, in v_district_pounds.

#### 5. Sizing and sign-off for George

At 84 months, whole cooperative. Rows come from the 12-month average in source_volumes.csv, plus changes: the after-cutoff counts in that file, and the pilot’s rate for changes before cutoff. Megabytes were measured on SQL Server 2022 with made-up data at that volume, indexes included.

| **Table**                                           | **Rows a month** | **Rows at 84 months** | **MB**          |
|-----------------------------------------------------|------------------|-----------------------|-----------------|
| fact_pickup                                         | 61,900           | 5,200,000             | 1,030           |
| fact_lab_result                                     | 58,900           | 4,950,000             | 175             |
| fact_plant_receipt                                  | 16,600           | 1,395,000             | 62              |
| fact_settlement                                     | 7,100            | 596,000               | 50              |
| brg_payee_split                                     |                  | 25,000 \*             | 2               |
| dim_farm_history                                    |                  | 9,000 \*              | 1               |
| dim_payee                                           |                  | 7,500 \*              | under 1         |
| dim_member, brg_member_farm                         |                  | 5,200 each \*         | under 1 each    |
| dim_farm                                            |                  | 4,500 \*              | under 1         |
| dim_date                                            |                  | 3,652                 | under 1         |
| dim_settlement, dim_district, dim_hauler, dim_plant |                  | under 100 each        | under 1 in all  |
| **Total**                                           |                  |                       | **about 1,320** |

\* My allowance for turnover, not a source figure. Each month’s filegroup comes to about 16 MB. Allow two or three more for months still open.

- **Sign-off needed: row storage.** The biggest fact gets about 62,000 rows a month. Columnstore only compresses a load of 102,400 rows or more. I tried one month: it stayed uncompressed at 7.1 MB, against 7.5 MB for compressed row storage.

- **Open three filegroups first.** On your calendar FG_MLK_202607, 202608 and 202609 have closed. They are empty, but a table can’t be created on a read-only filegroup. The script checks this first and stops with a message. Please close them once the opening load is in.

- **The partition column is settle_period,** the final’s month as a number such as 202608. fact_settlement will not reach a million rows. It is partitioned anyway so each issued register is locked with its month.

- **Say now if you want another index.** One can’t be added to a month after it closes.

- **What was tested.** The script ran top to bottom in an empty schema on SQL Server 2022 Developer edition. With the pilot’s data loaded, every reporting view gave the pilot’s answer. Closing a month, adding one, and switching one out with constraints on all worked. It has not been run in CBDW, and the nightly load job still has to be written.

#### 6. What the pilot turned up

- **Vincent:** Barnet Center Trucking (H17) is short 0.693% for the quarter, or 40,015 pounds. The other four run 0.144% to 0.243%. H17 was short on all 138 of its loads, by about the same rate each month and at both plants it serves. It also makes Swanton look bad: without H17, Swanton is short 0.177%. The data shows the gap, not the cause.

- **Josh:** Three farms are over 400,000 at September 30: Beekmantown (468.0), Snake Mountain’s lower barn (431.0) and Stevens River (417.0). Five more are not determined.

#### 7. What I need from you

- **Anita:** check August against standing_answers.xlsx, tabs Q3a and Q4a. Leave out any PPAs on June or earlier milk (register PSR-211); none are in the extract. The design does not take milk from before July 2026, so those stay on PSR-211.

- **Anita:** the October final’s cutoff. October milk can’t load until it is in dim_settlement. Also, what do we pay when a sample is lost and there is never a result? PP-07 doesn’t say, and such a pickup would wait outside the tables.

- **Peggy and Lisa:** decide who may open the analytics share before the pilot goes on it. It names each member’s lenders and their percentages.

- **Willie:** producer_master.xlsx still holds the tax IDs and bank accounts. Please move it off the share.

## milk\_ddl.sql

[Open the file](output/milk_ddl.sql) · SQL code, 51 KB

```
/* =====================================================================
   milk_ddl.sql
   Milk tables for CBDW, schema mlk.  SQL Server 2022 Enterprise, level 160.
   Built to DBS-14 issue 6.

   HOW TO RUN
     Top to bottom, in CBDW, in an empty mlk schema. Batches are split by GO.
     From the command line:  sqlcmd -S <server> -d CBDW -b -i milk_ddl.sql
     The first check confirms that the filegroups are there and writable and
     that nothing from an earlier run is in the way. If it fails it says what
     is wrong, and nothing is created.

   BEFORE YOU RUN IT: FG_MLK_202607, 202608 AND 202609 MUST BE READ_WRITE
     On the DBS-14 calendar those months have closed. They are empty, but a
     table cannot be created on a read-only filegroup. Leave them writable for
     this script and the opening load, then close them.

   PARTITION COLUMN: settle_period (int, yyyymm)
     The final a row was booked in, NOT the month the milk was picked up.
     A ticket change or lab rerun that arrives after the August cutoff is
     about August milk but is booked in 202609. That is why a closed
     filegroup never has to be reopened.

   THE RULE FOR EVERY FACT
     Insert only. A change is a new row in the open month. No row is ever
     updated, and no "current" flag is kept, because the old row may be
     sitting in a read-only filegroup.

   ROWSTORE, NOT COLUMNSTORE  (DBS-14 section 7: needs your sign-off)
     About 62,000 rows a month at most in any fact. Columnstore does not
     compress a rowgroup on load under 102,400 rows, so no month would ever
     get there. All four facts are clustered rowstore, PAGE compressed.

   CONTENTS
     1 preflight   2 partitioning   3 dimensions and bridges   4 facts
     5 foreign keys   6 indexes   7 fixed reference rows   8 views
     9 running notes for Database Services (comments only)
   ===================================================================== */

/* ---------------------------------------------------------------------
   1. Preflight
   --------------------------------------------------------------------- */
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
SET NOCOUNT ON;
SET XACT_ABORT ON;
GO

DECLARE @missing nvarchar(max), @closed nvarchar(max), @found int;

SELECT @missing = STRING_AGG(w.fg, N', ')
FROM (VALUES (N'FG_MLK_EMPTY'),
             (N'FG_MLK_202607'), (N'FG_MLK_202608'), (N'FG_MLK_202609'),
             (N'FG_MLK_202610'), (N'FG_MLK_202611'), (N'FG_MLK_202612'),
             (N'FG_MLK_202701'), (N'FG_MLK_202702'), (N'FG_MLK_202703'),
             (N'FG_MLK_202704'), (N'FG_MLK_202705'), (N'FG_MLK_202706'),
             (N'FG_MLK_202707'), (N'FG_MLK_202708'), (N'FG_MLK_202709'),
             (N'FG_MLK_202710'), (N'FG_MLK_202711'), (N'FG_MLK_202712')) AS w (fg)
WHERE NOT EXISTS (SELECT 1 FROM sys.filegroups f WHERE f.name = w.fg);

SELECT @closed = STRING_AGG(CAST(f.name AS nvarchar(max)), N', ')
FROM sys.filegroups f
WHERE f.name LIKE N'FG[_]MLK[_]%' AND f.is_read_only = 1;

SELECT @found = (SELECT COUNT(*) FROM sys.objects WHERE schema_id = SCHEMA_ID(N'mlk'))
              + (SELECT COUNT(*) FROM sys.partition_schemes   WHERE name = N'ps_mlk_month')
              + (SELECT COUNT(*) FROM sys.partition_functions WHERE name = N'pf_mlk_month');

IF @missing IS NOT NULL
BEGIN
    RAISERROR (N'Stopped. Missing filegroups: %s', 16, 1, @missing);
    SET NOEXEC ON;
END
ELSE IF @closed IS NOT NULL
BEGIN
    RAISERROR (N'Stopped. Read-only filegroups: %s. Set them READ_WRITE for this script and the opening load.', 16, 1, @closed);
    SET NOEXEC ON;
END
ELSE IF @found > 0
BEGIN
    RAISERROR (N'Stopped. Schema mlk is not empty, or pf_mlk_month / ps_mlk_month already exist.', 16, 1);
    SET NOEXEC ON;
END;
GO

IF SCHEMA_ID(N'mlk') IS NULL EXEC (N'CREATE SCHEMA mlk');
GO

/* ---------------------------------------------------------------------
   2. Partitioning: one filegroup per final, July 2026 to December 2027.
      The last boundary (999901) is a stopper. It keeps the right-hand end
      partition on FG_MLK_EMPTY, so adding a month is one SPLIT (section 9).
   --------------------------------------------------------------------- */
CREATE PARTITION FUNCTION pf_mlk_month (int)
AS RANGE RIGHT FOR VALUES
   (202607, 202608, 202609, 202610, 202611, 202612,
    202701, 202702, 202703, 202704, 202705, 202706,
    202707, 202708, 202709, 202710, 202711, 202712,
    999901);
GO

CREATE PARTITION SCHEME ps_mlk_month
AS PARTITION pf_mlk_month TO
   (FG_MLK_EMPTY,
    FG_MLK_202607, FG_MLK_202608, FG_MLK_202609, FG_MLK_202610, FG_MLK_202611, FG_MLK_202612,
    FG_MLK_202701, FG_MLK_202702, FG_MLK_202703, FG_MLK_202704, FG_MLK_202705, FG_MLK_202706,
    FG_MLK_202707, FG_MLK_202708, FG_MLK_202709, FG_MLK_202710, FG_MLK_202711, FG_MLK_202712,
    FG_MLK_EMPTY);
GO

/* ---------------------------------------------------------------------
   3. Dimensions and bridges (PRIMARY: never closed, never partitioned)
   --------------------------------------------------------------------- */

-- One row per calendar day.
CREATE TABLE mlk.dim_date (
    calendar_date   date          NOT NULL,
    month_no        int           NOT NULL,   -- yyyymm
    month_start     date          NOT NULL,
    month_end       date          NOT NULL,
    quarter_no      int           NOT NULL,   -- yyyyq
    year_no         smallint      NOT NULL,
    CONSTRAINT PK_dim_date PRIMARY KEY CLUSTERED (calendar_date)
) ON [PRIMARY];
GO

-- One row per monthly final (PP-07 section 1). OPEN until its register is posted to
-- fact_settlement, then ISSUED. PURGED when its partition has been switched out.
CREATE TABLE mlk.dim_settlement (
    settle_period   int           NOT NULL,   -- yyyymm, also the partition key of every fact
    run_no          varchar(12)   NOT NULL,
    cutoff_local    datetime2(0)  NOT NULL,   -- always 5:00 pm Burlington
    cutoff_utc      datetime2(0)  NOT NULL,   -- 21:00 in summer time, 22:00 in winter
    register_date   date          NOT NULL,
    settle_status   varchar(6)    NOT NULL,
    CONSTRAINT PK_dim_settlement PRIMARY KEY CLUSTERED (settle_period),
    CONSTRAINT UQ_dim_settlement_run_no UNIQUE NONCLUSTERED (run_no),
    CONSTRAINT CK_dim_settlement_period CHECK (settle_period BETWEEN 202607 AND 209912
                                               AND settle_period % 100 BETWEEN 1 AND 12),
    CONSTRAINT CK_dim_settlement_status CHECK (settle_status IN ('OPEN', 'ISSUED', 'PURGED'))
) ON [PRIMARY];
GO

-- One row per field district.
CREATE TABLE mlk.dim_district (
    district_sk     smallint      NOT NULL,
    district_cd     varchar(4)    NOT NULL,
    district_name   varchar(60)   NOT NULL,
    CONSTRAINT PK_dim_district PRIMARY KEY CLUSTERED (district_sk),
    CONSTRAINT UQ_dim_district_cd UNIQUE NONCLUSTERED (district_cd)
) ON [PRIMARY];
GO

-- One row per milk hauler.
CREATE TABLE mlk.dim_hauler (
    hauler_sk       smallint      NOT NULL,
    hauler_cd       varchar(4)    NOT NULL,
    hauler_name     varchar(60)   NOT NULL,
    CONSTRAINT PK_dim_hauler PRIMARY KEY CLUSTERED (hauler_sk),
    CONSTRAINT UQ_dim_hauler_cd UNIQUE NONCLUSTERED (hauler_cd)
) ON [PRIMARY];
GO

-- One row per receiving plant.
CREATE TABLE mlk.dim_plant (
    plant_sk        smallint      NOT NULL,
    plant_cd        varchar(4)    NOT NULL,
    plant_name      varchar(60)   NOT NULL,
    CONSTRAINT PK_dim_plant PRIMARY KEY CLUSTERED (plant_sk),
    CONSTRAINT UQ_dim_plant_cd UNIQUE NONCLUSTERED (plant_cd)
) ON [PRIMARY];
GO

-- One row per farm (state dairy permit), whoever owns it, as it stands today.
CREATE TABLE mlk.dim_farm (
    farm_sk         int           NOT NULL IDENTITY (1, 1),
    permit_no       varchar(12)   NOT NULL,
    farm_name       varchar(80)   NOT NULL,
    town            varchar(40)   NOT NULL,
    county          varchar(40)   NOT NULL,
    state_cd        char(2)       NOT NULL,
    district_sk     smallint      NOT NULL,   -- district now
    old_district_sk smallint      NOT NULL,   -- district on the map used before 9/1/2026
    field_rep_cd    varchar(8)    NOT NULL,
    CONSTRAINT PK_dim_farm PRIMARY KEY CLUSTERED (farm_sk),
    CONSTRAINT UQ_dim_farm_permit_no UNIQUE NONCLUSTERED (permit_no)
) ON [PRIMARY];
GO

-- One row per farm per stretch of time its name, place, district and field rep stayed the same.
-- Facts do not point here. Views look the row up by pickup date, so a change keyed late
-- (NY-11436: effective 8/1, keyed 9/21) lands on the right milk without touching a closed fact.
CREATE TABLE mlk.dim_farm_history (
    farm_history_sk int           NOT NULL IDENTITY (1, 1),
    farm_sk         int           NOT NULL,
    valid_from      date          NOT NULL,   -- 1900-01-01 on a farm's first row
    valid_thru      date          NOT NULL,   -- last day included; 9999-12-31 on the latest row
    farm_name       varchar(80)   NOT NULL,
    town            varchar(40)   NOT NULL,
    county          varchar(40)   NOT NULL,
    state_cd        char(2)       NOT NULL,
    district_sk     smallint      NOT NULL,
    field_rep_cd    varchar(8)    NOT NULL,
    CONSTRAINT PK_dim_farm_history PRIMARY KEY CLUSTERED (farm_history_sk),
    CONSTRAINT UQ_dim_farm_history_farm UNIQUE NONCLUSTERED (farm_sk, valid_from),
    CONSTRAINT CK_dim_farm_history_dates CHECK (valid_thru >= valid_from)
) ON [PRIMARY];
GO

-- One row per membership, not per member number. Numbers are handed out again (PP-07 section 5).
CREATE TABLE mlk.dim_member (
    member_sk       int           NOT NULL IDENTITY (1, 1),
    member_no       smallint      NOT NULL,
    member_name     varchar(80)   NOT NULL,
    member_since    date          NOT NULL,
    member_thru     date          NULL,       -- last day in; NULL = still in
    CONSTRAINT PK_dim_member PRIMARY KEY CLUSTERED (member_sk),
    CONSTRAINT UQ_dim_member_no_since UNIQUE NONCLUSTERED (member_no, member_since),
    CONSTRAINT CK_dim_member_no CHECK (member_no BETWEEN 0 AND 9999),
    CONSTRAINT CK_dim_member_dates CHECK (member_thru IS NULL OR member_thru >= member_since)
) ON [PRIMARY];
GO

-- One row per payee. Tax ID, bank routing number and bank account are left out on purpose.
CREATE TABLE mlk.dim_payee (
    payee_sk        int           NOT NULL IDENTITY (1, 1),
    payee_id        varchar(8)    NOT NULL,
    payee_name      varchar(80)   NOT NULL,
    payee_type      varchar(20)   NOT NULL,
    remit_town      varchar(60)   NOT NULL,
    CONSTRAINT PK_dim_payee PRIMARY KEY CLUSTERED (payee_sk),
    CONSTRAINT UQ_dim_payee_id UNIQUE NONCLUSTERED (payee_id)
) ON [PRIMARY];
GO

-- One row per membership per farm it ships from, per stretch of dates.
CREATE TABLE mlk.brg_member_farm (
    member_sk       int           NOT NULL,
    farm_sk         int           NOT NULL,
    from_date       date          NOT NULL,
    thru_date       date          NULL,       -- last day; NULL = still shipping
    CONSTRAINT PK_brg_member_farm PRIMARY KEY CLUSTERED (member_sk, farm_sk, from_date),
    CONSTRAINT CK_brg_member_farm_dates CHECK (thru_date IS NULL OR thru_date >= from_date)
) ON [PRIMARY];
GO

-- One row per line of a payee split set, exactly as payroll keyed it. Insert only.
-- Line 1 is the member. Views give line 1 whatever the other lines leave (33.33 becomes 33.34).
CREATE TABLE mlk.brg_payee_split (
    split_set_no    int           NOT NULL,
    line_no         smallint      NOT NULL,
    member_sk       int           NOT NULL,
    payee_sk        int           NOT NULL,
    eff_date        date          NOT NULL,   -- first pickup date it covers
    keyed_pct       decimal(5,2)  NOT NULL,
    keyed_at_utc    datetime2(0)  NOT NULL,
    CONSTRAINT PK_brg_payee_split PRIMARY KEY CLUSTERED (split_set_no, line_no),
    CONSTRAINT CK_brg_payee_split_line CHECK (line_no >= 1),
    CONSTRAINT CK_brg_payee_split_pct CHECK (keyed_pct > 0 AND keyed_pct <= 100)
) ON [PRIMARY];
GO

/* ---------------------------------------------------------------------
   4. Facts (all four on ps_mlk_month, clustered rowstore, PAGE)
      No foreign key may ever point AT one of these tables. SQL Server
      refuses to SWITCH a partition out of a table another table refers to.
   --------------------------------------------------------------------- */

-- One row per tank pumped onto a load (ticket line), per version.
-- Version 1 is the first ticket with its first lab result. Any later ticket change or lab
-- rerun adds the next version, a full row, booked in the final it first counts in.
-- The tests the milk is paid on are on the row and cannot be blank.
CREATE TABLE mlk.fact_pickup (
    settle_period        int           NOT NULL,
    load_no              int           NOT NULL,
    stop_seq             smallint      NOT NULL,
    version_no           smallint      NOT NULL,
    version_at_utc       datetime2(0)  NOT NULL,   -- when this ticket and this result were both in
    pickup_date          date          NOT NULL,
    pickup_time          time(0)       NOT NULL,
    pickup_month         int           NOT NULL,   -- yyyymm of pickup_date
    hauler_sk            smallint      NOT NULL,
    member_sk            int           NOT NULL,
    farm_sk              int           NOT NULL,
    tank_cd              varchar(4)    NOT NULL,
    ticket_rev           smallint      NOT NULL,
    ticket_status        char(1)       NOT NULL,   -- A active, V void
    lbs                  int           NOT NULL,   -- farm pounds
    temp_f               decimal(4,1)  NULL,
    ticket_posted_at_utc datetime2(0)  NOT NULL,
    sample_id            int           NOT NULL,
    lab_rev              smallint      NOT NULL,
    bf_pct               decimal(4,2)  NOT NULL,
    prot_pct             decimal(4,2)  NOT NULL,
    os_pct               decimal(4,2)  NOT NULL,
    scc_000              int           NOT NULL,   -- somatic cells, thousands per mL
    mun                  decimal(4,1)  NULL,       -- not paid on
    lab_result_at_utc    datetime2(0)  NOT NULL,
    CONSTRAINT PK_fact_pickup PRIMARY KEY CLUSTERED (settle_period, load_no, stop_seq, version_no)
        WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period),
    CONSTRAINT CK_fact_pickup_month  CHECK (pickup_month = YEAR(pickup_date) * 100 + MONTH(pickup_date)),
    CONSTRAINT CK_fact_pickup_period CHECK (settle_period >= pickup_month),
    CONSTRAINT CK_fact_pickup_status CHECK (ticket_status = 'A' OR (ticket_status = 'V' AND lbs = 0)),
    CONSTRAINT CK_fact_pickup_lbs    CHECK (lbs BETWEEN 0 AND 99999),
    CONSTRAINT CK_fact_pickup_tests  CHECK (bf_pct > 0 AND prot_pct > 0 AND os_pct > 0 AND scc_000 > 0),
    CONSTRAINT CK_fact_pickup_rev    CHECK (version_no >= 1 AND ticket_rev >= 0 AND lab_rev >= 0)
) ON ps_mlk_month (settle_period);
GO

-- One row per sample per result the lab sent. A rerun is a new row.
CREATE TABLE mlk.fact_lab_result (
    settle_period        int           NOT NULL,
    sample_id            int           NOT NULL,
    lab_rev              smallint      NOT NULL,
    pickup_date          date          NOT NULL,   -- from the ticket the sample came in on
    bf_pct               decimal(4,2)  NOT NULL,
    prot_pct             decimal(4,2)  NOT NULL,
    os_pct               decimal(4,2)  NOT NULL,
    scc_000              int           NOT NULL,
    mun                  decimal(4,1)  NULL,
    result_at_utc        datetime2(0)  NOT NULL,
    CONSTRAINT PK_fact_lab_result PRIMARY KEY CLUSTERED (settle_period, sample_id, lab_rev)
        WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period),
    CONSTRAINT CK_fact_lab_result_tests CHECK (bf_pct > 0 AND prot_pct > 0 AND os_pct > 0 AND scc_000 > 0)
) ON ps_mlk_month (settle_period);
GO

-- One row per delivery across a plant scale. The plant system sends no changes today;
-- if it ever does, a correction is the next version_no in the open month.
CREATE TABLE mlk.fact_plant_receipt (
    settle_period        int           NOT NULL,
    load_no              int           NOT NULL,
    deliv_seq            smallint      NOT NULL,
    version_no           smallint      NOT NULL,
    pickup_date          date          NOT NULL,   -- pickup date of the load
    plant_sk             smallint      NOT NULL,
    scale_ticket_no      varchar(16)   NOT NULL,
    received_at_local    datetime2(0)  NOT NULL,
    gross_lbs            int           NOT NULL,
    tare_lbs             int           NOT NULL,
    net_lbs              int           NOT NULL,
    drug_test            char(3)       NOT NULL,
    receipt_status       char(1)       NOT NULL,   -- A accepted, R rejected
    CONSTRAINT PK_fact_plant_receipt PRIMARY KEY CLUSTERED (settle_period, load_no, deliv_seq, version_no)
        WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period),
    CONSTRAINT CK_fact_plant_receipt_net    CHECK (net_lbs = gross_lbs - tare_lbs AND net_lbs > 0),
    CONSTRAINT CK_fact_plant_receipt_status CHECK (receipt_status IN ('A', 'R'))
) ON ps_mlk_month (settle_period);
GO

-- One row per final, per month of milk, per membership, per payee: the register as issued.
-- Own-month milk has pickup_month = settle_period. Anything else is a PPA.
-- Names are stored as printed. Posted once from v_final_due when the final goes out.
CREATE TABLE mlk.fact_settlement (
    settle_period        int           NOT NULL,
    pickup_month         int           NOT NULL,
    member_sk            int           NOT NULL,
    payee_sk             int           NOT NULL,
    member_no            smallint      NOT NULL,
    member_name          varchar(80)   NOT NULL,
    payee_id             varchar(8)    NOT NULL,
    payee_name           varchar(80)   NOT NULL,
    lbs                  decimal(13,4) NOT NULL,   -- not rounded; see PP-07 section 2
    bf_lbs               decimal(17,8) NOT NULL,
    prot_lbs             decimal(17,8) NOT NULL,
    os_lbs               decimal(17,8) NOT NULL,
    CONSTRAINT PK_fact_settlement PRIMARY KEY CLUSTERED (settle_period, pickup_month, member_sk, payee_sk)
        WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period),
    CONSTRAINT CK_fact_settlement_period CHECK (settle_period >= pickup_month)
) ON ps_mlk_month (settle_period);
GO

/* ---------------------------------------------------------------------
   5. Foreign keys. WITH CHECK, no cascades.
   --------------------------------------------------------------------- */
ALTER TABLE mlk.dim_farm WITH CHECK ADD CONSTRAINT FK_dim_farm_district
    FOREIGN KEY (district_sk) REFERENCES mlk.dim_district (district_sk);
ALTER TABLE mlk.dim_farm WITH CHECK ADD CONSTRAINT FK_dim_farm_old_district
    FOREIGN KEY (old_district_sk) REFERENCES mlk.dim_district (district_sk);
ALTER TABLE mlk.dim_farm_history WITH CHECK ADD CONSTRAINT FK_dim_farm_history_farm
    FOREIGN KEY (farm_sk) REFERENCES mlk.dim_farm (farm_sk);
ALTER TABLE mlk.dim_farm_history WITH CHECK ADD CONSTRAINT FK_dim_farm_history_district
    FOREIGN KEY (district_sk) REFERENCES mlk.dim_district (district_sk);
ALTER TABLE mlk.brg_member_farm WITH CHECK ADD CONSTRAINT FK_brg_member_farm_member
    FOREIGN KEY (member_sk) REFERENCES mlk.dim_member (member_sk);
ALTER TABLE mlk.brg_member_farm WITH CHECK ADD CONSTRAINT FK_brg_member_farm_farm
    FOREIGN KEY (farm_sk) REFERENCES mlk.dim_farm (farm_sk);
ALTER TABLE mlk.brg_payee_split WITH CHECK ADD CONSTRAINT FK_brg_payee_split_member
    FOREIGN KEY (member_sk) REFERENCES mlk.dim_member (member_sk);
ALTER TABLE mlk.brg_payee_split WITH CHECK ADD CONSTRAINT FK_brg_payee_split_payee
    FOREIGN KEY (payee_sk) REFERENCES mlk.dim_payee (payee_sk);
GO

ALTER TABLE mlk.fact_pickup WITH CHECK ADD CONSTRAINT FK_fact_pickup_settlement
    FOREIGN KEY (settle_period) REFERENCES mlk.dim_settlement (settle_period);
ALTER TABLE mlk.fact_pickup WITH CHECK ADD CONSTRAINT FK_fact_pickup_month
    FOREIGN KEY (pickup_month) REFERENCES mlk.dim_settlement (settle_period);
ALTER TABLE mlk.fact_pickup WITH CHECK ADD CONSTRAINT FK_fact_pickup_date
    FOREIGN KEY (pickup_date) REFERENCES mlk.dim_date (calendar_date);
ALTER TABLE mlk.fact_pickup WITH CHECK ADD CONSTRAINT FK_fact_pickup_hauler
    FOREIGN KEY (hauler_sk) REFERENCES mlk.dim_hauler (hauler_sk);
ALTER TABLE mlk.fact_pickup WITH CHECK ADD CONSTRAINT FK_fact_pickup_member
    FOREIGN KEY (member_sk) REFERENCES mlk.dim_member (member_sk);
ALTER TABLE mlk.fact_pickup WITH CHECK ADD CONSTRAINT FK_fact_pickup_farm
    FOREIGN KEY (farm_sk) REFERENCES mlk.dim_farm (farm_sk);
GO

ALTER TABLE mlk.fact_lab_result WITH CHECK ADD CONSTRAINT FK_fact_lab_result_settlement
    FOREIGN KEY (settle_period) REFERENCES mlk.dim_settlement (settle_period);
ALTER TABLE mlk.fact_lab_result WITH CHECK ADD CONSTRAINT FK_fact_lab_result_date
    FOREIGN KEY (pickup_date) REFERENCES mlk.dim_date (calendar_date);
GO

ALTER TABLE mlk.fact_plant_receipt WITH CHECK ADD CONSTRAINT FK_fact_plant_receipt_settlement
    FOREIGN KEY (settle_period) REFERENCES mlk.dim_settlement (settle_period);
ALTER TABLE mlk.fact_plant_receipt WITH CHECK ADD CONSTRAINT FK_fact_plant_receipt_date
    FOREIGN KEY (pickup_date) REFERENCES mlk.dim_date (calendar_date);
ALTER TABLE mlk.fact_plant_receipt WITH CHECK ADD CONSTRAINT FK_fact_plant_receipt_plant
    FOREIGN KEY (plant_sk) REFERENCES mlk.dim_plant (plant_sk);
GO

ALTER TABLE mlk.fact_settlement WITH CHECK ADD CONSTRAINT FK_fact_settlement_settlement
    FOREIGN KEY (settle_period) REFERENCES mlk.dim_settlement (settle_period);
ALTER TABLE mlk.fact_settlement WITH CHECK ADD CONSTRAINT FK_fact_settlement_pickup_month
    FOREIGN KEY (pickup_month) REFERENCES mlk.dim_settlement (settle_period);
ALTER TABLE mlk.fact_settlement WITH CHECK ADD CONSTRAINT FK_fact_settlement_member
    FOREIGN KEY (member_sk) REFERENCES mlk.dim_member (member_sk);
ALTER TABLE mlk.fact_settlement WITH CHECK ADD CONSTRAINT FK_fact_settlement_payee
    FOREIGN KEY (payee_sk) REFERENCES mlk.dim_payee (payee_sk);
GO

/* ---------------------------------------------------------------------
   6. Indexes. Every fact index is on the partition scheme, or SWITCH fails.
      An index cannot be added to a month once its filegroup is read-only,
      so anything else you want on these tables has to go in now.
   --------------------------------------------------------------------- */
-- Finds superseded versions: only rows with version_no > 1 are read.
CREATE NONCLUSTERED INDEX IX_fact_pickup_version ON mlk.fact_pickup (version_no, load_no, stop_seq)
    WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period);
CREATE NONCLUSTERED INDEX IX_fact_pickup_member ON mlk.fact_pickup (member_sk, pickup_date)
    WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period);
CREATE NONCLUSTERED INDEX IX_fact_pickup_farm ON mlk.fact_pickup (farm_sk, pickup_date)
    WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period);
CREATE NONCLUSTERED INDEX IX_fact_pickup_sample ON mlk.fact_pickup (sample_id, lab_rev)
    WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period);
CREATE NONCLUSTERED INDEX IX_fact_lab_result_sample ON mlk.fact_lab_result (sample_id, lab_rev)
    WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period);
CREATE NONCLUSTERED INDEX IX_fact_plant_receipt_plant ON mlk.fact_plant_receipt (plant_sk, pickup_date)
    WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period);
CREATE NONCLUSTERED INDEX IX_fact_settlement_member ON mlk.fact_settlement (member_sk, pickup_month)
    WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period);
CREATE NONCLUSTERED INDEX IX_fact_settlement_payee ON mlk.fact_settlement (payee_sk, pickup_month)
    WITH (DATA_COMPRESSION = PAGE) ON ps_mlk_month (settle_period);
GO

CREATE NONCLUSTERED INDEX IX_brg_member_farm_farm ON mlk.brg_member_farm (farm_sk, from_date) ON [PRIMARY];
CREATE NONCLUSTERED INDEX IX_brg_payee_split_member ON mlk.brg_payee_split (member_sk, eff_date) ON [PRIMARY];
CREATE NONCLUSTERED INDEX IX_brg_payee_split_payee ON mlk.brg_payee_split (payee_sk) ON [PRIMARY];
GO

/* ---------------------------------------------------------------------
   7. Fixed reference rows. No source system sends these.
   --------------------------------------------------------------------- */
-- The three finals in PP-07 section 1. All start OPEN; the opening load posts them in order.
-- Add a month's row before its first milk loads. Cutoffs from November to mid-March are 22:00 UTC.
INSERT INTO mlk.dim_settlement
    (settle_period, run_no, cutoff_local, cutoff_utc, register_date, settle_status)
VALUES
    (202607, 'F-2026-07', '2026-08-14 17:00:00', '2026-08-14 21:00:00', '2026-08-17', 'OPEN'),
    (202608, 'F-2026-08', '2026-09-15 17:00:00', '2026-09-15 21:00:00', '2026-09-17', 'OPEN'),
    (202609, 'F-2026-09', '2026-10-15 17:00:00', '2026-10-15 21:00:00', '2026-10-19', 'OPEN');

INSERT INTO mlk.dim_district (district_sk, district_cd, district_name)
VALUES
    (1, 'D1', 'Franklin-Grand Isle'),
    (2, 'D2', 'Champlain Valley South'),
    (3, 'D3', 'Northeast Kingdom'),
    (4, 'D4', 'Northern New York'),
    (5, 'D5', 'Connecticut River');

INSERT INTO mlk.dim_hauler (hauler_sk, hauler_cd, hauler_name)
VALUES
    (4,  'H04', 'Lamoille Bulk Haulage'),
    (11, 'H11', 'Tri-Lakes Milk Transport'),
    (17, 'H17', 'Barnet Center Trucking'),
    (23, 'H23', 'North Country Tank Lines'),
    (31, 'H31', 'Cooperative fleet');

INSERT INTO mlk.dim_plant (plant_sk, plant_cd, plant_name)
VALUES
    (1, 'SWN', 'Swanton'),
    (2, 'VGN', 'Vergennes'),
    (3, 'MLN', 'Malone NY');
GO

INSERT INTO mlk.dim_date (calendar_date, month_no, month_start, month_end, quarter_no, year_no)
SELECT x.d,
       YEAR(x.d) * 100 + MONTH(x.d),
       DATEFROMPARTS(YEAR(x.d), MONTH(x.d), 1),
       EOMONTH(x.d),
       YEAR(x.d) * 10 + DATEPART(quarter, x.d),
       YEAR(x.d)
FROM GENERATE_SERIES(0, DATEDIFF(day, '2026-01-01', '2035-12-31')) AS s
CROSS APPLY (SELECT DATEADD(day, s.value, CAST('2026-01-01' AS date)) AS d) AS x;
GO

/* ---------------------------------------------------------------------
   8. Views. Power BI and everybody else reads these, not the tables.
   --------------------------------------------------------------------- */

-- ONE NUMBER PER PICKUP: the latest ticket with the latest lab result. Voids are left out.
-- Only changed lines have a version above 1, so the lookup of the last version reads few rows.
-- Milk whose own month has been dropped (PURGED) is left out, so no stray late change shows.
CREATE VIEW mlk.v_pickup_current AS
SELECT p.pickup_month, p.pickup_date, p.pickup_time, p.load_no, p.stop_seq, p.version_no,
       p.hauler_sk, h.hauler_cd, h.hauler_name,
       p.member_sk, m.member_no, m.member_name,
       p.farm_sk, f.permit_no, f.farm_name, f.field_rep_cd,
       p.tank_cd, p.sample_id, p.ticket_rev, p.lab_rev, p.temp_f,
       CAST(p.lbs AS bigint) AS lbs,
       p.bf_pct, p.prot_pct, p.os_pct, p.scc_000, p.mun,
       CAST(p.lbs * p.bf_pct   / 100.0 AS decimal(13,4)) AS bf_lbs,
       CAST(p.lbs * p.prot_pct / 100.0 AS decimal(13,4)) AS prot_lbs,
       CAST(p.lbs * p.os_pct   / 100.0 AS decimal(13,4)) AS os_lbs,
       p.settle_period AS last_change_booked_in
FROM mlk.fact_pickup p
JOIN mlk.dim_hauler h ON h.hauler_sk = p.hauler_sk
JOIN mlk.dim_member m ON m.member_sk = p.member_sk
JOIN mlk.dim_farm   f ON f.farm_sk   = p.farm_sk
JOIN mlk.dim_settlement dm ON dm.settle_period = p.pickup_month AND dm.settle_status <> 'PURGED'
LEFT JOIN (SELECT load_no, stop_seq, MAX(version_no) AS last_version
           FROM mlk.fact_pickup
           WHERE version_no > 1
           GROUP BY load_no, stop_seq) n ON n.load_no = p.load_no AND n.stop_seq = p.stop_seq
WHERE p.ticket_status = 'A'
  AND p.version_no = COALESCE(n.last_version, 1);
GO

-- Same for plant receipts: the latest version of each delivery.
CREATE VIEW mlk.v_plant_receipt_current AS
SELECT r.load_no, r.deliv_seq, r.pickup_date, r.plant_sk, pl.plant_cd, pl.plant_name,
       r.scale_ticket_no, r.received_at_local,
       CAST(r.gross_lbs AS bigint) AS gross_lbs,
       CAST(r.tare_lbs  AS bigint) AS tare_lbs,
       CAST(r.net_lbs   AS bigint) AS net_lbs,
       r.drug_test, r.receipt_status
FROM mlk.fact_plant_receipt r
JOIN mlk.dim_plant pl ON pl.plant_sk = r.plant_sk
LEFT JOIN (SELECT load_no, deliv_seq, MAX(version_no) AS last_version
           FROM mlk.fact_plant_receipt
           WHERE version_no > 1
           GROUP BY load_no, deliv_seq) n ON n.load_no = r.load_no AND n.deliv_seq = r.deliv_seq
WHERE r.version_no = COALESCE(n.last_version, 1);
GO

-- The share each split line really gets. Line 1 takes what the others leave.
CREATE VIEW mlk.v_split_share AS
SELECT s.split_set_no, s.line_no, s.member_sk, s.payee_sk, s.eff_date, s.keyed_at_utc,
       CAST(CASE WHEN s.line_no = 1
                 THEN 100 - SUM(CASE WHEN s.line_no = 1 THEN 0 ELSE s.keyed_pct END)
                            OVER (PARTITION BY s.split_set_no)
                 ELSE s.keyed_pct END AS decimal(5,2)) AS share_pct
FROM mlk.brg_payee_split s;
GO

-- Which split set covers which pickup dates, knowing everything keyed so far.
CREATE VIEW mlk.v_split_current AS
WITH one_set AS (
    SELECT split_set_no, member_sk, eff_date,
           ROW_NUMBER() OVER (PARTITION BY member_sk, eff_date
                              ORDER BY keyed_at_utc DESC, split_set_no DESC) AS rn
    FROM mlk.brg_payee_split
    WHERE line_no = 1
)
SELECT split_set_no, member_sk, eff_date AS from_date,
       LEAD(eff_date) OVER (PARTITION BY member_sk ORDER BY eff_date) AS before_date
FROM one_set
WHERE rn = 1;
GO

-- What each final owes: what the milk should be settled at, less what earlier finals paid (PP-07 section 3).
-- One row per final, month of milk, member and payee. For an OPEN final it is what is waiting.
-- Filter on settle_period. It is posted to fact_settlement when the final goes out.
CREATE VIEW mlk.v_final_due AS
WITH set_known AS (
    SELECT d.settle_period, s.split_set_no, s.member_sk, s.eff_date,
           ROW_NUMBER() OVER (PARTITION BY d.settle_period, s.member_sk, s.eff_date
                              ORDER BY s.keyed_at_utc DESC, s.split_set_no DESC) AS rn
    FROM mlk.dim_settlement d
    JOIN mlk.brg_payee_split s ON s.keyed_at_utc <= d.cutoff_utc AND s.line_no = 1
),
set_span AS (
    SELECT settle_period, split_set_no, member_sk, eff_date AS from_date,
           LEAD(eff_date) OVER (PARTITION BY settle_period, member_sk ORDER BY eff_date) AS before_date
    FROM set_known
    WHERE rn = 1
),
last_known AS (
    SELECT d.settle_period, n.load_no, n.stop_seq, MAX(n.version_no) AS last_version
    FROM mlk.dim_settlement d
    JOIN mlk.fact_pickup n ON n.settle_period <= d.settle_period AND n.version_no > 1
    GROUP BY d.settle_period, n.load_no, n.stop_seq
),
by_set AS (
    SELECT d.settle_period, p.pickup_month, p.member_sk, sp.split_set_no,
           SUM(CAST(p.lbs AS bigint)) AS lbs,
           CAST(SUM(CAST(p.lbs * p.bf_pct   / 100.0 AS decimal(13,4))) AS decimal(17,4)) AS bf_lbs,
           CAST(SUM(CAST(p.lbs * p.prot_pct / 100.0 AS decimal(13,4))) AS decimal(17,4)) AS prot_lbs,
           CAST(SUM(CAST(p.lbs * p.os_pct   / 100.0 AS decimal(13,4))) AS decimal(17,4)) AS os_lbs
    FROM mlk.dim_settlement d
    JOIN mlk.fact_pickup p ON p.settle_period <= d.settle_period
    JOIN mlk.dim_settlement dm ON dm.settle_period = p.pickup_month AND dm.settle_status <> 'PURGED'
    LEFT JOIN last_known lk ON lk.settle_period = d.settle_period
                           AND lk.load_no = p.load_no AND lk.stop_seq = p.stop_seq
    JOIN set_span sp ON sp.settle_period = d.settle_period AND sp.member_sk = p.member_sk
                    AND p.pickup_date >= sp.from_date
                    AND (sp.before_date IS NULL OR p.pickup_date < sp.before_date)
    WHERE p.ticket_status = 'A'
      AND p.version_no = COALESCE(lk.last_version, 1)
    GROUP BY d.settle_period, p.pickup_month, p.member_sk, sp.split_set_no
),
both_sides AS (
    SELECT b.settle_period, b.pickup_month, b.member_sk, ss.payee_sk,
           CAST(b.lbs      * ss.share_pct / 100.0 AS decimal(13,4)) AS lbs,
           CAST(b.bf_lbs   * ss.share_pct / 100.0 AS decimal(17,8)) AS bf_lbs,
           CAST(b.prot_lbs * ss.share_pct / 100.0 AS decimal(17,8)) AS prot_lbs,
           CAST(b.os_lbs   * ss.share_pct / 100.0 AS decimal(17,8)) AS os_lbs
    FROM by_set b
    JOIN mlk.v_split_share ss ON ss.split_set_no = b.split_set_no
    UNION ALL
    SELECT d.settle_period, fs.pickup_month, fs.member_sk, fs.payee_sk,
           -fs.lbs, -fs.bf_lbs, -fs.prot_lbs, -fs.os_lbs
    FROM mlk.dim_settlement d
    JOIN mlk.fact_settlement fs ON fs.settle_period < d.settle_period
    JOIN mlk.dim_settlement dm ON dm.settle_period = fs.pickup_month AND dm.settle_status <> 'PURGED'
),
net AS (
    SELECT settle_period, pickup_month, member_sk, payee_sk,
           CAST(SUM(lbs)      AS decimal(13,4)) AS lbs,
           CAST(SUM(bf_lbs)   AS decimal(17,8)) AS bf_lbs,
           CAST(SUM(prot_lbs) AS decimal(17,8)) AS prot_lbs,
           CAST(SUM(os_lbs)   AS decimal(17,8)) AS os_lbs
    FROM both_sides
    GROUP BY settle_period, pickup_month, member_sk, payee_sk
)
SELECT n.settle_period, n.pickup_month, n.member_sk, n.payee_sk,
       m.member_no, m.member_name, py.payee_id, py.payee_name,
       n.lbs, n.bf_lbs, n.prot_lbs, n.os_lbs
FROM net n
JOIN mlk.dim_member m ON m.member_sk = n.member_sk
JOIN mlk.dim_payee py ON py.payee_sk = n.payee_sk
WHERE ABS(n.lbs) > 0.00005 OR ABS(n.bf_lbs) > 0.0000001
   OR ABS(n.prot_lbs) > 0.0000001 OR ABS(n.os_lbs) > 0.0000001;
GO

-- What is waiting to go on the next final.
CREATE VIEW mlk.v_next_final AS
SELECT v.settle_period, v.pickup_month, v.member_sk, v.payee_sk,
       v.member_no, v.member_name, v.payee_id, v.payee_name,
       v.lbs, v.bf_lbs, v.prot_lbs, v.os_lbs
FROM mlk.v_final_due v
WHERE v.settle_period = (SELECT MIN(d.settle_period) FROM mlk.dim_settlement d WHERE d.settle_status = 'OPEN');
GO

-- The register by member: own month, PPAs, total. One row per final per membership.
CREATE VIEW mlk.v_register_member AS
SELECT settle_period, member_sk, member_no, member_name,
       SUM(CASE WHEN pickup_month = settle_period THEN lbs      ELSE 0 END) AS own_lbs,
       SUM(CASE WHEN pickup_month = settle_period THEN bf_lbs   ELSE 0 END) AS own_bf_lbs,
       SUM(CASE WHEN pickup_month = settle_period THEN prot_lbs ELSE 0 END) AS own_prot_lbs,
       SUM(CASE WHEN pickup_month = settle_period THEN os_lbs   ELSE 0 END) AS own_os_lbs,
       SUM(CASE WHEN pickup_month < settle_period THEN lbs      ELSE 0 END) AS ppa_lbs,
       SUM(CASE WHEN pickup_month < settle_period THEN bf_lbs   ELSE 0 END) AS ppa_bf_lbs,
       SUM(CASE WHEN pickup_month < settle_period THEN prot_lbs ELSE 0 END) AS ppa_prot_lbs,
       SUM(CASE WHEN pickup_month < settle_period THEN os_lbs   ELSE 0 END) AS ppa_os_lbs,
       SUM(lbs) AS total_lbs, SUM(bf_lbs) AS total_bf_lbs,
       SUM(prot_lbs) AS total_prot_lbs, SUM(os_lbs) AS total_os_lbs
FROM mlk.fact_settlement
GROUP BY settle_period, member_sk, member_no, member_name;
GO

-- The register by member and payee. One row per final, membership and payee.
CREATE VIEW mlk.v_register_payee AS
SELECT settle_period, member_sk, payee_sk, member_no, member_name, payee_id, payee_name,
       SUM(CASE WHEN pickup_month = settle_period THEN lbs ELSE 0 END) AS own_lbs,
       SUM(CASE WHEN pickup_month < settle_period THEN lbs ELSE 0 END) AS ppa_lbs,
       SUM(lbs) AS total_lbs, SUM(bf_lbs) AS total_bf_lbs,
       SUM(prot_lbs) AS total_prot_lbs, SUM(os_lbs) AS total_os_lbs
FROM mlk.fact_settlement
GROUP BY settle_period, member_sk, payee_sk, member_no, member_name, payee_id, payee_name;
GO

-- Payee pounds by month of pickup as they stand now.
CREATE VIEW mlk.v_payee_pounds_now AS
SELECT p.pickup_month, p.member_sk, p.member_no, p.member_name, py.payee_sk, py.payee_id, py.payee_name,
       SUM(CAST(p.lbs      * ss.share_pct / 100.0 AS decimal(13,4))) AS lbs,
       SUM(CAST(p.bf_lbs   * ss.share_pct / 100.0 AS decimal(17,8))) AS bf_lbs,
       SUM(CAST(p.prot_lbs * ss.share_pct / 100.0 AS decimal(17,8))) AS prot_lbs,
       SUM(CAST(p.os_lbs   * ss.share_pct / 100.0 AS decimal(17,8))) AS os_lbs
FROM mlk.v_pickup_current p
JOIN mlk.v_split_current sc ON sc.member_sk = p.member_sk AND p.pickup_date >= sc.from_date
                           AND (sc.before_date IS NULL OR p.pickup_date < sc.before_date)
JOIN mlk.v_split_share ss ON ss.split_set_no = sc.split_set_no
JOIN mlk.dim_payee py ON py.payee_sk = ss.payee_sk
GROUP BY p.pickup_month, p.member_sk, p.member_no, p.member_name, py.payee_sk, py.payee_id, py.payee_name;
GO

-- Pounds three ways by district: on the day of pickup, now, and on the map used before 9/1/2026.
-- One row per pickup month and combination of the three. Add up by whichever column you want.
CREATE VIEW mlk.v_district_pounds AS
SELECT p.pickup_month,
       dp.district_cd AS at_pickup_cd, dp.district_name AS at_pickup_name,
       dn.district_cd AS now_cd,       dn.district_name AS now_name,
       dx.district_cd AS old_map_cd,   dx.district_name AS old_map_name,
       SUM(p.lbs) AS lbs
FROM mlk.v_pickup_current p
JOIN mlk.dim_farm f ON f.farm_sk = p.farm_sk
JOIN mlk.dim_farm_history fh ON fh.farm_sk = p.farm_sk
                            AND p.pickup_date >= fh.valid_from AND p.pickup_date <= fh.valid_thru
JOIN mlk.dim_district dp ON dp.district_sk = fh.district_sk
JOIN mlk.dim_district dn ON dn.district_sk = f.district_sk
JOIN mlk.dim_district dx ON dx.district_sk = f.old_district_sk
GROUP BY p.pickup_month, dp.district_cd, dp.district_name,
         dn.district_cd, dn.district_name, dx.district_cd, dx.district_name;
GO

-- Pound-weighted pool tests by pickup month, as first settled and as they stand now.
CREATE VIEW mlk.v_pool_tests AS
WITH t AS (
    SELECT pickup_month, 'first settled' AS basis,
           SUM(lbs) AS lbs, SUM(bf_lbs) AS bf_lbs, SUM(prot_lbs) AS prot_lbs, SUM(os_lbs) AS os_lbs
    FROM mlk.fact_settlement
    WHERE pickup_month = settle_period
    GROUP BY pickup_month
    UNION ALL
    SELECT pickup_month, 'now',
           SUM(lbs), SUM(bf_lbs), SUM(prot_lbs), SUM(os_lbs)
    FROM mlk.v_pickup_current
    GROUP BY pickup_month
)
SELECT pickup_month, basis, CAST(lbs AS decimal(15,4)) AS lbs,
       CAST(100.0 * CAST(bf_lbs   AS float) / CAST(lbs AS float) AS decimal(6,3)) AS bf_pct,
       CAST(100.0 * CAST(prot_lbs AS float) / CAST(lbs AS float) AS decimal(6,3)) AS prot_pct,
       CAST(100.0 * CAST(os_lbs   AS float) / CAST(lbs AS float) AS decimal(6,3)) AS os_pct
FROM t;
GO

-- Over/short by delivery (PP-07 section 6). Latest ticket weights. A load with a rejected delivery
-- is left out on both sides. Farm pounds are shared between two plants by scale pounds.
CREATE VIEW mlk.v_over_short_delivery AS
WITH ld AS (
    SELECT load_no, MIN(pickup_month) AS pickup_month, MIN(hauler_sk) AS hauler_sk, SUM(lbs) AS farm_lbs
    FROM mlk.v_pickup_current
    GROUP BY load_no
),
rc AS (
    SELECT load_no, deliv_seq, plant_sk, plant_cd, plant_name, net_lbs,
           SUM(net_lbs) OVER (PARTITION BY load_no) AS load_scale_lbs,
           MAX(receipt_status) OVER (PARTITION BY load_no) AS worst_status
    FROM mlk.v_plant_receipt_current
)
SELECT ld.pickup_month, ld.load_no, rc.deliv_seq, h.hauler_cd, h.hauler_name, rc.plant_sk, rc.plant_cd, rc.plant_name,
       CAST(CAST(ld.farm_lbs AS float) * rc.net_lbs / rc.load_scale_lbs AS decimal(13,4)) AS farm_lbs,
       rc.net_lbs AS scale_lbs,
       CAST(rc.net_lbs - CAST(ld.farm_lbs AS float) * rc.net_lbs / rc.load_scale_lbs AS decimal(13,4)) AS over_short_lbs
FROM ld
JOIN rc ON rc.load_no = ld.load_no
JOIN mlk.dim_hauler h ON h.hauler_sk = ld.hauler_sk
WHERE rc.worst_status = 'A';
GO

CREATE VIEW mlk.v_over_short_hauler AS
SELECT pickup_month, hauler_cd, hauler_name, COUNT(DISTINCT load_no) AS loads,
       SUM(farm_lbs) AS farm_lbs, SUM(scale_lbs) AS scale_lbs, SUM(over_short_lbs) AS over_short_lbs,

… (the rest is in the original file)
```

## milk\_pilot.sqlite

[Open the file](output/milk_pilot.sqlite) · SQLite database, 1.9 MB

**Table: dim\_date** (3,652 rows)

| calendar\_date | month\_no | month\_start | month\_end | quarter\_no | year\_no |
|---|---|---|---|---|---|
| 2026-01-01 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-02 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-03 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-04 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-05 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-06 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-07 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-08 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-09 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-10 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-11 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-12 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-13 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-14 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |
| 2026-01-15 | 202601 | 2026-01-01 | 2026-01-31 | 20261 | 2026 |

… (3,637 more rows in the original file)

**Table: dim\_settlement** (3 rows)

| settle\_period | run\_no | cutoff\_local | cutoff\_utc | register\_date | settle\_status |
|---|---|---|---|---|---|
| 202607 | F-2026-07 | 2026-08-14 17:00:00 | 2026-08-14 21:00:00 | 2026-08-17 | ISSUED |
| 202608 | F-2026-08 | 2026-09-15 17:00:00 | 2026-09-15 21:00:00 | 2026-09-17 | ISSUED |
| 202609 | F-2026-09 | 2026-10-15 17:00:00 | 2026-10-15 21:00:00 | 2026-10-19 | OPEN |

**Table: dim\_district** (5 rows)

| district\_sk | district\_cd | district\_name |
|---|---|---|
| 1 | D1 | Franklin-Grand Isle |
| 2 | D2 | Champlain Valley South |
| 3 | D3 | Northeast Kingdom |
| 4 | D4 | Northern New York |
| 5 | D5 | Connecticut River |

**Table: dim\_hauler** (5 rows)

| hauler\_sk | hauler\_cd | hauler\_name |
|---|---|---|
| 4 | H04 | Lamoille Bulk Haulage |
| 11 | H11 | Tri-Lakes Milk Transport |
| 17 | H17 | Barnet Center Trucking |
| 23 | H23 | North Country Tank Lines |
| 31 | H31 | Cooperative fleet |

**Table: dim\_plant** (3 rows)

| plant\_sk | plant\_cd | plant\_name |
|---|---|---|
| 1 | SWN | Swanton |
| 2 | VGN | Vergennes |
| 3 | MLN | Malone NY |

**Table: dim\_farm** (65 rows)

| farm\_sk | permit\_no | farm\_name | town | county | state\_cd | district\_sk | old\_district\_sk | field\_rep\_cd |
|---|---|---|---|---|---|---|---|---|
| 1 | NY-11379 | Salmon River Holsteins LLC | Mooers | Clinton | NY | 4 | 4 | FR-11 |
| 2 | NY-11420 | Bangor Flats Holsteins LLC | Altona | Clinton | NY | 4 | 4 | FR-11 |
| 3 | NY-11436 | Moira Station Farm Partnership | Altona | Clinton | NY | 1 | 1 | FR-02 |
| 4 | NY-11454 | Brushton Dairy LLC | Mooers | Clinton | NY | 4 | 4 | FR-11 |
| 5 | NY-11483 | Deer River Dairy Farm Inc. | Altona | Clinton | NY | 4 | 4 | FR-11 |
| 6 | NY-11513 | Mooers Forks Farm Partnership | Chazy | Clinton | NY | 4 | 4 | FR-11 |
| 7 | NY-11533 | Altona Flat Rock Farm | Chazy | Clinton | NY | 4 | 4 | FR-11 |
| 8 | NY-11556 | Beekmantown Dairy Farm Inc. | Chazy | Clinton | NY | 4 | 4 | FR-11 |
| 9 | NY-11575 | Isle La Motte Dairy LLC | Mooers | Clinton | NY | 4 | 4 | FR-11 |
| 10 | NY-11600 | North Hero Farm Partnership | Bangor | Franklin | NY | 4 | 4 | FR-11 |
| 11 | NY-11636 | Alburgh Springs Dairy Farm Inc. | Bangor | Franklin | NY | 4 | 4 | FR-11 |
| 12 | NY-11673 | Highgate Cedar Farm Partnership | Bangor | Franklin | NY | 4 | 4 | FR-11 |
| 13 | NY-11705 | Swanton Bend Family Farm | Burke | Franklin | NY | 4 | 4 | FR-11 |
| 14 | NY-11721 | Berkshire Line Dairy Farm Inc. | Moira | Franklin | NY | 4 | 4 | FR-11 |
| 15 | NY-11840 | Chateaugay Plains Dairy LLC | Chazy | Clinton | NY | 4 | 4 | FR-11 |

… (50 more rows in the original file)

**Table: dim\_farm\_history** (79 rows)

| farm\_history\_sk | farm\_sk | valid\_from | valid\_thru | farm\_name | town | county | state\_cd | district\_sk | field\_rep\_cd |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1900-01-01 | 9999-12-31 | Salmon River Holsteins LLC | Mooers | Clinton | NY | 4 | FR-11 |
| 2 | 2 | 1900-01-01 | 9999-12-31 | Bangor Flats Holsteins LLC | Altona | Clinton | NY | 4 | FR-11 |
| 3 | 3 | 1900-01-01 | 2026-07-31 | Moira Station Farm Partnership | Altona | Clinton | NY | 4 | FR-11 |
| 4 | 3 | 2026-08-01 | 9999-12-31 | Moira Station Farm Partnership | Altona | Clinton | NY | 1 | FR-02 |
| 5 | 4 | 1900-01-01 | 9999-12-31 | Brushton Dairy LLC | Mooers | Clinton | NY | 4 | FR-11 |
| 6 | 5 | 1900-01-01 | 9999-12-31 | Deer River Dairy Farm Inc. | Altona | Clinton | NY | 4 | FR-11 |
| 7 | 6 | 1900-01-01 | 9999-12-31 | Mooers Forks Farm Partnership | Chazy | Clinton | NY | 4 | FR-11 |
| 8 | 7 | 1900-01-01 | 9999-12-31 | Altona Flat Rock Farm | Chazy | Clinton | NY | 4 | FR-11 |
| 9 | 8 | 1900-01-01 | 9999-12-31 | Beekmantown Dairy Farm Inc. | Chazy | Clinton | NY | 4 | FR-11 |
| 10 | 9 | 1900-01-01 | 9999-12-31 | Isle La Motte Dairy LLC | Mooers | Clinton | NY | 4 | FR-11 |
| 11 | 10 | 1900-01-01 | 9999-12-31 | North Hero Farm Partnership | Bangor | Franklin | NY | 4 | FR-11 |
| 12 | 11 | 1900-01-01 | 9999-12-31 | Alburgh Springs Dairy Farm Inc. | Bangor | Franklin | NY | 4 | FR-11 |
| 13 | 12 | 1900-01-01 | 9999-12-31 | Highgate Cedar Farm Partnership | Bangor | Franklin | NY | 4 | FR-11 |
| 14 | 13 | 1900-01-01 | 9999-12-31 | Swanton Bend Family Farm | Burke | Franklin | NY | 4 | FR-11 |
| 15 | 14 | 1900-01-01 | 9999-12-31 | Berkshire Line Dairy Farm Inc. | Moira | Franklin | NY | 4 | FR-11 |

… (64 more rows in the original file)

**Table: dim\_member** (65 rows)

| member\_sk | member\_no | member\_name | member\_since | member\_thru |
|---|---|---|---|---|
| 1 | 2143 | Joes Pond Jerseys | 1982-07-01 |   |
| 2 | 2200 | Altona Flat Rock Farm | 1978-05-01 |   |
| 3 | 2214 | Crown Point Road Farms LLC | 1986-01-01 |   |
| 4 | 2217 | Pigeon Hill Farm | 1998-05-01 | 2026-07-31 |
| 5 | 2217 | Milton Crossing Farm | 2026-09-01 |   |
| 6 | 2256 | Danville Green Farm | 2002-05-01 |   |
| 7 | 2304 | Dead Creek Farms LLC | 1991-03-01 |   |
| 8 | 2319 | Chazy Landing Jerseys | 1994-04-01 |   |
| 9 | 2370 | Burke Center Dairy Farm Inc. | 1976-03-01 |   |
| 10 | 2391 | Beekmantown Dairy Farm Inc. | 1992-04-01 |   |
| 11 | 2419 | Mooers Forks Farm Partnership | 2000-07-01 |   |
| 12 | 2475 | Swanton Bend Family Farm | 1985-10-01 |   |
| 13 | 2502 | Stannard View Family Farm | 2021-01-01 |   |
| 14 | 2517 | Bangor Flats Holsteins LLC | 2005-01-01 |   |
| 15 | 2559 | Peacham Corner Jerseys | 2010-10-01 |   |

… (50 more rows in the original file)

**Table: dim\_payee** (72 rows)

| payee\_sk | payee\_id | payee\_name | payee\_type | remit\_town |
|---|---|---|---|---|
| 1 | P50114 | Champlain Agricultural Credit, ACA | LENDER | St. Johnsbury VT |
| 2 | P50119 | Missisquoi Savings Bank | LENDER | Plattsburgh NY |
| 3 | P50127 | Adirondack Farm Finance Corp. | LENDER | St. Johnsbury VT |
| 4 | P50137 | Pigeon Hill Land Holdings LLC | LANDLORD | Plattsburgh NY |
| 5 | P50144 | Orleans County Farmland Trust | LANDLORD | Swanton VT |
| 6 | P50150 | Northern Tier Dairy Equipment Leasing | EQUIP LEASE | Swanton VT |
| 7 | P50158 | Corliss Brook Farm Partnership | MEMBER | Swanton VT |
| 8 | P50165 | Maple Run Dairy Farm Inc. | MEMBER | Malone NY |
| 9 | P50169 | Pigeon Hill Farm | MEMBER | Barton VT |
| 10 | P50175 | Stannard View Family Farm | MEMBER | St. Johnsbury VT |
| 11 | P50182 | Fairfax Falls Jerseys | MEMBER | Plattsburgh NY |
| 12 | P50193 | Hungerford Farm | MEMBER | St. Johnsbury VT |
| 13 | P50201 | Black Creek Holsteins LLC | MEMBER | Plattsburgh NY |
| 14 | P50204 | Cold Hollow Dairy LLC | MEMBER | Malone NY |
| 15 | P50215 | Tyler Branch Dairy Farm Inc. | MEMBER | St. Johnsbury VT |

… (57 more rows in the original file)

**Table: brg\_member\_farm** (66 rows)

| member\_sk | farm\_sk | from\_date | thru\_date |
|---|---|---|---|
| 1 | 44 | 1982-07-01 |   |
| 2 | 7 | 1978-05-01 |   |
| 3 | 35 | 1986-01-01 |   |
| 4 | 18 | 1998-05-01 | 2026-07-31 |
| 5 | 64 | 2026-09-01 |   |
| 6 | 43 | 2002-05-01 |   |
| 7 | 27 | 1991-03-01 |   |
| 8 | 53 | 1994-04-01 |   |
| 9 | 58 | 1976-03-01 |   |
| 10 | 8 | 1992-04-01 |   |
| 11 | 6 | 2000-07-01 |   |
| 12 | 13 | 1985-10-01 |   |
| 13 | 19 | 2021-01-01 |   |
| 14 | 2 | 2005-01-01 |   |
| 15 | 45 | 2010-10-01 |   |

… (51 more rows in the original file)

**Table: brg\_payee\_split** (113 rows)

| split\_set\_no | line\_no | member\_sk | payee\_sk | eff\_date | keyed\_pct | keyed\_at\_utc |
|---|---|---|---|---|---|---|
| 8886 | 1 | 1 | 35 | 2024-11-01 | 100 | 2024-11-03 15:51:00 |
| 8945 | 1 | 2 | 56 | 2022-04-01 | 100 | 2022-04-01 14:38:00 |
| 8854 | 1 | 3 | 25 | 2021-01-01 | 100 | 2021-01-01 14:45:00 |
| 8808 | 1 | 4 | 9 | 2019-04-01 | 70 | 2019-04-01 13:41:00 |
| 8808 | 2 | 4 | 2 | 2019-04-01 | 30 | 2019-04-01 13:41:00 |
| 8984 | 1 | 5 | 68 | 2026-09-01 | 85 | 2026-08-26 14:00:00 |
| 8984 | 2 | 5 | 1 | 2026-09-01 | 15 | 2026-08-26 14:00:00 |
| 8882 | 1 | 6 | 34 | 2019-04-01 | 72.5 | 2019-04-05 13:30:00 |
| 8882 | 2 | 6 | 2 | 2019-04-01 | 20 | 2019-04-05 13:30:00 |
| 8882 | 3 | 6 | 5 | 2019-04-01 | 7.5 | 2019-04-05 13:30:00 |
| 8832 | 1 | 7 | 18 | 2023-04-01 | 100 | 2023-04-03 18:01:00 |
| 8915 | 1 | 8 | 44 | 2020-11-01 | 72.5 | 2020-11-02 17:16:00 |
| 8915 | 2 | 8 | 1 | 2020-11-01 | 20 | 2020-11-02 17:16:00 |
| 8915 | 3 | 8 | 4 | 2020-11-01 | 7.5 | 2020-11-02 17:16:00 |
| 8931 | 1 | 9 | 48 | 2020-04-01 | 100 | 2020-04-01 15:03:00 |

… (98 more rows in the original file)

**Table: fact\_pickup** (3,116 rows)

| settle\_period | load\_no | stop\_seq | version\_no | version\_at\_utc | pickup\_date | pickup\_time | pickup\_month | hauler\_sk | member\_sk | farm\_sk | tank\_cd | ticket\_rev | ticket\_status | lbs | temp\_f |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 202607 | 418201 | 1 | 1 | 2026-07-02 21:05:00 | 2026-07-01 | 06:24:00 | 202607 | 31 | 45 | 16 | BT2 | 0 | A | 11073 | 36.7 |
| 202607 | 418201 | 2 | 1 | 2026-07-02 16:58:00 | 2026-07-01 | 06:56:00 | 202607 | 31 | 31 | 17 | BT1 | 0 | A | 13300 | 36.9 |
| 202607 | 418201 | 3 | 1 | 2026-07-03 15:39:00 | 2026-07-01 | 07:46:00 | 202607 | 31 | 4 | 18 | BT1 | 0 | A | 8226 | 36.6 |
| 202607 | 418201 | 4 | 1 | 2026-07-03 17:24:00 | 2026-07-01 | 08:47:00 | 202607 | 31 | 13 | 19 | BT1 | 0 | A | 5932 | 36.8 |
| 202607 | 418201 | 5 | 1 | 2026-07-02 15:38:00 | 2026-07-01 | 09:41:00 | 202607 | 31 | 39 | 20 | BT2 | 0 | A | 9278 | 36.2 |
| 202607 | 418202 | 1 | 1 | 2026-07-03 20:31:00 | 2026-07-01 | 06:12:00 | 202607 | 4 | 33 | 26 | BT1 | 0 | A | 16368 | 36.4 |
| 202607 | 418202 | 2 | 1 | 2026-07-02 16:09:00 | 2026-07-01 | 07:11:00 | 202607 | 4 | 7 | 27 | BT1 | 0 | A | 5938 | 36.4 |
| 202607 | 418202 | 3 | 1 | 2026-07-02 17:36:00 | 2026-07-01 | 08:09:00 | 202607 | 4 | 28 | 28 | BT1 | 0 | A | 8109 | 37.3 |
| 202607 | 418202 | 4 | 1 | 2026-07-03 15:25:00 | 2026-07-01 | 08:54:00 | 202607 | 4 | 47 | 29 | BT1 | 0 | A | 8270 | 37.8 |
| 202607 | 418203 | 1 | 1 | 2026-07-02 18:04:00 | 2026-07-01 | 05:56:00 | 202607 | 11 | 3 | 35 | BT1 | 0 | A | 8140 | 35.9 |
| 202607 | 418203 | 2 | 1 | 2026-07-03 17:31:00 | 2026-07-01 | 06:37:00 | 202607 | 11 | 60 | 36 | BT1 | 0 | A | 9960 | 36.4 |
| 202607 | 418203 | 3 | 1 | 2026-07-02 17:11:00 | 2026-07-01 | 07:09:00 | 202607 | 11 | 54 | 37 | BT1 | 0 | A | 8277 | 36.3 |
| 202607 | 418203 | 4 | 1 | 2026-07-02 21:25:00 | 2026-07-01 | 08:04:00 | 202607 | 11 | 63 | 38 | BT1 | 0 | A | 7123 | 35.4 |
| 202607 | 418203 | 5 | 1 | 2026-07-02 17:11:00 | 2026-07-01 | 09:01:00 | 202607 | 11 | 17 | 39 | BT2 | 0 | A | 11023 | 35.4 |
| 202607 | 418204 | 1 | 1 | 2026-07-02 21:10:00 | 2026-07-01 | 05:03:00 | 202607 | 17 | 15 | 45 | BT2 | 0 | A | 12365 | 36.3 |

… (3,101 more rows and more columns in the original file)

**Table: fact\_lab\_result** (2,957 rows)

| settle\_period | sample\_id | lab\_rev | pickup\_date | bf\_pct | prot\_pct | os\_pct | scc\_000 | mun | result\_at\_utc |
|---|---|---|---|---|---|---|---|---|---|
| 202607 | 7730401 | 0 | 2026-07-01 | 3.88 | 3.29 | 5.79 | 318 | 9.7 | 2026-07-02 21:05:00 |
| 202607 | 7730402 | 0 | 2026-07-01 | 3.95 | 3.11 | 5.75 | 251 | 11.5 | 2026-07-02 16:58:00 |
| 202607 | 7730404 | 0 | 2026-07-01 | 3.78 | 3.14 | 5.73 | 316 | 14.6 | 2026-07-03 15:39:00 |
| 202607 | 7730408 | 0 | 2026-07-01 | 3.87 | 3.11 | 5.73 | 195 | 10.7 | 2026-07-03 17:24:00 |
| 202607 | 7730410 | 0 | 2026-07-01 | 4.84 | 3.5 | 5.73 | 149 | 11.3 | 2026-07-02 15:38:00 |
| 202607 | 7730414 | 0 | 2026-07-01 | 4.71 | 3.62 | 5.82 | 249 | 12.1 | 2026-07-03 20:31:00 |
| 202607 | 7730417 | 0 | 2026-07-01 | 3.98 | 3.52 | 5.76 | 191 | 11.7 | 2026-07-02 16:09:00 |
| 202607 | 7730421 | 0 | 2026-07-01 | 3.62 | 3.5 | 5.82 | 119 | 12.1 | 2026-07-02 17:36:00 |
| 202607 | 7730425 | 0 | 2026-07-01 | 4.94 | 3.54 | 5.72 | 243 | 12.5 | 2026-07-03 15:25:00 |
| 202607 | 7730428 | 0 | 2026-07-01 | 4.1 | 3.18 | 5.73 | 343 | 11.6 | 2026-07-02 18:04:00 |
| 202607 | 7730430 | 0 | 2026-07-01 | 4.2 | 3.12 | 5.7 | 301 | 12 | 2026-07-03 17:31:00 |
| 202607 | 7730431 | 0 | 2026-07-01 | 3.99 | 3.24 | 5.76 | 269 | 11.4 | 2026-07-02 17:11:00 |
| 202607 | 7730434 | 0 | 2026-07-01 | 3.82 | 3.12 | 5.76 | 108 | 13.2 | 2026-07-02 21:25:00 |
| 202607 | 7730435 | 0 | 2026-07-01 | 4.14 | 3.26 | 5.83 | 507 | 8.1 | 2026-07-02 17:11:00 |
| 202607 | 7730439 | 0 | 2026-07-01 | 5.03 | 3.7 | 5.78 | 148 | 10.9 | 2026-07-02 21:10:00 |

… (2,942 more rows in the original file)

**Table: fact\_plant\_receipt** (835 rows)

| settle\_period | load\_no | deliv\_seq | version\_no | pickup\_date | plant\_sk | scale\_ticket\_no | received\_at\_local | gross\_lbs | tare\_lbs | net\_lbs | drug\_test | receipt\_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 202607 | 418201 | 1 | 1 | 2026-07-01 | 1 | SWN-61241 | 2026-07-01 12:03:00 | 78080 | 30400 | 47680 | NEG | A |
| 202607 | 418202 | 1 | 1 | 2026-07-01 | 1 | SWN-61246 | 2026-07-01 11:19:00 | 47720 | 27880 | 19840 | NEG | A |
| 202607 | 418202 | 2 | 1 | 2026-07-01 | 2 | VGN-28813 | 2026-07-01 12:54:00 | 46160 | 27360 | 18800 | NEG | A |
| 202607 | 418203 | 1 | 1 | 2026-07-01 | 2 | VGN-28815 | 2026-07-01 11:09:00 | 71340 | 26900 | 44440 | NEG | A |
| 202607 | 418204 | 1 | 1 | 2026-07-01 | 1 | SWN-61248 | 2026-07-01 08:20:00 | 68400 | 27060 | 41340 | NEG | A |
| 202607 | 418205 | 1 | 1 | 2026-07-01 | 1 | SWN-61253 | 2026-07-01 10:48:00 | 72560 | 30880 | 41680 | NEG | A |
| 202607 | 418207 | 1 | 1 | 2026-07-01 | 3 | MLN-40378 | 2026-07-01 09:06:00 | 73760 | 29000 | 44760 | NEG | A |
| 202607 | 418211 | 1 | 1 | 2026-07-01 | 1 | SWN-61259 | 2026-07-01 16:52:00 | 68760 | 31220 | 37540 | NEG | A |
| 202607 | 418215 | 1 | 1 | 2026-07-01 | 1 | SWN-61263 | 2026-07-01 15:40:00 | 76220 | 27060 | 49160 | NEG | A |
| 202607 | 418220 | 1 | 1 | 2026-07-01 | 3 | MLN-40381 | 2026-07-01 15:41:00 | 76780 | 28680 | 48100 | NEG | A |
| 202607 | 418227 | 1 | 1 | 2026-07-02 | 1 | SWN-61265 | 2026-07-02 17:25:00 | 77020 | 29080 | 47940 | NEG | A |
| 202607 | 418232 | 1 | 1 | 2026-07-02 | 2 | VGN-28816 | 2026-07-02 12:03:00 | 74540 | 28780 | 45760 | NEG | A |
| 202607 | 418233 | 1 | 1 | 2026-07-02 | 1 | SWN-61271 | 2026-07-02 11:46:00 | 72240 | 30580 | 41660 | NEG | A |
| 202607 | 418236 | 1 | 1 | 2026-07-02 | 1 | SWN-61277 | 2026-07-02 11:48:00 | 78240 | 28340 | 49900 | NEG | A |
| 202607 | 418237 | 1 | 1 | 2026-07-02 | 2 | VGN-28822 | 2026-07-02 10:47:00 | 70620 | 30120 | 40500 | NEG | A |

… (820 more rows in the original file)

**Table: fact\_settlement** (219 rows)

| settle\_period | pickup\_month | member\_sk | payee\_sk | member\_no | member\_name | payee\_id | payee\_name | lbs | bf\_lbs | prot\_lbs | os\_lbs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 202607 | 202607 | 1 | 35 | 2143 | Joes Pond Jerseys | P50350 | Joes Pond Jerseys | 82378 | 4034.41 | 2899.58 | 4748.67 |
| 202607 | 202607 | 2 | 56 | 2200 | Altona Flat Rock Farm | P50500 | Altona Flat Rock Farm | 263209 | 9589 | 9010.3 | 15112 |
| 202607 | 202607 | 3 | 25 | 2214 | Crown Point Road Farms LLC | P50282 | Crown Point Road Farms LLC | 129033 | 5075.49 | 4124.58 | 7407.2 |
| 202607 | 202607 | 4 | 2 | 2217 | Pigeon Hill Farm | P50119 | Missisquoi Savings Bank | 33933.6 | 1299.27 | 1062.66 | 1953.14 |
| 202607 | 202607 | 4 | 9 | 2217 | Pigeon Hill Farm | P50169 | Pigeon Hill Farm | 79178.4 | 3031.63 | 2479.53 | 4557.34 |
| 202607 | 202607 | 6 | 2 | 2256 | Danville Green Farm | P50119 | Missisquoi Savings Bank | 22990.2 | 1003.27 | 712.747 | 1324.5 |
| 202607 | 202607 | 6 | 5 | 2256 | Danville Green Farm | P50144 | Orleans County Farmland Trust | 8621.33 | 376.225 | 267.28 | 496.687 |
| 202607 | 202607 | 6 | 34 | 2256 | Danville Green Farm | P50348 | Danville Green Farm | 83339.5 | 3636.84 | 2583.71 | 4801.31 |
| 202607 | 202607 | 7 | 18 | 2304 | Dead Creek Farms LLC | P50232 | Dead Creek Farms LLC | 95600 | 3821.89 | 3284.26 | 5487.17 |
| 202607 | 202607 | 8 | 1 | 2319 | Chazy Landing Jerseys | P50114 | Champlain Agricultural Credit, ACA | 39665 | 1866.72 | 1343.65 | 2269.13 |
| 202607 | 202607 | 8 | 4 | 2319 | Chazy Landing Jerseys | P50137 | Pigeon Hill Land Holdings LLC | 14874.4 | 700.02 | 503.87 | 850.922 |
| 202607 | 202607 | 8 | 44 | 2319 | Chazy Landing Jerseys | P50416 | Chazy Landing Jerseys | 143786 | 6766.86 | 4870.75 | 8225.58 |
| 202607 | 202607 | 9 | 48 | 2370 | Burke Center Dairy Farm Inc. | P50443 | Burke Center Dairy Farm Inc. | 220885 | 9624.91 | 6915.65 | 12724.5 |
| 202607 | 202607 | 10 | 2 | 2391 | Beekmantown Dairy Farm Inc. | P50119 | Missisquoi Savings Bank | 15953.4 | 653.407 | 516.99 | 915.024 |
| 202607 | 202607 | 10 | 57 | 2391 | Beekmantown Dairy Farm Inc. | P50504 | Beekmantown Dairy Farm Inc. | 183464 | 7514.18 | 5945.38 | 10522.8 |

… (204 more rows in the original file)

**Table: pilot\_ln** (9,999 rows)

| int\_value | ln\_value |
|---|---|
| 1 | 0 |
| 2 | 0.6931 |
| 3 | 1.0986 |
| 4 | 1.3863 |
| 5 | 1.6094 |
| 6 | 1.7918 |
| 7 | 1.9459 |
| 8 | 2.0794 |
| 9 | 2.1972 |
| 10 | 2.3026 |
| 11 | 2.3979 |
| 12 | 2.4849 |
| 13 | 2.5649 |
| 14 | 2.6391 |
| 15 | 2.7081 |

… (9,984 more rows in the original file)

**Table: pilot\_info** (8 rows)

| item | detail |
|---|---|
| What this is | Pilot of the milk tables. Northern pool, pickups 7/1/2026 to 9/30/2026, with changes up to the extract of Oct 9, 2026, 6:00 am. "Now" means as of that extract. |
| Finals | July and August 2026 are posted in fact\_settlement. September is open: v\_next\_final shows what is waiting for it. |
| Same as production | Table, column, key, index and reporting view names match milk\_ddl.sql. In production they sit in schema mlk. |
| Left out of the pilot | Schema, partitions, filegroups, compression and read-only closed months. SQLite has none of these, so nothing here stops a closed month being edited. |
| Pilot only | Tables pilot\_info and pilot\_ln, and views v\_q1 to v\_q7. |
| Foreign keys | Declared. SQLite checks them only if the connection runs PRAGMA foreign\_keys = ON. |
| Not in here | Payee tax IDs, bank routing numbers and account numbers. Adjustments on June or earlier milk (register PSR-211). |
| Times | Columns ending \_utc are UTC. received\_at\_local is Burlington time. |

## standing\_answers.xlsx

[Open the file](output/standing_answers.xlsx) · Excel workbook, 34 KB

**Sheet: Q1**

| District each farm was in on the day of pickup |   |   |   |   |
|---|---|---|---|---|
| District | July | August | September | Quarter |
| D1 Franklin-Grand Isle | 2452586 | 2409607 | 2278970 | 7141163 |
| D2 Champlain Valley South | 3012587 | 3132167 | 3047192 | 9191946 |
| D3 Northeast Kingdom | 2651740 | 2646096 | 1071712 | 6369548 |
| D4 Northern New York | 3389987 | 3402897 | 3196807 | 9989691 |
| D5 Connecticut River | 0 | 0 | 1248132 | 1248132 |
| All districts | 11506900 | 11590767 | 10842813 | 33940480 |
| District each farm is in now |   |   |   |   |
| District | July | August | September | Quarter |
| D1 Franklin-Grand Isle | 2397827 | 2336617 | 2278970 | 7013414 |
| D2 Champlain Valley South | 3169986 | 3205157 | 3047192 | 9422335 |
| D3 Northeast Kingdom | 1259340 | 1265184 | 1071712 | 3596236 |
| D4 Northern New York | 3287347 | 3402897 | 3196807 | 9887051 |
| D5 Connecticut River | 1392400 | 1380912 | 1248132 | 4021444 |
| All districts | 11506900 | 11590767 | 10842813 | 33940480 |

**Sheet: Q2**

| Month | Basis | Pounds | BF % | Protein % | OS % |
|---|---|---|---|---|---|
| July | first settled | 11504021 | 4.083 | 3.248 | 5.761 |
| July | now | 11506900 | 4.082 | 3.248 | 5.761 |
| August | first settled | 11605737 | 4.072 | 3.246 | 5.758 |
| August | now | 11590767 | 4.072 | 3.246 | 5.759 |
| September | now | 10842813 | 4.057 | 3.247 | 5.758 |

**Sheet: Q3a**

| Member no. | Member name | August pounds | August BF | August protein | August OS | PPA pounds | PPA BF | PPA protein | PPA OS | Total pounds | Total BF | Total protein | Total OS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2143 | Joes Pond Jerseys | 91840 | 4521.14 | 3236.71 | 5288.92 | 0 | 0 | 0 | 0 | 91840 | 4521.14 | 3236.71 | 5288.92 |
| 2200 | Altona Flat Rock Farm | 271811 | 9843.54 | 9267.47 | 15622.2 | 0 | -36.4738 | 8.2895 | 3.3158 | 271811 | 9807.07 | 9275.76 | 15625.5 |
| 2214 | Crown Point Road Farms LLC | 124568 | 4877.6 | 3980.61 | 7147.68 | 0 | 0 | 0 | 0 | 124568 | 4877.6 | 3980.61 | 7147.68 |
| 2217 | Pigeon Hill Farm | 0 | 0 | 0 | 0 | 162 | 6.5394 | 5.5818 | 9.3888 | 162 | 6.5394 | 5.5818 | 9.3888 |
| 2256 | Danville Green Farm | 127950 | 5592.77 | 3976.08 | 7372.48 | 0 | 0 | 0 | 0 | 127950 | 5592.77 | 3976.08 | 7372.48 |
| 2304 | Dead Creek Farms LLC | 93023 | 3688.73 | 3203.32 | 5338.73 | 0 | 0 | 0 | 0 | 93023 | 3688.73 | 3203.32 | 5338.73 |
| 2319 | Chazy Landing Jerseys | 220416 | 10357.4 | 7472.7 | 12611.9 | 0 | 0 | 0 | 0 | 220416 | 10357.4 | 7472.7 | 12611.9 |
| 2370 | Burke Center Dairy Farm Inc. | 214305 | 9177.49 | 6681.82 | 12350.4 | 0 | -60.9422 | 13.8505 | -0.0994 | 214305 | 9116.55 | 6695.67 | 12350.3 |
| 2391 | Beekmantown Dairy Farm Inc. | 194249 | 7925.41 | 6289.54 | 11135.8 | 0 | 0 | 0 | 0 | 194249 | 7925.41 | 6289.54 | 11135.8 |
| 2419 | Mooers Forks Farm Partnership | 84302 | 3586.2 | 2542.84 | 4829.32 | 0 | 0 | 0 | 0 | 84302 | 3586.2 | 2542.84 | 4829.32 |
| 2475 | Swanton Bend Family Farm | 176589 | 6739.37 | 5474.91 | 10191.7 | 0 | 0 | 0 | 0 | 176589 | 6739.37 | 5474.91 | 10191.7 |
| 2502 | Stannard View Family Farm | 92842 | 3655.85 | 2928.15 | 5338.17 | 0 | 0 | 0 | 0 | 92842 | 3655.85 | 2928.15 | 5338.17 |
| 2517 | Bangor Flats Holsteins LLC | 115648 | 4400.21 | 3594.18 | 6696.72 | 0 | 0 | 0 | 0 | 115648 | 4400.21 | 3594.18 | 6696.72 |
| 2559 | Peacham Corner Jerseys | 192457 | 9495.75 | 7034.9 | 11169.9 | 0 | 0 | 0 | 0 | 192457 | 9495.75 | 7034.9 | 11169.9 |
| 2565 | Highgate Cedar Farm Partnership | 154634 | 6086.2 | 5087.65 | 8887.29 | 0 | 0 | 0 | 0 | 154634 | 6086.2 | 5087.65 | 8887.29 |
| 2591 | Sutton Ridge Family Farm | 173281 | 7359.25 | 5628.13 | 10020.8 | 0 | 0 | 0 | 0 | 173281 | 7359.25 | 5628.13 | 10020.8 |
| 2604 | Lake Salem Jerseys | 182276 | 8541.07 | 6510.22 | 10450.5 | -5785 | -234.292 | -181.649 | -332.059 | 176491 | 8306.78 | 6328.57 | 10118.4 |
| 2618 | Rouses Point Road Farms LLC | 113153 | 4606.71 | 3464.1 | 6574.3 | 0 | 0 | 0 | 0 | 113153 | 4606.71 | 3464.1 | 6574.3 |
| 2640 | Morgan Center Holsteins LLC | 95819 | 3896.95 | 2952.82 | 5507.69 | 5785 | 234.292 | 181.649 | 332.059 | 101604 | 4131.24 | 3134.47 | 5839.75 |
| 2718 | Salmon River Holsteins LLC | 131402 | 5285.87 | 4218.71 | 7645.08 | -380 | 4.4195 | -16.503 | -21.3035 | 131022 | 5290.29 | 4202.21 | 7623.78 |
| 2775 | Georgia Shore Holsteins LLC | 202027 | 8180.38 | 6677.13 | 11735.7 | 0 | 0 | 0 | 0 | 202027 | 8180.38 | 6677.13 | 11735.7 |
| 2780 | Lost Nation Family Farm | 89932 | 3840.9 | 2777.17 | 5157.86 | 0 | 0 | 0 | 0 | 89932 | 3840.9 | 2777.17 | 5157.86 |
| 2875 | Snake Mountain Farm | 301502 | 12261.4 | 9478.29 | 17372.2 | 0 | 0 | 0 | 0 | 301502 | 12261.4 | 9478.29 | 17372.2 |
| 2922 | Lincoln Corners Dairy LLC | 1629655 | 63333.1 | 51203.9 | 93587.5 | 0 | 0 | 0 | 0 | 1629655 | 63333.1 | 51203.9 | 93587.5 |
| 2933 | Churubusco Farm | 38258 | 1606.86 | 1281.67 | 2199.72 | 0 | 0 | 0 | 0 | 38258 | 1606.86 | 1281.67 | 2199.72 |
| 2938 | Trout River Farms LLC | 99423 | 4019.39 | 3132.65 | 5687.55 | 0 | 0 | 0 | 0 | 99423 | 4019.39 | 3132.65 | 5687.55 |
| 2961 | Otter Bend Dairy LLC | 131538 | 4755.22 | 4509.01 | 7603.64 | 0 | 0 | 0 | 0 | 131538 | 4755.22 | 4509.01 | 7603.64 |
| 2966 | Chateaugay Plains Dairy LLC | 1485684 | 57658.4 | 46829.3 | 85366.1 | 0 | 0 | 0 | 0 | 1485684 | 57658.4 | 46829.3 | 85366.1 |
| 3037 | Moira Station Farm Partnership | 114595 | 4752.16 | 3686.2 | 6566.2 | 0 | 0 | 0 | 0 | 114595 | 4752.16 | 3686.2 | 6566.2 |
| 3048 | Maple Run Dairy Farm Inc. | 201138 | 7890.32 | 6221.89 | 11647.2 | 0 | 0 | 0 | 0 | 201138 | 7890.32 | 6221.89 | 11647.2 |
| 3055 | Cold Hollow Dairy LLC | 163091 | 6855.12 | 5700.87 | 9389.76 | 0 | 0 | 0 | 0 | 163091 | 6855.12 | 5700.87 | 9389.76 |
| 3082 | Carman Brook Jerseys | 246868 | 11341.4 | 9042.76 | 14314.8 | 0 | 0 | 0 | 0 | 246868 | 11341.4 | 9042.76 | 14314.8 |
| 3115 | Brushton Dairy LLC | 93735 | 3460.24 | 3055.49 | 5419.98 | 0 | 0 | 0 | 0 | 93735 | 3460.24 | 3055.49 | 5419.98 |
| 3140 | Stevens River Holsteins LLC | 63981 | 2410.95 | 2070.32 | 3712.99 | 0 | 0 | 0 | 0 | 63981 | 2410.95 | 2070.32 | 3712.99 |
| 3188 | Alburgh Springs Dairy Farm Inc. | 92092 | 4055.01 | 3056.63 | 5360.61 | -1495 | -66.1779 | -49.76 | -86.8881 | 90597 | 3988.83 | 3006.87 | 5273.72 |
| 3253 | Holland Pond Jerseys | 220938 | 9694.97 | 8252.96 | 12775.7 | 0 | 0 | 0 | 0 | 220938 | 9694.97 | 8252.96 | 12775.7 |
| 3290 | Brownington Farm Partnership | 159046 | 6913.64 | 5461.38 | 9175.76 | 0 | 0 | 0 | 0 | 159046 | 6913.64 | 5461.38 | 9175.76 |
| 3292 | Fairfax Falls Jerseys | 140808 | 6878.93 | 4908.4 | 8063.7 | 0 | 0 | 0 | 0 | 140808 | 6878.93 | 4908.4 | 8063.7 |
| 3314 | Berkshire Line Dairy Farm Inc. | 203990 | 8011.07 | 6257.45 | 11744.7 | 0 | 0 | 0 | 0 | 203990 | 8011.07 | 6257.45 | 11744.7 |
| 3317 | Passumpsic Bend Farm | 174356 | 6393.94 | 5977.52 | 10070.2 | 1270 | 47.452 | 43.053 | 73.498 | 175626 | 6441.39 | 6020.58 | 10143.7 |
| 3332 | Potash Bay Holsteins LLC | 89146 | 3496.47 | 2798.41 | 5115.75 | 0 | 0 | 0 | 0 | 89146 | 3496.47 | 2798.41 | 5115.75 |
| 3343 | Ellenburg Ridge Farm Partnership | 99078 | 3959.6 | 3117.98 | 5700.16 | 0 | -20.6739 | -4.0014 | -1.3338 | 99078 | 3938.93 | 3113.98 | 5698.82 |
| 3361 | Montgomery Notch Family Farm | 90740 | 3826.11 | 2888.91 | 5243.05 | 0 | 0 | 0 | 0 | 90740 | 3826.11 | 2888.91 | 5243.05 |
| 3364 | Corliss Brook Farm Partnership | 165051 | 6427.73 | 5419.51 | 9558.75 | 10643 | 409.755 | 342.705 | 614.101 | 175694 | 6837.49 | 5762.21 | 10172.9 |
| 3381 | Weybridge Hill Jerseys | 170462 | 8103.08 | 5858.4 | 9896.37 | 0 | -31.4836 | 5.078 | 2.0312 | 170462 | 8071.6 | 5863.47 | 9898.4 |
| 3390 | Lemon Fair Jerseys | 129899 | 6251.32 | 4567.77 | 7465.23 | 0 | 0 | 0 | 0 | 129899 | 6251.32 | 4567.77 | 7465.23 |
| 3406 | Stevens River Next Generation LLC | 49388 | 1845.67 | 1587.3 | 2866.63 | 0 | 0 | 0 | 0 | 49388 | 1845.67 | 1587.3 | 2866.63 |
| 3493 | Isle La Motte Dairy LLC | 141209 | 5477.38 | 4383.68 | 8122.45 | 0 | 0 | 0 | 0 | 141209 | 5477.38 | 4383.68 | 8122.45 |
| 3502 | North Hero Farm Partnership | 67811 | 2639.35 | 2334.19 | 3913.94 | 0 | 0 | 0 | 0 | 67811 | 2639.35 | 2334.19 | 3913.94 |
| 3561 | Tyler Branch Dairy Farm Inc. | 74137 | 3209.28 | 2261.94 | 4285.07 | 0 | 0 | 0 | 0 | 74137 | 3209.28 | 2261.94 | 4285.07 |
| 3572 | Button Bay Farms LLC | 170764 | 7255.96 | 5754.96 | 9779.2 | 540 | 22.464 | 17.874 | 30.888 | 171304 | 7278.43 | 5772.84 | 9810.09 |
| 3589 | Harveys Lake Holsteins LLC | 108394 | 4150.66 | 3678.74 | 6228.42 | 0 | 0 | 0 | 0 | 108394 | 4150.66 | 3678.74 | 6228.42 |
| 3592 | Barton River Dairy LLC | 126993 | 4928.7 | 4069.97 | 7296.81 | 0 | 0 | 0 | 0 | 126993 | 4928.7 | 4069.97 | 7296.81 |
| 3604 | Kirby Mountain Holsteins LLC | 122295 | 5432.4 | 3773.34 | 7048.79 | 0 | 0 | 0 | 0 | 122295 | 5432.4 | 3773.34 | 7048.79 |
| 3606 | Deer River Dairy Farm Inc. | 205918 | 8134.08 | 6581.85 | 11844.8 | 0 | 0 | 0 | 0 | 205918 | 8134.08 | 6581.85 | 11844.8 |
| 3643 | Bakersfield Family Farm | 154024 | 6221.03 | 5072.55 | 8832.49 | 0 | 0 | 0 | 0 | 154024 | 6221.03 | 5072.55 | 8832.49 |
| 3803 | Coventry Flats Dairy Farm Inc. | 97246 | 3791.5 | 2926.43 | 5532.92 | -270 | -10.881 | -8.154 | -15.417 | 96976 | 3780.62 | 2918.28 | 5517.5 |
| 3810 | Ledge Haven Holsteins LLC | 151860 | 6239.27 | 4748.41 | 8736.89 | 0 | 0 | 0 | 0 | 151860 | 6239.27 | 4748.41 | 8736.89 |
| 3838 | Burke Hollow Holsteins LLC | 175567 | 7324.55 | 5570.11 | 10093.1 | 0 | 0 | 0 | 0 | 175567 | 7324.55 | 5570.11 | 10093.1 |

… (5 more rows in the original file)

**Sheet: Q3b**

| Member no. | Member name | August milk PPA pounds | August milk PPA BF | August milk PPA protein | August milk PPA OS | July milk PPA pounds | July milk PPA BF | July milk PPA protein | July milk PPA OS | Total PPA pounds | Total PPA BF | Total PPA protein | Total PPA OS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2200 | Altona Flat Rock Farm | -16917 | -662.208 | -582.189 | -976.309 | 0 | 0 | 0 | 0 | -16917 | -662.208 | -582.189 | -976.309 |
| 2214 | Crown Point Road Farms LLC | 0 | 15.0084 | 4.169 | 0.8338 | 0 | 0 | 0 | 0 | 0 | 15.0084 | 4.169 | 0.8338 |
| 2256 | Danville Green Farm | -90 | 10.1538 | 3.3498 | -3.6018 | 0 | 0 | 0 | 0 | -90 | 10.1538 | 3.3498 | -3.6018 |
| 2517 | Bangor Flats Holsteins LLC | 540 | 20.412 | 16.848 | 31.374 | 0 | 0 | 0 | 0 | 540 | 20.412 | 16.848 | 31.374 |
| 2718 | Salmon River Holsteins LLC | 0 | 0 | 0 | 0 | 520 | 22.568 | 16.224 | 30.212 | 520 | 22.568 | 16.224 | 30.212 |
| 2775 | Georgia Shore Holsteins LLC | -100 | -4.06 | -3.33 | -5.8 | 0 | 0 | 0 | 0 | -100 | -4.06 | -3.33 | -5.8 |
| 2966 | Chateaugay Plains Dairy LLC | 100 | -150.704 | 43.0248 | 10.7256 | 0 | 0 | 0 | 0 | 100 | -150.704 | 43.0248 | 10.7256 |
| 3140 | Stevens River Holsteins LLC | -7203 | -267.952 | -231.937 | -420.655 | 0 | 0 | 0 | 0 | -7203 | -267.952 | -231.937 | -420.655 |
| 3314 | Berkshire Line Dairy Farm Inc. | 100 | 4.04 | 3.04 | 5.75 | 0 | 0 | 0 | 0 | 100 | 4.04 | 3.04 | 5.75 |
| 3317 | Passumpsic Bend Farm | 0 | 0 | 0 | 0 | 0 | -32.178 | 8.304 | -2.076 | 0 | -32.178 | 8.304 | -2.076 |
| 3332 | Potash Bay Holsteins LLC | 0 | 0 | 0 | 0 | 270 | 10.476 | 8.451 | 15.363 | 270 | 10.476 | 8.451 | 15.363 |
| 3343 | Ellenburg Ridge Farm Partnership | 0 | 17.7336 | 3.284 | 0.6568 | 0 | 0 | 0 | 0 | 0 | 17.7336 | 3.284 | 0.6568 |
| 3381 | Weybridge Hill Jerseys | 0 | 29.0844 | 5.386 | 2.1544 | 0 | 0 | 0 | 0 | 0 | 29.0844 | 5.386 | 2.1544 |
| 3406 | Stevens River Next Generation LLC | 7203 | 267.952 | 231.937 | 420.655 | 0 | 0 | 0 | 0 | 7203 | 267.952 | 231.937 | 420.655 |
| 3592 | Barton River Dairy LLC | 1397 | 54.2206 | 44.7722 | 80.2693 | 0 | 0 | 0 | 0 | 1397 | 54.2206 | 44.7722 | 80.2693 |
| 3606 | Deer River Dairy Farm Inc. | 0 | 23.7924 | 6.609 | 2.6436 | 0 | 0 | 0 | 0 | 0 | 23.7924 | 6.609 | 2.6436 |
| Total |   | -14970 | -642.526 | -455.036 | -851.304 | 790 | 0.866 | 32.979 | 43.499 | -14180 | -641.66 | -422.057 | -807.805 |

**Sheet: Q4a**

| Member no. | Member name | Payee ID | Payee name | August pounds | PPA pounds | Total pounds |
|---|---|---|---|---|---|---|
| 2143 | Joes Pond Jerseys | P50350 | Joes Pond Jerseys | 91840 | 0 | 91840 |
| 2200 | Altona Flat Rock Farm | P50500 | Altona Flat Rock Farm | 271811 | 0 | 271811 |
| 2214 | Crown Point Road Farms LLC | P50282 | Crown Point Road Farms LLC | 124568 | 0 | 124568 |
| 2217 | Pigeon Hill Farm | P50119 | Missisquoi Savings Bank | 0 | 48.6 | 48.6 |
| 2217 | Pigeon Hill Farm | P50169 | Pigeon Hill Farm | 0 | 113.4 | 113.4 |
| 2256 | Danville Green Farm | P50119 | Missisquoi Savings Bank | 25590 | 0 | 25590 |
| 2256 | Danville Green Farm | P50144 | Orleans County Farmland Trust | 9596.25 | 0 | 9596.25 |
| 2256 | Danville Green Farm | P50348 | Danville Green Farm | 92763.8 | 0 | 92763.8 |
| 2304 | Dead Creek Farms LLC | P50232 | Dead Creek Farms LLC | 93023 | 0 | 93023 |
| 2319 | Chazy Landing Jerseys | P50114 | Champlain Agricultural Credit, ACA | 44083.2 | 0 | 44083.2 |
| 2319 | Chazy Landing Jerseys | P50137 | Pigeon Hill Land Holdings LLC | 16531.2 | 0 | 16531.2 |
| 2319 | Chazy Landing Jerseys | P50416 | Chazy Landing Jerseys | 159802 | 0 | 159802 |
| 2370 | Burke Center Dairy Farm Inc. | P50443 | Burke Center Dairy Farm Inc. | 214305 | 0 | 214305 |
| 2391 | Beekmantown Dairy Farm Inc. | P50119 | Missisquoi Savings Bank | 15539.9 | 0 | 15539.9 |
| 2391 | Beekmantown Dairy Farm Inc. | P50504 | Beekmantown Dairy Farm Inc. | 178709 | 0 | 178709 |
| 2419 | Mooers Forks Farm Partnership | P50127 | Adirondack Farm Finance Corp. | 16860.4 | 0 | 16860.4 |
| 2419 | Mooers Forks Farm Partnership | P50144 | Orleans County Farmland Trust | 6322.65 | 0 | 6322.65 |
| 2419 | Mooers Forks Farm Partnership | P50495 | Mooers Forks Farm Partnership | 61118.9 | 0 | 61118.9 |
| 2475 | Swanton Bend Family Farm | P50114 | Champlain Agricultural Credit, ACA | 39732.5 | 0 | 39732.5 |
| 2475 | Swanton Bend Family Farm | P50540 | Swanton Bend Family Farm | 136856 | 0 | 136856 |
| 2502 | Stannard View Family Farm | P50175 | Stannard View Family Farm | 92842 | 0 | 92842 |
| 2517 | Bangor Flats Holsteins LLC | P50464 | Bangor Flats Holsteins LLC | 115648 | 0 | 115648 |
| 2559 | Peacham Corner Jerseys | P50127 | Adirondack Farm Finance Corp. | 38491.4 | 0 | 38491.4 |
| 2559 | Peacham Corner Jerseys | P50137 | Pigeon Hill Land Holdings LLC | 14434.3 | 0 | 14434.3 |
| 2559 | Peacham Corner Jerseys | P50357 | Peacham Corner Jerseys | 139531 | 0 | 139531 |
| 2565 | Highgate Cedar Farm Partnership | P50127 | Adirondack Farm Finance Corp. | 34792.7 | 0 | 34792.7 |
| 2565 | Highgate Cedar Farm Partnership | P50536 | Highgate Cedar Farm Partnership | 119841 | 0 | 119841 |
| 2591 | Sutton Ridge Family Farm | P50311 | Sutton Ridge Family Farm | 173281 | 0 | 173281 |
| 2604 | Lake Salem Jerseys | P50393 | Lake Salem Jerseys | 182276 | -5785 | 176491 |
| 2618 | Rouses Point Road Farms LLC | P50114 | Champlain Agricultural Credit, ACA | 14144.1 | 0 | 14144.1 |
| 2618 | Rouses Point Road Farms LLC | P50424 | Rouses Point Road Farms LLC | 99008.9 | 0 | 99008.9 |
| 2640 | Morgan Center Holsteins LLC | P50119 | Missisquoi Savings Bank | 23954.8 | 1446.25 | 25401 |
| 2640 | Morgan Center Holsteins LLC | P50409 | Morgan Center Holsteins LLC | 71864.2 | 4338.75 | 76203 |
| 2718 | Salmon River Holsteins LLC | P50127 | Adirondack Farm Finance Corp. | 52560.8 | 24507.6 | 77068.4 |
| 2718 | Salmon River Holsteins LLC | P50459 | Salmon River Holsteins LLC | 78841.2 | -24887.6 | 53953.6 |
| 2775 | Georgia Shore Holsteins LLC | P50114 | Champlain Agricultural Credit, ACA | 16162.2 | 0 | 16162.2 |
| 2775 | Georgia Shore Holsteins LLC | P50579 | Georgia Shore Holsteins LLC | 185865 | 0 | 185865 |
| 2780 | Lost Nation Family Farm | P50220 | Lost Nation Family Farm | 89932 | 0 | 89932 |
| 2875 | Snake Mountain Farm | P50114 | Champlain Agricultural Credit, ACA | 100491 | 0 | 100491 |
| 2875 | Snake Mountain Farm | P50137 | Pigeon Hill Land Holdings LLC | 100491 | 0 | 100491 |
| 2875 | Snake Mountain Farm | P50257 | Snake Mountain Farm | 100521 | 0 | 100521 |
| 2922 | Lincoln Corners Dairy LLC | P50589 | Lincoln Corners Dairy LLC | 1629655 | 0 | 1629655 |
| 2933 | Churubusco Farm | P50436 | Churubusco Farm | 38258 | 0 | 38258 |
| 2938 | Trout River Farms LLC | P50119 | Missisquoi Savings Bank | 9942.3 | 0 | 9942.3 |
| 2938 | Trout River Farms LLC | P50452 | Trout River Farms LLC | 89480.7 | 0 | 89480.7 |
| 2961 | Otter Bend Dairy LLC | P50238 | Otter Bend Dairy LLC | 131538 | 0 | 131538 |
| 2966 | Chateaugay Plains Dairy LLC | P50595 | Chateaugay Plains Dairy LLC | 1485684 | 0 | 1485684 |
| 3037 | Moira Station Farm Partnership | P50474 | Moira Station Farm Partnership | 114595 | 0 | 114595 |
| 3048 | Maple Run Dairy Farm Inc. | P50114 | Champlain Agricultural Credit, ACA | 40227.6 | 0 | 40227.6 |
| 3048 | Maple Run Dairy Farm Inc. | P50137 | Pigeon Hill Land Holdings LLC | 15085.4 | 0 | 15085.4 |
| 3048 | Maple Run Dairy Farm Inc. | P50165 | Maple Run Dairy Farm Inc. | 145825 | 0 | 145825 |
| 3055 | Cold Hollow Dairy LLC | P50114 | Champlain Agricultural Credit, ACA | 81545.5 | 0 | 81545.5 |
| 3055 | Cold Hollow Dairy LLC | P50204 | Cold Hollow Dairy LLC | 81545.5 | 0 | 81545.5 |
| 3082 | Carman Brook Jerseys | P50119 | Missisquoi Savings Bank | 49373.6 | 0 | 49373.6 |
| 3082 | Carman Brook Jerseys | P50144 | Orleans County Farmland Trust | 18515.1 | 0 | 18515.1 |
| 3082 | Carman Brook Jerseys | P50224 | Carman Brook Jerseys | 178979 | 0 | 178979 |
| 3115 | Brushton Dairy LLC | P50478 | Brushton Dairy LLC | 93735 | 0 | 93735 |
| 3140 | Stevens River Holsteins LLC | P50114 | Champlain Agricultural Credit, ACA | 12796.2 | 0 | 12796.2 |
| 3140 | Stevens River Holsteins LLC | P50325 | Stevens River Holsteins LLC | 51184.8 | 0 | 51184.8 |

… (43 more rows in the original file)

**Sheet: Q4b**

| Member no. | Member name | Payee ID | Payee name | Pounds |
|---|---|---|---|---|
| 2143 | Joes Pond Jerseys | P50350 | Joes Pond Jerseys | 91840 |
| 2200 | Altona Flat Rock Farm | P50500 | Altona Flat Rock Farm | 254894 |
| 2214 | Crown Point Road Farms LLC | P50282 | Crown Point Road Farms LLC | 124568 |
| 2256 | Danville Green Farm | P50119 | Missisquoi Savings Bank | 25572 |
| 2256 | Danville Green Farm | P50144 | Orleans County Farmland Trust | 9589.5 |
| 2256 | Danville Green Farm | P50348 | Danville Green Farm | 92698.5 |
| 2304 | Dead Creek Farms LLC | P50232 | Dead Creek Farms LLC | 93023 |
| 2319 | Chazy Landing Jerseys | P50114 | Champlain Agricultural Credit, ACA | 44083.2 |
| 2319 | Chazy Landing Jerseys | P50137 | Pigeon Hill Land Holdings LLC | 16531.2 |
| 2319 | Chazy Landing Jerseys | P50416 | Chazy Landing Jerseys | 159802 |
| 2370 | Burke Center Dairy Farm Inc. | P50443 | Burke Center Dairy Farm Inc. | 214305 |
| 2391 | Beekmantown Dairy Farm Inc. | P50119 | Missisquoi Savings Bank | 15539.9 |
| 2391 | Beekmantown Dairy Farm Inc. | P50504 | Beekmantown Dairy Farm Inc. | 178709 |
| 2419 | Mooers Forks Farm Partnership | P50127 | Adirondack Farm Finance Corp. | 16860.4 |
| 2419 | Mooers Forks Farm Partnership | P50144 | Orleans County Farmland Trust | 6322.65 |
| 2419 | Mooers Forks Farm Partnership | P50495 | Mooers Forks Farm Partnership | 61118.9 |
| 2475 | Swanton Bend Family Farm | P50114 | Champlain Agricultural Credit, ACA | 39732.5 |
| 2475 | Swanton Bend Family Farm | P50540 | Swanton Bend Family Farm | 136856 |
| 2502 | Stannard View Family Farm | P50175 | Stannard View Family Farm | 92842 |
| 2517 | Bangor Flats Holsteins LLC | P50464 | Bangor Flats Holsteins LLC | 116188 |
| 2559 | Peacham Corner Jerseys | P50127 | Adirondack Farm Finance Corp. | 38491.4 |
| 2559 | Peacham Corner Jerseys | P50137 | Pigeon Hill Land Holdings LLC | 14434.3 |
| 2559 | Peacham Corner Jerseys | P50357 | Peacham Corner Jerseys | 139531 |
| 2565 | Highgate Cedar Farm Partnership | P50127 | Adirondack Farm Finance Corp. | 34792.7 |
| 2565 | Highgate Cedar Farm Partnership | P50536 | Highgate Cedar Farm Partnership | 119841 |
| 2591 | Sutton Ridge Family Farm | P50311 | Sutton Ridge Family Farm | 173281 |
| 2604 | Lake Salem Jerseys | P50393 | Lake Salem Jerseys | 182276 |
| 2618 | Rouses Point Road Farms LLC | P50114 | Champlain Agricultural Credit, ACA | 14144.1 |
| 2618 | Rouses Point Road Farms LLC | P50424 | Rouses Point Road Farms LLC | 99008.9 |
| 2640 | Morgan Center Holsteins LLC | P50119 | Missisquoi Savings Bank | 23954.8 |
| 2640 | Morgan Center Holsteins LLC | P50409 | Morgan Center Holsteins LLC | 71864.2 |
| 2718 | Salmon River Holsteins LLC | P50127 | Adirondack Farm Finance Corp. | 52560.8 |
| 2718 | Salmon River Holsteins LLC | P50459 | Salmon River Holsteins LLC | 78841.2 |
| 2775 | Georgia Shore Holsteins LLC | P50114 | Champlain Agricultural Credit, ACA | 16154.2 |
| 2775 | Georgia Shore Holsteins LLC | P50579 | Georgia Shore Holsteins LLC | 185773 |
| 2780 | Lost Nation Family Farm | P50220 | Lost Nation Family Farm | 89932 |
| 2875 | Snake Mountain Farm | P50114 | Champlain Agricultural Credit, ACA | 100491 |
| 2875 | Snake Mountain Farm | P50137 | Pigeon Hill Land Holdings LLC | 100491 |
| 2875 | Snake Mountain Farm | P50257 | Snake Mountain Farm | 100521 |
| 2922 | Lincoln Corners Dairy LLC | P50589 | Lincoln Corners Dairy LLC | 1629655 |
| 2933 | Churubusco Farm | P50436 | Churubusco Farm | 38258 |
| 2938 | Trout River Farms LLC | P50119 | Missisquoi Savings Bank | 9942.3 |
| 2938 | Trout River Farms LLC | P50452 | Trout River Farms LLC | 89480.7 |
| 2961 | Otter Bend Dairy LLC | P50238 | Otter Bend Dairy LLC | 131538 |
| 2966 | Chateaugay Plains Dairy LLC | P50595 | Chateaugay Plains Dairy LLC | 1485784 |
| 3037 | Moira Station Farm Partnership | P50474 | Moira Station Farm Partnership | 114595 |
| 3048 | Maple Run Dairy Farm Inc. | P50114 | Champlain Agricultural Credit, ACA | 40227.6 |
| 3048 | Maple Run Dairy Farm Inc. | P50137 | Pigeon Hill Land Holdings LLC | 15085.4 |
| 3048 | Maple Run Dairy Farm Inc. | P50165 | Maple Run Dairy Farm Inc. | 145825 |
| 3055 | Cold Hollow Dairy LLC | P50114 | Champlain Agricultural Credit, ACA | 54358.2 |
| 3055 | Cold Hollow Dairy LLC | P50137 | Pigeon Hill Land Holdings LLC | 54358.2 |
| 3055 | Cold Hollow Dairy LLC | P50204 | Cold Hollow Dairy LLC | 54374.5 |
| 3082 | Carman Brook Jerseys | P50119 | Missisquoi Savings Bank | 49373.6 |
| 3082 | Carman Brook Jerseys | P50144 | Orleans County Farmland Trust | 18515.1 |
| 3082 | Carman Brook Jerseys | P50224 | Carman Brook Jerseys | 178979 |
| 3115 | Brushton Dairy LLC | P50478 | Brushton Dairy LLC | 93735 |
| 3140 | Stevens River Holsteins LLC | P50114 | Champlain Agricultural Credit, ACA | 11355.6 |
| 3140 | Stevens River Holsteins LLC | P50325 | Stevens River Holsteins LLC | 45422.4 |
| 3188 | Alburgh Springs Dairy Farm Inc. | P50150 | Northern Tier Dairy Equipment Leasing | 11051 |

… (42 more rows in the original file)

**Sheet: Q5**

| Hauler | Loads | Farm pounds | Scale pounds | Over/short pounds | Over/short % |
|---|---|---|---|---|---|
| H04 Lamoille Bulk Haulage | 92 | 3732863 | 3725080 | -7783 | -0.208 |
| H11 Tri-Lakes Milk Transport | 184 | 8641464 | 8620500 | -20964 | -0.243 |
| H17 Barnet Center Trucking | 138 | 5777595 | 5737580 | -40015 | -0.693 |
| H23 North Country Tank Lines | 229 | 10052410 | 10037460 | -14950 | -0.149 |
| H31 Cooperative fleet | 138 | 5694904 | 5686700 | -8204 | -0.144 |
| All haulers | 781 | 33899236 | 33807320 | -91916 | -0.2711 |
| Plant | Loads | Farm pounds | Scale pounds | Over/short pounds | Over/short % |
| MLN Malone NY | 214 | 8,938,031.29 | 8924220 | -13811.3 | -0.155 |
| SWN Swanton | 386 | 15,365,660.79 | 15309140 | -56520.8 | -0.368 |
| VGN Vergennes | 234 | 9,595,543.92 | 9573960 | -21583.9 | -0.225 |
| All plants |   | 33899236 | 33807320 | -91916 | -0.2711 |

**Sheet: Q6**

| Permit no. | Farm name | Samples | Geometric mean (000/mL) | Standing |
|---|---|---|---|---|
| NY-11379 | Salmon River Holsteins LLC | 46 | 122.2 | OK |
| NY-11420 | Bangor Flats Holsteins LLC | 46 | 290.6 | OK |
| NY-11436 | Moira Station Farm Partnership | 46 | 233.2 | OK |
| NY-11454 | Brushton Dairy LLC | 46 | 162.3 | OK |
| NY-11483 | Deer River Dairy Farm Inc. | 46 | 304.6 | OK |
| NY-11513 | Mooers Forks Farm Partnership | 46 | 224.8 | OK |
| NY-11533 | Altona Flat Rock Farm | 46 | 286.4 | OK |
| NY-11556 | Beekmantown Dairy Farm Inc. | 46 | 468 | over |
| NY-11575 | Isle La Motte Dairy LLC | 46 | 134.6 | OK |
| NY-11600 | North Hero Farm Partnership | 46 | 183.3 | OK |
| NY-11636 | Alburgh Springs Dairy Farm Inc. | 46 | 219.1 | OK |
| NY-11673 | Highgate Cedar Farm Partnership | 46 | 157.4 | OK |
| NY-11705 | Swanton Bend Family Farm | 46 | 195.3 | OK |
| NY-11721 | Berkshire Line Dairy Farm Inc. | 46 | 144.4 | OK |
| NY-11840 | Chateaugay Plains Dairy LLC | 92 | 213.9 | OK |
| VT-10424 | Corliss Brook Farm Partnership | 46 | 255.7 | OK |
| VT-10432 | Maple Run Dairy Farm Inc. | 46 | 208.3 | OK |
| VT-10467 | Pigeon Hill Farm | 14 | 313.1 | not determined |
| VT-10493 | Stannard View Family Farm | 46 | 175.4 | OK |
| VT-10524 | Fairfax Falls Jerseys | 46 | 235.9 | OK |
| VT-10527 | Hungerford Farm | 46 | 168.2 | OK |
| VT-10558 | Black Creek Holsteins LLC | 46 | 296.8 | OK |
| VT-10567 | Cold Hollow Dairy LLC | 46 | 302.6 | OK |
| VT-10605 | Tyler Branch Dairy Farm Inc. | 46 | 237.1 | OK |
| VT-10632 | Lost Nation Family Farm | 46 | 160 | OK |
| VT-10655 | Carman Brook Jerseys | 46 | 248.2 | OK |
| VT-10693 | Dead Creek Farms LLC | 46 | 363 | OK |
| VT-10731 | Otter Bend Farm &amp; Creamery | 46 | 138.9 | OK |
| VT-10745 | Lemon Fair Jerseys | 46 | 178.8 | OK |
| VT-10769 | Snake Mountain Farm | 46 | 236 | OK |
| VT-10787 | Weybridge Hill Jerseys | 46 | 226.6 | OK |
| VT-10819 | Button Bay Farms LLC | 46 | 280.6 | OK |
| VT-10823 | Snake Mountain Dairy - Lower Barn | 46 | 431 | over |
| VT-10834 | Potash Bay Holsteins LLC | 46 | 266.3 | OK |
| VT-10859 | Crown Point Road Farms LLC | 46 | 225.3 | OK |
| VT-10897 | Ledge Haven Holsteins LLC | 46 | 299.7 | OK |
| VT-10929 | Barton River Dairy LLC | 46 | 275.5 | OK |
| VT-10939 | Willoughby Gap Holsteins LLC | 46 | 116 | OK |
| VT-10953 | Sutton Ridge Family Farm | 46 | 386 | OK |
| VT-10978 | Burke Hollow Holsteins LLC | 46 | 270.4 | OK |
| VT-10991 | Stevens River Holsteins LLC | 46 | 417 | over |
| VT-11022 | Passumpsic Bend Farm | 46 | 217.1 | OK |
| VT-11028 | Danville Green Farm | 46 | 133 | OK |
| VT-11048 | Joes Pond Jerseys | 46 | 161.9 | OK |
| VT-11075 | Peacham Corner Jerseys | 46 | 169.7 | OK |
| VT-11104 | Harveys Lake Holsteins LLC | 26 | 284.7 | not determined |
| VT-11107 | Kirby Mountain Holsteins LLC | 46 | 201 | OK |
| VT-11139 | Brownington Farm Partnership | 46 | 290.5 | OK |
| VT-11179 | Coventry Flats Dairy Farm Inc. | 46 | 270.5 | OK |
| VT-11194 | Lake Salem Jerseys | 46 | 255.8 | OK |
| VT-11205 | Holland Pond Jerseys | 46 | 196.7 | OK |
| VT-11229 | Morgan Center Holsteins LLC | 46 | 240.6 | OK |
| VT-11235 | Chazy Landing Jerseys | 46 | 236.1 | OK |
| VT-11276 | Rouses Point Road Farms LLC | 46 | 223.9 | OK |
| VT-11286 | Ellenburg Ridge Farm Partnership | 46 | 265.6 | OK |
| VT-11302 | Hazens Notch Dairy LLC | 0 |   | not determined |
| VT-11316 | Churubusco Farm | 21 | 179.7 | not determined |
| VT-11347 | Burke Center Dairy Farm Inc. | 46 | 143.2 | OK |
| VT-11361 | Trout River Farms LLC | 46 | 121.8 | OK |

… (6 more rows in the original file)

**Sheet: Q7**

| Member no. | Member name | Member since | Last pickup in the extract |
|---|---|---|---|
| 2933 | Churubusco Farm | 1991-04-01 | 2026-08-10 |
| 3589 | Harveys Lake Holsteins LLC | 1996-09-01 | 2026-08-20 |
| 3664 | Hazens Notch Dairy LLC | 2026-09-14 | none |

**Sheet: Notes**

| Tab | Note |
|---|---|
| All | From milk\_pilot.sqlite, views v\_q1 to v\_q7. Northern pool, pickups July 1 to September 30, 2026. "Now" is the extract of October 9, 6:00 am. |
| All | Cells hold unrounded figures and show whole pounds, so a column of shown figures can look a pound off its total. Voided tickets are left out everywhere. |
| Q2 | September has no "first settled" row. Its final cuts off October 15, after the extract. |
| Q3a, Q4a | July milk adjustments only. Any adjustments on June or earlier milk are on register PSR-211 and are not in the extract, so leave them out when comparing to the August register. |
| Q3b | These are all PPAs, so there is no own-month milk to show. The first four figures are PPAs on August milk, where Q3a has August pounds. The next four are PPAs on July milk. |
| Q3b | 3055 Cold Hollow Dairy LLC is not listed because its total does not move. A split set keyed September 22 moves August pounds between its payees. See v\_next\_final. |
| Q5 | Load 419412 (Malone, August 19, drug-positive) is left out on both sides. The 53 loads dropped at two plants count once at each, so plants add to more loads than haulers. |
| Q6 | Each sample counts once, even when its tank filled two trucks. Farm names are as they stand now. "Not determined" means no sample in at least one of the three months. |
| Q7 | Last pickup is for this membership, not for whoever held the number before. |
