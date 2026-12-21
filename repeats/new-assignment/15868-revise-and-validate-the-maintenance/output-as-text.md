# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MDR-G-01\_RevD.docx

[Open the file](output/MDR-G-01_RevD.docx) · Word document, 113 KB

**Maintenance Data Reporting Guide**

How to record maintenance work in WrenchLine, and how the monthly reports are made from it

| **Document**   | **MDR-G-01**                                                                                     |
|----------------|--------------------------------------------------------------------------------------------------|
| Revision       | D                                                                                                |
| Effective date |                                                                                                  |
| System         | WrenchLine CMMS 4.2.1                                                                            |
| Prepared by    | Joshua Lopez, June 9, 2026                                                                       |
| Approved by    | Joyce Bailey, General Manager. Signature: Date:                                                  |
| Users          | Technicians, shop leads, inspectors, parts counter, system administrator, customer station staff |

#### 1. Purpose and scope

This guide covers the maintenance records we keep on ground support equipment at Charleston International Airport: what goes in each field of a work order, what the codes mean, and how the two monthly outputs are worked out. Technicians, shop leads and inspectors use it when working on orders. Customers use it to read the reports and the data file they download from the customer portal.

It does not cover the parts stockroom screens, purchasing or billing.

#### 2. System overview

WrenchLine is our maintenance management system. Every job on a unit is one work order. Each order is tied to a unit in the Equipment Register, which supplies the class, the customer and the in-service dates. The PM scheduler raises preventive maintenance (PM) orders 14 days before they are due.

Two outputs come from the work orders each month:

- MDR-1, Maintenance Data Extract: a CSV file with one line for each work order.

- M-2, Fleet Availability Report: a one-page PDF with availability, repair time and PM compliance by equipment class.

All times are local time on a 24-hour clock.

**Table 1. Roles**

| **Role**        | **What they do in WrenchLine**                                                                                                                  |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| Technician      | Opens orders, fills them in, sets status through Complete. Does not set Waiting vendor or release an order from Awaiting inspection.            |
| Shop Lead       | Everything a technician does. Reviews, closes and cancels orders. Corrects closed orders before the month locks.                                |
| Inspector       | Enters Inspected by and releases orders from Awaiting inspection to Complete. Does not edit other fields.                                       |
| Parts           | Issues parts to orders. Does not edit other fields.                                                                                             |
| Admin           | Maintains codes, users and the register. Can open, edit, close and cancel orders. Corrects orders after the month locks and reruns the reports. |
| Customer viewer | Downloads the M-2 and the customer's own MDR-1 file from the customer portal. Cannot open, edit or close orders.                                |

#### 3. Life of a work order

An order moves through the statuses in Figure 1. The system allows only the moves shown. Only a shop lead can send a Complete order back to In progress. A Closed order cannot be reopened.

A brake, steering or tow coupling job (system code 03, 04 or 07) needs a second person, the inspector, to release the unit. Set it to Awaiting inspection before Complete. WrenchLine warns if Inspected by is empty on these jobs but does not stop the order from being completed and closed.

(picture: Work order statuses and allowed moves: OP to IP or CX; IP to WP, WV, QI or CM; WP and WV back to IP; QI to CM (Inspector) or IP; CM to CL, or back to IP (Shop Lead only).)

**Figure 1. Work order statuses**

**Table 2. Status codes**

| **Code** | **Status**          | **Meaning**                                                      | **Set by**                     |
|----------|---------------------|------------------------------------------------------------------|--------------------------------|
| OP       | Open                | Order saved, no one working on it yet.                           | System                         |
| IP       | In progress         | A technician has started.                                        | Technician, Shop Lead          |
| WP       | Waiting parts       | Work has stopped for parts. The time counts as Parts wait hours. | Technician, Shop Lead          |
| WV       | Waiting vendor      | The unit is with an outside vendor or waiting for one.           | Shop Lead                      |
| QI       | Awaiting inspection | Repair is done. The inspector has not released the unit yet.     | Technician, Shop Lead          |
| CM       | Complete            | Work is done and the unit is back in service.                    | Technician; from QI, Inspector |
| CL       | Closed              | Shop lead has reviewed the order. No more status changes.        | Shop Lead                      |
| CX       | Cancelled           | Opened in error or duplicate. Left out of both outputs.          | Shop Lead                      |

#### 4. Filling in a work order

1.  Header tab. Pick the unit. Class and customer fill in on their own. Choose the order type and priority.

2.  Text tab. Type the complaint as the operator gave it.

3.  Downtime tab. Answer Out of service? Y if the unit cannot be used while the order is worked, N for a running repair. If Y, enter Out of service from. Use the time it was taken out of use, not the time you opened the order.

4.  Save. The system gives the order number and stamps the open time.

5.  Set status to IP when you start and enter your technician number. Set WP if you stop for parts. A shop lead sets WV if the unit goes to an outside vendor. Set IP again when work restarts.

6.  Work tab. Enter action, labor hours and the meter reading. On unscheduled and accident orders, also enter system and cause. Set Warranty claim? to Y if parts or labor will be claimed from the maker. The order cannot be completed without the meter reading.

7.  If down hours are more than 8 on an unscheduled or accident order, choose a delay reason.

8.  Write up the work done.

9.  On a brake, steering or tow coupling job, set status to QI. The inspector checks the unit and enters their number in Inspected by. The inspector cannot be the technician on the order.

10. When the unit goes back to the ramp, enter Returned to service and set status to CM. On a QI order, a technician or shop lead enters Returned to service, then the inspector sets CM.

11. The shop lead reviews the order and closes it.

#### 5. Downtime

Down hours run from Out of service from to Returned to service, but only the hours inside the operating window count. The window is 04:00 to 24:00 every day, holidays included, which is 20 hours a day. Midnight to 04:00 does not count. Changing the status does not stop the clock. A running repair (Out of service? = N) has 0.00 down hours. If the unit is still down when a report runs, hours count up to the run time.

Down hours in month is the part of Down hours that falls inside the report month. The M-2 uses it for availability.

Parts wait hours are the operating window hours the order spent in status WP. They are included in Down hours. The M-2 takes them out of repair time (MTTR) but not out of availability.

Example (made up): a belt loader goes out of service at 21:00 on May 31 and is returned at 07:30 on June 1. Count 21:00 to 24:00 (3.00) and 04:00 to 07:30 (3.50). Down hours are 6.50. Down hours in month are 3.00 in the May report and 3.50 in the June report.

#### 6. Field dictionary

Fields are listed in the order they appear in the MDR-1 file. Filled by: User = typed or picked, Auto = filled by the system, Calc = worked out by the system.

| **Field**      | **Screen label**    | **Type, length** | **Filled by** | **When required**                              | **MDR-1** | **Definition**                                                                                                   |
|----------------|---------------------|------------------|---------------|------------------------------------------------|-----------|------------------------------------------------------------------------------------------------------------------|
| WO_NO          | Work Order No.      | Text 9           | Auto          | Always                                         | Y         | Order number, Wyy-nnnnn. Assigned at first save.                                                                 |
| UNIT_NO        | Unit                | Lookup 7         | User          | Always                                         | Y         | Unit number from the Equipment Register, such as BLT-04.                                                         |
| EQ_CLASS       | Class               | Code 3           | Auto          | Always                                         | Y         | Equipment class from the register. Table 5.                                                                      |
| CUST_CODE      | Customer            | Code 4           | Auto          | Always                                         | Y         | Customer that has the unit. Table 5.                                                                             |
| WO_TYPE        | Order type          | Code 3           | User          | Always                                         | Y         | Why the order was raised. Table 4.                                                                               |
| PRIORITY       | Priority            | Code 1           | User          | Always                                         | Y         | 1 to 3. Table 4.                                                                                                 |
| STATUS         | Status              | Code 2           | User          | Always                                         | Y         | Where the order stands. Table 2.                                                                                 |
| OPEN_DT        | Opened              | DateTime 16      | Auto          | Always                                         | Y         | Time of first save.                                                                                              |
| OOS_FLAG       | Out of service?     | Y/N 1            | User          | Always                                         | Y         | Y if the unit cannot be used while the order is worked. N for a running repair.                                  |
| DOWN_START     | Out of service from | DateTime 16      | User          | OOS_FLAG is Y                                  | Y         | Time the unit was taken out of use. Cannot be later than now.                                                    |
| UP_TIME        | Returned to service | DateTime 16      | User          | OOS_FLAG is Y, at CM                           | Y         | Time the unit was handed back to the ramp. Must be later than DOWN_START.                                        |
| CLOSE_DT       | Closed              | DateTime 16      | Auto          | At CL                                          | Y         | Time the shop lead closed the order.                                                                             |
| DOWN_HRS       | Down hours          | Number 7.2       | Calc          | \-                                             | Y         | Hours from DOWN_START to UP_TIME inside the operating window. 0.00 when OOS_FLAG is N. Section 5.                |
| DOWN_HRS_RPT   | Down hours in month | Number 7.2       | Calc          | \-                                             | Y         | The part of DOWN_HRS that falls inside the report month. Section 5.                                              |
| PARTS_WAIT_HRS | Parts wait hours    | Number 7.2       | Calc          | \-                                             | Y         | Operating window hours in status WP. Included in DOWN_HRS. Section 5.                                            |
| DELAY_CODE     | Delay reason        | Code 2           | User          | WO_TYPE UNS or ACC with DOWN_HRS over 8, at CM | Y         | Main reason for a long job. One only. Table 4.                                                                   |
| METER_HRS      | Meter               | Number 7.1       | User          | At CM                                          | Y         | Hour meter at completion. Cannot be lower than the last reading.                                                 |
| SYS_CODE       | System              | Code 2           | User          | WO_TYPE UNS or ACC, at CM                      | Y         | System that failed. Code the failed system, not the symptom. Table 3.                                            |
| CAUSE_CODE     | Cause               | Code 2           | User          | WO_TYPE UNS or ACC, at CM                      | Y         | Why it failed. Table 4.                                                                                          |
| ACTION_CODE    | Action              | Code 1           | User          | At CM                                          | Y         | Main action that fixed it. Table 4.                                                                              |
| LABOR_HRS      | Labor hours         | Number 5.1       | User          | At CM                                          | Y         | Total hands-on hours for all technicians, in steps of 0.1.                                                       |
| TECH_ID        | Technician          | Text 5           | User          | At IP                                          | Y         | Number of the lead technician.                                                                                   |
| QA_BY          | Inspected by        | Text 5           | User          | SYS_CODE 03, 04 or 07. Warning only.           | Y         | Number of the inspector who released the unit. Cannot be the same as TECH_ID. The order can be saved without it. |
| PM_LEVEL       | PM level            | Code 1           | Auto          | WO_TYPE PM                                     | Y         | From the PM scheduler. Table 4.                                                                                  |
| PM_DUE_DT      | PM due              | Date 10          | Auto          | WO_TYPE PM                                     | Y         | Due date from the PM scheduler.                                                                                  |
| WARR_FLAG      | Warranty claim?     | Y/N 1            | User          | At CM                                          | Y         | Y if parts or labor will be claimed from the maker. Defaults to N.                                               |
| COMPLAINT      | Complaint           | Text 250         | User          | Always                                         | Y         | What the operator reported.                                                                                      |
| CORR_ACTION    | Work done           | Text 500         | User          | At CM                                          | Y         | What was found and what was done.                                                                                |
| VENDOR_PO      | Vendor PO           | Text 10          | User          | Optional                                       | N         | PO number for outside repair.                                                                                    |
| PARTS_COST     | Parts cost          | Currency 9.2     | Calc          | \-                                             | N         | Cost of parts issued to the order.                                                                               |

