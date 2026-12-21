# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OTG-TS-07\_Test\_Spec\_Template.xlsx

[Open the file](inputs/OTG-TS-07_Test_Spec_Template.xlsx) · Excel workbook, 10 KB

**Sheet: Read Me**

| Owyhee Test Group: Test Specification Template |   |
|---|---|
| Form OTG-TS-07, rev E, March 2026. Boise, ID |   |
| How we use this | The Test Cases sheet is imported into our tracker as it stands. Please keep the sheet names and column headings. Add as many rows as you need. |
| Who reads it | Our bench testers. They know cabinets well but have not seen your game, and they work from the case alone, without the design document open. |
| One row, one check | Each row gets a single PASS or FAIL. If half of it could pass and half fail, split it. |
| Case ID | Project code, section letters, three digits. Example: XYZ-PAY-014. IDs stay fixed once testing starts. |
| Design ref | The rule number in your design document. More than one is fine, separated by commas. |
| Priority | P1: wrong payout, lost tickets or credits, crash or stuck cabinet.   P2: a rule, timer or setting is wrong but payout is right.   P3: text, art, sound, lights. |
| Cabinet | A, B or Either. List the cabinets on the Cover. |
| Config | A set from the Config Sets sheet. Testers load the set before the case, so we like cases with the same set kept together. |
| Expected result | What the tester will see, count or read in the log, with the number. |
| Est. min | Minutes to set up, run and write down the result. We schedule from this column. |
| Order | Testers run the sheet top to bottom, so put it in the order you want it run. |
| Grey columns | Ours. Leave them empty. |
| Coverage | One row per rule in the design document, with the cases that cover it. If a rule is not tested in this pass, say so and say why. |
| Example row, from another client’s game (released) |   |
| Case ID | PPD-TMR-006 |
| Section | Timers |
| Design ref | T-12 |
| Title | Puck timer adds time for a bank shot |
| Priority | P2 |
| Cabinet | Either |
| Config | C1 |
| Preconditions | ATTRACT, 1 credit in |
| Steps | 1. Press START.<br>2. At 20 on the clock, score with one bank off the left rail. |
| Expected result | Clock jumps from its current value up by exactly 5 and BANK +5 shows. |
| Est. min | 3 |

**Sheet: Cover**

- Cover
- Client
- Game / project code
- Feature under test
- Build under test
- Spec version and date
- Written by
- Design documents used
- In scope
- Not in scope (and why)
- Known issues: do not log
- Cabinets and equipment
- Tools and debug keys testers need
- What must pass before sign-off
- Case count (P1 / P2 / P3)
- Total est. hours
- Questions to

**Sheet: Config Sets**

| Config sets |   |   |   |   |
|---|---|---|---|---|
| C0 is always factory defaults. |   |   |   |   |
| Set | Name | Settings changed from default | Cabinet | How to load it |
| C0 |   |   |   |   |

**Sheet: Test Cases**

| Case ID | Section | Design ref | Title | Priority | Cabinet | Config | Preconditions | Steps | Expected result | Est. min | Result | Tester / date | Bug ID | Tester notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Coverage**

| Coverage |   |   |   |
|---|---|---|---|
| Design ref | Rule, in a few words | Case IDs | If not tested, why |

## SRH\_0.9.4-qa\_build\_notes.txt

[Open the file](inputs/SRH_0.9.4-qa_build_notes.txt) · text, 3 KB

