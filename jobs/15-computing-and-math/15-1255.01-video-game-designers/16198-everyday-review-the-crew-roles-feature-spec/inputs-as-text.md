# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Crew\_Roles\_Feature\_Spec\_v0.3.docx

[Open the file](inputs/Crew_Roles_Feature_Spec_v0.3.docx) · Word document, 308 KB

Feature spec for Deepwater Salvage v1.6, “Spring Tide” update

| **Author**                   | **Version** | **Date**         | **Status**                                         |
|------------------------------|-------------|------------------|----------------------------------------------------|
| Dylan Spencer, Game Designer | 0.3 (draft) | December 8, 2026 | For design review before the Dec 17 feature review |

#### 1. What this is

Today all four seats in Deepwater Salvage do the same thing. The sub runs on a rail, everyone has an identical claw, and everyone grabs. It is a good four and a half minutes, but guests who come back get the same four and a half minutes again. In the exit survey “same every time” is the top reason people give for not replaying.

Crew Roles gives each seat its own job. One person drives, one runs the claw, one runs sonar, one keeps the hull together. You need each other to finish, and next time you can try a different job.

##### Goals

- **G1. Bring people back.** Move the share of cards that play a second mission within 13 weeks from 29% to 40%.

- **G2. Everyone has a job that matters.** A guest should be able to say what they did for the crew.

- **G3. Get crews talking.** Roles should need information that another seat has.

- **G4. No extra work for attendants.** One attendant still runs the attraction.

##### Not in this feature

No new trenches, no new cabinet hardware, no change to the 4:30 mission length or the price.

#### 2. Guest flow

(picture: Flowchart of one mission from boarding to the next crew boarding, with new steps in green)

*Figure 1. One mission, door to door. Times are targets. Steps run one after another.*

- **Role Select.** Starts once all lap bars are locked. First to press gets the role. When the timer runs out, anyone without a role is given one of the roles left.

- **Role How-To.** A 20 second animated clip on each station panel showing that role’s controls.

- **Mission.** Same trench, same 4:30. Deep Haul replaces the last 30 seconds.

- **Badge Screen.** Each player sees their XP, rank and badge on the station panel after the results.

#### 3. Role Select screen

(picture: Wireframe with four role cards, each with an icon, name, description and lock-in state, and a countdown timer)

*Figure 2. Role Select wireframe, dome screen. Placeholder colors and icons.*

Roles are not tied to a seat. Each card shows the role, a short description and who has locked it in. With fewer than four players, all four cards are still shown and the crew picks which ones to fill.

If two guests want the same role and can’t agree, the attendant can clear a pick from the operator tablet.

#### 4. The four roles

| **Role**      | **What you do**                                                                                                      | **Controls**                                                                                                        | **Earns**                        |
|---------------|----------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|----------------------------------|
| Pilot         | Steer the sub left and right in the trench. Dodge rocks and vents. Pass through gates.                               | Stick steers. Big button fires Boost (3 sec, 12 sec recharge).                                                      | 50 per gate (15 gates)           |
| Claw Operator | Aim the claw and grab salvage. Can only grab buried salvage after Sonar has revealed it.                             | Stick aims. Trigger grabs.                                                                                          | 100 small, 250 large, 400 buried |
| Sonar Tech    | Charge and fire a ping that reveals buried salvage and the next hazards on the dome for 8 sec. Then 14 sec recharge. | Hold trigger to charge while turning the stick to aim. Big button fires, with the trigger still held.               | 20 per item revealed             |
| Engineer      | Pick a leak and patch it by keeping the pressure needle in the green part of the gauge for 4 sec.                    | Stick picks the leak. Hold big button and move the stick to keep the needle in the green; red means it is slipping. | 30 per leak patched              |

The pair I am happiest with is Sonar and Claw. The Claw can see the buried chest only after the ping, and the Sonar can’t pick it up, so they have to talk.

##### Hull and leaks

- The hull starts at 100. Each rock strike costs 8.

- The first leak opens at 0:40, then one more every 30 seconds until 3:40, seven in all.

- Each open leak drains 0.25 hull per second until it is patched. Only the Engineer station can patch.

- At 0 the mission ends and the crew goes to results.

##### Deep Haul

