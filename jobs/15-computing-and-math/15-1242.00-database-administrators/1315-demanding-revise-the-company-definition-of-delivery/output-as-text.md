# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Council\_Paper\_Delivery\_Date.docx

[Open the file](output/Council_Paper_Delivery_Date.docx) · Word document, 43 KB

**To:** Data Governance Council, for the vote on 23 June 2026 **Date:** 18 June 2026  
**From:** Database Administration, under Action 4.1

#### 1. What the Council is asked to adopt

We ask the Council to adopt the definition below and issue 5.0 of the Enterprise Data Dictionary, effective **1 July 2026**. Issue 5.0 changes 33 entries and adds 6, so that every term resting on Delivery Date agrees with it.

> **Delivery Date:** Date, at the consignee's address, on which the consignee or its agent received the freight and signed the delivery receipt. If in parts, the date of the last part. If a trailer is spotted at the consignee's request, the date of spotting. If joint-line, the delivering carrier's receipt. Blank until then. Arrival, refusal and hand-off do not count.

On-time service is to be measured separately, by the day we first tender the freight, as the Rules Tariff already requires. Four results matter most:

- The May on-time figure should be **94.4 percent**, in place of 86.5, 92.5 and 76.3.

- We owe Cuyahoga Fastener a May service credit of **\$8,199.06**, due by **15 July**. Our system shows none.

- May revenue was recognized early on 58 of the shipments in the file, about **\$5,100** net. The company-wide amount is not yet known.

- The system erases its stop records after 120 days and keeps no copy. **The erasure should be suspended before its run at 2:00 a.m. on Sunday, 21 June.** This does not need to wait for the vote.

#### 2. Why this definition

Three documents that the Council has said will stand already agree on it. Tariff Item 130 says delivery is complete when the consignee has the freight and has signed, and that arrival is not delivery. FA-212 ends our obligation when the consignee receives the freight. Cuyahoga's agreement uses the date the receipt is signed.

The field we now call Delivery Date does not hold that date. In May it held the arrival time for about 3,630 shipments, the end of unloading for about 650, and the hand-off to another carrier for 284. The DockHand units, in use since March, also report in Greenwich time, four or five hours ahead of our terminals, so an evening stop is stored under the next day. Under the new definition, 800 of the 4,617 May shipments move to another date. Another 34 lose their date because we have no record that the consignee has received them.

**Answers to the departments**

| **Department**                  | **Request**                                                            | **Answer**                                                                                                                                                                                                                                                                                                                                                                                                                 |
|---------------------------------|------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Operations (Mills)              | Delivery Date is arrival; on time follows from it                      | **Not followed for the date; met for service.** Arrival is not delivery under Item 130. But Item 140 judges service by first tender, so a terminal is not charged when a consignee keeps the driver waiting. In May 122 such shipments stay on time. One date cannot do both jobs: tested by Delivery Date, 234 on-time shipments would be marked late.                                                                    |
| National Accounts (Marquez)     | Do not move percentages already sent                                   | **Not followed.** Six of the seven accounts did better than we told them. Cuyahoga, under its own agreement, did worse. A paragraph for customers is in section 3. The late-night times on the portal are the Greenwich clock.                                                                                                                                                                                             |
| Information Services (Andrews)  | Reset the existing field from the event table, and change two programs | **Not followed.** Storage, detention and carrier payments count from what the field holds now, and a reset would break them. It would change Buckeye Lakes' figure before the 60 days' notice we owe. Stop records before 7 February are already erased, so older dates could not be reset. Connecting carriers' receipts and OS&D corrections come through two other programs. We propose a new field beside the old one. |
| Linehaul and Interline (Howell) | Do not change the settlement date                                      | **Followed.** Payment stays at 30 days from hand-off. That day gets its own name, Interchange Date.                                                                                                                                                                                                                                                                                                                        |
| Claims (Pruitt)                 | Work from the signed receipt                                           | **Followed.** The nine months to file will run from the date on the receipt.                                                                                                                                                                                                                                                                                                                                               |
| Revenue Accounting (Martin)     | Know what was received by month end                                    | **Followed.** FA-212 is untouched.                                                                                                                                                                                                                                                                                                                                                                                         |
| General Counsel (Morrison)      | Tariff and agreements stand                                            | **Followed.** The definition is drawn from them.                                                                                                                                                                                                                                                                                                                                                                           |

#### 3. Why the three May figures differ

| **Report**                | **On time** | **What it compares**                            | **Main errors**                                                                                                                                                       |
|---------------------------|-------------|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Operations Service Report | 86.5%       | Recorded date with Due Date                     | Greenwich time made 212 shipments look late. Later appointments that customers asked for were ignored (204). Counts 45 cancelled or undelivered shipments as on time. |
| Account Service Review    | 92.5%       | Recorded date with any appointment, or Due Date | Excused 90 late shipments because of appointments we set for our own convenience. Left out 85 shipments marked as consignee exceptions and 21 not delivered.          |
| Executive Dashboard       | 76.3%       | Date the receipt image was filed with Due Date  | Measures paperwork. Marked 675 on-time shipments late, and counted all 243 shipments with no image as on time.                                                        |

The tariff measure asks whether we first tendered the freight by the Due Date, or by a later appointment that the customer asked for. Failed attempts that were our fault do not count. It leaves out 284 joint-line and 24 cancelled shipments. Of the remaining 4,309, **4,069 were on time: 94.4 percent**. The worksheet in the dictionary shows each one.

| **Account**                                  | **Operations** | **Account Review (sent)** | **Dashboard** | **May, corrected** |
|----------------------------------------------|----------------|---------------------------|---------------|--------------------|
| Buckeye Lakes Hardware Supply                | 86.6           | 92.0                      | 75.9          | 95.1               |
| Northfield Paint & Coatings                  | 85.8           | 91.7                      | 77.1          | 94.7               |
| Huron Tile Distributors                      | 83.9           | 90.8                      | 77.0          | 93.1               |
| Great Miami Appliance Parts                  | 88.9           | 93.2                      | 76.5          | 94.4               |
| Lakeshore Office Interiors                   | 84.7           | 90.7                      | 77.3          | 94.7               |
| Wabash Valley Seed & Supply                  | 86.0           | 91.2                      | 78.7          | 94.1               |
| Cuyahoga Fastener (89.0 under its agreement) | 88.3           | 96.0                      | 73.0          | 94.6               |
| **All seven accounts**                       | **86.5**       | **92.5**                  | **76.3**      | **94.4**           |

> **For customers:** "We have corrected how we record deliveries. Since March some stops were stamped several hours ahead of local time, and some shipments showed as delivered when our truck arrived and not when you signed. Beginning with our July report, 'delivered' means signed for by your consignee, in local time. A shipment is on time if we first brought it to the door by its due date, or by a later appointment you asked for. On that basis your May figure is \_\_ in place of \_\_." Cuyahoga and Buckeye Lakes need their own letters.

#### 4. What the change means

**Cuyahoga Fastener.** Its agreement measures signed receipts and includes joint-line freight. On that basis 733 of 824 shipments were on time, or 89.0 percent. We reported 96.0. It would have taken 25 more on-time shipments to reach 92.0. Below 92.0 the credit is 4.0 percent of the month's charges of \$204,976.49, which is \$8,199.06. This is owed whatever the Council decides. The agreement began in October 2024, and the earlier months were probably measured in the same way. The files do not show what is owed for them.

**Buckeye Lakes.** Its agreement requires 60 days' written notice and keeps the present basis until the month after the notice ends. Notice on 24 June moves it on 1 September. Until then its figure is produced the old way, so its May figure stays at 92.0. Its commitment of 10,000 shipments a year is suspended if the figure is below 90.0 for two months running. The new measure gives 95.1. Testing by Delivery Date would have given 89.8. The DockHand units have already altered how this figure is produced since March, and we have seen no notice of that. Mr. Morrison should consider it when the notice is drafted.

