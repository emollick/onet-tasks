# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACR-2026-07\_SoilDock\_Review\_Form.xlsx

[Open the file](inputs/ACR-2026-07_SoilDock_Review_Form.xlsx) · Excel workbook, 13 KB

**Sheet: Cover**

| Application Conformance Review |   |
|---|---|
| AID-FRM-011 Rev 3  \|  Use with AID-STD-010 |   |
| Review no. | ACR-2026-07 |
| Application | SoilDock |
| Version | 2.4.0-rc2 |
| Site | Tifton (TIF) |
| Developer | Austin Wheeler |
| Submitted | 2026-03-13 |
| Planned go-live | 2026-03-30 |
| Standard and revision | AID-STD-010 Rev 5 |
| Reviewer |   |
| Review date |   |
| Files reviewed |   |

**Sheet: Checklist**

| Checklist |   |   |   |   |   |
|---|---|---|---|---|---|
| Result: C conforms, N does not conform, X covered by exception, NA not applicable |   |   |   |   |   |
| No. | Class | Requirement | Result | Evidence | Finding or exception no. |
| 5  Application structure |   |   |   |   |   |
| ARC-01 | B | Reader access through shared library |   |   |   |
| ARC-02 | A | No direct database access |   |   |   |
| ARC-03 | B | Filtering at the edge |   |   |   |
| ARC-04 | B | Site values in configuration |   |   |   |
| ARC-05 | B | Service and health check |   |   |   |
| ARC-06 | B | Shared library versions |   |   |   |
| 6  Tags and encoding |   |   |   |   |   |
| TAG-01 | A | EPC schemes and decoding |   |   |   |
| TAG-02 | B | Foreign tags |   |   |   |
| TAG-03 | A | No write, lock or kill |   |   |   |
| TAG-04 | B | Encoding applications |   |   |   |
| TAG-05 | B | Legacy tags |   |   |   |
| 7  Readers |   |   |   |   |   |
| RDR-01 | A | Radiated power |   |   |   |
| RDR-02 | B | Reader settings profile |   |   |   |
| RDR-03 | B | Firmware |   |   |   |
| RDR-04 | B | Time source |   |   |   |
| RDR-05 | A | Reader hardening |   |   |   |
| RDR-06 | C | Reader names |   |   |   |
| RDR-07 | B | Keepalive and link alarm |   |   |   |
| RDR-08 | B | Handheld applications |   |   |   |
| 8  Events |   |   |   |   |   |
| EVT-01 | A | EPCIS format |   |   |   |
| EVT-02 | B | Event time |   |   |   |
| EVT-03 | B | Event vocabulary |   |   |   |
| EVT-04 | A | Event identity |   |   |   |
| EVT-05 | B | Locations |   |   |   |
| EVT-06 | B | One event per pass |   |   |   |
| 9  Messaging |   |   |   |   |   |
| MSG-01 | B | Topic names |   |   |   |
| MSG-02 | A | Delivery |   |   |   |
| MSG-03 | A | Store and forward |   |   |   |
| MSG-04 | B | Retry |   |   |   |
| MSG-05 | B | Rejected events |   |   |   |
| 10  Security and privacy |   |   |   |   |   |
| SEC-01 | A | Secrets in the vault |   |   |   |
| SEC-02 | A | Encrypted connections |   |   |   |
| SEC-03 | B | Service accounts |   |   |   |
| SEC-04 | A | No personal data |   |   |   |
| 11  Logging and monitoring |   |   |   |   |   |
| LOG-01 | B | Structured logs |   |   |   |
| LOG-02 | C | Log level |   |   |   |
| LOG-03 | B | Metrics |   |   |   |
| 12  Release practice |   |   |   |   |   |
| REL-01 | B | Version numbers |   |   |   |
| REL-02 | B | Unit tests and code review |   |   |   |
| REL-03 | A | Read accuracy |   |   |   |
| REL-04 | B | Rollback |   |   |   |
| REL-05 | B | Outage test |   |   |   |

**Sheet: Reader power**

| Reader power (RDR-01) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row for each enabled antenna port. Limits: 30.0 dBm at the antenna, 36.0 dBm EIRP |   |   |   |   |   |   |   |   |
| Reader | Port | Transmit power, dBm | Cable loss, dB | At antenna, dBm | Antenna gain, dBi | EIRP, dBm | Within limits? (Y/N) | Highest transmit setting allowed, dBm |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One row for each result of N |   |   |   |   |   |   |
| Finding | Requirement | Class | Location | What was found | Correction needed | Due |

**Sheet: Decision**

| Decision |   |   |   |   |   |
|---|---|---|---|---|---|
| Counts fill in from the Checklist. Decision rules are in section 4.4 of the standard |   |   |   |   |   |
| Class | C | N | X | NA | Total |
| A | 0 | 0 | 0 | 0 | 0 |
| B | 0 | 0 | 0 | 0 | 0 |
| C | 0 | 0 | 0 | 0 | 0 |
| Total | 0 | 0 | 0 | 0 | 0 |
| Decision |   |   |   |   |   |
| Basis |   |   |   |   |   |
| Needed before it is submitted again |   |   |   |   |   |
| Reviewer | Name |   | Date |   |   |
| Auto-ID Architecture | Name |   | Date |   |   |

**Sheet: Exceptions**

| Exceptions on file for SoilDock |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From the Auto-ID exception register, March 16, 2026 |   |   |   |   |   |   |   |   |
| Exception | Requirement | Sites | What is allowed | Conditions | Approved by | Approved | Expires | Status |
| EX-2025-006 | RDR-03 | VLD | R700 readers at Valdosta doors 1 and 2 stay on firmware 7.6.1. | None | Latoya Martin | 2025-04-22 | 2025-10-31 | Closed |
| EX-2025-014 | SEC-01 | TIF | Broker password in the SoilDock configuration file while Tifton is set up on the vault. | File readable only by the service account. Vault used once Tifton is set up. | Mark Webb | 2025-11-18 | 2026-02-28 | Expired |
| EX-2025-019 | ARC-02 | VLD, TIF | SoilDock looks up the customer number for a cart directly in LinenTrak until the cart topic is ready. | Read-only account. View v\_cart\_customer only. Encrypted connection. Timeout of 2 seconds or less. Dock keeps running if LinenTrak is down. | Glenda Wood | 2025-12-09 | 2026-06-30 | Open |

## AID-STD-010\_Rev5\_RFID\_Application\_Standard.pdf

[Open the file](inputs/AID-STD-010_Rev5_RFID_Application_Standard.pdf) · PDF, 225 KB

