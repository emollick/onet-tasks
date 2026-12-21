# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## combat\_rules\_r7.docx

[Open the file](inputs/combat_rules_r7.docx) · Word document, 38 KB

#### Night Shift at Silo 9: combat rules, r7

Matthew Simmons, 4 June 2026. This is what the code does in builds 0.91 and 0.92. If the design doc disagrees with this, the code is what the customer is playing. All numbers in italics below are keys in the tuning workbook. The game runs at 60 frames a second.

##### 1. Shape of a credit

- One credit buys one player start_hearts hearts. The credit ends when they reach zero or the Queen wave (4-5) is survived.

- There are four stages of five waves, 1-1 to 4-5. There are no random waves; everybody sees the same table.

- On zero hearts the player gets a ten-second continue prompt. A continue is a new credit in the log. It comes in at the start of the next wave with start_hearts.

- Credit length is the time from the start of the first wave to the moment the last heart goes. Prompts and attract mode are not counted.

##### 2. Damage

Every number is a whole number. For each pellet that lands:

> damage done = damage − armor, but never less than 1

When a trigger pull is on target, all of the weapon's pellets land. Armor comes off each pellet separately. A bug dies on the trigger pull that takes its HP to zero or below. There is no overkill carry to the next bug and no damage falloff.

Example. Spike Rifle on a solo Husk Beetle: 16 − 3 = 13 a hit, 18 HP, dead on the second hit. Barn Broom on the same bug: 5 × (7 − 3) = 20, dead on the first.

##### 3. Firing

- interval_frames is the gap between trigger pulls with the trigger held. The first pull on a new bug is immediate once the player is on it.

- When the magazine is empty the reload is automatic and takes reload_frames. That replaces the normal gap. Magazines are topped up for free between waves.

- A pull is on target if the reticle circle (hit_radius_px) touches the bug. That is why the wide guns log higher accuracy than the narrow ones. Accuracy in the logs is trigger pulls on target divided by trigger pulls.

##### 4. Spawns and strikes

- Bugs appear one at a time, spawn_spacing_frames apart, starting at frame zero of the wave. With two live players each lane has its own spawner running at the same spacing.

- The spawner picks whichever type has the largest share of its count still to come. Ties go to the type lower down the Enemies sheet. The Queen always comes first.

- A bug left alive strikes attack_window_frames after it appears, and after that once every two windows until it is killed.

- A strike costs hearts_per_strike, unless the player lost a heart less than mercy_frames ago, in which case it is ignored.

- A wave lasts until the rail finishes (travel_s) or the last bug is dead, whichever is later. Then wave_transition.

##### 5. Getting hearts back

- SHARPSHOOTER! If a player survives a wave with accuracy for that wave at or above sharpshooter_threshold, they get sharpshooter_hearts. One credit can earn this at most sharpshooter_max_per_stage times in a stage. The count resets at the start of each stage.

- Heart crate. Every live player gets heart_crate_hearts after surviving wave number heart_crate_wave of each stage.

- Hearts never go above max_hearts.

##### 6. Two players

- The number of live players is read at the start of each wave. If a player drops out part way through, the bugs in that lane retreat and the next wave is built for one.

- Count: each type's count × coop_enemy_count_scalar, rounded down. Bugs are then dealt alternately to the left and right lanes. A player can only hit bugs in their own lane.

- HP: hp × coop_enemy_hp_scalar, rounded down. The Queen is one bug shared by both lanes, so each lane has to take off half of her scaled HP. Armor and attack windows do not scale.

- Both lanes stay on the rail together, so the wave ends for both when the slower lane is clear.

##### 7. Operator setting

The coin-door menu has one difficulty control, 1 to 5. It multiplies attack_window_frames and touches nothing else. Cabinets leave the shop on 3. The setting is not written to the play log.

##### 8. Bot profiles

The soak-test bots use these. They came from watching people in the shop, so treat them as ballpark. "Acquire" is the time from finishing one bug to the first shot at the next, and it wanders about a third either side.

| Profile      | On target, Rivet Gun | Acquire (frames) |
|--------------|----------------------|------------------|
| First go     | 37%                  | 41               |
| Five goes in | 47%                  | 33               |
| Regular      | 56%                  | 27               |
| Matthew      | 66%                  | 23               |

## location\_test\_credits.csv

[Open the file](inputs/location_test_credits.csv) · CSV table, 584 KB