```
SNAKE RIVER HAUL   build 0.9.4-qa
Blue Lakes Arcade Works, Twin Falls
Kwame Butler, Tue 8 Dec 2026
=====================================================================

This build went out on both bench cabinets (shipped to OTG Wed 9 Dec).

CABINETS
  Cab A  ser. SRH-P03   ticket dispenser, Payout Device = Tickets
                        ships with 3 packs of 2,000 tickets
  Cab B  ser. SRH-P05   card reader, Payout Device = Card
                        reader is run by the small laptop in the box. It
                        lists every transaction number and amount it gets.
                        Pull the blue cable to cut the link.
  Both: bonus page at defaults, jackpot 500, price 1 credit, Game Volume 6.
  Power switch is the rocker at the lower back. Boot to ATTRACT is 35 s.

CREDITS
  Paid credit:     trip the coin switch by hand (A), tap a test card (B)
  Service credit:  F9

NEW SINCE 0.9.3
  - Sturgeon Bonus complete: tags, reel-in, wheel, jackpot, payout
  - Carryover and Continue countdown
  - Power-loss recovery (design section 8)
  - Service menu page 4
  - Core fishing is unchanged since 0.9.1, which OTG passed in November

NOT IN THIS BUILD
  - Linked jackpot between cabinets (menu page 5 is greyed out)
  - Amusement Only mode, no tickets (greyed out)
  - Spanish text

KNOWN ISSUES, no need to report
  KI-118  wheel_bed music is a placeholder
  KI-121  sturgeon tail pokes through the boat rail in BONUS_INTRO
  KI-124  attract movie still shows the old logo
  KI-127  F10 overlay sits on top of the jackpot bar. Turn it off to
          read the bar.

TEST KEYS (USB keyboard, port inside the coin door; QA builds only)
  F1         key list
  F2         set score to any whole number (PLAY only)
  F3         land a tagged trout right now: +1 tag, +100 points
             (ignores the spawn limit)
  Shift+F3   hook a tagged trout and hold it on the line
             press Shift+F3 again = land it,  Ctrl+F3 = it breaks off
  F4         one full forward crank turn (REEL only)
  F5         choose the wedge, 1 to 12, for the next spin only
  F6         set jackpot, anywhere from Jackpot Base to the cap
             (ATTRACT only)
  F7         auto-spin: type how many. Draws from the real wheel weights,
             writes spins.csv (spin no., wedge), pays nothing and leaves
             the jackpot alone. 10,000 spins takes about 2 minutes.
             (ATTRACT only)
  F8         set game clock to 5.0 s (PLAY only)
  F9         service credit
  F10        overlay on/off: state, score, tags, haul %, jackpot,
             tickets owed, timer to 0.1 s
  F11        copy events.csv and spins.csv to the USB stick

EVENT LOG
  events.csv, one line per event, clock to 0.001 s, survives power off.
  A two-game sample is in SRH_sample_event_log.csv.
  Columns: time, state, event, detail, score, tags, jackpot, owed, credits
  Events:  BOOT  CREDIT  GAME_START  TAG_SPAWN  HOOK  LAND  BREAK_OFF
           CLOCK_ZERO  GAME_END  BONUS_START  REEL_START  CRANK_TURN
           SLACK_START  REEL_LANDED  REEL_FAILED  WHEEL_READY  SPIN_START
           SPIN_STOP  PAYOUT  TICKET_OUT  CARD_SEND  CARD_ACK
           PAYOUT_DONE  COUNTDOWN_START  COUNTDOWN_END  FAULT
           FAULT_CLEAR  MENU_SAVE  ATTRACT
  Owed is paper tickets on A and card points on B.

Questions: kwame.butler@bluelakesarcadeworks.com
```

## SRH\_Sturgeon\_Bonus\_Design\_v1.6.docx

[Open the file](inputs/SRH_Sturgeon_Bonus_Design_v1.6.docx) · Word document, 114 KB

Feature design, Snake River Haul. Owner: Laura Patel. Cabinet software: Kwame Butler. Art: Carmen Wood. Hardware: Anthony Knight. Producer: Astrid Grant.