#### 7. Code tables

Retired codes can no longer be picked, but they stay on older orders and can still appear in an extract. Delay codes 1 to 5 and 9 and system code 13 stay on orders coded before April 20, 2026. Priority 4 stays only on orders closed before September 2, 2025.

**Table 3. System codes (SYS_CODE)**

| **Code** | **System**                                     | **If retired, use** |
|----------|------------------------------------------------|---------------------|
| 01       | Engine                                         |                     |
| 02       | Fuel system                                    |                     |
| 03       | Brakes                                         |                     |
| 04       | Steering                                       |                     |
| 05       | Hydraulics                                     |                     |
| 06       | Electrical, 12/24 V, incl. lights              |                     |
| 07       | Tow coupling / hitch                           |                     |
| 08       | Conveyor belt and drive                        |                     |
| 09       | Generator / 400 Hz output                      |                     |
| 10       | Transmission and drive axle                    |                     |
| 11       | Tires and wheels                               |                     |
| 12       | Body, cab and frame                            |                     |
| 13       | Lights                                         | Retired. Use 06.    |
| 14       | Lavatory tank and pump                         |                     |
| 15       | Traction battery and charger (electric units)  |                     |
| 16       | Traction motor and controller (electric units) |                     |

**Table 4. Other work order codes**

| **Field**   | **Code** | **Meaning**                                                           | **If retired, use**      |
|-------------|----------|-----------------------------------------------------------------------|--------------------------|
| WO_TYPE     | UNS      | Unscheduled repair                                                    |                          |
| WO_TYPE     | PM       | Preventive maintenance                                                |                          |
| WO_TYPE     | INS      | Inspection                                                            |                          |
| WO_TYPE     | ACC      | Accident / damage. Does not count against availability.               |                          |
| WO_TYPE     | MOD      | Customer-requested modification. Does not count against availability. |                          |
| PRIORITY    | 1        | Flight affected - respond now                                         |                          |
| PRIORITY    | 2        | Same shift                                                            |                          |
| PRIORITY    | 3        | Next available                                                        |                          |
| PRIORITY    | 4        | Cosmetic / defer                                                      | Retired. Use 3.          |
| DELAY_CODE  | PL       | Parts - local or shop stock-out                                       |                          |
| DELAY_CODE  | PF       | Parts - factory order or backorder                                    |                          |
| DELAY_CODE  | LB       | No technician available                                               |                          |
| DELAY_CODE  | VN       | At or waiting for outside vendor                                      |                          |
| DELAY_CODE  | CU       | Unit not released by customer                                         |                          |
| DELAY_CODE  | WX       | Weather / ramp closed                                                 |                          |
| DELAY_CODE  | TL       | Tooling or shop space                                                 |                          |
| DELAY_CODE  | 1        | Awaiting parts                                                        | Retired. Use PL or PF.   |
| DELAY_CODE  | 2        | Awaiting labor                                                        | Retired. Use LB.         |
| DELAY_CODE  | 3        | Awaiting vendor                                                       | Retired. Use VN.         |
| DELAY_CODE  | 4        | Unit not released by customer                                         | Retired. Use CU.         |
| DELAY_CODE  | 5        | Weather                                                               | Retired. Use WX.         |
| DELAY_CODE  | 9        | Other                                                                 | Retired. No replacement. |
| CAUSE_CODE  | 10       | Normal wear                                                           |                          |
| CAUSE_CODE  | 20       | Operator or impact damage                                             |                          |
| CAUSE_CODE  | 30       | Servicing missed or done wrong                                        |                          |
| CAUSE_CODE  | 40       | Defective part                                                        |                          |
| CAUSE_CODE  | 50       | Not determined                                                        |                          |
| CAUSE_CODE  | 60       | Corrosion / salt exposure                                             |                          |
| ACTION_CODE | A        | Adjusted                                                              |                          |
| ACTION_CODE | C        | Cleaned or serviced                                                   |                          |
| ACTION_CODE | R        | Replaced part                                                         |                          |
| ACTION_CODE | P        | Repaired in place                                                     |                          |
| ACTION_CODE | T        | Tested, no fault found                                                |                          |
| ACTION_CODE | D        | Deferred to later order                                               |                          |
| PM_LEVEL    | A        | 90-day service                                                        |                          |
| PM_LEVEL    | B        | 180-day service                                                       |                          |
| PM_LEVEL    | C        | Annual service and load test                                          |                          |

**Table 5. Equipment classes and customers**

| **Field** | **Code** | **Meaning**                    |
|-----------|----------|--------------------------------|
| EQ_CLASS  | TUG      | Baggage tractor, gas or diesel |
| EQ_CLASS  | ETG      | Baggage tractor, electric      |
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

| **When**                | **What**                                                                                                                                        |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| 7th of the month, 23:59 | Orders for the last month lock.                                                                                                                 |
| 8th of the month, 06:00 | M-2 is run.                                                                                                                                     |
| 8th of the month, 06:15 | MDR-1 is run.                                                                                                                                   |
| After the runs          | Customers download the M-2 and their own MDR-1 file from the customer portal. The shop gets a printed M-2 and the MDR-1 file for all customers. |

##### 8.2 M-2 Fleet Availability Report

One line for each equipment class and one for the whole fleet. The fleet line is worked out from all units and orders. It is not an average of the class lines.

The M-2 covers the units of all customers. A customer's MDR-1 file holds only that customer's units, so it cannot be used to work out a class line that includes other customers' units, or the fleet line.

**Table 6. M-2 columns**

| **Column** | **How it is worked out**                                                                                                               |
|------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Units      | Units in service on any day of the month.                                                                                              |
| Sched hrs  | Days each unit was in service in the month x 20, added up. The first and last day in service both count.                               |
| Down hrs   | Total DOWN_HRS_RPT of UNS, PM and INS orders. ACC and MOD orders do not count.                                                         |
| Avail %    | (Sched hrs - Down hrs) / Sched hrs x 100                                                                                               |
| Unsched    | Number of UNS orders with OOS_FLAG Y and UP_TIME in the month.                                                                         |
| MTTR hrs   | Total of (DOWN_HRS - PARTS_WAIT_HRS) of those UNS orders / Unsched. Uses the full hours of each order, not only the part in the month. |
| PM due     | Number of PM orders with PM_DUE_DT in the month.                                                                                       |
| PM on time | PM due orders with UP_TIME no later than 7 days after PM_DUE_DT. A PM that is not done is not on time.                                 |
| PM %       | PM on time / PM due x 100. Prints n/a when no PM is due.                                                                               |

Hours and percentages print to one decimal, Sched hrs to a whole number.

Example, belt loaders, May 2026: 9 units in service all month. Sched hrs = 9 x 31 x 20 = 5,580. Down hrs in the month were 143.16 on UNS orders, 7.82 on PM and 1.32 on INS, 152.3 in all. One ACC order (70.40) and one MOD order (12.83) do not count. Avail % = (5,580 - 152.3) / 5,580 x 100 = 97.3.

##### 8.3 MDR-1 Maintenance Data Extract

The file holds every order that meets at least one of these tests, except cancelled orders. The same order can be in more than one month's file.

- The unit was out of service (OOS_FLAG Y) for any part of the month.

- CLOSE_DT is in the month.

- PM_DUE_DT is in the month.

| **Item**     | **Rule**                                                                                                                        |
|--------------|---------------------------------------------------------------------------------------------------------------------------------|
| File name    | MDR1_customer_YYYYMM.csv, such as MDR1_SNDP_202605.csv                                                                          |
| Format       | Comma separated, UTF-8, first row is the field names. Text that holds a comma is in double quotes.                              |
| Columns      | The fields marked Y under MDR-1 in Section 6, in that order.                                                                    |
| Dates        | YYYY-MM-DD HH:MM. PM_DUE_DT is YYYY-MM-DD.                                                                                      |
| Empty fields | Left empty.                                                                                                                     |
| Files        | One for each customer, with that customer's units only. The file for all customers (MDR1_ALL_YYYYMM.csv) goes to the shop only. |

#### 9. Corrections

Before the month locks, a shop lead can correct a closed order. The order stays Closed. After it locks, only the administrator can change it. Give the order number, the field, the right value and the reason. The system will not take the change without a reason. The administrator makes the change and reruns the month's reports. Customers download the new copies from the customer portal.

#### 10. Revision history

A vertical line in the left margin marks each item changed in Revision D.

[TABLE]

## MDR-G-01\_RevD\_VAL.xlsx

[Open the file](output/MDR-G-01_RevD_VAL.xlsx) · Excel workbook, 81 KB

**Sheet: Summary**

| Validation record for MDR-G-01 Revision D |   |
|---|---|
| Maintenance Data Reporting Guide. Stono Ramp Equipment Services, LLC. Record required by DOC-001 Rev B, section 4. |   |
| Document | MDR-G-01\_RevD.docx |
| System | WrenchLine CMMS 4.2.1, live 2026-04-20 |
| Prepared by | Joshua Lopez, June 9, 2026 |
| Configuration export | WrenchLine\_Config\_Export\_2026-06-08.xlsx, run 2026-06-08 16:42 |
| Change log | WrenchLine\_Change\_Log.xlsx, CR-041 to CR-059 |
| Report checked | M-2\_Fleet\_Availability\_2026-05.pdf, run 2026-06-08 06:00 |
| Extract checked | MDR1\_ALL\_202605.csv, 111 orders |
| Register | Equipment\_Register\_2026-06-08.csv, 44 units |
| Check | Result |
| A. Definitions checked | 144 |
| Match | 70 |
| Corrected (guide changed) | 72 |
| System (system needs action) | 2 |
| B. M-2 figures recomputed | 81 |
| Figures that differ | 0 |
| C. Extract rules tested | 36 |
| Exceptions | 3 |
| D. Open items | 11 |
| Sheets |   |
| A Definitions | Every field, status, code, role, setting and report definition: Rev C, system, Rev D, result, CR |
| B M-2 recheck | Printed, recomputed and difference, with formulas. Also proves the two guide examples |
| C Extract checks | Rules, counts and exceptions by order number |
| D Open items | What needs action and who should act |
| CR check | Each request compared with the live system |
| May extract, Register, Codes | Source data used by the formulas |

**Sheet: A Definitions**

