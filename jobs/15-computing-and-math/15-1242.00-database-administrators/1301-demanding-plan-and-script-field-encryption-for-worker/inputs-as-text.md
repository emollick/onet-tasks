# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_Addendum\_3\_signed.pdf

[Open the file](inputs/01_Addendum_3_signed.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
BBG-LR-2021-014 Addendum 3
Page 1
Addendum No. 3: Protection of Worker Data Fields
to Master Services Agreement BBG-LR-2021-014
Between Big Bend Growers Cooperative, Moses Lake, Washington ("Client") and Latah Ridge
Workforce Services, Inc., Spokane, Washington ("Provider"). Effective January 5, 2026.
1. Background
1.1 Provider keeps hiring, work authorization, payroll and deposit records for Client's seasonal and
permanent workers in the database known as BBG_HR and in related reporting and test systems (together,
the "Service Databases").
1.2 Client's Board directed on October 21, 2025 that the fields in Schedule A be protected so that they
cannot be read by the people who run the systems on which they are kept.
2. Scope
2.1 This Addendum applies to the Schedule A fields wherever they are held in the Service Databases, under
whatever name, including history, staging, audit, log, message and work tables, copies made for reporting,
test or convenience, and backups.
2.2 Files delivered to a bank, a court, a government agency or a vendor named by Client are outside this
Addendum once delivered.
3. Protection
3.1 Each Schedule A field shall be encrypted at the level of the individual field with AES-256 or equivalent.
Encryption of disks, files, backups or whole databases, and masking of displayed values, remain in force but
do not satisfy this clause.
3.2 No person who administers the servers, database software, storage or backups for the Service Databases
shall be able to read a Schedule A field in the clear by virtue of that work, whether from the live system or
from a copy.
3.3 Provider chooses the method for each field and shall use the strongest form that the field and its
Schedule B functions allow.
4. Keys
4.1 Encryption keys shall be held by Provider's Information Security function under two named custodians.
Neither custodian shall be a person described in clause 3.2.
4.2 Keys shall not leave facilities operated by Provider. Keys shall be replaced at least once every twelve
months, and at once if a custodian leaves or a key is suspected of being exposed.
4.3 Provider shall be able to recover the keys for as long as it is bound to keep the data.
5. Continuity of service
5.1 The functions in Schedule B shall continue to be available to their users. Where a function cannot
continue in its present form, Provider shall describe the replacement and obtain Client's written approval
before the change.
5.2 Outages shall fall inside the maintenance windows notified under the Master Services Agreement.
5.3 If the work is carried out in stages, item A3 shall be protected before the others.

--- page 2 of 3 ---
BBG-LR-2021-014 Addendum 3
Page 2
6. Earlier copies and retention
6.1 Within 60 days after a field is first protected in the live system, readable earlier copies of it in the Service
Databases and their backups shall be removed or made unreadable to the persons described in clause 3.2.
6.2 Nothing in this Addendum shortens section 14 of the Master Services Agreement: month-end backups
and payroll records are kept for seven years and must stay restorable; the record of who changed a worker's
file, when, and what was changed is kept for four years.
7. Exceptions
7.1 Provider may depart from clause 3, 4 or 6 only by a written exception accepted by Client. An exception
names the field and place, the reason, what reduces the risk meanwhile, the person responsible, and the date
it ends.

--- page 3 of 3 ---
BBG-LR-2021-014 Addendum 3
Page 3
Schedule A: Protected fields
Item
Field
A1
Social Security number, whole or last four digits
A2
Date of birth, or any value from which it can be worked out
A3
Bank routing number and account number of a worker
A4
Number of any identity or work authorization document
A5
Drug screening result
A6
Medical or physical restriction notes
A7
Court case number on a garnishment order
Schedule B: Functions that must continue
No.
Function
User
B1
Find a worker by whole Social Security number
Help desk
B2
Find a worker by last four digits and start of last name
Help desk
B3
Confirm a caller by last four digits and date of birth
Telephone system
B4
Refuse to create a second worker with a Social Security number already on file
Portal, inbound hiring files
B5
List workers who share the same routing and account number, weekly
Payroll Operations
B6
Produce the weekly ACH deposit file, Wednesdays
Payroll Operations
B7
Produce the annual W-2 file
Payroll Operations
B8
List workers under 18 on site, daily, and show a minor flag on the site roster
Site supervisors
B9
Find workers with an open restriction by words in the note
Placement desk
B10
Find a worker by document number
Compliance
B11
Match new garnishment orders to workers, weekly
Payroll Operations
B12
Monthly census by site and age band, on the report server
Client payroll
B13
Offer for placement only workers whose latest drug screen is negative
Placement desk
B14
Nightly notice to the fraud-scoring vendor when a deposit account changes
Integration
Signed
For Client
For Provider
Alejandra Valdez
Director of Information Security
Big Bend Growers Cooperative
January 5, 2026
Keith Holmes
Vice President, Client Services
Latah Ridge Workforce Services, Inc.
January 5, 2026
```

## 02\_BBG\_HR\_schema.sql

[Open the file](inputs/02_BBG_HR_schema.sql) · SQL code, 16 KB

```
/* =====================================================================
   BBG_HR  -  schema script-out, tables / constraints / indexes / features
   Source   : SQL-PRD-11 (AG primary), SQL Server 2019 Enterprise 15.0.4415
   Scripted : 2026-01-09 16:42  (B. Hansen)
   Collation: SQL_Latin1_General_CP1_CI_AS     Compat level: 150
   Recovery : FULL    TDE: ON (certificate BBG_TDE_2022)
   AG       : AG_BBG  SQL-PRD-11 / SQL-PRD-12, synchronous, auto failover,
              secondary not readable
   ===================================================================== */
USE BBG_HR;
GO
CREATE SCHEMA hr;
GO
CREATE SCHEMA pay;
GO
CREATE SCHEMA ref;
GO
CREATE SCHEMA intg;
GO
CREATE SCHEMA rpt;
GO

/* ------------------------------ ref ---------------------------------- */
CREATE TABLE ref.Site (
    SiteID          int            NOT NULL CONSTRAINT PK_Site PRIMARY KEY,
    SiteCode        varchar(8)     NOT NULL CONSTRAINT UQ_Site_Code UNIQUE,
    SiteName        varchar(80)    NOT NULL,
    County          varchar(40)    NULL,
    StateCode       char(2)        NOT NULL,
    IsActive        bit            NOT NULL CONSTRAINT DF_Site_IsActive DEFAULT (1)
);
CREATE TABLE ref.DocType (
    DocTypeCode     char(3)        NOT NULL CONSTRAINT PK_DocType PRIMARY KEY,
    Description     varchar(60)    NOT NULL,
    I9List          char(1)        NOT NULL,
    RequiresExpiry  bit            NOT NULL
);
CREATE TABLE ref.BankRouting (
    RoutingNumber   char(9)        NOT NULL CONSTRAINT PK_BankRouting PRIMARY KEY,
    BankName        varchar(80)    NOT NULL,
    City            varchar(40)    NULL,
    StateCode       char(2)        NULL,
    AchEligible     bit            NOT NULL CONSTRAINT DF_BankRouting_Ach DEFAULT (1),
    LoadedAt        datetime2(0)   NOT NULL
);
CREATE TABLE ref.DeductionCode (
    DeductionCode   varchar(6)     NOT NULL CONSTRAINT PK_DeductionCode PRIMARY KEY,
    Description     varchar(60)    NOT NULL,
    IsPreTax        bit            NOT NULL,
    GLAccount       varchar(12)    NULL
);
GO

/* ------------------------------ hr ----------------------------------- */
CREATE TABLE hr.Worker (
    WorkerID        int IDENTITY(100001,1) NOT NULL CONSTRAINT PK_Worker PRIMARY KEY CLUSTERED,
    SSN             char(11)       MASKED WITH (FUNCTION = 'partial(0,"XXX-XX-",4)') NOT NULL,
    SSNLast4        AS RIGHT(SSN, 4) PERSISTED,
    LastName        varchar(50)    NOT NULL,
    FirstName       varchar(50)    NOT NULL,
    MiddleName      varchar(30)    NULL,
    DateOfBirth     date           NOT NULL,
    Email           varchar(120)   NULL,
    MobilePhone     varchar(16)    NULL,
    AddressLine1    varchar(80)    NULL,
    City            varchar(40)    NULL,
    StateCode       char(2)        NULL,
    PostalCode      varchar(10)    NULL,
    PreferredLang   char(2)        NOT NULL CONSTRAINT DF_Worker_Lang DEFAULT ('EN'),
    HireDate        date           NOT NULL,
    SeparationDate  date           NULL,
    StatusCode      char(1)        NOT NULL CONSTRAINT DF_Worker_Status DEFAULT ('P'),  -- P pending, A active, H hold, I inactive, S separated
    LastPunchAt     datetime2(0)   NULL,
    CreatedAt       datetime2(0)   NOT NULL CONSTRAINT DF_Worker_Created DEFAULT (SYSDATETIME()),
    ModifiedAt      datetime2(0)   NULL,
    RowVer          rowversion     NOT NULL,
    CONSTRAINT CK_Worker_MinAge CHECK (DATEADD(YEAR, 14, DateOfBirth) <= HireDate),
    CONSTRAINT CK_Worker_Status CHECK (StatusCode IN ('P','A','H','I','S'))
);
CREATE UNIQUE NONCLUSTERED INDEX UX_Worker_SSN       ON hr.Worker (SSN);
CREATE NONCLUSTERED INDEX IX_Worker_Last4_Name       ON hr.Worker (SSNLast4, LastName) INCLUDE (FirstName, StatusCode);
CREATE NONCLUSTERED INDEX IX_Worker_DOB              ON hr.Worker (DateOfBirth) INCLUDE (StatusCode);
CREATE NONCLUSTERED INDEX IX_Worker_Name             ON hr.Worker (LastName, FirstName);
CREATE NONCLUSTERED INDEX IX_Worker_Status           ON hr.Worker (StatusCode, LastPunchAt);
GO
CREATE TABLE hr.WorkerContact (
    ContactID       int IDENTITY   NOT NULL CONSTRAINT PK_WorkerContact PRIMARY KEY,
    WorkerID        int            NOT NULL CONSTRAINT FK_Contact_Worker REFERENCES hr.Worker (WorkerID),
    ContactName     varchar(80)    NOT NULL,
    Relationship    varchar(20)    NULL,
    Phone           varchar(16)    NULL
);
CREATE TABLE hr.WorkAuthDoc (
    WorkAuthDocID   int IDENTITY   NOT NULL CONSTRAINT PK_WorkAuthDoc PRIMARY KEY,
    WorkerID        int            NOT NULL CONSTRAINT FK_WorkAuth_Worker REFERENCES hr.Worker (WorkerID),
    DocTypeCode     char(3)        NOT NULL CONSTRAINT FK_WorkAuth_DocType REFERENCES ref.DocType (DocTypeCode),
    DocNumber       varchar(20)    NOT NULL,
    IssuingBody     varchar(60)    NULL,
    ExpirationDate  date           NULL,
    VerifiedBy      varchar(40)    NULL,
    VerifiedAt      datetime2(0)   NULL
);
CREATE NONCLUSTERED INDEX IX_WorkAuth_DocNumber ON hr.WorkAuthDoc (DocNumber) INCLUDE (WorkerID, DocTypeCode);
CREATE NONCLUSTERED INDEX IX_WorkAuth_Expiry    ON hr.WorkAuthDoc (ExpirationDate) INCLUDE (WorkerID);
GO
CREATE TABLE hr.MedicalRestriction (
    RestrictionID   int IDENTITY   NOT NULL CONSTRAINT PK_MedicalRestriction PRIMARY KEY,
    WorkerID        int            NOT NULL CONSTRAINT FK_Restriction_Worker REFERENCES hr.Worker (WorkerID),
    RestrictionNotes nvarchar(max) NOT NULL,
    StartDate       date           NOT NULL,
    EndDate         date           NULL,          -- NULL = restriction still open
    EnteredBy       varchar(40)    NOT NULL
);
CREATE NONCLUSTERED INDEX IX_Restriction_Worker ON hr.MedicalRestriction (WorkerID, EndDate);
CREATE FULLTEXT CATALOG ftc_BBG AS DEFAULT;
CREATE FULLTEXT INDEX ON hr.MedicalRestriction (RestrictionNotes LANGUAGE 1033)
    KEY INDEX PK_MedicalRestriction ON ftc_BBG WITH CHANGE_TRACKING AUTO;
GO
CREATE TABLE hr.DrugScreen (
    DrugScreenID    int IDENTITY   NOT NULL CONSTRAINT PK_DrugScreen PRIMARY KEY,
    WorkerID        int            NOT NULL CONSTRAINT FK_DrugScreen_Worker REFERENCES hr.Worker (WorkerID),
    CollectedOn     date           NOT NULL,
    LabRef          varchar(16)    NOT NULL,
    ResultCode      char(1)        NOT NULL,      -- N negative, P positive, D dilute, R refused, X cancelled
    ReportedAt      datetime2(0)   NULL,
    CONSTRAINT CK_DrugScreen_Result CHECK (ResultCode IN ('N','P','D','R','X'))
);
CREATE NONCLUSTERED INDEX IX_DrugScreen_Worker  ON hr.DrugScreen (WorkerID, CollectedOn DESC) INCLUDE (ResultCode);
CREATE NONCLUSTERED INDEX IX_DrugScreen_Result  ON hr.DrugScreen (ResultCode, CollectedOn);
CREATE STATISTICS st_DrugScreen_Result ON hr.DrugScreen (ResultCode) WITH FULLSCAN;
GO
CREATE TABLE hr.Placement (
    PlacementID     int IDENTITY   NOT NULL CONSTRAINT PK_Placement PRIMARY KEY,
    WorkerID        int            NOT NULL CONSTRAINT FK_Placement_Worker REFERENCES hr.Worker (WorkerID),
    SiteID          int            NOT NULL CONSTRAINT FK_Placement_Site REFERENCES ref.Site (SiteID),
    JobCode         varchar(10)    NOT NULL,
    ShiftCode       char(1)        NOT NULL,
    StartDate       date           NOT NULL,
    EndDate         date           NULL,
    PayRate         decimal(9,4)   NOT NULL
);
CREATE NONCLUSTERED INDEX IX_Placement_Site ON hr.Placement (SiteID, EndDate) INCLUDE (WorkerID, JobCode, ShiftCode);
CREATE NONCLUSTERED INDEX IX_Placement_Worker ON hr.Placement (WorkerID, StartDate DESC);
GO

/* ------------------------------ pay ---------------------------------- */
CREATE TABLE pay.DirectDeposit (
    DirectDepositID int IDENTITY   NOT NULL CONSTRAINT PK_DirectDeposit PRIMARY KEY,
    WorkerID        int            NOT NULL CONSTRAINT FK_DD_Worker REFERENCES hr.Worker (WorkerID),
    PriorityNo      tinyint        NOT NULL CONSTRAINT DF_DD_Priority DEFAULT (1),
    RoutingNumber   char(9)        NOT NULL CONSTRAINT FK_DD_Routing REFERENCES ref.BankRouting (RoutingNumber),
    AccountNumber   varchar(17)    NOT NULL CONSTRAINT DF_DD_Account DEFAULT (''),
    AccountType     char(1)        NOT NULL,      -- C checking, S savings
    DepositPct      decimal(5,2)   NOT NULL CONSTRAINT DF_DD_Pct DEFAULT (100),
    StatusCode      char(1)        NOT NULL CONSTRAINT DF_DD_Status DEFAULT ('A'),
    ModifiedBy      varchar(40)    NULL,
    ModifiedAt      datetime2(0)   NOT NULL,
    CONSTRAINT UQ_DD_Worker_Priority UNIQUE (WorkerID, PriorityNo)
);
CREATE NONCLUSTERED INDEX IX_DD_Bank ON pay.DirectDeposit (RoutingNumber, AccountNumber) INCLUDE (WorkerID, StatusCode);
GO
CREATE TABLE pay.DirectDepositHistory (
    HistoryID       bigint IDENTITY NOT NULL CONSTRAINT PK_DirectDepositHistory PRIMARY KEY,
    DirectDepositID int            NOT NULL,
    WorkerID        int            NOT NULL,
    RoutingNumber   char(9)        NOT NULL,
    AccountNumber   varchar(17)    NOT NULL,
    AccountType     char(1)        NOT NULL,
    DepositPct      decimal(5,2)   NOT NULL,
    StatusCode      char(1)        NOT NULL,
    ReplacedBy      varchar(40)    NULL,
    ReplacedAt      datetime2(0)   NOT NULL
);
CREATE NONCLUSTERED INDEX IX_DDH_Worker  ON pay.DirectDepositHistory (WorkerID, ReplacedAt DESC);
GO
CREATE TABLE pay.GarnishmentOrder (
    OrderID         int IDENTITY   NOT NULL CONSTRAINT PK_GarnishmentOrder PRIMARY KEY,
    WorkerID        int            NULL CONSTRAINT FK_Garn_Worker REFERENCES hr.Worker (WorkerID),
    DebtorSSN       char(9)        NOT NULL,
    DebtorName      varchar(100)   NOT NULL,
    CaseNumber      varchar(30)    NOT NULL,
    IssuingCourt    varchar(80)    NOT NULL,
    OrderType       varchar(12)    NOT NULL,      -- WRIT, CHILDSUP, TAXLEVY, STUDLOAN
    ReceivedOn      date           NOT NULL,
    MatchedAt       datetime2(0)   NULL,
    AmountOwed      decimal(12,2)  NULL,
    WithholdPct     decimal(5,2)   NULL,
    ReleasedOn      date           NULL
);
CREATE NONCLUSTERED INDEX IX_Garn_SSN  ON pay.GarnishmentOrder (DebtorSSN);
CREATE NONCLUSTERED INDEX IX_Garn_Case ON pay.GarnishmentOrder (CaseNumber);
GO
CREATE TABLE pay.PayPeriod (
    PayPeriodID     int            NOT NULL CONSTRAINT PK_PayPeriod PRIMARY KEY,
    PeriodStart     date           NOT NULL,
    PeriodEnd       date           NOT NULL,
    PayDate         date           NOT NULL,
    StatusCode      char(1)        NOT NULL
);
CREATE TABLE pay.PayCheck (
    PayCheckID      bigint IDENTITY NOT NULL CONSTRAINT PK_PayCheck PRIMARY KEY,
    WorkerID        int            NOT NULL CONSTRAINT FK_PayCheck_Worker REFERENCES hr.Worker (WorkerID),
    PayPeriodID     int            NOT NULL CONSTRAINT FK_PayCheck_Period REFERENCES pay.PayPeriod (PayPeriodID),
    GrossPay        decimal(11,2)  NOT NULL,
    NetPay          decimal(11,2)  NOT NULL,
    PayMethod       char(1)        NOT NULL,      -- D deposit, C paper check, K paycard
    PostedAt        datetime2(0)   NOT NULL
);
CREATE NONCLUSTERED INDEX IX_PayCheck_Period ON pay.PayCheck (PayPeriodID, WorkerID) INCLUDE (NetPay, PayMethod);
CREATE TABLE pay.PayCheckLine (
    PayCheckLineID  bigint IDENTITY NOT NULL CONSTRAINT PK_PayCheckLine PRIMARY KEY,
    PayCheckID      bigint         NOT NULL CONSTRAINT FK_Line_PayCheck REFERENCES pay.PayCheck (PayCheckID),
    LineType        char(3)        NOT NULL,
    SiteID          int            NULL,
    Hours           decimal(7,2)   NULL,
    Pieces          int            NULL,
    Amount          decimal(11,2)  NOT NULL
);
CREATE NONCLUSTERED INDEX IX_Line_PayCheck ON pay.PayCheckLine (PayCheckID);
CREATE TABLE pay.WorkerDeduction (
    WorkerDeductionID int IDENTITY NOT NULL CONSTRAINT PK_WorkerDeduction PRIMARY KEY,
    WorkerID        int            NOT NULL CONSTRAINT FK_WDed_Worker REFERENCES hr.Worker (WorkerID),
    DeductionCode   varchar(6)     NOT NULL CONSTRAINT FK_WDed_Code REFERENCES ref.DeductionCode (DeductionCode),
    Amount          decimal(9,2)   NULL,
    Pct             decimal(5,2)   NULL,
    StartDate       date           NOT NULL,
    EndDate         date           NULL
);
CREATE TABLE pay.W2Staging (
    TaxYear         smallint       NOT NULL,
    WorkerID        int            NOT NULL,
    SSN             varchar(9)     NOT NULL,
    LastName        varchar(50)    NOT NULL,
    FirstName       varchar(50)    NOT NULL,
    Box1Wages       decimal(11,2)  NOT NULL,
    Box2FedTax      decimal(11,2)  NOT NULL,
    Box3SSWages     decimal(11,2)  NOT NULL,
    Box4SSTax       decimal(11,2)  NOT NULL,
    Box5MedWages    decimal(11,2)  NOT NULL,
    Box6MedTax      decimal(11,2)  NOT NULL,
    LoadedAt        datetime2(0)   NOT NULL,
    CONSTRAINT PK_W2Staging PRIMARY KEY (TaxYear, WorkerID)
);
GO

/* ------------------------------ intg --------------------------------- */
CREATE TABLE intg.InboundFile (
    InboundFileID   int IDENTITY   NOT NULL CONSTRAINT PK_InboundFile PRIMARY KEY,
    SourceCode      varchar(12)    NOT NULL,
    FileName        varchar(120)   NOT NULL,
    RawPayload      nvarchar(max)  NOT NULL,
    ReceivedAt      datetime2(0)   NOT NULL,
    ProcessedAt     datetime2(0)   NULL,
    ResultText      varchar(400)   NULL
);
CREATE NONCLUSTERED INDEX IX_Inbound_Pending ON intg.InboundFile (ProcessedAt, ReceivedAt);
GO

/* ------------------------------ dbo ---------------------------------- */
CREATE TABLE dbo.WorkerAudit (
    AuditID         bigint IDENTITY NOT NULL CONSTRAINT PK_WorkerAudit PRIMARY KEY,
    WorkerID        int            NOT NULL,
    ActionCode      char(1)        NOT NULL,
    ChangedBy       sysname        NOT NULL,
    ChangedAt       datetime2(3)   NOT NULL,
    AuditXml        xml            NULL
);
CREATE NONCLUSTERED INDEX IX_WorkerAudit_Worker ON dbo.WorkerAudit (WorkerID, ChangedAt);
CREATE TABLE dbo.ErrorLog (
    ErrorLogID      int IDENTITY   NOT NULL CONSTRAINT PK_ErrorLog PRIMARY KEY,
    LoggedAt        datetime2(3)   NOT NULL CONSTRAINT DF_ErrorLog_At DEFAULT (SYSDATETIME()),
    ProcName        sysname        NULL,
    ErrorNumber     int            NULL,
    Message         nvarchar(2000) NULL
);
CREATE TABLE dbo.Worker_bak_20240611 (           -- BH 6/11/24 before CHG0041877
    WorkerID        int            NOT NULL,
    SSN             char(11)       NOT NULL,
    SSNLast4        varchar(4)     NULL,
    LastName        varchar(50)    NOT NULL,
    FirstName       varchar(50)    NOT NULL,
    MiddleName      varchar(30)    NULL,
    DateOfBirth     date           NOT NULL,
    Email           varchar(120)   NULL,
    MobilePhone     varchar(16)    NULL,
    HireDate        date           NOT NULL,
    StatusCode      char(1)        NOT NULL
);
CREATE TABLE dbo.AppSetting (
    SettingKey      varchar(60)    NOT NULL CONSTRAINT PK_AppSetting PRIMARY KEY,
    SettingValue    varchar(400)   NULL
);
GO

/* -------------------- change data capture ---------------------------- */
EXEC sys.sp_cdc_enable_db;
GO
EXEC sys.sp_cdc_enable_table
     @source_schema = N'pay', @source_name = N'DirectDeposit',
     @role_name = N'cdc_reader', @capture_instance = N'pay_DirectDeposit',
     @supports_net_changes = 0,
     @captured_column_list = N'DirectDepositID, WorkerID, RoutingNumber, AccountNumber, StatusCode, ModifiedBy, ModifiedAt';
     -- change table cdc.pay_DirectDeposit_CT, retention 10 days
GO

/* -------------------- transactional publication ---------------------- */
/* Publication PUB_BBG_RPT  ->  SQL-RPT-03.BBG_HR_RPT (push, continuous)  */
EXEC sp_addpublication @publication = N'PUB_BBG_RPT', @repl_freq = N'continuous',
     @status = N'active', @independent_agent = N'true', @immediate_sync = N'false';
EXEC sp_addarticle @publication = N'PUB_BBG_RPT', @article = N'Worker',
     @source_owner = N'hr',  @source_object = N'Worker',      @type = N'logbased', @destination_owner = N'hr';
EXEC sp_addarticle @publication = N'PUB_BBG_RPT', @article = N'WorkAuthDoc',
     @source_owner = N'hr',  @source_object = N'WorkAuthDoc', @type = N'logbased', @destination_owner = N'hr';
EXEC sp_addarticle @publication = N'PUB_BBG_RPT', @article = N'Placement',
     @source_owner = N'hr',  @source_object = N'Placement',   @type = N'logbased', @destination_owner = N'hr';
EXEC sp_addarticle @publication = N'PUB_BBG_RPT', @article = N'Site',
     @source_owner = N'ref', @source_object = N'Site',        @type = N'logbased', @destination_owner = N'ref';
EXEC sp_addarticle @publication = N'PUB_BBG_RPT', @article = N'PayCheck',
     @source_owner = N'pay', @source_object = N'PayCheck',    @type = N'logbased', @destination_owner = N'pay';
EXEC sp_addsubscription @publication = N'PUB_BBG_RPT', @subscriber = N'SQL-RPT-03',
     @destination_db = N'BBG_HR_RPT', @subscription_type = N'Push', @sync_type = N'automatic';
GO
```

## 03\_BBG\_HR\_modules.sql

[Open the file](inputs/03_BBG_HR_modules.sql) · SQL code, 26 KB

```
/* =====================================================================
   BBG_HR  -  programmable objects script-out (functions, views, triggers,
              procedures), alphabetical by schema within type
   Source   : SQL-PRD-11   Scripted: 2026-01-09 16:58  (B. Hansen)
   ===================================================================== */
USE BBG_HR;
GO
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
GO

/* ============================ FUNCTIONS ============================= */
CREATE FUNCTION dbo.fn_AgeOn (@dob date, @asof date)
RETURNS int
AS
BEGIN
    RETURN DATEDIFF(YEAR, @dob, @asof)
         - CASE WHEN DATEADD(YEAR, DATEDIFF(YEAR, @dob, @asof), @dob) > @asof THEN 1 ELSE 0 END;
END;
GO
CREATE FUNCTION dbo.fn_FormatSSN (@ssn char(11))
RETURNS char(11)
AS
BEGIN
    DECLARE @d varchar(11) = REPLACE(RTRIM(@ssn), '-', '');
    RETURN STUFF(STUFF(@d, 6, 0, '-'), 4, 0, '-');
END;
GO
CREATE FUNCTION pay.fn_PeriodFor (@d date)
RETURNS int
AS
BEGIN
    RETURN (SELECT PayPeriodID FROM pay.PayPeriod WHERE @d BETWEEN PeriodStart AND PeriodEnd);
END;
GO

/* ============================== VIEWS =============================== */
CREATE VIEW hr.vw_CurrentPlacement
AS
SELECT p.PlacementID, p.WorkerID, p.SiteID, s.SiteCode, s.SiteName, p.JobCode, p.ShiftCode, p.StartDate
FROM   hr.Placement p
JOIN   ref.Site s ON s.SiteID = p.SiteID
WHERE  p.EndDate IS NULL OR p.EndDate >= CAST(SYSDATETIME() AS date);
GO
CREATE VIEW hr.vw_WorkerDirectory
AS
SELECT w.WorkerID, w.LastName, w.FirstName, w.MobilePhone, w.PreferredLang, w.StatusCode, w.LastPunchAt,
       'XXX-XX-' + w.SSNLast4                                       AS TaxIdDisplay,
       dbo.fn_AgeOn(w.DateOfBirth, CAST(SYSDATETIME() AS date))     AS Age
FROM   hr.Worker w;
GO
CREATE VIEW pay.vw_ActiveDeposit
AS
SELECT d.DirectDepositID, d.WorkerID, d.PriorityNo, d.RoutingNumber, b.BankName,
       d.AccountNumber, d.AccountType, d.DepositPct
FROM   pay.DirectDeposit d
JOIN   ref.BankRouting b ON b.RoutingNumber = d.RoutingNumber
WHERE  d.StatusCode = 'A';
GO

/* ============================= TRIGGERS ============================= */
CREATE TRIGGER hr.trg_Worker_Audit ON hr.Worker
AFTER UPDATE, DELETE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.WorkerAudit (WorkerID, ActionCode, ChangedBy, ChangedAt, AuditXml)
    SELECT d.WorkerID,
           CASE WHEN EXISTS (SELECT 1 FROM inserted i WHERE i.WorkerID = d.WorkerID) THEN 'U' ELSE 'D' END,
           ORIGINAL_LOGIN(), SYSDATETIME(),
           (SELECT x.* FROM deleted x WHERE x.WorkerID = d.WorkerID
            FOR XML RAW('Row'), BINARY BASE64, TYPE)
    FROM   deleted d;
END;
GO
CREATE TRIGGER hr.trg_Placement_NoOverlap ON hr.Placement
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    IF EXISTS (SELECT 1 FROM inserted i JOIN hr.Placement p
                 ON p.WorkerID = i.WorkerID AND p.PlacementID <> i.PlacementID AND p.ShiftCode = i.ShiftCode
                AND p.StartDate <= ISNULL(i.EndDate, '9999-12-31')
                AND ISNULL(p.EndDate, '9999-12-31') >= i.StartDate)
    BEGIN
        ROLLBACK;
        THROW 51020, 'Placement overlaps an existing placement on the same shift.', 1;
    END;
END;
GO

/* ============================ PROCEDURES ============================ */

/* ---------------------------- dbo ----------------------------------- */
CREATE PROCEDURE dbo.usp_ErrorLog_Purge @KeepDays int = 400
AS
BEGIN
    SET NOCOUNT ON;
    DELETE dbo.ErrorLog WHERE LoggedAt < DATEADD(DAY, -@KeepDays, SYSDATETIME());
END;
GO

/* ---------------------------- hr ------------------------------------ */
CREATE PROCEDURE hr.usp_Contact_Save
    @WorkerID int, @ContactName varchar(80), @Relationship varchar(20), @Phone varchar(16)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT hr.WorkerContact (WorkerID, ContactName, Relationship, Phone)
    VALUES (@WorkerID, @ContactName, @Relationship, @Phone);
END;
GO
CREATE PROCEDURE hr.usp_DrugScreen_Record
    @WorkerID int, @CollectedOn date, @LabRef varchar(16), @ResultCode char(1)
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    BEGIN TRAN;
        INSERT hr.DrugScreen (WorkerID, CollectedOn, LabRef, ResultCode, ReportedAt)
        VALUES (@WorkerID, @CollectedOn, @LabRef, @ResultCode, SYSDATETIME());
        IF @ResultCode IN ('P','R')
            UPDATE hr.Worker SET StatusCode = 'H', ModifiedAt = SYSDATETIME() WHERE WorkerID = @WorkerID;
    COMMIT;
END;
GO
CREATE PROCEDURE hr.usp_DrugScreen_Stats @From date, @To date
AS
BEGIN
    SET NOCOUNT ON;
    SELECT ResultCode, COUNT(*) AS Screens
    FROM   hr.DrugScreen
    WHERE  CollectedOn BETWEEN @From AND @To
    GROUP  BY ResultCode;
END;
GO
/* Called by VoiceLink IVR. Signature agreed with vendor - do not change. */
CREATE PROCEDURE hr.usp_IVR_Verify @Last4 char(4), @DOB date
AS
BEGIN
    SET NOCOUNT ON;
    SELECT WorkerID, FirstName, PreferredLang, StatusCode
    FROM   hr.Worker
    WHERE  SSNLast4 = @Last4
      AND  DateOfBirth = @DOB
      AND  StatusCode IN ('A','H','P');
END;
GO
CREATE PROCEDURE hr.usp_Placement_Eligible @SiteID int, @JobCode varchar(10)
AS
BEGIN
    SET NOCOUNT ON;
    /* active, not currently placed, latest screen negative */
    SELECT w.WorkerID, w.LastName, w.FirstName, w.MobilePhone, w.PreferredLang
    FROM   hr.Worker w
    CROSS  APPLY (SELECT TOP (1) ds.ResultCode, ds.CollectedOn
                  FROM hr.DrugScreen ds WHERE ds.WorkerID = w.WorkerID
                  ORDER BY ds.CollectedOn DESC, ds.DrugScreenID DESC) s
    WHERE  w.StatusCode = 'A'
      AND  s.ResultCode = 'N'
      AND  s.CollectedOn >= DATEADD(MONTH, -12, CAST(SYSDATETIME() AS date))
      AND  NOT EXISTS (SELECT 1 FROM hr.vw_CurrentPlacement cp WHERE cp.WorkerID = w.WorkerID)
      AND  EXISTS (SELECT 1 FROM hr.Placement h WHERE h.WorkerID = w.WorkerID AND h.JobCode = @JobCode);
END;
GO
CREATE PROCEDURE hr.usp_Placement_End @PlacementID int, @EndDate date
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE hr.Placement SET EndDate = @EndDate WHERE PlacementID = @PlacementID;
END;
GO
CREATE PROCEDURE hr.usp_Placement_Start
    @WorkerID int, @SiteID int, @JobCode varchar(10), @ShiftCode char(1), @StartDate date, @PayRate decimal(9,4)
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    IF NOT EXISTS (SELECT 1 FROM hr.Worker WHERE WorkerID = @WorkerID AND StatusCode = 'A')
        THROW 51021, 'Worker is not active.', 1;
    INSERT hr.Placement (WorkerID, SiteID, JobCode, ShiftCode, StartDate, PayRate)
    VALUES (@WorkerID, @SiteID, @JobCode, @ShiftCode, @StartDate, @PayRate);
    SELECT CAST(SCOPE_IDENTITY() AS int) AS PlacementID;
END;
GO
CREATE PROCEDURE hr.usp_Report_Minors @AsOf date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET @AsOf = ISNULL(@AsOf, CAST(SYSDATETIME() AS date));
    SELECT cp.SiteCode, cp.ShiftCode, cp.JobCode, w.WorkerID, w.LastName, w.FirstName, w.DateOfBirth,
           DATEADD(YEAR, 18, w.DateOfBirth) AS Turns18
    FROM   hr.Worker w
    JOIN   hr.vw_CurrentPlacement cp ON cp.WorkerID = w.WorkerID
    WHERE  w.StatusCode = 'A'
      AND  w.DateOfBirth > DATEADD(YEAR, -18, @AsOf)
    ORDER  BY cp.SiteCode, w.LastName;
END;
GO
CREATE PROCEDURE hr.usp_Restriction_Save
    @WorkerID int, @RestrictionNotes nvarchar(max), @StartDate date, @EndDate date, @EnteredBy varchar(40)
AS
BEGIN
    SET NOCOUNT ON;
    INSERT hr.MedicalRestriction (WorkerID, RestrictionNotes, StartDate, EndDate, EnteredBy)
    VALUES (@WorkerID, @RestrictionNotes, @StartDate, @EndDate, @EnteredBy);
END;
GO
CREATE PROCEDURE hr.usp_Restriction_Search @Words nvarchar(200)
AS
BEGIN
    SET NOCOUNT ON;
    SELECT m.RestrictionID, m.WorkerID, w.LastName, w.FirstName, m.RestrictionNotes, m.StartDate
    FROM   hr.MedicalRestriction m
    JOIN   hr.Worker w ON w.WorkerID = m.WorkerID
    WHERE  CONTAINS(m.RestrictionNotes, @Words)
      AND  (m.EndDate IS NULL);
END;
GO
CREATE PROCEDURE hr.usp_Site_List
AS
    SELECT SiteID, SiteCode, SiteName, County, StateCode FROM ref.Site WHERE IsActive = 1 ORDER BY SiteCode;
GO
CREATE PROCEDURE hr.usp_SiteRoster @SiteID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT cp.ShiftCode, cp.JobCode, v.WorkerID, v.LastName, v.FirstName, v.MobilePhone, v.PreferredLang,
           CASE WHEN v.Age < 18 THEN 'Y' ELSE '' END AS MinorFlag
    FROM   hr.vw_CurrentPlacement cp
    JOIN   hr.vw_WorkerDirectory v ON v.WorkerID = cp.WorkerID
    WHERE  cp.SiteID = @SiteID
    ORDER  BY cp.ShiftCode, v.LastName;
END;
GO
CREATE PROCEDURE hr.usp_WorkAuth_Expiring @Within int = 60
AS
BEGIN
    SET NOCOUNT ON;
    SELECT a.WorkAuthDocID, a.WorkerID, w.LastName, w.FirstName, a.DocTypeCode, a.DocNumber, a.ExpirationDate
    FROM   hr.WorkAuthDoc a
    JOIN   hr.Worker w ON w.WorkerID = a.WorkerID AND w.StatusCode IN ('A','P')
    WHERE  a.ExpirationDate BETWEEN CAST(SYSDATETIME() AS date) AND DATEADD(DAY, @Within, CAST(SYSDATETIME() AS date));
END;
GO
CREATE PROCEDURE hr.usp_WorkAuth_Save
    @WorkerID int, @DocTypeCode char(3), @DocNumber varchar(20), @IssuingBody varchar(60),
    @ExpirationDate date, @VerifiedBy varchar(40)
AS
BEGIN
    SET NOCOUNT ON;
    SET @DocNumber = UPPER(LTRIM(RTRIM(@DocNumber)));        -- LC 2023-03: stop lower case creeping in
    INSERT hr.WorkAuthDoc (WorkerID, DocTypeCode, DocNumber, IssuingBody, ExpirationDate, VerifiedBy, VerifiedAt)
    VALUES (@WorkerID, @DocTypeCode, @DocNumber, @IssuingBody, @ExpirationDate, @VerifiedBy, SYSDATETIME());
END;
GO
CREATE PROCEDURE hr.usp_WorkAuth_Search @DocNumber varchar(20)
AS
BEGIN
    SET NOCOUNT ON;
    SELECT a.WorkAuthDocID, a.WorkerID, w.LastName, w.FirstName, a.DocTypeCode, a.DocNumber, a.ExpirationDate
    FROM   hr.WorkAuthDoc a
    JOIN   hr.Worker w ON w.WorkerID = a.WorkerID
    WHERE  a.DocNumber LIKE @DocNumber + '%';
END;
GO
CREATE PROCEDURE hr.usp_Worker_FindByLast4 @Last4 char(4), @LastName varchar(50)
AS
BEGIN
    SET NOCOUNT ON;
    SELECT WorkerID, LastName, FirstName, DateOfBirth, StatusCode
    FROM   hr.Worker
    WHERE  SSNLast4 = @Last4
      AND  LastName LIKE @LastName + '%'
    ORDER  BY LastName, FirstName;
END;
GO
CREATE PROCEDURE hr.usp_Worker_FindBySSN @SSN varchar(11)
AS
BEGIN
    SET NOCOUNT ON;
    SELECT WorkerID, LastName, FirstName, DateOfBirth, StatusCode
    FROM   hr.Worker
    WHERE  REPLACE(SSN, '-', '') = REPLACE(@SSN, '-', '');
END;
GO
CREATE PROCEDURE hr.usp_Worker_GetProfile @WorkerID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT WorkerID, dbo.fn_FormatSSN(SSN) AS SSN, LastName, FirstName, MiddleName, DateOfBirth, Email, MobilePhone,
           AddressLine1, City, StateCode, PostalCode, PreferredLang, HireDate, SeparationDate, StatusCode
    FROM   hr.Worker WHERE WorkerID = @WorkerID;
END;
GO
CREATE PROCEDURE hr.usp_Worker_Insert
    @SSN varchar(11), @LastName varchar(50), @FirstName varchar(50), @MiddleName varchar(30),
    @DateOfBirth date, @HireDate date, @PreferredLang char(2), @WorkerID int OUTPUT
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    BEGIN TRY
        INSERT hr.Worker (SSN, LastName, FirstName, MiddleName, DateOfBirth, HireDate, PreferredLang)
        VALUES (@SSN, @LastName, @FirstName, @MiddleName, @DateOfBirth, @HireDate, @PreferredLang);
        SET @WorkerID = CAST(SCOPE_IDENTITY() AS int);
    END TRY
    BEGIN CATCH
        DECLARE @n int = ERROR_NUMBER(), @m nvarchar(1800) = ERROR_MESSAGE();
        IF XACT_STATE() <> 0 ROLLBACK;
        INSERT dbo.ErrorLog (ProcName, ErrorNumber, Message)
        VALUES (N'hr.usp_Worker_Insert', @n, N'Insert failed for ' + @SSN + N' ' + @LastName + N': ' + @m);
        IF @n IN (2601, 2627) THROW 51001, 'A worker with this SSN already exists.', 1;
        THROW;
    END CATCH;
END;
GO
/* Moves all child rows from the duplicate to the kept worker, then deletes the duplicate */
CREATE PROCEDURE hr.usp_Worker_Merge @KeepID int, @DuplicateID int
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    BEGIN TRAN;
        UPDATE hr.WorkerContact      SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE hr.WorkAuthDoc        SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE hr.MedicalRestriction SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE hr.DrugScreen         SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE hr.Placement          SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE pay.DirectDeposit     SET WorkerID = @KeepID, PriorityNo = PriorityNo + 10 WHERE WorkerID = @DuplicateID;
        UPDATE pay.GarnishmentOrder  SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE pay.PayCheck          SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        UPDATE pay.WorkerDeduction   SET WorkerID = @KeepID WHERE WorkerID = @DuplicateID;
        DELETE hr.Worker WHERE WorkerID = @DuplicateID;
    COMMIT;
END;
GO
CREATE PROCEDURE hr.usp_Worker_SetStatus @WorkerID int, @StatusCode char(1), @SeparationDate date = NULL
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE hr.Worker SET StatusCode = @StatusCode, SeparationDate = @SeparationDate, ModifiedAt = SYSDATETIME()
    WHERE  WorkerID = @WorkerID;
END;
GO
/* Called by the timeclock gateway on every badge-in */
CREATE PROCEDURE hr.usp_Worker_TouchPunch @WorkerID int, @PunchAt datetime2(0)
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE hr.Worker SET LastPunchAt = @PunchAt WHERE WorkerID = @WorkerID;
END;
GO
CREATE PROCEDURE hr.usp_Worker_Update
    @WorkerID int, @LastName varchar(50), @FirstName varchar(50), @MiddleName varchar(30), @DateOfBirth date,
    @Email varchar(120), @MobilePhone varchar(16), @AddressLine1 varchar(80), @City varchar(40),
    @StateCode char(2), @PostalCode varchar(10)
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE hr.Worker
    SET    LastName = @LastName, FirstName = @FirstName, MiddleName = @MiddleName, DateOfBirth = @DateOfBirth,
           Email = @Email, MobilePhone = @MobilePhone, AddressLine1 = @AddressLine1, City = @City,
           StateCode = @StateCode, PostalCode = @PostalCode, ModifiedAt = SYSDATETIME()
    WHERE  WorkerID = @WorkerID;
END;
GO

/* ---------------------------- intg ---------------------------------- */
CREATE PROCEDURE intg.usp_Inbound_Purge @KeepDays int = 90
AS
BEGIN
    SET NOCOUNT ON;
    DELETE intg.InboundFile WHERE ProcessedAt < DATEADD(DAY, -@KeepDays, SYSDATETIME());
END;
GO
CREATE PROCEDURE intg.usp_ProcessInbound
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    DECLARE @id int, @p nvarchar(max), @wid int;
    DECLARE c CURSOR LOCAL FAST_FORWARD FOR
        SELECT InboundFileID, RawPayload FROM intg.InboundFile WHERE ProcessedAt IS NULL ORDER BY ReceivedAt;
    OPEN c; FETCH NEXT FROM c INTO @id, @p;
    WHILE @@FETCH_STATUS = 0
    BEGIN
        BEGIN TRY
            BEGIN TRAN;
            SET @wid = NULL;
            SELECT @wid = WorkerID FROM hr.Worker
            WHERE  REPLACE(SSN,'-','') = REPLACE(JSON_VALUE(@p,'$.person.taxId'),'-','');

            IF @wid IS NULL
            BEGIN
                INSERT hr.Worker (SSN, LastName, FirstName, DateOfBirth, HireDate, PreferredLang)
                SELECT j.taxId, j.lastName, j.firstName, j.birth, j.hire, ISNULL(j.lang,'EN')
                FROM   OPENJSON(@p, '$.person') WITH (taxId char(11), lastName varchar(50), firstName varchar(50),
                                                      birth date, hire date, lang char(2)) j;
                SET @wid = CAST(SCOPE_IDENTITY() AS int);
            END;

            INSERT hr.WorkAuthDoc (WorkerID, DocTypeCode, DocNumber, ExpirationDate, VerifiedBy, VerifiedAt)
            SELECT @wid, j.docType, UPPER(j.docNo), j.expires, 'INBOUND', SYSDATETIME()
            FROM   OPENJSON(@p, '$.i9') WITH (docType char(3), docNo varchar(20), expires date) j;

            IF JSON_VALUE(@p,'$.deposit.routing') IS NOT NULL
               AND NOT EXISTS (SELECT 1 FROM pay.DirectDeposit WHERE WorkerID = @wid)
                INSERT pay.DirectDeposit (WorkerID, RoutingNumber, AccountNumber, AccountType, ModifiedBy, ModifiedAt)
                VALUES (@wid, JSON_VALUE(@p,'$.deposit.routing'), JSON_VALUE(@p,'$.deposit.account'),
                        ISNULL(JSON_VALUE(@p,'$.deposit.type'),'C'), 'INBOUND', SYSDATETIME());

            UPDATE intg.InboundFile SET ProcessedAt = SYSDATETIME(), ResultText = CONCAT('OK ', @wid) WHERE InboundFileID = @id;
            COMMIT;
        END TRY
        BEGIN CATCH
            DECLARE @m nvarchar(1900) = ERROR_MESSAGE(), @n int = ERROR_NUMBER();
            IF XACT_STATE() <> 0 ROLLBACK;
            INSERT dbo.ErrorLog (ProcName, ErrorNumber, Message) VALUES (N'intg.usp_ProcessInbound', @n, CONCAT(N'File ', @id, N': ', @m));
            UPDATE intg.InboundFile SET ProcessedAt = SYSDATETIME(), ResultText = LEFT(CONCAT('FAILED ', @m), 400) WHERE InboundFileID = @id;
        END CATCH;
        FETCH NEXT FROM c INTO @id, @p;
    END;
    CLOSE c; DEALLOCATE c;
END;
GO

/* ---------------------------- pay ----------------------------------- */
CREATE PROCEDURE pay.usp_ACH_Build @PayPeriodID int, @BatchNo int
AS
BEGIN
    SET NOCOUNT ON;
    /* NACHA entry detail (type 6) records. Header, batch and control records are added by the package. */
    SELECT '6'
         + CASE d.AccountType WHEN 'S' THEN '32' ELSE '22' END
         + d.RoutingNumber
         + LEFT(d.AccountNumber + SPACE(17), 17)
         + RIGHT('0000000000' + CAST(CAST(ROUND(pc.NetPay * d.DepositPct, 0) AS bigint) AS varchar(10)), 10)
         + LEFT(CAST(w.WorkerID AS varchar(15)) + SPACE(15), 15)
         + LEFT(w.LastName + ' ' + w.FirstName + SPACE(22), 22)
         + '  0' + '12510574'
         + RIGHT('0000000' + CAST(ROW_NUMBER() OVER (ORDER BY pc.PayCheckID, d.PriorityNo) AS varchar(7)), 7) AS Rec
    FROM   pay.PayCheck pc
    JOIN   hr.Worker w         ON w.WorkerID = pc.WorkerID
    JOIN   pay.DirectDeposit d ON d.WorkerID = pc.WorkerID AND d.StatusCode = 'A'
    WHERE  pc.PayPeriodID = @PayPeriodID
      AND  pc.PayMethod = 'D'
      AND  d.AccountNumber <> ''
    ORDER  BY pc.PayCheckID, d.PriorityNo;
END;
GO
CREATE PROCEDURE pay.usp_Deduction_Set
    @WorkerID int, @DeductionCode varchar(6), @Amount decimal(9,2), @Pct decimal(5,2), @StartDate date
AS
BEGIN
    SET NOCOUNT ON;
    UPDATE pay.WorkerDeduction SET EndDate = DATEADD(DAY, -1, @StartDate)
    WHERE  WorkerID = @WorkerID AND DeductionCode = @DeductionCode AND EndDate IS NULL;
    INSERT pay.WorkerDeduction (WorkerID, DeductionCode, Amount, Pct, StartDate)
    VALUES (@WorkerID, @DeductionCode, @Amount, @Pct, @StartDate);
END;
GO
CREATE PROCEDURE pay.usp_DirectDeposit_DupCheck
AS
BEGIN
    SET NOCOUNT ON;
    SELECT d.RoutingNumber, d.AccountNumber, COUNT(DISTINCT d.WorkerID) AS Workers,
           STRING_AGG(CAST(d.WorkerID AS varchar(10)), ', ') AS WorkerIDs
    FROM   pay.DirectDeposit d
    WHERE  d.StatusCode = 'A' AND d.AccountNumber <> ''
    GROUP  BY d.RoutingNumber, d.AccountNumber
    HAVING COUNT(DISTINCT d.WorkerID) > 1;
END;
GO
CREATE PROCEDURE pay.usp_DirectDeposit_Get @WorkerID int
AS
BEGIN
    SET NOCOUNT ON;
    SELECT * FROM pay.vw_ActiveDeposit WHERE WorkerID = @WorkerID ORDER BY PriorityNo;
END;
GO
CREATE PROCEDURE pay.usp_DirectDeposit_Save
    @WorkerID int, @PriorityNo tinyint, @RoutingNumber char(9), @AccountNumber varchar(17),
    @AccountType char(1), @DepositPct decimal(5,2), @User varchar(40)
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    IF NOT EXISTS (SELECT 1 FROM ref.BankRouting WHERE RoutingNumber = @RoutingNumber AND AchEligible = 1)
        THROW 51010, 'Routing number not found or not ACH eligible.', 1;
    BEGIN TRAN;
        UPDATE pay.DirectDeposit
        SET    RoutingNumber = @RoutingNumber, AccountNumber = @AccountNumber, AccountType = @AccountType,
               DepositPct = @DepositPct, StatusCode = 'A', ModifiedBy = @User, ModifiedAt = SYSDATETIME()
        OUTPUT deleted.DirectDepositID, deleted.WorkerID, deleted.RoutingNumber, deleted.AccountNumber,
               deleted.AccountType, deleted.DepositPct, deleted.StatusCode, @User, SYSDATETIME()
        INTO   pay.DirectDepositHistory (DirectDepositID, WorkerID, RoutingNumber, AccountNumber,

… (the rest is in the original file)
```

## 04\_BBG\_HR\_column\_profile.csv

[Open the file](inputs/04_BBG_HR_column_profile.csv) · CSV table, 4 KB

| schema\_name | table\_name | column\_name | data\_type | row\_count | null\_count | distinct\_ci | distinct\_cs | distinct\_alnum\_upper | min\_len | max\_len | avg\_len | top\_value\_share\_pct | format\_patterns |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ref | BankRouting | RoutingNumber | char(9) | 17884 | 0 | 17884 | 17884 | 17884 | 9 | 9 | 9.0 | 0.01 | 999999999: 17884 |
| ref | BankRouting | BankName | varchar(80) | 17884 | 0 | 9127 | 9127 | 9127 | 5 | 64 | 23.4 | 1.92 |   |
| ref | Site | SiteCode | varchar(8) | 214 | 0 | 214 | 214 | 214 | 4 | 7 | 5.6 | 0.47 | AAA99: 151; AAAA99: 63 |
| hr | Worker | WorkerID | int | 412306 | 0 | 412306 | 412306 | 412306 |   |   |   |   |   |
| hr | Worker | SSN | char(11) | 412306 | 0 | 412306 | 412306 | 412291 | 11 | 11 | 11.0 | 0.00 | 999-99-9999: 409990; 999999999##: 2316   (# = trailing space) |
| hr | Worker | SSNLast4 | varchar(4) computed | 412306 | 0 | 10096 | 10096 | 10096 | 4 | 4 | 4.0 | 0.02 | 9999: 409990; 99##: 2316   (# = trailing space) |
| hr | Worker | LastName | varchar(50) | 412306 | 0 | 48210 | 48377 | 47966 | 2 | 34 | 7.1 | 1.84 |   |
| hr | Worker | FirstName | varchar(50) | 412306 | 0 | 21904 | 22011 | 21790 | 2 | 28 | 6.2 | 1.37 |   |
| hr | Worker | MiddleName | varchar(30) | 412306 | 268114 | 9318 | 9318 | 9318 | 1 | 24 | 3.9 | 3.11 |   |
| hr | Worker | DateOfBirth | date | 412306 | 0 | 19204 | 19204 | 19204 |   |   |   | 0.09 | min 1934-02-11; max 2011-06-30 |
| hr | Worker | Email | varchar(120) | 412306 | 171420 | 236902 | 236902 | 236902 | 9 | 71 | 23.8 | 0.01 |   |
| hr | Worker | MobilePhone | varchar(16) | 412306 | 20118 | 371406 | 371406 | 371406 | 10 | 14 | 12.2 | 0.02 |   |
| hr | Worker | PostalCode | varchar(10) | 412306 | 3307 | 2188 | 2188 | 2188 | 5 | 10 | 5.2 | 6.4 |   |
| hr | Worker | HireDate | date | 412306 | 0 | 3391 | 3391 | 3391 |   |   |   | 1.26 |   |
| hr | Worker | SeparationDate | date | 412306 | 61874 | 1702 | 1702 | 1702 |   |   |   | 2.05 |   |
| hr | Worker | StatusCode | char(1) | 412306 | 0 | 5 | 5 | 5 | 1 | 1 | 1.0 | 78.1 | S: 322010; I: 51833; A: 34706; P: 2914; H: 843 |
| hr | WorkAuthDoc | DocNumber | varchar(20) | 538012 | 0 | 529640 | 533217 | 529118 | 7 | 17 | 9.8 | 0.00 | A999999999: 301442; A99999999: 96810; 999999999: 88415; other: 51345; contains lower case: 3912; contains - or space: 1106 |
| hr | WorkAuthDoc | DocTypeCode | char(3) | 538012 | 0 | 14 | 14 | 14 | 3 | 3 | 3.0 | 41.7 |   |
| hr | WorkAuthDoc | ExpirationDate | date | 538012 | 118806 | 6402 | 6402 | 6402 |   |   |   | 0.31 |   |
| hr | MedicalRestriction | RestrictionNotes | nvarchar(max) | 27214 | 0 | 26380 | 26380 | 26380 | 11 | 3906 | 418.0 | 0.21 |   |
| hr | MedicalRestriction | EndDate | date | 27214 | 3106 | 1844 | 1844 | 1844 |   |   |   | 0.4 |   |
| hr | DrugScreen | ResultCode | char(1) | 688940 | 0 | 5 | 5 | 5 | 1 | 1 | 1.0 | 94.1 | N: 648293; D: 17913; X: 12401; P: 8267; R: 2066 |
| hr | DrugScreen | LabRef | varchar(16) | 688940 | 0 | 688940 | 688940 | 688940 | 10 | 12 | 11.1 | 0.00 |   |
| hr | DrugScreen | CollectedOn | date | 688940 | 0 | 1731 | 1731 | 1731 |   |   |   | 0.22 |   |
| hr | Placement | JobCode | varchar(10) | 1204477 | 0 | 96 | 96 | 96 | 4 | 8 | 5.3 | 18.8 |   |
| pay | DirectDeposit | RoutingNumber | char(9) | 498377 | 0 | 611 | 611 | 611 | 9 | 9 | 9.0 | 17.8 | 999999999: 498377 |
| pay | DirectDeposit | AccountNumber | varchar(17) | 498377 | 0 | 483911 | 483911 | 483702 | 0 | 17 | 10.3 | 0.41 | digits only: 494868; contains - or space: 1466; empty string: 2043 |
| pay | DirectDeposit | AccountType | char(1) | 498377 | 0 | 2 | 2 | 2 | 1 | 1 | 1.0 | 83.6 |   |
| pay | DirectDeposit | StatusCode | char(1) | 498377 | 0 | 3 | 3 | 3 | 1 | 1 | 1.0 | 71.2 |   |
| pay | DirectDepositHistory | RoutingNumber | char(9) | 6904118 | 0 | 688 | 688 | 688 | 9 | 9 | 9.0 | 16.9 | 999999999: 6904118 |
| pay | DirectDepositHistory | AccountNumber | varchar(17) | 6904118 | 0 | 1918233 | 1918233 | 1917006 | 0 | 17 | 10.2 | 0.66 | digits only: 6836211; contains - or space: 22340; empty string: 45567 |
| pay | GarnishmentOrder | DebtorSSN | char(9) | 38116 | 0 | 24907 | 24907 | 24907 | 9 | 9 | 9.0 | 0.03 | 999999999: 38116 |
| pay | GarnishmentOrder | CaseNumber | varchar(30) | 38116 | 0 | 37702 | 37790 | 37655 | 6 | 22 | 12.9 | 0.02 |   |
| pay | GarnishmentOrder | WorkerID | int | 38116 | 1187 | 23955 | 23955 | 23955 |   |   |   | 0.03 |   |
| pay | GarnishmentOrder | OrderType | varchar(12) | 38116 | 0 | 4 | 4 | 4 | 4 | 8 | 6.6 | 52.3 |   |
| pay | W2Staging | SSN | varchar(9) | 184220 | 0 | 131562 | 131562 | 131562 | 9 | 9 | 9.0 | 0.00 | 999999999: 184220   (tax years 2024, 2025) |
| pay | WorkerDeduction | DeductionCode | varchar(6) | 903118 | 0 | 27 | 27 | 27 | 3 | 6 | 4.1 | 22.5 |   |
| intg | InboundFile | RawPayload | nvarchar(max) | 41350 | 0 | 41350 | 41350 | 41350 | 1204 | 48810 | 3120.0 | 0.00 | JSON: 41350 |
| intg | InboundFile | ResultText | varchar(400) | 41350 | 12 | 40118 | 40118 | 40118 | 9 | 311 | 11.8 | 0.01 | OK n: 40903; FAILED text: 435 |
| dbo | WorkerAudit | AuditXml | xml | 58214906 | 0 |   |   |   |   |   |   |   | XML type, not profiled |
| dbo | ErrorLog | Message | nvarchar(2000) | 61277 | 0 | 60894 | 60894 | 60894 | 14 | 1204 | 161.0 | 0.05 | by ProcName: hr.usp\_Worker\_Insert 8812; intg.usp\_ProcessInbound 2207; (null) 50258 |
| dbo | Worker\_bak\_20240611 | SSN | char(11) | 371940 | 0 | 371940 | 371940 | 371926 | 11 | 11 | 11.0 | 0.00 | 999-99-9999: 369588; 999999999##: 2352 |
| dbo | Worker\_bak\_20240611 | DateOfBirth | date | 371940 | 0 | 19011 | 19011 | 19011 |   |   |   | 0.09 |   |

## 05\_BBG\_HR\_capacity\_and\_backups.xlsx

[Open the file](inputs/05_BBG_HR_capacity_and_backups.xlsx) · Excel workbook, 12 KB

**Sheet: Tables**

| sys.dm\_db\_partition\_stats, SQL-PRD-11.BBG\_HR, 2026-01-09 17:10 |   |   |   |   |   |
|---|---|---|---|---|---|
| Schema | Table | Rows | Data MB | Index MB | Total MB |
| hr | Worker | 412306 | 196 | 171 | 367 |
| hr | WorkerContact | 288402 | 31 | 6 | 37 |
| hr | WorkAuthDoc | 538012 | 62 | 39 | 101 |
| hr | MedicalRestriction | 27214 | 29 | 2 | 31 |
| hr | DrugScreen | 688940 | 48 | 47 | 95 |
| hr | Placement | 1204477 | 97 | 88 | 185 |
| pay | DirectDeposit | 498377 | 47 | 36 | 83 |
| pay | DirectDepositHistory | 6904118 | 652 | 221 | 873 |
| pay | GarnishmentOrder | 38116 | 8 | 3 | 11 |
| pay | PayPeriod | 251 | 1 | 0 | 1 |
| pay | PayCheck | 9412660 | 702 | 411 | 1113 |
| pay | PayCheckLine | 71033904 | 5180 | 1702 | 6882 |
| pay | WorkerDeduction | 903118 | 60 | 0 | 60 |
| pay | W2Staging | 184220 | 25 | 0 | 25 |
| intg | InboundFile | 41350 | 268 | 1 | 269 |
| dbo | WorkerAudit | 58214906 | 175104 | 2240 | 177344 |
| dbo | ErrorLog | 61277 | 24 | 0 | 24 |
| dbo | Worker\_bak\_20240611 | 371940 | 58 | 0 | 58 |
| dbo | AppSetting | 88 | 1 | 0 | 1 |
| ref | BankRouting | 17884 | 3 | 0 | 3 |
| ref | Site | 214 | 1 | 0 | 1 |
| ref | DocType | 14 | 1 | 0 | 1 |
| ref | DeductionCode | 27 | 1 | 0 | 1 |
| cdc | pay\_DirectDeposit\_CT | 37914 | 5 | 1 | 6 |
| sys | fulltext ftc\_BBG | 27214 | 0 | 12 | 12 |
|   | TOTAL |   | 182604 | 4980 | 187584 |

**Sheet: WorkerAudit by year**

| dbo.WorkerAudit, rows by YEAR(ChangedAt) |   |   |   |
|---|---|---|---|
| Year | Rows | Data MB | Note |
| 2021 | 9102440 | 27379 | from 2021-04-05 |
| 2022 | 12188907 | 36663 |   |
| 2023 | 12006318 | 36114 |   |
| 2024 | 12414552 | 37342 |   |
| 2025 | 12197306 | 36688 |   |
| 2026 | 305383 | 919 | to 2026-01-09 |

**Sheet: Volumes**

| Server | Volume | Use | Size GB | Used GB | Free GB | Note |
|---|---|---|---|---|---|---|
| SQL-PRD-11 | E: | BBG\_HR data | 300 | 204 | 96 | Array full. No expansion before the June 2026 refresh (REQ-20417). JP |
| SQL-PRD-11 | L: | BBG\_HR log | 80 | 22 | 58 |   |
| SQL-PRD-11 | T: | tempdb | 120 | 31 | 89 | shared with two other client databases |
| SQL-PRD-12 | E: | BBG\_HR data | 300 | 204 | 96 | must match SQL-PRD-11 |
| SQL-PRD-12 | L: | BBG\_HR log | 80 | 22 | 58 |   |
| SQL-RPT-03 | E: | BBG\_HR\_RPT data | 150 | 39 | 111 |   |
| SQL-UAT-02 | E: | BBG\_HR\_UAT data | 300 | 211 | 89 |   |
| APP-ETL-02 | D: | packages, work files | 500 | 118 | 382 |   |
| BKP-01 | Z: | disk backup pool | 24000 | 17350 | 6650 | all clients |

**Sheet: Month-end backups**

| Object store bucket lr-bbg-monthend. Lock is compliance mode: no account, including storage admin, can shorten it or delete before the date shown. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| File | Backup date | Type | Size GB | TDE certificate | Immutability | Locked until |
| BBG\_HR\_ME\_20210430.bak | 2021-04-30 | Full, compressed | 21.9 | BBG\_TDE\_2021 | Object lock, compliance mode | 2028-04-30 |
| BBG\_HR\_ME\_20210531.bak | 2021-05-31 | Full, compressed | 23.2 | BBG\_TDE\_2021 | Object lock, compliance mode | 2028-05-31 |
| BBG\_HR\_ME\_20210630.bak | 2021-06-30 | Full, compressed | 24.8 | BBG\_TDE\_2021 | Object lock, compliance mode | 2028-06-30 |
| BBG\_HR\_ME\_20210731.bak | 2021-07-31 | Full, compressed | 25.4 | BBG\_TDE\_2021 | Object lock, compliance mode | 2028-07-31 |
| BBG\_HR\_ME\_20210831.bak | 2021-08-31 | Full, compressed | 26.6 | BBG\_TDE\_2021 | Object lock, compliance mode | 2028-08-31 |
| BBG\_HR\_ME\_20210930.bak | 2021-09-30 | Full, compressed | 27.8 | BBG\_TDE\_2021 | Object lock, compliance mode | 2028-09-30 |
| BBG\_HR\_ME\_20211031.bak | 2021-10-31 | Full, compressed | 28.5 | BBG\_TDE\_2021 | Object lock, compliance mode | 2028-10-31 |
| BBG\_HR\_ME\_20211130.bak | 2021-11-30 | Full, compressed | 30 | BBG\_TDE\_2021 | Object lock, compliance mode | 2028-11-30 |
| BBG\_HR\_ME\_20211231.bak | 2021-12-31 | Full, compressed | 31.3 | BBG\_TDE\_2021 | Object lock, compliance mode | 2028-12-31 |
| BBG\_HR\_ME\_20220131.bak | 2022-01-31 | Full, compressed | 32.6 | BBG\_TDE\_2021 | Object lock, compliance mode | 2029-01-31 |
| BBG\_HR\_ME\_20220228.bak | 2022-02-28 | Full, compressed | 32.9 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-02-28 |
| BBG\_HR\_ME\_20220331.bak | 2022-03-31 | Full, compressed | 34.3 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-03-31 |
| BBG\_HR\_ME\_20220430.bak | 2022-04-30 | Full, compressed | 35.2 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-04-30 |
| BBG\_HR\_ME\_20220531.bak | 2022-05-31 | Full, compressed | 37.2 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-05-31 |
| BBG\_HR\_ME\_20220630.bak | 2022-06-30 | Full, compressed | 38.2 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-06-30 |
| BBG\_HR\_ME\_20220731.bak | 2022-07-31 | Full, compressed | 38.6 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-07-31 |
| BBG\_HR\_ME\_20220831.bak | 2022-08-31 | Full, compressed | 40.8 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-08-31 |
| BBG\_HR\_ME\_20220930.bak | 2022-09-30 | Full, compressed | 41.9 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-09-30 |
| BBG\_HR\_ME\_20221031.bak | 2022-10-31 | Full, compressed | 42.7 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-10-31 |
| BBG\_HR\_ME\_20221130.bak | 2022-11-30 | Full, compressed | 43.8 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-11-30 |
| BBG\_HR\_ME\_20221231.bak | 2022-12-31 | Full, compressed | 44.4 | BBG\_TDE\_2022 | Object lock, compliance mode | 2029-12-31 |
| BBG\_HR\_ME\_20230131.bak | 2023-01-31 | Full, compressed | 45.4 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-01-31 |
| BBG\_HR\_ME\_20230228.bak | 2023-02-28 | Full, compressed | 47.1 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-02-28 |
| BBG\_HR\_ME\_20230331.bak | 2023-03-31 | Full, compressed | 47.7 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-03-31 |
| BBG\_HR\_ME\_20230430.bak | 2023-04-30 | Full, compressed | 49 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-04-30 |
| BBG\_HR\_ME\_20230531.bak | 2023-05-31 | Full, compressed | 50.2 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-05-31 |
| BBG\_HR\_ME\_20230630.bak | 2023-06-30 | Full, compressed | 51.1 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-06-30 |
| BBG\_HR\_ME\_20230731.bak | 2023-07-31 | Full, compressed | 52.7 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-07-31 |
| BBG\_HR\_ME\_20230831.bak | 2023-08-31 | Full, compressed | 53.8 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-08-31 |
| BBG\_HR\_ME\_20230930.bak | 2023-09-30 | Full, compressed | 55.5 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-09-30 |
| BBG\_HR\_ME\_20231031.bak | 2023-10-31 | Full, compressed | 56.2 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-10-31 |
| BBG\_HR\_ME\_20231130.bak | 2023-11-30 | Full, compressed | 57.5 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-11-30 |
| BBG\_HR\_ME\_20231231.bak | 2023-12-31 | Full, compressed | 58.5 | BBG\_TDE\_2022 | Object lock, compliance mode | 2030-12-31 |
| BBG\_HR\_ME\_20240131.bak | 2024-01-31 | Full, compressed | 59.8 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-01-31 |
| BBG\_HR\_ME\_20240229.bak | 2024-02-29 | Full, compressed | 60.7 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-02-28 |
| BBG\_HR\_ME\_20240331.bak | 2024-03-31 | Full, compressed | 61.6 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-03-31 |
| BBG\_HR\_ME\_20240430.bak | 2024-04-30 | Full, compressed | 63.6 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-04-30 |
| BBG\_HR\_ME\_20240531.bak | 2024-05-31 | Full, compressed | 64.8 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-05-31 |
| BBG\_HR\_ME\_20240630.bak | 2024-06-30 | Full, compressed | 65.7 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-06-30 |
| BBG\_HR\_ME\_20240731.bak | 2024-07-31 | Full, compressed | 66.7 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-07-31 |
| BBG\_HR\_ME\_20240831.bak | 2024-08-31 | Full, compressed | 67.4 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-08-31 |
| BBG\_HR\_ME\_20240930.bak | 2024-09-30 | Full, compressed | 68.4 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-09-30 |
| BBG\_HR\_ME\_20241031.bak | 2024-10-31 | Full, compressed | 69.6 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-10-31 |
| BBG\_HR\_ME\_20241130.bak | 2024-11-30 | Full, compressed | 70.5 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-11-30 |
| BBG\_HR\_ME\_20241231.bak | 2024-12-31 | Full, compressed | 72.5 | BBG\_TDE\_2022 | Object lock, compliance mode | 2031-12-31 |
| BBG\_HR\_ME\_20250131.bak | 2025-01-31 | Full, compressed | 73.2 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-01-31 |
| BBG\_HR\_ME\_20250228.bak | 2025-02-28 | Full, compressed | 74.9 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-02-28 |
| BBG\_HR\_ME\_20250331.bak | 2025-03-31 | Full, compressed | 75.4 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-03-31 |
| BBG\_HR\_ME\_20250430.bak | 2025-04-30 | Full, compressed | 77.3 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-04-30 |
| BBG\_HR\_ME\_20250531.bak | 2025-05-31 | Full, compressed | 78.3 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-05-31 |
| BBG\_HR\_ME\_20250630.bak | 2025-06-30 | Full, compressed | 78.4 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-06-30 |
| BBG\_HR\_ME\_20250731.bak | 2025-07-31 | Full, compressed | 79.8 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-07-31 |
| BBG\_HR\_ME\_20250831.bak | 2025-08-31 | Full, compressed | 81.8 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-08-31 |
| BBG\_HR\_ME\_20250930.bak | 2025-09-30 | Full, compressed | 82.4 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-09-30 |
| BBG\_HR\_ME\_20251031.bak | 2025-10-31 | Full, compressed | 84.1 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-10-31 |
| BBG\_HR\_ME\_20251130.bak | 2025-11-30 | Full, compressed | 84.6 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-11-30 |
| BBG\_HR\_ME\_20251231.bak | 2025-12-31 | Full, compressed | 85.3 | BBG\_TDE\_2022 | Object lock, compliance mode | 2032-12-31 |

**Sheet: Other backups**

| Type | Schedule | Retention | Target | Encrypted by |
|---|---|---|---|---|
| Full | Nightly 22:00 | 35 days | BKP-01 Z:\\BBG\_HR\\full | TDE (BBG\_TDE\_2022) |
| Log | Every 15 minutes | 35 days | BKP-01 Z:\\BBG\_HR\\log | TDE (BBG\_TDE\_2022) |
| Month-end full | Last day of month 23:30 | 7 years | Object store lr-bbg-monthend | TDE (BBG\_TDE\_2022) |
| BBG\_HR\_RPT full | Nightly 21:00 | 14 days | BKP-01 Z:\\BBG\_HR\_RPT | TDE (RPT\_TDE) |
| BBG\_HR\_UAT | none |   |   |   |

## 06\_application\_and\_server\_inventory.xlsx

[Open the file](inputs/06_application_and_server_inventory.xlsx) · Excel workbook, 11 KB

**Sheet: Applications**

| App ID | Application | Runs on | Data access | Connection (secrets removed) | Who can change it | Touches | Notes |
|---|---|---|---|---|---|---|---|
| A-01 | Workforce Portal | APP-WEB-01..04 | .NET 8, Microsoft.Data.SqlClient 5.1. Stored procedures only, typed parameters. | Server=BBG-LSN;Database=BBG\_HR;Integrated Security=true;MultiSubnetFailover=true | Application Development (Rosa Burns) | hr, pay | Used by help desk, placement desk, compliance, payroll, and site supervisors. |
| A-02 | VoiceLink IVR 7.4 | APP-IVR-01 (Windows Server 2019) | Microsoft JDBC Driver 12.4, CallableStatement on hr.usp\_IVR\_Verify. Last4 bound with setString, DOB with setDate. | jdbc:sqlserver://BBG-LSN:1433;databaseName=BBG\_HR;encrypt=true;integratedSecurity=true | Vendor product. Code and call signature fixed until release 8.0 (September 2026). URL properties and driver settings are ours. | hr.usp\_IVR\_Verify only | About 1,900 calls a day. Worker keys last four and date of birth to hear schedule and pay. |
| A-03 | Timeclock gateway | APP-TC-01, -02 | ODBC Driver 17 | Driver={ODBC Driver 17 for SQL Server};Server=BBG-LSN;Database=BBG\_HR | Application Development | hr.usp\_Worker\_TouchPunch, hr.usp\_Site\_List | Up to 70,000 punches a day in season, 24x7. |
| A-04 | GarnDesk | 6 clerk desktops | VB6, ADO over SQL Server Native Client 11. SQL built in the program with literal values. | Provider=SQLNCLI11;Server=BBG-LSN;Database=BBG\_HR | Nobody. Source is lost. Being replaced by the Portal garnishment module, release date 20 April 2026. | pay.GarnishmentOrder read/write; hr.Worker read (name by SSN) | Payroll Operations (Doris Crabtree). Case lookup is LIKE on any part of the number; the new module takes the whole number. |
| A-05 | SSIS packages | SQL-PRD-11 (msdb, run by SQL Agent) | SSIS 2019, OLE DB source and destination | Provider=MSOLEDBSQL;Server=.;Database=BBG\_HR | Integration (Lars Choi) | see job export | Service account LR\\svc-sqlagent. SSIS catalog also installed on APP-ETL-02, not used by BBG yet. |
| A-06 | Report server | SQL-RPT-03 | SSRS 2019 over BBG\_HR\_RPT | Data Source=SQL-RPT-03;Initial Catalog=BBG\_HR\_RPT | Integration | replicated tables | Reports R-101 to R-131. Client users via VPN. |
| A-07 | FraudWatch feed | SQL-PRD-11 to vendor SFTP | SSIS, reads cdc.pay\_DirectDeposit\_CT | see A-05 | Integration | CDC change table | Sends WorkerID, change time, routing, account (PGP file) nightly. Vendor scores rapid account changes. |

**Sheet: Report server reports**

| Report | Name | Fields used | Run by | Schedule |
|---|---|---|---|---|
| R-101 | Placements by site and shift | Placement, Site, Worker name | Melissa Graham | Daily 06:30 |
| R-104 | Hours and pieces summary | PayCheck, Site | Melissa Graham | Weekly |
| R-109 | New hires and separations | Worker name, HireDate, SeparationDate | Melissa Graham | Weekly |
| R-114 | Worker census by site and age band | rpt.usp\_Census | Melissa Graham | Monthly, 1st |
| R-118 | Net pay by site | PayCheck, Placement | Melissa Graham | Weekly |
| R-122 | Documents expiring in 90 days | WorkAuthDoc DocTypeCode, ExpirationDate, Worker name | Latah Ridge compliance | Weekly |
| R-131 | Headcount by county | Placement, Site | Melissa Graham | Monthly |

**Sheet: Servers**

| Server | Role | OS | Local Administrators | Notes |
|---|---|---|---|---|
| SQL-PRD-11 | SQL Server 2019, AG primary | Windows Server 2019 | LR\\DBA-Team; LR\\Server-Ops | Physical, no VBS/TPM attestation |
| SQL-PRD-12 | SQL Server 2019, AG secondary | Windows Server 2019 | LR\\DBA-Team; LR\\Server-Ops | Physical, no VBS/TPM attestation |
| SQL-RPT-03 | SQL Server 2019, reporting | Windows Server 2019 | LR\\DBA-Team; LR\\Server-Ops |   |
| SQL-UAT-02 | SQL Server 2019, UAT | Windows Server 2019 | LR\\DBA-Team; LR\\AppDev | BBG\_HR\_UAT |
| APP-WEB-01..04 | Portal web farm | Windows Server 2022 | LR\\Web-Ops | HSM client installed |
| APP-IVR-01 | VoiceLink IVR | Windows Server 2019 | LR\\Telephony | HSM client installed |
| APP-TC-01, -02 | Timeclock gateway | Windows Server 2022 | LR\\Web-Ops |   |
| APP-ETL-02 | SSIS catalog, work files | Windows Server 2022 | LR\\ETL-Admins; LR\\DBA-Team | HSM client not installed |
| BKP-01 | Backup server | Windows Server 2022 | LR\\Server-Ops; LR\\DBA-Team | Disk pool, share \\\\BKP-01\\dba |
| SEC-PAW-03 | Information Security admin workstation | Windows 11 Enterprise | LR\\InfoSec-Admins | HSM client installed; SqlServer PowerShell module 22.1 |

**Sheet: Groups and custodians**

| Group or role | Members | Note |
|---|---|---|
| LR\\DBA-Team | Brian Hansen (manager) + 7 DBAs | sysadmin on all SQL Servers |
| LR\\ETL-Admins | Lars Choi + 3 integration developers |   |
| LR\\Server-Ops | Joe Phillips + 11 |   |
| LR\\Web-Ops | 9 members |   |
| LR\\Telephony | 4 members |   |
| LR\\InfoSec-Admins | Michelle Murphy + 5 |   |
| HSM key custodian, primary | Michelle Murphy | HSM pair, Information Security. CNG provider. |
| HSM key custodian, alternate | Brian Hansen | named 2023-08, SEC-118 |
| Service account password, svc-sqlagent | LR\\DBA-Team |   |
| Service account password, svc-etl (APP-ETL-02) | LR\\DBA-Team | created 2025-10, not used yet |

**Sheet: SQL certificates**

| Server | Certificate | Used for | Created | Expires | Private key backup |
|---|---|---|---|---|---|
| SQL-PRD-11, -12 | BBG\_TDE\_2021 | TDE, superseded 2022-02 | 2021-03-18 | 2022-03-18 | \\\\BKP-01\\dba\\certs\\BBG\_TDE\_2021.pvk |
| SQL-PRD-11, -12 | BBG\_TDE\_2022 | TDE, current | 2022-02-11 | 2027-02-11 | \\\\BKP-01\\dba\\certs\\BBG\_TDE\_2022.pvk |
| SQL-RPT-03 | RPT\_TDE | TDE, all reporting databases | 2022-05-02 | 2027-05-02 | \\\\BKP-01\\dba\\certs\\RPT\_TDE.pvk |
| SQL-UAT-02 | BBG\_TDE\_2022 | opens production backups for the UAT refresh | 2022-03-04 | 2027-02-11 | as above |

## 07\_change\_calendar\_2026.xlsx

[Open the file](inputs/07_change_calendar_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Windows**

| Production outage windows, second and fourth Sunday. Payroll, portal, IVR and timeclock may be down only inside a window. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Window | Date | Day | Start (Spokane local) | End (Spokane local) | Scope | Status | Comment |
| MW-26-01 | 2026-01-11 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Held | OS patching SQL-PRD-11/12 completed |
| MW-26-02 | 2026-01-25 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Closed, freeze F-26-01 |   |
| MW-26-03 | 2026-02-08 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Closed, freeze F-26-01 |   |
| MW-26-04 | 2026-02-22 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Open |   |
| MW-26-05 | 2026-03-08 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Open |   |
| MW-26-06 | 2026-03-22 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Open |   |
| MW-26-07 | 2026-04-12 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Open |   |
| MW-26-08 | 2026-04-26 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Open |   |
| MW-26-09 | 2026-05-10 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Open |   |
| MW-26-10 | 2026-05-24 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Open |   |
| MW-26-11 | 2026-06-14 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Open |   |
| MW-26-12 | 2026-06-28 | Sunday | 01:00 | 05:00 | SQL-PRD-11, SQL-PRD-12, BBG applications | Open |   |

**Sheet: Freezes**

| Freeze | From | To | Scope | Reason |
|---|---|---|---|---|
| F-26-01 | 2026-01-02 | 2026-02-08 | All production database and application changes, BBG | Year-end: W-2s due to workers and SSA Monday 2 February, corrections week after |
| F-26-02 | 2026-03-31 | 2026-04-08 | Payroll modules | Quarter close |

**Sheet: Weekly payroll cycle**

| Day | Time | Step |
|---|---|---|
| Monday | 06:00 | Duplicate-account check |
| Tuesday | 20:00 | Garnishment match |
| Wednesday | 18:00 | ACH file built and sent to bank |
| Friday |   | Pay date |
| Daily | 05:30 | Minors-on-site report |
| Every 15 min |   | Inbound new-hire files |

**Sheet: Change rules**

| Rule | Text |
|---|---|
| CR-1 | Outage work starts and ends inside the window, including smoke test and sign-off. |
| CR-2 | Every change has a backout that also finishes inside the window, counted from the go/no-go point. |
| CR-3 | Standard allowances for BBG: 20 min opening steps (log backup, AG check, apps down); 25 min index, constraint and code deployment; 40 min smoke test and sign-off. 85 min in all, on top of data movement. |
| CR-4 | No change goes to production until UAT regression is signed off. |
| CR-5 | Changes that cause no outage may run outside a window when no freeze is in force. |
| CR-6 | Submit to the change board at least 10 calendar days ahead. |

## 08\_sql\_agent\_jobs.txt

[Open the file](inputs/08_sql_agent_jobs.txt) · text, 8 KB

```
SQL Server Agent job export      server: SQL-PRD-11      filter: BBG_HR      taken: 2026-01-09 17:22
All jobs run on SQL-PRD-11 (and fail over to SQL-PRD-12) unless stated. SSIS packages are stored in msdb on the same server.
==============================================================================================================

Job       : BBG - 010 Backup full nightly
Schedule  : Daily 22:00
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:31:08
Command   :
    BACKUP DATABASE BBG_HR TO DISK = N'\\BKP-01\BBG_HR\full\BBG_HR_$(ESCAPE_SQUOTE(DATE)).bak' WITH COMPRESSION, CHECKSUM, INIT;
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 011 Backup log
Schedule  : Every 15 min
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:00:22
Command   :
    BACKUP LOG BBG_HR TO DISK = N'\\BKP-01\BBG_HR\log\BBG_HR_$(ESCAPE_SQUOTE(DATE))_$(ESCAPE_SQUOTE(TIME)).trn' WITH COMPRESSION, CHECKSUM;
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 012 Backup month-end to object store
Schedule  : Last day of month 23:30
Run as    : LR\svc-sqlagent
Type      : CmdExec
Last run  : OK, duration 01:12:40
Note      : retention set by bucket policy, 7 years
Command   :
    D:\ops\monthend_copy.cmd BBG_HR lr-bbg-monthend
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 020 Inbound new hires
Schedule  : Every 15 min
Run as    : LR\svc-sqlagent
Type      : T-SQL + SSIS
Last run  : OK, duration 00:00:41
Command   :
    step 1  dtexec /SQL "\BBG\InboundPickup"   -- SFTP pickup, writes intg.InboundFile.RawPayload
    step 2  EXEC BBG_HR.intg.usp_ProcessInbound;
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 021 Inbound purge
Schedule  : Sunday 06:00
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:00:09
Command   :
    EXEC BBG_HR.intg.usp_Inbound_Purge @KeepDays = 90;
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 030 ACH build and send
Schedule  : Wednesday 18:00
Run as    : LR\svc-sqlagent
Type      : SSIS
Last run  : OK, duration 00:06:15
Note      : do not rerun without Doris
Command   :
    dtexec /SQL "\BBG\AchBuild"   -- OLE DB source: EXEC pay.usp_ACH_Build ?, ?   -> \\APP-ETL-02\out$\ach\*.ach.pgp  -> bank SFTP
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 031 Duplicate account check
Schedule  : Monday 06:00
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:00:07
Note      : history kept in msdb, no cleanup job
Command   :
    EXEC msdb.dbo.sp_send_dbmail @profile_name = N'LR-Ops', @recipients = N'payroll-ops@latahridge.com',
         @subject = N'BBG duplicate deposit accounts', @query = N'EXEC BBG_HR.pay.usp_DirectDeposit_DupCheck;',
         @attach_query_result_as_file = 1, @query_attachment_filename = N'dup_accounts.txt';
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 032 Garnishment match
Schedule  : Tuesday 20:00
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:00:05
Command   :
    EXEC BBG_HR.pay.usp_Garnishment_Match;
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 033 FraudWatch feed
Schedule  : Daily 02:30
Run as    : LR\svc-sqlagent
Type      : SSIS
Last run  : OK, duration 00:01:50
Command   :
    dtexec /SQL "\BBG\FraudWatchFeed"   -- SELECT from cdc.fn_cdc_get_all_changes_pay_DirectDeposit(...)  -> PGP -> vendor SFTP
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 040 Minors on site
Schedule  : Daily 05:30
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:00:03
Command   :
    EXEC msdb.dbo.sp_send_dbmail @profile_name = N'LR-Ops', @recipients = N'bbg-supervisors@latahridge.com',
         @subject = N'Minors on site today', @query = N'EXEC BBG_HR.hr.usp_Report_Minors;', @attach_query_result_as_file = 1,
         @query_attachment_filename = N'minors.txt';
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 050 W-2 load and extract
Schedule  : On demand (January, corrections February)
Run as    : LR\svc-sqlagent
Type      : T-SQL + SSIS
Last run  : OK, duration 00:19:33
Note      : last run 2026-01-08, 92,771 forms
Command   :
    step 1  EXEC BBG_HR.pay.usp_W2_Load @TaxYear = 2025;
    step 2  dtexec /SQL "\BBG\W2Extract"   -- EXEC pay.usp_W2_Extract ? -> EFW2 file
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 060 Deactivate idle workers
Schedule  : Daily 03:15
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:00:04
Command   :
    UPDATE BBG_HR.hr.Worker SET StatusCode = 'I', ModifiedAt = SYSDATETIME()
    WHERE StatusCode = 'A' AND LastPunchAt < DATEADD(DAY, -60, SYSDATETIME());
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 070 Index and statistics maintenance
Schedule  : Saturday 23:00
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:48:27
Command   :
    EXECUTE master.dbo.IndexOptimize @Databases = 'BBG_HR', @UpdateStatistics = 'ALL';
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 071 CHECKDB
Schedule  : Saturday 20:00
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 01:22:10
Command   :
    DBCC CHECKDB (BBG_HR) WITH NO_INFOMSGS, ALL_ERRORMSGS;
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 072 ErrorLog purge
Schedule  : Monthly, 2nd
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:00:01
Command   :
    EXEC BBG_HR.dbo.usp_ErrorLog_Purge @KeepDays = 400;
--------------------------------------------------------------------------------------------------------------

Job       : BBG - 080 Refresh UAT from production
Schedule  : First Saturday 08:00
Run as    : LR\svc-sqlagent
Type      : T-SQL (runs on SQL-UAT-02)
Last run  : OK, duration 02:41:52
Note      : last run 2026-01-03
Command   :
    RESTORE DATABASE BBG_HR_UAT FROM DISK = N'\\BKP-01\BBG_HR\full\<latest>.bak' WITH REPLACE, MOVE N'BBG_HR' TO N'E:\BBG_HR_UAT.mdf', MOVE N'BBG_HR_log' TO N'L:\BBG_HR_UAT.ldf';
    ALTER AUTHORIZATION ON DATABASE::BBG_HR_UAT TO sa;
--------------------------------------------------------------------------------------------------------------

Job       : cdc.BBG_HR_capture
Schedule  : Continuous
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : Running, duration -
Command   :
    EXEC sys.sp_MScdc_capture_job;
--------------------------------------------------------------------------------------------------------------

Job       : cdc.BBG_HR_cleanup
Schedule  : Daily 02:00
Run as    : LR\svc-sqlagent
Type      : T-SQL
Last run  : OK, duration 00:00:02
Command   :
    EXEC sys.sp_MScdc_cleanup_job;   -- retention 14400 min
--------------------------------------------------------------------------------------------------------------

Job       : SQL-PRD-11-BBG_HR-PUB_BBG_RPT-SQL-RPT-03-4
Schedule  : Continuous
Run as    : LR\svc-sqlagent
Type      : Replication Distributor
Last run  : Running, duration -
Command   :
    -Subscriber [SQL-RPT-03] -SubscriberDB [BBG_HR_RPT] -Publisher [SQL-PRD-11] -PublisherDB [BBG_HR] -Publication [PUB_BBG_RPT] -Continuous
--------------------------------------------------------------------------------------------------------------
```

## 09\_encryption\_pilot\_20260108.log

[Open the file](inputs/09_encryption_pilot_20260108.log) · log, 2 KB

```
# Column encryption timing pilot, SQL-UAT-02, scratch database BBG_AE_PILOT
# Thursday 2026-01-08, L. Choi. Sample rows copied from UAT, constraints and indexes left off.
# Run from LR-WS-0417 with a throwaway test certificate. All columns Randomized, for timing only.
# Storage and network on UAT measured within 5% of production in the November benchmark.
# Command form: Set-SqlColumnEncryption -ColumnEncryptionSettings $s -InputObject $db -LogFileDirectory D:\ae\log
# Default (offline) approach. Table is unavailable while it runs. -UseOnlineApproach not timed.

09:02:11  BEGIN  hr.Worker
          columns   SSN, SSNLast4 (as ordinary column), DateOfBirth
          rows      103,000
09:04:40  END    hr.Worker   elapsed 00:02:29   status Success

09:09:06  BEGIN  hr.WorkAuthDoc
          columns   DocNumber
          rows      134,500
09:11:13  END    hr.WorkAuthDoc   elapsed 00:02:07   status Success

09:15:17  BEGIN  hr.DrugScreen
          columns   ResultCode
          rows      172,200
09:17:58  END    hr.DrugScreen   elapsed 00:02:41   status Success

09:22:36  BEGIN  hr.MedicalRestriction
          columns   RestrictionNotes
          rows      6,800
09:23:48  END    hr.MedicalRestriction   elapsed 00:01:12   status Success

09:28:34  BEGIN  intg.InboundFile
          columns   RawPayload
          rows      10,300
09:31:05  END    intg.InboundFile   elapsed 00:02:31   status Success

09:35:33  BEGIN  pay.DirectDeposit
          columns   RoutingNumber, AccountNumber
          rows      124,600
09:37:41  END    pay.DirectDeposit   elapsed 00:02:08   status Success

09:41:46  BEGIN  pay.DirectDepositHistory
          columns   RoutingNumber, AccountNumber
          rows      1,725,000
10:11:03  END    pay.DirectDepositHistory   elapsed 00:29:17   status Success

# Decrypt pass on pay.DirectDeposit and hr.Worker took the same time as encrypt, within a few seconds.
# One run did all columns of a table together. Test certificate deleted 14:20. Scratch database dropped 14:31.
```

## 10\_FW\_BBG\_Addendum\_3\_readiness\_input.eml

[Open the file](inputs/10_FW_BBG_Addendum_3_readiness_input.eml) · email, 4 KB

```
From: Brian Hansen <brian.hansen@latahridge.com>
To: Database Services <dbservices@latahridge.com>
Cc: Michelle Murphy <michelle.murphy@latahridge.com>, Keith Holmes <keith.holmes@latahridge.com>
Date: Mon, 12 Jan 2026 08:31:00 -0800
Subject: FW: BBG Addendum 3, readiness input

Everything I collected for BBG is below and in the folder. Schema, modules and jobs are script-outs from Friday. I am out until the 26th, so use what is here. Standard allowances and backout rule are on the calendar workbook.

Brian

-----Original Message-----
From: Rosa Burns
Sent: Friday, January 9, 2026 4:12 PM
To: Brian Hansen
Subject: RE: BBG Addendum 3, readiness input

Brian,

Portal: 19 screens and the data layer. We can have a build in UAT on Friday, February 20 if I get final column types and procedure signatures by January 30. Regression is two weeks, sign-off Friday, March 6. I can't shorten it, the same testers are closing W-2 corrections. That regression covers Portal, VoiceLink and Lars's packages together, so nothing is signed off separately.

Any screen can read rows and filter or format them in the web tier if the database can no longer do it. Up to about 5,000 rows on a screen is comfortable.

Document number lookup: the screen will not submit without the full number. It has been that way since 2022.

VoiceLink: vendor will not touch code before 8.0. I can change the JDBC URL and drop in settings or DLLs on APP-IVR-01 any time.

Garnishment module stays at April 20. No room to pull it in.

Rosa

-----Original Message-----
From: Lars Choi
Sent: Friday, January 9, 2026 2:47 PM
To: Brian Hansen
Subject: RE: BBG Addendum 3, readiness input

Pilot log attached. For the packages I can rewrite ACH, inbound, FraudWatch, duplicate check, minors and garnishment match as small .NET 8 console jobs or script tasks, and have them in UAT with Rosa's build on February 20. W-2 can wait until autumn, nothing runs after the February corrections until next January.

FraudWatch only needs to know that a deposit record changed, when, and the new routing and account. They don't care how we detect it.

Lars

-----Original Message-----
From: Doris Crabtree
Sent: Thursday, January 8, 2026 11:20 AM
To: Brian Hansen
Subject: RE: BBG Addendum 3, readiness input

GarnDesk is used all day by six clerks. 40 to 60 new orders a week. A clerk keys the SSN off the court paper, GarnDesk pulls the name from the worker file, clerk saves. There is a Worker ID box you can fill in by hand but nobody does, the Tuesday job fills it. A writ has to be answered within 20 days and we are the ones who pay if we miss. All six also have the Portal open.

Doris

-----Original Message-----
From: Michelle Murphy
Sent: Wednesday, January 7, 2026 3:05 PM
To: Brian Hansen
Subject: RE: BBG Addendum 3, readiness input

My side: the HSM pair through its CNG provider is my default home for master keys on this. Certificates are also possible, my team issues those and can load them non-exportable. No cloud key vault, the addendum keeps keys in our buildings. Secure enclaves are out for 2026: the SQL hosts can't attest and there is no budget to replace them.

One of us needs to be in the room for anything that uses a production key. Tell me dates and I'll staff it.

Michelle

-----Original Message-----
From: Joe Phillips
Sent: Wednesday, January 7, 2026 9:38 AM
To: Brian Hansen
Subject: RE: BBG Addendum 3, readiness input

96 GB free on the data volume, both nodes. That's it until the June array. Month-end backups sit under compliance lock for seven years and nobody can lift it, me included, and neither can the vendor. Sizes and file list are in the workbook.

Joe
```
