# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Snowbound\_story\_notes.docx

[Open the file](inputs/Snowbound_story_notes.docx) · Word document, 38 KB

#### Snowbound: story notes for the Yard Crew kiosk

Julia Harrison, Curator \| October 6, 2026  
Exhibit dates: November 21, 2026 to February 28, 2027

Snowbound is about the railroad work that kept Fort Wayne going during and after the blizzard of January 25 to 27, 1978. The highways were shut and drifts covered the tracks. Crews dug out switches by hand, ran plows through the yards, and then moved the cars people needed most. These notes come from our oral history tapes and the wall text. Use them for what is in the cars and who is waiting for them.

##### What moved, and who needed it

|     | Story                        | What happened                                                                                                                                                                                                      | Car     |
|-----|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| A   | The plow crew                | First out of the engine house, before daylight on Friday the 27th. Nothing else moved until they had been through.                                                                                                 | Plow    |
| B   | Coal for the power plant     | The pile at the plant was down to a few days. Two loaded hoppers were sitting on a siding across town with snow to the axles. On the wall and on the kiosk, please.                                                | Coal    |
| C   | Milk                         | Farmers were pouring milk out because trucks could not reach them. One milk car got through to the dairy and it made the paper. On the wall and on the kiosk, please.                                              | Milk    |
| D   | The stranded passengers      | A passenger train was stopped short of town overnight. An engine went out, brought the coaches in to the depot, and church volunteers met them with soup. Everyone was fine. On the wall and on the kiosk, please. | Coaches |
| E   | The warm caboose             | A yard crew could not get home and lived in a caboose for two nights because it had a stove. They cooked on it and played euchre.                                                                                  | Caboose |
| F   | Road salt                    | The city street department ran low and a hopper of salt was dug out of the yard for them.                                                                                                                          | Salt    |
| G   | Fuel oil                     | A tank car of heating oil, wanted by everyone at once.                                                                                                                                                             | Fuel    |
| H   | Feed at the country elevator | Livestock still had to eat. The elevator east of town had an empty dock and a line of tractors waiting.                                                                                                            | Feed    |
| I   | Three days of mail           | Sacks had piled up. A mail car was the first thing some families saw from outside all week.                                                                                                                        | Mail    |
| J   | The shovels                  | A boxcar of snow shovels, ordered that week, arrived on February 10. The hardware store owner told this one on tape and still found it funny.                                                                      | Boxcar  |

##### Tone

- People died in this storm. Keep the kiosk to the work and the help. Nobody in danger, no jokes about being stuck or frozen.

- No real names and no real railroad names. "The crew" and "the dairy" are fine.

- Short sentences a third or fourth grader can read. "Hopper" is fine because the picture shows it.

- The crews were proud of this week. It should feel like getting something done.

##### Dates, if you use any

Snow began the night of Wednesday, January 25, 1978. The worst was Thursday the 26th. The first plows ran before daylight on Friday the 27th. "January 1978" is enough for a puzzle card.

## YardCrew\_authoring\_guide\_v1.4.pdf

[Open the file](inputs/YardCrew_authoring_guide_v1.4.pdf) · PDF, 53 KB

