# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-118-OD-02\_ROC\_HMI\_Operating\_Description\_v2.3.pdf

[Open the file](inputs/26-118-OD-02_ROC_HMI_Operating_Description_v2.3.pdf) · PDF, 216 KB

```
--- page 1 of 3 ---
Seybold Bridge Operations & Controls, Inc.    26-118-OD-02, HMI v2.3
ROC HMI Operating Description
Project 26-118, Remote Operations Center. HMI version 2.3, as passed at factory acceptance on 12 November 
2026.
1  The control room
The ROC runs four bascule bridges from two operator desks and one Shift Lead desk, day and night. Each operator 
desk normally has two bridges.
Bridge
Name
Desk
Leaves
Openings a day
BR-1
Tamarind Canal
1
2
8
BR-2
Little Palm Causeway West
1
2
10
BR-3
Little Palm Causeway East
2
2
10
BR-4
Commodore Road
2
1
8
Each operator desk has three touch displays (cameras on the left, Bridge Control in the center, Alarms and 
Overview on the right), a headset, a foot switch for the radio, a phone, and a hard-wired red E-STOP button. The 
tender house at each bridge keeps its full local console and a LOCAL/REMOTE key switch.
2  Bridge Control page
Figure 1. Bridge Control page with BR-2 selected and its leaves going up.
Both bridges on a desk share this one page. Touching a tab changes the banner, the buttons and the camera set to 
that bridge. Steps 1 to 10 unlock in order, and a step that is not ready is greyed out.

RAISE and LOWER are single touches. The leaf runs to the set angle, or to seated, with nobody touching 
anything.
Controls Engineering, L. Hollis, 1 Dec 2026     Page 1

--- page 2 of 3 ---
Seybold Bridge Operations & Controls, Inc.    26-118-OD-02, HMI v2.3

SPAN CLEAR needs a tick on each of the six span and sidewalk views. The camera server does not know 
whether a ticked view is live.

Both bridges can be in cycle together. While one is in a gate or lock step, or is waiting on a bypass request, 
the system holds the other still and takes no command for it.

On standby power the page shows STANDBY, leaf speed is halved and only one bridge can be in cycle.
3  Ways to stop
Control
What it stops
Getting going again
STOP on the page
Leaf motion on the selected bridge only. Leaf 
stops in about 1 second.
Touch RAISE or LOWER again.
Desk E-STOP
Cuts drive power on every bridge assigned to 
that desk.
Pull the button out. Shift Lead resets. 
Re-select the bridge. Repeat SPAN 
CLEAR.
Red mushroom at the 
bridge
Cuts drive power on that bridge, in LOCAL or 
REMOTE.
Twist out at the bridge, then as for 
the desk E-STOP.
4  Alarms and Overview page
Figure 2. Alarms and Overview page.
Priority
Meaning
Operator does
P1
People, vessel or bridge at risk now
Act at once. Finish before any other alarm.
P2
Cycle cannot go on, or soon will not
Act within the cycle
P3
For information or maintenance
Acknowledge when free, put on handover
The list is in time order, newest first. SILENCE stops the sound and nothing else. An alarm stays active until it is 
opened and ACK is touched. The Shift Lead can shelve a P2 or P3 alarm for up to 8 hours.
Controls Engineering, L. Hollis, 1 Dec 2026     Page 2

--- page 3 of 3 ---
Seybold Bridge Operations & Controls, Inc.    26-118-OD-02, HMI v2.3
5  When things are lost

Camera signal lost: the view goes black and a P1 alarm sounds. The alternate views card gives a substitute 
view where there is one.

Video frozen or late: no alarm. The clock in the corner of the view turns amber at 2 seconds behind and stops 
if the picture is frozen.

Link lost: after 5 seconds without data the bridge stops where it is and holds. The page shows LINK LOST. 
Gates and signals stay as they were. The bridge can only be moved from its local console, by a Local Standby 
Tender, who has 20 minutes to get there.

Radio failed: the RADIO button goes red. Use the call-out phone. The desk handheld reaches BR-1, BR-2 and 
BR-3 but not BR-4.

Control room has to be emptied: RELEASE ALL stops every cycle and offers all bridges to local control.
6  Shift Lead desk
Same pages as an operator desk, plus ASSIGN (which desk has which bridge, and maintenance tags), LOAD (cycles 
and alarms per operator over the last hour), BYPASS approvals, SHELVE, STORM and REPORTS. A bypass request 
times out after 120 seconds. The system will not assign a third bridge to a desk.
7  Training devices
HMI emulator. Runs on a training room PC, six seats. All operator and Shift Lead pages work, for one bridge at a 
time. Still pictures in place of video, no radio or horn sound. The trainer can trigger any P2 or P3 alarm, standby 
power and a bypass request from a side window.
ROC simulator. A full operator desk, one seat, in Room 114. Two bridges, moving video, sound, radio with the 
instructor as vessel. The instructor station can open the Shift Lead pages on the same desk. Build 2.3 can present 
the conditions below. Anything not listed is not in the build, and changes need a request to Controls Engineering.
Ref
Condition the instructor can set
S01
Vessel waiting in the channel, calling by radio or by horn, with choice of vessel type and behavior
S02
Requests at both bridges at once, including an emergency vessel or a road ambulance
S03
Person, cyclist or vehicle on the span, joint or sidewalk, entering at any step, with reaction time recorded
S04
Gate not showing down; gate struck by a vehicle
S05
Leaf stops part way, with a drive fault code
S06
Span lock not fully driven
S07
One or more cameras black
S08
Link to a bridge lost, with the instructor playing the standby tender
S09
Vessel strikes the fender or a leaf
S10
Desk E-STOP pressed, reset and restart
S11
Bypass request to or from the other desk, with good or bad reason
S12
Alarm burst, up to 20 alarms of mixed priority
S13
Bridge moved between desks, with the instructor as the other operator
S14
Control room evacuation and RELEASE ALL
S15
Storm order, STORM page, with the instructor as the standby tenders
Controls Engineering, L. Hollis, 1 Dec 2026     Page 3
```

