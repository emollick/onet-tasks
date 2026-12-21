# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NTS\_SafetyCircuit\_Handout.pdf

[Open the file](output/NTS_SafetyCircuit_Handout.pdf) · PDF, 48 KB

```
--- page 1 of 2 ---
CF-2400 safety circuit: meter guide
SAFETY. Live checks: qualified persons only. Safety glasses, Class 00 rubber gloves with leather protectors,
arc flash label clothing, no jewelry, CAT III 600 V meter with fused leads. SW2 to SW5 OFF and everyone
clear before START. Line side of DISC1 stays at 480 V with DISC1 off: lock out at the service disconnect,
then prove meter, test for zero, prove meter again. Never jumper, tape down or bypass a safety device.
E-stop
button
ES1
Housing
high limit
HL1
Plenum
high limit
HL2
Column
overtemp
GT1
Overflow
lid switch
DL1
Fan
motor
OL1
Load
auger
OL2
Unload
auger
OL3
10
11
12
13
14
15
16
17
18
G
PL1
green
2
PB2 START
CR1
A1
A2
CR1 seal-in
18
19
2
Before you open the panel: look at the lights, walk around the dryer, ask what it was doing when it quit. Green
out: walk 10 to 18. Green on but no start: go to wire 19.
Walk it. Black lead stays on 2, red lead moves.
1. Wire 10 first. Want 110 to 126 V. If not, stop and fix that.
2. Then 11 to 18. Each should match wire 10 within 1 V. Write each one on the ticket.
3. Stop at the first wire that does not match. The trouble is between it and the wire before.
4. After a repair, check the rest. More than one can be open.
You read (to wire 2)
What it means, what to do
Wire 10 dead, both lights out
Check wire 1 at FU3. Hot: FU3 is open. Find the short before you fit a new
5 A fuse. Dead: check T1, FU1, FU2 and the 480 V supply.
Hot, then 0 V
The device or wiring between those two wires is open.
Hot, then about 5 to 40 V
Probably a ghost. Switch to LoZ. Falls to about 0: the wire is dead.
START held: 3 V or more lost from
one wire to the next
Bad contact or connection there. Lock out and repair it. CR1 needs 102 V
to pull in. Below that it hums, chatters or stays out.
Low volts across a device
Does not prove it is closed. Another one may be open too. Use wire 2.
Green on, START held: 19 is 0 V
START contact (PB2), 18 to 19.
19 hot, 0 V across CR1 coil
Loose wire at A1 or A2.
120 V across coil, no pull-in
CR1 coil. Lock out, lift 19, ohm it: 260 to 320 is good, OL is open.
Runs only with START held
CR1 seal-in contact, 18 to 19. Lock out, lift one wire, push CR1 in by hand,
ohm it: under 1 ohm is good.
Tripped
Find out why first, then reset once. Trips again: lock out, find it.
ES1 panel door
Pushed in. Ask why before you pull it out.
HL1 housing, 200 °F
Chaff or a nest in housing, fan slow or backward, flame burning back
HL2 plenum, 275 °F
Plugged column screens, gas pressure or mod valve too high, fan belt slipping
GT1 column, 210 °F
Grain not moving, fines or a cob bridged, unload auger stopped, burner on
DL1 overflow lid
Trash under lid, bent hinge, take-away auger stopped or plugged
OL1, 2, 3 in panel
Plugged auger, wet grain, low or uneven volts, loose lug, bearing, dial setting
Nishna Technician School
From sheet E-3 Rev D and manual Sec. 7 Rev 4

--- page 2 of 2 ---
Practice: our own CF-2400 calls
On paper only. Readings are volts to wire 2 unless it says across, as written on the ticket. Do 1 to 4 first.
1. Quit, green light out. 10 thru 15 120. 16-0.
What is open?
What do you look for before you reset it?
2. Green light out. 10-121, 11-121, 12-26 on the regular setting.
What one meter check comes next, and why?
If that reads 0, what is open? Could it be the transformer?
3. Relay chatters on START, green light dims. START held: 13-119, 14-88, 18-88.
How many volts are lost, and between which wires?
What is bad? Is it the relay? How do you know?
4. Green light on, START does nothing. Three dryers.
Dryer
Ticket readings
What is bad?
What do you do next?
A
18-120. 19-0 with START held.
B
18-120. 19-120 with START held.
120 across CR1 coil, no pull in.
C
19-120 with START held, but 0
across CR1 coil.
5. Both lights out. 10-0, wire 1-120. FU3 blown. New one blew right off.
What is wrong?
What do you do before you fit another fuse?
6. Runs only while you hold START. CR1 pulls in with START held, drops on release.
Which part is not doing its job?
How would you prove it with the power locked out?
Nishna Technician School
Stuck? Last hot wire, first bad wire, what is between?
```

## NTS\_SafetyCircuit\_Key.pdf

[Open the file](output/NTS_SafetyCircuit_Key.pdf) · PDF, 64 KB