| credit\_id | site | build | start\_local | card\_id | seat | players\_at\_start | weapon | start\_wave | continue\_of | length\_s | last\_wave | end\_reason | shots | hits | hearts\_lost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10001 | FF | 0.91 | 2026-06-01 10:30:43 | FF-00113 | P1 | 1 | Spike Rifle | 1-1 |   | 399.9 | 4-3 | hearts\_out | 335 | 260 | 18 |
| 10002 | PC | 0.91 | 2026-06-01 13:09:35 | PC-7F95F | P1 | 1 | Barn Broom | 1-1 |   | 51.5 | 1-3 | hearts\_out | 30 | 16 | 7 |
| 10003 | PC | 0.91 | 2026-06-01 13:10:32 | PC-7F95F | P1 | 1 | Barn Broom | 1-4 | 10002 | 116.6 | 2-4 | hearts\_out | 76 | 51 | 10 |
| 10004 | PC | 0.91 | 2026-06-01 13:12:58 | PC-7F95F | P1 | 1 | Rivet Gun | 1-1 |   | 105.4 | 2-1 | hearts\_out | 204 | 79 | 6 |
| 10005 | PC | 0.91 | 2026-06-01 14:01:10 |   | P1 | 1 | Rivet Gun | 1-1 |   | 110.8 | 2-1 | hearts\_out | 204 | 87 | 7 |
| 10006 | FF | 0.91 | 2026-06-01 14:03:06 | FF-624D7 | P1 | 2 | Arc Welder | 1-1 |   | 90.3 | 1-5 | hearts\_out | 211 | 89 | 6 |
| 10007 | FF | 0.91 | 2026-06-01 14:03:06 | FF-0734F | P2 | 2 | Rivet Gun | 1-1 |   | 84.9 | 1-5 | hearts\_out | 150 | 61 | 5 |
| 10008 | PC | 0.91 | 2026-06-01 14:03:33 |   | P1 | 1 | Spike Rifle | 1-1 |   | 146.5 | 2-3 | hearts\_out | 108 | 59 | 8 |
| 10009 | FF | 0.91 | 2026-06-01 14:04:42 | FF-0734F | P2 | 2 | Rivet Gun | 2-1 | 10007 | 29.6 | 2-2 | hearts\_out | 72 | 26 | 5 |
| 10010 | FF | 0.91 | 2026-06-01 14:04:44 | FF-624D7 | P1 | 2 | Arc Welder | 2-1 | 10006 | 12.2 | 2-1 | hearts\_out | 80 | 37 | 5 |
| 10011 | FF | 0.91 | 2026-06-01 14:05:18 | FF-0734F | P2 | 1 | Rivet Gun | 2-3 | 10009 | 11.1 | 2-3 | hearts\_out | 52 | 13 | 5 |
| 10012 | PC | 0.91 | 2026-06-01 14:06:04 |   | P1 | 1 | Spike Rifle | 2-4 | 10008 | 19.2 | 2-4 | hearts\_out | 27 | 11 | 5 |
| 10013 | FF | 0.91 | 2026-06-01 14:10:47 |   | P1 | 2 | Spike Rifle | 1-1 |   | 123.4 | 2-2 | hearts\_out | 77 | 36 | 9 |
| 10014 | FF | 0.91 | 2026-06-01 14:10:47 | FF-DCD28 | P2 | 2 | Barn Broom | 1-1 |   | 172.0 | 2-4 | hearts\_out | 87 | 52 | 11 |
| 10015 | FF | 0.91 | 2026-06-01 14:14:23 |   | P1 | 2 | Spike Rifle | 1-1 |   | 90.3 | 1-5 | hearts\_out | 51 | 24 | 7 |
| 10016 | FF | 0.91 | 2026-06-01 14:14:23 | FF-DCD28 | P2 | 2 | Rivet Gun | 1-1 |   | 65.3 | 1-4 | hearts\_out | 118 | 45 | 5 |
| 10017 | FF | 0.91 | 2026-06-01 14:24:33 | FF-6E9D7 | P1 | 2 | Arc Welder | 1-1 |   | 63.0 | 1-4 | hearts\_out | 145 | 54 | 5 |
| 10018 | FF | 0.91 | 2026-06-01 14:24:33 | FF-B9BFF | P2 | 2 | Rivet Gun | 1-1 |   | 107.3 | 2-1 | hearts\_out | 194 | 83 | 7 |
| 10019 | FF | 0.91 | 2026-06-01 14:50:23 | FF-2BE59 | P1 | 1 | Rivet Gun | 1-1 |   | 31.0 | 1-2 | hearts\_out | 67 | 19 | 5 |
| 10020 | FF | 0.91 | 2026-06-01 15:06:12 | FF-53C16 | P1 | 2 | Arc Welder | 1-1 |   | 167.7 | 2-4 | hearts\_out | 471 | 274 | 10 |
| 10021 | FF | 0.91 | 2026-06-01 15:06:12 | FF-6426B | P2 | 2 | Rivet Gun | 1-1 |   | 109.2 | 2-1 | hearts\_out | 188 | 82 | 7 |
| 10022 | PC | 0.91 | 2026-06-01 15:09:04 | PC-B4DD7 | P1 | 2 | Rivet Gun | 1-1 |   | 41.5 | 1-3 | hearts\_out | 77 | 24 | 5 |
| 10023 | PC | 0.91 | 2026-06-01 15:09:04 | PC-9A616 | P2 | 2 | Rivet Gun | 1-1 |   | 41.2 | 1-3 | hearts\_out | 80 | 24 | 5 |
| 10024 | PC | 0.91 | 2026-06-01 15:24:32 | PC-3B955 | P1 | 1 | Rivet Gun | 1-1 |   | 123.0 | 2-2 | hearts\_out | 225 | 99 | 7 |
| 10025 | PC | 0.91 | 2026-06-01 15:26:41 | PC-3B955 | P1 | 1 | Rivet Gun | 2-3 | 10024 | 13.0 | 2-3 | hearts\_out | 52 | 17 | 5 |
| 10026 | FF | 0.91 | 2026-06-01 15:33:15 | FF-8D16C | P1 | 2 | Barn Broom | 1-1 |   | 178.1 | 2-4 | hearts\_out | 98 | 61 | 11 |
| 10027 | FF | 0.91 | 2026-06-01 15:33:15 | FF-37D4D | P2 | 2 | Rivet Gun | 1-1 |   | 84.9 | 1-5 | hearts\_out | 154 | 62 | 5 |
| 10028 | FF | 0.91 | 2026-06-01 15:35:01 | FF-37D4D | P2 | 2 | Rivet Gun | 2-1 | 10027 | 28.1 | 2-2 | hearts\_out | 71 | 21 | 5 |
| 10029 | FF | 0.91 | 2026-06-01 15:36:26 | FF-8D16C | P1 | 1 | Barn Broom | 2-5 | 10026 | 15.0 | 2-5 | hearts\_out | 15 | 7 | 5 |
| 10030 | FF | 0.91 | 2026-06-01 15:47:45 | FF-E8D22 | P1 | 2 | Barn Broom | 1-1 |   | 273.4 | 3-3 | hearts\_out | 166 | 116 | 16 |
| 10031 | FF | 0.91 | 2026-06-01 15:47:45 | FF-3D213 | P2 | 2 | Arc Welder | 1-1 |   | 130.8 | 2-2 | hearts\_out | 316 | 136 | 6 |
| 10032 | FF | 0.91 | 2026-06-01 15:52:31 | FF-E8D22 | P1 | 1 | Barn Broom | 3-4 | 10030 | 39.4 | 3-5 | hearts\_out | 36 | 24 | 6 |
| 10033 | FF | 0.91 | 2026-06-01 15:53:14 | FF-E8D22 | P1 | 1 | Barn Broom | 4-1 | 10032 | 105.1 | 4-4 | hearts\_out | 104 | 74 | 8 |
| 10034 | FF | 0.91 | 2026-06-01 16:50:23 | FF-3360D | P1 | 2 | Rivet Gun | 1-1 |   | 26.8 | 1-2 | hearts\_out | 73 | 19 | 5 |
| 10035 | FF | 0.91 | 2026-06-01 16:50:23 | FF-1CA18 | P2 | 2 | Arc Welder | 1-1 |   | 110.8 | 2-1 | hearts\_out | 244 | 121 | 8 |
| 10036 | FF | 0.91 | 2026-06-01 16:52:28 | FF-1CA18 | P2 | 1 | Arc Welder | 2-2 | 10035 | 26.7 | 2-3 | hearts\_out | 134 | 69 | 5 |
| 10037 | FF | 0.91 | 2026-06-01 17:12:26 | FF-06855 | P1 | 2 | Spike Rifle | 1-1 |   | 107.3 | 2-1 | hearts\_out | 59 | 31 | 8 |
| 10038 | FF | 0.91 | 2026-06-01 17:12:26 | FF-E3E14 | P2 | 2 | Barn Broom | 1-1 |   | 168.6 | 2-4 | hearts\_out | 95 | 53 | 12 |
| 10039 | FF | 0.91 | 2026-06-01 17:46:11 | FF-C1060 | P1 | 2 | Rivet Gun | 1-1 |   | 26.8 | 1-2 | hearts\_out | 91 | 18 | 5 |
| 10040 | FF | 0.91 | 2026-06-01 17:46:11 | FF-64AEA | P2 | 2 | Rivet Gun | 1-1 |   | 45.2 | 1-3 | hearts\_out | 95 | 29 | 5 |
| 10041 | FF | 0.91 | 2026-06-01 17:47:10 | FF-64AEA | P2 | 1 | Rivet Gun | 1-4 | 10040 | 71.6 | 2-2 | hearts\_out | 149 | 75 | 7 |
| 10042 | FF | 0.91 | 2026-06-01 18:13:27 | FF-56E04 | P1 | 2 | Barn Broom | 1-1 |   | 65.3 | 1-4 | hearts\_out | 31 | 15 | 6 |
| 10043 | FF | 0.91 | 2026-06-01 18:13:27 | FF-3334A | P2 | 2 | Arc Welder | 1-1 |   | 92.1 | 1-5 | hearts\_out | 257 | 91 | 5 |
| 10044 | FF | 0.91 | 2026-06-01 18:25:08 | FF-AF805 | P1 | 1 | Barn Broom | 1-1 |   | 31.0 | 1-2 | hearts\_out | 21 | 8 | 6 |
| 10045 | FF | 0.91 | 2026-06-01 18:47:42 | FF-239F5 | P1 | 2 | Rivet Gun | 1-1 |   | 26.8 | 1-2 | hearts\_out | 67 | 14 | 5 |
| 10046 | FF | 0.91 | 2026-06-01 18:47:42 | FF-7A12B | P2 | 2 | Rivet Gun | 1-1 |   | 39.2 | 1-3 | hearts\_out | 72 | 23 | 5 |
| 10047 | PC | 0.91 | 2026-06-01 19:03:40 | PC-3C354 | P1 | 1 | Rivet Gun | 1-1 |   | 66.9 | 1-4 | hearts\_out | 123 | 44 | 5 |
| 10048 | PC | 0.91 | 2026-06-01 19:12:24 | PC-915D4 | P1 | 1 | Spike Rifle | 1-1 |   | 86.7 | 1-5 | hearts\_out | 59 | 30 | 6 |
| 10049 | FF | 0.91 | 2026-06-01 19:13:40 | FF-91D8D | P1 | 2 | Rivet Gun | 1-1 |   | 109.2 | 2-1 | hearts\_out | 180 | 82 | 6 |
| 10050 | FF | 0.91 | 2026-06-01 19:13:40 | FF-4746D | P2 | 2 | Rivet Gun | 1-1 |   | 47.5 | 1-3 | hearts\_out | 96 | 31 | 5 |
| 10051 | FF | 0.91 | 2026-06-01 19:23:39 | FF-283B0 | P1 | 2 | Arc Welder | 1-1 |   | 86.4 | 1-5 | hearts\_out | 210 | 86 | 5 |
| 10052 | FF | 0.91 | 2026-06-01 19:23:39 | FF-3A2EC | P2 | 2 | Spike Rifle | 1-1 |   | 218.2 | 3-1 | hearts\_out | 145 | 91 | 14 |
| 10053 | FF | 0.91 | 2026-06-01 19:25:24 | FF-283B0 | P1 | 2 | Arc Welder | 2-1 | 10051 | 11.4 | 2-1 | hearts\_out | 79 | 32 | 5 |
| 10054 | FF | 0.91 | 2026-06-01 19:27:32 | FF-3A2EC | P2 | 1 | Spike Rifle | 3-2 | 10052 | 35.7 | 3-3 | hearts\_out | 43 | 24 | 6 |
| 10055 | PC | 0.91 | 2026-06-01 19:28:03 |   | P1 | 1 | Rivet Gun | 1-1 |   | 136.1 | 2-2 | hearts\_out | 296 | 119 | 6 |
| 10056 | FF | 0.91 | 2026-06-01 19:30:01 | FF-0204A | P1 | 2 | Barn Broom | 1-1 |   | 63.0 | 1-4 | hearts\_out | 32 | 15 | 5 |
| 10057 | FF | 0.91 | 2026-06-01 19:30:01 | FF-0C1B6 | P2 | 2 | Arc Welder | 1-1 |   | 127.1 | 2-2 | hearts\_out | 335 | 155 | 6 |
| 10058 | FF | 0.91 | 2026-06-01 19:32:43 | FF-0204A | P1 | 2 | Arc Welder | 1-1 |   | 105.4 | 2-1 | hearts\_out | 265 | 112 | 7 |
| 10059 | FF | 0.91 | 2026-06-01 19:32:43 | FF-0C1B6 | P2 | 2 | Arc Welder | 1-1 |   | 145.8 | 2-3 | hearts\_out | 319 | 181 | 8 |

