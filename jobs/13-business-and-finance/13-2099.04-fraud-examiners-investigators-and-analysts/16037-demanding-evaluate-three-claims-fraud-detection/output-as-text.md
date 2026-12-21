# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Claims\_tech\_analysis.xlsx

[Open the file](output/Claims_tech_analysis.xlsx) · Excel workbook, 4.2 MB

**Sheet: Read me**

| Claims technology review: analysis workbook |   |
|---|---|
| Supports the memo to the Technology Selection Committee dated October 20, 2026 |   |
| What this is | The analysis behind the recommendation to sign LatticeHarbor Batch at threshold 80 and withdraw rule R04. Start with Summary, then Vendors. |
| Tracing a number | Figures on every sheet are formulas that count or sum the Claims sheet, so you can filter Claims and get the same answer. Exceptions are the typed scorecard figures, the resampling result quoted on Range, and the "chance not yet shipped" column on Rules. |
| Sources | Claims extract run September 28, 2026; three vendor score logs; protocol v1.4; scorecard of October 1; vendor final submissions; service schedule ADP-PSS-2027-01; costs and hours emails of October 8 and 9; Claims Integrity case summary. |
| CLAIMS COLUMNS |   |
| LH first score | First LatticeHarbor score, logged at about 2:00 am the night after filing. |
| LH best score in hand before ship | Highest score logged before 6:00 am on the claim's ship day. Blank means the unit shipped before any score arrived, or the claim was denied. The next column gives the log time, so it can be found in scorelog\_latticeharbor.csv. |
| Rule hits, Review arm | As in the extract, with "none" where the extract is blank. |
| LH best score before release | The same, but logged before the claim was released to the warehouse. |
| LH last score, SP last score | The score of record used on the scorecard. |
| SP score at filing | The SentryPace row with event = intake. |
| Ship day (2027 terms) | Release date if before 3:00 pm on a ship day, otherwise the next ship day. Ship days are Monday to Saturday except June 19 and July 3. |
| Ordinary, no rule | 1 if no rule hit and not part of the June ring. This is the group a vendor could add to. |
| Weight | Audited ordinary claims stand for the unaudited ones in their cost band. Ring and rule claims count once. Unaudited ordinary claims are zero because nobody reviewed them. |
| Range term | Squared weighted value of each find. Used for the standard error on Range. |
| SHEETS |   |
| Summary | Headline results and checks |
| Inputs | Costs, hours, limits, prices and audit weights |
| Vendors | Each vendor on the same basis |
| Scorecard check | Scorecard reproduced, then cut to usable alerts |
| LH threshold | Value, hours and holds at eight thresholds |
| Hold limit | 8.5% limit by program and month |
| Weekly hours | Hours by week |
| Rules | Value of our rules, and R04 |
| Ring | The June ring |
| Range | Sampling range, what-ifs, Stream |
| Fair treatment | Who gets stopped |
| Assumptions | Choices made and why |

**Sheet: Summary**

| Summary of results |   |   |
|---|---|---|
| Every figure here links to the sheet named beside it |   |   |
| Result | Figure | Where |
| LatticeHarbor Batch at the proposed threshold |   |   |
| Net of running costs, ordinary fraud, a year | 125587 | Vendors |
| Ring allowance, a year | 9710.66 | Ring |
| Annual fee | -60000 | Inputs |
| Net value, a year | 75297.5 | Vendors |
| Low end of 95% range | -3419.08 | Range |
| High end of 95% range | 154014 | Range |
| One-time cost | -24000 | Inputs |
| First 12 months after one-time cost | 51297.5 | Vendors |
| Other vendors, net value a year at default threshold |   |   |
| SentryPace | -216051 | Vendors |
| Veriglass | -106497 | Vendors |
| LatticeHarbor at its default of 70 | 36819 | Vendors |
| Running it |   |   |
| Average review hours a week, proposed (58 available) | 54.7 | Weekly hours |
| Average today | 56.5056 | Weekly hours |
| Highest program-month held, proposed (limit 8.5%) | 0.0784 | Hold limit |
| Program-months over the limit if R04 stays | 7 | Hold limit (of 9) |
| Good customers held a year, today | 4563 | Fair treatment |
| Good customers held a year, proposed | 3296.85 | Fair treatment |
| Withdrawing R04, with or without a vendor |   |   |
| Value a year | 77588.7 | Rules. Not part of the LatticeHarbor figure |
| Checks |   |   |
| Scorecard alerts and confirmed counts reproduced | Yes | Scorecard check |
| Ring loss agrees to case summary (\$20,812.33) | Yes | Ring |
| Threshold sheet agrees to Vendors sheet | Yes | LH threshold |

**Sheet: Inputs**

