# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Crew\_Roles\_Feature\_Spec\_v0.3\_review\_comments.docx

[Open the file](output/Crew_Roles_Feature_Spec_v0.3_review_comments.docx) · Word document, 312 KB

Feature spec for Deepwater Salvage v1.6, “Spring Tide” update

| **Author**                   | **Version** | **Date**         | **Status**                                         |
|------------------------------|-------------|------------------|----------------------------------------------------|
| Dylan Spencer, Game Designer | 0.3 (draft) | December 8, 2026 | For design review before the Dec 17 feature review |

#### 1. What this is

Today all four seats in Deepwater Salvage do the same thing. The sub runs on a rail, everyone has an identical claw, and everyone grabs. It is a good four and a half minutes, but guests who come back get the same four and a half minutes again. In the exit survey “same every time” is the top reason people give for not replaying.

Crew Roles gives each seat its own job. One person drives, one runs the claw, one runs sonar, one keeps the hull together. You need each other to finish, and Keep. This is the strongest idea in the spec and Larry’s log backs it up: asked what they’d do next time, 53 of 79 guests said a different job. That answers “same every time” directly.next time you can try a different job.

##### Goals

- **G1. Bring people back.** Move the share of cards that play a second mission within 13 weeks Your 29% is right (8,294 of 28,600 cards). Two cautions. Only about 44% of plays tap a card, so this tracks less than half our guests. And the 29% comes from fall, while your 13 weeks start at spring break, so compare with last spring too if we have those numbers.from 29% to 40%.

- **G2. Everyone has a job that matters.** A guest should be able to say what they did for the crew.

- **G3. Get crews talking.** Roles should need information that another seat has.

- **G4. No extra work for attendants.** One attendant still runs the attraction.

##### Not in this feature

No new trenches, no new cabinet hardware, no change to the 4:30 mission length or the price.

#### 2. Guest flow

(picture: Flowchart of one mission from boarding to the next crew boarding, with new steps in green)

*Figure 1. One mission, door to door. Times are targets.* Must change (item 2 in my note). Added up, this is 7:05 against a 6:00 budget: 0:30 Role Select, 0:20 How-To and 0:15 badges on top of a cycle that already uses all six minutes. Centers would go from ten launches an hour to about eight and a half. Everything new has to fit inside boarding, the mission or results.*Steps run one after another**.*

- **Role Select.** Starts once all lap bars are locked. First to press gets the role. Must change (item 2). The timer isn’t in GB7, so Larry timed crews without one. All 13 full crews took longer than 30 seconds (35 to 62, average 48). With this timer the game would be choosing for somebody in most crews, probably the youngest. See my idea in section 3.When the timer runs out, anyone without a role is given one of the roles left.

- **Role How-To.** A Suggestion (item 2). Teach it in the mission instead. The first leak isn’t until 0:40, so play a looping picture of each job’s move on its panel while guests try it for real. No added time, and it meets “useful in ten seconds”, which a 20 second clip can’t.20 second animated clip on each station panel showing that role’s controls.

- **Mission.** Same trench, same 4:30. Deep Haul replaces the last 30 seconds.

- **Badge Screen.** Each player sees their XP, rank and badge on the station panel Must change (item 2). Figure 1 puts this after unload, so the guests it’s for have already left their seats. I’d cut it for v1.6 along with the ranks.after the results.

#### 3. Role Select screen

(picture: Wireframe with four role cards, each with an icon, name, description and lock-in state, and a countdown timer)

*Figure 2.* Must change (item 2), if we keep this screen. It has over 100 words and the house limit is eight. In GB7-04 a six-year-old couldn’t read the cards and Dad read all four aloud. Use a big icon and a short looping picture of the job.*Role Select wireframe**, dome screen. Placeholder colors and icons.*

Suggestion (item 2). Try the opposite: make the seat the job. Each panel shows its job’s icon as guests climb in, and they choose by choosing a seat, inside the 0:50 we already spend boarding. Put Sonar beside the Claw. If the Claw seat is empty when the bars lock, another guest’s panel becomes the Claw. Ask Patrick how the cabinet can tell which seats are filled. Larry could tape icons to the seats at Webster and time boarding before you commit.Roles are not tied to a seat. Each card shows the role, a short description and who has locked it in. With fewer than four players, all four cards are still shown and the crew picks which ones to fill.

