# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBA-F-11\_Data\_Dictionary\_template.xlsx

[Open the file](inputs/DBA-F-11_Data_Dictionary_template.xlsx) · Excel workbook, 13 KB

**Sheet: Cover**

- DBA-F-11  Data Dictionary
- Pequonnock Precision Components, Inc., Database Services. Form rev 3, 02/16/2026. Filled in per DBA-STD-04 section 7.
- Ticket
- Subject area
- Database / schema
- Version
- Prepared by
- Date prepared
- Source files used
- Reviewed by
- Date reviewed

**Sheet: Tables**

| Schema | Table | Description | Grain (one row is...) | Primary key | Natural key | Est. rows at load | Est. rows per year | Retention |
|---|---|---|---|---|---|---|---|---|

**Sheet: Columns**

| Table | # | Column | Data type | Null? | Key (PK/FK/UQ) | References | Default / check | Description | Why nullable | Source |
|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Code Values**

| Table or CHECK | Code | Meaning | Notes |
|---|---|---|---|

**Sheet: Derived**

| Element | Rule | Columns used | Used by |
|---|---|---|---|

**Sheet: Not Carried**

| File | Tab / form block | Source column | Reason / where the value comes from |
|---|---|---|---|

**Sheet: Assumptions**

| # | Type (Assumption / App rule / Open item) | Text | Owner |
|---|---|---|---|

## DBA-STD-04\_Data\_Modeling\_and\_Naming\_Rev5.pdf

[Open the file](inputs/DBA-STD-04_Data_Modeling_and_Naming_Rev5.pdf) · PDF, 88 KB

```
--- page 1 of 3 ---
Pequonnock Precision Components, Inc.   |   Information Technology, Database Services
DBA-STD-04  Data Modeling and Naming Standard
Revision
5
Effective
02/16/2026
Owner
Soo-ah Jimenez, Lead DBA
Applies to
All new or changed tables on SQL Server 
2019 production instances
1. Purpose
This standard sets out how a data model is prepared before anything is built in a shared database. It covers 
the model package, the modeling rules, names, data types and keys. Access rights, backup and deployment 
are covered in DBA-STD-02 and DBA-STD-07.
2. The model package
A model goes to Database Services as three files, named with the ticket number, the subject area and the 
version, for example REQ-00000_Tooling_ERD_v1.0.pdf.
File
Form
What it shows
<ticket>_<area>_ERD_v1.0.pdf
One page, 11 x 17 or 
larger, landscape, readable 
at printed size
Physical model in crow's foot notation. Every new 
table with its columns, data types, PK/FK/UQ markers 
and nullability. Both ends of each relationship show 
optional or mandatory. Existing tables that are 
referenced appear shaded, with keys only. Standard 
audit columns are left off and a note says so.
<ticket>_<area>_DataDictionary_v1.
0.xlsx
Template DBA-F-11
Every new table and column, the code values, the 
derived elements, source columns not carried, and 
assumptions or open items.
<ticket>_<area>_DDL_v1.0.sql
One T-SQL script
Creates the schema, tables, constraints, indexes and 
code values. Runs top to bottom, once, on a clean 
copy of the database with no errors. Contains no 
DROP, GRANT or data load statements apart from 
code values.
The three files must agree with each other. A table, column, type or nullability that differs between them is 
sent back.
3. Modeling rules
3.1  Model to third normal form. No repeating columns (Item1, Item2, Item3) and no lists held in one column.
3.2  Use the existing enterprise tables for employees, departments, suppliers, locations, parts and work 
orders. Do not copy their attributes into a new table.
3.3  A value that can be worked out from other stored columns is not stored. List it on the Derived tab with its 
rule. A stored exception needs a reason in the dictionary.
3.4  A code list that users maintain, or that has more than five values, gets its own table with Code, 
Description and IsActive. A fixed list of five values or fewer may be a CHECK constraint.
3.5  Where the business needs to know what a value was on a past date, keep one row per period with 
EffectiveFromDate and EffectiveToDate. EffectiveToDate is NULL on the current row. Only one row may be 
current.
3.6  Business rules that the database can enforce with a constraint or a unique index are enforced there. 
Rules left to the application are listed on the Assumptions tab.
3.7  Columns are NOT NULL unless the source or the business process has a real case of no value. The 
dictionary says why for each nullable column.
DBA-STD-04 Rev 5   Data Modeling and Naming   Effective 02/16/2026   Uncontrolled when printed   Page 1

--- page 2 of 3 ---
Pequonnock Precision Components, Inc.   |   Information Technology, Database Services
4. Names
Object
Rule
Example
Schema
One per subject area, lower case
tooling
Table
Singular noun, PascalCase, no prefix
WorkOrder
Column
PascalCase, whole words. Dates end in Date, date-times in 
DateTime, flags begin Is or Has
DueDate, IsActive
Primary key
Table name + ID
WorkOrderID
Foreign key
Same name as the key it points to. Add a role in front when there 
is more than one or the role is not obvious
DepartmentID, 
ApprovedByEmployeeID
Constraints and 
indexes
PK_Table, FK_Child_Parent (+ _Role if needed), 
UQ_Table_Column, CK_Table_Rule, DF_Table_Column, 
IX_Table_Column, UX_Table_Rule for filtered unique indexes
FK_WorkOrder_Part
Approved abbreviations: ID, No (number), Qty, Min, Max, Std (standard), Cal (calibration), UOM (unit of 
measure), PO (purchase order), RH (relative humidity). Spell out anything else.
5. Data types
Use
Type
Surrogate keys
int IDENTITY(1,1). Use bigint if the table will pass one billion rows
Codes, document numbers, serial numbers
varchar(n), sized to the source with sensible room
Names, descriptions, remarks
nvarchar(n). nvarchar(max) only with a reason
Dates with no time
date
Date and time
datetime2(0), plant local time. Audit columns are UTC
Measurements, readings, tolerances
decimal(12,6)
Money
decimal(12,2)
Yes/no
bit NOT NULL with a default
Not used
float, real, money, datetime, text, ntext, sql_variant
6. Keys, indexes and standard columns
6.1  Every table has a single-column surrogate primary key, clustered. A pure many-to-many table may use 
the two parent keys as its primary key.
6.2  Every natural key also has a UNIQUE constraint.
6.3  Every foreign key is declared, with NO ACTION on delete and update, and has an index unless it is 
already the first column of one.
6.4  Every table carries the audit columns below, in this order, after its own columns.
Column
Type
Null
Default
CreatedDateTime
datetime2(0)
NOT NULL
SYSUTCDATETIME()
CreatedBy
varchar(64)
NOT NULL
SUSER_SNAME()
ModifiedDateTime
datetime2(0)
NULL
ModifiedBy
varchar(64)
NULL
RowVer
rowversion
NOT NULL
7. Completing the dictionary (DBA-F-11)

Tables: one line per new table. Give the meaning in business terms, the grain (what one row stands for), 
natural key, estimated rows at load, rows added per year and how long rows are kept.

Columns: one line per column, in table order. Source is the file, tab and column heading or form field it 
comes from, or "New". Enter the audit columns once under the table name (all).

Code Values: every code and its meaning for each code table and CHECK list.

Derived: each value users will see that is not stored, with its rule.

Not Carried: every source column that does not become a stored column, with the reason.
DBA-STD-04 Rev 5   Data Modeling and Naming   Effective 02/16/2026   Uncontrolled when printed   Page 2

--- page 3 of 3 ---
Pequonnock Precision Components, Inc.   |   Information Technology, Database Services

Assumptions: modeling decisions the business should know about, rules left to the application, open 
items.
8. Review
The lead DBA reviews the package. Once it is signed off, version 1.0 is frozen and changes go through a 
change ticket.
Revision history
Rev
Date
Change
3
05/08/2023
Added effective dating (3.5)
4
09/30/2024
SQL Server 2019 types. rowversion added to audit columns
5
02/16/2026
Package cut from five files to three. Not Carried tab added to DBA-F-11
DBA-STD-04 Rev 5   Data Modeling and Naming   Effective 02/16/2026   Uncontrolled when printed   Page 3
```

## Gage\_Tracking\_Master\_extract.xlsx

