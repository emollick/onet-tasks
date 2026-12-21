# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HBH\_U2\_2026\_outage\_completion\_report.docx

[Open the file](output/HBH_U2_2026_outage_completion_report.docx) · Word document, 134 KB

Harbison Bluff Hydro Station. Plan OP-26-U2 rev 1. Records from 2 February to 22 March 2026.  
Issued by A. Medina, Hydro Superintendent. Copy to Memphis generation accounting.  
Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_

The planned work was done, and Unit 2 was released at 1546 CDT on 13 March, 164.78 hours late. **It is not back to normal.** It has been held to 15 MW since 17 March because the turbine guide bearing is short of cooling water. The only automatic trip on that bearing's temperature has been jumpered out, so a hot bearing now depends on the operator.

#### What needs a decision or action

|     | **What the records show**                                                                                                                                                                                                                                                                                                      | **Needed**                                                                                                                                          |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **Guide bearing trip is bypassed.** The 17 March trip was put down to a bad RTD and the trip contact was jumpered to run. The RTD is good: it measured 37.6 C with the panel at 38. The jumper is not in the temporary modification register and no approval is on record. \[WO-26-0507, SS-U2\]                               | Take the jumper out now, on line, half an hour. Do not wait for 28 March.                                                                           |
| 2   | **Guide bearing is still getting hotter.** It was at 67.5 C at 15 MW on 22 March, up 0.44 C a day, with flow down to 16 gpm against a normal 40 to 44. On that trend it alarms at 68 C about 24 March and is near 70 C by 28 March. Trip is 75 C. \[Historian\]                                                                | Set operating limits until the cooler is cleaned. Proposed: cut load again at 68 C, take the unit off at 72 C. Or bring the cooler job forward.     |
| 3   | **A permit shows a plant worker in the scroll case while the gates were stroked.** On 12 March the clearance was lifted from 1400 to 1432 and the gates moved eight times from 1406 to 1428. The permit has the worker inside from 1338 to 1445. No injury is recorded. \[CSE-26-019, CL-26-014 lift 3, SER 419871 to 419887\] | Open a safety review. Until it is done, confirm the space is clear in person, not by radio, before any lift.                                        |
| 4   | **Three more gate links may have the same flaw.** Gates 3, 9 and 17 have links from the same 2009 casting heat as the one that cracked at gate 14. None has been examined. There is no spare. \[Equipment record, WO-26-0488\]                                                                                                 | 28 March has room to test one. Either get the window moved to 1530 and test all three, or accept two until 16 May. Have the shop make spares first. |
| 5   | **Stator winding did not pass its last test.** PI was 1.56 and the minimum for this 1997 winding is 2.0. The sheet says PASS on an older rule. The heaters have been tagged out since 3 February. \[TS-26-02, CL-26-022\]                                                                                                      | Put the heaters back by 27 March and retest on 28 March. Accept running until then. The unit has been warm on load.                                 |
| 6   | **The battery is not good for five years.** It tested at 87.1 pct, down from 98.3 pct in 2021. That calls for a test every year. \[TS-26-05\]                                                                                                                                                                                  | Do not move the PM to 2031. Set it for February 2027.                                                                                               |
| 7   | **The overrun is not one planned extension.** 87.70 hours was runner repair. 77.07 hours was the gate 14 link, which was outside the plan and counts as a forced outage. The 15 MW limit is a forced derating. It is logged as "river". \[HF-31 tab 1\]                                                                        | Memphis to correct its entry and confirm the GADS types. See section 2.                                                                             |
| 8   | **The RTD change is not needed on 28 March,** or at all on this evidence. The parts are not due until 14 April.                                                                                                                                                                                                                | Use the time for the bearing trip check, stator retest and breaker timing. \[HF-31 tab 7\]                                                          |

#### 1. What was done and what we found

All 24 plan items were worked. Of 31 work orders in the record, 21 close, 6 close with exceptions, 3 stay open and 1 is a duplicate to cancel. \[HF-31 tab 3\]

- **Runner.** Cavitation on six blades, 609 sq in, up to 11/16 in deep. It took 148 lb of weld against an estimate of 60 lb. The last repair, in 2022, took 52 lb. No cracks. Final PT clean. \[TS-26-10\]

- **Gate 14 link.** Cracked about half through, found on the first dry stroke on 10 March. Ridgeway's verbal report was fatigue from a casting flaw. New link from plate fitted 12 March. Gates then closed in 7.4 to 7.5 s, limits 7.0 to 8.0. \[Log 10 and 11 Mar, TS-26-08\]

- **Guide bearing.** Clearances and babbitt good. The oil cooler was not opened. Cooling water strainer basket 2B had a 5 in split and went back in because there was no spare. \[TS-26-06, WO-26-0417\]

- **Electrical.** Rotor, relays and T2 oil good. Stator good as found but not as left. Battery down to 87.1 pct. The breaker 52G-2 test sheet, TS-26-09, is missing, so its timing is not proved. \[TS-26-01 to 05, 11\]

- **Return tests.** Full load rejection reached 131 pct speed and 63 psi, inside limits of 145 pct and 71 psi. Overspeed tripped at 139.6 pct. \[TS-26-13\]

#### 2. Why we finished late

The plan ended on 6 March at 1800. The runner was still being welded and its last PT was on 9 March, six days behind plan. The gate links were not in the plan, so from the time the crack was found the outage counts as forced. The plan allowed three days from last PT to release, so the runner alone would have put release at about 12 March. That last figure is an estimate and is not used in the hours.

| **Event** | **GADS type**                | **Start**       | **End**         | **Hours** | **Cause**                             |
|-----------|------------------------------|-----------------|-----------------|-----------|---------------------------------------|
| 1         | PO, planned outage           | 2 Feb 0547 CST  | 6 Mar 1800 CST  | 780.21    | Annual outage                         |
| 2         | PE, planned extension        | 6 Mar 1800 CST  | 10 Mar 1042 CDT | 87.70     | Runner repair ran long                |
| 3         | U1, forced outage            | 10 Mar 1042 CDT | 13 Mar 1546 CDT | 77.07     | Gate 14 link cracked                  |
| 4         | RS, reserve shutdown         | 14 Mar 2204 CDT | 15 Mar 0558 CDT | 7.90      | Dispatcher, valley load               |
| 5         | U1, forced outage            | 17 Mar 0352 CDT | 17 Mar 1321 CDT | 9.47      | Guide bearing hot, cooling water lost |
| 6         | D1, forced derating to 15 MW | 17 Mar 2108 CDT | Open            | 122.86    | Guide bearing hot, cooling water low  |

