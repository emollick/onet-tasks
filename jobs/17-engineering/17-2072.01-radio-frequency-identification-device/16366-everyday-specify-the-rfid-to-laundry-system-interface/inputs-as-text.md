# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## How\_Counts\_Get\_Posted\_Today.docx

[Open the file](inputs/How_Counts_Get_Posted_Today.docx) · Word document, 38 KB

#### How counts get posted today

Leilani Ortega, Customer Service and Billing. September 17, 2026. For the RFID project. This covers the three pilot accounts: Black Bayou, Quiver River and Silver Lake.

##### Through the day

| Step                                                       | Who does it now | Where it is keyed              |
|------------------------------------------------------------|-----------------|--------------------------------|
| Soil comes in off the truck, counted by item for each stop | Soil dock       | Soil Entry                     |
| Clean cart packed against its cart ticket, counted by item | Pack-out clerk  | Cart Entry                     |
| Cart goes on the truck                                     | Shipping        | Ship Cart                      |
| Linen pulled for tears, stains or wear, tally sheet        | Mending room    | Linen Adjustments, once a week |
| New linen tagged and put on the shelf                      | Linen stores    | New Linen                      |

##### Rules we bill by

- We invoice clean pieces on carts that shipped. Soil counts are not billed. They go on the monthly loss report, by account and item, so they still have to be right.

- If a cart is counted twice because something was added or fixed, the last count is the one that stands.

- If a cart comes back off the truck, we void the shipment and ship it again when it goes.

- If a few pieces on a cart cannot be identified, the cart still goes. We bill what we can identify. I want the list of the rest by 8:00 the next morning.

- A cart or a soil count with no ticket or stop on it does not get posted until somebody finds out whose it is. We do not guess.

- Other people's things turn up in soil: another laundry's linen, a patient's shirt. They are not counted to anyone. Wanda's crew sets them aside and sends them back. I do not need a list.

##### Not tagged

Washcloths, hand towels, bibs, bar mops, mops, crib sheets, cubicle curtains, lab coats and the surgical items have no tags and will not be getting any. The pack-out clerk keys them on Cart Entry from the ticket, and the soil dock does not count them. That stays as it is.

##### Times that matter

- Trucks: route 02 leaves at 12:45, route 05 at 14:00. The last cart normally comes off the pack-out line 35 to 40 minutes before.

- The delivery manifest prints from PlantLedger 20 minutes before the truck leaves. It lists every cart on the route that is packed or shipped. A cart that has not posted is not on it.

- Routes are closed half an hour after the truck leaves. I can reopen one if I have to.

- Invoices run Friday at 10:00 for the week through Thursday.

##### Who to go to

| For                                                                   | Person                        | E-mail                        |
|-----------------------------------------------------------------------|-------------------------------|-------------------------------|
| Soil dock: which stop, strange items                                  | Wanda Carroll, soil dock lead | wcarroll@boguephalialinen.com |
| Pack-out and shipping: tickets, carts                                 | Curtis Marquez, plant manager | cmarquez@boguephalialinen.com |
| Item codes, customers, tickets in PlantLedger, anything on an invoice | Leilani Ortega                | lortega@boguephalialinen.com  |
| Mending room and linen stores: retired linen, new linen, tags         | Tuan Mendez, linen stores     | tmendez@boguephalialinen.com  |
| Servers, folders, ReadBridge and PlantLedger admin                    | Nicholas Palmer, systems      | npalmer@boguephalialinen.com  |

## PlantLedger\_7.4\_Transaction\_Import.pdf

[Open the file](inputs/PlantLedger_7.4_Transaction_Import.pdf) · PDF, 12 KB

