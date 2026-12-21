# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TrayTrace\_3.2.0\_verification\_report.docx

[Open the file](output/TrayTrace_3.2.0_verification_report.docx) · Word document, 46 KB

| To       | Sean Taylor, Enterprise Architect, and Betty King, Manager, Supplier Integration, Pike Lake Orthopaedics    |
|----------|-------------------------------------------------------------------------------------------------------------|
| From     | Vikram Jenkins, RFID Systems, Maumee Instrument Logistics. The application was written by Joe Rojas.        |
| Date     | Friday, October 23, 2026 Verifier's signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |
| Workbook | TrayTrace_3.2.0_verification_workbook.xlsx: evidence for all 45 requirements, calculations, withheld list   |

#### 1 Decision

**No feed can be connected on November 9 on release 3.2.0.** All five can still be connected that day on a corrected release, 3.2.1. For that, 3.2.1 must be on your staging Gateway by 6:30 am on Wednesday, October 28, and our verification of it must reach you on Tuesday, November 3. There is no spare day after that: section 3.9 gives Pike Lake November 4, 5 and 6 to accept it.

Of the 45 requirements, 28 conform, 1 conforms under deviation, 15 do not conform and 1 is not demonstrated. Ten of the 16 not met hold up every feed.

| **Feed**              | **On 3.2.0** | **Also holds up this feed** | **Least to do for this feed by October 28, besides the shared work**                                    | **On 3.2.1, Nov 9** |
|-----------------------|--------------|-----------------------------|---------------------------------------------------------------------------------------------------------|---------------------|
| **COM** commissioning | No           | T-02                        | Correct the trauma prefix. Refuse zero-filled serials. Stop locking tray tags permanently.              | Yes, if verified    |
| **RCV** receiving     | No           | R-02, R-03, C-01            | Raise DD1 to 31.25 dBm and take out the second-look boost. Make the 120-second repeat suppression work. | Yes, if verified    |
| **PRC** processing    | No           | E-03                        | Replace two values that are not in the CBV with our own URIs.                                           | Yes, if verified    |
| **PCK** packing       | No           | None                        | Nothing more, but half of the case events would be kept back at first (section 5).                      | Yes, if verified    |
| **SHP** shipping      | No           | R-01, R-03, C-01            | Take out the second-look boost. Make the 120-second repeat suppression work.                            | Yes, if verified    |

**Shared work, needed before any feed (A-06, I-02, I-03, I-04, E-04, D-01, D-02, D-04, O-03, O-06).** Give each event one ID for life. Keep retrying without an operator. Refuse to start on a wrong settings file. Send the right time zone offset. Enlarge the buffer. Load the withheld list. Repeat the power-loss test on the new release. All of it, and the feed work above, is due on staging by October 28.

**The shipping door is over the FCC limit now.** When a count is short, DD2 goes up to 37.1 dBm EIRP by calculation; the limit is 36.0. This is live radio at our site, so it cannot wait for 3.2.1 or for your decision. Maumee must add second_look_db: 0 under capture in traytrace.yaml and restart the service today. Release 3.2.0 reads that key, so no code change is needed.

**What we need from Pike Lake**

1.  By Tuesday, October 27: confirm that two changes do not count as a new release under section 3.9. One is switching gateway.host from staging to production on November 9. The other is updating the withheld list. We have assumed they do not; otherwise each would need another 72 hours on staging.

2.  By October 27: tell us which Gateway answers mean "invalid event". We have assumed 400 and 422.

3.  By 8 am on Tuesday, November 3: send the staging capture for October 28 to November 2.

4.  By Friday, November 6: decide the first deviation request in section 4.

#### 2 What is not met

Class is in brackets. Lines are those of the 3.2.0 files. "Capture" is the staging file by line number; "log" is the commissioning log by seq.

| **No.**      | **Feeds** | **What we found**                                                                                                                                                                        | **Evidence**                                                             |
|--------------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| **D-01** (1) | All       | A retry goes out under a new event ID. 91 events were accepted two or three times, 104 extra in all.                                                                                     | event_publisher.py:251-252. Capture lines 560 and 566                    |
| **D-04** (1) | All       | After 12 attempts, about 47 minutes, an event is parked until an operator sends it. It happened on September 14: 212 events. A 401, 403 or 404 answer also drops an event for good.      | event_publisher.py:93-100, :271-272; traytrace.yaml:95; ticket TT-234    |
| **I-02** (1) | All       | Trauma trays are encoded with prefix 0852004; Annex A has 085200417. All 427 live trauma trays carry the wrong GRAI.                                                                     | traytrace.yaml:12; epc_codec.py:70-74. Log seq 11326                     |
| **I-03** (1) | All       | Zero-filled serials lose their zeros: 001875 is written as 1875. 192 live trays. Such serials need GRAI-170.                                                                             | epc_codec.py:95, :102. Log seq 12354                                     |
| **I-04** (1) | All       | As a result, 11 pairs of live trays share an EPC.                                                                                                                                        | Log seq 11069 and 11424; workbook, "Shared EPCs"                         |
| **R-01** (1) | SHP       | The second look adds 1.5 dB that is not in the settings file. DD2 reaches 37.1 dBm EIRP on antennas 1-2 and 36.6 on 3-4.                                                                 | capture_service.py:112-115; traytrace.yaml:28; MIL-IT-031 section 4      |
| **R-02** (2) | RCV       | At ordinary power DD1 radiates 34.4 dBm (near side) and 34.0 (far side). The floor is 35.0.                                                                                              | capture_service.py:107; traytrace.yaml:20; MIL-IT-031 section 4          |
| **C-01** (2) | RCV, SHP  | 1,726 of 3,011 receiving and shipping events repeat a tray already reported 5 to 38 seconds earlier. The file says dedup_window_s, the code reads dedupe_window_s and falls back to 5 s. | traytrace.yaml:69; capture_service.py:69-78. Capture lines 2832 and 2845 |
| **R-03** (2) | RCV, SHP  | Doors run S1. DEV-0124 allows it only with 120 s suppression, so it is not in force.                                                                                                     | traytrace.yaml:21, :29, :69; register DEV-0124                           |
| **A-06** (2) | All       | The application starts with settings missing and with a key it does not know. C-01 and R-01 went unseen for this reason.                                                                 | capture_service.py:34-41, :69, :112                                      |
| **E-03** (2) | PRC       | "decontaminating" (667 events) and "awaiting_parts" (15) are not CBV 2.0 values. Production would reject them; staging does not check.                                                   | event_publisher.py:181, :189. Capture line 2175                          |
| **E-04** (2) | All       | Every event says -05:00. Fort Wayne was on -04:00. The UTC times are right.                                                                                                              | traytrace.yaml:7; event_publisher.py:149                                 |
| **D-02** (2) | All       | The busiest hour created 379 events, so 72 hours needs 27,288 rows. The buffer has 16,000, or 42 hours.                                                                                  | traytrace.yaml:94; workbook, "Buffer"                                    |
| **O-03** (2) | All       | The heartbeat goes every 5 minutes, but its unsent count leaves out parked events.                                                                                                       | event_publisher.py:66-68, :295                                           |
| **T-02** (2) | COM       | Tray tags have been locked permanently since build 3.1.0: 878 live trays. DEV-0131 covers case labels only. This also explains KI-14: all 27 tags that refused a rewrite had this lock.  | commissioning.py:32 (0xFC2B0); log, lock_payload; workbook, "Lock"       |
| **O-06** (2) | All       | Not demonstrated. The power-loss test was run on 3.1.4.                                                                                                                                  | Self-assessment, "Tests" row 10, TST-31                                  |

#### 3 Corrections in 3.2.1

All of these go in together, because several are safe only with another. Nothing else should go in. The release must keep a 3.2.x number: DEV-0124 does not cover 3.3.

| **Change**                                                                              | **Closes**       | **Effect on other requirements**                                                                                                                                     |
|-----------------------------------------------------------------------------------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Assign the event ID when the event enters the outbox.                                   | D-01             | Must go in with the next row. Without it, more retries mean more duplicates.                                                                                         |
| Retry without limit, at most 15 minutes apart. Only an "invalid event" answer is final. | D-04, O-03       | Events once parked now stay in the buffer and count toward D-02 and D-03.                                                                                            |
| Check every settings key. Refuse to start on a missing or unknown one.                  | A-06             | The file must be corrected in the same release, or the service will not start.                                                                                       |
| dedupe_window_s: 120, and measure the window from the last read, not the last event.    | C-01, R-03       | Brings DEV-0124 into force. With the key alone, a tray parked over 120 s still gives a second event. At the benches, a tray put back within 120 s gives no new read. |
| second_look_db: 0.0. DD2 stays at 28.0 dBm.                                             | R-01             | DD2 then radiates 35.1 to 35.6 dBm, inside both limits.                                                                                                              |
| DD1 tx_power_dbm: 31.25.                                                                | R-02             | DD1 then radiates 35.25 to 35.65 dBm. If the 1.5 dB boost stayed, DD1 would reach 36.9 and break R-01.                                                               |
| Prefix 085200417. Refuse serials that begin with zero.                                  | I-02, I-03, I-04 | New tags only; existing ones go on the withheld list. About 9% of trays cannot be tagged until GRAI-170 is ready (section 5).                                        |
| Lock payload 0xFC2A0.                                                                   | T-02             | New tags only. A permanent lock cannot be undone.                                                                                                                    |
| Time zone America/Indiana/Indianapolis in place of a fixed offset.                      | E-04             | A fixed -04:00 would be wrong from November 1.                                                                                                                       |
| max_rows: 30000.                                                                        | D-02             | Without the repeats the busiest hour is 211 events, or 15,192 rows. 16,000 would pass by only 5%.                                                                    |
| Own-namespace URIs for the two values.                                                  | E-03             | Staging cannot prove this one. We will compare every value with the CBV list.                                                                                        |
| Repeat TST-31 on 3.2.1, cutting power to server and readers.                            | O-06             | Nothing in the source retries a reader that is slow to return (capture_service.py:199-200).                                                                          |

**Dates**

| **When**             | **What**                                                                                                                                                    |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mon-Tue, Oct 26-27   | Joe Rojas makes and bench-tests the changes. The files hold no estimate for this work. We have assumed two days are enough; if not, every later date moves. |
| Wed, Oct 28, 6:30 am | 3.2.1 on staging with the withheld list loaded. Power-loss, 90-minute outage and door tests follow during the capture.                                      |
| Sat, Oct 31, 6:30 am | 72 hours complete. Capture goes on to Monday, November 2, 6 pm, to show the offset on both sides of the November 1 clock change.                            |
| Tue, Nov 3           | We verify 3.2.1 and send you the result.                                                                                                                    |
| Wed-Fri, Nov 4-6     | Pike Lake's three business days.                                                                                                                            |
| Mon, Nov 9           | Connection. Outbox emptied of staging events first. Each working day lost before this moves it by one working day.                                          |

#### 4 Deviations

**In force:** DEV-0117 covers A-02 until December 31, 2026. **Not in force:** DEV-0124, until C-01 is corrected. DEV-0109 (24-hour buffer) was for 3.1.x and expired on September 30, although the register still shows it as Approved. DEV-0131 is in force for case labels but does not reach tray tags.

**We ask for two.** Neither is against a Class 1 requirement.

1.  **T-02, permanent lock on tray tags already applied by builds 3.1.0 to 3.2.0.** 566 live trays, plus any tagged before 3.2.1 goes in. Their EPCs are right and the lock cannot be undone, so replacing them now would not improve tracing. Condition: no new permanent locks, and a new tag when the tray is next re-identified. Until October 31, 2027. Your ten business days end on November 6. COM needs this only if you apply T-02 to tags from earlier releases.

2.  **A-02, extension of DEV-0117 to March 31, 2027.** It would otherwise lapse seven weeks after connection. Not needed for November 9.

#### 5 Withheld list

The workbook lists 585 of the 2,218 live trays, on 574 EPCs. Release 3.2.0 has no list loaded, so it is sending events for these trays. We will reissue the list from the log on October 28 and again before connection.

| **Trays** | **Why**                                                | **What will be done to the tag**                 | **From**            |
|-----------|--------------------------------------------------------|--------------------------------------------------|---------------------|
| 141       | Trauma, wrong prefix                                   | Rewrite with the right prefix                    | 3.2.1               |
| 243       | Trauma, wrong prefix, EPC locked permanently           | New tag with the right prefix                    | 3.2.1               |
| 192       | Zero-filled serial (43 of them also trauma)            | New tag, GRAI-170                                | No date yet         |
| 9         | Sound tag, but a zero-filled tray carries the same EPC | None. Comes off when the other tray is put right | With the other tray |

