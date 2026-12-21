# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GD-04\_PeakSeason\_Screens\_RevA.pdf

[Open the file](output/GD-04_PeakSeason_Screens_RevA.pdf) · PDF, 1.5 MB

```
--- page 1 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: gameplay flowchart
GD-04.01
1 of 12
IN
From power-up: the PC starts the game on PS-01.† A visitor’s game starts with the first touch on PS-01.
OUT
Every path ends on PS-01. From any visitor screen it gets there by itself if nobody touches: 50 s at the longest.
Gameplay flowchart    The whole game, with Still There and the staff menu. Little pictures are the screens on sheets GD-04.02 to GD-04.11.
PS-01
Attract
PS-02
Players
PS-03
How to play
PS-04
Month card
PS-05
The Line
PS-06
Month tally
Touch 
anywhere
One player 
or Two 
players
Skip
18 s (3 steps 
of 6 s)
4 s
Clock at 0:00 
(45 s)
Next
6 s
More months to go?
Yes: next month. Standard is July, August, September. Short is July, August.
No: that was the last 
month
PS-07
Season report
Play again: straight back to PS-02, language kept
PS-08
Still There?
20 s, no touch
Touch anywhere: back 
exactly where they 
were
PS-08
Still There?
15 s, no touch
Touch: 
back
Countdown reaches zero (10 s)
20 s
PS-05
One belt stopped
Two players only. The 
clock and the other station 
keep going.
Tap that station
One quiet 15 s, other 
playing
Staff only: hold the top left corner of PS-01 for 5 s
PS-09
PIN pad
PS-09
Staff menu
4 digits
PIN right?
Yes
No
Third wrong PIN?
No: try again
Yes
60 s, no touch
Close, or Restart 
game
60 s with no touch leaves the PIN pad too
Symbols
Screen
Decision
Overlay on another screen
Visitor touch
Timer or system
Staff only
When somebody wanders off
No touch means no finger going down, moving or lifting anywhere on the glass. A 
bag or hand resting still does not count.† Any touch, the language switch included, 
starts the quiet count on PS-02 and PS-05 over.†
Timed screens (PS-03, 04, 06, 07) run out by themselves. Touching them does not 
add time.
Time to PS-01 after the last touch: PS-02 30 s.  PS-03 47 s.  PS-04 29 s.  PS-05 25 
s in mid-month, 50 s at most if the month ends first.  PS-06 35 s, or 26 s after the 
last month.  PS-07 20 s.
At 0:00 the month ends even if a quiet count runs out at the same moment.†
† Set on this sheet, not in the 9/16 notes or GD-01.

--- page 2 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-01 Attract
GD-04.02
2 of 12
IN
From PS-07 after 20 s.  From PS-08 when the countdown reaches zero.  From PS-09: Close, Restart game, third wrong PIN, or 60 s 
with no touch.
OUT
To PS-02: touch anywhere, when the finger lifts.  To PS-09: hold the top left corner 5 s (staff).  No touch: loops every 30 s.
PS-01 Attract    The end of the 30-second loop, with everything on screen
Peak Season
The tomatoes are coming in. Can you keep up?
Touch to start
English
Español
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
6
7
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Title
Comes up last in each loop.
PS01_TITLE
None
2
Line under 
title
Comes up with the title.
PS01_TAG
None
3
Start prompt
On screen the whole loop. It is 
a sign, not a button: a touch 
anywhere on the glass goes to 
PS-02. It fires when the finger 
lifts.
PS01_START
1920 x 1080
(whole 
screen)
4
Language 
switch
Tap: every word changes at 
once and we stay on PS-01. A 
tap here never starts a game. 
The check marks the 
language in use.
GL_LANG_EN
GL_LANG_ES
340 x 96
5
Staff corner 
(hidden)
Hold 5 s: the PIN pad opens 
with the finger still down, and 
lifting it does nothing more. 
Let go sooner and it is an 
ordinary touch: PS-02.
None
160 x 160
(staff, above 
reach line)
6
Truck
Rolls in from the left and 
stops.
None
None
7
Tomatoes 
and belt
All four kinds tumble onto the 
belt and ride off to the right. 
Nothing here can be dragged.
None
None
Sizes used on every screen
From the standards, rev 7
On the glass
On the canvas
Scale
1.0 in.
40.3 px
Reach line, top of touch area
48 in.
y = 315 or lower down
Fixed button, smallest
2.0 x 2.0 in.
81 x 81
Dragged or moving, smallest
3.0 x 3.0 in.
121 x 121
Gap between touch areas
0.5 in.
21
Margin to edge of glass
1.0 in.
41
Labels, body copy
0.35 in. capitals
Roboto at 20 px
Headings, clock, scores
0.75 in. capitals
Roboto at 43 px
The glass is 47.6 in. wide and 1920 px across. Its top edge is 55.8 in. above the floor (3.4-
A2 rev B), so the 48 in. line is 7.8 in. down, 315 px.
Pixels are measured from the top left corner of the canvas.
The 30-second loop
Touch to start
English
Español
0 to 8 s: truck rolls in†
Touch to start
English
Español
8 to 20 s: tomatoes tumble†
Peak Season
The tomatoes are coming in. Can you keep up?
Touch to start
English
Español
20 to 30 s: title comes up†
The start prompt and the language switch are on in all three.
If nobody touches
The loop starts over every 30 s, all day.
Language: goes back to the starting language every time PS-01 comes 
up, from any screen.
Switched here, then walked off: after 30 s with no touch the words go 
back to the starting language.†
Sound: only if Attract sound is on in the staff menu. It starts off. Nothing 
in the loop depends on it.

--- page 3 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-02 Players
GD-04.03
3 of 12
IN
From PS-01: touch anywhere.  From PS-07: Play again, language kept.  From PS-08: touch anywhere.
OUT
To PS-03: One player or Two players.  To PS-08: 20 s with no touch, then PS-01 if its 10 s countdown runs out.
PS-02 Players    The first choice
How many on the line?
One player
Two players
Two players work as one crew.
English
Español
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Heading
Reading only.
PS02_HEAD
None
2
One player
Goes to PS-03. Sets a one-
player game: one station in 
the middle of PS-05 and the 
one-player goals.
PS02_ONE
780 x 440
3
Two players
Goes to PS-03. Sets a two-
player game: both stations on 
PS-05, one shared goal. Same 
size as One player.
PS02_TWO
780 x 440
4
Line under 
Two players
Reading only.
PS02_SUB
None
5
Language 
switch
Tap: every word on this screen 
changes at once. Same 
screen. Like any touch, it 
starts the 20 s quiet count 
over.† The check marks the 
language in use.
GL_LANG_EN
GL_LANG_ES
340 x 96
What the choice sets
August
Time0:15
Cans 3 / 4
Whole
Sauce
Feed
One player: goals 3, 4, 5
August
Time0:21
Cans 5 / 8
Whole
Sauce
Feed
Tap to seal
Whole
Sauce
Feed
Two players: goals 6, 8, 10
How the buttons act
Fire when the finger lifts inside the button. 
Slide off it and nothing happens.†
If both are pressed together, the first one 
lifted wins.†
Touches anywhere else do nothing but start 
the 20 s count over.†
If nobody touches
20 s: PS-08 opens over this screen, 
dimmed.
10 s more: PS-01.
They come back in time: this screen again, 
and the 20 s count starts over.
Last touch to PS-01: 30 s.

--- page 4 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-03 How to play, English and Spanish
GD-04.04
4 of 12
IN
From PS-02: One player or Two players.
OUT
To PS-04 (July): Skip, or 18 s.  No touch: the same 18 s, so the screen never waits.
PS-03 How to play    English, first 6 seconds: step 1 lit
How to play
1
Drag each tomato to the 
right chute.
Firm and red: 
Whole
Split or soft: 
Sauce
Green or 
moldy: Feed
2
Four tomatoes fill a can. 
Tap it to seal it.
3
Seal enough cans before 
the month runs out.
0:21
Skip
English
Español
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
6
7
PS-03 How to play    Spanish, seconds 6 to 12: step 2 lit
Cómo se juega
1
Arrastra cada tomate a la 
tolva correcta.
Firme y rojo: 
Entero
Abierto o 
blando: Salsa
Verde o con 
moho: Forraje
2
Cuatro tomates llenan una 
lata. Tócala para sellarla.
3
Sella suficientes latas 
antes de que termine el 
mes.
0:21
Omitir
English
Español
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
6
7
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Heading
Reading only. On for all three steps.
PS03_HEAD
None
2
Step 1
Lit 0 to 6 s: mustard frame and a mustard number. The unlit steps stay readable the 
whole time, so a fast reader can look ahead.
PS03_S1
None
3
Which tomato goes where
Tomato, words and chute mark on one line each: circle Whole, drop Sauce, X Feed. 
Same marks as the chutes on PS-05.
PS03_S1W, PS03_S1S, PS03_S1F
None
4
Step 2
Lit 6 to 12 s.
PS03_S2
None
5
Step 3
Lit 12 to 18 s. The clock and cans are a sample picture and do not change with the 
number of players.† PS03_S3 is the longest line in the game.
PS03_S3
None
6
Skip
Tap: straight to PS-04, not to the next step. Either player can tap it, and one tap is 
enough for both.
PS03_SKIP
320 x 96
7
Language switch
Tap: every word changes at once. The lit step and its 6 s keep going.
GL_LANG_EN, GL_LANG_ES
340 x 96
If nobody touches
Step 1, step 2, step 3, then PS-04. Never asks Still There, because it is not waiting for anyone.
Everybody left: 18 s here, 4 s on PS-04, 15 s quiet on PS-05, 10 s on PS-08, then PS-01. That is 
47 s from the last touch.
Room for Spanish
Every text box holds the English line plus 30%, or twice its length at 20 letters or fewer. Month 
boxes fit Septiembre, the longest name. Both languages use the same boxes and the same type 
size.
The three chute lines wrap to two lines in both languages. Keep the break before the chute name 
where it fits.†
Other touches
Dragging the pictured tomatoes or tapping the pictured can does nothing. They are not live here.

--- page 5 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-04 Month card
GD-04.05
5 of 12
IN
From PS-03: Skip, or 18 s (July).  From PS-06: Next, or 6 s, when there are more months to go (August, September).
OUT
To PS-05 after 4 s, with a touch or without one.
PS-04 Month card    July, two players
July
Goal: 6 cans
The first trucks roll in.
English
Español
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Month
The month about to start.
PS04_M1
PS04_M2
PS04_M3
None
2
Goal
The goal for this month and 
this number of players. {n} 
comes from tuning sheet 
Months, rows 15 and 16.
PS04_GOAL
None
3
Cans to fill
One empty can for each can in 
the goal, so the number can 
be seen without reading.† 
They sit on one line at any 
goal from 3 to 10.
None
None
4
What is new
One line, different each 
month. The card has room for 
two lines at this size.
PS04_N1
PS04_N2
PS04_N3
None
5
Language 
switch
Tap: every word on this screen 
changes at once. Same 
screen, and timers keep 
running. The check marks the 
language in use.
GL_LANG_EN
GL_LANG_ES
340 x 96
What goes on the card
Month
One player
Two players
What is new
July
3 cans
6 cans
The first trucks roll in.
August
4 cans
8 cans
Peak harvest. The belt speeds up, and watch for mold.
September
5 cans
10 cans
Last loads. More split tomatoes, so more sauce.
A Short season stops after August, so the September card never shows.
If nobody touches
4 s, then the belts start. The screen 
never waits.
Everybody left: 4 s here, 15 s quiet on 
PS-05, 10 s on PS-08, then PS-01: 29 s.
Other touches
Nothing here to tap but the language 
switch. Taps on the card do nothing 
and do not shorten the 4 s.
Changing language keeps the 4 s 
running.

--- page 6 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-05 The Line, one player
GD-04.06
6 of 12
IN
From PS-04 after 4 s.  From PS-08: touch anywhere, back exactly where they were.
OUT
To PS-06: clock reaches 0:00.  To PS-08: 15 s with no touch, then PS-01 if its 10 s countdown runs out.  There is no pause button and 
no quit button.
PS-05 The Line, one player    August, 0:15 left, 3 of 4 cans. One more ripe tomato fills the can, and sealing it makes the goal
August
Time0:15
Cans3 / 4
Whole
Sauce
Feed
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
6
7
8
9
10
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Month
Reading only.
PS04_M1 to M3
None
2
Clock
45 s down to 0:00. Pulses for the 
last ten seconds.
PS05_TIME
None
3
Cans sealed / 
goal
Goes up by one at each seal. Keeps 
counting past the goal, and play 
goes on to 0:00.
PS05_CANS
None
4
Belt
Runs left to right. A tomato that 
reaches the right end is missed. 
The month deals its exact set in 
shuffled order.
None
None
5
Tomato
Drag or flick. It can be picked up 
once its whole touch area is inside 
the station.† Let go anywhere but a 
chute and it goes back to its place.
None
140 x 140
6
Its place on the 
belt
Keeps moving while the tomato is 
in hand. If it has gone off the end 
when they let go, the tomato is 
missed.†
None
None
7
Chutes: Whole, 
Sauce, Feed
The spot under the finger decides 
which chute.† A right tomato drops 
in and the can fills one step. Feed 
takes green and moldy, never fills 
and never blocks.
PS05_W
PS05_S
PS05_F
280 x 184
each (let go 
here)
8
Can
Four right tomatoes fill it. Tap a full 
can to seal it. Taps on a can that is 
not full do nothing.†
PS05_SEAL
280 x 300
each
9
Four dots
One turns solid for each tomato in 
the can.†
None
None
10
Feed bin
Art only. It bumps when a tomato 
lands.†
None
None
If nobody touches
15 s: clock and belt freeze, PS-08 opens. 10 s more: PS-01. Last touch to PS-01: 25 s. If 
the month runs out first it is longer, 50 s at most (GD-04.01).
What you hear is also on screen
Moment
Sound
On screen
Right tomato
Soft thud
Can fills one step
Wrong tomato
Buzzer
Chute shakes, Wrong chute
Can full
Rattle
Can bounces, Tap to seal
Can sealed
Lid clank
Lid drops, count goes up
Ten seconds left
Whistle
Clock pulses
Month over
Long whistle
Belts stop, then PS-06
A. Can full, tap to seal
Tap to seal
The can rattles and bounces until it is tapped. Lid 
drops, can rolls off, an empty one takes its place, 
count goes up by one. A part-filled can at 0:00 
does not count.
B. Wrong chute
Wrong chute
1 s. Chute shakes, buzzer, 
PS05_WRONG. The tomato is thrown 
out and takes one good tomato with it, 
if there is one. In Feed it is just lost. A 
full can never loses one.
C. Chute blocked
Seal this can first
Full can, right tomato: it bounces back 
to its place and PS05_FULL shows for 1 
s.† Not counted as wrong. A wrong 
tomato still gets PS05_WRONG.
D. Telling tomatoes apart
Whole
Sauce
Feed
Feed
Proposed
For Tiffany, open: ripe and green are the same shape, 
so today they differ by color alone. Standards section 5 
does not allow that, and Whole or Feed hangs on it. 
Proposed: stripes on the green one, in the final art. The 
sprites on these sheets are unchanged.

--- page 7 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-05 The Line, two players
GD-04.07
7 of 12
IN
From PS-04 after 4 s.  From PS-08: touch anywhere, back exactly where they were.
OUT
To PS-06: clock reaches 0:00.  To PS-08: 15 s with no touch at either station, then PS-01 if its 10 s countdown runs out.
PS-05 The Line, two players    August, 0:21 left, 5 of 8 cans. Left player has a full can waiting. Right player is taking a green one to Feed
August
Time0:21
Cans5 / 8
Whole
Sauce
Feed
Tap to seal
Whole
Sauce
Feed
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
6
7
8
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Month
Reading only. The whole strip 
is above the reach line and 
takes no touches.
PS04_M1 to 
M3
None
2
Clock
One clock for both. Pulses for 
the last ten seconds.
PS05_TIME
None
3
Cans sealed / 
goal
Both stations added together, 
against one shared goal.
PS05_CANS
None
4
Left station
Same build and size as the 
one-player station, with its left 
edge at x = 41. Nothing 
crosses to the other station.
Same as GD-
04.06
Same as 
GD-04.06
5
Right station
The same again, with its left 
edge at x = 979. The gap 
between them is 38 px.
Same as GD-
04.06
Same as 
GD-04.06
6
Full can 
waiting
Blocks this chute, at this 
station only, until someone 
taps it. Either player can.†
PS05_SEAL
280 x 300
7
Tomato in 
hand
Drags at the two stations work 
at the same time. Each finger 
holds one tomato.† Let go 
over the other station and it 
goes back to its place.
None
140 x 140
8
Its place on 
the belt
Keeps moving, same as one 
player.
None
None
One belt stopped
Whole
Sauce
Feed
Tap to start your belt
If somebody walks away
If
Then
One station quiet 15 s, other playing
That belt stops and PS05_WAKE shows over it. Everything else keeps going, and the goal stays 8.
Tap anywhere in that station
Touch area 892 x 715. Its belt starts again from where it stopped. That tap does nothing else.†
Month ends, belt still stopped
PS-06 as usual. The next month opens with that belt stopped and empty, until somebody taps.
Both quiet 15 s
Clock and both belts freeze and PS-08 opens. 10 s more with no touch: PS-01. A touch in time brings 
everything back, and a stopped belt is still stopped.
Tomatoes on a stopped belt
Left there at 0:00 they count as missed. Ones not yet dealt do not count.†
Belt speed, every station
Month
One every
Crosses in
Speed
Spacing
Tomatoes
July
1.6 s
6.5 s
138 px/s
222 px
25
August
1.2 s
6.0 s
150 px/s
180 px
33
September
1.0 s
5.5 s
164 px/s
164 px
40
Belt length 900 px. Speed and spacing follow from tuning v9; change them there, not here.
Even in September the 140 px touch areas stay 24 px apart, over the 0.5 in. (21 px) the 
standards ask for.
Who is quiet: a touch belongs to the station it lands in. Touches outside both count for the 
whole screen only.†

--- page 8 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-06 Month tally
GD-04.08
8 of 12
IN
From PS-05: clock reaches 0:00.
OUT
Next, or 6 s: to PS-04 for the next month, or to PS-07 after the last month (September in Standard, August in Short).
PS-06 Month tally    July, two players, goal met. Numbers from greybox run 14
July goal met!
Cans sealed
7 / 6
Sorted right
91%
Missed
5
Next
English
Español
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
6
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Heading
Goal met (cans equal or over 
the goal): green band and a 
check, PS06_MET. Not met: 
steel band, no check, 
PS06_NOT. {month} is the 
month name.
PS06_MET
PS06_NOT
None
2
Cans sealed
Sealed / goal for the month. 
Both stations added together.
PS06_CANS
None
3
Sorted right
right / (right + wrong), to a 
whole percent. Missed 
tomatoes do not count in it.
PS06_RIGHT
None
4
Missed
Went off the end, or still on a 
belt at 0:00.
PS06_MISSED
None
5
Next
Tap: goes on at once. Either 
player can tap it.
PS06_NEXT
400 x 117
6
Language 
switch
Tap: every word on this screen 
changes at once. Same 
screen, and timers keep 
running. The check marks the 
language in use.
GL_LANG_EN
GL_LANG_ES
340 x 96
Goal not met
That's July. Nice work.
Cans sealed
5 / 6
Sorted right
82%
Missed
12
Next
English
Español
Where the numbers come from
Above, run 14, July: 5 Whole + 2 Sauce = 7 cans, goal 6. 41 right, 
4 wrong: 41 / 45 = 91%. 5 missed.
At left, run 11, July: 4 + 1 = 5 cans, goal 6. 31 right, 7 wrong: 
82%. 12 missed.
Nothing sorted all month: show 0%.†
Spanish: the month name goes in lower case inside PS06_MET 
and PS06_NOT (julio, not Julio).
If nobody touches
6 s, then the next month or the season report. The screen never 
waits. Changing language does not restart the 6 s.
Everybody left, more months to go: 6 s here, 4 s on PS-04, 15 s 
quiet on PS-05, 10 s on PS-08, then PS-01: 35 s.
Everybody left, last month: 6 s here, 20 s on PS-07, then PS-01. 
That is 26 s.
A missed goal goes on to the next month exactly like a met one.

--- page 9 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-07 Season report
GD-04.09
9 of 12
IN
From PS-06 after the last month: Next, or 6 s.
OUT
To PS-02: Play again, language kept.  To PS-01 after 20 s, and the language goes back to the starting one.
PS-07 Season report    Standard season, two players. Numbers from greybox run 14
Season report
24 cans this season
7 / 6
July
8 / 8
August
9 / 10
September
Lead Crew
87%
Sorted right
Play again
English
Español
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
6
7
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Heading
Reading only.
PS07_HEAD
None
2
Season cans
All months added up, both 
stations.
PS07_TOTAL
None
3
Month by 
month
One stack per month, one 
block per sealed can. Dashed 
line is the goal. Goal met: red 
stack and a check. Not met: 
steel stack, no check. Short 
shows July and August only.
PS04_M1
PS04_M2
PS04_M3
None
4
Crew title
One of four, from the Crew 
titles table, lower left. Never 
shows the share itself.†
PS07_T1 to T4
(T3 shown)
None
5
Sorted right
right / (right + wrong) over the 
whole season, to a whole 
percent.
PS06_RIGHT
None
6
Play again
Tap: PS-02, so they choose 
one or two again. Language 
kept, all counts back to zero. A 
new game, with its own 
season clock.
PS07_AGAIN
600 x 105
7
Language 
switch
Tap: every word on this screen 
changes at once. Same 
screen, and timers keep 
running. The check marks the 
language in use.
GL_LANG_EN
GL_LANG_ES
340 x 96
Crew titles
Cans / season goal
String ID
Title
Under 50%
PS07_T1
New Crew
50% up to 99%
PS07_T2
Line Crew
100% up to 124%
PS07_T3
Lead Crew
125% and up
PS07_T4
Record Crew
Season goal, Standard: 12 for one player, 24 for two. Short: 7 for one, 14 for 
two.
Where the numbers come from
Cans: 7 + 8 + 9 = 24. Goals: 6 + 8 + 10 = 24. That is 
100%, so Lead Crew.
Sorted right: 41 + 52 + 58 = 151 right. 4 + 7 + 12 = 23 
wrong. 151 / 174 = 87%.
September came in one can short and the crew still 
made the season.
If nobody touches
20 s, then PS-01. No PS-08 first: nothing is lost here, the 
game is over. Changing language does not add time.
Tap Play again and walk off: 20 s quiet on PS-02, 10 s 
on PS-08, then PS-01.

--- page 10 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-08 Still There, over PS-05
GD-04.10
10 of 12
IN
From PS-02: 20 s with no touch.  From PS-05: 15 s with no touch at any station.
OUT
Touch anywhere: back to PS-02 or PS-05, exactly where they were.  To PS-01: countdown reaches zero (10 s).
PS-08 Still There    Over PS-05. The August game on GD-04.07, after everyone let go at 0:21. Three seconds into the countdown
August
Time0:06
Cans5 / 8
Whole
Sauce
Feed
Tap to seal
Whole
Sauce
Feed
Still there?
7
Touch anywhere to keep going.
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
5
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Heading
Reading only.
PS08_HEAD
None
2
Countdown 
ring
Starts full at 10 and empties 
clockwise. The number in the 
middle counts 10 to 1. At zero: 
PS-01.
None
None
3
Line under 
the 
countdown
Reading only.
PS08_SUB
None
4
Frozen clock
Stops at the moment PS-08 
opens, here 0:06. It stays in 
view so they can see no time 
is being lost.†
None
None
5
Anywhere on 
the glass
Touch: PS-08 closes as the 
finger goes down.† That touch 
only closes it. It does not tap 
the can or button 
underneath.†
None
1920 x 1080
(whole 
screen)
The same thing over PS-02
How many on the line?
One player
Two players
Two players work as one crew.
English
Español
Still there?
7
Touch anywhere to keep going.
What stops, and what comes back
Over PS-05, all of it stops: month clock, belts, quiet counts. After a touch it 
all goes on from the same spot: clock, count, every tomato, every can, a 
stopped belt still stopped.
The quiet counts start again from zero: 15 s on PS-05, 20 s on PS-02.†
Over PS-02: the same two buttons, same language.
Language: the one already in use. There is no switch here.
It can come up more than once in a game. There is no limit.†
If nobody touches
10 s, then PS-01. The game is dropped, nothing is 
kept, and the language goes back to the starting one.
From the last touch: 25 s when it comes up over PS-
05, 30 s over PS-02.

--- page 11 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: PS-09 PIN pad and staff menu
GD-04.11
11 of 12
IN
From PS-01 only: hold the top left corner for 5 s.
OUT
To PS-01: Close, Restart game, third wrong PIN, or 60 s with no touch (PIN pad or menu).
PS-09 PIN pad    Two of four digits in
Enter PIN
1
2
3
4
5
6
7
8
9
0
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
1
2
3
4
PS-09 Staff menu    As it opens the first time, settings at their starting values
Staff menu
Volume
6
Attract sound
Starting language
English
Español
Season length
Standard (3 months)
Short (2 months)
Games played today
38
Restart game
Close
Changes save as you make them.
55.8 in.
top of
glass
29.0 in.
bottom
48 in.
reach line
y = 315
5
6
7
8
9
10
11
12
13
Number in the table
Touch area
Margin, 1.0 in. = 41 px
Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.
#
Item
What it does
String ID
Touch, px
1
Heading
Reading only.
PS09_PIN
None
2
Four dots
One turns solid per digit. The digits never show.
None
None
3
Keys 0 to 9
The fourth digit checks the PIN by itself. There is no Enter key.† 
Right: the menu. Wrong: dots clear and PS09_BAD shows here.
PS09_BAD
228 x 153 
each
4
Erase
Takes back the last digit.† A symbol, so it needs no copy.
None
228 x 153
After a wrong PIN
Enter PIN
Wrong PIN. Tries left: 2
PIN rules
Wrong once: tries left 2. Twice: 1. Third time: PS-01, no message. Three 
fresh tries at the next 5 s hold.†
No touch for 60 s, on the pad or the menu: PS-01. No Still There here.
The PIN itself is not on these sheets. Field Service sets it.†
#
Item
What it does
String ID
Touch, px
5
Heading
Staff screens are English only.
PS09_TITLE
None
6
Volume
0 to 10, one step per tap. Starts at 6. At 0 or 10 that key does 
nothing.† These two keys are above the reach line. Staff controls 
are exempt.
PS09_VOL
140 x 100 each
7
Attract sound
Off (left) or on (right). Starts off. Symbols, because the copy deck 
has no words for on and off.
PS09_ATT
504 x 100 each
8
Starting language
What PS-01 comes up in. Starts English.
PS09_LANG, 
GL_LANG_EN, 
GL_LANG_ES
504 x 100 each
9
Season length
Standard: July, August, September. Short: July, August, for field 
trip days. Starts Standard. Used from the next game on.
PS09_LEN, 
PS09_STD, 
PS09_SHORT
504 x 100 each
10
Games played today
Read only, sample number shown. Counts each time One player 
or Two players is tapped, and goes to 0 at midnight.†
PS09_COUNT
None
11
Restart game
Reloads the game to PS-01. Settings and the games count are 
kept.† Set 980 px (24 in.) away from Close.
PS09_RESTART
440 x 120
12
Close
To PS-01.
PS09_CLOSE
380 x 120
13
Line at the foot
There is no Save key. Each change is kept as it is made.
PS09_NOTE
None

--- page 12 of 12 ---
Twelfth Street Exhibit Works, Sacramento, CA
Client
Yolo Cannery & Field Museum
Job 26-041
Cannery Floor
Stage
60% Design
Rev
A
Date
9/22/2026
Drawn by
A. Yang
Sheet
Exhibit 3.4, Peak Season
Woodland, California
Peak Season: season clock
GD-04.12
12 of 12
IN
The clock starts with the first touch on PS-01.
OUT
It stops when PS-01 comes back, 20 s into PS-07.
Season clock    Every timed step from the first touch back to PS-01, with nobody tapping Skip, Next or Play again
Standard   3 months: July, August, September
PS-02
8 s
0:00
6
0:08
6
6
4
0:26
PS-05
The Line, July
45 s
0:30
6
4
1:21
PS-05
The Line, August
45 s
1:25
6
4
2:16
PS-05
The Line, September
45 s
2:20
6
PS-07
Season report
20 s
3:11
3:31
3:31
PS-03, 18 s
July, 55 s
August, 55 s
September, 55 s
Short   2 months: July, August
PS-02
8 s
0:00
6
0:08
6
6
4
0:26
PS-05
The Line, July
45 s
0:30
6
4
1:21
PS-05
The Line, August
45 s
1:25
6
PS-07
Season report
20 s
2:16
2:36
2:36
PS-03, 18 s
July, 55 s
August, 55 s
3:45 limit
PS-02 Players
PS-03 How to play, 3 steps
PS-04 Month card
PS-05 The Line
PS-06 Month tally
PS-07 Season report
Screen
Step
Seconds
Standard
Short
PS-02
Choose one or two
8 s
0:00 to 0:08
0:00 to 0:08
PS-03
How to play, step 1
6 s
0:08 to 0:14
0:08 to 0:14
PS-03
How to play, step 2
6 s
0:14 to 0:20
0:14 to 0:20
PS-03
How to play, step 3
6 s
0:20 to 0:26
0:20 to 0:26
PS-04
Month card, July
4 s
0:26 to 0:30
0:26 to 0:30
PS-05
The Line, July
45 s
0:30 to 1:15
0:30 to 1:15
PS-06
Month tally, July
6 s
1:15 to 1:21
1:15 to 1:21
PS-04
Month card, August
4 s
1:21 to 1:25
1:21 to 1:25
PS-05
The Line, August
45 s
1:25 to 2:10
1:25 to 2:10
PS-06
Month tally, August
6 s
2:10 to 2:16
2:10 to 2:16
PS-04
Month card, September
4 s
2:16 to 2:20
Not in Short
PS-05
The Line, September
45 s
2:20 to 3:05
Not in Short
PS-06
Month tally, September
6 s
3:05 to 3:11
Not in Short
PS-07
Season report
20 s
3:11 to 3:31
2:16 to 2:36
Total
First touch back to PS-01
All
3:31
2:36
Against the museum’s 3:45
Season
Total
Limit
Difference
Standard
3:31
3:45
0:14 to spare
Short
2:36
3:45
1:09 to spare
How it adds up
Standard: 8 + 18 + 3 x (4 + 45 + 6) + 20 = 211 s = 3:31.
Short: 8 + 18 + 2 x (4 + 45 + 6) + 20 = 156 s = 2:36.
One player and two players take the same time.
Skip and Next only make it shorter: up to 18 s for Skip, up to 6 s for 
each Next.
Seconds come from tuning v9, sheets Timers and Months.
What these totals leave out
The 8 s on PS-02 is a planning number from the greybox runs. Nothing 
cuts it off at 8. A Standard season stays inside 3:45 if they choose within 
22 s.
Still There stops the clock. Each time it opens during play it can add up to 
10 s. A Standard season has room for one of those, not two.
A slow start: a group that lets Still There come up on PS-02 and then 
plays a full Standard season will run past 3:45. Short has room for it.
Play again starts a new game and a new clock.
```

