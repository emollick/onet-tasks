# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBFC\_Project\_Schedule\_Rev2.xlsx

[Open the file](inputs/CBFC_Project_Schedule_Rev2.xlsx) · Excel workbook, 19 KB

**Sheet: Schedule**

| Crosstimber Ag Systems, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cimarron Bend Farmers Cooperative: scale ticketing and grain accounting rollout |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project CT-2518  \|  SOW-2025-118  \|  Schedule Rev 2 (baseline includes CO-01)  \|  Status date Fri 1/16/2026  \|  PM: Anita Hart |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Blue dates are actuals, typed in. Black dates calculate from duration, predecessors, not-before date and the Calendar tab. All predecessors are finish-to-start. Durations are working days. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| WBS | Task | Resource | Dur (wd) | Predecessors | Not before | Baseline start | Baseline finish | Start | Finish | % done | Notes | 2025-11-03 | 2025-11-10 | 2025-11-17 | 2025-11-24 |
| 1 | INITIATION AND DESIGN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.1 | Project kickoff | PM | 1 |   |   | 2025-11-03 | 2025-11-03 | 2025-11-03 | 2025-11-03 | 1 |   |   |   |   |   |
| 1.2 | Requirements workshops | SA, PM | 5 | 1.1 |   | 2025-11-04 | 2025-11-10 | 2025-11-04 | 2025-11-10 | 1 |   |   |   |   |   |
| 1.3 | Location surveys (6) | FT, SA | 6 | 1.2 |   | 2025-11-11 | 2025-11-18 | 2025-11-11 | 2025-11-18 | 1 |   |   |   |   |   |
| 1.4 | Solution design document | SA | 8 | 1.3 |   | 2025-11-19 | 2025-12-02 | 2025-11-19 | 2025-12-02 | 1 |   |   |   |   |   |
| 1.5 | Design review with Cooperative | PM, SA | 3 | 1.4 |   | 2025-12-03 | 2025-12-05 | 2025-12-03 | 2025-12-05 | 1 |   |   |   |   |   |
| 1.6 | M2  Design sign-off | Coop | 0 | 1.5 |   | 2025-12-05 | 2025-12-05 | 2025-12-05 | 2025-12-05 | 1 |   |   |   |   |   |
| 2 | BUILD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.1 | Server environment | SA | 4 | 1.6 |   | 2025-12-08 | 2025-12-11 | 2025-12-08 | 2025-12-11 | 1 |   |   |   |   |   |
| 2.2 | Scale ticketing configuration | SA, ID | 10 | 2.1 |   | 2025-12-12 | 2025-12-29 | 2025-12-12 | 2025-12-29 | 1 |   |   |   |   |   |
| 2.3 | Grain accounting configuration | SA | 12 | 2.2 |   | 2025-12-30 | 2026-01-15 | 2025-12-30 | 2026-01-15 | 1 |   |   |   |   |   |
| 2.4 | General ledger export interface | ID | 10 | 2.2 |   | 2025-12-30 | 2026-01-13 | 2025-12-30 | 2026-01-13 | 1 |   |   |   |   |   |
| 2.5 | Grain analyzer interface (CO-01) | ID | 3 | 2.4 |   | 2026-01-14 | 2026-01-16 | 2026-01-14 | 2026-01-16 | 1 | Added by CO-01 |   |   |   |   |
| 2.6 | Seed-treater interface | ID, SA | 8 | 2.5 |   | 2026-01-20 | 2026-01-29 | 2026-01-20 | 2026-01-29 | 0 | On hold since 1/16, see CR-03 (Noah) |   |   |   |   |
| 2.7 | Order and stage location hardware (6 kits) | FT | 25 | 1.6 |   | 2025-12-08 | 2026-01-14 | 2025-12-08 | 2026-01-16 | 1 | Last UPS back-ordered, arrived 1/16 |   |   |   |   |
| 3 | DATA CONVERSION |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.1 | Legacy data extract | CA | 5 | 1.6 |   | 2025-12-08 | 2025-12-12 | 2025-12-08 | 2025-12-12 | 1 |   |   |   |   |   |
| 3.2 | Field mapping | CA | 8 | 3.1 |   | 2025-12-15 | 2025-12-26 | 2025-12-15 | 2025-12-29 | 1 | 1 day over, old discount codes |   |   |   |   |
| 3.3 | Mock conversion 1 | CA, ID | 5 | 3.2 |   | 2025-12-29 | 2026-01-05 | 2025-12-30 | 2026-01-06 | 1 |   |   |   |   |   |
| 3.4 | Balance reconciliation with Cooperative accounting | CA, Coop | 5 | 3.3 |   | 2026-01-06 | 2026-01-12 | 2026-01-07 | 2026-01-13 | 1 | Ties to 12/31 daily position report |   |   |   |   |
| 3.5 | Mock conversion 2 | CA, ID | 5 | 3.4; 2.3 |   | 2026-01-16 | 2026-01-23 | 2026-01-16 | 2026-01-23 | 0.2 | In progress |   |   |   |   |
| 4 | TEST AND TRAINING |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4.1 | System test | SA, ID | 5 | 2.3; 2.5 |   | 2026-01-20 | 2026-01-26 | 2026-01-20 | 2026-01-26 | 0 |   |   |   |   |   |
| 4.2 | Training materials | TR | 8 | 2.3 |   | 2026-01-16 | 2026-01-28 | 2026-01-16 | 2026-01-28 | 0.1 | In progress |   |   |   |   |
| 4.3 | UAT cycle 1: ticketing and grain accounting | Coop, SA | 5 | 4.1; 3.5 |   | 2026-01-27 | 2026-02-02 | 2026-01-27 | 2026-02-02 | 0 | Testers: scale-house leads from Hennessey and Okeene |   |   |   |   |
| 4.4 | UAT cycle 2: end to end with interfaces | Coop, SA, ID | 5 | 4.3; 2.6 |   | 2026-02-03 | 2026-02-09 | 2026-02-03 | 2026-02-09 | 0 |   |   |   |   |   |
| 4.5 | Defect fixes and retest | ID, SA | 3 | 4.4 |   | 2026-02-10 | 2026-02-12 | 2026-02-10 | 2026-02-12 | 0 |   |   |   |   |   |
| 4.6 | M3  UAT sign-off | Coop | 0 | 4.5 |   | 2026-02-12 | 2026-02-12 | 2026-02-12 | 2026-02-12 | 0 |   |   |   |   |   |
| 4.7 | Super-user training (Hennessey) | TR | 1 | 4.6; 4.2 |   | 2026-02-13 | 2026-02-13 | 2026-02-13 | 2026-02-13 | 0 |   |   |   |   |   |
| 5 | LOCATION ROLLOUT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.1 | Hennessey (pilot) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.1.1 | Hennessey: Install scale-house hardware and network | FT | 3 | 4.7; 2.7 |   | 2026-02-16 | 2026-02-18 | 2026-02-16 | 2026-02-18 | 0 |   |   |   |   |   |
| 5.1.2 | Hennessey: Scale interface test | FT | 1 | 5.1.1 |   | 2026-02-19 | 2026-02-19 | 2026-02-19 | 2026-02-19 | 0 |   |   |   |   |   |
| 5.1.3 | Hennessey: Operator training | TR | 1 | 5.1.2 |   | 2026-02-20 | 2026-02-20 | 2026-02-20 | 2026-02-20 | 0 |   |   |   |   |   |
| 5.1.4 | Hennessey: Cutover / go-live | SA, ID | 1 | 5.1.3 |   | 2026-02-23 | 2026-02-23 | 2026-02-23 | 2026-02-23 | 0 |   |   |   |   |   |
| 5.1.5 | Hennessey: On-site support | TR, FT | 5 | 5.1.4 |   | 2026-02-24 | 2026-03-02 | 2026-02-24 | 2026-03-02 | 0 | Pilot support is 5 days, others 2 |   |   |   |   |
| 5.1.6 | M4  Pilot accepted (Hennessey) | Coop | 0 | 5.1.5 |   | 2026-03-02 | 2026-03-02 | 2026-03-02 | 2026-03-02 | 0 |   |   |   |   |   |
| 5.2 | Dover |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.2.1 | Dover: Install scale-house hardware and network | FT | 3 | 5.1.6 |   | 2026-03-03 | 2026-03-05 | 2026-03-03 | 2026-03-05 | 0 |   |   |   |   |   |
| 5.2.2 | Dover: Scale interface test | FT | 1 | 5.2.1 |   | 2026-03-06 | 2026-03-06 | 2026-03-06 | 2026-03-06 | 0 |   |   |   |   |   |
| 5.2.3 | Dover: Operator training | TR | 1 | 5.2.2 |   | 2026-03-09 | 2026-03-09 | 2026-03-09 | 2026-03-09 | 0 |   |   |   |   |   |
| 5.2.4 | Dover: Cutover / go-live | SA, ID | 1 | 5.2.3 |   | 2026-03-10 | 2026-03-10 | 2026-03-10 | 2026-03-10 | 0 |   |   |   |   |   |
| 5.2.5 | Dover: On-site support | TR, FT | 2 | 5.2.4 |   | 2026-03-11 | 2026-03-12 | 2026-03-11 | 2026-03-12 | 0 |   |   |   |   |   |
| 5.3 | Bison |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.3.1 | Bison: Install scale-house hardware and network | FT | 3 | 5.2.5 |   | 2026-03-13 | 2026-03-17 | 2026-03-13 | 2026-03-17 | 0 |   |   |   |   |   |
| 5.3.2 | Bison: Scale interface test | FT | 1 | 5.3.1 |   | 2026-03-18 | 2026-03-18 | 2026-03-18 | 2026-03-18 | 0 |   |   |   |   |   |
| 5.3.3 | Bison: Operator training | TR | 1 | 5.3.2 |   | 2026-03-19 | 2026-03-19 | 2026-03-19 | 2026-03-19 | 0 |   |   |   |   |   |
| 5.3.4 | Bison: Cutover / go-live | SA, ID | 1 | 5.3.3 |   | 2026-03-20 | 2026-03-20 | 2026-03-20 | 2026-03-20 | 0 |   |   |   |   |   |
| 5.3.5 | Bison: On-site support | TR, FT | 2 | 5.3.4 |   | 2026-03-23 | 2026-03-24 | 2026-03-23 | 2026-03-24 | 0 |   |   |   |   |   |
| 5.4 | Marshall |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 5.4.1 | Marshall: Install scale-house hardware and network | FT | 3 | 5.3.5 |   | 2026-03-25 | 2026-03-27 | 2026-03-25 | 2026-03-27 | 0 |   |   |   |   |   |
| 5.4.2 | Marshall: Scale interface test | FT | 1 | 5.4.1 |   | 2026-03-30 | 2026-03-30 | 2026-03-30 | 2026-03-30 | 0 |   |   |   |   |   |
| 5.4.3 | Marshall: Operator training | TR | 1 | 5.4.2 |   | 2026-03-31 | 2026-03-31 | 2026-03-31 | 2026-03-31 | 0 |   |   |   |   |   |
| 5.4.4 | Marshall: Cutover / go-live | SA, ID | 1 | 5.4.3 |   | 2026-04-01 | 2026-04-01 | 2026-04-01 | 2026-04-01 | 0 |   |   |   |   |   |
| 5.4.5 | Marshall: On-site support | TR, FT | 2 | 5.4.4 |   | 2026-04-02 | 2026-04-06 | 2026-04-02 | 2026-04-06 | 0 |   |   |   |   |   |

