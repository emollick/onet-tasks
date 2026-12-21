# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACR-2026-07\_SoilDock\_Review.xlsx

[Open the file](output/ACR-2026-07_SoilDock_Review.xlsx) · Excel workbook, 22 KB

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
| Reviewer | Josiah Fernandez |
| Review date | 2026-03-17 |
| Files reviewed | AID-STD-010\_Rev5\_RFID\_Application\_Standard.pdf<br>SoilDock\_2.4.0-rc2\_Release\_Notes.docx (submitted March 13, 2026)<br>soildock\_edge.py (2.4.0-rc2)<br>soildock\_publish.py (no version of its own)<br>soildock.prod.yaml (Tifton, dated March 13, 2026)<br>TIF\_reader\_settings\_2026-03-12.json (3 readers, … |

**Sheet: Checklist**

| Checklist |   |   |   |   |   |
|---|---|---|---|---|---|
| Result: C conforms, N does not conform, X covered by exception, NA not applicable |   |   |   |   |   |
| No. | Class | Requirement | Result | Evidence | Finding or exception no. |
| 5  Application structure |   |   |   |   |   |
| ARC-01 | B | Reader access through shared library | N | soildock\_edge.py lines 211-223, stack\_light(): requests.put to https://&lt;reader&gt;/api/v1/device/gpos. The dock door light is switched over HTTP straight to the reader, not through alu\_device. Reads, link and photo-eye input do use alu\_device (lines 122-141). | F-01 |
| ARC-02 | A | No direct database access | X | soildock\_edge.py lines 65-88, CartLookup reads LinenTrak directly. EX-2025-019 covers TIF, is open and runs to June 30, 2026. Conditions: account svc\_soildock\_ro and readonly=True (line 79); v\_cart\_customer only (line 81); Encrypt=yes, TrustServerCertificate=no (line 73); timeout\_s 2 … | EX-2025-019 |
| ARC-03 | B | Filtering at the edge | C | soildock\_publish.py lines 50-77: only cart-arrival, cart-count and legacy-tag are built. Broker capture: all 26 messages are one of those three. Single reads do reach the central log because of the DEBUG level; LOG-02 covers logged reads, so that is recorded there (F-09). |   |
| ARC-04 | B | Site values in configuration | N | soildock\_edge.py line 35: RSSI\_FLOOR\_DBM = -62 is in code, used on lines 190 and 253. The comment says Valdosta was -67, so it changes by site. Reader names, hosts, read points and timers are in soildock.prod.yaml. The fixed time offset is under EVT-02 (F-05). | F-02 |
| ARC-05 | B | Service and health check | C | Release notes section 3: systemd, soildock.service, Restart=always. soildock\_edge.py lines 154-163: health() gives reader link, broker link and queue depth, served on line 143. soildock.prod.yaml line 83: port 8090. |   |
| ARC-06 | B | Shared library versions | C | Release notes section 3: alu\_device 3.2.1 (minimum 3.2.0), alu\_broker 2.1.0 (2.0.3), alu\_common 1.9.2 (1.9.0). |   |
| 6  Tags and encoding |   |   |   |   |   |
| TAG-01 | A | EPC schemes and decoding | C | soildock\_edge.py lines 28-29 and 40-62: headers 0x33 and 0x34, partition 5, 24-bit prefix, 20+38 bits for GRAI and 58 for GIAI, as in the TDS. Prefix 0899471 from soildock.prod.yaml line 13. Broker capture: all 3,103 items are urn:epc:id:grai:0899471 and all carts urn:epc:id:giai:0899471. |   |
| TAG-02 | B | Foreign tags | C | soildock\_edge.py line 62 returns no URI for a foreign tag; line 263 only keeps it to count it. soildock\_publish.py line 68: alu:foreignCount. Broker capture: present on all 10 cart counts (non-zero on messages 8, 17 and 26), and no foreign EPC was published. |   |
| TAG-03 | A | No write, lock or kill | C | soildock\_edge.py and soildock\_publish.py: no write, lock or kill call. alu\_device is used only for link, inventory, reads and the photo-eye input. |   |
| TAG-04 | B | Encoding applications | NA | SoilDock does not encode tags (Release notes section 1; no write call in the code). |   |
| TAG-05 | B | Legacy tags | C | soildock\_edge.py lines 47 and 60-61, soildock\_publish.py lines 72-77. Broker capture messages 4, 9, 16 and 22: 7 tags, all urn:epc:raw:96.xE280... with 24 upper-case hex digits. |   |
| 7  Readers |   |   |   |   |   |
| RDR-01 | A | Radiated power | N | Reader power sheet. TIF-SOIL-PTL-04 ports 1 and 2: 29.0 dBm at the antenna with 8.5 dBi gain is 37.5 dBm EIRP, 1.5 dB over the limit. The other 10 ports are within both limits. Region is FCC 902-928 MHz on all three readers. | F-03 |
| RDR-02 | B | Reader settings profile | C | Reader settings export: PTL-03 and PTL-04 are S1, dual target, dense reader M4, 128. TUN-1 is S2, single target, dense reader M4, 512. The code does not override them (soildock\_edge.py line 121). |   |
| RDR-03 | B | Firmware | C | Reader settings export: all three are Impinj R700 on 8.3.0, which is on the approved list. EX-2025-006 is closed, covers Valdosta only and is not needed. |   |
| RDR-04 | B | Time source | C | Reader settings export: ntp1 and ntp2.alapahalinen.com on all three readers. |   |
| RDR-05 | A | Reader hardening | C | Reader settings export, all three readers: default password changed; HTTP, Telnet and FTP off; LLRP TLS on 5085; plain LLRP off. soildock.prod.yaml lines 19-20, 29-30 and 39-40 connect on 5085 with TLS. |   |
| RDR-06 | C | Reader names | N | Reader settings export and soildock.prod.yaml line 36: TIF-SOIL-TUN-1 has a one-digit number. TIF-SOIL-PTL-03 and TIF-SOIL-PTL-04 are right. | F-04 |
| RDR-07 | B | Keepalive and link alarm | C | soildock.prod.yaml lines 49-50: keepalive 10 s, alarm 60 s. soildock\_edge.py lines 167-184. Release notes section 5: with the door 3 cable pulled on March 11, the alarm came up after 60 seconds. |   |
| RDR-08 | B | Handheld applications | NA | No handheld in this release (Release notes section 1; soildock.prod.yaml lists two portals and a tunnel). |   |
| 8  Events |   |   |   |   |   |
| EVT-01 | A | EPCIS format | C | soildock\_publish.py lines 33-47 and 182. Broker capture: all 26 messages hold one event with every field the standard lists. |   |
| EVT-02 | B | Event time | N | soildock\_publish.py lines 25-26 and 40: eventTimeZoneOffset is fixed at -05:00. Tifton has been on daylight time (-04:00) since March 8. Broker capture: all 26 messages from March 10 say -05:00. eventTime itself is right (UTC, milliseconds, Z). | F-05 |
| EVT-03 | B | Event vocabulary | C | soildock\_publish.py lines 52, 62 and 74, and Broker capture: type, action, bizStep and disposition match Appendix C for all three events. |   |
| EVT-04 | A | Event identity | N | soildock\_publish.py line 182: \_send() makes a new eventID on every attempt. Broker capture messages 12, 13 and 14: one arrival for cart 31140, same eventTime (18:04:49.748Z), three eventIDs. Release notes section 6 lists the result as a known issue. | F-06 |
| EVT-05 | B | Locations | C | soildock.prod.yaml lines 10, 21, 31 and 41: 00031.100, .103, .104 and .120, as listed for Tifton in Appendix D. Broker capture shows the same. |   |
| EVT-06 | B | One event per pass | C | soildock.prod.yaml line 46: cart\_repeat\_s 600. soildock\_edge.py lines 195-199 apply it across both doors. Broker capture: 10 carts, one arrival and one count each. The extra arrivals for cart 31140 are resends of one event (EVT-04). |   |
| 9  Messaging |   |   |   |   |   |
| MSG-01 | B | Topic names | C | soildock.prod.yaml lines 66-68: alu/tif/soil/soildock/cart-arrival/v1, cart-count/v1 and legacy-tag/v1. Broker capture shows the same. |   |
| MSG-02 | A | Delivery | C | soildock\_publish.py line 184: qos=1; line 99: clean\_session=False. soildock.prod.yaml line 59: client ID soildock-tif, named for the application and site. Other client IDs on the broker are not in the package, so uniqueness rests on the name. Broker capture: QoS 1 throughout. |   |
| MSG-03 | A | Store and forward | C | soildock\_publish.py lines 101-107 and 138-142: SQLite file on disk, committed before submit() returns. soildock.prod.yaml lines 72-73: 72 hours, 10,000 events. Release notes section 4: 110 events an hour x 72 = 7,920, which fits.<br>Note: if every cart had a legacy tag event it would be 144 an … |   |
| MSG-04 | B | Retry | C | soildock.prod.yaml lines 63-64: first retry 2 s, maximum 300 s. soildock\_publish.py line 162 doubles the wait; line 169 sends oldest first. Broker capture messages 13-22: sends 305 s apart at the cap (300 s plus the 5 s ack timeout), then the queue in order. |   |
| MSG-05 | B | Rejected events | N | soildock\_publish.py lines 133-137: an event that fails the schema check is logged as "skipped" and dropped. soildock.prod.yaml lines 65-68 have no dead-letter topic. | F-07 |
| 10  Security and privacy |   |   |   |   |   |
| SEC-01 | A | Secrets in the vault | N | soildock.prod.yaml line 61: broker password in plain text, read by soildock\_publish.py line 95. EX-2025-014 does not cover it: it expired February 28, 2026. Its vault condition also looks past due, since the same file already takes a Tifton secret from the vault (lines 24 and 34). The LinenTrak and … | F-08 |
| SEC-02 | A | Encrypted connections | C | Broker: TLS 1.2 minimum, verify=True (soildock\_publish.py lines 96-98; soildock.prod.yaml line 53). Readers: TLS with the company CA (soildock\_edge.py lines 125-126 and 219). LinenTrak: Encrypt=yes, TrustServerCertificate=no (soildock\_edge.py line 73). |   |
| SEC-03 | B | Service accounts | C | Broker svc\_soildock\_tif (soildock.prod.yaml line 60), LinenTrak svc\_soildock\_ro (line 78), reader API svc\_soildock (soildock\_edge.py line 218). All are service accounts for SoilDock. |   |
| SEC-04 | A | No personal data | C | soildock\_publish.py lines 50-77 and Broker capture: the only customer field is alu:customerNo, which is allowed. Log calls carry reader, cart, EPC, counts and error text, with no names. |   |
| 11  Logging and monitoring |   |   |   |   |   |
| LOG-01 | B | Structured logs | C | soildock\_edge.py lines 277-278: alu\_common jsonlog with app, version, site and collector. soildock.prod.yaml line 90: logs.alapahalinen.com:6514. |   |
| LOG-02 | C | Log level | N | soildock.prod.yaml line 89: level DEBUG. soildock\_edge.py lines 270-272 then log every tag read. | F-09 |
| LOG-03 | B | Metrics | C | soildock.prod.yaml line 86: 60 s. soildock\_edge.py line 269 reads per antenna, line 169 reader link; soildock\_publish.py line 170 queue depth.<br>Note: queue depth is only refreshed when a send is tried, so in an outage the figure reported can be up to 5 minutes old. Setting it in submit() too … |   |
| 12  Release practice |   |   |   |   |   |
| REL-01 | B | Version numbers | C | 2.4.0-rc2 in soildock\_edge.py line 26, soildock.prod.yaml line 5, the release notes title and alu:appVersion in the broker capture. |   |
| REL-02 | B | Unit tests and code review | C | Release notes section 3: soildock\_edge.py 83%, soildock\_publish.py 91%. Reviewed by Malia Reynolds on March 12 (merge request 218); the author is Austin Wheeler. |   |
| REL-03 | A | Read accuracy | C | Release notes section 5: 36 carts, 36 read at the door (100%). Tunnel 11,068 of 11,114 encoded items = 99.59%. The afternoon figure (3,103) matches the broker capture.<br>Note: door 4 was tested at the power that has to come down, so its reads need checking again (F-03). |   |
| REL-04 | B | Rollback | C | Release notes section 7: five steps, back to 2.3.1, kept on tif-edge-02 at /opt/soildock/2.3.1. |   |
| REL-05 | B | Outage test | C | Release notes section 5: broker down 36 min 22 s on March 10; door 3 link down 4 minutes on March 11. Broker capture messages 15-22: the 8 events raised in the outage all arrived, and every cart has its arrival and count. |   |

**Sheet: Reader power**

| Reader power (RDR-01) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row for each enabled antenna port. Limits: 30.0 dBm at the antenna, 36.0 dBm EIRP |   |   |   |   |   |   |   |   |
| Reader | Port | Transmit power, dBm | Cable loss, dB | At antenna, dBm | Antenna gain, dBi | EIRP, dBm | Within limits? (Y/N) | Highest transmit setting allowed, dBm |
| TIF-SOIL-PTL-03 | 1 | 30 | 1.2 | 28.8 | 6 | 34.8 | Y | 31.2 |
| TIF-SOIL-PTL-03 | 2 | 30 | 1.2 | 28.8 | 6 | 34.8 | Y | 31.2 |
| TIF-SOIL-PTL-03 | 3 | 30 | 1.8 | 28.2 | 6 | 34.2 | Y | 31.8 |
| TIF-SOIL-PTL-03 | 4 | 30 | 1.8 | 28.2 | 6 | 34.2 | Y | 31.8 |
| TIF-SOIL-PTL-04 | 1 | 30 | 1 | 29 | 8.5 | 37.5 | N | 28.5 |
| TIF-SOIL-PTL-04 | 2 | 30 | 1 | 29 | 8.5 | 37.5 | N | 28.5 |
| TIF-SOIL-PTL-04 | 3 | 29 | 2 | 27 | 8.5 | 35.5 | Y | 29.5 |
| TIF-SOIL-PTL-04 | 4 | 29 | 2 | 27 | 8.5 | 35.5 | Y | 29.5 |
| TIF-SOIL-TUN-1 | 1 | 27 | 0.8 | 26.2 | 5.5 | 31.7 | Y | 30.8 |
| TIF-SOIL-TUN-1 | 2 | 27 | 0.8 | 26.2 | 5.5 | 31.7 | Y | 30.8 |
| TIF-SOIL-TUN-1 | 3 | 27 | 0.8 | 26.2 | 5.5 | 31.7 | Y | 30.8 |
| TIF-SOIL-TUN-1 | 4 | 28.5 | 0.8 | 27.7 | 5.5 | 33.2 | Y | 30.8 |
| Transmit power, cable loss and gain are from the reader settings export of March 12, 2026. |   |   |   |   |   |   |   |   |
| Highest setting = the lower of 30.0 and (36.0 - gain), plus cable loss. It is the ceiling under RDR-01, not a setting to raise the other ports to. |   |   |   |   |   |   |   |   |
| TIF-SOIL-PTL-04 ports 1 and 2 have to come down from 30.0 to 28.5 dBm or lower. See F-03. |   |   |   |   |   |   |   |   |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One row for each result of N |   |   |   |   |   |   |
| Finding | Requirement | Class | Location | What was found | Correction needed | Due |
| F-01 | ARC-01 | B | soildock\_edge.py<br>stack\_light(), lines 211-223<br>import, line 19<br>soildock.prod.yaml<br>lines 24 and 34 (api\_secret) | The green light is switched with an HTTP PUT straight to the reader (/api/v1/device/gpos). That is a second connection to the reader outside alu\_device. The standard counts outputs as reader access. | 1. Switch the light with set\_gpo in alu\_device, on the ReaderAdapter already held in self.readers. The 3.2.1 you ship has it.<br>2. Add the reader to self.readers before start\_inventory(). It is added after it now (lines 141-142), so an early read would not find it.<br>3. Keep the rule that a light … | Before resubmission |
| F-02 | ARC-04 | B | soildock\_edge.py<br>line 35<br>used on lines 190 and 253 | The RSSI floor is a constant in code (-62 dBm). It was changed from the Valdosta value of -67 for Tifton, so this build would carry the Tifton floor to any other site. One value also serves both doors and the tunnel. | 1. Add rssi\_floor\_dbm to each reader in soildock.prod.yaml. Start all three at the value that was tested (-62).<br>2. Use rc\["rssi\_floor\_dbm"\] on lines 190 and 253.<br>3. Delete the constant and its comment. Valdosta keeps -67 in its own file. | Before resubmission |
| F-03 | RDR-01 | A | TIF-SOIL-PTL-04 (door 4)<br>antenna ports 1 and 2<br>(left low, left high)<br>Reader power sheet, rows 9-10 | Transmit 30.0 dBm less 1.0 dB cable loss is 29.0 dBm at the antenna. With the 8.5 dBi AP-909L that is 37.5 dBm EIRP. The limit is 36.0 dBm, so both ports are 1.5 dB over (47 CFR 15.247). Door 3 runs at the same transmit setting but has 6.0 dBi antennas. | 1. Set ports 1 and 2 to 28.5 dBm or lower. 28.5 gives exactly 36.0 dBm EIRP. This is a setting on the reader, not in the code, and should be done now rather than with the next build.<br>2. Ports 3 and 4 (35.5 dBm EIRP) can stay at 29.0.<br>3. Send a new settings export.<br>4. Recheck door 4 at the … | Before resubmission |
| F-04 | RDR-06 | C | TIF-SOIL-TUN-1<br>reader settings export<br>soildock.prod.yaml line 36 | The number in the reader name has one digit. The standard asks for two. | Rename it TIF-SOIL-TUN-01 on the reader and on soildock.prod.yaml line 36. Logs, metrics, alarms and /health use this name, so update any dashboard that does too. The host name can stay as it is. | Next planned release |
| F-05 | EVT-02 | B | soildock\_publish.py<br>lines 25-26 and 40 | UTC\_OFFSET is fixed at "-05:00". Eastern time went to -04:00 on March 8, 2026. All 26 messages captured on March 10 carry -05:00 and should carry -04:00. It would also be wrong at Dothan, which is on Central time. | 1. Add timezone: America/New\_York under site in soildock.prod.yaml.<br>2. Work the offset out from the time of each event: when.astimezone(ZoneInfo(tz)).isoformat()\[-6:\].<br>3. Delete UTC\_OFFSET.<br>4. Add unit tests for a January date (-05:00) and a July date (-04:00).<br>eventTime is correct. … | Before resubmission |
| F-06 | EVT-04 | A | soildock\_publish.py<br>\_send(), line 182<br>\_event(), lines 33-47 | The eventID is made inside \_send(), so each retry gets a new one. If the broker takes a message but the acknowledgment is lost, the resend looks like a new event.<br>Broker capture messages 12, 13 and 14 are one arrival for cart 31140, sent at 2:04:49, 2:43:29 and 2:48:34 PM with three eventIDs. … | 1. Make the eventID once, in \_event(), so it is in the body saved to the outbox.<br>2. Delete line 182. \_send() publishes the saved body as it is.<br>3. Events already queued by rc2 have no eventID. Empty the outbox before upgrading.<br>4. Add a unit test: fail the first send, and check the second … | Before resubmission |
| F-07 | MSG-05 | B | soildock\_publish.py<br>submit(), lines 133-137<br>soildock.prod.yaml<br>lines 65-68 | An event that fails the schema check is logged as "skipped" and dropped. No dead-letter topic is set up. A cart count could be lost with only a log line to show for it. | 1. Add dead\_letter: alu/tif/soil/soildock/dead-letter/v1 to the topics in soildock.prod.yaml.<br>2. In submit(), when there are problems, put a message in the outbox for that topic with the original event, its kind and the problems list. Do not schema-check it again. Keep the error log.<br>3. Make … | Before resubmission |
| F-08 | SEC-01 | A | soildock.prod.yaml<br>line 61 (broker.password)<br>soildock\_publish.py line 95 | The broker password is in the configuration file in plain text. EX-2025-014, which the file and release notes section 6 rely on, expired on February 28, 2026. The same file already takes the Tifton reader password from the vault (soildock/tif/reader-api), so the reason given for the exception seems … | 1. Put the broker password in the vault, for example at soildock/tif/broker.<br>2. Replace line 61 with secret: and that path. On soildock\_publish.py line 95 use vault.get\_secret(b\["secret"\]) and import vault from alu\_common.<br>3. Change the password. It has gone out in the release package.<br>4. … | Before resubmission |
| F-09 | LOG-02 | C | soildock.prod.yaml line 89<br>soildock\_edge.py lines 270-272 | The production log level is DEBUG. At that level every tag read is logged and sent to the central collector. | Set level: INFO on soildock.prod.yaml line 89. The read line is already a debug call, so it stops with that change. | Next planned release |

**Sheet: Decision**

| Decision |   |   |   |   |   |
|---|---|---|---|---|---|
| Counts fill in from the Checklist. Decision rules are in section 4.4 of the standard |   |   |   |   |   |
| Class | C | N | X | NA | Total |
| A | 9 | 3 | 1 | 0 | 13 |
| B | 21 | 4 | 0 | 2 | 27 |
| C | 0 | 2 | 0 | 0 | 2 |
| Total | 30 | 9 | 1 | 2 | 42 |
| Decision | Not approved |   |   |   |   |
| Basis | Section 4.4 of the standard. Either of these is enough:<br>- Three Class A requirements are N: RDR-01 radiated power (F-03), EVT-04 event identity (F-06) and SEC-01 secrets (F-08).<br>- Four Class B requirements are N, and the limit is three: ARC-01 (F-01), ARC-04 (F-02), EVT-02 (F-05) and MSG-05 … |   |   |   |   |
| Needed before it is submitted again | 1. Class A: F-03, F-06 and F-08 corrected.<br>2. Class B: F-01, F-02, F-05 and F-07 corrected.<br>3. Door 4 read check at the lower power, and a new reader settings export (F-03).<br>4. Broker outage test of 30 minutes or more repeated, with the capture (F-06).<br>5. A new version number, the same … |   |   |   |   |
| Reviewer | Name | Josiah Fernandez | Date | 2026-03-17 |   |
| Auto-ID Architecture | Name |   | Date |   |   |

**Sheet: Exceptions**

| Exceptions on file for SoilDock |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From the Auto-ID exception register, March 16, 2026 |   |   |   |   |   |   |   |   |
| Exception | Requirement | Sites | What is allowed | Conditions | Approved by | Approved | Expires | Status |
| EX-2025-006 | RDR-03 | VLD | R700 readers at Valdosta doors 1 and 2 stay on firmware 7.6.1. | None | Latoya Martin | 2025-04-22 | 2025-10-31 | Closed |
| EX-2025-014 | SEC-01 | TIF | Broker password in the SoilDock configuration file while Tifton is set up on the vault. | File readable only by the service account. Vault used once Tifton is set up. | Mark Webb | 2025-11-18 | 2026-02-28 | Expired |
| EX-2025-019 | ARC-02 | VLD, TIF | SoilDock looks up the customer number for a cart directly in LinenTrak until the cart topic is ready. | Read-only account. View v\_cart\_customer only. Encrypted connection. Timeout of 2 seconds or less. Dock keeps running if LinenTrak is down. | Glenda Wood | 2025-12-09 | 2026-06-30 | Open |