**Zero-filled trays need different tags.** GRAI-170 takes 176 bits of EPC memory. The Monza R6 tags we use have 96; that is from our knowledge of the chip and should be checked with the supplier. We also have to add GRAI-170 to the encoder and the read-back. Until then these trays stay on the list, and new ones are refused at the bench. We propose to give you a date for this with the November 3 result.

**The list weighs most on packing.** One event covers a whole case, and it is kept back if any tray in the case is listed. Over the three days that was 136 of 254 cases, including 217 sound trays. On the other feeds it is about a quarter of receiving, processing and shipping events. From October 28 we propose to pack listed trays in cases of their own and to retag trauma trays as they pass through. If this gap is too large for you, hold PCK back and connect the other four. The application has no switch for a single feed, so the Gateway would have to set PCK events aside without answering 4xx.

#### 6 Where this differs from the self-assessment

Joe's matrix uses Rev C numbers, so it does not cover A-06, I-06, R-02 and D-04. On the other 41 we differ on 14. Thirteen he passed or put under deviation and we find not met: I-02, I-03, I-04, T-02, R-01, R-03, C-01, E-03, E-04, D-01, D-02, O-03 and O-06. The other goes the opposite way: he failed **E-02** because unpacking events list no children. EPCIS allows an empty list on an AggregationEvent DELETE; it means the whole case was emptied. E-02 conforms, and ticket TT-231 (three days) should stay out of 3.2.1.

#### 7 Limits of this verification

We worked from the files and did not inspect the readers, the tags or the live server. The in-house libraries mil_llrp and mil_io, and the code that starts the benches, were not among the files. The RF figures rest on the losses and gains in MIL-IT-031 and on the readers hopping over at least 50 channels. The GS1 standards and 47 CFR 15.247 were applied from working knowledge.

#### 8 Requirements met

28 conform and one, A-02, conforms under deviation. Class is in brackets. The workbook gives the full evidence, and ten observations that change no verdict.

| **No.**      | **Finding**                                                  | **Evidence**                                                   |
|--------------|--------------------------------------------------------------|----------------------------------------------------------------|
| **A-01** (2) | Three layers, calls one way only                             | capture_service.py:22-24; commissioning.py:23-24               |
| **A-02** (2) | One Impinj parameter in the capture layer, under DEV-0117    | capture_service.py:30, :107, :115                              |
| **A-03** (2) | LLRP 1.1 over TLS                                            | reader_adapter.py:17, :21, :74; capture_service.py:198         |
| **A-04** (3) | Read points and addresses come from the settings file        | traytrace.yaml:16-64; capture_service.py:183-184               |
| **A-05** (2) | The Gateway is the only path to Pike Lake                    | event_publisher.py:255-261, :290-296; MIL-IT-031 section 2     |
| **I-01** (1) | GRAI on all 1,313 trays in the capture, SSCC on all cases    | epc_codec.py:133-143; capture                                  |
| **I-05** (2) | Filter 0 for GRAI, 2 for SSCC                                | epc_codec.py:18-19                                             |
| **I-06** (3) | Undecodable tags logged as raw URI, not sent                 | capture_service.py:126-131, :160-164                           |
| **T-01** (2) | EPC read back and compared before the lock                   | commissioning.py:94-108; log, 10 VERIFY_FAIL rows unlocked     |
| **T-03** (2) | Own password for each tag, not stored or logged              | commissioning.py:41-50, :110-115                               |
| **T-04** (2) | Kill password zero and locked                                | commissioning.py:34, :104-106                                  |
| **T-05** (3) | TID recorded on 2,369 of 2,369 rows                          | Log, tid                                                       |
| **R-04** (2) | FCC region checked on connection                             | reader_adapter.py:80-82                                        |
| **R-05** (3) | Dense-reader mode on all six readers                         | traytrace.yaml:22, :30, :38, :46, :54, :62                     |
| **C-02** (2) | Doors read only during a pass                                | capture_service.py:106, :212-214                               |
| **C-03** (3) | Count compared, difference shown and logged                  | capture_service.py:118-122                                     |
| **C-04** (2) | Read time used; clocks within a second                       | reader_adapter.py:83-85, :110; MIL-IT-031 section 8            |
| **E-01** (2) | EPCIS 2.0 JSON-LD                                            | event_publisher.py:239-246                                     |
| **E-02** (1) | Event types and actions right on all 4,971 lines             | event_publisher.py:159-211; capture                            |
| **E-05** (1) | SGLNs equal Annex B; no business location on shipping events | traytrace.yaml:23-64; capture                                  |
| **E-06** (2) | Loan order on 3,057 of 3,057 events                          | Capture, bizTransactionList                                    |
| **E-07** (2) | Six error declarations, each repeating its original          | event_publisher.py:218-231; capture line 2335 repeats 2227     |
| **D-03** (1) | Full buffer stops capture and raises the alarm               | event_publisher.py:70-76, :112-116; capture_service.py:219-224 |
| **D-05** (3) | Capture reference stored                                     | event_publisher.py:84-87, :270                                 |
| **D-06** (1) | TLS 1.2, server checked, client certificate presented        | capture_service.py:54-61; traytrace.yaml:86-90                 |
| **O-01** (1) | Secrets come from the environment                            | commissioning.py:43; capture_service.py:60                     |
| **O-02** (3) | Logs kept 90 days                                            | traytrace.yaml:108; capture_service.py:45-47                   |
| **O-04** (3) | Name and release on every event                              | Capture, mil:app                                               |
| **O-05** (3) | Three time sources                                           | MIL-IT-031 section 8                                           |

## TrayTrace\_3.2.0\_verification\_workbook.xlsx

[Open the file](output/TrayTrace_3.2.0_verification_workbook.xlsx) · Excel workbook, 680 KB

**Sheet: Summary**

| TrayTrace 3.2.0: verification against PLO-STD-4120 Rev D |   |   |   |   |   |
|---|---|---|---|---|---|
| Maumee Instrument Logistics, site FW1. Result as of Friday, October 23, 2026. Supports the Word report of the same name. |   |   |   |   |   |
| Verdicts |   |   |   |   |   |
| Verdict | Class 1 | Class 2 | Class 3 | Total |   |
| Conforms | 6 | 13 | 9 | 28 |   |
| Conforms under deviation | 0 | 1 | 0 | 1 |   |
| Does not conform | 6 | 9 | 0 | 15 |   |
| Not demonstrated | 0 | 1 | 0 | 1 |   |
| All requirements | 12 | 24 | 9 | 45 |   |
| Can the feed be connected on November 9? |   |   |   |   |   |
|   | COM | RCV | PRC | PCK | SHP |
| Class 1 and 2 requirements that bear on it | 33 | 32 | 29 | 32 | 32 |
| Of those, not met on 3.2.0 | 11 | 13 | 11 | 10 | 13 |
| On 3.2.0 as it stands | No | No | No | No | No |
| Expected on 3.2.1, if it verifies and the dates hold | Yes | Yes | Yes | Yes | Yes |
| Sheets |   |   |   |   |   |
| Sheet | What it holds |   |   |   |   |
| Verdicts | All 45 requirements: verdict, evidence, reason, and the self-assessment beside it |   |   |   |   |
| Feeds | Which requirement bears on which feed and whether it is met |   |   |   |   |
| Corrections | For each requirement not met: the change, its effect on other requirements, the check |   |   |   |   |
| Deviations | Every register entry tested against section 3.5, and the two requests |   |   |   |   |
| Dates | Working back from November 9 |   |   |   |   |
| RF | R-01, R-02: EIRP for all 14 antennas, 3.2.0 and proposed |   |   |   |   |
| Buffer | D-02: events created in each clock hour |   |   |   |   |
| Repeats | C-01: repeats at the dock doors |   |   |   |   |
| Resends | D-01: the 91 events accepted more than once |   |   |   |   |
| Retry | D-04: time until an event is parked |   |   |   |   |
| Encoding | I-02, I-03: worked encodings and counts |   |   |   |   |
| Shared EPCs | I-04: the 11 pairs |   |   |   |   |
| Lock | T-02: payload bits and the 27 tags that refused a rewrite |   |   |   |   |
| Event content | E-02 to E-06: values sent, counted |   |   |   |   |
| Withheld list | 585 trays, as section 3.7 asks |   |   |   |   |
| Observations | Points that do not change a verdict |   |   |   |   |
| Event index | All 4,971 lines of the staging capture, classified. The counts above are formulas on this sheet |   |   |   |   |
| Files verified |   |   |   |   |   |
| Source, release 3.2.0: reader\_adapter.py, capture\_service.py, commissioning.py, event\_publisher.py, epc\_codec.py. Line numbers count from 1 in those files. |   |   |   |   |   |
| Settings: traytrace.yaml, last change 12 October 2026. |   |   |   |   |   |
| Capture: gateway\_staging\_capture\_FW1\_2026-10-13\_to\_15.jsonl. "Line" is the line number in that file. |   |   |   |   |   |
| Commissioning log: commissioning\_log\_FW1\_2026-10-16.csv, seq 10001 to 12369. "Seq" is its first column. The last row is dated 15 October. |   |   |   |   |   |
| Architecture: MIL-IT-031 issue 6. Register extract of 16 October 2026. Self-assessment of 16 October 2026 (shown for comparison, not used as evidence). |   |   |   |   |   |
| CBV 2.0, EPCIS 2.0, the Tag Data Standard and 47 CFR 15.247 were applied from working knowledge; their texts were not among the files. |   |   |   |   |   |

**Sheet: Verdicts**