… (17 more rows and more columns in the original file)

**Sheet: Calendar**

| Project calendar: Monday to Friday, less these non-working days |   |
|---|---|
| Date | Holiday |
| 2025-11-27 | Thanksgiving |
| 2025-11-28 | Day after Thanksgiving |
| 2025-12-24 | Christmas Eve |
| 2025-12-25 | Christmas Day |
| 2026-01-01 | New Year's Day |
| 2026-01-19 | Martin Luther King Jr. Day |
| 2026-04-03 | Good Friday |
| 2026-05-25 | Memorial Day |
| Harvest blackout (SOW 4.4): Mon 5/18/2026 to Fri 7/10/2026. No installation, training or cutover at any location. Office work may continue. |   |

**Sheet: Resources**

| Resource codes |   |   |   |
|---|---|---|---|
| Code | Role | Who | Notes |
| PM | Project Manager | Anita Hart |   |
| SA | Solutions Architect | Abebe Gutierrez |   |
| ID | Integration Developer | Noah Nichols |   |
| CA | Conversion Analyst | Conversion team (pooled) | Book two weeks ahead |
| TR | Trainer | Evelyn Sanchez |   |
| FT | Field Technician | Logan Carlson + 1 tech | One two-person field crew. Works one location at a time, start of install through end of on-site support. |
| Coop | Cimarron Bend staff | Raymond Alvarez coordinates |   |

