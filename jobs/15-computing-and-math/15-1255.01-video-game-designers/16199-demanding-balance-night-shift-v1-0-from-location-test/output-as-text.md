# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## night\_shift\_tuning\_v1.0.xlsx

[Open the file](output/night_shift_tuning_v1.0.xlsx) · Excel workbook, 12 KB

**Sheet: Weapons**

| weapon\_id | name | damage | pellets | interval\_frames | magazine | reload\_frames | hit\_radius\_px | note |
|---|---|---|---|---|---|---|---|---|
| W1 | Rivet Gun | 5 | 1 | 9 | 24 | 66 | 30 | Default on the select screen. Cursor starts here. |
| W2 | Barn Broom | 5 | 5 | 42 | 6 | 96 | 66 | Spread pattern. Damage is per pellet. |
| W3 | Spike Rifle | 16 | 1 | 36 | 8 | 84 | 38 | Slow, heavy shot. |
| W4 | Arc Welder | 4 | 1 | 6 | 40 | 90 | 36 | Stream weapon. |

**Sheet: Enemies**

| enemy\_id | name | hp | armor | attack\_window\_frames | hearts\_per\_strike | first\_seen | note |
|---|---|---|---|---|---|---|---|
| E1 | Weevil | 10 | 0 | 150 | 1 | 1-1 | Floor crawler, the basic bug |
| E2 | Moth | 6 | 0 | 130 | 1 | 1-2 | Flyer |
| E3 | Husk Beetle | 21 | 3 | 270 | 1 | 2-1 | Plated shell. Audio: "clang" |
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
| 3-1 | 6 | 3 | 2 | 1 | 0 | 50 | 20 |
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
| heart\_crate\_hearts | 5 | hearts | Hearts in the stage crate, given to every live player |
| heart\_crate\_wave | 2 | wave in stage | Crate is given when this wave of each stage is survived |
| mercy\_frames | 60 | frames | No second heart can be lost within this time of the last one |
| coop\_enemy\_count\_scalar | 1.5 | x | Enemy count multiplier with two live players |
| coop\_enemy\_hp\_scalar | 1 | x | Enemy HP multiplier with two live players |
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
| 1.0 | 2026-07-09 | S. Hamilton | coop\_enemy\_hp\_scalar | 1.5 | 1 | Bugs took more hits with two players. Weevil was 3 Rivet hits against 2 solo, and 78% of first credits are in pairs. Anything from 1.1 up keeps the third hit |
| 1.0 | 2026-07-09 | S. Hamilton | heart\_crate\_wave | 5 | 2 | Only one first credit in three survives wave 5. Wave 2 puts the crate where new players still are |
| 1.0 | 2026-07-09 | S. Hamilton | heart\_crate\_hearts | 1 | 5 | Near enough a refill for someone in trouble. Worth less to a good player, who is already near the limit of 8 |
| 1.0 | 2026-07-09 | S. Hamilton | Barn Broom damage | 7 | 5 | Runs about half as long again as the Rivet like for like. At 5, with Husk HP at 21, a Husk takes 3 shots, not 1. The June cut from 8 to 7 changed no kill but the Queen |
| 1.0 | 2026-07-09 | S. Hamilton | Husk Beetle hp | 18 | 21 | Pairs with Broom damage 5. Rivet 9 hits to 11 solo, 14 to 11 in two-player. Spike stays at 2 solo. Holds T3 and T4 down |
| 1.0 | 2026-07-09 | S. Hamilton | Waves spacing 3-1 | 100 | 50 | A swarm at the door of stage 3. Shortens the longest credits. New players almost never get this far |

## night\_shift\_v1.0\_balance\_memo.docx

[Open the file](output/night_shift_v1.0_balance_memo.docx) · Word document, 133 KB

**To:** Kimberly Martinez **From:** Susan Hamilton **Cc:** Robert Franklin, Matthew Simmons, Adaeze Jackson  
**Date:** July 9, 2026

**The short answer.** People like the game and it earns. But in June it was over too fast for newcomers and ran too long for experts. I am changing six numbers, the most Adaeze can test. I expect them to fix the newcomer’s game, which is the one that decides whether people come back. I expect to meet five of our six targets, though the first-credit one (T1) has little room to spare. The sixth, the four-minute limit on regulars (T4), is only a little better than even, and it is the one I would let go.

**I need two things from you:** your agreement that T4 gives way first, and a call to Bradley so that the Tilted Token cabinet runs the second test on setting 3.

#### 1. What June says

- **It earns.** Flatland averaged \$1,289 a week and reached \$1,496 in week 4; the best video game on that floor averages \$1,385. The Tilted Token averaged \$260 a week against a floor average of \$151. The cinema averaged \$339, better than the best game in that lobby (\$318), but it slid every week, from \$383 to \$295.

- **Flatland is growing on repeat play.** Credits from people back on a later day went from 116 in week 1 to 631 in week 4, while new cards fell from 477 to 355.

- **Newcomers get too little.** The typical first credit lasts 81 seconds against our target of 120, and 30% are over inside a minute. Of new customers whose first credit was under a minute, 8% came back on another day within a week. Of those who got more than two minutes, 35% did. That is a link, not proof, but it still shows after I allow for how well they aim.

- **Pairs are hit hardest.** Four in five first credits are two people playing together, and our two-player setting makes the bugs tougher. On the Rivet Gun, where the cursor starts, the basic bug takes three hits instead of two. I raised that setting in May and I got it wrong.

- **Long games are mostly the Barn Broom.** It accounts for 89 of the 143 paid credits that ran past five minutes. The same person lasts 44% longer on it than on the Rivet Gun. My June cut to its damage did nothing a customer would notice, because it still killed every ordinary bug in the same number of shots.

The target figures are read the way the target sheet asks: on setting 3, and on the build that went in on June 8. They leave out Flatland’s free house card, week 1, and the Tilted Token after June 17, when Bradley went to setting 5. The logs match the coin meters except for 13 cinema credits lost when the router was down.

(picture)

#### 2. What I am changing

| **Change**                      | **From** | **To** | **Why**                                                                                                                                                              |
|---------------------------------|----------|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bug toughness with two players  | 1.5x     | 1.0x   | Bugs take the same hits with two players as with one. There are still more of them.                                                                                  |
| Wave that drops the heart crate | 5th      | 2nd    | Only a third of first credits survive wave 5. This puts the crate where beginners still are. It drops on the second wave of every stage.                             |
| Hearts in the crate             | 1        | 5      | Close to a full refill for someone in trouble. Hearts still stop at 8, so it is worth less to a good player.                                                         |
| Barn Broom damage per pellet    | 7        | 5      | With the next change, the armored Husk Beetle takes three Broom shots instead of one. Everything else short of the Queen still dies in one, so it stays the fun gun. |
| Husk Beetle health              | 18       | 21     | Needed for the Broom fix, and it trims long games. Pairs still get an easier Husk than in June; solo players get a slightly tougher one.                             |
| Gap between bugs, wave 3-1      | 100      | 50     | A swarm at the door of stage 3. It ends many of the longest games. About 3 first credits in 100 end there.                                                           |

The first three help newcomers. The last three stop that help from making experts’ games even longer. The factory setting stays at 3. I left the Spike Rifle and the SHARPSHOOTER award alone, so the 80 decals we have printed stay true.

#### 3. Where I expect the targets to land

I replayed June’s crowd, with their own aim and choice of gun, through the new numbers. The method reproduces June closely, including two parts I held back as a check: week 1 and Bradley’s setting 5.

[TABLE]

**They pull against each other.** Every heart I give a newcomer also reaches a good player. The chance of meeting T1 to T4 all together is about 40%.

**I would let T4 go first.** It hangs on one wave: about one regular in ten gets past the new 3-1, and the target is read at exactly that tenth. Long games cost us only when there is a line. Short first games can cost us the customer, and family centers are 62% of expected orders. Even if T4 misses at 300 seconds, that is 80 seconds better than June. I could lift its chance to about 80% with a harsher 3-1 (a gap of 40), but fewer of our best customers would ever see the last two stages. I chose not to.

**What still worries me:**

- **Newcomers playing alone.** They are one in five first credits. I expect a typical first credit of about 107 seconds for them, with 12% out inside a minute. Better than June, but short of both targets.

- **The Husk Beetle.** About 73% of first-timers should now reach the stage where it appears, up from 35%. Some already ask if the gun is broken when shots clang off it, and I can’t fix that without new code.

- **Nobody has played these numbers.** Wave 3-1 will be tighter than anything in the game today. I would like Matthew and Adaeze to play it with two players before the build is locked, and to check that a five-heart crate displays properly. If 3-1 causes trouble, put it back to 100. T4 would then miss, at about 300 seconds, and the rest would hold.

#### 4. Robert’s three points

**“Knock the Spike Rifle down.”** No. The 160 against 103 seconds compares good players with beginners, and it includes 48 free credits from Flatland’s house card. The same person lasts about as long on either gun. Cutting its damage to 12 would change nothing for one player before the Queen. In pairs it would double the shots needed for the basic bug. It will still suit experts: I expect regulars to last about 12% longer on it than on the Rivet Gun.

**To tell Bradley:** “Only nine of your 1,038 paid credits in June ran past five minutes: four on the Spike, three on the Rivet, two on the Broom. When the same guys hold it, they are nearly always paying again. Of 52 sittings over five minutes, 51 were two or more credits back to back.”

**“Shorter games.”** Not on average. A third more swipes is only possible while people are waiting, and that is about eight hours a week at Flatland, on Friday and Saturday evenings. At the very best it is worth \$128 a week there, on takings of \$1,289, and the quick way to get there is to end first games sooner, which is the problem we already have. The line is real: Adaeze counted 26 to 39 parties walking away in two hours on those evenings. v1.0 should move it at about the same pace as June, no faster.

**To tell Joan:** “We have made it easier on the little ones. About 5 first games in 100 should end inside a minute, down from 30.” **To tell Jacob:** “We can’t put a timer on this build. But nobody at your site reached eight minutes in June, even with continues, and we expect games over five minutes to become rare: all 16 you had were on the Barn Broom.”

**“Ship on setting 4.”** No, stay on 3. On June’s numbers, 4 would put about 39% of newcomers out inside a minute. On v1.0 it would drop the typical first credit to about 111 seconds, short of our target. After Bradley went to 5, his first-timers out inside a minute went from 25% to 44%. His credits stayed flat (286, then 281 a week) while Flatland’s kept growing, and he had about as many five-minute games as before.

**To tell Bradley:** “Please run the test on 3. After that it is your cabinet, and 4 on the new build is a fair choice for a bar.”

#### 5. How we will judge the second test

I would like us to agree these rules now, before anyone sees a number. I expect about 3,400 credits in the two weeks, with 950 first credits and 430 from regulars. That is enough to judge T1 to T4, but not to split hairs.

|                                                                                  | **Met**         | **Too close to call**                  | **Missed**                           |
|----------------------------------------------------------------------------------|-----------------|----------------------------------------|--------------------------------------|
| T1 Typical first credit                                                          | 120 s or more   | 113 to 119 s                           | under 113 s                          |
| T2 First credits under a minute                                                  | 10% or fewer    | up to 12%                              | over 12%                             |
| T3 Average of all credits                                                        | 95 to 115 s     | up to 3 s outside                      | further out                          |
| T4 Regulars’ credits over 240 s (the same target, read as a share; June was 37%) | 10% or fewer    | up to 13%                              | over 13%                             |
| T5, T6 Compared like for like, never from the dashboard averages                 | inside the band | the margin of error straddles the edge | the whole margin of error is outside |

- **If T1 and T2 are met, we go ahead,** even if T4 is missed. I would then retune wave 3-1 for the production build.

- **If T1 or T2 is missed, we hold the run of 150** and fix the opening before we take orders on it. If either is too close to call, we keep the test running and say so to Midcontinent.

- **The other misses can be tuned later.** If T3 runs over, I would trim the late waves. I would not take hearts back from newcomers.

- **Keep the test clean.** All three cabinets stay on 3, the Tilted Token from before it opens on Tuesday the 14th. We check on every visit, because the log does not record the setting. No changes mid-test. The house card stays out. A July card counts as new only if it was not in June’s log, and regulars’ counts carry on from June.

- **Coming back is an early sign, not a verdict.** Only cards first seen July 13 to 19 will have had a full week to return. In June 18% did.

- **Timing.** The test ends Sunday, July 26. I will pull the logs on Monday and send you and Robert the results on Wednesday the 29th, ahead of Midcontinent’s call on the 30th.

## night\_shift\_v1.0\_workings.xlsx

[Open the file](output/night_shift_v1.0_workings.xlsx) · Excel workbook, 34 KB

**Sheet: Read me**

| Night Shift at Silo 9: workings for v1.0 |   |
|---|---|
| How to follow this |   |
| 1 to 2 | Clean the logs and read June against the targets. |
| 3 to 5 | Compare guns and two-player on equal terms, and count the hits each bug takes. |
| 6 to 8 | Coming back, the line at Flatland, and Bradley's setting 5: the evidence behind the answers to Robert. |
| 9 | A replay model of the game, checked against June. |
| 10 to 11 | The six changes one at a time, what was rejected, and what happens if a cell is moved a notch. |
| 12 to 13 | Forecast for v1.0 with ranges, and what two weeks in July can tell us. |
| How the model works |   |
|   | It takes every June start from wave 1-1, with that customer's gun, partner and aim as logged, and plays it again on a new set of numbers, frame by frame, under combat rules r7. Continues are included at the June rate for that sort of player and that length of credit. |
|   | Aim is estimated per credit from hits and shots, and pulled toward the average for that sort of player when the credit was short. |
| What it assumes |   |
|   | July brings the same kind of crowd, choosing guns in the same proportions and continuing as often for a given length of play. |
|   | Players do not change how they aim because the numbers changed. |
|   | Targets T1, T2 and T4 are read exactly as rev 3 says. T5 is read as the whole June crowd handed each gun in turn, half solo and half paired, because rev 3 asks for the same sort of player either way. T6 is read gun by gun and the lowest is reported. |
| To run it again |   |
|   | workings\_code/run\_workings.py rebuilds this workbook from the June files. model.py holds the rules and the crowd, wave\_sim.c the frame-by-frame play (needs gcc or clang). run\_output.txt is the printed output. |

**Sheet: 1 Data checks**