## HF-OTA-031\_ROC\_Task\_Analysis\_RevC.xlsx

[Open the file](inputs/HF-OTA-031_ROC_Task_Analysis_RevC.xlsx) · Excel workbook, 18 KB

**Sheet: Tasks**

| ROC Operator Task Analysis |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Doc HF-OTA-031   Rev C   3 Dec 2026   Prepared: H. Foster   Project 26-118 Remote Operations Center |   |   |   |   |   |   |   |   |   |   |   |
| Task ID | Duty | Task | Done by | Where | How it is done at the local console today | How it is done at the ROC | How often | Per | Time limit (s) | Other bridge active at the same time? | Notes |
| A-01 | A Shift start | Sign in at the desk and take control of the assigned bridges | RBO, SL | Desk | None. Tender is at the bridge and the console is live. | Badge in, pick desk role, press TAKE CONTROL for each bridge, wait for green banner | 1 | shift |   | N |   |
| A-02 | A Shift start | Give and receive shift handover using the status board | RBO, SL | Voice | Verbal, plus paper tender log on clipboard | Verbal against the Overview page: open alarms, shelved alarms, tags, weather, waiting vessels | 2 | shift |   | N | Outgoing + incoming |
| A-03 | A Shift start | Check all cameras, bridge microphones and the intercom | RBO, SL | Desk | None. Direct view from tender house. | Step through 8 views per bridge, talk-back test on each mic, log result | 1 | shift |   | N |   |
| A-04 | A Shift start | Set up chair, displays, lighting and headset | RBO, SL | Desk | Stool and fixed console | Sit/stand desk, 3 displays, dimmable task light | 1 | shift |   | N | Desk card already drafted (HF) |
| A-05 | A Shift start | Read wind, tide and clearance for each bridge | RBO, SL | Desk | Wall anemometer and tide board | Weather strip on Overview page, same units (kt, ft) | 4 | shift |   | N |   |
| B-01 | B Vessel traffic | Watch the channel approaches for waiting vessels | RBO, SL | Desk | Out of the window, binoculars | Two channel cameras per bridge, pan/zoom, no binoculars | 12 | shift |   | Y |   |
| B-02 | B Vessel traffic | Answer an opening request on VHF Ch 9 | RBO, SL | Voice | One base radio, pick up mic and talk | Choose bridge on radio panel, then foot switch. Goes out from the chosen bridge only. | 7 | shift |   | Y |   |
| B-03 | B Vessel traffic | Acknowledge a horn request (one prolonged, one short) | RBO, SL | Desk | Heard directly, answered with the bridge horn pull | Heard through bridge mic on headset, answered with HORN panel | 2 | shift | 30 | Y | 30 s = 33 CFR 117 |
| B-04 | B Vessel traffic | Decide whether the draw schedule allows an opening now | RBO, SL | Voice | Posted schedule and clock | Posted schedule and clock. Schedule card is the same one. | 7 | shift |   | N |   |
| B-05 | B Vessel traffic | Refuse or delay an opening (five short blasts plus radio) | RBO, SL | Desk | Horn pull, five times, then radio | HORN panel, DANGER button sounds all five, then radio | 3 | month |   | Y |   |
| B-06 | B Vessel traffic | Give passage to a vessel or road vehicle in an emergency | RBO, SL | Voice | Radio or phone, tender decides | Radio or phone, operator decides. Same rule card. | 6 | year |   | N |   |
| B-07 | B Vessel traffic | Put simultaneous requests at two bridges in order | RBO, SL | Desk | None. One tender, one bridge. | Queue shown on Overview page, operator drags to set order and radios both vessels | 1 | shift |   | Y |   |
| C-01 | C Opening cycle | Select the right bridge and confirm the banner | RBO, SL | Desk | None. Console controls only the bridge it is in. | Touch bridge tab. Banner color and bridge name change, camera set follows. | 9 | shift |   | Y | Both bridges on a desk share one control page |
| C-02 | C Opening cycle | Make the PA announcement and start signals and bells | RBO, SL | Desk | PA mic, then signal rotary to RED | PA has recorded message (EN/ES). Touch START WARNING. | 9 | shift |   | N |   |
| C-03 | C Opening cycle | Lower oncoming gates, then off-going gates | RBO, SL | Desk | Two pairs of toggles, in order | Two buttons, in order. Second is greyed out until first pair is down. | 9 | shift |   | N |   |
| C-04 | C Opening cycle | Verify roadway, sidewalks and joint are clear of people and vehicles | RBO, SL | Desk | Looks out of three windows, walks to rail if unsure | Works through 6 camera views, ticks each, then SPAN CLEAR unlocks next step | 9 | shift |   | Y |   |
| C-05 | C Opening cycle | Pull the span locks | RBO, SL | Desk | Toggle to PULL, wait for two lamps | Touch PULL LOCKS, wait for two indicators | 9 | shift |   | N |   |
| C-06 | C Opening cycle | Raise the leaves to the angle the vessel needs | RBO, SL | Desk | Spring-return lever. Hold to raise; let go and the leaf stops. | Pick angle, touch RAISE once. Leaf keeps going to the set angle unless STOP is touched. | 9 | shift |   | Y |   |
| C-07 | C Opening cycle | Follow the vessel through and confirm the channel is clear | RBO, SL | Desk | Direct view | Channel cameras both sides. Blind spot under the fender at BR-2. | 9 | shift |   | Y |   |
| C-08 | C Opening cycle | Lower and seat the leaves | RBO, SL | Desk | Spring-return lever. Hold to lower; let go and the leaf stops. | Touch LOWER once. Leaf keeps going to seated unless STOP is touched. | 9 | shift |   | Y |   |
| C-09 | C Opening cycle | Drive locks, raise gates and release traffic | RBO, SL | Desk | Toggle, toggles, rotary, in order | Three buttons, in order | 9 | shift |   | N |   |
| C-10 | C Opening cycle | Complete the draw log entry | RBO, SL | Desk | Paper log | Times fill in by themselves. Operator adds vessel name, type and any delay. | 9 | shift |   | N |   |
| D-01 | D Alarms and faults | Silence, read and acknowledge alarms in priority order | RBO, SL | Desk | One button silences the buzzer and clears the lamp | SILENCE stops the sound only. Alarm stays active until it is opened and ACK is touched. | 5 | shift |   | Y |   |
| D-02 | D Alarms and faults | Deal with a gate that does not show down | RBO, SL | Desk | Looks at the gate, cycles toggle, tries again | GATE FAULT alarm, check gate camera, one retry allowed, then call Shift Lead | 2 | month |   | Y |   |
| D-03 | D Alarms and faults | Deal with a gate struck by a vehicle | RBO, SL | Desk | Sees it, stops, phones 911 and maintenance | Alarm or camera. Hold cycle, phone 911 and maintenance from desk. | 3 | year |   | Y |   |
| D-04 | D Alarms and faults | Deal with a leaf that stops part way | RBO, SL | Desk | Lamp panel, one reset, call maintenance | Drive page gives fault code, one reset allowed, call maintenance, warn vessel | 8 | year |   | Y |   |
| D-05 | D Alarms and faults | Request an interlock bypass | RBO, SL | Desk | Tender turns the bypass key alone | BYPASS request with reason. Shift Lead approves at own desk. Times out after 120 s. | 2 | month |   | N | See F-02 |
| D-06 | D Alarms and faults | Deal with a span lock that is not fully driven | RBO, SL | Desk | Lamp, re-drive, keep gates down | LOCK NOT DRIVEN alarm, one re-drive, keep gates down, call Shift Lead | 6 | year |   | Y |   |
| D-07 | D Alarms and faults | Clear the span with a camera out | RBO, SL | Desk | None | Black view. Use alternate view from the card, or stop the cycle and call the standby tender. | 2 | month |   | Y |   |
| D-08 | D Alarms and faults | Notice frozen or delayed video and stop relying on it | RBO, SL | Desk | None | Only cue is the corner clock: stops or turns amber. Picture still looks normal. | 1 | month |   | Y |   |
| D-09 | D Alarms and faults | Carry on with a failed radio using the backup phone and handheld | RBO, SL | Voice | Handheld in the tender house | Handheld at ROC does not reach BR-4. Use call-out phone and bridge PA. | 4 | year |   | Y |   |
| E-01 | E Emergencies | Stop leaf motion when a person or vehicle is on the span | RBO, SL | Desk | Let go of lever, or hit mushroom button. Stops this bridge. | Letting go does nothing. STOP on screen halts the selected bridge; desk E-STOP cuts drives on both bridges. | 3 | year | 3 | Y | 3 s from hazard in view |
| E-02 | E Emergencies | Handle loss of the link to a bridge and send the standby tender | RBO, SL | Desk | None | LINK LOST. Bridge holds position. Call out standby tender, radio vessels, do not re-select until told. | 4 | year |   | Y |   |
| E-03 | E Emergencies | Deal with a vessel striking the bridge or fender | RBO, SL | Desk | Felt and seen. Stop, call, inspect. | May only be seen on camera. STOP, keep traffic off, start call list, send standby tender. | 1 | year |   | Y |   |
| E-04 | E Emergencies | Make the emergency calls (911, Coast Guard, County duty officer) | RBO, SL, LST | Voice | Call list by the phone | Same call list, same wording | 4 | year |   | N |   |
| E-05 | E Emergencies | Restart a bridge after an emergency stop | RBO, SL | Desk | Twist the mushroom out and carry on with the lever | Pull out E-STOP, Shift Lead resets at own desk, re-select bridge, repeat SPAN CLEAR | 4 | year |   | Y |   |
| E-06 | E Emergencies | Run a bridge on standby power | RBO, SL | Desk | Generator starts itself, operate slowly | Generator starts itself. Page shows STANDBY, leaf speed is halved, one bridge at a time. | 6 | year |   | N |   |
| E-07 | E Emergencies | Leave the control room and pass bridges to local control | RBO, SL | Desk | None | Stop cycles, RELEASE ALL, call out standby tenders, take grab bag, muster at lobby | 1 | year |   | Y |   |
| F-01 | F Shift Lead | Move bridges between desks and keep each operator at two or fewer | SL | Desk | None | ASSIGN page. Drag bridge to desk, both operators confirm. | 1 | shift |   | Y |   |
| F-02 | F Shift Lead | Check and approve or refuse an interlock bypass | SL | Desk | None. Tender acted alone. | Open request, check camera and fault page, APPROVE or REFUSE within 120 s | 6 | month |   | Y | See D-05 |
| F-03 | F Shift Lead | Watch operator load and fatigue and call breaks | SL | Voice | None | Load bar on Shift Lead page, plus watching and asking | 4 | shift |   | N |   |
| F-04 | F Shift Lead | Shelve a nuisance alarm and bring it back | SL | Desk | None | SHELVE with reason, 8 h limit, shows on handover | 3 | month |   | N |   |
| F-05 | F Shift Lead | Put a bridge on maintenance tag and take it off | SL | Desk | Paper tag on the lever | TAG on Assign page blocks all commands. Paper tag still hung at the bridge. | 3 | month |   | N |   |
| F-06 | F Shift Lead | Export the monthly opening report | SL | Desk | Typed up from paper logs | REPORTS page, pick month, export | 1 | month |   | N |   |
| F-07 | F Shift Lead | Order and track storm lock-down of the bridges | SL | Desk | Each tender locks down own bridge on phone order | STORM page checklist per bridge, standby tender confirms by phone | 2 | year |   | N |   |
| G-01 | G Local standby | Accept a call-out and report in from the bridge | LST | Voice | None | Phone app accept, call ROC on arrival. 20 min to arrive. | 1 | month |   | N |   |
| G-02 | G Local standby | Take local control with the LOCAL/REMOTE key switch | LST | Bridge | None | Call ROC, agree who has control, turn key, read back lamp | 1 | month |   | N |   |
| G-03 | G Local standby | Run a full opening from the local console | LST | Bridge | Full local sequence | Not changed. Same console, same steps. | 1 | month |   | N |   |
| G-04 | G Local standby | Hand control back to the ROC | LST | Bridge | None | Seat and lock span, call ROC, turn key to REMOTE, wait for ROC read-back | 1 | month |   | N |   |
| G-05 | G Local standby | Move a leaf with the auxiliary drive | LST | Bridge | Disconnect main drive, clutch in aux motor, inch | Not changed | 2 | year |   | N |   |
| G-06 | G Local standby | Control road traffic by hand when gates are out | LST | Bridge | Vest, flag, cones per card | Not changed | 4 | year |   | N |   |
| G-07 | G Local standby | Lock a bridge down for a storm | LST | Bridge | Seat, drive locks, chain gates, sandbag, isolate | Same work, then turn key to LOCAL and phone the Shift Lead | 2 | year |   | N |   |