| Inputs |   |   |   |   |
|---|---|---|---|---|
| Shaded cells are inputs. Change one and the whole workbook follows |   |   |   |   |
| Value | Figure |   |   | Source |
| Fulfillment cost saved per stopped claim | 14.5 |   |   | David Moreno, October 8 |
| Reviewer cost per hour | 58 |   |   | David Moreno, October 8 |
| Cost of holding a good claim | 36 |   |   | David Moreno, October 8 (2025 retention study) |
| Annual factor for pilot weeks | 4.3333 |   |   | David Moreno, October 8. Not applied to the ring |
| Review hours available per week | 58 |   |   | Graciela Lucas, October 9 |
| Minutes: rule hit or SentryPace alert | 28 |   |   | Graciela Lucas, October 9 |
| Minutes: LatticeHarbor alert | 40 |   |   | Graciela Lucas, October 9 |
| Minutes: Veriglass alert | 20 |   |   | Graciela Lucas, October 9 |
| Held-claim limit, share of claims filed | 0.085 |   |   | Service schedule ADP-PSS-2027-01, 3.1 |
| Credit per program-month over the limit | 12500 |   |   | Service schedule, 3.2 |
| Same-day shipping cutoff (hour of day) | 15 |   |   | Service schedule, 2.1: approved before 3:00 pm on a ship day ships that day |
| LatticeHarbor threshold used | 80 |   |   | This review. See LH threshold sheet |
| Rings of 40 or more claims | 3 |   |   | Claims Integrity case history since January 2023 |
| Years covered by that history | 3.5592 |   |   | January 1, 2023 to the case summary date, July 24, 2026 |
| Rings per year | 0.8429 |   |   | Three rings over the period |
| Vendor prices | SentryPace | LatticeHarbor | Veriglass | Source |
| Annual platform fee | 60000 | 60000 | 36000 | Final submissions. LatticeHarbor is Batch on the 12-month term; 36 months is \$51,000 |
| Fee per claim scored | 0.38 | 0 | 1.35 | SentryPace per claim filed, Veriglass per damage claim |
| Claims scored in a year | 80600 |   | 33830.3 | Pilot volume times the annual factor |
| Total fee per year | 90628 | 60000 | 81670.9 | Calculated |
| One-time implementation | 18000 | 24000 | 15000 | Final submissions |
| LatticeHarbor fee on the 36-month term |   | 51000 |   | Final submission |
| LatticeHarbor Stream, added fee |   | 48000 |   | Final submission. Not piloted |
| Warehouse closed days | Date |   |   | Source |
| Holiday | 2026-06-19 |   |   | Protocol v1.4, section 8 |
| Holiday | 2026-07-03 |   |   | Protocol v1.4, section 8 |
| Audit weights (no rule hit, ring removed) | Claims | Audited | Weight | How it is used |
| Unit cost \$500 or more | 6112 | 1532 | 3.9896 | Each audited claim stands for this many like it. Planned draw was 1 in 4 and 1 in 10 |
| Unit cost under \$500 | 10991 | 1076 | 10.2147 | Each audited claim stands for this many like it. Planned draw was 1 in 4 and 1 in 10 |

**Sheet: Vendors**

| What each vendor adds to our rules in a year |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Claims no rule hit. Uses only scores that existed while the unit could still be stopped |   |   |   |   |   |   |
| Measure | SentryPace at 650 (default) | LatticeHarbor at 70 (default) | LatticeHarbor, proposed | Veriglass at 60 (default) | Veriglass at 88 (its best) | How it is worked out |
| Alert threshold | 650 | 70 | 80 | 60 | 88 | Inputs |
| ORDINARY CLAIMS, 12 PILOT WEEKS |   |   |   |   |   |   |
| New alerts (no rule hit, unit not yet shipped) | 595 | 472 | 224 | 595 | 80 | SentryPace and Veriglass score at filing. LatticeHarbor must be logged before the ship day |
| of those, in the random audit | 89 | 81 | 43 | 98 | 17 | Only these were looked at by a reviewer |
| of those, fraud confirmed | 5 | 31 | 25 | 15 | 5 | Raw count behind the estimate |
| Estimated fraud claims in the alerts | 26.1729 | 142.352 | 112.189 | 109.644 | 38.6232 | Audit finds times audit weight |
| Share of new alerts that are fraud | 0.044 | 0.3016 | 0.5008 | 0.1843 | 0.4828 |   |
| Losses avoided | 7491.57 | 50219.9 | 41668.1 | 23247 | 7703.13 | Unit cost + \$14.50 - deductible - salvage, weighted |
| Reviewer time | 16104.7 | 18250.7 | 8661.33 | 11503.3 | 1546.67 | Alerts x minutes x \$58 |
| Good customers held | 20477.8 | 11867.3 | 4025.19 | 17472.8 | 1489.57 | Alerts not fraud x \$36 |
| Net of running costs, 12 weeks | -29090.9 | 20101.9 | 28981.6 | -5729.14 | 4666.9 | Before vendor fee |
| Net of running costs, a year | -126060 | 87108.4 | 125587 | -24826.3 | 20223.2 | x 52/12 |
| RING ALLOWANCE |   |   |   |   |   |   |
| Ring claims stopped, June ring | 2 | 27 | 27 | 0 | 0 | No rule hit, alert in time |
| Net saving on one such ring | 756.007 | 11520.8 | 11520.8 | 0 | 0 | All ring claims were confirmed, so no weighting |
| Allowance for a year | 637.226 | 9710.66 | 9710.66 | 0 | 0 | x rings per year (Inputs) |
| RESULT |   |   |   |   |   |   |
| Vendor fee, a year | -90628 | -60000 | -60000 | -81670.9 | -81670.9 | Inputs |
| Net value, a year | -216051 | 36819 | 75297.5 | -106497 | -61447.7 | After fee, reviewer time and good customers held |
| One-time implementation | -18000 | -24000 | -24000 | -15000 | -15000 | Shown separately, as David asked |
| First 12 months of running, after one-time cost | -234051 | 12819 | 51297.5 | -121497 | -76447.7 |   |
| New review hours a week, ordinary alerts | 23.1389 | 26.2222 | 12.4444 | 16.5278 | 2.2222 | Against 58 in total for rules and vendor |
| SentryPace loses money on new alerts at every threshold from 400 up, before any fee. Veriglass at 88 rests on 5 confirmed claims. |   |   |   |   |   |   |
| Same test at other thresholds | Threshold | New alerts | Confirmed in audit | Net before fee, a year |   |   |
| SentryPace | 500 | 2964 | 27 | -603850 |   |   |
| SentryPace | 600 | 1086 | 12 | -206713 |   |   |
| SentryPace | 700 | 301 | 1 | -73424.9 |   |   |
| SentryPace | 800 | 69 | 0 | -18856.9 |   |   |
| SentryPace | 900 | 15 | 0 | -4099.33 |   |   |
| Veriglass | 50 | 1173 | 17 | -150110 |   |   |
| Veriglass | 70 | 293 | 10 | 8822.65 |   |   |
| Veriglass | 80 | 136 | 5 | 6795.67 |   |   |
| Veriglass | 90 | 65 | 4 | 17774.1 |   |   |
| Veriglass | 95 | 44 | 3 | 13377.7 |   |   |
| VERIGLASS BY PHOTO SOURCE, threshold 60 |   |   |   |   |   |   |
| Photo source | Alerts, all damage claims | New alerts (no rule) | Audited | Confirmed | Net before fee, a year |   |
| Pacific Crest app (through the gateway) | 422 | 405 | 72 | 5 | -58750.1 |   |
| Web, store and call center | 197 | 190 | 26 | 10 | 33923.8 |   |

