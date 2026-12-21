# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Pickpole\_2.3\_rc2\_Test\_Note.docx

[Open the file](output/Pickpole_2.3_rc2_Test_Note.docx) · Word document, 39 KB

**To:** Selam Hunter, Deepa Payne **From:** Yasmin Guerrero **Date:** January 23, 2026

**Pickpole 2.3.0-rc2: what to run first, what I left out, what I decided**

The wish list adds up to 87 hours. You have 35.5 before rc3, and only 26.5 of those count, because rc3 is built from what Deepa has by Wednesday night. The spec uses 21.6 of the 26.5 and leaves 4.9 spare for repeats. Thursday morning holds 3.1 hours of things that can wait for a patch, so if Wednesday goes well you can have most of that morning back.

##### Deepa: three things I expect to fail. Please start now.

1.  **Late finishes lose the streak.** The reset job runs at 5:00 and takes the Snow Day or the streak from anyone who hasn't finished. The spec gives them until 5:30. Please have the job leave any account with a Drive open until it finishes or 5:30 comes, whichever is first. Ravi's announcement promises this, and it goes out February 17.

2.  **From March 8 the reset is an hour late.** The job is set to 10:00 UTC. That's 5 a.m. in Fort Kent until the clocks change, then it's 6 a.m. for the last two weeks and for the close on March 22. Please tie it to Fort Kent time. The same file goes to live.

3.  **The Ice-Out break (ICE-07) isn't safe.** It flashes the full screen white six times in 0.9 seconds. The accepted limit for photosensitive seizures is three in any one second. Reduced Motion only stops the shake. I'm changing it to 10 frames on and 20 off: two flashes a second, three seconds in all. Marvin keeps his six cracks. Linh will need to stretch the sound to match. I want it in rc3, and 2.3 shouldn't ship without it.

##### Selam: before Tuesday

- **Please don't put rc2 on the devices.** Each one needs 2.2.4 and a real saved game first, or we can't test old saves.

- **Please ask the three of them, privately, whether flashing lights bother them.** ICE-07 also turns up in whole games. Dakota films it once with the screen turned away, and everyone else looks away.

- **The staging clock can't go back,** and you moved it on Monday. Deepa, could you wipe staging Tuesday morning? If not, there's time for it in the plan.

##### What to run first

- **Tuesday:** 2.2 saves and installs on all five. Film ICE-07. Sleep checks on the Deck, Pixel and ThinkPad. Boards 1 to 22. The crate simulator. Late finishes.

- **Wednesday:** our own boards and the rest of Deepa's, before Guadalupe leaves at noon. Sleep checks on the iPad and Tab. Crates on real accounts. The Daily Drive by hand, then March 8 and the last day. Effects. Three whole games.

- **Thursday morning:** two whole games, effects on the iPad, a 2.2 season played to the end, the ladder's closing date. Then wipe staging for rc3.

Melissa is the only one who moves the server clock, because every move signs everyone out. If Tuesday runs long, leave the late finishes (DRV-05 to DRV-18) for Wednesday. They need an unbroken hour, and she has the spare time then.

##### Crates: yes, I want something different

When the game is right, you'll see about 5 Heirlooms in 100, not 3. Three in 100 is the chance on any one crate; the guaranteed 30th crate adds the rest. Your 300 would turn up about 14, and anything from 10 to 19 would be normal. A game wrongly set to 2% or 4% would usually land in there too. Deepa's simulator opens a million in a minute, so we run that twice, then check the guarantee, refunds and closing mid-crate on real accounts.

##### What I cut, and what I added

| **Asked for**                     | **Doing**                                                | **Why**                                                                                                                         |
|-----------------------------------|----------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| 36 boards on all 5 devices        | Once, on the iPad                                        | The rules engine is the same file on all five.                                                                                  |
| All 220 crews of three            | 12 boards of our own, plus 5 the console should refuse   | The 36 already pair every two cards that can go together, but none goes over the new limit of 2. Ours do, and cover other gaps. |
| Daily Drive by hand, 30 days      | Twice by hand, across a reset; the rest by console       | Only four days are different: the first, a late finish, March 8 and the last.                                                   |
| 17 effects on 5 devices, filmed   | 5 filmed, 12 watched, 7 of the biggest again on the iPad | One renderer. One 60 Hz and one 90 Hz screen will show a timing fault.                                                          |
| Sleep and wake, once each         | 25 checks, each done twice                               | The code is different on each, and 12 tickets show two faults: 9 hauls lost during the rocks, 3 paid twice during the count.    |
| Time zone, 2.2 saves, whole games | All kept                                                 | The time zone check is on the Pixel only, since the server does the work.                                                       |

##### What I had to decide

- **Greenhorn beside the Dynamiter (BRD-35).** The rules don't say. The Dynamiter clears the jam, so the Greenhorn has nothing left to do: 2 extra logs lost, not 4. The board banks \$24. If it banks \$19, the engine does it the other way and needs to change. It needs a line in the rules reference.

- **Ladder tokens** arrive when the player collects the reward, not at the finish. The spec wasn't clear.

- **A Drive that's quit, or finished at 5:30 or later, is a missed day.** A Snow Day covers it if there is one.

- **The expected numbers come from the rules,** not from the build, which I haven't run. I worked out all 48 boards twice. If a board is off, send Deepa the haul.log: it shows which step went wrong.

- **Not tested, on purpose:** whether crates stay after the event (not settled), the share button (not in 2.3), and the four known issues in the release notes.

## Pickpole\_2.3\_rc2\_Test\_Spec.xlsx

[Open the file](output/Pickpole_2.3_rc2_Test_Spec.xlsx) · Excel workbook, 74 KB

**Sheet: Start here**

| Pickpole Digital 2.3.0-rc2: test spec |   |
|---|---|
| Petit-Sault Test Lab, job PS-2614. January 27 to 29, 2026. Build 4417. |   |
| Read these two first |   |
| Flashing effect | The Ice-Out break (ICE-07) flashes the whole screen white six times in under a second. If flashing lights have ever bothered you, tell Selam privately and swap jobs; no reason needed. Nobody should watch it or play it back at normal speed. In a whole game, look away when the ice marker leaves Pack. |
| Don't install rc2 yet | Every device needs version 2.2.4 and a saved game on it BEFORE rc2 goes on. That's the first row for each device. |
| Where to start |   |
| Dakota | Saves on two devices, filming, sleep checks, whole games. Your phone does the 240 filming. Work straight down your rows. Tue 27 pm: from no. 1.  Wed 28: from no. 16.  Thu 29 am: from no. 40. |
| Guadalupe | Saves on two devices, all the saved and built boards, sleep checks. Off at noon Wednesday. Work straight down your rows. Tue 27 pm: from no. 42.  Wed 28: from no. 70.  Thu 29 am: from no. 101. |
| Melissa | Runs staging: crates and the Daily Drive. Only Melissa moves the server clock. Work straight down your rows. Tue 27 pm: from no. 109.  Wed 28: from no. 138.  Thu 29 am: from no. 179. |
| Start | Time at the bench, in hours and minutes from when you sit down for that session. Breaks aren't counted. Where two people have to meet up, the row says so. |
| Send bug by | Same hour: phone Deepa. Wed night: in her hands before you leave on Wednesday, or it misses rc3. Can wait: goes to a patch. |
| Result | Pass, Fail or Blocked. Blocked means you couldn't run it, usually because an earlier one failed. |
| Expected to fail | Orange cells in the Why column. We already think these are broken. Run them as written, log each fault once, and carry on. If Deepa has fixed one before you get to it, it should simply pass. |
| With every bug | Send pickpole.log from the device, plus the board ID, or the account and the server time. |
| The game in one minute |   |
| What happens | You're sending a raft of logs down a river. You load up to 12 logs, rocks knock some off, and you're paid for what gets through. Each trip is called a haul. |
| Spruce, pine, cedar | The three kinds of log: \$2, \$5 and \$3. Rocks take the spruce first, then the pine, then the cedar. |
| Stretch | The piece of river you're on. Each one has some rocks printed on it, 0 to 5. |
| Ice | New in 2.3. A marker goes Open Water, Skim, Floe, Pack, Ice-Out and round again. It adds 0, 1, 2, 3 or 2 rocks. On Ice-Out you also get an extra half on your money. |
| Crew | One to three people, read left to right, each with a wage and one thing they do. The Greenhorn copies whoever is on his left. |
| Jam | Four or more rocks hitting is a jam. It costs you half off the multiplier. |
| Multiplier | Starts at 1. Crew, ice and jams add or take off fractions. In 2.3 it can't go over 2, and cents are dropped. Then wages come off. That's what you BANK. It goes in your purse. |
| 2.2 and 2.3 | 2.3 changed some rules. A game started in 2.2 must finish on the 2.2 rules, so a few boards are marked 2.2. |
| Daily Drive | One short game a day, the same for everybody. Finish it each day and your streak goes up. A Snow Day covers one missed day. The day changes at 5:00 a.m. in Fort Kent. |
| The test console |   |
| Open it | F9, or three fingers held for two seconds on a touch screen. Type commands exactly as shown. Put each on its own line and press Enter. |
| haul.log | Prints the last haul. "Rocks" is how many hit after the crew have done their work. "After" is what's added after multiplying. "Banked" is the number that matters most. |
| 10:00Z | Z means UTC, the time the server uses. Type clock times exactly as shown, Z and all. Fort Kent is 5 hours behind it until March 8, then 4. |
| clock.set | There is one staging server and one clock, shared by everybody. It only goes forward. If you type the wrong date, stop and call Deepa; the only way back is a 45-minute wipe. |
| Server time overnight | The clock keeps running when you go home. That's fine; every session starts by setting it. |
| Already known, don't log |   |
| All devices | French on the crate screen is placeholder. The Boom Tender has no sound. The leaderboard says "Player" for anyone with no name set. |
| iPad | The keyboard covers the name box when you rename a save. |
| The other tabs |   |
| Set-up commands | The long account set-ups for DRV-06 and DRV-36, one command to a line. |
| Timetable | Who is doing what, when, on which device. |
| Hours and devices | The hours we have, the hours planned, and what runs where. |
| rc3 Thursday | What to run again on Deepa's rc3. |
| Board answers | All 48 boards on one page, with every number in the haul. |
| Crate answers | What a million crates should look like, line by line. |
| Effects | Linh's sheet turned into seconds and camera frames. |
| Wish list | Selam's nine items: what was asked, what we're doing, and the hours. |

**Sheet: Tests**