```
--- page 1 of 6 ---
Alapaha Linen Service  |  Auto-ID Systems
RFID Application Architecture and Practice Standard
Document
Revision
Effective
Owner
Approved by
AID-STD-010
5
February 2, 2026
Latoya Martin, Auto-ID 
Architecture
Alexander Grant, 
Director of IT
1  Purpose and scope
This standard sets out how RFID applications are built at Alapaha Linen Service. It applies to every application 
that takes reads from a UHF reader at the Valdosta, Tifton, Dothan and Lake City plants, whether written here or 
by a contractor. Each release is reviewed against it before it goes into production.
2  References

GS1 EPC Tag Data Standard (TDS), 96-bit schemes

GS1 EPC UHF Gen2 air interface (ISO/IEC 18000-63)

GS1 EPCIS 2.0 and Core Business Vocabulary (CBV) 2.0

47 CFR 15.247, operation in the 902-928 MHz band

AID-FRM-011 Application Conformance Review form
3  Requirement classes
Class
Meaning
A
Failure can lose or corrupt linen data, break the law or open a security hole. Must be met before release.
B
Expected practice. A small number may be corrected shortly after release.
C
Recommended. Recorded as an advisory.
4  How a release is reviewed
4.1  Results
The reviewer gives every requirement in sections 5 to 12 one result.
Result
Use when
C
Conforms.
N
Does not conform. Any part not met makes the whole requirement N.
X
Does not conform, but an approved exception covers it. The exception has to be in force on the review date 
and its conditions have to be met. Otherwise the result is N.
NA
The requirement is for a kind of application or equipment this release does not include.
4.2  Evidence
Each C, N and X result names the evidence: file and line or function, configuration key, reader and antenna port, 
message, or section of the release notes. For NA, say why. Do not copy passwords or keys into the form.
AID-STD-010 Rev 5  |  Effective February 2, 2026    Page 1

--- page 2 of 6 ---
Alapaha Linen Service  |  Auto-ID Systems
4.3  Findings
Each N gets one numbered finding (F-01, F-02 and so on) with the location, what is wrong and the correction 
needed. The correction is specific enough for the developer to work from. Radiated power is worked out for 
every enabled antenna port on the Reader power sheet.
4.4  Decision
Decision
When
Corrections due
Approved
No Class A or B result of N.
Class C at the next planned release.
Approved with conditions
No Class A result of N, and no more than 
three Class B.
Class B within 30 calendar days of go-live. 
Class C at the next planned release.
Not approved
Any Class A result of N, or more than three 
Class B.
Class A and B before the release is 
submitted again. Class C at the next 
planned release.
A release that is submitted again is reviewed on its findings and on anything else that changed.
5  Application structure
No.
Class
Requirement
ARC-01
B
Application code reaches readers only through alu_device, including inputs and outputs. It 
opens no socket, LLRP or HTTP connection to a reader of its own.
ARC-02
A
The application does not connect to the LinenTrak database or any other business system's 
database. Data goes through the broker.
ARC-03
B
Raw tag reads stay on the edge host. Only the business events in Appendix C are published.
ARC-04
B
Values that change from site to site are in the configuration file, not in code. This covers reader 
names and addresses, read points, door assignments, RSSI floors and timers.
ARC-05
B
The application runs as a managed service that restarts by itself, and answers GET /health with 
reader link, broker link and queue depth.
ARC-06
B
Shared libraries are at or above the versions in Appendix B.
6  Tags and encoding
No.
Class
Requirement
TAG-01
A
Linen and garments carry GRAI-96 and carts carry GIAI-96, both on GS1 Company Prefix 
0899471. The application decodes them per the GS1 Tag Data Standard and publishes them as 
EPC pure identity URIs.
TAG-02
B
Tags that are not ours are dropped at the edge. Their EPCs are not published. The number 
dropped is carried in the cart count event as alu:foreignCount.
TAG-03
A
An application that is not an encoding application issues no write, lock or kill command.
TAG-04
B
An encoding application reads back every EPC it writes and locks EPC memory with the site 
access password held in the vault.
TAG-05
B
Tags still carrying the chip maker's default EPC (begins E280) are reported in a legacy tag event 
in the form urn:epc:raw:96.x followed by 24 upper-case hex digits.
AID-STD-010 Rev 5  |  Effective February 2, 2026    Page 2

--- page 3 of 6 ---
Alapaha Linen Service  |  Auto-ID Systems
7  Readers
No.
Class
Requirement
RDR-01
A
Region is FCC, 902-928 MHz. On every enabled antenna port, power at the antenna (transmit 
power less cable loss) is no more than 30.0 dBm, and EIRP (power at the antenna plus antenna 
gain) is no more than 36.0 dBm. Use the cable loss and gain recorded in the reader settings 
export. Gain is the maximum linear gain in dBi.
RDR-02
B
Session, search mode, RF mode and population estimate match the profile in Appendix A for 
how the reader is used.
RDR-03
B
Reader firmware is on the approved list in Appendix B.
RDR-04
B
Readers take time from two company NTP servers.
RDR-05
A
Default passwords are changed. HTTP, Telnet and FTP are off. LLRP runs over TLS on port 5085 
and plain LLRP on 5084 is off.
RDR-06
C
Names follow SITE-AREA-FUNCTION-NN with a two-digit number, for example VLD-CLN-PTL-02. 
Functions are PTL (portal), TUN (tunnel), TBL (table) and HHD (handheld).
RDR-07
B
Reader keepalive is 30 seconds or less. The application raises an alarm within 90 seconds of 
losing a reader.
RDR-08
B
Handheld applications keep working out of Wi-Fi coverage and sign the user out after 10 
minutes idle.
8  Events
No.
Class
Requirement
EVT-01
A
Events are EPCIS 2.0 JSON, one event to a message, with @context, type, eventID, eventTime, 
eventTimeZoneOffset, action, bizStep, disposition, readPoint and bizLocation.
EVT-02
B
eventTime is UTC with milliseconds, ending in Z. eventTimeZoneOffset is the offset in force at 
the site at the time of the event.
EVT-03
B
Event type, action, bizStep and disposition match Appendix C.
EVT-04
A
Each event gets one eventID when it is created. A resend carries the same eventID, so that a 
receiver can discard repeats.
EVT-05
B
readPoint and bizLocation are the SGLNs listed for the site in Appendix D.
EVT-06
B
The application raises no more than one event of each type for a cart pass. The repeat-read 
window for carts is 300 to 900 seconds. Resends of the same event are covered by EVT-04.
9  Messaging
No.
Class
Requirement
MSG-01
B
Topics follow alu/<site>/<area>/<application>/<event>/v<n>, all lower case.
MSG-02
A
Messages go out at QoS 1 on a persistent session, with a client ID used by no other application 
or site.
MSG-03
A
Unsent events are held on local disk, survive a restart, and can cover 72 hours at the site's peak 
event rate.
MSG-04
B
After a failed send the first retry is in 1 to 5 seconds. The wait doubles to a maximum of 300 
seconds. Events go out oldest first.
MSG-05
B
An event that fails the schema check goes to the application's dead-letter topic (event name 
dead-letter) with the reason. It is not discarded.
AID-STD-010 Rev 5  |  Effective February 2, 2026    Page 3

--- page 4 of 6 ---
Alapaha Linen Service  |  Auto-ID Systems
10  Security and privacy
No.
Class
Requirement
SEC-01
A
Passwords, keys and tokens are read from the vault at run time. None is in code, configuration 
files or release notes.
SEC-02
A
Connections use TLS 1.2 or later and check the server certificate.
SEC-03
B
The application signs in to the broker and to other systems with its own service accounts. 
Personal and shared administrator accounts are not used.
SEC-04
A
Events and logs carry no patient, employee or customer contact names. Customer account 
numbers are allowed.
11  Logging and monitoring
No.
Class
Requirement
LOG-01
B
Logs are JSON through alu_common, go to the central collector, and carry application, version 
and site.
LOG-02
C
Production log level is INFO. Individual tag reads are not logged in production.
LOG-03
B
The application reports reads per antenna, reader link state and queue depth every 60 seconds 
or less.
12  Release practice
No.
Class
Requirement
REL-01
B
Versions follow semantic versioning. Code, configuration and release notes show the same 
version.
REL-02
B
Unit tests cover at least 80% of lines in each module. Someone other than the author has 
reviewed the code and is named in the release notes.
REL-03
A
Site acceptance covers at least 30 carts. Portals read 100% of cart tags. Tunnels read at least 
99.5% of encoded items against a hand count, over all sessions together.
REL-04
B
The release notes give the rollback steps and the version to go back to, and that version is kept 
on the edge host.
REL-05
B
Site acceptance includes a broker outage of at least 30 minutes and a reader link loss. Every 
event raised during the outage arrives afterwards.
Appendix A  Reader settings profiles
Use
Session
Search mode
RF mode
Population estimate
Portal (PTL)
S1
Dual target
Dense reader M4
128 or more
Tunnel (TUN)
S2
Single target
Dense reader M4
400 or more
Sort table (TBL)
S1
Single target
Hybrid M2
32 or more
Handheld (HHD)
S1
Dual target
Device default
Device default
Appendix B  Shared libraries and firmware
Library
What it does
Minimum version
alu_device
Reader connection, inventory, reads, general-purpose inputs and outputs 
(on_gpi, set_gpo), keepalive
3.2.0
AID-STD-010 Rev 5  |  Effective February 2, 2026    Page 4

--- page 5 of 6 ---
Alapaha Linen Service  |  Auto-ID Systems
Library
What it does
Minimum version
alu_broker
Broker connection, publish and subscribe
2.0.3
alu_common
Configuration, vault, JSON logging, metrics, health check, EPCIS schema 
check
1.9.0
Reader
Approved firmware
Impinj R700
8.2.1, 8.3.0
Zebra FX9600
3.21.23, 3.24.18
Appendix C  Events
Event
Type
Action
bizStep
disposition
Contents
cart-arrival
ObjectEvent
OBSERVE
arriving
in_progress
epcList: the cart. 
alu:customerNo if known.
cart-count
AggregationEvent
OBSERVE
receiving
in_progress
parentID: the cart. childEPCs: 
the items. alu:itemCount, 
alu:foreignCount.
legacy-tag
ObjectEvent
OBSERVE
inspecting
needs_replacement
epcList: raw EPCs.
clean-load
AggregationEvent
ADD
loading
in_progress
parentID: the cart. childEPCs: 
the items.
cart-departure
ObjectEvent
OBSERVE
departing
in_transit
epcList: the cart.
Appendix D  Location register
All begin urn:epc:id:sgln:0899471. The site area is the bizLocation; the rest are read points.
Plant
Code
Time zone
Location
SGLN ending
Valdosta
VLD
America/New_York
Soil dock (area)
00021.100
Valdosta
VLD
America/New_York
Soil dock door 1
00021.101
Valdosta
VLD
America/New_York
Soil dock door 2
00021.102
Valdosta
VLD
America/New_York
Soil dock door 5
00021.105
Valdosta
VLD
America/New_York
Soil dock door 6
00021.106
Valdosta
VLD
America/New_York
Soil tunnel
00021.120
Valdosta
VLD
America/New_York
Clean dock (area)
00021.200
Valdosta
VLD
America/New_York
Clean dock door 7
00021.207
Tifton
TIF
America/New_York
Soil dock (area)
00031.100
Tifton
TIF
America/New_York
Soil dock door 3
00031.103
Tifton
TIF
America/New_York
Soil dock door 4
00031.104
Tifton
TIF
America/New_York
Soil tunnel
00031.120
Tifton
TIF
America/New_York
Clean dock (area)
00031.200
Tifton
TIF
America/New_York
Clean dock door 7
00031.207
Dothan
DHN
America/Chicago
Soil dock (area)
00041.100
Dothan
DHN
America/Chicago
Soil dock door 1
00041.101
Dothan
DHN
America/Chicago
Soil dock door 2
00041.102
Dothan
DHN
America/Chicago
Soil tunnel
00041.120
Dothan
DHN
America/Chicago
Clean dock (area)
00041.200
Dothan
DHN
America/Chicago
Clean dock door 7
00041.207
Lake City
LKC
America/New_York
Soil dock (area)
00051.100
Lake City
LKC
America/New_York
Soil dock door 1
00051.101
Lake City
LKC
America/New_York
Soil tunnel
00051.120
AID-STD-010 Rev 5  |  Effective February 2, 2026    Page 5

--- page 6 of 6 ---
Alapaha Linen Service  |  Auto-ID Systems
Plant
Code
Time zone
Location
SGLN ending
Lake City
LKC
America/New_York
Clean dock (area)
00051.200
Lake City
LKC
America/New_York
Clean dock door 2
00051.202
Revision history
Rev
Date
Change
3
June 10, 2024
Vault required for secrets. Location register added.
4
March 17, 2025
EPCIS 2.0 JSON replaces the old XML message.
5
February 2, 2026
Firmware list and library versions updated. Dead-letter topic (MSG-05) added. 
Class C reduced to two items.
AID-STD-010 Rev 5  |  Effective February 2, 2026    Page 6
```

