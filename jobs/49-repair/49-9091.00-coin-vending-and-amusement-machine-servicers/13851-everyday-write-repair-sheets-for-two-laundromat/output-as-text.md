# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Spring\_Garden\_Repair\_Sheets.pdf

[Open the file](output/Spring_Garden_Repair_Sheets.pdf) · PDF, 104 KB

```
--- page 1 of 7 ---
SHEET 1: CHANGER
Page 1 of 4
REPAIR SHEET 1: BILL CHANGER
Ardmore FL-220, serial 220-19-0347. Lindley Wash House, Spring Garden St. For Larry, Saturday March 14, 2026.
GET FIRST: parts counter, open till 5:00 Friday
Part no.
What
Qty
Why
220-6401
Fuse, 1 A fast, 5 x 20 mm
2
Must have. One for F4, one spare.
220-3315
Hinge clip for the door cable
1
Must have. The bottom one is missing.
220-3307
Door lamp cable, sockets included
1
Best fix. If the counter has none, go anyway: step 5B splices
the old one with what you have.
Also have on hand: quarters to bring the left hopper up even with the right. Test bills: two $1, two $5, two $10,
one $20. Not needed: hopper, coin sensor, board or bulb.
WHAT'S WRONG
The right hopper pays coins but its coin counter has no power. You read 0.0 at J22 pin 4 to pin 5. It should
be about 12. With no power the counter never sees a coin, so the board lets the motor run its full 5 seconds at
about 10 coins a second. That is the 49 quarters.
Fuse F4 is almost surely blown, and the mashed door cable is what blew it. F4 feeds only two things: the
right coin counter and the cup light. Both are dead, and a new bulb didn't help. The hoppers are fine; your
left/right swap proved that. Nobody has pulled F4 yet, so step 2 checks it before you fix anything.
WATCH OUT: the left hopper is at risk too. The same mashed cable carries power off the left hopper's fuse
(F3) to the out-of-service light. If that wire shorts, the left hopper will dump coins the same way. Don't run
either hopper until the cable is fixed, or unplugged at CN7.
WHERE THINGS ARE (door open)
DOOR, inside
out-of-service light
bill reader
cup light
coin cup
A2 board
SW1, JP3
are here
A1 board
fuses
power supply
CN7
LEFT
hopper
RIGHT
hopper
J21
J22
2
1
A1 BOARD, close up (top right of cabinet)
J1  top edge, 12 V comes in this side
F1
3A slow
F2
3A slow
F3
1A fast
F4
1A fast
F5
2A fast
F6
2A fast
J2
J3
F4 is the 4th fuse from the left. The J3 side is the
bottom. Pin 1 is at the left end of every plug.
1 = fuse F4.   2 = where the cable is mashed.
THE BAD CIRCUIT, start to finish
12 V
supply
F4
1A fast
J3
pin 3
SP2 splice,
4 in. from A1 board
64 orange/black
J22 pin 4: right hopper coin sensor
You read 0.0. Should be about 12.
65 orange/blue
CN7
pin 3
mashed
CUP LIGHT
back to common: 69 black/blue, CN7 pin 4 to J3 pin 6

--- page 2 of 7 ---
SHEET 1: CHANGER
Page 2 of 4
FIND IT AND FIX IT
Switch S1 off and pull the cord out of the wall. S1 alone leaves 115 V inside. Keep it out for steps 1 to 8.
1
S1 off, cord out. Take both bulbs out of the door (cup light and out-of-service light). Cold bulbs read like
a short.
2
Pull F4, 4th from the left on the A1 board. Meter on ohms, end to end. Blown = OL. Good = under 1
ohm. Expect OL. If it reads good, go to “If it doesn't go like this” on page 4. Reading: ________
3
Leave F4 out. Unplug CN7, and unplug the right hopper at J22. Meter on ohms: one lead on the bottom
clip of the F4 holder (J3 side), other lead on J22 pin 5, black/white, on the cabinet side. Must read OL.
Near zero means a short in the cabinet wiring, not the door: stop, leave F4 out, and use Choice 1 on
page 4. Reading: ________
4
Check the cable. Meter on ohms, on the door half of CN7, bulbs still out. Every box must be OL. Bend
the cable at the hinge while you watch. “Door” means bare metal on the door.
CN7 pins
1-2
1-3
1-4
2-3
2-4
3-4
1-door
2-door
3-door
4-door
Before
After fix
Most likely bad: 3-4 or 3-door. If everything reads OL the short comes and goes (the light flickered for a week). Fix
the cable anyway.
Pin 1 = 61 orange/white.  Pin 2 = 66 white/orange.  Pin 3 = 65 orange/blue.  Pin 4 = 69 black/blue.
5
Fix the cable. Do A or B.
A. New cable 220-3307 (best). Swap the whole piece, CN7 to both lamp sockets.
B. Splice the old one. Cut the mashed part out of all four wires, even ones that look fine. One wire at a
time so colors stay matched. Join each with insulated butt splices and 22 ga. wire. Stagger the splices,
cover with heat shrink, and keep them away from the hinge clips. The book allows this for wires that are
crushed but not cut. If one is cut through, don't splice: leave CN7 unplugged and get the cable (page 4,
Choice 2).
Either way: put the new clip 220-3315 at the bottom. The cable sits in both clips, has slack for the door
to open all the way, and never passes between the door edge and the cabinet. Swing the door a few
times and watch it.
6
Do the step 4 readings again and fill in “After fix”. All ten OL before you go on.
7
Put both bulbs back. Plug in CN7. Plug in J22 till both latches click. Put a new 1 A fast fuse in F4.
Never a bigger one.
8
Set the little switches (SW1, on the A2 board) while the power is off. The board only reads them
when power comes on, so always leave it off 10 seconds after a change.
Switch
1
2
3
4
5
6
7
8
Now
ON
ON
ON
ON
OFF
OFF
OFF
OFF
Set to
ON
ON
ON
OFF
ON
OFF
OFF
OFF
What it does
Take $1
Take $5
Take $10
No $20
Hoppers
take
turns
Left:
quarters
Right:
quarters
Normal
Leave the JP3 jumper hanging on one pin. That means both hoppers in use.
Fill the left hopper up even with the right. They trade off one bill at a time, so they only go down
together if they start together. If one gets low, the other does all the work until you fill it.

--- page 3 of 7 ---
SHEET 1: CHANGER
Page 3 of 4
PROVE IT'S FIXED before you lock up
9
Cord in, S1 on, door switch S4 pulled out. Hold S2 RESET 3 seconds. Display must show two dashes.
10
Meter on DC volts, red lead first, black lead second:
Where
Wires
Should read
Weds
Now
J22 pin 4 to pin 5 (right)
64 orange/black to 68
black/white
11.5 to 12.6
0.0
J22 pin 6 to pin 5, sitting
74 violet/yellow to 68
black/white
4.5 to 5.1
4.9
J22 pin 6 to pin 5, coins going
by (do in step 11)
same
Jumps around,
below the sitting
number
4.9, never
moved
J21 pin 4 to pin 5 (left)
63 orange to 67 black/white
11.5 to 12.6
12.1
Across F4, clip to clip
0
not taken
11
Press S3 TEST. Left pays 5 and stops. Press again: right pays 5 and stops. Press again: out-of-service
light comes on for 5 seconds. Go around three times.
12
Cup light is on. Swing the door slowly all the way open and back. The light must not flicker and the
display must not change.
13
Hold S3 3 seconds to see total coins paid, left then right. Write them in the table under step 14.
14
Push S4 back in and close the door. Feed the bills in this order and count every payout. There are two
of each so each hopper gets a turn at each bill.
Bill
$1
$1
$5
$5
$10
$10
$20
Quarters
4
4
20
20
40
40
Must come back
You got
Hold S3: total coins
Left
Right
Before the bills (step 13)
After the bills (open up, S4 out, hold S3 again)
Went up by. Should be 64 each: proves they take turns
15
All of it right? Take your test bills back out of the cash box, lock up, leave it on.
One wrong count means it is not fixed. S1 off and leave it off. From now on, if code 23 or 24 ever shows,
don't reset it and walk away. It means a hopper just paid without counting.

--- page 4 of 7 ---
SHEET 1: CHANGER
Page 4 of 4
IF YOU CAN'T FINISH SATURDAY
Yes, it can run safely on just the left hopper until the truck comes on the 24th, but only with CN7 unplugged
and only after it passes the checks below.
Choice 1: left hopper only. Use this if you run out of time, F4 blows again, step 3 showed a short, or the right
side still miscounts.
a
S1 off, cord out.
b
Unplug CN7. Tape the loose end out of the way of the door. Don't skip this: that cable can knock out the
left hopper's counter too.
c
Take F4 out and leave it out. The left hopper doesn't use it.
d
Push the JP3 jumper down over both pins. That shuts off the right hopper. It can stay where it is.
e
Set SW1 the same as step 8 (4 OFF, 5 ON). Switch 5 does nothing while JP3 is on both pins, so you
won't have to touch it again later.
f
Fill the left hopper. It holds 800 quarters ($200).
g
Off at least 10 seconds, then cord in, S1 on, S4 pulled out. Hold S2 3 seconds for two dashes. J21 pin 4
to pin 5 must read 11.5 to 12.6.
h
Press S3 once: 5 from the left, then stop. Press again: the right must not run. If it does, JP3 isn't on both
pins.
i
S4 in, door closed. $1 = 4, $5 = 20, $10 = 40. Run the $5 three times. $20 must come back. Any wrong
count: S1 off and leave it off.
What to expect: it shuts itself off with code 20 when the left hopper gets down to about 80 quarters. Fill it and it
comes back. The out-of-service light can't come on with CN7 unplugged, so tape up a sign: “If it won't take your
bill, see attendant.”
To go back to normal later: S1 off and cord out. Cable fixed, CN7 in, new fuse in F4, J22 in, JP3 back on one
pin, hoppers filled even. Then steps 9 to 15.
Choice 2: both hoppers, door lights dark. Better than Choice 1 if the door cable is the only thing holding you
up and step 3 read OL. Leave CN7 unplugged and taped back, JP3 on one pin. Put the new fuse in F4, plug J22
in, and do steps 8 to 15. Put up the same sign. Skip the light checks (the third S3 press in step 11, and step 12).
IF IT DOESN'T GO LIKE THIS
What you see
What to do
F4 reads good in step 2
Then the 12 V is lost in a wire. Put F4 back, CN7 unplugged, J22 plugged in, cord in, S1 on.
Black lead on J22 pin 5. Touch red to each in order: F4 top clip, F4 bottom clip, J3 pin 3, the
SP2 splice (4 in. from the A1 board), J22 pin 4. The trouble is between the last 12 and the first
0. Cord out, fix that spot. Fix the door cable too.
New F4 blows
Do not put in the spare. Something is still shorted. Use Choice 1.
J22 pin 4 to 5 reads 12,
but the right side still runs
on
Look at wire 74 violet/yellow, J22 pin 6 to the A2 board plug J5 pin 4. Cord out, should be
under 1 ohm end to end. If the wire is good, use Choice 1.
How I left it (for the truck on the 24th):   [   ] fixed, both hoppers    [   ] Choice 1, left only    [   ] Choice 2, both
hoppers, CN7 unplugged    [   ] off
From the Ardmore FL-220 manual, Issue 5: wiring pages 7 to 9, switches page 6, voltages page 5, checks page 10.

--- page 5 of 7 ---
SHEET 2: GLASSFRONT
Page 1 of 3
REPAIR SHEET 2: GLASSFRONT
Corliss 3508, serial 3508-06218. Lindley Wash House, Spring Garden St. For Larry, Saturday March 14, 2026.
GET FIRST: parts counter, open till 5:00 Friday
Part no.
What
Qty
Why
3508-9002
Pin puller (0.093 in. extraction tool)
1
Only way to get a pin out of the tray plugs.
3508-3322
Double-crimp terminal, 2 x 20 ga.
4
The job takes two. Two spares.
You may not need either one if the wire is broken in the middle (step 6A). You can't tell until the cover is off
Saturday, so have them in hand.
From your kit: 20 ga. stranded wire (must be marked 300 V), open-barrel crimper, butt splices, zip ties, 1/4 in.
nut driver, and the old C6 motor from the office drawer.
Don't buy a motor. One motor really is bad (B3), and the old one in the drawer should fix it.
WHAT'S WRONG: two separate problems
Problem 1: A6, B6 and C6 are one broken wire, not motors. All the number 6 motors share one wire, 46
white/blue. It comes off the board, goes to tray E, then up to D, C, B and A. D6 runs, so the wire is good that far.
C6, B6 and A6 are all past D and all dead. The break is between the tray D plug, pin 8 and the tray C plug, pin
8, or in the crimp at either end.
Your meter agrees. The board does its job (P5 pin 7 drops to 1.0). But pin 8 behind tray C sat at 0 when it should
sit at about 24, and it didn't drop during the test. It's cut off from the board.
Problem 2: B3 is a bad motor. It turns, so its wires are good. The switch sealed inside that tells it “one turn,
stop” isn't working. That's why people got two bags. C6's old motor was most likely never bad; it was on the dead
wire. It goes in B3. The new motor stays in C6.
BACK RIGHT CORNER, trays out, cover off
Tray A
JA
pin 8
8
A6 dead
Tray B
JB
pin 8
8
B6 dead
Tray C
JC
pin 8
8
C6 dead
Tray D
JD
pin 8
8
D6 works
Tray E
JE
pin 8
8
no E6 motor (normal)
BREAK IS IN HERE: the wire between
D and C, or its crimp at either end
46 white/blue
CN1
pin 13
CONTROLLER BOARD (inside door)
Behind the hinged cover, one thumbscrew
fuses
CPU
TP2 (24 V)
TP1
black lead here
P4
P5
pin 7, white/blue
Seen from the front. “Tray plug” on this sheet means the half on the back wall that the tray pushes into. The drawing is simple:
find pin 8 by its color, white/blue, not by counting along the drawing.
From the Corliss 3508 manual, Rev. D: wiring page 9 (this serial number), pin tables page 7, voltages page 5, repairs page
10. Page 8 is for older machines with different wire colors. Don't use it.

--- page 6 of 7 ---
SHEET 2: GLASSFRONT
Page 2 of 3
FIND IT AND FIX IT
Pull the cord out of the wall first. Never plug or unplug P4 or P5 with the power on. It kills the board.
1
Cord out. Unload the trays (a full one can weigh 45 lb). Lift the front about 1 in. and pull straight out.
Take out all five.
2
Back right corner: take out four 1/4 in. hex screws and lift off the harness cover. The five tray plugs (JA to
JE) are held by two ears each. Squeeze the ears and push each plug out toward the corner so you can
get at the wire side. The bad spot is at C and D.
3
On the controller board, unplug P5. Meter on ohms. Touch the wire side of each plug, next to the pin.
Never push a probe in the front; it spreads the pin.
From
To
Should read
Before
After fix
P5 plug pin 7
Tray E plug (JE) pin 8
Under 1 ohm
P5 plug pin 7
Tray D plug (JD) pin 8
Under 1 ohm
JD pin 8
JC pin 8 (tray C)
Under 1 ohm. Expect OL
now: that is the break
JC pin 8
JB pin 8 (tray B)
Under 1 ohm
JC pin 8
JA pin 8 (tray A)
Under 1 ohm
P5 plug pin 7
JC, JB, JA pin 8, each one
Under 1 ohm
skip
JC pin 8
JC pin 7 (45 white/green) and pin 9
(47 white/violet)
OL
JC pin 8
Bare metal of the cabinet
OL
4
If JD to JC reads under 1 ohm, the break comes and goes. Wiggle the wire and tug each crimp while you
watch the meter. If you can't catch it, do 6B anyway.
5
Find the break. Follow the white/blue wire from D up to C. Tug gently at both crimps. Look for a spot
where a tray plug has been rubbing. At each plug two white/blue wires share pin 8: at D one comes up
from E and one goes up to C; at C one comes from D and one goes up to B.
6
Fix it. Do A or B.
A. Broken in the middle, with the splice at least 2 in. away from both plugs and enough slack for the
ends to meet: cut back to clean wire and join with one insulated butt splice. If one splice won't reach, do
B.
B. Broken at a crimp, close to a plug, or too short: run a new piece of 20 ga. wire from D pin 8 to C
pin 8. Do one plug at a time.
• Pin puller in from the front of pin 8, draw the wires out the back. Cut close to the old terminal so you
keep the wire length.
• At D: new wire + the wire from E go into one new 3508-3322. At C: new wire + the wire going up to B
go into the other.
• Crimp both bare wires and both insulations. Don't solder it. No twisted joints. Push it in till it locks and
tug each wire. Tag the new wire “46”.
7
Do the step 3 readings again and fill in “After fix”. All trays still out, P5 still off. Every line must be right.
8
Snap all five plugs back in. Zip-tie the wires so no tray plug can rub them. Cord still out: plug P5 back in.
Leave the cover off for now.

--- page 7 of 7 ---
SHEET 2: GLASSFRONT
Page 3 of 3
SWAP THE B3 MOTOR
9
Cord still out, tray B on the bench. Note how the B3 spiral sits and pull it forward off the motor. Unplug
the two-wire plug, press the two latches, push the motor out the back. Mark it BAD so it doesn't end up
back on the shelf.
10
Put the drawer motor in B3 and plug it in. Leave the spiral off. A used motor has to find its own
stopping spot first.
11
Slide trays B and C back till the front drops. Cord in, pull the door switch S1 out, press SERVICE. Run 5
B 3 three times. It should make one turn and stop, no message.
NO HOME or NO MTR? Then the drawer motor is bad too. Cord out, move the new motor from C6 to B3, and leave
C6 with no motor. Run 5 B 3 again, then 5 C 6 once so C6 shows SOLD OUT. Only then is there a motor to buy: one
3508-2210 for C6. The end count in step 14 will be 35 until it's in.
PROVE IT'S FIXED before you lock up
12
Leave the cord in. Live reading, the same way you did it Wednesday, tray C plugged in. DC volts, black
lead on TP1, red on the wire side of tray C plug pin 8. Run 5 C 6.
Tray C pin 8, white/blue
Should read
Weds
Now
Sitting
23 to 25
0
While it tests C6
0.7 to 1.3, and the motor turns
23.4
13
Cord out. Put the B3 spiral on with its front end pointing straight down (6 o'clock). Look at C6 too: that
motor is at its stop now, so its spiral should also point straight down. If not, pull it forward and set it.
Harness cover back on, four screws. All trays in till the fronts drop.
14
Cord in, S1 out, SERVICE. Run 5 # twice. It must end 36 OF 36 (you had 33) with no NO MTR and no
NO HOME.
36 OF 36 by itself doesn't clear B3. A motor that spins without stopping still gets counted. Watch B3:
one turn, stops within a quarter turn of where it started.
15
Press 3 for the error list. Hold CLR 3 seconds to erase it. Run 5 # once more, then look again. It must
stay empty. Don't use function 6 (recount). You were right to leave it alone: it would hide a dead motor
instead of fixing it.
16
Load the trays. Close the door and buy one each from A6, B6 and C6, and two from B3. One item per
sale, every time. None of them should say SOLD OUT.
IF IT DOESN'T GO LIKE THIS
What you see
What to do
Ohms are all good but C6
still says NO MTR
Check that tray C is pushed in till it drops and that the two-wire plug on the C6 motor is on.
Check that pin 8 is locked in the tray C plug and didn’t push out the back.
C6 works, B6 or A6 still NO
MTR
Same wire, one plug higher. Cord out, P5 off, trays out: check JC to JB, then JB to JA, pin 8.
Fix it the same way.
Two motors run at once
Pin 8 is touching a neighbor, or a wire went back in the wrong hole. Cord out and repeat the
OL checks in step 3. If they pass, pull trays one at a time to see which tray it’s in.
P5 to JD is not under 1 ohm
That doesn’t fit what you found Wednesday. Check P5 is the plug you’re on and you’re on
white/blue. If it still reads OL, write the numbers down and stop.
If you can't finish Saturday: the machine can sell from everything else. Cut no wire you can't finish that day.
With the cord out, tape off any loose end, plug P5 in, put the cover on, trays in, then plug in the cord. The bad
selections stay SOLD OUT on their own. Don't erase the error list until they're fixed, or they'll go back on sale.
How I left it (for the truck on the 24th):   [   ] all fixed    [   ] only the wire fixed    [   ] only B3 fixed    [   ] neither
```
