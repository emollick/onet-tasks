# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## altamaha\_tuning\_v093.xlsx

[Open the file](output/altamaha_tuning_v093.xlsx) · Excel workbook, 332 KB

**Sheet: Read\_Me**

| Title | ALTAMAHA AFTER DARK |
|---|---|
| Cabinet | FL-5500 deluxe, two seats, two mounted guns, 55 in. display |
| Build | 0.9.3 |
| Tuning file date | 2026-04-17 |
| Importer | TuneImport 3.1 (reads Enemies, Bosses, Waves, Weapons, Global) |
| Edited by | J. Payne |
| Blue cells | Values that may be tuned. Keep inside the min and max on the same row. |
| Black cells | Locked for this build or for reference. |
| Times | All in seconds. |
| windup\_s | From the start of the tell to the moment the attack can land. A longer wind-up gives the player longer to stop it. |
| interval\_s | Rest after one attack ends and before the next wind-up starts. One attack cycle = windup\_s + interval\_s. |
| hp | Hit points. The Deck Gun does 1 per hit. |
| Waves | Counts are for a one-player game. In a two-player game each slot count is multiplied by spawn\_mult\_2p and rounded up. |
| Wave 6 | The boss. There is one boss per stage, so bosses are on their own tab and not on Waves. |
| Added for review | The tabs below are ignored by the importer. Change a blue cell on a tuning tab and they all recalculate. |
| Projection | 0.9.2 measured, 0.9.2 estimated and 0.9.3 estimated against every target in FL-DS-014 Rev. F. |
| Change Log | One row for each value changed, in plain language. |
| Margin\_Check | What happens to the one-player targets if players lose more or less life than estimated. |
| Rule\_Checks | Change count, min and max, step sizes, locked values, 12 on screen and History entries, checked live. |
| Calc\_093, Calc\_092 | The FL-DS-014 section 3 estimate. Same formulas on both; Calc\_093 reads the tuning tabs, Calc\_092 reads Base\_092. |
| Base\_092, Ref\_Tables | The 0.9.2 values as tested, and Tables A and B from the standard. |
| Test\_Data, Credits\_Log | Location test summary and the complete credits log, with the measured figures worked out from them. |

**Sheet: Enemies**

| enemy\_code | enemy\_name | hp | hp\_min | hp\_max | damage | windup\_s | windup\_min | windup\_max | interval\_s | interval\_min | interval\_max | score | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SKT | Skeeter Swarm | 1 | 1 | 2 | 1 | 0.8 | 0.6 | 1.1 | 5.2 | 4 | 7.2 | 100 | Flies in from either bank. |
| MUD | Mudcat Lurker | 2 | 1 | 4 | 1 | 0.9 | 0.6 | 1.2 | 5.5 | 4.3 | 7.5 | 150 | Surfaces beside the boat. |
| RFT | Drowned Raft Hand | 3 | 2 | 5 | 1 | 0.85 | 0.6 | 1.2 | 5.4 | 4.2 | 7.4 | 250 | Throws an axe. Head shot staggers. |
| CRL | Cypress Crawler | 3 | 2 | 5 | 1 | 1 | 0.7 | 1.3 | 6 | 4.8 | 8 | 250 | Drops from the branches. |
| HAG | Marsh Hag | 4 | 2 | 6 | 1 | 0.95 | 0.5 | 1.1 | 4.4 | 3.2 | 6.4 | 400 | Spits from cover. Attack stops if she is hit during the wind-up. |
| GTR | Bull Gator | 7 | 5 | 10 | 2 | 1.1 | 0.8 | 1.5 | 7.5 | 6.3 | 9.5 | 800 | Armoured back. Mouth is the weak point. |
| LAN | Lantern Man | 5 | 3 | 8 | 1 | 0.95 | 0.7 | 1.3 | 5.6 | 4.4 | 7.6 | 500 | Lantern glows during the wind-up. |
| CAP | Timber Captain | 9 | 6 | 14 | 2 | 1 | 0.8 | 1.5 | 6.5 | 5.3 | 8.5 | 1200 | Peavey swing. Takes 2 life. |

**Sheet: Bosses**

| boss\_code | boss\_name | stage | hp | hp\_min | hp\_max | damage | windup\_s | windup\_min | windup\_max | interval\_s | interval\_min | interval\_max | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 | Old Snapper | 1 | 58 | 30 | 180 | 1 | 0.9 | 0.6 | 1.4 | 3.4 | 2.6 | 6.5 | Shell closed for the first 2 s. Head lunge. |
| B2 | Mother Mudcat | 2 | 66 | 30 | 180 | 1 | 1 | 0.6 | 1.4 | 3.6 | 2.6 | 6.5 | Whisker sweep and tail slap share one timer. |
| B3 | The Raft King | 3 | 72 | 30 | 180 | 1 | 0.9 | 0.6 | 1.4 | 3.2 | 2.6 | 6.5 | Throws logs from the raft. |
| B4 | The Hag Queen | 4 | 76 | 30 | 180 | 1 | 0.85 | 0.6 | 1.4 | 3.2 | 2.6 | 6.5 | Two hags at her side, for show only. |
| B5 | Altamaha-ha | 5 | 104 | 30 | 180 | 2 | 1 | 0.6 | 1.4 | 5.2 | 2.6 | 6.5 | Final boss. Surge and bite take 2 life. |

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
| 3 | 3 | 13 | GTR | 2 | 1 | 3 | MUD | 3 | 1 | 5 |
| 3 | 4 | 12 | CRL | 4 | 1 | 6 | RFT | 1 | 1 | 3 |
| 3 | 5 | 12 | GTR | 2 | 1 | 3 | SKT | 3 | 1 | 5 |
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
| FLARE | Flare Launcher | 2.5 | 1 | 6 | 1.5 | 0.8 | 3 | 14 | 8 | 30 | Burst hits everything within 1.5 m of the target. |
| PUNT | Punt Gun | 3 | 1 | 6 | 2 | 0.8 | 3 | 22 | 8 | 30 | Wide spread. |
| GIG | Gig Thrower | 4 | 1 | 6 | 1.5 | 0.8 | 3 | 18 | 8 | 30 | Passes through the first target. |