## SoilDock\_2.4.0-rc2\_Release\_Notes.docx

[Open the file](inputs/SoilDock_2.4.0-rc2_Release_Notes.docx) · Word document, 39 KB

**SoilDock 2.4.0-rc2**

Release notes and acceptance record for the Tifton plant

| **Item**          | **Detail**                                          |
|-------------------|-----------------------------------------------------|
| Author            | Austin Wheeler                                      |
| Submitted         | March 13, 2026                                      |
| Code review       | Malia Reynolds, March 12, 2026 (merge request 218)  |
| Site              | Tifton, soil dock doors 3 and 4 and the soil tunnel |
| Edge host         | tif-edge-02                                         |
| Planned go-live   | Monday, March 30, 2026                              |
| In production now | 2.3.1 at Valdosta since November 2025               |

#### 1 What it does

A portal reader at each soil dock door reads the cart tag as the driver rolls the cart off the truck. SoilDock raises a cart arrival event and turns on the green light at the door. The cart then goes through the tunnel. The photo-eye starts and ends the count, and SoilDock raises a cart count event with every item it saw. Items still on the chip maker's default EPC go in a separate legacy tag event so the sewing room can pull and re-tag them.

Events go to the plant broker and LinenTrak picks them up from there. SoilDock does not encode tags and has no handheld screens.

