# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EA-STD-07\_Event\_Integration\_Standard\_r4.pdf

[Open the file](inputs/EA-STD-07_Event_Integration_Standard_r4.pdf) · PDF, 10 KB

```
--- page 1 of 3 ---
Harpeth Motor Freight, Inc.  |  EA-STD-07 rev 4  |  Internal
Page 1
Event Integration Standard
EA-STD-07, revision 4. Effective 1 October 2026. Owner: Enterprise Architecture (S. Schultz). Applies to every
solution that publishes to or reads from the enterprise event backbone.
1. Principles
Producers publish what happened and do not know who reads it. Consumers keep their own position and can be
stopped, rebuilt or replayed on their own. Delivery is at least once; anything that must not happen twice is made
safe at the consumer. A system of record is updated only through its own interface.
2. What goes to the Board
An architecture description in Word, with its diagrams in the document, and the supporting workbook in Excel. The
description covers the following, in this order.
Section
Content
A. Context
The solution, its users and every system it touches, on one diagram. Scope in and out.
B. Logical architecture
Components and what each is responsible for, the streams between them, and one diagram.
C. Interfaces and streams
Summary of which interfaces are replaced, kept and dropped, and the stream list. Full tables
go in the workbook.
D. Event model
The canonical event, field by field, and how each source maps to it, including identifiers, time
and event type.
E. Runtime behavior
Sequence diagrams for the normal path and for each abnormal path the requirements call out.
F. Deployment
What runs on which host at which site, on one diagram and in a table. Network zones and
connections that cross them.
G. Sizing
Results, with the constraint that governs each one. Arithmetic goes in the workbook as live
formulas.
H. Failure behavior
For each component and site: what is lost, what the users see, how it recovers, how long it
takes.
I. Security
Trust boundaries, authentication, access to streams, handling of restricted data.
J. Decisions and risks
Each significant decision, the alternative turned down and why. Risks that remain.
K. Traceability
Every requirement and where the design meets it.
The workbook has three parts: interface disposition (one row per interface in the inventory), stream catalog, and
sizing.
3. Stream names
Topics are named:
<domain>.<dataset>.<class>.v<major>
in lower case, singular, with no system or vendor names. Domains in use: shipment, dock, pickup, fleet,
linehaul, document. Classes:
Class
Use
Cleanup
raw
The source message as received, plus envelope. One topic per source dataset.
delete, by time
core
Canonical events for general use.
delete, by time
state
Latest value per key, for lookup and joins.
compact
dlq
Messages that could not be processed. One per processing component.
delete, 14 days

--- page 2 of 3 ---
Harpeth Motor Freight, Inc.  |  EA-STD-07 rev 4  |  Internal
Page 2
A minor, backward-compatible schema change keeps the version number. Anything else is a new major version
and a new topic. Schemas are Avro, held in the schema registry, with compatibility set to BACKWARD.
4. Required envelope
Every message carries these attributes. The business part of the event is designed by the solution.
Attribute
Meaning
event_id
UUID. The same source event always gives the same event_id, however many times it is received.
event_type
Code from the solution's event list.
occurred_at
When it happened, UTC, to the millisecond where the source has it.
local_offset
Offset from UTC at the place it happened.
received_at
When the backbone took it in, UTC.
source_system
Short system code.
source_ref
The source's own key for the message.
correlation_id
Set where one source event gives rise to several.
5. Durability classes
Class
Rule
1. Business critical
An acknowledged write exists at two sites or more. The stream stays readable and writable with
any one site down. Producers wait for the acknowledgment.
2. Telemetry
May lose up to one minute of data when a site is lost. Stays readable and writable with any one
site down.
Shipment, dock, pickup, linehaul and document streams are class 1. Fleet geofence events are class 1. Fleet
positions are class 2.
6. Sizing rules
Quantity
Rule
Design rate
Measured peak hour x growth to the design horizon x 1.5 for peaks inside the hour. Also used for
backlog and catch-up rates.
Storage per replica
Projected average daily bytes x retention days, plus 10% for indexes and open segments. Source
messages at measured size. Canonical events at 1,000 bytes each. Use no more than 60% of a
data volume.
Partitions
3, 6, 12 or 24. The smallest of these that gives the slowest consumer enough parallel workers at
the design rate. Never more than one worker per partition. Streams that are joined have the same
key and the same partition count.
Broker throughput
Plan on 10 MB/s in per broker on the standard large host.
Consumer rate
Measured or agreed calls per second per worker. No credit for batching unless the target supports
it.
7. Network and security
Broker listeners are reachable only from the server networks at NDC, SMY and CHA. Terminals, vendor clouds and
customers never connect to a broker. They come in through the integration gateway over HTTPS.

--- page 3 of 3 ---
Harpeth Motor Freight, Inc.  |  EA-STD-07 rev 4  |  Internal
Page 3
Connection
Authentication
Terminal edge server to gateway
Mutual TLS, one certificate per terminal
Vendor webhook to gateway
TLS, signed payload (HMAC-SHA256), vendor address list
Service to broker
TLS with a client certificate per service; topic ACLs, read and write granted
separately
Outbound to a customer endpoint
TLS 1.2 or later, signed payload, through the outbound proxy at NDC or SMY
Restricted fields (driver identity, signer name, signature image) are not put in a core topic for general use. Where a
consumer is entitled to one, it goes in a separate core topic that only that consumer can read, tied back by event_id.
Raw topics are readable only by the component that normalizes them and by named support staff.
8. Approved platform
Decided by the Board and not reopened per solution.
Function
Product
Decision
Event backbone
Apache Kafka 3.9 (KRaft), with schema registry and Kafka
Connect, vendor-supported subscription
ADR-0041, Jul 2026
Stream processing and services
Java 21, Kafka Streams; run as containers under Podman on
RHEL 9. No Kubernetes.
ADR-0042, Jul 2026
Operational database for new
services
PostgreSQL 16 with Patroni and etcd
ADR-0036, Feb 2026
Gateway and load balancing
Existing integration gateway and load balancer pairs at NDC
and SMY
ADR-0029, 2024
Metrics and alerting
Prometheus, Grafana, existing on-call tool
ADR-0038, Mar 2026
KRaft controllers run on hosts separate from brokers in production. The vendor supports controllers, Connect
workers, services and etcd sharing the small host size. Brokers and PostgreSQL data nodes each need a large
host to themselves. The Prometheus and Grafana servers are the shared ones at NDC and SMY and take nothing
from a solution's hosts.
9. Diagrams
Drawn boxes and lines with a key. Every line is labeled with what it carries and how (for example scan events,
HTTPS/mTLS). Arrows point the way the data moves. Text is legible when the page is printed on letter paper.
Revision history
Rev
Date
Change
1
Mar 2024
First issue (message queue pattern)
2
Nov 2024
Security section rewritten
3
Aug 2026
Rewritten for Kafka after ADR-0041
4
1 Oct 2026
Durability classes and sizing rules added; contents list for Board submissions fixed
```