```
--- page 1 of 4 ---
Corvane Software   PL-74-TXI rev C
Page 1
PlantLedger 7.4 Transaction Import
Interface reference for customers and partners. Document PL-74-TXI, revision C, March 2026. Corvane Software.
1. Ways into PlantLedger
Method
Availability
Notes
Transaction Import
Included with every 7.4 site
Comma-separated files picked up from a folder. Covers the
transaction types in section 4.
PlantLedger Connect (REST)
Separately licensed module
Same transaction types, one call per transaction.
Entry screens
Included
Cart Entry, Soil Entry, Ship Cart, Linen Adjustments, New
Linen.
Writing straight to the PlantLedger database is not supported and voids the support agreement.
PlantLedger keeps quantities by item. It has no field for individual piece numbers or tag numbers, and no
transaction for shelf counts at customer sites.
2. Folders and files
Folder
Use
\\BPL-APP01\PLIMPORT\IN
Live company. Files waiting to be read.
\\BPL-APP01\PLIMPORT\ACK
Live company. One acknowledgement file for each file read.
\\BPL-APP01\PLIMPORT\DONE
Files already read. Kept 90 days.
\\BPL-APP01\PLIMPORT_TEST\IN, \ACK, \DONE
Same, for the test company.
• File name: PLTX_source_nnnnnn.csv, where source is the source code and nnnnnn is the file number, zero
filled. Example: PLTX_RFID_000123.csv.
• File numbers start at 000001 for each source and company and go up by one. A gap raises a warning to the
system administrator but the file is still read.
• Write the file with the extension .tmp and rename it to .csv when it is complete. Only .csv files are read.
• The IN folder is read every 5 minutes, in file name order. The interval is fixed.
• Import stops from 23:30 to 00:20 each night for day-end. Files left in IN during that time are read when it restarts.
• Plain ASCII, comma separated, CR/LF line ends, no quotation marks, no column heading line. Commas may not
appear inside a field. An empty field is two commas together.
• Limit 5,000 TXN records in one file.
3. File structure
One HDR record, then TXN records, then one TRL record.
Record
Field
Content
HDR
1
HDR
2
Company code: BPL live, BPT test
3
Source code: RFID, SCALE, EDI
4
File number, 6 digits, same as in the file name
5
Date and time created, MM/DD/YYYY HH:MM, plant local
6
Layout version: 74

--- page 2 of 4 ---
Corvane Software   PL-74-TXI rev C
Page 2
Record
Field
Content
TRL
1
TRL
2
Number of TXN records
3
Sum of the QTY field over all TXN records, with sign; empty counts as zero
TXN record, 18 fields
No.
Field
Format
Content
1
REC
C3
TXN
2
SEQ
N5
1, 2, 3 ... through the file
3
EXT_REF
C16
The sending system's own reference for the transaction. Must never be reused for a
different transaction.
4
LINE_NO
N3
1, 2, 3 ... within one EXT_REF
5
TX_TYPE
C2
See section 4
6
ACTION
C1
A add, R replace (CP only)
7
TX_DATE
MM/DD/YYYY
Plant local date the work was finished. Sets the posting date.
8
TX_TIME
HH:MM
24-hour, plant local
9
WORK_CTR
C5
Must be on the work center list
10
CUST_NO
C6
With leading zeros
11
TICKET_NO
C7
Cart ticket number, with leading zeros, without the T that is printed in the barcode
12
CART_NO
C5
C followed by the painted cart number, zero filled to four digits
13
ITEM_CD
C8
Must be on the item list and active
14
QTY
N6
Whole number, in the item's unit. Minus sign for a reduction.
15
REASON
C2
AJ only. See section 4.
16
PO_NO
C8
As on the purchase order, with the hyphen
17
WT_LBS
N7.1
Pounds
18
USER_ID
C8
Interface user for the source: RFIDSVC, SCALESVC, EDISVC
4. Transaction types
Type
Meaning
Effect
SR
Soil received
Adds to the customer's soil count for the day. Item and quantity from a counting source, or
weight alone from a scale. The two are kept side by side.
CP
Cart packed
Creates the cart with its item lines, status PACKED. This is the count that goes on the
invoice once the cart ships.
CS
Cart shipped
Moves a PACKED cart to SHIPPED. The route comes from the cart ticket.
CV
Cart ship void
Moves a SHIPPED cart back to PACKED. Allowed until the route is closed.
AJ
Linen adjustment
Changes the in-service quantity of an item. Negative to take linen out.
IJ
New linen in service
Adds to the in-service quantity and matches the purchase order.
Fields by type. R = required, O = optional, blank = leave empty. REC, SEQ, EXT_REF, LINE_NO, TX_TYPE,
ACTION, TX_DATE, TX_TIME, WORK_CTR and USER_ID are required on every record.
Field
SR
CP
CS
CV
AJ
IJ
CUST_NO
R
O *
TICKET_NO
R

--- page 3 of 4 ---
Corvane Software   PL-74-TXI rev C
Page 3
Field
SR
CP
CS
CV
AJ
IJ
CART_NO
R
R
R
ITEM_CD
R **
R
R
R
QTY
R **
R
R
R
REASON
R
PO_NO
R
WT_LBS
R **
* If sent it must agree with the ticket. If left empty it is taken from the ticket.
** ITEM_CD and QTY together, or WT_LBS alone.
AJ reasons: 31 torn or damaged; 32 permanent stain; 33 worn out; 34 lost at customer; 35 found; 39 other.
5. How records are processed
• Records with the same EXT_REF, next to each other in the file, are one transaction. It posts whole or not at all.
One rejected transaction does not stop the rest of the file.
• Transactions post in SEQ order. The same cart may appear more than once in a file.
• A CS needs the cart to be PACKED already, by an earlier file or earlier in the same file.
• CP with ACTION A is rejected if the ticket and cart already have imported lines. CP with ACTION R removes the
imported lines and puts the new ones in. If there are none to remove, R works the same as A. A shipped cart
has to be voided (CV) before it can be replaced.
• Lines typed on the Cart Entry screen sit beside imported lines and are not touched by A or R. They can be
added to a cart until its route is closed.
• An EXT_REF that has already posted is not posted again. It comes back with status D. An EXT_REF that was
rejected may be sent again after the cause is fixed.
• A wrong HDR or TRL rejects the whole file.
6. Acknowledgement file
Within a minute of reading PLTX_RFID_nnnnnn.csv, PlantLedger writes PLTX_RFID_nnnnnn.ack to the ACK
folder: one line for the file and one for each transaction.
FILE,000123,ACCEPTED
EXT_REF,STATUS,CODE,TEXT
STATUS   P posted    D already posted, ignored    R rejected
Code
Meaning
E02
Header or trailer wrong, or counts do not agree (whole file)
E05
Required field empty, or a field that should be empty is filled
E06
Format or length wrong
E11
Customer not found or inactive
E12
Ticket not found, or ticket already closed
E13
Work center not found
E14
Item not found or inactive
E21
Cart already has imported lines (ACTION A)
E22
Cart is not PACKED (CS), not SHIPPED (CV), or is SHIPPED (CP)
E23
Route closed

--- page 4 of 4 ---
Corvane Software   PL-74-TXI rev C
Page 4
Code
Meaning
E31
Reason missing or not valid
E32
Purchase order not found, or item not on it
7. Scheduled extracts
PlantLedger can write its item, customer, route stop and work center lists as CSV files to
\\BPL-APP01\PLEXTRACT on a schedule, as often as hourly. Column names are the same as in the on-demand
Excel extract. Set up under Admin, Extracts. No license needed.
8. Example
A scale file with two soil weights:
HDR,BPL,SCALE,004417,03/02/2026 17:05,74
TXN,1,SC0090211,1,SR,A,03/02/2026,16:52,SOIL1,004180,,,,,,,412.5,SCALESVC
TXN,2,SC0090212,1,SR,A,03/02/2026,16:58,SOIL1,004157,,,,,,,188.0,SCALESVC
TRL,2,0
```

