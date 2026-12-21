# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MPUB\_Night\_Console\_Compatibility\_Assessment.xlsx

[Open the file](output/MPUB_Night_Console_Compatibility_Assessment.xlsx) · Excel workbook, 245 KB

**Sheet: Summary**

| One person on electric and water, 22:00 to 06:00: compatibility assessment |   |   |   |
|---|---|---|---|
| Mirasol Public Utilities Board. Llano Grande Engineering, job 26-0417. May 20, 2026. |   |   |   |
| Answer: yes, with conditions |   |   |   |
| As they stand, no. One person should not work the two systems side by side today: nine clashes could cause a wrong operation or hide an urgent alarm. |   |   |   |
| With the changes marked Buy and Do on the Options sheet, one person can cover an ordinary night from October 5. |   |   |   |
| Planned switching and storm nights still need two people. No change on the list fixes that. |   |   |   |
| The numbers |   |   |   |
| Measure | Value | Note |   |
| Purchases | 16080 | A2, A3, C3 and C4, against \$25,000 |   |
| Left over | 8920 | Hold until the September check is passed |   |
| MPUB staff hours | 101 | Not charged to the project |   |
| Last delivery | 2026-08-05 | A2, if ordered May 27 |   |
| Training complete | 2026-09-23 | Go / no-go check the next day, September 24 |   |
| Alarms per 10 min, ordinary nights, April | 0.9808 | Guide: 1 is fine, 2 is the limit |   |
| Alarms per 10 min, ordinary nights, after fixes | 0.5481 | Busiest 10 minutes: 4 |   |
| Busiest 10 minutes, storm nights | 25 | Above 10 is a flood. Two nights of 28 |   |
| Time filled, ordinary night | 0.4486 | Assumes 1 minute to handle each alarm |   |
| Time filled, 23:00 to 02:00 with a switching order | 0.9983 | Cannot leave the radio for up to 41 minutes |   |
| Clashes by severity |   |   |   |
|   | Today | After changes |   |
| Critical | 9 | 0 |   |
| High | 14 | 0 |   |
| Medium | 14 | 5 |   |
| Low | 5 | 37 |   |
| Match, no action | 9 | 9 |   |
| Items compared | 51 | 51 |   |
| The nine critical clashes |   |   |   |
| Item | No. | Option | What can go wrong |
| Red and green on equipment | 1 | A2 | The same color means opposite things. A stopped pump reads as on, or a lost supply reads as live. |
| Steps to operate | 13 | A3 | A dispatcher used to a second step can start or stop a pump with what was meant as a selection. |
| Button positions | 14 | A3 | Reaching for CANCEL by habit on water lands on START. |
| Mouse wheel | 16 | A6 | A try at zooming changes a pressure or speed setpoint, and the next click sends it. Nothing on screen asks first. |
| F10 | 18 | A4 + C3 | F10 with the pointer on water wipes the water alarms unseen, and the breaker does not operate. A water operator acknowledging with F10 could execute an armed breaker. |
| Shared keyboard and mouse | 23 | C3 | Where a key goes depends on where the mouse was left. No other sign tells the person which system will act. |
| Alarm numbers | 24 | A8 | A water "1" is a note for the shift report. A water "4" needs action in under 5 minutes. |
| Alarm sounds | 26 | A7 | The sound for "run" on one side is the sound for "note it later" on the other, and the other way round. |
| Idle log-out | 49 | A11 | A 41-minute switching block outlasts it. The water screens and alarm list are gone until someone logs in. |
| Sheets |   |   |   |
| Compatibility | 51 items: how each system works, severity, fix, what is left |   |   |
| Options | Every number on Timothy's list, with a decision, cost and date |   |   |
| Night setup | Key, sound, label and delay settings to build |   |   |
| Alarm load | Night alarm count against guide values, before and after |   |   |
| Workload | Minutes of work per hour, and on a switching night |   |   |
| Screens | Text height, brightness and screen positions |   |   |
| Schedule and checks | Dates to October 5, the go / no-go list, when two people are needed |   |   |
| Assumptions | Open points for MPUB |   |   |
| 10-min counts, Alarm data | The counts and the 1,667 alarms behind them |   |   |

**Sheet: Compatibility**

