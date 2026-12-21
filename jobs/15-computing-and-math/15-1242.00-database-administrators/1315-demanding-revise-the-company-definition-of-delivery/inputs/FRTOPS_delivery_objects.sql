/*=====================================================================================
  FRTOPS / EDW  -  objects that post, read or derive from shipment delivery data
  Server   : SCMF-SQLP02 (SQL Server 2022, compatibility level 150)
  Scripted : 2026-06-08 16:42 from source control, branch main, tag REL-2026.05
  Order    : tables, posting procedures, derivation procedures, warehouse load, views, jobs
  Objects with no reference to shipment or delivery columns are omitted from this script.
=====================================================================================*/
USE FRTOPS;
GO
/*------------------------------------------------------------------ TABLES ------------*/
CREATE TABLE dbo.TERMINAL (
    TERM_CD        char(3)       NOT NULL CONSTRAINT PK_TERMINAL PRIMARY KEY,
    TERM_NM        varchar(40)   NOT NULL,
    TERM_ST        char(2)       NOT NULL,
    TZ_NM          varchar(40)   NOT NULL,     -- IANA name, added CR-0871
    TERM_TYP       varchar(12)   NOT NULL
);
GO
CREATE TABLE dbo.SHIPMENT (
    PRO_NBR        char(9)       NOT NULL CONSTRAINT PK_SHIPMENT PRIMARY KEY,
    BOL_NBR        varchar(20)   NULL,
    CUST_NBR       char(5)       NOT NULL,
    ORIG_TERM      char(3)       NOT NULL REFERENCES dbo.TERMINAL(TERM_CD),
    DEST_TERM      char(3)       NOT NULL REFERENCES dbo.TERMINAL(TERM_CD),
    CONS_NM        varchar(40)   NULL,
    CONS_ST        char(2)       NULL,
    PCS            smallint      NOT NULL,
    WGT_LB         int           NOT NULL,
    PKUP_DT        date          NOT NULL,
    STD_SVC_DAYS   tinyint       NOT NULL,
    DUE_DT         date          NOT NULL,
    REQ_DLVRY_DT   date          NULL,
    EST_DLVRY_DTTM datetime2(0)  NULL,
    APPT_DT        date          NULL,
    APPT_TM        char(5)       NULL,
    APPT_RQST_BY   char(1)       NULL CONSTRAINT CK_SHIPMENT_APPT CHECK (APPT_RQST_BY IN ('C','S','T')),
    INTLN_FLG      char(1)       NOT NULL CONSTRAINT DF_SHIPMENT_INTLN DEFAULT 'N',
    INTLN_SCAC     char(4)       NULL,
    SVC_EXC_CD     char(2)       NULL,
    SHIP_STAT_CD   char(2)       NOT NULL CONSTRAINT DF_SHIPMENT_STAT DEFAULT 'IT',
    DLVRY_DTTM     datetime2(0)  NOT NULL CONSTRAINT DF_SHIPMENT_DLVRY DEFAULT '19000101',
    DOC_RET_DT     date          NULL,
    TOT_CHG        decimal(9,2)  NOT NULL
);
GO
CREATE INDEX IX_SHIPMENT_DUE ON dbo.SHIPMENT (DUE_DT, CUST_NBR) INCLUDE (DLVRY_DTTM, SHIP_STAT_CD);
GO
CREATE TABLE dbo.SHIPMENT_EVENT (
    PRO_NBR        char(9)       NOT NULL REFERENCES dbo.SHIPMENT(PRO_NBR),
    EVT_SEQ        smallint      NOT NULL,
    EVT_CD         char(2)       NOT NULL,
    EVT_RSN_CD     char(2)       NULL,
    EVT_DTTM       datetime2(0)  NOT NULL,
    EVT_TZ_CD      char(2)       NULL,          -- from AT707 on inbound 214 only
    SRC_SYS_CD     char(3)       NOT NULL,      -- HHL, DHM, TMS, EDI
    EVT_PCS        smallint      NULL,
    VOID_FLG       char(1)       NULL,
    RCVD_DTTM      datetime2(0)  NOT NULL CONSTRAINT DF_EVENT_RCVD DEFAULT SYSDATETIME(),
    CONSTRAINT PK_SHIPMENT_EVENT PRIMARY KEY (PRO_NBR, EVT_SEQ)
);
GO
CREATE TABLE dbo.POD (
    PRO_NBR        char(9)       NOT NULL CONSTRAINT PK_POD PRIMARY KEY,
    POD_RCVD_DT    date          NOT NULL,      -- date the image reached the document server
    POD_SIGN_NM    varchar(40)   NULL,
    IMG_ID         bigint        NOT NULL
);
GO
CREATE TABLE dbo.CLAIM (
    CLAIM_NBR      char(8)       NOT NULL CONSTRAINT PK_CLAIM PRIMARY KEY,
    PRO_NBR        char(9)       NOT NULL REFERENCES dbo.SHIPMENT(PRO_NBR),
    CLAIM_TYP_CD   char(1)       NOT NULL,
    RCVD_DT        date          NOT NULL,
    CLAIM_AMT      decimal(11,2) NOT NULL,
    FILE_BY_DT     date          NULL,
    CNCL_NOTICE_DT date          NULL,
    CLAIM_STAT_CD  char(2)       NOT NULL
);
GO
CREATE TABLE dbo.ACCESSORIAL_CHARGE (
    PRO_NBR        char(9)       NOT NULL,
    ACC_CD         char(3)       NOT NULL,
    DTN_MIN        int           NULL,
    STOR_BEG_DT    date          NULL,
    ACC_AMT        decimal(9,2)  NULL,
    CONSTRAINT PK_ACCESSORIAL PRIMARY KEY (PRO_NBR, ACC_CD)
);
GO
CREATE TABLE dbo.INTERLINE_SETTLEMENT (
    PRO_NBR        char(9)       NOT NULL CONSTRAINT PK_INTLN PRIMARY KEY,
    INTLN_SCAC     char(4)       NOT NULL,
    INTLN_AMT      decimal(9,2)  NOT NULL,
    SETL_DUE_DT    date          NULL,
    SETL_PD_DT     date          NULL
);
GO
CREATE TABLE dbo.REV_CUTOFF (
    PERIOD_END     date          NOT NULL,
    PRO_NBR        char(9)       NOT NULL,
    REV_STAT_CD    char(1)       NOT NULL,      -- C complete, T in transit
    REV_EARN_PCT   decimal(5,2)  NOT NULL,
    CONSTRAINT PK_REV_CUTOFF PRIMARY KEY (PERIOD_END, PRO_NBR)
);
GO
CREATE TABLE dbo.CONTRACT_REBATE (
    CUST_NBR       char(5)       NOT NULL,
    MEAS_MTH       date          NOT NULL,
    MEAS_PCT       decimal(4,1)  NULL,
    REBATE_AMT     decimal(11,2) NULL,
    CONSTRAINT PK_REBATE PRIMARY KEY (CUST_NBR, MEAS_MTH)
);
GO
CREATE TABLE dbo.CONTRACT_TIER (
    CUST_NBR       char(5)       NOT NULL,
    BELOW_PCT      decimal(4,1)  NOT NULL,
    CREDIT_PCT     decimal(4,2)  NOT NULL,
    CONSTRAINT PK_CONTRACT_TIER PRIMARY KEY (CUST_NBR, BELOW_PCT)
);
GO
CREATE TABLE dbo.TERM_SCORECARD (
    TERM_CD        char(3)       NOT NULL,
    MEAS_MTH       date          NOT NULL,
    OTD_PCT        decimal(4,1)  NULL,
    BONUS_ELIG_FLG char(1)       NULL,
    CONSTRAINT PK_TERM_SCORECARD PRIMARY KEY (TERM_CD, MEAS_MTH)
);
GO
/* Fleet and fuel objects carried in this script because the column name matches DLVRY */
CREATE TABLE dbo.EQUIPMENT (
    UNIT_NBR       char(6)       NOT NULL CONSTRAINT PK_EQUIPMENT PRIMARY KEY,
    UNIT_TYP_CD    char(2)       NOT NULL,
    VIN            char(17)      NOT NULL,
    DLVRY_DT       date          NULL,
    IN_SVC_DT      date          NULL,
    SOLD_DT        date          NULL
);
GO
CREATE TABLE dbo.FUEL_RECEIPT (
    RCPT_NBR       int           NOT NULL CONSTRAINT PK_FUEL PRIMARY KEY,
    TERM_CD        char(3)       NOT NULL,
    DLVRY_DT       date          NOT NULL,
    GROSS_GAL      decimal(8,1)  NOT NULL,
    NET_GAL_60F    decimal(8,1)  NOT NULL
);
GO
/*-------------------------------------------------------- POSTING PROCEDURES ----------*/
-- usp_HHL_CLEAR_STOP    legacy handheld (HHL). Called at stop clear. Unit clock, set at dispatch.
-- 2014-08-19 HH  original
-- 2019-02-05 KA  refusals and spotted trailers added to the list
CREATE OR ALTER PROCEDURE dbo.usp_HHL_CLEAR_STOP
    @pro char(9), @cd char(2), @rsn char(2), @evt datetime2(0), @pcs smallint
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @seq smallint = (SELECT ISNULL(MAX(EVT_SEQ),0)+1 FROM dbo.SHIPMENT_EVENT WITH (UPDLOCK, HOLDLOCK) WHERE PRO_NBR=@pro);
    INSERT dbo.SHIPMENT_EVENT (PRO_NBR,EVT_SEQ,EVT_CD,EVT_RSN_CD,EVT_DTTM,SRC_SYS_CD,EVT_PCS)
    VALUES (@pro,@seq,@cd,@rsn,@evt,'HHL',@pcs);

    IF @cd IN ('D1','S1','A7','J1')
        UPDATE dbo.SHIPMENT
           SET DLVRY_DTTM   = @evt,
               SHIP_STAT_CD = 'DL'
         WHERE PRO_NBR = @pro;
