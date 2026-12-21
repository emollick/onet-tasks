# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BBF-IC-FRM-014\_Alarm\_Change\_Request\_MOC-2026-031.xlsx

[Open the file](output/BBF-IC-FRM-014_Alarm_Change_Request_MOC-2026-031.xlsx) · Excel workbook, 30 KB

**Sheet: 1 Request**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |
|---|---|---|---|
| ALARM CHANGE REQUEST - COVER |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |
| Plant and area | Buckbrush Flat: Units 1 and 2, production wells, injection pumps |   |   |
| Title of change | July 2026 alarm review: changes to frequent, standing and like-built alarms |   |   |
| Requested by / position | Sean Yoshida, Geothermal Production Manager |   |   |
| Date of request | 2026-08-14 |   |   |
| Alarm data period reviewed | 2026-07-01 00:00 to 2026-07-31 24:00 (31 days) |   |   |
| Permanent or temporary | Permanent, except the PW-4 group disable: temporary until the well returns (planned 2026-10-05) |   |   |
| Requested DCS load date | 2026-08-26 (next load window) |   |   |
| Reason for change | The Chicago console took 6,196 alarms from Buckbrush Flat in July, 200 a day against a limit of 150. Ten alarms made 82% of them, and eight alarms stood for more than 24 hours. Most came from alarm settings, not plant upsets: no delay, small deadband, no check of the run command, a limit inside the … |   |   |
| Scope of change (tags and types) | 80 lines on sheet 5: 72 modify, 4 add, 4 delete.<br>LIC-1120, LIC-2120 PVLO, PVHI. FI-3051 to 3054 PVLO. FI-3011 to 3041 and TI-3015 to 3045 BADPV. TI-2215 PVHI. PI-1130A/B, PI-2130A/B PVHI, replaced by PY-1130, PY-2130 PVHI and deviation PDY-1130, PDY-2130. PI-3111, PI-3112 PVLO. PW-4 group (eight … |   |   |
| Documents to be revised | BBF-IC-DB-002 Master Alarm Database, Rev 7 to Rev 8. DCS configuration backup. Operator alarm help text for TI-2215, PY-1130, PY-2130, PDY-1130, PDY-2130. PW-4 return-to-service checklist. Fan staging settings record. |   |   |
| Hazard screening | Comment | Yes / No | Control or follow-up |
| Does the change alter any HMA or SAF class alarm? | AI-4107 and LI-4201 are SAF class and are not on the change list. The PVHIHI on PY-1130 and PY-2130 (HMA) is on the same tag as the new PVHI and stays as it is. | No | Faulty AI-4107 is repaired (WO 26-0960). At the load, confirm the PVHIHI settings are unchanged. |
| Does it alter a trip, interlock or SIS setting? | All trip values stay. The bearing trips are in the machine protection system and cannot be set from the DCS. The PI-1130 and PI-2130 transmitters still feed the trip. | No | Fan staging restart points (sheet 6 item 3) are normal control, not an interlock. |
| Does it lengthen the time before an operator learns of a real upset? | Delays of 5 to 300 s are added. The largest share of the time available is 17 % (LIC low level, 60 s of 6 min); the rule allows 25 %. TI-2215 alarms 10 degF later, about 7 to 10 min on loss of oil flow. | Yes | Replay shows that all 4 real low levels, 5 inhibitor losses, 13 fan group trips and 27 fan 18 running alarms still come in. Review in September (sheet 6 item 14). |
| Does it suppress any alarm in a plant state where the alarm is still needed? | Suppressed states: fan group commanded off, injection pump stopped, 30 s after a fan start, PW-4 idle. In none of these does the operator have an action. | No | A pump or fan trip still alarms (XA tags). Test each logic before release. PW-4 alarms are restored before P-104 starts. |
| Does it move a limit closer to a trip? | TI-2215 only: 185 to 195 degF, trip 210. 195 is the maker's alarm setting (KD-7714 item 4) and is already used on U1. 10 to 15 min remain to the trip at the maker's heating rate. | Yes | Operator action now starts with a load reduction. Limit may not go above 195. |
| Do operating procedures or operator training need to change? | Operators get one condenser pressure alarm per unit, a deviation alarm, new priorities, and fan alarms that mean a trip. | Yes | Brief all console and field shifts before the load (Duane Miller). Update alarm help text. |
| Can the previous configuration be restored within one shift? | Alarm settings and logic only; no wiring. The saved Rev 7 configuration can be reloaded. | Yes | Save and check the backup before the load. I&amp;C Supervisor to confirm the reload time at the committee. |
| Approval | Name | Date | Signature |
| VP Plant Operations | Folake Sanders |   |   |
| I&amp;C Supervisor | Nadia Begay |   |   |
| Maintenance Supervisor | Jeffrey Young |   |   |
| PSM and MOC Coordinator | Sophia Crawford |   |   |
| Lead Operator | Duane Miller |   |   |

**Sheet: 2 Performance**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |
|---|---|---|---|---|
| ALARM SYSTEM PERFORMANCE FOR THE PERIOD |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |
| Measure (PHL-001 section 9) | Target | Period result | Estimate with change in effect | Basis / remarks |
| Annunciated alarms, total | - | 6196 | 1218 | ALM records in the July journal. Estimate replays July against sheet 5: on-delays, logic, limits and the A/B merge only. No credit for deadband or repairs. |
| Average per day | 150 or fewer | 199.871 | 39.2903 | Target met. With deadband credit on PY-1130 and PY-2130 where the hourly historian minimum stayed above 27 psia, the total would be 1,053 (34.0 per day). |
| Average per hour | 6 or fewer | 8.328 | 1.6371 | 744 hours. Target met. |
| Days with more than 300 alarms | 0 | 3 | 0 | July 25, 29 and 30. Worst day 378 in July; 71 in the estimate (July 11). |
| 10-minute periods with more than 10 alarms, count | - | 51 | 2 | Two remain: the unit trips of July 9 (15:40, U1) and July 18 (17:00, U2). |
| 10-minute periods with more than 10 alarms, % of period | under 1 % | 0.0114 | 0.0004 | 4,464 fixed periods. Target met. |
| Most alarms in one 10-minute period | 10 or fewer | 20 | 20 | Target NOT met. The peak is the U2 trip of July 18, 17:00. These follow from the trip itself; this request does not address alarm bursts on a unit trip. |
| Share of total from ten most frequent alarms | 5 % or less | 0.8244 | 0.656 | Target NOT met. AI-4107 (264) and the condenser pressure alarms (231 and 81) are 47% of the estimate. They fall when the sensor is replaced and the U1 condenser is washed. |
| Chattering alarms, number of alarms | 0 | 7 | 1 | July: LIC-1120 PVLO, FI-3051 PVLO, FI-3021 BADPV, PI-1130A, PI-1130B, PI-2130A, PI-2130B (PI-1130A on one run of exactly 60 s). Estimate: PY-1130 PVHI, one burst; the 1.0 psi deadband removes it. |
| Alarms standing more than 24 hours, number of alarms | fewer than 5 | 8 | 2 | See sheet 4. Remaining: PDI-1262 (valid, filter to be changed) and LI-4201 (SAF, tank inspection under permit). |
| Annunciated priority mix, High | about 5 % | 0.7326 | 0.5361 | July 4,539; estimate 653. Target NOT met: AI-4107 and condenser pressure are High and stay High. |
| Annunciated priority mix, Medium | about 15 % | 0.2372 | 0.22 | July 1,470; estimate 268. |
| Annunciated priority mix, Low | about 80 % | 0.0302 | 0.2438 | July 187; estimate 297. Target NOT met. |

**Sheet: 3 Frequent alarms**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TEN MOST FREQUENT ALARMS |   |   |   |   |   |   |   |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |   |   |   |   |   |   |   |
| Rank | Tag | Type | Description | Count | % of total | Cumulative % | Median duration (s) | Chattering (Y/N) | Cause found | Disposition | Estimated count after change |
| 1 | LIC-1120 | PVLO | U1 VAPORIZER LEVEL | 1572 | 0.2537 | 0.2537 | 4 | Y | U1 level cycles 2 % either side of 48 % every 9 min since LV-1120 got a new positioner on June 24; boiling noise at the bottom of each swing crosses 45 % repeatedly. Likely valve stiction, old tuning not checked; LIC-2120 is steady on the same tuning. Alarm has 0.2 % deadband and no delay. Four … | RETUNE THE LOOP after a valve signature, and CHANGE THE ALARM: 60 s, 2 % deadband, limit stays 45 %. Same for LIC-2120 and both high alarms. Sheet 5 lines 1 to 4; sheet 6 items 1, 2. | 7 |
| 2 | FI-3051 | PVLO | PW-1 SCALE INHIBITOR FLOW | 1236 | 0.1995 | 0.4532 | 5 | Y | P-501 pulsation dampener has lost its charge; flow reads near zero between strokes. Alarm has no delay. Five real losses, 9 to 41 min (July 4, 11, 16, 22, 28), were buried in false alarms. | REPAIR THE EQUIPMENT (WO 26-0979) and CHANGE THE ALARM: 300 s, deadband 0.25 gph, High to Medium. Same for FI-3052, 3053, 3054. All five real losses still alarm. | 5 |
| 3 | FI-3021 | BADPV | PW-2 BRINE FLOW | 461 | 0.0744 | 0.5276 | 7 | Y | PW-2 radio dropouts; antenna mast leaning. 457 of 461 cleared within 39 s. Alarm has no delay and is High where the philosophy gives Low. | CHANGE THE ALARM: 60 s, Low; same for FI-3031, with the matching fault corrected on the other bad-signal alarms. REPAIR THE EQUIPMENT (WO 26-0871). | 4 |
| 4 | TI-2215 | PVHI | U2 GENERATOR DE BRG TEMP | 342 | 0.0552 | 0.5828 | 70 | N | Limit of 185 degF is inside the normal range (165 to 192 degF). It is a 2014 commissioning value never reconciled to KD-7714, which gives 195. Bearing is healthy: RTD elements agree, oil normal, July maximum 191.1 degF, on average 9 degF above U1 in hot weather (maker accepts 10). | CHANGE THE ALARM: 195 degF, 3 degF deadband, 5 s, as TI-1215. No repair. | 0 |
| 5 | PI-1130A | PVHI | U1 CONDENSER PRESSURE XMTR A | 301 | 0.0486 | 0.6314 | 42 | Y | Real high condenser pressure on hot afternoons (July 1 reached 32.0 psia; trip 34). Counted twice because the alarm is on both transmitters, and repeated because deadband is 0.1 psi with no delay. | CHANGE THE ALARM: delete here, add one on PY-1130 (28 psia, 1.0 psi, 15 s, High) and an A/B deviation alarm. Same for U2. Column L is PY-1130. | 231 |
| 6 | PI-1130B | PVHI | U1 CONDENSER PRESSURE XMTR B | 299 | 0.0483 | 0.6796 | 47 | Y | Duplicate of PI-1130A: same header, within 0.3 psi. Priority differs from A (Medium against High) for the same condition. | CHANGE THE ALARM: delete. Counted under PY-1130 in the row above. | 0 |
| 7 | AI-4107 | PVHI | LEL DETECTOR U2 TURBINE SEAL | 264 | 0.0426 | 0.7222 | 235 | N | Sensor fitted 2020 reads high in afternoon heat (maximum 12.3 % LEL). It came in on 26 days; a portable read 0 % each time, and AI-4106 and AI-4108 stayed at 2.1 % or lower. Faulty detector. | REPAIR THE EQUIPMENT: replace sensor (WO 26-0960). LEAVE THE ALARM AS IT IS: SAF class, not changed through this form. Until then, answer every alarm as real. No shelving. | 264 |
| 8 | XA-2456 | DISC | U2 ACC FAN GRP F STOPPED (FANS 16-18) | 220 | 0.0355 | 0.7577 | 372 | N | 214 of 220 were the DCS staging or sequencing the group off; the alarm ignores the command. Six were real trips on hot afternoons. The group also short-cycles at night: stopping it raises pressure 0.8 to 0.9 psi and the restart point is only 0.6 psi above the stop point. | CHANGE THE ALARM: suppress while the command is STOP, 10 s delay, all 12 fan groups. RETUNE the staging points (sheet 6 item 3). REPAIR the trips (WO 26-0994). | 6 |
| 9 | XA-1456 | DISC | U1 ACC FAN GRP F STOPPED (FANS 16-18) | 218 | 0.0352 | 0.7929 | 362 | N | As XA-2456: 214 of 218 were commanded. Four were real trips (July 3, 12, 21, 29). | As XA-2456. REPAIR the trips (WO 26-0993). | 4 |
| 10 | VSH-2418 | DISC | U2 ACC FAN 18 VIBRATION | 195 | 0.0315 | 0.8244 | 5 | N | 168 came within 19 s of a group F start and cleared in 7 s or less. From July 9, 27 more came with the fan running, six of them on July 31. Those are real: belts loose and glazed, blade pitch not checked. | REPAIR THE EQUIPMENT (WO 26-0977, bring forward) and CHANGE THE ALARM: 30 s start bypass, 10 s delay, Low, all 36 fans. The 27 running alarms still come in. | 27 |
|   |   |   | Ten alarms together | 5108 | 0.8244 |   |   |   | Estimate: July journal replayed against sheet 5, no credit for repairs or deadband. |   | 548 |

**Sheet: 4 Standing alarms**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| ALARMS STANDING MORE THAN 24 HOURS |   |   |   |   |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |   |   |   |   |
| No. | Tag | Type | Description | First active in period | Last cleared (or still active) | Total hours standing | Cause found | Disposition |
| 1 | PDI-1262 | PVHI | U1 LUBE OIL FILTER DP | Before July 1 (active at 2026-07-01 00:00) | Still active at 2026-07-31 24:00 | 744 | Filter element loaded: 26 to 28 psi since June 18. The standby housing is empty, so the operator cannot swing to it. The alarm is valid. While it stands, nothing warns of a further rise to the 35 psi bypass. | LEAVE THE ALARM AS IT IS and REPAIR THE EQUIPMENT: change the filter (WO 26-0899, elements due Aug 14, change Aug 17). Interim call-out at 30 psi on the local gauge. Sheet 6 item 4. |
| 2 | FI-3041 | PVLO | PW-4 BRINE FLOW | Before July 1 (active at 2026-07-01 00:00) | Still active at 2026-07-31 24:00 | 744 | PW-4 idle since March 11, pump P-104 at the vendor. No flow is expected. | CHANGE THE ALARM: disable with the PW-4 group of eight until the well returns (planned Oct 5). Restore step on sheet 6 item 13. |
| 3 | PI-3041 | PVLO | PW-4 WELLHEAD PRESSURE | Before July 1 (active at 2026-07-01 00:00) | Still active at 2026-07-31 24:00 | 744 | As FI-3041: no wellhead pressure on an idle well. | As FI-3041. |
| 4 | FI-3054 | PVLO | PW-4 SCALE INHIBITOR FLOW | Before July 1 (active at 2026-07-01 00:00) | Still active at 2026-07-31 24:00 | 744 | As FI-3041: no inhibitor is dosed to an idle well. | As FI-3041. Also gets the new FI-305x settings so that it returns correct. |
| 5 | TI-3045 | BADPV | PW-4 WELLHEAD TEMP | Before July 1 (active at 2026-07-01 00:00) | Still active at 2026-07-31 24:00 | 744 | Open thermocouple on the idle well. Priority is Medium where the philosophy gives Low. | As FI-3041, and change to Low with 10 s delay. REPAIR the thermocouple before the well returns (WO 26-1023). |
| 6 | PI-3111 | PVLO | INJ PUMP P-301A DISCH PRESSURE | 2026-07-06 09:15 | 2026-07-27 08:58 | 335.2 | Standby pump P-301A is stopped, so discharge pressure is low. The alarm has no run-status condition. P-301A and B swap duty about every Monday. Two periods: July 6 to 13 and July 20 to 27. | CHANGE THE ALARM: suppress while XS-3111 = 0 and for 30 s after start; 15 s, deadband 12 psi. |
| 7 | PI-3112 | PVLO | INJ PUMP P-301B DISCH PRESSURE | Before July 1 (active at 2026-07-01 00:00) | Still active at 2026-07-31 24:00 | 408.6 | As PI-3111, pump P-301B. Three periods: to July 6, July 13 to 20, and from July 27. | As PI-3111, with XS-3112. |
| 8 | LI-4201 | PVLO | FIRE WATER TANK LEVEL | 2026-07-14 07:48 | 2026-07-16 12:06 | 52.3 | Tank T-4201 drawn down for inspection, July 14 to 16, under impairment permit FI-26-07 (WO 26-0936, closed). | LEAVE AS IT IS. SAF class; the alarm was correct and the permit covered it. |
| 9 | End of list |   |   |   |   |   | Eight alarms. Hours are July hours only. |   |
| 10 |   |   |   |   |   |   |   |   |
| 11 |   |   |   |   |   |   |   |   |
| 12 |   |   |   |   |   |   |   |   |
| 13 |   |   |   |   |   |   |   |   |
| 14 |   |   |   |   |   |   |   |   |

**Sheet: 5 Change list**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALARM CONFIGURATION CHANGES FOR DCS LOAD |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Proposed columns give the full setting to load; bold marks a change from database Rev 7. Suppression text is for the suppression input of the alarm. s = section of PHL-001. July and estimate = annunciated alarms. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Tag | Type | Action (Modify / Add / Delete) | Limit, current | Limit, proposed | Deadband, current (EU) | Deadband, proposed (EU) | On-delay, current (s) | On-delay, proposed (s) | Off-delay, current (s) | Off-delay, proposed (s) | Priority, current | Priority, proposed | Suppression or alarm logic, proposed | Operator action (if changed) |
| 1 | LIC-1120 | PVLO | Modify | 45 | 45 | 0.2 | 2 | 0 | 60 | 0 | 0 | H | H | None. No change. | No change |
| 2 | LIC-1120 | PVHI | Modify | 60 | 60 | 0.2 | 5 | 0 | 60 | 0 | 0 | H | H | None. No change. | No change |
| 3 | LIC-2120 | PVLO | Modify | 45 | 45 | 0.2 | 2 | 0 | 60 | 0 | 0 | H | H | None. No change. | No change |
| 4 | LIC-2120 | PVHI | Modify | 60 | 60 | 0.2 | 5 | 0 | 60 | 0 | 0 | H | H | None. No change. | No change |
| 5 | FI-3051 | PVLO | Modify | 1 | 1 | 0.05 | 0.25 | 0 | 300 | 0 | 0 | H | M | None. No change. | No change |
| 6 | FI-3052 | PVLO | Modify | 1 | 1 | 0.05 | 0.25 | 0 | 300 | 0 | 0 | H | M | None. No change. | No change |
| 7 | FI-3053 | PVLO | Modify | 1 | 1 | 0.05 | 0.25 | 0 | 300 | 0 | 0 | H | M | None. No change. | No change |
| 8 | FI-3054 | PVLO | Modify | 1 | 1 | 0.05 | 0.25 | 0 | 300 | 0 | 0 | H | M | Suppress while PW4\_OOS = 1 (new I&amp;C switch, one for all eight PW-4 alarms). | No change |
| 9 | FI-3021 | BADPV | Modify | BAD | BAD | - | - | 0 | 60 | 0 | 0 | H | L | None. No change. | No change |
| 10 | FI-3031 | BADPV | Modify | BAD | BAD | - | - | 0 | 60 | 0 | 0 | H | L | None. No change. | No change |
| 11 | FI-3011 | BADPV | Modify | BAD | BAD | - | - | 0 | 10 | 0 | 0 | L | L | None. No change. | No change |
| 12 | FI-3041 | BADPV | Modify | BAD | BAD | - | - | 0 | 10 | 0 | 0 | L | L | Suppress while PW4\_OOS = 1 (new I&amp;C switch, one for all eight PW-4 alarms). | No change |
| 13 | TI-3015 | BADPV | Modify | BAD | BAD | - | - | 0 | 10 | 0 | 0 | M | L | None. No change. | No change |
| 14 | TI-3025 | BADPV | Modify | BAD | BAD | - | - | 0 | 60 | 0 | 0 | M | L | None. No change. | No change |
| 15 | TI-3035 | BADPV | Modify | BAD | BAD | - | - | 0 | 60 | 0 | 0 | M | L | None. No change. | No change |
| 16 | TI-3045 | BADPV | Modify | BAD | BAD | - | - | 0 | 10 | 0 | 0 | M | L | Suppress while PW4\_OOS = 1 (new I&amp;C switch, one for all eight PW-4 alarms). | No change |
| 17 | TI-2215 | PVHI | Modify | 185 | 195 | 0.5 | 3 | 0 | 5 | 0 | 0 | H | H | None. No change. | Reduce load at once; do not wait for the trip. Then check oil supply temperature and pressure and oil cooler fans. On loss of oil flow there are 10 to 15 min to the trip. |
| 18 | PI-1130A | PVHI | Delete | 28 | - | 0.1 | - | 0 | - | 0 | - | H |   | Remove PVHI from this tag. Replaced by PY-1130 PVHI. | No change |
| 19 | PI-1130B | PVHI | Delete | 28 | - | 0.1 | - | 0 | - | 0 | - | M |   | Remove PVHI from this tag. Replaced by PY-1130 PVHI. | No change |
| 20 | PY-1130 | PVHI | Add | - | 28 | - | 1 | - | 15 | - | 0 | - | H | Process high alarm on the existing high-select of A and B. No suppression. Class STD. Leave the PVHIHI (HMA, 34 psia) on this tag as it is. | Confirm all fans running; start bundle wash or fog if available; cut brine flow to hold below 30 psia; purge non-condensables. (Text moved from XMTR A.) |
| 21 | PDY-1130 | PVHI | Add | - | 1 | - | 0.5 | - | 60 | - | 0 | - | L | New calculated tag, psi: absolute value of PI-1130A minus PI-1130B. No suppression. Class STD. | Compare both readings with the trend and the other unit; work request to I&amp;C for the wrong one. |
| 22 | PI-2130A | PVHI | Delete | 28 | - | 0.1 | - | 0 | - | 0 | - | H |   | Remove PVHI from this tag. Replaced by PY-2130 PVHI. | No change |
| 23 | PI-2130B | PVHI | Delete | 28 | - | 0.1 | - | 0 | - | 0 | - | M |   | Remove PVHI from this tag. Replaced by PY-2130 PVHI. | No change |
| 24 | PY-2130 | PVHI | Add | - | 28 | - | 1 | - | 15 | - | 0 | - | H | Process high alarm on the existing high-select of A and B. No suppression. Class STD. Leave the PVHIHI (HMA, 34 psia) on this tag as it is. | Confirm all fans running; start bundle wash or fog if available; cut brine flow to hold below 30 psia; purge non-condensables. (Text moved from XMTR A.) |
| 25 | PDY-2130 | PVHI | Add | - | 1 | - | 0.5 | - | 60 | - | 0 | - | L | New calculated tag, psi: absolute value of PI-2130A minus PI-2130B. No suppression. Class STD. | Compare both readings with the trend and the other unit; work request to I&amp;C for the wrong one. |
| 26 | PI-3111 | PVLO | Modify | 320 | 320 | 5 | 12 | 0 | 15 | 0 | 0 | H | H | Suppress while XS-3111 = 0 and for 30 s after XS-3111 changes from 0 to 1. | No change |
| 27 | PI-3112 | PVLO | Modify | 320 | 320 | 5 | 12 | 0 | 15 | 0 | 0 | H | H | Suppress while XS-3112 = 0 and for 30 s after XS-3112 changes from 0 to 1. | No change |
| 28 | FI-3041 | PVLO | Modify | 1400 | 1400 | 60 | 60 | 15 | 15 | 0 | 0 | M | M | Suppress while PW4\_OOS = 1 (new I&amp;C switch, one for all eight PW-4 alarms). | No change |
| 29 | PI-3041 | PVLO | Modify | 95 | 95 | 3 | 3 | 15 | 15 | 0 | 0 | H | H | Suppress while PW4\_OOS = 1 (new I&amp;C switch, one for all eight PW-4 alarms). | No change |
| 30 | XA-3040 | DISC | Modify | TRIP | TRIP | - | - | 0 | 0 | 0 | 0 | H | H | Suppress while PW4\_OOS = 1 (new I&amp;C switch, one for all eight PW-4 alarms). | No change |
| 31 | TI-3045 | PVLO | Modify | 294 | 294 | 2 | 2 | 60 | 60 | 0 | 0 | L | L | Suppress while PW4\_OOS = 1 (new I&amp;C switch, one for all eight PW-4 alarms). | No change |
| 32 | VI-3046 | PVHI | Modify | 0.35 | 0.35 | 0.02 | 0.02 | 5 | 5 | 0 | 0 | M | M | Suppress while PW4\_OOS = 1 (new I&amp;C switch, one for all eight PW-4 alarms). | No change |
| 33 | XA-1456 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-1456 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 34 | XA-1455 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-1455 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 35 | XA-1451 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-1451 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 36 | XA-1452 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-1452 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 37 | XA-1453 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-1453 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 38 | XA-1454 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-1454 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 39 | XA-2456 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-2456 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 40 | XA-2455 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-2455 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 41 | XA-2451 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-2451 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 42 | XA-2452 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-2452 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 43 | XA-2453 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-2453 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 44 | XA-2454 | DISC | Modify | STOPPED | STOPPED | - | - | 0 | 10 | 0 | 0 | M | M | Suppress while HS-2454 = STOP. Alarm condition unchanged: any run feedback in the group = 0. Hold the on-delay timer at zero while suppressed. | No change |
| 45 | VSH-2418 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2456 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 46 | VSH-2401 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2451 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 47 | VSH-2402 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2451 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 48 | VSH-2403 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2451 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 49 | VSH-2404 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2452 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 50 | VSH-2405 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2452 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 51 | VSH-2406 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2452 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 52 | VSH-2407 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2453 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 53 | VSH-2408 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2453 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 54 | VSH-2409 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2453 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |
| 55 | VSH-2410 | DISC | Modify | HIGH | HIGH | - | - | 0 | 10 | 0 | 0 | M | L | Suppress for 30 s from HS-2454 changing STOP to START. Hold the on-delay timer at zero while suppressed. | No change |

… (25 more rows and more columns in the original file)

**Sheet: 6 Field and control actions**

| BUCKBRUSH FLAT GEOTHERMAL PLANT |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| FIELD REPAIRS AND CONTROL TUNING THAT GO WITH THE CHANGE |   |   |   |   |   |   |
| Form BBF-IC-FRM-014 Rev 3   MOC No. BBF-MOC-2026-031 |   |   |   |   |   |   |
| No. | Tag / equipment | Action | Work order (if open) | Owner | Due | Why it is needed / done when |
| 1 | LV-1120 | Run a valve signature and a step test of 0.5, 1 and 2 % each way. Check positioner setup, packing friction and that the DCS output is not limited to steps (it moves in 0.6 % steps in the July 22 trend). Correct what is found. | None. Raise WO | Nadia Begay, I&amp;C | 2026-08-21 | The cycle began with the new positioner on June 24. Done when the valve follows a 0.5 % step both ways. |
| 2 | LIC-1120 | Retune after item 1. Present gain 2.4, reset 4.0 min. Start the test at gain 1.2, reset 8.0 min, and set final values from the step response. | None. Raise WO | Nadia Begay, I&amp;C | 2026-08-25 | Tuning alone will not cure a sticking valve, so item 1 comes first. Done when level holds within 1.5 % of 48 % for 24 h at steady load. Record final values. |
| 3 | Fan staging, U1 and U2 groups E and F | Widen the restart points. Group F: stop at 15.0 psia, restart at 16.2 (now 15.6). Group E: stop at 13.2, restart at 14.4 (now 13.8). Stop points do not change. | None. Control change | Nadia Begay, I&amp;C | 2026-08-26 | Stopping a group raises pressure 0.8 to 0.9 psi, more than the 0.6 psi gap, so it restarts itself: 212 starts on U1 group F in July. Needs committee agreement. Done when no group restarts within 10 min of a stop on three nights. |
| 4 | F-1262 | Change the filter: fit new elements in the standby housing, swing, then renew the loaded side. Until then read the local gauge twice a shift and call the Production Manager at 30 psi. | 26-0899 | Jeffrey Young, Maintenance | 2026-08-17 | Bypass opens at 35 psi and sends unfiltered oil to the bearings. Elements due Aug 14 (PO 88213). Done when DP is below 18 psi, the alarm has cleared, and the standby housing is loaded. |
| 5 | AI-4107 | Replace the sensor, calibrate and bump test. Detector stays in service; every alarm is answered as real until then. | 26-0960 | Nadia Begay, I&amp;C | 2026-08-12 | SAF device. Done when it reads 0 to 3 % LEL through three hot afternoons. Report to the committee if the sensor is late. |
| 6 | FN-2418 | Fit the new belts and check blade pitch, bearings and switch mounting. Bring forward from Aug 21. | 26-0977 | Jeffrey Young, Maintenance | 2026-08-18 | Running vibration alarms rose to six on July 31. Belts are in store. Done when there is no closure at start or while running for one week. |
| 7 | P-501 | Renew the dampener diaphragm and recharge. While the kit is out, check the dampener charge on the PW-2 and PW-3 inhibitor pumps. | 26-0979 | Jeffrey Young, Maintenance | 2026-08-18 | Restores a flow reading the operators can trust. Done when FI-3051 stays above 1.8 gph between strokes. |
| 8 | PW-2 RTU | Straighten the mast and re-aim the antenna. Check the PW-3 signal level on the same visit. | 26-0871 | Nadia Begay, I&amp;C | 2026-08-19 | Waiting for a lift. PW-3 also drops out with a plumb mast. Done when dropouts are below 2 a day. |
| 9 | MCC-1F | Check overload settings, fan currents, belts and blade pitch on U1 group F. Add U1 group B (trip July 17). | 26-0993 | Jeffrey Young, Maintenance | 2026-08-24 | Four trips in July, each about 0.4 MW on a hot afternoon. Group B is not on the work order. Done when cause is recorded. |
| 10 | MCC-2F | Same check on U2 group F; combine with FN-2418, which is in this group. Add U2 group C (trips July 23 and 24). | 26-0994 | Jeffrey Young, Maintenance | 2026-08-24 | Six trips in July. Group C is not on the work order. Done when cause is recorded. |
| 11 | A-1001 | Wash the U1 condenser bundles as scheduled. | 26-0839 | Jeffrey Young, Maintenance | 2026-08-20 | U1 ran about 1 psi above U2 and reached 32.0 psia on July 1, 2 psi from the trip. The remaining PY-1130 alarms are real. |
| 12 | DCS load | Save the present configuration. Test every logic type on sheet 5 before release: fan trip with command at START, fan commanded off, pump changeover, fan start, PW4\_OOS. Check what PY-1130 and PY-2130 do when one transmitter goes bad; the database has no bad-signal alarm for these trip inputs. | MOC-2026-031 | Nadia Begay, I&amp;C | 2026-08-26 | Done when tests are signed, database Rev 8 is issued and the operators on all shifts are briefed (Duane Miller). |
| 13 | PW-4 alarms | Restore: set PW4\_OOS = 0 and prove all eight alarms before the first start of P-104. Repair TI-3045 first. Add the step to the PW-4 return-to-service checklist. | 26-0688, 26-1023 | Nadia Begay, I&amp;C | 2026-10-05 | The group disable is temporary. Date follows the pump. Done when the eight alarms are tested and in service. |
| 14 | Follow-up review | Compare the September journal with the estimate on sheet 2. Confirm that PY, FI-305x, fan group and VSH alarms behave as predicted. | None | Sean Yoshida, Production Manager | 2026-10-09 | Shows whether the change worked and whether any real event came in late. |

## BBF\_July\_2026\_Replay\_by\_Alarm.xlsx

[Open the file](output/BBF_July_2026_Replay_by_Alarm.xlsx) · Excel workbook, 16 KB

**Sheet: By alarm**

| July 2026 journal replay, by alarm |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Support for sheets 2 and 3 of form BBF-IC-FRM-014, MOC No. BBF-MOC-2026-031. Counts are ALM records. No credit for deadband or repairs. |   |   |   |   |   |   |   |
| Tag | Type | July count | Estimate | Priority, July | Priority, estimate | Form line | Replay rule |
| LIC-1120 | PVLO | 1572 | 7 | H | H | 1 | Kept if ALM to RTN is 60 s or longer. |
| FI-3051 | PVLO | 1236 | 5 | H | M | 5 | Kept if ALM to RTN is 300 s or longer. |
| FI-3021 | BADPV | 461 | 4 | H | L | 9 | Kept if ALM to RTN is 60 s or longer. |
| TI-2215 | PVHI | 342 | 0 | H | H | 17 | Historian hourly maximum 191.1 degF is below the new 195 degF limit. |
| PI-1130A | PVHI | 301 | 0 | H | - | 18 | Deleted. Active times of A and B are joined and counted on the PY tag. |
| PI-1130B | PVHI | 299 | 0 | M | - | 19 | Deleted. Active times of A and B are joined and counted on the PY tag. |
| AI-4107 | PVHI | 264 | 264 | H | H | - | SAF class, not changed. |
| XA-2456 | DISC | 220 | 6 | M | M | 39 | Kept if the last HS command was START and the stop lasted 10 s or longer. |
| XA-1456 | DISC | 218 | 4 | M | M | 33 | Kept if the last HS command was START and the stop lasted 10 s or longer. |
| VSH-2418 | DISC | 195 | 27 | M | L | 45 | Kept if 10 s or longer outside the 30 s after a group START. |
| PI-2130A | PVHI | 106 | 0 | H | - | 22 | Deleted. Active times of A and B are joined and counted on the PY tag. |
| PI-2130B | PVHI | 98 | 0 | M | - | 23 | Deleted. Active times of A and B are joined and counted on the PY tag. |
| XA-2455 | DISC | 78 | 0 | M | M | 40 | Kept if the last HS command was START and the stop lasted 10 s or longer. |
| FI-3031 | BADPV | 62 | 0 | H | L | 10 | Kept if ALM to RTN is 60 s or longer. |
| FI-3052 | PVLO | 44 | 0 | H | M | 6 | Kept if ALM to RTN is 300 s or longer. |
| II-4231 | PVHI | 41 | 41 | L | L | - | Not changed. |
| LIC-2120 | PVLO | 39 | 1 | H | H | 3 | Kept if ALM to RTN is 60 s or longer. |
| VI-3036 | PVHI | 36 | 36 | M | M | - | Not changed. |
| TI-1131 | PVHI | 34 | 34 | L | L | - | Not changed. |
| TI-2261 | PVHI | 31 | 31 | M | M | - | Not changed. |
| FI-3053 | PVLO | 29 | 0 | H | M | 7 | Kept if ALM to RTN is 300 s or longer. |
| VSH-1407 | DISC | 28 | 27 | M | L | 69 | Kept if 10 s or longer outside the 30 s after a group START. |
| XA-4251 | DISC | 27 | 27 | L | L | - | Not changed. |
| XA-4211 | DISC | 22 | 22 | L | L | - | Not changed. |
| TI-2131 | PVHI | 21 | 21 | L | L | - | Not changed. |
| XA-1455 | DISC | 20 | 0 | M | M | 34 | Kept if the last HS command was START and the stop lasted 10 s or longer. |
| PDI-1107 | PVHI | 19 | 19 | L | L | - | Not changed. |
| PI-3120 | PVHI | 19 | 19 | M | M | - | Not changed. |
| VSH-1418 | DISC | 19 | 19 | M | L | 80 | Kept if 10 s or longer outside the 30 s after a group START. |
| FI-3121 | PVLO | 16 | 16 | M | M | - | Not changed. |
| LIC-1140 | PVHI | 16 | 16 | M | M | - | Not changed. |
| VSH-2417 | DISC | 16 | 16 | M | L | 62 | Kept if 10 s or longer outside the 30 s after a group START. |
| TI-1261 | PVHI | 14 | 14 | M | M | - | Not changed. |
| VSH-2404 | DISC | 13 | 13 | M | L | 49 | Kept if 10 s or longer outside the 30 s after a group START. |
| FI-3122 | PVLO | 12 | 12 | M | M | - | Not changed. |
| LI-2155A | PVLO | 11 | 11 | H | H | - | Not changed. |
| TI-2106 | PVLO | 11 | 11 | M | M | - | Not changed. |
| LIC-2140 | PVHI | 10 | 10 | M | M | - | Not changed. |
| TI-4232 | PVHI | 9 | 9 | M | M | - | Not changed. |
| VI-1212 | PVHI | 9 | 9 | H | H | - | Not changed. |
| LIC-2120 | PVHI | 9 | 0 | H | H | 4 | Kept if ALM to RTN is 60 s or longer. |
| FI-3011 | PVLO | 8 | 8 | M | M | - | Not changed. |
| TI-1106 | PVLO | 8 | 8 | M | M | - | Not changed. |
| TI-4240 | PVHI | 8 | 8 | L | L | - | Not changed. |
| FI-3031 | PVLO | 7 | 7 | M | M | - | Not changed. |
| TI-1111 | PVLO | 7 | 7 | M | M | - | Not changed. |
| XA-4250 | DISC | 7 | 7 | M | M | - | Not changed. |
| LIC-1140 | PVLO | 6 | 6 | H | H | - | Not changed. |
| PDI-2107 | PVHI | 6 | 6 | L | L | - | Not changed. |
| TI-2301 | PVHI | 6 | 6 | M | M | - | Not changed. |
| TI-1152B | PVHI | 5 | 5 | M | M | - | Not changed. |
| TI-2111 | PVLO | 5 | 5 | M | M | - | Not changed. |
| TI-3035 | PVLO | 5 | 5 | L | L | - | Not changed. |
| VSH-1411 | DISC | 5 | 5 | M | L | 73 | Kept if 10 s or longer outside the 30 s after a group START. |
| LI-1263 | PVLO | 4 | 4 | M | M | - | Not changed. |
| LI-3130 | PVHI | 4 | 4 | M | M | - | Not changed. |
| PDI-2270 | PVLO | 4 | 4 | H | H | - | Not changed. |

… (54 more rows in the original file)

**Sheet: Real events kept**

| Real events in July that still alarm after the change |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tag | Type | Condition began | Cleared | Lasted (s) | Would alarm at | What it was |
| LIC-1120 | PVLO | 2026-07-06 10:16:50 | 2026-07-06 10:24:27 | 457 | 2026-07-06 10:17:50 | Real low level; hourly minimum 40.5 % |
| LIC-1120 | PVLO | 2026-07-09 15:42:40 | 2026-07-09 16:08:53 | 1573 | 2026-07-09 15:43:40 | Real low level; hourly minimum 39.2 % (unit 1 trip) |
| LIC-1120 | PVLO | 2026-07-15 02:42:14 | 2026-07-15 02:47:51 | 337 | 2026-07-15 02:43:14 | Real low level; hourly minimum 40.8 % |
| LIC-1120 | PVLO | 2026-07-27 19:07:09 | 2026-07-27 19:19:26 | 737 | 2026-07-27 19:08:09 | Real low level; hourly minimum 40.2 % |
| FI-3051 | PVLO | 2026-07-04 03:17:14 | 2026-07-04 03:39:37 | 1343 | 2026-07-04 03:22:14 | Real loss of inhibitor flow (air lock or empty tank) |
| FI-3051 | PVLO | 2026-07-11 21:48:14 | 2026-07-11 21:57:37 | 563 | 2026-07-11 21:53:14 | Real loss of inhibitor flow (air lock or empty tank) |
| FI-3051 | PVLO | 2026-07-16 05:02:14 | 2026-07-16 05:43:37 | 2483 | 2026-07-16 05:07:14 | Real loss of inhibitor flow (air lock or empty tank) |
| FI-3051 | PVLO | 2026-07-22 12:31:14 | 2026-07-22 12:45:37 | 863 | 2026-07-22 12:36:14 | Real loss of inhibitor flow (air lock or empty tank) |
| FI-3051 | PVLO | 2026-07-28 01:26:14 | 2026-07-28 01:59:37 | 2003 | 2026-07-28 01:31:14 | Real loss of inhibitor flow (air lock or empty tank) |
| FI-3021 | BADPV | 2026-07-07 18:12:02 | 2026-07-07 18:18:41 | 399 | 2026-07-07 18:13:02 | Long radio outage |
| FI-3021 | BADPV | 2026-07-13 16:44:02 | 2026-07-13 17:19:41 | 2139 | 2026-07-13 16:45:02 | Long radio outage |
| FI-3021 | BADPV | 2026-07-20 20:09:02 | 2026-07-20 20:12:41 | 219 | 2026-07-20 20:10:02 | Long radio outage |
| FI-3021 | BADPV | 2026-07-26 17:30:02 | 2026-07-26 17:42:41 | 759 | 2026-07-26 17:31:02 | Long radio outage |
| XA-1452 | DISC | 2026-07-17 14:50:12 | 2026-07-17 16:05:12 | 4500 | 2026-07-17 14:50:22 | Fan group stopped with the command at START |
| XA-1456 | DISC | 2026-07-03 14:21:40 | 2026-07-03 15:57:30 | 5750 | 2026-07-03 14:21:50 | Fan group stopped with the command at START |
| XA-1456 | DISC | 2026-07-12 16:02:11 | 2026-07-12 16:43:11 | 2460 | 2026-07-12 16:02:21 | Fan group stopped with the command at START |
| XA-1456 | DISC | 2026-07-21 13:37:05 | 2026-07-21 15:45:42 | 7717 | 2026-07-21 13:37:15 | Fan group stopped with the command at START |
| XA-1456 | DISC | 2026-07-29 17:48:52 | 2026-07-29 18:55:35 | 4003 | 2026-07-29 17:49:02 | Fan group stopped with the command at START |
| XA-2453 | DISC | 2026-07-23 16:10:44 | 2026-07-23 16:59:54 | 2950 | 2026-07-23 16:10:54 | Fan group stopped with the command at START |
| XA-2453 | DISC | 2026-07-24 11:02:09 | 2026-07-24 11:35:19 | 1990 | 2026-07-24 11:02:19 | Fan group stopped with the command at START |
| XA-2456 | DISC | 2026-07-05 15:12:33 | 2026-07-05 16:05:12 | 3159 | 2026-07-05 15:12:43 | Fan group stopped with the command at START |
| XA-2456 | DISC | 2026-07-08 13:55:19 | 2026-07-08 17:25:50 | 12631 | 2026-07-08 13:55:29 | Fan group stopped with the command at START |
| XA-2456 | DISC | 2026-07-14 16:40:02 | 2026-07-14 17:17:11 | 2229 | 2026-07-14 16:40:12 | Fan group stopped with the command at START |
| XA-2456 | DISC | 2026-07-19 14:08:47 | 2026-07-19 16:32:31 | 8624 | 2026-07-19 14:08:57 | Fan group stopped with the command at START |
| XA-2456 | DISC | 2026-07-25 17:21:30 | 2026-07-25 18:20:25 | 3535 | 2026-07-25 17:21:40 | Fan group stopped with the command at START |
| XA-2456 | DISC | 2026-07-30 15:33:09 | 2026-07-30 16:57:36 | 5067 | 2026-07-30 15:33:19 | Fan group stopped with the command at START |
| VSH-2418 | DISC | 2026-07-09 18:57:36 | 2026-07-09 18:57:54 | 18 | 2026-07-09 18:57:46 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-11 15:13:45 | 2026-07-11 15:15:18 | 93 | 2026-07-11 15:13:55 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-12 13:37:52 | 2026-07-12 13:39:24 | 92 | 2026-07-12 13:38:02 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-14 14:16:51 | 2026-07-14 14:17:17 | 26 | 2026-07-14 14:17:01 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-15 20:37:00 | 2026-07-15 20:37:36 | 36 | 2026-07-15 20:37:10 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-16 13:44:16 | 2026-07-16 13:45:43 | 87 | 2026-07-16 13:44:26 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-16 15:40:12 | 2026-07-16 15:41:04 | 52 | 2026-07-16 15:40:22 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-16 17:11:21 | 2026-07-16 17:12:03 | 42 | 2026-07-16 17:11:31 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-17 15:45:59 | 2026-07-17 15:46:55 | 56 | 2026-07-17 15:46:09 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-21 14:34:59 | 2026-07-21 14:35:56 | 57 | 2026-07-21 14:35:09 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-21 17:39:18 | 2026-07-21 17:39:58 | 40 | 2026-07-21 17:39:28 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-21 18:33:58 | 2026-07-21 18:34:56 | 58 | 2026-07-21 18:34:08 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-22 13:39:51 | 2026-07-22 13:42:31 | 160 | 2026-07-22 13:40:01 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-23 13:20:10 | 2026-07-23 13:21:33 | 83 | 2026-07-23 13:20:20 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-25 13:18:21 | 2026-07-25 13:19:38 | 77 | 2026-07-25 13:18:31 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-25 20:21:46 | 2026-07-25 20:22:24 | 38 | 2026-07-25 20:21:56 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-26 13:05:58 | 2026-07-26 13:10:32 | 274 | 2026-07-26 13:06:08 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-26 20:21:43 | 2026-07-26 20:22:37 | 54 | 2026-07-26 20:21:53 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-28 19:57:13 | 2026-07-28 19:59:39 | 146 | 2026-07-28 19:57:23 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-29 19:06:20 | 2026-07-29 19:06:45 | 25 | 2026-07-29 19:06:30 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-30 20:31:04 | 2026-07-30 20:31:42 | 38 | 2026-07-30 20:31:14 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-31 14:43:41 | 2026-07-31 14:46:39 | 178 | 2026-07-31 14:43:51 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-31 15:30:10 | 2026-07-31 15:32:47 | 157 | 2026-07-31 15:30:20 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-31 16:17:25 | 2026-07-31 16:18:55 | 90 | 2026-07-31 16:17:35 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-31 18:03:36 | 2026-07-31 18:04:44 | 68 | 2026-07-31 18:03:46 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-31 19:43:35 | 2026-07-31 19:44:50 | 75 | 2026-07-31 19:43:45 | Vibration with the fan running |
| VSH-2418 | DISC | 2026-07-31 20:23:07 | 2026-07-31 20:24:20 | 73 | 2026-07-31 20:23:17 | Vibration with the fan running |
