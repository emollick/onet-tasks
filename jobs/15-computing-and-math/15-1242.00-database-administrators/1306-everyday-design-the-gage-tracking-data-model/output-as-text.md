# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## REQ-48213\_Gage\_DataDictionary\_v1.0.xlsx

[Open the file](output/REQ-48213_Gage_DataDictionary_v1.0.xlsx) · Excel workbook, 33 KB

**Sheet: Cover**

| DBA-F-11  Data Dictionary |   |
|---|---|
| Pequonnock Precision Components, Inc., Database Services. Form rev 3, 02/16/2026. Filled in per DBA-STD-04 section 7. |   |
| Ticket | REQ-48213 |
| Subject area | Gage |
| Database / schema | PlantOps (PPC-SQLPRD02, SQL Server 2019) / gage |
| Version | 1.0 |
| Prepared by |   |
| Date prepared | 12/11/2026 |
| Source files used | Gage\_Walkthrough\_Notes\_2026-12-09.docx; Gage\_Tracking\_Master\_extract.xlsx (called Gage\_Tracking\_Master in this dictionary); MF-114\_completed\_examples.pdf (Rev J, called MF-114 form); PlantOps\_dbo\_shared\_tables.sql; DBA-STD-04 Rev 5 |
| Reviewed by |   |
| Date reviewed |   |

**Sheet: Tables**

| Schema | Table | Description | Grain (one row is...) | Primary key | Natural key | Est. rows at load | Est. rows per year | Retention |
|---|---|---|---|---|---|---|---|---|
| gage | Manufacturer | Pick list of gage makers, so each maker is spelled one way. Maintained by the metrology supervisor. | One gage maker | ManufacturerID | ManufacturerCode | 11 | 1 | Kept while in use; never deleted |
| gage | UnitOfMeasure | Units used for gage ranges, resolutions, label tolerances and calibration readings. | One unit | UnitOfMeasureID | UnitOfMeasureCode | 5 | under 1 | Kept while in use; never deleted |
| gage | GageStatus | The status list for gages, with whether the crib may hand a gage out in that status. | One status | GageStatusID | GageStatusCode | 7 | under 1 | Kept while in use; never deleted |
| gage | CalibrationProcedure | Pick list of in-house calibration procedures (CP-xx). The procedure documents themselves stay in the document system. | One procedure | CalibrationProcedureID | ProcedureNo | 8 | under 1 | Kept while in use; never deleted |
| gage | OutsideLaboratory | Extra facts kept only for suppliers that calibrate our gages: ISO 17025 certificate and expiry. Name and address stay in dbo.Supplier. | One outside calibration lab | OutsideLaboratoryID | SupplierID (dbo.Supplier.VendorNo); also LaboratoryCode | 4 | under 1 | Kept while in use; never deleted |
| gage | GageType | Kinds of gage, each with its default interval, usual procedure and usual lab. Maintained by the metrology supervisor. | One gage type | GageTypeID | GageTypeCode | 15 | 1 to 2 | Kept while in use; never deleted |
| gage | Gage | Every item with an etched gage ID at Bridgeport and Stratford, including the STD- reference standards. A GO/NOGO pair, pin set or block set is one gage. | One gage ID | GageID | GageNo | 3812 | about 250 | Life of the gage + 10 years |
| gage | GageInterval | Interval history for each gage: what it was on, from when to when, who approved the change and why. | One gage for one period on one interval | GageIntervalID | GageID + EffectiveFromDate | 4090 | about 360 | Life of the gage + 10 years |
| gage | Calibration | The calibration log. Each calibration of a gage or standard, done either by one of our techs or by one outside lab. | One calibration of one gage | CalibrationID | CalRecordNo | 41600 | 6400 | Life of the gage + 10 years |
| gage | CalibrationStandard | Which standards were used on each in-house calibration. Any number per calibration. This is what answers "what was calibrated with this standard". | One standard used on one calibration | CalibrationID + StandardGageID | CalibrationID + StandardGageID | about 50,000 | about 7,700 | Life of the gage + 10 years |
| gage | CalibrationTestPoint | The readings on form MF-114: each test point with its nominal, tolerance, as-found and as-left reading. | One test point on one in-house calibration | CalibrationTestPointID | CalibrationID + TestPointNo | 0 | about 31,200 | Life of the gage + 10 years |
| gage | OutOfToleranceNotice | Out of tolerance (OOT) notice raised when a gage is found OUT at calibration, owned by one quality engineer until every job is decided. | One OOT notice, for one calibration | OutOfToleranceNoticeID | NoticeNo; also CalibrationID | about 205 | about 70 | Life of the gage + 10 years |
| gage | OutOfToleranceJob | Jobs touched by an OOT notice and what the quality engineer decided for each. | One job on one OOT notice | OutOfToleranceJobID | OutOfToleranceNoticeID + WorkOrderID | about 600 | about 245 | Life of the gage + 10 years |
| gage | CribCheckout | Tool crib log: each time a gage is scanned out, to whom, for which job, and its return. | One checkout of one gage, with its return | CribCheckoutID | GageID + CheckoutDateTime | about 92,000 | about 48,000 | 7 years after return |

**Sheet: Columns**

