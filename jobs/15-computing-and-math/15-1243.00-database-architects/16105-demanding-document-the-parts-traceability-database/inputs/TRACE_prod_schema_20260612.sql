USE [TRACE]
GO
/****** Scripted from PGHSQL-TRC01\PROD, database TRACE    Script Date: 6/12/2026 7:48:03 AM ******/
/****** Generate Scripts: schemas, tables, keys, checks, indexes, defaults, extended properties, synonyms ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE SCHEMA [core]
GO
CREATE SCHEMA [eng]
GO
CREATE SCHEMA [field]
GO
CREATE SCHEMA [hr]
GO
CREATE SCHEMA [ops]
GO
CREATE SCHEMA [qa]
GO
CREATE SCHEMA [ref]
GO
CREATE SCHEMA [sec]
GO
CREATE SCHEMA [stg]
GO
/****** Object:  Synonym [hr].[Employee]    Script Date: 6/12/2026 7:48:03 AM ******/
CREATE SYNONYM [hr].[Employee] FOR [HRMASTER].[dbo].[Employee]
GO
/****** Object:  Table [core].[UnitStatusHistory]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[UnitStatusHistory](
	[UnitId] [int] NOT NULL,
	[StatusCd] [varchar](4) NOT NULL,
	[LocationSiteCd] [char](4) NULL,
	[ChangedByUserId] [int] NOT NULL,
	[ChangedDt] [datetime2](3) NOT NULL,
	[SysStartTime] [datetime2](3) NOT NULL,
	[SysEndTime] [datetime2](3) NOT NULL
) ON [PRIMARY]
GO
/****** Object:  Table [core].[BearingUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[BearingUnit](
	[UnitId] [int] NOT NULL,
	[BearingClassCd] [varchar](4) NOT NULL,
	[GreaseTypeCd] [varchar](4) NULL,
	[LateralPlayIn] [decimal](6, 4) NOT NULL,
 CONSTRAINT [PK_BearingUnit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[HeatLot]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[HeatLot](
	[HeatLotId] [int] IDENTITY(1,1) NOT NULL,
	[SupplierId] [int] NOT NULL,
	[HeatNo] [varchar](16) NOT NULL,
	[MaterialSpecCd] [varchar](8) NOT NULL,
	[PourDt] [date] NULL,
	[ReceivedDt] [date] NOT NULL,
	[ReceivedSiteCd] [char](4) NOT NULL,
	[ReceivedByUserId] [int] NOT NULL,
	[CertDocNo] [varchar](24) NULL,
	[LegacyLotId] [int] NULL,
 CONSTRAINT [PK_HeatLot] PRIMARY KEY CLUSTERED 
(
	[HeatLotId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_HeatLot_SupplierHeat] UNIQUE NONCLUSTERED 
(
	[SupplierId] ASC,
	[HeatNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[SensorUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[SensorUnit](
	[UnitId] [int] NOT NULL,
	[FirmwareVer] [varchar](12) NOT NULL,
	[RadioId] [varchar](16) NOT NULL,
	[BatteryInstallDt] [date] NULL,
 CONSTRAINT [PK_SensorUnit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[Unit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[Unit](
	[UnitId] [int] IDENTITY(1,1) NOT NULL,
	[SerialNo] [varchar](20) NOT NULL,
	[PartNo] [varchar](18) NOT NULL,
	[RevCd] [varchar](3) NOT NULL,
	[MfgSiteCd] [char](4) NOT NULL,
	[BuiltDt] [date] NOT NULL,
	[WorkOrderId] [int] NULL,
	[CurrentCustomerId] [int] NOT NULL,
	[CreatedDt] [datetime2](3) NOT NULL,
 CONSTRAINT [PK_Unit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Unit_PartSerial] UNIQUE NONCLUSTERED 
(
	[PartNo] ASC,
	[SerialNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[UnitGenealogy]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[UnitGenealogy](
	[ParentUnitId] [int] NOT NULL,
	[ChildUnitId] [int] NOT NULL,
	[AssembledDt] [date] NOT NULL,
	[RemovedDt] [date] NULL,
	[PositionCd] [varchar](4) NULL,
	[AssembledByUserId] [int] NOT NULL,
 CONSTRAINT [PK_UnitGenealogy] PRIMARY KEY CLUSTERED 
(
	[ParentUnitId] ASC,
	[ChildUnitId] ASC,
	[AssembledDt] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[UnitStatus]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[UnitStatus](
	[UnitId] [int] NOT NULL,
	[StatusCd] [varchar](4) NOT NULL,
	[LocationSiteCd] [char](4) NULL,
	[ChangedByUserId] [int] NOT NULL,
	[ChangedDt] [datetime2](3) NOT NULL,
	[SysStartTime] [datetime2](3) GENERATED ALWAYS AS ROW START NOT NULL,
	[SysEndTime] [datetime2](3) GENERATED ALWAYS AS ROW END NOT NULL,
 CONSTRAINT [PK_UnitStatus] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY],
	PERIOD FOR SYSTEM_TIME ([SysStartTime], [SysEndTime])
) ON [PRIMARY]
WITH
(
SYSTEM_VERSIONING = ON ( HISTORY_TABLE = [core].[UnitStatusHistory] )
)
GO
/****** Object:  Table [core].[ValveUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[ValveUnit](
	[UnitId] [int] NOT NULL,
	[BrakeTypeCd] [varchar](4) NOT NULL,
	[PortionCd] [char](1) NULL,
	[COTSDueDt] [date] NULL,
 CONSTRAINT [PK_ValveUnit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [core].[WheelsetUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [core].[WheelsetUnit](
	[UnitId] [int] NOT NULL,
	[WheelDiaIn] [decimal](6, 3) NOT NULL,
	[BackToBackMm] [decimal](8, 3) NOT NULL,
	[GaugeCd] [varchar](4) NOT NULL,
	[MountPressDt] [date] NOT NULL,
 CONSTRAINT [PK_WheelsetUnit] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[Unit_bak_20240311]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[Unit_bak_20240311](
	[UnitId] [int] NOT NULL,
	[SerialNo] [varchar](20) NOT NULL,
	[PartNo] [varchar](18) NOT NULL,
	[RevCd] [varchar](3) NOT NULL,
	[MfgSiteCd] [char](4) NOT NULL,
	[BuiltDt] [date] NOT NULL,
	[WorkOrderId] [int] NULL,
	[CurrentCustomerId] [int] NOT NULL
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[tmpHeatFix]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[tmpHeatFix](
	[OldHeatNo] [varchar](16) NULL,
	[NewHeatNo] [varchar](16) NULL,
	[SupplierId] [int] NULL
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[BomLine]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[BomLine](
	[ParentPartNo] [varchar](18) NOT NULL,
	[ParentRevCd] [varchar](3) NOT NULL,
	[LineNo] [smallint] NOT NULL,
	[ChildPartNo] [varchar](18) NOT NULL,
	[QtyPer] [decimal](9, 3) NOT NULL,
	[FindNo] [varchar](6) NULL,
 CONSTRAINT [PK_BomLine] PRIMARY KEY CLUSTERED 
(
	[ParentPartNo] ASC,
	[ParentRevCd] ASC,
	[LineNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[Part]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[Part](
	[PartNo] [varchar](18) NOT NULL,
	[PartDesc] [varchar](80) NOT NULL,
	[PartClassCd] [varchar](4) NOT NULL,
	[UomCd] [varchar](3) NOT NULL,
	[SmartInd] [bit] NOT NULL,
	[FamilyId] [int] NULL,
	[DrawingNo] [varchar](20) NULL,
	[LegacyPartNo] [varchar](18) NULL,
	[StatusCd] [varchar](4) NOT NULL,
 CONSTRAINT [PK_Part] PRIMARY KEY CLUSTERED 
(
	[PartNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[PartProcedure]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[PartProcedure](
	[PartNo] [varchar](18) NOT NULL,
	[ProcedureNo] [varchar](12) NOT NULL,
	[RevNo] [smallint] NOT NULL,
	[SampleRatePct] [decimal](5, 2) NOT NULL,
 CONSTRAINT [PK_PartProcedure] PRIMARY KEY CLUSTERED 
(
	[PartNo] ASC,
	[ProcedureNo] ASC,
	[RevNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[PartRevision]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[PartRevision](
	[PartNo] [varchar](18) NOT NULL,
	[RevCd] [varchar](3) NOT NULL,
	[EffectiveDt] [date] NOT NULL,
	[SupersededDt] [date] NULL,
	[EcoNo] [varchar](12) NULL,
	[ApprovedByUserId] [int] NOT NULL,
 CONSTRAINT [PK_PartRevision] PRIMARY KEY CLUSTERED 
(
	[PartNo] ASC,
	[RevCd] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[TestCharacteristic]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[TestCharacteristic](
	[ProcedureNo] [varchar](12) NOT NULL,
	[RevNo] [smallint] NOT NULL,
	[CharSeq] [smallint] NOT NULL,
	[CharName] [varchar](60) NOT NULL,
	[LowerLimit] [decimal](12, 4) NULL,
	[UpperLimit] [decimal](12, 4) NULL,
	[UomCd] [varchar](6) NOT NULL,
 CONSTRAINT [PK_TestCharacteristic] PRIMARY KEY CLUSTERED 
(
	[ProcedureNo] ASC,
	[RevNo] ASC,
	[CharSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [eng].[TestProcedure]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [eng].[TestProcedure](
	[ProcedureNo] [varchar](12) NOT NULL,
	[RevNo] [smallint] NOT NULL,
	[ProcedureTitle] [varchar](80) NOT NULL,
	[EffectiveDt] [date] NOT NULL,
	[RetiredDt] [date] NULL,
	[BenchTypeCd] [varchar](4) NOT NULL,
 CONSTRAINT [PK_TestProcedure] PRIMARY KEY CLUSTERED 
(
	[ProcedureNo] ASC,
	[RevNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[Car]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[Car](
	[CarId] [int] IDENTITY(1,1) NOT NULL,
	[ReportingMark] [varchar](4) NOT NULL,
	[CarNumber] [int] NOT NULL,
	[CarTypeCd] [varchar](4) NOT NULL,
	[OwnerCustomerId] [int] NOT NULL,
	[BuiltYr] [smallint] NULL,
 CONSTRAINT [PK_Car] PRIMARY KEY CLUSTERED 
(
	[CarId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Car_MarkNumber] UNIQUE NONCLUSTERED 
(
	[ReportingMark] ASC,
	[CarNumber] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[InspectionReport]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[InspectionReport](
	[InspectionReportId] [int] IDENTITY(1,1) NOT NULL,
	[SourceRailroadNm] [varchar](40) NOT NULL,
	[CarInitial] [char](4) NOT NULL,
	[CarNo] [char](6) NOT NULL,
	[InspectedDt] [date] NOT NULL,
	[DefectCd] [varchar](4) NULL,
	[PositionCd] [varchar](4) NULL,
	[RemarkTxt] [varchar](200) NULL,
	[LoadedDt] [datetime2](3) NOT NULL,
 CONSTRAINT [PK_InspectionReport] PRIMARY KEY CLUSTERED 
(
	[InspectionReportId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[Installation]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[Installation](
	[InstallationId] [int] IDENTITY(1,1) NOT NULL,
	[UnitId] [int] NOT NULL,
	[CarId] [int] NOT NULL,
	[PositionCd] [varchar](4) NOT NULL,
	[InstalledDt] [date] NOT NULL,
	[InstalledSiteCd] [char](4) NOT NULL,
	[RemovedDt] [date] NULL,
	[RemovalReasonCd] [varchar](4) NULL,
 CONSTRAINT [PK_Installation] PRIMARY KEY CLUSTERED 
(
	[InstallationId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[ReturnAuth]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[ReturnAuth](
	[ReturnAuthId] [int] IDENTITY(1,1) NOT NULL,
	[RaNo] [varchar](12) NOT NULL,
	[CustomerId] [int] NOT NULL,
	[PartNo] [varchar](18) NULL,
	[SerialNo] [varchar](20) NULL,
	[StatusCd] [varchar](4) NOT NULL,
	[IssuedDt] [date] NOT NULL,
	[ReceivedDt] [date] NULL,
 CONSTRAINT [PK_ReturnAuth] PRIMARY KEY CLUSTERED 
(
	[ReturnAuthId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_ReturnAuth_RaNo] UNIQUE NONCLUSTERED 
(
	[RaNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[ShopVisit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[ShopVisit](
	[ShopVisitId] [int] IDENTITY(1,1) NOT NULL,
	[CarId] [int] NOT NULL,
	[SiteCd] [char](4) NOT NULL,
	[InDt] [date] NOT NULL,
	[OutDt] [date] NULL,
	[InvoiceNo] [varchar](12) NULL,
 CONSTRAINT [PK_ShopVisit] PRIMARY KEY CLUSTERED 
(
	[ShopVisitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[ShopVisitAction]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[ShopVisitAction](
	[ShopVisitId] [int] NOT NULL,
	[ActionSeq] [smallint] NOT NULL,
	[ActionCd] [varchar](4) NOT NULL,
	[UnitId] [int] NULL,
	[ReplacementUnitId] [int] NOT NULL,
	[LaborHrs] [decimal](5, 2) NULL,
 CONSTRAINT [PK_ShopVisitAction] PRIMARY KEY CLUSTERED 
(
	[ShopVisitId] ASC,
	[ActionSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [field].[WarrantyClaim]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [field].[WarrantyClaim](
	[ClaimId] [int] IDENTITY(1,1) NOT NULL,
	[ClaimNo] [varchar](12) NOT NULL,
	[CustomerId] [int] NOT NULL,
	[UnitId] [int] NOT NULL,
	[ReturnAuthId] [int] NULL,
	[FailureDt] [date] NOT NULL,
	[ReceivedDt] [date] NOT NULL,
	[ClaimAmt] [decimal](10, 2) NOT NULL,
	[StatusCd] [varchar](4) NOT NULL,
 CONSTRAINT [PK_WarrantyClaim] PRIMARY KEY CLUSTERED 
(
	[ClaimId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_WarrantyClaim_ClaimNo] UNIQUE NONCLUSTERED 
(
	[ClaimNo] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_WarrantyClaim_ReturnAuth] UNIQUE NONCLUSTERED 
(
	[ReturnAuthId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[JobLog]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[JobLog](
	[JobLogId] [int] IDENTITY(1,1) NOT NULL,
	[JobNm] [varchar](60) NOT NULL,
	[StartedDt] [datetime2](3) NOT NULL,
	[EndedDt] [datetime2](3) NULL,
	[RowsTouched] [int] NULL,
	[MessageTxt] [varchar](400) NULL,
 CONSTRAINT [PK_JobLog] PRIMARY KEY CLUSTERED 
(
	[JobLogId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[LotConsumption]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[LotConsumption](
	[UnitId] [int] NOT NULL,
	[HeatLotId] [int] NOT NULL,
	[ConsumedDt] [date] NOT NULL,
	[QtyConsumed] [decimal](9, 3) NOT NULL,
	[UomCd] [varchar](3) NOT NULL,
 CONSTRAINT [PK_LotConsumption] PRIMARY KEY CLUSTERED 
(
	[UnitId] ASC,
	[HeatLotId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[Shipment]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[Shipment](
	[ShipmentId] [int] IDENTITY(1,1) NOT NULL,
	[ShipmentNo] [varchar](12) NOT NULL,
	[FromSiteCd] [char](4) NOT NULL,
	[CustomerId] [int] NOT NULL,
	[CarrierId] [int] NULL,
	[ShippedDt] [date] NULL,
	[BolNo] [varchar](20) NULL,
 CONSTRAINT [PK_Shipment] PRIMARY KEY CLUSTERED 
(
	[ShipmentId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Shipment_No] UNIQUE NONCLUSTERED 
(
	[ShipmentNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[ShipmentUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[ShipmentUnit](
	[ShipmentId] [int] NOT NULL,
	[UnitId] [int] NOT NULL,
	[CartonNo] [varchar](12) NULL,
 CONSTRAINT [PK_ShipmentUnit] PRIMARY KEY CLUSTERED 
(
	[ShipmentId] ASC,
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[TestReading]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[TestReading](
	[TestRunId] [int] NOT NULL,
	[CharSeq] [smallint] NOT NULL,
	[ReadingVal] [decimal](12, 4) NOT NULL,
	[PassInd] [bit] NOT NULL,
 CONSTRAINT [PK_TestReading] PRIMARY KEY CLUSTERED 
(
	[TestRunId] ASC,
	[CharSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[TestRun]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[TestRun](
	[TestRunId] [int] IDENTITY(1,1) NOT NULL,
	[UnitId] [int] NOT NULL,
	[SiteCd] [char](4) NOT NULL,
	[ProcedureNo] [varchar](12) NOT NULL,
	[RevNo] [smallint] NULL,
	[WorkOrderId] [int] NULL,
	[OpSeq] [smallint] NULL,
	[TesterId] [int] NOT NULL,
	[TestedDt] [datetime2](3) NOT NULL,
	[ResultCd] [char](1) NOT NULL,
 CONSTRAINT [PK_TestRun] PRIMARY KEY CLUSTERED 
(
	[TestRunId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[WorkCenter]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[WorkCenter](
	[WorkCenterId] [int] IDENTITY(1,1) NOT NULL,
	[SiteCd] [char](4) NOT NULL,
	[WorkCenterCd] [varchar](8) NOT NULL,
	[WorkCenterNm] [varchar](50) NOT NULL,
	[ActiveInd] [bit] NOT NULL,
 CONSTRAINT [PK_WorkCenter] PRIMARY KEY CLUSTERED 
(
	[WorkCenterId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_WorkCenter_SiteCode] UNIQUE NONCLUSTERED 
(
	[SiteCd] ASC,
	[WorkCenterCd] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[WorkOrder]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[WorkOrder](
	[WorkOrderId] [int] IDENTITY(1,1) NOT NULL,
	[WorkOrderNo] [varchar](12) NOT NULL,
	[SiteCd] [char](4) NOT NULL,
	[PartNo] [varchar](18) NOT NULL,
	[RevCd] [varchar](3) NOT NULL,
	[OrderQty] [int] NOT NULL,
	[StatusCd] [varchar](4) NOT NULL,
	[ErpSalesOrderNo] [varchar](10) NULL,
	[OpenedDt] [date] NOT NULL,
	[ClosedDt] [date] NULL,
 CONSTRAINT [PK_WorkOrder] PRIMARY KEY CLUSTERED 
(
	[WorkOrderId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_WorkOrder_No] UNIQUE NONCLUSTERED 
(
	[WorkOrderNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ops].[WorkOrderOperation]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ops].[WorkOrderOperation](
	[WorkOrderId] [int] NOT NULL,
	[OpSeq] [smallint] NOT NULL,
	[WorkCenterId] [int] NOT NULL,
	[OpDesc] [varchar](60) NOT NULL,
	[StdMinutes] [decimal](7, 2) NOT NULL,
	[CompletedDt] [datetime2](3) NULL,
 CONSTRAINT [PK_WorkOrderOperation] PRIMARY KEY CLUSTERED 
(
	[WorkOrderId] ASC,
	[OpSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [qa].[Hold]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [qa].[Hold](
	[HoldId] [int] IDENTITY(1,1) NOT NULL,
	[SubjectTypeCd] [char](1) NOT NULL,
	[SubjectId] [int] NOT NULL,
	[ReasonTxt] [varchar](120) NOT NULL,
	[PlacedByUserId] [int] NOT NULL,
	[PlacedDt] [datetime2](3) NOT NULL,
	[ReleasedByUserId] [int] NULL,
	[ReleasedDt] [datetime2](3) NULL,
 CONSTRAINT [PK_Hold] PRIMARY KEY CLUSTERED 
(
	[HoldId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [qa].[NcrAction]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [qa].[NcrAction](
	[NcrId] [int] NOT NULL,
	[ActionSeq] [smallint] NOT NULL,
	[ActionTxt] [varchar](200) NOT NULL,
	[OwnerId] [int] NOT NULL,
	[DueDt] [date] NOT NULL,
	[DoneDt] [date] NULL,
 CONSTRAINT [PK_NcrAction] PRIMARY KEY CLUSTERED 
(
	[NcrId] ASC,
	[ActionSeq] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [qa].[Nonconformance]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [qa].[Nonconformance](
	[NcrId] [int] IDENTITY(1,1) NOT NULL,
	[NcrNo] [varchar](12) NOT NULL,
	[UnitId] [int] NULL,
	[HeatLotId] [int] NULL,
	[FoundSiteCd] [char](4) NOT NULL,
	[FoundByUserId] [int] NOT NULL,
	[FoundDt] [date] NOT NULL,
	[DefectCd] [varchar](4) NOT NULL,
	[DispositionCd] [varchar](4) NULL,
	[ClosedDt] [date] NULL,
 CONSTRAINT [PK_Nonconformance] PRIMARY KEY CLUSTERED 
(
	[NcrId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Nonconformance_NcrNo] UNIQUE NONCLUSTERED 
(
	[NcrNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [qa].[Recall]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [qa].[Recall](
	[RecallId] [int] IDENTITY(1,1) NOT NULL,
	[RecallNo] [varchar](12) NOT NULL,
	[TitleTxt] [varchar](100) NOT NULL,
	[HeatLotId] [int] NOT NULL,
	[SourceNcrId] [int] NULL,
	[IssuedDt] [date] NOT NULL,
	[ClosedDt] [date] NULL,
 CONSTRAINT [PK_Recall] PRIMARY KEY CLUSTERED 
(
	[RecallId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Recall_RecallNo] UNIQUE NONCLUSTERED 
(
	[RecallNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [qa].[RecallUnit]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [qa].[RecallUnit](
	[RecallId] [int] NOT NULL,
	[UnitId] [int] NOT NULL,
	[AddedDt] [date] NOT NULL,
	[DispositionCd] [varchar](4) NULL,
	[ClosedDt] [date] NULL,
 CONSTRAINT [PK_RecallUnit] PRIMARY KEY CLUSTERED 
(
	[RecallId] ASC,
	[UnitId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ref].[Carrier]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ref].[Carrier](
	[CarrierId] [int] NOT NULL,
	[CarrierNm] [varchar](60) NOT NULL,
	[ScacCd] [char](4) NULL,
 CONSTRAINT [PK_Carrier] PRIMARY KEY CLUSTERED 
(
	[CarrierId] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ref].[CodeValue]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ref].[CodeValue](
	[CodeSetNm] [varchar](20) NOT NULL,
	[CodeVal] [varchar](8) NOT NULL,
	[CodeDesc] [varchar](80) NOT NULL,
	[SortSeq] [smallint] NOT NULL,
	[ActiveInd] [bit] NOT NULL,
 CONSTRAINT [PK_CodeValue] PRIMARY KEY CLUSTERED 
(
	[CodeSetNm] ASC,
	[CodeVal] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ref].[Customer]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ref].[Customer](
	[CustomerId] [int] NOT NULL,
	[ErpCustomerNo] [varchar](10) NOT NULL,
	[CustomerName] [varchar](80) NOT NULL,
	[CustomerTypeCd] [varchar](4) NOT NULL,
	[ParentCustomerId] [int] NULL,
	[CreditHoldInd] [bit] NOT NULL,
	[ActiveInd] [bit] NOT NULL,
 CONSTRAINT [PK_Customer] PRIMARY KEY CLUSTERED 
(
	[CustomerId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Customer_ErpNo] UNIQUE NONCLUSTERED 
(
	[ErpCustomerNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ref].[Site]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ref].[Site](
	[SiteCd] [char](4) NOT NULL,
	[SiteName] [varchar](60) NOT NULL,
	[SiteTypeCd] [varchar](4) NOT NULL,
	[CityNm] [varchar](40) NOT NULL,
	[StateCd] [char](2) NOT NULL,
	[TimeZoneNm] [varchar](40) NOT NULL,
	[ActiveInd] [bit] NOT NULL,
 CONSTRAINT [PK_Site] PRIMARY KEY CLUSTERED 
(
	[SiteCd] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [ref].[Supplier]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [ref].[Supplier](
	[SupplierId] [int] NOT NULL,
	[ErpVendorNo] [varchar](10) NOT NULL,
	[SupplierName] [varchar](80) NOT NULL,
	[ApprovalStatusCd] [varchar](4) NOT NULL,
	[ApprovedThruDt] [date] NULL,
 CONSTRAINT [PK_Supplier] PRIMARY KEY CLUSTERED 
(
	[SupplierId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_Supplier_ErpVendorNo] UNIQUE NONCLUSTERED 
(
	[ErpVendorNo] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [sec].[AppUser]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [sec].[AppUser](
	[UserId] [int] IDENTITY(1,1) NOT NULL,
	[LoginNm] [varchar](40) NOT NULL,
	[DisplayNm] [varchar](60) NOT NULL,
	[EmployeeId] [int] NULL,
	[RoleCd] [varchar](8) NOT NULL,
	[LastLoginDt] [datetime2](3) NULL,
	[ActiveInd] [bit] NOT NULL,
 CONSTRAINT [PK_AppUser] PRIMARY KEY CLUSTERED 
(
	[UserId] ASC
) ON [PRIMARY],
 CONSTRAINT [UQ_AppUser_LoginNm] UNIQUE NONCLUSTERED 
(
	[LoginNm] ASC
) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [stg].[EdiInspectionRaw]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [stg].[EdiInspectionRaw](
	[RawLineNo] [int] IDENTITY(1,1) NOT NULL,
	[FileNm] [varchar](80) NOT NULL,
	[RawTxt] [varchar](400) NOT NULL,
	[LoadedDt] [datetime2](3) NOT NULL
) ON [PRIMARY]
GO
/****** Object:  Table [stg].[LegacyClaim]    Script Date: 6/12/2026 7:48:03 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [stg].[LegacyClaim](
	[ClaimNo] [varchar](12) NULL,
	[CustomerId] [int] NULL,
	[OldUnitId] [int] NULL,
	[FailureDt] [date] NULL,
	[ReceivedDt] [date] NULL,
	[ClaimAmt] [decimal](10, 2) NULL
) ON [PRIMARY]
GO
CREATE UNIQUE NONCLUSTERED INDEX [UX_Installation_OpenUnit] ON [field].[Installation]
(
	[UnitId] ASC
)
WHERE ([RemovedDt] IS NULL)
WITH (ONLINE = OFF, FILLFACTOR = 90) ON [PRIMARY]
GO
CREATE UNIQUE NONCLUSTERED INDEX [UX_Installation_OpenCarPosition] ON [field].[Installation]
(
	[CarId] ASC,
	[PositionCd] ASC
)
WHERE ([RemovedDt] IS NULL)
WITH (ONLINE = OFF, FILLFACTOR = 90) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_Installation_Car] ON [field].[Installation]
(
	[CarId] ASC
) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_UnitGenealogy_Child] ON [core].[UnitGenealogy]
(
	[ChildUnitId] ASC,
	[RemovedDt] ASC
) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_Unit_Serial] ON [core].[Unit]
(
	[SerialNo] ASC
) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_InspectionReport_Car] ON [field].[InspectionReport]
(
	[CarInitial] ASC,
	[CarNo] ASC
) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_Hold_Subject] ON [qa].[Hold]
(
	[SubjectTypeCd] ASC,
	[SubjectId] ASC
) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_TestRun_Unit] ON [ops].[TestRun]
(
	[UnitId] ASC,
	[TestedDt] ASC
) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_TestRun_Tester] ON [ops].[TestRun]
(
	[TesterId] ASC
) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_WarrantyClaim_Unit] ON [field].[WarrantyClaim]
(
	[UnitId] ASC
) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_ReturnAuth_Serial] ON [field].[ReturnAuth]
(
	[SerialNo] ASC
) ON [PRIMARY]
GO
CREATE NONCLUSTERED INDEX [IX_LotConsumption_HeatLot] ON [ops].[LotConsumption]
(
	[HeatLotId] ASC
) ON [PRIMARY]
GO
CREATE CLUSTERED INDEX [ix_UnitStatusHistory] ON [core].[UnitStatusHistory]
(
	[SysEndTime] ASC,
	[SysStartTime] ASC
)
WITH (DATA_COMPRESSION = PAGE) ON [PRIMARY]
GO
ALTER TABLE [core].[Unit] ADD  CONSTRAINT [DF_Unit_CurrentCustomerId]  DEFAULT ((0)) FOR [CurrentCustomerId]
GO
ALTER TABLE [core].[Unit] ADD  CONSTRAINT [DF_Unit_CreatedDt]  DEFAULT ((sysdatetime())) FOR [CreatedDt]
GO
ALTER TABLE [core].[UnitStatus] ADD  CONSTRAINT [DF_UnitStatus_ChangedDt]  DEFAULT ((sysdatetime())) FOR [ChangedDt]
GO
ALTER TABLE [eng].[Part] ADD  CONSTRAINT [DF_Part_UomCd]  DEFAULT (('EA')) FOR [UomCd]
GO
ALTER TABLE [eng].[Part] ADD  CONSTRAINT [DF_Part_SmartInd]  DEFAULT ((0)) FOR [SmartInd]
GO
ALTER TABLE [eng].[PartProcedure] ADD  CONSTRAINT [DF_PartProcedure_SampleRatePct]  DEFAULT ((100)) FOR [SampleRatePct]
GO
ALTER TABLE [field].[InspectionReport] ADD  CONSTRAINT [DF_InspectionReport_LoadedDt]  DEFAULT ((sysdatetime())) FOR [LoadedDt]
GO
ALTER TABLE [field].[ShopVisitAction] ADD  CONSTRAINT [DF_ShopVisitAction_ReplacementUnitId]  DEFAULT ((0)) FOR [ReplacementUnitId]
GO
ALTER TABLE [ops].[WorkCenter] ADD  CONSTRAINT [DF_WorkCenter_ActiveInd]  DEFAULT ((1)) FOR [ActiveInd]
GO
ALTER TABLE [qa].[Hold] ADD  CONSTRAINT [DF_Hold_PlacedDt]  DEFAULT ((sysdatetime())) FOR [PlacedDt]
GO
ALTER TABLE [ref].[CodeValue] ADD  CONSTRAINT [DF_CodeValue_SortSeq]  DEFAULT ((0)) FOR [SortSeq]
GO
ALTER TABLE [ref].[CodeValue] ADD  CONSTRAINT [DF_CodeValue_ActiveInd]  DEFAULT ((1)) FOR [ActiveInd]
GO
ALTER TABLE [ref].[Customer] ADD  CONSTRAINT [DF_Customer_CreditHoldInd]  DEFAULT ((0)) FOR [CreditHoldInd]
GO
ALTER TABLE [ref].[Customer] ADD  CONSTRAINT [DF_Customer_ActiveInd]  DEFAULT ((1)) FOR [ActiveInd]
GO
ALTER TABLE [ref].[Site] ADD  CONSTRAINT [DF_Site_ActiveInd]  DEFAULT ((1)) FOR [ActiveInd]
GO
ALTER TABLE [sec].[AppUser] ADD  CONSTRAINT [DF_AppUser_ActiveInd]  DEFAULT ((1)) FOR [ActiveInd]
GO
ALTER TABLE [stg].[EdiInspectionRaw] ADD  CONSTRAINT [DF_EdiInspectionRaw_LoadedDt]  DEFAULT ((sysdatetime())) FOR [LoadedDt]
GO
ALTER TABLE [core].[BearingUnit]  WITH CHECK ADD  CONSTRAINT [FK_BearingUnit_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
ON DELETE CASCADE
GO
ALTER TABLE [core].[BearingUnit] CHECK CONSTRAINT [FK_BearingUnit_Unit]
GO
ALTER TABLE [core].[HeatLot]  WITH CHECK ADD  CONSTRAINT [FK_HeatLot_Supplier] FOREIGN KEY([SupplierId])
REFERENCES [ref].[Supplier] ([SupplierId])
GO
ALTER TABLE [core].[HeatLot] CHECK CONSTRAINT [FK_HeatLot_Supplier]
GO
ALTER TABLE [core].[HeatLot]  WITH CHECK ADD  CONSTRAINT [FK_HeatLot_Site] FOREIGN KEY([ReceivedSiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [core].[HeatLot] CHECK CONSTRAINT [FK_HeatLot_Site]
GO
ALTER TABLE [core].[HeatLot]  WITH CHECK ADD  CONSTRAINT [FK_HeatLot_AppUser] FOREIGN KEY([ReceivedByUserId])
REFERENCES [sec].[AppUser] ([UserId])
GO
ALTER TABLE [core].[HeatLot] CHECK CONSTRAINT [FK_HeatLot_AppUser]
GO
ALTER TABLE [core].[SensorUnit]  WITH CHECK ADD  CONSTRAINT [FK_SensorUnit_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
ON DELETE CASCADE
GO
ALTER TABLE [core].[SensorUnit] CHECK CONSTRAINT [FK_SensorUnit_Unit]
GO
ALTER TABLE [core].[Unit]  WITH CHECK ADD  CONSTRAINT [FK_Unit_PartRevision] FOREIGN KEY([PartNo], [RevCd])
REFERENCES [eng].[PartRevision] ([PartNo], [RevCd])
GO
ALTER TABLE [core].[Unit] CHECK CONSTRAINT [FK_Unit_PartRevision]
GO
ALTER TABLE [core].[Unit]  WITH CHECK ADD  CONSTRAINT [FK_Unit_Site] FOREIGN KEY([MfgSiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [core].[Unit] CHECK CONSTRAINT [FK_Unit_Site]
GO
ALTER TABLE [core].[Unit]  WITH CHECK ADD  CONSTRAINT [FK_Unit_Customer] FOREIGN KEY([CurrentCustomerId])
REFERENCES [ref].[Customer] ([CustomerId])
GO
ALTER TABLE [core].[Unit] CHECK CONSTRAINT [FK_Unit_Customer]
GO
ALTER TABLE [core].[Unit]  WITH NOCHECK ADD  CONSTRAINT [FK_Unit_WorkOrder] FOREIGN KEY([WorkOrderId])
REFERENCES [ops].[WorkOrder] ([WorkOrderId])
GO
ALTER TABLE [core].[Unit] NOCHECK CONSTRAINT [FK_Unit_WorkOrder]
GO
ALTER TABLE [core].[UnitGenealogy]  WITH CHECK ADD  CONSTRAINT [FK_UnitGenealogy_Unit_Parent] FOREIGN KEY([ParentUnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [core].[UnitGenealogy] CHECK CONSTRAINT [FK_UnitGenealogy_Unit_Parent]
GO
ALTER TABLE [core].[UnitGenealogy]  WITH CHECK ADD  CONSTRAINT [FK_UnitGenealogy_Unit_Child] FOREIGN KEY([ChildUnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [core].[UnitGenealogy] CHECK CONSTRAINT [FK_UnitGenealogy_Unit_Child]
GO
ALTER TABLE [core].[UnitGenealogy]  WITH CHECK ADD  CONSTRAINT [FK_UnitGenealogy_AppUser] FOREIGN KEY([AssembledByUserId])
REFERENCES [sec].[AppUser] ([UserId])
GO
ALTER TABLE [core].[UnitGenealogy] CHECK CONSTRAINT [FK_UnitGenealogy_AppUser]
GO
ALTER TABLE [core].[UnitStatus]  WITH CHECK ADD  CONSTRAINT [FK_UnitStatus_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [core].[UnitStatus] CHECK CONSTRAINT [FK_UnitStatus_Unit]
GO
ALTER TABLE [core].[UnitStatus]  WITH CHECK ADD  CONSTRAINT [FK_UnitStatus_Site] FOREIGN KEY([LocationSiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [core].[UnitStatus] CHECK CONSTRAINT [FK_UnitStatus_Site]
GO
ALTER TABLE [core].[UnitStatus]  WITH CHECK ADD  CONSTRAINT [FK_UnitStatus_AppUser] FOREIGN KEY([ChangedByUserId])
REFERENCES [sec].[AppUser] ([UserId])
GO
ALTER TABLE [core].[UnitStatus] CHECK CONSTRAINT [FK_UnitStatus_AppUser]
GO
ALTER TABLE [core].[ValveUnit]  WITH CHECK ADD  CONSTRAINT [FK_ValveUnit_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
ON DELETE CASCADE
GO
ALTER TABLE [core].[ValveUnit] CHECK CONSTRAINT [FK_ValveUnit_Unit]
GO
ALTER TABLE [core].[WheelsetUnit]  WITH CHECK ADD  CONSTRAINT [FK_WheelsetUnit_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
ON DELETE CASCADE
GO
ALTER TABLE [core].[WheelsetUnit] CHECK CONSTRAINT [FK_WheelsetUnit_Unit]
GO
ALTER TABLE [eng].[BomLine]  WITH CHECK ADD  CONSTRAINT [FK_BomLine_PartRevision] FOREIGN KEY([ParentPartNo], [ParentRevCd])
REFERENCES [eng].[PartRevision] ([PartNo], [RevCd])
GO
ALTER TABLE [eng].[BomLine] CHECK CONSTRAINT [FK_BomLine_PartRevision]
GO
ALTER TABLE [eng].[BomLine]  WITH CHECK ADD  CONSTRAINT [FK_BomLine_Part_Child] FOREIGN KEY([ChildPartNo])
REFERENCES [eng].[Part] ([PartNo])
GO
ALTER TABLE [eng].[BomLine] CHECK CONSTRAINT [FK_BomLine_Part_Child]
GO
ALTER TABLE [eng].[PartProcedure]  WITH CHECK ADD  CONSTRAINT [FK_PartProcedure_Part] FOREIGN KEY([PartNo])
REFERENCES [eng].[Part] ([PartNo])
GO
ALTER TABLE [eng].[PartProcedure] CHECK CONSTRAINT [FK_PartProcedure_Part]
GO
ALTER TABLE [eng].[PartProcedure]  WITH CHECK ADD  CONSTRAINT [FK_PartProcedure_TestProcedure] FOREIGN KEY([ProcedureNo], [RevNo])
REFERENCES [eng].[TestProcedure] ([ProcedureNo], [RevNo])
GO
ALTER TABLE [eng].[PartProcedure] CHECK CONSTRAINT [FK_PartProcedure_TestProcedure]
GO
ALTER TABLE [eng].[PartRevision]  WITH CHECK ADD  CONSTRAINT [FK_PartRevision_Part] FOREIGN KEY([PartNo])
REFERENCES [eng].[Part] ([PartNo])
GO
ALTER TABLE [eng].[PartRevision] CHECK CONSTRAINT [FK_PartRevision_Part]
GO
ALTER TABLE [eng].[PartRevision]  WITH CHECK ADD  CONSTRAINT [FK_PartRevision_AppUser] FOREIGN KEY([ApprovedByUserId])
REFERENCES [sec].[AppUser] ([UserId])
GO
ALTER TABLE [eng].[PartRevision] CHECK CONSTRAINT [FK_PartRevision_AppUser]
GO
ALTER TABLE [eng].[TestCharacteristic]  WITH CHECK ADD  CONSTRAINT [FK_TestCharacteristic_TestProcedure] FOREIGN KEY([ProcedureNo], [RevNo])
REFERENCES [eng].[TestProcedure] ([ProcedureNo], [RevNo])
ON DELETE CASCADE
GO
ALTER TABLE [eng].[TestCharacteristic] CHECK CONSTRAINT [FK_TestCharacteristic_TestProcedure]
GO
ALTER TABLE [field].[Car]  WITH CHECK ADD  CONSTRAINT [FK_Car_Customer] FOREIGN KEY([OwnerCustomerId])
REFERENCES [ref].[Customer] ([CustomerId])
GO
ALTER TABLE [field].[Car] CHECK CONSTRAINT [FK_Car_Customer]
GO
ALTER TABLE [field].[Installation]  WITH CHECK ADD  CONSTRAINT [FK_Installation_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [field].[Installation] CHECK CONSTRAINT [FK_Installation_Unit]
GO
ALTER TABLE [field].[Installation]  WITH CHECK ADD  CONSTRAINT [FK_Installation_Car] FOREIGN KEY([CarId])
REFERENCES [field].[Car] ([CarId])
GO
ALTER TABLE [field].[Installation] CHECK CONSTRAINT [FK_Installation_Car]
GO
ALTER TABLE [field].[Installation]  WITH CHECK ADD  CONSTRAINT [FK_Installation_Site] FOREIGN KEY([InstalledSiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [field].[Installation] CHECK CONSTRAINT [FK_Installation_Site]
GO
ALTER TABLE [field].[ReturnAuth]  WITH CHECK ADD  CONSTRAINT [FK_ReturnAuth_Customer] FOREIGN KEY([CustomerId])
REFERENCES [ref].[Customer] ([CustomerId])
GO
ALTER TABLE [field].[ReturnAuth] CHECK CONSTRAINT [FK_ReturnAuth_Customer]
GO
ALTER TABLE [field].[ShopVisit]  WITH CHECK ADD  CONSTRAINT [FK_ShopVisit_Car] FOREIGN KEY([CarId])
REFERENCES [field].[Car] ([CarId])
GO
ALTER TABLE [field].[ShopVisit] CHECK CONSTRAINT [FK_ShopVisit_Car]
GO
ALTER TABLE [field].[ShopVisit]  WITH CHECK ADD  CONSTRAINT [FK_ShopVisit_Site] FOREIGN KEY([SiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [field].[ShopVisit] CHECK CONSTRAINT [FK_ShopVisit_Site]
GO
ALTER TABLE [field].[ShopVisitAction]  WITH CHECK ADD  CONSTRAINT [FK_ShopVisitAction_ShopVisit] FOREIGN KEY([ShopVisitId])
REFERENCES [field].[ShopVisit] ([ShopVisitId])
ON DELETE CASCADE
GO
ALTER TABLE [field].[ShopVisitAction] CHECK CONSTRAINT [FK_ShopVisitAction_ShopVisit]
GO
ALTER TABLE [field].[ShopVisitAction]  WITH CHECK ADD  CONSTRAINT [FK_ShopVisitAction_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [field].[ShopVisitAction] CHECK CONSTRAINT [FK_ShopVisitAction_Unit]
GO
ALTER TABLE [field].[WarrantyClaim]  WITH CHECK ADD  CONSTRAINT [FK_WarrantyClaim_Customer] FOREIGN KEY([CustomerId])
REFERENCES [ref].[Customer] ([CustomerId])
GO
ALTER TABLE [field].[WarrantyClaim] CHECK CONSTRAINT [FK_WarrantyClaim_Customer]
GO
ALTER TABLE [field].[WarrantyClaim]  WITH CHECK ADD  CONSTRAINT [FK_WarrantyClaim_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [field].[WarrantyClaim] CHECK CONSTRAINT [FK_WarrantyClaim_Unit]
GO
ALTER TABLE [field].[WarrantyClaim]  WITH CHECK ADD  CONSTRAINT [FK_WarrantyClaim_ReturnAuth] FOREIGN KEY([ReturnAuthId])
REFERENCES [field].[ReturnAuth] ([ReturnAuthId])
GO
ALTER TABLE [field].[WarrantyClaim] CHECK CONSTRAINT [FK_WarrantyClaim_ReturnAuth]
GO
ALTER TABLE [ops].[LotConsumption]  WITH CHECK ADD  CONSTRAINT [FK_LotConsumption_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [ops].[LotConsumption] CHECK CONSTRAINT [FK_LotConsumption_Unit]
GO
ALTER TABLE [ops].[LotConsumption]  WITH NOCHECK ADD  CONSTRAINT [FK_LotConsumption_HeatLot] FOREIGN KEY([HeatLotId])
REFERENCES [core].[HeatLot] ([HeatLotId])
GO
ALTER TABLE [ops].[LotConsumption] CHECK CONSTRAINT [FK_LotConsumption_HeatLot]
GO
ALTER TABLE [ops].[Shipment]  WITH CHECK ADD  CONSTRAINT [FK_Shipment_Site] FOREIGN KEY([FromSiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [ops].[Shipment] CHECK CONSTRAINT [FK_Shipment_Site]
GO
ALTER TABLE [ops].[Shipment]  WITH CHECK ADD  CONSTRAINT [FK_Shipment_Customer] FOREIGN KEY([CustomerId])
REFERENCES [ref].[Customer] ([CustomerId])
GO
ALTER TABLE [ops].[Shipment] CHECK CONSTRAINT [FK_Shipment_Customer]
GO
ALTER TABLE [ops].[Shipment]  WITH CHECK ADD  CONSTRAINT [FK_Shipment_Carrier] FOREIGN KEY([CarrierId])
REFERENCES [ref].[Carrier] ([CarrierId])
GO
ALTER TABLE [ops].[Shipment] CHECK CONSTRAINT [FK_Shipment_Carrier]
GO
ALTER TABLE [ops].[ShipmentUnit]  WITH CHECK ADD  CONSTRAINT [FK_ShipmentUnit_Shipment] FOREIGN KEY([ShipmentId])
REFERENCES [ops].[Shipment] ([ShipmentId])
ON DELETE CASCADE
GO
ALTER TABLE [ops].[ShipmentUnit] CHECK CONSTRAINT [FK_ShipmentUnit_Shipment]
GO
ALTER TABLE [ops].[ShipmentUnit]  WITH CHECK ADD  CONSTRAINT [FK_ShipmentUnit_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [ops].[ShipmentUnit] CHECK CONSTRAINT [FK_ShipmentUnit_Unit]
GO
ALTER TABLE [ops].[TestReading]  WITH CHECK ADD  CONSTRAINT [FK_TestReading_TestRun] FOREIGN KEY([TestRunId])
REFERENCES [ops].[TestRun] ([TestRunId])
ON DELETE CASCADE
GO
ALTER TABLE [ops].[TestReading] CHECK CONSTRAINT [FK_TestReading_TestRun]
GO
ALTER TABLE [ops].[TestRun]  WITH CHECK ADD  CONSTRAINT [FK_TestRun_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [ops].[TestRun] CHECK CONSTRAINT [FK_TestRun_Unit]
GO
ALTER TABLE [ops].[TestRun]  WITH CHECK ADD  CONSTRAINT [FK_TestRun_TestProcedure] FOREIGN KEY([ProcedureNo], [RevNo])
REFERENCES [eng].[TestProcedure] ([ProcedureNo], [RevNo])
GO
ALTER TABLE [ops].[TestRun] CHECK CONSTRAINT [FK_TestRun_TestProcedure]
GO
ALTER TABLE [ops].[TestRun]  WITH CHECK ADD  CONSTRAINT [FK_TestRun_WorkOrderOperation] FOREIGN KEY([WorkOrderId], [OpSeq])
REFERENCES [ops].[WorkOrderOperation] ([WorkOrderId], [OpSeq])
GO
ALTER TABLE [ops].[TestRun] CHECK CONSTRAINT [FK_TestRun_WorkOrderOperation]
GO
ALTER TABLE [ops].[TestRun]  WITH CHECK ADD  CONSTRAINT [FK_TestRun_Site] FOREIGN KEY([SiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [ops].[TestRun] CHECK CONSTRAINT [FK_TestRun_Site]
GO
ALTER TABLE [ops].[WorkCenter]  WITH CHECK ADD  CONSTRAINT [FK_WorkCenter_Site] FOREIGN KEY([SiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [ops].[WorkCenter] CHECK CONSTRAINT [FK_WorkCenter_Site]
GO
ALTER TABLE [ops].[WorkOrder]  WITH CHECK ADD  CONSTRAINT [FK_WorkOrder_PartRevision] FOREIGN KEY([PartNo], [RevCd])
REFERENCES [eng].[PartRevision] ([PartNo], [RevCd])
GO
ALTER TABLE [ops].[WorkOrder] CHECK CONSTRAINT [FK_WorkOrder_PartRevision]
GO
ALTER TABLE [ops].[WorkOrder]  WITH CHECK ADD  CONSTRAINT [FK_WorkOrder_Site] FOREIGN KEY([SiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [ops].[WorkOrder] CHECK CONSTRAINT [FK_WorkOrder_Site]
GO
ALTER TABLE [ops].[WorkOrderOperation]  WITH CHECK ADD  CONSTRAINT [FK_WorkOrderOperation_WorkOrder] FOREIGN KEY([WorkOrderId])
REFERENCES [ops].[WorkOrder] ([WorkOrderId])
ON DELETE CASCADE
GO
ALTER TABLE [ops].[WorkOrderOperation] CHECK CONSTRAINT [FK_WorkOrderOperation_WorkOrder]
GO
ALTER TABLE [ops].[WorkOrderOperation]  WITH CHECK ADD  CONSTRAINT [FK_WorkOrderOperation_WorkCenter] FOREIGN KEY([WorkCenterId])
REFERENCES [ops].[WorkCenter] ([WorkCenterId])
GO
ALTER TABLE [ops].[WorkOrderOperation] CHECK CONSTRAINT [FK_WorkOrderOperation_WorkCenter]
GO
ALTER TABLE [qa].[Hold]  WITH CHECK ADD  CONSTRAINT [FK_Hold_AppUser_Placed] FOREIGN KEY([PlacedByUserId])
REFERENCES [sec].[AppUser] ([UserId])
GO
ALTER TABLE [qa].[Hold] CHECK CONSTRAINT [FK_Hold_AppUser_Placed]
GO
ALTER TABLE [qa].[Hold]  WITH CHECK ADD  CONSTRAINT [FK_Hold_AppUser_Released] FOREIGN KEY([ReleasedByUserId])
REFERENCES [sec].[AppUser] ([UserId])
GO
ALTER TABLE [qa].[Hold] CHECK CONSTRAINT [FK_Hold_AppUser_Released]
GO
ALTER TABLE [qa].[NcrAction]  WITH CHECK ADD  CONSTRAINT [FK_NcrAction_Nonconformance] FOREIGN KEY([NcrId])
REFERENCES [qa].[Nonconformance] ([NcrId])
ON DELETE CASCADE
GO
ALTER TABLE [qa].[NcrAction] CHECK CONSTRAINT [FK_NcrAction_Nonconformance]
GO
ALTER TABLE [qa].[Nonconformance]  WITH CHECK ADD  CONSTRAINT [FK_Nonconformance_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [qa].[Nonconformance] CHECK CONSTRAINT [FK_Nonconformance_Unit]
GO
ALTER TABLE [qa].[Nonconformance]  WITH CHECK ADD  CONSTRAINT [FK_Nonconformance_HeatLot] FOREIGN KEY([HeatLotId])
REFERENCES [core].[HeatLot] ([HeatLotId])
GO
ALTER TABLE [qa].[Nonconformance] CHECK CONSTRAINT [FK_Nonconformance_HeatLot]
GO
ALTER TABLE [qa].[Nonconformance]  WITH CHECK ADD  CONSTRAINT [FK_Nonconformance_Site] FOREIGN KEY([FoundSiteCd])
REFERENCES [ref].[Site] ([SiteCd])
GO
ALTER TABLE [qa].[Nonconformance] CHECK CONSTRAINT [FK_Nonconformance_Site]
GO
ALTER TABLE [qa].[Nonconformance]  WITH CHECK ADD  CONSTRAINT [FK_Nonconformance_AppUser] FOREIGN KEY([FoundByUserId])
REFERENCES [sec].[AppUser] ([UserId])
GO
ALTER TABLE [qa].[Nonconformance] CHECK CONSTRAINT [FK_Nonconformance_AppUser]
GO
ALTER TABLE [qa].[Recall]  WITH CHECK ADD  CONSTRAINT [FK_Recall_HeatLot] FOREIGN KEY([HeatLotId])
REFERENCES [core].[HeatLot] ([HeatLotId])
GO
ALTER TABLE [qa].[Recall] CHECK CONSTRAINT [FK_Recall_HeatLot]
GO
ALTER TABLE [qa].[Recall]  WITH CHECK ADD  CONSTRAINT [FK_Recall_Nonconformance] FOREIGN KEY([SourceNcrId])
REFERENCES [qa].[Nonconformance] ([NcrId])
GO
ALTER TABLE [qa].[Recall] CHECK CONSTRAINT [FK_Recall_Nonconformance]
GO
ALTER TABLE [qa].[RecallUnit]  WITH CHECK ADD  CONSTRAINT [FK_RecallUnit_Recall] FOREIGN KEY([RecallId])
REFERENCES [qa].[Recall] ([RecallId])
ON DELETE CASCADE
GO
ALTER TABLE [qa].[RecallUnit] CHECK CONSTRAINT [FK_RecallUnit_Recall]
GO
ALTER TABLE [qa].[RecallUnit]  WITH CHECK ADD  CONSTRAINT [FK_RecallUnit_Unit] FOREIGN KEY([UnitId])
REFERENCES [core].[Unit] ([UnitId])
GO
ALTER TABLE [qa].[RecallUnit] CHECK CONSTRAINT [FK_RecallUnit_Unit]
GO
ALTER TABLE [ref].[Customer]  WITH CHECK ADD  CONSTRAINT [FK_Customer_ParentCustomer] FOREIGN KEY([ParentCustomerId])
REFERENCES [ref].[Customer] ([CustomerId])
GO
ALTER TABLE [ref].[Customer] CHECK CONSTRAINT [FK_Customer_ParentCustomer]
GO
ALTER TABLE [qa].[Hold]  WITH CHECK ADD  CONSTRAINT [CK_Hold_SubjectType] CHECK  (([SubjectTypeCd]='U' OR [SubjectTypeCd]='L' OR [SubjectTypeCd]='S' OR [SubjectTypeCd]='K'))
GO
ALTER TABLE [qa].[Hold] CHECK CONSTRAINT [CK_Hold_SubjectType]
GO
ALTER TABLE [qa].[Nonconformance]  WITH CHECK ADD  CONSTRAINT [CK_Nonconformance_Subject] CHECK  (([UnitId] IS NOT NULL AND [HeatLotId] IS NULL OR [UnitId] IS NULL AND [HeatLotId] IS NOT NULL))
GO
ALTER TABLE [qa].[Nonconformance] CHECK CONSTRAINT [CK_Nonconformance_Subject]
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set BRG_CLASS.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'BearingUnit', @level2type=N'COLUMN',@level2name=N'BearingClassCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Castings and steel received, by heat.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'HeatLot'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Heat number stamped by the foundry or mill. Foundries reuse each other''s numbers.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'HeatLot', @level2type=N'COLUMN',@level2name=N'HeatNo'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set MATL.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'HeatLot', @level2type=N'COLUMN',@level2name=N'MaterialSpecCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'One serialised item we made or bought.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'Unit'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'What is built into what.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'UnitGenealogy'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set ASM_POS.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'UnitGenealogy', @level2type=N'COLUMN',@level2name=N'PositionCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set UNIT_STAT.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'UnitStatus', @level2type=N'COLUMN',@level2name=N'StatusCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set BRAKE.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'ValveUnit', @level2type=N'COLUMN',@level2name=N'BrakeTypeCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'S service, E emergency. Empty on a complete valve.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'ValveUnit', @level2type=N'COLUMN',@level2name=N'PortionCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Next clean, oil, test and stencil date.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'ValveUnit', @level2type=N'COLUMN',@level2name=N'COTSDueDt'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Tape size diameter, inches.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'WheelsetUnit', @level2type=N'COLUMN',@level2name=N'WheelDiaIn'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Back-to-back distance, millimetres.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'WheelsetUnit', @level2type=N'COLUMN',@level2name=N'BackToBackMm'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set GAUGE.' , @level0type=N'SCHEMA',@level0name=N'core', @level1type=N'TABLE',@level1name=N'WheelsetUnit', @level2type=N'COLUMN',@level2name=N'GaugeCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Balloon number on the assembly drawing.' , @level0type=N'SCHEMA',@level0name=N'eng', @level1type=N'TABLE',@level1name=N'BomLine', @level2type=N'COLUMN',@level2name=N'FindNo'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set PART_CLASS.' , @level0type=N'SCHEMA',@level0name=N'eng', @level1type=N'TABLE',@level1name=N'Part', @level2type=N'COLUMN',@level2name=N'PartClassCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Product family number assigned in the PLM system.' , @level0type=N'SCHEMA',@level0name=N'eng', @level1type=N'TABLE',@level1name=N'Part', @level2type=N'COLUMN',@level2name=N'FamilyId'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set PART_STAT.' , @level0type=N'SCHEMA',@level0name=N'eng', @level1type=N'TABLE',@level1name=N'Part', @level2type=N'COLUMN',@level2name=N'StatusCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Share of units that must be tested, percent.' , @level0type=N'SCHEMA',@level0name=N'eng', @level1type=N'TABLE',@level1name=N'PartProcedure', @level2type=N'COLUMN',@level2name=N'SampleRatePct'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Engineering change order that released the revision.' , @level0type=N'SCHEMA',@level0name=N'eng', @level1type=N'TABLE',@level1name=N'PartRevision', @level2type=N'COLUMN',@level2name=N'EcoNo'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set BENCH.' , @level0type=N'SCHEMA',@level0name=N'eng', @level1type=N'TABLE',@level1name=N'TestProcedure', @level2type=N'COLUMN',@level2name=N'BenchTypeCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Rail cars we have seen.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'Car'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set CAR_TYPE.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'Car', @level2type=N'COLUMN',@level2name=N'CarTypeCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Car initial as received.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'InspectionReport', @level2type=N'COLUMN',@level2name=N'CarInitial'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Car number as received.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'InspectionReport', @level2type=N'COLUMN',@level2name=N'CarNo'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set DEFECT.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'InspectionReport', @level2type=N'COLUMN',@level2name=N'DefectCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Units fitted to cars.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'Installation'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set CAR_POS.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'Installation', @level2type=N'COLUMN',@level2name=N'PositionCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set RA_STAT.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'ReturnAuth', @level2type=N'COLUMN',@level2name=N'StatusCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set SHOP_ACT.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'ShopVisitAction', @level2type=N'COLUMN',@level2name=N'ActionCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Unit worked on.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'ShopVisitAction', @level2type=N'COLUMN',@level2name=N'UnitId'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Date the part failed in service.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'WarrantyClaim', @level2type=N'COLUMN',@level2name=N'FailureDt'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set CLM_STAT.' , @level0type=N'SCHEMA',@level0name=N'field', @level1type=N'TABLE',@level1name=N'WarrantyClaim', @level2type=N'COLUMN',@level2name=N'StatusCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Heat lots used up in a unit.' , @level0type=N'SCHEMA',@level0name=N'ops', @level1type=N'TABLE',@level1name=N'LotConsumption'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Bill of lading number.' , @level0type=N'SCHEMA',@level0name=N'ops', @level1type=N'TABLE',@level1name=N'Shipment', @level2type=N'COLUMN',@level2name=N'BolNo'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Employee id of the tester.' , @level0type=N'SCHEMA',@level0name=N'ops', @level1type=N'TABLE',@level1name=N'TestRun', @level2type=N'COLUMN',@level2name=N'TesterId'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'P pass, F fail.' , @level0type=N'SCHEMA',@level0name=N'ops', @level1type=N'TABLE',@level1name=N'TestRun', @level2type=N'COLUMN',@level2name=N'ResultCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set WO_STAT.' , @level0type=N'SCHEMA',@level0name=N'ops', @level1type=N'TABLE',@level1name=N'WorkOrder', @level2type=N'COLUMN',@level2name=N'StatusCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'SAP sales order. Held for display only.' , @level0type=N'SCHEMA',@level0name=N'ops', @level1type=N'TABLE',@level1name=N'WorkOrder', @level2type=N'COLUMN',@level2name=N'ErpSalesOrderNo'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Quality and shipping holds.' , @level0type=N'SCHEMA',@level0name=N'qa', @level1type=N'TABLE',@level1name=N'Hold'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set DEFECT.' , @level0type=N'SCHEMA',@level0name=N'qa', @level1type=N'TABLE',@level1name=N'Nonconformance', @level2type=N'COLUMN',@level2name=N'DefectCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set NCR_DISP.' , @level0type=N'SCHEMA',@level0name=N'qa', @level1type=N'TABLE',@level1name=N'Nonconformance', @level2type=N'COLUMN',@level2name=N'DispositionCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Heat lot being recalled.' , @level0type=N'SCHEMA',@level0name=N'qa', @level1type=N'TABLE',@level1name=N'Recall', @level2type=N'COLUMN',@level2name=N'HeatLotId'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set RCL_DISP.' , @level0type=N'SCHEMA',@level0name=N'qa', @level1type=N'TABLE',@level1name=N'RecallUnit', @level2type=N'COLUMN',@level2name=N'DispositionCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Name of the code set.' , @level0type=N'SCHEMA',@level0name=N'ref', @level1type=N'TABLE',@level1name=N'CodeValue', @level2type=N'COLUMN',@level2name=N'CodeSetNm'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Stored code.' , @level0type=N'SCHEMA',@level0name=N'ref', @level1type=N'TABLE',@level1name=N'CodeValue', @level2type=N'COLUMN',@level2name=N'CodeVal'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Meaning shown on screen.' , @level0type=N'SCHEMA',@level0name=N'ref', @level1type=N'TABLE',@level1name=N'CodeValue', @level2type=N'COLUMN',@level2name=N'CodeDesc'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Sold-to number in ERP.' , @level0type=N'SCHEMA',@level0name=N'ref', @level1type=N'TABLE',@level1name=N'Customer', @level2type=N'COLUMN',@level2name=N'ErpCustomerNo'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set CUST_TYPE.' , @level0type=N'SCHEMA',@level0name=N'ref', @level1type=N'TABLE',@level1name=N'Customer', @level2type=N'COLUMN',@level2name=N'CustomerTypeCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Four-character site code, same as ERP plant code.' , @level0type=N'SCHEMA',@level0name=N'ref', @level1type=N'TABLE',@level1name=N'Site', @level2type=N'COLUMN',@level2name=N'SiteCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'PLT, SVC or DC. Code set SITE_TYPE.' , @level0type=N'SCHEMA',@level0name=N'ref', @level1type=N'TABLE',@level1name=N'Site', @level2type=N'COLUMN',@level2name=N'SiteTypeCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Windows time zone name.' , @level0type=N'SCHEMA',@level0name=N'ref', @level1type=N'TABLE',@level1name=N'Site', @level2type=N'COLUMN',@level2name=N'TimeZoneNm'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set SUPP_APPR.' , @level0type=N'SCHEMA',@level0name=N'ref', @level1type=N'TABLE',@level1name=N'Supplier', @level2type=N'COLUMN',@level2name=N'ApprovalStatusCd'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'HR employee id. Empty for service accounts.' , @level0type=N'SCHEMA',@level0name=N'sec', @level1type=N'TABLE',@level1name=N'AppUser', @level2type=N'COLUMN',@level2name=N'EmployeeId'
GO
EXEC sys.sp_addextendedproperty @name=N'MS_Description', @value=N'Code set APP_ROLE.' , @level0type=N'SCHEMA',@level0name=N'sec', @level1type=N'TABLE',@level1name=N'AppUser', @level2type=N'COLUMN',@level2name=N'RoleCd'
GO