```
--- page 1 of 3 ---
Yard Crew Puzzle Authoring Guide, v1.4
Page 1
Yard Crew: Puzzle Authoring Guide
Software version 1.4 (snow and plow added) | Old Portage Interactive for Summit City Railroad Museum |
Prepared by Kwame Lucas, August 28, 2026
Yard Crew is the touchscreen puzzle in the museum’s Railroad Work gallery. Visitors drive a switch engine
around a small yard and leave the right cars on the right tracks. This guide covers everything a puzzle file can
contain. The three boards are fixed in the software. A new set changes the puzzles, not the boards.
1. The boards
Each box is one slot. The number after a track name is how many slots it holds. West is left and east is right.
STUB. A lead and three dead-end tracks.
LEAD  (4)
T1  (5)
T2  (4)
T3  (3)
RUNAROUND. A main and a siding joined at both ends, with two docks at the east end.
WEST  (3)
MAIN  (5)
SIDING  (4)
EAST  (3)
DOCK1  (4)
DOCK2  (3)
CROSSTOWN. The same main and siding, with two customers at each end of town.
MILL  (3)
POWER  (3)
WEST  (3)
MAIN  (5)
SIDING  (4)
EAST  (3)
DEPOT  (4)
DAIRY  (3)
A switch joins every track on its west side to every track on its east side. It never joins two tracks on the same
side, so going from T1 to T2 means going out to LEAD and back in.
Board
Switch
Tracks on its west side
Tracks on its east side
STUB
1
LEAD
T1, T2, T3
RUNAROUND
1
WEST
MAIN, SIDING
RUNAROUND
2
MAIN, SIDING
EAST
RUNAROUND
3
EAST
DOCK1, DOCK2
CROSSTOWN
1
MILL, POWER
WEST
CROSSTOWN
2
WEST
MAIN, SIDING
CROSSTOWN
3
MAIN, SIDING
EAST
CROSSTOWN
4
EAST
DEPOT, DAIRY

--- page 2 of 3 ---
Yard Crew Puzzle Authoring Guide, v1.4
Page 2
2. Moving
• Slots. The engine takes one slot and every car takes one slot. A track can never hold more than its number.
• Everything on a track is coupled. There are no gaps to manage. Only the left-to-right order matters.
• One move is the engine leaving its track by one end, going through one switch, and stopping on a track on
the other side of it.
• What goes along. Every car between the engine and the end it leaves by must go along, because it is in
the way. The player can also bring any number of cars from the other side of the engine, from none to all,
counting from the one next to the engine. The rest stay put.
• Fit. The whole train must fit on the destination with whatever is already there. The train keeps its order and
couples on at the end it came in by. Going east it arrives at the west end of the next track, and going west it
arrives at the east end.
• The engine never passes through a car. To get to the other end of a car, use another route.
3. Snow (new in 1.4)
• Any track may start snowed in, except the one the engine starts on. List it in snow.
• A train may enter a snowed-in track only if the plow is the leading piece: the rightmost piece when moving
east, the leftmost when moving west.
• One plowed entry clears the whole track for the rest of the puzzle.
• Cars can start on a snowed-in track. They are stuck there until the track is plowed, and the train couples to
them in the usual way when it arrives.
• The plow is an ordinary car in every other respect. It takes a slot, it can be left anywhere, and it counts as a
car when a goal track is checked.
4. Goals and lanterns
Goals are checked after every move, and the puzzle ends the moment all of them are met. A goal track must
hold exactly the cars listed and no others. With "order": "exact" they must read left to right as listed. With
"order": "any" they can be in any order. The engine is ignored, so it may be standing on a goal track. A
separate goal can ask for the engine to finish on a given track. Tracks with no goal can be left in any state. Two
cars with the same code are interchangeable.
Par is the fewest moves that will solve the puzzle. Gold lantern: par. Silver: up to 3 over. Bronze: any finish.
The finish screen shows “moves over par”, so if par is set too high a sharp visitor sees a negative number.
5. Set layout and limits
Item
Limit
Puzzles in a set
10. The menu is two rows of five, numbered in file order. All ten are open from the start.
Levels
TRAINEE par 2 to 5, BRAKEMAN par 6 to 10, YARDMASTER par 11 and up. The menu art is drawn for
three Trainee, four Brakeman and three Yardmaster buttons, in that order.
Pieces
The engine plus 1 to 7 cars, plow included. Use only codes in car_roster.csv and stay within each
code’s maximum.
title
22 characters, including spaces
story
140 characters. Shown above the board when the puzzle opens.
nudge
80 characters. Shown when the visitor taps the lantern once.

--- page 3 of 3 ---
Yard Crew Puzzle Authoring Guide, v1.4
Page 3
6. File format
One UTF-8 JSON file per set, named puzzles_season.json, with the keys set, format ("1.4"), released and
puzzles. puzzles_spring2026.json, re-saved in the 1.4 format in August, is a complete example. Each puzzle
has:
Key
Content
id
Season letter and two digits: S01 for spring, W01 for winter
title, story, nudge
Text, within the limits above
board
STUB, RUNAROUND or CROSSTOWN
tier, par
As above. par is a whole number.
start
Track name to list of codes, left to right. Include ENG once. Leave out empty tracks.
snow
List of snowed-in tracks, or [ ]
goal
List of {"track", "cars", "order"}. For an engine goal, {"track", "engine": true}.
solution
One {"from", "to", "train"} per move, with the train left to right as it travels, ENG included. The
number of moves equals par. Two taps on the lantern play this back.
On start-up the kiosk plays every solution. If a move is illegal or the last move does not meet the goal, that
menu button is greyed out.
7. Worked example with snow
Sample only, not in any set. STUB board, T3 snowed in. Goal: milk on T3. Par 7.
LEAD
ENG
MILK
T1
PLOW
T2
T3  – SNOW
Move
From → to
Train
Tracks afterward
1
LEAD → T1
ENG MILK
T1: ENG MILK PLOW
2
T1 → LEAD
ENG MILK PLOW
LEAD: ENG MILK PLOW
3
LEAD → T3
ENG MILK PLOW
T3: ENG MILK PLOW. T3 clear
4
T3 → LEAD
ENG MILK PLOW
LEAD: ENG MILK PLOW. T3 clear
5
LEAD → T1
ENG MILK PLOW
T1: ENG MILK PLOW. T3 clear
6
T1 → LEAD
ENG MILK
LEAD: ENG MILK; T1: PLOW. T3 clear
7
LEAD → T3
ENG MILK
T1: PLOW; T3: ENG MILK. T3 clear
The plow has to be on the outside end to get into T3. It then has to be put away before the milk can be left
there by itself.
```

## answer\_book\_spring2026.pdf

[Open the file](inputs/answer_book_spring2026.pdf) · PDF, 62 KB