… (6,227 more rows and more columns in the original file)

## location\_test\_observations.docx

[Open the file](inputs/location_test_observations.docx) · Word document, 38 KB

#### Location test: what we saw

Notes from everyone who stood near a cabinet in June, typed up by Kwame Begay. KB = Kwame, AJ = Adaeze Jackson, MS = Matthew Simmons, RF = Robert Franklin. Times are local.

| When     | Site | Who | What                                                                                                                                                                  |
|----------|------|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tue 6/2  | FF   | KB  | Girl about 9 and her brother, both on Rivet Guns because that is where the cursor sits. Over in a minute. "It was easier when I did it by myself."                    |
| Wed 6/3  | FF   | KB  | Dad and son. Son dies on the fourth wave, dad keeps going about 20 seconds more, they leave. Did not look at the continue prompt.                                     |
| Thu 6/4  | FF   | KB  | Slow early afternoon. Stood there from noon and nobody touched it until one o'clock. Weekdays there is never a line.                                                  |
| Fri 6/5  | FF   | AJ  | Counted parties who walked up, looked at the line and went elsewhere, 6 to 8 pm: 27. Nobody waits more than about five minutes.                                       |
| Sat 6/6  | PC   | RF  | Lobby packed before the 7 pm show. People play once and go in. Nobody came back out after.                                                                            |
| Sat 6/6  | TT   | MS  | Barn Broom is the crowd favorite. Guy says "you just point it at the barn." SHARPSHOOTER callout going off practically every wave for him.                            |
| Tue 6/9  | FF   | KB  | First day on 0.92. Asked two of the Broom regulars if it felt different. Neither had noticed.                                                                         |
| Thu 6/11 | TT   | MS  | One of the good players (Spike Rifle) ended on 3-1. His friends use Rivets and die in stage 2. He says he picked the Spike "once I could aim."                        |
| Fri 6/12 | FF   | AJ  | Parties who looked and left, 6 to 8 pm: 28.                                                                                                                           |
| Sat 6/13 | FF   | KB  | Kids love the moths exploding. Nobody under ten has seen a Husk Beetle today. When older ones do meet it they keep firing at the shell and ask if the gun is broken.  |
| Sat 6/13 | FF   | KB  | Grandmother on her own with the Arc Welder, a bit over two minutes on one go. Happy. Asked if it comes with a stool.                                                  |
| Sun 6/14 | PC   | RF  | Two boys arguing about whose fault it was. Both at zero inside the first minute.                                                                                      |
| Wed 6/17 | TT   | MS  | Bradley has the coin door open when I arrive. Says he wants the good players off it faster.                                                                           |
| Fri 6/19 | TT   | MS  | Couple on a date, first time, both out in under a minute. "That was quick." Went to the pinball. Two regulars on next, still there when I got my drink and came back. |
| Sat 6/20 | FF   | AJ  | Parties who looked and left, 6 to 8 pm: 39. About nine o'clock one Broom player held the cabinet for seven and a half minutes on one credit.                          |
| Wed 6/24 | PC   | AJ  | Router was out again yesterday. Cabinet itself ran fine.                                                                                                              |
| Thu 6/25 | FF   | KB  | Asked seven families why they stopped. Four said it was over before they knew what to do. Two had a table call. One did not like bugs.                                |
| Sat 6/27 | FF   | AJ  | Parties who looked and left, 6 to 8 pm: 26. Regulars do let kids go ahead of them, mostly.                                                                            |
| Sat 6/27 | FF   | AJ  | Spike Rifle: watched a first-timer pick it because it looks best. Out on the second wave.                                                                             |
| Sun 6/28 | FF   | KB  | Heart crate: a kid cheered when it dropped after the fifth wave. First one I have seen a small kid reach all weekend.                                                 |

