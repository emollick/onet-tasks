/****** Object scripts for database [RimClaims]    Script Date: 11/6/2026 4:12:37 PM ******/
/****** Server: RBA-SQL01   SQL Server 2019 Standard (15.0.4410)   ClaimWright build 11.4.2 ******/
/****** Scripted: schemas, tables, views, procedures, triggers. Permissions are in the separate export. ******/
USE [RimClaims]
GO
/****** Object:  Schemas ******/
CREATE SCHEMA [mbr] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [grp] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [prv] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [clm] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [pay] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [fin] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [edi] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [aud] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [adm] AUTHORIZATION [dbo]
GO
CREATE SCHEMA [rpt] AUTHORIZATION [RIMROCK\e1008]
GO

/* ==================== mbr : members and eligibility ==================== */
CREATE TABLE [mbr].[Member](
	[MemberID] [int] IDENTITY(200001,1) NOT NULL CONSTRAINT [PK_Member] PRIMARY KEY CLUSTERED,
	[SubscriberID] [int] NULL,
	[GroupNo] [char](4) NOT NULL,
	[SSN] [char](9) NULL,
	[LastName] [varchar](40) NOT NULL,
	[FirstName] [varchar](30) NOT NULL,
	[DOB] [date] NOT NULL,
	[Sex] [char](1) NULL,
	[RelationCode] [char](2) NOT NULL,
	[Addr1] [varchar](50) NULL,
	[City] [varchar](30) NULL,
	[State] [char](2) NULL,
	[Zip] [char](5) NULL,
	[Phone] [varchar](14) NULL,
	[Email] [varchar](80) NULL,
	[EffDate] [date] NOT NULL,
	[TermDate] [date] NULL,
	[Status] [char](1) NOT NULL DEFAULT ('A')
)
GO
CREATE TABLE [mbr].[Enrollment](
	[EnrollmentID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL REFERENCES [mbr].[Member]([MemberID]),
	[PlanCode] [varchar](8) NOT NULL,
	[TierCode] [char](2) NOT NULL,
	[EffDate] [date] NOT NULL,
	[TermDate] [date] NULL,
	[ReasonCode] [char](3) NULL,
	[EnteredBy] [sysname] NOT NULL DEFAULT (suser_sname()),
	[EnteredAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime())
)
GO
CREATE TABLE [mbr].[EligibilityHistory](
	[HistID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[AsOfDate] [date] NOT NULL,
	[Status] [char](1) NOT NULL,
	[PlanCode] [varchar](8) NULL,
	[SourceBatchID] [int] NULL
)
GO
CREATE TABLE [mbr].[CoordBenefit](
	[COBID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[OtherCarrier] [varchar](60) NOT NULL,
	[OtherPolicyNo] [varchar](30) NULL,
	[PrimaryFlag] [bit] NOT NULL,
	[EffDate] [date] NOT NULL,
	[TermDate] [date] NULL
)
GO
CREATE TABLE [mbr].[ContactLog](
	[ContactID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[CallType] [char](3) NOT NULL,
	[ClaimID] [int] NULL,
	[NoteText] [varchar](2000) NULL,
	[LoggedBy] [sysname] NOT NULL DEFAULT (suser_sname()),
	[LoggedAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime())
)
GO
CREATE TABLE [mbr].[IdCardRequest](
	[RequestID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[RequestedBy] [sysname] NOT NULL DEFAULT (suser_sname()),
	[RequestedAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime()),
	[MailedDate] [date] NULL
)
GO

/* ==================== grp : employer groups and plan setup ==================== */
CREATE TABLE [grp].[PlanGroup](
	[GroupNo] [char](4) NOT NULL PRIMARY KEY,
	[GroupName] [varchar](80) NOT NULL,
	[EIN] [char](9) NULL,
	[PlanYearStart] [date] NOT NULL,
	[FundingType] [char](2) NOT NULL,
	[RunDay] [char](3) NOT NULL DEFAULT ('TUE'),
	[Status] [char](1) NOT NULL
)
GO
CREATE TABLE [grp].[PlanBenefit](
	[GroupNo] [char](4) NOT NULL,
	[PlanCode] [varchar](8) NOT NULL,
	[BenefitCode] [varchar](10) NOT NULL,
	[Deductible] [money] NULL,
	[Coinsurance] [decimal](4,3) NULL,
	[Copay] [money] NULL,
	[OOPMax] [money] NULL,
	[EffDate] [date] NOT NULL,
	CONSTRAINT [PK_PlanBenefit] PRIMARY KEY ([GroupNo],[PlanCode],[BenefitCode],[EffDate])
)
GO
CREATE TABLE [grp].[RateTier](
	[GroupNo] [char](4) NOT NULL,
	[PlanCode] [varchar](8) NOT NULL,
	[TierCode] [char](2) NOT NULL,
	[MonthlyRate] [money] NOT NULL,
	[EffDate] [date] NOT NULL
)
GO
CREATE TABLE [grp].[StopLossPolicy](
	[PolicyID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[CarrierCode] [char](4) NOT NULL,
	[SpecificDeductible] [money] NOT NULL,
	[AggregateFactor] [decimal](5,2) NULL,
	[PolicyStart] [date] NOT NULL,
	[PolicyEnd] [date] NOT NULL
)
GO
CREATE TABLE [grp].[GroupContact](
	[ContactID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[ContactName] [varchar](60) NOT NULL,
	[Title] [varchar](40) NULL,
	[Phone] [varchar](14) NULL,
	[Email] [varchar](80) NULL
)
GO
CREATE TABLE [grp].[Broker](
	[BrokerID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BrokerName] [varchar](80) NOT NULL,
	[GroupNo] [char](4) NULL,
	[CommissionPct] [decimal](5,3) NULL
)
GO

/* ==================== prv : providers ==================== */
CREATE TABLE [prv].[Provider](
	[ProviderID] [int] IDENTITY(5001,1) NOT NULL PRIMARY KEY,
	[NPI] [char](10) NOT NULL,
	[ProviderName] [varchar](80) NOT NULL,
	[Specialty] [varchar](10) NULL,
	[RemitAddr1] [varchar](50) NULL,
	[RemitCity] [varchar](30) NULL,
	[RemitState] [char](2) NULL,
	[RemitZip] [char](5) NULL,
	[PayMethod] [char](3) NOT NULL DEFAULT ('CHK'),
	[Status] [char](1) NOT NULL DEFAULT ('A')
)
GO
CREATE TABLE [prv].[ProviderLocation](
	[LocationID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ProviderID] [int] NOT NULL,
	[Addr1] [varchar](50) NOT NULL,
	[City] [varchar](30) NOT NULL,
	[State] [char](2) NOT NULL,
	[Zip] [char](5) NOT NULL,
	[Phone] [varchar](14) NULL
)
GO
CREATE TABLE [prv].[ProviderNetwork](
	[ProviderID] [int] NOT NULL,
	[NetworkCode] [varchar](8) NOT NULL,
	[EffDate] [date] NOT NULL,
	[TermDate] [date] NULL
)
GO
CREATE TABLE [prv].[FeeSchedule](
	[NetworkCode] [varchar](8) NOT NULL,
	[ProcCode] [char](5) NOT NULL,
	[AllowedAmt] [money] NOT NULL,
	[EffDate] [date] NOT NULL
)
GO
CREATE TABLE [prv].[ProviderW9](
	[ProviderID] [int] NOT NULL PRIMARY KEY,
	[TIN] [char](9) NOT NULL,
	[TINType] [char](1) NOT NULL,
	[LegalName] [varchar](80) NOT NULL,
	[W9Date] [date] NULL
)
GO
CREATE TABLE [prv].[ProviderBank](
	[ProviderID] [int] NOT NULL PRIMARY KEY,
	[RoutingNo] [char](9) NOT NULL,
	[AccountNo] [varchar](17) NOT NULL,
	[AcctType] [char](1) NOT NULL,
	[EffDate] [date] NOT NULL,
	[LastChangedBy] [sysname] NOT NULL,
	[LastChangedAt] [datetime2](0) NOT NULL
)
GO
CREATE TABLE [prv].[BankChangeRequest](
	[RequestID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ProviderID] [int] NOT NULL,
	[RoutingNo] [char](9) NOT NULL,
	[AccountNo] [varchar](17) NOT NULL,
	[AcctType] [char](1) NOT NULL,
	[CallbackPhone] [varchar](14) NULL,
	[SubmittedBy] [sysname] NOT NULL,
	[SubmittedAt] [datetime2](0) NOT NULL,
	[DecidedBy] [sysname] NULL,
	[DecidedAt] [datetime2](0) NULL,
	[Decision] [char](1) NULL
)
GO

/* ==================== clm : claims ==================== */
CREATE TABLE [clm].[Claim](
	[ClaimID] [int] IDENTITY(7000001,1) NOT NULL PRIMARY KEY,
	[ClaimNo] [varchar](15) NOT NULL,
	[MemberID] [int] NOT NULL REFERENCES [mbr].[Member]([MemberID]),
	[GroupNo] [char](4) NOT NULL,
	[ProviderID] [int] NOT NULL REFERENCES [prv].[Provider]([ProviderID]),
	[ServiceFrom] [date] NOT NULL,
	[ServiceTo] [date] NOT NULL,
	[ReceivedDate] [date] NOT NULL,
	[BilledAmt] [money] NOT NULL,
	[AllowedAmt] [money] NULL,
	[PlanPaysAmt] [money] NULL,
	[ClaimStatus] [varchar](10) NOT NULL DEFAULT ('OPEN'),	-- OPEN, PEND, APPROVED, DENIED, PAID
	[AssignedTo] [sysname] NULL,
	[AdjudicatedBy] [sysname] NULL,
	[AdjudicatedAt] [datetime2](0) NULL
)
GO
CREATE TABLE [clm].[ClaimLine](
	[ClaimID] [int] NOT NULL,
	[LineNo] [smallint] NOT NULL,
	[ProcCode] [char](5) NOT NULL,
	[Modifier] [char](2) NULL,
	[Units] [smallint] NOT NULL,
	[BilledAmt] [money] NOT NULL,
	[AllowedAmt] [money] NULL,
	[PlanPaysAmt] [money] NULL,
	[MemberOwes] [money] NULL,
	[RemarkCode] [varchar](6) NULL,
	CONSTRAINT [PK_ClaimLine] PRIMARY KEY ([ClaimID],[LineNo])
)
GO
CREATE TABLE [clm].[ClaimDiagnosis](
	[ClaimID] [int] NOT NULL,
	[Seq] [tinyint] NOT NULL,
	[DxCode] [varchar](8) NOT NULL,
	CONSTRAINT [PK_ClaimDiagnosis] PRIMARY KEY ([ClaimID],[Seq])
)
GO
CREATE TABLE [clm].[ClaimNote](
	[NoteID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ClaimID] [int] NOT NULL,
	[NoteText] [varchar](4000) NOT NULL,
	[CreatedBy] [sysname] NOT NULL DEFAULT (suser_sname()),
	[CreatedAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime())
)
GO
CREATE TABLE [clm].[ClaimImage](
	[ImageID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ClaimID] [int] NOT NULL,
	[DocType] [varchar](10) NOT NULL,
	[ImageData] [varbinary](max) NULL
)
GO
CREATE TABLE [clm].[ClaimHold](
	[ClaimID] [int] NOT NULL,
	[HoldCode] [char](3) NOT NULL,
	[PlacedBy] [sysname] NOT NULL,
	[PlacedAt] [datetime2](0) NOT NULL,
	[ReleasedAt] [datetime2](0) NULL
)
GO
CREATE TABLE [clm].[Appeal](
	[AppealID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ClaimID] [int] NOT NULL,
	[ReceivedDate] [date] NOT NULL,
	[Level] [tinyint] NOT NULL DEFAULT (1),
	[Reason] [varchar](2000) NULL,
	[Decision] [char](1) NULL,
	[DecidedBy] [sysname] NULL,
	[DecidedDate] [date] NULL
)
GO
CREATE TABLE [clm].[PriorAuth](
	[AuthID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[MemberID] [int] NOT NULL,
	[GroupNo] [char](4) NOT NULL,
	[ProviderID] [int] NOT NULL,
	[DxCode] [varchar](8) NULL,
	[ProcCode] [char](5) NULL,
	[UnitsApproved] [smallint] NULL,
	[Decision] [char](1) NULL,
	[NurseNote] [varchar](4000) NULL,
	[EnteredBy] [sysname] NOT NULL DEFAULT (suser_sname())
)
GO
CREATE TABLE [clm].[Accumulator](
	[MemberID] [int] NOT NULL,
	[PlanYear] [smallint] NOT NULL,
	[DeductibleMet] [money] NOT NULL,
	[OOPMet] [money] NOT NULL,
	[RebuiltAt] [datetime2](0) NOT NULL,
	CONSTRAINT [PK_Accumulator] PRIMARY KEY ([MemberID],[PlanYear])
)
GO
CREATE TABLE [clm].[Subrogation](
	[SubroID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ClaimID] [int] NOT NULL,
	[ThirdParty] [varchar](80) NULL,
	[AccidentDate] [date] NULL,
	[RecoveredAmt] [money] NULL,
	[Status] [char](1) NOT NULL
)
GO

/* ==================== pay : check runs, payments, claims bank account ==================== */
CREATE TABLE [pay].[CheckRun](
	[RunID] [int] IDENTITY(3001,1) NOT NULL PRIMARY KEY,
	[RunDate] [date] NOT NULL,
	[BuiltBy] [sysname] NOT NULL,
	[BuiltAt] [datetime2](0) NOT NULL,
	[ReleasedBy] [sysname] NULL,
	[ReleasedAt] [datetime2](0) NULL,
	[RunStatus] [char](1) NOT NULL DEFAULT ('B')	-- B built, R released, X cancelled
)
GO
CREATE TABLE [pay].[CheckRunItem](
	[RunID] [int] NOT NULL,
	[ItemNo] [int] NOT NULL,
	[ClaimID] [int] NULL,
	[GroupNo] [char](4) NOT NULL,
	[ProviderID] [int] NULL,
	[PayeeName] [varchar](80) NOT NULL,
	[Amount] [money] NOT NULL,
	CONSTRAINT [PK_CheckRunItem] PRIMARY KEY ([RunID],[ItemNo])
)
GO
CREATE TABLE [pay].[Payment](
	[PaymentID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[RunID] [int] NOT NULL,
	[ClaimID] [int] NULL,
	[GroupNo] [char](4) NOT NULL,
	[ProviderID] [int] NULL,
	[PayeeName] [varchar](80) NOT NULL,
	[Amount] [money] NOT NULL,
	[PayMethod] [char](3) NOT NULL,
	[CheckOrTraceNo] [varchar](15) NULL,
	[PaidDate] [date] NOT NULL,
	[PayStatus] [char](1) NOT NULL DEFAULT ('I')	-- I issued, C cleared, V void
)
GO
CREATE TABLE [pay].[BankAccount](
	[BankAcctID] [int] NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NULL,
	[BankName] [varchar](50) NOT NULL,
	[RoutingNo] [char](9) NOT NULL,
	[AccountNo] [varchar](17) NOT NULL,
	[NextCheckNo] [int] NOT NULL
)
GO
CREATE TABLE [pay].[AchFile](
	[AchFileID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[RunID] [int] NOT NULL,
	[FileBody] [varchar](max) NOT NULL,
	[CreatedAt] [datetime2](0) NOT NULL DEFAULT (sysdatetime()),
	[SentAt] [datetime2](0) NULL
)
GO
CREATE TABLE [pay].[PositivePay](
	[PosPayID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[RunID] [int] NOT NULL,
	[CheckNo] [varchar](15) NOT NULL,
	[PayeeName] [varchar](80) NOT NULL,
	[Amount] [money] NOT NULL,
	[SentAt] [datetime2](0) NULL
)
GO
CREATE TABLE [pay].[BankRec](
	[RecID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BankAcctID] [int] NOT NULL,
	[PeriodEnd] [date] NOT NULL,
	[BankBalance] [money] NOT NULL,
	[BookBalance] [money] NOT NULL,
	[ReconciledBy] [sysname] NOT NULL,
	[ReconciledAt] [datetime2](0) NOT NULL
)
GO
CREATE TABLE [pay].[Form1099](
	[TaxYear] [smallint] NOT NULL,
	[ProviderID] [int] NOT NULL,
	[TIN] [char](9) NOT NULL,
	[LegalName] [varchar](80) NOT NULL,
	[Box6Amt] [money] NOT NULL,
	[BuiltAt] [datetime2](0) NOT NULL
)
GO

/* ==================== fin : client billing and funding ==================== */
CREATE TABLE [fin].[Invoice](
	[InvoiceID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[BillMonth] [date] NOT NULL,
	[TotalAmt] [money] NOT NULL,
	[PaidAmt] [money] NOT NULL DEFAULT (0),
	[InvStatus] [char](1) NOT NULL DEFAULT ('O')
)
GO
CREATE TABLE [fin].[InvoiceLine](
	[InvoiceID] [int] NOT NULL,
	[LineNo] [smallint] NOT NULL,
	[FeeCode] [varchar](8) NOT NULL,
	[Units] [int] NOT NULL,
	[Rate] [money] NOT NULL,
	[Amount] [money] NOT NULL
)
GO
CREATE TABLE [fin].[AdminFee](
	[GroupNo] [char](4) NOT NULL,
	[FeeCode] [varchar](8) NOT NULL,
	[Rate] [money] NOT NULL,
	[EffDate] [date] NOT NULL
)
GO
CREATE TABLE [fin].[FundingRequest](
	[FundingID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[RequestDate] [date] NOT NULL,
	[Amount] [money] NOT NULL,
	[ClaimCount] [int] NOT NULL,
	[CreatedBy] [sysname] NOT NULL
)
GO
CREATE TABLE [fin].[FundingReceipt](
	[ReceiptID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[GroupNo] [char](4) NOT NULL,
	[ReceiptDate] [date] NOT NULL,
	[Amount] [money] NOT NULL,
	[Reference] [varchar](30) NULL,
	[PostedBy] [sysname] NOT NULL
)
GO
CREATE TABLE [fin].[GLExport](
	[GLExportID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[Period] [char](6) NOT NULL,
	[Source] [varchar](10) NOT NULL,
	[GroupNo] [char](4) NULL,
	[Amount] [money] NOT NULL
)
GO

/* ==================== edi : electronic files in and out ==================== */
CREATE TABLE [edi].[TradingPartner](
	[PartnerID] [varchar](15) NOT NULL PRIMARY KEY,
	[PartnerName] [varchar](80) NOT NULL,
	[GroupNo] [char](4) NULL,
	[FileTypes] [varchar](30) NOT NULL
)
GO
CREATE TABLE [edi].[LoadBatch](
	[BatchID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[PartnerID] [varchar](15) NOT NULL,
	[FileType] [char](3) NOT NULL,
	[FileName] [varchar](120) NOT NULL,
	[ReceivedAt] [datetime2](0) NOT NULL,
	[BatchStatus] [char](1) NOT NULL DEFAULT ('N')
)
GO
CREATE TABLE [edi].[Raw834](
	[RowID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BatchID] [int] NOT NULL,
	[SegmentNo] [int] NOT NULL,
	[SegmentText] [varchar](512) NOT NULL
)
GO
CREATE TABLE [edi].[Raw837](
	[RowID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BatchID] [int] NOT NULL,
	[SegmentNo] [int] NOT NULL,
	[SegmentText] [varchar](512) NOT NULL
)
GO
CREATE TABLE [edi].[Out835](
	[OutID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[RunID] [int] NOT NULL,
	[PartnerID] [varchar](15) NOT NULL,
	[FileBody] [varchar](max) NOT NULL,
	[SentAt] [datetime2](0) NULL
)
GO
CREATE TABLE [edi].[LoadError](
	[ErrorID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[BatchID] [int] NOT NULL,
	[SegmentNo] [int] NOT NULL,
	[ErrorText] [varchar](200) NOT NULL,
	[FixedText] [varchar](512) NULL,
	[FixedBy] [sysname] NULL
)
GO

/* ==================== aud : audit ==================== */
CREATE TABLE [aud].[ChangeLog](
	[ChangeID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ChangedAt] [datetime2](3) NOT NULL DEFAULT (sysdatetime()),
	[ChangedBy] [sysname] NOT NULL,
	[TableName] [sysname] NOT NULL,
	[KeyValue] [varchar](40) NOT NULL,
	[ColumnName] [sysname] NOT NULL,
	[OldValue] [varchar](4000) NULL,
	[NewValue] [varchar](4000) NULL
)
GO
CREATE TABLE [aud].[LoginHistory](
	[LoginHistID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[LoginName] [sysname] NOT NULL,
	[AppName] [varchar](128) NULL,
	[LoginAt] [datetime2](0) NOT NULL
)
GO
CREATE TABLE [aud].[ReportRun](
	[ReportRunID] [bigint] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[ReportName] [varchar](80) NOT NULL,
	[RunBy] [sysname] NOT NULL,
	[RunAt] [datetime2](0) NOT NULL
)
GO

/* ==================== adm : settings ==================== */
CREATE TABLE [adm].[SystemSetting](
	[SettingName] [varchar](50) NOT NULL PRIMARY KEY,
	[SettingValue] [varchar](200) NULL
)
GO
CREATE TABLE [adm].[CodeSet](
	[CodeType] [varchar](10) NOT NULL,
	[Code] [varchar](10) NOT NULL,
	[Descr] [varchar](120) NOT NULL
)
GO
CREATE TABLE [adm].[LetterTemplate](
	[LetterCode] [varchar](10) NOT NULL PRIMARY KEY,
	[Title] [varchar](80) NOT NULL,
	[Body] [varchar](max) NOT NULL
)
GO
CREATE TABLE [adm].[StaffMemberLink](
	[LoginName] [sysname] NOT NULL,			-- e.g. RIMROCK\e1017
	[MemberID] [int] NOT NULL,				-- self, spouse or dependent, in any group we administer
	[Relationship] [char](2) NOT NULL,
	[UpdatedAt] [datetime2](0) NOT NULL,
	CONSTRAINT [PK_StaffMemberLink] PRIMARY KEY ([LoginName],[MemberID])
)
GO
CREATE TABLE [adm].[JobLog](
	[JobLogID] [int] IDENTITY(1,1) NOT NULL PRIMARY KEY,
	[JobName] [varchar](60) NOT NULL,
	[StartedAt] [datetime2](0) NOT NULL,
	[EndedAt] [datetime2](0) NULL,
	[Outcome] [varchar](200) NULL
)
GO

/* ==================== rpt : Rimrock reporting (local, not ClaimWright) ==================== */
CREATE TABLE [rpt].[ClaimLagSnapshot](
	[GroupNo] [char](4) NOT NULL,
	[ServiceMonth] [date] NOT NULL,
	[PaidMonth] [date] NOT NULL,
	[ClaimCount] [int] NOT NULL,
	[PlanPaid] [money] NOT NULL
)
GO
CREATE TABLE [rpt].[MonthlyPaid](
	[GroupNo] [char](4) NOT NULL,
	[PaidMonth] [date] NOT NULL,
	[ClaimCount] [int] NOT NULL,
	[PlanPaid] [money] NOT NULL
)
GO

/* ==================== dbo ==================== */
CREATE TABLE [dbo].[Member_bak_20260311](
	[MemberID] [int] NOT NULL,
	[SubscriberID] [int] NULL,
	[GroupNo] [char](4) NOT NULL,
	[SSN] [char](9) NULL,
	[LastName] [varchar](40) NOT NULL,
	[FirstName] [varchar](30) NOT NULL,
	[DOB] [date] NOT NULL,
	[Addr1] [varchar](50) NULL,
	[City] [varchar](30) NULL,
	[State] [char](2) NULL,
	[Zip] [char](5) NULL
)
GO
CREATE TABLE [dbo].[SchemaVersion](
	[BuildNo] [varchar](12) NOT NULL,
	[AppliedAt] [datetime2](0) NOT NULL
)
GO

/* ============================================================================ */
/*  VIEWS (rpt)                                                                  */
/* ============================================================================ */
CREATE VIEW [rpt].[vClaimLag] AS
SELECT s.GroupNo, g.GroupName, s.ServiceMonth, s.PaidMonth, s.ClaimCount, s.PlanPaid
FROM rpt.ClaimLagSnapshot s JOIN grp.PlanGroup g ON g.GroupNo = s.GroupNo
GO
CREATE VIEW [rpt].[vPaidByGroup] AS
SELECT p.GroupNo, g.GroupName, DATEFROMPARTS(YEAR(p.PaidDate), MONTH(p.PaidDate), 1) AS PaidMonth,
       COUNT(*) AS Payments, SUM(p.Amount) AS PaidAmt
FROM pay.Payment p JOIN grp.PlanGroup g ON g.GroupNo = p.GroupNo
WHERE p.PayStatus <> 'V'
GROUP BY p.GroupNo, g.GroupName, DATEFROMPARTS(YEAR(p.PaidDate), MONTH(p.PaidDate), 1)
GO
CREATE VIEW [rpt].[vFundingByGroup] AS
SELECT f.GroupNo, g.GroupName, f.RequestDate, f.Amount AS Requested, f.ClaimCount,
       (SELECT SUM(r.Amount) FROM fin.FundingReceipt r WHERE r.GroupNo = f.GroupNo AND r.ReceiptDate BETWEEN f.RequestDate AND DATEADD(day, 10, f.RequestDate)) AS Received
FROM fin.FundingRequest f JOIN grp.PlanGroup g ON g.GroupNo = f.GroupNo
GO
CREATE VIEW [rpt].[vOpenInvoices] AS
SELECT i.InvoiceID, i.GroupNo, g.GroupName, i.BillMonth, i.TotalAmt, i.PaidAmt, i.TotalAmt - i.PaidAmt AS Balance
FROM fin.Invoice i JOIN grp.PlanGroup g ON g.GroupNo = i.GroupNo
WHERE i.InvStatus = 'O'
GO
CREATE VIEW [rpt].[vCheckRegister] AS
SELECT p.PaymentID, p.RunID, p.PaidDate, p.PayMethod, p.CheckOrTraceNo, p.GroupNo, p.PayeeName, p.Amount, p.PayStatus,
       r.BuiltBy, r.ReleasedBy
FROM pay.Payment p JOIN pay.CheckRun r ON r.RunID = p.RunID
GO
CREATE VIEW [rpt].[vBankRecStatus] AS
SELECT b.BankName, RIGHT(b.AccountNo, 4) AS AcctLast4, r.PeriodEnd, r.BankBalance, r.BookBalance,
       r.BankBalance - r.BookBalance AS Variance, r.ReconciledBy, r.ReconciledAt
FROM pay.BankRec r JOIN pay.BankAccount b ON b.BankAcctID = r.BankAcctID
GO
CREATE VIEW [rpt].[vExaminerProductivity] AS
SELECT c.AdjudicatedBy, CAST(c.AdjudicatedAt AS date) AS WorkDate, COUNT(*) AS Claims, SUM(c.BilledAmt) AS Billed
FROM clm.Claim c WHERE c.AdjudicatedBy IS NOT NULL
GROUP BY c.AdjudicatedBy, CAST(c.AdjudicatedAt AS date)
GO
CREATE VIEW [rpt].[vHighCostClaimants] AS
SELECT m.MemberID, m.SSN, m.LastName, m.FirstName, m.DOB, c.GroupNo, MIN(d.DxCode) AS PrimaryDx,
       SUM(c.PlanPaysAmt) AS PlanPaid
FROM clm.Claim c JOIN mbr.Member m ON m.MemberID = c.MemberID
     LEFT JOIN clm.ClaimDiagnosis d ON d.ClaimID = c.ClaimID AND d.Seq = 1
WHERE c.ClaimStatus = 'PAID' AND c.ServiceFrom >= DATEADD(year, -1, CAST(GETDATE() AS date))
GROUP BY m.MemberID, m.SSN, m.LastName, m.FirstName, m.DOB, c.GroupNo
HAVING SUM(c.PlanPaysAmt) >= 50000
GO
CREATE VIEW [rpt].[vStopLossNotice] AS
SELECT s.CarrierCode, s.PolicyID, c.GroupNo, c.MemberID, YEAR(m.DOB) AS BirthYear, m.RelationCode, MIN(d.DxCode) AS PrimaryDx,
       SUM(c.PlanPaysAmt) AS PlanPaid, s.SpecificDeductible
FROM clm.Claim c JOIN mbr.Member m ON m.MemberID = c.MemberID
     JOIN grp.StopLossPolicy s ON s.GroupNo = c.GroupNo AND c.ServiceFrom BETWEEN s.PolicyStart AND s.PolicyEnd
     LEFT JOIN clm.ClaimDiagnosis d ON d.ClaimID = c.ClaimID AND d.Seq = 1
WHERE c.ClaimStatus IN ('PAID','APPROVED')
GROUP BY s.CarrierCode, s.PolicyID, c.GroupNo, c.MemberID, YEAR(m.DOB), m.RelationCode, s.SpecificDeductible
HAVING SUM(c.PlanPaysAmt) >= s.SpecificDeductible * 0.5
GO
CREATE VIEW [rpt].[vEligibilityCensus] AS
SELECT m.GroupNo, m.MemberID, m.SubscriberID, m.SSN, m.LastName, m.FirstName, m.DOB, m.Sex, m.RelationCode, m.Zip,
       e.PlanCode, e.TierCode, e.EffDate, e.TermDate
FROM mbr.Member m JOIN mbr.Enrollment e ON e.MemberID = m.MemberID
WHERE m.Status = 'A'
GO
CREATE VIEW [rpt].[vClaimDetail] AS
SELECT c.ClaimID, c.MemberID, c.GroupNo, m.DOB, m.Sex, c.ProviderID, c.ServiceFrom, l.ProcCode, d.DxCode,
       l.BilledAmt, l.AllowedAmt, l.PlanPaysAmt, c.ClaimStatus
FROM clm.Claim c JOIN clm.ClaimLine l ON l.ClaimID = c.ClaimID JOIN mbr.Member m ON m.MemberID = c.MemberID
     LEFT JOIN clm.ClaimDiagnosis d ON d.ClaimID = c.ClaimID AND d.Seq = 1
GO
CREATE VIEW [rpt].[vProviderPaid] AS
SELECT p.ProviderID, v.ProviderName, w.TIN, YEAR(p.PaidDate) AS PaidYear, SUM(p.Amount) AS PaidAmt
FROM pay.Payment p JOIN prv.Provider v ON v.ProviderID = p.ProviderID LEFT JOIN prv.ProviderW9 w ON w.ProviderID = p.ProviderID
WHERE p.PayStatus <> 'V'
GROUP BY p.ProviderID, v.ProviderName, w.TIN, YEAR(p.PaidDate)
GO
CREATE VIEW [rpt].[vBankChanges] AS
SELECT a.ChangedAt, a.ChangedBy, a.KeyValue AS ProviderID, v.ProviderName, a.ColumnName,
       RIGHT(a.OldValue, 4) AS OldLast4, RIGHT(a.NewValue, 4) AS NewLast4
FROM aud.ChangeLog a LEFT JOIN prv.Provider v ON v.ProviderID = TRY_CAST(a.KeyValue AS int)
WHERE a.TableName = 'prv.ProviderBank'
GO

/* ============================================================================ */
/*  STORED PROCEDURES                                                            */
/* ============================================================================ */
/****** mbr ******/
CREATE PROCEDURE [mbr].[usp_GetMember] @MemberID int AS
SET NOCOUNT ON
SELECT MemberID, SubscriberID, GroupNo, RIGHT(SSN, 4) AS SSNLast4, LastName, FirstName, DOB, Sex, RelationCode,
       Addr1, City, State, Zip, Phone, Email, EffDate, TermDate, Status
FROM mbr.Member WHERE MemberID = @MemberID
SELECT PlanCode, TierCode, EffDate, TermDate FROM mbr.Enrollment WHERE MemberID = @MemberID ORDER BY EffDate DESC
SELECT PlanYear, DeductibleMet, OOPMet FROM clm.Accumulator WHERE MemberID = @MemberID
GO
CREATE PROCEDURE [mbr].[usp_GetMemberFull] @MemberID int AS
SET NOCOUNT ON
SELECT * FROM mbr.Member WHERE MemberID = @MemberID
SELECT * FROM mbr.Enrollment WHERE MemberID = @MemberID ORDER BY EffDate DESC
SELECT * FROM mbr.CoordBenefit WHERE MemberID = @MemberID
GO
CREATE PROCEDURE [mbr].[usp_SaveMember] @MemberID int = NULL OUTPUT, @SubscriberID int = NULL, @GroupNo char(4), @SSN char(9) = NULL,
	@LastName varchar(40), @FirstName varchar(30), @DOB date, @Sex char(1), @RelationCode char(2), @Addr1 varchar(50) = NULL,
	@City varchar(30) = NULL, @State char(2) = NULL, @Zip char(5) = NULL, @EffDate date AS
SET NOCOUNT ON
IF @MemberID IS NULL
BEGIN
	INSERT mbr.Member (SubscriberID, GroupNo, SSN, LastName, FirstName, DOB, Sex, RelationCode, Addr1, City, State, Zip, EffDate)
	VALUES (@SubscriberID, @GroupNo, @SSN, @LastName, @FirstName, @DOB, @Sex, @RelationCode, @Addr1, @City, @State, @Zip, @EffDate)
	SET @MemberID = SCOPE_IDENTITY()
END
ELSE
	UPDATE mbr.Member SET SSN = COALESCE(@SSN, SSN), LastName = @LastName, FirstName = @FirstName, DOB = @DOB, Sex = @Sex,
		RelationCode = @RelationCode, Addr1 = @Addr1, City = @City, State = @State, Zip = @Zip
	WHERE MemberID = @MemberID
GO
CREATE PROCEDURE [mbr].[usp_SaveEnrollment] @MemberID int, @PlanCode varchar(8), @TierCode char(2), @EffDate date, @ReasonCode char(3) = NULL AS
SET NOCOUNT ON
UPDATE mbr.Enrollment SET TermDate = DATEADD(day, -1, @EffDate) WHERE MemberID = @MemberID AND TermDate IS NULL
INSERT mbr.Enrollment (MemberID, PlanCode, TierCode, EffDate, ReasonCode) VALUES (@MemberID, @PlanCode, @TierCode, @EffDate, @ReasonCode)
GO
CREATE PROCEDURE [mbr].[usp_TermMember] @MemberID int, @TermDate date, @ReasonCode char(3) AS
SET NOCOUNT ON
UPDATE mbr.Member SET TermDate = @TermDate, Status = 'T' WHERE MemberID = @MemberID
UPDATE mbr.Enrollment SET TermDate = @TermDate, ReasonCode = @ReasonCode WHERE MemberID = @MemberID AND TermDate IS NULL
GO
CREATE PROCEDURE [mbr].[usp_SaveCOB] @MemberID int, @OtherCarrier varchar(60), @OtherPolicyNo varchar(30), @PrimaryFlag bit, @EffDate date AS
SET NOCOUNT ON
INSERT mbr.CoordBenefit (MemberID, OtherCarrier, OtherPolicyNo, PrimaryFlag, EffDate) VALUES (@MemberID, @OtherCarrier, @OtherPolicyNo, @PrimaryFlag, @EffDate)
GO
CREATE PROCEDURE [mbr].[usp_LogContact] @MemberID int, @CallType char(3), @ClaimID int = NULL, @NoteText varchar(2000) AS
SET NOCOUNT ON
INSERT mbr.ContactLog (MemberID, CallType, ClaimID, NoteText) VALUES (@MemberID, @CallType, @ClaimID, @NoteText)
GO
CREATE PROCEDURE [mbr].[usp_GetContactLog] @MemberID int AS
SET NOCOUNT ON
SELECT LoggedAt, LoggedBy, CallType, ClaimID, NoteText FROM mbr.ContactLog WHERE MemberID = @MemberID ORDER BY LoggedAt DESC
GO
CREATE PROCEDURE [mbr].[usp_RequestIdCard] @MemberID int AS
SET NOCOUNT ON
INSERT mbr.IdCardRequest (MemberID) VALUES (@MemberID)
GO
CREATE PROCEDURE [mbr].[usp_AgeOutDependents] AS
/* nightly job */
SET NOCOUNT ON
UPDATE mbr.Member SET TermDate = EOMONTH(DATEADD(year, 26, DOB)), Status = 'T'
WHERE RelationCode = '19' AND Status = 'A' AND DATEADD(year, 26, DOB) < CAST(GETDATE() AS date)
INSERT mbr.EligibilityHistory (MemberID, AsOfDate, Status, PlanCode)
SELECT m.MemberID, CAST(GETDATE() AS date), m.Status, e.PlanCode FROM mbr.Member m LEFT JOIN mbr.Enrollment e ON e.MemberID = m.MemberID AND e.TermDate IS NULL
GO
/****** grp ******/
CREATE PROCEDURE [grp].[usp_GetGroup] @GroupNo char(4) AS
SET NOCOUNT ON
SELECT * FROM grp.PlanGroup WHERE GroupNo = @GroupNo
SELECT * FROM grp.PlanBenefit WHERE GroupNo = @GroupNo
SELECT * FROM grp.RateTier WHERE GroupNo = @GroupNo
SELECT * FROM grp.GroupContact WHERE GroupNo = @GroupNo
GO
CREATE PROCEDURE [grp].[usp_SaveGroup] @GroupNo char(4), @GroupName varchar(80), @EIN char(9), @PlanYearStart date, @FundingType char(2) AS
SET NOCOUNT ON
MERGE grp.PlanGroup AS t USING (SELECT @GroupNo AS GroupNo) AS s ON t.GroupNo = s.GroupNo
WHEN MATCHED THEN UPDATE SET GroupName = @GroupName, EIN = @EIN, PlanYearStart = @PlanYearStart, FundingType = @FundingType
WHEN NOT MATCHED THEN INSERT (GroupNo, GroupName, EIN, PlanYearStart, FundingType, Status) VALUES (@GroupNo, @GroupName, @EIN, @PlanYearStart, @FundingType, 'A');
GO
CREATE PROCEDURE [grp].[usp_SavePlanBenefit] @GroupNo char(4), @PlanCode varchar(8), @BenefitCode varchar(10), @Deductible money, @Coinsurance decimal(4,3), @Copay money, @OOPMax money, @EffDate date AS
SET NOCOUNT ON
DELETE grp.PlanBenefit WHERE GroupNo = @GroupNo AND PlanCode = @PlanCode AND BenefitCode = @BenefitCode AND EffDate = @EffDate
INSERT grp.PlanBenefit VALUES (@GroupNo, @PlanCode, @BenefitCode, @Deductible, @Coinsurance, @Copay, @OOPMax, @EffDate)
GO
CREATE PROCEDURE [grp].[usp_SaveRateTier] @GroupNo char(4), @PlanCode varchar(8), @TierCode char(2), @MonthlyRate money, @EffDate date AS
SET NOCOUNT ON
INSERT grp.RateTier VALUES (@GroupNo, @PlanCode, @TierCode, @MonthlyRate, @EffDate)
GO
CREATE PROCEDURE [grp].[usp_SaveStopLoss] @GroupNo char(4), @CarrierCode char(4), @SpecificDeductible money, @AggregateFactor decimal(5,2), @PolicyStart date, @PolicyEnd date AS
SET NOCOUNT ON
INSERT grp.StopLossPolicy (GroupNo, CarrierCode, SpecificDeductible, AggregateFactor, PolicyStart, PolicyEnd)
VALUES (@GroupNo, @CarrierCode, @SpecificDeductible, @AggregateFactor, @PolicyStart, @PolicyEnd)
GO
CREATE PROCEDURE [grp].[usp_RenewPlanYear] @GroupNo char(4), @NewStart date AS
/* copies benefits and rates forward at renewal */
SET NOCOUNT ON
INSERT grp.PlanBenefit SELECT GroupNo, PlanCode, BenefitCode, Deductible, Coinsurance, Copay, OOPMax, @NewStart
FROM grp.PlanBenefit WHERE GroupNo = @GroupNo AND EffDate = DATEADD(year, -1, @NewStart)
INSERT grp.RateTier SELECT GroupNo, PlanCode, TierCode, MonthlyRate, @NewStart FROM grp.RateTier WHERE GroupNo = @GroupNo AND EffDate = DATEADD(year, -1, @NewStart)
UPDATE grp.PlanGroup SET PlanYearStart = @NewStart WHERE GroupNo = @GroupNo
GO
/****** prv ******/
CREATE PROCEDURE [prv].[usp_GetProvider] @ProviderID int AS
SET NOCOUNT ON
SELECT ProviderID, NPI, ProviderName, Specialty, RemitAddr1, RemitCity, RemitState, RemitZip, PayMethod, Status FROM prv.Provider WHERE ProviderID = @ProviderID
SELECT Addr1, City, State, Zip, Phone FROM prv.ProviderLocation WHERE ProviderID = @ProviderID
SELECT NetworkCode, EffDate, TermDate FROM prv.ProviderNetwork WHERE ProviderID = @ProviderID
SELECT RIGHT(AccountNo, 4) AS AcctLast4, AcctType, EffDate FROM prv.ProviderBank WHERE ProviderID = @ProviderID
GO
CREATE PROCEDURE [prv].[usp_SaveProvider]
	@ProviderID int = NULL OUTPUT, @NPI char(10), @ProviderName varchar(80), @Specialty varchar(10) = NULL,
	@RemitAddr1 varchar(50) = NULL, @RemitCity varchar(30) = NULL, @RemitState char(2) = NULL, @RemitZip char(5) = NULL,
	@PayMethod char(3) = 'CHK', @NetworkCode varchar(8) = NULL, @NetworkEff date = NULL,
	@RoutingNo char(9) = NULL, @AccountNo varchar(17) = NULL, @AcctType char(1) = NULL, @Status char(1) = 'A'
AS
SET NOCOUNT ON
BEGIN TRAN
IF @ProviderID IS NULL
BEGIN
	INSERT prv.Provider (NPI, ProviderName, Specialty, RemitAddr1, RemitCity, RemitState, RemitZip, PayMethod, Status)
	VALUES (@NPI, @ProviderName, @Specialty, @RemitAddr1, @RemitCity, @RemitState, @RemitZip, @PayMethod, @Status)
	SET @ProviderID = SCOPE_IDENTITY()
END
ELSE
	UPDATE prv.Provider SET NPI = @NPI, ProviderName = @ProviderName, Specialty = @Specialty, RemitAddr1 = @RemitAddr1,
		RemitCity = @RemitCity, RemitState = @RemitState, RemitZip = @RemitZip, PayMethod = @PayMethod, Status = @Status
	WHERE ProviderID = @ProviderID
IF @NetworkCode IS NOT NULL AND NOT EXISTS (SELECT 1 FROM prv.ProviderNetwork WHERE ProviderID = @ProviderID AND NetworkCode = @NetworkCode AND TermDate IS NULL)
	INSERT prv.ProviderNetwork (ProviderID, NetworkCode, EffDate) VALUES (@ProviderID, @NetworkCode, @NetworkEff)
IF @PayMethod = 'ACH' AND @AccountNo IS NOT NULL
BEGIN
	UPDATE prv.ProviderBank SET RoutingNo = @RoutingNo, AccountNo = @AccountNo, AcctType = @AcctType,
		EffDate = CAST(GETDATE() AS date), LastChangedBy = SUSER_SNAME(), LastChangedAt = SYSDATETIME()
	WHERE ProviderID = @ProviderID
	IF @@ROWCOUNT = 0
		INSERT prv.ProviderBank VALUES (@ProviderID, @RoutingNo, @AccountNo, @AcctType, CAST(GETDATE() AS date), SUSER_SNAME(), SYSDATETIME())
END
COMMIT
GO
CREATE PROCEDURE [prv].[usp_SaveLocation] @ProviderID int, @Addr1 varchar(50), @City varchar(30), @State char(2), @Zip char(5), @Phone varchar(14) = NULL AS
SET NOCOUNT ON
INSERT prv.ProviderLocation (ProviderID, Addr1, City, State, Zip, Phone) VALUES (@ProviderID, @Addr1, @City, @State, @Zip, @Phone)
GO
CREATE PROCEDURE [prv].[usp_TermProvider] @ProviderID int, @TermDate date AS
SET NOCOUNT ON
UPDATE prv.Provider SET Status = 'T' WHERE ProviderID = @ProviderID
UPDATE prv.ProviderNetwork SET TermDate = @TermDate WHERE ProviderID = @ProviderID AND TermDate IS NULL
GO
CREATE PROCEDURE [prv].[usp_SaveW9] @ProviderID int, @TIN char(9), @TINType char(1), @LegalName varchar(80), @W9Date date AS
SET NOCOUNT ON
DELETE prv.ProviderW9 WHERE ProviderID = @ProviderID
INSERT prv.ProviderW9 VALUES (@ProviderID, @TIN, @TINType, @LegalName, @W9Date)
GO
CREATE PROCEDURE [prv].[usp_LoadFeeSchedule] @NetworkCode varchar(8), @EffDate date, @Lines xml AS
SET NOCOUNT ON
INSERT prv.FeeSchedule (NetworkCode, ProcCode, AllowedAmt, EffDate)
SELECT @NetworkCode, x.n.value('@p','char(5)'), x.n.value('@a','money'), @EffDate FROM @Lines.nodes('/f/l') x(n)
GO
CREATE PROCEDURE [prv].[usp_SubmitBankChange] @ProviderID int, @RoutingNo char(9), @AccountNo varchar(17), @AcctType char(1), @CallbackPhone varchar(14) AS
SET NOCOUNT ON
INSERT prv.BankChangeRequest (ProviderID, RoutingNo, AccountNo, AcctType, CallbackPhone, SubmittedBy, SubmittedAt)
VALUES (@ProviderID, @RoutingNo, @AccountNo, @AcctType, @CallbackPhone, SUSER_SNAME(), SYSDATETIME())
GO
CREATE PROCEDURE [prv].[usp_GetBankChangeQueue] AS
SET NOCOUNT ON
SELECT q.*, p.ProviderName FROM prv.BankChangeRequest q JOIN prv.Provider p ON p.ProviderID = q.ProviderID WHERE q.Decision IS NULL
GO
CREATE PROCEDURE [prv].[usp_ApproveBankChange] @RequestID int AS
SET NOCOUNT ON
BEGIN TRAN
DECLARE @ProviderID int, @R char(9), @A varchar(17), @T char(1)
SELECT @ProviderID = ProviderID, @R = RoutingNo, @A = AccountNo, @T = AcctType FROM prv.BankChangeRequest WHERE RequestID = @RequestID AND Decision IS NULL
IF @ProviderID IS NULL BEGIN ROLLBACK; THROW 50021, 'Request not found or already decided.', 1 END
UPDATE prv.ProviderBank SET RoutingNo = @R, AccountNo = @A, AcctType = @T, EffDate = CAST(GETDATE() AS date), LastChangedBy = SUSER_SNAME(), LastChangedAt = SYSDATETIME() WHERE ProviderID = @ProviderID
IF @@ROWCOUNT = 0 INSERT prv.ProviderBank VALUES (@ProviderID, @R, @A, @T, CAST(GETDATE() AS date), SUSER_SNAME(), SYSDATETIME())
UPDATE prv.Provider SET PayMethod = 'ACH' WHERE ProviderID = @ProviderID
UPDATE prv.BankChangeRequest SET Decision = 'A', DecidedBy = SUSER_SNAME(), DecidedAt = SYSDATETIME() WHERE RequestID = @RequestID
COMMIT
GO
CREATE PROCEDURE [prv].[usp_RejectBankChange] @RequestID int AS
SET NOCOUNT ON
UPDATE prv.BankChangeRequest SET Decision = 'R', DecidedBy = SUSER_SNAME(), DecidedAt = SYSDATETIME() WHERE RequestID = @RequestID AND Decision IS NULL
GO
/****** clm ******/
CREATE PROCEDURE [clm].[usp_ClaimSearch]
	@ClaimNo varchar(15) = NULL, @MemberID int = NULL, @LastName varchar(40) = NULL, @DOB date = NULL, @SSN char(9) = NULL,
	@GroupNo char(4) = NULL, @ProviderID int = NULL, @Status varchar(10) = NULL, @From date = NULL, @To date = NULL, @Sort varchar(20) = 'ServiceFrom'
AS
SET NOCOUNT ON
DECLARE @sql nvarchar(max) = N'
SELECT TOP (200) c.ClaimID, c.ClaimNo, c.MemberID, m.LastName, m.FirstName, m.DOB, c.GroupNo, c.ProviderID, p.ProviderName,
       c.ServiceFrom, c.ServiceTo, c.ClaimStatus, c.BilledAmt, c.AssignedTo
FROM clm.Claim c
JOIN mbr.Member m ON m.MemberID = c.MemberID
JOIN prv.Provider p ON p.ProviderID = c.ProviderID
WHERE 1 = 1'
IF @ClaimNo IS NOT NULL SET @sql += N' AND c.ClaimNo = @ClaimNo'
IF @MemberID IS NOT NULL SET @sql += N' AND c.MemberID = @MemberID'
IF @LastName IS NOT NULL SET @sql += N' AND m.LastName LIKE @LastName + ''%'''
IF @DOB IS NOT NULL SET @sql += N' AND m.DOB = @DOB'
IF @SSN IS NOT NULL SET @sql += N' AND m.SSN = @SSN'
IF @GroupNo IS NOT NULL SET @sql += N' AND c.GroupNo = @GroupNo'
IF @ProviderID IS NOT NULL SET @sql += N' AND c.ProviderID = @ProviderID'
IF @Status IS NOT NULL SET @sql += N' AND c.ClaimStatus = @Status'
IF @From IS NOT NULL SET @sql += N' AND c.ServiceFrom >= @From'
IF @To IS NOT NULL SET @sql += N' AND c.ServiceFrom <= @To'
SET @sql += N' ORDER BY ' + CASE @Sort WHEN 'ClaimNo' THEN N'c.ClaimNo' WHEN 'LastName' THEN N'm.LastName' ELSE N'c.ServiceFrom DESC' END
EXEC sys.sp_executesql @sql,
	N'@ClaimNo varchar(15), @MemberID int, @LastName varchar(40), @DOB date, @SSN char(9), @GroupNo char(4), @ProviderID int, @Status varchar(10), @From date, @To date',
	@ClaimNo, @MemberID, @LastName, @DOB, @SSN, @GroupNo, @ProviderID, @Status, @From, @To
GO
CREATE PROCEDURE [clm].[usp_GetClaim] @ClaimID int AS
SET NOCOUNT ON
SELECT c.*, m.LastName, m.FirstName, m.DOB, p.ProviderName FROM clm.Claim c JOIN mbr.Member m ON m.MemberID = c.MemberID JOIN prv.Provider p ON p.ProviderID = c.ProviderID WHERE c.ClaimID = @ClaimID
SELECT * FROM clm.ClaimLine WHERE ClaimID = @ClaimID ORDER BY [LineNo]
SELECT HoldCode, PlacedBy, PlacedAt, ReleasedAt FROM clm.ClaimHold WHERE ClaimID = @ClaimID
GO
CREATE PROCEDURE [clm].[usp_GetClaimStatus] @ClaimID int AS
SET NOCOUNT ON
SELECT ClaimID, ClaimNo, MemberID, ServiceFrom, ServiceTo, ReceivedDate, ClaimStatus, BilledAmt, AllowedAmt, PlanPaysAmt FROM clm.Claim WHERE ClaimID = @ClaimID
SELECT PaidDate, PayMethod, CheckOrTraceNo, Amount, PayStatus FROM pay.Payment WHERE ClaimID = @ClaimID
GO
CREATE PROCEDURE [clm].[usp_GetClaimNotes] @ClaimID int AS
SET NOCOUNT ON
SELECT NoteID, NoteText, CreatedBy, CreatedAt FROM clm.ClaimNote WHERE ClaimID = @ClaimID ORDER BY CreatedAt DESC
GO
CREATE PROCEDURE [clm].[usp_GetDiagnosis] @ClaimID int AS
SET NOCOUNT ON
SELECT Seq, DxCode FROM clm.ClaimDiagnosis WHERE ClaimID = @ClaimID ORDER BY Seq
GO
CREATE PROCEDURE [clm].[usp_GetImage] @ClaimID int AS
SET NOCOUNT ON
SELECT ImageID, DocType, ImageData FROM clm.ClaimImage WHERE ClaimID = @ClaimID
GO
CREATE PROCEDURE [clm].[usp_SaveClaim] @ClaimID int = NULL OUTPUT, @ClaimNo varchar(15), @MemberID int, @ProviderID int, @ServiceFrom date, @ServiceTo date, @BilledAmt money, @Lines xml, @Dx varchar(100) AS
SET NOCOUNT ON
BEGIN TRAN
IF @ClaimID IS NULL
BEGIN
	INSERT clm.Claim (ClaimNo, MemberID, GroupNo, ProviderID, ServiceFrom, ServiceTo, ReceivedDate, BilledAmt)
	SELECT @ClaimNo, @MemberID, GroupNo, @ProviderID, @ServiceFrom, @ServiceTo, CAST(GETDATE() AS date), @BilledAmt FROM mbr.Member WHERE MemberID = @MemberID
	SET @ClaimID = SCOPE_IDENTITY()
END
ELSE
	UPDATE clm.Claim SET ProviderID = @ProviderID, ServiceFrom = @ServiceFrom, ServiceTo = @ServiceTo, BilledAmt = @BilledAmt WHERE ClaimID = @ClaimID AND ClaimStatus IN ('OPEN','PEND')
DELETE clm.ClaimLine WHERE ClaimID = @ClaimID
INSERT clm.ClaimLine (ClaimID, [LineNo], ProcCode, Units, BilledAmt) SELECT @ClaimID, x.n.value('@n','smallint'), x.n.value('@p','char(5)'), x.n.value('@u','smallint'), x.n.value('@b','money') FROM @Lines.nodes('/c/l') x(n)
DELETE clm.ClaimDiagnosis WHERE ClaimID = @ClaimID
INSERT clm.ClaimDiagnosis (ClaimID, Seq, DxCode) SELECT @ClaimID, ROW_NUMBER() OVER (ORDER BY (SELECT NULL)), value FROM STRING_SPLIT(@Dx, '|')
COMMIT
GO
CREATE PROCEDURE [clm].[usp_PendClaim] @ClaimID int, @HoldCode char(3) AS
SET NOCOUNT ON
UPDATE clm.Claim SET ClaimStatus = 'PEND' WHERE ClaimID = @ClaimID AND ClaimStatus = 'OPEN'
INSERT clm.ClaimHold (ClaimID, HoldCode, PlacedBy, PlacedAt) VALUES (@ClaimID, @HoldCode, SUSER_SNAME(), SYSDATETIME())
GO
CREATE PROCEDURE [clm].[usp_AdjudicateClaim] @ClaimID int, @AllowedAmt money, @PlanPaysAmt money, @Decision varchar(10) AS
SET NOCOUNT ON
IF @PlanPaysAmt > (SELECT CAST(SettingValue AS money) FROM adm.SystemSetting WHERE SettingName = 'ExaminerLimit') THROW 50010, 'Over examiner limit - send to override.', 1
UPDATE clm.Claim SET AllowedAmt = @AllowedAmt, PlanPaysAmt = @PlanPaysAmt, ClaimStatus = @Decision, AdjudicatedBy = SUSER_SNAME(), AdjudicatedAt = SYSDATETIME() WHERE ClaimID = @ClaimID AND ClaimStatus IN ('OPEN','PEND')
GO
CREATE PROCEDURE [clm].[usp_OverrideClaim] @ClaimID int, @AllowedAmt money, @PlanPaysAmt money, @Decision varchar(10), @Reason varchar(400) AS
SET NOCOUNT ON
UPDATE clm.Claim SET AllowedAmt = @AllowedAmt, PlanPaysAmt = @PlanPaysAmt, ClaimStatus = @Decision, AdjudicatedBy = SUSER_SNAME(), AdjudicatedAt = SYSDATETIME() WHERE ClaimID = @ClaimID
INSERT clm.ClaimNote (ClaimID, NoteText) VALUES (@ClaimID, 'OVERRIDE: ' + @Reason)
GO
CREATE PROCEDURE [clm].[usp_AdjustClaim] @ClaimID int, @NewPlanPays money, @Reason varchar(400) AS
SET NOCOUNT ON
UPDATE clm.Claim SET PlanPaysAmt = @NewPlanPays, ClaimStatus = 'APPROVED', AdjudicatedBy = SUSER_SNAME(), AdjudicatedAt = SYSDATETIME() WHERE ClaimID = @ClaimID AND ClaimStatus = 'PAID'
INSERT clm.ClaimNote (ClaimID, NoteText) VALUES (@ClaimID, 'ADJ: ' + @Reason)
GO
CREATE PROCEDURE [clm].[usp_AddNote] @ClaimID int, @NoteText varchar(4000) AS
SET NOCOUNT ON
INSERT clm.ClaimNote (ClaimID, NoteText) VALUES (@ClaimID, @NoteText)
GO
CREATE PROCEDURE [clm].[usp_ReleaseHold] @ClaimID int, @HoldCode char(3) AS
SET NOCOUNT ON
UPDATE clm.ClaimHold SET ReleasedAt = SYSDATETIME() WHERE ClaimID = @ClaimID AND HoldCode = @HoldCode AND ReleasedAt IS NULL
GO
CREATE PROCEDURE [clm].[usp_AssignWork] @ClaimID int, @LoginName sysname AS
SET NOCOUNT ON
UPDATE clm.Claim SET AssignedTo = @LoginName WHERE ClaimID = @ClaimID
GO
CREATE PROCEDURE [clm].[usp_SaveAppeal] @AppealID int = NULL, @ClaimID int, @Level tinyint, @Reason varchar(2000) AS
SET NOCOUNT ON
IF @AppealID IS NULL INSERT clm.Appeal (ClaimID, ReceivedDate, [Level], Reason) VALUES (@ClaimID, CAST(GETDATE() AS date), @Level, @Reason)
ELSE UPDATE clm.Appeal SET Reason = @Reason WHERE AppealID = @AppealID
GO
CREATE PROCEDURE [clm].[usp_DecideAppeal] @AppealID int, @Decision char(1) AS
SET NOCOUNT ON
UPDATE clm.Appeal SET Decision = @Decision, DecidedBy = SUSER_SNAME(), DecidedDate = CAST(GETDATE() AS date) WHERE AppealID = @AppealID AND Decision IS NULL
GO
CREATE PROCEDURE [clm].[usp_SavePriorAuth] @AuthID int = NULL, @MemberID int, @ProviderID int, @DxCode varchar(8), @ProcCode char(5), @UnitsApproved smallint, @Decision char(1), @NurseNote varchar(4000) AS
SET NOCOUNT ON
IF @AuthID IS NULL
	INSERT clm.PriorAuth (MemberID, GroupNo, ProviderID, DxCode, ProcCode, UnitsApproved, Decision, NurseNote)
	SELECT @MemberID, GroupNo, @ProviderID, @DxCode, @ProcCode, @UnitsApproved, @Decision, @NurseNote FROM mbr.Member WHERE MemberID = @MemberID
ELSE UPDATE clm.PriorAuth SET UnitsApproved = @UnitsApproved, Decision = @Decision, NurseNote = @NurseNote WHERE AuthID = @AuthID
GO
CREATE PROCEDURE [clm].[usp_GetPriorAuth] @MemberID int AS
SET NOCOUNT ON
SELECT * FROM clm.PriorAuth WHERE MemberID = @MemberID
GO
CREATE PROCEDURE [clm].[usp_SaveSubro] @ClaimID int, @ThirdParty varchar(80), @AccidentDate date, @RecoveredAmt money = NULL AS
SET NOCOUNT ON
UPDATE clm.Subrogation SET ThirdParty = @ThirdParty, AccidentDate = @AccidentDate, RecoveredAmt = @RecoveredAmt WHERE ClaimID = @ClaimID
IF @@ROWCOUNT = 0 INSERT clm.Subrogation (ClaimID, ThirdParty, AccidentDate, RecoveredAmt, Status) VALUES (@ClaimID, @ThirdParty, @AccidentDate, @RecoveredAmt, 'O')
GO
CREATE PROCEDURE [clm].[usp_RebuildAccumulators] @PlanYear smallint AS
/* nightly job */
SET NOCOUNT ON
DELETE clm.Accumulator WHERE PlanYear = @PlanYear
INSERT clm.Accumulator (MemberID, PlanYear, DeductibleMet, OOPMet, RebuiltAt)
SELECT c.MemberID, @PlanYear, SUM(CASE WHEN l.RemarkCode = 'DED' THEN l.MemberOwes ELSE 0 END), SUM(l.MemberOwes), SYSDATETIME()
FROM clm.Claim c JOIN clm.ClaimLine l ON l.ClaimID = c.ClaimID WHERE YEAR(c.ServiceFrom) = @PlanYear AND c.ClaimStatus IN ('APPROVED','PAID') GROUP BY c.MemberID
GO
/****** pay ******/
CREATE PROCEDURE [pay].[usp_BuildCheckRun] @RunDate date AS
SET NOCOUNT ON
BEGIN TRAN
DECLARE @RunID int
INSERT pay.CheckRun (RunDate, BuiltBy, BuiltAt) VALUES (@RunDate, SUSER_SNAME(), SYSDATETIME())
SET @RunID = SCOPE_IDENTITY()
INSERT pay.CheckRunItem (RunID, ItemNo, ClaimID, GroupNo, ProviderID, PayeeName, Amount)
SELECT @RunID, ROW_NUMBER() OVER (ORDER BY c.GroupNo, c.ClaimID), c.ClaimID, c.GroupNo, c.ProviderID,
       COALESCE(p.ProviderName, m.FirstName + ' ' + m.LastName), c.PlanPaysAmt
FROM clm.Claim c JOIN mbr.Member m ON m.MemberID = c.MemberID LEFT JOIN prv.Provider p ON p.ProviderID = c.ProviderID
WHERE c.ClaimStatus = 'APPROVED' AND c.PlanPaysAmt > 0
  AND NOT EXISTS (SELECT 1 FROM clm.ClaimHold h WHERE h.ClaimID = c.ClaimID AND h.ReleasedAt IS NULL)
COMMIT
SELECT @RunID AS RunID, COUNT(*) AS Items, SUM(Amount) AS Total FROM pay.CheckRunItem WHERE RunID = @RunID
GO
CREATE PROCEDURE [pay].[usp_GetCheckRun] @RunID int AS
SET NOCOUNT ON
SELECT * FROM pay.CheckRun WHERE RunID = @RunID
SELECT ItemNo, ClaimID, GroupNo, ProviderID, PayeeName, Amount FROM pay.CheckRunItem WHERE RunID = @RunID ORDER BY ItemNo
GO
CREATE PROCEDURE [pay].[usp_EditCheckRun] @RunID int, @ItemNo int AS
/* removes one item from an unreleased run */
SET NOCOUNT ON
DELETE i FROM pay.CheckRunItem i JOIN pay.CheckRun r ON r.RunID = i.RunID WHERE i.RunID = @RunID AND i.ItemNo = @ItemNo AND r.RunStatus = 'B'
GO
CREATE PROCEDURE [pay].[usp_ReleaseCheckRun] @RunID int AS
SET NOCOUNT ON
BEGIN TRAN
UPDATE pay.CheckRun SET RunStatus = 'R', ReleasedBy = SUSER_SNAME(), ReleasedAt = SYSDATETIME() WHERE RunID = @RunID AND RunStatus = 'B'
IF @@ROWCOUNT = 0 BEGIN ROLLBACK; THROW 50031, 'Run is not open.', 1 END
INSERT pay.Payment (RunID, ClaimID, GroupNo, ProviderID, PayeeName, Amount, PayMethod, PaidDate)
SELECT i.RunID, i.ClaimID, i.GroupNo, i.ProviderID, i.PayeeName, i.Amount, COALESCE(p.PayMethod, 'CHK'), CAST(GETDATE() AS date)
FROM pay.CheckRunItem i LEFT JOIN prv.Provider p ON p.ProviderID = i.ProviderID WHERE i.RunID = @RunID
UPDATE c SET ClaimStatus = 'PAID' FROM clm.Claim c JOIN pay.CheckRunItem i ON i.ClaimID = c.ClaimID WHERE i.RunID = @RunID
COMMIT
GO
CREATE PROCEDURE [pay].[usp_VoidPayment] @PaymentID int, @Reason varchar(200) AS
SET NOCOUNT ON
BEGIN TRAN
UPDATE pay.Payment SET PayStatus = 'V' WHERE PaymentID = @PaymentID AND PayStatus = 'I'
UPDATE c SET ClaimStatus = 'PEND' FROM clm.Claim c JOIN pay.Payment p ON p.ClaimID = c.ClaimID WHERE p.PaymentID = @PaymentID
COMMIT
GO
CREATE PROCEDURE [pay].[usp_ReissuePayment] @PaymentID int AS
/* voids the original and puts the claim back in line for the next run */
SET NOCOUNT ON
BEGIN TRAN
UPDATE pay.Payment SET PayStatus = 'V' WHERE PaymentID = @PaymentID AND PayStatus = 'I'
UPDATE c SET ClaimStatus = 'APPROVED' FROM clm.Claim c JOIN pay.Payment p ON p.ClaimID = c.ClaimID WHERE p.PaymentID = @PaymentID
COMMIT
GO
CREATE PROCEDURE [pay].[usp_CreateAchFile] @RunID int AS
/* called by the bank transmission service after release */
SET NOCOUNT ON
INSERT pay.AchFile (RunID, FileBody)
SELECT p.RunID, STRING_AGG(CONVERT(varchar(max), CONCAT('6', '22', b.RoutingNo, LEFT(b.AccountNo + SPACE(17), 17), FORMAT(p.Amount * 100, '0000000000'), LEFT(p.PayeeName + SPACE(22), 22))), CHAR(13) + CHAR(10))
FROM pay.Payment p JOIN pay.CheckRun r ON r.RunID = p.RunID JOIN prv.ProviderBank b ON b.ProviderID = p.ProviderID
WHERE p.RunID = @RunID AND r.RunStatus = 'R' AND p.PayMethod = 'ACH' GROUP BY p.RunID
SELECT TOP (1) AchFileID, FileBody FROM pay.AchFile WHERE RunID = @RunID ORDER BY AchFileID DESC
GO
CREATE PROCEDURE [pay].[usp_CreatePositivePay] @RunID int AS
SET NOCOUNT ON
INSERT pay.PositivePay (RunID, CheckNo, PayeeName, Amount) SELECT RunID, CheckOrTraceNo, PayeeName, Amount FROM pay.Payment WHERE RunID = @RunID AND PayMethod = 'CHK' AND CheckOrTraceNo IS NOT NULL
GO
CREATE PROCEDURE [pay].[usp_GetBankRec] @BankAcctID int, @PeriodEnd date AS
SET NOCOUNT ON
SELECT * FROM pay.BankRec WHERE BankAcctID = @BankAcctID AND PeriodEnd = @PeriodEnd
SELECT p.PaymentID, p.CheckOrTraceNo, p.PaidDate, p.PayeeName, p.Amount, p.PayStatus FROM pay.Payment p JOIN pay.BankAccount b ON b.BankAcctID = @BankAcctID AND (b.GroupNo = p.GroupNo OR b.GroupNo IS NULL) WHERE p.PaidDate <= @PeriodEnd AND p.PayStatus = 'I'
GO
CREATE PROCEDURE [pay].[usp_ReconcileBank] @BankAcctID int, @PeriodEnd date, @BankBalance money, @Cleared xml AS
SET NOCOUNT ON
UPDATE pay.Payment SET PayStatus = 'C' WHERE PaymentID IN (SELECT x.n.value('@id','int') FROM @Cleared.nodes('/c/p') x(n)) AND PayStatus = 'I'
INSERT pay.BankRec (BankAcctID, PeriodEnd, BankBalance, BookBalance, ReconciledBy, ReconciledAt)
SELECT @BankAcctID, @PeriodEnd, @BankBalance, @BankBalance - ISNULL(SUM(p.Amount), 0), SUSER_SNAME(), SYSDATETIME() FROM pay.Payment p WHERE p.PayStatus = 'I' AND p.PaidDate <= @PeriodEnd
GO
CREATE PROCEDURE [pay].[usp_Build1099] @TaxYear smallint AS
SET NOCOUNT ON
DELETE pay.Form1099 WHERE TaxYear = @TaxYear
INSERT pay.Form1099 (TaxYear, ProviderID, TIN, LegalName, Box6Amt, BuiltAt)
SELECT @TaxYear, p.ProviderID, w.TIN, w.LegalName, SUM(p.Amount), SYSDATETIME() FROM pay.Payment p JOIN prv.ProviderW9 w ON w.ProviderID = p.ProviderID
WHERE YEAR(p.PaidDate) = @TaxYear AND p.PayStatus <> 'V' GROUP BY p.ProviderID, w.TIN, w.LegalName HAVING SUM(p.Amount) >= (SELECT CAST(SettingValue AS money) FROM adm.SystemSetting WHERE SettingName = 'Min1099')
SELECT * FROM pay.Form1099 WHERE TaxYear = @TaxYear
GO
/****** fin ******/
CREATE PROCEDURE [fin].[usp_BuildInvoice] @BillMonth date AS
SET NOCOUNT ON
INSERT fin.Invoice (GroupNo, BillMonth, TotalAmt)
SELECT f.GroupNo, @BillMonth, SUM(f.Rate * n.Subs) FROM fin.AdminFee f
JOIN (SELECT s.GroupNo, COUNT(*) AS Subs FROM mbr.EligibilityHistory h JOIN (SELECT DISTINCT GroupNo, PlanCode FROM grp.PlanBenefit) s ON s.PlanCode = h.PlanCode WHERE h.AsOfDate = @BillMonth AND h.Status = 'A' GROUP BY s.GroupNo) n ON n.GroupNo = f.GroupNo
GROUP BY f.GroupNo
GO
CREATE PROCEDURE [fin].[usp_GetInvoice] @InvoiceID int AS
SET NOCOUNT ON
SELECT * FROM fin.Invoice WHERE InvoiceID = @InvoiceID
SELECT * FROM fin.InvoiceLine WHERE InvoiceID = @InvoiceID
GO
CREATE PROCEDURE [fin].[usp_SaveAdminFee] @GroupNo char(4), @FeeCode varchar(8), @Rate money, @EffDate date AS
SET NOCOUNT ON
INSERT fin.AdminFee VALUES (@GroupNo, @FeeCode, @Rate, @EffDate)
GO
CREATE PROCEDURE [fin].[usp_PostReceipt] @GroupNo char(4), @ReceiptDate date, @Amount money, @Reference varchar(30) AS
SET NOCOUNT ON
INSERT fin.FundingReceipt (GroupNo, ReceiptDate, Amount, Reference, PostedBy) VALUES (@GroupNo, @ReceiptDate, @Amount, @Reference, SUSER_SNAME())
GO
CREATE PROCEDURE [fin].[usp_BuildFundingRequest] @RequestDate date AS
/* what each group must wire before the run is released */
SET NOCOUNT ON
INSERT fin.FundingRequest (GroupNo, RequestDate, Amount, ClaimCount, CreatedBy)
SELECT c.GroupNo, @RequestDate, SUM(c.PlanPaysAmt), COUNT(*), SUSER_SNAME() FROM clm.Claim c WHERE c.ClaimStatus = 'APPROVED' GROUP BY c.GroupNo
SELECT GroupNo, Amount, ClaimCount FROM fin.FundingRequest WHERE RequestDate = @RequestDate
GO
CREATE PROCEDURE [fin].[usp_ExportGL] @Period char(6), @ByGroup bit = 1 AS
SET NOCOUNT ON
DECLARE @g nvarchar(20) = CASE @ByGroup WHEN 1 THEN N'GroupNo' ELSE N'NULL' END,
        @gb nvarchar(40) = CASE @ByGroup WHEN 1 THEN N' GROUP BY GroupNo' ELSE N'' END, @sql nvarchar(max)
DELETE fin.GLExport WHERE Period = @Period
SET @sql = N'SELECT @Period, ''INV'', ' + @g + N', SUM(TotalAmt) FROM fin.Invoice WHERE CONVERT(char(6), BillMonth, 112) = @Period' + @gb
         + N' UNION ALL SELECT @Period, ''FUND'', ' + @g + N', SUM(Amount) FROM fin.FundingReceipt WHERE CONVERT(char(6), ReceiptDate, 112) = @Period' + @gb
         + N' UNION ALL SELECT @Period, ''PAID'', ' + @g + N', SUM(Amount) FROM pay.Payment WHERE PayStatus <> ''V'' AND CONVERT(char(6), PaidDate, 112) = @Period' + @gb
INSERT fin.GLExport (Period, Source, GroupNo, Amount) EXEC sys.sp_executesql @sql, N'@Period char(6)', @Period
SELECT Source, GroupNo, Amount FROM fin.GLExport WHERE Period = @Period
GO
/****** edi ******/
CREATE PROCEDURE [edi].[usp_Load834] @BatchID int AS
SET NOCOUNT ON
/* segment parsing is in the ClaimWright assembly; matches on SSN, then writes mbr */
EXEC edi.usp_ParseInto834 @BatchID
UPDATE m SET Status = 'A' FROM mbr.Member m JOIN edi.Raw834 r ON r.BatchID = @BatchID AND r.SegmentText LIKE 'REF*SY*' + m.SSN + '%'
UPDATE edi.LoadBatch SET BatchStatus = 'L' WHERE BatchID = @BatchID
GO
CREATE PROCEDURE [edi].[usp_ParseInto834] @BatchID int AS
SET NOCOUNT ON
INSERT edi.LoadError (BatchID, SegmentNo, ErrorText) SELECT BatchID, SegmentNo, 'Unknown segment' FROM edi.Raw834 WHERE BatchID = @BatchID AND LEFT(SegmentText, 3) NOT IN ('ISA','GS*','ST*','BGN','REF','DTP','N1*','INS','NM1','PER','N3*','N4*','DMG','HD*','SE*','GE*','IEA')
GO
CREATE PROCEDURE [edi].[usp_Load837] @BatchID int AS
SET NOCOUNT ON
INSERT clm.Claim (ClaimNo, MemberID, GroupNo, ProviderID, ServiceFrom, ServiceTo, ReceivedDate, BilledAmt)
SELECT 'E' + CAST(r.RowID AS varchar(14)), m.MemberID, m.GroupNo, p.ProviderID, GETDATE(), GETDATE(), GETDATE(), 0
FROM edi.Raw837 r JOIN mbr.Member m ON r.SegmentText LIKE 'NM1*IL*%' + CAST(m.SubscriberID AS varchar(12)) JOIN prv.Provider p ON p.Status = 'A' WHERE r.BatchID = @BatchID AND r.SegmentText LIKE '%' + p.NPI
UPDATE edi.LoadBatch SET BatchStatus = 'L' WHERE BatchID = @BatchID
GO
CREATE PROCEDURE [edi].[usp_Create835] @RunID int AS
SET NOCOUNT ON
INSERT edi.Out835 (RunID, PartnerID, FileBody)
SELECT p.RunID, 'CLRHSE01', STRING_AGG(CONVERT(varchar(max), CONCAT('CLP*', c.ClaimNo, '*1*', c.BilledAmt, '*', p.Amount)), '~')
FROM pay.Payment p JOIN clm.Claim c ON c.ClaimID = p.ClaimID WHERE p.RunID = @RunID GROUP BY p.RunID
GO
CREATE PROCEDURE [edi].[usp_ReworkError] @ErrorID int, @FixedText varchar(512) AS
SET NOCOUNT ON
UPDATE edi.LoadError SET FixedText = @FixedText, FixedBy = SUSER_SNAME() WHERE ErrorID = @ErrorID
UPDATE r SET SegmentText = @FixedText FROM edi.Raw834 r JOIN edi.LoadError e ON e.BatchID = r.BatchID AND e.SegmentNo = r.SegmentNo WHERE e.ErrorID = @ErrorID
UPDATE r SET SegmentText = @FixedText FROM edi.Raw837 r JOIN edi.LoadError e ON e.BatchID = r.BatchID AND e.SegmentNo = r.SegmentNo WHERE e.ErrorID = @ErrorID
GO
CREATE PROCEDURE [edi].[usp_GetBatch] @BatchID int AS
SET NOCOUNT ON
SELECT * FROM edi.LoadBatch WHERE BatchID = @BatchID
SELECT e.*, COALESCE(a.SegmentText, b.SegmentText) AS SegmentText FROM edi.LoadError e LEFT JOIN edi.Raw834 a ON a.BatchID = e.BatchID AND a.SegmentNo = e.SegmentNo LEFT JOIN edi.Raw837 b ON b.BatchID = e.BatchID AND b.SegmentNo = e.SegmentNo WHERE e.BatchID = @BatchID
GO
CREATE PROCEDURE [edi].[usp_SavePartner] @PartnerID varchar(15), @PartnerName varchar(80), @GroupNo char(4), @FileTypes varchar(30) AS
SET NOCOUNT ON
DELETE edi.TradingPartner WHERE PartnerID = @PartnerID
INSERT edi.TradingPartner VALUES (@PartnerID, @PartnerName, @GroupNo, @FileTypes)
GO
/****** adm ******/
CREATE PROCEDURE [adm].[usp_SaveSetting] @SettingName varchar(50), @SettingValue varchar(200) AS
SET NOCOUNT ON
UPDATE adm.SystemSetting SET SettingValue = @SettingValue WHERE SettingName = @SettingName
GO
CREATE PROCEDURE [adm].[usp_SaveLetter] @LetterCode varchar(10), @Title varchar(80), @Body varchar(max) AS
SET NOCOUNT ON
DELETE adm.LetterTemplate WHERE LetterCode = @LetterCode
INSERT adm.LetterTemplate VALUES (@LetterCode, @Title, @Body)
GO
CREATE PROCEDURE [adm].[usp_SaveStaffLink] @LoginName sysname, @MemberID int, @Relationship char(2), @Remove bit = 0 AS
SET NOCOUNT ON
DELETE adm.StaffMemberLink WHERE LoginName = @LoginName AND MemberID = @MemberID
IF @Remove = 0 INSERT adm.StaffMemberLink VALUES (@LoginName, @MemberID, @Relationship, SYSDATETIME())
GO
CREATE PROCEDURE [adm].[usp_GetStaffLinks] AS
SET NOCOUNT ON
SELECT LoginName, MemberID, Relationship, UpdatedAt FROM adm.StaffMemberLink ORDER BY LoginName
GO
/****** rpt (local) ******/
CREATE PROCEDURE [rpt].[usp_RefreshSnapshots] AS
/* nightly, after accumulators */
SET NOCOUNT ON
TRUNCATE TABLE rpt.ClaimLagSnapshot
INSERT rpt.ClaimLagSnapshot (GroupNo, ServiceMonth, PaidMonth, ClaimCount, PlanPaid)
SELECT c.GroupNo, DATEFROMPARTS(YEAR(c.ServiceFrom), MONTH(c.ServiceFrom), 1), DATEFROMPARTS(YEAR(p.PaidDate), MONTH(p.PaidDate), 1), COUNT(*), SUM(p.Amount)
FROM clm.Claim c JOIN pay.Payment p ON p.ClaimID = c.ClaimID WHERE p.PayStatus <> 'V'
GROUP BY c.GroupNo, DATEFROMPARTS(YEAR(c.ServiceFrom), MONTH(c.ServiceFrom), 1), DATEFROMPARTS(YEAR(p.PaidDate), MONTH(p.PaidDate), 1)
TRUNCATE TABLE rpt.MonthlyPaid
INSERT rpt.MonthlyPaid SELECT GroupNo, DATEFROMPARTS(YEAR(PaidDate), MONTH(PaidDate), 1), COUNT(*), SUM(Amount) FROM pay.Payment WHERE PayStatus <> 'V' GROUP BY GroupNo, DATEFROMPARTS(YEAR(PaidDate), MONTH(PaidDate), 1)
GO
CREATE PROCEDURE [rpt].[usp_RunQuery] @sql nvarchar(max)
WITH EXECUTE AS OWNER
AS
/* for the Report Builder "custom query" data source */
SET NOCOUNT ON
EXEC (@sql)
GO

/* ============================================================================ */
/*  TRIGGERS                                                                     */
/* ============================================================================ */
CREATE TRIGGER [mbr].[trg_Member_Audit] ON [mbr].[Member] AFTER UPDATE AS
SET NOCOUNT ON
INSERT aud.ChangeLog (ChangedBy, TableName, KeyValue, ColumnName, OldValue, NewValue)
SELECT SUSER_SNAME(), 'mbr.Member', i.MemberID, v.ColumnName, v.OldValue, v.NewValue
FROM inserted i JOIN deleted d ON d.MemberID = i.MemberID
CROSS APPLY (VALUES ('SSN', d.SSN, i.SSN), ('LastName', d.LastName, i.LastName), ('DOB', CONVERT(varchar(10), d.DOB, 120), CONVERT(varchar(10), i.DOB, 120)),
	('Addr1', d.Addr1, i.Addr1), ('Status', d.Status, i.Status)) v(ColumnName, OldValue, NewValue)
WHERE ISNULL(v.OldValue, '') <> ISNULL(v.NewValue, '')
GO
CREATE TRIGGER [prv].[trg_ProviderBank_Audit] ON [prv].[ProviderBank] AFTER INSERT, UPDATE AS
SET NOCOUNT ON
INSERT aud.ChangeLog (ChangedBy, TableName, KeyValue, ColumnName, OldValue, NewValue)
SELECT SUSER_SNAME(), 'prv.ProviderBank', i.ProviderID, v.ColumnName, v.OldValue, v.NewValue
FROM inserted i LEFT JOIN deleted d ON d.ProviderID = i.ProviderID
CROSS APPLY (VALUES ('RoutingNo', d.RoutingNo, i.RoutingNo), ('AccountNo', d.AccountNo, i.AccountNo)) v(ColumnName, OldValue, NewValue)
WHERE ISNULL(v.OldValue, '') <> ISNULL(v.NewValue, '')
GO
CREATE TRIGGER [clm].[trg_Claim_Audit] ON [clm].[Claim] AFTER UPDATE AS
SET NOCOUNT ON
INSERT aud.ChangeLog (ChangedBy, TableName, KeyValue, ColumnName, OldValue, NewValue)
SELECT SUSER_SNAME(), 'clm.Claim', i.ClaimID, v.ColumnName, v.OldValue, v.NewValue
FROM inserted i JOIN deleted d ON d.ClaimID = i.ClaimID
CROSS APPLY (VALUES ('ClaimStatus', d.ClaimStatus, i.ClaimStatus), ('PlanPaysAmt', CONVERT(varchar(20), d.PlanPaysAmt), CONVERT(varchar(20), i.PlanPaysAmt))) v(ColumnName, OldValue, NewValue)
WHERE ISNULL(v.OldValue, '') <> ISNULL(v.NewValue, '')
GO
/****** End of script ******/