Times are from the sequence of events recorder, put into plant time. Event 6 is counted to the end of 22 March. For the 1,175 hour period: service 212.64 h, available 220.54 h, planned outage 867.92 h, forced outage 86.55 h, equivalent forced derated 46.07 h. Availability factor is 18.77 pct and equivalent availability factor 14.85 pct. \[HF-31 tabs 1 and 2\]

#### 3. How the unit has run since

It ran normally at 24 MW from 13 to 16 March, with the guide bearing at 56 C and 42 gpm. On 16 March at 2245 the strainer was put on the split basket, 2B. Flow fell from 41 to 17 gpm within hours, both RTDs climbed together, and the unit tripped at 0352 on 17 March. It went back on line at 1321 with 2A cleaned but flow still at 19 gpm. The bearing alarmed again at 2050 and load was cut to 15 MW at 2108. \[Historian, SER 420085 to 420145, Log 16 and 17 Mar\]

(picture)

*Guide bearing temperature and cooling water flow, 16 to 22 March, plant time. Historian, 10 minute readings.*

The two RTDs stayed about 1.2 C apart before, during and after the trip, so RTD A was not drifting. Our opinion is that debris passed the split basket and fouled the oil cooler. Opening the cooler will settle it. The "river" reason in the log does not fit: headwater held at 612.0 ft and about 950 cfs more went over the spillway when load came off.

#### 4. What shape it is in now

| **Good**                                                                                                                                                                     | **Not good**                                                                                                                                                                                                                  |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Runner, guide bearing clearances as of 25 February, gate timing, rotor, relays, governor oil, brakes, thrust bearing (58 C), shaft vibration (2.8 to 3.9 mils, alarm 8), T2. | Guide bearing cooling and trip. Stator winding not proved dry. Generator heaters off. Gate links 3, 9 and 17 not examined. Breaker timing not proved. Draft tube door dripping on its old gasket. Battery needs yearly tests. |

#### 5. What is still open

| **When**                   | **Work**                                                                                                          | **Request**           |
|----------------------------|-------------------------------------------------------------------------------------------------------------------|-----------------------|
| Now, on line               | Remove jumper and restore trip. Tag strainer side 2B "do not use".                                                | WR-01, 03             |
| By Fri 27 March, on line   | Fit new basket 2B, due 26 March. Put generator heaters back in service.                                           | WR-03, 04             |
| Sat 28 March, 0600 to 1400 | Mechanical: clean oil cooler, test one gate link. Electrical: prove bearing trips, stator retest, breaker timing. | WR-02, 05, 06, 07, 08 |
| 16 to 17 May, unwatered    | Other two gate links, draft tube door gasket (due 24 April), gate 14 clearances.                                  | WR-06, 09, 10         |
| February 2027              | Battery performance test.                                                                                         | WR-11                 |

#### 6. What the records do not settle

| **Question**                                                                                     | **Who has to answer**                                                               |
|--------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| Was the scroll case clear on 12 March from 1400 to 1432, who checked, and who was the attendant? | Superintendent's safety review. People are named on CSE-26-019 and the lift record. |
| When was the jumper placed and who approved it?                                                  | D. Aguilar                                                                          |
| Where is TS-26-09? Were trips from 38UG-A, 49G and 39 checked?                                   | D. Aguilar                                                                          |
| Why does the recorder show 60 seconds between the overspeed switch and the lockout on 13 March?  | D. Aguilar, S. Henderson                                                            |
| Why was load cut to 15 MW on 17 March?                                                           | A. Nichols                                                                          |
| Written MT reports for both gate 14 links, and who approved plate in place of cast steel?        | J. Reed, with Ridgeway                                                              |
| What completion date was the dispatcher given on 6 March?                                        | A. Medina                                                                           |
| Are the GADS types right under the current rules?                                                | Memphis generation accounting                                                       |

**Sources.** SER: sequence of events recorder, by sequence number. Log: operator shift log. TS: test sheet. CSE: confined space permit. CL: clearance. SS-U2: setting sheet rev 9, in the equipment record. HF-31: the unit outage record filed with this report. Minimums for the stator and battery are from IEEE 43 and IEEE 450, which are not in the packet.

## HBH\_U2\_HF-31\_unit\_outage\_record.xlsx

[Open the file](output/HBH_U2_HF-31_unit_outage_record.xlsx) · Excel workbook, 31 KB

**Sheet: 1 Events**

