# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EA-AD-2026-14\_SVE\_Architecture.docx

[Open the file](output/EA-AD-2026-14_SVE_Architecture.docx) · Word document, 4.9 MB

**Shipment Visibility Events**

Architecture description, EA-AD-2026-14

| **For**                                     | **Owner**               | **Requirements**                             | **Standard**         | **With it**                |
|---------------------------------------------|-------------------------|----------------------------------------------|----------------------|----------------------------|
| Architecture Review Board, 17 December 2026 | Enterprise Architecture | SVE Requirements 1.2, signed 4 December 2026 | EA-STD-07 revision 4 | EA-AD-2026-14 SVE Workbook |

##### What the Board is asked to approve

One stream of shipment events, published once and read by every system for itself, in place of the 17 scheduled jobs that pass shipment status through FreightDesk today. It fits on the twelve hosts reserved for 2027 and meets the 16 signed requirements, with one exception the Board should settle: the first item under the next heading.

- **Interfaces.** Of 38, 17 are replaced, 18 stay as they are, and 3 already retired are not carried forward.

- **Speed.** A delivery should show on MyHarpeth in about 26 seconds (26 minutes in October) and leave as an EDI 214 in about 3.1 minutes (43 in October), both at the 95th percentile.

- **Day-end.** FreightDesk is caught up by 03:33 at 2029 design volume, against a limit of 04:00.

- **Site loss.** With any one site gone, nothing acknowledged is lost, and everything except FreightDesk itself is working in about 8 minutes, against a limit of 15.

- **Size.** The load is a few events a second. The hosts are there to survive failures, not to carry volume, and the results in section G are left small.

##### What needs a decision or an answer

None of these changes the shape of the design. The full list, with owners, is in section J.

- **The Board: webhook calls that get no answer.** If a customer’s endpoint takes an event and its reply is lost, we cannot know it arrived. The design sends it again under the same event ID, and the customer’s terms must say that one ID is one event. Never resending would risk the customer missing it. Read strictly, SV-06 allows no second call.

- **Lawrence Garza: where SVE is tested.** All twelve hosts are used in production. The allocation leaves none for a test system.

- **Isabella Bergstrom: room in FreightDesk.** The requirements have every scan posted. That is about 143,000 postings a day on October volume, against about 38,000 interface status rows today.

- **Kai Vargas: pickups ahead of their PRO.** A pickup cannot go to a customer until FreightDesk has the PRO. The counts do not show how often the pickup comes first.

##### Contents

A. Context (For every reader) 2

B. Logical architecture (For every reader) 4

C. Interfaces and streams 6

D. Event model 8

E. Runtime behavior (Day-end: Figure 5. Terminal dark: Figure 6. Site loss: Figure 7) 10

F. Deployment 18

G. Sizing 21

H. Failure behavior 23

I. Security 25

J. Decisions and risks 26

K. Traceability 28

#### A. Context

Harpeth moves about 5,500 shipments a day through 26 terminals. When a driver delivers one, StopMate knows within seconds. The customer finds out much later, because the news travels by scheduled jobs: one carries it into FreightDesk, and another carries it out again. Every job waits for its turn, and when one is late, everything behind it is late.

Shipment Visibility Events (SVE) removes the waiting. Each system that sees something happen reports it once. SVE puts every report into one common form, keeps it in one ordered stream, and hands it to each system that needs it. No system waits for another. FreightDesk stays the system of record and is updated only through its own posting interface.

What people will notice

| **Who**                                    | **Today**                                                             | **With SVE**                                                                        |
|--------------------------------------------|-----------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| **Customers on MyHarpeth**                 | A delivery shows after 26 minutes (95th percentile, October)          | Within 60 seconds. We expect about 40 for the slowest kind of event                 |
| **EDI trading partners (138)**             | A 214 leaves after 43 minutes                                         | Within 5 minutes                                                                    |
| **Customers without EDI**                  | Three get a file every 4 hours by plain FTP                           | 41 get each event as it happens, over a secure connection                           |
| **Linehaul planners**                      | Trailer loads every 15 minutes                                        | Within 2 minutes                                                                    |
| **Dock and dispatch staff in FreightDesk** | Scans every 15 minutes, trailer arrivals every 15, documents every 30 | Within 2 minutes, except from 01:00 to 03:00. Everything held is in by 04:00        |
| **Terminals that lose their line**         | Scans arrive late and can turn a shipment back to an earlier status   | Scanning goes on. Scans catch up within 30 minutes and never turn the status back   |
| **Operations support**                     | Finds out when someone calls                                          | Sees how far behind each source and each system is, and can resend a rejected event |

##### In and out of scope

[TABLE]

Figure 1 shows SVE and every system and group it touches. MyHarpeth still fetches document images from PaperTrail when a customer opens one. That link is not part of SVE and does not change.

(picture: Context diagram. Sources on the left send scans, stop events, trailer events and document rows to SVE, FreightDesk sits above with lines both ways, and consuming systems and customers are on the right.)

Figure 1. Context: SVE, its users and every system it touches

#### B. Logical architecture

SVE works in four steps: take in, make common, keep, hand out.

- **Take in.** Each report is stored exactly as it came, and only then is the sender told “received”. If we have not said “received”, the sender keeps it and tries again. That is why nothing is lost when something breaks.

- **Make common.** The report is turned into one of the 14 events. Every event says what happened, to which shipment, where, and when. Times are put on one clock, trailer and PRO numbers are written one way, and the driver’s identity is taken out. A report that arrives twice is recognized and used once.

- **Keep.** Events go into a stream, in order, and stay 35 days. A stream is like a logbook: reading it removes nothing, and each reader keeps its own bookmark.

- **Hand out.** One small service per receiving system reads the stream and delivers in the way that system likes. If FreightDesk is shut for day-end, only its bookmark stops moving. The others carry on.

RoadSense knows where a trailer is but not what is on it. FreightDesk knows what is on it, from the linehaul manifest. SVE puts the two together, so “trailer 534471 reached Louisville” becomes an arrival for each shipment on board.

Components and what each is responsible for

| **Component**                                  | **Responsible for**                                                                                                                                                    | **Not responsible for**                             |
|------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| **Edge forwarder**                             | On each terminal’s existing server: reads new dock scans and dimensions, sends them, and remembers how far it got                                                      | Changing DockTrak or judging scans                  |
| **Integration gateway (existing)**             | The only door for terminals and vendors. Checks who is calling                                                                                                         | Storing anything                                    |
| **Ingest service**                             | Adds the standard envelope, stores the message at two sites, then answers the sender                                                                                   | Understanding the content                           |
| **Journal reader**                             | Reads new PROs, user status changes and manifests from the FreightDesk journal. Drops status rows that interfaces posted, so our own postings do not come back as news | Writing to FreightDesk                              |
| **Document reader**                            | Reads new PaperTrail index rows                                                                                                                                        | Images                                              |
| **Normalizer**                                 | Turns source messages into canonical events. Drops repeats. Splits off the signer’s name                                                                               | Customers and subscriptions                         |
| **Trailer matcher**                            | Finds the manifest a trailer was running on at the time, and makes one event per shipment and one per trailer                                                          | Positions                                           |
| **FreightDesk poster**                         | Posts each event to FreightDesk once. Holds during day-end                                                                                                             | Deciding current status: FreightDesk does that      |
| **Status writer, status database, status API** | Keep current status and history for MyHarpeth and answer its questions                                                                                                 | Any other system’s needs                            |
| **EDI, webhook and notice senders**            | Pick the customers who subscribed, record every send in a ledger, and send each event once                                                                             | EDI translation (TransLink), email and SMS (Notify) |
| **Loaders**                                    | Put events and positions into LinePlan, ClaimDesk and HDW as rows                                                                                                      | Reports on those rows                               |
| **Operations console**                         | Shows what is behind, shows parked events, and resends them                                                                                                            | Correcting source data                              |
| **Backbone**                                   | Keeps the streams, with copies at three sites                                                                                                                          |                                                     |

Anything SVE cannot read or match is **parked**, not dropped. Operations sees it within a minute, fixes the cause and presses resend.

Figure 2 shows the components and the streams between them. Each yellow box holds source messages, each orange box holds common events, and no component reads another directly.

(picture: Logical architecture, top to bottom: sources, readers and gateway, raw streams, normalizer and trailer matcher, core streams, posting, status, sender and loader services, and target systems.)

Figure 2. Logical architecture: components, streams and what moves between them

#### C. Interfaces and streams

Every interface in the inventory of 30 November was tested against SV-02. The full table, one row for each of the 38, is in workbook part 1.

##### Interfaces

| **Disposition**              | **Count** | **Which**                                                                                   |
|------------------------------|-----------|---------------------------------------------------------------------------------------------|
| **Replaced**                 | 17        | IF-003, 004, 007, 008, 011, 012, 013, 015, 018, 019, 021, 022, 023, 024, 026, 027, 029      |
| **Kept as they are**         | 18        | IF-001, 002, 006, 009, 010, 016, 017, 020, 028, 030, 031, 032, 033, 034, 035, 036, 037, 038 |
| **Dropped, retired already** | 3         | IF-005 (old tracking site), IF-014 (satellite tracking), IF-025 (fax)                       |

What takes the place of each replaced interface

| **Receiving system**    | **Replaces**               | **Now served by**                           | **Events**                                                |
|-------------------------|----------------------------|---------------------------------------------|-----------------------------------------------------------|
| **FreightDesk**         | IF-003, 007, 011, 015, 018 | FreightDesk poster, through the posting API | E02 to E13                                                |
| **MyHarpeth**           | IF-008, 019, 021           | Status API                                  | E01, E02, E06 to E11, E13, E14, and the signer            |
| **TransLink (EDI 214)** | IF-022                     | EDI sender, same SF214IN file               | E01, E02, E06 to E11, and E14 when it sets an appointment |
| **Customers (webhook)** | IF-029                     | Webhook sender                              | E01, E02, E06 to E11, E14                                 |
| **Notify**              | IF-024                     | Notice sender                               | E08, E10, E11                                             |
| **LinePlan**            | IF-012, 027                | LinePlan loader                             | E02, E04, E06, E07, E12, and positions                    |
| **ClaimDesk**           | IF-026                     | ClaimDesk loader                            | E05, E10, E11, E13, E14                                   |
| **HDW**                 | IF-004, 013, 023           | HDW loader                                  | E01 to E14, and positions                                 |

Five kept interfaces look close to the line. IF-001 carries bills of lading, but as tenders, not as the scanned-document index. IF-009 sends route assignments out to StopMate and brings no stop events back. IF-017 sends shipment headers for rating, not status. IF-031 carries odometer and fault codes, not position. IF-035 is the linehaul schedule, not trailer movement.

Two receiving systems get more than they did. LinePlan now gets every position ping, where IF-012 took one in three or four, so its loader keeps one current row per tractor. And IF-027 gave LinePlan totals per trailer. E04 gives it one row per piece, with the trailer and a share of the shipment’s weight, so LinePlan needs a view that adds them up.

##### Streams

