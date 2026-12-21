# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HCHE\_connectivity\_guide\_v3.2.pdf

[Open the file](inputs/HCHE_connectivity_guide_v3.2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Hill Country Health Exchange    Connectivity Guide for Laboratories, v3.2
Page 1
Connectivity Guide for Laboratories
Version 3.2, January 2026. With results of the Balcones certification run of 22 April 2026.
1. Connection
Laboratories send results to the exchange gateway by MLLP through an IPsec tunnel. The gateway listens
on one port. Each sender starts with one connection. A sender may ask for more, up to four.
The gateway reads one message at a time from a connection and replies before it reads the next. Each
connection is served independently of the others.
2. Filing and acknowledgment
The gateway translates codes, matches the patient and files the result in the chart of the practice before it
replies. The reply is an HL7 acknowledgment in original mode. Expect several seconds for a reply. The time
is mostly matching and filing and depends little on message size.
The gateway compares the message control ID (MSH-10) with those received from the same sender in the
last 24 hours. A repeat is acknowledged and not filed again.
3. Messages
Item
Accepted
Message type
ORU^R01, HL7 2.3.1 to 2.5.1
Batch envelopes (FHS, BHS)
Not supported
Maximum message size
10 MB
Practice routing
MSH-6 receiving facility, from the exchange directory
Character set
ASCII or UTF-8
4. Changing the number of connections
Send form CR-7 to the exchange service desk. The change is made 15 business days after the form is
received. The day of receipt is not counted. Federal holidays and weekends are not business days. Forms
received after 14:00 Central count as received the next business day. There is no expedited service.
A sender can reduce its connections at any time by opening fewer.
5. Maintenance
The gateway is maintained on the third Sunday of each month between 01:00 and 04:00 Central.
Connections are refused during maintenance. Senders should hold results and reconnect.

--- page 2 of 2 ---
Hill Country Health Exchange    Connectivity Guide for Laboratories, v3.2
Page 2
Annex. Certification run, Balcones Reference Laboratories
22 April 2026, 20:00 to 21:40 Central, production gateway. 240 ORU messages for each run, sizes drawn
from the sender's March traffic. Every message was queued at the sender before the run began, and each
connection sent its next message as soon as the last was acknowledged.
Connections
open
Messages
Elapsed, s
Mean reply, s
95th percentile
reply, s
Longest reply, s
1
240
1,553
6.47
8.4
10.1
2
240
848
7.06
9.3
11.9
3
240
780
9.73
13.8
19.2
4
240
919
15.28
27.6
41.5
All messages were accepted. Sender certified for up to four connections. One connection is active in
production.
Contacts
Exchange service desk: servicedesk@hchexchange.example, Monday to Friday, 07:00 to 18:00 Central.
```

## RE\_morning\_backlog\_workers.eml

[Open the file](inputs/RE_morning_backlog_workers.eml) · email, 1 KB

```
From: George Dixon <george.dixon@balconesreflab.com>
To: Victoria Diaz <victoria.diaz@balconesreflab.com>
Cc: Carl Morrison <carl.morrison@balconesreflab.com>
Date: Tue, 12 May 2026 16:47:09 -0500
Subject: RE: morning backlog - workers

Victoria,

Ran the worker test on T1 on Saturday, file attached (loadtest_2026-05-09.csv).
16 workers does 53.8 messages a second, 32 does 94.4. That is 75% more out of
the same box and CPU is still under 25%. When we went from 8 to 16 in 2024 the
complaints stopped for a year.

So my vote is workers = 32 in the ini, restart Saturday, done. No new code, no
change board drama. If June is busier we go to 48.

For what it's worth the dashboard never looked bad. Send time p95 was 128 s on
the 4th and 131 s on the 11th, and the 11th was the day Onion Creek dropped. I
think part of this is clients refreshing their charts at 7:30 and expecting
everything to be there.

Carl says 32 sessions on RESULTQ is fine from the DB side.

George

-----Original Message-----
From: Victoria Diaz
Sent: Tuesday, May 12, 2026 9:03 AM
To: George Dixon
Subject: morning backlog

Monday was awful. Patricia has had nine calls. What are our options before the
HCHE groups come over on June 1?

V.
```

## RI-114\_outbound\_results\_interface\_rev6.docx

[Open the file](inputs/RI-114_outbound_results_interface_rev6.docx) · Word document, 39 KB

Balcones Reference Laboratories

**RI-114 Outbound Results Interface**

Revision 6, effective 2 March 2026. Owner: Integration Engineering. Quality approval: Ingrid Willis, Quality and Compliance.

#### 1 Scope

This document covers the delivery of verified laboratory results from the laboratory information system (LIS) to client systems. It applies to every endpoint in the endpoint registry. Orders coming in from clients are covered by RI-102. Public health reporting is covered by RI-120.

#### 2 How results leave the laboratory

A result is verified when a technologist or the autoverification rules release it in the LIS. The LIS export job writes it to the outbound queue within a second, with the time of verification. The dispatcher takes it from there and sends it as an HL7 version 2.5.1 ORU^R01 message over MLLP. Analyzers and autoverification release work by the rack, so results arrive in groups.

An accession can produce several messages over the day: one or more preliminary results (P), the final (F), and a correction (C) if the laboratory changes a result after it was final. Each message carries the whole report for the accession as it stood when it was verified.

#### 3 Delivery standards

The clock starts when the result is verified and stops when the client system has accepted it. Standards are measured for each client on each calendar day.

| **Priority** | **Code** | **Standard** | **Share of results** |
|--------------|----------|--------------|----------------------|
| Critical     | C        | 10 minutes   | All                  |
| STAT         | S        | 15 minutes   | 95%                  |
| Routine      | R        | 60 minutes   | 95%                  |

A result that has not been accepted by midnight counts as outside the standard. Critical results are also telephoned under procedure LP-031. The telephone call does not replace interface delivery.

Where a client cannot be served inside the standard, the client service manager must be told before the change that causes it, with the expected delay and its duration.

#### 4 Order and uniqueness

4.1 Messages for one accession must be filed at the client in the order they were verified. Order between different accessions does not matter.

4.2 Each result must be filed once in the client chart.

4.3 No result may be dropped, merged with another or withheld because a later one exists.

#### 5 Error queue

A result the dispatcher cannot deliver is parked in the error queue. The Interface Desk works the error queue from 06:00 to 18:00, Monday to Saturday. The desk can correct and resend a result, or fax it. The desk sees only what is parked.

#### 6 Platform

The dispatcher runs as one process on ATX-INTG-02 (4 cores, 16 GB) under Python 3.11. Only the Python standard library is approved on this host, plus the ODBC driver. There is one production instance; it is restarted by the scheduler if it stops, at any time and without notice to the dispatcher.

New tables or columns may be added to the RESULTQ database by script. Existing columns keep their meaning because the Interface Desk screens and the NOC dashboard read them.

The number of connections to an endpoint is agreed with the client and recorded in the endpoint registry. The dispatcher must not open more than that.

#### 7 Change control

Changes to the dispatcher go to the Change Advisory Board, chaired by Teresa Murray, Vice President, Laboratory Operations. The board meets on Tuesdays. It needs the expected effect on delivery standards, the effect measured before release, the way back if it goes wrong, and the risks to patients.

#### Appendix A Outbound log extract

Extracts hold one row per send attempt, for results verified on one calendar day, written in the order the attempts closed. Times are local to the dispatcher host, hh:mm:ss.mmm.

| **Column**    | **Meaning**                                                                         |
|---------------|-------------------------------------------------------------------------------------|
| msg_id        | Queue row. One per result message, rising in order of verification.                 |
| ctl_id        | Message control ID sent in MSH-10.                                                  |
| endpoint      | Endpoint code, see registry.                                                        |
| accession     | Laboratory accession number, OBR-3. First five digits are the year and day of year. |
| result_status | OBR-25: P, F or C.                                                                  |
| priority      | R routine, S STAT, C critical.                                                      |
| size_kb       | Size of the HL7 message, including any embedded PDF.                                |
| verified_at   | Release in the LIS.                                                                 |
| claimed_at    | A worker took the message from the queue.                                           |
| sent_at       | Start of this send attempt.                                                         |
| closed_at     | Reply received, or the attempt was given up.                                        |
| attempt       | 1 to 5.                                                                             |
| outcome       | ACK: the endpoint replied. TIMEOUT: no reply.                                       |
| ack_code      | MSA-1 of the reply.                                                                 |
| queue_status  | What the dispatcher did with the message: DELIVERED, RETRY or PARKED.               |

#### Appendix B Revision history

| **Rev** | **Date**   | **Change**                             |
|---------|------------|----------------------------------------|
| 4       | Sep 2023   | Standards by client instead of overall |
| 5       | Jun 2025   | Section 4.3 added after a client audit |
| 6       | 2 Mar 2026 | Platform section updated, Python 3.11  |

## client\_tickets\_may.csv

[Open the file](inputs/client_tickets_may.csv) · CSV table, 3 KB

| ticket | opened | endpoint | client | category | client\_said | status | desk\_notes |
|---|---|---|---|---|---|---|---|
| INC-30811 | 2026-05-04 09:36 | EP-002 | Hyde Park Family Practice | Late results | STAT 26124-09409 took half an hour to get here. Patient was waiting. | Closed | Delivered. Dashboard normal, no fault found. |
| INC-30815 | 2026-05-04 09:58 | EP-042 | Windsor Park Family Medicine | Late results | Morning labs running 20 minutes or more behind since about 8:30. | Closed | Delivered. No fault found. |
| INC-30822 | 2026-05-04 10:25 | EP-053 | Pflugerville Dermatopathology | Duplicate results | Same composite report filed five times for one case (26124-04569). Please stop resending. | Closed | Desk had resent once by hand. Asked desk not to. |
| INC-30834 | 2026-05-04 15:22 | EP-038 | Bull Creek Cancer Specialists | Duplicate results | Five copies of the molecular report in the chart, 26124-08718. Second time this month. | Open |   |
| INC-30851 | 2026-05-05 09:10 | EP-012 | HCHE | Wrong status | Wimberley practice: 26124-06360 shows Preliminary. Your portal has it Final since yesterday. | Closed | Final resent by hand. OK. |
| INC-30877 | 2026-05-06 11:31 | EP-026 | Bee Cave OB/GYN | Missing results | Never got 26124-10546 (final). Phoned in by desk. | Closed | Our log shows DELIVERED 04 May 10:11. Client to check their side. |
| INC-30902 | 2026-05-08 14:02 | EP-044 | Pecan Springs Geriatrics | Missing results | Nurse says several results a day have to be looked up on the portal. | Open | Log shows all delivered. Waiting on client. |
| INC-30913 | 2026-05-11 07:21 | EP-022 | Onion Creek Surgical Hospital | Link down | Our firewall lost the tunnel at 07:04. Working on it. (Hospital IT) | Closed | Tunnel back 07:46 per hospital IT. |
| INC-30914 | 2026-05-11 07:44 | EP-015 | Leander Family Health | Late results | Nothing received since a little after 7. Is your system down? | Closed | Caught up by about 10:30. |
| INC-30916 | 2026-05-11 08:15 | EP-007 | Mueller Community Physicians | Late results | No results since 7:15 this morning. | Closed | Caught up by about 10:30. |
| INC-30917 | 2026-05-11 08:52 | EP-030 | Great Hills Cardiology | Late results | Whole morning is 40 to 50 minutes behind. | Closed | Caught up by about 10:30. |
| INC-30920 | 2026-05-11 09:34 | EP-028 | Riverside Urgent Care | Late results | Critical on 26131-02545 came by your phone call, interface was 50 minutes later. | Open |   |
| INC-30924 | 2026-05-11 09:50 | EP-022 | Onion Creek Surgical Hospital | Missing results | Results from the outage window never came across after the tunnel was back. | Closed | Desk resent from the error queue. |
| INC-30937 | 2026-05-12 08:30 | EP-012 | HCHE | Wrong status | Two charts stuck on Preliminary: 26131-05271 and 26131-07002. | Open | Finals resent by hand. Cause not known. |
| INC-30941 | 2026-05-12 10:48 | EP-038 | Bull Creek Cancer Specialists | Duplicate results | 26131-11571 in the chart five times. Dr. is asking who to call. | Open |   |

## endpoint\_registry.xlsx

[Open the file](inputs/endpoint_registry.xlsx) · Excel workbook, 13 KB

**Sheet: Endpoints**

| Endpoint | Client | City | Receiving system | Link | Host | Port | Receiving facility (MSH-6) | Connections in use | Connections client will accept | Embedded PDF (OBX ED) | Duplicate check at client | Go-live | Support mailbox | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EP-001 | Tarrytown Internal Medicine | Austin | athenahealth | IPsec VPN | 10.40.52.66 | 6662 | TIM001 | 1 | 1 | N | by MSH-10 | 2022-07-02 | interfaces@tarrytowninternalmedic.example |   |
| EP-002 | Hyde Park Family Practice | Austin | eClinicalWorks | IPsec VPN | 10.40.123.248 | 10110 | HPFP002 | 1 | 1 | N | by MSH-10 | 2020-12-15 | interfaces@hydeparkfamilypractice.example |   |
| EP-003 | Round Rock Pediatric Partners | Round Rock | athenahealth | IPsec VPN | 10.40.144.166 | 21003 | RRPP003 | 1 | 1 | N | by MSH-10 | 2022-05-02 | interfaces@roundrockpediatricpart.example |   |
| EP-004 | Oak Hill Primary Care | Austin | NextGen | IPsec VPN | 10.40.219.76 | 6661 | OHPC004 | 1 | 1 | N | none | 2025-04-12 | interfaces@oakhillprimarycare.example |   |
| EP-005 | Cedar Park Endocrine Center | Cedar Park | Greenway Intergy | IPsec VPN | 10.40.131.218 | 7001 | CPEC005 | 1 | 1 | N | by MSH-10 | 2021-08-08 | interfaces@cedarparkendocrinecent.example |   |
| EP-006 | Georgetown Senior Medicine | Georgetown | eClinicalWorks | IPsec VPN | 10.40.84.35 | 6661 | GSM006 | 1 | 1 | N | not known | 2021-09-19 | interfaces@georgetownseniormedici.example |   |
| EP-007 | Mueller Community Physicians | Austin | Epic | TLS 1.2 | 10.40.122.57 | 6662 | MCP007 | 1 | 2 | N | by MSH-10 | 2022-08-02 | interfaces@muellercommunityphysic.example | Epic Bridges, shared instance with EP-016 but separate ports. |
| EP-008 | Manchaca Road Clinic | Austin | Practice Fusion | IPsec VPN | 10.41.22.221 | 6662 | MRC008 | 1 | 1 | N | by MSH-10 | 2021-10-25 | interfaces@manchacaroadclinic.example |   |
| EP-009 | Kyle Crossing Medical Group | Kyle | NextGen | TLS 1.2 | 10.41.182.142 | 6661 | KCMG009 | 1 | 1 | N | by MSH-10 | 2024-07-28 | interfaces@kylecrossingmedicalgro.example |   |
| EP-010 | Anderson Mill Family Doctors | Austin | eClinicalWorks | TLS 1.2 | 10.41.191.59 | 21010 | AMFD010 | 1 | 1 | N | by MSH-10 | 2020-10-13 | interfaces@andersonmillfamilydoct.example |   |
| EP-011 | Lost Pines Regional Clinic | Smithville | Medhost | IPsec VPN | 10.41.26.152 | 7001 | LPRC011 | 1 | 1 | N | none | 2023-05-10 | interfaces@lostpinesregionalclini.example | Medhost listener restarts nightly 02:30, back in seconds. |
| EP-012 | Hill Country Health Exchange (HCHE) | San Marcos | HCHE gateway | IPsec VPN | 10.41.71.118 | 21012 | HCHEH012 | 1 | 1 (up to 4 on request) | N | by MSH-10, 24 h | 2020-11-10 | interfaces@hillcountryhealthexcha.example | Hub. Feeds 41 practices in Hays, Comal and Blanco counties. Acknowledges after the result is filed in the practice chart. See HCHE Connectivity Guide for connection requests. |
| EP-013 | Barton Hills Rheumatology | Austin | Modernizing Medicine | IPsec VPN | 10.41.241.140 | 6661 | BHR013 | 1 | 1 | N | none | 2021-01-10 | interfaces@bartonhillsrheumatolog.example |   |
| EP-014 | Dripping Springs Medical | Dripping Springs | athenahealth | IPsec VPN | 10.41.148.125 | 7001 | DSM014 | 1 | 1 | N | by MSH-10 | 2022-06-12 | interfaces@drippingspringsmedical.example |   |
| EP-015 | Leander Family Health | Leander | eClinicalWorks | IPsec VPN | 10.41.5.247 | 6661 | LFH015 | 1 | 1 | N | none | 2021-03-20 | interfaces@leanderfamilyhealth.example |   |
| EP-016 | Rosewood Avenue Clinic | Austin | Epic | TLS 1.2 | 10.42.12.195 | 5000 | RAC016 | 1 | 2 | N | by MSH-10 | 2025-03-23 | interfaces@rosewoodavenueclinic.example |   |
| EP-017 | Buda Primary Care Associates | Buda | Greenway Intergy | IPsec VPN | 10.42.67.134 | 10110 | BPCA017 | 1 | 1 | N | not known | 2024-07-08 | interfaces@budaprimarycareassocia.example |   |
| EP-018 | Steiner Ranch Medicine | Austin | athenahealth | IPsec VPN | 10.42.168.125 | 21018 | SRM018 | 1 | 1 | N | by MSH-10 | 2025-02-23 | interfaces@steinerranchmedicine.example |   |
| EP-019 | Lockhart Family Medicine | Lockhart | Allscripts Pro | IPsec VPN | 10.42.78.140 | 6661 | LFM019 | 1 | 1 | N | by MSH-10 | 2020-09-24 | interfaces@lockhartfamilymedicine.example |   |
| EP-020 | Burnet Road Nephrology | Austin | NextGen | IPsec VPN | 10.42.236.95 | 7001 | BRN020 | 1 | 1 | N | by MSH-10 | 2019-11-10 | interfaces@burnetroadnephrology.example |   |
| EP-021 | Wimberley Valley Doctors | Wimberley | Practice Fusion | IPsec VPN | 10.42.205.128 | 6662 | WVD021 | 1 | 1 | N | none | 2019-09-03 | interfaces@wimberleyvalleydoctors.example |   |
| EP-022 | Onion Creek Surgical Hospital | Austin | Meditech Expanse | IPsec VPN | 10.42.63.27 | 21022 | OCSH022 | 1 | 1 | N | none | 2019-10-04 | interfaces@onioncreeksurgicalhosp.example | IPsec tunnel terminates on the hospital side. Hospital IT reboots the firewall without much notice. |
| EP-023 | Marble Falls Internal Medicine | Marble Falls | eClinicalWorks | IPsec VPN | 10.42.123.31 | 6662 | MFIM023 | 1 | 1 | N | none | 2020-12-08 | interfaces@marblefallsinternalmed.example |   |
| EP-024 | Elgin Community Doctors | Elgin | Allscripts Pro | IPsec VPN | 10.43.199.219 | 6661 | ECD024 | 1 | 1 | N | by MSH-10 | 2022-08-07 | interfaces@elgincommunitydoctors.example |   |
| EP-025 | North Lamar Infectious Disease | Austin | NextGen | IPsec VPN | 10.43.40.11 | 6661 | NLID025 | 1 | 1 | N | by MSH-10 | 2021-06-23 | interfaces@northlamarinfectiousdi.example |   |
| EP-026 | Bee Cave OB/GYN | Bee Cave | athenahealth | TLS 1.2 | 10.43.130.202 | 7001 | BCO026 | 1 | 1 | N | by MSH-10 | 2022-04-13 | interfaces@beecaveobgyn.example | Client moved to new athenahealth tenant in April. |
| EP-027 | Taylor Medical Associates | Taylor | Medhost | IPsec VPN | 10.43.131.73 | 10110 | TMA027 | 1 | 1 | N | by MSH-10 | 2024-05-06 | interfaces@taylormedicalassociate.example |   |
| EP-028 | Riverside Urgent Care | Austin | Experity | IPsec VPN | 10.43.161.111 | 5000 | RUC028 | 1 | 1 | N | not known | 2020-10-27 | interfaces@riversideurgentcare.example |   |
| EP-029 | Hutto Family Clinic | Hutto | eClinicalWorks | IPsec VPN | 10.43.118.228 | 6662 | HFC029 | 1 | 1 | N | none | 2022-10-06 | interfaces@huttofamilyclinic.example |   |
| EP-030 | Great Hills Cardiology | Austin | Epic | IPsec VPN | 10.43.11.9 | 21030 | GHC030 | 1 | 2 | N | none | 2025-02-13 | interfaces@greathillscardiology.example |   |
| EP-031 | Slaughter Lane Women's Health | Austin | athenahealth | IPsec VPN | 10.43.170.229 | 6661 | SLWH031 | 1 | 1 | N | none | 2019-10-07 | interfaces@slaughterlanewomenshea.example | Direct athenahealth interface. Moves to HCHE, see June cutover plan. |
| EP-032 | Lago Vista Medicine | Lago Vista | Practice Fusion | IPsec VPN | 10.44.175.26 | 7001 | LVM032 | 1 | 1 | N | none | 2025-05-22 | interfaces@lagovistamedicine.example |   |
| EP-033 | Crestview Occupational Health | Austin | Agility | TLS 1.2 | 10.44.100.77 | 7001 | COH033 | 1 | 1 | N | by MSH-10 | 2020-11-18 | interfaces@crestviewoccupationalh.example |   |
| EP-034 | Brushy Creek Pediatrics | Round Rock | athenahealth | TLS 1.2 | 10.44.179.214 | 7001 | BCP034 | 1 | 1 | N | none | 2025-02-21 | interfaces@brushycreekpediatrics.example |   |
| EP-035 | Luling Rural Health Clinic | Luling | Medhost | IPsec VPN | 10.44.74.226 | 6661 | LRHC035 | 1 | 1 | N | by MSH-10 | 2024-06-19 | interfaces@lulingruralhealthclini.example |   |
| EP-036 | Zilker Sports Medicine | Austin | eClinicalWorks | IPsec VPN | 10.44.235.54 | 5000 | ZSM036 | 1 | 1 | N | by MSH-10 | 2023-04-17 | interfaces@zilkersportsmedicine.example |   |
| EP-037 | Capitol View Hepatology | Austin | NextGen | TLS 1.2 | 10.44.176.127 | 21037 | CVH037 | 1 | 1 | N | not known | 2023-10-18 | interfaces@capitolviewhepatology.example |   |
| EP-038 | Bull Creek Cancer Specialists | Austin | iKnowMed | TLS 1.2 | 10.44.138.107 | 5000 | BCCS038 | 1 | 1 | Y | none | 2024-01-31 | interfaces@bullcreekcancerspecial.example | Pathology and molecular reports go as PDF inside the ORU. Client files the PDF before it acknowledges. |
| EP-039 | Liberty Hill Medical | Liberty Hill | eClinicalWorks | TLS 1.2 | 10.44.226.148 | 21039 | LHM039 | 1 | 1 | N | not known | 2023-11-29 | interfaces@libertyhillmedical.example |   |
| EP-040 | Southpark Meadows Urgent Care | Austin | Experity | IPsec VPN | 10.45.72.177 | 6661 | SMUC040 | 1 | 1 | N | by MSH-10 | 2023-02-18 | interfaces@southparkmeadowsurgent.example |   |
| EP-041 | Gonzales County Physicians | Gonzales | Allscripts Pro | IPsec VPN | 10.45.94.242 | 21041 | GCP041 | 1 | 1 | N | none | 2021-04-17 | interfaces@gonzalescountyphysicia.example |   |
| EP-042 | Windsor Park Family Medicine | Austin | athenahealth | TLS 1.2 | 10.45.161.148 | 10110 | WPFM042 | 1 | 1 | N | not known | 2022-01-16 | interfaces@windsorparkfamilymedic.example |   |
| EP-043 | Jollyville Allergy &amp; Asthma | Austin | NextGen | TLS 1.2 | 10.45.7.224 | 21043 | JAA043 | 1 | 1 | N | not known | 2020-04-21 | interfaces@jollyvilleallergyasthm.example |   |
| EP-044 | Pecan Springs Geriatrics | Austin | PointClickCare | TLS 1.2 | 10.45.179.215 | 6662 | PSG044 | 1 | 1 | N | by MSH-10 | 2021-01-04 | interfaces@pecanspringsgeriatrics.example | New assay menu loaded on our side 3 Mar 2026. Client code table update pending, no date. |
| EP-045 | Johnson City Clinic | Johnson City | Practice Fusion | IPsec VPN | 10.45.169.92 | 6661 | JCC045 | 1 | 1 | N | by MSH-10 | 2022-09-14 | interfaces@johnsoncityclinic.example | Clinic closed Fridays. Interface stays up. |
| EP-046 | Wells Branch Physicians | Austin | eClinicalWorks | IPsec VPN | 10.45.227.184 | 5000 | WBP046 | 1 | 1 | N | by MSH-10 | 2023-11-22 | interfaces@wellsbranchphysicians.example |   |
| EP-047 | San Marcos River Family Medicine | San Marcos | eClinicalWorks | IPsec VPN | 10.45.118.170 | 10110 | SMRFM047 | 1 | 1 | N | by MSH-10 | 2020-07-19 | interfaces@sanmarcosriverfamilyme.example | Direct eCW interface. Moves to HCHE, see June cutover plan. |
| EP-048 | Travis Heights Wellness | Austin | athenahealth | IPsec VPN | 10.46.117.196 | 6662 | THW048 | 1 | 1 | N | by MSH-10 | 2019-09-21 | interfaces@travisheightswellness.example |   |
| EP-049 | Bertram Family Care | Bertram | Practice Fusion | IPsec VPN | 10.46.203.141 | 6661 | BFC049 | 1 | 1 | N | by MSH-10 | 2025-03-22 | interfaces@bertramfamilycare.example |   |
| EP-050 | Four Points Gastroenterology | Austin | gGastro | IPsec VPN | 10.46.30.13 | 7001 | FPG050 | 1 | 1 | N | by MSH-10 | 2024-06-26 | interfaces@fourpointsgastroentero.example |   |
| EP-051 | Montopolis Health Center | Austin | Epic | IPsec VPN | 10.46.237.205 | 21051 | MHC051 | 1 | 2 | N | none | 2021-01-31 | interfaces@montopolishealthcenter.example |   |
| EP-052 | New Braunfels Dialysis Partners | New Braunfels | Visonex | TLS 1.2 | 10.46.234.216 | 6662 | NBDP052 | 1 | 1 | N | not known | 2022-07-11 | interfaces@newbraunfelsdialysispa.example |   |
| EP-053 | Pflugerville Dermatopathology | Pflugerville | Modernizing Medicine | IPsec VPN | 10.46.13.145 | 21053 | PD053 | 1 | 1 | Y | none | 2020-08-25 | interfaces@pflugervilledermatopat.example | Reads out dermpath slides for other groups, gets the composite PDF back. |
| EP-054 | Westlake Concierge Medicine | Austin | Elation | TLS 1.2 | 10.46.184.23 | 6662 | WCM054 | 1 | 1 | N | by MSH-10 | 2024-01-07 | interfaces@westlakeconciergemedic.example |   |
| EP-055 | Sunset Valley Urology | Austin | NextGen | IPsec VPN | 10.46.140.150 | 21055 | SVU055 | 1 | 1 | N | none | 2025-01-24 | interfaces@sunsetvalleyurology.example |   |
| EP-056 | Blanco River Medical | Blanco | Practice Fusion | IPsec VPN | 10.47.60.53 | 7001 | BRM056 | 1 | 1 | N | by MSH-10 | 2023-04-22 | interfaces@blancorivermedical.example |   |
| EP-057 | Canyon Lake Physicians | Canyon Lake | eClinicalWorks | TLS 1.2 | 10.47.100.193 | 21057 | CLP057 | 1 | 1 | N | by MSH-10 | 2024-07-22 | interfaces@canyonlakephysicians.example |   |
| EP-058 | Del Valle Family Clinic | Del Valle | Epic | IPsec VPN | 10.47.180.29 | 6662 | DVFC058 | 1 | 2 | N | not known | 2021-11-10 | interfaces@delvallefamilyclinic.example |   |
| EP-059 | Parmer Lane Urgent Care | Austin | Experity | TLS 1.2 | 10.47.173.89 | 5000 | PLUC059 | 1 | 1 | N | by MSH-10 | 2023-02-08 | interfaces@parmerlaneurgentcare.example |   |

… (5 more rows in the original file)

**Sheet: Revision log**

| Date | Change | By |
|---|---|---|
| 2026-01-14 | EP-063 and EP-064 added | C. Berry |
| 2026-03-03 | EP-044 remark added | I. Willis |
| 2026-04-20 | EP-026 host and port changed | C. Berry |
| 2026-05-05 | EP-031, EP-047 remarks for HCHE move | V. Diaz |

## june\_cutover\_plan.xlsx

[Open the file](inputs/june_cutover_plan.xlsx) · Excel workbook, 7 KB

**Sheet: Groups**

| HCHE community practices: June cutover plan |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Owner: Patricia Alvarado, Client Services     Version 5, 11 May 2026 |   |   |   |   |   |   |   |
| Group | Results reach them today by | Practices | Est. orders, typical Monday | STAT work | Cutover | Commercial position | Notes |
| Slaughter Lane Women's Health | Direct interface, EP-031 | 6 | 610 | Some, same as now | 2026-06-01 | Direct interface agreement with athenahealth runs to 30 Jun 2026. Renewal is a 12-month term. | Asked to move so all sites share one HCHE chart. |
| San Marcos River Family Medicine | Direct interface, EP-047 | 4 | 485 | Some, same as now | 2026-06-01 | Direct interface is month to month, \$410 a month. | Happy either way. Has training booked for the week of 1 Jun. |
| Bastrop Pines Community Clinics | New client. Crosswind Labs portal until 31 May | 5 | 560 | None expected | 2026-06-01 | Crosswind contract ends 31 May 2026. Our contract starts 1 Jun. | No direct interface exists and none is planned. Order mix and draw times like the community clinics already on HCHE. |
| Order counts are one per accession. Slaughter Lane and San Marcos figures are from the January invoice run; Bastrop figure is from their Crosswind utilization report for March. |   |   |   |   |   |   |   |

**Sheet: Checklist**

| Step | Owner | Due | Status |
|---|---|---|---|
| Test results filed in HCHE cert environment, all three groups | Integration Engineering | 2026-05-08 | Done |
| Provider directory loaded at HCHE | HCHE | 2026-05-15 | Open, 2 providers missing |
| Courier routes for Bastrop | Logistics | 2026-05-22 | Open |
| Dispatcher release window | Integration Engineering | 2026-05-30 | Booked, Sat 06:00 to 12:00 |
| All three groups live on EP-012 | Integration Engineering | 2026-06-01 | Open |
| First-week check call | Client Services | 2026-06-05 | Open |
| Retire EP-031 and EP-047 | Integration Engineering | 2026-06-30 | Open |

## loadtest\_2026-05-09.csv

[Open the file](inputs/loadtest_2026-05-09.csv) · CSV table, 1 KB

| # resultpump 3.4.2 worker count test | host ATX-INTG-T1 | Sat 2026-05-09 | G. Dixon |   |   |
|---|---|---|---|---|---|
| # 64 stub endpoints on loopback | ACK after 250 ms | 40000 messages spread evenly over the stubs | queue loaded before start |   |   |
| workers | messages | elapsed\_s | msgs\_per\_s | cpu\_pct | parked |
| 4 | 40000 | 2703.1 | 14.8 | 4 | 0 |
| 8 | 40000 | 1391.8 | 28.7 | 7 | 0 |
| 16 | 40000 | 744.0 | 53.8 | 13 | 0 |
| 24 | 40000 | 528.3 | 75.7 | 19 | 0 |
| 32 | 40000 | 423.6 | 94.4 | 24 | 0 |
| 48 | 40000 | 321.2 | 124.5 | 36 | 0 |

## outbound\_2026-05-04.csv

[Open the file](inputs/outbound_2026-05-04.csv) · CSV table, 1.6 MB

| msg\_id | ctl\_id | endpoint | accession | result\_status | priority | size\_kb | verified\_at | claimed\_at | sent\_at | closed\_at | attempt | outcome | ack\_code | queue\_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 71002114 | BG3S9NG | EP-004 | 26124-01203 | F | R | 12.3 | 00:02:47.489 | 00:02:47.816 | 00:02:47.816 | 00:02:48.550 | 1 | ACK | AA | DELIVERED |
| 71002115 | H5NGF6K | EP-049 | 26124-01205 | F | R | 9.8 | 00:02:47.981 | 00:02:48.174 | 00:02:48.174 | 00:02:48.606 | 1 | ACK | AA | DELIVERED |
| 71002116 | PDS4TBQ | EP-004 | 26124-01206 | F | R | 9.3 | 00:02:48.758 | 00:02:49.246 | 00:02:49.246 | 00:02:49.720 | 1 | ACK | AA | DELIVERED |
| 71002119 | TT1SWB6 | EP-004 | 26124-01208 | P | R | 5.7 | 00:02:52.541 | 00:02:52.774 | 00:02:52.774 | 00:02:53.203 | 1 | ACK | AA | DELIVERED |
| 71002120 | Y268198 | EP-004 | 26124-01209 | F | R | 12.0 | 00:02:53.756 | 00:02:53.952 | 00:02:53.952 | 00:02:54.489 | 1 | ACK | AA | DELIVERED |
| 71002121 | TSKDJ2P | EP-004 | 26124-01210 | F | R | 6.3 | 00:02:55.940 | 00:02:56.309 | 00:02:56.309 | 00:02:56.767 | 1 | ACK | AA | DELIVERED |
| 71002122 | EW61517 | EP-002 | 26124-01212 | F | R | 3.8 | 00:04:45.251 | 00:04:45.480 | 00:04:45.480 | 00:04:45.984 | 1 | ACK | AA | DELIVERED |
| 71002123 | 953V7E5 | EP-002 | 26124-01214 | F | R | 9.7 | 00:04:45.328 | 00:04:45.594 | 00:04:45.985 | 00:04:46.718 | 1 | ACK | AA | DELIVERED |
| 71002124 | CMY477P | EP-012 | 26124-01215 | F | S | 10.6 | 00:16:56.572 | 00:16:56.634 | 00:16:56.634 | 00:17:04.784 | 1 | ACK | AA | DELIVERED |
| 71002125 | Q6ZQ1D8 | EP-005 | 26124-01218 | F | R | 6.6 | 00:18:07.231 | 00:18:07.693 | 00:18:07.693 | 00:18:07.936 | 1 | ACK | AA | DELIVERED |
| 71002126 | XH51TSG | EP-064 | 26124-01220 | F | R | 11.3 | 00:26:23.140 | 00:26:23.348 | 00:26:23.348 | 00:26:24.029 | 1 | ACK | AA | DELIVERED |
| 71002127 | XGPZHGQ | EP-042 | 26124-01223 | P | R | 3.5 | 00:27:18.678 | 00:27:19.130 | 00:27:19.130 | 00:27:19.566 | 1 | ACK | AA | DELIVERED |
| 71002129 | CE2AVN3 | EP-057 | 26124-01225 | F | R | 8.1 | 00:27:28.422 | 00:27:28.772 | 00:27:28.772 | 00:27:29.122 | 1 | ACK | AA | DELIVERED |
| 71002130 | 2G66FGS | EP-035 | 26124-01226 | F | R | 5.6 | 00:31:33.192 | 00:31:33.613 | 00:31:33.613 | 00:31:33.943 | 1 | ACK | AA | DELIVERED |
| 71002131 | 7ZQXRHM | EP-035 | 26124-01229 | F | R | 10.2 | 00:31:35.813 | 00:31:36.096 | 00:31:36.096 | 00:31:36.412 | 1 | ACK | AA | DELIVERED |
| 71002132 | FAECESW | EP-035 | 26124-01232 | P | S | 6.7 | 00:31:36.880 | 00:31:37.378 | 00:31:37.378 | 00:31:37.687 | 1 | ACK | AA | DELIVERED |
| 71002135 | YRC478F | EP-035 | 26124-01234 | P | R | 21.1 | 00:31:38.277 | 00:31:38.491 | 00:31:38.491 | 00:31:39.135 | 1 | ACK | AA | DELIVERED |
| 71002136 | B6HEE8C | EP-035 | 26124-01237 | F | R | 6.8 | 00:31:40.151 | 00:31:40.274 | 00:31:40.274 | 00:31:40.654 | 1 | ACK | AA | DELIVERED |
| 71002138 | 4ZD6GT5 | EP-035 | 26124-01238 | F | R | 6.2 | 00:31:40.313 | 00:31:40.362 | 00:31:40.654 | 00:31:41.062 | 1 | ACK | AA | DELIVERED |
| 71002139 | 5DWSD5R | EP-042 | 26124-01223 | P | R | 4.8 | 00:31:50.817 | 00:31:51.149 | 00:31:51.149 | 00:31:51.405 | 1 | ACK | AA | DELIVERED |
| 71002141 | MY1WT8F | EP-035 | 26124-01232 | F | S | 13.1 | 00:32:44.432 | 00:32:44.659 | 00:32:44.659 | 00:32:45.259 | 1 | ACK | AA | DELIVERED |
| 71002142 | NZ4XV50 | EP-052 | 26124-01240 | F | R | 21.8 | 00:34:38.420 | 00:34:38.652 | 00:34:38.652 | 00:34:39.453 | 1 | ACK | AA | DELIVERED |
| 71002144 | WADYC6N | EP-052 | 26124-01241 | P | R | 29.6 | 00:34:40.455 | 00:34:40.767 | 00:34:40.767 | 00:34:41.178 | 1 | ACK | AA | DELIVERED |
| 71002146 | NVP6WZK | EP-052 | 26124-01244 | P | R | 10.2 | 00:34:41.013 | 00:34:41.286 | 00:34:41.286 | 00:34:41.832 | 1 | ACK | AA | DELIVERED |
| 71002147 | H8TKW98 | EP-012 | 26124-01245 | F | R | 11.6 | 00:36:10.570 | 00:36:11.046 | 00:36:11.046 | 00:36:17.140 | 1 | ACK | AA | DELIVERED |
| 71002163 | 8EB196F | EP-012 | 26124-01258 | F | S | 16.1 | 00:36:14.239 | 00:36:14.476 | 00:36:17.141 | 00:36:23.256 | 1 | ACK | AA | DELIVERED |
| 71002165 | BGJKC5P | EP-012 | 26124-01259 | F | R | 7.3 | 00:36:14.478 | 00:36:14.849 | 00:36:23.256 | 00:36:28.835 | 1 | ACK | AA | DELIVERED |
| 71002159 | MVWDS4N | EP-012 | 26124-01254 | F | R | 22.8 | 00:36:13.483 | 00:36:13.539 | 00:36:28.836 | 00:36:35.550 | 1 | ACK | AA | DELIVERED |
| 71002149 | ZTZTBKB | EP-012 | 26124-01247 | P | R | 6.9 | 00:36:11.391 | 00:36:11.605 | 00:36:35.550 | 00:36:42.533 | 1 | ACK | AA | DELIVERED |
| 71002174 | Q9E2PCJ | EP-012 | 26124-01268 | P | R | 5.7 | 00:36:17.950 | 00:36:18.042 | 00:36:42.533 | 00:36:46.984 | 1 | ACK | AA | DELIVERED |
| 71002150 | 3MDGF8V | EP-012 | 26124-01248 | F | R | 23.9 | 00:36:11.838 | 00:36:12.207 | 00:36:46.985 | 00:36:53.648 | 1 | ACK | AA | DELIVERED |
| 71002181 | HBHXM4K | EP-012 | 26124-01275 | F | R | 16.4 | 00:36:18.589 | 00:36:42.552 | 00:36:53.649 | 00:36:59.948 | 1 | ACK | AA | DELIVERED |
| 71002172 | XF8QFTJ | EP-012 | 26124-01266 | F | R | 16.8 | 00:36:17.621 | 00:36:18.137 | 00:36:59.949 | 00:37:07.394 | 1 | ACK | AA | DELIVERED |
| 71002153 | 71KRCHT | EP-012 | 26124-01249 | F | R | 2.8 | 00:36:12.071 | 00:36:12.333 | 00:37:07.395 | 00:37:14.694 | 1 | ACK | AA | DELIVERED |
| 71002154 | NMVND20 | EP-012 | 26124-01250 | F | R | 4.8 | 00:36:12.534 | 00:36:12.698 | 00:37:14.695 | 00:37:20.841 | 1 | ACK | AA | DELIVERED |
| 71002157 | 66STYEM | EP-012 | 26124-01251 | P | R | 7.6 | 00:36:12.647 | 00:36:13.054 | 00:37:20.841 | 00:37:27.912 | 1 | ACK | AA | DELIVERED |
| 71002158 | E9B098S | EP-012 | 26124-01253 | F | R | 8.7 | 00:36:13.220 | 00:36:13.734 | 00:37:27.913 | 00:37:33.683 | 1 | ACK | AA | DELIVERED |
| 71002162 | 3B4YFZB | EP-012 | 26124-01257 | F | R | 8.1 | 00:36:13.949 | 00:36:14.333 | 00:37:33.683 | 00:37:39.880 | 1 | ACK | AA | DELIVERED |
| 71002168 | VWFWQW6 | EP-012 | 26124-01262 | F | R | 6.8 | 00:36:14.766 | 00:36:15.171 | 00:37:39.881 | 00:37:44.826 | 1 | ACK | AA | DELIVERED |
| 71002169 | RN0PXKF | EP-012 | 26124-01263 | F | R | 6.8 | 00:36:15.229 | 00:36:15.699 | 00:37:44.827 | 00:37:53.420 | 1 | ACK | AA | DELIVERED |
| 71002170 | DTP2EEY | EP-012 | 26124-01264 | F | R | 9.9 | 00:36:16.761 | 00:36:17.087 | 00:37:53.421 | 00:37:58.656 | 1 | ACK | AA | DELIVERED |
| 71002173 | 6T33F0N | EP-012 | 26124-01267 | F | R | 9.8 | 00:36:17.645 | 00:36:17.934 | 00:37:58.657 | 00:38:03.975 | 1 | ACK | AA | DELIVERED |
| 71002200 | BZ9KNRZ | EP-035 | 26124-01234 | F | R | 6.2 | 00:36:51.960 | 00:38:03.998 | 00:38:03.998 | 00:38:04.231 | 1 | ACK | AA | DELIVERED |
| 71002175 | 53XWRWG | EP-012 | 26124-01269 | F | R | 9.8 | 00:36:18.206 | 00:36:23.268 | 00:38:03.975 | 00:38:10.939 | 1 | ACK | AA | DELIVERED |
| 71002204 | R6546M6 | EP-047 | 26124-01300 | P | R | 17.5 | 00:37:52.940 | 00:38:10.969 | 00:38:10.969 | 00:38:11.558 | 1 | ACK | AA | DELIVERED |
| 71002205 | X38128A | EP-047 | 26124-01302 | F | R | 17.1 | 00:37:53.941 | 00:38:11.584 | 00:38:11.584 | 00:38:12.077 | 1 | ACK | AA | DELIVERED |
| 71002206 | TDK1Y5S | EP-047 | 26124-01304 | F | R | 10.4 | 00:37:54.143 | 00:38:12.094 | 00:38:12.094 | 00:38:12.858 | 1 | ACK | AA | DELIVERED |
| 71002207 | ND3BJSG | EP-047 | 26124-01307 | P | R | 5.9 | 00:37:54.654 | 00:38:12.886 | 00:38:12.886 | 00:38:13.380 | 1 | ACK | AA | DELIVERED |
| 71002208 | V0ZNAZF | EP-047 | 26124-01308 | F | R | 8.8 | 00:37:54.878 | 00:38:13.395 | 00:38:13.395 | 00:38:13.817 | 1 | ACK | AA | DELIVERED |
| 71002211 | GQWAC9W | EP-047 | 26124-01309 | F | R | 11.7 | 00:37:57.112 | 00:38:13.828 | 00:38:13.828 | 00:38:14.254 | 1 | ACK | AA | DELIVERED |
| 71002212 | KRCPB82 | EP-047 | 26124-01310 | F | R | 9.0 | 00:37:57.699 | 00:38:14.265 | 00:38:14.265 | 00:38:14.619 | 1 | ACK | AA | DELIVERED |
| 71002213 | VHEE5WQ | EP-047 | 26124-01312 | P | R | 8.0 | 00:37:58.358 | 00:38:14.635 | 00:38:14.635 | 00:38:15.033 | 1 | ACK | AA | DELIVERED |
| 71002214 | MVFAKJX | EP-047 | 26124-01313 | F | R | 6.4 | 00:37:59.834 | 00:38:15.062 | 00:38:15.062 | 00:38:15.740 | 1 | ACK | AA | DELIVERED |
| 71002216 | Q562RG5 | EP-047 | 26124-01316 | P | R | 5.8 | 00:38:00.213 | 00:38:15.763 | 00:38:15.763 | 00:38:16.244 | 1 | ACK | AA | DELIVERED |
| 71002217 | NS3G9TH | EP-047 | 26124-01317 | P | R | 17.1 | 00:38:01.862 | 00:38:16.264 | 00:38:16.264 | 00:38:16.901 | 1 | ACK | AA | DELIVERED |
| 71002218 | 2DSRGBZ | EP-047 | 26124-01318 | F | R | 10.7 | 00:38:02.498 | 00:38:16.915 | 00:38:16.915 | 00:38:17.382 | 1 | ACK | AA | DELIVERED |
| 71002221 | W83H9C9 | EP-047 | 26124-01319 | P | R | 6.1 | 00:38:02.818 | 00:38:17.405 | 00:38:17.405 | 00:38:17.842 | 1 | ACK | AA | DELIVERED |
| 71002224 | JW6YG8N | EP-047 | 26124-01320 | P | R | 15.2 | 00:38:03.249 | 00:38:17.862 | 00:38:17.862 | 00:38:18.405 | 1 | ACK | AA | DELIVERED |
| 71002225 | 11EVNH5 | EP-047 | 26124-01323 | F | R | 9.0 | 00:38:03.485 | 00:38:18.423 | 00:38:18.423 | 00:38:18.752 | 1 | ACK | AA | DELIVERED |

… (14,566 more rows in the original file)

## outbound\_2026-05-11.csv

[Open the file](inputs/outbound_2026-05-11.csv) · CSV table, 1.6 MB

| msg\_id | ctl\_id | endpoint | accession | result\_status | priority | size\_kb | verified\_at | claimed\_at | sent\_at | closed\_at | attempt | outcome | ack\_code | queue\_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 71094871 | 80P1TFF | EP-009 | 26131-01201 | P | R | 8.3 | 00:01:09.633 | 00:01:09.937 | 00:01:09.937 | 00:01:10.830 | 1 | ACK | AA | DELIVERED |
| 71094873 | XYVEQXJ | EP-009 | 26131-01202 | F | R | 21.3 | 00:01:11.293 | 00:01:11.381 | 00:01:11.381 | 00:01:12.246 | 1 | ACK | AA | DELIVERED |
| 71094875 | KCDKFFC | EP-009 | 26131-01206 | F | S | 8.9 | 00:01:12.049 | 00:01:12.219 | 00:01:12.246 | 00:01:12.824 | 1 | ACK | AA | DELIVERED |
| 71094874 | W5E8DZA | EP-009 | 26131-01203 | P | R | 10.1 | 00:01:11.795 | 00:01:12.307 | 00:01:12.825 | 00:01:13.599 | 1 | ACK | AA | DELIVERED |
| 71094877 | RVA4FK5 | EP-009 | 26131-01209 | F | R | 6.0 | 00:01:14.644 | 00:01:15.017 | 00:01:15.017 | 00:01:15.670 | 1 | ACK | AA | DELIVERED |
| 71094879 | XGNH0GY | EP-009 | 26131-01212 | P | R | 13.3 | 00:01:17.690 | 00:01:17.796 | 00:01:17.796 | 00:01:18.312 | 1 | ACK | AA | DELIVERED |
| 71094880 | 5KCGVR9 | EP-009 | 26131-01212 | P | R | 9.7 | 00:02:13.178 | 00:02:13.558 | 00:02:13.558 | 00:02:14.081 | 1 | ACK | AR | DELIVERED |
| 71094883 | N1T0TZC | EP-012 | 26131-01218 | F | R | 14.8 | 00:05:13.091 | 00:05:13.253 | 00:05:13.253 | 00:05:19.576 | 1 | ACK | AA | DELIVERED |
| 71094882 | HPCSN7J | EP-012 | 26131-01215 | F | R | 8.2 | 00:05:13.022 | 00:05:13.265 | 00:05:19.576 | 00:05:27.828 | 1 | ACK | AA | DELIVERED |
| 71094903 | X83X6FE | EP-012 | 26131-01240 | F | R | 6.8 | 00:05:19.226 | 00:05:19.356 | 00:05:27.828 | 00:05:32.609 | 1 | ACK | AA | DELIVERED |
| 71094884 | 1FX5QXT | EP-012 | 26131-01221 | P | R | 8.0 | 00:05:13.376 | 00:05:13.639 | 00:05:32.610 | 00:05:39.705 | 1 | ACK | AA | DELIVERED |
| 71094885 | P1BS0FS | EP-012 | 26131-01223 | P | R | 11.7 | 00:05:14.608 | 00:05:15.035 | 00:05:39.705 | 00:05:46.867 | 1 | ACK | AA | DELIVERED |
| 71094906 | 3YA994J | EP-012 | 26131-01243 | F | R | 16.4 | 00:05:20.370 | 00:05:20.576 | 00:05:46.868 | 00:05:54.211 | 1 | ACK | AA | DELIVERED |
| 71094886 | AMRVQ2P | EP-012 | 26131-01225 | P | R | 5.1 | 00:05:15.031 | 00:05:15.504 | 00:05:54.212 | 00:06:00.785 | 1 | ACK | AA | DELIVERED |
| 71094888 | Z6PXBA3 | EP-012 | 26131-01227 | P | R | 18.2 | 00:05:15.224 | 00:05:15.726 | 00:06:00.785 | 00:06:08.144 | 1 | ACK | AA | DELIVERED |
| 71094912 | 2X70TSV | EP-012 | 26131-01254 | P | R | 7.8 | 00:05:21.594 | 00:05:46.882 | 00:06:08.144 | 00:06:13.590 | 1 | ACK | AA | DELIVERED |
| 71094890 | S0QFDVM | EP-012 | 26131-01228 | P | R | 5.6 | 00:05:16.637 | 00:05:16.917 | 00:06:13.591 | 00:06:18.680 | 1 | ACK | AA | DELIVERED |
| 71094891 | 0D5WHDP | EP-012 | 26131-01229 | P | R | 12.5 | 00:05:17.213 | 00:05:17.458 | 00:06:18.681 | 00:06:26.545 | 1 | ACK | AA | DELIVERED |
| 71094895 | ET79XVX | EP-012 | 26131-01234 | P | R | 3.7 | 00:05:18.073 | 00:05:18.343 | 00:06:26.545 | 00:06:32.852 | 1 | ACK | AA | DELIVERED |
| 71094909 | E20XJMT | EP-012 | 26131-01249 | P | S | 6.8 | 00:05:20.697 | 00:05:32.637 | 00:06:32.852 | 00:06:39.006 | 1 | ACK | AA | DELIVERED |
| 71094892 | VBKTS2N | EP-012 | 26131-01231 | F | R | 8.4 | 00:05:18.069 | 00:05:18.351 | 00:06:39.006 | 00:06:45.794 | 1 | ACK | AA | DELIVERED |
| 71094901 | 29R9HSX | EP-012 | 26131-01236 | F | R | 7.7 | 00:05:18.667 | 00:05:19.137 | 00:06:45.795 | 00:06:52.018 | 1 | ACK | AA | DELIVERED |
| 71094919 | BFK3HJY | EP-012 | 26131-01264 | P | R | 15.0 | 00:06:30.157 | 00:06:30.568 | 00:06:52.019 | 00:06:58.058 | 1 | ACK | AA | DELIVERED |
| 71094898 | T4MBS5S | EP-012 | 26131-01235 | F | R | 10.7 | 00:05:18.187 | 00:05:18.470 | 00:06:58.058 | 00:07:04.288 | 1 | ACK | AA | DELIVERED |
| 71094916 | SREN01C | EP-012 | 26131-01259 | F | S | 7.5 | 00:06:29.102 | 00:06:29.346 | 00:07:04.289 | 00:07:11.316 | 1 | ACK | AA | DELIVERED |
| 71094902 | W3MATHR | EP-012 | 26131-01239 | F | R | 10.0 | 00:05:19.140 | 00:05:19.398 | 00:07:11.317 | 00:07:18.444 | 1 | ACK | AA | DELIVERED |
| 71094905 | 0XQCPHJ | EP-012 | 26131-01242 | F | R | 7.2 | 00:05:19.452 | 00:05:19.666 | 00:07:18.444 | 00:07:24.523 | 1 | ACK | AA | DELIVERED |
| 71094904 | GMAHGM7 | EP-012 | 26131-01241 | P | R | 12.7 | 00:05:19.267 | 00:05:19.761 | 00:07:24.523 | 00:07:30.091 | 1 | ACK | AA | DELIVERED |
| 71094913 | 48SWTK7 | EP-012 | 26131-01255 | P | R | 6.6 | 00:05:22.164 | 00:05:54.225 | 00:07:30.091 | 00:07:36.214 | 1 | ACK | AA | DELIVERED |
| 71094940 | 5Q6FDMG | EP-012 | 26131-01286 | F | R | 7.9 | 00:06:38.388 | 00:07:30.120 | 00:07:36.215 | 00:07:45.049 | 1 | ACK | AA | DELIVERED |
| 71094908 | P3K2H07 | EP-012 | 26131-01246 | F | R | 20.7 | 00:05:20.643 | 00:05:27.845 | 00:07:45.049 | 00:07:50.234 | 1 | ACK | AA | DELIVERED |
| 71094910 | 3EWNS0G | EP-012 | 26131-01252 | F | R | 4.6 | 00:05:21.016 | 00:05:39.727 | 00:07:50.235 | 00:07:56.247 | 1 | ACK | AA | DELIVERED |
| 71094947 | APFZV15 | EP-009 | 26131-01212 | F | R | 17.4 | 00:07:49.358 | 00:07:56.260 | 00:07:56.260 | 00:07:57.002 | 1 | ACK | AA | DELIVERED |
| 71094926 | ZJ7S3TW | EP-012 | 26131-01271 | F | R | 8.2 | 00:06:33.136 | 00:06:39.035 | 00:07:56.247 | 00:08:02.633 | 1 | ACK | AA | DELIVERED |
| 71094914 | VEKTJ7F | EP-012 | 26131-01257 | P | R | 3.9 | 00:06:28.708 | 00:06:29.117 | 00:08:02.633 | 00:08:08.566 | 1 | ACK | AA | DELIVERED |
| 71094948 | N7717V3 | EP-014 | 26131-01293 | P | R | 18.7 | 00:08:10.256 | 00:08:10.599 | 00:08:10.599 | 00:08:10.986 | 1 | ACK | AA | DELIVERED |
| 71094951 | 3SEM65Z | EP-014 | 26131-01295 | P | S | 8.5 | 00:08:11.141 | 00:08:11.302 | 00:08:11.302 | 00:08:11.826 | 1 | ACK | AA | DELIVERED |
| 71094953 | C100PCX | EP-014 | 26131-01296 | P | R | 22.2 | 00:08:12.487 | 00:08:12.553 | 00:08:12.553 | 00:08:13.061 | 1 | ACK | AA | DELIVERED |
| 71094955 | FCNZGWM | EP-014 | 26131-01298 | P | R | 8.5 | 00:08:14.356 | 00:08:14.527 | 00:08:14.527 | 00:08:14.885 | 1 | ACK | AA | DELIVERED |
| 71094929 | E25BAVG | EP-012 | 26131-01274 | F | R | 38.0 | 00:06:34.438 | 00:06:52.039 | 00:08:08.566 | 00:08:15.776 | 1 | ACK | AA | DELIVERED |
| 71094956 | J99VERS | EP-014 | 26131-01299 | P | R | 5.1 | 00:08:17.023 | 00:08:17.419 | 00:08:17.419 | 00:08:17.734 | 1 | ACK | AA | DELIVERED |
| 71094943 | 3NCW7RS | EP-012 | 26131-01292 | F | R | 10.1 | 00:06:39.753 | 00:07:45.066 | 00:08:15.777 | 00:08:21.152 | 1 | ACK | AA | DELIVERED |
| 71094918 | SH6WPWV | EP-012 | 26131-01261 | F | R | 8.3 | 00:06:29.728 | 00:06:30.112 | 00:08:21.152 | 00:08:26.811 | 1 | ACK | AA | DELIVERED |
| 71094942 | JAGYPME | EP-012 | 26131-01289 | F | R | 7.7 | 00:06:38.648 | 00:07:36.228 | 00:08:26.812 | 00:08:33.696 | 1 | ACK | AA | DELIVERED |
| 71094922 | G8BME5N | EP-012 | 26131-01267 | F | R | 21.0 | 00:06:32.603 | 00:06:32.986 | 00:08:33.697 | 00:08:40.805 | 1 | ACK | AA | DELIVERED |
| 71094959 | ZE7GG12 | EP-014 | 26131-01296 | F | R | 19.1 | 00:08:45.390 | 00:08:45.556 | 00:08:45.556 | 00:08:45.916 | 1 | ACK | AA | DELIVERED |
| 71094923 | PCWRZ12 | EP-012 | 26131-01269 | F | R | 9.6 | 00:06:32.920 | 00:06:33.402 | 00:08:40.806 | 00:08:47.388 | 1 | ACK | AA | DELIVERED |
| 71094928 | 5JC5DRJ | EP-012 | 26131-01272 | F | R | 5.9 | 00:06:33.375 | 00:06:45.809 | 00:08:47.388 | 00:08:53.512 | 1 | ACK | AA | DELIVERED |
| 71094930 | JQFYCHX | EP-012 | 26131-01277 | P | R | 4.4 | 00:06:34.447 | 00:06:58.078 | 00:08:53.513 | 00:08:59.388 | 1 | ACK | AA | DELIVERED |
| 71094935 | 5X4PCWS | EP-012 | 26131-01284 | F | R | 4.3 | 00:06:37.333 | 00:07:18.470 | 00:08:59.389 | 00:09:06.346 | 1 | ACK | AA | DELIVERED |
| 71094962 | RXJWFJG | EP-036 | 26131-01300 | P | R | 8.5 | 00:09:12.037 | 00:09:12.133 | 00:09:12.133 | 00:09:12.980 | 1 | ACK | AA | DELIVERED |
| 71094937 | 24YC8H1 | EP-012 | 26131-01285 | F | R | 6.4 | 00:06:37.477 | 00:07:24.531 | 00:09:06.347 | 00:09:14.276 | 1 | ACK | AA | DELIVERED |
| 71094963 | VQWJSGA | EP-036 | 26131-01302 | P | R | 13.6 | 00:09:13.036 | 00:09:13.487 | 00:09:13.487 | 00:09:14.286 | 1 | ACK | AA | DELIVERED |
| 71094931 | MKJ6MQB | EP-012 | 26131-01279 | F | R | 13.1 | 00:06:34.753 | 00:07:04.310 | 00:09:14.276 | 00:09:19.650 | 1 | ACK | AA | DELIVERED |
| 71094934 | 26S5TQN | EP-012 | 26131-01281 | P | R | 7.5 | 00:06:34.864 | 00:07:11.339 | 00:09:19.651 | 00:09:26.017 | 1 | ACK | AA | DELIVERED |
| 71094964 | J6N4X1F | EP-014 | 26131-01295 | P | S | 11.9 | 00:09:25.985 | 00:09:26.093 | 00:09:26.093 | 00:09:26.577 | 1 | ACK | AA | DELIVERED |
| 71094944 | 7GMRND7 | EP-012 | 26131-01221 | P | R | 14.1 | 00:07:34.499 | 00:07:50.254 | 00:09:26.018 | 00:09:33.869 | 1 | ACK | AA | DELIVERED |
| 71094954 | VMYJGSK | EP-012 | 26131-01255 | F | R | 3.8 | 00:08:12.629 | 00:08:12.816 | 00:09:33.870 | 00:09:41.346 | 1 | ACK | AA | DELIVERED |
| 71094958 | KX8ADX1 | EP-012 | 26131-01259 | C | S | 9.1 | 00:08:44.386 | 00:08:44.436 | 00:09:41.347 | 00:09:47.623 | 1 | ACK | AA | DELIVERED |

… (14,223 more rows in the original file)

## resultpump.ini

[Open the file](inputs/resultpump.ini) · INI file, 1 KB

```
; resultpump production settings - host ATX-INTG-02
; last change CHG-20417  2024-06-18  GD   workers 8 -> 16

[db]
dsn = resultpump.db
; production: DSN=RESULTQ;Trusted_Connection=yes

[pump]
workers = 16
poll_interval_s = 0.5
ack_timeout_s = 30
max_attempts = 5
retry_backoff_s = 2

[log]
level = INFO
dashboard_interval_s = 300
```

## resultpump.py

[Open the file](inputs/resultpump.py) · Python code, 11 KB

```
#!/usr/bin/env python3
"""
resultpump 3.4.2 - outbound results dispatcher
Balcones Reference Laboratories, Integration Engineering

Takes verified results from OUTBOUND_QUEUE (written by the LIS export job),
wraps each one in an HL7 v2 ORU^R01 and sends it to the client's endpoint over
MLLP. One process, N worker threads, one TCP connection per endpoint.

    python resultpump.py resultpump.ini

History
  2019-08  3.0    rewrite of the VB service (GD)
  2021-02  3.1    error queue, 5 attempts instead of retry-forever
  2022-11  3.2    persistent connections
  2024-06  3.4    worker count to ini, 8 -> 16
  2025-10  3.4.2  reply parsing for HCHE (multi-segment ACK)
"""
import configparser
import logging
import random
import socket
import sqlite3
import string
import sys
import threading
import time
from datetime import datetime

log = logging.getLogger("resultpump")

VT, FS, CR = b"\x0b", b"\x1c", b"\x0d"

SCHEMA = """
CREATE TABLE IF NOT EXISTS outbound_queue (
    msg_id        INTEGER PRIMARY KEY,
    endpoint      TEXT NOT NULL,      -- EP-nnn
    accession     TEXT NOT NULL,      -- OBR-3
    result_status TEXT NOT NULL,      -- OBR-25: P, F or C
    priority      TEXT NOT NULL,      -- R, S or C (critical)
    size_kb       REAL NOT NULL,
    body          TEXT NOT NULL,      -- HL7 segments after MSH, CR separated
    verified_at   TEXT NOT NULL,      -- set by the LIS when the result is released
    status        TEXT NOT NULL DEFAULT 'NEW',   -- NEW, CLAIMED, DELIVERED, PARKED
    claimed_at    TEXT
);
CREATE INDEX IF NOT EXISTS ix_queue_status ON outbound_queue (status, verified_at, msg_id);
CREATE TABLE IF NOT EXISTS outbound_log (
    msg_id INTEGER, ctl_id TEXT, endpoint TEXT, accession TEXT,
    result_status TEXT, priority TEXT, size_kb REAL,
    verified_at TEXT, claimed_at TEXT, sent_at TEXT, closed_at TEXT,
    attempt INTEGER, outcome TEXT, ack_code TEXT, queue_status TEXT
);
CREATE TABLE IF NOT EXISTS endpoints (
    endpoint TEXT PRIMARY KEY, client TEXT, host TEXT, port INTEGER,
    facility TEXT, active INTEGER DEFAULT 1
);
"""


def now():
    return datetime.now().isoformat(sep=" ", timespec="milliseconds")


def new_control_id():
    return "".join(random.choices(string.digits + string.ascii_uppercase, k=7))


class Store:
    """Queue tables. sqlite3 on a workstation, SQL Server (ODBC) in production.
    Keep statements to what both accept: '?' parameters, no LIMIT or TOP."""

    COLS = ("msg_id", "endpoint", "accession", "result_status", "priority",
            "size_kb", "body", "verified_at")

    def __init__(self, dsn):
        self.dsn = dsn
        self.local = threading.local()

    def db(self):
        if not hasattr(self.local, "conn"):
            self.local.conn = sqlite3.connect(self.dsn, timeout=30)
        return self.local.conn

    def create(self):
        self.db().executescript(SCHEMA)
        self.db().commit()

    def recover(self):
        """Anything left CLAIMED by a previous run goes back in the queue."""
        cur = self.db().execute(
            "UPDATE outbound_queue SET status='NEW', claimed_at=NULL WHERE status='CLAIMED'")
        self.db().commit()
        return cur.rowcount

    def endpoints(self):
        rows = self.db().execute(
            "SELECT endpoint, host, port, facility FROM endpoints WHERE active=1")
        return {r[0]: (r[1], r[2], r[3]) for r in rows}

    def claim_next(self):
        """Oldest verified result first. Returns a dict, or None if nothing waits."""
        db = self.db()
        while True:
            row = db.execute(
                "SELECT " + ", ".join(self.COLS) + " FROM outbound_queue "
                "WHERE status='NEW' ORDER BY verified_at, msg_id").fetchone()
            if row is None:
                return None
            stamp = now()
            cur = db.execute(
                "UPDATE outbound_queue SET status='CLAIMED', claimed_at=? "
                "WHERE msg_id=? AND status='NEW'", (stamp, row[0]))
            db.commit()
            if cur.rowcount == 1:
                msg = dict(zip(self.COLS, row))
                msg["claimed_at"] = stamp
                return msg
            # another worker got it, go round again

    def log_attempt(self, msg, ctl_id, sent_at, closed_at, attempt, outcome, ack_code, queue_status):
        self.db().execute(
            "INSERT INTO outbound_log VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (msg["msg_id"], ctl_id, msg["endpoint"], msg["accession"], msg["result_status"],
             msg["priority"], msg["size_kb"], msg["verified_at"], msg["claimed_at"],
             sent_at, closed_at, attempt, outcome, ack_code, queue_status))
        self.db().commit()

    def finish(self, msg, status):
        self.db().execute("UPDATE outbound_queue SET status=? WHERE msg_id=?",
                          (status, msg["msg_id"]))
        self.db().commit()