| HF-31  Unit outage record   Event record |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Station: Harbison Bluff   Unit: 2   Record period: 02 Feb 2026 0000 to 22 Mar 2026 2400 |   |   |   |   |   |   |   |   |
| Event no. | Event type (GADS) | Start, plant time | End, plant time | Duration, hours | Available MW | Cause, plain words | Source of times and cause | Remarks |
| 1 | PO<br>Planned outage | 2026-02-02 05:47 | 2026-03-06 18:00 | 780.213 | 0 | Annual outage, plan OP-26-U2 rev 1. | Start: SER 418227, 52G-2 open 05:47:12. End: approved plan, estimated completion 6 Mar 1800. | Log has off line at 0550 (written rounded). Plan start was 0600. The plan was never revised, so 6 Mar 1800 stands as the estimated completion. |
| 2 | PE<br>Planned outage extension | 2026-03-06 18:00 | 2026-03-10 10:42 | 87.7047 | 0 | Runner cavitation repair ran long. Damage was worse than planned: 148 lb of weld against an estimate of 60 lb. This is plan item 2, original scope. | Start: plan. End: SER 419773, gate position deviation alarm 09:42:17 UTC-6. Cause: TS-26-10 (last PT 9 Mar); WO-26-0413; Log 2 Mar 0810, 6 Mar 1800, 9 Mar 1650. | Crosses the 8 Mar clock change, so one hour comes off the clock difference. Ends when the gate 14 link was found cracked, because links are not in the plan scope. |
| 3 | U1<br>Unplanned (forced) outage, immediate | 2026-03-10 10:42 | 2026-03-13 15:46 | 77.0711 | 0 | Wicket gate 14 link found cracked about half through on the first dry stroke. No spare. New link made in Memphis and fitted, then stroke retest, final electrical, water up and test runs. | Start: SER 419773. End: SER 419945, 52G-2 closed 14:46:33 UTC-6; release in Log 13 Mar 1555. Cause: Log 10 Mar 1055 and 1130; WO-26-0488; plan, "Not in scope". | Ends at the last closure before release. The two earlier closures on 13 Mar (1012 to 1050 and 1106 to 1131) were test runs and stay inside the outage. Not returned to PE after the link was fitted, because an extension has to follow straight on from the planned outage. |
| 4 | RS<br>Reserve shutdown | 2026-03-14 22:04 | 2026-03-15 05:58 | 7.8953 | 24 | Off at dispatcher request, valley load. Unit available on 10 minutes notice. | SER 419996 (21:04:30 UTC-6) and 420016 (04:58:13 UTC-6). Reason: Log 14 Mar 2210 and 15 Mar 0605. | Log times are 6 and 7 minutes later than the recorder. |
| 5 | U1<br>Unplanned (forced) outage, immediate | 2026-03-17 03:52 | 2026-03-17 13:21 | 9.4744 | 0 | Tripped on high turbine guide bearing temperature. The bearing was hot: its cooling water flow had fallen from 41 to 17 gpm after the strainer was swapped to the split basket, 2B. | SER 420102 and 420103 (02:52:41 UTC-6); SER 420131 (12:21:09 UTC-6). Cause: historian 16 Mar 2240 to 17 Mar 0350 CDT; Log 16 Mar 2245; WO-26-0417; WO-26-0507. | The log (0405) and WO-26-0509 say bad RTD. The records do not support that. RTD A and RTD B rose together about 1.2 C apart, the same gap as before and since, and the element measured 114.6 ohm, which is 37.6 C, with the panel at 38 and B at 37. Where the restriction sits is an opinion until the … |
| 6 | D1<br>Unplanned (forced) derating, immediate | 2026-03-17 21:08 | OPEN at end of period. Counted to 22 Mar 2026 2400 CDT | 122.861 | 15 | Held to 15 MW by high turbine guide bearing temperature. Cooling water flow is still low. | SER 420145, load setpoint 15.0 MW at 20:08:19 UTC-6, 18 minutes after SER 420144, RTD A high alarm. Historian 17 to 22 Mar. | The log (17 Mar 2115) gives the reason as "river". The data do not show a river limit: headwater held at 612.0 ft and spill rose from about 260 to 1,225 cfs when load came off. A. Nichols should confirm why he cut load. MW lost 9. |
| Not an event: U2 was at 20 MW for rack raking on 15 Mar, 14:09:48 to 14:32:05 CDT (SER 420031, 420032), 0.37 h. That is under the 30 minute GADS threshold for a derating. |   |   |   |   |   |   |   |   |
| Times: the SER, historian and tagging system all run on UTC-6 with no daylight saving. One hour is added to their times from 8 March to get plant time. Durations are true elapsed hours from the recorder, shown to two decimals. |   |   |   |   |   |   |   |   |
| The GADS rules are not in the packet. Types are applied from general knowledge of them. Memphis generation accounting should confirm them against the current edition when adding cause codes, mainly events 2, 3 and 6. |   |   |   |   |   |   |   |   |
| Memphis has been carrying 6 Mar 1800 to 13 Mar as one planned extension caused by the gate 14 link. This record replaces that with events 2 and 3. |   |   |   |   |   |   |   |   |

**Sheet: 2 Hours**

| HF-31  Unit outage record   Hours for the record period |   |   |
|---|---|---|
| Station: Harbison Bluff   Unit: 2   Record period: 02 Feb 2026 0000 to 22 Mar 2026 2400 |   |   |
| Item | Hours or percent | How figured |
| Period hours | 1175 | 49 days x 24 = 1,176, less 1 hour lost at the clock change on 8 March. |
| Service hours | 212.641 | Period less all outage and reserve hours. Check, by breaker intervals: 5.79 (2 Feb) + 30.30 (13 to 14 Mar) + 45.91 (15 to 17 Mar) + 130.65 (17 to 22 Mar) = 212.64 from unrounded times. Test running on 13 March before release is not counted. |
| Reserve shutdown hours | 7.8953 | Event 4. |
| Available hours | 220.536 | Service plus reserve shutdown. |
| Planned outage hours, including extension | 867.918 | Event 1, 780.21 planned, plus event 2, 87.70 extension. |
| Forced outage hours | 86.5456 | Event 3, 77.07, plus event 5, 9.47. |
| Maintenance outage hours | 0 | None in the period. |
| Equivalent forced derated hours | 46.073 | Event 6: 122.86 h x 9 MW lost / 24 MW net maximum capacity. Event is open, counted to the cutoff. |
| Availability factor | 0.1877 | Available hours / period hours. |
| Equivalent availability factor | 0.1485 | (Available hours less equivalent derated hours) / period hours. |
| Figured from unrounded times, so a sum of the two-decimal figures can be out by 0.01. |   |   |

**Sheet: 3 Work orders**

