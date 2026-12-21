# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1 Control design statement.pdf

[Open the file](output/1%20Control%20design%20statement.pdf) · PDF, 222 KB

```
--- page 1 of 6 ---
St. Aldhelm’s bells – Control design statement – Job 2607
Page 1
CONTROL DESIGN STATEMENT
The four new bells, St. Aldhelm’s Episcopal Church. Buffalo Creek Bell & Clock Co., job 2607. For the vestry, 17 February 2026.
Answers the Owner’s Requirements, issue C. To be checked by Mr. Perez (letter 6, 22 January 2026) and Mr. Lockhart (TL-2519, issue 3).
1. What you will have
Four bells, swung by their gearmotors and struck by their own clappers, started by the parish clock or by hand. The tenor
swings to your 70 degrees. The other three cannot, because at 70 degrees each would shake the tower at a rate Mr. Perez
bars. Their angles, and every other setting, are inside his limits and the foundry’s.
Set angle, each
side
Held
within
Strokes per
minute
At full swing
after
Clapper silent
after a stop*
Swings
Peak push on
frame
Bell 1 Tenor
70°
± 1°
54.2
37 s
5.8 s
north–south
9.70 kN
Bell 2 Second
80°
± 1°
52.3
29 s
6.1 s
east–west
7.78 kN
Bell 3 Third
63.5°
± 1°
67.4
22 s
1.8 s
north–south
5.21 kN
Bell 4 Treble
65°
± 1°
64.6
18 s
1.4 s
east–west
2.85 kN
Weekday: tenor alone 68.5°
± 1°
54.5
36 s
5.3 s
north–south
9.40 kN
* Slowest kind of stop: time to fall below the clapper’s striking angle. I allow up to 12 seconds more for the last few strikes. Peak push is at the top
of the tolerance.
Four of your requirements are not met as written: the 70-degree swing on Bells 2, 3 and 4 (2.2), striking in rotation (2.7),
the 57-degree weekday bell (2.9) and the use of the tilt sensors to measure the swing (3.4). Section 9 says what you will
have in place of each.
What I need from others
• The vestry, 17 February: approval, so that I can order the brakes. The design needs a spring brake kit on each motor. It
is an addition the maker offers, not a change to the motors. The kit letter must reach Calloway by Friday, 20 February
for the kits to ship with them.
• Mr. Lockhart: agreement to one part. His 18-tooth pinion will sit on a slipping hub (a torque limiter) instead of its taper
bush. Same teeth, same ratio. Section 3 shows why his 240 N·m limit needs it. The motors are on the foundry’s order,
so I ask him to join in the kit letter.
• Mr. Perez: the check of sections 2 and 3 before the bells are first swung, and one confirmation asked for in section 2.
2. Why these angles
A swinging bell pushes the frame sideways in time with its swing, and also, more weakly, at three times that rate. This
threefold push is 29 to 47 per cent of the bell’s weight at these angles, so it counts under letter 6. (The swing itself, and
the push at five times the rate, lie well clear.) It must stay 10 per cent clear of the tower’s own sway: outside 1.368 to
1.672 Hz north–south, and 1.314 to 1.606 Hz east–west. A bell slows as it swings wider, so the angle decides where the
push falls.
Left and center: the threefold push at each swing. Solid mark: set angle with its tolerance. Open circle: 70 degrees. Right: the tenor starting, and
stopping by brake.

--- page 2 of 6 ---
St. Aldhelm’s bells – Control design statement – Job 2607
Page 2
Limit (letter 6)
Bell 1
Bell 2
Bell 3
Bell 4
Weekday
3.1 Barred range, Hz
1.368–1.672
1.314–1.606
1.368–1.672
1.314–1.606
1.368–1.672
Threefold push over the tolerance, Hz
1.352–1.359
1.302–1.311
1.682–1.691
1.610–1.618
1.357–1.365
The same at 70 degrees, Hz
1.356, clear
1.348, barred
1.656, barred
1.592, barred
57°: 1.402, barred
Set angles that clear every limit
67.8° and up
79.3° to 81°
58° to 63.9°
58° to 65.9°
67.8° to 81°
3.2 Sum of peaks, limit 15.0 kN
north–south, 11.0 kN east–west
Bells 1 + 3: 14.90 kN. 14.96 if both
centers of gravity are 2 mm low
Bells 2 + 4: 10.63 kN. 10.67 if both
centers of gravity are 2 mm low
9.40 kN
Bell 2 goes up, not down. At every swing below 78.3 degrees at which its clapper strikes, it is in the barred range. At 80
degrees, trip at 81.5, it stays inside the foundry’s 82. Bell 3 could clear the range at 65.7 degrees, but the north–south sum
then passes 15.0 kN; it has to give way, since the tenor is last to be altered. Bell 4 must stay below 65.9. I set each angle at
the half degree nearest to what you asked that leaves at least 0.002 Hz clear and allows for the foundry’s ± 2 mm. At the ±
2 degrees you allow, the north–south sum would pass 15.0 kN and Bell 2 would have no angle at all; so I hold 1.
For Mr. Perez: these clearances are thin, because the bells and the tower leave no room for wider ones. I have used 1.52
and 1.46 Hz exactly as written. His readings repeat within 0.01 Hz. A true sway 0.01 Hz lower would put the tenor and the
weekday bell just inside the barred edge, and would leave Bell 2 no permitted angle at all. A sway 0.01 Hz higher is cured
by bringing Bell 3 to 62 degrees and Bell 4 to 63. I ask him to confirm that the two figures stand before the first swing.
The rates come from Mr. Lockhart’s swing tests, corrected for the zero error in his encoder and for the motor, which each
bell must carry round with it. The motor slows the treble by 1.7 strokes a minute and the tenor by 0.2. The pattern-office
figures are up to 2.7 strokes out, so I have not used them.
3. How each bell is started, kept at its swing and stopped
Starting. A sounder and light warn the belfry for 10 seconds. The brake is released and proved off. The motor then pushes
the bell in the direction it is already moving, stroke after stroke, at a set torque and never at a set speed, so the bell keeps
its own time. The first push builds over 2 seconds, so that no bell is snatched from rest. The torque at the wheel is 205 N·m
on Bells 1 and 2, which must cross the barred range quickly, 110 N·m on Bell 3 and 90 N·m on Bell 4.
Keeping. At the end of every stroke the controller reads how far the bell swung and works out the push for the next one. A
steady swing needs only about half the push allowed: the ceilings are 90, 65, 50 and 40 N·m. In calculation the swing stays
within 0.2 degree. I promise 1 degree, to cover wind, cold grease and the encoder. The ceilings are there so that a single
wrong push cannot carry Bell 2 past 82 degrees.
Stopping in the ordinary way. All four motors hold back at the same instant, at 190, 190, 120 and 100 N·m. The energy
goes into resistors in the cabinet. When a bell hangs still its brake sets. The motor supply is then switched off.
Stopping with the power off. A motor without power lets its bell run free, and the tenor would then spend about 190
seconds in the barred range. So each motor has a brake that a spring applies whenever its current is cut. Both limits bear
on the choice:
Brake kit, worst of its ± 15
%
Barred range (limit 25 s): Bell
1 / Bell 2
Torque at wheel (limit 240 N·m):
brake / with motor rotor
Result
BK-A, 1.5 lb·ft
33 s / 28 s
116 / 201 N·m
Too slow for Bells 1 and 2. Fitted on Bells 3
and 4, which never enter the range: 233
and 225 N·m
BK-B, 3.0 lb·ft
19 s / 16 s
226 / 311 N·m
Fitted on Bells 1 and 2, with the torque
limiter
BK-C, 6.0 lb·ft
10 s / 8 s
446 / 531 N·m
Too strong for any bell
The last torque figure needs explaining. At the end of each swing the bell drags the motor’s rotor round with it, which adds
76 to 109 N·m to the brake. With BK-B the total passes 240 and the wheel would creep. The torque limiter is a friction
hub under the pinion, set to slip at 215 N·m at the wheel (35.7 lb·ft at the pinion), and between 194 and 237 N·m at its
extremes. It also protects the wheel if a drive runs wild: at its factory setting a drive could put 492 N·m on it. The drive
limits are set to 88, 88, 52 and 42 per cent of motor torque for driving (214, 214, 124 and 100 N·m at the wheel) and 68,
68, 46 and 39 per cent for holding back (201, 201, 138 and 118 N·m).

--- page 3 of 6 ---
St. Aldhelm’s bells – Control design statement – Job 2607
Page 3
Times in seconds
Bell 1
Bell 2
Bell 3
Bell 4
Weekday
Start: full swing reached (limit 45)
37
29
22
18
36
Start: in the barred range above 20° (limit 25)
21.7
17.6
0
0
21.7
The same, if the drive gives 10 % too little (start is stopped
at 24.5)
24.7
20.0
0
0
24.7
Ordinary stop: in the barred range (limit 25)
18.1
15.2
0
0
18.1
Brake stop, weakest: in the barred range (limit 25)
18.6
15.5
0
0
18.6
Bell still, ordinary stop / brake stop
27 / 28
21 / 22
13 / 17
9 / 11
27 / 28
Torque at the wheel, brake stop, N·m (limit 240)
237
237
233
225
237
Every kind of stop
What holds the bells
Silent below clapper angle:
Bells 1 / 2 / 3 / 4
Barred range:
Bells 1 / 2
All still
Clock ends the ringing; key turned to Off; a
fault in another bell
Motors
5.7 / 6.0 / 1.3 / 1.1 s
18.1 / 15.2 s
27 s
Emergency stop; hatch opened; power cut;
controller failure
Spring brakes, motors dead
5.8 / 6.1 / 1.8 / 1.4 s
18.6 / 15.5 s
28 s
A drive, motor or encoder fault in one bell
That bell by its brake, the
others by their motors
as above
as above
28 s
Broken chain
Nothing: the bell swings free
37 / 48 / 11 / 9 s
about 190 s
minutes
For Mr. Perez: two cases outside the table. If a start is cut short by a stop, I count one start and one stop, each inside 25
seconds; together the tenor could then be in the barred range for up to 41 seconds. And a broken chain, or a brake that
fails when the power is off, passes his 3.3 limit. No control can prevent that; yearly inspection of chain and brake is the
safeguard.
4. How the swing is measured
An encoder (Kestrel HS25-1024-HTL) goes on the 25 mm stub that Mr. Baker’s frame drawing provides on every gudgeon.
It turns with the bell and gives 4,096 counts a turn, or one count every 0.09 degree. It has no lag and does not care how
hard the bell is swinging. The controller takes its zero with the bell hanging still, and checks on every stroke that left and
right agree.
The TLS-90 tilt sensors cannot do this work. A tilt sensor finds “down” by feeling gravity, and on a swinging bell it feels the
swing as well. At 350 mm below the gudgeon it would read 61 degrees at the end of a true 70-degree swing. Its
half-second response then cuts that to about 30. For Bell 3 the figures are 44 and 17 degrees against a true 63.5. No
correction would bring that inside 2 degrees. At rest they are good to about 0.3 degree, and there I do use them: before
every start they prove that each bell hangs true and that the encoder’s zero is right.
A 7-inch screen on the cabinet shows the actual swing and strokes per minute of each bell, what is ringing, and any fault in
plain words.
5. Ringing
Full peal. Clock output 1. After the 10-second warning the treble starts, then Bells 3, 2 and 1 at 5-second intervals. The
first stroke of the treble sounds about 26 seconds after the clock calls, the third at 35, the second at 42 and the tenor at
55. If you want the first note on the hour, have the clock set 26 seconds early. When the clock lets go, all four stop
together.
What you will hear. Each bell keeps its own time. The third gains a stroke on the treble every 21 seconds, and the tenor on
the second every 31, so the order of striking is always changing.
Weekday bell. Clock output 2, tenor alone, first sounding about 40 seconds after the call. Hand. Turn the key to Hand,
choose a bell, press the green button; turn the key to Off to stop it. At Off nothing can start, and any bell ringing is stopped
by its motor. The key comes out only at Off.
A call counts only at the moment the clock’s contact closes. Nothing restarts part-way through a call after a stop, a fault or
a power cut. Peals are cut off at 12 minutes and the weekday bell at 5, in case the contact sticks.

--- page 4 of 6 ---
St. Aldhelm’s bells – Control design statement – Job 2607
Page 4
6. Emergency stop, hatch and power cut
Emergency stop. One button by the cabinet and one beside the hatch in the belfry. Either one cuts all power to all four
motors at that instant, by wiring and not by the program: the drives’ own safety inputs open, two contactors in series take
the 240 V off the drives, and two more take the 24 V off the brakes, so the springs go on. No motor or brake is left
energized. Only the 24 V controls stay alive. The bells do not stop dead. The last stroke may come up to 18 seconds after
the button, and the last bell is still in about 28.
Hatch. Opening it does exactly the same. The hatch is not locked by the controls, so bells will still be swinging when it
opens: a sign says to wait 30 seconds. Because nobody in the ringing chamber can see the belfry, shutting the hatch does
not free the bells. The last person down presses a “belfry clear” button beside the hatch and shuts it within a minute, then
resets at the cabinet. The hatch padlock key and the control key are welded on one ring, so nobody can go up with the key
at Clock.
Power cut, even of a few seconds. All four brakes set. When power returns nothing moves. Someone must press the two
reset buttons in the ringing chamber before the bells will ring again. With four or five cuts a year that is a nuisance, but it
is the price of being sure no one is above. After any brake stop and reset, the brakes are released for 30 seconds so that
the bells hang true; until then the brakes can hold a bell up to 3 degrees off.
7. Supply, code and lightning
Supply. By the National Electrical Code the load is 47.5 A against your 50 A breaker: four drives at 10.4 A, a quarter extra
on one, and 3.3 A for controls. Without the chokes fitted to the drives it would be 63.6 A. In use the bells draw about 21 A
at most. The voltage drop from the sacristy is 2.3 per cent. The drives take your single-phase supply and make three-phase
for the motors. Conduits. The two existing ones are 38.5 and 38.4 per cent full; the limit is 40.
Left energized. Only the controller, screen, sensors and safety relays, about 40 watts. Motor power is on from the warning
until 10 seconds after the last bell is still. Lightning. There is a surge protector on the 240 V supply and one on every
low-voltage pair leaving the cabinet, the frame is bonded to the cabinet through both conduits, and the drives are
disconnected whenever no bell is ringing. No equipment is proof against every direct strike.
8. Table of faults
Rule for every fault in one bell: that bell does what the table says, and the other three are stopped by their motors at the
same moment. “Brake” means the spring brake, with the times in section 3. Every fault is named on the screen and kept in
a log.
Fault
How it is noticed
What the bell does
Before it rings again
1. Emergency stop pressed
Safety relay
All four: motor power off, brake
Release button, two resets
2. Hatch opened
Hatch switch, safety relay
All four: motor power off, brake
Belfry-clear button, shut
hatch, reset
3. Power cut, any length
Supply gone
All four: brake
Two resets, next clock call
4. Drive trips, for any reason
Drive’s healthy contact; acts direct on
the brake
Brake
Cause read from the screen,
reset
5. Motor too hot, or its belfry
disconnect opened
Contact in motor; contact in switch
Brake
Cool, or switch closed; reset
6. Encoder or its cable fails, or
slips
No counts for 0.2 s in mid-swing; or
left and right differ by 1.5°
Brake
Repair, reset
7. Swing leaves its 1° tolerance
Three strokes running
Stopped by its motor
Reset; repeated, call us
8. Over-swing
One reading 1.5° above set angle
Stopped by its motor
Reset
9. Too slow to start
Not at full swing in 45 s, or Bell 1 or 2
in the barred range 24.5 s
Stopped by its motor
Reset; repeated, call us
10. Brake does not release
Its switch, within 0.5 s
Does not start
Repair
11. Brake drops on while ringing
Its switch opens
Motor torque off, brake stops it
Repair
12. Brake does not set
Its switch, within 0.5 s
Ordinary stop: already still. Power
off: swings free, as 13
Repair; bell barred till then
13. Chain breaks
Swing falls although the motor is
pushing
Swings free. Nothing can hold it.
Tenor sounds about 37 s, Bell 2
about 48 s
Repair. See section 3

--- page 5 of 6 ---
St. Aldhelm’s bells – Control design statement – Job 2607
Page 5
Fault
How it is noticed
What the bell does
Before it rings again
14. Torque limiter slips in
ringing
Less swing gained than the push
should give
Stopped by its motor
Reset the limiter
15. Controller or its 24 V supply
fails
Outputs go off; contactors drop
All four: brake
Repair, two resets
16. A contactor sticks
Second contactor still opens; contact
check
All four stop as usual, then barred
Repair
17. Button, hatch or relay wiring
fault
The two channels disagree
All four: motor power off, brake
Repair, reset
18. Braking resistor too hot or
open
Its thermostat, or a drive over-voltage
trip
Too hot: stopped by motors. Trip:
brake
Cool or repair, reset
19. Clock contact sticks closed
12 min peal, 5 min weekday
All stopped by motors
Clock put right
20. Bell not hanging true before
a start
Tilt sensor or encoder over 1.5° out
Does not start
Clear the cause
21. Tilt sensor fails
No signal
Rings as usual, with a warning
Replace when convenient
22. Surge protector spent
Its contact
Rings as usual, with a warning
Replace before the next
storm
23. Screen fails
Blank
Rings as usual
Replace
9. Your Requirements, clause by clause
Clause
Met or not met
Answer
1.1 All four bells
Met
All four bells and everything that swings and controls them are covered.
1.2 Limits are absolute
Met
Every limit of letter 6 and TL-2519 is met in ringing and in every start and stop, at the worst
end of the tolerance, unless a chain or a brake itself fails. A start cut short is counted as a
start and a stop (both in section 3). After a brake stop the brakes may hold a bell a little off
hanging until they are reset (section 6); Mr. Lockhart asks that bells not be held off by the
wheel, so reset promptly.
1.3 How angles are given
Met
Every angle in all three files is each side of hanging.
1.4 Nothing left on
Met
Motor power is off between rings. Controls use about 40 W.
2.1 Swinging only
Met
No hammers. Every bell swings far enough to be struck on both sides.
2.2 All at 70°
Not met: Bells 2,
3, 4
At 70° each of the three is in the range barred by letter 6. You will have: Bell 2 at 80°, the
nearest half degree that clears the range with a margin and still lets it strike; Bell 3 at
63.5°, which clears the range and keeps the north–south sum under 15.0 kN; Bell 4 at 65°,
which clears the range. The tenor stays at 70°.
2.3 Within 2°
Met
Within 1°, winter and summer.
2.4 Strokes stated
Met
54.2, 52.3, 67.4 and 64.6 for Bells 1 to 4; weekday 54.5. Across the tolerance they vary by
0.2.
2.5 Full swing in 45 s
Met
37, 29, 22 and 18 seconds; at most 41 for the tenor if its drive gives 10 % too little.
2.6 Treble leads, 5 s apart
Met
Bells start 4, 3, 2, 1, and are first heard in that order.
2.7 Strike in rotation
Not met
Even rotation needs all four bells at one rate. With clappers striking and clearances kept,
Bell 1 can ring only between 52.2 and 56.3 strokes a minute, Bell 2 between 51.9 and 55.9,
Bell 3 between 63.8 and 68.5 and Bell 4 between 61.3 and 65.9. No rate is common to all.
To force one would take more than four times the torque the wheels can bear. You will
have the four entries in order, 4-3-2-1, then each bell at its own steady rate, in changing
order.
2.8 Stop together, silent
in 30 s
Met
All stopped at one instant. Last stroke within about 18 seconds, whatever the stop.
2.9 Weekday tenor at 57°
Not met: 68.5°
At 57° the tenor is inside the tower’s barred range, and stays in it up to 66.8°. You will have
the tenor alone at 68.5°. It will not be noticeably softer for Tennyson Street. If softness
matters more than the tenor’s voice, Bell 3 alone at 58° meets every limit (68.4 strokes,
4.63 kN). It is one setting and no extra cost. I will make that change only on your written
word.
3.1 Three ways of ringing
Met
Section 5.
3.2 Follow the parish
clock
Met
Outputs 1 and 2. The bells start 10 seconds after the call, for the warning. After a power
cut they need resetting (section 6).

--- page 6 of 6 ---
St. Aldhelm’s bells – Control design statement – Job 2607
Page 6
Clause
Met or not met
Answer
3.3 Key switch
Met
Off, Clock, Hand. Key comes out at Off.
3.4 Tilt sensors to
measure swing
Not met
They read about 30° for 70° (section 4). You will have an encoder on each gudgeon
instead. The four sensors are fitted and used to prove each bell hangs true before it starts.
3.5 Display
Met
Swing and strokes per minute of each bell, on the cabinet door.
4.1 Hatch
Met
No start with the hatch open. Opening it sets all four brakes.
4.2 Emergency stops
Met
Both buttons, all motors, at that instant, nothing left energized. The drives in the locked
cabinet hold a charge for five minutes, cut off from the motors.
4.3 Table of faults
Met
Section 8.
5.1 Existing supply
Met
47.5 A of 50 A. No heavier supply.
5.2 Codes
Met
Designed to the National Electrical Code and NFPA 79. Each motor has a lockable
disconnect beside it.
5.3 Lightning
Met
Section 7, and sheet 212.
10. What I have assumed
None of these is left open: each has a value in the design, and sheet 220 has a test where one is needed.
1.
Tower. I used Mr. Perez’s 1.52 Hz (north–south) and 1.46 Hz (east–west) and his 10 per cent exactly as written. His readings
repeat within 0.01 Hz; I have not widened the band for that, and section 2 of the statement says what it would do.
2.
Direction. The gudgeons of Bells 1 and 3 lie east–west on the frame drawing, so those bells swing north–south. Bells 2 and 4
swing east–west.
3.
Stopped starts. If a start is cut short by a stop, I count it as one start and one stop, each within 25 seconds. Together the
tenor could spend up to 41 seconds in the barred range that once.
4.
Strokes per minute. The foundry had no figure under power. Mine come from the swing tests, with the turning weight of the
motor, gear and brake added by calculation.
5.
Last strikes. The foundry says the clapper stops “within a few swings” of falling below its angle. I have allowed ten strokes, or
12 seconds.
6.
Torque limiter. None is on our parts list and I hold no maker’s sheet. I assumed a friction hub, 3-1/2 in across at most, 1-1/4
in keyed bore, carrying an 18-tooth ANSI 60 sprocket, that slips within 10 per cent of its setting.
7.
Cold grease. I allowed for bearing losses half as large again in winter. The tenor then takes 23.2 seconds to cross the barred
range instead of 21.7.
8.
Drive torque. The drive sheet gives no accuracy. I assumed it may be 10 per cent low, corrected by the controller from the
swing gained on each stroke, and 3 extra seconds for the first two pushes, when the motor turns too slowly for exact torque.
9.
Equipment ratings not on our list. I assumed 0 to 50 °C for the controller, panel and drives, 5,000 A short-circuit rating for the
drives, the 24 V currents in the workbook, a drive fault relay that opens on any trip or loss of power, and controller outputs
that switch off if it fails.
10. Terminal names. The drawings name drive, relay and module terminals by what they do. Where the maker’s marking differs,
the function shown governs.
11. Panel LP-T. It has room for a two-pole 50 A breaker, and 3 ft of clear floor in front of the new cabinet. It is fed by the 50 A
breaker in the sacristy and carries nothing else.
12. Grounds. The lightning down-conductor and the sacristy service ground are joined at grade, as the Electrical Code requires
(250.106). Nobody has told me they are. Sheet 212 has the joint and the test for it.
13. Surge protectors. The DL-24 may be connected across the brake-coil and 24 V sensor-supply pairs. It carries surge current
only, not the load.
14. Parish clock. Outputs 1 and 2 open and close only as programmed: 10 minutes and 3 minutes.
15. Brake kits. Calloway will ship a mixed set, two BK-B and two BK-A, from stock if the letter arrives by 20 February 2026.
The working behind every figure is in the Settings workbook. The wiring, parts and tests are on drawings BCB-2607-201 to
220.
Signed for Buffalo Creek Bell & Clock Co.: ______________________________     Date: ______________
```