There are 24 topics. All are named as EA-STD-07 section 3 requires. Keys, schemas, writers, readers and sizes are in workbook part 2.

| **Topic**                         | **Key**         | **Partitions** | **Durability class** | **Kept**       | **GB a copy, 2029** |
|-----------------------------------|-----------------|----------------|----------------------|----------------|---------------------|
| **dock.scan.raw.v1**              | PRO             | 3              | 1                    | 7 days         | 0.23                |
| **dock.dimension.raw.v1**         | PRO             | 3              | 1                    | 7 days         | \< 0.05             |
| **pickup.stop.raw.v1**            | PRO             | 3              | 1                    | 7 days         | 0.15                |
| **fleet.geofence.raw.v1**         | Trailer number  | 3              | 1                    | 7 days         | \< 0.05             |
| **fleet.position.raw.v1**         | Tractor number  | 3              | 2                    | 7 days         | 1.2                 |
| **shipment.header.raw.v1**        | PRO             | 3              | 1                    | 7 days         | 0.15                |
| **shipment.status.raw.v1**        | PRO             | 3              | 1                    | 7 days         | \< 0.05             |
| **linehaul.manifest.raw.v1**      | Manifest number | 3              | 1                    | 7 days         | \< 0.05             |
| **linehaul.manifest-line.raw.v1** | Manifest number | 3              | 1                    | 7 days         | \< 0.05             |
| **document.index.raw.v1**         | PRO             | 3              | 1                    | 7 days         | \< 0.05             |
| **shipment.event.core.v1**        | PRO             | 12             | 1                    | 35 days        | 8.6                 |
| **shipment.signer.core.v1**       | PRO             | 12             | 1                    | 35 days        | 0.26                |
| **linehaul.movement.core.v1**     | Trailer number  | 3              | 1                    | 35 days        | \< 0.05             |
| **fleet.position.core.v1**        | Tractor number  | 3              | 2                    | 35 days        | 17.7                |
| **shipment.header.state.v1**      | PRO             | 12             | 1                    | Latest per key | 1.6                 |
| **linehaul.manifest.state.v1**    | Trailer number  | 3              | 1                    | Latest per key | \< 0.05             |
| **Eight dead-letter topics**      | event_id        | 3 each         | 1                    | 14 days        | \< 0.05 in all      |

The dead-letter topics are shipment.normalize, linehaul.match, shipment.posting, shipment.store, shipment.edi, shipment.webhook, shipment.notice and shipment.load, each ending **.dlq.v1**. Raw position pings and their canonical form are class 2. Everything else is class 1.

#### D. Event model

There is one canonical shipment event for all 14 types. It has the eight envelope attributes the standard requires, then business fields. A field that does not apply to a type is empty. Codes E01 to E14 are those in Table 2 of the requirements.

##### Fields of shipment.event.core.v1

| **Field**             | **Type**  | **Meaning**                                                                                                                                               | **Filled for**                     |
|-----------------------|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| **event_id**          | UUID      | Version 5 UUID of source_system\|source_ref in the SVE namespace, 60510001-f8d8-58ba-86a7-164dc2f2f2cb. The same source event always gives the same value | All                                |
| **event_type**        | text      | E01 to E14                                                                                                                                                | All                                |
| **occurred_at**       | UTC, ms   | When it happened                                                                                                                                          | All                                |
| **local_offset**      | +hh:mm    | Offset from UTC at the place it happened                                                                                                                  | All                                |
| **received_at**       | UTC, ms   | When the backbone took it in                                                                                                                              | All                                |
| **source_system**     | text      | DOCKTRAK, CUBESTATION, STOPMATE, ROADSENSE, PAPERTRAIL, FREIGHTDESK                                                                                       | All                                |
| **source_ref**        | text      | The source’s own key, made unique (see below)                                                                                                             | All                                |
| **correlation_id**    | UUID      | The trailer event’s ID, shared by all its shipment events                                                                                                 | E06, E07                           |
| **pro**               | 10 digits | PRO with check digit, no hyphens. The topic key                                                                                                           | All                                |
| **shipment**          | group     | From the PRO header: customer_account, bol, origin, destination, shipper and consignee city and state, pieces, weight_lb                                  | All                                |
| **terminal**          | 3 letters | Terminal where it happened                                                                                                                                | All but stops away from a terminal |
| **location**          | group     | City and state where it happened                                                                                                                          | All                                |
| **hu**                | 3 digits  | Piece number from the barcode                                                                                                                             | E03 to E05                         |
| **trailer, door**     | text      | FreightDesk trailer number; dock door                                                                                                                     | E03 to E07 (door E03 to E05)       |
| **pieces, weight_lb** | number    | One piece and its equal share of shipment weight on a scan. Counted pieces on a stop                                                                      | E03, E04, E05, E10, E12            |
| **manifest**          | 8 digits  | Linehaul manifest number                                                                                                                                  | E06, E07                           |
| **stop_ref**          | text      | StopMate stop                                                                                                                                             | E02, E08 to E11                    |
| **exception_code**    | text      | DMG, SHT, OVR, or the StopMate code                                                                                                                       | E05, E11                           |
| **dimensions**        | group     | Length, width, height in inches; weight                                                                                                                   | E12                                |
| **document**          | group     | Type, ID, pages                                                                                                                                           | E13                                |
| **user_status**       | group     | FreightDesk code; appointment_at when the code is APD                                                                                                     | E14                                |
| **signer_on_file**    | yes/no    | A signed-by name exists on the restricted stream                                                                                                          | E10                                |

**What is left out.** Driver name and ID, signed-by name, signature image reference, stop latitude and longitude, dock user and FreightDesk user are not in the event. The signed-by name goes on shipment.signer.core.v1 with the same event_id and PRO. Section I has the full list.

**The other core events.** linehaul.movement.core.v1 has the envelope, trailer, manifest, terminal, and DEP or ARV. fleet.position.core.v1 has the envelope, tractor, trailer, latitude, longitude, speed, heading and odometer, and no driver.

##### How each source maps

[TABLE]

##### Rules the normalizer applies

- **Identity.** The FreightDesk journal sequence number is never used in an ID. It differs between Nashville and Smyrna, and using it would turn one event into two after a role swap.

- **PRO.** Nine digits plus a check digit equal to the nine digits mod 7. A PRO that fails is parked.

- **The repeated hour in November.** A local time between 01:00 and 02:00 happens twice. The offset the forwarder stamps on reading the row settles it for scans. Journal order settles it for FreightDesk.

- **FreightDesk dates and times.** 1261020 is 20 October 2026. Times have no leading zeros, so 90000 is 09:00:00.

- **Repeats.** IDs are remembered for eight days, longer than any source will retry (StopMate 24 hours, RoadSense 72 hours by pull). A repeat stops here.

- **Header first.** An event whose PRO is not yet known waits for the PRO, up to 24 hours, then is parked. FreightDesk would refuse it and no customer could be named for it.

- **The interface filter applies to SHSTAT only.** A PRO created by an interface is still a new PRO and still gives E01.

##### Current status

The status store keeps every event MyHarpeth takes and one current status per shipment. An event replaces the current status only if its occurred_at is later. At equal times, the later step in a shipment’s life wins. Documents (E13) are added to the history and never become the status: a POD is scanned after the delivery, and would otherwise cover it up. FreightDesk applies its own rule of the same kind from the effective time on each posting.

##### How each event leaves

| **Event**                                     | **FreightDesk code**     | **EDI 214 code** | **Place on the 214** |
|-----------------------------------------------|--------------------------|------------------|----------------------|
| **E01 PRO created**                           | –                        | XB               | Shipper city         |
| **E02 Picked up**                             | PUP                      | AF               | Shipper city         |
| **E03, E04, E05 Unloaded, loaded, exception** | ULD, LDD, EXC            | –                | –                    |
| **E06, E07 Departed, arrived**                | DEP, ARV on the manifest | P1, X4           | Terminal city        |
| **E08 Out for delivery**                      | OFD                      | X6               | Terminal city        |
| **E09 Arrived at consignee**                  | ARC                      | X1               | Consignee city       |
| **E10 Delivered**                             | DLV with signedBy        | D1               | Consignee city       |
| **E11 Delivery exception**                    | DEX                      | AP               | Consignee city       |
| **E12, E13 Dimensions, document**             | DIM, DOC                 | –                | –                    |
| **E14 User status**                           | –                        | AB, for APD only | Consignee city       |

The date and time on the 214 are local at the event, with ET or CT, from occurred_at and local_offset. Positions 57 to 76 carry HMFT and the PRO, as today. A webhook body is the same event without source_ref, trailer and manifest.

###### Example: the delivery in the production samples

> { "event_id": "aca7f6d8-3c0a-550b-888d-97632bdc9f75", "event_type": "E10",  
> "occurred_at": "2026-10-21T19:42:31.000Z", "local_offset": "-04:00",  
> "received_at": "2026-10-21T19:42:37.210Z", "source_system": "STOPMATE",  
> "source_ref": "6f0b1c62-93a4-4b0e-8f0e-5a2f1d7c9e11", "correlation_id": null,  
> "pro": "4182207315", "location": { "city": "LOUISVILLE", "state": "KY" },  
> "shipment": { "customer_account": "41876", "bol": "BL-7719043", "origin": "NSH",  
> "destination": "LOU", "pieces": 3, "weight_lb": 1920 },  
> "stop_ref": "R0417-11", "pieces": 3, "signer_on_file": true }

The source message also held the driver’s name and ID and “R. MEEKS”. The first two stop at the raw topic. The third is on shipment.signer.core.v1. The received_at value is illustrative, and empty fields are not shown.

#### E. Runtime behavior

Two normal paths, then each abnormal path the requirements name. In every figure, lines to and from the backbone are Kafka over TLS, lines to FreightDesk are HTTPS to the posting API or the journal read over TLS, and lines to the database are SQL over TLS.

##### Normal path: a delivery

(picture: Sequence diagram of a delivery event.)

Figure 3. Normal path: a delivery, from the driver to FreightDesk, MyHarpeth and the customer

MyHarpeth asks the status API every 15 seconds while a page is open, so the change shows on the next refresh. The poster records its place after every posting. If it stops, at most one posting per worker is in doubt, and the next worker looks that one up by its external reference before posting.

##### Normal path: a trailer arrival (SV-15)

(picture: Sequence diagram of a trailer arrival.)

Figure 4. Normal path: one trailer arrival becomes one posting and 21 shipment events

The question at step 6 is about the time of the event, not the time it reached us. RoadSense may deliver hours late, after the manifest is broken and the trailer is running on another one. The matcher keeps the last five manifests per trailer, with the times each was closed and broken, so a late arrival still finds the right freight.

If none was closed at that time, the matcher takes the next one closed for that trailer from that origin (a departure) or to that terminal (an arrival). This happens when a dark terminal closes its manifest after the trailer has left.

##### Day-end hold (SV-09)

(picture: Sequence diagram of the day-end hold.)

Figure 5. Day-end: postings wait in the stream, everyone else carries on

