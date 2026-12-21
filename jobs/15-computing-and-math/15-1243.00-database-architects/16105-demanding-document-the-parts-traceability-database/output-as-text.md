# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TRACE\_Cover\_Note\_Corliss.docx

[Open the file](output/TRACE_Cover_Note_Corliss.docx) · Word document, 40 KB

To the developers at Corliss Data Services. From Brinton Rail Technologies, Data Architecture. TRACE as of 6 July 2026, release 7.4.0.

TRACE records every part we make, what went into it and which rail car it is on. You will be working without a login, so use these files together. The **diagrams** (PDF) show the tables and how they join; sheet 1 is the whole picture. The **dictionary** (Excel) explains every table, column and code. Relationships carry the same number (R001 and up) in both. Row counts are from a cut-down copy of 6,687 units out of about 2.3 million: they show that something happens, not how often. Questions go to Randy Williams, Enterprise Applications.

#### Finding the right row

- **A unit is PartNo plus SerialNo.** Serial numbers start over for every part number; more than half of those in the copy are used more than once.

- **A heat is SupplierId plus HeatNo.** Foundries use each other's numbers.

- **"Now" means RemovedDt is empty**, both in UnitGenealogy (what is inside what) and in Installation (what is on which car).

- **Castings are not listed on cars.** Only the finished valve or wheelset is. Climb UnitGenealogy from component to assembly until nothing is above, then look in Installation.

- **A component can show up in two assemblies at once.** The trigger that stopped this has been off since 27 June. Nine components are affected so far. Keep both and flag them.

- **The car owner is Car.OwnerCustomerId.** Not the reporting mark, not the ship-to on Shipment, and not Unit.CurrentCustomerId, which is the owner on the day the part was fitted.

#### Links the database does not guarantee

These are marked N (not enforced) or P (partly) on the diagrams. Use outer joins and report what does not match.

- **Broken links in the copy:** 1,178 units name a work order that has been purged (R004), 37 metal records name a heat that is not on file (R025), and 24 claims loaded from the old Greensburg system name a unit that is not in TRACE (R075).

- **Zero is not a match.** Customer 0 means nobody has the unit yet. ReplacementUnitId 0 means no replacement.

- **Railroad inspection reports** hold mark and number as the railroad typed them. Trim both, convert the number to an integer, and expect some misses (58 of 1,260).

- **Codes:** join to CodeValue on the code set name as well as the code. The dictionary gives the set for each column.

#### Columns that are not what they say

- **TestRun.TesterId** is the badge number. Join it to hr.Employee.BadgeNo. Joining to EmployeeId still returns a name, nearly always the wrong one.

- **WheelsetUnit.BackToBackMm** is in inches for wheelsets pressed before 1 March 2021. Multiply those by 25.4.

- **SysStartTime and SysEndTime** on UnitStatus are UTC. All other times are US Eastern, at every site.

- **Recall.HeatLotId** is the old single-heat column, due to be dropped in 7.5. **RecallUnit** is filled from it and is incomplete. Use RecallHeatLot for the heats and work out the units yourself, as below.

- **WarrantyClaim.FailureDt** is the date the claim came in when nobody gave a failure date. That is so on 187 of the 291 claims entered in TRACE.

- **ReturnAuth** has placeholder rows (status PH) made only so that a claim has something to point at. Leave them out when counting returns: 176 of 448.

#### Smaller things that trip people

- A unit can have more than one side table, or none. A bearing with a sensor is in BearingUnit and SensorUnit. Castings, wheels, axles and slack adjusters are in none.

- A part that came back and went out again has several Shipment and Installation rows. Do not assume one.

- Work orders are deleted seven years after they close, so the oldest units will lose theirs as time goes on.

- Holds point at a unit, a heat lot or a shipment, depending on SubjectTypeCd. Test the type before you join.

#### Worked example: recall RC-2026-004, porosity in valve body castings

The question from Field Quality: which rail cars have metal from the recalled heats on them today, and who owns them? **28 cars, 8 owners.** On 26 the record is clear; 2 are doubtful.

| **Step**                      | **Where**                                                       | **What you get**                                                                                                |
|-------------------------------|-----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| 1\. Heats in the recall       | Recall, RecallHeatLot with WithdrawnDt empty                    | 3 heats, all from Monessen Ductile Castings: 235215, 231005, 235504. A fourth, 235717, was withdrawn on 2 July. |
| 2\. Units made from them      | LotConsumption                                                  | 60 units: 42 body castings and 18 complete valves                                                               |
| 3\. What those are inside now | UnitGenealogy, RemovedDt empty, repeated until nothing is above | 35 items: 31 complete valves and 4 loose valve portions                                                         |
| 4\. Which car                 | Installation, RemovedDt empty                                   | 28 of the valves are on a car, one each: **28 cars**                                                            |
| 5\. Whose car                 | Car.OwnerCustomerId to Customer                                 | **8 owners**, below                                                                                             |

| **Owner**                  | **Cars** | **Mark and number**                                                            |
|----------------------------|----------|--------------------------------------------------------------------------------|
| Three Forks Car Leasing    | 10       | TFKX 7027, 34403, 47495, 94614, 161696, 190868, 193703, 343016, 346459, 438980 |
| Great Basin Car Company    | 5        | BRAX 5723; GBKX 1518 (doubtful), 8340, 65346, 345896                           |
| Delmar Coastal Railroad    | 3        | DLC 4627, 5791, 90939                                                          |
| Blue Ridge Aggregate Lines | 2        | BRAX 2051, 690698                                                              |
| Cardinal Hopper Trust      | 2        | CHTX 174444; TFKX 407790                                                       |
| Lake & Mon Valley Railroad | 2        | LMVR 6660, 83739                                                               |
| Ohio Bend Terminal Railway | 2        | DLC 7137; OBTY 7941 (doubtful)                                                 |
| Prairie Union Grain Cars   | 2        | PUGX 55035, 593698                                                             |

**The two doubtful cars are GBKX 1518 and OBTY 7941.** One emergency portion (EP-4100-1, serial 2300329) is recorded in the valves of both. It can only be in one, and TRACE cannot say which, so both are on the list.

**One trace, start to finish:** heat 235215 from Monessen went into body casting CB-1201 serial 2300107. That is inside service portion SP-5200-1 serial 2300107, which is inside control valve BV-5200-10 serial 2300100. The valve has been on TFKX 407790 since 19 June 2023. The car belongs to Cardinal Hopper Trust, although most TFKX cars belong to Three Forks.

**Shortcuts that give a wrong count:** starting from RecallUnit finds 9 cars. Skipping step 3 finds 17. Ignoring RemovedDt in step 3 finds 31. The full query, the notes on each car and the cars left off are in the dictionary workbook.

#### Calls we made

- **The withdrawn heat does not count.** Twelve more cars carry metal from heat 235717 and from no recalled heat. They are on the tab "Cars left off".

- **Diagrams show what the database accepts,** not what people intend. Where the two differ, the Relationships tab says so.

- **The June scripts were brought up to 7.4** with the release script and checked against the 6 July copy. Nothing was run on the production server. The recall query was tested on the copy, in SQLite form.

- **hr.Employee** belongs to HR and we have no script for it. We show its columns from the copy; its keys are not known.

- **The code sets for three columns** are not written down anywhere and were worked out from the values: Installation.RemovalReasonCd, InspectionReport.PositionCd and Hold.SubjectTypeCd.

## TRACE\_Data\_Dictionary\_2026-07-06.xlsx

[Open the file](output/TRACE_Data_Dictionary_2026-07-06.xlsx) · Excel workbook, 73 KB

**Sheet: Read me**

| TRACE data dictionary |   |
|---|---|
| Production database TRACE (PGHSQL-TRC01\\PROD) as it stood on 6 July 2026, release 7.4.0. |   |
| Prepared by:  \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_     Standard: DM-STD-014 rev 3 |   |
| What is on each tab |   |
| Tables | 46 tables in production plus the HR employee synonym. 40 tables and the synonym are drawn; 6 staging, backup, log and history tables are listed only. |
| Columns | All 301 columns, with what each one means. Definitions were written for this dictionary; where the description stored in the database is wrong, the note says so. |
| Relationships | 104 relationships, numbered as on the diagrams. 66 are foreign keys, 38 are kept up only by code, habit or SQL Server versioning. |
| Codes | Every code and its meaning. |
| Rules | Unique keys, checks, triggers and jobs that decide what the data looks like, and whether they work today. |
| Cars RC-2026-004 | For Field Quality: the cars with recalled metal on them today and who owns them. |
| Cars left off | Cars that had recalled metal once, or have metal from the withdrawn heat only, and why they are not on the list. For checking against the shops' own list. |
| Parts not on a car | Recalled parts that are in stock or scrapped. |
| Recall query | The query behind the car list. |
| How to read it |   |
| Row counts | From the cut-down copy (6,687 of about 2.3 million units), not from the server. They show what happens in the data, not how often it happens in production. |
| Key role | PK primary key. AK part of a unique key. FK foreign key. (FK) points at another table, but no working key stands behind it. |
| Minimum and maximum | What the database accepts, not what people intend. Parent minimum 0 means the child can exist without that parent. "Many" has no upper limit. |
| Enforced | Yes: enabled foreign key. Partly: the key skips some rows. No: nothing in the database checks it. |
| Rows that break it | Filled rows in the child that find no parent. For "Partly" see the next column as well. |
| Sources |   |
| Structure | Schema and code scripts of 12 June 2026, with the 7.4 release script of 27 June applied on top. Column names and types were checked against the copy of 6 July: all 46 tables agree. |
| Superseded | Anything in the 12 June scripts that 7.4 changed is shown as it is after 7.4. ref.Carrier is gone; qa.Recall.HeatLotId is still there. |
| Not known | Keys and empty rules of hr.Employee. The real table is in HRMASTER and was not scripted. |

**Sheet: Tables**