**Sheet: Scorecard check**

| Why these results differ from the October 1 scorecard |   |   |   |   |
|---|---|---|---|---|
| The scorecard is reproduced exactly, then cut back to alerts we could have used |   |   |   |   |
| Measure | SentryPace | LatticeHarbor | Veriglass | Note |
| Threshold | 650 | 70 | 60 |   |
| Alerts on last score received, recalculated | 977 | 944 | 619 |   |
| Alerts on the scorecard | 977 | 944 | 619 | Typed from pilot\_scorecard.xlsx |
| Confirmed fraud in alerts, recalculated | 480 | 208 | 21 |   |
| Confirmed fraud on the scorecard | 480 | 208 | 21 | Typed from pilot\_scorecard.xlsx |
| Difference | 0 | 0 | 0 | Zero means the scorecard arithmetic is right |
| From confirmed on the scorecard to confirmed we could have used |   |   |   |   |
| Confirmed fraud, last score | 480 | 208 | 21 |   |
| Confirmed fraud, score not influenced by our own review | 150 | 208 | 21 | SentryPace: score at filing. It rescored after each status event, including review closed, so the last score already knew our answer |
| of those, not already held by a rule | 7 | 98 | 15 |   |
| of those, in hand before the unit shipped | 7 | 58 | 15 | LatticeHarbor runs at 2:00 am; same-day shipments have gone by then |
| of those, in the June ring | 2 | 27 | 0 |   |
| Other reasons the scorecard cannot be used for value |   |   |   |   |
| Claims never reviewed, counted as clean | 14495 |   |   | fraud\_ind defaults to N. The audit is a random sample, so weighting it fills this gap |
| Claims reviewed | 4105 |   |   |   |
| Estimated fraud that no rule hit, ordinary claims | 578.521 |   |   | Against 150 confirmed outside the rules (118 in the audit, 32 found by the ring investigation) |
| Retail value of confirmed fraud in alerts | 449780 | 221522 | 19179 | Retail price is not our cost, and includes claims our rules caught or that had shipped |
| Saving at our cost if all of it had been stopped | 159954 | 83516.2 | 5299.72 | Unit cost + \$14.50 - deductible - salvage |

**Sheet: LH threshold**

| LatticeHarbor: choosing the alert threshold |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R04 withdrawn, 12-month Batch price. Ordinary claims plus the ring allowance |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Threshold | New alerts | Audited | Confirmed | Estimated fraud | Share fraud | Net of running costs, year | Ring allowance, year | Net value after fee, year | R04-only claims also alerted | Ring claims alerted | Hours a week, rules + alerts | Program-months over limit | Highest month | PCW Jun | PCW Jul |
| 60 | 609 | 101 | 35 | 164.535 | 0.2702 | 71224.2 | 9710.66 | 20934.9 | 36 | 27 | 77.3111 | 8 | 0.0998 | 0.0975 | 0.0894 |
| 65 | 556 | 92 | 34 | 160.545 | 0.2888 | 82382.3 | 9710.66 | 32093 | 33 | 27 | 74.2 | 5 | 0.097 | 0.095 | 0.0854 |
| 70 | 472 | 81 | 31 | 142.352 | 0.3016 | 87108.4 | 9710.66 | 36819 | 29 | 27 | 69.3111 | 3 | 0.0919 | 0.0919 | 0.08 |
| 75 | 361 | 66 | 28 | 124.158 | 0.3439 | 105005 | 9710.66 | 54715.8 | 24 | 27 | 62.8667 | 1 | 0.0862 | 0.0862 | 0.0751 |
| 80 | 224 | 43 | 25 | 112.189 | 0.5008 | 125587 | 9710.66 | 75297.5 | 14 | 27 | 54.7 | 0 | 0.0784 | 0.0784 | 0.0681 |
| 85 | 150 | 29 | 18 | 71.812 | 0.4787 | 91190.1 | 9710.66 | 40900.8 | 10 | 27 | 50.3667 | 0 | 0.0744 | 0.0744 | 0.0671 |
| 90 | 76 | 15 | 8 | 31.9164 | 0.42 | 38766.8 | 8331.73 | -12901.5 | 3 | 23 | 45.6444 | 0 | 0.0691 | 0.0691 | 0.0632 |
| 95 | 9 | 1 | 1 | 3.9896 | 0.4433 | 3824.64 | 3617.07 | -52558.3 | 1 | 10 | 41.0889 | 0 | 0.0616 | 0.0616 | 0.0598 |
| 80 gives the highest net value and is the lowest threshold that fits both the 58 hours and the 8.5% limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| R04-only claims would become ordinary claims once R04 goes. All of those scoring at or above the threshold on the first nightly run are counted in hours and in the limit, though some would ship first. Their value is left out (see Range). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The threshold was picked on the same data it is valued on, so it may flatter the result. As a check, 80 was also the best of 70, 75, 80 and 85 in June and in July to August taken separately. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Did the alert come in time? Threshold 80, no rule hit, ring included |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In time | 251 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Any time | 434 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Share | 0.5783 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Same test on each part of the pilot, net of running costs (ordinary claims, not annualized) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Threshold | June | July to August |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 70 | 8594.59 | 11507.3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 75 | 10447.5 | 13784.4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 80 | 11467.6 | 17513.9 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 85 | 7287.1 | 13756.8 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Hold limit**

