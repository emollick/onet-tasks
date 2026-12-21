# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MIL-IT-031\_TrayTrace\_Architecture\_Description\_i6.docx

[Open the file](inputs/MIL-IT-031_TrayTrace_Architecture_Description_i6.docx) · Word document, 120 KB

**TrayTrace Architecture Description**

| **Item**                             | **Detail**                                      |
|--------------------------------------|-------------------------------------------------|
| **Document**                         | MIL-IT-031, issue 6, 12 October 2026            |
| **Release**                          | TrayTrace 3.2.0                                 |
| **Prepared by**                      | Joe Rojas, software developer                   |
| **RF survey and cable measurements** | Patrick McDonald, facilities, 22 September 2026 |
| **Site**                             | FW1, 4410 Taylor Street, Fort Wayne, IN 46804   |

#### 1 What TrayTrace does

TrayTrace follows Pike Lake loaner trays through our building. It reads each tray at the receiving door, the decontamination, inspection and pack benches, and the shipping door, writes new tags at the commissioning bench, and sends an event for each step to the Pike Lake EPCIS Gateway. We handle 190 to 240 trays in and about the same out on a normal day. The building works one shift, 6:30 am to 6:00 pm, Monday to Friday, and Saturday mornings when there is freight.

Release 3.2.0 replaced 3.1.4 on 12 October. It runs on the live doors and benches. Events go to the Pike Lake staging Gateway until Pike Lake clears us for production.

#### 2 Structure

(picture)

Figure 1. TrayTrace 3.2.0 and its connections.

| **Module**             | **Layer**  | **Job**                                                                |
|------------------------|------------|------------------------------------------------------------------------|
| **reader_adapter.py**  | Reader     | LLRP sessions, inventories, tag memory access                          |
| **capture_service.py** | Capture    | Service entry point, settings, dock doors, benches, repeat suppression |
| **commissioning.py**   | Capture    | Tray tags and shipping labels                                          |
| **event_publisher.py** | Publishing | EPCIS events, outbox, sending, heartbeat, alarms                       |
| **epc_codec.py**       | Shared     | EPC encode and decode                                                  |

The Gateway is the only Pike Lake system we connect to. Loan orders are keyed at the order screen from the Pike Lake paperwork.

#### 3 Hardware

| **Item**              | **Model**                                     | **Qty** | **Note**                                   |
|-----------------------|-----------------------------------------------|---------|--------------------------------------------|
| **Edge server**       | Fanless PC, Debian 12, 512 GB SSD             | 1       | UPS, about 25 minutes                      |
| **Dock door readers** | Impinj Speedway R420, FCC                     | 2       | Mains supply, not PoE                      |
| **Bench readers**     | Impinj Speedway R220, FCC                     | 4       | PoE                                        |
| **DD1 antennas**      | Circular, 9.0 dBic (6.0 dBi linear)           | 4       | Two each side of the door                  |
| **DD2 antennas**      | Linear panel, 8.5 dBi                         | 4       | Wider opening; moved from the old building |
| **Bench antennas**    | Near-field mat, -8 dBi                        | 6       |                                            |
| **Tray tags**         | Impinj Monza R6 in on-metal autoclave housing |         | Riveted to the tray end wall               |
| **Case labels**       | 4 x 6 in. label, Monza R6 inlay               |         | SSCC, single use                           |

#### 4 Antennas and cables

Loss was measured at 915 MHz from the reader port to the antenna connector, adaptors included. The far-side runs go over the door header. Reader power is set per read point, not per antenna, in traytrace.yaml.

| **Read point** | **Antenna** | **Position**    | **Cable**       | **Loss, dB** | **Gain, dBi linear** |
|----------------|-------------|-----------------|-----------------|--------------|----------------------|
| **DD1**        | 1           | Near side, low  | LMR-240, 5.5 m  | 1.6          | 6.0                  |
| **DD1**        | 2           | Near side, high | LMR-240, 5.5 m  | 1.6          | 6.0                  |
| **DD1**        | 3           | Far side, low   | LMR-400, 12.5 m | 2.0          | 6.0                  |
| **DD1**        | 4           | Far side, high  | LMR-400, 12.5 m | 2.0          | 6.0                  |
| **DD2**        | 1           | Near side, low  | LMR-400, 5 m    | 0.9          | 8.5                  |
| **DD2**        | 2           | Near side, high | LMR-400, 5 m    | 0.9          | 8.5                  |
| **DD2**        | 3           | Far side, low   | LMR-400, 8.5 m  | 1.4          | 8.5                  |
| **DD2**        | 4           | Far side, high  | LMR-400, 8.5 m  | 1.4          | 8.5                  |
| **COMM**       | 1           | Mat             | RG-58, 1 m      | 0.6          | -8.0                 |
| **DECON**      | 1           | Mat             | RG-58, 1.5 m    | 0.8          | -8.0                 |
| **INSP**       | 1, 2        | Mats            | RG-58, 1.5 m    | 0.8          | -8.0                 |
| **PACK**       | 1, 2        | Mats            | RG-58, 1.5 m    | 0.8          | -8.0                 |

#### 5 A dock door pass

The operator opens the loan order on the door screen, which tells TrayTrace how many trays to expect. The photo-eye starts the pass. The door reads all four antennas for two seconds at a time and goes on until the beam has been clear for four seconds. While the count is short the door takes a second look at raised power after each ordinary read. If it is still short at the end, the screen asks for a recount. Carts are often parked in the door while the paperwork is checked, usually a minute or two.

#### 6 Tags

The operator scans the DataMatrix on the tray. TrayTrace builds the EPC from the scanned GRAI and serial, writes it, reads it back, sets the passwords and locks the tag. Many older hip and knee trays, and some of the Blue Heron trays, were marked years ago with six-digit zero-filled serial numbers. Those marks are laser-etched and stay as they are. A tray whose tag fails gets a new tag and a new line in the commissioning log; the old line is set to REPLACED.

#### 7 Sending events

Each event is written to the outbox on the edge server before anything is sent. A sender thread posts events one at a time, oldest first. If the Gateway does not answer in ten seconds, or answers with a server error, the event waits and is tried again at growing intervals. Operators can send a parked event again from the outbox screen. The withheld list is a text file of EPC URIs; events that name one of them stay in the outbox marked WITHHELD.

#### 8 Time

The edge server runs chrony against two pool servers and the site firewall. Readers take time from the edge server. TrayTrace will not start a reader whose clock is more than a second out.

#### 9 Known issues in 3.2.0

| **No.**   | **Issue**                                                                                                     | **Plan**           |
|-----------|---------------------------------------------------------------------------------------------------------------|--------------------|
| **KI-09** | Order screen loses focus after a label reprint                                                                | 3.3                |
| **KI-12** | R220 at PACK logs an antenna warning when the mat is unplugged for cleaning                                   | None               |
| **KI-14** | Some trays refuse a re-encode at the bench (error 0x04). Tag is swapped. Thought to be a weak batch of inlays | Ask tag supplier   |
| **KI-17** | Trays parked in a door can show more than one line on the receiving report                                    | Report filter, 3.3 |
| **KI-18** | Outbox screen sorts parked events by row number, not date                                                     | 3.3                |

## PLO-4120\_deviation\_register\_2026-10-16.xlsx

[Open the file](inputs/PLO-4120_deviation_register_2026-10-16.xlsx) · Excel workbook, 7 KB

**Sheet: Register**

| PLO-STD-4120 deviation register |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Extract 16 October 2026. Enterprise Architecture, Pike Lake Orthopaedics. |   |   |   |   |   |   |   |   |   |   |
| Deviation | Supplier | Application | Release | Requirement (revision) | What is allowed | Conditions | Approved by | Approved | Expires | Register status |
| DEV-0088 | Sterling Case &amp; Tray | CaseView | 2.x | O-02 (Rev C) | Logs kept 30 days | None | S. Taylor | 2025-02-14 | 2026-02-14 | Expired |
| DEV-0093 | Calumet Sterile Services | SteriTrack | 5.1 | A-03 (Rev C) | Two legacy serial readers at the autoclaves, not LLRP | Replace at next reader refresh | S. Taylor | 2025-04-08 | 2026-12-31 | Approved |
| DEV-0101 | Maumee Instrument Logistics | TrayTrace | 3.0.x | E-01 (Rev C) | Flat-file upload instead of EPCIS | Until the Gateway is available to suppliers | S. Taylor | 2026-02-24 | 2026-08-31 | Expired |
| DEV-0104 | Sterling Case &amp; Tray | CaseView | 2.6 | R-02 (Rev C) | Session S1 at one dock door | Door has a single antenna | S. Taylor | 2026-03-10 | 2027-03-10 | Approved |
| DEV-0109 | Maumee Instrument Logistics | TrayTrace | 3.1.x | D-02 (Rev C) | Buffer sized for 24 hours | Daily check of unsent count by site operations | S. Taylor | 2026-06-12 | 2026-09-30 | Approved |
| DEV-0112 | Calumet Sterile Services | SteriTrack | 5.1 | C-01 (Rev C) | Repeat events possible at washer exit | Monthly report of repeats to Enterprise Architecture | S. Taylor | 2026-06-30 | 2026-12-31 | Approved |
| DEV-0117 | Maumee Instrument Logistics | TrayTrace | 3.x | A-02 (Rev C) | Capture layer passes the Impinj inventory search-mode parameter through to the reader | No other vendor parameter outside the reader layer | S. Taylor | 2026-07-14 | 2026-12-31 | Approved |
| DEV-0119 | Sterling Case &amp; Tray | CaseView | 2.6 | E-06 (Rev C) | Loan order number missing on walk-in returns | Under 2% of receipts | S. Taylor | 2026-07-21 | 2027-01-31 | Approved |
| DEV-0124 | Maumee Instrument Logistics | TrayTrace | 3.1.x, 3.2.x | R-02 (Rev C) | Dock doors run session S1 with dual-target search instead of S2 | (1) Application suppresses repeat reads of an EPC at the same read point for at least 120 seconds. (2) Dense-reader mode stays on. | S. Taylor | 2026-08-11 | 2027-03-31 | Approved |
| DEV-0126 | Calumet Sterile Services | SteriTrack | 5.2 | T-04 (Rev C) | Kill password unlocked on tags applied before 2025 | Tags replaced as trays come through | S. Taylor | 2026-08-19 | 2027-08-19 | Approved |
| DEV-0131 | Maumee Instrument Logistics | TrayTrace | 3.1.x, 3.2.x | T-02 (Rev D) | Permanent lock of the EPC bank on SSCC shipping labels | Single-use labels only, destroyed on receipt | S. Taylor | 2026-09-04 | 2027-09-04 | Approved |
| DEV-0133 | Sterling Case &amp; Tray | CaseView | 2.7 | R-02 (Rev D) | 33.5 dBm EIRP at narrow door | Door is 1.8 m; read test on file | S. Taylor | 2026-09-22 | 2027-09-22 | Approved |
| DEV-0135 | Calumet Sterile Services | SteriTrack | 5.2 | A-06 (Rev D) | Unrecognized configuration keys are logged, start is not refused | Start-up log reviewed at each release |   |   |   | Under review |

## PLO-STD-4120\_RevD\_RFID\_Edge\_Applications.pdf

[Open the file](inputs/PLO-STD-4120_RevD_RFID_Edge_Applications.pdf) · PDF, 172 KB