## GD-04\_PeakSeason\_Screens\_RevA.pptx

[Open the file](output/GD-04_PeakSeason_Screens_RevA.pptx) · PowerPoint slides, 2.9 MB

**Slide 1**

Peak Season: gameplay flowchart

GD-04.01

1 of 12

IN

From power-up: the PC starts the game on PS-01.† A visitor’s game starts with the first touch on PS-01.

OUT

Every path ends on PS-01. From any visitor screen it gets there by itself if nobody touches: 50 s at the longest.

Gameplay flowchart    The whole game, with Still There and the staff menu. Little pictures are the screens on sheets GD-04.02 to GD-04.11.

PS-01

Attract

PS-02

Players

PS-03

How to play

PS-04

Month card

PS-05

The Line

PS-06

Month tally

Touch anywhere

One player or Two players

Skip

18 s (3 steps of 6 s)

4 s

Clock at 0:00 (45 s)

Next

6 s

More months to go?

Yes: next month. Standard is July, August, September. Short is July, August.

No: that was the last month

PS-07

Season report

Play again: straight back to PS-02, language kept

PS-08

Still There?

20 s, no touch

Touch anywhere: back exactly where they were

PS-08

Still There?

15 s, no touch

Touch: back

Countdown reaches zero (10 s)

20 s