```
--- page 1 of 3 ---
Nishna Technician School. Instructor copy.
Page 1
Answer key: CF-2400 safety circuit practice
For the instructor. Please do not copy for the class. “Found” is what the ticket says fixed it. Circuit facts
are from sheet E-3 Rev D and manual Section 7 Rev 4. Give credit for the reasoning, even if the
wording is different.
Problem 1. Quit, green light out
10 thru 15 120. 16-0.
Answer: OL1, the fan motor overload, is open.
Why: Wire 15 is hot and wire 16 is dead. Only OL1 is between 15 and 16. Everything from 10 to 15 is
proved good.
Before the reset: Find out why the fan motor drew too much. For a fan motor that means a loose lug,
low or uneven voltage, a bad bearing, or the overload dial set wrong.
Found: Loose lug, L2 at the fan contactor M1. Locked out, cleaned and torqued, overload reset. Amps
even on all three legs.
If they say “replace OL1”: An overload that trips has usually done its job. The manual says find the
cause first (7.8).
Problem 2. Green light out
10-121, 11-121, 12-26 on the regular setting.
Answer: Next check is wire 12 again on LoZ. If it reads 0, HL1, the fan/heater housing high limit, is
open. It is not the transformer.
Why: 26 V is inside the 5 to 40 V ghost range, and the HL1 wires run beside the motor leads. A ghost
falls to about zero on LoZ. A real supply does not (7.7). T1 feeds wire 10 through FU3, and wire 10 has
121 V, so both are good.
Found: 0 on LoZ. HL1 was tripped. Chaff and a mouse nest were packed in the housing. Cleaned out,
then reset.
If they say “weak transformer”: Ask what wire 10 would read if the transformer were weak. It would
be low too.
Problem 3. Relay chatters on START, green light dims
START held: 13-119, 14-88, 18-88.
Answer: 119 − 88 = 31 V lost between wires 13 and 14. There is a bad contact or connection at GT1.
The relay is not the problem.
Why: A closed device should lose less than 0.5 V. At 3 V or more, repair it (7.5). From 14 to 18 nothing
more is lost, so the rest of the string is good. CR1 needs at least 102 V to pull in and it is getting 88, so it
chatters.
Found: GT1 was closed, but the wire terminal on it was burnt. Locked out, cut back, new terminal. Then
0.2 V across and CR1 pulled in solid.
If they say “replace GT1”: Close. They have the right spot. Lock out and look at the terminals before
you condemn the switch.
If they say “ghost”: 88 V is well above the usual 5 to 40 V, and the relay is trying to pull in on it. LoZ
would settle it.

--- page 2 of 3 ---
Nishna Technician School. Instructor copy.
Page 2
Problem 4. Green light on, START does nothing
In all three the string is good, because the green light is on. Keep walking: wire 19 with START held,
then across the coil.
Dryer
What is bad
Why
Next step and what was found
A
START contact,
PB2
18 is hot. With START held, 19 is
still dead. Only PB2 is between them
while CR1 is out.
Lock out and check the contact
and its wires. Found: new START
contact block fixed it.
B
CR1 coil
The coil has its full 120 V and does
nothing with it.
Lock out, lift wire 19, ohm the coil.
260 to 320 is good, OL is open.
Found: coil open, new CR1.
C
A wire at the coil,
A1 or A2
19 is hot at TB1 but there is no
voltage across the coil, so one side
is not connected.
Lock out, check and tighten both
coil wires. Found: wire 2 loose at
A2. Tightened, no parts.
Problem 5. Both lights out
10-0, wire 1-120. FU3 blown. New one blew right off.
Answer: FU3 is open because a wire past it is shorted to ground. Lock out and find the short before
another fuse goes in. Use a 5 A time delay fuse, never a larger one.
Why: Wire 1 is hot and wire 10 is dead, so the fuse between them is open. A new fuse that blows at
once means the fault is still there. It blew right off, so look first at the wires that are hot without START:
10 to 18, and the devices and lights on them.
How to find it: Power locked out and FU3 out. Lift wires at TB1 to split the string, and ohm each section
to ground. The bad section reads near zero. Also look for rubbed spots where wires cross a metal edge.
Found: Wire 12 (HL1 to HL2) rubbed through on the housing edge. Repaired, grommet added, new
fuse.
Problem 6. Runs only while you hold START
CR1 pulls in with START held, drops on release.
Answer: The CR1 seal-in contact, 18 to 19 on rung 4, is not closing.
Why: It runs with START held, so the string, the START contact, the coil and the 10 to 20 contact all
work. The seal-in is the only thing that should hold CR1 in after the button is let go.
Proof: Power locked out, one wire lifted, push CR1 in by hand and ohm the contact. Under 1 ohm is
good. OL is open.
Found: OL. New CR1, because the contact is part of the relay.
If they say “START button”: If the START contact were bad, it would not run while held.
Class call, slides 16 and 17: you are the meter
Wire to 2
10
11
12
13
14
15
16
17
18
First walk
120
120
120
120
120
0
0
0
0
After lid is cleared
120
120
120
120
120
120
120
0
0
Answer: DL1 is open first (hot on 14, dead on 15). With the lid cleared, OL2 is open (hot on 16, dead on
17). If someone asks for the reading across DL1, say 3 V. It read low because OL2 was open too, so
the meter had no path to neutral. The ticket gives wires 14 to 17. The other readings follow from those.
Found: trash under the lid, and the load auger had tripped on 29% corn. Auger cleared, then OL2 reset.

--- page 3 of 3 ---
Nishna Technician School. Instructor copy.
Page 3
Questions on the slides and in the notes
Slide 6. Overflow lid lifts: wires 15, 16, 17 and 18 go dead.
Slide 8. Fan and augers run, no flame: not the safety circuit. It is a burner problem, manual Section 8.
Slide 9. Runs only with START held: number 3, the seal-in, is missing.
Slide 10. 120 on wire 10 and 120 on wire 11: ES1, the E-stop, is cleared.
Slide 12. Wire 10 at 120, wire 14 at 18: not the transformer. Check wire 14 on LoZ.
Slide 13. Bad connection or ghost? LoZ. A ghost falls to about zero, a bad connection does not.
Slide 25. Wires 10 to 16 good, 17 dead: OL2, the load auger overload. Find out why it tripped before
you reset it.
Spare calls, if you have time left
Read this out
Answer
Quit, green light out. 10 thru 17 120. 18-0.
OL3, the unload auger overload. Found: fines packed
in the unload auger. Cleared, then reset.
Green light out. 10-120, 11-0.
ES1. The E-stop was pushed in. Pulled out, light came
on. Ask why it was pushed.
Fan and augers run, no flame. 21-120, 22-0.
Not the safety circuit. APS1, the air proving switch, on
the burner rung. Found: plugged tube, blown out.
```

