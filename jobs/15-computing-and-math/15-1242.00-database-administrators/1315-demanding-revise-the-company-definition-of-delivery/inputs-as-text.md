# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DG-03\_Data\_Dictionary\_Standard.docx

[Open the file](inputs/DG-03_Data_Dictionary_Standard.docx) · Word document, 38 KB

**Swan Creek Motor Freight, Inc.**

#### Standard DG-03: Maintaining the Enterprise Data Dictionary

*Approved by the Data Governance Council, 14 April 2025. Custodian: Database Administration.*

##### 1. Scope

This standard applies to every entry in the Enterprise Data Dictionary: business terms (BT) and data elements (DE).

##### 2. Entry fields

2.1 Every column on the Business Terms and Data Elements sheets is kept, in the same order. Extra worksheets may be added after the Change Log.

2.2 The Definition field holds no more than 350 characters, including spaces. The data portal cuts off anything longer. Calculation rules and source columns go in Source or Derivation, which has no limit. For a business term, they go in the entry for the related data element.

2.3 Physical Name gives database, schema, table and column. An element that has been defined but not yet built is entered as "Not yet built".

##### 3. Entry numbers

3.1 A new entry takes the next unused number in its subject area. Numbers are never used again.

3.2 An entry is not deleted. It is given the status Retired.

##### 4. Versions

4.1 A change that alters what an entry means, or which values it can hold, takes the next whole version, for example from 1.2 to 2.0.

4.2 A change of wording that leaves the meaning as it was takes the next decimal, for example from 1.2 to 1.3.

4.3 A new entry begins at 1.0. Entries that have not changed are carried forward exactly as they stand.

##### 5. Status

| Status     | Use                                                                                      |
|------------|------------------------------------------------------------------------------------------|
| Proposed   | Submitted to the Council and not yet adopted                                             |
| Active     | Adopted and in force                                                                     |
| Deprecated | Still present in a database, but not to be used for new work. Notes name the replacement |
| Retired    | No longer present or no longer used                                                      |

##### 6. Change Log

6.1 The Change Log has one line for each entry that is new or changed. The line gives the issue, effective date, entry, old and new versions, the change and the authority.

6.2 The Change column says what is different. "Updated" is not enough.

##### 7. Issues

7.1 A new issue of the dictionary is a complete workbook. It replaces the one before.

7.2 An issue that changes the meaning of any entry takes the next whole issue number.

## Department\_Statements\_DGC\_2026-06-09.docx

[Open the file](inputs/Department_Statements_DGC_2026-06-09.docx) · Word document, 38 KB

**Swan Creek Motor Freight, Inc.**

#### Data Governance Council, 9 June 2026: Department statements on item 4, Delivery Date

*Received before the meeting and circulated with the agenda. Compiled by Rebecca Hawkins, Secretary.*

##### Operations. Omar Mills, Vice President

Our terminals deliver when the truck reaches the dock. What happens after that is the consignee’s affair. If a consignee keeps a driver waiting until the next morning, that is not a late delivery, and no terminal should carry it as one. I ask the Council to define Delivery Date as the date of arrival at the consignee. On-time performance then follows from it directly: Delivery Date on or before Due Date. One date and one test would be a great improvement.

##### Claims and OS&D. Amanda Pruitt, Director

Claims works from the signed delivery receipt. The claim system fills in the file-by date by itself, and my examiners rely on it when they decline a claim as out of time. We declined 11 claims on that ground in the first five months of this year. Four of them were on freight to Tennessee and Iowa. I have not been able to explain why our date and the claimant’s differ on those four.

##### Revenue Accounting. Carl Martin, Director

FA-212 was reviewed by the auditors in January and will not be reopened this year. The close needs to know which shipments the consignee had received by midnight on the last day of the month. In the first-quarter sample, 3 of 40 shipments marked complete had not been received by the consignee at quarter end. We adjusted for the three and took no further action.

##### National Accounts. Austin Marquez, Director

Customers see a delivered time on the portal, and the Account Service Review is built on the same field. Two customers have asked since March why the portal shows deliveries late at night or in the early hours. I would prefer a definition that does not move the percentages we have already sent out. Any change to those figures needs an explanation that I can give a customer in a paragraph.

##### Linehaul and Interline. Homer Howell, Director

We pay connecting carriers 30 days from the day they take the freight from us. The settlement date is calculated from Delivery Date and has been right for years. I ask that nothing be done to change it.

##### Information Services. Kai Andrews, Applications Manager

We can keep the change small. Once the Council has settled the wording, I can run one update before 1 July that resets DLVRY_DTTM from the event table, and change the two posting procedures to match. The column keeps its name and the reports keep their code. Nothing downstream would need to be touched.

##### General Counsel. Robert Morrison

The Rules Tariff and the customer agreements say what they say. The dictionary should be brought into agreement with them. They will not be amended to agree with the dictionary.

## FA-212\_Revenue\_Recognition.docx

[Open the file](inputs/FA-212_Revenue_Recognition.docx) · Word document, 38 KB

**Swan Creek Motor Freight, Inc.**

#### Finance and Accounting Policy FA-212: Freight revenue at period end

*Owner: Carl Martin, Director of Revenue Accounting. Revision 5, effective 1 January 2026. Replaces revision 4.*

##### 1. Purpose

This policy sets out how the Company recognizes freight revenue on shipments that are between pickup and delivery when an accounting month closes.

##### 2. Principle

2.1 The Company earns freight revenue over the time it takes to move a shipment from the shipper to the consignee.

2.2 The Company’s obligation to the customer is complete when the consignee receives the freight. No revenue is left to be earned after that point.

2.3 On a joint-line shipment the Company contracts with the customer for the whole movement and is the principal. It records the through charge as revenue and the connecting carrier’s division as purchased transportation.

##### 3. Shipments not delivered at period end

3.1 A shipment picked up on or before the last day of the month, and not delivered by that day, is in transit.

3.2 Revenue earned on a shipment in transit is Total Charges multiplied by business days elapsed since pickup, divided by Standard Service Days. If the elapsed days equal or exceed the standard, the calculation uses the standard less one half day.

3.3 Freight refused by the consignee and held by the Company stays in transit until it is delivered or the shipper gives instructions for its disposal.

| Standard days | Elapsed at month end | Earned       |
|---------------|----------------------|--------------|
| 2             | 1                    | 50.0 percent |
| 3             | 2                    | 66.7 percent |
| 2             | 2 or more            | 75.0 percent |
| 1             | 1 or more            | 50.0 percent |

##### 4. Source of the dates

4.1 The month-end close reads REV_STAT_CD and REV_EARN_PCT from the cut-off table on business day 2.

4.2 Revenue Accounting samples 40 shipments each quarter against delivery receipts.

##### 5. Corrections

5.1 An error in a closed month is corrected in the current month if its effect on revenue, for the whole Company, is under \$25,000. A larger error goes to the Controller before any entry is made.

5.2 The auditors receive a list of corrections each quarter.

## FRTOPS\_delivery\_objects.sql

[Open the file](inputs/FRTOPS_delivery_objects.sql) · SQL code, 19 KB

```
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
```

## FW\_DockHand\_rollout\_dates\_and\_message.eml

[Open the file](inputs/FW_DockHand_rollout_dates_and_message.eml) · email, 4 KB

```
From: Kai Andrews <kandrews@swancreekfreight.com>
To: Marcus Lynch <mlynch@swancreekfreight.com>
Cc: Rebecca Hawkins <rhawkins@swancreekfreight.com>
Date: Tue, 09 Jun 2026 16:20:00 -0400
Subject: FW: DockHand Mobile rollout - dates by terminal and event message (IN-226)

Marcus,

As asked at this afternoon's meeting, the rollout notice is below. The dates have held. Columbus and Milwaukee went over on 11 May and Youngstown and Erie on 18 May as planned. Grand Rapids and Saginaw are next, on 15 June.

Kai Andrews
Applications Manager, Information Services


-----Original Message-----
From: Kai Andrews
Sent: Wednesday, February 25, 2026 9:12 AM
To: Terminal Managers; IS Operations; OS&D Desk
Subject: DockHand Mobile rollout - dates by terminal and event message (IN-226)

All,

DockHand Mobile replaces the legacy handhelds terminal by terminal. Each terminal changes over at the start of the business day shown. Legacy units are collected that morning and do not run alongside.

  Mon 02 Mar 2026    TOL, DTW
  Mon 16 Mar 2026    CLE, FWA, LIM
  Mon 06 Apr 2026    IND, DAY, SBN
  Mon 20 Apr 2026    CHI, RFD
  Mon 11 May 2026    CMH, MKE
  Mon 18 May 2026    YNG, ERI
  Mon 15 Jun 2026    GRR, MBS
  Mon 29 Jun 2026    CVG, SDF
  Mon 13 Jul 2026    EVV, PIA

For drivers: the new unit records arrival when the vehicle enters the delivery address, so drivers no longer key it. They still clear the stop, take the signature and count the pieces.

For IS Operations: each event reaches us as one message. A sample is attached. Times come through in ISO 8601. The message is posted by usp_DHM_POST_EVENT. A unit that is out of coverage stores its messages and sends them when it reconnects, and it may send the same message twice.

The OS&D desk continues to correct events on the dock system, as now.

Kai

[Attachments: IN-226_sample_messages.json]
```

