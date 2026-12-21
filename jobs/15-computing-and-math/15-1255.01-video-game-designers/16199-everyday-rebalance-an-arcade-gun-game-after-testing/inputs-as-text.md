# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FL-DS-014\_RevF\_Play\_Tuning\_Standard.docx

[Open the file](inputs/FL-DS-014_RevF_Play_Tuning_Standard.docx) · Word document, 40 KB

#### Design Standard FL-DS-014: Play Tuning for Video Gun Cabinets

| Owner                       | Approved                  | Issued                            | Applies to                                           |
|-----------------------------|---------------------------|-----------------------------------|------------------------------------------------------|
| D. Knight, Game Development | W. Carpenter, Engineering | 12 January 2026 (replaces Rev. E) | All one- and two-seat gun titles at factory settings |

##### 1. Purpose

A gun cabinet earns when a first credit feels fair and ends at a point where the player wants to pay to go on. This standard sets the figures a build must meet before it goes back to a location test, and the method for estimating them from the tuning file.

##### 2. Targets

All targets are for the factory setting: 5 life, \$1.50 start, \$1.00 continue. The projected targets are estimated with section 3. The measured targets are read from the next location test and are not projected.

[TABLE]

##### 3. Estimating method

**3.1 Attacks per enemy.** Attacks per enemy = time alive ÷ (wind-up + interval). Start from the time alive measured in the location test. If HP changes, keep the first 1.2 seconds, which is the time taken to spot and aim, and scale the rest in proportion to HP.

**3.2 Life lost.** Life lost to an enemy type in a stage = number spawned × attacks per enemy × chance to land (Table A, by wind-up) × damage. Use Table A and not the landed rate from the location test. By Stage 3 only the better players are left, so the test rate runs low for the average player. Add up all the regular enemies and the boss for the stage total.

**3.3 Bosses.** Fight length = boss HP ÷ the rate at which players remove boss HP. Take that rate from the location test: HP in the tested build ÷ measured fight length, averaged over the bosses. Attacks = fight length ÷ (wind-up + interval).

**3.4 Share alive and play time.** Add the stage totals to get the running total of life lost, and read the share of first credits still alive from Table B, interpolating. Stage length = rail seconds for all waves + boss fight length. Average play time = the sum over the five stages of stage length × the average of the share alive at the start and at the end of the stage.

**3.5 Two-player games.** Work per seat. Enemies per seat = each slot count × spawn_mult_2p, rounded up, then halved. Use the two-player time alive. It may be taken as unchanged when the multiplier moves by 0.5 or less. The boss attacks both seats at once, so each seat takes every boss attack. Boss HP is multiplied by boss_hp_mult_2p, and the rate of HP removal is the one measured in two-player fights.

**3.6 Pick-up guns.** Strength = damage × shots per second × hit rate × targets per hit, divided by the same figure for the standard gun. Hold time = ammo ÷ shots per second. Pick-ups are in use for a small part of a game, so leave them out of the life-lost estimate.

On the last four titles this method came within 6% of measured first-credit time. A baseline run on the tested build should be shown beside the measured figures before any value is changed.

##### 4. Reference tables

**Table A. Chance that an attack lands on an average player, by wind-up** (reaction bench, 212 players, two family entertainment centers, 2024-25; interpolate between rows)

| Wind-up (s) | Lands | Wind-up (s) | Lands |
|-------------|-------|-------------|-------|
| 0.40        | 48.0% | 1.00        | 14.0% |
| 0.50        | 40.0% | 1.10        | 11.5% |
| 0.60        | 33.0% | 1.20        | 9.5%  |
| 0.70        | 26.5% | 1.40        | 7.0%  |
| 0.80        | 21.0% | 1.60        | 5.0%  |
| 0.90        | 17.0% |             |       |

**Table B. Share of first credits still alive, by running total of life lost** (5-life start, average-player basis; interpolate between rows)

| Life lost | Alive  | Life lost | Alive | Life lost | Alive |
|-----------|--------|-----------|-------|-----------|-------|
| 0.0       | 100.0% | 7.5       | 22.7% | 15.0      | 1.9%  |
| 0.5       | 100.0% | 8.0       | 19.3% | 15.5      | 1.7%  |
| 1.0       | 99.3%  | 8.5       | 16.4% | 16.0      | 1.4%  |
| 1.5       | 97.1%  | 9.0       | 13.9% | 16.5      | 1.2%  |
| 2.0       | 92.8%  | 9.5       | 11.8% | 17.0      | 1.0%  |
| 2.5       | 86.9%  | 10.0      | 10.0% | 17.5      | 0.9%  |
| 3.0       | 79.7%  | 10.5      | 8.4%  | 18.0      | 0.8%  |
| 3.5       | 71.8%  | 11.0      | 7.2%  | 18.5      | 0.6%  |
| 4.0       | 63.9%  | 11.5      | 6.1%  | 19.0      | 0.6%  |
| 4.5       | 56.2%  | 12.0      | 5.1%  | 19.5      | 0.5%  |
| 5.0       | 48.9%  | 12.5      | 4.4%  | 20.0      | 0.4%  |
| 5.5       | 42.4%  | 13.0      | 3.7%  | 20.5      | 0.4%  |
| 6.0       | 36.4%  | 13.5      | 3.1%  | 21.0      | 0.3%  |
| 6.5       | 31.2%  | 14.0      | 2.7%  | 21.5      | 0.3%  |
| 7.0       | 26.7%  | 14.5      | 2.3%  | 22.0      | 0.2%  |