| Held claims against the 8.5% limit, by program and month |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Service schedule 3.1. August covers filings to the 23rd only |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Program | Month | Claims filed | Held by rules today | Only R04 hit | New LH alerts | R04-only with LH alert | Rules today | Rules + LatticeHarbor | Rules without R04 | Proposed: no R04 + LatticeHarbor | Room left (claims) | Rules + SentryPace at 650 | No R04 + SentryPace at 650 |
| PCW | 2026-06 | 3200 | 251 | 63 | 60 | 3 | 0.0784 | 0.0972 | 0.0587 | 0.0784 | 21 | 0.1122 | 0.0966 |
| PCW | 2026-07 | 3277 | 284 | 88 | 25 | 2 | 0.0867 | 0.0943 | 0.0598 | 0.0681 | 55 | 0.1147 | 0.094 |
| PCW | 2026-08 | 2342 | 165 | 47 | 28 | 3 | 0.0705 | 0.0824 | 0.0504 | 0.0636 | 50 | 0.0969 | 0.082 |
| UNM | 2026-06 | 2195 | 166 | 45 | 36 | 1 | 0.0756 | 0.092 | 0.0551 | 0.072 | 28 | 0.108 | 0.0916 |
| UNM | 2026-07 | 2160 | 162 | 58 | 36 | 1 | 0.075 | 0.0917 | 0.0481 | 0.0653 | 42 | 0.113 | 0.0935 |
| UNM | 2026-08 | 1659 | 134 | 44 | 18 | 2 | 0.0808 | 0.0916 | 0.0542 | 0.0663 | 31 | 0.1109 | 0.0928 |
| BRL | 2026-06 | 1364 | 108 | 31 | 18 | 1 | 0.0792 | 0.0924 | 0.0565 | 0.0704 | 19 | 0.11 | 0.0946 |
| BRL | 2026-07 | 1381 | 115 | 31 | 16 | 1 | 0.0833 | 0.0949 | 0.0608 | 0.0731 | 16 | 0.1253 | 0.1086 |
| BRL | 2026-08 | 1022 | 68 | 18 | 14 | 0 | 0.0665 | 0.0802 | 0.0489 | 0.0626 | 22 | 0.0978 | 0.0822 |
| All |   | 18600 | 1453 | 425 | 251 | 14 | 0.0781 | 0.0916 | 0.0553 | 0.0695 |   | 0.1102 | 0.093 |
| Program-months over 8.5% |   |   |   |   |   |   | 1 | 7 | 0 | 0 |   | 9 | 7 |
| Credits a year if the pilot pattern held (36 program-months) |   |   |   |   |   |   | 50000 | 350000 | 0 | 0 |   | 450000 | 350000 |
| Average review hours a week (58 available) |   |   |   |   |   |   | 56.5056 | 70.45 | 39.9778 | 54.7 |   | 79.7222 | 67.2389 |
| Credits are exposure, not a forecast. They are not in the value figures. The limit counts every held claim, whatever sent it to review (1.2). |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Weekly hours**

| Reviewer hours by week against 58 available |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pilot weeks, Monday to Sunday |   |   |   |   |   |   |   |   |   |   |   |
| Week | Starting | Claims | Rule hits | Only R04 hit | New LH alerts | R04-only with LH alert | Hours: rules today | Hours: rules + LatticeHarbor | Hours: proposed | Of which ring alerts | Backlog carried over, proposed |
| 1 | 2026-06-01 | 1547 | 115 | 33 | 21 | 2 | 53.6667 | 67.6667 | 53.6 | 0 | 0 |
| 2 | 2026-06-08 | 1557 | 119 | 30 | 30 | 0 | 55.5333 | 75.5333 | 61.5333 | 5.3333 | 3.5333 |
| 3 | 2026-06-15 | 1579 | 114 | 30 | 33 | 0 | 53.2 | 75.2 | 61.2 | 11.3333 | 6.7333 |
| 4 | 2026-06-22 | 1531 | 124 | 33 | 19 | 3 | 57.8667 | 70.5333 | 57.1333 | 1.3333 | 5.8667 |
| 5 | 2026-06-29 | 1585 | 136 | 38 | 31 | 0 | 63.4667 | 84.1333 | 66.4 | 0 | 14.2667 |
| 6 | 2026-07-06 | 1538 | 132 | 41 | 16 | 1 | 61.6 | 72.2667 | 53.8 | 0 | 10.0667 |
| 7 | 2026-07-13 | 1529 | 138 | 55 | 12 | 1 | 64.4 | 72.4 | 47.4 | 0 | 0 |
| 8 | 2026-07-20 | 1531 | 114 | 32 | 17 | 2 | 53.2 | 64.5333 | 50.9333 | 0 | 0 |
| 9 | 2026-07-27 | 1521 | 130 | 38 | 16 | 0 | 60.6667 | 71.3333 | 53.6 | 0 | 0 |
| 10 | 2026-08-03 | 1536 | 108 | 39 | 21 | 2 | 50.4 | 64.4 | 47.5333 | 0 | 0 |
| 11 | 2026-08-10 | 1564 | 104 | 29 | 22 | 1 | 48.5333 | 63.2 | 50.3333 | 0 | 0 |
| 12 | 2026-08-17 | 1582 | 119 | 27 | 13 | 2 | 55.5333 | 64.2 | 52.9333 | 0 | 0 |
| Average |   |   |   |   |   |   | 56.5056 | 70.45 | 54.7 |   |   |
| Weeks over |   |   |   |   |   |   | 4 | 12 | 3 |   |   |
| Highest |   |   |   |   |   |   | 64.4 | 84.1333 | 66.4 |   | 14.2667 |

**Sheet: Rules**