| **Ver** | **Date**    | **By**  | **Change**                                                               |
|---------|-------------|---------|--------------------------------------------------------------------------|
| 1.0     | 17 Aug 2026 | LP      | First draft: tags, reel-in, wheel.                                       |
| 1.2     | 9 Sep 2026  | LP      | Jackpot grows per paid game. Cap added.                                  |
| 1.3     | 24 Sep 2026 | LP      | Tag Carryover and the Continue countdown.                                |
| 1.4     | 12 Oct 2026 | LP / KB | Section 8, power loss, written after the Jerome bench visit.             |
| 1.5     | 26 Oct 2026 | LP      | Consolation raised from 5 to 10 tickets. Hard reel-in eased to 20 turns. |
| 1.6     | 2 Nov 2026  | LP / CW | Screens updated. Rules numbered SB-x.y. Matches build 0.9.4.             |

#### 1. Overview

Snake River Haul is a one-player video redemption cabinet. The player fishes with a rod handle, a crank and one lit CAST button. A game lasts 40 seconds. Fish score points and points pay tickets.

Some fish carry a yellow tag. Three tags earn the Sturgeon Round: crank the big fish in before time runs out, then spin a wheel for tickets or the jackpot. This document covers the tags, the round, the wheel, the jackpot, the payout and the operator settings that touch them. Casting and fish behaviour are in the Core Fishing document.

**SB-1.1** Tables and default values are in SRH_bonus_tuning_0.9.4.xlsx. Screen layouts are in SRH_bonus_screens_v1.6.png.

**SB-1.2** Every timer in this document is right if it is within 0.2 s of the stated time on the log clock.

#### 2. Flow

(picture)

Figure 1. Game states. State names are the ones used in the overlay and the event log.

#### 3. Tags

**SB-3.1** Landing a tagged fish fills one slot of the Tag Meter, which has 3 slots. The fish scores its normal points too.

**SB-3.2** No more than 4 tagged fish appear in one game, and none in the first 5.0 s.

**SB-3.3** A tagged fish that breaks off gives no tag and no points.

**SB-3.4** With the meter full, each further tagged fish pays 250 extra points on top of its normal points. The meter stays at 3.

**SB-3.5** Last cast. At clock 0.0 no new fish can be hooked. A fish already on the line can still be landed for 3.0 s and counts in full for points and tags. The game ends when that fish is landed, breaks off or runs out of time. With nothing on the line the game ends at 0.0.

**SB-3.6** Carryover ON: if the player ends a game with 1 or 2 tags, KEEP YOUR TAGS! PLAY AGAIN and a 10.0 s countdown appear when the payout finishes. A game started before it runs out begins with those tags. At zero the meter empties and the cabinet goes to ATTRACT.

**SB-3.7** Carryover OFF: the meter empties at game end and there is no countdown.

**SB-3.8** Tags can carry through any number of games. A full meter is always used by the Sturgeon Round and leaves the meter empty.

#### 4. Sturgeon Round

**SB-4.1** If the meter is full when the game ends, the round starts. If not, the game goes straight to payout.

**SB-4.2** Intro: SHE'S ON! for 2.0 s. The crank does nothing during the intro.

**SB-4.3** Reel-in: 8.0 s on the timer. The Haul bar starts at 0%. Each full forward turn of the crank adds the amount set by Reel Difficulty: Easy 10%, Normal 6.25%, Hard 5%. Turning backward adds nothing.

**SB-4.4** Slack: if the crank stops for more than 0.5 s, the bar falls at 10% per second until the crank moves again. It never goes below 0%.

**SB-4.5** The bar reaching 100% at or before 8.0 s lands the sturgeon. The round ends at once and the wheel appears.

**SB-4.6** If time runs out first: SHE GOT AWAY! for 2.0 s and 10 bonus tickets. No wheel.

#### 5. Wheel

**SB-5.1** The wheel has 12 wedges in the order on the Wheel sheet, clockwise, with wedge 1 under the pointer at the start.

**SB-5.2** CAST flashes and PRESS TO SPIN shows. If the player does not press within 5.0 s the wheel spins by itself.