**Sheet: Global**

| setting | value | min | max | tunable | notes |
|---|---|---|---|---|---|
| build | 0.9.3 |   |   | update | Set to the new build number |
| start\_life | 5 | 3 | 8 | no | Operator menu. 5 is the factory setting |
| price\_start\_usd | 1.5 |   |   | no | Operator menu |
| price\_continue\_usd | 1 |   |   | no | Operator menu |
| continue\_countdown\_s | 10 |   |   | no |   |
| spawn\_mult\_2p | 1.8 | 1 | 2.5 | yes | Applied to each slot count, rounded up |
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
| 0.9.3 | 2026-04-17 | J. Payne | Enemies | HAG | windup\_s | 0.55 | 0.95 | Spit landed too often to read as fair; 19 complaints, 66% of solo first credits end in Stage 2 (LT-26-07) |
| 0.9.3 | 2026-04-17 | J. Payne | Bosses | B1 | windup\_s | 0.7 | 0.9 | "He just snaps": lunge landed 24%, most life lost to any one enemy or boss in solo games (LT-26-07) |
| 0.9.3 | 2026-04-17 | J. Payne | Bosses | B2 | hp | 116 | 66 | Fight ran 42.5 s against 18 to 30 (T5). The old 84 would still run 31 s |
| 0.9.3 | 2026-04-17 | J. Payne | Bosses | B2 | windup\_s | 0.8 | 1 | Keeps Stage 2 below Stage 3 in life lost (T3) without thinning the waves |
| 0.9.3 | 2026-04-17 | J. Payne | Bosses | B3 | hp | 40 | 72 | Fight ran 14.7 s against 18 to 30 (T5). Reasons for the 56 &gt; 48 &gt; 40 cuts have gone; clip fixed in 0.9.0 |
| 0.9.3 | 2026-04-17 | J. Payne | Bosses | B3 | windup\_s | 1.1 | 0.9 | Landed 40 hits in 220 solo fights; Stage 3 was easier than Stage 2 (T3) |
| 0.9.3 | 2026-04-17 | J. Payne | Bosses | B3 | interval\_s | 4.6 | 3.2 | Same rest as the Hag Queen, so that the log throw is seen more than twice a fight (T3) |
| 0.9.3 | 2026-04-17 | J. Payne | Bosses | B5 | hp | 148 | 104 | Fight ran 54.8 s against 35 to 45 (T5); last third repeats. The old 132 would still run 49 s |
| 0.9.3 | 2026-04-17 | J. Payne | Bosses | B5 | windup\_s | 0.9 | 1 | Two-life attack had a shorter tell than CAP or GTR; Stage 5 stepped too far above Stage 4 (T3) |
| 0.9.3 | 2026-04-17 | J. Payne | Waves | S3W3 | slot\_a\_count | 1 | 2 | Second gator. Stage 3 cost less life than Stage 2 (T3); players relax there |
| 0.9.3 | 2026-04-17 | J. Payne | Waves | S3W5 | slot\_a\_count | 1 | 2 | Second gator, as S3W3. Same pairing already used in S4W4 |
| 0.9.3 | 2026-04-17 | J. Payne | Weapons | FLARE | damage | 4 | 2.5 | 2.64 x the Deck Gun, chosen 71% (T7, T8). The old 3 would still be 1.98 x |
| 0.9.3 | 2026-04-17 | J. Payne | Weapons | GIG | damage | 3 | 4 | 1.20 x the Deck Gun, chosen 26% (T7, T8) |
| 0.9.3 | 2026-04-17 | J. Payne | Global | spawn\_mult\_2p | value | 1.6 | 1.8 | Feb. frame-drop workaround lifted, new board holds 12; pairs lasted 16% longer per seat (T6) |

**Sheet: Projection**