If two guests want the same role and can’t agree, Must change (item 2). This makes the attendant a referee, which breaks G4 and our one-attendant rule. In GB7-06 the crew argued over the Claw and the party host had to settle it while the next group waited. If the seat is the job, this goes away.the attendant can clear a pick from the operator tablet.

#### 4. The four roles

| **Role**      | **What you do**                                                                                                                                                                                                                                                                                                                                                                                                       | **Controls**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | **Earns**                        |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| Pilot         | Steer the sub left and right in the trench. Dodge rocks and vents. Pass through gates.                                                                                                                                                                                                                                                                                                                                | Stick steers. Big button fires Boost (3 sec, 12 sec recharge).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 50 per gate (15 gates)           |
| Claw Operator | Keep as is. Stick to aim, trigger to grab, one action at a time. A six-year-old in GB7-19 “did great on Claw with no explanation”. Hold the other three jobs to this standard.Aim the claw and grab salvage. Can only grab buried salvage after Sonar has revealed it.                                                                                                                                                | Stick aims. Trigger grabs.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 100 small, 250 large, 400 buried |
| Sonar Tech    | Charge and fire a ping that reveals buried salvage and the next hazards on the dome for 8 sec. Must change (item 5). After each ping there’s nothing to do until it recharges. Sonar averaged 3.0 for fun, lowest of the four. “I mostly watched a bar fill up.” Keep the stick sweeping the whole time and cut the recharge to about 4 seconds. That number is my guess, so tune it with Larry.Then 14 sec recharge. | Hold trigger to charge while turning the stick to aim. Big button fires, Must change (item 5). This is trigger, stick and button all at once, and our rule is one action at a time. The six-year-old in GB7-04 let go of the trigger every time she reached for the button. Suggest: stick sweeps, trigger pings, no charging, no big button.with the trigger still held.                                                                                                                                                                                                                                                                   | 20 per item revealed             |
| Engineer      | Pick a leak and patch it by keeping the pressure needle in the green part of the gauge for 4 sec.                                                                                                                                                                                                                                                                                                                     | Stick picks the leak. Must change (item 6). Same rule as the Sonar: no holding one control while working another. The 8-year-old in GB7-07 kept letting go and patched 2 of 7 leaks. Suggest: stick picks the leak, tap the button to start, then the stick alone holds the needle. Larry ran with motion off, so this will be harder in a live cabinet.Hold big button and move the stick to keep the needle in the Must change (item 6). Never color alone. The Engineer in GB7-14 told us “green and red look the same to me”. Put two thick marks on the gauge and make the needle shake when it slips.green; red means it is slipping. | 30 per leak patched              |

The pair I am happiest with is Sonar and Claw. The Claw can see the buried chest only after the ping, and the Sonar can’t pick it up, Must change (item 5), but keep the idea. I love this pair, and it works when it clicks: “left left LEFT” in GB7-02. But the ping shows on the dome, where everyone can see it, so the Claw doesn’t need to be told. Show finds only on Sonar’s own panel, since other seats can’t see it. Then the Sonar has to call it out. Add a soft glow on the left or right of the dome, because on a loud Saturday half the calls get missed.so they have to talk.

##### Hull and leaks

- The hull starts at 100. Each rock strike costs 8.

- The first leak opens at 0:40, then Suggestion (item 6). Seven leaks at 4 seconds each is only 28 seconds of patching in the whole mission if it all goes well. Consider a leak every 15 seconds at half the drain. The hull math stays about the same and the Engineer’s hands stay busy.one more every 30 seconds until 3:40, seven in all.

- Each open leak drains 0.25 hull per second until it is patched. Must change (item 1). This one line decides the mission for small crews. With nobody patching, the hull reaches 0 at 3:00 even if the Pilot never hits a rock. All six of Larry’s crews without an Engineer sank, between 2:25 and 2:54. See my comment under “Roles nobody picks”.Only the Engineer station can patch.

- At 0 the mission ends and the crew goes to results.

##### Deep Haul