#### 2 What changed since 2.3.1

- Tifton added: doors 3 and 4 and the tunnel. Reader names, hosts and read points come from the yaml.

- Green light at the dock doors (new for Tifton, driver request).

- Cart count now sends EPCIS 2.0 AggregationEvent. 2.3.1 sent a flat list.

- Legacy tag event added.

- Outbox limit raised from 5,000 to 10,000 events.

- RSSI floor changed from -67 to -62 dBm after the Tifton walk test on March 5. Door 4 was picking up carts from the sort deck.

#### 3 Build

| **Module**          | **Lines covered by unit tests** |
|---------------------|---------------------------------|
| soildock_edge.py    | 83%                             |
| soildock_publish.py | 91%                             |

| **Component** | **Version** |
|---------------|-------------|
| Python        | 3.12.9      |
| alu_device    | 3.2.1       |
| alu_broker    | 2.1.0       |
| alu_common    | 1.9.2       |
| pyodbc        | 5.2.0       |
| requests      | 2.32.3      |

Runs under systemd as soildock.service with Restart=always.

#### 4 Load

Tifton peaks at 48 soil carts an hour on Monday mornings. With arrival, count and legacy tag events that is about 110 events an hour.

#### 5 Site acceptance

Run with Luz Kelley's soil crew. Items were hand counted on the sort deck after the tunnel. Legacy tags were set aside and are not in these counts.

| **Session**                 | **Carts** | **Carts read at door** | **Encoded items, hand count** | **Encoded items, tunnel** |
|-----------------------------|-----------|------------------------|-------------------------------|---------------------------|
| Tue March 10, 8:15-11:30 AM | 12        | 12                     | 3,688                         | 3,673                     |
| Tue March 10, 1:10-3:20 PM  | 10        | 10                     | 3,116                         | 3,103                     |
| Wed March 11, 8:00-11:45 AM | 14        | 14                     | 4,310                         | 4,292                     |

##### Outage tests

Broker: stopped during the March 10 afternoon session at 2:04:50 PM and started again at 2:41:12 PM. Carts kept moving. Everything held in the outbox went out once the broker was back. The broker capture for that session is in the package.

Reader: network cable pulled on door 3 on March 11 at 9:20 AM for 4 minutes. The "reader down" alarm came up after 60 seconds and the link came back on its own.

#### 6 Known issues

- The arrival for cart 31140 showed up three times in test LinenTrak after the broker outage. I deleted the extras by hand. Plan to look at it in 2.4.1.

- The broker password is still in the yaml. Tifton was not on the vault when we started. EX-2025-014 covers it.

- Cart lookup still goes straight to LinenTrak (EX-2025-019) until the cart topic is ready.

#### 7 Rollback

Tifton has no earlier SoilDock in production, so rolling back means 2.3.1 with the Tifton reader list and the paper soil count sheets for legacy tags.

1.  Stop the service: systemctl stop soildock

2.  Point /opt/soildock/current at /opt/soildock/2.3.1 (kept on tif-edge-02)

3.  Copy /etc/soildock/soildock.231.yaml over soildock.prod.yaml

4.  Start the service and check /health

5.  Tell the soil dock lead and the LinenTrak desk

## TIF\_reader\_settings\_2026-03-12.json

[Open the file](inputs/TIF_reader_settings_2026-03-12.json) · JSON data, 6 KB