**Lakeshore.** Its agreement measures arrival within 30 minutes of the appointment, which no report does today. In May we met that for 368 of 420 shipments, or 87.6 percent, against a floor of 85.0 for the quarter. Another 53 shipments have no appointment on file, though we agreed to record one for each.

**Claims.** Joint-line freight to Tennessee and Iowa is recorded as delivered on the day we hand it over, so the nine months began too early. In May the gap was one to six days on every joint-line shipment with a receipt. This probably explains the four claims Ms. Pruitt could not account for. All 11 declined claims should be checked against the signed receipts. The files do not give their amounts.

**Month-end revenue.** By our recalculation, the May close counted 58 shipments as complete before the consignee had them: 29 refused and held, 23 received in June, and 6 with connecting carriers. Two others were counted as in transit in error. Revenue to 31 May was overstated by \$5,100 net. The same error at 30 April was \$3,700 net, on 25 shipments. These amounts cover seven accounts, and only freight due in May. Freight picked up in May and due in June is not in our files and would add to the 31 May amount. FA-212 sends an error of \$25,000 or more to the Controller, so the whole company must be measured before anyone decides. The 3 in 40 found in the first-quarter sample fit this pattern and should not be treated as isolated.

**Detention.** The tariff counts detention from arrival. Counted that way, 3,018 of 4,169 May deliveries ran past free time. Counted from the end of unloading, none did. Detention must therefore never be tied to Delivery Date. Terminals still on the older handhelds count it from the end of unloading today, so they are probably undercharging.

**Terminal incentive.** On these seven accounts no terminal reaches the 92.0 pass mark today. On the corrected measure nine of ten would. The second quarter should be settled on the present basis, and the pass mark reviewed before the new measure is used.

#### 5. Effective date and actions

The definition takes effect on **1 July 2026**, in time for the June close on 2 July. The tariff, FA-212 and the Cuyahoga agreement already apply, so the first claims and credit actions do not wait for it. The new fields will not exist on 1 July. Until they do, Database Administration will work out the dates from the stop records, as it has for May. In doing so it reads the completed-unloading record as the time of signing, and uses the time zone of the delivering terminal.

| **By**      | **Who**                          | **What**                                                                                                                                             |
|-------------|----------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| 19 June     | Andrews                          | Suspend the weekly erasure of stop records. Destroy no receipt images until their retention dates have been worked out again.                        |
| 23 June     | Pruitt                           | Stop declining claims as out of time on the system date alone. Check the signed receipt.                                                             |
| 24 June     | Marquez, Morrison                | Send Buckeye Lakes its 60-day notice. The last day that still gives 1 September is 2 July.                                                           |
| 26 June     | Mills, Howell                    | Trace 21 May shipments past due with no tender recorded, and 5 joint-line shipments with no receipt.                                                 |
| 1 July      | Database Administration          | Publish dictionary issue 5.0. **The definition takes effect.**                                                                                       |
| 2 July      | Database Administration, Martin  | List freight not received by 30 June, for the June close.                                                                                            |
| 10 July     | Martin, Pruitt                   | Martin: measure the May error for the whole company; tell the Controller if it is \$25,000 or more. Pruitt: finish reviewing the 11 declined claims. |
| 10 July     | Marquez                          | Check the Cuyahoga figure against the receipts and issue the credit. The agreement allows until 15 July.                                             |
| 31 July     | Andrews, Database Administration | Build and test the new fields. Move claims, revenue, storage, detention, settlement, credits, reports and the portal to them.                        |
| 31 July     | Marquez, Morrison                | Work out what Cuyahoga is owed for October 2024 to April 2026.                                                                                       |
| 3 August    | Mills                            | Confirm or replace the 92.0 pass mark before the July scorecard runs.                                                                                |
| 7 August    | Andrews, Marquez                 | Issue the July service report, the first with one figure in all three reports. Buckeye Lakes stays on its present basis.                             |
| 1 September | Andrews, Marquez                 | Move Buckeye Lakes to the new measure. Stop all use of the old field, but keep its contents.                                                         |

## SCMF\_Enterprise\_Data\_Dictionary\_v5.0.xlsx

[Open the file](output/SCMF_Enterprise_Data_Dictionary_v5.0.xlsx) · Excel workbook, 375 KB

**Sheet: About**

| Swan Creek Motor Freight, Inc. |   |
|---|---|
| Enterprise Data Dictionary |   |
| Issue | 5.0 |
| Issue date | 2026-07-01 (submitted 2026-06-18 for the vote on 2026-06-23) |
| Custodian | Database Administration, Information Services |
| Authority | Data Governance Council, Standard DG-03 |
| Previous issue | 4.3, 2026-03-27 |
| Sheet | Contents |
| Business Terms | Company terms in common use across departments. BT numbers. |
| Data Elements | Columns of FRTOPS and EDW that carry those terms. DE numbers. |
| Code Sets | Permitted values for coded elements. CS numbers. |
| Change Log | Entries changed since issue 4.0. |
| May 2026 Restatement | Each May shipment: date now recorded, new Delivery Date, and on time or not. |
| Definitions print on the data portal exactly as they appear here. |   |
| Entries marked Proposed, and the deprecation of DE-1044, take effect on 1 July 2026 if the Council adopts this issue. Proposed entries then become Active. |   |
| Until then issue 4.3 is in force. Account 10417 stays on issue 4.3 for its service figure until 31 August 2026. |   |

**Sheet: Business Terms**