**Sheet: Change Log**

| Change log, project CT-2518 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| CR no. | Received | Requested by | Description | Status | Decision date | CO no. | Price change | Schedule effect |
| CR-01 | 2025-12-08 | Raymond Alvarez | Grain analyzer (moisture / test weight) interface at all six locations | Approved | 2025-12-15 | CO-01 | 6975 | None. Added task 2.5, 3 days, inside available float. |
| CR-02 | 2025-12-18 | Raymond Alvarez | Text-message cash bids to members | Withdrawn by Cooperative | 2026-01-06 |   |   | None. They want to revisit after harvest. |
| CR-03 | 2026-01-20 | Raymond Alvarez | Drummond location, Dover kiosk, drop seed-treater interface, Marshall timing, split printing | Open |   |   |   |   |

## CO-01\_Grain\_Analyzer\_signed.pdf

[Open the file](inputs/CO-01_Grain_Analyzer_signed.pdf) · PDF, 91 KB

```
--- page 1 of 2 ---
Crosstimber Ag Systems, Inc.
CHANGE ORDER
Change order no.
CO-01
Change request no.
CR-01
Customer
Cimarron Bend Farmers Cooperative
Contract
SOW-2025-118
Project
CT-2518, Scale ticketing and grain 
accounting rollout
Date prepared
December 11, 2025
Prepared by
Anita Hart
Requested by
Raymond Alvarez
1. Description of change
Item
Change to scope or plan
1
Add an interface from the grain analyzer at each of the six locations, so moisture and test weight post to the 
scale ticket without hand entry. Includes one serial converter per location. Adds task 2.5 to the schedule (3 
working days).
2. Price
Item
Description
Labor
Hardware and 
licenses
Travel
Amount
1
Grain analyzer interface, six locations
(Developer 24 h, Field Technician 12 h)
$5,160.00
$1,221.00
$0.00
$6,381.00
Project management (SOW 7.3c)
10% of 36 h = 3.6 h
$594.00
$594.00
Total this change order
$5,754.00
$1,221.00
$0.00
$6,975.00
Contract price
Amount
Original contract price
$379,240.00
Previous change orders
$0.00
This change order
$6,975.00
New contract price
$386,215.00
Change to annual subscription: none
3. Milestone dates
Milestone
Current date
Revised date
M3  UAT sign-off
Thu 2/12/2026
No change
M4  Pilot accepted (Hennessey)
Mon 3/2/2026
No change
M5  All locations live
Tue 4/28/2026
No change
M6  Final acceptance
Fri 5/8/2026
No change
4. Location dates
Location
Current go-live
Revised go-live
Hennessey
Mon 2/23/2026
No change
Dover
Tue 3/10/2026
No change
Bison
Fri 3/20/2026
No change
Marshall
Wed 4/1/2026
No change
Waukomis
Tue 4/14/2026
No change
Okeene
Fri 4/24/2026
No change
Form CT-F07, rev. 4/2025   |   CO-01, SOW-2025-118

--- page 2 of 2 ---
5. Invoicing
When
Amount
On signature (SOW 7.5a)
$1,221.00
With milestone M5 (SOW 7.5b)
$5,754.00
6. Assumptions and Cooperative responsibilities

Every location has a grain analyzer with a working RS-232 port.

Installation is done during the planned location install, so no extra travel is charged.

Developer time fits inside the float ahead of system test. No milestone moves.
7. Authorization
This change order amends the contract named above when signed by the parties below. It replaces the milestone 
and location dates in the Statement of Work. The updated project schedule is attached as Attachment A. All other 
terms are unchanged.
For
Name and title
Signature
Date
Crosstimber Ag Systems, Inc.
Thomas Nunez
Director of Delivery
Thomas Nunez
12/15/2025
Cimarron Bend Farmers Cooperative
Rebecca Richardson
Chief Financial Officer
Rebecca Richardson
12/15/2025
Cimarron Bend Farmers Cooperative
(change orders over $50,000)
Albert Lopez
Board President
Not required
Form CT-F07, rev. 4/2025   |   CO-01, SOW-2025-118
```