##### 5. Rules for a tuning pass

1.  Change no more than 16 values in one build, so that the next test can be read. A count, a wind-up, a multiplier and so on are one value each.

2.  Move wind-up in steps of 0.05 second, interval and multipliers in steps of 0.1, weapon damage in steps of 0.5, shots per second in steps of 0.1. HP, counts and ammo are whole numbers.

3.  Stay within the minimum and maximum in the tuning file.

4.  Correct the cause before the symptom. A stage that is too hard because one tell is too short is corrected at the tell, not by thinning the stage.

5.  Enter every changed value in the History tab in the usual form.

## LT-26-07\_Location\_Test\_Report.docx

[Open the file](inputs/LT-26-07_Location_Test_Report.docx) · Word document, 39 KB

#### Location Test Report LT-26-07

| Title                         | Build | Period                  | Prepared by                                                 |
|-------------------------------|-------|-------------------------|-------------------------------------------------------------|
| Altamaha After Dark (FL-5500) | 0.9.2 | 9 March to 5 April 2026 | Samantha Rodriguez, Location Test Coordinator, 8 April 2026 |

##### 1. Sites and earnings

One cabinet at each site, at factory prices. Amounts are card revenue before the site share.

| Site                                 | Wk of 3/9  | Wk of 3/16 | Wk of 3/23 | Wk of 3/30 | Total      |
|--------------------------------------|------------|------------|------------|------------|------------|
| Ocmulgee Family Fun Center, Macon    | \$559.50   | \$528.00   | \$498.00   | \$474.50   | \$2,060.00 |
| Starlite Lanes, Warner Robins        | \$344.50   | \$361.00   | \$385.50   | \$351.00   | \$1,442.00 |
| Tall Pines Adventure Park, McDonough | \$474.00   | \$521.00   | \$447.50   | \$412.50   | \$1,855.00 |
| All sites                            | \$1,378.00 | \$1,410.00 | \$1,331.00 | \$1,238.00 | \$5,357.00 |

The fourth week took 10% less than the first. Some falling-off is normal for a new cabinet. The managers at Ocmulgee and Tall Pines both put part of it down to regulars who "know where it kills you."

##### 2. Events during the test

- Ocmulgee, 9 to 13 March: the site manager had set the cabinet to 6 life. I put it back to 5 before opening on Saturday 14 March. Those games show life_set = 6 in the log.

- Starlite, Saturday 21 March: the seat 2 gun was out (trigger switch). One-player games only that day. Replaced Sunday morning.

- Service credits by site staff and by me are in the log as SVC.

##### 3. What I saw and heard

I watched 61 games over nine visits and spoke to players after 34 of them.

| Where               | Observation                                                                                                                                                       | Times noted |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------|
| Stage 1 boss        | Players shoot the shell, then get bitten with no idea it was coming. "He just snaps." Several first-timers looked at the attendant as if the gun were broken.     | 9           |
| Stage 2, Marsh Hags | The complaint I hear most. "You can't see it before it hits you." Players who lose to a hag put the gun down; few reach for the card.                             | 19          |
| Stage 2 boss        | Goes on too long. Arms get tired, players talk over it. One father: "Is this the same fish?"                                                                      | 14          |
| Stage 3             | Those who get here relax. The Raft King is down before they have worked out what he does. One group thought he was a mid-boss.                                    | 8           |
| Stage 5 boss        | Seen almost only on continues. Great reaction when it surfaces, but the last third is the same two attacks again. Two groups ran out of money and patience here.  | 5           |
| Pick-up crates      | Regulars take the Flare Launcher every time and clear a full wave with two shots. Nobody asks for the Gig Thrower twice. Punt Gun gets a laugh and is well liked. | 12          |
| Two-player games    | Pairs last noticeably longer than singles, and say it is easy with a friend until the hags. On Saturday nights there is a line at Tall Pines behind long pairs.   | 11          |
| General             | Art, sound and gun feel are praised everywhere. The swamp at night and the lantern men get phones out.                                                            | 26          |

##### 4. Next test

Build 0.9.3 goes to the same three cabinets on Monday 27 April for three weeks. I will take the same readings. Site managers have agreed to leave the operator menu alone.

## RE\_0.9.3\_tuning\_import\_limits.eml

[Open the file](inputs/RE_0.9.3_tuning_import_limits.eml) · email, 2 KB

```
From: Carolyn Ruiz <c.ruiz@falllineamusement.com>
To: Joseph Payne <j.payne@falllineamusement.com>
Cc: Deborah Knight <d.knight@falllineamusement.com>, Kavita Kelley <k.kelley@falllineamusement.com>
Date: Fri, 10 Apr 2026 15:42:08 -0400
Subject: RE: 0.9.3 tuning import - what is locked

Joseph,

Here is where engineering stands for 0.9.3.

Open for tuning (the blue cells):
- Enemies and bosses: hp, windup_s, interval_s
- Waves: the slot counts
- Weapons: damage, shots_per_sec, ammo, for the three pick-ups only
- Global: spawn_mult_2p and boss_hp_mult_2p

Locked:
- rail_secs, and which enemy is in which slot. The camera path and the
  audio cues are final.
- damage on enemies and bosses. The seat rumble and the hit flash are
  keyed to it.
- start_life and prices. Those are the operator's.

12 on screen is a hard limit, both slots together, and that includes
two-player games after the multiplier and rounding. The new board holds
12 without dropping frames, so the February workaround on
spawn_mult_2p is no longer needed.

Import: keep the tab names, the column headings and the row order as they
are, and leave plain numbers, not formulas, in the value cells. Any extra
tabs are ignored. Set the build cell on Global to 0.9.3. The importer
rejects anything outside the min and max columns.

I will import on Tuesday 21 April, the day after Deborah's review.

Carolyn Ruiz
Lead Engineer, Game Software
Fall Line Amusement Manufacturing, Inc., Macon, GA

On Thu, Apr 9, 2026 at 11:20 AM Joseph Payne wrote:
> Carolyn, before I start on 0.9.3, could you confirm which values are
> open for tuning and whether the 12-enemy limit still stands with the
> new board?
```