At 4:00 every station drops its role and everyone pulls up one giant chest together. Everyone pulls the stick in time with a drumbeat, and the chest comes up faster when the crew is in sync. The hull is safe from here. It pays a 2,000 point crew bonus. You always get the chest if you reach this point; pulling together just makes it a bigger moment.

##### Roles nobody picks

Stations with no player are switched off for the mission. Nobody does those jobs. See open question 1.

#### 5. Out of Air

I wanted some personal danger and a reason to look after each other.

- Each guest has an air gauge that starts at 100. Jellyfish and vent blasts on your side of the sub cost 25.

- At 0 you are Out of Air. Your station locks and your panel shows a “wait for rescue” screen.

- Any teammate can rescue you: highlight your icon with the stick, then hold the big button for 6 seconds. Their own station does nothing while they do it.

- You come back with 50 air. There is no time limit. If nobody comes, you stay out until Deep Haul, when everyone is restored.

#### 6. Score and results

(picture: Wireframe of the results screen ranking the four roles by individual score, with a crown on first place)

*Figure 3. Results wireframe, dome screen. Scores are sample values.*

I’d leave the crown off. The kid in fourth is sitting next to the kid in first. Happy to draw whatever we land on.The crew score is the total of the four stations plus the Deep Haul bonus. Below it, players are ranked by what their own station earned and the top player gets the MVP crown. The thinking is that people will come back to beat their friends.

#### 7. Ranks and rewards

This is the main driver for G1. Guests who tap a Junction Card earn XP in the role they played, and each role has its own rank. A completed mission is worth 400 XP and a lost hull is worth 200.

| **Rank**     | **XP in that role** | **Completed missions** | **What you get**                                                                                            |
|--------------|---------------------|------------------------|-------------------------------------------------------------------------------------------------------------|
| 1 Deckhand   | 0                   | 0                      | Starting badge                                                                                              |
| 2 Crew       | 1,200               | 3                      | Bronze badge                                                                                                |
| 3 Specialist | 3,000               | 8                      | Station upgrade: Sonar recharge 14 to 11 sec; Claw 15% faster; Boost recharge 12 to 9 sec; patch 4 to 3 sec |
| 4 Chief      | 6,000               | 15                     | Sub paint of your choice                                                                                    |
| 5 Captain    | 10,000              | 25                     | Gold badge, name on the center leaderboard                                                                  |

Guests without a card play as Deckhand every time.

#### 8. Work estimate

The card sync is the risky line. It needs the loyalty team’s API and they’re busy until February. Everything else is ours.From Patrick, December 4. He has two engineers on this from January 4 to code freeze on February 19, which is 14 person-weeks. Art and audio fit in their own plans. Spring Tide goes live in all six centers on March 13, the first Saturday of spring break.

| **Piece**                               | **Person-weeks** |
|-----------------------------------------|------------------|
| Role Select and binding roles to seats  | 2.0              |
| Pilot steering (sub comes off the rail) | 3.0              |
| Sonar station                           | 2.0              |
| Engineer station and leaks              | 2.5              |
| Out of Air and rescue                   | 2.0              |
| Deep Haul                               | 1.5              |
| Results screen with individual ranking  | 0.5              |
| Ranks, XP and Junction Card sync        | 3.5              |
| Badge Screen                            | 1.0              |
| **Total**                               | **18.0**         |

That is 4 over. The Claw is the current station, so it has no line. Nothing is included yet for crews of two or three, because it depends on what we decide.

#### 9. Open questions

1.  **Crews of two or three.** Right now empty stations are just off. Other options: the computer runs the empty stations, or each player covers two jobs. Which way would you go?

2.  **Swapping mid-mission.** Should guests be able to trade roles partway through? I left it out to keep things simple.

3.  **Out of Air.** I like having stakes, but is this the right version of it?

4.  **MVP crown.** Denise would rather we didn’t rank people. I think some rivalry brings them back. Who’s right?

5.  **The Sonar.** It is the role I’m least sure of. Can it be fixed, or should we go to three roles and a second claw?

6.  **The 4 weeks we’re over.** What would you cut or simplify first?

#### Change log

| **Version** | **Date** | **Change**                                                                                              |
|-------------|----------|---------------------------------------------------------------------------------------------------------|
| 0.1         | Nov 6    | First pass. Three roles, no Sonar.                                                                      |
| 0.2         | Nov 16   | Added Sonar, Out of Air and Deep Haul. This is what greybox build GB7 is made from.                     |
| 0.3         | Dec 8    | Added ranks, estimate and wireframes. Larry’s greybox sessions (Nov 20 to Dec 5) are not folded in yet. |

