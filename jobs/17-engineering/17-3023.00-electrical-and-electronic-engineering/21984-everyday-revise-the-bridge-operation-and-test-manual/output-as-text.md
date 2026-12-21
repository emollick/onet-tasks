# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SCB-OTM-01\_Rev4\_Operation\_and\_Test\_Manual.docx

[Open the file](output/SCB-OTM-01_Rev4_Operation_and_Test_Manual.docx) · Word document, 310 KB

Biscayne Movable Bridge Services, Inc.

Miami, Florida

**Sabal Cut Causeway Bridge**

Operation and Test Manual

**Document SCB-OTM-01**

**Revision 4**

February 19, 2026

Sign-off

| **Role**         | **Name**                             | **Signature** | **Date** |
|------------------|--------------------------------------|---------------|----------|
| Prepared by      | G. Thomas, Electrical Technician     |               |          |
| Technical check  | R. Bell, Controls Engineer           |               |          |
| Approved for use | T. Peters, Bridge Operations Manager |               |          |

Controlled copies: control house desk, west motor control room, east motor control room, shop library.

**Revision history**

| **Rev** | **Date** | **What changed**                                                                                                                                                                                                                                                                                                  | **Sections**                                                                    |
|---------|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| 0       | 03/10/14 | First issue after electrical rehabilitation.                                                                                                                                                                                                                                                                      | All                                                                             |
| 1       | 09/22/16 | Interlock bypass rules added. Contacts updated.                                                                                                                                                                                                                                                                   | 5.6, App. C                                                                     |
| 2       | 05/07/19 | Alarm display AD-1 added. Generator test changed from no load to building load.                                                                                                                                                                                                                                   | 2.7, 6.8, 7                                                                     |
| 3       | 06/14/22 | Motor SM-E2 replaced, new baselines. Wind limit added. Test form reissued as Rev C.                                                                                                                                                                                                                               | 5.7, 6.5, 6.7, App. A, App. B                                                   |
| 4       | 02/19/26 | CM-25-03: span position encoders, new span drives, lock actuators, touchscreen HMI-1 and bypass key BK-4. New settings, interlocks I-8 and I-9, alarms, tests and baselines. Wind limit lowered to 35 mph. Generator cooldown, UPS, navigation lights, gate G3 and contacts updated. Test form reissued as Rev D. | 1.2, 1.5, 2.2, 2.3, 2.5 to 2.10, 3, 4.1 to 4.3, 5, 6, 7, App. A, App. B, App. C |

**Contents**

1 About this manual 4

1.1 Purpose 4

1.2 Related documents 4

1.3 Warnings, cautions and notes 4

1.4 Revising this manual 4

1.5 Abbreviations 5

2 System description 6

2.1 The bridge 6

2.2 Power 6

2.3 Span drives 6

2.4 Brakes 7

2.5 Span locks 7

2.6 Span position 7

2.7 PLC and control desk 8

2.8 Traffic signals and gates 8

2.9 Navigation lights, horn and radio 8

2.10 HMI-1 touchscreen 8

3 Settings 9

3.1 Span position 9

3.2 Span drives 9

3.3 Timers 10

3.4 Interlocks 10

4 Normal operation 11

4.1 Before every opening 11

4.2 Opening 11

4.3 Closing 11

4.4 If an opening is missed or cut short 11

4.5 Bridge log 11

5 Abnormal and emergency operation 12

5.1 Emergency stop 12

5.2 Loss of utility power 12

5.3 Drive fault and changing motors 12

5.4 Loss of span position 13

5.5 Moving a span lock by hand 13

5.6 Bypassing an interlock 14

5.7 High wind and hurricanes 14

5.8 Drive communication lost 14

5.9 Encoder and seated switch disagree 14

5.10 Loss of HMI-1 14

6 Tests 15

6.1 Test schedule 15

6.2 Before you test 15

6.3 Emergency stop and interlocks 15

6.4 Span position 15

6.5 Motor current and run time 16

6.6 Span locks 16

6.7 Insulation resistance 16

6.8 Generator and transfer switch 17

6.9 Encoder interlock and bypass key BK-4 17

7 Alarms 18

Appendix A Monthly test form 20

Appendix B System change and test log 21

Appendix C Contacts 22

#### 1 About this manual

##### 1.1 Purpose

This manual tells bridge tenders how to run the Sabal Cut Causeway Bridge and tells electrical technicians how to test it. It covers the electrical and control equipment. Structural inspection, lubrication and painting are covered elsewhere.

Sections 4, 5 and 7 are written for the tender on shift. Sections 3 and 6 are written for the electrical technician. Both should know Section 2.

##### 1.2 Related documents

Table 1-1 Related documents

| **Number** | **Title**                                | **Rev** |
|------------|------------------------------------------|---------|
| SCB-E-101  | Single line diagram, 480 V               | 5       |
| SCB-E-104  | Span drive power and control             | 5       |
| SCB-E-107  | Span lock power and control              | 3       |
| SCB-E-109  | Span position and limit switches         | 2       |
| SCB-E-112  | PLC-1 input and output list              | 7       |
| VM-026     | Automatic transfer switch, vendor manual | C       |
| VM-031     | Torvane TX6 drive, vendor manual         | A       |
| VM-032     | Absolute encoder, vendor manual          | A       |
| VM-033     | Lock actuator, vendor manual             | A       |
| VM-034     | HMI-1 touchscreen, vendor manual         | A       |
| SWP-03     | Lockout and tagout                       | 7       |
| SWP-11     | Work over water                          | 3       |

##### 1.3 Warnings, cautions and notes

- **Warning**: a person can be hurt or killed.

- **Caution**: equipment can be damaged.

- **Note**: something that helps the work go right.

A warning or caution always comes before the step it applies to.

##### 1.4 Revising this manual

- Revision 0 up in whole numbers. The revision and date appear on the cover and in the footer of every page.

- Add a line to the revision history that says what changed and lists the sections.

- Mark each changed or new paragraph with a bar in the left margin. For a table or figure, put the bar beside its title. Take out the bars left from the revision before.

- Remove text that no longer applies. Do not strike it through.

- Keep section numbers as they are, because the test form and the work orders refer to them. A new subject goes at the end of its section.

- Alarm numbers, interlock numbers and timer numbers are never used twice. Take retired ones out of the table and leave the gap.

- When the contents of form SCB-F-12 change, the form takes the next letter. It must print on one page.

##### 1.5 Abbreviations

| **Short form** | **Meaning**                           | **Short form** | **Meaning**                       |
|----------------|---------------------------------------|----------------|-----------------------------------|
| ATS            | Automatic transfer switch             | MB, MCB        | Motor brake, machinery brake      |
| BK             | Bypass keyswitch                      | MCR            | Motor control room (one per pier) |
| ENC            | Encoder, span position                | OT             | Open overtravel plunger switch    |
| FS             | Fully seated plunger switch           | PLC            | Programmable logic controller     |
| HMI            | Human-machine interface (touchscreen) | RIO            | Remote input and output rack      |
| LOTO           | Lockout and tagout                    | VFD            | Variable frequency drive          |

#### 2 System description

##### 2.1 The bridge

The Sabal Cut Causeway Bridge is a double-leaf trunnion bascule. The road runs east and west. The navigation channel runs north and south. The two leaves are called West and East, and they meet at mid-channel, where two span locks tie them together. The control house stands on the west pier. Each pier has a motor control room (MCR) below road level.

##### 2.2 Power

The bridge takes 480 V, three-phase utility service at the west pier. A 150 kW diesel generator and an automatic transfer switch (ATS) carry the whole bridge if the utility fails. The ATS starts the generator on its own, transfers the load within 10 seconds, and returns to the utility after the utility has been good for 30 minutes. After retransfer the generator runs unloaded for 5 minutes to cool, then stops.

##### 2.3 Span drives

Each leaf has two 40 hp, 460 V, 1,175 rpm span motors on a common gearbox. One motor moves the leaf while the other turns with it, unpowered. The motors take turns: motor 1 in odd months, motor 2 in even months.

Each motor has its own Torvane TX6 drive in the MCR on that pier. The drives talk to the PLC over the bridge network. The motor in use is chosen with the **MOTOR SELECT** button for that leaf on the Drives screen of HMI-1. The PLC takes the choice only when the leaf is stopped and its brakes are set (interlock I-9). Braking energy from a closing leaf goes to resistor banks on the MCR roof.

|     | **WARNING.** The drives hold a dangerous voltage after power is removed. Wait 15 minutes after opening the drive disconnect, then prove the DC bus dead with a meter before touching any terminal. |     |
|-----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|

