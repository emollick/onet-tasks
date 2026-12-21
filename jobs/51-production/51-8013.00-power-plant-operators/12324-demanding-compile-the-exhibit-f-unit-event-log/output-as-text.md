# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_Note\_Exhibit\_F\_Sep1-Nov15\_2026.docx

[Open the file](output/Cover_Note_Exhibit_F_Sep1-Nov15_2026.docx) · Word document, 39 KB

**To:** Jacqueline Friedman, Verdigris Bend Power Partners, LLC **Cc:** Steven Schmidt

**From:** Miguel Price, Lead Control Room Operator, Mingo Ridge Plant Services, LLC **Date:** November 20, 2026

**Subject:** Exhibit F event log and unit summary, September 1 to November 15, 2026

Forms F-1 and F-2 are attached. Whole-period figures (1,825 hours):

| **Unit** | **Equiv. availability** | **Equiv. forced outage rate** | **What drove it**                                                                                                                                                                                                                                                                    |
|----------|-------------------------|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1        | 70.5%                   | 14.1%                         | Planned outage and its extension, 320.9 h. Forced 150.9 h: No. 3 bearing and the failed start after it 56.8, waterwall tube leak 42.3, condenser leak 37.9, lube oil trip 9.2, Line 1 4.8. Deratings 66.5 equivalent h, 51.6 of them forced (fan 1A, circ water pump 1B, tube leak). |
| 2        | 94.0%                   | 5.1%                          | Exhaust joint repair 40.2 h maintenance. Forced 38.4 h: start pack hose 20.2, Lateral B 11.3, gas strainer 4.7, igniter 2.2. Stuck inlet vanes 21.0 equivalent h.                                                                                                                    |
| 3        | 88.6%                   | 16.0%                         | Forced 161.9 h: generator ground 62.3 and still open, coupling 61.7, No. 1 bearing 27.2, Lateral B 10.7. Load gear seal 39.1 h maintenance.                                                                                                                                          |

##### Entries where I made a call

Our status board types several of these differently. On its types the forced rate would read about 5% for Unit 1 and 11% for Unit 3. I do not think those would stand up to the GADS definitions.

| **Entry**                                      | **Entered as**                          | **Reason**                                                                                                                                                                         |
|------------------------------------------------|-----------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Unit 1, Sep 11–13 (1‑003)                      | Forced, not economy                     | The Trust booked a weekend economy shutdown, but the tube leak had to be off before Monday. Reserve starts at release, Sunday 16:30.                                               |
| Unit 1, Oct 14–18 (1‑007 to 1‑009)             | Extension, then forced                  | Your October 12 agreement covers the air heater only. Bearing 3 was never in scope, so forced from October 16, 09:00. The boiler then tripped in the cold start: start-up failure. |
| Unit 1, Oct 24–26 (1‑010)                      | Forced, not maintenance                 | Found on a Saturday; the polisher would last only to Thursday. It could not wait past the following weekend.                                                                       |
| Unit 3, Oct 1–2 (3‑017) and Nov 5–8 (3‑034)    | Forced, not maintenance                 | We chose the hour, not whether. The bearing had to be off that evening, the coupling before Sunday night.                                                                          |
| Unit 3, Sep 18–20 (3‑009)                      | Maintenance, not forced                 | The seal was a drip that could wait to mid-October.                                                                                                                                |
| Unit 2, Sep 17 (2‑013) and Sep 29–30 (2‑022)   | Maintenance; then forced                | Both fell inside a reserve shutdown, but the unit could not have started: oil cooler drained in the first, start pack hose failed in the second.                                   |
| Unit 2, Oct 8 (2‑024)                          | Plant side, not the gas company         | Supply pressure was normal at the custody meter. Our strainer was plugged.                                                                                                         |
| Unit 3, Oct 20 (3‑021)                         | Forced to 19:30, not reserve from 09:00 | No gas, and the Trust wanted the unit.                                                                                                                                             |
| Unit 2, Oct 29 (2‑035); Unit 3, Sep 10 (3‑006) | Unit 2 a start-up failure, Unit 3 not   | Unit 2 missed the 45-minute start time. Unit 3 fired on the second try and made it.                                                                                                |
| Unit 1, Nov 6–11 (1‑013)                       | Maintenance derating                    | Feed pump limit (48 MW) counts only once the fan limit (40 MW) was off, and not during the Line 1 outage.                                                                          |

The DCS clock ran an hour fast from November 1 to 10:12 on November 4; I corrected those times and each line says so. Three small limits fell under the GADS thresholds and are left off. Lateral B and Line 1 are marked outside management control but still count in the rates above. Two Unit 1 outages (1‑008, 1‑010) have no release entry in the shift log, so I ran them through to the start; 5.3 forced hours rest on that. The Notes tab has the detail.

##### Still open

- **Unit 3 generator (3‑040).** Stator is to ground and the rotor has to come out. There is no return date until the winding contractor reports, and none should be quoted.

- **Unit 2 (2‑050)** was on reserve at the close, so its end is blank too.

- **Unit 2 gas strainer.** The rust came from the spool upstream of it. I see no work order for that spool, so it could plug again.

- **Other records.** I have not changed the status board, and the Trust still has September 11–13 as economy. Steven should settle that one with the Trust before December 1.

- **References.** The GADS instructions and IEEE 762 were not in the file; I worked from their standard definitions, and we should check them against the current editions before December 1. Article 9 was not there either, so I have not said what any entry means under it.

## Exhibit\_F\_Forms\_F1\_F2\_Sep1-Nov15\_2026\_Rev0.xlsx

[Open the file](output/Exhibit_F_Forms_F1_F2_Sep1-Nov15_2026_Rev0.xlsx) · Excel workbook, 60 KB

**Sheet: F-1 Event Log**

