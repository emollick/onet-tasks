/* ---------------------------------------------------------------------------
   EDW  -  SQL Server 2019, database PRT_EDW
   Objects used by detention.  Scripted from prod 2026-08-10 (J. Diaz)
   All of these already exist.  csv extracts carry the same column names;
   an empty field in a csv is NULL.
--------------------------------------------------------------------------- */

CREATE TABLE dw.dim_customer (
    customer_key        int           NOT NULL PRIMARY KEY,  -- surrogate, type 2
    customer_id         varchar(10)   NOT NULL,              -- TMS customer code
    customer_name       varchar(60)   NOT NULL,
    parent_customer_id  varchar(10)   NULL,                  -- TMS code of the parent, one level only
    city                varchar(30)   NULL,
    state               char(2)       NULL,
    segment_cd          varchar(4)    NULL,
    sales_rep           varchar(30)   NULL,
    credit_status       varchar(10)   NULL,
    row_eff_date        date          NOT NULL,
    row_exp_date        date          NULL,                  -- last day in force, NULL = current
    current_flag        char(1)       NOT NULL
);

CREATE TABLE dw.fact_load (
    load_key              int           NOT NULL PRIMARY KEY,
    load_no               int           NOT NULL,            -- TMS order number, what billing uses
    bill_to_customer_key  int           NOT NULL REFERENCES dw.dim_customer (customer_key),
    ship_date             date          NOT NULL,
    load_status           varchar(4)    NOT NULL,            -- DLV delivered, INV invoiced, VOID
    move_type             varchar(5)    NOT NULL,            -- ASSET our trucks and owner-ops, BROK brokered out
    equip_type            varchar(2)    NOT NULL,            -- V van, F flat, SD step deck, R reefer
    tractor_no            int           NULL,
    billed_miles          int           NOT NULL,
    linehaul_rev          decimal(10,2) NOT NULL
);

CREATE TABLE dw.fact_stop (
    stop_key         int          NOT NULL PRIMARY KEY NONCLUSTERED,
    load_key         int          NOT NULL REFERENCES dw.fact_load (load_key),
    stop_seq         tinyint      NOT NULL,
    stop_type        char(2)      NOT NULL,   -- PU pickup, DL delivery
    facility_id      varchar(8)   NOT NULL,
    facility_name    varchar(60)  NOT NULL,
    city             varchar(30)  NOT NULL,
    state            char(2)      NOT NULL,
    stop_date        date         NOT NULL,   -- dispatch date of the stop
    handling_cd      varchar(5)   NOT NULL,   -- LIVE, DROP (drop/hook), PRELD (preloaded)
    appt_type        varchar(4)   NOT NULL,   -- APPT or FCFS
    appt_open_ts     datetime2(0) NULL,       -- NULL when FCFS
    appt_close_ts    datetime2(0) NULL,       -- same as open for a firm appointment
    arrive_macro_ts  datetime2(0) NULL,       -- driver macro.  All times are local to the stop,
    depart_macro_ts  datetime2(0) NULL,       --   to the minute
    arrive_geo_ts    datetime2(0) NULL,       -- ELD geofence
    depart_geo_ts    datetime2(0) NULL,
    det_notice_ts    datetime2(0) NULL,       -- when dispatch sent the detention notice
    layover_flag     char(1)      NOT NULL    -- Y = layover keyed on this stop
);
CREATE CLUSTERED INDEX cix_fact_stop_date ON dw.fact_stop (stop_date, stop_key);

-- Tariff 100 detention terms.  One row in force on any date.
CREATE TABLE ref.detention_standard (
    standard_id      int          NOT NULL PRIMARY KEY,
    eff_date         date         NOT NULL,
    exp_date         date         NULL,       -- last day in force, NULL = open
    free_min_pu      smallint     NOT NULL,
    free_min_dl      smallint     NOT NULL,
    rate_hr_dry      decimal(7,2) NOT NULL,
    rate_hr_reefer   decimal(7,2) NOT NULL,
    increment_min    smallint     NOT NULL,
    max_hours        decimal(4,2) NOT NULL,   -- most hours billed per stop
    late_grace_min   smallint     NOT NULL,
    notice_req       char(1)      NOT NULL,
    remarks          varchar(100) NULL
);

-- Contract terms by customer.  Never more than one row in force per customer.
CREATE TABLE ref.detention_customer_terms (
    terms_id         int          NOT NULL PRIMARY KEY,
    customer_id      varchar(10)  NOT NULL,
    contract_ref     varchar(20)  NOT NULL,
    eff_date         date         NOT NULL,
    exp_date         date         NULL,       -- last day in force, NULL = open
    free_min_pu      smallint     NULL,
    free_min_dl      smallint     NULL,
    rate_hr_dry      decimal(7,2) NULL,
    rate_hr_reefer   decimal(7,2) NULL,
    increment_min    smallint     NULL,
    max_hours        decimal(4,2) NULL,
    late_grace_min   smallint     NULL,
    notice_req       char(1)      NULL,
    remarks          varchar(100) NULL
);

-- Target.  Built 2026-08-06, empty.
CREATE TABLE dw.fact_detention_charge (
    detention_key    int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    stop_key         int           NOT NULL REFERENCES dw.fact_stop (stop_key),
    load_key         int           NOT NULL REFERENCES dw.fact_load (load_key),
    load_no          int           NOT NULL,
    stop_seq         tinyint       NOT NULL,
    stop_type        char(2)       NOT NULL,
    customer_key     int           NOT NULL REFERENCES dw.dim_customer (customer_key),
    stop_date        date          NOT NULL,
    terms_source     varchar(8)    NOT NULL,  -- BILLTO, PARENT, STANDARD
    terms_id         int           NULL,      -- contract row used, NULL when STANDARD
    clock_start_ts   datetime2(0)  NULL,
    clock_stop_ts    datetime2(0)  NULL,
    clock_min        int           NULL,      -- start to stop, before free time
    free_min         smallint      NOT NULL,
    billable_min     int           NULL,      -- after free time, increment and cap
    rate_hr          decimal(7,2)  NOT NULL,
    calc_amt         decimal(9,2)  NOT NULL,  -- what the clock comes to
    bill_amt         decimal(9,2)  NOT NULL,  -- calc_amt when BILL, otherwise 0
    status_cd        varchar(5)    NOT NULL,  -- BILL, HOLD, WAIVE
    reason_cd        varchar(10)   NOT NULL,  -- OK, BAD_TIMES, LAYOVER, LATE, NO_NOTICE
    invoice_no       varchar(12)   NULL,      -- written back by the billing export
    etl_run_id       int           NOT NULL,
    load_dts         datetime2(0)  NOT NULL DEFAULT SYSDATETIME(),
    CONSTRAINT uq_fact_detention_stop UNIQUE (stop_key),
    CONSTRAINT ck_fact_detention_status CHECK (status_cd IN ('BILL','HOLD','WAIVE'))
);

CREATE TABLE etl.run_log (
    etl_run_id     int IDENTITY(1,1) NOT NULL PRIMARY KEY,
    proc_name      sysname        NOT NULL,
    from_date      date           NULL,
    to_date        date           NULL,
    start_dts      datetime2(0)   NOT NULL,
    end_dts        datetime2(0)   NULL,
    rows_deleted   int            NULL,
    rows_inserted  int            NULL,
    run_status     varchar(8)     NOT NULL,   -- RUNNING, OK, FAILED
    error_msg      nvarchar(2048) NULL
);