## Crew\_Roles\_Greybox\_Playtest\_Log.xlsx

[Open the file](inputs/Crew_Roles_Greybox_Playtest_Log.xlsx) · Excel workbook, 15 KB

**Sheet: Read me**

| Crew Roles greybox playtest |   |
|---|---|
| Run by | Larry Gardner, Playtest Lead |
| Where | Webster center, spare cabinet, motion off |
| When | Nov 20 to 22 and Dec 4 to 5, 2026 |
| Build | GB7, made from spec v0.2. Roles, leaks, Out of Air, scoring and Deep Haul work as written. Grey boxes, no final art. |
| Not in the build | Role Select timer (crews took as long as they liked), Role How-To clip, ranks, Badge Screen. |
| Who | 24 walk-up crews, 79 guests. All first time on GB7. Parent or guardian sign-off on file for every minor. |
| Role select sec | From the role cards coming up to the last guest locking in. |
| Callouts | Times one guest said something to another about the game during the mission. My count, by ear. Same count on 12 full crews on v1.4 in August averaged 9. |
| Got role by | chose = picked it. left over = took what nobody else had. assigned by parent = a parent picked for them. |
| Out of air sec | Total seconds with controls locked, all times added together. |
| Fun | 1 to 5, smiley cards, asked at the cabinet door before they talked to each other. |
| Next time | “If you played again, same job or a different one?” |

**Sheet: Crews**