| **Central time**       | **FreightDesk poster**                                                                                                                                   | **Everyone else**                                                                                                                                                |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Just before 01:00**  | Finishes the call in hand. Starts no new one                                                                                                             | No change                                                                                                                                                        |
| **01:00 to 03:00**     | Reads nothing. Stays a live member of its group, so its place is kept. Waiting postings grow to 45,257 at design volume                                  | MyHarpeth, EDI, webhooks, notices, LinePlan, ClaimDesk and HDW get events as they happen. New PROs, status changes and manifests are still read from the journal |
| **03:00**              | Tries one real posting every 30 seconds until FreightDesk answers 201. It trusts the API, not the clock, so a late finish or a clock change does no harm | No change                                                                                                                                                        |
| **First minute or so** | Trailer arrivals and departures, so inbound planning has them first                                                                                      | No change                                                                                                                                                        |
| **To 03:33**           | The rest, in stream order, at 30 a second. New events queue behind                                                                                       | No change                                                                                                                                                        |
| **By 04:00**           | Nothing is waiting. Normal running                                                                                                                       | No change                                                                                                                                                        |

Twelve sessions are used, which is all FreightDesk can give. Eight would finish only three minutes before 04:00. If FreightDesk opens late, the last opening that still makes 04:00 is 03:21 on the heaviest night. On-call is paged at 03:10.

##### A terminal goes dark (SV-08)

(picture: Sequence diagram of a terminal outage and catch-up.)

Figure 6. A terminal loses its line for up to 12 hours, then catches up

| **When**              | **At the terminal**                                                                                                                                              | **Everywhere else**                                                                                                                                               |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Line lost**         | Scanning and dimensions go on. They are stored on the terminal’s own server, as now                                                                              | After 5 minutes without a heartbeat, on-call sees which terminal is dark                                                                                          |
| **During**            | ScanLog is the buffer. It keeps 30 days. The forwarder keeps only its bookmark and the clock offset. A 12-hour backlog at Nashville is 34,371 scans, about 23 MB | FreightDesk, LinePlan and HDW miss that terminal’s scans. Customers lose little: pickups, deliveries and trailer events come from vendor clouds, not the terminal |
| **Line back**         | New scans go first, so the live dock is current at once. The backlog follows at 20 scans a second and about 0.1 Mbps                                             | Scans are filed by when they happened. No status turns back                                                                                                       |
| **Within 29 minutes** | Nashville’s backlog is on the backbone. Twenty terminals clear in under 7 minutes                                                                                | FreightDesk keeps up: 27 postings a second against the 30 it can take                                                                                             |

The limit is FreightDesk, not the line. The same backlog would cross at 1 Mbps in about three minutes, then sit in front of every other terminal’s scans at FreightDesk. The slower pace keeps the two-minute target for the rest. The longest outage in the last year was 545 minutes, at Tupelo in January.

While a terminal is dark its staff cannot close manifests in FreightDesk either. Trailers that leave then wait at the matcher until the manifest is closed, up to 24 hours.

##### Loss of a site (SV-10)

Nashville is shown because it is the hardest. Smyrna and Chattanooga follow in section H.

(picture: Sequence diagram of the loss of the Nashville site.)

Figure 7. Loss of Nashville, minute by minute

| **Time**                | **What happens**                                                                                                                                                                                                                          | **What people see**                                                                               |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| **0:00**                | Nashville is gone: FreightDesk, one broker, the primary database, half of each service. Every acknowledged write was on two sites, so Smyrna or Chattanooga has it                                                                        | Uploads and webhooks fail. Terminals, StopMate and RoadSense keep what was not acknowledged       |
| **0:20**                | Smyrna and Chattanooga still make a majority. Each stream gets a new leader. Two copies are left, which is the number a write needs                                                                                                       | Nothing yet                                                                                       |
| **1:00**                | The Smyrna services take over the work. The database standby, which had every committed row, becomes primary. DNS sends callers to Smyrna                                                                                                 | MyHarpeth answers again. Terminals and vendors retry and get through                              |
| **2:00**                | Senders read the ledger, settle anything half sent (Figure 9) and carry on                                                                                                                                                                | Webhooks and notices go out again                                                                 |
| **5:00 to 8:00**        | TransLink is running at Smyrna and reads its folder                                                                                                                                                                                       | EDI 214s go out again. **All customer outputs are working**                                       |
| **To 2 or 3 hours**     | FreightDesk swaps to Smyrna under its own plan. Its postings wait in the stream, as at day-end                                                                                                                                            | FreightDesk users are out. No new PROs or user status. Customers still see pickups and deliveries |
| **After the swap**      | The journal reader starts again by timestamp, 15 minutes before the loss. Repeats drop out by event ID. The poster goes back 15 minutes too and looks up each posting, because some that Nashville accepted may not have reached the copy | FreightDesk fills in                                                                              |

… (the rest is in the original file)

## EA-AD-2026-14\_SVE\_Workbook.xlsx

[Open the file](output/EA-AD-2026-14_SVE_Workbook.xlsx) · Excel workbook, 572 KB

**Sheet: Read me**

| Shipment Visibility Events: supporting workbook |   |
|---|---|
| EA-AD-2026-14. Goes with EA-AD-2026-14\_SVE\_Architecture.docx. For the Architecture Review Board, 17 December 2026. |   |
| Tab | What is on it |
| 1 Interfaces | Part 1. All 38 interfaces with a disposition, the reason, and what replaces each one that goes |
| 2 Streams, 2a Access | Part 2. The 24 topics, then who may read and write each |
| 3 Results | Part 3. Start here for sizing. Each result, its limit and what decides it |
| 3a Inputs | Every number the sizing rests on, with its source. Change one and the rest follows |
| 3b to 3h | The arithmetic: rates, partitions, storage, day-end, terminal dark, latency, hosts |
| Hourly, TermHour | Hourly totals, summed live from the counts |
| Counts | Kai Vargas's counts file for 19 to 25 October 2026, unaltered |
| Convention | Meaning |
| Blue on cream | An input. Safe to change |
| Black | A formula or a label |
| OK / CHECK | A live test against a limit |
| GB, MB | Powers of ten |
| Assumed here | What was assumed, and who can settle it |
| Growth | Applied to the October week as it stands. That week was the heaviest of the year so far, so a 2029 average day will be below these figures |
| Backlogs | Carry the 1.5 factor, as EA-STD-07 section 6 says. Without it the day-end and terminal figures are a third lower |
| Trailer events | Each arrival or departure is taken to cover the average number of shipments on a manifest, from the same counts |
| Service and loader rates | 100 events and 50 rows a second per worker are ours, not measured. The load is at most 12 a second, so they can be wrong by a factor of ten before a count changes |
| Portal traffic | No count was supplied. 500 open pages is a placeholder. Delia Wong |
| FreightDesk growth | Every scan becomes a posting. Isabella Bergstrom to confirm journal and file space (tab 3b, foot) |

**Sheet: 1 Interfaces**