**Sheet: SME ratings**

| SME ratings, workshop of 17 Nov 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D = how hard to do right (1 easy, 5 very hard).  I = how bad if done wrong (1 nuisance, 5 could kill or sink). |   |   |   |   |   |   |   |   |   |   |   |
| Task ID | Task | D S1 | D S2 | D S3 | D S4 | D S5 | I S1 | I S2 | I S3 | I S4 | I S5 |
| A-01 | Sign in at the desk and take control of the assigned bridges | 3 | 2 | 2 | 1 | 2 | 3 | 4 | 3 | 4 | 4 |
| A-02 | Give and receive shift handover using the status board | 2 | 3 | 1 | 3 | 2 | 3 | 4 | 2 | 4 | 2 |
| A-03 | Check all cameras, bridge microphones and the intercom | 3 | 3 | 3 | 3 | 4 | 4 | 5 | 4 | 5 | 4 |
| A-04 | Set up chair, displays, lighting and headset | 2 | 1 | 2 | 1 | 1 | 3 | 2 | 3 | 2 | 2 |
| A-05 | Read wind, tide and clearance for each bridge | 2 | 1 | 1 | 1 | 2 | 2 | 4 | 4 | 3 | 2 |
| B-01 | Watch the channel approaches for waiting vessels | 4 | 2 | 3 | 3 | 3 | 4 | 4 | 3 | 2 | 2 |
| B-02 | Answer an opening request on VHF Ch 9 | 3 | 2 | 3 | 4 | 2 | 3 | 2 | 4 | 3 | 4 |
| B-03 | Acknowledge a horn request (one prolonged, one short) | 3 | 4 | 2 | 3 | 4 | 4 | 3 | 3 | 3 | 4 |
| B-04 | Decide whether the draw schedule allows an opening now | 3 | 2 | 3 | 3 | 3 | 2 | 3 | 2 | 3 | 3 |
| B-05 | Refuse or delay an opening (five short blasts plus radio) | 2 | 2 | 2 | 2 | 3 | 5 | 3 | 4 | 4 | 4 |
| B-06 | Give passage to a vessel or road vehicle in an emergency | 3 | 4 | 4 | 2 | 3 | 3 | 5 | 3 | 4 | 4 |
| B-07 | Put simultaneous requests at two bridges in order | 3 | 3 | 2 | 4 | 3 | 5 | 3 | 5 | 4 | 3 |
| C-01 | Select the right bridge and confirm the banner | 2 | 1 | 2 | 3 | 2 | 5 | 5 | 5 | 5 | 4 |
| C-02 | Make the PA announcement and start signals and bells | 2 | 3 | 1 | 2 | 1 | 5 | 4 | 4 | 4 | 4 |
| C-03 | Lower oncoming gates, then off-going gates | 2 | 2 | 3 | 1 | 1 | 4 | 5 | 5 | 4 | 4 |
| C-04 | Verify roadway, sidewalks and joint are clear of people and vehicles | 3 | 3 | 3 | 2 | 3 | 4 | 4 | 5 | 5 | 5 |
| C-05 | Pull the span locks | 1 | 2 | 1 | 2 | 2 | 4 | 4 | 3 | 5 | 5 |
| C-06 | Raise the leaves to the angle the vessel needs | 1 | 3 | 2 | 3 | 2 | 5 | 5 | 5 | 5 | 4 |
| C-07 | Follow the vessel through and confirm the channel is clear | 3 | 4 | 3 | 2 | 4 | 5 | 5 | 4 | 3 | 4 |
| C-08 | Lower and seat the leaves | 3 | 3 | 3 | 2 | 2 | 5 | 5 | 5 | 5 | 5 |
| C-09 | Drive locks, raise gates and release traffic | 3 | 1 | 2 | 1 | 2 | 5 | 5 | 3 | 3 | 4 |
| C-10 | Complete the draw log entry | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 3 | 2 | 3 |
| D-01 | Silence, read and acknowledge alarms in priority order | 2 | 2 | 2 | 2 | 1 | 5 | 5 | 4 | 4 | 3 |
| D-02 | Deal with a gate that does not show down | 4 | 3 | 4 | 3 | 2 | 3 | 4 | 4 | 4 | 4 |
| D-03 | Deal with a gate struck by a vehicle | 2 | 4 | 3 | 4 | 3 | 4 | 3 | 4 | 4 | 3 |
| D-04 | Deal with a leaf that stops part way | 3 | 3 | 5 | 4 | 5 | 3 | 5 | 4 | 4 | 3 |
| D-05 | Request an interlock bypass | 4 | 3 | 3 | 3 | 3 | 5 | 5 | 5 | 5 | 5 |
| D-06 | Deal with a span lock that is not fully driven | 3 | 4 | 2 | 2 | 3 | 5 | 5 | 5 | 5 | 5 |
| D-07 | Clear the span with a camera out | 5 | 3 | 3 | 4 | 4 | 5 | 5 | 5 | 5 | 5 |
| D-08 | Notice frozen or delayed video and stop relying on it | 3 | 3 | 3 | 2 | 2 | 5 | 5 | 5 | 4 | 5 |
| D-09 | Carry on with a failed radio using the backup phone and handheld | 3 | 3 | 4 | 3 | 4 | 3 | 4 | 4 | 2 | 3 |
| E-01 | Stop leaf motion when a person or vehicle is on the span | 2 | 1 | 2 | 2 | 2 | 5 | 5 | 5 | 4 | 5 |
| E-02 | Handle loss of the link to a bridge and send the standby tender | 3 | 5 | 3 | 4 | 4 | 5 | 5 | 5 | 4 | 5 |
| E-03 | Deal with a vessel striking the bridge or fender | 5 | 4 | 3 | 4 | 5 | 5 | 5 | 5 | 5 | 5 |
| E-04 | Make the emergency calls (911, Coast Guard, County duty officer) | 2 | 2 | 3 | 1 | 3 | 5 | 5 | 5 | 5 | 5 |
| E-05 | Restart a bridge after an emergency stop | 3 | 2 | 4 | 3 | 4 | 4 | 4 | 4 | 4 | 5 |
| E-06 | Run a bridge on standby power | 4 | 2 | 3 | 4 | 3 | 3 | 3 | 3 | 4 | 4 |
| E-07 | Leave the control room and pass bridges to local control | 3 | 3 | 3 | 3 | 3 | 5 | 5 | 5 | 4 | 5 |
| F-01 | Move bridges between desks and keep each operator at two or fewer | 3 | 3 | 3 | 3 | 2 | 3 | 4 | 4 | 4 | 4 |
| F-02 | Check and approve or refuse an interlock bypass | 5 | 4 | 4 | 5 | 4 | 4 | 4 | 5 | 5 | 5 |
| F-03 | Watch operator load and fatigue and call breaks | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 2 | 4 | 3 |
| F-04 | Shelve a nuisance alarm and bring it back | 3 | 2 | 3 | 3 | 2 | 4 | 4 | 5 | 3 | 4 |
| F-05 | Put a bridge on maintenance tag and take it off | 2 | 3 | 2 | 2 | 2 | 5 | 5 | 5 | 5 | 5 |
| F-06 | Export the monthly opening report | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 |
| F-07 | Order and track storm lock-down of the bridges | 2 | 3 | 3 | 4 | 3 | 5 | 5 | 5 | 5 | 4 |
| G-01 | Accept a call-out and report in from the bridge | 1 | 1 | 1 | 1 | 2 | 4 | 3 | 3 | 2 | 4 |
| G-02 | Take local control with the LOCAL/REMOTE key switch | 4 | 2 | 3 | 3 | 3 | 5 | 5 | 5 | 5 | 5 |
| G-03 | Run a full opening from the local console | 3 | 4 | 4 | 3 | 2 | 5 | 5 | 4 | 5 | 5 |
| G-04 | Hand control back to the ROC | 2 | 2 | 1 | 2 | 1 | 3 | 4 | 4 | 4 | 4 |
| G-05 | Move a leaf with the auxiliary drive | 3 | 5 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 4 |
| G-06 | Control road traffic by hand when gates are out | 3 | 4 | 3 | 3 | 4 | 4 | 4 | 4 | 3 | 4 |
| G-07 | Lock a bridge down for a storm | 3 | 2 | 3 | 3 | 2 | 5 | 5 | 5 | 5 | 5 |

