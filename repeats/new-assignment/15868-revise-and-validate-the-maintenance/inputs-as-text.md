# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DOC-001\_Controlled\_Documents\_RevB.pdf

[Open the file](inputs/DOC-001_Controlled_Documents_RevB.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
DOC-001 Rev B   Controlled Documents
Page 1
DOC-001 Controlled Documents
Stono Ramp Equipment Services, LLC
Revision B, effective January 12, 2026. Approved: Joyce Bailey, General Manager
1. What this covers
Guides, procedures and forms that carry a document number. It sets how they are revised, checked and
released.
2. Revisions
Revision letters run A, B, C. Every release gets the next letter. The document number and the section
numbers stay the same from one revision to the next unless a section is added at the end.
Each changed paragraph, list item, figure or table row carries a change bar, a vertical line in the left
margin. Change bars show this revision only; take out the old ones. Turn off tracked changes and
remove comments before release.
The revision history gets one entry for each revision: letter, date, who prepared it, what changed by
section, and the change request (CR) numbers.
3. System documents
A guide to a computer system describes the system as it is running on the day of release. Requests that
are planned, deferred or withdrawn are left out. Where a request and the live configuration differ, write
down what the system does and list the difference as an open item.
Codes that have been retired stay in the guide, marked retired with the replacement code, for as long as
they can appear in an extract.
4. Validation record
A system document goes to approval with a validation record in Excel. The record covers:
a) Every field, code, status, role, setting and report definition in the document, checked against the
configuration export. For each: what the last revision said, what the system has, the result, and the CR
number if there is one. Results are Match, Corrected (the document was changed) or System (the
system needs action).
b) The latest issued report, worked out again from the extract by the definitions in the new revision.
Show each printed figure, the recomputed figure and the difference, with working formulas.
c) The latest extract, checked against the field rules and code tables. List exceptions by order number.
d) Open items, each with the person who should act.
5. File names
Document: number_Rev letter, for example MDR-G-01_RevC.docx. Validation record: the same name
followed by _VAL, for example MDR-G-01_RevC_VAL.xlsx.