**SB-5.3** The result is drawn by weight at the moment the spin starts and saved before the wheel moves.

**SB-5.4** The spin lasts 4.0 s. Pressing CAST during the spin does nothing. The result is held on screen for 2.0 s.

**SB-5.5** The wedge under the pointer is the wedge that is paid.

**SB-5.6** Ticket wedges show the number the player will really get, so they are already scaled by Payout %. The jackpot wedge shows JACKPOT and the hub shows its value.

#### 6. Jackpot

**SB-6.1** The jackpot starts at Jackpot Base. Each paid game adds Jackpot Increment when the game starts. Service credits add nothing.

**SB-6.2** The cap is 2 x Jackpot Base. An increment that would pass the cap stops at the cap.

**SB-6.3** A win pays the value on the hub, which includes the winning game’s own increment.

**SB-6.4** After a win the jackpot goes back to Jackpot Base. The bar at the top of the screen changes when PAYOUT starts.

**SB-6.5** The jackpot is never scaled by Payout %.

**SB-6.6** Changing Jackpot Base sets the jackpot to the new base when the menu is saved. Changing Jackpot Increment leaves the current value alone.

#### 7. Payout

**SB-7.1** Catch tickets: look up the final score on the CatchTickets sheet, multiply by Payout %, and round to the nearest whole ticket. Exact halves round up.

**SB-7.2** If the catch line is then below Minimum Tickets, it is raised to Minimum Tickets.

**SB-7.3** Bonus tickets: wheel wedges and the 10-ticket consolation are multiplied by Payout % and rounded the same way, separately from the catch line. Minimum Tickets does not apply to this line.

**SB-7.4** Total = catch line + bonus line. The payout screen shows all three. It is up for 1.5 s before the first ticket. With no bonus the bonus line shows 0.

**SB-7.5** Ticket Value 2 means each paper ticket is worth two. The cabinet prints half the total, rounded up. The payout screen still shows the full total, and TICKETS LEFT TO PRINT shows the paper count.

**SB-7.6** Card cabinets send the full total as one transaction and ignore Ticket Value.

**SB-7.7** CAST is locked until the payout finishes. Credits put in meanwhile are kept.

**SB-7.8** A total of 0 skips the dispenser and the card. The screen stays 1.5 s and the game moves on.

**SB-7.9** Paper tickets: if no ticket passes the sensor for 3.0 s while tickets are owed, the cabinet shows TICKETS OUT - CALL ATTENDANT (E04) and stops the motor. After a refill, pressing SERVICE pays what is still owed.

**SB-7.10** Card: if the reader does not answer in 5.0 s, the same transaction is sent again, up to 3 sends in all. After the third, CARD ERROR - CALL ATTENDANT (E11). Pressing SERVICE sends the same transaction number again. The card is credited once.

Worked example, default settings: 2,350 points pays 9 catch tickets. A 30 wedge makes the total 39. At Payout 125% the same game pays 11 + 38 = 49, and with Ticket Value 2 the dispenser prints 25.

#### 8. Power loss

**SB-8.1** These survive a power cut at any time: jackpot, operator settings, credits, tickets owed and a drawn wheel result. Tags do not.

**SB-8.2** Cut during PLAY or LASTCAST: the game is lost. No tickets and no credit back. The jackpot keeps that game’s increment.

**SB-8.3** Cut during BONUS_INTRO, REEL or GOTAWAY: after boot the cabinet pays the catch tickets plus the consolation.

**SB-8.4** Cut during WHEEL_WAIT: after boot the wheel comes back with a fresh 5.0 s timer.

**SB-8.5** Cut during SPIN or JACKPOT: after boot the cabinet goes to PAYOUT and pays the catch tickets plus the result already drawn. The wheel does not spin again.

**SB-8.6** Cut during PAYOUT: after boot the cabinet pays only what is still owed. A ticket that is moving when the power goes may count either way, so the total may be off by 1. On a card cabinet the same transaction number is used.