```
--- page 1 of 6 ---
YARD CREW
Docent Answer Book, Spring 2026
For docents and floor volunteers. One half page per puzzle: the starting picture, the goal, one thing to say if
a visitor is stuck, and the shortest answer.
Green outlines are the tracks that have to be right at the end. Cars are always listed left to right, as they
appear on the screen.
A line such as “LEAD → T1: ENG MILK” means: drive from the lead to Track 1 with the engine and the milk
car. If a car that was in the train is not in the next line, leave it behind.
There is usually more than one way to finish. Any finish counts. The gold lantern is for doing it in the fewest
moves.
No.
Puzzle
Board
Level
Fewest moves
1
Morning Milk
Stub
Trainee
3
2
One Here, One There
Stub
Trainee
5
3
Down at the Docks
Runaround
Trainee
5
4
Bring Them Home
Runaround
Brakeman
6
5
The Other Side
Runaround
Brakeman
7
6
Turn Them Around
Stub
Brakeman
9
7
Across Town
Crosstown
Brakeman
9
8
Three Stops
Crosstown
Yardmaster
13
9
Sort the Coal
Stub
Yardmaster
17
10
Rush Hour
Crosstown
Yardmaster
19
Docent Answer Book, Spring 2026
Page 1

--- page 2 of 6 ---
Docent Answer Book, Spring 2026
Page 2
1.  Morning Milk
Stub  |  Trainee  |  fewest moves: 3
The milk car came in overnight. Set it over on Track 3 so the dairy truck can back up to it.
LEAD
ENG
T1
MILK
T2
T3
GOAL   T3: MILK
If they are stuck, say: Go and get it first. The engine couples on by itself.
1.
LEAD → T1: ENG
2.
T1 → LEAD: ENG MILK
3.
LEAD → T3: ENG MILK
2.  One Here, One There
Stub  |  Trainee  |  fewest moves: 5
Two cars, two customers. Coal goes on Track 2 and milk goes on Track 3.
LEAD
ENG
T1
COAL
MILK
T2
T3
GOAL   T2: COAL; T3: MILK
If they are stuck, say: Bring both cars out together. Which one is on the outside end?
1.
LEAD → T1: ENG
2.
T1 → LEAD: ENG COAL MILK
3.
LEAD → T3: ENG COAL MILK
4.
T3 → LEAD: ENG COAL
5.
LEAD → T2: ENG COAL

--- page 3 of 6 ---
Docent Answer Book, Spring 2026
Page 3
3.  Down at the Docks
Runaround  |  Trainee  |  fewest moves: 5
The mail goes to Dock 1. The boxcar goes to Dock 2. Both are waiting out on the main.
WEST
ENG
MAIN
BOX
MAIL
SIDING
EAST
DOCK1
DOCK2
GOAL   DOCK1: MAIL; DOCK2: BOX
If they are stuck, say: You can push cars ahead of the engine as well as pull them.
1.
WEST → MAIN: ENG
2.
MAIN → EAST: ENG BOX MAIL
3.
EAST → DOCK1: ENG BOX MAIL
4.
DOCK1 → EAST: ENG BOX
5.
EAST → DOCK2: ENG BOX
4.  Bring Them Home
Runaround  |  Brakeman  |  fewest moves: 6
Quitting time. Collect the boxcar and the feed car and bring them back to the west end.
WEST
ENG
MAIN
BOX
SIDING
EAST
DOCK1
FEED
DOCK2
GOAL   WEST: BOX, FEED (any order); engine parked on WEST
If they are stuck, say: Pick up one on the way to the other.
1.
WEST → MAIN: ENG
2.
MAIN → EAST: ENG BOX
3.
EAST → DOCK1: ENG BOX
4.
DOCK1 → EAST: ENG BOX FEED
5.
EAST → MAIN: ENG BOX FEED
6.
MAIN → WEST: ENG BOX FEED

--- page 4 of 6 ---
Docent Answer Book, Spring 2026
Page 4
5.  The Other Side
Runaround  |  Brakeman  |  fewest moves: 7
Dock 1 unloads from the left, and the fuel has to come off first. Line them up.
WEST
ENG
MAIN
BOX
FUEL
SIDING
EAST
DOCK1
FEED
DOCK2
GOAL   DOCK1: FUEL, BOX, FEED (in that order, left to right)
If they are stuck, say: The siding lets the engine get around to the other end of a car.
1.
WEST → MAIN: ENG
2.
MAIN → WEST: ENG BOX
3.
WEST → SIDING: ENG BOX
4.
SIDING → EAST: ENG BOX
5.
EAST → MAIN: ENG
6.
MAIN → EAST: FUEL ENG
7.
EAST → DOCK1: FUEL ENG BOX
6.  Turn Them Around
Stub  |  Brakeman  |  fewest moves: 9
Somebody put these two away backwards. Swap the feed car and the boxcar on Track 1.
LEAD
ENG
T1
FEED
BOX
T2
MAIL
T3
GOAL   T1: BOX, FEED (in that order, left to right)
If they are stuck, say: You can park a car in front of the mail for a minute.
1.
LEAD → T1: ENG
2.
T1 → LEAD: ENG FEED
3.
LEAD → T2: ENG FEED
4.
T2 → LEAD: ENG
5.
LEAD → T1: ENG
6.
T1 → LEAD: ENG BOX
7.
LEAD → T2: ENG BOX
8.
T2 → LEAD: ENG BOX FEED
9.
LEAD → T1: ENG BOX FEED

--- page 5 of 6 ---
Docent Answer Book, Spring 2026
Page 5
7.  Across Town
Crosstown  |  Brakeman  |  fewest moves: 9
Coal for the power plant, and the empty coach from the mill is wanted over at the depot.
MILL
COACH
POWER
WEST
MAIN
SIDING
COAL
EAST
ENG
DEPOT
MAIL
DAIRY
GOAL   POWER: COAL; DEPOT: COACH, MAIL (in that order, left to right)
If they are stuck, say: Take the coal along on your way west.
1.
EAST → SIDING: ENG
2.
SIDING → WEST: COAL ENG
3.
WEST → POWER: COAL ENG
4.
POWER → WEST: ENG
5.
WEST → MILL: ENG
6.
MILL → WEST: COACH ENG
7.
WEST → MAIN: COACH ENG
8.
MAIN → EAST: COACH ENG
9.
EAST → DEPOT: COACH ENG
8.  Three Stops
Crosstown  |  Yardmaster  |  fewest moves: 13
Milk to the dairy, coal to the power plant, and a boxcar from the depot to the mill.
MILL
POWER
WEST
ENG
MAIN
MILK
COAL
SIDING
EAST
DEPOT
BOX
DAIRY
GOAL   POWER: COAL; DAIRY: MILK; MILL: BOX
If they are stuck, say: Split the milk off the coal before you go anywhere.
1.
WEST → MAIN: ENG
2.
MAIN → WEST: ENG MILK
3.
WEST → SIDING: ENG MILK
4.
SIDING → EAST: ENG MILK
5.
EAST → DAIRY: ENG MILK
6.
DAIRY → EAST: ENG
7.
EAST → DEPOT: ENG
8.
DEPOT → EAST: ENG BOX
9.
EAST → MAIN: ENG BOX
10. MAIN → WEST: COAL ENG BOX
11. WEST → POWER: COAL ENG
12. POWER → WEST: ENG
13. WEST → MILL: ENG BOX

--- page 6 of 6 ---
Docent Answer Book, Spring 2026
Page 6
9.  Sort the Coal
Stub  |  Yardmaster  |  fewest moves: 17
Both coal cars in front, both boxcars behind, all on Track 1. Not much room to work.
LEAD
ENG
T1
COAL
BOX
COAL
T2
BOX
CAB
T3
GOAL   T1: COAL, COAL, BOX, BOX (in that order, left to right)
If they are stuck, say: Track 3 is short, but it will hold two cars and the engine.
1.
LEAD → T1: ENG
2.
T1 → LEAD: ENG COAL
3.
LEAD → T2: ENG COAL
4.
T2 → LEAD: ENG
5.
LEAD → T1: ENG
6.
T1 → LEAD: ENG BOX COAL
7.
LEAD → T3: ENG BOX COAL
8.
T3 → LEAD: ENG BOX
9.
LEAD → T1: ENG BOX
10. T1 → LEAD: ENG
11. LEAD → T2: ENG
12. T2 → LEAD: ENG COAL BOX
13. LEAD → T1: ENG COAL BOX
14. T1 → LEAD: ENG
15. LEAD → T3: ENG
16. T3 → LEAD: ENG COAL
17. LEAD → T1: ENG COAL
10.  Rush Hour
Crosstown  |  Yardmaster  |  fewest moves: 19
Everybody wants their car and everybody wants it now. Four customers, one engine.
MILL
POWER
WEST
ENG
MAIN
MILK
COAL
SIDING
MAIL
EAST
DEPOT
BOX
DAIRY
FEED
GOAL   POWER: COAL; DAIRY: MILK; MILL: FEED; DEPOT: MAIL, BOX (in that order, left to right)
If they are stuck, say: Nothing says you have to do the left side first.
1.
WEST → MAIN: ENG
2.
MAIN → WEST: ENG MILK
3.
WEST → SIDING: ENG MILK
4.
SIDING → EAST: ENG MILK MAIL
5.
EAST → DEPOT: ENG MILK MAIL
6.
DEPOT → EAST: ENG MILK
7.
EAST → DAIRY: ENG MILK
8.
DAIRY → EAST: ENG MILK FEED
9.
EAST → MAIN: ENG MILK FEED
10. MAIN → WEST: COAL ENG MILK
11. WEST → SIDING: ENG MILK
12. SIDING → EAST: ENG MILK
13. EAST → DAIRY: ENG MILK
14. DAIRY → EAST: ENG
15. EAST → MAIN: ENG
16. MAIN → WEST: FEED ENG
17. WEST → POWER: COAL FEED ENG
18. POWER → WEST: FEED ENG
19. WEST → MILL: FEED ENG
```