| Entry ID | Business Term | Definition | Steward | Related Entries | Version | Status | Last Revised |
|---|---|---|---|---|---|---|---|
| BT-005 | Accessorial Service | Service performed at the request of the shipper or consignee beyond pickup, linehaul and delivery. | Operations |   | 1.1 | Active | 2024-08-15 |
| BT-010 | Appointment | Agreement between the Company and a consignee on the date and time at which freight will be tendered. | Operations |   | 1.2 | Active | 2020-03-26 |
| BT-015 | Bill of Lading | Document issued at pickup that serves as receipt for the freight and contract of carriage. | General Counsel |   | 1.2 | Active | 2024-10-26 |
| BT-020 | Break-Bulk Terminal | Terminal at which freight is transferred between linehaul trailers. | Linehaul and Interline |   | 1.0 | Active | 2018-08-10 |
| BT-025 | Business Day | Day other than a Saturday, a Sunday or a holiday listed in the Rules Tariff. | Operations |   | 1.0 | Active | 2018-09-26 |
| BT-030 | Claim | Written demand for payment for loss of, damage to or delay of a shipment. | Claims and OS&amp;D |   | 2.0 | Active | 2017-10-13 |
| BT-035 | Concealed Damage | Damage not noted on the delivery receipt when the shipment is accepted. | Claims and OS&amp;D |   | 1.1 | Active | 2019-10-01 |
| BT-040 | Connecting Carrier | Motor carrier other than the Company that performs part of a joint-line movement. | Linehaul and Interline |   | 2.1 | Active | 2025-02-02 |
| BT-045 | Consignee | Party named on the bill of lading to receive the shipment. | Operations |   | 1.0 | Active | 2020-04-20 |
| BT-050 | Delivered Shipment | Shipment that has a Delivery Date: the consignee or its agent has received the freight and signed for it. A shipment that has only arrived, has been refused, is on hand at a terminal, or has been handed to a connecting carrier is not a delivered shipment. | Operations | BT-060 | 2.0 | Proposed | 2026-07-01 |
| BT-055 | Delivery | Surrender of the freight to the consignee or its agent at the address on the bill of lading. It is complete when unloading is finished and the delivery receipt is signed or, for a trailer spotted at the consignee's request, when the receipt is signed at spotting. Arrival, waiting and refusal are … | Operations | BT-060, BT-065 | 2.0 | Proposed | 2026-07-01 |
| BT-060 | Delivery Date | Date, at the consignee's address, on which the consignee or its agent received the freight and signed the delivery receipt. If in parts, the date of the last part. If a trailer is spotted at the consignee's request, the date of spotting. If joint-line, the delivering carrier's receipt. Blank until … | Operations | BT-055, BT-065, BT-075, DE-1058 | 2.0 | Proposed | 2026-07-01 |
| BT-065 | Delivery Receipt | Copy of the freight bill signed by the consignee on acceptance of the freight, with any exceptions noted. | Claims and OS&amp;D |   | 2.0 | Active | 2018-08-21 |
| BT-070 | Detention | Holding of a Company vehicle at a customer's premises beyond free time, counted from the arrival of the vehicle until its release. Rules Tariff Item 500. | Operations | DE-1404 | 2.0 | Proposed | 2026-07-01 |
| BT-075 | Due Date | Last business day on which the Company may tender a shipment and meet its published service standard. | Operations |   | 1.0 | Active | 2021-06-25 |
| BT-080 | End-of-Line Terminal | Terminal that serves a local pickup and delivery area and does not transfer linehaul freight. | Linehaul and Interline |   | 1.0 | Active | 2024-05-01 |
| BT-085 | Freight Bill | Invoice for transportation charges on one shipment. | Revenue Accounting |   | 1.0 | Active | 2018-07-04 |
| BT-090 | Handling Unit | Pallet, skid, crate or loose piece moved as one unit. | Operations |   | 2.1 | Active | 2021-07-03 |
| BT-095 | Interline Shipment | Shipment on one bill of lading that the Company hands to a connecting carrier, which completes the movement to the consignee. Also called a joint-line shipment. | Linehaul and Interline | BT-040, BT-175 | 1.1 | Proposed | 2026-07-01 |
| BT-100 | In-Transit Shipment | Shipment picked up and without a Delivery Date. It includes freight waiting to be unloaded, freight refused by the consignee and held by the Company, and joint-line freight with a connecting carrier whose receipt is not yet signed. Policy FA-212, section 3. | Revenue Accounting | BT-060 | 2.0 | Proposed | 2026-07-01 |
| BT-105 | National Account | Customer served under a Company-wide agreement managed by the National Accounts Department. | National Accounts |   | 1.1 | Active | 2023-02-19 |
| BT-110 | On-Time Delivery | Meeting the Company's service standard. The First Tender Date is no later than the Due Date, or than a later appointment date that the shipper or consignee asked for. Joint-line and cancelled shipments are not measured. It does not depend on Delivery Date. A customer agreement with its own measure … | Operations; National Accounts | BT-075, BT-155, BT-170, DE-2614 | 2.0 | Proposed | 2026-07-01 |
| BT-115 | OS&amp;D | Overage, shortage and damage; the desk that investigates freight exceptions. | Claims and OS&amp;D |   | 1.0 | Active | 2021-06-01 |
| BT-120 | Pickup | Receipt of freight by the Company from the shipper against a signed bill of lading. | Operations |   | 1.1 | Active | 2018-03-08 |
| BT-125 | Proof of Delivery | Image of the signed delivery receipt. | Claims and OS&amp;D | BT-065 | 2.0 | Active | 2018-01-02 |
| BT-130 | Refusal | Act of a consignee in declining to accept a shipment that the Company tenders. | Operations |   | 1.1 | Active | 2024-03-22 |
| BT-135 | Shipment | Freight received from one shipper at one place and time for one consignee at one address, on one bill of lading. | Operations |   | 1.2 | Active | 2020-08-17 |
| BT-140 | Shipper | Party that tenders freight to the Company at origin. | Operations |   | 1.0 | Active | 2019-07-21 |
| BT-145 | Storage | Keeping of undelivered freight at a Company terminal, charged from the day after delivery is refused. | Operations |   | 1.1 | Active | 2018-07-14 |
| BT-150 | Tariff | Published rules and charges that apply to transportation by the Company. | General Counsel |   | 1.0 | Active | 2017-05-28 |
| BT-155 | Tender for Delivery | Arrival of the Company's vehicle at the consignee's address, with the freight, ready to unload. | Operations | BT-055 | 2.1 | Active | 2021-01-07 |
| BT-160 | Terminal | Company facility at which freight is received, transferred or dispatched. | Operations |   | 1.0 | Active | 2023-10-21 |
| BT-165 | Transit Time | Number of business days from Pickup Date to Delivery Date. | Operations | BT-025, BT-060, BT-120 | 2.0 | Proposed | 2026-07-01 |
| BT-170 | First Tender Date | Date, at the consignee's address, of the first tender for delivery, used to measure on-time service. A tender that the Company could not complete for a cause within its own control is passed over. For a shipment delivered in parts, the date on which the last part was tendered. Rules Tariff Item 140. | Operations | BT-110, BT-155, DE-1060 | 1.0 | Proposed | 2026-07-01 |
| BT-175 | Interchange Date | Date, at the interchange point, on which the connecting carrier takes a joint-line shipment from the Company. Payment to the connecting carrier is counted from this date. It is not the Delivery Date. | Linehaul and Interline | BT-040, BT-095, DE-1516 | 1.0 | Proposed | 2026-07-01 |

**Sheet: Data Elements**