| A. Definitions checked against the configuration export |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Export run 2026-06-08 16:42. Match = no change needed. Corrected = the guide was changed. System = the system needs action. "New" items show "Not in Rev C". |   |   |   |   |   |   |   |   |   |   |
| No. | Type | Item | Guide section | Rev C said | System has | Rev D says | Result | CR | Open item | Note |
| 1 | Field | WO\_NO | 6 | Work Order No. \| Text 9 \| Auto \| Always \| Y \| Order number, Wyy-nnnnn. Assigned at first save. | Work Order No. \| Text 9 \| Auto \| Required: Always \| Check: - \| MDR-1: Y \| Active: Y \| Assigned when the order is saved. Wyy-nnnnn. | Work Order No. \| Text 9 \| Auto \| Always \| Y \| Order number, Wyy-nnnnn. Assigned at first save. | Match |   |   |   |
| 2 | Field | UNIT\_NO | 6 | Unit \| Lookup 7 \| User \| Always \| Y \| Unit number from the Equipment Register, such as BLT-04. | Unit \| Lookup 7 \| User \| Required: Always \| Check: STOP - must exist in Equipment Register \| MDR-1: Y \| Active: Y \| Scan or pick from list. Class and customer fill from the register. | Unit \| Lookup 7 \| User \| Always \| Y \| Unit number from the Equipment Register, such as BLT-04. | Match |   | OI-11 | Definition matches. The help text says "Scan", but tablet scanning (CR-050) is deferred. |
| 3 | Field | EQ\_CLASS | 6 | Class \| Code 3 \| Auto \| Always \| Y \| Equipment class from the register. Table 5. | Class \| Code 3 \| Auto \| Required: Always \| Check: - \| MDR-1: Y \| Active: Y \| From Equipment Register. | Class \| Code 3 \| Auto \| Always \| Y \| Equipment class from the register. Table 5. | Match |   |   |   |
| 4 | Field | CUST\_CODE | 6 | Customer \| Code 4 \| Auto \| Always \| Y \| Customer that has the unit. Table 5. | Customer \| Code 4 \| Auto \| Required: Always \| Check: - \| MDR-1: Y \| Active: Y \| From Equipment Register. | Customer \| Code 4 \| Auto \| Always \| Y \| Customer that has the unit. Table 5. | Match |   |   |   |
| 5 | Field | WO\_TYPE | 6 | Order type \| Code 3 \| User \| Always \| Y \| Why the order was raised. Table 4. | Order type \| Code 3 \| User \| Required: Always \| Check: STOP - active codes only \| MDR-1: Y \| Active: Y \| PM orders are raised by the PM scheduler, 14 days before due. | Order type \| Code 3 \| User \| Always \| Y \| Why the order was raised. Table 4. | Match |   |   |   |
| 6 | Field | PRIORITY | 6 | Priority \| Code 1 \| User \| Always \| Y \| 1 to 4. Table 4. | Priority \| Code 1 \| User \| Required: Always \| Check: STOP - active codes only \| MDR-1: Y \| Active: Y \| 1 to 3. | Priority \| Code 1 \| User \| Always \| Y \| 1 to 3. Table 4. | Corrected | CR-043 |   | Range 1 to 3, was 1 to 4. |
| 7 | Field | STATUS | 6 | Status \| Code 2 \| User \| Always \| Y \| Where the order stands. Table 2. | Status \| Code 2 \| User \| Required: Always \| Check: STOP - allowed moves only (see Codes, STATUS) \| MDR-1: Y \| Active: Y \| Set to OP when saved. | Status \| Code 2 \| User \| Always \| Y \| Where the order stands. Table 2. | Match |   |   |   |
| 8 | Field | OPEN\_DT | 6 | Opened \| DateTime 16 \| Auto \| Always \| Y \| Time of first save. | Opened \| DateTime 16 \| Auto \| Required: Always \| Check: - \| MDR-1: Y \| Active: Y \| Stamped when the order is saved. | Opened \| DateTime 16 \| Auto \| Always \| Y \| Time of first save. | Match |   |   |   |
| 9 | Field | OOS\_FLAG | 6 | Not in Rev C | Out of service? \| Y/N 1 \| User \| Required: Always \| Check: STOP \| MDR-1: Y \| Active: Y \| Y if the unit cannot be used while the order is worked. N for a running repair. | Out of service? \| Y/N 1 \| User \| Always \| Y \| Y if the unit cannot be used while the order is worked. N for a running repair. | Corrected | CR-048 |   | New field. |
| 10 | Field | DOWN\_START | 6 | Out of service from \| DateTime 16 \| User \| If unit is out of use \| Y \| Time the unit was taken out of use. Cannot be later than now. | Out of service from \| DateTime 16 \| User \| Required: OOS\_FLAG = Y \| Check: STOP - not later than current time \| MDR-1: Y \| Active: Y \| Time the unit was taken out of use, not the time the order was opened. | Out of service from \| DateTime 16 \| User \| OOS\_FLAG is Y \| Y \| Time the unit was taken out of use. Cannot be later than now. | Corrected | CR-048 |   | Required by OOS\_FLAG. |
| 11 | Field | UP\_TIME | 6 | Returned to service \| DateTime 16 \| User \| If DOWN\_START is filled, at CM \| Y \| Time the unit was handed back to the ramp. Must be later than DOWN\_START. | Returned to service \| DateTime 16 \| User \| Required: OOS\_FLAG = Y and STATUS = CM \| Check: STOP - must be later than DOWN\_START \| MDR-1: Y \| Active: Y \| Time the unit was handed back to the ramp. | Returned to service \| DateTime 16 \| User \| OOS\_FLAG is Y, at CM \| Y \| Time the unit was handed back to the ramp. Must be later than DOWN\_START. | Corrected | CR-048 |   | Required by OOS\_FLAG at CM. |
| 12 | Field | CLOSE\_DT | 6 | Closed \| DateTime 16 \| Auto \| At CL \| Y \| Time the shop lead closed the order. | Closed \| DateTime 16 \| Auto \| Required: STATUS = CL \| Check: - \| MDR-1: Y \| Active: Y \| Stamped when the shop lead closes the order. | Closed \| DateTime 16 \| Auto \| At CL \| Y \| Time the shop lead closed the order. | Match |   |   |   |
| 13 | Field | DOWN\_HRS | 6 | Down hours \| Number 7.2 \| Calc \| - \| Y \| Hours from DOWN\_START to UP\_TIME, around the clock. Section 5. | Down hours \| Number 7.2 \| Calc \| Required: - \| Check: - \| MDR-1: Y \| Active: Y \| DOWN\_START to UP\_TIME, counting only hours inside the operating window (see Settings). Still down: counted to run time. 0.00 when OOS\_FLAG = N. | Down hours \| Number 7.2 \| Calc \| - \| Y \| Hours from DOWN\_START to UP\_TIME inside the operating window. 0.00 when OOS\_FLAG is N. Section 5. | Corrected | CR-044, CR-048 |   | Operating window only, was around the clock. |
| 14 | Field | DOWN\_HRS\_RPT | 6 | Not in Rev C | Down hours in month \| Number 7.2 \| Calc \| Required: - \| Check: - \| MDR-1: Y \| Active: Y \| The part of DOWN\_HRS that falls inside the report month. | Down hours in month \| Number 7.2 \| Calc \| - \| Y \| The part of DOWN\_HRS that falls inside the report month. Section 5. | Corrected | CR-052 |   | New field. |
| 15 | Field | PARTS\_WAIT\_HRS | 6 | Not in Rev C | Parts wait hours \| Number 7.2 \| Calc \| Required: - \| Check: - \| MDR-1: Y \| Active: Y \| Operating-window hours the order spent in status WP. Included in DOWN\_HRS. | Parts wait hours \| Number 7.2 \| Calc \| - \| Y \| Operating window hours in status WP. Included in DOWN\_HRS. Section 5. | Corrected | CR-052 |   | New field. |
| 16 | Field | DELAY\_CODE | 6 | Delay reason \| Code 2 \| User \| DOWN\_HRS over 24 \| Y \| Main reason for a long job. One only. Table 4. | Delay reason \| Code 2 \| User \| Required: DOWN\_HRS &gt; 8 and WO\_TYPE = UNS or ACC \| Check: STOP at CM - active codes only \| MDR-1: Y \| Active: Y \| Main reason for the delay. One code per order. | Delay reason \| Code 2 \| User \| WO\_TYPE UNS or ACC with DOWN\_HRS over 8, at CM \| Y \| Main reason for a long job. One only. Table 4. | Corrected | CR-056 |   | Over 8 hours on UNS and ACC, was over 24 on any type. |
| 17 | Field | METER\_HRS | 6 | Meter \| Number 7.1 \| User \| Optional \| Y \| Hour meter at completion. Cannot be lower than the last reading. | Meter \| Number 7.1 \| User \| Required: STATUS = CM \| Check: STOP - not lower than last reading \| MDR-1: Y \| Active: Y \| Hour meter at completion. | Meter \| Number 7.1 \| User \| At CM \| Y \| Hour meter at completion. Cannot be lower than the last reading. | Corrected | CR-056 |   | Required at CM, was optional. |
| 18 | Field | SYS\_CODE | 6 | System \| Code 2 \| User \| WO\_TYPE UNS or ACC, at CM \| Y \| System that failed. Code the failed system, not the symptom. Table 3. | System \| Code 2 \| User \| Required: WO\_TYPE = UNS or ACC \| Check: STOP at CM - active codes only \| MDR-1: Y \| Active: Y \| System that failed, not the symptom. | System \| Code 2 \| User \| WO\_TYPE UNS or ACC, at CM \| Y \| System that failed. Code the failed system, not the symptom. Table 3. | Match |   |   |   |
| 19 | Field | CAUSE\_CODE | 6 | Cause \| Code 2 \| User \| WO\_TYPE UNS or ACC, at CM \| Y \| Why it failed. Table 4. | Cause \| Code 2 \| User \| Required: WO\_TYPE = UNS or ACC \| Check: STOP at CM - active codes only \| MDR-1: Y \| Active: Y \| Why it failed. | Cause \| Code 2 \| User \| WO\_TYPE UNS or ACC, at CM \| Y \| Why it failed. Table 4. | Match |   |   |   |
| 20 | Field | ACTION\_CODE | 6 | Action \| Code 1 \| User \| At CM \| Y \| Main action that fixed it. Table 4. | Action \| Code 1 \| User \| Required: STATUS = CM \| Check: STOP \| MDR-1: Y \| Active: Y \| Main action that fixed it. | Action \| Code 1 \| User \| At CM \| Y \| Main action that fixed it. Table 4. | Match |   |   |   |
| 21 | Field | LABOR\_HRS | 6 | Labor hours \| Number 5.2 \| User \| At CM \| Y \| Total hands-on hours for all technicians, in steps of 0.25. | Labor hours \| Number 5.1 \| User \| Required: STATUS = CM \| Check: STOP - steps of 0.1 \| MDR-1: Y \| Active: Y \| Total hands-on hours, all technicians. | Labor hours \| Number 5.1 \| User \| At CM \| Y \| Total hands-on hours for all technicians, in steps of 0.1. | Corrected |   | OI-7 | Number 5.1 in steps of 0.1, was 5.2 in steps of 0.25. No CR on the change log. |
| 22 | Field | TECH\_ID | 6 | Technician \| Text 4 \| User \| At IP \| Y \| Number of the lead technician. | Technician \| Text 5 \| User \| Required: STATUS = IP \| Check: STOP - must exist in Users \| MDR-1: Y \| Active: Y \| Lead technician on the order. | Technician \| Text 5 \| User \| At IP \| Y \| Number of the lead technician. | Corrected |   | OI-7 | Length 5, was 4. Live 2025-09-02. No CR on the change log. |
| 23 | Field | QA\_BY | 6 | Not in Rev C | Inspected by \| Text 5 \| User \| Required: SYS\_CODE = 03, 04 or 07 \| Check: WARN - order can be saved without it \| MDR-1: Y \| Active: Y \| Inspector who released the unit. Cannot be the same as TECH\_ID. | Inspected by \| Text 5 \| User \| SYS\_CODE 03, 04 or 07. Warning only. \| Y \| Number of the inspector who released the unit. Cannot be the same as TECH\_ID. The order can be saved without it. | System | CR-049 | OI-1 | New field, added to the guide as it runs. CR-049 asked that the order must not complete without the name. The live check is only a warning. |
| 24 | Field | PM\_LEVEL | 6 | PM level \| Code 1 \| Auto \| WO\_TYPE SCH \| Y \| From the PM scheduler. Table 4. | PM level \| Code 1 \| Auto \| Required: WO\_TYPE = PM \| Check: - \| MDR-1: Y \| Active: Y \| From PM scheduler. | PM level \| Code 1 \| Auto \| WO\_TYPE PM \| Y \| From the PM scheduler. Table 4. | Corrected | CR-045 |   | Order type SCH is now PM. |
| 25 | Field | PM\_DUE\_DT | 6 | PM due \| Date 10 \| Auto \| WO\_TYPE SCH \| Y \| Due date from the PM scheduler. | PM due \| Date 10 \| Auto \| Required: WO\_TYPE = PM \| Check: - \| MDR-1: Y \| Active: Y \| From PM scheduler. | PM due \| Date 10 \| Auto \| WO\_TYPE PM \| Y \| Due date from the PM scheduler. | Corrected | CR-045 |   | Order type SCH is now PM. |
| 26 | Field | WARR\_FLAG | 6 | Not in Rev C | Warranty claim? \| Y/N 1 \| User \| Required: STATUS = CM \| Check: STOP - defaults to N \| MDR-1: Y \| Active: Y \| Y if parts or labor will be claimed from the maker. | Warranty claim? \| Y/N 1 \| User \| At CM \| Y \| Y if parts or labor will be claimed from the maker. Defaults to N. | Corrected | CR-051 |   | New field. |
| 27 | Field | COMPLAINT | 6 | Complaint \| Text 250 \| User \| Always \| Y \| What the operator reported. | Complaint \| Text 250 \| User \| Required: Always \| Check: STOP \| MDR-1: Y \| Active: Y \| What the operator reported. | Complaint \| Text 250 \| User \| Always \| Y \| What the operator reported. | Match |   |   |   |
| 28 | Field | CORR\_ACTION | 6 | Work done \| Text 250 \| User \| At CM \| Y \| What was found and what was done. | Work done \| Text 500 \| User \| Required: STATUS = CM \| Check: STOP \| MDR-1: Y \| Active: Y \| What was found and what was done. | Work done \| Text 500 \| User \| At CM \| Y \| What was found and what was done. | Corrected |   | OI-7 | Length 500, was 250. No CR on the change log. |
| 29 | Field | VENDOR\_PO | 6 | Vendor PO \| Text 10 \| User \| Optional \| N \| PO number for outside repair. | Vendor PO \| Text 10 \| User \| Required: - \| Check: - \| MDR-1: N \| Active: Y \| Outside repair PO number. | Vendor PO \| Text 10 \| User \| Optional \| N \| PO number for outside repair. | Match |   |   |   |
| 30 | Field | PARTS\_COST | 6 | Parts cost \| Currency 9.2 \| Calc \| - \| N \| Cost of parts issued to the order. | Parts cost \| Currency 9.2 \| Calc \| Required: - \| Check: - \| MDR-1: N \| Active: Y \| From parts issued to the order. | Parts cost \| Currency 9.2 \| Calc \| - \| N \| Cost of parts issued to the order. | Match |   |   |   |
| 31 | Field | GATE\_LOC | 6 | Gate / location \| Text 6 \| User \| Optional \| Y \| Where the unit was when reported. | Gate / location \| Text 6 \| User \| Required: - \| Check: - \| MDR-1: N \| Active: N \| Retired. History kept, hidden on form. | Removed | Corrected | CR-048 |   | Taken out of the guide: inactive, hidden on the form and not in MDR-1. |
| 32 | Status | OP | 3, Table 2, Figure 1 | Open \| Order saved, no one working on it yet. \| System \| Next: IP, CX | Open \| Next: IP, CX \| Set by: system | Open \| Order saved, no one working on it yet. \| System \| Next: IP, CX | Match |   |   |   |
| 33 | Status | IP | 3, Table 2, Figure 1 | In progress \| A technician has started. \| Technician, Shop Lead \| Next: WP, CM | In progress \| Next: WP, WV, QI, CM \| Set by: Technician, Shop Lead | In progress \| A technician has started. \| Technician, Shop Lead \| Next: WP, WV, QI, CM | Corrected | CR-049, CR-052 |   | Moves to WV and QI added to Figure 1. |
| 34 | Status | WP | 3, Table 2, Figure 1 | Waiting parts \| Work has stopped for parts. \| Technician, Shop Lead \| Next: IP | Waiting parts \| Next: IP \| Set by: Technician, Shop Lead | Waiting parts \| Work has stopped for parts. The time counts as Parts wait hours. \| Technician, Shop Lead \| Next: IP | Corrected | CR-052 |   | Moves match. Meaning now says the time counts as Parts wait hours. |
| 35 | Status | WV | 3, Table 2, Figure 1 | Not in Rev C | Waiting vendor \| Next: IP \| Set by: Shop Lead | Waiting vendor \| The unit is with an outside vendor or waiting for one. \| Shop Lead \| Next: IP | Corrected | CR-052 |   | New status. |
| 36 | Status | QI | 3, Table 2, Figure 1 | Not in Rev C | Awaiting inspection \| Next: CM, IP \| Set by: Technician, Shop Lead | Awaiting inspection \| Repair is done. The inspector has not released the unit yet. \| Technician, Shop Lead \| Next: CM, IP | Corrected | CR-049 | OI-8 | New status. See OI-8 for who enters Returned to service. |
| 37 | Status | CM | 3, Table 2, Figure 1 | Complete \| Work is done and the unit is back in service. \| Technician \| Next: CL, IP | Complete \| Next: CL, IP \| Set by: Technician; from QI by Inspector | Complete \| Work is done and the unit is back in service. \| Technician; from QI, Inspector \| Next: CL, IP | Corrected | CR-049 | OI-9 | Inspector sets CM from QI. The export names only Technician for IP to CM; Table 1 says a shop lead does everything a technician does. |
| 38 | Status | CL | 3, Table 2, Figure 1 | Closed \| Shop lead has reviewed the order. No more status changes. \| Shop Lead \| Next: none | Closed \| Next: none \| Set by: Shop Lead | Closed \| Shop lead has reviewed the order. No more status changes. \| Shop Lead \| Next: none | Match |   |   |   |
| 39 | Status | CX | 3, Table 2, Figure 1 | Cancelled \| Opened in error or duplicate. Left out of both outputs. \| Shop Lead \| Next: none | Cancelled \| Next: none \| Set by: Shop Lead | Cancelled \| Opened in error or duplicate. Left out of both outputs. \| Shop Lead \| Next: none | Match |   | OI-9 | MDR-1 leaves CX out. The export does not say so for the M-2, but the May M-2 ties to a file with no CX orders. |
| 40 | Code | WO\_TYPE UNS | 7, Table 4 | Unscheduled repair | Unscheduled repair \| Active: Y \| Counts against availability: Y | Unscheduled repair | Match |   |   |   |
| 41 | Code | WO\_TYPE PM | 7, Table 4 | Not in Rev C | Preventive maintenance \| Active: Y \| Counts against availability: Y | Preventive maintenance | Corrected | CR-045 |   | New label for SCH. |
| 42 | Code | WO\_TYPE SCH | 7, Table 4 | Scheduled maintenance | Scheduled maintenance \| Active: N \| Replaced by: PM \| Open and closed orders converted to PM at go-live | Removed | Corrected | CR-045 |   | Taken out of the guide. Every order, open and closed, was converted to PM, so SCH cannot appear in an extract, even a rerun. |
| 43 | Code | WO\_TYPE INS | 7, Table 4 | Inspection | Inspection \| Active: Y \| Counts against availability: Y | Inspection | Match |   |   |   |
| 44 | Code | WO\_TYPE ACC | 7, Table 4 | Accident / damage | Accident / damage \| Active: Y \| Counts against availability: N | Accident / damage. Does not count against availability. | Corrected | CR-045 |   | Label matches. No longer counts against availability. |
| 45 | Code | WO\_TYPE MOD | 7, Table 4 | Not in Rev C | Customer-requested modification \| Active: Y \| Counts against availability: N | Customer-requested modification. Does not count against availability. | Corrected | CR-045 |   | New code. |
| 46 | Code | PRIORITY 1 | 7, Table 4 | Flight affected - respond now | Flight affected - respond now \| Active: Y | Flight affected - respond now | Match |   |   |   |
| 47 | Code | PRIORITY 2 | 7, Table 4 | Same shift | Same shift \| Active: Y | Same shift | Match |   |   |   |
| 48 | Code | PRIORITY 3 | 7, Table 4 | Next available | Next available \| Active: Y | Next available | Match |   |   |   |
| 49 | Code | PRIORITY 4 | 7, Table 4 | Cosmetic / defer | Cosmetic / defer \| Active: N \| Replaced by: 3 \| Open orders converted to 3 | Cosmetic / defer  \[Retired. Use 3.\] | Corrected | CR-043 |   | Marked retired. Only open orders were converted, so orders closed before 2025-09-02 keep it and it would show if one of those months is rerun. |
| 50 | Code | DELAY\_CODE PL | 7, Table 4 | Not in Rev C | Parts - local or shop stock-out \| Active: Y | Parts - local or shop stock-out | Corrected | CR-046 |   | New code. |
| 51 | Code | DELAY\_CODE PF | 7, Table 4 | Not in Rev C | Parts - factory order or backorder \| Active: Y | Parts - factory order or backorder | Corrected | CR-046 |   | New code. |
| 52 | Code | DELAY\_CODE LB | 7, Table 4 | Not in Rev C | No technician available \| Active: Y | No technician available | Corrected | CR-046 |   | New code. |
| 53 | Code | DELAY\_CODE VN | 7, Table 4 | Not in Rev C | At or waiting for outside vendor \| Active: Y | At or waiting for outside vendor | Corrected | CR-046 |   | New code. |
| 54 | Code | DELAY\_CODE CU | 7, Table 4 | Not in Rev C | Unit not released by customer \| Active: Y | Unit not released by customer | Corrected | CR-046 |   | New code. |
| 55 | Code | DELAY\_CODE WX | 7, Table 4 | Not in Rev C | Weather / ramp closed \| Active: Y | Weather / ramp closed | Corrected | CR-046 |   | New code. |
| 56 | Code | DELAY\_CODE TL | 7, Table 4 | Not in Rev C | Tooling or shop space \| Active: Y | Tooling or shop space | Corrected | CR-046 |   | New code. |
| 57 | Code | DELAY\_CODE 1 | 7, Table 4 | Awaiting parts | Awaiting parts \| Active: N \| Replaced by: PL or PF \| Not converted - stays on orders coded before go-live | Awaiting parts  \[Retired. Use PL or PF.\] | Corrected | CR-046 |   | Marked retired. Stays on orders coded before go-live. |

