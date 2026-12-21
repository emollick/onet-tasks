# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DockLine\_5.3.0-rc2\_release\_notes.txt

[Open the file](inputs/DockLine_5.3.0-rc2_release_notes.txt) · text, 1 KB

```
DockLine Door Portal 5.3.0-rc2
Build 5.3.0.2218    June 5, 2026    T. Yang

For lab test only. Production doors 1-12 stay on 5.2.4 until sign-off.

FIXED SINCE RC1
  DEF-231  GRAI asset type now padded to five digits in URIs
  DEF-234  Buffered events no longer sent twice after a host outage.
           Flush code rewritten.
  DEF-235  Light goes AMBER on COUNT_OVER
  DEF-236  Direction now set by mean read time (FR-04), was first read
  DEF-232, DEF-237  Alarm text and start-up health line

CHANGED IN 5.3 (against 5.2.4)
  - Events go out as EPCIS 2.0 JSON. 5.2.4 sent EPCIS 1.2 XML.
  - New EPC decode library
  - Exception rules moved from config into code
  - Read rule now needs both sides of the door (FR-03). This is what
    should stop staged pallets being picked up.
  - CrateHub capture endpoint is v2

KNOWN AND LEFT FOR 5.4
  DEF-233  Console page title shows D099 (lab profile only)

INSTALL
  Push from the deployment console, one door at a time, about 4 minutes
  each. Config files carry over. Reader firmware is not touched.

ROLL BACK
  Reinstall 5.2.4 from the same console. Let the buffer empty first.
```

## FS-DD-003\_DockLine\_Functional\_Spec\_v5.3.pdf

