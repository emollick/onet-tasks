# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LDD\_template\_v4.docx

[Open the file](inputs/LDD_template_v4.docx) · Word document, 39 KB

**\[Mission ID\] \[Mission name\]**

Level Design Document

The level design document (LDD) is the one place a person who has never opened the editor can learn how a mission plays. Artists build from it, QA tests from it and curriculum checks it. Write it in the present tense, describe what is in the named build, and use the entity IDs from the export so people can find things. Delete the grey guidance text as you go.

| **Field**                         | **Entry** |
|-----------------------------------|-----------|
| Mission ID and name               |           |
| Document version                  |           |
| Status (Draft / For art / Locked) |           |
| Build described                   |           |
| Owner                             |           |
| Date                              |           |
| Readers                           |           |

#### 1. Mission at a glance

*Half a page. What the player does and why, where it sits in the game, what is new, what the student learns, how long it takes.*

#### 2. Objectives

*Every objective in play order, with what starts it and exactly what completes it.*

| **ID** | **Objective** | **Starts when** | **Complete when** |
|--------|---------------|-----------------|-------------------|
|        |               |                 |                   |
|        |               |                 |                   |

#### 3. Map and critical path

*The top-down with the critical path drawn on it and numbered by beat. Mark optional routes differently from the critical path. One short paragraph on how the space is put together.*

#### 4. Beat by beat

*The main part of the document. One sub-section per beat. For each: where it is, state of the world coming in, what the player sees first, what they do, how the level tells them what to do, what they come away with, and the IDs involved.*

#### 5. Mechanics in this mission

*Each mechanic the mission uses: how it behaves here, the numbers, and what happens at the edges. Don't copy the whole metrics workbook, only what matters in this mission.*

#### 6. World states and access

*If the mission changes the level (water, power, time of day), list each state, what causes it, and which routes are open or closed in each, with the reason. Say how the player always gets back.*

#### 7. Checkpoints and bell break

*Each checkpoint, what sets it, and where the bell break falls.*

| **ID** | **Where** | **Set when** | **Bell break** |
|--------|-----------|--------------|----------------|
|        |           |              |                |
|        |           |              |                |

#### 8. Hints, dialogue and optional finds

*What fires, when, and what it is for. Optional items and how each is reached.*

#### 9. Guidelines for environment art

*What cannot move, what can move a little, what is free. Sightlines. Landmarks. How the player reads what is safe, what is usable and what is out of bounds. Say why, so the artist can make good choices we didn't think of.*

#### 10. Metrics check

*Every jump, climb and drop on the critical path against the level rules, plus the optional ones.*

| **From** | **To** | **Gap (m)** | **Rise (m)** | **Limit** | **Result** |
|----------|--------|-------------|--------------|-----------|------------|
|          |        |             |              |           |            |
|          |        |             |              |           |            |

#### 11. Timing

*Median and slowest time per beat from the latest playtest, total, and each side of the bell break, against the level rules.*

| **Beat** | **Median** | **Slowest** |
|----------|------------|-------------|
|          |            |             |
|          |            |             |

#### 12. Notes for QA

*Order breaks, edge cases and what should happen in each.*

#### 13. Open items

*What is not settled, who has it, when it is due.*

| **Item** | **Owner** | **Due** |
|----------|-----------|---------|
|          |           |         |
|          |           |         |

#### Change log

*Version, date, who, what.*

| **Version** | **Date** | **By** | **Change** |
|-------------|----------|--------|------------|
|             |          |        |            |
|             |          |        |            |

## M07\_entities\_r14.csv

[Open the file](inputs/M07_entities_r14.csv) · CSV table, 8 KB