| Part 1. Interface disposition |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row for each of the 38 interfaces in the inventory of 30 November 2026. The rule is SV-02. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Name | Source | Target | Payload | Method now | Schedule now | Records a day | Status | Disposition | Why (SV-02) | Replaced by | Events | What changes or must be kept |
| IF-001 | Inbound tenders and BOLs | TransLink | FreightDesk | EDI 204 tenders, 211 bills of lading | File drop to IFS | Every 5 min | 2900 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Tenders and bills of lading, not the scanned-document index |
| IF-002 | Web pickup requests | MyHarpeth | FreightDesk | Pickup requests | Posting API | On demand | 1450 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Pickup requests. Keeps its four reserved API sessions |
| IF-003 | Dock scans | DockTrak | FreightDesk | Handling-unit scans (load, unload, exception) | SFTP from each terminal | Every 15 min | 107000 | Active | Replace | Active. Payload: handling-unit scans | Edge forwarder &gt; dock.scan.raw.v1 &gt; shipment.event.core.v1 &gt; FreightDesk poster | E03, E04, E05 | Each scan is posted as its own status. A dropped link resends only what was not acknowledged |
| IF-004 | Dock scan history | DockTrak | HDW | Handling-unit scans | SSIS pull from each edge server | Nightly 04:30 | 107000 | Active | Replace | Active. Payload: handling-unit scans | shipment.event.core.v1 &gt; HDW loader | E03, E04, E05 | Every 15 minutes or better, not nightly. An offline terminal arrives when its link returns |
| IF-005 | Dock scans to old tracking site | DockTrak | WebTrace | Handling-unit scans | FTP | Hourly |   | Retired | Drop | Retired already. Not carried forward | Nothing | – | WebTrace shut down May 2021 |
| IF-006 | Load plans and route guide | FreightDesk | DockTrak | Load plan by door, route guide | SFTP to each terminal | Every 30 min | 5200 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Load plans and route guide |
| IF-007 | Stop events | StopMate | FreightDesk | Pickup, stop and delivery events | REST poll | Every 10 min | 21200 | Active | Replace | Active. Payload: pickup, stop or delivery events | StopMate webhook &gt; pickup.stop.raw.v1 &gt; shipment.event.core.v1 &gt; FreightDesk poster | E02, E08, E09, E10, E11 | Signed-by name travels on shipment.signer.core.v1. Driver identity stays behind |
| IF-008 | Delivery and signature to portal | StopMate | MyHarpeth | Delivery events with signed-by name | REST poll | Every 10 min | 5100 | Active | Replace | Active. Payload: pickup, stop or delivery events | shipment.event.core.v1 and shipment.signer.core.v1 &gt; Status writer &gt; Status API | E10 | Portal and FreightDesk now read the same event, so they cannot disagree on it |
| IF-009 | Route dispatch | FreightDesk | StopMate | Pickup and delivery route assignments | REST | Event (queue) | 10900 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Route assignments going out, not stop events coming back |
| IF-010 | Driver hours, city | StopMate | PeopleWorks | Clock in/out | SFTP | Nightly 23:30 | 640 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Clock times for payroll |
| IF-011 | Linehaul arrivals and departures | RoadSense | FreightDesk | Trailer arrival and departure | REST poll | Every 15 min | 900 | Active | Replace | Active. Payload: trailer arrival or departure | RoadSense webhook &gt; fleet.geofence.raw.v1 &gt; Trailer matcher &gt; linehaul.movement.core.v1 &gt; FreightDesk poster | E06, E07 | Posted once per manifest. Trailer number is rewritten on the way in |
| IF-012 | Tractor positions to planning | RoadSense | LinePlan | Tractor position | REST poll | Every 5 min | 98000 | Active | Replace | Active. Payload: tractor position | fleet.position.raw.v1 &gt; fleet.position.core.v1 &gt; LinePlan loader | Positions | LinePlan now gets every ping, where today it takes one in three or four. The loader keeps one current row per tractor |
| IF-013 | Position history | RoadSense | HDW | Tractor and trailer position | SFTP | Nightly 02:15 | 355000 | Active | Replace | Active. Payload: tractor or trailer position | fleet.position.raw.v1 &gt; fleet.position.core.v1 &gt; HDW loader | Positions | Driver ID is removed before it reaches HDW |
| IF-014 | Satellite trailer tracking | TrakSat | FreightDesk | Trailer position | Serial gateway | Every 30 min |   | Retired | Drop | Retired already. Not carried forward | Nothing | – | Replaced by RoadSense 2019 |
| IF-015 | Dimensions | CubeStation | FreightDesk | Shipment dimensions and weight | SFTP | Hourly | 2600 | Active | Replace | Active. Payload: shipment dimensions | Edge forwarder &gt; dock.dimension.raw.v1 &gt; shipment.event.core.v1 &gt; FreightDesk poster | E12 | Posted with status code DIM |
| IF-016 | Rates back to shipment | RateWorks | FreightDesk | Rated charges | DB2 stored procedure | Event (queue) | 5500 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Rated charges |
| IF-017 | Shipments for rating | FreightDesk | RateWorks | Shipment header for rating | Data queue | Event (queue) | 5900 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Shipment header for rating, not status |
| IF-018 | Document index to FreightDesk | PaperTrail | FreightDesk | BOL/POD document index | SFTP | Every 30 min | 11100 | Active | Replace | Active. Payload: BOL/POD document index | Document reader &gt; document.index.raw.v1 &gt; shipment.event.core.v1 &gt; FreightDesk poster | E13 | Posted with status code DOC |
| IF-019 | Document index to portal | PaperTrail | MyHarpeth | BOL/POD document index | SSIS | Hourly | 11100 | Active | Replace | Active. Payload: BOL/POD document index | shipment.event.core.v1 &gt; Status writer &gt; Status API | E13 | Index only. The portal still fetches the image from PaperTrail, as now |
| IF-020 | Outbound invoices | RateWorks | TransLink | EDI 210 freight invoices | File drop | Nightly 22:00 | 4100 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Invoices |
| IF-021 | Status to portal | FreightDesk | MyHarpeth | Shipment status | SQL extract | Every 15 min | 41000 | Active | Replace | Active. Payload: shipment status | shipment.event.core.v1 &gt; Status writer &gt; Status API | E01, E02, E06 to E11, E13, E14 | MyHarpeth asks the status API. Nothing is copied into its database by SVE |
| IF-022 | Status for EDI 214 | FreightDesk | TransLink | Shipment status | File drop | Every 30 min | 23500 | Active | Replace | Active. Payload: shipment status | shipment.event.core.v1 &gt; EDI sender &gt; TransLink inbound folder | E01, E02, E06 to E11, E14 (appointment) | Same SF214IN layout. TransLink itself is unchanged |
| IF-023 | Status to warehouse | FreightDesk | HDW | Shipment status | SSIS | Nightly 03:30 | 66000 | Active | Replace | Active. Payload: shipment status | shipment.event.core.v1 &gt; HDW loader | E01 to E14 | No longer waits for day-end |
| IF-024 | Customer notices | FreightDesk | Notify | Out-for-delivery, delivered and exception status | SQL extract | Every 30 min | 3800 | Active | Replace | Active. Payload: shipment status | shipment.event.core.v1 &gt; Notice sender &gt; Notify REST API | E08, E10, E11 |   |
| IF-025 | Status by fax | FreightDesk | Fax gateway | Shipment status | Spool file | Hourly |   | Retired | Drop | Retired already. Not carried forward | Nothing | – | Last customer moved off in 2021 |
| IF-026 | Status for claims | FreightDesk | ClaimDesk | Delivered and exception status | SQL extract | Nightly 03:45 | 2300 | Active | Replace | Active. Payload: shipment status | shipment.event.core.v1 &gt; ClaimDesk loader | E05, E10, E11, E13, E14 | Adds handling-unit exceptions and documents, as Table 2 asks |
| IF-027 | Trailer load status | FreightDesk | LinePlan | Trailer-load status (pieces and weight loaded) | SQL extract | Every 15 min | 8600 | Active | Replace | Active. Payload: trailer-load status | shipment.event.core.v1 &gt; LinePlan loader | E02, E04, E06, E07, E12 | E04 carries trailer, one piece and its share of shipment weight. LinePlan needs a view that totals them per trailer |
| IF-028 | Revenue posting | FreightDesk | Ledger | Daily revenue journal | File drop | Nightly 03:15 | 420 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Revenue journal |
| IF-029 | Status file for non-EDI customers | FreightDesk | 3 customers | Shipment status | FTP | Every 4 hours | 310 | Active | Replace | Active. Payload: shipment status | shipment.event.core.v1 &gt; Webhook sender | E01, E02, E06 to E11, E14 | Accounts 10447, 22810 and 30962 move to the webhook. Plain FTP ends |
| IF-030 | Fuel card transactions | FuelNet | Ledger | Fuel purchases | SFTP | Nightly 05:00 | 760 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Fuel purchases |
| IF-031 | Fault codes and odometer | RoadSense | FleetShop | Engine fault codes, odometer | REST poll | Hourly | 1900 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Fault codes and odometer, not position |
| IF-032 | Payroll to ledger | PeopleWorks | Ledger | Payroll journal | File drop | Weekly, Wed | 90 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Payroll journal |
| IF-033 | Shop costs | FleetShop | Ledger | Parts and labor cost | File drop | Nightly 21:00 | 350 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Shop costs |
| IF-034 | Linehaul driver hours | RoadSense | PeopleWorks | Hours-of-service log totals | REST poll | Nightly 00:30 | 410 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Hours-of-service totals for payroll |
| IF-035 | Linehaul schedule | LinePlan | FreightDesk | Linehaul schedule and tractor assignments | SQL extract | Every 30 min | 480 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Schedule and assignments, not trailer movement |
| IF-036 | Customer master and lanes | FreightDesk | HDW | Customer master, lanes, terminals | SSIS | Nightly 03:30 | 19800 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Customer master, lanes and terminals |
| IF-037 | Claims payable | ClaimDesk | Ledger | Approved claim payments | File drop | Nightly 20:00 | 25 | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Claim payments |
| IF-038 | Tariff and zip table updates | Tariff bureau | RateWorks | Tariff base rates, zip tables | SFTP | Quarterly |   | Active | Keep | Active, payload not on the SV-02 list | Stays as it is | – | Tariffs and zip tables |
| Count |   | Disposition | Interfaces |   |   |   |   |   |   |   |   |   |   |
|   |   | Replace | 17 |   |   |   |   |   |   |   |   |   |   |
|   |   | Keep | 18 |   |   |   |   |   |   |   |   |   |   |
|   |   | Drop | 3 |   |   |   |   |   |   |   |   |   |   |
|   |   | All | 38 |   |   |   |   |   |   |   |   |   |   |

**Sheet: 2 Streams**

| Part 2. Stream catalog |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every topic on the backbone. Partitions and sizes are read from the sizing tabs. All names follow EA-STD-07 section 3. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Topic | Class | Durability class | Key | Written by | Read by | Partitions | Copies | Least in sync | Writer waits for | Kept | Cleanup | Design rate, messages/s | GB per copy, 2029 | Restricted content | What it holds |
| dock.scan.raw.v1 | raw | 1 | PRO | Ingest service | Normalizer | 3 | 3 | 2 | All in sync | 7 days | delete | 6.5383 | 0.2326 | None | DockTrak scans, all three scan types |
| dock.dimension.raw.v1 | raw | 1 | PRO | Ingest service | Normalizer | 3 | 3 | 2 | All in sync | 7 days | delete | 0.2045 | 0.0049 | None | CubeStation lines |
| pickup.stop.raw.v1 | raw | 1 | PRO | Ingest service | Normalizer | 3 | 3 | 2 | All in sync | 7 days | delete | 2.5032 | 0.1499 | Driver identity, signer name, signature reference | StopMate messages, all five types |
| fleet.geofence.raw.v1 | raw | 1 | Trailer number | Ingest service | Trailer matcher | 3 | 3 | 2 | All in sync | 7 days | delete | 0.0648 | 0.0036 | Driver ID | RoadSense geofence messages |
| fleet.position.raw.v1 | raw | 2 | Tractor number | Ingest service | Normalizer | 3 | 2 | 1 | The leader only | 7 days | delete | 12.2968 | 1.1951 | Driver ID | RoadSense position pings, one message per ping |
| shipment.header.raw.v1 | raw | 1 | PRO | Connect: journal reader | Normalizer | 3 | 3 | 2 | All in sync | 7 days | delete | 1.3857 | 0.1533 | None | Journal entries for SHHDR: new PROs and later changes |
| shipment.status.raw.v1 | raw | 1 | PRO | Connect: journal reader | Normalizer | 3 | 3 | 2 | All in sync | 7 days | delete | 0.5196 | 0.04 | None | Journal entries for SHSTAT written by users. Entries under IFC profiles are dropped at the reader |
| linehaul.manifest.raw.v1 | raw | 1 | Manifest number | Connect: journal reader | Trailer matcher | 3 | 3 | 2 | All in sync | 7 days | delete | 0.1538 | 0.0052 | None | Journal entries for LHMANH (open, closed, broken) |
| linehaul.manifest-line.raw.v1 | raw | 1 | Manifest number | Connect: journal reader | Trailer matcher | 3 | 3 | 2 | All in sync | 7 days | delete | 0.8844 | 0.0208 | None | Journal entries for LHMANL |
| document.index.raw.v1 | raw | 1 | PRO | Connect: document reader | Normalizer | 3 | 3 | 2 | All in sync | 7 days | delete | 0.9103 | 0.0346 | None | PaperTrail change rows |
| shipment.event.core.v1 | core | 1 | PRO | Normalizer; Trailer matcher | FreightDesk poster; Status writer; EDI sender; Webhook sender; Notice sender; Connect: LinePlan, ClaimDesk and HDW loaders | 12 | 3 | 2 | All in sync | 35 days | delete | 7.7464 | 8.5592 | None | All 14 events in Table 2. No driver, no signer |
| shipment.signer.core.v1 | core | 1 | PRO | Normalizer | FreightDesk poster; Status writer | 12 | 3 | 2 | All in sync | 35 days | delete | 0.4738 | 0.2555 | Signer name | Signed-by name on a delivery, tied to the delivery by event\_id. Only its two readers can open it |
| linehaul.movement.core.v1 | core | 1 | Trailer number | Trailer matcher | FreightDesk poster | 3 | 3 | 2 | All in sync | 35 days | delete | 0.0648 | 0.045 | None | One message per trailer arrival or departure, with the manifest number |
| fleet.position.core.v1 | core | 2 | Tractor number | Normalizer | Connect: LinePlan and HDW loaders | 3 | 2 | 1 | The leader only | 35 days | delete | 12.2968 | 17.6879 | None | Positions with the driver ID removed |
| shipment.header.state.v1 | state | 1 | PRO | Normalizer | Normalizer; Trailer matcher | 12 | 3 | 2 | All in sync | Latest per key | compact | – | 1.5604 | None | Latest header per PRO: account, origin, destination, pieces, weight |
| linehaul.manifest.state.v1 | state | 1 | Trailer number | Trailer matcher | Trailer matcher | 3 | 3 | 2 | All in sync | Latest per key | compact | – | 0.0129 | None | The last five manifests per trailer, with PRO list and the times each was closed and broken |
| shipment.normalize.dlq.v1 | dlq | 1 | event\_id | Normalizer | Operations console | 3 | 3 | 2 | All in sync | 14 days | delete | – | – | None | Pointer to the rejected message, the reason and the envelope. No payload (section I) |
| linehaul.match.dlq.v1 | dlq | 1 | event\_id | Trailer matcher | Operations console | 3 | 3 | 2 | All in sync | 14 days | delete | – | – | None | Pointer to the rejected message, the reason and the envelope. No payload (section I) |
| shipment.posting.dlq.v1 | dlq | 1 | event\_id | FreightDesk poster | Operations console | 3 | 3 | 2 | All in sync | 14 days | delete | – | – | None | Pointer to the rejected message, the reason and the envelope. No payload (section I) |
| shipment.store.dlq.v1 | dlq | 1 | event\_id | Status writer | Operations console | 3 | 3 | 2 | All in sync | 14 days | delete | – | – | None | Pointer to the rejected message, the reason and the envelope. No payload (section I) |
| shipment.edi.dlq.v1 | dlq | 1 | event\_id | EDI sender | Operations console | 3 | 3 | 2 | All in sync | 14 days | delete | – | – | None | Pointer to the rejected message, the reason and the envelope. No payload (section I) |
| shipment.webhook.dlq.v1 | dlq | 1 | event\_id | Webhook sender | Operations console | 3 | 3 | 2 | All in sync | 14 days | delete | – | – | None | Pointer to the rejected message, the reason and the envelope. No payload (section I) |
| shipment.notice.dlq.v1 | dlq | 1 | event\_id | Notice sender | Operations console | 3 | 3 | 2 | All in sync | 14 days | delete | – | – | None | Pointer to the rejected message, the reason and the envelope. No payload (section I) |
| shipment.load.dlq.v1 | dlq | 1 | event\_id | Connect (three loaders) | Operations console | 3 | 3 | 2 | All in sync | 14 days | delete | – | – | None | Pointer to the rejected message, the reason and the envelope. No payload (section I) |
| Schemas: one Avro schema per topic in the registry under &lt;topic&gt;-value, compatibility BACKWARD. Raw schemas hold the envelope and the source message untouched as one field. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class 2 topics may elect an out-of-date copy as leader after a site loss. That is what keeps them writable, at the price of the last few seconds of pings (limit: one minute). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Product-internal topics (Kafka Streams repartition and changelog, Connect configuration, offsets and status, the registry log) are named by the products and read by nothing else. Copies 3, least in sync 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The eight dlq topics are sized together on tab 3d. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 2a Access**