| Schema | Table | Business name | Definition | What one row stands for | Home sheet | Rows counted | Where counted | Drawn or not, and why |
|---|---|---|---|---|---|---|---|---|
| core | Unit | Unit (serialized part) | Every serialized item Brinton made or bought: valves, valve portions, body castings, wheelsets, wheels, axles, bearings, sensors and slack adjusters. Almost everything else in TRACE points here. | One physical item with one part number and one serial number. | 2 | 6687 | QA copy of 6 July 2026 (cut-down) | Drawn |
| core | ValveUnit | Valve details | Extra facts kept only for complete control valves and for their service and emergency portions. | One valve or valve portion. | 2 | 1848 | QA copy of 6 July 2026 (cut-down) | Drawn |
| core | WheelsetUnit | Wheelset details | Extra facts kept only for wheelsets: size, back-to-back reading and press date. | One wheelset (two wheels on an axle). | 2 | 560 | QA copy of 6 July 2026 (cut-down) | Drawn |
| core | BearingUnit | Bearing details | Extra facts kept only for roller bearings. | One roller bearing. | 2 | 1120 | QA copy of 6 July 2026 (cut-down) | Drawn |
| core | SensorUnit | Sensor details | Extra facts for anything with electronics in it: car body sensor modules and bearings with a built-in sensor. A sensor bearing has a row here and one in BearingUnit. | One unit that carries a radio sensor. | 2 | 172 | QA copy of 6 July 2026 (cut-down) | Drawn |
| core | UnitStatus | Current unit status | Where each unit stands now (in process, in stock, on a car, scrapped ...) and at which of our sites. Earlier versions go to UnitStatusHistory automatically. | The present status of one unit. | 2 | 6687 | QA copy of 6 July 2026 (cut-down) | Drawn |
| core | UnitGenealogy | What is built into what | The build record: which component went into which assembly, where, when, and when it came out again. Follow it upward from a casting to the valve, downward from a valve to its castings. | One fitting of one component into one assembly. Empty RemovedDt means it is still in there. | 2 | 5383 | QA copy of 6 July 2026 (cut-down) | Drawn |
| core | HeatLot | Heat lot | Castings and steel received from a foundry or mill, recorded by the heat number stamped on the metal. The start of every recall trace. | One heat from one supplier, as received. | 2 | 222 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ops | LotConsumption | Heat lot used in a unit | Which heat the metal in a unit came from. Recorded against body castings, wheels and axles, and for many valves and slack adjusters against the finished unit itself. | One heat lot used in one unit. | 2 | 3736 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ref | Supplier | Supplier | Foundries, forges and mills that supply castings and steel, with their approval standing. | One supplier. | 2 | 7 | QA copy of 6 July 2026 (cut-down) | Drawn |
| eng | Part | Part number | The catalog of what we make and buy. Describes the design, not the individual item. | One part number. | 3 | 22 | QA copy of 6 July 2026 (cut-down) | Drawn |
| eng | PartRevision | Part revision | Each released revision of a part number. Units and work orders are tied to a revision, not just to a part number. | One revision of one part number. | 3 | 46 | QA copy of 6 July 2026 (cut-down) | Drawn |
| eng | BomLine | Bill of material line | What engineering says goes into each assembly revision. The design, not what was really fitted. | One component line on the bill of material of one assembly revision. | 3 | 47 | QA copy of 6 July 2026 (cut-down) | Drawn |
| eng | PartProcedure | Required test | Which test procedure revision a part number has to pass, and what share of units is sampled. | One procedure revision required for one part number. | 3 | 14 | QA copy of 6 July 2026 (cut-down) | Drawn |
| eng | TestProcedure | Test procedure | Released test procedures, by revision. | One revision of one procedure. | 3 | 16 | QA copy of 6 July 2026 (cut-down) | Drawn |
| eng | TestCharacteristic | Test characteristic | What each procedure revision measures and the limits for passing. | One measured quantity in one procedure revision. | 3 | 32 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ops | WorkCenter | Work center | A bench, press or cell where work is done at a site. | One work center at one site. | 4 | 11 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ops | WorkOrder | Work order | An order to build a quantity of one part revision at one plant. Deleted seven years after closing. | One work order. | 4 | 481 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ops | WorkOrderOperation | Work order step | The routing steps of a work order (machine, assemble, final test). Deleted together with the order. | One step of one work order. | 4 | 1443 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ops | TestRun | Test run | One test of one unit, at the plant as part of a work order or at a service center. | One test of one unit on one occasion. | 4 | 3036 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ops | TestReading | Test reading | The values measured during a test run. | One measured value in one test run. | 4 | 6636 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ops | Shipment | Shipment | Parts sent from one of our sites to a customer. | One shipment. | 4 | 341 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ops | ShipmentUnit | Unit in a shipment | Which serialized units went out on which shipment. A unit can appear on several shipments if it came back and went out again. | One unit on one shipment. | 4 | 1551 | QA copy of 6 July 2026 (cut-down) | Drawn |
| field | Car | Rail car | Every rail car TRACE has had dealings with, and who owns it. | One rail car, known by reporting mark and number. | 5 | 470 | QA copy of 6 July 2026 (cut-down) | Drawn |
| field | Installation | Unit on a car | Which unit was fitted to which car, in what position, from when to when. This is where "which car is it on today" comes from. | One stay of one unit on one car. Empty RemovedDt means it is on the car now. | 5 | 1551 | QA copy of 6 July 2026 (cut-down) | Drawn |
| field | InspectionReport | Railroad inspection report | Car inspections sent by the railroads by EDI. Mark and number are kept exactly as sent and are not tied to field.Car by any key. | One inspection of one car, as reported. | 5 | 1260 | QA copy of 6 July 2026 (cut-down) | Drawn |
| field | ShopVisit | Shop visit | A car coming into one of our service centers. | One visit of one car. | 5 | 615 | QA copy of 6 July 2026 (cut-down) | Drawn |
| field | ShopVisitAction | Work done on a shop visit | What was done during a visit: replaced, inspected, adjusted or reworked, and on which unit. | One piece of work on one visit. | 5 | 811 | QA copy of 6 July 2026 (cut-down) | Drawn |
| field | ReturnAuth | Return authorization | Permission for a customer to send a part back. Includes placeholders the system creates for claims that never had a return. | One return authorization or placeholder. | 5 | 448 | QA copy of 6 July 2026 (cut-down) | Drawn |
| field | WarrantyClaim | Warranty claim | A customer claim for a failed unit. Includes 118 claims loaded on 27 June 2026 from the old Greensburg system. | One claim for one unit. | 5 | 409 | QA copy of 6 July 2026 (cut-down) | Drawn |
| qa | Nonconformance | Nonconformance (NCR) | A quality problem found on one unit or on one heat lot, never on both. | One nonconformance report. | 6 | 276 | QA copy of 6 July 2026 (cut-down) | Drawn |
| qa | NcrAction | NCR action | What has to be done about a nonconformance, by whom and by when. | One action on one NCR. | 6 | 442 | QA copy of 6 July 2026 (cut-down) | Drawn |
| qa | Hold | Hold | A stop placed on a unit, a heat lot or a shipment until somebody releases it. | One hold on one thing. | 6 | 209 | QA copy of 6 July 2026 (cut-down) | Drawn |
| qa | Recall | Recall | A recall campaign. The heats it covers are in RecallHeatLot. | One recall. | 6 | 6 | QA copy of 6 July 2026 (cut-down) | Drawn |
| qa | RecallHeatLot | Heat covered by a recall | Which heats each recall covers. Added in release 7.4 so that a recall can cover several. A heat can be withdrawn again. | One heat lot in one recall. | 6 | 10 | QA copy of 6 July 2026 (cut-down) | Drawn |
| qa | RecallUnit | Unit listed under a recall | Work list of recalled units and what was done with each. Filled by a nightly job that has not caught up with release 7.4, so it is incomplete for RC-2026-004 and empty for RC-2026-005. | One unit in one recall. | 6 | 92 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ref | Customer | Company | Railroads, car lessors, shippers, builders, repair shops and holding companies. The same list serves as car owner, ship-to and claimant. | One company. Row 0 stands for "nobody yet". | 7 | 20 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ref | Site | Our site | Brinton plants, service centers and the distribution center. | One site. | 7 | 6 | QA copy of 6 July 2026 (cut-down) | Drawn |
| ref | CodeValue | Code | The meaning of nearly every short code in TRACE, grouped in named sets. | One code in one code set. | 7 | 108 | QA copy of 6 July 2026 (cut-down) | Drawn |
| sec | AppUser | TRACE login | People and service accounts that use TRACE. | One login. A person may have several. | 7 | 96 | QA copy of 6 July 2026 (cut-down) | Drawn |
| hr | Employee | Employee | Synonym for HRMASTER.dbo.Employee. The table belongs to HR; TRACE only reads it, to put names to badge numbers and logins. | One employee. | 7 | 420 | QA copy of 6 July 2026 (cut-down) | Drawn. A synonym: the table is in HRMASTER and belongs to HR |
| core | UnitStatusHistory | Past unit status | Earlier versions of UnitStatus, written by SQL Server each time a status changes. | One past status of one unit, with the time it applied. | none | 6687 | QA copy of 6 July 2026 (cut-down) | Not drawn: history table |
| dbo | Unit\_bak\_20240311 | Backup of Unit | Copy of Unit taken on 11 March 2024 by the developer. Nobody reads it. | One unit as it was that day. | none | 400 | QA copy of 6 July 2026 (cut-down) | Not drawn: backup table |
| dbo | tmpHeatFix | Heat number worksheet | Developer worksheet of heat numbers to rename. The new numbers are not in HeatLot. Nobody reads it. | One old and new heat number. | none | 9 | QA copy of 6 July 2026 (cut-down) | Not drawn: developer's temporary table |
| ops | JobLog | Scheduled job log | Start, end and row count of the nightly jobs. Used by the scheduler only. | One run of one job. | none | 45 | QA copy of 6 July 2026 (cut-down) | Not drawn: log table |
| stg | EdiInspectionRaw | Raw EDI lines | Inspection files as received, before they are split into InspectionReport. | One line of a received file. | none | 60 | QA copy of 6 July 2026 (cut-down) | Not drawn: staging table |
| stg | LegacyClaim | Legacy claims load | The 118 Greensburg claims as bulk loaded for release 7.4. Already copied into WarrantyClaim. | One old claim. | none | 118 | QA copy of 6 July 2026 (cut-down) | Not drawn: staging table |

**Sheet: Columns**

| Table | Order | Column | Type and length | May be empty | Key role | Default | Definition | Unit or code set | Notes | Points at (relationship, table) |
|---|---|---|---|---|---|---|---|---|---|---|
| core.Unit | 1 | UnitId | int | No | PK | next number (IDENTITY) | Number TRACE gives the item. Identifies it everywhere else in the database. |   |   |   |
| core.Unit | 2 | SerialNo | varchar(30) | No | AK |   | Serial number marked on the item. Starts over for every part number, so it means nothing without PartNo. |   | First two digits are the build year. 1,428 of the 2,699 serials in the copy are used by more than one part number. Lengthened from 20 to 30 in 7.4; ReturnAuth.SerialNo and the create procedure still take 20. |   |
| core.Unit | 3 | PartNo | varchar(18) | No | FK AK |   | Part number the item was made to. |   | Reaches eng.Part through PartRevision. | R001 eng.PartRevision |
| core.Unit | 4 | RevCd | varchar(3) | No | FK |   | Engineering revision in force when it was built. |   | Set by core.usp\_UnitCreate from the build date. Differs from the work order revision on 16 units. | R001 eng.PartRevision |
| core.Unit | 5 | MfgSiteCd | char(4) | No | FK |   | Plant where it was made. |   |   | R002 ref.Site |
| core.Unit | 6 | BuiltDt | date | No |   |   | Date it was built. | date, no time |   |   |
| core.Unit | 7 | WorkOrderId | int | Yes | (FK) |   | Work order it was built on. Empty for body castings, wheels and axles, which are not built on orders. |   | Not enforced. 1,178 of 3,738 filled rows point at a purged order. | R004 ops.WorkOrder |
| core.Unit | 8 | CurrentCustomerId | int | No | FK | 0 | Owner of the car at the moment the unit was last fitted. 0 = never fitted to a car. |   | NOT the car owner today: differs for 62 of 1,108 units on cars. Use field.Car.OwnerCustomerId. | R003 ref.Customer |
| core.Unit | 9 | CreatedDt | datetime2(3) | No |   | sysdatetime() = now, Eastern | When the record was entered. | Eastern time (server clock) |   |   |
| core.ValveUnit | 1 | UnitId | int | No | PK FK |   | The valve or portion these details belong to. |   |   | R005 core.Unit |
| core.ValveUnit | 2 | BrakeTypeCd | varchar(4) | No | (FK) |   | Kind of brake the valve is made for: standard freight, long car or truck mounted. | Code set BRAKE |   | R006 ref.CodeValue |
| core.ValveUnit | 3 | PortionCd | char(1) | Yes |   |   | Which half of the valve this portion is. Empty on a complete valve. | S = service, E = emergency. No code set | Two wheelsets (137756, 162815) have a stray row here, also with an empty PortionCd, so test the part class to find complete valves. |   |
| core.ValveUnit | 4 | COTSDueDt | date | Yes |   |   | Date the valve is first due for clean, oil, test and stencil: twelve years after build. | date, no time | Description in the database says "next" date, but it is only ever set at build. In the copy it is always the first of the build month plus 12 years. Empty on portions. |   |
| core.WheelsetUnit | 1 | UnitId | int | No | PK FK |   | The wheelset these details belong to. |   |   | R007 core.Unit |
| core.WheelsetUnit | 2 | WheelDiaIn | decimal(6,3) | No |   |   | Wheel tread diameter measured with a tape at mounting. | inches |   |   |
| core.WheelsetUnit | 3 | BackToBackMm | decimal(8,3) | No |   |   | Distance between the inside faces of the two wheels after pressing. | INCHES when MountPressDt is before 1 March 2021, millimetres from that date | The column name and stored description are wrong for old rows: operators keyed inches until the new Greensburg press began feeding TRACE. 288 of 560 rows are inches (53.1 to 53.4). Multiply those by 25.4. |   |
| core.WheelsetUnit | 4 | GaugeCd | varchar(4) | No | (FK) |   | Track gauge the wheelset is built for. | Code set GAUGE | Always standard gauge in the copy. | R008 ref.CodeValue |
| core.WheelsetUnit | 5 | MountPressDt | date | No |   |   | Date the wheels were pressed onto the axle. | date, no time | Same as BuiltDt on every row. Also decides the unit of BackToBackMm. |   |
| core.BearingUnit | 1 | UnitId | int | No | PK FK |   | The bearing these details belong to. |   |   | R009 core.Unit |
| core.BearingUnit | 2 | BearingClassCd | varchar(4) | No | (FK) |   | Bearing size class. | Code set BRG\_CLASS |   | R010 ref.CodeValue |
| core.BearingUnit | 3 | GreaseTypeCd | varchar(4) | Yes |   |   | Grease the bearing was packed with. Empty when not recorded. | AR1 or AR2. No code set | Empty on 374 of 1,120 rows. The scripts do not explain AR1 and AR2. |   |
| core.BearingUnit | 4 | LateralPlayIn | decimal(6,4) | No |   |   | Sideways movement measured in the finished bearing. | inches |   |   |
| core.SensorUnit | 1 | UnitId | int | No | PK FK |   | The sensor module or sensor bearing these details belong to. |   |   | R011 core.Unit |
| core.SensorUnit | 2 | FirmwareVer | varchar(12) | No |   |   | Software version loaded when the unit was made. | version, such as 2.3.1 | Nothing in the scripts updates it later. |   |
| core.SensorUnit | 3 | RadioId | varchar(16) | No |   |   | Address the sensor transmits under. Use it to match radio traffic to a unit. | 12 hexadecimal digits | Unique in the copy, but no key requires it. |   |
| core.SensorUnit | 4 | BatteryInstallDt | date | Yes |   |   | Date the battery went in. | date, no time | Empty on 12 of 172 rows. |   |
| core.UnitStatus | 1 | UnitId | int | No | PK FK |   | The unit this status belongs to. |   |   | R012 core.Unit |
| core.UnitStatus | 2 | StatusCd | varchar(4) | No | (FK) |   | Where the unit stands in its life: in process, in stock, shipped, on a car, in a shop, scrapped or built into an assembly. | Code set UNIT\_STAT | Agrees with Installation for every unit on a car. Less reliable for portions: those taken out in 2026 still show an old date. | R015 ref.CodeValue |
| core.UnitStatus | 3 | LocationSiteCd | char(4) | Yes | FK |   | Our site where the unit is held. Empty when it is on a car or scrapped. |   |   | R013 ref.Site |
| core.UnitStatus | 4 | ChangedByUserId | int | No | FK |   | TRACE login number of whoever last changed the status. |   |   | R014 sec.AppUser |
| core.UnitStatus | 5 | ChangedDt | datetime2(3) | No |   | sysdatetime() = now, Eastern | When the status last changed. | Eastern time (server clock) |   |   |
| core.UnitStatus | 6 | SysStartTime | datetime2(3) | No |   | set by SQL Server (generated always as row start) | When this version of the row took effect, kept by SQL Server for history queries. | UTC, not Eastern | 4 or 5 hours ahead of ChangedDt. FOR SYSTEM\_TIME queries expect UTC. |   |
| core.UnitStatus | 7 | SysEndTime | datetime2(3) | No |   | set by SQL Server (generated always as row end) | End of validity of this version. Always 9999-12-31 for the present row. | UTC |   |   |
| core.UnitGenealogy | 1 | ParentUnitId | int | No | PK FK |   | The assembly the component went into. |   |   | R016 core.Unit |
| core.UnitGenealogy | 2 | ChildUnitId | int | No | PK FK |   | The component. |   | Should be open (RemovedDt empty) in one assembly only. 9 components are open in two: see R017. | R017 core.Unit |
| core.UnitGenealogy | 3 | AssembledDt | date | No | PK |   | Date the component was fitted into the assembly. | date, no time |   |   |
| core.UnitGenealogy | 4 | RemovedDt | date | Yes |   |   | Date it was taken out. Empty means it is still in there. | date, no time | Filled in, never deleted. The test for "now". |   |
| core.UnitGenealogy | 5 | PositionCd | varchar(4) | Yes | (FK) |   | Where in the assembly it sits: service or emergency portion, body casting, left or right wheel or bearing, axle. | Code set ASM\_POS |   | R019 ref.CodeValue |
| core.UnitGenealogy | 6 | AssembledByUserId | int | No | FK |   | TRACE login number of the person who recorded the fitting. |   | Rows added by the 7.4 paper backfill should carry login 1 (service account). There are none in the copy. | R018 sec.AppUser |
| core.HeatLot | 1 | HeatLotId | int | No | PK | next number (IDENTITY) | Number TRACE gives the heat lot. |   |   |   |
| core.HeatLot | 2 | SupplierId | int | No | FK AK |   | Foundry or mill that poured or rolled it. |   |   | R020 ref.Supplier |
| core.HeatLot | 3 | HeatNo | varchar(16) | No | AK |   | Heat number stamped by the foundry or mill. |   | Foundries use each other's numbers: 12 heat numbers in the copy belong to two suppliers. Unique only together with SupplierId. |   |
| core.HeatLot | 4 | MaterialSpecCd | varchar(8) | No | (FK) |   | Grade of metal. | Code set MATL |   | R023 ref.CodeValue |
| core.HeatLot | 5 | PourDt | date | Yes |   |   | Date the metal was poured. | date, no time |   |   |
| core.HeatLot | 6 | ReceivedDt | date | No |   |   | Date the lot arrived at our plant. | date, no time |   |   |
| core.HeatLot | 7 | ReceivedSiteCd | char(4) | No | FK |   | Plant that received it. |   |   | R021 ref.Site |
| core.HeatLot | 8 | ReceivedByUserId | int | No | FK |   | TRACE login number of the person who booked it in. |   |   | R022 sec.AppUser |
| core.HeatLot | 9 | CertDocNo | varchar(24) | Yes |   |   | Number of the mill test certificate that came with the metal. | document number | Empty on 12 of 222 rows. |   |
| core.HeatLot | 10 | LegacyLotId | int | Yes |   |   | Lot number from the system before TRACE. Filled only for lots received up to December 2017. |   | Not a HeatLotId, though some values look like one. No table in TRACE to join it to. |   |
| ops.LotConsumption | 1 | UnitId | int | No | PK FK |   | The unit the metal went into. |   |   | R024 core.Unit |
| ops.LotConsumption | 2 | HeatLotId | int | No | PK FK |   | The heat lot the metal came from. |   | 37 rows (consumed March 2016 to May 2017) name a lot that is not on file. | R025 core.HeatLot |
| ops.LotConsumption | 3 | ConsumedDt | date | No |   |   | Date the metal was used. | date, no time |   |   |
| ops.LotConsumption | 4 | QtyConsumed | decimal(9,3) | No |   |   | How much of the lot went into the unit. | in the unit given by UomCd | Always 1 in the copy. |   |
| ops.LotConsumption | 5 | UomCd | varchar(3) | No |   |   | Unit of measure for QtyConsumed. | EA = each. No code set |   |   |
| ref.Supplier | 1 | SupplierId | int | No | PK |   | Number that identifies the supplier in TRACE. |   |   |   |
| ref.Supplier | 2 | ErpVendorNo | varchar(10) | No | AK |   | Vendor number in SAP. | SAP vendor |   |   |
| ref.Supplier | 3 | SupplierName | varchar(80) | No |   |   | Name of the foundry, forge or mill. |   |   |   |
| ref.Supplier | 4 | ApprovalStatusCd | varchar(4) | No | (FK) |   | Whether we may buy from them: approved, conditional or removed. | Code set SUPP\_APPR |   | R026 ref.CodeValue |
| ref.Supplier | 5 | ApprovedThruDt | date | Yes |   |   | Date the approval runs out. Empty for a removed supplier. | date, no time |   |   |