## PlantLedger\_Master\_Extract\_2026-09-18.xlsx

[Open the file](inputs/PlantLedger_Master_Extract_2026-09-18.xlsx) · Excel workbook, 11 KB

**Sheet: Items**

| ITEM\_CD | DESCRIPTION | GROUP | UNIT | PIECE\_WT\_LB | RFID\_TAGGED | STATUS | REPLACED\_BY | STD\_PRICE |
|---|---|---|---|---|---|---|---|---|
| BARMOP | Bar mop, terry | Food service | EA | 0.14 | N | A |   | 0.12 |
| BATHBLK | Bath blanket, cotton 70x90 | Flatwork | EA | 2.1 | Y | A |   | 0.74 |
| BIBTERR | Adult bib, terry | Long-term care | EA | 0.31 | N | A |   | 0.21 |
| CURTCUB | Cubicle curtain | Specialty | EA | 4.6 | N | A |   | 4.85 |
| GOWNISO | Isolation gown, reusable | Apparel | EA | 0.55 | Y | A |   | 0.68 |
| GOWNIV | Patient gown, IV snap sleeve | Apparel | EA | 0.72 | Y | A |   | 0.58 |
| GOWNPT | Patient gown, standard | Apparel | EA | 0.66 | Y | A |   | 0.52 |
| GOWNXL | Patient gown, 3XL | Apparel | EA | 0.98 | Y | A |   | 0.69 |
| GWNIVS | Patient gown, IV (old style) | Apparel | EA | 0.72 | Y | I | GOWNIV | 0.54 |
| LABCOAT | Lab coat | Apparel | EA | 1.25 | N | A |   | 1.1 |
| MOPDUST | Dust mop head 24 in | Floor care | EA | 0.6 | N | A |   | 0.62 |
| MOPFLAT | Microfiber flat mop | Floor care | EA | 0.2 | N | A |   | 0.38 |
| PILCASE | Pillowcase | Flatwork | EA | 0.26 | Y | A |   | 0.19 |
| SCRBPNT | Scrub pant | Apparel | EA | 0.64 | Y | A |   | 0.61 |
| SCRBTOP | Scrub top | Apparel | EA | 0.48 | Y | A |   | 0.57 |
| SHTCRIB | Crib sheet | Flatwork | EA | 0.45 | N | A |   | 0.33 |
| SHTDRAW | Draw sheet | Flatwork | EA | 0.71 | Y | A |   | 0.36 |
| SHTFIT | Fitted sheet, knit | Flatwork | EA | 1.15 | Y | A |   | 0.59 |
| SHTFLAT | Flat sheet T180 | Flatwork | EA | 1.38 | Y | A |   | 0.55 |
| SPREAD | Thermal spread | Flatwork | EA | 2.35 | Y | A |   | 0.88 |
| SURGTWL | Surgical towel, blue | Surgical | EA | 0.13 | N | A |   | 0.17 |
| SURGWRP | Surgical wrapper 54 in | Surgical | EA | 1.4 | N | A |   | 1.15 |
| TWLBATH | Bath towel 22x44 | Terry | EA | 0.5 | Y | A |   | 0.34 |
| TWLHAND | Hand towel 16x27 | Terry | EA | 0.22 | N | A |   | 0.18 |
| UNDPAD | Underpad, reusable 34x36 | Long-term care | EA | 0.95 | Y | A |   | 0.62 |
| WSHCLTH | Washcloth 12x12 | Terry | EA | 0.07 | N | A |   | 0.08 |