```
--- page 1 of 4 ---
Pike Lake Orthopaedics, Inc.    PLO-STD-4120 Rev D    RFID Edge Applications: Architecture Standard
PLO-STD-4120
RFID Edge Applications: Architecture Standard
Item
Detail
Revision
D, effective 3 August 2026. Replaces Rev C (11 March 2024).
Owner
Sean Taylor, Enterprise Architect
Applies to
Any application run by a supplier or logistics partner that reads or writes tags on Pike Lake 
trays and sends events to the Pike Lake EPCIS Gateway
Approved
S. Taylor, 27 July 2026; R. Vega, Director of Quality Systems, 29 July 2026
1  Purpose
Loaner sets leave Pike Lake, pass through partner sites and hospitals, and come back many times a year. Pike 
Lake traces each tray by the events that partner applications send to its EPCIS Gateway. This standard sets out 
how those applications are built and what they send, so that an event from any site means the same thing and can 
be relied on in a field action or recall.
2  References

GS1 General Specifications

GS1 EPC Tag Data Standard (TDS) 2.x

GS1 EPCIS 2.0 and Core Business Vocabulary (CBV) 2.0

GS1 EPC Gen2 UHF Air Interface Protocol v2 (ISO/IEC 18000-63)

GS1 Low Level Reader Protocol (LLRP) 1.1

47 CFR Part 15, Subpart C
These documents are not reproduced here. Where they differ from this standard, the order of precedence is law, 
then the GS1 standards, then this standard.
3  Verification and connection
3.1
Before a release is connected to the production Gateway, the partner verifies it against every numbered 
requirement in sections 4 to 11. The person who does so must not have written the application.
3.2
Each requirement gets one of four verdicts. Conforms. Conforms under deviation: the requirement is not 
met, but a deviation in force covers it. Does not conform. Not demonstrated: the evidence the requirement 
calls for is missing or comes from another release.
3.3
Evidence comes from the release being verified. Each requirement states the kind it needs: S source code; 
C configuration; D staging capture; L commissioning log; A architecture description; T test record. Where 
several are listed they must agree. The developer's own assessment is not evidence.
3.4
Requirements are in three classes. Class 1 concerns law, identity, or events lost or duplicated. No deviation 
is granted against Class 1. Class 2 may be the subject of a deviation. Class 3 is advisory: a shortfall is 
reported with a date for correction and does not hold up connection.
3.5
A deviation is in force when the Enterprise Architect has approved it, it has not expired, it covers the 
application, release and use in question, and every condition written in it is met. The register quotes 
requirement numbers from the revision current when the entry was made.
3.6
Connection is made feed by feed. There are five feeds: COM, tray commissioning; RCV, receiving and case 
unpacking; PRC, decontamination and inspection; PCK, case packing; SHP, shipping. A feed may be 
connected when each Class 1 requirement that bears on it conforms and each Class 2 requirement that 
bears on it conforms or has a deviation in force. "Not demonstrated" counts as not met.
3.7
A tray whose EPC cannot be relied on to identify it does not hold up a feed, provided it is on the withheld list 
and the application keeps back its events. The list gives, for each tray, the marked GRAI and serial, the EPC 
now on the tag, the reason, and what will be done to the tag. A tray comes off the list when its tag has been 
put right.
Controlled copy issued to: Maumee Instrument Logistics (FW1)    Page 1 of 4

--- page 2 of 4 ---
Pike Lake Orthopaedics, Inc.    PLO-STD-4120 Rev D    RFID Edge Applications: Architecture Standard
3.8
The verification report gives: the verdict and evidence for each requirement; whether each feed may be 
connected on the date asked for; for each requirement not met, the correction and any effect the correction 
has on other requirements; any deviations the partner asks for; and the withheld list.
3.9
A change to code or configuration makes a new release. It goes back to the staging Gateway for at least 72 
hours of capture, after which the requirements it touches are verified again. Pike Lake takes three full 
business days, counted from the day after receipt, to accept the result. A deviation request is decided within 
ten business days, counted from the day after receipt. Business days are Monday to Friday.
4  Architecture
No.
Requirement
Class
Evidence
A-01
The application has three layers: reader, capture and publishing. The capture layer 
calls the other two. The reader and publishing layers do not call each other and do 
not call back into the capture layer.
2
S
A-02
Vendor-specific types, constants and parameters appear only in the reader layer.
2
S
A-03
Readers are controlled through LLRP 1.1 or later over TLS.
2
S, C
A-04
Read points and reader addresses come from configuration, not from code.
3
S, C
A-05
The Gateway capture interface is the only path from the application to Pike Lake 
systems. No direct database, file share or ERP connection.
2
S, A
A-06
Every setting that governs what is captured, at what power, or what is sent is stated 
in the configuration file. The application refuses to start when such a setting is 
missing or when the file contains a key it does not recognize.
2
S, C
5  Identification
No.
Requirement
Class
Evidence
I-01
Trays are identified by GRAI and shipping cases by SSCC. For trays the Gateway 
accepts GRAI-96 and GRAI-170; for cases, SSCC-96. No other scheme is 
accepted.
1
S, D
I-02
Every EPC is encoded to the GS1 Tag Data Standard using the company prefix 
registered in Annex A.
1
S, C, L
I-03
The identifier in the EPC is the identifier marked on the tray. The encoding scheme 
used is one the Tag Data Standard permits for that serial number.
1
S, L
I-04
No two trays in service carry the same EPC.
1
L
I-05
Filter values are those the Tag Data Standard defines for the scheme.
2
S
I-06
A tag that cannot be decoded is logged as a raw EPC URI and is not sent to the 
Gateway.
3
S
6  Tag memory
No.
Requirement
Class
Evidence
T-01
The EPC is read back and compared after writing and before locking.
2
S, L
T-02
On tray tags the EPC bank and both passwords are locked so that they can be 
changed only with the access password. Permanent lock is not used on the EPC 
bank of a tray tag, because trays are re-identified during their life.
2
S, L
T-03
Each tag has its own non-zero access password. Passwords are not stored or 
logged in clear.
2
S
T-04
The kill password is zero and locked, so that a tag cannot be killed in the field.
2
S
T-05
The TID is recorded with the EPC when a tag is commissioned.
3
L
7  Radio
No.
Requirement
Class
Evidence
R-01
At the highest power the application can command, every antenna is within 47 CFR 
15.247. This is shown by calculation for each antenna from commanded power, 
cable loss and linear antenna gain.
1
S, C, A
Controlled copy issued to: Maumee Instrument Logistics (FW1)    Page 2 of 4

--- page 3 of 4 ---
Pike Lake Orthopaedics, Inc.    PLO-STD-4120 Rev D    RFID Edge Applications: Architecture Standard
No.
Requirement
Class
Evidence
R-02
At the lowest power the application commands during a dock door pass, every 
antenna at the door radiates at least 35.0 dBm EIRP. Steel trays stacked on a cart 
are missed below this.
2
S, C, A
R-03
Dock doors use session S2. Benches use session S1.
2
S, C
R-04
The application checks on connection that the reader is set to the FCC region.
2
S
R-05
Readers run in a dense-reader mode.
3
C
8  Capture
No.
Requirement
Class
Evidence
C-01
An EPC that stays in view of a read point produces one event. A second event for 
the same EPC at the same read point within 60 seconds of the first is a fault.
2
S, C, D
C-02
Dock doors capture only during a pass started by the door sensor.
2
S
C-03
The trays read in a pass are compared with the number expected and a difference 
is shown to the operator and logged.
3
S
C-04
Event time is the time of the read or write, not the time of sending, from a clock held 
within one second of UTC.
2
S, A
9  Event content
No.
Requirement
Class
Evidence
E-01
Events are sent as EPCIS 2.0 JSON-LD documents.
2
S
E-02
Event type and action follow EPCIS 2.0: commissioning is an ObjectEvent ADD; 
receiving, processing and shipping are ObjectEvents OBSERVE; packing a case is 
an AggregationEvent ADD; emptying a case is an AggregationEvent DELETE.
1
S, D
E-03
Business steps and dispositions are GS1 Core Business Vocabulary 2.0 values, in 
bare form. Where the CBV has no suitable value the sender uses a URI in its own 
namespace. The staging Gateway does not check this; production does, and rejects 
the event.
2
S, D
E-04
Event time is in UTC. The time zone offset is the one in force at the read point when 
the event happened.
2
S, C, D
E-05
Read points and business locations are the SGLNs in Annex B. Shipping events 
carry no business location.
1
C, D
E-06
Receiving and shipping ObjectEvents carry the loan order number as a purchase 
order transaction.
2
D
E-07
An accepted event is corrected only by an EPCIS error declaration that repeats the 
original event and its event ID.
2
S, D
10  Delivery
No.
Requirement
Class
Evidence
D-01
An event has one event ID for life. It is given when the event is created and is the 
same each time the event is sent.
1
S, D
D-02
The buffer holds 72 hours of unsent events at the hourly rate of the busiest clock 
hour in the verification capture. The rate is counted on events created, not on 
resends.
2
C, D
D-03
Unsent events already in the buffer are never overwritten or deleted. When the 
buffer is full the application stops capture and raises an alarm.
1
S
D-04
The application keeps trying to deliver an event, without operator action, until the 
Gateway accepts it or rejects it as invalid.
1
S, C
D-05
The capture reference returned by the Gateway is kept with the event.
3
S
D-06
The connection to the Gateway uses TLS 1.2 or later, checks the server certificate 
and presents the client certificate.
1
S, C
Controlled copy issued to: Maumee Instrument Logistics (FW1)    Page 3 of 4

--- page 4 of 4 ---
Pike Lake Orthopaedics, Inc.    PLO-STD-4120 Rev D    RFID Edge Applications: Architecture Standard
11  Operation
No.
Requirement
Class
Evidence
O-01
Secrets are not held in code or configuration files.
1
S, C
O-02
Application logs are kept for 90 days.
3
C
O-03
The application sends a heartbeat with its unsent count at least every ten minutes.
2
S, C
O-04
Every event carries the application name and release.
3
D
O-05
The edge server takes time from at least two NTP sources.
3
A
O-06
After loss of power the edge server resumes capture and sending within ten 
minutes, without operator action and without loss of buffered events. Shown by test.
2
T
Annex A  GS1 company prefixes
Prefixes are as licensed by GS1 US. Trays are marked with a GS1 DataMatrix carrying AI (8003), GRAI with serial 
number.
Company
Prefix
Used for
Pike Lake Orthopaedics, Inc.
0871943
Hip, knee and power trays
Pike Lake Trauma, LLC (formerly Blue Heron 
Fixation; acquired January 2026)
085200417
Trauma and extremities trays
Pike Lake Sports Medicine, LLC
08541172
Arthroscopy and shoulder trays
Maumee Instrument Logistics, Inc.
0810063527
SSCC on outbound cases; read point 
GLNs at FW1
Annex B  Registered read points, site FW1
Code
Read point
SGLN (urn:epc:id:sgln:)
Business location 
(urn:epc:id:sgln:)
DD1
Receiving dock door
0810063527.01.1
0810063527.01.0
DD2
Shipping dock door
0810063527.01.2
0810063527.01.0
COMM
Commissioning bench
0810063527.02.1
0810063527.02.0
DECON
Decontamination bench
0810063527.03.1
0810063527.03.0
INSP
Inspection bench
0810063527.03.2
0810063527.03.0
PACK
Pack bench
0810063527.04.1
0810063527.04.0
Annex C  Changes from Rev C
Rev D
Change
A-06
New
I-06
New
T-02
Second sentence added
R-02
New. Rev C R-02, R-03 and R-04 become R-03, R-04 and R-05
D-04
New. Rev C D-04 and D-05 become D-05 and D-06
3.7
Withheld list introduced
Annex A
Pike Lake Trauma and Pike Lake Sports Medicine added
Controlled copy issued to: Maumee Instrument Logistics (FW1)    Page 4 of 4
```

