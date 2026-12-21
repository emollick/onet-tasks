# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Ghost\_Roundup\_rules\_and\_screens\_v1.3.docx

[Open the file](inputs/Ghost_Roundup_rules_and_screens_v1.3.docx) · Word document, 39 KB

Game rules and screen content, v1.3 \| Justin Perry, Games \| August 5, 2026

Seasonal lane game for all 31 centers, September 25 to November 1. Replaces Pirate Plunder in the fall slot. Families and birthday parties are who it is for; most groups have at least one child under ten and one adult who has not bowled in years.

#### 1. How it plays

The manor is full of ghosts. Bowlers go through its eight rooms, one room per turn, two balls per room, and catch ghosts by knocking down pins. Up to six bowlers on a lane. A six-bowler game takes about 40 minutes.

Each room has a pin target. There is a lower target for Junior bowlers.

| Room  | Name        | Regular target | Junior target | Ghosts |
|-------|-------------|----------------|---------------|--------|
| **1** | Front Porch | 5              | 3             | Normal |
| **2** | Parlor      | 6              | 4             | Normal |
| **3** | Kitchen     | 6              | 4             | Normal |
| **4** | Library     | 7              | 4             | Normal |
| **5** | Cellar      | 7              | 5             | Normal |
| **6** | Ballroom    | 8              | 5             | Normal |
| **7** | Nursery     | 8              | 6             | Normal |
| **8** | Attic       | 7              | 5             | Double |

What a turn is worth:

| Outcome        | When                                                         | Ghosts | In the Attic | Character    | Line on the overhead                       |
|----------------|--------------------------------------------------------------|--------|--------------|--------------|--------------------------------------------|
| **Strike**     | All 10 on ball 1                                             | 3      | 6            | ghost-party  | Strike! {g} ghosts caught                  |
| **Spare**      | All 10 by ball 2                                             | 2      | 4            | ghost-caught | Spare! {g} ghosts caught                   |
| **Target met** | Both balls add up to the target or more, pins still standing | 1      | 2            | ghost-caught | Got one! {g} ghost caught                  |
| **Missed**     | Below the target after both balls                            | 0      | 0            | ghost-away   | That one slipped away. No ghosts this turn |

- A turn is worth one outcome only, the best one that applies. Nothing carries into the next room and there are no extra balls in room 8.

- **Most ghosts wins.** Tied on ghosts: more total pins over the eight rooms goes ahead. Tied on both: they share the place.

- Level (Regular or Junior) and bumpers are separate settings. Junior turns bumpers on to begin with, but a Junior can play without them.

#### 2. Sample game

Use lane14_sample_game.csv for every screen so they all tell the same story. It is game 3 from the August 1 test at Pineville, lane 14: six bowlers, 48 turns, one row per turn. The file is raw throws. The engine does ghosts and totals at run time, so work those out from the tables above. A 10 in ball1 is a strike and ball2 is blank. Pins are numbered the usual way, 1 at the front, 7-8-9-10 across the back.

#### 3. The five screens

##### OH1 Play (overhead)

**Moment shown:** turn 28. Room 5, Priya is up and has thrown ball 1, ball 2 not thrown yet. Marcus, Theo and Abuela Rosa have finished room 5; Maximiliano and JJ have not.

- Whose turn it is, and who is next

- Which room they are in, and how far through the eight they are

- What this bowler needs: pins to catch a ghost, pins to clear for the better catch

- Which pins are still standing

- For every bowler: ghost total so far, and what they caught in each finished room

##### OH2 Ghost caught (overhead)

**Moment shown:** straight after, same turn. Priya throws ball 2 and the row in the file is complete.

- Outcome, ghosts caught, and the character

- Her new total in place, with the other five totals still readable

- If the catch puts a bowler alone in first on ghosts, the extra line "{name} takes the lead"

- Runs 3 seconds, then the next bowler comes up

- The same layout carries all four outcomes. The game swaps the character and the line, so it has to hold the longest line as well

##### OH3 Final standings (overhead)

**Moment shown:** after turn 48.

- Winner first, then everyone in order, with ghosts and total pins

- Where a tie was settled on pins, people should be able to see that it was

- The lane total: "Lane 14 caught {n} ghosts"

- Stays up until someone starts another game, so it is what ends up in the birthday photos