**Sheet: Notes**

| Item | Meaning |
|---|---|
| Done by | RBO = Remote Bridge Operator. SL = Shift Lead. LST = Local Standby Tender. Shift Leads relieve the desks, so they carry every RBO task as well as their own. |
| Where | Desk = ROC workstation. Voice = radio, phone or face to face, no bridge controls. Bridge = at the bridge itself. |
| How often / Per | Expected count for one person in that role. A shift is 12 hours and a person works 12 shifts a month. |
| Time limit | Filled in only where the task has a hard limit. |
| Other bridge active at the same time? | Y = another bridge can be moving or need attention while this task is being done. N = the system holds the other bridge, or the task is done apart from any opening. |
| SME raters | S1 and S2 senior tenders, S3 shift lead (E. Marshall), S4 controls engineer (L. Hollis), S5 operations (W. Perkins). |
| Rev history | A 14 Sep 2026 first issue.  B 26 Oct 2026 added Local Standby tasks (G).  C 3 Dec 2026 updated ROC steps to HMI v2.3, added SME ratings. |
| Not in this analysis | Maintenance technicians. Their tasks are in HF-OTA-033. |

## HF-PRO-014\_Training\_Requirements\_Analysis\_Rev4.docx

[Open the file](inputs/HF-PRO-014_Training_Requirements_Analysis_Rev4.docx) · Word document, 40 KB

