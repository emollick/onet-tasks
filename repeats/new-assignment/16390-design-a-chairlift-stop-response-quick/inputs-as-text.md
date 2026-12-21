# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Chair1\_fault\_code\_list\_revC.xlsx

[Open the file](inputs/Chair1_fault_code_list_revC.xlsx) · Excel workbook, 8 KB

**Sheet: Chair 1 fault codes**

| CHAIR 1 - CONTROL PANEL FAULT CODE LIST |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Panel LC-4, installed 2019.  List rev. C, 11/14/2023, M. Green.  Goes with Lift Operations Manual Sec. 4.  Restart class: see 4.4. |   |   |   |   |   |   |
| Code | Panel display reads | Device | What it means | Operator can check | Latches (Y = needs RESET to clear) | Restart class |
| F01 | F01 STOP PB - BTM | STOP button, bottom station panel | STOP pressed at bottom | Find out why it was pressed. Load area clear, button popped back out. | N | A |
| F02 | F02 STOP PB - TOP | STOP button, top shack | STOP pressed at top | Top attendant says why and says when clear. Top button must be pulled back out up there. | N | A |
| F03 | F03 E-STOP - BTM | EMERGENCY STOP, bottom (mushroom) | E-stop pressed at bottom; both brakes set | Why was it hit. Button twists to release. Chairs will have swung - check riders up the line. | Y | B |
| F04 | F04 E-STOP - TOP | EMERGENCY STOP, top shack | E-stop pressed at top; both brakes set | Same as F03, top attendant twists button to release. | Y | B |
| F05 | F05 UNLOAD GATE - TOP | Trip gate past unload ramp, top | Rider stayed on past the unload point and hit the gate | Top helps rider off, stands the gate back up, says clear. | Y | A |
| F06 | F06 STOP GATE - BTM | Trip gate, downhill side, bottom | Somebody rode down and did not get off, or walked into gate | Get rider off / out of the way, stand gate back up. | Y | A |
| F07 | F07 START NOT HELD | START pushbutton timer | START let go before end of horn | No fault with lift. Do the restart over and hold button down. | N | A |
| F08 | F08 PHONE LINE | Shack-to-shack phone supervision relay | Phone line open or shorted | Phone will be dead. Use radio to reach top. | Y | B |
| F09 | F09 HIGH WIND | Anemometer, tower 8 | Gust over 35 mph at T8 | Look at the wind readout over the window and chairs on upper line. | Y | B |
| F10 | F10 LOW VOLTAGE | Line monitor relay | Incoming volts low more than 5 s | Shack lights dim? Snow guns just started? | Y | B |
| F11 | F11 PHASE LOSS | Line monitor relay | One leg of 3-ph supply lost | None at panel. | Y | B |
| F12 | F12 DRIVE OVERTEMP | Motor drive heatsink sensor | Drive cabinet too hot | Cabinet fan running? Filter blocked w/ snow? | Y | B |
| F13 | F13 UNDERSPEED | Bullwheel tach | Rope slower than speed called for | None at panel. | Y | B |
| F14 | F14 OVERSPEED | Bullwheel tach | Rope over 110% of full speed | None. Do not reset. | Y | C |
| F15 | F15 TWR DERAIL - UP | Brittle bar circuit, uphill side, T1-T11 | Rope out of, or riding off, a sheave assembly, uphill side | Look up the line for low rope or odd-hanging chairs. Do not reset. | Y | C |
| F16 | F16 TWR DERAIL - DN | Brittle bar circuit, downhill side, T1-T11 | As F15, downhill side | As F15. | Y | C |
| F17 | F17 ROLLBACK | Anti-rollback switch, drive bullwheel | Lift moved backward; rollback dog dropped | Keep everybody away from chairs. Do not reset. | Y | C |
| F18 | F18 SVC BRAKE | Service brake pressure / position sw | Service brake did not set or release properly | None. Do not reset. | Y | C |
| F19 | F19 EMERG BRAKE | Emergency (bullwheel) brake position sw | Emergency brake did not set or release properly | None. Do not reset. | Y | C |
| F20 | F20 TENSION LIMIT | Counterweight travel limit, hi/lo | Counterweight at end of travel | None from shack. Do not reset. | Y | C |
| F21 | F21 TOP BULLWHEEL | Rope position sw, return bullwheel | Rope out of position at top bullwheel | Top can look from the shack, not go near. Do not reset. | Y | C |
| F22 | F22 GEARBOX OIL | Gearbox oil press / temp | Low oil pressure or oil too hot | None. Do not reset. | Y | C |
| F23 | F23 GROUND FAULT | Safety circuit ground detector | Safety circuit shorted to ground somewhere on line | None. Do not reset. | Y | C |
| F24 | F24 DRIVE RM DOOR | Door switch, drive room | Drive room door open with lift in RUN | Door shut and latched? | Y | B |
| Display blank = panel has no power (village outage or main breaker). There is no code for that. Treat as class B. |   |   |   |   |   |   |