| Altamaha After Dark: projection for build 0.9.3 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Estimated with FL-DS-014 Rev. F, section 3, at factory settings (5 life, \$1.50 start, \$1.00 continue). Live: change a blue cell on a tuning tab and this page recalculates. Red = outside the target. |   |   |   |   |   |   |   |   |   |   |   |   |
| Projected targets met by 0.9.3 |   |   |   | 32 of 32 |   | Method check on 0.9.2: estimate against measured first-credit time (the standard quotes within 6%) |   |   |   |   |   |   |
| Values changed (limit 16) |   |   |   | 14 |   | One player |   | 0.0347 |   |   |   |   |
| Most enemies on screen, two players (limit 12) |   |   |   | 12 |   | Two players |   | 0.0183 |   |   |   |   |
|   |   |   |   | ONE PLAYER |   |   |   | TWO PLAYERS, PER SEAT |   |   |   |   |
| No. | Target | Low | High | Measured 0.9.2 | Estimate 0.9.2 | Estimate 0.9.3 | 0.9.3 result | Measured 0.9.2 | Estimate 0.9.2 | Estimate 0.9.3 | 0.9.3 result | Notes |
| T1  Average play time on a first credit (seconds) |   |   |   |   |   |   |   |   |   |   |   |   |
| T1 | First credit | 160 | 190 | 132.472 | 137.074 | 171.224 | Meets | 153.198 | 155.996 | 182.642 | Reference | The target is for one player. Two-player time is judged under T6. |
| T2  First credits still alive at the end of each stage |   |   |   |   |   |   |   |   |   |   |   |   |
| T2 | Stage 1 | 0.85 | 0.92 | 0.7959 | 0.8005 | 0.8762 | Meets | 0.8917 | 0.8841 | 0.9168 | Reference | T2 to T5 are one-player targets; two-player figures are for reference. |
| T2 | Stage 2 | 0.4 | 0.55 | 0.1387 | 0.1672 | 0.4532 | Meets | 0.2613 | 0.2942 | 0.5539 | Reference |   |
| T2 | Stage 3 | 0.15 | 0.25 | 0.0859 | 0.0897 | 0.1783 | Meets | 0.1619 | 0.1807 | 0.2584 | Reference |   |
| T2 | Stage 4 | 0.04 | 0.1 | 0.0244 | 0.0264 | 0.0608 | Meets | 0.0506 | 0.0658 | 0.1044 | Reference |   |
| T2 | Stage 5 | 0.01 | 0.04 | 0.0078 | 0.004 | 0.0149 | Meets | 0.0143 | 0.013 | 0.0302 | Reference |   |
| T3  Step in expected life lost from the stage before |   |   |   |   |   |   |   |   |   |   |   |   |
| T3 | Stage 1 to Stage 2 | 0 | 0.4 | 0.2875 | 0.8379 | 0.1629 | Meets | 0.2932 | 0.8234 | 0.1741 | Reference | Measured T3 and T4 are scaled to one complete stage (Test\_Data, part 6). From Stage 3 they run low, because only the better players are left. |
| T3 | Stage 2 to Stage 3 | 0 | 0.4 | -0.7006 | -0.6568 | 0.0502 | Meets | -0.709 | -0.6501 | 0.0372 | Reference | The tightest of the 0.9.3 results: little room above the floor of zero. |
| T3 | Stage 3 to Stage 4 | 0 | 0.4 | 1.0778 | 1.0017 | 0.0934 | Meets | 1.3858 | 1.0279 | 0.086 | Reference |   |
| T3 | Stage 4 to Stage 5 | 0 | 0.4 | 0.5391 | 0.5946 | 0.3349 | Meets | 0.4094 | 0.6219 | 0.3438 | Reference |   |
| T4  Largest single source of life lost within a stage |   |   |   |   |   |   |   |   |   |   |   |   |
| T4 | Stage 1: largest regular enemy | – | 0.35 | 0.2184 | 0.2141 | 0.2612 | Meets | 0.203 | 0.2044 | 0.2723 | Reference | 0.9.2: Skeeter Swarm.  0.9.3: Skeeter Swarm. |
| T4 | Stage 2: largest regular enemy | – | 0.35 | 0.4031 | 0.4013 | 0.304 | Meets | 0.3902 | 0.3962 | 0.3128 | Reference | 0.9.2: Marsh Hag.  0.9.3: Marsh Hag. |
| T4 | Stage 3: largest regular enemy | – | 0.35 | 0.3524 | 0.325 | 0.2048 | Meets | 0.3246 | 0.3294 | 0.2171 | Reference | 0.9.2: Cypress Crawler.  0.9.3: Cypress Crawler. |
| T4 | Stage 4: largest regular enemy | – | 0.35 | 0.217 | 0.2191 | 0.2505 | Meets | 0.2161 | 0.2393 | 0.2637 | Reference | 0.9.2: Marsh Hag.  0.9.3: Lantern Man. |
| T4 | Stage 5: largest regular enemy | – | 0.35 | 0.1286 | 0.127 | 0.1749 | Meets | 0.1374 | 0.1404 | 0.1877 | Reference | 0.9.2: Timber Captain.  0.9.3: Timber Captain. |
| T4 | Stage 1: boss | – | 0.45 | 0.4477 | 0.4644 | 0.3466 | Meets | 0.4465 | 0.4571 | 0.3165 | Reference | Old Snapper |
| T4 | Stage 2: boss | – | 0.45 | 0.3543 | 0.3732 | 0.2611 | Meets | 0.3534 | 0.3702 | 0.2362 | Reference | Mother Mudcat |
| T4 | Stage 3: boss | – | 0.45 | 0.17 | 0.1585 | 0.3695 | Meets | 0.1898 | 0.1542 | 0.3384 | Reference | The Raft King |
| T4 | Stage 4: boss | – | 0.45 | 0.396 | 0.3499 | 0.4036 | Meets | 0.3657 | 0.336 | 0.3722 | Reference | The Hag Queen |
| T4 | Stage 5: boss | – | 0.45 | 0.4741 | 0.5077 | 0.3983 | Meets | 0.4716 | 0.4793 | 0.3648 | Reference | Altamaha-ha |
| T5  Boss fight length (seconds) |   |   |   |   |   |   |   |   |   |   |   |   |
| T5 | Stage 1: Old Snapper | 18 | 30 | 21.5 | 21.3814 | 21.3814 | Meets | 16.8 | 16.7767 | 16.7767 | Reference |   |
| T5 | Stage 2: Mother Mudcat | 18 | 30 | 42.5 | 42.7628 | 24.3306 | Meets | 33.4 | 33.5534 | 19.0907 | Reference |   |
| T5 | Stage 3: The Raft King | 18 | 30 | 14.7 | 14.7458 | 26.5424 | Meets | 11.6 | 11.5701 | 20.8262 | Reference |   |
| T5 | Stage 4: The Hag Queen | 18 | 30 | 28 | 28.017 | 28.017 | Meets | 21.9 | 21.9832 | 21.9832 | Reference |   |
| T5 | Stage 5: Altamaha-ha | 35 | 45 | 54.8 | 54.5594 | 38.3391 | Meets | 43 | 42.8095 | 30.0823 | Reference |   |
| T6  Two-player first-credit time per seat, against the one-player figure |   |   |   |   |   |   |   |   |   |   |   |   |
| T6 | Difference from one player | -0.1 | 0.1 | – | – | – | – | 0.1565 | 0.138 | 0.0667 | Meets | Relative to one player. In seconds, two-player games also get longer (see T1). |
| T7  Pick-up guns (the same for one and two players) |   |   |   |   |   |   |   |   |   |   |   |   |
| T7 | Flare Launcher: strength against the Deck Gun | 1.4 | 1.8 | 2.6438 | 2.6438 | 1.6524 | Meets | – | – | – | – | Strength is worked out from the hit rate and targets per hit in the test, so measured and estimated 0.9.2 are the same. |
| T7 | Punt Gun: strength against the Deck Gun | 1.4 | 1.8 | 1.6506 | 1.6506 | 1.6506 | Meets | – | – | – | – |   |
| T7 | Gig Thrower: strength against the Deck Gun | 1.4 | 1.8 | 1.1957 | 1.1957 | 1.5943 | Meets | – | – | – | – |   |
| T7 | Flare Launcher: hold time (s of firing) | 8 | 14 | 8.4935 | 9.3333 | 9.3333 | Meets | – | – | – | – | Measured is shots fired per pick-up ÷ shots per second. Some players die or finish the fight with ammo left. |
| T7 | Punt Gun: hold time (s of firing) | 8 | 14 | 10.0101 | 11 | 11 | Meets | – | – | – | – |   |
| T7 | Gig Thrower: hold time (s of firing) | 8 | 14 | 10.9202 | 12 | 12 | Meets | – | – | – | – |   |
| T8 and T9  Read from the next test; the standard does not project these |   |   |   |   |   |   |   |   |   |   |   |   |
| T8 | Flare Launcher: chosen when offered | 0.35 | 0.65 | 0.7099 | – | Next test | – | – | – | – | – | One and two players together. |
| T8 | Punt Gun: chosen when offered | 0.35 | 0.65 | 0.53 | – | Next test | – | – | – | – | – |   |
| T8 | Gig Thrower: chosen when offered | 0.35 | 0.65 | 0.26 | – | Next test | – | – | – | – | – |   |
| T9 | Credits that end in death and are continued | 0.35 | – | 0.2924 | – | Next test | – | 0.2998 | – | Next test | – | All games: 29.7%. The target is 35% or more. |