… (87 more rows in the original file)

**Sheet: B M-2 recheck**

| B. May 2026 M-2 worked out again from the extract |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Definitions are those in Rev D, Section 8.2. Source: MDR1\_ALL\_202605.csv and the Equipment Register of 2026-06-08. All recomputed figures are live formulas. |   |   |   |   |   |   |   |   |   |
| Setting |   | Value |   | Order type | Counts (1 = yes) |   |   |   |   |
| Month start |   | 2026-05-01 |   | UNS | 1 |   |   |   |   |
| Month end, last day |   | 2026-05-31 |   | PM | 1 |   |   |   |   |
| Window hours a day |   | 20 |   | INS | 1 |   |   |   |   |
| Window opens, hour |   | 4 |   | ACC | 0 |   |   |   |   |
| PM days allowed after due |   | 7 |   | MOD | 0 |   |   |   |   |
| Printed on the issued report |   |   |   |   |   |   |   |   |   |
| Class | Units | Sched hrs | Down hrs | Avail % | Unsched | MTTR hrs | PM due | PM on time | PM % |
| TUG | 11 | 6580 | 180.9 | 97.3 | 19 | 4.9 | 6 | 3 | 50 |
| ETG | 5 | 2900 | 71.1 | 97.5 | 6 | 8 | 1 | 1 | 100 |
| BLT | 9 | 5580 | 152.3 | 97.3 | 15 | 6.4 | 3 | 3 | 100 |
| PBT | 5 | 3100 | 260.3 | 91.6 | 11 | 55.1 | 1 | 1 | 100 |
| GPU | 7 | 4340 | 171.4 | 96 | 13 | 10.5 | 3 | 3 | 100 |
| ASU | 3 | 1860 | 20.9 | 98.9 | 2 | 4.6 | 1 | 1 | 100 |
| LSV | 2 | 1240 | 9.5 | 99.2 | 3 | 3.2 | 0 | 0 | n/a |
| CDL | 2 | 1240 | 199.4 | 83.9 | 5 | 33.3 | 0 | 0 | n/a |
| All classes | 44 | 26840 | 1065.7 | 96 | 74 | 15.7 | 15 | 12 | 80 |
| Recomputed |   |   |   |   |   |   |   |   |   |
| Class | Units | Sched hrs | Down hrs | Avail % | Unsched | MTTR hrs | PM due | PM on time | PM % |
| TUG | 11 | 6580 | 180.9 | 97.3 | 19 | 4.9 | 6 | 3 | 50 |
| ETG | 5 | 2900 | 71.1 | 97.5 | 6 | 8 | 1 | 1 | 100 |
| BLT | 9 | 5580 | 152.3 | 97.3 | 15 | 6.4 | 3 | 3 | 100 |
| PBT | 5 | 3100 | 260.3 | 91.6 | 11 | 55.1 | 1 | 1 | 100 |
| GPU | 7 | 4340 | 171.4 | 96 | 13 | 10.5 | 3 | 3 | 100 |
| ASU | 3 | 1860 | 20.9 | 98.9 | 2 | 4.6 | 1 | 1 | 100 |
| LSV | 2 | 1240 | 9.5 | 99.2 | 3 | 3.2 | 0 | 0 | n/a |
| CDL | 2 | 1240 | 199.4 | 83.9 | 5 | 33.3 | 0 | 0 | n/a |
| All classes | 44 | 26840 | 1065.7 | 96 | 74 | 15.7 | 15 | 12 | 80 |
| Difference (recomputed - printed) |   |   |   |   |   |   |   |   |   |
| Class | Units | Sched hrs | Down hrs | Avail % | Unsched | MTTR hrs | PM due | PM on time | PM % |
| TUG | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ETG | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BLT | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| PBT | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GPU | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| ASU | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| LSV | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CDL | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| All classes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Figures checked |   | 81 |   |   |   |   |   |   |   |
| Figures that differ |   | 0 |   |   |   |   |   |   |   |
| Guide example in Section 8.2: belt loaders, May 2026 |   |   |   |   |   |   |   |   |   |
| Order type | Orders with hours in May | Hours in May | Counts |   |   |   |   |   |   |
| UNS | 15 | 143.16 | Yes |   |   |   |   |   |   |
| PM | 3 | 7.82 | Yes |   |   |   |   |   |   |
| INS | 1 | 1.32 | Yes |   |   |   |   |   |   |
| ACC | 1 | 70.4 | No |   |   |   |   |   |   |
| MOD | 1 | 12.83 | No |   |   |   |   |   |   |
| Down hrs |   | 152.3 |   |   |   |   |   |   |   |
| Sched hrs |   | 5580 |   |   |   |   |   |   |   |
| Avail % |   | 97.3 |   |   |   |   |   |   |   |
| Guide example in Section 5: down hours (made-up order) |   |   |   |   |   |   |   |   |   |
| Out of service from | Returned to service | Down hours | In May | In June |   |   |   |   |   |
| 2026-05-31 21:00 | 2026-06-01 07:30 | 6.5 | 3 | 3.5 |   |   |   |   |   |