| Verdict and evidence for each requirement |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| The self-assessment used Rev C numbers. Columns I to L set it against Rev D. |   |   |   |   |   |   |   |   |   |   |   |
| No. | Requirement (short form) | Class | Evidence | Feeds it bears on | Verdict | Evidence found | Reason | Rev C no. | J. Rojas result | J. Rojas basis | Compared |
| A-01 | Three layers; capture calls the other two, no calls back | 2 | S | All | Conforms | capture\_service.py:22-24 and commissioning.py:23-24 import the reader and publishing layers. reader\_adapter.py:12-17 and event\_publisher.py:12-20 import no TrayTrace module. | Dependencies run one way. epc\_codec.py is shared and calls nothing. | A-01 | Pass | Import graph checked | Same |
| A-02 | Vendor-specific items only in the reader layer | 2 | S | All | Conforms under deviation | capture\_service.py:30 DOOR\_SEARCH = {"ImpinjInventorySearchMode": 2}, used at :107 and :115. Register DEV-0117 (3.x, approved 14 Jul 2026, expires 31 Dec 2026). No other vendor name outside reader\_adapter.py:27-28. | DEV-0117 covers exactly this parameter and its one condition (no other vendor parameter outside the reader layer) is met. MAX\_POWER\_DBM, imported at capture\_service.py:24, is defined in the reader layer and was not counted as a vendor parameter. The deviation expires 52 days after 9 November. | A-02 | Deviation | DEV-0117 | Same |
| A-03 | LLRP 1.1 or later over TLS | 2 | S, C | All | Conforms | reader\_adapter.py:17, :21 (port 5085), :74 (tls passed to LLRPClient). capture\_service.py:190, :198. traytrace.yaml:86 tls\_min\_version "1.2". | Every reader is opened with a TLS context. The in-house client mil\_llrp was not among the files; its version is as stated in the import comment. | A-03 | Pass | LLRP 1.1, port 5085 | Same |
| A-04 | Read points and addresses from configuration | 3 | S, C | All | Conforms | traytrace.yaml:16-64 read\_points. capture\_service.py:183-184 build\_read\_points. | No reader address or read point SGLN is in the code. | A-04 | Pass | read\_points block in yaml | Same |
| A-05 | Gateway capture interface is the only path to Pike Lake | 2 | S, A | All | Conforms | event\_publisher.py:255-261 (capture) and :290-296 (heartbeat), same host. MIL-IT-031 section 2 and Figure 1. | No database, file share or ERP connection in the source. Loan orders are keyed by hand. | A-05 | Pass | Gateway only | Same |
| A-06 | Every governing setting stated; refuse to start on a missing or unknown key | 2 | S, C | All | Does not conform | capture\_service.py:34-41 load\_settings checks section names only. Unknown key accepted: traytrace.yaml:69 dedup\_window\_s. Missing keys replaced by code defaults: dedupe\_window\_s (capture\_service.py:69, default 5) and second\_look\_db (:112, default 1.5). Blank withheld\_file (traytrace.yaml:98) … | Two settings that govern capture and power are not in the file, one key in the file is not recognized, and the application still starts. This is the root of the R-01, R-03 and C-01 failures. | none | Not assessed | New in Rev D | Not assessed (new in Rev D) |
| I-01 | GRAI for trays, SSCC for cases; accepted schemes only | 1 | S, D | All | Conforms | epc\_codec.py:14-16, :133-143. Staging capture: all 1,313 distinct tray EPCs are GRAI, all case parents are SSCC. | The scheme is right. Whether the GRAI is the right one is I-02 and I-03. | I-01 | Pass | GRAI-96 on trays, SSCC-96 on cases | Same |
| I-02 | EPC encoded with the Annex A company prefix | 1 | S, C, L | All | Does not conform | traytrace.yaml:12 has "0852004"; Annex A registers 085200417 for Pike Lake Trauma. epc\_codec.py:70-74 \_split and :98-111 then encode a 7-digit prefix (partition 5) instead of 9 digits (partition 3). Commissioning log: all 427 live trauma trays, e.g. seq 11326, marked 00852004171183 / 412, carries … | The digit string reads the same, which is why encode, read-back and decode all agree, but the EPC names a different company prefix and asset type. The other three prefixes are right: 1,791 of 1,791 live trays and all case labels seen in the capture. | I-02 | Pass | Encode, read back and decode agree on every tag in the log. Decoded digits match the DataMatrix digits | Different |
| I-03 | EPC identifier is the marked identifier; scheme permitted for that serial | 1 | S, L | All | Does not conform | epc\_codec.py:95 and :102: int(marked\_serial) drops leading zeros. Commissioning log: 192 live trays with zero-filled marks (149 hip, knee and power; 43 trauma), e.g. seq 12354, marked 001875, carries serial 1875. Four were tagged by 3.2.0 during 13-15 October (seq 12335, 12354, 12360, 12366). | A GRAI-96 serial is an integer and cannot hold leading zeros. The Tag Data Standard requires GRAI-170 for these serials. | I-03 | Pass | Serial taken from the DataMatrix scan, not keyed | Different |
| I-04 | No two trays in service with the same EPC | 1 | L | All | Does not conform | Commissioning log: 11 pairs of live trays (22 trays) share an EPC, e.g. seq 11069 marked 000714 and seq 11424 marked 714, both 331435381C13A380000002CA. One pair was made by 3.2.0 (seq 12360 with 11483). Sheet "Shared EPCs". | Follows from I-03. No marked GRAI and serial pair is live twice, which is what the self-assessment checked; the EPCs are. | I-04 | Pass | No GRAI and serial pair is live twice in the log | Different |
| I-05 | Filter values as defined for the scheme | 2 | S | All | Conforms | epc\_codec.py:18-19, :107, :125. GRAI filter 0 (all others), SSCC filter 2 (full case for transport). | Both are defined values. | I-05 | Pass | GRAI filter 0, SSCC filter 2 | Same |
| I-06 | Undecodable tag logged as raw URI and not sent | 3 | S | All | Conforms | capture\_service.py:126-131 (doors) and :160-164 (benches). epc\_codec.py:195-197 raw\_uri. | Logged as urn:epc:raw and skipped in both paths. | none | Not assessed | New in Rev D | Not assessed (new in Rev D) |
| T-01 | EPC read back and compared before locking | 2 | S, L | COM, PCK | Conforms | commissioning.py:94-108: write, read\_epc compare at :101, passwords, lock at :106. Commissioning log: the 10 VERIFY\_FAIL rows have no lock payload. | A tag that fails the compare is not locked. Covers case labels too (:73-80). | T-01 | Pass | \_write\_verify\_lock | Same |
| T-02 | EPC bank and passwords locked, changeable with password; no permanent lock on tray EPC | 2 | S, L | COM | Does not conform | commissioning.py:32 LOCK\_PAYLOAD = 0xFC2B0, used for trays and labels at :106. Action bits for the EPC bank are 11 (permanent); 0xFC2A0 would be 10. Commissioning log: payload FC2B0 on every tag since build 3.1.0, 878 live trays. All 27 WRITE\_FAIL 0x04 rows are tags this application had locked with … | DEV-0131 allows the permanent lock on case labels only. Error 0x04 is "memory locked": KI-14 and TT-228 are this fault, not a weak batch of inlays. | T-02 | Pass | Kill, access and EPC locked. Payload logged per tag | Different |
| T-03 | Own non-zero access password; not stored or logged in clear | 2 | S | COM, PCK | Conforms | commissioning.py:41-50 (HMAC of TID, loops past zero), :104, :110-115 (password not logged). | Derived for each tag from a secret in the environment. | T-03 | Pass | HMAC of TID | Same |
| T-04 | Kill password zero and locked | 2 | S | COM, PCK | Conforms | commissioning.py:34, :104, :106. Payload action bits for the kill password are 10 (locked). | As required. | T-04 | Pass | Zero, locked | Same |
| T-05 | TID recorded with the EPC at commissioning | 3 | L | COM | Conforms | Commissioning log column tid: filled on 2,369 of 2,369 rows. commissioning.py:66, :110-115. | Met for tray tags. write\_shipping\_label (:74-80) logs nothing for case labels; see Observations. | T-05 | Pass | In log | Same |
| R-01 | Every antenna within 47 CFR 15.247 at highest commandable power | 1 | S, C, A | All | Does not conform | capture\_service.py:112-115 adds second\_look\_db (default 1.5 dB) to tx\_power\_dbm, so DD2 commands 29.5 dBm (traytrace.yaml:28 is 28.0). MIL-IT-031 section 4 losses and 8.5 dBi gain: DD2 antennas 1-2 37.1 dBm EIRP, antennas 3-4 36.6, against 36.0. DD1 reaches 35.9; benches 11.2 or less. Sheet "RF". | The self-assessment used 28.0 dBm for DD2 and left out the second look, which TST-18 shows was used on 3 of 10 passes. The conducted limit with an 8.5 dBi antenna is 27.5 dBm; DD2 delivers up to 28.6. | R-01 | Pass | See RF check. Both doors under 36 dBm | Different |
| R-02 | At least 35.0 dBm EIRP from every door antenna at lowest pass power | 2 | S, C, A | RCV, SHP | Does not conform | capture\_service.py:107 ordinary read at tx\_power\_dbm. traytrace.yaml:20 DD1 30.0 dBm: antennas 1-2 34.4 dBm EIRP, antennas 3-4 34.0. DD2 at 28.0: 35.6 and 35.1. Sheet "RF". | All four DD1 antennas are below the floor. TST-17 needed the second look on 7 of 10 passes. New in Rev D, so not in the self-assessment. | none | Not assessed | New in Rev D | Not assessed (new in Rev D) |
| R-03 | Doors in session S2, benches in S1 | 2 | S, C | All | Does not conform | traytrace.yaml:21 and :29 session: 1 at both doors. DEV-0124 (entered as R-02 Rev C, which is R-03 in Rev D) allows this if repeats are suppressed for at least 120 s. capture\_service.py:69 reads dedupe\_window\_s; the file says dedup\_window\_s (traytrace.yaml:69), so the window is 5 s. Capture: … | Condition 1 of DEV-0124 is not met, so the deviation is not in force. Condition 2 (dense-reader mode) is met. Benches are right. | R-02 | Deviation | DEV-0124, 120 s suppression set in yaml | Different |
| R-04 | FCC region checked on connection | 2 | S | All | Conforms | reader\_adapter.py:22, :80-82. | Refuses any country code other than 840. | R-03 | Pass | Country code 840 checked | Same |
| R-05 | Dense-reader mode | 3 | C | All | Conforms | traytrace.yaml:22, :30 dense\_m4; :38, :46, :54, :62 dense\_m8. reader\_adapter.py:28. | All six readers. | R-04 | Pass | dense\_m4, dense\_m8 | Same |
| C-01 | One event while an EPC stays in view; none repeated within 60 s | 2 | S, C, D | All | Does not conform | Capture: 1,726 events repeat the same EPC at the same door 5.2 to 38.0 s after the one before (859 at DD1, 867 at DD2), e.g. lines 2832 and 2845. capture\_service.py:69 (wrong key, 5 s) and :74-78 (window runs from the last event, not the last read). Filter "Event index" on Repeat = 1. | More than half of all receiving and shipping events are repeats. Correcting the key alone is not enough: a tray parked longer than 120 s would still give a second event. KI-17 and TT-226 put this down to the report; the repeats are in the events themselves. No repeats in 1,586 bench events. | C-01 | Pass | Repeat suppression, 120 s | Different |
| C-02 | Doors capture only during a sensor-started pass | 2 | S | RCV, SHP | Conforms | capture\_service.py:212-214 and :106. | Inventory runs only inside run\_pass. | C-02 | Pass | Photo-eye | Same |
| C-03 | Count compared with expected; difference shown and logged | 3 | S | RCV, SHP | Conforms | capture\_service.py:118-122. | Logged and prompted. | C-03 | Pass | Recount prompt | Same |
| C-04 | Event time is read or write time, within 1 s of UTC | 2 | S, A | All | Conforms | reader\_adapter.py:103, :110 first-seen time; :83-85 rejects a reader more than 1 s out. capture\_service.py:138, :141, :165. commissioning.py:70. MIL-IT-031 section 8. | Read time is used, not sending time. The reader clock is checked when it connects. | C-04 | Pass | Reader first-seen time | Same |
| E-01 | EPCIS 2.0 JSON-LD documents | 2 | S | All | Conforms | event\_publisher.py:239-246, :258-261. | Context, schemaVersion 2.0 and content type are right. | E-01 | Pass | JSON-LD, schemaVersion 2.0 | Same |
| E-02 | Event type and action follow EPCIS 2.0 | 1 | S, D | All | Conforms | event\_publisher.py:159-211. Capture: 34 ObjectEvent ADD, 4,396 ObjectEvent OBSERVE, 266 AggregationEvent ADD, 275 AggregationEvent DELETE. Sheet "Event content". | All as required. The self-assessment marks this Fail because unpacking sends an empty childEPCs list (event\_publisher.py:177). EPCIS allows that for DELETE: it means every child is removed from the parent. No correction is needed and TT-231 should not go into 3.2.1. | E-02 | Fail | Case unpacking sends an AggregationEvent DELETE with an empty childEPCs list. Children should be listed. TT-231 raised, 3 days, needs pack history lookup | Different |
| E-03 | CBV 2.0 business steps and dispositions, or own-namespace URI | 2 | S, D | All | Does not conform | event\_publisher.py:181 bizStep "decontaminating" and :189 disposition "awaiting\_parts". Neither is in CBV 2.0. Capture: 667 and 15 events, e.g. line 2175. | Production would reject these. Staging answered 202 because it does not check vocabulary. Every other value used is a CBV 2.0 value. | E-03 | Pass | CBV names used. All 3.2.0 events accepted (202) by staging | Different |
| E-04 | Event time in UTC with the offset in force at the read point | 2 | S, C, D | All | Does not conform | traytrace.yaml:7 utc\_offset "-05:00", fixed; event\_publisher.py:127, :149. Capture: 4,971 of 4,971 events say -05:00; Fort Wayne was on -04:00 on all three days. | Event times are right in UTC; the offset is wrong. It would happen to be right from 1 November 2026 and go wrong again on 14 March 2027. | E-04 | Pass | Eastern, UTC-5 | Different |
| E-05 | Annex B SGLNs; no business location on shipping | 1 | C, D | All | Conforms | traytrace.yaml:23-24, :31-32, :39-40, :47-48, :55-56, :63-64 equal Annex B. Capture: 4,971 events match; 1,503 shipping events have no bizLocation. | All six read points checked digit by digit. | E-05 | Pass | Checked against Annex B | Same |
| E-06 | Loan order on receiving and shipping ObjectEvents | 2 | D | RCV, SHP | Conforms | Capture: 3,057 of 3,057 carry type "po" and an LO- number (1,554 receiving, 1,503 shipping). | None blank. | E-06 | Pass | Loan order on RCV and SHP | Same |
| E-07 | Corrections by error declaration repeating the event and its ID | 2 | S, D | All | Conforms | event\_publisher.py:218-231. Capture: six declarations, lines 1680, 2335, 2669, 2681, 3436, 4509, each identical to the original (1559, 2227, 2442, 2420, 3432, 4327) apart from errorDeclaration. | As required. See Observations for the 14-day limit. | E-07 | Pass | 6 corrections sent in staging | Same |
| D-01 | One event ID for life | 1 | S, D | All | Does not conform | event\_publisher.py:251-252 makes a new UUID at each send; the outbox row holds no ID (:33, :237). Capture: 91 events were accepted two or three times under different IDs, 104 extra events (57 RCV, 36 PRC, 11 PCK), e.g. lines 560 and 566. Sheet "Resends". | When the reply is lost the retry arrives as a new event. The second copy follows 13 to 15 s after the first, which is the 10 s timeout plus the first back-off. The self-assessment checked that IDs do not repeat; the fault is that they change. | D-01 | Pass | UUID on every event. No two events in staging share an ID apart from corrections | Different |
| D-02 | Buffer holds 72 h at the busiest clock hour | 2 | C, D | All | Does not conform | traytrace.yaml:94 max\_rows 16000. Busiest hour: 14 October, 7 to 8 am EDT, 379 events created. 72 x 379 = 27,288. 16,000 rows hold 42.2 h. Sheet "Buffer". | The self-assessment used the average over all hours (68). DEV-0109 does not help: it is for 3.1.x and expired on 30 September, though the register still says Approved. | D-02 | Pass | 16,000 rows at an average of 68 events an hour is 235 hours | Different |
| D-03 | Unsent events never overwritten; stop and alarm when full | 1 | S | All | Conforms | event\_publisher.py:70-76 (BufferFull before insert), :112-116 (purge deletes SENT only). capture\_service.py:219-224 (red light, alarm, wait). | As required. See Observations for the pass in progress when the buffer fills. | D-03 | Pass | BufferFull, red light, mail | Same |
| D-04 | Keeps trying without operator action until accepted or rejected as invalid | 1 | S, C | All | Does not conform | event\_publisher.py:93-100 parks a row after max\_attempts (traytrace.yaml:95, 12), about 47 to 49 minutes into an outage. Nothing but the outbox screen sends it again (MIL-IT-031 section 7). :271-272 also drops an event for good on 401, 403 or 404. Sheet "Retry". | New in Rev D, so not in the self-assessment. TT-234 shows it has happened: 212 events sent by hand after the outage of 14 September. TST-28 stopped at 30 minutes, too short to show it, and was on 3.1.4. | none | Not assessed | New in Rev D | Not assessed (new in Rev D) |
| D-05 | Capture reference kept with the event | 3 | S | All | Conforms | event\_publisher.py:39, :84-87, :270. | Stored in capture\_id. | D-04 | Pass | capture\_id column | Same |
| D-06 | TLS 1.2+, server certificate checked, client certificate presented | 1 | S, C | All | Conforms | capture\_service.py:54-61; event\_publisher.py:255-257; traytrace.yaml:86-90. | Default context checks certificate and host name. verify\_server false stops the start. | D-05 | Pass | TLS 1.2, client certificate | Same |
| O-01 | No secrets in code or configuration | 1 | S, C | All | Conforms | commissioning.py:43 and traytrace.yaml:90, capture\_service.py:60: both secrets come from the environment. | None found in the five source files or the settings file. | O-01 | Pass | Environment variables | Same |
| O-02 | Logs kept 90 days | 3 | C | All | Conforms | traytrace.yaml:108 retention\_days 90. capture\_service.py:45-47. | Daily rotation, 90 files. | O-02 | Pass | 90 days | Same |
| O-03 | Heartbeat with unsent count at least every ten minutes | 2 | S, C | All | Does not conform | Interval: traytrace.yaml:84 heartbeat\_s 300, capture\_service.py:215-217. Count: event\_publisher.py:295 sends unsent(), which counts PENDING rows only (:66-68) and leaves out PARKED rows. | The interval is met. The count is not the unsent count: after a long outage the heartbeat reports 0 while parked events wait for an operator. It closes with the D-04 correction, at no extra work. | O-03 | Pass | 300 s | Different |
| O-04 | Application name and release on every event | 3 | D | All | Conforms | Capture: mil:app = TrayTrace/3.2.0 on 4,971 of 4,971. event\_publisher.py:24, :156. | As required. | O-04 | Pass | mil:app | Same |
| O-05 | At least two NTP sources | 3 | A | All | Conforms | MIL-IT-031 section 8: chrony with two pool servers and the site firewall. | Three sources. | O-05 | Pass | chrony | Same |
| O-06 | Recovers from power loss within ten minutes, no loss; by test | 2 | T | All | Not demonstrated | Self-assessment, sheet "Tests", row 10: TST-31, 27 August 2026, release 3.1.4. | The only test is on another release (section 3.3). It must be run on 3.2.1. | O-06 | Pass | TST-31, back in 3 min 40 s | Different |
|   | Results that differ |   |   |   |   |   |   |   |   |   | 14 |
|   | Not assessed |   |   |   |   |   |   |   |   |   | 4 |