[Open the file](inputs/Gage_Tracking_Master_extract.xlsx) · Excel workbook, 99 KB

**Sheet: GAGES**

| Gage ID | Type | Description | Mfr | Model | Serial | Range / Size | Res | Tol | UOM | Owner Dept | Home Loc | Intvl (mo) | Prev Intvl | Intvl Chg | Cal Src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOR-0007 | BOR | Dial bore gage | Mitutoyo | 511-752 | D36304 | .7-1.4 | .0001 | ±.0002 | in | 410 | BPT-TC1-C19 | 6 |   |   | In-house |
| BOR-0017 | BOR | Dial bore gage | Mitutoyo | 511-753 | A3640 | 1.4-2.5 | .0001 | ±.0002 | in | 510 | STR-TC1-B20 | 6 |   |   | In-house |
| BOR-0029 | BOR | Dial bore gage | Mitutoyo | 511-753 | B94670 | 1.4-2.5 | .0001 | ±.0002 | in | 430 | BPT-TC1-D07 | 6 |   |   | In-house |
| BOR-0049 | BOR | Dial bore gage | Mitutoyo | 511-752 | K26905 | .7-1.4 | .0001 | ±.0002 | in | 510 | STR-TC1-E04 | 6 |   |   | In-house |
| BOR-0056 | BOR | Dial bore gage | Mitutoyo | 511-753 | G68982 | 1.4-2.5 | .0001 | ±.0002 | in | 410 | BPT-TC1-E01 | 3 | 6 | 2026-06-23 | In-house |
| BOR-0074 | BOR | Dial bore gage | Mitutoyo | 511-752 | G41661 | .7-1.4 | .0001 | ±.0002 | in | 510 | STR-TC1-B08 | 6 |   |   | In-house |
| BOR-0075 | BOR | Dial bore gage | Fowler | 52-646-220 | 1006 | 2-6 | .0001 | ±.0002 | in | 410 | BPT-TC1-F14 | 6 |   |   | In-house |
| BOR-0081 | BOR | Dial bore gage | Fowler | 52-646-220 | 3822 | 2-6 | .0001 | ±.0002 | in | 410 | BPT-410-BN3 | CBU | 6 | 2025-03-31 | In-house |
| BOR-0086 | BOR | Dial bore gage | Mitutoyo | 511-753 | B31074 | 1.4-2.5 | .0001 | ±.0002 | in | 520 | STR-TC1-A03 | CBU |   |   | In-house |
| BOR-0089 | BOR | Dial bore gage | Mitutoyo | 511-753 | K58360 | 1.4-2.5 | .0001 | ±.0002 | in | 410 | BPT-TC1-E04 | CBU |   |   | In-house |
| BOR-0103 | BOR | Dial bore gage | Fowler | 52-646-220 | 3339 | 2-6 | .0001 | ±.0002 | in | 510 | STR-TC1-F04 | 6 |   |   | In-house |
| BOR-0118 | BOR | Dial bore gage | Fowler | 52-646-220 | 7521 | 2-6 | .0001 | ±.0002 | in | 510 | STR-TC1-A12 | 6 |   |   | In-house |
| BOR-0135 | BOR | Dial bore gage | Mitutoyo | 511-753 | A50969 | 1.4-2.5 | .0001 | ±.0002 | in | 420 | BPT-TC1-C09 | 6 |   |   | In-house |
| BOR-0149 | BOR | Dial bore gage | Mitutoyo | 511-752 | A46356 | .7-1.4 | .0001 | ±.0002 | in | 420 | BPT-TC1-A10 | 6 |   |   | In-house |
| CAL-0012 | CAL | Caliper, digital 12" | Mitu | 500-193-30 | 91489700 | 0-12 | .0005 | ±.0015 | in | 420 | BPT-TC1-C21 | 6 |   |   | In-house |
| CAL-0017 | CAL | Caliper, dial 6" | Starrett | 120A-6 | 6395 | 0-6 | .001 | ±.001 | in | 510 | STR-TC1-F06 | 6 |   |   | In-house |
| CAL-0050 | CAL | Caliper, dial 6" | Starrett | 120A-6 | 2740 | 0-6 | .001 | ±.001 | in | 610 | BPT-TC1-E07 | 6 |   |   | In-house |
| CAL-0054 | CAL | Caliper, dial 6" | Starrett | 120A-6 | 9088 | 0-6 | .001 | ±.001 | in | 510 | STR-TC1-F23 | 6 |   |   | In-house |
| CAL-0081 | CAL | Caliper, dial 6" | Starrett | 120A-6 | 9270 | 0-6 | .001 | ±.001 | in | 420 | BPT-TC1-F16 | 6 |   |   | In-house |
| CAL-0094 | CAL | Caliper, digital 8" | Mitutoyo | 500-197-30 | 43817526 | 0-8 | .0005 | ±.001 | in | 610 | BPT-TC1-F20 | 12 | 6 | 2026-04-07 | In-house |
| CAL-0099 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 66301565 | 0-6 | .0005 | ±.001 | in | 410 | BPT-TC1-F22 | 6 |   |   | In-house |
| CAL-0109 | CAL | Caliper, dial 6" | Starrett | 120A-6 | 2493 | 0-6 | .001 | ±.001 | in | 420 | BPT-TC1-B03 | 6 |   |   | In-house |
| CAL-0133 | CAL | Caliper, dial 6" | Starrett | 120A-6 | 2524 | 0-6 | .001 | ±.001 | in | 430 | BPT-TC1-C08 | 6 |   |   | In-house |
| CAL-0151 | CAL | Caliper, digital 6" | MITUTOYO | 500-196-30 | 66126699 | 0-6 | .0005 | ±.001 | in | 510 | STR-TC1-E06 | 6 |   |   | In-house |
| CAL-0177 | CAL | Caliper, dial 6" | Starrett | 120A-6 | 5772 | 0-6 | .001 | ±.001 | in | 510 | STR-TC1-E13 | 6 |   |   | In-house |
| CAL-0193 | CAL | Caliper, digital 6" | MITUTOYO | 500-196-30 | 47981351 | 0-6 | .0005 | ±.001 | in | 430 | BPT-TC1-C11 | 6 |   |   | In-house |
| CAL-0222 | CAL | Caliper, digital 6" | MITUTOYO | 500-196-30 | 99542742 | 0-6 | .0005 | ±.001 | in | 420 | BPT-TC1-F11 | 6 |   |   | In-house |
| CAL-0237 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 22192013 | 0-6 | .0005 | ±.001 | in | 510 | STR-TC1-B13 | 6 |   |   | In-house |
| CAL-0272 | CAL | Caliper, dial 6" | Starrett | 120A-6 | 5860 | 0-6 | .001 | ±.001 | in | 410 | BPT-TC1-A08 | 9 | 6 | 2026-02-16 | In-house |
| CAL-0277 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 42960478 | 0-6 | .0005 | ±.001 | in | 510 | STR-TC1-A09 | 6 |   |   | In-house |
| CAL-0285 | CAL | Caliper, dial 6" | Starrett | 120A-6 | 1136 | 0-6 | .001 | ±.001 | in | 430 | BPT-TC1-F02 | 6 |   |   | In-house |
| CAL-0288 | CAL | Caliper, digital 12" | Mitutoyo | 500-193-30 | 94602828 | 0-12 | .0005 | ±.0015 | in | 510 | STR-TC1-C22 | 6 |   |   | In-house |
| CAL-0301 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 35933544 | 0-6 | .0005 | ±.001 | in | 420 | BPT-TC1-E13 | 6 |   |   | In-house |
| CAL-0318 | CAL | Caliper, digital 8" | Mitutoyo | 500-197-30 | 75712679 | 0-8 | .0005 | ±.001 | in | 420 | BPT-TC1-B09 | 6 |   |   | In-house |
| CAL-0324 | CAL | Caliper, digital 12" | Mitutoyo | 500-193-30 | 71503334 | 0-12 | .0005 | ±.0015 | in | 430 | BPT-TC1-B11 | 6 |   |   | In-house |
| CAL-0345 | CAL | Caliper, digital 12" | Mitutoyo | 500-193-30 | 10712598 | 0-12 | .0005 | ±.0015 | in | 420 | BPT-TC1-D08 | 6 |   |   | In-house |
| CAL-0367 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 17961347 | 0-6 | .0005 | ±.001 | in | 610 | BPT-TC1-F13 | 6 |   |   | In-house |
| CAL-0392 | CAL | Caliper, digital 12" | Mitu | 500-193-30 | 97718984 | 0-12 | .0005 | ±.0015 | in | 610 | BPT-TC1-E02 | 6 |   |   | In-house |
| CAL-0396 | CAL | Caliper, digital 6" | MITUTOYO | 500-196-30 | 30808514 | 0-6 | .0005 | ±.001 | in | 450 | BPT-TC1-F24 | 3 | 6 | 2026-06-24 | In-house |
| CAL-0406 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 65532547 | 0-6 | .0005 | ±.001 | in | 410 | BPT-TC1-A10 | 6 |   |   | In-house |
| CAL-0421 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 35653333 | 0-6 | .0005 | ±.001 | in | 410 | BPT-TC1-B19 | 6 |   |   | In-house |
| CAL-0430 | CAL | Caliper, digital 8" | Mitutoyo | 500-197-30 | 54980872 | 0-8 | .0005 | ±.001 | in | 450 | BPT-TC1-D10 | 6 |   |   | In-house |
| CAL-0449 | CAL | Caliper, digital 12" | Mitutoyo | 500-193-30 | 86930498 | 0-12 | .0005 | ±.0015 | in | 450 | BPT-TC1-A24 | 6 |   |   | In-house |
| CAL-0450 | CAL | Caliper, dial 6" | STARRETT | 120A-6 | 5022 | 0-6 | .001 | ±.001 | in | 510 | STR-TC1-E07 | 6 |   |   | In-house |
| CAL-0455 | CAL | Caliper, digital 12" | Mitutoyo | 500-193-30 | 99492708 | 0-12 | .0005 | ±.0015 | in | 510 | STR-TC1-B07 | 6 |   |   | In-house |
| CAL-0478 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 29161378 | 0-6 | .0005 | ±.001 | in | 520 | STR-TC1-E02 | 6 |   |   | In-house |
| CAL-0491 | CAL | Caliper, digital 8" | Mitutoyo | 500-197-30 | 81533821 | 0-8 | .0005 | ±.001 | in | 430 | BPT-TC1-B06 | 6 |   |   | In-house |
| CAL-0500 | CAL | Caliper, digital 12" | Mitu | 500-193-30 | 94100137 | 0-12 | .0005 | ±.0015 | in | 430 | BPT-TC1-F13 | 6 |   |   | In-house |
| CAL-0534 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 87635000 | 0-6 | .0005 | ±.001 | in | 520 | STR-TC1-F05 | 6 |   |   | In-house |
| CAL-0548 | CAL | Caliper, digital 12" | Mitutoyo | 500-193-30 | 54137871 | 0-12 | .0005 | ±.0015 | in | 420 | BPT-TC1-C05 | 6 |   |   | In-house |
| CAL-0551 | CAL | Caliper, digital 6" | Mitutoyo | 500-196-30 | 29341489 | 0-6 | .0005 | ±.001 | in | 410 | BPT-TC1-A03 | 6 |   |   | In-house |
| CAL-0592 | CAL | Caliper, digital 12" | MITUTOYO | 500-193-30 | 94580545 | 0-12 | .0005 | ±.0015 | in | 520 | STR-TC1-E10 | 6 |   |   | In-house |
| DEP-0022 | DEP | Depth mic, 6 rod | Starrett | 440Z-6RL | 7241 | 0-6 | .001 | ±.001 | in | 430 | BPT-TC1-F15 | 12 |   |   | In-house |
| DEP-0031 | DEP | Depth mic, 3 rod | Starrett | 440Z-3RL | 258 | 0-3 | .001 | ±.001 | in | 420 | BPT-TC1-E08 | 12 |   |   | In-house |
| DEP-0044 | DEP | Depth mic, 6 rod | Starrett | 440Z-6RL | 2598 | 0-6 | .001 | ±.001 | in | 510 | STR-TC1-F23 | 12 |   |   | In-house |
| DEP-0055 | DEP | Depth mic, 3 rod | STARRETT | 440Z-3RL | 2977 | 0-3 | .001 | ±.001 | in | 520 | STR-TC1-E23 | 18 | 12 | 2026-10-30 | In-house |
| DEP-0058 | DEP | Depth mic, 6 rod | Starrett | 440Z-6RL | 7276 | 0-6 | .001 | ±.001 | in | 410 | BPT-410-BN3 | 12 |   |   | In-house |
| HTG-0006 | HTG | Height gage, digital 12" | Mitutoyo | 570-312 | 30377881 | 0-12 | .0005 | ±.0015 | in | 520 | STR-TC1-F07 | 12 |   |   | In-house |
| HTG-0007 | HTG | Height gage, dial 24" | Fowler | 54-106-024 | 700 | 0-24 | .001 | ±.002 | in | 520 | STR-TC1-A12 | 12 |   |   | In-house |

