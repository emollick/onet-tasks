# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 3.4-A2\_PeakSeason\_Mounting\_RevB.pdf

[Open the file](inputs/3.4-A2_PeakSeason_Mounting_RevB.pdf) · PDF, 5 KB

```
55 in. TOUCH DISPLAY, ACTIVE AREA
1920 x 1080 game canvas, landscape
PEAK SEASON header graphic (by Graphics)
speakers
locked door: PC, power
72
47.6 active
26.8 active
29.0 to bottom of active area
55.8 to top of active area
66 overall
1  FRONT ELEVATION
Finish floor = 0.  Dimensions in inches.
gallery wall
18
glass is vertical,
0.4 proud of face
2  SIDE ELEVATION
30 x 48
clear floor
3  CLEAR FLOOR, centered
on display, forward approach
NOTES
1. Display: 55 in. commercial touch monitor, 10 touch points, 1920 x 1080 signal. Flush bezel 0.7 all around.
2. Nothing sticks out in front of the glass below or above it.
3. Cabinet skin and header: see 3.4-A3. Electrical: see 3.4-E1.
Twelfth Street Exhibit Works, Sacramento, CA
PEAK SEASON: MOUNTING
Client
Yolo Cannery & Field Museum
Job
26-041  Cannery Floor
Sheet
3.4-A2
Scale
NTS
Rev
B
Date
8/27/2026
Drawn P. Lawrence   Issued for coordination
```

## GD-01\_PeakSeason\_GDD\_v0.6.docx

[Open the file](inputs/GD-01_PeakSeason_GDD_v0.6.docx) · Word document, 40 KB

Game design document GD-01, v0.6, September 14, 2026  
Twelfth Street Exhibit Works, Interactive Studio  
Job 26-041 for Yolo Cannery & Field Museum, Woodland, California. Cannery Floor gallery, exhibit 3.4.

| **Version** | **Date**  | **By**  | **What changed**                                                |
|-------------|-----------|---------|-----------------------------------------------------------------|
| 0.3         | 7/22/2026 | A. Yang | First full draft of the rules after the concept design sign-off |
| 0.4         | 8/12/2026 | A. Yang | Two players share one goal. Points dropped, cans only           |
| 0.5         | 8/31/2026 | A. Yang | 55 in. display confirmed. Two stations instead of one long belt |
| 0.6         | 9/14/2026 | A. Yang | Goals and belt speeds from the 9/11 and 9/12 greybox runs       |

#### 1. What it is

Visitors work the sorting belt at a Yolo County tomato cannery through one harvest: July, August and September. Trucks bring tomatoes, the belt brings them past, and the crew decides what each one is good for. Firm red ones are canned whole. Split and soft ones become sauce. Green and moldy ones go to cattle feed. The belt gets faster every month.

One idea has to stick: at a cannery nearly every tomato had a use, and people on the line decided it in about a second.

| **Players**   | One or two, side by side. Two players are one crew with one shared goal |
|---------------|-------------------------------------------------------------------------|
| **Who**       | Ages 7 and up, families and fourth-grade field trips                    |
| **Where**     | 55 in. landscape touch display in a wall cabinet, sheet 3.4-A2          |
| **How long**  | No more than 3:45 from first touch back to attract, per the museum      |
| **Languages** | English and Spanish                                                     |
| **Platform**  | Unity, Windows PC in the cabinet, no network                            |

#### 2. How it should feel

- Understood in ten seconds by someone who skips the instructions.

- Busy hands and calm rules. Three places to put things and one thing to tap.

- Nobody loses. A missed goal still moves on to the next month.

- Two strangers can play side by side without having to negotiate.

#### 3. Rules

##### 3.1 Station and belt

Each player has a station: one belt across the top, three chutes under it, and a can under two of the chutes. Tomatoes ride the belt left to right. One that reaches the right end is gone and counts as missed. Nothing crosses from one station to the other. A one-player game uses one station in the middle of the display.

##### 3.2 Sorting

Drag or flick a tomato off the belt and let go over a chute. Let go anywhere else and it goes back to its place on the belt.

| **Tomato**    | **Right chute** | **How you can tell**                      |
|---------------|-----------------|-------------------------------------------|
| Ripe          | Whole           | Red, smooth skin                          |
| Split or soft | Sauce           | Red, jagged split with pale flesh showing |
| Green         | Feed            | Green, smooth skin                        |
| Moldy         | Feed            | Dull red, gray furry spots                |

The chutes run Whole, Sauce, Feed from left to right at both stations. A circle marks Whole, a drop marks Sauce and an X marks Feed.

##### 3.3 Cans