| What each of our own rules is worth on its own |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Claims where only that rule fired, 12 pilot weeks. All were reviewed before release |   |   |   |   |   |   |   |   |   |
| Rule | Claims | Confirmed | Share fraud | Losses avoided | Reviewer time | Good customers held | Net, 12 weeks | Net, a year | Rule |
| R01 | 92 | 21 | 0.2283 | 6341.49 | 2490.13 | 2556 | 1295.36 | 5613.21 | Second claim on same serial or line within 90 days |
| R02 | 150 | 41 | 0.2733 | 11008.6 | 4060 | 3924 | 3024.64 | 13106.8 | Claim within 30 days of enrollment |
| R03 | 229 | 65 | 0.2838 | 21893.3 | 6198.27 | 5904 | 9791.06 | 42427.9 | New ship-to address, differs from billing |
| R04 | 425 | 21 | 0.0494 | 8142.25 | 11503.3 | 14544 | -17905.1 | -77588.7 | Loss or theft claim to a ZIP on the 2019 High-Loss list |
| R05 | 100 | 37 | 0.37 | 12405 | 2706.67 | 2268 | 7430.3 | 32198 | Device seen on network after reported loss |
| R06 | 134 | 42 | 0.3134 | 13022.5 | 3626.93 | 3312 | 6083.56 | 26362.1 | Deductible card name does not match |
| R09 | 138 | 11 | 0.0797 | 3554.94 | 3735.2 | 4572 | -4752.26 | -20593.1 | Third or later claim in 12 months. Underwriter condition, must stay |
| R04 against other loss and theft claims |   |   |   |   |   |   |   |   |   |
| Fraud share, R04 only |   |   |   |   |   |   |   | 0.0494 |   |
| Estimated fraud share, loss and theft claims no rule hit (ring removed) |   |   |   |   |   |   |   | 0.0516 |   |
| A listed ZIP carries no more fraud than any other loss or theft claim. Review hours freed each week by withdrawing R04: |   |   |   |   |   |   |   | 16.5278 |   |
| The R04 saving does not need a vendor and is not counted in the LatticeHarbor value. Reviewer time is freed, not a cash saving: the team stays the same size. |   |   |   |   |   |   |   |   |   |
| R04-only claims LatticeHarbor would have flagged on its first run (80 or more) |   |   |   |   |   |   |   |   |   |
| Claim | Filed | First LH score | Confirmed | Saving | Chance not yet shipped | Expected net |   |   |   |
| 40721070 | 2026-06-03 15:00 | 95 | Y | 532.57 | 1 | 493.903 |   |   |   |
| 40723923 | 2026-06-06 12:06 | 84 | N | 263.55 | 0.1969 | -14.7019 |   |   |   |
| 40739906 | 2026-06-22 18:23 | 83 | Y | 275.62 | 1 | 236.953 |   |   |   |
| 40741600 | 2026-06-24 08:51 | 86 | Y | 400.59 | 0 | 0 |   |   |   |
| 40743780 | 2026-06-26 12:53 | 86 | Y | 524.94 | 0.2989 | 145.347 |   |   |   |
| 40760025 | 2026-07-12 18:52 | 86 | Y | 248.04 | 1 | 209.373 |   |   |   |
| 40761410 | 2026-07-14 00:08 | 92 | Y | 245.86 | 0 | 0 |   |   |   |
| 40768451 | 2026-07-21 09:35 | 80 | Y | 422 | 0 | 0 |   |   |   |
| 40771282 | 2026-07-23 19:23 | 88 | Y | 484.79 | 1 | 446.123 |   |   |   |
| 40782079 | 2026-08-03 21:20 | 89 | Y | 402.61 | 1 | 363.943 |   |   |   |
| 40786093 | 2026-08-07 20:57 | 85 | N | 233.74 | 1 | -74.6667 |   |   |   |
| 40788585 | 2026-08-10 14:27 | 91 | Y | 418.45 | 0.962 | 365.352 |   |   |   |
| 40795918 | 2026-08-17 17:24 | 87 | Y | 507.09 | 1 | 468.423 |   |   |   |
| 40799393 | 2026-08-20 20:58 | 84 | N | 361.53 | 1 | -74.6667 |   |   |   |
| Total |   |   |   |   |   | 2565.38 |   |   |   |
| These claims were held, so when they would have shipped is estimated: the share of unheld claims filed the same weekday and hour that were still here at the 2:00 am run. |   |   |   |   |   |   |   |   |   |

**Sheet: Ring**

| The organized ring in June |   |   |
|---|---|---|
| Counted separately because it is one event, not a weekly rate. Case details are held by Claims Integrity |   |   |
| Measure | Figure | Note |
| Claims in the ring | 58 | All 58 scored 80 or more at some point, as LatticeHarbor says |
| held by our rules | 14 | Denied |
| shipped | 44 | 12 were in the audit draw, 32 carry review arm LNK |
| Loss on shipped units | 20812.3 | Agrees to the case summary |
| Shipped units a nightly alert at the proposed threshold would have stopped | 27 | The rest shipped the same day, or before enough links existed |
| Saving on those units | 12564.8 |   |
| Reviewer time on them | 1044 |   |
| Net saving on one ring like this | 11520.8 |   |
| Rings a year | 0.8429 | Three since January 2023 |
| Allowance a year | 9710.66 | Used in the net value |
| If treated as a weekly rate instead (wrong) | 49923.2 | Would assume more than four such rings a year |
| First night any ring claim scored 80 or more | June 12, 2026 | Well before the pattern was spotted by hand. Faster blocking of addresses is a likely further gain, not counted |

**Sheet: Range**

