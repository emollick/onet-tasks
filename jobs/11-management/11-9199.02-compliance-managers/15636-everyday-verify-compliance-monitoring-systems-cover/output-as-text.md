# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RoadLedger\_Renewal\_Monitoring\_Check.xlsx

[Open the file](output/RoadLedger_Renewal_Monitoring_Check.xlsx) · Excel workbook, 45 KB

**Sheet: 1 Coverage check**

| Monitoring coverage check, Manual Section 7 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Data as of March 16, 2026. "Covered" means it passes all four tests in Section 7.2. "In the system" means enrolled and, for RoadLedger units, reporting, even if another test fails. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result: | 8 In place,  10 Partly in place,  1 Not in place,  of 19 areas |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | How many |   |   | The four tests in 7.2 |   |   |   |   |   |   |
| No. | Area | System | Applies to | Status | Should be covered | In the system | Covered | Module on | Settings right | Everyone in, reporting | Alerts reach someone | What I checked | What is missing | Fix list no. |
| M-01 | Hours-of-service limits | RoadLedger | Operators | Partly in place | 112 | 109 | 81 | Yes | Part | Part | Yes | Driver accounts against HR list. Hours profile on each group. AR-01 warns at 60 and 30 minutes by app and email, to Dispatch and Carmen. ELD model was on the FMCSA list 03/02/2026. | 28 Shuttle-group drivers are on the property-carrier profile (11 h driving, 14 h window) instead of passenger (10 h, 15 h).<br>3 new Operators released to drive alone have no account: 2003, 2005, 2007. | 3, 5, 6, 18, 23 |
| M-02 | Unidentified driving and log edits | RoadLedger | Vehicles | Partly in place | 70 | 67 | 0 | Yes | Yes | Part | Part | AR-03 (unidentified driving, daily 05:00) and AR-04 (log edits, as they occur). Gateway last contact for every unit. | Unidentified driving is detected on 67 units, but AR-03 goes only to Harold's closed mailbox, so no unit passes. Log edit alerts do reach Carmen.<br>2415 and 2416 have no gateway; 1129 silent since 01/22. | 3, 7, 13, 19 |
| M-03 | Log and supporting document retention | RoadLedger, TripDesk | All logs and trips | In place | All | All | All | Yes | Yes | Yes | n/a | RoadLedger keeps logs and edits 13 months. TripDesk keeps trip sheets, receipts and dispatch records 24 months. Federal minimum is 6 months for both. | No gap in the settings. Collect any paper logs from 2003, 2005 and 2007 so they are kept too. | 6 |
| M-04 | Speeding and seat belts | RoadLedger | Vehicles | Partly in place | 70 | 67 | 67 | Yes | Yes | Part | Yes | AR-05 fires at 10 mph or more over posted limit. AR-07 reads the belt signal from the engine, so it works on the road-facing-camera units too. Alerts reach Carmen. | 2415 and 2416 have no gateway; 1129 silent since 01/22. Harold is the only other name on safety-alerts@, so Carmen has no backup. | 3, 13, 18 |
| M-05 | Handheld phone use and texting | RoadLedger | Vehicles | Partly in place | 70 | 47 | 0 | Part | Yes | Part | No | Camera model on every unit, detection settings, and who gets AR-08. | Cameras detect phones on 47 coaches, but AR-08 goes only to Harold's closed mailbox, so no unit passes today.<br>All 14 older minibuses and 6 vans have road-facing cameras that cannot see the driver. 2415 and 2416 have no camera; 1129 is silent. | 3, 8, 13, 19, 27, 28 |
| M-06 | Driver vehicle inspection reports | RoadLedger to BayMaster | Vehicles | Partly in place | 70 | 67 | 47 | Yes | Part | Part | Yes | Report template by group, AR-09 (defects) and AR-10 (missing reports), and the hourly BayMaster link, last good 03/16 08:00. | 20 minibuses and vans report only when there is a defect; passenger carriers must report daily. AR-10 does not cover them, so a missing report is not flagged.<br>2415, 2416 and 1129 are not reporting. | 3, 11, 12, 13 |
| M-07 | Preventive maintenance | BayMaster | Vehicles | Partly in place | 70 | 70 | 67 | Yes | Yes | Part | Yes | PM-A and PM-B intervals and 500-mile lead on all 70 units against the register: all correct. Mileage against due points. Due list goes to Vernon and Mark daily. | Mileage comes from the RoadLedger gateway, and three units are not sending it. 1129 stopped at 278,279, 674 miles short of a PM-A and PM-B, so it may be overdue with no notice. 2415 and 2416 have no feed. | 3, 4, 13 |
| M-08 | Annual inspection | BayMaster | Vehicles | In place | 70 | 70 | 70 | Yes | Yes | Yes | Yes | ANNUAL schedule on all 70 units: 365 days, 45-day lead, due list to Vernon and Mark. None overdue on 03/16. Next: 2404 on 03/26, 1125 on 03/28, 1120 on 03/30. | Nothing missing. |   |
| M-09 | Emergency exits, pushout windows, exit marking lights | BayMaster | Coaches and minibuses | Partly in place | 64 | 64 | 58 | Yes | Part | Yes | Yes | Interval on each unit against the rule (at least every 90 days) and the 14-day lead. | The six Temsa coaches, 1151–1156, are set at 180 days. At 90 days, 1151, 1152, 1153 and 1154 are already overdue. | 2, 10, 26 |
| M-10 | Lifts and accessible-service requests | BayMaster, TripDesk | Units with a lift; all charter bookings | In place | 34 | 34 | 34 | Yes | Yes | Yes | Yes | LIFT-30 is active on all 34 lift units and none is overdue. TripDesk: question required on every booking, 48-hour flag to Dispatch, outcome logged, kept 5 years. Unfilled requests go to Floyd and Carmen. | Nothing missing. |   |
| M-11 | Medical certification | DriverFile Pro | Operators and road-test shop staff | In place | 121 | 121 | 121 | Yes | Yes | Yes | Yes | All 121 have a file and date; none expired. Notices at 60, 30 and 7 days to Charles and Carmen. Earliest: 1792 on 05/21/2026. | Nothing missing. |   |
| M-12 | License and passenger endorsement | DriverFile Pro | Operators and road-test shop staff | In place | 121 | 121 | 121 | Yes | Yes | Yes | Yes | All 121 have a license date; none expired. All 115 CDL holders show the P endorsement in HR. Notices at 60 and 30 days to Charles and Carmen. Earliest: 1696 on 06/16/2026. | Nothing missing. |   |
| M-13 | Motor vehicle records | SentryMVR | Operators and road-test shop staff | Partly in place | 121 | 107 | 107 | Yes | Part | Part | Yes | Monitored list against HR. Feed filter, yearly full pull, and alerts to Carmen and Charles. | The feed takes full-time staff only. All 14 part-time Operators are unmonitored, and the DriverFile Pro yearly reminder was switched off the day SentryMVR went live, so nothing else catches them. | 14, 15 |
| M-14 | Random drug and alcohol testing | Silver Range portal | CDL group | Partly in place | 115 | 111 | 111 | Yes | Part | Part | Yes | Pool list (114 names) against the CDL group (115). Rates are 50% drugs and 10% alcohol, the federal minimums, drawn quarterly. Selections go to Charles. Van Operators are correctly left out. | 4 road-test mechanics are not in the pool: 3123, 3126, 3132, 3135.<br>3 people who left are still in it: 1495, 1631, 1762. | 1, 9, 16, 21, 24 |
| M-15 | Clearinghouse queries | Clearinghouse, DriverFile Pro | CDL group | Partly in place | 115 | 111 | 0 | Part | Part | Part | No | Last query on each person. 108 were queried 01/13/2026; 2003, 2005 and 2007 had full queries before hire. DriverFile Pro tracking setting. | The same 4 mechanics have no query on record: 3123, 3126, 3132, 3135.<br>The next-date reminder was never turned on, so no one's next query date is tracked and no person passes. It is already in our license. | 1, 9, 21, 22 |
| M-16 | Accident register and post-accident testing | DriverFile Pro | All accidents | In place | All | All | All | Yes | Yes | Yes | Yes | Register is on, uses the DOT recordable test, and keeps records 60 months (3 years needed). Clocks: alcohol reminder 2 h, stop 8 h; drugs stop 32 h. Alerts go to Carmen, Charles and Dispatch. | Nothing missing. I checked the settings, not past accident entries. |   |
| M-17 | SMS percentiles and roadside inspections | None (register says "To be confirmed") | Whole company (1) | Not in place | 1 | 0 | 0 | No | No | No | No | System inventory, module list and Harold's CSA tracker.xlsx. | No system does this. Harold typed it into a spreadsheet by hand; last entry 01/12/2026. RoadLedger's CSA Monitor would do it but is not licensed. | 17, 27 |
| M-18 | Authority, insurance and registrations | DriverFile Pro | Whole company (4 filings) | In place | 4 | 4 | 4 | Yes | Yes | Yes | Yes | Liability insurance (\$5,000,000) 10/01/2026; UCR 12/31/2026; MCS-150 08/31/2027; NTA annual filing 05/15/2026. All give 60 days' notice to Carmen, plus David (insurance) and Opal (NTA). | Nothing missing. The 60-day notice for the NTA filing fell on 03/16. |   |
| M-19 | Required training | LearnPath | Operators (112); supervisors (7) | In place | 119 | 119 | 119 | Yes | Yes | Yes | Yes | All 112 Operators load nightly, part-time included. Lift 24 months, defensive driving 24, evacuation 12. Suspicion training (60 + 60 minutes) goes to 7 supervisors. Overdue today: 0. Notices go to Charles and Carmen. | Nothing missing. Three shift dispatchers are listed without names. |   |
| How I rated. Areas with a 0 under Covered (M-02, M-05, M-15) are Partly in place, not Not in place, because the system is detecting or recording and only part of the job fails. Until the alert or tracking fix is made, nobody is watching those items. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What this is based on. Settings, rosters and schedules exported 03/16/2026. I did not send test alerts. The rules are cited from working knowledge and were not looked up for this check; the 50% and 10% random rates should be confirmed against FMCSA's 2026 notice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Harold's departure (01/30/2026). His closed mailbox is the only address on AR-03 and AR-08. He is still a RoadLedger admin and on safety-alerts@. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 2 Fix list**

