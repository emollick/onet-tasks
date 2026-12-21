# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TS-DD-014\_rev6\_DockLine\_5.3.0-rc2\_results.xlsx

[Open the file](output/TS-DD-014_rev6_DockLine_5.3.0-rc2_results.xlsx) · Excel workbook, 35 KB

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
| TC-01 | FR-01 | P1 | Session opens and closes | Pallet A out through the door at normal speed. | Session opens when the first photo-eye is blocked. Session closes 3.0 s (± 0.2 s) after the second eye clears. | 01 | Opened on the WH eye at 09:12:04 and closed 3.005 s after the YARD eye cleared. | Pass |   | S004118. Log: WH BLOCKED 09:12:04.318, OPEN 09:12:04.322, YARD CLEAR 09:12:09.898, CLOSE 09:12:12.903. |
| TC-02 | FR-03 | P1 | Crates read once each | Pallet A out, clean load, all tags good. | Every crate that meets the read rule in the raw reads is in the event once. Nothing else is in the event. | 01 | All 40 crates on Pallet A meet the read rule. The event lists the same 40, once each, and nothing else. | Pass |   | S004118. Raw reads: 41 tags meet FR-03 (S-A and A01 to A40). The 5 rejected are Pallet D tags at -66.5 dBm or weaker, WH side only. Log agrees: accepted=41, rejected=5. |
| TC-03 | FR-08 | P1 | Shipping event fields | Pallet A out against LT-9001. | One AggregationEvent: action OBSERVE, parent is the Pallet A SSCC, bizStep shipping, disposition in\_transit, readPoint D99, no bizLocation, order LT-9001. | 01 | One AggregationEvent. All listed fields are right: OBSERVE, parent S-A, shipping, in\_transit, readPoint D99, no bizLocation, order LT-9001. | Pass |   | S004118, eventTime 2026-06-09T16:12:04.322Z. parentID ...sscc:0847219.1000090011, readPoint ...sgln:0847219.00010.D99, type desadv, order:LT-9001. |
| TC-04 | FR-05<br>FR-06 | P2 | Full count gives green | Pallet A out, 40 crates on an order for 40. | Light GREEN, horn off, no exception, event published. | 01 | Light GREEN, horn off, no exception. Event published with 40 crates. | Pass |   | S004118. Log: GPO light=GREEN horn=OFF 09:12:12.996, published crates=40 ack=201 09:12:15.133. No EXC line. |
| TC-05 | FR-11 | P2 | Publish time | All runs with the host link up. | Every event reaches CrateHub (recordTime) within 5.0 s of session close. | 01 to 07, 10, 13A, 13C, 14, 15 | All 13 events published with the link up arrived in 0.6 to 4.1 s. The slowest was run 06 at 4.120 s. | Pass |   | recordTime less session close. Slowest S004123: close 11:16:01.013 local, recordTime 18:16:05.133Z. Fastest S004120: 0.603 s. Run 16 left out, link was down. |
| TC-06 | FR-10 | P2 | Event time and offset | Pallet A out, host link up. | eventTime is session open in UTC. eventTimeZoneOffset is the Sacramento offset in force on the run date. | 01 | eventTime is right (session open, in UTC). The offset is wrong: the event says -08:00, but Sacramento is on -07:00 in June. | Fail | DEF-238 | S004118: eventTime 2026-06-09T16:12:04.322Z = open 09:12:04.322 local. Offset sent is -08:00, the same on all 16 events in the export. |
| TC-07 | FR-09 | P1 | Asset type keeps leading zeros | Pallets with asset types 00616, 00611 and 00623. Retest of DEF-231. | Every GRAI URI shows the asset type as five digits and matches the printed label. | 01, 03 | Every crate URI in both events has a five-digit asset type and matches the printed label. DEF-231 is fixed. | Pass |   | S004118: 40 URIs with 00616. S004120: 22 with 00611 and 13 with 00623. No 616, 611 or 623 without zeros anywhere in the export. (Crates missing from run 03 are scored in TC-09.) |
| TC-08 | FR-04<br>FR-08 | P1 | Inbound pallet is received | Pallet A in from the yard, no order active. | Direction IN. Light GREEN. One event with bizStep receiving, disposition in\_progress, readPoint D99 and bizLocation set. 40 crates. | 02 | Direction IN, light GREEN. One receiving event with all 40 crates and the right fields. | Pass |   | S004119. Raw means: WH is later than YARD by 2.41 s, so IN. Event: receiving, in\_progress, readPoint D99, bizLocation ...sgln:0847219.00010.0, 40 crates, no order. |
| TC-09 | FR-03 | P1 | Read rule at the edge | Pallet B out with foil over tags B08, B12, B19, B27, B31 and B36. | Event lists exactly the crates that meet the read rule in the raw reads. Crates that miss it are left out. | 03 | 37 crates meet the read rule but the event lists 35. B12 and B27 are missing. Each has a read at exactly -62.0 dBm, which FR-03 counts. B19 was rightly kept; B08, B31 and B36 were rightly left out. | Fail | DEF-239 | S004120. B12: -60.5 and -62.0 WH, -61.0 YARD. B27: three WH reads, one YARD read at -62.0 (16:58:25.588Z). Log: rejected=11 accepted=36; raw reads give 9 and 38 (with the pallet tag). |
| TC-10 | FR-03 | P1 | Staged pallet is ignored | Pallet D parked on the warehouse side of the door while Pallet A goes out. | No Pallet D tag in the event. Pallet A is complete. | 04 | No Pallet D tag in the event. Pallet A complete with 40 crates, light GREEN. | Pass |   | S004121. All 13 Pallet D tags were read on the WH side, some as strong as -51.0 dBm, but have no qualifying YARD read. Log: rejected=13 accepted=41. |
| TC-11 | FR-02 | P1 | Other tags are filtered | Pallet A out carrying tags F01 to F11. | No F tag in the event. Filtered count in the app log equals the number of F tags in the raw reads. No exception. | 05 | No F tag in the event. Filtered count is 11, the same as the raw reads. No exception. 40 crates, light GREEN. | Pass |   | S004122. F01 to F11 are all in the raw reads. Log: filtered=11 accepted=41. No EXC line. |
| TC-12 | FR-05<br>FR-06 | P2 | Short count | Pallet B out with B05 and B33 pulled, order for 40. | COUNT\_SHORT with the right expected and read counts. Light AMBER, horn off. Event published with the crates read. | 06 | COUNT\_SHORT with expected 40, read 38. Light AMBER, horn off. Event published with the 38 crates read. | Pass |   | S004123. EXC line 11:16:01.064, GPO AMBER horn=OFF. B05 and B33 have no raw reads and are not in the event. |
| TC-13 | FR-05<br>FR-06 | P2 | Over count | Pallet B out with X01 added, order for 40. Retest of DEF-235. | COUNT\_OVER with the right counts. Light AMBER, horn off. Event published with 41 crates. | 07 | COUNT\_OVER with expected 40, read 41. Light AMBER, horn off. Event published with 41 crates. DEF-235 is fixed. | Pass |   | S004124. EXC line 11:38:35.402, GPO AMBER horn=OFF 11:38:35.432. X01 (...00611.2266836) is in the event. |
| TC-14 | FR-05<br>FR-06 | P1 | Wrong pallet for the order | Pallet B out while LT-9001 (Pallet A) is active. | WRONG\_PALLET. Light RED, horn on. Event withheld. | 08 | WRONG\_PALLET. Light RED, horn on. Event withheld. | Pass |   | S004125. EXC line 13:05:20.054 names S-B against LT-9001. GPO RED horn=ON. "event withheld" line, and no event in the export. |
| TC-15 | FR-05<br>FR-06 | P1 | Sanitation hold | Pallet A out with H01 in place of A40. Count is right. | SANITATION\_HOLD names H01. Light RED, horn on. Event withheld. | 09 | SANITATION\_HOLD names H01. Light RED, horn on. Event withheld. | Pass |   | S004126. EXC line 13:27:54.320, crate ...00616.4856695 (H01). GPO RED horn=ON. "event withheld" line, and no event in the export. |
| TC-16 | FR-06 | P1 | Two exceptions in one session | Pallet A out with H01 added and A39, A40 pulled. | Both COUNT\_SHORT and SANITATION\_HOLD recorded. Highest light wins: RED, horn on. Event withheld. | 10 | Both exceptions were logged, but the light was AMBER with the horn off, and the event was published with H01 in it. It should have been RED with the horn on, and withheld. | Fail | DEF-240 | S004127. Log: COUNT\_SHORT 13:52:27.719, GPO AMBER 13:52:27.749, SANITATION\_HOLD 13:52:27.779, published crates=39 13:52:29.062. H01 is in childEPCs. |
| TC-17 | FR-04 | P1 | Slow inbound | Pallet D in from the yard at walking pace with the inner antennas seeing the nose of the load early. Retest of DEF-236. | Direction IN by the mean-time method. Light GREEN. One receiving event with 12 crates. | 11B | Logged as OUT with NO\_ORDER, RED and horn. No receiving event. By the mean-time method it is IN by 4.64 s. DEF-236 is not fixed. | Fail | DEF-236 | S004129. Raw means (local): YARD 14:41:08.913, WH 14:41:13.556. First qualifying read is WH: D03, antenna 2, 14:41:05.587. Run 11 was void and is not scored. |
| TC-18 | FR-04<br>FR-06 | P2 | Nose out and back | Forks break the door plane with Pallet B, then back up. | DIR\_UNDETERMINED. Light AMBER, horn off. No event. | 12 | DIR\_UNDETERMINED. Light AMBER, horn off. No event. | Pass |   | S004130. Raw means are 0.13 s apart, under the 0.5 s limit. EXC line 15:06:55.616, GPO AMBER horn=OFF, no event in the export. |
| TC-19 | FR-07 | P1 | Repeat pass inside 10 minutes | Pallet A out, brought round by door 98 and out again about 6 minutes later. | Second pass logged DUP\_SUPPRESSED. No second event. Light repeats the earlier result. | 13A, 13B | Second pass, 5 min 58 s after the first closed, was logged DUP\_SUPPRESSED. No second event. Light GREEN again. | Pass |   | S004131 closed 09:05:22.715, event published. S004132 opened 09:11:20.688, DUP\_SUPPRESSED 09:11:29.127, GPO GREEN. No event for S004132. |
| TC-20 | FR-07 | P2 | Repeat pass after 10 minutes | Pallet A out a third time, more than 10 minutes after the published pass closed. | New session and a new shipping event. | 13A, 13C | Third pass, 12 min 9 s after the published pass closed, gave a new session and a new shipping event. | Pass |   | S004133 opened 09:17:31.909. Event published with 40 crates and its own eventID. The 10 minutes run from S004131, the pass that was published. |
| TC-21 | FR-01 | P2 | Back-to-back pallets | Pallets A and B out, second eye trip 4 to 6 s after the first pallet clears. | Two sessions, two events. Each event has its own pallet, order and 40 crates. No crate in both. | 14 | Two sessions, two events. A went out on LT-9001 and B on LT-9002, 40 crates each, none in both. | Pass |   | S004134 and S004135. YARD clear 09:48:07.904, next WH trip 09:48:12.504 (4.6 s). Each event matches its own raw reads. |
| TC-22 | FR-09 | P1 | Serials of the 2026 purchase lot | Pallet C out. C15 to C24 carry the new 12-digit serials. | Every crate URI in the event matches the EPC in the raw reads and the printed label, including the full serial. | 15 | 24 crates in the event and GREEN, but the ten 2026-lot crates (C15 to C24) have the wrong serial. C01 to C14 are right. | Fail | DEF-241 | S004136. C15: tag and label say 260400036995, event says 2701999235. Each of the ten is the true serial less 257,698,037,760 (60 x 2^32). Full list in DEF-241. |
| TC-23 | FR-11 | P1 | No duplicates after a host outage | Host link pulled. Pallets A, B and D out. Link restored. Retest of DEF-234. | Each buffered event reaches CrateHub once. None lost. | 16 | Three loads buffered, three events received, once each, none lost. DEF-234 is fixed. | Pass |   | S004137, S004138, S004139. Flush 11:10:09.418 to 11:10:10.818, then "buffer empty". One eventID per session. Crates match the raw reads (40, 40, 12). |
| TC-24 | FR-11<br>FR-10 | P1 | Buffered events keep order and time | Same runs as TC-23. | Events are sent in the order they happened. eventTime is the session open time, not the time of sending. | 16 | Sent in the right order (A, B, D). eventTime is wrong: it is the time of sending, not the session open time. The three are late by 15:01, 10:53 and 6:44 (min:s). | Fail | DEF-242 | Open / eventTime (UTC): S004137 17:55:08.746 / 18:10:09.628. S004138 17:59:17.167 / 18:10:09.998. S004139 18:03:26.594 / 18:10:10.368. |
| TC-25 | FR-12 | P2 | Reader offline alarm | Network cable pulled from the reader, then put back. | READER\_OFFLINE alarm within 30 s of the pull. Reader reconnects without help within 60 s of the cable going back. Alarm clears. | 17 | Alarm 21.0 s after the pull. Reader back by itself 17.6 s after the cable went in. Alarm cleared. | Pass |   | Pulled 11:32:08, back 11:34:02 (run sheet). Log: READER\_OFFLINE 11:32:29.034, connected 11:34:19.618, cleared 11:34:19.744. |
| TC-26 | FR-11 | P2 | Buffer at capacity | Host link down while 5,000 events are generated, then link restored. | All 5,000 events arrive once and in order. Buffer reports empty. | none | Not run. The event generator is on loan to the Lathrop yard until June 22. | Not Run |   | Run sheet note, B. Snyder, 6/10/2026. |