## altamaha\_tuning\_v092.xlsx

[Open the file](inputs/altamaha_tuning_v092.xlsx) · Excel workbook, 14 KB

**Sheet: Read\_Me**

| Title | ALTAMAHA AFTER DARK |
|---|---|
| Cabinet | FL-5500 deluxe, two seats, two mounted guns, 55 in. display |
| Build | 0.9.2 |
| Tuning file date | 2026-03-04 |
| Importer | TuneImport 3.1 (reads Enemies, Bosses, Waves, Weapons, Global) |
| Edited by | K. Kelley |
| Blue cells | Values that may be tuned. Keep inside the min and max on the same row. |
| Black cells | Locked for this build or for reference. |
| Times | All in seconds. |
| windup\_s | From the start of the tell to the moment the attack can land. A longer wind-up gives the player longer to stop it. |
| interval\_s | Rest after one attack ends and before the next wind-up starts. One attack cycle = windup\_s + interval\_s. |
| hp | Hit points. The Deck Gun does 1 per hit. |
| Waves | Counts are for a one-player game. In a two-player game each slot count is multiplied by spawn\_mult\_2p and rounded up. |
| Wave 6 | The boss. There is one boss per stage, so bosses are on their own tab and not on Waves. |

**Sheet: Enemies**

| enemy\_code | enemy\_name | hp | hp\_min | hp\_max | damage | windup\_s | windup\_min | windup\_max | interval\_s | interval\_min | interval\_max | score | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SKT | Skeeter Swarm | 1 | 1 | 2 | 1 | 0.8 | 0.6 | 1.1 | 5.2 | 4 | 7.2 | 100 | Flies in from either bank. |
| MUD | Mudcat Lurker | 2 | 1 | 4 | 1 | 0.9 | 0.6 | 1.2 | 5.5 | 4.3 | 7.5 | 150 | Surfaces beside the boat. |
| RFT | Drowned Raft Hand | 3 | 2 | 5 | 1 | 0.85 | 0.6 | 1.2 | 5.4 | 4.2 | 7.4 | 250 | Throws an axe. Head shot staggers. |
| CRL | Cypress Crawler | 3 | 2 | 5 | 1 | 1 | 0.7 | 1.3 | 6 | 4.8 | 8 | 250 | Drops from the branches. |
| HAG | Marsh Hag | 4 | 2 | 6 | 1 | 0.55 | 0.5 | 1.1 | 4.4 | 3.2 | 6.4 | 400 | Spits from cover. Attack stops if she is hit during the wind-up. |
| GTR | Bull Gator | 7 | 5 | 10 | 2 | 1.1 | 0.8 | 1.5 | 7.5 | 6.3 | 9.5 | 800 | Armoured back. Mouth is the weak point. |
| LAN | Lantern Man | 5 | 3 | 8 | 1 | 0.95 | 0.7 | 1.3 | 5.6 | 4.4 | 7.6 | 500 | Lantern glows during the wind-up. |
| CAP | Timber Captain | 9 | 6 | 14 | 2 | 1 | 0.8 | 1.5 | 6.5 | 5.3 | 8.5 | 1200 | Peavey swing. Takes 2 life. |

**Sheet: Bosses**

| boss\_code | boss\_name | stage | hp | hp\_min | hp\_max | damage | windup\_s | windup\_min | windup\_max | interval\_s | interval\_min | interval\_max | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | Old Snapper | 1 | 58 | 30 | 180 | 1 | 0.7 | 0.6 | 1.4 | 3.4 | 2.6 | 6.5 | Shell closed for the first 2 s. Head lunge. |
| B2 | Mother Mudcat | 2 | 116 | 30 | 180 | 1 | 0.8 | 0.6 | 1.4 | 3.6 | 2.6 | 6.5 | Whisker sweep and tail slap share one timer. |
| B3 | The Raft King | 3 | 40 | 30 | 180 | 1 | 1.1 | 0.6 | 1.4 | 4.6 | 2.6 | 6.5 | Throws logs from the raft. |
| B4 | The Hag Queen | 4 | 76 | 30 | 180 | 1 | 0.85 | 0.6 | 1.4 | 3.2 | 2.6 | 6.5 | Two hags at her side, for show only. |
| B5 | Altamaha-ha | 5 | 148 | 30 | 180 | 2 | 0.9 | 0.6 | 1.4 | 5.2 | 2.6 | 6.5 | Final boss. Surge and bite take 2 life. |

**Sheet: Waves**