| Crew | Date | Time | Group | Players | Role select sec | Result | Ended at | Callouts | Station points | Deep Haul bonus | Crew score | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GB7-01 | 2026-11-20 | 16:10 | Family | 4 | 44 | Complete | 4:30 | 19 | 3300 | 2000 | 5300 | 7yo and 12yo both hit Claw at the same moment, 12yo got it. 7yo quiet for first minute. |
| GB7-02 | 2026-11-20 | 16:35 | Friends | 4 | 38 | Complete | 4:30 | 26 | 5790 | 2000 | 7790 | Very loud crew. Sonar calling 'left left LEFT' to Claw. Everyone yelling on Deep Haul. |
| GB7-03 | 2026-11-20 | 17:05 | Parent + child | 2 | 22 | Hull lost | 2:41 | 6 | 1800 | 0 | 1800 | Parent looked for a way to patch. Asked me what they did wrong. |
| GB7-04 | 2026-11-20 | 17:40 | Family | 4 | 57 | Complete | 4:30 | 18 | 4700 | 2000 | 6700 | 6yo could not read the cards, dad read all four out loud. 6yo never fired a ping without help, let go of trigger every time she reached for the button. |
| GB7-05 | 2026-11-20 | 18:15 | Friends | 3 | 31 | Complete | 4:30 | 17 | 3450 | 2000 | 5450 | No Sonar. Fine without it, did not notice the buried stuff at all. |
| GB7-06 | 2026-11-21 | 11:20 | Birthday party | 4 | 62 | Complete | 4:30 | 24 | 5550 | 2000 | 7550 | Argued over Claw, party host had to pick. Next group stood waiting. Two of them asked to go again in other seats. |
| GB7-07 | 2026-11-21 | 11:45 | Birthday party | 4 | 51 | Hull lost | 3:41 | 15 | 3150 | 0 | 3150 | 8yo on Engineer kept letting go of the button to move the stick. Patched 2 of 7 leaks. |
| GB7-08 | 2026-11-21 | 12:30 | Couple | 2 | 20 | Hull lost | 2:33 | 8 | 1950 | 0 | 1950 | Adults, good players. Still lost to leaks. |
| GB7-09 | 2026-11-21 | 13:10 | Family | 4 | 47 | Complete | 4:30 | 22 | 5490 | 2000 | 7490 | Best Sonar/Claw pairing so far. Buried chest got a cheer. |
| GB7-10 | 2026-11-21 | 14:05 | Parent + children | 3 | 36 | Hull lost | 2:47 | 9 | 3060 | 0 | 3060 | No Engineer. Mom tried pressing everything on her panel when the alarm came on. |
| GB7-11 | 2026-11-21 | 15:20 | Friends | 4 | 40 | Complete | 4:30 | 23 | 5400 | 2000 | 7400 | Sonar player out of air twice, friends did not see the icon. |
| GB7-12 | 2026-11-22 | 12:15 | Family | 4 | 49 | Complete | 4:30 | 16 | 3880 | 2000 | 5880 | Grandmother on Sonar. Put the stick down between pings and watched the kids. |
| GB7-13 | 2026-11-22 | 12:50 | Parent + child | 2 | 25 | Complete | 4:30 | 7 | 2630 | 2000 | 4630 | Only two-player crew with an Engineer so far. Dad's friend sank here yesterday, so he picked it on purpose. |
| GB7-14 | 2026-11-22 | 13:30 | Friends | 3 | 33 | Complete | 4:30 | 20 | 3080 | 2000 | 5080 | Engineer is colorblind, patched by feel. Told us afterwards. |
| GB7-15 | 2026-11-22 | 14:40 | Family | 4 | 53 | Complete | 4:30 | 19 | 5320 | 2000 | 7320 | 11yo on Sonar looked at the results screen, saw her points next to her brother's, and said 'I don't want that one again.' |
| GB7-16 | 2026-12-04 | 16:20 | Friends | 4 | 42 | Complete | 4:30 | 25 | 5310 | 2000 | 7310 | Sonar player very vocal. Claw player teased the others about the crown. |
| GB7-17 | 2026-12-04 | 16:55 | Couple | 2 | 19 | Hull lost | 2:25 | 7 | 1650 | 0 | 1650 | Left without looking at results. |
| GB7-18 | 2026-12-04 | 17:30 | Parent + children | 3 | 39 | Complete | 4:30 | 14 | 2830 | 2000 | 4830 | No Sonar. 8yo out of air near the end of the first minute, mom did not know she could help until it was over a minute. |
| GB7-19 | 2026-12-04 | 18:10 | Family | 4 | 46 | Complete | 4:30 | 21 | 5090 | 2000 | 7090 | 6yo did great on Claw with no explanation. |
| GB7-20 | 2026-12-05 | 10:40 | Birthday party | 4 | 58 | Hull lost | 3:52 | 17 | 2670 | 0 | 2670 | Two 7yo got what was left. Both out of air most of the second half. One asked if hers was broken. |
| GB7-21 | 2026-12-05 | 11:25 | Parent + child | 2 | 24 | Hull lost | 2:41 | 8 | 1800 | 0 | 1800 | Same as the other Pilot/Claw pairs. |
| GB7-22 | 2026-12-05 | 12:40 | Friends | 3 | 34 | Hull lost | 2:54 | 12 | 3080 | 0 | 3080 | No Engineer, nobody wanted it. 'Fixing sounds like chores.' |
| GB7-23 | 2026-12-05 | 13:30 | Siblings | 2 | 27 | Hull lost | 3:48 | 9 | 2070 | 0 | 2070 | Had an Engineer, 11yo out of air twice and no one was free to rescue him. |
| GB7-24 | 2026-12-05 | 14:20 | Mixed (3 + 1 single rider) | 4 | 35 | Complete | 4:30 | 18 | 5600 | 2000 | 7600 | Strangers. Deep Haul got them talking. |

**Sheet: Guests**