Figure 2-1 Control system block diagram

(picture: Figure 2-1, control system block diagram: control desk, PLC-1, drives, locks, brakes, encoders, gates and plunger switches)

##### 2.4 Brakes

Each motor has a spring-set motor brake (MB-W1, MB-W2, MB-E1, MB-E2) and each gearbox has a machinery brake (MCB-W, MCB-E). The brakes release when the drive has proved torque and set when the leaf stops or power fails. Each brake has a switch for released and a switch for set. All brakes on a leaf must show released before the leaf moves.

##### 2.5 Span locks

Two lock bars, SL-N and SL-S, are carried on the tip of the west leaf and slide into sockets on the east leaf. Each bar is moved by a 2 hp self-contained lock actuator. Inductive proximity switches show drawn and driven. A normal stroke takes about 7 seconds. Each actuator has a hand lever and a hand crank for use when the motor will not run (Section 5.5). Pulling the lever from MOTOR to HAND opens a switch that stops the lock motor from starting.

##### 2.6 Span position

An absolute encoder on each trunnion shaft (ENC-W and ENC-E), driven through a 10 to 1 gear coupling, tells the PLC the angle of the leaf all the time, to 0.1°. An absolute encoder keeps its position through a power loss.

Near closed, near open, full open and soft overtravel are angles set in the PLC program. The PLC slows the leaf to creep speed at near open and near closed, and stops it at full open. Soft overtravel is just above full open and stops a leaf that has gone past it. The tender reads the angle of each leaf on the Span screen of HMI-1.

Two plunger switches on each leaf are separate from the encoders. The fully seated switch (FS) proves the leaf is down on its live load shoes. The open overtravel switch (OT) is at 76° and is wired straight into the drive enable circuit. It does not depend on the PLC or the encoder. Figure 2-2 shows the points and Table 3-1 gives the settings.

Figure 2-2 Span position points

(picture: Figure 2-2, span position points for the west and east leaves, as in Table 3-1)

Degree marks are painted on each rack at every 10° and at full open, with a pointer on the pier. They can be read from the pier walkway.

##### 2.7 PLC and control desk

PLC-1 in the control house runs the bridge. It reads remote racks RIO-W and RIO-E over the bridge network. The program in service is SCB_MAIN v4.1. A 3 kVA uninterruptible supply (UPS) carries the PLC, the desk and the radio for about 45 minutes.

The control desk has these controls:

- Pushbuttons for signals, gates (LOWER, RAISE), locks (DRAW, DRIVE), and span (RAISE, LOWER, STOP). Each is pressed once. With BK-4 on, SPAN RAISE and SPAN LOWER must be held (Section 5.4). The span buttons move both leaves together unless the leaf switch is turned to WEST or EAST.

- The EMERGENCY STOP mushroom button.

- Indicator lights for gates, locks, brakes and fully seated.

- HMI-1, a 15 in. touchscreen. See Section 2.10.

- Bypass keyswitches BK-1 (gates), BK-2 (locks), BK-3 (fully seated) and BK-4 (encoder: WEST, OFF, EAST). The four keys hang in the sealed key box. See Section 5.6.

##### 2.8 Traffic signals and gates

Traffic signals TS-1 (west approach) and TS-2 (east approach) hold road traffic. Four gates close the road: G1 and G2 on the west approach, G3 and G4 on the east approach. All four arms are 32 ft long. G1, G2 and G4 have aluminum arms with red lights. G3 has a fiberglass arm with red LED lights. A gate arm that is struck will break at the shear bolts.

##### 2.9 Navigation lights, horn and radio

Red channel lights show on the leaf tips when the leaves are down. They change to green when both leaves are fully open. The fender lights are red and are on from dusk to dawn. All navigation lights are sealed 120 V LED units. Each unit has two LED circuits, so one failed circuit does not darken a light. There are no lamps to change. Replace the whole unit. The air horn is worked from the desk. The marine radio stays on VHF channel 9, with channel 16 for distress.

##### 2.10 HMI-1 touchscreen

HMI-1 on the control desk has five screens:

- **Overview**: signals, gates, locks and leaves.

- **Span**: the angle of each leaf in large figures, and an encoder status tile for each leaf. The tile is green when the encoder is healthy.

- **Drives**: motor in use, speed, output current and fault code, with the **MOTOR SELECT** and **FAULT RESET** buttons.

- **Locks**: drawn and driven for each lock, and the last stroke time.

- **Alarms**: all active alarms, with **ACK** and the alarm history.

The pushbuttons do not go through HMI-1. If the screen goes dark, the bridge still runs from the pushbuttons and desk lights (Section 5.10).

#### 3 Settings

These are the settings the equipment is left at. Do not change one without a work order approved by the Controls Engineer.

##### 3.1 Span position

Table 3-1 Span position settings

| **Point**       | **Device**        | **West leaf** | **East leaf** | **What happens**                                    |
|-----------------|-------------------|---------------|---------------|-----------------------------------------------------|
| Fully seated    | FS plunger switch | 0.0°          | 0.0°          | Proves the leaf is down. Allows the locks to drive. |
| Near closed     | Encoder           | 8.0°          | 8.0°          | Closing: leaf slows to creep speed.                 |
| Near open       | Encoder           | 68.0°         | 67.5°         | Opening: leaf slows to creep speed.                 |
| Full open       | Encoder           | 74.0°         | 73.5°         | Leaf stops and brakes set. Channel lights go green. |
| Soft overtravel | Encoder           | 75.0°         | 74.5°         | PLC stops the leaf. Alarm A125 or A126.             |
| Overtravel      | OT plunger switch | 76°           | 76°           | Drops the drive enable. Brakes set.                 |

East leaf full open is set at 73.5° to keep the counterweight clear of the new cable tray. Do not set it to match the west leaf.

Encoder scaling is 227.56 counts per degree. Fully seated is 120,417 counts on the west leaf and 118,962 counts on the east leaf.

##### 3.2 Span drives

Table 3-2 Drive settings, all four drives

| **Setting**                                 | **Value**                                                    |
|---------------------------------------------|--------------------------------------------------------------|
| Full speed                                  | 60.0 Hz, 1,175 rpm at the motor, 1.0° per second at the leaf |
| Creep speed                                 | 15% of full speed (9.0 Hz)                                   |
| Acceleration time, zero to full speed       | 8.0 s                                                        |
| Deceleration time, full speed to zero       | 6.0 s                                                        |
| Motor full load current                     | 49.0 A                                                       |
| Current limit                               | 150%                                                         |
| Seating torque, held after FS makes         | 35% for 3 s                                                  |
| Fault auto-reset attempts                   | 0                                                            |
| Network address, W1 / W2 / E1 / E2          | 21 / 22 / 31 / 32                                            |
| DC bus discharge wait                       | 15 minutes                                                   |
| Nominal opening time, start to full open    | 95 s                                                         |
| Nominal closing time, start to fully seated | 106 s                                                        |

Nominal times are the average of the acceptance runs for both leaves, to the whole second.

##### 3.3 Timers

Table 3-3 Timers

| **No.** | **Timer**                            | **Setting** | **Where set** |
|---------|--------------------------------------|-------------|---------------|
| T-1     | Signals red before gates can lower   | 10 s        | PLC           |
| T-2     | Gate travel timeout                  | 20 s        | PLC           |
| T-3     | Lock travel timeout                  | 12 s        | PLC           |
| T-4     | Brake release timeout                | 3 s         | PLC           |
| T-5     | Span travel timeout                  | 140 s       | PLC           |
| T-6     | Utility failure to generator on load | 10 s        | ATS           |
| T-7     | Utility good before return           | 30 min      | ATS           |
| T-8     | Generator cooldown                   | 5 min       | ATS           |
| T-9     | Encoder signal loss                  | 0.5 s       | PLC           |
| T-10    | HMI communication loss               | 5 s         | PLC           |
| T-11    | Drive communication loss             | 2 s         | PLC           |

##### 3.4 Interlocks

Table 3-4 Interlocks

| **No.** | **This action**  | **Needs**                            | **Bypass** |
|---------|------------------|--------------------------------------|------------|
| I-1     | Lower gates      | Signals red for the T-1 time         | None       |
| I-2     | Draw locks       | All four gates down                  | BK-1       |
| I-3     | Raise span       | Both locks drawn                     | BK-2       |
| I-4     | Move a leaf      | All brakes on that leaf released     | None       |
| I-5     | Drive locks      | Both leaves fully seated             | BK-3       |
| I-6     | Raise gates      | Both locks driven                    | BK-2       |
| I-7     | Signals to green | All four gates up                    | BK-1       |
| I-8     | Move a leaf      | Encoder on that leaf healthy         | BK-4       |
| I-9     | Change motors    | That leaf stopped and its brakes set | None       |