… (191 more rows and more columns in the original file)

**Sheet: STANDARDS**

| Std ID | Description | Mfr | Model | Serial | Range | Class / Accy | UOM | Dept | Home Loc | Intvl (mo) | Lab | Cert No | Last Cal | Next Due | Acq Dt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| STD-0001 | Gage block set, 81 pc | Mitutoyo | 516-901-26 | 912044 | .050-4 | gr 0 | in | 640 | BPT-640-LAB | 12 | LSD | LS-2026-0425 | 2026-03-10 | 2027-03-31 | 2017-06-22 |
| STD-0003 | Gage block set, 36 pc | Mitutoyo | 516-903-26 | 906117 | .050-4 | gr 0 | in | 640 | BPT-640-LAB | 12 | LSD | LS-2026-0358 | 2026-05-14 | 2027-05-31 | 2012-07-25 |
| STD-0004 | Gage block set, metric 88 pc | Mitutoyo | 516-942-10 | 914520 | 1.0005-100 | gr 0 | mm | 640 | BPT-640-LAB | 12 | LSD | LS-2026-0919 | 2026-03-10 | 2027-03-31 | 2009-10-16 |
| STD-0005 | Long gage blocks, 5-20 | Starrett | RC8 | 4417 | 5-20 | gr 0 | in | 640 | BPT-640-LAB | 24 | LSD | LS-2025-0740 | 2025-09-16 | 2027-09-30 | 2008-06-17 |
| STD-0006 | Thread measuring wires, 60 deg set | Meyer Gage | UN set | TW-208 | 6-80 TPI | ±.00002 | in | 640 | BPT-640-LAB | 24 | LSD | LS-2025-0937 | 2025-09-16 | 2027-09-30 | 2006-08-08 |
| STD-0007 | Master setting rings, 12 pc | Vermont Gage | Class XX | none | .500-6 | XX | in | 640 | BPT-640-LAB | 24 | LSD | LS-2026-0554 | 2026-02-05 | 2028-02-29 | 2006-03-20 |
| STD-0008 | Supermicrometer | Pratt &amp; Whitney | C | SM-1183 | 0-10 | ±.00002 | in | 640 | BPT-640-LAB | 12 | NMS | NM26-2498 | 2026-08-20 | 2027-08-31 | 2016-08-05 |
| STD-0009 | Master cylinders, set | Vermont Gage | Class XXX | R2209 | .125-1 | XXX | in | 640 | BPT-640-LAB | 24 | LSD | LS-2026-0216 | 2026-02-05 | 2028-02-29 | 2018-01-26 |
| STD-0010 | Optical flat, 2" | Mitutoyo | 158-118 | 3106 | 2 dia | .1 micron | in | 640 | BPT-640-LAB | 36 | LSD | LS-2025-0940 | 2025-04-08 | 2028-04-30 | 2017-06-27 |
| STD-0011 | Optical parallels, 0-1 set | Mitutoyo | 157-903 | 2874 | 0-1 | .1 micron | in | 640 | BPT-640-LAB | 36 | LSD | LS-2025-0567 | 2025-04-08 | 2028-04-30 | 2012-11-28 |
| STD-0012 | Cylindrical square | Starrett | none | C118 | 12 | .0001 | in | 640 | BPT-640-LAB | 24 | NMS | NM25-1355 | 2025-10-21 | 2027-10-31 | 2018-08-24 |
| STD-0014 | Indicator calibrator | Mitutoyo | 170-102-12 | 50218 | 0-1 | ±.00002 | in | 640 | BPT-640-LAB | 12 | NMS | NM26-9919 | 2026-08-20 | 2027-08-31 | 2015-02-27 |