| Fix list |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Most urgent first. Dates assume this goes out Tuesday, March 17; if it goes out later, the "Stop / do now" lines are still same-day. hdunn@, cmejia@, fdiaz@ and cduncan@ are redmesacoachways.com addresses. Filter on Who to see one person's list. |   |   |   |   |   |   |   |   |   |   |   |
| No. | How urgent | Due | Who | Register area | What to do (exact setting) | It is now | Change to | Units / employees | Why | Done when | Date done |
| 1 | Stop / do now | 2026-03-17 | Vernon | M-14, M-15 | Keep these four mechanics off road tests on public roads until Charles clears them (line 9). Use 3102, 3111, 3114, 3117 and 3120 meanwhile. | Road-testing coaches | No driving on public roads | 3123, 3126, 3132, 3135 | CDL drivers outside the random pool, with no Clearinghouse query on record. The rule requires the query before they drive (382.701(a)). | Vernon confirms to Carmen by email |   |
| 2 | Stop / do now | 2026-03-17 | Vernon | M-09 | Inspect emergency exits, pushout windows and exit lights before each coach takes another trip. | Last done 10/06, 10/08, 11/17 and 11/19/2025 | Inspected and recorded in BayMaster | 1151, 1152, 1153, 1154 | The rule says at least every 90 days (396.3(a)(2)). As of 03/16 they were 71, 69, 29 and 27 days past due. | Work orders closed in BayMaster |   |
| 3 | Stop / do now | 2026-03-17 | Opal | M-01, M-02 | Decide to hold these three units out of passenger service until a gateway is reporting. Floyd takes them off the board.<br>For 1129, Vernon checks the power and wiring on GW-503999. If it is dead, ask RoadLedger whether the gateway from parked coach 1117 (GW-869158) can be moved over. | In service with no working ELD | Held until the gateway reports | 1129 (silent since 01/22/2026)<br>2415, 2416 (never fitted) | No electronic log, speed, belt or mileage record on these units. A failed ELD must be fixed within 8 days (395.34(d)). 1129 had been silent 53 days on 03/16. | Each unit shows a same-day "Last communication" |   |
| 4 | Stop / do now | 2026-03-17 | Vernon | M-07 | Read the dash odometer and type it into BayMaster. Keep entering mileage by hand each week on all three units until their gateways report. If 1129 is at 278,953 or more, do PM-A and PM-B before its next trip. | 1129 odometer frozen at 278,279; PM-A and PM-B both due at 278,953 | Actual mileage | 1129, 2415, 2416 | 1129 was 674 miles from a PM-A and PM-B when its gateway went silent. The due notice will never fire on a frozen odometer. | BayMaster shows current mileage |   |
| 5 | Stop / do now | 2026-03-18 | Jamal | M-01 | RoadLedger &gt; Driver groups &gt; Shuttle &gt; HOS profile. Make the change while these drivers are off duty. | USR-70 (US Property: 11 h driving, 14 h window) | USP-70 (US Passenger: 10 h driving, 15 h on duty) | 22 Shuttle Operators: 1005, 1018, 1024, 1105, 1121, 1128, 1143, 1246, 1375, 1447, 1592, 1615, 1633, 1668, 1697, 1704, 1738, 1763, 1768, 1777, 1785, 1796<br>6 Van Operators: 1083, 1186, 1204, 1255, 1476, 1793 | These 28 drivers get no warning at the 10-hour passenger driving limit. The system lets them run to 11 (395.5). | Profile shows USP-70 for all 28 |   |
| 6 | Stop / do now | 2026-03-18 | Jamal | M-01 | RoadLedger &gt; Admin &gt; Drivers &gt; add three accounts, after the line above is done. Floyd keeps them off solo driving until they can log in, and collects their paper logs since release. | No account | 2003 in group Coach<br>2005, 2007 in group Shuttle | 2003 (released to solo 03/12)<br>2005 (03/10)<br>2007 (03/11) | Released to drive alone with no electronic log. | All three have logged in; paper logs are with Carmen |   |
| 7 | Stop / do now | 2026-03-18 | Jamal | M-02 | RoadLedger &gt; Alert rules &gt; AR-03 Unidentified driving &gt; Recipients | hdunn@ | cmejia@ and fdiaz@ | All vehicles | Harold's mailbox is closed and was the only address. Nobody has seen a daily report since 01/30. | Carmen and Floyd receive the next 05:00 digest |   |
| 8 | Stop / do now | 2026-03-18 | Jamal | M-05 | RoadLedger &gt; Alert rules &gt; AR-08 Handheld phone use &gt; Recipients | hdunn@ | cmejia@ and fdiaz@ | All vehicles | Same closed mailbox. Phone-in-hand events have gone to nobody since 01/30. | A test or live alert reaches both |   |
| 9 | Stop / do now | 2026-03-18 | Charles | M-14, M-15 | 1) Run a full (pre-employment) Clearinghouse query on each; each driver must approve it in their own Clearinghouse account.<br>2) Find the DOT pre-employment drug test in each file. If there is none, send them for one.<br>3) Add all four to the Silver Range pool, category Shop. Tell Vernon when … | No query on record; not in pool | Full query and negative test on file; in pool | 3123, 3126, 3132, 3135 | Authorized 09/11/2023, 06/03/2024, 02/24/2025 and 08/18/2025, all after Harold added five mechanics by hand on 04/17/2023. I could not see drug test results, so please check (382.301). | All four appear on the pool list and in query history |   |
| 10 | Stop / do now | 2026-03-18 | Vernon | M-09 | BayMaster &gt; schedule EXIT-180 on each unit: change code to EXIT-90 and the interval. Keep the last-done date so the due date recalculates. | 180 days | 90 days (14-day lead stays) | 1151, 1152, 1153, 1154, 1155, 1156 | The six Temsas came in on a 180-day schedule. 1155 is really due 04/12, not 07/11. 1156 is really due 04/14, not 07/13. | All six show 90 days and the right next-due date |   |
| 11 | Stop / do now | 2026-03-18 | Jamal | M-06 | RoadLedger &gt; Vehicle groups &gt; Shuttle &gt; DVIR template | DVIR-STD (report only when a defect is found) | DVIR-PAX (report every day) | 2401–2414 and 3301–3306 (20 units) | Passenger carriers must file a report every day, even with no defect (396.11). The no-defect exception is for property carriers. | A no-defect report arrives from a shuttle unit |   |
| 12 | Stop / do now | 2026-03-18 | Jamal | M-06 | RoadLedger &gt; Alert rules &gt; AR-10 DVIR missing at end of day &gt; Groups | Coach | Coach and Shuttle | 2401–2414 and 3301–3306 (20 units) | A missing report on a minibus or van is flagged to nobody. | Rule lists both groups |   |
| 13 | This week | 2026-03-19 | Opal | M-01, M-02, M-04, M-05, M-06, M-07 | Order two gateways and two DC-2 cameras now, without waiting for the renewal. Jamal sets them up in vehicle group Coach, which already has the dual camera profile, the right DVIR template and every alert. | Not enrolled | Gateway + ELD and DC-2 on each | 2415, 2416 | All 70 gateway licenses are taken (1103 and 1117 hold two), so there was none free for these. \$116 a month for both at current rates. | Both units reporting in group Coach |   |
| 14 | This week | 2026-03-19 | Charles | M-13 | SentryMVR &gt; Driver feed &gt; Filter | File status = Active AND Employment type = FT | File status = Active | 1018, 1153, 1236, 1384, 1553, 1582, 1660, 1683, 1697, 1771, 1773, 1781, 1785, 1793 (14 part-time Operators) | The full-time filter has kept every part-timer out since 06/09/2025. 121 people fit the 150-driver plan, so no added cost. | SentryMVR shows 121 monitored after the nightly feed |   |
| 15 | This week | 2026-03-20 | Charles | M-13 | Pull a full motor vehicle record on each and send to Carmen for review and sign-off. Anyone with a suspended or disqualified license stops driving that day. | Annual MVR reminder off since 06/09/2025 | Record pulled and reviewed | 1018, 1153, 1236, 1384, 1553, 1582, 1660, 1683, 1697, 1771, 1773, 1781, 1785, 1793 | No system has prompted a yearly review for them since 06/09/2025. Some are probably past 12 months (391.25). | 14 signed reviews in DriverFile Pro |   |
| 16 | This week | 2026-03-20 | Charles | M-14 | Silver Range &gt; Roster &gt; remove. Must be done before the second-quarter draw. | In pool | Removed | 1495, 1631, 1762 | They left 01/23, 02/06 and 02/20. Removals are by hand and Harold made the last one on 11/05/2025. A pick that lands on someone who has left tests no one. | Pool list = 115, matching the CDL group |   |
| 17 | This week | 2026-03-20 | Carmen | M-17 | Get an FMCSA portal login in Carmen's name. Pull February and March SMS percentiles and every roadside report since 01/12/2026. Sign and return any still open. | Last entry 01/12/2026, by Harold | Current, with a monthly calendar reminder | Whole company | Roadside reports must go back signed within 15 days (396.9(d)), so some may already be late. | Tracker is current; no open roadside reports |   |
| 18 | This week | 2026-03-20 | Jamal | M-01, M-04, M-14, M-17 | Remove Harold from: RoadLedger admins, the safety-alerts@ group, Silver Range and the FMCSA portal.<br>Add Carmen as second RoadLedger admin, and Floyd to safety-alerts@ as Carmen's backup. | hdunn active in RoadLedger admins and safety-alerts@ | Removed and replaced | hdunn | He left 01/30. Jamal is the only working RoadLedger admin, and speed and belt alerts reach only Carmen. | hdunn does not appear in any system |   |
| 19 | Before the 26th | 2026-03-25 | Carmen | M-02, M-05 | Go through what went to the closed mailbox since 01/30: assign or annotate unidentified driving (ask about 2003, 2005 and 2007 first), and send phone events for coaching. | Unread since 01/30 | Reviewed | All vehicles | Unassigned driving must be reviewed and explained (395.32). Video is kept 6 months. | No unassigned segments left open |   |
| 20 | Before the 26th | 2026-03-25 | Jamal | Contract | Save 1103's logs and inspection reports, then cancel its gateway (GW-619140) and DC-2. Find out whether the hardware left with the coach. | Subscription active | Cancelled | 1103 | Sold 12/18/2025 and still billed at \$58 a month. | Unit is off the next invoice |   |
| 21 | By end of March | 2026-03-27 | Charles | M-14, M-15 | HRIS report DRV-02 (pool upload and January Clearinghouse list): add shop staff with a road-test date and CDL = Y. Each month, compare the pool with HRIS and remove leavers. | Position = Coach Operator or Shuttle Operator | That, OR road-test date is filled in AND CDL = Y | All 9 road-test shop staff | Without this the next mechanic authorized is missed the same way. Van Operators stay out; they hold no CDL. | DRV-02 returns 115 people |   |
| 22 | By end of March | 2026-03-27 | Charles | M-15 | DriverFile Pro &gt; Tracked items &gt; Clearinghouse annual query. Load each person's last query date. | Off (never set up) | On; CDL files; notice 30 days; to cduncan@ and cmejia@ | All 115 in the CDL group | No system tracks anyone's next date. Already in our license, no cost. 108 are next due 01/13/2027; 2003, 2005 and 2007 on 02/23, 02/24 and 02/25/2027. | Next query date shows for all 115 |   |
| 23 | April on | 2026-04-10 | Carmen | M-01 | Re-run logs since 11/03/2025 against the passenger limits (10 h driving, 15 h on duty). Floyd helps with trips. Record what was found and any coaching. Do not edit old logs. | Checked against property limits | Re-checked against 395.5 | The same 28 drivers, plus 1314 and 1631 (since left) | The Shuttle group was created 11/03/2025 from a vendor template, so 10-hour violations since then were not flagged. | Findings memo on file |   |
| 24 | April on | 2026-04-10 | Charles | M-01, M-02, M-14 | Put on the joiner, mover and leaver checklist: RoadLedger account before solo release; query and pool before road-test authorization; pool removal and alert addresses on the last day. Jamal signs the system lines. | Nobody owns these since Harold left | Named owner on each line | All new hires, transfers and leavers | The account, pool and alert gaps came from steps Harold did by hand. | Checklist used for the next hire |   |
| 25 | April on | 2026-04-10 | Carmen | All | Re-run this check from fresh exports and give Opal the Section 7 confirmation before she signs. Note M-05 and M-17 as open: they close only through the renewal itself. | 8 of 19 In place | 17 In place; M-05 and M-17 waiting on the new contract | All | Section 7.1 wants coverage confirmed before renewal. The current term ends 04/30. | Signed confirmation |   |
| 26 | April on | 2026-04-10 | Vernon | M-09 | Do the 90-day exit inspection on both coaches. | Last done 01/12 and 01/14/2026 | Inspected | 1155 (due 04/12), 1156 (due 04/14) | They come due under the correct interval. | Work orders closed |   |
| 27 | April on | 2026-04-24 | Opal | M-05, M-17 | Sign the renewal with the changes on sheet 3. Turn on CSA Monitor, with alerts to Carmen and Floyd. Then ask David to approve "RoadLedger CSA Monitor" as the M-17 system in the register. | CSA Monitor not licensed; register says "To be confirmed" | Licensed, on, and named in the manual | Whole company | The spreadsheet had no system behind it and stopped when Harold left. | First monthly SMS report arrives |   |
| 28 | April on | 2026-05-29 | Jamal | M-05 | Replace RC-1 with DC-2 on each unit; Vernon schedules the bays. As each is fitted, move it to vehicle group Coach (camera profile CAM-DUAL). Tell the drivers first that the camera will face them. | RC-1 road-facing, profile CAM-ROAD | DC-2 dual-facing, profile CAM-DUAL | 2401–2414 and 3301–3306 (20 units) | The RC-1 has no driver-facing lens, so it cannot detect a phone in hand. No setting fixes that. | All 20 report phone events |   |
| 29 | April on | Before it returns | Vernon | M-09, M-10 | Do the exit and lift checks before 1117 goes back into service. Then take its schedules off Hold and confirm the gateway reports. | Exits were due 02/05/2026; lift 12/01/2025 | Both done | 1117 | Not a gap today because it is out of service. | Checks recorded before status changes |   |