## SVE\_Requirements\_v1.2.docx

[Open the file](inputs/SVE_Requirements_v1.2.docx) · Word document, 41 KB

#### Shipment Visibility Events (SVE): Solution Requirements

Version 1.2, approved. Sponsor: Raymond Cook, VP Linehaul and Dock Operations. Product owner: Delia Wong, Customer Technology.

| **Version** | **Date**    | **Change**                                                                                                    |
|-------------|-------------|---------------------------------------------------------------------------------------------------------------|
| **1.0**     | 6 Nov 2026  | First issue for review                                                                                        |
| **1.1**     | 20 Nov 2026 | Event list cut from 19 to 14; CSV customers moved to webhook; driver and signer data rules added (P. Edwards) |
| **1.2**     | 4 Dec 2026  | Figures agreed at the 3 December workshop. Signed off by R. Cook, D. Wong, I. Bergstrom                       |

##### 1. Background

Harpeth Motor Freight moves about 5,500 shipments a day averaged over the week through 26 terminals. What a customer sees of a shipment is assembled from a chain of scheduled file jobs: the source system drops a file, FreightDesk picks it up and posts it, and a second job extracts from FreightDesk for everyone downstream. In October a delivery took 26 minutes (95th percentile) to show on MyHarpeth and 43 minutes to leave as an EDI 214. When one job in the chain is late, everything behind it is late, and nobody downstream knows.

SVE replaces that chain with one stream of shipment events that every system reads for itself.

##### 2. Requirements

| **ID**    | **Requirement**                                                                                                                                                                                                                                                                                                                                                                           |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **SV-01** | Every event in Table 2 is published to the event backbone once, in one canonical form. Consumers read it from the backbone and not from each other.                                                                                                                                                                                                                                       |
| **SV-02** | Scope. An active interface is in scope if its payload is any of: handling-unit scans; pickup, stop or delivery events; trailer arrival or departure; tractor or trailer position; shipment dimensions; BOL/POD document index; shipment or trailer-load status. Interfaces in scope are replaced. All other active interfaces stay as they are, and retired ones are not carried forward. |
| **SV-03** | FreightDesk remains the system of record for the shipment. Nothing updates its tables except its own programs and the FreightDesk posting API.                                                                                                                                                                                                                                            |
| **SV-04** | No change to FreightDesk programs and no database triggers. Events that originate in FreightDesk are read from the Db2 journal.                                                                                                                                                                                                                                                           |
| **SV-05** | For any one shipment, current status follows the time the event happened. An event that arrives late is added to the history and never turns the current status back.                                                                                                                                                                                                                     |
| **SV-06** | A customer is never sent the same event twice, whether by EDI 214, webhook or notice, including after a failover or a replay.                                                                                                                                                                                                                                                             |
| **SV-07** | Time from the event happening to the consumer having it, 95th percentile, is as in Table 1.                                                                                                                                                                                                                                                                                               |
| **SV-08** | Terminal offline. A terminal that loses all WAN keeps scanning for at least 12 hours at its busiest, at projected volume. When the link returns its backlog reaches the backbone within 30 minutes and takes no more than 1 Mbps while doing so.                                                                                                                                          |
| **SV-09** | Day-end. FreightDesk cannot accept postings from 01:00 to 03:00 Central every night. Other consumers keep receiving events through that window. Everything held for FreightDesk is posted by 04:00, together with whatever arrives in that last hour, so that morning inbound planning starts on a true picture.                                                                          |
| **SV-10** | Site loss. With any one site lost, no event already acknowledged to its sender is lost, and the backbone, the status store and all customer outputs are working again within 15 minutes. No single host failure stops any function. FreightDesk itself is excluded: its role swap to Smyrna is covered by the IBM i recovery plan, and SVE holds its postings until it is back.           |
| **SV-11** | Replay. Canonical events are kept on the backbone for 35 days and source (raw) events for 7 days. Any consumer can be re-run from either without affecting the others.                                                                                                                                                                                                                    |
| **SV-12** | Growth. Volumes grow 9% a year. Design for three years from the October 2026 counts.                                                                                                                                                                                                                                                                                                      |
| **SV-13** | Driver identity (name, driver ID) never leaves the source topic. The signed-by name on a delivery goes to FreightDesk and MyHarpeth only.                                                                                                                                                                                                                                                 |
| **SV-14** | MyHarpeth reads current status and full event history through a status API: 300 ms at the 95th percentile, for every open shipment and for 90 days after delivery.                                                                                                                                                                                                                        |
| **SV-15** | A trailer arrival or departure becomes an event on every shipment on the linehaul manifest the trailer is running on.                                                                                                                                                                                                                                                                     |
| **SV-16** | Operations can see, per source and per consumer, how far behind it is, and can inspect and resend an event that was rejected.                                                                                                                                                                                                                                                             |

**Table 1. End-to-end time, event to consumer (95th percentile)**

| **Consumer**           | **Target** | **Measured when**                             |
|------------------------|------------|-----------------------------------------------|
| **MyHarpeth portal**   | 60 seconds | Customer's open page shows it                 |
| **FreightDesk**        | 2 minutes  | Posting API has accepted it (outside day-end) |
| **Customer webhook**   | 2 minutes  | Customer endpoint has answered 2xx            |
| **LinePlan**           | 2 minutes  | Row is in LinePlan                            |
| **EDI 214**            | 5 minutes  | TransLink has transmitted it                  |
| **Notify (email/SMS)** | 5 minutes  | Handed to the mail or SMS carrier             |
| **ClaimDesk, HDW**     | 15 minutes | Row is loaded                                 |

**Table 2. Events and who takes them**