| What is in the logs and which rows count |   |   |
|---|---|---|
| check | result | note |
| Credits in the log | 6286 |   |
| House card FF-00113 (free play, techs and closers) | 50 | average 316 s, 48 of them on the Spike Rifle. Left out of everything below. |
| Paid credits in the log | 6236 |   |
| Paid credits on the meters | 6249 | Difference is 13 credits at the cinema on 23 June, router down. Every other cabinet-day agrees exactly. |
| Cabinet-days where log and meter disagree | 1 |   |
| Waves survived, all credits | 26736 |   |
| ... where logged hits equal the hits the r7 rules call for | 100.0% | So damage, armor, bug counts, lanes and the two-player scalars are understood exactly. |
| Last heart lost at a moment r7 allows, setting 3 (outside Tilted Token 17 to 28 June) | 100.0% | The setting is not logged, but strike times give it away. |
| Same test, Tilted Token 17 to 28 June, at setting 5 | 100.0% | At setting 3 only 6.5% fit. He was on 5 the whole time and nobody else moved theirs. |
| Credits the targets are read on: v0.92, setting 3, house card out | 4329 | June 8 to 28, less Tilted Token from June 17. Of these 3187 start at 1-1. |

**Sheet: 2 June vs targets**

| T1 to T4 read from the logs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| rows used | credits | first credits | regulars' credits | T1 median first credit, s | T2 first credits under 60 s, % | T3 average, s | T4 regulars 90th pct, s |
| June as the targets define it: v0.92, setting 3, no house card | 4329 | 1333 | 409 | 81 | 30.1 | 101.5 | 379.8 |
| everything in the log, nothing removed | 6286 | 2167 | 475 | 79.2 | 31.3 | 97.8 | 365.9 |
| week 1 only (v0.91) | 1387 | 661 | 0 | 83.1 | 30.4 | 81 |   |
| Flatland | 3251 | 1076 | 388 | 79.5 | 29.7 | 104.4 | 382.6 |
| Post Rock Cinema | 767 | 130 | 10 | 69.2 | 37.7 | 89.5 | 178.2 |
| Tilted Token, setting 3 (June 9 to 16) | 311 | 127 | 11 | 86.7 | 25.2 | 100.7 | 266.6 |
| Tilted Token, setting 5 (June 17 to 28) | 520 | 173 | 66 | 64.8 | 43.9 | 91.3 | 284.8 |
| week 2 | 1523 | 547 | 69 | 81.3 | 31.1 | 95.2 | 348.9 |
| week 3 | 1386 | 400 | 150 | 73 | 31.2 | 102.1 | 408.4 |
| week 4 | 1420 | 386 | 190 | 81.3 | 27.5 | 107.7 | 350.8 |
| T1, T2 and T4 use credits that start at 1-1. T3 uses every paid credit. A regular is a card on its tenth credit or later, continues counted. |   |   |   |   |   |   |   |
| also | value |   |   |   |   |   |   |
| First credits that start with two players, % | 78.1 |   |   |   |   |   |   |
| First credits on the Rivet Gun, % | 61.7 |   |   |   |   |   |   |
| First credits that end before stage 2, % | 66.9 |   |   |   |   |   |   |
| Regulars' median credit, s | 192.3 |   |   |   |   |   |   |
| Regulars' credits over 5 minutes, % | 20.5 |   |   |   |   |   |   |
| Longest paid credit all month, s | 460.5 |   |   |   |   |   |   |

**Sheet: 3 Weapons**

| T5: the raw averages mislead, the like-for-like ones do not |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| gun | dashboard average, s | raw ratio to Rivet | % of its credits by regulars | like for like, matched on aim | like for like, same card | same card, 90% range | pairs | like for like, model |
| Rivet Gun | 103 | 1 | 9.9 | 1 | 1 |   |   | 1 |
| Barn Broom | 146 | 1.42 | 12.9 | 1.62 | 1.44 | 1.34 to 1.54 | 144 | 1.48 |
| Spike Rifle | 160 | 1.55 | 31.5 | 1.04 | 1.01 | 0.94 to 1.09 | 138 | 0.91 |
| Arc Welder | 110 | 1.07 | 9.3 | 1.03 | 0.94 | 0.89 to 1.00 | 119 | 1.02 |
| Dashboard = all credits from 1-1, both builds, house card in. That is how 160 and 103 come about. 48 of the Spike Rifle credits are the house card. |   |   |   |   |   |   |   |   |
| Matched on aim = credits sorted by how well the player was hitting (converted to Rivet Gun terms so the wide reticle gets no credit), then averaged with the same weights for every gun. Same card = the same person within four credits of each other. |   |   |   |   |   |   |   |   |
| Rivet-equivalent aim | Rivet Gun, s | Barn Broom, s | Spike Rifle, s | Arc Welder, s | Rivet Gun, credits | Barn Broom, credits | Spike Rifle, credits | Arc Welder, credits |
| 0% to 30% | 36 | 52.5 | 33.4 | 48.4 | 213 | 134 | 34 | 35 |
| 30% to 36% | 59.2 | 94.3 | 57.5 | 83.9 | 361 | 131 | 38 | 70 |
| 36% to 42% | 89.1 | 135.1 | 79.4 | 107.6 | 398 | 105 | 65 | 114 |
| 42% to 48% | 124 | 190.7 | 121.2 | 128.1 | 422 | 93 | 62 | 87 |
| 48% to 54% | 159.8 | 271.4 | 168.6 | 143.3 | 262 | 66 | 63 | 53 |
| 54% to 90% | 225.4 | 397.9 | 279.8 | 180 | 179 | 66 | 97 | 39 |

**Sheet: 4 Hits to kill**

| Why some changes do nothing and others do a lot |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| bug | gun | v0.91, solo | v0.91, two-player | v0.92, solo | v0.92, two-player | v0.92 with Spike at 12, solo | v0.92 with Spike at 12, two-player | v1.0, solo | v1.0, two-player |
| Weevil | Rivet Gun | 2 | 3 | 2 | 3 | 2 | 3 | 2 | 2 |
| Weevil | Barn Broom | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Weevil | Spike Rifle | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 |
| Weevil | Arc Welder | 3 | 4 | 3 | 4 | 3 | 4 | 3 | 3 |
| Moth | Rivet Gun | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Moth | Barn Broom | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Moth | Spike Rifle | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Moth | Arc Welder | 2 | 3 | 2 | 3 | 2 | 3 | 2 | 2 |
| Husk Beetle | Rivet Gun | 9 | 14 | 9 | 14 | 9 | 14 | 11 | 11 |
| Husk Beetle | Barn Broom | 1 | 2 | 1 | 2 | 1 | 2 | 3 | 3 |
| Husk Beetle | Spike Rifle | 2 | 3 | 2 | 3 | 2 | 3 | 2 | 2 |
| Husk Beetle | Arc Welder | 18 | 27 | 18 | 27 | 18 | 27 | 21 | 21 |
| Borer | Rivet Gun | 4 | 6 | 4 | 6 | 4 | 6 | 4 | 4 |
| Borer | Barn Broom | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Borer | Spike Rifle | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 |
| Borer | Arc Welder | 6 | 8 | 6 | 8 | 6 | 8 | 6 | 6 |
| The Queen | Rivet Gun | 80 | 60 | 80 | 60 | 80 | 60 | 80 | 40 |
| The Queen | Barn Broom | 8 | 6 | 10 | 8 | 10 | 8 | 16 | 8 |
| The Queen | Spike Rifle | 18 | 13 | 18 | 13 | 24 | 18 | 18 | 9 |
| The Queen | Arc Welder | 120 | 90 | 120 | 90 | 120 | 90 | 120 | 60 |
| Damage is in whole numbers, so a change only matters when it changes the count of hits. Broom 8 to 7 in June changed only the Queen, which no paying customer fights for long. Spike 16 to 12 changes only the Queen solo, but doubles the hits on every Weevil with two players. |   |   |   |   |   |   |   |   |   |
| The two-player HP scalar: at 1.5 and at 1.3 a Weevil takes three Rivet hits against two solo. 1.1 still rounds to 11 HP and three hits. It has to come down to 1.0 to give the hit back. |   |   |   |   |   |   |   |   |   |

**Sheet: 5 Two-player**

| T6: length per player, paired against solo, same gun |   |   |   |   |   |
|---|---|---|---|---|---|
| gun | solo, s | paired, s | raw ratio | like for like, matched on aim | like for like, model |
| Rivet Gun | 137.5 | 86.9 | 0.63 | 0.85 | 0.87 |
| Barn Broom | 195.7 | 131.4 | 0.67 | 1.09 | 1.1 |
| Spike Rifle | 168.6 | 121.3 | 0.72 | 1.1 | 1.17 |
| Arc Welder | 122.7 | 108.5 | 0.88 | 0.95 | 0.94 |
| The raw ratio is pulled down because newcomers play in pairs and regulars play alone. |   |   |   |   |   |
| player's credit number | % of starts with two players |   |   |   |   |
| 1 | 78.1 |   |   |   |   |
| 2-4 | 43.9 |   |   |   |   |
| 5-9 | 30.2 |   |   |   |   |
| 10+ | 21 |   |   |   |   |
| nocard | 54 |   |   |   |   |

**Sheet: 6 Coming back**

| New cards seen again on another day within 7 days, by length of their first credit |   |   |   |   |
|---|---|---|---|---|
| first credit | new cards | % back within 7 days |   |   |
| under 60 s | 537 | 8.4 |   |   |
| 60 to 90 s | 521 | 15.5 |   |   |
| 90 to 120 s | 299 | 21.4 |   |   |
| over 120 s | 337 | 35.3 |   |   |
| Cards first seen June 1 to 21, so each had seven days to return. Cash and bank-tap customers cannot be followed. |   |   |   |   |
| site | new cards | % back within 7 days |   |   |
| FF | 1198 | 20.4 |   |   |
| PC | 174 | 4.6 |   |   |
| TT | 322 | 17.7 |   |   |
| logistic regression | odds multiplier | p value |   |   |
| minutes on first credit | 2.04 | 0 |   |   |
| aim on first credit | 2.77 | 0.3038 |   |   |
| two-player | 1.07 | 0.6893 |   |   |
| Flatland | 1.65 | 0.0016 |   |   |
| Length still counts after allowing for aim, so this is not only good players sticking around. It is a link, not proof: I do not forecast return visits from it. |   |   |   |   |
| Flatland is growing on people coming back, not on new faces. Paid credits there by week: |   |   |   |   |
| credits from cards on | week 1 | week 2 | week 3 | week 4 |
| a later day | 116 | 378 | 521 | 631 |
| first day on the game | 710 | 557 | 548 | 533 |
| cards on their first day | 477 | 378 | 343 | 355 |

**Sheet: 7 The line**

| How often a cabinet is in use |   |   |   |   |
|---|---|---|---|---|
| where and when | open hours a week | % of the time somebody is playing | paid credits a week |   |
| Flatland, Fri and Sat 5 to 9 pm | 8 | 79.2 | 306.5 |   |
| Flatland, the rest of the week | 65 | 29.6 | 724.8 |   |
| Tilted Token, all hours | 48 | 13.3 | 259.5 |   |
| Post Rock Cinema, all hours | 70 | 8.2 | 268.2 |   |
| A quarter shorter games can add at most a third more credits, and only while there is a line. That is 306 credits a week at Flatland, so at most 102 more, or \$128 a week, against average weekly takings there of \$1289. |   |   |   |   |
| Ten seconds for prompts is allowed after each credit. Flatland credits over 5 minutes: 118 in the month, 71 on the Barn Broom. Cinema: 16, all 16 on the Barn Broom. |   |   |   |   |
| How long one player stays on, continues added together: |   |   |   |   |
| site | plays | over 5 min | over 8 min | longest, s |
| FF | 3044 | 180 | 0 | 460.5 |
| PC | 801 | 19 | 0 | 453.6 |
| TT | 790 | 17 | 0 | 447.9 |

**Sheet: 8 Setting 5**

| The Tilted Token before and after June 17 |   |   |   |   |
|---|---|---|---|---|
| measure | setting 3, June 9 to 16 | setting 5, June 17 to 28 |   |   |
| credits | 311 | 520 |   |   |
| credits per open day | 44.4 | 47.3 |   |   |
| median first credit, s | 86.7 | 64.8 |   |   |
| first credits under 60 s, % | 25.2 | 43.9 |   |   |
| average credit, s | 100.7 | 91.3 |   |   |
| regulars 90th percentile, s | 266.6 | 284.8 |   |   |
| regulars' credits behind that | 11 | 66 |   |   |
| credits of 5 minutes or more | 4 | 5 |   |   |
| Seven open days before, eleven after, with different weekdays in each, so credits per day is not a clean comparison. The weekly counts below are. |   |   |   |   |
| site | week 1 | week 2 | week 3 | week 4 |
| FF | 874 | 961 | 1093 | 1197 |
| PC | 306 | 298 | 246 | 223 |
| TT | 207 | 264 | 286 | 281 |
| Paid credits over five minutes in June, by gun: |   |   |   |   |
| site | Rivet Gun | Barn Broom | Spike Rifle | Arc Welder |
| FF | 14 | 71 | 33 | 0 |
| PC | 0 | 16 | 0 | 0 |
| TT | 3 | 2 | 4 | 0 |
| Who holds the cabinet at the Tilted Token: goes on the same card started within a minute of the last one ending count as one sitting. |   |   |   |   |
| Tilted Token | count |   |   |   |
| sittings in June | 604 |   |   |   |
| over 5 minutes | 52 |   |   |   |
| ... of those, made of one credit | 1 |   |   |   |
| ... of those, made of two or more credits | 51 |   |   |   |
| cards with a sitting over 5 minutes | 31 |   |   |   |
| longest sitting, minutes | 21.3 |   |   |   |

**Sheet: 9 Model fit**