## location\_test\_site\_log.xlsx

[Open the file](inputs/location_test_site_log.xlsx) · Excel workbook, 11 KB

**Sheet: Sites**

| site | location | contact | type | price per credit | hours | notes |
|---|---|---|---|---|---|---|
| FF | Flatland Family Fun, Salina | Joan Burns, owner | Family entertainment center, 62 games | \$1.25 | Mon-Thu 11-9, Fri 11-11, Sat 10-11, Sun 12-8 | Every play is on a reloadable card. Card FF-00113 is the house card: techs and closers use it for opening checks and after hours. It plays free and does not turn the meter. |
| TT | The Tilted Token, Manhattan | Bradley Sorensen, owner | Bar arcade, 38 games | \$1.00 | Tue-Thu 4-12, Fri-Sat 3-12, Sun 2-8, closed Mon | Cards. Mostly students and after-work crowd, 21+ after 8. |
| PC | Post Rock Cinema 8 lobby, Hays | Jacob Garza, route operator | Cinema lobby, 11 games | \$1.25 | Daily 12-10 | Most people tap a bank card or use bills. Those credits have no card\_id. |

**Sheet: Daily meter**

| date | day | site | paid credits | takings \$ | note |
|---|---|---|---|---|---|
| 2026-06-01 | Mon | FF | 50 | 62.5 | Install day, opened on time |
| 2026-06-01 | Mon | TT |   |   | Closed |
| 2026-06-01 | Mon | PC | 17 | 21.25 |   |
| 2026-06-02 | Tue | FF | 68 | 85 |   |
| 2026-06-02 | Tue | TT | 17 | 17 |   |
| 2026-06-02 | Tue | PC | 48 | 60 |   |
| 2026-06-03 | Wed | FF | 47 | 58.75 |   |
| 2026-06-03 | Wed | TT | 12 | 12 |   |
| 2026-06-03 | Wed | PC | 40 | 50 |   |
| 2026-06-04 | Thu | FF | 83 | 103.75 |   |
| 2026-06-04 | Thu | TT | 19 | 19 |   |
| 2026-06-04 | Thu | PC | 16 | 20 |   |
| 2026-06-05 | Fri | FF | 232 | 290 |   |
| 2026-06-05 | Fri | TT | 71 | 71 |   |
| 2026-06-05 | Fri | PC | 54 | 67.5 |   |
| 2026-06-06 | Sat | FF | 261 | 326.25 |   |
| 2026-06-06 | Sat | TT | 59 | 59 |   |
| 2026-06-06 | Sat | PC | 90 | 112.5 |   |
| 2026-06-07 | Sun | FF | 133 | 166.25 |   |
| 2026-06-07 | Sun | TT | 29 | 29 |   |
| 2026-06-07 | Sun | PC | 41 | 51.25 |   |
| 2026-06-08 | Mon | FF | 93 | 116.25 | v0.92 loaded 9:15 |
| 2026-06-08 | Mon | TT |   |   | Closed |
| 2026-06-08 | Mon | PC | 20 | 25 | v0.92 loaded 10:40 |
| 2026-06-09 | Tue | FF | 94 | 117.5 |   |
| 2026-06-09 | Tue | TT | 24 | 24 | v0.92 loaded Monday while closed |
| 2026-06-09 | Tue | PC | 58 | 72.5 |   |
| 2026-06-10 | Wed | FF | 110 | 137.5 |   |
| 2026-06-10 | Wed | TT | 39 | 39 |   |
| 2026-06-10 | Wed | PC | 32 | 40 |   |
| 2026-06-11 | Thu | FF | 124 | 155 |   |
| 2026-06-11 | Thu | TT | 42 | 42 |   |
| 2026-06-11 | Thu | PC | 36 | 45 |   |
| 2026-06-12 | Fri | FF | 199 | 248.75 |   |
| 2026-06-12 | Fri | TT | 50 | 50 |   |
| 2026-06-12 | Fri | PC | 41 | 51.25 |   |
| 2026-06-13 | Sat | FF | 235 | 293.75 | Queue most of the evening |
| 2026-06-13 | Sat | TT | 73 | 73 |   |
| 2026-06-13 | Sat | PC | 61 | 76.25 | Opening weekend, lobby full |
| 2026-06-14 | Sun | FF | 106 | 132.5 |   |
| 2026-06-14 | Sun | TT | 36 | 36 |   |
| 2026-06-14 | Sun | PC | 50 | 62.5 |   |
| 2026-06-15 | Mon | FF | 144 | 180 |   |
| 2026-06-15 | Mon | TT |   |   | Closed |
| 2026-06-15 | Mon | PC | 45 | 56.25 |   |
| 2026-06-16 | Tue | FF | 118 | 147.5 |   |
| 2026-06-16 | Tue | TT | 47 | 47 |   |
| 2026-06-16 | Tue | PC | 25 | 31.25 |   |
| 2026-06-17 | Wed | FF | 108 | 135 |   |
| 2026-06-17 | Wed | TT | 52 | 52 | Operator setting turned from 3 to 5 before opening (B. Sorensen). Left at 5. |
| 2026-06-17 | Wed | PC | 25 | 31.25 |   |
| 2026-06-18 | Thu | FF | 126 | 157.5 |   |
| 2026-06-18 | Thu | TT | 28 | 28 |   |
| 2026-06-18 | Thu | PC | 22 | 27.5 |   |
| 2026-06-19 | Fri | FF | 181 | 226.25 | P2 trigger sticky, cleaned at close |
| 2026-06-19 | Fri | TT | 44 | 44 |   |
| 2026-06-19 | Fri | PC | 48 | 60 |   |
| 2026-06-20 | Sat | FF | 260 | 325 |   |
| 2026-06-20 | Sat | TT | 80 | 80 |   |