## CR-03\_Change\_Request.docx

[Open the file](inputs/CR-03_Change_Request.docx) · Word document, 38 KB

**Cimarron Bend Farmers Cooperative**

**CHANGE REQUEST**

| **Request no.** | CR-03                   | **Date**         | January 20, 2026                    |
|-----------------|-------------------------|------------------|-------------------------------------|
| **Contract**    | SOW-2025-118 (CT-2518)  | **Submitted by** | Raymond Alvarez, Operations Manager |
| **Send to**     | Anita Hart, Crosstimber | **Needed by**    | Friday, January 23 (board packet)   |

| **Item**                            | **What we need**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | **Type**     |
|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| 1\. Add Drummond                    | We are buying the Drummond elevator. Closing is set and we take possession Monday, March 2. Set it up like our other single-scale locations: same kit, same ticketing, grain accounting and analyzer hookup, and bring over the seller's customer list, open storage and contracts. It should be the last location you do. The crew there comes over to us in March and I want them to work a few weeks at Hennessey first. It does need to be live for wheat harvest along with everybody else. | New scope    |
| 2\. Dover: unattended kiosk         | Change Dover from a staffed scale house to a drive-up kiosk with RFID tags, so trucks can weigh after hours. One scale, one lane, 300 tags. Our electrician can have the pad, power and conduit ready by March 13.                                                                                                                                                                                                                                                                               | New scope    |
| 3\. Drop the seed-treater interface | We are replacing the treater next winter and it makes no sense to hook up the old one. Take it off and credit us for what hasn't been done.                                                                                                                                                                                                                                                                                                                                                      | Remove scope |
| 4\. Marshall timing                 | The scale deck at Marshall is being replaced. The scale comes out March 23, and with the concrete cure and the state certification you can't get in there until Wednesday, April 15. Nothing changes in what you install. The managers at Bison, Waukomis and Okeene are fine going in any order and on any dates, earlier or later. Hennessey stays first.                                                                                                                                      | Dates        |
| 5\. Splits on the ticket            | The location managers want landlord and tenant splits to print on the scale ticket. I think this is in the original scope. If it is, just say so on the change order so I can show them. If not, add it.                                                                                                                                                                                                                                                                                         | Question     |