| The replay model against June |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| crowd | source | T1, s | T2, % | T3, s | T4, s |   |
| v0.92, setting 3 (fitted here) | June log | 81 | 30.1 | 101.5 | 379.8 |   |
| v0.92, setting 3 (fitted here) | model | 82.8 | 30.1 | 103.9 | 378.8 |   |
| v0.91, week 1 (not used in the fit) | June log | 83.1 | 30.4 | 81 |   |   |
| v0.91, week 1 (not used in the fit) | model | 83.1 | 30.2 | 84.1 |   |   |
| Setting 5, Tilted Token (not used in the fit) | June log | 64.8 | 43.9 | 91.3 | 284.8 |   |
| Setting 5, Tilted Token (not used in the fit) | model | 64.8 | 44 | 92.5 | 314.7 |   |
| Two things were left out of the fitting on purpose, week 1 and Bradley's setting 5, and the model lands on both. |   |   |   |   |   |   |
| Where r7 is silent I tried the alternatives against the logs. Ratio of hearts lost per wave, model over June; 1.00 is perfect: |   |   |   |   |   |   |
| reading of the rules | Rivet Gun | Barn Broom | Spike Rifle | Arc Welder |   |   |
| USED: oldest bug first, acquire starts after a reload | 0.97 | 0.89 | 1.03 | 0.98 |   |   |
| oldest bug first, acquire overlaps the reload | 0.95 | 0.77 | 0.95 | 0.95 |   |   |
| soonest strike first, acquire starts after a reload | 0.94 | 0.86 | 1 | 0.94 |   |   |
| Fitted values: acquire time 35 frames at 47% Rivet aim, falling as aim improves (43 at 37%, 29 at 56%, 23 at 66%). Matthew's ballpark was 41, 33, 27, 23. The odds of being on target rise in proportion to reticle radius from gun to gun. |   |   |   |   |   |   |
| player's credit number | typical Rivet aim, % | spread (log-odds) |   |   |   |   |
| 1 | 36.6 | 0.29 |   |   |   |   |
| 10+ | 54.6 | 0.29 |   |   |   |   |
| 2-4 | 43 | 0.31 |   |   |   |   |
| 5-9 | 49.2 | 0.27 |   |   |   |   |
| nocard | 40.8 | 0.38 |   |   |   |   |
| The lane engine was also written a second time in plain Python, and checked against the C version: |   |   |   |   |   |   |
| gun | wave | players | hearts lost, Python | hearts lost, C | credit ends %, Python | credit ends %, C |
| Rivet Gun | 1-4 | 1 | 0.16 | 0.16 | 0 | 0 |
| Barn Broom | 2-5 | 1 | 4.84 | 4.85 | 63 | 63 |
| Spike Rifle | 3-3 | 2 | 3.9 | 3.89 | 94.9 | 94.5 |
| Arc Welder | 2-2 | 1 | 5.06 | 5.07 | 2.5 | 2.7 |
| Rivet Gun | 3-1 | 1 | 4.24 | 4.25 | 18.1 | 18 |

**Sheet: 10 Steps**

| What each change does, and what else was tried |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| build | T1, s | T2, % | T3, s | T4, s | T5 Broom | T5 Spike | T5 Arc | T6 lowest gun | regulars median, s | regulars over 5 min, % |
| TARGET | 120 or more | 10 or less | 95 to 115 | 240 or less | 0.90 to 1.10 | 0.90 to 1.10 | 0.90 to 1.10 | 0.90 or more |   |   |
| v0.92 as it stands | 83.1 | 29.7 | 103.8 | 377.7 | 1.48 | 0.91 | 1.02 | 0.87 | 196.7 | 21.6 |
| + two-player HP scalar 1.5 to 1.0 | 107.3 | 16.1 | 113.5 | 379.2 | 1.36 | 0.82 | 0.99 | 1.14 | 198 | 22.6 |
| + crate moves from wave 5 to wave 2 | 107.3 | 11.7 | 116.2 | 377.2 | 1.36 | 0.83 | 0.98 | 1.14 | 203.1 | 23.4 |
| + crate holds 5 hearts, not 1 | 125.2 | 5.2 | 127.1 | 384 | 1.35 | 0.85 | 0.95 | 1.15 | 213 | 27.8 |
| + Barn Broom damage 7 to 5 | 124.9 | 5.3 | 121.7 | 341.4 | 1.12 | 0.85 | 0.95 | 1.15 | 205.4 | 22.6 |
| + Husk Beetle HP 18 to 21 | 123.4 | 5.3 | 109.6 | 301.9 | 1.02 | 0.95 | 0.99 | 1.15 | 188.2 | 10.7 |
| + wave 3-1 spacing 100 to 50 | 123 | 5.4 | 107.6 | 223.9 | 1.01 | 0.93 | 1 | 1.16 | 188.5 | 5.2 |
| Taking one change back out of v1.0 at a time: |   |   |   |   |   |   |   |   |   |   |
| build | T1, s | T2, % | T3, s | T4, s | T5 Broom | T5 Spike | T5 Arc | T6 lowest gun | regulars median, s | regulars over 5 min, % |
| TARGET | 120 or more | 10 or less | 95 to 115 | 240 or less | 0.90 to 1.10 | 0.90 to 1.10 | 0.90 to 1.10 | 0.90 or more |   |   |
| v1.0 | 123 | 5.4 | 107.6 | 223.9 | 1.01 | 0.93 | 1 | 1.16 | 188.5 | 5.2 |
| without: two-player HP scalar 1.5 to 1.0 | 105.4 | 11.3 | 98.4 | 221.6 | 1.09 | 1 | 1.02 | 0.93 | 179.7 | 4.6 |
| without: crate moves from wave 5 to wave 2 | 123 | 16 | 101.6 | 253.1 | 1.01 | 0.89 | 1.03 | 1.17 | 175.1 | 4.3 |
| without: crate holds 5 hearts, not 1 | 107.3 | 11.6 | 98.9 | 221 | 1.03 | 0.9 | 1.03 | 1.15 | 172 | 3.5 |
| without: Barn Broom damage 7 to 5 | 123.4 | 5.2 | 111.4 | 295.2 | 1.2 | 0.93 | 1 | 1.16 | 195 | 9.4 |
| without: Husk Beetle HP 18 to 21 | 124.9 | 5.3 | 117.1 | 316.3 | 1.1 | 0.85 | 0.97 | 1.15 | 205.2 | 11.8 |
| without: wave 3-1 spacing 100 to 50 | 123.4 | 5.3 | 109.6 | 301.9 | 1.02 | 0.95 | 0.99 | 1.15 | 188.2 | 10.7 |
| Requests and alternatives: |   |   |   |   |   |   |   |   |   |   |
| build | T1, s | T2, % | T3, s | T4, s | T5 Broom | T5 Spike | T5 Arc | T6 lowest gun | regulars median, s | regulars over 5 min, % |
| TARGET | 120 or more | 10 or less | 95 to 115 | 240 or less | 0.90 to 1.10 | 0.90 to 1.10 | 0.90 to 1.10 | 0.90 or more |   |   |
| v0.92 + Spike damage 16 to 12 (Robert 1) | 79.2 | 32.8 | 102.2 | 380.1 | 1.48 | 0.69 | 1.02 | 0.64 | 194.9 | 21.8 |
| v0.92 on setting 4 (Robert 3) | 67 | 38.7 | 94.3 | 334.7 | 1.46 | 0.91 | 1.06 | 0.87 | 174.8 | 16.2 |
| v0.92 on setting 5 (Bradley) | 60.9 | 49.9 | 83.7 | 303.1 | 1.43 | 0.92 | 1.12 | 0.87 | 154.6 | 10.9 |
| v0.92 on setting 2 | 88.8 | 23.4 | 112.9 | 409.6 | 1.49 | 0.91 | 0.99 | 0.87 | 204.6 | 26.7 |
| v1.0 on setting 4 | 110.6 | 7.4 | 101.5 | 221 | 1.01 | 0.91 | 1.02 | 1.17 | 176.8 | 3.8 |
| v1.0 on setting 5 | 104.9 | 11.4 | 93.8 | 217.2 | 1 | 0.88 | 1.06 | 1.18 | 168.1 | 2.3 |
| v1.0 on setting 2 | 127.3 | 3.7 | 113.5 | 251.8 | 1.02 | 0.95 | 0.98 | 1.15 | 196.9 | 7.6 |
| Rejected A: scalar 1.0, Weevil 5 HP, Husk 21, Borer 56 HP, Spike interval 28, 3-2 at 48 | 127.1 | 7 | 110.7 | 242.4 | 0.98 | 0.9 | 0.97 | 1.14 | 195.3 | 0.5 |
| Rejected B: same, Borer 32 HP, 3-2 at 60 | 127.1 | 7 | 112.2 | 268.2 | 0.99 | 0.92 | 0.96 | 1.15 | 195.1 | 4.3 |
| Rejected C: v1.0 without the Broom and Husk changes, Sharpshooter capped at 2 a stage | 125.2 | 5.1 | 120.7 | 335.1 | 1.27 | 0.84 | 0.97 | 1.16 | 206.7 | 14.8 |
| Several thousand combinations of up to six cells were tried by guided search, then the best by hand. Rejected A also comes out at or near every target on paper, but it does it with a wall at wave 3-2. In the soak-test bots below, Matthew and the house-card tech both stop within a few seconds of … |   |   |   |   |   |   |   |   |   |   |
| bot, solo Rivet Gun | build | 10th pct, s | median, s | 90th pct, s |   |   |   |   |   |   |
| First go | v0.92 | 65.3 | 93.6 | 115 |   |   |   |   |   |   |
| First go | Rejected A | 105.4 | 123 | 128.6 |   |   |   |   |   |   |
| First go | v1.0 | 92.1 | 109.2 | 125.2 |   |   |   |   |   |   |
| Five goes in | v0.92 | 125.2 | 144 | 166.9 |   |   |   |   |   |   |
| Five goes in | Rejected A | 130.8 | 144 | 156.6 |   |   |   |   |   |   |
| Five goes in | v1.0 | 125.2 | 136.1 | 170.1 |   |   |   |   |   |   |
| Regular | v0.92 | 180.2 | 222.8 | 270.9 |   |   |   |   |   |   |
| Regular | Rejected A | 166.9 | 196.7 | 216.2 |   |   |   |   |   |   |
| Regular | v1.0 | 175.5 | 197.6 | 213.1 |   |   |   |   |   |   |
| Matthew | v0.92 | 319.9 | 382.1 | 426.3 |   |   |   |   |   |   |
| Matthew | Rejected A | 232.8 | 237.9 | 240.8 |   |   |   |   |   |   |
| Matthew | v1.0 | 214.2 | 218.6 | 301.8 |   |   |   |   |   |   |
| House-card tech | v0.92 | 426.7 | 445.8 | 451.5 |   |   |   |   |   |   |
| House-card tech | Rejected A | 238.1 | 240.8 | 241.9 |   |   |   |   |   |   |
| House-card tech | v1.0 | 218.7 | 356.5 | 434.1 |   |   |   |   |   |   |

**Sheet: 11 Neighbours**

| v1.0 with one cell moved, to show the chosen values are not lucky ones |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cell | value |   | T1, s | T2, % | T3, s | T4, s | T5 Broom | T5 Spike | T5 Arc | T6 lowest gun | regulars median, s | regulars over 5 min, % |
| two-player HP scalar | 1 | chosen | 123 | 5.5 | 107.5 | 223.7 | 1.01 | 0.93 | 1 | 1.16 | 188.7 | 5.2 |
| two-player HP scalar | 1.1 |   | 107.3 | 11.3 | 100.6 | 222.1 | 1.12 | 1.02 | 1.09 | 0.96 | 182.2 | 5 |
| two-player HP scalar | 1.2 |   | 107.3 | 11.2 | 100.6 | 222.3 | 1.12 | 1.03 | 1.09 | 0.95 | 180.5 | 5.1 |
| two-player HP scalar | 1.3 |   | 105.7 | 11.6 | 99.4 | 221.3 | 1.13 | 1 | 1.04 | 0.94 | 180.9 | 4.5 |
| two-player HP scalar | 1.5 |   | 105.4 | 11.4 | 98.3 | 221.6 | 1.09 | 1 | 1.02 | 0.93 | 179.6 | 4.6 |
| crate wave | 1 |   | 117 | 3.8 | 108.9 | 222.6 | 1.01 | 0.94 | 1.01 | 1.16 | 177.1 | 5.6 |
| crate wave | 2 | chosen | 123 | 5.5 | 107.5 | 223.7 | 1.01 | 0.93 | 1 | 1.16 | 188.7 | 5.2 |
| crate wave | 3 |   | 123.4 | 15.6 | 106.1 | 236.3 | 1.01 | 0.91 | 1.01 | 1.18 | 190.9 | 4.3 |
| crate wave | 4 |   | 123.4 | 16.1 | 103.4 | 245.6 | 1.01 | 0.9 | 1.02 | 1.18 | 170.4 | 3.7 |
| crate wave | 5 |   | 123 | 16.1 | 101.7 | 259.3 | 1.01 | 0.89 | 1.03 | 1.17 | 175.1 | 4.4 |
| crate hearts | 1 |   | 107.3 | 11.7 | 98.7 | 221 | 1.03 | 0.9 | 1.03 | 1.15 | 171.7 | 3.6 |
| crate hearts | 2 |   | 110.4 | 9 | 102.5 | 222.4 | 1.02 | 0.9 | 1.02 | 1.16 | 177.1 | 4.2 |
| crate hearts | 3 |   | 115 | 7.1 | 105 | 222.4 | 1.01 | 0.91 | 1.01 | 1.16 | 180.3 | 4.5 |
| crate hearts | 4 |   | 123 | 6.1 | 106.8 | 223.2 | 1.01 | 0.92 | 1 | 1.16 | 186.8 | 4.9 |
| crate hearts | 5 | chosen | 123 | 5.5 | 107.5 | 223.7 | 1.01 | 0.93 | 1 | 1.16 | 188.7 | 5.2 |
| crate hearts | 6 |   | 123.4 | 4.9 | 107.9 | 223.4 | 1.01 | 0.93 | 0.99 | 1.16 | 188.7 | 5.2 |
| crate hearts | 8 |   | 123.4 | 4.8 | 107.8 | 223 | 1.01 | 0.93 | 0.99 | 1.16 | 188.9 | 5 |
| Barn Broom damage | 4 |   | 123 | 5.2 | 104 | 221.3 | 0.85 | 0.93 | 1 | 1.16 | 175.4 | 4.9 |
| Barn Broom damage | 5 | chosen | 123 | 5.5 | 107.5 | 223.7 | 1.01 | 0.93 | 1 | 1.16 | 188.7 | 5.2 |
| Barn Broom damage | 6 |   | 123.4 | 5.3 | 111.6 | 295.8 | 1.2 | 0.93 | 1 | 1.16 | 195.1 | 9.6 |
| Barn Broom damage | 7 |   | 123.4 | 5.3 | 111.4 | 295.1 | 1.2 | 0.93 | 1 | 1.16 | 195.1 | 9.5 |
| Husk Beetle HP | 18 |   | 124.9 | 5.3 | 117 | 316.8 | 1.1 | 0.85 | 0.97 | 1.15 | 204.9 | 12 |
| Husk Beetle HP | 20 |   | 124.3 | 5.3 | 113.6 | 301.1 | 1.15 | 0.89 | 0.97 | 1.15 | 199.2 | 10.3 |
| Husk Beetle HP | 21 | chosen | 123 | 5.5 | 107.5 | 223.7 | 1.01 | 0.93 | 1 | 1.16 | 188.7 | 5.2 |
| Husk Beetle HP | 22 |   | 123 | 5.3 | 107.5 | 223 | 1.01 | 0.93 | 0.98 | 1.16 | 187.8 | 5.1 |
| Husk Beetle HP | 24 |   | 123 | 5.4 | 105.1 | 221.7 | 1.05 | 0.96 | 0.99 | 1.16 | 178.3 | 4.8 |
| wave 3-1 spacing | 40 |   | 123 | 5.2 | 107.3 | 221.2 | 1.01 | 0.92 | 1 | 1.16 | 188.4 | 3.9 |
| wave 3-1 spacing | 46 |   | 123 | 5.1 | 107.5 | 221.4 | 1.01 | 0.92 | 1 | 1.16 | 188.1 | 4.6 |
| wave 3-1 spacing | 48 |   | 123 | 5.2 | 107.4 | 221.8 | 1.01 | 0.92 | 1 | 1.16 | 187.2 | 4.9 |
| wave 3-1 spacing | 50 | chosen | 123 | 5.5 | 107.5 | 223.7 | 1.01 | 0.93 | 1 | 1.16 | 188.7 | 5.2 |
| wave 3-1 spacing | 52 |   | 123.4 | 5.4 | 107.6 | 224 | 1.02 | 0.93 | 1 | 1.16 | 188.4 | 5.3 |
| wave 3-1 spacing | 54 |   | 123 | 5.4 | 107.7 | 239.6 | 1.01 | 0.93 | 1 | 1.16 | 188.7 | 5.8 |
| wave 3-1 spacing | 60 |   | 123 | 5.2 | 107.7 | 236.3 | 1.01 | 0.93 | 1 | 1.16 | 188.4 | 5.7 |
| wave 3-1 spacing | 70 |   | 123.1 | 5.1 | 108.4 | 280 | 1.01 | 0.94 | 0.99 | 1.16 | 187.9 | 7.9 |
| wave 3-1 spacing | 80 |   | 123 | 5.3 | 108.6 | 293.7 | 1.01 | 0.94 | 0.99 | 1.16 | 188.7 | 8.7 |