… (25 more rows in the original file)

**Sheet: Weekly**

| week | site | paid credits | takings \$ |
|---|---|---|---|
| Week 1 | FF | 874 | 1092.5 |
| Week 1 | TT | 207 | 207 |
| Week 1 | PC | 306 | 382.5 |
| Week 2 | FF | 961 | 1201.25 |
| Week 2 | TT | 264 | 264 |
| Week 2 | PC | 298 | 372.5 |
| Week 3 | FF | 1093 | 1366.25 |
| Week 3 | TT | 286 | 286 |
| Week 3 | PC | 246 | 307.5 |
| Week 4 | FF | 1197 | 1496.25 |
| Week 4 | TT | 281 | 281 |
| Week 4 | PC | 236 | 295 |

**Sheet: Neighbors**

| site | comparison | average weekly takings \$, June |
|---|---|---|
| FF | Floor average, video games | 402 |
| FF | Best video game on the floor (4-seat racer) | 1385 |
| TT | Floor average, video games | 151 |
| TT | Best video game on the floor | 334 |
| PC | Lobby average, all games | 176 |
| PC | Best game in the lobby | 318 |

## location\_test\_waves.csv

[Open the file](inputs/location_test_waves.csv) · CSV table, 918 KB

| credit\_id | wave | players | hearts\_in | hearts\_lost | hearts\_gained | shots | hits | secs |
|---|---|---|---|---|---|---|---|---|
| 10001 | 1-1 | 1 | 5 | 0 | 1 | 6 | 4 | 18.0 |
| 10001 | 1-2 | 1 | 6 | 0 | 1 | 7 | 6 | 19.0 |
| 10001 | 1-3 | 1 | 7 | 0 | 1 | 8 | 7 | 20.0 |
| 10001 | 1-4 | 1 | 8 | 0 | 0 | 11 | 8 | 20.0 |
| 10001 | 1-5 | 1 | 8 | 2 | 2 | 13 | 10 | 22.0 |
| 10001 | 2-1 | 1 | 8 | 0 | 0 | 12 | 9 | 20.0 |
| 10001 | 2-2 | 1 | 8 | 0 | 0 | 15 | 12 | 21.0 |
| 10001 | 2-3 | 1 | 8 | 0 | 0 | 13 | 12 | 21.0 |
| 10001 | 2-4 | 1 | 8 | 1 | 1 | 20 | 14 | 22.0 |
| 10001 | 2-5 | 1 | 8 | 0 | 0 | 20 | 17 | 24.0 |
| 10001 | 3-1 | 1 | 8 | 3 | 1 | 23 | 15 | 22.0 |
| 10001 | 3-2 | 1 | 6 | 0 | 1 | 24 | 18 | 23.7 |
| 10001 | 3-3 | 1 | 7 | 0 | 1 | 23 | 19 | 24.1 |
| 10001 | 3-4 | 1 | 8 | 0 | 0 | 26 | 23 | 26.0 |
| 10001 | 3-5 | 1 | 8 | 3 | 2 | 33 | 25 | 29.9 |
| 10001 | 4-1 | 1 | 7 | 4 | 1 | 33 | 24 | 27.1 |
| 10001 | 4-2 | 1 | 4 | 0 | 1 | 29 | 27 | 28.0 |
| 10001 | 4-3 | 1 | 5 | 5 | 0 | 19 | 10 | 12.0 |
| 10002 | 1-1 | 1 | 5 | 0 | 1 | 6 | 4 | 18.0 |
| 10002 | 1-2 | 1 | 6 | 2 | 1 | 10 | 6 | 19.0 |
| 10002 | 1-3 | 1 | 5 | 5 | 0 | 14 | 6 | 14.5 |
| 10003 | 1-4 | 1 | 5 | 1 | 1 | 9 | 8 | 20.0 |
| 10003 | 1-5 | 1 | 5 | 2 | 2 | 16 | 10 | 22.0 |
| 10003 | 2-1 | 1 | 5 | 1 | 1 | 11 | 8 | 20.0 |
| 10003 | 2-2 | 1 | 5 | 4 | 0 | 17 | 10 | 22.6 |
| 10003 | 2-3 | 1 | 1 | 0 | 1 | 12 | 10 | 21.0 |
| 10003 | 2-4 | 1 | 2 | 2 | 0 | 11 | 5 | 11.0 |
| 10004 | 1-1 | 1 | 5 | 0 | 0 | 19 | 8 | 18.0 |
| 10004 | 1-2 | 1 | 5 | 0 | 0 | 23 | 12 | 19.0 |
| 10004 | 1-3 | 1 | 5 | 1 | 0 | 33 | 14 | 20.0 |
| 10004 | 1-4 | 1 | 4 | 0 | 0 | 34 | 16 | 20.0 |
| 10004 | 1-5 | 1 | 4 | 3 | 1 | 74 | 20 | 22.0 |
| 10004 | 2-1 | 1 | 2 | 2 | 0 | 21 | 9 | 6.4 |
| 10005 | 1-1 | 1 | 5 | 0 | 0 | 23 | 8 | 18.0 |
| 10005 | 1-2 | 1 | 5 | 0 | 0 | 25 | 12 | 19.0 |
| 10005 | 1-3 | 1 | 5 | 0 | 1 | 23 | 14 | 20.0 |
| 10005 | 1-4 | 1 | 6 | 0 | 0 | 31 | 16 | 20.0 |
| 10005 | 1-5 | 1 | 6 | 2 | 1 | 50 | 20 | 22.0 |
| 10005 | 2-1 | 1 | 5 | 5 | 0 | 52 | 17 | 11.8 |
| 10006 | 1-1 | 2 | 5 | 0 | 0 | 25 | 12 | 18.0 |
| 10006 | 1-2 | 2 | 5 | 0 | 1 | 25 | 15 | 19.0 |
| 10006 | 1-3 | 2 | 6 | 1 | 0 | 41 | 18 | 20.0 |
| 10006 | 1-4 | 2 | 5 | 3 | 0 | 64 | 21 | 20.0 |
| 10006 | 1-5 | 2 | 2 | 2 | 0 | 56 | 23 | 13.3 |
| 10007 | 1-1 | 2 | 5 | 0 | 0 | 22 | 9 | 18.0 |
| 10007 | 1-2 | 2 | 5 | 1 | 0 | 28 | 12 | 19.0 |
| 10007 | 1-3 | 2 | 4 | 2 | 0 | 32 | 13 | 20.0 |
| 10007 | 1-4 | 2 | 2 | 0 | 0 | 39 | 18 | 20.0 |
| 10007 | 1-5 | 2 | 2 | 2 | 0 | 29 | 9 | 7.9 |
| 10008 | 1-1 | 1 | 5 | 0 | 0 | 7 | 4 | 18.0 |
| 10008 | 1-2 | 1 | 5 | 1 | 0 | 14 | 6 | 19.0 |
| 10008 | 1-3 | 1 | 4 | 1 | 1 | 11 | 7 | 20.0 |
| 10008 | 1-4 | 1 | 4 | 1 | 0 | 17 | 8 | 20.0 |
| 10008 | 1-5 | 1 | 3 | 2 | 1 | 19 | 10 | 22.0 |
| 10008 | 2-1 | 1 | 2 | 1 | 0 | 17 | 9 | 20.4 |
| 10008 | 2-2 | 1 | 1 | 0 | 1 | 15 | 12 | 21.0 |
| 10008 | 2-3 | 1 | 2 | 2 | 0 | 8 | 3 | 6.1 |
| 10009 | 2-1 | 2 | 5 | 1 | 0 | 32 | 13 | 20.0 |
| 10009 | 2-2 | 1 | 4 | 4 | 0 | 40 | 13 | 9.6 |