| id | class | zone | x | y | z | size\_m | init | links | params | gp\_lock | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PS\_01 | player\_start | A | 10.0 | 60.0 | 6.0 |   |   | CP\_01 | face=E | HARD |   |
| CP\_01 | checkpoint | A | 10.0 | 60.0 | 6.0 |   | on |   | trigger=mission\_start | HARD |   |
| OBJ\_01 | objective | A | 10.0 | 60.0 | 6.0 |   | active | NPC\_01 | done=talk(NPC\_01) |   | Find the gauge keeper |
| DLG\_01 | dialogue | A | 14.0 | 60.0 | 6.0 | 3x6 | armed |   | speaker=Pip;once | SOFT | River is brown below the weir, clear above it |
| VIEW\_01 | view\_cone | A | 16.0 | 58.0 | 7.4 |   |   |   | target=mill\_roof(46,12,11.0) | HARD | first look at mill, no props above 6.8 in cone |
| FN\_01 | field\_note | A | 7.0 | 65.0 | 6.0 |   | on |   | note=1 | SOFT | behind trail sign, teaches pickup |
| SIGN\_01 | prop\_sign | A | 8.0 | 64.0 | 6.0 |   |   |   |   | FREE |   |
| BLK\_01 | blocker | A | 5.0 | 59.0 | 6.0 | 0.5x14 | on |   |   | HARD | fallen pine, west edge of play space |
| STEP\_01 | step | A | 25.0 | 54.0 | 5.8 | 1x4 |   |   | 6.0&gt;5.6 in two 0.2 steps | HARD | A to B |
| NPC\_01 | npc | B | 30.0 | 56.0 | 5.6 |   | idle | DLG\_02 | name=Odile Marsh | SOFT | gauge keeper, stands by staff gauge |
| DLG\_02 | dialogue | B | 30.0 | 56.0 | 5.6 |   | armed | OBJ\_02 | speaker=Odile;3 feeds run into the Pound |   | placeholder VO |
| GAUGE\_01 | prop\_gauge | B | 33.5 | 51.0 | 5.6 |   |   | WTR\_01 | marks=0.4\|3.0\|5.0 | HARD | staff gauge on pound wall, shape + colour marks |
| CP\_02 | checkpoint | B | 31.0 | 54.0 | 5.6 |   | off | NPC\_01 | trigger=DLG\_02 end | HARD |   |
| OBJ\_02 | objective | B | 46.0 | 55.6 | 5.6 |   | off | S\_01 | done=logged(S\_01) |   | Sample the river above the weir |
| S\_01 | sample\_point | B | 46.0 | 55.6 | 5.6 |   | off | OBJ\_03 | source=river;ntu=8 | HARD | off north rail |
| G1 | gate\_wheel | B | 34.0 | 53.0 | 5.6 |   | open | WTR\_01 | hold=3.0s;usable=after OBJ\_02 | HARD | intake gate, in Gauge House porch |
| OBJ\_03 | objective | B | 34.0 | 53.0 | 5.6 |   | off | G1 | done=water(LOW) |   | Drain the Pound |
| RAIL\_01 | blocker | B | 50.0 | 50.0 | 5.6 | 32x0.2 | on |   | h=1.1 | HARD | south rail of crest walk, no break except stair head |
| RAIL\_02 | blocker | B | 50.0 | 56.0 | 5.6 | 32x0.2 | on |   | h=1.1 | HARD | north rail |
| DLG\_03 | dialogue | B | 34.0 | 52.0 | 5.6 |   | armed | G1 | speaker=Pip;once;on G1 closed |   | Look at the gauge, it is dropping |
| VIEW\_02 | view\_cone | B | 44.0 | 51.0 | 7.0 |   |   |   | target=culvert\_plume(67,22,0.4) | HARD | brown plume must read from crest walk at LOW and MID |
| HNT\_01 | hint | B | 34.0 | 53.0 | 5.6 |   | off | OBJ\_03 | delay=90s |   | Pip: what feeds the Pound? |
| STAIR\_01 | stair | C | 31.5 | 48.0 | 5.4 | 3x4 |   |   | 5.6&gt;5.4&gt;3.4&gt;0.0 switchback | HARD | West Stair, B down to Pound bed |
| WTR\_01 | water\_volume | C | 50.0 | 34.0 | 3.0 | 40x32 | MID | G1;G2 | LOW=0.4;MID=3.0;HIGH=5.0 | HARD | bed z=0.0 |
| BANK\_01 | bank\_marker | C | 32.0 | 43.0 | 5.6 |   | on | WTR\_01 | sweep return, snaps to nearest dry step | HARD |   |
| LND\_01 | landing | C | 32.0 | 43.0 | 3.4 | 2x2 |   | RAFT\_01 | stop=1;use=MID | HARD |   |
| LND\_02 | landing | C | 32.0 | 45.0 | 5.4 | 2x2 |   | RAFT\_01 | stop=1;use=HIGH | HARD |   |
| RAFT\_01 | cable\_raft | C | 35.0 | 44.0 | 3.0 | 4x4 | stop1 | WTR\_01;BELL\_01;BELL\_02;BELL\_03;BELL\_04 | stops=1\|2\|3;deck=+0.3 | HARD | z is water line |
| RSTP\_01 | raft\_stop | C | 35.0 | 44.0 | 0.0 | 4x4 |   | RAFT\_01 | n=1 | HARD | West Stair |
| RSTP\_02 | raft\_stop | C | 48.0 | 22.0 | 0.0 | 4x4 |   | RAFT\_01 | n=2 | HARD | Mill |
| RSTP\_03 | raft\_stop | C | 68.0 | 36.0 | 0.0 | 4x4 |   | RAFT\_01 | n=3 | HARD | Fish Ladder |
| BELL\_01 | call\_bell | C | 32.5 | 46.0 | 5.4 |   | on | RAFT\_01 | stop=1 | SOFT | on post, reachable from both landings |
| CUL\_01 | culvert\_mouth | C | 69.5 | 22.0 | 0.3 | 1.2 dia | flow | FX\_02 | from=DRN\_01 | HARD |   |
| S\_02 | sample\_point | C | 67.5 | 22.0 | 0.0 |   | off | OBJ\_04 | source=culvert;ntu=210 | HARD | LOW only |
| OBJ\_04 | objective | C | 67.5 | 22.0 | 0.0 |   | off | S\_02;HW\_01 | done=logged(S\_02)+has(HW\_01) |   | Search the Pound bed |
| FX\_02 | fx\_plume | C | 66.0 | 22.0 | 0.4 | 8x5 | on | CUL\_01 | brown;off after RAIN\_01 pass | SOFT |   |
| DLG\_04 | dialogue | C | 58.0 | 28.0 | 0.0 | 6x6 | armed |   | speaker=Pip;once |   | Sediment is thickest on this side |
| PROP\_CART | prop\_wreck | C | 55.0 | 40.0 | 0.0 | 3x2 |   |   |   | SOFT | old ore cart, landmark on the bed |
| ROCK\_03 | prop\_rock | C | 44.0 | 34.0 | 0.0 | 4x3 |   |   |   | FREE |   |
| ROCK\_04 | prop\_rock | C | 60.0 | 45.0 | 0.0 | 3x3 |   |   |   | FREE |   |
| ROCK\_05 | prop\_rock | C | 39.0 | 26.0 | 0.0 | 2x2 |   |   |   | FREE | old r09 gate position, keep 3 m clear to DOOR\_01 |
| HNT\_02 | hint | C | 50.0 | 34.0 | 0.0 |   | off | OBJ\_04 | delay=90s |   | Pip: the mill has a door down here |
| DOOR\_01 | door | D | 40.0 | 18.0 | 0.2 | 1.4x2.4 | open |   |   | HARD | wheel pit door, bed level |
| HW\_01 | key\_item | D | 39.0 | 10.0 | 0.2 |   | on | G2 | name=handwheel;kept until fitted | HARD | hung on the stopped water wheel |
| FN\_02 | field\_note | D | 42.0 | 7.0 | 0.2 |   | on |   | note=2 | SOFT | pit, behind wheel |
| RUB\_01 | blocker | D | 37.5 | 8.0 | 0.2 | 2x3 | on |   |   | HARD | collapsed pit stair, no way up from pit |
| DCK\_02 | dock | D | 46.0 | 19.0 | 3.6 | 4x2 |   | RAFT\_01 | stop=2;use=MID | HARD | mill dock |
| BELL\_02 | call\_bell | D | 44.5 | 18.4 | 3.6 |   | on | RAFT\_01 | stop=2 | SOFT | on dock |
| LAD\_01 | ladder\_kickdown | D | 44.5 | 20.0 | 3.6 | 0.6x3.6 | up |   | kick from top only;stays down | HARD | new in r14, dock to bed |
| DOOR\_02 | door | D | 45.5 | 18.0 | 3.6 | 1.4x2.4 | open |   |   | HARD | main floor door |
| FN\_03 | field\_note | D | 51.0 | 8.0 | 3.6 |   | on |   | note=3 | SOFT | main floor, miller's desk |
| STAIR\_02 | stair | D | 38.0 | 14.0 | 3.6 | 1.6x4 |   |   | 3.6&gt;5.6 | HARD | main floor to gate room |
| G2 | gate\_wheel | D | 44.0 | 10.0 | 5.6 |   | open;no\_wheel | WTR\_01;HW\_01 | hold=3.0s;needs=HW\_01 | HARD | tail gate, spindle bare until HW\_01 fitted |
| OBJ\_05 | objective | D | 44.0 | 10.0 | 5.6 |   | off | G2 | done=reach(gate\_room) |   | Cross to the mill |
| OBJ\_06 | objective | D | 44.0 | 10.0 | 5.6 |   | off | G2 | done=water(HIGH) |   | Fit the handwheel and fill the Pound |
| DLG\_05 | dialogue | D | 44.0 | 11.0 | 5.6 |   | armed | G2 | speaker=Pip;if no HW\_01 |   | Spindle has no wheel. Did we see one? |
| HNT\_03 | hint | D | 44.0 | 11.0 | 5.6 |   | off | OBJ\_06 | delay=90s |   | Pip: if water gets in and can't get out... |
| CP\_03 | checkpoint | B | 32.0 | 49.0 | 5.6 |   | off | HW\_01 | trigger=stair head with HW\_01 | HARD | stair head |
| CP\_04 | checkpoint | D | 46.0 | 9.0 | 5.6 |   | off | G2 | trigger=first water(HIGH);bell\_break=yes | HARD |   |