END
GO
-- usp_DHM_POST_EVENT    DockHand Mobile (DHM). One call per event message, see integration note IN-226.
-- 2026-02-11 KA  original
-- 2026-02-24 KA  guard added so resent messages do not overwrite the header
CREATE OR ALTER PROCEDURE dbo.usp_DHM_POST_EVENT
    @payload nvarchar(max)
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @pro char(9)  = JSON_VALUE(@payload,'$.pro'),
            @cd  char(2)  = JSON_VALUE(@payload,'$.status.code'),
            @rsn char(2)  = JSON_VALUE(@payload,'$.status.reason'),
            @pcs smallint = TRY_CONVERT(smallint, JSON_VALUE(@payload,'$.pieces')),
            @evt datetime2(0) = CONVERT(datetime2(0), LEFT(JSON_VALUE(@payload,'$.eventTime'),19));
    DECLARE @seq smallint = (SELECT ISNULL(MAX(EVT_SEQ),0)+1 FROM dbo.SHIPMENT_EVENT WITH (UPDLOCK, HOLDLOCK) WHERE PRO_NBR=@pro);

    INSERT dbo.SHIPMENT_EVENT (PRO_NBR,EVT_SEQ,EVT_CD,EVT_RSN_CD,EVT_DTTM,SRC_SYS_CD,EVT_PCS)
    VALUES (@pro,@seq,@cd,@rsn,@evt,'DHM',@pcs);

    UPDATE dbo.SHIPMENT
       SET DLVRY_DTTM   = @evt,
           SHIP_STAT_CD = 'DL'
     WHERE PRO_NBR = @pro
       AND DLVRY_DTTM = '19000101'
       AND @cd IN ('X1','D1','S1','A7','J1');