## NTS\_SafetyCircuit\_Slides.pptx

[Open the file](output/NTS_SafetyCircuit_Slides.pptx) · PowerPoint slides, 123 KB

**Slide 1**

CF-2400 safety circuit: find it with the meter

For Boone Forks Grain Equipment technicians  
1 hour, October 2026

Nishna Technician School

‹#›

*Speaker notes:* Before class (not read aloud): Print one handout per person, front and back. Put out pencils, a lock and tag, the Class 00 gloves with leather protectors, and one shop meter that has a LoZ setting. This whole hour is done on paper. Nobody opens a live panel.<br>Say: Morning, everybody. This hour is about one circuit, the safety circuit on the CF-2400. When it goes down, the dryer is dead and the customer has wet corn waiting. By 8:00 you'll be able to find the bad device with a meter, at the panel, before you order a part. I'll talk for about the first 25 minutes. The rest is you working calls that came through this shop this fall. Take a handout. The front goes in your truck. The back is for later, so leave it face down for now.<br>Time: 1 min (7:00 to 7:01)

---

**Slide 2**

We went back on 5 of 14 safety circuit calls

Nishna Technician School

‹#›

Source: CF-2400 safety circuit calls, Sept 9 to Oct 9, 2026. A return trip counts with its first call.

BACK

BACK

BACK

BACK

BACK

OK

OK

OK

OK

OK

OK

OK

OK

OK

Dark: first trip did not fix it.  Light: fixed on the first trip.

\$480.65

spent on those 5 first trips for parts that were not the problem

*Speaker notes:* Say: Here is why we're doing this. From September 9 to October 9 we had 14 CF-2400 safety circuit calls. Each block is one call. On the five dark ones the first trip didn't fix it and we had to drive back. On those five first trips we put in \$480.65 worth of parts, and none of those parts was the problem. That doesn't count the second drive, or the farmer sitting there with a full wet bin.<br>I'm not going to say whose calls they were, and it doesn't matter. Anybody who has done this work has changed a good part. But on three of those five, there isn't one meter reading on the first ticket. The other two had readings, and the readings were pointing right at the trouble. Today is about taking the readings and knowing what they say.<br>If anyone asks: the count is 14 calls, with a return trip counted as part of the same call. TS-1200s are left out because that is a different circuit. If someone guesses which call was whose, just move on.<br>Time: 2 min (7:01 to 7:03)

---

**Slide 3**

Lock it out. DISC1 off is not enough.

480 and 120 volts are both in this panel  
The line side of DISC1 stays at 480 V with DISC1 turned off  
Lock out and tag out at the service disconnect  
Prove it dead: meter on a known live source, then test for zero volts, then prove the meter again

Nishna Technician School

‹#›

Source: Manual Rev 4, Sec. 7, Danger notice. Sheet E-3, Rev D, note 4.

*Speaker notes:* Say: Safety comes before any readings. This panel holds 480 volts and 120 volts. Look at the first line. With DISC1 turned off, the line side of DISC1 still has 480 on it. Turning the handle on the panel does not make the panel dead. You lock out and tag out at the service disconnect.<br>(Hold up the lock and tag.)<br>Then you prove it. Put your meter on a source you know is live and see that it reads. Test the panel for zero. Then go back to the live source and make sure the meter still works. If you skip that last step, a dead meter and a dead panel look the same. We do that before any hand touches a conductor, and before any ohm check.<br>Time: 2 min (7:03 to 7:05)

---

**Slide 4**

Live checks: qualified people, right gear

Qualified persons only for live checks at TB1  
Safety glasses, and no jewelry  
Class 00 rubber gloves with leather protectors over them  
Clothing called for on the arc flash label on the panel door  
Meter rated CAT III 600 V or better, with fused leads

Nishna Technician School

‹#›

Source: Manual Rev 4, Sec. 7, Warning notice.

*Speaker notes:* Say: Most of what we do today is a live voltage check at the terminal strip. The manual says that is for qualified persons only. If I haven't told you that you're qualified for live checks, you don't do them alone. You ask me or you take somebody with you.<br>(Hold up the gloves and the meter.)<br>Safety glasses. Class 00 rubber gloves with the leathers over them. The clothing the label on the panel door calls for. Rings and watches off. And a meter rated CAT III 600 volts or better, with fused leads.<br>Time: 1 min (7:05 to 7:06)

---

**Slide 5**

Switches OFF, people clear, no bypassing

SW2, SW3, SW4 and SW5 OFF before you press START. If one is on, a motor or the burner can start the moment CR1 pulls in.  
Everyone clear of the augers and out of the plenum and bins  
Never jumper, tape down or bypass a safety device, for testing or to finish a load. A bypassed high limit can burn down the dryer.