##### Dates on our side

- Board meeting: Thursday, January 29, 2026, 6:30 p.m. Signatures happen that night.

- Every location live, including Drummond, by the May 15 date in the SOW. First wheat could show up the last week of May.

- Other milestones can move if they have to. Show us the new dates.

Submitted for the Cooperative: *Raymond Alvarez* 1/20/2026

## CR-03\_Estimate\_AGutierrez.xlsx

[Open the file](inputs/CR-03_Estimate_AGutierrez.xlsx) · Excel workbook, 14 KB

**Sheet: Hours**

| CR-03 estimate: Cimarron Bend Farmers Cooperative (CT-2518) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Abebe Gutierrez, 1/20/2026. Hours and our cost only. Anita, rates and markup are yours per the SOW. PM time is not in here. |   |   |   |   |   |   |   |   |   |
| CR item | Task | SA | ID | CA | TR | FT | Total hrs | On-site person-days | Comment |
| 1 | Add Drummond (one scale, standard kit) |   |   |   |   |   |   |   |   |
| 1 | Location setup: scale, commodities, discount table, storage | 12 |   |   |   |   | 12 |   |   |
| 1 | Seller's data: extract and map |   |   | 28 |   |   | 28 |   | Their system is old but exports clean CSV |
| 1 | Seller's data: load and reconcile balances |   | 6 | 16 |   |   | 22 |   |   |
| 1 | Stage and burn in kit (shop) |   |   |   |   | 8 | 8 |   |   |
| 1 | Install scale-house hardware and network |   |   |   |   | 48 | 48 | 6 | 2 techs x 3 days |
| 1 | Scale interface test, incl. analyzer |   |   |   |   | 16 | 16 | 2 | 2 techs x 1 day |
| 1 | Operator training |   |   |   | 10 |   | 10 | 1 | 8 on site + 2 prep |
| 1 | Cutover | 8 | 4 |   |   |   | 12 | 1 | I'm on site, Noah remote |
| 1 | On-site support |   |   |   | 16 | 16 | 32 | 4 | Evelyn + 1 tech x 2 days |
|   | Subtotal item 1 | 20 | 10 | 44 | 26 | 88 | 188 | 14 |   |
| 2 | Dover: unattended kiosk (hours on top of the Dover work already planned) |   |   |   |   |   |   |   |   |
| 2 | Kiosk and RFID configuration, bench test | 10 | 32 |   |   |   | 42 |   | In the shop before it goes to Dover |
| 2 | Extra install time at Dover |   |   |   |   | 16 | 16 | 2 | 2 techs x 1 more day |
| 2 | Extra scale interface test time at Dover |   |   |   |   | 16 | 16 | 2 | 2 techs x 1 more day |
| 2 | Driver tag enrollment and quick card |   |   |   | 4 |   | 4 |   | Evelyn fits it in on the normal training day |
|   | Subtotal item 2 | 10 | 32 | 0 | 4 | 32 | 78 | 4 |   |
| 3 | Drop seed-treater interface (hours already worked) |   |   |   |   |   |   |   |   |
| CR item | Task | SA | ID | CA | TR | FT | Total hrs | On-site person-days | Comment |
| 3 | Seed-treater interface, worked to date | 0 | 6 |   |   |   | 6 |   | Noah, reading the treater's interface spec. Nothing built. I have no time on it. |
| 4 | Marshall timing: no extra hours. Same indicator goes back on the new deck, so the interface work is the same. |   |   |   |   |   |   |   |   |
| 5 | Split printing: no hours. It's in the design and already prints in the test system. |   |   |   |   |   |   |   |   |

**Sheet: Hardware**