… (more columns in the original file)

**Sheet: CAL LOG**

| Cal Rec # | Gage ID | Cal Date | Cal By | As Found | As Left | Std 1 | Std 2 | Std 3 | Lab Cert No | PO No | Cost | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C24-0025 | MIC-0365 | 2024-01-02 | TH | IN | IN | STD-0003 | STD-0011 |   |   |   |   |   |
| C24-0026 | MIC-0379 | 2024-01-02 | TH | IN | IN | STD-0003 | STD-0011 |   |   |   |   |   |
| C24-0027 | MIC-0528 | 2024-01-02 | JM | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0028 | PRG-0057 | 2024-01-02 | QGC | IN | IN |   |   |   | Q2401346 | P243536 | 62 |   |
| C24-0042 | TRG-0156 | 2024-01-03 | BGC | IN | IN |   |   |   | BG-28537 | P243245 | 87 |   |
| C24-0056 | HTG-0006 | 2024-01-04 | TH | IN | IN | STD-0005 |   |   |   |   |   |   |
| C24-0061 | PLG-0427 | 2024-01-04 | JM | IN | IN | STD-0008 | STD-0009 |   |   |   |   |   |
| C24-0062 | PRG-0096 | 2024-01-04 | QGC | IN | IN |   |   |   | Q2401469 | P243536 | 63 |   |
| C24-0121 | CAL-0109 | 2024-01-08 | JM | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0128 | CAL-0421 | 2024-01-08 | JM | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0129 | DEP-0031 | 2024-01-08 | JM | IN | IN | STD-0001 | STD-0010 |   |   |   |   |   |
| C24-0130 | PLG-0042 | 2024-01-08 | TH | IN | IN | STD-0008 | STD-0009 |   |   |   |   |   |
| C24-0131 | PLG-0109 | 2024-01-08 | JM | IN | IN | STD-0008 | STD-0009 |   |   |   |   |   |
| C24-0132 | TPG-0621 | 2024-01-08 | TH | IN | IN | STD-0006 | STD-0008 | STD-0009 |   |   |   |   |
| C24-0133 | TRG-0147 | 2024-01-08 | BGC | IN | IN |   |   |   | BG-28557 | P241806 | 73 |   |
| C24-0136 | MIC-0432 | 2024-01-09 | BO | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0152 | TPG-0656 | 2024-01-10 | TH | IN | IN | STD-0006 | STD-0008 | STD-0009 |   |   |   |   |
| C24-0191 | PLG-0047 | 2024-01-12 | TH | IN | IN | STD-0008 | STD-0009 |   |   |   |   |   |
| C24-0246 | CAL-0430 | 2024-01-15 | BO | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0247 | IND-0329 | 2024-01-15 | JM | IN | IN | STD-0014 |   |   |   |   |   |   |
| C24-0248 | PIN-0010 | 2024-01-15 | JM | IN | IN | STD-0008 | STD-0009 |   |   |   |   |   |
| C24-0249 | TRG-0066 | 2024-01-15 | BGC | IN | IN |   |   |   | BG-23023 | P244660 | 83 |   |
| C24-0250 | TRQ-0061 | 2024-01-15 | NVT | IN | IN |   |   |   | 769407 | P248493 | 73 |   |
| C24-0251 | TRQ-0071 | 2024-01-15 | NVT | IN | IN |   |   |   | 712718 | P248493 | 62 |   |
| C24-0269 | BOR-0075 | 2024-01-17 | TH | IN | IN | STD-0007 |   |   |   |   |   |   |
| C24-0294 | PRG-0077 | 2024-01-18 | QGC | IN | IN |   |   |   | Q2401617 | P241997 | 62 |   |
| C24-0305 | TPG-0362 | 2024-01-19 | JM | IN | IN | STD-0006 | STD-0008 | STD-0009 |   |   |   |   |
| C24-0359 | CAL-0367 | 2024-01-22 | JM | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0360 | CAL-0491 | 2024-01-22 | TH | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0372 | BOR-0103 | 2024-01-23 | BO | IN | IN | STD-0007 |   |   |   |   |   |   |
| C24-0373 | PLG-0447 | 2024-01-23 | BO | IN | IN | STD-0008 | STD-0009 |   |   |   |   |   |
| C24-0394 | BOR-0017 | 2024-01-24 | TH | IN | IN | STD-0007 |   |   |   |   |   |   |
| C24-0405 | CAL-0406 | 2024-01-25 | JM | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0406 | IND-0100 | 2024-01-25 | JM | IN | IN | STD-0014 |   |   |   |   |   |   |
| C24-0419 | HTG-0022 | 2024-01-26 | BO | IN | IN | STD-0005 |   |   |   |   |   |   |
| C24-0420 | IND-0369 | 2024-01-26 | JM | IN | IN | STD-0014 |   |   |   |   |   |   |
| C24-0425 | SRF-0023 | 2024-01-26 | QGC | IN | IN |   |   |   | Q2401956 | P241302 | 338 |   |
| C24-0467 | IND-0293 | 2024-01-29 | JM | IN | IN | STD-0014 |   |   |   |   |   |   |
| C24-0492 | CAL-0324 | 2024-01-30 | TH | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0493 | TRQ-0036 | 2024-01-30 | NVT | IN | IN |   |   |   | 782234 | P245128 | 62 |   |
| C24-0540 | CAL-0301 | 2024-02-02 | TH | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0541 | MIC-0059 | 2024-02-02 | BO | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0635 | CAL-0478 | 2024-02-08 | JM | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0636 | TPG-0695 | 2024-02-08 | TH | IN | IN | STD-0006 | STD-0008 | STD-0009 |   |   |   |   |
| C24-0710 | STD-0007 | 2024-02-12 | LSD | IN | IN |   |   |   | LS-2024-0532 | P248021 | 251 |   |
| C24-0711 | TRQ-0025 | 2024-02-12 | NVT | IN | IN |   |   |   | 735054 | P248109 | 63 |   |
| C24-0724 | PIN-0007 | 2024-02-13 | JM | IN | IN | STD-0008 | STD-0009 |   |   |   |   |   |
| C24-0727 | TRG-0083 | 2024-02-13 | BGC | IN | IN |   |   |   | BG-29939 | P248889 | 83 |   |
| C24-0777 | STD-0009 | 2024-02-16 | LSD | IN | IN |   |   |   | LS-2024-0675 | P248021 | 435 |   |
| C24-0826 | BOR-0056 | 2024-02-19 | JM | IN | IN | STD-0007 |   |   |   |   |   |   |
| C24-0829 | CAL-0285 | 2024-02-19 | BO | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0830 | CAL-0288 | 2024-02-19 | JM | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0831 | CAL-0396 | 2024-02-19 | TH | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0832 | TRQ-0051 | 2024-02-19 | NVT | IN | IN |   |   |   | 758092 | P247699 | 64 |   |
| C24-0863 | CAL-0592 | 2024-02-21 | JM | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0864 | MIC-0048 | 2024-02-21 | JM | IN | IN | STD-0003 | STD-0011 |   |   |   |   |   |
| C24-0865 | TRQ-0087 | 2024-02-21 | NVT | IN | IN |   |   |   | 799139 | P247699 | 65 |   |
| C24-0896 | CAL-0222 | 2024-02-23 | BO | IN | IN | STD-0003 |   |   |   |   |   |   |
| C24-0897 | CAL-0534 | 2024-02-23 | BO | IN | IN | STD-0003 |   |   |   |   |   |   |

… (886 more rows in the original file)

**Sheet: OOT LOG**