Nishna Technician School

‹#›

Source: Manual Rev 4, Sec. 7, Danger and Warning notices.

*Speaker notes:* Say: Three rules for every test. One: turn the fan, burner, load and unload switches off before you press START. Those are SW2, 3, 4 and 5. If one is on, a motor or the burner can start the second the relay pulls in. Two: everybody clear of the augers, and nobody in the plenum or the bins. Three: never jumper, tape down or bypass a limit, a lid switch, an overload or an E-stop. Not to test it. Not to finish a load. A bypassed high limit can burn down the dryer. You won't need to anyway, because the meter will tell you which one is open.<br>Time: 1 min (7:06 to 7:07)

---

**Slide 6**

Eight closed switches, one after another

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rung 2. Manual Rev 4, Sec. 7.1.

E-stop  
button

ES1

Housing  
high limit

HL1

Plenum  
high limit

HL2

Column  
overtemp

GT1

Overflow  
lid switch

DL1

Fan  
motor

OL1

Load  
auger

OL2

Unload  
auger

OL3

10

11

12

13

14

15

16

17

18

G

PL1  
green

2

All eight closed: wire 18 is hot and the green light is on.  
Any one opens: every wire after it goes dead and the dryer stops.  
If the overflow lid lifts, which wires go dead?

*Speaker notes:* Say: This is the whole safety circuit. Follow it with me, left to right. 120 volts comes in on wire 10. It goes through the E-stop and comes out as wire 11. Through the fan and heater high limit, and it's wire 12. Plenum high limit, 13. Grain column, 14. Overflow lid, 15. Then three motor overloads: fan, load auger, unload auger. It comes out on wire 18 and lights the green light.<br>Every one of these is closed when the dryer is ready to run. They're in a row, so if any one opens, everything after it goes dead. The wire number changes every time you go through a device. That is what makes this easy to check.<br>Ask: If the overflow lid lifts, which wires go dead?<br>Give them a few seconds.<br>Time: 2 min (7:07 to 7:09)<br>Answer: 15, 16, 17 and 18. The lid switch DL1 sits between 14 and 15, so 10 through 14 stay hot.

---

**Slide 7**

Eight devices all over, one place to check

Nishna Technician School

‹#›

Source: Manual Rev 4, Sec. 7.4, Figure 7-1.

Load auger

Grain column

Plenum (inside)

Fan/  
heater  
housing

Panel  
TB1

Unload auger

1

2

3

4

5

6

1 ES1: panel door  
2 HL1: top of housing  
3 HL2: plenum, fan end  
4 GT1: grain column  
5 DL1: overflow lid  
6 OL1-OL3: inside panel  
All the wires land on TB1 in the panel.

*Speaker notes:* Say: Here is where those eight live. E-stop on the panel door. HL1 on top of the fan and heater housing. HL2 in the plenum at the fan end. Grain temperature in the column. Lid switch way down at the discharge. The three overloads are inside the panel.<br>You could spend an hour climbing around to look at all that. You don't have to. Every one of those wires comes back to terminal strip TB1, lower left in the panel, and the terminal number is the wire number. Check it there first. Then walk to the one device that's bad.<br>Time: 1 min (7:09 to 7:10)

---

**Slide 8**

Two lights tell you where to start

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rungs 1 and 2. Manual Rev 4, Sec. 7.2 and 7.6.

| White PL2 | Green PL1 | Start here |
|---|---|---|
| OFF | OFF | No control power. Check FU3, T1 and the 480 V supply. |
| ON | OFF | Safety string is open. Walk wires 10 to 18. |
| ON | ON | String is good. If START does nothing, check PB2, CR1 and their wires. |

Fan and augers run, but no flame. Is that the safety circuit?

*Speaker notes:* Say: Before you open the panel, look at the two lights. White is control power. Green means the whole safety string is closed.<br>Both out: you've got no control power. Start at the fuse, FU3, and the transformer. White on, green out: something between wire 10 and wire 18 is open. Both on and START does nothing: the string is fine. Leave the limits alone. Your trouble is in the START button, the relay or their wires.<br>While you're out there, take one lap. Is the E-stop pulled out? Is the overflow lid down? Is anything packed in the housing? Ask the operator what it was doing when it quit. A light can burn out, so the lights tell you where to start. The meter tells you for sure.<br>Ask: The fan and augers run but the burner won't light. Is that the safety circuit?<br>Time: 2 min (7:10 to 7:12)<br>Answer: No. If the safety circuit were open, the fan and augers would be dead too. That is a burner problem, manual Section 8. The air switch APS1 is on the burner rung and is not part of this string.

---

**Slide 9**

START pulls CR1 in, then CR1 holds itself

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rungs 3 to 5. Manual Rev 4, Sec. 7.2.

PB2 START

CR1

A1

A2

CR1 seal-in

18

19

2

CR1

10

20

to SW2 to SW5: fan, burner, augers

1

2

3

4

1  Press START: wire 19 goes hot  
2  Coil is powered: CR1 pulls in  
3  Seal-in closes: let go of START

4  Wire 20 goes hot: controls live  
Runs only while START is held? Which number is missing?