| How sure we can be of the LatticeHarbor figure |   |   |   |   |
|---|---|---|---|---|
| Sampling range first, then what happens if an assumption is wrong |   |   |   |   |
| Sampling range | Low | Middle | High | Note |
| Net of running costs, ordinary claims, a year |   | 125587 |   |   |
| Standard error |   | 40161.5 |   | Root of the summed squares of each audited find times its weight. Covers the luck of the audit draw and of the twelve weeks |
| 95% range before fee | 46870.3 | 125587 | 204304 | A 10,000-draw resampling of the audit gave \$51,000 to \$208,000 |
| Add ring allowance, less fee | -50289.3 | -50289.3 | -50289.3 |   |
| Net value, a year | -3419.08 | 75297.5 | 154014 | Rests on 25 confirmed fraud claims among 43 audited alerts |
| Chance the year comes out above zero |   | 0.9696 |   | Sampling only, assuming the other inputs hold |
| Break-even share of alerts confirmed as fraud, with ring allowance (pilot estimate on Vendors) |   | 0.3104 |   | Use as the renewal test at month nine |
| If an assumption is wrong | Net value, a year | Change from base |   | What was changed |
| Base case | 75297.5 | 0 |   | Threshold 80, Batch, 12-month price, R04 withdrawn |
| Warehouse cannot pull back a claim already released | 66223.7 | -9073.85 |   | Score must arrive before release, not just before shipping |
| No ring that year | 65586.9 | -9710.66 |   | Ring allowance removed |
| Reviewers confirm three quarters of what the audit did | 27509.4 | -47788.1 |   | The audit took about 14 days a claim, after shipping. Before release we have one to three days |
| Holding a good customer costs twice as much | 57855 | -17442.5 |   | \$72 in place of \$36 |
| Alerts take 50 minutes, not 40 | 65694.4 | -9603.1 |   | Time study was done on pilot cases |
| Threshold 75 | 54715.8 | -20581.8 |   | Also breaks the 58 hours and the 8.5% limit |
| Threshold 85 | 40900.8 | -34396.8 |   | Fallback when hours or the limit run tight |
| Planned audit weights (4 and 10) in place of actual | 75317 | 19.4983 |   | Method check |
| Count R04-only claims LatticeHarbor would catch | 86414.2 | 11116.7 |   | Likely, but ship time had to be estimated, so left out of the base |
| 36-month term at \$51,000 | 84297.5 | 9000 |   | Saves \$9,000 a year but commits \$153,000 |
| Breaks even if reviewers confirm this share of what the audit did | 0.6061 |   |   |   |
| Would the real-time edition (Stream) pay? | At 80 | At 85 |   | Note |
| New alerts, ordinary claims | 348 | 242 |   | Every unheld claim whose first nightly score reached the threshold, as if none had shipped. Generous, since a nightly run sees links that came later in the day |
| Net of running costs, a year | 205129 | 161317 |   |   |
| Gain over Batch at 80, before the Stream fee | 69831.9 | 26019.5 |   |   |
| Gain after the \$48,000 Stream fee | 21831.9 | -21980.5 |   |   |
| Hours a week with rules (58 available) | 62.0889 | 55.9778 |   |   |

**Sheet: Fair treatment**

| Who gets stopped: alert rates on customers not confirmed as fraud |   |   |   |   |
|---|---|---|---|---|
| A screen on the data we have. It is not a demographic test |   |   |   |   |
| Claims not confirmed as fraud | ZIPs on R04 list | All other ZIPs | Times as likely | Note |
| SentryPace alert at filing (650), no rule hit | 0.2233 | 0.026 | 8.5763 | 24% of the model is a regional loss index on ship-to ZIP. Its ZIP reason code appears only on ZIPs on our R04 list |
| LatticeHarbor alert in time (80), no rule hit | 0.0053 | 0.012 | 0.4456 | ZIP is used only to match addresses |
| LatticeHarbor alert at any time (last score 80), no rule hit | 0.0053 | 0.0205 | 0.2609 | Larger count, same question |
| Held by any rule today | 0.3709 | 0.0363 | 10.2185 | R04 drives the gap |
| Held by a rule other than R04 alone | 0.0311 | 0.0363 | 0.8573 | What remains once R04 is withdrawn |
| Good customers held | 12 weeks | A year |   | Note |
| Held by rules today | 1053 | 4563 |   |   |
| Released by withdrawing R04 | -404 | -1750.67 |   |   |
| Added by LatticeHarbor (estimated) | 111.811 | 484.514 |   | Excludes up to 3 R04-only claims that LatticeHarbor would alert on |
| Held under the proposal | 760.811 | 3296.85 |   |   |
| LatticeHarbor alerts in time, ordinary claims | Claims, no rule | New alerts | Rate | Note |
| PCW | 8083 | 92 | 0.0114 |   |
| UNM | 5544 | 84 | 0.0152 |   |
| BRL | 3476 | 48 | 0.0138 |   |
| APP | 4683 | 57 | 0.0122 |   |
| WEB | 7686 | 101 | 0.0131 |   |
| CALL | 3181 | 40 | 0.0126 |   |
| STORE | 1553 | 26 | 0.0167 |   |
| LOSS | 4833 | 118 | 0.0244 |   |
| THEFT | 1275 | 27 | 0.0212 |   |
| DAMAGE | 7496 | 55 | 0.0073 |   |
| MALF | 3499 | 24 | 0.0069 |   |
| We hold no age, language or other personal characteristics in this extract, so this cannot show the absence of unfair effects. The memo asks for a fuller test before switch-on. |   |   |   |   |

… (2 more sheets in the original file: Assumptions, Claims)

## Claims\_tech\_committee\_memo.docx

[Open the file](output/Claims_tech_committee_memo.docx) · Word document, 97 KB

**To** Technology Selection Committee (Steven Chavez, chair)

**From** Natalie Tesfaye, Claims Integrity, for Virginia Riley

**Date** October 20, 2026, for the meeting on October 22

#### Recommendation

**Sign LatticeHarbor Link Graph Batch for 12 months, set to alert at 80, and withdraw our own rule R04 before it starts. Do not sign SentryPace or Veriglass.**