| HF-31  Unit outage record   Work order close-out |   |   |   |   |   |
|---|---|---|---|---|---|
| Station: Harbison Bluff   Unit: 2   Record period: 02 Feb 2026 0000 to 22 Mar 2026 2400 |   |   |   |   |   |
| WO | Title | CMMS status now | Status for the record | Reason and evidence | Follow-up WR no. |
| WO-26-0412 | U2 unwater, stoplogs, main clearance, water up | COMP | CL | Unwatered 3 Feb 0215, watered up 12 Mar 2355 (Log). Head gate full open 12 Mar 23:48 CDT (SER 419904). CL-26-014 released. Load rejection and overspeed results are within design limits, TS-26-13. |   |
| WO-26-0413 | U2 runner inspection and cavitation repair | COMP | CL | Six blades, 148 lb, PT clean on every repair, template within 1/16 in, accepted 9 Mar 1650. TS-26-10. This job set the finish date up to 10 March. |   |
| WO-26-0414 | U2 wicket gate clearances | COMP | CL | All 20 gates inside limits. TS-26-07, CSE-26-014. Taken 3 Mar, before the new gate 14 link went in, see WR-10. |   |
| WO-26-0415 | U2 wicket gate dry stroke and timing | COMP | CL | Retest 12 Mar: closing 7.4 to 7.5 s against 7.0 to 8.0 s, all 20 gates followed. TS-26-08. First try on 10 Mar stopped at gate 14. A permit shows a man in the scroll case during the retest. That is a safety question, not a test result. See late entry for 12 Mar 1400. |   |
| WO-26-0416 | U2 turbine guide bearing inspection | COMP | CL | 25 Feb: clearances 0.016 to 0.017 in, limits 0.012 to 0.022, babbitt bond sound, 88 gal new oil. TS-26-06. Cooler was not opened. The overheating on 17 March came later and is carried on WO-26-0509. |   |
| WO-26-0417 | U2 TGB cooling water strainer service | COMP | CX | Basket 2A cleaned. Basket 2B went back in with a split about 5 in long (WO comment). No log entry or tag warned of it and the unit was put on 2B on 16 Mar 2245. Replacement basket PO-77138 due 26 Mar. | WR-03 |
| WO-26-0418 | U2 thrust bearing oil sample and cooler leak test | COMP | CL | 50 psi for 1 h, no drop (Log 13 Feb 1000). Oil normal per lab 24 Feb (WO comment). Thrust metal steady at 58 C since return. The lab report itself is not in the packet and should be filed. |   |
| WO-26-0419 | U2 shaft seal repack | COMP | CL | 8 new rings. Light scoring on the sleeve, judged OK to run. WO comment; Log 6 Feb 1330. |   |
| WO-26-0420 | U2 stator IR and PI, as found and as left | COMP | CX | As found is good. As left is not: PI 1.56 against a minimum of 2.0 for this winding. The PASS on TS-26-02 used the rule for windings made before about 1970. This stator was rewound in 1997. Retest needed. | WR-07 |
| WO-26-0421 | U2 rotor IR and pole drop | COMP | CL | 38 megohm at 14 C. All 60 poles within 10 pct of average, worst is pole 23 at 4.2 pct low. TS-26-03. |   |
| WO-26-0422 | U2 generator clean and wedge check | COMP | CL | Cleaned 6 to 20 Feb. 4 loose end wedges re-tightened, inside plan scope. WO comment; Log 6 Feb 0840. The heater clearance hung for this job is still up, carried on WO-26-0435. |   |
| WO-26-0423 | U2 collector rings and brushes | COMP | CL | Rings stoned, 12 of 24 brushes changed. Log 20 Feb 1100; stores issue. |   |
| WO-26-0424 | U2 generator brake pads | INPRG | CL | Work is complete though CMMS was never keyed. 8 pads changed 13 Feb, all return free. TS-26-14; Log 13 Feb 1540; stores issue. SER shows brakes applying and releasing since. CMMS needs the finish date, 13 Feb 2026. |   |
| WO-26-0425 | U2 governor oil filter | COMP | CL | 310 gal filtered, ISO 17/15/12 after, filters changed. WO comment; Log 27 Feb 1445. |   |
| WO-26-0426 | U2 protective relay calibration and lockout trip checks | COMP | CL | Every as-left setting inside tolerance. TS-26-04. The sheet does not list trip checks from 38UG-A, 49G or 39, which SS-U2 shows tripping the lockouts. D. Aguilar to say if they were done. |   |
| WO-26-0427 | Station battery performance test | COMP | CX | 6 h 58 min of 8 h = 87.1 pct. Above the 80 pct replacement point, but down 11.2 points since 2021 and under 90 pct, which by IEEE 450 means yearly tests. Next due Feb 2027, not Feb 2031. TS-26-05; equipment record section 3. | WR-11 |
| WO-26-0428 | U2 generator breaker 52G-2 maintenance and timing | COMP | OP | TS-26-09 is called out but is not in the packet. There are no timing or contact resistance readings to judge against the limits. SER shows four test operations on 17 Feb but not speed. Close when the sheet is produced or the breaker is timed again. | WR-08 |
| WO-26-0429 | T2 GSU oil sample and DGA | COMP | CL | Lab normal, no acetylene, gases flat over three years. TS-26-11. |   |
| WO-26-0430 | HG-2 seals and hoist brake | COMP | CL | Upstream and side seals replaced, brake adjusted. Log 10 Feb 1600, 12 Feb 1500. |   |
| WO-26-0431 | U2 draft tube access door gasket | COMP | CX | Door was closed on the old gasket because the new one never came (Log 12 Mar 1545). It drips (Log 12 Mar 2115, 22 Mar 1400). CMMS comment leaves this out. Gasket PO-77071 now due 24 Apr. | WR-09 |
| WO-26-0432 | U2 vibration probe calibration | COMP | CL | 4 probes done. Running readings 2.8 to 3.9 mils, alarm 8. TS-26-12. |   |
| WO-26-0433 | U2 penstock drain valve overhaul | COMP | CL | New seat and packing, stroked 4 Mar 1330 (Log). Worked properly at water up (WO-26-0412). |   |
| WO-26-0434 | U2 generator CO2 bottle weights | COMP | CL | 12 bottles, lightest 96 pct. WO comment. No weight sheet in the packet. |   |
| WO-26-0435 | U2 generator space heater check | COMP | CX | All 6 elements good, 4.1 to 4.3 A. The heaters were never put back: CL-26-022 is still active with 52-H2 tagged open since 3 Feb. They were off for the final megger, with the pit at 88 pct RH. | WR-04 |
| WO-26-0479 | U2 scroll case staging removal and FME check | COMP | CL | Planks and clamps out, all gates walked, clean. CSE-26-019; WO comment. Closing the job does not settle the permit question for 12 Mar 1400 to 1432. The permit lists a Ridgeway attendant, though Log 9 Mar 1650 has the welders leaving on 10 Mar. |   |
| WO-26-0488 | U2 gate 14 link cracked, replace | COMP | CX | New link fitted 12 Mar 1320, retest good. The old link was from foundry heat H-2207. Gates 3, 9 and 17 have links from the same heat, fitted the same year, and none has been examined. MT reports for the old and new links are not in the packet. | WR-06<br>WR-10 |
| WO-26-0489 | Wicket gate link broke gate 14 | OPEN | XX | Duplicate raised by night shift, Log 10 Mar 2140. Work is carried by WO-26-0488. |   |
| WO-26-0490 | Make gate link from plate, Memphis shop | COMP | CL | Link made, on site 12 Mar 0915 and fitted. CMMS has it against HBH-U1. It is a Unit 2 job and the equipment code should be corrected. |   |
| WO-26-0503 | Rake U2 racks | COMP | CL | Done 15 Mar. Load to 20 MW and back to 24. Log 15 Mar 1410; SER 420031, 420032. |   |
| WO-26-0507 | Replace U2 TGB RTD 2A | WMATL | OP | The element is good (see event 5), so it does not need changing. What is open is the jumper this job put across TB14-7/8. Close when the jumper is out and the loop and trip are proved. Then cancel the RTD change and hold the two RTDs (PO-77171) as spares. | WR-01<br>WR-05 |
| WO-26-0509 | U2 trip 17 March, cause and follow up | OPEN | OP | Cause as keyed, "RTD", is not supported. Cause is loss of cooling water to the bearing. It should not close with 0507. Close when the cooler has been opened, what was found is written down and the bearing holds normal temperature at 24 MW. | WR-02 |
| 31 work orders: 21 CL, 6 CX, 3 OP, 1 XX. All 24 plan items are here, with station battery (0427) and T2 (0429). Left out: U1, U3 and other common jobs (0398, 0401, 0405, 0409, 0447, 0452, 0463, 0498, 0512). |   |   |   |   |   |
| Where a job has no numbered test sheet, the WO comment and the log are its record. |   |   |   |   |   |