## May\_2026\_Service\_Report.pdf

[Open the file](inputs/May_2026_Service_Report.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Information Services, Reporting. Issued 10 June 2026
Page 1
Service Report, May 2026
National accounts. Shipments with a Due Date from 1 to 31 May 2026. Restruck from data as of 5:00 a.m., 10
June 2026.
1. Operations Service Report
Percent of shipments on time. Source: vw_SVC_OPS.
Account
Number
Shipments
On time
Percent
Buckeye Lakes Hardware Supply
10417
905
784
86.6
Northfield Paint & Coatings
10622
655
562
85.8
Huron Tile Distributors
11038
548
460
83.9
Great Miami Appliance Parts
11894
612
544
88.9
Lakeshore Office Interiors
12250
476
403
84.7
Wabash Valley Seed & Supply
13307
591
508
86.0
Cuyahoga Fastener Corporation
14115
830
733
88.3
All seven accounts
4,617
3,994
86.5
2. Account Service Review
Percent of shipments on time, as sent to customers. Source: vw_SVC_ACCT.
Account
Number
Shipments
On time
Percent
Buckeye Lakes Hardware Supply
10417
885
814
92.0
Northfield Paint & Coatings
10622
638
585
91.7
Huron Tile Distributors
11038
533
484
90.8
Great Miami Appliance Parts
11894
592
552
93.2
Lakeshore Office Interiors
12250
462
419
90.7
Wabash Valley Seed & Supply
13307
569
519
91.2
Cuyahoga Fastener Corporation
14115
808
776
96.0
All seven accounts
4,487
4,149
92.5
3. Executive Dashboard, service tile
Percent of shipments on time. Source: vw_EXEC_SVC.
Account
Number
Shipments
On time
Percent
Buckeye Lakes Hardware Supply
10417
905
687
75.9
Northfield Paint & Coatings
10622
655
505
77.1
Huron Tile Distributors
11038
548
422
77.0
Great Miami Appliance Parts
11894
612
468
76.5
Lakeshore Office Interiors
12250
476
368
77.3
Wabash Valley Seed & Supply
13307
591
465
78.7
Cuyahoga Fastener Corporation
14115
830
606
73.0
All seven accounts
4,617
3,521
76.3

--- page 2 of 2 ---
Information Services, Reporting. Issued 10 June 2026
Page 2
4. Operations measure by destination terminal
Seven national accounts only. The terminal scorecard for incentive purposes covers all customers and is
issued separately.
Destination terminal
Shipments
On time
Percent
CHI
644
558
86.6
CLE
579
508
87.7
CMH
459
386
84.1
DTW
561
485
86.5
EVV
247
218
88.3
FWA
333
285
85.6
GRR
258
220
85.3
IND
567
500
88.2
MKE
374
328
87.7
TOL
595
506
85.0
```

## National\_Accounts\_Service\_Schedules.pdf

[Open the file](inputs/National_Accounts_Service_Schedules.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
National Accounts contract file. Extracts of Schedule C
Page 1
Swan Creek Motor Freight, Inc.
National Accounts Department. Service schedules that differ from Rules Tariff Item 140. Copied from the
contract file on 4 June 2026. The other four accounts in the May service report ship under the tariff.
CUYAHOGA FASTENER CORPORATION
Transportation Agreement NA-24-0117, effective 1 October 2024
Schedule C, Service
C-1. Delivery Date. In this Schedule, "Delivery Date" means the date on which the consignee or its agent signs
the delivery receipt for the shipment. Where a shipment is delivered in parts, it is the date of the last receipt. For
a joint-line shipment, it is the date on the receipt obtained by the delivering carrier.
C-2. Measure. For each calendar month, the on-time percentage is the number of shipments with a Due Date in
the month whose Delivery Date is no later than the Due Date, divided by the number of all shipments with a Due
Date in the month. Cancelled shipments are left out of both numbers. Joint-line shipments are included. Where
the Shipper or the consignee has asked for an appointment later than the Due Date, the appointment date is taken
as the Due Date. The percentage is rounded to one decimal place.
C-3. Service credit. If the on-time percentage for a month is below 95.0, the Carrier will credit the Shipper with
2.0 percent of the freight charges on all shipments with a Due Date in the month. If it is below 92.0, the credit is
4.0 percent in place of 2.0 percent.
C-4. Calculation and payment. The Carrier calculates the percentage and issues any credit within 45 days after
the end of the month, without waiting for a request from the Shipper.
C-5. Records. The Shipper may inspect the delivery receipts and the Carrier's calculation for any month in the
preceding 12 months.

--- page 2 of 2 ---
National Accounts contract file. Extracts of Schedule C
Page 2
BUCKEYE LAKES HARDWARE SUPPLY
Transportation Agreement NA-25-0063, effective 1 May 2025
Schedule C, Service
C-1. Measure. The Carrier's on-time percentage is the figure shown in the Carrier's monthly Account Service
Review. It is calculated on the definitions in the Carrier's Enterprise Data Dictionary as they stand at the
effective date of this Agreement.
C-2. Change of definition. The Carrier will give the Shipper 60 days' written notice of any change to those
definitions, or to the method by which the figure is produced. For this Schedule, the change takes effect on the
first day of the calendar month after the notice period ends. Until then the Carrier will report on the existing
basis.
C-3. Volume commitment. The Shipper's commitment to tender 10,000 shipments in each contract year is
suspended if the on-time percentage is below 90.0 in two consecutive months, and resumes when it is 90.0 or
above.
C-4. Review. The parties meet each quarter to review the figures.
LAKESHORE OFFICE INTERIORS
Transportation Agreement NA-25-0042, effective 3 March 2025
Schedule C, Service
C-1. Appointments. The Shipper's consignees receive by appointment. The Carrier will record the appointment
date and time for each shipment.
C-2. Measure. A shipment is on time when the Carrier's vehicle arrives at the consignee's address no more than
30 minutes before and no more than 30 minutes after the appointment time. The time taken to unload is not
counted.
C-3. Reporting. The Carrier will supply the appointment time and the arrival time of each shipment with its
quarterly review.
C-4. Remedy. If fewer than 85.0 percent of shipments in a quarter are on time, the Carrier will give the Shipper
a written plan for improvement within 20 business days.
```

## SCMF\_100-R\_Rules\_Tariff.pdf

[Open the file](inputs/SCMF_100-R_Rules_Tariff.pdf) · PDF, 9 KB

```
--- page 1 of 4 ---
SCMF 100-R. Effective 5 January 2026
Page 1
SWAN CREEK MOTOR FREIGHT, INC.
1840 Detroit Avenue, Toledo, Ohio 43606
RULES TARIFF SCMF 100-R
Naming rules, regulations and accessorial charges
Issued 12 December 2025. Effective 5 January 2026. Cancels SCMF 100-Q.
SECTION 1. APPLICATION
ITEM 100. Application
This tariff applies to less-than-truckload shipments moving under a bill of lading issued by Swan Creek Motor
Freight, Inc., between points in Illinois, Indiana, Kentucky, Michigan, Ohio, Pennsylvania and Wisconsin, and
to joint-line shipments under Item 600.
Where a written agreement between the Company and a customer differs from this tariff, the agreement governs
the matters it covers.
ITEM 105. Governing publications
This tariff is governed by the National Motor Freight Classification and by the terms of the Uniform Straight
Bill of Lading, except where an item below provides otherwise.
ITEM 110. Business days
A business day is any day other than a Saturday, a Sunday or one of these holidays: New Year's Day, Memorial
Day, Independence Day, Labor Day, Thanksgiving Day and Christmas Day. A holiday that falls on a Saturday is
kept on the Friday before. A holiday that falls on a Sunday is kept on the Monday after.
ITEM 120. Pickup
The Company receives freight when its driver signs the bill of lading. Freight received after 6:00 p.m. is treated
as received on the next business day.
The shipper loads, counts and secures freight tendered on sealed trailers. The Company notes "shipper's load and
count" on the bill of lading for those shipments.
SECTION 2. DELIVERY AND SERVICE
ITEM 130. Delivery
1. The Company makes delivery when it has surrendered the freight to the consignee or the consignee's agent at
the address on the bill of lading. Surrender is complete when unloading is finished and the consignee or agent
has signed the delivery receipt.
2. Arrival of the vehicle, a call for a dock door and a wait for unloading are not delivery.
3. The Company delivers to the nearest accessible dock, door or curb. Service beyond that point is charged
under Item 545.

--- page 2 of 4 ---
SCMF 100-R. Effective 5 January 2026
Page 2
ITEM 132. Shipments delivered in parts
Where the freight on one bill of lading is delivered in more than one part, delivery is made when the last part
delivered is surrendered to the consignee. A shortage noted on the delivery receipt does not postpone delivery of
the freight that was received.
ITEM 134. Spotted trailers
At the consignee's request the Company may leave a loaded trailer at the consignee's premises for unloading by
the consignee. The consignee signs the delivery receipt when the trailer is spotted, and delivery is made at that
time. The consignee's later notice that the trailer is empty is a request for collection of the trailer.
ITEM 136. Delivery receipts
The consignee notes any visible shortage or damage on the delivery receipt before signing. The Company keeps
an image of each receipt and supplies a copy on request.
ITEM 140. Service standard
1. The Company measures its service by the day on which it first tenders a shipment at the consignee's address.
A shipment meets the standard when that day is no later than the Due Date.
2. A tender that the Company cannot complete for a cause within its own control does not count as a tender
under this item.
3. A shipment delivered in parts meets the standard when the last part is tendered no later than the Due Date.
4. Where the shipper or the consignee asks for an appointment later than the Due Date, the appointment date
stands in place of the Due Date. An appointment that the Company sets for its own convenience does not change
the Due Date.
5. The standard does not apply to joint-line shipments.
ITEM 142. Due Date
The Due Date is the Pickup Date plus the published service days between the two points, counted in business
days. The published service days appear in the Company's routing guide. They are a standard of service and not
a guarantee.
ITEM 145. Appointments
A consignee that receives by appointment gives the Company a date and time within two business days of the
first request. The Company records who asked for the appointment.
ITEM 150. Refused and undelivered freight
1. Freight that the consignee refuses, or that cannot be delivered for want of a correct address or an open dock,
remains in the Company's possession. The Company returns it to the nearest terminal and asks the shipper for
instructions within one business day.
2. If the consignee later accepts the freight, the charge in Item 535 applies. If the shipper asks for its return, the
return moves as a new shipment.
ITEM 160. Reconsignment
A request to change the consignee or the address must be in writing. The Company will make a reasonable effort
to act on it. The charge is $88.00 per shipment, plus any added linehaul.

--- page 3 of 4 ---
SCMF 100-R. Effective 5 January 2026
Page 3
SECTION 3. CLAIMS
ITEM 300. Claims for loss or damage
1. A claim must be in writing, must identify the shipment and must demand a stated amount. It must be filed
within nine months after delivery of the property. Where the property has not been delivered, the claim must be
filed within nine months after a reasonable time for delivery has passed.
2. The Company acknowledges a claim within 30 days and pays, declines or makes a firm offer within 120 days
of receipt.
ITEM 310. Concealed loss or damage
Loss or damage that was not noted on the delivery receipt must be reported to the Company within five business
days after delivery. The consignee keeps the freight and its packaging for inspection.
ITEM 320. Limit of liability
Unless the shipper declares a higher value on the bill of lading, the Company's liability is limited to the released
value for the class of freight, and in no case exceeds $25.00 per pound of the lost or damaged pieces, or
$100,000 per shipment.
SECTION 4. ACCESSORIAL SERVICES
ITEM 500. Detention
1. Free time is 30 minutes for shipments under 5,000 pounds and 60 minutes for heavier shipments.
2. Time is counted from the arrival of the vehicle at the premises until the vehicle is released. Time beyond free
time is charged at $24.00 for each 15 minutes or part of 15 minutes.
ITEM 520. Storage
Storage is charged on freight held under Item 150, beginning on the day after the consignee refuses it. The
charge is $2.60 per 100 pounds per day, with a minimum of $41.00 per shipment per day.
ITEM 530. Appointment
The charge to arrange an appointment at the request of the shipper or consignee is $34.00 per shipment.
ITEM 535. Redelivery
Where a tender fails through no fault of the Company, each further tender is charged at $9.75 per 100 pounds,
with a minimum of $96.00.
ITEM 540. Liftgate
The charge for use of a liftgate is $92.00 for shipments up to 1,000 pounds and $7.10 per 100 pounds above that
weight.
ITEM 545. Inside delivery
The charge to place freight beyond the nearest door is $8.90 per 100 pounds, with a minimum of $78.00.
SECTION 5. JOINT-LINE SERVICE
ITEM 600. Joint-line shipments
1. To points in Arkansas, Iowa, Minnesota, Missouri and Tennessee, the Company moves freight in connection
with the carriers listed in its routing guide. The Company issues one bill of lading, at one through rate, from
origin to final destination.

--- page 4 of 4 ---
SCMF 100-R. Effective 5 January 2026
Page 4
2. Service days for these points are shown in the routing guide for information.
3. The delivering carrier obtains the signed delivery receipt and sends the Company its status by electronic
message.
SECTION 6. CHARGES AND PAYMENT
ITEM 700. Fuel surcharge
A fuel surcharge applies to linehaul charges. The percentage is taken from the table in force on the day of
pickup.
ITEM 800. Payment
Freight charges are due within 15 days of the date of the freight bill, unless the customer has agreed other credit
terms with the Company.
```

## SCMF\_Enterprise\_Data\_Dictionary\_v4.3.xlsx

[Open the file](inputs/SCMF_Enterprise_Data_Dictionary_v4.3.xlsx) · Excel workbook, 36 KB

**Sheet: About**

| Swan Creek Motor Freight, Inc. |   |
|---|---|
| Enterprise Data Dictionary |   |
| Issue | 4.3 |
| Issue date | 2026-03-27 |
| Custodian | Database Administration, Information Services |
| Authority | Data Governance Council, Standard DG-03 |
| Previous issue | 4.2, 2025-11-14 |
| Sheet | Contents |
| Business Terms | Company terms in common use across departments. BT numbers. |
| Data Elements | Columns of FRTOPS and EDW that carry those terms. DE numbers. |
| Code Sets | Permitted values for coded elements. CS numbers. |
| Change Log | Entries changed since issue 4.0. |
| Definitions print on the data portal exactly as they appear here. |   |

**Sheet: Business Terms**

| Entry ID | Business Term | Definition | Steward | Related Entries | Version | Status | Last Revised |
|---|---|---|---|---|---|---|---|
| BT-005 | Accessorial Service | Service performed at the request of the shipper or consignee beyond pickup, linehaul and delivery. | Operations |   | 1.1 | Active | 2024-08-15 |
| BT-010 | Appointment | Agreement between the Company and a consignee on the date and time at which freight will be tendered. | Operations |   | 1.2 | Active | 2020-03-26 |
| BT-015 | Bill of Lading | Document issued at pickup that serves as receipt for the freight and contract of carriage. | General Counsel |   | 1.2 | Active | 2024-10-26 |
| BT-020 | Break-Bulk Terminal | Terminal at which freight is transferred between linehaul trailers. | Linehaul and Interline |   | 1.0 | Active | 2018-08-10 |
| BT-025 | Business Day | Day other than a Saturday, a Sunday or a holiday listed in the Rules Tariff. | Operations |   | 1.0 | Active | 2018-09-26 |
| BT-030 | Claim | Written demand for payment for loss of, damage to or delay of a shipment. | Claims and OS&amp;D |   | 2.0 | Active | 2017-10-13 |
| BT-035 | Concealed Damage | Damage not noted on the delivery receipt when the shipment is accepted. | Claims and OS&amp;D |   | 1.1 | Active | 2019-10-01 |
| BT-040 | Connecting Carrier | Motor carrier other than the Company that performs part of a joint-line movement. | Linehaul and Interline |   | 2.1 | Active | 2025-02-02 |
| BT-045 | Consignee | Party named on the bill of lading to receive the shipment. | Operations |   | 1.0 | Active | 2020-04-20 |
| BT-050 | Delivered Shipment | A shipment that has been delivered. | Operations |   | 1.0 | Active | 2024-06-15 |
| BT-055 | Delivery | The act of delivering a shipment. See Delivery Date. | Operations | BT-060 | 1.2 | Active | 2020-09-08 |
| BT-060 | Delivery Date | The date the shipment was delivered. | Operations | BT-075 | 1.0 | Active | 2014-09-02 |
| BT-065 | Delivery Receipt | Copy of the freight bill signed by the consignee on acceptance of the freight, with any exceptions noted. | Claims and OS&amp;D |   | 2.0 | Active | 2018-08-21 |
| BT-070 | Detention | Holding of a Company vehicle at a customer's premises beyond free time, counted from delivery. | Operations |   | 1.0 | Active | 2023-09-27 |
| BT-075 | Due Date | Last business day on which the Company may tender a shipment and meet its published service standard. | Operations |   | 1.0 | Active | 2021-06-25 |
| BT-080 | End-of-Line Terminal | Terminal that serves a local pickup and delivery area and does not transfer linehaul freight. | Linehaul and Interline |   | 1.0 | Active | 2024-05-01 |
| BT-085 | Freight Bill | Invoice for transportation charges on one shipment. | Revenue Accounting |   | 1.0 | Active | 2018-07-04 |
| BT-090 | Handling Unit | Pallet, skid, crate or loose piece moved as one unit. | Operations |   | 2.1 | Active | 2021-07-03 |
| BT-095 | Interline Shipment | Shipment delivered to a connecting carrier. | Linehaul and Interline |   | 1.0 | Active | 2017-04-07 |
| BT-100 | In-Transit Shipment | Shipment picked up and not yet delivered. | Revenue Accounting |   | 1.0 | Active | 2024-07-23 |
| BT-105 | National Account | Customer served under a Company-wide agreement managed by the National Accounts Department. | National Accounts |   | 1.1 | Active | 2023-02-19 |
| BT-110 | On-Time Delivery | Delivery made on or before the due date. | Operations; National Accounts | BT-060 | 1.1 | Active | 2016-02-18 |
| BT-115 | OS&amp;D | Overage, shortage and damage; the desk that investigates freight exceptions. | Claims and OS&amp;D |   | 1.0 | Active | 2021-06-01 |
| BT-120 | Pickup | Receipt of freight by the Company from the shipper against a signed bill of lading. | Operations |   | 1.1 | Active | 2018-03-08 |
| BT-125 | Proof of Delivery | Image of the signed delivery receipt. | Claims and OS&amp;D | BT-065 | 2.0 | Active | 2018-01-02 |
| BT-130 | Refusal | Act of a consignee in declining to accept a shipment that the Company tenders. | Operations |   | 1.1 | Active | 2024-03-22 |
| BT-135 | Shipment | Freight received from one shipper at one place and time for one consignee at one address, on one bill of lading. | Operations |   | 1.2 | Active | 2020-08-17 |
| BT-140 | Shipper | Party that tenders freight to the Company at origin. | Operations |   | 1.0 | Active | 2019-07-21 |
| BT-145 | Storage | Keeping of undelivered freight at a Company terminal, charged from the day after delivery is refused. | Operations |   | 1.1 | Active | 2018-07-14 |
| BT-150 | Tariff | Published rules and charges that apply to transportation by the Company. | General Counsel |   | 1.0 | Active | 2017-05-28 |
| BT-155 | Tender for Delivery | Arrival of the Company's vehicle at the consignee's address, with the freight, ready to unload. | Operations | BT-055 | 2.1 | Active | 2021-01-07 |
| BT-160 | Terminal | Company facility at which freight is received, transferred or dispatched. | Operations |   | 1.0 | Active | 2023-10-21 |
| BT-165 | Transit Time | Number of business days from pickup to delivery. | Operations | BT-120 | 1.2 | Active | 2018-01-05 |

**Sheet: Data Elements**

| Entry ID | Subject Area | Element Name | Physical Name | Definition | Data Type | Nulls Allowed | Valid Values | Source or Derivation | Steward | Related Entries | Version | Status | Last Revised | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DE-1002 | Shipment | PRO Number | FRTOPS.dbo.SHIPMENT.PRO\_NBR | Number the Company assigns to a shipment at pickup and prints on the freight bill. | char(9) | No | 9 digits | Assigned from PRO stock | Operations |   | 1.0 | Active | 2024-05-01 |   |
| DE-1004 | Shipment | Bill of Lading Number | FRTOPS.dbo.SHIPMENT.BOL\_NBR | Shipper's reference number shown on the bill of lading. | varchar(20) | Yes |   | Keyed from bill of lading | Operations |   | 2.1 | Active | 2022-05-13 |   |
| DE-1006 | Shipment | Shipment Customer | FRTOPS.dbo.SHIPMENT.CUST\_NBR | Customer account responsible for the freight charges on the shipment. | char(5) | No | Valid CUSTOMER.CUST\_NBR | Rating | Operations |   | 1.0 | Active | 2018-02-07 |   |
| DE-1008 | Shipment | Origin Terminal | FRTOPS.dbo.SHIPMENT.ORIG\_TERM | Company terminal that picks up the shipment from the shipper. | char(3) | No | Valid TERMINAL.TERM\_CD | Pickup manifest | Operations |   | 1.2 | Active | 2020-01-20 |   |
| DE-1010 | Shipment | Destination Terminal | FRTOPS.dbo.SHIPMENT.DEST\_TERM | Company terminal that delivers the shipment, or that passes it to a connecting carrier. | char(3) | No | Valid TERMINAL.TERM\_CD | Routing guide | Operations |   | 1.0 | Active | 2022-10-15 |   |
| DE-1012 | Shipment | Consignee Name | FRTOPS.dbo.SHIPMENT.CONS\_NM | Name of the party to whom the shipment is consigned on the bill of lading. | varchar(40) | Yes |   | Keyed from bill of lading | Operations |   | 1.0 | Active | 2024-10-05 |   |
| DE-1014 | Shipment | Consignee State | FRTOPS.dbo.SHIPMENT.CONS\_ST | State of the delivery address. | char(2) | Yes | USPS state code | Keyed from bill of lading | Operations |   | 2.1 | Active | 2025-11-14 |   |
| DE-1016 | Shipment | Pieces | FRTOPS.dbo.SHIPMENT.PCS | Number of handling units tendered by the shipper. | smallint | No | 1 to 9999 | Keyed at pickup | Operations |   | 1.0 | Active | 2021-04-27 |   |
| DE-1018 | Shipment | Shipment Weight | FRTOPS.dbo.SHIPMENT.WGT\_LB | Gross weight of the shipment in pounds, including packaging and pallets. | int | No | 1 to 45000 | Bill of lading or reweigh | Operations |   | 1.2 | Active | 2020-04-06 |   |
| DE-1020 | Shipment | Pickup Date | FRTOPS.dbo.SHIPMENT.PKUP\_DT | Date on which the Company receives the shipment from the shipper and signs the bill of lading. | date | No |   | Pickup manifest | Operations |   | 2.1 | Active | 2025-06-20 |   |
| DE-1022 | Shipment | Standard Service Days | FRTOPS.dbo.SHIPMENT.STD\_SVC\_DAYS | Published number of business days allowed to move a shipment between two points. | tinyint | No | 1 to 9 | Routing guide | Operations |   | 1.1 | Active | 2024-10-03 |   |
| DE-1024 | Shipment | Due Date | FRTOPS.dbo.SHIPMENT.DUE\_DT | Last business day on which the Company may tender the shipment and meet its published service standard. | date | No |   | usp\_CALC\_DUE\_DATE | Operations | BT-075 | 1.1 | Active | 2017-02-04 |   |
| DE-1026 | Shipment | Requested Delivery Date | FRTOPS.dbo.SHIPMENT.REQ\_DLVRY\_DT | Date by which the shipper asks, on the bill of lading, that the shipment be delivered. | date | Yes |   | Keyed from bill of lading | Operations |   | 1.0 | Active | 2024-05-08 |   |
| DE-1028 | Shipment | Estimated Delivery Date and Time | FRTOPS.dbo.SHIPMENT.EST\_DLVRY\_DTTM | Date and time the dispatcher forecasts for arrival at the consignee. | datetime2(0) | Yes |   | Route planner | Operations |   | 2.0 | Active | 2023-05-14 |   |
| DE-1030 | Shipment | Appointment Date | FRTOPS.dbo.SHIPMENT.APPT\_DT | Date agreed for delivery by appointment. | date | Yes |   | Appointment desk | Operations |   | 2.1 | Active | 2024-05-17 |   |
| DE-1032 | Shipment | Appointment Time | FRTOPS.dbo.SHIPMENT.APPT\_TM | Time of day agreed for delivery by appointment, at the consignee's address. | char(5) | Yes | hh:mm, 24 hour | Appointment desk | Operations |   | 2.1 | Active | 2025-06-20 |   |
| DE-1034 | Shipment | Appointment Requested By | FRTOPS.dbo.SHIPMENT.APPT\_RQST\_BY | Party that asked for the delivery appointment. | char(1) | Yes | C consignee, S shipper, T terminal | Appointment desk | Operations |   | 2.1 | Active | 2026-03-27 |   |
| DE-1036 | Shipment | Interline Flag | FRTOPS.dbo.SHIPMENT.INTLN\_FLG | Indicates that a connecting carrier performs part of the movement. | char(1) | No | Y, N | Routing guide | Operations |   | 1.1 | Active | 2025-06-20 |   |
| DE-1038 | Shipment | Connecting Carrier | FRTOPS.dbo.SHIPMENT.INTLN\_SCAC | Carrier code of the connecting carrier on a joint-line shipment. | char(4) | Yes | Valid CARRIER.SCAC | Routing guide | Operations |   | 2.0 | Active | 2017-02-09 |   |
| DE-1040 | Shipment | Service Exception Code | FRTOPS.dbo.SHIPMENT.SVC\_EXC\_CD | Party or cause to which dispatch attributes a service exception. | char(2) | Yes | CN, SH, WX | Keyed by dispatch | Operations |   | 1.1 | Active | 2024-04-02 |   |
| DE-1042 | Shipment | Shipment Status | FRTOPS.dbo.SHIPMENT.SHIP\_STAT\_CD | Current status of the shipment. | char(2) | No | IT in transit, DL delivered, OH on hand, CA cancelled | Posting procedures | Operations |   | 1.0 | Active | 2019-05-12 |   |
| DE-1044 | Shipment | Delivery Date | FRTOPS.dbo.SHIPMENT.DLVRY\_DTTM | The date the shipment was delivered. | datetime2(0) | No |   | Handheld | Operations | BT-060 | 1.1 | Active | 2021-06-14 | Type changed from date to datetime2(0), CR-0954, June 2021. |
| DE-1046 | Shipment | Document Retention Date | FRTOPS.dbo.SHIPMENT.DOC\_RET\_DT | Date after which the bill of lading and delivery receipt images may be destroyed. | date | Yes |   | usp\_DOC\_RETENTION | Operations |   | 1.0 | Active | 2024-06-22 |   |
| DE-1048 | Shipment | Total Charges | FRTOPS.dbo.SHIPMENT.TOT\_CHG | Linehaul, fuel surcharge and accessorial charges billed on the shipment, less discount, in US dollars. | decimal(9,2) | No |   | Rating | Operations |   | 2.0 | Active | 2024-10-05 |   |
| DE-1050 | Shipment | Freight Class | FRTOPS.dbo.SHIPMENT.FRT\_CLS\_CD | National Motor Freight Classification class at which the shipment is rated. | char(4) | No | 50 to 500 | Rating | Operations |   | 1.2 | Active | 2017-01-16 |   |
| DE-1052 | Shipment | Cube | FRTOPS.dbo.SHIPMENT.CUBE\_FT | Space the shipment occupies in a trailer, in cubic feet. | decimal(7,1) | Yes |   | Dimensioner | Operations |   | 1.0 | Active | 2021-01-01 |   |
| DE-1054 | Shipment | Hazardous Materials Flag | FRTOPS.dbo.SHIPMENT.HAZ\_FLG | Indicates that the shipment contains a material regulated under 49 CFR parts 171 to 180. | char(1) | No | Y, N | Bill of lading | Operations |   | 1.2 | Active | 2026-03-27 |   |
| DE-1056 | Shipment | Payment Terms Code | FRTOPS.dbo.SHIPMENT.PAY\_TERM\_CD | Party the bill of lading names to pay the freight charges. | char(1) | No | P prepaid, C collect, 3 third party | Bill of lading | Operations |   | 2.0 | Active | 2021-06-05 |   |
| DE-1102 | Shipment Event | Event PRO Number | FRTOPS.dbo.SHIPMENT\_EVENT.PRO\_NBR | PRO Number of the shipment to which the event belongs. | char(9) | No | Valid SHIPMENT.PRO\_NBR |   | Operations |   | 1.0 | Active | 2018-08-18 |   |
| DE-1104 | Shipment Event | Event Sequence | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_SEQ | Order in which events for a shipment were received. | smallint | No | 1 upward | Posting procedures | Operations |   | 1.0 | Active | 2017-03-26 |   |
| DE-1106 | Shipment Event | Event Code | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_CD | Type of shipment event, from the code set on sheet Code Sets. | char(2) | No | Code set CS-01 | Handheld, dock system, EDI 214 | Operations |   | 1.1 | Active | 2026-03-27 |   |
| DE-1108 | Shipment Event | Event Reason Code | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_RSN\_CD | Reason given for the event, from the code set on sheet Code Sets. | char(2) | Yes | Code set CS-02 | Handheld, dock system, EDI 214 | Operations |   | 1.1 | Active | 2018-07-26 |   |
| DE-1110 | Shipment Event | Event Date and Time | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_DTTM | Date and time of the event. | datetime2(0) | No |   | Source system | Operations |   | 1.0 | Active | 2024-10-01 |   |
| DE-1112 | Shipment Event | Event Time Code | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_TZ\_CD | Time zone qualifier received on an inbound 214 message. | char(2) | Yes | LT local time | EDI 214, AT707 | Operations |   | 1.2 | Active | 2023-07-19 | Blank on handheld and dock system events. |
| DE-1114 | Shipment Event | Event Source | FRTOPS.dbo.SHIPMENT\_EVENT.SRC\_SYS\_CD | System that supplied the event. | char(3) | No | HHL legacy handheld, DHM DockHand Mobile, TMS dock or OS&amp;D desk, EDI connecting carrier | Posting procedures | Operations |   | 1.0 | Active | 2018-02-03 |   |
| DE-1116 | Shipment Event | Event Pieces | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_PCS | Number of handling units covered by the event. | smallint | Yes |   | Handheld, EDI 214 | Operations |   | 2.0 | Active | 2018-05-14 |   |
| DE-1118 | Shipment Event | Event Void Flag | FRTOPS.dbo.SHIPMENT\_EVENT.VOID\_FLG | Indicates that the OS&amp;D desk has withdrawn the event as entered in error. | char(1) | Yes | Y or blank | usp\_TMS\_CORRECT\_EVENT | Operations |   | 1.2 | Active | 2025-11-14 |   |
| DE-1120 | Shipment Event | Event Received Date and Time | FRTOPS.dbo.SHIPMENT\_EVENT.RCVD\_DTTM | Date and time the database server in Toledo stored the event. | datetime2(0) | No |   | Server clock | Operations |   | 2.0 | Active | 2024-08-15 |   |
| DE-1202 | Proof of Delivery | POD Received Date | FRTOPS.dbo.POD.POD\_RCVD\_DT | Date on which the delivery receipt image reaches the document server. | date | No |   | Imaging | Claims and OS&amp;D | BT-125 | 2.1 | Active | 2025-02-17 |   |
| DE-1204 | Proof of Delivery | POD Signature Name | FRTOPS.dbo.POD.POD\_SIGN\_NM | Printed name of the person who signs the delivery receipt. | varchar(40) | Yes |   | Handheld or imaging | Claims and OS&amp;D |   | 2.1 | Active | 2025-01-10 |   |
| DE-1206 | Proof of Delivery | POD Image Identifier | FRTOPS.dbo.POD.IMG\_ID | Identifier of the delivery receipt image on the document server. | bigint | No |   | Imaging | Claims and OS&amp;D |   | 1.2 | Active | 2018-08-01 |   |
| DE-1208 | Proof of Delivery | POD Exception Text | FRTOPS.dbo.POD.POD\_EXC\_TXT | Shortage or damage wording written on the delivery receipt by the consignee. | varchar(200) | Yes |   | Imaging | Claims and OS&amp;D |   | 1.0 | Active | 2018-08-25 |   |
| DE-1210 | Proof of Delivery | POD Page Count | FRTOPS.dbo.POD.PG\_CNT | Number of pages in the delivery receipt image. | tinyint | No |   | Imaging | Claims and OS&amp;D |   | 1.2 | Active | 2024-05-01 |   |
| DE-1302 | Claims | Claim Number | FRTOPS.dbo.CLAIM.CLAIM\_NBR | Number the Company assigns to a cargo claim on receipt. | char(8) | No |   | Claims system | Claims and OS&amp;D |   | 1.0 | Active | 2021-03-22 |   |
| DE-1304 | Claims | Claim Type | FRTOPS.dbo.CLAIM.CLAIM\_TYP\_CD | Nature of the loss claimed. | char(1) | No | S shortage, D damage, C concealed damage, N non-delivery | Claims system | Claims and OS&amp;D |   | 1.2 | Active | 2020-09-06 |   |
| DE-1306 | Claims | Claim Received Date | FRTOPS.dbo.CLAIM.RCVD\_DT | Date on which the written claim reaches the Claims Department. | date | No |   | Claims system | Claims and OS&amp;D |   | 1.2 | Active | 2025-11-14 |   |
| DE-1308 | Claims | Claim Amount | FRTOPS.dbo.CLAIM.CLAIM\_AMT | Amount demanded by the claimant, in US dollars. | decimal(11,2) | No |   | Claim form | Claims and OS&amp;D |   | 1.0 | Active | 2022-07-22 |   |
| DE-1310 | Claims | Claim File-By Date | FRTOPS.dbo.CLAIM.FILE\_BY\_DT | Last date on which a written claim on the shipment may be filed. | date | Yes |   | usp\_CLAIM\_OPEN | Claims and OS&amp;D |   | 1.0 | Active | 2020-07-26 |   |
| DE-1312 | Claims | Concealed Damage Notice Date | FRTOPS.dbo.CLAIM.CNCL\_NOTICE\_DT | Last date on which concealed damage may be reported to the Company. | date | Yes |   | Claims calendar | Claims and OS&amp;D |   | 2.1 | Active | 2020-04-13 |   |
| DE-1314 | Claims | Claim Status | FRTOPS.dbo.CLAIM.CLAIM\_STAT\_CD | Current status of the claim. | char(2) | No | OP open, DQ declination queue, PD paid, DC declined, WD withdrawn | Claims system | Claims and OS&amp;D |   | 1.0 | Active | 2022-04-05 |   |
| DE-1316 | Claims | Claim Acknowledged Date | FRTOPS.dbo.CLAIM.ACK\_DT | Date on which the Company acknowledges receipt of the claim in writing. | date | Yes | Within 30 days of receipt | Claims system | Claims and OS&amp;D |   | 2.1 | Active | 2025-11-14 |   |
| DE-1318 | Claims | Claim Disposition Date | FRTOPS.dbo.CLAIM.DISP\_DT | Date on which the Company pays, declines or makes a firm offer on the claim. | date | Yes |   | Claims system | Claims and OS&amp;D |   | 2.1 | Active | 2017-02-09 |   |
| DE-1320 | Claims | Claim Paid Amount | FRTOPS.dbo.CLAIM.PAID\_AMT | Amount paid in settlement of the claim, in US dollars. | decimal(11,2) | Yes |   | Accounts payable | Claims and OS&amp;D |   | 2.1 | Active | 2019-02-15 |   |
| DE-1322 | Claims | Salvage Amount | FRTOPS.dbo.CLAIM.SALV\_AMT | Amount recovered by sale of damaged goods, in US dollars. | decimal(11,2) | Yes |   | Salvage desk | Claims and OS&amp;D |   | 1.1 | Active | 2021-04-27 |   |
| DE-1324 | Claims | Overage Report Number | FRTOPS.dbo.CLAIM.OVG\_NBR | Number of the report that records freight found without a matching shipment. | char(8) | Yes |   | OS&amp;D desk | Claims and OS&amp;D |   | 1.1 | Active | 2023-09-16 |   |
| DE-1326 | Claims | Inspection Date | FRTOPS.dbo.CLAIM.INSP\_DT | Date on which damaged goods are inspected. | date | Yes |   | OS&amp;D desk | Claims and OS&amp;D |   | 2.0 | Active | 2022-10-15 |   |
| DE-1328 | Claims | Claim Cause Code | FRTOPS.dbo.CLAIM.CAUSE\_CD | Cause assigned to the loss after investigation. | char(2) | Yes | 01 to 24 | Claims system | Claims and OS&amp;D |   | 1.0 | Active | 2018-01-09 |   |
| DE-1402 | Accessorial Charges | Accessorial Code | FRTOPS.dbo.ACCESSORIAL\_CHARGE.ACC\_CD | Type of service performed beyond pickup, linehaul and delivery. | char(3) | No | DTN, STO, LFT, INS, RES, APT, RDL | Rating | Operations |   | 2.1 | Active | 2017-05-19 |   |
| DE-1404 | Accessorial Charges | Detention Minutes | FRTOPS.dbo.ACCESSORIAL\_CHARGE.DTN\_MIN | Minutes the vehicle is held at the stop. | int | Yes |   | usp\_CALC\_DETENTION | Operations |   | 1.0 | Active | 2021-10-01 |   |

… (136 more rows in the original file)

**Sheet: Code Sets**

| Code Set | Code | Description | Responsible Party |
|---|---|---|---|
| CS-01 | AF | Carrier departed pickup location with shipment |   |
| CS-01 | X4 | Arrived at terminal location |   |
| CS-01 | P1 | Departed terminal location |   |
| CS-01 | X6 | En route to delivery location |   |
| CS-01 | X1 | Arrived at delivery location |   |
| CS-01 | AH | Attempted delivery |   |
| CS-01 | D1 | Completed unloading at delivery location |   |
| CS-01 | CD | Carrier departed delivery location |   |
| CS-01 | S1 | Trailer spotted at consignee's location |   |
| CS-01 | J1 | Delivered to connecting line |   |
| CS-01 | A7 | Refused by consignee |   |
| CS-01 | SD | Shipment delayed |   |
| CS-01 | CA | Shipment cancelled |   |
| CS-02 | NS | Normal status |   |
| CS-02 | AG | Consignee related | Consignee |
| CS-02 | AQ | Recipient unavailable, delivery delayed | Consignee |
| CS-02 | AI | Mechanical breakdown | Carrier |
| CS-02 | AL | Previous stop, route ran late | Carrier |
| CS-02 | AM | Shipper related | Shipper |
| CS-02 | AO | Weather or natural disaster | None |
| CS-02 | AF | Accident | Carrier |
| CS-02 | BG | Other |   |
| CS-03 | IT | In transit |   |
| CS-03 | DL | Delivered |   |
| CS-03 | OH | On hand at terminal |   |
| CS-03 | CA | Cancelled |   |
| CS-04 | CN | Consignee exception | Consignee |
| CS-04 | SH | Shipper exception | Shipper |
| CS-04 | WX | Weather | None |
| CS-05 | DTN | Detention |   |
| CS-05 | STO | Storage |   |
| CS-05 | LFT | Liftgate |   |
| CS-05 | INS | Inside delivery |   |
| CS-05 | RES | Residential |   |
| CS-05 | APT | Appointment |   |
| CS-05 | RDL | Redelivery |   |

**Sheet: Change Log**

| Issue | Effective Date | Entry ID | Entry Name | Old Version | New Version | Change | Authority |
|---|---|---|---|---|---|---|---|
| 4.1 | 2025-06-20 | DE-1020 | Pickup Date | 2.0 | 2.1 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1032 | Appointment Time | 2.0 | 2.1 | Valid values completed | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1036 | Interline Flag | 1.0 | 1.1 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1410 | Liftgate Flag | 2.0 | 2.1 | Wording clarified | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1510 | Interchange Point | 1.1 | 1.2 | Steward changed | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1604 | Invoice Date | 1.0 | 1.1 | Steward changed | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1802 | Customer Number | 1.0 | 1.1 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1810 | Last Ship Date | 2.0 | 2.1 | Steward changed | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1818 | EDI Enabled Flag | 1.1 | 1.2 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-2008 | Out-Gate Time | 1.1 | 1.2 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-2210 | In-Service Date | 1.0 | 1.1 | Wording clarified | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-2418 | Part Number | 1.0 | 1.1 | Source or derivation updated | DGC 2025-04 |
| 4.2 | 2025-11-14 | DE-1014 | Consignee State | 2.0 | 2.1 | Source or derivation updated | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1118 | Event Void Flag | 1.1 | 1.2 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1306 | Claim Received Date | 1.1 | 1.2 | Source or derivation updated | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1316 | Claim Acknowledged Date | 2.0 | 2.1 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1414 | Residential Flag | 1.1 | 1.2 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1418 | Accessorial Approval | 1.0 | 1.1 | Steward changed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1620 | Rebill Flag | 1.1 | 1.2 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1808 | Account Open Date | 1.0 | 1.1 | Source or derivation updated | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1814 | Credit Hold Flag | 1.0 | 1.1 | Steward changed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1904 | Terminal Name | 1.0 | 1.1 | Steward changed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-2206 | Vehicle Identification Number | 1.0 | 1.1 | Source or derivation updated | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-2618 | Date Key | 2.0 | 2.1 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-2620 | Business Day Flag | 1.0 | 1.1 | Wording clarified | DGC 2025-09 |
| 4.3 | 2026-03-27 | DE-1034 | Appointment Requested By | 2.0 | 2.1 | Valid values completed | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1054 | Hazardous Materials Flag | 1.1 | 1.2 | Valid values completed | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1106 | Event Code | 1.0 | 1.1 | Valid values completed | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1610 | Linehaul Charge | 2.0 | 2.1 | Unit of measure stated | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1614 | Discount Percent | 2.0 | 2.1 | Steward changed | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1902 | Terminal Code | 2.0 | 2.1 | Source or derivation updated | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-2010 | In-Gate Time | 2.0 | 2.1 | Wording clarified | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-2212 | Sold Date | 1.1 | 1.2 | Wording clarified | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-2512 | Drive Hours | 1.0 | 1.1 | Wording clarified | DGC 2026-02 |

## shipment\_event\_extract\_may2026.csv

[Open the file](inputs/shipment_event_extract_may2026.csv) · CSV table, 1.7 MB

| PRO\_NBR | EVT\_SEQ | EVT\_CD | EVT\_RSN\_CD | EVT\_DTTM | EVT\_TZ\_CD | SRC\_SYS\_CD | EVT\_PCS | VOID\_FLG | RCVD\_DTTM |
|---|---|---|---|---|---|---|---|---|---|
| 482016386 | 1 | AF | NS | 2026-04-27 15:48:24 |   | TMS | 1 |   | 2026-04-27 16:51:22 |
| 482016386 | 2 | X4 | NS | 2026-04-28 04:07:53 |   | TMS |   |   | 2026-04-28 05:11:36 |
| 482016386 | 3 | J1 | NS | 2026-04-30 13:56:23 |   | DHM | 1 |   | 2026-04-30 09:58:37 |
| 482016386 | 4 | D1 | NS | 2026-05-04 13:01:51 | LT | EDI | 1 |   | 2026-05-05 03:01:51 |
| 482016411 | 1 | AF | NS | 2026-04-29 16:52:43 |   | TMS | 12 |   | 2026-04-29 16:54:35 |
| 482016411 | 2 | X4 | NS | 2026-04-30 02:56:50 |   | TMS |   |   | 2026-04-30 02:59:53 |
| 482016411 | 3 | X6 | NS | 2026-05-01 06:14:37 |   | TMS |   |   | 2026-05-01 06:16:52 |
| 482016411 | 4 | X1 | NS | 2026-05-01 11:12:16 |   | DHM |   |   | 2026-05-01 07:15:59 |
| 482016411 | 5 | D1 | NS | 2026-05-01 12:16:37 |   | DHM | 12 |   | 2026-05-01 08:17:40 |
| 482016411 | 6 | CD | NS | 2026-05-01 12:25:17 |   | DHM |   |   | 2026-05-01 08:28:04 |
| 482016448 | 1 | AF | NS | 2026-04-28 17:28:21 |   | TMS | 2 |   | 2026-04-28 17:29:13 |
| 482016448 | 2 | X4 | NS | 2026-04-29 03:05:15 |   | TMS |   |   | 2026-04-29 03:08:05 |
| 482016448 | 3 | X1 | NS | 2026-05-01 21:58:38 |   | HHL |   |   | 2026-05-01 22:01:30 |
| 482016448 | 4 | D1 | NS | 2026-05-01 22:16:52 |   | HHL | 2 |   | 2026-05-01 22:17:34 |
| 482016448 | 5 | CD | NS | 2026-05-01 22:26:50 |   | HHL |   |   | 2026-05-01 22:27:59 |
| 482016448 | 6 | X6 | NS | 2026-05-01 18:05:10 |   | TMS |   |   | 2026-05-02 05:01:57 |
| 482016464 | 1 | AF | NS | 2026-04-28 17:24:46 |   | TMS | 4 |   | 2026-04-28 17:26:38 |
| 482016464 | 2 | X4 | NS | 2026-04-29 03:04:31 |   | TMS |   |   | 2026-04-29 03:06:40 |
| 482016464 | 3 | X6 | NS | 2026-05-01 17:28:52 |   | TMS |   |   | 2026-05-01 17:31:23 |
| 482016464 | 4 | X1 | NS | 2026-05-02 01:20:48 |   | DHM |   |   | 2026-05-01 21:24:12 |
| 482016464 | 5 | D1 | NS | 2026-05-02 01:35:34 |   | DHM | 4 |   | 2026-05-01 21:38:29 |
| 482016464 | 6 | CD | NS | 2026-05-02 01:43:16 |   | DHM |   |   | 2026-05-01 21:46:58 |
| 482016481 | 1 | AF | NS | 2026-04-28 14:58:24 |   | TMS | 12 |   | 2026-04-28 16:02:06 |
| 482016481 | 2 | X4 | NS | 2026-04-29 03:26:36 |   | TMS |   |   | 2026-04-29 04:29:58 |
| 482016481 | 3 | J1 | NS | 2026-04-29 17:21:10 |   | HHL | 12 |   | 2026-04-29 18:21:54 |
| 482016481 | 4 | D1 | NS | 2026-05-01 15:33:27 | LT | EDI | 12 |   | 2026-05-01 18:26:27 |
| 482016495 | 1 | AF | NS | 2026-04-30 14:53:39 |   | TMS | 12 |   | 2026-04-30 14:56:41 |
| 482016495 | 2 | X4 | NS | 2026-05-01 02:17:25 |   | TMS |   |   | 2026-05-01 02:19:38 |
| 482016495 | 3 | X6 | NS | 2026-05-01 06:10:38 |   | TMS |   |   | 2026-05-01 06:11:40 |
| 482016495 | 4 | X1 | NS | 2026-05-01 18:07:25 |   | DHM |   |   | 2026-05-01 14:11:11 |
| 482016495 | 5 | D1 | NS | 2026-05-01 18:59:36 |   | DHM | 12 |   | 2026-05-01 15:02:46 |
| 482016495 | 6 | CD | NS | 2026-05-01 19:06:16 |   | DHM |   |   | 2026-05-01 15:06:54 |
| 482016510 | 1 | AF | NS | 2026-04-30 17:52:17 |   | TMS | 4 |   | 2026-04-30 18:53:58 |
| 482016510 | 2 | X4 | NS | 2026-05-01 02:13:40 |   | TMS |   |   | 2026-05-01 03:15:41 |
| 482016510 | 3 | X6 | NS | 2026-05-01 06:41:42 |   | TMS |   |   | 2026-05-01 07:42:10 |
| 482016510 | 4 | X1 | NS | 2026-05-01 13:46:05 |   | HHL |   |   | 2026-05-01 14:49:55 |
| 482016510 | 5 | D1 | NS | 2026-05-01 14:07:35 |   | HHL | 4 |   | 2026-05-01 15:09:44 |
| 482016510 | 6 | CD | NS | 2026-05-01 14:09:56 |   | HHL |   |   | 2026-05-01 15:13:31 |
| 482016550 | 1 | AF | NS | 2026-04-29 16:27:40 |   | TMS | 16 |   | 2026-04-29 17:29:18 |
| 482016550 | 2 | X4 | NS | 2026-04-30 04:08:43 |   | TMS |   |   | 2026-04-30 05:12:16 |
| 482016550 | 3 | X6 | NS | 2026-05-01 18:20:05 |   | TMS |   |   | 2026-05-01 19:22:45 |
| 482016550 | 4 | X1 | NS | 2026-05-02 00:55:39 |   | DHM |   |   | 2026-05-01 20:57:33 |
| 482016550 | 5 | D1 | NS | 2026-05-02 01:56:53 |   | DHM | 16 |   | 2026-05-01 22:00:47 |
| 482016550 | 6 | CD | NS | 2026-05-02 01:59:27 |   | DHM |   |   | 2026-05-01 22:02:29 |
| 482016572 | 1 | AF | NS | 2026-04-30 16:12:21 |   | TMS | 1 |   | 2026-04-30 16:13:30 |
| 482016572 | 2 | X4 | NS | 2026-05-01 02:37:34 |   | TMS |   |   | 2026-05-01 02:39:17 |
| 482016572 | 3 | X6 | NS | 2026-05-01 06:21:44 |   | TMS |   |   | 2026-05-01 06:25:39 |
| 482016572 | 4 | X1 | NS | 2026-05-01 13:47:23 |   | DHM |   |   | 2026-05-01 09:49:25 |
| 482016572 | 5 | D1 | NS | 2026-05-01 14:22:09 |   | DHM | 1 |   | 2026-05-01 10:25:32 |
| 482016572 | 6 | CD | NS | 2026-05-01 14:27:09 |   | DHM |   |   | 2026-05-01 10:30:54 |
| 482016598 | 1 | AF | NS | 2026-04-29 14:41:47 |   | TMS | 6 |   | 2026-04-29 14:44:58 |
| 482016598 | 2 | X4 | NS | 2026-04-30 03:51:59 |   | TMS |   |   | 2026-04-30 03:53:08 |
| 482016598 | 3 | X6 | NS | 2026-05-01 06:40:27 |   | TMS |   |   | 2026-05-01 06:41:22 |
| 482016598 | 4 | X1 | NS | 2026-05-01 08:24:13 |   | HHL |   |   | 2026-05-01 08:24:51 |
| 482016598 | 5 | D1 | NS | 2026-05-01 08:48:34 |   | HHL | 6 |   | 2026-05-01 08:49:13 |
| 482016598 | 6 | CD | NS | 2026-05-01 08:50:38 |   | HHL |   |   | 2026-05-01 08:52:01 |
| 482016644 | 1 | AF | NS | 2026-04-29 13:11:37 |   | TMS | 3 |   | 2026-04-29 13:14:18 |
| 482016644 | 2 | X4 | NS | 2026-04-30 04:33:52 |   | TMS |   |   | 2026-04-30 04:36:07 |
| 482016644 | 3 | X6 | NS | 2026-05-01 06:11:10 |   | TMS |   |   | 2026-05-01 06:11:36 |

… (27,538 more rows in the original file)

## shipment\_extract\_may2026.csv

[Open the file](inputs/shipment_extract_may2026.csv) · CSV table, 490 KB

| PRO\_NBR | CUST\_NBR | ORIG\_TERM | DEST\_TERM | CONS\_ST | PCS | WGT\_LB | PKUP\_DT | STD\_SVC\_DAYS | DUE\_DT | APPT\_DT | APPT\_TM | APPT\_RQST\_BY | INTLN\_FLG | INTLN\_SCAC | SVC\_EXC\_CD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 482016386 | 14115 | CLE | CHI | MO | 1 | 5816 | 2026-04-27 | 4 | 2026-05-01 |   |   |   | Y | PRWX |   |
| 482016411 | 12250 | CLE | CLE | OH | 12 | 301 | 2026-04-29 | 2 | 2026-05-01 | 2026-05-01 | 07:15 | C | N |   |   |
| 482016448 | 10417 | CMH | GRR | MI | 2 | 487 | 2026-04-28 | 3 | 2026-05-01 |   |   |   | N |   |   |
| 482016464 | 10622 | TOL | TOL | OH | 4 | 1920 | 2026-04-28 | 3 | 2026-05-01 |   |   |   | N |   |   |
| 482016481 | 11038 | DTW | EVV | AR | 12 | 975 | 2026-04-28 | 3 | 2026-05-01 |   |   |   | Y | CSVL |   |
| 482016495 | 11894 | DAY | CLE | OH | 12 | 1432 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482016510 | 10417 | CMH | MKE | WI | 4 | 2088 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482016550 | 10417 | CMH | CHI | IL | 16 | 482 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482016572 | 13307 | FWA | FWA | OH | 1 | 3424 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482016598 | 10622 | TOL | CMH | OH | 6 | 302 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482016644 | 14115 | CLE | CMH | OH | 3 | 1724 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482016662 | 13307 | FWA | IND | IN | 16 | 305 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482016681 | 14115 | CLE | CMH | OH | 6 | 771 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482016695 | 10417 | CMH | FWA | IN | 12 | 766 | 2026-04-28 | 3 | 2026-05-01 |   |   |   | N |   |   |
| 482016706 | 10622 | TOL | CLE | OH | 16 | 898 | 2026-04-28 | 3 | 2026-05-01 |   |   |   | N |   |   |
| 482016717 | 12250 | CLE | DTW | MI | 16 | 7760 | 2026-04-30 | 1 | 2026-05-01 | 2026-05-01 | 07:30 | C | N |   |   |
| 482016746 | 10417 | CMH | TOL | MI | 12 | 1816 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482016782 | 14115 | CLE | CLE | OH | 12 | 1904 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482016789 | 14115 | CLE | CHI | IL | 36 | 911 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482016824 | 13307 | FWA | TOL | MI | 24 | 424 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482016838 | 14115 | CLE | MKE | MN | 24 | 627 | 2026-04-27 | 4 | 2026-05-01 |   |   |   | Y | PRWX |   |
| 482016877 | 13307 | FWA | EVV | IN | 1 | 896 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482016916 | 14115 | CLE | TOL | MI | 3 | 5144 | 2026-04-30 | 1 | 2026-05-01 | 2026-05-06 | 08:45 | S | N |   |   |
| 482016935 | 10622 | TOL | EVV | IL | 6 | 1060 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482016955 | 10417 | CMH | TOL | MI | 12 | 914 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482016976 | 10417 | CMH | CHI | MO | 16 | 815 | 2026-04-27 | 4 | 2026-05-01 |   |   |   | Y | PRWX |   |
| 482016998 | 11038 | DTW | TOL | MI | 6 | 1900 | 2026-04-28 | 3 | 2026-05-01 |   |   |   | N |   |   |
| 482017006 | 14115 | CLE | CLE | OH | 20 | 4064 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017043 | 12250 | CLE | CHI | IL | 6 | 2616 | 2026-04-30 | 1 | 2026-05-01 | 2026-05-01 | 10:15 | S | N |   |   |
| 482017053 | 13307 | FWA | CLE | OH | 8 | 920 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017067 | 10622 | TOL | DTW | MI | 20 | 242 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017097 | 12250 | CLE | TOL | MI | 12 | 758 | 2026-04-29 | 2 | 2026-05-01 | 2026-05-01 | 15:45 | C | N |   |   |
| 482017137 | 10417 | CMH | TOL | MI | 2 | 919 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482017179 | 11038 | DTW | EVV | AR | 20 | 1826 | 2026-04-27 | 4 | 2026-05-01 |   |   |   | Y | CSVL |   |
| 482017189 | 14115 | CLE | CLE | OH | 8 | 426 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017221 | 11894 | DAY | CMH | OH | 2 | 280 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017230 | 14115 | CLE | DTW | MI | 12 | 315 | 2026-04-28 | 3 | 2026-05-01 |   |   |   | N |   |   |
| 482017275 | 11038 | DTW | CHI | IL | 8 | 1224 | 2026-04-29 | 2 | 2026-05-01 | 2026-05-01 | 21:30 | S | N |   |   |
| 482017316 | 13307 | FWA | CMH | OH | 2 | 1846 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017338 | 10417 | CMH | IND | IN | 2 | 1560 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017378 | 14115 | CLE | DTW | MI | 20 | 305 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482017399 | 14115 | CLE | GRR | MI | 8 | 821 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017430 | 11038 | DTW | TOL | OH | 8 | 587 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482017471 | 10622 | TOL | CHI | IL | 36 | 2316 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482017514 | 10417 | CMH | IND | IN | 24 | 7408 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017540 | 14115 | CLE | FWA | IN | 3 | 5880 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017587 | 10417 | CMH | CMH | OH | 16 | 977 | 2026-04-29 | 2 | 2026-05-01 | 2026-05-04 | 08:30 | T | N |   |   |
| 482017628 | 12250 | CLE | CMH | OH | 12 | 355 | 2026-04-29 | 2 | 2026-05-01 | 2026-05-01 | 07:45 | S | N |   |   |
| 482017671 | 10417 | CMH | MKE | WI | 3 | 4176 | 2026-04-29 | 2 | 2026-05-01 | 2026-05-05 | 10:00 | C | N |   |   |
| 482017707 | 14115 | CLE | CHI | IL | 12 | 2692 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482017738 | 11038 | DTW | CHI | IL | 6 | 145 | 2026-04-29 | 2 | 2026-05-01 | 2026-05-04 | 09:00 | T | N |   |   |
| 482017767 | 14115 | CLE | MKE | WI | 8 | 4024 | 2026-04-28 | 3 | 2026-05-01 |   |   |   | N |   |   |
| 482017801 | 13307 | FWA | DTW | MI | 3 | 2424 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017836 | 10622 | TOL | CLE | OH | 3 | 842 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482017872 | 14115 | CLE | CLE | OH | 4 | 906 | 2026-04-28 | 3 | 2026-05-01 | 2026-05-04 | 09:30 | C | N |   |   |
| 482017913 | 12250 | CLE | DTW | MI | 16 | 194 | 2026-04-28 | 3 | 2026-05-01 | 2026-05-01 | 13:15 | S | N |   |   |
| 482017955 | 13307 | FWA | TOL | MI | 6 | 394 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |
| 482017997 | 14115 | CLE | CLE | OH | 6 | 882 | 2026-04-29 | 2 | 2026-05-01 |   |   |   | N |   |   |
| 482018019 | 11894 | DAY | DTW | MI | 24 | 1512 | 2026-04-30 | 1 | 2026-05-01 |   |   |   | N |   |   |

… (4,558 more rows and more columns in the original file)

## terminal\_reference.csv

[Open the file](inputs/terminal_reference.csv) · CSV table, 1 KB

| TERM\_CD | TERM\_NM | TERM\_ST | TZ\_NM | TERM\_TYP |
|---|---|---|---|---|
| TOL | Toledo | OH | America/New\_York | Break-bulk |
| DTW | Detroit | MI | America/New\_York | Break-bulk |
| CLE | Cleveland | OH | America/New\_York | Break-bulk |
| FWA | Fort Wayne | IN | America/New\_York | End of line |
| LIM | Lima | OH | America/New\_York | End of line |
| IND | Indianapolis | IN | America/New\_York | Break-bulk |
| DAY | Dayton | OH | America/New\_York | End of line |
| SBN | South Bend | IN | America/New\_York | End of line |
| CHI | Chicago | IL | America/Chicago | Break-bulk |
| RFD | Rockford | IL | America/Chicago | End of line |
| CMH | Columbus | OH | America/New\_York | Break-bulk |
| MKE | Milwaukee | WI | America/Chicago | End of line |
| YNG | Youngstown | OH | America/New\_York | End of line |
| ERI | Erie | PA | America/New\_York | End of line |
| GRR | Grand Rapids | MI | America/New\_York | End of line |
| MBS | Saginaw | MI | America/New\_York | End of line |
| CVG | Cincinnati | OH | America/New\_York | End of line |
| SDF | Louisville | KY | America/New\_York | End of line |
| EVV | Evansville | IN | America/Chicago | End of line |
| PIA | Peoria | IL | America/Chicago | End of line |