| Crew | Seat | Age | Role | Got role by | Times out of air | Out of air sec | Station points | Fun (1-5) | Next time | Comment |
|---|---|---|---|---|---|---|---|---|---|---|
| GB7-01 | 1 | 9 | Pilot | chose | 2 | 72 | 600 | 4 | Same | i drove the WHOLE time |
| GB7-01 | 2 | 41 | Engineer | left over | 1 | 12 | 150 | 4 | Different | Busy in a good way once I got the needle thing. |
| GB7-01 | 3 | 7 | Sonar | left over | 1 | 31 | 100 | 3 | Different | i wanted the claw |
| GB7-01 | 4 | 12 | Claw | chose | 0 | 0 | 2450 | 4 | Same |   |
| GB7-02 | 1 | 14 | Claw | chose | 0 | 0 | 4800 | 5 | Different | the big pull at the end was sick |
| GB7-02 | 2 | 14 | Pilot | chose | 0 | 0 | 500 | 4 | Different |   |
| GB7-02 | 3 | 15 | Engineer | chose | 0 | 0 | 210 | 4 | Different | do the end part more |
| GB7-02 | 4 | 14 | Sonar | left over | 0 | 0 | 280 | 3 | Different | waiting for it to recharge is boring |
| GB7-03 | 1 | 8 | Claw | chose | 1 | 40 | 1450 | 5 | Not sure | why did we sink |
| GB7-03 | 2 | 39 | Pilot | chose | 0 | 0 | 350 | 3 | Different | We had leaks and no way to fix them? |
| GB7-04 | 1 | 10 | Claw | chose | 1 | 20 | 3900 | 5 | Same | i got 14 treasures |
| GB7-04 | 2 | 44 | Pilot | assigned by parent | 0 | 0 | 500 | 5 | Different |   |
| GB7-04 | 3 | 6 | Sonar | assigned by parent | 1 | 45 | 120 | 4 | Different |   |
| GB7-04 | 4 | 12 | Engineer | chose | 0 | 0 | 180 | 4 | Different | fixing is cool but my hand hurt |
| GB7-05 | 1 | 17 | Pilot | chose | 0 | 0 | 550 | 4 | Different |   |
| GB7-05 | 2 | 17 | Claw | chose | 1 | 11 | 2750 | 4 | Same |   |
| GB7-05 | 3 | 16 | Engineer | left over | 0 | 0 | 150 | 3 | Different | want to try driving |
| GB7-06 | 1 | 9 | Claw | chose | 2 | 68 | 4500 | 4 | Different | best part was the giant chest at the end |
| GB7-06 | 2 | 9 | Pilot | chose | 2 | 69 | 600 | 4 | Different |   |
| GB7-06 | 3 | 10 | Engineer | left over | 1 | 18 | 210 | 4 | Different |   |
| GB7-06 | 4 | 9 | Sonar | left over | 2 | 67 | 240 | 3 | Different | its just waiting |
| GB7-07 | 1 | 8 | Engineer | left over | 1 | 39 | 60 | 4 | Different | i dont get the needle |
| GB7-07 | 2 | 9 | Claw | chose | 1 | 30 | 2400 | 4 | Same |   |
| GB7-07 | 3 | 8 | Pilot | chose | 1 | 29 | 450 | 4 | Same | driving!! |
| GB7-07 | 4 | 10 | Sonar | chose | 1 | 29 | 240 | 2 | Different |   |
| GB7-08 | 1 | 27 | Pilot | chose | 0 | 0 | 400 | 3 | Different | Thought we were doing well, then it just ended. |
| GB7-08 | 2 | 26 | Claw | chose | 0 | 0 | 1550 | 5 | Same |   |
| GB7-09 | 1 | 13 | Sonar | chose | 0 | 0 | 260 | 3 | Different | I liked telling my brother where to grab. Wish I had more to do |
| GB7-09 | 2 | 11 | Claw | chose | 1 | 29 | 4550 | 5 | Same | when she found the gold one and i grabbed it |
| GB7-09 | 3 | 45 | Engineer | left over | 0 | 0 | 180 | 4 | Same |   |
| GB7-09 | 4 | 43 | Pilot | left over | 1 | 16 | 500 | 5 | Different | First game here we all actually talked in. |
| GB7-10 | 1 | 36 | Pilot | assigned by parent | 0 | 0 | 400 | 4 | Not sure |   |
| GB7-10 | 2 | 7 | Claw | chose | 1 | 40 | 2500 | 4 | Same | more claw |
| GB7-10 | 3 | 9 | Sonar | left over | 1 | 40 | 160 | 3 | Different |   |
| GB7-11 | 1 | 12 | Pilot | chose | 1 | 16 | 600 | 3 | Different |   |
| GB7-11 | 2 | 12 | Claw | chose | 0 | 0 | 4400 | 4 | Different | pulling the rope all together |
| GB7-11 | 3 | 13 | Engineer | chose | 0 | 0 | 180 | 4 | Same | saved us like 5 times |
| GB7-11 | 4 | 12 | Sonar | left over | 2 | 49 | 220 | 3 | Different | my guy ran out of air and i just sat there |
| GB7-12 | 1 | 8 | Claw | chose | 2 | 58 | 3050 | 4 | Same |   |
| GB7-12 | 2 | 10 | Pilot | chose | 1 | 29 | 500 | 4 | Different | i want claw next |
| GB7-12 | 3 | 70 | Sonar | left over | 1 | 11 | 120 | 3 | Not sure | I wasn't sure when it was my turn. |
| GB7-12 | 4 | 42 | Engineer | left over | 1 | 16 | 210 | 3 | Different |   |
| GB7-13 | 1 | 38 | Engineer | chose | 0 | 0 | 180 | 4 | Different | Hard work for two but we made it. |
| GB7-13 | 2 | 9 | Claw | chose | 2 | 64 | 2450 | 4 | Same | we WON |
| GB7-14 | 1 | 16 | Claw | chose | 0 | 0 | 2300 | 4 | Different |   |
| GB7-14 | 2 | 15 | Engineer | left over | 0 | 0 | 180 | 3 | Different | green and red look the same to me |
| GB7-14 | 3 | 16 | Pilot | chose | 0 | 0 | 600 | 4 | Same |   |
| GB7-15 | 1 | 7 | Pilot | chose | 2 | 76 | 400 | 4 | Same | i crashed a lot haha |
| GB7-15 | 2 | 11 | Sonar | left over | 0 | 0 | 260 | 3 | Different | I had nothing to do most of it |
| GB7-15 | 3 | 13 | Claw | chose | 1 | 21 | 4450 | 5 | Different |   |
| GB7-15 | 4 | 40 | Engineer | assigned by parent | 0 | 0 | 210 | 4 | Different |   |
| GB7-16 | 1 | 15 | Engineer | chose | 0 | 0 | 180 | 5 | Different |   |
| GB7-16 | 2 | 15 | Claw | chose | 0 | 0 | 4350 | 5 | Same | mvp baby |
| GB7-16 | 3 | 14 | Sonar | chose | 0 | 0 | 280 | 4 | Same | calling out the buried ones is fun when they listen |
| GB7-16 | 4 | 15 | Pilot | left over | 0 | 0 | 500 | 4 | Different | the end pull |
| GB7-17 | 1 | 31 | Pilot | chose | 1 | 13 | 350 | 4 | Not sure |   |
| GB7-17 | 2 | 33 | Claw | chose | 0 | 0 | 1300 | 4 | Different | Is it meant for four people? |
| GB7-18 | 1 | 8 | Pilot | chose | 1 | 68 | 450 | 4 | Same |   |
| GB7-18 | 2 | 35 | Engineer | left over | 1 | 18 | 180 | 3 | Different | The kids had a blast. |