**SB-8.7** Cut during CONTINUE: the cabinet boots to ATTRACT with an empty meter.

#### 9. Look and sound

**SB-9.1** A tag landing fills its slot yellow with a 0.5 s pop and the tag_ding sound. On the third, the STURGEON BONUS! banner shows and the marquee goes from steady blue to a yellow chase.

**SB-9.2** Jackpot win: JACKPOT!, coin shower, jackpot_horns and rainbow marquee for 6.0 s. It cannot be skipped.

**SB-9.3** Nothing on the screen or marquee flashes more than 3 times in any one second. The rainbow marquee is set to 2.5 flashes per second.

**SB-9.4** All bonus sounds follow the Game Volume setting. At 0 they are silent.

#### 10. Operator settings

These are on page 4 of the service menu, BONUS AND TICKETS. Ranges and defaults are on the OperatorMenu sheet.

**SB-10.1** The menu opens only from ATTRACT. SERVICE does nothing during a game, except to clear E04 and E11.

**SB-10.2** Values stop at the ends of their range. They do not wrap around.

**SB-10.3** Saved changes take effect from the next game and survive power off.

**SB-10.4** FACTORY RESET puts page 4 back to defaults and sets the jackpot to 500.

## SRH\_bonus\_screens\_v1.6.png

[Open the file](inputs/SRH_bonus_screens_v1.6.png) · picture, 175 KB

Picture, 2240 x 1330 pixels (175 KB).

## SRH\_bonus\_tuning\_0.9.4.xlsx

[Open the file](inputs/SRH_bonus_tuning_0.9.4.xlsx) · Excel workbook, 11 KB

**Sheet: Fish**

| Fish table |   |   |   |   |
|---|---|---|---|---|
| A tagged fish scores the same as an untagged one. With the Tag Meter full it pays +250 extra (SB-3.4). |   |   |   |   |
| fish\_id | Name | Points | Can be tagged | Spawn share % |
| carp | Common Carp | 50 | N | 22 |
| trout | Rainbow Trout | 100 | Y | 28 |
| bass | Smallmouth Bass | 150 | Y | 24 |
| channel | Channel Catfish | 250 | Y | 16 |
| cutthroat | Cutthroat Trout | 400 | N | 8 |
| flathead | Flathead Catfish | 600 | N | 2 |

**Sheet: CatchTickets**

| Score to catch tickets |   |   |   |
|---|---|---|---|
| Before Payout % and Minimum Tickets (SB-7.1, 7.2). |   |   |   |
| Band | Score from | Score to | Tickets at 100% |
| 1 | 0 | 499 | 0 |
| 2 | 500 | 999 | 4 |
| 3 | 1000 | 1999 | 6 |
| 4 | 2000 | 2999 | 9 |
| 5 | 3000 | 4499 | 13 |
| 6 | 4500 | 5999 | 18 |
| 7 | 6000 | and up | 25 |

**Sheet: Wheel**

| Wheel wedges, clockwise from the pointer |   |   |
|---|---|---|
| Chance = weight / total weight. |   |   |
| Wedge | Face at 100% | Weight |
| 1 | JACKPOT | 10 |
| 2 | 20 | 130 |
| 3 | 30 | 85 |
| 4 | 50 | 65 |
| 5 | 20 | 130 |
| 6 | 30 | 85 |
| 7 | 100 | 35 |
| 8 | 20 | 130 |
| 9 | 50 | 65 |
| 10 | 30 | 85 |
| 11 | 20 | 130 |
| 12 | 75 | 50 |
| Total |   | 1000 |

**Sheet: Timers**