## car\_roster.csv

[Open the file](inputs/car_roster.csv) · CSV table, 1 KB

| code | name | max\_per\_puzzle | added\_in | art\_note |
|---|---|---|---|---|
| ENG | Switch engine | 1 | 1.0 | Always in the puzzle, exactly once |
| COAL | Coal hopper | 2 | 1.0 | Heaped load showing |
| MILK | Milk car | 1 | 1.0 | Cream with red lettering |
| FUEL | Fuel oil tank car | 1 | 1.0 |   |
| FEED | Feed car | 1 | 1.0 | Covered hopper, yellow |
| MAIL | Mail car | 1 | 1.0 |   |
| COACH | Passenger coach | 3 | 1.0 | Lit windows. 1.4 adds faces in the windows |
| BOX | Boxcar | 2 | 1.0 | Plain brown |
| CAB | Caboose | 1 | 1.0 | Smoke from stovepipe |
| SALT | Road salt hopper | 1 | 1.4 | New for winter |
| PLOW | Snowplow | 1 | 1.4 | New for winter. Blade is drawn on both ends so it works in either direction |

## kiosk\_stats\_apr-sep2026.xlsx

[Open the file](inputs/kiosk_stats_apr-sep2026.xlsx) · Excel workbook, 16 KB

**Sheet: By month**