##### CN1 Setup (console)

**Moment shown:** the same six bowlers entered, in order, with their levels and bumpers as in the file, ready to start.

- For each bowler: place in the order, name, Regular or Junior, bumpers on or off

- Add bowler. The limit is six, so here it is not available

- Start

- Tapping a name opens the system keyboard, which is also where a bowler is removed. The keyboard is not ours to draw

##### CN2 Fix a score (console)

**Moment shown:** turn 21. The machine read Abuela Rosa's Library turn as 5 and 0. She has opened Fix a score, changed ball 2 to 2, and has not saved yet.

- Opens on the turn just finished. Bowler and room can both be changed from this screen

- The engine takes a number of pins for each ball. Ball 1 is 0 to 10; ball 2 is 0 up to whatever ball 1 left; after a strike there is no ball 2

- What the turn was worth before and what it will be worth after, before they commit

- Save and Cancel. Other turns are not affected

#### 4. Wording

Approved by Denise's office July 30. Braces are filled in by the game. Use singular and plural properly ("1 more pin", "2 more pins").

| Where                                  | Text                                                                                           |
|----------------------------------------|------------------------------------------------------------------------------------------------|
| **Play, before ball 1**                | {name}, you're up / Knock down {n} pins to catch a ghost                                       |
| **Play, after ball 1, target not met** | {name}, you're up / {n} more pins catches a ghost / Clear all {n} for {g} ghosts               |
| **Play, after ball 1, target met**     | {name}, you're up / Ghost caught! Clear the last {n} for {g} ghosts                            |
| **Play, other**                        | Next: {name} / Room {n} / Double ghosts (Attic only)                                           |
| **Final**                              | The manor is empty! / {name} wins / Lane {n} caught {n} ghosts / Tied on ghosts, ahead on pins |
| **Setup**                              | Who's playing? / Regular / Junior / Bumpers / Add bowler / Start the roundup                   |
| **Fix a score**                        | Fix a score / Ball 1 / Ball 2 / Pins knocked down / Was / Now / Save / Cancel                  |

Names are 12 characters at most and can contain spaces. Short labels not in this table (Pins, Ghosts, On, Off and the like) are fine to add.

## LS-204\_lane\_display\_spec\_revC.pdf

[Open the file](inputs/LS-204_lane_display_spec_revC.pdf) · PDF, 40 KB

```
--- page 1 of 2 ---
Pinemoor Entertainment Centers  |  Lane Systems  |  LS-204 rev C
Page 1
Lane display interface spec
LS-204, revision C | Lane Systems, Curtis Sorensen | June 15, 2026
Applies to all centers on the SL4 lane controller (31 of 31 since the Rock Hill changeover in May).
1. Overhead monitor
One per lane, landscape. Nobody touches it. Guests read it from the seats and from the approach.
System bar, full width x 96 px
Game area
x 48 to 1872, y 48 to 984
(backgrounds and art may bleed to the edge)
1920 px  /  37.5 in
1080 px
21.1 in
48 px clear at left,
right and top
Bottom 96 px:
lane no., food ticker,
clock. System draws it.
Overhead, 43 in
center of screen 8 ft 6 in above floor
Console, 10.1 in
20 ft to the back row of seats
back row
front row
Overhead text
Minimum height of a capital
letter on the glass
What a bowler needs at a glance during play: whose turn, what they need, every ghost or score
total
1.0 in
Everything else
0.6 in
These are measured on the panel, not in the layout program, so work out the pixels from the panel size above. The
minimums are for capitals and numerals, not for the type size.

--- page 2 of 2 ---
Pinemoor Entertainment Centers  |  Lane Systems  |  LS-204 rev C
Page 2
2. Lane console
One per lane, landscape, capacitive touch, fixed to a post. Used standing up, by adults and by children from about six,
often with food on their hands.
System bar, full width x 64 px
Game area
x 32 to 1248, y 64 to 768
1280 px  /  8.54 in
800 px
5.34 in
Top 64 px: lane no., Call staff,
clock. System draws it.
32 px clear at left, right, bottom
Console item
Minimum on the glass
Anything that can be touched
0.6 in wide and 0.6 in high
Gap between two things that can be touched
0.1 in
Any text, height of a capital
0.12 in
No swipe, long press, drag or double tap. The controller only passes single taps reliably. There is no hover.
3. Both displays
Contrast. All text 4.5 to 1 or better against what is directly behind it. The house lights are down on cosmic nights and
up on league nights, and both have to work.
Color. Never the only thing telling two states apart. Back it up with shape, a mark or a word.
Live text. Names, numbers and lines are drawn by the controller. It has Montserrat (SemiBold, ExtraBold, Black) and
Roboto Condensed (Regular, Bold). Any other lettering has to come in as artwork, and artwork cannot contain
anything that changes.
Movement. 30 frames a second. Position, scale, rotation and opacity only. Nothing that flashes more than three times
a second.
System bars. Leave them flat #101820. Do not put game content in them and do not mock up their contents.
4. Files
Screens: PNG, sRGB, no transparency, exactly 1920 x 1080 for the overhead and 1280 x 800 for the console. Name
them by game code, screen code and version: the play screen for Ghost Roundup is GR_OH1_v01.png.
UI sheet: PDF, named GR_UI_v01.pdf. Lane Systems builds from this, so sizes in pixels and colors in hex.
Revision history
Rev
Date
Change
A
11/04/2024
First issue for SL4 pilot (Pineville, Concord)
B
03/17/2025
Console system bar 80 px to 64 px. Call staff moved into the bar
C
06/15/2026
Overhead minimums raised after Pirate Plunder guest comments. Was 0.75 in and 0.4 in
```