**Sheet: Feeds**

| Which requirements hold up which feed |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| "NOT MET" includes "not demonstrated" (section 3.6). Blank: does not bear on that feed. Class 3 never holds up a feed. |   |   |   |   |   |   |   |   |
| No. | Requirement (short form) | Class | COM | RCV | PRC | PCK | SHP | Note |
| A-01 | Three layers; capture calls the other two, no calls back | 2 | Met | Met | Met | Met | Met |   |
| A-02 | Vendor-specific items only in the reader layer | 2 | Deviation | Deviation | Deviation | Deviation | Deviation |   |
| A-03 | LLRP 1.1 or later over TLS | 2 | Met | Met | Met | Met | Met |   |
| A-04 | Read points and addresses from configuration | 3 | Met | Met | Met | Met | Met |   |
| A-05 | Gateway capture interface is the only path to Pike Lake | 2 | Met | Met | Met | Met | Met |   |
| A-06 | Every governing setting stated; refuse to start on a missing or unknown key | 2 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET |   |
| I-01 | GRAI for trays, SSCC for cases; accepted schemes only | 1 | Met | Met | Met | Met | Met |   |
| I-02 | EPC encoded with the Annex A company prefix | 1 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET | Existing tags: met under 3.7 once the withheld list is loaded. COM also needs the prefix corrected. |
| I-03 | EPC identifier is the marked identifier; scheme permitted for that serial | 1 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET | As I-02. COM also needs the refusal of zero-filled serials. |
| I-04 | No two trays in service with the same EPC | 1 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET | As I-02. |
| I-05 | Filter values as defined for the scheme | 2 | Met | Met | Met | Met | Met |   |
| I-06 | Undecodable tag logged as raw URI and not sent | 3 | Met | Met | Met | Met | Met |   |
| T-01 | EPC read back and compared before locking | 2 | Met |   |   | Met |   | PCK: case labels are written by the same routine. |
| T-02 | EPC bank and passwords locked, changeable with password; no permanent lock on tray EPC | 2 | NOT MET |   |   |   |   | COM writes the tray tags. |
| T-03 | Own non-zero access password; not stored or logged in clear | 2 | Met |   |   | Met |   |   |
| T-04 | Kill password zero and locked | 2 | Met |   |   | Met |   |   |
| T-05 | TID recorded with the EPC at commissioning | 3 | Met |   |   |   |   |   |
| R-01 | Every antenna within 47 CFR 15.247 at highest commandable power | 1 | Met | Met | Met | Met | NOT MET | Fails at DD2 only. |
| R-02 | At least 35.0 dBm EIRP from every door antenna at lowest pass power | 2 |   | NOT MET |   |   | Met | Fails at DD1 only. |
| R-03 | Doors in session S2, benches in S1 | 2 | Met | NOT MET | Met | Met | NOT MET | Doors only. DEV-0124 is not in force until C-01 is corrected. |
| R-04 | FCC region checked on connection | 2 | Met | Met | Met | Met | Met |   |
| R-05 | Dense-reader mode | 3 | Met | Met | Met | Met | Met |   |
| C-01 | One event while an EPC stays in view; none repeated within 60 s | 2 | Met | NOT MET | Met | Met | NOT MET | Doors only. The benches share the code but showed no repeat; they read on the operator's action. |
| C-02 | Doors capture only during a sensor-started pass | 2 |   | Met |   |   | Met |   |
| C-03 | Count compared with expected; difference shown and logged | 3 |   | Met |   |   | Met |   |
| C-04 | Event time is read or write time, within 1 s of UTC | 2 | Met | Met | Met | Met | Met |   |
| E-01 | EPCIS 2.0 JSON-LD documents | 2 | Met | Met | Met | Met | Met |   |
| E-02 | Event type and action follow EPCIS 2.0 | 1 | Met | Met | Met | Met | Met |   |
| E-03 | CBV 2.0 business steps and dispositions, or own-namespace URI | 2 | Met | Met | NOT MET | Met | Met | Only PRC sends the two values. |
| E-04 | Event time in UTC with the offset in force at the read point | 2 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET |   |
| E-05 | Annex B SGLNs; no business location on shipping | 1 | Met | Met | Met | Met | Met |   |
| E-06 | Loan order on receiving and shipping ObjectEvents | 2 |   | Met |   |   | Met |   |
| E-07 | Corrections by error declaration repeating the event and its ID | 2 | Met | Met | Met | Met | Met |   |
| D-01 | One event ID for life | 1 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET | Resends seen on RCV, PRC and PCK. All feeds use the same sender. |
| D-02 | Buffer holds 72 h at the busiest clock hour | 2 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET |   |
| D-03 | Unsent events never overwritten; stop and alarm when full | 1 | Met | Met | Met | Met | Met |   |
| D-04 | Keeps trying without operator action until accepted or rejected as invalid | 1 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET |   |
| D-05 | Capture reference kept with the event | 3 | Met | Met | Met | Met | Met |   |
| D-06 | TLS 1.2+, server certificate checked, client certificate presented | 1 | Met | Met | Met | Met | Met |   |
| O-01 | No secrets in code or configuration | 1 | Met | Met | Met | Met | Met |   |
| O-02 | Logs kept 90 days | 3 | Met | Met | Met | Met | Met |   |
| O-03 | Heartbeat with unsent count at least every ten minutes | 2 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET |   |
| O-04 | Application name and release on every event | 3 | Met | Met | Met | Met | Met |   |
| O-05 | At least two NTP sources | 3 | Met | Met | Met | Met | Met |   |
| O-06 | Recovers from power loss within ten minutes, no loss; by test | 2 | NOT MET | NOT MET | NOT MET | NOT MET | NOT MET |   |
|   | Class 1 and 2 that bear on the feed |   | 33 | 32 | 29 | 32 | 32 |   |
|   | Not met on 3.2.0 |   | 11 | 13 | 11 | 10 | 13 |   |

**Sheet: Corrections**