… (40 more rows in the original file)

## M07\_greybox\_r14\_heights.png

[Open the file](inputs/M07_greybox_r14_heights.png) · picture, 154 KB

Picture, 2400 x 1110 pixels (154 KB).

## M07\_greybox\_r14\_plan.png

[Open the file](inputs/M07_greybox_r14_plan.png) · picture, 272 KB

Picture, 2400 x 1740 pixels (272 KB).

## M07\_greybox\_review\_notes.docx

[Open the file](inputs/M07_greybox_review_notes.docx) · Word document, 39 KB

**M07 greybox review (r13)**

Tuesday 10 March 2026, 2:00 to 3:15 pm, Playroom 2. Notes by Cheryl Ramirez. Updated 18 March after r14 and the playtest.

Present: Anita Chapman, Kayla Smith, Joshua Luna, Agnieszka West, Katherine Harvey, Judith Greene, Emily Gonzalez, Cheryl Ramirez. Diane Wagner sent comments ahead.

#### Decisions

All of these are in r14 (built Friday 13 March). Joshua confirmed each one on the 13th.

| **No.** | **Decision**                                                                                                                                 | **Why**                                                                                                                                                                                                                                             | **Owner**      |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------|
| D1      | Cut the tailrace sample. Three samples: river, culvert, side creek.                                                                          | The fourth repeated the culvert reading and added four minutes. Judith is fine with three.                                                                                                                                                          | Judith, Joshua |
| D2      | Handwheel moves from the Gauge House locker to the stopped water wheel in the wheel pit.                                                     | Gives the player a reason to go into the mill at low water, and they see the wheel before they see the spindle that needs it.                                                                                                                       | Joshua         |
| D3      | HIGH water drops from 5.4 to 5.0.                                                                                                            | At 5.4 the raft deck sat above the balcony floor and the wash came over the gate room sill.                                                                                                                                                         | Agnieszka      |
| D4      | Bell break moves from the mill dock to the gate room, right after the Pound fills.                                                           | Better stopping point, and evens out the two halves.                                                                                                                                                                                                | Kayla, Judith  |
| D5      | Add a kick-down ladder from the mill dock to the bed.                                                                                        | Joshua filled the Pound, went back and shut the intake, rafted to the mill, then opened the tail gate. The Pound drained, the raft grounded and he was stuck up there. Must only open from the top, so the raft is still the way in the first time. | Joshua         |
| D6      | Balcony gate stays shut unless the water is at HIGH.                                                                                         | Emily jumped off at MID and missed the raft.                                                                                                                                                                                                        | Agnieszka      |
| D7      | Fish ladder goes from three spill jets to two. Off time up from 2.0 to 3.0 seconds.                                                          | Younger players were reading the third one as a wall.                                                                                                                                                                                               | Agnieszka      |
| D8      | Settling Yard gets a fifth anchor on the hardstanding. Three of five work.                                                                   | Judith wants a wrong answer that is wrong because no water runs there, as well as one that points the wrong way.                                                                                                                                    | Judith, Joshua |
| D9      | Keep three sightlines clear through art: the mill from the trailhead, the brown plume from the crest walk, the fish ladder from the balcony. | Anita: if players can see where they're going we don't need an arrow.                                                                                                                                                                               | Katherine      |