… (242 more rows in the original file)

**Sheet: Relationships**

| No. | Constraint name | Parent | Child | Columns or expression joined on | Verb phrase (parent to child) | Role | Parent min | Parent max | Child min | Child max | Identifying or not | Delete rule | Enforced in production | How | Rows that break it |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R001 | FK\_Unit\_PartRevision | eng.PartRevision | core.Unit | Unit.PartNo = PartRevision.PartNo AND Unit.RevCd = PartRevision.RevCd | is built as |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R002 | FK\_Unit\_Site | ref.Site | core.Unit | Unit.MfgSiteCd = Site.SiteCd | makes |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R003 | FK\_Unit\_Customer | ref.Customer | core.Unit | Unit.CurrentCustomerId = Customer.CustomerId | is current customer for |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R004 | FK\_Unit\_WorkOrder | ops.WorkOrder | core.Unit | Unit.WorkOrderId = WorkOrder.WorkOrderId | produces |   | 0 | 1 | 0 | many | Non-identifying | No action | No | Foreign key exists but is disabled | 1178 |
| R005 | FK\_ValveUnit\_Unit | core.Unit | core.ValveUnit | ValveUnit.UnitId = Unit.UnitId | has valve details in |   | 1 | 1 | 0 | 1 | Identifying | Cascade | Yes | Enabled foreign key | 0 |
| R006 | (no constraint) | ref.CodeValue | core.ValveUnit | CodeValue.CodeSetNm = 'BRAKE' AND CodeValue.CodeVal = ValveUnit.BrakeTypeCd | explains brake type |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R007 | FK\_WheelsetUnit\_Unit | core.Unit | core.WheelsetUnit | WheelsetUnit.UnitId = Unit.UnitId | has wheelset details in |   | 1 | 1 | 0 | 1 | Identifying | Cascade | Yes | Enabled foreign key | 0 |
| R008 | (no constraint) | ref.CodeValue | core.WheelsetUnit | CodeValue.CodeSetNm = 'GAUGE' AND CodeValue.CodeVal = WheelsetUnit.GaugeCd | explains gauge |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R009 | FK\_BearingUnit\_Unit | core.Unit | core.BearingUnit | BearingUnit.UnitId = Unit.UnitId | has bearing details in |   | 1 | 1 | 0 | 1 | Identifying | Cascade | Yes | Enabled foreign key | 0 |
| R010 | (no constraint) | ref.CodeValue | core.BearingUnit | CodeValue.CodeSetNm = 'BRG\_CLASS' AND CodeValue.CodeVal = BearingUnit.BearingClassCd | explains bearing class |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R011 | FK\_SensorUnit\_Unit | core.Unit | core.SensorUnit | SensorUnit.UnitId = Unit.UnitId | has sensor details in |   | 1 | 1 | 0 | 1 | Identifying | Cascade | Yes | Enabled foreign key | 0 |
| R012 | FK\_UnitStatus\_Unit | core.Unit | core.UnitStatus | UnitStatus.UnitId = Unit.UnitId | has its current status in |   | 1 | 1 | 0 | 1 | Identifying | No action | Yes | Enabled foreign key | 0 |
| R013 | FK\_UnitStatus\_Site | ref.Site | core.UnitStatus | UnitStatus.LocationSiteCd = Site.SiteCd | is where unit sits in |   | 0 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R014 | FK\_UnitStatus\_AppUser | sec.AppUser | core.UnitStatus | UnitStatus.ChangedByUserId = AppUser.UserId | last changed |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R015 | (no constraint) | ref.CodeValue | core.UnitStatus | CodeValue.CodeSetNm = 'UNIT\_STAT' AND CodeValue.CodeVal = UnitStatus.StatusCd | explains status |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Code only: view core.vw\_CurrentStatus | 0 |
| R016 | FK\_UnitGenealogy\_Unit\_Parent | core.Unit | core.UnitGenealogy | UnitGenealogy.ParentUnitId = Unit.UnitId | as the assembly, contains | assembly | 1 | 1 | 0 | many | Identifying | No action | Yes | Enabled foreign key | 0 |
| R017 | FK\_UnitGenealogy\_Unit\_Child | core.Unit | core.UnitGenealogy | UnitGenealogy.ChildUnitId = Unit.UnitId | as the component, is built in by | component | 1 | 1 | 0 | many | Identifying | No action | Yes | Enabled foreign key | 0 |
| R018 | FK\_UnitGenealogy\_AppUser | sec.AppUser | core.UnitGenealogy | UnitGenealogy.AssembledByUserId = AppUser.UserId | recorded |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R019 | (no constraint) | ref.CodeValue | core.UnitGenealogy | CodeValue.CodeSetNm = 'ASM\_POS' AND CodeValue.CodeVal = UnitGenealogy.PositionCd | explains position |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R020 | FK\_HeatLot\_Supplier | ref.Supplier | core.HeatLot | HeatLot.SupplierId = Supplier.SupplierId | supplies |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R021 | FK\_HeatLot\_Site | ref.Site | core.HeatLot | HeatLot.ReceivedSiteCd = Site.SiteCd | receives |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R022 | FK\_HeatLot\_AppUser | sec.AppUser | core.HeatLot | HeatLot.ReceivedByUserId = AppUser.UserId | books in |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R023 | (no constraint) | ref.CodeValue | core.HeatLot | CodeValue.CodeSetNm = 'MATL' AND CodeValue.CodeVal = HeatLot.MaterialSpecCd | explains material |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R024 | FK\_LotConsumption\_Unit | core.Unit | ops.LotConsumption | LotConsumption.UnitId = Unit.UnitId | is made from |   | 1 | 1 | 0 | many | Identifying | No action | Yes | Enabled foreign key | 0 |
| R025 | FK\_LotConsumption\_HeatLot | core.HeatLot | ops.LotConsumption | LotConsumption.HeatLotId = HeatLot.HeatLotId | is used up in |   | 1 | 1 | 0 | many | Identifying | No action | Partly | Foreign key, new and changed rows only | 37 |
| R026 | (no constraint) | ref.CodeValue | ref.Supplier | CodeValue.CodeSetNm = 'SUPP\_APPR' AND CodeValue.CodeVal = Supplier.ApprovalStatusCd | explains approval |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R027 | (no constraint) | ref.CodeValue | eng.Part | CodeValue.CodeSetNm = 'PART\_CLASS' AND CodeValue.CodeVal = Part.PartClassCd | explains class |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R028 | (no constraint) | ref.CodeValue | eng.Part | CodeValue.CodeSetNm = 'PART\_STAT' AND CodeValue.CodeVal = Part.StatusCd | explains status |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R029 | FK\_PartRevision\_Part | eng.Part | eng.PartRevision | PartRevision.PartNo = Part.PartNo | is released as |   | 1 | 1 | 0 | many | Identifying | No action | Yes | Enabled foreign key | 0 |
| R030 | FK\_PartRevision\_AppUser | sec.AppUser | eng.PartRevision | PartRevision.ApprovedByUserId = AppUser.UserId | approves |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R031 | FK\_BomLine\_PartRevision | eng.PartRevision | eng.BomLine | BomLine.ParentPartNo = PartRevision.PartNo AND BomLine.ParentRevCd = PartRevision.RevCd | is assembled from |   | 1 | 1 | 0 | many | Identifying | No action | Yes | Enabled foreign key | 0 |
| R032 | FK\_BomLine\_Part\_Child | eng.Part | eng.BomLine | BomLine.ChildPartNo = Part.PartNo | is called for on |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R033 | FK\_PartProcedure\_Part | eng.Part | eng.PartProcedure | PartProcedure.PartNo = Part.PartNo | must pass |   | 1 | 1 | 0 | many | Identifying | No action | Yes | Enabled foreign key | 0 |
| R034 | FK\_PartProcedure\_TestProcedure | eng.TestProcedure | eng.PartProcedure | PartProcedure.ProcedureNo = TestProcedure.ProcedureNo AND PartProcedure.RevNo = TestProcedure.RevNo | is required by |   | 1 | 1 | 0 | many | Identifying | No action | Yes | Enabled foreign key | 0 |
| R035 | (no constraint) | ref.CodeValue | eng.TestProcedure | CodeValue.CodeSetNm = 'BENCH' AND CodeValue.CodeVal = TestProcedure.BenchTypeCd | explains bench type |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R036 | FK\_TestCharacteristic\_TestProcedure | eng.TestProcedure | eng.TestCharacteristic | TestCharacteristic.ProcedureNo = TestProcedure.ProcedureNo AND TestCharacteristic.RevNo = TestProcedure.RevNo | measures |   | 1 | 1 | 0 | many | Identifying | Cascade | Yes | Enabled foreign key | 0 |
| R037 | FK\_WorkCenter\_Site | ref.Site | ops.WorkCenter | WorkCenter.SiteCd = Site.SiteCd | contains |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R038 | FK\_WorkOrder\_PartRevision | eng.PartRevision | ops.WorkOrder | WorkOrder.PartNo = PartRevision.PartNo AND WorkOrder.RevCd = PartRevision.RevCd | is ordered on |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R039 | FK\_WorkOrder\_Site | ref.Site | ops.WorkOrder | WorkOrder.SiteCd = Site.SiteCd | runs |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R040 | (no constraint) | ref.CodeValue | ops.WorkOrder | CodeValue.CodeSetNm = 'WO\_STAT' AND CodeValue.CodeVal = WorkOrder.StatusCd | explains status |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R041 | FK\_WorkOrderOperation\_WorkOrder | ops.WorkOrder | ops.WorkOrderOperation | WorkOrderOperation.WorkOrderId = WorkOrder.WorkOrderId | is routed through |   | 1 | 1 | 0 | many | Identifying | Cascade | Yes | Enabled foreign key | 0 |
| R042 | FK\_WorkOrderOperation\_WorkCenter | ops.WorkCenter | ops.WorkOrderOperation | WorkOrderOperation.WorkCenterId = WorkCenter.WorkCenterId | performs |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R043 | FK\_TestRun\_Unit | core.Unit | ops.TestRun | TestRun.UnitId = Unit.UnitId | is tested in |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R044 | FK\_TestRun\_TestProcedure | eng.TestProcedure | ops.TestRun | TestRun.ProcedureNo = TestProcedure.ProcedureNo AND TestRun.RevNo = TestProcedure.RevNo | is followed in |   | 0 | 1 | 0 | many | Non-identifying | No action | Partly | Foreign key, only when RevNo is filled | 0 |
| R045 | FK\_TestRun\_WorkOrderOperation | ops.WorkOrderOperation | ops.TestRun | TestRun.WorkOrderId = WorkOrderOperation.WorkOrderId AND TestRun.OpSeq = WorkOrderOperation.OpSeq | includes |   | 0 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R046 | FK\_TestRun\_Site | ref.Site | ops.TestRun | TestRun.SiteCd = Site.SiteCd | hosts |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R047 | (no constraint) | hr.Employee | ops.TestRun | TestRun.TesterId = Employee.BadgeNo | performs |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Code only: view ops.vw\_TestRunDetail, procedures usp\_BenchTestPost and usp\_ServiceTestPost | 0 |
| R048 | FK\_TestReading\_TestRun | ops.TestRun | ops.TestReading | TestReading.TestRunId = TestRun.TestRunId | records |   | 1 | 1 | 0 | many | Identifying | Cascade | Yes | Enabled foreign key | 0 |
| R049 | (no constraint) | eng.TestCharacteristic | ops.TestReading | TestRun.ProcedureNo = TestCharacteristic.ProcedureNo AND TestRun.RevNo = TestCharacteristic.RevNo AND TestReading.CharSeq = TestCharacteristic.CharSeq, going through TestRun on TestRunId | sets the limits for |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Code only: view ops.vw\_TestRunDetail | 440 |
| R050 | FK\_Shipment\_Site | ref.Site | ops.Shipment | Shipment.FromSiteCd = Site.SiteCd | sends out |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R051 | FK\_Shipment\_Customer | ref.Customer | ops.Shipment | Shipment.CustomerId = Customer.CustomerId | is sent |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R052 | FK\_ShipmentUnit\_Shipment | ops.Shipment | ops.ShipmentUnit | ShipmentUnit.ShipmentId = Shipment.ShipmentId | carries |   | 1 | 1 | 0 | many | Identifying | Cascade | Yes | Enabled foreign key | 0 |
| R053 | FK\_ShipmentUnit\_Unit | core.Unit | ops.ShipmentUnit | ShipmentUnit.UnitId = Unit.UnitId | travels on |   | 1 | 1 | 0 | many | Identifying | No action | Yes | Enabled foreign key | 0 |
| R054 | FK\_Car\_Customer | ref.Customer | field.Car | Car.OwnerCustomerId = Customer.CustomerId | owns |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R055 | (no constraint) | ref.CodeValue | field.Car | CodeValue.CodeSetNm = 'CAR\_TYPE' AND CodeValue.CodeVal = Car.CarTypeCd | explains car type |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |
| R056 | FK\_Installation\_Unit | core.Unit | field.Installation | Installation.UnitId = Unit.UnitId | is fitted by |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R057 | FK\_Installation\_Car | field.Car | field.Installation | Installation.CarId = Car.CarId | carries |   | 1 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R058 | FK\_Installation\_Site | ref.Site | field.Installation | Installation.InstalledSiteCd = Site.SiteCd | does the work of |   | 0 | 1 | 0 | many | Non-identifying | No action | Yes | Enabled foreign key | 0 |
| R059 | (no constraint) | ref.CodeValue | field.Installation | CodeValue.CodeSetNm = 'CAR\_POS' AND CodeValue.CodeVal = Installation.PositionCd | explains position |   | 0 | 1 | 0 | many | Non-identifying | None: no key | No | Nothing checks it: code set is named in the column description | 0 |