| Order | Tester | When | Start | Mins | Test | Send bug by | Device | Set up | Do | Number to match | You should see | Why, and what wrong looks like | Result | What you saw | Account and server time |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Dakota | Tue 27 pm | 0:00 | 17 | SET-04 | Same hour | Steam Deck | Device must NOT have rc2 on it yet. Install 2.2.4 from the shared folder. | 1. New solo game against the Company, Standard.<br>2. Hire the River Boss or the Boom Tender as soon as you see either.<br>3. Play rounds one and two. Stop at the start of round three.<br>4. Write down round, purse, crew and both hauls. Close the game. | Company \$76 | You are at round three. The Company has \$76 (2 x \$38). Your own numbers are in your notes. | This has to come first. Once rc2 is on, you can't make a real 2.2 save without starting over. |   |   |   |
| 2 | Dakota | Tue 27 pm | 0:17 | 30 | SET-09 | Same hour | Steam Deck | 2.2.4 is on the device with your save in it. | 1. Install rc2 over the top. Do not uninstall first.<br>2. Walk every menu once.<br>3. Sign in with a QA account. | build 4417 | It opens, shows 2.3.0-rc2 (4417), starts a game and signs in. | If it won't install over 2.2.4, stop and call Deepa. Players will be doing exactly this. |   |   |   |
| 3 | Dakota | Tue 27 pm | 0:47 | 8 | SAV-04 | Same hour | Steam Deck | rc2 is on. Have your notes from SET-04. | 1. Open the 2.2 save.<br>2. Hire the River Boss or Boom Tender if you still can.<br>3. Play round three, then haul.log.<br>4. Back to the title. Start a new game, look, and leave it. | Company \$114 | Same round, purse, crew and hauls as your notes. No Ice Track anywhere.<br>In haul.log the multiplier starts at 1: River Boss adds 1 (not 1/2), Walking Boss 1/4, a jam takes off 1/2. Boom Tender's "after" is \$2 for each log lost (not \$1). A Greenhorn to the right of any of them does it … | We have promised that games on the go finish under the rules they started with. A lost or changed save is a same-hour phone call. |   |   |   |
| 4 | Dakota | Tue 27 pm | 0:55 | 20 | FX-01 | Same hour | Steam Deck | SAFETY. Film only. Turn the screen away from the room, look away while it plays, play it ONCE. Never run the film back at normal speed. | fx ICE-07<br>Film it at 240. Step through one frame at a time. Count the white flashes in any one second. | 3 or fewer in any 1 second | PASS is 3 or fewer full white flashes in any one second.<br>For the record: Linh's sheet has 16 camera frames bright, 20 dark, six times, all in 0.9 s. | EXPECTED TO FAIL on rc2. Six full-screen flashes in under a second is twice the accepted safe limit of 3 a second for photosensitive seizures. I'm changing the effect; this film is the record of why. |   |   |   |
| 5 | Dakota | Tue 27 pm | 1:15 | 8 | SLP-41 | Same hour | Steam Deck | board.load BRD-34<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. As soon as you hear the SECOND rock hit (five hit, over about 2 seconds): tap the power button. Wait 10 seconds. Wake it.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$8 | Purse \$8, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 8. | \$0 = haul lost. \$16 = paid twice. Six of the 12 sleep tickets are from the Deck: five lost hauls, one paid twice. |   |   |   |
| 6 | Dakota | Tue 27 pm | 1:23 | 8 | SLP-42 | Same hour | Steam Deck | board.load BRD-34<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. As soon as you hear the SECOND rock hit (five hit, over about 2 seconds): tap the power button. Leave it asleep 2 minutes. Wake it.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$8 | Purse \$8, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 8. | \$0 = haul lost. \$16 = paid twice. Six of the 12 sleep tickets are from the Deck: five lost hauls, one paid twice. |   |   |   |
| 7 | Dakota | Tue 27 pm | 1:31 | 8 | SLP-43 | Same hour | Steam Deck | board.load BRD-10<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. While the gold numbers are counting up: tap the power button. Wait 10 seconds. Wake it.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$22 | Purse \$22, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 22. | \$0 = haul lost. \$44 = paid twice. Six of the 12 sleep tickets are from the Deck: five lost hauls, one paid twice. |   |   |   |
| 8 | Dakota | Tue 27 pm | 1:39 | 8 | SLP-44 | Same hour | Steam Deck | board.load BRD-10<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. While the gold numbers are counting up: tap the power button. Leave it asleep 2 minutes. Wake it.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$22 | Purse \$22, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 22. | \$0 = haul lost. \$44 = paid twice. Six of the 12 sleep tickets are from the Deck: five lost hauls, one paid twice. |   |   |   |
| 9 | Dakota | Tue 27 pm | 1:47 | 17 | SET-02 | Same hour | Pixel 7a | Device must NOT have rc2 on it yet. Install 2.2.4 from the shared folder. | 1. New solo game against the Company, Standard.<br>2. Hire the River Boss or the Boom Tender as soon as you see either.<br>3. Play rounds one and two. Stop at the start of round three.<br>4. Write down round, purse, crew and both hauls. Close the game. | Company \$76 | You are at round three. The Company has \$76 (2 x \$38). Your own numbers are in your notes. | This has to come first. Once rc2 is on, you can't make a real 2.2 save without starting over. |   |   |   |
| 10 | Dakota | Tue 27 pm | 2:04 | 30 | SET-07 | Same hour | Pixel 7a | 2.2.4 is on the device with your save in it. | 1. Install rc2 over the top. Do not uninstall first.<br>2. Walk every menu once.<br>3. Sign in with a QA account. | build 4417 | It opens, shows 2.3.0-rc2 (4417), starts a game and signs in. | If it won't install over 2.2.4, stop and call Deepa. Players will be doing exactly this. |   |   |   |
| 11 | Dakota | Tue 27 pm | 2:34 | 8 | SAV-02 | Same hour | Pixel 7a | rc2 is on. Have your notes from SET-02. | 1. Open the 2.2 save.<br>2. Hire the River Boss or Boom Tender if you still can.<br>3. Play round three, then haul.log.<br>4. Back to the title. Start a new game, look, and leave it. | Company \$114 | Same round, purse, crew and hauls as your notes. No Ice Track anywhere.<br>In haul.log the multiplier starts at 1: River Boss adds 1 (not 1/2), Walking Boss 1/4, a jam takes off 1/2. Boom Tender's "after" is \$2 for each log lost (not \$1). A Greenhorn to the right of any of them does it … | We have promised that games on the go finish under the rules they started with. A lost or changed save is a same-hour phone call. |   |   |   |
| 12 | Dakota | Tue 27 pm | 2:42 | 8 | SLP-21 | Same hour | Pixel 7a | board.load BRD-34<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. As soon as you hear the SECOND rock hit (five hit, over about 2 seconds): press the power button. Wait 10 seconds. Unlock.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$8 | Purse \$8, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 8. | \$0 = haul lost. \$16 = paid twice. Two Android phone players lost a haul this way, one of them in round eight. |   |   |   |
| 13 | Dakota | Tue 27 pm | 2:50 | 8 | SLP-22 | Same hour | Pixel 7a | board.load BRD-34<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. As soon as you hear the SECOND rock hit (five hit, over about 2 seconds): swipe up to the home screen and open another app. Wait 10 seconds. Go back.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$8 | Purse \$8, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 8. | \$0 = haul lost. \$16 = paid twice. Two Android phone players lost a haul this way, one of them in round eight. |   |   |   |
| 14 | Dakota | Tue 27 pm | 2:58 | 8 | SLP-23 | Same hour | Pixel 7a | board.load BRD-10<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. While the gold numbers are counting up: press the power button. Wait 10 seconds. Unlock.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$22 | Purse \$22, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 22. | \$0 = haul lost. \$44 = paid twice. Two Android phone players lost a haul this way, one of them in round eight. |   |   |   |
| 15 | Dakota | Tue 27 pm | 3:06 | 8 | SLP-24 | Same hour | Pixel 7a | board.load BRD-10<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. While the gold numbers are counting up: swipe up to the home screen and open another app. Wait 10 seconds. Go back.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$22 | Purse \$22, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 22. | \$0 = haul lost. \$44 = paid twice. Two Android phone players lost a haul this way, one of them in round eight. |   |   |   |
| 16 | Dakota | Wed 28 | 0:00 | 20 | FX-02 | Wed night | Pixel 7a | Dakota's phone at 240 frames a second. This is "Floe grind". In the game it plays when: Ice marker moves to Floe. | fx ICE-02<br>Film it. Step through the film frame by frame. | 60 on / 60 off, x4 | At 240 a second, frame by frame: bright 60 camera frames (0.25 s), back to normal 60 (0.25 s), 4 times. Each within 4 camera frames.<br>Start of the first flash to start of the last: 360 camera frames.<br>Covers about 40% of the screen. Shake: light. | The flash rate on paper is 2 a second, inside our limit of 3. On a 90 Hz screen, if it were timed by frames instead of the clock it would run at two-thirds length (40 bright). |   |   |   |
| 17 | Dakota | Wed 28 | 0:20 | 20 | FX-03 | Wed night | Pixel 7a | Dakota's phone at 240 frames a second. This is "Rock hit". In the game it plays when: Each rock that hits the raft. | fx HAU-01<br>Film it. Step through the film frame by frame. | 24 on / 72 off, x1 | At 240 a second, frame by frame: bright 24 camera frames (0.1 s), back to normal 72 (0.3 s), 1 time. Each within 4 camera frames.<br>Plays once for one rock.<br>Covers about 8% of the screen. Shake: light. | The flash rate on paper is 2.5 a second, inside our limit of 3. On a 90 Hz screen, if it were timed by frames instead of the clock it would run at two-thirds length (16 bright). |   |   |   |
| 18 | Dakota | Wed 28 | 0:40 | 20 | FX-04 | Wed night | Pixel 7a | Dakota's phone at 240 frames a second. This is "Jam". In the game it plays when: Raft jams. | fx HAU-02<br>Film it. Step through the film frame by frame. | 48 on / 96 off, x2 | At 240 a second, frame by frame: bright 48 camera frames (0.2 s), back to normal 96 (0.4 s), 2 times. Each within 4 camera frames.<br>Start of the first flash to start of the last: 144 camera frames.<br>Covers about 45% of the screen. Shake: heavy. | The flash rate on paper is 1.67 a second, inside our limit of 3. On a 90 Hz screen, if it were timed by frames instead of the clock it would run at two-thirds length (32 bright). |   |   |   |
| 19 | Dakota | Wed 28 | 1:00 | 20 | FX-05 | Wed night | Pixel 7a | Dakota's phone at 240 frames a second. This is "Heirloom reveal". In the game it plays when: Item shown. | fx CRA-04<br>Film it. Step through the film frame by frame. | 64 on / 96 off, x2 | At 240 a second, frame by frame: bright 64 camera frames (0.27 s), back to normal 96 (0.4 s), 2 times. Each within 4 camera frames.<br>Start of the first flash to start of the last: 160 camera frames.<br>Covers about 90% of the screen. Shake: light. | The flash rate on paper is 1.5 a second, inside our limit of 3. On a 90 Hz screen, if it were timed by frames instead of the clock it would run at two-thirds length (43 bright). |   |   |   |
| 20 | Dakota | Wed 28 | 1:20 | 20 | FX-06 | Wed night | Steam Deck | Dakota's phone at 240 frames a second. This is "Floe grind". In the game it plays when: Ice marker moves to Floe. | fx ICE-02<br>Film it. Step through the film frame by frame. | 60 on / 60 off, x4 | At 240 a second, frame by frame: bright 60 camera frames (0.25 s), back to normal 60 (0.25 s), 4 times. Each within 4 camera frames.<br>Start of the first flash to start of the last: 360 camera frames.<br>Covers about 40% of the screen. Shake: light. | The flash rate on paper is 2 a second, inside our limit of 3. |   |   |   |
| 21 | Dakota | Wed 28 | 1:40 | 5 | FX-07 | Wed night | Steam Deck | Sound on. This is "Skim forms". In the game it plays when: Ice marker moves to Skim. | fx ICE-01<br>Play it three or four times. | once, 0.67 s | Pale blue, about 35% of the screen. Timing: 0.67 s, once. Shake: no. Sound: creaking frost. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 22 | Dakota | Wed 28 | 1:47 | 24 | DRV-28 | Same hour | Galaxy Tab | QA-19 on the Galaxy Tab. Melissa has set it up (DRV-23). Set the tablet's clock 2 hours BACK. | 1. Start with Melissa. Airplane mode on.<br>2. In round two, when the rocks start hitting, sleep the tablet 10 seconds and wake it.<br>3. Play all four rounds. Note stretches, ice and first five crew cards. Look away if the ice reaches Ice-Out.<br>4. Stay offline. | 4 rounds | It finishes offline and shows your score. Round two's haul is paid once. Same stretches, ice and crew cards as Melissa. | The wrong clock would put you before the deadline if the game believed it. |   |   |   |
| 23 | Dakota | Wed 28 | 2:11 | 5 | FX-08 | Wed night | Steam Deck | Sound on. This is "Pack locks". In the game it plays when: Ice marker moves to Pack. | fx ICE-03<br>Play it three or four times. | once, 0.5 s | White, about 60% of the screen. Timing: 0.5 s, once. Shake: light. Sound: a groan. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 24 | Dakota | Wed 28 | 2:16 | 5 | FX-09 | Wed night | Steam Deck | Sound on. This is "Ice-Out drift". In the game it plays when: Loops behind Ice-Out space. | fx ICE-08<br>Play it three or four times. | 3 s loop | Pale blue, about 15% of the screen. Timing: bright 1.5 s, back to normal 1.5 s, and keeps going round until something else happens. Shake: no. Sound: water. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 25 | Dakota | Wed 28 | 2:21 | 5 | FX-10 | Wed night | Steam Deck | Sound on. This is "Dynamite". In the game it plays when: Dynamiter acts. | fx HAU-03<br>Play it three or four times. | once, 0.8 s | Orange, about 70% of the screen. Timing: bright 0.13 s, then 0.67 s getting back to normal, once. Shake: heavy. Sound: a blast. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 26 | Dakota | Wed 28 | 2:26 | 5 | FX-11 | Wed night | Steam Deck | Sound on. This is "Tally count". In the game it plays when: Numbers count up. | fx HAU-04<br>Play it three or four times. | digits only | Gold text, about 10% of the screen. Timing: the digits change 20 times a second until the count ends; the background doesn't move or flash. Shake: no. Sound: ticking. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 27 | Dakota | Wed 28 | 2:31 | 4 | DRV-29 | Same hour | Galaxy Tab | QA-19, still offline. Wait until Melissa's clock.show reads 10:31Z or later. | 1. Airplane mode off.<br>2. Let it upload. acct.show QA-19<br>3. Put the tablet's clock back to automatic. | streak 12, Snow 0 | Streak 12, Snow Days 0, tokens 0. You can still see your score. Nothing on the February 25 board. | The server stamps the finish when it arrives. 5:30 or later counts for nothing. |   |   |   |
| 28 | Dakota | Wed 28 | 2:35 | 5 | FX-12 | Wed night | Steam Deck | Sound on. This is "Multiplier stamp". In the game it plays when: Multiplier shown. | fx HAU-05<br>Play it three or four times. | once, 0.33 s | Red text, about 12% of the screen. Timing: 0.33 s, once. Shake: light. Sound: a stamp. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 29 | Dakota | Wed 28 | 2:40 | 5 | FX-13 | Wed night | Steam Deck | Sound on. This is "Banked". In the game it plays when: Money lands in purse. | fx HAU-06<br>Play it three or four times. | once, 0.5 s | Gold, about 10% of the screen. Timing: 0.5 s, once. Shake: no. Sound: coins. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 30 | Dakota | Wed 28 | 2:45 | 5 | FX-14 | Wed night | Steam Deck | Sound on. This is "Crate lid". In the game it plays when: Player opens a crate. | fx CRA-01<br>Play it three or four times. | once, 0.75 s | Lamp yellow, about 30% of the screen. Timing: 0.75 s, once. Shake: no. Sound: a lid opening. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 31 | Dakota | Wed 28 | 2:50 | 5 | FX-15 | Wed night | Steam Deck | Sound on. This is "Common reveal". In the game it plays when: Item shown. | fx CRA-02<br>Play it three or four times. | once, 0.5 s | No colour wash, about 20% of the screen. Timing: 0.5 s, once. Shake: no. Sound: a soft chime or similar. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 32 | Dakota | Wed 28 | 2:55 | 5 | FX-16 | Wed night | Steam Deck | Sound on. This is "Uncommon reveal". In the game it plays when: Item shown. | fx CRA-03<br>Play it three or four times. | once, 1 s | Lamp yellow, about 40% of the screen. Timing: bright 0.33 s, then 0.67 s getting back to normal, once. Shake: no. Sound: a fuller one than a Common gets. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 33 | Dakota | Wed 28 | 3:00 | 5 | FX-17 | Wed night | Steam Deck | Sound on. This is "New day". In the game it plays when: First sign-in after a reset. | fx DAY-01<br>Play it three or four times. | once, 2 s | Dawn fade, about 50% of the screen. Timing: 2 s, once. Shake: no. Sound: a loon. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 34 | Dakota | Wed 28 | 3:05 | 5 | FX-18 | Wed night | Steam Deck | Sound on. This is "Streak saved". In the game it plays when: Snow Day used. | fx DAY-02<br>Play it three or four times. | once, 1 s | Snow, about 25% of the screen. Timing: 1 s, once. Shake: no. Sound: soft snow. | By eye. You're looking for wrong colour, wrong place, missing sound, or obviously too long or short. |   |   |   |
| 35 | Dakota | Wed 28 | 3:10 | 8 | SLP-25 | Same hour | Pixel 7a | board.load BRD-34<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. Right after the FIFTH rock, before the numbers start: press the power button. Wait 10 seconds. Unlock.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$8 | Purse \$8, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 8. | \$0 = haul lost. \$16 = paid twice. Two Android phone players lost a haul this way, one of them in round eight. |   |   |   |
| 36 | Dakota | Wed 28 | 3:18 | 8 | SLP-45 | Same hour | Steam Deck | board.load BRD-34<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. Right after the FIFTH rock, before the numbers start: tap the power button. Wait 10 seconds. Wake it.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$8 | Purse \$8, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 8. | \$0 = haul lost. \$16 = paid twice. Six of the 12 sleep tickets are from the Deck: five lost hauls, one paid twice. |   |   |   |
| 37 | Dakota | Wed 28 | 3:26 | 45 | GAM-01 | Wed night | Steam Deck | Not signed in.<br>New solo game against the Company, Standard. | 1. After every round: haul.log, and write down banked, purse and ice space.<br>2. Round two: load ONE spruce and nothing else.<br>3. Round three: sleep the device on the Hire screen, then again on Load.<br>4. Round five: sleep it when the rocks start hitting.<br>5. When the marker is on Pack and … | Company \$304 | Ice: starts on Open Water. A roll of 1 or 2, it stays. 3 or better, one space: Open Water, Skim, Floe, Pack, Ice-Out, back to Open Water.<br>Rocks, before crew, are the printed number plus 0, 1, 2, 3 or 2 for the ice.<br>Round two: if wages are more than rounded plus after, it banks \$0 and the … | This is the only place the ice moves on its own, so it's the only test of the Ice Track roll. |   |   |   |
| 38 | Dakota | Wed 28 | 4:11 | 8 | SLP-15 | Same hour | iPad | board.load BRD-34<br>Purse shows \$0. Sound on. | 1. haul (NOT haul fast).<br>2. Right after the FIFTH rock, before the numbers start: shut the cover (or press the top button). Wait 10 seconds. Open it.<br>3. Let it finish. haul.log.<br>4. Load the board again and repeat. Both goes must pass. | \$8 | Purse \$8, once, both times. It may carry on from where it was or jump to the end; either is fine. haul.log says banked 8. | \$0 = haul lost. \$16 = paid twice. iPad tickets: one haul lost with the cover, one paid twice after a swipe. |   |   |   |
| 39 | Dakota | Wed 28 | 4:19 | 45 | GAM-02 | Wed night | iPad | Not signed in.<br>New solo game against the Company, Hard. | 1. After every round: haul.log, and write down banked, purse and ice space.<br>2. Round two: load ONE spruce and nothing else.<br>3. Round three: sleep the device on the Hire screen, then again on Load.<br>4. Round five: sleep it when the rocks start hitting.<br>5. When the marker is on Pack and … | Company \$368 | Ice: starts on Open Water. A roll of 1 or 2, it stays. 3 or better, one space: Open Water, Skim, Floe, Pack, Ice-Out, back to Open Water.<br>Rocks, before crew, are the printed number plus 0, 1, 2, 3 or 2 for the ice.<br>Round two: if wages are more than rounded plus after, it banks \$0 and the … | This is the only place the ice moves on its own, so it's the only test of the Ice Track roll. |   |   |   |
| 40 | Dakota | Thu 29 am | 0:00 | 10 | FX-26 | Can wait | Pixel 7a | Settings &gt; Accessibility &gt; Reduced Motion ON. | fx ICE-02, then ICE-03, HAU-01, HAU-02, HAU-03, HAU-05, CRA-04. Not ICE-07.<br>Turn Reduced Motion off again after. | 0 shakes | None of the seven shakes. Colour, length and sound are the same as before. | Those are the seven that normally shake, apart from ICE-07. |   |   |   |
| 41 | Dakota | Thu 29 am | 0:20 | 45 | GAM-05 | Can wait | ThinkPad | Not signed in.<br>New solo game against the Company, Standard. | 1. After every round: haul.log, and write down banked, purse and ice space.<br>2. Round two: load ONE spruce and nothing else.<br>3. Round three: sleep the device on the Hire screen, then again on Load.<br>4. Round five: sleep it when the rocks start hitting.<br>5. When the marker is on Pack and … | Company \$304 | Ice: starts on Open Water. A roll of 1 or 2, it stays. 3 or better, one space: Open Water, Skim, Floe, Pack, Ice-Out, back to Open Water.<br>Rocks, before crew, are the printed number plus 0, 1, 2, 3 or 2 for the ice.<br>Round two: if wages are more than rounded plus after, it banks \$0 and the … | This is the only place the ice moves on its own, so it's the only test of the Ice Track roll. |   |   |   |
| 42 | Guadalupe | Tue 27 pm | 0:00 | 17 | SET-01 | Same hour | iPad | Device must NOT have rc2 on it yet. Install 2.2.4 from the shared folder. | 1. New solo game against the Company, Standard.<br>2. Hire the River Boss or the Boom Tender as soon as you see either.<br>3. Play rounds one and two. Stop at the start of round three.<br>4. Write down round, purse, crew and both hauls. Close the game. | Company \$76 | You are at round three. The Company has \$76 (2 x \$38). Your own numbers are in your notes. | This has to come first. Once rc2 is on, you can't make a real 2.2 save without starting over. |   |   |   |
| 43 | Guadalupe | Tue 27 pm | 0:17 | 30 | SET-06 | Same hour | iPad | 2.2.4 is on the device with your save in it. | 1. Install rc2 over the top. Do not uninstall first.<br>2. Walk every menu once.<br>3. Sign in with a QA account. | build 4417 | It opens, shows 2.3.0-rc2 (4417), starts a game and signs in. | If it won't install over 2.2.4, stop and call Deepa. Players will be doing exactly this. |   |   |   |
| 44 | Guadalupe | Tue 27 pm | 0:47 | 8 | SAV-01 | Same hour | iPad | rc2 is on. Have your notes from SET-01. | 1. Open the 2.2 save.<br>2. Hire the River Boss or Boom Tender if you still can.<br>3. Play round three, then haul.log.<br>4. Back to the title. Start a new game, look, and leave it. | Company \$114 | Same round, purse, crew and hauls as your notes. No Ice Track anywhere.<br>In haul.log the multiplier starts at 1: River Boss adds 1 (not 1/2), Walking Boss 1/4, a jam takes off 1/2. Boom Tender's "after" is \$2 for each log lost (not \$1). A Greenhorn to the right of any of them does it … | We have promised that games on the go finish under the rules they started with. A lost or changed save is a same-hour phone call. |   |   |   |
| 45 | Guadalupe | Tue 27 pm | 0:55 | 4 | BRD-01 | Wed night | iPad | Screen should show: Bowman. Raft 6 spruce, 3 pine, 2 cedar. Cross Rock, Open Water. | board.load BRD-01<br>haul fast<br>haul.log | \$31 | BANKED \$31<br>rocks 0 \| jam no \| lost none<br>tally 33 \| multiplier 1 \| rounded 33<br>after 0 \| wages 2 | Warm-up. One rock, the Bowman takes off up to two, so none hit. It stops at 0. |   |   |   |
| 46 | Guadalupe | Tue 27 pm | 0:59 | 4 | BRD-02 | Wed night | iPad | Screen should show: Dynamiter, Boom Tender, Scaler. Raft 8 spruce, 1 pine, 1 cedar. Simmons Farm Run, Ice-Out. | board.load BRD-02<br>haul fast<br>haul.log | \$19 | BANKED \$19<br>rocks 4 \| jam no \| lost 6 spruce<br>tally 13 \| multiplier 1.5 (makes 19.5) \| rounded 19<br>after +6 \| wages 6 | Four rocks would jam. The Dynamiter stops it and costs 2 more logs. The Boom Tender is paid for all 6. \$19.50 rounds down. |   |   |   |
| 47 | Guadalupe | Tue 27 pm | 1:03 | 4 | BRD-03 | Wed night | iPad | Screen should show: Bowman, Dynamiter, River Boss. Raft 3 spruce, 2 pine, 3 cedar. Churchill Outlet, Floe. | board.load BRD-03<br>haul fast<br>haul.log | \$25 | BANKED \$25<br>rocks 1 \| jam no \| lost 1 spruce<br>tally 23 \| multiplier 1.5 (makes 34.5) \| rounded 34<br>after 0 \| wages 9 | The Bowman gets it down to 1 rock, so there is no jam and the Dynamiter does nothing. \$34.50 rounds down. |   |   |   |
| 48 | Guadalupe | Tue 27 pm | 1:07 | 4 | BRD-04 | Wed night | iPad | Screen should show: Ice Cutter, Boom Tender, Cant-Dog Man. Raft 7 spruce, 1 pine, 1 cedar. Savage Island, Ice-Out. | board.load BRD-04<br>haul fast<br>haul.log | \$24 | BANKED \$24<br>rocks 3 \| jam no \| lost 2 spruce<br>tally 18 \| multiplier 1.5 \| rounded 27<br>after +2 \| wages 5 | The Ice Cutter stops the ice rocks but you keep the Ice-Out +1/2. The Boom Tender pays for the 2 logs lost, not the 3 rocks. |   |   |   |
| 49 | Guadalupe | Tue 27 pm | 1:11 | 4 | BRD-05 | Wed night | iPad | Screen should show: River Boss, Greenhorn. Raft 3 spruce, 6 pine, 2 cedar. Umsaskis Narrows, Skim. | board.load BRD-05<br>haul fast<br>haul.log | \$71 | BANKED \$71<br>rocks 2 \| jam no \| lost 2 spruce<br>tally 38 \| multiplier 2 \| rounded 76<br>after 0 \| wages 5 | The Greenhorn copies the River Boss: two lots of +1/2 makes exactly 2. |   |   |   |
| 50 | Guadalupe | Tue 27 pm | 1:15 | 4 | BRD-06 | Wed night | iPad | Screen should show: River Boss, Greenhorn, Ice Cutter. Raft 10 spruce, 1 pine, 1 cedar. Priestly Bend, Open Water. | board.load BRD-06<br>haul fast<br>haul.log | \$41 | BANKED \$41<br>rocks 2 \| jam no \| lost 2 spruce<br>tally 24 \| multiplier 2 \| rounded 48<br>after 0 \| wages 7 | Same copy with a third card. The Greenhorn's wage stays \$1, so wages are 7. |   |   |   |
| 51 | Guadalupe | Tue 27 pm | 1:19 | 4 | BRD-07 | Wed night | iPad | Screen should show: Teamster, Bowman, Walking Boss. Raft 3 spruce, 1 pine, 5 cedar. Umsaskis Narrows, Pack. | board.load BRD-07<br>haul fast<br>haul.log | \$20 | BANKED \$20<br>rocks 2 \| jam no \| lost 2 spruce<br>tally 22 \| multiplier 1.25 (makes 27.5) \| rounded 27<br>after 0 \| wages 7 | The Bowman takes off ice rocks as well as printed ones. \$27.50 rounds down. |   |   |   |
| 52 | Guadalupe | Tue 27 pm | 1:23 | 4 | BRD-08 | Wed night | iPad | Screen should show: Cant-Dog Man, Cook, Scaler. Raft 6 spruce, 4 pine, 1 cedar. Ramsay Ledges, Open Water. | board.load BRD-08<br>haul fast<br>haul.log | \$32 | BANKED \$32<br>rocks 3 \| jam no \| lost 2 spruce<br>tally 38 \| multiplier 1 \| rounded 38<br>after 0 \| wages 6 | Full crew, so the Cook adds 3. With the Scaler each pine is \$6. One log saved. |   |   |   |
| 53 | Guadalupe | Tue 27 pm | 1:27 | 4 | BRD-09 | Wed night | iPad | Screen should show: Bowman, Greenhorn, Scaler. Raft 9 spruce, 0 pine, 2 cedar. Cross Rock, Pack. | board.load BRD-09<br>haul fast<br>haul.log | \$19 | BANKED \$19<br>rocks 0 \| jam no \| lost none<br>tally 24 \| multiplier 1 \| rounded 24<br>after 0 \| wages 5 | The Greenhorn copies the Bowman: four rocks off. |   |   |   |
| 54 | Guadalupe | Tue 27 pm | 1:31 | 4 | BRD-10 | Wed night | iPad | Screen should show: Teamster, Greenhorn, Fiddler. Raft 9 spruce, 5 pine, 4 cedar. Michaud Islands, Floe. | board.load BRD-10<br>haul fast<br>haul.log | \$22 | BANKED \$22<br>rocks 4 \| jam YES \| lost 4 spruce<br>tally 53 \| multiplier 0.5 (makes 26.5) \| rounded 26<br>after 0 \| wages 4 | The Greenhorn copies the Teamster, so 18 logs are allowed. Exactly 4 rocks is a jam. \$26.50 rounds down. |   |   |   |
| 55 | Guadalupe | Tue 27 pm | 1:35 | 4 | BRD-11 | Wed night | iPad | Screen should show: River Boss, Fiddler. Raft 4 spruce, 4 pine, 2 cedar. Schoolcraft Bar, no ice (2.2). | board.load BRD-11<br>haul fast<br>haul.log | \$67 | BANKED \$67<br>rocks 2 \| jam no \| lost 2 spruce<br>tally 36 \| multiplier 2 \| rounded 72<br>after 0 \| wages 5 | 2.2 save: River Boss is +1, not +1/2. If you see \$49 it is using the 2.3 rules. |   |   |   |
| 56 | Guadalupe | Tue 27 pm | 1:39 | 4 | BRD-12 | Wed night | iPad | Screen should show: Scaler, Ice Cutter, Fiddler. Raft 3 spruce, 2 pine, 7 cedar. Savage Island, Ice-Out. | board.load BRD-12<br>haul fast<br>haul.log | \$50 | BANKED \$50<br>rocks 3 \| jam no \| lost 3 spruce<br>tally 37 \| multiplier 1.5 (makes 55.5) \| rounded 55<br>after 0 \| wages 5 | All the spruce goes, so the Fiddler counts two species, not three. \$55.50 rounds down. |   |   |   |
| 57 | Guadalupe | Tue 27 pm | 1:43 | 4 | BRD-13 | Wed night | iPad | Screen should show: Cant-Dog Man, Boom Tender, Teamster. Raft 4 spruce, 1 pine, 6 cedar. Churchill Outlet, Ice-Out. | board.load BRD-13<br>haul fast<br>haul.log | \$37 | BANKED \$37<br>rocks 3 \| jam no \| lost 2 spruce<br>tally 27 \| multiplier 1.5 (makes 40.5) \| rounded 40<br>after +2 \| wages 5 | The Boom Tender pays for the 2 logs lost after the Cant-Dog Man has saved one. |   |   |   |
| 58 | Guadalupe | Tue 27 pm | 1:47 | 4 | BRD-14 | Wed night | iPad | Screen should show: Cook, Fiddler. Raft 4 spruce, 6 pine, 0 cedar. Eliza Hole, Open Water. | board.load BRD-14<br>haul fast<br>haul.log | \$13 | BANKED \$13<br>rocks 4 \| jam YES \| lost 4 spruce<br>tally 32 \| multiplier 0.5 \| rounded 16<br>after 0 \| wages 3 | Jam on printed rocks alone. The Cook adds nothing because a seat is empty. |   |   |   |
| 59 | Guadalupe | Tue 27 pm | 1:51 | 4 | BRD-15 | Wed night | iPad | Screen should show: Dynamiter, Ice Cutter, Greenhorn. Raft 6 spruce, 3 pine, 2 cedar. Chase Carry, Ice-Out. | board.load BRD-15<br>haul fast<br>haul.log | \$25 | BANKED \$25<br>rocks 4 \| jam no \| lost 6 spruce<br>tally 21 \| multiplier 1.5 (makes 31.5) \| rounded 31<br>after 0 \| wages 6 | The Greenhorn beside the Ice Cutter has nothing left to do. Jam at 4, Dynamiter acts. |   |   |   |