**Sheet: C Extract checks**

| C. May 2026 extract checked against the field rules and code tables |   |   |   |   |   |
|---|---|---|---|---|---|
| MDR1\_ALL\_202605.csv, 111 orders. Counts are live formulas on the May extract sheet. |   |   |   |   |   |
| No. | Rule | Orders tested | Exceptions | Order numbers |   |
| 1 | WO\_NO is 9 characters and not repeated | 111 | 0 |   |   |
| 2 | UNIT\_NO is in the Equipment Register | 111 | 0 |   |   |
| 3 | EQ\_CLASS and CUST\_CODE match the register for the unit | 111 | 0 |   |   |
| 4 | Unit was in service on the dates of the order | 111 | 0 |   |   |
| 5 | WO\_TYPE is in the code table | 111 | 0 |   |   |
| 6 | PRIORITY is in the code table | 111 | 0 |   |   |
| 7 | STATUS is in the code table | 111 | 0 |   |   |
| 8 | DELAY\_CODE is in the code table | 42 | 0 |   |   |
| 9 | SYS\_CODE is in the code table | 83 | 0 |   |   |
| 10 | CAUSE\_CODE is in the code table | 83 | 0 |   |   |
| 11 | ACTION\_CODE is in the code table | 110 | 0 |   |   |
| 12 | PM\_LEVEL is in the code table | 17 | 0 |   |   |
| 13 | DELAY\_CODE 1 to 5 and 9 only on orders opened before go-live, 2026-04-20 | 3 | 0 | Allowed on W26-00690, W26-00693, W26-00704; all opened before go-live |   |
| 14 | SYS\_CODE 13 only on orders opened before go-live | 1 | 0 | Allowed on W26-00704; all opened before go-live |   |
| 15 | WO\_TYPE SCH not used (all orders were converted to PM) | 111 | 0 |   |   |
| 16 | PRIORITY 4 not used | 111 | 0 |   |   |
| 17 | OOS\_FLAG is Y or N | 111 | 0 |   |   |
| 18 | UNIT\_NO, WO\_TYPE, PRIORITY, STATUS, OPEN\_DT and COMPLAINT are filled | 111 | 0 |   |   |
| 19 | DOWN\_START is filled when OOS\_FLAG is Y | 108 | 0 |   |   |
| 20 | UP\_TIME is filled at CM and CL when OOS\_FLAG is Y, and is later than DOWN\_START | 108 | 0 |   |   |
| 21 | OOS\_FLAG N has no down times and 0.00 hours | 3 | 0 |   |   |
| 22 | CLOSE\_DT is filled at CL and is not before UP\_TIME | 110 | 0 |   |   |
| 23 | DOWN\_HRS equals operating window hours from DOWN\_START to UP\_TIME | 111 | 0 |   |   |
| 24 | DOWN\_HRS\_RPT equals the part in May | 111 | 0 |   |   |
| 25 | PARTS\_WAIT\_HRS is not more than DOWN\_HRS | 111 | 0 |   |   |
| 26 | DELAY\_CODE is filled on UNS and ACC orders with DOWN\_HRS over 8 | 42 | 0 |   |   |
| 27 | SYS\_CODE and CAUSE\_CODE are filled on UNS and ACC orders at CM and CL | 83 | 0 |   |   |
| 28 | METER\_HRS, ACTION\_CODE, LABOR\_HRS, WARR\_FLAG and CORR\_ACTION are filled at CM and CL | 110 | 0 |   |   |
| 29 | LABOR\_HRS is in steps of 0.1 | 110 | 0 |   |   |
| 30 | TECH\_ID is filled on orders past OP | 110 | 0 |   |   |
| 31 | QA\_BY is filled when SYS\_CODE is 03, 04 or 07 | 20 | 3 | W26-00767, W26-00788, W26-00872 |   |
| 32 | QA\_BY is not the same as TECH\_ID | 17 | 0 |   |   |
| 33 | PM\_LEVEL and PM\_DUE\_DT are filled on PM orders | 17 | 0 |   |   |
| 34 | PM orders were raised 14 days before due | 17 | 0 |   |   |
| 35 | Every order meets the MDR-1 selection for May | 111 | 0 |   |   |
| 36 | No two orders count down time on the same unit at the same time | 108 | 0 |   |   |
|   | Total exceptions |   | 3 |   |   |
| Exceptions by order number |   |   |   |   |   |
| No. | What is wrong | Order | Unit | Details | Open item |
| 1 | QA\_BY is empty on a brake job. Order is Closed. | W26-00767 | PBT-01 | Harborline. SYS\_CODE 03, front pads and rotors replaced. Technician T1027. Returned 2026-05-03 18:58. | OI-1, OI-2 |
| 2 | QA\_BY is empty on a steering job. Order is Closed. | W26-00788 | TUG-01 | Sandpiper. SYS\_CODE 04, both tie rod ends replaced. Technician T1033. Returned 2026-05-07 09:31. A later steering job on this unit, W26-00813, was released by T1014 on May 15. | OI-1, OI-2 |
| 3 | QA\_BY is empty on a steering job. Order is Closed. | W26-00872 | CDL-02 | Sandpiper. SYS\_CODE 04, steer priority valve cleaned and spool seals replaced. Technician T1027. Returned 2026-05-31 12:27. | OI-1, OI-2 |
| Noted, not exceptions |   |   |   |   |   |
| No. | What we saw | Order | Unit | Details | Open item |
| 1 | Retired DELAY\_CODE 3 | W26-00690 | PBT-03 | Opened 2026-04-09, before go-live. Allowed. |   |
| 2 | Retired DELAY\_CODE 1 | W26-00693 | CDL-02 | Opened 2026-04-13, before go-live. Allowed. |   |
| 3 | Retired DELAY\_CODE 1 and SYS\_CODE 13 | W26-00704 | GPU-05 | Opened 2026-04-16, before go-live. Allowed. |   |
| 4 | PM not done, 7 days have passed | W26-00824 | TUG-01 | Sandpiper. 180-day PM due 2026-05-31, still OP at the June 8 run. Correctly counted as not on time on the M-2. | OI-5 |
| 5 | Meter reading lower than another order closed the same week | W26-00805 | LSV-02 | 10,105.6 here; 10,112.1 on W26-00812, returned 2026-05-14 08:31. Opened two days earlier as a running repair and closed later. The extract has no completion time for a running repair, so the order of the readings cannot be judged. |   |
| Not checked, because the data is not in the files |   |   |   |   |   |
| 1 | TECH\_ID and QA\_BY against the Users list and the Inspector role. The export has no Users sheet. See OI-4. |   |   |   |   |
| 2 | PARTS\_WAIT\_HRS against the status history. The extract shows only the last status. |   |   |   |   |
| 3 | METER\_HRS against readings taken before May. Within May, readings on out of service orders never go down. |   |   |   |   |
| 4 | Orders that should be in the extract but are missing. Only orders in the file can be tested. |   |   |   |   |

**Sheet: D Open items**