| Table | # | Column | Data type | Null? | Key (PK/FK/UQ) | References | Default / check | Description | Why nullable | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| Manufacturer | 1 | ManufacturerID | int IDENTITY(1,1) | NOT NULL | PK |   |   | System key for the maker. Not shown to users. |   | New (system generated) |
| Manufacturer | 2 | ManufacturerCode | varchar(10) | NOT NULL | UQ |   |   | Short code for the maker. |   | New. Codes assigned here, see Code Values |
| Manufacturer | 3 | Description | nvarchar(60) | NOT NULL | UQ |   |   | Maker name as shown in the pick list. |   | Gage\_Tracking\_Master, GAGES tab: Mfr; Gage\_Tracking\_Master, STANDARDS tab: Mfr. One row per maker after merging spellings, see Code Values |
| Manufacturer | 4 | IsActive | bit | NOT NULL |   |   | Default 1 (DF\_Manufacturer\_IsActive) | 1 = can be picked on new records. 0 = the maker is kept for history but no longer offered. |   | New. Load 1 for every row |
| UnitOfMeasure | 1 | UnitOfMeasureID | int IDENTITY(1,1) | NOT NULL | PK |   |   | System key for the unit. Not shown to users. |   | New (system generated) |
| UnitOfMeasure | 2 | UnitOfMeasureCode | varchar(10) | NOT NULL | UQ |   |   | Unit as printed, for example in, mm, psi. |   | Gage\_Tracking\_Master, GAGES tab: UOM; Gage\_Tracking\_Master, STANDARDS tab: UOM |
| UnitOfMeasure | 3 | Description | nvarchar(60) | NOT NULL |   |   |   | Unit spelled out. |   | New, see Code Values |
| UnitOfMeasure | 4 | IsActive | bit | NOT NULL |   |   | Default 1 (DF\_UnitOfMeasure\_IsActive) | 1 = can be picked on new records. 0 = the unit is kept for history but no longer offered. |   | New. Load 1 for every row |
| GageStatus | 1 | GageStatusID | int IDENTITY(1,1) | NOT NULL | PK |   |   | System key for the status. Not shown to users. |   | New (system generated) |
| GageStatus | 2 | GageStatusCode | varchar(5) | NOT NULL | UQ |   |   | Status code, for example ACT, LTD, HOLD. |   | Gage\_Tracking\_Master, LISTS tab: STATUS block, Status |
| GageStatus | 3 | Description | nvarchar(60) | NOT NULL |   |   |   | What the status means. |   | Gage\_Tracking\_Master, LISTS tab: STATUS block, Meaning |
| GageStatus | 4 | IsIssuable | bit | NOT NULL |   |   | Default 0 (DF\_GageStatus\_IsIssuable) | 1 = the crib may issue a gage in this status. 0 = it may not. |   | Gage\_Tracking\_Master, LISTS tab: STATUS block, OK to issue? (Y = 1, N = 0) |
| GageStatus | 5 | IsActive | bit | NOT NULL |   |   | Default 1 (DF\_GageStatus\_IsActive) | 1 = can be picked on new records. 0 = the status is kept for history but no longer offered. |   | New. Load 1 for every row |
| CalibrationProcedure | 1 | CalibrationProcedureID | int IDENTITY(1,1) | NOT NULL | PK |   |   | System key for the procedure. Not shown to users. |   | New (system generated) |
| CalibrationProcedure | 2 | ProcedureNo | varchar(10) | NOT NULL | UQ |   |   | Procedure number, for example CP-02. |   | Gage\_Tracking\_Master, LISTS tab: TYPES block, Procedure; after go-live MF-114 form: PROCEDURE |
| CalibrationProcedure | 3 | Description | nvarchar(100) | NOT NULL |   |   |   | What the procedure covers. |   | Gage\_Tracking\_Master, LISTS tab: TYPES block, Name of the type or types that use it. Titles to be confirmed, see Assumptions |
| CalibrationProcedure | 4 | IsActive | bit | NOT NULL |   |   | Default 1 (DF\_CalibrationProcedure\_IsActive) | 1 = can be picked on new records. 0 = the procedure is kept for history but no longer offered. |   | New. Load 1 for every row |
| OutsideLaboratory | 1 | OutsideLaboratoryID | int IDENTITY(1,1) | NOT NULL | PK |   |   | System key for the lab. Not shown to users. |   | New (system generated) |
| OutsideLaboratory | 2 | SupplierID | int | NOT NULL | FK, UQ | dbo.Supplier (SupplierID) |   | The supplier record for this lab. One lab row per supplier. |   | Gage\_Tracking\_Master, LISTS tab: OUTSIDE LABS block, Vendor No. Look up dbo.Supplier.VendorNo. V10482 appears twice (NMS, BGC): load one row |
| OutsideLaboratory | 3 | LaboratoryCode | varchar(5) | NOT NULL | UQ |   |   | Short code people use for the lab, for example NMS. |   | Gage\_Tracking\_Master, LISTS tab: OUTSIDE LABS block, Abbr. Load NMS, NVT, QGC, LSD. Not BGC |
| OutsideLaboratory | 4 | AccreditationCertificateNo | varchar(20) | NOT NULL |   |   |   | ISO 17025 certificate number, current one only. |   | Gage\_Tracking\_Master, LISTS tab: OUTSIDE LABS block, 17025 Cert No |
| OutsideLaboratory | 5 | AccreditationExpirationDate | date | NOT NULL |   |   |   | Date the ISO 17025 certificate expires. |   | Gage\_Tracking\_Master, LISTS tab: OUTSIDE LABS block, Cert Expires |
| OutsideLaboratory | 6 | ServiceDescription | nvarchar(100) | NULL |   |   |   | What we send this lab, in a few words. | Information only. A new lab can be set up before this is written. | Gage\_Tracking\_Master, LISTS tab: OUTSIDE LABS block, Does |
| OutsideLaboratory | 7 | IsActive | bit | NOT NULL |   |   | Default 1 (DF\_OutsideLaboratory\_IsActive) | 1 = can be picked on new records. 0 = the lab is kept for history but no longer offered. |   | New. Load 1 for every row |
| GageType | 1 | GageTypeID | int IDENTITY(1,1) | NOT NULL | PK |   |   | System key for the type. Not shown to users. |   | New (system generated) |
| GageType | 2 | GageTypeCode | varchar(5) | NOT NULL | UQ |   |   | Type code. Also the prefix of new gage numbers, for example MIC. |   | Gage\_Tracking\_Master, LISTS tab: TYPES block, Type |
| GageType | 3 | Description | nvarchar(60) | NOT NULL |   |   |   | Type name. |   | Gage\_Tracking\_Master, LISTS tab: TYPES block, Name |
| GageType | 4 | DefaultIntervalBasisCode | varchar(3) | NOT NULL |   |   | Basis MON requires a number of months above 0; CBU and REF must have none (CK\_GageType\_DefaultInterval). One of MON, CBU, REF (CK\_GageType\_DefaultIntervalBasisCode) | Kind of interval a new gage of this type starts on: MON = number of months, CBU = calibrate before use, REF = reference only. |   | Gage\_Tracking\_Master, LISTS tab: TYPES block, Default Intvl (mo). Number = MON, otherwise CBU or REF |
| GageType | 5 | DefaultIntervalMonths | int | NULL |   |   | Basis MON requires a number of months above 0; CBU and REF must have none (CK\_GageType\_DefaultInterval) | Months a new gage of this type starts on. | No number when the basis is CBU or REF (SCL is REF today). | Gage\_Tracking\_Master, LISTS tab: TYPES block, Default Intvl (mo), when a number |
| GageType | 6 | CalibrationProcedureID | int | NULL | FK | gage.CalibrationProcedure (CalibrationProcedureID) |   | Procedure normally used for this type. | Types sent to outside labs, and SCL, have no in-house procedure (6 of 15 types). | Gage\_Tracking\_Master, LISTS tab: TYPES block, Procedure. Look up CalibrationProcedure.ProcedureNo |
| GageType | 7 | UsualOutsideLaboratoryID | int | NULL | FK | gage.OutsideLaboratory (OutsideLaboratoryID) |   | Outside lab offered by default for a new gage of this type. | Blank = calibrated in house, or never calibrated (REF). | Gage\_Tracking\_Master, LISTS tab: TYPES block, Usual Cal Src. In-house = NULL. Lab = look up OutsideLaboratory.LaboratoryCode. The script leaves this NULL, set it after the labs are loaded (TRG, TRQ, PRG, SRF, STD) |
| GageType | 8 | IsActive | bit | NOT NULL |   |   | Default 1 (DF\_GageType\_IsActive) | 1 = can be picked on new records. 0 = the type is kept for history but no longer offered. |   | New. Load 1 for every row |
| Gage | 1 | GageID | int IDENTITY(1,1) | NOT NULL | PK |   |   | System key for the gage. Not shown to users. |   | New (system generated) |
| Gage | 2 | GageNo | varchar(10) | NOT NULL | UQ |   |   | The ID etched on the gage, what everyone calls the Gage ID. Never changes and is never reused. |   | Gage\_Tracking\_Master, GAGES tab: Gage ID; Gage\_Tracking\_Master, STANDARDS tab: Std ID |
| Gage | 3 | GageTypeID | int | NOT NULL | FK | gage.GageType (GageTypeID) |   | Type of gage. Do not take it from the GageNo prefix, because T- tags do not show it. |   | Gage\_Tracking\_Master, GAGES tab: Type. STANDARDS rows have no Type column: load STD. Look up GageType.GageTypeCode |
| Gage | 4 | Description | nvarchar(60) | NOT NULL |   |   |   | What the gage is, for example "OD mic, digital". |   | Gage\_Tracking\_Master, GAGES tab: Description; Gage\_Tracking\_Master, STANDARDS tab: Description |
| Gage | 5 | ManufacturerID | int | NOT NULL | FK | gage.Manufacturer (ManufacturerID) |   | Maker of the gage. |   | Gage\_Tracking\_Master, GAGES tab: Mfr; Gage\_Tracking\_Master, STANDARDS tab: Mfr. Look up Manufacturer through the spelling map on Code Values |
| Gage | 6 | ModelNo | varchar(30) | NULL |   |   |   | Maker's model number. | Some items have no model (STD-0012). | Gage\_Tracking\_Master, GAGES tab: Model; Gage\_Tracking\_Master, STANDARDS tab: Model. "none" = NULL |
| Gage | 7 | SerialNo | varchar(30) | NULL |   |   |   | Maker's serial number. Not unique. | Some gages have no serial number. | Gage\_Tracking\_Master, GAGES tab: Serial; Gage\_Tracking\_Master, STANDARDS tab: Serial. "none" or blank = NULL |
| Gage | 8 | RangeMin | decimal(12,6) | NULL |   |   | Both ends or neither, low not above high (CK\_Gage\_Range). A range or a size is required (CK\_Gage\_RangeOrSize) | Low end of the measuring range, searchable. In UnitOfMeasureID units. | Thread gages, plain plugs, surface plates and a few standards go by size instead. | Gage\_Tracking\_Master, GAGES tab: Range / Size, number before the dash; Gage\_Tracking\_Master, STANDARDS tab: Range, same. Not for TPG, TRG, PLG, SRF, nor STANDARDS entries "6-80 TPI", "2 dia", "12" |
| Gage | 9 | RangeMax | decimal(12,6) | NULL |   |   | Both ends or neither, low not above high (CK\_Gage\_Range) | High end of the measuring range, searchable. In UnitOfMeasureID units. | Same as RangeMin. The two are filled together. | Gage\_Tracking\_Master, GAGES tab: Range / Size, number after the dash; Gage\_Tracking\_Master, STANDARDS tab: Range, same. Same exceptions as RangeMin |
| Gage | 10 | SizeText | nvarchar(30) | NULL |   |   | A range or a size is required (CK\_Gage\_RangeOrSize) | Size for gages that go by size: thread (1/4-28 UNF-3B), plug diameters (.2500/.2510), plate footprint (24x36). | Gages with a numeric range have no size text. | Gage\_Tracking\_Master, GAGES tab: Range / Size, as written, for TPG, TRG, PLG, SRF; Gage\_Tracking\_Master, STANDARDS tab: Range for "6-80 TPI", "2 dia", "12" |
| Gage | 11 | Resolution | decimal(12,6) | NULL |   |   | Above 0 (CK\_Gage\_Resolution) | Smallest division the gage reads, in UnitOfMeasureID units. | Plugs, rings, pins, plates and torque wrenches have none on the sheet. | Gage\_Tracking\_Master, GAGES tab: Res. 1/64 = 0.015625. STANDARDS has no such column: NULL |
| Gage | 12 | LabelToleranceText | nvarchar(30) | NULL |   |   |   | Tolerance or accuracy class as printed on the label. Not used for pass or fail; that is per test point. | Reference-only rules have no tolerance. | Gage\_Tracking\_Master, GAGES tab: Tol; Gage\_Tracking\_Master, STANDARDS tab: Class / Accy |
| Gage | 13 | UnitOfMeasureID | int | NOT NULL | FK | gage.UnitOfMeasure (UnitOfMeasureID) |   | Unit for the range, resolution and label tolerance. |   | Gage\_Tracking\_Master, GAGES tab: UOM; Gage\_Tracking\_Master, STANDARDS tab: UOM. Look up UnitOfMeasure.UnitOfMeasureCode |
| Gage | 14 | OwningDepartmentID | int | NOT NULL | FK | dbo.Department (DepartmentID) |   | Department that owns the gage today. |   | Gage\_Tracking\_Master, GAGES tab: Owner Dept; Gage\_Tracking\_Master, STANDARDS tab: Dept. Look up dbo.Department.DepartmentNo |
| Gage | 15 | HomeLocationID | int | NOT NULL | FK | dbo.Location (LocationID) |   | Where the gage lives when nobody has it. The site comes from the location. |   | Gage\_Tracking\_Master, GAGES tab: Home Loc; Gage\_Tracking\_Master, STANDARDS tab: Home Loc. Look up dbo.Location.LocationCode |
| Gage | 16 | UsualOutsideLaboratoryID | int | NULL | FK | gage.OutsideLaboratory (OutsideLaboratoryID) |   | Outside lab this gage normally goes to. Starts from the type's usual lab and can differ for one gage. | Blank = calibrated in house, or never calibrated (REF). | Gage\_Tracking\_Master, GAGES tab: Cal Src; Gage\_Tracking\_Master, STANDARDS tab: Lab. In-house or blank = NULL. Lab = look up OutsideLaboratory.LaboratoryCode |
| Gage | 17 | GageStatusCode | varchar(5) | NOT NULL | FK | gage.GageStatus (GageStatusCode) | Required when status is LTD (CK\_Gage\_Restriction) | Current status. |   | Gage\_Tracking\_Master, GAGES tab: Status; Gage\_Tracking\_Master, STANDARDS tab: Status |
| Gage | 18 | StatusDate | date | NOT NULL |   |   |   | Date the status last changed. |   | Gage\_Tracking\_Master, GAGES tab: Status Dt. STANDARDS has no status date: load Acq Dt, as GAGES does for gages whose status never changed |
| Gage | 19 | RestrictionText | nvarchar(100) | NULL |   |   | Required when status is LTD (CK\_Gage\_Restriction) | Limited-use restriction that prints on the sticker. | Only limited-use gages have one. Required when status is LTD. | Gage\_Tracking\_Master, GAGES tab: Notes, text after "LTD:" |
| Gage | 20 | AcquisitionDate | date | NULL |   |   |   | Date we got the gage. | No date exists for the old T- tags. | Gage\_Tracking\_Master, GAGES tab: Acq Dt; Gage\_Tracking\_Master, STANDARDS tab: Acq Dt |
| Gage | 21 | Remarks | nvarchar(255) | NULL |   |   |   | Free notes about the gage. | Most gages have none. | Gage\_Tracking\_Master, GAGES tab: Notes, except entries that start "LTD:". STANDARDS has no notes: NULL |
| GageInterval | 1 | GageIntervalID | int IDENTITY(1,1) | NOT NULL | PK |   |   | System key for the interval period. Not shown to users. |   | New (system generated) |
| GageInterval | 2 | GageID | int | NOT NULL | FK, UQ | gage.Gage (GageID) | Unique with EffectiveFromDate (UQ\_GageInterval\_GageID\_EffectiveFromDate). One current row per gage (UX\_GageInterval\_OneCurrent) | The gage. |   | Gage\_Tracking\_Master, GAGES tab: Gage ID; Gage\_Tracking\_Master, STANDARDS tab: Std ID. Two rows per gage when Prev Intvl is filled, otherwise one. Look up Gage.GageNo |
| GageInterval | 3 | IntervalBasisCode | varchar(3) | NOT NULL |   |   | One of MON, CBU, REF (CK\_GageInterval\_IntervalBasisCode). Basis MON requires a number of months above 0; CBU and REF must have none (CK\_GageInterval\_Interval) | Kind of interval: MON = number of months, CBU = calibrate before use, REF = reference only. |   | Gage\_Tracking\_Master, GAGES tab: Intvl (mo) for the current row, Prev Intvl for the earlier row; Gage\_Tracking\_Master, STANDARDS tab: Intvl (mo). Number = MON, otherwise CBU or REF |
| GageInterval | 4 | IntervalMonths | int | NULL |   |   | Basis MON requires a number of months above 0; CBU and REF must have none (CK\_GageInterval\_Interval) | Months between calibrations. | No number when the basis is CBU or REF. | Same columns as IntervalBasisCode, when a number |
| GageInterval | 5 | EffectiveFromDate | date | NOT NULL | UQ |   | Unique with GageID (UQ\_GageInterval\_GageID\_EffectiveFromDate) | First day this interval applied. |   | Gage\_Tracking\_Master, GAGES tab: Intvl Chg for a changed interval. First row: Acq Dt (GAGES or STANDARDS), or 1/1/2019 for T- tags |
| GageInterval | 6 | EffectiveToDate | date | NULL |   |   | One current row per gage (UX\_GageInterval\_OneCurrent). Not before EffectiveFromDate (CK\_GageInterval\_EffectiveDates) | Last day this interval applied (inclusive). | Blank on the current row. | Earlier row: GAGES tab, Intvl Chg minus 1 day. Current row: NULL |