| EXHIBIT F, FORM F-1: UNIT EVENT LOG |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Verdigris Bend Generating Station |   |   |   |   |   |   |   |   |   |   |   |
| Period from: | 2026-09-01<br>00:00 | Period to: | 2026-11-15 24:00 | Compiled by: | Miguel Price, Lead Control Room Operator |   |   |   |   |   |   |
| Event no. | Unit | Event type | Start (CPT) | End (CPT) | Hours in period | Net available capacity during event, MW | Equivalent hours in period (deratings) | Cause code | Outside mgmt control, Y/N | What happened | Source and basis for the entry |
| 1-001 | 1 | D1 | 2026-08-28 17:20 | 2026-09-04 14:20 | 86.3333 | 52 | 13.9247 | T40 | N | Derating, immediate. Circulating water pump 1B motor tripped on overload and megged to ground. Unit held to 52 net until a spare motor was fitted. Was running when the period opened. | Shift log 31 Aug night, 1800 (pump tripped 28 Aug at 1720, unit held to 52) and 4 Sep day, 1420 (pump in service, released to full load). WO 26-4127. Meter M-01 sits at 51.9 to 52.0 whenever the Trust asks for more. Pump trip cut the load at once, so D1. Only hours from 1 Sep 00:00 are counted. |
| 1-002 | 1 | D2 | 2026-09-09 16:45 | 2026-09-11 22:14 | 53.4833 | 50 | 10.3516 | B10 | N | Derating, delayed. Rear waterwall tube leak at elevation 5C. Load taken to 50 net to ease the wall. | Shift log 9 Sep day, 1040 (leak found), 1310 (50 net or less wanted before end of shift) and 1645 (at 50). M. Arnold e-mail 9 Sep 14:05. WO 26-4166. Meter M-01 at 50 from hour 17:00. Called for at 1310 and needed by 1800, inside 6 h, so D2. Ends when the unit comes off for the same leak. |
| 1-003 | 1 | U3 | 2026-09-11 22:14 | 2026-09-13 16:30 | 42.2667 | 0 |   | B10 | N | Forced outage, postponed. Taken off to repair the 5C tube leak: two tubes, two dutchmen, hydro held. | Breaker open DCS 52-1 seq 884491, 22:14:28. M. Arnold e-mail 9 Sep 14:05: must be off before Monday morning. That is before the end of the next weekend (24:00 Sun 13 Sep), so it is forced, not maintenance. The Trust (release 21:58, e-mail 11 Sep 09:12) and our board have it as economy; the unit … |
| 1-004 | 1 | RS | 2026-09-13 16:30 | 2026-09-14 06:12 | 13.7 | 62 |   | R00 | N | Reserve shutdown. Repair finished, unit released, Trust did not want it until about 06:00 Monday. | Released to the Trust in shift log 13 Sep day, 1630. Breaker closed DCS 52-1 seq 884547, 06:12:02 (log 0610). Start initiated 00:20, seq 884532, 00:20:02; 5 h 52 min against 6 h for a warm start, so no start-up failure. |
| 1-005 | 1 | RS | 2026-09-25 23:20 | 2026-09-28 04:40 | 53.3333 | 62 |   | R00 | N | Reserve shutdown, weekend. Released by the Trust as not needed. | Breaker open DCS 52-1 seq 884831, 23:20:18, closed 28 Sep seq 884870, 04:40:16 (log 2322 and 0440). Trust release 22:45, 'Economy, weekend'. Condensate pump 1A was packed on 26 Sep with 1B lined up and good for start (log 0915), so the unit stayed available. Start 22:55 to 04:40 is 5 h 45 min … |
| 1-006 | 1 | PO | 2026-10-03 00:05 | 2026-10-14 06:00 | 269.917 | 0 |   | B70 | N | Planned outage. Fall 2026 outage, scope and dates approved by the Owner on 17 Feb 2026. | Breaker open DCS 52-1 seq 884971, 00:05:10. Outage schedule Rev 4, approval VBPP-OUT-26-01, window 3 Oct 00:00 to 14 Oct 06:00. Set well ahead with a fixed finish, so PO to the approved finish and no later. The four 52-1 operations on 12 Oct, 14:20 to 14:26, were relay tests in the TEST position … |
| 1-007 | 1 | PE | 2026-10-14 06:00 | 2026-10-16 09:00 | 51 | 0 |   | B50 | N | Planned outage extension. Air heater hot-end baskets took longer than planned; seals had seized and were cut out one at a time. | Outage schedule Rev 4, line 4 (planned finish 12 Oct, actual 16 Oct 09:00) and line 10. The baskets were in the original scope, so the overrun is an extension. J. Friedman reply 12 Oct 16:25 agrees the new date 'for the air heater only'. Ends at shift log 16 Oct day, 0900: boiler side handed back, … |
| 1-008 | 1 | U1 | 2026-10-16 09:00 | 2026-10-18 09:20 | 48.3333 | 0 |   | T10 | N | Forced outage, immediate. No. 3 turbine bearing wiped, found when the turbine was first put on turning gear. Spare lower half scraped in. | Shift log 15 Oct night, 2010 and 0200; 16 Oct day, 0900 ('Holding #1 for No. 3 bearing'). WO 26-4301. Outage schedule line 5: bearings 3 and 4 not in scope. New work outside the scope cannot be an extension, so forced from the minute the planned work ended. No release to the Trust in the log after … |
| 1-009 | 1 | SF | 2026-10-18 09:20 | 2026-10-18 17:45 | 8.4167 | 0 |   | B30 | N | Start-up failure. Boiler tripped on loss of flame during the cold start; No. 4 burner scanner head dead, replaced. | DCS MFT-LOF seq 885231, 09:20:11; breaker closed 52-1 seq 885243, 17:45:16. Shift log 18 Oct day, 0922, 1135, 1205. WO 26-4307. Cold start initiated 02:00, normal 12 h would be 14:00, synchronized 17:45. Start-up failure runs from the fault to the breaker. |
| 1-010 | 1 | U3 | 2026-10-24 23:10 | 2026-10-26 13:05 | 37.9167 | 0 |   | T30 | N | Forced outage, postponed. Condenser tube leak, B waterbox. Three tubes plugged. | Breaker open DCS 52-1 seq 885416, 23:10:11, closed 26 Oct seq 885454, 13:05:16. Shift log 24 Oct day, 0750 (leak). M. Arnold e-mail 24 Oct 10:05: polisher resin lasts to about noon Thu 29 Oct, 'It will not see next weekend'. Found on a Saturday, so the GADS test is the following weekend (to 24:00 … |
| 1-011 | 1 | U1 | 2026-10-31 21:36 | 2026-11-01 05:50 | 9.2333 | 0 |   | T20 | N | Forced outage, immediate. Unit tripped on low turbine lube oil pressure; AC oil pump relief valve stuck part open. | DCS 63QT seq 885595, 21:36:04; breaker closed 52-1 seq 885614, printed 06:50:01, less 1 h = 05:50 (log 0548). Shift log 31 Oct night, 2138. WO 26-4340. The clocks went back at 02:00 on 1 Nov, so the event is 9.23 h, not 8.23. Hot start from 03:10 took 2 h 40 min against 3 h, so no start-up failure. |
| 1-012 | 1 | D1 | 2026-11-05 11:08 | 2026-11-08 16:00 | 76.8667 | 40 | 27.2753 | B40 | N | Derating, immediate. Forced draft fan 1A motor failed phase to phase. Unit ran back by itself to 40 net on fan 1B. | Shift log 5 Nov day, 1108 (trip, good for 40) and 8 Nov day, 1600 (fan back). WO 26-4355. Meter M-01 at 40 throughout. Automatic runback, so D1. |
| 1-013 | 1 | D4 | 2026-11-06 09:00 | 2026-11-11 15:00 | 126 | 48 | 14.9597 | B60 | N | Maintenance derating. Boiler feed pump 1B taken out for its inboard bearing while the unit was already held down by the fan. Limit 48 net on feedwater. | Shift log 6 Nov day, 0900; 8 Nov day, 1600 (now 48, feedwater the limit); 11 Nov day, 1500 (back). WO 26-4346. M. Arnold e-mail 2 Nov 13:20: good to Thanksgiving or later, so D4. Equivalent hours count only where this limit governed: not before 8 Nov 16:00 (fan held it at 40) and not during the … |
| 1-014 | 1 | U1 | 2026-11-10 14:05 | 2026-11-10 18:50 | 4.75 | 0 |   | X20 | Y | Forced outage, immediate. 138 kV Line 1 opened at the remote end in a lightning storm. | DCS 27/59 seq 885867, 14:05:04; breaker closed 52-1 seq 885878, 18:50:28. Transmission Operations e-mail 11 Nov 09:05: shield wire down on the line, no fault at the station end. Outside the plant, so Y. Line given back 16:20, start initiated 16:22, 2 h 28 min against 3 h hot, so no start-up failure … |
| 2-001 | 2 | RS | 2026-08-31 22:41 | 2026-09-01 05:46 | 5.7667 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884211, 22:41:08; closed 1 Sep seq 884222, 05:46:06. Trust release 22:22, 'Reserve'; start call 04:45. Shift log 2241 and 0548. Available and not called, so RS. |
| 2-002 | 2 | RS | 2026-09-01 22:37 | 2026-09-02 05:42 | 7.0833 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884241, 22:37:22; closed 2 Sep seq 884249, 05:42:02. Trust release 22:14, 'Reserve'; start call 04:30. Shift log 2237 and 0542. Available and not called, so RS. |
| 2-003 | 2 | RS | 2026-09-02 22:38 | 2026-09-03 05:51 | 7.2167 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884267, 22:38:16; closed 3 Sep seq 884275, 05:51:01. Trust release 22:11, 'Reserve'; start call 05:09. Shift log 2238 and 0551. Available and not called, so RS. |
| 2-004 | 2 | RS | 2026-09-03 22:43 | 2026-09-04 05:42 | 6.9833 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884297, 22:43:15; closed 4 Sep seq 884306, 05:42:16. Trust release 22:31, 'Reserve, next call tomorrow'; start call 04:32. Shift log 2243 and 0542. Available and not called, so RS. |
| 2-005 | 2 | RS | 2026-09-04 22:57 | 2026-09-08 05:36 | 78.65 | 44 |   | R00 | N | Reserve shutdown over the Labor Day weekend. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884319, 22:57:14; closed 8 Sep seq 884381, 05:36:10. Trust release 22:27, 'Off peak'; start call 04:24. Shift log 2255 and 0539. Available and not called, so RS. |
| 2-006 | 2 | RS | 2026-09-08 22:54 | 2026-09-09 05:52 | 6.9667 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884401, 22:54:26; closed 9 Sep seq 884409, 05:52:08. Trust release 22:22, 'Reserve, next call tomorrow'; start call 04:44. Shift log 2254 and 0552. Available and not called, so RS. |
| 2-007 | 2 | RS | 2026-09-09 22:56 | 2026-09-10 05:52 | 6.9333 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884431, 22:56:18; closed 10 Sep seq 884444, 05:52:28. Trust release 22:43, 'Off peak'; start call 04:44. Shift log 2259 and 0551. Available and not called, so RS. |
| 2-008 | 2 | RS | 2026-09-10 22:55 | 2026-09-11 05:39 | 6.7333 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884465, 22:55:13; closed 11 Sep seq 884475, 05:39:28. Trust release 22:26, 'Reserve, next call tomorrow'; start call 04:56. Shift log 2256 and 0537. Available and not called, so RS. |
| 2-009 | 2 | RS | 2026-09-11 22:54 | 2026-09-14 05:42 | 54.8 | 44 |   | R00 | N | Reserve shutdown over the weekend. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884493, 22:54:22; closed 14 Sep seq 884545, 05:42:27. Trust release 22:29, 'Reserve'; start call 04:59. Shift log 2254 and 0543. Available and not called, so RS. |
| 2-010 | 2 | RS | 2026-09-14 22:33 | 2026-09-15 05:47 | 7.2333 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884565, 22:33:28; closed 15 Sep seq 884572, 05:47:01. Trust release 22:19, 'Reserve, next call tomorrow'; start call 04:36. Shift log 2232 and 0547. Available and not called, so RS. |
| 2-011 | 2 | RS | 2026-09-15 22:50 | 2026-09-16 05:49 | 6.9833 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884585, 22:50:18; closed 16 Sep seq 884595, 05:49:01. Trust release 22:33, 'Reserve, next call tomorrow'; start call 04:48. Shift log 2250 and 0549. Available and not called, so RS. |
| 2-012 | 2 | RS | 2026-09-16 23:05 | 2026-09-17 01:15 | 2.1667 | 44 |   | R00 | N | Reserve shutdown. Not wanted Thursday morning. | Breaker open DCS 52-2 seq 884610, 23:05:28 (log 2306). Trust release 22:46, 'Not needed Thu am. Next call 1600.' Ends when the lube oil cooler was tagged out. |
| 2-013 | 2 | MO | 2026-09-17 01:15 | 2026-09-17 11:40 | 10.4167 | 0 |   | G45 | N | Maintenance outage. Lube oil cooler 2-LOC-1 opened and tubes rodded while the unit was off. | Shift log 16 Sep night, 0115 (tagged out, oil side drained) and 17 Sep day, 1140 (tags off, released to Trust). WO 26-3988, priority 4, required by 31 Oct. With the oil side drained the unit could not run, so this stretch is not reserve, though nobody called for it. Work could have waited for … |
| 2-014 | 2 | RS | 2026-09-17 11:40 | 2026-09-17 16:24 | 4.7333 | 44 |   | R00 | N | Reserve shutdown. Cooler back, waiting for the afternoon call. | Released in shift log 17 Sep day, 1140. Breaker closed DCS 52-2 seq 884625, 16:24:12 (log 1625). Trust start call 15:23. |
| 2-015 | 2 | RS | 2026-09-17 22:51 | 2026-09-18 05:53 | 7.0333 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884631, 22:51:27; closed 18 Sep seq 884640, 05:53:13. Trust release 22:30, 'Reserve, next call tomorrow'; start call 05:06. Shift log 2251 and 0555. Available and not called, so RS. |
| 2-016 | 2 | RS | 2026-09-18 22:53 | 2026-09-21 05:45 | 54.8667 | 44 |   | R00 | N | Reserve shutdown over the weekend. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884659, 22:53:28; closed 21 Sep seq 884699, 05:45:26. Trust release 22:18, 'Off peak'; start call 04:50. Shift log 2252 and 0545. Available and not called, so RS. |
| 2-017 | 2 | RS | 2026-09-21 22:54 | 2026-09-22 05:46 | 6.8667 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884718, 22:54:22; closed 22 Sep seq 884727, 05:46:02. Trust release 22:23, 'Off peak'; start call 04:35. Shift log 2256 and 0546. Available and not called, so RS. |
| 2-018 | 2 | RS | 2026-09-22 22:49 | 2026-09-23 05:37 | 6.8 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884751, 22:49:01; closed 23 Sep seq 884757, 05:37:05. Trust release 22:15, 'Reserve'; start call 04:35. Shift log 2249 and 0540. Available and not called, so RS. |
| 2-019 | 2 | RS | 2026-09-23 22:32 | 2026-09-24 05:43 | 7.1833 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884775, 22:32:18; closed 24 Sep seq 884783, 05:43:10. Trust release 22:15, 'Off peak'; start call 04:32. Shift log 2235 and 0541. Water wash 23:35 to 03:10 on quick connects, back inside half an hour if called (log 2335), so still available. Available and not called, so RS. |
| 2-020 | 2 | RS | 2026-09-24 22:56 | 2026-09-25 05:54 | 6.9667 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 884803, 22:56:22; closed 25 Sep seq 884813, 05:54:16. Trust release 22:43, 'Reserve'; start call 04:44. Shift log 2259 and 0557. Available and not called, so RS. |
| 2-021 | 2 | RS | 2026-09-25 22:44 | 2026-09-29 13:20 | 86.6 | 44 |   | R00 | N | Reserve shutdown. Released by the Trust; no call through the weekend or Monday. | Breaker open DCS 52-2 seq 884829, 22:44:04 (log 2244). Trust release 22:17, 'Reserve'. Ends when the failed start pack hose was found. |
| 2-022 | 2 | U1 | 2026-09-29 13:20 | 2026-09-30 09:30 | 20.1667 | 0 |   | G40 | N | Forced outage, immediate. Hydraulic start pack pressure hose failed at the crimp. Found on rounds with the unit on reserve. | Shift log 29 Sep day, 1320 ('Cannot roll #2 without it') and 30 Sep day, 0930 (hose replaced, cranked to 20 pct, OK for service, Trust told). WO 26-4239. The unit could not have answered a call, so it was not on reserve even though the Trust had no plan for it. Board shows reserve. Times are found … |
| 2-023 | 2 | RS | 2026-09-30 09:30 | 2026-10-02 05:54 | 44.4 | 44 |   | R00 | N | Reserve shutdown. Start pack back in service, unit not called. | Released in shift log 30 Sep day, 0930. Breaker closed DCS 52-2 seq 884951, 05:54:18 (log 0556). Trust start call 2 Oct 05:11. |
| 2-024 | 2 | U1 | 2026-10-08 03:12 | 2026-10-08 07:55 | 4.7167 | 0 |   | G60 | N | Forced outage, immediate. Unit tripped on low fuel gas pressure. Duplex strainer FG-2 element A packed with black scale. | DCS 63FG-2 seq 885056, 03:12:04; breaker closed 52-2 seq 885067, 07:55:10. Log has the trip at 0325; Gas Control saw the flow drop at 03:12, which agrees with the DCS. Log 8 Oct night and the board blame the gas company. Gas Control e-mail 9 Oct: 508 to 514 psig at the custody meter all night, no … |
| 2-025 | 2 | RS | 2026-10-18 23:02 | 2026-10-19 05:53 | 6.85 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885249, 23:02:20; closed 19 Oct seq 885258, 05:53:07. Trust release 22:45, 'Reserve'; start call 05:12. Shift log 2302 and 0553. Available and not called, so RS. |
| 2-026 | 2 | RS | 2026-10-19 22:37 | 2026-10-20 05:46 | 7.15 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885278, 22:37:08; closed 20 Oct seq 885284, 05:46:23. Trust release 22:11, 'Off peak'; start call 04:45. Shift log 2237 and 0546. Available and not called, so RS. |
| 2-027 | 2 | U1 | 2026-10-20 08:47 | 2026-10-20 20:04 | 11.2833 | 0 |   | X10 | Y | Forced outage, immediate. Fuel gas lost; third-party excavation damage to Lateral B. | DCS 63FG-2 seq 885295, 08:47:04; breaker closed 52-2 seq 885308, 20:04:27. Gas Control emergency notice 20 Oct 09:40 and update 19:34 (pressure normal from 19:25). Shift log 20 Oct, 0847, 0905, 1930. Upstream of the custody meter, so X10 and Y. Started as soon as gas was back, first start command … |
| 2-028 | 2 | RS | 2026-10-20 22:55 | 2026-10-21 05:53 | 6.9667 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885312, 22:55:14; closed 21 Oct seq 885320, 05:53:16. Trust release 22:31, 'Reserve'; start call 05:10. Shift log 2258 and 0553. Available and not called, so RS. |
| 2-029 | 2 | RS | 2026-10-21 22:35 | 2026-10-22 05:36 | 7.0167 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885338, 22:35:05; closed 22 Oct seq 885346, 05:36:13. Trust release 22:18, 'Reserve, next call tomorrow'; start call 04:37. Shift log 2235 and 0536. Available and not called, so RS. |
| 2-030 | 2 | RS | 2026-10-22 22:33 | 2026-10-23 05:39 | 7.1 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885365, 22:33:04; closed 23 Oct seq 885374, 05:39:06. Trust release 22:03, 'Reserve'; start call 04:32. Shift log 2231 and 0541. Available and not called, so RS. |
| 2-031 | 2 | RS | 2026-10-23 22:53 | 2026-10-24 22:20 | 23.45 | 44 |   | R00 | N | Reserve shutdown overnight and through Saturday. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885392, 22:53:16; closed 24 Oct seq 885414, 22:20:26. Trust release 22:26, 'Reserve'; start call 21:16. Shift log 2253 and 2221. Available and not called, so RS. |
| 2-032 | 2 | RS | 2026-10-26 22:50 | 2026-10-27 05:52 | 7.0333 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885462, 22:50:05; closed 27 Oct seq 885472, 05:52:24. Trust release 22:27, 'Reserve'; start call 04:49. Shift log 2251 and 0551. Available and not called, so RS. |
| 2-033 | 2 | RS | 2026-10-27 22:35 | 2026-10-28 05:44 | 7.15 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885490, 22:35:10; closed 28 Oct seq 885496, 05:44:03. Trust release 22:23, 'Reserve, next call tomorrow'; start call 04:41. Shift log 2236 and 0547. Available and not called, so RS. |
| 2-034 | 2 | RS | 2026-10-28 22:34 | 2026-10-29 05:26 | 6.8667 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust. | Breaker open DCS 52-2 seq 885516, 22:34:15 (log 2234). Trust release 22:03, 'Reserve, next call tomorrow'. Ends at the first failure to fire, not at the breaker, because the start failed. |
| 2-035 | 2 | SF | 2026-10-29 05:26 | 2026-10-29 07:38 | 2.2 | 0 |   | G20 | N | Start-up failure. Failed to fire twice; igniter in can 1 dead, replaced. | DCS U2-L30FF seq 885526, 05:26:09 and again 05:38; breaker closed 52-2 seq 885534, 07:38:03 (log 0741). WO 26-4331. Start command 05:20, normal 45 min would be 06:05, synchronized 07:38. Runs from the first failure to the breaker. Board shows reserve with a late start. |
| 2-036 | 2 | RS | 2026-10-29 22:47 | 2026-10-30 05:38 | 6.85 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885551, 22:47:20; closed 30 Oct seq 885558, 05:38:26. Trust release 22:23, 'Reserve'; start call 04:35. Shift log 2245 and 0537. Available and not called, so RS. |
| 2-037 | 2 | RS | 2026-10-30 22:41 | 2026-10-31 22:31 | 23.8333 | 44 |   | R00 | N | Reserve shutdown overnight and through Saturday. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885578, 22:41:02; closed 31 Oct seq 885600, 22:31:26. Trust release 22:07, 'Reserve'; start call 21:48. Shift log 2244 and 2231. Available and not called, so RS. |
| 2-038 | 2 | RS | 2026-11-01 23:02 | 2026-11-02 05:43 | 6.6833 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885626, printed 00:02:06, less 1 h = 23:02; closed 2 Nov seq 885636, printed 06:43:03, less 1 h = 05:43. Trust release 22:50, 'Off peak'; start call 04:29. Shift log 2305 and 0545. Available and not called, so RS. |
| 2-039 | 2 | RS | 2026-11-02 22:39 | 2026-11-03 05:47 | 7.1333 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885659, printed 23:39:03, less 1 h = 22:39; closed 3 Nov seq 885668, printed 06:47:02, less 1 h = 05:47. Trust release 22:08, 'Reserve, next call tomorrow'; start call 04:57. Shift log 2239 and 0545. Available and not called, so RS. |
| 2-040 | 2 | RS | 2026-11-03 22:51 | 2026-11-04 05:45 | 6.9 | 44 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885690, printed 23:51:13, less 1 h = 22:51; closed 4 Nov seq 885698, printed 06:45:06, less 1 h = 05:45. Trust release 22:20, 'Reserve'; start call 04:55. Shift log 2251 and 0544. Available and not called, so RS. |
| 2-041 | 2 | D2 | 2026-11-04 14:30 | 2026-11-09 10:15 | 115.75 | 36 | 21.0455 | G10 | N | Derating, delayed. Inlet guide vanes stuck at 71 degrees. Capped at 36 net until the actuator was changed. | Shift log 4 Nov day, 1150 and 1430 (capped), 9 Nov day, 1015 (cap off). WO 26-4351. M. Arnold e-mail 4 Nov 12:15: cap before 17:00, inside 6 h, so D2. Start is the cap, not 1150: meter M-02 shows 43.9 MWh for the hour from 13:00, so the unit still made full load until then. The cap stayed on … |
| 2-042 | 2 | RS | 2026-11-04 22:35 | 2026-11-05 05:54 | 7.3167 | 36 |   | R00 | N | Reserve shutdown overnight. Released by the Trust, not needed until the next call. | Breaker open DCS 52-2 seq 885721, 22:35:22; closed 5 Nov seq 885731, 05:54:24. Trust release 22:00, 'Off peak'; start call 04:46. Shift log 2235 and 0553. Available and not called, so RS. Capacity 36 because derating 2-041 was still on. |

… (48 more rows in the original file)

**Sheet: F-2 Summary**

| EXHIBIT F, FORM F-2: UNIT SUMMARY |   |   |   |   |
|---|---|---|---|---|
| Unit 1 | September | October | November 1 to 15 | Whole period |
| Period hours | 720 | 744 | 361 | 1825 |
| Service hours | 610.7 | 326.017 | 349.417 | 1286.13 |
| Reserve shutdown hours | 67.0333 | 0 | 0 | 67.0333 |
| Forced outage hours, incl. start-up failures | 42.2667 | 97.0667 | 11.5833 | 150.917 |
| Maintenance outage hours | 0 | 0 | 0 | 0 |
| Planned outage hours, incl. extensions | 0 | 320.917 | 0 | 320.917 |
| Available hours | 677.733 | 326.017 | 349.417 | 1353.17 |
| Equivalent forced derated hours | 24.2763 | 0 | 27.2753 | 51.5516 |
| Equivalent maintenance and planned derated hours | 0 | 0 | 14.9597 | 14.9597 |
| Equivalent forced derated hours falling in reserve shutdown | 0 | 0 | 0 | 0 |
| Attempted starts | 2 | 3 | 2 | 7 |
| Actual starts | 2 | 2 | 2 | 6 |
| Net generation, MWh | 33200.5 | 17790 | 17684.6 | 68675.1 |
| Equivalent availability factor, % | 90.7579 | 43.8194 | 85.0919 | 70.5017 |
| Equivalent forced outage rate, % | 10.1909 | 22.9427 | 10.7642 | 14.0892 |
| Unit 2 | September | October | November 1 to 15 | Whole period |
| Period hours | 720 | 744 | 361 | 1825 |
| Service hours | 296.35 | 585.633 | 228.4 | 1110.38 |
| Reserve shutdown hours | 393.067 | 140.167 | 92.4333 | 625.667 |
| Forced outage hours, incl. start-up failures | 20.1667 | 18.2 | 0 | 38.3667 |
| Maintenance outage hours | 10.4167 | 0 | 40.1667 | 50.5833 |
| Planned outage hours, incl. extensions | 0 | 0 | 0 | 0 |
| Available hours | 689.417 | 725.8 | 320.833 | 1736.05 |
| Equivalent forced derated hours | 0 | 0 | 21.0455 | 21.0455 |
| Equivalent maintenance and planned derated hours | 0 | 0 | 0 | 0 |
| Equivalent forced derated hours falling in reserve shutdown | 0 | 0 | 10.0394 | 10.0394 |
| Attempted starts | 18 | 15 | 10 | 43 |
| Actual starts | 18 | 14 | 10 | 42 |
| Net generation, MWh | 11180.1 | 21958 | 8423.9 | 41562 |
| Equivalent availability factor, % | 95.7523 | 97.5538 | 83.0437 | 93.9729 |
| Equivalent forced outage rate, % | 6.3714 | 3.0141 | 8.8263 | 5.1271 |
| Unit 3 | September | October | November 1 to 15 | Whole period |
| Period hours | 720 | 744 | 361 | 1825 |
| Service hours | 289.883 | 494.4 | 106.017 | 890.3 |
| Reserve shutdown hours | 391.033 | 211.717 | 130.983 | 733.733 |
| Forced outage hours, incl. start-up failures | 0 | 37.8833 | 124 | 161.883 |
| Maintenance outage hours | 39.0833 | 0 | 0 | 39.0833 |
| Planned outage hours, incl. extensions | 0 | 0 | 0 | 0 |
| Available hours | 680.917 | 706.117 | 237 | 1624.03 |
| Equivalent forced derated hours | 7.8333 | 0 | 0 | 7.8333 |
| Equivalent maintenance and planned derated hours | 0 | 0 | 0 | 0 |
| Equivalent forced derated hours falling in reserve shutdown | 6.5152 | 0 | 0 | 6.5152 |
| Attempted starts | 14 | 11 | 9 | 34 |
| Actual starts | 14 | 11 | 9 | 34 |
| Net generation, MWh | 11473.6 | 18768.1 | 4155.74 | 34397.4 |
| Equivalent availability factor, % | 93.4838 | 94.9082 | 65.651 | 88.5589 |
| Equivalent forced outage rate, % | 2.6428 | 7.1171 | 53.9091 | 16.0307 |

**Sheet: Cause Codes**

| Code | Cause |
|---|---|
| R00 | Reserve shutdown |
| B10 | Boiler: waterwall tubes |
| B20 | Boiler: superheater tubes |
| B30 | Boiler: burners, igniters, flame scanning and burner management |
| B40 | Boiler: forced draft fans and drives |
| B45 | Boiler: induced draft fans and drives |
| B50 | Boiler: air heater |
| B60 | Boiler: feed pumps and drives |
| B70 | Boiler and turbine: scheduled general overhaul or inspection |
| T10 | Steam turbine: bearings and turning gear |
| T20 | Steam turbine: lube oil system |
| T30 | Condenser: tubes and waterboxes |
| T40 | Circulating water pumps and drives |
| T50 | Steam turbine: valves and controls |
| G10 | Gas turbine: inlet system and guide vanes |
| G15 | Gas turbine: bleed valves and bleed heat |
| G20 | Gas turbine: combustion, nozzles, igniters |
| G25 | Gas turbine: exhaust temperature measurement and spread |
| G30 | Gas turbine: bearings |
| G35 | Gas turbine: couplings and load shafts |
| G40 | Gas turbine: starting system |
| G45 | Gas turbine: lube oil, coolers and load gear |
| G50 | Gas turbine: exhaust duct and joints |
| G60 | Fuel gas conditioning, plant side of custody meter |
| E10 | Generator: stator and rotor |
| E20 | Generator: excitation |
| E30 | Generator breakers and step-up transformers |
| X10 | Fuel gas supply, upstream of custody meter |
| X20 | Transmission system |
| X30 | Weather damage on site |
| X90 | Operating error |
| X99 | Other, describe |

**Sheet: Hours by month**

| Working sheet: Form F-1 hours split by month |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Reads the times on Form F-1. One hour is added to any stretch that crosses 02:00 on 1 November, when the clocks went back. |   |   |   |   | Clock change | 2026-11-01 02:00 |   |   |   |
|   |   |   |   |   | Month start | 2026-09-01 | 2026-10-01 | 2026-11-01 |   |
|   |   |   |   |   | Month end | 2026-10-01 | 2026-11-01 | 2026-11-16 |   |
| Event no. | Unit | Event type | Start | End, or period close | Class | September | October | November 1 to 15 | In period |
| 1-001 | 1 | D1 | 2026-08-28 17:20 | 2026-09-04 14:20 | Derating | 86.3333 | 0 | 0 | 86.3333 |
| 1-002 | 1 | D2 | 2026-09-09 16:45 | 2026-09-11 22:14 | Derating | 53.4833 | 0 | 0 | 53.4833 |
| 1-003 | 1 | U3 | 2026-09-11 22:14 | 2026-09-13 16:30 | Forced | 42.2667 | 0 | 0 | 42.2667 |
| 1-004 | 1 | RS | 2026-09-13 16:30 | 2026-09-14 06:12 | Reserve | 13.7 | 0 | 0 | 13.7 |
| 1-005 | 1 | RS | 2026-09-25 23:20 | 2026-09-28 04:40 | Reserve | 53.3333 | 0 | 0 | 53.3333 |
| 1-006 | 1 | PO | 2026-10-03 00:05 | 2026-10-14 06:00 | Planned | 0 | 269.917 | 0 | 269.917 |
| 1-007 | 1 | PE | 2026-10-14 06:00 | 2026-10-16 09:00 | Planned | 0 | 51 | 0 | 51 |
| 1-008 | 1 | U1 | 2026-10-16 09:00 | 2026-10-18 09:20 | Forced | 0 | 48.3333 | 0 | 48.3333 |
| 1-009 | 1 | SF | 2026-10-18 09:20 | 2026-10-18 17:45 | Forced | 0 | 8.4167 | 0 | 8.4167 |
| 1-010 | 1 | U3 | 2026-10-24 23:10 | 2026-10-26 13:05 | Forced | 0 | 37.9167 | 0 | 37.9167 |
| 1-011 | 1 | U1 | 2026-10-31 21:36 | 2026-11-01 05:50 | Forced | 0 | 2.4 | 6.8333 | 9.2333 |
| 1-012 | 1 | D1 | 2026-11-05 11:08 | 2026-11-08 16:00 | Derating | 0 | 0 | 76.8667 | 76.8667 |
| 1-013 | 1 | D4 | 2026-11-06 09:00 | 2026-11-11 15:00 | Derating | 0 | 0 | 126 | 126 |
| 1-014 | 1 | U1 | 2026-11-10 14:05 | 2026-11-10 18:50 | Forced | 0 | 0 | 4.75 | 4.75 |
| 2-001 | 2 | RS | 2026-08-31 22:41 | 2026-09-01 05:46 | Reserve | 5.7667 | 0 | 0 | 5.7667 |
| 2-002 | 2 | RS | 2026-09-01 22:37 | 2026-09-02 05:42 | Reserve | 7.0833 | 0 | 0 | 7.0833 |
| 2-003 | 2 | RS | 2026-09-02 22:38 | 2026-09-03 05:51 | Reserve | 7.2167 | 0 | 0 | 7.2167 |
| 2-004 | 2 | RS | 2026-09-03 22:43 | 2026-09-04 05:42 | Reserve | 6.9833 | 0 | 0 | 6.9833 |
| 2-005 | 2 | RS | 2026-09-04 22:57 | 2026-09-08 05:36 | Reserve | 78.65 | 0 | 0 | 78.65 |
| 2-006 | 2 | RS | 2026-09-08 22:54 | 2026-09-09 05:52 | Reserve | 6.9667 | 0 | 0 | 6.9667 |
| 2-007 | 2 | RS | 2026-09-09 22:56 | 2026-09-10 05:52 | Reserve | 6.9333 | 0 | 0 | 6.9333 |
| 2-008 | 2 | RS | 2026-09-10 22:55 | 2026-09-11 05:39 | Reserve | 6.7333 | 0 | 0 | 6.7333 |
| 2-009 | 2 | RS | 2026-09-11 22:54 | 2026-09-14 05:42 | Reserve | 54.8 | 0 | 0 | 54.8 |
| 2-010 | 2 | RS | 2026-09-14 22:33 | 2026-09-15 05:47 | Reserve | 7.2333 | 0 | 0 | 7.2333 |
| 2-011 | 2 | RS | 2026-09-15 22:50 | 2026-09-16 05:49 | Reserve | 6.9833 | 0 | 0 | 6.9833 |
| 2-012 | 2 | RS | 2026-09-16 23:05 | 2026-09-17 01:15 | Reserve | 2.1667 | 0 | 0 | 2.1667 |
| 2-013 | 2 | MO | 2026-09-17 01:15 | 2026-09-17 11:40 | Maintenance | 10.4167 | 0 | 0 | 10.4167 |
| 2-014 | 2 | RS | 2026-09-17 11:40 | 2026-09-17 16:24 | Reserve | 4.7333 | 0 | 0 | 4.7333 |
| 2-015 | 2 | RS | 2026-09-17 22:51 | 2026-09-18 05:53 | Reserve | 7.0333 | 0 | 0 | 7.0333 |
| 2-016 | 2 | RS | 2026-09-18 22:53 | 2026-09-21 05:45 | Reserve | 54.8667 | 0 | 0 | 54.8667 |
| 2-017 | 2 | RS | 2026-09-21 22:54 | 2026-09-22 05:46 | Reserve | 6.8667 | 0 | 0 | 6.8667 |
| 2-018 | 2 | RS | 2026-09-22 22:49 | 2026-09-23 05:37 | Reserve | 6.8 | 0 | 0 | 6.8 |
| 2-019 | 2 | RS | 2026-09-23 22:32 | 2026-09-24 05:43 | Reserve | 7.1833 | 0 | 0 | 7.1833 |
| 2-020 | 2 | RS | 2026-09-24 22:56 | 2026-09-25 05:54 | Reserve | 6.9667 | 0 | 0 | 6.9667 |
| 2-021 | 2 | RS | 2026-09-25 22:44 | 2026-09-29 13:20 | Reserve | 86.6 | 0 | 0 | 86.6 |
| 2-022 | 2 | U1 | 2026-09-29 13:20 | 2026-09-30 09:30 | Forced | 20.1667 | 0 | 0 | 20.1667 |
| 2-023 | 2 | RS | 2026-09-30 09:30 | 2026-10-02 05:54 | Reserve | 14.5 | 29.9 | 0 | 44.4 |
| 2-024 | 2 | U1 | 2026-10-08 03:12 | 2026-10-08 07:55 | Forced | 0 | 4.7167 | 0 | 4.7167 |
| 2-025 | 2 | RS | 2026-10-18 23:02 | 2026-10-19 05:53 | Reserve | 0 | 6.85 | 0 | 6.85 |
| 2-026 | 2 | RS | 2026-10-19 22:37 | 2026-10-20 05:46 | Reserve | 0 | 7.15 | 0 | 7.15 |
| 2-027 | 2 | U1 | 2026-10-20 08:47 | 2026-10-20 20:04 | Forced | 0 | 11.2833 | 0 | 11.2833 |
| 2-028 | 2 | RS | 2026-10-20 22:55 | 2026-10-21 05:53 | Reserve | 0 | 6.9667 | 0 | 6.9667 |
| 2-029 | 2 | RS | 2026-10-21 22:35 | 2026-10-22 05:36 | Reserve | 0 | 7.0167 | 0 | 7.0167 |
| 2-030 | 2 | RS | 2026-10-22 22:33 | 2026-10-23 05:39 | Reserve | 0 | 7.1 | 0 | 7.1 |
| 2-031 | 2 | RS | 2026-10-23 22:53 | 2026-10-24 22:20 | Reserve | 0 | 23.45 | 0 | 23.45 |
| 2-032 | 2 | RS | 2026-10-26 22:50 | 2026-10-27 05:52 | Reserve | 0 | 7.0333 | 0 | 7.0333 |
| 2-033 | 2 | RS | 2026-10-27 22:35 | 2026-10-28 05:44 | Reserve | 0 | 7.15 | 0 | 7.15 |
| 2-034 | 2 | RS | 2026-10-28 22:34 | 2026-10-29 05:26 | Reserve | 0 | 6.8667 | 0 | 6.8667 |
| 2-035 | 2 | SF | 2026-10-29 05:26 | 2026-10-29 07:38 | Forced | 0 | 2.2 | 0 | 2.2 |
| 2-036 | 2 | RS | 2026-10-29 22:47 | 2026-10-30 05:38 | Reserve | 0 | 6.85 | 0 | 6.85 |
| 2-037 | 2 | RS | 2026-10-30 22:41 | 2026-10-31 22:31 | Reserve | 0 | 23.8333 | 0 | 23.8333 |
| 2-038 | 2 | RS | 2026-11-01 23:02 | 2026-11-02 05:43 | Reserve | 0 | 0 | 6.6833 | 6.6833 |
| 2-039 | 2 | RS | 2026-11-02 22:39 | 2026-11-03 05:47 | Reserve | 0 | 0 | 7.1333 | 7.1333 |
| 2-040 | 2 | RS | 2026-11-03 22:51 | 2026-11-04 05:45 | Reserve | 0 | 0 | 6.9 | 6.9 |
| 2-041 | 2 | D2 | 2026-11-04 14:30 | 2026-11-09 10:15 | Derating | 0 | 0 | 115.75 | 115.75 |

… (49 more rows in the original file)

**Sheet: Derating hours**

| Working sheet: deratings, split where another event starts or stops |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Equivalent hours = hours x (net maximum - net available) / net maximum. A stretch counts 0 if the unit was in an outage, or if a lower limit already held it down. Stretches in reserve shutdown count. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Event no. | Unit | Class | Net max., MW | Net avail., MW | From | To | Unit at the time | Counts, 1 or 0 | In reserve, 1 or 0 | Hours in period | Equiv. Sep | Equiv. Oct | Equiv. Nov 1 to 15 | Equiv. in period |
| 1-001 | 1 | Forced | 62 | 52 | 2026-08-28 17:20 | 2026-09-04 14:20 | On line | 1 | 0 | 86.3333 | 13.9247 | 0 | 0 | 13.9247 |
| 1-002 | 1 | Forced | 62 | 50 | 2026-09-09 16:45 | 2026-09-11 22:14 | On line | 1 | 0 | 53.4833 | 10.3516 | 0 | 0 | 10.3516 |
| 1-012 | 1 | Forced | 62 | 40 | 2026-11-05 11:08 | 2026-11-08 16:00 | On line | 1 | 0 | 76.8667 | 0 | 0 | 27.2753 | 27.2753 |
| 1-013 | 1 | Maintenance | 62 | 48 | 2026-11-06 09:00 | 2026-11-08 16:00 | On line, held lower by 1-012 | 0 | 0 | 55 | 0 | 0 | 0 | 0 |
| 1-013 | 1 | Maintenance | 62 | 48 | 2026-11-08 16:00 | 2026-11-10 14:05 | On line | 1 | 0 | 46.0833 | 0 | 0 | 10.4059 | 10.4059 |
| 1-013 | 1 | Maintenance | 62 | 48 | 2026-11-10 14:05 | 2026-11-10 18:50 | Forced outage 1-014 | 0 | 0 | 4.75 | 0 | 0 | 0 | 0 |
| 1-013 | 1 | Maintenance | 62 | 48 | 2026-11-10 18:50 | 2026-11-11 15:00 | On line | 1 | 0 | 20.1667 | 0 | 0 | 4.5538 | 4.5538 |
| 2-041 | 2 | Forced | 44 | 36 | 2026-11-04 14:30 | 2026-11-04 22:35 | On line | 1 | 0 | 8.0833 | 0 | 0 | 1.4697 | 1.4697 |
| 2-041 | 2 | Forced | 44 | 36 | 2026-11-04 22:35 | 2026-11-05 05:54 | Reserve shutdown 2-042 | 1 | 1 | 7.3167 | 0 | 0 | 1.3303 | 1.3303 |
| 2-041 | 2 | Forced | 44 | 36 | 2026-11-05 05:54 | 2026-11-05 22:46 | On line | 1 | 0 | 16.8667 | 0 | 0 | 3.0667 | 3.0667 |
| 2-041 | 2 | Forced | 44 | 36 | 2026-11-05 22:46 | 2026-11-06 05:49 | Reserve shutdown 2-043 | 1 | 1 | 7.05 | 0 | 0 | 1.2818 | 1.2818 |
| 2-041 | 2 | Forced | 44 | 36 | 2026-11-06 05:49 | 2026-11-06 22:41 | On line | 1 | 0 | 16.8667 | 0 | 0 | 3.0667 | 3.0667 |
| 2-041 | 2 | Forced | 44 | 36 | 2026-11-06 22:41 | 2026-11-07 07:04 | Reserve shutdown 2-044 | 1 | 1 | 8.3833 | 0 | 0 | 1.5242 | 1.5242 |
| 2-041 | 2 | Forced | 44 | 36 | 2026-11-07 07:04 | 2026-11-07 21:11 | On line | 1 | 0 | 14.1167 | 0 | 0 | 2.5667 | 2.5667 |
| 2-041 | 2 | Forced | 44 | 36 | 2026-11-07 21:11 | 2026-11-09 05:39 | Reserve shutdown 2-045 | 1 | 1 | 32.4667 | 0 | 0 | 5.903 | 5.903 |
| 2-041 | 2 | Forced | 44 | 36 | 2026-11-09 05:39 | 2026-11-09 10:15 | On line | 1 | 0 | 4.6 | 0 | 0 | 0.8364 | 0.8364 |
| 3-014 | 3 | Forced | 44 | 40 | 2026-09-24 20:00 | 2026-09-24 21:32 | On line | 1 | 0 | 1.5333 | 0.1394 | 0 | 0 | 0.1394 |
| 3-014 | 3 | Forced | 44 | 40 | 2026-09-24 21:32 | 2026-09-25 11:22 | Reserve shutdown 3-015 | 1 | 1 | 13.8333 | 1.2576 | 0 | 0 | 1.2576 |
| 3-014 | 3 | Forced | 44 | 40 | 2026-09-25 11:22 | 2026-09-25 20:20 | On line | 1 | 0 | 8.9667 | 0.8152 | 0 | 0 | 0.8152 |
| 3-014 | 3 | Forced | 44 | 40 | 2026-09-25 20:20 | 2026-09-28 06:10 | Reserve shutdown 3-016 | 1 | 1 | 57.8333 | 5.2576 | 0 | 0 | 5.2576 |
| 3-014 | 3 | Forced | 44 | 40 | 2026-09-28 06:10 | 2026-09-28 10:10 | On line | 1 | 0 | 4 | 0.3636 | 0 | 0 | 0.3636 |

**Sheet: Notes**

| Notes to Forms F-1 and F-2, 1 September to 15 November 2026 |   |   |   |
|---|---|---|---|
| Event types used |   |   |   |
| U1 forced outage, immediate. U2 forced outage, delayed (off within 6 h). U3 forced outage, postponed (more than 6 h, but before the end of the next weekend). SF start-up failure. MO maintenance outage (can wait past the end of the next weekend). PO planned outage. PE planned outage extension. RS … |   |   |   |
| The end of the next weekend is 24:00 on Sunday. For a fault found on a Saturday or Sunday it is the Sunday of the following weekend. |   |   |   |
| The GADS instructions and IEEE Std 762 were not among the records supplied. Their standard definitions are applied here from working knowledge and should be checked against the editions in force before the site visit. |   |   |   |
| Clocks |   |   |   |
| Times on the forms are Central prevailing time. The clocks went back at 02:00 on Sunday 1 November, so the period is 1,825 h: 720, 744 and 361. |   |   |   |
| DCS: agrees with the shift log until the clock change. It stayed on summer time until it was set back at 10:12:40 on Wednesday 4 November (DCS seq 885701; shift log 4 Nov, 1012). Breaker times printed from 02:00 on 1 November to then are entered one hour earlier than printed, and the line says so. … |   |   |   |
| Revenue meters: Central Standard Time all year, hour ending. September is the hours from 31 Aug HE24 to 30 Sep HE23, October from 30 Sep HE24 to 31 Oct HE23, November from 31 Oct HE24 to 15 Nov HE24. All hours carry quality A. |   |   |   |
| How the figures are made up |   |   |   |
| Equivalent availability = (available hours - all equivalent derated hours) / period hours. Equivalent forced outage rate = (forced outage hours + equivalent forced derated hours) / (forced outage hours + service hours + equivalent forced derated hours in reserve shutdown). Whole-period rates are … |   |   |   |
| Service hours are period hours less the outage and reserve lines on F-1. The same figure added up separately from the generator breaker record is 1,286.13 h for Unit 1, 1,110.38 h for Unit 2 and 890.30 h for Unit 3, equal to F-2. |   |   |   |
| Starts: an actual start is a generator breaker closing to the bus. A repeat try with no work done in between belongs to the same attempt; a try after a repair is a new one. Unit 1 has one extra attempt on 18 October (scanner replaced) and Unit 2 one on 29 October (igniter replaced). Unit 3 on 10 … |   |   |   |
| Limits looked at and left off Form F-1 |   |   |   |
| Unit and date | Limit | Record | Why it is not an event |
| Unit 1, 22 Sep 08:10 to 17:15 | 61.0 net, burner 6 out for an igniter cable | Shift log 0810 and 1715; WO 26-4211; on the board | 1.0 MW is under 2 percent of net maximum (1.24 MW). Below the GADS reporting threshold. |
| Unit 1, 25 Sep 14:02 to 14:24 | 45 net for induced draft fan changeover | Shift log 1402 and 1424 | 22 minutes. GADS threshold is 30 minutes. |
| Unit 2, 14 Oct 15:06 to 15:30 | 35 net, bleed heat valve sticking | Shift log 1506 and 1530; on the board | 24 minutes. GADS threshold is 30 minutes. |
| Where the control room board differs from Form F-1 |   |   |   |
| The board was not changed. All other board lines agree with F-1 to within about five minutes. |   |   |   |
| Unit and date | Board | Form F-1 | Reason in short |
| Unit 3, 10 Sep | Forced, 05:40 to 06:10 | None. Reserve 3-006 runs to 06:09 | Synchronized inside the 45 min start time. |
| Unit 1, 11 to 14 Sep | Reserve, economy | 1-003 forced (U3), then 1-004 reserve | Tube leak had to be off before Monday. |
| Unit 2, 16 to 17 Sep | Reserve throughout | 2-012 reserve, 2-013 maintenance, 2-014 reserve | Oil side drained from 01:15 to 11:40; unit could not run. |
| Unit 3, 18 to 20 Sep | Forced | 3-009 maintenance (MO) | Seal could wait to the middle of October. |
| Unit 3, 24 to 28 Sep | Not shown | 3-014 derating (D3), 40 net | In the shift log and the Trust log. |
| Unit 2, 25 Sep to 2 Oct | Reserve throughout | 2-021 reserve, 2-022 forced (U1), 2-023 reserve | Start pack failed; unit could not start. |
| Unit 3, 1 to 2 Oct | Maintenance | 3-017 forced (U2) | Had to come off within 6 h. |
| Unit 1, 3 to 18 Oct | Planned throughout | 1-006 PO, 1-007 PE, 1-008 U1, 1-009 SF | Planned work ended 16 Oct 09:00. Bearing 3 was not in scope; then the start failed. |
| Unit 2, 8 Oct | Forced, gas company | 2-024 forced, G60, inside management control | Supply pressure normal at the custody meter; our strainer was blocked. |
| Unit 3, 20 to 21 Oct | Reserve from 09:00 | 3-021 forced to 19:30, then 3-022 reserve | No fuel until then, and the Trust wanted the unit. |
| Unit 1, 24 to 26 Oct | Maintenance | 1-010 forced (U3) | Could not last to the end of the following weekend. |
| Unit 2, 28 to 29 Oct | Reserve to 07:40 | 2-034 reserve, 2-035 start-up failure | Not on the bus within 45 min of the start command. |
| Unit 3, 5 to 8 Nov | Maintenance | 3-034 forced (U3) | Not acceptable on line by Sunday night. |
| Unit 1, 6 to 11 Nov | One limit, 40 MW, to 8 Nov | 1-012 (D1, 40 net) and 1-013 (D4, 48 net) | Feed pump limit took over when the fan came back. |
| Other points in the records |   |   |   |
| Start-ups after outages. Where the shift log has no release to the Trust, the outage runs through the start. This affects 1-008 (tags off 17 Oct 22:30, start initiated 02:00) and 1-010 (chemistry OK 26 Oct 05:40, start initiated 07:30). Had the gaps been taken as reserve, Unit 1 forced hours would … |   |   |   |
| Trust log start calls for Unit 1 at 21:11 on 31 October and 10:06 on 10 November are timed before the trips they follow (21:36 and 14:05). They cannot be right and nothing on the forms rests on them. |   |   |   |
| Shift log 4 November, 1150, has Unit 2 "making 36 and change" with the vanes stuck. Meter M-02 shows 43.9 MWh for the hour from 13:00. The derating 2-041 therefore starts when the cap was put on, 14:30. The log also has the 8 October trip of Unit 2 at 0325; the DCS and Gas Control both have 03:12. |   |   |   |
