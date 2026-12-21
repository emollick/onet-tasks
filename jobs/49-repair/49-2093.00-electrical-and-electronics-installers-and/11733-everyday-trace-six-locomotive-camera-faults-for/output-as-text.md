# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Mulberry\_LVR\_repair\_packet\_2207\_2214\_2219.pdf

[Open the file](output/Mulberry_LVR_repair_packet_2207_2214_2219.pdf) · PDF, 828 KB

```
--- page 1 of 21 ---
Camera repair packet: units 2207, 2214, 2219
For Miguel Khoury, Mulberry. March 16, 2026. Worked from your March 14 and 15 readings, the event files, print E-4471
Rev D, the wire list and the recorder manual.
Miguel, your readings were enough to find all six. Every one is in the wiring or the mounting hardware. No camera, antenna
or recorder needs to be changed. Each write-up has its own pages, with the marked-up print right behind it.
Unit
Write-up
Where the trouble is
How close that is
Page
2207
CAM 5 out at night
+12 V leg, TB3-9 to P5-1. Look first at CJ-2
contact A
Stretch. Your next check
splits it
3
2207
No speed since Mar
10
Event recorder plug P8, contacts 7 and 8
crossed
Down to the plug
6
2214
Horn, bell, headlights
LVR-49A open, TB4-9 to J5-9. Look first at the
crimp at J5-9
One wire and its ends. Next
check splits it
9
2214
GPS out in rain
Roof coax W-7B, GA-1 to antenna, water in it
Down to the cable
12
2219
CAM 1 bars
Feed-through BH-1 grounded to the short hood
bulkhead
Down to the feed-through
15
2219
Never shuts off
TB1-1 to TB1-3, yellow shipping jumper left on
the kit
Down to TB1. Look for the
jumper
18
Before the van leaves Wednesday
These need no parts. The van load is set on what we expect you to find. If any comes out different, call Debra before the
van is loaded.
Check
Expect
[ ]
2219, recorder never shuts off: do the whole job (page 19).
Yellow jumper found. Recorder wakes and
shuts off by itself
[ ]
2219, BH-1: step 1 (page 16). Look at the washers and the hole.
About 0.3 ohm, shell to carbody
[ ]
2207, CJ-2: steps 1 to 3 (page 4).
About 3 V across one piece, the other two good
[ ]
2214, J5: steps 1 and 2 (page 10). Look at the cable clamp too.
OL from TB4-9 to J5-9
[ ]
Your wire: enough to replace a whole run if you have to.
#20 black, 10 ft. #18 red, 25 ft. Ring lugs for
both
Rules for all six
• 74 V readings: black lead on TB1-2, never on carbody. Battery negative floats on this print. Shield checks on 2219 are
the only ones that go to carbody.
• Open CB-41 before you plug or unplug J1, J2 or J5. At TB1, open CB-7 as well, because TB1-4 is fed from CB-7.
• Ohms and ringing: power off only.
• Pin numbers are as seen from the wire side of the plug.
• Crimp, do not solder. No splices. Pull test a size 16 contact at 15 lb and a size 20 at 8 lb, steady. After it is seated, tug
lightly to see that it locked.
• Maintenance screen: laptop on the front service port. The camera voltage it shows is at the recorder (J2), not at the
camera, so it reads 12 V even when the camera is starved.
• If a reading does not match and the page does not say what to do about it, stop there and call Debra.
Units 2207, 2214, 2219
Page 1 of 21

--- page 2 of 21 ---
Your van list, Miguel
None of the four is going. Here is why, from your own readings.
You asked for
Going?
Why not
CAM 5 for 2207
(4520-105)
No
It draws 121 mA with IR off and 334 mA with IR on (readings 4 and 5). Both are
right for this camera. Its plug only gets 8.74 V with IR on (reading 11), because 3.19
V is lost on the way (reading 13). A new camera on that same plug would drop out
just the same.
CAM 1 for 2219
(4520-104)
No
You unhooked the camera and the shield still read 0.3 ohm to carbody (reading 12).
So the camera is not what is grounding it. It draws 141 mA at 11.96 V, which is
right. A new camera would show the same bars.
GPS antenna for 2214
(4520-108)
No
The one you put on Thursday is good: 28 mA dry (reading 16). The cable reads 96
ohms with no antenna on it (reading 5). The event file has the same SHORT on
March 3 and 11 with the old antenna. What you need is the cable and the seal kit,
and those are going.
Recorder for 2219
(4520-100)
No
You unplugged J1 and TB1-3 still had 66.1 V (reading 5). The recorder was not
even in the circuit. It stays on because TB1 is telling it to. Taking off a jumper fixes
it.
What is coming for you instead
Part
Unit
What you use it for
4520-131 contact kit, size 16
2207
New pin and socket at CJ-2 A. Spares for P8
4520-135 extraction tool, size 16
2207
CJ-2 and P8. You said you have no extraction tools
4520-132 contact kit, size 20
2214
New socket at J5-9
4520-134 extraction tool, size 20
2214
J5
4520-133 plug kit, J5, with backshell
2214
Spare only. For use if the pull on the cable damaged the plug or its
clamp. Send it back if you do not need it
4520-111 coax, 8 ft outdoor
2214
New W-7B
4520-112 weather seal kit
2214
Both W-7B joints
4520-117 feed-through kit
2219
New BH-1 with both shoulder washers
Once the van is there
Do the 2214 roof cable first if the roof is dry, since that is the job the weather can stop. The rest (2207 CJ-2 and P8, 2214 J5,
2219 BH-1) can go in any order. There is only one of each extraction tool, so do both 2207 plugs together.
Do every check in the proof table before you sign. Most of these also want one look after the unit is back at work, and it is
written under the table. The one that matters most is the 2214 GPS after the next real rain.
What the print and manual do not say
Neither the print nor the manual gives the contact size in camera plug P5. #18 wire fits a size 16 contact and is too big for a
size 20, so 4520-131 should cover it. The manual also does not name CJ-2 or P8 as fitting its contact kit. Both are size 16
crimp on our print. That is why the steps say to match a new contact to the old one before you crimp.
Units 2207, 2214, 2219
Page 2 of 21

--- page 3 of 21 ---
UNIT 2207, WRITE-UP 1: CAM 5 out at night
E-4471 sheet 3 (Group A)
Where: the +12 V leg of CAM 5, between the camera-side lug on TB3-9 and P5 pin 1. That stretch is LVR-29A (#18 red,
18 ft), contact A of ceiling plug CJ-2, and LVR-29B (#18 red, 6 ft).
How close that is: your readings get it down to this stretch and no closer. First suspect is CJ-2 contact A, behind the
center ceiling panel, because it is the one break in the run. Step 3 tells you which piece it is.
What your readings show
Your reading
You got
What it tells you
No. 13: TB3-9 to P5-1, IR on
3.19 V
The fault. At 334 mA that is about 9.6 ohms in one leg. The limit
is 2.0 ohms for both legs together.
No. 14: TB3-10 to P5-2, IR on
0.03 V
Return leg is good.
No. 11 and 10: at P5
8.74 V IR on, 10.83 V
IR off
The camera restarts when it sits below 9.0 V for about 10
seconds. That is your 10-second drop. With IR off it gets enough,
so it runs all day.
No. 9: TB3-9 to TB3-10, IR on
11.97 V
Recorder, LVR-29 and LVR-30 are good up to TB3.
No. 4 and 5: CH5 current
121 and 334 mA
Right for this camera (110 to 135 IR off, 310 to 350 IR on). The
camera is not bad.
No. 12: at P6, IR on
11.88 V
CAM 6 goes through CJ-2 on contacts C and D. Those are good.
Event file
First loss Mar 4
About 10 drops an hour on Mar 5, 70 or more from Mar 9, every
one with IR on. A connection that kept getting worse.
The spot on the print
The whole marked sheet is the third page of this set. What to do is on the next page.
Unit 2207, write-up 1.  Marked print is page 5.
Page 3 of 21

--- page 4 of 21 ---
UNIT 2207, WRITE-UP 1: what to do, in order
Fill in as you go
From the van: 4520-131 contact kit, 4520-135 extraction tool. You have: size 16 crimper, ring lugs, #18 wire. Steps 1 to 3
need no parts, so do them before Wednesday.
#
Do this
Should read
You read
1
CB-41 and CB-7 closed. Cover the CAM 5 lens and wait for IR. Keep
it covered through step 3.
CH5 current 310 to 350 mA
2
Take down the center ceiling panel and find CJ-2. Leave it plugged
together. Look at contact A (red wires) for heat marks, green, or a
contact pushed back.
3
Back-probe the +12 V leg in three pieces, IR on. Use MIN MAX and
read the MAX, because the camera keeps restarting. Red lead on
the recorder end each time.
The bad piece reads about 3
V
3a
TB3-9 to CJ-2 A, cabinet side (LVR-29A)
Good: 0.10 V or less
3b
CJ-2 A, cabinet side to camera side (contact A)
Good: under 0.05 V
3c
CJ-2 A, camera side to P5-1 (LVR-29B)
Good: 0.10 V or less
4
Open CB-41. Unplug CJ-2. Tug both LVR-29 wires at contact A. A
bad crimp there can show up in 3a, 3b or 3c, depending where your
probe touched.
3b high, or a loose crimp at A: go to step 5.
3a high, crimp at A sound: tug the lug at TB3-9. New lug if loose. If
both ends are sound, run a new LVR-29A.
3c high, crimp at A sound: check the contact at P5-1, and redo it if
loose. If both ends are sound, run a new LVR-29B.
New wire is #18, one piece, no splices, numbered both ends.
5
Contact A: push out both halves with tool 4520-135. Cut back to
bright copper and crimp on a new size 16 pin and socket from kit
4520-131. Check that the new ones match the old before you crimp.
Pull test, seat them, then tug lightly. Look at B, C and D while it is
open.
Holds a steady 15 lb pull
6
Plug CJ-2 together, close CB-41, cover the lens and repeat step 3.
All three pieces good
Prove it before you sign it off
#
Check
Must be
You read
A
IR on, P5-1 to P5-2, wire side, plug connected
11.3 V or more (CAM 6 reads
11.88)
B
IR on, TB3-9 to P5-1
0.25 V or less (was 3.19)
C
Lens covered for 30 minutes. Move the harness at CJ-2 by
hand while you watch.
Picture stays up, CH5 310 to 350
mA
D
Event file after the repair
No code 201 or 204 on CH5
E
Uncover the lens
Picture good, 110 to 135 mA
After it goes back to work: look at the event file after the first night. No 201 or 204 on CH5.
All checks good. Signed ______________________________ Date ______________ Time ___________
Unit 2207, write-up 1.  Marked print is page 5.
Page 4 of 21

--- page 5 of 21 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
CAMERAS, GROUP A
UNITS 2201-2210
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
3 OF 6   D
LVR-8 RECORDER
TB3
CAM 1
NOSE, FORWARD
4520-104, NO IR
BNC
P1
J2-1
CH1 +12 V
LVR-21  #18 RED
1
LVR-21A  #18 RED
1
J2-2
CH1 RTN
LVR-22  #18 BLK
2
LVR-22A  #18 BLK
2
CH1 VIDEO
BNC
W-11  RG-59
CAM 2
LONG HOOD, REAR
4520-104, NO IR
BNC
P2
J2-3
CH2 +12 V
LVR-23  #18 RED
3
LVR-23A  #18 RED
1
J2-4
CH2 RTN
LVR-24  #18 BLK
4
LVR-24A  #18 BLK
2
CH2 VIDEO
BNC
W-12  RG-59
CAM 3
CAB ROOF, LEFT SIDE
4520-104, NO IR
BNC
P3
J2-5
CH3 +12 V
LVR-25  #18 RED
5
LVR-25A  #18 RED
1
J2-6
CH3 RTN
LVR-26  #18 BLK
6
LVR-26A  #18 BLK
2
CH3 VIDEO
BNC
W-13  RG-59
CAM 4
CAB ROOF, RIGHT SIDE
4520-104, NO IR
BNC
P4
J2-7
CH4 +12 V
LVR-27  #18 RED
7
LVR-27A  #18 RED
1
J2-8
CH4 RTN
LVR-28  #18 BLK
8
LVR-28A  #18 BLK
2
CH4 VIDEO
BNC
W-14  RG-59
CAM 5
CAB INTERIOR, ENGINEER SIDE
4520-105, WITH IR
BNC
P5
J2-9
CH5 +12 V
LVR-29  #18 RED
9
A
LVR-29A  #18 RED
LVR-29B  #18 RED
1
J2-10
CH5 RTN
LVR-30  #18 BLK
10
B
LVR-30A  #18 BLK
LVR-30B  #18 BLK
2
CH5 VIDEO
BNC
W-15  RG-59
CAM 6
CAB INTERIOR, CONDUCTOR SIDE
4520-105, WITH IR
BNC
P6
J2-11
CH6 +12 V
LVR-31  #18 RED
11
C
LVR-31A  #18 RED
LVR-31B  #18 RED
1
J2-12
CH6 RTN
LVR-32  #18 BLK
12
D
LVR-32A  #18 BLK
LVR-32B  #18 BLK
2
CH6 VIDEO
BNC
W-16  RG-59
CJ-2 CAB CEILING
COAX W-15, W-16 NOT BROKEN AT CJ-2
3.19 V LOST, TB3-9 TO P5-1, IR ON
LOOK HERE FIRST: CJ-2 CONTACT A
TB3-9 to TB3-10: 11.97 V, IR on
RTN leg: 0.03 V, good
P5-1 to P5-2: 8.74 V, IR on
UNIT 2207, WRITE-UP 1: CAM 5 OUT AT NIGHT
Fault is in the yellow stretch: TB3-9 camera-side lug, LVR-29A, CJ-2 contact A, LVR-29B, P5-1.
Measure the stretch in three pieces at CJ-2 (step 3) before you cut or crimp anything.
CAM 6 runs through CJ-2 contacts C and D and is good. Coax W-15 is not part of this fault.
Packet page 5 of 21.  Unit 2207, write-up 1.  Marked for this repair only, not a drawing revision.  Steps are on page 4.

--- page 6 of 21 ---
UNIT 2207, WRITE-UP 2: no speed since Mar 10
E-4471 sheet 6
Where: event recorder plug P8, contacts 7 and 8. They are crossed. LVR-61 (white) is in 8 and LVR-62 (blue) is in 7. It
should be white in 7, blue in 8.
How close that is: down to the plug. You saw the right wires at TB5, so the cross is at the other end. You have not had
the backshell open, so step 2 is to look before you move anything.
What your readings show
Your reading
You got
What it tells you
No. 15 and 16: J6-1 to J6-2,
TB5-1 to TB5-2
-2.4 V
Data is coming, but backwards. It should be +1.5 to +4.0 V.
No. 18 and 19: TB5 to P8
TB5-2 to P8-7: 0.3
ohm. TB5-1 to P8-8:
0.3 ohm
Crossed. The print calls for TB5-1 to P8-7 and TB5-2 to P8-8.
No. 17 and 20: TB5 to P8
OL both
The two paths that should ring do not.
No. 21: TB5-3 to P8-5
0.3 ohm
Reference wire LVR-63 is right. Leave it.
No. 22: J6 to TB5
0.2 ohm both
The recorder side is right.
No. 23: look at TB5
White on 1, blue on 2
TB5 is right, so the cross is at P8. The wires only look right
because you were looking at the good end.
Event file
310 at 13:20, then
312 from 14:49, Mar
10
No data while the event recorder was out, then unreadable data
on every power-up since. The link was OK every day before.
The spot on the print
The whole marked sheet is the third page of this set. What to do is on the next page.
Unit 2207, write-up 2.  Marked print is page 8.
Page 6 of 21

--- page 7 of 21 ---
UNIT 2207, WRITE-UP 2: what to do, in order
Fill in as you go
From the van: 4520-135 extraction tool, and 4520-131 in case a contact gets damaged. Do not swap the wires at TB5 or
J6. Speed would come back, but the wiring would no longer match the print.
#
Do this
Should read
You read
1
Event recorder off and CB-41 open, the same as for your readings
17 to 22. Unplug P8 and J6.
2
Open the P8 backshell. Read the numbers from the wire side.
If white is already in 7, stop. The cross is then somewhere in the
cable. Do not swap anything. Call Debra.
White LVR-61 in 8, blue
LVR-62 in 7
3
Push out contacts 7 and 8 with tool 4520-135. If one is bent, loose
on its wire or will not lock, crimp on a new one from kit 4520-131
(match it to the old one, 15 lb pull test).
4
White LVR-61 into 7. Blue LVR-62 into 8. Tug each one lightly.
Both locked
5
Before you close the backshell, ring it out with J6 still unplugged.
5a
TB5-1 to P8-7
Under 1 ohm (was OL)
5b
TB5-2 to P8-8
Under 1 ohm (was OL)
5c
TB5-3 to P8-5
Under 1 ohm (was 0.3)
5d
TB5-1 to P8-8, then TB5-2 to P8-7
OL both (was 0.3)
6
Close the backshell. Plug in P8 and J6. Event recorder on, CB-41
and CB-7 closed.
Prove it before you sign it off
#
Check
Must be
You read
A
J6-1 (red lead) to J6-2 (black lead), J6 connected, event
recorder on
+1.5 to +4.0 VDC (was -2.4)
B
Maintenance screen, ER link
OK
C
Speed on the video
A number in place of the dashes. 0
standing still
D
Event file after the last power-up
Code 313, no 312
E
Event recorder itself, since you had its plug apart
Running normally by your usual
event recorder check
If A is good and code 312 is still coming in, the wiring is done. The new event recorder may not be set to 9600 baud, 8-N-1.
Call Debra.
After it goes back to work: on the first move, check that the speed on the video follows the locomotive.
All checks good. Signed ______________________________ Date ______________ Time ___________
Unit 2207, write-up 2.  Marked print is page 8.
Page 7 of 21

--- page 8 of 21 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
EVENT RECORDER DATA, GPS, STATUS PANEL, AUDIO
ALL UNITS 2201-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
6 OF 6   D
EVENT RECORDER DATA LINK
EVENT RECORDER
P8
TB5
LVR-8
J6
7
DATA +
1
1
RX +
LVR-61  #20 WHT
LVR-61A  #20 WHT
8
DATA -
2
2
RX -
LVR-62  #20 BLU
LVR-62A  #20 BLU
5
SIG REF
3
3
SIG REF
LVR-63  #20 BLK
LVR-63A  #20 BLK
4
4
SHIELD
SHIELD
SHIELD
OPEN AT P8
TWISTED SHIELDED PAIR PLUS REFERENCE. ONE WAY, EVENT RECORDER TO LVR. SHIELD GROUNDED AT J6-4 ONLY.
GPS AND CELLULAR
LVR-8
J7
GPS
J9
CELL
W-7A
GA-1
W-7B
(ROOF RUN)
A-7 GPS
W-8
A-8 CELL
GA-1 BODY BONDS TO CAB ROOF. J7 SUPPLIES ANTENNA BIAS ON COAX CENTER. W-7A AND W-7B ARE LMR-195, TNC BOTH ENDS.
STATUS PANEL
LVR-8
J8
TB5
SP-1 STATUS PANEL
P9
1
+12 V
5
1
+12 V
LVR-71  #20 RED
LVR-71A  #20 RED
2
RTN
6
2
RTN
LVR-72  #20 BLK
LVR-72A  #20 BLK
3
D +
7
3
D +
LVR-73  #20 WHT
LVR-73A  #20 WHT
4
D -
8
4
D -
LVR-74  #20 GRN
LVR-74A  #20 GRN
CAB MICROPHONES
LVR-8
J4
MIC 1
ENGINEER SIDE
1
HI
W-21  #22 STP GRY
2
LO
3
SHIELD
MIC 2
CONDUCTOR SIDE
4
HI
W-22  #22 STP GRY
5
LO
6
SHIELD
MIC SHIELDS GROUNDED AT J4 ONLY.
P8 PINS 7 AND 8 ARE CROSSED
By your ringing:  pin 7 = LVR-62 BLU,  pin 8 = LVR-61 WHT
Make it:  pin 7 = LVR-61 WHT,  pin 8 = LVR-62 BLU  (as drawn)
TB5 AND J6 ARE RIGHT. DO NOT SWAP HERE.
-2.4 V at TB5-1 to TB5-2 and at J6-1 to J6-2: backwards
UNIT 2207, WRITE-UP 2: NO SPEED SINCE MARCH 10
TB5-1 rings to P8-8 and TB5-2 rings to P8-7. Print calls for 1 to 7 and 2 to 8.
Tags and colors are right at TB5, so the cross is at the P8 end. Open the backshell and look, then swap the two contacts in P8.
Pins are numbered as seen from the wire side of the plug. LVR-63 on P8-5 is good: leave it.
Packet page 8 of 21.  Unit 2207, write-up 2.  Marked for this repair only, not a drawing revision.  Steps are on page 7.

--- page 9 of 21 ---
UNIT 2214, WRITE-UP 1: horn, bell, headlights
E-4471 sheet 5, Detail B
(Group B)
Where: LVR-49A (#20 black, 8 ft) is open between TB4-9 and J5 contact 9. This is COM A, the one return that horn,
bell and both headlights share.
How close that is: down to that one wire and its two ends. First suspect is the crimp at J5-9, because the J5 cable got
pulled over on the 7th. Steps 1 and 2 tell you which end.
What your readings show
Your reading
You got
What it tells you
No. 8: J5-1 to TB1-2, horn
blowing
74 V
Air switch, LVR-41 and LVR-41A are good. The old air switch
was not the problem.
No. 11: J5-9 to TB1-2,
headlight on
72.8 V
The fault. A good return reads under 1 V. This one is not
connected to battery negative, so it floats up.
No. 12 and 13: TB4-9, TB4-10
to TB1-2
0 V
The return is good as far as TB4-9. The link LK-4 is good.
No. 9: J5-1 to J5-9, horn
blowing
0.1 V
The input sees no voltage because its return is up there with it.
Same for the other three.
No. 14 and 15: J5-10, and J5-6
to J5-10
0 V, 73.9 V
COM B is good. Inputs 5 to 8 use it, so they still record.
Event file
All four at 0 from Mar
9 on
They counted normally in the report of Mar 8. Drive pack
changed Mar 7 at 13:31. Forward, reverse and engine run still
count.
The spot on the print
The whole marked sheet is the third page of this set. What to do is on the next page.
Unit 2214, write-up 1.  Marked print is page 11.
Page 9 of 21

--- page 10 of 21 ---
UNIT 2214, WRITE-UP 1: what to do, in order
Fill in as you go
From the van: 4520-132 contacts, 4520-134 extraction tool, 4520-133 plug kit as a spare. You have: size 20 crimper, ring
lugs, #20 wire. Do not add jumper JP-5 from Detail A. That is for units 2201 to 2210. This unit is Group B.
#
Do this
Should read
You read
1
Open CB-41. Unplug J5. Ring TB4-9 to J5 contact 9. Touch the
socket lightly, do not spread it. Flex the cable at the backshell while
you watch. If it stays good and steady, stop and call Debra.
Now: OL, or jumping.
Good: under 1 ohm, steady
2
Open the J5 backshell. Tug LVR-49A at contact 9.
Loose or broken at the crimp: step 3.
Holds: tug the lug at TB4-9. New lug if it is loose. If both ends are
sound the wire is broken inside: step 4.
3
Push out contact 9 with tool 4520-134. Cut back to bright copper,
crimp on a new size 20 socket from 4520-132, pull test, seat it, tug
lightly. If the wire is now too short to reach without strain, go to step
4.
Holds a steady 8 lb pull
4
Only if needed. New LVR-49A: #20 black, 8 ft, one piece, no splices.
Ring lug at TB4-9, size 20 socket at J5-9, numbered both ends.
5
Tug the other nine wires in J5 lightly. Same pull, same risk. Redo
any that move. If the shell, cable clamp or cavity 9 is damaged, use
the spare plug kit 4520-133.
None move
6
Close the backshell. Clamp the cable with some slack, clear of the
drive pack. Ring TB4-9 to J5-9 again and flex the cable.
Under 1 ohm, steady
7
Plug in J5. Close CB-41.
Prove it before you sign it off
#
Check
Must be
You read
A
Front headlight on: J5-9 to TB1-2
Under 1 V (was 72.8)
B
Front headlight on: J5-3 to J5-9
About 74 V
C
Work each one and watch the maintenance screen: horn, bell,
front headlight, rear headlight
Each goes ON and OFF with the
device
D
Headlight on, move the J5 cable by hand
HL FRONT stays ON
E
Forward and reverse
Still change on the screen
If A is good and one input is still dead, measure that pin to J5-9 with the device on. Under 35 V, trace that one wire back. 74
V and still dead, call Debra.
After it goes back to work: look at the next morning's code 401 in the event file. HORN, BELL, HL_F and HL_R should all
have counts again.
All checks good. Signed ______________________________ Date ______________ Time ___________
Unit 2214, write-up 1.  Marked print is page 11.
Page 10 of 21

--- page 11 of 21 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
DIGITAL INPUTS
DETAIL A: 2201-2210    DETAIL B: 2211-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
5 OF 6   D
DETAIL A:  GROUP A, UNITS 2201-2210
TB4
LVR-8 RECORDER
J5
PS-1 horn air switch
LVR-41  #18 GRY
1
LVR-41A  #20 GRY
1
DI 1 HORN
MV-B bell valve
LVR-42  #18 GRY
2
LVR-42A  #20 GRY
2
DI 2 BELL
HL-F ctrl
LVR-43  #18 GRY
3
LVR-43A  #20 GRY
3
DI 3 HEADLIGHT FRONT
HL-R ctrl
LVR-44  #18 GRY
4
LVR-44A  #20 GRY
4
DI 4 HEADLIGHT REAR
PCS interlock
LVR-45  #18 GRY
5
LVR-45A  #20 GRY
5
DI 5 PCS OPEN
Trainline 8
LVR-46  #18 GRY
6
LVR-46A  #20 GRY
6
DI 6 FORWARD
Trainline 9
LVR-47  #18 GRY
7
LVR-47A  #20 GRY
7
DI 7 REVERSE
Trainline 16
LVR-48  #18 GRY
8
LVR-48A  #20 GRY
8
DI 8 ENGINE RUN
TB1-2, SHEET 2
LVR-50  #18 BLK
10
LVR-50A  #20 BLK
10
COM B (DI 5-8)
9
9
COM A (DI 1-4)
JP-5
(IN J5 BACKSHELL)
SPARE
DETAIL B:  GROUP B, UNITS 2211-2226
TB4
LVR-8 RECORDER
J5
PS-1 horn air switch
LVR-41  #18 GRY
1
LVR-41A  #20 GRY
1
DI 1 HORN
MV-B bell valve
LVR-42  #18 GRY
2
LVR-42A  #20 GRY
2
DI 2 BELL
HL-F ctrl
LVR-43  #18 GRY
3
LVR-43A  #20 GRY
3
DI 3 HEADLIGHT FRONT
HL-R ctrl
LVR-44  #18 GRY
4
LVR-44A  #20 GRY
4
DI 4 HEADLIGHT REAR
PCS interlock
LVR-45  #18 GRY
5
LVR-45A  #20 GRY
5
DI 5 PCS OPEN
Trainline 8
LVR-46  #18 GRY
6
LVR-46A  #20 GRY
6
DI 6 FORWARD
Trainline 9
LVR-47  #18 GRY
7
LVR-47A  #20 GRY
7
DI 7 REVERSE
Trainline 16
LVR-48  #18 GRY
8
LVR-48A  #20 GRY
8
DI 8 ENGINE RUN
TB1-2, SHEET 2
LVR-50  #18 BLK
10
LVR-50A  #20 BLK
10
COM B (DI 5-8)
9
9
COM A (DI 1-4)
LVR-49A  #20 BLK
LK-4 LINK
ALL INPUTS +74 V WHEN ACTIVE. TYPICAL INPUT CIRCUIT: MAKER'S MANUAL FIG. 3-2.
NOT THIS UNIT.
2214 is Group B: use Detail B.
LVR-49A OPEN
LOOK HERE FIRST: CRIMP AT J5-9
TB4-9: 0 V to TB1-2, good
J5-9: 72.8 V to TB1-2
Should be under 1 V
UNIT 2214, WRITE-UP 1: HORN, BELL, HEADLIGHTS NOT RECORDING
LVR-49A is the shared return (COM A) for DI 1 to 4. It is open between TB4-9 and J5-9.
The horn switch and the horn and front headlight wires are good. DI 5 to 8 return on J5-10, which is why they still work.
Do not add jumper JP-5 from Detail A. That is for units 2201 to 2210 only.
Packet page 11 of 21.  Unit 2214, write-up 1.  Marked for this repair only, not a drawing revision.  Steps are on page 10.

--- page 12 of 21 ---
UNIT 2214, WRITE-UP 2: GPS drops out in rain
E-4471 sheet 6
Where: W-7B, the 8 ft roof coax from surge arrestor GA-1 to the GPS antenna A-7. It has water in it.
How close that is: down to the cable. You had both ends free when you read it, so nothing else was in the reading.
Replace the whole cable. Do not try to dry it out.
What your readings show
Your reading
You got
What it tells you
No. 5: W-7B center to shield,
wet, both ends free
96 ohms
The fault. Good is 20 megohms or more.
No. 1: antenna current, raining
77 mA, SHORT
Good is 18 to 35. 5 V across 96 ohms is 52 mA. Add the 28 mA a
good antenna draws and you get 80. The wet cable accounts for
all the extra.
No. 2: J7 center to shell
5.02 V
Recorder is good.
No. 3 and 4: W-7A, and GA-1
Over 20 megohms
both
Inside cable and arrestor are good, and you read them wet.
Leave them.
No. 16: antenna current, dry
28 mA, NORMAL
Thursday's antenna is good. It also shows that a dry reading
hides this fault.
Event file
SHORT on Mar 3, 11
and 14
The first two were on the old antenna, the last on the new one.
Same fault with both. (The OPEN at 09:48 on the 14th is you
taking the cable off J7.)
The spot on the print
The whole marked sheet is the third page of this set. What to do is on the next page.
Unit 2214, write-up 2.  Marked print is page 14.
Page 12 of 21

--- page 13 of 21 ---
UNIT 2214, WRITE-UP 2: what to do, in order
Fill in as you go
From the van: 4520-111 cable (8 ft, outdoor), 4520-112 weather seal kit (does two joints). No coax tools needed. The cable
comes with its ends on.
#
Do this
Should read
You read
1
Roof work: use your own fall protection and equipment protection
rules. Pick dry weather, since the joints have to be dry when you
seal them. Open CB-41.
2
Check the new cable on the ground first, both ends free: center to
shield, then center pin to center pin.
20 megohms or more, then
under 1 ohm
3
Take W-7B off at the antenna and at the roof side of GA-1. Tag it
bad. Note where the jacket is cut, rubbed or split, so the new one
does not run over the same spot.
4
Look inside the TNC on the antenna and on GA-1. Wipe out any
water. If either is green or corroded inside, call Debra.
Clean, dry, bright
5
With both cables off GA-1, measure center to body.
20 megohms or more
6
Run the new cable, GA-1 roof side to antenna. Tighten both TNC
joints. Support it so it cannot rub.
7
Seal both joints with kit 4520-112: rubber tape first, then mastic,
then vinyl tape. Wrap from the bottom up so water runs off the laps.
No metal showing
8
Put W-7A back on GA-1 if you took it off. Check it is tight at J7. Close
CB-41 and CB-7.
Prove it before you sign it off
#
Check
Must be
You read
A
Antenna current on the screen, dry
18 to 35 mA, NORMAL (expect
about 28)
B
GPS lock, unit outdoors
Lock within about 5 minutes
C
Wet test. Run water over both joints and the full length of
W-7B for at least 10 minutes while someone watches the
screen
Stays 18 to 35 mA and does not
climb (was 77 wet)
D
Event file after the wet test
No new code 304, 303 or 302
Do not sign this one off on a dry reading. It read NORMAL on Sunday with the bad cable still on it.
After it goes back to work: look at the event file after the next real rain. No code 304. That is the final proof.
All checks good. Signed ______________________________ Date ______________ Time ___________
Unit 2214, write-up 2.  Marked print is page 14.
Page 13 of 21

--- page 14 of 21 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
EVENT RECORDER DATA, GPS, STATUS PANEL, AUDIO
ALL UNITS 2201-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
6 OF 6   D
EVENT RECORDER DATA LINK
EVENT RECORDER
P8
TB5
LVR-8
J6
7
DATA +
1
1
RX +
LVR-61  #20 WHT
LVR-61A  #20 WHT
8
DATA -
2
2
RX -
LVR-62  #20 BLU
LVR-62A  #20 BLU
5
SIG REF
3
3
SIG REF
LVR-63  #20 BLK
LVR-63A  #20 BLK
4
4
SHIELD
SHIELD
SHIELD
OPEN AT P8
TWISTED SHIELDED PAIR PLUS REFERENCE. ONE WAY, EVENT RECORDER TO LVR. SHIELD GROUNDED AT J6-4 ONLY.
GPS AND CELLULAR
LVR-8
J7
GPS
J9
CELL
W-7A
GA-1
W-7B
(ROOF RUN)
A-7 GPS
W-8
A-8 CELL
GA-1 BODY BONDS TO CAB ROOF. J7 SUPPLIES ANTENNA BIAS ON COAX CENTER. W-7A AND W-7B ARE LMR-195, TNC BOTH ENDS.
STATUS PANEL
LVR-8
J8
TB5
SP-1 STATUS PANEL
P9
1
+12 V
5
1
+12 V
LVR-71  #20 RED
LVR-71A  #20 RED
2
RTN
6
2
RTN
LVR-72  #20 BLK
LVR-72A  #20 BLK
3
D +
7
3
D +
LVR-73  #20 WHT
LVR-73A  #20 WHT
4
D -
8
4
D -
LVR-74  #20 GRN
LVR-74A  #20 GRN
CAB MICROPHONES
LVR-8
J4
MIC 1
ENGINEER SIDE
1
HI
W-21  #22 STP GRY
2
LO
3
SHIELD
MIC 2
CONDUCTOR SIDE
4
HI
W-22  #22 STP GRY
5
LO
6
SHIELD
MIC SHIELDS GROUNDED AT J4 ONLY.
W-7B: WATER IN THE COAX. REPLACE THE WHOLE CABLE.
96 ohms center to shield with both ends free. Good is 20 megohms or more.
W-7A: over 20 M, good
GA-1: over 20 M, good
A-7: new Thursday, 28 mA dry, good. Leave it.
J7: 5.02 V, good
UNIT 2214, WRITE-UP 2: GPS DROPS OUT IN RAIN
New W-7B (4520-111, 8 ft outdoor) from GA-1 roof side to antenna A-7.
Seal both of its joints with kit 4520-112: rubber tape, then mastic, then vinyl tape, wrapped from the bottom up.
A good reading when dry proves nothing on this one. Wet it down and watch the antenna current.
Packet page 14 of 21.  Unit 2214, write-up 2.  Marked for this repair only, not a drawing revision.  Steps are on page 13.

--- page 15 of 21 ---
UNIT 2219, WRITE-UP 1: CAM 1 bars and rolling
E-4471 sheet 4 (Group B)
Where: feed-through BH-1, on the short hood bulkhead, left of the cab door. Its shell is touching the bulkhead, so the
CAM 1 coax shield is grounded there. It should be held clear by an insulating shoulder washer on each side of the panel.
How close that is: down to the feed-through, by ruling out everything else. You have not measured BH-1 by itself yet.
Step 1 does that.
What your readings show
Your reading
You got
What it tells you
No. 10: W-11A shield to
carbody, CH1 and J2 off
0.3 ohm
The shield is grounded. Good is 1 megohm or more.
Engine-running ground current gets into the shield and makes
the bars.
No. 12: same, camera
unhooked
0.3 ohm, no change
The camera is not what is grounding it.
No. 13: W-11A alone
Over 20 megohms
Cab-side coax is good.
No. 14: W-11B alone
Over 20 megohms
Nose-side coax is good. That leaves only BH-1 between them.
No. 11: CAM 2 shield
Over 20 megohms
This is what a good one looks like.
No. 8 and 9: CAM 1 current
and volts
141 mA, 11.96 V
Both right. Camera current should be 130 to 155 mA.
Event file
Code 231 from Feb
27, 10:01
None on the 25th or 26th, then every day after the short hood
was apart.
The spot on the print
The whole marked sheet is the third page of this set. What to do is on the next page.
Unit 2219, write-up 1.  Marked print is page 17.
Page 15 of 21

--- page 16 of 21 ---
UNIT 2219, WRITE-UP 1: what to do, in order
Fill in as you go
From the van: 4520-117 feed-through kit (feed-through, two shoulder washers, nut). No coax tools needed. The cable ends
stay on. Step 1 needs no parts, so do it before Wednesday.
#
Do this
Should read
You read
1
Engine down, CB-41 open. Take W-11A and W-11B off BH-1.
Measure BH-1 shell to carbody (bare metal).
If it already reads 1 megohm or more, put the cables back on one
at a time and measure again. A cable end is touching the metal.
Now: about 0.3 ohm.
Good: 1 megohm or more
2
Take BH-1 out. Look for a washer that is missing, cracked, or on the
wrong side. Look at the hole too, since the metal was worked on.
Clean off burrs and chips. If the hole is too big or out of round to
center the washer, stop and call Debra.
Round, clean hole
3
Fit the new feed-through from kit 4520-117. One shoulder washer on
each side of the panel, shoulders seated in the hole. Snug the nut.
Do not crush the washers.
4
Before the coax goes on, measure BH-1 shell to carbody again.
1 megohm or more. Expect
over 20
5
W-11A on the cab side, W-11B on the nose side. Keep both cable
ends clear of the bulkhead. Camera plug P1 and camera BNC
connected.
Prove it before you sign it off
#
Check
Must be
You read
A
CH1 BNC and J2 still off the recorder: W-11A shield to
carbody. (With J2 on, it reads grounded even when it is good.)
1 megohm or more (was 0.3 ohm)
B
Put CH1 and J2 back, close CB-41 and CB-7: CH1 current
130 to 155 mA
C
Engine running: watch CAM 1 for 15 minutes
Clean picture. No bars, no rolling
D
Event file after the repair
No code 231
If A is good and the bars are still there, swap the CH1 and CH2 BNCs at the recorder. If the bars move to CH2, the trouble is
in the camera or its cable. If they stay on CH1, it is the recorder input. Call Debra either way.
After it goes back to work: look at the event file after the first full day. Still no code 231. It was only logging 1 to 4 a day, so
a short run does not prove it alone.
All checks good. Signed ______________________________ Date ______________ Time ___________
Unit 2219, write-up 1.  Marked print is page 17.
Page 16 of 21

--- page 17 of 21 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
CAMERAS, GROUP B
UNITS 2211-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
4 OF 6   D
LVR-8 RECORDER
TB3
CAM 1
NOSE, FORWARD
4520-104, NO IR
BNC
P1
J2-1
CH1 +12 V
LVR-21  #18 RED
1
LVR-21A  #18 RED
1
J2-2
CH1 RTN
LVR-22  #18 BLK
2
LVR-22A  #18 BLK
2
CH1 VIDEO
BNC
W-11A  RG-59
W-11B  RG-59
BH-1 ISOLATED FEED-THROUGH, SEE NOTE 6
CAM 2
LONG HOOD, REAR
4520-104, NO IR
BNC
P2
J2-3
CH2 +12 V
LVR-23  #18 RED
3
LVR-23A  #18 RED
1
J2-4
CH2 RTN
LVR-24  #18 BLK
4
LVR-24A  #18 BLK
2
CH2 VIDEO
BNC
W-12  RG-59
CAM 3
CAB ROOF, LEFT SIDE
4520-104, NO IR
BNC
P3
J2-5
CH3 +12 V
LVR-25  #18 RED
5
LVR-25A  #18 RED
1
J2-6
CH3 RTN
LVR-26  #18 BLK
6
LVR-26A  #18 BLK
2
CH3 VIDEO
BNC
W-13  RG-59
CAM 4
CAB ROOF, RIGHT SIDE
4520-104, NO IR
BNC
P4
J2-7
CH4 +12 V
LVR-27  #18 RED
7
LVR-27A  #18 RED
1
J2-8
CH4 RTN
LVR-28  #18 BLK
8
LVR-28A  #18 BLK
2
CH4 VIDEO
BNC
W-14  RG-59
CAM 5
CAB INTERIOR, ENGINEER SIDE
4520-105, WITH IR
BNC
P5
J2-9
CH5 +12 V
LVR-29  #18 RED
9
LVR-29A  #18 RED
1
J2-10
CH5 RTN
LVR-30  #18 BLK
10
LVR-30A  #18 BLK
2
CH5 VIDEO
BNC
W-15  RG-59
CAM 6
CAB INTERIOR, CONDUCTOR SIDE
4520-105, WITH IR
BNC
P6
J2-11
CH6 +12 V
LVR-31  #18 RED
11
LVR-31A  #18 RED
1
J2-12
CH6 RTN
LVR-32  #18 BLK
12
LVR-32A  #18 BLK
2
CH6 VIDEO
BNC
W-16  RG-59
BH-1 SHELL IS TOUCHING THE BULKHEAD
W-11A alone: over 20 M, good
W-11B alone: over 20 M, good
Shield to carbody: 0.3 ohm. Must be 1 M or more.
UNIT 2219, WRITE-UP 1: CAM 1 BARS WITH ENGINE RUNNING
Both coax lengths are good by themselves and the camera made no difference. The feed-through between them is what is grounded.
BH-1 is on the short hood bulkhead, left of the cab door. It needs a shoulder washer on EACH side of the panel (print note 6).
Fit kit 4520-117. Shell to carbody must be 1 megohm or more before the coax goes back on.
Packet page 17 of 21.  Unit 2219, write-up 1.  Marked for this repair only, not a drawing revision.  Steps are on page 16.

--- page 18 of 21 ---
UNIT 2219, WRITE-UP 2: recorder never shuts off
E-4471 sheet 2
Where: terminal board TB1. TB1-3 (wake) is being fed straight from TB1-1 (+74 V). The power cable kit ships with a
yellow jumper from terminal 1 to terminal 3 for bench testing. It has to come off before service. It is not on our print.
How close that is: your readings prove TB1-3 is getting battery from somewhere on the TB1 or J1 cable side. You said
TB1 is wired the way the kit came, so the jumper should still be there. Step 2 is to find it.
What your readings show
Your reading
You got
What it tells you
No. 3: TB1-3 to TB1-2, CB-7
open
66.1 V
The fault. It should be 0. It matches TB1-1 exactly (No. 1, 66.1
V).
No. 2: TB1-4 to TB1-2, CB-7
open
0 V
Local Control is off and LVR-3 is dead, as they should be. The
wake is not coming from there.
No. 5: TB1-3 with J1 unplugged
66.1 V
The recorder is not bad. The voltage is there with the recorder
off the line.
No. 4: screen
Wake ON
The recorder is doing what it is told. It shuts off 30 minutes after
wake goes off, and wake never went off.
No. 2 and 3 together
0 V and 66.1 V
Diode D1 is in the right way round and is not shorted. Leave it.
Event file
Last WAKE OFF Mar
5, 09:40
It shut off every night until the kit went in that day. Not once
since.
The spot on the print
The whole marked sheet is the third page of this set. What to do is on the next page.
Unit 2219, write-up 2.  Marked print is page 20.
Page 18 of 21

--- page 19 of 21 ---
UNIT 2219, WRITE-UP 2: what to do, in order
Fill in as you go
From the van: nothing. You can do this one now.
#
Do this
Should read
You read
1
Open CB-41 and CB-7. Check TB1-1, TB1-3 and TB1-4 to TB1-2.
Then unplug J1.
0 V on all three
2
Find the yellow jumper from TB1-1 to TB1-3. Ring 1 to 3 with it on.
Under 1 ohm
3
Take the jumper all the way off. Leave D1, LVR-1, LVR-1A, LVR-3
and LVR-3A where they are. Tighten terminals 1 and 3. Ring 1 to 3
again.
If there is no jumper, or it still rings: lift LVR-3A off TB1-3 and ring
TB1-1 to the lifted wire. If that rings, the J1 cable is shorted inside.
Call Debra before the van loads.
OL
4
Plug in J1. Close CB-41 only. Leave CB-7 open. Measure TB1-3 to
TB1-2.
0 V (was 66.1). Recorder
stays off
5
Close CB-7. Measure TB1-4, then TB1-3, to TB1-2.
The jumper has been doing D1's job since Mar 5, so this is the first
time D1 has had to carry the wake. If TB1-4 is good and TB1-3 is
under 35 V, D1 is open. It comes in power cable kit 4520-101, so
call Debra before the van loads.
Battery voltage at 4. Within
about 1 V of it at 3
6
Watch the status panel.
Amber, then green within 90
seconds
Prove it before you sign it off
#
Check
Must be
You read
A
Open CB-7. Look at Wake on the maintenance screen
OFF at once
B
TB1-3 to TB1-2, CB-7 open
0 V. Must be below 15
C
Status panel
Turns amber
D
Wait for it. Note the time you opened CB-7
Shuts off 30 minutes later
E
Close CB-7 and read the event file
103 WAKE OFF, then 104
SHUTDOWN 30 minutes later,
then power-up
All checks good. Signed ______________________________ Date ______________ Time ___________
Unit 2219, write-up 2.  Marked print is page 20.
Page 19 of 21

--- page 20 of 21 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
ALAFIA & GULF RAILWAY CO.
MECHANICAL ENGINEERING, PALM RIVER SHOP, TAMPA FL
POWER AND WAKE
ALL UNITS 2201-2226
LOCOMOTIVE VIDEO RECORDER (LVR-8)
GP40-3, 2200 CLASS
DWG NO.
E-4471
SHEET / REV
2 OF 6   D
74 VDC FEED AND WAKE CIRCUIT
LOCOMOTIVE
BATTERY / AUX GEN
74 VDC NOM.
+
-
CB-41 LVR 10 A
TB1
LVR-8 RECORDER
J1
LVR-1  #14 RED
LVR-1A  #14 RED
1
A
+74 VDC IN
LVR-2  #14 BLK
LVR-2A  #14 BLK
2
B
74 V NEGATIVE
CB-7 LOCAL CONTROL 30 A
LVR-3  #16 VIO
4
3
D1 1N5406
(ANODE AT TB1-4)
LVR-3A  #16 VIO
C
WAKE (+74 V = ON)
LVR-4  #12 GRN/YEL
D
CHASSIS
GS-1
LVR-50  #18 BLK
TO TB4-10, SHEET 5
NORMAL OPERATION
Wake is fed from the load side of CB-7 through D1. Recorder runs while J1-C is at battery potential.
With CB-7 open, J1-C falls to 0 V and the recorder shuts down when its internal timer expires (maker's manual 4.3).
D1 keeps the LVR wiring from back-feeding the local control circuit.
TB1 and D1 are furnished with the maker's power cable kit. See note 5, sheet 1.
LOOK HERE: YELLOW JUMPER, TB1-1 TO TB1-3
Comes on the kit. Not on this print. Take it off.
CB-7 OPEN: TB1-3 = 66.1 V. Should be 0.
CB-7 OPEN: TB1-4 = 0 V, good
D1 is in right and is blocking. Leave it.
J1 unplugged: TB1-3 still has 66.1 V.
So it is not the recorder.
UNIT 2219, WRITE-UP 2: RECORDER NEVER SHUTS OFF
TB1-3 is being fed straight from TB1-1, around CB-7 and D1. The kit went in March 5 and the recorder has not had a WAKE OFF since.
Open CB-41 AND CB-7. Find the yellow jumper from terminal 1 to terminal 3 and remove it. Leave D1 and all LVR wires as they are.
Your readings prove the feed. They do not show the jumper itself, so look for it and ring 1 to 3 before and after.
Packet page 20 of 21.  Unit 2219, write-up 2.  Marked for this repair only, not a drawing revision.  Steps are on page 19.

--- page 21 of 21 ---
Stores pull list: Mulberry van
Units 2207, 2214 and 2219 together. Alafia & Gulf Railway, Locomotive Electronics. March 16, 2026.
On the van Wednesday, 5:30, with Grace. Only trip this week. All parts are Corvane Rail Systems, for the LVR-8
recorder.
Pulled
Part no.
Description
Qty
Unit
For
[ ]
4520-131
Contact kit, size 16, pins and sockets (10 of
each)
1
2207
CJ-2 contact A. Spares for P8
[ ]
4520-135
Extraction tool, size 16
1
2207
CJ-2 and P8
[ ]
4520-132
Contact kit, size 20, sockets (pack of 20)
1
2214
J5 contact 9
[ ]
4520-134
Extraction tool, size 20
1
2214
J5
[ ]
4520-111
Cable, LMR-195, TNC to TNC, 8 ft, outdoor
1
2214
Roof coax W-7B
[ ]
4520-112
Weather seal kit, outdoor coax joints (seals
two)
1
2214
Both ends of W-7B
[ ]
4520-117
Feed-through kit, isolated BNC bulkhead,

… (the rest is in the original file)
```