## TrayTrace\_3.2.0\_self\_assessment\_JR.xlsx

[Open the file](inputs/TrayTrace_3.2.0_self_assessment_JR.xlsx) · Excel workbook, 16 KB

**Sheet: Matrix**

| TrayTrace 3.2.0 self-assessment against PLO-STD-4120 |   |   |   |
|---|---|---|---|
| Joe Rojas, 16 October 2026. Requirement numbers are Rev C (the copy I had when I built the matrix). |   |   |   |
| Rev C no. | Section | Result | How checked |
| A-01 | Architecture | Pass | Import graph checked |
| A-02 | Architecture | Deviation | DEV-0117 |
| A-03 | Architecture | Pass | LLRP 1.1, port 5085 |
| A-04 | Architecture | Pass | read\_points block in yaml |
| A-05 | Architecture | Pass | Gateway only |
| I-01 | Identification | Pass | GRAI-96 on trays, SSCC-96 on cases |
| I-02 | Identification | Pass | Encode, read back and decode agree on every tag in the log. Decoded digits match the DataMatrix digits |
| I-03 | Identification | Pass | Serial taken from the DataMatrix scan, not keyed |
| I-04 | Identification | Pass | No GRAI and serial pair is live twice in the log |
| I-05 | Identification | Pass | GRAI filter 0, SSCC filter 2 |
| T-01 | Tag memory | Pass | \_write\_verify\_lock |
| T-02 | Tag memory | Pass | Kill, access and EPC locked. Payload logged per tag |
| T-03 | Tag memory | Pass | HMAC of TID |
| T-04 | Tag memory | Pass | Zero, locked |
| T-05 | Tag memory | Pass | In log |
| R-01 | Radio | Pass | See RF check. Both doors under 36 dBm |
| R-02 | Radio | Deviation | DEV-0124, 120 s suppression set in yaml |
| R-03 | Radio | Pass | Country code 840 checked |
| R-04 | Radio | Pass | dense\_m4, dense\_m8 |
| C-01 | Capture | Pass | Repeat suppression, 120 s |
| C-02 | Capture | Pass | Photo-eye |
| C-03 | Capture | Pass | Recount prompt |
| C-04 | Capture | Pass | Reader first-seen time |
| E-01 | Event content | Pass | JSON-LD, schemaVersion 2.0 |
| E-02 | Event content | Fail | Case unpacking sends an AggregationEvent DELETE with an empty childEPCs list. Children should be listed. TT-231 raised, 3 days, needs pack history lookup |
| E-03 | Event content | Pass | CBV names used. All 3.2.0 events accepted (202) by staging |
| E-04 | Event content | Pass | Eastern, UTC-5 |
| E-05 | Event content | Pass | Checked against Annex B |
| E-06 | Event content | Pass | Loan order on RCV and SHP |
| E-07 | Event content | Pass | 6 corrections sent in staging |
| D-01 | Delivery | Pass | UUID on every event. No two events in staging share an ID apart from corrections |
| D-02 | Delivery | Pass | 16,000 rows at an average of 68 events an hour is 235 hours |
| D-03 | Delivery | Pass | BufferFull, red light, mail |
| D-04 | Delivery | Pass | capture\_id column |
| D-05 | Delivery | Pass | TLS 1.2, client certificate |
| O-01 | Operation | Pass | Environment variables |
| O-02 | Operation | Pass | 90 days |
| O-03 | Operation | Pass | 300 s |
| O-04 | Operation | Pass | mil:app |
| O-05 | Operation | Pass | chrony |
| O-06 | Operation | Pass | TST-31, back in 3 min 40 s |

**Sheet: RF check**

| RF check, antenna 1 at each read point |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Read point | Reader power, dBm | Cable loss, dB | Antenna gain, dBi | EIRP, dBm | Limit, dBm | Result |
| DD1 | 31.5 | 1.6 | 6 | 35.9 | 36 | Pass |
| DD2 | 28 | 0.9 | 8.5 | 35.6 | 36 | Pass |
| COMM | 18 | 0.6 | -8 | 9.4 | 36 | Pass |
| DECON | 20 | 0.8 | -8 | 11.2 | 36 | Pass |
| INSP | 20 | 0.8 | -8 | 11.2 | 36 | Pass |
| PACK | 20 | 0.8 | -8 | 11.2 | 36 | Pass |

**Sheet: Tests**

| Test | What was done | Release | Date | Result | Notes |
|---|---|---|---|---|---|
| TST-11 | EPC encode, write, read back, 50 tags | 3.2.0 | 2026-10-09 | Pass | 3 prefixes |
| TST-14 | Bench commissioning, reject when two tags on mat | 3.2.0 | 2026-10-09 | Pass |   |
| TST-17 | DD1 cart of 12 trays, 10 passes | 3.2.0 | 2026-10-10 | Pass | 120 of 120 read. Second look used on 7 passes |
| TST-18 | DD2 cart of 12 trays, 10 passes | 3.2.0 | 2026-10-10 | Pass | 120 of 120 read. Second look used on 3 passes |
| TST-22 | Photo-eye blocked, no capture outside pass | 3.2.0 | 2026-10-10 | Pass |   |
| TST-26 | Outbox full, capture stops, alarm mail | 3.2.0 | 2026-10-10 | Pass | max\_rows set to 20 for the test |
| TST-28 | Gateway unplugged for 30 minutes, all events delivered after | 3.1.4 | 2026-08-27 | Pass | Against the mock Gateway |
| TST-30 | Certificate refused when server name is wrong | 3.2.0 | 2026-10-09 | Pass |   |
| TST-31 | Power pulled from edge server during a pass, restart | 3.1.4 | 2026-08-27 | Pass | Back in 3 min 40 s, no outbox rows lost |
| TST-33 | Error declaration from outbox screen | 3.2.0 | 2026-10-14 | Pass |   |

**Sheet: Tickets**

| Ticket | Title | Status | Target |
|---|---|---|---|
| TT-219 | Order screen focus after reprint | Open | 3.3 |
| TT-226 | Receiving report shows a tray more than once | Open | 3.3 |
| TT-228 | Tags refusing re-encode, error 0x04 | Waiting on supplier |   |
| TT-231 | List children when a case is unpacked | Open | 3.3, 3 days |
| TT-233 | Parked events: sort by date | Open | 3.3 |
| TT-234 | Parked events after the internet outage of 14 September (3.1.4): 212 sent again by hand | Closed |   |

## capture\_service.py

[Open the file](inputs/capture_service.py) · Python code, 8 KB

```
"""
TrayTrace 3.2.0 - capture_service.py
Service entry point and capture layer: dock doors (DD1 receiving, DD2 shipping)
and the bench stations.

A dock door pass starts when the photo-eye breaks and ends when the door beam
has been clear for pass_clear_s. Nothing is captured outside a pass.

J. Rojas
"""
from __future__ import annotations

import logging
import logging.handlers
import os
import ssl
import sys
import time

import yaml

from epc_codec import CodecError, EpcCodec, raw_uri
from event_publisher import BufferFull, EventPublisher, Outbox
from reader_adapter import MAX_POWER_DBM, ReadPoint, ReaderAdapter
from mil_io import DoorIO, StackLight                      # in-house I/O helpers

log = logging.getLogger("traytrace.capture")

# dual-target inventory so that a full cart is re-read while it is in the door
DOOR_SEARCH = {"ImpinjInventorySearchMode": 2}


# ---------------------------------------------------------------- settings
def load_settings(path):
    with open(path) as fh:
        cfg = yaml.safe_load(fh)
    for section in ("company_prefixes", "read_points", "capture",
                    "commissioning", "gateway", "outbox", "logging"):
        if section not in cfg:
            raise SystemExit(f"config: section '{section}' missing")
    return cfg


def setup_logging(cfg):
    h = logging.handlers.TimedRotatingFileHandler(
        cfg["logging"]["file"], when="midnight",
        backupCount=cfg["logging"]["retention_days"], utc=True)
    h.setFormatter(logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s"))
    logging.getLogger("traytrace").addHandler(h)
    logging.getLogger("traytrace").setLevel(cfg["logging"]["level"])


def client_tls(gw):
    ctx = ssl.create_default_context(cafile=gw["ca_file"])
    ctx.minimum_version = {"1.2": ssl.TLSVersion.TLSv1_2,
                           "1.3": ssl.TLSVersion.TLSv1_3}[gw["tls_min_version"]]
    if not gw["verify_server"]:
        raise SystemExit("config: verify_server must be true")
    ctx.load_cert_chain(gw["client_cert"], os.environ[gw["client_key_env"]])
    return ctx


# -------------------------------------------------------------- suppression
class Suppressor:
    """Drops repeat reads of the same EPC at the same read point."""

    def __init__(self, capture_cfg):
        self.window = float(capture_cfg.get("dedupe_window_s", 5))
        self._last = {}

    def is_repeat(self, read_point, epc_hex, t) -> bool:
        key = (read_point, epc_hex)
        prev = self._last.get(key)
        if prev is not None and (t - prev).total_seconds() < self.window:
            return True
        self._last[key] = t
        return False

    def prune(self, now):
        stale = [k for k, t in self._last.items()
                 if (now - t).total_seconds() > 4 * self.window]
        for k in stale:
            del self._last[k]


# -------------------------------------------------------------- dock doors
class DockDoor:
    def __init__(self, rp: ReadPoint, reader: ReaderAdapter, io: DoorIO,
                 codec, suppressor, publisher, cfg, feed):
        self.rp = rp
        self.reader = reader
        self.io = io
        self.codec = codec
        self.suppressor = suppressor
        self.publisher = publisher
        self.cfg = cfg["capture"]
        self.feed = feed                          # "RCV" or "SHP"

    def run_pass(self, manifest):
        """
        manifest: loan order number, SSCCs and tray count expected through the
        door, from the order screen.
        """
        seen = set()
        while not self.io.clear_for(self.cfg["pass_clear_s"]):
            reads = self.reader.inventory(self.cfg["dwell_s"], custom=DOOR_SEARCH)
            self._handle(reads, seen, manifest)

            if len(seen) < manifest.tray_count:
                # short count: look again, harder
                boost = self.cfg.get("second_look_db", 1.5)
                dbm = min(self.rp.tx_power_dbm + boost, MAX_POWER_DBM)
                reads = self.reader.inventory(
                    self.cfg["dwell_s"], power_dbm=dbm, custom=DOOR_SEARCH)
                self._handle(reads, seen, manifest)

        if len(seen) != manifest.tray_count:
            log.warning("%s order %s: expected %d trays, read %d",
                        self.rp.id, manifest.order_no, manifest.tray_count,
                        len(seen))
            self.io.prompt_recount(manifest, seen)

    def _handle(self, reads, seen, manifest):
        for r in sorted(reads, key=lambda x: x.first_seen):
            try:
                epc = self.codec.decode(r.epc_hex)
            except CodecError as exc:
                log.warning("%s undecodable tag %s (%s)",
                            self.rp.id, raw_uri(r.epc_hex), exc)
                continue
            if not epc.scheme.startswith("grai"):
                continue                          # case label, handled at unpack
            seen.add(epc.uri)
            if self.suppressor.is_repeat(self.rp.id, r.epc_hex, r.first_seen):
                continue
            if self.feed == "RCV":
                self.publisher.tray_received(epc.uri, r.first_seen, self.rp,
                                             manifest.order_no)
            else:
                self.publisher.tray_shipped(epc.uri, r.first_seen, self.rp,
                                            manifest.order_no)


# ----------------------------------------------------------------- benches
class Bench:
    """Decontamination, inspection and pack benches: one tray at a time."""

    def __init__(self, rp, reader, codec, suppressor, publisher):
        self.rp = rp
        self.reader = reader
        self.codec = codec
        self.suppressor = suppressor
        self.publisher = publisher

    def next_tray(self, seconds=1.0):
        for r in self.reader.inventory(seconds):
            if self.suppressor.is_repeat(self.rp.id, r.epc_hex, r.first_seen):
                continue
            try:
                epc = self.codec.decode(r.epc_hex)
            except CodecError:
                log.warning("%s undecodable tag %s", self.rp.id, raw_uri(r.epc_hex))
                continue
            return epc.uri, r.first_seen
        return None

    def decontaminated(self, uri, t):
        self.publisher.tray_decontaminated(uri, t, self.rp)

    def inspected(self, uri, t, outcome):
        # outcome comes from the inspector's touch screen
        self.publisher.tray_inspected(uri, t, self.rp, outcome)

    def case_packed(self, sscc_uri, tray_uris, t):
        self.publisher.case_packed(sscc_uri, tray_uris, t, self.rp)

    def case_unpacked(self, sscc_uri, t, rp):
        self.publisher.case_unpacked(sscc_uri, t, rp)


# -------------------------------------------------------------------- main
def build_read_points(cfg):
    return {rid: ReadPoint(id=rid, **row) for rid, row in cfg["read_points"].items()}


def main(path="/etc/traytrace/traytrace.yaml"):
    cfg = load_settings(path)
    setup_logging(cfg)
    tls = client_tls(cfg["gateway"])
    codec = EpcCodec(cfg["company_prefixes"])
    outbox = Outbox(cfg["outbox"])
    publisher = EventPublisher(cfg, outbox, tls)
    suppressor = Suppressor(cfg["capture"])
    light = StackLight(cfg["capture"]["stack_light"])

    points = build_read_points(cfg)
    readers = {rid: ReaderAdapter(rp, tls) for rid, rp in points.items()}
    for r in readers.values():
        r.connect()

    publisher.start()
    doors = [DockDoor(points[d["read_point"]], readers[d["read_point"]],
                      DoorIO(d["photo_eye"]), codec, suppressor, publisher,
                      cfg, d["feed"])
             for d in cfg["capture"]["doors"]]
    light.green()
    last_beat = 0.0
    while True:
        try:
            for door in doors:
                manifest = door.io.pass_started()
                if manifest:
                    door.run_pass(manifest)
            if time.monotonic() - last_beat >= cfg["gateway"]["heartbeat_s"]:
                publisher.heartbeat()
                last_beat = time.monotonic()
            time.sleep(0.05)
        except BufferFull:
            # do not take in what we cannot keep
            light.red()
            publisher.alarm("outbox full - capture stopped")
            outbox.wait_for_room()
            light.green()


if __name__ == "__main__":
    main(*sys.argv[1:])
```