| Part 2, continued. Who may read and write each topic |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R = read, W = write. One client certificate per service. Anything not shown is refused. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Topic | Ingest | Connect readers | Connect loaders | Normalizer | Trailer matcher | FreightDesk poster | Status writer | EDI sender | Webhook sender | Notice sender | Operations console | Named support staff | Status API | MyHarpeth | Edge, vendors, customers |
| dock.scan.raw.v1 | W |   |   | R |   |   |   |   |   |   |   | R |   |   |   |
| dock.dimension.raw.v1 | W |   |   | R |   |   |   |   |   |   |   | R |   |   |   |
| pickup.stop.raw.v1 | W |   |   | R |   |   |   |   |   |   |   | R |   |   |   |
| fleet.geofence.raw.v1 | W |   |   |   | R |   |   |   |   |   |   | R |   |   |   |
| fleet.position.raw.v1 | W |   |   | R |   |   |   |   |   |   |   | R |   |   |   |
| shipment.header.raw.v1 |   | W |   | R |   |   |   |   |   |   |   | R |   |   |   |
| shipment.status.raw.v1 |   | W |   | R |   |   |   |   |   |   |   | R |   |   |   |
| linehaul.manifest.raw.v1 |   | W |   |   | R |   |   |   |   |   |   | R |   |   |   |
| linehaul.manifest-line.raw.v1 |   | W |   |   | R |   |   |   |   |   |   | R |   |   |   |
| document.index.raw.v1 |   | W |   | R |   |   |   |   |   |   |   | R |   |   |   |
| shipment.event.core.v1 |   |   | R | W | W | R | R | R | R | R |   | R |   |   |   |
| shipment.signer.core.v1 |   |   |   | W |   | R | R |   |   |   |   |   |   |   |   |
| linehaul.movement.core.v1 |   |   |   |   | W | R |   |   |   |   |   | R |   |   |   |
| fleet.position.core.v1 |   |   | R | W |   |   |   |   |   |   |   | R |   |   |   |
| shipment.header.state.v1 |   |   |   | RW | R |   |   |   |   |   |   |   |   |   |   |
| linehaul.manifest.state.v1 |   |   |   |   | RW |   |   |   |   |   |   |   |   |   |   |
| shipment.normalize.dlq.v1 |   |   |   | W |   |   |   |   |   |   | R | R |   |   |   |
| linehaul.match.dlq.v1 |   |   |   |   | W |   |   |   |   |   | R | R |   |   |   |
| shipment.posting.dlq.v1 |   |   |   |   |   | W |   |   |   |   | R | R |   |   |   |
| shipment.store.dlq.v1 |   |   |   |   |   |   | W |   |   |   | R | R |   |   |   |
| shipment.edi.dlq.v1 |   |   |   |   |   |   |   | W |   |   | R | R |   |   |   |
| shipment.webhook.dlq.v1 |   |   |   |   |   |   |   |   | W |   | R | R |   |   |   |
| shipment.notice.dlq.v1 |   |   |   |   |   |   |   |   |   | W | R | R |   |   |   |
| shipment.load.dlq.v1 |   |   | W |   |   |   |   |   |   |   | R | R |   |   |   |
| The status API, MyHarpeth, terminals, vendors and customers have no access to the backbone at all. The status API reads the database. Everyone outside comes through the gateway. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The console service itself reads only the dlq topics. To show the message a pointer leads to, it uses the certificate of the support person who is signed in, and masks driver and signer fields. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 3 Results**

| Part 3. Sizing results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each result beside its limit and the thing that decides it. Every number on this tab is a formula. |   |   |   |   |   |   |
| Quantity | Result | Unit | Limit | Used | Check | What decides it |
| FreightDesk and the day-end hold |   |   |   |   |   |   |
| Postings waiting at 03:00, design volume | 45257.4 | postings |   |   |   | Two hours of postings at the October worst night, grown to 2029, x1.5 |
| Posting rate needed to be clear by 04:00 | 19.3699 | postings/s | 30 | 0.6457 | OK | FreightDesk: 12 open sessions at 2.5 calls a second |
| Sessions needed | 8 | sessions | 12 | 0.6667 | OK | Day-end. An ordinary peak hour needs three |
| Caught up after reopening | 32.5102 | minutes | 60 | 0.5418 | OK | With all 12 workers running |
| The same, with Nashville just back from 12 hours dark | 46.2354 | minutes | 60 | 0.7706 | OK | Two bad things on one night |
| Postings held by a three-hour FreightDesk role swap: time to clear | 50.9603 | minutes |   |   |   | SV-10 sets no limit for FreightDesk itself |
| Backbone |   |   |   |   |   |   |
| Partitions on shipment.event.core.v1 | 12 | partitions | 24 | 0.5 | OK | The day-end hold: eight workers do not fit in six partitions, so twelve |
| Partitions on topics not joined to it | 3 | partitions | 24 | 0.125 | OK | The smallest the standard allows. Load would fit in one |
| Write rate into each broker at design | 0.0302 | MB/s | 10 | 0.003 | OK | Not a constraint. The rule for surviving a site loss sets the number of brokers, not load |
| Storage on each broker | 31.7391 | GB | 300 | 0.1058 | OK | The 500 GB volume at Chattanooga. About 60% of the total is position pings |
| Terminals |   |   |   |   |   |   |
| Largest 12-hour backlog (Nashville) | 34371.4 | events |   |   |   | October worst 12 hours, grown, x1.5 |
| Size of that backlog | 23.3332 | MB |   |   |   | Small. The edge servers have 64 GB or more free |
| Time to clear it at the set pace | 28.6428 | minutes | 30 | 0.9548 | OK | FreightDesk, not the WAN. At 1 Mbps it would take about three minutes and swamp the posting queue |
| Bandwidth it takes | 0.1086 | Mbps | 1 | 0.1086 | OK | The pace |
| FreightDesk load meanwhile | 26.7984 | postings/s | 30 | 0.8933 | OK | Ordinary peak plus one terminal at the set pace |
| Database, services and hosts |   |   |   |   |   |   |
| Status database with log and backups | 99.1443 | GB | 600 | 0.1652 | OK | 90 days of history after delivery. Two hosts are needed for failover, not for space |
| Webhook calls in progress, every endpoint at its slowest | 17 | calls | 164 | 0.1037 | OK | Five-second answer time |
| Fullest small host, memory with system | 11.5 | GB | 16 | 0.7188 | OK | Sixteen GB per small host |
| Hosts used | 12 | hosts | 12 | 1 | OK | Five large for the three brokers and two database nodes. Seven small for everything else |
| End-to-end time closest to its target (MyHarpeth) | 39.3 | seconds | 60 | 0.655 | OK | RoadSense delivery time and the 15-second page refresh |
| Most of these are small: the volume is a few events a second. The hosts are there to survive the loss of a machine or a site. Eight hosts are fixed by that rule (three brokers, two database nodes, three quorum hosts). The other four run the services, two to a site, because one small host cannot … |   |   |   |   |   |   |

**Sheet: 3a Inputs**