| GridSight and AquaView, item by item |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| How each system works today, whether they clash at one seat, and what to do. § numbers refer to ED-STD-014 Rev 3 (GridSight) and WW-HMI-02 Rev 5 (AquaView). |   |   |   |   |   |   |   |   |   |   |
| Critical: could operate the wrong thing or hide an alarm that needs action in under 5 minutes. Must be closed before the first night.   High: likely misreading or late response. Close before the first night.   Medium: slows the person down.   Low: training note. |   |   |   |   |   |   |   |   |   |   |
| No. | Item | GridSight (electric) | AquaView (water) | Severity today | What can go wrong | Evidence | Option | What to set or do | What is left afterward | Severity after |
| Status colors and symbols |   |   |   |   |   |   |   |   |   |   |
| 1 | Red and green on equipment | Red = closed, energized. Green = open. (§2) | Green = running or open. Red = stopped or closed. (§2) | Critical | The same color means opposite things. A stopped pump reads as on, or a lost supply reads as live. | Seen in trial, 00:40: stopped pump BP-703 read as "on" for about 10 s. | A2 | Replace the AquaView library with the grayscale one. Do not use A1: it moves the clash to the plant rooms, tablets and pump panels. | None on screen. Pump panels stay green for running, which no longer clashes with any screen. | Low |
| 2 | State readable without color | Solid or hollow as well as color. (§2) | Color only. Symbol shape does not change. (§2) | High | About 1 man in 12 has some red-green color deficiency. On AquaView such a person has nothing else to go by. | From the standards. | A2 | Solid with RUN / OPEN, hollow with OFF / CLSD. State text 11 px cap height or larger. | None. | Low |
| 3 | The words OPEN and CLOSED | Open breaker = no power flows. Shown hollow. (§2) | Open valve = water flows. After A2, shown solid. (§2) | Medium | An open breaker stops the flow; an open valve lets it through. After A2, solid means live or flowing on both, but the words stay opposite. | From the standards and the A2 note. | No option | Cover in training: "solid = live or flowing" on both systems. Say breaker or valve with the word on the radio. | Stays as a training point. | Medium |
| 4 | Magenta | Clearance tag. Must not be operated. (§2) | Communication failure, last value held. (§2) | High | A bad signal looks like a safety tag, or a safety tag gets read as a bad signal. | From the standards. | A2 | Communication failure becomes hatched with "?". Magenta is then used only for tags. | None. | Low |
| 5 | Gray | Telemetry failed, with "?": state unknown. Line: de-energized. (§2) | Out of service. Operator can disregard. (§2) | High | A habit of disregarding gray on water can carry over to a failed electric point whose real state is unknown. | From the standards. | A2 | Out of service becomes a dashed outline with text. | None. | Low |
| 6 | Blue | State typed in by hand, with "M". (§2) | Water in pipes and tanks. (§2) | Low | Little chance of a mix-up: one is a small symbol, the other is a pipe or tank. | From the standards. | A2 | No separate action. | None. | Low |
| 7 | Flashing symbol | State changed, not acknowledged. Stops on acknowledge. (§2) | Equipment is moving, not yet proven. (§2) | Medium | A starting pump looks like an unacknowledged trip. Acknowledging does not stop it. | From the standards. | A2 | Text STARTING / STOPPING, no flash. | None. | Low |
| 8 | Manual markers: M and H | Blue "M": the value was typed in. (§2) | Yellow "H": equipment is in HAND, out of automatic. (§2) | Low | Different letters and meanings. H is the one that needs action. | From the standards. | A2 | Confirm with Delta Vista that the H marker stays in the new library. | Training point. | Low |
| 9 | The word HOLD | Clearance tag. Do not operate. (§2) | PID loop output held at last value. (§8) | High | A safety word on one side is a routine control state on the other. | From the standards. | No option | Rule: HOLD is said only for a clearance tag; the water state is called "loop held". Ask Delta Vista if the label can change with A2. | Screen label may stay. Training and radio rule. | Medium |
| 10 | LOCAL / REMOTE | Text. LOCAL blocks control from the desk. (§2) | Text. LOCAL blocks control from the screen. (§2) | Match |   | From the standards. |   |   |   | Match |
| 11 | Screen colors against field panels | Panels: red closed, green open. Same as the screen. (site notes) | Panels: green running, red stopped. Same as the screen. (§2) | Match | No clash today. A1 would create one: screens would then say red = running while the pump panel lights say green. | Site notes; AquaView §2. | Not A1 | A2 takes status color off the water screens, so it agrees with either panel. | None. | Match |
| Operating equipment |   |   |   |   |   |   |   |   |   |   |
| 12 | Opening a control window | Left click. (§3) | Left click. (§3) | Match |   | From the standards. |   |   |   | Match |
| 13 | Steps to operate | Select, check-back, then EXECUTE. 20 s limit. (§3) | START, STOP, OPEN, CLOSE act on the first click. (§3) | Critical | A dispatcher used to a second step can start or stop a pump with what was meant as a selection. | From the standards. | A3 | Confirm window on all four actions. | None for these four actions. Setpoints are item 17. | Low |
| 14 | Button positions | EXECUTE lower left, CANCEL lower right. (§3, Fig. 1) | CANCEL lower left, START lower right. (§3, Fig. 1) | Critical | Reaching for CANCEL by habit on water lands on START. | From both figures. | A3 | CONFIRM lower left, CANCEL lower right, as quoted. That matches GridSight. | The first window keeps its layout. A slip there now only opens the confirm window. | Low |
| 15 | Button colors | Buttons are gray. (Fig. 1) | START green, STOP red. (Fig. 1) | Medium | Green START next to a system where green means open and dead. | From both figures. | A2 | Ask Delta Vista to include the faceplate buttons in A2. | To be confirmed with Delta Vista. | Low |
| 16 | Mouse wheel | Zooms. (§4) | Over an active setpoint box, steps the value. Sent on the next click anywhere. (§3, §4) | Critical | A try at zooming changes a pressure or speed setpoint, and the next click sends it. Nothing on screen asks first. | From the standards. | A6 | Wheel off on setpoint boxes. | None. | Low |
| 17 | Setpoint entry | No typed setpoints described. | Sent on Enter or on clicking anywhere else. (§3) | High | A half-typed value goes out when the phone or a breaker pulls the person away. A3 does not cover setpoints. | From the standards and the A3 wording. | No option | Rule: type, read it, press Enter, read it back. Ask Delta Vista what it takes to add setpoints to A3. | Training rule until a fix is priced. | Medium |
| 18 | F10 | Executes the armed control. (§3, §4) | Acknowledges all alarms at every site. (§4) | Critical | F10 with the pointer on water wipes the water alarms unseen, and the breaker does not operate. A water operator acknowledging with F10 could execute an armed breaker. | Site notes: dispatchers press F10 without looking. | A4 + C3 | AquaView F10 off. Acknowledge All moves to F2. G3 is not possible, so AquaView has to move. | None. | Low |
| 19 | F5 | Acknowledges the selected alarm. (§4) | Refreshes the screen. (§4) | High | The person believes an alarm was acknowledged when it was not. | Seen in trial, 01:25. | A4 | AquaView F5 off. Use it for single-alarm acknowledge if AquaView has that function. | None. | Low |
| 20 | F4, F7, F8, F9 | Silence, alarm list, clear selection, tag window. (§4) | Close faceplate, trends, previous screen, print. (§4) | Medium | Wrong screen opens, horn keeps sounding, or a tag window does not open when expected. | From the standards. | A4 | Turn off or move, per the key table on the Night setup sheet. | None. | Low |
| 21 | F12 | Home display. (§4) | Overview. (§4) | Match |   | From the standards. |   | Leave as is. |   | Match |
| 22 | Right click | Tag and information menu. (§4) | Acknowledges the alarm on that object. (§4) | High | Looking for information silently acknowledges an alarm. | From the standards. | A5 | Set to open the information window. | None. | Low |
| 23 | Shared keyboard and mouse | Takes F10 whenever it has focus. (§3) | Takes keys whenever the pointer is over it. (site notes) | Critical | Where a key goes depends on where the mouse was left. No other sign tells the person which system will act. | Trial setup; console drawing item 4. | C3 | One color-marked keyboard and mouse per system: electric in front of M2, water in front of M3. | Picking up the wrong set. With A4 in, the keys that matter do nothing on the wrong side. | Low |
| Alarms |   |   |   |   |   |   |   |   |   |   |
| 24 | Alarm numbers | 1 is the most urgent. (§5) | 4 is the most urgent. (§5) | Critical | A water "1" is a note for the shift report. A water "4" needs action in under 5 minutes. | Seen in trial, 02:10, together with item 26. | A8 | Label 4 as P1, 3 as P2, 2 as P3. Level 1 to log only. | Stored level numbers and reports keep the old numbers. | Low |
| 25 | Response times | Under 5 min, within 15 min, before end of shift. (§5) | Under 5 min, within 15 min, before end of shift. (§5) | Match | The same three time bands on both. This is why relabeling works. | From the standards. |   |   |   | Match |
| 26 | Alarm sounds | Fast warble = P1. Single chime = P3. (§5) | Fast warble = level 1, the lowest. Single chime = level 4, the highest. (§5) | Critical | The sound for "run" on one side is the sound for "note it later" on the other, and the other way round. | Seen in trial, 02:10: warble sent the dispatcher to look for a P1. It was a pump run time alarm. | A7 | Water takes the GridSight pattern for the same urgency, at a lower pitch. G4 is not needed. | None. | Low |
| 27 | Levels 3 and 2 sound alike | P2 three beeps, P3 one chime. (§5) | Both are three beeps. (§5) | Medium | The person cannot tell a 15-minute water alarm from an end-of-shift one by ear. | From the standards. | A7 | Level 3 three beeps, level 2 single chime. | None. | Low |
| 28 | One speaker for both | Desk speaker. (drawing item 5) | Same speaker. (drawing item 5) | High | The sound does not say which system to look at. | Trial setup; seen at 02:10. | C4 | Electric on the left, water on the right. | None. | Low |
| 29 | Row colors | P1 red, P2 yellow, P3 white. (§5) | 4 red, 3 orange, 2 yellow, 1 white. (§5) | Medium | Yellow is a 15-minute alarm on electric and an end-of-shift alarm on water. Red agrees. | From the standards. | No option | Read the P label, not the color. Ask Timothy if row colors can be set; no option covers it. | Stays unless row colors can be changed. | Medium |
| 30 | Lowest level | Log only. Not listed, no sound, no acknowledge. (§5) | Listed, sounds, needs acknowledge. (§5) | Medium | Interrupts for items that only need to go on the shift report. 101 of them in the 28 nights. | Alarm data sheet. | A8 | Level 1 to log only. Run the pump run time list from the log at end of shift. | None. | Low |
| 31 | Order of the list | Newest at the top. (§5) | Newest at the bottom. (§5) | Medium | The person looks at the top row and reads the oldest alarm. | From the standards; both banner figures. | A9 | Newest at top. Check that the banner follows. | None. | Low |
| 32 | Unacknowledged mark | Row flashes. (§5) | Asterisk, row stays solid. (§5) | Medium | On water a new alarm is easy to miss by eye. | From the standards. | No option | Point out in training. The sound and the banner carry it. | Stays. | Low |
| 33 | How alarms are acknowledged | One at a time, or a selected page. (§5) | By object (right click), or all sites at once (F10). (§4) | High | Acknowledge All also clears alarms nobody has read. About 1 time in 10 on an ordinary night, another water alarm was waiting when one was acknowledged. | April data. | A4 + A5 | Acknowledge All on F2, by itself. Rule: open the list, read it, then F2. Look for a single-alarm function on the test server. | Acknowledge All remains the only listed method once right click is changed. | Medium |
| 34 | Silencing | F4 silences without acknowledging. (§4) | No silence function listed. Critical repeats every 30 s. (§4, §5) | Low | Water can be quieted only by acknowledging. | From the standards. | No option | None needed at the April alarm rate. | Stays. | Low |
| 35 | Last three alarms in the banner | On every display. (§5) | On every screen. (§5) | Match | New alarms from both systems show on the two center screens. | From the standards. |   |   |   | Match |
| 36 | Two separate alarm lists | Own list. (§5) | Own list. (§5) | Medium | The person has to check two lists and rank them mentally. | From the standards. | Accept | C1 costs \$64,000 and takes 26 weeks. With matching labels, sounds and order, two lists are workable. | Two lists remain. | Low |
| 37 | One event, alarms on both | Feeder F0704 feeds the North plant, F0505 BPS-07, F0206 LS-14. (Fig. 2 note) | Utility power fail at the plant or station. (§2) | Medium | Both systems alarm at once from one cause. On April 18 F0704 tripped at 01:07:12 and the North plant lost power at 01:07:15. | April data. | No option | Post a card at the desk with the three feeders and what they supply. | Stays. The card and training cover it. | Low |
| 38 | Repeating false alarms | SUB 04 radio: 125 night alarms, 124 cleared in 45 s or less. | LS-14 wet well: 366 night alarms, all cleared in 70 s or less. | High | 29% of all night alarms. People stop looking ("we just ack it"). | Site notes; Alarm load sheet. | A14 + G7 | LS-14 on-delay 90 s. SUB 04 RTU COMM FAIL delay 60 s. Leave HI-HI with no delay. | Have the field look at the LS-14 level control and the SUB 04 radio. The delays hide the symptom only. | Low |
| Time, units, text and names |   |   |   |   |   |   |   |   |   |   |
| 39 | Clock | UTC, 24-hour. (§6) | Local, 12-hour. (§6) | High | The same minute reads 06:12 on one screen and 1:12 AM on the other. Five hours apart now, six from November 1. | Both screens captured 04/23/2026, same moment. | G2 + A12 | 24-hour local on both. | GridSight logs and exports stay in UTC. | Low |
| 40 | Date format | 2026-04-23. (§6) | 04/23/2026. (§6) | Low | Neither can be misread for the other. | From the standards. | No option | None. | Stays. | Low |
| 41 | Units | MW, MVAR, kV, A. (§6) | MGD, psi, ft, mg/L. Pump current in A. (§6, Fig. 2) | Match | No shared unit with a different meaning. | From the standards. |   |   |   | Match |
| 42 | Trends | Left to right, newest at right. (§6) | Left to right, newest at right. (§6) | Match |   | From the standards. |   |   |   | Match |
| 43 | "Station 7" on the radio | SUB 07 North. (§8) | BPS-07. (§8) | High | A crew or the operator acts on the wrong station. | From the standards. | G6 + A13 | E- and W- ahead of names in lists and banners. Radio rule: say "Sub 7" or "Booster 7", never "Station 7". | One-lines and process screens do not get the prefix. The radio rule carries it. | Low |
| 44 | LS, BP, PS, TS | Line switch, bypass switch, pole-top switch, transfer switch. (§8) | Lift station, booster pump, pressure switch, temperature switch. (§8) | Medium | The April 22 order operated LS 0512 and LS 0514. The same night LS-13 and LS-14 were alarming on water. | Alarm exports. | G6 + A13 | Same prefixes. Say the full words on the radio. | Screens keep the short names. | Low |
| 45 | OOS | Out of step. (§8) | Out of service. (§8) | Low | Different meanings, rarely seen together. | From the standards. | No option | Training list. | Stays. | Low |
| Console and session |   |   |   |   |   |   |   |   |   |   |
| 46 | Text size at the new console | 12 px labels at 780 mm read 12.3 arcmin as drawn. (§6, drawing) | 11 px labels at 720 mm read 12.2 arcmin as drawn. (§6, drawing) | High | As drawn, text falls below the 16 arcmin minimum and is about 30% smaller than at today's desks. | Screens sheet. | C2 | 27 in 1920 x 1080 monitors. No charge if the supplier hears before 06/30/2026. Keep the AquaView process screen at 720 mm. | Smallest water label is 16.3 arcmin, just over the minimum. | Low |
| 47 | Wall map text | 20 px live values read 14.0 arcmin at 3,100 mm. (§6) | Tank levels 28 px, site names 24 px. Both pass. (§6) | Medium | Live values on the electric wall map are too small from the seat. | Screens sheet. | G8 | Live values to 28 px. | None. | Low |
| 48 | Background and brightness | Black. 5 to 7 cd/m2. (§2, site notes) | Light gray. 96 to 112 cd/m2. (§2, site notes) | High | Water is up to 22 times brighter than the electric screen next to it. Eyes adapted to one read the other poorly, and the glare lasts all night. | Measured Thursday 23:30. | A10 | Night theme at this console only. | About 3.6 to 1. Check that A2's dark symbols stand out on the dark gray. | Low |
| 49 | Idle log-out | None. (§7) | 15 minutes, then the log-in page. (§7) | Critical | A 41-minute switching block outlasts it. The water screens and alarm list are gone until someone logs in. | Seen in trial, 03:05. | A11 | 720 minutes at this console. View-only would still need a log-in before a pump could be stopped. | None. MPUB to confirm the room is secured. | Low |
| 50 | Screen positions | One-line on M1, 67 degrees left. (drawing) | Process screen on M3, 23 degrees right. (drawing) | Medium | A switching order would be worked with the head turned 67 degrees for up to 41 minutes, with the keyboard in front of M2. | Console drawing; site notes. | C5 | Swap M1 and M2. One-line on M2, electric alarm list on M1. | Both alarm lists are to the side. The banners on M2 and M3 cover new alarms. | Low |
| 51 | Screen format | 1920 x 1080, one per monitor. (§6) | 1920 x 1080, one per monitor. (§6) | Match | The same on both. This is why C2 fits. | From the standards. |   |   |   | Match |