Four right tomatoes in Whole or Sauce fill the can below. The player taps the can to seal it. The sealed can rolls off, an empty one takes its place, and the shared count goes up by one. Until it is sealed, a full can blocks its chute and right tomatoes bounce back to the belt. Feed is never canned and never blocks.

A wrong tomato in Whole or Sauce is thrown out and takes one good tomato with it, if there is one in the can. A wrong tomato in Feed is just lost. Either way the chute shakes and says so for one second. A full can cannot lose a tomato.

##### 3.4 Months and goals

Each month has one clock and one goal in sealed cans. With two players both stations count toward it. A part-filled can at 0:00 does not count, and every month starts with empty cans. Speeds, tomato counts, goals, timers and crew titles are all in the tuning workbook, which is the only place those numbers are kept.

##### 3.5 What the crew finds out

After each month: cans sealed against the goal, percent sorted right, and number missed. At the end: cans for the season, each month's cans against its goal, percent sorted right over the whole season, and a crew title.

#### 4. Screens and flow

Issued separately as GD-04, an 11 x 17 sheet set. Screen numbers are fixed, since the copy deck and the code both use them.

| **Screen** | **Name**      | **What it is for**                      |
|------------|---------------|-----------------------------------------|
| PS-01      | Attract       | Draws people over. Loops until touched  |
| PS-02      | Players       | One or two                              |
| PS-03      | How to play   | Three short steps                       |
| PS-04      | Month card    | Month, goal, what is new                |
| PS-05      | The Line      | Play. One-player and two-player layouts |
| PS-06      | Month tally   | How the month went                      |
| PS-07      | Season report | How the season went, crew title         |
| PS-08      | Still There   | Asks before resetting                   |
| PS-09      | Staff menu    | PIN pad and settings                    |

#### 5. Look

A 1950s can label: flat color, heavy ink outlines, a little wonky. Placeholder type is Roboto Condensed Bold for headings and numbers and Roboto for everything else. Arial is fine if a machine does not have them. Placeholder art is in the sprite sheet, 300 x 340 px per cell with the name under each one.

| **Name** | **Hex**  | **Use**                           |
|----------|----------|-----------------------------------|
| Cream    | \#F7EEDC | Page background, text on dark     |
| Tomato   | \#B3261E | Title, main buttons               |
| Leaf     | \#2F5D34 | Goal met, feed chute              |
| Steel    | \#3E4A54 | Belt, station frame               |
| Mustard  | \#E2A72E | Clock, highlights, countdown ring |
| Ink      | \#231F20 | Text, outlines                    |

#### 6. Sound

| **Moment**       | **Sound**    | **On screen at the same time** |
|------------------|--------------|--------------------------------|
| Right tomato     | Soft thud    | Can fills one step             |
| Wrong tomato     | Buzzer       | Chute shakes, "Wrong chute"    |
| Can full         | Rattle       | Can bounces, "Tap to seal"     |
| Can sealed       | Lid clank    | Lid drops, count goes up       |
| Ten seconds left | Whistle      | Clock pulses                   |
| Month over       | Long whistle | Belts stop, PS-06              |

#### 7. For the September 16 review

How people leave and come back, what is on the staff menu, where the language switch goes, and how much of each screen Spanish gets on the drawings.

## PeakSeason\_CopyDeck\_EN-ES\_v4.xlsx

[Open the file](inputs/PeakSeason_CopyDeck_EN-ES_v4.xlsx) · Excel workbook, 12 KB

**Sheet: On-screen copy**