| Part 3. Sizing inputs |   |   |   |   |
|---|---|---|---|---|
| Blue on cream = an input you can change. Everything else in the sizing tabs follows from these and from the counts. |   |   |   |   |
| Input | Value | Unit | Source | Note |
| From the requirements, the standard and the workshop |   |   |   |   |
| Growth per year | 0.09 | a year | SV-12 |   |
| Years to design horizon | 3 | years | SV-12 | October 2026 to October 2029 |
| Growth factor | 1.295 | x | Formula |   |
| Allowance for peaks inside the hour | 1.5 | x | EA-STD-07 s.6 | Also applied to backlog and catch-up, as the standard says |
| Allowance for indexes and open segments | 0.1 |   | EA-STD-07 s.6 |   |
| Canonical event size | 1000 | bytes | EA-STD-07 s.6 |   |
| Share of a data volume that may be used | 0.6 |   | EA-STD-07 s.6 |   |
| Broker throughput to plan on | 10 | MB/s | EA-STD-07 s.6 | Standard large host |
| Raw retention | 7 | days | SV-11 |   |
| Core retention | 35 | days | SV-11 |   |
| Dead-letter retention | 14 | days | EA-STD-07 s.3 |   |
| FreightDesk calls per second per session | 2.5 | calls/s | Workshop s.1 | 400 ms a call at the 95th percentile, one event per call |
| FreightDesk sessions, total | 16 | sessions | Workshop s.1 |   |
| Sessions reserved for MyHarpeth pickups | 4 | sessions | Workshop s.1 |   |
| Sessions open to SVE | 12 | sessions | Formula |   |
| Terminal outage to design for | 12 | hours | SV-08 | The longest in the last year was 545 minutes (Tupelo, January 2026) |
| Time to clear a terminal backlog | 30 | minutes | SV-08 |   |
| Bandwidth a backlog may take | 1 | Mbps | SV-08 |   |
| Status kept after delivery | 90 | days | SV-14 |   |
| Webhook answer time allowed | 5 | seconds | Workshop s.4 |   |
| Webhook customers | 41 | customers | Workshop s.4 |   |
| Design choices made in this document |   |   |   |   |
| Posting workers run | 12 | workers | Section G | One per partition, one session each. Equals the sessions open to SVE |
| Pace of a terminal backlog | 20 | events/s | Section J, D12 | Per terminal. Set below what FreightDesk can absorb on top of normal load |
| EDI file cut | 15 | seconds | Section E | A file is closed every 15 seconds if it holds anything |
| Concurrent calls allowed per webhook customer | 4 | calls | Section E |   |
| Assumptions: not in the source papers, to be confirmed |   |   |   |   |
| Envelope and JSON added to a terminal message | 400 | bytes | Assumed | Eight envelope attributes as text |
| HTTP and TLS overhead on the WAN | 0.1 |   | Assumed | No credit taken for compression |
| SVE stream service, events per second per worker | 100 | events/s | Assumed | Our own Java services. Confirm in the load test |
| SQL Server loader, rows per second per worker | 50 | rows/s | Assumed | Row by row, no batching credit. Confirm in the load test |
| Days a shipment is open before delivery | 10 | days | Assumed | Well above normal transit, to cover holds and appointments |
| Database allowance for indexes and free space | 1 |   | Assumed | 100% on top of row bytes |
| Send ledger row | 300 | bytes | Assumed |   |
| Manifest journal entries per manifest close | 3 | x | Assumed | Open, close and break. The counts hold the close only |
| Header journal entries per new PRO | 3 | x | Assumed | New PRO plus later changes. The counts hold the new PRO only |
| Open portal pages at the busiest time | 500 | pages | Assumed | No count was supplied. Delia Wong to confirm |
| Portal page refresh | 15 | seconds | Workshop s.4 |   |
| Operating system and agents, memory per host | 2 | GB | Assumed |   |

**Sheet: 3b Rates**

| Part 3. Volumes and design rates by topic |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Measured peak hour x growth x 1.5 (EA-STD-07 section 6). Peak hour is the busiest hour of the topic as a whole, not the sum of separate peaks. |   |   |   |   |   |   |   |   |   |
| Facts read from the counts |   |   |   |   |   |   |   |   |   |
| Fact | Value |   |   |   |   |   |   |   |   |
| Shipments on an average closed manifest | 19.0525 |   |   |   |   |   |   |   |   |
| New PROs a day, average | 5476.86 |   |   |   |   |   |   |   |   |
| Interface status rows a day (not read) | 38434.3 |   |   |   |   |   |   |   |   |
| Topic | Messages a day, average | Bytes a message | MB a day, Oct 2026 | Peak hour | Peak hour at | Design rate, messages/s | Design rate, MB/s | Messages a day, 2029 | How the number is made |
| dock.scan.raw.v1 | 107067 | 217.881 | 23.3278 | 12117 | 2026-10-22 03:00 | 6.5383 | 0.0014 | 138654 | Counts: HU\_UNLOAD, HU\_LOAD, HU\_EXCEPTION |
| dock.dimension.raw.v1 | 2615.86 | 186.911 | 0.4889 | 379 | 2026-10-21 02:00 | 0.2045 | 0 | 3387.61 | Counts: DIM\_CAPTURE |
| pickup.stop.raw.v1 | 21207.6 | 708.794 | 15.0318 | 4639 | 2026-10-21 08:00 | 2.5032 | 0.0018 | 27464.4 | Counts: the five StopMate types |
| fleet.geofence.raw.v1 | 901.571 | 402.909 | 0.3633 | 120 | 2026-10-22 20:00 | 0.0648 | 0 | 1167.56 | Counts: GEOFENCE\_ENTER, GEOFENCE\_EXIT |
| fleet.position.raw.v1 | 354762 | 337.82 | 119.845 | 22789 | 2026-10-21 10:00 | 12.2968 | 0.0042 | 459427 | Counts: POSITION |
| shipment.header.raw.v1 | 16430.6 | 935.645 | 15.3732 | 2568 | 2026-10-21 10:00 | 1.3857 | 0.0013 | 21278.1 | Counts: PRO\_CREATE x assumed entries per PRO |
| shipment.status.raw.v1 | 7008.71 | 573 | 4.016 | 963 | 2026-10-21 09:00 | 0.5196 | 0.0003 | 9076.49 | Counts: STATUS\_USER only. STATUS\_IFC is dropped at the reader, so it takes no space |
| linehaul.manifest.raw.v1 | 1339.29 | 388.189 | 0.5199 | 285 | 2026-10-23 21:00 | 0.1538 | 0.0001 | 1734.41 | Counts: LH\_MANIFEST\_CLOSE x assumed entries per manifest |
| linehaul.manifest-line.raw.v1 | 8505.57 | 245.794 | 2.0906 | 1639 | 2026-10-23 20:00 | 0.8844 | 0.0002 | 11015 | Counts: LH\_MANIFEST\_PRO |
| document.index.raw.v1 | 11116.4 | 312.191 | 3.4705 | 1687 | 2026-10-22 15:00 | 0.9103 | 0.0003 | 14396.1 | Counts: DOC\_INDEXED |
| shipment.event.core.v1 | 171669 | 1000 | 171.669 | 14355.9 | 2026-10-22 03:00 | 7.7464 | 0.0077 | 222317 | All 14 events. Each trailer arrival or departure counted once per shipment on the manifest |
| shipment.signer.core.v1 | 5125.14 | 1000 | 5.1251 | 878 | 2026-10-22 10:00 | 0.4738 | 0.0005 | 6637.21 | One per delivery |
| linehaul.movement.core.v1 | 901.571 | 1000 | 0.9016 | 120 | 2026-10-22 20:00 | 0.0648 | 0.0001 | 1167.56 | One per trailer arrival or departure |
| fleet.position.core.v1 | 354762 | 1000 | 354.762 | 22789 | 2026-10-21 10:00 | 12.2968 | 0.0123 | 459427 | One per position ping |
| All topics | 1,063,411.17 |   | 716.985 |   |   | 46.0431 | 0.0302 | 1,377,148.31 | Peaks fall at different hours, so the rate total overstates the real one |
| Rates at the outputs |   |   |   |   |   |   |   |   |   |
| Output | Events a day, average |   |   | Peak hour | Peak hour at | Design rate, events/s |   | Events a day, 2029 | Note |
| FreightDesk postings, ordinary hour | 142908 |   |   | 12599 | 2026-10-22 03:00 | 6.7984 |   | 185070 | All Table 2 events marked Y, with E06 and E07 once per trailer |
| Customer-facing events (EDI, webhook) | 50870.3 |   |   | 6117.31 | 2026-10-21 08:00 | 3.3009 |   | 65878.5 | E01, E02, E06 to E11, E14. Upper limit: as if every shipment had a subscriber |
| Notice events | 10626.9 |   |   | 3457 | 2026-10-21 08:00 | 1.8654 |   | 13762.1 | E08, E10, E11. Upper limit, as above |
| Portal events | 61986.7 |   |   | 6841.31 | 2026-10-21 08:00 | 3.6915 |   | 80274.6 | The customer-facing events plus E13 |
| What changes for FreightDesk |   |   |   |   |   |   |   |   |   |
| Postings a day under SVE, October volume | 142908 |   |   |   |   |   |   |   |   |
| Interface status rows a day now | 38434.3 |   |   |   |   |   |   |   |   |
| Times as many | 3.7182 |   |   |   |   |   |   |   |   |
| Today the jobs collapse piece scans into shipment statuses. Table 2 asks for every scan to be posted, so the FreightDesk status file and journal grow. Isabella Bergstrom to confirm the space. |   |   |   |   |   |   |   |   |   |

**Sheet: 3c Partitions**

| Part 3. Partitions |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Smallest of 3, 6, 12 or 24 that gives the slowest consumer enough workers. Joined topics take the larger count. |   |   |   |   |   |   |   |   |   |
| Topic | Slowest consumer | Design rate, messages/s | Calls/s per worker | Workers needed | Smallest allowed | Partitions set | Workers run | Share of capacity used | What decides it |
| dock.scan.raw.v1 | Normalizer | 6.5383 | 100 | 1 | 3 | 3 | 3 | 0.0218 | Smallest the standard allows |
| dock.dimension.raw.v1 | Normalizer | 0.2045 | 100 | 1 | 3 | 3 | 3 | 0.0007 | Smallest the standard allows |
| pickup.stop.raw.v1 | Normalizer | 2.5032 | 100 | 1 | 3 | 3 | 3 | 0.0083 | Smallest the standard allows |
| fleet.geofence.raw.v1 | Trailer matcher | 0.0648 | 100 | 1 | 3 | 3 | 3 | 0.0002 | Smallest allowed. Joined to linehaul.manifest.state.v1, so the two must match |
| fleet.position.raw.v1 | Normalizer | 12.2968 | 100 | 1 | 3 | 3 | 3 | 0.041 | Smallest the standard allows |
| shipment.header.raw.v1 | Normalizer | 1.3857 | 100 | 1 | 3 | 3 | 3 | 0.0046 | Smallest the standard allows |
| shipment.status.raw.v1 | Normalizer | 0.5196 | 100 | 1 | 3 | 3 | 3 | 0.0017 | Smallest the standard allows |
| linehaul.manifest.raw.v1 | Trailer matcher | 0.1538 | 100 | 1 | 3 | 3 | 3 | 0.0005 | Smallest allowed. Joined to linehaul.manifest-line.raw.v1 |
| linehaul.manifest-line.raw.v1 | Trailer matcher | 0.8844 | 100 | 1 | 3 | 3 | 3 | 0.0029 | Smallest allowed. Joined to linehaul.manifest.raw.v1 |
| document.index.raw.v1 | Normalizer | 0.9103 | 100 | 1 | 3 | 3 | 3 | 0.003 | Smallest the standard allows |
| shipment.event.core.v1 | FreightDesk poster | 19.3699 | 2.5 | 8 | 12 | 12 | 12 | 0.6457 | The day-end hold. An ordinary peak hour would need only the workers shown in the line below the table |
| shipment.signer.core.v1 | FreightDesk poster | 0.4738 | 2.5 | 1 | 3 | 12 | 12 | 0.0158 | Joined to shipment.event.core.v1 by the poster, so it takes the same count |
| linehaul.movement.core.v1 | FreightDesk poster | 0.0648 | 2.5 | 1 | 3 | 3 | 3 | 0.0086 | Read by three of the same 12 posting workers, ahead of their other work. It opens no extra sessions |
| fleet.position.core.v1 | Connect loader | 12.2968 | 50 | 1 | 3 | 3 | 3 | 0.082 | Smallest the standard allows |
| shipment.header.state.v1 | Normalizer | 1.3857 | 100 | 1 | 3 | 12 | 12 | 0.0012 | Joined to shipment events by PRO, so it takes the same count |
| linehaul.manifest.state.v1 | Trailer matcher | 0.1538 | 100 | 1 | 3 | 3 | 3 | 0.0005 | Joined to fleet.geofence.raw.v1, so it takes the same count |
| Each of the eight dlq topics | Operations console | 0 | 100 | 1 | 3 | 3 | 3 | 0 | Smallest the standard allows |
| Posting workers for an ordinary peak hour |   |   |   | 3 |   |   |   |   |   |
| Sessions open to SVE |   |   |   | 12 |   |   |   |   |   |
| Workers within the sessions open? |   |   |   | OK |   |   |   |   |   |
| Webhook calls in progress |   |   |   |   |   |   |   |   |   |
| If every event went by webhook, calls/s |   |   |   | 3.3009 |   |   |   |   |   |
| Calls in progress if each took the full five seconds |   |   |   | 17 |   |   |   |   |   |
| Calls the sender can have in progress |   |   |   | 164 |   |   |   |   |   |
| Webhook calls are made from the send ledger, not from the partition, so a slow endpoint holds no partition and needs no extra ones. |   |   |   |   |   |   |   |   |   |
| Raw events are matched to shipment.header.state.v1 only after the normalizer has spread them by PRO across 12 internal partitions, so the join rule holds. |   |   |   |   |   |   |   |   |   |