… (45 more rows and more columns in the original file)

**Sheet: Codes**

| Code set | Code | Meaning | Still in use | Columns that hold it |
|---|---|---|---|---|
| APP\_ROLE | QA | Quality | Yes | sec.AppUser.RoleCd |
| APP\_ROLE | PROD | Production | Yes | sec.AppUser.RoleCd |
| APP\_ROLE | SVCTECH | Service technician | Yes | sec.AppUser.RoleCd |
| APP\_ROLE | ENG | Engineering | Yes | sec.AppUser.RoleCd |
| APP\_ROLE | ADMIN | Administrator | Yes | sec.AppUser.RoleCd |
| APP\_ROLE | BATCH | Scheduled job | Yes | sec.AppUser.RoleCd |
| ASM\_POS | SVC | Service portion | Yes | core.UnitGenealogy.PositionCd |
| ASM\_POS | EMG | Emergency portion | Yes | core.UnitGenealogy.PositionCd |
| ASM\_POS | BODY | Body casting | Yes | core.UnitGenealogy.PositionCd |
| ASM\_POS | WL | Wheel, left | Yes | core.UnitGenealogy.PositionCd |
| ASM\_POS | WR | Wheel, right | Yes | core.UnitGenealogy.PositionCd |
| ASM\_POS | AX | Axle | Yes | core.UnitGenealogy.PositionCd |
| ASM\_POS | BL | Bearing, left | Yes | core.UnitGenealogy.PositionCd |
| ASM\_POS | BR | Bearing, right | Yes | core.UnitGenealogy.PositionCd |
| BENCH | AIR | Air test rack | Yes | eng.TestProcedure.BenchTypeCd |
| BENCH | BORE | Boring and press | Yes | eng.TestProcedure.BenchTypeCd |
| BENCH | SPIN | Spin test | Yes | eng.TestProcedure.BenchTypeCd |
| BENCH | ELEC | Electronic bench | Yes | eng.TestProcedure.BenchTypeCd |
| BRAKE | STD | Standard freight | Yes | core.ValveUnit.BrakeTypeCd |
| BRAKE | LNG | Long car | Yes | core.ValveUnit.BrakeTypeCd |
| BRAKE | TRK | Truck mounted | Yes | core.ValveUnit.BrakeTypeCd |
| BRG\_CLASS | F | Class F | Yes | core.BearingUnit.BearingClassCd |
| BRG\_CLASS | K | Class K | Yes | core.BearingUnit.BearingClassCd |
| CAR\_POS | BV | Control valve | Yes | field.Installation.PositionCd, field.InspectionReport.PositionCd |
| CAR\_POS | AX1 | Axle 1 | Yes | field.Installation.PositionCd, field.InspectionReport.PositionCd |
| CAR\_POS | AX2 | Axle 2 | Yes | field.Installation.PositionCd, field.InspectionReport.PositionCd |
| CAR\_POS | AX3 | Axle 3 | Yes | field.Installation.PositionCd, field.InspectionReport.PositionCd |
| CAR\_POS | AX4 | Axle 4 | Yes | field.Installation.PositionCd, field.InspectionReport.PositionCd |
| CAR\_POS | SA | Slack adjuster | Yes | field.Installation.PositionCd, field.InspectionReport.PositionCd |
| CAR\_POS | SN | Sensor | Yes | field.Installation.PositionCd, field.InspectionReport.PositionCd |
| CAR\_TYPE | HOP | Covered hopper | Yes | field.Car.CarTypeCd |
| CAR\_TYPE | TNK | Tank | Yes | field.Car.CarTypeCd |
| CAR\_TYPE | GON | Gondola | Yes | field.Car.CarTypeCd |
| CAR\_TYPE | BOX | Box | Yes | field.Car.CarTypeCd |
| CAR\_TYPE | FLT | Flat | Yes | field.Car.CarTypeCd |
| CLM\_STAT | N | New | Yes | field.WarrantyClaim.StatusCd |
| CLM\_STAT | A | Accepted | Yes | field.WarrantyClaim.StatusCd |
| CLM\_STAT | D | Denied | Yes | field.WarrantyClaim.StatusCd |
| CLM\_STAT | P | Paid | Yes | field.WarrantyClaim.StatusCd |
| CUST\_TYPE | RR | Railroad | Yes | ref.Customer.CustomerTypeCd |
| CUST\_TYPE | LSR | Car lessor | Yes | ref.Customer.CustomerTypeCd |
| CUST\_TYPE | SHP | Shipper, private cars | Yes | ref.Customer.CustomerTypeCd |
| CUST\_TYPE | SHOP | Repair shop | Yes | ref.Customer.CustomerTypeCd |
| CUST\_TYPE | OEM | Car builder | Yes | ref.Customer.CustomerTypeCd |
| CUST\_TYPE | HLD | Holding company | Yes | ref.Customer.CustomerTypeCd |
| CUST\_TYPE | NA | Not applicable | Yes | ref.Customer.CustomerTypeCd |
| DEFECT | LEAK | Air leak | Yes | field.Installation.RemovalReasonCd, field.InspectionReport.DefectCd, qa.Nonconformance.DefectCd |
| DEFECT | POR | Porosity | Yes | field.Installation.RemovalReasonCd, field.InspectionReport.DefectCd, qa.Nonconformance.DefectCd |
| DEFECT | CRK | Crack | Yes | field.Installation.RemovalReasonCd, field.InspectionReport.DefectCd, qa.Nonconformance.DefectCd |
| DEFECT | WEAR | Worn past limit | Yes | field.Installation.RemovalReasonCd, field.InspectionReport.DefectCd, qa.Nonconformance.DefectCd |
| DEFECT | DIM | Out of dimension | Yes | field.Installation.RemovalReasonCd, field.InspectionReport.DefectCd, qa.Nonconformance.DefectCd |
| DEFECT | ELEC | Electrical fault | Yes | field.Installation.RemovalReasonCd, field.InspectionReport.DefectCd, qa.Nonconformance.DefectCd |
| DEFECT | HOT | Hot bearing | Yes | field.Installation.RemovalReasonCd, field.InspectionReport.DefectCd, qa.Nonconformance.DefectCd |
| DEFECT | OTH | Other | Yes | field.Installation.RemovalReasonCd, field.InspectionReport.DefectCd, qa.Nonconformance.DefectCd |
| GAUGE | STD | Standard gauge | Yes | core.WheelsetUnit.GaugeCd |
| GAUGE | BRD | Broad gauge | Yes | core.WheelsetUnit.GaugeCd |
| HOLD\_SUBJ | U | Unit | Yes | qa.Hold.SubjectTypeCd |
| HOLD\_SUBJ | L | Heat lot | Yes | qa.Hold.SubjectTypeCd |
| HOLD\_SUBJ | S | Shipment | Yes | qa.Hold.SubjectTypeCd |

… (49 more rows in the original file)

**Sheet: Rules**