**Sheet: Options**

| Timothy's options: what to do with each one |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Prices, hours and lead times are from the change list of 05/06/2026. Orders go in May 27, the day after the board vote. |   |   |   |   |   |   |   |   |   |   |
| Order date |   | 2026-05-27 |   |   |   |   |   |   |   |   |
| No. | System | Change | Can it be done? | Decision | Price, USD | In-house hours | Lead, weeks | Earliest finish | Why, and what to set | Fixes items |
| G1 | GridSight | Device state colors and fill | Not in this version | No | 38000 | 0 | n/a |   | Not available before second quarter 2027, and over budget. |   |
| G2 | GridSight | Show local time on displays | Yes | Do | 0 | 1 | 1 | 2026-06-03 | Both systems on 24-hour local time. | 39 |
| G3 | GridSight | Reassign function keys or mouse buttons | No | No | n/a | n/a | n/a |   | Not offered. AquaView keys move instead (A4). |   |
| G4 | GridSight | Alarm sounds | Yes | Not needed | 0 | 3 | 1 |   | Electric sounds stay as they are. Water is changed to match (A7). |   |
| G5 | GridSight | Client scaling 100 / 125 / 150 % | Yes | Not needed | 0 | 1 | 1 |   | Leave at 100 %. C2 fixes both systems; this fixes only GridSight, and AquaView text stays too small. |   |
| G6 | GridSight | Put "E-" ahead of station and device names in lists and banner | Yes | Do | 0 | 6 | 1 | 2026-06-03 | Pairs with A13. | 43, 44 |
| G7 | GridSight | On-delay or deadband on an alarm point | Yes | Do | 0 | 2 | 1 | 2026-06-03 | One point: SUB 04 RTU COMM FAIL, 60 s. 2 hours. | 38 |
| G8 | GridSight | Wall map text size | Yes | Do | 0 | 4 | 1 | 2026-06-03 | Live values to 28 px. Station names can stay at 24 px. | 47 |
| A1 | AquaView | Swap red and green in the present object library | Yes | No | 0 | 60 | 4 |   | Free, but it makes the plant room screens and tablets contradict the pump panel lights. State would still rest on color alone. |   |
| A2 | AquaView | Replace the object library with the vendor grayscale library | Yes | Buy | 11800 | 40 | 10 | 2026-08-05 | Removes the red/green clash without reversing anything. Order first: it sets the date. | 1, 2, 4, 5, 6, 7, 8, 15 |
| A3 | AquaView | Confirm step on START / STOP / OPEN / CLOSE | Yes | Buy | 3600 | 8 | 6 | 2026-07-08 | Stops one-click pump starts and puts the buttons where GridSight has them. | 13, 14 |
| A4 | AquaView | Reassign function keys | Yes | Do | 0 | 4 | 1 | 2026-06-03 | See key table on Night setup. Set it the same on the water operations desk so habits match. | 18, 19, 20, 33 |
| A5 | AquaView | Right-click action | Yes | Do | 0 | 1 | 1 | 2026-06-03 | Opens the information window. Same setting on the water operations desk. | 22, 33 |
| A6 | AquaView | Turn off mouse wheel on setpoint boxes | Yes | Do | 0 | 2 | 1 | 2026-06-03 | Wheel off on every setpoint box. | 16 |
| A7 | AquaView | Alarm sounds | Yes | Do | 0 | 3 | 1 | 2026-06-03 | See sound table on Night setup. | 26, 27 |
| A8 | AquaView | Alarm level label | Yes | Do | 0 | 4 | 1 | 2026-06-03 | 4 = P1, 3 = P2, 2 = P3, 1 = log only. | 24, 30 |
| A9 | AquaView | Newest alarm at top of list | Yes | Do | 0 | 1 | 1 | 2026-06-03 | Newest at top. | 31 |
| A10 | AquaView | Night theme | Yes | Do | 0 | 6 | 1 | 2026-06-03 | This console only. | 48 |
| A11 | AquaView | Idle time-out | Yes | Do | 0 | 1 | 1 | 2026-06-03 | 720 minutes, this console only. | 49 |
| A12 | AquaView | 24-hour clock | Yes | Do | 0 | 1 | 1 | 2026-06-03 | Pairs with G2. | 39 |
| A13 | AquaView | Put "W-" ahead of site and tag names in lists and banner | Yes | Do | 0 | 12 | 2 | 2026-06-10 | Pairs with G6. | 43, 44 |
| A14 | AquaView | On-delay or deadband on an alarm point | Yes | Do | 0 | 1 | 1 | 2026-06-03 | One point: LS-14 wet well HI, 90 s. 1 hour. | 38 |
| A15 | AquaView | Text size on screens | Yes | No | 19500 | 30 | 16 |   | Over budget with A2 (\$31,300 together). C2 fixes the text size at no charge. |   |
| C1 | Both | Single combined alarm window over both systems | Yes | No | 64000 | 80 | 26 |   | Over budget, and 26 weeks runs to late November. |   |
| C2 | Console | 27 in 1920 x 1080 monitors in place of 27 in 2560 x 1440 | Yes | Do | 0 | 0 | 0 | 2026-05-27 | Tell the supplier before 06/30/2026. No price change. | 46 |
| C3 | Console | Separate keyboard and mouse for each system in place of the software switch | Yes | Buy | 420 | 2 | 2 | 2026-06-10 | One color-marked set per system. | 18, 23 |
| C4 | Console | Separate alarm speaker for each system, left and right | Yes | Buy | 260 | 1 | 2 | 2026-06-10 | Electric left, water right. | 28 |
| C5 | Console | Change which screen goes on which monitor | Yes | Do | 0 | 1 | 0 | 2026-05-27 | Swap M1 and M2. Everything else as drawn. | 50 |
| What it adds up to |   |   |   |   |   |   |   |   |   |   |
| Purchases (decision = Buy) |   |   |   |   | 16080 |   |   |   |   |   |
| Set aside for changes |   |   |   |   | 25000 |   |   |   |   |   |
| Left over |   |   |   |   | 8920 |   |   |   |   |   |
| MPUB staff hours, all changes (not charged to the project) |   |   |   |   | 101 |   |   |   |   |   |
| Last delivery |   |   |   |   | 2026-08-05 |   |   |   |   |   |
| Packages compared |   |   |   |   |   |   |   |   |   |   |
| Package |   |   |   |   | Price, USD | Fits \$25,000? |   | Ready by Oct 5? | What you get |   |
| Free changes only, no A1 |   |   |   |   | 0 | Yes |   | Yes | Red and green still clash and one click still starts a pump. Not enough for one person. |   |
| Free changes plus A1 (swap red and green) |   |   |   |   | 0 | Yes |   | Yes | Moves the color clash to the plant rooms and tablets. One click still starts a pump. Not recommended. |   |
| Recommended: A2, A3, C3, C4 and the free changes |   |   |   |   | 16080 | Yes |   | Yes | All nine critical clashes closed. |   |
| Recommended plus A15 (larger AquaView text) |   |   |   |   | 35580 | No |   | No room for training | Text gain already comes free with C2. |   |
| Recommended plus C1 (one alarm window) |   |   |   |   | 80080 | No |   | No | Best alarm handling, but late and far over budget. |   |

**Sheet: Night setup**

