# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## M07\_LDD\_v1.0.docx

[Open the file](output/M07_LDD_v1.0.docx) · Word document, 4.5 MB

**M07 The Weir at Cold Fork**

Level Design Document

[TABLE]

**Where to start.** Pell & Rook: read section 9 first. It opens with what cannot move. Then read sections 3 and 4 for how the mission plays. QA: section 6 is the source for the test grid, and section 12 lists the cases. Curriculum: sections 1, 4 and 8.

**How to read IDs and positions.** Names such as FL_04 are IDs from the r14 editor export. x runs east, y runs north and z is height, all in metres. z 0.0 is the bed of the Mill Pound. The z of a floor, platform or landing is its top surface. LOW, MID and HIGH are the three water levels in the Pound: 0.4, 3.0 and 5.0. O1 to O4 and N1 to N8 are open items in section 13. D1 to D9 are review decisions, listed in the change log.

#### 1. Mission at a glance

Juno and her survey drone Pip follow the Cold Fork upstream. Below the old mill weir the water has turned brown and is smothering trout eggs. Above the weir it runs clear. Odile Marsh, the gauge keeper, knows three feeds run into the Mill Pound but not which one carries the mud. The player works two old gates to drain and fill the Pound, reaches each feed, tests it, names the source and stops it. The source is bare soil washing off the Settling Yard into a forgotten culvert. There are no enemies and no fail state.

| **In the game**        | Act 2, third mission. Follows M06 Lantern Bridge, leads to M08 The Long Ditch. Grades 6 to 8, single player.                                                                                                                                                                  |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **New here**           | Two-gate water control. The raft was taught in M04, sampling in M02 and the evidence board in M03.                                                                                                                                                                            |
| **The student learns** | Turbidity (NTU) measures how cloudy water is, and soil alone can be a pollutant. Compare readings from more than one place before naming a source. A barrier works when it lies across the path of runoff, and a fix only counts once it is tested. Standard: NGSS MS-ESS3-3. |
| **Length**             | Median 33:51 in the 17 March playtest, against a target of 30 to 36 minutes. One bell break, in the mill gate room after beat 5.                                                                                                                                              |
| **Tone**               | Worn and quiet, not haunted. Nobody is to blame on purpose. The yard foreman, Bram Teller, did not know the drain reached the river. He is embarrassed and helps put it right.                                                                                                |

#### 2. Objectives

| **ID** | **Objective**                              | **Starts when**                                    | **Complete when**                                                     |
|--------|--------------------------------------------|----------------------------------------------------|-----------------------------------------------------------------------|
| OBJ_01 | Find the gauge keeper                      | The mission starts                                 | The player talks to Odile (NPC_01)                                    |
| OBJ_02 | Sample the river above the weir            | Odile’s first dialogue (DLG_02) ends               | S_01 is logged                                                        |
| OBJ_03 | Drain the Pound                            | OBJ_02 completes. G1 can be turned from this point | The water reaches LOW                                                 |
| OBJ_04 | Search the Pound bed                       | OBJ_03 completes                                   | S_02 is logged and the player has the handwheel (HW_01). Either order |
| OBJ_05 | Cross to the mill                          | OBJ_04 completes                                   | The player reaches the gate room (z 5.6)                              |
| OBJ_06 | Fit the handwheel and fill the Pound       | OBJ_05 completes                                   | The water reaches HIGH                                                |
| OBJ_07 | Climb the fish ladder and sample the creek | OBJ_06 completes                                   | S_03 is logged                                                        |
| OBJ_08 | Name the source                            | OBJ_07 completes                                   | The right claim is made on EB_01: the culvert, backed by its reading  |
| OBJ_09 | Stop the mud and prove it                  | Bram’s dialogue (DLG_06) ends                      | A rain test on RAIN_01 reads 50 NTU or less                           |

The “complete when” conditions come straight from the export. Start conditions for OBJ_04 to OBJ_08 are read from play order, because the export does not state them. The mission ends at the footbridge (END_01), which opens when OBJ_09 completes.

#### 3. Map and critical path