## commissioning.py

[Open the file](inputs/commissioning.py) · Python code, 4 KB

```
"""
TrayTrace 3.2.0 - commissioning.py
Commissioning bench: scan the DataMatrix on the tray, write the tag, verify,
lock, log, and publish the commissioning event. Also writes the SSCC-96
shipping labels for the pack bench.

Change notes
  3.1.0  shipping labels now written and locked here (were pre-encoded rolls)
  3.1.4  retry once on failed EPC write
  3.2.0  publish to Gateway

J. Rojas
"""
from __future__ import annotations

import csv
import hashlib
import hmac
import logging
import os
from datetime import datetime, timezone

from epc_codec import CodecError, EpcCodec
from reader_adapter import ReaderAdapter

log = logging.getLogger("traytrace.commission")

BUILD = "3.2.0"

# Gen2 Lock: kill password, access password and EPC bank -> secured state only.
# TID and user memory left alone.
LOCK_PAYLOAD = 0xFC2B0

KILL_PASSWORD = 0x00000000     # zero = tag cannot be killed


class CommissionError(RuntimeError):
    pass


def access_password(tid: str) -> int:
    """Per-tag access password, derived so that we never have to store it."""
    secret = os.environ["TRAYTRACE_TAG_SECRET"].encode()
    n = 0
    while True:
        digest = hmac.new(secret, f"{tid}:{n}".encode(), hashlib.sha256).digest()
        pwd = int.from_bytes(digest[:4], "big")
        if pwd:
            return pwd
        n += 1


class CommissioningStation:
    def __init__(self, reader: ReaderAdapter, codec: EpcCodec, publisher, cfg):
        self.reader = reader
        self.codec = codec
        self.publisher = publisher
        self.log_path = cfg["commissioning"]["log_file"]
        self.station = cfg["commissioning"]["station"]

    # --------------------------------------------------------------- trays
    def commission_tray(self, marked_grai, marked_serial, set_no, operator):
        epc = self.codec.encode_tray(marked_grai, marked_serial)
        tid = self._single_tag_in_field()
        result = self._write_verify_lock(tid, epc)
        self._log(operator, set_no, marked_grai, marked_serial, epc, tid, result)
        if result != "OK":
            raise CommissionError(f"{marked_grai}/{marked_serial}: {result}")
        uri = self.codec.decode(epc).uri
        self.publisher.tray_commissioned(uri, datetime.now(timezone.utc))
        return uri

    # ----------------------------------------------------- shipping labels
    def write_shipping_label(self, sscc18, operator):
        epc = self.codec.encode_sscc(sscc18)
        tid = self._single_tag_in_field()
        result = self._write_verify_lock(tid, epc)
        if result != "OK":
            raise CommissionError(f"SSCC {sscc18}: {result}")
        return self.codec.decode(epc).uri

    # -------------------------------------------------------------- common
    def _single_tag_in_field(self) -> str:
        reads = self.reader.inventory(seconds=0.5)
        epcs = {r.epc_hex for r in reads}
        if len(epcs) != 1:
            raise CommissionError(f"{len(epcs)} tags on the plate, need exactly 1")
        return self.reader.read_tid(epcs.pop())

    def _write_verify_lock(self, tid, epc) -> str:
        pwd = access_password(tid)

        # a tag that has been through here before already carries its password
        for current in (0, pwd):
            res = self.reader.write_epc(tid, epc, current)
            if res.ok:
                break
        else:
            return f"WRITE_FAIL 0x{res.error_code or 0:02X}"

        if self.reader.read_epc(tid) != epc:
            return "VERIFY_FAIL"

        if not self.reader.write_passwords(tid, KILL_PASSWORD, pwd, current).ok:
            return "PWD_FAIL"
        if not self.reader.lock(tid, LOCK_PAYLOAD, pwd).ok:
            return "LOCK_FAIL"
        return "OK"

    def _log(self, operator, set_no, grai, serial, epc, tid, result):
        with open(self.log_path, "a", newline="") as fh:
            csv.writer(fh).writerow([
                datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                BUILD, self.station, operator, set_no, grai, serial, epc, tid,
                f"{LOCK_PAYLOAD:05X}", result])
```

## commissioning\_log\_FW1\_2026-10-16.csv

[Open the file](inputs/commissioning_log_FW1_2026-10-16.csv) · CSV table, 370 KB