| Timers and rates |   |   |   |
|---|---|---|---|
| key | Value | Unit | Rule |
| play\_clock | 40 | s | Core |
| last\_cast | 3 | s | SB-3.5 |
| tag\_first\_spawn | 5 | s | SB-3.2 |
| tag\_max\_per\_game | 4 | fish | SB-3.2 |
| continue | 10 | s | SB-3.6 |
| bonus\_intro | 2 | s | SB-4.2 |
| reel\_clock | 8 | s | SB-4.3 |
| reel\_slack\_delay | 0.5 | s | SB-4.4 |
| reel\_slack\_rate | 10 | % per s | SB-4.4 |
| reel\_add\_easy | 10 | % per turn | SB-4.3 |
| reel\_add\_normal | 6.25 | % per turn | SB-4.3 |
| reel\_add\_hard | 5 | % per turn | SB-4.3 |
| gotaway | 2 | s | SB-4.6 |
| consolation | 10 | tickets | SB-4.6 |
| wheel\_autospin | 5 | s | SB-5.2 |
| wheel\_spin | 4 | s | SB-5.4 |
| wheel\_hold | 2 | s | SB-5.4 |
| jackpot\_show | 6 | s | SB-9.2 |
| payout\_screen | 1.5 | s | SB-7.4 |
| ticket\_rate | 8 | tickets per s | hardware |
| ticket\_jam\_time | 3 | s | SB-7.9 |
| card\_timeout | 5 | s | SB-7.10 |
| card\_sends\_max | 3 | sends | SB-7.10 |
| marquee\_rainbow | 2.5 | flashes per s | SB-9.3 |

**Sheet: OperatorMenu**

| Service menu page 4: BONUS AND TICKETS |   |   |   |   |   |
|---|---|---|---|---|---|
| Game Volume (0 to 10, default 6) and Payout Device (Tickets, Card) are on page 1. |   |   |   |   |   |
| Line | Setting | Allowed values | Step | Default | Rule |
| 1 | Payout % | 50, 75, 100, 125, 150 | 25 | 100 | SB-7.1, 7.3 |
| 2 | Minimum Tickets | 0 to 5 | 1 | 2 | SB-7.2 |
| 3 | Ticket Value | 1 or 2 | 1 | 1 | SB-7.5 |
| 4 | Jackpot Base | 250 to 1000 | 50 | 500 | SB-6.1, 6.2, 6.6 |
| 5 | Jackpot Increment | 0 to 5 | 1 | 1 | SB-6.1 |
| 6 | Reel Difficulty | Easy, Normal, Hard | - | Normal | SB-4.3 |
| 7 | Tag Carryover | ON, OFF | - | ON | SB-3.6, 3.7 |
| 8 | FACTORY RESET | YES, NO | - | NO | SB-10.4 |

**Sheet: TextAndSound**

| On-screen text and sounds |   |   |   |
|---|---|---|---|
| State | Text on screen | Sound | Marquee |
| ATTRACT | INSERT CREDIT / PRESS CAST | attract\_loop (every 3rd cycle) | steady blue |
| PLAY, tag landed | (none) | tag\_ding | steady blue |
| PLAY, third tag | STURGEON BONUS! | tag\_ding, then bonus\_ready | yellow chase |
| BONUS\_INTRO | SHE'S ON! | drum\_roll | yellow chase |
| REEL | CRANK! | reel\_loop, pitch rises with the bar | yellow chase |
| GOTAWAY | SHE GOT AWAY! | splash\_away | steady blue |
| WHEEL\_WAIT | PRESS TO SPIN | wheel\_bed | yellow chase |
| SPIN | (none) | wheel\_tick | yellow chase |
| JACKPOT | JACKPOT! | jackpot\_horns | rainbow |
| PAYOUT | NICE HAUL! | ticket\_count | steady blue |
| CONTINUE | KEEP YOUR TAGS! PLAY AGAIN | countdown\_tick | steady blue |
| FAULT E04 | TICKETS OUT - CALL ATTENDANT | alarm\_soft (every 10 s) | steady red |
| FAULT E11 | CARD ERROR - CALL ATTENDANT | alarm\_soft (every 10 s) | steady red |