**Sheet: 4 Tests**

| HF-31  Unit outage record   Test results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Station: Harbison Bluff   Unit: 2   Record period: 02 Feb 2026 0000 to 22 Mar 2026 2400 |   |   |   |   |   |   |
| Sheet | Test | Date | Result as measured | Acceptance basis | Disposition | Remarks |
| TS-26-01 | Stator IR and PI, as found | 4 Feb 2026 0940 | 1 min 640 megohm, 10 min 1,700 megohm, 26 C. PI 2.66. | IEEE 43-2013, form wound winding made after about 1970: 100 megohm at 40 C and PI 2.0 (Class F). Stator rewound 1997, equipment record section 2. | Accepted | About 530 megohm at 40 C. In line with 2013 to 2022. The sheet used kV + 1 = 14.8 megohm, which is the wrong rule for this winding, but it passes either way. |
| TS-26-02 | Stator IR and PI, as left | 12 Mar 2026 1605 | 1 min 212 megohm, 10 min 331 megohm, 14 C. PI 1.56. | IEEE 43-2013, form wound winding made after about 1970: 100 megohm at 40 C and PI 2.0 (Class F). Stator rewound 1997, equipment record section 2. | Not accepted. Retest, WR-07 | PI is below 2.0. At 40 C the 1 min reading is about 148 megohm by the IEEE 43-2013 factor, or about 35 by the older halving rule, so the IR is not clear cut either. Pit was cold and damp, 88 pct RH, heaters tagged out. Surface moisture is the likely cause (opinion). Tester entered PASS. |
| TS-26-03 | Rotor IR and pole drop | 20 Feb 2026 (pole drop), 12 Mar 2026 (IR) | 38 megohm, 500 V dc, 14 C. Pole drop 3.83 to 4.09 V, average 4.00 V. | IR: IEEE 43, kV + 1 for field windings, 1.25 megohm. Poles: within 10 pct of average, on the sheet. | Accepted | Lowest is pole 23, 4.2 pct under average. |
| TS-26-04 | Protective relays and lockout trip checks | 18 and 19 Feb 2026 | All as-found and as-left readings inside tolerance. 51V was the furthest out, 5.31 A found against 5.5 A (3.5 pct), left at 5.49 A. | Setting and tolerance columns on the sheet. Trip devices per SS-U2 rev 9. | Accepted | Nine devices are listed as trip tested. SER recorded seven lockout operations in test (3 on 86E-2, 4 on 86N-2). 38UG-A, 49G and 39 are not mentioned. The 38TG-A trip proved here has been jumpered since 17 Mar. |
| TS-26-05 | Station battery performance test | 11 Feb 2026 | 50 A to 105.0 V in 6 h 58 min at 77 F. 6.97 / 8 = 87.1 pct. Low cells 17 (1.69 V), 31 and 44 (1.71 V). | IEEE 450: replace at 80 pct. Test yearly if under 90 pct or down more than 10 points since the last test. Rating 400 Ah, 8 h, equipment record section 1. | Accepted with yearly test, WR-11 | Was 98.3 pct in Feb 2021. Down 11.2 points. Meets both tests for degradation. The next due date on the sheet, Feb 2031, should be Feb 2027. Battery is 13 years into an expected 20. |
| TS-26-06 | Turbine guide bearing clearances | 25 Feb 2026 | 0.016 to 0.017 in, all axes, top and bottom. | 0.012 to 0.022 in, on the sheet. | Accepted | Bond sound by UT. Cooler not opened. Taken before the bearing ran to 75 C on 17 March. |
| TS-26-07 | Wicket gate clearances | 3 Mar 2026 | Top 0.014 to 0.021, bottom 0.010 to 0.017, heel to toe 0 to 0.002 in. | Top 0.010 to 0.024, bottom 0.008 to 0.020, heel to toe 0.003 in max, on the sheet. | Accepted | Nothing on record for gate 14 after its new link went in on 12 Mar. See WR-10. |
| TS-26-08 | Wicket gate dry stroke and timing | 12 Mar 2026 | Close 7.5, 7.4, 7.4 s. Open 8.1, 8.0 s. Squeeze 3/16 in. | Closing 7.0 to 8.0 s, full stroke, equipment record section 1. | Accepted | No clock time on the sheet. SER has the eight strokes from 14:06 to 14:28 CDT (419871 to 419887). CSE-26-019 has a man in the scroll case 1338 to 1445. |
| TS-26-09 | Breaker 52G-2 maintenance and timing | 17 Feb 2026 (from WO) | NOT IN PACKET. No readings. | Open 45 ms, close 80 ms, pole spread 4 ms, contact resistance 60 microhm, all maximum. Equipment record section 3. | No result. WR-08 | WO-26-0428 says "Timing OK. TS-26-09." D. Aguilar to produce the sheet. |
| TS-26-10 | Runner cavitation repair | 4 Feb to 9 Mar 2026 | Blades 3, 4, 7, 8, 11, 13. 609 sq in, deepest 11/16 in (blade 11), 148 lb weld. PT clean on all six. No cracks. Template within 1/16 in. | Plan item 2: repair everything deeper than 1/8 in, PT every repair. | Accepted | Past repairs were 35 lb (1968), 48 lb (2014) and 52 lb (2022). The template tolerance is not stated in the packet. |
| TS-26-11 | T2 dissolved gas and oil quality | Sample 9 Feb, report 20 Feb 2026 | H2 18, CH4 9, C2H6 12, C2H4 6, C2H2 0, CO 310, CO2 2,900 ppm. Moisture 9 ppm, dielectric 46 kV, acid 0.03. | Lab finding (normal) and the 2024 to 2026 trend. IEEE C57.104 for gases. | Accepted | No acetylene and no step in any gas. The sheet does not give the dielectric test method or gap, so 46 kV is recorded but not judged. |
| TS-26-12 | Vibration and bearing temperatures, return to service | 13 Mar 2026 2000 | Shaft 2.8 to 3.9 mils. TGB 56 / 55 C. Cooling water 42 gpm. Thrust 58 / 58 C. At 24 MW. | Alarm settings, SS-U2 rev 9. Normal flow 40 to 44 gpm. | Accepted | This is the normal picture for the bearing. It no longer holds: 67.5 / 66.3 C and 16 gpm at 15 MW on 22 Mar. |
| TS-26-13 | Load rejection and overspeed | 13 Mar 2026 | 25 pct: 108 pct speed, 54 psi. 100 pct: 131 pct, 63 psi. Overspeed trip at 139.6 pct. | Design limits 145 pct and 71 psi, on the sheet. Device 12 trip 140 pct, SS-U2. | Accepted | SER has the 140 pct switch at 12:22:53 and lockout 86N-2 at 12:23:54 CDT (419934, 419935), 60 s later. The sheet does not explain it. D. Aguilar and S. Henderson to say whether the lockout was held off for the test. |
| TS-26-14 | Generator brake pads | 13 Feb 2026 | 8 pads, 1.50 in new. Clearance 0.28 to 0.34 in. All return free. No leaks at 100 psi. | None stated on the sheet or in the packet. Judged on free return and no leaks. | Accepted | Old pads were 0.46 to 0.60 in. |
| IEEE limits and correction factors are quoted from general knowledge of the standards. Copies are not in the packet and should be checked before they are cited outside Hydro Operations. |   |   |   |   |   |   |