*Speaker notes:* Say: Now the starting part. Follow the numbers. One: you press START and wire 19 goes hot. Two: that powers the relay coil, CR1, and the relay pulls in. Three: the relay closes a contact right around the START button, between 18 and 19. That's the seal-in. Now you can let go and the relay holds itself in. Four: a second contact on the same relay closes and feeds wire 20. Wire 20 runs the fan, burner and augers.<br>If a safety device opens, wire 18 goes dead, the relay drops out, and everything stops together. When the device closes again, nothing starts until somebody presses START. That's on purpose.<br>Ask: The dryer runs while you hold START and quits when you let go. Which number isn't happening?<br>Time: 2 min (7:12 to 7:14)<br>Answer: Number 3, the seal-in. The button and the coil must be working or it wouldn't run at all. They will see this one again as problem 6.

---

**Slide 10**

Black lead stays on 2. Red lead walks.

Nishna Technician School

‹#›

Source: Manual Rev 4, Sec. 7.5 and 7.7. Sheet E-3, Rev D, note 1.

2

10

11

12

13

14

15

16

17

18

BLACK

RED

one terminal at a time

1  Gear on, people clear, SW2 to SW5 OFF.  
2  Wire 10 first: 110 to 126 V. If not, stop and fix that.  
3  Then 11, 12, 13 on to 18. Each should match wire 10 within 1 V.  
4  Stop at the first wire that does not match.  
5  The trouble is between that wire and the one before it.

*Speaker notes:* Say: This is the whole method. Switches off. Black lead goes on terminal 2, that's neutral, and it stays there. You only move the red lead.<br>Always start with wire 10. If 10 isn't between 110 and 126 volts, stop. Nothing past it means anything until you get 10 back. If 10 is good, go to 11, then 12, then 13, right down the strip. Every wire should read the same as 10, within a volt. The first one that doesn't is where you stop. The trouble is between that wire and the one before it. It's either the device or the wiring on it.<br>Why not just put a lead on each side of a device? Because reading across can fool you, and I'll show you how in a few minutes. Readings to wire 2 don't.<br>Write every number down as you go.<br>Do: Have one person point to the terminals on the screen in order and say the wire numbers out loud. Then hold up the shop meter and show them where LoZ is.<br>Ask: You read 120 on wire 10 and 120 on wire 11. Which device did you just clear?<br>Time: 3 min (7:14 to 7:17)<br>Answer: ES1, the E-stop. Power went in on 10 and came out on 11.

---

**Slide 11**

The first dead wire names the device

Nishna Technician School

‹#›

Source: One of our calls. Sheet E-3, Rev D, rung 2. Manual Rev 4, Sec. 7.5 and 7.8.

E-stop  
button

ES1

Housing  
high limit

HL1

Plenum  
high limit

HL2

OPEN

Column  
overtemp

GT1

Overflow  
lid switch

DL1

Fan  
motor

OL1

Load  
auger

OL2

Unload  
auger

OL3

10

121 V

11

121 V

12

121 V

13

0 V

14

15

16

17

18

G

PL1  
green

2

Hot on 12, dead on 13: HL2, the plenum high limit, is open.  
Why it tripped: column screens plugged with fines. Cleaned, reset, no parts.

*Speaker notes:* Say: Here's one of ours. The dryer quit overnight, green light out. 10 has 121. 11 has 121. 12 has 121. 13 has nothing. Hot on 12, dead on 13. The only thing between 12 and 13 is HL2, the plenum high limit. Four readings, and we know where to walk.<br>The limit wasn't a bad part. The column screens were plugged with fines, the plenum ran hot, and HL2 did its job. Screens got cleaned, HL2 got reset, the dryer ran an hour. Parts cost: nothing.<br>Time: 1 min (7:17 to 7:18)

---

**Slide 12**

A few volts can be a ghost. Use LoZ.

Nishna Technician School

‹#›

Source: Manual Rev 4, Sec. 7.7. Meter readings are a made-up example.

18 V

Regular setting

0 V

LoZ setting

Same wire, same spot.  
It fell to about zero, so it is a ghost. Call the wire dead.

A ghost is usually 5 to 40 V on a wire that is open at one end.  
Real voltage does not fall away on LoZ.  
10 reads 120. 14 reads 18 on the regular setting. Weak transformer?

*Speaker notes:* Say: Now the readings that fool people. Some of your dead wires won't read zero. They'll read 10, 20, 30 volts. That's a ghost. The wire is open at one end and it runs right beside the motor leads, so it picks up a little voltage, and a digital meter is sensitive enough to show it. There's nothing behind it.<br>The manual says usually 5 to 40 volts. You'll see it most on the wires to HL1, HL2 and the grain column.<br>So turn the meter to LoZ and read it again. LoZ puts a small load on the wire. A ghost falls to about zero. Real voltage stays put. If it falls away, call that wire dead and you've found your open device.<br>These meter readings are a made-up example.<br>Ask: Wire 10 reads 120. Wire 14 reads 18 on the regular setting. Could that be a weak transformer?<br>Time: 2 min (7:18 to 7:20)<br>Answer: No. The transformer feeds wire 10, and wire 10 is good. A weak transformer would pull wire 10 down too. Go to LoZ.

---

**Slide 13**

Low volts under load: a bad connection

Nishna Technician School

‹#›

Source: Manual Rev 4, Sec. 7.5 and 7.7. Readings are a made-up example.

Fan  
motor

OL1

Load  
auger

OL2

Unload  
auger

OL3

15

120 V

16

96 V

17

96 V

18

96 V

START held,  
switches OFF

24 V lost