**Sheet: Change Log**

| Change Log: Altamaha After Dark, build 0.9.2 to 0.9.3 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Fourteen values change. By our estimate they take an average solo first game from 2 min 12 s to about 2 min 50 s, with 45% of players still alive after Stage 2 instead of 14%. |   |   |   |   |   |   |   |
| Warning time: the gap between the start of an enemy's tell and the moment its attack can land. A longer warning means fewer hits. A player starts with 5 life. "Life lost" figures are for an average solo player over a full stage. |   |   |   |   |   |   |   |
| "Evidence" figures are from the four-week test of 0.9.2 (9 March to 5 April), paid games at 5 life. "Effect" figures are estimates at the values below. "Reconsider" readings come from the same log and summary in the next test, starting 27 April. |   |   |   |   |   |   |   |
| Left alone on purpose: the number of enemies in Stages 1 and 2 (the hits came too fast, not from too many enemies), the Hag Queen (28 s, on target) and the Punt Gun (chosen 53% of the time, well liked). |   |   |   |   |   |   |   |
| No. | What changes | Place in the tuning file | Old value | New value | Evidence for the change | Effect we expect | Reconsider if the next test shows |
| 1 | Old Snapper (Stage 1 boss): warning before he bites, in seconds | Bosses / B1 / windup\_s | 0.7 | 0.9 | Noted 9 times: players "get bitten with no idea it was coming." His bite landed 24% of the time, the most of any boss, and took more life than any other enemy or boss in solo games. 20% of solo first games ended in Stage 1; the target is 8 to 15%. The warning was cut from 0.85 s in February because … | Life lost to him falls from 1.4 to 0.8. Solo first games that survive Stage 1 rise from 80% to about 88%. The fight stays the same length, about 21 s. | His bite lands more than 20% of the time in solo games or less than 11%, or fewer than 85% or more than 92% of solo first games survive Stage 1. |
| 2 | Marsh Hag: warning before she spits, in seconds | Enemies / HAG / windup\_s | 0.55 | 0.95 | The most frequent complaint of the test, noted 19 times: "You can't see it before it hits you." 66% of solo first games end in Stage 2, and hags took 47% of all life lost there. Her spit landed 27% of the time, against 13 to 17% for the other Stage 2 enemies. Her 0.55 s warning is the shortest in … | The largest single step. Life lost to hags in Stage 2 falls from 2.2 to 0.9. She is still the most dangerous regular enemy in that stage. Going back to 0.75 s would not be enough: only 39% would survive Stage 2, against a target of 40 to 55%. | Her spit lands more than 18% of the time in solo games (still unfair) or less than 7% (no longer a threat), or fewer than 40% or more than 55% of solo first games survive Stage 2. |
| 3 | Mother Mudcat (Stage 2 boss): hit points | Bosses / B2 / hp | 116 | 66 | Noted 14 times as too long: "Is this the same fish?" The fight averaged 42.5 s; the target is 18 to 30 s. Her hit points were raised from 84 to 116 in February, again after in-house play only. | The fight drops from about 43 s to about 24 s. Going back to 84 would still leave it at 31 s. Boss fights now build through the game: about 21, 24, 27, 28 and 38 s. | The average completed solo fight is under 18 s or over 30 s. |
| 4 | Mother Mudcat (Stage 2 boss): warning before she attacks, in seconds | Bosses / B2 / windup\_s | 0.8 | 1 | She was the second-largest cause of life lost in Stage 2, after the hags, and 15% of all solo first games ended at her. Both of her attacks, the sweep and the slap, run on one timer, so the player has two tells to learn at once. | With the shorter fight, life lost to her falls from 2.0 to 0.7. Without this change Stage 2 would still be harder than Stage 3, which the standard does not allow. | Her attacks land more than 14% of the time in solo games or less than 5%. |
| 5 | Bull Gators in Stage 3, wave 3 (number in a one-player game) | Waves / S3W3 / slot\_a\_count | 1 | 2 | Stage 3 is the soft spot of the game: 62% of solo first games that reached it got through, against 17% for Stage 2. "Those who get here relax." Only 10% of those who reached this wave lost their game in it. | Life lost in Stage 3 rises by about 0.15. With the wave 5 gator and the Raft King changes, the stage goes from 1.9 to 3.0, just above Stage 2. About 14% of those who reach this wave should end there. | More than 25% or fewer than 8% of solo first games that reach this wave end in it, or players say two gators look like one attack (they did in January, before the gap between bites was lengthened). |
| 6 | Bull Gators in Stage 3, wave 5 (number in a one-player game) | Waves / S3W5 / slot\_a\_count | 1 | 2 | As above. Only 4% of solo first games that reached this wave ended in it. Two gators together are already used in Stage 4, wave 4. | Another 0.15 life in Stage 3, and a stronger wave just before the boss. About 14% of those who reach it should end there. With only one of the two extra gators, Stage 3 would fall fractionally short of Stage 2. | More than 25% or fewer than 8% of solo first games that reach this wave end in it. If gator bites land less than 5% of the time in Stage 3 (3% in this test), the extra gators are not doing their job. |
| 7 | The Raft King (Stage 3 boss): hit points | Bosses / B3 / hp | 40 | 72 | Noted 8 times: he is "down before they have worked out what he does," and one group took him for a mid-boss. The fight averaged 14.7 s; the target is 18 to 30 s. His hit points were cut twice, from 56 to 40, for a trade preview and for a picture fault that was fixed in build 0.9.0. Neither reason … | The fight grows from about 15 s to about 27 s. Going back to 56 would meet the length target but leave Stage 3 easier than Stage 2. | The average completed solo fight is under 18 s or over 30 s, or anyone sees his logs cut through the raft in a long fight (the fault fixed in 0.9.0). |
| 8 | The Raft King (Stage 3 boss): warning before he throws, in seconds | Bosses / B3 / windup\_s | 1.1 | 0.9 | His throws landed only 40 times in 220 solo fights, the fewest of any boss. Players told us they relax in Stage 3. | His warning now matches Old Snapper's new one and is still longer than the Hag Queen's in Stage 4. With the two other changes to him, life lost rises from 0.3 to 1.1. | His throws land more than 17% of the time in solo games or less than 7%, or players begin to say of him what they said of the hags. |
| 9 | The Raft King (Stage 3 boss): rest between throws, in seconds | Bosses / B3 / interval\_s | 4.6 | 3.2 | He managed only 2.5 throws per solo fight, so most players hardly saw his attack. | About 6 throws in a full fight, with the same rest between attacks as the Hag Queen. The fight becomes busier rather than only longer. | Fewer than 4 throws per solo fight, or more than 25% or fewer than 15% of solo first games survive Stage 3. |
| 10 | Altamaha-ha (final boss): hit points | Bosses / B5 / hp | 148 | 104 | The fight averaged 54.8 s; the target is 35 to 45 s. "The last third is the same two attacks again," and two groups ran out of money and patience. Hit points were raised from 132 to 148 in March to make the finale feel bigger. | The fight drops from about 55 s to about 38 s, which removes roughly that last third. It is still the longest fight in the game by 10 s. Going back to 132 would leave it at 49 s. | The average completed solo fight is under 35 s or over 45 s, or players say the ending comes too soon. |
| 11 | Altamaha-ha (final boss): warning before it attacks, in seconds | Bosses / B5 / windup\_s | 0.9 | 1 | Each hit takes 2 life, yet its 0.90 s warning was shorter than those of the two other enemies that take 2 (1.00 and 1.10 s). The boss made up about half of all expected life lost in Stage 5; the limit is 45%. | With the shorter fight, life lost to it falls from 3.0 to 1.7, and its share of the stage from 51% to 40%. Without this change Stage 5 would be 46% harder than Stage 4; the limit is 40%. | Its attacks land more than 14% of the time in solo games or less than 4%. |
| 12 | Flare Launcher: damage per shot | Weapons / FLARE / damage | 4 | 2.5 | Regulars "take the Flare Launcher every time and clear a full wave with two shots." It was chosen 71% of the time it was offered; the target is 35 to 65%. At 2.64 times the strength of the standard gun it is well over the limit of 1.8. | Strength falls to 1.65 times the standard gun, level with the Punt Gun (1.65). It still hits everything near the target. Going back to the earlier damage of 3 would still be too strong, at 1.98 times. | It is chosen less than 35% or more than 65% of the time. |
| 13 | Gig Thrower: damage per shot | Weapons / GIG / damage | 3 | 4 | "Nobody asks for the Gig Thrower twice." It was chosen 26% of the time. At 1.20 times the standard gun it is barely an upgrade; the minimum is 1.4. | Strength rises to 1.59 times the standard gun. One hit now stops a Marsh Hag. The three pick-ups come within 5% of each other, so the choice is about taste. | It is chosen less than 35% or more than 65% of the time. |
| 14 | Two-player games: how many times more enemies appear than in a one-player game | Global / spawn\_mult\_2p / value | 1.6 | 1.8 | Pairs lasted 16% longer per player than singles on a first game (153 s against 132 s); the limit is 10%. Report: pairs "last noticeably longer." The figure was cut from 1.8 in February only because the old video board dropped frames. The new board holds 12 enemies. | Each seat faces about as many enemies as a solo player. The gap falls to about 7%. No wave goes over 12 on screen. Paired games still get longer in seconds (about 153 to 183 per player), because the whole game is fairer, so this will not shorten the Saturday line at Tall Pines. | Paired first games last more than 10% longer, or 10% less, per player than solo ones, or the picture stutters in a two-player wave. |