… (32,963 more rows in the original file)

## night\_shift\_tuning\_v0.92.xlsx

[Open the file](inputs/night_shift_tuning_v0.92.xlsx) · Excel workbook, 11 KB

**Sheet: Weapons**

| weapon\_id | name | damage | pellets | interval\_frames | magazine | reload\_frames | hit\_radius\_px | note |
|---|---|---|---|---|---|---|---|---|
| W1 | Rivet Gun | 5 | 1 | 9 | 24 | 66 | 30 | Default on the select screen. Cursor starts here. |
| W2 | Barn Broom | 7 | 5 | 42 | 6 | 96 | 66 | Spread pattern. Damage is per pellet. |
| W3 | Spike Rifle | 16 | 1 | 36 | 8 | 84 | 38 | Slow, heavy shot. |
| W4 | Arc Welder | 4 | 1 | 6 | 40 | 90 | 36 | Stream weapon. |

**Sheet: Enemies**

| enemy\_id | name | hp | armor | attack\_window\_frames | hearts\_per\_strike | first\_seen | note |
|---|---|---|---|---|---|---|---|
| E1 | Weevil | 10 | 0 | 150 | 1 | 1-1 | Floor crawler, the basic bug |
| E2 | Moth | 6 | 0 | 130 | 1 | 1-2 | Flyer |
| E3 | Husk Beetle | 18 | 3 | 270 | 1 | 2-1 | Plated shell. Audio: "clang" |
| E4 | Borer | 16 | 1 | 200 | 1 | 3-1 | Comes out of the grain |
| E5 | The Queen | 240 | 2 | 180 | 1 | 4-5 | Boss. One per cabinet, shared by both lanes in two-player |