class Endpoint:
    """One client connection. The lock keeps the link single file, so results
    go out in the order they were claimed."""

    def __init__(self, code, host, port, facility, ack_timeout):
        self.code = code
        self.addr = (host, port)
        self.facility = facility
        self.ack_timeout = ack_timeout
        self.lock = threading.Lock()
        self.sock = None

    def connect(self):
        self.sock = socket.create_connection(self.addr, timeout=self.ack_timeout)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)

    def close(self):
        if self.sock is not None:
            try:
                self.sock.close()
            finally:
                self.sock = None

    def exchange(self, payload):
        """Send one framed message, return the reply text. Raises OSError
        (socket.timeout included) if no reply arrives in ack_timeout seconds."""
        if self.sock is None:
            self.connect()
        self.sock.settimeout(self.ack_timeout)
        self.sock.sendall(VT + payload + FS + CR)
        buf = b""
        while not buf.endswith(FS + CR):
            chunk = self.sock.recv(65536)
            if not chunk:
                raise ConnectionError("closed by peer")
            buf += chunk
        return buf.strip(VT + FS + CR).decode("utf-8", "replace")


def build_message(msg, ctl_id, facility):
    msh = "|".join(["MSH", "^~\\&", "BRLLIS", "BALCONES", facility, msg["endpoint"],
                    datetime.now().strftime("%Y%m%d%H%M%S"), "", "ORU^R01^ORU_R01",
                    ctl_id, "P", "2.5.1"])
    return (msh + "\r" + msg["body"]).encode("utf-8")