| **Code** | **Event**               | **Source event**            | **Freight-Desk** | **My-Harpeth** | **EDI 214** | **Web-hook** | **Notify** | **Line-Plan** | **Claim-Desk** | **HDW** |
|----------|-------------------------|-----------------------------|------------------|----------------|-------------|--------------|------------|---------------|----------------|---------|
| **E01**  | PRO created             | FreightDesk PRO_CREATE      | –                | Y              | XB          | Y            | –          | –             | –              | Y       |
| **E02**  | Picked up               | StopMate PICKUP_COMPLETE    | Y                | Y              | AF          | Y            | –          | Y             | –              | Y       |
| **E03**  | Handling unit unloaded  | DockTrak HU_UNLOAD          | Y                | –              | –           | –            | –          | –             | –              | Y       |
| **E04**  | Handling unit loaded    | DockTrak HU_LOAD            | Y                | –              | –           | –            | –          | Y             | –              | Y       |
| **E05**  | Handling unit exception | DockTrak HU_EXCEPTION       | Y                | –              | –           | –            | –          | –             | Y              | Y       |
| **E06**  | Departed terminal       | RoadSense GEOFENCE_EXIT     | Y\*              | Y              | P1          | Y            | –          | Y             | –              | Y       |
| **E07**  | Arrived at terminal     | RoadSense GEOFENCE_ENTER    | Y\*              | Y              | X4          | Y            | –          | Y             | –              | Y       |
| **E08**  | Out for delivery        | StopMate OUT_FOR_DELIVERY   | Y                | Y              | X6          | Y            | Y          | –             | –              | Y       |
| **E09**  | Arrived at consignee    | StopMate STOP_ARRIVE        | Y                | Y              | X1          | Y            | –          | –             | –              | Y       |
| **E10**  | Delivered               | StopMate DELIVERED          | Y                | Y              | D1          | Y            | Y          | –             | Y              | Y       |
| **E11**  | Delivery exception      | StopMate DELIVERY_EXCEPTION | Y                | Y              | AP          | Y            | Y          | –             | Y              | Y       |
| **E12**  | Dimensions captured     | CubeStation DIM_CAPTURE     | Y                | –              | –           | –            | –          | Y             | –              | Y       |
| **E13**  | Document indexed        | PaperTrail DOC_INDEXED      | Y                | Y              | –           | –            | –          | –             | Y              | Y       |
| **E14**  | Status changed by user  | FreightDesk STATUS_USER     | –                | Y              | AB†         | Y            | –          | –             | Y              | Y       |

EDI column shows the AT7 status code to send. \* Posted once per trailer, not once per shipment. † Only when the user sets a delivery appointment; other user status changes do not go out by EDI. EDI and webhook go only to customers who have subscribed.

Tractor position pings (RoadSense POSITION) are not shipment events. LinePlan and HDW take them from their own stream.

##### 3. Not in this release

- Estimated arrival prediction

- Inbound tenders, pickup requests, rating, invoicing

- Customer onboarding to webhooks

- Migration and cutover plan (K. Vargas, separate document)

## SVE\_Workshop\_Notes\_2026-12-03.docx

[Open the file](inputs/SVE_Workshop_Notes_2026-12-03.docx) · Word document, 39 KB

#### SVE design workshop: notes and agreed facts

Thursday 3 December 2026, 8:30 to 11:45, Elm Hill conference room B. Notes by Kai Vargas, circulated 7 December with corrections from Isabella and Lawrence included.

Present: Raymond Cook, Delia Wong, Isabella Bergstrom, Tyler Olson, Lawrence Garza, Pedro Edwards, Kai Vargas. Shirley Schultz joined for the last hour.

##### 1. FreightDesk (Isabella)

- Runs on IBM i 7.5 in Nashville, replicated to a standby at Smyrna. A role swap takes two to three hours. Journal sequence numbers are different on the two copies, so after a swap the journal reader has to restart by timestamp, with some overlap.

- Journal reader to backbone: allow 5 seconds. The Db2 for i journal connector in our Kafka subscription was proved against the test LPAR in September.

- All writes go through the posting API. One event per call, 400 ms a call at the 95th percentile, so plan on 2.5 calls a second per session. The subsystem allows 16 sessions; 4 of those stay reserved for pickup requests from MyHarpeth.

- The API takes the time the event happened and keeps history in that order. An older event does not replace a newer current status. It does not check for duplicates, but there is a 36-character external reference on every posting that can be looked up before posting.

- Arrivals and departures are posted once per trailer manifest. FreightDesk rolls them down to the PROs itself.

- The journal shows everything, including what our own interfaces post. Interface postings run under user profiles starting IFC; the new poster will run as IFCSVE. STATUS_USER and STATUS_IFC in the counts are split on that.

- Day-end is 01:00 to 03:00 Central, seven nights a week. The API returns 503 during it. The journal can still be read all through it. Users keep working and manifests keep closing; only the API is shut.

##### 2. Docks (Tyler)

- Each terminal has one edge server running DockTrak on SQL Server Express. Handhelds write a scan to it within 2 seconds. The ScanLog table has an ever-increasing ScanID and keeps 30 days of scans.

- We can put a small forwarder service on the edge server. No change to DockTrak itself. The vendor supports read access to ScanLog.

- ScanTime is the terminal's local clock with no zone. Terminals are in both Central and Eastern. The edge server's own time zone is set correctly.

- CubeStation, at the eight terminals that have it, drops one CSV line per shipment in a folder on the same edge server within 5 seconds.

- When a terminal has been offline, scans arrive late and in a lump. Today that makes shipments jump back to an earlier status.

##### 3. Vendor clouds (Kai)

- StopMate sends webhooks, 8 seconds at the 95th percentile. It retries for 24 hours until it gets a 2xx, and it does send the same message twice now and then. Every message has its own UUID.

- RoadSense sends geofence webhooks, 20 seconds at the 95th percentile, for trailers in the linehaul group only, and positions in batches. It retries for 6 hours. After that the events can be pulled from its REST API for 72 hours.

- RoadSense knows the trailer. It has no idea which PROs are on it. FreightDesk does, from the linehaul manifest (manifest close and manifest PRO lines in the journal). The manifest is closed before the trailer leaves the yard (status C) and stays at C until the trailer is broken at the next terminal (status B). A trailer has only one manifest at C at a time.

##### 4. Consumers (Delia, Kai)

- MyHarpeth will call the new status API. Open pages refresh every 15 seconds.

- TransLink polls its inbound folder every 120 seconds and we cannot change that before the renewal. Mapping and transmission add 40 seconds. It is clustered across Nashville and Smyrna and fails over in about 5 minutes; the inbound folder is on the replicated share.

- TransLink transmits whatever is in the folder. If we give it the same status twice, the customer gets it twice.