**Sheet: Waves**

| wave | weevil | moth | husk\_beetle | borer | queen | spawn\_spacing\_frames | travel\_s |
|---|---|---|---|---|---|---|---|
| 1-1 | 4 | 0 | 0 | 0 | 0 | 132 | 16 |
| 1-2 | 5 | 1 | 0 | 0 | 0 | 126 | 17 |
| 1-3 | 4 | 3 | 0 | 0 | 0 | 120 | 18 |
| 1-4 | 6 | 2 | 0 | 0 | 0 | 116 | 18 |
| 1-5 | 6 | 4 | 0 | 0 | 0 | 108 | 20 |
| 2-1 | 5 | 2 | 1 | 0 | 0 | 116 | 18 |
| 2-2 | 5 | 3 | 2 | 0 | 0 | 112 | 19 |
| 2-3 | 6 | 2 | 2 | 0 | 0 | 108 | 19 |
| 2-4 | 6 | 4 | 2 | 0 | 0 | 102 | 20 |
| 2-5 | 7 | 4 | 3 | 0 | 0 | 96 | 22 |
| 3-1 | 6 | 3 | 2 | 1 | 0 | 100 | 20 |
| 3-2 | 6 | 4 | 2 | 2 | 0 | 96 | 20 |
| 3-3 | 5 | 6 | 2 | 2 | 0 | 90 | 21 |
| 3-4 | 7 | 4 | 3 | 3 | 0 | 86 | 21 |
| 3-5 | 8 | 5 | 3 | 3 | 0 | 80 | 23 |
| 4-1 | 7 | 5 | 3 | 3 | 0 | 82 | 21 |
| 4-2 | 7 | 6 | 3 | 4 | 0 | 78 | 21 |
| 4-3 | 6 | 8 | 4 | 4 | 0 | 74 | 22 |
| 4-4 | 9 | 6 | 4 | 5 | 0 | 68 | 23 |
| 4-5 | 5 | 4 | 2 | 2 | 1 | 70 | 26 |

**Sheet: Economy**

| key | value | unit | what it does |
|---|---|---|---|
| start\_hearts | 5 | hearts | Hearts on a new credit or a continue |
| max\_hearts | 8 | hearts | Ceiling. Anything over is lost |
| sharpshooter\_threshold | 60 | % of shots | Accuracy in one wave that triggers the SHARPSHOOTER! award |
| sharpshooter\_hearts | 1 | hearts | Hearts per award |
| sharpshooter\_max\_per\_stage | 5 | awards | Most awards one credit can earn in a stage (a stage is five waves) |
| heart\_crate\_hearts | 1 | hearts | Hearts in the stage crate, given to every live player |
| heart\_crate\_wave | 5 | wave in stage | Crate is given when this wave of each stage is survived |
| mercy\_frames | 60 | frames | No second heart can be lost within this time of the last one |
| coop\_enemy\_count\_scalar | 1.5 | x | Enemy count multiplier with two live players |
| coop\_enemy\_hp\_scalar | 1.5 | x | Enemy HP multiplier with two live players |
| wave\_transition | 2 | s | Added after each wave survived |

**Sheet: OperatorSettings**

| setting | label | attack\_window\_multiplier |
|---|---|---|
| 1 | Very easy | 1.25 |
| 2 | Easy | 1.1 |
| 3 | Factory default | 1 |
| 4 | Hard | 0.9 |
| 5 | Very hard | 0.8 |

**Sheet: ChangeLog**

| version | date | by | cell | old | new | reason |
|---|---|---|---|---|---|---|
| 0.84 | 2026-03-19 | S. Hamilton | Waves spacing 2-1 to 2-5 | +8 frames | - | In-house test, stage 2 a wall |
| 0.86 | 2026-04-02 | S. Hamilton | Spike Rifle interval\_frames | 40 | 36 | Nobody picking it in the Thursday sessions |
| 0.87 | 2026-04-13 | S. Hamilton | mercy\_frames | 45 | 60 | Double hits felt unfair |
| 0.90 | 2026-05-04 | S. Hamilton | coop\_enemy\_hp\_scalar | 1.3 | 1.5 | Two staff walked through stage 2 without losing a heart |
| 0.91 | 2026-05-22 | S. Hamilton | Arc Welder damage | 3 | 4 | Too slow on Borers. Location-test build |
| 0.92 | 2026-06-07 | S. Hamilton | Barn Broom damage | 8 | 7 | Broom credits running far too long in week 1. Pushed to all three cabinets Monday 8 June before opening |

## operator\_feedback\_thread.eml

[Open the file](inputs/operator_feedback_thread.eml) · email, 2 KB