| stage | wave | rail\_secs | slot\_a\_enemy | slot\_a\_count | slot\_a\_min | slot\_a\_max | slot\_b\_enemy | slot\_b\_count | slot\_b\_min | slot\_b\_max |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 10 | SKT | 4 | 1 | 6 |   |   |   |   |
| 1 | 2 | 12 | SKT | 3 | 1 | 5 | MUD | 2 | 1 | 4 |
| 1 | 3 | 11 | MUD | 4 | 1 | 6 |   |   |   |   |
| 1 | 4 | 13 | SKT | 3 | 1 | 5 | RFT | 2 | 1 | 4 |
| 1 | 5 | 12 | MUD | 3 | 1 | 5 | RFT | 2 | 1 | 4 |
| 2 | 1 | 11 | SKT | 4 | 1 | 6 | MUD | 2 | 1 | 4 |
| 2 | 2 | 11 | HAG | 3 | 1 | 5 |   |   |   |   |
| 2 | 3 | 12 | RFT | 3 | 1 | 5 | MUD | 2 | 1 | 4 |
| 2 | 4 | 12 | HAG | 2 | 1 | 4 | SKT | 4 | 1 | 6 |
| 2 | 5 | 13 | HAG | 3 | 1 | 5 | RFT | 2 | 1 | 4 |
| 3 | 1 | 11 | CRL | 4 | 1 | 6 |   |   |   |   |
| 3 | 2 | 11 | SKT | 3 | 1 | 5 | CRL | 2 | 1 | 4 |
| 3 | 3 | 13 | GTR | 1 | 1 | 3 | MUD | 3 | 1 | 5 |
| 3 | 4 | 12 | CRL | 4 | 1 | 6 | RFT | 1 | 1 | 3 |
| 3 | 5 | 12 | GTR | 1 | 1 | 3 | SKT | 3 | 1 | 5 |
| 4 | 1 | 11 | LAN | 3 | 1 | 5 |   |   |   |   |
| 4 | 2 | 12 | CRL | 3 | 1 | 5 | HAG | 1 | 1 | 3 |
| 4 | 3 | 12 | LAN | 3 | 1 | 5 | SKT | 3 | 1 | 5 |
| 4 | 4 | 13 | GTR | 2 | 1 | 4 | MUD | 2 | 1 | 4 |
| 4 | 5 | 12 | LAN | 2 | 1 | 4 | HAG | 2 | 1 | 4 |
| 5 | 1 | 12 | RFT | 4 | 1 | 6 | LAN | 2 | 1 | 4 |
| 5 | 2 | 12 | CAP | 1 | 1 | 3 | SKT | 4 | 1 | 6 |
| 5 | 3 | 13 | GTR | 2 | 1 | 4 | CRL | 2 | 1 | 4 |
| 5 | 4 | 12 | HAG | 2 | 1 | 4 | LAN | 2 | 1 | 4 |
| 5 | 5 | 14 | CAP | 2 | 1 | 4 | RFT | 2 | 1 | 4 |

**Sheet: Weapons**

| weapon\_code | weapon\_name | damage | damage\_min | damage\_max | shots\_per\_sec | rate\_min | rate\_max | ammo | ammo\_min | ammo\_max | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DECK | Deck Gun (standard) | 1 | 1 | 1 | 6 | 6 | 6 |   |   |   | Unlimited. Locked: the gun motor and the enemy HP scale are set to it. |
| FLARE | Flare Launcher | 4 | 1 | 6 | 1.5 | 0.8 | 3 | 14 | 8 | 30 | Burst hits everything within 1.5 m of the target. |
| PUNT | Punt Gun | 3 | 1 | 6 | 2 | 0.8 | 3 | 22 | 8 | 30 | Wide spread. |
| GIG | Gig Thrower | 3 | 1 | 6 | 1.5 | 0.8 | 3 | 18 | 8 | 30 | Passes through the first target. |

**Sheet: Global**

| setting | value | min | max | tunable | notes |
|---|---|---|---|---|---|
| build | 0.9.2 |   |   | update | Set to the new build number |
| start\_life | 5 | 3 | 8 | no | Operator menu. 5 is the factory setting |
| price\_start\_usd | 1.5 |   |   | no | Operator menu |
| price\_continue\_usd | 1 |   |   | no | Operator menu |
| continue\_countdown\_s | 10 |   |   | no |   |
| spawn\_mult\_2p | 1.6 | 1 | 2.5 | yes | Applied to each slot count, rounded up |
| boss\_hp\_mult\_2p | 1.5 | 1 | 2.5 | yes | Applied to boss hp in a two-player game |
| max\_on\_screen | 12 |   |   | no | Both slots together, two-player game included |

**Sheet: History**

| build | date | by | tab | item | field | old | new | reason |
|---|---|---|---|---|---|---|---|---|
| 0.8.6 | 2026-01-14 | J. Payne | Bosses | B3 | hp | 56 | 48 | Raft King shortened so the December trade preview would fit its slot |
| 0.8.6 | 2026-01-14 | J. Payne | Enemies | GTR | interval\_s | 6.8 | 7.5 | Two gators at once read as one attack |
| 0.8.8 | 2026-02-03 | K. Kelley | Bosses | B3 | hp | 48 | 40 | Log throw clips the raft on long fights; workaround. Clip fixed in 0.9.0 |
| 0.9.0 | 2026-02-17 | K. Kelley | Global | spawn\_mult\_2p | value | 1.8 | 1.6 | Frame drops with 2 x LAN on the old GPU; new board fitted 02-24 |
| 0.9.1 | 2026-02-25 | K. Kelley | Enemies | HAG | windup\_s | 0.75 | 0.55 | In-house testers stop every spit |
| 0.9.1 | 2026-02-25 | K. Kelley | Bosses | B1 | windup\_s | 0.85 | 0.7 | In-house testers never hit by the lunge |
| 0.9.1 | 2026-02-25 | K. Kelley | Bosses | B2 | hp | 84 | 116 | Boss dies before the second sweep in the in-house test |
| 0.9.2 | 2026-03-04 | K. Kelley | Bosses | B5 | hp | 132 | 148 | Finale to feel bigger |
| 0.9.2 | 2026-03-04 | K. Kelley | Weapons | FLARE | damage | 3 | 4 | More kick for the first pick-up |