| D. Open items |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Item | What we found | What is needed | Who should act | When | Guide section | CR |
| OI-1 | An order for brakes, steering or tow coupling can be completed and closed with no inspector name. CR-049 says it must not complete without the name. The live check on QA\_BY is a warning, and IP to CM is open to every job, so QI can be skipped. | Change the QA\_BY check to a stop at CM for SYS\_CODE 03, 04 and 07. Then tell the preparer, because Sections 3, 4 and 6 describe the warning. | Gabriel Padilla | Before June 24 audit | 3, 4, 6 | CR-049 |
| OI-2 | 3 of the 20 May orders on those systems have no inspector: W26-00767 (PBT-01, brakes), W26-00788 (TUG-01, steering), W26-00872 (CDL-02, steering). TUG-01 and CDL-02 are Sandpiper units. | Confirm who inspected each job. If no one did, inspect the unit now. Give Gabriel the names and reason: May is locked, so only Admin can enter them, and the May reports must be rerun. The M-2 figures will not change. | Alejandra Moore | Now. Before June 24 audit | 3, 6 | CR-049 |
| OI-3 | The footnote on the M-2 says scheduled hours are unit-days x 24. The system calculates x 20 and all printed May figures are right on x 20. | Correct the footnote to x 20 and reissue the May M-2. | Gabriel Padilla | Before June 24 audit | 8.2 | CR-044 |
| OI-4 | May jobs were released by two inspector numbers, T1009 (7 orders) and T1014 (10). Only one inspector, Alejandra, is named to us. The export has no Users list, so neither number could be checked. | Send the Users list with roles. Confirm T1009 and T1014 both belong to people who hold the Inspector role. | Gabriel Padilla | Before June 24 audit | 6 | CR-049 |
| OI-5 | The 180-day PM on TUG-01 (Sandpiper, W26-00824) was due May 31 and was still Open at the June 8 run. | Do the PM, or record why it is late. | Tamika Shaw | Now | 8.2 |   |
| OI-6 | Sandpiper cannot rework every M-2 line from its own file. The M-2 covers all customers and the Sandpiper file has only Sandpiper units. Only the ASU, LSV and CDL lines are all Sandpiper units. The ALL file is for the shop only, and availability by unit (CR-054) is deferred. | Decide what to show Kavita Davis so she can check the May numbers, for example Sheet B of this record. | Pamela Valdez | Before June 24 audit | 8.2 | CR-054 |
| OI-7 | Live changes with no request on the change log: LABOR\_HRS size and 0.1 step, CORR\_ACTION length 500, TECH\_ID length 5, reason text after lock, and the M-2 Unsched count moving from orders opened to orders returned in the month. | Say who asked for each one and add CRs. If any was not intended, change it back and tell the preparer. | Gabriel Padilla | After release | 6, 8.2, 9 | None |
| OI-8 | An order cannot go to CM without Returned to service, but the Inspector role can edit only QA\_BY and STATUS. The guide has a technician or shop lead enter the time after the inspector's check and before the inspector sets CM. That order is our reading of the settings. | Confirm with Alejandra that the shop works this way. If not, give the right steps for Section 4, step 10. | Tamika Shaw | Before approval | 4 | CR-049 |
| OI-9 | Two points the export does not settle. (a) The M-2 definitions do not say cancelled orders are left out, as the guide does. May ties without any. (b) The status table lets only a Technician move IP to CM, but the guide says a shop lead does everything a technician does. | Confirm both from the live system. | Gabriel Padilla | Before approval | 2, 3, 8.2 |   |
| OI-10 | CR-044 says the 20-hour day was agreed with Sandpiper and Harborline. It does not mention Ashley Field, whose units are on the same basis. | Confirm Ashley Field has agreed, or tell them. | Pamela Valdez | After release | 5, 8.2 | CR-044 |
| OI-11 | The help text on UNIT\_NO says "Scan or pick from list". Tablet scanning (CR-050) is deferred to 4.3. The guide says pick only. | Confirm whether any scanning works today. If not, fix the help text. | Gabriel Padilla | After release | 4 | CR-050 |

**Sheet: CR check**

| Change requests since Rev C, compared with the live configuration |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| CR | Raised by | Request | Log status | Live date | Guide section | Live configuration matches the request? |
| CR-041 | T. Shaw | Add cause code for salt corrosion. We are booking it all to 10 and it hides the problem. | Live | 2025-05-12 | 7 | Yes |
| CR-042 | J. Hoffman | Bin labels with barcode | Live | 2025-07-08 | Not in guide: parts module | Not in the export |
| CR-043 | G. Padilla | Drop priority 4. Nobody uses it, everything goes to 3. | Live | 2025-09-02 | 6, 7 | Yes |
| CR-044 | P. Valdez | Count down hours inside the operating window only, 04:00 to 24:00, instead of round the clock. Agreed with Sandpiper and Harborline. | Live | 2026-04-20 | 5, 6, 8.2 | Yes. The M-2 footnote was missed. OI-3 |
| CR-045 | P. Valdez | Accident damage should not count against availability. Same for work the customer asks for. Need an order type for that. Also rename SCH to PM. | Live | 2026-04-20 | 2, 6, 7, 8.2 | Yes |
| CR-046 | J. Hoffman | Delay codes: split parts into local and factory, add tooling, use letters, get rid of Other. | Live | 2026-04-20 | 7 | Yes |
| CR-047 | T. Shaw | New class for the electric tractors, with battery and motor system codes. Fold Lights into Electrical. | Live | 2026-04-20 | 7 | Yes |
| CR-048 | T. Shaw | Yes/no for out of service so running repairs stop showing as downtime. Take Gate off the form. | Live | 2026-04-20 | 4, 5, 6, 8.2 | Yes |
| CR-049 | A. Moore | Brakes, steering and tow coupling jobs need a second person to release. Add inspector name and a status for it. Must not complete without the name. | Live | 2026-04-20 | 2, 3, 4, 6 | No. Name is a warning, not a stop. OI-1 |
| CR-050 | G. Padilla | Scan unit barcode with tablet camera | Deferred |   | Left out: deferred | Not live. Help text mentions scanning. OI-11 |
| CR-051 | J. Hoffman | Flag for warranty claims | Live | 2026-04-20 | 4, 6 | Yes |
| CR-052 | P. Valdez | Use only the month's share of down hours on M-2. Take parts wait out of MTTR. Separate status for units at a vendor. | Live | 2026-04-20 | 3, 4, 5, 6, 8.2 | Yes |
| CR-053 | P. Valdez | PM on time = within 7 days after due. Run reports on the 8th so the last week has its 7 days. Move lock to the 7th. | Live | 2026-04-20 | 8.1, 8.2 | Yes |
| CR-054 | K. Davis (Sandpiper) | Add a page listing availability by unit number | Deferred |   | Left out: deferred | Not live, as expected |
| CR-055 | G. Padilla | Customer download from portal in place of email. New file name. ISO dates. Pick orders by downtime, closing or PM due date and not by open date. | Live | 2026-04-20 | 1, 2, 8.1, 8.3, 9 | Yes |
| CR-056 | T. Shaw | Ask for delay reason after 8 hours down, not 24, repairs and damage only. Meter reading must be filled to complete. | Live | 2026-04-20 | 4, 6 | Yes |
| CR-057 | J. Bailey | Passwords expire at 90 days | Live | 2026-04-01 | Not in guide: passwords | Not in the export |
| CR-058 | T. Shaw | Let technicians close their own orders on nights | Withdrawn |   | Left out: withdrawn | Not live, as expected |
| CR-059 | T. Shaw | System code 17 for telematics units | Approved |   | Left out: approved, not live | Not live, as expected |

**Sheet: May extract**