| Name | Kind | Table | Columns | What it means | Working on 6 July 2026 | Source |
|---|---|---|---|---|---|---|
| UQ\_Unit\_PartSerial | Unique key | core.Unit | PartNo, SerialNo | Serial number is unique within a part number only. | Yes | Schema script 12 June |
| UQ\_HeatLot\_SupplierHeat | Unique key | core.HeatLot | SupplierId, HeatNo | A supplier cannot have the same heat number twice. Two suppliers can. | Yes | Schema script 12 June |
| UQ\_Supplier\_ErpVendorNo | Unique key | ref.Supplier | ErpVendorNo | One TRACE supplier per SAP vendor number. | Yes | Schema script 12 June |
| UQ\_WorkCenter\_SiteCode | Unique key | ops.WorkCenter | SiteCd, WorkCenterCd | A work center code is unique within its site only. | Yes | Schema script 12 June |
| UQ\_WorkOrder\_No | Unique key | ops.WorkOrder | WorkOrderNo | Work order numbers are unique. | Yes | Schema script 12 June |
| UQ\_Shipment\_No | Unique key | ops.Shipment | ShipmentNo | Shipment numbers are unique. | Yes | Schema script 12 June |
| UQ\_Car\_MarkNumber | Unique key | field.Car | ReportingMark, CarNumber | One car per mark and number. | Yes | Schema script 12 June |
| UQ\_ReturnAuth\_RaNo | Unique key | field.ReturnAuth | RaNo | Authorization numbers are unique. | Yes | Schema script 12 June |
| UQ\_WarrantyClaim\_ClaimNo | Unique key | field.WarrantyClaim | ClaimNo | Claim numbers are unique. | Yes | Schema script 12 June |
| UQ\_WarrantyClaim\_ReturnAuth | Unique key | field.WarrantyClaim | ReturnAuthId | One claim per authorization. SQL Server also counts empty as a value here, so only one claim in the table can be without one. | Yes | Schema script 12 June |
| UQ\_Nonconformance\_NcrNo | Unique key | qa.Nonconformance | NcrNo | NCR numbers are unique. | Yes | Schema script 12 June |
| UQ\_Recall\_RecallNo | Unique key | qa.Recall | RecallNo | Recall numbers are unique. | Yes | Schema script 12 June |
| UQ\_Customer\_ErpNo | Unique key | ref.Customer | ErpCustomerNo | One TRACE company per SAP customer number. | Yes | Schema script 12 June |
| UQ\_AppUser\_LoginNm | Unique key | sec.AppUser | LoginNm | Login names are unique. | Yes | Schema script 12 June |
| UX\_Installation\_OpenUnit | Unique index on open rows | field.Installation | UnitId where RemovedDt is empty | A unit can be on one car at a time. | Yes | Schema script 12 June |
| UX\_Installation\_OpenCarPosition | Unique index on open rows | field.Installation | CarId, PositionCd where RemovedDt is empty | A position on a car can hold one unit at a time. | Yes | Schema script 12 June |
| CK\_Hold\_SubjectType | Check | qa.Hold | SubjectTypeCd | Must be U, L, S or K. K (kit) is still accepted although kits are gone. | Yes | Schema script 12 June |
| CK\_Nonconformance\_Subject | Check | qa.Nonconformance | UnitId, HeatLotId | Exactly one of the two is filled. | Yes | Schema script 12 June |
| trg\_UnitGenealogy\_OneParent | Trigger | core.UnitGenealogy | ChildUnitId where RemovedDt is empty | A component can be in one assembly at a time. | NO. Disabled in release 7.4 on 27 June 2026 and not enabled again. 9 components broke the rule by 2 July | Code script 12 June; 7.4 release script, step 6 |
| trg\_Unit\_InsertStatus | Trigger | core.Unit | UnitId | Every new unit gets a status row: WIP at the plant that made it. | Yes | Code script 12 June |
| SYSTEM\_VERSIONING | Temporal table | core.UnitStatus | SysStartTime, SysEndTime | Old versions of a status go to core.UnitStatusHistory. Times are UTC. | Yes | Schema script 12 June |
| field.fn\_CarNumber | Function | field.InspectionReport | CarNo | Trims blanks on both sides, then converts to a whole number, which drops leading zeros. Blank, or anything with a letter or ?, gives empty. | Used by view vw\_InspectionCar | Code script 12 June |
| qa.usp\_RecallExpand | Nightly job | qa.RecallUnit | Recall.HeatLotId | Adds units made from the heat in the OLD column of every open recall. Does not read RecallHeatLot. Never takes anything off. | Runs nightly, incomplete since 7.4 | Code script 12 June |
| ops.usp\_PurgeOldWorkOrders | Nightly job | ops.WorkOrder | ClosedDt | Deletes work orders closed more than 7 years ago with their steps, and empties WorkOrderId and OpSeq on their test runs. Leaves Unit.WorkOrderId pointing at nothing. | Runs nightly | Code script 12 June |
| field.usp\_UnitInstall | Procedure | core.Unit | CurrentCustomerId | Copies the car owner onto the unit when it is fitted. Nothing updates it if the car is sold. | In use | Code script 12 June |
| field.usp\_ClaimCreate | Procedure | field.ReturnAuth, field.WarrantyClaim | ReturnAuthId, FailureDt | Makes a placeholder authorization (PH-) when a claim has none, and uses the received date as failure date when none is given. | In use | Code script 12 June |

**Sheet: Cars RC-2026-004**

| Reporting mark | Car number | Car owner | Recalled metal on it today? | Note | Recalled heat (all Monessen) | Where the recalled metal is | Valve part number | Valve serial | Position on car | On this car since |
|---|---|---|---|---|---|---|---|---|---|---|
| BRAX | 2051 | Blue Ridge Aggregate Lines | Yes |   | 235215 | Body casting CB-1201 serial 2300109, in service portion SP-5200-1 serial 2300109; body casting CB-1202 serial 2300112, in emergency portion EP-5200-1 serial 2300112 | BV-5200-10 | 2300102 | Control valve | 2023-09-11 |
| BRAX | 5723 | Great Basin Car Company | Yes | Owner is not the usual one for BRAX cars (Blue Ridge Aggregate Lines). | 231005 | Body casting CB-1102 serial 2300333, in emergency portion EP-4100-1 serial 2300333; heat recorded on the valve itself | BV-4100-24 | 2300104 | Control valve | 2023-12-12 |
| BRAX | 690698 | Blue Ridge Aggregate Lines | Yes |   | 231005 | Body casting CB-1101 serial 2300334, in service portion SP-4100-1 serial 2300334; body casting CB-1102 serial 2300328, in emergency portion EP-4100-1 serial 2300328; heat recorded on the valve itself | BV-4100-20 | 2300219 | Control valve | 2023-10-10 |
| CHTX | 174444 | Cardinal Hopper Trust | Yes |   | 235504 | Body casting CB-1201 serial 2300114, in service portion SP-5200-1 serial 2300114; heat recorded on the valve itself | BV-5200-10 | 2300107 | Control valve | 2024-01-22 |
| DLC | 4627 | Delmar Coastal Railroad | Yes | The valve also has metal from heat 235717, which was withdrawn from the recall on 2 July 2026. | 235504 | Body casting CB-1101 serial 2300348, in service portion SP-4100-1 serial 2300348 | BV-4100-20 | 2300228 | Control valve | 2024-01-24 |
| DLC | 5791 | Delmar Coastal Railroad | Yes | A second recalled casting, in emergency portion EP-4100-1 serial 2300340, came out on 28 November 2025. The service portion and the valve itself still count. | 235504 | Body casting CB-1101 serial 2300345, in service portion SP-4100-1 serial 2300345; heat recorded on the valve itself | BV-4100-24 | 2300108 | Control valve | 2026-02-18 |
| DLC | 7137 | Ohio Bend Terminal Railway | Yes | Owner is not the usual one for DLC cars (Delmar Coastal Railroad). | 231005 | Body casting CB-1202 serial 2300114, in emergency portion EP-5200-1 serial 2300114; heat recorded on the valve itself | BV-5200-10 | 2300104 | Control valve | 2023-09-18 |
| DLC | 90939 | Delmar Coastal Railroad | Yes |   | 231005 | Body casting CB-1102 serial 2300327, in emergency portion EP-4100-1 serial 2300327; body casting CB-1101 serial 2300333, in service portion SP-4100-1 serial 2300333 | BV-4100-20 | 2300218 | Control valve | 2023-09-25 |
| GBKX | 1518 | Great Basin Car Company | DOUBTFUL | Look at this car and at OBTY 7941. Emergency portion EP-4100-1 serial 2300329 holds the recalled casting, and TRACE has it in the valves of both cars. It can only be in one. Altoona recorded it into this valve on 30 June 2026. | 231005 | Body casting CB-1102 serial 2300329, in emergency portion EP-4100-1 serial 2300329 | BV-4100-20 | 1600001 | Control valve | 2016-06-02 |
| GBKX | 8340 | Great Basin Car Company | Yes |   | 235215 | Body casting CB-1102 serial 2300311, in emergency portion EP-4100-1 serial 2300311; heat recorded on the valve itself | BV-4100-20 | 2300208 | Control valve | 2026-02-17 |
| GBKX | 65346 | Great Basin Car Company | Yes |   | 231005 | Heat recorded on the valve itself | BV-4100-20 | 2300221 | Control valve | 2023-10-30 |
| GBKX | 345896 | Great Basin Car Company | Yes |   | 235504 | Body casting CB-1101 serial 2300347, in service portion SP-4100-1 serial 2300347 | BV-4100-20 | 2300227 | Control valve | 2024-02-09 |
| LMVR | 6660 | Lake &amp; Mon Valley Railroad | Yes |   | 235504 | Body casting CB-1101 serial 2300340, in service portion SP-4100-1 serial 2300340; body casting CB-1102 serial 2300335, in emergency portion EP-4100-1 serial 2300335; heat recorded on the valve itself | BV-4100-24 | 2300106 | Control valve | 2023-12-25 |
| LMVR | 83739 | Lake &amp; Mon Valley Railroad | Yes |   | 235504 | Body casting CB-1101 serial 2300346, in service portion SP-4100-1 serial 2300346 | BV-4100-20 | 2300226 | Control valve | 2024-01-03 |
| OBTY | 7941 | Ohio Bend Terminal Railway | DOUBTFUL | Look at this car and at GBKX 1518. Emergency portion EP-4100-1 serial 2300329 holds the recalled casting, and TRACE has it in the valves of both cars. It can only be in one. It went into this valve on 14 February 2024 and nobody has recorded it coming out. | 231005 | Body casting CB-1102 serial 2300329, in emergency portion EP-4100-1 serial 2300329 | BV-4100-20 | 2100158 | Control valve | 2024-03-07 |
| PUGX | 55035 | Prairie Union Grain Cars | Yes |   | 235215 | Heat recorded on the valve itself | BV-4100-20 | 2300213 | Control valve | 2023-08-03 |
| PUGX | 593698 | Prairie Union Grain Cars | Yes |   | 235215 | Body casting CB-1102 serial 2300313, in emergency portion EP-4100-1 serial 2300313; body casting CB-1101 serial 2300320, in service portion SP-4100-1 serial 2300320; heat recorded on the valve itself | BV-4100-20 | 2300210 | Control valve | 2023-08-10 |
| TFKX | 7027 | Three Forks Car Leasing | Yes |   | 235215 | Body casting CB-1101 serial 2300321, in service portion SP-4100-1 serial 2300321; heat recorded on the valve itself | BV-4100-20 | 2300211 | Control valve | 2025-09-22 |
| TFKX | 34403 | Three Forks Car Leasing | Yes |   | 231005 | Body casting CB-1101 serial 2300337, in service portion SP-4100-1 serial 2300337; heat recorded on the valve itself | BV-4100-20 | 2300222 | Control valve | 2025-09-15 |
| TFKX | 47495 | Three Forks Car Leasing | Yes |   | 235215 | Heat recorded on the valve itself | BV-5200-10 | 2300099 | Control valve | 2023-06-05 |
| TFKX | 94614 | Three Forks Car Leasing | Yes | TRACE's unit record still shows an earlier owner, Northern Lakes Chemical Transport. | 235504 | Body casting CB-1202 serial 2300116, in emergency portion EP-5200-1 serial 2300116 | BV-5200-10 | 2300106 | Control valve | 2023-10-23 |
| TFKX | 161696 | Three Forks Car Leasing | Yes |   | 235215 | Body casting CB-1101 serial 2300319, in service portion SP-4100-1 serial 2300319; body casting CB-1102 serial 2300312, in emergency portion EP-4100-1 serial 2300312; heat recorded on the valve itself | BV-4100-20 | 2300209 | Control valve | 2023-07-24 |
| TFKX | 190868 | Three Forks Car Leasing | Yes |   | 235215 | Body casting CB-1201 serial 2300108, in service portion SP-5200-1 serial 2300108; body casting CB-1202 serial 2300111, in emergency portion EP-5200-1 serial 2300111 | BV-5200-10 | 2300101 | Control valve | 2023-07-18 |
| TFKX | 193703 | Three Forks Car Leasing | Yes |   | 231005 | Body casting CB-1202 serial 2300115, in emergency portion EP-5200-1 serial 2300115; heat recorded on the valve itself | BV-5200-10 | 2300105 | Control valve | 2023-09-20 |
| TFKX | 343016 | Three Forks Car Leasing | Yes |   | 235504 | Body casting CB-1102 serial 2300336, in emergency portion EP-4100-1 serial 2300336; body casting CB-1101 serial 2300341, in service portion SP-4100-1 serial 2300341 | BV-4100-20 | 2300223 | Control valve | 2023-11-21 |
| TFKX | 346459 | Three Forks Car Leasing | Yes |   | 235504 | Body casting CB-1101 serial 2300344, in service portion SP-4100-1 serial 2300344; body casting CB-1102 serial 2300339, in emergency portion EP-4100-1 serial 2300339; heat recorded on the valve itself | BV-4100-20 | 2300225 | Control valve | 2024-01-23 |
| TFKX | 407790 | Cardinal Hopper Trust | Yes | Owner is not the usual one for TFKX cars (Three Forks Car Leasing). | 235215 | Body casting CB-1202 serial 2300110, in emergency portion EP-5200-1 serial 2300110; body casting CB-1201 serial 2300107, in service portion SP-5200-1 serial 2300107 | BV-5200-10 | 2300100 | Control valve | 2023-06-19 |
| TFKX | 438980 | Three Forks Car Leasing | Yes |   | 231005 | Body casting CB-1101 serial 2300331, in service portion SP-4100-1 serial 2300331; body casting CB-1102 serial 2300325, in emergency portion EP-4100-1 serial 2300325; heat recorded on the valve itself | BV-4100-24 | 2300102 | Control valve | 2023-10-20 |

**Sheet: Cars left off**