#### 4 Normal operation

##### 4.1 Before every opening

1.  Look at the Alarms screen on HMI-1. If it shows a fault, go to Section 7 before you go further.

2.  Look at the Span screen. Both encoder tiles must be green and both leaves must read 0.0° (up to 0.3° either way is fine). If not, do not start the opening. Call the on-call electrician.

3.  Check the wind reading. See Section 5.7 for limits.

4.  Answer the vessel on VHF channel 9 and confirm its height and direction.

5.  Look at the road and both walkways on the cameras and from the window.

| **WARNING.** Do not start an opening until you have seen that the walkways on both leaves are clear. People stop on the leaves to fish and take pictures. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------|

##### 4.2 Opening

1.  Press **SIGNALS RED**. The flashers start. Wait for the 10-second timer.

2.  When traffic has stopped, press **GATES LOWER**. Watch each arm down. All four GATE DOWN lights come on.

3.  Look again at both leaves and walkways.

4.  Press **LOCKS DRAW**. The LOCK DRAWN lights come on in about 7 seconds.

5.  Sound the horn, one long and one short.

6.  Press **SPAN RAISE**. The brakes release and both leaves start up.

7.  Watch the leaf angles on the Span screen. The west leaf slows at 68.0° and stops at 74.0°. The east leaf slows at 67.5° and stops at 73.5°. A normal opening takes about 95 seconds.

8.  Check that the channel lights are green, then tell the vessel it can pass.

To hold the leaves at any angle, press **SPAN STOP**. Press **SPAN RAISE** or **SPAN LOWER** to go on.

##### 4.3 Closing

| **WARNING.** Keep your eyes on the channel while the leaves come down. Stop the span at once if a vessel moves back toward the opening. |
|-----------------------------------------------------------------------------------------------------------------------------------------|

1.  See that the vessel and anything in tow are clear of both leaves.

2.  Sound the horn, one long and one short.

3.  Press **SPAN LOWER**.

4.  Watch the leaf angles on the Span screen. The leaves slow at 8.0° and creep down to the shoes. A normal closing takes about 106 seconds.

5.  Check that both FULLY SEATED lights are on.

6.  Press **LOCKS DRIVE**. The LOCK DRIVEN lights come on in about 7 seconds.

7.  Press **GATES RAISE**. Watch each arm up.

8.  Press **SIGNALS GREEN**.

##### 4.4 If an opening is missed or cut short

If a leaf stops and no alarm shows, press **SPAN STOP**, wait 5 seconds and try once more. If it stops again, hold traffic, leave the gates down and call the on-call electrician.

##### 4.5 Bridge log

Write every opening in the bridge log: date, time gates down, time gates up, vessel name, wind, and tender initials. Write every alarm with its number and what you did. At shift change the two tenders read the open alarms together and both initial the log.

#### 5 Abnormal and emergency operation

##### 5.1 Emergency stop

Press EMERGENCY STOP if a person, vehicle or vessel is in danger. Both leaves stop and all brakes set. The gates and signals stay as they are.

1.  Keep road traffic stopped and warn vessels on VHF channel 9.

2.  Clear the danger.

3.  Pull the button out. Press **ACK** on the Alarms screen of HMI-1.

4.  Go on with SPAN RAISE or SPAN LOWER.

If someone is hurt, call 911 first, then the BMBS after-hours line at 305-555-0177.

##### 5.2 Loss of utility power

The brakes set and the leaves stop where they are. The generator starts and takes the load within 10 seconds. Alarm A010 shows. Press **ACK**, then go on with the opening or closing. Finish the opening under way. Do not start another until you have looked at the fuel level.

If the generator does not start, alarm A011 shows. Hold traffic and call the on-call electrician. The PLC, desk and radio stay up on the UPS for about 45 minutes.

When the utility has been good for 30 minutes the ATS returns the load. The generator runs on for 5 minutes to cool. This is normal.

##### 5.3 Drive fault and changing motors

A drive fault (A061 to A064) stops the leaf and sets its brakes. Everything below is done from the desk. Nobody has to go to the motor control room.

|     | **CAUTION.** Do not reset the same fault more than once. Repeated resets can destroy the drive. |     |
|-----|-------------------------------------------------------------------------------------------------|-----|

1.  Hold traffic. Press **SPAN STOP**.

2.  Write down the fault code from the Drives screen of HMI-1.

3.  Press **FAULT RESET** on the Drives screen one time.

4.  Try the move again.

5.  If the fault comes back, press **MOTOR SELECT** for that leaf on the Drives screen to choose the other motor. The PLC takes it only when the leaf is stopped with its brakes set.

6.  Finish the move with the other motor and call the on-call electrician.

##### 5.4 Loss of span position

Alarm A121 (west) or A122 (east) shows when the PLC loses the encoder signal or sees a jump that cannot be real. The leaf slows to a stop and its brakes set. It will not move again without key BK-4 (interlock I-8).

With BK-4 on, the leaf moves at creep speed only, and only while the span button is held. The span travel timer is off.

|     | **WARNING.** With BK-4 on, the PLC does not know where the leaf is. Going up, it will not stop at full open by itself. Only the OT switch at 76° is left. Never move the leaf without a person reading the painted marks to you on the radio. |     |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|

1.  Hold traffic. Warn the dispatcher that a full closing at creep speed takes a little over 8 minutes.

2.  Call the on-call electrician through the after-hours line at 305-555-0177. Get approval for the key and take it from the box as in Section 5.6.

3.  Put a second person with a radio on the pier walkway where they can read the painted marks on that leaf. Keep the radio open the whole time.

4.  Turn BK-4 to the failed leaf, WEST or EAST. Alarm A131 shows as a reminder. Set the leaf switch to the same leaf.

5.  Hold **SPAN LOWER** or **SPAN RAISE**. Let go and the leaf stops.

6.  Going down, hold until the FULLY SEATED light comes on. The FS switch stops the leaf.

7.  Going up, let go when the second person calls 70°.

8.  Turn BK-4 to OFF, return the key and write it in the bridge log as in Section 5.6.

9.  Do not start another opening until the encoder is repaired.

##### 5.5 Moving a span lock by hand

| **WARNING.** The lock machinery is over the water at the tip of the west leaf. Wear a life jacket and a harness (SWP-11). Have a second person on the walkway with a radio. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

1.  Confirm both leaves are fully seated and the gates are down.

2.  In the west MCR, open and lock out the lock disconnect, DS-SLN or DS-SLS (SWP-03).

3.  At the actuator, pull the hand lever from MOTOR to HAND. The lever is stiff. Push it all the way to the stop. This keeps the motor from starting.

4.  Take the crank from the clip on the cover and fit it in the socket on the end of the actuator.

5.  Turn counterclockwise to draw the lock or clockwise to drive it. A full stroke takes about 85 turns.

6.  See that the desk light and the Locks screen show drawn or driven. They work with the disconnect open, because the proximity switches have their own supply.

7.  Take off the crank and put it in its clip. Push the hand lever back to MOTOR, all the way to the stop.

8.  Remove the lockout and close the disconnect.

##### 5.6 Bypassing an interlock

A bypass keyswitch lets one step go ahead when a switch has failed but the equipment is really in position. A person must see the equipment with their own eyes before the key is turned.

The key box holds four keys: BK-1 (gates), BK-2 (locks), BK-3 (fully seated) and BK-4 (encoder). BK-4 is different from the others. It lets one leaf move at creep speed when its encoder has failed. Follow Section 5.4 when you use it.

|     | **WARNING.** Never use BK-2 to raise the span on the strength of a light alone. Raising against a driven lock will tear out the lock and can drop it on a vessel. |     |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|

1.  Call the after-hours line at 305-555-0177 and get approval from the Bridge Operations Manager or the on-call supervisor.

2.  Break the seal on the key box. Write the seal number in the bridge log.

3.  Have a second person look at the gate, lock or leaf and report by radio.

4.  Turn the key, do the one step, and turn the key back.

5.  Return the key. Write the time, the interlock number, the reason and both names in the log.

##### 5.7 High wind and hurricanes

Alarm A092 shows when the wind has held above 35 mph for 60 seconds. Do not open the bridge in sustained wind above 35 mph. If the leaves are already up, bring them down.