- **Value.** About \$75,000 a year after the fee, reviewer time and the cost of holding good customers. The evidence is thin: the 95% range runs from about break-even (-\$3,000) to \$154,000. Setup is a further \$24,000 once, so the first 12 months net about \$51,000.

- **Fit.** Review work would average 55 of the 58 hours we have each week. Held claims would peak at 7.8% of a program’s monthly claims, under the 8.5% limit that starts January 1. Neither works if R04 stays.

- **Why not SentryPace, the scorecard leader.** The scorecard used its last score, which SentryPace updated each time a claim’s status changed, including after our reviewers closed it. At filing, it flagged 150 of the 550 confirmed fraud claims, and our rules were already holding 143 of those. It also scores customers partly on ZIP code.

Table 1. What each tool adds to our rules

|                                               | **SentryPace at 650** | **LatticeHarbor at 80** | **Veriglass at 60** |
|-----------------------------------------------|-----------------------|-------------------------|---------------------|
| New alerts in the 12-week pilot\*             | 595                   | 224                     | 595                 |
| Estimated share that is fraud                 | 4%                    | 50%                     | 18%                 |
| Losses avoided, a year                        | \$32,000              | \$181,000               | \$101,000           |
| Allowance for organized rings, a year         | \$1,000               | \$10,000                | \$0                 |
| Reviewer time and good customers held, a year | -\$159,000            | -\$55,000               | -\$126,000          |
| Vendor fee, a year                            | -\$91,000             | -\$60,000               | -\$82,000           |
| **Net value, a year**                         | **-\$216,000**        | **\$75,000**            | **-\$106,000**      |
| One-time setup                                | -\$18,000             | -\$24,000               | -\$15,000           |

\*Claims no rule had hit, scored before the unit shipped, June ring excluded. No SentryPace or Veriglass threshold covers its fee. Figures are rounded.

#### Decisions needed on Thursday

1.  Select LatticeHarbor Batch on the 12-month term at \$60,000 a year, subject to Compliance sign-off and the contract terms in this memo.

2.  Withdraw R04 from January 1. It gives up about \$35,000 a year in fraud caught but saves about \$113,000 in reviewer time and good customers held. That is \$78,000 a year, not counted in Table 1, and it should go ahead even if we sign nobody.

3.  Decline SentryPace and Veriglass.

4.  Set the threshold at 80, and let Claims Integrity raise it to 85 when hours or the held-claim limit run tight.

#### Why this differs from the scorecard

The scorecard’s arithmetic is right and I can reproduce it. It answers how well each tool’s last score matches the outcome. The committee needs to know what each tool would catch that we now miss, while we can still stop the unit.

Table 2. From the scorecard to fraud we could have stopped

| **Confirmed fraud in alerts, default thresholds** | **SentryPace** | **LatticeHarbor** | **Veriglass** |
|---------------------------------------------------|----------------|-------------------|---------------|
| On the scorecard                                  | 480            | 208               | 21            |
| Using a score our own review had not influenced   | 150            | 208               | 21            |
| and not already held by one of our rules          | 7              | 98                | 15            |
| **and scored before the unit shipped**            | **7**          | **58**            | **15**        |

- **Most claims were never reviewed.** The file counts 14,495 of 18,600 claims as clean only because nobody looked at them. The random audit fills that gap. It suggests about 580 ordinary fraud claims got past our rules in 12 weeks.

- **Vendor dollar figures are retail value.** They include claims our rules caught and units that had shipped. I used Finance’s saving: unit cost plus \$14.50, less deductible and salvage.

- **One ring flatters LatticeHarbor.** A single organized ring in June accounts for 58 of its 208 finds, and 27 of the 58 we could have stopped. We have had three rings that size since January 2023, so I allow for 0.84 a year. Scaling up the pilot would assume more than four.

#### How it would run day to day

- **Each night at 2:00 am** LatticeHarbor scores the previous day’s claims. Alerts at 80 or above on claims that have not shipped go to a reviewer that morning. Units that shipped the same day are gone: 251 of 434 alerts (58%) would have arrived in time.

- **Rule hits come first.** A claim with a rule hit and an alert is reviewed once, as a rule hit.

- **Alerts on shipped units** go to investigators as a weekly list, outside the review queue. We recover nothing on them, but they can expose a ring early.

- **Busy weeks.** Three of the 12 pilot weeks would have passed 58 hours, the worst at 66. The backlog would have peaked at about 14 hours and cleared within two weeks.

- **Keeping under the limit.** Track held claims daily by program. If one reaches 7.5% for the month, raise the threshold to 85 until month end. Each breach costs a \$12,500 credit, and two in six months let the partner audit our criteria.

Figure 1. LatticeHarbor by alert threshold, with R04 withdrawn

(picture: Two bar charts by alert threshold 70 to 90. Net value peaks at \$75,000 at threshold 80. Review hours fall from 69 at 70 to 55 at 80, under the 58 available.)

**R04 has to go.** It holds loss and theft claims shipped to 11 ZIP codes on a list unchanged since 2019. Where it was the only rule to fire, 4.9% of 425 claims were fraud. The estimate for other loss and theft claims is 5.2%, so the list finds nothing special. Withdrawing it frees 16.5 review hours a week. R09 stays, because the underwriter requires it. Our other rules pay their way.

Table 3. Held claims and hours, pilot weeks replayed. Each “month” is one program in one month

|                                            | **Held, all claims** | **Highest month** | **Months over 8.5% (of 9)** | **Hours a week** |
|--------------------------------------------|----------------------|-------------------|-----------------------------|------------------|
| Rules today                                | 7.8%                 | 8.7%              | 1                           | 56.5             |
| Rules today + LatticeHarbor at 80          | 9.2%                 | 9.7%              | 7                           | 70.5             |
| **Proposed: no R04 + LatticeHarbor at 80** | **7.0%**             | **7.8%**          | **0**                       | **54.7**         |
| No R04 + SentryPace at 650                 | 9.3%                 | 10.9%             | 7                           | 67.2             |