| Entry ID | Subject Area | Element Name | Physical Name | Definition | Data Type | Nulls Allowed | Valid Values | Source or Derivation | Steward | Related Entries | Version | Status | Last Revised | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DE-1002 | Shipment | PRO Number | FRTOPS.dbo.SHIPMENT.PRO\_NBR | Number the Company assigns to a shipment at pickup and prints on the freight bill. | char(9) | No | 9 digits | Assigned from PRO stock | Operations |   | 1.0 | Active | 2024-05-01 |   |
| DE-1004 | Shipment | Bill of Lading Number | FRTOPS.dbo.SHIPMENT.BOL\_NBR | Shipper's reference number shown on the bill of lading. | varchar(20) | Yes |   | Keyed from bill of lading | Operations |   | 2.1 | Active | 2022-05-13 |   |
| DE-1006 | Shipment | Shipment Customer | FRTOPS.dbo.SHIPMENT.CUST\_NBR | Customer account responsible for the freight charges on the shipment. | char(5) | No | Valid CUSTOMER.CUST\_NBR | Rating | Operations |   | 1.0 | Active | 2018-02-07 |   |
| DE-1008 | Shipment | Origin Terminal | FRTOPS.dbo.SHIPMENT.ORIG\_TERM | Company terminal that picks up the shipment from the shipper. | char(3) | No | Valid TERMINAL.TERM\_CD | Pickup manifest | Operations |   | 1.2 | Active | 2020-01-20 |   |
| DE-1010 | Shipment | Destination Terminal | FRTOPS.dbo.SHIPMENT.DEST\_TERM | Company terminal that delivers the shipment, or that passes it to a connecting carrier. | char(3) | No | Valid TERMINAL.TERM\_CD | Routing guide | Operations |   | 1.0 | Active | 2022-10-15 |   |
| DE-1012 | Shipment | Consignee Name | FRTOPS.dbo.SHIPMENT.CONS\_NM | Name of the party to whom the shipment is consigned on the bill of lading. | varchar(40) | Yes |   | Keyed from bill of lading | Operations |   | 1.0 | Active | 2024-10-05 |   |
| DE-1014 | Shipment | Consignee State | FRTOPS.dbo.SHIPMENT.CONS\_ST | State of the delivery address. | char(2) | Yes | USPS state code | Keyed from bill of lading | Operations |   | 2.1 | Active | 2025-11-14 |   |
| DE-1016 | Shipment | Pieces | FRTOPS.dbo.SHIPMENT.PCS | Number of handling units tendered by the shipper. | smallint | No | 1 to 9999 | Keyed at pickup | Operations |   | 1.0 | Active | 2021-04-27 |   |
| DE-1018 | Shipment | Shipment Weight | FRTOPS.dbo.SHIPMENT.WGT\_LB | Gross weight of the shipment in pounds, including packaging and pallets. | int | No | 1 to 45000 | Bill of lading or reweigh | Operations |   | 1.2 | Active | 2020-04-06 |   |
| DE-1020 | Shipment | Pickup Date | FRTOPS.dbo.SHIPMENT.PKUP\_DT | Date on which the Company receives the shipment from the shipper and signs the bill of lading. | date | No |   | Pickup manifest | Operations |   | 2.1 | Active | 2025-06-20 |   |
| DE-1022 | Shipment | Standard Service Days | FRTOPS.dbo.SHIPMENT.STD\_SVC\_DAYS | Published number of business days allowed to move a shipment between two points. | tinyint | No | 1 to 9 | Routing guide | Operations |   | 1.1 | Active | 2024-10-03 |   |
| DE-1024 | Shipment | Due Date | FRTOPS.dbo.SHIPMENT.DUE\_DT | Last business day on which the Company may tender the shipment and meet its published service standard. | date | No |   | usp\_CALC\_DUE\_DATE | Operations | BT-075 | 1.1 | Active | 2017-02-04 |   |
| DE-1026 | Shipment | Requested Delivery Date | FRTOPS.dbo.SHIPMENT.REQ\_DLVRY\_DT | Date by which the shipper asks, on the bill of lading, that the shipment be delivered. | date | Yes |   | Keyed from bill of lading | Operations |   | 1.0 | Active | 2024-05-08 |   |
| DE-1028 | Shipment | Estimated Delivery Date and Time | FRTOPS.dbo.SHIPMENT.EST\_DLVRY\_DTTM | Date and time the dispatcher forecasts for arrival at the consignee. | datetime2(0) | Yes |   | Route planner | Operations |   | 2.0 | Active | 2023-05-14 |   |
| DE-1030 | Shipment | Appointment Date | FRTOPS.dbo.SHIPMENT.APPT\_DT | Date agreed for delivery by appointment. | date | Yes |   | Appointment desk | Operations |   | 2.1 | Active | 2024-05-17 |   |
| DE-1032 | Shipment | Appointment Time | FRTOPS.dbo.SHIPMENT.APPT\_TM | Time of day agreed for delivery by appointment, at the consignee's address. | char(5) | Yes | hh:mm, 24 hour | Appointment desk | Operations |   | 2.1 | Active | 2025-06-20 |   |
| DE-1034 | Shipment | Appointment Requested By | FRTOPS.dbo.SHIPMENT.APPT\_RQST\_BY | Party that asked for the delivery appointment. | char(1) | Yes | C consignee, S shipper, T terminal | Appointment desk | Operations |   | 2.1 | Active | 2026-03-27 |   |
| DE-1036 | Shipment | Interline Flag | FRTOPS.dbo.SHIPMENT.INTLN\_FLG | Indicates that a connecting carrier performs part of the movement. | char(1) | No | Y, N | Routing guide | Operations |   | 1.1 | Active | 2025-06-20 |   |
| DE-1038 | Shipment | Connecting Carrier | FRTOPS.dbo.SHIPMENT.INTLN\_SCAC | Carrier code of the connecting carrier on a joint-line shipment. | char(4) | Yes | Valid CARRIER.SCAC | Routing guide | Operations |   | 2.0 | Active | 2017-02-09 |   |
| DE-1040 | Shipment | Service Exception Code | FRTOPS.dbo.SHIPMENT.SVC\_EXC\_CD | Party or cause to which dispatch attributes a service exception. | char(2) | Yes | CN, SH, WX | Keyed by dispatch | Operations |   | 1.1 | Active | 2024-04-02 |   |
| DE-1042 | Shipment | Shipment Status | FRTOPS.dbo.SHIPMENT.SHIP\_STAT\_CD | Current status of the shipment. Delivered means that the consignee has received the freight and signed for it. Freight refused and held is on hand. Freight with a connecting carrier is in transit until the receipt is signed. | char(2) | No | IT in transit, DL delivered, OH on hand, CA cancelled | Posting procedures. DL only when Delivery Date (DE-1058) is present. OH after an event A7 with no later delivery. CA after an event CA. Otherwise IT, which includes joint-line freight after hand-off (J1). | Operations | DE-1058 | 2.0 | Proposed | 2026-07-01 | Until rebuilt (due 31 July 2026), DL is also set by arrival, refusal and hand-off events. |
| DE-1044 | Shipment | Legacy Stop Date and Time | FRTOPS.dbo.SHIPMENT.DLVRY\_DTTM | Time of the stop event that the handheld posted to the shipment. It may be the arrival, the completed unloading, a refusal or the hand-off to a connecting carrier, and is in UTC for DockHand Mobile and local time for legacy handhelds. It is not the Delivery Date. | datetime2(0) | No | 1900-01-01 means that nothing has been posted | usp\_HHL\_CLEAR\_STOP posts D1, S1, A7 or J1, and a later event overwrites an earlier one. usp\_DHM\_POST\_EVENT posts the first of X1, D1, S1, A7 or J1 and then keeps it. Connecting carrier events (usp\_EDI214\_IN) and OS&amp;D corrections (usp\_TMS\_CORRECT\_EVENT) are never posted here. | Operations | DE-1058, DE-1060, DE-1516 | 2.0 | Deprecated | 2026-07-01 | Named Delivery Date until issue 5.0. Replaced by DE-1058 Delivery Date, DE-1060 First Tender Date, DE-1122 Event Local Date and Time and DE-1516 Interchange Date. Not to be overwritten: the service figure for account 10417 is drawn from it until 31 August 2026. Type changed from date to … |
| DE-1046 | Shipment | Document Retention Date | FRTOPS.dbo.SHIPMENT.DOC\_RET\_DT | Date after which the bill of lading and delivery receipt images may be destroyed. | date | Yes |   | usp\_DOC\_RETENTION. Delivery Date (DE-1058) plus 3 years. Blank until there is a Delivery Date. | Operations | DE-1058 | 2.0 | Proposed | 2026-07-01 | Until rebuilt (due 31 July 2026), counted from DE-1044. Dates already stored must be worked out again before any image is destroyed. |
| DE-1048 | Shipment | Total Charges | FRTOPS.dbo.SHIPMENT.TOT\_CHG | Linehaul, fuel surcharge and accessorial charges billed on the shipment, less discount, in US dollars. | decimal(9,2) | No |   | Rating | Operations |   | 2.0 | Active | 2024-10-05 |   |
| DE-1050 | Shipment | Freight Class | FRTOPS.dbo.SHIPMENT.FRT\_CLS\_CD | National Motor Freight Classification class at which the shipment is rated. | char(4) | No | 50 to 500 | Rating | Operations |   | 1.2 | Active | 2017-01-16 |   |
| DE-1052 | Shipment | Cube | FRTOPS.dbo.SHIPMENT.CUBE\_FT | Space the shipment occupies in a trailer, in cubic feet. | decimal(7,1) | Yes |   | Dimensioner | Operations |   | 1.0 | Active | 2021-01-01 |   |
| DE-1054 | Shipment | Hazardous Materials Flag | FRTOPS.dbo.SHIPMENT.HAZ\_FLG | Indicates that the shipment contains a material regulated under 49 CFR parts 171 to 180. | char(1) | No | Y, N | Bill of lading | Operations |   | 1.2 | Active | 2026-03-27 |   |
| DE-1056 | Shipment | Payment Terms Code | FRTOPS.dbo.SHIPMENT.PAY\_TERM\_CD | Party the bill of lading names to pay the freight charges. | char(1) | No | P prepaid, C collect, 3 third party | Bill of lading | Operations |   | 2.0 | Active | 2021-06-05 |   |
| DE-1058 | Shipment | Delivery Date | Not yet built | Date, at the consignee's address, on which the consignee or its agent received the freight and signed the delivery receipt. If in parts, the date of the last part. If a trailer is spotted at the consignee's request, the date of spotting. If joint-line, the delivering carrier's receipt. Blank until … | date | Yes | Blank until delivery. No placeholder date | From SHIPMENT\_EVENT, using Event Local Date and Time (DE-1122). (1) Leave out events with Event Void Flag Y; a corrected event takes the place of the voided one. Count a repeated message once. (2) If there is an event S1, take the date of the first S1; a later D1 is the consignee's notice that the … | Operations | BT-060, DE-1106, DE-1122 | 1.0 | Proposed | 2026-07-01 | Planned column FRTOPS.dbo.SHIPMENT.DLVRY\_DT. Event D1 stands for the signature because DockHand takes both in one message; if they differ, the date written on the delivery receipt prevails. Events before 7 February 2026 have been purged, so earlier Delivery Dates must come from the receipt images. |
| DE-1060 | Shipment | First Tender Date | Not yet built | Date, at the consignee's address, of the first tender for delivery, used to measure on-time service. A tender that the Company could not complete for a cause within its own control is passed over. For a shipment delivered in parts, the date on which the last part was tendered. Blank for joint-line … | date | Yes | Blank until tendered | From SHIPMENT\_EVENT, events X1 that are not voided, using Event Local Date and Time (DE-1122). Leave out an X1 that is followed, before the next X1, by an attempt AH whose reason code has Responsible Party Carrier in code set CS-02 (AI, AL, AF). Take the earliest X1 that remains. For a shipment … | Operations | BT-155, BT-170, DE-1106, DE-1108, DE-1122 | 1.0 | Proposed | 2026-07-01 | Planned column FRTOPS.dbo.SHIPMENT.FRST\_TNDR\_DT. |
| DE-1102 | Shipment Event | Event PRO Number | FRTOPS.dbo.SHIPMENT\_EVENT.PRO\_NBR | PRO Number of the shipment to which the event belongs. | char(9) | No | Valid SHIPMENT.PRO\_NBR |   | Operations |   | 1.0 | Active | 2018-08-18 |   |
| DE-1104 | Shipment Event | Event Sequence | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_SEQ | Order in which events for a shipment were received. | smallint | No | 1 upward | Posting procedures | Operations |   | 1.0 | Active | 2017-03-26 |   |
| DE-1106 | Shipment Event | Event Code | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_CD | Type of shipment event, from the code set on sheet Code Sets. | char(2) | No | Code set CS-01 | Handheld, dock system, EDI 214 | Operations |   | 1.1 | Active | 2026-03-27 |   |
| DE-1108 | Shipment Event | Event Reason Code | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_RSN\_CD | Reason given for the event, from the code set on sheet Code Sets. | char(2) | Yes | Code set CS-02 | Handheld, dock system, EDI 214 | Operations |   | 1.1 | Active | 2018-07-26 |   |
| DE-1110 | Shipment Event | Event Date and Time | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_DTTM | Date and time of the event as the source system sent it. DockHand Mobile events are in UTC. Legacy handheld, dock system and connecting carrier events are in local time. Times from different sources are not comparable until converted. | datetime2(0) | No |   | Source system | Operations | DE-1114, DE-1122 | 1.1 | Proposed | 2026-07-01 |   |
| DE-1112 | Shipment Event | Event Time Code | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_TZ\_CD | Time zone qualifier received on an inbound 214 message. | char(2) | Yes | LT local time | EDI 214, AT707 | Operations |   | 1.2 | Active | 2023-07-19 | Blank on handheld and dock system events. |
| DE-1114 | Shipment Event | Event Source | FRTOPS.dbo.SHIPMENT\_EVENT.SRC\_SYS\_CD | System that supplied the event. | char(3) | No | HHL legacy handheld, DHM DockHand Mobile, TMS dock or OS&amp;D desk, EDI connecting carrier | Posting procedures | Operations |   | 1.0 | Active | 2018-02-03 |   |
| DE-1116 | Shipment Event | Event Pieces | FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_PCS | Number of handling units covered by the event. | smallint | Yes |   | Handheld, EDI 214 | Operations |   | 2.0 | Active | 2018-05-14 |   |
| DE-1118 | Shipment Event | Event Void Flag | FRTOPS.dbo.SHIPMENT\_EVENT.VOID\_FLG | Indicates that the OS&amp;D desk has withdrawn the event as entered in error. | char(1) | Yes | Y or blank | usp\_TMS\_CORRECT\_EVENT | Operations |   | 1.2 | Active | 2025-11-14 |   |
| DE-1120 | Shipment Event | Event Received Date and Time | FRTOPS.dbo.SHIPMENT\_EVENT.RCVD\_DTTM | Date and time the database server in Toledo stored the event. | datetime2(0) | No |   | Server clock | Operations |   | 2.0 | Active | 2024-08-15 |   |
| DE-1122 | Shipment Event | Event Local Date and Time | Not yet built | Date and time of the event in local time at the place where it happened. | datetime2(0) | No |   | Event Date and Time (DE-1110). Where Event Source is DHM, converted from UTC to the Terminal Time Zone (DE-1908) of the destination terminal. Where it is HHL, TMS or EDI, taken as it stands. | Operations | DE-1110, DE-1114, DE-1908 | 1.0 | Proposed | 2026-07-01 | Planned column FRTOPS.dbo.SHIPMENT\_EVENT.EVT\_LCL\_DTTM. The destination terminal's time zone stands in for the consignee's address, which carries no time zone of its own. |
| DE-1202 | Proof of Delivery | POD Received Date | FRTOPS.dbo.POD.POD\_RCVD\_DT | Date on which the delivery receipt image reaches the document server. | date | No |   | Imaging | Claims and OS&amp;D | BT-125 | 2.1 | Active | 2025-02-17 |   |
| DE-1204 | Proof of Delivery | POD Signature Name | FRTOPS.dbo.POD.POD\_SIGN\_NM | Printed name of the person who signs the delivery receipt. | varchar(40) | Yes |   | Handheld or imaging | Claims and OS&amp;D |   | 2.1 | Active | 2025-01-10 |   |
| DE-1206 | Proof of Delivery | POD Image Identifier | FRTOPS.dbo.POD.IMG\_ID | Identifier of the delivery receipt image on the document server. | bigint | No |   | Imaging | Claims and OS&amp;D |   | 1.2 | Active | 2018-08-01 |   |
| DE-1208 | Proof of Delivery | POD Exception Text | FRTOPS.dbo.POD.POD\_EXC\_TXT | Shortage or damage wording written on the delivery receipt by the consignee. | varchar(200) | Yes |   | Imaging | Claims and OS&amp;D |   | 1.0 | Active | 2018-08-25 |   |
| DE-1210 | Proof of Delivery | POD Page Count | FRTOPS.dbo.POD.PG\_CNT | Number of pages in the delivery receipt image. | tinyint | No |   | Imaging | Claims and OS&amp;D |   | 1.2 | Active | 2024-05-01 |   |
| DE-1302 | Claims | Claim Number | FRTOPS.dbo.CLAIM.CLAIM\_NBR | Number the Company assigns to a cargo claim on receipt. | char(8) | No |   | Claims system | Claims and OS&amp;D |   | 1.0 | Active | 2021-03-22 |   |
| DE-1304 | Claims | Claim Type | FRTOPS.dbo.CLAIM.CLAIM\_TYP\_CD | Nature of the loss claimed. | char(1) | No | S shortage, D damage, C concealed damage, N non-delivery | Claims system | Claims and OS&amp;D |   | 1.2 | Active | 2020-09-06 |   |
| DE-1306 | Claims | Claim Received Date | FRTOPS.dbo.CLAIM.RCVD\_DT | Date on which the written claim reaches the Claims Department. | date | No |   | Claims system | Claims and OS&amp;D |   | 1.2 | Active | 2025-11-14 |   |
| DE-1308 | Claims | Claim Amount | FRTOPS.dbo.CLAIM.CLAIM\_AMT | Amount demanded by the claimant, in US dollars. | decimal(11,2) | No |   | Claim form | Claims and OS&amp;D |   | 1.0 | Active | 2022-07-22 |   |
| DE-1310 | Claims | Claim File-By Date | FRTOPS.dbo.CLAIM.FILE\_BY\_DT | Last date on which a written claim on the shipment may be filed: nine months after the Delivery Date. Blank where the shipment has not been delivered. Rules Tariff Item 300. | date | Yes |   | usp\_CLAIM\_OPEN. Delivery Date (DE-1058) plus 9 months. Where there is no Delivery Date the field stays blank and Claims sets the limit from a reasonable time for delivery, under Item 300. | Claims and OS&amp;D | DE-1058, DE-1314 | 2.0 | Proposed | 2026-07-01 | Until rebuilt (due 31 July 2026), counted from DE-1044. No claim is to be declined on this date until it has been checked against the delivery receipt. |
| DE-1312 | Claims | Concealed Damage Notice Date | FRTOPS.dbo.CLAIM.CNCL\_NOTICE\_DT | Last date on which concealed damage may be reported to the Company: five business days after the Delivery Date. Blank where the shipment has not been delivered. Rules Tariff Item 310. | date | Yes |   | usp\_CLAIM\_OPEN. Delivery Date (DE-1058) plus 5 business days, using Business Day Number (DE-2622). | Claims and OS&amp;D | DE-1058, DE-2622 | 3.0 | Proposed | 2026-07-01 | Until rebuilt (due 31 July 2026), counted from DE-1044. |
| DE-1314 | Claims | Claim Status | FRTOPS.dbo.CLAIM.CLAIM\_STAT\_CD | Current status of the claim. | char(2) | No | OP open, DQ declination queue, PD paid, DC declined, WD withdrawn | Claims system. usp\_CLAIM\_OPEN sets DQ when Claim Received Date (DE-1306) is later than Claim File-By Date (DE-1310). DQ is not set while DE-1310 is blank. | Claims and OS&amp;D | DE-1306, DE-1310 | 1.1 | Proposed | 2026-07-01 |   |
| DE-1316 | Claims | Claim Acknowledged Date | FRTOPS.dbo.CLAIM.ACK\_DT | Date on which the Company acknowledges receipt of the claim in writing. | date | Yes | Within 30 days of receipt | Claims system | Claims and OS&amp;D |   | 2.1 | Active | 2025-11-14 |   |
| DE-1318 | Claims | Claim Disposition Date | FRTOPS.dbo.CLAIM.DISP\_DT | Date on which the Company pays, declines or makes a firm offer on the claim. | date | Yes |   | Claims system | Claims and OS&amp;D |   | 2.1 | Active | 2017-02-09 |   |
| DE-1320 | Claims | Claim Paid Amount | FRTOPS.dbo.CLAIM.PAID\_AMT | Amount paid in settlement of the claim, in US dollars. | decimal(11,2) | Yes |   | Accounts payable | Claims and OS&amp;D |   | 2.1 | Active | 2019-02-15 |   |
| DE-1322 | Claims | Salvage Amount | FRTOPS.dbo.CLAIM.SALV\_AMT | Amount recovered by sale of damaged goods, in US dollars. | decimal(11,2) | Yes |   | Salvage desk | Claims and OS&amp;D |   | 1.1 | Active | 2021-04-27 |   |
| DE-1324 | Claims | Overage Report Number | FRTOPS.dbo.CLAIM.OVG\_NBR | Number of the report that records freight found without a matching shipment. | char(8) | Yes |   | OS&amp;D desk | Claims and OS&amp;D |   | 1.1 | Active | 2023-09-16 |   |
| DE-1326 | Claims | Inspection Date | FRTOPS.dbo.CLAIM.INSP\_DT | Date on which damaged goods are inspected. | date | Yes |   | OS&amp;D desk | Claims and OS&amp;D |   | 2.0 | Active | 2022-10-15 |   |