Hold START to load the circuit. A burnt or loose connection can look fine until current flows.  
3 V or more across a closed device: repair the contact or connection.  
CR1 needs at least 102 V. Under that it hums, chatters or stays out.

*Speaker notes:* Say: Here's the other kind of low reading. This one is real voltage, but some of it is getting lost on the way. It's what you get from a burnt terminal or a loose screw. And it can hide. With no current flowing, a bad connection can read normal. So you hold START to put the relay's load on it, and you read again. Switches off, people clear, like we said.<br>This one is made up. Hold START, 120 on wire 15, 96 on wire 16. We lost 24 volts between them. Anything 3 volts or more across a closed device needs the contact or the connection fixed.<br>The relay needs at least 102 volts to pull in. Give it 96 and it'll hum or chatter or just sit there. That isn't the relay's fault. It's starving.<br>Ask: How do you tell this from a ghost?<br>Time: 2 min (7:20 to 7:22)<br>Answer: LoZ. A ghost falls to about zero. This one holds, because there is a real supply behind it. Also, a ghost is usually 40 volts or less.

---

**Slide 14**

Green light, no start: keep walking

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rung 3. Manual Rev 4, Sec. 7.5.

PB2 START

CR1

A1

A2

CR1 seal-in

18

19

2

1

2

| 1. Hold START, 19 to 2 | 2. Across the coil | Trouble is at |
|---|---|---|
| 0 V |   | START contact, PB2 |
| 120 V | 0 V | Loose wire at A1 or A2 |
| 120 V | 120 V, no pull-in | CR1 coil. Ohm it, locked out. |

*Speaker notes:* Say: Green light's on but START does nothing. Same idea, we just keep walking. The string is good, so don't touch the limits.<br>Point 1 on the drawing: have somebody hold START and read wire 19 to wire 2. If it's dead, the power isn't getting through the START contact. If 19 is hot, go to point 2: put your leads right across the coil, A1 and A2. If you get nothing there, the voltage isn't reaching the coil, so look for a loose wire at A1 or A2. If you get 120 right across the coil and it still won't pull in, the coil is bad.<br>To be sure of a coil, lock out, lift wire 19 and ohm it. Good is about 290, and 260 to 320 is OK. Open reads OL.<br>Three different faults and they all look the same from outside the panel. That's why we don't just grab a relay.<br>Time: 2 min (7:22 to 7:24)

---

**Slide 15**

Find out why it tripped, then reset

A tripped limit or overload has usually done its job  
Find the cause and fix it first. Plugged screens, a nest in the housing, a loose lug, a jammed auger.  
Reset it once.  
If it trips again, shut down and lock out until you find the cause

Nishna Technician School

‹#›

Source: Manual Rev 4, Sec. 7.8.

*Speaker notes:* Say: One more thing before you work. A limit or an overload that trips has usually done its job. If you just push the button and drive off, you'll be back. Find out why first, fix that, and then reset it once. If it trips again after one reset, shut down and lock out until you know why.<br>The chart at the bottom of your handout tells you what to look for on each device. Plugged screens, a nest in the housing, a loose lug, a stuck auger. On these calls the thing you found IS the repair.<br>Time: 1 min (7:24 to 7:25)

---

**Slide 16**

You call the wire. I am the meter.

Nishna Technician School

‹#›

Source: One of our calls.

The ticket says: Green light out.

E-stop  
button

ES1

Housing  
high limit

HL1

Plenum  
high limit

HL2

Column  
overtemp

GT1

Overflow  
lid switch

DL1

Fan  
motor

OL1

Load  
auger

OL2

Unload  
auger

OL3

10

11

12

13

14

15

16

17

18

G

PL1  
green

2

Name a wire and I will tell you what it reads to wire 2. Nobody names a part until we find hot next to dead.

*Speaker notes:* Say: Let's do one together. This is a real call. Green light out. I'm the meter. You tell me where to put the red lead and I'll tell you what it reads. The black lead is on 2. Nobody names a part until we have a hot wire right next to a dead one.<br>Do: Go around the room. Each person calls one wire. Let somebody volunteer to start, and make sure every new tech gets a turn. Write the readings on the whiteboard.<br>FIRST WALK, say: 10, 11, 12, 13 and 14 read 120. 15, 16, 17 and 18 read 0.<br>If they ask for across DL1, 14 to 15: 3 volts. Act puzzled. Don't explain it yet.<br>When somebody says DL1, the lid switch: "Right. There was trash under the lid. You clear it, the lid closes. The green light is still out. Now what?"<br>SECOND WALK, say: 10 through 16 read 120. 17 and 18 read 0.<br>When somebody says OL2, the load auger overload, stop there and click.<br>Time: 4 min (7:25 to 7:29)<br>Answer: Two devices were open. DL1, then OL2. The ticket has 14 at 120 and 15 at 0, then 16 at 120 and 17 at 0. The other wires follow from those.

---

**Slide 17**

Two were open. Fix one, keep walking.

Nishna Technician School

‹#›

Source: One of our calls. Sheet E-3, Rev D, rung 2. Manual Rev 4, Sec. 7.7.

E-stop  
button

ES1

Housing  
high limit

HL1

Plenum  
high limit

HL2

Column  
overtemp

GT1

Overflow  
lid switch

DL1

OPEN

Fan  
motor

OL1

Load  
auger

OL2

OPEN

Unload  
auger

OL3

10

11

12

13

14

120 V

15

0 V

16

120 V

17

0 V

18

G

PL1  
green

2

First walk

After the lid was cleared