## Pinemoor\_screen\_standards\_2026.pdf

[Open the file](inputs/Pinemoor_screen_standards_2026.pdf) · PDF, 66 KB

```
--- page 1 of 2 ---
Pinemoor Entertainment Centers  |  Creative Services  |  Screen standards 2026
Page 1
In-center screen standards
Creative Services | 2026 edition, with the Ghost Roundup palette added July 24 | Questions: Shirley Mendoza
What every Pinemoor game screen does
A guest looks up for two seconds between bites of pizza. In that time the screen has to tell them one thing.
Decide which thing it is, make it the biggest, and let everything else get quieter. If two things are shouting,
take one down.
The turn is always amber. Amber marks the bowler who is up, in every game we run, so regulars can walk
into a new game and find themselves. In the interface use it for that and nothing else. Amber inside the
game logo, the characters and the background art does not count.
Art stays behind the information. Characters and backgrounds set the mood and can be cropped, darkened
or moved. They never sit under small text at full strength and never cover a total.
House colors
Pine
#0F7A5A
Primary button,
selected switch
Amber
#FFB81C
Whose turn
it is, only
Ink
#101820
System bars, text
on light grounds
White
#FFFFFF
Text on Pine
Ghost Roundup palette
Night
#1A1238
Main ground
Plum
#2E1F57
Panels, rows
Violet
#5B3F98
Raised panels,
lines
Mist
#C9F2E6
Ghosts, catches,
good news
Bone
#FFF6E3
Text
Ember #D7263D is in the character art. Keep it out of the interface: it fails as text on our dark grounds and
reads as an error. Tints and transparent overlays of these colors are fine.

--- page 2 of 2 ---
Pinemoor Entertainment Centers  |  Creative Services  |  Screen standards 2026
Page 2
Text on color
Contrast of each text color on each ground. "No" means under 4.5 to 1.
Text
Night
Plum
Violet
Pine
Amber
Mist
Bone #FFF6E3
16.5
13.5
7.5
4.9
no
no
Mist #C9F2E6
14.6
12.0
6.6
no
no
no
White #FFFFFF
17.7
14.5
8.0
5.3
no
no
Amber #FFB81C
10.2
8.4
4.6
no
no
no
Night #1A1238
no
no
no
no
10.2
14.6
Type
Priya, you're up
Montserrat Black or ExtraBold: big names, titles, buttons
Room 5  Cellar
Montserrat SemiBold: supporting lines
Abuela Rosa  1 2 0 1 3   67 pins
Roboto Condensed Bold: lists, tables, scores, tight spaces
Guest names appear as the guest typed them. Do not set them in capitals, and do not cut them off.
Buttons and switches
Primary
One per screen
Secondary
Outline 3 px
Pressed
Darker, 2 px down
Corner radius 16 px on the console. Buttons say what they do ("Start the roundup"), never "OK". Not available:
the button stays in place with a dashed outline, no fill, and a short reason beside or inside it. Switches: the
chosen side is filled Pine with a check mark, the other side is outline only.
Game logo
Use it as supplied. Clear space all round equal to half the height of the "O" in GHOST. Smallest width 420 px
on the overhead, 260 px on the console. It belongs on the opening and closing screens. During play leave it
off if it competes with the turn.
How we talk
Friendly, short, present tense, sentence case. One exclamation point to a screen at most. We never tease a
guest for a bad throw. Misses are the ghost being clever, not the bowler being poor.
```