END
GO
-- usp_EDI214_IN         inbound 214 status from connecting carriers
-- 2017-05-30 KA  original.  CR-1187 (post connecting carrier status to header) deferred 2018-03, not scheduled
CREATE OR ALTER PROCEDURE dbo.usp_EDI214_IN
    @pro char(9), @at701 char(2), @at702 char(2), @at705 char(8), @at706 char(4), @at707 char(2), @pcs smallint
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @evt datetime2(0) = CONVERT(datetime2(0), STUFF(STUFF(@at705,7,0,'-'),5,0,'-') + ' ' + STUFF(@at706,3,0,':'));
    DECLARE @seq smallint = (SELECT ISNULL(MAX(EVT_SEQ),0)+1 FROM dbo.SHIPMENT_EVENT WITH (UPDLOCK, HOLDLOCK) WHERE PRO_NBR=@pro);
    INSERT dbo.SHIPMENT_EVENT (PRO_NBR,EVT_SEQ,EVT_CD,EVT_RSN_CD,EVT_DTTM,EVT_TZ_CD,SRC_SYS_CD,EVT_PCS)
    VALUES (@pro,@seq,@at701,@at702,@evt,@at707,'EDI',@pcs);
END
GO
-- usp_TMS_CORRECT_EVENT  OS&D desk correction: voids the wrong line, keys the right one (terminal wall clock)
-- 2016-11-02 KA
CREATE OR ALTER PROCEDURE dbo.usp_TMS_CORRECT_EVENT
    @pro char(9), @void_seq smallint, @cd char(2), @rsn char(2), @evt datetime2(0), @pcs smallint
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE dbo.SHIPMENT_EVENT SET VOID_FLG='Y' WHERE PRO_NBR=@pro AND EVT_SEQ=@void_seq;
    DECLARE @seq smallint = (SELECT MAX(EVT_SEQ)+1 FROM dbo.SHIPMENT_EVENT WHERE PRO_NBR=@pro);
    INSERT dbo.SHIPMENT_EVENT (PRO_NBR,EVT_SEQ,EVT_CD,EVT_RSN_CD,EVT_DTTM,SRC_SYS_CD,EVT_PCS)
    VALUES (@pro,@seq,@cd,@rsn,@evt,'TMS',@pcs);