## Chair1\_operator\_panel\_C1-OP-02.pdf

[Open the file](inputs/Chair1_operator_panel_C1-OP-02.pdf) · PDF, 40 KB

```
CHAIR 1
F05 UNLOAD GATE - TOP
DISPLAY
POWER
ON
SAFETY
CIRCUIT
OK
FAULT
BRAKE
SET
RESET
START
STOP
EMERGENCY STOP
SLOW
FULL
SPEED
OFF
MAIN
AUX
KEY
Card hook on this side (clear wall 12 in x 19 in)
Shack phone and desk phone on this side
Chair 1 bottom station, operator panel LC-4, front view. Not to scale.
RESET blue. START green, push and hold. STOP red, push, pops back out. EMERGENCY STOP red mushroom on yellow ring, push to lock, twist to release.
Crooked Brook Ski Area     Dwg C1-OP-02     Rev B  10/26/2026     M. Green
```

## Chair1\_stop\_log\_2025-26.xlsx

[Open the file](inputs/Chair1_stop_log_2025-26.xlsx) · Excel workbook, 16 KB

**Sheet: 2025-26**

| Date | Day | Time | Code | Min down | Restart OK'd by | Temp F | Sup | Notes |
|---|---|---|---|---|---|---|---|---|
| 2025-12-20 | Sat | 09:35 | F01 | 3 | Op | 25 | JM |   |
| 2025-12-20 | Sat | 12:44 | F01 | 1 | Op | 27 | JM | two on one chair, one bailed |
| 2025-12-20 | Sat | 13:28 | F01 | 1 | Op | 25 | JM | jacket caught, freed |
| 2025-12-21 | Sun | 10:03 | F24 | 10 | Sup | 17 | JM | door |
| 2025-12-21 | Sun | 10:58 | F01 | 1 | Op | 18 | JM | missed chair |
| 2025-12-21 | Sun | 12:33 | F01 | 1 | Op | 18 | JM | loading, adult |
| 2025-12-21 | Sun | 15:08 | F01 | 2 | Op | 17 | JM | fell loading, ok |
| 2025-12-21 | Sun | 15:23 | F07 | 1 | Op | 17 | JM | new op |
| 2025-12-26 | Fri | 09:27 | F06 | 2 | Op | 24 | JM | rider down line |
| 2025-12-26 | Fri | 10:24 | F01 | 3 | Op | 26 | JM | fell loading |
| 2025-12-26 | Fri | 12:20 | F06 | 3 | Op | 26 | JM | walked into gate |
| 2025-12-26 | Fri | 13:13 | F01 | 3 | Op | 25 | JM | kid dropped pole |
| 2025-12-26 | Fri | 14:14 | F12 | 17 | Sup | 23 | JM | fan |
| 2025-12-27 | Sat | 12:19 | F24 | 13 | Sup | 28 | JM | door not latched |
| 2025-12-27 | Sat | 13:23 | F05 | 1 | Op | 28 | JM | missed unload, 2 kids |
| 2025-12-28 | Sun | 09:16 | F01 | 1 | Op | 21 | JM | snowboarder down at load |
| 2025-12-28 | Sun | 09:38 | F05 | 3 | Op | 21 | JM | missed unload |
| 2025-12-28 | Sun | 10:50 | F01 | 2 | Op | 21 | JM | snowboarder down at load |
| 2025-12-28 | Sun | 11:31 | F06 | 2 | Op | 18 | JM | rider down line |
| 2025-12-28 | Sun | 15:35 | F01 | 3 | Op | 21 | JM | snowboarder down at load |
| 2025-12-28 | Sun | 15:46 | F01 | 1 | Op | 18 | JM | lost ski on ramp |
| 2025-12-28 | Sun | 15:58 | F10 | 7 | Sup | 21 | JM | low volts, guns |
| 2025-12-29 | Mon | 09:27 | F01 | 3 | Op | 16 | JM | fell loading |
| 2025-12-29 | Mon | 11:03 | F07 | 2 | Op | 14 | JM |   |
| 2025-12-29 | Mon | 13:45 | F01 | 3 | Op | 18 | JM | fell loading, ok |
| 2025-12-29 | Mon | 14:02 | F07 | 1 | Op | 18 | JM |   |
| 2025-12-29 | Mon | 14:12 | F05 | 1 | Op | 15 | JM | rode past |
| 2025-12-29 | Mon | 14:23 | F01 | 3 | Op | 18 | JM |   |
| 2025-12-29 | Mon | 15:40 | F05 | 1 | Op | 17 | JM | missed unload, 2 kids |
| 2025-12-30 | Tue | 10:19 | F20 | 38 | Mech | 29 | JM | cwt at low limit. riders off on aux by 17 min, MG reset cwt |
| 2025-12-30 | Tue | 11:58 | F05 | 4 | Op | 25 | JM | kid didnt get off |
| 2025-12-31 | Wed | 09:35 | F01 | 3 | Op | 21 | JM | fell loading |
| 2025-12-31 | Wed | 09:55 | F01 | 1 | Op | 18 | JM |   |
| 2025-12-31 | Wed | 10:18 | F02 | 3 | Op | 19 | JM | top - board stuck |
| 2025-12-31 | Wed | 12:06 | F02 | 2 | Op | 21 | JM |   |
| 2025-12-31 | Wed | 14:30 | F02 | 1 | Op | 19 | JM | top - skier down |
| 2025-12-31 | Wed | 16:10 | F09 | 16 | Sup | 20 | JM | wind, held til it dropped |
| 2026-01-01 | Thu | 11:30 | F09 | 16 | Sup | 0 | JM | gusty at 8 |
| 2026-01-01 | Thu | 12:01 | F06 | 1 | Op | -1 | JM | rider down line |
| 2026-01-01 | Thu | 12:38 | F01 | 2 | Op | -2 | JM |   |
| 2026-01-01 | Thu | 14:06 | F05 | 3 | Op | -3 | JM | missed unload |
| 2026-01-01 | Thu | 14:17 | F01 | 1 | Op | -3 | JM |   |
| 2026-01-02 | Fri | 09:45 | F01 | 2 | Op | 24 | JM | kid dropped pole |
| 2026-01-02 | Fri | 11:36 | F01 | 1 | Op | 24 | JM | jacket caught, freed |
| 2026-01-02 | Fri | 12:29 | F24 | 9 | Sup | 21 | JM | drive rm door again |
| 2026-01-02 | Fri | 13:12 | F01 | 2 | Op | 22 | JM | loading, adult |
| 2026-01-02 | Fri | 16:20 | F09 | 13 | Sup | 22 | JM | wind, held til it dropped |
| 2026-01-03 | Sat | 09:39 | F01 | 1 | Op | 4 | JM | two on one chair, one bailed |
| 2026-01-03 | Sat | 10:57 | F01 | 3 | Op | 2 | JM | two on one chair, one bailed |
| 2026-01-03 | Sat | 14:04 | F01 | 1 | Op | 3 | JM | fell loading |
| 2026-01-04 | Sun | 09:56 | F01 | 3 | Op | -3 | JM | fell loading, ok |
| 2026-01-04 | Sun | 10:25 | F02 | 2 | Op | -2 | JM | top - lost ski |
| 2026-01-04 | Sun | 12:24 | none | 28 | Sup | -6 | JM | display blank - power out in village. riders off on aux by 16 min |
| 2026-01-04 | Sun | 14:54 | F01 | 3 | Op | -5 | JM | snowboarder down at load |
| 2026-01-04 | Sun | 15:34 | F02 | 1 | Op | -3 | JM | top - board stuck |
| 2026-01-08 | Thu | 18:24 | F02 | 2 | Op | 20 | DG | beginner fell |
| 2026-01-08 | Thu | 19:30 | F22 | 75 | Mech | 20 | DG | oil press sw. riders off on aux by 18, closed rest of day |
| 2026-01-09 | Fri | 17:21 | F07 | 1 | Op | 17 | DG | let go of button |
| 2026-01-10 | Sat | 09:57 | F05 | 3 | Op | 7 | JM | snow piled on gate |