Across DL1 the meter read only 3 V, and DL1 was wide open.  
Reading across a device can fool you. Trust the readings to wire 2.

*Speaker notes:* Say: Two open at once. The trash was under the lid, and the load auger had tripped on 29 percent corn. If you quit walking after the first one, you're back there tomorrow. Fix one, then walk the rest of the string.<br>Now look at the bottom. With the lid switch wide open, the meter read only 3 volts across it. A lot of people would say 3 volts, it's closed, it's fine. You only get 120 across an open switch when everything after it is closed all the way back to neutral. Here the overload was open too, so the meter had no path, and it read next to nothing. That's why we read to wire 2. Wire 15 to wire 2 said zero, and that was the truth.<br>Time: 2 min (7:29 to 7:31)

---

**Slide 18**

Your turn: problems 1 to 4, in pairs

14 minutes, on paper, back of the handout  
For each call write: what is bad, and what you do next  
Use the meter guide on the front  
Done early? Go on to 5 and 6  
Stuck? Find the last hot wire and the first one that is not.

Nishna Technician School

‹#›

Source: Our own CF-2400 calls, Sept 9 to Oct 9, 2026. Readings as written on the tickets.

*Speaker notes:* Say: Turn the handout over. Find a partner. Work problems 1 through 4. For each one write what's bad and what you would do next. Use the front side, that's what it's for. These are all our own calls and the readings are what was on the ticket. If you finish, go on to 5 and 6. You've got 14 minutes.<br>Do: Pair each new tech with somebody who has been here a while. The new tech holds the pencil and talks first. Walk around. Don't give answers. If they're stuck, ask: "What's the last hot wire? What's the first one that isn't? What's between them?"<br>At 7:38 tell them they should be on problem 4. At 7:44 give a one-minute warning.<br>If you're running behind, cut this to 11 minutes and skip 5 and 6 when you go over them.<br>BEFORE YOU CLICK: ask one pair, "Problem 1, what did you get?" The next slide shows the answer.<br>Time: 14 min (7:31 to 7:45)<br>Answer: The six answers are on the next six slides and in your answer key.

---

**Slide 19**

Problem 1: the fan overload, OL1, is open

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rung 2. Manual Rev 4, Sec. 7.8.

Ticket: Quit, green light out.

E-stop  
button

ES1

Housing  
high limit

HL1

Plenum  
high limit

HL2

Column  
overtemp

GT1

Overflow  
lid switch

DL1

Fan  
motor

OL1

OPEN

Load  
auger

OL2

Unload  
auger

OL3

10

120 V

11

120 V

12

120 V

13

120 V

14

120 V

15

120 V

16

0 V

17

18

G

PL1  
green

2

Hot on 15, dead on 16: OL1 is between them.  
Find out why before you reset: here it was a loose lug, L2 at M1.

*Speaker notes:* Say: 15 is hot, 16 is dead. OL1 sits between them. That's the fan motor overload. But you aren't done, because something made it trip. On this call it was a loose lug, L2 at the fan contactor M1. It was locked out, cleaned and torqued, then the overload was reset. The amps came out even on all three legs.<br>BEFORE YOU CLICK: ask another pair, "Problem 2. What's your next check, and what's bad?"<br>Time: 1 min (7:45 to 7:46)<br>Answer: OL1 is open. Find out why before you reset it.

---

**Slide 20**

Problem 2: HL1 is open. 26 V is a ghost.

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rung 2. Manual Rev 4, Sec. 7.7 and 7.8.

Ticket: Green light out.

E-stop  
button

ES1

Housing  
high limit

HL1

OPEN

Plenum  
high limit

HL2

Column  
overtemp

GT1

Overflow  
lid switch

DL1

Fan  
motor

OL1

Load  
auger

OL2

Unload  
auger

OL3

10

121 V

11

121 V

12

26 V

13

14

15

16

17

18

G

PL1  
green

2

0 V on LoZ

Next check is LoZ. It fell to zero, so wire 12 is dead.  
The transformer is fine: wire 10 has 121 V.  
Why it tripped: chaff and a mouse nest packed in the housing.

*Speaker notes:* Say: 10 is good, 11 is good, 12 reads 26. Next check is LoZ, and on this one it dropped to zero. So 12 is dead and HL1, the housing high limit, is open. The housing was packed with chaff and a mouse nest. Cleaned it out, reset it, no parts.<br>Could it be a weak transformer? No. The transformer feeds wire 10 and wire 10 has 121. If 10 is good, the transformer and FU3 are good.<br>BEFORE YOU CLICK: ask a pair, "Problem 3. How many volts are you losing, and where?"<br>Time: 2 min (7:46 to 7:48)<br>Answer: Switch to LoZ. HL1 is open. 26 volts on wire 12 is a ghost.

---

**Slide 21**

Problem 3: a bad connection at GT1

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rungs 2 and 3. Manual Rev 4, Sec. 7.5 and 7.7.

Ticket: Relay chatters on START, green light dims.

Column  
overtemp

GT1

Overflow  
lid switch

DL1

Fan  
motor

OL1

Load  
auger

OL2

Unload  
auger

OL3

13

119 V

14

88 V

15

16

17

18

88 V

START held

31 V lost

119 − 88 = 31 V lost between 13 and 14. The limit is 3 V.  
CR1 gets 88 V and needs 102. The relay is fine.  
The fix: locked out, new wire terminal on GT1. Now 0.2 V across.