**Sheet: Customers**

| CUST\_NO | NAME | CITY | TERMS | BILL\_BASIS | STATUS |
|---|---|---|---|---|---|
| 004101 | Arcola Family Clinic | Arcola | NET30 | CLEAN LB | A |
| 004104 | Bayou Bend Nursing Home | Hollandale | NET30 | CLEAN PCS | A |
| 004108 | Belzoni Street Dialysis Center | Indianola | NET30 | CLEAN LB | A |
| 004112 | Big Sunflower Hospice | Sunflower | NET30 | CLEAN LB | A |
| 004120 | Black Bayou Regional Medical Center | Greenville | NET30 | CLEAN PCS | A |
| 004121 | Black Bayou Surgery Center | Greenville | NET30 | CLEAN LB | A |
| 004126 | Cypress Brake Assisted Living | Cleveland | NET30 | CLEAN LB | A |
| 004129 | Fish Lake Physical Therapy | Leland | NET30 | CLEAN LB | A |
| 004135 | Quiver River Community Hospital | Ruleville | NET30 | CLEAN PCS | A |
| 004139 | Magnolia Row Retirement | Cleveland | NET30 | CLEAN LB | A |
| 004144 | Mound Landing Clinic | Rosedale | NET30 | CLEAN LB | I |
| 004150 | Porter Bayou Rural Health | Shaw | NET30 | CLEAN LB | A |
| 004157 | Roundaway Nursing Center | Drew | NET30 | CLEAN PCS | A |
| 004162 | Silver Lake Care &amp; Rehab | Indianola | NET30 | CLEAN PCS | A |
| 004168 | Stoneville Occupational Health | Leland | NET30 | CLEAN LB | A |
| 004171 | Tchula Road Family Medicine | Belzoni | NET30 | CLEAN LB | A |
| 004175 | Williams Bayou Dental Group | Greenville | NET30 | CLEAN LB | A |
| 004180 | Yazoo Pass Community Hospital | Clarksdale | NET30 | CLEAN PCS | A |

**Sheet: Route\_Stops**

| ROUTE | STOP | BARCODE | CUST\_NO | NAME | DEPARTS | STATUS |
|---|---|---|---|---|---|---|
| 01 | 01 | R01-01 | 004175 | Williams Bayou Dental Group | 06:15 | A |
| 01 | 02 | R01-02 | 004101 | Arcola Family Clinic | 06:15 | A |
| 01 | 03 | R01-03 | 004104 | Bayou Bend Nursing Home | 06:15 | A |
| 02 | 01 | R02-01 | 004120 | Black Bayou Regional Medical Center | 12:45 | A |
| 02 | 02 | R02-02 | 004121 | Black Bayou Surgery Center | 12:45 | A |
| 02 | 03 | R02-03 | 004129 | Fish Lake Physical Therapy | 12:45 | A |
| 02 | 04 | R02-04 | 004168 | Stoneville Occupational Health | 12:45 | A |
| 03 | 01 | R03-01 | 004126 | Cypress Brake Assisted Living | 06:45 | A |
| 03 | 02 | R03-02 | 004139 | Magnolia Row Retirement | 06:45 | A |
| 03 | 03 | R03-03 | 004150 | Porter Bayou Rural Health | 06:45 | A |
| 03 | 04 | R03-04 | 004144 | Mound Landing Clinic | 06:45 | I |
| 04 | 01 | R04-01 | 004180 | Yazoo Pass Community Hospital | 05:30 | A |
| 05 | 01 | R05-01 | 004157 | Roundaway Nursing Center | 14:00 | A |
| 05 | 02 | R05-02 | 004135 | Quiver River Community Hospital | 14:00 | A |
| 05 | 03 | R05-03 | 004112 | Big Sunflower Hospice | 14:00 | A |
| 05 | 04 | R05-04 | 004162 | Silver Lake Care &amp; Rehab | 14:00 | A |
| 05 | 05 | R05-05 | 004108 | Belzoni Street Dialysis Center | 14:00 | A |
| 05 | 06 | R05-06 | 004171 | Tchula Road Family Medicine | 14:00 | A |