… (58 more rows in the original file)

**Sheet: Code Values**

| Table or CHECK | Code | Meaning | Notes |
|---|---|---|---|
| Manufacturer | MITUTOYO | Mitutoyo | Sheet spellings: Mitutoyo, MITUTOYO, Mitu |
| Manufacturer | STARRETT | Starrett | Sheet spellings: Starrett, STARRETT |
| Manufacturer | VERMONT | Vermont Gage |   |
| Manufacturer | MEYER | Meyer Gage |   |
| Manufacturer | CDI | CDI |   |
| Manufacturer | ASHCROFT | Ashcroft |   |
| Manufacturer | INTERAPID | Interapid |   |
| Manufacturer | FOWLER | Fowler |   |
| Manufacturer | BROWNSHARP | Brown &amp; Sharpe | Sheet spellings: Brown &amp; Sharpe, B&amp;S |
| Manufacturer | SNAPON | Snap-on |   |
| Manufacturer | PRATTWHIT | Pratt &amp; Whitney | STANDARDS tab only |
| UnitOfMeasure | in | Inch |   |
| UnitOfMeasure | mm | Millimeter |   |
| UnitOfMeasure | psi | Pounds per square inch |   |
| UnitOfMeasure | in-lb | Inch-pound | Torque |
| UnitOfMeasure | ft-lb | Foot-pound | Torque |
| GageStatus | ACT | Active, OK to use | OK to issue. |
| GageStatus | LTD | Limited use, restriction on sticker | OK to issue. RestrictionText required. |
| GageStatus | LAB | In the lab for cal | Not OK to issue. |
| GageStatus | OUT | Out at outside lab | Not OK to issue. Not the same as a calibration result of OUT. |
| GageStatus | HOLD | Do not use, waiting on lab or QE | Not OK to issue. |
| GageStatus | LOST | Not found | Not OK to issue. No due date. |
| GageStatus | RET | Retired / scrapped | Not OK to issue. No due date. |
| CalibrationProcedure | CP-02 | Micrometer, outside | Description is the type name, pending the real title |
| CalibrationProcedure | CP-03 | Caliper, dial/digital | Description is the type name, pending the real title |
| CalibrationProcedure | CP-04 | Indicator, dial/test | Description is the type name, pending the real title |
| CalibrationProcedure | CP-05 | Height gage | Description is the type name, pending the real title |
| CalibrationProcedure | CP-06 | Bore gage | Description is the type name, pending the real title |
| CalibrationProcedure | CP-07 | Micrometer, depth | Description is the type name, pending the real title |
| CalibrationProcedure | CP-08 | Plug gage, plain GO/NOGO; Pin gage set | Description is the type name, pending the real title |
| CalibrationProcedure | CP-09 | Plug gage, thread GO/NOGO | Description is the type name, pending the real title |
| GageType | MIC | Micrometer, outside | 12 months, CP-02, in house |
| GageType | CAL | Caliper, dial/digital | 6 months, CP-03, in house |
| GageType | IND | Indicator, dial/test | 12 months, CP-04, in house |
| GageType | HTG | Height gage | 12 months, CP-05, in house |
| GageType | BOR | Bore gage | 6 months, CP-06, in house |
| GageType | DEP | Micrometer, depth | 12 months, CP-07, in house |
| GageType | PLG | Plug gage, plain GO/NOGO | 12 months, CP-08, in house |
| GageType | TPG | Plug gage, thread GO/NOGO | 12 months, CP-09, in house |
| GageType | TRG | Ring gage, thread GO/NOGO | 12 months, no procedure, usual lab NMS |
| GageType | TRQ | Torque wrench | 6 months, no procedure, usual lab NVT |
| GageType | PRG | Pressure gauge | 12 months, no procedure, usual lab QGC |
| GageType | PIN | Pin gage set | 12 months, CP-08, in house |
| GageType | SRF | Surface plate | 36 months, no procedure, usual lab QGC |
| GageType | SCL | Scale / rule | REF, no months, no procedure |
| GageType | STD | Reference standard | 12 months, no procedure, usual lab LSD |
| OutsideLaboratory | NMS | Nutmeg Metrology Services | Vendor V10482. Also covers BGC. Not in the script, loaded with the data |
| OutsideLaboratory | NVT | Naugatuck Valley Torque | Vendor V11907. Not in the script, loaded with the data |
| OutsideLaboratory | QGC | Quinnipiac Gauge &amp; Controls | Vendor V10733. Not in the script, loaded with the data |
| OutsideLaboratory | LSD | Long Sound Dimensional Laboratory | Vendor V12251. Not in the script, loaded with the data |
| CK\_GageInterval\_IntervalBasisCode and CK\_GageType\_DefaultIntervalBasisCode | MON | On a recall interval, number of months | New code. The sheet just shows the number |
| CK\_GageInterval\_IntervalBasisCode and CK\_GageType\_DefaultIntervalBasisCode | CBU | Calibrate before use, no recall date |   |
| CK\_GageInterval\_IntervalBasisCode and CK\_GageType\_DefaultIntervalBasisCode | REF | Reference only, no cal required |   |
| CK\_Calibration\_AsFoundResult and CK\_Calibration\_AsLeftResult | IN | In tolerance | Whole gage |
| CK\_Calibration\_AsFoundResult and CK\_Calibration\_AsLeftResult | OUT | Out of tolerance | Whole gage. As found OUT needs an OOT notice. As left OUT means it comes out of service |
| CK\_OutOfToleranceJob\_DispositionCode | NI | No impact |   |
| CK\_OutOfToleranceJob\_DispositionCode | RI | Reinspected, accepted |   |
| CK\_OutOfToleranceJob\_DispositionCode | RJ | Reinspected, rejected (NCR written) |   |
| CK\_OutOfToleranceJob\_DispositionCode | CN | Customer notified |   |

… (3 more rows in the original file)

**Sheet: Derived**