| seq | written\_utc | build | station | operator | set\_no | tray\_type | marked\_grai | marked\_serial | epc\_hex | tid | lock\_payload | result | tag\_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10001 | 2026-03-02T13:25:38Z | 3.0.2 | COMM | LH | PL-0087 | Knee primary - tibial prep | 00871943202147 | 27884 | 331435381C13BD8000006CEC | E28011602000641A934971AA | FC2A0 | OK | LIVE |
| 10002 | 2026-03-02T13:32:46Z | 3.0.2 | COMM | KS | PL-0540 | Hip primary - broach | 00871943201102 | 2601 | 331435381C13A38000000A29 | E280116020003089D645F4A7 | FC2A0 | OK | LIVE |
| 10003 | 2026-03-02T15:44:12Z | 3.0.2 | COMM | LH | SM-0493 | ACL graft prep tray | 00854117230054 | 3889 | 33104129FA02EF4000000F31 | E2801160200091B44FE99CD9 | FC2A0 | OK | LIVE |
| 10004 | 2026-03-02T16:13:04Z | 3.0.2 | COMM | LH | PL-0502 | Revision knee - augments | 00871943203106 | 2178 | 331435381C13D58000000882 | E28011602000E91E389623C0 | FC2A0 | OK | REPLACED |
| 10005 | 2026-03-02T16:23:21Z | 3.0.2 | COMM | DM | PL-0147 | Knee primary - tibial prep | 00871943202147 | 19986 | 331435381C13BD8000004E12 | E2801160200017DFCF074988 | FC2A0 | OK | LIVE |
| 10006 | 2026-03-02T16:40:08Z | 3.0.2 | COMM | TW | PL-0208 | Knee primary - trials | 00871943202222 | 001019 | 331435381C13BF80000003FB | E2801160200074991FA619C6 | FC2A0 | OK | LIVE |
| 10007 | 2026-03-02T16:40:15Z | 3.0.2 | COMM | KS | PL-0325 | Hip primary - acetabular reamers | 00871943201188 | 9292 | 331435381C13A5800000244C | E280116020003422642E33ED | FC2A0 | OK | LIVE |
| 10008 | 2026-03-02T18:53:07Z | 3.0.2 | COMM | DM | PL-0178 | Power handpiece tray | 00871943204127 | 10542 | 331435381C13EF000000292E | E28011602000655FA955BEF6 | FC2A0 | OK | LIVE |
| 10009 | 2026-03-02T19:09:04Z | 3.0.2 | COMM | KS | PL-0043 | Hip primary - trials | 00871943201256 | 5620 | 331435381C13A740000015F4 | E28011602000423BF1D09CFC | FC2A0 | OK | LIVE |
| 10010 | 2026-03-02T19:10:23Z | 3.0.2 | COMM | TW | PL-0093 | Knee primary - cutting blocks | 00871943202109 | 11985 | 331435381C13BC8000002ED1 | E28011602000B898B4E5539F | FC2A0 | OK | LIVE |
| 10011 | 2026-03-02T19:23:35Z | 3.0.2 | COMM | DM | PL-0233 | Power handpiece tray | 00871943204127 | 16915 | 331435381C13EF0000004213 | E280116020008EE6FB317FE9 | FC2A0 | OK | LIVE |
| 10012 | 2026-03-02T19:34:36Z | 3.0.2 | COMM | TW | PL-0135 | Knee primary - tibial prep | 00871943202147 | 21904 | 331435381C13BD8000005590 | E28011602000C8D4502BF2DD | FC2A0 | OK | LIVE |
| 10013 | 2026-03-02T20:04:07Z | 3.0.2 | COMM | DM | SM-0428 | Shoulder anchor instruments | 00854117230122 | 25411 | 33104129FA02F10000006343 | E28011602000E383E4E8CBCE | FC2A0 | OK | LIVE |
| 10014 | 2026-03-02T20:41:02Z | 3.0.2 | COMM | TW | PL-0065 | Revision knee - stems | 00871943203052 | 1339 | 331435381C13D4400000053B | E280116020005039DEA34AA8 | FC2A0 | OK | LIVE |
| 10015 | 2026-03-02T20:52:41Z | 3.0.2 | COMM | KS | PL-0563 | Knee primary - trials | 00871943202222 | 25907 | 331435381C13BF8000006533 | E2801160200027D5E415469F | FC2A0 | OK | LIVE |
| 10016 | 2026-03-02T21:34:25Z | 3.0.2 | COMM | TW | PL-0376 | Revision knee - augments | 00871943203106 | 24609 | 331435381C13D58000006021 | E280116020000BC81F2F7BD0 | FC2A0 | OK | LIVE |
| 10017 | 2026-03-02T21:34:34Z | 3.0.2 | COMM | TW | PL-0393 | Hip primary - trials | 00871943201256 | 47211 | 331435381C13A7400000B86B | E2801160200077B0AA8D52C8 | FC2A0 | OK | LIVE |
| 10018 | 2026-03-02T21:45:36Z | 3.0.2 | COMM | TW | PL-0095 | Knee primary - cutting blocks | 00871943202109 | 35871 | 331435381C13BC8000008C1F | E28011602000798BA6E38871 | FC2A0 | OK | LIVE |
| 10019 | 2026-03-03T12:18:28Z | 3.0.2 | COMM | DM | PL-0246 | Revision knee - augments | 00871943203106 | 28353 | 331435381C13D58000006EC1 | E28011602000B7140D7F858C | FC2A0 | OK | LIVE |
| 10020 | 2026-03-03T12:47:12Z | 3.0.2 | COMM | TW | PL-0282 | Knee primary - cutting blocks | 00871943202109 | 22494 | 331435381C13BC80000057DE | E28011602000CEAD9085F73C | FC2A0 | OK | LIVE |
| 10021 | 2026-03-03T12:57:26Z | 3.0.2 | COMM | LH | PL-0411 | Power handpiece tray | 00871943204127 | 26491 | 331435381C13EF000000677B | E2801160200079A39F540114 | FC2A0 | OK | LIVE |
| 10022 | 2026-03-03T13:06:49Z | 3.0.2 | COMM | TW | PL-0509 | Hip primary - trials | 00871943201256 | 1545 | 331435381C13A74000000609 | E28011602000DB534E8CA0C7 | FC2A0 | OK | LIVE |
| 10023 | 2026-03-03T13:22:00Z | 3.0.2 | COMM | TW | PL-0074 | Power handpiece tray | 00871943204127 | 6297 | 331435381C13EF0000001899 | E28011602000E5D60D0D0716 |   | VERIFY\_FAIL | NOT\_APPLIED |
| 10024 | 2026-03-03T13:24:01Z | 3.0.2 | COMM | TW | PL-0074 | Power handpiece tray | 00871943204127 | 6297 | 331435381C13EF0000001899 | E280116020003EDF90472808 | FC2A0 | OK | LIVE |
| 10025 | 2026-03-03T13:31:51Z | 3.0.2 | COMM | KS | PL-0515 | Revision knee - stems | 00871943203052 | 16696 | 331435381C13D44000004138 | E28011602000FBF770C6DAB7 |   | VERIFY\_FAIL | NOT\_APPLIED |
| 10026 | 2026-03-03T13:33:26Z | 3.0.2 | COMM | KS | PL-0515 | Revision knee - stems | 00871943203052 | 16696 | 331435381C13D44000004138 | E28011602000CE0A25180B0A | FC2A0 | OK | LIVE |
| 10027 | 2026-03-03T14:21:42Z | 3.0.2 | COMM | DM | PL-0035 | Knee primary - cutting blocks | 00871943202109 | 3920 | 331435381C13BC8000000F50 | E28011602000FA81BA1CB24D | FC2A0 | OK | LIVE |
| 10028 | 2026-03-03T15:10:08Z | 3.0.2 | COMM | DM | PL-0330 | Knee primary - tibial prep | 00871943202147 | 48540 | 331435381C13BD800000BD9C | E28011602000CE4D6120F276 | FC2A0 | OK | LIVE |
| 10029 | 2026-03-03T15:10:31Z | 3.0.2 | COMM | LH | PL-0005 | Hip primary - acetabular reamers | 00871943201188 | 18812 | 331435381C13A5800000497C | E2801160200056986FD35DF2 | FC2A0 | OK | REPLACED |
| 10030 | 2026-03-03T17:43:21Z | 3.0.2 | COMM | LH | PL-0018 | Knee primary - trials | 00871943202222 | 5753 | 331435381C13BF8000001679 | E28011602000E91176E1359E | FC2A0 | OK | LIVE |
| 10031 | 2026-03-03T18:21:59Z | 3.0.2 | COMM | DM | PL-0164 | Knee primary - trials | 00871943202222 | 1712 | 331435381C13BF80000006B0 | E28011602000EE89B3E2861A | FC2A0 | OK | LIVE |
| 10032 | 2026-03-03T19:38:32Z | 3.0.2 | COMM | DM | PL-0145 | Hip primary - acetabular reamers | 00871943201188 | 42595 | 331435381C13A5800000A663 | E2801160200074B0665D97C6 | FC2A0 | OK | LIVE |
| 10033 | 2026-03-03T21:31:12Z | 3.0.2 | COMM | DM | PL-0180 | Knee primary - tibial prep | 00871943202147 | 6905 | 331435381C13BD8000001AF9 | E280116020009BABEC3254AD | FC2A0 | OK | LIVE |
| 10034 | 2026-03-04T12:50:03Z | 3.0.2 | COMM | LH | PL-0573 | Knee primary - tibial prep | 00871943202147 | 16328 | 331435381C13BD8000003FC8 | E28011602000920FC8F68C31 | FC2A0 | OK | LIVE |
| 10035 | 2026-03-04T12:56:18Z | 3.0.2 | COMM | DM | PL-0479 | Hip primary - acetabular reamers | 00871943201188 | 14316 | 331435381C13A580000037EC | E28011602000ACD4854D98F5 | FC2A0 | OK | LIVE |
| 10036 | 2026-03-04T13:01:43Z | 3.0.2 | COMM | LH | PL-0136 | Hip primary - acetabular reamers | 00871943201188 | 21567 | 331435381C13A5800000543F | E280116020000D80681508F2 | FC2A0 | OK | LIVE |
| 10037 | 2026-03-04T13:20:14Z | 3.0.2 | COMM | TW | PL-0137 | Power handpiece tray | 00871943204127 | 22917 | 331435381C13EF0000005985 | E28011602000CEDEDD8DD32C | FC2A0 | OK | LIVE |
| 10038 | 2026-03-04T14:01:50Z | 3.0.2 | COMM | DM | PL-0525 | Revision knee - stems | 00871943203052 | 23806 | 331435381C13D44000005CFE | E28011602000693855E3A7DC | FC2A0 | OK | LIVE |
| 10039 | 2026-03-04T16:23:02Z | 3.0.2 | COMM | DM | PL-0151 | Hip primary - trials | 00871943201256 | 47705 | 331435381C13A7400000BA59 | E28011602000BC02312A0E60 | FC2A0 | OK | LIVE |
| 10040 | 2026-03-04T17:13:45Z | 3.0.2 | COMM | KS | PL-0005 | Hip primary - trials | 00871943201256 | 006867 | 331435381C13A74000001AD3 | E2801160200057A4B414765E | FC2A0 | OK | LIVE |
| 10041 | 2026-03-04T18:19:00Z | 3.0.2 | COMM | TW | PL-0311 | Revision knee - augments | 00871943203106 | 4112 | 331435381C13D58000001010 | E2801160200014815E7D827F | FC2A0 | OK | LIVE |
| 10042 | 2026-03-04T21:05:03Z | 3.0.2 | COMM | TW | PL-0218 | Hip primary - trials | 00871943201256 | 23191 | 331435381C13A74000005A97 | E280116020008261B154D368 | FC2A0 | OK | LIVE |
| 10043 | 2026-03-04T21:23:17Z | 3.0.2 | COMM | KS | PL-0298 | Hip primary - acetabular reamers | 00871943201188 | 2412 | 331435381C13A5800000096C | E2801160200085F16D2E5753 | FC2A0 | OK | LIVE |
| 10044 | 2026-03-04T21:44:47Z | 3.0.2 | COMM | DM | PL-0008 | Knee primary - trials | 00871943202222 | 4523 | 331435381C13BF80000011AB | E280116020009FCA24F7BD00 | FC2A0 | OK | LIVE |
| 10045 | 2026-03-05T12:18:31Z | 3.0.2 | COMM | KS | PL-0457 | Revision knee - augments | 00871943203106 | 4139 | 331435381C13D5800000102B | E280116020005B7BE62B0299 | FC2A0 | OK | LIVE |
| 10046 | 2026-03-05T13:01:39Z | 3.0.2 | COMM | KS | PL-0364 | Hip primary - trials | 00871943201256 | 6511 | 331435381C13A7400000196F | E28011602000B4B34405FF4D | FC2A0 | OK | LIVE |
| 10047 | 2026-03-05T14:42:53Z | 3.0.2 | COMM | TW | PL-0392 | Hip primary - broach | 00871943201102 | 16138 | 331435381C13A38000003F0A | E280116020003CD199FE1A11 | FC2A0 | OK | LIVE |
| 10048 | 2026-03-05T14:55:23Z | 3.0.2 | COMM | TW | PL-0180 | Knee primary - trials | 00871943202222 | 9247 | 331435381C13BF800000241F | E280116020009C09CB412504 | FC2A0 | OK | LIVE |
| 10049 | 2026-03-05T14:59:02Z | 3.0.2 | COMM | DM | PL-0232 | Hip primary - acetabular reamers | 00871943201188 | 005057 | 331435381C13A580000013C1 | E28011602000EC09D69A6522 | FC2A0 | OK | LIVE |
| 10050 | 2026-03-05T15:10:25Z | 3.0.2 | COMM | LH | PL-0075 | Revision knee - augments | 00871943203106 | 36752 | 331435381C13D58000008F90 | E28011602000FFF51A5AF537 | FC2A0 | OK | LIVE |
| 10051 | 2026-03-05T16:15:48Z | 3.0.2 | COMM | KS | PL-0637 | Knee primary - tibial prep | 00871943202147 | 1583 | 331435381C13BD800000062F | E28011602000B698C817C824 | FC2A0 | OK | LIVE |
| 10052 | 2026-03-05T16:19:11Z | 3.0.2 | COMM | LH | PL-0343 | Knee primary - trials | 00871943202222 | 006987 | 331435381C13BF8000001B4B | E2801160200029FE42911EAD | FC2A0 | OK | LIVE |
| 10053 | 2026-03-05T17:15:24Z | 3.0.2 | COMM | TW | PL-0333 | Knee primary - tibial prep | 00871943202147 | 001664 | 331435381C13BD8000000680 | E280116020008C7011E9E085 | FC2A0 | OK | LIVE |
| 10054 | 2026-03-05T17:55:32Z | 3.0.2 | COMM | DM | PL-0472 | Knee primary - cutting blocks | 00871943202109 | 42686 | 331435381C13BC800000A6BE | E2801160200035BD1BC142E0 | FC2A0 | OK | LIVE |
| 10055 | 2026-03-05T18:12:36Z | 3.0.2 | COMM | KS | PL-0080 | Knee primary - trials | 00871943202222 | 41571 | 331435381C13BF800000A263 | E28011602000DDCA2BD7F227 | FC2A0 | OK | LIVE |
| 10056 | 2026-03-05T19:50:02Z | 3.0.2 | COMM | LH | PL-0633 | Hip primary - broach | 00871943201102 | 16754 | 331435381C13A38000004172 | E280116020006ACC4E680E7B | FC2A0 | OK | LIVE |
| 10057 | 2026-03-05T21:21:38Z | 3.0.2 | COMM | DM | PL-0007 | Knee primary - cutting blocks | 00871943202109 | 26867 | 331435381C13BC80000068F3 | E28011602000157FE5FBE496 | FC2A0 | OK | LIVE |
| 10058 | 2026-03-05T21:25:24Z | 3.0.2 | COMM | DM | SM-0263 | Shoulder anchor instruments | 00854117230122 | 17315 | 33104129FA02F100000043A3 | E28011602000163DB81B1E00 | FC2A0 | OK | LIVE |
| 10059 | 2026-03-06T12:43:57Z | 3.0.2 | COMM | LH | PL-0455 | Revision knee - augments | 00871943203106 | 27928 | 331435381C13D58000006D18 | E28011602000DBEE7DB491FB | FC2A0 | OK | LIVE |