```
{
  "export": "Reader settings",
  "site": "TIF",
  "takenAt": "2026-03-12T10:42:00-04:00",
  "takenBy": "Joshua Lindqvist",
  "notes": "gainDbi is max linear gain from the antenna data sheet. cableLossDb was measured at 915 MHz, connectors included.",
  "readers": [
    {
      "name": "TIF-SOIL-PTL-03",
      "host": "tif-rdr-ptl03.plant.alapahalinen.com",
      "ip": "10.31.8.23",
      "model": "Impinj R700",
      "serial": "370-24-18-0412",
      "firmware": "8.3.0",
      "use": "portal",
      "region": "FCC 902-928 MHz",
      "inventory": {
        "session": "S1",
        "searchMode": "Dual target",
        "rfMode": "Dense reader M4",
        "populationEstimate": 128
      },
      "antennas": [
        {
          "port": 1,
          "enabled": true,
          "position": "left low",
          "model": "AP-906L",
          "txPowerDbm": 30.0,
          "cableType": "LMR-400",
          "cableFt": 25,
          "cableLossDb": 1.2,
          "gainDbi": 6.0
        },
        {
          "port": 2,
          "enabled": true,
          "position": "left high",
          "model": "AP-906L",
          "txPowerDbm": 30.0,
          "cableType": "LMR-400",
          "cableFt": 25,
          "cableLossDb": 1.2,
          "gainDbi": 6.0
        },
        {
          "port": 3,
          "enabled": true,
          "position": "right low",
          "model": "AP-906L",
          "txPowerDbm": 30.0,
          "cableType": "LMR-400",
          "cableFt": 40,
          "cableLossDb": 1.8,
          "gainDbi": 6.0
        },
        {
          "port": 4,
          "enabled": true,
          "position": "right high",
          "model": "AP-906L",
          "txPowerDbm": 30.0,
          "cableType": "LMR-400",
          "cableFt": 40,
          "cableLossDb": 1.8,
          "gainDbi": 6.0
        }
      ],
      "ntp": [
        "ntp1.alapahalinen.com",
        "ntp2.alapahalinen.com"
      ],
      "services": {
        "https": true,
        "http": false,
        "ssh": true,
        "telnet": false,
        "ftp": false
      },
      "llrp": {
        "tlsEnabled": true,
        "tlsPort": 5085,
        "plainEnabled": false
      },
      "defaultPasswordChanged": true
    },
    {
      "name": "TIF-SOIL-PTL-04",
      "host": "tif-rdr-ptl04.plant.alapahalinen.com",
      "ip": "10.31.8.24",
      "model": "Impinj R700",
      "serial": "370-24-18-0419",
      "firmware": "8.3.0",
      "use": "portal",
      "region": "FCC 902-928 MHz",
      "inventory": {
        "session": "S1",
        "searchMode": "Dual target",
        "rfMode": "Dense reader M4",
        "populationEstimate": 128
      },
      "antennas": [
        {
          "port": 1,
          "enabled": true,
          "position": "left low",
          "model": "AP-909L",
          "txPowerDbm": 30.0,
          "cableType": "LMR-400",
          "cableFt": 20,
          "cableLossDb": 1.0,
          "gainDbi": 8.5
        },
        {
          "port": 2,
          "enabled": true,
          "position": "left high",
          "model": "AP-909L",
          "txPowerDbm": 30.0,
          "cableType": "LMR-400",
          "cableFt": 20,
          "cableLossDb": 1.0,
          "gainDbi": 8.5
        },
        {
          "port": 3,
          "enabled": true,
          "position": "right low",
          "model": "AP-909L",
          "txPowerDbm": 29.0,
          "cableType": "LMR-400",
          "cableFt": 45,
          "cableLossDb": 2.0,
          "gainDbi": 8.5
        },
        {
          "port": 4,
          "enabled": true,
          "position": "right high",
          "model": "AP-909L",
          "txPowerDbm": 29.0,
          "cableType": "LMR-400",
          "cableFt": 45,
          "cableLossDb": 2.0,
          "gainDbi": 8.5
        }
      ],
      "ntp": [
        "ntp1.alapahalinen.com",
        "ntp2.alapahalinen.com"
      ],
      "services": {
        "https": true,
        "http": false,
        "ssh": true,
        "telnet": false,
        "ftp": false
      },
      "llrp": {
        "tlsEnabled": true,
        "tlsPort": 5085,
        "plainEnabled": false
      },
      "defaultPasswordChanged": true
    },
    {
      "name": "TIF-SOIL-TUN-1",
      "host": "tif-rdr-tun1.plant.alapahalinen.com",
      "ip": "10.31.8.31",
      "model": "Impinj R700",
      "serial": "370-25-07-0088",
      "firmware": "8.3.0",
      "use": "tunnel",
      "region": "FCC 902-928 MHz",
      "inventory": {
        "session": "S2",
        "searchMode": "Single target",
        "rfMode": "Dense reader M4",
        "populationEstimate": 512
      },
      "antennas": [
        {
          "port": 1,
          "enabled": true,
          "position": "top",
          "model": "AP-905T",
          "txPowerDbm": 27.0,
          "cableType": "LMR-400",
          "cableFt": 15,
          "cableLossDb": 0.8,
          "gainDbi": 5.5
        },
        {
          "port": 2,
          "enabled": true,
          "position": "left",
          "model": "AP-905T",
          "txPowerDbm": 27.0,
          "cableType": "LMR-400",
          "cableFt": 15,
          "cableLossDb": 0.8,
          "gainDbi": 5.5
        },
        {
          "port": 3,
          "enabled": true,
          "position": "right",
          "model": "AP-905T",
          "txPowerDbm": 27.0,
          "cableType": "LMR-400",
          "cableFt": 15,
          "cableLossDb": 0.8,
          "gainDbi": 5.5
        },
        {
          "port": 4,
          "enabled": true,
          "position": "bottom",
          "model": "AP-905T",
          "txPowerDbm": 28.5,
          "cableType": "LMR-400",
          "cableFt": 15,
          "cableLossDb": 0.8,
          "gainDbi": 5.5
        }
      ],
      "ntp": [
        "ntp1.alapahalinen.com",
        "ntp2.alapahalinen.com"
      ],
      "services": {
        "https": true,
        "http": false,
        "ssh": true,
        "telnet": false,
        "ftp": false
      },
      "llrp": {
        "tlsEnabled": true,
        "tlsPort": 5085,
        "plainEnabled": false
      },
      "defaultPasswordChanged": true
    }
  ]
}
```

## soildock.prod.yaml

[Open the file](inputs/soildock.prod.yaml) · YAML, 2 KB

```
# SoilDock production configuration - Tifton
# Goes to /etc/soildock/soildock.prod.yaml on tif-edge-02
# 2026-03-13  A. Wheeler

version: 2.4.0-rc2

site:
  code: TIF
  name: Tifton Plant
  biz_location: urn:epc:id:sgln:0899471.00031.100

tags:
  company_prefix: "0899471"

readers:
  - name: TIF-SOIL-PTL-03
    role: portal
    host: tif-rdr-ptl03.plant.alapahalinen.com
    port: 5085
    tls: true
    read_point: urn:epc:id:sgln:0899471.00031.103
    stack_light_gpo: 1
    stack_light_s: 3
    api_secret: soildock/tif/reader-api

  - name: TIF-SOIL-PTL-04
    role: portal
    host: tif-rdr-ptl04.plant.alapahalinen.com
    port: 5085
    tls: true
    read_point: urn:epc:id:sgln:0899471.00031.104
    stack_light_gpo: 1
    stack_light_s: 3
    api_secret: soildock/tif/reader-api

  - name: TIF-SOIL-TUN-1
    role: tunnel
    host: tif-rdr-tun1.plant.alapahalinen.com
    port: 5085
    tls: true
    read_point: urn:epc:id:sgln:0899471.00031.120
    photo_eye_gpi: 1
    photo_eye_debounce_ms: 750

filter:
  cart_repeat_s: 600        # same cart at the doors inside 10 min = same pass

link:
  keepalive_s: 10
  alarm_s: 60

tls:
  min_version: "1.2"
  ca_file: /etc/pki/alu/alu-root-ca.pem

broker:
  host: mq-tif.alapahalinen.com
  port: 8883
  client_id: soildock-tif
  username: svc_soildock_tif
  password: "gnat-Line!4471"  # EX-2025-014
  ack_timeout_s: 5
  retry_start_s: 2
  retry_max_s: 300
  topics:
    cart_arrival: alu/tif/soil/soildock/cart-arrival/v1
    cart_count: alu/tif/soil/soildock/cart-count/v1
    legacy_tag: alu/tif/soil/soildock/legacy-tag/v1

outbox:
  path: /var/lib/soildock/outbox.db
  hold_hours: 72
  max_events: 10000

linentrak:                  # EX-2025-019
  server: ltsql01.alapahalinen.com
  database: LinenTrak
  user: svc_soildock_ro
  secret: soildock/linentrak-ro
  timeout_s: 2

health:
  port: 8090

metrics:
  interval_s: 60

logging:
  level: DEBUG
  collector: logs.alapahalinen.com:6514
```