| Peak Season: on-screen copy, English and Spanish |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job 26-041   Copy deck v4   M. Rahman   9/15/2026   Spanish checked by the museum's reviewer 9/14 |   |   |   |   |   |   |   |   |
| String ID | Screen | Where it goes | EN | ES | Letters EN | Letters ES | Status | Note |
| GL\_LANG\_EN | All but 05, 08, 09 | Language switch | English | English | 7 | 7 | Approved | Same in both |
| GL\_LANG\_ES | All but 05, 08, 09 | Language switch | Español | Español | 7 | 7 | Approved | Same in both |
| PS01\_TITLE | PS-01 | Title | Peak Season | Plena temporada | 11 | 15 | Approved |   |
| PS01\_TAG | PS-01 | Line under title | The tomatoes are coming in. Can you keep up? | Ya llegan los tomates. ¿Puedes seguir el ritmo? | 44 | 47 | Approved |   |
| PS01\_START | PS-01 | Start prompt | Touch to start | Toca para empezar | 14 | 17 | Approved |   |
| PS02\_HEAD | PS-02 | Heading | How many on the line? | ¿Cuántos en la línea? | 21 | 21 | Approved |   |
| PS02\_ONE | PS-02 | Button | One player | Un jugador | 10 | 10 | Approved |   |
| PS02\_TWO | PS-02 | Button | Two players | Dos jugadores | 11 | 13 | Approved |   |
| PS02\_SUB | PS-02 | Under the two-player button | Two players work as one crew. | Dos jugadores trabajan en equipo. | 29 | 33 | Approved |   |
| PS03\_HEAD | PS-03 | Heading | How to play | Cómo se juega | 11 | 13 | Approved |   |
| PS03\_S1 | PS-03 | Step 1 | Drag each tomato to the right chute. | Arrastra cada tomate a la tolva correcta. | 36 | 41 | Approved |   |
| PS03\_S1W | PS-03 | Step 1, Whole | Firm and red: Whole | Firme y rojo: Entero | 19 | 20 | Approved |   |
| PS03\_S1S | PS-03 | Step 1, Sauce | Split or soft: Sauce | Abierto o blando: Salsa | 20 | 23 | Approved |   |
| PS03\_S1F | PS-03 | Step 1, Feed | Green or moldy: Feed | Verde o con moho: Forraje | 20 | 25 | Approved |   |
| PS03\_S2 | PS-03 | Step 2 | Four tomatoes fill a can. Tap it to seal it. | Cuatro tomates llenan una lata. Tócala para sellarla. | 44 | 53 | Approved |   |
| PS03\_S3 | PS-03 | Step 3 | Seal enough cans before the month runs out. | Sella suficientes latas antes de que termine el mes. | 43 | 52 | Approved | Longest line in the game |
| PS03\_SKIP | PS-03 | Button | Skip | Omitir | 4 | 6 | Approved |   |
| PS04\_M1 | PS-04, 05, 06, 07 | Month name | July | Julio | 4 | 5 | Approved | Lower case mid-sentence in ES |
| PS04\_M2 | PS-04, 05, 06, 07 | Month name | August | Agosto | 6 | 6 | Approved | Lower case mid-sentence in ES |
| PS04\_M3 | PS-04, 05, 06, 07 | Month name | September | Septiembre | 9 | 10 | Approved | Lower case mid-sentence in ES |
| PS04\_GOAL | PS-04 | Goal | Goal: {n} cans | Meta: {n} latas | 14 | 15 | Approved |   |
| PS04\_N1 | PS-04 | What's new, July | The first trucks roll in. | Llegan los primeros camiones. | 25 | 29 | Approved |   |
| PS04\_N2 | PS-04 | What's new, August | Peak harvest. The belt speeds up, and watch for mold. | Plena cosecha. La banda va más rápido. ¡Ojo con el moho! | 53 | 56 | Approved |   |
| PS04\_N3 | PS-04 | What's new, September | Last loads. More split tomatoes, so more sauce. | Últimas cargas. Más tomates abiertos, más salsa. | 47 | 48 | Approved |   |
| PS05\_CANS | PS-05 | Shared strip, beside {sealed} / {goal} | Cans | Latas | 4 | 5 | Approved |   |
| PS05\_TIME | PS-05 | Shared strip, beside clock | Time | Tiempo | 4 | 6 | Approved |   |
| PS05\_W | PS-05 | Chute label | Whole | Entero | 5 | 6 | Approved |   |
| PS05\_S | PS-05 | Chute label | Sauce | Salsa | 5 | 5 | Approved |   |
| PS05\_F | PS-05 | Chute label | Feed | Forraje | 4 | 7 | Approved |   |
| PS05\_SEAL | PS-05 | On a full can | Tap to seal | Toca para sellar | 11 | 16 | Approved |   |
| PS05\_FULL | PS-05 | Chute is blocked by a full can | Seal this can first | Sella esta lata primero | 19 | 23 | Approved |   |
| PS05\_WRONG | PS-05 | Wrong sort, at the chute, 1 s | Wrong chute | Tolva equivocada | 11 | 16 | Approved |   |
| PS05\_WAKE | PS-05 | Over a stopped belt | Tap to start your belt | Toca para mover tu banda | 22 | 24 | Approved |   |
| PS06\_MET | PS-06 | Heading, goal met | {month} goal met! | ¡Meta de {month} cumplida! | 17 | 26 | Approved |   |
| PS06\_NOT | PS-06 | Heading, goal not met | That's {month}. Nice work. | Terminó {month}. ¡Buen trabajo! | 26 | 31 | Approved |   |
| PS06\_CANS | PS-06 | Beside {sealed} / {goal} | Cans sealed | Latas selladas | 11 | 14 | Approved |   |
| PS06\_RIGHT | PS-06, 07 | Beside {n}% | Sorted right | Bien clasificados | 12 | 17 | Approved |   |
| PS06\_MISSED | PS-06 | Beside {n} | Missed | Se pasaron | 6 | 10 | Approved |   |
| PS06\_NEXT | PS-06 | Button | Next | Siguiente | 4 | 9 | Approved |   |
| PS07\_HEAD | PS-07 | Heading | Season report | Informe de la temporada | 13 | 23 | Approved |   |
| PS07\_TOTAL | PS-07 | Total | {n} cans this season | {n} latas esta temporada | 20 | 24 | Approved |   |
| PS07\_T1 | PS-07 | Crew title | New Crew | Equipo nuevo | 8 | 12 | Approved |   |
| PS07\_T2 | PS-07 | Crew title | Line Crew | Equipo de línea | 9 | 15 | Approved |   |
| PS07\_T3 | PS-07 | Crew title | Lead Crew | Equipo líder | 9 | 12 | Approved |   |
| PS07\_T4 | PS-07 | Crew title | Record Crew | Equipo récord | 11 | 13 | Approved |   |
| PS07\_AGAIN | PS-07 | Button | Play again | Jugar otra vez | 10 | 14 | Approved |   |
| PS08\_HEAD | PS-08 | Heading | Still there? | ¿Sigues ahí? | 12 | 12 | Approved |   |
| PS08\_SUB | PS-08 | Line under the countdown | Touch anywhere to keep going. | Toca la pantalla para seguir. | 29 | 29 | Approved |   |
| PS09\_PIN | PS-09 | PIN pad heading | Enter PIN |   | 9 |   | Approved | Staff screens are English only |
| PS09\_BAD | PS-09 | PIN pad, wrong PIN | Wrong PIN. Tries left: {n} |   | 26 |   | Approved |   |
| PS09\_TITLE | PS-09 | Menu heading | Staff menu |   | 10 |   | Approved |   |
| PS09\_VOL | PS-09 | Menu row | Volume |   | 6 |   | Approved |   |
| PS09\_ATT | PS-09 | Menu row | Attract sound |   | 13 |   | Approved |   |
| PS09\_LANG | PS-09 | Menu row | Starting language |   | 17 |   | Approved |   |
| PS09\_LEN | PS-09 | Menu row | Season length |   | 13 |   | Approved |   |
| PS09\_STD | PS-09 | Season length choice | Standard (3 months) |   | 19 |   | Approved |   |
| PS09\_SHORT | PS-09 | Season length choice | Short (2 months) |   | 16 |   | Approved |   |