## SRH\_sample\_event\_log.csv

[Open the file](inputs/SRH_sample_event_log.csv) · CSV table, 7 KB

| time | state | event | detail | score | tags | jackpot | owed | credits |
|---|---|---|---|---|---|---|---|---|
| 14:06:11.250 | ATTRACT | BOOT | 0.9.4-qa; device Tickets; settings default | 0 | 0 | 512 | 0 | 0 |
| 14:06:32.650 | ATTRACT | CREDIT | paid | 0 | 0 | 512 | 0 | 1 |
| 14:06:35.850 | PLAY | GAME\_START | paid; tags carried 0 | 0 | 0 | 513 | 0 | 0 |
| 14:06:38.723 | PLAY | HOOK | trout | 0 | 0 | 513 | 0 | 0 |
| 14:06:39.875 | PLAY | LAND | trout +100 | 100 | 0 | 513 | 0 | 0 |
| 14:06:41.590 | PLAY | HOOK | carp | 100 | 0 | 513 | 0 | 0 |
| 14:06:42.936 | PLAY | LAND | carp +50 | 150 | 0 | 513 | 0 | 0 |
| 14:06:44.257 | PLAY | TAG\_SPAWN | bass | 150 | 0 | 513 | 0 | 0 |
| 14:06:45.699 | PLAY | HOOK | bass tagged | 150 | 0 | 513 | 0 | 0 |
| 14:06:47.040 | PLAY | LAND | bass tagged +150 | 300 | 1 | 513 | 0 | 0 |
| 14:06:49.164 | PLAY | HOOK | channel | 300 | 1 | 513 | 0 | 0 |
| 14:06:50.517 | PLAY | LAND | channel +250 | 550 | 1 | 513 | 0 | 0 |
| 14:06:52.430 | PLAY | HOOK | trout | 550 | 1 | 513 | 0 | 0 |
| 14:06:53.354 | PLAY | LAND | trout +100 | 650 | 1 | 513 | 0 | 0 |
| 14:06:54.957 | PLAY | HOOK | bass | 650 | 1 | 513 | 0 | 0 |
| 14:06:56.437 | PLAY | LAND | bass +150 | 800 | 1 | 513 | 0 | 0 |
| 14:06:58.430 | PLAY | HOOK | cutthroat | 800 | 1 | 513 | 0 | 0 |
| 14:06:59.441 | PLAY | BREAK\_OFF | cutthroat | 800 | 1 | 513 | 0 | 0 |
| 14:07:00.569 | PLAY | TAG\_SPAWN | trout | 800 | 1 | 513 | 0 | 0 |
| 14:07:01.786 | PLAY | HOOK | trout tagged | 800 | 1 | 513 | 0 | 0 |
| 14:07:02.859 | PLAY | LAND | trout tagged +100 | 900 | 2 | 513 | 0 | 0 |
| 14:07:05.183 | PLAY | HOOK | channel | 900 | 2 | 513 | 0 | 0 |
| 14:07:06.479 | PLAY | LAND | channel +250 | 1150 | 2 | 513 | 0 | 0 |
| 14:07:08.030 | PLAY | HOOK | bass | 1150 | 2 | 513 | 0 | 0 |
| 14:07:09.376 | PLAY | LAND | bass +150 | 1300 | 2 | 513 | 0 | 0 |
| 14:07:10.784 | PLAY | HOOK | trout | 1300 | 2 | 513 | 0 | 0 |
| 14:07:11.910 | PLAY | LAND | trout +100 | 1400 | 2 | 513 | 0 | 0 |
| 14:07:13.195 | PLAY | HOOK | cutthroat | 1400 | 2 | 513 | 0 | 0 |
| 14:07:14.305 | PLAY | LAND | cutthroat +400 | 1800 | 2 | 513 | 0 | 0 |
| 14:07:15.854 | LASTCAST | CLOCK\_ZERO |   | 1800 | 2 | 513 | 0 | 0 |
| 14:07:15.854 | LASTCAST | GAME\_END | score 1800 | 1800 | 2 | 513 | 0 | 0 |
| 14:07:15.854 | PAYOUT | PAYOUT | catch 6; bonus 0; total 6; print 6 | 1800 | 2 | 513 | 6 | 0 |
| 14:07:17.479 | PAYOUT | TICKET\_OUT | 1 of 6 | 1800 | 2 | 513 | 5 | 0 |
| 14:07:17.603 | PAYOUT | TICKET\_OUT | 2 of 6 | 1800 | 2 | 513 | 4 | 0 |
| 14:07:17.730 | PAYOUT | TICKET\_OUT | 3 of 6 | 1800 | 2 | 513 | 3 | 0 |
| 14:07:17.854 | PAYOUT | TICKET\_OUT | 4 of 6 | 1800 | 2 | 513 | 2 | 0 |
| 14:07:17.979 | PAYOUT | TICKET\_OUT | 5 of 6 | 1800 | 2 | 513 | 1 | 0 |
| 14:07:18.106 | PAYOUT | TICKET\_OUT | 6 of 6 | 1800 | 2 | 513 | 0 | 0 |
| 14:07:18.206 | PAYOUT | PAYOUT\_DONE |   | 1800 | 2 | 513 | 0 | 0 |
| 14:07:18.206 | CONTINUE | COUNTDOWN\_START | 10.0 | 1800 | 2 | 513 | 0 | 0 |
| 14:07:22.506 | CONTINUE | CREDIT | service | 1800 | 2 | 513 | 0 | 1 |
| 14:07:23.606 | PLAY | GAME\_START | service; tags carried 2 | 0 | 2 | 513 | 0 | 0 |
| 14:07:26.145 | PLAY | HOOK | cutthroat | 0 | 2 | 513 | 0 | 0 |
| 14:07:27.580 | PLAY | LAND | cutthroat +400 | 400 | 2 | 513 | 0 | 0 |
| 14:07:29.227 | PLAY | HOOK | bass | 400 | 2 | 513 | 0 | 0 |
| 14:07:30.696 | PLAY | LAND | bass +150 | 550 | 2 | 513 | 0 | 0 |
| 14:07:32.327 | PLAY | HOOK | channel | 550 | 2 | 513 | 0 | 0 |
| 14:07:33.640 | PLAY | LAND | channel +250 | 800 | 2 | 513 | 0 | 0 |
| 14:07:36.156 | PLAY | HOOK | channel | 800 | 2 | 513 | 0 | 0 |
| 14:07:37.139 | PLAY | LAND | channel +250 | 1050 | 2 | 513 | 0 | 0 |
| 14:07:39.596 | PLAY | HOOK | trout | 1050 | 2 | 513 | 0 | 0 |
| 14:07:40.700 | PLAY | LAND | trout +100 | 1150 | 2 | 513 | 0 | 0 |
| 14:07:42.679 | PLAY | HOOK | bass | 1150 | 2 | 513 | 0 | 0 |
| 14:07:43.783 | PLAY | LAND | bass +150 | 1300 | 2 | 513 | 0 | 0 |
| 14:07:45.214 | PLAY | HOOK | cutthroat | 1300 | 2 | 513 | 0 | 0 |
| 14:07:46.797 | PLAY | LAND | cutthroat +400 | 1700 | 2 | 513 | 0 | 0 |
| 14:07:48.486 | PLAY | HOOK | channel | 1700 | 2 | 513 | 0 | 0 |
| 14:07:49.752 | PLAY | LAND | channel +250 | 1950 | 2 | 513 | 0 | 0 |
| 14:07:51.259 | PLAY | HOOK | carp | 1950 | 2 | 513 | 0 | 0 |

… (76 more rows in the original file)