| Settings for Timothy to build |   |   |   |   |
|---|---|---|---|---|
| Exact settings behind each option. Build on the test server first. |   |   |   |   |
| Function keys (A4) |   |   |   |   |
| Key | GridSight (fixed) | AquaView today | AquaView, new | Option |
| F2 | Not used | Not used | Acknowledge all alarms. Moved from F10. | A4 |
| F3 | Not used | Not used | Trends. Moved from F7. | A4 |
| F4 | Silence horn | Close faceplate | Off. Use CANCEL. | A4 |
| F5 | Acknowledge selected alarm | Refresh screen | Off, or acknowledge selected alarm if AquaView can do it. Never Acknowledge All. | A4 |
| F6 | Not used | Not used | Previous screen. Moved from F8. | A4 |
| F7 | Open alarm list | Trends | Off, or open alarm list if AquaView can do it. | A4 |
| F8 | Clear device selection | Previous screen | Off | A4 |
| F9 | Open tag window | Print screen | Off | A4 |
| F10 | Execute armed control | Acknowledge all, every site | Off. Nothing goes on this key, ever. | A4 |
| F12 | Home display | Overview | No change |   |
| Mouse |   |   |   |   |
| Input | GridSight (fixed) | AquaView today | AquaView, new | Option |
| Left click | Open control window | Open faceplate | No change | A3 adds the confirm step |
| Right click | Tag and information menu | Acknowledge | Open information window | A5 |
| Wheel over a setpoint box | Zoom | Step the value | Off | A6 |
| Alarm labels and sounds (A7, A8) |   |   |   |   |
| Urgency | GridSight (no change) | AquaView today | AquaView, new | Option |
| P1, under 5 min | Priority 1. Fast two-tone warble 800/1000 Hz, repeats until silenced | Level 4. Single chime, 600 Hz, every 30 s | Label P1. Fast two-tone warble, 500/630 Hz, keeps repeating until acknowledged | A8, A7 |
| P2, within 15 min | Priority 2. Three beeps, 1000 Hz, once | Level 3. Three beeps, 1000 Hz, once | Label P2. Three beeps, 630 Hz, once | A8, A7 |
| P3, before end of shift | Priority 3. Single chime, 600 Hz, once | Level 2. Three beeps, 1000 Hz, once | Label P3. Single chime, 400 Hz, once | A8, A7 |
| Log only | Priority 4. No list, no sound | Level 1. Warble 2 s, needs acknowledge | Log only. Print from the log for the shift report. | A8 |
| Delays |   |   |   |   |
| Point | System | Today | New | Option |
| LS-14 wet well level HI | AquaView | 0 s, 0.1 ft deadband | 90 s. April maximum was 70 s. No delay on HI-HI. | A14 |
| SUB 04 RTU COMM FAIL | GridSight | No delay tried | 60 s. April repeats were 45 s or less. | G7 |
| Display and session |   |   |   |   |
| Setting | GridSight | AquaView today | AquaView, new | Option |
| Clock on screen | Change to 24-hour local | 12-hour local | 24-hour local | G2, A12 |
| Names in lists and banner | Add E-, as in E-SUB07 | LS-14 | Add W-, as in W-LS-14 | G6, A13 |
| Alarm list order | Newest at top (no change) | Newest at bottom | Newest at top | A9 |
| Background | Black (no change) | Light gray | Night theme, this console only | A10 |
| Idle time-out | None (no change) | 15 min | 720 min, this console only | A11 |
| Wall map live values | 28 px |   |   | G8 |
| Client scaling | Leave at 100 % | None | None | G5 not used |
| Reach: Timothy's list says only A4, A5, A10 and A11 can be set per station. Expect A2, A3, A6, A7, A8, A9, A12 and A13 to show on every AquaView client. Set A4 and A5 the same on the water operations desk, so the six people who rotate do not need two sets of habits. Pedro has to agree, and day … |   |   |   |   |

**Sheet: Alarm load**

| Can one person handle the night alarms? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 28 nights, 22:00 to 06:00, both systems. The yellow cells can be changed; the counts follow. |   |   |   |   |   |   |   |   |   |   |
| Settings tested |   |   |   |   |   |   |   |   |   |   |
| Change | Option | Setting |   |   |   |   |   |   |   |   |
| LS-14 wet well HI: ignore if it clears within, seconds | A14 | 90 |   |   |   |   |   |   |   |   |
| SUB 04 RTU COMM FAIL: ignore if it clears within, seconds | G7 | 60 |   |   |   |   |   |   |   |   |
| Water level 1 to log only (Yes / No) | A8 | Yes |   |   |   |   |   |   |   |   |
| Result |   |   |   |   |   |   |   |   |   |   |
| Measure | Guide value | Ordinary nights, April | Ordinary nights, after fixes | Storm nights, April | Storm nights, after fixes | All nights, April | All nights, after fixes |   |   |   |
| Nights |   | 26 | 26 | 2 | 2 | 28 | 28 |   |   |   |
| Alarms per night, average |   | 47.0769 | 26.3077 | 221.5 | 196 | 59.5357 | 38.4286 |   |   |   |
| Alarms per 10 minutes, average | 1 is fine, 2 is the most one person can keep up with | 0.9808 | 0.5481 | 4.6146 | 4.0833 | 1.2403 | 0.8006 |   |   |   |
| Busiest 10 minutes | 10 or fewer | 8 | 4 | 25 | 25 | 25 | 25 |   |   |   |
| Share of 10-minute slots with more than 2 |   | 0.0929 | 0.0192 | 0.3646 | 0.25 | 0.1124 | 0.0357 |   |   |   |
| 10-minute slots with more than 10 (flood) | 0 | 0 | 0 | 19 | 19 | 19 | 19 |   |   |   |
| Guide values: ISA-18.2 and EEMUA 191, alarm rates for one operator position. A storm night is any night with a 10-minute slot above 10. |   |   |   |   |   |   |   |   |   |   |
| The text below describes the settings as delivered: 90 s, 60 s, Yes. |   |   |   |   |   |   |   |   |   |   |
| What it means |   |   |   |   |   |   |   |   |   |   |
| Ordinary nights: yes. With both desks at one seat the April load was about 1 alarm per 10 minutes, right at the guide value. With the three fixes it is about half that, and never more than 4 in any slot. |   |   |   |   |   |   |   |   |   |   |
| Storm nights: no. On April 9 and April 17 alarms came at up to 20 and 25 per 10 minutes. The fixes barely change that, because these are real alarms on both systems at once. Two people are needed. |   |   |   |   |   |   |   |   |   |   |
| Calling in help when it starts is too late. On April 9 a call at the sixth alarm in 10 minutes (23:23) would have brought the on-call supervisor in after 36 to 58 more alarms. On April 17 it would have been 56 to 84. |   |   |   |   |   |   |   |   |   |   |
| A call-in trigger of 6 alarms in any 10 minutes would not have gone off on any ordinary April night after the fixes. The most was 5. |   |   |   |   |   |   |   |   |   |   |
| Two points made 29% of the night alarms. LS-14 cleared itself within 70 seconds every time (366 alarms). SUB 04 communications cleared within 45 seconds 124 times out of 125. LS-14 had no HI-HI alarm all month, day or night. |   |   |   |   |   |   |   |   |   |   |
| Urgent alarms on ordinary nights: 14 P1 alarms in 26 nights, 6 electric and 8 water, never two within an hour and a half of each other. |   |   |   |   |   |   |   |   |   |   |
| April is one month. It does not cover the summer and fall storm season. |   |   |   |   |   |   |   |   |   |   |
| Night by night |   |   |   |   |   |   |   |   |   |   |
|   | April as recorded |   |   |   |   | After fixes |   |   |   |   |
| Night of | Electric | Water | Both | Busiest 10 min | Slots over 2 | Both | Busiest 10 min | Slots over 2 | Slots over 10, April | Night type |
| 2026-04-01 | 15 | 18 | 33 | 2 | 0 | 26 | 2 | 0 | 0 | Ordinary |
| 2026-04-02 | 14 | 41 | 55 | 4 | 6 | 30 | 3 | 2 | 0 | Ordinary |
| 2026-04-03 | 11 | 43 | 54 | 6 | 6 | 22 | 3 | 1 | 0 | Ordinary |
| 2026-04-04 | 17 | 32 | 49 | 6 | 3 | 23 | 2 | 0 | 0 | Ordinary |
| 2026-04-05 | 11 | 17 | 28 | 2 | 0 | 24 | 2 | 0 | 0 | Ordinary |
| 2026-04-06 | 10 | 38 | 48 | 6 | 5 | 29 | 3 | 1 | 0 | Ordinary |
| 2026-04-07 | 16 | 38 | 54 | 4 | 7 | 24 | 3 | 1 | 0 | Ordinary |
| 2026-04-08 | 13 | 32 | 45 | 5 | 2 | 24 | 2 | 0 | 0 | Ordinary |
| 2026-04-09 | 48 | 75 | 123 | 20 | 12 | 101 | 20 | 6 | 4 | Storm |
| 2026-04-10 | 9 | 30 | 39 | 3 | 2 | 23 | 3 | 1 | 0 | Ordinary |
| 2026-04-11 | 15 | 41 | 56 | 7 | 7 | 26 | 3 | 2 | 0 | Ordinary |
| 2026-04-12 | 15 | 32 | 47 | 6 | 5 | 30 | 4 | 1 | 0 | Ordinary |
| 2026-04-13 | 19 | 34 | 53 | 7 | 6 | 32 | 3 | 1 | 0 | Ordinary |
| 2026-04-14 | 7 | 19 | 26 | 4 | 1 | 22 | 3 | 1 | 0 | Ordinary |
| 2026-04-15 | 12 | 39 | 51 | 4 | 7 | 22 | 4 | 1 | 0 | Ordinary |
| 2026-04-16 | 18 | 24 | 42 | 3 | 3 | 33 | 3 | 2 | 0 | Ordinary |
| 2026-04-17 | 145 | 175 | 320 | 25 | 23 | 291 | 25 | 18 | 15 | Storm |
| 2026-04-18 | 13 | 18 | 31 | 3 | 3 | 25 | 3 | 1 | 0 | Ordinary |
| 2026-04-19 | 14 | 32 | 46 | 5 | 5 | 27 | 3 | 1 | 0 | Ordinary |
| 2026-04-20 | 15 | 41 | 56 | 6 | 6 | 23 | 2 | 0 | 0 | Ordinary |
| 2026-04-21 | 11 | 42 | 53 | 5 | 5 | 24 | 2 | 0 | 0 | Ordinary |
| 2026-04-22 | 11 | 43 | 54 | 8 | 4 | 21 | 2 | 0 | 0 | Ordinary |
| 2026-04-23 | 18 | 39 | 57 | 7 | 5 | 30 | 2 | 0 | 0 | Ordinary |
| 2026-04-24 | 12 | 32 | 44 | 7 | 4 | 27 | 4 | 1 | 0 | Ordinary |
| 2026-04-25 | 14 | 34 | 48 | 6 | 5 | 32 | 3 | 1 | 0 | Ordinary |
| 2026-04-26 | 14 | 51 | 65 | 8 | 9 | 36 | 3 | 2 | 0 | Ordinary |
| 2026-04-27 | 16 | 28 | 44 | 4 | 4 | 27 | 4 | 3 | 0 | Ordinary |
| 2026-04-28 | 11 | 35 | 46 | 5 | 6 | 22 | 3 | 1 | 0 | Ordinary |
| Total | 544 | 1123 | 1667 |   | 151 | 1076 |   | 48 | 19 |   |
| Where the night alarms come from |   |   |   |   |   |   |   |   |   |   |
| Point or group | Count | Share of all | Longest, s | Cleared by itself within the delay |   |   |   |   |   |   |
| LS-14 wet well HI | 366 | 0.2196 | 70 | 366 |   |   |   |   |   |   |