| WO\_NO | UNIT\_NO | EQ\_CLASS | CUST\_CODE | WO\_TYPE | PRIORITY | STATUS | OPEN\_DT | OOS\_FLAG | DOWN\_START | UP\_TIME | CLOSE\_DT | DOWN\_HRS | DOWN\_HRS\_RPT | PARTS\_WAIT\_HRS | DELAY\_CODE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W26-00690 | PBT-03 | PBT | HBLN | UNS | 2 | CL | 2026-04-09 17:13 | Y | 2026-04-09 17:05 | 2026-05-05 11:30 | 2026-05-06 07:58 | 514.42 | 87.5 | 0 | 3 |
| W26-00693 | CDL-02 | CDL | SNDP | UNS | 1 | CL | 2026-04-13 09:53 | Y | 2026-04-13 09:20 | 2026-05-07 15:40 | 2026-05-08 06:44 | 486.33 | 131.67 | 381.5 | 1 |
| W26-00703 | TUG-04 | TUG | SNDP | PM | 3 | CL | 2026-04-16 00:05 | Y | 2026-05-02 09:40 | 2026-05-02 18:55 | 2026-05-04 07:05 | 9.25 | 9.25 | 0 |   |
| W26-00704 | GPU-05 | GPU | SNDP | UNS | 3 | CL | 2026-04-16 07:13 | Y | 2026-04-16 06:45 | 2026-05-01 13:10 | 2026-05-02 07:18 | 306.42 | 9.17 | 268.4 | 1 |
| W26-00708 | BLT-03 | BLT | HBLN | PM | 3 | CL | 2026-04-18 00:05 | Y | 2026-04-26 09:17 | 2026-04-26 20:56 | 2026-04-27 07:42 | 11.65 | 0 | 0 |   |
| W26-00716 | BLT-05 | BLT | ASHL | PM | 3 | CL | 2026-04-20 00:05 | Y | 2026-05-08 11:05 | 2026-05-08 13:43 | 2026-05-10 15:42 | 2.63 | 2.63 | 0 |   |
| W26-00726 | GPU-04 | GPU | SNDP | PM | 3 | CL | 2026-04-22 00:05 | Y | 2026-05-06 12:00 | 2026-05-06 23:45 | 2026-05-07 06:51 | 11.75 | 11.75 | 0 |   |
| W26-00737 | TUG-09 | TUG | ASHL | PM | 3 | CL | 2026-04-24 00:05 | Y | 2026-05-18 14:55 | 2026-05-19 04:47 | 2026-05-21 06:11 | 9.87 | 9.87 | 0 |   |
| W26-00744 | GPU-07 | GPU | ASHL | PM | 3 | CL | 2026-04-26 00:05 | Y | 2026-05-10 07:35 | 2026-05-10 13:58 | 2026-05-12 06:37 | 6.38 | 6.38 | 0 |   |
| W26-00750 | GPU-05 | GPU | SNDP | PM | 3 | CL | 2026-04-28 00:05 | Y | 2026-05-12 11:00 | 2026-05-12 16:49 | 2026-05-13 06:35 | 5.82 | 5.82 | 0 |   |
| W26-00756 | CDL-01 | CDL | SNDP | UNS | 2 | CL | 2026-04-29 22:49 | Y | 2026-04-29 22:08 | 2026-05-01 13:43 | 2026-05-03 06:17 | 31.58 | 9.72 | 20.69 | PF |
| W26-00757 | BLT-09 | BLT | HBLN | UNS | 3 | CL | 2026-04-30 13:37 | Y | 2026-04-30 13:11 | 2026-04-30 21:06 | 2026-05-02 15:14 | 7.92 | 0 | 0 |   |
| W26-00758 | PBT-01 | PBT | HBLN | UNS | 3 | CL | 2026-04-30 14:30 | Y | 2026-04-30 14:02 | 2026-05-01 17:30 | 2026-05-03 16:48 | 23.47 | 13.5 | 0 | TL |
| W26-00759 | TUG-08 | TUG | HBLN | PM | 3 | CL | 2026-05-01 00:05 | Y | 2026-05-09 05:17 | 2026-05-09 09:47 | 2026-05-11 14:48 | 4.5 | 4.5 | 0 |   |
| W26-00760 | TUG-04 | TUG | SNDP | UNS | 1 | CL | 2026-05-01 08:01 | Y | 2026-05-01 07:26 | 2026-05-01 12:18 | 2026-05-03 06:57 | 4.87 | 4.87 | 1.98 |   |
| W26-00762 | GPU-02 | GPU | SNDP | UNS | 2 | CL | 2026-05-01 10:22 | Y | 2026-05-01 10:19 | 2026-05-01 18:02 | 2026-05-04 07:51 | 7.72 | 7.72 | 0 |   |
| W26-00763 | TUG-10 | TUG | HBLN | UNS | 2 | CL | 2026-05-02 21:32 | Y | 2026-05-02 21:13 | 2026-05-03 10:49 | 2026-05-05 15:02 | 9.6 | 9.6 | 7.36 | PL |
| W26-00764 | GPU-03 | GPU | HBLN | UNS | 3 | CL | 2026-05-02 21:37 | Y | 2026-05-02 21:25 | 2026-05-03 10:50 | 2026-05-04 06:27 | 9.42 | 9.42 | 0 | LB |
| W26-00766 | ETG-03 | ETG | HBLN | PM | 3 | CL | 2026-05-03 00:05 | Y | 2026-05-19 09:16 | 2026-05-19 16:16 | 2026-05-20 06:17 | 7 | 7 | 0 |   |
| W26-00767 | PBT-01 | PBT | HBLN | UNS | 1 | CL | 2026-05-03 01:15 | Y | 2026-05-03 00:33 | 2026-05-03 18:58 | 2026-05-05 14:14 | 14.97 | 14.97 | 9.4 | PL |
| W26-00768 | GPU-04 | GPU | SNDP | UNS | 2 | CL | 2026-05-03 18:24 | Y | 2026-05-03 18:03 | 2026-05-04 19:20 | 2026-05-06 07:54 | 21.28 | 21.28 | 10.2 | PF |
| W26-00770 | TUG-02 | TUG | ASHL | MOD | 3 | CL | 2026-05-04 08:46 | Y | 2026-05-04 08:01 | 2026-05-04 12:27 | 2026-05-05 15:50 | 4.43 | 4.43 | 0 |   |
| W26-00771 | PBT-04 | PBT | ASHL | UNS | 3 | CL | 2026-05-04 10:38 | Y | 2026-05-04 10:30 | 2026-05-05 07:16 | 2026-05-05 15:12 | 16.77 | 16.77 | 9.36 | PL |
| W26-00772 | TUG-08 | TUG | HBLN | UNS | 1 | CL | 2026-05-04 13:39 | Y | 2026-05-04 12:55 | 2026-05-04 23:41 | 2026-05-05 07:08 | 10.77 | 10.77 | 5.37 | PF |
| W26-00773 | BLT-08 | BLT | HBLN | UNS | 2 | CL | 2026-05-04 16:58 | Y | 2026-05-04 16:20 | 2026-05-05 05:41 | 2026-05-05 06:39 | 9.35 | 9.35 | 0 | CU |
| W26-00774 | TUG-07 | TUG | SNDP | PM | 3 | CL | 2026-05-05 00:05 | Y | 2026-05-29 10:21 | 2026-05-29 13:51 | 2026-05-31 06:47 | 3.5 | 3.5 | 0 |   |
| W26-00775 | BLT-03 | BLT | HBLN | UNS | 2 | CL | 2026-05-05 08:24 | Y | 2026-05-05 07:39 | 2026-05-05 11:26 | 2026-05-07 07:35 | 3.78 | 3.78 | 0 |   |
| W26-00776 | BLT-05 | BLT | ASHL | MOD | 3 | CL | 2026-05-05 09:57 | Y | 2026-05-05 09:32 | 2026-05-05 22:22 | 2026-05-06 14:46 | 12.83 | 12.83 | 0 |   |
| W26-00777 | GPU-06 | GPU | ASHL | UNS | 3 | CL | 2026-05-05 13:56 | Y | 2026-05-05 13:06 | 2026-05-05 17:18 | 2026-05-07 17:25 | 4.2 | 4.2 | 0 |   |
| W26-00778 | BLT-01 | BLT | ASHL | UNS | 3 | CL | 2026-05-05 17:32 | Y | 2026-05-05 17:10 | 2026-05-06 06:52 | 2026-05-08 16:26 | 9.7 | 9.7 | 5.93 | PL |
| W26-00779 | TUG-09 | TUG | ASHL | UNS | 1 | CL | 2026-05-05 22:04 | Y | 2026-05-05 21:59 | 2026-05-06 05:33 | 2026-05-06 06:36 | 3.57 | 3.57 | 0 |   |
| W26-00780 | ETG-03 | ETG | HBLN | UNS | 2 | CL | 2026-05-06 11:58 | Y | 2026-05-06 11:32 | 2026-05-07 06:07 | 2026-05-08 06:30 | 14.58 | 14.58 | 10.87 | PL |
| W26-00781 | BLT-02 | BLT | SNDP | UNS | 2 | CL | 2026-05-06 12:27 | Y | 2026-05-06 11:43 | 2026-05-07 05:23 | 2026-05-09 17:07 | 13.67 | 13.67 | 4.91 | PF |
| W26-00783 | BLT-03 | BLT | HBLN | ACC | 2 | CL | 2026-05-06 16:52 | Y | 2026-05-06 16:18 | 2026-05-10 06:42 | 2026-05-11 15:13 | 70.4 | 70.4 | 26.48 | PL |
| W26-00784 | PBT-05 | PBT | SNDP | UNS | 2 | CL | 2026-05-06 20:00 | Y | 2026-05-06 19:26 | 2026-05-07 10:30 | 2026-05-08 06:44 | 11.07 | 11.07 | 0 | CU |
| W26-00786 | TUG-05 | TUG | SNDP | PM | 3 | CL | 2026-05-07 00:05 | Y | 2026-05-15 13:50 | 2026-05-15 21:09 | 2026-05-17 07:49 | 7.32 | 7.32 | 0 |   |
| W26-00788 | TUG-01 | TUG | SNDP | UNS | 1 | CL | 2026-05-07 01:28 | Y | 2026-05-07 00:44 | 2026-05-07 09:31 | 2026-05-09 07:33 | 5.52 | 5.52 | 0 |   |
| W26-00789 | PBT-03 | PBT | HBLN | UNS | 2 | CL | 2026-05-08 08:02 | Y | 2026-05-08 07:49 | 2026-05-08 20:36 | 2026-05-10 06:38 | 12.78 | 12.78 | 9.43 | PL |
| W26-00790 | TUG-06 | TUG | HBLN | INS | 3 | CL | 2026-05-08 10:38 | Y | 2026-05-08 10:04 | 2026-05-08 11:45 | 2026-05-09 07:30 | 1.68 | 1.68 | 0 |   |
| W26-00791 | TUG-07 | TUG | SNDP | INS | 3 | CL | 2026-05-08 14:16 | Y | 2026-05-08 13:34 | 2026-05-08 15:31 | 2026-05-10 06:33 | 1.95 | 1.95 | 0 |   |
| W26-00792 | BLT-04 | BLT | HBLN | UNS | 1 | CL | 2026-05-08 17:52 | Y | 2026-05-08 17:05 | 2026-05-08 23:14 | 2026-05-09 15:12 | 6.15 | 6.15 | 0 |   |
| W26-00793 | CDL-02 | CDL | SNDP | UNS | 2 | CL | 2026-05-08 19:47 | Y | 2026-05-08 18:59 | 2026-05-10 12:43 | 2026-05-12 16:36 | 33.73 | 33.73 | 0 | CU |
| W26-00794 | LSV-01 | LSV | SNDP | UNS | 2 | CL | 2026-05-08 19:53 | Y | 2026-05-08 19:42 | 2026-05-08 23:19 | 2026-05-10 15:05 | 3.62 | 3.62 | 0 |   |
| W26-00796 | ASU-03 | ASU | SNDP | PM | 3 | CL | 2026-05-09 00:05 | Y | 2026-05-17 07:56 | 2026-05-17 12:10 | 2026-05-20 17:00 | 4.23 | 4.23 | 0 |   |
| W26-00797 | GPU-01 | GPU | ASHL | UNS | 1 | CL | 2026-05-09 12:30 | Y | 2026-05-09 12:01 | 2026-05-09 18:48 | 2026-05-10 15:23 | 6.78 | 6.78 | 0 |   |
| W26-00798 | BLT-06 | BLT | SNDP | UNS | 2 | CL | 2026-05-10 12:22 | Y | 2026-05-10 12:01 | 2026-05-12 10:25 | 2026-05-13 07:08 | 38.4 | 38.4 | 15.09 | PF |
| W26-00799 | TUG-04 | TUG | SNDP | UNS | 3 | CL | 2026-05-10 16:59 | N |   |   | 2026-05-12 17:19 | 0 | 0 | 0 |   |
| W26-00800 | TUG-02 | TUG | ASHL | PM | 3 | CL | 2026-05-11 00:05 | Y | 2026-05-19 08:34 | 2026-05-19 13:14 | 2026-05-21 07:41 | 4.67 | 4.67 | 0 |   |
| W26-00802 | BLT-02 | BLT | SNDP | UNS | 3 | CL | 2026-05-11 14:58 | Y | 2026-05-11 14:44 | 2026-05-11 20:24 | 2026-05-13 15:48 | 5.67 | 5.67 | 4.1 |   |
| W26-00803 | TUG-07 | TUG | SNDP | UNS | 2 | CL | 2026-05-11 17:46 | Y | 2026-05-11 17:07 | 2026-05-11 19:31 | 2026-05-12 06:46 | 2.4 | 2.4 | 0 |   |
| W26-00804 | BLT-05 | BLT | ASHL | UNS | 3 | CL | 2026-05-12 05:03 | Y | 2026-05-12 04:30 | 2026-05-12 10:05 | 2026-05-13 06:33 | 5.58 | 5.58 | 0 |   |
| W26-00805 | LSV-02 | LSV | SNDP | UNS | 3 | CL | 2026-05-12 13:26 | N |   |   | 2026-05-14 15:56 | 0 | 0 | 0 |   |
| W26-00806 | GPU-02 | GPU | SNDP | ACC | 2 | CL | 2026-05-12 17:46 | Y | 2026-05-12 17:10 | 2026-05-15 11:46 | 2026-05-16 07:43 | 54.6 | 54.6 | 28.25 | PL |
| W26-00807 | TUG-05 | TUG | SNDP | UNS | 2 | CL | 2026-05-12 18:17 | Y | 2026-05-12 17:39 | 2026-05-13 07:19 | 2026-05-14 06:51 | 9.67 | 9.67 | 6.51 | PF |
| W26-00808 | PBT-05 | PBT | SNDP | PM | 3 | CL | 2026-05-13 00:05 | Y | 2026-05-21 14:59 | 2026-05-22 04:11 | 2026-05-22 06:23 | 9.2 | 9.2 | 0 |   |
| W26-00809 | GPU-06 | GPU | ASHL | MOD | 3 | CL | 2026-05-13 09:11 | Y | 2026-05-13 08:57 | 2026-05-13 18:21 | 2026-05-16 14:10 | 9.4 | 9.4 | 0 |   |
| W26-00810 | PBT-01 | PBT | HBLN | UNS | 2 | CL | 2026-05-13 09:16 | Y | 2026-05-13 08:54 | 2026-05-14 04:41 | 2026-05-14 07:56 | 15.78 | 15.78 | 7.19 | PF |
| W26-00811 | TUG-11 | TUG | HBLN | UNS | 1 | CL | 2026-05-13 20:30 | Y | 2026-05-13 20:27 | 2026-05-14 05:30 | 2026-05-15 14:46 | 5.05 | 5.05 | 0 |   |
| W26-00812 | LSV-02 | LSV | SNDP | UNS | 2 | CL | 2026-05-14 06:28 | Y | 2026-05-14 06:20 | 2026-05-14 08:31 | 2026-05-15 14:02 | 2.18 | 2.18 | 0 |   |