The level is a ring around a bowl. The Mill Pound, 40 x 32 m, sits in the middle. The trailhead and weir crest are to the north-west, the mill to the south, the fish ladder to the east and the Settling Yard to the south-east. From each place the player can see the next one, but has to change the water to reach it. The raft cable runs from the West Stair to a junction in mid-Pound at (48, 31), then branches to the mill and to the fish ladder. The player crosses the Pound three ways: on foot over the bed at LOW, by raft at MID, and by raft at HIGH. Once she is up the fish ladder, the rest of the route is on foot. Figure 1 shows the whole route. Figure 2 separates the three mill floors, which sit on top of each other in the plan. Figure 3 gives the heights.

(picture: Top-down plan of the mission with the critical path drawn in eight numbered beats from the trailhead to the footbridge, and six optional routes dashed)

**Figure 1.** Critical path on Joshua Luna’s r14 top-down, numbered by beat. Solid lines are the critical path and dashed lines are optional. In beat 3 the two stops on the bed can be done in either order. In beat 8 the line stands for three separate trips, one wattle each. A few labels have been moved clear of the path.

(picture: Three plans of the mill: wheel pit, main floor and gate room, with the path through each)

**Figure 2.** The mill, one floor at a time. Numbers are beats. The export does not give the edge of the gate room floor or say which end of STAIR_02 is the top (N1).

(picture: Section drawing of the mission showing floor heights and the three water levels)

**Figure 3.** Heights along the route, from the r14 greybox. Heights are to scale, distances along the route are not.

#### 4. Beat by beat

Times are medians from the 17 March playtest. “For art” rows say what the beat needs from the environment.

##### Beat 1. Trailhead arrival

Calm and curious. The player sees the problem and the place they are heading for. About 2:08.

| **Where**                 | Zone A, Trailhead, z 6.0, then down to the weir crest, z 5.6.                                                                                              |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **World coming in**       | Water at MID. Both gates open. Raft at stop 1, by the West Stair.                                                                                          |
| **Sees first**            | Juno faces east. From (16, 58) the mill roof shows across the Pound.                                                                                       |
| **Does**                  | Walks east, takes two 0.2 m steps down onto the crest, and talks to Odile in the Gauge House. A field note behind the trail sign teaches optional pickups. |
| **How the level says so** | The mill stands in view across the water. Pip says the river is brown below the weir and clear above it. A fallen pine closes the way back west.           |
| **Comes away with**       | The question: where is the mud coming from?                                                                                                                |
| **IDs**                   | PS_01, CP_01, OBJ_01, DLG_01, VIEW_01, FN_01, SIGN_01, BLK_01, STEP_01, NPC_01                                                                             |
| **For art**               | 10 of 12 testers stopped to look at the mill. Keep that view clear. Nothing in it rises above z 6.8, which is 0.8 m above the ground.                      |

##### Beat 2. Gauge House and first sample

Warm and purposeful. The player gets the job and a clean reading to compare against. About 3:42.

| **Where**                 | Zone B, Gauge House and crest walk, z 5.6.                                                                                                                                                     |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **World coming in**       | MID. G1 will not turn yet.                                                                                                                                                                     |
| **Sees first**            | Odile and the staff gauge on the Pound wall, with one, two and three bars for the three levels.                                                                                                |
| **Does**                  | Hears that three feeds run into the Pound. Walks about 12 m along the crest and samples the river over the north rail: 8 NTU. Returns to the porch and holds G1 for 3.0 s to close the intake. |
| **How the level says so** | Odile’s line, then the sample point ahead on the walk. Four testers went straight to G1 and found it would not turn until the river was sampled. Hint HNT_01 fires after 90 s.                 |
| **Comes away with**       | Three feeds to test, and the clean reading.                                                                                                                                                    |
| **IDs**                   | NPC_01, DLG_02, GAUGE_01, CP_02, OBJ_02, S_01, OBJ_03, G1, RAIL_01, RAIL_02, HNT_01                                                                                                            |
| **For art**               | S_01 should catch the eye from where Odile stands, so it is found before G1.                                                                                                                   |