… (4 more rows in the original file)

## PeakSeason\_ScreenReview\_Notes\_2026-09-16.docx

[Open the file](inputs/PeakSeason_ScreenReview_Notes_2026-09-16.docx) · Word document, 39 KB

Job 26-041. Wednesday, September 16, 2026, 1:00 to 2:30, studio whiteboard. Notes by Pamela Novak.  
Here: Nicole Yazzie, Andrea Yang, Tunde Perez (programming), Tiffany Gutierrez (art), Martha Rahman (copy), Pedro Lawrence (fabrication), Henry Santiago (field service). On video: Bernice Reyes, Yolo Cannery & Field Museum.

We walked the whiteboard left to right. Everything below was agreed in the room. The tuning workbook and copy deck already match.

#### What we agreed, screen by screen

##### PS-01 Attract

- Truck rolls in, tomatoes tumble onto a belt, title comes up. Start prompt is on screen the whole time.

- A touch anywhere goes to PS-02. It fires when the finger lifts, so the staff hold does not start a game.

- The language switch works here too. Tapping it changes the language and stays on PS-01.

- Language goes back to the starting language every time PS-01 comes up.

##### Language switch

- Bottom right corner on PS-01, 02, 03, 04, 06 and 07. Not on PS-05, where nobody is reading, and not on PS-08 or PS-09.

- Changes the words right away, on the same screen. Timers keep running.

##### PS-02 Players

- Two big buttons. Picking one goes to PS-03.

- Nobody touches for 20 seconds: PS-08.

##### PS-03 How to play

- Three steps on one screen, lit up one after another, 6 seconds each. Then PS-04.

- Skip goes straight to PS-04. Either player can tap it.

##### PS-04 Month card

- Month, goal, one line on what is new. 4 seconds, nothing to tap but the language switch.

- The goal is the one for the number of players.

##### PS-05 The Line

- One shared strip across the top, above the reach line: month, clock, cans sealed out of goal. Nothing in the strip is touched.