… (2 more sheets in the original file: 12 Forecast, 13 July test)

## workings\_code/build\_book.py

[Open the file](output/workings_code/build_book.py) · Python code, 5 KB

```
"""Lays the tables out as a workbook."""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
HEAD, LINE = PatternFill('solid', fgColor='1F3A4D'), Side(style='thin', color='C9D1D6')
INTRO = [
 ('How to follow this', None),
 ('1 to 2', 'Clean the logs and read June against the targets.'), ('3 to 5', 'Compare guns and two-player on equal terms, and count the hits each bug takes.'), ('6 to 8', "Coming back, the line at Flatland, and Bradley's setting 5: the evidence behind the answers to Robert."),
 ('9', 'A replay model of the game, checked against June.'), ('10 to 11', 'The six changes one at a time, what was rejected, and what happens if a cell is moved a notch.'), ('12 to 13', 'Forecast for v1.0 with ranges, and what two weeks in July can tell us.'),
 ('How the model works', None),
 ('', "It takes every June start from wave 1-1, with that customer's gun, partner and aim as logged, and plays it again on a new set of numbers, frame by frame, under combat rules r7. Continues are included at the June rate for that sort of player and that length of credit."),
 ('', 'Aim is estimated per credit from hits and shots, and pulled toward the average for that sort of player when the credit was short.'),
 ('What it assumes', None),
 ('', 'July brings the same kind of crowd, choosing guns in the same proportions and continuing as often for a given length of play.'), ('', 'Players do not change how they aim because the numbers changed.'), ('', 'Targets T1, T2 and T4 are read exactly as rev 3 says. T5 is read as the whole June crowd handed each gun in turn, half solo and half paired, because rev 3 asks for the same sort of player either way. T6 is read gun by gun and the lowest is reported.'),
 ('To run it again', None), ('', 'workings_code/run_workings.py rebuilds this workbook from the June files. model.py holds the rules and the crowd, wave_sim.c the frame-by-frame play (needs gcc or clang). run_output.txt is the printed output.')]
def write(sheets, path):
    wb = Workbook(); ws = wb.active; ws.title = 'Read me'; ws['A1'] = 'Night Shift at Silo 9: workings for v1.0'; ws['A1'].font = Font(name='Calibri', bold=True, size=14); ws.column_dimensions['A'].width = 12; ws.column_dimensions['B'].width = 110; r = 3
    for a, b in INTRO:
        ws.cell(r, 1, a).font = Font(name='Calibri', bold=True)
        if b: ws.cell(r, 1).alignment = Alignment(vertical='top'); ws.cell(r, 2, b).alignment = Alignment(wrap_text=True, vertical='top'); ws.row_dimensions[r].height = 15*(1+len(b)//112)
        elif r > 3: pass
        r += 1
    ws.sheet_view.showGridLines = False; ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    for name, title, parts in sheets:
        ws = wb.create_sheet(name); ws.sheet_view.showGridLines = False; ws['A1'] = title; ws['A1'].font = Font(name='Calibri', bold=True, size=13); r = 3; wide = {}
        ncol = max([len(p.columns) for p in parts if not isinstance(p, str)]+[4])
        for p in parts:
            if isinstance(p, str): notes = True; ws.cell(r, 1, p).alignment = Alignment(wrap_text=True, vertical='top'); ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=max(6, min(ncol, 9))); ws.cell(r, 1).font = Font(name='Calibri', italic=True, color='44525B'); ws.row_dimensions[r].height = 15*(1+len(p)//105); r += 2; continue
            for j, h in enumerate(p.columns, 1):
                x = ws.cell(r, j, h); x.font = Font(name='Calibri', bold=True, color='FFFFFF'); x.fill = HEAD; x.alignment = Alignment(wrap_text=True, vertical='center')
            ws.row_dimensions[r].height = 46; r += 1
            for row in p.itertuples(index=False):
                for j, v in enumerate(row, 1):
                    if v is None or v != v: v = None
                    elif hasattr(v, 'item'): v = v.item()
                    x = ws.cell(r, j, v); x.border = Border(bottom=LINE); x.alignment = Alignment(wrap_text=j == 1 or (isinstance(v, str) and len(v) > 30), vertical='top', horizontal='left' if j == 1 or (isinstance(v, str) and len(v) > 30) else 'center')
                    if isinstance(row[0], str) and row[0] == 'TARGET': x.fill = PatternFill('solid', fgColor='E8EEF1'); x.font = Font(name='Calibri', bold=True)
                    if isinstance(row[0], str) and row[0] == 'v1.0' or 'chosen' in [q for q in row if isinstance(q, str)]: x.fill = PatternFill('solid', fgColor='FFF2B3')
                    wide[j] = max(wide.get(j, 0), min(len(str(v if v is not None else '')), 46))
                r += 1
            r += 1
        for j in range(1, ncol+1): ws.column_dimensions[get_column_letter(j)].width = max(13, wide.get(j, 0)+2) if j > 1 else max(22, wide.get(1, 0)+2)
        ws.page_setup.orientation = 'landscape'; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(path)
```

## workings\_code/model.py

[Open the file](output/workings_code/model.py) · Python code, 14 KB

