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
       CAST(100.0 * CAST(SUM(over_short_lbs) AS float) / CAST(SUM(farm_lbs) AS float) AS decimal(7,3)) AS over_short_pct
FROM mlk.v_over_short_delivery
GROUP BY pickup_month, hauler_cd, hauler_name;
GO

-- A load dropped at two plants counts once at each, so plants add to more loads than haulers do.
CREATE VIEW mlk.v_over_short_plant AS
SELECT pickup_month, plant_cd, plant_name, COUNT(DISTINCT load_no) AS loads,
       SUM(farm_lbs) AS farm_lbs, SUM(scale_lbs) AS scale_lbs, SUM(over_short_lbs) AS over_short_lbs,
       CAST(100.0 * CAST(SUM(over_short_lbs) AS float) / CAST(SUM(farm_lbs) AS float) AS decimal(7,3)) AS over_short_pct
FROM mlk.v_over_short_delivery
GROUP BY pickup_month, plant_cd, plant_name;
GO

-- Export cell count standing of every farm at the end of each month, on the three months ending there.
-- Each sample counts once, however many trucks its tank filled.
CREATE VIEW mlk.v_farm_cell_count AS
WITH smp AS (
    SELECT farm_sk, sample_id, pickup_month, MAX(scc_000) AS scc_000
    FROM mlk.v_pickup_current
    GROUP BY farm_sk, sample_id, pickup_month
),
agg AS (
    SELECT d.settle_period AS as_of_month, s.farm_sk,
           COUNT(*) AS samples, COUNT(DISTINCT s.pickup_month) AS months_with_samples,
           EXP(AVG(LOG(CAST(s.scc_000 AS float)))) AS geo_mean_000
    FROM mlk.dim_settlement d
    JOIN smp s ON (d.settle_period / 100 * 12 + d.settle_period % 100)
                - (s.pickup_month  / 100 * 12 + s.pickup_month  % 100) BETWEEN 0 AND 2
    GROUP BY d.settle_period, s.farm_sk
)
SELECT d.settle_period AS as_of_month, f.farm_sk, f.permit_no, f.farm_name,
       COALESCE(a.samples, 0) AS samples,
       COALESCE(a.months_with_samples, 0) AS months_with_samples,
       CAST(a.geo_mean_000 AS decimal(9,1)) AS geo_mean_000,
       CASE WHEN COALESCE(a.months_with_samples, 0) < 3 THEN 'not determined'
            WHEN a.geo_mean_000 > 400 THEN 'over'
            ELSE 'OK' END AS standing
FROM mlk.dim_settlement d
CROSS JOIN mlk.dim_farm f
LEFT JOIN agg a ON a.as_of_month = d.settle_period AND a.farm_sk = f.farm_sk;
GO

-- Members active on the last day of a month with no milk picked up in it.
CREATE VIEW mlk.v_member_no_milk AS
SELECT d.settle_period AS month_no, m.member_sk, m.member_no, m.member_name, m.member_since,
       (SELECT MAX(p.pickup_date) FROM mlk.v_pickup_current p
        WHERE p.member_sk = m.member_sk AND p.pickup_month <= d.settle_period) AS last_pickup_date
FROM mlk.dim_settlement d
JOIN (SELECT DISTINCT month_no, month_end FROM mlk.dim_date) e ON e.month_no = d.settle_period
JOIN mlk.dim_member m ON m.member_since <= e.month_end
                     AND (m.member_thru IS NULL OR m.member_thru >= e.month_end)
WHERE NOT EXISTS (SELECT 1 FROM mlk.v_pickup_current q
                  WHERE q.member_sk = m.member_sk AND q.pickup_month = d.settle_period);
GO