##### Beat 3. Drain the Pound

Wonder, then unease. The water drops and the player walks where it was. The longest beat, about 7:41.

| **Where**                 | From G1 down the West Stair to the Pound bed (zone C, z 0.0), and into the mill wheel pit (zone D, z 0.2).                                                                                                                                            |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **World coming in**       | G1 has just closed. The water drops from MID to LOW in 12 s.                                                                                                                                                                                          |
| **Sees first**            | The gauge falling, the bed coming into view, and a brown plume against the far east wall.                                                                                                                                                             |
| **Does**                  | Goes down the West Stair and wades the bed, which is under 0.4 m of water. In either order: samples the culvert (210 NTU), and goes through the bed-level door to take the handwheel off the stopped water wheel. Then climbs back up the West Stair. |
| **How the level says so** | The plume marks the culvert and Pip says the sediment is thickest on that side. The ore cart is a landmark on open ground. The wheel pit door stands open. Hint HNT_02 points to that door.                                                           |
| **Comes away with**       | The worst reading of the three, and the handwheel. The player has seen the water wheel before meeting the bare spindle that needs the handwheel.                                                                                                      |
| **IDs**                   | DLG_03, VIEW_02, STAIR_01, WTR_01, OBJ_04, DLG_04, PROP_CART, CUL_01, FX_02, S_02, DOOR_01, HW_01, RUB_01, FN_02, HNT_02, CP_03                                                                                                                       |
| **For art**               | 9 of 12 testers talked about walking the bed afterwards. Five squinted in the wheel pit, all on Chromebooks. HW_01 must be the brightest thing in that room (O3).                                                                                     |

**Why can the culvert only be sampled at LOW?** At MID and HIGH its mouth is underwater and the Pound dilutes the reading. At LOW the culvert water can be tested before it mixes.

##### Beat 4. Raft to the mill

Steady. The player brings the water back and rides across. About 3:29.

| **Where**                 | West Stair head, G1, lower landing LND_01 (z 3.4), raft, mill dock DCK_02 (z 3.6), main floor, STAIR_02, gate room (z 5.6).                                                                              |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **World coming in**       | LOW. G1 closed, G2 open. The raft is sitting on the bed and will not move.                                                                                                                               |
| **Sees first**            | The Gauge House porch and G1, just ahead at the top of the stair.                                                                                                                                        |
| **Does**                  | Opens G1. The water rises to MID in 12 s. Walks down to LND_01, boards the raft and picks the mill stop. The ride takes about 11 s. Steps up 0.3 m to the dock, goes in through DOOR_02 and up STAIR_02. |
| **How the level says so** | The grounded raft shows that it needs water. Eight testers reopened G1 without help. This is the one stall point with no hint (N5).                                                                      |
| **Comes away with**       | How the intake works: open it and the Pound comes back. Optional: kick down the dock ladder, or pick up FN_03.                                                                                           |
| **IDs**                   | CP_03, G1, OBJ_05, LND_01, BELL_01, RAFT_01, RSTP_01, RSTP_02, DCK_02, BELL_02, LAD_01, DOOR_02, FN_03, STAIR_02                                                                                         |
| **For art**               | LND_01, the raft deck and the dock differ by 0.3 m at most at MID. Keep the dock edge clear where the raft meets it.                                                                                     |

##### Beat 5. Fill the Pound

The big moment, and the bell break. About 2:50.

| **Where**                 | Zone D, gate room, z 5.6.                                                                                                                                                             |
|---------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **World coming in**       | MID. Both gates open. The G2 spindle is bare.                                                                                                                                         |
| **Sees first**            | The bare spindle with its round plate, the mount for the wheel they are carrying.                                                                                                     |
| **Does**                  | Fits the handwheel and holds G2 for 3.0 s to close the tail gate. The Pound fills from MID to HIGH in 12 s.                                                                           |
| **How the level says so** | OBJ_06 names the job. Without the handwheel, Pip asks if they saw one. Hint HNT_03: if water gets in and can’t get out...                                                             |
| **Comes away with**       | Control of both gates, and the way out by the balcony. CP_04 sets at HIGH and the bell break falls here.                                                                              |
| **IDs**                   | OBJ_06, G2, HW_01, DLG_05, HNT_03, CP_04                                                                                                                                              |
| **For art**               | Six testers cheered or said wow as the Pound filled. The player must see the water rise from G2. The export lists no window or opening, so ask before closing up the north wall (N1). |