At 4:00 every station drops its role and Keep, and protect it from cuts. Seven guests named this as their moment, and it got a crew with a single rider talking. One small thing: show the beat on the dome as well as playing it, because on a busy Saturday guests miss about half of what they hear.everyone pulls up one giant chest together. Everyone pulls the stick in time with a drumbeat, and the chest comes up faster when the crew is in sync. The hull is safe from here. It pays a 2,000 point crew bonus. You always get the chest if you reach this point; pulling together just makes it a bigger moment.

##### Roles nobody picks

Stations with no player are switched off for the mission. Must change (item 1). This is my biggest concern. 52% of fall missions had two or three players. Use simple fixed rules, no computer players. No Pilot: the sub goes back on today’s rail. No Engineer: each leak seals itself after 15 seconds, which costs about 26 hull in all and leaves room for nine rock hits. No Sonar: a slow automatic ping on the dome. The Claw always goes to a guest.Nobody does those jobs. See open question 1.

#### 5. Out of Air

I wanted some personal danger and a reason to look after each other.

- Each guest has an air gauge that starts at 100. Jellyfish and vent blasts Think about this one (item 3): who can avoid a hit? The Pilot steers, but whoever is sitting on that side pays. A seven-year-old on Sonar can’t dodge a jellyfish. One more reason to keep the penalty short.on your side of the sub cost 25.

- At 0 you are Out of Air. Your station locks and your panel shows a “wait for rescue” screen.

- Any teammate can rescue you: highlight your icon with the stick, then Must change (item 3). The guide says back in play within five seconds, with or without help. The hold alone takes six, after somebody notices, and it stops a second station. With two players there may be nobody free (GB7-23).hold the big button for 6 seconds. Their own station does nothing while they do it.

- You come back with 50 air. Must change (item 3). 26 of the 27 guests aged 10 or under ran out of air, and those 26 spent 51 seconds locked out on average. One asked if hers was broken. Suggest: the panel fogs over, then clears by itself in 4 seconds, or sooner if the guest shakes the stick. Leave teammate rescue out of v1.6.There is no time limit. If nobody comes, you stay out until Deep Haul, when everyone is restored.

#### 6. Score and results

(picture: Wireframe of the results screen ranking the four roles by individual score, with a crown on first place)

*Figure 3. Results wireframe, dome screen. Scores are sample values.*

I’d leave the crown off. The kid in fourth is sitting next to the kid in first. Happy to draw whatever we land on.The crew score is the total of the four stations plus the Deep Haul bonus. Below it, Must change (item 7). I’m with Denise. The Claw was top scorer in all 24 crews, and the best score from any other seat was 600, so the crown goes to a seat, not to the best player. Suggest one crew score against today’s best crew. Under it, show what each job did with an icon and a count, such as 7 leaks or 14 finds.players are ranked by what their own station earned and the top player gets the MVP crown. The thinking is that people will come back to beat their friends.

#### 7. Ranks and rewards

This is the Must change (item 4). G1 is about a second mission, but the first new badge needs three in one job. Only 11% of cards played three or more missions in any seat, and 1% played eight or more. A rank per job also rewards staying in one seat, when trying a new one is your hook. Cut it from v1.6. Later, try one stamp per job, so a second visit always earns something.main driver for G1. Guests who tap a Junction Card earn XP in the role they played, and each role has its own rank. A completed mission is worth 400 XP and a lost hull is worth 200.

| **Rank**     | **XP in that role** | **Completed missions** | **What you get**                                                                                                                                                                                                                                                                                                                                        |
|--------------|---------------------|------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 Deckhand   | 0                   | 0                      | Starting badge                                                                                                                                                                                                                                                                                                                                          |
| 2 Crew       | 1,200               | 3                      | Bronze badge                                                                                                                                                                                                                                                                                                                                            |
| 3 Specialist | 3,000               | 8                      | Another reason to wait on ranks (item 4): this gives regulars a better station than the first-timer beside them, and guests with no card (about 56% of plays) never get it. If 11 seconds is a better recharge than 14, give it to everyone.Station upgrade: Sonar recharge 14 to 11 sec; Claw 15% faster; Boost recharge 12 to 9 sec; patch 4 to 3 sec |
| 4 Chief      | 6,000               | 15                     | Sub paint of your choice                                                                                                                                                                                                                                                                                                                                |
| 5 Captain    | 10,000              | 25                     | Gold badge, name on the center leaderboard                                                                                                                                                                                                                                                                                                              |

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