```
"""Night Shift at Silo 9: the model behind the v1.0 tuning numbers.

Three parts:
  1. rules    reads a tuning workbook and applies combat rules r7 (hits to kill, spawn order, lanes)
  2. crowd    turns the June play log into the people who played: their weapon, partner, aim and habit of continuing
  3. replay   puts that same crowd through any set of tuning numbers (wave_sim.c does the frame-by-frame work)
Needs Python 3 with pandas, numpy, scipy and openpyxl, and gcc or clang on the path.
"""
import os, sys, math, copy, glob, ctypes as ct, subprocess
import numpy as np, pandas as pd, openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
INPUTS = os.environ.get('NIGHT_SHIFT_INPUTS', os.path.join(HERE, '..', '..', 'inputs'))
HOUSE = 'FF-00113'                                   # site log: house card, free play, techs and closers
WAVES = [f'{s}-{k}' for s in range(1, 5) for k in range(1, 6)]
WI = {w: i for i, w in enumerate(WAVES)}
GUNS = ['Rivet Gun', 'Barn Broom', 'Spike Rifle', 'Arc Welder']
BUGS = ['weevil', 'moth', 'husk_beetle', 'borer', 'queen']
GROUPS = ['1', '2-4', '5-9', '10+', 'nocard']        # credit number on the card, continues counted

# ---------------------------------------------------------------- 1. rules
def load_tuning(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    def rows(s):
        it = list(wb[s].iter_rows(values_only=True))
        return [dict(zip(it[0], r)) for r in it[1:] if r[0] is not None]
    return dict(W={r['name']: r for r in rows('Weapons')}, E=rows('Enemies'), V=rows('Waves'),
                X={r['key']: r['value'] for r in rows('Economy')},
                O={r['setting']: r['attack_window_multiplier'] for r in rows('OperatorSettings')})

def change(C, cells):
    """cells: (sheet letter, row key, field, value). W weapon, E enemy, V wave spacing, X economy."""
    C = copy.deepcopy(C)
    for s, k, f, v in cells:
        if s == 'W': C['W'][k][f] = v
        elif s == 'E': next(e for e in C['E'] if e['name'] == k)[f] = v
        elif s == 'V': next(e for e in C['V'] if e['wave'] == k)['spawn_spacing_frames'] = v
        elif s == 'X': C['X'][k] = v
    return C

def spawn_order(n):
    """r7 s4: Queen first, then whichever type has the largest share of its count still to come; ties to the lower row."""
    out, left = [4]*n[4], list(n[:4])
    while sum(left):
        b = max((i for i in range(4) if left[i]), key=lambda i: (left[i]/n[i], i)); out.append(b); left[b] -= 1
    return out

def lanes(C, w, players):
    n = [C['V'][w][b] for b in BUGS]
    if players == 1: return [spawn_order(n)]
    m = [math.floor(x*C['X']['coop_enemy_count_scalar']+1e-9) for x in n[:4]]+[n[4]]
    o = [b for b in spawn_order(m) if b != 4]
    return [[4]*n[4]+o[0::2], [4]*n[4]+o[1::2]]

def hits_to_kill(C, gun, bug, players=1):
    g, e = C['W'][gun], C['E'][bug]; hp = e['hp']
    if players == 2: hp = math.floor(hp*C['X']['coop_enemy_hp_scalar']+1e-9)
    if bug == 4 and players == 2: hp = hp/2
    return math.ceil(hp/(max(1, g['damage']-e['armor'])*g['pellets'])-1e-9)

# ---------------------------------------------------------------- C engine
class Cfg(ct.Structure):
    _fields_ = [(k, ct.c_int*4) for k in ('dmg', 'pel', 'itv', 'mag', 'rel')]+[(k, ct.c_int*5) for k in ('hp', 'arm', 'win')] \
        + [('nb', (ct.c_int*3)*20), ('lane', ((ct.c_byte*96)*3)*20), ('spc', ct.c_int*20), ('trav', ct.c_double*20), ('starth', ct.c_int),
           ('maxh', ct.c_int), ('thr', ct.c_double)]+[(k, ct.c_int) for k in ('ssh', 'ssmax', 'crateh', 'cratew', 'mercy')] \
        + [('hpsc', ct.c_double)]+[(k, ct.c_int) for k in ('trans', 'acqdist', 'gapvar', 'target')]+[('acqsd', ct.c_double)]
def _lib():
    so, src = os.path.join(HERE, 'wave_sim.so'), os.path.join(HERE, 'wave_sim.c')
    if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
        for cc in ('gcc', 'clang', 'cc'):
            try: subprocess.run([cc, '-O2', '-shared', '-fPIC', '-o', so, src, '-lm'], check=True); break
            except FileNotFoundError: continue
    return ct.CDLL(so)
LIB = _lib()
FITTED = dict(gapvar=3, target=0, acqdist=0, acqsd=1/3)
def build(C, setting=3, **kw):
    m, c = {**FITTED, **kw}, Cfg()
    for i, g in enumerate(GUNS):
        r = C['W'][g]; c.dmg[i], c.pel[i], c.itv[i], c.mag[i], c.rel[i] = (r[k] for k in ('damage', 'pellets', 'interval_frames', 'magazine', 'reload_frames'))
    for i, e in enumerate(C['E']): c.hp[i], c.arm[i], c.win[i] = e['hp'], e['armor'], int(round(e['attack_window_frames']*C['O'][setting]))
    for w in range(20):
        for j, l in enumerate(lanes(C, w, 1)+lanes(C, w, 2)):
            c.nb[w][j] = len(l)
            for k, b in enumerate(l): c.lane[w][j][k] = b
        c.spc[w], c.trav[w] = C['V'][w]['spawn_spacing_frames'], C['V'][w]['travel_s']
    X = C['X']
    c.starth, c.maxh, c.thr, c.ssh, c.ssmax = (X[k] for k in ('start_hearts', 'max_hearts', 'sharpshooter_threshold', 'sharpshooter_hearts', 'sharpshooter_max_per_stage'))
    c.crateh, c.cratew, c.mercy, c.hpsc, c.trans = (X[k] for k in ('heart_crate_hearts', 'heart_crate_wave', 'mercy_frames', 'coop_enemy_hp_scalar', 'wave_transition'))
    c.acqdist, c.gapvar, c.target, c.acqsd = m['acqdist'], m['gapvar'], m['target'], m['acqsd']
    return c
_i = lambda x: np.ascontiguousarray(x, dtype=np.int32); _d = lambda x: np.ascontiguousarray(x, dtype=np.float64)
_p = lambda a: a.ctypes.data_as(ct.c_void_p)
def seed(s): LIB.seed(ct.c_uint64(s))
def play_waves(c, w, players, seat, hearts, g, p, a, reps):
    n = len(w); A = [_i(w), _i(players), _i(seat), _i(hearts), _i(g), _d(p), _d(a)]; o = [np.zeros(n) for _ in range(3)]
    LIB.onewave(ct.byref(c), n, *[_p(x) for x in A], reps, *[_p(x) for x in o]); return o      # hearts lost, died, seconds to clear
def play_solo(C, p, a, g, n=4000, setting=3):
    """n solo credits for one fixed player"""
    G, Pr, A, o = np.full((n, 2), g), np.c_[np.full(n, p), np.zeros(n)], np.c_[np.full(n, a), np.full(n, -1.)], np.zeros((n, 2, 6)); c = build(C, setting)
    z = [_i(np.zeros(n)), _i(G), _d(Pr), _d(A)]; LIB.credits(ct.byref(c), n, *[_p(x) for x in z], _p(o)); return o[:, 0]

# ---------------------------------------------------------------- 2. crowd
def load_logs():
    c = pd.read_csv(os.path.join(INPUTS, 'location_test_credits.csv')); w = pd.read_csv(os.path.join(INPUTS, 'location_test_waves.csv'))
    c['t'] = pd.to_datetime(c.start_local); c['d'] = c.t.dt.normalize(); c = c.sort_values('credit_id')
    c['house'] = c.card_id == HOUSE
    c['nth'] = np.where(c.card_id.notna(), c.groupby('card_id').cumcount()+1, np.nan)
    c['week'] = ((c.d-pd.Timestamp('2026-06-01')).dt.days//7)+1
    c['fresh'] = c.start_wave == '1-1'
    c['grp'] = np.select([c.house, c.card_id.isna(), c.nth == 1, c.nth < 5, c.nth < 10], ['house', 'nocard', '1', '2-4', '5-9'], '10+')
    c['setting'] = np.where((c.site == 'TT') & (c.d >= '2026-06-17'), 5, 3)
    c['base'] = (c.build == 0.92) & (c.setting == 3) & ~c.house                       # the rows the targets are read on
    return c, w

C92 = load_tuning(os.path.join(INPUTS, 'night_shift_tuning_v0.92.xlsx'))
C91 = change(C92, [('W', 'Barn Broom', 'damage', 8)])
RADIUS = np.array([C92['W'][g]['hit_radius_px'] for g in GUNS])
def to_gun(p_rivet, g):
    """aim carries from gun to gun: the odds of being on target go with the reticle radius"""
    o = p_rivet/(1-p_rivet)*(RADIUS/30)[g]; return o/(1+o)
def to_rivet(p, g): o = p/(1-p)/(RADIUS/30)[g]; return o/(1+o)
ACQ = [35.0, -2.1]                                    # frames at 47% Rivet aim, and how fast it falls as aim improves
def acquire(p_rivet): return np.clip(ACQ[0]*np.exp(ACQ[1]*(p_rivet-.47)), 12, 80)
GRID = np.linspace(.08, .92, 169); LOGIT = np.log(GRID/(1-GRID))
def _loglik(z):
    pw = np.array([to_gun(GRID, i) for i in range(4)])[z.weapon.map(GUNS.index).values]
    return z.hits.values[:, None]*np.log(pw)+(z.shots-z.hits).values[:, None]*np.log(1-pw)
def fit_aim(x):
    """spread of Rivet-equivalent aim in each group of players (bell curve on the log-odds), by maximum likelihood"""
    from scipy.optimize import minimize
    out = {}
    for k, z in x.groupby('grp'):
        L = _loglik(z)
        def f(th):
            q = np.exp(-.5*((LOGIT-th[0])/np.exp(th[1]))**2)/(GRID*(1-GRID)); q /= q.sum(); m = L.max(1, keepdims=True)
            return -np.log((np.exp(L-m)*q).sum(1)).sum()
        r = minimize(f, [-.3, -1.2], method='Nelder-Mead'); out[k] = (r.x[0], math.exp(r.x[1]))
    return out
def continue_chance(rows, continued):
    d = rows.assign(cont=rows.credit_id.isin(continued), b=np.digitize(rows.length_s, [60, 120, 180]))
    t, m = d.groupby(['grp', 'b']).cont.agg(['sum', 'size']), d.groupby('b').cont.mean()
    return {(k, b): (t['sum'].get((k, b), 0)+20*m[b])/(t['size'].get((k, b), 0)+20) for k in d.grp.unique() for b in range(4)}
KEEP, WOBBLE, LEARN = .5, .28, {'1': .14, '2-4': .06, 'nocard': .08}   # aim on a continue: half carries over, plus learning (fitted to 1,482 June continues)

class Crowd:
    def __init__(s, c, mask, aim=None, cont=None):
        x = c[mask & c.fresh].copy(); s.x = x; s.aim = aim or fit_aim(x); s.cont = cont or continue_chance(c[mask], c.continue_of.dropna())
        L = _loglik(x); m = x.grp.map(lambda k: s.aim[k][0]).values[:, None]; sd = x.grp.map(lambda k: s.aim[k][1]).values[:, None]
        L = L-.5*((LOGIT-m)/sd)**2-np.log(GRID*(1-GRID)); L -= L.max(1, keepdims=True); W = np.exp(L); s.cum = (W/W.sum(1, keepdims=True)).cumsum(1)
        x['row'] = range(len(x)); pv = x.pivot_table(index=['site', 'start_local'], columns='seat', values='row', aggfunc='first').reindex(columns=['P1', 'P2']).values
        two = x.players_at_start.values == 2; rows = []
        for r1, r2 in pv:
            r = [int(v) for v in (r1, r2) if v == v]
            rows += [tuple(r)] if len(r) == 2 and two[r[0]] else [(v, -1) for v in r]
        s.pairs = np.array(rows); s.g = x.weapon.map(GUNS.index).values; s.grp = x.grp.values
        s.mu = np.array([s.aim[k][0] for k in s.grp]); s.learn = np.array([LEARN.get(k, 0) for k in s.grp]); s.cp = np.array([[s.cont[k, b] for b in range(4)] for k in s.grp])
    def replay(s, C, setting=3, reps=10, sd=1, gun=None, pairs=None, cont=True, **kw):
        """the same June starts on tuning C. gun: give everybody this gun. pairs: 'solo', 'random' (same sort of partner) or as logged"""
        rng = np.random.default_rng(sd); seed(sd); cc = build(C, setting, **kw); out = []
        for r in range(reps):
            u = rng.random((len(s.cum), 1)); p = GRID[(s.cum < u).sum(1).clip(max=len(GRID)-1)]+rng.uniform(-.0025, .0025, len(s.cum))
            g = s.g if gun is None else np.full(len(s.g), gun); pa = s.pairs
            if pairs == 'solo': pa = np.c_[np.arange(len(g)), np.full(len(g), -1)]
            if pairs == 'random':
                pa = []
                for k in GROUPS: i = rng.permutation(np.where(s.grp == k)[0]); pa.append(i[:len(i)//2*2].reshape(-1, 2))
                pa = np.vstack(pa)
            q = s.mu+KEEP*(np.log(p/(1-p))-s.mu)+s.learn+rng.normal(0, WOBBLE, len(p)); p2 = 1/(1+np.exp(-q)); on = pa >= 0
            f = lambda v, e: np.where(on, v[pa], e)
            A = [_i(f(g, 0)), _d(f(to_gun(p, g), 0)), _d(f(acquire(p), -1)), _d(f(to_gun(p2, g), 0)), _d(f(acquire(p2), -1)), _d(np.where(on[:, :, None], s.cp[pa], 0) if cont else np.zeros(pa.shape+(4,)))]
            mx = len(pa)*16; o = np.zeros((mx, 11)); n = LIB.sessions(ct.byref(cc), len(pa), *[_p(z) for z in A], _p(o), mx)
            o = pd.DataFrame(o[:n], columns=['start', 'seat', 'seq', 'players', 'sw', 'length_s', 'lw', 'shots', 'hits', 'lost', 'gain'])
            o['row'] = pa[o.start.astype(int), o.seat.astype(int)]; o['grp'] = s.grp[o.row]; o['g'] = g[o.row]; o['rep'] = r; out.append(o)
        return pd.concat(out, ignore_index=True)

def read_targets(length, grp, fresh):
    """T1 to T4 exactly as targets rev 3 defines them"""
    n, r = length[fresh & (grp == '1')], length[fresh & (grp == '10+')]
    return dict(T1=n.median(), T2=100*(n < 60).mean(), T3=length.mean(), T4=r.quantile(.9) if len(r) else float('nan'))
def targets(o): return read_targets(o.length_s, o.grp, o.seq == 0)
def like_for_like(B, C, reps=8, sd=8, setting=3):
    """T5: the whole June crowd handed each gun in turn, half solo and half paired. T6: each gun, paired against solo."""
    S = [B.replay(C, setting, reps, sd, gun=i, pairs='solo', cont=False) for i in range(4)]; P = [B.replay(C, setting, reps, sd, gun=i, pairs='random', cont=False) for i in range(4)]
    out = {}
    for k in ['all']+GROUPS:
        m = [[(z.length_s if k == 'all' else z.length_s[z.grp == k]).mean() for z in q] for q in (S, P)]; mix = [(a+b)/2 for a, b in zip(*m)]
        out[k] = dict(T5={GUNS[i]: mix[i]/mix[0] for i in range(1, 4)}, T6={GUNS[i]: m[1][i]/m[0][i] for i in range(4)})
    return out

# ---------------------------------------------------------------- plain-Python copy of one lane, written separately to check the C
def lane_py(C, w, players, side, hearts, gun, p, a, rng, setting=3):
    bugs = lanes(C, w, players)[side]; W = C['W'][gun]; sp = C['V'][w]['spawn_spacing_frames']; k = C['O'][setting]
    need = [hits_to_kill(C, gun, b, players) for b in bugs]; win = [int(round(C['E'][b]['attack_window_frames']*k)) for b in bugs]
    strikes = []; t = 0.; mag = W['magazine']; free = 0.
    for i, b in enumerate(bugs):                       # oldest first, so the lane is a queue
        shot = max(max(t, i*sp)+a*rng.uniform(2/3, 4/3), free)
        while True:
            mag -= 1; empty = mag == 0; gap = W['reload_frames'] if empty else W['interval_frames']
            if empty: mag = W['magazine']
            if rng.random() < p:
                need[i] -= 1
                if need[i] == 0: break
            shot += gap
        s = i*sp+win[i]
        while s <= shot: strikes.append(s); s += 2*win[i]
        free = shot+gap; t = free if empty else shot
    last, lost = -1e9, 0
    for s in sorted(strikes):
        if s-last >= C['X']['mercy_frames']:
            last = s; lost += 1
            if lost == hearts: return lost, True
    return lost, False
```

## workings\_code/run\_output.txt

[Open the file](output/workings_code/run_output.txt) · text, 43 KB