## soildock\_edge.py

[Open the file](inputs/soildock_edge.py) · Python code, 11 KB

```
"""SoilDock edge service - soil-side cart receiving.

Portal readers at the dock doors pick up the cart tag as it comes off the
truck. The tunnel reader then counts what is in the cart. Both raise events,
which soildock_publish puts on the broker for LinenTrak.

Run:  python soildock_edge.py /etc/soildock/soildock.prod.yaml

Alapaha Linen Service - Auto-ID Applications        A. Wheeler
"""
from __future__ import annotations

import signal
import sys
import threading
from collections import Counter

import pyodbc
import requests

from alu_common import config, health, jsonlog, metrics, vault
from alu_device import ReaderAdapter

from soildock_publish import Publisher, cart_arrival, cart_count, legacy_tags

__version__ = "2.4.0-rc2"

GRAI_96 = 0x33
GIAI_96 = 0x34

ITEM, CART, LEGACY, FOREIGN = "item", "cart", "legacy", "foreign"

# Reads weaker than this are stray tags from the next door or the sort deck.
# Set during the Tifton walk test 3/5 (Valdosta was -67).
RSSI_FLOOR_DBM = -62

log = jsonlog.get("soildock.edge")


def decode_epc(epc_hex: str, company_prefix: str) -> tuple[str, str]:
    """EPC memory contents to (kind, URI).

    96 bits: header 8 | filter 3 | partition 3 | company prefix 24 | rest 58
    Partition 5 = 7-digit prefix. GRAI rest = asset type 20 + serial 38.
    GIAI rest = individual asset reference 58.
    """
    epc_hex = epc_hex.upper()
    if len(epc_hex) == 24:
        bits = int(epc_hex, 16)
        header = bits >> 88
        partition = (bits >> 82) & 0x7
        prefix = f"{(bits >> 58) & 0xFFFFFF:07d}"
        if partition == 5 and prefix == company_prefix:
            if header == GRAI_96:
                asset_type = (bits >> 38) & 0xFFFFF
                serial = bits & ((1 << 38) - 1)
                return ITEM, f"urn:epc:id:grai:{prefix}.{asset_type:05d}.{serial}"
            if header == GIAI_96:
                return CART, f"urn:epc:id:giai:{prefix}.{bits & ((1 << 58) - 1)}"
        if epc_hex.startswith("E280"):
            return LEGACY, f"urn:epc:raw:96.x{epc_hex}"
    return FOREIGN, ""


class CartLookup:
    """Customer number for a cart, from LinenTrak (EX-2025-019)."""

    def __init__(self, cfg: dict):
        self._conn_str = (
            f"DRIVER={{ODBC Driver 18 for SQL Server}};SERVER={cfg['server']};"
            f"DATABASE={cfg['database']};UID={cfg['user']};"
            f"PWD={vault.get_secret(cfg['secret'])};"
            "Encrypt=yes;TrustServerCertificate=no"
        )
        self._timeout = cfg["timeout_s"]

    def customer_no(self, cart_uri: str) -> str | None:
        try:
            with pyodbc.connect(self._conn_str, timeout=self._timeout, readonly=True) as conn:
                row = conn.execute(
                    "SELECT customer_no FROM dbo.v_cart_customer WHERE cart_epc = ?",
                    cart_uri,
                ).fetchone()
            return row[0] if row else None
        except pyodbc.Error as exc:
            # Dock keeps moving without it. LinenTrak fills the gap on its side.
            log.warning("cart lookup failed", extra={"cart": cart_uri, "error": str(exc)})
            return None


class TunnelPass:
    """What was seen between photo-eye blocked and photo-eye clear."""

    def __init__(self):
        self.carts: Counter[str] = Counter()
        self.items: set[str] = set()
        self.legacy: set[str] = set()
        self.foreign: set[str] = set()
        self.last_read = None


class SoilDock:
    def __init__(self, cfg: dict):
        self.cfg = cfg
        self.prefix = cfg["tags"]["company_prefix"]
        self.cart_repeat_s = cfg["filter"]["cart_repeat_s"]
        self.publisher = Publisher(cfg, __version__)
        self.lookup = CartLookup(cfg["linentrak"])
        self.readers: dict[str, ReaderAdapter] = {}
        self._link_up: dict[str, bool] = {}
        self._link_timers: dict[str, threading.Timer] = {}
        self._seen: dict[str, object] = {}
        self._seen_lock = threading.Lock()
        self._pass: TunnelPass | None = None

    # ---- start / stop ------------------------------------------------------

    def start(self) -> None:
        self.publisher.start()
        for rc in self.cfg["readers"]:
            # Inventory settings live on the reader; we only start and stop it.
            reader = ReaderAdapter(
                rc["host"],
                port=rc["port"],
                tls=rc["tls"],
                ca_file=self.cfg["tls"]["ca_file"],
                keepalive_s=self.cfg["link"]["keepalive_s"],
            )
            name = rc["name"]
            reader.on_link(lambda up, n=name: self.on_link(n, up))
            if rc["role"] == "portal":
                reader.on_read(lambda read, r=rc: self.on_portal_read(r, read))
            else:
                reader.on_read(lambda read, r=rc: self.on_tunnel_read(r, read))
                reader.on_gpi(
                    rc["photo_eye_gpi"],
                    lambda blocked, r=rc: self.on_photo_eye(r, blocked),
                    debounce_ms=rc["photo_eye_debounce_ms"],
                )
            reader.connect()
            reader.start_inventory()
            self.readers[name] = reader
        health.serve(self.cfg["health"]["port"], self.health)
        metrics.start(interval_s=self.cfg["metrics"]["interval_s"])
        log.info("started", extra={"readers": list(self.readers)})

    def stop(self) -> None:
        for reader in self.readers.values():
            reader.stop_inventory()
            reader.close()
        self.publisher.stop()
        log.info("stopped")

    def health(self) -> dict:
        """GET /health"""
        depth = self.publisher.queue_depth()
        return {
            "version": __version__,
            "readers": dict(self._link_up),
            "broker": self.publisher.connected,
            "queue_depth": depth,
            "ok": all(self._link_up.values()) and self.publisher.connected,
        }

    # ---- reader link -------------------------------------------------------

    def on_link(self, name: str, up: bool) -> None:
        self._link_up[name] = up
        metrics.gauge("reader_link", int(up), reader=name)
        timer = self._link_timers.pop(name, None)
        if timer:
            timer.cancel()
        if up:
            log.info("reader link up", extra={"reader": name})
            return
        log.warning("reader link lost", extra={"reader": name})
        timer = threading.Timer(self.cfg["link"]["alarm_s"], self._link_alarm, [name])
        timer.daemon = True
        self._link_timers[name] = timer
        timer.start()

    def _link_alarm(self, name: str) -> None:
        log.error("reader down", extra={"reader": name})
        metrics.alarm("reader_down", reader=name)

    # ---- dock doors --------------------------------------------------------

    def on_portal_read(self, rc: dict, read) -> None:
        self._count_read(rc, read)
        if read.rssi < RSSI_FLOOR_DBM:
            return
        kind, uri = decode_epc(read.epc, self.prefix)
        if kind != CART:
            return
        with self._seen_lock:
            last = self._seen.get(uri)
            self._seen[uri] = read.time
            if last and (read.time - last).total_seconds() < self.cart_repeat_s:
                return
        self.publisher.submit(
            "cart_arrival",
            cart_arrival(uri, read.time, rc["read_point"], self.cfg["site"]["biz_location"],
                         self.lookup.customer_no(uri), __version__),
        )
        log.info("cart arrived", extra={"reader": rc["name"], "cart": uri})
        self.stack_light(rc, on=True)
        off = threading.Timer(rc["stack_light_s"], self.stack_light, [rc, False])
        off.daemon = True
        off.start()

    def stack_light(self, rc: dict, on: bool) -> None:
        """Green light at the door so the driver knows the cart was seen."""
        try:
            requests.put(
                f"https://{rc['host']}/api/v1/device/gpos",
                json={"gpoConfigurations": [
                    {"gpo": rc["stack_light_gpo"], "state": "high" if on else "low"}]},
                auth=("svc_soildock", vault.get_secret(rc["api_secret"])),
                verify=self.cfg["tls"]["ca_file"],
                timeout=2,
            ).raise_for_status()
        except requests.RequestException as exc:
            log.warning("stack light failed", extra={"reader": rc["name"], "error": str(exc)})

    # ---- tunnel ------------------------------------------------------------

    def on_photo_eye(self, rc: dict, blocked: bool) -> None:
        if blocked:
            self._pass = TunnelPass()
            return
        done, self._pass = self._pass, None
        if done is None or done.last_read is None:
            return
        cart = done.carts.most_common(1)[0][0] if done.carts else None
        place = (rc["read_point"], self.cfg["site"]["biz_location"])
        self.publisher.submit(
            "cart_count",
            cart_count(cart, sorted(done.items), done.last_read, *place,
                       len(done.foreign), __version__),
        )
        if done.legacy:
            self.publisher.submit(
                "legacy_tag",
                legacy_tags(sorted(done.legacy), done.last_read, *place, __version__),
            )
        log.info("cart counted", extra={
            "reader": rc["name"], "cart": cart, "items": len(done.items),
            "legacy": len(done.legacy), "foreign": len(done.foreign)})

    def on_tunnel_read(self, rc: dict, read) -> None:
        self._count_read(rc, read)
        current = self._pass
        if current is None or read.rssi < RSSI_FLOOR_DBM:
            return
        kind, uri = decode_epc(read.epc, self.prefix)
        if kind == ITEM:
            current.items.add(uri)
        elif kind == CART:
            current.carts[uri] += 1
        elif kind == LEGACY:
            current.legacy.add(uri)
        else:
            current.foreign.add(read.epc)
        current.last_read = read.time

    # ---- shared ------------------------------------------------------------

    def _count_read(self, rc: dict, read) -> None:
        metrics.count("reads", reader=rc["name"], antenna=read.antenna)
        log.debug("read", extra={
            "reader": rc["name"], "antenna": read.antenna,
            "epc": read.epc, "rssi": read.rssi})


def main() -> None:
    cfg = config.load(sys.argv[1])
    jsonlog.setup(app="soildock", version=__version__, site=cfg["site"]["code"],
                  level=cfg["logging"]["level"], collector=cfg["logging"]["collector"])
    app = SoilDock(cfg)
    done = threading.Event()
    signal.signal(signal.SIGTERM, lambda *_: done.set())
    signal.signal(signal.SIGINT, lambda *_: done.set())
    app.start()
    done.wait()
    app.stop()


if __name__ == "__main__":
    main()
```