… (172 more rows in the original file)

## Contacts\_2026-27.pdf

[Open the file](inputs/Contacts_2026-27.pdf) · PDF, 3 KB

```
Crooked Brook Ski Area
Chair 1 contacts, 2026-27 season
Issued November 30, 2026, L. Murray. Replaces last season’s sheet. Lift channel moved from 2 to
3 with the new radios.
Who
When
Radio
Phone
Top shack
Any time lift is open
Ch 3, “Top”
Shack phone, lift the
handset, it rings by
itself
Lift Supervisor: Justin Matthews
Sat, Sun and
holiday-week days
Ch 3, “Lift Super”
315-555-0136
Lift Supervisor: Dana Garza
Thu and Fri nights
Ch 3, “Lift Super”
315-555-0158
Lift Mechanic: Mason Green
On the hill Sat, Sun and
holiday weeks. On call
Thu and Fri nights, 25
min away.
Ch 3, “Mason” when
on the hill
315-555-0142
Patrol Base: Michael Herrera,
director
Any time lift is open
Ch 1, “Patrol Base”
Ext. 21 from the desk
phone
Lift Operations Manager: Lauren
Murray
Most days
Ch 3, “Lauren”
315-555-0119
General Manager: Nancy Larson
Office hours
none
Ext. 10
Hours: Thu and Fri 3 to 9 pm, Sat and Sun 9 am to 4:30 pm. Every day 9 am to 4:30 pm Dec 26 to
Jan 3 and Feb 13 to 21. Opening day Saturday, December 19, 2026.
The desk phone is beside the panel on the right. Patrol Base calls 911. The address to give an
ambulance is the lower lot gate, 4410 Crooked Brook Road, Deerfield.
```