**Sheet: 3d Storage**

| Part 3. Storage |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Backbone storage per broker, then the status database. Limit is 60% of the data volume. |   |   |   |   |   |   |   |
| Topic | Messages a day, 2029 | Bytes a message | Days kept | GB per copy | Copies | Class | Note |
| dock.scan.raw.v1 | 138654 | 217.881 | 7 | 0.2326 | 3 | 1 |   |
| dock.dimension.raw.v1 | 3387.61 | 186.911 | 7 | 0.0049 | 3 | 1 |   |
| pickup.stop.raw.v1 | 27464.4 | 708.794 | 7 | 0.1499 | 3 | 1 |   |
| fleet.geofence.raw.v1 | 1167.56 | 402.909 | 7 | 0.0036 | 3 | 1 |   |
| fleet.position.raw.v1 | 459427 | 337.82 | 7 | 1.1951 | 2 | 2 |   |
| shipment.header.raw.v1 | 21278.1 | 935.645 | 7 | 0.1533 | 3 | 1 |   |
| shipment.status.raw.v1 | 9076.49 | 573 | 7 | 0.04 | 3 | 1 |   |
| linehaul.manifest.raw.v1 | 1734.41 | 388.189 | 7 | 0.0052 | 3 | 1 |   |
| linehaul.manifest-line.raw.v1 | 11015 | 245.794 | 7 | 0.0208 | 3 | 1 |   |
| document.index.raw.v1 | 14396.1 | 312.191 | 7 | 0.0346 | 3 | 1 |   |
| shipment.event.core.v1 | 222317 | 1000 | 35 | 8.5592 | 3 | 1 |   |
| shipment.signer.core.v1 | 6637.21 | 1000 | 35 | 0.2555 | 3 | 1 |   |
| linehaul.movement.core.v1 | 1167.56 | 1000 | 35 | 0.045 | 3 | 1 |   |
| fleet.position.core.v1 | 459427 | 1000 | 35 | 17.6879 | 2 | 2 |   |
| shipment.header.state.v1 | 709269 | 1000 | 2 | 1.5604 | 3 | 1 | Every PRO open or delivered in the last 90 days, x2 until compaction runs. Days column holds the x2 |
| linehaul.manifest.state.v1 | 1500 | 3905.25 | 2 | 0.0129 | 3 | 1 | About 1,500 trailers assumed, last five manifests each, x2 as above |
| All eight dlq topics | 1377.15 | 1000 | 14 | 0.0212 | 3 | 1 | Assumes one message in a thousand is parked |
| Streams and Connect working topics | 228174 | 1000 | 7 | 1.7569 | 3 | 1 | Internal repartition, changelog and offset topics. Assumed no larger than a week of raw messages at 1,000 bytes |
| Total on one broker |   |   |   | 31.7391 |   |   | Every topic counted on every broker. Class 2 topics have two copies, so one broker holds less than this |
| Smallest broker data volume, GB |   |   |   | 500 |   |   | sve-cha-l1. The other two have 1,000 GB |
| Usable at 60%, GB |   |   |   | 300 |   |   |   |
| Used, as a share of usable |   |   |   | 0.1058 |   |   |   |
| Of which class 1 topics, GB |   |   |   | 12.8561 |   |   |   |
| Of which positions (class 2), GB |   |   |   | 18.883 |   |   |   |
| Write rate into one broker at design, MB/s |   |   |   | 0.0302 |   |   | One copy of everything lands on each broker, so the topic total is the broker rate |
| Share of the planning rate |   |   |   | 0.003 |   |   |   |
| Status database |   |   |   |   |   |   |   |
| Table group | Rows a day, 2029 | Bytes a row | Days kept | GB |   |   | Note |
| Event history for the portal | 80274.6 | 1000 | 100 | 16.0549 |   |   | Ten event types the portal takes, at canonical size |
| Send ledger: EDI | 65878.5 | 300 | 100 | 3.9527 |   |   | Upper limit, as if every event went by EDI |
| Send ledger: webhook | 65878.5 | 300 | 100 | 3.9527 |   |   | Upper limit |
| Send ledger: notices | 13762.1 | 300 | 100 | 0.8257 |   |   | Upper limit |
| Database |   |   |   | 24.7861 |   |   |   |
| With log, plus backups of seven days held on the same volume |   |   |   | 99.1443 |   |   | Database x4: live copy, one full backup, change files and write-ahead log |
| Usable at 60% of 1,000 GB |   |   |   | 600 |   |   |   |
| Used, as a share of usable |   |   |   | 0.1652 |   |   |   |
| Status API calls/s at the busiest time |   |   |   | 33.3333 |   |   | One lookup by PRO per open page per refresh. Rests on an assumed page count |

**Sheet: 3e Day-end**

| Part 3. The day-end hold |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Postings held from 01:00 to 03:00 Central plus arrivals to 04:00, against what FreightDesk can take. Each of the seven nights in the counts. |   |   |   |   |   |   |   |   |
| Night of | Mon 19 | Tue 20 | Wed 21 | Thu 22 | Fri 23 | Sat 24 | Sun 25 | Worst |
| Postings due 01:00 to 02:00 | 6565 | 10689 | 10883 | 11220 | 11242 | 7011 | 1041 | 11242 |
| Postings due 02:00 to 03:00 | 7052 | 11181 | 11405 | 12078 | 11557 | 7235 | 1117 | 12078 |
| Postings due 03:00 to 04:00 | 7469 | 11945 | 11999 | 12599 | 12427 | 8028 | 1233 | 12599 |
| Held at 03:00, design volume | 26451.6 | 42483.4 | 43295.4 | 45257.4 | 44288 | 27673.5 | 4192.01 | 45257.4 |
| Arriving 03:00 to 04:00, design volume | 14508.9 | 23203.7 | 23308.6 | 24474.1 | 24140 | 15594.7 | 2395.16 | 24474.1 |
| To post between 03:00 and 04:00 | 40960.5 | 65687.1 | 66604 | 69731.5 | 68428 | 43268.2 | 6587.16 | 69731.5 |
| Rate needed, postings/s | 11.3779 | 18.2464 | 18.5011 | 19.3699 | 19.0078 | 12.0189 | 1.8298 | 19.3699 |
| Sessions needed | 5 | 8 | 8 | 8 | 8 | 5 | 1 | 8 |
| Rate with the workers run, postings/s | 30 | 30 | 30 | 30 | 30 | 30 | 30 | 30 |
| Minutes after 03:00 to catch up | 16.9759 | 30.0603 | 30.6728 | 32.5102 | 31.6871 | 17.9688 | 2.3817 | 32.5102 |
| Latest time FreightDesk may reopen and still make 04:00 | 03:37 | 03:23 | 03:22 | 03:21 | 03:21 | 03:35 | 03:56 | 03:21 |
| Rate if arrivals and departures were posted per shipment | 12.7417 | 20.7596 | 20.7123 | 22.0389 | 21.3749 | 13.3437 | 2.083 | 22.0389 |
| The same night with Nashville back from a 12-hour outage |   |   |   |   |   |   |   |   |
| Item | Value | Note |   |   |   |   |   |   |
| Nashville scans from the ten hours before 01:00 on the worst night | 9836 | 15:00 Wednesday to 01:00 Thursday, the hours not already in the table above |   |   |   |   |   |   |
| The same, design volume | 19106.9 |   |   |   |   |   |   |   |
| To post between 03:00 and 04:00 | 88838.3 |   |   |   |   |   |   |   |
| Rate needed, postings/s | 24.6773 |   |   |   |   |   |   |   |
| Minutes after 03:00 to catch up | 46.2354 |   |   |   |   |   |   |   |
| Fits before 04:00? | OK |   |   |   |   |   |   |   |
| FreightDesk away for a three-hour role swap at the busiest time |   |   |   |   |   |   |   |   |
| Busiest three hours of postings, design volume | 70941.7 |   |   |   |   |   |   |   |
| Minutes to catch up once it is back | 50.9603 |   |   |   |   |   |   |   |
| Minute profile for the worst night (Thursday 22 October counts at design volume) |   |   |   |   |   |   |   |   |
| Time (Central) | Arrived since 01:00 | Posted | Waiting |   |   |   |   |   |
| 01:00 | 0 | 0 | 0 |   |   |   |   |   |
| 01:05 | 1816.28 | 0 | 1816.28 |   |   |   |   |   |
| 01:10 | 3632.56 | 0 | 3632.56 |   |   |   |   |   |
| 01:15 | 5448.83 | 0 | 5448.83 |   |   |   |   |   |
| 01:20 | 7265.11 | 0 | 7265.11 |   |   |   |   |   |
| 01:25 | 9081.39 | 0 | 9081.39 |   |   |   |   |   |
| 01:30 | 10897.7 | 0 | 10897.7 |   |   |   |   |   |
| 01:35 | 12713.9 | 0 | 12713.9 |   |   |   |   |   |
| 01:40 | 14530.2 | 0 | 14530.2 |   |   |   |   |   |
| 01:45 | 16346.5 | 0 | 16346.5 |   |   |   |   |   |
| 01:50 | 18162.8 | 0 | 18162.8 |   |   |   |   |   |
| 01:55 | 19979.1 | 0 | 19979.1 |   |   |   |   |   |
| 02:00 | 21795.3 | 0 | 21795.3 |   |   |   |   |   |
| 02:05 | 23750.5 | 0 | 23750.5 |   |   |   |   |   |
| 02:10 | 25705.7 | 0 | 25705.7 |   |   |   |   |   |
| 02:15 | 27660.8 | 0 | 27660.8 |   |   |   |   |   |
| 02:20 | 29616 | 0 | 29616 |   |   |   |   |   |
| 02:25 | 31571.2 | 0 | 31571.2 |   |   |   |   |   |
| 02:30 | 33526.4 | 0 | 33526.4 |   |   |   |   |   |
| 02:35 | 35481.5 | 0 | 35481.5 |   |   |   |   |   |
| 02:40 | 37436.7 | 0 | 37436.7 |   |   |   |   |   |
| 02:45 | 39391.9 | 0 | 39391.9 |   |   |   |   |   |
| 02:50 | 41347 | 0 | 41347 |   |   |   |   |   |
| 02:55 | 43302.2 | 0 | 43302.2 |   |   |   |   |   |
| 03:00 | 45257.4 | 0 | 45257.4 |   |   |   |   |   |
| 03:05 | 47296.9 | 9000 | 38296.9 |   |   |   |   |   |
| 03:10 | 49336.4 | 18000 | 31336.4 |   |   |   |   |   |
| 03:15 | 51375.9 | 27000 | 24375.9 |   |   |   |   |   |
| 03:20 | 53415.4 | 36000 | 17415.4 |   |   |   |   |   |
| 03:25 | 55454.9 | 45000 | 10454.9 |   |   |   |   |   |
| 03:30 | 57494.4 | 54000 | 3494.43 |   |   |   |   |   |
| 03:35 | 59533.9 | 59533.9 | 0 |   |   |   |   |   |