| OOT No | Opened | Gage ID | Cal Rec # | Found | Last Good Cal | Jobs Affected (disp) | QE | Closed | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| OOT-25-002 | 2025-01-08 | IND-0329 | C25-0131 | hysteresis .001 | 2024-01-15 | J240176 (RJ), J240325 (NI), J240717 (RI), J240813 (NI), J241245 (CN) | S Wilson | 2025-02-03 |   |
| OOT-25-005 | 2025-01-27 | MIC-0059 | C25-0451 | +.0002 all points | 2024-02-02 | J240217 (NI), J240663 (RI), J240937 (RJ), J241128 (RI), J241262 (NI) | S Wilson | 2025-01-31 |   |
| OOT-25-016 | 2025-03-25 | MIC-0321 | C25-1417 | +.0002 all points | 2024-04-01 | J240521 (NI), J240914 (NI), J241089 (RI), J241108 (NI), J250354 (NI) | S Wilson | 2025-04-14 |   |
| OOT-25-024 | 2025-05-05 | CAL-0094 | C25-2122 | -.002 ID jaws | 2024-11-11 | none | S Wilson | 2025-05-27 | in drawer since last cal, no use |
| OOT-25-039 | 2025-07-23 | TRQ-0074 | C25-3478 | -6.2% at 60% scale | 2025-01-27 | J250761 (RI) | S Wilson | 2025-08-05 |   |
| OOT-25-051 | 2025-09-25 | MIC-0252 | C25-4549 | +.0002 all points | 2024-10-16 | J241108 (NI), J250325 (RI), J250346 (RI), J250533 (RI), J250765 (NI) | S Wilson | 2025-10-16 |   |
| OOT-26-002 | 2026-01-08 | MIC-0059 | C26-0129 | +.0003 at top of range | 2025-01-27 | J250678 (NI), J250830 (RI), J251164 (NI) | S Wilson | 2026-01-14 |   |
| OOT-26-016 | 2026-03-25 | BOR-0086 | C26-1457 | -.0003 at mid | 2026-03-05 | J260310 (RI), J260381 (NI), J260386 (RI) | R McDonald | 2026-04-09 |   |
| OOT-26-018 | 2026-04-06 | TRG-0106 | C26-1630 | GO PD open .0003 | 2025-04-07 | none | S Wilson | 2026-04-20 | in drawer since last cal, no use |
| OOT-26-026 | 2026-05-18 | IND-0270 | C26-2363 | +.0015 at 2nd rev | 2025-06-02 | J250630 (NI), J260159 (RI) | R McDonald | 2026-05-22 |   |
| OOT-26-030 | 2026-06-09 | IND-0091 | C26-2781 | hysteresis .001 | 2025-06-16 | J250677 (NI), J250827 (RI), J260352 (NI), J260430 (NI), J260516 (RI) | S Wilson | 2026-07-06 |   |
| OOT-26-033 | 2026-06-23 | T-0268 | C26-3036 | hysteresis .001 | 2025-07-11 | J250839 (NI), J260232 (RI) | S Wilson | 2026-07-17 |   |
| OOT-26-034 | 2026-06-26 | TRG-0162 | C26-3099 | GO PD open .0003 | 2025-07-01 | none | S Wilson | 2026-07-21 | in drawer since last cal, no use |
| OOT-26-036 | 2026-07-06 | T-0477 | C26-3276 | +.002 w/ 3" rod | 2025-07-15 | J260322 (NI), J260528 (NI) | R McDonald | 2026-07-24 |   |
| OOT-26-043 | 2026-08-14 | IND-0050 | C26-3950 | hysteresis .001 | 2025-09-02 | J250909 (RI), J260349 (NI), J260357 (RJ), J260712 (NI) | S Wilson | 2026-09-08 |   |
| OOT-26-045 | 2026-08-26 | PRG-0138 | C26-4149 | +2 psi at mid scale | 2025-09-08 | J250915 (RI), J251055 (RI), J260329 (RI), J260614 (RI) | S Wilson | 2026-09-04 |   |
| OOT-26-055 | 2026-10-16 | PRG-0056 | C26-5063 | -1.6% FS | 2025-10-27 | J251144 (RI), J251283 (RI), J260782 (RI) | S Wilson | 2026-10-23 |   |
| OOT-26-056 | 2026-10-21 | MIC-0397 | C26-5147 | +.0003 at top of range | 2025-10-30 | J251223 (NI) | S Wilson | 2026-11-04 |   |
| OOT-26-061 | 2026-11-17 | MIC-0142 | C26-5615 | +.0002 from .605 up | 2025-11-19 | J260418 (NI), J260733 (RI), J260926 (RI), J261011, J261027 | S Wilson |   | waiting on parts pull for last 2 |
| OOT-26-062 | 2026-11-19 | BOR-0103 | C26-5661 | -.0003 at mid | 2026-06-08 | J260641 (NI), J260742 (NI), J261023 | S Wilson |   |   |

**Sheet: CRIB LOG**