## loctest\_credits\_2026-03-09\_04-05.csv

[Open the file](inputs/loctest_credits_2026-03-09_04-05.csv) · CSV table, 272 KB

| game\_id | site | start\_local | players | seat | credit\_no | coin | price\_usd | life\_set | stage\_in | wave\_in | stage\_out | wave\_out | end | secs\_played | continued |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G00001 | SLL | 2026-03-09 11:30:18 | 1 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 6 | DEAD | 149.5 | 0 |
| G00002 | TPA | 2026-03-09 12:19:06 | 2 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 1 | 6 | DEAD | 72.7 | 0 |
| G00002 | TPA | 2026-03-09 12:19:06 | 2 | 2 | 1 | CARD | 1.5 | 5 | 1 | 1 | 1 | 6 | DEAD | 73.4 | 0 |
| G00003 | OFC | 2026-03-09 12:27:33 | 2 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 5 | DEAD | 122.8 | 1 |
| G00003 | OFC | 2026-03-09 12:27:33 | 2 | 2 | 1 | CARD | 1.5 | 6 | 1 | 1 | 5 | 6 | CLEAR | 426.2 | 0 |
| G00003 | OFC | 2026-03-09 12:29:44 | 2 | 1 | 2 | CARD | 1.0 | 6 | 2 | 5 | 4 | 5 | DEAD | 172.4 | 1 |
| G00003 | OFC | 2026-03-09 12:32:43 | 2 | 1 | 3 | CARD | 1.0 | 6 | 4 | 5 | 5 | 6 | DEAD | 99.4 | 1 |
| G00003 | OFC | 2026-03-09 12:34:28 | 2 | 1 | 4 | CARD | 1.0 | 6 | 5 | 6 | 5 | 6 | CLEAR | 24.6 | 0 |
| G00004 | OFC | 2026-03-09 12:42:54 | 2 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 5 | 6 | CLEAR | 428.4 | 0 |
| G00004 | OFC | 2026-03-09 12:42:54 | 2 | 2 | 1 | CARD | 1.5 | 6 | 1 | 1 | 5 | 6 | CLEAR | 421.5 | 0 |
| G00005 | OFC | 2026-03-09 12:55:14 | 1 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 5 | DEAD | 132.3 | 0 |
| G00006 | TPA | 2026-03-09 13:30:53 | 2 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 1 | 6 | DEAD | 74.2 | 0 |
| G00006 | TPA | 2026-03-09 13:30:53 | 2 | 2 | 1 | CARD | 1.5 | 5 | 1 | 1 | 4 | 6 | DEAD | 317.9 | 0 |
| G00007 | TPA | 2026-03-09 13:36:55 | 2 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 4 | DEAD | 114.4 | 0 |
| G00007 | TPA | 2026-03-09 13:36:55 | 2 | 2 | 1 | CARD | 1.5 | 5 | 1 | 1 | 4 | 6 | DEAD | 310.4 | 0 |
| G00008 | OFC | 2026-03-09 14:07:05 | 1 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 3 | DEAD | 105.8 | 1 |
| G00008 | OFC | 2026-03-09 14:08:59 | 1 | 1 | 2 | CARD | 1.0 | 6 | 2 | 3 | 5 | 6 | DEAD | 314.5 | 1 |
| G00008 | OFC | 2026-03-09 14:14:22 | 1 | 1 | 3 | CARD | 1.0 | 6 | 5 | 6 | 5 | 6 | CLEAR | 38.3 | 0 |
| G00009 | SLL | 2026-03-09 14:19:35 | 1 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 1 | 6 | DEAD | 63.8 | 0 |
| G00010 | OFC | 2026-03-09 14:31:58 | 1 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 5 | DEAD | 130.7 | 0 |
| G00011 | OFC | 2026-03-09 14:34:26 | 2 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 5 | 2 | DEAD | 337.0 | 1 |
| G00011 | OFC | 2026-03-09 14:34:26 | 2 | 2 | 1 | CARD | 1.5 | 6 | 1 | 1 | 4 | 5 | DEAD | 290.8 | 0 |
| G00011 | OFC | 2026-03-09 14:40:07 | 2 | 1 | 2 | CARD | 1.0 | 6 | 5 | 2 | 5 | 6 | CLEAR | 88.9 | 0 |
| G00012 | OFC | 2026-03-09 14:55:27 | 1 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 5 | 6 | CLEAR | 464.0 | 0 |
| G00013 | TPA | 2026-03-09 15:02:55 | 1 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 6 | DEAD | 142.4 | 0 |
| G00014 | TPA | 2026-03-09 15:08:00 | 2 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 1 | DEAD | 82.7 | 1 |
| G00014 | TPA | 2026-03-09 15:08:00 | 2 | 2 | 1 | CARD | 1.5 | 5 | 1 | 1 | 1 | 6 | DEAD | 64.4 | 0 |
| G00014 | TPA | 2026-03-09 15:09:31 | 2 | 1 | 2 | CARD | 1.0 | 5 | 2 | 1 | 3 | 3 | DEAD | 108.4 | 1 |
| G00015 | OFC | 2026-03-09 15:10:36 | 1 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 5 | 5 | DEAD | 391.5 | 1 |
| G00014 | TPA | 2026-03-09 15:11:28 | 2 | 1 | 3 | CARD | 1.0 | 5 | 3 | 3 | 4 | 2 | DEAD | 67.4 | 1 |
| G00014 | TPA | 2026-03-09 15:12:41 | 2 | 1 | 4 | CARD | 1.0 | 5 | 4 | 2 | 4 | 5 | DEAD | 34.5 | 0 |
| G00015 | OFC | 2026-03-09 15:17:11 | 1 | 1 | 2 | CARD | 1.0 | 6 | 5 | 5 | 5 | 6 | CLEAR | 70.8 | 0 |
| G00016 | SLL | 2026-03-09 15:18:42 | 2 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 5 | DEAD | 128.1 | 0 |
| G00016 | SLL | 2026-03-09 15:18:42 | 2 | 2 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 3 | DEAD | 100.7 | 0 |
| G00017 | SLL | 2026-03-09 16:01:04 | 2 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 2 | DEAD | 86.4 | 0 |
| G00017 | SLL | 2026-03-09 16:01:04 | 2 | 2 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 5 | DEAD | 123.4 | 0 |
| G00018 | SLL | 2026-03-09 16:06:58 | 2 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 1 | 6 | DEAD | 66.1 | 0 |
| G00018 | SLL | 2026-03-09 16:06:58 | 2 | 2 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 4 | DEAD | 116.0 | 1 |
| G00018 | SLL | 2026-03-09 16:08:57 | 2 | 2 | 2 | CARD | 1.0 | 5 | 2 | 4 | 5 | 5 | DEAD | 272.5 | 0 |
| G00019 | OFC | 2026-03-09 16:21:02 | 2 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 5 | DEAD | 133.2 | 0 |
| G00019 | OFC | 2026-03-09 16:21:02 | 2 | 2 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 3 | DEAD | 106.2 | 0 |
| G00020 | SLL | 2026-03-09 16:47:08 | 1 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 1 | DEAD | 80.3 | 0 |
| G00021 | TPA | 2026-03-09 17:14:42 | 1 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 1 | 6 | DEAD | 67.8 | 0 |
| G00022 | SLL | 2026-03-09 17:16:14 | 1 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 5 | DEAD | 133.9 | 0 |
| G00023 | OFC | 2026-03-09 17:33:59 | 2 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 6 | DEAD | 157.7 | 1 |
| G00023 | OFC | 2026-03-09 17:33:59 | 2 | 2 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 6 | DEAD | 136.5 | 0 |
| G00023 | OFC | 2026-03-09 17:36:44 | 2 | 1 | 2 | CARD | 1.0 | 6 | 2 | 6 | 5 | 6 | CLEAR | 269.8 | 0 |
| G00024 | TPA | 2026-03-09 17:42:06 | 2 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 6 | DEAD | 146.2 | 0 |
| G00024 | TPA | 2026-03-09 17:42:06 | 2 | 2 | 1 | CARD | 1.5 | 5 | 1 | 1 | 4 | 6 | DEAD | 307.6 | 0 |
| G00026 | OFC | 2026-03-09 17:43:39 | 2 | 1 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 6 | DEAD | 143.7 | 0 |
| G00026 | OFC | 2026-03-09 17:43:39 | 2 | 2 | 1 | CARD | 1.5 | 6 | 1 | 1 | 2 | 6 | DEAD | 142.7 | 0 |
| G00027 | SLL | 2026-03-09 17:44:57 | 1 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 3 | 1 | DEAD | 192.0 | 1 |
| G00025 | TPA | 2026-03-09 17:47:44 | 1 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 4 | DEAD | 124.0 | 1 |
| G00027 | SLL | 2026-03-09 17:48:12 | 1 | 1 | 2 | CARD | 1.0 | 5 | 3 | 1 | 5 | 3 | DEAD | 179.9 | 0 |
| G00025 | TPA | 2026-03-09 17:49:55 | 1 | 1 | 2 | CARD | 1.0 | 5 | 2 | 4 | 2 | 6 | DEAD | 47.1 | 0 |
| G00028 | SLL | 2026-03-09 17:51:58 | 2 | 1 | 1 | CARD | 1.5 | 5 | 1 | 1 | 1 | 6 | DEAD | 71.5 | 0 |
| G00028 | SLL | 2026-03-09 17:51:58 | 2 | 2 | 1 | CARD | 1.5 | 5 | 1 | 1 | 2 | 5 | DEAD | 120.1 | 1 |
| G00028 | SLL | 2026-03-09 17:54:03 | 2 | 2 | 2 | CARD | 1.0 | 5 | 2 | 5 | 4 | 3 | DEAD | 142.5 | 1 |
| G00028 | SLL | 2026-03-09 17:56:32 | 2 | 2 | 3 | CARD | 1.0 | 5 | 4 | 3 | 5 | 1 | DEAD | 57.6 | 1 |