**Sheet: Margin\_Check**

| Margin check, one player: what if players lose more or less life than estimated? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Scales the 0.9.3 life-lost estimate up or down in every stage and reads survival and play time again. The standard says the method has come within 6% on play time; you may type other percentages in the blue cells. |   |   |   |   |   |   |   |
| Reading | Low | High |   |   |   |   |   |
| Life lost against the estimate |   |   | -0.1 | -0.06 | 0 | 0.06 | 0.1 |
| T1  Average first-credit time (s) | 160 | 190 | 187.55 | 180.58 | 171.224 | 162.522 | 157.169 |
| T2  Alive at the end of Stage 1 | 0.85 | 0.92 | 0.905 | 0.8935 | 0.8762 | 0.8567 | 0.8427 |
| T2  Alive at the end of Stage 2 | 0.4 | 0.55 | 0.5259 | 0.495 | 0.4532 | 0.413 | 0.3877 |
| T2  Alive at the end of Stage 3 | 0.15 | 0.25 | 0.2327 | 0.2094 | 0.1783 | 0.1515 | 0.1357 |
| T2  Alive at the end of Stage 4 | 0.04 | 0.1 | 0.0885 | 0.0763 | 0.0608 | 0.0482 | 0.0417 |
| T2  Alive at the end of Stage 5 | 0.01 | 0.04 | 0.0248 | 0.0197 | 0.0149 | 0.0108 | 0.0091 |
| All within target? |   |   | Yes | Yes | Yes | Yes | No |
| Red = outside the target. T3 and T4 compare one stage or enemy with another, so an even change across the game does not move them. |   |   |   |   |   |   |   |