##### Beat 6. Fish ladder

Brisk and physical. The player rides out at the new height and climbs. About 5:05.

| **Where**                 | Balcony BALC_01 (z 5.6), raft, then zone E from FL_00 (z 5.8) up to FL_04 (z 8.2).                                                                                                                                   |
|---------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **World coming in**       | HIGH. G1 open, G2 closed. The balcony gate has opened. The raft is at stop 2, deck at 5.3.                                                                                                                           |
| **Sees first**            | The fish ladder across the water from the balcony.                                                                                                                                                                   |
| **Does**                  | Boards the raft and rides about 11 s to stop 3. Climbs 0.5 m onto FL_00, then makes four running jumps, each 0.6 m up. Two of them pass a spill jet that runs 2.0 s and rests 3.0 s. Samples the side creek: 14 NTU. |
| **How the level says so** | The gate opening and the view. 11 of 12 testers watched one full cycle at the first jet, then went. Hint HNT_04: count the spill, then go.                                                                           |
| **Comes away with**       | The third and last sample.                                                                                                                                                                                           |
| **IDs**                   | GATE_02, BALC_01, BELL_03, VIEW_03, RSTP_03, FL_00 to FL_05, BELL_04, SPILL_01, SPILL_02, BANK_02, FN_04, CP_05, OBJ_07, S_03, HNT_04                                                                                |
| **For art**               | Every rise here is the most Juno can do on a long jump. No top surface can go up or down. Build FL_04 to the r15 position (O1). See Figure 6.                                                                        |

##### Beat 7. Evidence board

Quiet and thoughtful. The player compares three readings and makes a claim. About 2:55.

| **Where**                 | Zone E, under the lean-to at (88, 30), z 8.2.                                                                                                                                                                          |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **World coming in**       | HIGH. The water no longer affects the route.                                                                                                                                                                           |
| **Sees first**            | The board under the lean-to, with the shut yard gate beyond it.                                                                                                                                                        |
| **Does**                  | Puts the three samples on the board, chooses a claim and attaches the reading that backs it. The right answer is the culvert, with 210 NTU.                                                                            |
| **How the level says so** | An empty slot shows the outline of the missing sample. After a wrong claim Pip asks a question and the player tries again, with no limit.                                                                              |
| **Comes away with**       | The source, argued from evidence. GATE_03 opens and stays open.                                                                                                                                                        |
| **IDs**                   | EB_01, OBJ_08, GATE_03                                                                                                                                                                                                 |
| **For art**               | Two testers picked the side creek first because it looked dirtier in the light. At 14 NTU it is close to clear. Light and colour it so it does not look muddy. The board’s layout is settled, its wording is not (O4). |

##### Beat 8. Settling Yard

Hopeful and satisfying. The player fixes the cause and proves it. About 7:11.

| **Where**                 | Zone F, z 8.2 falling south-west to 7.0 at the drain.                                                                                                                                                                                                              |
|---------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **World coming in**       | GATE_03 open, CP_06 set. Rain test lever not yet live. Brown plume still running in the Pound.                                                                                                                                                                     |
| **Sees first**            | Bram by the soil heap, and the yard sloping away to the drain.                                                                                                                                                                                                     |
| **Does**                  | Hears from Bram how a wattle works. Carries straw wattles from the stack, one at a time, to anchors on the slope. Pulls the lever and watches 20 s of rain and the meter. Needs 50 NTU or less, which takes all three good anchors. Then leaves by the footbridge. |
| **How the level says so** | The fall of the ground and the runoff marks. Bram’s line. Hint HNT_05: which way does the water run?                                                                                                                                                               |
| **Comes away with**       | A tested fix. With three good anchors the meter reads 28, the plume stops and the water clears.                                                                                                                                                                    |
| **IDs**                   | CP_06, NPC_02, DLG_06, OBJ_09, WTL_01, ANCH_01 to ANCH_05, SPOIL_01, DRN_01, RAIN_01, HNT_05, SHED_01, FN_05, END_01                                                                                                                                               |
| **For art**               | The player must be able to read where water runs and where it doesn’t. Six of 11 testers failed the first rain test, moved a wattle and passed. Five passed first time. See Figure 7.                                                                              |