| Element | Rule | Columns used | Used by |
|---|---|---|---|
| Current interval | The GageInterval row for the gage with EffectiveToDate NULL. | GageInterval.GageID, IntervalBasisCode, IntervalMonths, EffectiveToDate | Everyone |
| Interval on a past date | The GageInterval row where EffectiveFromDate &lt;= the date and (EffectiveToDate is NULL or EffectiveToDate &gt;= the date). Shows who approved it and why. | GageInterval.EffectiveFromDate, EffectiveToDate, IntervalBasisCode, IntervalMonths, ApprovedByEmployeeID, ChangeReason | Richard, audits |
| Last cal date | Latest CalibrationDate for the gage. | Calibration.GageID, CalibrationDate | Bonnie, lab |
| Next due date | Last cal date + current IntervalMonths, then out to the last day of that month: EOMONTH(DATEADD(month, IntervalMonths, last cal date)). No due date when the basis is CBU or REF, when status is RET or LOST, or when there is no calibration yet. Matches Next Due on all 262 rows of the extract. | Calibration.CalibrationDate; GageInterval.IntervalBasisCode, IntervalMonths; Gage.GageStatusCode | Bonnie, weekly; sticker |
| Overdue, due in 30 / 60 days | Overdue: next due date before today. Due in 30 or 60: next due date from today through today + 30 or + 60 days. Group by owning department. List gages on basis MON with no calibration yet separately. | As Next due date, plus Gage.OwningDepartmentID | Bonnie, weekly |
| In cal on a given date | Take the latest calibration on or before the date and the interval in force on that date. In cal when AsLeftResult is IN and the date is on or before the due date from those two. Also gives CAL DUE for a standard on MF-114. | Calibration.CalibrationDate, AsLeftResult; GageInterval.EffectiveFromDate, EffectiveToDate, IntervalMonths | Cal screen, standards check |
| Last good cal | Latest earlier calibration of the same gage with AsLeftResult IN. Matches Last Good Cal on all 20 OOT LOG rows. | Calibration.GageID, CalibrationDate, AsLeftResult | Steven, Tammy |
| Jobs a gage was used on between two dates | Distinct WorkOrderID from CribCheckout where CheckoutDateTime is on or before the end date and the return is on or after the start date, or still open. For an OOT, start = last good cal, end = the calibration that found it out. | CribCheckout.GageID, CheckoutDateTime, ReturnDateTime, WorkOrderID | Steven |
| Gages calibrated with a standard between two dates | CalibrationStandard rows for the standard, joined to Calibration on the date range. For a bad standard, start = its last good cal. | CalibrationStandard.StandardGageID, CalibrationID; Calibration.CalibrationDate, GageID | Tammy, Richard |
| Who has it | Person on the open checkout (ReturnDateTime NULL). Nobody if there is none. | CribCheckout.GageID, ReturnDateTime, CheckedOutByEmployeeID, WorkOrderID | Logan, all day |
| Where it is now | Open checkout: with that person, on that job. Otherwise status LAB: metrology lab. OUT: outside lab (UsualOutsideLaboratoryID). LOST or RET: say so. Otherwise: home location. | CribCheckout.ReturnDateTime; Gage.GageStatusCode, HomeLocationID, UsualOutsideLaboratoryID | Logan, all day |
| Site of a gage | Site of its home location. | Gage.HomeLocationID; dbo.Location.SiteID | Reports |
| Test point P/F | As found: P when NominalValue - ToleranceMinus &lt;= AsFoundReading &lt;= NominalValue + TolerancePlus, otherwise F. As left: same test on AsLeftReading, or on AsFoundReading when AsLeftReading is NULL. | CalibrationTestPoint.NominalValue, ToleranceMinus, TolerancePlus, AsFoundReading, AsLeftReading | Cal techs, audits |
| OOT notice status | Open when ClosedDate is NULL, otherwise closed. Ready to close when no job on it has a NULL DispositionCode. | OutOfToleranceNotice.ClosedDate; OutOfToleranceJob.DispositionCode | Steven |
| Gage on an OOT notice | GageID of the calibration the notice belongs to. | OutOfToleranceNotice.CalibrationID; Calibration.GageID | Steven, audits |
| Spend by outside lab per quarter | Sum of CostAmount by OutsideLaboratoryID and calendar quarter of CalibrationDate. | Calibration.OutsideLaboratoryID, CalibrationDate, CostAmount | Bonnie |

**Sheet: Not Carried**

| File | Tab / form block | Source column | Reason / where the value comes from |
|---|---|---|---|
| Gage\_Tracking\_Master\_extract.xlsx | GAGES tab | Last Cal | Worked out: latest CalibrationDate. See Derived, Last cal date. |
| Gage\_Tracking\_Master\_extract.xlsx | GAGES tab | Next Due | Worked out from the last calibration and the current interval. See Derived, Next due date. |
| Gage\_Tracking\_Master\_extract.xlsx | STANDARDS tab | Cert No | Already on the last calibration of the standard: Calibration.LaboratoryCertificateNo. All 12 match CAL LOG. |
| Gage\_Tracking\_Master\_extract.xlsx | STANDARDS tab | Last Cal | Worked out. See Derived, Last cal date. |
| Gage\_Tracking\_Master\_extract.xlsx | STANDARDS tab | Next Due | Worked out. See Derived, Next due date. |
| Gage\_Tracking\_Master\_extract.xlsx | OOT LOG tab | Gage ID | Comes from the calibration: OutOfToleranceNotice.CalibrationID to Calibration.GageID. All 20 rows agree. |
| Gage\_Tracking\_Master\_extract.xlsx | OOT LOG tab | Last Good Cal | Worked out. See Derived, Last good cal. |
| Gage\_Tracking\_Master\_extract.xlsx | LISTS tab, OUTSIDE LABS | Name | Comes from dbo.Supplier.SupplierName through SupplierID. |
| Gage\_Tracking\_Master\_extract.xlsx | LISTS tab, OUTSIDE LABS | BGC row (all columns) | Old name of NMS, same vendor number V10482. Load its calibrations to the NMS row. |
| Gage\_Tracking\_Master\_extract.xlsx | LISTS tab, TECHS | Initials | Only needed at load, to turn CAL LOG Cal By into a badge number. |
| Gage\_Tracking\_Master\_extract.xlsx | LISTS tab, TECHS | Name | Comes from dbo.Employee. |
| Gage\_Tracking\_Master\_extract.xlsx | LISTS tab, TECHS | Badge | Only needed at load, to find dbo.Employee.EmployeeID. The badge itself stays in dbo.Employee. |
| Gage\_Tracking\_Master\_extract.xlsx | LISTS tab, INTVL COLUMN | Entry, Meaning | Became the CHECK list on IntervalBasisCode. Meanings are on Code Values, not in a table. |
| Gage\_Tracking\_Master\_extract.xlsx | LISTS tab, RETURN COND | Cond, Meaning | Became a CHECK list. Meanings are on Code Values, not in a table. |
| Gage\_Tracking\_Master\_extract.xlsx | LISTS tab, OOT DISP | Disp, Meaning | Became a CHECK list. Meanings are on Code Values, not in a table. |
| MF-114\_completed\_examples.pdf | Header | SERIAL NO. | Comes from Gage.SerialNo. |
| MF-114\_completed\_examples.pdf | Header | DESCRIPTION | Comes from Gage.Description, Manufacturer and ModelNo. |
| MF-114\_completed\_examples.pdf | Header | RANGE / SIZE | Comes from Gage.RangeMin and RangeMax, or SizeText. |
| MF-114\_completed\_examples.pdf | Header | OWNER DEPT | Comes from Gage.OwningDepartmentID. Only today's owner is kept. |
| MF-114\_completed\_examples.pdf | Header | Form revision (Rev J) | Printed on the blank form, says nothing about the calibration. |
| MF-114\_completed\_examples.pdf | STANDARDS USED | DESCRIPTION | Comes from Gage.Description of the standard. |
| MF-114\_completed\_examples.pdf | STANDARDS USED | CAL DUE | Worked out. See Derived, In cal on a given date. |
| MF-114\_completed\_examples.pdf | TEST POINTS | P/F | Worked out from the reading and tolerance. See Derived, Test point P/F. |
| MF-114\_completed\_examples.pdf | Signatures | CALIBRATED BY (name) | Comes from dbo.Employee through the badge number next to it. |

**Sheet: Assumptions**

| # | Type (Assumption / App rule / Open item) | Text | Owner |
|---|---|---|---|
| 1 | Open item | The script has not been run on SQL Server 2019; there was no instance to hand. It was tested on PostgreSQL 16 with only the types and functions swapped: it built cleanly, the whole extract loaded with no rejects, and bad test rows were refused. Run it once on a clean copy of PlantOps before … | Soo-ah Jimenez |
| 2 | Open item | OOT LOG gives the quality engineer by name only (S Wilson, R McDonald). Badge numbers are needed before the load. Do not match on name: dbo.Employee holds 4,207 people, leavers included. | Steven Wilson |
| 3 | Open item | LISTS has initials for three techs (TH, JM, BO). The full log goes back to 2019 and may have others, or other labs. Each needs a badge or vendor number, because every calibration must have one. | Bonnie Ortiz |
| 4 | Open item | Confirm the 11 makers and the spelling merges on Code Values. The full sheet may have more. Every gage needs a maker, so add any that are missing before the load. | Bonnie Ortiz |
| 5 | Open item | The lab certificate, PO number and cost are required on every outside calibration. All 193 in the extract (2024 on) have them. If older lines in the full log do not, they will be rejected: tell Database Services before the load and that check can be relaxed. | Gary Nguyen |
| 6 | Open item | When is a new gage due if it has never been calibrated? The notes do not say. For now it has no due date and is listed separately. | Bonnie Ortiz |
| 7 | Open item | May a person review their own calibration? Bonnie did 75 of the 752 in-house calibrations in the extract and also reviews. The model allows it. | Richard McDonald |
| 8 | Open item | Should the crib screen stop, or only warn, when a gage is overdue or is CBU without a fresh calibration? The notes only cover the status list. | Logan Turner |
| 9 | Open item | CalibrationProcedure descriptions are filled from the type names. Replace them with the document titles. | Bonnie Ortiz |
| 10 | Assumption | GageNo is what everyone calls the Gage ID. The column named GageID is the system key, as DBA-STD-04 requires. | Gary Nguyen |
| 11 | Assumption | Standards are rows in Gage with type STD. Their Class / Accy goes in LabelToleranceText. The 3,812 gage count is taken to include them. | Bonnie Ortiz |
| 12 | Assumption | One Calibration table holds both in-house and outside work. A check makes sure each row is one or the other and has only the columns that belong to it. | Soo-ah Jimenez |
| 13 | Assumption | EffectiveToDate is the last day the interval applied. The next row starts the day after. | Gary Nguyen |
| 14 | Assumption | The sheet keeps one interval change, so earlier changes are lost and loaded history can be wrong before the last one. Five gages (BOR-0086, BOR-0089, HTG-0009, PLG-0104, PLG-0157) and seven standards differ from their type default with no change on record: load one row at the current interval from … | Richard McDonald |
| 15 | Assumption | Gage.GageStatusCode points to the status code, not GageStatusID. That lets the database itself refuse an LTD gage with no restriction. | Soo-ah Jimenez |
| 16 | Assumption | RestrictionText can stay filled in other statuses, so a limited gage keeps its restriction while it is in the lab. | Bonnie Ortiz |
| 17 | Assumption | Usual lab is kept on the gage as well as the type, because it can differ: STD defaults to LSD but 3 of the 12 standards go to NMS. | Bonnie Ortiz |
| 18 | Assumption | Stored although partly derivable (rule 3.3): Calibration.AsFoundResult and AsLeftResult, and OutOfToleranceNotice.ClosedDate. The reasons are on the Columns tab. | Soo-ah Jimenez |
| 19 | Assumption | Makers are not looked up in dbo.Supplier. We buy through distributors, so a maker need not be a supplier. | Bonnie Ortiz |
| 20 | Assumption | NMS and BGC are one lab row, so BGC history and spend show under NMS. | Bonnie Ortiz |
| 21 | Assumption | Only the current 17025 certificate is kept for a lab, not past ones. | Richard McDonald |
| 22 | Assumption | OOT notices load from January 2024 but calibrations from 2019. As-found OUT calibrations from 2019 to 2023 will have no notice. | Richard McDonald |
| 23 | Assumption | A checkout with no job does not say whether it was setup or the lab. The crib log does not record it and nobody asked for it. | Logan Turner |
| 24 | Assumption | Readings and ranges are stored as numbers with six decimals. Trailing zeros and fractions are not kept, so .22680 comes back as .226800. The screens set the display. | Gary Nguyen |
| 25 | Assumption | Crib times are plant local time per DBA-STD-04. A gage taken out and returned within the repeated hour when clocks go back could be refused. No crib activity in the extract falls at that hour. | Gary Nguyen |
| 26 | Assumption | Row estimates come from the notes where given. From the extract: 1.48 standards per in-house calibration, 2.9 jobs per loaded OOT, 7% of gages with an interval change, about 250 gages acquired a year. | Soo-ah Jimenez |
| 27 | Assumption | Retention is recorded on the Tables tab. Nothing here purges data. Life of the gage is taken to end on the date it goes to RET or LOST. | Richard McDonald |
| 28 | App rule | An as-found OUT calibration must have an OOT notice, and only those may. The database limits it to one per calibration. | Gary Nguyen |
| 29 | App rule | A notice can close only when every job on it has a disposition. New dispositions need DispositionDate. | Gary Nguyen |
| 30 | App rule | A standard used on a calibration must be type STD, in cal that day, and not the gage being calibrated. | Gary Nguyen |
| 31 | App rule | In-house calibrations after go-live need procedure, revision, reading unit, temperature, RH, at least one standard and one test point, then reviewer and review date. The database allows blanks because records before go-live have none. | Gary Nguyen |
| 32 | App rule | Outside calibrations have no standards and no test points. | Gary Nguyen |
| 33 | App rule | When there are readings, AsFoundResult and AsLeftResult must agree with the test points. | Gary Nguyen |
| 34 | App rule | Every new gage gets a first interval row from its type default, starting on the acquisition date (1/1/2019 for T- tags). Periods must not overlap or leave gaps: end the old row and add the new one in one transaction. | Gary Nguyen |
| 35 | App rule | Every interval change after go-live needs an approver and a reason. | Gary Nguyen |
| 36 | App rule | The crib issues a gage only when GageStatus.IsIssuable is 1. | Gary Nguyen |
| 37 | App rule | As left OUT takes the gage out of service. A DRP or DMG return sends it to the lab. Both need a status change, and StatusDate is set with it. | Gary Nguyen |
| 38 | App rule | GageNo is never edited. New ones are type code + dash + 4 digits; old T- tags stay. | Gary Nguyen |
| 39 | App rule | Users never delete. To retire a list value, set IsActive to 0. The application sets ModifiedDateTime (UTC) and ModifiedBy on every update. | Gary Nguyen |