… (140 more rows in the original file)

**Sheet: Code Sets**

| Code Set | Code | Description | Responsible Party |
|---|---|---|---|
| CS-01 | AF | Carrier departed pickup location with shipment |   |
| CS-01 | X4 | Arrived at terminal location |   |
| CS-01 | P1 | Departed terminal location |   |
| CS-01 | X6 | En route to delivery location |   |
| CS-01 | X1 | Arrived at delivery location |   |
| CS-01 | AH | Attempted delivery |   |
| CS-01 | D1 | Completed unloading at delivery location |   |
| CS-01 | CD | Carrier departed delivery location |   |
| CS-01 | S1 | Trailer spotted at consignee's location |   |
| CS-01 | J1 | Delivered to connecting line |   |
| CS-01 | A7 | Refused by consignee |   |
| CS-01 | SD | Shipment delayed |   |
| CS-01 | CA | Shipment cancelled |   |
| CS-02 | NS | Normal status |   |
| CS-02 | AG | Consignee related | Consignee |
| CS-02 | AQ | Recipient unavailable, delivery delayed | Consignee |
| CS-02 | AI | Mechanical breakdown | Carrier |
| CS-02 | AL | Previous stop, route ran late | Carrier |
| CS-02 | AM | Shipper related | Shipper |
| CS-02 | AO | Weather or natural disaster | None |
| CS-02 | AF | Accident | Carrier |
| CS-02 | BG | Other |   |
| CS-03 | IT | In transit |   |
| CS-03 | DL | Delivered |   |
| CS-03 | OH | On hand at terminal |   |
| CS-03 | CA | Cancelled |   |
| CS-04 | CN | Consignee exception | Consignee |
| CS-04 | SH | Shipper exception | Shipper |
| CS-04 | WX | Weather | None |
| CS-05 | DTN | Detention |   |
| CS-05 | STO | Storage |   |
| CS-05 | LFT | Liftgate |   |
| CS-05 | INS | Inside delivery |   |
| CS-05 | RES | Residential |   |
| CS-05 | APT | Appointment |   |
| CS-05 | RDL | Redelivery |   |

