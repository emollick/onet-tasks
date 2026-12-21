USE [LabTrack]
GO
/****** Object:  Table [dbo].[account]    Script Date: 12/7/2026 8:12:41 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[account](
	[account_id] [int] IDENTITY(1,1) NOT NULL,
	[account_no] [varchar](8) NOT NULL,
	[account_name] [varchar](80) NOT NULL,
	[account_type] [char](1) NOT NULL,
	[parent_account_id] [int] NULL,
	[address_1] [varchar](60) NULL,
	[city] [varchar](40) NULL,
	[state_code] [char](2) NULL,
	[postal_code] [varchar](10) NULL,
	[phone] [varchar](20) NULL,
	[discount_pct] [decimal](5, 2) NOT NULL,
	[credit_hold] [bit] NOT NULL,
	[is_active] [bit] NOT NULL,
	[created_at] [datetime2](0) NOT NULL,
 CONSTRAINT [PK_account] PRIMARY KEY CLUSTERED 
(
	[account_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_account_account_no] UNIQUE NONCLUSTERED 
(
	[account_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[account_contact]    Script Date: 12/7/2026 8:12:41 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[account_contact](
	[contact_id] [int] IDENTITY(1,1) NOT NULL,
	[account_id] [int] NOT NULL,
	[first_name] [varchar](40) NOT NULL,
	[last_name] [varchar](40) NOT NULL,
	[email] [varchar](120) NULL,
	[phone] [varchar](20) NULL,
	[is_report_recipient] [bit] NOT NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_account_contact] PRIMARY KEY CLUSTERED 
(
	[contact_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[analyte]    Script Date: 12/7/2026 8:12:41 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[analyte](
	[analyte_id] [int] IDENTITY(1,1) NOT NULL,
	[analyte_code] [varchar](8) NOT NULL,
	[analyte_name] [varchar](60) NOT NULL,
	[display_order] [smallint] NOT NULL,
 CONSTRAINT [PK_analyte] PRIMARY KEY CLUSTERED 
(
	[analyte_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_analyte_analyte_code] UNIQUE NONCLUSTERED 
(
	[analyte_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[batch]    Script Date: 12/7/2026 8:12:41 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[batch](
	[batch_id] [int] IDENTITY(1,1) NOT NULL,
	[batch_no] [varchar](14) NOT NULL,
	[method_id] [int] NOT NULL,
	[instrument_id] [int] NULL,
	[analyst_employee_id] [int] NOT NULL,
	[run_started_at] [datetime2](0) NOT NULL,
	[run_finished_at] [datetime2](0) NULL,
	[status] [char](1) NOT NULL,
 CONSTRAINT [PK_batch] PRIMARY KEY CLUSTERED 
(
	[batch_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_batch_batch_no] UNIQUE NONCLUSTERED 
(
	[batch_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[county]    Script Date: 12/7/2026 8:12:42 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[county](
	[county_fips] [char](5) NOT NULL,
	[county_name] [varchar](40) NOT NULL,
	[state_code] [char](2) NOT NULL,
 CONSTRAINT [PK_county] PRIMARY KEY CLUSTERED 
(
	[county_fips] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[crop]    Script Date: 12/7/2026 8:12:42 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[crop](
	[crop_id] [int] IDENTITY(1,1) NOT NULL,
	[crop_code] [varchar](6) NOT NULL,
	[crop_name] [varchar](40) NOT NULL,
	[yield_unit] [varchar](8) NOT NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_crop] PRIMARY KEY CLUSTERED 
(
	[crop_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_crop_crop_code] UNIQUE NONCLUSTERED 
(
	[crop_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[employee]    Script Date: 12/7/2026 8:12:42 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[employee](
	[employee_id] [int] IDENTITY(1,1) NOT NULL,
	[badge_no] [varchar](6) NOT NULL,
	[first_name] [varchar](40) NOT NULL,
	[last_name] [varchar](40) NOT NULL,
	[role_code] [char](3) NOT NULL,
	[is_seasonal] [bit] NOT NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_employee] PRIMARY KEY CLUSTERED 
(
	[employee_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[field]    Script Date: 12/7/2026 8:12:42 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[field](
	[field_id] [int] IDENTITY(1,1) NOT NULL,
	[grower_account_id] [int] NOT NULL,
	[field_name] [varchar](60) NOT NULL,
	[county_fips] [char](5) NULL,
	[legal_desc] [varchar](60) NULL,
	[acres] [decimal](7, 1) NULL,
	[latitude] [decimal](9, 6) NULL,
	[longitude] [decimal](9, 6) NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_field] PRIMARY KEY CLUSTERED 
(
	[field_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[instr_load_stage]    Script Date: 12/7/2026 8:12:43 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[instr_load_stage](
	[file_name] [varchar](120) NULL,
	[line_no] [int] NULL,
	[asset_tag] [varchar](10) NULL,
	[batch_no] [varchar](14) NULL,
	[lab_no_text] [varchar](20) NULL,
	[channel] [varchar](12) NULL,
	[raw_value] [varchar](30) NULL,
	[read_at] [datetime2](0) NULL,
	[loaded_at] [datetime2](0) NULL
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[instrument]    Script Date: 12/7/2026 8:12:43 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[instrument](
	[instrument_id] [int] IDENTITY(1,1) NOT NULL,
	[asset_tag] [varchar](10) NOT NULL,
	[instrument_name] [varchar](60) NOT NULL,
	[serial_no] [varchar](40) NULL,
	[room_no] [varchar](8) NULL,
	[in_service_on] [date] NOT NULL,
	[out_of_service_on] [date] NULL,
 CONSTRAINT [PK_instrument] PRIMARY KEY CLUSTERED 
(
	[instrument_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_instrument_asset_tag] UNIQUE NONCLUSTERED 
(
	[asset_tag] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[invoice]    Script Date: 12/7/2026 8:12:43 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[invoice](
	[invoice_id] [int] IDENTITY(1,1) NOT NULL,
	[invoice_no] [varchar](10) NOT NULL,
	[account_id] [int] NOT NULL,
	[invoice_date] [date] NOT NULL,
	[due_date] [date] NOT NULL,
	[status] [char](1) NOT NULL,
 CONSTRAINT [PK_invoice] PRIMARY KEY CLUSTERED 
(
	[invoice_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_invoice_invoice_no] UNIQUE NONCLUSTERED 
(
	[invoice_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[invoice_line]    Script Date: 12/7/2026 8:12:43 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[invoice_line](
	[invoice_id] [int] NOT NULL,
	[line_no] [smallint] NOT NULL,
	[package_id] [int] NULL,
	[submission_no] [varchar](10) NULL,
	[line_desc] [varchar](80) NOT NULL,
	[quantity] [decimal](8, 2) NOT NULL,
	[unit_price] [decimal](9, 2) NOT NULL,
	[line_amount]  AS (CONVERT([decimal](11, 2),[quantity]*[unit_price])) PERSISTED NOT NULL,
 CONSTRAINT [PK_invoice_line] PRIMARY KEY CLUSTERED 
(
	[invoice_id] ASC,
	[line_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[manure_sample]    Script Date: 12/7/2026 8:12:44 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[manure_sample](
	[sample_id] [int] NOT NULL,
	[source_code] [char](3) NOT NULL,
	[is_liquid] [bit] NOT NULL,
	[application_method] [varchar](30) NULL,
 CONSTRAINT [PK_manure_sample] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[method]    Script Date: 12/7/2026 8:12:44 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[method](
	[method_id] [int] IDENTITY(1,1) NOT NULL,
	[method_code] [varchar](12) NOT NULL,
	[method_name] [varchar](80) NOT NULL,
	[analyte_id] [int] NOT NULL,
	[reporting_unit] [varchar](12) NOT NULL,
	[detection_limit] [decimal](9, 4) NULL,
	[reference_text] [varchar](120) NULL,
	[effective_from] [date] NOT NULL,
	[retired_on] [date] NULL,
 CONSTRAINT [PK_method] PRIMARY KEY CLUSTERED 
(
	[method_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_method_method_code] UNIQUE NONCLUSTERED 
(
	[method_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[package_method]    Script Date: 12/7/2026 8:12:44 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[package_method](
	[package_id] [int] NOT NULL,
	[method_id] [int] NOT NULL,
	[run_seq] [smallint] NOT NULL,
 CONSTRAINT [PK_package_method] PRIMARY KEY CLUSTERED 
(
	[package_id] ASC,
	[method_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[plant_sample]    Script Date: 12/7/2026 8:12:44 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[plant_sample](
	[sample_id] [int] NOT NULL,
	[crop_id] [int] NOT NULL,
	[growth_stage] [varchar](12) NULL,
	[plant_part] [varchar](30) NULL,
 CONSTRAINT [PK_plant_sample] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[portal_user]    Script Date: 12/7/2026 8:12:45 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[portal_user](
	[portal_user_id] [int] IDENTITY(1,1) NOT NULL,
	[contact_id] [int] NOT NULL,
	[login_email] [varchar](120) NOT NULL,
	[status] [char](1) NOT NULL,
	[mfa_enabled] [bit] NOT NULL,
	[last_login_at] [datetime2](0) NULL,
 CONSTRAINT [PK_portal_user] PRIMARY KEY CLUSTERED 
(
	[portal_user_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_portal_user_contact_id] UNIQUE NONCLUSTERED 
(
	[contact_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_portal_user_login_email] UNIQUE NONCLUSTERED 
(
	[login_email] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[qc_result]    Script Date: 12/7/2026 8:12:45 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[qc_result](
	[qc_result_id] [int] IDENTITY(1,1) NOT NULL,
	[batch_id] [int] NOT NULL,
	[qc_type] [char](1) NOT NULL,
	[ref_material_id] [int] NULL,
	[tray_position] [smallint] NOT NULL,
	[expected_value] [decimal](12, 4) NULL,
	[measured_value] [decimal](12, 4) NOT NULL,
	[passed] [bit] NOT NULL,
 CONSTRAINT [PK_qc_result] PRIMARY KEY CLUSTERED 
(
	[qc_result_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[recommendation]    Script Date: 12/7/2026 8:12:45 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[recommendation](
	[recommendation_id] [int] IDENTITY(1,1) NOT NULL,
	[sample_id] [int] NOT NULL,
	[plan_seq] [tinyint] NOT NULL,
	[analyte_id] [int] NOT NULL,
	[rate_lb_ac] [decimal](7, 1) NOT NULL,
	[basis_code] [char](1) NOT NULL,
	[approved_by_badge] [varchar](6) NULL,
	[created_at] [datetime2](0) NOT NULL,
 CONSTRAINT [PK_recommendation] PRIMARY KEY CLUSTERED 
(
	[recommendation_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_recommendation] UNIQUE NONCLUSTERED 
(
	[sample_id] ASC,
	[plan_seq] ASC,
	[analyte_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[reference_material]    Script Date: 12/7/2026 8:12:45 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[reference_material](
	[ref_material_id] [int] IDENTITY(1,1) NOT NULL,
	[lot_no] [varchar](20) NOT NULL,
	[material_name] [varchar](80) NOT NULL,
	[supplier_name] [varchar](60) NOT NULL,
	[received_on] [date] NOT NULL,
	[expires_on] [date] NULL,
 CONSTRAINT [PK_reference_material] PRIMARY KEY CLUSTERED 
(
	[ref_material_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_reference_material_lot_no] UNIQUE NONCLUSTERED 
(
	[lot_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[report]    Script Date: 12/7/2026 8:12:46 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[report](
	[report_id] [int] IDENTITY(1,1) NOT NULL,
	[submission_id] [int] NOT NULL,
	[revision_no] [tinyint] NOT NULL,
	[reason_code] [char](2) NOT NULL,
	[issued_at] [datetime2](0) NOT NULL,
	[issued_by_employee_id] [int] NOT NULL,
	[pdf_path] [varchar](200) NOT NULL,
 CONSTRAINT [PK_report] PRIMARY KEY CLUSTERED 
(
	[report_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_report] UNIQUE NONCLUSTERED 
(
	[submission_id] ASC,
	[revision_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[result]    Script Date: 12/7/2026 8:12:46 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[result](
	[result_id] [bigint] IDENTITY(1,1) NOT NULL,
	[sample_id] [int] NOT NULL,
	[method_id] [int] NOT NULL,
	[run_no] [tinyint] NOT NULL,
	[batch_id] [int] NULL,
	[result_value] [decimal](12, 4) NULL,
	[qualifier] [char](1) NULL,
	[status] [char](1) NOT NULL,
	[reviewed_by_employee_id] [int] NULL,
	[reviewed_at] [datetime2](0) NULL,
 CONSTRAINT [PK_result] PRIMARY KEY CLUSTERED 
(
	[result_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_result] UNIQUE NONCLUSTERED 
(
	[sample_id] ASC,
	[method_id] ASC,
	[run_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[result_bak_20251103]    Script Date: 12/7/2026 8:12:46 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[result_bak_20251103](
	[result_id] [bigint] NOT NULL,
	[sample_id] [int] NOT NULL,
	[method_id] [int] NOT NULL,
	[batch_id] [int] NULL,
	[result_value] [decimal](9, 3) NULL,
	[units] [varchar](12) NULL,
	[qualifier] [char](1) NULL,
	[status] [char](1) NOT NULL,
	[reviewed_by_employee_id] [int] NULL,
	[reviewed_at] [datetime2](0) NULL
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[sample]    Script Date: 12/7/2026 8:12:46 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[sample](
	[sample_id] [int] IDENTITY(1,1) NOT NULL,
	[submission_id] [int] NOT NULL,
	[lab_year] [smallint] NOT NULL,
	[lab_no] [int] NOT NULL,
	[sample_type] [char](1) NOT NULL,
	[field_id] [int] NULL,
	[client_sample_ref] [varchar](30) NULL,
	[parent_sample_id] [int] NULL,
	[collected_on] [date] NULL,
	[status] [char](1) NOT NULL,
 CONSTRAINT [PK_sample] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_sample] UNIQUE NONCLUSTERED 
(
	[lab_year] ASC,
	[lab_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[sample_crop_plan]    Script Date: 12/7/2026 8:12:47 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[sample_crop_plan](
	[sample_id] [int] NOT NULL,
	[plan_seq] [tinyint] NOT NULL,
	[crop_id] [int] NOT NULL,
	[yield_goal] [decimal](7, 1) NULL,
 CONSTRAINT [PK_sample_crop_plan] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC,
	[plan_seq] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[sample_package]    Script Date: 12/7/2026 8:12:47 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[sample_package](
	[sample_id] [int] NOT NULL,
	[package_id] [int] NOT NULL,
	[ordered_at] [datetime2](0) NOT NULL,
	[is_add_on] [bit] NOT NULL,
 CONSTRAINT [PK_sample_package] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC,
	[package_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[soil_sample]    Script Date: 12/7/2026 8:12:47 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[soil_sample](
	[sample_id] [int] NOT NULL,
	[depth_top_in] [decimal](4, 1) NOT NULL,
	[depth_bottom_in] [decimal](4, 1) NOT NULL,
	[previous_crop_id] [int] NULL,
	[grid_zone] [varchar](12) NULL,
 CONSTRAINT [PK_soil_sample] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[submission]    Script Date: 12/7/2026 8:12:47 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[submission](
	[submission_id] [int] IDENTITY(1,1) NOT NULL,
	[submission_no] [varchar](10) NOT NULL,
	[submitter_account_id] [int] NOT NULL,
	[grower_account_id] [int] NULL,
	[contact_id] [int] NULL,
	[received_at] [datetime2](0) NOT NULL,
	[received_by_employee_id] [int] NOT NULL,
	[carrier_code] [char](3) NOT NULL,
	[po_no] [varchar](20) NULL,
	[is_rush] [bit] NOT NULL,
	[status] [char](1) NOT NULL,
 CONSTRAINT [PK_submission] PRIMARY KEY CLUSTERED 
(
	[submission_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_submission_submission_no] UNIQUE NONCLUSTERED 
(
	[submission_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[sufficiency_range]    Script Date: 12/7/2026 8:12:48 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[sufficiency_range](
	[crop_id] [int] NOT NULL,
	[analyte_id] [int] NOT NULL,
	[rating_code] [char](2) NOT NULL,
	[low_value] [decimal](9, 3) NOT NULL,
	[high_value] [decimal](9, 3) NULL,
 CONSTRAINT [PK_sufficiency_range] PRIMARY KEY CLUSTERED 
(
	[crop_id] ASC,
	[analyte_id] ASC,
	[rating_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[test_package]    Script Date: 12/7/2026 8:12:48 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[test_package](
	[package_id] [int] IDENTITY(1,1) NOT NULL,
	[package_code] [varchar](8) NOT NULL,
	[package_name] [varchar](60) NOT NULL,
	[sample_type] [char](1) NOT NULL,
	[list_price] [decimal](9, 2) NOT NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_test_package] PRIMARY KEY CLUSTERED 
(
	[package_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_test_package_package_code] UNIQUE NONCLUSTERED 
(
	[package_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[tmp_county_2023]    Script Date: 12/7/2026 8:12:48 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[tmp_county_2023](
	[fips] [varchar](255) NULL,
	[county] [varchar](255) NULL,
	[st] [varchar](255) NULL
) ON [PRIMARY]
GO
SET ANSI_PADDING ON
GO
/****** Object:  Index [UX_employee_badge_no]    Script Date: 12/7/2026 8:12:48 AM ******/
CREATE UNIQUE NONCLUSTERED INDEX [UX_employee_badge_no] ON [dbo].[employee]
(
	[badge_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_field_grower]    Script Date: 12/7/2026 8:12:49 AM ******/
CREATE NONCLUSTERED INDEX [IX_field_grower] ON [dbo].[field]
(
	[grower_account_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_result_batch]    Script Date: 12/7/2026 8:12:49 AM ******/
CREATE NONCLUSTERED INDEX [IX_result_batch] ON [dbo].[result]
(
	[batch_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_sample_submission]    Script Date: 12/7/2026 8:12:49 AM ******/
CREATE NONCLUSTERED INDEX [IX_sample_submission] ON [dbo].[sample]
(
	[submission_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_sample_field]    Script Date: 12/7/2026 8:12:49 AM ******/
CREATE NONCLUSTERED INDEX [IX_sample_field] ON [dbo].[sample]
(
	[field_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_submission_submitter]    Script Date: 12/7/2026 8:12:50 AM ******/
CREATE NONCLUSTERED INDEX [IX_submission_submitter] ON [dbo].[submission]
(
	[submitter_account_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_submission_received]    Script Date: 12/7/2026 8:12:50 AM ******/
CREATE NONCLUSTERED INDEX [IX_submission_received] ON [dbo].[submission]
(
	[received_at] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_invoice_line_submission_no]    Script Date: 12/7/2026 8:12:50 AM ******/
CREATE NONCLUSTERED INDEX [IX_invoice_line_submission_no] ON [dbo].[invoice_line]
(
	[submission_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
ALTER TABLE [dbo].[account] ADD  CONSTRAINT [DF_account_discount_pct]  DEFAULT ((0)) FOR [discount_pct]
GO
ALTER TABLE [dbo].[account] ADD  CONSTRAINT [DF_account_credit_hold]  DEFAULT ((0)) FOR [credit_hold]
GO
ALTER TABLE [dbo].[account] ADD  CONSTRAINT [DF_account_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[account] ADD  CONSTRAINT [DF_account_created_at]  DEFAULT (sysdatetime()) FOR [created_at]
GO
ALTER TABLE [dbo].[account_contact] ADD  CONSTRAINT [DF_account_contact_is_report_recipient]  DEFAULT ((1)) FOR [is_report_recipient]
GO
ALTER TABLE [dbo].[account_contact] ADD  CONSTRAINT [DF_account_contact_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[analyte] ADD  CONSTRAINT [DF_analyte_display_order]  DEFAULT ((100)) FOR [display_order]
GO
ALTER TABLE [dbo].[batch] ADD  CONSTRAINT [DF_batch_status]  DEFAULT ('O') FOR [status]
GO
ALTER TABLE [dbo].[crop] ADD  CONSTRAINT [DF_crop_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[employee] ADD  CONSTRAINT [DF_employee_is_seasonal]  DEFAULT ((0)) FOR [is_seasonal]
GO
ALTER TABLE [dbo].[employee] ADD  CONSTRAINT [DF_employee_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[field] ADD  CONSTRAINT [DF_field_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[invoice] ADD  CONSTRAINT [DF_invoice_status]  DEFAULT ('O') FOR [status]
GO
ALTER TABLE [dbo].[package_method] ADD  CONSTRAINT [DF_package_method_run_seq]  DEFAULT ((1)) FOR [run_seq]
GO
ALTER TABLE [dbo].[portal_user] ADD  CONSTRAINT [DF_portal_user_status]  DEFAULT ('I') FOR [status]
GO
ALTER TABLE [dbo].[portal_user] ADD  CONSTRAINT [DF_portal_user_mfa_enabled]  DEFAULT ((0)) FOR [mfa_enabled]
GO
ALTER TABLE [dbo].[recommendation] ADD  CONSTRAINT [DF_recommendation_created_at]  DEFAULT (sysdatetime()) FOR [created_at]
GO
ALTER TABLE [dbo].[report] ADD  CONSTRAINT [DF_report_revision_no]  DEFAULT ((0)) FOR [revision_no]
GO
ALTER TABLE [dbo].[report] ADD  CONSTRAINT [DF_report_reason_code]  DEFAULT ('OR') FOR [reason_code]
GO
ALTER TABLE [dbo].[result] ADD  CONSTRAINT [DF_result_run_no]  DEFAULT ((1)) FOR [run_no]
GO
ALTER TABLE [dbo].[result] ADD  CONSTRAINT [DF_result_status]  DEFAULT ('P') FOR [status]
GO
ALTER TABLE [dbo].[sample] ADD  CONSTRAINT [DF_sample_status]  DEFAULT ('L') FOR [status]
GO
ALTER TABLE [dbo].[sample_package] ADD  CONSTRAINT [DF_sample_package_ordered_at]  DEFAULT (sysdatetime()) FOR [ordered_at]
GO
ALTER TABLE [dbo].[sample_package] ADD  CONSTRAINT [DF_sample_package_is_add_on]  DEFAULT ((0)) FOR [is_add_on]
GO
ALTER TABLE [dbo].[soil_sample] ADD  CONSTRAINT [DF_soil_sample_depth_top_in]  DEFAULT ((0)) FOR [depth_top_in]
GO
ALTER TABLE [dbo].[submission] ADD  CONSTRAINT [DF_submission_received_at]  DEFAULT (sysdatetime()) FOR [received_at]
GO
ALTER TABLE [dbo].[submission] ADD  CONSTRAINT [DF_submission_is_rush]  DEFAULT ((0)) FOR [is_rush]
GO
ALTER TABLE [dbo].[submission] ADD  CONSTRAINT [DF_submission_status]  DEFAULT ('O') FOR [status]
GO
ALTER TABLE [dbo].[test_package] ADD  CONSTRAINT [DF_test_package_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[account]  WITH CHECK ADD  CONSTRAINT [FK_account_account_parent] FOREIGN KEY([parent_account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[account] CHECK CONSTRAINT [FK_account_account_parent]
GO
ALTER TABLE [dbo].[account_contact]  WITH CHECK ADD  CONSTRAINT [FK_account_contact_account] FOREIGN KEY([account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[account_contact] CHECK CONSTRAINT [FK_account_contact_account]
GO
ALTER TABLE [dbo].[batch]  WITH CHECK ADD  CONSTRAINT [FK_batch_employee] FOREIGN KEY([analyst_employee_id])
REFERENCES [dbo].[employee] ([employee_id])
GO
ALTER TABLE [dbo].[batch] CHECK CONSTRAINT [FK_batch_employee]
GO
ALTER TABLE [dbo].[batch]  WITH CHECK ADD  CONSTRAINT [FK_batch_instrument] FOREIGN KEY([instrument_id])
REFERENCES [dbo].[instrument] ([instrument_id])
GO
ALTER TABLE [dbo].[batch] CHECK CONSTRAINT [FK_batch_instrument]
GO
ALTER TABLE [dbo].[batch]  WITH CHECK ADD  CONSTRAINT [FK_batch_method] FOREIGN KEY([method_id])
REFERENCES [dbo].[method] ([method_id])
GO
ALTER TABLE [dbo].[batch] CHECK CONSTRAINT [FK_batch_method]
GO
ALTER TABLE [dbo].[field]  WITH CHECK ADD  CONSTRAINT [FK_field_county] FOREIGN KEY([county_fips])
REFERENCES [dbo].[county] ([county_fips])
GO
ALTER TABLE [dbo].[field] CHECK CONSTRAINT [FK_field_county]
GO
ALTER TABLE [dbo].[field]  WITH CHECK ADD  CONSTRAINT [FK_field_account] FOREIGN KEY([grower_account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[field] CHECK CONSTRAINT [FK_field_account]
GO
ALTER TABLE [dbo].[invoice]  WITH CHECK ADD  CONSTRAINT [FK_invoice_account] FOREIGN KEY([account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[invoice] CHECK CONSTRAINT [FK_invoice_account]
GO
ALTER TABLE [dbo].[invoice_line]  WITH CHECK ADD  CONSTRAINT [FK_invoice_line_invoice] FOREIGN KEY([invoice_id])
REFERENCES [dbo].[invoice] ([invoice_id])
GO
ALTER TABLE [dbo].[invoice_line] CHECK CONSTRAINT [FK_invoice_line_invoice]
GO
ALTER TABLE [dbo].[invoice_line]  WITH CHECK ADD  CONSTRAINT [FK_invoice_line_test_package] FOREIGN KEY([package_id])
REFERENCES [dbo].[test_package] ([package_id])
GO
ALTER TABLE [dbo].[invoice_line] CHECK CONSTRAINT [FK_invoice_line_test_package]
GO
ALTER TABLE [dbo].[manure_sample]  WITH CHECK ADD  CONSTRAINT [FK_manure_sample_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[manure_sample] CHECK CONSTRAINT [FK_manure_sample_sample]
GO
ALTER TABLE [dbo].[method]  WITH CHECK ADD  CONSTRAINT [FK_method_analyte] FOREIGN KEY([analyte_id])
REFERENCES [dbo].[analyte] ([analyte_id])
GO
ALTER TABLE [dbo].[method] CHECK CONSTRAINT [FK_method_analyte]
GO
ALTER TABLE [dbo].[package_method]  WITH CHECK ADD  CONSTRAINT [FK_package_method_method] FOREIGN KEY([method_id])
REFERENCES [dbo].[method] ([method_id])
GO
ALTER TABLE [dbo].[package_method] CHECK CONSTRAINT [FK_package_method_method]
GO
ALTER TABLE [dbo].[package_method]  WITH CHECK ADD  CONSTRAINT [FK_package_method_test_package] FOREIGN KEY([package_id])
REFERENCES [dbo].[test_package] ([package_id])
GO
ALTER TABLE [dbo].[package_method] CHECK CONSTRAINT [FK_package_method_test_package]
GO
ALTER TABLE [dbo].[plant_sample]  WITH CHECK ADD  CONSTRAINT [FK_plant_sample_crop] FOREIGN KEY([crop_id])
REFERENCES [dbo].[crop] ([crop_id])
GO
ALTER TABLE [dbo].[plant_sample] CHECK CONSTRAINT [FK_plant_sample_crop]
GO
ALTER TABLE [dbo].[plant_sample]  WITH CHECK ADD  CONSTRAINT [FK_plant_sample_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[plant_sample] CHECK CONSTRAINT [FK_plant_sample_sample]
GO
ALTER TABLE [dbo].[portal_user]  WITH CHECK ADD  CONSTRAINT [FK_portal_user_account_contact] FOREIGN KEY([contact_id])
REFERENCES [dbo].[account_contact] ([contact_id])
GO
ALTER TABLE [dbo].[portal_user] CHECK CONSTRAINT [FK_portal_user_account_contact]
GO
ALTER TABLE [dbo].[qc_result]  WITH CHECK ADD  CONSTRAINT [FK_qc_result_batch] FOREIGN KEY([batch_id])
REFERENCES [dbo].[batch] ([batch_id])
GO
ALTER TABLE [dbo].[qc_result] CHECK CONSTRAINT [FK_qc_result_batch]
GO
ALTER TABLE [dbo].[qc_result]  WITH CHECK ADD  CONSTRAINT [FK_qc_result_reference_material] FOREIGN KEY([ref_material_id])
REFERENCES [dbo].[reference_material] ([ref_material_id])
GO
ALTER TABLE [dbo].[qc_result] CHECK CONSTRAINT [FK_qc_result_reference_material]
GO
ALTER TABLE [dbo].[recommendation]  WITH CHECK ADD  CONSTRAINT [FK_recommendation_analyte] FOREIGN KEY([analyte_id])
REFERENCES [dbo].[analyte] ([analyte_id])
GO
ALTER TABLE [dbo].[recommendation] CHECK CONSTRAINT [FK_recommendation_analyte]
GO
ALTER TABLE [dbo].[recommendation]  WITH CHECK ADD  CONSTRAINT [FK_recommendation_sample_crop_plan] FOREIGN KEY([sample_id], [plan_seq])
REFERENCES [dbo].[sample_crop_plan] ([sample_id], [plan_seq])
GO
ALTER TABLE [dbo].[recommendation] CHECK CONSTRAINT [FK_recommendation_sample_crop_plan]
GO
ALTER TABLE [dbo].[report]  WITH CHECK ADD  CONSTRAINT [FK_report_employee] FOREIGN KEY([issued_by_employee_id])
REFERENCES [dbo].[employee] ([employee_id])
GO
ALTER TABLE [dbo].[report] CHECK CONSTRAINT [FK_report_employee]
GO
ALTER TABLE [dbo].[report]  WITH CHECK ADD  CONSTRAINT [FK_report_submission] FOREIGN KEY([submission_id])
REFERENCES [dbo].[submission] ([submission_id])
GO
ALTER TABLE [dbo].[report] CHECK CONSTRAINT [FK_report_submission]
GO
ALTER TABLE [dbo].[result]  WITH CHECK ADD  CONSTRAINT [FK_result_method] FOREIGN KEY([method_id])
REFERENCES [dbo].[method] ([method_id])
GO
ALTER TABLE [dbo].[result] CHECK CONSTRAINT [FK_result_method]
GO
ALTER TABLE [dbo].[result]  WITH CHECK ADD  CONSTRAINT [FK_result_employee] FOREIGN KEY([reviewed_by_employee_id])
REFERENCES [dbo].[employee] ([employee_id])
GO
ALTER TABLE [dbo].[result] CHECK CONSTRAINT [FK_result_employee]
GO
ALTER TABLE [dbo].[result]  WITH CHECK ADD  CONSTRAINT [FK_result_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[result] CHECK CONSTRAINT [FK_result_sample]
GO
ALTER TABLE [dbo].[sample]  WITH CHECK ADD  CONSTRAINT [FK_sample_field] FOREIGN KEY([field_id])
REFERENCES [dbo].[field] ([field_id])
GO
ALTER TABLE [dbo].[sample] CHECK CONSTRAINT [FK_sample_field]
GO
ALTER TABLE [dbo].[sample]  WITH CHECK ADD  CONSTRAINT [FK_sample_sample_parent] FOREIGN KEY([parent_sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[sample] CHECK CONSTRAINT [FK_sample_sample_parent]
GO
ALTER TABLE [dbo].[sample]  WITH CHECK ADD  CONSTRAINT [FK_sample_submission] FOREIGN KEY([submission_id])
REFERENCES [dbo].[submission] ([submission_id])
GO
ALTER TABLE [dbo].[sample] CHECK CONSTRAINT [FK_sample_submission]
GO
ALTER TABLE [dbo].[sample_crop_plan]  WITH CHECK ADD  CONSTRAINT [FK_sample_crop_plan_crop] FOREIGN KEY([crop_id])
REFERENCES [dbo].[crop] ([crop_id])
GO
ALTER TABLE [dbo].[sample_crop_plan] CHECK CONSTRAINT [FK_sample_crop_plan_crop]
GO
ALTER TABLE [dbo].[sample_crop_plan]  WITH CHECK ADD  CONSTRAINT [FK_sample_crop_plan_soil_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[soil_sample] ([sample_id])
GO
ALTER TABLE [dbo].[sample_crop_plan] CHECK CONSTRAINT [FK_sample_crop_plan_soil_sample]
GO
ALTER TABLE [dbo].[sample_package]  WITH CHECK ADD  CONSTRAINT [FK_sample_package_test_package] FOREIGN KEY([package_id])
REFERENCES [dbo].[test_package] ([package_id])
GO
ALTER TABLE [dbo].[sample_package] CHECK CONSTRAINT [FK_sample_package_test_package]
GO
ALTER TABLE [dbo].[sample_package]  WITH CHECK ADD  CONSTRAINT [FK_sample_package_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[sample_package] CHECK CONSTRAINT [FK_sample_package_sample]
GO
ALTER TABLE [dbo].[soil_sample]  WITH CHECK ADD  CONSTRAINT [FK_soil_sample_crop] FOREIGN KEY([previous_crop_id])
REFERENCES [dbo].[crop] ([crop_id])
GO
ALTER TABLE [dbo].[soil_sample] CHECK CONSTRAINT [FK_soil_sample_crop]
GO
ALTER TABLE [dbo].[soil_sample]  WITH CHECK ADD  CONSTRAINT [FK_soil_sample_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[soil_sample] CHECK CONSTRAINT [FK_soil_sample_sample]
GO
ALTER TABLE [dbo].[submission]  WITH CHECK ADD  CONSTRAINT [FK_submission_account_contact] FOREIGN KEY([contact_id])
REFERENCES [dbo].[account_contact] ([contact_id])
GO
ALTER TABLE [dbo].[submission] CHECK CONSTRAINT [FK_submission_account_contact]
GO
ALTER TABLE [dbo].[submission]  WITH CHECK ADD  CONSTRAINT [FK_submission_account_grower] FOREIGN KEY([grower_account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[submission] CHECK CONSTRAINT [FK_submission_account_grower]
GO
ALTER TABLE [dbo].[submission]  WITH CHECK ADD  CONSTRAINT [FK_submission_employee] FOREIGN KEY([received_by_employee_id])
REFERENCES [dbo].[employee] ([employee_id])
GO
ALTER TABLE [dbo].[submission] CHECK CONSTRAINT [FK_submission_employee]
GO
ALTER TABLE [dbo].[submission]  WITH CHECK ADD  CONSTRAINT [FK_submission_account_submitter] FOREIGN KEY([submitter_account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[submission] CHECK CONSTRAINT [FK_submission_account_submitter]
GO
ALTER TABLE [dbo].[sufficiency_range]  WITH CHECK ADD  CONSTRAINT [FK_sufficiency_range_analyte] FOREIGN KEY([analyte_id])
REFERENCES [dbo].[analyte] ([analyte_id])
GO
ALTER TABLE [dbo].[sufficiency_range] CHECK CONSTRAINT [FK_sufficiency_range_analyte]
GO
ALTER TABLE [dbo].[sufficiency_range]  WITH CHECK ADD  CONSTRAINT [FK_sufficiency_range_crop] FOREIGN KEY([crop_id])
REFERENCES [dbo].[crop] ([crop_id])
GO
ALTER TABLE [dbo].[sufficiency_range] CHECK CONSTRAINT [FK_sufficiency_range_crop]
GO
ALTER TABLE [dbo].[account]  WITH CHECK ADD  CONSTRAINT [CK_account_account_type] CHECK  (([account_type]='R' OR [account_type]='C' OR [account_type]='G' OR [account_type]='D'))
GO
ALTER TABLE [dbo].[account] CHECK CONSTRAINT [CK_account_account_type]
GO
ALTER TABLE [dbo].[batch]  WITH CHECK ADD  CONSTRAINT [CK_batch_status] CHECK  (([status]='V' OR [status]='C' OR [status]='O'))
GO
ALTER TABLE [dbo].[batch] CHECK CONSTRAINT [CK_batch_status]
GO
ALTER TABLE [dbo].[invoice]  WITH CHECK ADD  CONSTRAINT [CK_invoice_status] CHECK  (([status]='W' OR [status]='V' OR [status]='P' OR [status]='O'))
GO
ALTER TABLE [dbo].[invoice] CHECK CONSTRAINT [CK_invoice_status]
GO
ALTER TABLE [dbo].[manure_sample]  WITH CHECK ADD  CONSTRAINT [CK_manure_sample_source_code] CHECK  (([source_code]='OTH' OR [source_code]='PLT' OR [source_code]='SWN' OR [source_code]='BEF' OR [source_code]='DAI'))
GO
ALTER TABLE [dbo].[manure_sample] CHECK CONSTRAINT [CK_manure_sample_source_code]
GO
ALTER TABLE [dbo].[portal_user]  WITH CHECK ADD  CONSTRAINT [CK_portal_user_status] CHECK  (([status]='L' OR [status]='A' OR [status]='I'))
GO
ALTER TABLE [dbo].[portal_user] CHECK CONSTRAINT [CK_portal_user_status]
GO
ALTER TABLE [dbo].[qc_result]  WITH CHECK ADD  CONSTRAINT [CK_qc_result_qc_type] CHECK  (([qc_type]='R' OR [qc_type]='C' OR [qc_type]='S' OR [qc_type]='D' OR [qc_type]='B'))
GO
ALTER TABLE [dbo].[qc_result] CHECK CONSTRAINT [CK_qc_result_qc_type]
GO
ALTER TABLE [dbo].[recommendation]  WITH CHECK ADD  CONSTRAINT [CK_recommendation_basis_code] CHECK  (([basis_code]='R' OR [basis_code]='M' OR [basis_code]='S'))
GO
ALTER TABLE [dbo].[recommendation] CHECK CONSTRAINT [CK_recommendation_basis_code]
GO
ALTER TABLE [dbo].[report]  WITH CHECK ADD  CONSTRAINT [CK_report_reason_code] CHECK  (([reason_code]='AD' OR [reason_code]='LC' OR [reason_code]='CR' OR [reason_code]='OR'))
GO
ALTER TABLE [dbo].[report] CHECK CONSTRAINT [CK_report_reason_code]
GO
ALTER TABLE [dbo].[result]  WITH CHECK ADD  CONSTRAINT [CK_result_status] CHECK  (([status]='J' OR [status]='F' OR [status]='P'))
GO
ALTER TABLE [dbo].[result] CHECK CONSTRAINT [CK_result_status]
GO
ALTER TABLE [dbo].[sample]  WITH CHECK ADD  CONSTRAINT [CK_sample_not_own_parent] CHECK  (([parent_sample_id]<>[sample_id]))
GO
ALTER TABLE [dbo].[sample] CHECK CONSTRAINT [CK_sample_not_own_parent]
GO
ALTER TABLE [dbo].[sample]  WITH CHECK ADD  CONSTRAINT [CK_sample_sample_type] CHECK  (([sample_type]='W' OR [sample_type]='M' OR [sample_type]='P' OR [sample_type]='S'))
GO
ALTER TABLE [dbo].[sample] CHECK CONSTRAINT [CK_sample_sample_type]
GO
ALTER TABLE [dbo].[sample_crop_plan]  WITH CHECK ADD  CONSTRAINT [CK_sample_crop_plan_plan_seq_range] CHECK  (([plan_seq]>=(1) AND [plan_seq]<=(3)))
GO
ALTER TABLE [dbo].[sample_crop_plan] CHECK CONSTRAINT [CK_sample_crop_plan_plan_seq_range]
GO
ALTER TABLE [dbo].[soil_sample]  WITH CHECK ADD  CONSTRAINT [CK_soil_sample_depth] CHECK  (([depth_bottom_in]>[depth_top_in]))
GO
ALTER TABLE [dbo].[soil_sample] CHECK CONSTRAINT [CK_soil_sample_depth]
GO
ALTER TABLE [dbo].[submission]  WITH CHECK ADD  CONSTRAINT [CK_submission_status] CHECK  (([status]='C' OR [status]='R' OR [status]='T' OR [status]='O'))
GO
ALTER TABLE [dbo].[submission] CHECK CONSTRAINT [CK_submission_status]
GO
ALTER TABLE [dbo].[sufficiency_range]  WITH CHECK ADD  CONSTRAINT [CK_sufficiency_range_rating_code] CHECK  (([rating_code]='VH' OR [rating_code]='H' OR [rating_code]='M' OR [rating_code]='L' OR [rating_code]='VL'))
GO
ALTER TABLE [dbo].[sufficiency_range] CHECK CONSTRAINT [CK_sufficiency_range_rating_code]
GO
ALTER TABLE [dbo].[test_package]  WITH CHECK ADD  CONSTRAINT [CK_test_package_sample_type] CHECK  (([sample_type]='W' OR [sample_type]='M' OR [sample_type]='P' OR [sample_type]='S'))
GO
ALTER TABLE [dbo].[test_package] CHECK CONSTRAINT [CK_test_package_sample_type]
GO