… (4 more rows in the original file)

(1 chart on this sheet)

**Sheet: Workload**

| Is there enough time in the night for one person? |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Task times are Liam's, April 22 and 23. Alarm handling is an assumption: 1 minute each. Change the yellow cell to test it. |   |   |   |   |   |   |   |   |   |
| Minutes to handle one alarm (assumed) | 1 |   |   |   |   |   |   |   |   |
| Routine work by hour, minutes |   |   |   |   |   |   |   |   |   |
| Task | Night total | 22:00 | 23:00 | 00:00 | 01:00 | 02:00 | 03:00 | 04:00 | 05:00 |
| Electric hourly load and voltage check | 32 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Water tank level and pressure round | 40 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Chlorine residual check, every 2 h | 12 | 3 | 0 | 3 | 0 | 3 | 0 | 3 | 0 |
| Midnight totals | 20 | 0 | 0 | 20 | 0 | 0 | 0 | 0 | 0 |
| Morning fill pump sequence, 04:45 to 05:30 | 45 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 30 |
| Electric trouble calls, 3 at 8 min, spread evenly | 24 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Water lift station trouble, 2 at 8 min, spread evenly | 16 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Alarms, ordinary nights after fixes | 26.3077 | 2.8077 | 3.1154 | 3.2308 | 4.3462 | 3.5 | 3.3077 | 3.0769 | 2.9231 |
| Total minutes | 215.308 | 19.8077 | 17.1154 | 40.2308 | 18.3462 | 20.5 | 17.3077 | 35.0769 | 46.9231 |
| Share of the time | 0.4486 | 0.3301 | 0.2853 | 0.6705 | 0.3058 | 0.3417 | 0.2885 | 0.5846 | 0.7821 |
| Over 75% of the time is marked. That is a common planning limit for one person, since it leaves little room for anything unexpected. The 05:00 hour is the tight one. Letting the 05:00 water round count as part of the fill sequence, where the operator is already watching the tanks, brings it under. |   |   |   |   |   |   |   |   |   |
| A night with a planned switching order, 23:00 to 02:00 |   |   |   |   |   |   |   |   |   |
| What has to be done in those 180 minutes | Minutes |   |   |   |   |   |   |   |   |
| Switching blocks on April 22: 35 + 28 + 41 | 104 |   |   |   |   |   |   |   |   |
| Hourly rounds, chlorine check and midnight totals | 50 |   |   |   |   |   |   |   |   |
| Trouble calls, average | 15 |   |   |   |   |   |   |   |   |
| Alarms, ordinary nights after fixes | 10.6923 |   |   |   |   |   |   |   |   |
| Total | 179.692 |   |   |   |   |   |   |   |   |
| Share of 180 minutes | 0.9983 |   |   |   |   |   |   |   |   |
| Chance that a water alarm needing action in under 5 or 15 minutes comes in during one block |   |   |   |   |   |   |   |   |   |
| Block length, minutes | April | After fixes |   |   |   |   |   |   |   |
| 28 | 0.5608 | 0.3964 |   |   |   |   |   |   |   |
| 35 | 0.6386 | 0.4681 |   |   |   |   |   |   |   |
| 41 | 0.6951 | 0.5261 |   |   |   |   |   |   |   |
| Counted from the 26 ordinary nights: a block of that length is moved through 23:00 to 02:00 one minute at a time, and the share of positions holding at least one P1 or P2 water alarm is taken. |   |   |   |   |   |   |   |   |   |
| What it means |   |   |   |   |   |   |   |   |   |
| An ordinary night fits. One person is busy a little under half the time. |   |   |   |   |   |   |   |   |   |
| A switching night does not. The work fills the whole three hours, and for up to 41 minutes at a stretch the dispatcher cannot leave the radio. A critical water alarm wants a response in under 5 minutes. A second person has to be seated before the order starts. |   |   |   |   |   |   |   |   |   |
| Switching frequency needs checking. Raul says about two nights a week. The April export shows supervisory switching on one night only, April 22 (8 operations at SUB 05). The rest may have been done in the field. At two nights a week, three hours each, the second person comes to about 312 hours a … |   |   |   |   |   |   |   |   |   |
| Cheapest way to cover it: hold one of the two evening people past 22:00, or work the orders between 18:00 and 22:00 when two are already there. |   |   |   |   |   |   |   |   |   |
| There is no relief for breaks in the plan. One person cannot leave the console for 8 hours. MPUB needs to say who covers. |   |   |   |   |   |   |   |   |   |

**Sheet: Screens**

| Can the text be read, and are the screens evenly bright? |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Text height in minutes of arc (arcmin) = letter height divided by eye distance. 16 is the minimum, 20 to 22 is comfortable (ANSI/HFES 100, ISO 9241-303). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minimum, arcmin | 16 |   |   |   |   |   |   |   |   |   |   |   |   |
| Console screens |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Today's desks |   | New console as drawn, 2560 x 1440 |   |   |   | Same, with G5 at 125 % |   |   | Recommended: C2 + C5 |   |   |
| Pixel pitch, mm |   | 0.277 |   | 0.233 |   |   |   | 0.2913 |   |   | 0.311 |   |   |
| Text | Cap height, px | Eye dist., mm | arcmin | Screen | Eye dist., mm | arcmin | Reads? | Eye dist., mm | arcmin | Reads? | Screen and dist. | arcmin | Reads? |
| GridSight one-line: banner | 15 | 620 | 23.0381 | M1 | 780 | 15.4036 | No | 780 | 19.2545 | Yes | 720 | 22.2734 | Yes |
| GridSight one-line: live values | 14 | 620 | 21.5023 | M1 | 780 | 14.3767 | No | 780 | 17.9709 | Yes | 720 | 20.7886 | Yes |
| GridSight one-line: device labels | 12 | 620 | 18.4306 | M1 | 780 | 12.3229 | No | 780 | 15.4036 | No | 720 | 17.8188 | Yes |
| GridSight alarm list: rows | 15 | 620 | 23.0381 | M2 | 720 | 16.6873 | Yes | 720 | 20.859 | Yes | 780 | 20.5601 | Yes |
| AquaView process: title, live values | 15 | 620 | 23.0381 | M3 | 720 | 16.6873 | Yes | 720 | 16.6873 | Yes | 720 | 22.2734 | Yes |
| AquaView process: banner | 14 | 620 | 21.5023 | M3 | 720 | 15.5748 | No | 720 | 15.5748 | No | 720 | 20.7886 | Yes |
| AquaView process: equipment labels | 11 | 620 | 16.8947 | M3 | 720 | 12.2374 | No | 720 | 12.2374 | No | 720 | 16.3339 | Yes |
| AquaView alarm list: rows | 14 | 620 | 21.5023 | M4 | 780 | 14.3767 | No | 780 | 14.3767 | No | 780 | 19.1895 | Yes |
| AquaView has no scaling setting, so G5 leaves its labels at 12.2. C2 fixes both systems at no charge. Eleven-pixel AquaView labels pass at 720 mm (16.3) but not at 780 mm (15.1), so the process screen has to stay on M2 or M3. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wall displays, 0.630 mm pitch, 3,100 mm |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Text | Cap height, px | Pitch, mm | Eye dist., mm | arcmin | Reads? |   |   |   |   |   |   |   |   |
| GridSight map: station names | 24 | 0.63 | 3100 | 16.7672 | Yes |   |   |   |   |   |   |   |   |
| GridSight map: live values, today | 20 | 0.63 | 3100 | 13.9727 | No |   |   |   |   |   |   |   |   |
| GridSight map: live values with G8 | 28 | 0.63 | 3100 | 19.5617 | Yes |   |   |   |   |   |   |   |   |
| AquaView: tank levels | 28 | 0.63 | 3100 | 19.5617 | Yes |   |   |   |   |   |   |   |   |
| AquaView: site names | 24 | 0.63 | 3100 | 16.7672 | Yes |   |   |   |   |   |   |   |   |
| Brightness, readings of April 23, 23:30 |   |   |   |   |   | Limit: 10 to 1 between screens viewed in turn. 3 to 1 is comfortable (ISO 9241-303). |   |   |   |   |   |   |   |
| Pair |   | Brighter, cd/m2 | Darker, cd/m2 | Ratio to 1 | Within 10 to 1? |   |   |   |   |   |   |   |   |
| AquaView process / GridSight one-line |   | 112 | 5 | 22.4 | No |   |   |   |   |   |   |   |   |
| AquaView process / GridSight alarm list |   | 112 | 7 | 16 | No |   |   |   |   |   |   |   |   |
| AquaView alarm list / GridSight one-line |   | 96 | 5 | 19.2 | No |   |   |   |   |   |   |   |   |
| AquaView process / wall behind |   | 112 | 9 | 12.4444 | No |   |   |   |   |   |   |   |   |
| With A10: AquaView / GridSight one-line |   | 18 | 5 | 3.6 | Yes |   |   |   |   |   |   |   |   |
| With A10: AquaView / GridSight alarm list |   | 18 | 7 | 2.5714 | Yes |   |   |   |   |   |   |   |   |
| A10 is the 18 cd/m2 Timothy quotes for today's monitors. Take the readings again on the new monitors with both clients running. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Where each screen goes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Screen |   | As drawn |   | Recommended |   | Direction |   | Why |   |   |   |   |   |
| M1 |   | GridSight one-line |   | GridSight alarm list |   | 67 left |   | 15 px rows read 20.6 at 780 mm. New alarms also show in the banner on M2. |   |   |   |   |   |
| M2 |   | GridSight alarm list |   | GridSight one-line |   | 23 left |   | Switching is done here, with the electric keyboard in front of it. |   |   |   |   |   |
| M3 |   | AquaView process screen |   | AquaView process screen |   | 23 right |   | The only text size that needs 720 mm. |   |   |   |   |   |
| M4 |   | AquaView alarm list |   | AquaView alarm list |   | 67 right |   | New alarms also show in the banner on M3. |   |   |   |   |   |
| D1, D2 |   | Wall map, water wall |   | No change |   | 12 left and right |   | Text passes once G8 is in. |   |   |   |   |   |
| Screens at 67 degrees reach from about 46 to 88 degrees off center. They are for looking at now and then, not for steady work. The radio sits right of M4: ask the supplier to move it, or use a headset, since switching is now done at M2. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Schedule and checks**