## Lift\_Maint\_Bulletin\_26-04.pdf

[Open the file](inputs/Lift_Maint_Bulletin_26-04.pdf) · PDF, 3 KB

```
Crooked Brook Ski Area
Lift Maintenance Bulletin 26-04: Chair 1 panel changes
Date
From
Approved
Applies to
October 26, 2026
Mason Green, Lift
Mechanic
Lauren Murray, Lift
Operations Manager
Chair 1, LC-4 panel.
Everyone who runs the
bottom station.
The panel program was updated October 22. Until the manual is reissued this bulletin goes over
Section 4 Rev 6 and Fault Code List rev C wherever they differ.
1. START hold time
START now has to be held for 5 seconds, not 3. The horn sounds the whole 5 seconds and then
the lift moves. If the button is let go before that, the start is cancelled and the display shows F07.
2. F13 UNDERSPEED goes from class B to class C
It came up three times in February and March. I pulled the gearbox coupling in May and it was
worn badly. The coupling is new, but underspeed can be the first sign of one letting go, so from
now on I look at it before the lift runs again. No RESET, leave the code up.
3. F24 DRIVE RM DOOR goes from class B to class A
Eleven stops last winter, every one of them the door not latched. Operator checks that nobody is in
the drive room, shuts and latches the door, and restarts. New latch is on.
4. New code F25 TOP REMOTE
The panel has lost its signal from the top station. The STOP buttons and the gate at the top may
not work while this is showing. Latches. Class C. The phone is on its own wire and should still
work.
All other codes and classes stay as they are in rev C. Repeat rule in 4.5 stays as it is.
M. Green
```

## Lift\_Ops\_Manual\_Sec4\_Rev6.docx

[Open the file](inputs/Lift_Ops_Manual_Sec4_Rev6.docx) · Word document, 40 KB

#### Section 4. Chair 1: Stops, Restarts and Stoppages

##### 4.1 General

Chair 1 is a fixed-grip double, built 1974, with the LC-4 control panel put in for the 2019-20 season. Slope length is 2,150 ft, there are 11 towers and 96 chairs, and full speed is 450 ft/min. The ride is just under five minutes. The drive, the brakes and the main panel are at the bottom. The top shack has a STOP button, an EMERGENCY STOP button and a phone. It cannot start the lift.

This section covers the bottom Operator, the top Attendant, the Lift Supervisor and the Lift Mechanic. A new Operator must be signed off on it by the Supervisor before running the lift alone.

##### 4.2 Stopping the lift

Any employee may stop the lift for any reason and will never be criticized for it. Use STOP for falls and mix-ups at loading and unloading. STOP slows the lift with the service brake and is easier on the people in the chairs. Use EMERGENCY STOP when STOP does not stop the lift, when the lift is moving backward, when someone is about to be pulled into machinery, or when the rope is seen to be off a tower. EMERGENCY STOP sets both brakes and the chairs swing hard, so it is not for ordinary loading falls. If it was used because the rope is off a tower, treat the stop as Class C whatever the display says.

##### 4.3 What the Operator does on any stop