**Sheet: 3 RoadLedger contract**

| RoadLedger renewal: what to add or change |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Quote RL-Q-88213 (02/27/2026), 36 months from 05/01/2026. Same rates as now; hardware, swaps and installation included. |   |   |   |   |   |   |
|   | Cost per year now | Cost per year after changes |   | Increase per year |   | Over the 36-month term |
|   | 45840 | 51156 |   | 5316 |   | \$153,468, which is \$15,948 more than today's setup |
| Changes to ask for |   |   |   |   |   |   |
|   | Change | Units | How many | Per month each | Cost per year | Why |
| 1 | Add Gateway + ELD (includes DVIR) | 2415, 2416 | 2 | 27 | 648 | M-01, M-02, M-04, M-06, M-07. In service since 02/23 with no ELD. Ask for this now, not May 1. |
| 2 | Add DC-2 dual-facing camera | 2415, 2416 | 2 | 31 | 744 | M-05. The cheaper RC-1 cannot see a phone in the driver's hand. |
| 3 | Put DC-2 on the units that have RC-1 | 2401–2414 and 3301–3306 (20 units) | 20 | 31 | 7440 | M-05. Same reason. The manual asks for phone detection on every vehicle. |
| 4 | Take RC-1 off those same units | 2401–2414 and 3301–3306 (20 units) | -20 | 19 | -4560 | The RC-1 charge stops when a unit moves to DC-2. Net cost of the swap is \$2,880 a year. |
| 5 | Add CSA Monitor (flat rate for the account) | Whole company | 1 | 145 | 1740 | M-17, our only Not in place area. Covers SMS percentiles, roadside inspections and 15-day return reminders. |
| 6 | Remove Gateway + ELD | 1103 | -1 | 27 | -324 | Coach sold 12/18/2025 and still on the account. |
| 7 | Remove DC-2 | 1103 | -1 | 31 | -372 | Same coach. |
|   | Net increase per year |   |   |   | 5316 |   |
| In the meeting: the two gateways are the legal must-have. If price is a problem, M-17 can be done by hand by Carmen each month, but that is what failed in January. Dropping the cameras leaves 20 units with no phone detection. |   |   |   |   |   |   |
| The whole bill, now and after |   |   |   |   |   |   |
|   | Item | Monthly rate | Now | After | Per year now | Per year after |
|   | Gateway + ELD (includes DVIR) | 27 | 70 | 71 | 22680 | 23004 |
|   | Camera DC-2, dual-facing | 31 | 50 | 71 | 18600 | 26412 |
|   | Camera RC-1, road-facing only | 19 | 20 | 0 | 4560 | 0 |
|   | CSA Monitor | 145 | 0 | 1 | 0 | 1740 |
|   | Total |   |   |   | 45840 | 51156 |
| 71 units after the change: the 70 In service, plus 1117, which is parked for an engine and kept so it is covered when it returns. Blue figures are from the quote and the 03/16 device list. |   |   |   |   |   |   |
| Get these in writing |   |   |   |   |   |   |
| 1 | 2415 and 2416 added now at current rates | \$116 a month for both until May 1. |   |   |   |   |
| 2 | Gateway on 1129 repaired or replaced at no charge | Silent since 01/22/2026 and billed the whole time. |   |   |   |   |
| 3 | Credit for 1103 since it was sold | January through April is 4 months at \$58, or \$232. |   |   |   |   |
| 4 | Install dates for the 20 camera swaps | Aim to finish by May 29. Ask when each unit's billing changes. |   |   |   |   |
| 5 | CSA Monitor scope and start date | Monthly percentiles, every roadside report, and the 15-day reminder, sent to people we name. Ask if it can start before May 1. |   |   |   |   |
| 6 | Right to add or drop units at these rates | So a sold or parked unit comes off the bill. Ask about 1117, which costs \$696 a year while parked. |   |   |   |   |
| 7 | Our records if we ever leave | Logs and supporting data exported, at least 6 months. ELD stays on the FMCSA registered list for the full term. |   |   |   |   |
| Not part of the contract: passenger hours profile, daily inspection reports, alert addresses and the three driver accounts are our own settings and cost nothing (fix list 5, 6, 7, 8, 11, 12).<br>Timing: agree terms on the 26th, then sign once the fixes are in and coverage is re-confirmed (fix list … |   |   |   |   |   |   |

**Sheet: 4 Drivers checked**

| Drivers checked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Everyone the register covers as of 03/16/2026: 112 Operators and 9 road-test shop staff. The counts on sheet 1 are calculated from this list. "n/a" means the register does not require it. The three people at the bottom have left but are still in the random pool. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Emp No | Position | FT/PT | Status | Operator | Road-test shop | CDL group | RoadLedger account | HOS profile | DriverFile Pro file | Medical card expires | License expires | SentryMVR | Random pool | Last Clearinghouse query | Next query due (last + 1 year) |
| 1005 | Shuttle Operator | FT | Active | Yes | No | Yes | Active | USR-70 | Active | 2026-11-10 | 2029-08-31 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1007 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-06-03 | 2031-04-13 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1018 | Shuttle Operator | PT | Active | Yes | No | Yes | Active | USR-70 | Active | 2026-10-08 | 2028-12-18 | None | In pool | 2026-01-13 | 2027-01-13 |
| 1024 | Shuttle Operator | FT | Active | Yes | No | Yes | Active | USR-70 | Active | 2027-02-01 | 2026-11-17 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1034 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-11-17 | 2033-08-05 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1046 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-04-16 | 2027-10-23 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1061 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-08-12 | 2031-07-12 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1078 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2028-01-13 | 2028-02-17 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1083 | Van Operator | FT | Active | Yes | No | No | Active | USR-70 | Active | 2026-10-29 | 2029-05-06 | Monitoring | n/a | n/a | n/a |
| 1084 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2028-02-01 | 2030-07-12 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1086 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-12-17 | 2028-03-19 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1087 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-07-24 | 2029-01-05 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1096 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-04-14 | 2028-06-28 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1105 | Shuttle Operator | FT | Active | Yes | No | Yes | Active | USR-70 | Active | 2027-04-30 | 2032-04-09 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1114 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-08-22 | 2032-05-09 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1121 | Shuttle Operator | FT | Active | Yes | No | Yes | Active | USR-70 | Active | 2026-08-10 | 2028-04-02 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1124 | Coach Operator | FT | Leave | Yes | No | Yes | Active | USP-70 | Active | 2027-04-13 | 2027-10-09 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1128 | Shuttle Operator | FT | Active | Yes | No | Yes | Active | USR-70 | Active | 2027-03-19 | 2030-08-28 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1143 | Shuttle Operator | FT | Active | Yes | No | Yes | Active | USR-70 | Active | 2027-11-25 | 2033-07-06 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1149 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-06-08 | 2027-03-03 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1150 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-06-05 | 2028-11-24 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1153 | Coach Operator | PT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-09-27 | 2033-09-14 | None | In pool | 2026-01-13 | 2027-01-13 |
| 1158 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-08-01 | 2032-04-12 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1174 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-07-17 | 2032-03-08 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1182 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-05-24 | 2030-05-29 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1186 | Van Operator | FT | Active | Yes | No | No | Active | USR-70 | Active | 2026-06-14 | 2028-05-25 | Monitoring | n/a | n/a | n/a |
| 1187 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-07-20 | 2031-12-20 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1204 | Van Operator | FT | Active | Yes | No | No | Active | USR-70 | Active | 2026-10-12 | 2033-04-17 | Monitoring | n/a | n/a | n/a |
| 1224 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-09-26 | 2033-11-04 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1226 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-03-19 | 2030-10-14 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1233 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-06-17 | 2031-03-18 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1236 | Coach Operator | PT | Active | Yes | No | Yes | Active | USP-70 | Active | 2028-01-29 | 2031-04-03 | None | In pool | 2026-01-13 | 2027-01-13 |
| 1241 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-12-21 | 2031-02-21 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1246 | Shuttle Operator | FT | Active | Yes | No | Yes | Active | USR-70 | Active | 2026-11-13 | 2029-05-19 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1255 | Van Operator | FT | Active | Yes | No | No | Active | USR-70 | Active | 2027-12-14 | 2027-12-02 | Monitoring | n/a | n/a | n/a |
| 1275 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-10-12 | 2029-11-14 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1277 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-06-04 | 2032-04-09 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1283 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-11-08 | 2033-08-18 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1301 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-05-23 | 2033-08-29 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1310 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-12-28 | 2027-02-05 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1327 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-04-23 | 2031-06-30 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1338 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-11-16 | 2028-05-21 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1361 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-06-11 | 2029-05-28 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1375 | Shuttle Operator | FT | Active | Yes | No | Yes | Active | USR-70 | Active | 2027-08-04 | 2030-10-05 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1384 | Coach Operator | PT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-08-24 | 2033-04-04 | None | In pool | 2026-01-13 | 2027-01-13 |
| 1385 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2028-01-18 | 2033-02-18 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1389 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-02-21 | 2033-05-08 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1398 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-01-23 | 2030-08-25 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1432 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-09-19 | 2032-01-24 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1435 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-05-16 | 2029-04-16 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1436 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-06-27 | 2032-04-02 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1441 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-01-06 | 2028-08-07 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1445 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-07-28 | 2027-07-20 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1447 | Shuttle Operator | FT | Active | Yes | No | Yes | Active | USR-70 | Active | 2026-07-02 | 2031-11-20 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1457 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-01-13 | 2032-08-23 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1461 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2026-08-19 | 2032-07-16 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |
| 1463 | Coach Operator | FT | Active | Yes | No | Yes | Active | USP-70 | Active | 2027-11-13 | 2033-01-25 | Monitoring | In pool | 2026-01-13 | 2027-01-13 |

… (67 more rows and more columns in the original file)

**Sheet: 5 Vehicles checked**

| Vehicles checked |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All 70 units In service on the fleet list as of 03/16/2026 (48 coaches, 16 minibuses, 6 vans; 34 have lifts). "Reporting" means heard from within the last 3 days. At the bottom: two units that are not In service but are still on the RoadLedger bill. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Class | Lift | Fleet status | Gateway last heard from | Gateway reporting | Camera | Sees the driver | DVIR template | PM-A / PM-B schedules | Annual inspection due | Exits: schedule (days) | Exits: last done | Exits: due at 90 days | Lift check due | Odometer |
| 1101 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-09-12 | 90 | 2025-12-23 | 2026-03-23 | n/a | 710313 |
| 1102 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-06-20 | 90 | 2026-03-15 | 2026-06-13 | 2026-03-26 | 596764 |
| 1104 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2027-03-09 | 90 | 2026-01-06 | 2026-04-06 | n/a | 633061 |
| 1105 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-08-18 | 90 | 2025-12-26 | 2026-03-26 | 2026-04-03 | 590071 |
| 1106 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-05-29 | 90 | 2026-01-15 | 2026-04-15 | n/a | 517486 |
| 1107 | Coach | Yes | In service | 2026-03-15 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-05-14 | 90 | 2026-02-15 | 2026-05-16 | 2026-04-13 | 538282 |
| 1108 | Coach | Yes | In service | 2026-03-14 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-04-25 | 90 | 2025-12-23 | 2026-03-23 | 2026-04-07 | 568592 |
| 1109 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-12-19 | 90 | 2026-01-19 | 2026-04-19 | n/a | 597114 |
| 1110 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-05-16 | 90 | 2026-02-20 | 2026-05-21 | 2026-03-24 | 586365 |
| 1111 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-04-04 | 90 | 2026-03-10 | 2026-06-08 | n/a | 487223 |
| 1112 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2027-01-03 | 90 | 2026-03-07 | 2026-06-05 | 2026-03-20 | 548714 |
| 1113 | Coach | Yes | In service | 2026-03-13 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-11-03 | 90 | 2026-02-01 | 2026-05-02 | 2026-03-21 | 453074 |
| 1114 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-12-02 | 90 | 2026-03-01 | 2026-05-30 | n/a | 522661 |
| 1115 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-04-16 | 90 | 2026-01-20 | 2026-04-20 | 2026-03-21 | 561507 |
| 1116 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2027-02-11 | 90 | 2026-03-01 | 2026-05-30 | n/a | 471354 |
| 1118 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-06-09 | 90 | 2026-03-01 | 2026-05-30 | 2026-03-18 | 425457 |
| 1119 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-04-02 | 90 | 2026-01-20 | 2026-04-20 | n/a | 477152 |
| 1120 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-03-30 | 90 | 2026-01-19 | 2026-04-19 | 2026-04-03 | 470123 |
| 1121 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-06-13 | 90 | 2026-01-23 | 2026-04-23 | n/a | 433117 |
| 1122 | Coach | Yes | In service | 2026-03-14 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-12-26 | 90 | 2025-12-22 | 2026-03-22 | 2026-04-07 | 353764 |
| 1123 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-10-21 | 90 | 2025-12-18 | 2026-03-18 | 2026-03-20 | 404021 |
| 1124 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-09-24 | 90 | 2026-01-03 | 2026-04-03 | n/a | 411295 |
| 1125 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-03-28 | 90 | 2026-01-26 | 2026-04-26 | 2026-03-19 | 348445 |
| 1126 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-08-31 | 90 | 2026-02-28 | 2026-05-29 | n/a | 364705 |
| 1127 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-06-27 | 90 | 2026-03-05 | 2026-06-03 | 2026-03-28 | 317305 |
| 1128 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-12-29 | 90 | 2026-01-09 | 2026-04-09 | 2026-04-02 | 335433 |
| 1129 | Coach | No | In service | 2026-01-22 | No | DC-2 | Yes | DVIR-PAX | Active | 2026-06-28 | 90 | 2026-01-05 | 2026-04-05 | n/a | 278279 |
| 1130 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2027-02-21 | 90 | 2026-03-06 | 2026-06-04 | 2026-04-06 | 339517 |
| 1131 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-07-18 | 90 | 2026-02-03 | 2026-05-04 | n/a | 261153 |
| 1132 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2027-02-05 | 90 | 2026-02-17 | 2026-05-18 | 2026-03-18 | 275862 |
| 1133 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-09-19 | 90 | 2025-12-21 | 2026-03-21 | 2026-03-23 | 240061 |
| 1134 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-07-15 | 90 | 2026-01-28 | 2026-04-28 | n/a | 221715 |
| 1135 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-05-18 | 90 | 2026-02-05 | 2026-05-06 | 2026-04-01 | 207341 |
| 1136 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-05-03 | 90 | 2026-02-06 | 2026-05-07 | n/a | 258707 |
| 1137 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2027-03-09 | 90 | 2025-12-21 | 2026-03-21 | 2026-03-24 | 172156 |
| 1138 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-05-01 | 90 | 2026-01-18 | 2026-04-18 | 2026-04-01 | 190365 |
| 1139 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2027-02-18 | 90 | 2025-12-27 | 2026-03-27 | n/a | 190920 |
| 1140 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-05-28 | 90 | 2026-03-11 | 2026-06-09 | 2026-03-31 | 194406 |
| 1141 | Coach | No | In service | 2026-03-13 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-07-23 | 90 | 2026-02-24 | 2026-05-25 | n/a | 117152 |
| 1142 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-06-21 | 90 | 2026-02-26 | 2026-05-27 | 2026-04-08 | 124458 |
| 1143 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-06-23 | 90 | 2025-12-20 | 2026-03-20 | 2026-03-24 | 135906 |
| 1144 | Coach | No | In service | 2026-03-15 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-11-27 | 90 | 2026-03-15 | 2026-06-13 | n/a | 129757 |
| 1151 | Coach | No | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-10-31 | 180 | 2025-10-06 | 2026-01-04 | n/a | 341075 |
| 1152 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2027-03-12 | 180 | 2025-10-08 | 2026-01-06 | 2026-03-25 | 339890 |
| 1153 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-07-29 | 180 | 2025-11-17 | 2026-02-15 | 2026-04-05 | 342676 |
| 1154 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-09-25 | 180 | 2025-11-19 | 2026-02-17 | 2026-03-30 | 344809 |
| 1155 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2027-02-08 | 180 | 2026-01-12 | 2026-04-12 | 2026-03-21 | 341502 |
| 1156 | Coach | Yes | In service | 2026-03-16 | Yes | DC-2 | Yes | DVIR-PAX | Active | 2026-10-25 | 180 | 2026-01-14 | 2026-04-14 | 2026-03-19 | 346789 |
| 2401 | Minibus | No | In service | 2026-03-16 | Yes | RC-1 | No | DVIR-STD | Active | 2026-06-09 | 90 | 2026-01-12 | 2026-04-12 | n/a | 280141 |
| 2402 | Minibus | No | In service | 2026-03-16 | Yes | RC-1 | No | DVIR-STD | Active | 2026-05-03 | 90 | 2026-02-09 | 2026-05-10 | n/a | 280828 |
| 2403 | Minibus | Yes | In service | 2026-03-16 | Yes | RC-1 | No | DVIR-STD | Active | 2027-02-21 | 90 | 2026-02-27 | 2026-05-28 | 2026-03-22 | 261753 |
| 2404 | Minibus | No | In service | 2026-03-16 | Yes | RC-1 | No | DVIR-STD | Active | 2026-03-26 | 90 | 2026-02-07 | 2026-05-08 | n/a | 231549 |
| 2405 | Minibus | No | In service | 2026-03-16 | Yes | RC-1 | No | DVIR-STD | Active | 2026-09-27 | 90 | 2026-02-16 | 2026-05-17 | n/a | 252336 |
| 2406 | Minibus | Yes | In service | 2026-03-15 | Yes | RC-1 | No | DVIR-STD | Active | 2026-08-27 | 90 | 2025-12-31 | 2026-03-31 | 2026-04-04 | 247789 |
| 2407 | Minibus | No | In service | 2026-03-16 | Yes | RC-1 | No | DVIR-STD | Active | 2026-04-18 | 90 | 2026-03-15 | 2026-06-13 | n/a | 223833 |
| 2408 | Minibus | No | In service | 2026-03-13 | Yes | RC-1 | No | DVIR-STD | Active | 2026-10-18 | 90 | 2026-03-05 | 2026-06-03 | n/a | 218331 |
| 2409 | Minibus | Yes | In service | 2026-03-16 | Yes | RC-1 | No | DVIR-STD | Active | 2026-09-05 | 90 | 2026-01-02 | 2026-04-02 | 2026-04-08 | 202808 |

… (15 more rows and more columns in the original file)