| Reporting mark | Car number | Car owner | Why it is not on the list | Detail | Heat | Since |
|---|---|---|---|---|---|---|
| CHTX | 272589 | Cardinal Hopper Trust | Heat withdrawn from recall | Valve BV-4100-20 serial 2300230 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| CHTX | 427937 | Cardinal Hopper Trust | Heat withdrawn from recall | Valve BV-4100-20 serial 2300232 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| CHTX | 567387 | Cardinal Hopper Trust | Heat withdrawn from recall | Valve BV-4100-24 serial 2300109 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| DLC | 91277 | Delmar Coastal Railroad | Heat withdrawn from recall | Valve BV-5200-10 serial 2300108 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| DLC | 370461 | Delmar Coastal Railroad | Heat withdrawn from recall | Valve BV-4100-20 serial 2300231 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| GBKX | 1458 | Great Basin Car Company | Recalled portion taken out | Valve BV-4100-20 serial 2300207 is still on the car, but portion EP-4100-1 serial 2300310 with the recalled casting came out. | 235215 | 2026-02-11 |
| GBKX | 2737 | Great Basin Car Company | Heat withdrawn from recall | Valve BV-4100-20 serial 2300234 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| GBKX | 21957 | Great Basin Car Company | Valve moved to another car | Valve BV-4100-20 serial 2300222 came off and is now on TFKX 34403, which is on the list. | 231005 | 2025-05-19 |
| GBKX | 208597 | Great Basin Car Company | Heat withdrawn from recall | Valve BV-4100-20 serial 2400237 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| LMVR | 20943 | Lake &amp; Mon Valley Railroad | Heat withdrawn from recall | Valve BV-5200-10 serial 1600003 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| NLCX | 7585 | Northern Lakes Chemical Transport | Heat withdrawn from recall | Valve BV-4100-20 serial 2300229 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| OBTY | 47706 | Ohio Bend Terminal Railway | Recalled portion taken out | Valve BV-4100-20 serial 2300220 is still on the car, but portion EP-4100-1 serial 2300330 with the recalled casting came out. | 231005 | 2026-04-22 |
| OBTY | 82805 | Ohio Bend Terminal Railway | Heat withdrawn from recall | Valve BV-4100-20 serial 2400236 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| OBTY | 96280 | Ohio Bend Terminal Railway | Valve moved to another car | Valve BV-4100-24 serial 2300108 came off and is now on DLC 5791, which is on the list. | 235504 | 2025-11-19 |
| PUGX | 16430 | Prairie Union Grain Cars | Recalled portion taken out | Valve BV-4100-24 serial 2300103 is still on the car, but portion SP-4100-1 serial 2300332 with the recalled casting came out. | 231005 | 2026-03-18 |
| TFKX | 1269 | Three Forks Car Leasing | Heat withdrawn from recall | Valve BV-4100-20 serial 2400235 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| TFKX | 143636 | Three Forks Car Leasing | Valve moved to another car | Valve BV-4100-20 serial 2300211 came off and is now on TFKX 7027, which is on the list. | 235215 | 2025-08-18 |
| TFKX | 253845 | Three Forks Car Leasing | Heat withdrawn from recall | Valve BV-4100-24 serial 2300110 has metal from heat 235717 (Monessen) only. That heat was taken out of the recall. | 235717 | 2026-07-02 |
| TFKX | 479703 | Three Forks Car Leasing | Valve moved to another car | Valve BV-4100-20 serial 2300208 came off and is now on GBKX 8340, which is on the list. | 235215 | 2025-10-02 |

**Sheet: Parts not on a car**

| Part number | Serial number | Description | Recalled heat | Status in TRACE | Site | Status date | Note |
|---|---|---|---|---|---|---|---|
| EP-4100-1 | 2300310 | Emergency portion, 4100 | 235215 | In stock | Turtle Creek | 2023-04-08 | Came out of a valve on 11 February 2026. Its status was not updated then, so check it really is in stock. |
| BV-4100-20 | 2300212 | Control valve, freight, std | 235215 | In stock | Turtle Creek | 2023-05-19 | Never been on a car. |
| SP-4100-1 | 2300332 | Service portion, 4100 | 231005 | In stock | Turtle Creek | 2023-07-12 | Came out of a valve on 18 March 2026. Its status was not updated then, so check it really is in stock. |
| EP-4100-1 | 2300330 | Emergency portion, 4100 | 231005 | In stock | Turtle Creek | 2023-07-22 | Came out of a valve on 22 April 2026. Its status was not updated then, so check it really is in stock. |
| BV-4100-24 | 2300105 | Control valve, freight, long car | 235504 | In stock | Turtle Creek | 2023-08-31 | Never been on a car. |
| BV-5200-10 | 2200090 | Control valve, truck mounted | 235504 | Scrapped |   | 2024-04-06 | Emergency portion EP-5200-1 serial 2300118 with the recalled casting is recorded into this valve on 15 April 2024, nine days after the valve was scrapped. One of the two records is wrong. Find the portion. |
| EP-4100-1 | 2300340 | Emergency portion, 4100 | 235504 | In stock | Turtle Creek | 2023-10-24 | Came out of a valve on 28 November 2025. Its status was not updated then, so check it really is in stock. |

**Sheet: Recall query**

- SQL Server query behind the tab Cars RC-2026-004. For another recall change the recall number.
- Checked against the 6 July copy in SQLite form: 28 cars, 2 of them doubtful. Not run on the server.
- -- Cars that carry metal from the recalled heats today, and who owns them.
- -- Today = RemovedDt is empty, both in UnitGenealogy and in Installation.
- -- Open build records, with the number of assemblies each component is open in.
- -- It should always be 1. Since 27 June 2026 nothing enforces that.
- SELECT ChildUnitId, ParentUnitId, COUNT(\*) OVER (PARTITION BY ChildUnitId) AS OpenIn
- INTO   #openlink
- FROM   core.UnitGenealogy
- WHERE  RemovedDt IS NULL;
- WITH suspect AS (
- -- steps 1 and 2: live heats of the recall, and every unit made from them
- SELECT h.HeatNo, lc.UnitId AS StartUnitId, lc.UnitId, 0 AS Doubtful
- FROM   qa.Recall r
- JOIN   qa.RecallHeatLot rh    ON rh.RecallId = r.RecallId AND rh.WithdrawnDt IS NULL
- JOIN   core.HeatLot h         ON h.HeatLotId = rh.HeatLotId
- JOIN   ops.LotConsumption lc  ON lc.HeatLotId = rh.HeatLotId
- WHERE  r.RecallNo = 'RC-2026-004'
- UNION ALL
- -- step 3: climb to whatever each unit is built into now, level by level
- SELECT s.HeatNo, s.StartUnitId, g.ParentUnitId,
- CASE WHEN s.Doubtful = 1 OR g.OpenIn &gt; 1 THEN 1 ELSE 0 END
- FROM   suspect s
- JOIN   #openlink g            ON g.ChildUnitId = s.UnitId
- )
- -- steps 4 and 5: the car it is on now, and the owner of that car
- SELECT c.ReportingMark, c.CarNumber, o.CustomerName AS CarOwner,
- v.PartNo, v.SerialNo, i.InstalledDt,
- COUNT(DISTINCT s.StartUnitId) AS RecalledUnits,
- MIN(s.Doubtful) AS Doubtful      -- 1 = every trace to this car runs through a part recorded in two places
- FROM   suspect s
- JOIN   field.Installation i   ON i.UnitId = s.UnitId AND i.RemovedDt IS NULL
- JOIN   core.Unit v            ON v.UnitId = i.UnitId
- JOIN   field.Car c            ON c.CarId = i.CarId
- JOIN   ref.Customer o         ON o.CustomerId = c.OwnerCustomerId
- GROUP BY c.ReportingMark, c.CarNumber, o.CustomerName, v.PartNo, v.SerialNo, i.InstalledDt
- ORDER BY c.ReportingMark, c.CarNumber;

## TRACE\_Data\_Model\_2026-07-06.pdf

[Open the file](output/TRACE_Data_Model_2026-07-06.pdf) · PDF, 139 KB