… (125 more rows and more columns in the original file)

**Sheet: Set-up commands**

| Set-up commands |   |   |   |   |
|---|---|---|---|---|
| Type each line and press Enter. Top to bottom. |   |   |   |   |
| For test | Account | Command | Done | What you're setting up |
| DRV-06 | QA-03 | tokens.set QA-03 0 |   | Late finish, no Snow Day |
| DRV-06 | QA-03 | streak.set QA-03 12 |   |   |
| DRV-06 | QA-03 | snow.set QA-03 0 |   |   |
| DRV-06 | QA-03 | daily.start QA-03 |   |   |
| DRV-06 | QA-03 | acct.show QA-03 |   |   |
| DRV-06 | QA-04 | tokens.set QA-04 0 |   | Late finish, one Snow Day that mustn't be taken |
| DRV-06 | QA-04 | streak.set QA-04 12 |   |   |
| DRV-06 | QA-04 | snow.set QA-04 1 |   |   |
| DRV-06 | QA-04 | daily.start QA-04 |   |   |
| DRV-06 | QA-04 | acct.show QA-04 |   |   |
| DRV-06 | QA-05 | tokens.set QA-05 0 |   | Late finish that reaches 7 |
| DRV-06 | QA-05 | streak.set QA-05 6 |   |   |
| DRV-06 | QA-05 | snow.set QA-05 0 |   |   |
| DRV-06 | QA-05 | daily.start QA-05 |   |   |
| DRV-06 | QA-05 | acct.show QA-05 |   |   |
| DRV-06 | QA-06 | tokens.set QA-06 0 |   | Misses the day, has a Snow Day |
| DRV-06 | QA-06 | streak.set QA-06 12 |   |   |
| DRV-06 | QA-06 | snow.set QA-06 1 |   |   |
| DRV-06 | QA-06 | acct.show QA-06 |   |   |
| DRV-06 | QA-07 | tokens.set QA-07 0 |   | Misses the day, has none |
| DRV-06 | QA-07 | streak.set QA-07 12 |   |   |
| DRV-06 | QA-07 | snow.set QA-07 0 |   |   |
| DRV-06 | QA-07 | acct.show QA-07 |   |   |
| DRV-06 | QA-08 | tokens.set QA-08 0 |   | Finishes on time. Should now show 13 |
| DRV-06 | QA-08 | streak.set QA-08 12 |   |   |
| DRV-06 | QA-08 | snow.set QA-08 0 |   |   |
| DRV-06 | QA-08 | daily.start QA-08 |   |   |
| DRV-06 | QA-08 | daily.finish QA-08 |   |   |
| DRV-06 | QA-08 | acct.show QA-08 |   |   |
| DRV-06 | QA-09 | tokens.set QA-09 0 |   | Finishes on time, already holds two. Should show 14 and 2 |
| DRV-06 | QA-09 | streak.set QA-09 13 |   |   |
| DRV-06 | QA-09 | snow.set QA-09 2 |   |   |
| DRV-06 | QA-09 | daily.start QA-09 |   |   |
| DRV-06 | QA-09 | daily.finish QA-09 |   |   |
| DRV-06 | QA-09 | acct.show QA-09 |   |   |
| DRV-06 | QA-10 | tokens.set QA-10 0 |   | Yesterday's Drive still open |
| DRV-06 | QA-10 | streak.set QA-10 12 |   |   |
| DRV-06 | QA-10 | snow.set QA-10 0 |   |   |
| DRV-06 | QA-10 | daily.start QA-10 |   |   |
| DRV-06 | QA-10 | acct.show QA-10 |   |   |
| DRV-06 | QA-11 | tokens.set QA-11 0 |   | Finishes in the last minute that counts |
| DRV-06 | QA-11 | streak.set QA-11 12 |   |   |
| DRV-06 | QA-11 | snow.set QA-11 0 |   |   |
| DRV-06 | QA-11 | daily.start QA-11 |   |   |
| DRV-06 | QA-11 | acct.show QA-11 |   |   |
| DRV-06 | QA-12 | tokens.set QA-12 0 |   | Too late, one Snow Day |
| DRV-06 | QA-12 | streak.set QA-12 12 |   |   |
| DRV-06 | QA-12 | snow.set QA-12 1 |   |   |
| DRV-06 | QA-12 | daily.start QA-12 |   |   |
| DRV-06 | QA-12 | acct.show QA-12 |   |   |
| DRV-06 | QA-13 | tokens.set QA-13 0 |   | Too late, none |
| DRV-06 | QA-13 | streak.set QA-13 12 |   |   |
| DRV-06 | QA-13 | snow.set QA-13 0 |   |   |
| DRV-06 | QA-13 | daily.start QA-13 |   |   |
| DRV-06 | QA-13 | acct.show QA-13 |   |   |
| DRV-36 | QA-14 | tokens.set QA-14 0 |   | Misses the day |
| DRV-36 | QA-14 | streak.set QA-14 15 |   |   |