… (2,310 more rows in the original file)

## epc\_codec.py

[Open the file](inputs/epc_codec.py) · Python code, 7 KB

```
"""
TrayTrace 3.2.0 - epc_codec.py
EPC encode / decode for tray (GRAI-96) and shipping label (SSCC-96) tags.

Bit layout follows GS1 Tag Data Standard. Only the two schemes we write are
encoded here; everything the Gateway accepts is decoded.

J. Rojas
"""
from __future__ import annotations

from dataclasses import dataclass

HDR_SSCC96 = 0x31
HDR_GRAI96 = 0x33
HDR_GRAI170 = 0x37

FILTER_GRAI = 0          # all others
FILTER_SSCC = 2          # full case for transport

# partition -> (company prefix bits, prefix digits, asset type bits, asset type digits)
GRAI_PARTITION = {
    0: (40, 12, 4, 0),
    1: (37, 11, 7, 1),
    2: (34, 10, 10, 2),
    3: (30, 9, 14, 3),
    4: (27, 8, 17, 4),
    5: (24, 7, 20, 5),
    6: (20, 6, 24, 6),
}

# partition -> (company prefix bits, prefix digits, serial ref bits, serial ref digits)
SSCC_PARTITION = {
    0: (40, 12, 18, 5),
    1: (37, 11, 21, 6),
    2: (34, 10, 24, 7),
    3: (30, 9, 28, 8),
    4: (27, 8, 31, 9),
    5: (24, 7, 34, 10),
    6: (20, 6, 38, 11),
}


class CodecError(ValueError):
    pass


@dataclass(frozen=True)
class DecodedEpc:
    scheme: str
    uri: str
    hex: str


def check_digit(body: str) -> int:
    """GS1 mod-10 check digit for a digit string without its check digit."""
    total = 0
    for i, ch in enumerate(reversed(body)):
        total += int(ch) * (3 if i % 2 == 0 else 1)
    return (10 - total % 10) % 10


class EpcCodec:
    def __init__(self, company_prefixes):
        # longest first so that a short prefix never shadows a longer one
        self._prefixes = sorted((str(p) for p in company_prefixes),
                                key=len, reverse=True)

    # ------------------------------------------------------------- helpers
    def _split(self, digits: str):
        for p in self._prefixes:
            if digits.startswith(p):
                return p, digits[len(p):]
        raise CodecError(f"no configured company prefix matches {digits}")

    @staticmethod
    def _partition_for(table, prefix: str) -> int:
        for part, row in table.items():
            if row[1] == len(prefix):
                return part
        raise CodecError(f"company prefix {prefix} has no partition")

    # -------------------------------------------------------------- encode
    def encode_tray(self, marked_grai: str, marked_serial: str) -> str:
        """
        marked_grai   14 digits as scanned from the DataMatrix (AI 8003):
                      leading 0 + company prefix + asset type + check digit
        marked_serial serial as scanned
        """
        if len(marked_grai) != 14 or not marked_grai.isdigit():
            raise CodecError(f"bad GRAI {marked_grai!r}")
        body = marked_grai[1:13]
        if check_digit(body) != int(marked_grai[13]):
            raise CodecError(f"GRAI check digit {marked_grai}")
        if not marked_serial.isdigit():
            raise CodecError(f"serial {marked_serial!r} is not numeric")

        prefix, asset_type = self._split(body)
        part = self._partition_for(GRAI_PARTITION, prefix)
        cp_bits, _, at_bits, _ = GRAI_PARTITION[part]

        serial = int(marked_serial)
        if serial >= 1 << 38:
            raise CodecError("serial does not fit 38 bits")

        value = HDR_GRAI96
        value = (value << 3) | FILTER_GRAI
        value = (value << 3) | part
        value = (value << cp_bits) | int(prefix)
        value = (value << at_bits) | int(asset_type or 0)
        value = (value << 38) | serial
        return f"{value:024X}"

    def encode_sscc(self, sscc18: str) -> str:
        if len(sscc18) != 18 or not sscc18.isdigit():
            raise CodecError(f"bad SSCC {sscc18!r}")
        if check_digit(sscc18[:17]) != int(sscc18[17]):
            raise CodecError(f"SSCC check digit {sscc18}")
        ext, rest = sscc18[0], sscc18[1:17]
        prefix, serial_ref = self._split(rest)
        part = self._partition_for(SSCC_PARTITION, prefix)
        cp_bits, _, sr_bits, _ = SSCC_PARTITION[part]

        value = HDR_SSCC96
        value = (value << 3) | FILTER_SSCC
        value = (value << 3) | part
        value = (value << cp_bits) | int(prefix)
        value = (value << sr_bits) | int(ext + serial_ref)
        value <<= 24
        return f"{value:024X}"

    # -------------------------------------------------------------- decode
    def decode(self, epc_hex: str) -> DecodedEpc:
        bits = len(epc_hex) * 4
        value = int(epc_hex, 16)
        header = value >> (bits - 8)
        if header == HDR_GRAI96 and bits == 96:
            return self._decode_grai96(value, epc_hex)
        if header == HDR_SSCC96 and bits == 96:
            return self._decode_sscc96(value, epc_hex)
        if header == HDR_GRAI170 and bits >= 176:
            return self._decode_grai170(value, bits, epc_hex)
        raise CodecError(f"header 0x{header:02X} not handled")

    @staticmethod
    def _field(value: int, total: int, offset: int, width: int) -> int:
        return (value >> (total - offset - width)) & ((1 << width) - 1)

    def _decode_grai96(self, value, epc_hex):
        part = self._field(value, 96, 11, 3)
        if part not in GRAI_PARTITION:
            raise CodecError("partition 7")
        cp_bits, cp_dig, at_bits, at_dig = GRAI_PARTITION[part]
        prefix = self._field(value, 96, 14, cp_bits)
        asset = self._field(value, 96, 14 + cp_bits, at_bits)
        serial = self._field(value, 96, 58, 38)
        asset_s = f"{asset:0{at_dig}d}" if at_dig else ""
        return DecodedEpc(
            "grai-96",
            f"urn:epc:id:grai:{prefix:0{cp_dig}d}.{asset_s}.{serial}",
            epc_hex)

    def _decode_sscc96(self, value, epc_hex):
        part = self._field(value, 96, 11, 3)
        if part not in SSCC_PARTITION:
            raise CodecError("partition 7")
        cp_bits, cp_dig, sr_bits, sr_dig = SSCC_PARTITION[part]
        prefix = self._field(value, 96, 14, cp_bits)
        ref = self._field(value, 96, 14 + cp_bits, sr_bits)
        return DecodedEpc(
            "sscc-96",
            f"urn:epc:id:sscc:{prefix:0{cp_dig}d}.{ref:0{sr_dig}d}",
            epc_hex)

    def _decode_grai170(self, value, bits, epc_hex):
        part = self._field(value, bits, 11, 3)
        if part not in GRAI_PARTITION:
            raise CodecError("partition 7")
        cp_bits, cp_dig, at_bits, at_dig = GRAI_PARTITION[part]
        prefix = self._field(value, bits, 14, cp_bits)
        asset = self._field(value, bits, 14 + cp_bits, at_bits)
        chars = []
        for i in range(16):
            c = self._field(value, bits, 58 + 7 * i, 7)
            if c == 0:
                break
            chars.append(chr(c))
        asset_s = f"{asset:0{at_dig}d}" if at_dig else ""
        return DecodedEpc(
            "grai-170",
            f"urn:epc:id:grai:{prefix:0{cp_dig}d}.{asset_s}.{''.join(chars)}",
            epc_hex)


def raw_uri(epc_hex: str) -> str:
    """URI for tag content we cannot decode."""
    return f"urn:epc:raw:{len(epc_hex) * 4}.x{epc_hex.upper()}"
```

## event\_publisher.py

[Open the file](inputs/event_publisher.py) · Python code, 11 KB