-- FINANCE: one flat table, no joins. One row per pickup month, farm, member, payee and plant.
-- Every pounds column adds up correctly over any set of rows, by payee or by plant.
-- Tests and cell count are already worked out per row; for a total, divide pounds by pounds
-- (bf_lbs / lbs), and scc_x_lbs / lbs for cell count. Never add or average the percents.
-- plant_lbs, plant_farm_lbs and over_short_lbs are the farm's SHARE of its loads, in proportion to
-- pounds. Scales weigh loads, not farms, so these are good by plant and not evidence about a farm.
CREATE VIEW mlk.v_finance_month AS
WITH ld AS (
    SELECT load_no, SUM(lbs) AS farm_lbs
    FROM mlk.v_pickup_current
    GROUP BY load_no
),
rc AS (
    SELECT load_no, plant_sk, plant_cd, plant_name, net_lbs,
           SUM(net_lbs) OVER (PARTITION BY load_no) AS load_scale_lbs,
           MAX(receipt_status) OVER (PARTITION BY load_no) AS worst_status
    FROM mlk.v_plant_receipt_current
),
x AS (
    SELECT p.pickup_month, p.permit_no, p.farm_name, p.member_no, p.member_name,
           py.payee_id, py.payee_name, rc.plant_cd, rc.plant_name,
           p.scc_000, p.bf_pct, p.prot_pct, p.os_pct,
           CAST(p.lbs AS float) * ss.share_pct / 100.0 * rc.net_lbs / rc.load_scale_lbs AS lbs,
           CASE WHEN rc.worst_status = 'A'
                THEN CAST(p.lbs AS float) * ss.share_pct / 100.0 * rc.net_lbs / ld.farm_lbs
                ELSE 0 END AS plant_lbs,
           CASE WHEN rc.worst_status = 'A'
                THEN CAST(p.lbs AS float) * ss.share_pct / 100.0 * rc.net_lbs / rc.load_scale_lbs
                ELSE 0 END AS plant_farm_lbs
    FROM mlk.v_pickup_current p
    JOIN mlk.v_split_current sc ON sc.member_sk = p.member_sk AND p.pickup_date >= sc.from_date
                               AND (sc.before_date IS NULL OR p.pickup_date < sc.before_date)
    JOIN mlk.v_split_share ss ON ss.split_set_no = sc.split_set_no
    JOIN mlk.dim_payee py ON py.payee_sk = ss.payee_sk
    JOIN ld ON ld.load_no = p.load_no
    LEFT JOIN rc ON rc.load_no = p.load_no
)
SELECT pickup_month, permit_no, farm_name, member_no, member_name, payee_id, payee_name, plant_cd, plant_name,
       CAST(SUM(lbs) AS decimal(15,4)) AS lbs,
       CAST(SUM(lbs * bf_pct   / 100.0) AS decimal(15,4)) AS bf_lbs,
       CAST(SUM(lbs * prot_pct / 100.0) AS decimal(15,4)) AS prot_lbs,
       CAST(SUM(lbs * os_pct   / 100.0) AS decimal(15,4)) AS os_lbs,
       CAST(SUM(lbs * bf_pct)   / NULLIF(SUM(lbs), 0) AS decimal(6,3)) AS bf_pct,
       CAST(SUM(lbs * prot_pct) / NULLIF(SUM(lbs), 0) AS decimal(6,3)) AS prot_pct,
       CAST(SUM(lbs * os_pct)   / NULLIF(SUM(lbs), 0) AS decimal(6,3)) AS os_pct,
       CAST(SUM(lbs * scc_000)  / NULLIF(SUM(lbs), 0) AS decimal(9,1)) AS scc_000,
       CAST(SUM(lbs * scc_000) AS decimal(19,2)) AS scc_x_lbs,
       CAST(SUM(plant_lbs) AS decimal(15,4)) AS plant_lbs,
       CAST(SUM(plant_farm_lbs) AS decimal(15,4)) AS plant_farm_lbs,
       CAST(SUM(plant_lbs - plant_farm_lbs) AS decimal(15,4)) AS over_short_lbs
FROM x
GROUP BY pickup_month, permit_no, farm_name, member_no, member_name, payee_id, payee_name, plant_cd, plant_name;
GO

/* Check views. Each lists the rows that break a rule. Every one should come back empty. */

-- Pickup rows whose tests are not the lab's own record of that sample and result.
CREATE VIEW mlk.v_check_lab AS
SELECT p.settle_period, p.load_no, p.stop_seq, p.version_no, p.sample_id, p.lab_rev
FROM mlk.fact_pickup p
JOIN mlk.dim_settlement dm ON dm.settle_period = p.pickup_month AND dm.settle_status <> 'PURGED'
WHERE NOT EXISTS (SELECT 1 FROM mlk.fact_lab_result l
                  WHERE l.sample_id = p.sample_id AND l.lab_rev = p.lab_rev
                    AND l.bf_pct = p.bf_pct AND l.prot_pct = p.prot_pct AND l.os_pct = p.os_pct
                    AND l.scc_000 = p.scc_000 AND l.result_at_utc = p.lab_result_at_utc);
GO

-- Ticket lines whose versions do not run 1, 2, 3 with no gaps or repeats.
CREATE VIEW mlk.v_check_version AS
SELECT load_no, stop_seq, COUNT(*) AS rows_held, MAX(version_no) AS last_version
FROM mlk.fact_pickup p
JOIN mlk.dim_settlement dm ON dm.settle_period = p.pickup_month AND dm.settle_status <> 'PURGED'
GROUP BY load_no, stop_seq
HAVING COUNT(*) <> MAX(version_no) OR COUNT(DISTINCT version_no) <> MAX(version_no);
GO

-- Current pickups credited to a member who was not shipping from that farm that day.
CREATE VIEW mlk.v_check_member_farm AS
SELECT p.pickup_month, p.load_no, p.stop_seq, p.pickup_date, p.member_no, p.member_name, p.permit_no, p.lbs
FROM mlk.v_pickup_current p
WHERE NOT EXISTS (SELECT 1 FROM mlk.brg_member_farm b
                  WHERE b.member_sk = p.member_sk AND b.farm_sk = p.farm_sk
                    AND p.pickup_date >= b.from_date
                    AND (b.thru_date IS NULL OR p.pickup_date <= b.thru_date));
GO