… (18 more rows in the original file)

**Sheet: Timetable**

| Timetable |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Bench time from the start of each session. Breaks aren't counted. |   |   |   |   |   |   |   |
| When | Tester | From | To | Job | Device | Tests | Mins |
| Tue 27 pm | Dakota | 0:00 | 0:55 | 2.2 save, then rc2 on top | Steam Deck | SET-04 to SAV-04 | 55 |
| Tue 27 pm | Dakota | 0:55 | 1:15 | Film ICE-07 | Steam Deck | FX-01 | 20 |
| Tue 27 pm | Dakota | 1:15 | 1:47 | Sleep and wake | Steam Deck | SLP-41 to SLP-44 | 32 |
| Tue 27 pm | Dakota | 1:47 | 2:42 | 2.2 save, then rc2 on top | Pixel 7a | SET-02 to SAV-02 | 55 |
| Tue 27 pm | Dakota | 2:42 | 3:14 | Sleep and wake | Pixel 7a | SLP-21 to SLP-24 | 32 |
| Tue 27 pm | Dakota | 3:14 | 3:30 | Spare: repeats, overruns, bugs to chase |   |   |   |
| Tue 27 pm | Guadalupe | 0:00 | 0:55 | 2.2 save, then rc2 on top | iPad | SET-01 to SAV-01 | 55 |
| Tue 27 pm | Guadalupe | 0:55 | 2:23 | Saved boards | iPad | BRD-01 to BRD-22 | 88 |
| Tue 27 pm | Guadalupe | 2:23 | 3:18 | 2.2 save, then rc2 on top | Galaxy Tab | SET-03 to SAV-03 | 55 |
| Tue 27 pm | Guadalupe | 3:18 | 3:30 | Spare: repeats, overruns, bugs to chase |   |   |   |
| Tue 27 pm | Melissa | 0:00 | 0:55 | 2.2 save, then rc2 on top | ThinkPad | SET-05 to SAV-05 | 55 |
| Tue 27 pm | Melissa | 0:55 | 1:00 | Staging | ThinkPad | STG-01 | 5 |
| Tue 27 pm | Melissa | 1:00 | 1:32 | Sleep and wake | ThinkPad | SLP-51 to SLP-54 | 32 |
| Tue 27 pm | Melissa | 1:32 | 1:45 | Wait: Staging wipe finishing, if it was needed |   |   |   |
| Tue 27 pm | Melissa | 1:45 | 1:57 | Crates | ThinkPad | CRT-01 to CRT-03 | 12 |
| Tue 27 pm | Melissa | 1:57 | 3:02 | Daily Drive | ThinkPad | DRV-01 to DRV-14 | 65 |
| Tue 27 pm | Melissa | 3:04 | 3:12 | Daily Drive | ThinkPad | DRV-15 to DRV-18 | 8 |
| Tue 27 pm | Melissa | 3:12 | 3:30 | Spare: repeats, overruns, bugs to chase |   |   |   |
| Wed 28 | Dakota | 0:00 | 1:20 | Film effects | Pixel 7a | FX-02 to FX-05 | 80 |
| Wed 28 | Dakota | 1:20 | 1:40 | Film effects | Steam Deck | FX-06 | 20 |
| Wed 28 | Dakota | 1:40 | 1:45 | Watch effects | Steam Deck | FX-07 | 5 |
| Wed 28 | Dakota | 1:45 | 1:47 | Wait: Start together with Melissa |   |   |   |
| Wed 28 | Dakota | 1:47 | 2:11 | Daily Drive | Galaxy Tab | DRV-28 | 24 |
| Wed 28 | Dakota | 2:11 | 2:31 | Watch effects | Steam Deck | FX-08 to FX-11 | 20 |
| Wed 28 | Dakota | 2:31 | 2:35 | Daily Drive | Galaxy Tab | DRV-29 | 4 |
| Wed 28 | Dakota | 2:35 | 3:10 | Watch effects | Steam Deck | FX-12 to FX-18 | 35 |
| Wed 28 | Dakota | 3:10 | 3:18 | Sleep and wake | Pixel 7a | SLP-25 | 8 |
| Wed 28 | Dakota | 3:18 | 3:26 | Sleep and wake | Steam Deck | SLP-45 | 8 |
| Wed 28 | Dakota | 3:26 | 4:11 | Whole game | Steam Deck | GAM-01 | 45 |
| Wed 28 | Dakota | 4:11 | 4:19 | Sleep and wake | iPad | SLP-15 | 8 |
| Wed 28 | Dakota | 4:19 | 5:04 | Whole game | iPad | GAM-02 | 45 |
| Wed 28 | Dakota | 5:04 | 6:30 | Spare: repeats, overruns, bugs to chase |   |   |   |
| Wed 28 | Guadalupe | 0:00 | 1:18 | Built boards | ThinkPad | BLD-01 to BLD-13 | 78 |
| Wed 28 | Guadalupe | 1:18 | 2:14 | Saved boards | iPad | BRD-23 to BRD-36 | 56 |
| Wed 28 | Guadalupe | 2:14 | 2:46 | Sleep and wake | iPad | SLP-11 to SLP-14 | 32 |
| Wed 28 | Guadalupe | 2:46 | 3:00 | Spare: repeats, overruns, bugs to chase |   |   |   |
| Wed 28 | Melissa | 0:00 | 0:32 | Sleep and wake | Galaxy Tab | SLP-31 to SLP-34 | 32 |
| Wed 28 | Melissa | 0:32 | 1:12 | Crates | Galaxy Tab | CRT-04 to CRT-10 | 40 |
| Wed 28 | Melissa | 1:12 | 1:20 | Sleep and wake | Galaxy Tab | SLP-35 | 8 |
| Wed 28 | Melissa | 1:20 | 1:24 | Wait: Guadalupe finishing on the ThinkPad |   |   |   |
| Wed 28 | Melissa | 1:24 | 2:23 | Daily Drive | ThinkPad, Pixel 7a | DRV-19 to DRV-27 | 59 |
| Wed 28 | Melissa | 2:23 | 2:31 | Sleep and wake | ThinkPad | SLP-55 | 8 |
| Wed 28 | Melissa | 2:31 | 2:35 | Wait: Dakota's late upload (DRV-29) |   |   |   |
| Wed 28 | Melissa | 2:35 | 3:16 | Daily Drive | ThinkPad | DRV-30 to DRV-40 | 41 |
| Wed 28 | Melissa | 3:16 | 3:20 | Crates | ThinkPad | CRT-11 | 4 |
| Wed 28 | Melissa | 3:20 | 3:30 | Wait: 9:31Z on the server clock |   |   |   |
| Wed 28 | Melissa | 3:30 | 3:52 | Daily Drive | ThinkPad | DRV-41 to DRV-46 | 22 |
| Wed 28 | Melissa | 3:52 | 4:37 | Whole game | Pixel 7a | GAM-03 | 45 |
| Wed 28 | Melissa | 4:37 | 6:30 | Spare: repeats, overruns, bugs to chase |   |   |   |
| Thu 29 am | Dakota | 0:00 | 0:10 | Reduced Motion | Pixel 7a | FX-26 | 10 |
| Thu 29 am | Dakota | 0:10 | 0:20 | Wait: Melissa finishing on the ThinkPad |   |   |   |
| Thu 29 am | Dakota | 0:20 | 1:05 | Whole game | ThinkPad | GAM-05 | 45 |
| Thu 29 am | Dakota | 1:05 | 3:00 | Spare: repeats, overruns, bugs to chase |   |   |   |
| Thu 29 am | Guadalupe | 0:00 | 0:35 | Watch effects | iPad | FX-19 to FX-25 | 35 |
| Thu 29 am | Guadalupe | 0:35 | 1:05 | Old saves | iPad | SAV-06 | 30 |
| Thu 29 am | Guadalupe | 1:05 | 3:00 | Spare: repeats, overruns, bugs to chase |   |   |   |
| Thu 29 am | Melissa | 0:00 | 0:18 | Daily Drive | ThinkPad | DRV-47 to DRV-50 | 18 |