- PaperTrail writes an index row to its SQL Server within 5 seconds of the scan. It already has change data capture turned on.

- Customer webhook endpoints: allow 5 seconds for the answer. Forty-one customers have asked, including the three on the CSV status file. One slow or dead endpoint must not hold up the others.

- LinePlan, ClaimDesk and HDW are SQL Server databases and will take rows through a connector. Notify has a REST API.

##### 5. Sites, hosts and network (Lawrence)

- Three sites: Nashville data center (NDC), Smyrna colocation (SMY) and the equipment room at the Chattanooga terminal (CHA). Twelve hosts are reserved for SVE; see sites_and_hosts.xlsx. That is the whole allocation for 2027, so the design has to fit on them.

- Terminals reach NDC and SMY over SD-WAN. They do not route to CHA. The integration gateway runs active at both NDC and SMY behind one DNS name, with a 60-second failover. Internet traffic lands only there.

- CHA has rack space and good power but no internet edge and no load balancer. It already holds the SQL cluster witness.

##### 6. Counts (Kai)

- The counts file is the week of 19 to 25 October 2026, our heaviest week of the year so far. Hours are the start of the hour in Central time. Terminal is filled in only for systems that live at a terminal. An hour with nothing to count has no row. avg_bytes is the size of the source message.

- LH_MANIFEST_CLOSE is one per linehaul manifest. LH_MANIFEST_PRO is one per shipment line on it.

##### 7. Agreed at the end

- Ingest rejects nothing silently. What cannot be read or matched is parked where Operations can see it and resend it.

- Pedro's rule on driver and signer data goes into the requirements as SV-13.

- The architecture goes to the Architecture Review Board on Thursday 17 December. Gary chairs.

## current\_state\_status\_interfaces.png

[Open the file](inputs/current_state_status_interfaces.png) · picture, 216 KB

Picture, 1537 x 946 pixels (216 KB).

## event\_counts\_2026-10-19\_to\_2026-10-25.csv

[Open the file](inputs/event_counts_2026-10-19_to_2026-10-25.csv) · CSV table, 656 KB

| hour\_start\_ct | source\_system | event\_type | terminal | msg\_count | avg\_bytes |
|---|---|---|---|---|---|
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | NSH | 544 | 216 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | NSH | 564 | 222 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_EXCEPTION | NSH | 10 | 271 |
| 2026-10-19 00:00 | CUBESTATION | DIM\_CAPTURE | NSH | 28 | 186 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | MEM | 492 | 215 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | MEM | 415 | 217 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_EXCEPTION | MEM | 11 | 268 |
| 2026-10-19 00:00 | CUBESTATION | DIM\_CAPTURE | MEM | 22 | 189 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | ATL | 438 | 217 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | ATL | 447 | 222 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_EXCEPTION | ATL | 3 | 270 |
| 2026-10-19 00:00 | CUBESTATION | DIM\_CAPTURE | ATL | 31 | 188 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | LOU | 416 | 213 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | LOU | 324 | 220 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_EXCEPTION | LOU | 5 | 264 |
| 2026-10-19 00:00 | CUBESTATION | DIM\_CAPTURE | LOU | 32 | 182 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | BHM | 344 | 214 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | BHM | 296 | 221 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_EXCEPTION | BHM | 6 | 266 |
| 2026-10-19 00:00 | CUBESTATION | DIM\_CAPTURE | BHM | 16 | 187 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | KNX | 306 | 217 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | KNX | 247 | 214 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_EXCEPTION | KNX | 4 | 270 |
| 2026-10-19 00:00 | CUBESTATION | DIM\_CAPTURE | KNX | 11 | 189 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | CLT | 20 | 214 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | CLT | 25 | 220 |
| 2026-10-19 00:00 | CUBESTATION | DIM\_CAPTURE | CLT | 5 | 186 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | IND | 33 | 214 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | IND | 27 | 224 |
| 2026-10-19 00:00 | CUBESTATION | DIM\_CAPTURE | IND | 6 | 189 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | CIN | 29 | 211 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | CIN | 27 | 220 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | STL | 31 | 214 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | STL | 24 | 220 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | CHT | 18 | 215 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | CHT | 24 | 220 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | HSV | 16 | 213 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | HSV | 28 | 221 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | LIT | 18 | 209 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | LIT | 29 | 223 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | JAN | 20 | 213 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | JAN | 24 | 218 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_EXCEPTION | JAN | 1 | 272 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | GSP | 19 | 213 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | GSP | 17 | 220 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | GSO | 15 | 213 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | GSO | 19 | 219 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | LEX | 12 | 215 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | LEX | 19 | 226 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | EVV | 13 | 217 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | EVV | 17 | 225 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | MGM | 12 | 211 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | MGM | 9 | 222 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | MOB | 16 | 214 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | MOB | 14 | 218 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | TRI | 12 | 216 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | TRI | 6 | 224 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_UNLOAD | MCN | 4 | 213 |
| 2026-10-19 00:00 | DOCKTRAK | HU\_LOAD | MCN | 6 | 219 |

… (14,075 more rows in the original file)

## interface\_inventory.xlsx

[Open the file](inputs/interface_inventory.xlsx) · Excel workbook, 11 KB

**Sheet: Interfaces**