#### How sure we can be of the value

The estimate rests on 25 confirmed fraud claims among 43 audited alerts. From sampling alone, the chance that a year comes out above zero is about 97%. Other assumptions matter as much:

Table 4. What would move the \$75,000

| **If this changes**                                                                            | **Net value, a year** |
|------------------------------------------------------------------------------------------------|-----------------------|
| Reviewers confirm only three quarters of what the audit did, having days rather than two weeks | \$28,000              |
| No organized ring that year                                                                    | \$66,000              |
| Warehouse cannot pull back a claim approved after 3:00 pm                                      | \$66,000              |
| Threshold runs at 85 all year                                                                  | \$41,000              |

- **Take the 12-month term.** It costs \$9,000 a year more than the 36-month price, but avoids committing \$153,000 on this evidence. At month nine, renew only if more than 31% of new alerts are confirmed as fraud. That is break-even; the pilot suggests 50%.

- **Some of this is time, not cash.** The review team stays the same size, so freed hours do not cut payroll.

- **Leave the real-time edition, Stream, for now.** It was not in the pilot. At best it adds about \$22,000 a year after its \$48,000 fee, and it would need 62 review hours a week.

- **Also assumed.** 2027 volume, approval times and fraud look like the pilot. I chose 80 on the same data that values it, though it was also the best of 70, 75, 80 and 85 in June and in July to August separately. The workbook lists every assumption.

#### Claims handling and fair treatment

No legal texts were in my file, so Victoria should confirm the references below and how they apply.

- **An alert is a reason to look, never a reason to deny.** The reviewer needs evidence from the claim itself. The file records the alert, the linked claims and what the reviewer found. Claims Integrity approves any denial that tells a customer we suspect fraud.

- **The clock keeps running on held claims.** California’s claims rules (10 CCR 2695.5 and 2695.7) give 15 days to acknowledge a claim and 40 days to decide after proof of claim, with written reasons for a denial. Our reviews close in one to three days, so this is manageable. Suspected-fraud referrals to the state continue through Tamarack.

- **ZIP code is the main exposure.** 10 CCR 2695.7(a) bars discrimination in claims settlement on personal characteristics and on the territory of the person or property insured. Insurance Commissioner Bulletin 2022-5 warns about sending claims to investigation by ZIP code or algorithm. Both bear on R04 and on SentryPace. In R04’s ZIP codes, SentryPace flagged 22% of customers with no rule hit and no confirmed fraud, against 2.6% elsewhere.

- **LatticeHarbor says it does not use age, name, language, ZIP code or neighborhood as a risk input.** Among the same kind of customers it flagged 0.5% in those ZIP codes and 1.2% elsewhere. That is not proof of fairness. Families, apartment buildings and shelters share addresses and phones, so a shared address alone must not decide a claim.

- **Fewer good customers would be held:** about 3,300 a year, down from 4,600.

#### What must be in place before switch-on

Target go-live is February 1, 2027: ten weeks from a mid-November signature, plus a margin. Owners are my proposals.

| **What**                                                                                                   | **Owner**                           | **By**           |
|------------------------------------------------------------------------------------------------------------|-------------------------------------|------------------|
| Compliance sign-off on the contract, R04 withdrawal and reviewer guidance                                  | Victoria Esposito                   | Before signature |
| Contract signed (price held to January 31, 2027)                                                           | Marisol Perry                       | November 13      |
| 30 days’ written notice to the three partners and Tamarack: R04 out January 1, LatticeHarbor in February 1 | Marisol Perry, Victoria Esposito    | December 1       |
| Daily count of held claims by program and month                                                            | Jamal Hart                          | January 1        |
| Warehouse step to pull an alerted claim before it ships                                                    | Graciela Lucas                      | January 15       |
| Reviewer guide and training on linked claims, file notes and denials                                       | Graciela Lucas, Claims Integrity    | January 22       |
| 24 months of history loaded, then a one-week silent run that matches pilot alert rates                     | Jamal Hart                          | January 29       |
| Fair-treatment test of alerts by area, language and channel, repeated quarterly                            | Claims Integrity, Victoria Esposito | January 29       |
| Small random audit of shipped claims, about five a week, to show what we miss                              | Graciela Lucas                      | February 1       |

#### What goes in the contract

- 12 months at \$60,000, renewable at the same price at our choice. \$24,000 setup covers loading our history.

- Scores delivered by 3:00 am, with a fee credit and same-day notice when a run is late. We cannot hold claims to wait for it.

- Partner data used only for our programs, never to build products for others. Deleted within 60 days of the end, with a certificate.

- A warranty that age, name, language, ZIP code and neighborhood are not risk inputs, and notice before that changes.

- We control the threshold. 45 days’ notice of scoring changes, and the right to stay on a release for 12 months.

- Link types and linked claims shown on every alert, and kept for our files, the underwriter and regulators.

- Stream pricing and the \$9,000 trial kept open, with no obligation. Security, breach-notice and privacy terms set by Compliance.

#### The two we do not pick

These are written so Virginia can use them on the calls. Please do not share one vendor’s price or results with another.

- **SentryPace.** It scores at the moment of filing and fits our reviewers’ screen, which are real strengths. At filing it added little to the rules we already run. It also uses ship-to ZIP code, and its terms keep customer data for 36 months to train a shared model, which our 2027 partner terms do not allow. We would look again at a version without ZIP code or pooled data, judged on the filing score.

- **Veriglass.** Its image checks look promising on photos that arrive untouched: 10 of the 26 such alerts we audited were fraud, though that volume alone would not cover its fee. Two thirds of its alerts (422 of 619) came from app photos that a partner system had compressed and stripped of camera data, which the tool reads as warning signs, and most of those we audited were good claims. We would look again if that photo path changes. The next realistic window for that is September 2027.