**Sheet: Rule\_Checks**

| Rule checks on the tuning tabs |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live. Covers FL-DS-014 section 5 and the engineering limits of 10 April 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule |   |   | Result | Status |   |   |   |   |   |   |   |   |
| Values changed (limit 16) |   |   | 14 | OK |   |   |   |   |   |   |   |   |
| Values outside min and max |   |   | 0 | OK |   |   |   |   |   |   |   |   |
| Values off the allowed step |   |   | 0 | OK |   |   |   |   |   |   |   |   |
| Most enemies on screen, two players (limit 12) |   |   | 12 | OK |   |   |   |   |   |   |   |   |
| Locked values altered |   |   | 0 | OK |   |   |   |   |   |   |   |   |
| Min and max columns altered |   |   | 0 | OK |   |   |   |   |   |   |   |   |
| Tunable cells that are not plain numbers |   |   | 0 | OK |   |   |   |   |   |   |   |   |
| Changed values without a matching History row |   |   | 0 | OK |   |   |   |   |   |   |   |   |
| Changed values without a matching Change Log row |   |   | 0 | OK |   |   |   |   |   |   |   |   |
| Build number on Global |   |   | 0.9.3 | OK |   |   |   |   |   |   |   |   |
| While you try other values, the last History and Change Log checks will show which entries need bringing up to date. |   |   |   |   |   |   |   |   |   |   |   |   |
| Tab | Item | Field | 0.9.2 | Now | Min | Max | Step | Changed | In range | On step | In History | In Change Log |
| Enemies | SKT | hp | 1 | 1 | 1 | 2 | 1 |   | Yes | Yes |   |   |
| Enemies | SKT | windup\_s | 0.8 | 0.8 | 0.6 | 1.1 | 0.05 |   | Yes | Yes |   |   |
| Enemies | SKT | interval\_s | 5.2 | 5.2 | 4 | 7.2 | 0.1 |   | Yes | Yes |   |   |
| Enemies | MUD | hp | 2 | 2 | 1 | 4 | 1 |   | Yes | Yes |   |   |
| Enemies | MUD | windup\_s | 0.9 | 0.9 | 0.6 | 1.2 | 0.05 |   | Yes | Yes |   |   |
| Enemies | MUD | interval\_s | 5.5 | 5.5 | 4.3 | 7.5 | 0.1 |   | Yes | Yes |   |   |
| Enemies | RFT | hp | 3 | 3 | 2 | 5 | 1 |   | Yes | Yes |   |   |
| Enemies | RFT | windup\_s | 0.85 | 0.85 | 0.6 | 1.2 | 0.05 |   | Yes | Yes |   |   |
| Enemies | RFT | interval\_s | 5.4 | 5.4 | 4.2 | 7.4 | 0.1 |   | Yes | Yes |   |   |
| Enemies | CRL | hp | 3 | 3 | 2 | 5 | 1 |   | Yes | Yes |   |   |
| Enemies | CRL | windup\_s | 1 | 1 | 0.7 | 1.3 | 0.05 |   | Yes | Yes |   |   |
| Enemies | CRL | interval\_s | 6 | 6 | 4.8 | 8 | 0.1 |   | Yes | Yes |   |   |
| Enemies | HAG | hp | 4 | 4 | 2 | 6 | 1 |   | Yes | Yes |   |   |
| Enemies | HAG | windup\_s | 0.55 | 0.95 | 0.5 | 1.1 | 0.05 | Yes | Yes | Yes | Yes | Yes |
| Enemies | HAG | interval\_s | 4.4 | 4.4 | 3.2 | 6.4 | 0.1 |   | Yes | Yes |   |   |
| Enemies | GTR | hp | 7 | 7 | 5 | 10 | 1 |   | Yes | Yes |   |   |
| Enemies | GTR | windup\_s | 1.1 | 1.1 | 0.8 | 1.5 | 0.05 |   | Yes | Yes |   |   |
| Enemies | GTR | interval\_s | 7.5 | 7.5 | 6.3 | 9.5 | 0.1 |   | Yes | Yes |   |   |
| Enemies | LAN | hp | 5 | 5 | 3 | 8 | 1 |   | Yes | Yes |   |   |
| Enemies | LAN | windup\_s | 0.95 | 0.95 | 0.7 | 1.3 | 0.05 |   | Yes | Yes |   |   |
| Enemies | LAN | interval\_s | 5.6 | 5.6 | 4.4 | 7.6 | 0.1 |   | Yes | Yes |   |   |
| Enemies | CAP | hp | 9 | 9 | 6 | 14 | 1 |   | Yes | Yes |   |   |
| Enemies | CAP | windup\_s | 1 | 1 | 0.8 | 1.5 | 0.05 |   | Yes | Yes |   |   |
| Enemies | CAP | interval\_s | 6.5 | 6.5 | 5.3 | 8.5 | 0.1 |   | Yes | Yes |   |   |
| Bosses | B1 | hp | 58 | 58 | 30 | 180 | 1 |   | Yes | Yes |   |   |
| Bosses | B1 | windup\_s | 0.7 | 0.9 | 0.6 | 1.4 | 0.05 | Yes | Yes | Yes | Yes | Yes |
| Bosses | B1 | interval\_s | 3.4 | 3.4 | 2.6 | 6.5 | 0.1 |   | Yes | Yes |   |   |
| Bosses | B2 | hp | 116 | 66 | 30 | 180 | 1 | Yes | Yes | Yes | Yes | Yes |
| Bosses | B2 | windup\_s | 0.8 | 1 | 0.6 | 1.4 | 0.05 | Yes | Yes | Yes | Yes | Yes |
| Bosses | B2 | interval\_s | 3.6 | 3.6 | 2.6 | 6.5 | 0.1 |   | Yes | Yes |   |   |
| Bosses | B3 | hp | 40 | 72 | 30 | 180 | 1 | Yes | Yes | Yes | Yes | Yes |
| Bosses | B3 | windup\_s | 1.1 | 0.9 | 0.6 | 1.4 | 0.05 | Yes | Yes | Yes | Yes | Yes |
| Bosses | B3 | interval\_s | 4.6 | 3.2 | 2.6 | 6.5 | 0.1 | Yes | Yes | Yes | Yes | Yes |
| Bosses | B4 | hp | 76 | 76 | 30 | 180 | 1 |   | Yes | Yes |   |   |
| Bosses | B4 | windup\_s | 0.85 | 0.85 | 0.6 | 1.4 | 0.05 |   | Yes | Yes |   |   |
| Bosses | B4 | interval\_s | 3.2 | 3.2 | 2.6 | 6.5 | 0.1 |   | Yes | Yes |   |   |
| Bosses | B5 | hp | 148 | 104 | 30 | 180 | 1 | Yes | Yes | Yes | Yes | Yes |
| Bosses | B5 | windup\_s | 0.9 | 1 | 0.6 | 1.4 | 0.05 | Yes | Yes | Yes | Yes | Yes |
| Bosses | B5 | interval\_s | 5.2 | 5.2 | 2.6 | 6.5 | 0.1 |   | Yes | Yes |   |   |
| Waves | S1W1 | slot\_a\_count | 4 | 4 | 1 | 6 | 1 |   | Yes | Yes |   |   |
| Waves | S1W2 | slot\_a\_count | 3 | 3 | 1 | 5 | 1 |   | Yes | Yes |   |   |
| Waves | S1W2 | slot\_b\_count | 2 | 2 | 1 | 4 | 1 |   | Yes | Yes |   |   |
| Waves | S1W3 | slot\_a\_count | 4 | 4 | 1 | 6 | 1 |   | Yes | Yes |   |   |
| Waves | S1W4 | slot\_a\_count | 3 | 3 | 1 | 5 | 1 |   | Yes | Yes |   |   |
| Waves | S1W4 | slot\_b\_count | 2 | 2 | 1 | 4 | 1 |   | Yes | Yes |   |   |