| Corrections for release 3.2.1 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One row for each requirement not met. Together these are the whole of 3.2.1. They must go in as one release because several depend on each other. |   |   |   |   |   |   |   |
| No. | Class | Feeds | Change | Where | Effect on other requirements, and limits | Expected verdict on 3.2.1 | How it is verified again |
| D-01 | 1 | All | Give the event its ID in \_enqueue, before the outbox row is written, and never in \_send\_row. | event\_publisher.py:234-237, :251-252 | Must go in with D-04: without it, every extra retry becomes another event. E-07 is unaffected; a declaration already carries its ID. | Conforms | Cut the reply to the Gateway 20 times; the capture must show one ID for each event. |
| D-04 | 1 | All | Remove parking: retry at up to 15-minute intervals for as long as it takes. Treat only the Gateway's "invalid event" answers as final (we assume 400 and 422; Pike Lake to confirm); retry 401, 403, 404 and raise an alarm. Catch http.client.HTTPException in \_send\_row so that a broken reply cannot end … | event\_publisher.py:93-104, :265, :271-272; traytrace.yaml:95 | Closes O-03: with no PARKED state, unsent() counts every unsent event. Rows that used to be parked now count toward max\_rows (D-02, D-03). max\_attempts must come out of the file (A-06). | Conforms | Gateway unreachable for at least 90 minutes; all events arrive with no operator action. |
| O-03 | 2 | All | None beyond D-04. Report withheld rows as a separate figure. | event\_publisher.py:66-68, :295 | None. | Conforms | Compare the heartbeat with the outbox during the 90-minute test. |
| A-06 | 2 | All | Check every key in every section. Refuse to start if one is missing or unknown. Remove the .get() defaults. Require withheld\_file. | capture\_service.py:34-41, :69, :112; event\_publisher.py:132, :137-138; traytrace.yaml:66-73, :98 | The service will not start until the file is put right in the same release: dedupe\_window\_s, second\_look\_db and withheld\_file stated; dedup\_window\_s and max\_attempts gone; utc\_offset replaced. | Conforms | Start once with a key missing and once with an unknown key; both must refuse. |
| E-04 | 2 | All | Replace the fixed offset with site.time\_zone: America/Indiana/Indianapolis and work out the offset from each event time. | traytrace.yaml:7; event\_publisher.py:127, :149 | New key (A-06). Error declarations still repeat the stored offset (E-07). Do not simply set -04:00: it is wrong from 1 November. | Conforms | Capture that runs across 1 November: -04:00 before 2 am EDT, -05:00 after. |
| D-02 | 2 | All | Set max\_rows to 30000. | traytrace.yaml:94 | With C-01 corrected the same three days give 211 events in the busiest hour, or 15,192 rows. That would fit 16,000 with 5% to spare; 30,000 does not depend on it. | Conforms | Recount the busiest hour in the 3.2.1 capture. |
| O-06 | 2 | All | Run TST-31 again on 3.2.1. Cut power to the edge server and the readers together. | Test record | If a reader is not up when the service starts, connect() raises and nothing in the source tries again (capture\_service.py:199-200). The test must show the service recovers. | Conforms if passed | Test record with release, times and outbox row counts. |
| I-02 | 1 | COM; others through the withheld list | Change the prefix to "085200417". | traytrace.yaml:12 | New tags only. The 427 trauma trays already tagged stay wrong until each tag is put right, so they go on the withheld list. Old tags still decode to the old EPC. | Conforms (withheld list for existing tags) | Log rows for trauma trays; decode against the mark. |
| I-03 | 1 | COM; others through the withheld list | Refuse a serial with a leading zero in encode\_tray. | epc\_codec.py:95 | About 9% of trays (192 of 2,218) cannot be tagged until GRAI-170 is available. That is later work: it needs GRAI-170 encoding, a longer read-back (reader\_adapter.py:123 reads 6 words), the tag's length bits, and tags with at least 176 bits of EPC memory. GRAI-170 tags can already be decoded … | Conforms (withheld list for existing tags) | Scan a zero-filled mark; the bench must refuse and log it. |
| I-04 | 1 | COM; others through the withheld list | None beyond I-03 and the withheld list. | epc\_codec.py:95; traytrace.yaml:98 | Both trays of a pair are withheld until one tag is put right. | Conforms (withheld list for existing tags) | Check the log for live trays that share an EPC. |
| T-02 | 2 | COM | Set LOCK\_PAYLOAD to 0xFC2A0. | commissioning.py:32 | New tags only; a permanent lock cannot be undone. Case labels then no longer need DEV-0131. T-01, T-03 and T-04 are unaffected. | Conforms | Log payload FC2A0; re-encode one tag at the bench with its password. |
| R-01 | 1 | SHP | State second\_look\_db: 0.0. DD2 stays at 28.0 dBm. | traytrace.yaml:66-73 (new key) | The second look still runs, at ordinary power. DD2 then radiates 35.6 and 35.1 dBm, inside both limits. There is no room for a useful boost at DD2: the window is 27.9 to 28.4 dBm. | Conforms | RF table; repeat TST-18 (12 trays, 10 passes). |
| R-02 | 2 | RCV | Set DD1 tx\_power\_dbm to 31.25. | traytrace.yaml:20 | Only together with second\_look\_db: 0.0. With the 1.5 dB default DD1 would be capped at 32.5 dBm and radiate 36.9 dBm, over the FCC limit. The DD1 window is 31.0 to 31.6 dBm. | Conforms | RF table; repeat TST-17 (12 trays, 10 passes). |
| C-01 | 2 | RCV, SHP | Rename the key to dedupe\_window\_s (120). In is\_repeat, also update the time of the last read when a repeat is dropped. | traytrace.yaml:69; capture\_service.py:72-78 | Brings DEV-0124 into force (R-03). Lowers the D-02 rate. The window also applies at the benches: a tray put back on the same mat within 120 s gives no new read, so try this with the operators. | Conforms | No repeat within 60 s in the capture; hold a cart in the door for 5 minutes and get one event per tray. |
| R-03 | 2 | RCV, SHP | None beyond C-01. Keep the release number in 3.2.x. | traytrace.yaml:69 | DEV-0124 covers 3.1.x and 3.2.x only. A release numbered 3.3 would lose it. | Conforms under deviation (DEV-0124) | Window of 120 s shown in the source, the file and the capture. |
| E-03 | 2 | PRC | Send https://epcis.maumeeinstrument.com/ns/bizstep/decontaminating and https://epcis.maumeeinstrument.com/ns/disp/awaiting\_parts. | event\_publisher.py:181, :189 (MIL\_NS at :26) | Staging does not check vocabulary, so a 202 proves nothing. Pike Lake will need to recognize the two URIs in its own queries. | Conforms | Compare every value in the capture with the CBV 2.0 list. |
| Not in 3.2.1: TT-231 (list children when a case is unpacked). EPCIS does not need it; see E-02. |   |   |   |   |   |   |   |
| Not in 3.2.1: GRAI-170 encoding. Until it is ready, zero-filled trays are refused at the bench and stay on the withheld list. |   |   |   |   |   |   |   |
| A report filter for KI-17 and TT-226 is not needed: the C-01 correction removes the repeats at the source. |   |   |   |   |   |   |   |

**Sheet: Deviations**

| Deviation register, tested against section 3.5 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Register extract of 16 October 2026. A deviation counts only if approved, not expired, for this application, release and use, with every condition met. |   |   |   |   |   |   |   |   |   |   |
| Deviation | Supplier | Application | Release | Requirement as entered | Same requirement in Rev D | What is allowed | Conditions | Expires | In force for TrayTrace 3.2.0? | Why |
| DEV-0088 | Sterling Case &amp; Tray | CaseView | 2.x | O-02 (Rev C) | O-02 | Logs kept 30 days | None | 2026-02-14 | No | Another supplier's application (CaseView). |
| DEV-0093 | Calumet Sterile Services | SteriTrack | 5.1 | A-03 (Rev C) | A-03 | Two legacy serial readers at the autoclaves, not LLRP | Replace at next reader refresh | 2026-12-31 | No | Another supplier's application (SteriTrack). |
| DEV-0101 | Maumee Instrument Logistics | TrayTrace | 3.0.x | E-01 (Rev C) | E-01 | Flat-file upload instead of EPCIS | Until the Gateway is available to suppliers | 2026-08-31 | No | For 3.0.x, and expired 31 August 2026. Not needed: events go as EPCIS. |
| DEV-0104 | Sterling Case &amp; Tray | CaseView | 2.6 | R-02 (Rev C) | R-03 | Session S1 at one dock door | Door has a single antenna | 2027-03-10 | No | Another supplier's application (CaseView). |
| DEV-0109 | Maumee Instrument Logistics | TrayTrace | 3.1.x | D-02 (Rev C) | D-02 | Buffer sized for 24 hours | Daily check of unsent count by site operations | 2026-09-30 | No | For 3.1.x only, and expired 30 September 2026. The register status still reads Approved. |
| DEV-0112 | Calumet Sterile Services | SteriTrack | 5.1 | C-01 (Rev C) | C-01 | Repeat events possible at washer exit | Monthly report of repeats to Enterprise Architecture | 2026-12-31 | No | Another supplier's application (SteriTrack). |
| DEV-0117 | Maumee Instrument Logistics | TrayTrace | 3.x | A-02 (Rev C) | A-02 | Capture layer passes the Impinj inventory search-mode parameter through to the reader | No other vendor parameter outside the reader layer | 2026-12-31 | Yes | 3.x. Approved, not expired, condition met. Covers A-02 until 31 December 2026. |
| DEV-0119 | Sterling Case &amp; Tray | CaseView | 2.6 | E-06 (Rev C) | E-06 | Loan order number missing on walk-in returns | Under 2% of receipts | 2027-01-31 | No | Another supplier's application (CaseView). |
| DEV-0124 | Maumee Instrument Logistics | TrayTrace | 3.1.x, 3.2.x | R-02 (Rev C) | R-03 | Dock doors run session S1 with dual-target search instead of S2 | (1) Application suppresses repeat reads of an EPC at the same read point for at least 120 seconds. (2) Dense-reader mode stays on. | 2027-03-31 | No | Entered as R-02 Rev C, which is R-03 in Rev D; it is not about the 35.0 dBm floor. Condition 1 (120 s suppression) is not met: the application uses 5 s. Comes into force when C-01 is corrected, provided the release is numbered 3.2.x. |
| DEV-0126 | Calumet Sterile Services | SteriTrack | 5.2 | T-04 (Rev C) | T-04 | Kill password unlocked on tags applied before 2025 | Tags replaced as trays come through | 2027-08-19 | No | Another supplier's application (SteriTrack). |
| DEV-0131 | Maumee Instrument Logistics | TrayTrace | 3.1.x, 3.2.x | T-02 (Rev D) | T-02 | Permanent lock of the EPC bank on SSCC shipping labels | Single-use labels only, destroyed on receipt | 2027-09-04 | Labels only | Case labels, not tray tags. Does not cover T-02 on trays. |
| DEV-0133 | Sterling Case &amp; Tray | CaseView | 2.7 | R-02 (Rev D) | R-02 | 33.5 dBm EIRP at narrow door | Door is 1.8 m; read test on file | 2027-09-22 | No | Another supplier's application (CaseView). |
| DEV-0135 | Calumet Sterile Services | SteriTrack | 5.2 | A-06 (Rev D) | A-06 | Unrecognized configuration keys are logged, start is not refused | Start-up log reviewed at each release |   | No | Another supplier's application (SteriTrack). Not approved. |
| Deviations requested |   |   |   |   |   |   |   |   |   |   |
| Request | Requirement | Class | Release |   |   | What is asked | Conditions offered | Until | Needed for November 9? | Reason |
| 1 | T-02 (Rev D) | 2 | 3.2.x |   |   | Permanently locked EPC bank on tray tags already applied by builds 3.1.0 to 3.2.0: 566 live trays after leaving out the 312 that get a new tag under the withheld list. Add any tagged under 3.2.0 after 15 October. | No new permanent locks from 3.2.1. The tag is replaced, not rewritten, when the tray is re-identified. Maumee reports the number left each quarter. | 2027-10-31 | Only if Pike Lake applies T-02 to tags written by earlier releases | The lock cannot be undone. These tags carry the right EPC, so replacing them now brings no gain in traceability. |
| 2 | A-02 (Rev D) | 2 | 3.2.x |   |   | Extend DEV-0117 (Impinj search-mode parameter in the capture layer). | As in DEV-0117. | 2027-03-31 | No. Needed by December 31, 2026 | DEV-0117 lapses on 31 December 2026. 31 March 2027 is the end date of DEV-0124, which concerns the same search mode. Release 3.3 moves the parameter into the reader layer. |
| No deviation is asked for against a Class 1 requirement; section 3.4 does not allow one. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Dates**

| Working back from November 9 |   |   |
|---|---|---|
| Yellow cells are inputs. Business days are Monday to Friday (section 3.9). |   |   |
| Step | Date | Basis |
| Connection asked for | 2026-11-09 | Request of October 19 |
| Last day Pike Lake can receive the result | 2026-11-03 | Three full business days counted from the day after receipt: Nov 4, 5 and 6 |
| First of the three business days | 2026-11-04 |   |
| Last of the three business days | 2026-11-06 |   |
| 3.2.1 running on staging, before the first shift | 2026-10-28 06:30 | Leaves Monday and Tuesday, October 26 and 27, for the code. Local time (EDT) |
| 72 hours complete | 2026-10-31 06:30 | Section 3.9 minimum. Saturday; local time (EDT) |
| Capture ends | 2026-11-02 18:00 | Kept running past the clock change on November 1 so that the capture shows both offsets (E-04) and a fourth working day (D-02). Local time (EST) |
| Hours of capture | 132.5 | One hour is added for the change from EDT to EST |
| Latest 3.2.1 could start and still give 72 hours by the same end | 2026-10-30 19:00 | Local time (EDT). Leaves only Friday evening to Monday, so the evidence for C-01 and D-02 would be thin |
| Maumee verifies 3.2.1 and sends the result | 2026-11-03 | Pike Lake needs to send the capture file by 8 am that day |
| Deviation requests received | 2026-10-23 | With this report |
| Decision due at the latest | 2026-11-06 | Ten business days counted from the day after receipt |
| Days in hand between the decision and connection | 3 |   |
| Each working day lost on 3.2.1 or on its verification moves the connection by one working day. |   |   |