PS-05  
One belt stopped  
Two players only. The clock and the other station keep going.

Tap that station

One quiet 15 s, other playing

Staff only: hold the top left corner of PS-01 for 5 s

PS-09

PIN pad

PS-09

Staff menu

4 digits

PIN right?

Yes

No

Third wrong PIN?

No: try again

Yes

60 s, no touch

Close, or Restart game

60 s with no touch leaves the PIN pad too

Symbols

Screen

Decision

Overlay on another screen

Visitor touch

Timer or system

Staff only

When somebody wanders off

No touch means no finger going down, moving or lifting anywhere on the glass. A bag or hand resting still does not count.† Any touch, the language switch included, starts the quiet count on PS-02 and PS-05 over.†  
Timed screens (PS-03, 04, 06, 07) run out by themselves. Touching them does not add time.  
Time to PS-01 after the last touch: PS-02 30 s.  PS-03 47 s.  PS-04 29 s.  PS-05 25 s in mid-month, 50 s at most if the month ends first.  PS-06 35 s, or 26 s after the last month.  PS-07 20 s.  
At 0:00 the month ends even if a quiet count runs out at the same moment.†  
† Set on this sheet, not in the 9/16 notes or GD-01.

---

**Slide 2**

Peak Season: PS-01 Attract

GD-04.02