Procedure HF-PRO-014, Rev 4, effective 8 June 2026. Use it whenever a new or changed operator interface goes to people who will run it. It takes a task analysis and turns it into training requirements that the Training group can build courses from.

#### 1 Inputs

- Task analysis for the interface, with subject expert (SME) ratings.

- Walkthrough or usability trial results, if there are any.

- Operating description of the interface and of the training devices.

- Staffing roster.

- Contract conditions that touch training or qualification.

#### 2 Training category

Every task in the analysis gets one category, set from its difficulty, importance and frequency.

##### 2.1 Difficulty and importance

Take the median of the SME ratings.

| **Median** | **Difficulty** | **Importance** |
|------------|----------------|----------------|
| 4 or 5     | Difficult      | Critical       |
| 3          | Moderate       | Important      |
| 1 or 2     | Easy           | Minor          |

What people did counts for more than what we thought they would do. Where a task was run in a walkthrough, work out the first-try success rate. A success is correct, without help, and inside the time limit if the task has one. Leave out anyone who did not run the task. If the rate is under 80 percent, the task is Difficult whatever the SMEs said. A good rate does not lower an SME rating.

##### 2.2 Frequency

High is 4 or more times a month for one person. Moderate is 1 up to 4. Low is less than once a month.

##### 2.3 Category table