```
=== 1 Data checks: What is in the logs and which rows count
                                                                                check result                                                                                                    note
                                                                   Credits in the log   6286                                                                                                        
                                   House card FF-00113 (free play, techs and closers)     50                             average 316 s, 48 of them on the Spike Rifle. Left out of everything below.
                                                              Paid credits in the log   6236                                                                                                        
                                                           Paid credits on the meters   6249 Difference is 13 credits at the cinema on 23 June, router down. Every other cabinet-day agrees exactly.
                                            Cabinet-days where log and meter disagree      1                                                                                                        
                                                          Waves survived, all credits  26736                                                                                                        
                           ... where logged hits equal the hits the r7 rules call for 100.0%                  So damage, armor, bug counts, lanes and the two-player scalars are understood exactly.
Last heart lost at a moment r7 allows, setting 3 (outside Tilted Token 17 to 28 June) 100.0%                                               The setting is not logged, but strike times give it away.
                                  Same test, Tilted Token 17 to 28 June, at setting 5 100.0%                    At setting 3 only 6.5% fit. He was on 5 the whole time and nobody else moved theirs.
                    Credits the targets are read on: v0.92, setting 3, house card out   4329                               June 8 to 28, less Tilted Token from June 17. Of these 3187 start at 1-1.

=== 2 June vs targets: T1 to T4 read from the logs
                                                     rows used  credits  first credits  regulars' credits  T1 median first credit, s  T2 first credits under 60 s, %  T3 average, s  T4 regulars 90th pct, s
June as the targets define it: v0.92, setting 3, no house card     4329           1333                409                       81.0                            30.1          101.5                    379.8
                        everything in the log, nothing removed     6286           2167                475                       79.2                            31.3           97.8                    365.9
                                           week 1 only (v0.91)     1387            661                  0                       83.1                            30.4           81.0                      NaN
                                                      Flatland     3251           1076                388                       79.5                            29.7          104.4                    382.6
                                              Post Rock Cinema      767            130                 10                       69.2                            37.7           89.5                    178.2
                        Tilted Token, setting 3 (June 9 to 16)      311            127                 11                       86.7                            25.2          100.7                    266.6
                       Tilted Token, setting 5 (June 17 to 28)      520            173                 66                       64.8                            43.9           91.3                    284.8
                                                        week 2     1523            547                 69                       81.3                            31.1           95.2                    348.9
                                                        week 3     1386            400                150                       73.0                            31.2          102.1                    408.4
                                                        week 4     1420            386                190                       81.3                            27.5          107.7                    350.8
T1, T2 and T4 use credits that start at 1-1. T3 uses every paid credit. A regular is a card on its tenth credit or later, continues counted.
                                        also  value
First credits that start with two players, %   78.1
           First credits on the Rivet Gun, %   61.7
    First credits that end before stage 2, %   66.9
                  Regulars' median credit, s  192.3
         Regulars' credits over 5 minutes, %   20.5
            Longest paid credit all month, s  460.5

=== 3 Weapons: T5: the raw averages mislead, the like-for-like ones do not
        gun  dashboard average, s  raw ratio to Rivet  % of its credits by regulars  like for like, matched on aim  like for like, same card same card, 90% range  pairs  like for like, model
  Rivet Gun                   103                1.00                           9.9                           1.00                      1.00                         NaN                  1.00
 Barn Broom                   146                1.42                          12.9                           1.62                      1.44         1.34 to 1.54  144.0                  1.48
Spike Rifle                   160                1.55                          31.5                           1.04                      1.01         0.94 to 1.09  138.0                  0.91
 Arc Welder                   110                1.07                           9.3                           1.03                      0.94         0.89 to 1.00  119.0                  1.02
Dashboard = all credits from 1-1, both builds, house card in. That is how 160 and 103 come about. 48 of the Spike Rifle credits are the house card.
Matched on aim = credits sorted by how well the player was hitting (converted to Rivet Gun terms so the wide reticle gets no credit), then averaged with the same weights for every gun. Same card = the same person within four credits of each other.
Rivet-equivalent aim  Rivet Gun, s  Barn Broom, s  Spike Rifle, s  Arc Welder, s  Rivet Gun, credits  Barn Broom, credits  Spike Rifle, credits  Arc Welder, credits
           0% to 30%          36.0           52.5            33.4           48.4                 213                  134                    34                   35
          30% to 36%          59.2           94.3            57.5           83.9                 361                  131                    38                   70
          36% to 42%          89.1          135.1            79.4          107.6                 398                  105                    65                  114
          42% to 48%         124.0          190.7           121.2          128.1                 422                   93                    62                   87
          48% to 54%         159.8          271.4           168.6          143.3                 262                   66                    63                   53
          54% to 90%         225.4          397.9           279.8          180.0                 179                   66                    97                   39

=== 4 Hits to kill: Why some changes do nothing and others do a lot
        bug         gun  v0.91, solo  v0.91, two-player  v0.92, solo  v0.92, two-player  v0.92 with Spike at 12, solo  v0.92 with Spike at 12, two-player  v1.0, solo  v1.0, two-player
     Weevil   Rivet Gun            2                  3            2                  3                             2                                   3           2                 2
     Weevil  Barn Broom            1                  1            1                  1                             1                                   1           1                 1
     Weevil Spike Rifle            1                  1            1                  1                             1                                   2           1                 1
     Weevil  Arc Welder            3                  4            3                  4                             3                                   4           3                 3
       Moth   Rivet Gun            2                  2            2                  2                             2                                   2           2                 2
       Moth  Barn Broom            1                  1            1                  1                             1                                   1           1                 1
       Moth Spike Rifle            1                  1            1                  1                             1                                   1           1                 1
       Moth  Arc Welder            2                  3            2                  3                             2                                   3           2                 2
Husk Beetle   Rivet Gun            9                 14            9                 14                             9                                  14          11                11
Husk Beetle  Barn Broom            1                  2            1                  2                             1                                   2           3                 3
Husk Beetle Spike Rifle            2                  3            2                  3                             2                                   3           2                 2
Husk Beetle  Arc Welder           18                 27           18                 27                            18                                  27          21                21
      Borer   Rivet Gun            4                  6            4                  6                             4                                   6           4                 4
      Borer  Barn Broom            1                  1            1                  1                             1                                   1           1                 1
      Borer Spike Rifle            2                  2            2                  2                             2                                   3           2                 2
      Borer  Arc Welder            6                  8            6                  8                             6                                   8           6                 6
  The Queen   Rivet Gun           80                 60           80                 60                            80                                  60          80                40
  The Queen  Barn Broom            8                  6           10                  8                            10                                   8          16                 8
  The Queen Spike Rifle           18                 13           18                 13                            24                                  18          18                 9
  The Queen  Arc Welder          120                 90          120                 90                           120                                  90         120                60
Damage is in whole numbers, so a change only matters when it changes the count of hits. Broom 8 to 7 in June changed only the Queen, which no paying customer fights for long. Spike 16 to 12 changes only the Queen solo, but doubles the hits on every Weevil with two players.
The two-player HP scalar: at 1.5 and at 1.3 a Weevil takes three Rivet hits against two solo. 1.1 still rounds to 11 HP and three hits. It has to come down to 1.0 to give the hit back.

=== 5 Two-player: T6: length per player, paired against solo, same gun
        gun  solo, s  paired, s  raw ratio  like for like, matched on aim  like for like, model
  Rivet Gun    137.5       86.9       0.63                           0.85                  0.87
 Barn Broom    195.7      131.4       0.67                           1.09                  1.10
Spike Rifle    168.6      121.3       0.72                           1.10                  1.17
 Arc Welder    122.7      108.5       0.88                           0.95                  0.94
The raw ratio is pulled down because newcomers play in pairs and regulars play alone.
player's credit number  % of starts with two players
                     1                          78.1
                   2-4                          43.9
                   5-9                          30.2
                   10+                          21.0
                nocard                          54.0

=== 6 Coming back: New cards seen again on another day within 7 days, by length of their first credit
first credit  new cards  % back within 7 days
  under 60 s        537                   8.4
  60 to 90 s        521                  15.5
 90 to 120 s        299                  21.4
  over 120 s        337                  35.3
Cards first seen June 1 to 21, so each had seven days to return. Cash and bank-tap customers cannot be followed.
site  new cards  % back within 7 days
  FF       1198                  20.4
  PC        174                   4.6
  TT        322                  17.7
    logistic regression  odds multiplier  p value
minutes on first credit             2.04   0.0000
    aim on first credit             2.77   0.3038
             two-player             1.07   0.6893
               Flatland             1.65   0.0016
Length still counts after allowing for aim, so this is not only good players sticking around. It is a link, not proof: I do not forecast return visits from it.
Flatland is growing on people coming back, not on new faces. Paid credits there by week:
   credits from cards on  week 1  week 2  week 3  week 4
             a later day     116     378     521     631
   first day on the game     710     557     548     533
cards on their first day     477     378     343     355

=== 7 The line: How often a cabinet is in use
                 where and when  open hours a week  % of the time somebody is playing  paid credits a week
Flatland, Fri and Sat 5 to 9 pm                  8                               79.2                306.5
 Flatland, the rest of the week                 65                               29.6                724.8
        Tilted Token, all hours                 48                               13.3                259.5
    Post Rock Cinema, all hours                 70                                8.2                268.2
A quarter shorter games can add at most a third more credits, and only while there is a line. That is 306 credits a week at Flatland, so at most 102 more, or $128 a week, against average weekly takings there of $1289.
Ten seconds for prompts is allowed after each credit. Flatland credits over 5 minutes: 118 in the month, 71 on the Barn Broom. Cinema: 16, all 16 on the Barn Broom.
How long one player stays on, continues added together:
site  plays  over 5 min  over 8 min  longest, s
  FF   3044         180           0       460.5
  PC    801          19           0       453.6
  TT    790          17           0       447.9

=== 8 Setting 5: The Tilted Token before and after June 17
                      measure  setting 3, June 9 to 16  setting 5, June 17 to 28
                      credits                    311.0                     520.0
         credits per open day                     44.4                      47.3
       median first credit, s                     86.7                      64.8
  first credits under 60 s, %                     25.2                      43.9
            average credit, s                    100.7                      91.3
  regulars 90th percentile, s                    266.6                     284.8
regulars' credits behind that                     11.0                      66.0
 credits of 5 minutes or more                      4.0                       5.0
Seven open days before, eleven after, with different weekdays in each, so credits per day is not a clean comparison. The weekly counts below are.
site  week 1  week 2  week 3  week 4
  FF     874     961    1093    1197
  PC     306     298     246     223
  TT     207     264     286     281
Paid credits over five minutes in June, by gun:
site  Rivet Gun  Barn Broom  Spike Rifle  Arc Welder
  FF         14          71           33           0
  PC          0          16            0           0
  TT          3           2            4           0
Who holds the cabinet at the Tilted Token: goes on the same card started within a minute of the last one ending count as one sitting.
                             Tilted Token  count
                         sittings in June  604.0
                           over 5 minutes   52.0
         ... of those, made of one credit    1.0
... of those, made of two or more credits   51.0
      cards with a sitting over 5 minutes   31.0
                 longest sitting, minutes   21.3

=== 9 Model fit: The replay model against June
                                        crowd   source  T1, s  T2, %  T3, s  T4, s
               v0.92, setting 3 (fitted here) June log   81.0   30.1  101.5  379.8
               v0.92, setting 3 (fitted here)    model   82.8   30.1  103.9  378.8
          v0.91, week 1 (not used in the fit) June log   83.1   30.4   81.0    NaN
          v0.91, week 1 (not used in the fit)    model   83.1   30.2   84.1    NaN
Setting 5, Tilted Token (not used in the fit) June log   64.8   43.9   91.3  284.8
Setting 5, Tilted Token (not used in the fit)    model   64.8   44.0   92.5  314.7
Two things were left out of the fitting on purpose, week 1 and Bradley's setting 5, and the model lands on both.
Where r7 is silent I tried the alternatives against the logs. Ratio of hearts lost per wave, model over June; 1.00 is perfect:
                                 reading of the rules  Rivet Gun  Barn Broom  Spike Rifle  Arc Welder
USED: oldest bug first, acquire starts after a reload       0.97        0.89         1.03        0.98
        oldest bug first, acquire overlaps the reload       0.95        0.77         0.95        0.95
  soonest strike first, acquire starts after a reload       0.94        0.86         1.00        0.94
Fitted values: acquire time 35 frames at 47% Rivet aim, falling as aim improves (43 at 37%, 29 at 56%, 23 at 66%). Matthew's ballpark was 41, 33, 27, 23. The odds of being on target rise in proportion to reticle radius from gun to gun.
player's credit number  typical Rivet aim, %  spread (log-odds)
                     1                  36.6               0.29
                   10+                  54.6               0.29
                   2-4                  43.0               0.31
                   5-9                  49.2               0.27
                nocard                  40.8               0.38
The lane engine was also written a second time in plain Python, and checked against the C version:
        gun wave  players  hearts lost, Python  hearts lost, C  credit ends %, Python  credit ends %, C
  Rivet Gun  1-4        1                 0.16            0.16                    0.0               0.0
 Barn Broom  2-5        1                 4.84            4.85                   63.0              63.0
Spike Rifle  3-3        2                 3.90            3.89                   94.9              94.5
 Arc Welder  2-2        1                 5.06            5.07                    2.5               2.7
  Rivet Gun  3-1        1                 4.24            4.25                   18.1              18.0


… (the rest is in the original file)
```

## workings\_code/run\_workings.py

[Open the file](output/workings_code/run_workings.py) · Python code, 37 KB