… (3,930 more rows in the original file)

## loctest\_summary\_v092.xlsx

[Open the file](inputs/loctest_summary_v092.xlsx) · Excel workbook, 12 KB

**Sheet: Notes**

- ALTAMAHA AFTER DARK: location test summary, build 0.9.2
- Test period: Mon 9 March to Sun 5 April 2026 (weeks 11 to 14). Pulled Mon 6 April 2026 by S. Rodriguez.
- What is counted
- All four tabs count paid (CARD) credits at the default 5-life setting only, continues included. Service credits (SVC) and the 6-life games at Ocmulgee on 9 to 13 March are left out.
- The credits CSV is the complete log, with nothing left out. Use its coin and life\_set columns to match these tabs.
- How to read it
- players: 1 = one-player game, 2 = two-player game. Two-player figures are per seat: each enemy is assigned to one seat when it spawns, and is counted once, under that seat.
- Bosses attack both seats at once, so a two-player boss fight is counted once for each seat that saw it.
- avg\_secs\_alive: from spawn to kill or exit. attacks\_landed: attacks that took life from the player.
- fights\_completed and avg\_fight\_secs: fights the player was still in at the end. avg\_fight\_secs uses completed fights only.
- In the credits CSV, wave 6 of each stage is the boss. stage\_in/wave\_in is where the credit began and stage\_out/wave\_out where it ended. end: DEAD = life ran out, CLEAR = finished the game. continued: 1 = the player paid to continue.
- Sites
- OFC = Ocmulgee Family Fun Center, Macon
- SLL = Starlite Lanes, Warner Robins
- TPA = Tall Pines Adventure Park, McDonough