| month | no | puzzle | par | starts | finished | finish\_pct | median\_finish\_sec | gold | silver | nudges | playbacks | quit\_before\_3\_moves |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04 | 1 | Morning Milk | 3 | 633 | 571 | 0.9021 | 27 | 555 | 10 | 105 | 19 | 12 |
| 2026-04 | 2 | One Here, One There | 5 | 460 | 421 | 0.9152 | 46 | 296 | 80 | 81 | 15 | 13 |
| 2026-04 | 3 | Down at the Docks | 5 | 363 | 310 | 0.854 | 57 | 220 | 55 | 75 | 20 | 16 |
| 2026-04 | 4 | Bring Them Home | 6 | 330 | 259 | 0.7848 | 65 | 145 | 67 | 86 | 28 | 16 |
| 2026-04 | 5 | The Other Side | 7 | 295 | 208 | 0.7051 | 92 | 85 | 79 | 92 | 35 | 16 |
| 2026-04 | 6 | Turn Them Around | 9 | 248 | 146 | 0.5887 | 120 | 44 | 62 | 87 | 35 | 21 |
| 2026-04 | 7 | Across Town | 9 | 230 | 125 | 0.5435 | 133 | 35 | 54 | 88 | 39 | 21 |
| 2026-04 | 8 | Three Stops | 13 | 198 | 51 | 0.2576 | 225 | 6 | 30 | 99 | 55 | 67 |
| 2026-04 | 9 | Sort the Coal | 17 | 116 | 11 | 0.0948 | 356 | 1 | 6 | 65 | 33 | 41 |
| 2026-04 | 10 | Rush Hour | 19 | 163 | 10 | 0.0613 | 405 | 0 | 6 | 94 | 49 | 67 |
| 2026-05 | 1 | Morning Milk | 3 | 885 | 815 | 0.9209 | 29 | 798 | 11 | 139 | 22 | 18 |
| 2026-05 | 2 | One Here, One There | 5 | 689 | 643 | 0.9332 | 48 | 438 | 118 | 109 | 14 | 19 |
| 2026-05 | 3 | Down at the Docks | 5 | 582 | 503 | 0.8643 | 55 | 354 | 96 | 120 | 26 | 22 |
| 2026-05 | 4 | Bring Them Home | 6 | 523 | 420 | 0.8031 | 66 | 251 | 103 | 135 | 38 | 26 |
| 2026-05 | 5 | The Other Side | 7 | 425 | 319 | 0.7506 | 85 | 133 | 116 | 116 | 39 | 27 |
| 2026-05 | 6 | Turn Them Around | 9 | 367 | 222 | 0.6049 | 122 | 66 | 89 | 130 | 47 | 30 |
| 2026-05 | 7 | Across Town | 9 | 351 | 199 | 0.567 | 133 | 55 | 91 | 130 | 46 | 35 |
| 2026-05 | 8 | Three Stops | 13 | 293 | 83 | 0.2833 | 228 | 11 | 42 | 144 | 77 | 94 |
| 2026-05 | 9 | Sort the Coal | 17 | 185 | 18 | 0.0973 | 336 | 1 | 11 | 105 | 52 | 75 |
| 2026-05 | 10 | Rush Hour | 19 | 232 | 15 | 0.0647 | 407 | 1 | 9 | 134 | 78 | 101 |
| 2026-06 | 1 | Morning Milk | 3 | 1194 | 1072 | 0.8978 | 29 | 1026 | 29 | 209 | 36 | 23 |
| 2026-06 | 2 | One Here, One There | 5 | 884 | 776 | 0.8778 | 49 | 542 | 151 | 168 | 38 | 27 |
| 2026-06 | 3 | Down at the Docks | 5 | 755 | 655 | 0.8675 | 53 | 415 | 145 | 155 | 33 | 32 |
| 2026-06 | 4 | Bring Them Home | 6 | 627 | 493 | 0.7863 | 68 | 288 | 128 | 160 | 45 | 33 |
| 2026-06 | 5 | The Other Side | 7 | 515 | 373 | 0.7243 | 86 | 155 | 127 | 156 | 53 | 30 |
| 2026-06 | 6 | Turn Them Around | 9 | 485 | 300 | 0.6186 | 126 | 91 | 133 | 166 | 58 | 38 |
| 2026-06 | 7 | Across Town | 9 | 453 | 268 | 0.5916 | 138 | 73 | 121 | 164 | 67 | 38 |
| 2026-06 | 8 | Three Stops | 13 | 378 | 107 | 0.2831 | 247 | 13 | 54 | 188 | 99 | 117 |
| 2026-06 | 9 | Sort the Coal | 17 | 230 | 23 | 0.1 | 329 | 2 | 12 | 130 | 69 | 84 |
| 2026-06 | 10 | Rush Hour | 19 | 315 | 18 | 0.0571 | 389 | 1 | 11 | 183 | 104 | 143 |
| 2026-07 | 1 | Morning Milk | 3 | 1421 | 1299 | 0.9141 | 27 | 1156 | 96 | 223 | 49 | 28 |
| 2026-07 | 2 | One Here, One There | 5 | 1047 | 926 | 0.8844 | 45 | 666 | 162 | 186 | 40 | 29 |
| 2026-07 | 3 | Down at the Docks | 5 | 858 | 765 | 0.8916 | 55 | 502 | 150 | 164 | 29 | 38 |
| 2026-07 | 4 | Bring Them Home | 6 | 773 | 656 | 0.8486 | 65 | 374 | 182 | 179 | 35 | 36 |
| 2026-07 | 5 | The Other Side | 7 | 616 | 452 | 0.7338 | 87 | 193 | 149 | 186 | 58 | 36 |
| 2026-07 | 6 | Turn Them Around | 9 | 575 | 365 | 0.6348 | 124 | 108 | 156 | 197 | 66 | 45 |
| 2026-07 | 7 | Across Town | 9 | 537 | 296 | 0.5512 | 130 | 82 | 141 | 202 | 93 | 44 |
| 2026-07 | 8 | Three Stops | 13 | 445 | 122 | 0.2742 | 231 | 14 | 64 | 221 | 113 | 150 |
| 2026-07 | 9 | Sort the Coal | 17 | 281 | 28 | 0.0996 | 351 | 2 | 15 | 158 | 97 | 98 |
| 2026-07 | 10 | Rush Hour | 19 | 366 | 21 | 0.0574 | 385 | 1 | 12 | 213 | 127 | 155 |
| 2026-08 | 1 | Morning Milk | 3 | 1174 | 1070 | 0.9114 | 27 | 918 | 96 | 200 | 36 | 23 |
| 2026-08 | 2 | One Here, One There | 5 | 843 | 726 | 0.8612 | 47 | 572 | 89 | 172 | 35 | 28 |
| 2026-08 | 3 | Down at the Docks | 5 | 698 | 621 | 0.8897 | 55 | 403 | 134 | 147 | 27 | 29 |
| 2026-08 | 4 | Bring Them Home | 6 | 611 | 484 | 0.7921 | 63 | 309 | 117 | 163 | 51 | 30 |
| 2026-08 | 5 | The Other Side | 7 | 501 | 371 | 0.7405 | 91 | 162 | 138 | 149 | 46 | 28 |
| 2026-08 | 6 | Turn Them Around | 9 | 459 | 281 | 0.6122 | 117 | 83 | 122 | 165 | 53 | 36 |
| 2026-08 | 7 | Across Town | 9 | 392 | 228 | 0.5816 | 133 | 57 | 112 | 145 | 63 | 35 |
| 2026-08 | 8 | Three Stops | 13 | 341 | 94 | 0.2757 | 229 | 11 | 49 | 168 | 89 | 100 |
| 2026-08 | 9 | Sort the Coal | 17 | 225 | 23 | 0.1022 | 332 | 2 | 13 | 127 | 77 | 92 |
| 2026-08 | 10 | Rush Hour | 19 | 315 | 18 | 0.0571 | 388 | 1 | 11 | 183 | 108 | 138 |
| 2026-09 | 1 | Morning Milk | 3 | 528 | 481 | 0.911 | 28 | 409 | 46 | 84 | 18 | 10 |
| 2026-09 | 2 | One Here, One There | 5 | 390 | 333 | 0.8538 | 48 | 253 | 47 | 81 | 22 | 11 |
| 2026-09 | 3 | Down at the Docks | 5 | 345 | 304 | 0.8812 | 54 | 190 | 74 | 73 | 14 | 13 |
| 2026-09 | 4 | Bring Them Home | 6 | 300 | 255 | 0.85 | 65 | 156 | 66 | 70 | 14 | 16 |
| 2026-09 | 5 | The Other Side | 7 | 260 | 184 | 0.7077 | 85 | 81 | 66 | 78 | 25 | 16 |
| 2026-09 | 6 | Turn Them Around | 9 | 220 | 140 | 0.6364 | 118 | 43 | 60 | 75 | 24 | 19 |
| 2026-09 | 7 | Across Town | 9 | 200 | 116 | 0.58 | 134 | 29 | 51 | 76 | 29 | 17 |
| 2026-09 | 8 | Three Stops | 13 | 173 | 48 | 0.2775 | 235 | 5 | 27 | 85 | 49 | 55 |
| 2026-09 | 9 | Sort the Coal | 17 | 110 | 11 | 0.1 | 335 | 1 | 6 | 62 | 35 | 40 |