2 of 12

IN

From PS-07 after 20 s.  From PS-08 when the countdown reaches zero.  From PS-09: Close, Restart game, third wrong PIN, or 60 s with no touch.

OUT

To PS-02: touch anywhere, when the finger lifts.  To PS-09: hold the top left corner 5 s (staff).  No touch: loops every 30 s.

PS-01 Attract    The end of the 30-second loop, with everything on screen

Peak Season

The tomatoes are coming in. Can you keep up?

Touch to start

English

Español

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

6

7

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Title | Comes up last in each loop. | PS01\_TITLE | None |
| 2 | Line under title | Comes up with the title. | PS01\_TAG | None |
| 3 | Start prompt | On screen the whole loop. It is a sign, not a button: a touch anywhere on the glass goes to PS-02. It fires when the finger lifts. | PS01\_START | 1920 x 1080<br>(whole screen) |
| 4 | Language switch | Tap: every word changes at once and we stay on PS-01. A tap here never starts a game. The check marks the language in use. | GL\_LANG\_EN<br>GL\_LANG\_ES | 340 x 96 |
| 5 | Staff corner (hidden) | Hold 5 s: the PIN pad opens with the finger still down, and lifting it does nothing more. Let go sooner and it is an ordinary touch: PS-02. | None | 160 x 160<br>(staff, above reach line) |
| 6 | Truck | Rolls in from the left and stops. | None | None |
| 7 | Tomatoes and belt | All four kinds tumble onto the belt and ride off to the right. Nothing here can be dragged. | None | None |