**Sheet: RF**

| R-01 and R-02: EIRP at every antenna |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EIRP = reader power - cable loss + linear gain. Losses and gains: MIL-IT-031 section 4. Yellow cells are inputs. The limit of 36.0 dBm is 1 W conducted with 6 dBi, reduced dB for dB above 6 dBi (47 CFR 15.247(b)); it assumes at least 50 hopping channels. |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings |   |   |   |   |   |   |   |   |   |   |   |   |
| Setting |   | 3.2.0 | Proposed 3.2.1 | Source |   |   |   |   |   |   |   |   |
| DD1 power, dBm |   | 30 | 31.25 | traytrace.yaml:20 |   |   |   |   |   |   |   |   |
| DD2 power, dBm |   | 28 | 28 | traytrace.yaml:28 |   |   |   |   |   |   |   |   |
| Second look, dB |   | 1.5 | 0 | capture\_service.py:112 default; not in the settings file |   |   |   |   |   |   |   |   |
| Reader maximum, dBm |   | 32.5 | 32.5 | reader\_adapter.py:23 |   |   |   |   |   |   |   |   |
| COMM power, dBm |   | 18 | 18 | traytrace.yaml:36 |   |   |   |   |   |   |   |   |
| DECON, INSP, PACK power, dBm |   | 20 | 20 | traytrace.yaml:44, :52, :60 |   |   |   |   |   |   |   |   |
| FCC limit, dBm EIRP |   | 36 | 36 | 47 CFR 15.247(b)(3), (4) |   |   |   |   |   |   |   |   |
| Door floor, dBm EIRP |   | 35 | 35 | PLO-STD-4120 R-02 |   |   |   |   |   |   |   |   |
| Release 3.2.0 |   |   |   |   |   |   |   |   |   |   |   |   |
| Read point | Antenna | Cable loss, dB | Gain, dBi linear | Lowest reader power, dBm | Highest reader power, dBm | Lowest EIRP, dBm | Highest EIRP, dBm | Margin to FCC limit, dB | At antenna port, dBm | Port limit, dBm | R-01 | R-02 |
| DD1 | 1 | 1.6 | 6 | 30 | 31.5 | 34.4 | 35.9 | 0.1 | 29.9 | 30 | Met | NOT MET |
| DD1 | 2 | 1.6 | 6 | 30 | 31.5 | 34.4 | 35.9 | 0.1 | 29.9 | 30 | Met | NOT MET |
| DD1 | 3 | 2 | 6 | 30 | 31.5 | 34 | 35.5 | 0.5 | 29.5 | 30 | Met | NOT MET |
| DD1 | 4 | 2 | 6 | 30 | 31.5 | 34 | 35.5 | 0.5 | 29.5 | 30 | Met | NOT MET |
| DD2 | 1 | 0.9 | 8.5 | 28 | 29.5 | 35.6 | 37.1 | -1.1 | 28.6 | 27.5 | NOT MET | Met |
| DD2 | 2 | 0.9 | 8.5 | 28 | 29.5 | 35.6 | 37.1 | -1.1 | 28.6 | 27.5 | NOT MET | Met |
| DD2 | 3 | 1.4 | 8.5 | 28 | 29.5 | 35.1 | 36.6 | -0.6 | 28.1 | 27.5 | NOT MET | Met |
| DD2 | 4 | 1.4 | 8.5 | 28 | 29.5 | 35.1 | 36.6 | -0.6 | 28.1 | 27.5 | NOT MET | Met |
| COMM | 1 | 0.6 | -8 | 18 | 18 | 9.4 | 9.4 | 26.6 | 17.4 | 30 | Met | n/a |
| DECON | 1 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| INSP | 1 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| INSP | 2 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| PACK | 1 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| PACK | 2 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| Proposed for 3.2.1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Read point | Antenna | Cable loss, dB | Gain, dBi linear | Lowest reader power, dBm | Highest reader power, dBm | Lowest EIRP, dBm | Highest EIRP, dBm | Margin to FCC limit, dB | At antenna port, dBm | Port limit, dBm | R-01 | R-02 |
| DD1 | 1 | 1.6 | 6 | 31.25 | 31.25 | 35.65 | 35.65 | 0.35 | 29.65 | 30 | Met | Met |
| DD1 | 2 | 1.6 | 6 | 31.25 | 31.25 | 35.65 | 35.65 | 0.35 | 29.65 | 30 | Met | Met |
| DD1 | 3 | 2 | 6 | 31.25 | 31.25 | 35.25 | 35.25 | 0.75 | 29.25 | 30 | Met | Met |
| DD1 | 4 | 2 | 6 | 31.25 | 31.25 | 35.25 | 35.25 | 0.75 | 29.25 | 30 | Met | Met |
| DD2 | 1 | 0.9 | 8.5 | 28 | 28 | 35.6 | 35.6 | 0.4 | 27.1 | 27.5 | Met | Met |
| DD2 | 2 | 0.9 | 8.5 | 28 | 28 | 35.6 | 35.6 | 0.4 | 27.1 | 27.5 | Met | Met |
| DD2 | 3 | 1.4 | 8.5 | 28 | 28 | 35.1 | 35.1 | 0.9 | 26.6 | 27.5 | Met | Met |
| DD2 | 4 | 1.4 | 8.5 | 28 | 28 | 35.1 | 35.1 | 0.9 | 26.6 | 27.5 | Met | Met |
| COMM | 1 | 0.6 | -8 | 18 | 18 | 9.4 | 9.4 | 26.6 | 17.4 | 30 | Met | n/a |
| DECON | 1 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| INSP | 1 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| INSP | 2 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| PACK | 1 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| PACK | 2 | 0.8 | -8 | 20 | 20 | 11.2 | 11.2 | 24.8 | 19.2 | 30 | Met | n/a |
| Raising DD1 without removing the second look |   |   |   |   |   |   |   |   |   |   |   |   |
| DD1 ant. 1 |   |   |   |   | 32.5 |   | 36.9 | -0.9 |   |   | NOT MET |   |
| Reader power that meets both limits, dBm |   |   |   |   |   |   |   |   |   |   |   |   |
| Door |   | From | To |   |   |   |   |   |   |   |   |   |
| DD1 |   | 31 | 31.6 |   |   |   |   |   |   |   |   |   |
| DD2 |   | 27.9 | 28.4 |   |   |   |   |   |   |   |   |   |
| The reader steps in 0.25 dB (reader\_adapter.py:25). The self-assessment used antenna 1 only and, for DD2, 28.0 dBm without the second look. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Buffer**

| D-02: buffer against the busiest clock hour |   |   |   |
|---|---|---|---|
| Counted on created events, not resends, by event time (formulas on "Event index"). The last column takes out the C-01 repeats, as a forecast for 3.2.1. |   |   |   |
| Clock hour (EDT) | Created | Resends | Created, no repeats |
| 2026-10-13 06 | 79 | 0 | 40 |
| 2026-10-13 07 | 336 | 0 | 181 |
| 2026-10-13 08 | 48 | 0 | 48 |
| 2026-10-13 09 | 57 | 0 | 57 |
| 2026-10-13 10 | 160 | 71 | 109 |
| 2026-10-13 11 | 57 | 0 | 57 |
| 2026-10-13 12 | 256 | 0 | 148 |
| 2026-10-13 13 | 174 | 0 | 118 |
| 2026-10-13 14 | 56 | 0 | 56 |
| 2026-10-13 15 | 274 | 0 | 148 |
| 2026-10-13 16 | 112 | 0 | 66 |
| 2026-10-13 17 | 5 | 0 | 5 |
| 2026-10-14 06 | 67 | 0 | 40 |
| 2026-10-14 07 | 379 | 0 | 211 |
| 2026-10-14 08 | 52 | 0 | 52 |
| 2026-10-14 09 | 56 | 0 | 56 |
| 2026-10-14 10 | 143 | 0 | 108 |
| 2026-10-14 11 | 66 | 0 | 66 |
| 2026-10-14 12 | 255 | 0 | 149 |
| 2026-10-14 13 | 187 | 0 | 127 |
| 2026-10-14 14 | 64 | 30 | 64 |
| 2026-10-14 15 | 315 | 0 | 164 |
| 2026-10-14 16 | 117 | 0 | 78 |
| 2026-10-14 17 | 15 | 0 | 15 |
| 2026-10-15 06 | 47 | 0 | 30 |
| 2026-10-15 07 | 331 | 0 | 177 |
| 2026-10-15 08 | 45 | 3 | 45 |
| 2026-10-15 09 | 50 | 0 | 50 |
| 2026-10-15 10 | 138 | 0 | 93 |
| 2026-10-15 11 | 57 | 0 | 57 |
| 2026-10-15 12 | 247 | 0 | 140 |
| 2026-10-15 13 | 157 | 0 | 105 |
| 2026-10-15 14 | 56 | 0 | 56 |
| 2026-10-15 15 | 308 | 0 | 159 |
| 2026-10-15 16 | 89 | 0 | 54 |
| 2026-10-15 17 | 6 | 0 | 6 |
| Total | 4861 | 104 | 3135 |
|   | 3.2.0 as captured |   | Without repeats |
| Busiest hour, events | 379 |   | 211 |
| Busiest hour | 2026-10-14 07 |   | 2026-10-14 07 |
| Rows needed for 72 h | 27288 |   | 15192 |
| max\_rows, 3.2.0 | 16000 |   | 16000 |
| Hours held | 42.2164 |   | 75.8294 |
| D-02 | NOT MET |   | Met |
| Hours at 30,000 rows | 79.1557 |   | 142.18 |
| Average used in the self-assessment | 67.5139 |   |   |
| That average spreads the events over all 72 hours, nights included. The standard asks for the busiest hour. |   |   |   |

**Sheet: Repeats**

| C-01: repeats at the dock doors |   |   |   |
|---|---|---|---|
| Formulas on "Event index". To see the events, filter that sheet on Repeat = 1. |   |   |   |
| Created events | RCV (DD1) | SHP (DD2) | Both |
| ObjectEvents created | 1508 | 1503 | 3011 |
| Repeat less than 60 s after the one before | 859 | 867 | 1726 |
| 0 to 5 s | 0 | 0 | 0 |
| 5 to 10 s | 114 | 118 | 232 |
| 10 to 20 s | 275 | 276 | 551 |
| 20 to 30 s | 254 | 263 | 517 |
| 30 to 60 s | 216 | 210 | 426 |
| Second event 60 s or more after the one before | 0 | 0 | 0 |
| Repeats as a share of created ObjectEvents | 0.5696 | 0.5768 | 0.5732 |
| Shortest gap, s | 5.228 | 5.257 | 5.228 |
| Longest gap, s | 37.999 | 37.925 | 37.999 |
| Where the 5 seconds comes from |   |   |   |
| traytrace.yaml:69 sets dedup\_window\_s: 120. capture\_service.py:69 reads dedupe\_window\_s and falls back to 5. |   |   |   |
| We loaded the production settings file into the 3.2.0 Suppressor class: the window in use is 5.0 s. No repeat in the capture comes sooner than that. |   |   |   |
| A tray left in view for 200 s, read every 2 s: run through the 3.2.0 Suppressor class, and with the proposed change made to it |   |   |   |
| Window | Events produced | At second |   |
| 5 s (as running) | 34 | 0, 6, 12 ... |   |
| 120 s (key corrected only) | 2 | 0, 120 |   |
| 120 s from the last read (proposed) | 1 | 0 |   |

**Sheet: Resends**