```
"""Runs every step from the June logs to the v1.0 numbers and writes the workings workbook.
   python run_workings.py <folder with the June files> <workbook to write>          about five minutes"""
import os, sys, json
if len(sys.argv) > 1: os.environ['NIGHT_SHIFT_INPUTS'] = os.path.abspath(sys.argv[1])
from model import *
import model as M
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(M.HERE, '..', 'night_shift_v1.0_workings.xlsx')
c, w = load_logs(); J = {}; SHEETS = []
def sheet(name, title, *parts): SHEETS.append((name, title, parts)); print(f'\n=== {name}: {title}'); [print(p if isinstance(p, str) else p.to_string(index=False)) for p in parts]
r1 = lambda x: round(float(x), 1); r2 = lambda x: round(float(x), 2); pct = lambda x: round(100*float(x), 1)
paid = c[~c.house]; base = c[c.base]; bf = base[base.fresh]

# ---- 1 data checks
meter = pd.read_excel(os.path.join(INPUTS, 'location_test_site_log.xlsx'), sheet_name='Daily meter'); meter['date'] = pd.to_datetime(meter.date)
d = meter.merge(paid.groupby(['d', 'site']).size().rename('log').reset_index(), left_on=['date', 'site'], right_on=['d', 'site'], how='left'); d['gap'] = d['paid credits'].fillna(0)-d.log.fillna(0)
ww = w.merge(c[['credit_id', 'weapon', 'build', 'last_wave', 'seat', 'setting', 'house']], on='credit_id'); cleared = ww[ww.wave != ww.last_wave]
need = {}
for b, C in ((.91, C91), (.92, C92)):
    for g in GUNS:
        for i, v in enumerate(WAVES):
            for p in (1, 2):
                for k, l in enumerate(lanes(C, i, p)): need[b, g, v, p, k] = sum(hits_to_kill(C, g, e, p) for e in l)
match = np.mean([need[b, g, v, p, int(p == 2 and s == 'P2')] == h for b, g, v, p, s, h in zip(cleared.build, cleared.weapon, cleared.wave, cleared.players, cleared.seat, cleared.hits)])
def strike_times(i, p, seat, mult):
    l = lanes(C92, i, p)[0 if p == 1 or seat == 'P1' else 1]; sp = C92['V'][i]['spawn_spacing_frames']
    return np.array([(n*sp+round(C92['E'][e]['attack_window_frames']*mult)*(1+2*k))/60 for n, e in enumerate(l) for k in range(12)])
last = ww[ww.wave == ww.last_wave]
fit_set = {}
for nm, m in (('rest', last[last.setting == 3]), ('TT5', last[last.setting == 5])):
    for s in (1, 2, 3, 4, 5): fit_set[nm, s] = np.mean([np.abs(strike_times(WI[a], p, q, C92['O'][s])-t).min() < .051 for a, p, q, t in zip(m.wave, m.players, m.seat, m.secs)])
chk = pd.DataFrame([
    ['Credits in the log', len(c), ''], ['House card FF-00113 (free play, techs and closers)', int(c.house.sum()), f'average {c[c.house].length_s.mean():.0f} s, {int((c[c.house].weapon=="Spike Rifle").sum())} of them on the Spike Rifle. Left out of everything below.'],
    ['Paid credits in the log', len(paid), ''], ['Paid credits on the meters', int(meter['paid credits'].sum()), 'Difference is 13 credits at the cinema on 23 June, router down. Every other cabinet-day agrees exactly.'],
    ['Cabinet-days where log and meter disagree', int((d.gap != 0).sum()), ''],
    ['Waves survived, all credits', len(cleared), ''], ['... where logged hits equal the hits the r7 rules call for', f'{match:.1%}', 'So damage, armor, bug counts, lanes and the two-player scalars are understood exactly.'],
    ['Last heart lost at a moment r7 allows, setting 3 (outside Tilted Token 17 to 28 June)', f"{fit_set['rest', 3]:.1%}", 'The setting is not logged, but strike times give it away.'],
    ['Same test, Tilted Token 17 to 28 June, at setting 5', f"{fit_set['TT5', 5]:.1%}", f"At setting 3 only {fit_set['TT5', 3]:.1%} fit. He was on 5 the whole time and nobody else moved theirs."],
    ['Credits the targets are read on: v0.92, setting 3, house card out', len(base), f'June 8 to 28, less Tilted Token from June 17. Of these {len(bf)} start at 1-1.']], columns=['check', 'result', 'note'])
J['n'] = dict(all=len(c), paid=len(paid), base=len(base), waves=len(cleared), match=match)
sheet('1 Data checks', 'What is in the logs and which rows count', chk)

# ---- 2 June against the targets
def line(nm, m):
    x = c[m]; t = read_targets(x.length_s, x.grp, x.fresh); f = x[x.fresh]
    return [nm, len(x), int((f.grp == '1').sum()), int((f.grp == '10+').sum()), r1(t['T1']), r1(t['T2']), r1(t['T3']), r1(t['T4']) if t['T4'] == t['T4'] else None]
rows = [line('June as the targets define it: v0.92, setting 3, no house card', c.base), line('  everything in the log, nothing removed', c.credit_id > 0), line('  week 1 only (v0.91)', (c.build == .91) & ~c.house),
        line('  Flatland', c.base & (c.site == 'FF')), line('  Post Rock Cinema', c.base & (c.site == 'PC')), line('  Tilted Token, setting 3 (June 9 to 16)', c.base & (c.site == 'TT')), line('  Tilted Token, setting 5 (June 17 to 28)', c.setting == 5)] + [line(f'  week {k}', c.base & (c.week == k)) for k in (2, 3, 4)]
t_june = pd.DataFrame(rows, columns=['rows used', 'credits', 'first credits', "regulars' credits", 'T1 median first credit, s', 'T2 first credits under 60 s, %', 'T3 average, s', 'T4 regulars 90th pct, s'])
J['june'] = dict(zip(('T1', 'T2', 'T3', 'T4'), rows[0][4:])); J['june_rows'] = {r[0].strip(): r[1:] for r in rows}
nw = bf[bf.grp == '1']; rg = bf[bf.grp == '10+']
sheet('2 June vs targets', 'T1 to T4 read from the logs', t_june, 'T1, T2 and T4 use credits that start at 1-1. T3 uses every paid credit. A regular is a card on its tenth credit or later, continues counted.',
      pd.DataFrame([['First credits that start with two players, %', pct((nw.players_at_start == 2).mean())], ['First credits on the Rivet Gun, %', pct((nw.weapon == 'Rivet Gun').mean())], ['First credits that end before stage 2, %', pct((nw.last_wave.map(WI) < 5).mean())],
                    ["Regulars' median credit, s", r1(rg.length_s.median())], ["Regulars' credits over 5 minutes, %", pct((rg.length_s > 300).mean())], ['Longest paid credit all month, s', r1(paid.length_s.max())]], columns=['also', 'value']))
J['new2p'] = pct((nw.players_at_start == 2).mean()); J['new_before2'] = pct((nw.last_wave.map(WI) < 5).mean()); J['maxlen'] = float(paid.length_s.max())

# ---- 3 weapons
dash = c[c.fresh].groupby('weapon').length_s.mean(); clean = bf.groupby('weapon').length_s.mean()
sm = (bf.hits+8*.42)/(bf.shots+8); gi = bf.weapon.map(GUNS.index).values; eq = to_rivet(sm, gi); x = bf.assign(band=pd.cut(eq, [0, .3, .36, .42, .48, .54, .9]), aimv=eq)
t = x.groupby(['band', 'weapon'], observed=True).length_s.mean().unstack(); n = x.groupby(['band', 'weapon'], observed=True).size().unstack(); wt = n.sum(axis=1)/n.values.sum(); am = t.mul(wt, axis=0).sum()
def same_card(g):
    R = []
    for _, z in bf[bf.card_id.notna()].groupby('card_id'):
        a, b = z[z.weapon == 'Rivet Gun'], z[z.weapon == g]
        for q in b.itertuples():
            y = a[(a.nth-q.nth).abs() <= 4]
            if len(y): R.append((q.length_s, y.length_s.mean()))
    R = np.array(R); rng = np.random.default_rng(1); bs = [np.divide(*R[rng.integers(0, len(R), len(R))].mean(0)) for _ in range(1000)]
    return R[:, 0].mean()/R[:, 1].mean(), *np.percentile(bs, [5, 95]), len(R)
L92 = like_for_like(Crowd(c, c.base), C92); rows = []
reg_share = bf.groupby('weapon').apply(lambda z: (z.grp == '10+').mean(), include_groups=False)
for g in GUNS:
    s = (1, 1, 1, 0) if g == 'Rivet Gun' else same_card(g); mdl = 1 if g == 'Rivet Gun' else L92['all']['T5'][g]
    rows.append([g, int(round(dash[g])), r2(dash[g]/dash['Rivet Gun']), pct(reg_share[g]), r2(am[g]/am['Rivet Gun']), r2(s[0]), f'{s[1]:.2f} to {s[2]:.2f}' if s[3] else '', s[3] or None, r2(mdl)])
J['guns'] = {r[0]: dict(dash=r[1], raw=r[2], regs=r[3], aim=r[4], card=r[5], card_ci=r[6], model=r[8]) for r in rows}
tb = pd.DataFrame([[f'{i.left:.0%} to {i.right:.0%}']+[r1(t.loc[i, g]) for g in GUNS]+[int(n.loc[i, g]) for g in GUNS] for i in t.index], columns=['Rivet-equivalent aim']+[g+', s' for g in GUNS]+[g+', credits' for g in GUNS])
sheet('3 Weapons', 'T5: the raw averages mislead, the like-for-like ones do not', pd.DataFrame(rows, columns=['gun', 'dashboard average, s', 'raw ratio to Rivet', '% of its credits by regulars', 'like for like, matched on aim', 'like for like, same card', 'same card, 90% range', 'pairs', 'like for like, model']),
      'Dashboard = all credits from 1-1, both builds, house card in. That is how 160 and 103 come about. 48 of the Spike Rifle credits are the house card.',
      'Matched on aim = credits sorted by how well the player was hitting (converted to Rivet Gun terms so the wide reticle gets no credit), then averaged with the same weights for every gun. Same card = the same person within four credits of each other.', tb)

# ---- 4 hits to kill
def htk(C): return [[b_['name'], g]+[hits_to_kill(C, g, i, p) for p in (1, 2)] for i, b_ in enumerate(C['E']) for g in GUNS]
V10 = [('X', 'coop_enemy_hp_scalar', None, 1.0), ('X', 'heart_crate_wave', None, 2), ('X', 'heart_crate_hearts', None, 5), ('W', 'Barn Broom', 'damage', 5), ('E', 'Husk Beetle', 'hp', 21), ('V', '3-1', None, 50)]
N = change(C92, V10); SP12 = change(C92, [('W', 'Spike Rifle', 'damage', 12)])
a = [htk(C) for C in (C91, C92, SP12, N)]
H = pd.DataFrame([z[0][:2]+[z[k][j] for k in range(4) for j in (2, 3)] for z in zip(*a)], columns=['bug', 'gun']+[f'{v}, {p}' for v in ('v0.91', 'v0.92', 'v0.92 with Spike at 12', 'v1.0') for p in ('solo', 'two-player')])
sheet('4 Hits to kill', 'Why some changes do nothing and others do a lot', H, 'Damage is in whole numbers, so a change only matters when it changes the count of hits. Broom 8 to 7 in June changed only the Queen, which no paying customer fights for long. Spike 16 to 12 changes only the Queen solo, but doubles the hits on every Weevil with two players.',
      'The two-player HP scalar: at 1.5 and at 1.3 a Weevil takes three Rivet hits against two solo. 1.1 still rounds to 11 HP and three hits. It has to come down to 1.0 to give the hit back.')

# ---- 5 two-player
bt = x.groupby(['weapon', 'band', 'players_at_start'], observed=True).length_s.agg(['mean', 'size']).unstack(); rows = []
for g in GUNS:
    z = bt.loc[g].dropna(); q = z['size'].sum(axis=1); rr = bf[bf.weapon == g].groupby('players_at_start').length_s.mean()
    rows.append([g, r1(rr[1]), r1(rr[2]), r2(rr[2]/rr[1]), r2((z['mean'][2]*q).sum()/(z['mean'][1]*q).sum()), r2(L92['all']['T6'][g])])
J['two'] = {r[0]: dict(raw=r[3], aim=r[4], model=r[5]) for r in rows}
sheet('5 Two-player', 'T6: length per player, paired against solo, same gun', pd.DataFrame(rows, columns=['gun', 'solo, s', 'paired, s', 'raw ratio', 'like for like, matched on aim', 'like for like, model']), 'The raw ratio is pulled down because newcomers play in pairs and regulars play alone.',
      pd.DataFrame([[k, pct((bf[bf.grp == k].players_at_start == 2).mean())] for k in GROUPS], columns=["player's credit number", '% of starts with two players']))

# ---- 6 coming back
cards = paid[paid.card_id.notna()]; f1 = cards[cards.nth == 1].set_index('card_id'); lt = cards[cards.nth > 1].merge(f1[['d']].rename(columns={'d': 'd1'}), left_on='card_id', right_index=True); gap = (lt.d-lt.d1).dt.days
f1['back'] = f1.index.isin(lt[(gap >= 1) & (gap <= 7)].card_id); e = f1[f1.d <= '2026-06-21']; e = e.assign(b=pd.cut(e.length_s, [0, 60, 90, 120, 500], labels=['under 60 s', '60 to 90 s', '90 to 120 s', 'over 120 s']))
ret = e.groupby('b', observed=True).back.agg(['size', 'mean']); J['ret'] = {k: [int(v['size']), pct(v['mean'])] for k, v in ret.iterrows()}
import statsmodels.api as sm_
X = sm_.add_constant(pd.DataFrame({'minutes on first credit': e.length_s/60, 'aim on first credit': e.hits/e.shots, 'two-player': (e.players_at_start == 2)*1., 'Flatland': (e.site == 'FF')*1.}).astype(float)); lg = sm_.Logit(e.back.astype(float), X).fit(disp=0)
J['ret_or'] = float(np.exp(lg.params.iloc[1])); bs = e[e.d >= '2026-06-08']; J['ret_site'] = {k: [int(len(v)), pct(v.back.mean())] for k, v in e.groupby('site')}; J['ret_all'] = [len(e), pct(e.back.mean())]
ffc = paid[(paid.site == 'FF') & paid.card_id.notna()].copy(); fd = ffc.groupby('card_id').d.transform('min'); ffc['kind'] = np.where(ffc.d == fd, 'first day on the game', 'a later day')
grow = ffc.groupby(['kind', 'week']).size().unstack(); grow.loc['cards on their first day'] = ffc[ffc.nth == 1].groupby('week').size(); grow = grow.reset_index().rename(columns={'kind': 'credits from cards on', 1: 'week 1', 2: 'week 2', 3: 'week 3', 4: 'week 4'}); J['grow'] = grow.values.tolist()
sheet('6 Coming back', 'New cards seen again on another day within 7 days, by length of their first credit', pd.DataFrame([[k, v[0], v[1]] for k, v in J['ret'].items()], columns=['first credit', 'new cards', '% back within 7 days']),
      'Cards first seen June 1 to 21, so each had seven days to return. Cash and bank-tap customers cannot be followed.', pd.DataFrame([[k, v[0], v[1]] for k, v in J['ret_site'].items()], columns=['site', 'new cards', '% back within 7 days']),
      pd.DataFrame([[i, r2(np.exp(lg.params[i])), round(float(lg.pvalues[i]), 4)] for i in X.columns[1:]], columns=['logistic regression', 'odds multiplier', 'p value']), 'Length still counts after allowing for aim, so this is not only good players sticking around. It is a link, not proof: I do not forecast return visits from it.',
      'Flatland is growing on people coming back, not on new faces. Paid credits there by week:', grow)

# ---- 7 the line
root = {}
for i_, k_ in zip(paid.credit_id, paid.continue_of): root[i_] = root.get(k_, k_) if k_ == k_ else i_
vis = paid.assign(root=paid.credit_id.map(root)).groupby('root').agg(site=('site', 'first'), L=('length_s', 'sum')); J['visits'] = {s_: [len(z_), int((z_ > 300).sum()), int((z_ > 480).sum()), float(z_.max())] for s_, z_ in vis.groupby('site').L}
pk = lambda z: (z.t.dt.dayofweek.isin([4, 5]) & z.t.dt.hour.between(17, 20)); ff = paid[paid.site == 'FF']; busy = []
for s in ('FF', 'TT', 'PC'):
    z = paid[paid.site == s].sort_values('t'); iv = []
    for a_, b_ in zip(z.t, z.t+pd.to_timedelta(z.length_s+10, unit='s')):
        if iv and a_ <= iv[-1][1]: iv[-1][1] = max(iv[-1][1], b_)
        else: iv.append([a_, b_])
    for day in z.d.unique():
        for h in range(10, 24):
            h0 = day+pd.Timedelta(hours=h); h1 = h0+pd.Timedelta(hours=1); busy.append([s, h0, sum(max(0, (min(b_, h1)-max(a_, h0)).total_seconds()) for a_, b_ in iv if b_ > h0 and a_ < h1)/3600])
busy = pd.DataFrame(busy, columns=['site', 't', 'busy']); busy['peak'] = pk(busy)
op = {'FF': {0: (11, 21), 1: (11, 21), 2: (11, 21), 3: (11, 21), 4: (11, 23), 5: (10, 23), 6: (12, 20)}, 'TT': {1: (16, 24), 2: (16, 24), 3: (16, 24), 4: (15, 24), 5: (15, 24), 6: (14, 20)}, 'PC': {k: (12, 22) for k in range(7)}}
busy['open'] = [op[s].get(t_.dayofweek, (0, 0))[0] <= t_.hour < op[s].get(t_.dayofweek, (0, 0))[1] for s, t_ in zip(busy.site, busy.t)]; bo = busy[busy.open]
rows = [['Flatland, Fri and Sat 5 to 9 pm', 8, pct(bo[(bo.site == 'FF') & bo.peak].busy.mean()), r1(pk(ff).sum()/4)], ['Flatland, the rest of the week', 73-8, pct(bo[(bo.site == 'FF') & ~bo.peak].busy.mean()), r1((~pk(ff)).sum()/4)]]+[[nm, hrs, pct(bo[bo.site == s].busy.mean()), r1((paid.site == s).sum()/4)] for s, nm, hrs in (('TT', 'Tilted Token, all hours', 48), ('PC', 'Post Rock Cinema, all hours', 70))]
J['busy'] = rows; J['peak_extra'] = pk(ff).sum()/4/3
sheet('7 The line', 'How often a cabinet is in use', pd.DataFrame(rows, columns=['where and when', 'open hours a week', '% of the time somebody is playing', 'paid credits a week']), f'A quarter shorter games can add at most a third more credits, and only while there is a line. That is {pk(ff).sum()/4:.0f} credits a week at Flatland, so at most {pk(ff).sum()/12:.0f} more, or ${pk(ff).sum()/12*1.25:.0f} a week, against average weekly takings there of ${meter[meter.site=="FF"]["takings $"].sum()/4:.0f}.',
      f'Ten seconds for prompts is allowed after each credit. Flatland credits over 5 minutes: {int((ff.length_s>300).sum())} in the month, {int(((ff.length_s>300)&(ff.weapon=="Barn Broom")).sum())} on the Barn Broom. Cinema: {int(((paid.site=="PC")&(paid.length_s>300)).sum())}, all {int(((paid.site=="PC")&(paid.length_s>300)&(paid.weapon=="Barn Broom")).sum())} on the Barn Broom.',
      'How long one player stays on, continues added together:', pd.DataFrame([[k_]+v_ for k_, v_ in J['visits'].items()], columns=['site', 'plays', 'over 5 min', 'over 8 min', 'longest, s']))
for s in ('FF', 'TT', 'PC'): z = paid[paid.site == s]; J['long_'+s] = [len(z), int((z.length_s > 300).sum()), int(((z.length_s > 300) & (z.weapon == 'Barn Broom')).sum()), float(z.length_s.max())]

# ---- 8 Bradley's setting
tt = paid[paid.site == 'TT']; a_, b_ = tt[(tt.build == .92) & (tt.setting == 3)], tt[tt.setting == 5]; rows = []
for nm, f in (('credits', len), ('credits per open day', lambda z: r1(len(z)/z.d.nunique())), ('median first credit, s', lambda z: r1(z[z.nth == 1].length_s.median())), ('first credits under 60 s, %', lambda z: pct((z[z.nth == 1].length_s < 60).mean())), ('average credit, s', lambda z: r1(z.length_s.mean())), ('regulars 90th percentile, s', lambda z: r1(z[z.fresh & (z.grp == '10+')].length_s.quantile(.9))), ("regulars' credits behind that", lambda z: int((z.fresh & (z.grp == '10+')).sum())), ('credits of 5 minutes or more', lambda z: int((z.length_s >= 300).sum()))): rows.append([nm, f(a_), f(b_)])
J['tt'] = {r[0]: r[1:] for r in rows}; wk = paid.groupby(['site', 'week']).size().unstack(); J['weeks'] = {s: [int(v) for v in wk.loc[s]] for s in wk.index}; lg_ = paid[paid.length_s > 300].groupby(['site', 'weapon']).size().unstack(fill_value=0).reindex(columns=GUNS, fill_value=0); J['longgun'] = {s: [int(v) for v in lg_.loc[s]] for s in lg_.index}
tc = paid[(paid.site == 'TT') & paid.card_id.notna()].sort_values(['card_id', 't']); tc['end'] = tc.t+pd.to_timedelta(tc.length_s, unit='s'); tc['sit'] = ((tc.t-tc.groupby('card_id').end.shift()).dt.total_seconds().fillna(1e9) > 60).cumsum()
sit = tc.groupby('sit').agg(card=('card_id', 'first'), a=('t', 'min'), b=('end', 'max'), n=('t', 'size')); sit['m'] = (sit.b-sit.a).dt.total_seconds()/60; lg5 = sit[sit.m > 5]
hold = pd.DataFrame([['sittings in June', len(sit)], ['over 5 minutes', len(lg5)], ['... of those, made of one credit', int((lg5.n == 1).sum())], ['... of those, made of two or more credits', int((lg5.n > 1).sum())], ['cards with a sitting over 5 minutes', lg5.card.nunique()], ['longest sitting, minutes', r1(sit.m.max())]], columns=['Tilted Token', 'count']); J['hold'] = hold.values.tolist()
sheet('8 Setting 5', 'The Tilted Token before and after June 17', pd.DataFrame(rows, columns=['measure', 'setting 3, June 9 to 16', 'setting 5, June 17 to 28']), 'Seven open days before, eleven after, with different weekdays in each, so credits per day is not a clean comparison. The weekly counts below are.', wk.reset_index().rename(columns={k: f'week {k}' for k in (1, 2, 3, 4)}), 'Paid credits over five minutes in June, by gun:', lg_.reset_index(),
      'Who holds the cabinet at the Tilted Token: goes on the same card started within a minute of the last one ending count as one sitting.', hold)

# ---- 9 fit
B = Crowd(c, c.base); K1 = Crowd(c, (c.build == .91) & ~c.house, cont=B.cont); K5 = Crowd(c, c.setting == 5, cont=B.cont); rows = []
for nm, K, C, st, m in (('v0.92, setting 3 (fitted here)', B, C92, 3, c.base), ('v0.91, week 1 (not used in the fit)', K1, C91, 3, (c.build == .91) & ~c.house), ('Setting 5, Tilted Token (not used in the fit)', K5, C92, 5, c.setting == 5)):
    o = read_targets(c[m].length_s, c[m].grp, c[m].fresh); z = targets(K.replay(C, st, 40)); rows += [[nm, 'June log']+[r1(o[k]) if o[k] == o[k] else None for k in o], [nm, 'model']+[r1(z[k]) if z[k] == z[k] else None for k in z]]
J['fit'] = rows; q = ww[ww.credit_id.isin(base.credit_id)].copy(); gi = q.weapon.map(GUNS.index).values
AL = Crowd(c.assign(fresh=True), c.base, aim=B.aim, cont=B.cont); where = pd.Series(range(len(AL.x)), index=AL.x.credit_id); qi = q.credit_id.map(where).values; var = []     # aim of every June credit, drawn from what its shots say

… (the rest is in the original file)
```