| Does it make October 5? |   |   |   |   |
|---|---|---|---|---|
| Dates run from an order the day after the board vote. |   |   |   |   |
| Start | Done | Step | Who | Note |
| 2026-05-26 | 2026-05-26 | Board vote | Board | Nothing is ordered before this. |
| 2026-05-27 | 2026-05-27 | Order A2, A3, C3, C4. Tell the console supplier C2 and C5. | MPUB | Supplier has to hear about C2 before 06/30/2026. Vendor quotes are good through 07/31/2026. |
| 2026-05-27 | 2026-06-10 | Free changes built on the test server | Timothy | About 50 hours of the 101. Two weeks, per site notes. |
| 2026-05-27 | 2026-06-10 | Keyboards and speakers delivered (C3, C4) | Console supplier | 2 weeks |
| 2026-05-27 | 2026-07-08 | Confirm step delivered (A3) | Delta Vista | 6 weeks |
| 2026-05-27 | 2026-08-05 | Grayscale library delivered (A2) | Delta Vista | 10 weeks. This one sets the date. |
| 2026-08-05 | 2026-08-19 | Everything together on the test server | Timothy, Pedro, Raul | 2 weeks |
| 2026-08-19 | 2026-08-26 | Load to all AquaView clients. Brief plant rooms and field crews. | Timothy, Pedro | 1 week, assumed |
| 2026-08-26 | 2026-09-23 | Training, then supervised nights with two people at the new console | All six operators | 4 weeks, assumed. Console has to be installed by then. |
| 2026-09-24 | 2026-09-24 | Go / no-go check against the list below | Reggie, Raul, Pedro | Day after training ends, 11 days before start |
| 2026-10-05 | 2026-10-05 | First night with one person, 22:00 |   |   |
| Spare days | 12 | Between the end of training and October 5 |   |   |
| Order by | 2026-06-08 | Last day to order A2 and still make October 5 with the steps above |   |   |
| Checks before the first night alone |   |   |   |   |
| No. | Items | Check | Pass | If it fails |
| 1 | 1, 2 | Read state off 20 mixed electric and water symbols, at night lighting, all six operators | 20 of 20 right, each person | Do not start |
| 2 | 13, 14, 16 | Try to start, stop and change a setpoint on water by single click and by wheel | Nothing is sent without a confirm step or Enter | Do not start |
| 3 | 18, 19, 23 | Press every function key on each keyboard with the pointer on either system | Only the system in front of that keyboard responds, as in the key table | Do not start |
| 4 | 24, 26, 28 | Play each alarm sound from each side, in random order | System and urgency named right every time | Do not start |
| 5 | 49 | Leave AquaView untouched for 45 minutes | Still logged in, alarm list showing | Do not start |
| 6 | 46, 47 | Measure text height on the real monitors at the fixed distances | 16 arcmin or more on every class, including the RUN / STOPPED text in A2 | Move or resize |
| 7 | 48 | Light readings on all screens at night setting | No pair above 10 to 1. A2 symbols at least 3 to 1 against the dark gray | Adjust brightness or theme |
| 8 | 38 | Alarm count for two weeks with the delays on | Under 1 per 10 minutes on ordinary nights, no slot above 10 | Find the new repeat point |
| 9 |   | Second person named for every planned switching order and storm watch in October | Roster shown | Do not start |
| 10 |   | All six signed off on both systems | Signed by Raul and Pedro | That person does not work alone |
| When two people are needed, whatever the screens look like |   |   |   |   |
| 1. Planned switching: seated before the order starts and until it is finished. On call does not count, since the supervisor is 25 to 40 minutes out. |   |   |   |   |
| 2. Storm forecast: scheduled ahead for the night. |   |   |   |   |
| 3. Unexpected: call in at 6 alarms in any 10 minutes, or at a second P1 within 30 minutes. This is a backstop, not the plan. |   |   |   |   |

**Sheet: Assumptions**

| What was assumed, and what MPUB needs to confirm |   |   |
|---|---|---|
| No. | Point | How it was handled here |
| 1 | The "April" exports cover 28 nights, April 1 to the morning of April 29. The last night of the month is missing. | Counts are per night over 28 nights. |
| 2 | GridSight exports are in UTC. | Converted at UTC - 5 hours. Both screens captured 04/23 show the same moment as 06:12:40Z and 1:12:40 AM, which confirms it. |
| 3 | GridSight priority 4 is a journal entry with no sound and no acknowledge. | Left out of the alarm count. |
| 4 | One month of data, before storm season. | Storm nights may be more frequent than 2 in 28. Run the same count again after the first summer storms. |
| 5 | The site notes say about two switching nights a week. The April export shows supervisory switching on one night. | Two a week used for planning. MPUB to check against the switching order log. |
| 6 | The second person's pay is not in the \$25,000 or in this assessment. | About 312 hours a year for switching at two nights a week, plus storm nights. MPUB to price it. |
| 7 | No delivery date for the console is in the files. | It has to be installed by the start of training. MPUB to confirm with Brasada. |
| 8 | Whether AquaView can acknowledge one selected alarm is not documented. | Acknowledge All goes on F2 for now. Timothy to check on the test server. |
| 9 | A3 covers START, STOP, OPEN and CLOSE only. | Setpoints stay a training rule. Ask Delta Vista for a price to add them; \$8,920 is uncommitted. |
| 10 | A2 and A10 together have not been seen. | The list says they work together. Contrast of dark symbols on dark gray is on the check list. |
| 11 | A2 changes every AquaView client. | Pedro to agree before the order goes in. Plant rooms and tablets get the same screens. |
| 12 | Whether the morning fill sequence can be interrupted for an alarm is not stated. | Assumed it can. Pedro to confirm. |
| 13 | No break or relief cover is described. | Not solved here. MPUB to say who covers the console. |
| 14 | A 720-minute time-out leaves AquaView logged in all shift, as GridSight already is. | Assumed the dispatch room is locked or always staffed. |
| 15 | In-house hours assume Timothy is free in June and August. | About 101 hours in total, 48 of them tied to A2 and A3. |
| 16 | Guide values (alarm rate, text height, brightness, 75% busy) are published practice and come from outside the files. | Named on each sheet. They are guides, not legal limits. |
| Files used |   |   |
|   | ED-STD-014 Rev 3, GridSight Operator Display Standard |   |
|   | WW-HMI-02 Rev 5, AquaView style guide |   |
|   | HMI and console change options, 05/06/2026 |   |
|   | MPUB-OC-01 Rev B, console layout, 04/28/2026 |   |
|   | Site notes, April 22 and 23, 2026, job 26-0417 |   |
|   | GridSight and AquaView alarm exports, April 2026 |   |

**Sheet: 10-min counts**