def ack_code(reply):
    for seg in reply.split("\r"):
        if seg.startswith("MSA|"):
            return seg.split("|")[1]
    return None


class Metrics:
    """Feeds the NOC dashboard tile 'Result send time (p95)'."""

    def __init__(self):
        self.lock = threading.Lock()
        self.samples = []

    def add(self, claimed_at, closed_at):
        d = datetime.fromisoformat(closed_at) - datetime.fromisoformat(claimed_at)
        with self.lock:
            self.samples.append(d.total_seconds())

    def p95(self):
        with self.lock:
            s = sorted(self.samples)
            self.samples = []
        return s[int(0.95 * (len(s) - 1))] if s else None


class Worker(threading.Thread):

    def __init__(self, n, store, endpoints, cfg, metrics, stopping):
        super().__init__(name="pump-%02d" % n, daemon=True)
        self.store = store
        self.endpoints = endpoints
        self.max_attempts = cfg.getint("pump", "max_attempts")
        self.backoff = cfg.getfloat("pump", "retry_backoff_s")
        self.poll = cfg.getfloat("pump", "poll_interval_s")
        self.metrics = metrics
        self.stopping = stopping

    def run(self):
        while not self.stopping.is_set():
            msg = self.store.claim_next()
            if msg is None:
                self.stopping.wait(self.poll)
                continue
            try:
                self.deliver(msg)
            except Exception:
                log.exception("msg %s", msg["msg_id"])
                self.store.finish(msg, "PARKED")

    def deliver(self, msg):
        ep = self.endpoints[msg["endpoint"]]
        with ep.lock:
            for attempt in range(1, self.max_attempts + 1):
                ctl_id = new_control_id()
                payload = build_message(msg, ctl_id, ep.facility)
                sent_at = now()
                try:
                    code = ack_code(ep.exchange(payload))
                except OSError as exc:
                    ep.close()
                    last = attempt == self.max_attempts
                    self.store.log_attempt(msg, ctl_id, sent_at, now(), attempt, "TIMEOUT", "",
                                           "PARKED" if last else "RETRY")
                    log.warning("%s msg %s attempt %d: %s", ep.code, msg["msg_id"], attempt, exc)
                    if not last:
                        time.sleep(self.backoff)
                    continue
                if code is None:
                    log.warning("%s msg %s: reply without MSA", ep.code, msg["msg_id"])
                closed_at = now()
                self.store.log_attempt(msg, ctl_id, sent_at, closed_at, attempt, "ACK",
                                       code or "", "DELIVERED")
                self.store.finish(msg, "DELIVERED")
                self.metrics.add(msg["claimed_at"], closed_at)
                return
            self.store.finish(msg, "PARKED")
            log.error("%s msg %s parked after %d attempts", ep.code, msg["msg_id"], self.max_attempts)


def main(path):
    cfg = configparser.ConfigParser()
    cfg.read(path)
    logging.basicConfig(level=cfg.get("log", "level"),
                        format="%(asctime)s %(threadName)s %(levelname)s %(message)s")
    store = Store(cfg.get("db", "dsn"))
    store.create()
    log.info("recovered %d claimed rows", store.recover())
    timeout = cfg.getfloat("pump", "ack_timeout_s")
    endpoints = {code: Endpoint(code, host, port, fac, timeout)
                 for code, (host, port, fac) in store.endpoints().items()}
    metrics, stopping = Metrics(), threading.Event()
    workers = [Worker(i, store, endpoints, cfg, metrics, stopping)
               for i in range(cfg.getint("pump", "workers"))]
    for w in workers:
        w.start()
    log.info("%d workers, %d endpoints", len(workers), len(endpoints))
    try:
        while True:
            time.sleep(cfg.getfloat("log", "dashboard_interval_s"))
            p95 = metrics.p95()
            if p95 is not None:
                log.info("send time p95 %.1f s", p95)
    except KeyboardInterrupt:
        stopping.set()
        for w in workers:
            w.join(timeout=timeout)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "resultpump.ini")
```