| Interface inventory |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Integration team. Last reviewed 30 Nov 2026 (K. Vargas). Volumes are daily averages for October 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Name | Source | Target | Payload | Method | Schedule | Format | Avg records per day | Status | Owner | Since | Notes |
| IF-001 | Inbound tenders and BOLs | TransLink | FreightDesk | EDI 204 tenders, 211 bills of lading | File drop to IFS | Every 5 min | Fixed width | 2900 | Active | K. Vargas | 2014 |   |
| IF-002 | Web pickup requests | MyHarpeth | FreightDesk | Pickup requests | Posting API | On demand | JSON | 1450 | Active | D. Wong | 2021 | Uses the reserved API sessions |
| IF-003 | Dock scans | DockTrak | FreightDesk | Handling-unit scans (load, unload, exception) | SFTP from each terminal | Every 15 min | Fixed width | 107000 | Active | T. Olson | 2016 | 26 jobs, one per terminal. Re-sends the whole file if the transfer drops |
| IF-004 | Dock scan history | DockTrak | HDW | Handling-unit scans | SSIS pull from each edge server | Nightly 04:30 | SQL | 107000 | Active | T. Olson | 2018 | Skips a terminal if it is offline; caught up the next night |
| IF-005 | Dock scans to old tracking site | DockTrak | WebTrace | Handling-unit scans | FTP | Hourly | CSV |   | Retired | T. Olson | 2012 | WebTrace shut down May 2021 |
| IF-006 | Load plans and route guide | FreightDesk | DockTrak | Load plan by door, route guide | SFTP to each terminal | Every 30 min | CSV | 5200 | Active | T. Olson | 2016 |   |
| IF-007 | Stop events | StopMate | FreightDesk | Pickup, stop and delivery events | REST poll | Every 10 min | JSON | 21200 | Active | K. Vargas | 2020 |   |
| IF-008 | Delivery and signature to portal | StopMate | MyHarpeth | Delivery events with signed-by name | REST poll | Every 10 min | JSON | 5100 | Active | D. Wong | 2021 | Built so the portal would not wait for FreightDesk. The two sometimes disagree |
| IF-009 | Route dispatch | FreightDesk | StopMate | Pickup and delivery route assignments | REST | Event (queue) | JSON | 10900 | Active | K. Vargas | 2020 |   |
| IF-010 | Driver hours, city | StopMate | PeopleWorks | Clock in/out | SFTP | Nightly 23:30 | CSV | 640 | Active | K. Vargas | 2020 | Payroll |
| IF-011 | Linehaul arrivals and departures | RoadSense | FreightDesk | Trailer arrival and departure | REST poll | Every 15 min | JSON | 900 | Active | K. Vargas | 2019 | Trailer number is reformatted in the job |
| IF-012 | Tractor positions to planning | RoadSense | LinePlan | Tractor position | REST poll | Every 5 min | JSON | 98000 | Active | K. Vargas | 2019 | Takes every third or fourth ping |
| IF-013 | Position history | RoadSense | HDW | Tractor and trailer position | SFTP | Nightly 02:15 | CSV (gz) | 355000 | Active | K. Vargas | 2019 |   |
| IF-014 | Satellite trailer tracking | TrakSat | FreightDesk | Trailer position | Serial gateway | Every 30 min | ASCII |   | Retired | K. Vargas | 2009 | Replaced by RoadSense 2019 |
| IF-015 | Dimensions | CubeStation | FreightDesk | Shipment dimensions and weight | SFTP | Hourly | CSV | 2600 | Active | T. Olson | 2022 | 8 terminals |
| IF-016 | Rates back to shipment | RateWorks | FreightDesk | Rated charges | DB2 stored procedure | Event (queue) | SQL | 5500 | Active | I. Bergstrom | 2015 |   |
| IF-017 | Shipments for rating | FreightDesk | RateWorks | Shipment header for rating | Data queue | Event (queue) | Binary | 5900 | Active | I. Bergstrom | 2015 | Re-rates included |
| IF-018 | Document index to FreightDesk | PaperTrail | FreightDesk | BOL/POD document index | SFTP | Every 30 min | CSV | 11100 | Active | I. Bergstrom | 2017 |   |
| IF-019 | Document index to portal | PaperTrail | MyHarpeth | BOL/POD document index | SSIS | Hourly | SQL | 11100 | Active | D. Wong | 2021 | Index only. Portal fetches the image from PaperTrail when the customer opens it, and that stays |
| IF-020 | Outbound invoices | RateWorks | TransLink | EDI 210 freight invoices | File drop | Nightly 22:00 | Fixed width | 4100 | Active | K. Vargas | 2014 |   |
| IF-021 | Status to portal | FreightDesk | MyHarpeth | Shipment status | SQL extract | Every 15 min | SQL | 41000 | Active | D. Wong | 2021 |   |
| IF-022 | Status for EDI 214 | FreightDesk | TransLink | Shipment status | File drop | Every 30 min | Fixed width | 23500 | Active | K. Vargas | 2014 | 138 trading partners. Layout SF214IN |
| IF-023 | Status to warehouse | FreightDesk | HDW | Shipment status | SSIS | Nightly 03:30 | SQL | 66000 | Active | I. Bergstrom | 2018 | Waits for day-end |
| IF-024 | Customer notices | FreightDesk | Notify | Out-for-delivery, delivered and exception status | SQL extract | Every 30 min | CSV | 3800 | Active | D. Wong | 2021 |   |
| IF-025 | Status by fax | FreightDesk | Fax gateway | Shipment status | Spool file | Hourly | Text |   | Retired | K. Vargas | 2006 | Last customer moved off in 2021 |
| IF-026 | Status for claims | FreightDesk | ClaimDesk | Delivered and exception status | SQL extract | Nightly 03:45 | SQL | 2300 | Active | I. Bergstrom | 2019 |   |
| IF-027 | Trailer load status | FreightDesk | LinePlan | Trailer-load status (pieces and weight loaded) | SQL extract | Every 15 min | SQL | 8600 | Active | I. Bergstrom | 2019 |   |
| IF-028 | Revenue posting | FreightDesk | Ledger | Daily revenue journal | File drop | Nightly 03:15 | Fixed width | 420 | Active | I. Bergstrom | 2011 |   |
| IF-029 | Status file for non-EDI customers | FreightDesk | 3 customers | Shipment status | FTP | Every 4 hours | CSV | 310 | Active | D. Wong | 2013 | Accounts 10447, 22810, 30962. Still plain FTP. These three have agreed to the webhook |
| IF-030 | Fuel card transactions | FuelNet | Ledger | Fuel purchases | SFTP | Nightly 05:00 | CSV | 760 | Active | K. Vargas | 2015 |   |
| IF-031 | Fault codes and odometer | RoadSense | FleetShop | Engine fault codes, odometer | REST poll | Hourly | JSON | 1900 | Active | K. Vargas | 2019 | Maintenance |
| IF-032 | Payroll to ledger | PeopleWorks | Ledger | Payroll journal | File drop | Weekly, Wed | CSV | 90 | Active | K. Vargas | 2013 | Average per day; about 630 a week |
| IF-033 | Shop costs | FleetShop | Ledger | Parts and labor cost | File drop | Nightly 21:00 | CSV | 350 | Active | K. Vargas | 2016 |   |
| IF-034 | Linehaul driver hours | RoadSense | PeopleWorks | Hours-of-service log totals | REST poll | Nightly 00:30 | JSON | 410 | Active | K. Vargas | 2019 | Payroll |
| IF-035 | Linehaul schedule | LinePlan | FreightDesk | Linehaul schedule and tractor assignments | SQL extract | Every 30 min | SQL | 480 | Active | I. Bergstrom | 2019 |   |
| IF-036 | Customer master and lanes | FreightDesk | HDW | Customer master, lanes, terminals | SSIS | Nightly 03:30 | SQL | 19800 | Active | I. Bergstrom | 2018 |   |
| IF-037 | Claims payable | ClaimDesk | Ledger | Approved claim payments | File drop | Nightly 20:00 | CSV | 25 | Active | I. Bergstrom | 2019 |   |
| IF-038 | Tariff and zip table updates | Tariff bureau | RateWorks | Tariff base rates, zip tables | SFTP | Quarterly | CSV |   | Active | I. Bergstrom | 2015 | No daily volume; last load 1 Oct 2026 |