**Sheet: Change Log**

| Issue | Effective Date | Entry ID | Entry Name | Old Version | New Version | Change | Authority |
|---|---|---|---|---|---|---|---|
| 4.1 | 2025-06-20 | DE-1020 | Pickup Date | 2.0 | 2.1 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1032 | Appointment Time | 2.0 | 2.1 | Valid values completed | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1036 | Interline Flag | 1.0 | 1.1 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1410 | Liftgate Flag | 2.0 | 2.1 | Wording clarified | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1510 | Interchange Point | 1.1 | 1.2 | Steward changed | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1604 | Invoice Date | 1.0 | 1.1 | Steward changed | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1802 | Customer Number | 1.0 | 1.1 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1810 | Last Ship Date | 2.0 | 2.1 | Steward changed | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-1818 | EDI Enabled Flag | 1.1 | 1.2 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-2008 | Out-Gate Time | 1.1 | 1.2 | Source or derivation updated | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-2210 | In-Service Date | 1.0 | 1.1 | Wording clarified | DGC 2025-04 |
| 4.1 | 2025-06-20 | DE-2418 | Part Number | 1.0 | 1.1 | Source or derivation updated | DGC 2025-04 |
| 4.2 | 2025-11-14 | DE-1014 | Consignee State | 2.0 | 2.1 | Source or derivation updated | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1118 | Event Void Flag | 1.1 | 1.2 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1306 | Claim Received Date | 1.1 | 1.2 | Source or derivation updated | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1316 | Claim Acknowledged Date | 2.0 | 2.1 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1414 | Residential Flag | 1.1 | 1.2 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1418 | Accessorial Approval | 1.0 | 1.1 | Steward changed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1620 | Rebill Flag | 1.1 | 1.2 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1808 | Account Open Date | 1.0 | 1.1 | Source or derivation updated | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1814 | Credit Hold Flag | 1.0 | 1.1 | Steward changed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-1904 | Terminal Name | 1.0 | 1.1 | Steward changed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-2206 | Vehicle Identification Number | 1.0 | 1.1 | Source or derivation updated | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-2618 | Date Key | 2.0 | 2.1 | Valid values completed | DGC 2025-09 |
| 4.2 | 2025-11-14 | DE-2620 | Business Day Flag | 1.0 | 1.1 | Wording clarified | DGC 2025-09 |
| 4.3 | 2026-03-27 | DE-1034 | Appointment Requested By | 2.0 | 2.1 | Valid values completed | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1054 | Hazardous Materials Flag | 1.1 | 1.2 | Valid values completed | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1106 | Event Code | 1.0 | 1.1 | Valid values completed | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1610 | Linehaul Charge | 2.0 | 2.1 | Unit of measure stated | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1614 | Discount Percent | 2.0 | 2.1 | Steward changed | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-1902 | Terminal Code | 2.0 | 2.1 | Source or derivation updated | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-2010 | In-Gate Time | 2.0 | 2.1 | Wording clarified | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-2212 | Sold Date | 1.1 | 1.2 | Wording clarified | DGC 2026-02 |
| 4.3 | 2026-03-27 | DE-2512 | Drive Hours | 1.0 | 1.1 | Wording clarified | DGC 2026-02 |
| 5.0 | 2026-07-01 | BT-050 | Delivered Shipment | 1.0 | 2.0 | Now means freight the consignee has received and signed for. Arrived, refused, held and handed-off shipments are no longer counted as delivered. | DGC 2026-06 |
| 5.0 | 2026-07-01 | BT-055 | Delivery | 1.2 | 2.0 | Circular definition replaced by the Rules Tariff meaning: surrender of the freight, complete when the receipt is signed. Arrival, refusal and hand-off excluded. | DGC 2026-06 |
| 5.0 | 2026-07-01 | BT-060 | Delivery Date | 1.0 | 2.0 | Now the local date on which the consignee received the freight and signed. Rules added for parts, spotted trailers, joint-line and undelivered freight. Was "the date the shipment was delivered". | DGC 2026-06 |
| 5.0 | 2026-07-01 | BT-070 | Detention | 1.0 | 2.0 | Clock now starts at arrival of the vehicle, as Rules Tariff Item 500 requires. Was "counted from delivery". | DGC 2026-06 |
| 5.0 | 2026-07-01 | BT-095 | Interline Shipment | 1.0 | 1.1 | "Delivered to a connecting carrier" reworded as "handed to a connecting carrier", because hand-off is not delivery. Same shipments as before. | DGC 2026-06 |
| 5.0 | 2026-07-01 | BT-100 | In-Transit Shipment | 1.0 | 2.0 | Now lasts until the consignee receives the freight. Refused freight that is held, and joint-line freight with the connecting carrier, are in transit. | DGC 2026-06 |
| 5.0 | 2026-07-01 | BT-110 | On-Time Delivery | 1.1 | 2.0 | Now tested by First Tender Date, as Rules Tariff Item 140 requires. Was tested by the date of delivery. Joint-line and cancelled shipments are not measured. | DGC 2026-06 |
| 5.0 | 2026-07-01 | BT-165 | Transit Time | 1.2 | 2.0 | End point is now the Delivery Date as newly defined. Joint-line shipments are counted to the consignee, not to the hand-off. | DGC 2026-06 |
| 5.0 | 2026-07-01 | BT-170 | First Tender Date | None | 1.0 | New term. Names the date by which service is measured, so that it is no longer taken from Delivery Date. | DGC 2026-06 |
| 5.0 | 2026-07-01 | BT-175 | Interchange Date | None | 1.0 | New term. Names the hand-off date from which connecting carriers are paid, so that it is no longer taken from Delivery Date. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1042 | Shipment Status | 1.0 | 2.0 | DL now means received and signed for, and is set only when Delivery Date is present. DL was also set on arrival, refusal and hand-off. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1044 | Legacy Stop Date and Time | 1.1 | 2.0 | Renamed from Delivery Date and deprecated. Definition now says what the column holds: a mixture of arrival, completion, refusal and hand-off times. Replaced by DE-1058. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1046 | Document Retention Date | 1.0 | 2.0 | Three years now run from Delivery Date as newly defined, and the date is blank until delivery. Was counted from the legacy stop time. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1058 | Delivery Date | None | 1.0 | New element. Holds the Delivery Date in a column of its own, beside the legacy column and not over it. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1060 | First Tender Date | None | 1.0 | New element. Holds the date by which service is measured under Rules Tariff Item 140. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1110 | Event Date and Time | 1.0 | 1.1 | Wording completed: the clock used by each source is now stated. Values unchanged. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1122 | Event Local Date and Time | None | 1.0 | New element. Puts every event on local time, so that no date moves to the next day because of the clock used. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1310 | Claim File-By Date | 1.0 | 2.0 | Nine months now run from Delivery Date as newly defined. Was counted from the legacy stop time, which on joint-line freight is the hand-off. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1312 | Concealed Damage Notice Date | 2.1 | 3.0 | Five business days now run from Delivery Date as newly defined. Was counted from the legacy stop time. Source corrected from claims calendar to usp\_CLAIM\_OPEN. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1314 | Claim Status | 1.0 | 1.1 | Source completed: DQ is set by comparing Claim Received Date with Claim File-By Date. Status meanings unchanged. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1404 | Detention Minutes | 1.0 | 2.0 | Minutes now always start at arrival. They were started from the legacy stop time, which on legacy handhelds is the end of unloading. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1406 | Storage Begin Date | 2.0 | 2.1 | Source changed from the legacy stop time to the refusal event. Meaning unchanged: the day after refusal. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1506 | Interline Settlement Due Date | 1.2 | 1.3 | Source changed from the legacy stop time to Interchange Date. Meaning unchanged: 30 days from the hand-off. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1516 | Interchange Date | None | 1.0 | New element. Keeps the hand-off date for paying connecting carriers when DE-1044 is withdrawn. | DGC 2026-06 |
| 5.0 | 2026-07-01 | DE-1624 | Revenue Status | 1.2 | 2.0 | Complete now requires that the consignee had received the freight by period end. Arrived, refused and handed-off freight is in transit. | DGC 2026-06 |

