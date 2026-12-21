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