**Sheet: Work\_Centers**

| WORK\_CTR | DESCRIPTION |
|---|---|
| DOCK1 | Shipping door 1 |
| DOCK2 | Shipping door 2 |
| LINRM | Linen stores |
| PACK1 | Pack-out, old line |
| PACK2 | Surgical pack room |
| PACK3 | Pack-out, RFID line |
| SEWRM | Mending room |
| SOIL1 | Soil receiving dock |
| WASH1 | Tunnel washer |
| WASH2 | Washer-extractors |

## ReadBridge\_3.2\_Events\_and\_Export.pdf

[Open the file](inputs/ReadBridge_3.2_Events_and_Export.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Tallis RFID   ReadBridge 3.2 Configuration Guide, ch. 6-7
Page 1
ReadBridge 3.2: Events and Export
Configuration guide, chapters 6 and 7. Tallis RFID, April 2026.
6.1 What ReadBridge keeps
ReadBridge stores every event with its full tag list for 24 months. Each piece can be looked up by EPC in the
Console, with every place it was read. Nothing has to leave ReadBridge for that history to be kept.
6.2 Event record
All event types share one record. Fields that do not apply are null.
Field
Type
Meaning
eventNo
integer
Number given when the event closes. Always goes up, unique on the server,
never reused. Up to 9 digits.
eventId
UUID, 36 characters
Same event, global identifier.
eventType
text
See 6.3.
readPoint
text
Read point ID from the site setup.
openedAt, closedAt
ISO 8601, UTC
First read, and end of the session or pass.
operator
text
Badge, if one was scanned.
contextRef
text
Whatever was scanned or picked to start the session: ticket, stop, purchase
order. Null if the operator started without scanning.
direction
IN or OUT
Portals only. OUT is toward the truck.
cartEpc
hex
The cart tag, where the event has one cart. ReadBridge picks the cart that moved
through.
supersedes
integer
Cart sessions only. If the same cart went through the same tunnel in the last 12
hours and was not emptied since, the eventNo of the session before.
tags[ ]
list
One row for each EPC on each antenna that read it: epc (24 hex digits), ant,
reads, rssi. A piece seen by three antennas has three rows. The cart tag is in the
list too. Some event types add fields, such as reason.
6.3 Event types
eventType
Sent when
soil.session.closed
A soil tunnel session ends
pack.session.closed
A clean cart has gone through a pack-out tunnel
portal.pass
A tagged cart has gone through a door
piece.commissioned
A tagging bench session ends
piece.retired
A handheld retire session ends. Each tag row has a reason.
inventory.count
A shelf reader finishes a scheduled count
system.heartbeat
Every two hours, to show the server is up
Tunnel sessions are shielded and their tag lists are suitable for counting. Portal passes are suitable for showing that
a cart moved; the linen list on a portal pass is partial and can include pieces from other carts close by.

--- page 2 of 3 ---
Tallis RFID   ReadBridge 3.2 Configuration Guide, ch. 6-7
Page 2
7.1 Ways out of ReadBridge
Output
What it does
Export job to a folder
Writes text files to a local or network folder, from a template, with the functions in 7.3. Included.
Webhook
Posts the raw JSON event to a URL. No templates; the receiving side does all conversion.
Included.
SQL view
Read-only view of events and tags, for reporting tools. Included.
7.2 Export jobs
• A job has a header template, one or more record templates and a trailer template. Each record template has a
filter (WHERE), an optional grouping (GROUP BY) and a field list. A group gives one record.
• Records are written in eventNo order, then in group order within the event.
• File name and record templates are free text with expressions in braces. Field separator, line end and character
set are set on the job.
• A job can write to a temporary extension and rename when finished.
• Run setting: on each event, every n minutes (1 to 60), or daily at a set time. A run with no records writes no file.
• HOLD WHEN <condition> keeps an event out of the file and puts it in the Console exception queue, under a
reason and a named group. Someone in the group can fill in a missing contextRef and release it, or close it. A
released event keeps its eventNo and goes out with the next run.
• NOTE WHEN <condition> lets the event go and lists the tags or event on the exception report. The report can be
e-mailed on a schedule.
7.3 Functions
Function
Result
LOCALTIME(ts, zone, format)
UTC time converted to a named zone, e.g. America/New_York, daylight
saving included
EPC_FIELD(epc, part)
Part of a GS1 tag: scheme, companyPrefix, assetType, itemRef, serial. Null if
the tag is not GS1 coded.
LOOKUP(table, key, column)
Value from a lookup table, or null
COALESCE(a, b, ...)
First value that is not null
CASE WHEN ... THEN ... ELSE ... END
Choice
COUNT_DISTINCT(x)
Number of different values in the group
ROWNO( ), LINENO( )
Record number in the file; record number within the event
FILESEQ(n), FILECOUNT( ), FILESUM(field)
Next file number, n digits; records written; sum over the file
SUBSTR, PAD, CONCAT, NEG, ROUND
As the names say. NEG changes the sign.
NOW( )
Time of the run, UTC
7.4 Lookup tables
Up to 50 tables of 250,000 rows. A table is loaded from a CSV file, by hand or on a schedule as often as every 15
minutes. The first line holds the column names. Empty cells are read as null. If a scheduled load fails, the last good
table stays in use and the administrator is told.

--- page 3 of 3 ---
Tallis RFID   ReadBridge 3.2 Configuration Guide, ch. 6-7
Page 3
7.5 Acknowledgements
An ack listener watches a folder and reads one line per event. You give it the column with the event reference, the
prefix to strip, if any, and which status values mean confirmed and which mean failed. Confirmed events are marked
so. Failed events go to the exception queue with the code and text from the line. Resend sends a failed or
unanswered event again, in a new file, under the same eventNo. Events with no answer after a set time (5 to 240
minutes) can be resent automatically or put in the queue.
7.6 Example
Record template from another site, a daily count of garments by wearer:
WHERE eventType = "garment.sorted"
GROUP BY eventNo, LOOKUP(wearers, tags.epc, WEARER_NO)
{LOCALTIME(closedAt,"America/New_York","YYYYMMDD")}|{LOOKUP(wearers,tags.epc,WEARER_NO)}|{COUNT_DISTINCT(tags.epc)}
```

## Read\_Points\_Leland.xlsx

[Open the file](inputs/Read_Points_Leland.xlsx) · Excel workbook, 8 KB

**Sheet: Read points**

| Read points - Leland plant and pilot site |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| As installed, updated 09/11/2026 (N. Palmer) |   |   |   |   |   |   |   |
| Read point ID | Where it is | Hardware | Antennas | Event type sent | What passes through | What gets scanned / picked first | Notes |
| LEL-RP01 | Soil dock, receiving tunnel | Fixed reader, shielded tunnel | 6 | soil.session.closed | Soiled linen in bags, one stop at a time | Stop barcode from the route sheet (e.g. R02-01) | A big stop can be two or three sessions. They add up, they are not re-runs. |
| LEL-RP02 | Clean side, end of pack-out line | Fixed reader, shielded tunnel | 8 | pack.session.closed | Finished clean carts, one at a time | Cart ticket barcode (T + ticket no.) | Amber light = operator can push the cart through again. |
| LEL-RP03 | Shipping, door 1 | Fixed reader, portal, direction sensing | 4 | portal.pass | Loaded carts going to the truck | Nothing | Open portal. Picks up some linen from carts staged nearby and misses some in the middle of the cart. |
| LEL-RP04 | Shipping, door 2 | Fixed reader, portal, direction sensing | 4 | portal.pass | Loaded carts going to the truck | Nothing | Same as door 1. Empties and soil come back in at the soil dock, so an IN read here is a cart pulled back off the truck. |
| LEL-RP05 | Linen stores, tagging bench | Desktop reader/encoder | 1 | piece.commissioned | New linen being tagged and put in service | Purchase order number | One session per PO box lot. |
| LEL-RP06 | Black Bayou RMC, linen room 1 (customer site) | Overhead reader | 4 | inventory.count | Whatever is on the shelves | Nothing (fixed reference) | Shelf count every morning at 5:30. Used for par-level talks with the customer. |
| LEL-HH01 | Mending room | Handheld | 1 | piece.retired | Pieces taken out of service | Reason, picked for each piece | See Pick lists tab. |

**Sheet: Pick lists**

| Handheld LEL-HH01 - retire reasons |   |
|---|---|
| Value stored on each tag row of the event |   |
| Value | Shown on screen as |
| TORN | Torn / ripped |
| STAINED | Stain will not come out |
| WORN | Worn out - end of life |

**Sheet: Pilot scope**

| What the pilot covers |   |
|---|---|
| Item | Detail |
| Accounts | Black Bayou Regional Medical Center, Quiver River Community Hospital, Silver Lake Care &amp; Rehab |
| Linen | All tagged linen in the plant belongs to the pilot accounts' pool |
| Carts | Tagged carts 101-140 (bulk) and 201-215 (exchange). Used for pilot accounts only. Other carts are not tagged and are not seen at the doors. |
| Pack-out | Only pilot carts run through LEL-RP02. Other accounts still pack on the old line. |
| Surgical pack room | No reader. Surgical carts stay as they are. |
| Soil floor scale | Feeds weights to PlantLedger through its own connection. Not wired to ReadBridge. |

## Tag\_Registry.xlsx

[Open the file](inputs/Tag_Registry.xlsx) · Excel workbook, 33 KB

**Sheet: Asset types**

| GRAI-96 tags - asset types we use |   |   |   |   |
|---|---|---|---|---|
| Our GS1 company prefix is 0860331. New linen since March 2023 and all pilot carts are encoded GRAI-96. |   |   |   |   |
| Cart serial number = cart number painted on the cart. Linen serials run on within each asset type. |   |   |   |   |
| Asset type | GRAI (no serial) | What it is | PlantLedger ITEM\_CD | In use since |
| 10110 | 00860331101100 | Bath blanket | BATHBLK | 03/2023 |
| 10120 | 00860331101209 | Flat sheet T180 | SHTFLAT | 03/2023 |
| 10130 | 00860331101308 | Fitted sheet, knit | SHTFIT | 03/2023 |
| 10140 | 00860331101407 | Draw sheet | SHTDRAW | 05/2023 |
| 10150 | 00860331101506 | Pillowcase | PILCASE | 01/2025 |
| 10210 | 00860331102107 | Patient gown, standard | GOWNPT | 03/2023 |
| 10215 | 00860331102152 | Patient gown, 3XL | GOWNXL | 08/2023 |
| 10220 | 00860331102206 | Patient gown, IV snap | GOWNIV | 08/2023 |
| 10230 | 00860331102305 | Isolation gown | GOWNISO | 02/2024 |
| 10310 | 00860331103104 | Thermal spread, white | SPREAD | 05/2023 |
| 10311 | 00860331103111 | Thermal spread, blue | SPREAD | 04/2025 |
| 10410 | 00860331104101 | Bath towel | TWLBATH | 01/2025 |
| 10510 | 00860331105108 | Underpad | UNDPAD | 02/2024 |
| 10610 | 00860331106105 | Scrub top | SCRBTOP | 06/2024 |
| 10620 | 00860331106204 | Scrub pant | SCRBPNT | 06/2024 |
| 90010 | 00860331900109 | Bulk cart (101-140) |   | 06/2026 |
| 90020 | 00860331900208 | Exchange cart (201-215) |   | 06/2026 |

**Sheet: Older tags**

| Tags bought before March 2023 |   |   |   |
|---|---|---|---|
| Supplier numbering, kept as it came. Nothing in the number tells you the item; this list is the only link. |   |   |   |
| EPC | ITEM\_CD | Batch | Registered |
| AD72140058532EDFC5771580 | BATHBLK | TX-2106 | 2021-06-14 |
| AD72140058473DC937EC85A3 | SHTFIT | TX-2106 | 2021-06-14 |
| AD721400582961227EC1426B | GWNIVS | TX-2106 | 2021-06-14 |
| AD7214005814289C63C7049B | GWNIVS | TX-2106 | 2021-06-14 |
| AD72140058E542E2A87BF9D8 | SHTFLAT | TX-2106 | 2021-06-14 |
| AD72140058AEFD65ABFCDC3D | SPREAD | TX-2106 | 2021-06-14 |
| AD7214005890E44ED26A477C | BATHBLK | TX-2106 | 2021-06-14 |
| AD72140058AB53D12A753680 | GWNIVS | TX-2106 | 2021-06-14 |
| AD72140058C940934AA4ED0E | BATHBLK | TX-2106 | 2021-06-14 |
| AD72140058103E77FE76B263 | SPREAD | TX-2106 | 2021-06-14 |
| AD72140058E35C78A3D360C3 | SHTFLAT | TX-2106 | 2021-06-14 |
| AD721400584391ED90AFD6B0 | GOWNPT | TX-2106 | 2021-06-14 |
| AD721400588F283E71C830ED | GWNIVS | TX-2106 | 2021-06-14 |
| AD721400588B85B25C2167E7 | BATHBLK | TX-2106 | 2021-06-14 |
| AD721400584B6E08506D0607 | BATHBLK | TX-2106 | 2021-06-14 |
| AD72140058679BEA046071BB | SHTFLAT | TX-2106 | 2021-06-14 |
| AD72140058836F26AE3EAE74 | SHTFLAT | TX-2106 | 2021-06-14 |
| AD72140058172879A88D1111 | SHTFIT | TX-2106 | 2021-06-14 |
| AD721400588A4460E6677947 | SHTFIT | TX-2106 | 2021-06-14 |
| AD721400587C94729DACD2F1 | GOWNPT | TX-2106 | 2021-06-14 |
| AD72140058FEA69B957173B9 | GOWNPT | TX-2106 | 2021-06-14 |
| AD72140058ADD8FA4A9AAB66 | SHTFLAT | TX-2106 | 2021-06-14 |
| AD721400588601D62F1024E8 | GWNIVS | TX-2106 | 2021-06-14 |
| AD72140058320682F1804853 | BATHBLK | TX-2106 | 2021-06-14 |
| AD721400581877218321E936 | BATHBLK | TX-2106 | 2021-06-14 |
| AD72140058537F98701B8F76 | SHTFLAT | TX-2106 | 2021-06-14 |
| AD72140058D1BB59E5D13490 | SPREAD | TX-2106 | 2021-06-14 |
| AD72140058295CD6A47FD6E9 | SHTFIT | TX-2106 | 2021-06-14 |
| AD72140058CA45155D525F0D | GOWNPT | TX-2106 | 2021-06-14 |
| AD721400580C48983C3ADEFF | SHTFLAT | TX-2106 | 2021-06-14 |
| AD7214005866E0C6F4304698 | GWNIVS | TX-2106 | 2021-06-14 |
| AD72140058A62B6C3B8ABE77 | SHTFLAT | TX-2106 | 2021-06-14 |
| AD72140058040D94F5F7B8F7 | BATHBLK | TX-2106 | 2021-06-14 |
| AD72140058BC49D5E5038D57 | BATHBLK | TX-2106 | 2021-06-14 |
| AD72140058C0F9BEDFD36056 | SHTFLAT | TX-2106 | 2021-06-14 |
| AD72140058D660738AEAD174 | SHTFIT | TX-2106 | 2021-06-14 |
| AD721400589E1E770B2AD754 | GOWNPT | TX-2106 | 2021-06-14 |
| AD7214005889830FDE35C067 | SHTFIT | TX-2106 | 2021-06-14 |
| AD721400583D274A83D8DB09 | GOWNPT | TX-2106 | 2021-06-14 |
| AD7214005880AE3AEF56978A | GOWNPT | TX-2106 | 2021-06-14 |
| AD7214005894299E035024D6 | GOWNPT | TX-2106 | 2021-06-14 |
| AD721400585D58DAADEE6704 | BATHBLK | TX-2106 | 2021-06-14 |
| AD721400582E2FE7A8D3EE55 | BATHBLK | TX-2106 | 2021-06-14 |
| AD721400581F27859E24B3DB | GOWNPT | TX-2106 | 2021-06-14 |
| AD72140058B898A35FFA6DE5 | GOWNPT | TX-2106 | 2021-06-14 |
| AD721400589E3C57C1933B4E | SHTFIT | TX-2106 | 2021-06-14 |
| AD72140058BC8ED8321FEE2E | GOWNPT | TX-2106 | 2021-06-14 |
| AD72140058F2442BDAA329AF | SHTFLAT | TX-2106 | 2021-06-14 |
| AD721400586F5964740D146F | GOWNPT | TX-2106 | 2021-06-14 |
| AD72140058C6DFA3B5DBD4B9 | BATHBLK | TX-2106 | 2021-06-14 |
| AD721400581729E6738B7D3C | SHTFIT | TX-2106 | 2021-06-14 |
| AD72140058E713A794CB9C06 | SHTFLAT | TX-2106 | 2021-06-14 |
| AD72140058ECABAB96393904 | GOWNPT | TX-2106 | 2021-06-14 |
| AD7214005867EA0857E56083 | GOWNPT | TX-2106 | 2021-06-14 |
| AD721400584429B930F8FECB | SHTFLAT | TX-2106 | 2021-06-14 |
| AD7214005841045B99639075 | SHTFLAT | TX-2106 | 2021-06-14 |
| AD72140058ABA9742FA5A7E2 | SHTFLAT | TX-2106 | 2021-06-14 |

… (903 more rows in the original file)

## pilot\_events\_2026-09-14.jsonl

[Open the file](inputs/pilot_events_2026-09-14.jsonl) · JSON data, 525 KB

```
{"eventNo": 118204, "eventId": "e027acae-1fe1-4365-be3e-f0625a6bb2ab", "eventType": "system.heartbeat", "readPoint": "LEL-SRV", "openedAt": "2026-09-14T05:00:00Z", "closedAt": "2026-09-14T05:00:00Z", "operator": null, "contextRef": null, "direction": null, "cartEpc": null, "supersedes": null, "tags": []}
{"eventNo": 118205, "eventId": "d2ff71ec-907d-4fec-a554-7591f445f425", "eventType": "system.heartbeat", "readPoint": "LEL-SRV", "openedAt": "2026-09-14T07:00:00Z", "closedAt": "2026-09-14T07:00:00Z", "operator": null, "contextRef": null, "direction": null, "cartEpc": null, "supersedes": null, "tags": []}
{"eventNo": 118206, "eventId": "e0ad5a96-5175-42fe-af90-0d432316b639", "eventType": "system.heartbeat", "readPoint": "LEL-SRV", "openedAt": "2026-09-14T09:00:00Z", "closedAt": "2026-09-14T09:00:00Z", "operator": null, "contextRef": null, "direction": null, "cartEpc": null, "supersedes": null, "tags": []}

… (the rest is in the original file)
```