Sizes used on every screen

| From the standards, rev 7 | On the glass | On the canvas |
|---|---|---|
| Scale | 1.0 in. | 40.3 px |
| Reach line, top of touch area | 48 in. | y = 315 or lower down |
| Fixed button, smallest | 2.0 x 2.0 in. | 81 x 81 |
| Dragged or moving, smallest | 3.0 x 3.0 in. | 121 x 121 |
| Gap between touch areas | 0.5 in. | 21 |
| Margin to edge of glass | 1.0 in. | 41 |
| Labels, body copy | 0.35 in. capitals | Roboto at 20 px |
| Headings, clock, scores | 0.75 in. capitals | Roboto at 43 px |

The glass is 47.6 in. wide and 1920 px across. Its top edge is 55.8 in. above the floor (3.4-A2 rev B), so the 48 in. line is 7.8 in. down, 315 px.  
Pixels are measured from the top left corner of the canvas.

The 30-second loop

Touch to start

English

Español

0 to 8 s: truck rolls in†

Touch to start

English

Español

8 to 20 s: tomatoes tumble†

Peak Season

The tomatoes are coming in. Can you keep up?

Touch to start

English

Español

20 to 30 s: title comes up†

The start prompt and the language switch are on in all three.

If nobody touches

The loop starts over every 30 s, all day.  
Language: goes back to the starting language every time PS-01 comes up, from any screen.  
Switched here, then walked off: after 30 s with no touch the words go back to the starting language.†  
Sound: only if Attract sound is on in the staff menu. It starts off. Nothing in the loop depends on it.

---

**Slide 3**

Peak Season: PS-02 Players

GD-04.03

3 of 12

IN

From PS-01: touch anywhere.  From PS-07: Play again, language kept.  From PS-08: touch anywhere.

OUT

To PS-03: One player or Two players.  To PS-08: 20 s with no touch, then PS-01 if its 10 s countdown runs out.

PS-02 Players    The first choice

How many on the line?

One player

Two players

Two players work as one crew.

English

Español

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Heading | Reading only. | PS02\_HEAD | None |
| 2 | One player | Goes to PS-03. Sets a one-player game: one station in the middle of PS-05 and the one-player goals. | PS02\_ONE | 780 x 440 |
| 3 | Two players | Goes to PS-03. Sets a two-player game: both stations on PS-05, one shared goal. Same size as One player. | PS02\_TWO | 780 x 440 |
| 4 | Line under Two players | Reading only. | PS02\_SUB | None |
| 5 | Language switch | Tap: every word on this screen changes at once. Same screen. Like any touch, it starts the 20 s quiet count over.† The check marks the language in use. | GL\_LANG\_EN<br>GL\_LANG\_ES | 340 x 96 |

What the choice sets

August

Time

0:15

Cans

3 / 4

Whole

Sauce

Feed

One player: goals 3, 4, 5

August

Time

0:21

Cans

5 / 8

Whole

Sauce

Feed

Tap to seal

Whole

Sauce

Feed

Two players: goals 6, 8, 10

How the buttons act

Fire when the finger lifts inside the button. Slide off it and nothing happens.†  
If both are pressed together, the first one lifted wins.†  
Touches anywhere else do nothing but start the 20 s count over.†

If nobody touches

20 s: PS-08 opens over this screen, dimmed.  
10 s more: PS-01.  
They come back in time: this screen again, and the 20 s count starts over.  
Last touch to PS-01: 30 s.

---

**Slide 4**

Peak Season: PS-03 How to play, English and Spanish

GD-04.04

4 of 12

IN

From PS-02: One player or Two players.

OUT

To PS-04 (July): Skip, or 18 s.  No touch: the same 18 s, so the screen never waits.

PS-03 How to play    English, first 6 seconds: step 1 lit

How to play

1

Drag each tomato to the right chute.

Firm and red: Whole

Split or soft: Sauce

Green or moldy: Feed

2

Four tomatoes fill a can. Tap it to seal it.

3

Seal enough cans before the month runs out.

0:21

Skip

English

Español

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

6

7

PS-03 How to play    Spanish, seconds 6 to 12: step 2 lit

Cómo se juega

1

Arrastra cada tomate a la tolva correcta.

Firme y rojo: Entero

Abierto o blando: Salsa

Verde o con moho: Forraje

2

Cuatro tomates llenan una lata. Tócala para sellarla.

3

Sella suficientes latas antes de que termine el mes.

0:21

Omitir

English

Español

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

6

