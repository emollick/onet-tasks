# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 40-1187\_CHANGE\_RECORD\_082026.pdf

[Open the file](output/40-1187_CHANGE_RECORD_082026.pdf) · PDF, 14 KB

```
--- page 1 of 3 ---
40-1187 change record   O1187 REV D   O1188 REV B   O7187 REV A   08-20-26
Page 1 of 3
Change record: 40-1187 valve manifold, RH and LH
HMC-1, fixture FX-1187. Programmer A Guzman, 08-20-26. Drawing Rev E, not changed. RH WO 26-0731.
Load these
Replaces
Runs
Expected cycle, door closed to door
open
O1187_D.NC (RH)
O1187_C and the edited O1187 on the
control
Fri 8/21, 6 AM, 16 pcs
39:40, against 41:00 sold and 43:51
on SN014
O1188_B.NC (LH)
O1188_A, never run
Mon 8/24, 20 pcs
40:10, against 41:00 sold. Estimate,
no LH part has been timed
O7187_A.NC (sub)
New. T12 cavity form cut, this part only
Both hands
Included above
The new revisions have not cut metal. They were back-plotted against the hole charts, the clamp studs and the tool list. Treat
the first part of each hand as a prove-out.
1. Set on the machine before the new revision runs
Item
Now
Set to
Both hands unless marked
Programs
Edited O1187
O7187, then O1187 (RH) or
O1188 (LH)
Delete the O1187 on the control first. Line 2 must read
REV D (RH) or REV B (LH). Leave O8120 and O8121 on
the control, they are still called.
H12 wear
-.0035
0.0000
Leave H12 geometry alone. The warm-up replaces this
offset.
D16 wear
-.0025
0.0000
Leave D16 geometry at .3750. The second orbit replaces
this offset.
T04 tap
Plug tap, 2.94 long,
2.10 out
TP-38-16-BTX, bottoming, 6.00
long (bin C1). 3.25 to 4.50 out
Touch off and enter a new H04. At 3.25 out it should
read about 6.88. With the old 5.7321 still in, the tap goes
more than an inch too deep. On LH the short tap puts the
holder into the stud nut at A1 to A4.
T08 drill
Nine or more parts
on it
New DR-1132-XL (bin B4), 6.50
out
Touch off H08. New one for the first RH part and the first
LH part. That leaves one spare.
T19 brush
Bristles gone,
skipped
New BR-0916 (bin D4), 6.50 out
Touch off H19. Look at it every part and change it at 8
parts; the first one let go on its ninth.
Warm-up
Last run Nov 2024
O0001, 20 min, before the first
part every day
Friday: start it at 5:40 or the first part starts at 6:20. I have
not seen the O0001 listing. Read it and single-block it
once.
Clamp, RH
As run
No change
Strap D to B, short studs (1.15), stop on face D. G54 to
G57 as indicated 8/17.
Clamp, LH
RH setup
Strap A to C, tall nuts, stop on
face B
Scale from faces A and C to the outside of each nut. More
than 1.62, do not run. Pick up G54 to G57 again, the stop
has moved. Indicate face A.
Control
Knobs
100 / 100 / 100
No slash blocks left, so the block skip switch does nothing.
M01 switch on for the first part, then off.
2. First part of each hand
Prove-out. Rapid at 5 percent through every new move. RH (SN015): watch T04, T08 and T12. LH: also watch every move
across X3.0 on faces A and C. The tool must be at Z2.0 or higher there. Then time one cycle at 100 percent.
Gary measures it before the second one is cut. What I expect:
Feature
Limit
Expect
If it is not
CV depth to seat
1.8775 to 1.8825
1.879 to 1.880
Do not put wear in H12 off the first part. Check the
warm-up was run, cut one more, measure again.
Seat finish
63 Ra max, no ring
About 50
Check the T12 spindle reads 434.
CV thread PD
1.0084 to 1.0158
Top 1.011, bottom 1.0105
Check D16 wear is zero and each cavity gets two
orbits.
C port thread PD
1.0084 to 1.0158
Top 1.011, bottom 1.010
One orbit only here. That is correct.
3/8-16 GO depth
.75 min
.77 or better
Stop and call me. Do not drill deeper.

--- page 2 of 3 ---
40-1187 change record   O1187 REV D   O1188 REV B   O7187 REV A   08-20-26
Page 2 of 3
3. What changed and why
Program and N
What was seen
Why
What was changed
Both, N1200
New sub O7187
Chatter ring on both seats, 120
to 139 Ra, at 100/100 (620
rpm). Clean, 43 to 55 Ra, on all
seven parts run at 70 spindle,
100 feed. 70/70 still rang.
Too fast with too light a chip. It
takes the lower speed and the full
feed together.
S434 with the same feeds (F5. and
F2.5). The speed is inside O8112,
which O0930 and O0944 also call, so
this part gets its own copy, O7187.
O7112 was taken.
Both, N1600
CV1, CV2
GO plug stopped 5 turns down.
PD 1.011 at the top, 1.0035 at
the bottom. After D16 went to
-.0025, NOGO starts at the
mouth.
The thread mill pushes off at the
bottom in one orbit. Wear opens
the whole thread and leaves the
taper. The second orbit takes the
taper out.
Two orbits on the cavities, M98
P28120, with D16 wear back to zero. C
ports stay at one orbit: at zero wear all
nine measured good.
Both, N0400
Tap squealed from SN003,
broke in A2 on SN006.
Tap and drill both went to 1.000,
so it was bottoming in chips. The
feed knob does nothing in a rigid
tap cycle.
Bottoming tap to Z-.9, with the drill left
at 1.000. That gives the .100 chip room
Noah found, and still .77 or more of full
thread.
O1187 N0800 A7
O1188 N0800 A7,
A10
T08 broke in X4.9 Y1.51 on
SN003 and SN005, at Z-3.3 and
Z-3.5. A8 and A9 no trouble.
A7 crosses gallery B2 .210 off
center between Z-3.12 and
Z-3.75, so one lip cuts air. LH has
it twice: A7 and A10 both cross
D2 .200 off center.
F2.4 only through the crossing (RH
Z-3.1 to -3.8, LH Z-2.75 to -3.45), F4.
elsewhere. Written out peck by peck,
full retract each time. F2.4 is the 60
percent that ran SN006 to 014.
O1187 N0500 face
B
T05 stayed at R going B1 to B2,
headed for the stud nut.
G99 with a stud between the
holes.
Andre's edit kept: G98 and Z1.5.
O1188 faces A, C
N0200 N1000
N0600 N0800
N0300 N0400
N1400 N1200
N1600
Found on the back-plot. Rev A
crosses the studs at R.1 or Z1.
with nine tools.
The LH strap runs A to C with
nuts standing 1.62 at X3.0. Rev A
was posted with the RH
clearances.
G98 and Z2. on faces A and C, and Z2.
between cavities and between ports.
Every crossing now clears the nut by
.38.
Both, every tool
Andre restarted at N0300 with B
at 90 and T03 came down at
face B.
N0600, N0800, N0300, N0400,
N1700 and N1600 had no B or
work offset. They relied on the
tool before.
Every N number now sends Z home,
resets the modes, changes tool, then
calls its own B and G54 to G57. You
can start at any N number.
Warm-up, H12
not in the program
First part each day .002 to .003
shallow. Later parts too deep
after H12 went to -.0035.
Cold spindle. Take the .0035 out
and the four first-of-day parts read
1.8761 to 1.8766, the other ten
1.8787 to 1.8803.
Warm-up before the first part, H12
wear to zero. Gary: the cavity Z stays
at 1.880. Raising it .003 as well would
cut them shallow.
4. What was left alone, or put back, and why
Item
Decision
T03 drill .100 deeper (N0300)
Not kept. Passage B3 (RH) or D3 (LH) runs behind A1 and A2. At print depth the wall to the
drill point is .137. At .100 deeper it is .037, and note 5 wants .100 minimum.
T10 feed F2.6 (N1000)
Not kept, back to F3.4. It is on the punch but not in the run log, and nothing in the log
explains it. It costs 52 sec on RH. Andre, Noah: if there was a reason, tell me before it runs.
Second orbit on C ports (N1600)
Not kept. Not needed at zero wear. Two orbits on all five threads would put RH over 41:00.
Stop after T08, T19 skipped
Put back to Rev C: M01 after T08, slashes off T19. Note 6 needs the brush.
O8112, O8120, O8121
Not touched. O0930, O0944 and O1102 use them.
Carbide 11/32 drill, spiral point taps
Not used. The drill needs coolant through the spindle, which HMC-1 does not have. Spiral
point pushes chips down a blind hole.
Everything else
Positions, drill depths, port tools, 3/4-16 tap and tool order are as released, and match the
Rev E hole charts. One header comment was trimmed to 64 characters.

--- page 3 of 3 ---
40-1187 change record   O1187 REV D   O1188 REV B   O7187 REV A   08-20-26
Page 3 of 3
5. Cycle time by tool
Min:sec
T02
T10
T05
T06
T08
T03
T04
T15
T17
T14
T12
T16
T19
Total
RH Rev C, SN002
2:17
3:29
5:57
3:40
4:19
4:14
2:11
1:35
0:58
2:06
1:07
3:54
2:28
38:15
RH Rev D
2:17
3:29
5:57
3:40
4:28
4:14
2:03
1:35
0:58
2:06
1:07
5:20
2:28
39:42
LH Rev A, posted
2:17
3:07
6:06
3:36
5:57
4:14
2:11
1:35
0:58
1:29
1:07
3:11
2:27
38:15
LH Rev B
2:24
3:09
6:06
3:36
6:17
4:17
2:06
1:35
0:58
1:29
1:07
4:37
2:27
40:08
RH is the SN002 timers plus the calculated changes. The same calculation run on Rev C comes within 3 seconds of SN002's
total. LH starts from the posted estimate, with 50 seconds in hand. If the first LH part runs over 41:00, send me the tool timers;
do not turn anything up.
6. Gary: where the 14 on the rack stand
None of the 14 meets the drawing as it sits. Three can be brought to print.
SN
Out of print
Status
001, 002, 003
CV threads tight at the bottom (1.0033 to 1.0037). Seats
ringed, 120 to 139 Ra. 001 also shallow (1.8765). Nothing is
oversize and the wall is good.
Rework to print, after the 16. RH setup, spindle
warm, D16 wear at zero. H12 wear at -.0015 for
these three only, to clean the seat at about 1.881.
Start at N1200 and run to the end, about 9 min.
Single-block the first thread to see it picks up. Then
H12 back to zero, and measure all again.
004
PD over at the mouth on CV1, C1, C2, C3 (1.0160 to
1.0163). Seats shallow and ringed.
Hold for Layla. Seats can be recut. Oversize
threads cannot be fixed.
005
PD over at the mouth on CV2, C1, C2, C3, by .0003 at most.
Everything else measured is good.
Hold for Layla. The best case for a concession.
006
Tap broken off in A2. Seats deep and ringed, all five threads
over.
Hold. I recommend scrap.
007 to 014
Tap drill .100 too deep on every 3/8 hole, so the wall to B3 at
A1 and A2 works out to .037 (calculated, not measured). All
five threads over at the mouth (up to 1.0165). Seats also
deep on 007, 010, 011, 014 and ringed on 007, 010. Brush
not run, or not finished, on 009 to 014.
Hold. Do not ship. I recommend scrap. That wall
sits between a 2800 psi passage and a tapped hole,
and it cannot be put back. Only Layla can say
otherwise.
7. Open items
Who
What
Christine
RH order is 30. The 16 plus three reworks makes 19 good, 11 short, unless Layla accepts any of the rest. Needs
blanks and a word on the truck date.
Gary
Check the 22 relief blocks, 40-0930, WO 26-0744. They ran 8/14 and 8/17 on the same T12 and T16, and the log
has no entry taking the 1187 wear out first (H12 -.0035, D16 -.0025). Look at cavity depth, 12-pitch PD and seat
finish before they go anywhere.
Nicole
Brushes: two in the crib, and the 16 RH will use both at 8 parts each. LH needs three more; order first thing Monday.
Until they come, check the last RH brush every part. If it goes, brush the crossings by hand. Do not skip them.
Layla
Disposition of 004 to 014 (section 6).
Isabella
Tool list, setup sheet page 3: T04 is now the 6.00 bottoming tap, 3.25 minimum stickout.
```