… (3 more rows in the original file)

**Sheet: Hours and devices**

| Hours and devices |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Adds up from the Tests tab. |   |   |   |   |   |   |   |   |
| Tester | When | Hours we have | Hours planned | Spare hours |   |   |   |   |
| Dakota | Tue 27 pm | 3.5 | 3.2333 | 0.2667 |   |   |   |   |
| Dakota | Wed 28 | 6.5 | 5.0333 | 1.4667 |   |   |   |   |
| Dakota | Thu 29 am | 3 | 0.9167 | 2.0833 |   |   |   |   |
| Guadalupe | Tue 27 pm | 3.5 | 3.3 | 0.2 |   |   |   |   |
| Guadalupe | Wed 28 | 3 | 2.7667 | 0.2333 |   |   |   |   |
| Guadalupe | Thu 29 am | 3 | 1.0833 | 1.9167 |   |   |   |   |
| Melissa | Tue 27 pm | 3.5 | 2.95 | 0.55 |   |   |   |   |
| Melissa | Wed 28 | 6.5 | 4.3167 | 2.1833 |   |   |   |   |
| Melissa | Thu 29 am | 3 | 1.1333 | 1.8667 |   |   |   |   |
| All three | Before Wednesday night | 26.5 | 21.6 | 4.9 |   |   |   |   |
| All three | Thursday morning | 9 | 3.1333 | 5.8667 |   |   |   |   |
| About 20 minutes of Melissa's and Dakota's spare time before Wednesday night is waiting for the server clock or each other. |   |   |   |   |   |   |   |   |
| What runs on which device (number of tests) |   |   |   |   |   |   |   |   |
| Area |   | iPad | Pixel 7a | Galaxy Tab | Steam Deck | ThinkPad | All | Why there |
| Install |   | 1 | 1 | 1 | 1 | 1 | 5 | All five. |
| Old saves |   | 3 | 2 | 2 | 2 | 2 | 11 | Every system installs in its own way, so all five. |
| Saved boards |   | 36 | 0 | 0 | 0 | 0 | 36 | The rules engine is the same file everywhere, so once is enough. |
| Built boards |   | 0 | 0 | 0 | 0 | 13 | 13 | Same. The ThinkPad has a keyboard for the long commands. |
| Sleep and wake |   | 5 | 5 | 5 | 5 | 5 | 25 | Different code on every system, so all five. |
| Crates |   | 0 | 0 | 7 | 0 | 4 | 11 | Drawn on the server. Two devices for closing the game mid-crate. |
| Daily Drive |   | 0 | 5 | 2 | 0 | 32 | 39 | Worked out on the server. The Pixel and the Tab are for playing it by hand. |
| Effects |   | 7 | 5 | 0 | 14 | 0 | 26 | The Deck is 60 Hz, the Pixel 90 Hz, the iPad the squarest screen. |
| Whole game |   | 1 | 1 | 1 | 1 | 1 | 5 | All five, as Selam asked. |