| **Importance** | **Difficulty** | **Low frequency** | **Moderate frequency** | **High frequency** |
|----------------|----------------|-------------------|------------------------|--------------------|
| Critical       | Difficult      | OT                | OT                     | OT                 |
| Critical       | Moderate       | OT                | T                      | T                  |
| Critical       | Easy           | T                 | T                      | T                  |
| Important      | Difficult      | OT                | T                      | T                  |
| Important      | Moderate       | T                 | T                      | T                  |
| Important      | Easy           | T                 | B                      | B                  |
| Minor          | Difficult      | T                 | B                      | B                  |
| Minor          | Moderate       | B                 | B                      | B                  |
| Minor          | Easy           | B                 | B                      | B                  |

OT is overtrain: practice past the point of getting it right, then refresh. T is train and check. B is brief only.

#### 3 Transfer from the old interface

Compare the old way and the new way of doing each task and give it a transfer code.

| **Code**    | **Meaning**                                                                                                              |
|-------------|--------------------------------------------------------------------------------------------------------------------------|
| Same        | The old way still works, step for step.                                                                                  |
| Modified    | Same goal, different controls, displays or steps. Old habits slow the person down but do not mislead.                    |
| New         | The person did not do this before.                                                                                       |
| Conflicting | An old habit carried over to the new interface does something different, or does nothing, and the person may not notice. |

A Conflicting task is never below T. Its objective names the old habit, and its practice includes a trial that tempts the person to use it.

#### 4 Training device

Go down the list and stop at the first line that fits.

| **Line** | **If the task is**                                                                                                  | **Device**                        |
|----------|---------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| 1        | Category B                                                                                                          | M1 Briefing or read-and-sign      |
| 2        | Done at the equipment site                                                                                          | M5 Hands-on at the site           |
| 3        | Category OT, or Conflicting, or has a time limit of 10 s or less, or can happen while a second unit is in operation | M4 Full-task simulator            |
| 4        | Done at the operator workstation                                                                                    | M3 Interface emulator (part-task) |
| 5        | Anything else                                                                                                       | M2 Classroom or online lesson     |

List what the simulator must be able to present so that every M4 task can be practiced. Check the list against the simulator as delivered and say what is missing.

#### 5 Standard

- B: read and sign.

- T: two correct trials in a row without help.

- OT: three correct trials in a row without help, at least one of them under added load (second unit in operation, radio traffic or live road traffic, whichever fits).

- Where the task has a time limit, every counted trial is inside it.

#### 6 Refresher

| **Category** | **Low frequency** | **Moderate or high frequency**               |
|--------------|-------------------|----------------------------------------------|
| OT           | Every 6 months    | Every 12 months                              |
| T            | Every 12 months   | None. Covered by the yearly requalification. |
| B            | None              | None                                         |

If a contract sets a shorter interval or a fixed date, the contract governs. Cite the clause.

#### 7 Planning time

Minutes for one trainee on one task. They include setup and debrief and are good enough for booking.

| **Category** | **M1** | **M2** | **M3** | **M4** | **M5** |
|--------------|--------|--------|--------|--------|--------|
| B            | 5      |        |        |        |        |
| T            |        | 10     | 15     | 20     | 30     |
| OT           |        |        |        | 40     | 45     |

The simulator has one seat, so simulator hours add up across trainees. A person whose console qualification is current on the first day of training is credited for tasks that are both Same and category T. They are still checked on them. A console qualification is good for 12 months. OT tasks are not credited.

#### 8 What to issue

##### 8.1 Training Requirements Matrix (Excel)

One row per task: task ID, task, role, SME medians, first-try success rate, difficulty, importance, frequency, category, transfer code with a short reason, device, standard, refresher interval with source, module, minutes. A second sheet gives hours by role and device, for one person and for everyone on the roster.

##### 8.2 Training Requirements Specification (Word)

Numbered requirements, written with "shall", each one checkable and each one traced to its tasks or contract clause. Six to ten pages is usual. Sections:

1.  Scope and roles

2.  Who the trainees are, and what they must hold before they start

3.  Modules, in teaching order, with the tasks, device and time in each

4.  Performance objectives: one for every OT task and every Conflicting task, giving conditions, action and standard

5.  Training device requirements

6.  Qualification for solo work

7.  Refresher and requalification

The document number is the project number followed by TRS or TRM. First issue is Rev A.

## MB-2024-07\_Exhibit\_F\_Remote\_Operation.pdf

[Open the file](inputs/MB-2024-07_Exhibit_F_Remote_Operation.pdf) · PDF, 27 KB