7

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Heading | Reading only. On for all three steps. | PS03\_HEAD | None |
| 2 | Step 1 | Lit 0 to 6 s: mustard frame and a mustard number. The unlit steps stay readable the whole time, so a fast reader can look ahead. | PS03\_S1 | None |
| 3 | Which tomato goes where | Tomato, words and chute mark on one line each: circle Whole, drop Sauce, X Feed. Same marks as the chutes on PS-05. | PS03\_S1W, PS03\_S1S, PS03\_S1F | None |
| 4 | Step 2 | Lit 6 to 12 s. | PS03\_S2 | None |
| 5 | Step 3 | Lit 12 to 18 s. The clock and cans are a sample picture and do not change with the number of players.† PS03\_S3 is the longest line in the game. | PS03\_S3 | None |
| 6 | Skip | Tap: straight to PS-04, not to the next step. Either player can tap it, and one tap is enough for both. | PS03\_SKIP | 320 x 96 |
| 7 | Language switch | Tap: every word changes at once. The lit step and its 6 s keep going. | GL\_LANG\_EN, GL\_LANG\_ES | 340 x 96 |

If nobody touches

Step 1, step 2, step 3, then PS-04. Never asks Still There, because it is not waiting for anyone.  
Everybody left: 18 s here, 4 s on PS-04, 15 s quiet on PS-05, 10 s on PS-08, then PS-01. That is 47 s from the last touch.

Room for Spanish

Every text box holds the English line plus 30%, or twice its length at 20 letters or fewer. Month boxes fit Septiembre, the longest name. Both languages use the same boxes and the same type size.  
The three chute lines wrap to two lines in both languages. Keep the break before the chute name where it fits.†

Other touches

Dragging the pictured tomatoes or tapping the pictured can does nothing. They are not live here.

---

**Slide 5**

Peak Season: PS-04 Month card

GD-04.05

5 of 12

IN

From PS-03: Skip, or 18 s (July).  From PS-06: Next, or 6 s, when there are more months to go (August, September).

OUT

To PS-05 after 4 s, with a touch or without one.

PS-04 Month card    July, two players

July

Goal: 6 cans

The first trucks roll in.

English

Español

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Month | The month about to start. | PS04\_M1<br>PS04\_M2<br>PS04\_M3 | None |
| 2 | Goal | The goal for this month and this number of players. {n} comes from tuning sheet Months, rows 15 and 16. | PS04\_GOAL | None |
| 3 | Cans to fill | One empty can for each can in the goal, so the number can be seen without reading.† They sit on one line at any goal from 3 to 10. | None | None |
| 4 | What is new | One line, different each month. The card has room for two lines at this size. | PS04\_N1<br>PS04\_N2<br>PS04\_N3 | None |
| 5 | Language switch | Tap: every word on this screen changes at once. Same screen, and timers keep running. The check marks the language in use. | GL\_LANG\_EN<br>GL\_LANG\_ES | 340 x 96 |

What goes on the card

| Month | One player | Two players | What is new |
|---|---|---|---|
| July | 3 cans | 6 cans | The first trucks roll in. |
| August | 4 cans | 8 cans | Peak harvest. The belt speeds up, and watch for mold. |
| September | 5 cans | 10 cans | Last loads. More split tomatoes, so more sauce. |

A Short season stops after August, so the September card never shows.

If nobody touches

4 s, then the belts start. The screen never waits.  
Everybody left: 4 s here, 15 s quiet on PS-05, 10 s on PS-08, then PS-01: 29 s.

Other touches

Nothing here to tap but the language switch. Taps on the card do nothing and do not shorten the 4 s.  
Changing language keeps the 4 s running.

---

**Slide 6**

Peak Season: PS-05 The Line, one player

GD-04.06

6 of 12

IN

From PS-04 after 4 s.  From PS-08: touch anywhere, back exactly where they were.

OUT

To PS-06: clock reaches 0:00.  To PS-08: 15 s with no touch, then PS-01 if its 10 s countdown runs out.  There is no pause button and no quit button.

PS-05 The Line, one player    August, 0:15 left, 3 of 4 cans. One more ripe tomato fills the can, and sealing it makes the goal

August

Time

0:15

Cans

3 / 4

Whole

Sauce

Feed

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

6

7

8

9

10

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Month | Reading only. | PS04\_M1 to M3 | None |
| 2 | Clock | 45 s down to 0:00. Pulses for the last ten seconds. | PS05\_TIME | None |
| 3 | Cans sealed / goal | Goes up by one at each seal. Keeps counting past the goal, and play goes on to 0:00. | PS05\_CANS | None |
| 4 | Belt | Runs left to right. A tomato that reaches the right end is missed. The month deals its exact set in shuffled order. | None | None |
| 5 | Tomato | Drag or flick. It can be picked up once its whole touch area is inside the station.† Let go anywhere but a chute and it goes back to its place. | None | 140 x 140 |
| 6 | Its place on the belt | Keeps moving while the tomato is in hand. If it has gone off the end when they let go, the tomato is missed.† | None | None |
| 7 | Chutes: Whole, Sauce, Feed | The spot under the finger decides which chute.† A right tomato drops in and the can fills one step. Feed takes green and moldy, never fills and never blocks. | PS05\_W<br>PS05\_S<br>PS05\_F | 280 x 184<br>each (let go here) |
| 8 | Can | Four right tomatoes fill it. Tap a full can to seal it. Taps on a can that is not full do nothing.† | PS05\_SEAL | 280 x 300<br>each |
| 9 | Four dots | One turns solid for each tomato in the can.† | None | None |
| 10 | Feed bin | Art only. It bumps when a tomato lands.† | None | None |

If nobody touches

15 s: clock and belt freeze, PS-08 opens. 10 s more: PS-01. Last touch to PS-01: 25 s. If the month runs out first it is longer, 50 s at most (GD-04.01).

What you hear is also on screen

| Moment | Sound | On screen |
|---|---|---|
| Right tomato | Soft thud | Can fills one step |
| Wrong tomato | Buzzer | Chute shakes, Wrong chute |
| Can full | Rattle | Can bounces, Tap to seal |
| Can sealed | Lid clank | Lid drops, count goes up |
| Ten seconds left | Whistle | Clock pulses |
| Month over | Long whistle | Belts stop, then PS-06 |

A. Can full, tap to seal

Tap to seal

The can rattles and bounces until it is tapped. Lid drops, can rolls off, an empty one takes its place, count goes up by one. A part-filled can at 0:00 does not count.

B. Wrong chute

Wrong chute

1 s. Chute shakes, buzzer, PS05\_WRONG. The tomato is thrown out and takes one good tomato with it, if there is one. In Feed it is just lost. A full can never loses one.

C. Chute blocked

Seal this can first

Full can, right tomato: it bounces back to its place and PS05\_FULL shows for 1 s.† Not counted as wrong. A wrong tomato still gets PS05\_WRONG.

D. Telling tomatoes apart

Whole

Sauce

Feed

Feed

Proposed

For Tiffany, open: ripe and green are the same shape, so today they differ by color alone. Standards section 5 does not allow that, and Whole or Feed hangs on it. Proposed: stripes on the green one, in the final art. The sprites on these sheets are unchanged.

---

**Slide 7**

Peak Season: PS-05 The Line, two players

GD-04.07

7 of 12

IN

From PS-04 after 4 s.  From PS-08: touch anywhere, back exactly where they were.

OUT

To PS-06: clock reaches 0:00.  To PS-08: 15 s with no touch at either station, then PS-01 if its 10 s countdown runs out.

PS-05 The Line, two players    August, 0:21 left, 5 of 8 cans. Left player has a full can waiting. Right player is taking a green one to Feed

August

Time

0:21

Cans

5 / 8

Whole

Sauce

Feed

Tap to seal

Whole

Sauce

Feed

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

6

7