| D-01: events accepted more than once under different IDs |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Same content to the millisecond, different event ID. Line numbers are lines of the staging capture. |   |   |   |   |   |   |   |   |   |   |   |
| No. | Feed | EPC, or SSCC of the case | Event time (UTC) | Line 1 | Line 2 | Line 3 | Event ID 1 | Event ID 2 | Event ID 3 | Seconds, 1 to 2 | Seconds, 2 to 3 |
| 1 | RCV | urn:epc:id:grai:0852004.17118.15019 | 2026-10-13T14:17:00.819Z | 560 | 566 |   | urn:uuid:846d53d6-3832-41e0-b09c-1e881866839c | urn:uuid:f4bfe45e-61b4-4d22-86b9-22808049f92d |   | 14 |   |
| 2 | RCV | urn:epc:id:grai:0871943.20110.44619 | 2026-10-13T14:17:05.324Z | 562 | 568 |   | urn:uuid:294a79df-6706-4aa1-8506-86300e01873b | urn:uuid:1268f457-8e32-4269-b524-1a5346c8488e |   | 13 |   |
| 3 | RCV | urn:epc:id:grai:0871943.20118.27160 | 2026-10-13T14:17:05.220Z | 563 | 569 |   | urn:uuid:41d75ea9-4292-49e6-aef4-8e698b9aed66 | urn:uuid:ea3d525f-c481-458e-bac5-efbac0e4994c |   | 14 |   |
| 4 | PRC | urn:epc:id:grai:0852004.17144.1986 | 2026-10-13T14:17:13.156Z | 565 | 571 |   | urn:uuid:6848dd35-ad74-439b-880c-ab7f18eaa2b8 | urn:uuid:b868fc80-8f3d-489e-853c-ca001d2156a8 |   | 13 |   |
| 5 | RCV | urn:epc:id:grai:0871943.20118.27160 | 2026-10-13T14:17:15.879Z | 567 | 573 |   | urn:uuid:505fc943-3d0b-40d1-98b1-34a33cf0d853 | urn:uuid:4186bb4e-c4d6-426b-b98d-df5a29ff0bbc |   | 13 |   |
| 6 | RCV | urn:epc:id:grai:0852004.17118.19312 | 2026-10-13T14:17:20.094Z | 570 | 575 |   | urn:uuid:b042f793-4b24-466f-84da-bdd1f4203320 | urn:uuid:1230cf99-c4bf-487e-9cfe-6854142863d2 |   | 13 |   |
| 7 | RCV | urn:epc:id:grai:0852004.17118.31697 | 2026-10-13T14:17:41.351Z | 576 | 580 | 584 | urn:uuid:69dfa3c0-8e44-431f-96e3-c2d61dbe365a | urn:uuid:411a96f0-8a4a-4354-9821-f104c0ed9596 | urn:uuid:214a9da1-993e-4013-9f9e-df057a767562 | 14 | 15 |
| 8 | PRC | urn:epc:id:grai:0871943.20110.33885 | 2026-10-13T14:17:44.492Z | 577 | 581 |   | urn:uuid:68be493a-71bc-47af-bba2-5497463358dc | urn:uuid:6c9befb3-b4df-4310-b3ec-8dce3103f020 |   | 13 |   |
| 9 | RCV | urn:epc:id:grai:0852004.17118.19312 | 2026-10-13T14:17:51.005Z | 579 | 583 |   | urn:uuid:5d1dd8f2-5030-4ecc-ae1f-d29bd391ae15 | urn:uuid:e7263736-ae30-4a46-b994-63e1cb8e57bd |   | 13 |   |
| 10 | RCV | urn:epc:id:grai:0852004.17118.19312 | 2026-10-13T14:18:04.527Z | 582 | 587 |   | urn:uuid:66e0c3b2-e08b-4646-8ff8-0f1d4d7c7ae3 | urn:uuid:2d19e025-78f8-4f80-a361-a715b51a226e |   | 14 |   |
| 11 | RCV | urn:epc:id:grai:0852004.17118.31697 | 2026-10-13T14:18:15.931Z | 586 | 588 |   | urn:uuid:404a87dd-3508-4b27-818e-43e0ca18b1ae | urn:uuid:4bde0f09-5c35-453b-a7ca-c84f5b707672 |   | 14 |   |
| 12 | RCV | urn:epc:id:grai:0871943.20210.2626 | 2026-10-13T14:19:11.698Z | 590 | 598 |   | urn:uuid:d472ac86-b907-4547-a666-243477542b96 | urn:uuid:975662e7-3d38-433d-964f-7a50f8bd0da0 |   | 14 |   |
| 13 | RCV | urn:epc:id:grai:0871943.20110.13595 | 2026-10-13T14:19:10.932Z | 591 | 597 |   | urn:uuid:e8a9d560-bb43-484d-8b52-6caefdcefd53 | urn:uuid:1c554e6e-1621-4282-9fcc-327147ba6d32 |   | 14 |   |
| 14 | RCV | urn:epc:id:grai:0871943.20210.5498 | 2026-10-13T14:19:14.225Z | 593 | 600 |   | urn:uuid:480ca3ca-4fe0-4dd1-b184-2cf33a5553f2 | urn:uuid:24b04ea8-a33c-4df0-89b4-e9efaffb0a85 |   | 13 |   |
| 15 | RCV | urn:epc:id:grai:0871943.20110.43449 | 2026-10-13T14:19:13.084Z | 594 | 599 |   | urn:uuid:3843e311-5473-42d4-969a-ab02c9862236 | urn:uuid:d4b039fd-ca7a-40e5-8a20-8029580efba4 |   | 13 |   |
| 16 | RCV | urn:epc:id:grai:0871943.20110.13595 | 2026-10-13T14:19:25.028Z | 596 | 601 |   | urn:uuid:748c65af-2864-4dcd-90e7-e10b3f8255c4 | urn:uuid:e175dbaf-de59-42bf-a5fd-3e6f2e5eb458 |   | 14 |   |
| 17 | RCV | urn:epc:id:grai:0871943.20110.13595 | 2026-10-13T14:19:40.371Z | 602 | 607 |   | urn:uuid:289474bf-c890-4290-99f7-e4bfad5bd9c2 | urn:uuid:86ee012d-616b-4d83-8799-85fde25c4a6c |   | 13 |   |
| 18 | RCV | urn:epc:id:grai:0871943.20110.13595 | 2026-10-13T14:19:45.781Z | 604 | 608 |   | urn:uuid:07bb39ce-119f-45ae-b99c-d9fe037d9e74 | urn:uuid:0870c51e-a9aa-4864-909e-6ff37e87a0a2 |   | 14 |   |
| 19 | RCV | urn:epc:id:grai:0871943.20110.43449 | 2026-10-13T14:19:46.662Z | 605 | 610 |   | urn:uuid:3cf0ca67-5c96-4d03-a59e-972dd8fa9a37 | urn:uuid:797f3986-6070-41d7-8626-8737d0092e15 |   | 13 |   |
| 20 | RCV | urn:epc:id:grai:0871943.20214.16115 | 2026-10-13T14:19:49.825Z | 606 | 611 |   | urn:uuid:625d94b3-2cff-4954-80cb-d0f0e3f153b5 | urn:uuid:7a8942d7-c917-4898-a964-6207aaaabf49 |   | 14 |   |
| 21 | PRC | urn:epc:id:grai:0871943.20118.5045 | 2026-10-13T14:19:59.699Z | 609 | 613 |   | urn:uuid:d4fcbec1-fb9d-49ab-a5d7-413c7201512d | urn:uuid:0ce7c474-57b8-4b9d-84af-7631790e764b |   | 14 |   |
| 22 | RCV | urn:epc:id:grai:0871943.20214.16115 | 2026-10-13T14:20:07.684Z | 612 | 615 | 619 | urn:uuid:026d4152-5ade-4ba5-8abd-78bbb2ef507c | urn:uuid:0bdd74d5-3078-4e1c-a363-028695d4b394 | urn:uuid:353a78ac-100b-437d-aff6-0357d0f0660b | 14 | 15 |
| 23 | RCV | urn:epc:id:grai:0871943.20110.43449 | 2026-10-13T14:20:19.448Z | 614 | 617 |   | urn:uuid:9b7a3b34-267f-4880-a27b-77a2811d5af8 | urn:uuid:1e79ed2b-d031-4fdd-8a50-a73dbb72cc53 |   | 13 |   |
| 24 | RCV | urn:epc:id:grai:0871943.20214.16115 | 2026-10-13T14:20:33.375Z | 618 | 620 |   | urn:uuid:a8286e54-d66e-4d50-bc2f-220b889d5393 | urn:uuid:fb036004-fdaf-49d4-a734-af7064ed93d8 |   | 14 |   |
| 25 | PRC | urn:epc:id:grai:0871943.20125.42517 | 2026-10-13T14:21:06.866Z | 622 | 623 | 635 | urn:uuid:32bb4793-80a4-4ea9-9289-5ac0fe773894 | urn:uuid:2cbda6af-5ac1-406e-bca9-abd647b3fbf1 | urn:uuid:12b0fd92-f0c2-4423-a50c-c1e4bd517c66 | 14 | 15 |
| 26 | RCV | urn:epc:id:grai:0871943.20214.9532 | 2026-10-13T14:21:25.198Z | 625 | 637 |   | urn:uuid:18f50357-a74b-428c-939f-408bf46d6ab7 | urn:uuid:5802a51e-212b-42ed-8cf0-1786c770c8c6 |   | 14 |   |
| 27 | RCV | urn:epc:id:grai:0871943.20412.34276 | 2026-10-13T14:21:25.119Z | 626 | 638 |   | urn:uuid:19bd829b-84cf-46f6-90b2-b10eebb684f8 | urn:uuid:584eceac-8db7-4136-9995-7bc6ab8100b0 |   | 14 |   |
| 28 | RCV | urn:epc:id:grai:0871943.20125.23407 | 2026-10-13T14:21:26.806Z | 627 | 640 |   | urn:uuid:bf149e6a-abff-4e57-874f-4fcb18d2a3d9 | urn:uuid:72759b2a-088a-4c57-9af8-bb490f7cd6ca |   | 14 |   |
| 29 | RCV | urn:epc:id:grai:0871943.20118.4006 | 2026-10-13T14:21:26.500Z | 628 | 639 |   | urn:uuid:7e6b2a81-ccc6-4aa0-89e9-cca61120eea2 | urn:uuid:d559c7ec-b59e-4031-ac0b-a106d6f29ac8 |   | 14 |   |
| 30 | RCV | urn:epc:id:grai:0871943.20305.4061 | 2026-10-13T14:21:28.392Z | 629 | 643 |   | urn:uuid:5df183a0-4964-4e23-ba64-5df56f8cf338 | urn:uuid:fb9a5886-04bd-4837-9f7a-5af6a1fd3d8e |   | 14 |   |
| 31 | RCV | urn:epc:id:grai:0852004.17118.28695 | 2026-10-13T14:21:29.099Z | 630 | 642 |   | urn:uuid:9b888d50-087e-4adb-95cc-ed66cd716cb2 | urn:uuid:182e540b-43bd-4a9c-8ba7-e1874e4093da |   | 14 |   |
| 32 | RCV | urn:epc:id:grai:0871943.20305.35260 | 2026-10-13T14:21:30.742Z | 632 | 644 |   | urn:uuid:4f967d52-5df4-47b4-801a-1e93124ff254 | urn:uuid:dda1945a-67c0-436e-8d81-e7f6160d1e85 |   | 14 |   |
| 33 | RCV | urn:epc:id:grai:08541172.3012.8917 | 2026-10-13T14:21:32.252Z | 633 | 645 |   | urn:uuid:28b3409c-8d29-45ce-9c86-7fd08f662eea | urn:uuid:082f178b-e205-4bb6-af5b-2cba925baea0 |   | 13 |   |
| 34 | RCV | urn:epc:id:grai:0852004.17118.28695 | 2026-10-13T14:21:37.856Z | 636 | 647 |   | urn:uuid:77d3ed90-9e7d-4931-82bc-764f38758b78 | urn:uuid:881b5201-8438-4ac7-8979-91ffd192f3d8 |   | 14 |   |
| 35 | RCV | urn:epc:id:grai:0852004.17118.28695 | 2026-10-13T14:21:50.640Z | 648 | 654 |   | urn:uuid:9ffe765a-3249-47cf-8209-181d5497bdd7 | urn:uuid:aee44222-a1a3-4ad3-ae0b-9d6363d5da28 |   | 13 |   |
| 36 | RCV | urn:epc:id:grai:0871943.20412.34276 | 2026-10-13T14:21:51.111Z | 649 | 655 |   | urn:uuid:b75a1cb2-c8e2-4656-bed4-b757cee084ac | urn:uuid:3dfabf9d-c512-4852-b5eb-ff5341e6b206 |   | 14 |   |
| 37 | RCV | urn:epc:id:grai:0871943.20210.42171 | 2026-10-13T14:21:53.690Z | 650 | 656 | 660 | urn:uuid:a09575b6-528a-49e8-9620-5bbe4f831520 | urn:uuid:ec874033-02e2-4844-ac7f-517d58023c54 | urn:uuid:b62d9134-f188-49b7-876a-5f09705ad326 | 14 | 15 |
| 38 | PCK | urn:epc:id:sscc:0810063527.0041402 | 2026-10-13T14:22:03.235Z | 652 | 658 | 662 | urn:uuid:b416c72f-0bb5-45e0-a7b5-8ee11d05dc0f | urn:uuid:9e1c5b12-f78a-4e21-827b-6f07defc47d1 | urn:uuid:9c19b7e5-c35d-48f5-8e45-65c6ebf06bf9 | 14 | 15 |
| 39 | RCV | urn:epc:id:sscc:0810063527.0041325 | 2026-10-13T14:22:03.880Z | 653 | 659 |   | urn:uuid:524f8cf0-14a0-4de9-bf6a-55322cf0784d | urn:uuid:8dc636fa-a2a2-4098-8084-23d1ecfee35a |   | 14 |   |
| 40 | RCV | urn:epc:id:grai:0871943.20210.42171 | 2026-10-13T14:22:32.336Z | 663 | 665 |   | urn:uuid:ab39c6f1-acf3-4265-8435-8e0cf8f253e1 | urn:uuid:979d18b4-d87c-4d0e-97bc-71a840c1f3be |   | 14 |   |
| 41 | RCV | urn:epc:id:grai:0871943.20305.35260 | 2026-10-13T14:23:02.954Z | 666 | 667 |   | urn:uuid:785efdae-fcd4-4335-b452-7a656e149105 | urn:uuid:37b56be7-9da4-48e6-917d-870b5e1bf025 |   | 14 |   |
| 42 | RCV | urn:epc:id:sscc:0810063527.0041329 | 2026-10-13T14:23:20.189Z | 668 | 672 | 681 | urn:uuid:45527b8a-9732-40a9-88ec-9d2ed68851f7 | urn:uuid:a8fb9956-6355-4472-8a7d-32c871309ab6 | urn:uuid:b3dd5943-a3ce-4b8e-821b-c5f9cc7c742c | 14 | 14 |
| 43 | RCV | urn:epc:id:sscc:0810063527.0041331 | 2026-10-13T14:23:22.321Z | 669 | 673 | 680 | urn:uuid:0fdef439-021e-4fe0-a794-0f37e4f85444 | urn:uuid:39c78fbf-b28e-4cee-966c-47aa0d29eda7 | urn:uuid:c89a8ddc-3a84-4a1a-911e-dd7e27e2885d | 13 | 14 |
| 44 | PRC | urn:epc:id:grai:0871943.20118.2412 | 2026-10-13T14:23:23.930Z | 670 | 674 |   | urn:uuid:d02d864e-28d1-4a64-9b66-7397b6f248e6 | urn:uuid:c6fc82b5-5d56-4b6a-bf66-b78db46f472b |   | 14 |   |
| 45 | PRC | urn:epc:id:grai:0871943.20210.3920 | 2026-10-13T14:23:27.077Z | 671 | 675 | 682 | urn:uuid:04f06579-d2cc-47ef-825d-3f40cebfcf3c | urn:uuid:fab82e6e-3fb4-497d-8ca7-dbeefc109454 | urn:uuid:4cd0b7af-eee6-46b0-83fb-3ff53b1a645f | 14 | 16 |
| 46 | RCV | urn:epc:id:grai:0871943.20305.4978 | 2026-10-13T14:23:43.645Z | 676 | 683 |   | urn:uuid:16b84b2a-ff57-45d6-a67f-0c16f7d9ee22 | urn:uuid:b2dc587a-1a0e-41e5-8e2d-f6beab2cace6 |   | 13 |   |
| 47 | RCV | urn:epc:id:grai:0852004.17131.46488 | 2026-10-13T14:23:45.582Z | 678 | 685 |   | urn:uuid:b6887dd9-8236-412c-992e-5fe739b94830 | urn:uuid:5f4215a4-4f31-4593-a839-a15c260d475a |   | 14 |   |
| 48 | RCV | urn:epc:id:grai:0852004.17144.6346 | 2026-10-13T14:23:47.137Z | 679 | 686 | 689 | urn:uuid:1c55f797-8e6b-4b9a-ace7-660ce27c18a4 | urn:uuid:9b6487e1-5cdb-44f7-b327-30686118ef3e | urn:uuid:4e3ad7e5-5163-4335-98f3-7a688ce44f04 | 13 | 15 |
| 49 | RCV | urn:epc:id:grai:0871943.20310.1699 | 2026-10-13T14:24:13.332Z | 687 | 691 |   | urn:uuid:3ca2387c-50bd-4ec8-b1e8-7f312cc93f5d | urn:uuid:00881637-ea14-4f94-a7df-74a2149d27e5 |   | 14 |   |
| 50 | RCV | urn:epc:id:grai:0852004.17144.6346 | 2026-10-13T14:24:15.171Z | 688 | 692 |   | urn:uuid:a8c36d88-a966-426a-ab1c-4db46bac77fd | urn:uuid:36384ce2-2bf4-442f-a5dc-284416565a2e |   | 13 |   |
| 51 | RCV | urn:epc:id:grai:0871943.20310.1699 | 2026-10-13T14:24:47.124Z | 693 | 695 |   | urn:uuid:e9cffcc7-06c0-4452-9d84-626ab3266021 | urn:uuid:96d81965-5546-4c60-b445-1e5313ab3d92 |   | 14 |   |
| 52 | RCV | urn:epc:id:grai:0852004.17144.6346 | 2026-10-13T14:24:52.668Z | 694 | 696 |   | urn:uuid:9e5b187d-87c2-46a4-8516-4d6096a7e0ed | urn:uuid:3e220d81-958d-4c75-a0f5-cd0099f44758 |   | 14 |   |
| 53 | RCV | urn:epc:id:sscc:0810063527.0041335 | 2026-10-13T14:25:38.624Z | 698 | 699 |   | urn:uuid:63d678e4-3615-4383-840c-cf306d6f5339 | urn:uuid:a084dae3-6d65-4c6c-aa16-10bca80d93b9 |   | 14 |   |
| 54 | RCV | urn:epc:id:sscc:0810063527.0041338 | 2026-10-13T14:26:04.662Z | 700 | 701 |   | urn:uuid:8ff707b9-d1b6-4cdd-8cea-a0dfd9e32f67 | urn:uuid:392d3dc2-1b30-49a4-a480-b20bd8e8549a |   | 14 |   |
| 55 | PCK | urn:epc:id:sscc:0810063527.0041404 | 2026-10-13T14:26:23.203Z | 702 | 703 |   | urn:uuid:0cfa1bb3-e468-45a6-8eec-95301a59d96c | urn:uuid:4006f079-8a5c-423d-bb30-9c9a7c691b9f |   | 13 |   |
| 56 | RCV | urn:epc:id:sscc:0810063527.0041339 | 2026-10-13T14:27:05.101Z | 704 | 705 |   | urn:uuid:20326e79-0d49-43ca-8b73-49cc2730faa9 | urn:uuid:81775541-605e-4421-9740-67e66ab5bb75 |   | 13 |   |
| 57 | PRC | urn:epc:id:grai:0871943.20222.9424 | 2026-10-13T14:27:19.468Z | 706 | 707 | 709 | urn:uuid:73a3e8ae-b584-432d-98ed-451c5bab7423 | urn:uuid:7c1ff4de-bd05-41fd-94c5-fbd21d36a5fe | urn:uuid:f3425391-491e-4921-bb79-38d05354465e | 14 | 15 |