| Hardware at our cost, from distributor quotes dated 1/19/2026 (good 30 days) |   |   |   |   |   |
|---|---|---|---|---|---|
| CR item | Description | Qty | Unit cost | Ext. cost | Quote |
| 1 | Scale-house PC | 1 | 1180 | 1180 | Q-77120 |
| 1 | 24 in. monitor | 2 | 165 | 330 | Q-77120 |
| 1 | Ticket printer, thermal | 2 | 640 | 1280 | Q-77120 |
| 1 | Scale indicator interface module | 1 | 890 | 890 | Q-77120 |
| 1 | Signature pad | 1 | 310 | 310 | Q-77120 |
| 1 | Firewall / switch | 1 | 1240 | 1240 | Q-77120 |
| 1 | UPS, 1500 VA | 1 | 285 | 285 | Q-77120 |
| 1 | Cellular failover router | 1 | 565 | 565 | Q-77120 |
| 1 | Grain analyzer serial converter (same as CO-01) | 1 | 185 | 185 | Q-77120 |
| 1 | Cabling, mounts, misc. | 1 | 420 | 420 | Q-77120 |
|   | Subtotal item 1 |   |   | 6685 |   |
| 2 | Outdoor driver kiosk, heated enclosure | 1 | 13900 | 13900 | KS-4418 |
| 2 | Long-range RFID reader with antenna | 2 | 1475 | 2950 | KS-4418 |
| 2 | RFID windshield tags | 300 | 4.2 | 1260 | KS-4418 |
| 2 | Red/green traffic light | 2 | 430 | 860 | KS-4418 |
| 2 | Scale deck camera | 2 | 515 | 1030 | KS-4418 |
| 2 | Remote weight display | 1 | 1150 | 1150 | KS-4418 |
| 2 | Freight, liftgate | 1 | 780 | 780 | KS-4418 |
|   | Subtotal item 2 |   |   | 21930 |   |
| 3 | Seed-treater connector license: not ordered yet, so nothing to send back. |   |   |   |   |
|   | Dover keeps its regular location kit. The scale-house PC stays as the backup to the kiosk. |   |   |   |   |

**Sheet: Schedule notes**

| Durations and lead times (working days) |   |   |   |   |   |
|---|---|---|---|---|---|
| CR item | Activity | Who | Working days | Depends on | Comment |
| 1 | Order, ship and stage Drummond location kit | FT | 25 | CO signed | I'll release orders the first working day after signature |
| 1 | Extract and map seller's data | CA | 4 | Closing | Seller releases data on possession day, Mon 3/2 |
| 1 | Load and reconcile balances | CA | 3 | Extract and map |   |
| 1 | Drummond location setup | SA | 2 | Extract and map | Need their discount table first |
| 1 | Internet circuit at Drummond | Coop | 30 | Closing | Carrier won't take the order until the Cooperative has possession |
| 1 | Drummond rollout: install 3, test 1, training 1, cutover 1, support 2 | FT, TR, SA, ID | 8 | All of the above + field crew | Same as the other standard locations |
| 2 | Order and ship Dover kiosk, RFID and lights | Vendor | 30 | CO signed | Vendor quoted 6 weeks, confirmed 1/19. Same release day as above |
| 2 | Kiosk configuration and bench test | ID, SA | 4 | Kiosk received |   |
| 2 | Dover rollout: install 4, test 2, training 1, cutover 1, support 2 | FT, TR, SA, ID | 10 | Bench test + field crew | Was 8. One more install day, one more test day |
| 3 | Seed-treater interface | ID, SA | remove 8 |   | Take out task 2.6. Nothing else has to change in UAT |
|   | Logan and I walked Drummond with Raymond on 1/14, so no survey is needed. No charge for that day. |   |   |   |   |
|   | Site needs from the Cooperative. Dover: concrete pad, 120 V 20 A circuit and conduit to the scale house, ready before we install. Drummond: internet circuit live, scale certified and a clear counter in the scale house before we install. |   |   |   |   |
|   | Cooperative hands out the RFID tags and gives us a truck / member list for Dover two weeks before Dover training. |   |   |   |   |
|   | Still the one field crew on this project (the other one is booked elsewhere until June), so locations stay one after another. |   |   |   |   |

## Change\_Order\_Form\_CT-F07.docx

[Open the file](inputs/Change_Order_Form_CT-F07.docx) · Word document, 38 KB

**Crosstimber Ag Systems, Inc.**

**CHANGE ORDER**

| **Change order no.** |     | **Change request no.** |     |
|----------------------|-----|------------------------|-----|
| **Customer**         |     | **Contract**           |     |
| **Project**          |     | **Date prepared**      |     |
| **Prepared by**      |     | **Requested by**       |     |

##### 1. Description of change

| **Item** | **Change to scope or plan** |
|----------|-----------------------------|
|          |                             |
|          |                             |
|          |                             |

##### 2. Price

| **Item** | **Description**               | **Labor** | **Hardware and licenses** | **Travel** | **Amount** |
|----------|-------------------------------|-----------|---------------------------|------------|------------|
|          |                               |           |                           |            |            |
|          |                               |           |                           |            |            |
|          |                               |           |                           |            |            |
|          | Project management (SOW 7.3c) |           |                           |            |            |
|          | **Total this change order**   |           |                           |            |            |

| **Contract price**      | **Amount** |
|-------------------------|------------|
| Original contract price |            |
| Previous change orders  |            |
| This change order       |            |
| **New contract price**  |            |