**Sheet: Systems**

| Systems named in the inventory |   |   |   |   |
|---|---|---|---|---|
| System | What it does | Platform | Where it runs | Owner |
| FreightDesk | Transportation management system. Shipment, manifest and status master | IBM i 7.5, Db2 for i | NDC, standby at SMY | I. Bergstrom |
| DockTrak | Dock scanning | Windows, SQL Server Express | One edge server per terminal | T. Olson |
| CubeStation | Dimension and weight capture | Windows, CSV output | 8 terminals | T. Olson |
| StopMate | City driver app: pickups, stops, deliveries, signatures | SaaS | Vendor cloud | K. Vargas |
| RoadSense | Linehaul telematics, trailer tracking, hours of service | SaaS | Vendor cloud | K. Vargas |
| PaperTrail | BOL and POD imaging | SQL Server | NDC, availability group to SMY | I. Bergstrom |
| TransLink | EDI translator | Windows cluster | NDC and SMY | K. Vargas |
| MyHarpeth | Customer portal | Web, SQL Server | NDC and SMY, active/active | D. Wong |
| Notify | Email and SMS notices | REST service | NDC and SMY | D. Wong |
| LinePlan | Linehaul planning | SQL Server | NDC, availability group to SMY | I. Bergstrom |
| ClaimDesk | Claims and overage, shortage, damage | SQL Server | NDC, availability group to SMY | I. Bergstrom |
| HDW | Data warehouse | SQL Server | NDC, availability group to SMY | I. Bergstrom |
| RateWorks | Rating and invoicing | Java, Db2 for i | NDC, standby at SMY | I. Bergstrom |
| PeopleWorks | HR and payroll | SaaS | Vendor cloud | K. Vargas |
| Ledger | General ledger | SaaS | Vendor cloud | K. Vargas |
| FleetShop | Maintenance | SQL Server | NDC | K. Vargas |
| FuelNet | Fuel cards | SaaS | Vendor cloud | K. Vargas |

## sites\_and\_hosts.xlsx

[Open the file](inputs/sites_and_hosts.xlsx) · Excel workbook, 12 KB

**Sheet: Sites**

| Server sites |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Site | Location | Role | Internet edge | Load balancer | Integration gateway | Notes |
| NDC | Nashville data center, headquarters, Elm Hill Pike | Primary data center | Yes, 2 x 1 Gbps | Pair | Active | FreightDesk production |
| SMY | Smyrna, TN colocation, 21 miles | Second data center | Yes, 2 x 500 Mbps | Pair | Active | FreightDesk standby |
| CHA | Chattanooga terminal equipment room, 132 miles | Witness site | No | No | No | SQL cluster witness. Two power feeds, generator. Not reachable from other terminals |

**Sheet: Site links**

| Links between server sites |   |   |   |   |   |
|---|---|---|---|---|---|
| From | To | Bandwidth | Round trip ms (average) | Round trip ms (p99) | Path |
| NDC | SMY | 10 Gbps | 0.9 | 1.4 | Two dark fiber routes |
| NDC | CHA | 1 Gbps | 4.3 | 6.1 | Carrier Ethernet |
| SMY | CHA | 1 Gbps | 4.1 | 5.8 | Carrier Ethernet, separate carrier |

**Sheet: Reserved hosts**

| Hosts reserved for SVE, 2027 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| RHEL 9. VMs on the two racks at a site share no hypervisor. Data volume is SSD, separate from the 100 GB system disk. L. Garza, 2 Dec 2026. |   |   |   |   |   |   |
| Host | Site | Size | vCPU | RAM GB | Data volume GB | Physical location |
| sve-ndc-l1 | NDC | Large | 8 | 32 | 1000 | Rack A |
| sve-ndc-l2 | NDC | Large | 8 | 32 | 1000 | Rack B |
| sve-ndc-s1 | NDC | Small | 4 | 16 | 200 | Rack A |
| sve-ndc-s2 | NDC | Small | 4 | 16 | 200 | Rack B |
| sve-ndc-s3 | NDC | Small | 4 | 16 | 200 | Rack A |
| sve-smy-l1 | SMY | Large | 8 | 32 | 1000 | Rack A |
| sve-smy-l2 | SMY | Large | 8 | 32 | 1000 | Rack B |
| sve-smy-s1 | SMY | Small | 4 | 16 | 200 | Rack A |
| sve-smy-s2 | SMY | Small | 4 | 16 | 200 | Rack B |
| sve-smy-s3 | SMY | Small | 4 | 16 | 200 | Rack A |
| sve-cha-l1 | CHA | Large | 8 | 32 | 500 | Rack 1 |
| sve-cha-s1 | CHA | Small | 4 | 16 | 200 | Rack 1 |

**Sheet: Terminals**