## soildock\_publish.py

[Open the file](inputs/soildock_publish.py) · Python code, 7 KB

```
"""SoilDock events and publishing.

Builds the EPCIS 2.0 events, keeps them in a local SQLite outbox and sends
them to the broker oldest first.

Alapaha Linen Service - Auto-ID Applications        A. Wheeler
"""
from __future__ import annotations

import json
import sqlite3
import threading
import time
import uuid
from datetime import datetime, timezone

from alu_broker import BrokerClient, BrokerError
from alu_common import epcis_schema, jsonlog, metrics

CONTEXT = [
    "https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld",
    {"alu": "https://ns.alapahalinen.com/epcis/"},
]

# Eastern time
UTC_OFFSET = "-05:00"

log = jsonlog.get("soildock.publish")


# ---- events ----------------------------------------------------------------

def _event(event_type: str, when: datetime, biz_step: str, disposition: str,
           read_point: str, biz_location: str, version: str) -> dict:
    utc = when.astimezone(timezone.utc)
    return {
        "@context": CONTEXT,
        "type": event_type,
        "eventTime": utc.isoformat(timespec="milliseconds").replace("+00:00", "Z"),
        "eventTimeZoneOffset": UTC_OFFSET,
        "action": "OBSERVE",
        "bizStep": biz_step,
        "disposition": disposition,
        "readPoint": {"id": read_point},
        "bizLocation": {"id": biz_location},
        "alu:appVersion": version,
    }


def cart_arrival(cart: str, when: datetime, read_point: str, biz_location: str,
                 customer_no: str | None, version: str) -> dict:
    event = _event("ObjectEvent", when, "arriving", "in_progress",
                   read_point, biz_location, version)
    event["epcList"] = [cart]
    if customer_no:
        event["alu:customerNo"] = customer_no
    return event


def cart_count(cart: str | None, items: list[str], when: datetime, read_point: str,
               biz_location: str, foreign: int, version: str) -> dict:
    event = _event("AggregationEvent", when, "receiving", "in_progress",
                   read_point, biz_location, version)
    if cart:
        event["parentID"] = cart
    event["childEPCs"] = items
    event["alu:itemCount"] = len(items)
    event["alu:foreignCount"] = foreign
    return event


def legacy_tags(tags: list[str], when: datetime, read_point: str, biz_location: str,
                version: str) -> dict:
    event = _event("ObjectEvent", when, "inspecting", "needs_replacement",
                   read_point, biz_location, version)
    event["epcList"] = tags
    return event


# ---- outbox and sending ----------------------------------------------------

class Publisher:
    def __init__(self, cfg: dict, version: str):
        b = cfg["broker"]
        self.topics = b["topics"]
        self.ack_timeout_s = b["ack_timeout_s"]
        self.retry_start_s = b["retry_start_s"]
        self.retry_max_s = b["retry_max_s"]
        self.hold_s = cfg["outbox"]["hold_hours"] * 3600
        self.max_events = cfg["outbox"]["max_events"]
        self.client = BrokerClient(
            b["host"], b["port"],
            client_id=b["client_id"],
            username=b["username"],
            password=b["password"],
            tls_min=cfg["tls"]["min_version"],
            ca_file=cfg["tls"]["ca_file"],
            verify=True,
            clean_session=False,
        )
        self._db = sqlite3.connect(cfg["outbox"]["path"], check_same_thread=False)
        self._db.execute("PRAGMA synchronous=FULL")
        self._db.execute(
            "CREATE TABLE IF NOT EXISTS outbox ("
            " seq INTEGER PRIMARY KEY AUTOINCREMENT,"
            " queued REAL NOT NULL, kind TEXT NOT NULL, body TEXT NOT NULL)")
        self._db.commit()
        self._lock = threading.Lock()
        self._wake = threading.Event()
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._run, name="publisher", daemon=True)

    @property
    def connected(self) -> bool:
        return self.client.connected

    def start(self) -> None:
        self.client.connect()
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        self._wake.set()
        self._thread.join(timeout=self.ack_timeout_s + 1)
        self.client.close()

    def queue_depth(self) -> int:
        with self._lock:
            return self._db.execute("SELECT COUNT(*) FROM outbox").fetchone()[0]

    def submit(self, kind: str, event: dict) -> bool:
        """Check an event and queue it. Survives a restart once this returns."""
        problems = epcis_schema.check(event)
        if problems:
            log.error("event failed schema check, skipped",
                      extra={"kind": kind, "problems": problems})
            return False
        with self._lock:
            self._db.execute("INSERT INTO outbox (queued, kind, body) VALUES (?, ?, ?)",
                             (time.time(), kind, json.dumps(event)))
            self._trim()
            self._db.commit()
        self._wake.set()
        return True

    def _trim(self) -> None:
        """Drop what is past the hold time or over the row limit."""
        self._db.execute("DELETE FROM outbox WHERE queued < ?", (time.time() - self.hold_s,))
        self._db.execute(
            "DELETE FROM outbox WHERE seq <= "
            "(SELECT COALESCE(MAX(seq), 0) FROM outbox) - ?", (self.max_events,))

    def _run(self) -> None:
        delay = self.retry_start_s
        while not self._stop.is_set():
            self._wake.clear()
            if self._drain():
                delay = self.retry_start_s
                self._wake.wait()
            else:
                self._stop.wait(delay)
                delay = min(delay * 2, self.retry_max_s)

    def _drain(self) -> bool:
        """Send queued events in order. False if the broker did not take one."""
        while not self._stop.is_set():
            with self._lock:
                row = self._db.execute(
                    "SELECT seq, kind, body FROM outbox ORDER BY seq LIMIT 1").fetchone()
            metrics.gauge("queue_depth", self.queue_depth())
            if row is None:
                return True
            seq, kind, body = row
            if not self._send(kind, json.loads(body)):
                return False
            with self._lock:
                self._db.execute("DELETE FROM outbox WHERE seq = ?", (seq,))
                self._db.commit()
        return True

    def _send(self, kind: str, event: dict) -> bool:
        event["eventID"] = f"urn:uuid:{uuid.uuid4()}"
        try:
            self.client.publish(self.topics[kind], json.dumps(event), qos=1,
                                ack_timeout_s=self.ack_timeout_s)
            return True
        except BrokerError as exc:
            log.warning("publish failed, will retry",
                        extra={"kind": kind, "error": str(exc)})
            return False
```