-- Split sets with no line 1, or where the other lines leave line 1 nothing.
CREATE VIEW mlk.v_check_split AS
SELECT split_set_no, MIN(line_no) AS first_line, SUM(CASE WHEN line_no = 1 THEN 0 ELSE keyed_pct END) AS other_lines_pct
FROM mlk.brg_payee_split
GROUP BY split_set_no
HAVING MIN(line_no) <> 1 OR SUM(CASE WHEN line_no = 1 THEN 0 ELSE keyed_pct END) >= 100;
GO

-- Pickups that no split set covers. They would be left off the register.
CREATE VIEW mlk.v_check_no_payee AS
SELECT p.pickup_month, p.load_no, p.stop_seq, p.pickup_date, p.member_no, p.member_name, p.lbs
FROM mlk.v_pickup_current p
WHERE NOT EXISTS (SELECT 1 FROM mlk.v_split_current sc
                  WHERE sc.member_sk = p.member_sk AND p.pickup_date >= sc.from_date);
GO

-- Issued finals worked out again from the pickups, where they differ from what was posted.
CREATE VIEW mlk.v_check_final AS
SELECT z.settle_period, z.pickup_month, z.member_sk, z.payee_sk, SUM(z.lbs) AS lbs_off, SUM(z.bf_lbs) AS bf_lbs_off
FROM (SELECT v.settle_period, v.pickup_month, v.member_sk, v.payee_sk, v.lbs, v.bf_lbs, v.prot_lbs, v.os_lbs
      FROM mlk.v_final_due v
      JOIN mlk.dim_settlement d ON d.settle_period = v.settle_period AND d.settle_status = 'ISSUED'
      UNION ALL
      SELECT f.settle_period, f.pickup_month, f.member_sk, f.payee_sk, -f.lbs, -f.bf_lbs, -f.prot_lbs, -f.os_lbs
      FROM mlk.fact_settlement f) z
JOIN mlk.dim_settlement dm ON dm.settle_period = z.pickup_month AND dm.settle_status <> 'PURGED'
GROUP BY z.settle_period, z.pickup_month, z.member_sk, z.payee_sk
HAVING ABS(SUM(z.lbs)) > 0.0001 OR ABS(SUM(z.bf_lbs)) > 0.0001
    OR ABS(SUM(z.prot_lbs)) > 0.0001 OR ABS(SUM(z.os_lbs)) > 0.0001;
GO

SET NOEXEC OFF;
GO
PRINT 'milk_ddl.sql finished.';
GO

/* ---------------------------------------------------------------------
   9. Running notes for Database Services. Comments only; nothing below runs.

   NIGHTLY LOAD
     settle_period of a new row = the later of (a) the pickup month and
     (b) the earliest final whose cutoff is at or after the row's arrival
     and which has not been issued. Convert ticket and split times from
     Burlington local to UTC. Lab times arrive in UTC already.

   POSTING A FINAL  (after the cutoff-night load, before the filegroup closes)
     INSERT INTO mlk.fact_settlement
           (settle_period, pickup_month, member_sk, payee_sk, member_no, member_name,
            payee_id, payee_name, lbs, bf_lbs, prot_lbs, os_lbs)
     SELECT settle_period, pickup_month, member_sk, payee_sk, member_no, member_name,
            payee_id, payee_name, lbs, bf_lbs, prot_lbs, os_lbs
     FROM mlk.v_final_due WHERE settle_period = 202608;
     UPDATE mlk.dim_settlement SET settle_status = 'ISSUED' WHERE settle_period = 202608;
     In the opening load post 202607, 202608, 202609 in that order.

   ADDING A MONTH  (do it well before the month starts, while it is empty)
     ALTER PARTITION SCHEME ps_mlk_month NEXT USED FG_MLK_202801;
     ALTER PARTITION FUNCTION pf_mlk_month() SPLIT RANGE (202801);

   DROPPING A MONTH AFTER 84 MONTHS  (constraints stay on; repeat for the four facts)
     The filegroup has to be writable to hold the staging table. Changing that setting,
     here or at month close, needs the database to itself for a moment.
     ALTER DATABASE CBDW MODIFY FILEGROUP FG_MLK_202607 READ_WRITE;
     SELECT TOP (0) * INTO mlk.fact_pickup_out ON FG_MLK_202607 FROM mlk.fact_pickup;
     ALTER TABLE mlk.fact_pickup_out ADD CONSTRAINT PK_fact_pickup_out
         PRIMARY KEY CLUSTERED (settle_period, load_no, stop_seq, version_no)
         WITH (DATA_COMPRESSION = PAGE) ON FG_MLK_202607;
     ALTER TABLE mlk.fact_pickup
         SWITCH PARTITION $PARTITION.pf_mlk_month(202607) TO mlk.fact_pickup_out;
     DROP TABLE mlk.fact_pickup_out;
     The other three keys: fact_lab_result    (settle_period, sample_id, lab_rev)
                           fact_plant_receipt (settle_period, load_no, deliv_seq, version_no)
                           fact_settlement    (settle_period, pickup_month, member_sk, payee_sk)
     UPDATE mlk.dim_settlement SET settle_status = 'PURGED' WHERE settle_period = 202607;
   --------------------------------------------------------------------- */