```
From: Robert Franklin <robert.franklin@ironavenueworks.com>
To: Kimberly Martinez <kimberly.martinez@ironavenueworks.com>
Cc: Susan Hamilton <susan.hamilton@ironavenueworks.com>, Matthew Simmons <matthew.simmons@ironavenueworks.com>
Date: Wed, 01 Jul 2026 16:48:00 -0500
Subject: What the operators want before they order

Kimberly,

I have been round all three operators this week. Good news first: every one of them wants to keep the cabinet through July. Their notes are below. Midcontinent Coin wants our second-test numbers on the July 30 call, and these are the people they will ring to check.

What I am hearing, boiled down, is three things.

1. Knock the Spike Rifle down. Matthew's dashboard has Spike Rifle credits at 160 seconds on average against 103 for the Rivet Gun. Every good player ends up on it. I would take the damage from 16 to 12 and be done.

2. Shorter games. The box earns when people are paying and there is a line at Flatland every Friday and Saturday. If the average came down from about 100 seconds to 75 we would get a third more swipes out of the same evening.

3. Ship it on setting 4 instead of 3. Bradley went to 5 and he likes it.

I know you three have your own views on balance. I only need something I can say to each of them.

Robert

-----
From: Bradley Sorensen, The Tilted Token
Same six or seven guys hold it for five, six minutes each and nobody else gets on. I turned it up to 5 on the 17th. They grumble but it is moving better I think. The Spike gun is the problem if you ask me.

-----
From: Joan Burns, Flatland Family Fun
We love it and so does my line on Saturdays. My only gripe is the little ones. A mom pays for two kids and they are done before she is back from the counter with the pizza. I have had a few ask for their money back and I just load the card again. Please don't make it harder.

-----
From: Jacob Garza, Post Rock Cinema route
Does fine before the big shows. Most of mine play once while they wait. What I can't have is somebody on there eight minutes when the 7:00 lets in. Can you cap it?
```

## play\_log\_fields.txt

[Open the file](inputs/play_log_fields.txt) · text, 1 KB

```
NIGHT SHIFT AT SILO 9 - PLAY LOG FIELDS                         M. Simmons 6/29/2026
Pulled from the three location-test cabinets for June 1 to June 28.

location_test_credits.csv      one row per credit
  credit_id          counts up across all three cabinets in start order
  site               FF, TT, PC (see site log)
  build              tuning build on the cabinet at the time
  start_local        local clock
  card_id            play card. Blank when the credit was bought with bills or a bank tap
  seat               P1 or P2
  players_at_start   live players in the first wave of this credit
  weapon             picked on the select screen, fixed for the credit
  start_wave         1-1 unless it is a continue
  continue_of        credit_id it continues, blank if not a continue
  length_s           first wave start to last heart lost
  last_wave          wave the credit ended in
  end_reason         hearts_out or cleared
  shots, hits        trigger pulls, trigger pulls on target
  hearts_lost, hearts_gained   totals for the credit

location_test_waves.csv        one row per credit per wave
  players            live players at the start of the wave
  hearts_in          hearts at the start of the wave
  secs               time in the wave including the 2 s transition; for the last wave, time until the last heart went

House-card credits are in both files. Operator setting is not logged.
There is no flag for "first time on the game". Use card_id and start_local.
```

## product\_targets\_rev3.pdf

[Open the file](inputs/product_targets_rev3.pdf) · PDF, 3 KB

```
Iron Avenue Amusement Works, Inc.
Night Shift at Silo 9: product targets, rev 3
K. Martinez, May 12, 2026. Replaces rev 2 (February).
These are the play numbers the cabinet has to show before we commit to the first run of 150. They are read
from the play logs at operator setting 3.
#
Target
Number
T1
New players: median length of first credit
120 s or more
T2
New players: first credits that end inside 60 s
10% or fewer
T3
All credits, continues included: average length
95 to 115 s
T4
Regulars: 90th percentile credit length
240 s or less
T5
Weapons, like for like: average credit length against the Rivet Gun
within 10% either way
T6
Two-player against solo, like for like, same weapon: average credit length per
player
90% of solo or better
How we read them
A new player is a card on its first credit. A regular is a card on its tenth credit or later, counting continues.
Credits with no card cannot be placed in either group.
T1, T2, T4, T5 and T6 use credits that start at wave 1-1. T3 uses everything the customer paid for.
Like for like means the same sort of player either way. It is not a comparison of whoever happened to pick
that gun.
Who is buying it
Expected first-run orders by kind of location, from Robert's conversations with Midcontinent Coin:
Family entertainment centers
62%
Cinemas and other lobbies
23%
Bars
15%
A cabinet that does not hold its place on the floor after the first couple of months gets moved to the back
wall or sold. We have seen that with two of our own games. Repeat play is what keeps it out front.
```

## v1.0\_build\_lock.eml

[Open the file](inputs/v1.0_build_lock.eml) · email, 2 KB

```
From: Adaeze Jackson <adaeze.jackson@ironavenueworks.com>
To: Susan Hamilton <susan.hamilton@ironavenueworks.com>, Matthew Simmons <matthew.simmons@ironavenueworks.com>
Cc: Kimberly Martinez <kimberly.martinez@ironavenueworks.com>, Kwame Begay <kwame.begay@ironavenueworks.com>
Date: Thu, 02 Jul 2026 11:05:00 -0500
Subject: v1.0 build lock: what can still move

Hi both,

v1.0 goes on the three test cabinets Monday July 13 before opening and runs to Sunday July 26. It is the same build Midcontinent will be shown, so I have to regress it properly and there is only me.

I can cover SIX changed cells in the tuning workbook. A cell is one value in one row. One wave's spacing is one cell, two waves is two. Changing the factory operator setting counts as one. Please don't send me a seventh.

No code changes. If it isn't in the workbook today it isn't in v1.0.

Kwame and I went through what is already fixed in art, sound and print:

 - attack_window_frames, all bugs. The wind-up animations and warning sounds are cut to them.
 - Wave counts and travel_s. Spawn points are placed by hand along the rail. Spacing is only a number and can move.
 - Reload, magazine, pellets and hit radius on every gun. HUD and reticle art.
 - interval_frames on the Rivet Gun and Arc Welder. Their firing sounds are loops. The Barn Broom and Spike Rifle are single shots, so those two can move, but not under 24 frames or the recoil animation gets cut off.
 - start_hearts, max_hearts, and the Sharpshooter 60% and 1 heart. The decal on the control panel says "5 HEARTS TO START, HOLD UP TO 8. HIT 60% AND EARN A HEART." We have 80 sets printed.
 - coop_enemy_count_scalar, hearts_per_strike and wave_transition. Same reasons.

Everything else in the workbook is yours: damage, enemy HP, armor, spacing, the two-player HP scalar, how often Sharpshooter can pay out, the crate, mercy frames.

I need the workbook by Thursday noon to get it built.

Thanks,
Adaeze
```