## 2 Settings workbook.xlsx

[Open the file](output/2%20Settings%20workbook.xlsx) · Excel workbook, 349 KB

**Sheet: Settings**

| SETTINGS BY BELL |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Every figure on this sheet is a live link. Change the yellow cells on the Inputs sheet and everything follows. |   |   |   |   |   |   |   |   |
|   | Unit | Bell 1 Tenor | Bell 2 Second | Bell 3 Third | Bell 4 Treble | Weekday (Bell 1) | Option: Bell 3 soft | Note |
| Swing |   |   |   |   |   |   |   |   |
| SET ANGLE, each side of hanging | deg | 70 | 80 | 63.5 | 65 | 68.5 | 58 | Requirement 2.2 asked 70 on all; 2.9 asked 57 on weekdays. The Option column is a softer weekday bell, offered and not fitted unless asked for |
| Tolerance held on every stroke | ± deg | 1 | 1 | 1 | 1 | 1 | 1 |   |
| STROKES PER MINUTE at the set angle | /min | 54.2203 | 52.2557 | 67.4481 | 64.5687 | 54.4539 | 68.3682 | Time these with the stopwatch |
| at the low end of tolerance | /min | 54.3766 | 52.4331 | 67.6215 | 64.7392 | 54.6069 | 68.5266 |   |
| at the high end of tolerance | /min | 54.0618 | 52.076 | 67.272 | 64.3955 | 54.2987 | 68.207 |   |
| Over-swing trip | deg | 71.5 | 81.5 | 65 | 66.5 | 70 | 59.5 | 82 is never to be exceeded |
| Reaction on the tower, at the high end of tolerance |   |   |   |   |   |   |   |   |
| Direction of swing |   | N-S | E-W | N-S | E-W | N-S | N-S |   |
| PEAK HORIZONTAL REACTION | kN | 9.6951 | 7.7771 | 5.2093 | 2.8508 | 9.4049 | 4.6263 |   |
| in pounds-force | lbf | 2179.56 | 1748.37 | 1171.09 | 640.884 | 2114.3 | 1040.03 |   |
| 3rd component, frequency range over the tolerance: low | Hz | 1.3515 | 1.3019 | 1.6818 | 1.6099 | 1.3575 | 1.7052 | Barred: N-S 1.368 to 1.672 Hz; E-W 1.314 to 1.606 Hz |
| 3rd component, frequency range over the tolerance: high | Hz | 1.3594 | 1.3108 | 1.6905 | 1.6185 | 1.3652 | 1.7132 |   |
| Clear of the barred range? |   | CLEAR | CLEAR | CLEAR | CLEAR | CLEAR | CLEAR |   |
| Sum north-south, bells 1 and 3 (limit 15.0) | kN | 14.9044 | 14.9559 |   |   |   |   | First figure: as weighed. Second: with every center of gravity 2 mm low |
| Sum east-west, bells 2 and 4 (limit 11.0) | kN | 10.6279 | 10.6674 |   |   |   |   | First figure: as weighed. Second: with every center of gravity 2 mm low |
| Starting (from the bell's own start; 3 s allowed for the first pushes) |   |   |   |   |   |   |   |   |
| FULL SWING REACHED | s | 37.1829 | 29.3203 | 21.792 | 17.5806 | 36.3345 | – | Requirement 2.5: 45 s |
| Clapper first strikes | s | 30.382 | 22.0744 | 20.2872 | 16.0278 | 30.382 | – |   |
| Time in the barred range above 20 deg | s | 21.7334 | 17.6376 | 0 | 0 | 21.7334 | – | Letter 6, 3.3: 25 s. Bells 3 and 4 never enter it |
| Start delay within the full peal | s | 15 | 10 | 5 | 0 | – | – | Requirement 2.6 |
| Clapper first strikes, from the treble's start | s | 45.382 | 32.0744 | 25.2872 | 16.0278 | – | – | The entry heard is 4, 3, 2, 1 |
| Stopping, normal (motors hold back) |   |   |   |   |   |   |   |   |
| CLAPPER SILENT BELOW ITS ANGLE AFTER | s | 5.6705 | 5.9898 | 1.3482 | 1.1437 | 5.1648 | – | Add a few swings for the last strikes; Requirement 2.8 allows 30 s |
| Time in the barred range above 20 deg | s | 18.0649 | 15.1783 | 0 | 0 | 18.0657 | – |   |
| Bell still (under 2 deg) | s | 26.8622 | 20.7864 | 12.5329 | 9.3234 | 26.6032 | – |   |
| Stopping, brake (emergency stop, hatch, power cut, drive or controller failure) |   |   |   |   |   |   |   |   |
| Clapper silent below its angle after | s | 5.7818 | 6.0617 | 1.8244 | 1.4144 | 5.2823 | – | Weakest brake the maker allows |
| Time in the barred range above 20 deg | s | 18.6274 | 15.5324 | 0 | 0 | 18.6285 | – |   |
| Bell still (under 2 deg) | s | 28.23 | 21.7355 | 16.7152 | 10.6445 | 27.7298 | – |   |
| Highest torque at the wheel | N·m | 236.5 | 236.5 | 233.003 | 225.38 | 236.5 | – | Limit 240 |
| Drive, brake and limiter |   |   |   |   |   |   |   |   |
| Drive torque limit, motoring | % rated | 88 | 88 | 52 | 42 | 88 | – | More on sheet Drive and brake |
| Drive torque limit, generating | % rated | 68 | 68 | 46 | 39 | 68 | – |   |
| Starting torque at the wheel | N·m | 205 | 205 | 110 | 90 | 205 | – |   |
| Holding torque ceiling at full swing | N·m | 90 | 65 | 50 | 40 | 90 | – |   |
| Stopping torque at the wheel | N·m | 190 | 190 | 120 | 100 | 190 | – |   |
| Brake kit |   | BK-B | BK-B | BK-A | BK-A | BK-B | – | Kit letter must reach Calloway by 20 February 2026 |
| Torque limiter slip at the pinion | lb·ft | 35.6795 | 35.6795 | 35.6795 | 35.6795 | 35.6795 | – | Same on all four |
| Timers (the full list of 21, with reasons, is on sheet Timers) |   |   |   |   |   |   |   |   |
| Warning in the belfry before the first bell moves | s | 10 | 10 | 10 | 10 | 10 | – |   |
| Brake must prove released within | s | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | – |   |
| First push builds up over | s | 2 | 2 | 2 | 2 | 2 | – |   |
| Full swing must be reached within | s | 45 | 45 | 45 | 45 | 45 | – | Otherwise all bells are stopped |
| Longest time allowed in the barred range, starting | s | 24.5 | 24.5 | never in it | never in it | 24.5 | – | Otherwise all bells are stopped |
| Strokes outside tolerance before a stop | strokes | 3 | 3 | 3 | 3 | 3 | – |   |
| Brake must prove set within | s | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | – |   |
| Motor supply off after the last brake is set | s | 10 | 10 | 10 | 10 | 10 | – |   |
| Settling time, brakes released, after a brake stop | s | 30 | 30 | 30 | 30 | 30 | – |   |
| Longest ringing | min | 12 | 12 | 12 | 12 | 5 | – | Guards against a stuck clock contact |
| ALL LIMITS CHECKED |   | ALL PASS |   |   |   |   |   |   |

**Sheet: Inputs**

| INPUTS |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yellow cells with blue figures are the only ones to type in. The source of each is in column I. |   |   |   |   |   |   |   |   |
| Item | Unit | Bell 1 Tenor | Bell 2 Second | Bell 3 Third | Bell 4 Treble | Weekday (Bell 1) | Option: Bell 3 soft | Source |
| A. Settings I chose (these are what is being approved) |   |   |   |   |   |   |   |   |
| Set angle, each side of hanging | deg | 70 | 80 | 63.5 | 65 | 68.5 | 58 | Chosen. Windows are worked out on Bells, rows "Lowest / Highest set angle". Weekday: lowest angle that keeps the tenor out of the barred range |
| Tolerance the controls hold, every stroke | ± deg | 1 |   |   |   |   |   | Chosen. Requirement 2.3 allows 2; only 1 fits inside the tower and frame limits |
| Starting torque at the wheel (motor, net of drag) | N·m | 205 | 205 | 110 | 90 | 205 | 110 | Chosen: tenor and second as hard as the wheel allows so they cross the barred range in time; third and treble gently |
| Controller ceiling on torque in the chain | N·m | 190 |   |   |   |   |   | Chosen: below the lowest slip torque of the limiter, so the limiter never moves in ordinary ringing |
| Stopping torque at the wheel (normal stop, by motor) | N·m | 190 | 190 | 120 | 100 | 190 | 120 | Chosen |
| Holding torque ceiling once at full swing | N·m | 90 | 65 | 50 | 40 | 90 | 50 | Chosen: about twice what each bell loses, so one wrong push cannot throw a bell past 82 deg |
| Drive torque limit, motoring | % rated | 88 | 88 | 52 | 42 | 88 | 52 | Chosen; drive factory setting is 200 % |
| Drive torque limit, generating (holding back) | % rated | 68 | 68 | 46 | 39 | 68 | 46 | Chosen; lower than motoring because gear losses help the motor hold back |
| Brake kit |   | BK-B | BK-B | BK-A | BK-A | BK-B | BK-A | Chosen from section E. See sheet Stop-brake |
| Torque limiter slip setting, at the wheel | N·m | 215 |   |   |   |   |   | Chosen. Friction hub carrying the 18-tooth pinion. Needed because brake and rotor together exceed 240 N·m |
| Torque limiter spread | ± | 0.1 |   |   |   |   |   | Assumption 6 |
| Allowance for the first two pushes from rest | s | 3 |   |   |   |   |   | Assumption 8: drive torque is only dependable above 1 Hz |
| B. Foundry, TL-2519 issue 3 |   |   |   |   |   |   |   |   |
| Total swinging mass (weighed as hung) | kg | 1480 | 1050 | 770 | 520 | 1480 | 770 | TL-2519 section 1 |
| Gudgeon axis to center of gravity | m | 0.632 | 0.596 | 0.5 | 0.425 | 0.632 | 0.5 | TL-2519 section 1 |
| Uncertainty on that distance | ± m | 0.002 |   |   |   |   |   | TL-2519 section 1, "±2 mm" |
| Clapper strikes both sides at and above | deg | 55 | 56 | 57 | 57 | 55 | 57 | TL-2519 section 1 |
| Greatest permitted swing | deg | 82 |   |   |   |   |   | TL-2519 section 1, all bells |
| Strokes per minute at 70 deg, pattern office (NOT USED) | /min | 55.6 | 55 | 64.9 | 66.4 | 55.6 | 64.9 | Estimated before casting. Superseded by the swing tests; kept only for comparison |
| Greatest torque at the wheel, any cause | N·m | 240 |   |   |   |   |   | TL-2519 section 2 |
| Teeth, wheel / pinion |   | 80 | 18 |   |   |   |   | TL-2519 section 2 |
| C. Tower, HRS-2511-04 letter 6 |   |   |   |   |   |   |   |   |
| Direction of swing (square to gudgeon line) |   | N-S | E-W | N-S | E-W | N-S | N-S | BCB-2607-101 rev C: gudgeons of 1 and 3 lie east-west, so those bells swing north-south |
| First sway frequency, north-south | Hz | 1.52 |   |   |   |   |   | Letter 6, section 2, mode 2 |
| First sway frequency, east-west | Hz | 1.46 |   |   |   |   |   | Letter 6, section 2, mode 1 |
| Barred band about that frequency | ± | 0.1 |   |   |   |   |   | Letter 6, 3.1 |
| Component counts if more than this share of weight |   | 0.05 |   |   |   |   |   | Letter 6, 3.1 |
| Limit, sum of peak reactions, north-south | kN | 15 |   |   |   |   |   | Letter 6, 3.2 |
| Limit, sum of peak reactions, east-west | kN | 11 |   |   |   |   |   | Letter 6, 3.2 |
| Longest time in the barred range, one start or stop | s | 25 |   |   |   |   |   | Letter 6, 3.3 |
| Swing below which that time is not counted | deg | 20 |   |   |   |   |   | Letter 6, 3.3 |
| D. Gearmotor, Calloway 4471-B |   |   |   |   |   |   |   |   |
| Gear ratio |   | 9.86 |   |   |   |   |   | 4471-B page 1 |
| Gear efficiency, either direction |   | 0.93 |   |   |   |   |   | 4471-B page 1 |
| Motor rated torque | lb·ft | 4.5 |   |   |   |   |   | 4471-B page 1 |
| Motor rated speed at 60 Hz | rpm | 1750 |   |   |   |   |   | 4471-B page 1 |
| Rotor WK², motor and gear at motor shaft | lb·ft² | 0.0973 |   |   |   |   |   | 4471-B page 1 |
| No-load drag at motor shaft | lb·ft | 0.089 |   |   |   |   |   | 4471-B page 1 |
| Motor full-load current at 230 V | A | 5.1 |   |   |   |   |   | 4471-B page 1 |
| E. Spring-set brake kits, Calloway 4471-B page 2 |   |   |   |   |   |   |   |   |
| Kit |   | Torque, lb·ft | Added WK², lb·ft² | Coil, A | Set time DC side, ms | Set time AC side, ms | Energy per stop, kJ |   |
| BK-A |   | 1.5 | 0.0047 | 0.9 | 25 | 140 | 11 | 4471-B page 2 |
| BK-B |   | 3 | 0.0047 | 1 | 25 | 160 | 11 | 4471-B page 2 |
| BK-C |   | 6 | 0.0071 | 1.3 | 35 | 210 | 16 | 4471-B page 2 |
| BK-D |   | 10 | 0.012 | 1.7 | 45 | 260 | 24 | 4471-B page 2 |
| Brake torque tolerance after burnishing | ± | 0.15 |   |   |   |   |   | 4471-B page 2 |
| F. Physical constants |   |   |   |   |   |   |   |   |
| Gravity | m/s² | 9.8066 |   |   |   |   |   | Standard |
| 1 lb·ft in N·m |   | 1.3558 |   |   |   |   |   | Standard |
| 1 lb·ft² in kg·m² |   | 0.0421 |   |   |   |   |   | Standard |

**Sheet: Checks**

| CHECKS AGAINST EVERY LIMIT |   |   |   |   |
|---|---|---|---|---|
| If a yellow figure is changed and a limit is broken, it shows here in red. |   |   |   |   |
| Check | Figure | Limit | Result | Where the limit comes from |
| A. Limits |   |   |   |   |
| Bell 1 Tenor: 3rd component below the barred range, worst end, Hz | 1.3594 | 1.368 | PASS | Letter 6, 3.1 and 3.4 |
| Bell 2 Second: 3rd component below the barred range, worst end, Hz | 1.3108 | 1.314 | PASS | Letter 6, 3.1 and 3.4 |
| Bell 3 Third: 3rd component above the barred range, worst end, Hz | 1.6818 | 1.672 | PASS | Letter 6, 3.1 and 3.4 |
| Bell 4 Treble: 3rd component above the barred range, worst end, Hz | 1.6099 | 1.606 | PASS | Letter 6, 3.1 and 3.4 |
| Weekday (Bell 1): 3rd component below the barred range, worst end, Hz | 1.3652 | 1.368 | PASS | Letter 6, 3.1 and 3.4 |
| North-south sum of peaks, center-of-gravity error included, kN | 14.9559 | 15 | PASS | Letter 6, 3.2 |
| East-west sum of peaks, center-of-gravity error included, kN | 10.6674 | 11 | PASS | Letter 6, 3.2 |
| Bell 1 Tenor: time in barred range, starting, s | 21.7334 | 25 | PASS | Letter 6, 3.3 |
| Bell 1 Tenor: time in barred range, normal stop, s | 18.0649 | 25 | PASS | Letter 6, 3.3 |
| Bell 1 Tenor: time in barred range, brake stop with weakest brake, s | 18.6274 | 25 | PASS | Letter 6, 3.3 |
| Bell 2 Second: time in barred range, starting, s | 17.6376 | 25 | PASS | Letter 6, 3.3 |
| Bell 2 Second: time in barred range, normal stop, s | 15.1783 | 25 | PASS | Letter 6, 3.3 |
| Bell 2 Second: time in barred range, brake stop with weakest brake, s | 15.5324 | 25 | PASS | Letter 6, 3.3 |
| Weekday (Bell 1): time in barred range, starting, s | 21.7334 | 25 | PASS | Letter 6, 3.3 |
| Weekday (Bell 1): time in barred range, normal stop, s | 18.0657 | 25 | PASS | Letter 6, 3.3 |
| Weekday (Bell 1): time in barred range, brake stop with weakest brake, s | 18.6285 | 25 | PASS | Letter 6, 3.3 |
| Bell 1 Tenor: low end of tolerance is not under the clapper angle, deg | 69 | 55 | PASS | TL-2519 section 1 |
| Bell 1 Tenor: over-swing trip is inside the clearance, deg | 71.5 | 82 | PASS | TL-2519 section 1 |
| Bell 1 Tenor: wheel torque at the motoring limit, N·m | 213.896 | 240 | PASS | TL-2519 section 2 |
| Bell 1 Tenor: wheel torque at the generating limit, N·m | 201.181 | 240 | PASS | TL-2519 section 2 |
| Bell 1 Tenor: highest chain torque in a brake stop, limiter fitted, N·m | 236.5 | 240 | PASS | TL-2519 section 2 |
| Bell 1 Tenor: full swing reached, s | 37.1829 | 45 | PASS | Requirement 2.5 |
| Bell 1 Tenor: below clapper angle plus 12 s for the last strikes, slowest stop, s | 17.7818 | 30 | PASS | Requirement 2.8. 12 s is ten strokes, for the foundry's "few swings" |
| Bell 1 Tenor: motor speed at the bottom, rpm | 1520.72 | 1750 | PASS | 4471-B: full torque only to 60 Hz |
| Bell 2 Second: low end of tolerance is not under the clapper angle, deg | 79 | 56 | PASS | TL-2519 section 1 |
| Bell 2 Second: over-swing trip is inside the clearance, deg | 81.5 | 82 | PASS | TL-2519 section 1 |
| Bell 2 Second: wheel torque at the motoring limit, N·m | 213.896 | 240 | PASS | TL-2519 section 2 |
| Bell 2 Second: wheel torque at the generating limit, N·m | 201.181 | 240 | PASS | TL-2519 section 2 |
| Bell 2 Second: highest chain torque in a brake stop, limiter fitted, N·m | 236.5 | 240 | PASS | TL-2519 section 2 |
| Bell 2 Second: full swing reached, s | 29.3203 | 45 | PASS | Requirement 2.5 |
| Bell 2 Second: below clapper angle plus 12 s for the last strikes, slowest stop, s | 18.0617 | 30 | PASS | Requirement 2.8. 12 s is ten strokes, for the foundry's "few swings" |
| Bell 2 Second: motor speed at the bottom, rpm | 1691.68 | 1750 | PASS | 4471-B: full torque only to 60 Hz |
| Bell 3 Third: low end of tolerance is not under the clapper angle, deg | 62.5 | 57 | PASS | TL-2519 section 1 |
| Bell 3 Third: over-swing trip is inside the clearance, deg | 65 | 82 | PASS | TL-2519 section 1 |
| Bell 3 Third: wheel torque at the motoring limit, N·m | 124.381 | 240 | PASS | TL-2519 section 2 |
| Bell 3 Third: wheel torque at the generating limit, N·m | 137.932 | 240 | PASS | TL-2519 section 2 |
| Bell 3 Third: highest chain torque in a brake stop, limiter fitted, N·m | 233.003 | 240 | PASS | TL-2519 section 2 |
| Bell 3 Third: full swing reached, s | 21.792 | 45 | PASS | Requirement 2.5 |
| Bell 3 Third: below clapper angle plus 12 s for the last strikes, slowest stop, s | 13.8244 | 30 | PASS | Requirement 2.8. 12 s is ten strokes, for the foundry's "few swings" |
| Bell 3 Third: motor speed at the bottom, rpm | 1707.57 | 1750 | PASS | 4471-B: full torque only to 60 Hz |
| Bell 4 Treble: low end of tolerance is not under the clapper angle, deg | 64 | 57 | PASS | TL-2519 section 1 |
| Bell 4 Treble: over-swing trip is inside the clearance, deg | 66.5 | 82 | PASS | TL-2519 section 1 |
| Bell 4 Treble: wheel torque at the motoring limit, N·m | 99.516 | 240 | PASS | TL-2519 section 2 |
| Bell 4 Treble: wheel torque at the generating limit, N·m | 117.808 | 240 | PASS | TL-2519 section 2 |
| Bell 4 Treble: highest chain torque in a brake stop, limiter fitted, N·m | 225.38 | 240 | PASS | TL-2519 section 2 |
| Bell 4 Treble: full swing reached, s | 17.5806 | 45 | PASS | Requirement 2.5 |
| Bell 4 Treble: below clapper angle plus 12 s for the last strikes, slowest stop, s | 13.4144 | 30 | PASS | Requirement 2.8. 12 s is ten strokes, for the foundry's "few swings" |
| Bell 4 Treble: motor speed at the bottom, rpm | 1675.03 | 1750 | PASS | 4471-B: full torque only to 60 Hz |
| Weekday (Bell 1): low end of tolerance is not under the clapper angle, deg | 67.5 | 55 | PASS | TL-2519 section 1 |
| Weekday (Bell 1): over-swing trip is inside the clearance, deg | 70 | 82 | PASS | TL-2519 section 1 |
| Weekday (Bell 1): wheel torque at the motoring limit, N·m | 213.896 | 240 | PASS | TL-2519 section 2 |
| Weekday (Bell 1): wheel torque at the generating limit, N·m | 201.181 | 240 | PASS | TL-2519 section 2 |
| Weekday (Bell 1): highest chain torque in a brake stop, limiter fitted, N·m | 236.5 | 240 | PASS | TL-2519 section 2 |
| Weekday (Bell 1): full swing reached, s | 36.3345 | 45 | PASS | Requirement 2.5 |
| Weekday (Bell 1): below clapper angle plus 12 s for the last strikes, slowest stop, s | 17.2823 | 30 | PASS | Requirement 2.8. 12 s is ten strokes, for the foundry's "few swings" |
| Weekday (Bell 1): motor speed at the bottom, rpm | 1492.68 | 1750 | PASS | 4471-B: full torque only to 60 Hz |

… (36 more rows in the original file)

**Sheet: Bells**

| SWING, STROKES PER MINUTE AND TOWER REACTION |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Strokes are counted each way: two to a full cycle. "Low" and "High" are the set angle less and plus the tolerance. |   |   |   |   |   |   |   |   |
| Quantity | Unit | Bell 1 Tenor | Bell 2 Second | Bell 3 Third | Bell 4 Treble | Weekday (Bell 1) | Option: Bell 3 soft | How it is worked |
| A. The bell with its motor coupled |   |   |   |   |   |   |   |   |
| Equivalent length from swing test, chain off | m | 0.9928 | 0.9992 | 0.6494 | 0.6889 | 0.9928 | 0.6494 | Measured. Sheet Swing tests |
| Inertia of bell about gudgeon | kg·m² | 928.665 | 625.323 | 250.013 | 152.246 | 928.665 | 250.013 | mass x distance x equivalent length |
| Motor turns per bell turn |   | 43.8222 | 43.8222 | 43.8222 | 43.8222 | 43.8222 | 43.8222 | gear ratio x 80 / 18 |
| Inertia of motor, gear and brake, seen at the bell | kg·m² | 8.2544 | 8.2544 | 8.2544 | 8.2544 | 8.2544 | 8.2544 | WK² of rotor and brake kit x ratio² |
| Equivalent length with the motor coupled | m | 1.0017 | 1.0124 | 0.6708 | 0.7262 | 1.0017 | 0.6708 | The motor makes every bell slightly slower: most on the treble |
| Weight moment M g d | N·m | 9172.75 | 6137 | 3775.56 | 2167.27 | 9172.75 | 3775.56 |   |
| Small-swing angular frequency | rad/s | 3.1289 | 3.1123 | 3.8235 | 3.6747 | 3.1289 | 3.8235 |   |
| B. Strokes per minute |   |   |   |   |   |   |   |   |
| Low end of tolerance | deg | 69 | 79 | 62.5 | 64 | 67.5 | 57 |   |
| High end of tolerance | deg | 71 | 81 | 64.5 | 66 | 69.5 | 59 |   |
| Strokes per minute at the set angle | /min | 54.2203 | 52.2557 | 67.4481 | 64.5687 | 54.4539 | 68.3682 | Exact pendulum period by arithmetic-geometric mean. These are the figures to time at handover |
| Strokes per minute, low end | /min | 54.3766 | 52.4331 | 67.6215 | 64.7392 | 54.6069 | 68.5266 |   |
| Strokes per minute, high end | /min | 54.0618 | 52.076 | 67.272 | 64.3955 | 54.2987 | 68.207 |   |
| For comparison: at 70 deg with motor | /min | 54.2203 | 53.9314 | 66.2551 | 63.6769 | 54.2203 | 66.2551 |   |
| Pattern-office estimate less true figure at 70 deg | /min | 1.3797 | 1.0686 | -1.3551 | 2.7231 | 1.3797 | -1.3551 | Why the pattern-office figures were not used |
| C. Tower limit 3.1: frequency of each component of the horizontal reaction |   |   |   |   |   |   |   |   |
| First sway frequency in this bell's direction | Hz | 1.52 | 1.46 | 1.52 | 1.46 | 1.52 | 1.52 |   |
| Barred range, lower edge | Hz | 1.368 | 1.314 | 1.368 | 1.314 | 1.368 | 1.368 |   |
| Barred range, upper edge | Hz | 1.672 | 1.606 | 1.672 | 1.606 | 1.672 | 1.672 |   |
| 1st component (swing itself), low to high end: highest | Hz | 0.4531 | 0.4369 | 0.5635 | 0.5395 | 0.4551 | 0.5711 | Must stay below the lower edge: it does |
| 3rd component at low end of tolerance | Hz | 1.3594 | 1.3108 | 1.6905 | 1.6185 | 1.3652 | 1.7132 | Three times the swing frequency |
| 3rd component at high end of tolerance | Hz | 1.3515 | 1.3019 | 1.6818 | 1.6099 | 1.3575 | 1.7052 |   |
| 5th component, lowest | Hz | 2.2526 | 2.1698 | 2.803 | 2.6831 | 2.2624 | 2.842 | Must stay above the upper edge: it does |
| Nome q of the pendulum at the high end |   | 0.0257 | 0.0342 | 0.0209 | 0.022 | 0.0245 | 0.0173 | Standard series for a pendulum |
| Complete elliptic integral K |   | 1.7363 | 1.7929 | 1.7051 | 1.7119 | 1.7287 | 1.6817 |   |
| 1st component ÷ swinging weight |   | 0.5283 | 0.496 | 0.6087 | 0.4814 | 0.526 | 0.5876 |   |
| 3rd component ÷ swinging weight |   | 0.3757 | 0.4735 | 0.3512 | 0.2919 | 0.357 | 0.2801 | Far above 5 %, so it counts |
| 5th component ÷ swinging weight |   | 0.0447 | 0.0749 | 0.034 | 0.0297 | 0.0406 | 0.0225 |   |
| Clear of the barred range at both ends? |   | CLEAR | CLEAR | CLEAR | CLEAR | CLEAR | CLEAR |   |
| Margin of the 3rd component from the nearest edge | Hz | 0.0086 | 0.0032 | 0.0098 | 0.0039 | 0.0028 | 0.0332 | I kept at least 0.002 Hz, to cover the test readings |
| D. Tower limit 3.2: peak horizontal reaction at the high end of tolerance |   |   |   |   |   |   |   |   |
| cos of the angle where the reaction peaks |   | 0.7634 | 0.7337 | 0.7825 | 0.7781 | 0.7679 | 0.7981 | From d/dθ of sinθ(3cosθ - 2cosθ₀) = 0 |
| Peak reaction of this bell | kN | 9.6951 | 7.7771 | 5.2093 | 2.8508 | 9.4049 | 4.6263 | (M g d / Le) sinθ (3cosθ - 2cosθ₀) |
| Added by ±2 mm on the center of gravity | kN | 0.0307 | 0.0261 | 0.0208 | 0.0134 | 0.0298 | 0.0185 |   |
| Sums of bells swinging the same way |   | North-south (1+3) | East-west (2+4) | Weekday (1) | Option (3) |   |   |   |
| Sum of peaks at high end of tolerance, kN | kN | 14.9044 | 10.6279 | 9.4049 | 4.6263 |   |   |   |
| The same with every center of gravity 2 mm low | kN | 14.9559 | 10.6674 | 9.4346 | 4.6448 |   |   |   |
| Limit | kN | 15 | 11 | 15 | 15 |   |   |   |
| Within the limit, center-of-gravity error included? |   | YES | YES | YES | YES |   |   |   |
| E. The window each set angle had to be chosen from |   |   |   |   |   |   |   |   |
| Swing at which the 3rd component crosses the lower edge | deg | 66.7505 | 78.2772 | 99 | 99 | 66.7505 | 99 | Above this swing the bell is clear. 99 = never reached |
| Swing at which it crosses the upper edge | deg | 0 | 0 | 66.6726 | 66.8852 | 0 | 66.6726 | Below this swing the bell is clear. 0 = always under the upper edge |
| Lowest set angle: clapper, and above the range if it must be | deg | 67.7505 | 79.2772 | 58 | 58 | 67.7505 | 58 | Tolerance included |
| Highest set angle: range or 82 deg clearance | deg | 81 | 81 | 65.6726 | 65.8852 | 81 | 65.6726 | Tolerance included. Bell 3 is held lower still by the north-south sum |
| Bell 3: highest set angle that keeps the N-S sum within limit | deg |   |   | 63.8963 |   |   |   | With the tenor at the top of its tolerance and both centers of gravity 2 mm low |
| Set angle, for comparison | deg | 70 | 80 | 63.5 | 65 | 68.5 | 58 |   |
| F. Could all four be made to strike at one rate? (Requirement 2.7) |   |   |   |   |   |   |   |   |
| Fastest rate at which the clapper still strikes | /min | 56.3319 | 55.9072 | 68.5266 | 65.86 |   |   | At the clapper angle |
| Slowest rate, at 82 deg | /min | 52.172 | 51.8941 | 63.7522 | 61.2714 |   |   | At the clearance limit |
| Highest of the slowest rates / lowest of the fastest rates | /min | 63.7522 | 55.9072 | NO COMMON RATE |   |   |   |   |

**Sheet: Start**

| STARTING, STROKE BY STROKE |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each line is one stroke. Torque is averaged over the stroke after the chain ceiling is applied; losses are from the swing tests. Checked against a 1 ms time simulation (sheet Checks). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Bell 1 Tenor |   |   |   |   |   | Bell 2 Second |   |   |   |   |   | Bell 3 Third |   |   |
|   | Motor torque at wheel W, N·m |   |   |   |   | 205 | Motor torque at wheel W, N·m |   |   |   |   | 205 | Motor torque at wheel W, N·m |   |   |
|   | Chain ceiling, N·m |   |   |   |   | 190 | Chain ceiling, N·m |   |   |   |   | 190 | Chain ceiling, N·m |   |   |
|   | Rotor torque factor c, N·m |   |   |   |   | 75.1561 | Rotor torque factor c, N·m |   |   |   |   | 74.3574 | Rotor torque factor c, N·m |   |   |
|   | Weight moment, N·m |   |   |   |   | 9172.75 | Weight moment, N·m |   |   |   |   | 6137 | Weight moment, N·m |   |   |
|   | Set angle, deg |   |   |   |   | 70 | Set angle, deg |   |   |   |   | 80 | Set angle, deg |   |   |
|   | Time to 20 deg, s |   |   |   |   | 14.2412 | Time to 20 deg, s |   |   |   |   | 11.2196 | Time to 20 deg, s |   |   |
|   | Time to leave barred range, s |   |   |   |   | 35.9746 | Time to leave barred range, s |   |   |   |   | 28.8572 | Time to leave barred range, s |   |   |
|   | TIME IN BARRED RANGE ABOVE 20 deg, s |   |   |   |   | 21.7334 | TIME IN BARRED RANGE ABOVE 20 deg, s |   |   |   |   | 17.6376 | TIME IN BARRED RANGE ABOVE 20 deg, s |   |   |
|   | Time to clapper angle, s |   |   |   |   | 30.382 | Time to clapper angle, s |   |   |   |   | 22.0744 | Time to clapper angle, s |   |   |
|   | TIME TO FULL SWING (low end of tolerance), s |   |   |   |   | 37.1829 | TIME TO FULL SWING (low end of tolerance), s |   |   |   |   | 29.3203 | TIME TO FULL SWING (low end of tolerance), s |   |   |
|   | Clapper first strikes after the peal begins, s |   |   |   |   | 45.382 | Clapper first strikes after the peal begins, s |   |   |   |   | 32.0744 | Clapper first strikes after the peal begins, s |   |   |
|   | Time, s | Swing, deg | Swing, rad | Mean torque, N·m | Loss, N·m | Half period, s | Time, s | Swing, deg | Swing, rad | Mean torque, N·m | Loss, N·m | Half period, s | Time, s | Swing, deg | Swing, rad |
| 1 | 5.7 | 1.3701 | 0.0239 | 188.1 | 9.7118 | 1.0041 | 5.7 | 2.0479 | 0.0357 | 188.1 | 7.485 | 1.0095 | 5.7 | 1.7861 | 0.0312 |
| 2 | 6.7041 | 3.3227 | 0.058 | 188.1 | 9.7576 | 1.0043 | 6.7095 | 4.9928 | 0.0871 | 188.1 | 7.5601 | 1.0099 | 6.5217 | 4.4692 | 0.078 |
| 3 | 7.7083 | 5.4969 | 0.0959 | 188.1 | 9.8535 | 1.0047 | 7.7194 | 8.2839 | 0.1446 | 188.1 | 7.7185 | 1.0108 | 7.3437 | 7.5102 | 0.1311 |
| 4 | 8.713 | 7.7205 | 0.1347 | 188.1 | 10.0004 | 1.0053 | 8.7303 | 11.6558 | 0.2034 | 188.1 | 7.9621 | 1.0122 | 8.1663 | 10.6344 | 0.1856 |
| 5 | 9.7182 | 9.9532 | 0.1737 | 188.1 | 10.1977 | 1.0061 | 9.7424 | 15.0479 | 0.2626 | 187.858 | 8.2903 | 1.0141 | 8.9899 | 13.7758 | 0.2404 |
| 6 | 10.7243 | 12.1894 | 0.2127 | 188.088 | 10.4453 | 1.0071 | 10.7565 | 18.4487 | 0.322 | 187.316 | 8.703 | 1.0164 | 9.8147 | 16.925 | 0.2954 |
| 7 | 11.7314 | 14.4286 | 0.2518 | 187.913 | 10.7432 | 1.0083 | 11.7729 | 21.8537 | 0.3814 | 186.62 | 9.2002 | 1.0192 | 10.6411 | 20.0819 | 0.3505 |
| 8 | 12.7396 | 16.6693 | 0.2909 | 187.596 | 11.0916 | 1.0097 | 12.7921 | 25.262 | 0.4409 | 185.837 | 9.7821 | 1.0226 | 11.4695 | 23.2478 | 0.4058 |
| 9 | 13.7493 | 18.9103 | 0.33 | 187.189 | 11.4902 | 1.0113 | 13.8147 | 28.6742 | 0.5005 | 185.004 | 10.4489 | 1.0264 | 12.3003 | 26.4239 | 0.4612 |
| 10 | 14.7607 | 21.1507 | 0.3692 | 186.722 | 11.9389 | 1.0132 | 14.8412 | 32.0917 | 0.5601 | 184.142 | 11.2013 | 1.0308 | 13.1337 | 29.6116 | 0.5168 |
| 11 | 15.7739 | 23.3904 | 0.4082 | 186.215 | 12.4376 | 1.0152 | 15.872 | 35.5163 | 0.6199 | 183.266 | 12.0402 | 1.0358 | 13.9701 | 32.8123 | 0.5727 |
| 12 | 16.7891 | 25.6292 | 0.4473 | 185.68 | 12.9863 | 1.0175 | 16.9078 | 38.9501 | 0.6798 | 182.383 | 12.9667 | 1.0412 | 14.81 | 36.0275 | 0.6288 |
| 13 | 17.8067 | 27.8671 | 0.4864 | 185.126 | 13.5848 | 1.02 | 17.949 | 42.3957 | 0.7399 | 181.502 | 13.9822 | 1.0473 | 15.6537 | 39.2586 | 0.6852 |
| 14 | 18.8267 | 30.1045 | 0.5254 | 184.559 | 14.2332 | 1.0227 | 18.9963 | 45.8557 | 0.8003 | 180.627 | 15.0886 | 1.054 | 16.5017 | 42.5073 | 0.7419 |
| 15 | 19.8494 | 32.3416 | 0.5645 | 183.984 | 14.9316 | 1.0257 | 20.0504 | 49.3329 | 0.861 | 179.762 | 16.2878 | 1.0614 | 17.3544 | 45.775 | 0.7989 |
| 16 | 20.8751 | 34.5786 | 0.6035 | 183.404 | 15.68 | 1.0288 | 21.1118 | 52.8305 | 0.9221 | 178.91 | 17.5825 | 1.0695 | 18.2123 | 49.0636 | 0.8563 |
| 17 | 21.9039 | 36.816 | 0.6426 | 182.821 | 16.4786 | 1.0322 | 22.1812 | 56.3517 | 0.9835 | 178.073 | 18.9755 | 1.0782 | 19.0758 | 52.3718 | 0.9141 |
| 18 | 22.9362 | 39.0541 | 0.6816 | 182.239 | 17.3275 | 1.0359 | 23.2595 | 59.9003 | 1.0455 | 177.256 | 20.4702 | 1.0878 | 19.9454 | 55.6971 | 0.9721 |
| 19 | 23.972 | 41.2934 | 0.7207 | 181.658 | 18.227 | 1.0398 | 24.3473 | 63.4803 | 1.1079 | 176.459 | 22.0706 | 1.0983 | 20.8217 | 59.0376 | 1.0304 |
| 20 | 25.0118 | 43.5343 | 0.7598 | 181.08 | 19.1773 | 1.0439 | 25.4456 | 67.096 | 1.171 | 175.685 | 23.7812 | 1.1097 | 21.7053 | 62.392 | 1.0889 |
| 21 | 26.0557 | 45.7773 | 0.799 | 180.507 | 20.1788 | 1.0483 | 26.5553 | 70.7522 | 1.2349 | 174.936 | 25.6073 | 1.1221 | 22.5948 | 63.5 | 1.1083 |
| 22 | 27.1039 | 48.0228 | 0.8382 | 179.939 | 21.2318 | 1.0529 | 27.6773 | 74.4542 | 1.2995 | 174.213 | 27.555 | 1.1356 | 23.4844 | 63.5 | 1.1083 |
| 23 | 28.1568 | 50.2713 | 0.8774 | 179.377 | 22.3367 | 1.0578 | 28.813 | 78.2082 | 1.365 | 173.52 | 29.6315 | 1.1482 | 24.374 | 63.5 | 1.1083 |
| 24 | 29.2147 | 52.5233 | 0.9167 | 178.823 | 23.494 | 1.063 | 29.9612 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 25.2636 | 63.5 | 1.1083 |
| 25 | 30.2777 | 54.7794 | 0.9561 | 178.277 | 24.7043 | 1.0685 | 31.1094 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 26.1531 | 63.5 | 1.1083 |
| 26 | 31.3462 | 57.04 | 0.9955 | 177.74 | 25.968 | 1.0743 | 32.2576 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 27.0427 | 63.5 | 1.1083 |
| 27 | 32.4205 | 59.3058 | 1.0351 | 177.212 | 27.2859 | 1.0804 | 33.4058 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 27.9323 | 63.5 | 1.1083 |
| 28 | 33.5009 | 61.5772 | 1.0747 | 176.694 | 28.6586 | 1.0868 | 34.554 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 28.8219 | 63.5 | 1.1083 |
| 29 | 34.5877 | 63.855 | 1.1145 | 176.186 | 30.0869 | 1.0936 | 35.7022 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 29.7114 | 63.5 | 1.1083 |
| 30 | 35.6813 | 66.1396 | 1.1544 | 175.69 | 31.5716 | 1.1007 | 36.8504 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 30.601 | 63.5 | 1.1083 |
| 31 | 36.7819 | 68.4317 | 1.1944 | 175.205 | 33.1137 | 1.1066 | 37.9986 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 31.4906 | 63.5 | 1.1083 |
| 32 | 37.8885 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 39.1468 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 32.3801 | 63.5 | 1.1083 |
| 33 | 38.9951 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 40.295 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 33.2697 | 63.5 | 1.1083 |
| 34 | 40.1017 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 41.4432 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 34.1593 | 63.5 | 1.1083 |
| 35 | 41.2083 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 42.5914 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 35.0489 | 63.5 | 1.1083 |
| 36 | 42.3149 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 43.7396 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 35.9384 | 63.5 | 1.1083 |
| 37 | 43.4215 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 44.8878 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 36.828 | 63.5 | 1.1083 |
| 38 | 44.5281 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 46.036 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 37.7176 | 63.5 | 1.1083 |
| 39 | 45.6347 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 47.1842 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 38.6072 | 63.5 | 1.1083 |
| 40 | 46.7413 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 48.3324 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 39.4967 | 63.5 | 1.1083 |
| 41 | 47.8479 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 49.4806 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 40.3863 | 63.5 | 1.1083 |
| 42 | 48.9545 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 50.6288 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 41.2759 | 63.5 | 1.1083 |
| 43 | 50.0611 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 51.777 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 42.1654 | 63.5 | 1.1083 |
| 44 | 51.1677 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 52.9252 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 43.055 | 63.5 | 1.1083 |
| 45 | 52.2743 | 70 | 1.2217 | 174.881 | 34.1991 | 1.1066 | 54.0734 | 80 | 1.3963 | 173.203 | 30.6586 | 1.1482 | 43.9446 | 63.5 | 1.1083 |

… (25 more rows and more columns in the original file)

**Sheet: Stop-normal**

| NORMAL STOP: THE MOTORS HOLD THE BELLS BACK |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Used when the clock ends a ring, the key is turned to Off, or a fault leaves the motor and its drive usable. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Bell 1 Tenor |   |   |   |   |   | Bell 2 Second |   |   |   |   |   | Bell 3 Third |   |   |
|   | Holding-back torque at wheel W, N·m |   |   |   |   | 190 | Holding-back torque at wheel W, N·m |   |   |   |   | 190 | Holding-back torque at wheel W, N·m |   |   |
|   | Chain ceiling, N·m |   |   |   |   | 190 | Chain ceiling, N·m |   |   |   |   | 190 | Chain ceiling, N·m |   |   |
|   | Rotor torque factor c, N·m |   |   |   |   | 86.8958 | Rotor torque factor c, N·m |   |   |   |   | 85.9723 | Rotor torque factor c, N·m |   |   |
|   | Weight moment, N·m |   |   |   |   | 9172.75 | Weight moment, N·m |   |   |   |   | 6137 | Weight moment, N·m |   |   |
|   | Starts from (high end of tolerance), deg |   |   |   |   | 71 | Starts from (high end of tolerance), deg |   |   |   |   | 81 | Starts from (high end of tolerance), deg |   |   |
|   | Time to fall below clapper angle, s |   |   |   |   | 5.6705 | Time to fall below clapper angle, s |   |   |   |   | 5.9898 | Time to fall below clapper angle, s |   |   |
|   | Time to enter barred range, s |   |   |   |   | 1.4495 | Time to enter barred range, s |   |   |   |   | 0.6026 | Time to enter barred range, s |   |   |
|   | Time to fall below 20 deg, s |   |   |   |   | 19.5144 | Time to fall below 20 deg, s |   |   |   |   | 15.7809 | Time to fall below 20 deg, s |   |   |
|   | TIME IN BARRED RANGE ABOVE 20 deg, s |   |   |   |   | 18.0649 | TIME IN BARRED RANGE ABOVE 20 deg, s |   |   |   |   | 15.1783 | TIME IN BARRED RANGE ABOVE 20 deg, s |   |   |
|   | Time to fall below 2 deg (as good as still), s |   |   |   |   | 26.8622 | Time to fall below 2 deg (as good as still), s |   |   |   |   | 20.7864 | Time to fall below 2 deg (as good as still), s |   |   |
|   | Energy returned through the drive, J |   |   |   |   | 5753.35 | Energy returned through the drive, J |   |   |   |   | 4814.58 | Energy returned through the drive, J |   |   |
|   | Greatest braking power, W |   |   |   |   | 642.124 | Greatest braking power, W |   |   |   |   | 714.314 | Greatest braking power, W |   |   |
|   | Time, s | Swing, deg | Swing, rad | Mean torque, N·m | Loss, N·m | Half period, s | Time, s | Swing, deg | Swing, rad | Mean torque, N·m | Loss, N·m | Half period, s | Time, s | Swing, deg | Swing, rad |
| 0 | 0 | 71 | 1.2392 | 166.353 | 34.904 | 1.1041 | 0 | 81 | 1.4137 | 164.35 | 31.2419 | 1.1442 | 0 | 64.5 | 1.1257 |
| 1 | 1.1041 | 67.7444 | 1.1824 | 167.171 | 32.6458 | 1.0944 | 1.1442 | 75.8303 | 1.3235 | 165.471 | 28.3043 | 1.1257 | 0.8882 | 59.4884 | 1.0383 |
| 2 | 2.1985 | 64.595 | 1.1274 | 167.995 | 30.5621 | 1.0856 | 2.27 | 71.0027 | 1.2392 | 166.604 | 25.736 | 1.11 | 1.7658 | 54.741 | 0.9554 |
| 3 | 3.2841 | 61.5343 | 1.074 | 168.827 | 28.6322 | 1.0775 | 3.38 | 66.3868 | 1.1587 | 167.761 | 23.4382 | 1.0964 | 2.6343 | 50.1365 | 0.875 |
| 4 | 4.3616 | 58.5523 | 1.0219 | 169.666 | 26.8419 | 1.0701 | 4.4764 | 61.9496 | 1.0812 | 168.939 | 21.3749 | 1.0843 | 3.495 | 45.6566 | 0.7969 |
| 5 | 5.4317 | 55.64 | 0.9711 | 170.511 | 25.1793 | 1.0634 | 5.5607 | 57.6625 | 1.0064 | 170.135 | 19.517 | 1.0737 | 4.3488 | 41.2835 | 0.7205 |
| 6 | 6.4951 | 52.7898 | 0.9214 | 171.361 | 23.6343 | 1.0572 | 6.6345 | 53.502 | 0.9338 | 171.347 | 17.8412 | 1.0643 | 5.1966 | 37.0042 | 0.6458 |
| 7 | 7.5523 | 49.9949 | 0.8726 | 172.217 | 22.1982 | 1.0514 | 7.6988 | 49.4487 | 0.863 | 172.574 | 16.3293 | 1.056 | 6.0391 | 32.8104 | 0.5726 |
| 8 | 8.6037 | 47.2492 | 0.8247 | 173.078 | 20.8634 | 1.0462 | 8.7548 | 45.4862 | 0.7939 | 173.815 | 14.9663 | 1.0486 | 6.877 | 28.6983 | 0.5009 |
| 9 | 9.6499 | 44.5475 | 0.7775 | 173.944 | 19.6235 | 1.0413 | 9.8034 | 41.6002 | 0.7261 | 175.068 | 13.7401 | 1.042 | 7.7111 | 24.6616 | 0.4304 |
| 10 | 10.6912 | 41.8848 | 0.731 | 174.814 | 18.4729 | 1.0369 | 10.8453 | 37.7786 | 0.6594 | 176.334 | 12.641 | 1.0361 | 8.5419 | 20.6871 | 0.3611 |
| 11 | 11.7281 | 39.2568 | 0.6852 | 175.689 | 17.4069 | 1.0328 | 11.8815 | 34.0102 | 0.5936 | 177.612 | 11.6608 | 1.031 | 9.37 | 16.7636 | 0.2926 |
| 12 | 12.7609 | 36.6595 | 0.6398 | 176.568 | 16.4211 | 1.029 | 12.9124 | 30.2855 | 0.5286 | 178.901 | 10.7931 | 1.0264 | 10.1958 | 12.8808 | 0.2248 |
| 13 | 13.7899 | 34.089 | 0.595 | 177.452 | 15.512 | 1.0256 | 13.9389 | 26.5953 | 0.4642 | 180.201 | 10.0326 | 1.0225 | 11.02 | 9.0292 | 0.1576 |
| 14 | 14.8155 | 31.5421 | 0.5505 | 178.34 | 14.6763 | 1.0224 | 14.9614 | 22.9315 | 0.4002 | 181.512 | 9.3751 | 1.0191 | 11.8429 | 5.2 | 0.0908 |
| 15 | 15.8379 | 29.0155 | 0.5064 | 179.232 | 13.9114 | 1.0196 | 15.9805 | 19.2863 | 0.3366 | 182.833 | 8.8175 | 1.0163 | 12.6649 | 1.3875 | 0.0242 |
| 16 | 16.8574 | 26.5061 | 0.4626 | 180.128 | 13.2148 | 1.017 | 16.9967 | 15.6522 | 0.2732 | 184.165 | 8.3575 | 1.0139 | 13.4866 | 0 | 0 |
| 17 | 17.8744 | 24.0112 | 0.4191 | 181.029 | 12.5847 | 1.0146 | 18.0106 | 12.0221 | 0.2098 | 185.507 | 7.9935 | 1.0121 | 14.3083 | 0 | 0 |
| 18 | 18.889 | 21.5281 | 0.3757 | 181.933 | 12.0194 | 1.0125 | 19.0227 | 8.3887 | 0.1464 | 186.859 | 7.7248 | 1.0107 | 15.1299 | 0 | 0 |
| 19 | 19.9015 | 19.0541 | 0.3326 | 182.842 | 11.5175 | 1.0107 | 20.0334 | 4.7436 | 0.0828 | 188.222 | 7.5514 | 1.0098 | 15.9516 | 0 | 0 |
| 20 | 20.9122 | 16.5867 | 0.2895 | 183.755 | 11.0779 | 1.0091 | 21.0432 | 1.0644 | 0.0186 | 50.5602 | 7.4739 | 1.0094 | 16.7733 | 0 | 0 |
| 21 | 21.9213 | 14.1235 | 0.2465 | 184.672 | 10.6997 | 1.0077 | 22.0527 | 0 | 0 | 0 | 7.4698 | 1.0094 | 17.5949 | 0 | 0 |
| 22 | 22.929 | 11.662 | 0.2035 | 185.594 | 10.3824 | 1.0065 | 23.0621 | 0 | 0 | 0 | 7.4698 | 1.0094 | 18.4166 | 0 | 0 |
| 23 | 23.9355 | 9.1999 | 0.1606 | 186.519 | 10.1256 | 1.0056 | 24.0715 | 0 | 0 | 0 | 7.4698 | 1.0094 | 19.2383 | 0 | 0 |
| 24 | 24.9411 | 6.7347 | 0.1175 | 187.449 | 9.9292 | 1.0049 | 25.0809 | 0 | 0 | 0 | 7.4698 | 1.0094 | 20.0599 | 0 | 0 |
| 25 | 25.9459 | 4.2637 | 0.0744 | 188.384 | 9.7933 | 1.0044 | 26.0904 | 0 | 0 | 0 | 7.4698 | 1.0094 | 20.8816 | 0 | 0 |
| 26 | 26.9503 | 1.7824 | 0.0311 | 84.6633 | 9.7183 | 1.0041 | 27.0998 | 0 | 0 | 0 | 7.4698 | 1.0094 | 21.7033 | 0 | 0 |
| 27 | 27.9544 | 1.0369 | 0.0181 | 49.2515 | 9.7078 | 1.0041 | 28.1092 | 0 | 0 | 0 | 7.4698 | 1.0094 | 22.5249 | 0 | 0 |
| 28 | 28.9585 | 0.3111 | 0.0054 | 14.7753 | 9.7029 | 1.004 | 29.1186 | 0 | 0 | 0 | 7.4698 | 1.0094 | 23.3466 | 0 | 0 |
| 29 | 29.9625 | 0.0405 | 0.0007 | 1.9215 | 9.7025 | 1.004 | 30.128 | 0 | 0 | 0 | 7.4698 | 1.0094 | 24.1682 | 0 | 0 |
| 30 | 30.9665 | 0 | 0 | 0 | 9.7025 | 1.004 | 31.1374 | 0 | 0 | 0 | 7.4698 | 1.0094 | 24.9899 | 0 | 0 |
| 31 | 31.9706 | 0 | 0 | 0 | 9.7025 | 1.004 | 32.1469 | 0 | 0 | 0 | 7.4698 | 1.0094 | 25.8116 | 0 | 0 |
| 32 | 32.9746 | 0 | 0 | 0 | 9.7025 | 1.004 | 33.1563 | 0 | 0 | 0 | 7.4698 | 1.0094 | 26.6332 | 0 | 0 |
| 33 | 33.9787 | 0 | 0 | 0 | 9.7025 | 1.004 | 34.1657 | 0 | 0 | 0 | 7.4698 | 1.0094 | 27.4549 | 0 | 0 |
| 34 | 34.9827 | 0 | 0 | 0 | 9.7025 | 1.004 | 35.1751 | 0 | 0 | 0 | 7.4698 | 1.0094 | 28.2766 | 0 | 0 |
| 35 | 35.9868 | 0 | 0 | 0 | 9.7025 | 1.004 | 36.1845 | 0 | 0 | 0 | 7.4698 | 1.0094 | 29.0982 | 0 | 0 |
| 36 | 36.9908 | 0 | 0 | 0 | 9.7025 | 1.004 | 37.194 | 0 | 0 | 0 | 7.4698 | 1.0094 | 29.9199 | 0 | 0 |
| 37 | 37.9948 | 0 | 0 | 0 | 9.7025 | 1.004 | 38.2034 | 0 | 0 | 0 | 7.4698 | 1.0094 | 30.7416 | 0 | 0 |
| 38 | 38.9989 | 0 | 0 | 0 | 9.7025 | 1.004 | 39.2128 | 0 | 0 | 0 | 7.4698 | 1.0094 | 31.5632 | 0 | 0 |
| 39 | 40.0029 | 0 | 0 | 0 | 9.7025 | 1.004 | 40.2222 | 0 | 0 | 0 | 7.4698 | 1.0094 | 32.3849 | 0 | 0 |
| 40 | 41.007 | 0 | 0 | 0 | 9.7025 | 1.004 | 41.2316 | 0 | 0 | 0 | 7.4698 | 1.0094 | 33.2065 | 0 | 0 |
| 41 | 42.011 | 0 | 0 | 0 | 9.7025 | 1.004 | 42.2411 | 0 | 0 | 0 | 7.4698 | 1.0094 | 34.0282 | 0 | 0 |
| 42 | 43.015 | 0 | 0 | 0 | 9.7025 | 1.004 | 43.2505 | 0 | 0 | 0 | 7.4698 | 1.0094 | 34.8499 | 0 | 0 |
| 43 | 44.0191 | 0 | 0 | 0 | 9.7025 | 1.004 | 44.2599 | 0 | 0 | 0 | 7.4698 | 1.0094 | 35.6715 | 0 | 0 |

… (26 more rows and more columns in the original file)

**Sheet: Stop-brake**

| BRAKE STOP: POWER REMOVED, SPRING BRAKES ON |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Used for emergency stop, hatch, power cut, drive or controller failure. Timed with the weakest brake the maker allows. 0.1 s is allowed for the circuit to drop out. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Bell 1 Tenor |   |   |   |   |   | Bell 2 Second |   |   |   |   |   | Bell 3 Third |   |   |
|   | Brake kit fitted |   |   |   |   | BK-B | Brake kit fitted |   |   |   |   | BK-B | Brake kit fitted |   |   |
|   | Wheel torque, weakest brake (-15 %), N·m |   |   |   |   | 168.598 | Wheel torque, weakest brake (-15 %), N·m |   |   |   |   | 168.598 | Wheel torque, weakest brake (-15 %), N·m |   |   |
|   | Wheel torque, strongest brake (+15 %), N·m |   |   |   |   | 226.097 | Wheel torque, strongest brake (+15 %), N·m |   |   |   |   | 226.097 | Wheel torque, strongest brake (+15 %), N·m |   |   |
|   | Weight moment, N·m |   |   |   |   | 9172.75 | Weight moment, N·m |   |   |   |   | 6137 | Weight moment, N·m |   |   |
|   | Starts from (high end of tolerance), deg |   |   |   |   | 71 | Starts from (high end of tolerance), deg |   |   |   |   | 81 | Starts from (high end of tolerance), deg |   |   |
|   | Time to fall below clapper angle, s |   |   |   |   | 5.7818 | Time to fall below clapper angle, s |   |   |   |   | 6.0617 | Time to fall below clapper angle, s |   |   |
|   | Time to enter barred range, s |   |   |   |   | 1.5595 | Time to enter barred range, s |   |   |   |   | 0.7147 | Time to enter barred range, s |   |   |
|   | Time to fall below 20 deg, s |   |   |   |   | 20.1869 | Time to fall below 20 deg, s |   |   |   |   | 16.2471 | Time to fall below 20 deg, s |   |   |
|   | TIME IN BARRED RANGE ABOVE 20 deg, s |   |   |   |   | 18.6274 | TIME IN BARRED RANGE ABOVE 20 deg, s |   |   |   |   | 15.5324 | TIME IN BARRED RANGE ABOVE 20 deg, s |   |   |
|   | Time to fall below 2 deg (as good as still), s |   |   |   |   | 28.23 | Time to fall below 2 deg (as good as still), s |   |   |   |   | 21.7355 | Time to fall below 2 deg (as good as still), s |   |   |
|   | Rotor torque at end of swing, N·m |   |   |   |   | 82.1616 | Rotor torque at end of swing, N·m |   |   |   |   | 84.9138 | Rotor torque at end of swing, N·m |   |   |
|   | Chain torque with NO limiter, strongest brake, N·m |   |   |   |   | 308.258 | Chain torque with NO limiter, strongest brake, N·m |   |   |   |   | 311.01 | Chain torque with NO limiter, strongest brake, N·m |   |   |
|   | Chain torque with limiter, highest, N·m |   |   |   |   | 236.5 | Chain torque with limiter, highest, N·m |   |   |   |   | 236.5 | Chain torque with limiter, highest, N·m |   |   |
|   | Energy taken by brake, kJ |   |   |   |   | 6.1864 | Energy taken by brake, kJ |   |   |   |   | 5.177 | Energy taken by brake, kJ |   |   |
|   | Brake can hold the bell off hanging by up to, deg |   |   |   |   | 1.4124 | Brake can hold the bell off hanging by up to, deg |   |   |   |   | 2.1113 | Brake can hold the bell off hanging by up to, deg |   |   |
|   | Time, s | Swing, deg | Swing, rad | Mean torque, N·m | Loss, N·m | Half period, s | Time, s | Swing, deg | Swing, rad | Mean torque, N·m | Loss, N·m | Half period, s | Time, s | Swing, deg | Swing, rad |
| 0 | 0.125 | 71 | 1.2392 | 168.598 | 34.904 | 1.1041 | 0.125 | 81 | 1.4137 | 168.598 | 31.2419 | 1.1442 | 0.125 | 64.5 | 1.1257 |
| 1 | 1.2291 | 67.7077 | 1.1817 | 168.598 | 32.6209 | 1.0943 | 1.2692 | 75.7169 | 1.3215 | 168.598 | 28.242 | 1.1254 | 1.0132 | 60.5056 | 1.056 |
| 2 | 2.3234 | 64.5377 | 1.1264 | 168.598 | 30.5251 | 1.0854 | 2.3946 | 70.8205 | 1.2361 | 168.598 | 25.6423 | 1.1095 | 1.8928 | 56.7045 | 0.9897 |
| 3 | 3.4088 | 61.4699 | 1.0729 | 168.598 | 28.5926 | 1.0773 | 3.5041 | 66.1673 | 1.1548 | 168.598 | 23.3327 | 1.0957 | 2.765 | 53.0394 | 0.9257 |
| 4 | 4.4862 | 58.4934 | 1.0209 | 168.598 | 26.8075 | 1.07 | 4.5998 | 61.7212 | 1.0772 | 168.598 | 21.2726 | 1.0838 | 3.6306 | 49.494 | 0.8638 |
| 5 | 5.5562 | 55.5987 | 0.9704 | 168.598 | 25.1564 | 1.0633 | 5.6836 | 57.4512 | 1.0027 | 168.598 | 19.4288 | 1.0732 | 4.4902 | 46.0532 | 0.8038 |
| 6 | 6.6194 | 52.7774 | 0.9211 | 168.598 | 23.6278 | 1.0571 | 6.7568 | 53.332 | 0.9308 | 168.598 | 17.7754 | 1.064 | 5.3446 | 42.7045 | 0.7453 |
| 7 | 7.6766 | 50.0224 | 0.8731 | 168.598 | 22.2119 | 1.0515 | 7.8208 | 49.343 | 0.8612 | 168.598 | 16.2914 | 1.0558 | 6.1942 | 39.4369 | 0.6883 |
| 8 | 8.7281 | 47.3272 | 0.826 | 168.598 | 20.9002 | 1.0463 | 8.8766 | 45.4668 | 0.7935 | 168.598 | 14.9599 | 1.0485 | 7.0396 | 36.2407 | 0.6325 |
| 9 | 9.7744 | 44.6863 | 0.7799 | 168.598 | 19.6854 | 1.0416 | 9.9251 | 41.6887 | 0.7276 | 168.598 | 13.7668 | 1.0421 | 7.8813 | 33.1075 | 0.5778 |
| 10 | 10.816 | 42.0945 | 0.7347 | 168.598 | 18.561 | 1.0372 | 10.9672 | 37.9961 | 0.6632 | 168.598 | 12.7007 | 1.0364 | 8.7195 | 30.0299 | 0.5241 |
| 11 | 11.8532 | 39.5474 | 0.6902 | 168.598 | 17.5214 | 1.0332 | 12.0037 | 34.378 | 0.6 | 168.598 | 11.7519 | 1.0314 | 9.5548 | 27.0011 | 0.4713 |
| 12 | 12.8864 | 37.0409 | 0.6465 | 168.598 | 16.5616 | 1.0296 | 13.0351 | 30.8246 | 0.538 | 168.598 | 10.9125 | 1.0271 | 10.3874 | 24.0149 | 0.4191 |
| 13 | 13.916 | 34.5711 | 0.6034 | 168.598 | 15.6774 | 1.0262 | 14.0622 | 27.3273 | 0.477 | 168.598 | 10.1756 | 1.0232 | 11.2178 | 21.0657 | 0.3677 |
| 14 | 14.9422 | 32.1347 | 0.5609 | 168.598 | 14.8649 | 1.0231 | 15.0854 | 23.8782 | 0.4168 | 168.598 | 9.5357 | 1.0199 | 12.0461 | 18.1483 | 0.3167 |
| 15 | 15.9653 | 29.7286 | 0.5189 | 168.598 | 14.1208 | 1.0203 | 16.1053 | 20.4702 | 0.3573 | 168.598 | 8.9881 | 1.0171 | 12.8727 | 15.2579 | 0.2663 |
| 16 | 16.9856 | 27.3497 | 0.4773 | 168.598 | 13.442 | 1.0178 | 17.1225 | 17.0967 | 0.2984 | 168.598 | 8.5289 | 1.0148 | 13.6978 | 12.39 | 0.2162 |
| 17 | 18.0034 | 24.9954 | 0.4363 | 168.598 | 12.8259 | 1.0155 | 18.1372 | 13.7517 | 0.24 | 168.598 | 8.155 | 1.0129 | 14.5218 | 9.5402 | 0.1665 |
| 18 | 19.0189 | 22.6632 | 0.3955 | 168.598 | 12.2702 | 1.0135 | 19.1501 | 10.4293 | 0.182 | 168.598 | 7.8639 | 1.0114 | 15.3448 | 6.7045 | 0.117 |
| 19 | 20.0324 | 20.3506 | 0.3552 | 168.598 | 11.7729 | 1.0116 | 20.1615 | 7.1242 | 0.1243 | 168.598 | 7.6537 | 1.0103 | 16.1671 | 3.8791 | 0.0677 |
| 20 | 21.044 | 18.0555 | 0.3151 | 168.598 | 11.3322 | 1.01 | 21.1719 | 3.8314 | 0.0669 | 168.598 | 7.523 | 1.0097 | 16.989 | 1.0614 | 0.0185 |
| 21 | 22.054 | 15.7756 | 0.2753 | 168.598 | 10.9466 | 1.0086 | 22.1816 | 0.5506 | 0.0096 | 168.598 | 7.4709 | 1.0094 | 17.8107 | 0 | 0 |
| 22 | 23.0626 | 13.5088 | 0.2358 | 168.598 | 10.6148 | 1.0074 | 23.191 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 18.6323 | 0 | 0 |
| 23 | 24.07 | 11.2534 | 0.1964 | 168.598 | 10.3356 | 1.0063 | 24.2004 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 19.454 | 0 | 0 |
| 24 | 25.0763 | 9.0072 | 0.1572 | 168.598 | 10.108 | 1.0055 | 25.2098 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 20.2757 | 0 | 0 |
| 25 | 26.0818 | 6.7686 | 0.1181 | 168.598 | 9.9315 | 1.0049 | 26.2192 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 21.0973 | 0 | 0 |
| 26 | 27.0867 | 4.5356 | 0.0792 | 168.598 | 9.8053 | 1.0044 | 27.2287 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 21.919 | 0 | 0 |
| 27 | 28.0911 | 2.3068 | 0.0403 | 168.598 | 9.7291 | 1.0041 | 28.2381 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 22.7407 | 0 | 0 |
| 28 | 29.0953 | 0.0892 | 0.0016 | 168.598 | 9.7025 | 1.004 | 29.2475 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 23.5623 | 0 | 0 |
| 29 | 30.0993 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 30.2569 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 24.384 | 0 | 0 |
| 30 | 31.1033 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 31.2663 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 25.2057 | 0 | 0 |
| 31 | 32.1074 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 32.2758 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 26.0273 | 0 | 0 |
| 32 | 33.1114 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 33.2852 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 26.849 | 0 | 0 |
| 33 | 34.1155 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 34.2946 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 27.6706 | 0 | 0 |
| 34 | 35.1195 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 35.304 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 28.4923 | 0 | 0 |
| 35 | 36.1235 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 36.3134 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 29.314 | 0 | 0 |
| 36 | 37.1276 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 37.3229 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 30.1356 | 0 | 0 |
| 37 | 38.1316 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 38.3323 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 30.9573 | 0 | 0 |
| 38 | 39.1357 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 39.3417 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 31.779 | 0 | 0 |
| 39 | 40.1397 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 40.3511 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 32.6006 | 0 | 0 |
| 40 | 41.1437 | 0 | 0 | 168.598 | 9.7025 | 1.004 | 41.3605 | 0 | 0 | 168.598 | 7.4698 | 1.0094 | 33.4223 | 0 | 0 |

… (29 more rows and more columns in the original file)

**Sheet: Drive and brake**

| DRIVE, BRAKE AND LIMITER SETTINGS |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Settings to enter in each Norvane NV3-1P-1.5 drive (our D-115), the torque they give, and the proof that 240 N·m is respected. |   |   |   |   |   |   |   |
| Item | Unit | Bell 1 Tenor | Bell 2 Second | Bell 3 Third | Bell 4 Treble | Weekday (Bell 1) | Why |
| A. Enter in the drive |   |   |   |   |   |   |   |
| Control method |   | Torque, open-loop vector | Torque, open-loop vector | Torque, open-loop vector | Torque, open-loop vector | Torque, open-loop vector | Torque follows the bell; a speed setting would fight the bell's own time. Torque reference from the controller, ±10 V |
| Reference scale, 10 V equals | % rated | 100 | 100 | 100 | 100 | 100 | Both directions. 0 V = no torque |
| Torque limit, motoring | % rated | 88 | 88 | 52 | 42 | 88 | Factory 200 % would give almost 500 N·m at the wheel |
| Torque limit, generating | % rated | 68 | 68 | 46 | 39 | 68 | Set separately, and lower |
| Motor rated voltage / current / speed |   | 230 V / 5.1 A / 1750 rpm | 230 V / 5.1 A / 1750 rpm | 230 V / 5.1 A / 1750 rpm | 230 V / 5.1 A / 1750 rpm | 230 V / 5.1 A / 1750 rpm | Motor nameplate. Leads T1-T3 paralleled with T7-T9 |
| Electronic motor overload | A | 5.1 | 5.1 | 5.1 | 5.1 | 5.1 | Set to motor full-load current. Winding thermostat is wired as well |
| Torque set to zero below motor frequency | Hz | 1 | 1 | 1 | 1 | 1 | Drive torque control is only good down to 1 Hz. Covers the moment of reversal at each end |
| Overspeed trip | rpm | 1900 | 1900 | 1900 | 1900 | 1900 | Fastest bell speed is below (row "Motor speed at the bottom") |
| Torque ramp | ms | 50 | 50 | 50 | 50 | 50 | Takes up the chain slack without a knock |
| Automatic restart after trip |   | Off | Off | Off | Off | Off | A tripped drive stays tripped until reset at the cabinet |
| Stop mode when run signal is removed |   | Coast (brake takes over) | Coast (brake takes over) | Coast (brake takes over) | Coast (brake takes over) | Coast (brake takes over) |   |
| Safe torque off |   | Both channels wired | Both channels wired | Both channels wired | Both channels wired | Both channels wired | To emergency-stop and hatch relays |
| Braking transistor |   | On, 385 V | On, 385 V | On, 385 V | On, 385 V | On, 385 V | 100 ohm resistor R-100 fitted |
| DC link choke |   | DCR-15 fitted | DCR-15 fitted | DCR-15 fitted | DCR-15 fitted | DCR-15 fitted | Brings input current down from 14.2 to 10.4 A |
| B. What those settings give at the wheel |   |   |   |   |   |   |   |
| Starting torque as a share of motor rating | % | 84.4223 | 84.4223 | 46.2163 | 38.1729 | 84.4223 | Motor torque the controller asks for at the start |
| Wheel torque at the motoring limit | N·m | 213.896 | 213.896 | 124.381 | 99.516 | 213.896 | (limit x rated - drag) x 43.82 x 0.93 |
| Wheel torque at the generating limit | N·m | 201.181 | 201.181 | 137.932 | 117.808 | 201.181 | (limit x rated + drag) x 43.82 / 0.93 |
| For comparison: at the 200 % factory limit | N·m | 492.386 | 492.386 | 492.386 | 492.386 | 492.386 | More than twice what the wheel clamp can take |
| Extra from the rotor at the end of a swing | N·m | 76.4103 | 78.9698 | 108.914 | 101.824 | 75.6953 | The bell drags the motor rotor round with it. This adds to the chain even with the motor off |
| Worst case if the controller pushed the wrong way: no limiter | N·m | 284.957 | 287.338 | 255.044 | 227.297 | 284.293 | This is one of two reasons for the limiter |
| C. Torque limiter (all four bells) |   |   |   |   |   |   |   |
| Slip setting, at the pinion | N·m | 48.375 | 48.375 | 48.375 | 48.375 | 48.375 | Set on the bench with a torque wrench on the pinion, then witness-marked |
| Slip setting, at the pinion | lb·ft | 35.6795 | 35.6795 | 35.6795 | 35.6795 | 35.6795 |   |
| Lowest slip torque, at the wheel | N·m | 193.5 | 193.5 | 193.5 | 193.5 | 193.5 | Must be above the chain ceiling, so it does not slip in ordinary ringing |
| Highest slip torque, at the wheel | N·m | 236.5 | 236.5 | 236.5 | 236.5 | 236.5 | Must be below 240 |
| D. Spring brake |   |   |   |   |   |   |   |
| Kit |   | BK-B | BK-B | BK-A | BK-A | BK-B | BK-A is too weak for bells 1 and 2 (sheet Checks, part B); BK-C is too strong for any |
| Brake torque at the motor, nominal | lb·ft | 3 | 3 | 1.5 | 1.5 | 3 | Fixed by the spring pack. Not adjustable |
| Wheel torque, brake alone, +15 % and gear losses | N·m | 226.097 | 226.097 | 115.891 | 115.891 | 226.097 |   |
| Wheel torque with rotor added, no limiter | N·m | 308.258 | 311.01 | 233.003 | 225.38 | 307.49 | Bells 1 and 2 would exceed 240. With the limiter they cannot |
| Coil current at 24 VDC | A | 1 | 1 | 0.9 | 0.9 | 1 | Switched on the DC side through a K-110 module |
| Set time | ms | 25 | 25 | 25 | 25 | 25 | DC-side switching. On the AC side it would be 140 to 160 ms |
| E. Speed, power and braking resistor |   |   |   |   |   |   |   |
| Motor speed at the bottom of the swing | rpm | 1520.72 | 1691.68 | 1707.57 | 1675.03 | 1492.68 | All below 1750, so full torque is available throughout |
| Peak shaft power while starting | W | 791.208 | 881.956 | 475.946 | 382.142 | 776.35 |   |
| Peak power returned in a normal stop | W | 642.124 | 714.314 | 455.384 | 372.255 | 630.286 | Resistor R-100 can absorb 385² / 100 = 1,482 W, and 3 kW for 5 s |
| Energy into the resistor, one stop | J | 5753.35 | 4814.58 | 1999.63 | 1195.76 | 5543.16 |   |
| Average power over the stop | W | 214.18 | 231.621 | 159.551 | 128.254 | 208.364 | Continuous rating is 300 W |

**Sheet: Timers**

| CONTROLLER TIMERS AND TRIP POINTS |   |   |   |   |
|---|---|---|---|---|
| One value for all bells unless shown otherwise. Yellow cells may be changed. |   |   |   |   |
| No. | Timer or trip point | Unit | Setting | What it is for |
| T01 | Belfry sounder and beacon before the first bell moves | s | 10 | Warns anyone in the belfry. The first bell therefore starts 10 s after the clock calls |
| T02 | Drives allowed to power up (inside the 10 s) | s | 4 | Contactors K1, K2 close, drives charge and report ready |
| T03 | Brake must prove released within | s | 0.5 | From the kit's own microswitch. No torque is given until it proves |
| T04 | Interval between bells starting in a full peal | s | 5 | Requirement 2.6. Order 4, 3, 2, 1 |
| T05 | First push builds up over | s | 2 | Foundry section 4: do not snatch a bell from rest |
| T06 | Each bell must be at full swing within | s | 45 | Requirement 2.5. If not, all bells are stopped by their motors |
| T07 | Bells 1 and 2: longest time allowed in the barred range while starting | s | 24.5 | Letter 6, 3.3. If reached, all bells are stopped |
| T08 | Strokes outside tolerance before the bells are stopped | strokes | 3 | Counted one after another; a single stray stroke is recorded only |
| T09 | Over-swing trip above set angle | deg | 1.5 | Acts on one reading. Bell 2: 81.5 deg, inside the 82 deg clearance |
| T10 | No encoder counts during the middle of a swing | s | 0.2 | Encoder or cable has failed: that bell's brake sets at once |
| T11 | Left and right swings differ by more than | deg | 1.5 | Encoder has slipped or lost count: that bell's brake sets |
| T12 | Bell counted as hanging still: swing under 1 deg for | s | 5 | Then the brake sets. Bell is never parked off its hanging position in a normal stop |
| T13 | Brake must prove set within | s | 0.5 | Otherwise alarm, and that bell is barred from starting |
| T14 | Contactors K1, K2 open after the last brake is set | s | 10 | Requirement 1.4: motor power is off whenever no bell is ringing |
| T15 | Settling time with brakes released, after any brake stop | s | 30 | Lets the bells hang true before encoders are zeroed. Needs a Reset first |
| T16 | Tilt sensor must agree that the bell hangs true, within | ± deg | 1.5 | Average of 5 s, bell at rest only |
| T17 | Clock contact must be steady for | s | 1 | Ignores contact bounce and lightning noise |
| T18 | Longest full peal | min | 12 | Clock is programmed for 10. Guards against a stuck clock contact |
| T19 | Longest weekday ring | min | 5 | Clock is programmed for 3 |
| T20 | Hatch must be shut after "Belfry clear" is pressed within | s | 60 | Otherwise press it again |
| T21 | Brake stops allowed in any hour, each bell |   | 10 | Maker's limit, 4471-B page 2. Further starts wait |

**Sheet: Supply**

| SUPPLY, CABLES, CONDUITS AND CABINET |   |   |   |   |
|---|---|---|---|---|
| Shows that the 50 A supply is enough (Requirement 5.1) and that the cables fit the two existing conduits. |   |   |   |   |
| A. Load on the 50 A supply |   |   |   |   |
|   | With chokes (as designed) | Without chokes |   | Note |
| Rated input of one D-115 drive, A | 10.4 | 14.2 |   | Parts list, sheet Drives |
| Number of drives | 4 | 4 |   |   |
| 24 V power supply W-024 at full load, A | 2.6 | 2.6 |   | Parts list |
| Load by NEC 430.24: 125 % of largest drive + the other three + 125 % of continuous load, A | 47.45 | 63.6 |   | All four drives at full rating at once, which never happens |
| Supply breaker, A | 50 | 50 |   | Site notes, 29 January |
| Enough? | YES | NO |   | This is why the chokes are fitted |
| Most the bells really draw: all four start pushes at their peak together, A | 21.4337 |   |   | Motor and drive 80 % efficient, power factor 0.7 (assumption 9) |
| B. Voltage drop, sacristy to ringing chamber |   |   |   |   |
| Run one way, ft | 118 |   |   | Site notes |
| 6 AWG copper, ohm per 1,000 ft | 0.491 |   |   | NEC chapter 9, table 8 |
| Drop at the NEC load, V | 5.4983 |   |   |   |
| Drop, share of 240 V | 0.0229 |   |   | 3 % is the usual guide |
| 6 AWG ampacity at 60 °C terminals, A | 55 |   |   | NEC table 310.16. More than 50 A breaker |
| C. Conduit fill |   |   |   |   |
| Cable | Diameter, in | How many in C1 (2 in) | How many in C2 (1-1/4 in) | Note |
| C-314 motor, 3 x 14 AWG + grounds | 0.56 | 4 | 0 | One per motor |
| C-182 brake coil, 1 pair | 0.2 | 4 | 0 | One per motor |
| C-188 thermostat, disconnect and brake switch | 0.24 | 4 | 0 | One per motor |
| C-224 encoder, 3 pairs | 0.26 | 0 | 4 | One per bell |
| C-188 tilt sensor | 0.24 | 0 | 4 | One per bell |
| C-188 hatch, emergency stop, sounder/button, lamp/aux | 0.24 | 0 | 4 | One each |
| Cable area, sq in |   | 1.2918 | 0.5743 |   |
| Inside area of EMT, sq in |   | 3.356 | 1.496 | NEC chapter 9, table 4 |
| Fill |   | 0.3849 | 0.3839 | Limit is 40 % (NEC chapter 9, table 1) |
| Fits? |   | YES | YES |   |
| D. Motor cable |   |   |   |   |
| Motor full-load current, NEC table 430.250, A | 6 |   |   | 1-1/2 HP, 230 V, three phase |
| 14 AWG at 90 °C, A | 25 |   |   | NEC table 310.16 |
| Reduction: 20 current-carrying conductors in C1 | 0.5 |   |   | NEC table 310.15(C)(1), 10 to 20 conductors (12 motor + 8 brake) |
| Reduction: belfry at 104 °F | 0.91 |   |   | NEC table 310.15(B)(1), 90 °C column |
| Ampacity left, A | 11.375 |   |   |   |
| Needed: 125 % of motor current, A | 7.5 |   |   |   |
| Enough? | YES |   |   |   |
| Longest motor cable, with 10 ft of tails, ft | 88 |   |   | Drive maker allows 165 ft |
| E. 24 V DC load on W-024 (10 A) |   |   |   |   |
| Brake coils, two BK-B and two BK-A | 3.8 |   |   | 4471-B page 2 |
| Controller C24 and three expansion modules | 1.2 |   |   | Assumption 9 |
| Operator panel H7 | 0.6 |   |   | Assumption 9 |
| Safety relays and expansion | 0.3 |   |   | Assumption 9 |
| Contactors K1, K2, KB1, KB2 coils | 0.9 |   |   | Assumption 9 |
| Four encoders, four tilt sensors | 0.38 |   |   | TLS-90 sheet 35 mA; encoder assumption 9 |
| Interface relays, lamps, sounder | 0.5 |   |   | Assumption 9 |
| Total, A | 7.68 |   |   | Supply gives 10 A |
| F. Cabinet temperature |   |   |   |   |
| Heat during a peal, all drives at rated loss, W | 352 |   |   | 4 drives at 68 W (parts list); 80 W for chokes, power supply, controls |
| Heat when idle, W | 40 |   |   | Controls only |
| Surface giving off heat, m² | 2.14 |   |   | 48 x 36 x 12 in, back against the wall |
| Rise when idle, °C | 3.3985 |   |   | 5.5 W per m² per °C, painted steel |
| Further rise over a 12-minute peal, °C | 6.6695 |   |   | Heat soaks into about 38 kJ/°C of steel and equipment |
| Hottest inside, °C, with the room at 100 °F | 47.8679 |   |   | Must stay under 50 (assumption 9). No fan is needed |
| Coldest inside, °C, with the room at 31 °F | 2.7985 |   |   | Above freezing |

**Sheet: Angle scan**

| ANGLE SCAN |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each bell at every half degree. The bold band on the chart is where the tower letter bars steady ringing. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Swing, deg | Bell 1 /min | 3rd comp. Hz | Peak, kN | Barred? | Strikes? | Bell 2 /min | 3rd comp. Hz | Peak, kN | Barred? | Strikes? | Bell 3 /min | 3rd comp. Hz | Peak, kN | Barred? | Strikes? |
| 20 | 59.3037 | 1.4826 | 3.3084 | barred | no | 58.9878 | 1.4747 | 2.19 | barred | no | 72.4668 | 1.8117 | 2.0334 | clear | no |
| 20.5 | 59.2807 | 1.482 | 3.3346 | barred | no | 58.9649 | 1.4741 | 2.2073 | barred | no | 72.4387 | 1.811 | 2.0495 | clear | no |
| 21 | 59.2571 | 1.4814 | 3.3615 | barred | no | 58.9414 | 1.4735 | 2.2251 | barred | no | 72.4099 | 1.8102 | 2.066 | clear | no |
| 21.5 | 59.233 | 1.4808 | 3.3891 | barred | no | 58.9174 | 1.4729 | 2.2434 | barred | no | 72.3804 | 1.8095 | 2.083 | clear | no |
| 22 | 59.2083 | 1.4802 | 3.4174 | barred | no | 58.8928 | 1.4723 | 2.2621 | barred | no | 72.3502 | 1.8088 | 2.1003 | clear | no |
| 22.5 | 59.183 | 1.4796 | 3.4464 | barred | no | 58.8677 | 1.4717 | 2.2813 | barred | no | 72.3193 | 1.808 | 2.1182 | clear | no |
| 23 | 59.1572 | 1.4789 | 3.476 | barred | no | 58.842 | 1.471 | 2.3009 | barred | no | 72.2878 | 1.8072 | 2.1364 | clear | no |
| 23.5 | 59.1308 | 1.4783 | 3.5064 | barred | no | 58.8157 | 1.4704 | 2.321 | barred | no | 72.2555 | 1.8064 | 2.155 | clear | no |
| 24 | 59.1038 | 1.4776 | 3.5374 | barred | no | 58.7889 | 1.4697 | 2.3416 | barred | no | 72.2225 | 1.8056 | 2.1741 | clear | no |
| 24.5 | 59.0763 | 1.4769 | 3.5692 | barred | no | 58.7615 | 1.469 | 2.3626 | barred | no | 72.1889 | 1.8047 | 2.1936 | clear | no |
| 25 | 59.0481 | 1.4762 | 3.6016 | barred | no | 58.7335 | 1.4683 | 2.3841 | barred | no | 72.1545 | 1.8039 | 2.2136 | clear | no |
| 25.5 | 59.0195 | 1.4755 | 3.6348 | barred | no | 58.705 | 1.4676 | 2.406 | barred | no | 72.1195 | 1.803 | 2.234 | clear | no |
| 26 | 58.9902 | 1.4748 | 3.6687 | barred | no | 58.6759 | 1.4669 | 2.4284 | barred | no | 72.0838 | 1.8021 | 2.2548 | clear | no |
| 26.5 | 58.9604 | 1.474 | 3.7033 | barred | no | 58.6463 | 1.4662 | 2.4513 | barred | no | 72.0473 | 1.8012 | 2.276 | clear | no |
| 27 | 58.9301 | 1.4733 | 3.7385 | barred | no | 58.6161 | 1.4654 | 2.4747 | barred | no | 72.0102 | 1.8003 | 2.2977 | clear | no |
| 27.5 | 58.8991 | 1.4725 | 3.7745 | barred | no | 58.5853 | 1.4646 | 2.4985 | barred | no | 71.9724 | 1.7993 | 2.3199 | clear | no |
| 28 | 58.8676 | 1.4717 | 3.8113 | barred | no | 58.554 | 1.4638 | 2.5228 | barred | no | 71.934 | 1.7983 | 2.3424 | clear | no |
| 28.5 | 58.8356 | 1.4709 | 3.8487 | barred | no | 58.5221 | 1.4631 | 2.5476 | barred | no | 71.8948 | 1.7974 | 2.3654 | clear | no |
| 29 | 58.803 | 1.4701 | 3.8868 | barred | no | 58.4896 | 1.4622 | 2.5728 | barred | no | 71.8549 | 1.7964 | 2.3889 | clear | no |
| 29.5 | 58.7698 | 1.4692 | 3.9257 | barred | no | 58.4566 | 1.4614 | 2.5986 | barred | no | 71.8144 | 1.7954 | 2.4128 | clear | no |
| 30 | 58.736 | 1.4684 | 3.9653 | barred | no | 58.4231 | 1.4606 | 2.6248 | barred | no | 71.7731 | 1.7943 | 2.4371 | clear | no |
| 30.5 | 58.7017 | 1.4675 | 4.0056 | barred | no | 58.3889 | 1.4597 | 2.6515 | barred | no | 71.7312 | 1.7933 | 2.4619 | clear | no |
| 31 | 58.6668 | 1.4667 | 4.0467 | barred | no | 58.3542 | 1.4589 | 2.6786 | barred | no | 71.6885 | 1.7922 | 2.4871 | clear | no |
| 31.5 | 58.6314 | 1.4658 | 4.0884 | barred | no | 58.319 | 1.458 | 2.7063 | barred | no | 71.6452 | 1.7911 | 2.5128 | clear | no |
| 32 | 58.5953 | 1.4649 | 4.1309 | barred | no | 58.2831 | 1.4571 | 2.7344 | barred | no | 71.6012 | 1.79 | 2.5389 | clear | no |
| 32.5 | 58.5588 | 1.464 | 4.1742 | barred | no | 58.2468 | 1.4562 | 2.763 | barred | no | 71.5565 | 1.7889 | 2.5655 | clear | no |
| 33 | 58.5216 | 1.463 | 4.2182 | barred | no | 58.2098 | 1.4552 | 2.7922 | barred | no | 71.5111 | 1.7878 | 2.5925 | clear | no |
| 33.5 | 58.4839 | 1.4621 | 4.2629 | barred | no | 58.1723 | 1.4543 | 2.8217 | barred | no | 71.4651 | 1.7866 | 2.62 | clear | no |
| 34 | 58.4457 | 1.4611 | 4.3083 | barred | no | 58.1343 | 1.4534 | 2.8518 | barred | no | 71.4183 | 1.7855 | 2.6479 | clear | no |
| 34.5 | 58.4068 | 1.4602 | 4.3545 | barred | no | 58.0956 | 1.4524 | 2.8824 | barred | no | 71.3709 | 1.7843 | 2.6763 | clear | no |
| 35 | 58.3674 | 1.4592 | 4.4014 | barred | no | 58.0564 | 1.4514 | 2.9134 | barred | no | 71.3227 | 1.7831 | 2.7051 | clear | no |
| 35.5 | 58.3275 | 1.4582 | 4.4491 | barred | no | 58.0167 | 1.4504 | 2.945 | barred | no | 71.2739 | 1.7818 | 2.7344 | clear | no |
| 36 | 58.287 | 1.4572 | 4.4975 | barred | no | 57.9764 | 1.4494 | 2.977 | barred | no | 71.2244 | 1.7806 | 2.7642 | clear | no |
| 36.5 | 58.2459 | 1.4561 | 4.5466 | barred | no | 57.9355 | 1.4484 | 3.0096 | barred | no | 71.1742 | 1.7794 | 2.7944 | clear | no |
| 37 | 58.2042 | 1.4551 | 4.5965 | barred | no | 57.8941 | 1.4474 | 3.0426 | barred | no | 71.1233 | 1.7781 | 2.825 | clear | no |
| 37.5 | 58.162 | 1.4541 | 4.6471 | barred | no | 57.8521 | 1.4463 | 3.0761 | barred | no | 71.0717 | 1.7768 | 2.8561 | clear | no |
| 38 | 58.1193 | 1.453 | 4.6985 | barred | no | 57.8096 | 1.4452 | 3.1101 | barred | no | 71.0195 | 1.7755 | 2.8877 | clear | no |
| 38.5 | 58.0759 | 1.4519 | 4.7506 | barred | no | 57.7665 | 1.4442 | 3.1446 | barred | no | 70.9665 | 1.7742 | 2.9198 | clear | no |
| 39 | 58.032 | 1.4508 | 4.8035 | barred | no | 57.7228 | 1.4431 | 3.1796 | barred | no | 70.9129 | 1.7728 | 2.9523 | clear | no |
| 39.5 | 57.9876 | 1.4497 | 4.8571 | barred | no | 57.6786 | 1.442 | 3.2151 | barred | no | 70.8586 | 1.7715 | 2.9852 | clear | no |
| 40 | 57.9426 | 1.4486 | 4.9115 | barred | no | 57.6339 | 1.4408 | 3.2511 | barred | no | 70.8036 | 1.7701 | 3.0186 | clear | no |
| 40.5 | 57.897 | 1.4474 | 4.9666 | barred | no | 57.5885 | 1.4397 | 3.2876 | barred | no | 70.7479 | 1.7687 | 3.0525 | clear | no |
| 41 | 57.8509 | 1.4463 | 5.0225 | barred | no | 57.5426 | 1.4386 | 3.3245 | barred | no | 70.6915 | 1.7673 | 3.0868 | clear | no |
| 41.5 | 57.8042 | 1.4451 | 5.0791 | barred | no | 57.4962 | 1.4374 | 3.362 | barred | no | 70.6344 | 1.7659 | 3.1216 | clear | no |
| 42 | 57.7569 | 1.4439 | 5.1364 | barred | no | 57.4492 | 1.4362 | 3.4 | barred | no | 70.5767 | 1.7644 | 3.1569 | clear | no |
| 42.5 | 57.7091 | 1.4427 | 5.1946 | barred | no | 57.4016 | 1.435 | 3.4385 | barred | no | 70.5183 | 1.763 | 3.1926 | clear | no |
| 43 | 57.6607 | 1.4415 | 5.2534 | barred | no | 57.3535 | 1.4338 | 3.4774 | barred | no | 70.4591 | 1.7615 | 3.2288 | clear | no |
| 43.5 | 57.6118 | 1.4403 | 5.313 | barred | no | 57.3048 | 1.4326 | 3.5169 | barred | no | 70.3993 | 1.76 | 3.2654 | clear | no |
| 44 | 57.5623 | 1.4391 | 5.3734 | barred | no | 57.2556 | 1.4314 | 3.5568 | barred | no | 70.3389 | 1.7585 | 3.3025 | clear | no |
| 44.5 | 57.5122 | 1.4378 | 5.4345 | barred | no | 57.2058 | 1.4301 | 3.5973 | barred | no | 70.2777 | 1.7569 | 3.3401 | clear | no |
| 45 | 57.4616 | 1.4365 | 5.4964 | barred | no | 57.1554 | 1.4289 | 3.6383 | barred | no | 70.2158 | 1.7554 | 3.3781 | clear | no |
| 45.5 | 57.4104 | 1.4353 | 5.559 | barred | no | 57.1045 | 1.4276 | 3.6797 | barred | no | 70.1533 | 1.7538 | 3.4166 | clear | no |
| 46 | 57.3587 | 1.434 | 5.6223 | barred | no | 57.0531 | 1.4263 | 3.7216 | barred | no | 70.0901 | 1.7523 | 3.4555 | clear | no |
| 46.5 | 57.3064 | 1.4327 | 5.6864 | barred | no | 57.0011 | 1.425 | 3.7641 | barred | no | 70.0262 | 1.7507 | 3.4949 | clear | no |
| 47 | 57.2535 | 1.4313 | 5.7513 | barred | no | 56.9485 | 1.4237 | 3.807 | barred | no | 69.9616 | 1.749 | 3.5348 | clear | no |
| 47.5 | 57.2001 | 1.43 | 5.8169 | barred | no | 56.8953 | 1.4224 | 3.8504 | barred | no | 69.8963 | 1.7474 | 3.5751 | clear | no |
| 48 | 57.1461 | 1.4287 | 5.8832 | barred | no | 56.8417 | 1.421 | 3.8943 | barred | no | 69.8303 | 1.7458 | 3.6159 | clear | no |

… (68 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Swing tests**

| SWING TESTS REDUCED |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Readings taken from swing\_test\_bell1-4.csv: time the bell crossed the hanging position, and the reading at each end of swing. The rest is worked here. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Bell 1 Tenor |   |   |   |   |   |   |   |   | Bell 2 Second |   |   |   |   |   |
|   |   | 1.3698 | Encoder zero error, deg (median) |   |   |   |   |   |   |   | -0.8592 | Encoder zero error, deg (median) |   |   |   |
|   |   | 0.9928 | Equivalent length L, m (mean, all swings) |   |   |   |   |   |   |   | 0.9992 | Equivalent length L, m (mean, all swings) |   |   |   |
|   |   | 0.0005 | Spread of L (std. deviation), m |   |   |   |   |   |   |   | 0.0005 | Spread of L (std. deviation), m |   |   |   |
|   |   | 0.0011 | Loss: constant term a |   |   |   |   |   |   |   | 0.0012 | Loss: constant term a |   |   |   |
|   |   | 0.0018 | Loss: coefficient b on swing² |   |   |   |   |   |   |   | 0.0019 | Loss: coefficient b on swing² |   |   |   |
|   |   | 74.1972 | Let go at (true swing), deg |   |   |   |   |   |   |   | 76.1112 | Let go at (true swing), deg |   |   |   |
|   | Crossing time, s | End reading, deg | Zero error, deg | Swing, deg | Full cycle, s | AGM | Length L, m | Loss ÷ (M g d) | (swing, rad)² | Crossing time, s | End reading, deg | Zero error, deg | Swing, deg | Full cycle, s | AGM |
| 1 | 7.2085 | -72.25 |   | 73.6197 | 2.2256 | 0.8983 | 0.993 | 0.0039 | 1.6252 | 7.8639 | -76.269 |   | 75.4098 | 2.2447 | 0.8935 |
| 2 | 8.3223 | 74.412 | 1.381 | 73.0422 | 2.2214 | 0.9 | 0.9929 | 0.0038 | 1.5976 | 8.9873 | 73.849 | -0.8668 | 74.7083 | 2.2402 | 0.8955 |
| 3 | 9.4341 | -71.05 | 1.3893 | 72.4197 | 2.2175 | 0.9016 | 0.9929 | 0.0036 | 1.5737 | 10.1086 | -74.896 | -0.8528 | 74.0367 | 2.2355 | 0.8973 |
| 4 | 10.5437 | 73.245 | 1.3698 | 71.8752 | 2.2138 | 0.9031 | 0.9928 | 0.0038 | 1.5499 | 11.2275 | 72.532 | -0.87 | 73.3912 | 2.2307 | 0.899 |
| 5 | 11.6516 | -69.961 | 1.3553 | 71.3307 | 2.2101 | 0.9046 | 0.9929 | 0.0038 | 1.5238 | 12.3441 | -73.648 | -0.8777 | 72.7887 | 2.2267 | 0.9008 |
| 6 | 12.7575 | 72.098 | 1.355 | 70.7283 | 2.2064 | 0.9061 | 0.9929 | 0.0035 | 1.5005 | 13.4582 | 71.253 | -0.8775 | 72.1123 | 2.2228 | 0.9025 |
| 7 | 13.8617 | -68.815 | 1.3793 | 70.1847 | 2.203 | 0.9075 | 0.9929 | 0.0036 | 1.479 | 14.5708 | -72.368 | -0.8602 | 71.5088 | 2.2179 | 0.9041 |
| 8 | 14.9639 | 71.049 | 1.381 | 69.6792 | 2.1998 | 0.9089 | 0.993 | 0.0036 | 1.4557 | 15.681 | 70.042 | -0.85 | 70.9013 | 2.2139 | 0.9058 |
| 9 | 16.0647 | -67.759 | 1.3795 | 69.1287 | 2.1963 | 0.9103 | 0.9928 | 0.0034 | 1.4342 | 16.7887 | -71.116 | -0.837 | 70.2567 | 2.2106 | 0.9074 |
| 10 | 17.1637 | 69.987 | 1.3635 | 68.6172 | 2.1931 | 0.9116 | 0.9928 | 0.0035 | 1.414 | 17.8949 | 68.842 | -0.8485 | 69.7013 | 2.2068 | 0.9089 |
| 11 | 18.261 | -66.761 | 1.3585 | 68.1308 | 2.1897 | 0.9129 | 0.9925 | 0.0035 | 1.392 | 18.9993 | -69.962 | -0.8537 | 69.1028 | 2.2025 | 0.9104 |
| 12 | 19.3568 | 68.969 | 1.358 | 67.5992 | 2.1865 | 0.9142 | 0.9924 | 0.0035 | 1.3721 | 20.1017 | 67.667 | -0.8522 | 68.5263 | 2.199 | 0.9119 |
| 13 | 20.4507 | -65.745 | 1.3582 | 67.1148 | 2.1838 | 0.9154 | 0.9928 | 0.0036 | 1.3505 | 21.2018 | -68.781 | -0.8475 | 67.9218 | 2.196 | 0.9134 |
| 14 | 21.5433 | 67.954 | 1.3653 | 66.5842 | 2.181 | 0.9167 | 0.993 | 0.0034 | 1.3298 | 22.3007 | 66.505 | -0.8672 | 67.3642 | 2.1924 | 0.9148 |
| 15 | 22.6345 | -64.702 | 1.3818 | 66.0717 | 2.178 | 0.918 | 0.9929 | 0.0034 | 1.3112 | 23.3978 | -67.698 | -0.8675 | 66.8388 | 2.1892 | 0.9162 |
| 16 | 23.7243 | 66.977 | 1.3825 | 65.6072 | 2.175 | 0.9192 | 0.9928 | 0.0034 | 1.2906 | 24.4931 | 65.421 | -0.851 | 66.2802 | 2.186 | 0.9176 |
| 17 | 24.8125 | -63.722 | 1.3855 | 65.0918 | 2.1724 | 0.9204 | 0.993 | 0.0033 | 1.2728 | 25.587 | -66.548 | -0.8355 | 65.6887 | 2.1826 | 0.9189 |
| 18 | 25.8993 | 66.009 | 1.3775 | 64.6393 | 2.1698 | 0.9215 | 0.9931 | 0.0032 | 1.2538 | 26.6791 | 64.333 | -0.8512 | 65.1923 | 2.1795 | 0.9202 |
| 19 | 26.9849 | -62.786 | 1.386 | 64.1557 | 2.1669 | 0.9226 | 0.9928 | 0.0033 | 1.2375 | 27.7696 | -65.523 | -0.859 | 64.6637 | 2.1765 | 0.9215 |
| 20 | 28.0691 | 65.107 | 1.3918 | 63.7373 | 2.1642 | 0.9237 | 0.9927 | 0.0034 | 1.2179 | 28.8586 | 63.277 | -0.8622 | 64.1363 | 2.1741 | 0.9228 |
| 21 | 29.1518 | -61.861 | 1.385 | 63.2308 | 2.1618 | 0.9248 | 0.9929 | 0.0031 | 1.2008 | 29.9461 | -64.48 | -0.8605 | 63.6208 | 2.1709 | 0.924 |
| 22 | 30.2333 | 64.155 | 1.3667 | 62.7852 | 2.1595 | 0.9259 | 0.993 | 0.0031 | 1.1843 | 31.0327 | 62.241 | -0.8738 | 63.1003 | 2.1675 | 0.9252 |
| 23 | 31.3136 | -60.982 | 1.3655 | 62.3518 | 2.1572 | 0.9269 | 0.9932 | 0.003 | 1.1672 | 32.117 | -63.497 | -0.8745 | 62.6377 | 2.1648 | 0.9263 |
| 24 | 32.3928 | 63.271 | 1.3567 | 61.9012 | 2.1548 | 0.9279 | 0.9931 | 0.0031 | 1.1522 | 33.2002 | 61.255 | -0.8707 | 62.1142 | 2.1621 | 0.9275 |
| 25 | 33.4708 | -60.133 | 1.3525 | 61.5027 | 2.1519 | 0.9289 | 0.9925 | 0.003 | 1.1348 | 34.2818 | -62.496 | -0.858 | 61.6367 | 2.1602 | 0.9286 |
| 26 | 34.5476 | 62.405 | 1.3473 | 61.0352 | 2.1495 | 0.9299 | 0.9924 | 0.003 | 1.1208 | 35.3623 | 60.305 | -0.8515 | 61.1643 | 2.1574 | 0.9297 |
| 27 | 35.6227 | -59.288 | 1.3502 | 60.6578 | 2.1477 | 0.9308 | 0.9928 | 0.0032 | 1.104 | 36.442 | -61.52 | -0.8438 | 60.6608 | 2.155 | 0.9308 |
| 28 | 36.6971 | 61.572 | 1.3665 | 60.2022 | 2.1454 | 0.9319 | 0.9928 | 0.0032 | 1.0879 | 37.5197 | 59.36 | -0.8468 | 60.2193 | 2.1524 | 0.9319 |
| 29 | 37.7704 | -58.39 | 1.3713 | 59.7597 | 2.1433 | 0.9328 | 0.993 | 0.003 | 1.072 | 38.597 | -60.587 | -0.8512 | 59.7278 | 2.1494 | 0.9329 |
| 30 | 38.8425 | 60.693 | 1.356 | 59.3233 | 2.141 | 0.9338 | 0.9928 | 0.0029 | 1.0583 | 39.6721 | 58.409 | -0.8618 | 59.2683 | 2.1474 | 0.934 |
| 31 | 39.9137 | -57.572 | 1.3642 | 58.9417 | 2.1393 | 0.9346 | 0.9931 | 0.003 | 1.0438 | 40.7464 | -59.678 | -0.859 | 58.8188 | 2.1453 | 0.935 |
| 32 | 40.9835 | 59.908 | 1.3758 | 58.5382 | 2.1376 | 0.9355 | 0.9935 | 0.003 | 1.0287 | 41.8195 | 57.511 | -0.8615 | 58.3702 | 2.1429 | 0.9359 |
| 33 | 42.053 | -56.741 | 1.3813 | 58.1108 | 2.1351 | 0.9364 | 0.993 | 0.0027 | 1.0152 | 42.8917 | -58.79 | -0.8592 | 57.9308 | 2.1406 | 0.9369 |
| 34 | 43.1211 | 59.099 | 1.3667 | 57.7293 | 2.1328 | 0.9373 | 0.9926 | 0.0027 | 1.0022 | 43.9624 | 56.632 | -0.8585 | 57.4913 | 2.1384 | 0.9378 |
| 35 | 44.1881 | -55.99 | 1.3722 | 57.3597 | 2.1309 | 0.938 | 0.9925 | 0.003 | 0.9897 | 45.0323 | -57.908 | -0.8553 | 57.0487 | 2.1365 | 0.9388 |
| 36 | 45.2539 | 58.37 | 1.391 | 57.0003 | 2.1295 | 0.9389 | 0.993 | 0.003 | 0.9743 | 46.1008 | 55.763 | -0.8648 | 56.6223 | 2.1346 | 0.9397 |
| 37 | 46.319 | -55.186 | 1.3875 | 56.5558 | 2.1276 | 0.9398 | 0.9931 | 0.0027 | 0.9615 | 47.1688 | -57.077 | -0.869 | 56.2178 | 2.1322 | 0.9406 |
| 38 | 47.3834 | 57.552 | 1.367 | 56.1823 | 2.1253 | 0.9406 | 0.9926 | 0.0028 | 0.9491 | 48.2354 | 54.915 | -0.8695 | 55.7743 | 2.1305 | 0.9415 |
| 39 | 48.4466 | -54.45 | 1.361 | 55.8197 | 2.1235 | 0.9414 | 0.9926 | 0.0029 | 0.9357 | 49.301 | -56.231 | -0.8648 | 55.3717 | 2.1286 | 0.9423 |
| 40 | 49.5087 | 56.792 | 1.3658 | 55.4222 | 2.1222 | 0.9422 | 0.9931 | 0.0027 | 0.9228 | 50.3659 | 54.088 | -0.866 | 54.9472 | 2.1264 | 0.9432 |
| 41 | 50.5701 | -53.671 | 1.3802 | 55.0408 | 2.1204 | 0.9429 | 0.993 | 0.0027 | 0.9115 | 51.4296 | -55.409 | -0.862 | 54.5498 | 2.1245 | 0.944 |
| 42 | 51.6309 | 56.071 | 1.3787 | 54.7013 | 2.1189 | 0.9437 | 0.9932 | 0.0026 | 0.899 | 52.4923 | 53.282 | -0.8533 | 54.1412 | 2.1228 | 0.9449 |
| 43 | 52.6905 | -52.956 | 1.3853 | 54.3257 | 2.1171 | 0.9444 | 0.993 | 0.0026 | 0.8887 | 53.5541 | -54.568 | -0.8357 | 53.7088 | 2.121 | 0.9457 |
| 44 | 53.7498 | 55.382 | 1.3893 | 54.0123 | 2.1148 | 0.9451 | 0.9923 | 0.0029 | 0.8758 | 54.6151 | 52.511 | -0.8457 | 53.3702 | 2.1189 | 0.9464 |
| 45 | 54.8076 | -52.251 | 1.3753 | 53.6208 | 2.1136 | 0.9459 | 0.9928 | 0.0026 | 0.8638 | 55.6751 | -53.837 | -0.8672 | 52.9778 | 2.1176 | 0.9472 |
| 46 | 55.8646 | 54.621 | 1.3573 | 53.2512 | 2.1121 | 0.9466 | 0.9928 | 0.0024 | 0.8535 | 56.734 | 51.694 | -0.878 | 52.5532 | 2.1163 | 0.948 |
| 47 | 56.9212 | -51.562 | 1.369 | 52.9318 | 2.1106 | 0.9472 | 0.9928 | 0.0025 | 0.8431 | 57.7927 | -53.063 | -0.8695 | 52.2037 | 2.1141 | 0.9487 |
| 48 | 57.9767 | 53.979 | 1.3762 | 52.6093 | 2.1092 | 0.9479 | 0.9929 | 0.0027 | 0.832 | 58.8503 | 50.954 | -0.8598 | 51.8132 | 2.1121 | 0.9495 |
| 49 | 59.0318 | -50.891 | 1.366 | 52.2608 | 2.1076 | 0.9486 | 0.9928 | 0.0028 | 0.8204 | 59.9068 | -52.284 | -0.8493 | 51.4248 | 2.1105 | 0.9502 |
| 50 | 60.0859 | 53.267 | 1.375 | 51.8972 | 2.1062 | 0.9493 | 0.993 | 0.0026 | 0.8083 | 60.9624 | 50.217 | -0.855 | 51.0763 | 2.1093 | 0.9509 |

… (194 more rows and more columns in the original file)

… (1 more sheets in the original file: Assumptions)

## 3 Electrical drawings BCB-2607-201 to 220.pdf

[Open the file](output/3%20Electrical%20drawings%20BCB-2607-201%20to%20220.pdf) · PDF, 163 KB

```
--- page 1 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
INDEX, SYMBOLS AND GENERAL NOTES
DRAWING
BCB-2607-201
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
1 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
ELECTRICAL DRAWINGS FOR THE SWINGING AND CONTROL OF FOUR BELLS
Build the cabinet and wire the tower from these sheets. Read with BCB-2607-101 rev C (frame) and the Settings workbook.
Drawing
Title
BCB-2607-201
Index, symbols and general notes
BCB-2607-202
Supply and power distribution
BCB-2607-203
Drives and motors, Bells 1 and 2
BCB-2607-204
Drives and motors, Bells 3 and 4
BCB-2607-205
24 V DC distribution
BCB-2607-206
Brake circuits
BCB-2607-207
Emergency stop and hatch circuits
BCB-2607-208
Controller inputs, A1
BCB-2607-209
Controller inputs A2, analog A3 and A4
BCB-2607-210
Controller outputs
BCB-2607-211
Encoders, tilt sensors and belfry boxes
BCB-2607-212
Belfry layout, grounding and lightning
BCB-2607-213
Cabinet layout
BCB-2607-214
Terminal plan
BCB-2607-215
Cable schedule and conduit fill
BCB-2607-216
Field cable core list
BCB-2607-217
Cabinet wire list, 1 of 2
BCB-2607-218
Cabinet wire list, 2 of 2
BCB-2607-219
Parts list
BCB-2607-220
Settings and tests
SYMBOLS
Contact, normally open
Contact, normally closed
K
A1
A2
Coil of relay or contactor
Push button, normally open
Emergency stop button, normally closed, latching
Circuit breaker pole
  
Fuse in fused terminal
Terminal
Bond to PE bar in the cabinet
512
Wire and its number. One number = one electrical point, everywhere
GENERAL NOTES
1. Work to the National Electrical Code and NFPA 79. Cabinet to carry the marking on sheet 202.
2. Part numbers such as D-115 are from our standard parts list of 12 January 2026. N-01 to N-09 are not
on that list and are specified on sheet 219. BK-A and BK-B are Calloway kits for order 4471-B.
3. Terminals are written DEVICE:TERMINAL, for example SR2:13. Device tags are listed on sheet 219.
4. Device terminal names (drives, relays, controller) are by function. Where the maker’s marking differs,
the function shown governs.
5. A DL surge protector does not change a wire number. The field cable lands on the LINE side, the
cabinet wire on the EQUIPMENT side, under the same terminal number.
6. Cabinet wire: 600 V MTW or THHN, copper. Black 240 V, white neutral, green ground, blue 24 V, white
with blue stripe 0 V. Number both ends with printed sleeves.
7. Keep 240 V and motor wiring at least 4 in from 24 V wiring. Cross at right angles. Encoder and analog
wires in their own duct.
8. Field cables: motor, brake and thermostat cables in conduit C1 (2 in). Encoder, tilt, hatch, stop and
sounder cables in C2 (1-1/4 in). No other conduit exists and none may be cored.
9. Along the frame: clip cables to the steel every 18 in, clear of wheels, chains and the swing of every
bell. The belfry is wet from the southwest: cable entries from below, drip loops, NEMA 4X boxes.
10. Lock DS1 off, key switch S1 off and its key in your pocket, before anyone goes up. Bells are heavy
enough to move with the power off: chock any bell you work on.
11. Terminal torque to the maker’s label. Pull-test every ferrule.
12. Nothing here needs a decision in the tower. If something does not fit as drawn, stop and tell the
designer.
WIRE NUMBERS
Number
Circuit
1L1 to 6L2, 1N
240 V supply and distribution
n01 to n16
240 V and motor circuits of Bell n (n = 1 to 4)
n20 to n27
Brake, thermostat and release switch of Bell n
n31 to n44
Encoder and tilt sensor of Bell n
n51 to n56
Drive control of Bell n
500
0 V DC
501 to 520
24 V DC
601 to 635
Emergency stop and hatch circuits
701 to 731
Controller inputs
801 to 817
Controller outputs
911, 912
Parish clock
PE
Ground
HOW THE PARTS FIT TOGETHER
RINGING CHAMBER: CABINET CP1
BELFRY
LP-T
240 V, 50 A
MC-4
parish clock
sacristy
DS1, SPD1
disconnect, surge
K1, K2
both open
unless ringing
D1 to D4
drives, torque control,
chokes and resistors
SR1
emergency stop
SR2
hatch, master
KB1, KB2, BM1–4
brake coil supply
A1 to A4
controller
torque and timing
every 1 ms
A5, S1, S2, PB3
display, key, hand start
M1 to M4
gearmotor, torque limiter,
chain to wheel
BK1 to BK4
spring brakes
E1–E4, TS1–TS4
encoder on gudgeon;
tilt sensor, at rest only
HS1, ES2
hatch switch, stop button
C1
C1
safe torque off
release
torque
swing, through C2
stop and hatch loops, through C2 (hatch to SR2)

--- page 2 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
SUPPLY AND POWER DISTRIBUTION
DRAWING
BCB-2607-202
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
2 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
SUPPLY, MAIN DISCONNECT, MOTOR-POWER CONTACTORS, SURGE PROTECTION AND 24 V SUPPLY
PANEL LP-T
existing. 120/240 V 1 ph, 3 W + G
L1
L2
CB50
50 A 2P, B-502, new
N bar
ground
Fed from sacristy: 50 A 2P,
6 AWG, 118 ft. Fault current 3.1 kA
1L1
1L2
cable W-SU
3 x 6 AWG, 1 x 10
AWG green, in 1 in
EMT, 15 ft
CABINET CP1 (48 x 36 x 12, NEMA 12)
DS1
60 A 2P, B-600
door handle, padlock
1
3
2
4
PDB1
N-02
2L1
2L2
A
B
1
2
3
4
K1
K-065  65 A
coil: sheet 207
1
2
3
4
K2
K-065  65 A
coil: sheet 207
2L1
2L2
3L1
3L2
PDB2
N-02
4L1
4L2
4L1 to CB1–CB4, 12 AWG
4L2 to CB1–CB4, 12 AWG
sheets 203 and 204
K1 and K2 are in series. Either one alone cuts the supply to all four drives.
Both are open whenever no bell is ringing.
1N
TBP:N
PE
PE bar, bonded to
panel and door
2L1
2L2
CB5
15 A 2P D, B-152
5L1
5L2
14 AWG
PS1
W-024  24 V DC 10 A
L
N
PE
PE
+V
–V
501
500
sheet 205, 12 AWG blue
sheet 205, 12 AWG white/blue
2L1
2L2
CB6
20 A 2P D, B-202
6L1
6L2
12 AWG
SPD1
B-901  Type 2, 40 kA
L1
L2
N
G
1N
PE
R1
R2
512
721
24 V, sheet 208
to A1:I21, sheet 208 (closed = protector healthy)
SPD1 leads: keep under 12 in, straight, to the PE bar.
Load on LP-T
With chokes
No chokes
Four D-115 drives, rated input each, A
10.4
14.2
125 % of one + three more, A
44.2
60.4
24 V supply PS1, 125 % of 2.6 A
3.25
3.25
LOAD BY NEC 430.24, A
47.5
63.6
Supply breaker, A
50
50
Enough?
YES
NO
The DC link chokes LC1–LC4 are what keep the load inside 50 A. Do not leave them out.
Voltage drop on the sacristy feeder at 47.5 A: 5.5 V, 2.3 %. All 6 AWG lugs: 75 °C copper. Mark the cabinet 120/240 V, 1 ph, 60 Hz, 48 A, short-circuit rating 5 kA (3.1 kA available).

--- page 3 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
DRIVES AND MOTORS, BELLS 1 AND 2
DRAWING
BCB-2607-203
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
3 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
DRIVES, BRAKING RESISTORS AND MOTORS, BELLS 1 AND 2
BELL 1 TENOR
PDB2:A
PDB2:B
4L1
4L2
CB1
20 A 2P D, B-202
101
102
FL1
D-196
L in
N in
L out
N out
PE
103
104
12 AWG
D1
D-115  Norvane NV3-1P-1.5
L1
L2
PE
PE
STO-A
634
SR2:34, sheet 207
STO-B
635
SR2X:14, sheet 207
STO-C
500
0 V
RUN
153
A1:Q7, sheet 210
RST
811
A1:Q11, sheet 210
DI-C
500
0 V
+1
+2
+B
BR
105
106
LC1
D-190 choke
107
108
RB1
R-100, 100 Ω
thermostat T1–T2: sheet 208
U
111
1
V
112
2
W
113
3
4
PE
TBM
14 AWG
AI+
151
A3:AO1+, sheet 209
AI–
152
A3:AO1–, sheet 209
OK1
512
24 V, sheet 205
OK2
154
KD1:A1 and A2:I8, sheets 206, 209
W-M1   C-314, 71 ft, conduit C1
screen clamped all round at both ends (Z-010 clamp)
MD1
N-01, belfry
1
2
3
4
5
6
114
115
116
M1
1.5 HP 230 V
5.1 A 1750 rpm
T1+T7
T2+T8
T3+T9
ground lug in motor box
brake kit BK-B
coil 1.0 A: sheet 206
TL1 torque limiter
35.7 lb·ft at pinion
P1–P2: sheet 209
BELL 2 SECOND
PDB2:A
PDB2:B
4L1
4L2
CB2
20 A 2P D, B-202
201
202
FL2
D-196
L in
N in
L out
N out
PE
203
204
12 AWG
D2
D-115  Norvane NV3-1P-1.5
L1
L2
PE
PE
STO-A
634
SR2:34, sheet 207
STO-B
635
SR2X:14, sheet 207
STO-C
500
0 V
RUN
253
A1:Q8, sheet 210
RST
811
A1:Q11, sheet 210
DI-C
500
0 V
+1
+2
+B
BR
205
206
LC2
D-190 choke
207
208
RB2
R-100, 100 Ω
thermostat T1–T2: sheet 208
U
211
5
V
212
6
W
213
7
8
PE
TBM
14 AWG
AI+
251
A3:AO2+, sheet 209
AI–
252
A3:AO2–, sheet 209
OK1
512
24 V, sheet 205
OK2
254
KD2:A1 and A2:I9, sheets 206, 209
W-M2   C-314, 78 ft, conduit C1
screen clamped all round at both ends (Z-010 clamp)
MD2
N-01, belfry
1
2
3
4
5
6
214
215
216
M2
1.5 HP 230 V
5.1 A 1750 rpm
T1+T7
T2+T8
T3+T9
ground lug in motor box
brake kit BK-B
coil 1.0 A: sheet 206
TL2 torque limiter
35.7 lb·ft at pinion
P1–P2: sheet 209
NOTES
1. Motor cable is C-314 from drive to disconnect and from disconnect to motor. Keep the screen unbroken: clamp it all round at the back panel, in the disconnect and at the motor box. Use metal cable glands.
2. Motor leads for 230 V: T1 with T7, T2 with T8, T3 with T9. If T4, T5, T6 are brought out, join those three together and insulate.
3. MD disconnect sits within sight of its motor, on the cross-beam. Its early-break contact (13–14) opens before the main poles and stops the drive and sets the brake (sheet 209).
4. Fit the choke in place of the drive’s link bar (+1 to +2). Never run a drive with the link bar and no choke.
5. Drive terminal names are by function. If the maker’s marking differs, the function shown governs.
6. After switching off, wait five minutes and prove the DC link dead at +1 and BR before touching a drive.
7. Drive settings: sheet 220.

--- page 4 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
DRIVES AND MOTORS, BELLS 3 AND 4
DRAWING
BCB-2607-204
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
4 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
DRIVES, BRAKING RESISTORS AND MOTORS, BELLS 3 AND 4
BELL 3 THIRD
PDB2:A
PDB2:B
4L1
4L2
CB3
20 A 2P D, B-202
301
302
FL3
D-196
L in
N in
L out
N out
PE
303
304
12 AWG
D3
D-115  Norvane NV3-1P-1.5
L1
L2
PE
PE
STO-A
634
SR2:34, sheet 207
STO-B
635
SR2X:14, sheet 207
STO-C
500
0 V
RUN
353
A1:Q9, sheet 210
RST
811
A1:Q11, sheet 210
DI-C
500
0 V
+1
+2
+B
BR
305
306
LC3
D-190 choke
307
308
RB3
R-100, 100 Ω
thermostat T1–T2: sheet 208
U
311
9
V
312
10
W
313
11
12
PE
TBM
14 AWG
AI+
351
A3:AO3+, sheet 209
AI–
352
A3:AO3–, sheet 209
OK1
512
24 V, sheet 205
OK2
354
KD3:A1 and A2:I10, sheets 206, 209
W-M3   C-314, 74 ft, conduit C1
screen clamped all round at both ends (Z-010 clamp)
MD3
N-01, belfry
1
2
3
4
5
6
314
315
316
M3
1.5 HP 230 V
5.1 A 1750 rpm
T1+T7
T2+T8
T3+T9
ground lug in motor box
brake kit BK-A
coil 0.9 A: sheet 206
TL3 torque limiter
35.7 lb·ft at pinion
P1–P2: sheet 209
BELL 4 TREBLE
PDB2:A
PDB2:B
4L1
4L2
CB4
20 A 2P D, B-202
401
402
FL4
D-196
L in
N in
L out
N out
PE
403
404
12 AWG
D4
D-115  Norvane NV3-1P-1.5
L1
L2
PE
PE
STO-A
634
SR2:34, sheet 207
STO-B
635
SR2X:14, sheet 207
STO-C
500
0 V
RUN
453
A1:Q10, sheet 210
RST
811
A1:Q11, sheet 210
DI-C
500
0 V
+1
+2
+B
BR
405
406
LC4
D-190 choke
407
408
RB4
R-100, 100 Ω
thermostat T1–T2: sheet 208
U
411
13
V
412
14
W
413
15
16
PE
TBM
14 AWG
AI+
451
A3:AO4+, sheet 209
AI–
452
A3:AO4–, sheet 209
OK1
512
24 V, sheet 205
OK2
454
KD4:A1 and A2:I11, sheets 206, 209
W-M4   C-314, 66 ft, conduit C1
screen clamped all round at both ends (Z-010 clamp)
MD4
N-01, belfry
1
2
3
4
5
6
414
415
416
M4
1.5 HP 230 V
5.1 A 1750 rpm
T1+T7
T2+T8
T3+T9
ground lug in motor box
brake kit BK-A
coil 0.9 A: sheet 206
TL4 torque limiter
35.7 lb·ft at pinion
P1–P2: sheet 209
NOTES
1. Motor cable is C-314 from drive to disconnect and from disconnect to motor. Keep the screen unbroken: clamp it all round at the back panel, in the disconnect and at the motor box. Use metal cable glands.
2. Motor leads for 230 V: T1 with T7, T2 with T8, T3 with T9. If T4, T5, T6 are brought out, join those three together and insulate.
3. MD disconnect sits within sight of its motor, on the cross-beam. Its early-break contact (13–14) opens before the main poles and stops the drive and sets the brake (sheet 209).
4. Fit the choke in place of the drive’s link bar (+1 to +2). Never run a drive with the link bar and no choke.
5. Drive terminal names are by function. If the maker’s marking differs, the function shown governs.
6. After switching off, wait five minutes and prove the DC link dead at +1 and BR before touching a drive.
7. Drive settings: sheet 220.

--- page 5 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
24 V DC DISTRIBUTION
DRAWING
BCB-2607-205
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
5 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
24 V DC DISTRIBUTION
PS1
W-024
24 V DC 10 A
+V
–V
501
12 AWG blue
F1  2 A
511
A1, A2, A3, A4: L+
Controller and its three modules
F2  2 A
512
S1:13, S1:23, S2:C, PB3:13, SR1:33, SR2X:23, K1:5, K2:5, SPD1:R1, RB1:T1, D1–D4:OK1
Input feed inside the cabinet (sheet 208)
F3  2 A
513
A1:Q+
Controller outputs (sheet 210)
F4  2 A
514
SR1:A1, SR2:A1, SR2X:A1, SR2X:13, SR2:33, KA1:11
Safety relays and contactor coils (sheet 207)
F5  1 A
515
A5:24V
Operator panel
F6  6 A
516
KB1:1
Brake coils, through KB1 and KB2 (sheet 206)
F7  1 A
517
KA3:11, DL13–DL43:1 and 3, DL53:3, DL54:1
Feed to contacts in the belfry (sheets 208, 209)
F8  1 A
518
DL55:1, DL55:3
Feed to parish clock contacts (sheet 208)
F31  0.5 A
131
DL12:1, TBF:1
Encoder E1, tilt sensor TS1 (sheet 211)
F32  0.5 A
231
DL22:1, TBF:4
Encoder E2, tilt sensor TS2
F33  0.5 A
331
DL32:1, TBF:7
Encoder E3, tilt sensor TS3
F34  0.5 A
431
DL42:1, TBF:10
Encoder E4, tilt sensor TS4
fused terminals, Z-001, 5 x 20 mm time-delay
500
12 AWG
TB0   0 V BAR, wire 500
PE
The only point where 0 V is joined to ground.
16 AWG   A1, A2, A3, A4: M
18 AWG   A5:0V, A4:AI1– to AI4–
16 AWG   SR1, SR2, SR2X, K1, K2, KB1, KB2, KA1, KA2, KA3: A2
16 AWG   D1–D4: STO-C and DI-C, KD1–KD4: A2
14 AWG   BM1–BM4: 0V and IN–
18 AWG   DL11–DL42: commons (terminals 2, 4), DL53:2, DL54:4
18 AWG   PB1, PB2, PB3: X2
24 V load
A
Brake coils, 2 x 1.0 A + 2 x 0.9 A
3.8
Controller A1 to A4
1.2
Operator panel A5
0.6
Safety relays
0.3
Contactor coils K1, K2, KB1, KB2
0.9
Encoders and tilt sensors
0.4
Relays, lamps, sounder
0.5
TOTAL (PS1 gives 10 A)
7.7
Wire colors, NFPA 79: black = 240 V; white = neutral; green = ground; blue = 24 V DC; white with blue stripe = 0 V DC. 24
V currents other than the brake coils and tilt sensors are assumed values (statement, assumption 9).

--- page 6 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
BRAKE CIRCUITS
DRAWING
BCB-2607-206
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
6 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
BRAKE CIRCUITS
F6:out
516
KB1
1
2
519
KB2
1
2
520
Wire 520 is the brake bus. Also to A2:I13, so the controller knows it is live
KB1 and KB2 (K-018, coils on sheet 207) are in series. Either one opening takes
power off all four brake coils, and all four brakes set by their own springs in about
25 ms.
BELL 1
F21  2 A
120
BM1
K-110 brake module
+24
0V
IN+
IN–
500
500
0 V
0 V
A1:Q3
155
KD1
11
14
156
D1:OK2
154
KD1
A1
A2
500
0 V      (also to A2:I8)
OUT+
OUT–
121
122
DL61
B-902
1
2
W-B1   C-182, 71 ft, conduit C1
JB1
1
2
121
122
BK1
BK-B, 1.0 A
spring sets, coil releases
BELL 2
F22  2 A
220
BM2
K-110 brake module
+24
0V
IN+
IN–
500
500
0 V
0 V
A1:Q4
255
KD2
11
14
256
D2:OK2
254
KD2
A1
A2
500
0 V      (also to A2:I9)
OUT+
OUT–
221
222
DL61
B-902
3
4
W-B2   C-182, 78 ft, conduit C1
JB2
1
2
221
222
BK2
BK-B, 1.0 A
spring sets, coil releases
BELL 3
F23  2 A
320
BM3
K-110 brake module
+24
0V
IN+
IN–
500
500
0 V
0 V
A1:Q5
355
KD3
11
14
356
D3:OK2
354
KD3
A1
A2
500
0 V      (also to A2:I10)
OUT+
OUT–
321
322
DL62
B-902
1
2
W-B3   C-182, 74 ft, conduit C1
JB3
1
2
321
322
BK3
BK-A, 0.9 A
spring sets, coil releases
BELL 4
F24  2 A
420
BM4
K-110 brake module
+24
0V
IN+
IN–
500
500
0 V
0 V
A1:Q6
455
KD4
11
14
456
D4:OK2
454
KD4
A1
A2
500
0 V      (also to A2:I11)
OUT+
OUT–
421
422
DL62
B-902
3
4
W-B4   C-182, 66 ft, conduit C1
JB4
1
2
421
422
BK4
BK-A, 0.9 A
spring sets, coil releases
NOTES
1. The brake can be off only if the safety relays are set (KB1, KB2), the drive is healthy (KD) and the controller asks for it. Lose any one and the spring sets the brake.
2. BM modules switch on the DC side, so the kits set in 25 ms. Do not wire the kits to an AC-side rectifier: that takes 140 to 160 ms.
3. DL61 and DL62 are connected across the coil pair to carry surge current to ground. They do not carry coil current.
4. Brake kits are field-fitted on the fan end of each motor. BK-B on M1 and M2, BK-A on M3 and M4. Do not mix them up: they look alike. Check the kit plate.
5. Release switches of the kits: sheet 209.

--- page 7 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
EMERGENCY STOP AND HATCH CIRCUITS
DRAWING
BCB-2607-207
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
7 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
EMERGENCY STOP AND HATCH CIRCUITS
SR1  EMERGENCY STOP
S-010
S11
S12
601
ES1
12
11
602
DL52
1
2
ES2
11
12
602
603
603
S21
S22
604
22
21
605
DL52
3
4
21
22
605
606
606
ringing chamber
belfry, by hatch
W-ES  C-188, 55 ft, conduit C2
S33
S34
607
13
14
PB1 EMERGENCY STOP RESET
608
A1
514
F4
A2
500
0 V
33
34
512
701
A1:I17  stop buttons healthy
13–14, 23–24:
in SR2 channels below
SR2  HATCH AND MASTER
S-010
S11
S12
611
SR1
14
13
612
DL51
1
2
HS1
11
12
612
613
613
S21
S22
614
SR1
24
23
615
DL51
3
4
21
22
615
616
616
hatch switch S-040: N.C., closed while hatch is shut
W-HS  C-188, 49 ft, conduit C2, through JB0
S33
S34
621
13
14
PB2 BELFRY RESET
622
KA2
11
14
623
K1
21
22
624
K2
21
22
625
KB1
21
22
626
KB2
21
22
627
mirror contacts: SR2 cannot be reset if any contactor has stuck shut
A1
514
F4
A2
500
0 V
WHAT SR2 CONTROLS
514
500
KA1
11
14
631
SR2
13
14
632
K1
A1
A2
KB1
A1
A2
SR2
23
24
633
K2
A1
A2
KB2
A1
A2
SR2
33
34
634
D1–D4 STO-A
SR2X
13
14
635
D1–D4 STO-B
SR2X
A1
A2
SR2X (S-020) follows SR2 through its link cable
512
SR2X
23
24
702
A1:I18  safety relays set
HOW THE TWO CHAINS WORK
EITHER BUTTON PRESSED: SR1 drops. Its contacts are in both channels of SR2, so SR2 drops too.
HATCH OPENED: SR2 drops. SR1 stays set.
WHEN SR2 DROPS, all at once and by wiring alone: both safe-torque-off channels of all four drives open; K1 and K2 take 240 V off the drives;
KB1 and KB2 take 24 V off the brake coils, and every spring brake sets.
TO RESET AFTER A BUTTON: twist the button out, press PB1, then PB2.
TO RESET AFTER THE HATCH: the last person down presses BELFRY CLEAR (PB4, at the hatch) and shuts the hatch within 60 s. That closes
KA2. Then press PB2 at the cabinet. Nobody can reset with a person left above unless that person pressed the button.
AFTER A POWER CUT both relays are down. Press PB1, then PB2. The controller remembers through the cut whether the belfry was cleared.
The hatch padlock key and the key of switch S1 are on one welded ring (N-06). S1 gives up its key only at OFF, so nobody can be above with
S1 at CLOCK.
No reset starts a bell. The bells wait for the next call from the clock.
SR1 and SR2 have monitored manual reset: the button must be pressed and let go. Both channels must open and close together or the relay stays off. Test both buttons and the hatch
switch monthly; the operator panel asks for it.

--- page 8 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
CONTROLLER INPUTS, A1
DRAWING
BCB-2607-208
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
8 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
CONTROLLER INPUTS, A1  (P-024, Orrin C24: 24 inputs, first eight are the high-speed counters)
A1   INPUTS
M: 0 V (500)    L+: 511
I0
I1
I2
I3
I4
I5
I6
I7
I8
I9
I10
I11
I12
I13
I14
I15
I16
I17
I18
I19
I20
I21
I22
I23
Bell 1 encoder A
133
DL11:1   encoder E1, sheet 211
Bell 1 encoder B
134
DL11:3   encoder E1, sheet 211
Bell 2 encoder A
233
DL21:1   encoder E2, sheet 211
Bell 2 encoder B
234
DL21:3   encoder E2, sheet 211
Bell 3 encoder A
333
DL31:1   encoder E3, sheet 211
Bell 3 encoder B
334
DL31:3   encoder E3, sheet 211
Bell 4 encoder A
433
DL41:1   encoder E4, sheet 211
Bell 4 encoder B
434
DL41:3   encoder E4, sheet 211
512
from F2
S1
13
14
711
Key at CLOCK
S1 key switch O-101: left = OFF (key comes out), middle = CLOCK, right = HAND
S1
23
24
712
Key at HAND
518 from F8
MC-4
parish clock output 1, closed while ringing is due. Cable W-CK, sacristy
DL55:2
911
911
Clock: full peal
parish clock output 2, closed while ringing is due. Cable W-CK, sacristy
DL55:4
912
912
Clock: weekday bell
S2
C
1
713
Select Bell 1
S2 bell selector O-120, common S2:C
C
2
714
Select Bell 2
C
3
715
Select Bell 3
C
4
716
Select Bell 4
13
14
PB3
717
Hand: start
PB3 green, O-130. Starts the selected bell. Turn S1 to OFF to stop it
SR1
33
34
701
Stop buttons healthy
sheet 207
SR2X
23
24
702
Safety relays set
sheet 207
K1
5
6
719
K1 closed
third pole. Controller checks that it opens after every ring
K2
5
6
720
K2 closed
SPD1
R1
R2
721
Surge protector healthy
RB1
T1
T2
724 RB2
T1
T2
725 RB3
T1
T2
726 RB4
T1
T2
722
722
Resistors not overheated
517, F7
13
14
PB4 BELFRY CLEAR, blue O-110, on box JB0 beside the hatch. Cable W-SB, through DL53
723
Belfry clear pressed
NOTES
1. Inputs are 24 V = on. All share the controller’s 0 V.
2. I0 to I7 must stay on these terminals: only they reach the
high-speed counters.
3. Encoder wires are the single 18 AWG wires from DL11, DL21,
DL31 and DL41. Keep them in their own duct.
4. A call from the clock counts only when its contact closes. If the
contact is already closed when power returns, when a stop is
reset or when the key is turned to CLOCK, the bells wait for the
next call.
5. In HAND the clock is ignored. At OFF nothing can start, and a
ringing bell is stopped by its motor.

--- page 9 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
CONTROLLER INPUTS A2, ANALOG A3 AND A4
DRAWING
BCB-2607-209
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
9 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
CONTROLLER INPUTS, A2 (P-032), AND ANALOG MODULES, A3 (P-030) AND A4 (P-031)
A2   INPUTS
M: 0 V (500)    L+: 511
I0
I1
I2
I3
I4
I5
I6
I7
I8
I9
I10
I11
I12
I13
I14
I15
517 from F7
MD1
13
14
127
M1 thermostat
P1
P2
DL13:1
DL13:2
124
124
517
Bell 1: motor cool, MD1 on
BK1 release switch
1
2
DL13:3
DL13:4
126
126
517
Bell 1: brake released
154
D1:OK2, also KD1:A1 (sheets 203, 204, 206)
Bell 1: drive healthy
MD2
13
14
227
M2 thermostat
P1
P2
DL23:1
DL23:2
224
224
517
Bell 2: motor cool, MD2 on
BK2 release switch
1
2
DL23:3
DL23:4
226
226
517
Bell 2: brake released
254
D2:OK2, also KD2:A1 (sheets 203, 204, 206)
Bell 2: drive healthy
MD3
13
14
327
M3 thermostat
P1
P2
DL33:1
DL33:2
324
324
517
Bell 3: motor cool, MD3 on
BK3 release switch
1
2
DL33:3
DL33:4
326
326
517
Bell 3: brake released
354
D3:OK2, also KD3:A1 (sheets 203, 204, 206)
Bell 3: drive healthy
MD4
13
14
427
M4 thermostat
P1
P2
DL43:1
DL43:2
424
424
517
Bell 4: motor cool, MD4 on
BK4 release switch
1
2
DL43:3
DL43:4
426
426
517
Bell 4: brake released
454
D4:OK2, also KD4:A1 (sheets 203, 204, 206)
Bell 4: drive healthy
517
DL54:1
HS1 auxiliary
1
2
DL54:2
731
731
Hatch shut
520
brake bus, after KB2 (sheet 206)
Brake bus live
spare
spare
belfry: cables W-L1 to W-L4 (C-188, conduit C1)
A3
P-030  4 analog outputs
±10 V = ±100 % motor torque
AO1+
AO1–
151
152
D1:AI+
D1:AI–
Bell 1 torque
AO2+
AO2–
251
252
D2:AI+
D2:AI–
Bell 2 torque
AO3+
AO3–
351
352
D3:AI+
D3:AI–
Bell 3 torque
AO4+
AO4–
451
452
D4:AI+
D4:AI–
Bell 4 torque
twist each pair
A4
P-031  4 analog inputs
4–20 mA = –90° to +90°
AI1+
AI1–
142
500
DL12:3   TS1
A4:M, 0 V bar
AI2+
AI2–
242
500
DL22:3   TS2
A4:M, 0 V bar
AI3+
AI3–
342
500
DL32:3   TS3
A4:M, 0 V bar
AI4+
AI4–
442
500
DL42:3   TS4
A4:M, 0 V bar
L+ 511    M 500
Every loop is made so that a broken wire reads as a fault: motor, disconnect, release switch, hatch and drive contacts are all closed when healthy.
The tilt sensors are read only with the bell at rest (statement, section 4). 12 mA is the hanging position. Set each one: with the bell hanging free and its brake released, join TBF zero-set terminal
(wire n44) to n31 for 3 s, then remove the link.

--- page 10 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
CONTROLLER OUTPUTS
DRAWING
BCB-2607-210
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
10 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
CONTROLLER OUTPUTS, A1  (24 V transistor outputs)
A1   OUTPUTS
Q+: 513 from F3     M: 500
500   0 V
Q0
Motor power wanted
801
KA1
A1
A2
K1, K2, KB1, KB2 may close (sheet 207). On only from the 10 s warning until 10 s after the last brake sets
Q1
Belfry proved clear
802
KA2
A1
A2
lets PB2 reset SR2 (sheet 207)
Q2
Belfry warning
803
KA3
A1
A2
sounder and beacon, below
Q3
Bell 1: release brake
155
KD1:11, sheet 206
through the drive-healthy relay to the brake module
Q7
Bell 1: run drive
153
D1:RUN – D1:DI-C
sheets 203, 204
Q4
Bell 2: release brake
255
KD2:11, sheet 206
through the drive-healthy relay to the brake module
Q8
Bell 2: run drive
253
D2:RUN – D2:DI-C
sheets 203, 204
Q5
Bell 3: release brake
355
KD3:11, sheet 206
through the drive-healthy relay to the brake module
Q9
Bell 3: run drive
353
D3:RUN – D3:DI-C
sheets 203, 204
Q6
Bell 4: release brake
455
KD4:11, sheet 206
through the drive-healthy relay to the brake module
Q10
Bell 4: run drive
453
D4:RUN – D4:DI-C
sheets 203, 204
Q11
Reset drives
811
D1–D4:RST – DI-C
sheets 203, 204
Q12
Lamp: hand start ready
812
L
X1
X2
PB3 green
Q13
Lamp: press PB1
813
L
X1
X2
PB1 blue
Q14
Lamp: press PB2
814
L
X1
X2
PB2 blue
Q15
Lamp: belfry clear taken
815
L
X1
X2
PB4 blue, belfry
through DL54:3 and 4, cable W-AX, JB0:11 and 12
517, F7
KA3
11
14
817
DL53:1
817
BZ1  S-050
500
DL53:2, 0 V
belfry sounder and amber beacon, on JB0. Cable W-SB
A5 operator panel (P-040): 24 V from 515, 0 V to 500, one Ethernet patch cord to A1. The cord stays inside the cabinet, so it needs no surge protector and no switch.
If the controller stops, all outputs go off: KA1 drops, K1, K2, KB1 and KB2 open, and the brakes set.

--- page 11 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
ENCODERS, TILT SENSORS AND BELFRY BOXES
DRAWING
BCB-2607-211
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
11 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
ENCODERS, TILT SENSORS AND BELFRY BOXES
One bell shown. All four are the same: for Bell 1, 2, 3 or 4 read n as 1, 2, 3 or 4. The table below gives the real numbers.
CABINET CP1
DLn2 (A), TBF
DLn1
F3n
n31
n2:1
0 V bar
500
n2:2
A1 counter A
n33
n1:1
0 V bar
500
n1:2
A1 counter B
n34
n1:3
0 V bar
500
n1:4
TBF, DLn2 (B)
F3n
n31
TBF
A4:AIn+
n42
n2:3
0 V bar
500
n2:4
parked
n44
TBF
W-En   C-224, 3 pairs, each screened. 68 to 80 ft, conduit C2
PE
W-Tn   C-188, 4 core, screened. 68 to 80 ft, conduit C2
PE
screens clamped at the cabinet end only cut back and taped at JBn
JBn
X-010, NEMA 4X
8
9
10
11
12
13
14
15
16
17
En
E-101 encoder
1024 pulses a turn
= 4,096 counts
+V
0V
A
A common
B
B common
TSn
TLS-90
1 brown
2 white
3 blue
4 black
on the Ø25 stub at the end of the gudgeon
bracket BR-9. Pin 5 (shield) not connected
ENCODER: slide on the 25 mm stub, clamp, fix the tether arm to the
bearing bracket so that only the bore turns. Index pulse (Z) is not
used: insulate that lead.
Check: push the bell by hand toward north (Bells 1, 3) or east (Bells
2, 4). The panel must show a positive angle. If not, change over n33
and n34 at JBn.
TILT SENSOR: the arrow vertical with the bell hanging. The sensor
swings with the bell, so leave its lead in a free loop of 8 in radius at
the gudgeon, with both ends clamped. Use the molded flex lead
N-07.
Zero: see sheet 209.
JBn terminals 1 to 7: brake coil and motor loop
No.
Wire
From
To
1
n21
W-Bn core 1
brake coil +
2
n22
W-Bn core 2
brake coil –
3
517
W-Ln core 1
MDn:13
4
n27
MDn:14
motor P1
5
n24
W-Ln core 2
motor P2
6
517
W-Ln core 3
release switch 1
7
n26
W-Ln core 4
release switch 2
Bell
24 V
at
A
to
B
to
Tilt
to
Zero set
at
Protectors
Box
Bell 1 Tenor
131
TBF:1, 2
133
A1:I0
134
A1:I1
142
A4:AI1+
144
TBF:3
DL11, DL12
JB1
Bell 2 Second
231
TBF:4, 5
233
A1:I2
234
A1:I3
242
A4:AI2+
244
TBF:6
DL21, DL22
JB2
Bell 3 Third
331
TBF:7, 8
333
A1:I4
334
A1:I5
342
A4:AI3+
344
TBF:9
DL31, DL32
JB3
Bell 4 Treble
431
TBF:10, 11
433
A1:I6
434
A1:I7
442
A4:AI4+
444
TBF:12
DL41, DL42
JB4
JB0 (at the top of conduits C1 and C2, beside the hatch)
No.
Wire
Cable core
To
1
612
W-HS 1
HS1:11
2
613
W-HS 2
HS1:12
3
615
W-HS 3
HS1:21
4
616
W-HS 4
HS1:22
5
817
W-SB 1
BZ1:+
6
500
W-SB 2
BZ1:–
No.
Wire
Cable core
To
7
517
W-SB 3
PB4:13
8
723
W-SB 4
PB4:14
9
517
W-AX 1
HS1 aux 1
10
731
W-AX 2
HS1 aux 2
11
815
W-AX 3
PB4:X1
12
500
W-AX 4
PB4:X2
ES2 is wired direct to cable W-ES without passing through JB0. Mount PB4 in the cover of JB0 and BZ1 on its side. PB4 must be within reach of someone standing on the ladder with the hatch open. JB1 to JB4 go on the frame
beside each gudgeon stub, each with 17 terminals.

--- page 12 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
BELFRY LAYOUT, GROUNDING AND LIGHTNING
DRAWING
BCB-2607-212
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
12 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
BELFRY LAYOUT, GROUNDING AND LIGHTNING PROTECTION
WEST WALL
EAST WALL
PLAN AT FRAME LEVEL, after BCB-2607-101 rev C. Not to scale.
N
BELL 1  Tenor
BELL 2  Second
BELL 3  Third
BELL 4  Treble
HATCH
bell
E1
JB1
M1
MD1
bell
E2
JB2
M2
MD2
bell
E3
JB3
M3
MD3
bell
E4
JB4
M4
MD4
JB0
C1 C2
ES2
HS1
E encoder on gudgeon stub, JB junction box, MD motor disconnect on the cross-beam by its motor, ES2 emergency stop, HS1 hatch switch on the hatch frame
(magnet on the lid), JB0 with sounder BZ1 and button PB4. Thick bar: bell wheel. Bells 1 and 3 swing north-south, Bells 2 and 4 east-west.
MOUNTING HEIGHTS
MD1 to MD4: handle no more than 6 ft 7 in above the frame walkway, in sight of the motor. ES2: 4 ft above the belfry floor, reachable from the ladder. Nothing
within 4 in of any bell at 82° or of a chain.
GROUNDING
BELL FRAME, steel
bonded to the lightning down-conductor
with No. 2 Cu at the north-west corner (existing)
C1
C2
bonding bushing on each conduit,
6 AWG Cu to frame
both conduits are steel EMT, 46 ft, 14 in apart.
They carry surge current on the outside
and screen the cables inside.
bonding bushing on each conduit,
6 AWG Cu to PE bar
PE BAR IN CABINET CP1  (N-05)
0 V bar TB0 (one
point)
DIN rails: all DL
protectors
SPD1 ground
drives, filters,
motor cable
screens
signal cable
screens
cabinet door and
panel
10 AWG green to LP-T,
then sacristy service ground
LIGHTNING AND SURGES: WHAT IS FITTED
1. SPD1 on the 240 V supply at the cabinet. Its contact tells the controller when it is spent.
2. A DL-24 protector on every 24 V pair that leaves the cabinet, to the belfry and to the parish clock: 19 in all.
3. K1 and K2 disconnect all four drives from the supply except while a bell is ringing.
4. The frame and the service ground are far apart, so a strike lifts one against the other. Both conduits and the cable screens tie the frame to the cabinet, so the difference appears
across steel and not across electronics.
5. Motor cable screens are bonded at both ends. Signal screens are bonded at the cabinet only, so no stray current runs in them.
6. JOINT AT GRADE. The down-conductor must be bonded to the sacristy service ground with 6 AWG copper or larger (NEC 250.106). TEST before the cabinet is energized: less than 1
ohm between the LP-T ground bar and the bell frame, measured with conduit bonds lifted. If it is higher, run 6 AWG copper from the foot of the down-conductor to the service ground.
The wire and clamps are on the parts list (N-09).
7. No protection survives every direct strike. After one, test SPD1 and the DL modules before ringing.

--- page 13 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
CABINET LAYOUT
DRAWING
BCB-2607-213
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
13 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
CABINET LAYOUT   CP1, X-482, 48 x 36 x 12 in, NEMA 12
BACK PANEL, 45 x 33 in (scale about 1 : 5.7 on an 11 x 17 print)
RB1
R-100
D1
D-115
FL1
D-196
LC1
D-190
RB2
R-100
D2
D-115
FL2
D-196
LC2
D-190
RB3
R-100
D3
D-115
FL3
D-196
LC3
D-190
RB4
R-100
D4
D-115
FL4
D-196
LC4
D-190
DS1
B-600
PDB1
N-02
K1
K-065
K2
K-065
PDB2
N-02
CB1
CB2
CB3
CB4
CB5
CB6
SPD1
B-901
PS1
W-024
RAIL 1
A1
P-024
A2
P-032
A3
P-030
A4
P-031
SR1
SR2 SR2X
KB1
KB2
KA1–3
KD1–4
BM1–4
K-110
RAIL 2
DL11–DL43, DL51–DL55, DL61, DL62
19 x B-902
TBF
12
F1–F34
16 fused
TB0
0 V
TBC
PE bar
TBP
TBM
16
RAIL 3
Signal cables (conduit C2 and the clock) enter at the top left and run down the left duct. Motor, brake and thermostat cables (C1) enter at
the top right and run down the right duct. Supply enters at the bottom left. Screens are clamped to the bare panel where each cable enters.
DOOR, 48 x 36 in
A5 OPERATOR PANEL
P-040, center 4 ft 6 in above floor
S1  OFF – CLOCK – HAND
key, O-101
S2  BELL 1 2 3 4
O-120
PB3  START BELL
green, O-130
PB1  EMERGENCY STOP RESET
blue, O-110
PB2  BELFRY RESET
blue, O-110
DS1
handle
ST. ALDHELM’S BELLS
WARNING: drives hold a charge for 5 minutes after switching off
WALL, south side of ringing chamber
clear space 40 x 50 in
CP1
ES1
Bottom of cabinet 18 in above the floor. ES1 (S-030) on the wall at the right,
center about 46 in above the floor. Keep the floor clear for 36 in in front.
WHAT THE PANEL A5 SHOWS
• Each bell: swing left and right in degrees, strokes per minute, set angle, state.
• What is ringing, what called it, time left.
• Any fault, in words, with the bell and the time. Last 200 kept.
• Pages for hand ringing, sensor check and monthly test.
Device outlines are space allowances, not maker’s dimensions: our parts list gives none. Each drive has about 4 in
clear above and 3-1/2 in below; keep that air space open.

--- page 14 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
TERMINAL PLAN
DRAWING
BCB-2607-214
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
14 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
TERMINAL PLAN, CABINET
TBM  motor cables (Z-001)
No.
Wire
Cabinet
Field
1
111
D1:U
W-M1 core 1
2
112
D1:V
W-M1 core 2
3
113
D1:W
W-M1 core 3
4
PE
PE bar
W-M1 grounds
5
211
D2:U
W-M2 core 1
6
212
D2:V
W-M2 core 2
7
213
D2:W
W-M2 core 3
8
PE
PE bar
W-M2 grounds
9
311
D3:U
W-M3 core 1
10
312
D3:V
W-M3 core 2
11
313
D3:W
W-M3 core 3
12
PE
PE bar
W-M3 grounds
13
411
D4:U
W-M4 core 1
14
412
D4:V
W-M4 core 2
15
413
D4:W
W-M4 core 3
16
PE
PE bar
W-M4 grounds
TBF  sensor supplies (Z-001)
No.
Wire
Cabinet
Field
1
131
DL12:1, F31
W-E1 pair 1
2
131
jumper
W-T1 core 1
3
144
parked
W-T1 core 4
4
231
DL22:1, F32
W-E2 pair 1
5
231
jumper
W-T2 core 1
6
244
parked
W-T2 core 4
7
331
DL32:1, F33
W-E3 pair 1
8
331
jumper
W-T3 core 1
9
344
parked
W-T3 core 4
10
431
DL42:1, F34
W-E4 pair 1
11
431
jumper
W-T4 core 1
12
444
parked
W-T4 core 4
TBP and TBC
No.
Wire
Use
TBP:N
1N
neutral, LP-T to SPD1
TBC:1–4
–
spare clock cores 5 to 8
DL  surge protectors (B-902), each with two pairs: terminals 1–2 and 3–4
Tag
1
2
3
4
Use
Field cable
DL11
133
500
134
500
Bell 1: encoder A, B
W-E1
DL12
131
500
142
500
Bell 1: sensor supply, tilt signal
W-E1, W-T1
DL13
517
124
517
126
Bell 1: motor loop, brake switch
W-L1
DL21
233
500
234
500
Bell 2: encoder A, B
W-E2
DL22
231
500
242
500
Bell 2: sensor supply, tilt signal
W-E2, W-T2
DL23
517
224
517
226
Bell 2: motor loop, brake switch
W-L2
DL31
333
500
334
500
Bell 3: encoder A, B
W-E3
DL32
331
500
342
500
Bell 3: sensor supply, tilt signal
W-E3, W-T3
DL33
517
324
517
326
Bell 3: motor loop, brake switch
W-L3
DL41
433
500
434
500
Bell 4: encoder A, B
W-E4
DL42
431
500
442
500
Bell 4: sensor supply, tilt signal
W-E4, W-T4
DL43
517
424
517
426
Bell 4: motor loop, brake switch
W-L4
DL51
612
613
615
616
hatch switch
W-HS
DL52
602
603
605
606
belfry stop ES2
W-ES
DL53
817
500
517
723
sounder, belfry-clear button
W-SB
DL54
517
731
815
500
hatch auxiliary, lamp
W-AX
DL55
518
911
518
912
parish clock
W-CK
DL61
121
122
221
222
brake coils 1, 2
W-B1, W-B2
DL62
321
322
421
422
brake coils 3, 4
W-B3, W-B4
Field cores land on the LINE side and cabinet wires on the EQUIPMENT side of the same terminal number. DL12, 22, 32, 42
(terminals 1–2), DL61 and DL62 are connected across the pair: they carry no load current. All DL modules ground through the
rail.
FUSED TERMINALS (Z-001)
Tag
Fuse
Out
Feeds
F1
2 A
511
controller
F2
2 A
512
cabinet inputs
F3
2 A
513
outputs
F4
2 A
514
safety relays
F5
1 A
515
operator panel
F6
6 A
516
brake bus
F7
1 A
517
belfry contacts
F8
1 A
518
parish clock
F21
2 A
120
brake module BM1
F22
2 A
220
brake module BM2
F23
2 A
320
brake module BM3
F24
2 A
420
brake module BM4
F31
0.5 A
131
sensors, Bell 1
F32
0.5 A
231
sensors, Bell 2
F33
0.5 A
331
sensors, Bell 3
F34
0.5 A
431
sensors, Bell 4
F1 to F8 and F31 to F34 are fed from 501. F21 to F24 are fed from 520.
Jumper bars, two groups.
TB0  0 V bar, wire 500
No.
To
1
PS1:–V
2
PE bar (the only ground bond)
3
chain starting at A1:M
4
chain starting at A5:0V
5
chain starting at SR1:A2
6
chain starting at D1:STO-C
7
chain starting at BM1:0V
8
chain starting at DL11:2
9
chain starting at PB1:X2

--- page 15 of 20 ---
BUFFALO CREEK BELL & CLOCK CO.
Greensboro, North Carolina
JOB 2607
ST. ALDHELM’S EPISCOPAL CHURCH – CONTROLS FOR FOUR BELLS
CABLE SCHEDULE AND CONDUIT FILL
DRAWING
BCB-2607-215
REV
A
DRAWN
CHECKED
DATE
17 Feb 2026
SHEET
15 of 20
REV A  17 Feb 2026  for vestry approval; build when approved
CABLE SCHEDULE AND CONDUIT FILL
Cable
Part
Type
O.D. in
Carries
From
To
Route
Run ft
Cut ft
W-M1
C-314
3 x 14 AWG + 3 grounds, foil and braid, 600 V
0.56
motor 1
CP1
MD1
C1
71
81
W-M2
C-314
3 x 14 AWG + 3 grounds, foil and braid, 600 V
0.56
motor 2
CP1
MD2
C1
78
88
W-M3
C-314
3 x 14 AWG + 3 grounds, foil and braid, 600 V
0.56
motor 3
CP1
MD3
C1
74
84
W-M4
C-314
3 x 14 AWG + 3 grounds, foil and braid, 600 V
0.56
motor 4
CP1
MD4
C1
66
76
W-B1
C-182
18 AWG 1 pair, shielded, 600 V
0.20
brake coil 1
CP1
JB1
C1
71
81
W-B2
C-182
18 AWG 1 pair, shielded, 600 V
0.20
brake coil 2
CP1
JB2
C1
78
88
W-B3
C-182
18 AWG 1 pair, shielded, 600 V
0.20
brake coil 3
CP1
JB3
C1
74
84
W-B4
C-182
18 AWG 1 pair, shielded, 600 V
0.20
brake coil 4
CP1
JB4
C1
66
76
W-L1
C-188
18 AWG 4 core, shielded, 300 V
0.24
thermostat, disconnect contact, release switch 1
CP1
JB1
C1
71
81
W-L2
C-188
18 AWG 4 core, shielded, 300 V
0.24
thermostat, disconnect contact, release switch 2
CP1
JB2
C1
78
88
W-L3
C-188
18 AWG 4 core, shielded, 300 V
0.24
thermostat, disconnect contact, release switch 3
CP1
JB3
C1
74
84
W-L4
C-188
18 AWG 4 core, shielded, 300 V
0.24
thermostat, disconnect contact, release switch 4
CP1
JB4
C1
66
76
W-E1
C-224
22 AWG 3 pair, each shielded, 300 V
0.26
encoder 1
CP1
JB1
C2
80
90
W-E2
C-224
22 AWG 3 pair, each shielded, 300 V
0.26
encoder 2
CP1
JB2
C2
80
90
W-E3
C-224
22 AWG 3 pair, each shielded, 300 V
0.26
encoder 3
CP1
JB3
C2
80
90
W-E4
C-224
22 AWG 3 pair, each shielded, 300 V
0.26
encoder 4
CP1
JB4
C2
80
90
W-T1
C-188
18 AWG 4 core, shielded, 300 V
0.24
tilt sensor 1
CP1
JB1
C2
80
90
W-T2
C-188
18 AWG 4 core, shielded, 300 V
0.24
tilt sensor 2
CP1
JB2
C2
80
90
W-T3
C-188
18 AWG 4 core, shielded, 300 V
0.24
tilt sensor 3
CP1
JB3
C2
80
90
W-T4
C-188
18 AWG 4 core, shielded, 300 V
0.24
tilt sensor 4
CP1
JB4
C2
80
90
W-HS
C-188
18 AWG 4 core, shielded, 300 V
0.24
hatch switch
CP1
JB0
C2
49
59
W-ES
C-188
18 AWG 4 core, shielded, 300 V
0.24
belfry emergency stop
CP1
ES2
C2
55
65
W-SB
C-188
18 AWG 4 core, shielded, 300 V
0.24

… (the rest is in the original file)
```