… (52 more rows and more columns in the original file)

**Sheet: Register**

| UNIT\_NO | EQ\_CLASS | CUST\_CODE | MAKE | MODEL | FUEL | YEAR | SERIAL | IN\_SVC\_DT | OUT\_SVC\_DT | Days in service in May |
|---|---|---|---|---|---|---|---|---|---|---|
| TUG-01 | TUG | SNDP | Harlan | HTA50 | Gas | 2010 | 40812-H10 | 2023-02-10 |   | 31 |
| TUG-02 | TUG | ASHL | Harlan | HTA50 | Gas | 2013 | 66420-F13 | 2019-12-27 |   | 31 |
| TUG-03 | TUG | HBLN | TUG | MA50 | Diesel | 2017 | 20165-A17 | 2020-09-18 |   | 31 |
| TUG-04 | TUG | SNDP | Harlan | HTA50 | Gas | 2015 | 17429-H15 | 2022-10-19 |   | 31 |
| TUG-05 | TUG | SNDP | Harlan | HTA50 | Gas | 2016 | 31309-M16 | 2019-10-02 |   | 31 |
| TUG-06 | TUG | HBLN | TUG | MA50 | Diesel | 2004 | 74137-C04 | 2019-02-11 | 2026-05-19 | 19 |
| TUG-07 | TUG | SNDP | TUG | MA50 | Gas | 2012 | 25753-M12 | 2022-08-02 |   | 31 |
| TUG-08 | TUG | HBLN | Harlan | HTA50 | Gas | 2016 | 75082-F16 | 2021-12-02 |   | 31 |
| TUG-09 | TUG | ASHL | TUG | MA50 | Diesel | 2010 | 22836-D10 | 2020-08-20 |   | 31 |
| TUG-10 | TUG | HBLN | TUG | MA50 | Gas | 2010 | 15585-F10 | 2022-07-20 |   | 31 |
| TUG-11 | TUG | HBLN | TUG | MA50 | Gas | 2015 | 27479-F15 | 2021-09-10 |   | 31 |
| ETG-01 | ETG | ASHL | Charlatte | T135 | Electric | 2024 | 91745-D24 | 2025-11-13 |   | 31 |
| ETG-02 | ETG | SNDP | Charlatte | T135 | Electric | 2025 | 71824-M25 | 2025-11-12 |   | 31 |
| ETG-03 | ETG | HBLN | Charlatte | T135 | Electric | 2023 | 43943-C23 | 2025-11-22 |   | 31 |
| ETG-04 | ETG | SNDP | Charlatte | T135 | Electric | 2023 | 26506-D23 | 2025-11-11 |   | 31 |
| ETG-05 | ETG | HBLN | Charlatte | T135 | Electric | 2026 | 17844-D26 | 2026-05-11 |   | 21 |
| BLT-01 | BLT | ASHL | TUG | 660 | Diesel | 2014 | 94152-K14 | 2019-11-24 |   | 31 |
| BLT-02 | BLT | SNDP | TUG | 660 | Diesel | 2017 | 63880-B17 | 2019-01-26 |   | 31 |
| BLT-03 | BLT | HBLN | TUG | 660 | Gas | 2020 | 16749-K20 | 2023-09-08 |   | 31 |
| BLT-04 | BLT | HBLN | TUG | 660 | Gas | 2010 | 72620-K10 | 2020-08-07 |   | 31 |
| BLT-05 | BLT | ASHL | TUG | 660 | Diesel | 2014 | 44190-B14 | 2022-08-25 |   | 31 |
| BLT-06 | BLT | SNDP | Wollard | TC-886 | Diesel | 2019 | 38979-A19 | 2021-01-28 |   | 31 |
| BLT-07 | BLT | HBLN | TUG | 660 | Diesel | 2016 | 50424-K16 | 2021-09-23 |   | 31 |
| BLT-08 | BLT | HBLN | TUG | 660 | Gas | 2010 | 69426-B10 | 2020-06-10 |   | 31 |
| BLT-09 | BLT | HBLN | Wollard | TC-886 | Diesel | 2019 | 67102-D19 | 2023-04-03 |   | 31 |
| PBT-01 | PBT | HBLN | TUG | GT-35 | Diesel | 2019 | 85913-D19 | 2022-05-09 |   | 31 |
| PBT-02 | PBT | ASHL | Harlan | HTLPAG50 | Diesel | 2017 | 62401-K17 | 2023-10-10 |   | 31 |
| PBT-03 | PBT | HBLN | TUG | GT-35 | Diesel | 2015 | 42270-A15 | 2021-03-25 |   | 31 |
| PBT-04 | PBT | ASHL | TUG | GT-35 | Diesel | 2016 | 46770-F16 | 2021-12-07 |   | 31 |
| PBT-05 | PBT | SNDP | Harlan | HTLPAG50 | Diesel | 2021 | 40366-D21 | 2021-07-13 |   | 31 |
| GPU-01 | GPU | ASHL | TLD | GPU-409 | Diesel | 2016 | 60376-F16 | 2022-02-20 |   | 31 |
| GPU-02 | GPU | SNDP | Hobart | 90CX24 | Diesel | 2009 | 84995-F09 | 2021-03-17 |   | 31 |
| GPU-03 | GPU | HBLN | TLD | GPU-409 | Diesel | 2016 | 34980-A16 | 2020-05-10 |   | 31 |
| GPU-04 | GPU | SNDP | TLD | GPU-409 | Diesel | 2020 | 27074-A20 | 2020-04-22 |   | 31 |
| GPU-05 | GPU | SNDP | TLD | GPU-409 | Diesel | 2009 | 39861-B09 | 2022-10-26 |   | 31 |
| GPU-06 | GPU | ASHL | TLD | GPU-409 | Diesel | 2015 | 50972-C15 | 2020-05-19 |   | 31 |
| GPU-07 | GPU | ASHL | Hobart | 90CX24 | Diesel | 2018 | 18823-B18 | 2023-03-16 |   | 31 |
| ASU-01 | ASU | SNDP | TLD | ASU-600 | Diesel | 2016 | 73862-M16 | 2019-02-13 |   | 31 |
| ASU-02 | ASU | SNDP | TLD | ASU-600 | Diesel | 2010 | 10993-F10 | 2020-09-17 |   | 31 |
| ASU-03 | ASU | SNDP | TLD | ASU-600 | Diesel | 2019 | 65201-M19 | 2022-07-16 |   | 31 |
| LSV-01 | LSV | SNDP | Wollard | TLS-770 | Gas | 2017 | 33011-F17 | 2019-02-06 |   | 31 |
| LSV-02 | LSV | SNDP | Wollard | TLS-770 | Gas | 2015 | 45015-F15 | 2019-02-22 |   | 31 |
| CDL-01 | CDL | SNDP | JBT | Commander 15i | Diesel | 2015 | 75556-B15 | 2023-06-26 |   | 31 |
| CDL-02 | CDL | SNDP | JBT | Commander 15i | Diesel | 2015 | 44078-B15 | 2020-11-07 |   | 31 |

**Sheet: Codes**

| Table | Code | Label | Active | Replaced by |
|---|---|---|---|---|
| STATUS | OP | Open | Y |   |
| STATUS | IP | In progress | Y |   |
| STATUS | WP | Waiting parts | Y |   |
| STATUS | WV | Waiting vendor | Y |   |
| STATUS | QI | Awaiting inspection | Y |   |
| STATUS | CM | Complete | Y |   |
| STATUS | CL | Closed | Y |   |
| STATUS | CX | Cancelled | Y |   |
| WO\_TYPE | UNS | Unscheduled repair | Y |   |
| WO\_TYPE | PM | Preventive maintenance | Y |   |
| WO\_TYPE | SCH | Scheduled maintenance | N | PM |
| WO\_TYPE | INS | Inspection | Y |   |
| WO\_TYPE | ACC | Accident / damage | Y |   |
| WO\_TYPE | MOD | Customer-requested modification | Y |   |
| PRIORITY | 1 | Flight affected - respond now | Y |   |
| PRIORITY | 2 | Same shift | Y |   |
| PRIORITY | 3 | Next available | Y |   |
| PRIORITY | 4 | Cosmetic / defer | N | 3 |
| DELAY\_CODE | PL | Parts - local or shop stock-out | Y |   |
| DELAY\_CODE | PF | Parts - factory order or backorder | Y |   |
| DELAY\_CODE | LB | No technician available | Y |   |
| DELAY\_CODE | VN | At or waiting for outside vendor | Y |   |
| DELAY\_CODE | CU | Unit not released by customer | Y |   |
| DELAY\_CODE | WX | Weather / ramp closed | Y |   |
| DELAY\_CODE | TL | Tooling or shop space | Y |   |
| DELAY\_CODE | 1 | Awaiting parts | N | PL or PF |
| DELAY\_CODE | 2 | Awaiting labor | N | LB |
| DELAY\_CODE | 3 | Awaiting vendor | N | VN |
| DELAY\_CODE | 4 | Unit not released by customer | N | CU |
| DELAY\_CODE | 5 | Weather | N | WX |
| DELAY\_CODE | 9 | Other | N |   |
| SYS\_CODE | 01 | Engine | Y |   |
| SYS\_CODE | 02 | Fuel system | Y |   |
| SYS\_CODE | 03 | Brakes | Y |   |
| SYS\_CODE | 04 | Steering | Y |   |
| SYS\_CODE | 05 | Hydraulics | Y |   |
| SYS\_CODE | 06 | Electrical, 12/24 V, incl. lights | Y |   |
| SYS\_CODE | 07 | Tow coupling / hitch | Y |   |
| SYS\_CODE | 08 | Conveyor belt and drive | Y |   |
| SYS\_CODE | 09 | Generator / 400 Hz output | Y |   |
| SYS\_CODE | 10 | Transmission and drive axle | Y |   |
| SYS\_CODE | 11 | Tires and wheels | Y |   |
| SYS\_CODE | 12 | Body, cab and frame | Y |   |
| SYS\_CODE | 13 | Lights | N | 06 |
| SYS\_CODE | 14 | Lavatory tank and pump | Y |   |
| SYS\_CODE | 15 | Traction battery and charger | Y |   |
| SYS\_CODE | 16 | Traction motor and controller | Y |   |
| CAUSE\_CODE | 10 | Normal wear | Y |   |
| CAUSE\_CODE | 20 | Operator or impact damage | Y |   |
| CAUSE\_CODE | 30 | Servicing missed or done wrong | Y |   |
| CAUSE\_CODE | 40 | Defective part | Y |   |
| CAUSE\_CODE | 50 | Not determined | Y |   |
| CAUSE\_CODE | 60 | Corrosion / salt exposure | Y |   |
| ACTION\_CODE | A | Adjusted | Y |   |
| ACTION\_CODE | C | Cleaned or serviced | Y |   |
| ACTION\_CODE | R | Replaced part | Y |   |
| ACTION\_CODE | P | Repaired in place | Y |   |
| ACTION\_CODE | T | Tested, no fault found | Y |   |
| ACTION\_CODE | D | Deferred to later order | Y |   |

… (14 more rows in the original file)