| Gage ID | Out Date/Time | Out Badge | Job No | In Date/Time | In Badge | Cond |
|---|---|---|---|---|---|---|
| TRQ-0074 | 2026-10-01 06:12 | 21339 | J260929 | 2026-10-05 06:25 | 21339 | OK |
| CAL-0012 | 2026-10-01 06:12 | 20514 | J261064 | 2026-10-02 06:33 | 20514 | OK |
| MIC-0365 | 2026-10-01 06:40 | 20148 | J260961 | 2026-10-01 08:28 | 20148 | OK |
| IND-0284 | 2026-10-01 08:05 | 21788 | J261012 | 2026-10-01 09:25 | 21788 | OK |
| MIC-0465 | 2026-10-01 09:20 | 21416 |   | 2026-10-01 15:53 | 21416 | OK |
| DEP-0055 | 2026-10-01 10:40 | 21864 | J261042 | 2026-10-06 11:03 | 21751 | OK |
| TPG-0736 | 2026-10-01 12:33 | 21263 | J261012 | 2026-10-01 21:10 | 21263 | OK |
| BOR-0149 | 2026-10-01 14:02 | 21609 | J260932 | 2026-10-01 17:31 | 21609 | OK |
| IND-0136 | 2026-10-01 15:00 | 20450 | J260945 | 2026-10-01 22:51 | 20450 | OK |
| CAL-0491 | 2026-10-01 15:07 | 21806 |   | 2026-10-05 15:26 | 21806 | OK |
| MIC-0138 | 2026-10-01 15:20 | 20902 | J261089 | 2026-10-02 15:02 | 20902 | OK |
| TPG-0742 | 2026-10-01 15:31 | 21249 | J260961 | 2026-10-02 16:01 | 21249 | OK |
| IND-0055 | 2026-10-01 15:48 | 21469 | J261030 | 2026-10-06 15:11 | 21469 | OK |
| MIC-0204 | 2026-10-01 15:48 | 21644 | J260910 | 2026-10-01 22:56 | 21644 | OK |
| T-0404 | 2026-10-02 06:13 | 20531 | J260929 | 2026-10-02 09:09 | 20531 | OK |
| IND-0078 | 2026-10-02 06:21 | 21469 |   | 2026-10-02 14:41 | 21469 | OK |
| MIC-0157 | 2026-10-02 06:24 | 21751 |   | 2026-10-05 06:48 | 21751 | OK |
| MIC-0029 | 2026-10-02 07:33 | 21339 | J261036 | 2026-10-05 07:33 | 21339 | OK |
| BOR-0103 | 2026-10-02 08:39 | 21628 | J261074 | 2026-10-07 08:24 | 21628 | OK |
| MIC-0033 | 2026-10-02 10:20 | 20291 | J261030 | 2026-10-02 12:59 | 20291 | OK |
| TPG-0360 | 2026-10-02 12:46 | 21802 | J261023 | 2026-10-02 16:31 | 21802 | OK |
| IND-0026 | 2026-10-02 13:04 | 20291 | J261023 | 2026-10-02 18:31 | 20291 | OK |
| T-0404 | 2026-10-02 14:15 | 20613 | J260945 | 2026-10-05 13:40 | 20613 | OK |
| PIN-0010 | 2026-10-02 15:04 | 21802 | J261041 | 2026-10-05 14:39 | 21802 | OK |
| MIC-0337 | 2026-10-02 15:06 | 21967 | J260903 | 2026-10-02 22:35 | 21967 | OK |
| MIC-0139 | 2026-10-02 15:29 | 21206 | J261055 | 2026-10-02 17:14 | 21206 | OK |
| PLG-0336 | 2026-10-02 15:57 | 21088 | J260929 | 2026-10-02 18:09 | 21088 | OK |
| MIC-0436 | 2026-10-02 16:11 | 20933 | J261009 | 2026-10-02 17:40 | 21088 | OK |
| PIN-0004 | 2026-10-02 16:50 | 20587 |   | 2026-10-05 08:48 | 20587 | OK |
| MIC-0321 | 2026-10-05 06:48 | 21968 |   | 2026-10-05 14:01 | 21968 | OK |
| MIC-0033 | 2026-10-05 08:13 | 21088 | J261043 | 2026-10-08 08:35 | 21088 | OK |
| CAL-0455 | 2026-10-05 09:16 | 20655 | J261043 | 2026-10-05 16:33 | 20655 | OK |
| IND-0193 | 2026-10-05 13:03 | 20450 | J261074 | 2026-10-05 21:23 | 20933 | OK |
| IND-0091 | 2026-10-05 14:13 | 21802 | J261084 | 2026-10-05 15:46 | 21802 | OK |
| TPG-0189 | 2026-10-05 14:56 | 20902 |   | 2026-10-05 16:17 | 20902 | OK |
| T-0228 | 2026-10-05 15:01 | 20396 | J261054 | 2026-10-06 15:13 | 20396 | OK |
| IND-0199 | 2026-10-05 16:49 | 21609 | J261030 | 2026-10-06 08:26 | 21206 | OK |
| IND-0225 | 2026-10-06 06:15 | 20902 | J261010 | 2026-10-07 06:32 | 20902 | OK |
| IND-0329 | 2026-10-06 07:30 | 21164 | J261031 | 2026-10-06 08:36 | 21164 | OK |
| BOR-0075 | 2026-10-06 09:46 | 20531 | J261057 | 2026-10-06 17:53 | 21359 | OK |
| MIC-0397 | 2026-10-06 12:17 | 21278 | J261001 | 2026-10-06 20:57 | 21278 | OK |
| MIC-0337 | 2026-10-06 13:11 | 21339 |   | 2026-10-08 12:33 | 21339 | OK |
| MIC-0204 | 2026-10-06 13:45 | 20613 | J260903 | 2026-10-06 21:38 | 20837 | OK |
| CAL-0012 | 2026-10-06 13:45 | 21751 | J261008 | 2026-10-06 14:23 | 21751 | OK |
| TPG-0736 | 2026-10-06 14:13 | 20587 | J261054 | 2026-10-06 21:39 | 20587 | OK |
| CAL-0500 | 2026-10-06 15:03 | 21967 | J261012 | 2026-10-06 17:16 | 21967 | OK |
| TRQ-0087 | 2026-10-06 15:40 | 21864 | J261041 | 2026-10-12 15:56 | 21864 | OK |
| TRG-0130 | 2026-10-06 15:41 | 21964 | J261031 | 2026-10-07 15:43 | 21964 | OK |
| CAL-0012 | 2026-10-07 06:20 | 21366 | J261043 | 2026-10-07 12:51 | 21366 | OK |
| MIC-0552 | 2026-10-07 06:28 | 21770 | J260955 | 2026-10-07 13:54 | 21770 | OK |
| IND-0026 | 2026-10-07 06:47 | 21206 | J261042 | 2026-10-07 14:49 | 21206 | OK |
| MIC-0139 | 2026-10-07 06:53 | 20531 | J261074 | 2026-10-07 10:16 | 20531 | OK |
| MIC-0365 | 2026-10-07 08:21 | 20237 |   | 2026-10-12 08:28 | 21278 | OK |
| MIC-0157 | 2026-10-07 08:37 | 21403 | J261031 | 2026-10-12 08:14 | 21403 | OK |
| CAL-0500 | 2026-10-07 08:39 | 21788 | J261036 | 2026-10-07 12:06 | 21788 | OK |
| PLG-0263 | 2026-10-07 09:03 | 20751 | J260945 | 2026-10-07 12:34 | 20157 | OK |
| TPG-0736 | 2026-10-07 12:54 | 20227 | J261043 | 2026-10-07 20:42 | 20227 | OK |
| CAL-0421 | 2026-10-07 13:35 | 20751 | J260908 | 2026-10-07 19:58 | 20751 | OK |
| DEP-0031 | 2026-10-07 14:27 | 20473 | J261064 | 2026-10-07 20:46 | 20473 | OK |

… (427 more rows in the original file)

**Sheet: LISTS**

| TYPES |   |   |   |   |   |
|---|---|---|---|---|---|
| Type | Name | Default Intvl (mo) | Procedure | Usual Cal Src |   |
| MIC | Micrometer, outside | 12 | CP-02 | In-house |   |
| CAL | Caliper, dial/digital | 6 | CP-03 | In-house |   |
| IND | Indicator, dial/test | 12 | CP-04 | In-house |   |
| HTG | Height gage | 12 | CP-05 | In-house |   |
| BOR | Bore gage | 6 | CP-06 | In-house |   |
| DEP | Micrometer, depth | 12 | CP-07 | In-house |   |
| PLG | Plug gage, plain GO/NOGO | 12 | CP-08 | In-house |   |
| TPG | Plug gage, thread GO/NOGO | 12 | CP-09 | In-house |   |
| TRG | Ring gage, thread GO/NOGO | 12 |   | NMS |   |
| TRQ | Torque wrench | 6 |   | NVT |   |
| PRG | Pressure gauge | 12 |   | QGC |   |
| PIN | Pin gage set | 12 | CP-08 | In-house |   |
| SRF | Surface plate | 36 |   | QGC |   |
| SCL | Scale / rule | REF |   |   |   |
| STD | Reference standard | 12 |   | LSD |   |
| STATUS |   |   |   |   |   |
| Status | Meaning | OK to issue? |   |   |   |
| ACT | Active, OK to use | Y |   |   |   |
| LTD | Limited use, restriction on sticker | Y |   |   |   |
| LAB | In the lab for cal | N |   |   |   |
| OUT | Out at outside lab | N |   |   |   |
| HOLD | Do not use, waiting on lab or QE | N |   |   |   |
| LOST | Not found | N |   |   |   |
| RET | Retired / scrapped | N |   |   |   |
| INTVL COLUMN |   |   |   |   |   |
| Entry | Meaning |   |   |   |   |
| (number) | On a recall interval, months |   |   |   |   |
| CBU | Calibrate before use, no recall date |   |   |   |   |
| REF | Reference only, no cal required |   |   |   |   |
| OUTSIDE LABS |   |   |   |   |   |
| Abbr | Name | Vendor No | 17025 Cert No | Cert Expires | Does |
| NMS | Nutmeg Metrology Services | V10482 | 3127.01 | 2027-06-30 | thread rings, dimensional |
| BGC | Bridgeport Gage &amp; Calibration (now NMS, 7/2025) | V10482 | 3127.01 | 2027-06-30 | see NMS |
| NVT | Naugatuck Valley Torque | V11907 | 4460.02 | 2027-02-28 | torque |
| QGC | Quinnipiac Gauge &amp; Controls | V10733 | 2918.01 | 2028-01-31 | pressure, surface plates on site |
| LSD | Long Sound Dimensional Laboratory | V12251 | 1874.03 | 2027-09-30 | our standards |
| TECHS |   |   |   |   |   |
| Initials | Name | Badge |   |   |   |
| TH | Tammy Hernandez | 20417 |   |   |   |
| JM | Joe Mendez | 20533 |   |   |   |
| BO | Bonnie Ortiz | 20108 |   |   |   |
| RETURN COND |   |   |   |   |   |
| Cond | Meaning |   |   |   |   |
| OK | Returned OK |   |   |   |   |
| DRP | Dropped, send to lab |   |   |   |   |
| DMG | Damaged, send to lab |   |   |   |   |
| OOT DISP |   |   |   |   |   |
| Disp | Meaning |   |   |   |   |
| NI | No impact |   |   |   |   |
| RI | Reinspected, accepted |   |   |   |   |
| RJ | Reinspected, rejected (NCR written) |   |   |   |   |
| CN | Customer notified |   |   |   |   |