8

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Month | Reading only. The whole strip is above the reach line and takes no touches. | PS04\_M1 to M3 | None |
| 2 | Clock | One clock for both. Pulses for the last ten seconds. | PS05\_TIME | None |
| 3 | Cans sealed / goal | Both stations added together, against one shared goal. | PS05\_CANS | None |
| 4 | Left station | Same build and size as the one-player station, with its left edge at x = 41. Nothing crosses to the other station. | Same as GD-04.06 | Same as GD-04.06 |
| 5 | Right station | The same again, with its left edge at x = 979. The gap between them is 38 px. | Same as GD-04.06 | Same as GD-04.06 |
| 6 | Full can waiting | Blocks this chute, at this station only, until someone taps it. Either player can.† | PS05\_SEAL | 280 x 300 |
| 7 | Tomato in hand | Drags at the two stations work at the same time. Each finger holds one tomato.† Let go over the other station and it goes back to its place. | None | 140 x 140 |
| 8 | Its place on the belt | Keeps moving, same as one player. | None | None |

One belt stopped

Whole

Sauce

Feed

Tap to start your belt

If somebody walks away

| If | Then |
|---|---|
| One station quiet 15 s, other playing | That belt stops and PS05\_WAKE shows over it. Everything else keeps going, and the goal stays 8. |
| Tap anywhere in that station | Touch area 892 x 715. Its belt starts again from where it stopped. That tap does nothing else.† |
| Month ends, belt still stopped | PS-06 as usual. The next month opens with that belt stopped and empty, until somebody taps. |
| Both quiet 15 s | Clock and both belts freeze and PS-08 opens. 10 s more with no touch: PS-01. A touch in time brings everything back, and a stopped belt is still stopped. |
| Tomatoes on a stopped belt | Left there at 0:00 they count as missed. Ones not yet dealt do not count.† |

Belt speed, every station

| Month | One every | Crosses in | Speed | Spacing | Tomatoes |
|---|---|---|---|---|---|
| July | 1.6 s | 6.5 s | 138 px/s | 222 px | 25 |
| August | 1.2 s | 6.0 s | 150 px/s | 180 px | 33 |
| September | 1.0 s | 5.5 s | 164 px/s | 164 px | 40 |

Belt length 900 px. Speed and spacing follow from tuning v9; change them there, not here.  
Even in September the 140 px touch areas stay 24 px apart, over the 0.5 in. (21 px) the standards ask for.  
Who is quiet: a touch belongs to the station it lands in. Touches outside both count for the whole screen only.†

---

**Slide 8**

Peak Season: PS-06 Month tally

GD-04.08

8 of 12

IN

From PS-05: clock reaches 0:00.

OUT

Next, or 6 s: to PS-04 for the next month, or to PS-07 after the last month (September in Standard, August in Short).

PS-06 Month tally    July, two players, goal met. Numbers from greybox run 14

July goal met!

Cans sealed

7 / 6

Sorted right

91%

Missed

5

Next

English

Español

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

6

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Heading | Goal met (cans equal or over the goal): green band and a check, PS06\_MET. Not met: steel band, no check, PS06\_NOT. {month} is the month name. | PS06\_MET<br>PS06\_NOT | None |
| 2 | Cans sealed | Sealed / goal for the month. Both stations added together. | PS06\_CANS | None |
| 3 | Sorted right | right / (right + wrong), to a whole percent. Missed tomatoes do not count in it. | PS06\_RIGHT | None |
| 4 | Missed | Went off the end, or still on a belt at 0:00. | PS06\_MISSED | None |
| 5 | Next | Tap: goes on at once. Either player can tap it. | PS06\_NEXT | 400 x 117 |
| 6 | Language switch | Tap: every word on this screen changes at once. Same screen, and timers keep running. The check marks the language in use. | GL\_LANG\_EN<br>GL\_LANG\_ES | 340 x 96 |

Goal not met

That's July. Nice work.

Cans sealed

5 / 6

Sorted right

82%

Missed

12

Next

English

Español

Where the numbers come from

Above, run 14, July: 5 Whole + 2 Sauce = 7 cans, goal 6. 41 right, 4 wrong: 41 / 45 = 91%. 5 missed.  
At left, run 11, July: 4 + 1 = 5 cans, goal 6. 31 right, 7 wrong: 82%. 12 missed.  
Nothing sorted all month: show 0%.†  
Spanish: the month name goes in lower case inside PS06\_MET and PS06\_NOT (julio, not Julio).

If nobody touches

6 s, then the next month or the season report. The screen never waits. Changing language does not restart the 6 s.  
Everybody left, more months to go: 6 s here, 4 s on PS-04, 15 s quiet on PS-05, 10 s on PS-08, then PS-01: 35 s.  
Everybody left, last month: 6 s here, 20 s on PS-07, then PS-01. That is 26 s.  
A missed goal goes on to the next month exactly like a met one.

---

**Slide 9**

Peak Season: PS-07 Season report

GD-04.09

9 of 12

IN

From PS-06 after the last month: Next, or 6 s.

OUT

To PS-02: Play again, language kept.  To PS-01 after 20 s, and the language goes back to the starting one.

PS-07 Season report    Standard season, two players. Numbers from greybox run 14

Season report

24 cans this season

7 / 6

July

8 / 8

August

9 / 10

September

Lead Crew

87%

Sorted right

Play again

English

Español

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

6

7

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Heading | Reading only. | PS07\_HEAD | None |
| 2 | Season cans | All months added up, both stations. | PS07\_TOTAL | None |
| 3 | Month by month | One stack per month, one block per sealed can. Dashed line is the goal. Goal met: red stack and a check. Not met: steel stack, no check. Short shows July and August only. | PS04\_M1<br>PS04\_M2<br>PS04\_M3 | None |
| 4 | Crew title | One of four, from the Crew titles table, lower left. Never shows the share itself.† | PS07\_T1 to T4<br>(T3 shown) | None |
| 5 | Sorted right | right / (right + wrong) over the whole season, to a whole percent. | PS06\_RIGHT | None |
| 6 | Play again | Tap: PS-02, so they choose one or two again. Language kept, all counts back to zero. A new game, with its own season clock. | PS07\_AGAIN | 600 x 105 |
| 7 | Language switch | Tap: every word on this screen changes at once. Same screen, and timers keep running. The check marks the language in use. | GL\_LANG\_EN<br>GL\_LANG\_ES | 340 x 96 |

Crew titles

| Cans / season goal | String ID | Title |
|---|---|---|
| Under 50% | PS07\_T1 | New Crew |
| 50% up to 99% | PS07\_T2 | Line Crew |
| 100% up to 124% | PS07\_T3 | Lead Crew |
| 125% and up | PS07\_T4 | Record Crew |

Season goal, Standard: 12 for one player, 24 for two. Short: 7 for one, 14 for two.

Where the numbers come from

Cans: 7 + 8 + 9 = 24. Goals: 6 + 8 + 10 = 24. That is 100%, so Lead Crew.  
Sorted right: 41 + 52 + 58 = 151 right. 4 + 7 + 12 = 23 wrong. 151 / 174 = 87%.  
September came in one can short and the crew still made the season.

If nobody touches

20 s, then PS-01. No PS-08 first: nothing is lost here, the game is over. Changing language does not add time.  
Tap Play again and walk off: 20 s quiet on PS-02, 10 s on PS-08, then PS-01.

---

**Slide 10**

Peak Season: PS-08 Still There, over PS-05

GD-04.10

10 of 12

IN

From PS-02: 20 s with no touch.  From PS-05: 15 s with no touch at any station.

OUT

Touch anywhere: back to PS-02 or PS-05, exactly where they were.  To PS-01: countdown reaches zero (10 s).

PS-08 Still There    Over PS-05. The August game on GD-04.07, after everyone let go at 0:21. Three seconds into the countdown

August

Time

0:06

Cans

5 / 8

Whole

Sauce

Feed

Tap to seal

Whole

Sauce

Feed

Still there?

7

Touch anywhere to keep going.

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

5

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Heading | Reading only. | PS08\_HEAD | None |
| 2 | Countdown ring | Starts full at 10 and empties clockwise. The number in the middle counts 10 to 1. At zero: PS-01. | None | None |
| 3 | Line under the countdown | Reading only. | PS08\_SUB | None |
| 4 | Frozen clock | Stops at the moment PS-08 opens, here 0:06. It stays in view so they can see no time is being lost.† | None | None |
| 5 | Anywhere on the glass | Touch: PS-08 closes as the finger goes down.† That touch only closes it. It does not tap the can or button underneath.† | None | 1920 x 1080<br>(whole screen) |