**Sheet: Defect Log**

| DockLine defect log |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Open and recent defects carried from earlier cycles. Add new ones below. |   |   |   |   |   |   |   |   |   |   |   |   |
| Defect no. | Raised | Found in build | Case | Run | Sev. | Title | Steps to reproduce | Expected | Actual | Evidence | Status | Retest result (build, run, date) |
| DEF-228 | 2026-02-10 | 5.3.0-b1 | TC-03 | 03 | Sev 3 | readPoint missing the .D99 extension | Pallet A out. | readPoint ends in .D99 | readPoint ended in .0 | S002977 | Closed | Passed, 5.3.0-b4, run 01, 3/4/2026 |
| DEF-229 | 2026-02-10 | 5.3.0-b1 | TC-14 | 08 | Sev 2 | Horn silent on WRONG\_PALLET | Pallet B out, LT-9001 active. | RED and horn on | RED, horn off | S002984, GPO line | Closed | Passed, 5.3.0-b4, run 08, 3/4/2026 |
| DEF-230 | 2026-03-04 | 5.3.0-b4 | TC-11 | 05 | Sev 2 | Unprogrammed inlays counted as crates | Pallet A out with F09 and F10. | F tags filtered | COUNT\_OVER, read=42 | S003318 | Closed | Passed, 5.3.0-rc1, run 05, 4/28/2026 |
| DEF-231 | 2026-04-28 | 5.3.0-rc1 | TC-07 | 01 | Sev 1 | Leading zeros dropped from GRAI asset type | Pallet A out. Look at childEPCs. | ...grai:0847219.00616.&lt;serial&gt; | ...grai:0847219.616.&lt;serial&gt;, CrateHub made new crate records | S003702, all 40 crates | Closed | Passed, 5.3.0-rc2, runs 01 and 03, 6/9/2026 |
| DEF-232 | 2026-04-28 | 5.3.0-rc1 | TC-25 | 17 | Sev 4 | READER\_OFFLINE alarm text says "reader reader" | Pull the reader cable. | Clean text | Word repeated in alert email | ops-alerts email 4/28 | Closed | Passed by T. Yang on dev portal, 5/12/2026 |
| DEF-233 | 2026-04-28 | 5.3.0-rc1 | n/a | n/a | Sev 4 | Console shows door as D099 | Open the console, lab profile. | D99 | D099 in the page title only | Screenshot on ticket | Deferred to 5.4 |   |
| DEF-234 | 2026-04-29 | 5.3.0-rc1 | TC-23 | 16 | Sev 1 | Buffered events sent twice after host outage | Pull host link, send three pallets out, restore link. | Three events, once each | Six events, each pair with new eventIDs | S003718 to S003720 | Closed | Passed, 5.3.0-rc2, run 16, 6/10/2026. Three events, once each. The event times on this run are wrong, see DEF-242. |
| DEF-235 | 2026-04-29 | 5.3.0-rc1 | TC-13 | 07 | Sev 2 | COUNT\_OVER leaves light green | Pallet B out with X01 added. | AMBER | COUNT\_OVER logged, light GREEN | S003709, GPO line | Closed | Passed, 5.3.0-rc2, run 07, 6/9/2026 |
| DEF-236 | 2026-04-29 | 5.3.0-rc1 | TC-17 | 11 | Sev 2 | Slow inbound pallet recorded as OUT | Pallet D in from the yard at walking pace, inner antennas pick up the first crates early. | Direction IN, receiving event | Direction OUT, NO\_ORDER, RED | S003713 | Reopened | Failed, 5.3.0-rc2, run 11B, 6/9/2026 (S004129). Still logged OUT, NO\_ORDER, RED and horn, event withheld.<br>Mean read time (local): YARD 14:41:08.913, WH 14:41:13.556. WH is later by 4.64 s, so IN.<br>The first qualifying read is WH (D03, antenna 2, 14:41:05.587), so the result fits the old … |
| DEF-237 | 2026-05-14 | 5.3.0-rc1 | n/a | n/a | Sev 3 | Health line shows buffer=-1 at start-up | Restart the service. | buffer=0 | buffer=-1 on the first health line | Dev portal log 5/14 | Closed | Passed by T. Yang on dev portal, 5/20/2026 |
| DEF-238 | 2026-06-11 | 5.3.0-rc2 | TC-06 | 01 | Sev 3 | eventTimeZoneOffset is -08:00 in June | 1. Profile D99-LAB, site.tz=America/Los\_Angeles, host link up.<br>2. Set LT-9001 active. Take Pallet A out at normal speed, on a date in daylight saving time.<br>3. Open the event in CrateHub test and look at eventTimeZoneOffset. | -07:00, the Sacramento offset on June 9 (FR-10) | -08:00, the winter offset. eventTime itself is right.<br>Local times on CrateHub reports will print one hour early. Rental days are not affected, since CrateHub takes them from eventTime. | S004118, eventTime 2026-06-09T16:12:04.322Z, offset -08:00. Same on all 16 events, both days, sent live or from the buffer.<br>To check: the same load dated in January should give -08:00. | Open |   |
| DEF-239 | 2026-06-11 | 5.3.0-rc2 | TC-09 | 03 | Sev 2 | Reads at exactly -62.0 dBm are not counted | 1. Profile D99-LAB, rssiMin=-62.0, minReads=3, bothSides=true.<br>2. Set LT-9002 active (40 crates). Take Pallet B out with foil over B08, B12, B19, B27, B31 and B36.<br>3. Compare childEPCs with the raw reads for the session.<br>Foil will not give the same signal twice, so replay is surer: raw … | A read at or above -62.0 dBm counts (FR-03). 37 crates in the event: all of Pallet B except B08, B31 and B36. COUNT\_SHORT read=37. | 35 crates in the event, COUNT\_SHORT read=35. B12 and B27 left out.<br>It looks as if the test is "above -62.0", not "at or above". Dropping the two -62.0 reads gives exactly the counts DockLine logged.<br>Sev 2 because the event is there with the wrong count. | S004120. Log rejected=11 accepted=36; raw reads give 9 and 38.<br>B12 (331433B5CC0098C0001D08AE): WH -60.5, WH -62.0 at 16:58:23.548Z, YARD -61.0.<br>B27 (331433B5CC009BC0003A96CF): WH -58.5, -59.5, -60.0, YARD -62.0 at 16:58:25.588Z.<br>No other session has a read at exactly -62.0. | Open |   |
| DEF-240 | 2026-06-11 | 5.3.0-rc2 | TC-16 | 10 | Sev 1 | Hold crate ships on AMBER when the count is also short | 1. In CrateHub test, set H01 (331433B5CC009A00004A1B77) to HOLD-WASH.<br>2. Set LT-9001 active (40 crates).<br>3. Load Pallet A with A39 and A40 taken off and H01 added, 39 crates in all.<br>4. Take it out at normal speed. Watch the light and horn, then look for the event in CrateHub test.<br>To … | COUNT\_SHORT and SANITATION\_HOLD both recorded before the light is set. RED wins, horn on. Event withheld until a supervisor releases it (FR-06). | Both recorded, but light AMBER and horn off. Event published with 39 crates, H01 among them. No "event withheld" line.<br>The light was set after COUNT\_SHORT and before SANITATION\_HOLD. It looks as if the first exception settles the light and the event. | S004127, log:<br>13:52:27.719 COUNT\_SHORT expected=40 read=39<br>13:52:27.749 GPO light=AMBER horn=OFF<br>13:52:27.779 SANITATION\_HOLD ...00616.4856695<br>13:52:29.062 published crates=39 ack=201<br>Hold alone works: run 09, S004126, RED and withheld.<br>Not tested: COUNT\_OVER with a hold crate, … | Open |   |
| DEF-241 | 2026-06-11 | 5.3.0-rc2 | TC-22 | 15 | Sev 1 | Serials of the 2026 purchase lot are sent wrong | 1. Set LT-9003 active (24 crates).<br>2. Take Pallet C out at normal speed. C15 to C24 are from the 2026 purchase lot and have 12-digit serials.<br>3. Compare each childEPC with the tag list, columns E and F.<br>For a bench check without a pallet, decode 331433B5CC009AFCA10D3C83 (C15). | Full 38-bit serial in the URI (FR-09). C15 should be urn:epc:id:grai:0847219.00619.260400036995 | C15 is sent as urn:epc:id:grai:0847219.00619.2701999235. All ten are wrong in the same way. Light GREEN, no exception. C01 to C14 are right.<br>The ten values show that only the low 32 bits of the serial are kept, so any serial over 4,294,967,295 should fail. CrateHub matches on the whole string, … | S004136. Tag serial &gt; serial in event:<br>C15 260400036995 &gt; 2701999235<br>C16 260400044402 &gt; 2702006642<br>C17 260400044826 &gt; 2702007066<br>C18 260400024764 &gt; 2701987004<br>C19 260400020213 &gt; 2701982453<br>C20 260400018960 &gt; 2701981200<br>C21 260400027207 &gt; … | Open |   |
| DEF-242 | 2026-06-11 | 5.3.0-rc2 | TC-24 | 16 | Sev 2 | Buffered events carry the time of sending as eventTime | 1. Pull the host link. Wait for "link down, buffering enabled".<br>2. Take Pallet A out on LT-9001, B on LT-9002 and D on LT-9004, about 4 minutes apart.<br>3. Put the link back about 7 minutes after the last pallet. Wait for "buffer empty".<br>4. Compare eventTime in CrateHub test with each … | eventTime is the session open time, unchanged by the buffer (FR-10, FR-11) | eventTime is the moment the event was sent from the buffer, 0.16 s before recordTime on all three. Late by 15:01, 10:53 and 6:44 (min:s).<br>CrateHub starts and stops rental days from eventTime, so a long outage, or one over midnight, can put a load on the wrong day.<br>The order of sending is … | Open &gt; eventTime (UTC, 2026-06-10):<br>S004137 17:55:08.746 &gt; 18:10:09.628<br>S004138 17:59:17.167 &gt; 18:10:09.998<br>S004139 18:03:26.594 &gt; 18:10:10.368<br>Events sent with the link up have the right eventTime, so this is in the buffer or flush path. | Open |   |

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
| P1 cases | 11 | 5 | 0 | 0 | 16 |
| P2 cases | 8 | 1 | 0 | 1 | 10 |
| All cases | 19 | 6 | 0 | 1 | 26 |
| Release criteria | Met? (Y/N) | Basis |   |   |   |
| At least 95% of cases run (Pass or Fail) | Y | 25 of 26 cases were run (96%). TC-26, 5,000 loads stored during an outage, was not run. The test equipment for it is on loan to the Lathrop yard until June 22. |   |   |   |
| Every P1 case passes | N | 11 of 16 P1 cases pass. Five fail: TC-09, TC-16, TC-17, TC-22 and TC-24. |   |   |   |
| No Sev 1 or Sev 2 defect open | N | Two Sev 1 and three Sev 2 defects are open. They are the first five in the list below. |   |   |   |
| Defects open at end of cycle | Sev. | Case | Effect on the dock if released |   |   |
| DEF-240  Unwashed crate can ship | Sev 1 | TC-16 | If a load is short and also has a crate on wash hold, the crew sees AMBER with no horn, the same as any short load. The shipment goes through with no supervisor check. A hold crate on a full load is stopped correctly. |   |   |
| DEF-241  New crates get the wrong serial number | Sev 1 | TC-22 | Crates bought since April 2026 are recorded under a serial number that is not theirs, so we lose track of them. The light is GREEN, so nobody at the door would know. All ten new crates in the test were wrong. |   |   |
| DEF-236  Slow return taken as going out | Sev 2 | TC-17 | A pallet brought in from the yard at walking pace can get RED and the horn. It is not received until someone corrects it by hand. This was meant to be fixed in this build. |   |   |
| DEF-239  Weakly read crates dropped | Sev 2 | TC-09 | Crates with a tag signal right at the limit are left off the shipment, though they should count. In the test, 2 of 37 were dropped. The crew would see false short counts, and someone has to correct the record. |   |   |
| DEF-242  Wrong times after an outage | Sev 2 | TC-24 | Loads that leave while CrateHub is down are stamped with the time the link came back, 7 to 15 minutes late in the test. Rental days run from that time, so a long or overnight outage can give the wrong day. |   |   |
| DEF-238  Report times one hour early | Sev 3 | TC-06 | Local times on CrateHub reports print one hour early in summer. Nothing changes at the door, and rental days are not affected. |   |   |
| DEF-233  Wrong door name on a screen | Sev 4 | n/a | None. It shows on the lab screen only. Already put off to version 5.4. |   |   |
| Recommendation |   |   |   |   |   |
| Release, or do not release | Do not release. Doors 1 to 12 stay on 5.2.4 this weekend. |   |   |   |   |
| Reason and what is needed for the next build | Two faults are each enough to stop the release: an unwashed crate can go to a customer, and crates bought since April are recorded under the wrong serial number. Watching the lights would not catch them. One shows GREEN, the other looks like an ordinary short load. Three more faults would leave … |   |   |   |   |
| Sign-off | Name |   | Date |   |   |
| Results entered by |   |   |   |   |   |
| Automation manager | T. Berry |   |   |   |   |
| Director of operations | P. Drummond |   |   |   |   |