## uat\_broker\_capture\_2026-03-10pm.jsonl

[Open the file](inputs/uat_broker_capture_2026-03-10pm.jsonl) · JSON data, 142 KB

```
{"received": "2026-03-10T17:12:42.020Z", "topic": "alu/tif/soil/soildock/cart-arrival/v1", "qos": 1, "payload": {"@context": ["https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld", {"alu": "https://ns.alapahalinen.com/epcis/"}], "type": "ObjectEvent", "eventTime": "2026-03-10T17:12:41.938Z", "eventTimeZoneOffset": "-05:00", "action": "OBSERVE", "bizStep": "arriving", "disposition": "in_progress", "readPoint": {"id": "urn:epc:id:sgln:0899471.00031.103"}, "bizLocation": {"id": "urn:epc:id:sgln:0899471.00031.100"}, "alu:appVersion": "2.4.0-rc2", "epcList": ["urn:epc:id:giai:0899471.30412"], "alu:customerNo": "110274", "eventID": "urn:uuid:9974d75b-3338-44fe-a179-0134676b1b69"}}
{"received": "2026-03-10T17:14:05.727Z", "topic": "alu/tif/soil/soildock/cart-arrival/v1", "qos": 1, "payload": {"@context": ["https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld", {"alu": "https://ns.alapahalinen.com/epcis/"}], "type": "ObjectEvent", "eventTime": "2026-03-10T17:14:05.668Z", "eventTimeZoneOffset": "-05:00", "action": "OBSERVE", "bizStep": "arriving", "disposition": "in_progress", "readPoint": {"id": "urn:epc:id:sgln:0899471.00031.103"}, "bizLocation": {"id": "urn:epc:id:sgln:0899471.00031.100"}, "alu:appVersion": "2.4.0-rc2", "epcList": ["urn:epc:id:giai:0899471.30188"], "alu:customerNo": "110274", "eventID": "urn:uuid:c28753f8-221c-4e00-bf99-31ee3af27f80"}}

… (the rest is in the original file)
```