The same thing over PS-02

How many on the line?

One player

Two players

Two players work as one crew.

English

Español

Still there?

7

Touch anywhere to keep going.

What stops, and what comes back

Over PS-05, all of it stops: month clock, belts, quiet counts. After a touch it all goes on from the same spot: clock, count, every tomato, every can, a stopped belt still stopped.  
The quiet counts start again from zero: 15 s on PS-05, 20 s on PS-02.†  
Over PS-02: the same two buttons, same language.  
Language: the one already in use. There is no switch here.  
It can come up more than once in a game. There is no limit.†

If nobody touches

10 s, then PS-01. The game is dropped, nothing is kept, and the language goes back to the starting one.  
From the last touch: 25 s when it comes up over PS-05, 30 s over PS-02.

---

**Slide 11**

Peak Season: PS-09 PIN pad and staff menu

GD-04.11

11 of 12

IN

From PS-01 only: hold the top left corner for 5 s.

OUT

To PS-01: Close, Restart game, third wrong PIN, or 60 s with no touch (PIN pad or menu).

PS-09 PIN pad    Two of four digits in

Enter PIN

1

2

3

4

5

6

7

8

9

0

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

1

2

3

4

PS-09 Staff menu    As it opens the first time, settings at their starting values

Staff menu

Volume

6

Attract sound

Starting language

English

Español

Season length

Standard (3 months)

Short (2 months)

Games played today

38

Restart game

Close

Changes save as you make them.

55.8 in.  
top of  
glass

29.0 in.  
bottom

48 in.  
reach line  
y = 315

5

6

7

8

9

10

11

12

13

Number in the table

Touch area

Margin, 1.0 in. = 41 px

Purple is not in the game.  † = set on this sheet, not in the 9/16 notes or GD-01.

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 1 | Heading | Reading only. | PS09\_PIN | None |
| 2 | Four dots | One turns solid per digit. The digits never show. | None | None |
| 3 | Keys 0 to 9 | The fourth digit checks the PIN by itself. There is no Enter key.† Right: the menu. Wrong: dots clear and PS09\_BAD shows here. | PS09\_BAD | 228 x 153 each |
| 4 | Erase | Takes back the last digit.† A symbol, so it needs no copy. | None | 228 x 153 |

After a wrong PIN

Enter PIN

Wrong PIN. Tries left: 2

PIN rules

Wrong once: tries left 2. Twice: 1. Third time: PS-01, no message. Three fresh tries at the next 5 s hold.†  
No touch for 60 s, on the pad or the menu: PS-01. No Still There here.  
The PIN itself is not on these sheets. Field Service sets it.†

| # | Item | What it does | String ID | Touch, px |
|---|---|---|---|---|
| 5 | Heading | Staff screens are English only. | PS09\_TITLE | None |
| 6 | Volume | 0 to 10, one step per tap. Starts at 6. At 0 or 10 that key does nothing.† These two keys are above the reach line. Staff controls are exempt. | PS09\_VOL | 140 x 100 each |
| 7 | Attract sound | Off (left) or on (right). Starts off. Symbols, because the copy deck has no words for on and off. | PS09\_ATT | 504 x 100 each |
| 8 | Starting language | What PS-01 comes up in. Starts English. | PS09\_LANG, GL\_LANG\_EN, GL\_LANG\_ES | 504 x 100 each |
| 9 | Season length | Standard: July, August, September. Short: July, August, for field trip days. Starts Standard. Used from the next game on. | PS09\_LEN, PS09\_STD, PS09\_SHORT | 504 x 100 each |
| 10 | Games played today | Read only, sample number shown. Counts each time One player or Two players is tapped, and goes to 0 at midnight.† | PS09\_COUNT | None |
| 11 | Restart game | Reloads the game to PS-01. Settings and the games count are kept.† Set 980 px (24 in.) away from Close. | PS09\_RESTART | 440 x 120 |
| 12 | Close | To PS-01. | PS09\_CLOSE | 380 x 120 |
| 13 | Line at the foot | There is no Save key. Each change is kept as it is made. | PS09\_NOTE | None |

---

**Slide 12**

Peak Season: season clock

GD-04.12

12 of 12

IN

The clock starts with the first touch on PS-01.

OUT

It stops when PS-01 comes back, 20 s into PS-07.

Season clock    Every timed step from the first touch back to PS-01, with nobody tapping Skip, Next or Play again

Standard   3 months: July, August, September

PS-02  
8 s

0:00

6

0:08

6

6

4

0:26

PS-05  
The Line, July  
45 s

0:30

6

4

1:21

PS-05  
The Line, August  
45 s

1:25

6

4

2:16

PS-05  
The Line, September  
45 s

2:20

6

PS-07  
Season report  
20 s

3:11

3:31

3:31

PS-03, 18 s

July, 55 s

August, 55 s

September, 55 s

Short   2 months: July, August

PS-02  
8 s

0:00

6

0:08

6

6

4

0:26

PS-05  
The Line, July  
45 s

0:30

6

4

1:21

PS-05  
The Line, August  
45 s

1:25

6

PS-07  
Season report  
20 s

2:16

2:36

2:36

PS-03, 18 s

July, 55 s

August, 55 s

3:45 limit

PS-02 Players

PS-03 How to play, 3 steps

PS-04 Month card

PS-05 The Line

PS-06 Month tally

PS-07 Season report

| Screen | Step | Seconds | Standard | Short |
|---|---|---|---|---|
| PS-02 | Choose one or two | 8 s | 0:00 to 0:08 | 0:00 to 0:08 |
| PS-03 | How to play, step 1 | 6 s | 0:08 to 0:14 | 0:08 to 0:14 |
| PS-03 | How to play, step 2 | 6 s | 0:14 to 0:20 | 0:14 to 0:20 |
| PS-03 | How to play, step 3 | 6 s | 0:20 to 0:26 | 0:20 to 0:26 |
| PS-04 | Month card, July | 4 s | 0:26 to 0:30 | 0:26 to 0:30 |
| PS-05 | The Line, July | 45 s | 0:30 to 1:15 | 0:30 to 1:15 |
| PS-06 | Month tally, July | 6 s | 1:15 to 1:21 | 1:15 to 1:21 |
| PS-04 | Month card, August | 4 s | 1:21 to 1:25 | 1:21 to 1:25 |
| PS-05 | The Line, August | 45 s | 1:25 to 2:10 | 1:25 to 2:10 |
| PS-06 | Month tally, August | 6 s | 2:10 to 2:16 | 2:10 to 2:16 |
| PS-04 | Month card, September | 4 s | 2:16 to 2:20 | Not in Short |
| PS-05 | The Line, September | 45 s | 2:20 to 3:05 | Not in Short |
| PS-06 | Month tally, September | 6 s | 3:05 to 3:11 | Not in Short |
| PS-07 | Season report | 20 s | 3:11 to 3:31 | 2:16 to 2:36 |
| Total | First touch back to PS-01 | All | 3:31 | 2:36 |

Against the museum’s 3:45

| Season | Total | Limit | Difference |
|---|---|---|---|
| Standard | 3:31 | 3:45 | 0:14 to spare |
| Short | 2:36 | 3:45 | 1:09 to spare |

How it adds up

Standard: 8 + 18 + 3 x (4 + 45 + 6) + 20 = 211 s = 3:31.  
Short: 8 + 18 + 2 x (4 + 45 + 6) + 20 = 156 s = 2:36.  
One player and two players take the same time.  
Skip and Next only make it shorter: up to 18 s for Skip, up to 6 s for each Next.  
Seconds come from tuning v9, sheets Timers and Months.

What these totals leave out

The 8 s on PS-02 is a planning number from the greybox runs. Nothing cuts it off at 8. A Standard season stays inside 3:45 if they choose within 22 s.  
Still There stops the clock. Each time it opens during play it can add up to 10 s. A Standard season has room for one of those, not two.  
A slow start: a group that lets Still There come up on PS-02 and then plays a full Standard season will run past 3:45. Short has room for it.  
Play again starts a new game and a new clock.