##### What the student learns, and where

| **Learning point**                                            | **Taught in**    | **Shown by**                                                                                   |
|---------------------------------------------------------------|------------------|------------------------------------------------------------------------------------------------|
| Turbidity is a measurement, and soil alone can be a pollutant | Beats 2, 3 and 6 | Three logged readings: 8, 210 and 14 NTU                                                       |
| Compare more than one place before naming a source            | Beat 7           | EB_01 needs all three samples and a reading to back the claim                                  |
| A barrier works when it lies across the path of runoff        | Beat 8           | ANCH_01 lies along the slope and ANCH_04 sits where no water runs. Neither changes the reading |
| A fix only counts once it has been tested                     | Beat 8           | The mission ends on a passed rain test, not on placing wattles                                 |

#### 5. Mechanics in this mission

[TABLE]

#### 6. World states and access

The two gates set the water, and the water opens and closes routes. This section is the source for QA’s test grid.

###### Gate combinations

| **G1 intake** | **G2 tail** | **Water goes to**     | **When the player sees it**                          |
|---------------|-------------|-----------------------|------------------------------------------------------|
| Open          | Open        | **MID, 3.0**          | Mission start, beats 1 and 2. Again in beat 4        |
| Closed        | Open        | **LOW, 0.4**          | Beat 3                                               |
| Open          | Closed      | **HIGH, 5.0**         | From the end of beat 5 to the end of the mission     |
| Closed        | Closed      | **Holds where it is** | Off the critical path. See “Both gates closed” below |

(picture: Three panels comparing the height of each landing with the water at low, mid and high)

**Figure 4.** What is open at each water level. A tick means the place can be used at that level, and a cross means it can’t. At LOW the dock is reached by LAD_01 only, once it has been kicked down.

###### Routes at each level

| **Route**                          | **LOW 0.4**           | **MID 3.0**      | **HIGH 5.0**     | **Why**                                                           |
|------------------------------------|-----------------------|------------------|------------------|-------------------------------------------------------------------|
| Trailhead to crest walk            | Open                  | Open             | Open             | Above all water                                                   |
| West Stair, crest to LND_02 (5.4)  | Open                  | Open             | Open             | 0.4 above HIGH                                                    |
| West Stair to LND_01 (3.4)         | Open                  | Open             | Closed           | 0.4 above MID, 1.6 under at HIGH                                  |
| West Stair to the Pound bed (0.0)  | Open, wade            | Closed           | Closed           | 3.0 and 5.0 deep. Wading stops at 0.9                             |
| Culvert sample S_02                | Open                  | Closed           | Closed           | Mouth underwater, reading diluted                                 |
| Wheel pit by DOOR_01 (0.2)         | Open                  | Closed           | Closed           | Door underwater. RUB_01 blocks the pit stair at every level       |
| Raft, LND_01 to dock DCK_02        | Closed                | Open             | Closed           | Aground at LOW. Both landings 1.4 or more under at HIGH           |
| Raft, LND_02 to balcony BALC_01    | Closed                | Closed           | Open             | Deck is 2.1 to 2.3 too low at MID                                 |
| Balcony gate GATE_02               | Closed                | Closed           | Open             | Opens only at HIGH (D6)                                           |
| Raft to fish ladder FL_00 (5.8)    | Closed                | Closed           | Open             | At MID the deck is 2.5 below FL_00. Juno can climb 1.8 at most    |
| Ladder LAD_01, dock to bed         | Open once kicked down | Closed           | Closed           | At MID only the top 0.6 is dry                                    |
| Dock, DOOR_02 and main floor (3.6) | Open by LAD_01        | Open by raft     | Closed           | 1.4 under at HIGH. Inside the mill, see N2                        |
| STAIR_02, main floor to gate room  | Open                  | Open             | Closed           | Foot of the stair is under at HIGH (N2)                           |
| Fish ladder FL_00 to FL_04         | Open                  | Open             | Open             | The Pound only controls the way in. Spill jets run at every level |
| Yard gate GATE_03                  | Opens with EB_01      | Opens with EB_01 | Opens with EB_01 | Opens on the right claim, not on water                            |