- Stations go below the reach line. One player gets one station in the middle. Same station size either way, so Tunde builds it once.

- At 0:00 the belts stop and we go to PS-06. There is no pause button and no quit button.

- Nobody touches anything for 15 seconds: clock and belts freeze and PS-08 comes up.

- Two players, and one station goes quiet for 15 seconds while the other is playing: that station's belt stops and shows the tap-to-start message. The clock keeps going, the goal stays the same, and a tap starts the belt again. It stays stopped into the next month if nobody taps.

##### PS-06 Month tally

- Cans out of goal, percent sorted right, missed. Two headings in the copy deck, one for goal met and one for not met. Both go on.

- Next button, or 6 seconds. More months to go: PS-04 for the next month. Last month: PS-07.

##### PS-07 Season report

- Season cans, the months side by side against their goals, percent sorted right, crew title.

- Play Again goes to PS-02 and keeps the language. Otherwise PS-01 after 20 seconds.

##### PS-08 Still There

- Sits over a dimmed PS-02 or PS-05. 10-second countdown ring.

- Touch anywhere: back to exactly where they were, clock included. Zero: PS-01.

##### PS-09 Staff menu

- Hold the top left corner of PS-01 for 5 seconds. PIN pad, 4 digits. Third wrong PIN goes back to PS-01.

- Henry's list, in this order: volume 0 to 10 (starts at 6), attract sound on or off (starts off), starting language (starts English), season length (starts Standard), games played today (read only).

- Standard is three months. Short is July and August, for field trip days.

- Restart Game and Close at the bottom. Close goes to PS-01. So does 60 seconds with no touch. Restart reloads the game to PS-01.

- Henry asked that Restart sit well away from Close.

#### The sheet set, GD-04

Twelve sheets, in this order:

| **Sheet** | **Shows**                                                                                                                                                                                     |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| GD-04.01  | Gameplay flowchart, the whole game including Still There and staff                                                                                                                            |
| GD-04.02  | PS-01 Attract                                                                                                                                                                                 |
| GD-04.03  | PS-02 Players                                                                                                                                                                                 |
| GD-04.04  | PS-03 How to play, English and Spanish. Bernice wants to see the Spanish on this one. English is enough on the rest                                                                           |
| GD-04.05  | PS-04 Month card                                                                                                                                                                              |
| GD-04.06  | PS-05 The Line, one player                                                                                                                                                                    |
| GD-04.07  | PS-05 The Line, two players. Add a small picture of a stopped belt                                                                                                                            |
| GD-04.08  | PS-06 Month tally                                                                                                                                                                             |
| GD-04.09  | PS-07 Season report                                                                                                                                                                           |
| GD-04.10  | PS-08 Still There, over PS-05                                                                                                                                                                 |
| GD-04.11  | PS-09 PIN pad and staff menu                                                                                                                                                                  |
| GD-04.12  | Season clock: every timed step from first touch back to PS-01 on one bar, for Standard and for Short, nobody tapping Skip, Next or Play Again. Bernice needs the totals to check against 3:45 |

- Use greybox run 14 for the numbers on PS-04, 06, 07 so the pictures tell one story. PS-04 and PS-06 show July.

- Two-player PS-05 is August with 0:21 left and 5 of 8 cans, like the whiteboard. One can full and waiting for its tap. One-player can be any believable moment in August.

- Stage on the title block is 60% Design.

#### Parked for after opening

Joining in the middle of a round, high score board, third player, camera in attract. Leave these off the drawings.

#### Who does what

| **Who** | **What**                                      | **When**        |
|---------|-----------------------------------------------|-----------------|
| Andrea  | GD-04 sheet set, rev A                        | Tue 9/22        |
| Tunde   | Starts the screen code from GD-04             | Wed 9/23        |
| Tiffany | Final art for The Line, from GD-04.06 and .07 | Starts Wed 9/23 |
| Pamela  | 60% package to Bernice, GD-04 included        | Thu 9/24        |
| Henry   | Staff one-page guide, from GD-04.11           | Fri 10/2        |

## PeakSeason\_Sprites\_300x340.png

[Open the file](inputs/PeakSeason_Sprites_300x340.png) · picture, 149 KB

Picture, 2100 x 680 pixels (149 KB).

## PeakSeason\_Tuning\_v9.xlsx

[Open the file](inputs/PeakSeason_Tuning_v9.xlsx) · Excel workbook, 16 KB

**Sheet: Months**