**Sheet: rc3 Thursday**

| Thursday after 1 p.m.: rc3 |   |   |   |   |   |
|---|---|---|---|---|---|
| Fixes only, nothing new. If something didn't fail on rc2, skip its row. |   |   |   |   |   |
| Tester | Device | Run again | When | Tests | Mins |
| Dakota | Steam Deck, Pixel 7a | Install rc3 over rc2, walk the menus | Always | SET-09, SET-07 | 60 |
| Dakota | Steam Deck, Pixel 7a | Film the new ICE-07 on both screens, same safety rules. New numbers: 40 camera frames bright, 80 back, six times, 600 frames from the start of the first flash to the start of the last. Never more than 3 flashes in any second. | When Linh's change is in rc3 | FX-01 | 40 |
| Dakota | whichever failed | Sleep checks, up to eight | If they failed on rc2 | SLP | 64 |
| Guadalupe | iPad, Galaxy Tab | Install rc3 over rc2, walk the menus | Always | SET-06, SET-08 | 60 |
| Guadalupe | iPad | BRD-35 and any other board that failed, up to five | If they failed on rc2 | BRD, BLD | 24 |
| Guadalupe | whichever failed | Sleep checks, up to ten | If they failed on rc2 | SLP | 80 |
| Melissa | ThinkPad | Install rc3 over rc2, walk the menus | Always | SET-10 | 30 |
| Melissa | ThinkPad | Late finishes, start to end. Staging has to have been wiped first (STG-02). | When Deepa has changed the reset job | DRV-05 to DRV-18 | 57 |
| Melissa | ThinkPad | The March 8 clock change, then the last day. Skip DRV-34. | When Deepa has changed the reset job | DRV-33, DRV-35 to DRV-46 | 58 |
| Dakota |   |   |   | Minutes used, of 210 | 164 |
| Guadalupe |   |   |   | Minutes used, of 210 | 164 |
| Melissa |   |   |   | Minutes used, of 210 | 145 |

**Sheet: Board answers**