END
GO
/*------------------------------------------------------ DERIVATION PROCEDURES ---------*/
-- usp_CALC_DUE_DATE      runs at pickup
CREATE OR ALTER PROCEDURE dbo.usp_CALC_DUE_DATE @pro char(9)
AS
    UPDATE s
       SET DUE_DT = (SELECT MIN(d.CAL_DT) FROM EDW.dbo.DIM_DATE d
                      WHERE d.BUS_DAY_NBR = p.BUS_DAY_NBR + s.STD_SVC_DAYS AND d.BUS_DAY_FLG='Y')
      FROM dbo.SHIPMENT s JOIN EDW.dbo.DIM_DATE p ON p.CAL_DT = s.PKUP_DT
     WHERE s.PRO_NBR = @pro;
GO
-- usp_CALC_DETENTION     nightly, for stops flagged by dispatch.  Free time per Item 500.
CREATE OR ALTER PROCEDURE dbo.usp_CALC_DETENTION @run date
AS
    UPDATE a
       SET DTN_MIN = DATEDIFF(MINUTE, s.DLVRY_DTTM, e.EVT_DTTM)
      FROM dbo.ACCESSORIAL_CHARGE a
      JOIN dbo.SHIPMENT s       ON s.PRO_NBR = a.PRO_NBR
      JOIN dbo.SHIPMENT_EVENT e ON e.PRO_NBR = s.PRO_NBR AND e.EVT_CD = 'CD' AND e.VOID_FLG IS NULL
     WHERE a.ACC_CD = 'DTN' AND CAST(e.EVT_DTTM AS date) = @run;
GO
-- usp_SET_STORAGE        freight on hand after refusal, Item 520
CREATE OR ALTER PROCEDURE dbo.usp_SET_STORAGE
AS
    UPDATE a
       SET STOR_BEG_DT = DATEADD(DAY, 1, CAST(s.DLVRY_DTTM AS date))
      FROM dbo.ACCESSORIAL_CHARGE a
      JOIN dbo.SHIPMENT s ON s.PRO_NBR = a.PRO_NBR
     WHERE a.ACC_CD = 'STO' AND s.SHIP_STAT_CD = 'OH' AND a.STOR_BEG_DT IS NULL;
GO
-- usp_INTLN_SETTLE       connecting carrier is paid 30 days from the day it takes the freight
CREATE OR ALTER PROCEDURE dbo.usp_INTLN_SETTLE
AS
    UPDATE i
       SET SETL_DUE_DT = DATEADD(DAY, 30, CAST(s.DLVRY_DTTM AS date))
      FROM dbo.INTERLINE_SETTLEMENT i
      JOIN dbo.SHIPMENT s ON s.PRO_NBR = i.PRO_NBR
     WHERE s.INTLN_FLG = 'Y' AND s.DLVRY_DTTM > '19000101' AND i.SETL_DUE_DT IS NULL;