Change to annual subscription: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

##### 3. Milestone dates

| **Milestone**                 | **Current date** | **Revised date** |
|-------------------------------|------------------|------------------|
| M3 UAT sign-off               |                  |                  |
| M4 Pilot accepted (Hennessey) |                  |                  |
| M5 All locations live         |                  |                  |
| M6 Final acceptance           |                  |                  |

##### 4. Location dates

| **Location** | **Current go-live** | **Revised go-live** |
|--------------|---------------------|---------------------|
|              |                     |                     |
|              |                     |                     |
|              |                     |                     |
|              |                     |                     |
|              |                     |                     |
|              |                     |                     |

##### 5. Invoicing

| **When**                     | **Amount** |
|------------------------------|------------|
| On signature (SOW 7.5a)      |            |
| With milestone M5 (SOW 7.5b) |            |

##### 6. Assumptions and Cooperative responsibilities

- 
- 

##### 7. Authorization

This change order amends the contract named above when signed by the parties below. It replaces the milestone and location dates in the Statement of Work. The updated project schedule is attached as Attachment A. All other terms are unchanged.

[TABLE]

## SOW-2025-118\_signed.pdf

[Open the file](inputs/SOW-2025-118_signed.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
SOW-2025-118  |  Crosstimber Ag Systems, Inc. and Cimarron Bend Farmers Cooperative
Page 1
STATEMENT OF WORK
Scale Ticketing and Grain Accounting Rollout
SOW-2025-118  |  Project CT-2518  |  October 20, 2025
Provider
Customer
Crosstimber Ag Systems, Inc. ("Crosstimber")
6420 N. Classen Commerce Park, Suite 210
Oklahoma City, OK 73116
Project Manager: Anita Hart, ahart@crosstimber-ag.com
Cimarron Bend Farmers Cooperative ("Cooperative")
P.O. Box 318
Hennessey, OK 73742
Operations Manager: Raymond Alvarez,
ralvarez@cimarronbendcoop.com
1. Purpose
The Cooperative is replacing paper and legacy scale tickets with TareLine Ticketing and TareLine Grain
Accounting at its six elevator locations before the 2026 wheat harvest. This Statement of Work is issued under the
Master Services Agreement dated September 30, 2025, and is a fixed-price engagement.
2. Locations
Order
Location
Truck scales
Planned go-live
1
Hennessey (pilot, main office)
2
Mon 2/23/2026
2
Dover
1
Tue 3/10/2026
3
Bison
1
Fri 3/20/2026
4
Marshall
1
Wed 4/1/2026
5
Waukomis
1
Tue 4/14/2026
6
Okeene
1
Fri 4/24/2026
3. Scope
3.1 Location rollout. Crosstimber will install one location hardware kit per truck scale house, connect the scale
indicator, train operators, cut over, and provide on-site support after go-live (5 working days at the pilot, 2 working
days at each other location).
3.2 Ticketing and grain accounting. Configuration includes:
(a) inbound and outbound tickets for wheat, corn, milo, soybeans and canola;
(b) discount and premium schedules by commodity;
(c) open storage, delayed price, cash and forward contract settlement;
(d) landlord / tenant splits, up to six shares per ticket, printed on the scale ticket and carried through to
settlement;
(e) daily position report by location.
3.3 Interfaces. (a) General ledger export to the Cooperative's accounting system. (b) Seed-treater interface at
Hennessey, importing treatment batches as billable tickets, using a third-party connector license.
3.4 Data conversion. Customers, open storage balances and open contracts for the six locations, with two mock
conversions and a reconciliation to the Cooperative's daily position report.
3.5 Not included. Scale repair, calibration or certification; electrical, concrete and conduit work; internet service;
any location, equipment or interface not listed in this Statement of Work.

--- page 2 of 4 ---
SOW-2025-118  |  Crosstimber Ag Systems, Inc. and Cimarron Bend Farmers Cooperative
Page 2
4. Schedule and milestones
4.1 The project schedule maintained by Crosstimber governs task dates. Working days are Monday to Friday, less
the holidays on the project calendar.
Milestone
Meaning
Date
Share of price
M1
Contract signature
Mon 10/20/2025
20%
M2
Design sign-off
Fri 12/5/2025
15%
M3
User acceptance test (UAT) sign-off
Thu 2/12/2026
20%
M4
Pilot accepted: Hennessey live and its on-site support complete
Mon 3/2/2026
15%
M5
All locations live: last location live and its on-site support complete
Tue 4/28/2026
20%
M6
Final acceptance: grain positions reconciled and handoff to the
support desk complete
Fri 5/8/2026
10%
4.2 Crosstimber provides one two-person field crew. The crew completes a location, including its on-site support,
before starting the next.
4.3 The Cooperative will have each location ready (power, network service, certified scale) before the crew
arrives.
4.4 Harvest. Milestone M5 will be reached no later than Friday, May 15, 2026. From Monday, May 18 through
Friday, July 10, 2026, no installation, training or cutover takes place at any location. Reconciliation, support and
closeout work may continue.
5. Acceptance
The Cooperative has three working days to accept a milestone or list what does not conform. Review time is
included in the schedule.
6. Price and payment
6.1 The fixed price is $379,240.00, built up in Exhibit A. Crosstimber invoices each milestone at the share shown
in 4.1, net 30 days.
6.2 Prices exclude sales tax, which is added to invoices where it applies.
6.3 Software subscription is billed yearly under the Subscription Agreement and is not part of the fixed price.
Rates are in Exhibit B.
7. Changes
7.1 Either party may ask for a change. The Cooperative uses its Change Request form.
7.2 Within five working days Crosstimber returns a change order on form CT-F07 for signature. It gives the price
by item, the new contract price, any change to the annual subscription, and the current and revised milestone and
location dates. The updated project schedule goes with it as Attachment A.
7.3 Changes are priced as follows:
(a) Added labor: estimated hours at the Exhibit B rates.
(b) Deleted labor: a credit for the Exhibit A hours not yet worked, at the Exhibit B rates.
(c) Project management: 10% of the net added labor hours (added hours less deleted hours in 7.3(a) and (b))
at the Project Manager rate.
(d) Added hardware, freight and third-party licenses: Crosstimber's cost plus 10%. Deleted hardware or
licenses not yet ordered are credited at the Exhibit A amount.
(e) Travel: $120 per person per day on site.

--- page 3 of 4 ---
SOW-2025-118  |  Crosstimber Ag Systems, Inc. and Cimarron Bend Farmers Cooperative
Page 3
7.4 The Cooperative may move a location's dates at no charge by giving notice at least 10 working days before
that location's scheduled install start. With shorter notice the charge is $1,500 per location.
7.5 A change order is invoiced (a) on signature, for its net hardware, freight and license amount, and (b) with
milestone M5, for everything else.
7.6 Authority. The Director of Delivery signs for Crosstimber. The Chief Financial Officer signs for the
Cooperative. A change order that adds more than $50,000 also needs the signature of the Cooperative's Board
President.
7.7 No changed work starts and no hardware is ordered before the change order is signed. Once signed, its dates
replace those in sections 2 and 4.1.
8. Signatures
For Crosstimber Ag Systems, Inc.
For Cimarron Bend Farmers Cooperative
Thomas Nunez
Rebecca Richardson
Thomas Nunez, Director of Delivery
October 20, 2025
Rebecca Richardson, Chief Financial Officer
October 20, 2025

--- page 4 of 4 ---
SOW-2025-118  |  Crosstimber Ag Systems, Inc. and Cimarron Bend Farmers Cooperative
Page 4
Exhibit A. Price build-up
Line
Work
PM
SA
ID
CA
TR
FT
Amount
A1
Initiation, location surveys and design
96
16
16
64
$29,600.00
A2
Environment, scale ticketing and grain accounting
configuration
180
60
$42,900.00
A3
General ledger export interface
12
72
$13,740.00
A4
Seed-treater interface
12
64
$12,460.00
A5
Data conversion, six locations
30
180
$30,000.00
A6
System test, acceptance test support and training
preparation
70
60
90
$32,900.00
A7
Rollout, Hennessey pilot (two scales)
24
16
56
128
$27,520.00
A8
Rollout, five other locations
40
20
130
440
$73,950.00
A9
Reconciliation and closeout
16
24
8
$7,240.00
A10
Project management
290
$47,850.00
Labor
290
450
338
220
284
632
$318,160.00
A11
Location hardware kits, six locations
$46,200.00
A12
Seed-treater connector license (third party, one
time)
$2,640.00
A13
Travel, 102 person-days at $120
$12,240.00
Fixed price
$379,240.00
Columns show hours by role. Role codes are in Exhibit B. Line A4 covers the seed-treater interface in 3.3(b), including its
testing.
Exhibit B. Rates
Code
Role
Hourly rate
PM
Project Manager
$165.00
SA
Solutions Architect
$185.00
ID
Integration Developer
$160.00
CA
Conversion Analyst
$140.00
TR
Trainer
$115.00
FT
Field Technician
$110.00
Subscription item
Basis
Per year
TareLine Ticketing and Grain Accounting
per location
$4,200.00
TareLine Unattended Kiosk module
per kiosk
$1,500.00
TareLine Seed-Treater module
per interface
$900.00
Each item is billed from go-live of the location or module. A change order that adds or drops a location or module states the
change in annual subscription.
```
