/* ---------------------------------------------------------------------------
   Corvane ERP 9.4.2  -  database CORVANE  (server HFI-ERP01)
   Scripted from CORVANE_TEST by E. Ryan, 10-Jul-2026. Only the tables and
   procedures that touch serials, final inspection and inbound interfaces.
   SQL Server 2019 (15.0.4385), compatibility level 150
   Collation: SQL_Latin1_General_CP1_CI_AS
   --------------------------------------------------------------------------- */

CREATE TABLE dbo.itm_master (
    item_id       int           NOT NULL CONSTRAINT PK_itm_master PRIMARY KEY,
    item_no       varchar(30)   NOT NULL CONSTRAINT UQ_itm_master UNIQUE,
    descr         varchar(60)   NOT NULL,
    uom           varchar(2)    NOT NULL,
    item_class    varchar(6)    NOT NULL,
    serial_flag   char(1)       NOT NULL,          -- Y/N
    status        char(1)       NOT NULL           -- A active, I inactive
);
GO
CREATE TABLE dbo.itm_master_ud (                   -- UD companion, see guide 7.3
    item_id          int          NOT NULL CONSTRAINT PK_itm_master_ud PRIMARY KEY
                                  CONSTRAINT FK_itm_ud REFERENCES dbo.itm_master(item_id),
    ud_fiber_ct      smallint     NULL,            -- fibers in the assembly (1, 2, 12 ...)
    ud_jacket_color  varchar(12)  NULL
);
GO
CREATE TABLE dbo.wo_header (
    wo_id         int           NOT NULL CONSTRAINT PK_wo_header PRIMARY KEY,
    wo_no         varchar(10)   NOT NULL CONSTRAINT UQ_wo_header UNIQUE,   -- 'WO' + 8 digits
    item_id       int           NOT NULL CONSTRAINT FK_wo_item REFERENCES dbo.itm_master(item_id),
    cust_no       varchar(8)    NULL,              -- null = make to stock
    qty_ord       int           NOT NULL,
    status        char(1)       NOT NULL,          -- R released, C closed
    rel_dt        date          NOT NULL,
    due_dt        date          NOT NULL
);
GO
CREATE TABLE dbo.sn_master (
    sn_id         int           NOT NULL CONSTRAINT PK_sn_master PRIMARY KEY,
    serial_no     varchar(20)   NOT NULL CONSTRAINT UQ_sn_master UNIQUE,   -- 'HF' + yyww + 5 digits
    item_id       int           NOT NULL CONSTRAINT FK_sn_item REFERENCES dbo.itm_master(item_id),
    wo_id         int           NOT NULL CONSTRAINT FK_sn_wo REFERENCES dbo.wo_header(wo_id),
    status        char(3)       NOT NULL,          -- WIP, FG, SHP shipped, SCR scrapped
    create_dt     datetime2(0)  NOT NULL
);
GO
CREATE TABLE dbo.sn_master_ud (                    -- UD companion, see guide 7.3
    sn_id         int           NOT NULL CONSTRAINT PK_sn_master_ud PRIMARY KEY
                                CONSTRAINT FK_sn_ud REFERENCES dbo.sn_master(sn_id),
    ud_reel_no    varchar(12)   NULL               -- keyed by Cutting, trunks only
);
GO
CREATE TABLE dbo.emp_master (
    emp_no        char(5)       NOT NULL CONSTRAINT PK_emp_master PRIMARY KEY,   -- zero-filled
    last_name     varchar(30)   NOT NULL,
    first_name    varchar(20)   NULL,
    dept          varchar(6)    NOT NULL,
    status        char(1)       NOT NULL
);
GO
CREATE TABLE dbo.qc_char (                         -- inspection characteristics
    char_code     varchar(8)    NOT NULL CONSTRAINT PK_qc_char PRIMARY KEY,
    descr         varchar(40)   NOT NULL,
    uom           varchar(2)    NOT NULL
);
GO
CREATE TABLE dbo.qc_spec (                         -- what we promised the customer, by item
    item_id       int           NOT NULL CONSTRAINT FK_qcs_item REFERENCES dbo.itm_master(item_id),
    char_code     varchar(8)    NOT NULL CONSTRAINT FK_qcs_char REFERENCES dbo.qc_char(char_code),
    rev           smallint      NOT NULL,
    limit_type    char(1)       NOT NULL,          -- U = value may not exceed limit, L = may not fall below
    limit_value   decimal(7,2)  NOT NULL,
    status        char(1)       NOT NULL,          -- A active, O obsolete (one active rev per item/char)
    CONSTRAINT PK_qc_spec PRIMARY KEY (item_id, char_code, rev)
);
GO
CREATE TABLE dbo.qc_disp (
    disp_code     char(3)       NOT NULL CONSTRAINT PK_qc_disp PRIMARY KEY,
    descr         varchar(40)   NOT NULL,
    blocks_ship   char(1)       NOT NULL           -- Y = serial cannot be picked
);
GO