Suggestion (item 4). Ranks and sync (3.5) plus the Badge Screen (1.0) come to 4.5, which gets you to 13.5 of 14. Patrick’s note is a second reason: the loyalty team is busy until February and code freeze is February 19. Small crews still need a line. I think a smaller Role Select and no rescue could cover it, but that’s a guess. Please ask Patrick to price both before Thursday.That is 4 over. The Claw is the current station, so it has no line. Nothing is included yet for crews of two or three, because it depends on what we decide.

#### 9. Good questions, and you picked the right ones. All six are answered in my note.Open questions

1.  **Crews of two or three.** Right now empty stations are just off. Other options: the computer runs the empty stations, or each player covers two jobs. Which way would you go?

2.  **Swapping mid-mission.** Should guests be able to trade roles partway through? I left it out to keep things simple.

3.  **Out of Air.** I like having stakes, but is this the right version of it?

4.  **MVP crown.** Denise would rather we didn’t rank people. I think some rivalry brings them back. Who’s right?

5.  **The Sonar.** It is the role I’m least sure of. Can it be fixed, or should we go to three roles and a second claw?

6.  **The 4 weeks we’re over.** What would you cut or simplify first?

#### Change log

| **Version** | **Date** | **Change**                                                                                                                                                                                                                                                                                                       |
|-------------|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0.1         | Nov 6    | First pass. Three roles, no Sonar.                                                                                                                                                                                                                                                                               |
| 0.2         | Nov 16   | Added Sonar, Out of Air and Deep Haul. This is what greybox build GB7 is made from.                                                                                                                                                                                                                              |
| 0.3         | Dec 8    | Added ranks, estimate and wireframes. Larry’s greybox sessions (Nov 20 to Dec 5) are Please fold these in for 0.4. Lawrence is likely to ask about completion by crew size: 11 of 13 full crews finished, 3 of 5 threes, 1 of 6 pairs. It’s 24 crews, so treat it as a strong hint, not proof.not folded in yet. |

## Crew\_Roles\_Feedback\_Note\_to\_Dylan.docx

[Open the file](output/Crew_Roles_Feedback_Note_to_Dylan.docx) · Word document, 39 KB

**To:** Dylan Spencer **From:** Angela Scott **Cc:** Beatriz Tran **Date:** December 11, 2026

Hi Dylan,

**Go, with changes.** Four jobs in one sub is the right answer to “same every time”, and it already works with a full crew. Before we build it, it has to work for two or three players, fit the six-minute cycle and keep kids in play. Ranks should wait for a later update. Larry’s log covers 24 greybox crews, and I’ve used it throughout. That’s a small sample, but most of what it shows also follows from the rules on paper.

#### What’s working

- **A new job is a reason to come back.** 53 of Larry’s 79 guests said they’d want a different job next time.

- **Crews talk.** Full crews averaged 20 callouts a mission. On v1.4 in August it was 9.

- **Deep Haul is the best moment in the game.** Seven guests named it in their comments, and it got a crew with a stranger aboard talking. Please don’t let it get cut.

- **Full crews win about as often as we want.** 11 of 13 finished, and our target is four in five.

- **You knew where the weak spots were.** You flagged small crews, Out of Air and the Sonar yourself.

#### What has to change before we build it

Most important first. The numbers match my comments in your spec.

1.  **Small crews mostly sink.** 52% of fall missions had two or three players. With no Engineer, leaks alone sink the sub by 3:00, even if the Pilot never hits a rock. All six of Larry’s crews without one sank, and only one of his six pairs finished.

> **Instead:** cover empty stations with simple fixed rules. No Pilot: the sub goes back on the rail. No Engineer: each leak seals itself after 15 seconds, which costs about 26 of the 100 hull over a mission. No Sonar: a slow automatic ping. The Claw always goes to a guest.