**Sheet: 5 Work requests**

| HF-31  Unit outage record   New work requests |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Station: Harbison Bluff   Unit: 2   Record period: 02 Feb 2026 0000 to 22 Mar 2026 2400 |   |   |   |   |   |   |   |
| WR no. | Equipment | Work wanted and why | Priority | Needed by | Plant condition | Evidence | Job plan |
| WR-01 | U2 trip circuit 38TG-A, TB14-7/8 | Take out the jumper and put the guide bearing high temperature trip back. With it in place nothing trips the unit on guide bearing temperature: RTD B and the low flow switch only alarm. Contact is normally closed, so prove it closed before lifting the jumper or the unit will trip. Enter it in the … | P1 | Now, 23 Mar | On line | WO-26-0507 comment. SS-U2 rev 9 (equipment record section 4). Temporary modification register has no entry. RTD A good: 114.6 ohm = 37.6 C, panel 38. | JP-119 |
| WR-02 | U2 TGB oil cooler | Backflush and inspect the water side. Write down what is found. Flow stayed near 19 gpm after the clean 2A basket went back in, with strainer DP normal, so the restriction looks to be past the strainer. Take an oil sample. After start, show 40 to 44 gpm and normal temperature at 24 MW before the … | P2 | 28 Mar window. Sooner if the bearing reaches the limit on report page 1 | Stopped and cleared | Historian 16 to 22 Mar. SER 420091, low flow alarm standing since 17 Mar 0011. TS-26-06, cooler not opened. Debris through the split basket is the likely source (opinion). | JP-061 |
| WR-03 | U2 TGB strainer basket 2B | Tag the 2B side "do not use" today. Fit the new basket when it arrives. Do it before the cooler is cleaned and put back in service. | P2 | Tag now. Basket Fri 27 Mar | On line, 2B isolated | WO-26-0417 comment. PO-77138 due Thu 26 Mar. | JP-058 |
| WR-04 | U2 generator space heaters, 52-H2 | Release CL-26-022 and put the heaters back in service. Needed before the unit next stops, so the winding does not go cold and damp again. | P2 | Fri 27 Mar, before the window | On line | Clearance export: CL-26-022 ACTIVE, 52-H2 tag hung. Log 3 Feb 1010. TS-26-02 remarks. | JP-205 |
| WR-05 | U2 bearing temperature loops and 38 trips | Check both TGB loops and prove the 38 trips to 86N-2 after the jumper is out. Include 38UG-A, which is not on TS-26-04. | P2 | 28 Mar window | Stopped | WO-26-0507. TS-26-04. | JP-118 |
| WR-06 | U2 wicket gate links, gates 3, 9 and 17 | MT the three links. They are from foundry heat H-2207, the same as the gate 14 link that cracked from a casting flaw. One fits on 28 Mar. The other two go to 16 May unless the window is made longer. There is no spare, so have the Memphis shop make links before the first MT. | P2 | First link 28 Mar, other two 16 May | Stopped and cleared, gates blocked | Equipment record section 2 (2009, PO 52-0933). WO-26-0488, old link marked H-2207. Log 11 Mar 1400. | JP-077, JP-078 |
| WR-07 | U2 stator winding | Repeat IR and PI with the winding warm and dry. Judge to 100 megohm at 40 C and PI 2.0, not kV + 1. | P2 | 28 Mar window | Stopped and cleared, links open | TS-26-02: PI 1.56. Rewound 1997. | JP-204 |
| WR-08 | Breaker 52G-2 | Time the breaker and measure contact resistance. Cancel if TS-26-09 is produced and its readings are in limits. | P3 | 28 Mar window | Stopped and cleared, breaker racked out | TS-26-09 not in packet. WO-26-0428. | JP-150 |
| WR-09 | U2 draft tube access door | Fit the new gasket and stop the drip. Watch the drip until then. | P3 | 16 to 17 May | Unwatered, 3 h plus 14 h | Log 12 Mar 1545 and 2115, 22 Mar 1400. PO-77071 due 24 Apr. Log 18 Mar 1425 says sump 1A is running more. SER does not show it: about 63 min a day in the outage, 61 from 18 to 22 Mar. | JP-083 |
| WR-10 | U2 wicket gate 14 | Take top, bottom and heel to toe clearances again now the new link is in. | P3 | 16 to 17 May | Unwatered | TS-26-07 dated 3 Mar. Link fitted 12 Mar. | None listed |
| WR-11 | Station battery bank 1 | Performance test in Feb 2027 and every year after. Look at cells 17, 31 and 44 at the next routine check. Start a replacement plan for when capacity reaches 80 pct. | P4 | Feb 2027 | Temporary battery on bus | TS-26-05, 87.1 pct. 98.3 pct in 2021. | JP-210 |
| WR numbers are for this record only. CMMS will give the permanent ones. |   |   |   |   |   |   |   |
| No request is raised to change RTD 2A. See WO-26-0507. |   |   |   |   |   |   |   |