```
"""
TrayTrace 3.2.0 - event_publisher.py
Publishing layer: builds EPCIS 2.0 events, keeps them in the outbox until the
Gateway has them.

capture layer -> EventPublisher.<verb>() -> outbox (SQLite, WAL) -> sender thread

J. Rojas
"""
from __future__ import annotations

import http.client
import json
import logging
import smtplib
import sqlite3
import threading
import time
import uuid
from datetime import datetime, timezone

log = logging.getLogger("traytrace.publish")

APP = "TrayTrace/3.2.0"
EPCIS_CONTEXT = "https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld"
MIL_NS = "https://epcis.maumeeinstrument.com/ns/"

SCHEMA = """
CREATE TABLE IF NOT EXISTS outbox (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    created     REAL NOT NULL,
    feed        TEXT NOT NULL,
    body        TEXT NOT NULL,            -- event without eventID, JSON
    state       TEXT NOT NULL DEFAULT 'PENDING',
                                          -- PENDING SENT REJECTED PARKED WITHHELD
    attempts    INTEGER NOT NULL DEFAULT 0,
    next_try    REAL NOT NULL DEFAULT 0,
    event_id    TEXT,
    capture_id  TEXT
);
CREATE INDEX IF NOT EXISTS ix_outbox_due ON outbox(state, next_try);
"""


class BufferFull(RuntimeError):
    pass


def iso_z(t: datetime) -> str:
    t = t.astimezone(timezone.utc)
    return t.strftime("%Y-%m-%dT%H:%M:%S.") + f"{t.microsecond // 1000:03d}Z"


# ------------------------------------------------------------------ outbox
class Outbox:
    def __init__(self, cfg):
        self.cfg = cfg
        self.max_rows = cfg["max_rows"]
        self._db = sqlite3.connect(cfg["file"], check_same_thread=False,
                                   isolation_level=None)
        self._db.execute("PRAGMA journal_mode=WAL")
        self._db.execute("PRAGMA synchronous=FULL")
        self._db.executescript(SCHEMA)
        self._lock = threading.Lock()

    def unsent(self) -> int:
        return self._db.execute(
            "SELECT COUNT(*) FROM outbox WHERE state='PENDING'").fetchone()[0]

    def add(self, feed, body, state="PENDING"):
        with self._lock:
            if self.unsent() >= self.max_rows:
                raise BufferFull()
            self._db.execute(
                "INSERT INTO outbox(created, feed, body, state) VALUES (?,?,?,?)",
                (time.time(), feed, json.dumps(body), state))

    def due(self, limit=50):
        return self._db.execute(
            "SELECT id, feed, body, attempts FROM outbox "
            "WHERE state='PENDING' AND next_try<=? ORDER BY id LIMIT ?",
            (time.time(), limit)).fetchall()

    def sent(self, row_id, event_id, capture_id):
        self._db.execute(
            "UPDATE outbox SET state='SENT', event_id=?, capture_id=? WHERE id=?",
            (event_id, capture_id, row_id))

    def rejected(self, row_id, reason):
        self._db.execute("UPDATE outbox SET state='REJECTED' WHERE id=?", (row_id,))
        log.error("row %d rejected by Gateway: %s", row_id, reason)

    def retry_later(self, row_id, attempts):
        attempts += 1
        if attempts >= self.cfg["max_attempts"]:
            self._db.execute(
                "UPDATE outbox SET state='PARKED', attempts=? WHERE id=?",
                (attempts, row_id))
            log.warning("row %d parked after %d attempts", row_id, attempts)
            return
        delay = min(2 ** attempts, self.cfg["backoff_cap_s"])
        self._db.execute(
            "UPDATE outbox SET attempts=?, next_try=? WHERE id=?",
            (attempts, time.time() + delay, row_id))

    def find_sent(self, event_id):
        row = self._db.execute(
            "SELECT feed, body FROM outbox WHERE state='SENT' AND event_id=?",
            (event_id,)).fetchone()
        return (row[0], json.loads(row[1])) if row else None

    def purge(self):
        """Sent rows are kept for reference, then dropped. Unsent rows never."""
        cut = time.time() - self.cfg["keep_sent_days"] * 86400
        self._db.execute(
            "DELETE FROM outbox WHERE state='SENT' AND created<?", (cut,))

    def wait_for_room(self):
        while self.unsent() > 0.9 * self.max_rows:
            time.sleep(5)


# --------------------------------------------------------------- publisher
class EventPublisher:
    def __init__(self, cfg, outbox: Outbox, tls):
        self.gw = cfg["gateway"]
        self.offset = cfg["site"]["utc_offset"]
        self.commission_rp = cfg["read_points"][cfg["commissioning"]["station"]]
        self.outbox = outbox
        self.tls = tls
        self.alarm_cfg = cfg["alarm"]
        self.withheld = self._load_withheld(cfg["outbox"].get("withheld_file"))

    @staticmethod
    def _load_withheld(path):
        """One EPC URI per line. Events naming one of these are kept back."""
        if not path:
            return frozenset()
        with open(path) as fh:
            return frozenset(x.strip() for x in fh if x.strip())

    # ------------------------------------------------------- event builders
    def _base(self, kind, action, t, biz_step, disposition, read_point,
              biz_location=None):
        ev = {
            "type": kind,
            "action": action,
            "eventTime": iso_z(t),
            "eventTimeZoneOffset": self.offset,
            "bizStep": biz_step,
            "disposition": disposition,
            "readPoint": {"id": read_point},
        }
        if biz_location:
            ev["bizLocation"] = {"id": biz_location}
        ev["mil:app"] = APP
        return ev

    def tray_commissioned(self, uri, t):
        rp = self.commission_rp
        ev = self._base("ObjectEvent", "ADD", t, "commissioning", "active",
                        rp["sgln"], rp["biz_location"])
        ev["epcList"] = [uri]
        self._enqueue("COM", ev)

    def tray_received(self, uri, t, rp, order_no):
        ev = self._base("ObjectEvent", "OBSERVE", t, "receiving", "in_progress",
                        rp.sgln, rp.biz_location)
        ev["epcList"] = [uri]
        ev["bizTransactionList"] = [self._loan_order(order_no)]
        self._enqueue("RCV", ev)

    def case_unpacked(self, sscc_uri, t, rp):
        ev = self._base("AggregationEvent", "DELETE", t, "unpacking",
                        "in_progress", rp.sgln, rp.biz_location)
        ev["parentID"] = sscc_uri
        ev["childEPCs"] = []
        self._enqueue("RCV", ev)

    def tray_decontaminated(self, uri, t, rp):
        ev = self._base("ObjectEvent", "OBSERVE", t, "decontaminating",
                        "in_progress", rp.sgln, rp.biz_location)
        ev["epcList"] = [uri]
        self._enqueue("PRC", ev)

    INSPECTION = {
        "complete": "completeness_verified",
        "damaged": "damaged",
        "short": "awaiting_parts",
    }

    def tray_inspected(self, uri, t, rp, outcome):
        ev = self._base("ObjectEvent", "OBSERVE", t, "inspecting",
                        self.INSPECTION[outcome], rp.sgln, rp.biz_location)
        ev["epcList"] = [uri]
        self._enqueue("PRC", ev)

    def case_packed(self, sscc_uri, tray_uris, t, rp):
        ev = self._base("AggregationEvent", "ADD", t, "packing", "in_progress",
                        rp.sgln, rp.biz_location)
        ev["parentID"] = sscc_uri
        ev["childEPCs"] = sorted(tray_uris)
        self._enqueue("PCK", ev)

    def tray_shipped(self, uri, t, rp, order_no):
        # gone from the building: no bizLocation
        ev = self._base("ObjectEvent", "OBSERVE", t, "shipping", "in_transit",
                        rp.sgln)
        ev["epcList"] = [uri]
        ev["bizTransactionList"] = [self._loan_order(order_no)]
        self._enqueue("SHP", ev)

    @staticmethod
    def _loan_order(order_no):
        return {"type": "po", "bizTransaction":
                f"urn:epcglobal:cbv:bt:0871943000019:{order_no}"}

    def declare_error(self, event_id, reason, corrective_ids=()):
        """Retract an event already accepted: same event again, with errorDeclaration."""
        found = self.outbox.find_sent(event_id)
        if not found:
            raise KeyError(event_id)
        feed, body = found
        body["eventID"] = event_id
        body["errorDeclaration"] = {
            "declarationTime": iso_z(datetime.now(timezone.utc)),
            "reason": reason,
        }
        if corrective_ids:
            body["errorDeclaration"]["correctiveEventIDs"] = list(corrective_ids)
        self._enqueue(feed, body)

    # -------------------------------------------------------------- sending
    def _enqueue(self, feed, ev):
        named = set(ev.get("epcList", [])) | set(ev.get("childEPCs", []))
        state = "WITHHELD" if named & self.withheld else "PENDING"
        self.outbox.add(feed, ev, state)

    def _document(self, ev):
        return {
            "@context": [EPCIS_CONTEXT, {"mil": MIL_NS}],
            "type": "EPCISDocument",
            "schemaVersion": "2.0",
            "creationDate": iso_z(datetime.now(timezone.utc)),
            "epcisBody": {"eventList": [ev]},
        }

    def _send_row(self, row):
        row_id, feed, body, attempts = row
        ev = json.loads(body)
        if "eventID" not in ev:
            ev["eventID"] = f"urn:uuid:{uuid.uuid4()}"
        doc = json.dumps(self._document(ev))
        try:
            conn = http.client.HTTPSConnection(
                self.gw["host"], self.gw["port"],
                timeout=self.gw["timeout_s"], context=self.tls)
            conn.request("POST", self.gw["path"], body=doc, headers={
                "Content-Type": "application/ld+json",
                "GS1-EPCIS-Version": "2.0.0",
                "X-Feed": feed})
            resp = conn.getresponse()
            answer = resp.read()
            conn.close()
        except OSError as exc:
            log.info("row %d: %s", row_id, exc)
            self.outbox.retry_later(row_id, attempts)
            return
        if 200 <= resp.status < 300:
            self.outbox.sent(row_id, ev["eventID"], resp.getheader("GS1-Capture-ID"))
        elif 400 <= resp.status < 500 and resp.status not in (408, 429):
            self.outbox.rejected(row_id, answer[:300])
        else:
            self.outbox.retry_later(row_id, attempts)

    def _loop(self):
        while True:
            rows = self.outbox.due()
            for row in rows:
                self._send_row(row)
            if not rows:
                time.sleep(1)
                self.outbox.purge()

    def start(self):
        threading.Thread(target=self._loop, name="sender", daemon=True).start()

    # ---------------------------------------------------- health and alarms
    def heartbeat(self):
        conn = http.client.HTTPSConnection(
            self.gw["host"], self.gw["port"],
            timeout=self.gw["timeout_s"], context=self.tls)
        try:
            conn.request("POST", self.gw["heartbeat_path"], body=json.dumps(
                {"app": APP, "site": "FW1", "unsent": self.outbox.unsent()}),
                headers={"Content-Type": "application/json"})
            conn.getresponse().read()
        except OSError as exc:
            log.warning("heartbeat failed: %s", exc)
        finally:
            conn.close()

    def alarm(self, text):
        log.critical(text)
        with smtplib.SMTP(self.alarm_cfg["smtp_host"]) as s:
            s.sendmail(self.alarm_cfg["from"], self.alarm_cfg["to"],
                       f"Subject: TrayTrace alarm\n\n{text}\n")
```

## gateway\_staging\_capture\_FW1\_2026-10-13\_to\_15.jsonl

[Open the file](inputs/gateway_staging_capture_FW1_2026-10-13_to_15.jsonl) · JSON data, 2.6 MB