#### Still open

| **No.** | **Item**                                                                                                                                                                       | **Owner**        | **Due** |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|---------|
| O1      | FL_03 to FL_04 jump measures 2.5 m, just over our critical path number. Everyone made it in the playtest. FL_04 moves 0.1 m west in r15. Art should build to the r15 position. | Agnieszka West   | 27 Mar  |
| O2      | Odile's lines are placeholder. Final text and VO script to come. IDs won't change.                                                                                             | Diane Wagner     | 3 Apr   |
| O3      | Wheel pit reads very dark on the school Chromebooks. Needs a light plan that keeps HW_01 the brightest thing in the room.                                                      | Katherine Harvey | 8 Apr   |
| O4      | Evidence board wording needs curriculum sign-off. Layout is settled.                                                                                                           | Judith Greene    | 1 Apr   |

#### Other notes

- Emily asked for the gate combinations and what is open at each water level to be written down in one place. QA will build the test grid from it.

- Katherine: the vendor needs to know what can't move before anything else. Last time (M05) they rebuilt a ledge 0.4 m higher because it looked better and we lost a week.

- Judith: teachers will ask why the culvert can only be sampled at low water. Worth a line in the doc. At MID and HIGH its mouth is underwater and the Pound dilutes the reading.

- Joshua starts on M09 on 16 March and Kayla covers M07 from then.