## REQ-48213\_Gage\_DDL\_v1.0.sql

[Open the file](output/REQ-48213_Gage_DDL_v1.0.sql) · SQL code, 30 KB

```
/*  REQ-48213  Gage tracking data model, version 1.0
    Creates schema gage in PlantOps: 14 tables, constraints, indexes and code values.
    SQL Server 2019, compatibility level 150.  Prepared per DBA-STD-04 Rev 5.

    Run once, top to bottom, on a database that already has the shared dbo tables.
    Run it with sqlcmd -b so that it stops at the first error.
    Foreign keys use the default NO ACTION on delete and update.
    Change the USE line if the copy you run it on has another name.

    QUOTED_IDENTIFIER must be ON for this script and for anything that writes to
    gage.GageInterval or gage.CribCheckout, because both have filtered unique indexes.
    sqlcmd has it OFF unless started with -I, so it is set here.
*/
USE PlantOps;
GO
SET ANSI_NULLS ON;
SET QUOTED_IDENTIFIER ON;
SET NOCOUNT ON;
GO

CREATE SCHEMA gage;
GO

/* ---------- 1. Tables ---------- */

-- Manufacturer: one gage maker
CREATE TABLE gage.Manufacturer (
    ManufacturerID                int IDENTITY(1,1)  NOT NULL,
    ManufacturerCode              varchar(10)        NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_Manufacturer_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_Manufacturer_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_Manufacturer_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_Manufacturer PRIMARY KEY CLUSTERED (ManufacturerID),
    CONSTRAINT UQ_Manufacturer_ManufacturerCode UNIQUE (ManufacturerCode),
    CONSTRAINT UQ_Manufacturer_Description UNIQUE (Description)
);
GO

-- UnitOfMeasure: one unit
CREATE TABLE gage.UnitOfMeasure (
    UnitOfMeasureID               int IDENTITY(1,1)  NOT NULL,
    UnitOfMeasureCode             varchar(10)        NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_UnitOfMeasure_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_UnitOfMeasure_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_UnitOfMeasure_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_UnitOfMeasure PRIMARY KEY CLUSTERED (UnitOfMeasureID),
    CONSTRAINT UQ_UnitOfMeasure_UnitOfMeasureCode UNIQUE (UnitOfMeasureCode)
);
GO

-- GageStatus: one status
CREATE TABLE gage.GageStatus (
    GageStatusID                  int IDENTITY(1,1)  NOT NULL,
    GageStatusCode                varchar(5)         NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    IsIssuable                    bit                NOT NULL CONSTRAINT DF_GageStatus_IsIssuable DEFAULT (0),
    IsActive                      bit                NOT NULL CONSTRAINT DF_GageStatus_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_GageStatus_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_GageStatus_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_GageStatus PRIMARY KEY CLUSTERED (GageStatusID),
    CONSTRAINT UQ_GageStatus_GageStatusCode UNIQUE (GageStatusCode)
);
GO

-- CalibrationProcedure: one procedure
CREATE TABLE gage.CalibrationProcedure (
    CalibrationProcedureID        int IDENTITY(1,1)  NOT NULL,
    ProcedureNo                   varchar(10)        NOT NULL,
    Description                   nvarchar(100)      NOT NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_CalibrationProcedure_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_CalibrationProcedure_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_CalibrationProcedure_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_CalibrationProcedure PRIMARY KEY CLUSTERED (CalibrationProcedureID),
    CONSTRAINT UQ_CalibrationProcedure_ProcedureNo UNIQUE (ProcedureNo)
);
GO

-- OutsideLaboratory: one outside calibration lab
CREATE TABLE gage.OutsideLaboratory (
    OutsideLaboratoryID           int IDENTITY(1,1)  NOT NULL,
    SupplierID                    int                NOT NULL,
    LaboratoryCode                varchar(5)         NOT NULL,
    AccreditationCertificateNo    varchar(20)        NOT NULL,
    AccreditationExpirationDate   date               NOT NULL,
    ServiceDescription            nvarchar(100)      NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_OutsideLaboratory_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_OutsideLaboratory_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_OutsideLaboratory_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_OutsideLaboratory PRIMARY KEY CLUSTERED (OutsideLaboratoryID),
    CONSTRAINT UQ_OutsideLaboratory_SupplierID UNIQUE (SupplierID),
    CONSTRAINT UQ_OutsideLaboratory_LaboratoryCode UNIQUE (LaboratoryCode),
    CONSTRAINT FK_OutsideLaboratory_Supplier FOREIGN KEY (SupplierID) REFERENCES dbo.Supplier (SupplierID)
);
GO

-- GageType: one gage type
CREATE TABLE gage.GageType (
    GageTypeID                    int IDENTITY(1,1)  NOT NULL,
    GageTypeCode                  varchar(5)         NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    DefaultIntervalBasisCode      varchar(3)         NOT NULL,
    DefaultIntervalMonths         int                NULL,
    CalibrationProcedureID        int                NULL,
    UsualOutsideLaboratoryID      int                NULL,
    IsActive                      bit                NOT NULL CONSTRAINT DF_GageType_IsActive DEFAULT (1),
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_GageType_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_GageType_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_GageType PRIMARY KEY CLUSTERED (GageTypeID),
    CONSTRAINT UQ_GageType_GageTypeCode UNIQUE (GageTypeCode),
    CONSTRAINT FK_GageType_CalibrationProcedure FOREIGN KEY (CalibrationProcedureID) REFERENCES gage.CalibrationProcedure (CalibrationProcedureID),
    CONSTRAINT FK_GageType_OutsideLaboratory_Usual FOREIGN KEY (UsualOutsideLaboratoryID) REFERENCES gage.OutsideLaboratory (OutsideLaboratoryID),
    CONSTRAINT CK_GageType_DefaultInterval CHECK ((DefaultIntervalBasisCode = 'MON' AND DefaultIntervalMonths IS NOT NULL AND DefaultIntervalMonths > 0)
          OR (DefaultIntervalBasisCode IN ('CBU', 'REF') AND DefaultIntervalMonths IS NULL)),
    CONSTRAINT CK_GageType_DefaultIntervalBasisCode CHECK (DefaultIntervalBasisCode IN ('MON', 'CBU', 'REF'))
);
GO

-- Gage: one gage ID
CREATE TABLE gage.Gage (
    GageID                        int IDENTITY(1,1)  NOT NULL,
    GageNo                        varchar(10)        NOT NULL,
    GageTypeID                    int                NOT NULL,
    Description                   nvarchar(60)       NOT NULL,
    ManufacturerID                int                NOT NULL,
    ModelNo                       varchar(30)        NULL,
    SerialNo                      varchar(30)        NULL,
    RangeMin                      decimal(12,6)      NULL,
    RangeMax                      decimal(12,6)      NULL,
    SizeText                      nvarchar(30)       NULL,
    Resolution                    decimal(12,6)      NULL,
    LabelToleranceText            nvarchar(30)       NULL,
    UnitOfMeasureID               int                NOT NULL,
    OwningDepartmentID            int                NOT NULL,
    HomeLocationID                int                NOT NULL,
    UsualOutsideLaboratoryID      int                NULL,
    GageStatusCode                varchar(5)         NOT NULL,
    StatusDate                    date               NOT NULL,
    RestrictionText               nvarchar(100)      NULL,
    AcquisitionDate               date               NULL,
    Remarks                       nvarchar(255)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_Gage_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_Gage_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_Gage PRIMARY KEY CLUSTERED (GageID),
    CONSTRAINT UQ_Gage_GageNo UNIQUE (GageNo),
    CONSTRAINT FK_Gage_GageType FOREIGN KEY (GageTypeID) REFERENCES gage.GageType (GageTypeID),
    CONSTRAINT FK_Gage_Manufacturer FOREIGN KEY (ManufacturerID) REFERENCES gage.Manufacturer (ManufacturerID),
    CONSTRAINT FK_Gage_UnitOfMeasure FOREIGN KEY (UnitOfMeasureID) REFERENCES gage.UnitOfMeasure (UnitOfMeasureID),
    CONSTRAINT FK_Gage_Department_Owning FOREIGN KEY (OwningDepartmentID) REFERENCES dbo.Department (DepartmentID),
    CONSTRAINT FK_Gage_Location_Home FOREIGN KEY (HomeLocationID) REFERENCES dbo.Location (LocationID),
    CONSTRAINT FK_Gage_OutsideLaboratory_Usual FOREIGN KEY (UsualOutsideLaboratoryID) REFERENCES gage.OutsideLaboratory (OutsideLaboratoryID),
    CONSTRAINT FK_Gage_GageStatus FOREIGN KEY (GageStatusCode) REFERENCES gage.GageStatus (GageStatusCode),
    CONSTRAINT CK_Gage_Range CHECK ((RangeMin IS NULL AND RangeMax IS NULL)
          OR (RangeMin IS NOT NULL AND RangeMax IS NOT NULL AND RangeMin <= RangeMax)),
    CONSTRAINT CK_Gage_RangeOrSize CHECK (RangeMin IS NOT NULL OR SizeText IS NOT NULL),
    CONSTRAINT CK_Gage_Restriction CHECK (GageStatusCode <> 'LTD' OR (RestrictionText IS NOT NULL AND LEN(RestrictionText) > 0)),
    CONSTRAINT CK_Gage_Resolution CHECK (Resolution > 0)
);
GO

-- GageInterval: one gage for one period on one interval
CREATE TABLE gage.GageInterval (
    GageIntervalID                int IDENTITY(1,1)  NOT NULL,
    GageID                        int                NOT NULL,
    IntervalBasisCode             varchar(3)         NOT NULL,
    IntervalMonths                int                NULL,
    EffectiveFromDate             date               NOT NULL,
    EffectiveToDate               date               NULL,
    ApprovedByEmployeeID          int                NULL,
    ChangeReason                  nvarchar(255)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_GageInterval_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_GageInterval_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_GageInterval PRIMARY KEY CLUSTERED (GageIntervalID),
    CONSTRAINT UQ_GageInterval_GageID_EffectiveFromDate UNIQUE (GageID, EffectiveFromDate),
    CONSTRAINT FK_GageInterval_Gage FOREIGN KEY (GageID) REFERENCES gage.Gage (GageID),
    CONSTRAINT FK_GageInterval_Employee_ApprovedBy FOREIGN KEY (ApprovedByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT CK_GageInterval_IntervalBasisCode CHECK (IntervalBasisCode IN ('MON', 'CBU', 'REF')),
    CONSTRAINT CK_GageInterval_Interval CHECK ((IntervalBasisCode = 'MON' AND IntervalMonths IS NOT NULL AND IntervalMonths > 0)
          OR (IntervalBasisCode IN ('CBU', 'REF') AND IntervalMonths IS NULL)),
    CONSTRAINT CK_GageInterval_EffectiveDates CHECK (EffectiveToDate >= EffectiveFromDate),
    CONSTRAINT CK_GageInterval_Approval CHECK ((ApprovedByEmployeeID IS NULL AND ChangeReason IS NULL)
          OR (ApprovedByEmployeeID IS NOT NULL AND ChangeReason IS NOT NULL))
);
GO

-- Calibration: one calibration of one gage
CREATE TABLE gage.Calibration (
    CalibrationID                 int IDENTITY(1,1)  NOT NULL,
    CalRecordNo                   varchar(10)        NOT NULL,
    GageID                        int                NOT NULL,
    CalibrationDate               date               NOT NULL,
    CalibratedByEmployeeID        int                NULL,
    OutsideLaboratoryID           int                NULL,
    AsFoundResult                 varchar(3)         NOT NULL,
    AsLeftResult                  varchar(3)         NOT NULL,
    CalibrationProcedureID        int                NULL,
    ProcedureRevision             varchar(4)         NULL,
    ReadingUnitOfMeasureID        int                NULL,
    TemperatureFahrenheit         decimal(12,6)      NULL,
    RHPercent                     decimal(12,6)      NULL,
    ReviewedByEmployeeID          int                NULL,
    ReviewDate                    date               NULL,
    LaboratoryCertificateNo       varchar(30)        NULL,
    PONo                          varchar(20)        NULL,
    CostAmount                    decimal(12,2)      NULL,
    Remarks                       nvarchar(255)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_Calibration_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_Calibration_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_Calibration PRIMARY KEY CLUSTERED (CalibrationID),
    CONSTRAINT UQ_Calibration_CalRecordNo UNIQUE (CalRecordNo),
    CONSTRAINT FK_Calibration_Gage FOREIGN KEY (GageID) REFERENCES gage.Gage (GageID),
    CONSTRAINT FK_Calibration_Employee_CalibratedBy FOREIGN KEY (CalibratedByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT FK_Calibration_OutsideLaboratory FOREIGN KEY (OutsideLaboratoryID) REFERENCES gage.OutsideLaboratory (OutsideLaboratoryID),
    CONSTRAINT FK_Calibration_CalibrationProcedure FOREIGN KEY (CalibrationProcedureID) REFERENCES gage.CalibrationProcedure (CalibrationProcedureID),
    CONSTRAINT FK_Calibration_UnitOfMeasure_Reading FOREIGN KEY (ReadingUnitOfMeasureID) REFERENCES gage.UnitOfMeasure (UnitOfMeasureID),
    CONSTRAINT FK_Calibration_Employee_ReviewedBy FOREIGN KEY (ReviewedByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT CK_Calibration_AsFoundResult CHECK (AsFoundResult IN ('IN', 'OUT')),
    CONSTRAINT CK_Calibration_AsLeftResult CHECK (AsLeftResult IN ('IN', 'OUT')),
    CONSTRAINT CK_Calibration_InHouseOrOutside CHECK ((CalibratedByEmployeeID IS NOT NULL AND OutsideLaboratoryID IS NULL
              AND LaboratoryCertificateNo IS NULL AND PONo IS NULL AND CostAmount IS NULL)
          OR (CalibratedByEmployeeID IS NULL AND OutsideLaboratoryID IS NOT NULL
              AND LaboratoryCertificateNo IS NOT NULL AND PONo IS NOT NULL AND CostAmount IS NOT NULL
              AND CalibrationProcedureID IS NULL AND ProcedureRevision IS NULL AND ReadingUnitOfMeasureID IS NULL
              AND TemperatureFahrenheit IS NULL AND RHPercent IS NULL
              AND ReviewedByEmployeeID IS NULL AND ReviewDate IS NULL)),
    CONSTRAINT CK_Calibration_Procedure CHECK ((CalibrationProcedureID IS NULL AND ProcedureRevision IS NULL)
          OR (CalibrationProcedureID IS NOT NULL AND ProcedureRevision IS NOT NULL)),
    CONSTRAINT CK_Calibration_Review CHECK ((ReviewedByEmployeeID IS NULL AND ReviewDate IS NULL)
          OR (ReviewedByEmployeeID IS NOT NULL AND ReviewDate IS NOT NULL AND ReviewDate >= CalibrationDate)),
    CONSTRAINT CK_Calibration_CostAmount CHECK (CostAmount >= 0)
);
GO

-- CalibrationStandard: one standard used on one calibration
CREATE TABLE gage.CalibrationStandard (
    CalibrationID                 int                NOT NULL,
    StandardGageID                int                NOT NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_CalibrationStandard_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_CalibrationStandard_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_CalibrationStandard PRIMARY KEY CLUSTERED (CalibrationID, StandardGageID),
    CONSTRAINT FK_CalibrationStandard_Calibration FOREIGN KEY (CalibrationID) REFERENCES gage.Calibration (CalibrationID),
    CONSTRAINT FK_CalibrationStandard_Gage_Standard FOREIGN KEY (StandardGageID) REFERENCES gage.Gage (GageID)
);
GO

-- CalibrationTestPoint: one test point on one in-house calibration
CREATE TABLE gage.CalibrationTestPoint (
    CalibrationTestPointID        int IDENTITY(1,1)  NOT NULL,
    CalibrationID                 int                NOT NULL,
    TestPointNo                   int                NOT NULL,
    Characteristic                nvarchar(60)       NOT NULL,
    NominalValue                  decimal(12,6)      NOT NULL,
    ToleranceMinus                decimal(12,6)      NOT NULL,
    TolerancePlus                 decimal(12,6)      NOT NULL,
    AsFoundReading                decimal(12,6)      NOT NULL,
    AsLeftReading                 decimal(12,6)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_CalibrationTestPoint_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_CalibrationTestPoint_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_CalibrationTestPoint PRIMARY KEY CLUSTERED (CalibrationTestPointID),
    CONSTRAINT UQ_CalibrationTestPoint_CalibrationID_TestPointNo UNIQUE (CalibrationID, TestPointNo),
    CONSTRAINT FK_CalibrationTestPoint_Calibration FOREIGN KEY (CalibrationID) REFERENCES gage.Calibration (CalibrationID),
    CONSTRAINT CK_CalibrationTestPoint_TestPointNo CHECK (TestPointNo > 0),
    CONSTRAINT CK_CalibrationTestPoint_Tolerance CHECK (ToleranceMinus >= 0 AND TolerancePlus >= 0)
);
GO

-- OutOfToleranceNotice: one OOT notice, for one calibration
CREATE TABLE gage.OutOfToleranceNotice (
    OutOfToleranceNoticeID        int IDENTITY(1,1)  NOT NULL,
    NoticeNo                      varchar(15)        NOT NULL,
    CalibrationID                 int                NOT NULL,
    OpenedDate                    date               NOT NULL,
    FoundDescription              nvarchar(100)      NOT NULL,
    QualityEngineerEmployeeID     int                NOT NULL,
    ClosedDate                    date               NULL,
    Remarks                       nvarchar(255)      NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_OutOfToleranceNotice_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_OutOfToleranceNotice_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_OutOfToleranceNotice PRIMARY KEY CLUSTERED (OutOfToleranceNoticeID),
    CONSTRAINT UQ_OutOfToleranceNotice_NoticeNo UNIQUE (NoticeNo),
    CONSTRAINT UQ_OutOfToleranceNotice_CalibrationID UNIQUE (CalibrationID),
    CONSTRAINT FK_OutOfToleranceNotice_Calibration FOREIGN KEY (CalibrationID) REFERENCES gage.Calibration (CalibrationID),
    CONSTRAINT FK_OutOfToleranceNotice_Employee_QualityEngineer FOREIGN KEY (QualityEngineerEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT CK_OutOfToleranceNotice_ClosedDate CHECK (ClosedDate >= OpenedDate)
);
GO

-- OutOfToleranceJob: one job on one OOT notice
CREATE TABLE gage.OutOfToleranceJob (
    OutOfToleranceJobID           int IDENTITY(1,1)  NOT NULL,
    OutOfToleranceNoticeID        int                NOT NULL,
    WorkOrderID                   int                NOT NULL,
    DispositionCode               varchar(2)         NULL,
    DispositionDate               date               NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_OutOfToleranceJob_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_OutOfToleranceJob_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_OutOfToleranceJob PRIMARY KEY CLUSTERED (OutOfToleranceJobID),
    CONSTRAINT UQ_OutOfToleranceJob_OutOfToleranceNoticeID_WorkOrderID UNIQUE (OutOfToleranceNoticeID, WorkOrderID),
    CONSTRAINT FK_OutOfToleranceJob_OutOfToleranceNotice FOREIGN KEY (OutOfToleranceNoticeID) REFERENCES gage.OutOfToleranceNotice (OutOfToleranceNoticeID),
    CONSTRAINT FK_OutOfToleranceJob_WorkOrder FOREIGN KEY (WorkOrderID) REFERENCES dbo.WorkOrder (WorkOrderID),
    CONSTRAINT CK_OutOfToleranceJob_DispositionCode CHECK (DispositionCode IN ('NI', 'RI', 'RJ', 'CN')),
    CONSTRAINT CK_OutOfToleranceJob_DispositionDate CHECK (DispositionDate IS NULL OR DispositionCode IS NOT NULL)
);
GO

-- CribCheckout: one checkout of one gage, with its return
CREATE TABLE gage.CribCheckout (
    CribCheckoutID                int IDENTITY(1,1)  NOT NULL,
    GageID                        int                NOT NULL,
    CheckoutDateTime              datetime2(0)       NOT NULL,
    CheckedOutByEmployeeID        int                NOT NULL,
    WorkOrderID                   int                NULL,
    ReturnDateTime                datetime2(0)       NULL,
    ReturnedByEmployeeID          int                NULL,
    ReturnConditionCode           varchar(3)         NULL,
    CreatedDateTime               datetime2(0)       NOT NULL CONSTRAINT DF_CribCheckout_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy                     varchar(64)        NOT NULL CONSTRAINT DF_CribCheckout_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime              datetime2(0)       NULL,
    ModifiedBy                    varchar(64)        NULL,
    RowVer                        rowversion         NOT NULL,
    CONSTRAINT PK_CribCheckout PRIMARY KEY CLUSTERED (CribCheckoutID),
    CONSTRAINT UQ_CribCheckout_GageID_CheckoutDateTime UNIQUE (GageID, CheckoutDateTime),
    CONSTRAINT FK_CribCheckout_Gage FOREIGN KEY (GageID) REFERENCES gage.Gage (GageID),
    CONSTRAINT FK_CribCheckout_Employee_CheckedOutBy FOREIGN KEY (CheckedOutByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT FK_CribCheckout_WorkOrder FOREIGN KEY (WorkOrderID) REFERENCES dbo.WorkOrder (WorkOrderID),
    CONSTRAINT FK_CribCheckout_Employee_ReturnedBy FOREIGN KEY (ReturnedByEmployeeID) REFERENCES dbo.Employee (EmployeeID),
    CONSTRAINT CK_CribCheckout_ReturnConditionCode CHECK (ReturnConditionCode IN ('OK', 'DRP', 'DMG')),
    CONSTRAINT CK_CribCheckout_Return CHECK ((ReturnDateTime IS NULL AND ReturnedByEmployeeID IS NULL AND ReturnConditionCode IS NULL)
          OR (ReturnDateTime IS NOT NULL AND ReturnedByEmployeeID IS NOT NULL AND ReturnConditionCode IS NOT NULL AND ReturnDateTime >= CheckoutDateTime))
);
GO

/* ---------- 2. Indexes ----------
   Every foreign key is the first column of an index here or of a key above. */

CREATE INDEX IX_GageType_CalibrationProcedureID ON gage.GageType (CalibrationProcedureID);
CREATE INDEX IX_GageType_UsualOutsideLaboratoryID ON gage.GageType (UsualOutsideLaboratoryID);
CREATE INDEX IX_Gage_GageTypeID_RangeMin_RangeMax ON gage.Gage (GageTypeID, RangeMin, RangeMax);
CREATE INDEX IX_Gage_ManufacturerID ON gage.Gage (ManufacturerID);
CREATE INDEX IX_Gage_UnitOfMeasureID ON gage.Gage (UnitOfMeasureID);
CREATE INDEX IX_Gage_OwningDepartmentID ON gage.Gage (OwningDepartmentID);
CREATE INDEX IX_Gage_HomeLocationID ON gage.Gage (HomeLocationID);
CREATE INDEX IX_Gage_UsualOutsideLaboratoryID ON gage.Gage (UsualOutsideLaboratoryID);
CREATE INDEX IX_Gage_GageStatusCode ON gage.Gage (GageStatusCode);
CREATE INDEX IX_GageInterval_ApprovedByEmployeeID ON gage.GageInterval (ApprovedByEmployeeID);
-- One current row per gage
CREATE UNIQUE INDEX UX_GageInterval_OneCurrent ON gage.GageInterval (GageID) WHERE EffectiveToDate IS NULL;
CREATE INDEX IX_Calibration_GageID_CalibrationDate ON gage.Calibration (GageID, CalibrationDate);
CREATE INDEX IX_Calibration_CalibratedByEmployeeID ON gage.Calibration (CalibratedByEmployeeID);
CREATE INDEX IX_Calibration_OutsideLaboratoryID_CalibrationDate ON gage.Calibration (OutsideLaboratoryID, CalibrationDate);
CREATE INDEX IX_Calibration_CalibrationProcedureID ON gage.Calibration (CalibrationProcedureID);
CREATE INDEX IX_Calibration_ReadingUnitOfMeasureID ON gage.Calibration (ReadingUnitOfMeasureID);
CREATE INDEX IX_Calibration_ReviewedByEmployeeID ON gage.Calibration (ReviewedByEmployeeID);
CREATE INDEX IX_CalibrationStandard_StandardGageID ON gage.CalibrationStandard (StandardGageID);
CREATE INDEX IX_OutOfToleranceNotice_QualityEngineerEmployeeID ON gage.OutOfToleranceNotice (QualityEngineerEmployeeID);
CREATE INDEX IX_OutOfToleranceJob_WorkOrderID ON gage.OutOfToleranceJob (WorkOrderID);
CREATE INDEX IX_CribCheckout_CheckedOutByEmployeeID ON gage.CribCheckout (CheckedOutByEmployeeID);
CREATE INDEX IX_CribCheckout_WorkOrderID ON gage.CribCheckout (WorkOrderID);
CREATE INDEX IX_CribCheckout_ReturnedByEmployeeID ON gage.CribCheckout (ReturnedByEmployeeID);
-- A gage can only be out to one person at a time
CREATE UNIQUE INDEX UX_CribCheckout_OneOpen ON gage.CribCheckout (GageID) WHERE ReturnDateTime IS NULL;
GO

/* ---------- 3. Code values ---------- */

INSERT INTO gage.Manufacturer (ManufacturerCode, Description) VALUES
    ('MITUTOYO', N'Mitutoyo'),
    ('STARRETT', N'Starrett'),
    ('VERMONT', N'Vermont Gage'),
    ('MEYER', N'Meyer Gage'),
    ('CDI', N'CDI'),
    ('ASHCROFT', N'Ashcroft'),
    ('INTERAPID', N'Interapid'),
    ('FOWLER', N'Fowler'),
    ('BROWNSHARP', N'Brown & Sharpe'),
    ('SNAPON', N'Snap-on'),
    ('PRATTWHIT', N'Pratt & Whitney');
GO

INSERT INTO gage.UnitOfMeasure (UnitOfMeasureCode, Description) VALUES
    ('in', N'Inch'),
    ('mm', N'Millimeter'),
    ('psi', N'Pounds per square inch'),
    ('in-lb', N'Inch-pound'),
    ('ft-lb', N'Foot-pound');
GO

INSERT INTO gage.GageStatus (GageStatusCode, Description, IsIssuable) VALUES
    ('ACT', N'Active, OK to use', 1),
    ('LTD', N'Limited use, restriction on sticker', 1),
    ('LAB', N'In the lab for cal', 0),
    ('OUT', N'Out at outside lab', 0),
    ('HOLD', N'Do not use, waiting on lab or QE', 0),
    ('LOST', N'Not found', 0),
    ('RET', N'Retired / scrapped', 0);
GO

INSERT INTO gage.CalibrationProcedure (ProcedureNo, Description) VALUES
    ('CP-02', N'Micrometer, outside'),
    ('CP-03', N'Caliper, dial/digital'),
    ('CP-04', N'Indicator, dial/test'),
    ('CP-05', N'Height gage'),
    ('CP-06', N'Bore gage'),
    ('CP-07', N'Micrometer, depth'),
    ('CP-08', N'Plug gage, plain GO/NOGO; Pin gage set'),
    ('CP-09', N'Plug gage, thread GO/NOGO');
GO

-- UsualOutsideLaboratoryID stays NULL: the labs are loaded later, from dbo.Supplier
INSERT INTO gage.GageType (GageTypeCode, Description, DefaultIntervalBasisCode, DefaultIntervalMonths, CalibrationProcedureID)
SELECT v.GageTypeCode, v.Description, v.DefaultIntervalBasisCode, v.DefaultIntervalMonths, p.CalibrationProcedureID
FROM (VALUES
    ('MIC', N'Micrometer, outside', 'MON', 12, 'CP-02'),
    ('CAL', N'Caliper, dial/digital', 'MON', 6, 'CP-03'),
    ('IND', N'Indicator, dial/test', 'MON', 12, 'CP-04'),
    ('HTG', N'Height gage', 'MON', 12, 'CP-05'),
    ('BOR', N'Bore gage', 'MON', 6, 'CP-06'),
    ('DEP', N'Micrometer, depth', 'MON', 12, 'CP-07'),
    ('PLG', N'Plug gage, plain GO/NOGO', 'MON', 12, 'CP-08'),
    ('TPG', N'Plug gage, thread GO/NOGO', 'MON', 12, 'CP-09'),
    ('TRG', N'Ring gage, thread GO/NOGO', 'MON', 12, NULL),
    ('TRQ', N'Torque wrench', 'MON', 6, NULL),
    ('PRG', N'Pressure gauge', 'MON', 12, NULL),
    ('PIN', N'Pin gage set', 'MON', 12, 'CP-08'),
    ('SRF', N'Surface plate', 'MON', 36, NULL),
    ('SCL', N'Scale / rule', 'REF', NULL, NULL),
    ('STD', N'Reference standard', 'MON', 12, NULL)
) AS v (GageTypeCode, Description, DefaultIntervalBasisCode, DefaultIntervalMonths, ProcedureNo)
LEFT JOIN gage.CalibrationProcedure AS p ON p.ProcedureNo = v.ProcedureNo;
GO
```