```
Contract MB-2024-07    Exhibit F
Exhibit F: Conditions for Remote Operation
Contract MB-2024-07, Operation and Maintenance of Movable Bridges. Amendment 3, 22 October 2026.
Contractor: Seybold Bridge Operations & Controls, Inc.   County representative: Gerald Barnes, Movable Bridge 
Section
The Contractor may operate bridges BR-1, BR-2, BR-3 and BR-4 from its Remote Operations Center from 15 March 
2027, subject to these conditions.
F.1  Staffing
F.1.1  No person shall control more than two bridges at one time.
F.1.2  A Shift Lead shall be on duty in the control room at all times.
F.1.3  A Local Standby Tender shall be able to reach any bridge within 20 minutes of call-out.
F.2  Qualification
F.2.1  Before working a desk alone, each person shall complete 10 supervised remote openings at each bridge 
they will control. At least 2 of the 10 shall be at night.
F.2.2  The final qualification check shall be done by someone who did not train that person.
F.2.3  Qualification lapses after 60 days without working a desk. It is restored by 2 supervised openings at each 
bridge and a repeat of the drills in F.3.1.
F.3  Drills
F.3.1  Each person qualified to work a desk shall complete an emergency stop drill and a loss-of-link drill at least 
every 3 months. The emergency stop shall be made within 3 seconds of the hazard coming into view.
F.3.2  Each Local Standby Tender shall run a full opening from the local console at each bridge at least every 6 
months.
F.3.3  Storm lock-down drills shall be completed by 1 June each year by every Shift Lead and Local Standby 
Tender.
F.4  Records
F.4.1  Training, qualification and drill records shall be kept for 3 years and shown to the County on request.
F.4.2  The Contractor shall send the County its training requirements for information before training starts.
Signed for the County: Gerald Barnes, 22 October 2026
Signed for the Contractor: William Perkins, Director of Operations, 26 October 2026
County Movable Bridge Section     Page 1
```

## ROC\_staffing\_roster\_2026-12-07.xlsx

[Open the file](inputs/ROC_staffing_roster_2026-12-07.xlsx) · Excel workbook, 7 KB

**Sheet: Roster**

| ROC staffing roster, positions from 15 Mar 2027 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Run by R. Sanchez, HR, 7 Dec 2026. Names left off on purpose, use IDs. |   |   |   |   |   |   |   |   |
| Emp ID | Job today | ROC position | Desk | Hired | Last local console qualification | Touchscreen or control system experience | First language | Comment |
| 1042 | Bridge Tender | RBO | Desk 1 | 2014-03-10 | 2026-05-12 | None | EN |   |
| 1057 | Bridge Tender | RBO | Desk 1 | 2015-08-24 | 2026-09-03 | None | ES |   |
| 1088 | Bridge Tender | RBO | Desk 1 | 2017-01-16 | 2026-04-21 | Some | EN |   |
| 1103 | Bridge Tender | RBO | Desk 1 | 2018-06-04 | 2025-10-14 | None | ES | Back from leave 30 Nov 2026 |
| 1121 | Bridge Tender | RBO | Desk 1 | 2019-02-11 | 2026-06-17 | Some | EN |   |
| 1160 | Bridge Tender | RBO | Desk 1 | 2021-09-20 | 2026-08-11 | Some | EN |   |
| 1214 | New hire | RBO | Desk 1 | 2026-11-30 |   | Daily | EN | From airport operations center |
| 1049 | Bridge Tender | RBO | Desk 2 | 2014-11-03 | 2026-03-26 | None | EN |   |
| 1076 | Bridge Tender | RBO | Desk 2 | 2016-05-09 | 2026-10-08 | None | ES |   |
| 1134 | Bridge Tender | RBO | Desk 2 | 2020-01-27 | 2025-12-02 | Some | EN | Requal was due 2 Dec, not done |
| 1171 | Bridge Tender | RBO | Desk 2 | 2022-04-18 | 2026-07-15 | Daily | ES |   |
| 1215 | New hire | RBO | Desk 2 | 2026-11-30 |   | Some | EN | Former deckhand |
| 1218 | New hire | RBO | Desk 2 | 2026-12-07 |   | None | ES |   |
| 1011 | Lead Tender | SL | All | 2009-07-13 | 2026-05-28 | Some | EN |   |
| 1019 | Lead Tender | SL | All | 2011-10-03 | 2026-02-19 | None | EN |   |
| 1036 | Lead Tender | SL | All | 2013-04-22 | 2026-09-22 | Some | ES |   |
| 1094 | Bridge Tender | SL | All | 2017-08-07 | 2026-06-30 | Daily | EN | Promoted 1 Dec 2026 |
| 1062 | Bridge Tender | LST | All | 2015-12-14 | 2026-04-09 | None | EN |   |
| 1081 | Bridge Tender | LST | All | 2016-09-26 | 2026-08-27 | None | ES |   |
| 1110 | Bridge Tender | LST | All | 2018-10-15 | 2025-11-18 | None | EN | Was on light duty Nov |
| 1149 | Bridge Tender | LST | All | 2021-03-01 | 2026-10-20 | Some | EN |   |
| 1183 | Bridge Tender | LST | All | 2023-02-13 | 2026-07-29 | Some | ES |   |
| Desk 1 = BR-1 and BR-2.  Desk 2 = BR-3 and BR-4.  All = all four bridges. |   |   |   |   |   |   |   |   |

## ROC\_walkthrough\_trials\_Nov2026.csv

[Open the file](inputs/ROC_walkthrough_trials_Nov2026.csv) · CSV table, 10 KB