… (20 more rows in the original file)

## Deepwater\_Salvage\_Design\_Guide\_r4.pdf

[Open the file](inputs/Deepwater_Salvage_Design_Guide_r4.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Deepwater Salvage Design Guide, rev 4. Internal.
Page 1
Deepwater Salvage Design Guide
Revision 4, July 2026. Owner: Beatriz Tran, Design Director. Tidewater Junction Entertainment, Games
Studio, Houston.
This is the short version of what the game is and what it has to live with. Use it when you are writing or
reviewing anything that goes into the cabinet.
The game in one paragraph
A crew of two to four climbs into a salvage sub, pulls down the lap bars and has four and a half minutes
to bring up as much treasure as they can. It sits on the main floor of a family entertainment center
between the bowling lanes and the laser tag door. It is loud, there is usually a line, and most of the
people in the seats have never played it before.
Who is in the seats
•
The typical crew is a parent with kids, or a party of 8 to 11 year olds. Minimum age is 6.
•
Skill levels in one sub are far apart. A six year old sits next to a teenager who games every day.
•
Most guests play once on a visit. Design for the first mission, then for the fifth.
Pillars
1. One crew, one score. We win or sink together. Nobody climbs out of the sub as the loser of their
own family.
2. Useful in ten seconds. A first-timer should be doing something that helps within ten seconds of
taking the controls.
3. Busy hands. Everyone has something to do, all the time. Watching a sibling play is what the line is
for.
4. A loud crew is a happy crew. The best moments are the ones that make people shout to each
other. Build those first.
The cabinet
Part
What it is
Seats
Four, two by two, with shared lap bars. Guests stay seated with bars down from launch to
unload. Every seat can see the dome but not the other station panels.
Dome screen
Shared front projection. All guests see the same image.
Station panel
One 10 inch screen per seat. Not a touchscreen.
Controls
Per seat: one stick, one trigger on the stick, one big lit button next to it. Same at every seat.
Sound
Dome speakers plus a speaker in each headrest. On a busy Saturday, assume guests
miss half of what is said.
Card reader
Junction Card tap at each seat. Optional. Guests can play without one.

--- page 2 of 2 ---
Deepwater Salvage Design Guide, rev 4. Internal.
Page 2
Time budget
Centers plan staffing and wait times on ten launches an hour, so a full cycle has to fit in six minutes.
Step
Time
Board, card tap, lap bars, safety line
0:50
Mission
4:30
Results and unload
0:40
Full cycle
6:00
House rules
•
One action at a time. Stick to move, one button or the trigger to act. Never ask a guest to hold one
control while working another.
•
Show it, don’t write it. No more than eight words on any in-cabinet screen, not counting numbers.
It has to work for a guest who can’t read yet.
•
Never color alone. Pair color with shape, position or motion.
•
No dead controls. If something knocks a guest out of play, they are back in within five seconds,
with or without help.
•
Two is a crew. Every mission can be finished by two, three or four guests.
•
Let them win. About four in five first-time crews should finish the mission.
•
One attendant. They are checking lap bars and watching the line. The game should not need them
for anything else.
Changes in this revision
Rev
Date
Change
4
July 2026
Crew size rule now says two, three or four (was “best with four”). Time budget
updated after the Beaumont install.
3
March 2026
Added “Never color alone”.
2
November 2025
Cabinet table updated for production hardware.
```

## Deepwater\_v1.4\_Live\_Numbers\_Fall\_2026.xlsx

[Open the file](inputs/Deepwater_v1.4_Live_Numbers_Fall_2026.xlsx) · Excel workbook, 11 KB

**Sheet: Crew size**

| Deepwater Salvage v1.4, live centers, Aug 31 to Nov 29, 2026 (13 weeks) |   |   |   |   |
|---|---|---|---|---|
| Center | 2 players | 3 players | 4 players | Missions |
| Webster | 1702 | 1418 | 2951 | 6071 |
| Pasadena | 1511 | 1290 | 2388 | 5189 |
| Katy | 1625 | 1574 | 3466 | 6665 |
| Beaumont | 1204 | 1003 | 1719 | 3926 |
| Baton Rouge | 1377 | 1216 | 2540 | 5133 |
| Corpus Christi | 1298 | 1180 | 2236 | 4714 |
| All centers | 8717 | 7681 | 15300 | 31698 |
| Share | 0.275 | 0.2423 | 0.4827 | 1 |

**Sheet: Cycle time**

| Average seconds per step, from cabinet logs |   |   |   |   |   |
|---|---|---|---|---|---|
| Center | Boarding and lap bars | Mission | Results and unload | Full cycle (sec) | Launches per hour at full line |
| Webster | 51 | 270 | 38 | 359 | 10.0279 |
| Pasadena | 49 | 270 | 41 | 360 | 10 |
| Katy | 47 | 270 | 39 | 356 | 10.1124 |
| Beaumont | 54 | 270 | 42 | 366 | 9.8361 |
| Baton Rouge | 50 | 270 | 40 | 360 | 10 |
| Corpus Christi | 50 | 270 | 40 | 360 | 10 |

**Sheet: Repeat play**

| Missions per Junction Card in the 13 weeks (guests who tapped a card) |   |   |
|---|---|---|
| Missions on the card | Cards | Share of cards |
| 1 | 20306 | 0.71 |
| 2 | 5148 | 0.18 |
| 3 | 1716 | 0.06 |
| 4 | 601 | 0.021 |
| 5 | 286 | 0.01 |
| 6 | 171 | 0.006 |
| 7 | 86 | 0.003 |
| 8 to 14 | 229 | 0.008 |
| 15 or more | 57 | 0.002 |
| Total | 28600 | 1 |
| About 44% of guest plays had a card tap. The rest are not counted here. |   |   |

**Sheet: Exit survey**

| Tablet survey at the exit, v1.4, 1,204 responses |   |   |
|---|---|---|
| Question | Answer | Count or score |
| How fun was it? (1 to 5) | Average | 4.1 |
| What would stop you playing again? | Same every time | 409 |
|   | Price | 301 |
|   | Wait in line | 265 |
|   | Nothing, I will play again | 168 |
|   | Too hard or confusing | 61 |