## M07\_mission\_outline\_approved.docx

[Open the file](inputs/M07_mission_outline_approved.docx) · Word document, 39 KB

**M07 The Weir at Cold Fork**

Mission outline, v1.0. Approved 6 February 2026 by Anita Chapman (Design Director) and Judith Greene (Curriculum Lead)

| **Item**          | **Detail**                                                                                   |
|-------------------|----------------------------------------------------------------------------------------------|
| Act / order       | Act 2, third mission. Follows M06 Lantern Bridge, leads to M08 The Long Ditch                |
| Players           | Grades 6 to 8, single player, about one class period                                         |
| Outline by        | Diane Wagner (narrative), Joshua Luna (level)                                                |
| New to the player | Two-gate water control. Cable raft was taught in M04, sampling in M02, evidence board in M03 |
| Target length     | 30 to 36 minutes, with one bell break                                                        |

#### Premise

Juno and her survey drone Pip follow the Cold Fork upstream. Below the old mill weir the water has turned brown and the trout eggs downstream are being smothered. Above the weir the river runs clear. Odile Marsh, who has read the staff gauge at Cold Fork for thirty years, knows three streams feed the Mill Pound, but not which one carries the mud. The weir gates are stiff and the mill has been shut since the flood.

Juno has to work the two old gates to drain and fill the Pound, reach each feed, test it and name the source. It turns out to be bare soil washing off the Settling Yard into a forgotten culvert. The yard foreman, Bram Teller, did not know the drain went to the river. He is embarrassed, not a villain, and helps put it right.

#### What the student learns

- Turbidity (in NTU) is a measurement of how cloudy water is, and sediment is a pollutant even when it is only soil.

- Compare readings from more than one place before naming a source.

- A barrier works when it lies across the path of runoff, and a fix is only a fix once it has been tested.

- Standard: NGSS MS-ESS3-3, apply scientific principles to design a method for monitoring and minimizing a human impact on the environment.

#### Mission in eight beats