###### What each turn of a wheel does

| **Water now**  | **Player turns** | **Result**                                      | **Time**                             |
|----------------|------------------|-------------------------------------------------|--------------------------------------|
| MID, both open | G1 closed        | LOW                                             | 12 s                                 |
| MID, both open | G2 closed        | HIGH                                            | 12 s                                 |
| LOW            | G1 opened        | MID                                             | 12 s                                 |
| LOW            | G2 closed        | Holds at LOW                                    | None                                 |
| HIGH           | G2 opened        | MID                                             | 12 s                                 |
| HIGH           | G1 closed        | Holds at HIGH. Raft and balcony gate still work | None                                 |
| Both closed    | G1 opened        | HIGH                                            | 24 s from LOW. Less from higher up   |
| Both closed    | G2 opened        | LOW                                             | 24 s from HIGH. Less from lower down |

**Both gates closed.** The player can stop the water part-way by closing a gate during a change while the other is shut. Example: G2 shut, open G1 at LOW, then close G1 a few seconds later. At an in-between level the balcony gate is shut and landings may not line up with the raft. This can’t trap anyone, because the player is standing at the wheel that moves the water again.

###### How the player always gets back

- **On the bed at LOW:** walk to the West Stair and up to G1.

- **In the wheel pit:** back out through DOOR_01. The player can’t be in the pit when the water rises, because both wheels are elsewhere.

- **In the mill at LOW:** down STAIR_02 to the dock, kick down LAD_01, climb down to the bed and walk to the West Stair. This is why LAD_01 exists (D5). Before it, draining the Pound from the gate room left the raft aground and the player stranded.

- **In the mill at MID:** raft from the dock. If it is at another stop, ring BELL_02.

- **In the mill at HIGH:** raft from the balcony. Ring BELL_03 if it is elsewhere.

- **At the fish ladder or yard:** the Pound stays at HIGH, because both wheels are across the water. The raft is at stop 3 or comes to BELL_04.

- **In deep water:** swept to a bank marker in about 6 s. BANK_01 puts the player on the nearest dry step of the West Stair, with G1 and BELL_01 in reach.

#### 7. Checkpoints and bell break

| **ID** | **Where**                                      | **Set when**                                 | **Bell break** |
|--------|------------------------------------------------|----------------------------------------------|----------------|
| CP_01  | Trailhead (10, 60), z 6.0                      | The mission starts                           | No             |
| CP_02  | Gauge House (31, 54), z 5.6                    | Odile’s dialogue DLG_02 ends                 | No             |
| CP_03  | West Stair head (32, 49), z 5.6                | The player reaches the stair head with HW_01 | No             |
| CP_04  | Mill gate room (46, 9), z 5.6                  | The water first reaches HIGH                 | **Yes**        |
| CP_05  | Top of the fish ladder (88, 36), z 8.2         | The player touches FL_04                     | No             |
| CP_06  | Settling Yard, inside the gate (86, 25), z 8.2 | GATE_03 opens                                | No             |

**The bell break** falls at CP_04, when the Pound has finished filling. The water has stopped and nothing timed is running. The player is dry, 0.6 m above HIGH, with the way out just opened. The outline put the break at the mill dock. It moved in r14 because this is a better stopping point (D4).

The lowest checkpoints sit at z 5.6. The highest water in the mission is the river at 5.2, so all six clear the 0.3 m rule.