| Alarms in each 10 minutes, every night in the export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Both systems together, counted from the Alarm data sheet. Orange: more than 2. Red: more than 10, an alarm flood. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| April as recorded |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night of | 22:00 | 22:10 | 22:20 | 22:30 | 22:40 | 22:50 | 23:00 | 23:10 | 23:20 | 23:30 | 23:40 | 23:50 | 00:00 | 00:10 | 00:20 |
| 2026-04-01 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 2026-04-02 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 2 | 4 | 4 | 1 |
| 2026-04-03 | 0 | 3 | 0 | 0 | 0 | 0 | 1 | 1 | 3 | 1 | 2 | 1 | 0 | 0 | 2 |
| 2026-04-04 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 6 | 1 | 1 | 1 | 0 | 1 | 0 | 0 |
| 2026-04-05 | 1 | 1 | 0 | 2 | 0 | 0 | 1 | 2 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 2026-04-06 | 0 | 1 | 1 | 0 | 2 | 1 | 1 | 2 | 0 | 1 | 0 | 1 | 2 | 6 | 0 |
| 2026-04-07 | 0 | 2 | 2 | 1 | 4 | 1 | 0 | 3 | 1 | 1 | 2 | 0 | 0 | 2 | 0 |
| 2026-04-08 | 0 | 0 | 0 | 0 | 1 | 2 | 5 | 2 | 0 | 2 | 0 | 0 | 0 | 2 | 0 |
| 2026-04-09 | 2 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 9 | 14 | 20 | 19 | 11 | 6 | 0 |
| 2026-04-10 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 2 | 0 | 2 | 2 | 2 | 1 | 1 | 1 |
| 2026-04-11 | 1 | 0 | 1 | 4 | 4 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| 2026-04-12 | 2 | 2 | 0 | 0 | 0 | 1 | 1 | 2 | 0 | 2 | 6 | 1 | 4 | 1 | 0 |
| 2026-04-13 | 2 | 2 | 0 | 0 | 1 | 1 | 0 | 3 | 0 | 0 | 0 | 1 | 0 | 4 | 0 |
| 2026-04-14 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 2 | 0 | 0 | 0 |
| 2026-04-15 | 1 | 1 | 1 | 1 | 0 | 4 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 4 |
| 2026-04-16 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 3 | 0 | 0 | 2 | 1 |
| 2026-04-17 | 1 | 1 | 0 | 1 | 1 | 6 | 3 | 4 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |
| 2026-04-18 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 2026-04-19 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 4 | 5 | 0 | 0 | 1 | 0 |
| 2026-04-20 | 2 | 2 | 0 | 0 | 1 | 1 | 3 | 1 | 2 | 0 | 0 | 3 | 2 | 1 | 1 |
| 2026-04-21 | 0 | 1 | 0 | 4 | 4 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 4 | 1 |
| 2026-04-22 | 0 | 1 | 1 | 2 | 3 | 0 | 0 | 0 | 0 | 2 | 7 | 5 | 8 | 2 | 0 |
| 2026-04-23 | 1 | 1 | 0 | 2 | 0 | 1 | 0 | 1 | 0 | 2 | 1 | 1 | 1 | 0 | 1 |
| 2026-04-24 | 0 | 1 | 0 | 0 | 0 | 0 | 5 | 2 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| 2026-04-25 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 3 | 1 | 1 | 2 | 1 |
| 2026-04-26 | 3 | 1 | 7 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 1 | 0 | 1 | 1 |
| 2026-04-27 | 1 | 0 | 1 | 1 | 0 | 1 | 3 | 0 | 2 | 2 | 1 | 4 | 1 | 2 | 0 |
| 2026-04-28 | 0 | 1 | 0 | 0 | 1 | 3 | 2 | 2 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| After the fixes: LS-14 and SUB 04 delays, water level 1 to log only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night of | 22:00 | 22:10 | 22:20 | 22:30 | 22:40 | 22:50 | 23:00 | 23:10 | 23:20 | 23:30 | 23:40 | 23:50 | 00:00 | 00:10 | 00:20 |
| 2026-04-01 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 2026-04-02 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 2026-04-03 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| 2026-04-04 | 1 | 1 | 2 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 2026-04-05 | 0 | 1 | 0 | 2 | 0 | 0 | 1 | 2 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 2026-04-06 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 2 | 0 |
| 2026-04-07 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-04-08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 2 | 0 |
| 2026-04-09 | 1 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 9 | 14 | 20 | 19 | 11 | 6 | 0 |
| 2026-04-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 2 | 1 | 1 | 0 | 1 |
| 2026-04-11 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-04-12 | 2 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 2 | 2 | 0 | 4 | 1 | 0 |
| 2026-04-13 | 2 | 1 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |
| 2026-04-14 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2026-04-15 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| 2026-04-16 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 0 |
| 2026-04-17 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-04-18 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 2026-04-19 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 2 | 0 | 0 | 1 | 0 |
| 2026-04-20 | 1 | 2 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| 2026-04-21 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-04-22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-04-23 | 0 | 1 | 0 | 2 | 0 | 1 | 0 | 1 | 0 | 2 | 0 | 1 | 1 | 0 | 0 |
| 2026-04-24 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| 2026-04-25 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 2 | 1 | 1 | 2 | 0 |
| 2026-04-26 | 2 | 1 | 3 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |

… (2 more rows and more columns in the original file)

**Sheet: Alarm data**

| Night alarms used in the count, 22:00 to 06:00, April 1 to 29, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From the two April exports. GridSight times converted from UTC to local (UTC - 5 h). GridSight priority 4 is left out: it is a log entry, not an alarm. Night = the date the shift began. |   |   |   |   |   |   |   |   |   |   |
| System | Alarm time, local | Point | Message | Own level | Urgency (P1 = most) | Cleared, local | Seconds active | Night of | 10-min slot | Counted after fixes (1/0) |
| Water | 2026-04-01 22:31 | LS-25.P1\_RT | PUMP RUN TIME EXCEEDED | 1 | P4 | 2026-04-01 22:59 | 1642 | 2026-04-01 | 4 | 0 |
| Electric | 2026-04-01 22:39 | SUB05 RTU | COMM FAIL | 3 | P3 | 2026-04-01 22:41 | 106 | 2026-04-01 | 4 | 1 |
| Water | 2026-04-01 22:48 | BPS-03.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | P2 | 2026-04-01 23:16 | 1646 | 2026-04-01 | 5 | 1 |
| Water | 2026-04-01 22:49 | EST-4.LVL | TANK LEVEL LO | 2 | P3 | 2026-04-01 23:17 | 1664 | 2026-04-01 | 5 | 1 |
| Electric | 2026-04-01 23:19 | SUB02 XFMR T2 | TOP OIL TEMP HIGH | 2 | P2 | 2026-04-02 00:38 | 4736 | 2026-04-01 | 8 | 1 |
| Water | 2026-04-02 | BPS-07.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | P2 | 2026-04-02 00:02 | 112 | 2026-04-01 | 13 | 1 |
| Electric | 2026-04-02 00:10 | SUB02 BATT | BATTERY CHARGER FAIL | 3 | P3 | 2026-04-02 00:28 | 1110 | 2026-04-01 | 14 | 1 |
| Water | 2026-04-02 00:26 | LS-37.COMM | COMMUNICATION FAIL | 2 | P3 | 2026-04-02 00:31 | 306 | 2026-04-01 | 15 | 1 |
| Water | 2026-04-02 00:45 | BPS-09.P3 | PUMP FAIL TO START | 3 | P2 | 2026-04-02 01:15 | 1815 | 2026-04-01 | 17 | 1 |
| Water | 2026-04-02 01:05 | EST-3.LVL | TANK LEVEL LO | 2 | P3 | 2026-04-02 01:09 | 184 | 2026-04-01 | 19 | 1 |
| Water | 2026-04-02 01:11 | BPS-02.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | P2 | 2026-04-02 01:41 | 1798 | 2026-04-01 | 20 | 1 |
| Water | 2026-04-02 01:18 | NWTP.FLT2\_DP | FILTER DIFF PRESSURE HI | 2 | P3 | 2026-04-02 02:00 | 2531 | 2026-04-01 | 20 | 1 |
| Water | 2026-04-02 01:24 | BPS-09.P3 | PUMP FAIL TO START | 3 | P2 | 2026-04-02 01:58 | 2038 | 2026-04-01 | 21 | 1 |
| Electric | 2026-04-02 02:03 | SUB01 F0104 | PHASE CURRENT IMBALANCE | 3 | P3 | 2026-04-02 02:57 | 3285 | 2026-04-01 | 25 | 1 |
| Electric | 2026-04-02 02:18 | SUB08 F0803 | PHASE CURRENT IMBALANCE | 3 | P3 | 2026-04-02 02:50 | 1928 | 2026-04-01 | 26 | 1 |
| Water | 2026-04-02 02:57 | SWTP.CL2\_RES | CHLORINE RESIDUAL LO | 2 | P3 | 2026-04-02 04:26 | 5367 | 2026-04-01 | 30 | 1 |
| Water | 2026-04-02 03:15 | LS-17.WW\_LVL | WET WELL LEVEL HI-HI | 4 | P1 | 2026-04-02 03:38 | 1374 | 2026-04-01 | 32 | 1 |
| Water | 2026-04-02 03:27 | LS-31.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-02 04:44 | 4611 | 2026-04-01 | 33 | 1 |
| Electric | 2026-04-02 03:31 | SUB04 RTU | COMM FAIL | 3 | P3 | 2026-04-02 03:32 | 33 | 2026-04-01 | 34 | 0 |
| Water | 2026-04-02 03:47 | EST-2.LVL | TANK LEVEL LO | 2 | P3 | 2026-04-02 04:19 | 1915 | 2026-04-01 | 35 | 1 |
| Electric | 2026-04-02 03:50 | SUB07 RTU | COMM FAIL | 3 | P3 | 2026-04-02 03:55 | 326 | 2026-04-01 | 36 | 1 |
| Water | 2026-04-02 04:07 | SWTP.FLT6\_DP | FILTER DIFF PRESSURE HI | 2 | P3 | 2026-04-02 04:35 | 1693 | 2026-04-01 | 37 | 1 |
| Electric | 2026-04-02 04:16 | SUB04 F0402 | PHASE CURRENT IMBALANCE | 3 | P3 | 2026-04-02 04:37 | 1255 | 2026-04-01 | 38 | 1 |
| Electric | 2026-04-02 04:36 | SUB04 RTU | COMM FAIL | 3 | P3 | 2026-04-02 04:36 | 26 | 2026-04-01 | 40 | 0 |
| Water | 2026-04-02 04:39 | LS-19.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-02 05:43 | 3832 | 2026-04-01 | 40 | 1 |
| Electric | 2026-04-02 04:45 | SUB04 CAP 042 | CAP BANK FAIL TO SWITCH | 3 | P3 | 2026-04-02 05:00 | 884 | 2026-04-01 | 41 | 1 |
| Water | 2026-04-02 04:45 | LS-28.P1\_RT | PUMP RUN TIME EXCEEDED | 1 | P4 | 2026-04-02 05:59 | 4433 | 2026-04-01 | 41 | 0 |
| Electric | 2026-04-02 05:01 | SUB05 F0505 | FEEDER VOLTAGE LOW | 2 | P2 | 2026-04-02 05:14 | 775 | 2026-04-01 | 43 | 1 |
| Electric | 2026-04-02 05:09 | SUB03 F0302 | PHASE CURRENT IMBALANCE | 3 | P3 | 2026-04-02 06:25 | 4566 | 2026-04-01 | 43 | 1 |
| Electric | 2026-04-02 05:29 | SUB04 RTU | COMM FAIL | 3 | P3 | 2026-04-02 05:30 | 27 | 2026-04-01 | 45 | 0 |
| Water | 2026-04-02 05:38 | LS-01.P1\_RT | PUMP RUN TIME EXCEEDED | 1 | P4 | 2026-04-02 05:59 | 1297 | 2026-04-01 | 46 | 0 |
| Electric | 2026-04-02 05:51 | SUB04 RTU | COMM FAIL | 3 | P3 | 2026-04-02 05:51 | 17 | 2026-04-01 | 48 | 0 |
| Electric | 2026-04-02 05:59 | SUB02 F0205 | PHASE CURRENT IMBALANCE | 3 | P3 | 2026-04-02 07:09 | 4191 | 2026-04-01 | 48 | 1 |
| Electric | 2026-04-02 22:39 | SUB02 F0203 | FEEDER VOLTAGE LOW | 2 | P2 | 2026-04-02 22:46 | 434 | 2026-04-02 | 4 | 1 |
| Water | 2026-04-02 22:39 | LS-18.COMM | COMMUNICATION FAIL | 2 | P3 | 2026-04-02 22:47 | 479 | 2026-04-02 | 4 | 1 |
| Water | 2026-04-02 22:39 | LS-33.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-02 23:50 | 4266 | 2026-04-02 | 4 | 1 |
| Water | 2026-04-02 23:23 | LS-29.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:47 | 5084 | 2026-04-02 | 9 | 1 |
| Electric | 2026-04-02 23:25 | SUB04 RTU | COMM FAIL | 3 | P3 | 2026-04-02 23:26 | 19 | 2026-04-02 | 9 | 0 |
| Electric | 2026-04-02 23:36 | SUB01 LTC T1 | LTC TAP FAIL TO MOVE | 3 | P3 | 2026-04-02 23:40 | 227 | 2026-04-02 | 10 | 1 |
| Electric | 2026-04-02 23:52 | SUB04 RTU | COMM FAIL | 3 | P3 | 2026-04-02 23:53 | 36 | 2026-04-02 | 12 | 0 |
| Water | 2026-04-02 23:54 | EST-4.LVL | TANK LEVEL LO | 2 | P3 | 2026-04-03 00:48 | 3244 | 2026-04-02 | 12 | 1 |
| Electric | 2026-04-03 00:02 | SUB02 F0203 | FEEDER VOLTAGE LOW | 2 | P2 | 2026-04-03 00:06 | 269 | 2026-04-02 | 13 | 1 |
| Water | 2026-04-03 00:03 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:04 | 41 | 2026-04-02 | 13 | 0 |
| Water | 2026-04-03 00:06 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:07 | 39 | 2026-04-02 | 13 | 0 |
| Water | 2026-04-03 00:08 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:09 | 32 | 2026-04-02 | 13 | 0 |
| Water | 2026-04-03 00:10 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:11 | 36 | 2026-04-02 | 14 | 0 |
| Water | 2026-04-03 00:11 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:12 | 59 | 2026-04-02 | 14 | 0 |
| Water | 2026-04-03 00:14 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:15 | 64 | 2026-04-02 | 14 | 0 |
| Water | 2026-04-03 00:18 | NWTP.FLT1\_DP | FILTER DIFF PRESSURE HI | 2 | P3 | 2026-04-03 00:55 | 2271 | 2026-04-02 | 14 | 1 |
| Electric | 2026-04-03 00:26 | SUB05 F0503 | PHASE CURRENT IMBALANCE | 3 | P3 | 2026-04-03 01:55 | 5291 | 2026-04-02 | 15 | 1 |
| Water | 2026-04-03 00:30 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:31 | 63 | 2026-04-02 | 16 | 0 |
| Water | 2026-04-03 00:33 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:34 | 69 | 2026-04-02 | 16 | 0 |
| Water | 2026-04-03 00:34 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:35 | 49 | 2026-04-02 | 16 | 0 |
| Water | 2026-04-03 00:36 | LS-14.WW\_LVL | WET WELL LEVEL HI | 3 | P2 | 2026-04-03 00:37 | 39 | 2026-04-02 | 16 | 0 |
| Water | 2026-04-03 00:45 | LS-22.P2\_RT | PUMP RUN TIME EXCEEDED | 1 | P4 | 2026-04-03 00:50 | 300 | 2026-04-02 | 17 | 0 |
| Water | 2026-04-03 00:50 | BPS-07.DISCH\_PSI | DISCHARGE PRESSURE LO | 3 | P2 | 2026-04-03 01:50 | 3621 | 2026-04-02 | 18 | 1 |
| Electric | 2026-04-03 00:50 | SUB04 RTU | COMM FAIL | 3 | P3 | 2026-04-03 00:51 | 45 | 2026-04-02 | 18 | 0 |