| Terminals |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Code | City | State | Time zone | Type | Doors | CubeStation | Primary circuit Mbps | LTE backup Mbps (up) | Edge server free disk GB |
| NSH | Nashville | TN | Central | Breakbulk | 148 | Yes | 200 | 25 | 212 |
| MEM | Memphis | TN | Central | Breakbulk | 112 | Yes | 100 | 25 | 188 |
| ATL | Atlanta | GA | Eastern | Breakbulk | 126 | Yes | 200 | 25 | 240 |
| LOU | Louisville | KY | Eastern | Breakbulk | 96 | Yes | 100 | 25 | 171 |
| BHM | Birmingham | AL | Central | Breakbulk | 84 | Yes | 100 | 25 | 196 |
| KNX | Knoxville | TN | Eastern | Breakbulk | 72 | Yes | 100 | 20 | 154 |
| CLT | Charlotte | NC | Eastern | End of line | 64 | Yes | 100 | 20 | 163 |
| IND | Indianapolis | IN | Eastern | End of line | 62 | Yes | 100 | 20 | 205 |
| CIN | Cincinnati | OH | Eastern | End of line | 54 | No | 100 | 20 | 149 |
| STL | St. Louis | MO | Central | End of line | 52 | No | 100 | 20 | 133 |
| CHT | Chattanooga | TN | Eastern | End of line | 46 | No | 200 | 25 | 180 |
| HSV | Huntsville | AL | Central | End of line | 40 | No | 50 | 20 | 118 |
| LIT | Little Rock | AR | Central | End of line | 40 | No | 50 | 15 | 127 |
| JAN | Jackson | MS | Central | End of line | 36 | No | 50 | 15 | 96 |
| GSP | Greenville | SC | Eastern | End of line | 36 | No | 50 | 20 | 141 |
| GSO | Greensboro | NC | Eastern | End of line | 36 | No | 50 | 20 | 122 |
| LEX | Lexington | KY | Eastern | End of line | 32 | No | 50 | 15 | 109 |
| EVV | Evansville | IN | Central | End of line | 28 | No | 50 | 15 | 88 |
| MGM | Montgomery | AL | Central | End of line | 26 | No | 50 | 15 | 101 |
| MOB | Mobile | AL | Central | End of line | 26 | No | 50 | 15 | 94 |
| TRI | Tri-Cities (Blountville) | TN | Eastern | End of line | 24 | No | 50 | 10 | 83 |
| MCN | Macon | GA | Eastern | End of line | 22 | No | 50 | 15 | 90 |
| JKS | Jackson | TN | Central | End of line | 20 | No | 50 | 15 | 77 |
| BWG | Bowling Green | KY | Central | End of line | 18 | No | 50 | 15 | 81 |
| PAD | Paducah | KY | Central | End of line | 16 | No | 20 | 10 | 64 |
| TUP | Tupelo | MS | Central | End of line | 16 | No | 20 | 10 | 71 |

**Sheet: WAN outages**

| Times a terminal was fully cut off, Dec 2025 to Nov 2026 |   |   |   |   |
|---|---|---|---|---|
| Primary and backup both unusable. Shorter than 15 minutes not logged. |   |   |   |   |
| Terminal | Start (Central) | End (Central) | Minutes | Cause |
| PAD | 2025-12-14 02:10 | 2025-12-14 03:45 | 95 | Ice, fiber down; LTE up but unusable |
| TUP | 2026-01-09 19:42 | 2026-01-10 04:47 | 545 | Ice storm. Circuit and cell tower both out |
| MOB | 2026-01-21 06:15 | 2026-01-21 06:53 | 38 | SD-WAN appliance reboot loop |
| EVV | 2026-02-03 22:05 | 2026-02-04 00:11 | 126 | Carrier fiber cut, LTE modem failed |
| KNX | 2026-02-18 01:30 | 2026-02-18 01:52 | 22 | Firmware update |
| JAN | 2026-03-11 16:50 | 2026-03-11 22:00 | 310 | Tornado damage to utility poles |
| JKS | 2026-03-15 04:12 | 2026-03-15 07:20 | 188 | Storm, power out past UPS run time |
| LIT | 2026-04-02 20:20 | 2026-04-02 21:34 | 74 | Carrier outage, LTE congested |
| MEM | 2026-04-28 23:48 | 2026-04-29 00:29 | 41 | Core switch failed over badly |
| TRI | 2026-05-19 13:05 | 2026-05-19 14:02 | 57 | Cable cut by contractor in yard |
| HSV | 2026-06-07 18:33 | 2026-06-07 20:55 | 142 | Lightning, SD-WAN appliance replaced |
| GSP | 2026-06-30 03:20 | 2026-06-30 03:39 | 19 | Carrier maintenance overran |
| PAD | 2026-07-16 21:15 | 2026-07-17 00:38 | 203 | Circuit and LTE both down, tower maintenance |
| BWG | 2026-08-04 15:40 | 2026-08-04 16:46 | 66 | Carrier outage |
| MCN | 2026-08-27 17:55 | 2026-08-28 00:46 | 411 | Tropical storm |
| STL | 2026-09-13 02:02 | 2026-09-13 02:35 | 33 | Power work |
| ATL | 2026-10-06 00:25 | 2026-10-06 01:12 | 47 | Both circuits on one conduit; cut at street |
| MGM | 2026-11-10 19:10 | 2026-11-10 20:38 | 88 | Carrier outage, LTE SIM expired |

## source\_and\_target\_samples.txt

[Open the file](inputs/source_and_target_samples.txt) · text, 7 KB