**Sheet: Enemy\_Time\_Alive**

| players | enemy\_code | enemy\_name | spawned | avg\_secs\_alive |
|---|---|---|---|---|
| 1 | SKT | Skeeter Swarm | 18515 | 1.82 |
| 1 | MUD | Mudcat Lurker | 13305 | 2.45 |
| 1 | RFT | Drowned Raft Hand | 8089 | 3.05 |
| 1 | CRL | Cypress Crawler | 3442 | 3.05 |
| 1 | HAG | Marsh Hag | 5842 | 3.72 |
| 1 | GTR | Bull Gator | 1121 | 5.59 |
| 1 | LAN | Lantern Man | 2096 | 4.31 |
| 1 | CAP | Timber Captain | 369 | 6.79 |
| 2 | SKT | Skeeter Swarm | 28768 | 1.63 |
| 2 | MUD | Mudcat Lurker | 21349 | 2.2 |
| 2 | RFT | Drowned Raft Hand | 14263 | 2.76 |
| 2 | CRL | Cypress Crawler | 7129 | 2.77 |
| 2 | HAG | Marsh Hag | 10509 | 3.32 |
| 2 | GTR | Bull Gator | 2543 | 4.98 |
| 2 | LAN | Lantern Man | 4314 | 3.86 |
| 2 | CAP | Timber Captain | 881 | 6.24 |

**Sheet: Enemy\_Attacks\_by\_Stage**