GO
-- usp_CLAIM_OPEN         sets the two limits when a claim is registered; late claims route to declination queue
CREATE OR ALTER PROCEDURE dbo.usp_CLAIM_OPEN @claim char(8)
AS
BEGIN
    UPDATE c
       SET FILE_BY_DT     = DATEADD(MONTH, 9, CAST(s.DLVRY_DTTM AS date)),
           CNCL_NOTICE_DT = (SELECT MIN(n.CAL_DT) FROM EDW.dbo.DIM_DATE n JOIN EDW.dbo.DIM_DATE d ON d.CAL_DT = CAST(s.DLVRY_DTTM AS date)
                              WHERE n.BUS_DAY_NBR = d.BUS_DAY_NBR + 5 AND n.BUS_DAY_FLG='Y')
      FROM dbo.CLAIM c JOIN dbo.SHIPMENT s ON s.PRO_NBR = c.PRO_NBR
     WHERE c.CLAIM_NBR = @claim;
    UPDATE dbo.CLAIM SET CLAIM_STAT_CD = 'DQ' WHERE CLAIM_NBR = @claim AND RCVD_DT > FILE_BY_DT;
END
GO
-- usp_REV_CUTOFF         month-end, called by the close calendar on business day 2
CREATE OR ALTER PROCEDURE dbo.usp_REV_CUTOFF @PeriodEnd date
AS
    INSERT dbo.REV_CUTOFF (PERIOD_END, PRO_NBR, REV_STAT_CD, REV_EARN_PCT)
    SELECT @PeriodEnd, s.PRO_NBR,
           CASE WHEN s.DLVRY_DTTM = '19000101' OR CAST(s.DLVRY_DTTM AS date) > @PeriodEnd THEN 'T' ELSE 'C' END,
           CASE WHEN s.DLVRY_DTTM = '19000101' OR CAST(s.DLVRY_DTTM AS date) > @PeriodEnd
                THEN 100.0 * CASE WHEN x.ELAPSED >= s.STD_SVC_DAYS THEN s.STD_SVC_DAYS - 0.5 ELSE x.ELAPSED END / s.STD_SVC_DAYS
                ELSE 100.0 END
      FROM dbo.SHIPMENT s
     CROSS APPLY (SELECT e.BUS_DAY_NBR - p.BUS_DAY_NBR AS ELAPSED
                    FROM EDW.dbo.DIM_DATE e, EDW.dbo.DIM_DATE p WHERE e.CAL_DT=@PeriodEnd AND p.CAL_DT=s.PKUP_DT) x
     WHERE s.PKUP_DT <= @PeriodEnd AND s.SHIP_STAT_CD <> 'CA'
       AND NOT EXISTS (SELECT 1 FROM dbo.REV_CUTOFF r WHERE r.PRO_NBR=s.PRO_NBR AND r.REV_STAT_CD='C');
GO
-- usp_DOC_RETENTION      retention date for bill of lading and delivery receipt images
CREATE OR ALTER PROCEDURE dbo.usp_DOC_RETENTION
AS
    UPDATE dbo.SHIPMENT SET DOC_RET_DT = DATEADD(YEAR, 3, CAST(DLVRY_DTTM AS date))
     WHERE DOC_RET_DT IS NULL AND SHIP_STAT_CD = 'DL';
GO
/*------------------------------------------------------------------- VIEWS ------------*/
-- vw_SVC_OPS             Operations Service Report
CREATE OR ALTER VIEW dbo.vw_SVC_OPS
AS
SELECT s.CUST_NBR, s.DEST_TERM, s.DUE_DT, s.PRO_NBR,
       CASE WHEN CAST(s.DLVRY_DTTM AS date) <= s.DUE_DT THEN 1 ELSE 0 END AS OTD_CNT
  FROM dbo.SHIPMENT s;
GO
-- vw_SVC_ACCT            Account Service Review (customer facing)
CREATE OR ALTER VIEW dbo.vw_SVC_ACCT
AS
SELECT s.CUST_NBR, s.DUE_DT, s.PRO_NBR,
       CASE WHEN CAST(s.DLVRY_DTTM AS date) <= COALESCE(s.APPT_DT, s.DUE_DT) THEN 1 ELSE 0 END AS OTD_CNT
  FROM dbo.SHIPMENT s
 WHERE s.DLVRY_DTTM > '19000101'
   AND s.SHIP_STAT_CD <> 'CA'
   AND ISNULL(s.SVC_EXC_CD,'') = '';