*Speaker notes:* Say: With START held, 13 has 119 and 14 has 88. That's 31 volts gone between 13 and 14. The limit is 3. So there's a bad contact or a bad connection at GT1. The relay needs 102 and it's getting 88, so it chatters. Put in a new relay and it will chatter too.<br>On this one GT1 itself was closed. The wire terminal on it was burnt. It was locked out, cut back, and a new terminal went on. After that it read 0.2 volts across and the relay pulled in solid. GT1 didn't need replacing either.<br>88 is too high for a ghost. If you aren't sure, LoZ will tell you.<br>BEFORE YOU CLICK: ask three people for problem 4, one dryer each.<br>Time: 2 min (7:48 to 7:50)<br>Answer: 119 minus 88 is 31 volts lost between 13 and 14. The connection at GT1 is bad. The relay is good.

---

**Slide 22**

Problem 4: same complaint, three faults

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rung 3. Manual Rev 4, Sec. 7.5. Readings taken with START held.

Ticket: Green light on, START does nothing.

| Dryer | Reading | Trouble |
|---|---|---|
| A | 19 reads 0 V | START contact block, PB2 |
| B | 19 reads 120 V, coil 120 V | CR1 coil is open. New CR1. |
| C | 19 reads 120 V, coil 0 V | Loose wire 2 at A2. Tighten it, locked out. |

Guess "relay" every time and you are right once in three.

*Speaker notes:* Say: Same complaint, three dryers, three different repairs. On A, 18 is hot and 19 is dead with START held. Power isn't getting through the button. START contact block. On B, 120 gets all the way across the coil and it won't pull in. Open coil, so this one really is a relay. On C, 19 is hot but there's nothing across the coil. The voltage isn't getting to it. Wire 2 was loose at A2. Tighten it, with the power locked out. No parts.<br>If you had guessed relay every time, you'd have been right once out of three.<br>BEFORE YOU CLICK: ask, "Did anybody get to problem 5?" If not, tell them the story and go on.<br>Time: 2 min (7:50 to 7:52)<br>Answer: A is the START contact block, PB2. B is the CR1 coil. C is a loose wire at the coil, terminal A2. From the readings alone, C could be A1 or A2.

---

**Slide 23**

Problem 5: a wire is shorted to ground

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, control power and rung 2. Manual Rev 4, Sec. 7.8.

Ticket: Both lights out. FU3 blown, new one blew right off.

FU3 5 A

blown

ES1

HL1

to HL2

wire 12 rubbed through  
on the housing edge

1

120 V

10

0 V

11

12

Hot on 1, dead on 10: FU3 is open.  
Two fuses gone: something is shorted to ground. Do not try a third.  
Lock out, find the short with ohms, repair it, then fit a new 5 A fuse. Never a bigger one.

*Speaker notes:* Say: Wire 1 is hot and 10 is dead, so FU3 is open. But the new fuse blew right off. A fuse blows for a reason, and here a wire is touching ground. Don't put in a third one, and never put in a bigger one. Lock out, then use ohms to find the wire that's grounded. Here it was wire 12, rubbed through on the edge of the housing.<br>BEFORE YOU CLICK: ask, "Problem 6. What isn't doing its job?"<br>Time: 1 min (7:52 to 7:53)<br>Answer: FU3 is blown because a wire is shorted to ground. Lock out and find the short first. Wire repaired, grommet added, new 5 amp fuse.

---

**Slide 24**

Problem 6: CR1 is not sealing in

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rungs 3 and 4. Manual Rev 4, Sec. 7.2 and 7.5.

Ticket: Runs only while you hold START.

PB2 START

CR1

A1

A2

CR1 seal-in

18

19

2

It pulls in: START and the coil are good.  
It will not stay in: the CR1 contact, 18 to 19, is not closing.  
Proof: locked out, CR1 pushed in by hand, 18 to 19 read OL. New CR1.

*Speaker notes:* Say: It pulls in, so START is good and the coil is good. It won't stay in, so the seal-in contact isn't closing, 18 to 19 on CR1. To prove it: power locked out, one wire lifted, push the relay in by hand and ohm the contact. Good is under 1 ohm. This one read OL. The contact is part of the relay, so here the right part was a new CR1.<br>Time: 1 min (7:53 to 7:54)<br>Answer: The CR1 seal-in contact, 18 to 19. A new START button would not fix it.

---

**Slide 25**

Before you order a part, walk the string

Write the readings on the ticket, starting at wire 10  
Stop at the first dead wire. Low reading? Check it on LoZ.  
Write down why it tripped before you reset it  
Last one: 10 to 16 good, 17 dead. What is it, and what do you do first?

Nishna Technician School

‹#›

Source: Sheet E-3, Rev D, rung 2. Manual Rev 4, Sec. 7.5 to 7.8.

*Speaker notes:* Say: Here's what I want from now on. On every safety circuit call, I want readings on the ticket. Start at 10 and write each one down until you find the first dead wire. No part gets ordered until that's done. And before you reset anything, write down why it tripped.<br>Put the handout in your truck, meter guide facing out.<br>Ask: Last question before you go. Green light's out, 10 through 16 are good, 17 is dead. What is it, and what's the first thing you do?<br>Then: Thanks, everybody. Be careful out there.<br>You should finish about 7:56. The extra 4 minutes are for questions, or for a spare call from the answer key.<br>Time: 2 min (7:54 to 7:56)<br>Answer: OL2, the load auger overload. Find out why it tripped, such as a plugged auger or very wet corn, before you reset it.