```
--- page 1 of 7 ---
What TRACE keeps track of, and how to get from a heat number to a car
LEGEND  How to read a line
Company
Rail car
owns
Mark at the car end: a company owns none, one or many cars.
Mark at the company end: a car belongs to exactly one company.
exactly one
none or one
none, one or many
Marks are Information Engineering
(crow's foot) notation.
the road from a heat to a car and its owner
N
the database does not check this link; it is matched by
P
the database checks only some rows of this link
the mark and number the railroad sent
A line with no letter is guaranteed by the database. Lines count all history, not only today.
Sheets 2 to 7 also tell identifying (solid) from non-identifying (dashed) lines. Not shown: holds, nonconformances.
Database
TRACE  (PGHSQL-TRC01\PROD)
Subject area
Overview
As-of date / release
6 July 2026  /  7.4.0
Sheet
1 of 7
Author
Heat
one batch of metal, with the
heat number stamped on it
detail: sheet 2
Part
one item with a serial number:
casting, valve, wheelset, bearing ...
detail: sheet 2
Rail car
reporting mark and number,
for example TFKX 407790
detail: sheet 5
Company
a car owner or a customer,
or both
detail: sheet 7
Recall
names the bad heats
detail: sheet 6
Part number
the design and its revision
detail: sheet 3
Test
one test on one part
detail: sheet 4
Inspection report
sent in by a railroad
detail: sheet 5
Shop visit
one car in for work
detail: sheet 5
Foundry or mill
who poured the metal
detail: sheet 2
Shipment
parts sent out together
detail: sheet 4
Warranty claim
one failed part, one claim
detail: sheet 5
P
N
P
is used to make
is fitted to
owns
covers
supplies
is the design of
goes through
is described in
goes in for
carries
is claimed on
files
is sent
is built into
a bigger part
1
2
3
4
5
How to get from a heat number to a car
Follow the thick line above, 1 to 5. A real one from recall RC-2026-004, as it stood on 6 July 2026:
1
Start with the heat
Heat 235215
Monessen Ductile Castings
Ask for the foundry as well as the number.
Foundries use each other's heat numbers.
2
Find the parts made from it
Body casting CB-1201
serial 2300107
One heat makes many parts; this is one of 21.
Write down part number and serial number.
Serials start over for every part number.
3
See what each part is inside
Service portion SP-5200-1
serial 2300107
and that is inside
Control valve BV-5200-10
serial 2300100
Keep going until nothing bigger turns up. Skip
anything with a removed date: it has come
out.
4
Find the car it is on now
TFKX 407790
fitted 19 June 2023
Again, skip anything with a removed date. A
valve can have been on other cars before.
5
Look up who owns the car
Cardinal Hopper Trust
Do not go by the mark. Most TFKX cars
belong to Three Forks Car Leasing. This one
does not.
Do this for all three recalled heats and you get 28 cars, owned by 8 companies. On 2 of the 28 the records disagree, so look at both.
The full list, with a note on every doubtful car, is the tab "Cars RC-2026-004" in the dictionary workbook.

--- page 2 of 7 ---
TRACE data model: Units and material
LEGEND  Information Engineering (crow's foot) notation
one and only one
zero or one
zero, one or many
identifying (part of child's key)
non-identifying
Inner mark is the maximum, outer mark the minimum.
Not in the published symbol set:
N
NOT guaranteed by the database: code or habit only
P
PARTLY guaranteed: some rows are never checked
no letter: guaranteed by an enabled foreign key
R001
number of the row in the Relationships tab
Verb phrases read from parent (the "one" end) to child.
Each relationship is drawn once, on the child's home sheet.
PK
primary key (bold, above the rule)
AK
in a unique key
FK
in a foreign key
(FK)
points at a table, no key enforces it
small box: table from another sheet,
may be repeated to keep lines short
subtypes, not exclusive (no X):
a unit may be in none, one or several
NOTES
Serial numbers start again for every part number. Identify a unit by PartNo and SerialNo
together, or by UnitId.
Heat numbers repeat between foundries. Identify a heat by SupplierId and HeatNo together.
RemovedDt empty in UnitGenealogy means still built in. The trigger that kept a component in
one assembly has been off since 27 June 2026; 9 components are open in two.
Wheelset BackToBackMm holds inches before 1 March 2021, millimetres from that date.
R004: 1,178 units point at a purged work order. R025: 37 rows name a heat lot not on file.
Database
TRACE  (PGHSQL-TRC01\PROD)
Subject area
Units and material
As-of date / release
6 July 2026  /  7.4.0
Sheet
2 of 7
Author
ref.Supplier
SupplierId
int
not null
PK
ErpVendorNo
varchar(10)
not null
AK
SupplierName
varchar(80)
not null
ApprovalStatusCd
varchar(4)
not null
(FK)
ApprovedThruDt
date
null
core.HeatLot
HeatLotId
int
not null
PK
SupplierId
int
not null
FK AK
HeatNo
varchar(16)
not null
AK
MaterialSpecCd
varchar(8)
not null
(FK)
PourDt
date
null
ReceivedDt
date
not null
ReceivedSiteCd
char(4)
not null
FK
ReceivedByUserId
int
not null
FK
CertDocNo
varchar(24)
null
LegacyLotId
int
null
ops.LotConsumption
UnitId
int
not null
PK FK
HeatLotId
int
not null
PK FK
ConsumedDt
date
not null
QtyConsumed
decimal(9,3)
not null
UomCd
varchar(3)
not null
core.Unit
UnitId
int
not null
PK
SerialNo
varchar(30)
not null
AK
PartNo
varchar(18)
not null
FK AK
RevCd
varchar(3)
not null
FK
MfgSiteCd
char(4)
not null
FK
BuiltDt
date
not null
WorkOrderId
int
null
(FK)
CurrentCustomerId
int
not null
FK
CreatedDt
datetime2(3)
not null
core.UnitStatus
UnitId
int
not null
PK FK
StatusCd
varchar(4)
not null
(FK)
LocationSiteCd
char(4)
null
FK
ChangedByUserId
int
not null
FK
ChangedDt
datetime2(3)
not null
SysStartTime
datetime2(3)
not null
SysEndTime
datetime2(3)
not null
core.UnitGenealogy
ParentUnitId
int
not null
PK FK
ChildUnitId
int
not null
PK FK
AssembledDt
date
not null
PK
RemovedDt
date
null
PositionCd
varchar(4)
null
(FK)
AssembledByUserId
int
not null
FK
core.ValveUnit
UnitId
int
not null
PK FK
BrakeTypeCd
varchar(4)
not null
(FK)
PortionCd
char(1)
null
COTSDueDt
date
null
core.WheelsetUnit
UnitId
int
not null
PK FK
WheelDiaIn
decimal(6,3)
not null
BackToBackMm
decimal(8,3)
not null
GaugeCd
varchar(4)
not null
(FK)
MountPressDt
date
not null
core.BearingUnit
UnitId
int
not null
PK FK
BearingClassCd
varchar(4)
not null
(FK)
GreaseTypeCd
varchar(4)
null
LateralPlayIn
decimal(6,4)
not null
core.SensorUnit
UnitId
int
not null
PK FK
FirmwareVer
varchar(12)
not null
RadioId
varchar(16)
not null
BatteryInstallDt
date
null
ref.CodeValue
CodeSetNm = 'SUPP_APPR', CodeVal
home: sheet 7
ref.Site
key: SiteCd
home: sheet 7
sec.AppUser
key: UserId
home: sheet 7
ref.CodeValue
CodeSetNm = 'MATL', CodeVal
home: sheet 7
eng.PartRevision
key: PartNo, RevCd
home: sheet 3
ops.WorkOrder
key: WorkOrderId
home: sheet 4
ref.Customer
key: CustomerId
home: sheet 7
ref.Site
key: SiteCd
home: sheet 7
ref.Site
key: SiteCd
home: sheet 7
sec.AppUser
key: UserId
home: sheet 7
ref.CodeValue
CodeSetNm = 'UNIT_STAT', CodeVal
home: sheet 7
sec.AppUser
key: UserId
home: sheet 7
ref.CodeValue
CodeSetNm = 'ASM_POS', CodeVal
home: sheet 7
ref.CodeValue
CodeSetNm = 'BRAKE', CodeVal
home: sheet 7
ref.CodeValue
CodeSetNm = 'GAUGE', CodeVal
home: sheet 7
ref.CodeValue
CodeSetNm = 'BRG_CLASS', CodeVal
home: sheet 7
N
N
P
N
N
N
N
N
N
R005 has
valve details in
R007 has
wheelset details in
R009 has
bearing details in
R011 has
sensor details in
R026 explains approval
R020 supplies
R021 receives
R022 books in
R023 explains material
R025 is used up in
R024 is made from
R001 is built as
R004 produces
R003 is current
customer for
R002 makes
R013 is where
unit sits in
R014 last
changed
R015 explains status
R012 has its current status in
R018 recorded
R019 explains position
R016 as the assembly, contains
R017 as the component, is built in by
R006 explains brake type
R008 explains gauge
R010 explains bearing class

--- page 3 of 7 ---
TRACE data model: Parts and test procedures
LEGEND  Information Engineering (crow's foot) notation
one and only one
zero or one
zero, one or many
identifying (part of child's key)
non-identifying
Inner mark is the maximum, outer mark the minimum.
Not in the published symbol set:
N
NOT guaranteed by the database: code or habit only
P
PARTLY guaranteed: some rows are never checked
no letter: guaranteed by an enabled foreign key
R001
number of the row in the Relationships tab
Verb phrases read from parent (the "one" end) to child.
Each relationship is drawn once, on the child's home sheet.
PK
primary key (bold, above the rule)
AK
in a unique key
FK
in a foreign key
(FK)
points at a table, no key enforces it
small box: table from another sheet,
may be repeated to keep lines short
NOTES
Units and work orders point at a part revision (PartNo and RevCd together), never at eng.Part
directly.
BomLine is the engineering design. For what a given unit really contains, use
core.UnitGenealogy on sheet 2.
The wheelset bills of material list two bearings (RB-K-65 and RB-K-65S) with quantity 2 each.
A wheelset has two bearings in all, so these are alternatives. TRACE does not mark them as
such.
TestProcedure: one row per revision. RetiredDt empty means the revision is in force.
Database
TRACE  (PGHSQL-TRC01\PROD)
Subject area
Parts and test procedures
As-of date / release
6 July 2026  /  7.4.0
Sheet
3 of 7
Author
eng.Part
PartNo
varchar(18)
not null
PK
PartDesc
varchar(80)
not null
PartClassCd
varchar(4)
not null
(FK)
UomCd
varchar(3)
not null
SmartInd
bit
not null
FamilyId
int
null
DrawingNo
varchar(20)
null
StatusCd
varchar(4)
not null
(FK)
eng.PartRevision
PartNo
varchar(18)
not null
PK FK
RevCd
varchar(3)
not null
PK
EffectiveDt
date
not null
SupersededDt
date
null
EcoNo
varchar(12)
null
ApprovedByUserId
int
not null
FK
eng.BomLine
ParentPartNo
varchar(18)
not null
PK FK
ParentRevCd
varchar(3)
not null
PK FK
LineNo
smallint
not null
PK
ChildPartNo
varchar(18)
not null
FK
QtyPer
decimal(9,3)
not null
FindNo
varchar(6)
null
eng.PartProcedure
PartNo
varchar(18)
not null
PK FK
ProcedureNo
varchar(12)
not null
PK FK
RevNo
smallint
not null
PK FK
SampleRatePct
decimal(5,2)
not null
eng.TestProcedure
ProcedureNo
varchar(12)
not null
PK
RevNo
smallint
not null
PK
ProcedureTitle
varchar(80)
not null
EffectiveDt
date
not null
RetiredDt
date
null
BenchTypeCd
varchar(4)
not null
(FK)
eng.TestCharacteristic
ProcedureNo
varchar(12)
not null
PK FK
RevNo
smallint
not null
PK FK
CharSeq
smallint
not null
PK
CharName
varchar(60)
not null
LowerLimit
decimal(12,4) null
UpperLimit
decimal(12,4) null
UomCd
varchar(6)
not null
ref.CodeValue
CodeSetNm = 'PART_CLASS', CodeVal
home: sheet 7
ref.CodeValue
CodeSetNm = 'PART_STAT', CodeVal
home: sheet 7
sec.AppUser
key: UserId
home: sheet 7
ref.CodeValue
CodeSetNm = 'BENCH', CodeVal
home: sheet 7
N
N
N
R027 explains class
R028 explains status
R029 is released as
R030 approves
R031 is assembled from
R032 is called for on
R033 must pass
R034 is required by
R035 explains bench type
R036 measures

--- page 4 of 7 ---
TRACE data model: Manufacturing, test and shipping
LEGEND  Information Engineering (crow's foot) notation
one and only one
zero or one
zero, one or many
identifying (part of child's key)
non-identifying
Inner mark is the maximum, outer mark the minimum.
Not in the published symbol set:
N
NOT guaranteed by the database: code or habit only
P
PARTLY guaranteed: some rows are never checked
no letter: guaranteed by an enabled foreign key
R001
number of the row in the Relationships tab
Verb phrases read from parent (the "one" end) to child.
Each relationship is drawn once, on the child's home sheet.
PK
primary key (bold, above the rule)
AK
in a unique key
FK
in a foreign key
(FK)
points at a table, no key enforces it
small box: table from another sheet,
may be repeated to keep lines short
NOTES
R047: TesterId is the badge number, not the employee id. The description stored in the
database says otherwise and is wrong.
R044: 185 test runs have no RevNo, so the key is skipped; 41 of them name a procedure that
is not on file.
R049: CharSeq alone is not enough. Procedure and revision come from the test run.
Work orders closed over seven years ago are deleted; test runs lose the link.
A shipment's customer is who it was sent to. The car owner is on sheet 5.
Database
TRACE  (PGHSQL-TRC01\PROD)
Subject area
Manufacturing, test and shipping
As-of date / release
6 July 2026  /  7.4.0
Sheet
4 of 7
Author
ops.WorkOrder
WorkOrderId
int
not null
PK
WorkOrderNo
varchar(12)
not null
AK
SiteCd
char(4)
not null
FK
PartNo
varchar(18)
not null
FK
RevCd
varchar(3)
not null
FK
OrderQty
int
not null
StatusCd
varchar(4)
not null
(FK)
ErpSalesOrderNo
varchar(10)
null
OpenedDt
date
not null
ClosedDt
date
null
ops.WorkOrderOperation
WorkOrderId
int
not null
PK FK
OpSeq
smallint
not null
PK
WorkCenterId
int
not null
FK
OpDesc
varchar(60)
not null
StdMinutes
decimal(7,2)
not null
CompletedDt
datetime2(3)
null
ops.WorkCenter
WorkCenterId
int
not null
PK
SiteCd
char(4)
not null
FK AK
WorkCenterCd
varchar(8)
not null
AK
WorkCenterNm
varchar(50)
not null
ActiveInd
bit
not null
ops.TestRun
TestRunId
int
not null
PK
UnitId
int
not null
FK
SiteCd
char(4)
not null
FK
ProcedureNo
varchar(12)
not null
FK
RevNo
smallint
null
FK
WorkOrderId
int
null
FK
OpSeq
smallint
null
FK
TesterId
int
not null
(FK)
TestedDt
datetime2(3)
not null
ResultCd
char(1)
not null
ops.TestReading
TestRunId
int
not null
PK FK
CharSeq
smallint
not null PK (FK)
ReadingVal
decimal(12,4) not null
PassInd
bit
not null
ops.Shipment
ShipmentId
int
not null
PK
ShipmentNo
varchar(12)
not null
AK
FromSiteCd
char(4)
not null
FK
CustomerId
int
not null
FK
ShippedDt
date
null
BolNo
varchar(20)
null
CarrierNm
varchar(60)
null
ops.ShipmentUnit
ShipmentId
int
not null
PK FK
UnitId
int
not null
PK FK
CartonNo
varchar(12)
null
eng.PartRevision
key: PartNo, RevCd
home: sheet 3
ref.Site
key: SiteCd
home: sheet 7
ref.CodeValue
CodeSetNm = 'WO_STAT', CodeVal
home: sheet 7
ref.Site
key: SiteCd
home: sheet 7
core.Unit
key: UnitId
home: sheet 2
eng.TestProcedure
key: ProcedureNo, RevNo
home: sheet 3
hr.Employee
key: BadgeNo
home: sheet 7
ref.Site
key: SiteCd
home: sheet 7
eng.TestCharacteristic
key: ProcedureNo, RevNo, CharSeq
home: sheet 3
ref.Site
key: SiteCd
home: sheet 7
ref.Customer
key: CustomerId
home: sheet 7
core.Unit
key: UnitId
home: sheet 2
N
P
N
N
R038 is ordered on
R039 runs
R040 explains status
R041 is routed through
R042 performs
R037 contains
R045 includes
R043 is tested in
R044 is followed in
R047 performs
R046 hosts
R048 records
R049 sets the limits for
R050 sends out
R051 is sent
R052 carries
R053 travels on

--- page 5 of 7 ---
TRACE data model: Cars, field work and claims
LEGEND  Information Engineering (crow's foot) notation
one and only one
zero or one
zero, one or many
identifying (part of child's key)
non-identifying
Inner mark is the maximum, outer mark the minimum.
Not in the published symbol set:
N
NOT guaranteed by the database: code or habit only
P
PARTLY guaranteed: some rows are never checked
no letter: guaranteed by an enabled foreign key
R001
number of the row in the Relationships tab
Verb phrases read from parent (the "one" end) to child.
Each relationship is drawn once, on the child's home sheet.
PK
primary key (bold, above the rule)
AK
in a unique key
FK
in a foreign key
(FK)
points at a table, no key enforces it
small box: table from another sheet,
may be repeated to keep lines short
NOTES
A unit is on a car today when its Installation row has RemovedDt empty. Two unique indexes
back this up: one open row per unit, and one per car and position.
OwnerCustomerId is who owns the car. The reporting mark does not tell you the owner, and
Unit.CurrentCustomerId is out of date for 62 of 1,108 units on cars.
R061: match mark and number through field.fn_CarNumber. 58 of 1,260 reports match no car.
R072: a serial number without its part number does not identify a unit.
R075: 24 legacy claims (LC...) name a unit that is not in TRACE. R069: 0 means no
replacement.
Database
TRACE  (PGHSQL-TRC01\PROD)
Subject area
Cars, field work and claims
As-of date / release
6 July 2026  /  7.4.0
Sheet
5 of 7
Author
field.Car
CarId
int
not null
PK
ReportingMark
varchar(4)
not null
AK
CarNumber
int
not null
AK
CarTypeCd
varchar(4)
not null
(FK)
OwnerCustomerId
int
not null
FK
BuiltYr
smallint
null
field.InspectionReport
InspectionReportId
int
not null
PK
SourceRailroadNm
varchar(40)
not null
CarInitial
char(4)
not null
(FK)
CarNo
char(6)
not null
(FK)
InspectedDt
date
not null
DefectCd
varchar(4)
null
(FK)
PositionCd
varchar(4)
null
(FK)
RemarkTxt
varchar(200)
null
LoadedDt
datetime2(3)
not null
NcrNo
varchar(12)
null
(FK)
field.Installation
InstallationId
int
not null
PK
UnitId
int
not null
FK
CarId
int
not null
FK
PositionCd
varchar(4)
not null
(FK)
InstalledDt
date
not null
InstalledSiteCd
char(4)
null
FK
RemovedDt
date
null
RemovalReasonCd
varchar(4)
null
(FK)
field.ShopVisit
ShopVisitId
int
not null
PK
CarId
int
not null
FK
SiteCd
char(4)
not null
FK
InDt
date
not null
OutDt
date
null
InvoiceNo
varchar(12)
null
field.ShopVisitAction
ShopVisitId
int
not null
PK FK
ActionSeq
smallint
not null
PK
ActionCd
varchar(4)
not null
(FK)
UnitId
int
null
FK
ReplacementUnitId
int
not null
(FK)
LaborHrs
decimal(5,2)
null
field.ReturnAuth
ReturnAuthId
int
not null
PK
RaNo
varchar(12)
not null
AK
CustomerId
int
not null
FK
PartNo
varchar(18)
null
(FK)
SerialNo
varchar(20)
null
(FK)
StatusCd
varchar(4)
not null
(FK)
IssuedDt
date
not null
ReceivedDt
date
null
field.WarrantyClaim
ClaimId
int
not null
PK
ClaimNo
varchar(12)
not null
AK
CustomerId
int
not null
FK
UnitId
int
not null
FK
ReturnAuthId
int
null
FK AK
FailureDt
date
not null
ReceivedDt
date
not null
ClaimAmt
decimal(10,2) not null
StatusCd
varchar(4)
not null
(FK)
ref.Customer
key: CustomerId
home: sheet 7
ref.CodeValue
CodeSetNm = 'CAR_TYPE', CodeVal
home: sheet 7
qa.Nonconformance
join on: NcrNo
home: sheet 6
ref.CodeValue
CodeSetNm = 'DEFECT', CodeVal
home: sheet 7
ref.CodeValue
CodeSetNm = 'CAR_POS', CodeVal
home: sheet 7
core.Unit
key: UnitId
home: sheet 2
ref.Site
key: SiteCd
home: sheet 7
ref.CodeValue
CodeSetNm = 'CAR_POS', CodeVal
home: sheet 7
ref.CodeValue
CodeSetNm = 'DEFECT', CodeVal
home: sheet 7
ref.Site
key: SiteCd
home: sheet 7
core.Unit
key: UnitId
home: sheet 2
core.Unit
key: UnitId
home: sheet 2
ref.CodeValue
CodeSetNm = 'SHOP_ACT', CodeVal
home: sheet 7
ref.Customer
key: CustomerId
home: sheet 7
core.Unit
join on: PartNo, SerialNo
home: sheet 2
ref.CodeValue
CodeSetNm = 'RA_STAT', CodeVal
home: sheet 7
ref.Customer
key: CustomerId
home: sheet 7
core.Unit
key: UnitId
home: sheet 2
ref.CodeValue
CodeSetNm = 'CLM_STAT', CodeVal
home: sheet 7
N
N
N
N
N
N
N
N
N
N
N
N
P
R054 owns
R055 explains car type
R062 is cited on
R063 explains defect
R064 explains position
R056 is fitted by
R059 explains position
R060 explains
removal reason
R058 does the work of
R057 carries
R061 is described in
R065 goes in for
R067 consists of
R066 hosts
R068 as the unit
worked on, is in
R069 as the
replacement, goes on in
R070 explains action
R071 is issued
R072 is named on
R073 explains status
R076 is settled by
R074 files
R077 explains status
R075 is claimed on

--- page 6 of 7 ---
TRACE data model: Quality and recalls
LEGEND  Information Engineering (crow's foot) notation
one and only one
zero or one
zero, one or many
identifying (part of child's key)
non-identifying
Inner mark is the maximum, outer mark the minimum.
Not in the published symbol set:
N
NOT guaranteed by the database: code or habit only
P
PARTLY guaranteed: some rows are never checked
no letter: guaranteed by an enabled foreign key
R001
number of the row in the Relationships tab
Verb phrases read from parent (the "one" end) to child.
Each relationship is drawn once, on the child's home sheet.
PK
primary key (bold, above the rule)
AK
in a unique key
FK
in a foreign key
(FK)
points at a table, no key enforces it
small box: table from another sheet,
may be repeated to keep lines short
arc: exactly one of the crossed
lines applies to each row
NOTES
RecallHeatLot (new in 7.4) says which heats a recall covers. Count rows with WithdrawnDt
empty. Recall.HeatLotId is the old single heat column: new recalls leave it empty and 7.5 is
due to drop it.
RecallUnit is filled nightly from the old column only. It is short for RC-2026-004 and empty for
RC-2026-005. Do not use it as the list of recalled units.
Hold.SubjectId is a unit, heat lot or shipment id depending on SubjectTypeCd (U, L, S). Type
K, kits, has had no table since 2022; 6 old rows remain.
NcrAction.OwnerId is a TRACE user, not a customer.
Database
TRACE  (PGHSQL-TRC01\PROD)
Subject area
Quality and recalls
As-of date / release
6 July 2026  /  7.4.0
Sheet
6 of 7
Author
qa.Nonconformance
NcrId
int
not null
PK
NcrNo
varchar(12)
not null
AK
UnitId
int
null
FK
HeatLotId
int
null
FK
FoundSiteCd
char(4)
not null
FK
FoundByUserId
int
not null
FK
FoundDt
date
not null
DefectCd
varchar(4)
not null
(FK)
DispositionCd
varchar(4)
null
(FK)
ClosedDt
date
null
qa.NcrAction
NcrId
int
not null
PK FK
ActionSeq
smallint
not null
PK
ActionTxt
varchar(200)
not null
OwnerId
int
not null
(FK)
DueDt
date
not null
DoneDt
date
null
qa.Recall
RecallId
int
not null
PK
RecallNo
varchar(12)
not null
AK
TitleTxt
varchar(100)
not null
HeatLotId
int
null
FK
SourceNcrId
int
null
FK
IssuedDt
date
not null
ClosedDt
date
null
qa.RecallHeatLot
RecallId
int
not null
PK FK
HeatLotId
int
not null
PK FK
AddedDt
date
not null
WithdrawnDt
date
null
qa.RecallUnit
RecallId
int
not null
PK FK
UnitId
int
not null
PK FK
AddedDt
date
not null
DispositionCd
varchar(4)
null
(FK)
ClosedDt
date
null
qa.Hold
HoldId
int
not null
PK
SubjectTypeCd
char(1)
not null
(FK)
SubjectId
int
not null
(FK)
ReasonTxt
varchar(120)
not null
PlacedByUserId
int
not null
FK
PlacedDt
datetime2(3)
not null
ReleasedByUserId
int
null
FK
ReleasedDt
datetime2(3)
null
core.Unit
key: UnitId
home: sheet 2
core.HeatLot
key: HeatLotId
home: sheet 2
ref.Site
key: SiteCd
home: sheet 7
sec.AppUser
key: UserId
home: sheet 7
ref.CodeValue
CodeSetNm = 'DEFECT', CodeVal
home: sheet 7
ref.CodeValue
CodeSetNm = 'NCR_DISP', CodeVal
home: sheet 7
sec.AppUser
key: UserId
home: sheet 7
core.HeatLot
key: HeatLotId
home: sheet 2
core.HeatLot
key: HeatLotId
home: sheet 2
core.Unit
key: UnitId
home: sheet 2
ref.CodeValue
CodeSetNm = 'RCL_DISP', CodeVal
home: sheet 7
core.Unit
key: UnitId
home: sheet 2
core.HeatLot
key: HeatLotId
home: sheet 2
ops.Shipment
key: ShipmentId
home: sheet 4
sec.AppUser
key: UserId
home: sheet 7
ref.CodeValue
CodeSetNm = 'HOLD_SUBJ', CodeVal
home: sheet 7
N
N
N
N
N
N
N
N
R078 is written up in
R079 is written up in
R080 is
where found
R081 finds
R082 explains defect
R083 explains disposition
R084 is corrected by
R085 is to carry out
R093 gives rise to
R092 was first named
in (old column)
R094 covers
R096 lists
R095 is recalled by
R097 is listed in
R098 explains outcome
R089 is held by (type L)
R088 is held by (type U)
R090 is held by (type S)
R086 places
R087 releases
R091 explains subject type

--- page 7 of 7 ---
TRACE data model: Reference data and people
LEGEND  Information Engineering (crow's foot) notation
one and only one
zero or one
zero, one or many
identifying (part of child's key)
non-identifying
Inner mark is the maximum, outer mark the minimum.
Not in the published symbol set:
N
NOT guaranteed by the database: code or habit only
P
PARTLY guaranteed: some rows are never checked
no letter: guaranteed by an enabled foreign key
R001
number of the row in the Relationships tab
Verb phrases read from parent (the "one" end) to child.
Each relationship is drawn once, on the child's home sheet.
PK
primary key (bold, above the rule)
AK
in a unique key
FK
in a foreign key
(FK)
points at a table, no key enforces it
small box: table from another sheet,
may be repeated to keep lines short
NOTES
Customer 0, ** UNASSIGNED **, is a real row. It means nobody has the unit yet. Leave it out
of customer counts.
A code column holds only the code. Join to CodeValue on the code set name as well: the
same letter means different things in different sets.
hr.Employee belongs to HR and lives in another database. Columns and types are as seen in
the 6 July copy; keys and empty rules were not scripted (n/k = not known).
One person can have several AppUser logins.
Database
TRACE  (PGHSQL-TRC01\PROD)
Subject area
Reference data and people
As-of date / release
6 July 2026  /  7.4.0
Sheet
7 of 7
Author
ref.Customer
CustomerId
int
not null
PK
ErpCustomerNo
varchar(10)
not null
AK
CustomerName
varchar(80)
not null
CustomerTypeCd
varchar(4)
not null
(FK)
ParentCustomerId
int
null
FK
CreditHoldInd
bit
not null
ActiveInd
bit
not null
ref.Site
SiteCd
char(4)
not null
PK
SiteName
varchar(60)
not null
SiteTypeCd
varchar(4)
not null
(FK)
CityNm
varchar(40)
not null
StateCd
char(2)
not null
TimeZoneNm
varchar(40)
not null
ActiveInd
bit
not null
ref.CodeValue
CodeSetNm
varchar(20)
not null
PK
CodeVal
varchar(8)
not null
PK
CodeDesc
varchar(80)
not null
SortSeq
smallint
not null
ActiveInd
bit
not null
sec.AppUser
UserId
int
not null
PK
LoginNm
varchar(40)
not null
AK
DisplayNm
varchar(60)
not null
EmployeeId
int
null
(FK)
RoleCd
varchar(8)
not null
(FK)
LastLoginDt
datetime2(3)
null
ActiveInd
bit
not null
hr.Employee
synonym for a table in HRMASTER
EmployeeId
int
n/k
join
BadgeNo
int
n/k
join
LastNm
varchar(40)
n/k
FirstNm
varchar(40)
n/k
SiteCd
char(4)
n/k
HireDt
date
n/k
TermDt
date
n/k
N
N
N
N
R099
is parent
company of
R100 explains customer type
R101 explains site type
R103 explains role
R102 signs in as
Where the tables on this sheet are used
Code sets in ref.CodeValue and the columns that use them
Parent
Child (relationship, sheet)
ref.Customer
core.Unit (R003, 2), ops.Shipment (R051, 4), field.Car (R054, 5), field.ReturnAuth (R071, 5),
field.WarrantyClaim (R074, 5), ref.Customer (R099, 7)
ref.Site
core.Unit (R002, 2), core.UnitStatus (R013, 2), core.HeatLot (R021, 2), ops.WorkCenter (R037,
4), ops.WorkOrder (R039, 4), ops.TestRun (R046, 4), ops.Shipment (R050, 4), field.Installation
(R058, 5), field.ShopVisit (R066, 5), qa.Nonconformance (R080, 6)
sec.AppUser
core.UnitStatus (R014, 2), core.UnitGenealogy (R018, 2), core.HeatLot (R022, 2),
eng.PartRevision (R030, 3), qa.Nonconformance (R081, 6), qa.NcrAction (R085, 6), qa.Hold
(R086, 6), qa.Hold (R087, 6)
hr.Employee
ops.TestRun (R047, 4), sec.AppUser (R102, 7)
Code set
Column (relationship, sheet)
Code set
Column (relationship, sheet)
APP_ROLE
sec.AppUser.RoleCd (R103, 7)
ASM_POS
core.UnitGenealogy.PositionCd (R019, 2)
BENCH
eng.TestProcedure.BenchTypeCd (R035, 3)
BRAKE
core.ValveUnit.BrakeTypeCd (R006, 2)
BRG_CLASS
core.BearingUnit.BearingClassCd (R010, 2)
CAR_POS
field.Installation.PositionCd (R059, 5)
field.InspectionReport.PositionCd (R064, 5)
CAR_TYPE
field.Car.CarTypeCd (R055, 5)
CLM_STAT
field.WarrantyClaim.StatusCd (R077, 5)
CUST_TYPE
ref.Customer.CustomerTypeCd (R100, 7)
DEFECT
field.Installation.RemovalReasonCd (R060, 5)
field.InspectionReport.DefectCd (R063, 5)
qa.Nonconformance.DefectCd (R082, 6)
GAUGE
core.WheelsetUnit.GaugeCd (R008, 2)
HOLD_SUBJ
qa.Hold.SubjectTypeCd (R091, 6)
MATL
core.HeatLot.MaterialSpecCd (R023, 2)
NCR_DISP
qa.Nonconformance.DispositionCd (R083, 6)
PART_CLASS
eng.Part.PartClassCd (R027, 3)
PART_STAT
eng.Part.StatusCd (R028, 3)
RA_STAT
field.ReturnAuth.StatusCd (R073, 5)
RCL_DISP
qa.RecallUnit.DispositionCd (R098, 6)
SHOP_ACT
field.ShopVisitAction.ActionCd (R070, 5)
SITE_TYPE
ref.Site.SiteTypeCd (R101, 7)
SUPP_APPR
ref.Supplier.ApprovalStatusCd (R026, 2)
UNIT_STAT
core.UnitStatus.StatusCd (R015, 2)
WO_STAT
ops.WorkOrder.StatusCd (R040, 4)
```