… (50 more rows in the original file)

**Sheet: Calc\_093**

| Estimate for 0.9.3 (reads the tuning tabs) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Method: FL-DS-014 Rev. F, section 3. All cells are formulas; nothing is typed here. Two-player figures are per seat. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Regular enemies |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Name | hp | hp in test | Damage | Wind-up | Interval | Chance to land | Secs alive in test 1P | Secs alive in test 2P | Secs alive 1P | Secs alive 2P | Attacks each 1P | Attacks each 2P | Life lost each 1P | Life lost each 2P |
| SKT | Skeeter Swarm | 1 | 1 | 1 | 0.8 | 5.2 | 0.21 | 1.82 | 1.63 | 1.82 | 1.63 | 0.3033 | 0.2717 | 0.0637 | 0.057 |
| MUD | Mudcat Lurker | 2 | 2 | 1 | 0.9 | 5.5 | 0.17 | 2.45 | 2.2 | 2.45 | 2.2 | 0.3828 | 0.3438 | 0.0651 | 0.0584 |
| RFT | Drowned Raft Hand | 3 | 3 | 1 | 0.85 | 5.4 | 0.19 | 3.05 | 2.76 | 3.05 | 2.76 | 0.488 | 0.4416 | 0.0927 | 0.0839 |
| CRL | Cypress Crawler | 3 | 3 | 1 | 1 | 6 | 0.14 | 3.05 | 2.77 | 3.05 | 2.77 | 0.4357 | 0.3957 | 0.061 | 0.0554 |
| HAG | Marsh Hag | 4 | 4 | 1 | 0.95 | 4.4 | 0.155 | 3.72 | 3.32 | 3.72 | 3.32 | 0.6953 | 0.6206 | 0.1078 | 0.0962 |
| GTR | Bull Gator | 7 | 7 | 2 | 1.1 | 7.5 | 0.115 | 5.59 | 4.98 | 5.59 | 4.98 | 0.65 | 0.5791 | 0.1495 | 0.1332 |
| LAN | Lantern Man | 5 | 5 | 1 | 0.95 | 5.6 | 0.155 | 4.31 | 3.86 | 4.31 | 3.86 | 0.658 | 0.5893 | 0.102 | 0.0913 |
| CAP | Timber Captain | 9 | 9 | 2 | 1 | 6.5 | 0.14 | 6.79 | 6.24 | 6.79 | 6.24 | 0.9053 | 0.832 | 0.2535 | 0.233 |
| Bosses |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Code | Name | Stage | hp 1P | Damage | Wind-up | Interval | Chance to land | hp 2P | hp removed per s 1P | hp removed per s 2P | Fight secs 1P | Fight secs 2P | Attacks 1P | Attacks 2P | Life lost 1P |
| B1 | Old Snapper | 1 | 58 | 1 | 0.9 | 3.4 | 0.17 | 87 | 2.7126 | 5.1858 | 21.3814 | 16.7767 | 4.9724 | 3.9016 | 0.8453 |
| B2 | Mother Mudcat | 2 | 66 | 1 | 1 | 3.6 | 0.14 | 99 | 2.7126 | 5.1858 | 24.3306 | 19.0907 | 5.2893 | 4.1502 | 0.7405 |
| B3 | The Raft King | 3 | 72 | 1 | 0.9 | 3.2 | 0.17 | 108 | 2.7126 | 5.1858 | 26.5424 | 20.8262 | 6.4738 | 5.0796 | 1.1005 |
| B4 | The Hag Queen | 4 | 76 | 1 | 0.85 | 3.2 | 0.19 | 114 | 2.7126 | 5.1858 | 28.017 | 21.9832 | 6.9178 | 5.428 | 1.3144 |
| B5 | Altamaha-ha | 5 | 104 | 2 | 1 | 5.2 | 0.14 | 156 | 2.7126 | 5.1858 | 38.3391 | 30.0823 | 6.1837 | 4.852 | 1.7314 |
| Waves |   |   | Two-player multiplier |   | 1.8 |   |   |   |   |   |   |   |   |   |   |
| Stage | Wave | Rail secs | Slot A enemy | Slot A count | Slot B enemy | Slot B count | Slot A in 2P | Slot B in 2P | On screen 1P | On screen 2P |   |   |   |   |   |
| 1 | 1 | 10 | SKT | 4 |   | 0 | 8 | 0 | 4 | 8 |   |   |   |   |   |
| 1 | 2 | 12 | SKT | 3 | MUD | 2 | 6 | 4 | 5 | 10 |   |   |   |   |   |
| 1 | 3 | 11 | MUD | 4 |   | 0 | 8 | 0 | 4 | 8 |   |   |   |   |   |
| 1 | 4 | 13 | SKT | 3 | RFT | 2 | 6 | 4 | 5 | 10 |   |   |   |   |   |
| 1 | 5 | 12 | MUD | 3 | RFT | 2 | 6 | 4 | 5 | 10 |   |   |   |   |   |
| 2 | 1 | 11 | SKT | 4 | MUD | 2 | 8 | 4 | 6 | 12 |   |   |   |   |   |
| 2 | 2 | 11 | HAG | 3 |   | 0 | 6 | 0 | 3 | 6 |   |   |   |   |   |
| 2 | 3 | 12 | RFT | 3 | MUD | 2 | 6 | 4 | 5 | 10 |   |   |   |   |   |
| 2 | 4 | 12 | HAG | 2 | SKT | 4 | 4 | 8 | 6 | 12 |   |   |   |   |   |
| 2 | 5 | 13 | HAG | 3 | RFT | 2 | 6 | 4 | 5 | 10 |   |   |   |   |   |
| 3 | 1 | 11 | CRL | 4 |   | 0 | 8 | 0 | 4 | 8 |   |   |   |   |   |
| 3 | 2 | 11 | SKT | 3 | CRL | 2 | 6 | 4 | 5 | 10 |   |   |   |   |   |
| 3 | 3 | 13 | GTR | 2 | MUD | 3 | 4 | 6 | 5 | 10 |   |   |   |   |   |
| 3 | 4 | 12 | CRL | 4 | RFT | 1 | 8 | 2 | 5 | 10 |   |   |   |   |   |
| 3 | 5 | 12 | GTR | 2 | SKT | 3 | 4 | 6 | 5 | 10 |   |   |   |   |   |
| 4 | 1 | 11 | LAN | 3 |   | 0 | 6 | 0 | 3 | 6 |   |   |   |   |   |
| 4 | 2 | 12 | CRL | 3 | HAG | 1 | 6 | 2 | 4 | 8 |   |   |   |   |   |
| 4 | 3 | 12 | LAN | 3 | SKT | 3 | 6 | 6 | 6 | 12 |   |   |   |   |   |
| 4 | 4 | 13 | GTR | 2 | MUD | 2 | 4 | 4 | 4 | 8 |   |   |   |   |   |
| 4 | 5 | 12 | LAN | 2 | HAG | 2 | 4 | 4 | 4 | 8 |   |   |   |   |   |
| 5 | 1 | 12 | RFT | 4 | LAN | 2 | 8 | 4 | 6 | 12 |   |   |   |   |   |
| 5 | 2 | 12 | CAP | 1 | SKT | 4 | 2 | 8 | 5 | 10 |   |   |   |   |   |
| 5 | 3 | 13 | GTR | 2 | CRL | 2 | 4 | 4 | 4 | 8 |   |   |   |   |   |
| 5 | 4 | 12 | HAG | 2 | LAN | 2 | 4 | 4 | 4 | 8 |   |   |   |   |   |
| 5 | 5 | 14 | CAP | 2 | RFT | 2 | 4 | 4 | 4 | 8 |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   | Highest 2P | 12 |   |   |   |   |   |
| Number spawned per stage, one player |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stage | SKT | MUD | RFT | CRL | HAG | GTR | LAN | CAP |   |   |   |   |   |   |   |
| 1 | 10 | 9 | 4 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |
| 2 | 8 | 4 | 5 | 0 | 8 | 0 | 0 | 0 |   |   |   |   |   |   |   |
| 3 | 6 | 3 | 1 | 10 | 0 | 4 | 0 | 0 |   |   |   |   |   |   |   |
| 4 | 3 | 2 | 0 | 3 | 3 | 2 | 8 | 0 |   |   |   |   |   |   |   |
| 5 | 4 | 0 | 6 | 2 | 2 | 2 | 4 | 3 |   |   |   |   |   |   |   |
| Number spawned per stage, two players, per seat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Stage | SKT | MUD | RFT | CRL | HAG | GTR | LAN | CAP |   |   |   |   |   |   |   |
| 1 | 10 | 9 | 4 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |
| 2 | 8 | 4 | 5 | 0 | 8 | 0 | 0 | 0 |   |   |   |   |   |   |   |
| 3 | 6 | 3 | 1 | 10 | 0 | 4 | 0 | 0 |   |   |   |   |   |   |   |
| 4 | 3 | 2 | 0 | 3 | 3 | 2 | 8 | 0 |   |   |   |   |   |   |   |

… (23 more rows and more columns in the original file)

… (5 more sheets in the original file: Calc\_092, Base\_092, Ref\_Tables, Test\_Data, Credits\_Log)