**Sheet: 6 Late entries**

| HF-31  Unit outage record   Proposed late entries to the shift log |   |   |   |
|---|---|---|---|
| Station: Harbison Bluff   Unit: 2   Record period: 02 Feb 2026 0000 to 22 Mar 2026 2400 |   |   |   |
| For date and time | Entry text | Source | Log entry it adds to or corrects |
| 26 Feb 2026 1400 CST | LATE ENTRY \[date, time written\] for 26 Feb 2026 1400 CST. Strainer basket 2B found split about 5 in down the screen. No spare in stores. Basket put back in. Changeover left on 2A. Source: WO-26-0417 completion comment. \[initials\] | WO-26-0417 completion comment | 26 Feb 1015, strainers open. Adds the condition of 2B. |
| 10 Mar 2026 1042 CDT | LATE ENTRY \[date, time written\] for 10 Mar 2026 1042 CDT. Gate position deviation alarm came in during the fifth gate motion. Motion stopped 1 second later. Source: SER 419773 and 419774. \[initials\] | SER 419773 and 419774 | 10 Mar 1055, stroke test stopped. Adds the recorder time. |
| 12 Mar 2026 1400 CDT | LATE ENTRY \[date, time written\] for 12 Mar 2026 1400 CDT. CL-26-014 lifted 1400 and restored 1432, lift no. 3, for gate stroke retest. Gate servo moved eight times between 1406 and 1428. Permit CSE-26-019 shows J. Carpenter in the scroll case and gate passages from 1338 to 1445 and no change to … | tagging system lift record; SER 419871 to 419887; CSE-26-019 | 12 Mar 1450, stroke retest complete. Adds times and the open permit. |
| 12 Mar 2026 1605 CDT | LATE ENTRY \[date, time written\] for 12 Mar 2026 1605 CDT. Final stator megger: 212 megohm at 1 min, 331 at 10 min, PI 1.56, winding 14 C, pit 88 pct RH. Generator heaters were off, 52-H2 tagged open under CL-26-022. Source: TS-26-02; clearance export, CL-26-022 active. \[initials\] | TS-26-02; clearance export, CL-26-022 active | 12 Mar 1640, final megger done. Adds readings and heater status. |
| 13 Mar 2026 1050 CDT | LATE ENTRY \[date, time written\] for 13 Mar 2026 1050 CDT. U2 breaker opened 1050, closed 1106, opened 1131. Test runs, unit not released. Source: SER 419927, 419928, 419930. \[initials\] | SER 419927, 419928, 419930 | 13 Mar 1015 and 1140. Adds breaker times between first closure and release. |
| 16 Mar 2026 2245 CDT | LATE ENTRY \[date, time written\] for 16 Mar 2026 2245 CDT. After the strainer was changed to 2B, U2 TGB cooling water flow went from 41 gpm at 2250 to 25 gpm at 0010. Source: historian U2\_TGB\_CW\_GPM. \[initials\] | historian U2\_TGB\_CW\_GPM | 16 Mar 2245, swapped 2A to 2B. Adds flow after the swap. |
| 17 Mar 2026 0011 CDT | LATE ENTRY \[date, time written\] for 17 Mar 2026 0011 CDT. U2 TGB cooling water low flow alarm in at 0011. It has not cleared and was still standing at 2000 on 22 Mar. Source: SER 420091, then repeats to 420361. \[initials\] | SER 420091, then repeats to 420361 | 17 Mar 0020, low flow light. Adds that it never cleared. |
| 17 Mar 2026 0148 CDT | LATE ENTRY \[date, time written\] for 17 Mar 2026 0148 CDT. TGB RTD A high alarm 0148. RTD B high alarm 0208. Source: SER 420095 and 420098. \[initials\] | SER 420095 and 420098 | 17 Mar 0155. Adds recorder times. |
| 17 Mar 2026 0352 CDT | LATE ENTRY \[date, time written\] for 17 Mar 2026 0352 CDT. U2 tripped at 0352:41 on 38TG-A at 75 C. RTD B read 74 C and cooling water flow 17 gpm at 0350. RTD A element later measured 114.6 ohm with panel at 38 C and B at 37 C. Opinion: the bearing was hot from loss of cooling water and the RTD was … | SER 420102 to 420104; historian; WO-26-0507 | 17 Mar 0405, "Bad RTD". Corrects the time and questions the cause. |
| 17 Mar 2026 0500 CDT | LATE ENTRY \[date, time written\] for 17 Mar 2026 0500 CDT. With basket 2A cleaned and back in service, cooling water flow was 17 to 19 gpm and did not recover to normal. Source: historian, 0450 to 1320. \[initials\] | historian, 0450 to 1320 | 17 Mar 0455, U2 TGB on 2A. Adds flow after the change. |
| 17 Mar 2026 1035 CDT | LATE ENTRY \[date, time written\] for 17 Mar 2026 1035 CDT. Jumper placed across TB14-7/8, which takes out the 38TG-A trip. Time it was placed is not recorded, after the 1035 check. Not entered in the temporary modification register. Source: WO-26-0507 comment; temporary modification register. … | WO-26-0507 comment; temporary modification register | 17 Mar 1110, "DA done with the RTD". Adds the jumper. |
| 17 Mar 2026 1321 CDT | LATE ENTRY \[date, time written\] for 17 Mar 2026 1321 CDT. U2 breaker closed 1321:09. Source: SER 420131. \[initials\] | SER 420131 | 17 Mar 1330, U2 on line. Corrects the time. |
| 17 Mar 2026 2108 CDT | LATE ENTRY \[date, time written\] for 17 Mar 2026 2108 CDT. TGB RTD A high alarm 2050. U2 load setpoint to 15 MW at 2108. Spill went from about 260 to 1,225 cfs and headwater held at 612.0 ft. Opinion: load was limited by bearing temperature, not by river flow. Source: SER 420144 and 420145; … | SER 420144 and 420145; historian | 17 Mar 2055 and 2115, "15 MW, river". Adds times and questions the reason. |
| These are proposals. The shift operator enters them, with the date and time written and their own initials. Nothing in the log is to be changed or removed. |   |   |   |
| Other breaker times in the log are up to 7 minutes off the recorder. The recorder times are in tab 1 and no late entry is proposed for them. |   |   |   |