| **Beat** | **Name**                     | **Zone** | **What happens**                                                                                      | **Feel**            |
|----------|------------------------------|----------|-------------------------------------------------------------------------------------------------------|---------------------|
| 1        | Trailhead arrival            | A        | Brown water below, clear above. First look at the mill across the Pound.                              | Calm, curious       |
| 2        | Gauge House and first sample | B        | Meet Odile. Learn there are three feeds. Sample the river.                                            | Warm, purposeful    |
| 3        | Drain the Pound              | B, C, D  | Close the intake gate. Walk the bed of the Pound, sample the culvert.                                 | Wonder, then unease |
| 4        | Raft to the mill             | C, D     | Bring the water back up and ride the raft to the mill. Bell break here.                               | Steady              |
| 5        | Fill the Pound               | D        | Fit the handwheel from the Gauge House locker, shut the tail gate, watch the Pound fill.              | The big moment      |
| 6        | Fish ladder                  | E        | Ride out at the new height. Climb past three spill jets. Sample the side creek.                       | Brisk, physical     |
| 7        | Evidence board               | E        | Fourth sample from the tailrace on the way. Compare readings, name the source.                        | Quiet, thinking     |
| 8        | Settling Yard                | F        | Four places for straw wattles, three that work. Run the rain test. Water clears. Leave by footbridge. | Hopeful, satisfying |

#### Tone and limits

- No enemies and no fail state. Deep water carries Juno back to the bank.

- Nobody is to blame on purpose. Bram should come across as someone who wants to help.

- Spoken lines 25 words or fewer, reading level grade 6 or below.

- The mill is worn and quiet, not haunted.

## M07\_playtest\_2026-03-17.xlsx

[Open the file](inputs/M07_playtest_2026-03-17.xlsx) · Excel workbook, 9 KB

**Sheet: Times**

| M07 r14 playtest, Tuesday 17 March 2026, Bayview after-school group. Time per beat, mm:ss |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tester | Grade | Device | Beat 1 | Beat 2 | Beat 3 | Beat 4 | Beat 5 | Beat 6 | Beat 7 | Beat 8 | Sweeps | Hints | Field notes | Remarks |
| P01 | 6 | Chromebook | 00:02 | 00:03 | 00:09 | 00:03 | 00:03 | 00:05 | 00:03 | 00:07 | 2 | 2 | 2 |   |
| P02 | 6 | iPad | 00:02 | 00:04 | 00:06 | 00:04 | 00:02 | 00:06 | 00:03 | 00:09 | 1 | 1 | 3 |   |
| P03 | 7 | Chromebook | 00:01 | 00:03 | 00:07 | 00:03 | 00:02 | 00:04 | 00:02 | 00:06 | 0 | 1 | 1 | First try at every jump |
| P04 | 8 | Chromebook | 00:01 | 00:03 | 00:05 | 00:03 | 00:02 | 00:04 | 00:02 | 00:07 | 1 | 0 | 4 | Went to mill without the handwheel, came back for it |
| P05 | 6 | Chromebook | 00:02 | 00:03 | 00:08 | 00:03 | 00:02 | 00:05 | 00:03 | 00:07 | 4 | 3 | 1 | Two sweeps at SPILL\_02, two off the bed stair at MID |
| P06 | 7 | iPad | 00:02 | 00:02 | 00:07 | 00:03 | 00:02 | 00:05 | 00:02 | 00:06 | 1 | 1 | 2 |   |
| P07 | 7 | Chromebook | 00:02 | 00:03 | 00:06 | 00:03 | 00:02 | 00:05 | 00:02 | 00:07 | 2 | 2 | 3 | Sat on the raft at LOW for a while |
| P08 | 8 | Chromebook | 00:01 | 00:03 | 00:07 | 00:03 | 00:02 | 00:04 | 00:02 | 00:06 | 0 | 0 | 5 | Found all five notes |
| P09 | 6 | iPad | 00:01 | 00:04 | 00:08 | 00:04 | 00:03 | 00:05 |   |   | 1 | 1 | 1 | Picked up early by a parent after beat 6. Times to that point are good |
| P10 | 8 | Chromebook | 00:02 | 00:02 | 00:05 | 00:02 | 00:02 | 00:04 | 00:02 | 00:06 | 0 | 1 | 3 |   |
| P11 | 7 | Chromebook | 00:01 | 00:03 | 00:08 | 00:03 | 00:02 | 00:04 | 00:03 | 00:07 | 1 | 1 | 2 |   |
| P12 | 6 | Chromebook | 00:02 | 00:04 | 00:08 | 00:03 | 00:03 | 00:05 | 00:03 | 00:07 | 3 | 2 | 2 | Tried ANCH\_04 first, then understood |

**Sheet: Beat ends**