… (1,610 more rows in the original file)

## MPUB\_Night\_Console\_Letter\_to\_GM.docx

[Open the file](output/MPUB_Night_Console_Letter_to_GM.docx) · Word document, 40 KB

**Llano Grande Engineering**

May 20, 2026

Amber Olson, General Manager  
Mirasol Public Utilities Board

**Subject: One person on electric and water, 10 PM to 6 AM** (job 26-0417)

Dear Amber Olson:

Reggie Valdez asked us whether one person can work GridSight (electric) and AquaView (water) side by side at night. **The answer is yes, with two conditions.** One person can start on Monday, October 5, if:

1.  **The changes below are made and tested first.** They cost \$16,080 of the \$25,000 set aside.

2.  **A second person is at the console for every planned switching order and every night a storm is forecast.** No change to the screens removes that need.

If MPUB cannot commit to both, our answer is no. As the two systems stand today, it is also no.

##### What is wrong today

We compared 51 items. Nine match. Of the rest, nine are critical: they could lead someone to operate the wrong equipment or miss an urgent alarm. These four show the problem:

- **Color.** Red means energized on electric and stopped on water. In a trial on the night of April 23, a stopped pump was read as running.

- **Alarms.** The most urgent alarm is number 1 on electric and number 4 on water. The sounds are reversed too. In the same trial, the lowest water alarm was taken for an electric emergency.

- **The F10 key.** On electric it carries out a breaker command. On water it acknowledges every alarm at every site.

- **One click.** Operating a breaker takes three steps. A pump starts on the first click, and START sits where electric has CANCEL.

##### What to buy and change

| **Change**                  | **What it does**                                                                                               | **Cost**     | **Arrives** |
|-----------------------------|----------------------------------------------------------------------------------------------------------------|--------------|-------------|
| New AquaView symbols (A2)   | Shows running and stopped by shape and words. Takes red and green off the water screens.                       | \$11,800     | August 5    |
| Confirm step (A3)           | Asks once more before a pump or valve operates.                                                                | \$3,600      | July 8      |
| Two keyboards and mice (C3) | One marked set for each system.                                                                                | \$420        | June 10     |
| Two alarm speakers (C4)     | Electric on the left, water on the right.                                                                      | \$260        | June 10     |
| 17 changes at no charge     | Alarm labels and sounds, keys, clocks, night screen colors, larger text and others. Mostly done by MPUB staff. | \$0          | June 10     |
| **Total**                   |                                                                                                                | **\$16,080** |             |

That leaves \$8,920. We suggest holding it until the final check in September. MPUB staff time is about 101 hours and is not charged to the project.

One of the free changes has a deadline. The console supplier has to hear **before June 30** that MPUB wants the 1920 x 1080 monitors. With the ones on the drawing, most of the text is too small to read reliably from the chair.

There is a free way to swap red and green on the water screens. We advise against it. It would also change the plant control rooms and tablets, where the screens would then contradict the lights on the pump panels.

##### Will it be ready by October 5?

Yes, if the orders go out on May 27, the day after the Board votes. The new symbols take ten weeks and set the pace. After that come two weeks of testing, one week to load every water screen, and four weeks of training with two people on shift, ending September 23. That leaves 12 days to spare. The last safe day to order is June 8.

We recommend a go or no-go check on September 24. If anything critical fails, keep two people on nights until it is fixed.

##### Nights that still need two people

We counted every night alarm on both systems for 28 nights in April.

| **April nights, 10 PM to 6 AM** | **Alarms per night** | **After the changes** | **Busiest 10 minutes, after** |
|---------------------------------|----------------------|-----------------------|-------------------------------|
| 26 ordinary nights              | 47                   | 26                    | 4                             |
| 2 storm nights (April 9 and 17) | 222                  | 196                   | 25                            |

**Ordinary nights are manageable.** After the changes they average about one alarm every 18 minutes. Published guidance treats one every 10 minutes as acceptable for one person, and more than 10 in 10 minutes as a flood.

**Storm nights are not.** Both systems flood at once. Calling someone in is too slow, since the on-call supervisor is 25 to 40 minutes away. On April 9, 36 to 58 more alarms would have arrived first.

**Switching nights are not either.** The dispatcher stays on the radio with the crew for up to 41 minutes at a time, and an urgent water alarm needs action in under 5. The second person has to be seated before the order starts.

##### What MPUB still needs to settle

- **The cost of the second person.** It is not in the \$25,000. At the two switching nights a week your staff described, three hours each, it is about 312 hours a year plus storm nights. The April log shows switching on only one night, so the count should be checked. Switching between 6 and 10 PM, when two people are already on, would avoid most of it.

- **The console delivery date.** We have not seen one. It has to be installed by August 26 for training.

- **Breaks.** One person cannot leave the console for eight hours. Someone has to be named to cover.

April is one month and comes before storm season. We suggest repeating the count after the first summer storms.

##### What we ask the Board to do

1.  Approve \$16,080 for the four purchases, with orders placed May 27.

2.  Make two people the rule for planned switching and forecast storms, and fund it.

The attached workbook has every item, the settings to build, and the numbers behind this letter.

Sincerely,

Kimberly Cooper  
Llano Grande Engineering

Attachment: MPUB_Night_Console_Compatibility_Assessment.xlsx  
cc: Reggie Valdez, Operations Superintendent