When the Coast Guard closes the port or the County orders an evacuation, the leaves stay down, the locks stay driven and the gates stay up. The electrician trips the span drive breakers and moves the portable radio to the control house.

##### 5.8 Drive communication lost

Alarm A066 (west) or A067 (east) shows when both drives on that leaf have dropped off the network. The leaf stops and its brakes set.

1.  Hold traffic and call the on-call electrician.

2.  Do not try the other motor. It does not help, because both drives on the leaf are off the network.

##### 5.9 Encoder and seated switch disagree

Alarm A123 (west) or A124 (east) shows when the FS switch is made but the angle is more than 1.0° from zero, or the other way around. The locks will not drive.

1.  Hold traffic and call the on-call electrician.

2.  Have a second person look at the shoes on that leaf and report by radio.

3.  If the leaf is seen to be down, BK-3 can be used to drive the locks. Follow Section 5.6.

##### 5.10 Loss of HMI-1

Alarm A005 is set when HMI-1 stops talking to the PLC. The pushbuttons and desk lights still work. Finish the opening from the pushbuttons, then call the on-call electrician. The alarm is in the history when the screen comes back.

#### 6 Tests

##### 6.1 Test schedule

Table 6-1 Test schedule

| **Section** | **Test**                           | **How often**                       | **Record on** |
|-------------|------------------------------------|-------------------------------------|---------------|
| 6.3         | Emergency stop and interlocks      | Monthly                             | SCB-F-12      |
| 6.4         | Span position                      | Monthly                             | SCB-F-12      |
| 6.5         | Motor current and run time         | Monthly, motor in use               | SCB-F-12      |
| 6.6         | Span locks                         | Monthly                             | SCB-F-12      |
| 6.7         | Insulation resistance              | Every 6 months, March and September | Work order    |
| 6.8         | Generator and transfer switch      | Monthly                             | SCB-F-12      |
| 6.9         | Encoder interlock I-8 and key BK-4 | Every 6 months, March and September | Work order    |

Test between openings, with a tender at the desk. Keep traffic stops under 8 minutes. Send the filled form to the shop the same day.

##### 6.2 Before you test

|     | **WARNING.** At a span drive, wait 15 minutes after opening the disconnect. Then measure across DC+ and DC- at the drive. Go on only when the reading is below 50 V. |     |
|-----|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|

1.  Tell the tender and the dispatcher what you will do and for how long.

2.  Check the last form and the bridge log for open alarms.

3.  For work inside an enclosure, follow SWP-03. Open and lock the disconnect, then prove it dead.

##### 6.3 Emergency stop and interlocks

1.  With the gates down and the locks drawn, raise both leaves to about 10°. Press EMERGENCY STOP. Both leaves must stop and all brakes set within 3 seconds.

2.  Reset, and bring the leaves down. While each leaf is moving, press **MOTOR SELECT** for it on the Drives screen. The change must be refused (interlock I-9).

3.  Check interlocks I-1 to I-7 in Table 3-4. Ask for the action when the needed condition is missing. The action must not start. Interlock I-8 is tested every 6 months (Section 6.9).

4.  Check that all four bypass keys are in the key box and that the box is sealed.

##### 6.4 Span position

1.  Test one leaf at a time. With the leaf seated, put the digital inclinometer on the machined pad on the north girder of the leaf, just channel-side of the trunnion. Zero it there. Stand clear before the leaf moves.

2.  With the leaf seated, write down the inclinometer reading and the HMI angle from the Span screen.

3.  Raise the leaf. Write down the HMI angle where slowdown starts. When the leaf stops at full open, write down the inclinometer reading and the HMI angle.

4.  Lower the leaf. Write down the HMI angle where slowdown starts, and the HMI angle when the FULLY SEATED light comes on.

5.  See that the FULLY SEATED light comes on only when the leaf is on its shoes.

6.  Check the readings. The HMI must be within 0.5° of the inclinometer at both points. Slowdown and full open must be within 0.5° of Table 3-1. The HMI must read 0.0° ± 0.3° when FS makes.

7.  Do the same on the other leaf.

If a reading is outside its limit, write a work order. Do not change the encoder zero or a setting without one (Section 3).

##### 6.5 Motor current and run time

1.  Test only when the wind is 10 mph or less.

2.  Open the Drives screen on HMI-1. Use the output current shown there for the motor in use. No clamp-on ammeter is needed.

3.  Raise the leaf. Read the current as the leaf passes 40°, at full speed. Time the opening from first movement to stop.

4.  Lower the leaf. Read the current as the leaf passes 40°. Time the closing from first movement to fully seated.

5.  Compare with Table 6-2.

Table 6-2 Motor current baselines at 40°, amperes

| **Motor** | **Opening baseline** | **Opening pass band** | **Closing baseline** | **Closing pass band** |
|-----------|----------------------|-----------------------|----------------------|-----------------------|
| SM-W1     | 24.6                 | 20.9 to 28.3          | 22.1                 | 18.8 to 25.4          |
| SM-W2     | 25.3                 | 21.5 to 29.1          | 22.6                 | 19.2 to 26.0          |
| SM-E1     | 23.8                 | 20.2 to 27.4          | 21.6                 | 18.4 to 24.8          |
| SM-E2     | 24.4                 | 20.7 to 28.1          | 22.1                 | 18.8 to 25.4          |

A baseline is the average of three acceptance runs in wind of 10 mph or less, to 0.1 A. The pass band is the baseline plus or minus 15%. Run time must be within 5 seconds of the nominal time in Table 3-2.

A high current in both directions points to a dragging brake or dry bearings. High current in one direction only points to a change in balance, such as water or debris in the counterweight pit.

##### 6.6 Span locks

1.  Draw and drive each lock three times with the leaves seated.

2.  Time each stroke from button to light. Each must take 8 seconds or less.

3.  Put a clamp-on ammeter on the motor leads at the starter in the west MCR and read the motor current. It must not be more than the nameplate current, 3.4 A. This current is not shown on HMI-1.

4.  Look at the proximity switches and their targets for damage and loose bolts. The gap is set at 0.20 in.

5.  Pull the hand lever to HAND, all the way to the stop, and press **LOCKS DRAW**. The motor must not start. Push the lever back to MOTOR. Do this on each lock.

##### 6.7 Insulation resistance

Test the four span motors and both lock motors with their cables.

| **CAUTION.** Never apply the insulation tester to a drive. Lift the motor leads at the drive output terminals first. The test voltage will destroy the output stage. |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|

|     | **CAUTION.** On a lock actuator, unplug the proximity switch connector before you put 500 V on the motor leads. The test voltage can damage the switches. |     |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-----|

1.  Lock out the motor. Follow the waiting time in Section 6.2 for a span drive.

2.  Lift the motor leads at the drive output terminals, or at the starter for a lock motor. Tie the three leads together. On a lock actuator, unplug the proximity switch connector.

3.  Apply 500 V DC between the leads and ground for 1 minute. Read the resistance in megohms.

4.  Measure the winding or frame temperature in °C.

5.  Discharge the leads to ground for at least 4 minutes before touching them.

6.  On a lock actuator, plug the proximity switch connector back in. Check that the LOCK DRAWN or LOCK DRIVEN light is right.

7.  Correct the reading to 40 °C and compare with Table 6-3.

Correction: **R40 = Rt × 0.5^((40 − T) / 10)**, where Rt is the reading in megohms and T is the winding temperature in °C.

Table 6-3 Insulation resistance baselines, corrected to 40 °C

| **Motor** | **Baseline, MΩ** | **Investigate below, MΩ** |
|-----------|------------------|---------------------------|
| SM-W1     | 252              | 126                       |
| SM-W2     | 221              | 110.5                     |
| SM-E1     | 224              | 112                       |
| SM-E2     | 353              | 176.5                     |
| SL-N      | 407              | 203.5                     |
| SL-S      | 382              | 191                       |

Baselines are to the nearest whole megohm. Investigate when a corrected reading is below half the baseline. Take the motor out of service if it is below 5 MΩ.

##### 6.8 Generator and transfer switch

1.  Check oil, coolant, battery charger and fuel. Fuel must be above 50%.

2.  Turn the ATS test switch to TEST. The generator must take the load within 10 seconds.

3.  Run on bridge load for 30 minutes. Make one full opening during the run.

4.  Read volts, hertz, oil pressure and coolant temperature at 25 minutes. Limits: 456 to 504 V, 59.0 to 61.0 Hz, above 40 psi, below 205 °F.

5.  Turn the switch back to AUTO. Check that the generator cools down for 5 minutes and stops.