## O1187\_D.NC

[Open the file](output/O1187_D.NC) · machine code (G-code), 7 KB

```
%
O1187 (VALVE MANIFOLD RH 40-1187-RH)
(FILE O1187_D.NC  REV D  08-20-26  A GUZMAN)
(MATL 65-45-12 DUCTILE  4.50 X 5.00 X 6.00 SQUARED BLANK)
(HMC-1  FANUC 18I-MB  FIXTURE FX-1187)
(G54 FACE A B0/G55 FACE B B90/G56 FACE C B180/G57 FACE D B270) (D)
(EACH FACE X0 LEFT EDGE  Y0 BOTTOM  Z0 FINISHED FACE)
(REV A 06-26-26 FIRST POST)
(REV B 07-14-26 C3 MOVED PER ECN 0418)
(REV C 07-31-26 ADDED T19 BRUSH)
(REV D 08-20-26 T04 T05 T08 T12 T16 FIXED. ALL TOOLS RESTART)
(H12 WEAR 0. D16 WEAR 0. RUN O0001 WARM UP FIRST) (D)
(T04 IS 6.00 OAL BOTTOMING TAP, 3.25 MIN STICKOUT) (D)
G20 G17 G40 G49 G80 G90 G94
G91 G28 Z0
G28 X0 Y0
G90
N0200 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T02 M06 (1/2 SPOT DRILL 90 DEG CARB) (D)
G90 G0 B0.
G0 G54 X1.5 Y3.4 S1200 M03
G43 H02 Z1. M08
G99 G82 X1.5 Y3.4 Z-.23 R.1 P200 F6.
X4.5 Y3.4
G99 G82 X1.9 Y.6 Z-.215 R.1 P200 F6.
X4.1 Y.6
X1.9 Y4.55
X4.1 Y4.55
G99 G82 X4.9 Y1.51 Z-.19 R.1 P200 F6.
X3. Y1.72
X.75 Y2.2
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X1.15 Y3.4 S1200 M03
G43 H02 Z1.5 M08
G98 G82 X1.15 Y3.4 Z-.23 R.1 P200 F6.
X3.4 Y1.72
G98 G82 X1.45 Y.6 Z-.19 R.1 P200 F6.
G98 G82 X.6 Y4.55 Z-.215 R.1 P200 F6.
X3.9 Y4.55
G80
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X2.3 Y1.72 S1200 M03
G43 H02 Z1. M08
G99 G82 X2.3 Y1.72 Z-.23 R.1 P200 F6.
X4.5 Y3.4
X4.5 Y1.62
G99 G82 X.6 Y.6 Z-.215 R.1 P200 F6.
X5.4 Y.6
X1.5 Y4.55
X4.5 Y4.55
G80
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X1.2 Y3.4 S1200 M03
G43 H02 Z1.5 M08
G98 G82 X1.2 Y3.4 Z-.23 R.1 P200 F6.
G98 G82 X.9 Y2.2 Z-.19 R.1 P200 F6.
G98 G82 X3.9 Y.6 Z-.215 R.1 P200 F6.
X3.9 Y4.55
G80
G91 G28 Z0 M09
M05
M01
N1000 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T10 M06 (27/32 DRILL CO SCREW MACH) (D)
G90 G0 B0.
G0 G54 X1.5 Y3.4 S290 M03
G43 H10 Z1. M08
G99 G83 X1.5 Y3.4 Z-2.253 R.1 Q.4 F3.4
X4.5 Y3.4
G80
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X2.3 Y1.72 S290 M03
G43 H10 Z1. M08
G99 G83 X2.3 Y1.72 Z-1.353 R.1 Q.4 F3.4
G99 G83 X4.5 Y3.4 Z-1.453 R.1 Q.4 F3.4
G99 G83 X4.5 Y1.62 Z-1.353 R.1 Q.4 F3.4
G80
G91 G28 Z0 M09
M05
M01
N0500 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T05 M06 (9/16 DRILL CO PARABOLIC X-LONG) (D)
G90 G0 B90.
G0 G55 X1.15 Y3.4 S430 M03
G43 H05 Z1.5 M08 (D)
G98 G83 X1.15 Y3.4 Z-5.069 R.1 Q.3 F3.4 (D)
G98 G83 X3.4 Y1.72 Z-4.869 R.1 Q.3 F3.4 (D)
G80
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X1.2 Y3.4 S430 M03
G43 H05 Z1.5 M08
G98 G83 X1.2 Y3.4 Z-5.069 R.1 Q.3 F3.4
G80
G91 G28 Z0 M09
M05
M01
N0600 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T06 M06 (7/16 DRILL CO PARABOLIC X-LONG) (D)
G90 G0 B270. (D)
G0 G57 X.9 Y2.2 S550 M03 (D)
G43 H06 Z1.5 M08
G98 G83 X.9 Y2.2 Z-1.031 R.1 Q.25 F3.6
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X1.45 Y.6 S550 M03
G43 H06 Z1.5 M08
G98 G83 X1.45 Y.6 Z-5.131 R.1 Q.25 F3.6
G80
G91 G28 Z0 M09
(FACE A)
G90 B0.
G0 G54 X1.5 Y3.4 S550 M03
G43 H06 Z1. M08
G98 G83 X1.5 Y3.4 Z-3.431 R-2.05 Q.25 F3.6
X4.5 Y3.4
G80
G91 G28 Z0 M09
M05
M01
N0800 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T08 M06 (11/32 DRILL CO PARABOLIC 135 SPLIT PT X-LONG) (D)
G90 G0 B0. (D)
G0 G54 X4.9 Y1.51 S720 M03 (D)
G43 H08 Z1. M08
G99 G83 X4.9 Y1.51 Z-3.1 R.1 Q.2 F4. (D)
G80 (D)
G0 Z-3.08 (D)
G1 Z-3.275 F2.4 (D)
G0 Z.1 (D)
G0 Z-3.255 (D)
G1 Z-3.45 (D)
G0 Z.1 (D)
G0 Z-3.43 (D)
G1 Z-3.625 (D)
G0 Z.1 (D)
G0 Z-3.605 (D)
G1 Z-3.8 (D)
G0 Z.1 (D)
G0 Z-3.78 (D)
G1 Z-3.964 F4. (D)
G0 Z.1 (D)
G0 Z-3.944 (D)
G1 Z-4.128 (D)
G0 Z.1 (D)
G0 Z-4.108 (D)
G1 Z-4.293 (D)
G0 Z.1 (D)
G0 Z-4.273 (D)
G1 Z-4.457 (D)
G0 Z.1 (D)
G0 Z-4.437 (D)
G1 Z-4.621 (D)
G0 Z.1 (D)
G99 G83 X3. Y1.72 Z-3.471 R.1 Q.2 F4.
G99 G83 X.75 Y2.2 Z-3.671 R.1 Q.2 F4.
G80
G91 G28 Z0 M09
M05
M01
N0300 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T03 M06 (5/16 DRILL CO 118 JOBBER) (D)
G90 G0 B0. (D)
G0 G54 X1.9 Y.6 S850 M03 (D)
G43 H03 Z1. M08
G99 G83 X1.9 Y.6 Z-1.094 R.1 Q.25 F5.1
X4.1 Y.6
X1.9 Y4.55
X4.1 Y4.55
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X.6 Y4.55 S850 M03
G43 H03 Z1.5 M08
G98 G83 X.6 Y4.55 Z-1.094 R.1 Q.25 F5.1
X3.9 Y4.55
G80
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X.6 Y.6 S850 M03
G43 H03 Z1. M08
G99 G83 X.6 Y.6 Z-1.094 R.1 Q.25 F5.1
X5.4 Y.6
X1.5 Y4.55
X4.5 Y4.55
G80
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X3.9 Y.6 S850 M03
G43 H03 Z1.5 M08
G98 G83 X3.9 Y.6 Z-1.094 R.1 Q.25 F5.1
X3.9 Y4.55
G80
G91 G28 Z0 M09
M05
M01
N0400 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T04 M06 (3/8-16 TAP SPIRAL FLUTE BOTTOMING GH3 6.00 OAL) (D)
G90 G0 B270. (D)
G0 G57 X3.9 Y.6 S300 M03 (D)
G43 H04 Z1.5 M08
M29 S300
G98 G84 X3.9 Y.6 Z-.9 R.2 F18.75 (D)
X3.9 Y4.55
G80
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X.6 Y.6 S300 M03
G43 H04 Z1. M08
M29 S300
G99 G84 X.6 Y.6 Z-.9 R.2 F18.75 (D)
X5.4 Y.6
X1.5 Y4.55
X4.5 Y4.55
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X.6 Y4.55 S300 M03
G43 H04 Z1.5 M08
M29 S300
G98 G84 X.6 Y4.55 Z-.9 R.2 F18.75 (D)
X3.9 Y4.55
G80
G91 G28 Z0 M09
(FACE A)
G90 B0.
G0 G54 X1.9 Y.6 S300 M03
G43 H04 Z1. M08
M29 S300
G99 G84 X1.9 Y.6 Z-.9 R.2 F18.75 (D)
X4.1 Y.6
X1.9 Y4.55
X4.1 Y4.55
G80
G91 G28 Z0 M09
M05
M01
N1500 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T15 M06 (SAE-8 PORT FORM TOOL) (D)
G90 G0 B90.
G0 G55 X1.15 Y3.4 S400 M03
G43 H15 Z1.5 M08
G0 Z.1
G1 Z-.82 F2.4
G4 P300
G0 Z.1
G0 Z1.5
X3.4 Y1.72
G0 Z.1
G1 Z-.82 F2.4
G4 P300
G0 Z.1
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X1.2 Y3.4 S400 M03
G43 H15 Z1.5 M08
G0 Z.1
G1 Z-.82 F2.4
G4 P300
G0 Z.1
G91 G28 Z0 M09
M05
M01
N1700 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T17 M06 (3/4-16 TAP SPIRAL FLUTE MOD BTM GH5) (D)
G90 G0 B270. (D)
G0 G57 X1.2 Y3.4 S150 M03 (D)
G43 H17 Z1.5 M08
M29 S150
G98 G84 X1.2 Y3.4 Z-.78 R.2 F9.375
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X1.15 Y3.4 S150 M03
G43 H17 Z1.5 M08
M29 S150
G98 G84 X1.15 Y3.4 Z-.78 R.2 F9.375
X3.4 Y1.72
G80
G91 G28 Z0 M09
M05
M01
N1400 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T14 M06 (SAE-12 PORT FORM TOOL) (D)
G90 G0 B180.
G0 G56 X2.3 Y1.72 S300 M03
G43 H14 Z1. M08
G0 Z.1
G1 Z-.96 F1.8
G4 P400
G0 Z.1
G0 Z1.
X4.5 Y3.4
G0 Z.1
G1 Z-.96 F1.8
G4 P400
G0 Z.1
G0 Z1.
X4.5 Y1.62
G0 Z.1
G1 Z-.96 F1.8
G4 P400
G0 Z.1
G91 G28 Z0 M09
M05
M01
N1200 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T12 M06 (12-2 CAVITY FORM TOOL BRAZED CARB) (D)
G90 G0 B0.
G0 G54 X1.5 Y3.4
G43 H12 Z1. M08
M98 P7187 (D)
G0 Z1.
X4.5 Y3.4
M98 P7187 (D)
G91 G28 Z0 M09
M05
M01
N1600 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T16 M06 (3/4 THREAD MILL 12 PITCH INSERTED) (D)
G90 G0 B0. (D)
G0 G54 X1.5 Y3.4 S1000 M03 (D)
G43 H16 Z1. M08
M98 P28120 (D)
G0 Z1.
X4.5 Y3.4
M98 P28120 (D)
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X2.3 Y1.72 S1000 M03
G43 H16 Z1. M08
M98 P8121
G0 Z1.
X4.5 Y3.4
M98 P8121
G0 Z1.
X4.5 Y1.62
M98 P8121
G91 G28 Z0 M09
M05
M01
N1900 G91 G28 Z0 M09 (D)
G90 G17 G20 G40 G49 G80 G94 (D)
T19 M06 (CROSS-HOLE DEBURR BRUSH 9/16) (D)
G90 G0 B90.
G0 G55 X1.15 Y3.4 S500 M03
G43 H19 Z1.5 M08
G0 Z.1
G1 Z-4.6 F10.
G1 Z-.9 F20.
G0 Z.1
G0 Z1.5
X3.4 Y1.72
G0 Z.1
G1 Z-4.6 F10.
G1 Z-.9 F20.
G0 Z.1
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X1.2 Y3.4 S500 M03
G43 H19 Z1.5 M08
G0 Z.1
G1 Z-4.6 F10.
G1 Z-.9 F20.
G0 Z.1
G91 G28 Z0 M09
M05
M01
G91 G28 X0 Y0
G90 B0.
M30
%
```