… (14 more rows in the original file)

**Sheet: May 2026 Restatement**

| May 2026 shipments restated under the proposed definition of Delivery Date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Covers the 4,617 shipments of the seven national accounts with a Due Date from 1 to 31 May 2026, from data as of 5:00 a.m., 10 June 2026. New dates are local dates at the consignee's address. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| On time (Rules Tariff Item 140): First Tender Date is no later than Due Date Applied. Joint-line and cancelled shipments are not measured. Customer agreements with their own measure are not shown here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result: 4,069 of 4,309 shipments measured were on time, 94.4 percent. Not measured: 284 joint-line and 24 cancelled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Delivery dates: 800 shipments move to another date and 34 lose a date because no receipt by the consignee is on record. The other 3,738 recorded dates stand. 45 shipments had no date and still have none. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| PRO Number | Customer Number | Customer Name | Destination Terminal | Joint-Line | Shipment Status | Pickup Date | Due Date | Appointment Date | Appointment Requested By | Due Date Applied | Delivery Date Now Recorded | Delivery Date, New Definition | Days Moved | First Tender Date | On Time Under Rules Tariff |
| 482016386 | 14115 | Cuyahoga Fastener Corporation | CHI | Y | DL | 2026-04-27 | 2026-05-01 |   |   |   | 2026-04-30 | 2026-05-04 | 4 |   | Not measured |
| 482016411 | 12250 | Lakeshore Office Interiors | CLE | N | DL | 2026-04-29 | 2026-05-01 | 2026-05-01 | C | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016448 | 10417 | Buckeye Lakes Hardware Supply | GRR | N | DL | 2026-04-28 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016464 | 10622 | Northfield Paint &amp; Coatings | TOL | N | DL | 2026-04-28 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-02 | 2026-05-01 | -1 | 2026-05-01 | Yes |
| 482016481 | 11038 | Huron Tile Distributors | EVV | Y | DL | 2026-04-28 | 2026-05-01 |   |   |   | 2026-04-29 | 2026-05-01 | 2 |   | Not measured |
| 482016495 | 11894 | Great Miami Appliance Parts | CLE | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016510 | 10417 | Buckeye Lakes Hardware Supply | MKE | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016550 | 10417 | Buckeye Lakes Hardware Supply | CHI | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-02 | 2026-05-01 | -1 | 2026-05-01 | Yes |
| 482016572 | 13307 | Wabash Valley Seed &amp; Supply | FWA | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016598 | 10622 | Northfield Paint &amp; Coatings | CMH | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016644 | 14115 | Cuyahoga Fastener Corporation | CMH | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016662 | 13307 | Wabash Valley Seed &amp; Supply | IND | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016681 | 14115 | Cuyahoga Fastener Corporation | CMH | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016695 | 10417 | Buckeye Lakes Hardware Supply | FWA | N | DL | 2026-04-28 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016706 | 10622 | Northfield Paint &amp; Coatings | CLE | N | DL | 2026-04-28 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016717 | 12250 | Lakeshore Office Interiors | DTW | N | DL | 2026-04-30 | 2026-05-01 | 2026-05-01 | C | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016746 | 10417 | Buckeye Lakes Hardware Supply | TOL | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-02 | 2026-05-01 | -1 | 2026-05-01 | Yes |
| 482016782 | 14115 | Cuyahoga Fastener Corporation | CLE | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016789 | 14115 | Cuyahoga Fastener Corporation | CHI | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016824 | 13307 | Wabash Valley Seed &amp; Supply | TOL | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-02 | 2026-05-01 | -1 | 2026-05-01 | Yes |
| 482016838 | 14115 | Cuyahoga Fastener Corporation | MKE | Y | DL | 2026-04-27 | 2026-05-01 |   |   |   | 2026-04-30 | 2026-05-01 | 1 |   | Not measured |
| 482016877 | 13307 | Wabash Valley Seed &amp; Supply | EVV | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016916 | 14115 | Cuyahoga Fastener Corporation | TOL | N | DL | 2026-04-30 | 2026-05-01 | 2026-05-06 | S | 2026-05-06 | 2026-05-06 | 2026-05-06 | 0 | 2026-05-06 | Yes |
| 482016935 | 10622 | Northfield Paint &amp; Coatings | EVV | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016955 | 10417 | Buckeye Lakes Hardware Supply | TOL | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482016976 | 10417 | Buckeye Lakes Hardware Supply | CHI | Y | DL | 2026-04-27 | 2026-05-01 |   |   |   | 2026-04-30 | 2026-05-01 | 1 |   | Not measured |
| 482016998 | 11038 | Huron Tile Distributors | TOL | N | DL | 2026-04-28 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017006 | 14115 | Cuyahoga Fastener Corporation | CLE | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017043 | 12250 | Lakeshore Office Interiors | CHI | N | DL | 2026-04-30 | 2026-05-01 | 2026-05-01 | S | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017053 | 13307 | Wabash Valley Seed &amp; Supply | CLE | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017067 | 10622 | Northfield Paint &amp; Coatings | DTW | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-02 | 2026-05-01 | -1 | 2026-05-01 | Yes |
| 482017097 | 12250 | Lakeshore Office Interiors | TOL | N | DL | 2026-04-29 | 2026-05-01 | 2026-05-01 | C | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017137 | 10417 | Buckeye Lakes Hardware Supply | TOL | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017179 | 11038 | Huron Tile Distributors | EVV | Y | DL | 2026-04-27 | 2026-05-01 |   |   |   | 2026-04-29 | 2026-05-01 | 2 |   | Not measured |
| 482017189 | 14115 | Cuyahoga Fastener Corporation | CLE | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017221 | 11894 | Great Miami Appliance Parts | CMH | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017230 | 14115 | Cuyahoga Fastener Corporation | DTW | N | DL | 2026-04-28 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-04 | 3 | 2026-05-01 | Yes |
| 482017275 | 11038 | Huron Tile Distributors | CHI | N | DL | 2026-04-29 | 2026-05-01 | 2026-05-01 | S | 2026-05-01 | 2026-05-02 | 2026-05-01 | -1 | 2026-05-01 | Yes |
| 482017316 | 13307 | Wabash Valley Seed &amp; Supply | CMH | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-04 | 2026-05-04 | 0 | 2026-05-04 | No |
| 482017338 | 10417 | Buckeye Lakes Hardware Supply | IND | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017378 | 14115 | Cuyahoga Fastener Corporation | DTW | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017399 | 14115 | Cuyahoga Fastener Corporation | GRR | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-04 | 2026-05-04 | 0 | 2026-05-01 | Yes |
| 482017430 | 11038 | Huron Tile Distributors | TOL | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017471 | 10622 | Northfield Paint &amp; Coatings | CHI | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017514 | 10417 | Buckeye Lakes Hardware Supply | IND | N | OH | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 |   |   | 2026-05-01 | Yes |
| 482017540 | 14115 | Cuyahoga Fastener Corporation | FWA | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017587 | 10417 | Buckeye Lakes Hardware Supply | CMH | N | DL | 2026-04-29 | 2026-05-01 | 2026-05-04 | T | 2026-05-01 | 2026-05-04 | 2026-05-04 | 0 | 2026-05-04 | No |
| 482017628 | 12250 | Lakeshore Office Interiors | CMH | N | DL | 2026-04-29 | 2026-05-01 | 2026-05-01 | S | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017671 | 10417 | Buckeye Lakes Hardware Supply | MKE | N | DL | 2026-04-29 | 2026-05-01 | 2026-05-05 | C | 2026-05-05 | 2026-05-05 | 2026-05-05 | 0 | 2026-05-05 | Yes |
| 482017707 | 14115 | Cuyahoga Fastener Corporation | CHI | N | DL | 2026-04-30 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017738 | 11038 | Huron Tile Distributors | CHI | N | DL | 2026-04-29 | 2026-05-01 | 2026-05-04 | T | 2026-05-01 | 2026-05-04 | 2026-05-04 | 0 | 2026-05-04 | No |
| 482017767 | 14115 | Cuyahoga Fastener Corporation | MKE | N | DL | 2026-04-28 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |
| 482017801 | 13307 | Wabash Valley Seed &amp; Supply | DTW | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-02 | 2026-05-01 | -1 | 2026-05-01 | Yes |
| 482017836 | 10622 | Northfield Paint &amp; Coatings | CLE | N | DL | 2026-04-29 | 2026-05-01 |   |   | 2026-05-01 | 2026-05-01 | 2026-05-01 | 0 | 2026-05-01 | Yes |

… (4,563 more rows and more columns in the original file)