| Where the clock splits |   |   |
|---|---|---|
| Beat | Starts | Ends |
| 1 | Mission start | DLG\_02 starts |
| 2 | DLG\_02 starts | G1 closed for the first time |
| 3 | G1 closed for the first time | CP\_03 set |
| 4 | CP\_03 set | Player enters the gate room (OBJ\_05 done) |
| 5 | OBJ\_05 done | CP\_04 set |
| 6 | CP\_04 set | S\_03 logged |
| 7 | S\_03 logged | GATE\_03 opens |
| 8 | GATE\_03 opens | END\_01 |

**Sheet: What we saw**

| What we saw |   |   |
|---|---|---|
| Beat | Note | Testers |
| 1 | Nearly everyone stopped to look at the mill. The view works | 10 |
| 2 | Nobody missed the three feeds line. Several went straight to G1 before sampling and found it would not turn yet | 4 |
| 3 | Walking on the empty bed is the bit they talked about afterwards | 9 |
| 3 | Squinting at the screen in the wheel pit, all on Chromebooks | 5 |
| 3 | Crossed at MID and reached the bare spindle without the handwheel. Pip's line sent them back | 1 |
| 4 | Opened G1 again without help | 8 |
| 5 | Cheered or said wow as the Pound filled | 6 |
| 6 | Waited for one full cycle at SPILL\_01, then went | 11 |
| 6 | Tried FL\_05 for the field note, made it | 5 |
| 7 | Chose the side creek first because it looked dirtier in the light | 2 |
| 8 | First rain test failed, moved a wattle, passed the second time | 6 |
| 8 | Passed first time | 5 |

## Watershed\_mechanics\_and\_metrics.xlsx

[Open the file](inputs/Watershed_mechanics_and_metrics.xlsx) · Excel workbook, 12 KB

**Sheet: Player**

| Player metrics (Juno). Metres and seconds. Rev 3.2, 12 March 2026, A. West |   |   |   |
|---|---|---|---|
| Metric | Value | Unit | Note |
| Height | 1.6 | m |   |
| Capsule radius | 0.35 | m | Doorways 1.2 m or wider |
| Walk speed | 2 | m/s |   |
| Run speed | 4.5 | m/s |   |
| Wade speed | 1.5 | m/s |   |
| Carry speed | 3 | m/s | No jump or climb while carrying |
| Step up, no input | 0.4 | m |   |
| Jump height | 1.1 | m |   |
| Running jump gap, absolute max | 3.2 | m | Edge to edge. Same for landings up to 0.6 m higher |
| Climb (mantle), absolute max | 1.8 | m | From standing surface to ledge |
| Drop, no effect | up to 3.0 | m |   |
| Drop, stumble | over 3.0 to 5.0 | m | 1.5 s recover, no damage |
| Drop, blocked | over 5.0 | m | Juno stops at the edge |
| Wade depth, max | 0.9 | m | Deeper than this is deep water |
| Deep water | sweep |   | Juno cannot swim. She is carried to the nearest bank marker in about 6 s. Nothing is lost |
| Camera | 3rd person, 4.5 m back |   | Eye height 1.5 m. Ceilings 2.8 m or higher |

**Sheet: Mechanics**