## O1188\_B.NC

[Open the file](output/O1188_B.NC) · machine code (G-code), 7 KB

```
%
O1188 (VALVE MANIFOLD LH 40-1187-LH)
(FILE O1188_B.NC  REV B  08-20-26  A GUZMAN)
(MATL 65-45-12 DUCTILE  4.50 X 5.00 X 6.00 SQUARED BLANK)
(HMC-1  FANUC 18I-MB  FIXTURE FX-1187)
(G54 FACE A B0/G55 FACE B B90/G56 FACE C B180/G57 FACE D B270) (B)
(EACH FACE X0 LEFT EDGE  Y0 BOTTOM  Z0 FINISHED FACE)
(REV A 08-03-26 FIRST POST - NOT RUN)
(REV B 08-20-26 CLEARS A C STUDS. T04 T08 T12 T16. RESTARTS)
(H12 WEAR 0. D16 WEAR 0. RUN O0001 WARM UP FIRST) (B)
(T04 IS 6.00 OAL BOTTOMING TAP, 3.25 MIN STICKOUT) (B)
(STUDS ON FACES A AND C. CROSS X3.0 AT Z2. OR HIGHER ONLY) (B)
G20 G17 G40 G49 G80 G90 G94
G91 G28 Z0
G28 X0 Y0
G90
N0200 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T02 M06 (1/2 SPOT DRILL 90 DEG CARB) (B)
G90 G0 B0.
G0 G54 X1.5 Y3.4 S1200 M03
G43 H02 Z2. M08 (B)
G98 G82 X1.5 Y3.4 Z-.23 R.1 P200 F6. (B)
X4.5 Y3.4
G98 G82 X1.9 Y.6 Z-.215 R.1 P200 F6. (B)
X4.1 Y.6
X1.9 Y4.55
X4.1 Y4.55
G98 G82 X1.1 Y1.52 Z-.19 R.1 P200 F6. (B)
X2.2 Y1.72
X5.4 Y2.6
X3.8 Y1.92
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X3.3 Y3.4 S1200 M03
G43 H02 Z1.5 M08
G98 G82 X3.3 Y3.4 Z-.23 R.1 P200 F6.
G98 G82 X3.9 Y2.6 Z-.19 R.1 P200 F6.
G98 G82 X.6 Y4.55 Z-.215 R.1 P200 F6.
X3.9 Y4.55
G80
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X1.1 Y1.72 S1200 M03
G43 H02 Z2. M08 (B)
G98 G82 X1.1 Y1.72 Z-.23 R.1 P200 F6. (B)
X4.5 Y3.4
G98 G82 X1.5 Y.6 Z-.215 R.1 P200 F6. (B)
X4.5 Y.6
X1.5 Y4.55
X4.5 Y4.55
G80
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X3.3 Y3.4 S1200 M03
G43 H02 Z1.5 M08
G98 G82 X3.3 Y3.4 Z-.23 R.1 P200 F6.
X1.45 Y1.72
G98 G82 X3.05 Y.6 Z-.19 R.1 P200 F6.
G98 G82 X3.9 Y4.55 Z-.215 R.1 P200 F6.
X.6 Y.6
G80
G91 G28 Z0 M09
M05
M01
N1000 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T10 M06 (27/32 DRILL CO SCREW MACH) (B)
G90 G0 B0.
G0 G54 X1.5 Y3.4 S290 M03
G43 H10 Z2. M08 (B)
G98 G83 X1.5 Y3.4 Z-2.253 R.1 Q.4 F3.4 (B)
X4.5 Y3.4
G80
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X1.1 Y1.72 S290 M03
G43 H10 Z2. M08 (B)
G98 G83 X1.1 Y1.72 Z-1.703 R.1 Q.4 F3.4 (B)
G98 G83 X4.5 Y3.4 Z-1.453 R.1 Q.4 F3.4 (B)
G80
G91 G28 Z0 M09
M05
M01
N0500 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T05 M06 (9/16 DRILL CO PARABOLIC X-LONG) (B)
G90 G0 B90.
G0 G55 X3.3 Y3.4 S430 M03
G43 H05 Z1.5 M08
G98 G83 X3.3 Y3.4 Z-5.069 R.1 Q.3 F3.4
G80
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X3.3 Y3.4 S430 M03
G43 H05 Z1.5 M08
G98 G83 X3.3 Y3.4 Z-5.069 R.1 Q.3 F3.4
G98 G83 X1.45 Y1.72 Z-5.269 R.1 Q.3 F3.4
G80
G91 G28 Z0 M09
M05
M01
N0600 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T06 M06 (7/16 DRILL CO PARABOLIC X-LONG) (B)
G90 G0 B270. (B)
G0 G57 X3.05 Y.6 S550 M03 (B)
G43 H06 Z1.5 M08
G98 G83 X3.05 Y.6 Z-5.131 R.1 Q.25 F3.6
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X3.9 Y2.6 S550 M03
G43 H06 Z1.5 M08
G98 G83 X3.9 Y2.6 Z-.881 R.1 Q.25 F3.6
G80
G91 G28 Z0 M09
(FACE A)
G90 B0.
G0 G54 X1.5 Y3.4 S550 M03
G43 H06 Z2. M08 (B)
G98 G83 X1.5 Y3.4 Z-3.431 R-2.05 Q.25 F3.6
X4.5 Y3.4
G80
G91 G28 Z0 M09
M05
M01
N0800 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T08 M06 (11/32 DRILL CO PARABOLIC 135 SPLIT PT X-LONG) (B)
G90 G0 B0. (B)
G0 G54 X1.1 Y1.52 S720 M03 (B)
G43 H08 Z2. M08 (B)
G98 G83 X1.1 Y1.52 Z-2.75 R.1 Q.2 F4. (B)
G80 (B)
G0 Z-2.73 (B)
G1 Z-2.925 F2.4 (B)
G0 Z.1 (B)
G0 Z-2.905 (B)
G1 Z-3.1 (B)
G0 Z.1 (B)
G0 Z-3.08 (B)
G1 Z-3.275 (B)
G0 Z.1 (B)
G0 Z-3.255 (B)
G1 Z-3.45 (B)
G0 Z.1 (B)
G0 Z-3.43 (B)
G1 Z-3.645 F4. (B)
G0 Z.1 (B)
G0 Z-3.625 (B)
G1 Z-3.84 (B)
G0 Z.1 (B)
G0 Z-3.82 (B)
G1 Z-4.036 (B)
G0 Z.1 (B)
G0 Z-4.016 (B)
G1 Z-4.231 (B)
G0 Z.1 (B)
G0 Z-4.211 (B)
G1 Z-4.426 (B)
G0 Z.1 (B)
G0 Z-4.406 (B)
G1 Z-4.621 (B)
G0 Z.1 (B)
G0 Z2. (B)
G98 G83 X2.2 Y1.72 Z-3.121 R.1 Q.2 F4. (B)
G98 G83 X5.4 Y2.6 Z-3.971 R.1 Q.2 F4. (B)
G98 G83 X3.8 Y1.92 Z-2.75 R.1 Q.2 F4. (B)
G80 (B)
G0 Z-2.73 (B)
G1 Z-2.925 F2.4 (B)
G0 Z.1 (B)
G0 Z-2.905 (B)
G1 Z-3.1 (B)
G0 Z.1 (B)
G0 Z-3.08 (B)
G1 Z-3.275 (B)
G0 Z.1 (B)
G0 Z-3.255 (B)
G1 Z-3.45 (B)
G0 Z.1 (B)
G0 Z-3.43 (B)
G1 Z-3.645 F4. (B)
G0 Z.1 (B)
G0 Z-3.625 (B)
G1 Z-3.84 (B)
G0 Z.1 (B)
G0 Z-3.82 (B)
G1 Z-4.036 (B)
G0 Z.1 (B)
G0 Z-4.016 (B)
G1 Z-4.231 (B)
G0 Z.1 (B)
G0 Z-4.211 (B)
G1 Z-4.426 (B)
G0 Z.1 (B)
G0 Z-4.406 (B)
G1 Z-4.621 (B)
G0 Z.1 (B)
G0 Z2. (B)
G80
G91 G28 Z0 M09
M05
M01
N0300 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T03 M06 (5/16 DRILL CO 118 JOBBER) (B)
G90 G0 B0. (B)
G0 G54 X1.9 Y.6 S850 M03 (B)
G43 H03 Z2. M08 (B)
G98 G83 X1.9 Y.6 Z-1.094 R.1 Q.25 F5.1 (B)
X4.1 Y.6
X1.9 Y4.55
X4.1 Y4.55
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X.6 Y4.55 S850 M03
G43 H03 Z1.5 M08
G98 G83 X.6 Y4.55 Z-1.094 R.1 Q.25 F5.1
X3.9 Y4.55
G80
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X1.5 Y.6 S850 M03
G43 H03 Z2. M08 (B)
G98 G83 X1.5 Y.6 Z-1.094 R.1 Q.25 F5.1 (B)
X4.5 Y.6
X1.5 Y4.55
X4.5 Y4.55
G80
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X3.9 Y4.55 S850 M03
G43 H03 Z1.5 M08
G98 G83 X3.9 Y4.55 Z-1.094 R.1 Q.25 F5.1
X.6 Y.6
G80
G91 G28 Z0 M09
M05
M01
N0400 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T04 M06 (3/8-16 TAP SPIRAL FLUTE BOTTOMING GH3 6.00 OAL) (B)
G90 G0 B270. (B)
G0 G57 X3.9 Y4.55 S300 M03 (B)
G43 H04 Z1.5 M08
M29 S300
G98 G84 X3.9 Y4.55 Z-.9 R.2 F18.75 (B)
X.6 Y.6
G80
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X1.5 Y.6 S300 M03
G43 H04 Z2. M08 (B)
M29 S300
G98 G84 X1.5 Y.6 Z-.9 R.2 F18.75 (B)
X4.5 Y.6
X1.5 Y4.55
X4.5 Y4.55
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X.6 Y4.55 S300 M03
G43 H04 Z1.5 M08
M29 S300
G98 G84 X.6 Y4.55 Z-.9 R.2 F18.75 (B)
X3.9 Y4.55
G80
G91 G28 Z0 M09
(FACE A)
G90 B0.
G0 G54 X1.9 Y.6 S300 M03
G43 H04 Z2. M08 (B)
M29 S300
G98 G84 X1.9 Y.6 Z-.9 R.2 F18.75 (B)
X4.1 Y.6
X1.9 Y4.55
X4.1 Y4.55
G80
G91 G28 Z0 M09
M05
M01
N1500 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T15 M06 (SAE-8 PORT FORM TOOL) (B)
G90 G0 B90.
G0 G55 X3.3 Y3.4 S400 M03
G43 H15 Z1.5 M08
G0 Z.1
G1 Z-.82 F2.4
G4 P300
G0 Z.1
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X3.3 Y3.4 S400 M03
G43 H15 Z1.5 M08
G0 Z.1
G1 Z-.82 F2.4
G4 P300
G0 Z.1
G0 Z1.5
X1.45 Y1.72
G0 Z.1
G1 Z-.82 F2.4
G4 P300
G0 Z.1
G91 G28 Z0 M09
M05
M01
N1700 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T17 M06 (3/4-16 TAP SPIRAL FLUTE MOD BTM GH5) (B)
G90 G0 B270. (B)
G0 G57 X3.3 Y3.4 S150 M03 (B)
G43 H17 Z1.5 M08
M29 S150
G98 G84 X3.3 Y3.4 Z-.78 R.2 F9.375
X1.45 Y1.72
G80
G91 G28 Z0 M09
(FACE B)
G90 B90.
G0 G55 X3.3 Y3.4 S150 M03
G43 H17 Z1.5 M08
M29 S150
G98 G84 X3.3 Y3.4 Z-.78 R.2 F9.375
G80
G91 G28 Z0 M09
M05
M01
N1400 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T14 M06 (SAE-12 PORT FORM TOOL) (B)
G90 G0 B180.
G0 G56 X1.1 Y1.72 S300 M03
G43 H14 Z2. M08 (B)
G0 Z.1
G1 Z-.96 F1.8
G4 P400
G0 Z.1
G0 Z2. (B)
X4.5 Y3.4
G0 Z.1
G1 Z-.96 F1.8
G4 P400
G0 Z.1
G91 G28 Z0 M09
M05
M01
N1200 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T12 M06 (12-2 CAVITY FORM TOOL BRAZED CARB) (B)
G90 G0 B0.
G0 G54 X1.5 Y3.4
G43 H12 Z2. M08 (B)
M98 P7187 (B)
G0 Z2. (B)
X4.5 Y3.4
M98 P7187 (B)
G91 G28 Z0 M09
M05
M01
N1600 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T16 M06 (3/4 THREAD MILL 12 PITCH INSERTED) (B)
G90 G0 B0. (B)
G0 G54 X1.5 Y3.4 S1000 M03 (B)
G43 H16 Z2. M08 (B)
M98 P28120 (B)
G0 Z2. (B)
X4.5 Y3.4
M98 P28120 (B)
G91 G28 Z0 M09
(FACE C)
G90 B180.
G0 G56 X1.1 Y1.72 S1000 M03
G43 H16 Z2. M08 (B)
M98 P8121
G0 Z2. (B)
X4.5 Y3.4
M98 P8121
G91 G28 Z0 M09
M05
M01
N1900 G91 G28 Z0 M09 (B)
G90 G17 G20 G40 G49 G80 G94 (B)
T19 M06 (CROSS-HOLE DEBURR BRUSH 9/16) (B)
G90 G0 B90.
G0 G55 X3.3 Y3.4 S500 M03
G43 H19 Z1.5 M08
G0 Z.1
G1 Z-4.6 F10.
G1 Z-.9 F20.
G0 Z.1
G91 G28 Z0 M09
(FACE D)
G90 B270.
G0 G57 X3.3 Y3.4 S500 M03
G43 H19 Z1.5 M08
G0 Z.1
G1 Z-4.6 F10.
G1 Z-.9 F20.
G0 Z.1
G0 Z1.5
X1.45 Y1.72
G0 Z.1
G1 Z-4.6 F10.
G1 Z-.9 F20.
G0 Z.1
G91 G28 Z0 M09
M05
M01
G91 G28 X0 Y0
G90 B0.
M30
%
```

## O7187\_A.NC

[Open the file](output/O7187_A.NC) · machine code (G-code), 1 KB

```
%
O7187 (CAVITY 12-2 FORM FINISH 40-1187 RH AND LH)
(FILE O7187_A.NC  REV A  08-20-26  A GUZMAN)
(REV A 08-20-26 COPY OF O8112 WITH S620 CUT TO S434)
(T12 FORM TOOL. CALL AT CAVITY CTR.)
(STANDARD DEPTH 1.880 TO SEAT)
G90 G0 Z.1 S434 M03
G1 Z-.06 F5.
Z-1.78
Z-1.86
Z-1.88 F2.5
G4 P300
G0 Z.1
M99
%
```