… (40 more rows in the original file)

**Sheet: Retry**

| D-04: how long 3.2.0 keeps trying |   |   |   |
|---|---|---|---|
| event\_publisher.py:93-104. Wait = min(2^attempts, backoff\_cap\_s). At attempt max\_attempts the row is set to PARKED and is not tried again. |   |   |   |
| Setting | Value |   |   |
| max\_attempts | 12 |   |   |
| backoff\_cap\_s | 900 |   |   |
| timeout\_s | 10 |   |   |
| Failed attempt | Wait after it, s | Elapsed, refused at once, s | Elapsed, 10 s time-out each, s |
| 1 | 2 | 0 | 10 |
| 2 | 4 | 2 | 22 |
| 3 | 8 | 6 | 36 |
| 4 | 16 | 14 | 54 |
| 5 | 32 | 30 | 80 |
| 6 | 64 | 62 | 122 |
| 7 | 128 | 126 | 196 |
| 8 | 256 | 254 | 334 |
| 9 | 512 | 510 | 600 |
| 10 | 900 | 1022 | 1122 |
| 11 | 900 | 1922 | 2032 |
| 12 | PARKED | 2822 | 2942 |
| Minutes |   | 47.0333 | 49.0333 |
| Run on the 3.2.0 source with a connection that never answers: the row was PARKED after attempt 12, the 12 attempts carried 12 different event IDs, and unsent() then returned 0. |   |   |   |
| Run with a Gateway that answers 403: the row was set to REJECTED at the first attempt. |   |   |   |

**Sheet: Encoding**

| I-02 and I-03: what the tags carry |   |   |   |   |   |
|---|---|---|---|---|---|
| Worked from the GS1 Tag Data Standard bit layout, independently of epc\_codec.py. Every one of the 2,369 log rows was decoded and compared with the mark. |   |   |   |   |   |
| Trauma tray, seq 11326 | 3.2.0 | Correct |   |   |   |
| Marked GRAI and serial | 00852004171183 / 412 | 00852004171183 / 412 |   |   |   |
| Company prefix | 0852004 (7 digits) | 085200417 (9 digits) |   |   |   |
| Partition; prefix bits; asset type bits | 5; 24; 20 | 3; 30; 14 |   |   |   |
| Asset type | 17118 | 118 |   |   |   |
| EPC URI | urn:epc:id:grai:0852004.17118.412 | urn:epc:id:grai:085200417.118.412 |   |   |   |
| EPC hex | 331434009010B7800000019C | 330C5140E2101D800000019C |   |   |   |
| Zero-filled tray, seq 11137 | 3.2.0 | Correct |   |   |   |
| Marked GRAI and serial | 00852004171183 / 000412 | 00852004171183 / 000412 |   |   |   |
| Scheme | GRAI-96 (serial is a 38-bit integer) | GRAI-170 (serial is up to 16 characters) |   |   |   |
| EPC URI | urn:epc:id:grai:0852004.17118.412 | urn:epc:id:grai:085200417.118.000412 |   |   |   |
| EPC hex | 331434009010B7800000019C (same as seq 11326) | 370C5140E2101D983060D18B20000000000000000000 |   |   |   |
| Live trays by company, mark and lock |   |   |   |   |   |
| Company | Serial | FC2A0 (can be rewritten) | FC2B0 (EPC locked for good) | Total | EPC right? |
| Pike Lake Orthopaedics 0871943 | Plain | 985 | 524 | 1509 | Yes |
| Pike Lake Orthopaedics 0871943 | Zero-filled | 105 | 44 | 149 | No: zeros lost |
| Pike Lake Trauma 085200417 | Plain | 141 | 243 | 384 | No: prefix |
| Pike Lake Trauma 085200417 | Zero-filled | 18 | 25 | 43 | No: prefix and zeros |
| Pike Lake Sports Medicine 08541172 | Plain | 91 | 42 | 133 | Yes |
| All |   | 1340 | 878 | 2218 |   |
| Withheld list by action (formulas on "Withheld list") |   |   |   |   |   |
| Action | What | Trays | When it can start |   |   |
| 1 | Rewrite the tag, right prefix | 141 | From 3.2.1 |   |   |
| 2 | New tag, right prefix | 243 | From 3.2.1 |   |   |
| 3 | New tag, GRAI-170 | 192 | When the new tags and the encoding are ready |   |   |
| 4 | None to this tag | 9 | Waits for the other tray |   |   |
| Total |   | 585 |   |   |   |
| What the list would have kept back in the capture (created events) |   |   |   |   |   |
| Feed | Created | Kept back | Share |   |   |
| COM | 34 | 16 | 0.4706 |   |   |
| RCV | 1772 | 385 | 0.2173 |   |   |
| PRC | 1298 | 336 | 0.2589 |   |   |
| PCK | 254 | 136 | 0.5354 |   |   |
| SHP | 1503 | 373 | 0.2482 |   |   |
| All | 4861 | 1246 | 0.2563 |   |   |
| PCK: one event covers a whole case, and the application keeps it back if any tray in the case is on the list. Of 254 cases, 136 hold a listed tray; 117 of those also hold 217 sound trays, out of 477 sound trays packed. |   |   |   |   |   |

… (6 more sheets in the original file: Shared EPCs, Lock, Event content, Withheld list, Observations, Event index)