**Sheet: 7 Window 28 Mar**

| HF-31  Unit outage record   Work list for the 28 March window |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Station: Harbison Bluff   Unit: 2   Record period: 02 Feb 2026 0000 to 22 Mar 2026 2400 |   |   |   |   |   |   |
| Start | Finish | Crew | Job | Job plan | In or out | Reason |
| 0600 | 0700 | Both pairs | Open breaker, stop the unit, hang the clearance |   | In | One hour per J. Reed. Leaves 0700 to 1300 for work, 6 hours for each pair. |
| 0700 | 1100 | Mechanical | TGB oil cooler, backflush and inspect water side (WR-02) | JP-061 | In | 4 h. First call on the mechanical pair. It is what holds the unit at 15 MW. |
| 1100 | 1230 | Mechanical | MT one link, gate 3, 9 or 17 (WR-06) | JP-077 | In | 1.5 h. S. Henderson to pick the gate by access. If it is cracked the unit stays down, so a spare link should be ready first. |
| 1230 | 1300 | Mechanical | Float |   | In | 0.5 h. A second link takes 1 h and does not fit. |
| 0700 | 0830 | Electrical | Bearing loop check and 38 trip proof (WR-05) | JP-118 | In | 1.5 h. First, so the trip is proved whatever else slips, and while nobody is on the gate links. Tell the mechanical pair before 86N-2 is operated. |
| 0830 | 1100 | Electrical | Stator IR and PI (WR-07) | JP-204 | In | 2.5 h. Winding should be near 40 C by then, which is warm enough to be dry and needs little temperature correction. |
| 1100 | 1300 | Electrical | 52G-2 timing and contact resistance (WR-08) | JP-150 | In | 2 h. No float on this pair. This is the job to drop if time runs short. Not needed if TS-26-09 turns up in limits. |
| 1300 | 1400 | Both pairs | Account for people, release the clearance, start, close breaker by 1400 |   | In | One hour per J. Reed. Check every permit signed out, at the space, before tags come off. Then load to 24 MW and watch TGB flow and temperature. |
| Before |   | Electrical | Remove jumper TB14-7/8 (WR-01) | JP-119 | Out | P1. Do it now, on line, 0.5 h. If it is left to Saturday, the breaker timing no longer fits. |
| Before |   | Electrical | Generator heaters back in service (WR-04) | JP-205 | Out | On line, 0.5 h. By Fri 27 Mar, before the unit stops and cools. |
| Before |   | Mechanical | Strainer basket 2B (WR-03) | JP-058 | Out | On line, 1 h. Basket due Thu 26 Mar, fit it Fri 27 Mar. It will not fit in the window beside the cooler and a link (6.5 h). |
| Not planned |   | Electrical | Change RTD 2A (WO-26-0507) |   | Out | Not needed. The element checks good. The RTDs are not due until 14 Apr in any case. |
| 16 to 17 May |   | Mechanical | MT the other two links (WR-06) | JP-077, JP-078 | Out | 2.5 h as a new setup in May, or 2 h more on 28 Mar. The cooler and all three links take 7.5 h against 6. A window to 1530 would cover them. |
| 16 to 17 May |   | Mechanical | Draft tube door gasket (WR-09), gate 14 clearances (WR-10) | JP-083 | Out | Gasket due 24 Apr. Needs unwatering, 14 h plus 3 h. |
| Feb 2027 |   | Electrical | Station battery performance test (WR-11) | JP-210 | Out | 10 h. Done 11 Feb 2026. Next one is due in a year. |
| Not planned |   | Mechanical | TGB oil change | JP-091 | Out | 5 h. Oil was new on 25 Feb. Sample it while the cooler is open and decide on the result. |
| Crew: S. Henderson and J. Carpenter mechanical, Denise Aguilar and Alexander electrical. Pairs do not trade work, no overtime, no contractors. The on-line jobs before Saturday are assumed to be regular weekday work for the same pairs. |   |   |   |   |   |   |