## workings\_code/wave\_sim.c

[Open the file](output/workings_code/wave_sim.c) · C file, 7 KB

```
// Night Shift at Silo 9: wave and credit simulator behind the v1.0 numbers.
// Implements combat rules r7, sections 1 to 7, at 60 frames a second. Called from model.py, which compiles it.
// p = chance a trigger pull is on target. a = average acquire time in frames (r7 section 8).
// Switches for things r7 does not spell out (see the Fit sheet for how each was settled against the logs):
//   gapvar 1  after a kill the acquire time overlaps both the firing gap and the reload
//   gapvar 3  it overlaps the firing gap, but after a reload it starts once the reload is done  <- used
//   target 0  oldest bug in the lane first  <- used      target 1  the bug that will strike soonest first
//   acqdist 0 acquire time is even between two-thirds and four-thirds of its average  <- used   1 normal   2 lognormal
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s0=88172645463325252ULL,s1=362436069ULL;
void seed(uint64_t x){s0=x*0x9E3779B97F4A7C15ULL+1;s1=x^0xD1B54A32D192ED03ULL;if(!s1)s1=1;for(int i=0;i<20;i++){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);}}
static inline double U(void){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return ((s1+b)>>11)*(1.0/9007199254740992.0);}
static double N(void){double u=U(),v=U();if(u<1e-300)u=1e-300;return sqrt(-2*log(u))*cos(6.283185307179586*v);}
typedef struct { // one build
 int dmg[4],pel[4],itv[4],mag[4],rel[4];
 int hp[5],arm[5],win[5];            // win already multiplied by operator setting
 int nb[20][3]; signed char lane[20][3][96]; // bug lists: [w][0]=solo, [1]=left,[2]=right
 int spc[20]; double trav[20];
 int starth,maxh; double thr; int ssh,ssmax,crateh,cratew,mercy; double hpsc; int trans;
 int acqdist, gapvar, target; double acqsd;
} Cfg;
typedef struct {double p,a;int g;int h;int ss;int alive; int shots,hits,lost,gain; double t; int ws,wh,wl,wg; double wsecs; double lastloss;} Pl;
static inline double acq(const Cfg*c,double m){double x; if(c->acqdist==0) return m*(1-c->acqsd+2*c->acqsd*U()); if(c->acqdist==2) return m*exp(c->acqsd*N()-0.5*c->acqsd*c->acqsd); x=m*(1+c->acqsd*N()); return x<3?3:x;}
// one lane; returns clear time (frames) or death time, sets *dead
static double lane(const Cfg*c,int w,int li,int np,Pl*q,int*dead){
 int n=c->nb[w][li]; const signed char*L=c->lane[w][li]; int g=q->g;
 double hp[96],sp[96],nx[96]; char al[96];
 for(int i=0;i<n;i++){int e=L[i]; double h=c->hp[e]; if(np==2){h=floor(h*c->hpsc+1e-9); if(e==4)h/=2;} hp[i]=h; sp[i]=(double)i*c->spc[w]; nx[i]=sp[i]+c->win[e]; al[i]=1;}
 int mag=c->mag[g],left=n; double t=0,ready=0; double last=q->lastloss; *dead=0; q->ws=q->wh=q->wl=0;
 int cur=-1; double shot=0;
 #define STRIKES(T) for(;;){int b=-1;double m=T; for(int i=0;i<n;i++) if(al[i]&&nx[i]<=m){ if(b<0||nx[i]<nx[b]){b=i;m=nx[i];} } if(b<0)break; double ts=nx[b]; nx[b]+=2*c->win[(int)L[b]]; if(ts-last>=c->mercy-1e-9){last=ts;q->h--;q->wl++; if(q->h<=0){*dead=1;q->lastloss=last;return ts;}}}
 while(left){
   if(cur<0){ // choose target
     double best=1e18; int b=-1;
     int any=0; for(int i=0;i<n;i++) if(al[i]&&sp[i]<=t){any=1; double key=c->target==0?sp[i]:nx[i]; if(key<best){best=key;b=i;}}
     if(!any){for(int i=0;i<n;i++) if(al[i]){b=i;break;} }
     cur=b; double st=sp[b]>t?sp[b]:t; shot=st+acq(c,q->a); if(shot<ready)shot=ready;
     if(c->target==1 && !any) STRIKES(st);
   }
   STRIKES(shot);
   t=shot; mag--; q->ws++;
   double gap=c->itv[g]; int rl=0; if(mag<=0){gap=c->rel[g];mag=c->mag[g];rl=1;}
   if(U()<q->p){q->wh++; int e=L[cur]; int d=c->dmg[g]-c->arm[e]; if(d<1)d=1; hp[cur]-=d*c->pel[g];
     if(hp[cur]<=1e-9){al[cur]=0;left--;cur=-1; ready=(rl||c->gapvar)?t+gap:t; if(c->gapvar==2||(c->gapvar==3&&rl))t=ready; continue;}}
   shot=t+gap;
 }
 q->lastloss=last; return t;
}
// play wave; np live players. updates hearts and gains. secs per player
static void wave(const Cfg*c,int w,Pl*P,int*idx,int np){
 double end=c->trav[w]*60; int dead[2]; double tt[2];
 for(int k=0;k<np;k++){Pl*q=&P[idx[k]]; q->lastloss=-1e9; int li=np==1?0:(idx[k]==0?1:2); tt[k]=lane(c,w,li,np,q,&dead[k]);}
 for(int k=0;k<np;k++) if(!dead[k]&&tt[k]>end) end=tt[k];
 for(int k=0;k<np;k++){Pl*q=&P[idx[k]]; q->shots+=q->ws;q->hits+=q->wh;q->lost+=q->wl; q->wg=0;
   if(dead[k]){q->alive=0;q->wsecs=tt[k]/60;q->t+=q->wsecs;continue;}
   q->wsecs=end/60+c->trans; q->t+=q->wsecs; int h=q->h;
   if(q->ss<c->ssmax && q->wh*100.0>=c->thr*q->ws-1e-9){q->ss++; h+=c->ssh;}
   if(h>c->maxh)h=c->maxh;
   if(w%5+1==c->cratew){h+=c->crateh;} if(h>c->maxh)h=c->maxh;
   q->wg=h-q->h; q->gain+=q->wg; q->h=h;}
}
// single wave from a given state (validation)
void onewave(const Cfg*c,int n,const int*w,const int*np,const int*seat,const int*h,const int*g,const double*p,const double*a,int reps,double*lost,double*died,double*tclear){
 for(int i=0;i<n;i++){double L=0,D=0,T=0;for(int r=0;r<reps;r++){Pl q;memset(&q,0,sizeof q);q.p=p[i];q.a=a[i];q.g=g[i];q.h=h[i];q.lastloss=-1e9;int d;double t=lane(c,w[i],np[i]==1?0:1+seat[i],np[i],&q,&d);L+=q.wl;D+=d;T+=t/60;}lost[i]=L/reps;died[i]=D/reps;tclear[i]=T/reps;}
}
// whole credits. Pairs: rows (2*i,2*i+1); a2<=0 means solo. start wave sw. out per player: t,lastwave,shots,hits,lost,gain
void credits(const Cfg*c,int n,const int*sw,const int*g,const double*p,const double*a,double*out){
 for(int i=0;i<n;i++){Pl P[2];memset(P,0,sizeof P);
  for(int k=0;k<2;k++){Pl*q=&P[k];q->p=p[2*i+k];q->a=a[2*i+k];q->g=g[2*i+k];q->h=c->starth;q->alive=q->a>0;}
  int lw[2]={sw[i],sw[i]};
  for(int w=sw[i];w<20;w++){ if(w%5==0)P[0].ss=P[1].ss=0; int idx[2],np=0; for(int k=0;k<2;k++)if(P[k].alive){idx[np++]=k;lw[k]=w;} if(!np)break; wave(c,w,P,idx,np);}
  for(int k=0;k<2;k++){double*o=out+6*(2*i+k);o[0]=P[k].t;o[1]=P[k].alive?20:lw[k];o[2]=P[k].shots;o[3]=P[k].hits;o[4]=P[k].lost;o[5]=P[k].gain;}
 }
}
// Sessions with continues. cp[2*n][4]: chance of continuing after a credit of <60, 60-120, 120-180, 180+ s.
// out rows: session, seat, seq, players_at_start, start_wave, length, last_wave, shots, hits, lost, gain. returns row count
int sessions(const Cfg*c,int n,const int*g,const double*p,const double*a,const double*p2,const double*a2,const double*cp,double*out,int maxrow){
 int R=0;
 for(int i=0;i<n;i++){Pl P[2];memset(P,0,sizeof P);int sq[2]={0,0},sw[2]={0,0},pl[2]={0,0},in[2];
  for(int k=0;k<2;k++){Pl*q=&P[k];q->p=p[2*i+k];q->a=a[2*i+k];q->g=g[2*i+k];in[k]=q->a>0;q->h=c->starth;q->alive=0;}
  for(int w=0;w<20;w++){
   int idx[2],np=0;
   for(int k=0;k<2;k++){ if(w%5==0)P[k].ss=0; if(in[k]){idx[np++]=k;}}
   if(!np)break;
   for(int j=0;j<np;j++){int k=idx[j]; if(!P[k].alive){Pl*q=&P[k];q->alive=1;q->h=c->starth;q->t=0;q->shots=q->hits=q->lost=q->gain=0;q->ss=0;sw[k]=w;pl[k]=np;if(sq[k]){q->p=p2[2*i+k];q->a=a2[2*i+k];}}}
   wave(c,w,P,idx,np);
   for(int j=0;j<np;j++){int k=idx[j];Pl*q=&P[k]; int end=!q->alive||w==19;
     if(end&&R<maxrow){double*o=out+11*R++;o[0]=i;o[1]=k;o[2]=sq[k];o[3]=pl[k];o[4]=sw[k];o[5]=q->t;o[6]=q->alive?20:w;o[7]=q->shots;o[8]=q->hits;o[9]=q->lost;o[10]=q->gain;
       int b=q->t<60?0:q->t<120?1:q->t<180?2:3; sq[k]++; if(U()>=cp[4*(2*i+k)+b]){in[k]=0;} q->alive=0;}
   }}
 }
 return R;
}
```