#### 8. Hints, dialogue and optional finds

###### Hints

Each hint waits for 90 s without progress. Players can switch hints off. Pip speaks all of them.

| **ID** | **Serves** | **Line**                              | **What it is for**                                                      |
|--------|------------|---------------------------------------|-------------------------------------------------------------------------|
| HNT_01 | OBJ_03     | What feeds the Pound?                 | Points to the intake gate                                               |
| HNT_02 | OBJ_04     | The mill has a door down here         | Points to the wheel pit and handwheel. It does not point to the culvert |
| HNT_03 | OBJ_06     | If water gets in and can’t get out... | Leads to closing the tail gate                                          |
| HNT_04 | OBJ_07     | Count the spill, then go              | Teaches the jet timing                                                  |
| HNT_05 | OBJ_09     | Which way does the water run?         | Leads to anchors across the slope                                       |

###### Dialogue

The lines below give the content of the export’s notes. Odile’s final text and VO script come from Diane Wagner (O2). The IDs will not change. Spoken lines are 25 words or fewer, reading level grade 6 or below.

| **ID** | **Speaker** | **Fires**                                               | **Content and purpose**                                            |
|--------|-------------|---------------------------------------------------------|--------------------------------------------------------------------|
| DLG_01 | Pip         | Once, on entering a 3 x 6 m area at (14, 60)            | River is brown below the weir, clear above it. States the problem  |
| DLG_02 | Odile       | On talking to her                                       | Three feeds run into the Pound. Gives the job. Placeholder         |
| DLG_03 | Pip         | Once, when G1 is closed                                 | Look at the gauge, it is dropping. Links the wheel to the water    |
| DLG_04 | Pip         | Once, on entering a 6 x 6 m area at (58, 28) on the bed | Sediment is thickest on this side. Leads to the culvert            |
| DLG_05 | Pip         | At G2 without HW_01                                     | Spindle has no wheel. Did we see one? Sends the player back for it |
| DLG_06 | Bram        | On talking to him                                       | How a wattle works. The export has no draft line (N7)              |

###### Optional finds

Five field notes. None is needed to finish. Testers found between one and five, and one tester found all five.

| **ID** | **Where**                                | **Water**      | **How it is reached**                                              |
|--------|------------------------------------------|----------------|--------------------------------------------------------------------|
| FN_01  | Trailhead (7, 65), behind the trail sign | Any            | Walk. Teaches pickups                                              |
| FN_02  | Wheel pit (42, 7), behind the wheel      | LOW            | Walk in by DOOR_01                                                 |
| FN_03  | Mill main floor (51, 8), miller’s desk   | MID or LOW     | From the dock. By LAD_01 at LOW                                    |
| FN_04  | On FL_05 (78.8, 41)                      | HIGH to get in | A 2.8 m level jump from FL_02, and back. Five tried it and made it |
| FN_05  | Shed roof (95, 10), z 9.9                | Any            | A 1.7 m climb from the yard. Not while carrying a wattle           |

#### 9. Guidelines for environment art

##### 9.1 What cannot move

Build to the r14 greybox, with one exception: **build FL_04 to its r15 position, 0.1 m further west (centre x 89.4, west edge x 86.4).**

Everything in this section is locked **HARD** in the export. That means the game breaks if it changes.

| **You may**                                                           | **You may not**                                                                   |
|-----------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| Dress it and texture it. Add trim under 0.1 m, outside the collision. | Move it, resize it, rotate it, block it, or change the height of its top surface. |

**These five matter most.** On M05 a ledge was rebuilt 0.4 m higher because it looked better, and we lost a week.

1.  **Fish ladder tops: 5.8, 6.4, 7.0, 7.6, 8.2.** Each step is 0.6 m up. That is the most Juno can gain on a long running jump. Any higher and the jump stops working.

2.  **Fish ladder edges.** The gaps are 1.8, 2.0, 2.2 and 2.4 m, against a critical path limit of 2.4. Don’t shave or round off an edge the player jumps from or lands on.


… (the rest is in the original file)