| players | stage | enemy\_code | enemy\_name | spawned | attacks\_launched | attacks\_landed | landed\_pct | life\_lost |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | SKT | Skeeter Swarm | 10233 | 3053 | 635 | 20.8 | 635 |
| 1 | 1 | MUD | Mudcat Lurker | 9162 | 3409 | 609 | 17.9 | 609 |
| 1 | 1 | RFT | Drowned Raft Hand | 4067 | 1980 | 356 | 18 | 356 |
| 1 | 2 | SKT | Skeeter Swarm | 5700 | 1640 | 270 | 16.5 | 270 |
| 1 | 2 | MUD | Mudcat Lurker | 3028 | 1125 | 151 | 13.4 | 151 |
| 1 | 2 | RFT | Drowned Raft Hand | 2980 | 1408 | 184 | 13.1 | 184 |
| 1 | 2 | HAG | Marsh Hag | 5035 | 3432 | 928 | 27 | 928 |
| 1 | 3 | SKT | Skeeter Swarm | 1459 | 424 | 64 | 15.1 | 64 |
| 1 | 3 | MUD | Mudcat Lurker | 751 | 280 | 35 | 12.5 | 35 |
| 1 | 3 | RFT | Drowned Raft Hand | 243 | 108 | 13 | 12 | 13 |
| 1 | 3 | CRL | Cypress Crawler | 2565 | 1086 | 99 | 9.1 | 99 |
| 1 | 3 | GTR | Bull Gator | 481 | 295 | 8 | 2.7 | 16 |
| 1 | 4 | SKT | Skeeter Swarm | 576 | 161 | 27 | 16.8 | 27 |
| 1 | 4 | MUD | Mudcat Lurker | 364 | 125 | 11 | 8.8 | 11 |
| 1 | 4 | CRL | Cypress Crawler | 610 | 256 | 21 | 8.2 | 21 |
| 1 | 4 | HAG | Marsh Hag | 559 | 388 | 92 | 23.7 | 92 |
| 1 | 4 | GTR | Bull Gator | 371 | 224 | 9 | 4 | 18 |
| 1 | 4 | LAN | Lantern Man | 1569 | 1028 | 94 | 9.1 | 94 |
| 1 | 5 | SKT | Skeeter Swarm | 547 | 177 | 26 | 14.7 | 26 |
| 1 | 5 | RFT | Drowned Raft Hand | 799 | 380 | 60 | 15.8 | 60 |
| 1 | 5 | CRL | Cypress Crawler | 267 | 110 | 9 | 8.2 | 9 |
| 1 | 5 | HAG | Marsh Hag | 248 | 176 | 43 | 24.4 | 43 |
| 1 | 5 | GTR | Bull Gator | 269 | 163 | 11 | 6.7 | 22 |
| 1 | 5 | LAN | Lantern Man | 527 | 357 | 35 | 9.8 | 35 |
| 1 | 5 | CAP | Timber Captain | 369 | 331 | 22 | 6.6 | 44 |
| 2 | 1 | SKT | Skeeter Swarm | 14272 | 3872 | 801 | 20.7 | 801 |
| 2 | 1 | MUD | Mudcat Lurker | 13414 | 4711 | 783 | 16.6 | 783 |
| 2 | 1 | RFT | Drowned Raft Hand | 6702 | 2998 | 598 | 19.9 | 598 |
| 2 | 2 | SKT | Skeeter Swarm | 9482 | 2511 | 433 | 17.2 | 433 |
| 2 | 2 | MUD | Mudcat Lurker | 5657 | 1880 | 263 | 14 | 263 |
| 2 | 2 | RFT | Drowned Raft Hand | 5330 | 2227 | 324 | 14.5 | 324 |
| 2 | 2 | HAG | Marsh Hag | 8646 | 5262 | 1465 | 27.8 | 1465 |
| 2 | 3 | SKT | Skeeter Swarm | 2834 | 725 | 87 | 12 | 87 |
| 2 | 3 | MUD | Mudcat Lurker | 1452 | 492 | 48 | 9.8 | 48 |
| 2 | 3 | RFT | Drowned Raft Hand | 551 | 241 | 33 | 13.7 | 33 |
| 2 | 3 | CRL | Cypress Crawler | 5361 | 2052 | 171 | 8.3 | 171 |
| 2 | 3 | GTR | Bull Gator | 1109 | 611 | 37 | 6.1 | 74 |
| 2 | 4 | SKT | Skeeter Swarm | 1088 | 282 | 45 | 16 | 45 |
| 2 | 4 | MUD | Mudcat Lurker | 826 | 259 | 29 | 11.2 | 29 |
| 2 | 4 | CRL | Cypress Crawler | 1166 | 467 | 41 | 8.8 | 41 |
| 2 | 4 | HAG | Marsh Hag | 1270 | 788 | 193 | 24.5 | 193 |
| 2 | 4 | GTR | Bull Gator | 830 | 499 | 36 | 7.2 | 72 |
| 2 | 4 | LAN | Lantern Man | 3081 | 1819 | 197 | 10.8 | 197 |
| 2 | 5 | SKT | Skeeter Swarm | 1092 | 292 | 35 | 12 | 35 |
| 2 | 5 | RFT | Drowned Raft Hand | 1680 | 732 | 91 | 12.4 | 91 |
| 2 | 5 | CRL | Cypress Crawler | 602 | 243 | 23 | 9.5 | 23 |
| 2 | 5 | HAG | Marsh Hag | 593 | 379 | 86 | 22.7 | 86 |
| 2 | 5 | GTR | Bull Gator | 604 | 356 | 25 | 7 | 50 |
| 2 | 5 | LAN | Lantern Man | 1233 | 713 | 68 | 9.5 | 68 |
| 2 | 5 | CAP | Timber Captain | 881 | 711 | 60 | 8.4 | 120 |

**Sheet: Bosses**

| players | stage | boss\_code | boss\_name | fights\_started | fights\_completed | avg\_fight\_secs | attacks\_launched | attacks\_landed | landed\_pct | life\_lost |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | B1 | Old Snapper | 995 | 859 | 21.5 | 4865 | 1180 | 24.3 | 1180 |
| 1 | 2 | B2 | Mother Mudcat | 417 | 274 | 42.5 | 3242 | 435 | 13.4 | 435 |
| 1 | 3 | B3 | The Raft King | 220 | 215 | 14.7 | 554 | 40 | 7.2 | 40 |
| 1 | 4 | B4 | The Hag Queen | 165 | 142 | 28 | 1051 | 137 | 13 | 137 |
| 1 | 5 | B5 | Altamaha-ha | 113 | 102 | 54.8 | 963 | 89 | 9.2 | 178 |
| 2 | 1 | B1 | Old Snapper | 1665 | 1543 | 16.8 | 6576 | 1684 | 25.6 | 1684 |
| 2 | 2 | B2 | Mother Mudcat | 912 | 644 | 33.4 | 5795 | 820 | 14.2 | 820 |
| 2 | 3 | B3 | The Raft King | 507 | 490 | 11.6 | 1006 | 83 | 8.3 | 83 |
| 2 | 4 | B4 | The Hag Queen | 368 | 323 | 21.9 | 1857 | 265 | 14.3 | 265 |
| 2 | 5 | B5 | Altamaha-ha | 271 | 239 | 43 | 1769 | 176 | 9.9 | 352 |

**Sheet: Weapons**

| weapon\_code | weapon\_name | times\_offered | times\_chosen | chosen\_pct | shots\_fired | shots\_hit | hit\_pct | targets\_hit | targets\_per\_hit |
|---|---|---|---|---|---|---|---|---|---|
| DECK | Deck Gun (standard) |   |   |   | 1625283 | 715866 | 44 | 715866 | 1 |
| FLARE | Flare Launcher | 3085 | 2190 | 71 | 27901 | 17140 | 61.4 | 32490 | 1.9 |
| PUNT | Punt Gun | 3085 | 1635 | 53 | 32733 | 21562 | 65.9 | 23797 | 1.1 |
| GIG | Gig Thrower | 3085 | 802 | 26 | 13137 | 7661 | 58.3 | 9225 | 1.2 |