## ghost\_characters.svg

[Open the file](inputs/ghost_characters.svg) · drawing (SVG), 54 KB

```
Ghost Roundup - character sheet v4
```

## ghost\_roundup\_logo.svg

[Open the file](inputs/ghost_roundup_logo.svg) · drawing (SVG), 19 KB

```
Ghost Roundup - game logo
```

## lane14\_sample\_game.csv

[Open the file](inputs/lane14_sample_game.csv) · CSV table, 4 KB

| lane | game\_id | turn | room | order | bowler | level | bumpers | ball1 | ball2 | standing\_after\_ball1 | ball1\_time | ball2\_time | flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | GR-T0801-03 | 1 | 1 | 1 | Marcus | Regular | off | 6 | 2 | 6-8-9-10 | 18:06:12 | 18:06:34 |   |
| 14 | GR-T0801-03 | 2 | 1 | 2 | Theo | Junior | on | 4 | 3 | 4-6-7-8-9-10 | 18:06:56 | 18:07:22 |   |
| 14 | GR-T0801-03 | 3 | 1 | 3 | Abuela Rosa | Regular | off | 7 | 1 | 6-7-10 | 18:07:43 | 18:08:00 |   |
| 14 | GR-T0801-03 | 4 | 1 | 4 | Priya | Junior | off | 2 | 2 | 3-4-5-6-7-8-9-10 | 18:08:30 | 18:08:47 |   |
| 14 | GR-T0801-03 | 5 | 1 | 5 | Maximiliano | Junior | on | 1 | 0 | 2-3-4-5-6-7-8-9-10 | 18:09:14 | 18:09:37 |   |
| 14 | GR-T0801-03 | 6 | 1 | 6 | JJ | Junior | on | 5 | 5 | 4-7-8-9-10 | 18:10:09 | 18:10:25 |   |
| 14 | GR-T0801-03 | 7 | 2 | 1 | Marcus | Regular | off | 10 |   | none | 18:10:56 |   |   |
| 14 | GR-T0801-03 | 8 | 2 | 2 | Theo | Junior | on | 5 | 1 | 6-7-8-9-10 | 18:11:16 | 18:11:35 |   |
| 14 | GR-T0801-03 | 9 | 2 | 3 | Abuela Rosa | Regular | off | 4 | 6 | 2-4-7-8-9-10 | 18:12:02 | 18:12:20 |   |
| 14 | GR-T0801-03 | 10 | 2 | 4 | Priya | Junior | off | 10 |   | none | 18:12:45 |   |   |
| 14 | GR-T0801-03 | 11 | 2 | 5 | Maximiliano | Junior | on | 3 | 1 | 3-4-6-7-8-9-10 | 18:13:06 | 18:13:33 |   |
| 14 | GR-T0801-03 | 12 | 2 | 6 | JJ | Junior | on | 1 | 2 | 1-2-4-5-6-7-8-9-10 | 18:14:03 | 18:14:24 |   |
| 14 | GR-T0801-03 | 13 | 3 | 1 | Marcus | Regular | off | 7 | 3 | 4-7-10 | 18:14:44 | 18:15:01 |   |
| 14 | GR-T0801-03 | 14 | 3 | 2 | Theo | Junior | on | 8 | 2 | 6-10 | 18:15:33 | 18:15:56 |   |
| 14 | GR-T0801-03 | 15 | 3 | 3 | Abuela Rosa | Regular | off | 3 | 2 | 4-5-6-7-8-9-10 | 18:16:29 | 18:16:45 |   |
| 14 | GR-T0801-03 | 16 | 3 | 4 | Priya | Junior | off | 6 | 3 | 6-8-9-10 | 18:17:15 | 18:17:34 |   |
| 14 | GR-T0801-03 | 17 | 3 | 5 | Maximiliano | Junior | on | 0 | 5 | 1-2-3-4-5-6-7-8-9-10 | 18:18:07 | 18:18:23 | gutter |
| 14 | GR-T0801-03 | 18 | 3 | 6 | JJ | Junior | on | 4 | 1 | 2-4-5-7-8-10 | 18:18:54 | 18:19:20 |   |
| 14 | GR-T0801-03 | 19 | 4 | 1 | Marcus | Regular | off | 6 | 0 | 6-7-9-10 | 18:19:40 | 18:20:07 |   |
| 14 | GR-T0801-03 | 20 | 4 | 2 | Theo | Junior | on | 2 | 1 | 2-4-5-6-7-8-9-10 | 18:20:37 | 18:21:03 |   |
| 14 | GR-T0801-03 | 21 | 4 | 3 | Abuela Rosa | Regular | off | 5 | 2 | 6-7-8-9-10 | 18:21:36 | 18:22:02 | ADJ b2 0&gt;2 at console |
| 14 | GR-T0801-03 | 22 | 4 | 4 | Priya | Junior | off | 7 | 3 | 6-9-10 | 18:23:11 | 18:23:36 |   |
| 14 | GR-T0801-03 | 23 | 4 | 5 | Maximiliano | Junior | on | 6 | 0 | 6-7-9-10 | 18:24:06 | 18:24:24 |   |
| 14 | GR-T0801-03 | 24 | 4 | 6 | JJ | Junior | on | 10 |   | none | 18:24:52 |   |   |
| 14 | GR-T0801-03 | 25 | 5 | 1 | Marcus | Regular | off | 8 | 1 | 4-7 | 18:25:13 | 18:25:39 |   |
| 14 | GR-T0801-03 | 26 | 5 | 2 | Theo | Junior | on | 6 | 4 | 3-6-9-10 | 18:26:13 | 18:26:30 |   |
| 14 | GR-T0801-03 | 27 | 5 | 3 | Abuela Rosa | Regular | off | 10 |   | none | 18:27:00 |   |   |
| 14 | GR-T0801-03 | 28 | 5 | 4 | Priya | Junior | off | 4 | 6 | 3-5-6-8-9-10 | 18:27:31 | 18:27:52 |   |
| 14 | GR-T0801-03 | 29 | 5 | 5 | Maximiliano | Junior | on | 2 | 2 | 3-4-5-6-7-8-9-10 | 18:28:26 | 18:28:46 |   |
| 14 | GR-T0801-03 | 30 | 5 | 6 | JJ | Junior | on | 0 | 3 | 1-2-3-4-5-6-7-8-9-10 | 18:29:11 | 18:29:37 | gutter |
| 14 | GR-T0801-03 | 31 | 6 | 1 | Marcus | Regular | off | 10 |   | none | 18:30:05 |   |   |
| 14 | GR-T0801-03 | 32 | 6 | 2 | Theo | Junior | on | 3 | 4 | 3-4-6-7-8-9-10 | 18:30:32 | 18:30:56 |   |
| 14 | GR-T0801-03 | 33 | 6 | 3 | Abuela Rosa | Regular | off | 6 | 3 | 6-7-9-10 | 18:31:24 | 18:31:45 |   |
| 14 | GR-T0801-03 | 34 | 6 | 4 | Priya | Junior | off | 5 | 0 | 3-6-8-9-10 | 18:32:06 | 18:32:23 |   |
| 14 | GR-T0801-03 | 35 | 6 | 5 | Maximiliano | Junior | on | 8 | 1 | 4-7 | 18:32:48 | 18:33:15 |   |
| 14 | GR-T0801-03 | 36 | 6 | 6 | JJ | Junior | on | 2 | 5 | 2-3-4-6-7-8-9-10 | 18:33:42 | 18:34:05 |   |
| 14 | GR-T0801-03 | 37 | 7 | 1 | Marcus | Regular | off | 7 | 0 | 6-9-10 | 18:34:24 | 18:34:45 |   |
| 14 | GR-T0801-03 | 38 | 7 | 2 | Theo | Junior | on | 4 | 5 | 5-6-7-8-9-10 | 18:35:14 | 18:35:35 |   |
| 14 | GR-T0801-03 | 39 | 7 | 3 | Abuela Rosa | Regular | off | 9 | 1 | 4 | 18:36:04 | 18:36:23 |   |
| 14 | GR-T0801-03 | 40 | 7 | 4 | Priya | Junior | off | 4 | 2 | 2-4-7-8-9-10 | 18:36:42 | 18:37:05 |   |
| 14 | GR-T0801-03 | 41 | 7 | 5 | Maximiliano | Junior | on | 5 | 1 | 6-7-8-9-10 | 18:37:37 | 18:37:58 |   |
| 14 | GR-T0801-03 | 42 | 7 | 6 | JJ | Junior | on | 6 | 4 | 6-7-9-10 | 18:38:32 | 18:38:56 |   |
| 14 | GR-T0801-03 | 43 | 8 | 1 | Marcus | Regular | off | 9 | 1 | 6 | 18:39:22 | 18:39:43 |   |
| 14 | GR-T0801-03 | 44 | 8 | 2 | Theo | Junior | on | 10 |   | none | 18:40:14 |   |   |
| 14 | GR-T0801-03 | 45 | 8 | 3 | Abuela Rosa | Regular | off | 5 | 3 | 4-7-8-9-10 | 18:40:41 | 18:41:02 |   |
| 14 | GR-T0801-03 | 46 | 8 | 4 | Priya | Junior | off | 7 | 1 | 4-7-10 | 18:41:23 | 18:41:43 |   |
| 14 | GR-T0801-03 | 47 | 8 | 5 | Maximiliano | Junior | on | 4 | 0 | 4-6-7-8-9-10 | 18:42:06 | 18:42:28 |   |
| 14 | GR-T0801-03 | 48 | 8 | 6 | JJ | Junior | on | 3 | 3 | 4-5-6-7-8-9-10 | 18:42:55 | 18:43:22 |   |