| session\_date | participant | task\_id | attempt | completed\_correctly | help\_given | time\_s | observer\_note |
|---|---|---|---|---|---|---|---|
| 2026-11-19 | P01 | A-01 | 1 | Y | N | 49.2 |   |
| 2026-11-19 | P01 | B-02 | 1 | Y | N | 17.3 |   |
| 2026-11-19 | P01 | B-07 | 1 | Y | N | 57.7 |   |
| 2026-11-19 | P01 | C-01 | 1 | Y | N | 6.7 |   |
| 2026-11-19 | P01 | C-03 | 1 | Y | N | 24.1 |   |
| 2026-11-19 | P01 | C-04 | 1 | N | N | 63.1 | Ticked view 3 without looking |
| 2026-11-19 | P01 | C-04 | 2 | Y | N | 27.9 | Retry after debrief |
| 2026-11-19 | P01 | C-05 | 1 | Y | N | 12.3 |   |
| 2026-11-19 | P01 | C-06 | 1 | N | N | 16.4 | Expected leaf to stop on release |
| 2026-11-19 | P01 | C-06 | 2 | Y | N | 8.2 | Retry after debrief |
| 2026-11-19 | P01 | C-08 | 1 | Y | N | 12.5 |   |
| 2026-11-19 | P01 | C-10 | 1 | Y | N | 43.0 |   |
| 2026-11-19 | P01 | D-01 | 1 | N | N | 28.7 | Silenced only |
| 2026-11-19 | P01 | D-01 | 2 | Y | N | 20.7 | Retry after debrief |
| 2026-11-19 | P01 | D-05 | 1 | Y | N | 61.9 |   |
| 2026-11-19 | P01 | D-07 | 1 | Y | N | 45.1 |   |
| 2026-11-19 | P01 | D-08 | 1 | N | N | 44.7 | Noticed amber clock, carried on |
| 2026-11-19 | P01 | D-08 | 2 | Y | N | 23.4 | Retry after debrief |
| 2026-11-19 | P01 | E-01 | 1 | Y | N | 4.5 |   |
| 2026-11-19 | P01 | E-01 | 2 | Y | N | 2.4 | Retry after debrief |
| 2026-11-19 | P01 | E-02 | 1 | N | N | 136.2 | Kept re-selecting the bridge |
| 2026-11-19 | P01 | E-02 | 2 | Y | N | 100.4 | Retry after debrief |
| 2026-11-19 | P01 | E-05 | 1 | Y | N | 82.4 |   |
| 2026-11-19 | P02 | A-01 | 1 | Y | N | 33.5 |   |
| 2026-11-19 | P02 | B-02 | 1 | Y | N | 15.3 |   |
| 2026-11-19 | P02 | B-07 | 1 | N | N | 74.1 | Lost track of first vessel |
| 2026-11-19 | P02 | B-07 | 2 | Y | N | 55.0 | Retry after debrief |
| 2026-11-19 | P02 | C-01 | 1 | Y | N | 5.0 |   |
| 2026-11-19 | P02 | C-03 | 1 | Y | N | 28.6 |   |
| 2026-11-19 | P02 | C-04 | 1 | N | N | 49.5 | Missed person at joint, view 5 |
| 2026-11-19 | P02 | C-04 | 2 | Y | N | 36.9 | Retry after debrief |
| 2026-11-19 | P02 | C-05 | 1 | Y | N | 8.9 |   |
| 2026-11-19 | P02 | C-06 | 1 | Y | N | 11.0 |   |
| 2026-11-19 | P02 | C-08 | 1 | Y | N | 9.2 |   |
| 2026-11-19 | P02 | C-10 | 1 | Y | N | 33.8 |   |
| 2026-11-19 | P02 | D-01 | 1 | N | N | 36.4 | Worked down list by time, not priority |
| 2026-11-19 | P02 | D-01 | 2 | Y | N | 18.8 | Retry after debrief |
| 2026-11-19 | P02 | D-05 | 1 | N | N | 103.6 | Request timed out |
| 2026-11-19 | P02 | D-05 | 2 | Y | N | 41.9 | Retry after debrief |
| 2026-11-19 | P02 | D-07 | 1 | N | N | 76.0 | Used wrong alternate view |
| 2026-11-19 | P02 | D-07 | 2 | Y | N | 53.0 | Retry after debrief |
| 2026-11-19 | P02 | D-08 | 1 | N | N | 43.5 | Did not notice, cleared span |
| 2026-11-19 | P02 | D-08 | 2 | Y | N | 19.4 | Retry after debrief |
| 2026-11-19 | P02 | E-01 | 1 | Y | N | 4.4 |   |
| 2026-11-19 | P02 | E-01 | 2 | Y | N | 1.7 | Retry after debrief |
| 2026-11-19 | P02 | E-02 | 1 | Y | N | 83.8 |   |
| 2026-11-19 | P02 | E-05 | 1 | Y | N | 63.4 |   |
| 2026-11-19 | P03 | A-01 | 1 | Y | N | 50.9 |   |
| 2026-11-19 | P03 | B-02 | 1 | Y | N | 12.5 |   |
| 2026-11-19 | P03 | B-07 | 1 | Y | N | 56.0 |   |
| 2026-11-19 | P03 | C-01 | 1 | N | N | 9.2 | Did not read banner, wrong bridge |
| 2026-11-19 | P03 | C-01 | 2 | Y | N | 6.8 | Retry after debrief |
| 2026-11-19 | P03 | C-03 | 1 | Y | N | 29.2 |   |
| 2026-11-19 | P03 | C-04 | 1 | Y | N | 33.4 |   |
| 2026-11-19 | P03 | C-05 | 1 | Y | N | 12.4 |   |
| 2026-11-19 | P03 | C-06 | 1 | Y | N | 10.6 |   |
| 2026-11-19 | P03 | C-08 | 1 | Y | N | 13.1 |   |
| 2026-11-19 | P03 | C-10 | 1 | Y | N | 38.7 |   |
| 2026-11-19 | P03 | D-01 | 1 | Y | N | 16.7 |   |

… (187 more rows in the original file)