/* ---------- inbound interface (guide 7.4) -------------------------------- */

CREATE TABLE dbo.ifc_source (
    source_code   char(4)       NOT NULL CONSTRAINT PK_ifc_source PRIMARY KEY,
    descr         varchar(40)   NOT NULL,
    active        char(1)       NOT NULL CONSTRAINT DF_ifc_src_act DEFAULT 'Y'
);
GO
CREATE TABLE dbo.ifc_qc_hdr (
    ifc_id        int IDENTITY(1,1) NOT NULL CONSTRAINT PK_ifc_qc_hdr PRIMARY KEY,
    batch_no      int           NOT NULL,
    source_code   char(4)       NOT NULL CONSTRAINT FK_ifc_qc_src REFERENCES dbo.ifc_source(source_code),
    ext_ref       varchar(30)   NOT NULL,          -- sender's own key for the inspection
    serial_no     varchar(20)   NOT NULL,
    wo_no         varchar(10)   NOT NULL,
    insp_type     char(3)       NOT NULL,          -- RCV, INP, FIN
    insp_dt       datetime2(0)  NOT NULL,          -- site local time
    emp_no        char(5)       NOT NULL,
    disp_code     char(3)       NOT NULL,
    note          varchar(80)   NULL,
    ifc_status    char(1)       NOT NULL CONSTRAINT CK_ifc_qc_st CHECK (ifc_status IN ('H','N','P','E')),
    err_text      varchar(200)  NULL,              -- set by the import service
    create_dt     datetime2(0)  NOT NULL CONSTRAINT DF_ifc_qc_cr DEFAULT SYSDATETIME(),
    CONSTRAINT UQ_ifc_qc_hdr UNIQUE (source_code, ext_ref)
);
GO
CREATE TABLE dbo.ifc_qc_dtl (
    ifc_id        int           NOT NULL CONSTRAINT FK_ifc_qc_dtl REFERENCES dbo.ifc_qc_hdr(ifc_id),
    line_no       smallint      NOT NULL,          -- 1, 2, 3 ... within ifc_id
    char_code     varchar(8)    NOT NULL,
    position_code char(3)       NOT NULL,          -- end + 2-digit fiber: A01, B12
    meas_value    decimal(7,2)  NOT NULL,
    uom           varchar(2)    NOT NULL,
    in_spec       char(1)       NOT NULL,          -- Y/N against the active qc_spec row
    CONSTRAINT PK_ifc_qc_dtl PRIMARY KEY (ifc_id, line_no)
);
GO

/* ---------- customization catalog and vendor procedures ------------------ */

CREATE TABLE dbo.cv_ud_catalog (
    entity        sysname       NOT NULL,          -- base table name, e.g. 'sn_master'
    column_name   sysname       NOT NULL,
    datatype      varchar(30)   NOT NULL,
    label         varchar(40)   NOT NULL,          -- caption on forms and reports
    CONSTRAINT PK_cv_ud_catalog PRIMARY KEY (entity, column_name)
);
GO
/* Signatures only; bodies are encrypted by Corvane.

   dbo.cv_add_ud_column      @entity sysname, @column_name sysname,
                             @datatype varchar(30), @label varchar(40)
   dbo.cv_register_source    @source_code char(4), @descr varchar(40)
   dbo.cv_next_batch         @source_code char(4), @batch_no int OUTPUT
*/