| Board answers |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| What each haul should bank, with every step. BRD = Deepa's saved boards. BLD = boards we build. Worked out twice, separately, from PD-RR-23 rev 6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Board | Rules | Crew, left to right | Spruce | Pine | Cedar | Stretch | Ice | Rocks hit | Jam | Logs lost | Tally | Multiplier | Before rounding | Rounded | After |
| BRD-01 | 2.3 | Bowman | 6 | 3 | 2 | S-06 Cross Rock | Open Water | 0 | no | none | 33 | 1 | 33 | 33 | 0 |
| BRD-02 | 2.3 | Dynamiter, Boom Tender, Scaler | 8 | 1 | 1 | S-10 Simmons Farm Run | Ice-Out | 4 | no | 6 spruce | 13 | 1.5 | 19.5 | 19 | 6 |
| BRD-03 | 2.3 | Bowman, Dynamiter, River Boss | 3 | 2 | 3 | S-04 Churchill Outlet | Floe | 1 | no | 1 spruce | 23 | 1.5 | 34.5 | 34 | 0 |
| BRD-04 | 2.3 | Ice Cutter, Boom Tender, Cant-Dog Man | 7 | 1 | 1 | S-15 Savage Island | Ice-Out | 3 | no | 2 spruce | 18 | 1.5 | 27 | 27 | 2 |
| BRD-05 | 2.3 | River Boss, Greenhorn | 3 | 6 | 2 | S-05 Umsaskis Narrows | Skim | 2 | no | 2 spruce | 38 | 2 | 76 | 76 | 0 |
| BRD-06 | 2.3 | River Boss, Greenhorn, Ice Cutter | 10 | 1 | 1 | S-08 Priestly Bend | Open Water | 2 | no | 2 spruce | 24 | 2 | 48 | 48 | 0 |
| BRD-07 | 2.3 | Teamster, Bowman, Walking Boss | 3 | 1 | 5 | S-05 Umsaskis Narrows | Pack | 2 | no | 2 spruce | 22 | 1.25 | 27.5 | 27 | 0 |
| BRD-08 | 2.3 | Cant-Dog Man, Cook, Scaler | 6 | 4 | 1 | S-12 Ramsay Ledges | Open Water | 3 | no | 2 spruce | 38 | 1 | 38 | 38 | 0 |
| BRD-09 | 2.3 | Bowman, Greenhorn, Scaler | 9 | 0 | 2 | S-06 Cross Rock | Pack | 0 | no | none | 24 | 1 | 24 | 24 | 0 |
| BRD-10 | 2.3 | Teamster, Greenhorn, Fiddler | 9 | 5 | 4 | S-11 Michaud Islands | Floe | 4 | YES | 4 spruce | 53 | 0.5 | 26.5 | 26 | 0 |
| BRD-11 | 2.2 | River Boss, Fiddler | 4 | 4 | 2 | S-09 Schoolcraft Bar | none | 2 | no | 2 spruce | 36 | 2 | 72 | 72 | 0 |
| BRD-12 | 2.3 | Scaler, Ice Cutter, Fiddler | 3 | 2 | 7 | S-15 Savage Island | Ice-Out | 3 | no | 3 spruce | 37 | 1.5 | 55.5 | 55 | 0 |
| BRD-13 | 2.3 | Cant-Dog Man, Boom Tender, Teamster | 4 | 1 | 6 | S-04 Churchill Outlet | Ice-Out | 3 | no | 2 spruce | 27 | 1.5 | 40.5 | 40 | 2 |
| BRD-14 | 2.3 | Cook, Fiddler | 4 | 6 | 0 | S-18 Eliza Hole | Open Water | 4 | YES | 4 spruce | 32 | 0.5 | 16 | 16 | 0 |
| BRD-15 | 2.3 | Dynamiter, Ice Cutter, Greenhorn | 6 | 3 | 2 | S-16 Chase Carry | Ice-Out | 4 | no | 6 spruce | 21 | 1.5 | 31.5 | 31 | 0 |
| BRD-16 | 2.3 | Fiddler, Cant-Dog Man, River Boss | 1 | 4 | 7 | S-08 Priestly Bend | Open Water | 2 | no | 1 spruce | 45 | 1.5 | 67.5 | 67 | 0 |
| BRD-17 | 2.3 | Fiddler, Bowman, Walking Boss | 2 | 1 | 4 | S-05 Umsaskis Narrows | Pack | 2 | no | 2 spruce | 21 | 1.25 | 26.25 | 26 | 0 |
| BRD-18 | 2.3 | Boom Tender, River Boss, Fiddler | 5 | 4 | 3 | S-07 Long Lake Thoroughfare | Ice-Out | 3 | no | 3 spruce | 39 | 2 | 78 | 78 | 3 |
| BRD-19 | 2.2 | Boom Tender, Walking Boss, Cook | 6 | 3 | 2 | S-14 Big Black Pitch | none | 3 | no | 3 spruce | 30 | 1.25 | 37.5 | 38 | 6 |
| BRD-20 | 2.3 | Ice Cutter, Cook | 7 | 5 | 0 | S-09 Schoolcraft Bar | Ice-Out | 2 | no | 2 spruce | 35 | 1.5 | 52.5 | 52 | 0 |
| BRD-21 | 2.3 | Bowman, Greenhorn, Boom Tender | 9 | 0 | 1 | S-15 Savage Island | Ice-Out | 1 | no | 1 spruce | 19 | 1.5 | 28.5 | 28 | 1 |
| BRD-22 | 2.3 | Walking Boss, Cook | 7 | 1 | 0 | S-13 Twin Brooks | Pack | 6 | YES | 6 spruce | 7 | 0.75 | 5.25 | 5 | 0 |
| BRD-23 | 2.3 | Ice Cutter, Teamster, Bowman | 10 | 3 | 2 | S-19 Big Rapid | Ice-Out | 3 | no | 3 spruce | 35 | 1.5 | 52.5 | 52 | 0 |
| BRD-24 | 2.3 | Boom Tender, Dynamiter, Teamster | 5 | 0 | 10 | S-09 Schoolcraft Bar | Ice-Out | 4 | no | 5 spruce + 1 cedar | 27 | 1.5 | 40.5 | 40 | 6 |
| BRD-25 | 2.3 | River Boss, Scaler | 4 | 5 | 2 | S-03 Seven Islands | Ice-Out | 2 | no | 2 spruce | 40 | 2 | 80 | 80 | 0 |
| BRD-26 | 2.3 | Dynamiter, Boom Tender, Cant-Dog Man | 8 | 2 | 1 | S-11 Michaud Islands | Pack | 5 | no | 6 spruce | 17 | 1 | 17 | 17 | 6 |
| BRD-27 | 2.3 | Boom Tender, Cant-Dog Man, Bowman | 4 | 7 | 0 | S-13 Twin Brooks | Ice-Out | 3 | no | 2 spruce | 39 | 1.5 | 58.5 | 58 | 2 |
| BRD-28 | 2.3 | Cook, Greenhorn, Dynamiter | 7 | 3 | 2 | S-09 Schoolcraft Bar | Pack | 5 | no | 7 spruce | 27 | 1 | 27 | 27 | 0 |
| BRD-29 | 2.3 | Teamster, Cook, River Boss | 4 | 8 | 0 | S-04 Churchill Outlet | Ice-Out | 3 | no | 3 spruce | 45 | 2 | 90 | 90 | 0 |
| BRD-30 | 2.3 | Scaler, Dynamiter, Teamster | 7 | 1 | 6 | S-08 Priestly Bend | Floe | 4 | no | 6 spruce | 26 | 1 | 26 | 26 | 0 |
| BRD-31 | 2.2 | Walking Boss, Scaler | 5 | 4 | 1 | S-05 Umsaskis Narrows | none | 1 | no | 1 spruce | 35 | 1.25 | 43.75 | 44 | 0 |
| BRD-32 | 2.3 | Fiddler, Dynamiter, Walking Boss | 5 | 5 | 1 | S-05 Umsaskis Narrows | Pack | 4 | no | 5 spruce + 1 pine | 27 | 1.25 | 33.75 | 33 | 0 |
| BRD-33 | 2.3 | Cant-Dog Man, Greenhorn, Walking Boss | 3 | 0 | 4 | S-05 Umsaskis Narrows | Skim | 2 | no | none | 18 | 1.25 | 22.5 | 22 | 0 |
| BRD-34 | 2.3 | Cant-Dog Man, Bowman, Cook | 8 | 3 | 1 | S-19 Big Rapid | Floe | 5 | YES | 4 spruce | 29 | 0.5 | 14.5 | 14 | 0 |
| BRD-35 | 2.3 | Boom Tender, Dynamiter, Greenhorn | 8 | 4 | 0 | S-14 Big Black Pitch | Floe | 5 | no | 7 spruce | 22 | 1 | 22 | 22 | 7 |
| BRD-36 | 2.3 | Ice Cutter, Walking Boss, Greenhorn | 12 | 0 | 0 | S-14 Big Black Pitch | Ice-Out | 3 | no | 3 spruce | 18 | 2 | 36 | 36 | 0 |
| BLD-01 | 2.3 | River Boss, Greenhorn, Fiddler | 5 | 4 | 3 | S-01 Round Pond Deadwater | Ice-Out | 2 | no | 2 spruce | 41 | 2 | 82 | 82 | 0 |
| BLD-02 | 2.3 | River Boss, Greenhorn, Cook | 8 | 3 | 1 | S-17 Casey Rips | Ice-Out | 6 | YES | 6 spruce | 25 | 2 | 50 | 50 | 0 |
| BLD-03 | 2.3 | Walking Boss, Greenhorn, Cant-Dog Man | 4 | 5 | 3 | S-02 Musquacook Reach | Open Water | 0 | no | none | 42 | 1.5 | 63 | 63 | 0 |
| BLD-04 | 2.3 | Boom Tender, Cant-Dog Man | 0 | 4 | 0 | S-20 Above the Falls | Pack | 8 | YES | 4 pine | 0 | 0.5 | 0 | 0 | 4 |
| BLD-05 | 2.3 | Walking Boss, Dynamiter, Bowman | 1 | 0 | 1 | S-02 Musquacook Reach | Skim | 0 | no | none | 5 | 1.25 | 6.25 | 6 | 0 |
| BLD-06 | 2.3 | Fiddler, Greenhorn | 2 | 4 | 4 | S-17 Casey Rips | Open Water | 4 | YES | 2 spruce + 2 pine | 30 | 0.5 | 15 | 15 | 0 |
| BLD-07 | 2.3 | Cant-Dog Man, Greenhorn, Scaler | 4 | 4 | 2 | S-17 Casey Rips | Open Water | 4 | YES | 2 spruce | 34 | 0.5 | 17 | 17 | 0 |
| BLD-08 | 2.3 | Scaler, Greenhorn | 2 | 5 | 1 | S-06 Cross Rock | Skim | 2 | no | 2 spruce | 38 | 1 | 38 | 38 | 0 |
| BLD-09 | 2.3 | Boom Tender, Greenhorn | 8 | 2 | 2 | S-18 Eliza Hole | Floe | 6 | YES | 6 spruce | 20 | 0.5 | 10 | 10 | 12 |
| BLD-10 | 2.3 | Greenhorn, River Boss | 4 | 4 | 2 | S-07 Long Lake Thoroughfare | Open Water | 1 | no | 1 spruce | 32 | 1.5 | 48 | 48 | 0 |
| BLD-11 | 2.2 | River Boss, Greenhorn, Boom Tender | 5 | 5 | 2 | S-12 Ramsay Ledges | none | 3 | no | 3 spruce | 35 | 3 | 105 | 105 | 6 |
| BLD-12 | 2.2 | Walking Boss, Cant-Dog Man | 5 | 4 | 3 | S-20 Above the Falls | none | 5 | YES | 4 spruce | 31 | 0.75 | 23.25 | 23 | 0 |
| Grey: 2.2 rules. Green: our own boards. Yellow: BRD-35 depends on a ruling. With the Greenhorn doing nothing it banks \$24; if the engine has him take 2 more logs it banks \$19. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BLD-13 isn't here: it's five boards the console should refuse. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Crate answers**