… (5 more rows in the original file)

**Sheet: 3f Terminal dark**

| Part 3. A terminal dark for 12 hours |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Worst 12 consecutive hours at each terminal (SV-08), then how long the backlog takes and what it uses. |   |   |   |   |   |   |   |   |   |   |   |
| Terminal | City | Busiest 12 hours, messages | 12 hours ending with the hour | Design volume | MB to send | Minutes at 1 Mbps | Pace needed, events/s | Minutes at the set pace | Mbps at the set pace | Disk needed as % of free | Meets SV-08 |
| NSH | Nashville | 17694 | 2026-10-22 05:00 | 34371.4 | 23.3332 | 3.1111 | 19.0952 | 28.6428 | 0.1086 | 0.0001 | OK |
| MEM | Memphis | 13535 | 2026-10-23 05:00 | 26292.3 | 17.8487 | 2.3798 | 14.6068 | 21.9103 | 0.1086 | 0.0001 | OK |
| ATL | Atlanta | 15068 | 2026-10-22 05:00 | 29270.2 | 19.8703 | 2.6494 | 16.2612 | 24.3919 | 0.1086 | 0.0001 | OK |
| LOU | Louisville | 11314 | 2026-10-22 05:00 | 21977.9 | 14.9199 | 1.9893 | 12.21 | 18.3149 | 0.1086 | 0.0001 | OK |
| BHM | Birmingham | 9825 | 2026-10-23 05:00 | 19085.5 | 12.9563 | 1.7275 | 10.603 | 15.9046 | 0.1086 | 0.0001 | OK |
| KNX | Knoxville | 8468 | 2026-10-22 05:00 | 16449.5 | 11.1668 | 1.4889 | 9.1386 | 13.7079 | 0.1086 | 0.0001 | OK |
| CLT | Charlotte | 3802 | 2026-10-22 05:00 | 7385.55 | 5.0137 | 0.6685 | 4.1031 | 6.1546 | 0.1086 | 0 | OK |
| IND | Indianapolis | 3701 | 2026-10-22 05:00 | 7189.35 | 4.8805 | 0.6507 | 3.9941 | 5.9911 | 0.1086 | 0 | OK |
| CIN | Cincinnati | 3119 | 2026-10-22 05:00 | 6058.79 | 4.1131 | 0.5484 | 3.366 | 5.049 | 0.1086 | 0 | OK |
| STL | St. Louis | 2845 | 2026-10-22 05:00 | 5526.54 | 3.7517 | 0.5002 | 3.0703 | 4.6054 | 0.1086 | 0 | OK |
| CHT | Chattanooga | 2674 | 2026-10-22 05:00 | 5194.36 | 3.5262 | 0.4702 | 2.8858 | 4.3286 | 0.1086 | 0 | OK |
| HSV | Huntsville | 2267 | 2026-10-22 06:00 | 4403.75 | 2.9895 | 0.3986 | 2.4465 | 3.6698 | 0.1086 | 0 | OK |
| LIT | Little Rock | 2237 | 2026-10-22 05:00 | 4345.47 | 2.95 | 0.3933 | 2.4141 | 3.6212 | 0.1086 | 0 | OK |
| JAN | Jackson | 1963 | 2026-10-23 05:00 | 3813.21 | 2.5886 | 0.3452 | 2.1185 | 3.1777 | 0.1086 | 0 | OK |
| GSP | Greenville | 2000 | 2026-10-22 04:00 | 3885.09 | 2.6374 | 0.3517 | 2.1584 | 3.2376 | 0.1086 | 0 | OK |
| GSO | Greensboro | 2016 | 2026-10-21 04:00 | 3916.17 | 2.6585 | 0.3545 | 2.1756 | 3.2635 | 0.1086 | 0 | OK |
| LEX | Lexington | 1676 | 2026-10-22 04:00 | 3255.7 | 2.2102 | 0.2947 | 1.8087 | 2.7131 | 0.1086 | 0 | OK |
| EVV | Evansville | 1509 | 2026-10-22 05:00 | 2931.3 | 1.9899 | 0.2653 | 1.6285 | 2.4427 | 0.1086 | 0 | OK |
| MGM | Montgomery | 1463 | 2026-10-22 05:00 | 2841.94 | 1.9293 | 0.2572 | 1.5789 | 2.3683 | 0.1086 | 0 | OK |
| MOB | Mobile | 1435 | 2026-10-23 05:00 | 2787.55 | 1.8923 | 0.2523 | 1.5486 | 2.323 | 0.1086 | 0 | OK |
| TRI | Tri-Cities (Blountville) | 1304 | 2026-10-22 04:00 | 2533.08 | 1.7196 | 0.2293 | 1.4073 | 2.1109 | 0.1086 | 0 | OK |
| MCN | Macon | 1194 | 2026-10-23 04:00 | 2319.4 | 1.5745 | 0.2099 | 1.2886 | 1.9328 | 0.1086 | 0 | OK |
| JKS | Jackson | 1085 | 2026-10-22 05:00 | 2107.66 | 1.4308 | 0.1908 | 1.1709 | 1.7564 | 0.1086 | 0 | OK |
| BWG | Bowling Green | 940 | 2026-10-21 06:00 | 1825.99 | 1.2396 | 0.1653 | 1.0144 | 1.5217 | 0.1086 | 0 | OK |
| PAD | Paducah | 843 | 2026-10-22 06:00 | 1637.56 | 1.1117 | 0.1482 | 0.9098 | 1.3646 | 0.1086 | 0 | OK |
| TUP | Tupelo | 817 | 2026-10-22 05:00 | 1587.06 | 1.0774 | 0.1437 | 0.8817 | 1.3225 | 0.1086 | 0 | OK |
| Worst |   | 17694 |   | 34371.4 | 23.3332 | 3.1111 | 19.0952 | 28.6428 | 0.1086 | 0.0001 | OK |
| Behind the table |   |   |   |   |   |   |   |   |   |   |   |
| Source bytes per dock message |   |   | 217.143 |   |   |   |   |   |   |   |   |
| FreightDesk load while one terminal catches up, postings/s |   |   | 26.7984 |   |   |   |   |   |   |   |   |
| FreightDesk can take, postings/s |   |   | 30 |   |   |   |   |   |   |   |   |
| Two largest terminals back together: minutes for FreightDesk |   |   | 45.7163 |   |   |   |   |   |   |   |   |
| The 1 Mbps limit is not what governs. A backlog sent as fast as the link allows would reach FreightDesk in one lump and push every other terminal past its two-minute target, so the forwarder is held to a pace instead. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 3g Latency**

| Part 3. End-to-end time |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 95th percentile of each step, added. Adding 95th percentiles overstates the total slightly, which is the safe side. |   |   |   |   |   |   |   |   |   |   |   |   |
| Consumer | Slowest source for it | Source to us, s | Upload and take in, s | Normalize or match, s | Service, s | Wait in file or page, s | Target system, s | Queue allowance, s | Total, s | Target, s | Meets | Note |
| MyHarpeth | RoadSense | 20 | 1 | 2 | 1 | 15 | 0.3 | 0 | 39.3 | 60 | OK | The page asks every 15 seconds. 0.3 is the status API |
| FreightDesk | RoadSense | 20 | 1 | 2 | 0 | 0 | 0.4 | 5 | 28.4 | 120 | OK | Outside day-end. At the design peak the 12 workers are under a quarter busy |
| Customer webhook | RoadSense | 20 | 1 | 2 | 1 | 0 | 5 | 0 | 29 | 120 | OK | Takes the full five seconds allowed |
| LinePlan | RoadSense | 20 | 1 | 2 | 5 | 0 | 1 | 0 | 29 | 120 | OK | Loader writes at least every five seconds |
| EDI 214 | RoadSense | 20 | 1 | 2 | 1 | 135 | 40 | 0 | 199 | 300 | OK | File cut, then TransLink polls every 120 s and takes 40 s to map and send |
| Notify | StopMate | 8 | 1 | 1 | 1 | 0 | 2 | 0 | 13 | 300 | OK | Two seconds assumed for the Notify call |
| ClaimDesk | PaperTrail | 10 | 1 | 1 | 5 | 0 | 1 | 0 | 18 | 900 | OK | Five seconds to write the index row, five for change capture |
| HDW | RoadSense | 20 | 1 | 2 | 5 | 0 | 1 | 0 | 29 | 900 | OK |   |
| Source times |   |   |   |   |   |   |   |   |   |   |   |   |
| Source | Seconds to us | Basis |   |   |   |   |   |   |   |   |   |   |
| StopMate | 8 | Workshop section 3 |   |   |   |   |   |   |   |   |   |   |
| RoadSense geofence | 20 | Workshop section 3 |   |   |   |   |   |   |   |   |   |   |
| DockTrak | 7 | Two seconds to the edge server, then a five-second forwarder read (our choice) |   |   |   |   |   |   |   |   |   |   |
| CubeStation | 10 | Five seconds to the folder, then a five-second forwarder read |   |   |   |   |   |   |   |   |   |   |
| PaperTrail | 10 | Five seconds to the index, then five for change capture (assumed) |   |   |   |   |   |   |   |   |   |   |
| FreightDesk journal | 5 | Workshop section 1 |   |   |   |   |   |   |   |   |   |   |
| The upload, normalize, service and Notify figures are our allowances for software not yet built. The load test replaces them. The closest result to its target is marked by the smallest gap in columns J and K: MyHarpeth. |   |   |   |   |   |   |   |   |   |   |   |   |

… (4 more sheets in the original file: 3h Hosts, Hourly, TermHour, Counts)