```
SVE source and target samples
Collected by Kai Vargas from production, 20-21 October 2026. Names changed.
PRO numbers: nine digits plus a check digit (the nine digits mod 7).

======================================================================
1. DockTrak   ScanLog rows, edge server LOU (Louisville, Eastern)
======================================================================
ScanID    TermCode  ScanType  HUBarcode       PRO        Door  TrailerNo  ScanTime             ScanUser  ExcCode
88410267  LOU       U         4182207315001   4182207315   42   534471     2026-10-20 23:51:07  MTAYLOR2  NULL
88410268  LOU       U         4182207315002   4182207315   42   534471     2026-10-20 23:51:15  MTAYLOR2  NULL
88410269  LOU       X         4182207315003   4182207315   42   534471     2026-10-20 23:51:40  MTAYLOR2  DMG
88410533  LOU       L         4182207315001   4182207315   17   281906     2026-10-21 00:34:22  JBOONE    NULL

ScanType: U = HU_UNLOAD, L = HU_LOAD, X = HU_EXCEPTION
ExcCode:  DMG damaged, SHT short, OVR over
HUBarcode is the PRO plus a three-digit piece number. ScanID is unique on that edge server only.

======================================================================
2. CubeStation   one line per shipment, edge folder D:\Cube\out
======================================================================
STATION,SEQ,PRO,L_IN,W_IN,H_IN,PCS,WGT_LB,CAPTURED
NSH-C2,004417,4182209441,48,40,61,3,1184,10/20/2026 21:17:05

CAPTURED is local time. SEQ restarts at 000001 each day.

======================================================================
3. StopMate   webhook, one message per event
======================================================================
{
  "id": "6f0b1c62-93a4-4b0e-8f0e-5a2f1d7c9e11",
  "type": "DELIVERED",
  "occurredAt": "2026-10-21T19:42:31Z",
  "pro": "418-220731-5",
  "stopId": "R0417-11",
  "driver": { "id": "D20883", "name": "Carl Whitmore" },
  "geo": { "lat": 38.19527, "lon": -85.68012 },
  "delivery": { "pieces": 3, "exceptionCode": null, "signedBy": "R. MEEKS", "signatureRef": "sig/2026/10/21/6f0b1c62.png" }
}

type: PICKUP_COMPLETE, OUT_FOR_DELIVERY, STOP_ARRIVE, DELIVERED, DELIVERY_EXCEPTION

======================================================================
4. RoadSense   geofence webhook
======================================================================
{
  "eventId": 771930284416,
  "kind": "GEOFENCE_ENTER",
  "ts": 1792554312000,
  "site": "HMF-LOU",
  "asset": { "tractor": "T-1187", "trailer": "T53-4471" },
  "driverId": "D20417"
}

ts is milliseconds since 1970, UTC. Trailer T53-4471 is 534471 in FreightDesk and DockTrak.

======================================================================
5. RoadSense   position, one element of a batch
======================================================================
{ "eventId": 771930285020, "kind": "POSITION", "ts": 1792554330000, "asset": { "tractor": "T-1187", "trailer": "T53-4471" },
  "driverId": "D20417", "lat": 38.13391, "lon": -85.73204, "mph": 31, "hdg": 12, "odo": 418822.4 }

======================================================================
6. FreightDesk   journal entries as the connector delivers them
======================================================================
-- PRO created (shipment header)
{ "JOSEQN": 5520899310, "JOENTT": "PT", "JOUSPF": "BILL07", "JOTMST": "2026-10-20-12.31.18.904112",
  "LIB": "FDPROD", "FILE": "SHHDR", "SHPRO": 4182207315, "SHBOL": "BL-7719043", "SHACCT": 41876, "SHSNME": "Calloway Fixture Co", "SHSCTY": "NASHVILLE", "SHSST": "TN",
  "SHCNME": "Meeks Supply", "SHCCTY": "LOUISVILLE", "SHCST": "KY", "SHORIG": "NSH", "SHDEST": "LOU", "SHPCS": 3, "SHWGT": 1920, "SHCRDT": 1261020, "SHCRTM": 123118 }

-- shipment status, changed by a user
{ "JOSEQN": 5520917733, "JOENTT": "PT", "JOUSPF": "KPARRISH", "JOTMST": "2026-10-20-14.08.55.317664",
  "LIB": "FDPROD", "FILE": "SHSTAT", "SHPRO": 4182209441, "SHSTCD": "APD", "SHSTDT": 1261020, "SHSTTM": 140855, "SHTERM": "NSH", "SHAPDT": 1261022, "SHAPTM": 90000 }

-- shipment status, posted by an interface
{ "JOSEQN": 5520918002, "JOENTT": "PT", "JOUSPF": "IFCDOCK", "JOTMST": "2026-10-20-14.09.02.004410",
  "LIB": "FDPROD", "FILE": "SHSTAT", "SHPRO": 4182207315, "SHSTCD": "ULD", "SHSTDT": 1261020, "SHSTTM": 134712, "SHTERM": "NSH", "SHAPDT": 0, "SHAPTM": 0 }

-- linehaul manifest close, then one of its PRO lines
{ "JOSEQN": 5520931140, "JOENTT": "UP", "JOUSPF": "LHDESK3", "JOTMST": "2026-10-20-19.22.40.550127",
  "LIB": "FDPROD", "FILE": "LHMANH", "MHMAN": 70418855, "MHTRLR": 534471, "MHORIG": "NSH", "MHDEST": "LOU", "MHSTAT": "C", "MHPROS": 21 }
{ "JOSEQN": 5520931152, "JOENTT": "PT", "JOUSPF": "LHDESK3", "JOTMST": "2026-10-20-19.22.40.561873",
  "LIB": "FDPROD", "FILE": "LHMANL", "MLMAN": 70418855, "MLPRO": 4182207315, "MLPCS": 3, "MLWGT": 1920 }

Dates are CYYMMDD (1261020 = 20 Oct 2026), times HHMMSS without leading zeros. Both are Central, as is JOTMST.
MHSTAT: O = open, loading   C = closed, in transit   B = broken at destination
SHSTCD APD = delivery appointment set (SHAPDT, SHAPTM). Other user codes: HLD hold, RLS release, RCN reconsign, COR correction.

======================================================================
7. PaperTrail   change row from dbo.DocIndex
======================================================================
DocID=31877204  DocType=POD  PRO=4182207315  Pages=1  ScannedUtc=2026-10-21T20:15:44.213  Station=LOU-S1
DocType: BOL, POD, WRI (weight and inspection)

======================================================================
8. FreightDesk posting API   request
======================================================================
POST /fd/v2/status
{ "pro": "4182207315", "statusCode": "ULD", "effective": "2026-10-20T22:51:07-05:00", "terminal": "LOU",
  "hu": "001", "trailer": "534471", "extRef": "up to 36 characters", "userText": "" }

POST /fd/v2/manifest-status
{ "manifest": "70418855", "statusCode": "ARV", "effective": "2026-10-20T22:45:12-05:00", "terminal": "LOU", "extRef": "up to 36 characters" }

Dimensions: statusCode DIM, plus "dims": { "l": 48, "w": 40, "h": 61, "wgt": 1184 }. Documents: statusCode DOC, plus "doc": { "type": "POD", "id": "31877204" }.
Delivery: statusCode DLV, plus "signedBy".

statusCode for /status:            PUP picked up   ULD unloaded   LDD loaded   EXC handling-unit exception   OFD out for delivery
                                   ARC arrived at consignee   DLV delivered   DEX delivery exception   DIM dimensions   DOC document
statusCode for /manifest-status:   DEP departed   ARV arrived

GET /fd/v2/status?extRef=...      200 if already posted, 404 if not. GETs do not count toward the session limit.
Returns 201 when posted, 409 for an unknown PRO or manifest, 503 during day-end.

======================================================================
9. TransLink   inbound status layout SF214IN, fixed width, one line per status
======================================================================
Pos  1-10  PRO              Pos 11-12  AT7 status code    Pos 13-20  Date CCYYMMDD, local at the event
Pos 21-24  Time HHMM        Pos 25-26  Time code (ET/CT)  Pos 27-46  City       Pos 47-48  State
Pos 49-56  Customer account Pos 57-76  SCAC + sender reference

4182207315D1202610211542ETLOUISVILLE          KY00041876HMFT4182207315

TransLink takes any file named SF214IN_*.txt and archives it after transmission.
```