| Crate answers |   |   |   |   |
|---|---|---|---|---|
| What crate.sim 1000000 should print. |   |   |   |   |
| Tier | Expected | Lowest | Highest | Why |
| Heirloom | 50084 | 49600 | 50600 | 5.0 in 100. 3 in 100 is the chance on any one crate; the guarantee adds the rest. On average an Heirloom comes every 20.0 crates. |
| Common | 685506 | 683800 | 687200 | 70% of the crates that aren't guaranteed Heirlooms |
| Uncommon | 264410 | 262800 | 266100 | 27% of the same |
| How many crates it took to reach each Heirloom |   |   |   |   |
| Crates | Expected | Lowest | Highest | Notes |
| 1 | 1503 | 1350 | 1660 | 3 in 100 straight after an Heirloom. A lucky one starts the count again. |
| 2 | 1457 | 1300 | 1620 | Each line is about 3% smaller than the one before. |
| 3 | 1414 | 1260 | 1570 |   |
| 4 | 1371 | 1220 | 1520 |   |
| 5 | 1330 | 1180 | 1480 |   |
| 6 | 1290 | 1140 | 1440 |   |
| 7 | 1252 | 1110 | 1400 |   |
| 8 | 1214 | 1070 | 1360 |   |
| 9 | 1178 | 1040 | 1320 |   |
| 10 | 1142 | 1000 | 1280 |   |
| 11 | 1108 | 970 | 1250 |   |
| 12 | 1075 | 940 | 1210 |   |
| 13 | 1043 | 910 | 1180 |   |
| 14 | 1011 | 880 | 1140 |   |
| 15 | 981 | 850 | 1110 |   |
| 16 | 951 | 820 | 1080 |   |
| 17 | 923 | 800 | 1050 |   |
| 18 | 895 | 770 | 1020 |   |
| 19 | 868 | 750 | 990 |   |
| 20 | 842 | 720 | 960 |   |
| 21 | 817 | 700 | 940 |   |
| 22 | 793 | 670 | 910 |   |
| 23 | 769 | 650 | 880 |   |
| 24 | 746 | 630 | 860 |   |
| 25 | 723 | 610 | 840 |   |
| 26 | 702 | 590 | 810 |   |
| 27 | 681 | 570 | 790 |   |
| 28 | 660 | 550 | 770 |   |
| 29 | 640 | 530 | 750 | If the big number is here, the guarantee is one crate early. |
| 30 | 20705 | 20400 | 21000 | The guarantee. About 41 in 100 Heirlooms come this way. |
| 31 or more | 0 | 0 | 0 | Any at all is a fault: the guarantee is late or missing. |
| Why not 100 crates each by hand? |   |   |   |   |
| Three people opening 100 each will see about 14 Heirlooms, not 9, when the game is working perfectly. |   |   |   |   |
| Anything from 10 to 19 would be normal. A game set to 2% or 4% by mistake would land in that range about 9 times in 10, so you couldn't tell. |   |   |   |   |
| A million crates takes a minute and can tell 3% from 3.2%. |   |   |   |   |

**Sheet: Effects**

| Effects |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Linh's frames (60 a second) turned into seconds and into frames on Dakota's phone (240 a second). Allow 4 camera frames either way. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Effect | When it plays | Screen % | Colour | Frames on | Frames off | Repeats | Seconds on | Seconds off | Whole effect, s | Flashes a second | Camera frames on | Camera frames off | Shake | How we test it |
| ICE-01 | Skim forms | Ice marker moves to Skim | 35 | pale blue | 40 | 0 | 1 | 0.6667 | 0 | 0.6667 | - | 160 | 0 | no | FX-07 (watch, Steam Deck) |
| ICE-02 | Floe grind | Ice marker moves to Floe | 40 | pale blue | 15 | 15 | 4 | 0.25 | 0.25 | 2 | 2 | 60 | 60 | light | FX-02 (film, Pixel 7a)<br>FX-06 (film, Steam Deck)<br>FX-26 (watch, Pixel 7a)<br>FX-19 (watch, iPad) |
| ICE-03 | Pack locks | Ice marker moves to Pack | 60 | white | 30 | 0 | 1 | 0.5 | 0 | 0.5 | - | 120 | 0 | light | FX-08 (watch, Steam Deck)<br>FX-20 (watch, iPad) |
| ICE-07 | Ice-Out break | Ice marker moves to Ice-Out | 100 | white on dark | 4 | 5 | 6 | 0.0667 | 0.0833 | 0.9 | 6.6667 | 16 | 20 | heavy | FX-01 (film, Steam Deck) |
| ICE-08 | Ice-Out drift | Loops behind Ice-Out space | 15 | pale blue | 90 | 90 | keeps going | 1.5 | 1.5 | loops | - | 360 | 360 | no | FX-09 (watch, Steam Deck) |
| HAU-01 | Rock hit | Each rock that hits the raft | 8 | brown spray | 6 | 18 | 1 | 0.1 | 0.3 | 0.4 | 2.5 | 24 | 72 | light | FX-03 (film, Pixel 7a) |
| HAU-02 | Jam | Raft jams | 45 | grey | 12 | 24 | 2 | 0.2 | 0.4 | 1.2 | 1.6667 | 48 | 96 | heavy | FX-04 (film, Pixel 7a)<br>FX-21 (watch, iPad) |
| HAU-03 | Dynamite | Dynamiter acts | 70 | orange | 8 | 40 | 1 | 0.1333 | 0.6667 | 0.8 | - | 32 | 160 | heavy | FX-10 (watch, Steam Deck)<br>FX-22 (watch, iPad) |
| HAU-04 | Tally count | Numbers count up | 10 | gold text | 3 | 0 | keeps going | 0.05 | 0 | loops | - | 12 | 0 | no | FX-11 (watch, Steam Deck) |
| HAU-05 | Multiplier stamp | Multiplier shown | 12 | red text | 20 | 0 | 1 | 0.3333 | 0 | 0.3333 | - | 80 | 0 | light | FX-12 (watch, Steam Deck) |
| HAU-06 | Banked | Money lands in purse | 10 | gold | 30 | 0 | 1 | 0.5 | 0 | 0.5 | - | 120 | 0 | no | FX-13 (watch, Steam Deck) |
| CRA-01 | Crate lid | Player opens a crate | 30 | lamp yellow | 45 | 0 | 1 | 0.75 | 0 | 0.75 | - | 180 | 0 | no | FX-14 (watch, Steam Deck) |
| CRA-02 | Common reveal | Item shown | 20 | none | 30 | 0 | 1 | 0.5 | 0 | 0.5 | - | 120 | 0 | no | FX-15 (watch, Steam Deck) |
| CRA-03 | Uncommon reveal | Item shown | 40 | lamp yellow | 20 | 40 | 1 | 0.3333 | 0.6667 | 1 | - | 80 | 160 | no | FX-16 (watch, Steam Deck)<br>FX-23 (watch, iPad) |
| CRA-04 | Heirloom reveal | Item shown | 90 | gold | 16 | 24 | 2 | 0.2667 | 0.4 | 1.3333 | 1.5 | 64 | 96 | light | FX-05 (film, Pixel 7a)<br>FX-24 (watch, iPad) |
| DAY-01 | New day | First sign-in after a reset | 50 | dawn fade | 120 | 0 | 1 | 2 | 0 | 2 | - | 480 | 0 | no | FX-17 (watch, Steam Deck)<br>FX-25 (watch, iPad) |
| DAY-02 | Streak saved | Snow Day used | 25 | snow | 60 | 0 | 1 | 1 | 0 | 1 | - | 240 | 0 | no | FX-18 (watch, Steam Deck) |
| ICE-07 new | Ice-Out break, changed | Ice marker moves to Ice-Out | 100 | white on dark | 10 | 20 | 6 | 0.1667 | 0.3333 | 3 | 2 | 40 | 80 | heavy | On rc3, Thursday afternoon (film, Deck and Pixel) |
| Flashes a second is worked out for effects that repeat, and for rock hits, which follow one another. Our limit is 3 in any one second. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ICE-07 is the only one over the limit. Reduced Motion doesn't help: it only turns off the shake. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HAU-04 changes digits 20 times a second, but the background stays still, so it isn't a flash. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wish list**

| Wish list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Selam's nine items at the booking file's times. Planned minutes add up from the Tests tab. |   |   |   |   |   |   |   |
| # | What was asked | How many | Mins each | Asked, mins | What we're doing | Planned, mins | Why |
| - | Install rc2 and walk the menus, 5 devices | 5 | 30 | 150 | All 5 | 150 | Has to be done. |
| 1 | All 36 saved boards on all 5 devices | 180 | 4 | 720 | All 36 once, on the iPad | 144 | The rules engine is the same compiled file on all five. Running it five times tests it once. |
| 2 | Every crew of three (220), one haul each | 220 | 6 | 1320 | 12 built boards and one set of refusals, on the ThinkPad | 78 | Ten of the 220 aren't legal (two Bosses), and order matters, so 220 wouldn't cover it anyway. The 36 already put every legal pair of cards together. The 12 are aimed at rules the 36 can't catch. |
| 3 | 300 crates by hand | 300 | 0.3333 | 100 | Two runs of a million in the simulator, plus nine checks on real accounts | 56 | 300 can't tell 3% from 2% or 4%. See Crate answers. |
| 4 | Daily Drive by hand for all 30 days (with 30 clock moves) | 30 | 27 | 810 | Played by hand twice, on the day that crosses the reset. The other days that matter are done by console. | 233 | 26 of the 30 days are the same day again. The ones that aren't: the first, a late finish, March 8 and the last. |
| 5 | Daily Drive with the phone in the wrong time zone | 1 | 4 | 4 | Yes, on the Pixel, and with the wrong time as well | 8 | The server works out the time, so one device is enough. |
| 6 | Every effect on every device (17 x 5), filmed | 85 | 20 | 1700 | 5 effects filmed (6 films), 12 watched on the Deck, 7 big ones watched again on the iPad, one Reduced Motion check | 225 | One renderer. What can differ is refresh rate (so one 60 Hz and one 90 Hz screen) and shape. |
| 7 | Sleep and wake on all 5 | 5 | 8 | 40 | Grown: 5 checks on each device, 25 in all, each done twice | 200 | Different code on every system, and 12 tickets: 9 lost hauls, 3 paid twice. It depends on the moment, so one check each isn't enough. |
| 8 | 2.2 save into rc2 on all 5 | 5 | 25 | 125 | All 5, and one played to the end | 155 | We've promised it, and a lost save can't be given back. |
| 9 | One whole game on each device | 5 | 45 | 225 | All 5: three by Wednesday night, two on Thursday | 225 | The only test where the ice moves by itself. |
| - | Check the staging clock, wipe staging | 0 | 0 | 0 | Twice | 10 | The wipe runs by itself for 45 minutes. |
|   | Minutes |   |   | 5194 |   | 1484 |   |
|   | Hours |   |   | 86.5667 |   | 24.7333 |   |
|   | Hours we have before rc3 |   |   | 35.5 |   | 35.5 | 26.5 of them before Wednesday night, when the list for rc3 closes. |