2.  **The new screens add 65 seconds.** The cycle becomes 7:05 against a budget of 6:00, so centers drop from ten launches an hour to about eight and a half. Picking is slow too: with no timer running, all 13 full crews took longer than your 30 seconds.

> **Instead:** make the seat the job. Each panel shows its job’s icon, and guests choose as they climb in. Teach the controls in the first 40 seconds of the mission, before the first leak. Drop the Badge Screen. This also ends the attendant’s referee job and the 100-word cards. It’s untested, so ask Larry to try it with icons taped to the seats.

3.  **Out of Air locks out the youngest.** 26 of the 27 guests aged 10 or under ran out, and those 26 lost 51 seconds each on average. Our rule is back in play within five seconds, and your rescue hold alone takes six.

> **Instead:** the panel fogs over and clears by itself in 4 seconds, or sooner if you shake the stick. Leave rescue out for now. Sonar calls and Deep Haul already give crews a way to look after each other.

4.  **Ranks pay off too late for G1, and they don’t fit the schedule.** G1 is about a second mission, but the first new badge takes three in one job. Only 11% of cards played three or more missions in any seat, and 1% played the eight it takes to earn an upgrade. Ranks also reward staying in one job. The card sync needs a team that’s busy until February, and code freeze is February 19.

> **Instead:** take ranks out of v1.6 and let the jobs bring people back. At the end, show each guest the icon of another job to try. When ranks return, give one stamp per job, so a second visit always earns something.

5.  **The Sonar mostly waits.** It scored 3.0 for fun, the lowest of the four, and 10 of its 15 players got it as the leftover. It takes three controls at once, then has a 14 second recharge. And because the ping shows on the shared dome, the Claw doesn’t need to be told anything.

> **Instead:** stick sweeps all the time, trigger pings, recharge is about 4 seconds. Show finds only on the Sonar’s panel, so they have to call them out, with a soft glow on that side of the dome in case nobody hears.

6.  **The Engineer is too hard for small hands.** You have to hold a button while working the stick. The only two Engineers under 10 patched 2 and 3 of the 7 leaks, and both crews sank. The gauge also relies on red and green, which one player couldn’t tell apart.

> **Instead:** tap to start, then use the stick alone. Mark the safe zone with two thick lines and shake the needle when it slips. Try smaller leaks twice as often, because seven patches is only 28 seconds of work.

7.  **The crown always goes to the Claw.** It had the top score in all 24 crews. No other seat ever passed 600 points.

> **Instead:** show one crew score, with what each job did under it. More in question 4 below.

#### Your six open questions

1.  **Crews of two or three.** The computer, but only as the simple rules in item 1. I wouldn’t give each player two jobs. That’s twice as much for a six-year-old to learn, on one stick.

2.  **Swapping mid-mission.** No. You were right to leave it out. It costs play time, and the job you didn’t get is your reason to come back.

3.  **Out of Air.** Stakes are good, but this isn’t the right version. Keep the danger and lose the lockout, as in item 3.

4.  **MVP crown.** Denise is right. Our first pillar is one crew, one score. An 11-year-old saw her Sonar points next to her brother’s and said, “I don’t want that one again.” You’re right that rivalry is fun (one teenager’s whole comment was “mvp baby”), so point it at other crews: “beat today’s best crew”.

5.  **The Sonar.** Fix it, and keep four roles for now. Test the new version in greybox before anyone builds it, and put it last in the build order. If it can’t reach the Engineer’s 3.7 for fun, go to three roles and a second claw. The claw already exists, so that’s a cheap fallback.

6.  **The 4 weeks.** Cut ranks and card sync (3.5) and the Badge Screen (1.0). That takes you from 18.0 to 13.5 against 14. Small crews still have no estimate. I think a smaller Role Select and no rescue would pay for them, but that’s my guess, so Patrick needs to price it. If you’re still over, use the Sonar fallback from question 5.

#### Before Thursday

With two days, do items 1 to 4 first: rewrite the guest flow, the small-crew rules and Out of Air, and take ranks out. Get new numbers from Patrick early, because the plan depends on them. For the Sonar and Engineer, a short description marked “to be tested” is enough, along with what Larry can test and when.

This is a strong first spec, and most of these fixes make it smaller. I’m happy to go through any of it with you.

Angela