## Gage\_Walkthrough\_Notes\_2026-12-09.docx

[Open the file](inputs/Gage_Walkthrough_Notes_2026-12-09.docx) · Word document, 39 KB

**Gage tracking: walkthrough notes**

Wed 12/9/2026, 1:00-2:40, metrology lab then tool crib. REQ-48213.  
Bonnie Ortiz (metrology supervisor), Tammy Hernandez, Joe Mendez (cal techs), Logan Turner (tool crib lead), Richard McDonald (quality systems), Steven Wilson (quality engineer). Notes by Gary Nguyen, Business Applications. Bonnie and Richard read these and sent corrections, which are in.

#### Gages

- Everything with a gage ID is tracked: 3,812 of them across Bridgeport and Stratford. The ID is etched on the gage, never changes and is never reused, even after a gage is scrapped. New IDs are type prefix + 4 digits. Old T- tags stay as they are, the type is in its own column. No acquisition date exists for the T- tags.

- A GO/NOGO plug or ring is one gage with one ID. A pin set or block set is also one ID.

- Serial numbers are not unique. Two makers can have the same one, and some gages have none.

- Bonnie wants to pick the maker from a list. People have typed Mitutoyo three ways. Same for type, she adds one or two types a year. Each type has a name, a default interval and usually one procedure (CP-xx).

- Range: crib gets asked "do you have a 2-3 mic" so low and high have to be searchable numbers with a unit. Thread gages go by size (1/4-28 UNF-3B), plain plugs by the two diameters, plates by footprint, so those need the size as text.

- The Tol column on the sheet is just what is printed on the label. The tolerance that decides pass or fail is per test point, on the MF-114.

- Each gage has one owning department and one home location. Dept numbers and Home Loc codes on the sheet are the same ones already in PlantOps. Only today's owner and location matter.

- Status: only the current status and the date it changed. The list is on the LISTS tab. "Who has it" comes off the crib log, not the status.

- LTD gages carry a restriction that prints on the sticker. Today it sits in Notes as "LTD: ...". It needs its own field, and an LTD gage must have one.

#### Intervals

- A gage starts on its type's default interval and Bonnie can change it for that one gage, for example stretching it after three good cals. Auditors ask what interval a gage was on at a given date, who approved the change and why. The sheet only keeps the last change and not who or why.

- Besides a number of months there is CBU (calibrate before use, no recall date) and REF (reference only, never calibrated). A gage can move between these and a number, so the history has to cover that too.

- First interval starts on the acquisition date. For T- tags use 1/1/2019, when the log begins.

- Next due = last cal date + the current interval in months, then out to the last day of that month. Retired and lost gages have no due date.

#### Calibrations

- Each cal gets a record number, C + year + sequence. About 6,400 a year. 41,600 in the full log back to January 2019, all to be loaded.

- A cal is done either by one of our techs or by an outside lab. Never both. About 5,200 of the 6,400 are in house.

- In house is written up on form MF-114: test points, as found, as left, temp and humidity, procedure and rev used, who reviewed it and when. About 6 test points each. These are on paper, so everything before go-live has the result on the CAL LOG line but no readings, no temp/RH, no procedure rev and no reviewer. If nothing was adjusted the as-left column on the form is blank.

- Outside: we keep the lab's cert number, the PO number and what they charged for that gage. We do not key their readings.

- As found and as left are each IN or OUT for the whole gage. OUT as left means it is coming out of service.

- Standards (STD- numbers) are gages to us. Same ID scheme, same log, same recall, they just go to the outside labs. The STANDARDS tab is only separate so Bonnie can print it. What is different is that they get used to calibrate other gages. A cal uses one to three today. Richard has seen four, so no fixed limit.

- If a standard comes back bad we need every gage it was used on since its last good cal. Takes Tammy two days now.

- The standard has to be in cal on the day it is used. Screen will check that.

- Outside labs are ordinary suppliers in PlantOps. For labs only we also track the 17025 cert number and expiry. Four labs today. BGC changed its name to NMS in July 2025, same vendor number.

#### Out of tolerance (OOT)

- Every as-found OUT gets one OOT notice, never more than one per cal. Around 70 a year. Load from January 2024.

- Steven looks up the jobs the gage was used on since its last good cal and gives each job its own disposition (NI, RI, RJ, CN). Usually 3 or 4 jobs, sometimes none. A job can show up on more than one OOT. Disposition is blank until he has decided. He wants the date he decided as well, the sheet does not have it.

- One quality engineer owns each notice. It closes when every job is dispositioned.

#### Crib

- Scan gage, scan badge, scan job traveler. The return is scanned too and the person returning it is not always the one who took it. About 48,000 checkouts a year. Load 2025 on, about 92,000.

- No job number when it goes out for setup or to the lab.

- A gage can only be out to one person at a time.

- Return condition is OK, DRP or DMG. Logan is sure that list will not change.

#### What people need to get out of it

- Due in the next 30/60 days and overdue, by department (Bonnie, weekly)

- Where a gage is right now and who has it (Logan, all day)

- Full history of one gage: cals, readings, intervals, OOTs (Richard, audits)

- Everything calibrated with a given standard between two dates

- Jobs a gage was checked out to between two dates (Steven)

- Spend by outside lab per quarter (Bonnie)

#### Keeping it

Users never delete anything. Gage, interval, cal and OOT records are kept for the life of the gage plus 10 years, crib checkouts for 7 years after return.

#### Not in this phase

Purchasing and shipping of gages to labs (stays in the PO system, we only hold the PO number). Scans of lab certs (document system, filed by cert number). Gage R&R studies. Loading the data and the screens are mine, after the tables exist.

## MF-114\_completed\_examples.pdf