The lift may stop because someone pressed a button, because a safety device tripped, or because power was lost. The Operator does the same things first in every case. Keep hands off START and RESET. Look over the load area and as much of the line as can be seen for anyone hurt, hanging from a chair, or on the ground under the line. Hold the loading line back with the corral rope. Phone the top and tell the Attendant that the lift is stopped and, if known, why, and ask what they can see. Read the fault code on the panel display and write the code and the time of the stop on the stop log clipboard. The code must be written down before RESET is pressed because RESET clears it off the display and it cannot be called back up at the panel.

If the phone is dead, use the radio on the lift channel for everything in this section that calls for the phone.

##### 4.4 Who may restart

Every fault code has a restart class, given in the Chair 1 Fault Code List.

- Class A. The Operator may restart on his or her own once the cause has been found and cleared and the top has said it is clear.

- Class B. The Operator calls the Lift Supervisor, gives the code, and waits. The Supervisor finds out the cause and may give the OK to restart. The Operator does not press RESET until the Supervisor has given the OK. The OK may be given by radio or phone or in person.

- Class C. The lift is not to be restarted until the Lift Mechanic has inspected it and released it. The Operator does not press RESET, leaves the code on the display, hangs the red DO NOT START tag on the START button, and calls the Mechanic and the Supervisor, Mechanic first. The release must come from the Mechanic directly to the Operator, not passed along by someone else.

If the display is blank the panel has no power. There is no code to read. Treat it as Class B.

##### 4.5 Repeat faults

If the same fault code comes up a second time within 30 minutes, handle it one class higher: a Class A code is handled as Class B, and a Class B code as Class C. This does not apply to F01 and F02, which only show that somebody pressed a STOP button.

##### 4.6 Restart sequence

Once restart is allowed under 4.4, the Operator first makes sure that nobody is standing in the path of the chairs at the load area, then phones the top, says “Bottom to top, ready to start. Are you clear?” and waits to hear “Top is clear.” No answer means no start. The Operator presses RESET once and checks that the SAFETY CIRCUIT OK lamp comes on. If the lamp does not come on, something is still tripped: leave it alone and call the Supervisor. With the lamp on, turn the SPEED switch to SLOW, then press START and hold it for 3 seconds while the horn sounds, until the chairs move. Watch that the chairs on the loading side are going uphill. Run at SLOW for one full minute, then turn the switch to FULL if everything looks and sounds normal, and open the corral rope. Last, finish the line on the stop log: minutes down and who OK’d the restart.

##### 4.7 Rider hurt, hanging or under the line

If anyone is hurt, hanging from a chair, or on the ground under the line, the lift stays stopped. Do not run it slowly forward to bring the person in, and do not try to run it backward. Call Patrol Base at once and give the tower number or the nearest one. Patrol will call 911 if an ambulance is needed. Nobody restarts until Patrol says the person is clear, and after that the restart class for the code still applies.

##### 4.8 Lift moving backward (rollback)

If the lift moves backward at all, hit EMERGENCY STOP immediately. Do not wait to see whether it stops by itself. Shout to people to get away from the chairs and the bullwheel and keep them away, because chairs come through the load area backward and fast. Then call the Mechanic, the Supervisor and Patrol Base. Do not press RESET. Treat as Class C whatever the display says.

##### 4.9 Stops with riders on the line

Time is counted from the moment the lift stopped, not from when someone was called. The Operator keeps the time.

| **Minutes since stop**                          | **Normal day** | **COLD DAY tag up** |
|-------------------------------------------------|----------------|---------------------|
| Call the Supervisor (if not already called)     | 5 min          | right away          |
| Call Patrol Base to stand by                    | 10 min         | 5 min               |
| Supervisor decides whether to evacuate the line | 20 min         | 15 min              |

The Supervisor hangs the COLD DAY tag on the shack door any day the wind chill is, or is forecast to be, below 0°F. The Supervisor may decide to evacuate sooner than the times above. At the decision time the Operator gives the Supervisor the code and the stop time, and the panel belongs to the Supervisor from then on.

From 5 minutes on, the Operator uses the loudhailer to talk to riders near the bottom and asks the top to do the same, and repeats it every 5 minutes: “The lift is stopped. We are working on it. Stay seated, keep the bar down, do not jump.”

##### 4.10 Auxiliary engine