```
{"rx":"2026-10-13T10:42:32Z","capture":"S-883401","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:176a2875-8864-4929-abf0-9d03e4c28e95","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:31.993Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20310.6310"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:33Z","capture":"S-883402","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:6af1ac54-8690-4d93-aec1-b55219cddf0e","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:32.101Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20305.14091"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:33Z","capture":"S-883403","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:ea7dde82-5312-4d58-982d-30158089e0f0","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:31.541Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20125.33627"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:34Z","capture":"S-883404","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:bbfa7a85-d035-462c-b848-58f7503ad5ca","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:33.379Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:08541172.3012.11216"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:34Z","capture":"S-883405","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:593aa748-b7e1-4314-843f-695f966b8fd3","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:33.276Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20118.33414"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:35Z","capture":"S-883406","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:bfd7f30b-b1f3-462f-93fe-11c2bb445e33","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:33.906Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20210.1433"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:37Z","capture":"S-883407","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:2586784e-b6fb-49c8-b1af-f8fcad5d45a4","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:36.680Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0852004.17126.31583"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:37Z","capture":"S-883408","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:423c0412-0737-4e2f-9881-7307713e289c","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:36.858Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20210.19850"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:48Z","capture":"S-883409","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:08adbc51-dd38-4dd6-8579-acd38c1de589","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:46.796Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:08541172.3012.11216"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:50Z","capture":"S-883410","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:9469324c-e706-4e56-8c9c-ff034b16fdaf","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:50.018Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20125.33627"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:42:53Z","capture":"S-883411","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:efb93d00-4717-4303-9775-26959a2a81af","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:42:51.317Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0852004.17126.31583"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:43:02Z","capture":"S-883412","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:faf2c6e4-7052-4000-a161-11f42aab4dcd","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:43:00.303Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20125.33627"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:43:24Z","capture":"S-883413","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:243a4a14-b304-49c4-8d92-99d59642262c","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:43:22.451Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0852004.17126.31583"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:43:25Z","capture":"S-883414","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:e972b389-0598-4eae-9ac4-4785126fc234","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:43:23.410Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:08541172.3012.11216"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:43:31Z","capture":"S-883415","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:4afe93ec-2f58-4ee5-a01f-3612ba0b007a","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:43:29.915Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0852004.17126.31583"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:43:43Z","capture":"S-883416","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:3e488fb0-1119-4a70-a071-41f89583326f","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:43:42.373Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:08541172.3012.11216"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263112"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:43:58Z","capture":"S-883417","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:fc9bfecb-477e-4441-841a-2bba9ceb30d6","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:43:57.244Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20210.14349"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263114"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:43:59Z","capture":"S-883418","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:6e2d4ff9-a82c-4ac5-8134-c63a6b27e26c","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:43:58.870Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0852004.17144.12981"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263114"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:44:00Z","capture":"S-883419","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:8f940b2a-b10d-4d75-affd-0efb16e0d97f","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:43:58.637Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0871943.20125.14059"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263114"}],"mil:app":"TrayTrace/3.2.0"}}
{"rx":"2026-10-13T10:44:01Z","capture":"S-883420","feed":"RCV","status":202,"event":{"eventID":"urn:uuid:8b39c742-f368-489c-8f81-157d3b19eee3","type":"ObjectEvent","action":"OBSERVE","eventTime":"2026-10-13T10:44:00.359Z","eventTimeZoneOffset":"-05:00","epcList":["urn:epc:id:grai:0852004.17131.14146"],"bizStep":"receiving","disposition":"in_progress","readPoint":{"id":"urn:epc:id:sgln:0810063527.01.1"},"bizLocation":{"id":"urn:epc:id:sgln:0810063527.01.0"},"bizTransactionList":[{"type":"po","bizTransaction":"urn:epcglobal:cbv:bt:0871943000019:LO-263114"}],"mil:app":"TrayTrace/3.2.0"}}

… (the rest is in the original file)
```

## reader\_adapter.py

[Open the file](inputs/reader_adapter.py) · Python code, 5 KB

```
"""
TrayTrace 3.2.0 - reader_adapter.py
Reader layer. The rest of the application sees ReaderAdapter, TagRead and
AccessResult; LLRP stays in here.

Readers on site are Impinj Speedway R420 (dock doors) and R220 (benches).

J. Rojas
"""
from __future__ import annotations

import logging
import ssl
from dataclasses import dataclass, field
from datetime import datetime, timezone

from mil_llrp import LLRPClient, AccessSpec, ROSpec      # in-house LLRP 1.1 client

log = logging.getLogger("traytrace.reader")

LLRP_TLS_PORT = 5085
FCC_COUNTRY_CODE = 840
MAX_POWER_DBM = 32.5
MIN_POWER_DBM = 10.0
POWER_STEP_DB = 0.25

IMPINJ_VENDOR_ID = 25882
MODE_INDEX = {"dense_m4": 2, "dense_m8": 3}


class ReaderError(RuntimeError):
    pass


@dataclass(frozen=True)
class TagRead:
    epc_hex: str
    antenna: int
    rssi_dbm: float
    first_seen: datetime        # reader clock, UTC
    tid: str | None = None


@dataclass(frozen=True)
class AccessResult:
    ok: bool
    error_code: int | None = None
    data: str | None = None


@dataclass
class ReadPoint:
    id: str
    host: str
    antennas: list
    tx_power_dbm: float
    session: int
    mode: str
    sgln: str
    biz_location: str
    search: dict = field(default_factory=dict)


def power_index(dbm: float) -> int:
    """R420/R220 TransmitPowerLevelTable: index 1 = 10.00 dBm, 0.25 dB steps."""
    if not MIN_POWER_DBM <= dbm <= MAX_POWER_DBM:
        raise ReaderError(f"power {dbm} dBm outside reader table")
    return int(round((dbm - MIN_POWER_DBM) / POWER_STEP_DB)) + 1


class ReaderAdapter:
    def __init__(self, read_point: ReadPoint, tls: ssl.SSLContext):
        self.rp = read_point
        self._client = LLRPClient(read_point.host, LLRP_TLS_PORT, tls=tls)

    # ---------------------------------------------------------- connection
    def connect(self):
        self._client.connect()
        caps = self._client.get_capabilities()
        if caps.country_code != FCC_COUNTRY_CODE:
            raise ReaderError(
                f"{self.rp.id}: reader region {caps.country_code}, expected FCC")
        skew = abs((caps.utc_now - datetime.now(timezone.utc)).total_seconds())
        if skew > 1.0:
            raise ReaderError(f"{self.rp.id}: reader clock off by {skew:.2f} s")
        log.info("%s connected, fw %s, %d channel hop table",
                 self.rp.id, caps.firmware, caps.hop_channels)

    def close(self):
        self._client.close()

    # ----------------------------------------------------------- inventory
    def inventory(self, seconds: float, power_dbm: float | None = None,
                  custom: dict | None = None) -> list[TagRead]:
        """One timed inventory on every antenna of the read point."""
        dbm = self.rp.tx_power_dbm if power_dbm is None else power_dbm
        spec = ROSpec(
            antennas=self.rp.antennas,
            transmit_power_index=power_index(dbm),
            mode_index=MODE_INDEX[self.rp.mode],
            session=self.rp.session,
            duration_ms=int(seconds * 1000),
            report=("EPC", "AntennaID", "PeakRSSI", "FirstSeenTimestampUTC"),
        )
        for name, val in (custom or {}).items():
            spec.add_custom(IMPINJ_VENDOR_ID, name, val)
        reads = []
        for r in self._client.run(spec):
            reads.append(TagRead(r.epc.upper(), r.antenna_id, r.peak_rssi,
                                 r.first_seen_utc))
        log.debug("%s %.2f dBm %.1f s -> %d reports",
                  self.rp.id, dbm, seconds, len(reads))
        return reads

    # -------------------------------------------------------------- access
    def read_tid(self, epc_hex: str) -> str:
        res = self._access(AccessSpec.read(epc_hex, bank=2, word=0, count=6))
        if not res.ok:
            raise ReaderError(f"TID read failed, code {res.error_code}")
        return res.data

    def read_epc(self, tid: str) -> str:
        res = self._access(AccessSpec.read_by_tid(tid, bank=1, word=2, count=6))
        if not res.ok:
            raise ReaderError(f"EPC read-back failed, code {res.error_code}")
        return res.data.upper()

    def write_epc(self, tid: str, epc_hex: str, access_pwd: int) -> AccessResult:
        return self._access(AccessSpec.write_by_tid(
            tid, bank=1, word=2, data=epc_hex, password=access_pwd))

    def write_passwords(self, tid: str, kill_pwd: int, access_pwd: int,
                        current_pwd: int = 0) -> AccessResult:
        data = f"{kill_pwd:08X}{access_pwd:08X}"
        return self._access(AccessSpec.write_by_tid(
            tid, bank=0, word=0, data=data, password=current_pwd))

    def lock(self, tid: str, payload: int, access_pwd: int) -> AccessResult:
        """payload: 20-bit Gen2 Lock payload, sent as is."""
        return self._access(AccessSpec.lock_by_tid(
            tid, payload=payload & 0xFFFFF, password=access_pwd))

    def _access(self, spec) -> AccessResult:
        r = self._client.access(spec)
        return AccessResult(r.success, r.tag_error_code, r.data)
```

## traytrace.yaml

[Open the file](inputs/traytrace.yaml) · YAML, 3 KB

```
# TrayTrace 3.2.0 - production settings, edge server FW1-EDGE-02
# Maumee Instrument Logistics, Taylor Street
# last change 2026-10-12 JR  (3.2.0 cut-over, Gateway = Pike Lake staging)

site:
  code: FW1
  utc_offset: "-05:00"          # Eastern

# GS1 company prefixes on the trays and labels we handle
company_prefixes:
  - "0871943"                   # Pike Lake Orthopaedics
  - "0852004"                   # Pike Lake Trauma (Blue Heron sets)
  - "08541172"                  # Pike Lake Sports Medicine
  - "0810063527"                # Maumee (SSCC labels)

read_points:
  DD1:
    host: 10.20.4.11
    antennas: [1, 2, 3, 4]
    tx_power_dbm: 30.0
    session: 1
    mode: dense_m4
    sgln: "urn:epc:id:sgln:0810063527.01.1"
    biz_location: "urn:epc:id:sgln:0810063527.01.0"
  DD2:
    host: 10.20.4.12
    antennas: [1, 2, 3, 4]
    tx_power_dbm: 28.0
    session: 1
    mode: dense_m4
    sgln: "urn:epc:id:sgln:0810063527.01.2"
    biz_location: "urn:epc:id:sgln:0810063527.01.0"
  COMM:
    host: 10.20.4.21
    antennas: [1]
    tx_power_dbm: 18.0
    session: 1
    mode: dense_m8
    sgln: "urn:epc:id:sgln:0810063527.02.1"
    biz_location: "urn:epc:id:sgln:0810063527.02.0"
  DECON:
    host: 10.20.4.22
    antennas: [1]
    tx_power_dbm: 20.0
    session: 1
    mode: dense_m8
    sgln: "urn:epc:id:sgln:0810063527.03.1"
    biz_location: "urn:epc:id:sgln:0810063527.03.0"
  INSP:
    host: 10.20.4.23
    antennas: [1, 2]
    tx_power_dbm: 20.0
    session: 1
    mode: dense_m8
    sgln: "urn:epc:id:sgln:0810063527.03.2"
    biz_location: "urn:epc:id:sgln:0810063527.03.0"
  PACK:
    host: 10.20.4.24
    antennas: [1, 2]
    tx_power_dbm: 20.0
    session: 1
    mode: dense_m8
    sgln: "urn:epc:id:sgln:0810063527.04.1"
    biz_location: "urn:epc:id:sgln:0810063527.04.0"

capture:
  dwell_s: 2.0
  pass_clear_s: 4.0
  dedup_window_s: 120
  stack_light: 10.20.4.40
  doors:
    - {read_point: DD1, feed: RCV, photo_eye: "10.20.4.41:1"}
    - {read_point: DD2, feed: SHP, photo_eye: "10.20.4.41:2"}

commissioning:
  station: COMM
  log_file: /var/lib/traytrace/commissioning_log.csv

gateway:
  host: epcis-staging.pikelakeortho.com
  port: 8443
  path: /v2/capture
  heartbeat_path: /v2/supplier/heartbeat
  heartbeat_s: 300
  timeout_s: 10
  tls_min_version: "1.2"
  verify_server: true
  ca_file: /etc/traytrace/pki/pikelake-ca.pem
  client_cert: /etc/traytrace/pki/fw1-edge-02.pem
  client_key_env: TRAYTRACE_CLIENT_KEY_FILE

outbox:
  file: /var/lib/traytrace/outbox.db
  max_rows: 16000
  max_attempts: 12
  backoff_cap_s: 900
  keep_sent_days: 14
  withheld_file:

alarm:
  smtp_host: 10.20.1.5
  from: traytrace@maumeeinstrument.com
  to: [fw1-ops@maumeeinstrument.com]

logging:
  file: /var/log/traytrace/traytrace.log
  level: INFO
  retention_days: 90
```