… (1 more rows in the original file)

**Sheet: Apr-Sep total**

| no | puzzle | board | level | par | starts | finished | finish\_pct | quit\_before\_3\_moves | quit\_pct |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Morning Milk | STUB | TRAINEE | 3 | 5835 | 5308 | 0.9097 | 114 | 0.0195 |
| 2 | One Here, One There | STUB | TRAINEE | 5 | 4313 | 3825 | 0.8869 | 127 | 0.0294 |
| 3 | Down at the Docks | RUNAROUND | TRAINEE | 5 | 3601 | 3158 | 0.877 | 150 | 0.0417 |
| 4 | Bring Them Home | RUNAROUND | BRAKEMAN | 6 | 3164 | 2567 | 0.8113 | 157 | 0.0496 |
| 5 | The Other Side | RUNAROUND | BRAKEMAN | 7 | 2612 | 1907 | 0.7301 | 153 | 0.0586 |
| 6 | Turn Them Around | STUB | BRAKEMAN | 9 | 2354 | 1454 | 0.6177 | 189 | 0.0803 |
| 7 | Across Town | CROSSTOWN | BRAKEMAN | 9 | 2163 | 1232 | 0.5696 | 190 | 0.0878 |
| 8 | Three Stops | CROSSTOWN | YARDMASTER | 13 | 1828 | 505 | 0.2763 | 583 | 0.3189 |
| 9 | Sort the Coal | STUB | YARDMASTER | 17 | 1147 | 114 | 0.0994 | 430 | 0.3749 |
| 10 | Rush Hour | CROSSTOWN | YARDMASTER | 19 | 1531 | 90 | 0.0588 | 661 | 0.4317 |

**Sheet: Floor notes**

| date | docent | note |
|---|---|---|
| 2026-04-18 | Leilani Fox | First Saturday with it. Little ones get No. 1 right away. A few did not realize the engine can push cars, they only tried pulling. |
| 2026-04-25 | Alejandra Nelson | Nobody reads the story line. Maybe one parent in five. They look at the picture and start dragging. |
| 2026-05-09 | Sara Hall | School group of 60. Kids work it in twos and threes, one drives and the others boss. |
| 2026-05-16 | Leilani Fox | No. 8 sends people away. They have just done 7, feel good, open 8, and walk off to the dining car. |
| 2026-06-06 | Alejandra Nelson | A boy about 9 told me why you need the siding better than I could. No. 5 is the one where it clicks. |
| 2026-06-20 | Leilani Fox | Families give it about four minutes, then somebody needs the restroom. |
| 2026-07-11 | Sara Hall | 9 and 10 are for the retired railroaders. One man did 10 in 19 moves and asked for his picture with it. |
| 2026-07-18 | Leilani Fox | People like the ones where they know who the car is for. "Dairy is waiting on the milk" works. Plain sorting, less so. |
| 2026-08-15 | Alejandra Nelson | When a visitor is stuck I read out the first two moves from the book and they usually take it from there. |
| 2026-09-12 | Sara Hall | Tried the new plow on the test screen. Everyone in the break room ran it into the snow backwards the first time, then got it. |
| 2026-09-26 | Leilani Fox | Please keep the binder pages one half sheet each. I cut them and clip them to the stand. |

## puzzles\_spring2026.json

[Open the file](inputs/puzzles_spring2026.json) · JSON data, 11 KB