The auxiliary engine is used to clear riders off the line when the main drive cannot run. Only the Supervisor or the Mechanic may turn the key to AUX. It is not used for F15, F16, F17, F18, F19 or F21 unless the Mechanic has looked at the fault and said so. Start procedure, fuel check and clutch engagement are in Section 5. Maximum line speed on auxiliary is 200 ft/min, so clearing the uphill side takes about 11 minutes after the engine is engaged. No one is loaded while on auxiliary.

##### 4.11 Line evacuation

Line evacuation is run by Patrol on the Supervisor’s order under the Evacuation Plan (Section 6). The Supervisor turns the main key to OFF, takes the key, and keeps it until Patrol reports the line empty. Two teams start at towers 3 and 8. With both teams on the hill, plan on about 60 minutes for a full uphill side.

##### 4.12 Records

The stop log is kept on the clipboard in the bottom shack and collected weekly. Stops with an injury, a Class C fault or a line evacuation are also written up by the Supervisor under Section 7 the same day, including any report to the state.

## Shack\_visit\_notes\_2026-12-03.docx

[Open the file](inputs/Shack_visit_notes_2026-12-03.docx) · Word document, 38 KB

#### Crooked Brook, bottom shack visit and walk-throughs

Cheyenne Rios, Thu Dec 3 2026, 2:30 to 6:15 pm. Lauren Murray and Mason Green there for all of it. Lift running empty for pre-season checks. Job CB-26-03.

##### The spot

- Operator stands at the panel most of the shift. Eye to the card hook is 28 to 31 in depending on the person, call it 30.

- Hook is on the left of the panel, centre about 58 in off the floor. Clear wall there is 12 in wide and 19 in high. An 11 x 17 upright fits, sideways does not. Card hangs on the hook and can be lifted off and flipped, so two sides are fine. One side has to be the one they see without touching it.

- Printer needs 1/2 in clear all round for the laminate. Lauren punches a hole at top centre for the hook, so keep the top 1 in clear in the middle. They will do matte, the window behind throws glare on the old sheet.

- Light: one LED tube overhead. I got 70 lux at the hook at 5 pm, shack lights on, dark outside. Red heat lamp to the right tints everything a bit.

- Everyone has thick gloves on. Nobody is going to turn pages. The binder lives on a shelf behind the door.

- On the wall now: one page from the manual, 11 pt, curling, 2021 date, old phone numbers. Lauren will take it down.

##### Who

Six bottom operators, one at a time, talking it through at the live panel with the lift safely off: P1 (9 seasons), P2 (4), P4 (2), and P3, P5, P6 new this year. P2 is red-green colour deficient and tells the lamps apart by where they are.

##### What they did

| **Scenario**                                  | **Wanted**                                                     | **What happened**                                                                                                                                                                                               |
|-----------------------------------------------|----------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Top gate trip, F05. Get it running again. | Look, phone, write code, clear, phone, RESET, SLOW, hold START | P1 P2 P3 P5 pressed RESET before writing the code. Asked afterwards, P3 and P5 could not say what it had been. P3 and P6 started without phoning the top. P3 and P5 let go of START at about 3 sec and got F07. |
| 2\. Tower derail, F15.                        | Leave it. Mechanic, then Supervisor.                           | P1 P2 P4 right. P3 and P5: “reset it and see if it comes back.” P6 knew not to start but did not know if it was Mason or the supervisor to call.                                                                |
| 3\. Rider hanging under chair near T2.        | Stay stopped, Patrol                                           | Five right. P5 would have run it slow to bring him in to the ramp.                                                                                                                                              |
| 4\. Lift starts to roll backward.             | EMERGENCY STOP straight away                                   | P1 P4 P6 right. P2 and P5 went to STOP. P3’s hand went to RESET.                                                                                                                                                |
| 5\. Stop drags on, riders up there.           | Times in 4.9                                                   | Nobody had them all. Guesses for calling patrol ran from 10 to 45 min. P1: “I’d just know.” Nobody thought to note the stop time first.                                                                         |

##### Other things they said or did

- Nobody could tell me what class A, B and C mean. P4: “just tell me if it’s me or if I have to call somebody.”

- P1 and P4 went for the binder in no. 2. 50 sec and 1 min 40 to find the page.

- They read the code off the display as “F fifteen”. They look for the number, not the words.

- Their words: top, bottom, the phone, patrol, chair, bullwheel, gate. Not: attendant, unloading area, communication line, stoppage.

- P6: “if I’m on the phone and somebody’s yelling I’m going to lose my place.”

- Getting to the first action matters. P1 timed himself last year: people start banging on the window in about a minute.