[Open the file](inputs/MF-114_completed_examples.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
GAGE CALIBRATION RECORD
Pequonnock Precision Components, Inc.   Metrology Lab
Form MF-114  Rev J
In-house calibrations only
RECORD NO.
C26-5615
GAGE ID
MIC-0142
DATE CALIBRATED
11/17/2026
SERIAL NO.
71240883
DESCRIPTION
OD mic, digital, Mitutoyo 293-340-30
RANGE / SIZE
0-1
READINGS IN
in
PROCEDURE
CP-02
PROC. REV
F
TEMP (F)
68.3
RH (%)
41
OWNER DEPT
420
STANDARDS USED
STD ID
STD-0003
DESCRIPTION
Gage block set, 36 pc
CAL DUE
05/31/2027
STD ID
STD-0011
DESCRIPTION
Optical parallels, 0-1 set
CAL DUE
04/30/2028
TEST POINTS
PT
CHARACTERISTIC
NOMINAL
TOL -
TOL +
AS FOUND
AS LEFT
P/F
1
Outside dia
.0000
.0001
.0001
.0000
.0000
P
2
Outside dia
.2100
.0001
.0001
.2100
.2100
P
3
Outside dia
.4200
.0001
.0001
.4201
.4200
P
4
Outside dia
.6050
.0001
.0001
.6052
.6050
F
5
Outside dia
.8150
.0001
.0001
.8152
.8151
F
6
Outside dia
1.0000
.0001
.0001
1.0002
1.0001
F
Leave AS LEFT blank if no adjustment was made.  P/F is the as-found reading against nominal and tolerance.
AS FOUND (whole gage)
OUT
AS LEFT (whole gage)
IN
OOT NOTICE NO. (if as found is OUT)
OOT-26-061
REMARKS
Cleaned anvils, adj to zero, rechecked all points. Faces flat & parallel.
CALIBRATED BY
Joe Mendez
BADGE
20533
REVIEWED BY
Bonnie Ortiz
REVIEW DATE
11/18/2026

--- page 2 of 2 ---
GAGE CALIBRATION RECORD
Pequonnock Precision Components, Inc.   Metrology Lab
Form MF-114  Rev J
In-house calibrations only
RECORD NO.
C26-5662
GAGE ID
TPG-0317
DATE CALIBRATED
11/19/2026
SERIAL NO.
K4471
DESCRIPTION
Thread plug, GO/NOGO, Vermont Gage
RANGE / SIZE
1/4-28 UNF-3B
READINGS IN
in
PROCEDURE
CP-09
PROC. REV
C
TEMP (F)
68.1
RH (%)
43
OWNER DEPT
430
STANDARDS USED
STD ID
STD-0006
DESCRIPTION
Thread measuring wires, 60 deg set
CAL DUE
09/30/2027
STD ID
STD-0008
DESCRIPTION
Supermicrometer
CAL DUE
08/31/2027
STD ID
STD-0009
DESCRIPTION
Master cylinders, set
CAL DUE
02/29/2028
TEST POINTS
PT
CHARACTERISTIC
NOMINAL
TOL -
TOL +
AS FOUND
AS LEFT
P/F
1
GO pitch dia, front
.22680
.00000
.00020
.22688
P
2
GO pitch dia, rear
.22680
.00000
.00020
.22691
P
3
GO major dia
.25000
.00000
.00050
.25021
P
4
NOGO pitch dia, front
.23000
.00020
.00000
.22989
P
5
NOGO pitch dia, rear
.23000
.00020
.00000
.22991
P
Leave AS LEFT blank if no adjustment was made.  P/F is the as-found reading against nominal and tolerance.
AS FOUND (whole gage)
IN
AS LEFT (whole gage)
IN
OOT NOTICE NO. (if as found is OUT)
REMARKS
GO front showing light wear, OK.
CALIBRATED BY
Tammy Hernandez
BADGE
20417
REVIEWED BY
Bonnie Ortiz
REVIEW DATE
11/20/2026
```

## PlantOps\_dbo\_shared\_tables.sql

[Open the file](inputs/PlantOps_dbo_shared_tables.sql) · SQL code, 7 KB

```
/*  PlantOps  (PPC-SQLPRD02, SQL Server 2019, compatibility level 150)
    Schema-only extract of the dbo tables shared across applications.
    Scripted 12/10/2026 by Database Services.  Row counts are from the same day.
*/
USE PlantOps;
GO

-- 3 rows.  BPT Bridgeport, STR Stratford, SHL Shelton warehouse
CREATE TABLE dbo.Site (
    SiteID               int            IDENTITY(1,1) NOT NULL,
    SiteCode             char(3)        NOT NULL,
    SiteName             nvarchar(60)   NOT NULL,
    City                 nvarchar(40)   NOT NULL,
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Site_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Site_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Site PRIMARY KEY CLUSTERED (SiteID),
    CONSTRAINT UQ_Site_SiteCode UNIQUE (SiteCode)
);
GO

-- 41 rows
CREATE TABLE dbo.Department (
    DepartmentID         int            IDENTITY(1,1) NOT NULL,
    DepartmentNo         char(3)        NOT NULL,
    DepartmentName       nvarchar(60)   NOT NULL,
    SiteID               int            NOT NULL,
    IsActive             bit            NOT NULL CONSTRAINT DF_Department_IsActive DEFAULT (1),
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Department_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Department_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Department PRIMARY KEY CLUSTERED (DepartmentID),
    CONSTRAINT UQ_Department_DepartmentNo UNIQUE (DepartmentNo),
    CONSTRAINT FK_Department_Site FOREIGN KEY (SiteID) REFERENCES dbo.Site (SiteID)
);
GO

-- 4,207 rows, 1,386 current.  Leavers are kept, badge numbers are not reused
CREATE TABLE dbo.Employee (
    EmployeeID           int            IDENTITY(1,1) NOT NULL,
    BadgeNo              char(5)        NOT NULL,
    FirstName            nvarchar(40)   NOT NULL,
    LastName             nvarchar(40)   NOT NULL,
    DepartmentID         int            NOT NULL,
    HireDate             date           NOT NULL,
    TerminationDate      date           NULL,
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Employee_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Employee_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Employee PRIMARY KEY CLUSTERED (EmployeeID),
    CONSTRAINT UQ_Employee_BadgeNo UNIQUE (BadgeNo),
    CONSTRAINT FK_Employee_Department FOREIGN KEY (DepartmentID) REFERENCES dbo.Department (DepartmentID)
);
GO

-- 2,918 rows.  LocationCode is the barcode on the bin or bench
CREATE TABLE dbo.Location (
    LocationID           int            IDENTITY(1,1) NOT NULL,
    LocationCode         varchar(20)    NOT NULL,
    LocationName         nvarchar(60)   NOT NULL,
    SiteID               int            NOT NULL,
    LocationType         varchar(10)    NOT NULL CONSTRAINT CK_Location_LocationType CHECK (LocationType IN ('CRIB','FLOOR','LAB','STORES')),
    IsActive             bit            NOT NULL CONSTRAINT DF_Location_IsActive DEFAULT (1),
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Location_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Location_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Location PRIMARY KEY CLUSTERED (LocationID),
    CONSTRAINT UQ_Location_LocationCode UNIQUE (LocationCode),
    CONSTRAINT FK_Location_Site FOREIGN KEY (SiteID) REFERENCES dbo.Site (SiteID)
);
GO

-- 3,164 rows
CREATE TABLE dbo.Supplier (
    SupplierID           int            IDENTITY(1,1) NOT NULL,
    VendorNo             varchar(10)    NOT NULL,
    SupplierName         nvarchar(100)  NOT NULL,
    City                 nvarchar(40)   NULL,
    StateCode            char(2)        NULL,
    IsApproved           bit            NOT NULL CONSTRAINT DF_Supplier_IsApproved DEFAULT (0),
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Supplier_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Supplier_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Supplier PRIMARY KEY CLUSTERED (SupplierID),
    CONSTRAINT UQ_Supplier_VendorNo UNIQUE (VendorNo)
);
GO

-- 18,530 rows
CREATE TABLE dbo.Part (
    PartID               int            IDENTITY(1,1) NOT NULL,
    PartNo               varchar(30)    NOT NULL,
    PartRevision         varchar(4)     NOT NULL,
    PartDescription      nvarchar(100)  NOT NULL,
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_Part_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_Part_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_Part PRIMARY KEY CLUSTERED (PartID),
    CONSTRAINT UQ_Part_PartNo_PartRevision UNIQUE (PartNo, PartRevision)
);
GO

-- 96,400 rows.  WorkOrderNo is the job number on the traveler, J + yymm + sequence
CREATE TABLE dbo.WorkOrder (
    WorkOrderID          int            IDENTITY(1,1) NOT NULL,
    WorkOrderNo          varchar(10)    NOT NULL,
    PartID               int            NOT NULL,
    DepartmentID         int            NOT NULL,
    OrderQty             int            NOT NULL CONSTRAINT CK_WorkOrder_OrderQty CHECK (OrderQty > 0),
    ReleaseDate          date           NOT NULL,
    CloseDate            date           NULL,
    CreatedDateTime      datetime2(0)   NOT NULL CONSTRAINT DF_WorkOrder_CreatedDateTime DEFAULT (SYSUTCDATETIME()),
    CreatedBy            varchar(64)    NOT NULL CONSTRAINT DF_WorkOrder_CreatedBy DEFAULT (SUSER_SNAME()),
    ModifiedDateTime     datetime2(0)   NULL,
    ModifiedBy           varchar(64)    NULL,
    RowVer               rowversion     NOT NULL,
    CONSTRAINT PK_WorkOrder PRIMARY KEY CLUSTERED (WorkOrderID),
    CONSTRAINT UQ_WorkOrder_WorkOrderNo UNIQUE (WorkOrderNo),
    CONSTRAINT FK_WorkOrder_Part FOREIGN KEY (PartID) REFERENCES dbo.Part (PartID),
    CONSTRAINT FK_WorkOrder_Department FOREIGN KEY (DepartmentID) REFERENCES dbo.Department (DepartmentID)
);
GO

CREATE INDEX IX_Department_SiteID ON dbo.Department (SiteID);
CREATE INDEX IX_Employee_DepartmentID ON dbo.Employee (DepartmentID);
CREATE INDEX IX_Location_SiteID ON dbo.Location (SiteID);
CREATE INDEX IX_WorkOrder_PartID ON dbo.WorkOrder (PartID);
CREATE INDEX IX_WorkOrder_DepartmentID ON dbo.WorkOrder (DepartmentID);
GO
```