```
{
  "set": "Spring 2026",
  "format": "1.4",
  "released": "2026-04-03",
  "puzzles": [
    {
      "id": "S01",
      "title": "Morning Milk",
      "board": "STUB",
      "tier": "TRAINEE",
      "par": 3,
      "start": {"LEAD": ["ENG"], "T1": ["MILK"]},
      "snow": [],
      "goal": [{"track": "T3", "cars": ["MILK"], "order": "exact"}],
      "story": "The milk car came in overnight. Set it over on Track 3 so the dairy truck can back up to it.",
      "nudge": "Go and get it first. The engine couples on by itself.",
      "solution": [
        {"from": "LEAD", "to": "T1", "train": ["ENG"]},
        {"from": "T1", "to": "LEAD", "train": ["ENG", "MILK"]},
        {"from": "LEAD", "to": "T3", "train": ["ENG", "MILK"]}
      ]
    },
    {
      "id": "S02",
      "title": "One Here, One There",
      "board": "STUB",
      "tier": "TRAINEE",
      "par": 5,
      "start": {"LEAD": ["ENG"], "T1": ["COAL", "MILK"]},
      "snow": [],
      "goal": [{"track": "T2", "cars": ["COAL"], "order": "exact"}, {"track": "T3", "cars": ["MILK"], "order": "exact"}],
      "story": "Two cars, two customers. Coal goes on Track 2 and milk goes on Track 3.",
      "nudge": "Bring both cars out together. Which one is on the outside end?",
      "solution": [
        {"from": "LEAD", "to": "T1", "train": ["ENG"]},
        {"from": "T1", "to": "LEAD", "train": ["ENG", "COAL", "MILK"]},
        {"from": "LEAD", "to": "T3", "train": ["ENG", "COAL", "MILK"]},
        {"from": "T3", "to": "LEAD", "train": ["ENG", "COAL"]},
        {"from": "LEAD", "to": "T2", "train": ["ENG", "COAL"]}
      ]
    },
    {
      "id": "S03",
      "title": "Down at the Docks",
      "board": "RUNAROUND",
      "tier": "TRAINEE",
      "par": 5,
      "start": {"WEST": ["ENG"], "MAIN": ["BOX", "MAIL"]},
      "snow": [],
      "goal": [{"track": "DOCK1", "cars": ["MAIL"], "order": "exact"}, {"track": "DOCK2", "cars": ["BOX"], "order": "exact"}],
      "story": "The mail goes to Dock 1. The boxcar goes to Dock 2. Both are waiting out on the main.",
      "nudge": "You can push cars ahead of the engine as well as pull them.",
      "solution": [
        {"from": "WEST", "to": "MAIN", "train": ["ENG"]},
        {"from": "MAIN", "to": "EAST", "train": ["ENG", "BOX", "MAIL"]},
        {"from": "EAST", "to": "DOCK1", "train": ["ENG", "BOX", "MAIL"]},
        {"from": "DOCK1", "to": "EAST", "train": ["ENG", "BOX"]},
        {"from": "EAST", "to": "DOCK2", "train": ["ENG", "BOX"]}
      ]
    },
    {
      "id": "S04",
      "title": "Bring Them Home",
      "board": "RUNAROUND",
      "tier": "BRAKEMAN",
      "par": 6,
      "start": {"WEST": ["ENG"], "MAIN": ["BOX"], "DOCK1": ["FEED"]},
      "snow": [],
      "goal": [{"track": "WEST", "cars": ["BOX", "FEED"], "order": "any"}, {"track": "WEST", "engine": true}],
      "story": "Quitting time. Collect the boxcar and the feed car and bring them back to the west end.",
      "nudge": "Pick up one on the way to the other.",
      "solution": [
        {"from": "WEST", "to": "MAIN", "train": ["ENG"]},
        {"from": "MAIN", "to": "EAST", "train": ["ENG", "BOX"]},
        {"from": "EAST", "to": "DOCK1", "train": ["ENG", "BOX"]},
        {"from": "DOCK1", "to": "EAST", "train": ["ENG", "BOX", "FEED"]},
        {"from": "EAST", "to": "MAIN", "train": ["ENG", "BOX", "FEED"]},
        {"from": "MAIN", "to": "WEST", "train": ["ENG", "BOX", "FEED"]}
      ]
    },
    {
      "id": "S05",
      "title": "The Other Side",
      "board": "RUNAROUND",
      "tier": "BRAKEMAN",
      "par": 7,
      "start": {"WEST": ["ENG"], "MAIN": ["BOX", "FUEL"], "DOCK1": ["FEED"]},
      "snow": [],
      "goal": [{"track": "DOCK1", "cars": ["FUEL", "BOX", "FEED"], "order": "exact"}],
      "story": "Dock 1 unloads from the left, and the fuel has to come off first. Line them up.",
      "nudge": "The siding lets the engine get around to the other end of a car.",
      "solution": [
        {"from": "WEST", "to": "MAIN", "train": ["ENG"]},
        {"from": "MAIN", "to": "WEST", "train": ["ENG", "BOX"]},
        {"from": "WEST", "to": "SIDING", "train": ["ENG", "BOX"]},
        {"from": "SIDING", "to": "EAST", "train": ["ENG", "BOX"]},
        {"from": "EAST", "to": "MAIN", "train": ["ENG"]},
        {"from": "MAIN", "to": "EAST", "train": ["FUEL", "ENG"]},
        {"from": "EAST", "to": "DOCK1", "train": ["FUEL", "ENG", "BOX"]}
      ]
    },
    {
      "id": "S06",
      "title": "Turn Them Around",
      "board": "STUB",
      "tier": "BRAKEMAN",
      "par": 9,
      "start": {"LEAD": ["ENG"], "T1": ["FEED", "BOX"], "T2": ["MAIL"]},
      "snow": [],
      "goal": [{"track": "T1", "cars": ["BOX", "FEED"], "order": "exact"}],
      "story": "Somebody put these two away backwards. Swap the feed car and the boxcar on Track 1.",
      "nudge": "You can park a car in front of the mail for a minute.",
      "solution": [
        {"from": "LEAD", "to": "T1", "train": ["ENG"]},
        {"from": "T1", "to": "LEAD", "train": ["ENG", "FEED"]},
        {"from": "LEAD", "to": "T2", "train": ["ENG", "FEED"]},
        {"from": "T2", "to": "LEAD", "train": ["ENG"]},
        {"from": "LEAD", "to": "T1", "train": ["ENG"]},
        {"from": "T1", "to": "LEAD", "train": ["ENG", "BOX"]},
        {"from": "LEAD", "to": "T2", "train": ["ENG", "BOX"]},
        {"from": "T2", "to": "LEAD", "train": ["ENG", "BOX", "FEED"]},
        {"from": "LEAD", "to": "T1", "train": ["ENG", "BOX", "FEED"]}
      ]
    },
    {
      "id": "S07",
      "title": "Across Town",
      "board": "CROSSTOWN",
      "tier": "BRAKEMAN",
      "par": 9,
      "start": {"EAST": ["ENG"], "SIDING": ["COAL"], "DEPOT": ["MAIL"], "MILL": ["COACH"]},
      "snow": [],
      "goal": [{"track": "POWER", "cars": ["COAL"], "order": "exact"}, {"track": "DEPOT", "cars": ["COACH", "MAIL"], "order": "exact"}],
      "story": "Coal for the power plant, and the empty coach from the mill is wanted over at the depot.",
      "nudge": "Take the coal along on your way west.",
      "solution": [
        {"from": "EAST", "to": "SIDING", "train": ["ENG"]},
        {"from": "SIDING", "to": "WEST", "train": ["COAL", "ENG"]},
        {"from": "WEST", "to": "POWER", "train": ["COAL", "ENG"]},
        {"from": "POWER", "to": "WEST", "train": ["ENG"]},
        {"from": "WEST", "to": "MILL", "train": ["ENG"]},
        {"from": "MILL", "to": "WEST", "train": ["COACH", "ENG"]},
        {"from": "WEST", "to": "MAIN", "train": ["COACH", "ENG"]},
        {"from": "MAIN", "to": "EAST", "train": ["COACH", "ENG"]},
        {"from": "EAST", "to": "DEPOT", "train": ["COACH", "ENG"]}
      ]
    },
    {
      "id": "S08",
      "title": "Three Stops",
      "board": "CROSSTOWN",
      "tier": "YARDMASTER",
      "par": 13,
      "start": {"WEST": ["ENG"], "MAIN": ["MILK", "COAL"], "DEPOT": ["BOX"]},
      "snow": [],
      "goal": [{"track": "POWER", "cars": ["COAL"], "order": "exact"}, {"track": "DAIRY", "cars": ["MILK"], "order": "exact"}, {"track": "MILL", "cars": ["BOX"], "order": "exact"}],
      "story": "Milk to the dairy, coal to the power plant, and a boxcar from the depot to the mill.",
      "nudge": "Split the milk off the coal before you go anywhere.",
      "solution": [
        {"from": "WEST", "to": "MAIN", "train": ["ENG"]},
        {"from": "MAIN", "to": "WEST", "train": ["ENG", "MILK"]},
        {"from": "WEST", "to": "SIDING", "train": ["ENG", "MILK"]},
        {"from": "SIDING", "to": "EAST", "train": ["ENG", "MILK"]},
        {"from": "EAST", "to": "DAIRY", "train": ["ENG", "MILK"]},
        {"from": "DAIRY", "to": "EAST", "train": ["ENG"]},
        {"from": "EAST", "to": "DEPOT", "train": ["ENG"]},
        {"from": "DEPOT", "to": "EAST", "train": ["ENG", "BOX"]},
        {"from": "EAST", "to": "MAIN", "train": ["ENG", "BOX"]},
        {"from": "MAIN", "to": "WEST", "train": ["COAL", "ENG", "BOX"]},
        {"from": "WEST", "to": "POWER", "train": ["COAL", "ENG"]},
        {"from": "POWER", "to": "WEST", "train": ["ENG"]},
        {"from": "WEST", "to": "MILL", "train": ["ENG", "BOX"]}
      ]
    },
    {
      "id": "S09",
      "title": "Sort the Coal",
      "board": "STUB",
      "tier": "YARDMASTER",
      "par": 17,
      "start": {"LEAD": ["ENG"], "T1": ["COAL", "BOX", "COAL"], "T2": ["BOX", "CAB"]},
      "snow": [],
      "goal": [{"track": "T1", "cars": ["COAL", "COAL", "BOX", "BOX"], "order": "exact"}],
      "story": "Both coal cars in front, both boxcars behind, all on Track 1. Not much room to work.",
      "nudge": "Track 3 is short, but it will hold two cars and the engine.",
      "solution": [
        {"from": "LEAD", "to": "T1", "train": ["ENG"]},
        {"from": "T1", "to": "LEAD", "train": ["ENG", "COAL"]},
        {"from": "LEAD", "to": "T2", "train": ["ENG", "COAL"]},
        {"from": "T2", "to": "LEAD", "train": ["ENG"]},
        {"from": "LEAD", "to": "T1", "train": ["ENG"]},
        {"from": "T1", "to": "LEAD", "train": ["ENG", "BOX", "COAL"]},
        {"from": "LEAD", "to": "T3", "train": ["ENG", "BOX", "COAL"]},
        {"from": "T3", "to": "LEAD", "train": ["ENG", "BOX"]},
        {"from": "LEAD", "to": "T1", "train": ["ENG", "BOX"]},
        {"from": "T1", "to": "LEAD", "train": ["ENG"]},
        {"from": "LEAD", "to": "T2", "train": ["ENG"]},
        {"from": "T2", "to": "LEAD", "train": ["ENG", "COAL", "BOX"]},
        {"from": "LEAD", "to": "T1", "train": ["ENG", "COAL", "BOX"]},
        {"from": "T1", "to": "LEAD", "train": ["ENG"]},
        {"from": "LEAD", "to": "T3", "train": ["ENG"]},
        {"from": "T3", "to": "LEAD", "train": ["ENG", "COAL"]},
        {"from": "LEAD", "to": "T1", "train": ["ENG", "COAL"]}
      ]
    },
    {
      "id": "S10",
      "title": "Rush Hour",
      "board": "CROSSTOWN",
      "tier": "YARDMASTER",
      "par": 19,
      "start": {"WEST": ["ENG"], "MAIN": ["MILK", "COAL"], "SIDING": ["MAIL"], "DEPOT": ["BOX"], "DAIRY": ["FEED"]},
      "snow": [],
      "goal": [{"track": "POWER", "cars": ["COAL"], "order": "exact"}, {"track": "DAIRY", "cars": ["MILK"], "order": "exact"}, {"track": "MILL", "cars": ["FEED"], "order": "exact"}, {"track": "DEPOT", "cars": ["MAIL", "BOX"], "order": "exact"}],
      "story": "Everybody wants their car and everybody wants it now. Four customers, one engine.",
      "nudge": "Nothing says you have to do the left side first.",
      "solution": [
        {"from": "WEST", "to": "MAIN", "train": ["ENG"]},
        {"from": "MAIN", "to": "WEST", "train": ["ENG", "MILK"]},
        {"from": "WEST", "to": "SIDING", "train": ["ENG", "MILK"]},
        {"from": "SIDING", "to": "EAST", "train": ["ENG", "MILK", "MAIL"]},
        {"from": "EAST", "to": "DEPOT", "train": ["ENG", "MILK", "MAIL"]},
        {"from": "DEPOT", "to": "EAST", "train": ["ENG", "MILK"]},
        {"from": "EAST", "to": "DAIRY", "train": ["ENG", "MILK"]},
        {"from": "DAIRY", "to": "EAST", "train": ["ENG", "MILK", "FEED"]},
        {"from": "EAST", "to": "MAIN", "train": ["ENG", "MILK", "FEED"]},
        {"from": "MAIN", "to": "WEST", "train": ["COAL", "ENG", "MILK"]},
        {"from": "WEST", "to": "SIDING", "train": ["ENG", "MILK"]},
        {"from": "SIDING", "to": "EAST", "train": ["ENG", "MILK"]},
        {"from": "EAST", "to": "DAIRY", "train": ["ENG", "MILK"]},
        {"from": "DAIRY", "to": "EAST", "train": ["ENG"]},
        {"from": "EAST", "to": "MAIN", "train": ["ENG"]},
        {"from": "MAIN", "to": "WEST", "train": ["FEED", "ENG"]},
        {"from": "WEST", "to": "POWER", "train": ["COAL", "FEED", "ENG"]},
        {"from": "POWER", "to": "WEST", "train": ["FEED", "ENG"]},
        {"from": "WEST", "to": "MILL", "train": ["FEED", "ENG"]}
      ]
    }
  ]
}
```