| Peak Season: tuning by month |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-041   Tuning v9   A. Yang   updated 9/16/2026 after design review |   |   |   |   |   |
| Setting | Unit | July | August | September | Note |
| Month length | s | 45 | 45 | 45 | Same clock for everyone |
| Tomato every | s | 1.6 | 1.2 | 1 | Per station |
| Belt crossing time | s | 6.5 | 6 | 5.5 | Left end to right end of one station's belt |
| Ripe | tomatoes | 15 | 18 | 18 | Per station. Goes in Whole |
| Split or soft | tomatoes | 6 | 8 | 12 | Per station. Goes in Sauce |
| Green | tomatoes | 4 | 4 | 5 | Per station. Goes in Feed |
| Moldy | tomatoes | 0 | 3 | 5 | Per station. Goes in Feed. First seen in August |
| Tomatoes in the month | tomatoes | 25 | 33 | 40 | Per station. Each month deals its exact set in shuffled order |
| Tomatoes per can | tomatoes | 4 | 4 | 4 | Whole and Sauce both. Feed is not canned |
| Most cans possible | cans | 4 | 6 | 7 | Per station, nothing missed |
| Goal, one player | cans | 3 | 4 | 5 |   |
| Goal, two players | cans | 6 | 8 | 10 | Shared by both stations |

**Sheet: Timers**

| Timers |   |   |   |
|---|---|---|---|
| Job 26-041   all in seconds |   |   |   |
| Where | Timer | Seconds | What happens at zero |
| PS-01 | Attract loop | 30 | Loops |
| PS-01 | Hold top-left corner | 5 | PIN pad opens (PS-09) |
| PS-02 | Typical time to choose | 8 | Nothing. A planning number for the season clock, from greybox runs |
| PS-02 | Quiet before Still There | 20 | PS-08 opens |
| PS-03 | Each of three steps | 6 | Next step. After step 3, PS-04 |
| PS-04 | Month card | 4 | PS-05 starts |
| PS-05 | Month clock | 45 | PS-06 |
| PS-05 | Whole screen quiet | 15 | Clock and belts freeze, PS-08 opens |
| PS-05 | One station quiet, other playing | 15 | Quiet station's belt stops until someone taps it |
| PS-06 | Month tally | 6 | Next month's PS-04, or PS-07 after the last month |
| PS-07 | Season report | 20 | PS-01 |
| PS-08 | Still There countdown | 10 | PS-01 |
| PS-09 | Staff menu quiet | 60 | PS-01 |

**Sheet: Crew titles**

| Crew titles on the season report |   |   |
|---|---|---|
| Cans sealed in the season as a share of the season goal (the goals of the months played, added up) |   |   |
| Share of season goal | String ID | Title (EN) |
| Under 50% | PS07\_T1 | New Crew |
| 50% up to 99% | PS07\_T2 | Line Crew |
| 100% up to 124% | PS07\_T3 | Lead Crew |
| 125% and up | PS07\_T4 | Record Crew |
| Sorted right = right / (right + wrong), rounded to a whole percent. Missed tomatoes are shown on the tally but do not count in it. |   |   |

**Sheet: Greybox runs**