| Mechanics library |   |   |   |   |
|---|---|---|---|---|
| Mechanic | Class in export | How it works | Numbers | Edges |
| Gate wheel | gate\_wheel | Hold the use key to turn. Open to closed or closed to open. Intake gate lets river in, tail gate lets the Pound out. | Hold 3.0 s. Let go early and it springs back. | Can be used again at any time. A spindle with no handwheel shows the empty-hub icon. |
| Two-gate water | water\_volume | Both open: MID. Intake closed, tail open: LOW. Intake open, tail closed: HIGH. Both closed: water stays where it is. | 12 s for one level, 24 s for LOW to HIGH or HIGH to LOW. | Gates answer during a change; the water turns round from where it is. |
| Cable raft | cable\_raft, raft\_stop, call\_bell | Stand on the raft, pick a stop, it runs along the cable. A bell at a stop calls it. | Deck 0.3 m above the water line. 2.5 m/s. Needs 0.5 m of water to float. | In less than 0.5 m it sits on the bed, deck 0.5 m up, and won't move or answer a bell. Stays at its stop when the water changes. |
| Sampling | sample\_point | Dip the bottle, read the meter, reading goes in the logbook. | 4 s. NTU set per point. | Each point once. A logged sample is never lost. |
| Evidence board | evidence\_board | Put logged samples on the board, choose a claim, attach the reading that backs it. | Needs all samples for the mission. | An empty slot shows the outline of the missing sample. Wrong claim: Pip asks a question, try again, no limit. |
| Kick-down ladder | ladder\_kickdown | Kick from the top once to drop it. Then climb either way. | Climb 1.5 m/s | Saved at once. Underwater rungs can't be used. |
| Spill jet | hazard\_jet | Timed sheet of water across a path. | On and off time set per jet. | Touching it on is the same as deep water: sweep to the bank marker. |
| Carry item | carry\_spawn | Pick up one, walk, put down at an anchor. Can be picked up again. | One at a time, carry speed. | Dropped items go back to the stack after 20 s. |
| Wattle and rain test | wattle\_anchor, scripted\_event | Set wattles on anchors, pull the lever, watch 20 s of rain and the meter. | Reading depends on how many good anchors are filled. | Not enough: rain stops, wattles stay put, player moves them and runs it again. No limit. |
| Field note | field\_note | Optional page in the logbook. Never needed to finish. | 5 per mission | Kept across replays. |

**Sheet: Level rules**

| Level rules |   |
|---|---|
| Rule | Text |
| LR-01 | Critical path jumps: 2.4 m gap or less. Optional routes: 2.9 m or less. Nothing a player might try should sit between 2.9 and 3.2. |
| LR-02 | Critical path climbs: 1.5 m or less. Optional: 1.8 m or less. |
| LR-03 | Critical path drops: 3.0 m or less. |
| LR-04 | No dead ends. From anywhere the player can stand, in any state, there is a way on without restarting. |
| LR-05 | Checkpoint respawns sit at least 0.3 m above the highest water in the mission. |
| LR-06 | A raft stop has a call bell at every height it can be used from. |
| LR-07 | Each objective that can stall a player has a hint. Hints wait 90 s with no progress and can be switched off. |
| LR-08 | Full mission: median 30 to 36 minutes. Start to bell break, and bell break to end: median 20 minutes or less each. |
| LR-09 | One bell break per mission, on a checkpoint, with nothing timed in progress. |
| LR-10 | Nothing is told by colour alone. Water levels, safe edges and usable things also get a shape, a mark or a sound. |
| LR-11 | A sweep or a wrong answer costs the player 10 s or less. |

**Sheet: Art handoff**

| Lock classes in the export (gp\_lock) |   |   |   |
|---|---|---|---|
| Class | Meaning | Art may | Art may not |
| HARD | The game breaks if this changes | Dress it, texture it, add trim under 0.1 m outside the collision | Move, resize, rotate, block, or change the top surface height |
| SOFT | Place matters, exact spot doesn't | Move up to 0.5 m, rotate, reshape | Move it to another level or out of sight of its trigger. More than 0.5 m needs a yes from level design |
| FREE | Dressing | Anything, including delete | Put it on the critical path or in a view cone |
| (blank) | Logic only, nothing to build |   |   |

**Sheet: Reading the space**

| House rules for reading the space |   |
|---|---|
| Topic | Rule |
| Usable edges | Worn pale stone or rope wrap on any edge the player can climb or jump to. Never use it on one they can't. |
| Gate wheels and levers | Red iron with the round plate behind it. Same shape everywhere in the game. |
| Out of bounds | Blocked by something you would not climb in life: fallen pine, rail, deep water. No invisible walls in view. |
| Water marks | Staff gauge marks: one bar LOW, two bars MID, three bars HIGH, with colour on top. |
| Light | The next goal is the brightest thing in frame, or close to it. |
| Dressing | Keep loose props knee high or lower within 1 m of the critical path. |

**Sheet: Devices**

| Target devices |   |   |   |   |
|---|---|---|---|---|
| Device | Frame rate | Visible triangles | Draw calls | Note |
| School Chromebook (floor spec) | 30 | 180k | 250 | One reflective water surface in view at a time. 8 moving lights per zone, none casting shadows |
| iPad, 9th gen or later | 30 | 300k | 400 |   |
| Desktop browser | 60 | 500k | 600 |   |