GO
-- vw_PORTAL_TRACE        customer portal tracking line
CREATE OR ALTER VIEW dbo.vw_PORTAL_TRACE
AS
SELECT s.PRO_NBR,
       CASE s.SHIP_STAT_CD WHEN 'DL' THEN 'Delivered ' + CONVERT(varchar(16), s.DLVRY_DTTM, 120)
                           WHEN 'OH' THEN 'On hand at terminal'
                           WHEN 'CA' THEN 'Cancelled'
                           ELSE 'In transit, due ' + CONVERT(varchar(10), s.DUE_DT, 120) END AS TRACE_TXT
  FROM dbo.SHIPMENT s;
GO
-- usp_REBATE_CALC        contract service credits, monthly
CREATE OR ALTER PROCEDURE dbo.usp_REBATE_CALC @mth date
AS
    INSERT dbo.CONTRACT_REBATE (CUST_NBR, MEAS_MTH, MEAS_PCT, REBATE_AMT)
    SELECT v.CUST_NBR, @mth, v.PCT,
           v.CHG * (SELECT MAX(t.CREDIT_PCT) FROM dbo.CONTRACT_TIER t WHERE t.CUST_NBR=v.CUST_NBR AND v.PCT < t.BELOW_PCT) / 100.0
      FROM (SELECT a.CUST_NBR, CAST(100.0*SUM(a.OTD_CNT)/COUNT(*) AS decimal(4,1)) AS PCT,
                   (SELECT SUM(s.TOT_CHG) FROM dbo.SHIPMENT s WHERE s.CUST_NBR=a.CUST_NBR AND s.SHIP_STAT_CD<>'CA'
                       AND s.DUE_DT BETWEEN @mth AND EOMONTH(@mth)) AS CHG
              FROM dbo.vw_SVC_ACCT a WHERE a.DUE_DT BETWEEN @mth AND EOMONTH(@mth) GROUP BY a.CUST_NBR) v
     WHERE EXISTS (SELECT 1 FROM dbo.CONTRACT_TIER t WHERE t.CUST_NBR=v.CUST_NBR);
GO
-- usp_TERM_SCORECARD     terminal manager quarterly incentive reads BONUS_ELIG_FLG
CREATE OR ALTER PROCEDURE dbo.usp_TERM_SCORECARD @mth date
AS
    INSERT dbo.TERM_SCORECARD (TERM_CD, MEAS_MTH, OTD_PCT, BONUS_ELIG_FLG)
    SELECT DEST_TERM, @mth, CAST(100.0*SUM(OTD_CNT)/COUNT(*) AS decimal(4,1)),
           CASE WHEN 100.0*SUM(OTD_CNT)/COUNT(*) >= 92.0 THEN 'Y' ELSE 'N' END
      FROM dbo.vw_SVC_OPS WHERE DUE_DT BETWEEN @mth AND EOMONTH(@mth) GROUP BY DEST_TERM;
GO
-- usp_FUEL_VARIANCE      bulk tank receipts against stick readings
CREATE OR ALTER PROCEDURE dbo.usp_FUEL_VARIANCE @term char(3), @from date, @to date
AS
    SELECT TERM_CD, DLVRY_DT, SUM(NET_GAL_60F) AS NET_GAL
      FROM dbo.FUEL_RECEIPT WHERE TERM_CD=@term AND DLVRY_DT BETWEEN @from AND @to GROUP BY TERM_CD, DLVRY_DT;