--- page 2 of 2 ---
DOC-001 Rev B   Controlled Documents
Page 2
6. Approval
The preparer fills in name and preparation date. Leave the approval signature and effective date blank.
The General Manager signs and sets the effective date, and the old revision is then pulled from the shop
and the portal.
```

## Equipment\_Register\_2026-06-08.csv

[Open the file](inputs/Equipment_Register_2026-06-08.csv) · CSV table, 3 KB

| UNIT\_NO | EQ\_CLASS | CUST\_CODE | MAKE | MODEL | FUEL | YEAR | SERIAL | IN\_SVC\_DT | OUT\_SVC\_DT |
|---|---|---|---|---|---|---|---|---|---|
| TUG-01 | TUG | SNDP | Harlan | HTA50 | Gas | 2010 | 40812-H10 | 2023-02-10 |   |
| TUG-02 | TUG | ASHL | Harlan | HTA50 | Gas | 2013 | 66420-F13 | 2019-12-27 |   |
| TUG-03 | TUG | HBLN | TUG | MA50 | Diesel | 2017 | 20165-A17 | 2020-09-18 |   |
| TUG-04 | TUG | SNDP | Harlan | HTA50 | Gas | 2015 | 17429-H15 | 2022-10-19 |   |
| TUG-05 | TUG | SNDP | Harlan | HTA50 | Gas | 2016 | 31309-M16 | 2019-10-02 |   |
| TUG-06 | TUG | HBLN | TUG | MA50 | Diesel | 2004 | 74137-C04 | 2019-02-11 | 2026-05-19 |
| TUG-07 | TUG | SNDP | TUG | MA50 | Gas | 2012 | 25753-M12 | 2022-08-02 |   |
| TUG-08 | TUG | HBLN | Harlan | HTA50 | Gas | 2016 | 75082-F16 | 2021-12-02 |   |
| TUG-09 | TUG | ASHL | TUG | MA50 | Diesel | 2010 | 22836-D10 | 2020-08-20 |   |
| TUG-10 | TUG | HBLN | TUG | MA50 | Gas | 2010 | 15585-F10 | 2022-07-20 |   |
| TUG-11 | TUG | HBLN | TUG | MA50 | Gas | 2015 | 27479-F15 | 2021-09-10 |   |
| ETG-01 | ETG | ASHL | Charlatte | T135 | Electric | 2024 | 91745-D24 | 2025-11-13 |   |
| ETG-02 | ETG | SNDP | Charlatte | T135 | Electric | 2025 | 71824-M25 | 2025-11-12 |   |
| ETG-03 | ETG | HBLN | Charlatte | T135 | Electric | 2023 | 43943-C23 | 2025-11-22 |   |
| ETG-04 | ETG | SNDP | Charlatte | T135 | Electric | 2023 | 26506-D23 | 2025-11-11 |   |
| ETG-05 | ETG | HBLN | Charlatte | T135 | Electric | 2026 | 17844-D26 | 2026-05-11 |   |
| BLT-01 | BLT | ASHL | TUG | 660 | Diesel | 2014 | 94152-K14 | 2019-11-24 |   |
| BLT-02 | BLT | SNDP | TUG | 660 | Diesel | 2017 | 63880-B17 | 2019-01-26 |   |
| BLT-03 | BLT | HBLN | TUG | 660 | Gas | 2020 | 16749-K20 | 2023-09-08 |   |
| BLT-04 | BLT | HBLN | TUG | 660 | Gas | 2010 | 72620-K10 | 2020-08-07 |   |
| BLT-05 | BLT | ASHL | TUG | 660 | Diesel | 2014 | 44190-B14 | 2022-08-25 |   |
| BLT-06 | BLT | SNDP | Wollard | TC-886 | Diesel | 2019 | 38979-A19 | 2021-01-28 |   |
| BLT-07 | BLT | HBLN | TUG | 660 | Diesel | 2016 | 50424-K16 | 2021-09-23 |   |
| BLT-08 | BLT | HBLN | TUG | 660 | Gas | 2010 | 69426-B10 | 2020-06-10 |   |
| BLT-09 | BLT | HBLN | Wollard | TC-886 | Diesel | 2019 | 67102-D19 | 2023-04-03 |   |
| PBT-01 | PBT | HBLN | TUG | GT-35 | Diesel | 2019 | 85913-D19 | 2022-05-09 |   |
| PBT-02 | PBT | ASHL | Harlan | HTLPAG50 | Diesel | 2017 | 62401-K17 | 2023-10-10 |   |
| PBT-03 | PBT | HBLN | TUG | GT-35 | Diesel | 2015 | 42270-A15 | 2021-03-25 |   |
| PBT-04 | PBT | ASHL | TUG | GT-35 | Diesel | 2016 | 46770-F16 | 2021-12-07 |   |
| PBT-05 | PBT | SNDP | Harlan | HTLPAG50 | Diesel | 2021 | 40366-D21 | 2021-07-13 |   |
| GPU-01 | GPU | ASHL | TLD | GPU-409 | Diesel | 2016 | 60376-F16 | 2022-02-20 |   |
| GPU-02 | GPU | SNDP | Hobart | 90CX24 | Diesel | 2009 | 84995-F09 | 2021-03-17 |   |
| GPU-03 | GPU | HBLN | TLD | GPU-409 | Diesel | 2016 | 34980-A16 | 2020-05-10 |   |
| GPU-04 | GPU | SNDP | TLD | GPU-409 | Diesel | 2020 | 27074-A20 | 2020-04-22 |   |
| GPU-05 | GPU | SNDP | TLD | GPU-409 | Diesel | 2009 | 39861-B09 | 2022-10-26 |   |
| GPU-06 | GPU | ASHL | TLD | GPU-409 | Diesel | 2015 | 50972-C15 | 2020-05-19 |   |
| GPU-07 | GPU | ASHL | Hobart | 90CX24 | Diesel | 2018 | 18823-B18 | 2023-03-16 |   |
| ASU-01 | ASU | SNDP | TLD | ASU-600 | Diesel | 2016 | 73862-M16 | 2019-02-13 |   |
| ASU-02 | ASU | SNDP | TLD | ASU-600 | Diesel | 2010 | 10993-F10 | 2020-09-17 |   |
| ASU-03 | ASU | SNDP | TLD | ASU-600 | Diesel | 2019 | 65201-M19 | 2022-07-16 |   |
| LSV-01 | LSV | SNDP | Wollard | TLS-770 | Gas | 2017 | 33011-F17 | 2019-02-06 |   |
| LSV-02 | LSV | SNDP | Wollard | TLS-770 | Gas | 2015 | 45015-F15 | 2019-02-22 |   |
| CDL-01 | CDL | SNDP | JBT | Commander 15i | Diesel | 2015 | 75556-B15 | 2023-06-26 |   |
| CDL-02 | CDL | SNDP | JBT | Commander 15i | Diesel | 2015 | 44078-B15 | 2020-11-07 |   |

## M-2\_Fleet\_Availability\_2026-05.pdf

[Open the file](inputs/M-2_Fleet_Availability_2026-05.pdf) · PDF, 3 KB

```
Stono Ramp Equipment Services, LLC
M-2 Fleet Availability Report
Period: May 1 to May 31, 2026   |   Customers: all   |   Run: 2026-06-08 06:00
Class
Description
Units
Sched hrs
Down hrs
Avail %
Unsched
MTTR hrs
PM due PM on time
PM %
TUG
Baggage tractor, gas or diesel
11
6,580
180.9
97.3
19
4.9
6
3
50.0
ETG
Baggage tractor, electric
5
2,900
71.1
97.5
6
8.0
1
1
100.0
BLT
Belt loader
9
5,580
152.3
97.3
15
6.4
3
3
100.0
PBT
Pushback tractor
5
3,100
260.3
91.6
11
55.1
1
1
100.0
GPU
Ground power unit
7
4,340
171.4
96.0
13
10.5
3
3
100.0
ASU
Air start unit
3
1,860
20.9
98.9
2
4.6
1
1
100.0
LSV
Lavatory service vehicle
2
1,240
9.5
99.2
3
3.2
0
0
n/a
CDL
Cargo loader
2
1,240
199.4
83.9
5
33.3
0
0
n/a
All classes
44
26,840
1,065.7
96.0
74
15.7
15
12
80.0
Scheduled hours = unit-days in service x 24. Availability = (scheduled hours - down hours) / scheduled hours.
MTTR = mean time to repair. PM = preventive maintenance. See Maintenance Data Reporting Guide, MDR-G-01.
WrenchLine CMMS 4.2.1    Page 1 of 1
```

## MDR-G-01\_RevC.docx

[Open the file](inputs/MDR-G-01_RevC.docx) · Word document, 68 KB

**Maintenance Data Reporting Guide**

How to record maintenance work in WrenchLine, and how the monthly reports are made from it

| **Document**   | **MDR-G-01**                                                                         |
|----------------|--------------------------------------------------------------------------------------|
| Revision       | C                                                                                    |
| Effective date | March 10, 2025                                                                       |
| System         | WrenchLine CMMS 3.8                                                                  |
| Prepared by    | Jonathan Hoffman, February 24, 2025                                                  |
| Approved by    | Joyce Bailey, General Manager, March 7, 2025                                         |
| Users          | Technicians, shop leads, parts counter, system administrator, customer station staff |

#### 1. Purpose and scope

This guide covers the maintenance records we keep on ground support equipment at Charleston International Airport: what goes in each field of a work order, what the codes mean, and how the two monthly outputs are worked out. Technicians and shop leads use it when filling in orders. Customers use it to read the reports and the data file we send them.

It does not cover the parts stockroom screens, purchasing or billing.

#### 2. System overview

WrenchLine is our maintenance management system. Every job on a unit is one work order. Each order is tied to a unit in the Equipment Register, which supplies the class, the customer and the in-service dates. The PM scheduler raises scheduled maintenance orders 14 days before they are due.

Two outputs come from the work orders each month:

- MDR-1, Maintenance Data Extract: a CSV file with one line for each work order.

- M-2, Fleet Availability Report: a one-page PDF with availability, repair time and PM compliance by equipment class.

All times are local time on a 24-hour clock.

**Table 1. Roles**

| **Role**   | **What they do in WrenchLine**                                                                                   |
|------------|------------------------------------------------------------------------------------------------------------------|
| Technician | Opens orders, fills them in, sets status through Complete.                                                       |
| Shop Lead  | Everything a technician does. Reviews, closes and cancels orders. Corrects closed orders before the month locks. |
| Parts      | Issues parts to orders. Does not edit other fields.                                                              |
| Admin      | Maintains codes, users and the register. Runs and sends reports. Corrects orders after the month locks.          |

#### 3. Life of a work order

An order moves through the statuses in Figure 1. The system allows only the moves shown. A shop lead can also send a Complete order back to In progress.

(picture)

**Figure 1. Work order statuses**

**Table 2. Status codes**

| **Code** | **Status**    | **Meaning**                                               | **Set by**            |
|----------|---------------|-----------------------------------------------------------|-----------------------|
| OP       | Open          | Order saved, no one working on it yet.                    | System                |
| IP       | In progress   | A technician has started.                                 | Technician, Shop Lead |
| WP       | Waiting parts | Work has stopped for parts.                               | Technician, Shop Lead |
| CM       | Complete      | Work is done and the unit is back in service.             | Technician            |
| CL       | Closed        | Shop lead has reviewed the order. No more status changes. | Shop Lead             |
| CX       | Cancelled     | Opened in error or duplicate. Left out of both outputs.   | Shop Lead             |

#### 4. Filling in a work order

1.  Header tab. Pick the unit. Class and customer fill in on their own. Choose the order type and priority, and enter the gate or location.

2.  Text tab. Type the complaint as the operator gave it.

3.  Save. The system gives the order number and stamps the open time.

4.  Downtime tab. If the unit is out of use, enter Out of service from. Use the time it was taken out of use, not the time you opened the order.

5.  Set status to IP when you start and enter your technician number. Set WP if you stop for parts, and IP again when they arrive.

6.  Work tab. Enter system, cause, action and labor hours. Enter the meter reading if the unit has one that works.

7.  If the unit was down more than 24 hours, choose a delay reason.

8.  Enter Returned to service and write up the work done. Set status to CM.

9.  The shop lead reviews the order and closes it.

#### 5. Downtime

Down hours run from Out of service from to Returned to service, around the clock, nights and weekends included. An order with no Out of service time has no down hours. Changing the status does not stop the clock.

Example: a belt loader goes out of service at 21:00 on Monday and is returned at 07:30 on Tuesday. Down hours are 10.50.

#### 6. Field dictionary

Fields are listed in the order they appear in the MDR-1 file. Filled by: User = typed or picked, Auto = filled by the system, Calc = worked out by the system.

| **Field**   | **Screen label**    | **Type, length** | **Filled by** | **When required**              | **MDR-1** | **Definition**                                                            |
|-------------|---------------------|------------------|---------------|--------------------------------|-----------|---------------------------------------------------------------------------|
| WO_NO       | Work Order No.      | Text 9           | Auto          | Always                         | Y         | Order number, Wyy-nnnnn. Assigned at first save.                          |
| UNIT_NO     | Unit                | Lookup 7         | User          | Always                         | Y         | Unit number from the Equipment Register, such as BLT-04.                  |
| EQ_CLASS    | Class               | Code 3           | Auto          | Always                         | Y         | Equipment class from the register. Table 5.                               |
| CUST_CODE   | Customer            | Code 4           | Auto          | Always                         | Y         | Customer that has the unit. Table 5.                                      |
| WO_TYPE     | Order type          | Code 3           | User          | Always                         | Y         | Why the order was raised. Table 4.                                        |
| PRIORITY    | Priority            | Code 1           | User          | Always                         | Y         | 1 to 4. Table 4.                                                          |
| STATUS      | Status              | Code 2           | User          | Always                         | Y         | Where the order stands. Table 2.                                          |
| OPEN_DT     | Opened              | DateTime 16      | Auto          | Always                         | Y         | Time of first save.                                                       |
| DOWN_START  | Out of service from | DateTime 16      | User          | If unit is out of use          | Y         | Time the unit was taken out of use. Cannot be later than now.             |
| UP_TIME     | Returned to service | DateTime 16      | User          | If DOWN_START is filled, at CM | Y         | Time the unit was handed back to the ramp. Must be later than DOWN_START. |
| CLOSE_DT    | Closed              | DateTime 16      | Auto          | At CL                          | Y         | Time the shop lead closed the order.                                      |
| DOWN_HRS    | Down hours          | Number 7.2       | Calc          | \-                             | Y         | Hours from DOWN_START to UP_TIME, around the clock. Section 5.            |
| DELAY_CODE  | Delay reason        | Code 2           | User          | DOWN_HRS over 24               | Y         | Main reason for a long job. One only. Table 4.                            |
| METER_HRS   | Meter               | Number 7.1       | User          | Optional                       | Y         | Hour meter at completion. Cannot be lower than the last reading.          |
| SYS_CODE    | System              | Code 2           | User          | WO_TYPE UNS or ACC, at CM      | Y         | System that failed. Code the failed system, not the symptom. Table 3.     |
| CAUSE_CODE  | Cause               | Code 2           | User          | WO_TYPE UNS or ACC, at CM      | Y         | Why it failed. Table 4.                                                   |
| ACTION_CODE | Action              | Code 1           | User          | At CM                          | Y         | Main action that fixed it. Table 4.                                       |
| LABOR_HRS   | Labor hours         | Number 5.2       | User          | At CM                          | Y         | Total hands-on hours for all technicians, in steps of 0.25.               |
| TECH_ID     | Technician          | Text 4           | User          | At IP                          | Y         | Number of the lead technician.                                            |
| PM_LEVEL    | PM level            | Code 1           | Auto          | WO_TYPE SCH                    | Y         | From the PM scheduler. Table 4.                                           |
| PM_DUE_DT   | PM due              | Date 10          | Auto          | WO_TYPE SCH                    | Y         | Due date from the PM scheduler.                                           |
| COMPLAINT   | Complaint           | Text 250         | User          | Always                         | Y         | What the operator reported.                                               |
| CORR_ACTION | Work done           | Text 250         | User          | At CM                          | Y         | What was found and what was done.                                         |
| GATE_LOC    | Gate / location     | Text 6           | User          | Optional                       | Y         | Where the unit was when reported.                                         |
| VENDOR_PO   | Vendor PO           | Text 10          | User          | Optional                       | N         | PO number for outside repair.                                             |
| PARTS_COST  | Parts cost          | Currency 9.2     | Calc          | \-                             | N         | Cost of parts issued to the order.                                        |

#### 7. Code tables

**Table 3. System codes (SYS_CODE)**

| **Code** | **System**           | **Code** | **System**                  |
|----------|----------------------|----------|-----------------------------|
| 01       | Engine               | 08       | Conveyor belt and drive     |
| 02       | Fuel system          | 09       | Generator / 400 Hz output   |
| 03       | Brakes               | 10       | Transmission and drive axle |
| 04       | Steering             | 11       | Tires and wheels            |
| 05       | Hydraulics           | 12       | Body, cab and frame         |
| 06       | Electrical, 12/24 V  | 13       | Lights                      |
| 07       | Tow coupling / hitch | 14       | Lavatory tank and pump      |

**Table 4. Other work order codes**

| **Field**   | **Code** | **Meaning**                    |
|-------------|----------|--------------------------------|
| WO_TYPE     | UNS      | Unscheduled repair             |
| WO_TYPE     | SCH      | Scheduled maintenance          |
| WO_TYPE     | INS      | Inspection                     |
| WO_TYPE     | ACC      | Accident / damage              |
| PRIORITY    | 1        | Flight affected - respond now  |
| PRIORITY    | 2        | Same shift                     |
| PRIORITY    | 3        | Next available                 |
| PRIORITY    | 4        | Cosmetic / defer               |
| DELAY_CODE  | 1        | Awaiting parts                 |
| DELAY_CODE  | 2        | Awaiting labor                 |
| DELAY_CODE  | 3        | Awaiting vendor                |
| DELAY_CODE  | 4        | Unit not released by customer  |
| DELAY_CODE  | 5        | Weather                        |
| DELAY_CODE  | 9        | Other                          |
| CAUSE_CODE  | 10       | Normal wear                    |
| CAUSE_CODE  | 20       | Operator or impact damage      |
| CAUSE_CODE  | 30       | Servicing missed or done wrong |
| CAUSE_CODE  | 40       | Defective part                 |
| CAUSE_CODE  | 50       | Not determined                 |
| ACTION_CODE | A        | Adjusted                       |
| ACTION_CODE | C        | Cleaned or serviced            |
| ACTION_CODE | R        | Replaced part                  |
| ACTION_CODE | P        | Repaired in place              |
| ACTION_CODE | T        | Tested, no fault found         |
| ACTION_CODE | D        | Deferred to later order        |
| PM_LEVEL    | A        | 90-day service                 |
| PM_LEVEL    | B        | 180-day service                |
| PM_LEVEL    | C        | Annual service and load test   |

**Table 5. Equipment classes and customers**

| **Field** | **Code** | **Meaning**                    |
|-----------|----------|--------------------------------|
| EQ_CLASS  | TUG      | Baggage tractor                |
| EQ_CLASS  | BLT      | Belt loader                    |
| EQ_CLASS  | PBT      | Pushback tractor               |
| EQ_CLASS  | GPU      | Ground power unit              |
| EQ_CLASS  | ASU      | Air start unit                 |
| EQ_CLASS  | LSV      | Lavatory service vehicle       |
| EQ_CLASS  | CDL      | Cargo loader                   |
| CUST_CODE | SNDP     | Sandpiper Airways, CHS station |
| CUST_CODE | HBLN     | Harborline Ground Services     |
| CUST_CODE | ASHL     | Ashley Field Aviation (FBO)    |

#### 8. Monthly outputs

##### 8.1 Calendar

| **When**                | **What**                                                         |
|-------------------------|------------------------------------------------------------------|
| 5th of the month, 23:59 | Orders for the last month lock.                                  |
| 6th of the month        | Admin runs M-2 and MDR-1.                                        |
| 6th of the month        | Admin emails both to each customer. The shop gets a printed M-2. |

##### 8.2 M-2 Fleet Availability Report

One line for each equipment class and one for the whole fleet. The fleet line is worked out from all units and orders. It is not an average of the class lines.

**Table 6. M-2 columns**

| **Column** | **How it is worked out**                                                                                 |
|------------|----------------------------------------------------------------------------------------------------------|
| Units      | Units in service on any day of the month.                                                                |
| Sched hrs  | Days each unit was in service in the month x 24, added up. The first and last day in service both count. |
| Down hrs   | Total DOWN_HRS of all orders opened in the month, every order type.                                      |
| Avail %    | (Sched hrs - Down hrs) / Sched hrs x 100                                                                 |
| Unsched    | Number of UNS orders opened in the month.                                                                |
| MTTR hrs   | Total DOWN_HRS of those UNS orders / Unsched                                                             |
| PM due     | Number of SCH orders with PM_DUE_DT in the month.                                                        |
| PM on time | PM due orders with UP_TIME on or before the last day of the month.                                       |
| PM %       | PM on time / PM due x 100. Prints n/a when no PM is due.                                                 |

Hours and percentages print to one decimal, Sched hrs to a whole number.

Example, belt loaders, January 2025: 9 units in service all month. Sched hrs = 9 x 31 x 24 = 6,696. Down hrs were 388.5. Avail % = (6,696 - 388.5) / 6,696 x 100 = 94.2.

##### 8.3 MDR-1 Maintenance Data Extract

The file holds every order opened in the month, except cancelled orders.

| **Item**     | **Rule**                                                                                           |
|--------------|----------------------------------------------------------------------------------------------------|
| File name    | MDR1_YYYYMM_customer.csv, such as MDR1_202501_SNDP.csv                                             |
| Format       | Comma separated, UTF-8, first row is the field names. Text that holds a comma is in double quotes. |
| Columns      | The fields marked Y under MDR-1 in Section 6, in that order.                                       |
| Dates        | MM/DD/YYYY HH:MM. PM_DUE_DT is MM/DD/YYYY.                                                         |
| Empty fields | Left empty.                                                                                        |
| Files        | One for each customer, with that customer's units only.                                            |

#### 9. Corrections

Before the month locks, a shop lead can correct a closed order. After it locks, ask the administrator. Give the order number, the field, the right value and the reason. The administrator makes the change, reruns the month's reports and sends them again.

#### 10. Revision history

| **Rev** | **Date**         | **Prepared by** | **Changes**                                                                                            |
|---------|------------------|-----------------|--------------------------------------------------------------------------------------------------------|
| A       | August 1, 2022   | J. Hoffman      | First issue, WrenchLine go-live.                                                                       |
| B       | November 6, 2023 | J. Hoffman      | Section 8: PM columns added to M-2. Table 5: Ashley Field Aviation added.                              |
| C       | March 10, 2025   | J. Hoffman      | Section 4 rewritten for tablets. Section 8.3: file name and column order. Table 4: delay code 5 added. |

## MDR1\_ALL\_202605.csv

[Open the file](inputs/MDR1_ALL_202605.csv) · CSV table, 27 KB

| WO\_NO | UNIT\_NO | EQ\_CLASS | CUST\_CODE | WO\_TYPE | PRIORITY | STATUS | OPEN\_DT | OOS\_FLAG | DOWN\_START | UP\_TIME | CLOSE\_DT | DOWN\_HRS | DOWN\_HRS\_RPT | PARTS\_WAIT\_HRS | DELAY\_CODE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W26-00690 | PBT-03 | PBT | HBLN | UNS | 2 | CL | 2026-04-09 17:13 | Y | 2026-04-09 17:05 | 2026-05-05 11:30 | 2026-05-06 07:58 | 514.42 | 87.50 | 0.00 | 3 |
| W26-00693 | CDL-02 | CDL | SNDP | UNS | 1 | CL | 2026-04-13 09:53 | Y | 2026-04-13 09:20 | 2026-05-07 15:40 | 2026-05-08 06:44 | 486.33 | 131.67 | 381.50 | 1 |
| W26-00703 | TUG-04 | TUG | SNDP | PM | 3 | CL | 2026-04-16 00:05 | Y | 2026-05-02 09:40 | 2026-05-02 18:55 | 2026-05-04 07:05 | 9.25 | 9.25 | 0.00 |   |
| W26-00704 | GPU-05 | GPU | SNDP | UNS | 3 | CL | 2026-04-16 07:13 | Y | 2026-04-16 06:45 | 2026-05-01 13:10 | 2026-05-02 07:18 | 306.42 | 9.17 | 268.40 | 1 |
| W26-00708 | BLT-03 | BLT | HBLN | PM | 3 | CL | 2026-04-18 00:05 | Y | 2026-04-26 09:17 | 2026-04-26 20:56 | 2026-04-27 07:42 | 11.65 | 0.00 | 0.00 |   |
| W26-00716 | BLT-05 | BLT | ASHL | PM | 3 | CL | 2026-04-20 00:05 | Y | 2026-05-08 11:05 | 2026-05-08 13:43 | 2026-05-10 15:42 | 2.63 | 2.63 | 0.00 |   |
| W26-00726 | GPU-04 | GPU | SNDP | PM | 3 | CL | 2026-04-22 00:05 | Y | 2026-05-06 12:00 | 2026-05-06 23:45 | 2026-05-07 06:51 | 11.75 | 11.75 | 0.00 |   |
| W26-00737 | TUG-09 | TUG | ASHL | PM | 3 | CL | 2026-04-24 00:05 | Y | 2026-05-18 14:55 | 2026-05-19 04:47 | 2026-05-21 06:11 | 9.87 | 9.87 | 0.00 |   |
| W26-00744 | GPU-07 | GPU | ASHL | PM | 3 | CL | 2026-04-26 00:05 | Y | 2026-05-10 07:35 | 2026-05-10 13:58 | 2026-05-12 06:37 | 6.38 | 6.38 | 0.00 |   |
| W26-00750 | GPU-05 | GPU | SNDP | PM | 3 | CL | 2026-04-28 00:05 | Y | 2026-05-12 11:00 | 2026-05-12 16:49 | 2026-05-13 06:35 | 5.82 | 5.82 | 0.00 |   |
| W26-00756 | CDL-01 | CDL | SNDP | UNS | 2 | CL | 2026-04-29 22:49 | Y | 2026-04-29 22:08 | 2026-05-01 13:43 | 2026-05-03 06:17 | 31.58 | 9.72 | 20.69 | PF |
| W26-00757 | BLT-09 | BLT | HBLN | UNS | 3 | CL | 2026-04-30 13:37 | Y | 2026-04-30 13:11 | 2026-04-30 21:06 | 2026-05-02 15:14 | 7.92 | 0.00 | 0.00 |   |
| W26-00758 | PBT-01 | PBT | HBLN | UNS | 3 | CL | 2026-04-30 14:30 | Y | 2026-04-30 14:02 | 2026-05-01 17:30 | 2026-05-03 16:48 | 23.47 | 13.50 | 0.00 | TL |
| W26-00759 | TUG-08 | TUG | HBLN | PM | 3 | CL | 2026-05-01 00:05 | Y | 2026-05-09 05:17 | 2026-05-09 09:47 | 2026-05-11 14:48 | 4.50 | 4.50 | 0.00 |   |
| W26-00760 | TUG-04 | TUG | SNDP | UNS | 1 | CL | 2026-05-01 08:01 | Y | 2026-05-01 07:26 | 2026-05-01 12:18 | 2026-05-03 06:57 | 4.87 | 4.87 | 1.98 |   |
| W26-00762 | GPU-02 | GPU | SNDP | UNS | 2 | CL | 2026-05-01 10:22 | Y | 2026-05-01 10:19 | 2026-05-01 18:02 | 2026-05-04 07:51 | 7.72 | 7.72 | 0.00 |   |
| W26-00763 | TUG-10 | TUG | HBLN | UNS | 2 | CL | 2026-05-02 21:32 | Y | 2026-05-02 21:13 | 2026-05-03 10:49 | 2026-05-05 15:02 | 9.60 | 9.60 | 7.36 | PL |
| W26-00764 | GPU-03 | GPU | HBLN | UNS | 3 | CL | 2026-05-02 21:37 | Y | 2026-05-02 21:25 | 2026-05-03 10:50 | 2026-05-04 06:27 | 9.42 | 9.42 | 0.00 | LB |
| W26-00766 | ETG-03 | ETG | HBLN | PM | 3 | CL | 2026-05-03 00:05 | Y | 2026-05-19 09:16 | 2026-05-19 16:16 | 2026-05-20 06:17 | 7.00 | 7.00 | 0.00 |   |
| W26-00767 | PBT-01 | PBT | HBLN | UNS | 1 | CL | 2026-05-03 01:15 | Y | 2026-05-03 00:33 | 2026-05-03 18:58 | 2026-05-05 14:14 | 14.97 | 14.97 | 9.40 | PL |
| W26-00768 | GPU-04 | GPU | SNDP | UNS | 2 | CL | 2026-05-03 18:24 | Y | 2026-05-03 18:03 | 2026-05-04 19:20 | 2026-05-06 07:54 | 21.28 | 21.28 | 10.20 | PF |
| W26-00770 | TUG-02 | TUG | ASHL | MOD | 3 | CL | 2026-05-04 08:46 | Y | 2026-05-04 08:01 | 2026-05-04 12:27 | 2026-05-05 15:50 | 4.43 | 4.43 | 0.00 |   |
| W26-00771 | PBT-04 | PBT | ASHL | UNS | 3 | CL | 2026-05-04 10:38 | Y | 2026-05-04 10:30 | 2026-05-05 07:16 | 2026-05-05 15:12 | 16.77 | 16.77 | 9.36 | PL |
| W26-00772 | TUG-08 | TUG | HBLN | UNS | 1 | CL | 2026-05-04 13:39 | Y | 2026-05-04 12:55 | 2026-05-04 23:41 | 2026-05-05 07:08 | 10.77 | 10.77 | 5.37 | PF |
| W26-00773 | BLT-08 | BLT | HBLN | UNS | 2 | CL | 2026-05-04 16:58 | Y | 2026-05-04 16:20 | 2026-05-05 05:41 | 2026-05-05 06:39 | 9.35 | 9.35 | 0.00 | CU |
| W26-00774 | TUG-07 | TUG | SNDP | PM | 3 | CL | 2026-05-05 00:05 | Y | 2026-05-29 10:21 | 2026-05-29 13:51 | 2026-05-31 06:47 | 3.50 | 3.50 | 0.00 |   |
| W26-00775 | BLT-03 | BLT | HBLN | UNS | 2 | CL | 2026-05-05 08:24 | Y | 2026-05-05 07:39 | 2026-05-05 11:26 | 2026-05-07 07:35 | 3.78 | 3.78 | 0.00 |   |
| W26-00776 | BLT-05 | BLT | ASHL | MOD | 3 | CL | 2026-05-05 09:57 | Y | 2026-05-05 09:32 | 2026-05-05 22:22 | 2026-05-06 14:46 | 12.83 | 12.83 | 0.00 |   |
| W26-00777 | GPU-06 | GPU | ASHL | UNS | 3 | CL | 2026-05-05 13:56 | Y | 2026-05-05 13:06 | 2026-05-05 17:18 | 2026-05-07 17:25 | 4.20 | 4.20 | 0.00 |   |
| W26-00778 | BLT-01 | BLT | ASHL | UNS | 3 | CL | 2026-05-05 17:32 | Y | 2026-05-05 17:10 | 2026-05-06 06:52 | 2026-05-08 16:26 | 9.70 | 9.70 | 5.93 | PL |
| W26-00779 | TUG-09 | TUG | ASHL | UNS | 1 | CL | 2026-05-05 22:04 | Y | 2026-05-05 21:59 | 2026-05-06 05:33 | 2026-05-06 06:36 | 3.57 | 3.57 | 0.00 |   |
| W26-00780 | ETG-03 | ETG | HBLN | UNS | 2 | CL | 2026-05-06 11:58 | Y | 2026-05-06 11:32 | 2026-05-07 06:07 | 2026-05-08 06:30 | 14.58 | 14.58 | 10.87 | PL |
| W26-00781 | BLT-02 | BLT | SNDP | UNS | 2 | CL | 2026-05-06 12:27 | Y | 2026-05-06 11:43 | 2026-05-07 05:23 | 2026-05-09 17:07 | 13.67 | 13.67 | 4.91 | PF |
| W26-00783 | BLT-03 | BLT | HBLN | ACC | 2 | CL | 2026-05-06 16:52 | Y | 2026-05-06 16:18 | 2026-05-10 06:42 | 2026-05-11 15:13 | 70.40 | 70.40 | 26.48 | PL |
| W26-00784 | PBT-05 | PBT | SNDP | UNS | 2 | CL | 2026-05-06 20:00 | Y | 2026-05-06 19:26 | 2026-05-07 10:30 | 2026-05-08 06:44 | 11.07 | 11.07 | 0.00 | CU |
| W26-00786 | TUG-05 | TUG | SNDP | PM | 3 | CL | 2026-05-07 00:05 | Y | 2026-05-15 13:50 | 2026-05-15 21:09 | 2026-05-17 07:49 | 7.32 | 7.32 | 0.00 |   |
| W26-00788 | TUG-01 | TUG | SNDP | UNS | 1 | CL | 2026-05-07 01:28 | Y | 2026-05-07 00:44 | 2026-05-07 09:31 | 2026-05-09 07:33 | 5.52 | 5.52 | 0.00 |   |
| W26-00789 | PBT-03 | PBT | HBLN | UNS | 2 | CL | 2026-05-08 08:02 | Y | 2026-05-08 07:49 | 2026-05-08 20:36 | 2026-05-10 06:38 | 12.78 | 12.78 | 9.43 | PL |
| W26-00790 | TUG-06 | TUG | HBLN | INS | 3 | CL | 2026-05-08 10:38 | Y | 2026-05-08 10:04 | 2026-05-08 11:45 | 2026-05-09 07:30 | 1.68 | 1.68 | 0.00 |   |
| W26-00791 | TUG-07 | TUG | SNDP | INS | 3 | CL | 2026-05-08 14:16 | Y | 2026-05-08 13:34 | 2026-05-08 15:31 | 2026-05-10 06:33 | 1.95 | 1.95 | 0.00 |   |
| W26-00792 | BLT-04 | BLT | HBLN | UNS | 1 | CL | 2026-05-08 17:52 | Y | 2026-05-08 17:05 | 2026-05-08 23:14 | 2026-05-09 15:12 | 6.15 | 6.15 | 0.00 |   |
| W26-00793 | CDL-02 | CDL | SNDP | UNS | 2 | CL | 2026-05-08 19:47 | Y | 2026-05-08 18:59 | 2026-05-10 12:43 | 2026-05-12 16:36 | 33.73 | 33.73 | 0.00 | CU |
| W26-00794 | LSV-01 | LSV | SNDP | UNS | 2 | CL | 2026-05-08 19:53 | Y | 2026-05-08 19:42 | 2026-05-08 23:19 | 2026-05-10 15:05 | 3.62 | 3.62 | 0.00 |   |
| W26-00796 | ASU-03 | ASU | SNDP | PM | 3 | CL | 2026-05-09 00:05 | Y | 2026-05-17 07:56 | 2026-05-17 12:10 | 2026-05-20 17:00 | 4.23 | 4.23 | 0.00 |   |
| W26-00797 | GPU-01 | GPU | ASHL | UNS | 1 | CL | 2026-05-09 12:30 | Y | 2026-05-09 12:01 | 2026-05-09 18:48 | 2026-05-10 15:23 | 6.78 | 6.78 | 0.00 |   |
| W26-00798 | BLT-06 | BLT | SNDP | UNS | 2 | CL | 2026-05-10 12:22 | Y | 2026-05-10 12:01 | 2026-05-12 10:25 | 2026-05-13 07:08 | 38.40 | 38.40 | 15.09 | PF |
| W26-00799 | TUG-04 | TUG | SNDP | UNS | 3 | CL | 2026-05-10 16:59 | N |   |   | 2026-05-12 17:19 | 0.00 | 0.00 | 0.00 |   |
| W26-00800 | TUG-02 | TUG | ASHL | PM | 3 | CL | 2026-05-11 00:05 | Y | 2026-05-19 08:34 | 2026-05-19 13:14 | 2026-05-21 07:41 | 4.67 | 4.67 | 0.00 |   |
| W26-00802 | BLT-02 | BLT | SNDP | UNS | 3 | CL | 2026-05-11 14:58 | Y | 2026-05-11 14:44 | 2026-05-11 20:24 | 2026-05-13 15:48 | 5.67 | 5.67 | 4.10 |   |
| W26-00803 | TUG-07 | TUG | SNDP | UNS | 2 | CL | 2026-05-11 17:46 | Y | 2026-05-11 17:07 | 2026-05-11 19:31 | 2026-05-12 06:46 | 2.40 | 2.40 | 0.00 |   |
| W26-00804 | BLT-05 | BLT | ASHL | UNS | 3 | CL | 2026-05-12 05:03 | Y | 2026-05-12 04:30 | 2026-05-12 10:05 | 2026-05-13 06:33 | 5.58 | 5.58 | 0.00 |   |
| W26-00805 | LSV-02 | LSV | SNDP | UNS | 3 | CL | 2026-05-12 13:26 | N |   |   | 2026-05-14 15:56 | 0.00 | 0.00 | 0.00 |   |
| W26-00806 | GPU-02 | GPU | SNDP | ACC | 2 | CL | 2026-05-12 17:46 | Y | 2026-05-12 17:10 | 2026-05-15 11:46 | 2026-05-16 07:43 | 54.60 | 54.60 | 28.25 | PL |
| W26-00807 | TUG-05 | TUG | SNDP | UNS | 2 | CL | 2026-05-12 18:17 | Y | 2026-05-12 17:39 | 2026-05-13 07:19 | 2026-05-14 06:51 | 9.67 | 9.67 | 6.51 | PF |
| W26-00808 | PBT-05 | PBT | SNDP | PM | 3 | CL | 2026-05-13 00:05 | Y | 2026-05-21 14:59 | 2026-05-22 04:11 | 2026-05-22 06:23 | 9.20 | 9.20 | 0.00 |   |
| W26-00809 | GPU-06 | GPU | ASHL | MOD | 3 | CL | 2026-05-13 09:11 | Y | 2026-05-13 08:57 | 2026-05-13 18:21 | 2026-05-16 14:10 | 9.40 | 9.40 | 0.00 |   |
| W26-00810 | PBT-01 | PBT | HBLN | UNS | 2 | CL | 2026-05-13 09:16 | Y | 2026-05-13 08:54 | 2026-05-14 04:41 | 2026-05-14 07:56 | 15.78 | 15.78 | 7.19 | PF |
| W26-00811 | TUG-11 | TUG | HBLN | UNS | 1 | CL | 2026-05-13 20:30 | Y | 2026-05-13 20:27 | 2026-05-14 05:30 | 2026-05-15 14:46 | 5.05 | 5.05 | 0.00 |   |
| W26-00812 | LSV-02 | LSV | SNDP | UNS | 2 | CL | 2026-05-14 06:28 | Y | 2026-05-14 06:20 | 2026-05-14 08:31 | 2026-05-15 14:02 | 2.18 | 2.18 | 0.00 |   |

… (52 more rows and more columns in the original file)

## WrenchLine\_Change\_Log.xlsx

[Open the file](inputs/WrenchLine_Change_Log.xlsx) · Excel workbook, 7 KB

**Sheet: Change log**

| CR | Raised | By | Area | Request | Status | Live date | Notes |
|---|---|---|---|---|---|---|---|
| CR-041 | 2025-04-02 | T. Shaw | Codes | Add cause code for salt corrosion. We are booking it all to 10 and it hides the problem. | Live | 2025-05-12 | Code 60. |
| CR-042 | 2025-06-17 | J. Hoffman | Parts | Bin labels with barcode | Live | 2025-07-08 | Parts module only. |
| CR-043 | 2025-08-05 | G. Padilla | Codes | Drop priority 4. Nobody uses it, everything goes to 3. | Live | 2025-09-02 | Open 4s changed to 3. |
| CR-044 | 2025-09-23 | P. Valdez | Downtime / M-2 | Count down hours inside the operating window only, 04:00 to 24:00, instead of round the clock. Agreed with Sandpiper and Harborline. | Live | 2026-04-20 | Scheduled hours on M-2 change to match, 20 a day. In 4.2. |
| CR-045 | 2025-10-14 | P. Valdez | Codes / M-2 | Accident damage should not count against availability. Same for work the customer asks for. Need an order type for that. Also rename SCH to PM. | Live | 2026-04-20 | MOD added. SCH orders converted to PM. In 4.2. |
| CR-046 | 2025-10-30 | J. Hoffman | Codes | Delay codes: split parts into local and factory, add tooling, use letters, get rid of Other. | Live | 2026-04-20 | Old numbers stay on orders already coded. In 4.2. |
| CR-047 | 2025-11-18 | T. Shaw | Codes / Register | New class for the electric tractors, with battery and motor system codes. Fold Lights into Electrical. | Live | 2026-04-20 | ETG, 15, 16. 13 retired. In 4.2. |
| CR-048 | 2025-12-04 | T. Shaw | Form | Yes/no for out of service so running repairs stop showing as downtime. Take Gate off the form. | Live | 2026-04-20 | OOS\_FLAG. In 4.2. |
| CR-049 | 2026-01-13 | A. Moore | Form / Status | Brakes, steering and tow coupling jobs need a second person to release. Add inspector name and a status for it. Must not complete without the name. | Live | 2026-04-20 | QA\_BY, status QI, Inspector role. In 4.2. |
| CR-050 | 2026-01-20 | G. Padilla | Tablet | Scan unit barcode with tablet camera | Deferred |   | Planned for 4.3, September. |
| CR-051 | 2026-01-27 | J. Hoffman | Form | Flag for warranty claims | Live | 2026-04-20 | WARR\_FLAG. In 4.2. |
| CR-052 | 2026-02-10 | P. Valdez | Downtime / M-2 | Use only the month's share of down hours on M-2. Take parts wait out of MTTR. Separate status for units at a vendor. | Live | 2026-04-20 | DOWN\_HRS\_RPT, PARTS\_WAIT\_HRS, status WV. In 4.2. |
| CR-053 | 2026-02-10 | P. Valdez | PM / M-2 | PM on time = within 7 days after due. Run reports on the 8th so the last week has its 7 days. Move lock to the 7th. | Live | 2026-04-20 | In 4.2. |
| CR-054 | 2026-02-24 | K. Davis (Sandpiper) | M-2 | Add a page listing availability by unit number | Deferred |   | Planned for 4.3, September. |
| CR-055 | 2026-03-03 | G. Padilla | MDR-1 | Customer download from portal in place of email. New file name. ISO dates. Pick orders by downtime, closing or PM due date and not by open date. | Live | 2026-04-20 | In 4.2. |
| CR-056 | 2026-03-12 | T. Shaw | Form | Ask for delay reason after 8 hours down, not 24, repairs and damage only. Meter reading must be filled to complete. | Live | 2026-04-20 | In 4.2. |
| CR-057 | 2026-03-18 | J. Bailey | Admin | Passwords expire at 90 days | Live | 2026-04-01 |   |
| CR-058 | 2026-04-28 | T. Shaw | Roles | Let technicians close their own orders on nights | Withdrawn |   | T. Shaw withdrew 2026-05-06. |
| CR-059 | 2026-05-27 | T. Shaw | Codes | System code 17 for telematics units | Approved |   | Planned for 4.3, September. |

## WrenchLine\_Config\_Export\_2026-06-08.xlsx

[Open the file](inputs/WrenchLine_Config_Export_2026-06-08.xlsx) · Excel workbook, 17 KB

**Sheet: Settings**

| SETTING | VALUE | LAST\_CHANGED |
|---|---|---|
| SITE | Stono Ramp Equipment Services, LLC - North Charleston, SC | 2022-08-01 |
| RELEASE | WrenchLine CMMS 4.2.1 | 2026-04-20 |
| RELEASE\_LIVE | 2026-04-20 02:00 | 2026-04-20 |
| EXPORT\_RUN | 2026-06-08 16:42 by GPADILLA |   |
| TIMES | Local time, Eastern. 24-hour clock. | 2022-08-01 |
| OPER\_WINDOW\_START | 04:00 | 2026-04-20 |
| OPER\_WINDOW\_END | 24:00 | 2026-04-20 |
| OPER\_WINDOW\_DAYS | Every day, holidays included | 2026-04-20 |
| PM\_RAISE\_DAYS | 14 days before due | 2022-08-01 |
| PM\_GRACE\_DAYS | 7 | 2026-04-20 |
| MONTH\_LOCK | Orders for a month lock at 23:59 on the 7th of the next month | 2026-04-20 |
| AFTER\_LOCK | Admin only. Reason text required. Reports for that month must be rerun. | 2026-04-20 |
| REOPEN | Shop Lead can move CM back to IP. CL cannot be reopened; before lock, Shop Lead edits the closed order. | 2026-04-20 |
| M2\_RUN | 8th of the next month, 06:00 | 2026-04-20 |
| MDR1\_RUN | 8th of the next month, 06:15 | 2026-04-20 |
| M2\_DELIVERY | Customer portal (PDF). Shop copy printed. | 2026-04-20 |
| MDR1\_DELIVERY | Customer portal download. One file for each customer. ALL file to shop only. | 2026-04-20 |
| MDR1\_FILENAME | MDR1\_{CUST\_CODE}\_{YYYYMM}.csv | 2026-04-20 |
| MDR1\_FORMAT | Comma separated, UTF-8, header row, text in double quotes when it holds a comma | 2022-08-01 |
| MDR1\_DATES | YYYY-MM-DD HH:MM; date only fields YYYY-MM-DD | 2026-04-20 |
| MDR1\_BLANKS | Empty fields are left empty | 2022-08-01 |

**Sheet: Fields**

| SEQ | FIELD | LABEL | TAB | TYPE | LENGTH | ENTRY | REQUIRED\_WHEN | EDIT\_CHECK | IN\_MDR1 | ACTIVE | LAST\_CHANGED | HELP\_TEXT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | WO\_NO | Work Order No. | Header | Text | 9 | Auto | Always | - | Y | Y | 2022-08-01 | Assigned when the order is saved. Wyy-nnnnn. |
| 2 | UNIT\_NO | Unit | Header | Lookup | 7 | User | Always | STOP - must exist in Equipment Register | Y | Y | 2022-08-01 | Scan or pick from list. Class and customer fill from the register. |
| 3 | EQ\_CLASS | Class | Header | Code | 3 | Auto | Always | - | Y | Y | 2022-08-01 | From Equipment Register. |
| 4 | CUST\_CODE | Customer | Header | Code | 4 | Auto | Always | - | Y | Y | 2022-08-01 | From Equipment Register. |
| 5 | WO\_TYPE | Order type | Header | Code | 3 | User | Always | STOP - active codes only | Y | Y | 2026-04-20 | PM orders are raised by the PM scheduler, 14 days before due. |
| 6 | PRIORITY | Priority | Header | Code | 1 | User | Always | STOP - active codes only | Y | Y | 2025-09-02 | 1 to 3. |
| 7 | STATUS | Status | Header | Code | 2 | User | Always | STOP - allowed moves only (see Codes, STATUS) | Y | Y | 2026-04-20 | Set to OP when saved. |
| 8 | OPEN\_DT | Opened | Header | DateTime | 16 | Auto | Always | - | Y | Y | 2022-08-01 | Stamped when the order is saved. |
| 9 | OOS\_FLAG | Out of service? | Downtime | Y/N | 1 | User | Always | STOP | Y | Y | 2026-04-20 | Y if the unit cannot be used while the order is worked. N for a running repair. |
| 10 | DOWN\_START | Out of service from | Downtime | DateTime | 16 | User | OOS\_FLAG = Y | STOP - not later than current time | Y | Y | 2026-04-20 | Time the unit was taken out of use, not the time the order was opened. |
| 11 | UP\_TIME | Returned to service | Downtime | DateTime | 16 | User | OOS\_FLAG = Y and STATUS = CM | STOP - must be later than DOWN\_START | Y | Y | 2026-04-20 | Time the unit was handed back to the ramp. |
| 12 | CLOSE\_DT | Closed | Header | DateTime | 16 | Auto | STATUS = CL | - | Y | Y | 2022-08-01 | Stamped when the shop lead closes the order. |
| 13 | DOWN\_HRS | Down hours | Downtime | Number | 7.2 | Calc | - | - | Y | Y | 2026-04-20 | DOWN\_START to UP\_TIME, counting only hours inside the operating window (see Settings). Still down: counted to run time. 0.00 when OOS\_FLAG = N. |
| 14 | DOWN\_HRS\_RPT | Down hours in month | Downtime | Number | 7.2 | Calc | - | - | Y | Y | 2026-04-20 | The part of DOWN\_HRS that falls inside the report month. |
| 15 | PARTS\_WAIT\_HRS | Parts wait hours | Downtime | Number | 7.2 | Calc | - | - | Y | Y | 2026-04-20 | Operating-window hours the order spent in status WP. Included in DOWN\_HRS. |
| 16 | DELAY\_CODE | Delay reason | Downtime | Code | 2 | User | DOWN\_HRS &gt; 8 and WO\_TYPE = UNS or ACC | STOP at CM - active codes only | Y | Y | 2026-04-20 | Main reason for the delay. One code per order. |
| 17 | METER\_HRS | Meter | Work | Number | 7.1 | User | STATUS = CM | STOP - not lower than last reading | Y | Y | 2026-04-20 | Hour meter at completion. |
| 18 | SYS\_CODE | System | Work | Code | 2 | User | WO\_TYPE = UNS or ACC | STOP at CM - active codes only | Y | Y | 2026-04-20 | System that failed, not the symptom. |
| 19 | CAUSE\_CODE | Cause | Work | Code | 2 | User | WO\_TYPE = UNS or ACC | STOP at CM - active codes only | Y | Y | 2025-05-12 | Why it failed. |
| 20 | ACTION\_CODE | Action | Work | Code | 1 | User | STATUS = CM | STOP | Y | Y | 2022-08-01 | Main action that fixed it. |
| 21 | LABOR\_HRS | Labor hours | Work | Number | 5.1 | User | STATUS = CM | STOP - steps of 0.1 | Y | Y | 2026-04-20 | Total hands-on hours, all technicians. |
| 22 | TECH\_ID | Technician | Work | Text | 5 | User | STATUS = IP | STOP - must exist in Users | Y | Y | 2025-09-02 | Lead technician on the order. |
| 23 | QA\_BY | Inspected by | Work | Text | 5 | User | SYS\_CODE = 03, 04 or 07 | WARN - order can be saved without it | Y | Y | 2026-04-20 | Inspector who released the unit. Cannot be the same as TECH\_ID. |
| 24 | PM\_LEVEL | PM level | Work | Code | 1 | Auto | WO\_TYPE = PM | - | Y | Y | 2022-08-01 | From PM scheduler. |
| 25 | PM\_DUE\_DT | PM due | Work | Date | 10 | Auto | WO\_TYPE = PM | - | Y | Y | 2022-08-01 | From PM scheduler. |
| 26 | WARR\_FLAG | Warranty claim? | Work | Y/N | 1 | User | STATUS = CM | STOP - defaults to N | Y | Y | 2026-04-20 | Y if parts or labor will be claimed from the maker. |
| 27 | COMPLAINT | Complaint | Text | Text | 250 | User | Always | STOP | Y | Y | 2022-08-01 | What the operator reported. |
| 28 | CORR\_ACTION | Work done | Text | Text | 500 | User | STATUS = CM | STOP | Y | Y | 2026-04-20 | What was found and what was done. |
| 29 | VENDOR\_PO | Vendor PO | Work | Text | 10 | User | - | - | N | Y | 2022-08-01 | Outside repair PO number. |
| 30 | PARTS\_COST | Parts cost | Work | Currency | 9.2 | Calc | - | - | N | Y | 2022-08-01 | From parts issued to the order. |
| 31 | GATE\_LOC | Gate / location | Header | Text | 6 | User | - | - | N | N | 2026-04-20 | Retired. History kept, hidden on form. |

**Sheet: Codes**

| TABLE | CODE | LABEL | ACTIVE | LAST\_CHANGED | REPLACED\_BY | ATTRIBUTES / NOTE |
|---|---|---|---|---|---|---|
| STATUS | OP | Open | Y | 2022-08-01 |   | Next: IP, CX \| Set by: system |
| STATUS | IP | In progress | Y | 2026-04-20 |   | Next: WP, WV, QI, CM \| Set by: Technician, Shop Lead |
| STATUS | WP | Waiting parts | Y | 2022-08-01 |   | Next: IP \| Set by: Technician, Shop Lead |
| STATUS | WV | Waiting vendor | Y | 2026-04-20 |   | Next: IP \| Set by: Shop Lead |
| STATUS | QI | Awaiting inspection | Y | 2026-04-20 |   | Next: CM, IP \| Set by: Technician, Shop Lead |
| STATUS | CM | Complete | Y | 2026-04-20 |   | Next: CL, IP \| Set by: Technician; from QI by Inspector |
| STATUS | CL | Closed | Y | 2022-08-01 |   | Next: none \| Set by: Shop Lead |
| STATUS | CX | Cancelled | Y | 2022-08-01 |   | Next: none \| Set by: Shop Lead |
| WO\_TYPE | UNS | Unscheduled repair | Y | 2022-08-01 |   | Counts against availability: Y |
| WO\_TYPE | PM | Preventive maintenance | Y | 2026-04-20 |   | Counts against availability: Y |
| WO\_TYPE | SCH | Scheduled maintenance | N | 2026-04-20 | PM | Open and closed orders converted to PM at go-live |
| WO\_TYPE | INS | Inspection | Y | 2022-08-01 |   | Counts against availability: Y |
| WO\_TYPE | ACC | Accident / damage | Y | 2026-04-20 |   | Counts against availability: N |
| WO\_TYPE | MOD | Customer-requested modification | Y | 2026-04-20 |   | Counts against availability: N |
| PRIORITY | 1 | Flight affected - respond now | Y | 2022-08-01 |   |   |
| PRIORITY | 2 | Same shift | Y | 2022-08-01 |   |   |
| PRIORITY | 3 | Next available | Y | 2022-08-01 |   |   |
| PRIORITY | 4 | Cosmetic / defer | N | 2025-09-02 | 3 | Open orders converted to 3 |
| DELAY\_CODE | PL | Parts - local or shop stock-out | Y | 2026-04-20 |   |   |
| DELAY\_CODE | PF | Parts - factory order or backorder | Y | 2026-04-20 |   |   |
| DELAY\_CODE | LB | No technician available | Y | 2026-04-20 |   |   |
| DELAY\_CODE | VN | At or waiting for outside vendor | Y | 2026-04-20 |   |   |
| DELAY\_CODE | CU | Unit not released by customer | Y | 2026-04-20 |   |   |
| DELAY\_CODE | WX | Weather / ramp closed | Y | 2026-04-20 |   |   |
| DELAY\_CODE | TL | Tooling or shop space | Y | 2026-04-20 |   |   |
| DELAY\_CODE | 1 | Awaiting parts | N | 2026-04-20 | PL or PF | Not converted - stays on orders coded before go-live |
| DELAY\_CODE | 2 | Awaiting labor | N | 2026-04-20 | LB | Not converted - stays on orders coded before go-live |
| DELAY\_CODE | 3 | Awaiting vendor | N | 2026-04-20 | VN | Not converted - stays on orders coded before go-live |
| DELAY\_CODE | 4 | Unit not released by customer | N | 2026-04-20 | CU | Not converted - stays on orders coded before go-live |
| DELAY\_CODE | 5 | Weather | N | 2026-04-20 | WX | Not converted - stays on orders coded before go-live |
| DELAY\_CODE | 9 | Other | N | 2026-04-20 |   | No replacement |
| SYS\_CODE | 01 | Engine | Y | 2022-08-01 |   |   |
| SYS\_CODE | 02 | Fuel system | Y | 2022-08-01 |   |   |
| SYS\_CODE | 03 | Brakes | Y | 2022-08-01 |   |   |
| SYS\_CODE | 04 | Steering | Y | 2022-08-01 |   |   |
| SYS\_CODE | 05 | Hydraulics | Y | 2022-08-01 |   |   |
| SYS\_CODE | 06 | Electrical, 12/24 V, incl. lights | Y | 2026-04-20 |   |   |
| SYS\_CODE | 07 | Tow coupling / hitch | Y | 2022-08-01 |   |   |
| SYS\_CODE | 08 | Conveyor belt and drive | Y | 2022-08-01 |   |   |
| SYS\_CODE | 09 | Generator / 400 Hz output | Y | 2022-08-01 |   |   |
| SYS\_CODE | 10 | Transmission and drive axle | Y | 2022-08-01 |   |   |
| SYS\_CODE | 11 | Tires and wheels | Y | 2022-08-01 |   |   |
| SYS\_CODE | 12 | Body, cab and frame | Y | 2022-08-01 |   |   |
| SYS\_CODE | 13 | Lights | N | 2026-04-20 | 06 | Not converted - stays on orders coded before go-live |
| SYS\_CODE | 14 | Lavatory tank and pump | Y | 2022-08-01 |   |   |
| SYS\_CODE | 15 | Traction battery and charger | Y | 2026-04-20 |   | Electric units |
| SYS\_CODE | 16 | Traction motor and controller | Y | 2026-04-20 |   | Electric units |
| CAUSE\_CODE | 10 | Normal wear | Y | 2022-08-01 |   |   |
| CAUSE\_CODE | 20 | Operator or impact damage | Y | 2022-08-01 |   |   |
| CAUSE\_CODE | 30 | Servicing missed or done wrong | Y | 2022-08-01 |   |   |
| CAUSE\_CODE | 40 | Defective part | Y | 2022-08-01 |   |   |
| CAUSE\_CODE | 50 | Not determined | Y | 2022-08-01 |   |   |
| CAUSE\_CODE | 60 | Corrosion / salt exposure | Y | 2025-05-12 |   |   |
| ACTION\_CODE | A | Adjusted | Y | 2022-08-01 |   |   |
| ACTION\_CODE | C | Cleaned or serviced | Y | 2022-08-01 |   |   |
| ACTION\_CODE | R | Replaced part | Y | 2022-08-01 |   |   |
| ACTION\_CODE | P | Repaired in place | Y | 2022-08-01 |   |   |
| ACTION\_CODE | T | Tested, no fault found | Y | 2022-08-01 |   |   |
| ACTION\_CODE | D | Deferred to later order | Y | 2022-08-01 |   |   |

… (14 more rows in the original file)

**Sheet: Reports**

| REPORT | COLUMN | EXPRESSION | FORMAT | LAST\_CHANGED |
|---|---|---|---|---|
| MDR-1 | Selection | (OOS\_FLAG = Y and DOWN\_START before month end and (UP\_TIME empty or on/after month start)) OR CLOSE\_DT in month OR PM\_DUE\_DT in month. STATUS CX left out. |   | 2026-04-20 |
| MDR-1 | Columns | All active fields with IN\_MDR1 = Y, in SEQ order |   | 2026-04-20 |
| M-2 | Class | EQ\_CLASS | Text | 2022-08-01 |
| M-2 | Units | COUNT units in service on any day of the month | 0 | 2022-08-01 |
| M-2 | Sched hrs | SUM over units (days in service in month x 20). Days in service run from IN\_SVC\_DT to OUT\_SVC\_DT, both included. | #,##0 | 2026-04-20 |
| M-2 | Down hrs | SUM(DOWN\_HRS\_RPT) where WO\_TYPE attribute 'Counts against availability' = Y | #,##0.0 | 2026-04-20 |
| M-2 | Avail % | (Sched hrs - Down hrs) / Sched hrs x 100 | 0.0 | 2022-08-01 |
| M-2 | Unsched | COUNT orders where WO\_TYPE = UNS and OOS\_FLAG = Y and UP\_TIME in month | 0 | 2026-04-20 |
| M-2 | MTTR hrs | SUM(DOWN\_HRS - PARTS\_WAIT\_HRS) / Unsched, same orders as Unsched. Full order hours, not only the part in the month. | 0.0 | 2026-04-20 |
| M-2 | PM due | COUNT orders where WO\_TYPE = PM and PM\_DUE\_DT in month | 0 | 2022-08-01 |
| M-2 | PM on time | COUNT PM due orders where date of UP\_TIME is on or before PM\_DUE\_DT + PM\_GRACE\_DAYS. Not done = not on time. | 0 | 2026-04-20 |
| M-2 | PM % | PM on time / PM due x 100. Prints n/a when PM due = 0. | 0.0 | 2022-08-01 |
| M-2 | All classes | Same expressions over all units and orders. Not an average of the class lines. |   | 2022-08-01 |

**Sheet: Roles**

| ROLE | OPEN ORDER | EDIT ORDER | CLOSE / CANCEL | RELEASE FROM QI | EDIT CLOSED ORDER BEFORE LOCK | EDIT AFTER LOCK | LAST\_CHANGED |
|---|---|---|---|---|---|---|---|
| Technician | Y | Y |   |   |   |   | 2022-08-01 |
| Shop Lead | Y | Y | Y |   | Y |   | 2022-08-01 |
| Inspector |   | QA\_BY, STATUS only |   | Y |   |   | 2026-04-20 |
| Parts |   | Parts issue only |   |   |   |   | 2022-08-01 |
| Admin | Y | Y | Y |   | Y | Y | 2022-08-01 |
| Customer viewer |   |   |   |   |   |   | 2026-04-20 |