## manor\_background.svg

[Open the file](inputs/manor_background.svg) · drawing (SVG), 15 KB

```
Ghost Roundup - manor background, 1920 x 1080
```

## test\_night\_notes\_Pineville.eml

[Open the file](inputs/test_night_notes_Pineville.eml) · email, 3 KB

```
From: Mark Ford <mford@pinemoorcenters.com>
To: Shirley Mendoza <smendoza@pinemoorcenters.com>
Cc: Justin Perry <jperry@pinemoorcenters.com>, Denise Griffin <dgriffin@pinemoorcenters.com>
Date: Mon, 03 Aug 2026 09:42:17 -0400
Subject: Ghost Roundup test night at Pineville - what people did

Shirley,

We ran Justin's plain-boxes version on lanes 13 and 14 Saturday from 4 to 9. Nine games, 47 bowlers, mostly two birthday parties. I stood behind the seats with a clipboard. Kids love the idea. The screens Curtis threw together for the test are another story, so here is what I wrote down.

On the overhead
- "Who's up?" is still the number one thing people shout. I counted 31 times. On the test screen the name is the same size as everything else.
- After the first ball nobody knew what they needed. They knew there was a target but were doing subtraction in their heads. Grandparents gave up.
- People looked at the pin lights at the end of the lane to see what was standing, then back up. Having the pins on the screen helped once they noticed it, but it was tiny.
- Several people at the back table asked me to read out the totals.
- The test version used a red box for a miss and a green box for a catch. One dad is colorblind and said they were all the same brown to him.
- When somebody got a strike the ghost filled the whole screen and stayed for about 8 seconds. Same complaint we had with the Pirate Plunder cannon. The next bowler just stood there waiting, and people could not see the scores.
- At the end, two kids finished on 14 and one was listed first. There was nearly a fight. Nobody could tell why.

On the console
- Setup: parents did not spot that Junior and bumpers are two different things. Two groups played a full game with the wrong setting.
- Fixing a score: we got 11 staff calls in 5 hours and 8 of them were this. The test version makes you type the whole turn again from a blank box and does not show what will change, so people were scared to press it.
- Buttons were too close together. Lots of wrong taps from the little ones.

What I would not touch: the house. Every kid wanted to know which room was next, and they started calling the rooms by name by about the third turn.

Happy to run a second night once there is something to look at. Friday the 21st and Saturday the 22nd are both open.

Mark

Mark Ford
General Manager, Pinemoor Pineville
```