## REQ-48213\_Gage\_ERD\_v1.0.pdf

[Open the file](output/REQ-48213_Gage_ERD_v1.0.pdf) · PDF, 30 KB

```
gage.GageType
PK GageTypeID
int IDENTITY
NOT NULL
UQ GageTypeCode
varchar(5)
NOT NULL
Description
nvarchar(60)
NOT NULL
DefaultIntervalBasisCode
varchar(3)
NOT NULL
DefaultIntervalMonths
int
NULL
FK CalibrationProcedureID
int
NULL
FK UsualOutsideLaboratoryID
int
NULL
IsActive
bit
NOT NULL
gage.Gage
PK GageID
int IDENTITY
NOT NULL
UQ GageNo
varchar(10)
NOT NULL
FK GageTypeID
int
NOT NULL
Description
nvarchar(60)
NOT NULL
FK ManufacturerID
int
NOT NULL
ModelNo
varchar(30)
NULL
SerialNo
varchar(30)
NULL
RangeMin
decimal(12,6)
NULL
RangeMax
decimal(12,6)
NULL
SizeText
nvarchar(30)
NULL
Resolution
decimal(12,6)
NULL
LabelToleranceText
nvarchar(30)
NULL
FK UnitOfMeasureID
int
NOT NULL
FK OwningDepartmentID
int
NOT NULL
FK HomeLocationID
int
NOT NULL
FK UsualOutsideLaboratoryID
int
NULL
FK GageStatusCode
varchar(5)
NOT NULL
StatusDate
date
NOT NULL
RestrictionText
nvarchar(100)
NULL
AcquisitionDate
date
NULL
Remarks
nvarchar(255)
NULL
gage.GageInterval
PK
GageIntervalID
int IDENTITY
NOT NULL
FK,UQ GageID
int
NOT NULL
IntervalBasisCode
varchar(3)
NOT NULL
IntervalMonths
int
NULL
UQ
EffectiveFromDate
date
NOT NULL
EffectiveToDate
date
NULL
FK
ApprovedByEmployeeID
int
NULL
ChangeReason
nvarchar(255)
NULL
gage.Manufacturer
PK ManufacturerID
int IDENTITY
NOT NULL
UQ ManufacturerCode
varchar(10)
NOT NULL
UQ Description
nvarchar(60)
NOT NULL
IsActive
bit
NOT NULL
dbo.Department
PK DepartmentID
int IDENTITY
NOT NULL
UQ DepartmentNo
char(3)
NOT NULL
dbo.Location
PK LocationID
int IDENTITY
NOT NULL
UQ LocationCode
varchar(20)
NOT NULL
gage.GageStatus
PK GageStatusID
int IDENTITY
NOT NULL
UQ GageStatusCode
varchar(5)
NOT NULL
Description
nvarchar(60)
NOT NULL
IsIssuable
bit
NOT NULL
IsActive
bit
NOT NULL
gage.CalibrationProcedure
PK CalibrationProcedureID
int IDENTITY
NOT NULL
UQ ProcedureNo
varchar(10)
NOT NULL
Description
nvarchar(100)
NOT NULL
IsActive
bit
NOT NULL
gage.OutsideLaboratory
PK
OutsideLaboratoryID
int IDENTITY
NOT NULL
FK,UQ SupplierID
int
NOT NULL
UQ
LaboratoryCode
varchar(5)
NOT NULL
AccreditationCertificateNo
varchar(20)
NOT NULL
AccreditationExpirationDate
date
NOT NULL
ServiceDescription
nvarchar(100)
NULL
IsActive
bit
NOT NULL
dbo.Supplier
PK SupplierID
int IDENTITY
NOT NULL
UQ VendorNo
varchar(10)
NOT NULL
gage.UnitOfMeasure
PK UnitOfMeasureID
int IDENTITY
NOT NULL
UQ UnitOfMeasureCode
varchar(10)
NOT NULL
Description
nvarchar(60)
NOT NULL
IsActive
bit
NOT NULL
gage.CalibrationStandard
PK,FK CalibrationID
int
NOT NULL
PK,FK StandardGageID
int
NOT NULL
gage.CribCheckout
PK
CribCheckoutID
int IDENTITY
NOT NULL
FK,UQ GageID
int
NOT NULL
UQ
CheckoutDateTime
datetime2(0)
NOT NULL
FK
CheckedOutByEmployeeID
int
NOT NULL
FK
WorkOrderID
int
NULL
ReturnDateTime
datetime2(0)
NULL
FK
ReturnedByEmployeeID
int
NULL
ReturnConditionCode
varchar(3)
NULL
gage.Calibration
PK CalibrationID
int IDENTITY
NOT NULL
UQ CalRecordNo
varchar(10)
NOT NULL
FK GageID
int
NOT NULL
CalibrationDate
date
NOT NULL
FK CalibratedByEmployeeID
int
NULL
FK OutsideLaboratoryID
int
NULL
AsFoundResult
varchar(3)
NOT NULL
AsLeftResult
varchar(3)
NOT NULL
FK CalibrationProcedureID
int
NULL
ProcedureRevision
varchar(4)
NULL
FK ReadingUnitOfMeasureID
int
NULL
TemperatureFahrenheit
decimal(12,6)
NULL
RHPercent
decimal(12,6)
NULL
FK ReviewedByEmployeeID
int
NULL
ReviewDate
date
NULL
LaboratoryCertificateNo
varchar(30)
NULL
PONo
varchar(20)
NULL
CostAmount
decimal(12,2)
NULL
Remarks
nvarchar(255)
NULL
gage.CalibrationTestPoint
PK
CalibrationTestPointID
int IDENTITY
NOT NULL
FK,UQ CalibrationID
int
NOT NULL
UQ
TestPointNo
int
NOT NULL
Characteristic
nvarchar(60)
NOT NULL
NominalValue
decimal(12,6)
NOT NULL
ToleranceMinus
decimal(12,6)
NOT NULL
TolerancePlus
decimal(12,6)
NOT NULL
AsFoundReading
decimal(12,6)
NOT NULL
AsLeftReading
decimal(12,6)
NULL
dbo.Employee
PK EmployeeID
int IDENTITY
NOT NULL
UQ BadgeNo
char(5)
NOT NULL
gage.OutOfToleranceNotice
PK
OutOfToleranceNoticeID
int IDENTITY
NOT NULL
UQ
NoticeNo
varchar(15)
NOT NULL
FK,UQ CalibrationID
int
NOT NULL
OpenedDate
date
NOT NULL
FoundDescription
nvarchar(100)
NOT NULL
FK
QualityEngineerEmployeeID
int
NOT NULL
ClosedDate
date
NULL
Remarks
nvarchar(255)
NULL
gage.OutOfToleranceJob
PK
OutOfToleranceJobID
int IDENTITY
NOT NULL
FK,UQ OutOfToleranceNoticeID
int
NOT NULL
FK,UQ WorkOrderID
int
NOT NULL
DispositionCode
varchar(2)
NULL
DispositionDate
date
NULL
dbo.WorkOrder
PK WorkOrderID
int IDENTITY
NOT NULL
UQ WorkOrderNo
varchar(10)
NOT NULL
Gage tracking: physical data model, schema gage
REQ-48213   |   PlantOps, SQL Server 2019   |   Version 1.0   |   12/11/2026
Legend
exactly one (mandatory)
zero or one (optional)
one or many (mandatory)
zero, one or many (optional)
New table in this package
Existing shared table, keys only
Notes
1. Standard audit columns (CreatedDateTime, CreatedBy, ModifiedDateTime, ModifiedBy, RowVer) are on every new table and are left off this diagram.
2. IDENTITY means IDENTITY(1,1). PK = primary key, FK = foreign key, UQ = unique. In GageInterval, CalibrationTestPoint, OutOfToleranceJob and CribCheckout the two UQ columns are unique together; everywhere else each is unique alone.
3. Filtered unique indexes: one current interval per gage (EffectiveToDate is NULL) and one open checkout per gage (ReturnDateTime is NULL).
4. Reference standards are rows in Gage (type STD). CalibrationStandard.StandardGageID points back to Gage.
5. Every gage must have an interval row, but a foreign key cannot force that. It is an application rule.
```