| Greybox runs, shop floor, build 0.6.2 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Employees' kids and a Scout troop. Both stations added together on two-player runs. Missed = went off the end or still on the belt at 0:00. |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Players | Ages | Month | Cans Whole | Cans Sauce | Right | Wrong | Missed | Note |
| 1 | 2026-09-11 | 1 | 9 | July | 2 | 1 | 19 | 4 | 2 |   |
| 1 | 2026-09-11 | 1 | 9 | August | 3 | 1 | 26 | 4 | 3 |   |
| 1 | 2026-09-11 | 1 | 9 | September | 3 | 0 | 25 | 11 | 4 |   |
| 2 | 2026-09-11 | 2 | 8, 11 | July | 6 | 2 | 44 | 4 | 2 |   |
| 2 | 2026-09-11 | 2 | 8, 11 | August | 6 | 2 | 53 | 8 | 5 |   |
| 2 | 2026-09-11 | 2 | 8, 11 | September | 6 | 4 | 64 | 8 | 8 |   |
| 3 | 2026-09-11 | 1 | 7 | July | 3 | 1 | 23 | 1 | 1 | Dad helped |
| 3 | 2026-09-11 | 1 | 7 | August | 3 | 2 | 26 | 0 | 7 |   |
| 3 | 2026-09-11 | 1 | 7 | September | 3 | 2 | 31 | 7 | 2 |   |
| 4 | 2026-09-11 | 2 | 10, 10 | July | 5 | 2 | 41 | 6 | 3 |   |
| 4 | 2026-09-11 | 2 | 10, 10 | August | 6 | 2 | 52 | 12 | 2 |   |
| 4 | 2026-09-11 | 2 | 10, 10 | September | 7 | 3 | 65 | 13 | 2 |   |
| 5 | 2026-09-11 | 1 | 12 | July | 2 | 1 | 20 | 2 | 3 |   |
| 5 | 2026-09-11 | 1 | 12 | August | 3 | 1 | 27 | 3 | 3 |   |
| 5 | 2026-09-11 | 1 | 12 | September | 2 | 1 | 27 | 5 | 8 |   |
| 6 | 2026-09-11 | 2 | 6, 9 | July | 6 | 2 | 46 | 1 | 3 | Asked what Feed was for |
| 6 | 2026-09-11 | 2 | 6, 9 | August | 8 | 2 | 58 | 1 | 7 |   |
| 6 | 2026-09-11 | 2 | 6, 9 | September | 7 | 4 | 64 | 2 | 14 |   |
| 7 | 2026-09-11 | 1 | 13 | July | 3 | 0 | 20 | 3 | 2 |   |
| 7 | 2026-09-11 | 1 | 13 | August | 2 | 1 | 23 | 8 | 2 |   |
| 7 | 2026-09-11 | 1 | 13 | September | 3 | 2 | 28 | 6 | 6 |   |
| 8 | 2026-09-11 | 2 | 9, 41 | July | 6 | 2 | 44 | 2 | 4 |   |
| 8 | 2026-09-11 | 2 | 9, 41 | August | 7 | 2 | 58 | 3 | 5 |   |
| 8 | 2026-09-11 | 2 | 9, 41 | September | 5 | 4 | 60 | 5 | 15 |   |
| 9 | 2026-09-11 | 2 | 8, 12 | July | 5 | 1 | 38 | 7 | 5 | Right-hand player left in August, came back |
| 9 | 2026-09-11 | 2 | 8, 12 | August | 6 | 2 | 51 | 6 | 9 |   |
| 9 | 2026-09-11 | 2 | 8, 12 | September | 5 | 3 | 61 | 12 | 7 |   |
| 10 | 2026-09-12 | 1 | 10 | July | 1 | 0 | 15 | 5 | 5 |   |
| 10 | 2026-09-12 | 1 | 10 | August | 3 | 1 | 26 | 2 | 5 |   |
| 10 | 2026-09-12 | 1 | 10 | September | 3 | 1 | 25 | 8 | 7 |   |
| 11 | 2026-09-12 | 2 | 7, 8 | July | 4 | 1 | 31 | 7 | 12 |   |
| 11 | 2026-09-12 | 2 | 7, 8 | August | 5 | 1 | 45 | 9 | 12 |   |
| 11 | 2026-09-12 | 2 | 7, 8 | September | 5 | 3 | 58 | 11 | 11 |   |
| 12 | 2026-09-12 | 1 | 11 | July | 2 | 1 | 19 | 2 | 4 |   |
| 12 | 2026-09-12 | 1 | 11 | August | 3 | 1 | 29 | 3 | 1 |   |
| 12 | 2026-09-12 | 1 | 11 | September | 3 | 1 | 29 | 4 | 7 |   |
| 13 | 2026-09-12 | 1 | 14 | July | 3 | 0 | 21 | 3 | 1 |   |
| 13 | 2026-09-12 | 1 | 14 | August | 3 | 2 | 27 | 1 | 5 |   |
| 13 | 2026-09-12 | 1 | 14 | September | 3 | 2 | 32 | 0 | 8 |   |
| 14 | 2026-09-12 | 2 | 9, 11 | July | 5 | 2 | 41 | 4 | 5 | Clean run. Good one for pictures |
| 14 | 2026-09-12 | 2 | 9, 11 | August | 6 | 2 | 52 | 7 | 7 |   |
| 14 | 2026-09-12 | 2 | 9, 11 | September | 6 | 3 | 58 | 12 | 10 |   |
| 15 | 2026-09-12 | 1 | 38 | July | 3 | 1 | 22 | 2 | 1 |   |
| 15 | 2026-09-12 | 1 | 38 | August | 3 | 1 | 23 | 5 | 5 |   |
| 15 | 2026-09-12 | 1 | 38 | September | 2 | 1 | 24 | 3 | 13 |   |
| 16 | 2026-09-12 | 1 | 8 | July | 3 | 1 | 22 | 2 | 1 |   |
| 16 | 2026-09-12 | 1 | 8 | August | 4 | 0 | 26 | 5 | 2 |   |
| 16 | 2026-09-12 | 1 | 8 | September | 2 | 1 | 28 | 5 | 7 |   |
| 17 | 2026-09-12 | 1 | 71 | July | 3 | 0 | 20 | 2 | 3 | Grandmother, first touchscreen game |
| 17 | 2026-09-12 | 1 | 71 | August | 2 | 1 | 25 | 5 | 3 |   |
| 17 | 2026-09-12 | 1 | 71 | September | 3 | 2 | 29 | 4 | 7 |   |
| 18 | 2026-09-12 | 2 | 10, 12 | July | 6 | 2 | 45 | 2 | 3 |   |
| 18 | 2026-09-12 | 2 | 10, 12 | August | 7 | 2 | 58 | 2 | 6 |   |
| 18 | 2026-09-12 | 2 | 10, 12 | September | 6 | 4 | 64 | 3 | 13 |   |
| 19 | 2026-09-12 | 1 | 12 | July | 2 | 0 | 17 | 6 | 2 | Flicked instead of dragging, worked fine |
| 19 | 2026-09-12 | 1 | 12 | August | 3 | 0 | 23 | 6 | 4 |   |
| 19 | 2026-09-12 | 1 | 12 | September | 2 | 1 | 23 | 9 | 8 |   |