[Open the file](inputs/FS-DD-003_DockLine_Functional_Spec_v5.3.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
FS-DD-003 v5.3  Cosumnes Returnable Packaging
Page 1
DockLine Door Portal 5.3
Functional Specification FS-DD-003 v5.3. Issued May 22, 2026. Owner: Jacqueline Hussain. Developer: Tuan
Yang.
DockLine runs on the edge PC at each dock door. It reads crate and pallet tags as a load passes, works out which
way the load is going, checks it against the active order, sets the stack light and sends an EPCIS 2.0 event to
CrateHub. This issue covers fixed doors only.
Hardware and antennas
Each door has one four-port UHF reader, a stack light with horn and two photo-eyes. Antennas 1 and 2 are on the
warehouse side (WH). Antennas 3 and 4 are on the yard side (YARD). The WH eye and the YARD eye sit about 6 ft
apart. The reader runs only while a session is open. The raw read file has one row for each tag read.
FR-01 Session
A session opens when either photo-eye is blocked. It closes 3.0 s after both eyes are clear. If an eye is blocked
again before the 3.0 s is up, the same session carries on.
FR-02 Tags accepted
DockLine accepts GRAI-96 and SSCC-96 tags with company prefix 0847219. All other tags are filtered: other
schemes, other companies and unprogrammed inlays. Filtered tags appear only as a count in the app log.
FR-03 Read rule
A qualifying read is a read of an accepted tag at or above the door threshold of -62.0 dBm. A tag belongs to the
load when, within the session, it has at least three qualifying reads, with at least one on the WH side and at least
one on the YARD side. Accepted tags that miss the rule are counted as rejected in the app log. A crate that belongs
to the load is listed once.
FR-04 Direction
Take all qualifying reads of the tags that belong to the load. Work out the mean read time on the WH side and the
mean read time on the YARD side. If the YARD mean is later by 0.5 s or more, the direction is OUT. If the WH mean
is later by 0.5 s or more, it is IN. If the two are less than 0.5 s apart, the direction is UNDETERMINED.
FR-05 Outbound checks
An OUT load is checked against the order or orders active at the door. The pallet SSCC must be on an active order.
The number of crates is compared with the order quantity. Each crate is checked for HOLD-WASH status in
CrateHub. An IN load has no order, count or hold check, because returned crates come back unwashed. It gets a
GREEN light and a receiving event.

--- page 2 of 3 ---
FS-DD-003 v5.3  Cosumnes Returnable Packaging
Page 2
FR-06 Exceptions and stack light
All checks are completed and every exception that applies is recorded before the light is set.
Exception
When
Light
Horn
Event
none
All checks clear
GREEN
off
Published
COUNT_SHORT
Fewer crates than ordered
AMBER
off
Published with the crates read
COUNT_OVER
More crates than ordered
AMBER
off
Published with the crates read
DIR_UNDETERMINED
See FR-04
AMBER
off
None
NO_ORDER
OUT with no active order
RED
on
Withheld
WRONG_PALLET
SSCC is not on an active order
RED
on
Withheld
SANITATION_HOLD
Any crate has status HOLD-WASH
RED
on
Withheld
There is one light for each session. When more than one exception applies, RED wins over AMBER. A withheld
event is sent only after a supervisor releases it at the console.
FR-07 Repeat passes
If the same pallet goes the same way again within 10 minutes of the close of the session that was published,
DockLine logs DUP_SUPPRESSED, sends no event and shows the earlier light again. After 10 minutes it is treated
as a new load.
FR-08 Event content
One AggregationEvent is sent for each load.
Field
OUT
IN
action
OBSERVE
OBSERVE
parentID
SSCC URI of the pallet
SSCC URI of the pallet
childEPCs
GRAI URIs of the crates
GRAI URIs of the crates
bizStep / disposition
shipping / in_transit
receiving / in_progress
readPoint
urn:epc:id:sgln:0847219.00010.Dnn
same
bizLocation
left out
urn:epc:id:sgln:0847219.00010.0
bizTransactionList
type desadv, order number
left out
FR-09 EPC URIs
Tags are written to CrateHub as GS1 pure identity URIs. CrateHub matches on the whole string.
Scheme
Layout, partition 5
URI
GRAI-96
header 8 bits (0x33), filter 3, partition 3, company prefix
24, asset type 20, serial 38
urn:epc:id:grai:prefix(7).assettype(5).serial
SSCC-96
header 8 bits (0x31), filter 3, partition 3, company prefix
24, serial reference 34, reserved 24
urn:epc:id:sscc:prefix(7).extension+reference(10)
The GRAI printed on the crate includes a check digit after the asset type. The URI does not. Asset type keeps its
leading zeros. The serial has no leading zeros and can use the full 38 bits. Crates bought from April 2026 on carry
serials in the form YYMM plus eight digits.

--- page 3 of 3 ---
FS-DD-003 v5.3  Cosumnes Returnable Packaging
Page 3
FR-10 Time
eventTime is the session open time, in UTC. eventTimeZoneOffset is the local offset in force at the site on that date.
CrateHub starts and stops rental days from eventTime. It uses the offset only to print local times on reports.
FR-11 Publishing and buffering
Each event reaches CrateHub within 5.0 s of session close, shown by recordTime. If CrateHub cannot be reached,
DockLine stores up to 5,000 events. When the link returns it sends them once each, in the order they happened,
with eventTime unchanged.
FR-12 Reader monitoring
If the reader goes offline, DockLine raises READER_OFFLINE within 30 s. It reconnects by itself within 60 s of the
reader coming back, and then clears the alarm.
```

## Lab\_run\_sheet\_D99\_June\_9-10.docx

[Open the file](inputs/Lab_run_sheet_D99_June_9-10.docx) · Word document, 38 KB

**Lab run sheet: DockLine 5.3.0-rc2, portal D99**

Runs for TS-DD-014 rev 6. Run by Billy Snyder. Lift truck 7 driven by Selam Garrett. Times are local, off the lab PC, which is synced to the plant time server. Orders were reset in CrateHub test before each run.

| **Run** | **Date, time**      | **Pallet** | **Order**                 | **What we did**                                                                                                                       | **Light seen**  | **Cases (TC-)**        |
|---------|---------------------|------------|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------|-----------------|------------------------|
| 01      | 6/9 9:12            | A          | LT-9001                   | Out, normal speed.                                                                                                                    | Green           | 01, 02, 03, 04, 06, 07 |
| 02      | 6/9 9:31            | A          | none                      | In from yard.                                                                                                                         | Green           | 08                     |
| 03      | 6/9 9:58            | B          | LT-9002                   | Out. Foil over B08, B12, B19, B27, B31, B36.                                                                                          | Amber           | 07, 09                 |
| 04      | 6/9 10:24           | A          | LT-9001                   | Out. Pallet D parked about 5 ft inside on the warehouse side, left of the door.                                                       | Green           | 10                     |
| 05      | 6/9 10:47           | A          | LT-9001                   | Out. F01 to F10 taped to the load, F11 is on the lift truck.                                                                          | Green           | 11                     |
| 06      | 6/9 11:15           | B          | LT-9002                   | Out. B05 and B33 pulled and taken out of the lab.                                                                                     | Amber           | 12                     |
| 07      | 6/9 11:38           | B          | LT-9002                   | Out. B05 and B33 back on, X01 added on top.                                                                                           | Amber           | 13                     |
| 08      | 6/9 13:05           | B          | LT-9001                   | Out against the Pallet A order. Cancelled at console after.                                                                           | Red, horn       | 14                     |
| 09      | 6/9 13:27           | A          | LT-9001                   | Out. A40 off, H01 on. Cancelled at console after.                                                                                     | Red, horn       | 15                     |
| 10      | 6/9 13:52           | A          | LT-9001                   | Out. A39 and A40 off, H01 on.                                                                                                         | Amber           | 16                     |
| 11      | 6/9 14:20           | D          | none                      | VOID. Slow in from yard. Yard eye cable had worked loose, session never started right. Aborted. Cable reseated and both eyes checked. | n/a             | none                   |
| 11B     | 6/9 14:41           | D          | none                      | Repeat of 11. Slow in from yard, walking pace. Cancelled at console after.                                                            | Red, horn       | 17                     |
| 12      | 6/9 15:06           | B          | LT-9002                   | Nosed out to the yard eye and backed up.                                                                                              | Amber           | 18                     |
| 13A     | 6/10 9:05           | A          | LT-9001                   | Out.                                                                                                                                  | Green           | 19, 20                 |
| 13B     | 6/10 9:11           | A          | LT-9001                   | Brought round through door 98 (no reader), out again.                                                                                 | Green           | 19                     |
| 13C     | 6/10 9:17           | A          | LT-9001                   | Round again, out a third time.                                                                                                        | Green           | 20                     |
| 14      | 6/10 9:48           | A then B   | LT-9001, LT-9002          | Out back to back. Selam had B right behind on the second truck, Mason Owens on the first.                                             | Green both      | 21                     |
| 15      | 6/10 10:20          | C          | LT-9003                   | Out, all 24 crates.                                                                                                                   | Green           | 22                     |
| 16      | 6/10 10:55 to 11:03 | A, B, D    | LT-9001, LT-9002, LT-9004 | Host link pulled 10:52:10. A out 10:55, B out 10:59, D out 11:03. Link back 11:10:05.                                                 | Green all three | 23, 24                 |
| 17      | 6/10 11:32          | none       | none                      | Reader network cable pulled 11:32:08, back in 11:34:02.                                                                               | n/a             | 25                     |

TC-05 (publish time) has no run of its own. Use every run with the host link up.

TC-26 (buffer at capacity) was not run. The event generator is on loan to the Lathrop yard until June 22.

Raw reads are straight off the reader. App log and events were exported after the last run on June 10 and cover both days. No retries other than 11B.

B. Snyder, 6/10/2026

## TS-DD-014\_rev6\_DockLine\_5.3.0-rc2.xlsx

[Open the file](inputs/TS-DD-014_rev6_DockLine_5.3.0-rc2.xlsx) · Excel workbook, 29 KB

**Sheet: Cover**

| Dock Door Portal Regression Test Script |   |   |
|---|---|---|
| Cosumnes Returnable Packaging, Automation and Tracking |   |   |
| Script no. | TS-DD-014 rev 6 |   |
| Software under test | DockLine Door Portal 5.3.0-rc2 (build 5.3.0.2218) |   |
| In production now | DockLine Door Portal 5.2.4, doors 1 to 12, Florin-Perkins plant |   |
| Test location | Lab portal D99, reader FX-D99 |   |
| Specification | FS-DD-003 v5.3 |   |
| Run dates | June 9 and 10, 2026 |   |
| Results entered by |   |   |
| Date entered |   |   |
| How to score |   |   |
| Score the software against the raw reads, not against what was on the pallet. If a tag never reached the reader, DockLine is right to leave it out. |   |   |
| Take the raw reads in a session as those between session open and session close in the app log. Raw reads and events are in UTC. The app log and the run sheet are in local time. |   |   |
| If one fault shows up in several runs, fail only the case written to test for it. Mention it in the others if it helps. |   |   |
| Use the repeat run where a run was voided. Void runs are not scored. |   |   |
| A failed retest of an earlier defect reopens that defect number. A new fault gets the next free number. |   |   |
| Status values |   |   |
| Status | Meaning |   |
| Pass | Every part of the expected result was met. |   |
| Fail | Any part of the expected result was not met. Needs a defect number. |   |
| Blocked | Could not be finished because of another defect or a setup fault with no repeat run. |   |
| Not Run | Not attempted in this cycle. |   |
| Severity |   |   |
| Severity | Meaning |   |
| Sev 1 | A crate or pallet is recorded under the wrong identity or lost, or a crate on sanitation hold is released to a customer. |   |
| Sev 2 | An event is missing, or has the wrong direction, count or event time, and someone has to correct it by hand. |   |
| Sev 3 | Wrong data in a field that does not change inventory, billing or what the dock crew does. |   |
| Sev 4 | Cosmetic. |   |
| Revision history |   |   |
| Rev | Date | Change |
| 4 | 2025-08-19 | Sanitation hold cases added. J. Hussain |
| 5 | 2026-02-03 | EPCIS 2.0 event fields. Host outage cases split. J. Hussain |
| 6 | 2026-05-28 | TC-09 edge-of-threshold tags, TC-16 combined exceptions and TC-22 (Pallet C, 2026 purchase lot) added. J. Hussain |

**Sheet: Test Cases**

| Test cases |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Columns G to K are filled in from the run. One row per case. |   |   |   |   |   |   |   |   |   |   |
| Case | Req. | Pri. | Title | Setup and action | Expected result | Run(s) used | Actual result | Status | Defect no. | Evidence (session, EPC, time, log line) |
| TC-01 | FR-01 | P1 | Session opens and closes | Pallet A out through the door at normal speed. | Session opens when the first photo-eye is blocked. Session closes 3.0 s (± 0.2 s) after the second eye clears. |   |   |   |   |   |
| TC-02 | FR-03 | P1 | Crates read once each | Pallet A out, clean load, all tags good. | Every crate that meets the read rule in the raw reads is in the event once. Nothing else is in the event. |   |   |   |   |   |
| TC-03 | FR-08 | P1 | Shipping event fields | Pallet A out against LT-9001. | One AggregationEvent: action OBSERVE, parent is the Pallet A SSCC, bizStep shipping, disposition in\_transit, readPoint D99, no bizLocation, order LT-9001. |   |   |   |   |   |
| TC-04 | FR-05<br>FR-06 | P2 | Full count gives green | Pallet A out, 40 crates on an order for 40. | Light GREEN, horn off, no exception, event published. |   |   |   |   |   |
| TC-05 | FR-11 | P2 | Publish time | All runs with the host link up. | Every event reaches CrateHub (recordTime) within 5.0 s of session close. |   |   |   |   |   |
| TC-06 | FR-10 | P2 | Event time and offset | Pallet A out, host link up. | eventTime is session open in UTC. eventTimeZoneOffset is the Sacramento offset in force on the run date. |   |   |   |   |   |
| TC-07 | FR-09 | P1 | Asset type keeps leading zeros | Pallets with asset types 00616, 00611 and 00623. Retest of DEF-231. | Every GRAI URI shows the asset type as five digits and matches the printed label. |   |   |   |   |   |
| TC-08 | FR-04<br>FR-08 | P1 | Inbound pallet is received | Pallet A in from the yard, no order active. | Direction IN. Light GREEN. One event with bizStep receiving, disposition in\_progress, readPoint D99 and bizLocation set. 40 crates. |   |   |   |   |   |
| TC-09 | FR-03 | P1 | Read rule at the edge | Pallet B out with foil over tags B08, B12, B19, B27, B31 and B36. | Event lists exactly the crates that meet the read rule in the raw reads. Crates that miss it are left out. |   |   |   |   |   |
| TC-10 | FR-03 | P1 | Staged pallet is ignored | Pallet D parked on the warehouse side of the door while Pallet A goes out. | No Pallet D tag in the event. Pallet A is complete. |   |   |   |   |   |
| TC-11 | FR-02 | P1 | Other tags are filtered | Pallet A out carrying tags F01 to F11. | No F tag in the event. Filtered count in the app log equals the number of F tags in the raw reads. No exception. |   |   |   |   |   |
| TC-12 | FR-05<br>FR-06 | P2 | Short count | Pallet B out with B05 and B33 pulled, order for 40. | COUNT\_SHORT with the right expected and read counts. Light AMBER, horn off. Event published with the crates read. |   |   |   |   |   |
| TC-13 | FR-05<br>FR-06 | P2 | Over count | Pallet B out with X01 added, order for 40. Retest of DEF-235. | COUNT\_OVER with the right counts. Light AMBER, horn off. Event published with 41 crates. |   |   |   |   |   |
| TC-14 | FR-05<br>FR-06 | P1 | Wrong pallet for the order | Pallet B out while LT-9001 (Pallet A) is active. | WRONG\_PALLET. Light RED, horn on. Event withheld. |   |   |   |   |   |
| TC-15 | FR-05<br>FR-06 | P1 | Sanitation hold | Pallet A out with H01 in place of A40. Count is right. | SANITATION\_HOLD names H01. Light RED, horn on. Event withheld. |   |   |   |   |   |
| TC-16 | FR-06 | P1 | Two exceptions in one session | Pallet A out with H01 added and A39, A40 pulled. | Both COUNT\_SHORT and SANITATION\_HOLD recorded. Highest light wins: RED, horn on. Event withheld. |   |   |   |   |   |
| TC-17 | FR-04 | P1 | Slow inbound | Pallet D in from the yard at walking pace with the inner antennas seeing the nose of the load early. Retest of DEF-236. | Direction IN by the mean-time method. Light GREEN. One receiving event with 12 crates. |   |   |   |   |   |
| TC-18 | FR-04<br>FR-06 | P2 | Nose out and back | Forks break the door plane with Pallet B, then back up. | DIR\_UNDETERMINED. Light AMBER, horn off. No event. |   |   |   |   |   |
| TC-19 | FR-07 | P1 | Repeat pass inside 10 minutes | Pallet A out, brought round by door 98 and out again about 6 minutes later. | Second pass logged DUP\_SUPPRESSED. No second event. Light repeats the earlier result. |   |   |   |   |   |
| TC-20 | FR-07 | P2 | Repeat pass after 10 minutes | Pallet A out a third time, more than 10 minutes after the published pass closed. | New session and a new shipping event. |   |   |   |   |   |
| TC-21 | FR-01 | P2 | Back-to-back pallets | Pallets A and B out, second eye trip 4 to 6 s after the first pallet clears. | Two sessions, two events. Each event has its own pallet, order and 40 crates. No crate in both. |   |   |   |   |   |
| TC-22 | FR-09 | P1 | Serials of the 2026 purchase lot | Pallet C out. C15 to C24 carry the new 12-digit serials. | Every crate URI in the event matches the EPC in the raw reads and the printed label, including the full serial. |   |   |   |   |   |
| TC-23 | FR-11 | P1 | No duplicates after a host outage | Host link pulled. Pallets A, B and D out. Link restored. Retest of DEF-234. | Each buffered event reaches CrateHub once. None lost. |   |   |   |   |   |
| TC-24 | FR-11<br>FR-10 | P1 | Buffered events keep order and time | Same runs as TC-23. | Events are sent in the order they happened. eventTime is the session open time, not the time of sending. |   |   |   |   |   |
| TC-25 | FR-12 | P2 | Reader offline alarm | Network cable pulled from the reader, then put back. | READER\_OFFLINE alarm within 30 s of the pull. Reader reconnects without help within 60 s of the cable going back. Alarm clears. |   |   |   |   |   |
| TC-26 | FR-11 | P2 | Buffer at capacity | Host link down while 5,000 events are generated, then link restored. | All 5,000 events arrive once and in order. Buffer reports empty. |   |   |   |   |   |

**Sheet: Defect Log**

| DockLine defect log |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Open and recent defects carried from earlier cycles. Add new ones below. |   |   |   |   |   |   |   |   |   |   |   |   |
| Defect no. | Raised | Found in build | Case | Run | Sev. | Title | Steps to reproduce | Expected | Actual | Evidence | Status | Retest result (build, run, date) |
| DEF-228 | 2026-02-10 | 5.3.0-b1 | TC-03 | 03 | Sev 3 | readPoint missing the .D99 extension | Pallet A out. | readPoint ends in .D99 | readPoint ended in .0 | S002977 | Closed | Passed, 5.3.0-b4, run 01, 3/4/2026 |
| DEF-229 | 2026-02-10 | 5.3.0-b1 | TC-14 | 08 | Sev 2 | Horn silent on WRONG\_PALLET | Pallet B out, LT-9001 active. | RED and horn on | RED, horn off | S002984, GPO line | Closed | Passed, 5.3.0-b4, run 08, 3/4/2026 |
| DEF-230 | 2026-03-04 | 5.3.0-b4 | TC-11 | 05 | Sev 2 | Unprogrammed inlays counted as crates | Pallet A out with F09 and F10. | F tags filtered | COUNT\_OVER, read=42 | S003318 | Closed | Passed, 5.3.0-rc1, run 05, 4/28/2026 |
| DEF-231 | 2026-04-28 | 5.3.0-rc1 | TC-07 | 01 | Sev 1 | Leading zeros dropped from GRAI asset type | Pallet A out. Look at childEPCs. | ...grai:0847219.00616.&lt;serial&gt; | ...grai:0847219.616.&lt;serial&gt;, CrateHub made new crate records | S003702, all 40 crates | Fixed in rc2, retest due |   |
| DEF-232 | 2026-04-28 | 5.3.0-rc1 | TC-25 | 17 | Sev 4 | READER\_OFFLINE alarm text says "reader reader" | Pull the reader cable. | Clean text | Word repeated in alert email | ops-alerts email 4/28 | Closed | Passed by T. Yang on dev portal, 5/12/2026 |
| DEF-233 | 2026-04-28 | 5.3.0-rc1 | n/a | n/a | Sev 4 | Console shows door as D099 | Open the console, lab profile. | D99 | D099 in the page title only | Screenshot on ticket | Deferred to 5.4 |   |
| DEF-234 | 2026-04-29 | 5.3.0-rc1 | TC-23 | 16 | Sev 1 | Buffered events sent twice after host outage | Pull host link, send three pallets out, restore link. | Three events, once each | Six events, each pair with new eventIDs | S003718 to S003720 | Fixed in rc2, retest due |   |
| DEF-235 | 2026-04-29 | 5.3.0-rc1 | TC-13 | 07 | Sev 2 | COUNT\_OVER leaves light green | Pallet B out with X01 added. | AMBER | COUNT\_OVER logged, light GREEN | S003709, GPO line | Fixed in rc2, retest due |   |
| DEF-236 | 2026-04-29 | 5.3.0-rc1 | TC-17 | 11 | Sev 2 | Slow inbound pallet recorded as OUT | Pallet D in from the yard at walking pace, inner antennas pick up the first crates early. | Direction IN, receiving event | Direction OUT, NO\_ORDER, RED | S003713 | Fixed in rc2, retest due |   |
| DEF-237 | 2026-05-14 | 5.3.0-rc1 | n/a | n/a | Sev 3 | Health line shows buffer=-1 at start-up | Restart the service. | buffer=0 | buffer=-1 on the first health line | Dev portal log 5/14 | Closed | Passed by T. Yang on dev portal, 5/20/2026 |

**Sheet: Test Tags**

| Lab test tags |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| EPC as encoded, checked on the bench reader 6/8/2026 (B. Snyder). Status is the CrateHub test record on the run dates. |   |   |   |   |   |   |   |
| Tag | Pallet | Scheme | Model | EPC (hex) | Printed label | Status | Note |
| S-A | A | SSCC-96 | Pallet tag | 31D433B5CC3B9C299B000000 | (00)108472190000900113 | OPEN |   |
| A01 | A | GRAI-96 | 6416 | 331433B5CC009A000049546F | (8003)008472190061604805743 | READY |   |
| A02 | A | GRAI-96 | 6416 | 331433B5CC009A0000498478 | (8003)008472190061604818040 | READY |   |
| A03 | A | GRAI-96 | 6416 | 331433B5CC009A00004248C9 | (8003)008472190061604344009 | READY |   |
| A04 | A | GRAI-96 | 6416 | 331433B5CC009A000044CFFA | (8003)008472190061604509690 | READY |   |
| A05 | A | GRAI-96 | 6416 | 331433B5CC009A0000495858 | (8003)008472190061604806744 | READY |   |
| A06 | A | GRAI-96 | 6416 | 331433B5CC009A00004A2B64 | (8003)008472190061604860772 | READY |   |
| A07 | A | GRAI-96 | 6416 | 331433B5CC009A0000463439 | (8003)008472190061604600889 | READY |   |
| A08 | A | GRAI-96 | 6416 | 331433B5CC009A000041FA1C | (8003)008472190061604323868 | READY |   |
| A09 | A | GRAI-96 | 6416 | 331433B5CC009A000042D4E9 | (8003)008472190061604379881 | READY |   |
| A10 | A | GRAI-96 | 6416 | 331433B5CC009A000040F1B8 | (8003)008472190061604256184 | READY |   |
| A11 | A | GRAI-96 | 6416 | 331433B5CC009A0000409E32 | (8003)008472190061604234802 | READY |   |
| A12 | A | GRAI-96 | 6416 | 331433B5CC009A0000447CE8 | (8003)008472190061604488424 | READY |   |
| A13 | A | GRAI-96 | 6416 | 331433B5CC009A000044F691 | (8003)008472190061604519569 | READY |   |
| A14 | A | GRAI-96 | 6416 | 331433B5CC009A0000477C5E | (8003)008472190061604684894 | READY |   |
| A15 | A | GRAI-96 | 6416 | 331433B5CC009A000045DC95 | (8003)008472190061604578453 | READY |   |
| A16 | A | GRAI-96 | 6416 | 331433B5CC009A00004095E3 | (8003)008472190061604232675 | READY |   |
| A17 | A | GRAI-96 | 6416 | 331433B5CC009A000042300E | (8003)008472190061604337678 | READY |   |
| A18 | A | GRAI-96 | 6416 | 331433B5CC009A0000497B78 | (8003)008472190061604815736 | READY |   |
| A19 | A | GRAI-96 | 6416 | 331433B5CC009A000046E396 | (8003)008472190061604645782 | READY |   |
| A20 | A | GRAI-96 | 6416 | 331433B5CC009A00003F2F1D | (8003)008472190061604140829 | READY |   |
| A21 | A | GRAI-96 | 6416 | 331433B5CC009A000046FFD6 | (8003)008472190061604653014 | READY |   |
| A22 | A | GRAI-96 | 6416 | 331433B5CC009A000047FFE4 | (8003)008472190061604718564 | READY |   |
| A23 | A | GRAI-96 | 6416 | 331433B5CC009A000045F170 | (8003)008472190061604583792 | READY |   |
| A24 | A | GRAI-96 | 6416 | 331433B5CC009A000043D6BD | (8003)008472190061604445885 | READY |   |
| A25 | A | GRAI-96 | 6416 | 331433B5CC009A00003F01BA | (8003)008472190061604129210 | READY |   |
| A26 | A | GRAI-96 | 6416 | 331433B5CC009A00004A99CF | (8003)008472190061604889039 | READY |   |
| A27 | A | GRAI-96 | 6416 | 331433B5CC009A00003EDED2 | (8003)008472190061604120274 | READY |   |
| A28 | A | GRAI-96 | 6416 | 331433B5CC009A000044E2B2 | (8003)008472190061604514482 | READY |   |
| A29 | A | GRAI-96 | 6416 | 331433B5CC009A00003EB930 | (8003)008472190061604110640 | READY |   |
| A30 | A | GRAI-96 | 6416 | 331433B5CC009A00003F7E77 | (8003)008472190061604161143 | READY |   |
| A31 | A | GRAI-96 | 6416 | 331433B5CC009A000040518B | (8003)008472190061604215179 | READY |   |
| A32 | A | GRAI-96 | 6416 | 331433B5CC009A0000440533 | (8003)008472190061604457779 | READY |   |
| A33 | A | GRAI-96 | 6416 | 331433B5CC009A0000448830 | (8003)008472190061604491312 | READY |   |
| A34 | A | GRAI-96 | 6416 | 331433B5CC009A00004744F6 | (8003)008472190061604670710 | READY |   |
| A35 | A | GRAI-96 | 6416 | 331433B5CC009A000043A2DF | (8003)008472190061604432607 | READY |   |
| A36 | A | GRAI-96 | 6416 | 331433B5CC009A0000408711 | (8003)008472190061604228881 | READY |   |
| A37 | A | GRAI-96 | 6416 | 331433B5CC009A00003F56C8 | (8003)008472190061604150984 | READY |   |
| A38 | A | GRAI-96 | 6416 | 331433B5CC009A000048B1CB | (8003)008472190061604764107 | READY |   |
| A39 | A | GRAI-96 | 6416 | 331433B5CC009A00004A1357 | (8003)008472190061604854615 | READY |   |
| A40 | A | GRAI-96 | 6416 | 331433B5CC009A000048C1DF | (8003)008472190061604768223 | READY |   |
| S-B | B | SSCC-96 | Pallet tag | 31D433B5CC3B9C29AC000000 | (00)108472190000900281 | OPEN |   |
| B01 | B | GRAI-96 | 6411 | 331433B5CC0098C00016F04B | (8003)008472190061151503307 | READY |   |
| B02 | B | GRAI-96 | 6411 | 331433B5CC0098C00031C43F | (8003)008472190061153261503 | READY |   |
| B03 | B | GRAI-96 | 6411 | 331433B5CC0098C0002FF8B3 | (8003)008472190061153143859 | READY |   |
| B04 | B | GRAI-96 | 6411 | 331433B5CC0098C000260126 | (8003)008472190061152490662 | READY |   |
| B05 | B | GRAI-96 | 6411 | 331433B5CC0098C0003B0E32 | (8003)008472190061153870258 | READY |   |
| B06 | B | GRAI-96 | 6411 | 331433B5CC0098C0001C0863 | (8003)008472190061151837155 | READY |   |
| B07 | B | GRAI-96 | 6411 | 331433B5CC0098C00016FE45 | (8003)008472190061151506885 | READY |   |
| B08 | B | GRAI-96 | 6411 | 331433B5CC0098C000159C00 | (8003)008472190061151416192 | READY |   |
| B09 | B | GRAI-96 | 6411 | 331433B5CC0098C0001C9F28 | (8003)008472190061151875752 | READY |   |
| B10 | B | GRAI-96 | 6411 | 331433B5CC0098C0002646A2 | (8003)008472190061152508450 | READY |   |
| B11 | B | GRAI-96 | 6411 | 331433B5CC0098C0001BDC7C | (8003)008472190061151825916 | READY |   |
| B12 | B | GRAI-96 | 6411 | 331433B5CC0098C0001D08AE | (8003)008472190061151902766 | READY |   |
| B13 | B | GRAI-96 | 6411 | 331433B5CC0098C00021656A | (8003)008472190061152188650 | READY |   |
| B14 | B | GRAI-96 | 6411 | 331433B5CC0098C0002DCD80 | (8003)008472190061153001728 | READY |   |
| B15 | B | GRAI-96 | 6411 | 331433B5CC0098C0002C6B06 | (8003)008472190061152910982 | READY |   |

… (76 more rows in the original file)

**Sheet: Summary**

| Test summary for release decision |   |   |   |   |   |
|---|---|---|---|---|---|
| DockLine Door Portal 5.3.0-rc2. Goes to P. Drummond and T. Berry. |   |   |   |   |   |
| Results | Pass | Fail | Blocked | Not Run | Total cases |
| P1 cases | 0 | 0 | 0 | 0 | 16 |
| P2 cases | 0 | 0 | 0 | 0 | 10 |
| All cases | 0 | 0 | 0 | 0 | 26 |
| Release criteria | Met? (Y/N) | Basis |   |   |   |
| At least 95% of cases run (Pass or Fail) |   |   |   |   |   |
| Every P1 case passes |   |   |   |   |   |
| No Sev 1 or Sev 2 defect open |   |   |   |   |   |
| Defects open at end of cycle | Sev. | Case | Effect on the dock if released |   |   |
| Recommendation |   |   |   |   |   |
| Release, or do not release |   |   |   |   |   |
| Reason and what is needed for the next build |   |   |   |   |   |
| Sign-off | Name |   | Date |   |   |
| Results entered by |   |   |   |   |   |
| Automation manager | T. Berry |   |   |   |   |
| Director of operations | P. Drummond |   |   |   |   |

## cratehub\_test\_events\_export\_20260610.json

[Open the file](inputs/cratehub_test_events_export_20260610.json) · JSON data, 41 KB

```
{
  "@context": [
    "https://ref.gs1.org/standards/epcis/2.0.0/epcis-context.jsonld",
    {
      "cosumnes": "https://cosumnesreturnables.com/ns/epcis/"
    }
  ],
  "type": "EPCISDocument",
  "schemaVersion": "2.0",
  "creationDate": "2026-06-10T19:06:44.000Z",
  "epcisBody": {
    "eventList": [
      {
        "type": "AggregationEvent",
        "eventID": "urn:uuid:8fd8986e-9e69-4924-abeb-5602e10c1780",
        "eventTime": "2026-06-09T16:12:04.322Z",
        "eventTimeZoneOffset": "-08:00",
        "recordTime": "2026-06-09T16:12:15.113Z",
        "action": "OBSERVE",
        "parentID": "urn:epc:id:sscc:0847219.1000090011",
        "childEPCs": [
          "urn:epc:id:grai:0847219.00616.4379881",
          "urn:epc:id:grai:0847219.00616.4161143",
          "urn:epc:id:grai:0847219.00616.4344009",
          "urn:epc:id:grai:0847219.00616.4519569",
          "urn:epc:id:grai:0847219.00616.4889039",
          "urn:epc:id:grai:0847219.00616.4445885",
          "urn:epc:id:grai:0847219.00616.4457779",
          "urn:epc:id:grai:0847219.00616.4337678",
          "urn:epc:id:grai:0847219.00616.4140829",
          "urn:epc:id:grai:0847219.00616.4684894",
          "urn:epc:id:grai:0847219.00616.4491312",
          "urn:epc:id:grai:0847219.00616.4232675",
          "urn:epc:id:grai:0847219.00616.4215179",
          "urn:epc:id:grai:0847219.00616.4514482",
          "urn:epc:id:grai:0847219.00616.4583792",
          "urn:epc:id:grai:0847219.00616.4578453",
          "urn:epc:id:grai:0847219.00616.4718564",
          "urn:epc:id:grai:0847219.00616.4854615",
          "urn:epc:id:grai:0847219.00616.4768223",
          "urn:epc:id:grai:0847219.00616.4645782",
          "urn:epc:id:grai:0847219.00616.4129210",
          "urn:epc:id:grai:0847219.00616.4815736",
          "urn:epc:id:grai:0847219.00616.4120274",
          "urn:epc:id:grai:0847219.00616.4432607",
          "urn:epc:id:grai:0847219.00616.4806744",
          "urn:epc:id:grai:0847219.00616.4488424",
          "urn:epc:id:grai:0847219.00616.4234802",
          "urn:epc:id:grai:0847219.00616.4323868",
          "urn:epc:id:grai:0847219.00616.4653014",
          "urn:epc:id:grai:0847219.00616.4860772",
          "urn:epc:id:grai:0847219.00616.4110640",
          "urn:epc:id:grai:0847219.00616.4805743",
          "urn:epc:id:grai:0847219.00616.4764107",
          "urn:epc:id:grai:0847219.00616.4670710",
          "urn:epc:id:grai:0847219.00616.4256184",
          "urn:epc:id:grai:0847219.00616.4509690",
          "urn:epc:id:grai:0847219.00616.4818040",
          "urn:epc:id:grai:0847219.00616.4150984",
          "urn:epc:id:grai:0847219.00616.4228881",
          "urn:epc:id:grai:0847219.00616.4600889"
        ],
        "bizStep": "shipping",
        "disposition": "in_transit",
        "readPoint": {
          "id": "urn:epc:id:sgln:0847219.00010.D99"
        },
        "bizTransactionList": [
          {
            "type": "desadv",
            "bizTransaction": "urn:cosumnesreturnables:order:LT-9001"
          }
        ],
        "cosumnes:sessionID": "S004118"
      },
      {
        "type": "AggregationEvent",
        "eventID": "urn:uuid:def614d7-aa23-4332-bf15-80e7146ce3c9",
        "eventTime": "2026-06-09T16:31:40.106Z",
        "eventTimeZoneOffset": "-08:00",
        "recordTime": "2026-06-09T16:31:49.560Z",
        "action": "OBSERVE",
        "parentID": "urn:epc:id:sscc:0847219.1000090011",
        "childEPCs": [
          "urn:epc:id:grai:0847219.00616.4854615",
          "urn:epc:id:grai:0847219.00616.4228881",
          "urn:epc:id:grai:0847219.00616.4815736",
          "urn:epc:id:grai:0847219.00616.4337678",
          "urn:epc:id:grai:0847219.00616.4323868",
          "urn:epc:id:grai:0847219.00616.4256184",
          "urn:epc:id:grai:0847219.00616.4457779",
          "urn:epc:id:grai:0847219.00616.4140829",
          "urn:epc:id:grai:0847219.00616.4768223",
          "urn:epc:id:grai:0847219.00616.4600889",
          "urn:epc:id:grai:0847219.00616.4519569",
          "urn:epc:id:grai:0847219.00616.4764107",
          "urn:epc:id:grai:0847219.00616.4432607",
          "urn:epc:id:grai:0847219.00616.4150984",
          "urn:epc:id:grai:0847219.00616.4718564",
          "urn:epc:id:grai:0847219.00616.4491312",
          "urn:epc:id:grai:0847219.00616.4488424",
          "urn:epc:id:grai:0847219.00616.4344009",
          "urn:epc:id:grai:0847219.00616.4860772",
          "urn:epc:id:grai:0847219.00616.4161143",
          "urn:epc:id:grai:0847219.00616.4805743",
          "urn:epc:id:grai:0847219.00616.4110640",
          "urn:epc:id:grai:0847219.00616.4379881",
          "urn:epc:id:grai:0847219.00616.4514482",
          "urn:epc:id:grai:0847219.00616.4889039",
          "urn:epc:id:grai:0847219.00616.4818040",
          "urn:epc:id:grai:0847219.00616.4670710",
          "urn:epc:id:grai:0847219.00616.4445885",
          "urn:epc:id:grai:0847219.00616.4215179",
          "urn:epc:id:grai:0847219.00616.4509690",
          "urn:epc:id:grai:0847219.00616.4806744",
          "urn:epc:id:grai:0847219.00616.4232675",
          "urn:epc:id:grai:0847219.00616.4234802",
          "urn:epc:id:grai:0847219.00616.4653014",
          "urn:epc:id:grai:0847219.00616.4578453",
          "urn:epc:id:grai:0847219.00616.4120274",
          "urn:epc:id:grai:0847219.00616.4129210",
          "urn:epc:id:grai:0847219.00616.4645782",
          "urn:epc:id:grai:0847219.00616.4684894",
          "urn:epc:id:grai:0847219.00616.4583792"
        ],
        "bizStep": "receiving",
        "disposition": "in_progress",
        "readPoint": {
          "id": "urn:epc:id:sgln:0847219.00010.D99"
        },
        "bizLocation": {
          "id": "urn:epc:id:sgln:0847219.00010.0"
        },
        "cosumnes:sessionID": "S004119"
      },
      {
        "type": "AggregationEvent",
        "eventID": "urn:uuid:491c2bd5-3092-47d2-9654-0bdfc0487bce",
        "eventTime": "2026-06-09T16:58:21.659Z",
        "eventTimeZoneOffset": "-08:00",
        "recordTime": "2026-06-09T16:58:30.793Z",
        "action": "OBSERVE",
        "parentID": "urn:epc:id:sscc:0847219.1000090028",
        "childEPCs": [
          "urn:epc:id:grai:0847219.00611.1508021",
          "urn:epc:id:grai:0847219.00611.3001728",
          "urn:epc:id:grai:0847219.00611.1348788",
          "urn:epc:id:grai:0847219.00611.1875752",
          "urn:epc:id:grai:0847219.00611.1630458",
          "urn:epc:id:grai:0847219.00623.1908303",
          "urn:epc:id:grai:0847219.00623.1310566",
          "urn:epc:id:grai:0847219.00611.2508450",
          "urn:epc:id:grai:0847219.00611.2267279",
          "urn:epc:id:grai:0847219.00623.2300917",
          "urn:epc:id:grai:0847219.00611.3143859",
          "urn:epc:id:grai:0847219.00611.1503307",
          "urn:epc:id:grai:0847219.00611.2910982",
          "urn:epc:id:grai:0847219.00623.3319150",
          "urn:epc:id:grai:0847219.00611.1825916",
          "urn:epc:id:grai:0847219.00623.1360497",
          "urn:epc:id:grai:0847219.00623.2435284",
          "urn:epc:id:grai:0847219.00611.3261503",
          "urn:epc:id:grai:0847219.00623.2467928",
          "urn:epc:id:grai:0847219.00611.2604577",
          "urn:epc:id:grai:0847219.00623.2037691",
          "urn:epc:id:grai:0847219.00611.2195829",
          "urn:epc:id:grai:0847219.00611.2490662",
          "urn:epc:id:grai:0847219.00611.1837155",
          "urn:epc:id:grai:0847219.00623.2518781",
          "urn:epc:id:grai:0847219.00623.1322586",
          "urn:epc:id:grai:0847219.00623.3822058",
          "urn:epc:id:grai:0847219.00623.2658964",
          "urn:epc:id:grai:0847219.00611.3870258",
          "urn:epc:id:grai:0847219.00611.2626644",
          "urn:epc:id:grai:0847219.00611.1506885",
          "urn:epc:id:grai:0847219.00611.1811096",
          "urn:epc:id:grai:0847219.00623.3801737",
          "urn:epc:id:grai:0847219.00611.3715550",
          "urn:epc:id:grai:0847219.00611.2188650"
        ],
        "bizStep": "shipping",
        "disposition": "in_transit",
        "readPoint": {
          "id": "urn:epc:id:sgln:0847219.00010.D99"
        },
        "bizTransactionList": [
          {
            "type": "desadv",
            "bizTransaction": "urn:cosumnesreturnables:order:LT-9002"
          }
        ],
        "cosumnes:sessionID": "S004120"
      },
      {
        "type": "AggregationEvent",
        "eventID": "urn:uuid:be94a2ec-2103-4cc6-9156-d347d086018c",
        "eventTime": "2026-06-09T17:24:09.875Z",
        "eventTimeZoneOffset": "-08:00",
        "recordTime": "2026-06-09T17:24:20.642Z",
        "action": "OBSERVE",
        "parentID": "urn:epc:id:sscc:0847219.1000090011",
        "childEPCs": [
          "urn:epc:id:grai:0847219.00616.4805743",
          "urn:epc:id:grai:0847219.00616.4457779",
          "urn:epc:id:grai:0847219.00616.4509690",
          "urn:epc:id:grai:0847219.00616.4600889",
          "urn:epc:id:grai:0847219.00616.4684894",
          "urn:epc:id:grai:0847219.00616.4129210",
          "urn:epc:id:grai:0847219.00616.4815736",
          "urn:epc:id:grai:0847219.00616.4379881",
          "urn:epc:id:grai:0847219.00616.4860772",
          "urn:epc:id:grai:0847219.00616.4232675",
          "urn:epc:id:grai:0847219.00616.4432607",
          "urn:epc:id:grai:0847219.00616.4889039",
          "urn:epc:id:grai:0847219.00616.4519569",
          "urn:epc:id:grai:0847219.00616.4583792",
          "urn:epc:id:grai:0847219.00616.4344009",
          "urn:epc:id:grai:0847219.00616.4323868",
          "urn:epc:id:grai:0847219.00616.4256184",
          "urn:epc:id:grai:0847219.00616.4120274",
          "urn:epc:id:grai:0847219.00616.4140829",
          "urn:epc:id:grai:0847219.00616.4578453",
          "urn:epc:id:grai:0847219.00616.4854615",
          "urn:epc:id:grai:0847219.00616.4110640",
          "urn:epc:id:grai:0847219.00616.4653014",
          "urn:epc:id:grai:0847219.00616.4806744",
          "urn:epc:id:grai:0847219.00616.4234802",
          "urn:epc:id:grai:0847219.00616.4488424",
          "urn:epc:id:grai:0847219.00616.4514482",
          "urn:epc:id:grai:0847219.00616.4215179",
          "urn:epc:id:grai:0847219.00616.4161143",
          "urn:epc:id:grai:0847219.00616.4491312",
          "urn:epc:id:grai:0847219.00616.4670710",
          "urn:epc:id:grai:0847219.00616.4818040",
          "urn:epc:id:grai:0847219.00616.4645782",
          "urn:epc:id:grai:0847219.00616.4150984",
          "urn:epc:id:grai:0847219.00616.4764107",
          "urn:epc:id:grai:0847219.00616.4445885",
          "urn:epc:id:grai:0847219.00616.4337678",
          "urn:epc:id:grai:0847219.00616.4228881",
          "urn:epc:id:grai:0847219.00616.4768223",
          "urn:epc:id:grai:0847219.00616.4718564"
        ],
        "bizStep": "shipping",
        "disposition": "in_transit",
        "readPoint": {
          "id": "urn:epc:id:sgln:0847219.00010.D99"
        },
        "bizTransactionList": [
          {
            "type": "desadv",
            "bizTransaction": "urn:cosumnesreturnables:order:LT-9001"
          }
        ],
        "cosumnes:sessionID": "S004121"
      },
      {
        "type": "AggregationEvent",
        "eventID": "urn:uuid:66b8c51b-3c43-402f-8c85-283c14432ebd",
        "eventTime": "2026-06-09T17:47:33.044Z",
        "eventTimeZoneOffset": "-08:00",
        "recordTime": "2026-06-09T17:47:43.337Z",
        "action": "OBSERVE",
        "parentID": "urn:epc:id:sscc:0847219.1000090011",
        "childEPCs": [
          "urn:epc:id:grai:0847219.00616.4215179",
          "urn:epc:id:grai:0847219.00616.4232675",
          "urn:epc:id:grai:0847219.00616.4583792",
          "urn:epc:id:grai:0847219.00616.4818040",
          "urn:epc:id:grai:0847219.00616.4519569",
          "urn:epc:id:grai:0847219.00616.4256184",
          "urn:epc:id:grai:0847219.00616.4120274",
          "urn:epc:id:grai:0847219.00616.4488424",
          "urn:epc:id:grai:0847219.00616.4337678",
          "urn:epc:id:grai:0847219.00616.4228881",

… (the rest is in the original file)
```

## dockline\_D99\_app\_20260609-10.log

[Open the file](inputs/dockline_D99_app_20260609-10.log) · log, 22 KB

```
2026-06-09 08:41:17.220 INFO  SYS      DockLine Door Portal 5.3.0-rc2 (build 5.3.0.2218) starting, host=LAB-EDGE-01
2026-06-09 08:41:17.530 INFO  CONF     profile=D99-LAB rssiMin=-62.0 minReads=3 bothSides=true closeDelay=3.0 repassWindow=600 dirMinGap=0.5
2026-06-09 08:41:17.840 INFO  CONF     companyPrefix=0847219 accept=GRAI-96,SSCC-96 site.tz=America/Los_Angeles antennas WH=1,2 YARD=3,4
2026-06-09 08:41:18.150 INFO  SYS      NTP synced offset=+3ms source=10.20.0.5
2026-06-09 08:41:18.460 INFO  READER   FX-D99 connected, 4 antennas OK, txPower=30.0 dBm
2026-06-09 08:41:18.770 INFO  HOST     link up, https://cratehub-test.cosumnesreturnables.com/epcis/v2/capture
2026-06-09 08:45:00.129 INFO  HEALTH   cpu=10% mem=42% reader=OK host=OK buffer=0
2026-06-09 09:00:00.158 INFO  HEALTH   cpu=7% mem=42% reader=OK host=OK buffer=0
2026-06-09 09:10:47.804 INFO  ORDER    door=D99 active order=LT-9001
2026-06-09 09:12:04.318 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 09:12:04.322 INFO  SESSION  S004118 OPEN door=D99 trigger=WH
2026-06-09 09:12:06.487 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 09:12:07.633 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 09:12:09.898 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 09:12:12.903 INFO  SESSION  S004118 CLOSE reads=439 tagsSeen=46 filtered=0 rejected=5 accepted=41 direction=OUT
2026-06-09 09:12:12.996 INFO  GPO      S004118 light=GREEN horn=OFF
2026-06-09 09:12:15.133 INFO  HOST     S004118 event published bizStep=shipping crates=40 ack=201
2026-06-09 09:15:00.129 INFO  HEALTH   cpu=17% mem=39% reader=OK host=OK buffer=0
2026-06-09 09:30:00.151 INFO  HEALTH   cpu=8% mem=42% reader=OK host=OK buffer=0
2026-06-09 09:30:28.719 INFO  ORDER    door=D99 active order=none
2026-06-09 09:31:40.102 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 09:31:40.106 INFO  SESSION  S004119 OPEN door=D99 trigger=YARD
2026-06-09 09:31:42.178 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 09:31:43.578 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 09:31:45.687 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 09:31:48.692 INFO  SESSION  S004119 CLOSE reads=413 tagsSeen=46 filtered=0 rejected=5 accepted=41 direction=IN
2026-06-09 09:31:48.756 INFO  GPO      S004119 light=GREEN horn=OFF
2026-06-09 09:31:49.580 INFO  HOST     S004119 event published bizStep=receiving crates=40 ack=201
2026-06-09 09:45:00.160 INFO  HEALTH   cpu=18% mem=38% reader=OK host=OK buffer=0
2026-06-09 09:57:02.762 INFO  ORDER    door=D99 active order=LT-9002
2026-06-09 09:58:21.655 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 09:58:21.659 INFO  SESSION  S004120 OPEN door=D99 trigger=WH
2026-06-09 09:58:23.645 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 09:58:25.063 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 09:58:27.175 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 09:58:30.190 INFO  SESSION  S004120 CLOSE reads=384 tagsSeen=47 filtered=0 rejected=11 accepted=36 direction=OUT
2026-06-09 09:58:30.255 WARN  EXC      S004120 COUNT_SHORT order=LT-9002 expected=40 read=35
2026-06-09 09:58:30.285 INFO  GPO      S004120 light=AMBER horn=OFF
2026-06-09 09:58:30.813 INFO  HOST     S004120 event published bizStep=shipping crates=35 ack=201
2026-06-09 10:00:00.115 INFO  HEALTH   cpu=7% mem=41% reader=OK host=OK buffer=0
2026-06-09 10:15:00.153 INFO  HEALTH   cpu=19% mem=43% reader=OK host=OK buffer=0
2026-06-09 10:23:04.060 INFO  ORDER    door=D99 active order=LT-9001
2026-06-09 10:24:09.871 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 10:24:09.875 INFO  SESSION  S004121 OPEN door=D99 trigger=WH
2026-06-09 10:24:12.243 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 10:24:13.683 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 10:24:15.475 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 10:24:18.495 INFO  SESSION  S004121 CLOSE reads=520 tagsSeen=54 filtered=0 rejected=13 accepted=41 direction=OUT
2026-06-09 10:24:18.570 INFO  GPO      S004121 light=GREEN horn=OFF
2026-06-09 10:24:20.662 INFO  HOST     S004121 event published bizStep=shipping crates=40 ack=201
2026-06-09 10:30:00.124 INFO  HEALTH   cpu=10% mem=39% reader=OK host=OK buffer=0
2026-06-09 10:45:00.141 INFO  HEALTH   cpu=10% mem=41% reader=OK host=OK buffer=0
2026-06-09 10:46:09.070 INFO  ORDER    door=D99 active order=LT-9001
2026-06-09 10:47:33.040 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 10:47:33.044 INFO  SESSION  S004122 OPEN door=D99 trigger=WH
2026-06-09 10:47:35.153 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 10:47:36.348 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 10:47:38.791 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 10:47:41.802 INFO  SESSION  S004122 CLOSE reads=525 tagsSeen=57 filtered=11 rejected=5 accepted=41 direction=OUT
2026-06-09 10:47:41.882 INFO  GPO      S004122 light=GREEN horn=OFF
2026-06-09 10:47:43.357 INFO  HOST     S004122 event published bizStep=shipping crates=40 ack=201
2026-06-09 11:00:00.131 INFO  HEALTH   cpu=12% mem=39% reader=OK host=OK buffer=0
2026-06-09 11:14:27.215 INFO  ORDER    door=D99 active order=LT-9002
2026-06-09 11:15:00.146 INFO  HEALTH   cpu=13% mem=38% reader=OK host=OK buffer=0
2026-06-09 11:15:52.407 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 11:15:52.411 INFO  SESSION  S004123 OPEN door=D99 trigger=WH
2026-06-09 11:15:54.479 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 11:15:55.727 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 11:15:58.007 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 11:16:01.013 INFO  SESSION  S004123 CLOSE reads=396 tagsSeen=44 filtered=0 rejected=5 accepted=39 direction=OUT
2026-06-09 11:16:01.064 WARN  EXC      S004123 COUNT_SHORT order=LT-9002 expected=40 read=38
2026-06-09 11:16:01.094 INFO  GPO      S004123 light=AMBER horn=OFF
2026-06-09 11:16:05.153 INFO  HOST     S004123 event published bizStep=shipping crates=38 ack=201
2026-06-09 11:30:00.140 INFO  HEALTH   cpu=9% mem=41% reader=OK host=OK buffer=0
2026-06-09 11:37:20.856 INFO  ORDER    door=D99 active order=LT-9002
2026-06-09 11:38:26.913 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 11:38:26.917 INFO  SESSION  S004124 OPEN door=D99 trigger=WH
2026-06-09 11:38:28.956 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 11:38:30.151 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 11:38:32.353 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 11:38:35.361 INFO  SESSION  S004124 CLOSE reads=426 tagsSeen=47 filtered=0 rejected=5 accepted=42 direction=OUT
2026-06-09 11:38:35.402 WARN  EXC      S004124 COUNT_OVER order=LT-9002 expected=40 read=41
2026-06-09 11:38:35.432 INFO  GPO      S004124 light=AMBER horn=OFF
2026-06-09 11:38:36.431 INFO  HOST     S004124 event published bizStep=shipping crates=41 ack=201
2026-06-09 11:45:00.138 INFO  HEALTH   cpu=16% mem=39% reader=OK host=OK buffer=0
2026-06-09 12:00:00.148 INFO  HEALTH   cpu=7% mem=42% reader=OK host=OK buffer=0
2026-06-09 12:15:00.152 INFO  HEALTH   cpu=18% mem=39% reader=OK host=OK buffer=0
2026-06-09 12:30:00.161 INFO  HEALTH   cpu=19% mem=38% reader=OK host=OK buffer=0
2026-06-09 12:45:00.155 INFO  HEALTH   cpu=9% mem=43% reader=OK host=OK buffer=0
2026-06-09 13:00:00.119 INFO  HEALTH   cpu=10% mem=38% reader=OK host=OK buffer=0
2026-06-09 13:04:24.410 INFO  ORDER    door=D99 active order=LT-9001
2026-06-09 13:05:11.260 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 13:05:11.264 INFO  SESSION  S004125 OPEN door=D99 trigger=WH
2026-06-09 13:05:13.618 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 13:05:14.758 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 13:05:16.969 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 13:05:19.990 INFO  SESSION  S004125 CLOSE reads=414 tagsSeen=46 filtered=0 rejected=5 accepted=41 direction=OUT
2026-06-09 13:05:20.054 WARN  EXC      S004125 WRONG_PALLET pallet=urn:epc:id:sscc:0847219.1000090028 active order=LT-9001
2026-06-09 13:05:20.084 INFO  GPO      S004125 light=RED horn=ON
2026-06-09 13:05:20.104 WARN  RULE     S004125 event withheld pending supervisor release
2026-06-09 13:06:02.118 INFO  CONSOLE  S004125 cancelled by bsnyder, no release
2026-06-09 13:15:00.123 INFO  HEALTH   cpu=7% mem=43% reader=OK host=OK buffer=0
2026-06-09 13:26:28.325 INFO  ORDER    door=D99 active order=LT-9001
2026-06-09 13:27:45.588 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 13:27:45.592 INFO  SESSION  S004126 OPEN door=D99 trigger=WH
2026-06-09 13:27:47.548 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 13:27:48.880 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 13:27:51.248 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 13:27:54.264 INFO  SESSION  S004126 CLOSE reads=415 tagsSeen=47 filtered=0 rejected=6 accepted=41 direction=OUT
2026-06-09 13:27:54.320 WARN  EXC      S004126 SANITATION_HOLD crate=urn:epc:id:grai:0847219.00616.4856695 status=HOLD-WASH
2026-06-09 13:27:54.350 INFO  GPO      S004126 light=RED horn=ON
2026-06-09 13:27:54.370 WARN  RULE     S004126 event withheld pending supervisor release
2026-06-09 13:28:31.700 INFO  CONSOLE  S004126 cancelled by bsnyder, no release
2026-06-09 13:30:00.124 INFO  HEALTH   cpu=10% mem=38% reader=OK host=OK buffer=0
2026-06-09 13:45:00.122 INFO  HEALTH   cpu=9% mem=39% reader=OK host=OK buffer=0
2026-06-09 13:51:10.554 INFO  ORDER    door=D99 active order=LT-9001
2026-06-09 13:52:18.734 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 13:52:18.738 INFO  SESSION  S004127 OPEN door=D99 trigger=WH
2026-06-09 13:52:21.081 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 13:52:22.315 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 13:52:24.679 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 13:52:27.685 INFO  SESSION  S004127 CLOSE reads=421 tagsSeen=44 filtered=0 rejected=4 accepted=40 direction=OUT
2026-06-09 13:52:27.719 WARN  EXC      S004127 COUNT_SHORT order=LT-9001 expected=40 read=39
2026-06-09 13:52:27.749 INFO  GPO      S004127 light=AMBER horn=OFF
2026-06-09 13:52:27.779 WARN  EXC      S004127 SANITATION_HOLD crate=urn:epc:id:grai:0847219.00616.4856695 status=HOLD-WASH
2026-06-09 13:52:29.062 INFO  HOST     S004127 event published bizStep=shipping crates=39 ack=201
2026-06-09 14:00:00.159 INFO  HEALTH   cpu=18% mem=42% reader=OK host=OK buffer=0
2026-06-09 14:15:00.113 INFO  HEALTH   cpu=6% mem=42% reader=OK host=OK buffer=0
2026-06-09 14:19:09.368 INFO  ORDER    door=D99 active order=none
2026-06-09 14:20:37.495 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 14:20:37.499 INFO  SESSION  S004128 OPEN door=D99 trigger=WH
2026-06-09 14:20:40.895 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 14:20:42.095 WARN  GPI      door=D99 eye=YARD input open circuit
2026-06-09 14:20:42.795 INFO  CONSOLE  S004128 aborted by bsnyder
2026-06-09 14:30:00.133 INFO  HEALTH   cpu=14% mem=39% reader=OK host=OK buffer=0
2026-06-09 14:41:05.377 INFO  GPI      door=D99 eye=YARD state=BLOCKED
2026-06-09 14:41:05.381 INFO  SESSION  S004129 OPEN door=D99 trigger=YARD
2026-06-09 14:41:10.697 INFO  GPI      door=D99 eye=WH state=BLOCKED
2026-06-09 14:41:13.287 INFO  GPI      door=D99 eye=YARD state=CLEAR
2026-06-09 14:41:16.857 INFO  GPI      door=D99 eye=WH state=CLEAR
2026-06-09 14:41:19.865 INFO  SESSION  S004129 CLOSE reads=183 tagsSeen=13 filtered=0 rejected=0 accepted=13 direction=OUT
2026-06-09 14:41:19.904 WARN  EXC      S004129 NO_ORDER pallet=urn:epc:id:sscc:0847219.1000090042 direction=OUT
2026-06-09 14:41:19.934 INFO  GPO      S004129 light=RED horn=ON
2026-06-09 14:41:19.954 WARN  RULE     S004129 event withheld pending supervisor release
2026-06-09 14:42:10.052 INFO  CONSOLE  S004129 cancelled by bsnyder, no release
2026-06-09 14:45:00.113 INFO  HEALTH   cpu=12% mem=38% reader=OK host=OK buffer=0
2026-06-09 15:00:00.159 INFO  HEALTH   cpu=14% mem=38% reader=OK host=OK buffer=0

… (the rest is in the original file)
```

## reader\_FX-D99\_raw\_reads\_20260609-10.csv

[Open the file](inputs/reader_FX-D99_raw_reads_20260609-10.csv) · CSV table, 655 KB

| read\_time\_utc | reader\_id | antenna | epc\_hex | pc\_bits | rssi\_dbm | channel | freq\_mhz |
|---|---|---|---|---|---|---|---|
| 2026-06-09T16:12:04.485Z | FX-D99 | 2 | 331433B5CC009A000042D4E9 | 3000 | -60.5 | 39 | 921.75 |
| 2026-06-09T16:12:04.778Z | FX-D99 | 1 | 31D433B5CC3B9C299B000000 | 3000 | -60.0 | 35 | 919.75 |
| 2026-06-09T16:12:04.814Z | FX-D99 | 2 | 331433B5CC009A00003F7E77 | 3000 | -61.0 | 9 | 906.75 |
| 2026-06-09T16:12:04.826Z | FX-D99 | 2 | 331433B5CC009A00004248C9 | 3000 | -60.5 | 7 | 905.75 |
| 2026-06-09T16:12:04.938Z | FX-D99 | 1 | 331433B5CC009A000044F691 | 3000 | -58.0 | 18 | 911.25 |
| 2026-06-09T16:12:04.957Z | FX-D99 | 2 | 331433B5CC009A00004A99CF | 3000 | -59.5 | 44 | 924.25 |
| 2026-06-09T16:12:05.010Z | FX-D99 | 1 | 331433B5CC009A000042D4E9 | 3000 | -55.0 | 22 | 913.25 |
| 2026-06-09T16:12:05.012Z | FX-D99 | 1 | 31D433B5CC3B9C299B000000 | 3000 | -56.0 | 36 | 920.25 |
| 2026-06-09T16:12:05.050Z | FX-D99 | 2 | 331433B5CC009A000043D6BD | 3000 | -58.5 | 49 | 926.75 |
| 2026-06-09T16:12:05.091Z | FX-D99 | 2 | 331433B5CC009A000042D4E9 | 3000 | -55.0 | 42 | 923.25 |
| 2026-06-09T16:12:05.175Z | FX-D99 | 1 | 331433B5CC009A00004248C9 | 3000 | -52.5 | 29 | 916.75 |
| 2026-06-09T16:12:05.192Z | FX-D99 | 2 | 331433B5CC009A0000440533 | 3000 | -54.5 | 28 | 916.25 |
| 2026-06-09T16:12:05.198Z | FX-D99 | 2 | 331433B5CC009A000042300E | 3000 | -58.0 | 47 | 925.75 |
| 2026-06-09T16:12:05.202Z | FX-D99 | 2 | 331433B5CC009A00003F2F1D | 3000 | -58.5 | 13 | 908.75 |
| 2026-06-09T16:12:05.215Z | FX-D99 | 2 | 331433B5CC009A0000477C5E | 3000 | -63.5 | 47 | 925.75 |
| 2026-06-09T16:12:05.226Z | FX-D99 | 2 | 331433B5CC009A0000448830 | 3000 | -55.5 | 4 | 904.25 |
| 2026-06-09T16:12:05.244Z | FX-D99 | 2 | 331433B5CC009A00004095E3 | 3000 | -59.0 | 49 | 926.75 |
| 2026-06-09T16:12:05.250Z | FX-D99 | 2 | 331433B5CC009A000040518B | 3000 | -54.0 | 19 | 911.75 |
| 2026-06-09T16:12:05.254Z | FX-D99 | 1 | 331433B5CC009A000044E2B2 | 3000 | -52.5 | 34 | 919.25 |
| 2026-06-09T16:12:05.254Z | FX-D99 | 2 | 331433B5CC009A000043D6BD | 3000 | -61.0 | 32 | 918.25 |
| 2026-06-09T16:12:05.291Z | FX-D99 | 1 | 331433B5CC009A000045F170 | 3000 | -53.5 | 3 | 903.75 |
| 2026-06-09T16:12:05.305Z | FX-D99 | 2 | 331433B5CC009A000045DC95 | 3000 | -56.5 | 12 | 908.25 |
| 2026-06-09T16:12:05.307Z | FX-D99 | 2 | 331433B5CC009A00003F7E77 | 3000 | -56.5 | 47 | 925.75 |
| 2026-06-09T16:12:05.315Z | FX-D99 | 1 | 331433B5CC009A000047FFE4 | 3000 | -58.0 | 32 | 918.25 |
| 2026-06-09T16:12:05.320Z | FX-D99 | 1 | 331433B5CC009A000044E2B2 | 3000 | -53.5 | 33 | 918.75 |
| 2026-06-09T16:12:05.334Z | FX-D99 | 2 | 331433B5CC009A00004A1357 | 3000 | -52.5 | 49 | 926.75 |
| 2026-06-09T16:12:05.341Z | FX-D99 | 1 | 331433B5CC009A00004248C9 | 3000 | -51.5 | 23 | 913.75 |
| 2026-06-09T16:12:05.344Z | FX-D99 | 2 | 331433B5CC009A000048C1DF | 3000 | -57.5 | 48 | 926.25 |
| 2026-06-09T16:12:05.348Z | FX-D99 | 1 | 31D433B5CC3B9C299B000000 | 3000 | -53.5 | 44 | 924.25 |
| 2026-06-09T16:12:05.352Z | FX-D99 | 2 | 331433B5CC009A000046E396 | 3000 | -56.0 | 39 | 921.75 |
| 2026-06-09T16:12:05.361Z | FX-D99 | 2 | 331433B5CC009A00003F01BA | 3000 | -53.0 | 14 | 909.25 |
| 2026-06-09T16:12:05.374Z | FX-D99 | 2 | 331433B5CC009A000042300E | 3000 | -60.5 | 30 | 917.25 |
| 2026-06-09T16:12:05.388Z | FX-D99 | 1 | 331433B5CC009A000046E396 | 3000 | -58.0 | 28 | 916.25 |
| 2026-06-09T16:12:05.389Z | FX-D99 | 1 | 331433B5CC009A0000497B78 | 3000 | -57.0 | 34 | 919.25 |
| 2026-06-09T16:12:05.416Z | FX-D99 | 2 | 331433B5CC009A000040518B | 3000 | -56.5 | 18 | 911.25 |
| 2026-06-09T16:12:05.416Z | FX-D99 | 2 | 331433B5CC009A0000448830 | 3000 | -56.5 | 10 | 907.25 |
| 2026-06-09T16:12:05.417Z | FX-D99 | 2 | 331433B5CC009A00003EDED2 | 3000 | -51.0 | 36 | 920.25 |
| 2026-06-09T16:12:05.422Z | FX-D99 | 2 | 331433B5CC009A000042D4E9 | 3000 | -56.0 | 23 | 913.75 |
| 2026-06-09T16:12:05.431Z | FX-D99 | 1 | 331433B5CC009A000043A2DF | 3000 | -52.0 | 45 | 924.75 |
| 2026-06-09T16:12:05.436Z | FX-D99 | 2 | 331433B5CC009A00003F01BA | 3000 | -51.0 | 9 | 906.75 |
| 2026-06-09T16:12:05.436Z | FX-D99 | 2 | 331433B5CC009A000040518B | 3000 | -58.5 | 32 | 918.25 |
| 2026-06-09T16:12:05.438Z | FX-D99 | 1 | 331433B5CC009A0000495858 | 3000 | -56.0 | 46 | 925.25 |
| 2026-06-09T16:12:05.447Z | FX-D99 | 1 | 331433B5CC009A000047FFE4 | 3000 | -56.5 | 23 | 913.75 |
| 2026-06-09T16:12:05.449Z | FX-D99 | 2 | 331433B5CC009A0000448830 | 3000 | -57.0 | 5 | 904.75 |
| 2026-06-09T16:12:05.456Z | FX-D99 | 1 | 31D433B5CC3B9C299B000000 | 3000 | -49.5 | 28 | 916.25 |
| 2026-06-09T16:12:05.459Z | FX-D99 | 2 | 331433B5CC009A000044F691 | 3000 | -53.0 | 50 | 927.25 |
| 2026-06-09T16:12:05.464Z | FX-D99 | 2 | 331433B5CC009A000045DC95 | 3000 | -52.0 | 31 | 917.75 |
| 2026-06-09T16:12:05.465Z | FX-D99 | 2 | 331433B5CC009A0000495858 | 3000 | -55.0 | 25 | 914.75 |
| 2026-06-09T16:12:05.471Z | FX-D99 | 2 | 31D433B5CC3B9C299B000000 | 3000 | -56.5 | 32 | 918.25 |
| 2026-06-09T16:12:05.481Z | FX-D99 | 2 | 331433B5CC009A00004A1357 | 3000 | -53.0 | 46 | 925.25 |
| 2026-06-09T16:12:05.483Z | FX-D99 | 2 | 331433B5CC009A0000447CE8 | 3000 | -57.0 | 42 | 923.25 |
| 2026-06-09T16:12:05.497Z | FX-D99 | 2 | 331433B5CC009A0000497B78 | 3000 | -57.0 | 10 | 907.25 |
| 2026-06-09T16:12:05.518Z | FX-D99 | 2 | 331433B5CC009A00004095E3 | 3000 | -50.5 | 49 | 926.75 |
| 2026-06-09T16:12:05.519Z | FX-D99 | 2 | 331433B5CC009A00003F01BA | 3000 | -57.5 | 29 | 916.75 |
| 2026-06-09T16:12:05.519Z | FX-D99 | 2 | 331433B5CC009A00004095E3 | 3000 | -59.0 | 19 | 911.75 |
| 2026-06-09T16:12:05.529Z | FX-D99 | 2 | 331433B5CC009A0000409E32 | 3000 | -53.0 | 3 | 903.75 |
| 2026-06-09T16:12:05.550Z | FX-D99 | 2 | 331433B5CC009A000043D6BD | 3000 | -52.5 | 23 | 913.75 |
| 2026-06-09T16:12:05.558Z | FX-D99 | 2 | 331433B5CC009A000045DC95 | 3000 | -56.0 | 42 | 923.25 |
| 2026-06-09T16:12:05.559Z | FX-D99 | 2 | 331433B5CC009A000048C1DF | 3000 | -58.0 | 18 | 911.25 |

… (8,241 more rows in the original file)