GO
USE EDW;
GO
/*-------------------------------------------------------------- WAREHOUSE -------------*/
CREATE TABLE dbo.DIM_DATE (
    DATE_KEY       int  NOT NULL CONSTRAINT PK_DIM_DATE PRIMARY KEY,   -- yyyymmdd
    CAL_DT         date NOT NULL,
    BUS_DAY_FLG    char(1) NOT NULL,
    BUS_DAY_NBR    int  NOT NULL                                       -- running count; weekends and holidays carry the prior number
);
GO
CREATE TABLE dbo.FACT_SHIPMENT (
    PRO_NBR        char(9) NOT NULL CONSTRAINT PK_FACT_SHIPMENT PRIMARY KEY,
    CUST_NBR       char(5) NOT NULL,
    PKUP_DT_KEY    int NOT NULL,
    DUE_DT_KEY     int NOT NULL,
    DLVRY_DT_KEY   int NOT NULL,
    ACTL_TRNST_DAYS smallint NULL,
    SVC_VAR_DAYS   smallint NULL,
    POD_LAG_DAYS   smallint NULL,
    OTD_FLG        char(1) NOT NULL,
    TOT_CHG        decimal(9,2) NOT NULL
);
GO
-- usp_LOAD_FACT_SHIPMENT  nightly 03:15, full rebuild of trailing 400 days
CREATE OR ALTER PROCEDURE dbo.usp_LOAD_FACT_SHIPMENT
AS
BEGIN
    DELETE dbo.FACT_SHIPMENT WHERE PKUP_DT_KEY >= CONVERT(int, CONVERT(char(8), DATEADD(DAY,-400,GETDATE()), 112));
    INSERT dbo.FACT_SHIPMENT
    SELECT s.PRO_NBR, s.CUST_NBR, pk.DATE_KEY, du.DATE_KEY, dl.DATE_KEY,
           dl.BUS_DAY_NBR - pk.BUS_DAY_NBR,
           dl.BUS_DAY_NBR - du.BUS_DAY_NBR,
           DATEDIFF(DAY, dl.CAL_DT, p.POD_RCVD_DT),
           CASE WHEN p.POD_RCVD_DT > s.DUE_DT THEN 'N' ELSE 'Y' END,
           s.TOT_CHG
      FROM FRTOPS.dbo.SHIPMENT s
      JOIN dbo.DIM_DATE pk ON pk.CAL_DT = s.PKUP_DT
      JOIN dbo.DIM_DATE du ON du.CAL_DT = s.DUE_DT
      JOIN dbo.DIM_DATE dl ON dl.CAL_DT = CAST(s.DLVRY_DTTM AS date)      -- DIM_DATE holds a 1900-01-01 member
      LEFT JOIN FRTOPS.dbo.POD p ON p.PRO_NBR = s.PRO_NBR
     WHERE s.PKUP_DT >= DATEADD(DAY,-400,CAST(GETDATE() AS date));
END
GO
-- vw_EXEC_SVC             Executive Dashboard, service tile
CREATE OR ALTER VIEW dbo.vw_EXEC_SVC
AS
SELECT f.CUST_NBR, d.CAL_DT AS DUE_DT, f.PRO_NBR, CASE f.OTD_FLG WHEN 'Y' THEN 1 ELSE 0 END AS OTD_CNT
  FROM dbo.FACT_SHIPMENT f JOIN dbo.DIM_DATE d ON d.DATE_KEY = f.DUE_DT_KEY;
GO
USE FRTOPS;
GO
/*-------------------------------------------------------------------- JOBS ------------*/
-- SQL Agent job  FRTOPS - Event table purge      schedule: weekly, Sunday 02:00      last run 2026-06-07 OK
-- storage project SP-2024-11, approved K. Andrews.  No archive table.
CREATE OR ALTER PROCEDURE dbo.usp_PURGE_EVENT
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @cut date = DATEADD(DAY, -120, CAST(GETDATE() AS date)), @n int = 1;
    WHILE @n > 0
    BEGIN
        DELETE TOP (5000) FROM dbo.SHIPMENT_EVENT WHERE EVT_DTTM < @cut;
        SET @n = @@ROWCOUNT;
    END
END
GO
-- SQL Agent job  EDW - Load fact shipment         schedule: daily 03:15
-- SQL Agent job  FRTOPS - Detention and storage   schedule: daily 01:30
-- SQL Agent job  FRTOPS - Interline settlement    schedule: daily 01:45
-- SQL Agent job  FRTOPS - Document retention      schedule: weekly, Saturday 22:00
-- SQL Agent job  FRTOPS - Terminal scorecard      schedule: monthly, day 3 06:00
-- SQL Agent job  FRTOPS - Contract rebates        schedule: monthly, day 5 06:00
/* end of script */