##### 6.9 Encoder interlock and bypass key BK-4

Test every 6 months, with the insulation resistance test. Record it on the work order. Test one leaf at a time.

1.  Get approval for key BK-4 and take it from the box as in Section 5.6. Put a second person with a radio on the pier walkway in view of the leaf.

2.  With the gates down, both locks drawn and the leaf seated, set the leaf switch to the leaf under test.


… (the rest is in the original file)

## SCB-OTM-01\_Rev4\_Operation\_and\_Test\_Manual.pdf

[Open the file](output/SCB-OTM-01_Rev4_Operation_and_Test_Manual.pdf) · PDF, 684 KB

```
--- page 1 of 22 ---
Biscayne Movable Bridge Services, Inc.
Miami, Florida
Sabal Cut Causeway Bridge
Operation and Test Manual
Document SCB-OTM-01
Revision 4
February 19, 2026
Sign-off
Role
Name
Signature
Date
Prepared by
G. Thomas, Electrical Technician
Technical check
R. Bell, Controls Engineer
Approved for use
T. Peters, Bridge Operations Manager
Controlled copies: control house desk, west motor control room, east motor control room, shop library.

--- page 2 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
Revision history
Rev
Date
What changed
Sections
0
03/10/14
First issue after electrical rehabilitation.
All
1
09/22/16
Interlock bypass rules added. Contacts updated.
5.6, App. C
2
05/07/19
Alarm display AD-1 added. Generator test changed from no load to 
building load.
2.7, 6.8, 7
3
06/14/22
Motor SM-E2 replaced, new baselines. Wind limit added. Test form 
reissued as Rev C.
5.7, 6.5, 6.7, App. A, 
App. B
4
02/19/26
CM-25-03: span position encoders, new span drives, lock actuators, 
touchscreen HMI-1 and bypass key BK-4. New settings, interlocks I-8 
and I-9, alarms, tests and baselines. Wind limit lowered to 35 mph. 
Generator cooldown, UPS, navigation lights, gate G3 and contacts 
updated. Test form reissued as Rev D.
1.2, 1.5, 2.2, 2.3, 2.5 
to 2.10, 3, 4.1 to 4.3, 
5, 6, 7, App. A, App. 
B, App. C
Revision 4   February 19, 2026
Page 2 of 22

--- page 3 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
Contents
1  About this manual.................................................................................................................................................................4
1.1  Purpose..........................................................................................................................................................................4
1.2  Related documents........................................................................................................................................................4
1.3  Warnings, cautions and notes........................................................................................................................................4
1.4  Revising this manual......................................................................................................................................................4
1.5  Abbreviations..................................................................................................................................................................5
2  System description...............................................................................................................................................................6
2.1  The bridge......................................................................................................................................................................6
2.2  Power.............................................................................................................................................................................6
2.3  Span drives.................................................................................................................................................................... 6
2.4  Brakes............................................................................................................................................................................7
2.5  Span locks......................................................................................................................................................................7
2.6  Span position..................................................................................................................................................................7
2.7  PLC and control desk.....................................................................................................................................................8
2.8  Traffic signals and gates................................................................................................................................................8
2.9  Navigation lights, horn and radio....................................................................................................................................8
2.10  HMI-1 touchscreen.......................................................................................................................................................8
3  Settings..................................................................................................................................................................................9
3.1  Span position..................................................................................................................................................................9
3.2  Span drives.................................................................................................................................................................... 9
3.3  Timers.......................................................................................................................................................................... 10
3.4  Interlocks......................................................................................................................................................................10
4  Normal operation.................................................................................................................................................................11
4.1  Before every opening...................................................................................................................................................11
4.2  Opening........................................................................................................................................................................11
4.3  Closing......................................................................................................................................................................... 11
4.4  If an opening is missed or cut short............................................................................................................................. 11
4.5  Bridge log.....................................................................................................................................................................11
5  Abnormal and emergency operation.................................................................................................................................12
5.1  Emergency stop........................................................................................................................................................... 12
5.2  Loss of utility power......................................................................................................................................................12
5.3  Drive fault and changing motors.................................................................................................................................. 12
5.4  Loss of span position................................................................................................................................................... 13
5.5  Moving a span lock by hand.........................................................................................................................................13
5.6  Bypassing an interlock.................................................................................................................................................14
5.7  High wind and hurricanes.............................................................................................................................................14
5.8  Drive communication lost.............................................................................................................................................14
5.9  Encoder and seated switch disagree...........................................................................................................................14
5.10  Loss of HMI-1.............................................................................................................................................................14
6  Tests.....................................................................................................................................................................................15
6.1  Test schedule...............................................................................................................................................................15
6.2  Before you test.............................................................................................................................................................15
6.3  Emergency stop and interlocks....................................................................................................................................15
6.4  Span position................................................................................................................................................................15
6.5  Motor current and run time...........................................................................................................................................16
6.6  Span locks....................................................................................................................................................................16
6.7  Insulation resistance.................................................................................................................................................... 16
6.8  Generator and transfer switch......................................................................................................................................17
6.9  Encoder interlock and bypass key BK-4...................................................................................................................... 17
7  Alarms.................................................................................................................................................................................. 18
Appendix A  Monthly test form..............................................................................................................................................20
Appendix B  System change and test log.............................................................................................................................21
Appendix C  Contacts.............................................................................................................................................................22
Revision 4   February 19, 2026
Page 3 of 22

--- page 4 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
1  About this manual
1.1  Purpose
This manual tells bridge tenders how to run the Sabal Cut Causeway Bridge and tells electrical 
technicians how to test it. It covers the electrical and control equipment. Structural inspection, lubrication 
and painting are covered elsewhere.
Sections 4, 5 and 7 are written for the tender on shift. Sections 3 and 6 are written for the electrical 
technician. Both should know Section 2.
1.2  Related documents
Table 1-1  Related documents
Number
Title
Rev
SCB-E-101
Single line diagram, 480 V
5
SCB-E-104
Span drive power and control
5
SCB-E-107
Span lock power and control
3
SCB-E-109
Span position and limit switches
2
SCB-E-112
PLC-1 input and output list
7
VM-026
Automatic transfer switch, vendor manual
C
VM-031
Torvane TX6 drive, vendor manual
A
VM-032
Absolute encoder, vendor manual
A
VM-033
Lock actuator, vendor manual
A
VM-034
HMI-1 touchscreen, vendor manual
A
SWP-03
Lockout and tagout
7
SWP-11
Work over water
3
1.3  Warnings, cautions and notes
•
Warning: a person can be hurt or killed.
•
Caution: equipment can be damaged.
•
Note: something that helps the work go right.
A warning or caution always comes before the step it applies to.
1.4  Revising this manual
•
Revision 0 up in whole numbers. The revision and date appear on the cover and in the footer of 
every page.
•
Add a line to the revision history that says what changed and lists the sections.
•
Mark each changed or new paragraph with a bar in the left margin. For a table or figure, put the bar 
beside its title. Take out the bars left from the revision before.
•
Remove text that no longer applies. Do not strike it through.
•
Keep section numbers as they are, because the test form and the work orders refer to them. A new 
subject goes at the end of its section.
•
Alarm numbers, interlock numbers and timer numbers are never used twice. Take retired ones out of 
the table and leave the gap.
•
When the contents of form SCB-F-12 change, the form takes the next letter. It must print on one 
page.
Revision 4   February 19, 2026
Page 4 of 22

--- page 5 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
1.5  Abbreviations
Short form
Meaning
Short form
Meaning
ATS
Automatic transfer switch
MB, MCB
Motor brake, machinery brake
BK
Bypass keyswitch
MCR
Motor control room (one per pier)
ENC
Encoder, span position
OT
Open overtravel plunger switch
FS
Fully seated plunger switch
PLC
Programmable logic controller
HMI
Human-machine interface (touchscreen)
RIO
Remote input and output rack
LOTO
Lockout and tagout
VFD
Variable frequency drive
Revision 4   February 19, 2026
Page 5 of 22

--- page 6 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
2  System description
2.1  The bridge
The Sabal Cut Causeway Bridge is a double-leaf trunnion bascule. The road runs east and west. The 
navigation channel runs north and south. The two leaves are called West and East, and they meet at mid-
channel, where two span locks tie them together. The control house stands on the west pier. Each pier 
has a motor control room (MCR) below road level.
2.2  Power
The bridge takes 480 V, three-phase utility service at the west pier. A 150 kW diesel generator and an 
automatic transfer switch (ATS) carry the whole bridge if the utility fails. The ATS starts the generator on 
its own, transfers the load within 10 seconds, and returns to the utility after the utility has been good for 
30 minutes. After retransfer the generator runs unloaded for 5 minutes to cool, then stops.
2.3  Span drives
Each leaf has two 40 hp, 460 V, 1,175 rpm span motors on a common gearbox. One motor moves the 
leaf while the other turns with it, unpowered. The motors take turns: motor 1 in odd months, motor 2 in 
even months.
Each motor has its own Torvane TX6 drive in the MCR on that pier. The drives talk to the PLC over the 
bridge network. The motor in use is chosen with the MOTOR SELECT button for that leaf on the Drives 
screen of HMI-1. The PLC takes the choice only when the leaf is stopped and its brakes are set (interlock 
I-9). Braking energy from a closing leaf goes to resistor banks on the MCR roof.
WARNING. The drives hold a dangerous voltage after power is removed. Wait 15 minutes after opening the 
drive disconnect, then prove the DC bus dead with a meter before touching any terminal.
Figure 2-1  Control system block diagram
Revision 4   February 19, 2026
Page 6 of 22

--- page 7 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
2.4  Brakes
Each motor has a spring-set motor brake (MB-W1, MB-W2, MB-E1, MB-E2) and each gearbox has a 
machinery brake (MCB-W, MCB-E). The brakes release when the drive has proved torque and set when 
the leaf stops or power fails. Each brake has a switch for released and a switch for set. All brakes on a 
leaf must show released before the leaf moves.
2.5  Span locks
Two lock bars, SL-N and SL-S, are carried on the tip of the west leaf and slide into sockets on the east 
leaf. Each bar is moved by a 2 hp self-contained lock actuator. Inductive proximity switches show drawn 
and driven. A normal stroke takes about 7 seconds. Each actuator has a hand lever and a hand crank for 
use when the motor will not run (Section 5.5). Pulling the lever from MOTOR to HAND opens a switch that 
stops the lock motor from starting.
2.6  Span position
An absolute encoder on each trunnion shaft (ENC-W and ENC-E), driven through a 10 to 1 gear coupling, 
tells the PLC the angle of the leaf all the time, to 0.1°. An absolute encoder keeps its position through a 
power loss.
Near closed, near open, full open and soft overtravel are angles set in the PLC program. The PLC slows 
the leaf to creep speed at near open and near closed, and stops it at full open. Soft overtravel is just 
above full open and stops a leaf that has gone past it. The tender reads the angle of each leaf on the 
Span screen of HMI-1.
Two plunger switches on each leaf are separate from the encoders. The fully seated switch (FS) proves 
the leaf is down on its live load shoes. The open overtravel switch (OT) is at 76° and is wired straight into 
the drive enable circuit. It does not depend on the PLC or the encoder. Figure 2-2 shows the points and 
Table 3-1 gives the settings.
Figure 2-2  Span position points
Degree marks are painted on each rack at every 10° and at full open, with a pointer on the pier. They can 
be read from the pier walkway.
Revision 4   February 19, 2026
Page 7 of 22

--- page 8 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
2.7  PLC and control desk
PLC-1 in the control house runs the bridge. It reads remote racks RIO-W and RIO-E over the bridge 
network. The program in service is SCB_MAIN v4.1. A 3 kVA uninterruptible supply (UPS) carries the 
PLC, the desk and the radio for about 45 minutes.
The control desk has these controls:
•
Pushbuttons for signals, gates (LOWER, RAISE), locks (DRAW, DRIVE), and span (RAISE, LOWER, 
STOP). Each is pressed once. With BK-4 on, SPAN RAISE and SPAN LOWER must be held 
(Section 5.4). The span buttons move both leaves together unless the leaf switch is turned to WEST 
or EAST.
•
The EMERGENCY STOP mushroom button.
•
Indicator lights for gates, locks, brakes and fully seated.
•
HMI-1, a 15 in. touchscreen. See Section 2.10.
•
Bypass keyswitches BK-1 (gates), BK-2 (locks), BK-3 (fully seated) and BK-4 (encoder: WEST, OFF, 
EAST). The four keys hang in the sealed key box. See Section 5.6.
2.8  Traffic signals and gates
Traffic signals TS-1 (west approach) and TS-2 (east approach) hold road traffic. Four gates close the 
road: G1 and G2 on the west approach, G3 and G4 on the east approach. All four arms are 32 ft long. 
G1, G2 and G4 have aluminum arms with red lights. G3 has a fiberglass arm with red LED lights. A gate 
arm that is struck will break at the shear bolts.
2.9  Navigation lights, horn and radio
Red channel lights show on the leaf tips when the leaves are down. They change to green when both 
leaves are fully open. The fender lights are red and are on from dusk to dawn. All navigation lights are 
sealed 120 V LED units. Each unit has two LED circuits, so one failed circuit does not darken a light. 
There are no lamps to change. Replace the whole unit. The air horn is worked from the desk. The marine 
radio stays on VHF channel 9, with channel 16 for distress.
2.10  HMI-1 touchscreen
HMI-1 on the control desk has five screens:
•
Overview: signals, gates, locks and leaves.
•
Span: the angle of each leaf in large figures, and an encoder status tile for each leaf. The tile is 
green when the encoder is healthy.
•
Drives: motor in use, speed, output current and fault code, with the MOTOR SELECT and FAULT 
RESET buttons.
•
Locks: drawn and driven for each lock, and the last stroke time.
•
Alarms: all active alarms, with ACK and the alarm history.
The pushbuttons do not go through HMI-1. If the screen goes dark, the bridge still runs from the 
pushbuttons and desk lights (Section 5.10).
Revision 4   February 19, 2026
Page 8 of 22

--- page 9 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
3  Settings
These are the settings the equipment is left at. Do not change one without a work order approved by the 
Controls Engineer.
3.1  Span position
Table 3-1  Span position settings
Point
Device
West leaf
East leaf
What happens
Fully seated
FS plunger switch
0.0°
0.0°
Proves the leaf is down. Allows the locks to 
drive.
Near closed
Encoder
8.0°
8.0°
Closing: leaf slows to creep speed.
Near open
Encoder
68.0°
67.5°
Opening: leaf slows to creep speed.
Full open
Encoder
74.0°
73.5°
Leaf stops and brakes set. Channel lights go 
green.
Soft overtravel
Encoder
75.0°
74.5°
PLC stops the leaf. Alarm A125 or A126.
Overtravel
OT plunger switch
76°
76°
Drops the drive enable. Brakes set.
East leaf full open is set at 73.5° to keep the counterweight clear of the new cable tray. Do not set it to 
match the west leaf.
Encoder scaling is 227.56 counts per degree. Fully seated is 120,417 counts on the west leaf and 
118,962 counts on the east leaf.
3.2  Span drives
Table 3-2  Drive settings, all four drives
Setting
Value
Full speed
60.0 Hz, 1,175 rpm at the motor, 1.0° per second at the leaf
Creep speed
15% of full speed (9.0 Hz)
Acceleration time, zero to full speed
8.0 s
Deceleration time, full speed to zero
6.0 s
Motor full load current
49.0 A
Current limit
150%
Seating torque, held after FS makes
35% for 3 s
Fault auto-reset attempts
0
Network address, W1 / W2 / E1 / E2
21 / 22 / 31 / 32
DC bus discharge wait
15 minutes
Nominal opening time, start to full open
95 s
Nominal closing time, start to fully seated
106 s
Nominal times are the average of the acceptance runs for both leaves, to the whole second.
Revision 4   February 19, 2026
Page 9 of 22

--- page 10 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
3.3  Timers
Table 3-3  Timers
No.
Timer
Setting
Where set
T-1
Signals red before gates can lower
10 s
PLC
T-2
Gate travel timeout
20 s
PLC
T-3
Lock travel timeout
12 s
PLC
T-4
Brake release timeout
3 s
PLC
T-5
Span travel timeout
140 s
PLC
T-6
Utility failure to generator on load
10 s
ATS
T-7
Utility good before return
30 min
ATS
T-8
Generator cooldown
5 min
ATS
T-9
Encoder signal loss
0.5 s
PLC
T-10
HMI communication loss
5 s
PLC
T-11
Drive communication loss
2 s
PLC
3.4  Interlocks
Table 3-4  Interlocks
No.
This action
Needs
Bypass
I-1
Lower gates
Signals red for the T-1 time
None
I-2
Draw locks
All four gates down
BK-1
I-3
Raise span
Both locks drawn
BK-2
I-4
Move a leaf
All brakes on that leaf released
None
I-5
Drive locks
Both leaves fully seated
BK-3
I-6
Raise gates
Both locks driven
BK-2
I-7
Signals to green
All four gates up
BK-1
I-8
Move a leaf
Encoder on that leaf healthy
BK-4
I-9
Change motors
That leaf stopped and its brakes set
None
Revision 4   February 19, 2026
Page 10 of 22

--- page 11 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
4  Normal operation
4.1  Before every opening
1.
Look at the Alarms screen on HMI-1. If it shows a fault, go to Section 7 before you go further.
2.
Look at the Span screen. Both encoder tiles must be green and both leaves must read 0.0° (up to 
0.3° either way is fine). If not, do not start the opening. Call the on-call electrician.
3.
Check the wind reading. See Section 5.7 for limits.
4.
Answer the vessel on VHF channel 9 and confirm its height and direction.
5.
Look at the road and both walkways on the cameras and from the window.
WARNING. Do not start an opening until you have seen that the walkways on both leaves are clear. People 
stop on the leaves to fish and take pictures.
4.2  Opening
1.
Press SIGNALS RED. The flashers start. Wait for the 10-second timer.
2.
When traffic has stopped, press GATES LOWER. Watch each arm down. All four GATE DOWN 
lights come on.
3.
Look again at both leaves and walkways.
4.
Press LOCKS DRAW. The LOCK DRAWN lights come on in about 7 seconds.
5.
Sound the horn, one long and one short.
6.
Press SPAN RAISE. The brakes release and both leaves start up.
7.
Watch the leaf angles on the Span screen. The west leaf slows at 68.0° and stops at 74.0°. The east 
leaf slows at 67.5° and stops at 73.5°. A normal opening takes about 95 seconds.
8.
Check that the channel lights are green, then tell the vessel it can pass.
To hold the leaves at any angle, press SPAN STOP. Press SPAN RAISE or SPAN LOWER to go on.
4.3  Closing
WARNING. Keep your eyes on the channel while the leaves come down. Stop the span at once if a vessel 
moves back toward the opening.
1.
See that the vessel and anything in tow are clear of both leaves.
2.
Sound the horn, one long and one short.
3.
Press SPAN LOWER.
4.
Watch the leaf angles on the Span screen. The leaves slow at 8.0° and creep down to the shoes. A 
normal closing takes about 106 seconds.
5.
Check that both FULLY SEATED lights are on.
6.
Press LOCKS DRIVE. The LOCK DRIVEN lights come on in about 7 seconds.
7.
Press GATES RAISE. Watch each arm up.
8.
Press SIGNALS GREEN.
4.4  If an opening is missed or cut short
If a leaf stops and no alarm shows, press SPAN STOP, wait 5 seconds and try once more. If it stops 
again, hold traffic, leave the gates down and call the on-call electrician.
4.5  Bridge log
Write every opening in the bridge log: date, time gates down, time gates up, vessel name, wind, and 
tender initials. Write every alarm with its number and what you did. At shift change the two tenders read 
the open alarms together and both initial the log.
Revision 4   February 19, 2026
Page 11 of 22

--- page 12 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
5  Abnormal and emergency operation
5.1  Emergency stop
Press EMERGENCY STOP if a person, vehicle or vessel is in danger. Both leaves stop and all brakes 
set. The gates and signals stay as they are.
1.
Keep road traffic stopped and warn vessels on VHF channel 9.
2.
Clear the danger.
3.
Pull the button out. Press ACK on the Alarms screen of HMI-1.
4.
Go on with SPAN RAISE or SPAN LOWER.
If someone is hurt, call 911 first, then the BMBS after-hours line at 305-555-0177.
5.2  Loss of utility power
The brakes set and the leaves stop where they are. The generator starts and takes the load within 10 
seconds. Alarm A010 shows. Press ACK, then go on with the opening or closing. Finish the opening 
under way. Do not start another until you have looked at the fuel level.
If the generator does not start, alarm A011 shows. Hold traffic and call the on-call electrician. The PLC, 
desk and radio stay up on the UPS for about 45 minutes.
When the utility has been good for 30 minutes the ATS returns the load. The generator runs on for 5 
minutes to cool. This is normal.
5.3  Drive fault and changing motors
A drive fault (A061 to A064) stops the leaf and sets its brakes. Everything below is done from the desk. 
Nobody has to go to the motor control room.
CAUTION. Do not reset the same fault more than once. Repeated resets can destroy the drive.
1.
Hold traffic. Press SPAN STOP.
2.
Write down the fault code from the Drives screen of HMI-1.
3.
Press FAULT RESET on the Drives screen one time.
4.
Try the move again.
5.
If the fault comes back, press MOTOR SELECT for that leaf on the Drives screen to choose the other 
motor. The PLC takes it only when the leaf is stopped with its brakes set.
6.
Finish the move with the other motor and call the on-call electrician.
Revision 4   February 19, 2026
Page 12 of 22

--- page 13 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
5.4  Loss of span position
Alarm A121 (west) or A122 (east) shows when the PLC loses the encoder signal or sees a jump that 
cannot be real. The leaf slows to a stop and its brakes set. It will not move again without key BK-4 
(interlock I-8).
With BK-4 on, the leaf moves at creep speed only, and only while the span button is held. The span travel 
timer is off.
WARNING. With BK-4 on, the PLC does not know where the leaf is. Going up, it will not stop at full open by 
itself. Only the OT switch at 76° is left. Never move the leaf without a person reading the painted marks to 
you on the radio.
1.
Hold traffic. Warn the dispatcher that a full closing at creep speed takes a little over 8 minutes.
2.
Call the on-call electrician through the after-hours line at 305-555-0177. Get approval for the key and 
take it from the box as in Section 5.6.
3.
Put a second person with a radio on the pier walkway where they can read the painted marks on that 
leaf. Keep the radio open the whole time.
4.
Turn BK-4 to the failed leaf, WEST or EAST. Alarm A131 shows as a reminder. Set the leaf switch to 
the same leaf.
5.
Hold SPAN LOWER or SPAN RAISE. Let go and the leaf stops.
6.
Going down, hold until the FULLY SEATED light comes on. The FS switch stops the leaf.
7.
Going up, let go when the second person calls 70°.
8.
Turn BK-4 to OFF, return the key and write it in the bridge log as in Section 5.6.
9.
Do not start another opening until the encoder is repaired.
5.5  Moving a span lock by hand
WARNING. The lock machinery is over the water at the tip of the west leaf. Wear a life jacket and a harness 
(SWP-11). Have a second person on the walkway with a radio.
1.
Confirm both leaves are fully seated and the gates are down.
2.
In the west MCR, open and lock out the lock disconnect, DS-SLN or DS-SLS (SWP-03).
3.
At the actuator, pull the hand lever from MOTOR to HAND. The lever is stiff. Push it all the way to the 
stop. This keeps the motor from starting.
4.
Take the crank from the clip on the cover and fit it in the socket on the end of the actuator.
5.
Turn counterclockwise to draw the lock or clockwise to drive it. A full stroke takes about 85 turns.
6.
See that the desk light and the Locks screen show drawn or driven. They work with the disconnect 
open, because the proximity switches have their own supply.
7.
Take off the crank and put it in its clip. Push the hand lever back to MOTOR, all the way to the stop.
8.
Remove the lockout and close the disconnect.
Revision 4   February 19, 2026
Page 13 of 22

--- page 14 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
5.6  Bypassing an interlock
A bypass keyswitch lets one step go ahead when a switch has failed but the equipment is really in 
position. A person must see the equipment with their own eyes before the key is turned.
The key box holds four keys: BK-1 (gates), BK-2 (locks), BK-3 (fully seated) and BK-4 (encoder). BK-4 is 
different from the others. It lets one leaf move at creep speed when its encoder has failed. Follow Section 
5.4 when you use it.
WARNING. Never use BK-2 to raise the span on the strength of a light alone. Raising against a driven lock 
will tear out the lock and can drop it on a vessel.
1.
Call the after-hours line at 305-555-0177 and get approval from the Bridge Operations Manager or 
the on-call supervisor.
2.
Break the seal on the key box. Write the seal number in the bridge log.
3.
Have a second person look at the gate, lock or leaf and report by radio.
4.
Turn the key, do the one step, and turn the key back.
5.
Return the key. Write the time, the interlock number, the reason and both names in the log.
5.7  High wind and hurricanes
Alarm A092 shows when the wind has held above 35 mph for 60 seconds. Do not open the bridge in 
sustained wind above 35 mph. If the leaves are already up, bring them down.
When the Coast Guard closes the port or the County orders an evacuation, the leaves stay down, the 
locks stay driven and the gates stay up. The electrician trips the span drive breakers and moves the 
portable radio to the control house.
5.8  Drive communication lost
Alarm A066 (west) or A067 (east) shows when both drives on that leaf have dropped off the network. The 
leaf stops and its brakes set.
1.
Hold traffic and call the on-call electrician.
2.
Do not try the other motor. It does not help, because both drives on the leaf are off the network.
5.9  Encoder and seated switch disagree
Alarm A123 (west) or A124 (east) shows when the FS switch is made but the angle is more than 1.0° 
from zero, or the other way around. The locks will not drive.
1.
Hold traffic and call the on-call electrician.
2.
Have a second person look at the shoes on that leaf and report by radio.
3.
If the leaf is seen to be down, BK-3 can be used to drive the locks. Follow Section 5.6.
5.10  Loss of HMI-1
Alarm A005 is set when HMI-1 stops talking to the PLC. The pushbuttons and desk lights still work. Finish 
the opening from the pushbuttons, then call the on-call electrician. The alarm is in the history when the 
screen comes back.
Revision 4   February 19, 2026
Page 14 of 22

--- page 15 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
6  Tests
6.1  Test schedule
Table 6-1  Test schedule
Section
Test
How often
Record on
6.3
Emergency stop and interlocks
Monthly
SCB-F-12
6.4
Span position
Monthly
SCB-F-12
6.5
Motor current and run time
Monthly, motor in use
SCB-F-12
6.6
Span locks
Monthly
SCB-F-12
6.7
Insulation resistance
Every 6 months, March and 
September
Work order
6.8
Generator and transfer switch
Monthly
SCB-F-12
6.9
Encoder interlock I-8 and key BK-4
Every 6 months, March and 
September
Work order
Test between openings, with a tender at the desk. Keep traffic stops under 8 minutes. Send the filled form 
to the shop the same day.
6.2  Before you test
WARNING. At a span drive, wait 15 minutes after opening the disconnect. Then measure across DC+ and 
DC- at the drive. Go on only when the reading is below 50 V.
1.
Tell the tender and the dispatcher what you will do and for how long.
2.
Check the last form and the bridge log for open alarms.
3.
For work inside an enclosure, follow SWP-03. Open and lock the disconnect, then prove it dead.
6.3  Emergency stop and interlocks
1.
With the gates down and the locks drawn, raise both leaves to about 10°. Press EMERGENCY 
STOP. Both leaves must stop and all brakes set within 3 seconds.
2.
Reset, and bring the leaves down. While each leaf is moving, press MOTOR SELECT for it on the 
Drives screen. The change must be refused (interlock I-9).
3.
Check interlocks I-1 to I-7 in Table 3-4. Ask for the action when the needed condition is missing. The 
action must not start. Interlock I-8 is tested every 6 months (Section 6.9).
4.
Check that all four bypass keys are in the key box and that the box is sealed.
6.4  Span position
1.
Test one leaf at a time. With the leaf seated, put the digital inclinometer on the machined pad on the 
north girder of the leaf, just channel-side of the trunnion. Zero it there. Stand clear before the leaf 
moves.
2.
With the leaf seated, write down the inclinometer reading and the HMI angle from the Span screen.
3.
Raise the leaf. Write down the HMI angle where slowdown starts. When the leaf stops at full open, 
write down the inclinometer reading and the HMI angle.
4.
Lower the leaf. Write down the HMI angle where slowdown starts, and the HMI angle when the 
FULLY SEATED light comes on.
5.
See that the FULLY SEATED light comes on only when the leaf is on its shoes.
6.
Check the readings. The HMI must be within 0.5° of the inclinometer at both points. Slowdown and 
full open must be within 0.5° of Table 3-1. The HMI must read 0.0° ± 0.3° when FS makes.
7.
Do the same on the other leaf.
Revision 4   February 19, 2026
Page 15 of 22

--- page 16 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
If a reading is outside its limit, write a work order. Do not change the encoder zero or a setting without 
one (Section 3).
6.5  Motor current and run time
1.
Test only when the wind is 10 mph or less.
2.
Open the Drives screen on HMI-1. Use the output current shown there for the motor in use. No 
clamp-on ammeter is needed.
3.
Raise the leaf. Read the current as the leaf passes 40°, at full speed. Time the opening from first 
movement to stop.
4.
Lower the leaf. Read the current as the leaf passes 40°. Time the closing from first movement to fully 
seated.
5.
Compare with Table 6-2.
Table 6-2  Motor current baselines at 40°, amperes
Motor
Opening baseline
Opening pass band
Closing baseline
Closing pass band
SM-W1
24.6
20.9 to 28.3
22.1
18.8 to 25.4
SM-W2
25.3
21.5 to 29.1
22.6
19.2 to 26.0
SM-E1
23.8
20.2 to 27.4
21.6
18.4 to 24.8
SM-E2
24.4
20.7 to 28.1
22.1
18.8 to 25.4
A baseline is the average of three acceptance runs in wind of 10 mph or less, to 0.1 A. The pass band is 
the baseline plus or minus 15%. Run time must be within 5 seconds of the nominal time in Table 3-2.
A high current in both directions points to a dragging brake or dry bearings. High current in one direction 
only points to a change in balance, such as water or debris in the counterweight pit.
6.6  Span locks
1.
Draw and drive each lock three times with the leaves seated.
2.
Time each stroke from button to light. Each must take 8 seconds or less.
3.
Put a clamp-on ammeter on the motor leads at the starter in the west MCR and read the motor 
current. It must not be more than the nameplate current, 3.4 A. This current is not shown on HMI-1.
4.
Look at the proximity switches and their targets for damage and loose bolts. The gap is set at 0.20 in.
5.
Pull the hand lever to HAND, all the way to the stop, and press LOCKS DRAW. The motor must not 
start. Push the lever back to MOTOR. Do this on each lock.
6.7  Insulation resistance
Test the four span motors and both lock motors with their cables.
CAUTION. Never apply the insulation tester to a drive. Lift the motor leads at the drive output terminals first. 
The test voltage will destroy the output stage.
CAUTION. On a lock actuator, unplug the proximity switch connector before you put 500 V on the motor 
leads. The test voltage can damage the switches.
1.
Lock out the motor. Follow the waiting time in Section 6.2 for a span drive.
2.
Lift the motor leads at the drive output terminals, or at the starter for a lock motor. Tie the three leads 
together. On a lock actuator, unplug the proximity switch connector.
3.
Apply 500 V DC between the leads and ground for 1 minute. Read the resistance in megohms.
4.
Measure the winding or frame temperature in °C.
5.
Discharge the leads to ground for at least 4 minutes before touching them.
Revision 4   February 19, 2026
Page 16 of 22

--- page 17 of 22 ---
Sabal Cut Causeway Bridge
Operation and Test Manual  SCB-OTM-01
6.
On a lock actuator, plug the proximity switch connector back in. Check that the LOCK DRAWN or 
LOCK DRIVEN light is right.
7.
Correct the reading to 40 °C and compare with Table 6-3.
Correction: R40 = Rt × 0.5^((40 − T) / 10), where Rt is the reading in megohms and T is the winding 
temperature in °C.
Table 6-3  Insulation resistance baselines, corrected to 40 °C
Motor
Baseline, MΩ
Investigate below, MΩ
SM-W1
252
126
SM-W2
221
110.5
SM-E1
224
112
SM-E2
353
176.5
SL-N
407
203.5
SL-S
382
191
Baselines are to the nearest whole megohm. Investigate when a corrected reading is below half the 
baseline. Take the motor out of service if it is below 5 MΩ.
6.8  Generator and transfer switch
1.
Check oil, coolant, battery charger and fuel. Fuel must be above 50%.
2.
Turn the ATS test switch to TEST. The generator must take the load within 10 seconds.
3.
Run on bridge load for 30 minutes. Make one full opening during the run.
4.
Read volts, hertz, oil pressure and coolant temperature at 25 minutes. Limits: 456 to 504 V, 59.0 to 
61.0 Hz, above 40 psi, below 205 °F.
5.
Turn the switch back to AUTO. Check that the generator cools down for 5 minutes and stops.
6.9  Encoder interlock and bypass key BK-4
Test every 6 months, with the insulation resistance test. Record it on the work order. Test one leaf at a 
time.
1.
Get approval for key BK-4 and take it from the box as in Section 5.6. Put a second person with a 
radio on the pier walkway in view of the leaf.
2.

… (the rest is in the original file)
```