… (3 more rows in the original file)

## TSEW\_TouchScreen\_Standards\_r7.pdf

[Open the file](inputs/TSEW_TouchScreen_Standards_r7.pdf) · PDF, 39 KB

```
--- page 1 of 2 ---
Twelfth Street Exhibit Works   Touch Screen Standards, rev 7
Page 1
Touch Screen Standards
Rev 7, March 2, 2026. For every touch game and interactive we build. Interactive Studio: N. Yazzie. Field Service: H.
Santiago.
1. Canvas and units
Lay out at 1920 x 1080 for landscape displays. Sizes below are inches on the glass, because the same pixel count
is a different size on every display. Convert with the active width on the job's mounting sheet, and give pixels on
the drawings.
2. Reach
Anything a visitor has to touch sits between 15 in. and 48 in. above the finish floor, measured to the top of the
touch area. Above that is for display only. Draw the 48 in. line on every mock-up and label it. Full-screen touch is
fine, since part of the screen is always in reach. Staff-only controls are exempt.
3. Touch areas
Item
Smallest size
Remarks
Fixed buttons, switches, targets
2.0 x 2.0 in.
The touch area may be bigger than the art
Things people drag, or hit while they move
3.0 x 3.0 in.
Tomatoes, balls, boats and the like
Gap between touch areas
0.5 in.
Margin to edge of active area
1.0 in.
For text and touch areas. Backgrounds run to the
edge
4. Type and contrast
Use
Smallest cap height
Labels, body copy
0.35 in.
Headings, and anything read during play
0.75 in. for headings, clocks and scores. 0.35 in. for labels on objects
Contrast is at least 4.5:1 for text and 3:1 for icons and large numbers.
5. Color and sound
Never tell two things apart by color alone. Add a shape, a mark or a word. Every sound has something on screen
that says the same thing, so the game works with the volume at zero.
6. Two languages
Give copy room to grow: 30% for lines over 20 letters, double for shorter ones. The language switch names each
language in its own language, and is always in the same place on the screens that have it. On drawings use the
approved copy word for word, and give the string ID.
7. Walking away
Visitors leave in the middle. Every visitor screen has a way back to attract with no one touching it. Where a
screen waits for a visitor, ask before resetting and count down on screen.

--- page 2 of 2 ---
Twelfth Street Exhibit Works   Touch Screen Standards, rev 7
Page 2
8. Screen drawings
Flow and screen sheets are 11 x 17 landscape. Mock-ups use the job's colors, art and real copy, at true 16:9.
They show layout and behavior. Final art comes later.
On the sheet
What it has
Title block
Company, client, job number and name, sheet number and title, stage, rev, date, drawn by. First
issue is rev A.
Sheet numbers
Document number, then two digits: GD-04.01, GD-04.02 and on
Mock-up
Numbered callouts, the 48 in. reach line, the margin
Callout table
Number, item, what it does, string ID, and width x height in px for anything that is touched
In and out
A line at the foot of the sheet: where you come from, where you go, and on what touch or timer
Flowchart symbols
XX-01
Screen name
Screen
Question?
Decision
XX-08
Overlay on another screen
Visitor touch. Label with the button or action.
Timer or system. Label with the seconds or the condition.
Staff only. Label with the action.
```

## Whiteboard\_2026-09-16.jpg

[Open the file](inputs/Whiteboard_2026-09-16.jpg) · picture, 305 KB

Picture, 2080 x 1352 pixels (305 KB).
