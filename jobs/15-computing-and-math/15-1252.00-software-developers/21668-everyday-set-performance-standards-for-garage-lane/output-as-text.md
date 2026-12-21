# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exhibit\_C\_Math.xlsx

[Open the file](output/Exhibit_C_Math.xlsx) · Excel workbook, 1.1 MB

**Sheet: Standards**

| Exhibit C numbers: what we set, what Olive Street needs, what LaneLink has shown |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Olive Street Garage, fall 2026. Blue on yellow = the standard itself. Change one and every check on this and the other tabs moves. |   |   |   |   |   |   |   |   |   |   |
| Ref | Standard | How it is counted | Standard set | Unit | Most Olive Street can live with | LaneLink, June pilot | Estimate at 20 msgs/s (all seven garages) | Meets the need? | LaneLink can hit it? | Where the limit comes from |
| Gate decision: from credential read to gate told to open |   |   |   |   |   |   |   |   |   |   |
| C-2.1 | In, plate | average | 0.8 | seconds | 2.2079 | 0.42 | 0.491 | Yes | Yes | Entry tab. How slow this one could be with the other two at standard |
| C-2.1 | In, reservation code | average | 1 | seconds | 1.704 | 0.58 | 0.6726 | Yes | Yes | Entry tab, same |
| C-2.1 | In, card tap | average | 1.5 | seconds | 2.9079 | 0.95 | 1.0688 | Yes | Yes | Entry tab, same |
| C-2.1 | Out, plate, nothing owed | average | 0.8 | seconds | 1.6224 | 0.47 | 0.5555 | Yes | Yes | Exit tab. How slow this one could be with the other at standard |
| C-2.1 | Out, card tap, LaneLink part | average | 1 | seconds | 3.4673 | 0.6 | 0.7154 | Yes | Yes | Exit tab, same. Card company time is separate |
| C-2.1 | In, plate | 99 of 100 | 2 | seconds | none | 1.31 | 1.5431 | — | Yes | No separate limit. The average controls the line; this catches stragglers. Set from what LaneLink does, plus room |
| C-2.1 | In, reservation code | 99 of 100 | 2.5 | seconds | none | 1.71 | 2.0079 | — | Yes | Same |
| C-2.1 | In, card tap | 99 of 100 | 3.5 | seconds | none | 2.48 | 2.8143 | — | Yes | Same |
| C-2.1 | Out, plate, nothing owed | 99 of 100 | 2 | seconds | none | 1.42 | 1.6732 | — | Yes | Same |
| C-2.1 | Out, card tap, LaneLink part | 99 of 100 | 2 | seconds | none | n/a | 1.6952 | — | Yes | Same. Bench only: the pilot sheet does not split our 99 of 100 from the card company |
| Keeping up |   |   |   |   |   |   |   |   |   |   |
| C-2.2 | New reservation works at the lane | 99 of 100 | 45 | seconds | 73.1 | 26 | 31.7778 | Yes | Yes | Reservations tab. Quickest anyone in June got from buying to the gate |
| C-2.3 | Count and FULL sign updated | 99 of 100 | 20 | seconds | 32.3 | 14 | 17.1111 | Yes | Yes | FULL sign tab. Time for 15 cars at the busiest burst |
| C-2.4 | Tablet look-up | 95 of 100 | 3 | seconds | none | 1.9 | 2.3222 | — | Yes | Garage walk notes: "couple of seconds would be great", now 10+ |
| Staying up |   |   |   |   |   |   |   |   |   |   |
| C-2.5 | Down during Event Windows | total, Sept 10 to Dec 31 | 10 | minutes | 10 | 4 | 1.8705 | Yes | Yes | Downtime tab. Pilot had one 4-minute stop in 28 days |
| C-2.6 | Down at other times | per month | 2 | hours | 2 | 0.0667 | 0.0667 | Yes | Yes | Garage walk notes |
| C-2.7 | Lanes take over when the internet drops | every time | 30 | seconds | 52.6357 | 14 | 14 | Yes | Yes | Internet drop tab. Time until a lane is full. A takeover happens at the lane, so load does not slow it |
| C-2.8 | Lanes keep going alone, time | at least | 13 | hours | 12.25 | 6 | not tested | Yes | Test first | Internet drop tab. Longest Event Window. NOT PROVEN: longest drill is 6 hours |
| C-2.8 | Lanes keep going alone, cars | at least, per garage | 4400 | cars | 4380 | 1180 | not tested | Yes | Test first | Load and close tab. Busiest Olive day. NOT PROVEN: longest drill was 1,180 |
| C-2.9 | Stored cars all uploaded after reconnecting | every time | 30 | minutes | 38.74 | 6 | 22.3729 | Yes | Yes | Internet drop tab. Leaves time for the nightly close. Estimate is the drill scaled up by volume |
| Nightly close |   |   |   |   |   |   |   |   |   |   |
| C-2.10 | Settlement file for every garage | every day | 05:00 | a.m. | 05:00 |   | 04:21 | Yes | Yes | Load and close tab. Seven garages on their busiest day, slowest pilot rate |
| What these numbers add up to |   |   |   |   |   |   |   |   |   |   |
|   | Entry lanes busy in the peak quarter-hour (limit 85%) |   | 0.8299 |   |   |   |   |   |   |   |
|   | Cars an hour out of five lanes (target 1,500) |   | 1581.28 |   |   |   |   |   |   |   |
|   | Peak message load with seven garages (bench clean to 20) |   | 15.7564 |   |   |   |   |   |   |   |
|   | Last settlement file on the busiest day (due 5:00) |   | 04:21 |   |   |   |   |   |   |   |
| Still to be proven in the August load test |   |   |   |   |   |   |   |   |   |   |
|   | Reservation, FULL sign and tablet times have only been timed at pilot traffic. The seven-garage figures here are estimates. |   |   |   |   |   |   |   |   |   |
|   | Thirteen hours offline and 4,400 stored cars are about twice the time and nearly four times the volume of the longest drill. |   |   |   |   |   |   |   |   |   |
|   | The nightly close has only run for one small garage. The seven-garage time assumes it grows in step with volume. |   |   |   |   |   |   |   |   |   |
|   | The downtime record is one 28-day pilot with one stop. It supports the ten minutes but does not prove it. |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs, each with its source |   |   |   |   |
|---|---|---|---|---|
| Blue = typed in from the source named. Nothing here is calculated. The short name is what the formulas on the other tabs use. |   |   |   |   |
| Input | Number | Unit | Short name | Source |
| The garage |   |   |   |   |
| Marked spaces | 1640 | spaces | spaces | Fall planning sheet, Planning numbers |
| Spaces held back before the FULL sign goes on | 15 | spaces | held\_back | Fall planning sheet |
| Event-night lanes in | 5 | lanes | lanes\_in | Fall planning sheet. E1 to E4 plus R1 |
| Event-night lanes out | 5 | lanes | lanes\_out | Fall planning sheet. X1 to X4 plus R1, once R1 has been switched |
| Fall growth over June | 0.12 |   | growth | Fall planning sheet |
| Design night, cars in | 1500 | cars | design\_in | Fall planning sheet. Log check: see Entry tab |
| Exit target, first 60 minutes after a show | 1500 | cars | exit\_target | Fall planning sheet, from the Wexley parking agreement sec. 4 |
| Fall mix in: plate | 0.25 | of arrivals | mix\_in\_plate | Fall planning sheet |
| Fall mix in: reservation code | 0.5 | of arrivals | mix\_in\_resv | Fall planning sheet |
| Fall mix in: card tap | 0.25 | of arrivals | mix\_in\_tap | Fall planning sheet |
| Fall mix out: plate, nothing owed | 0.75 | of exits | mix\_out\_plate | Fall planning sheet |
| Fall mix out: card tap | 0.25 | of exits | mix\_out\_tap | Fall planning sheet |
| Driveway |   |   |   |   |
| Cars that fit in each entry lane | 5 | cars | storage | Arroyo letter 26-117, sec. 1. 110 ft at 22 ft a car |
| Move-up time, entry | 3.5 | seconds | moveup\_in | Arroyo letter, sec. 1 |
| Move-up time, exit | 3 | seconds | moveup\_out | Arroyo letter, sec. 1 |
| Busy limit, entry lanes | 0.85 | of the time | busy\_limit | Arroyo letter, sec. 2 |
| Most the Olive Street signal lets out | 1650 | cars an hour | signal\_cap | Arroyo letter, sec. 3 |
| LaneLink pilot, Glendale, June 2026 (other timings) |   |   |   |   |
| Reservation sold to usable at the lane: 99 of 100 | 26 | seconds | p\_resv99 | Pilot timings, Everything else. Median 4, longest 71 |
| Car through to count and FULL sign updated: 99 of 100 | 14 | seconds | p\_sign99 | Pilot timings. Median 3, longest 41 |
| Tablet look-up: 95 of 100 | 1.9 | seconds | p\_tab95 | Pilot timings. Median 0.9, 99 of 100 in 3.4 |
| Network lost to lane deciding alone: longest of 17 drills | 14 | seconds | p\_takeover | Pilot timings. Median 8 |
| Longest offline drill | 6 | hours | p\_drill\_h | Pilot timings |
| Transactions stored in that drill | 1180 | transactions | p\_drill\_n | Pilot timings |
| Longest upload after reconnecting | 6 | minutes | p\_upload | Pilot timings. Assumed to be the 1,180-transaction drill |
| Nightly close, slowest night | 3.4 | min per 1,000 | p\_close | Pilot timings. Typical 3.1 |
| Unplanned stops in the pilot | 1 | stops | p\_stops | Pilot timings. June 3, bad settings push |
| Length of that stop | 4 | minutes | p\_stop\_min | Pilot timings |
| Pilot length | 28 | days | p\_days | Pilot timings, June 1 to 28 |
| Load |   |   |   |   |
| Messages per car | 9 | messages | msgs\_car | Pilot timings, Bench load |
| Highest load the bench ran cleanly | 20 | messages a second | bench\_load | Pilot timings, Bench load. The next step, 40, missed badly |
| Automatic lane check, one per lane every | 30 | seconds | check\_every | Assumption. Written into C-4 so downtime can be counted when no car is there |
| Card company average time | 1.71 | seconds | corvane\_avg | Pilot timings, Pilot lanes |
| Nightly close |   |   |   |   |
| Close starts | 03:00 |   | close\_start | SOW 4.2 |
| Settlement files due | 05:00 |   | close\_due | Garage walk notes, July 8 |
| Nicole's downtime limits |   |   |   |   |
| Down during shows, all fall | 10 | minutes | need\_down\_event | Garage walk notes: "Not ten a month. Ten." |
| Down at other times | 2 | hours a month | need\_down\_other | Garage walk notes: "A couple hours a month" |

**Sheet: Entry**

| Entry lanes: can five lanes hold the busiest quarter-hour? |   |   |   |   |   |
|---|---|---|---|---|---|
| Method: Arroyo letter 26-117, section 2. Busy time per car is move-up + read + decision + gate. |   |   |   |   |   |
| 1. How long each car can take |   |   |   |   |   |
| Busiest June quarter-hour, cars in | 229 | cars |   |   | Sat June 20, 7:00 to 7:15 pm. June quarter-hours tab |
| With fall growth | 256.48 | cars |   |   |   |
| Per lane | 51.296 | cars |   |   | Spread evenly over five lanes |
| One car per lane every | 17.5452 | seconds |   |   | 900 seconds in a quarter-hour |
| Longest average cycle at the 85% limit | 14.9134 | seconds |   |   |   |
| 2. What the driver and the gate use up |   |   |   |   |   |
|   | Plate | Reservation | Card tap | Fall mix | Note |
| Fall mix | 0.25 | 0.5 | 0.25 | 1 |   |
| Move-up | 3.5 | 3.5 | 3.5 | 3.5 | Arroyo letter |
| Read | 0.9007 | 5.6351 | 6.3001 | 4.6178 | June log. Driver and reader, not LaneLink |
| Gate opens and car drives through | 5.1863 | 5.2153 | 5.1831 | 5.2 | June log |
| Allowance for bad reads that need an attendant | 0.0831 | 0.1834 | 0.2249 | 0.1687 | June log. Share needing help x time taken |
| Left for LaneLink to decide, on average |   |   |   | 1.427 | The budget |
| 3. With the standards in Exhibit C |   |   |   |   |   |
|   | Plate | Reservation | Card tap | Fall mix | Note |
| Decision, average, at standard | 0.8 | 1 | 1.5 | 1.075 | Standards tab |
| Full cycle | 10.4702 | 15.5338 | 16.7081 | 14.5615 |   |
| Lane busy in the peak quarter-hour |   |   |   | 0.8299 | Limit 85% |
| If LaneLink runs at pilot speed instead |   |   |   | 0.8047 |   |
| pilot averages used | 0.42 | 0.58 | 0.95 | 0.6325 |   |
| If the old system stayed (June decision times) | 1.9364 | 3.1981 | 3.6221 | 0.939 | Over 90%: the sidewalk problem, before counting reservations not found |
| 4. How much room there is |   |   |   |   |   |
| Growth over June that brings the lanes to 85% | 0.1471 |   |   |   | We planned for 12%. Above this, look at it again |
| Busy if the peak is taken as any 15 minutes, not a clock quarter | 0.8626 |   |   |   | 238 cars, June 20, from 6:58 pm. Slightly over 85%, still under 90% |
| Design-night check: June 20 entries in the log, plus growth | 1506.4 | cars |   |   | Agrees with the 1,500 on the planning sheet |

**Sheet: Exit**

| Exit lanes: 1,500 cars in the first hour after a show |   |   |   |   |
|---|---|---|---|---|
| Method: Arroyo letter 26-117, section 3. Cars an hour = lanes x 3,600 / average cycle. No 85 percent limit on the way out. |   |   |   |   |
| 1. How long each car can take |   |   |   |   |
| Longest average cycle that gets the target out | 12 | seconds |   | Five lanes working all hour |
| 2. What everything else uses up |   |   |   |   |
|   | Plate | Card tap | Fall mix | Note |
| Fall mix | 0.75 | 0.25 | 1 |   |
| Move-up | 3 | 3 | 3 | Arroyo letter |
| Read | 0.905 | 6.8418 | 2.3892 | June log |
| Gate opens and car drives through | 4.6126 | 4.5575 | 4.5988 | June log |
| Allowance for bad reads that need an attendant | 0.1054 | 0.1544 | 0.1176 | June log |
| Card company | 0 | 1.71 | 0.4275 | Pilot. Corvane Payments, third party |
| Left for LaneLink to decide, on average |   |   | 1.4668 | The budget |
| 3. With the standards in Exhibit C |   |   |   |   |
|   | Plate | Card tap | Fall mix | Note |
| LaneLink decision, average, at standard | 0.8 | 1 | 0.85 | Standards tab |
| Full cycle | 9.423 | 17.2637 | 11.3832 |   |
| Cars an hour, five lanes out |   |   | 1581.28 | Target 1,500. Signal cap 1,650 |
| If LaneLink runs at pilot speed instead | 0.47 | 0.6 | 1631.07 |   |
| 4. Does the method match June? |   |   |   |   |
| June quarter-hours when the exits ran flat out | 1210.5 | cars an hour |   | Eight quarter-hours: 6/12 from 10:30, 6/20 from 10:45, 6/25 from 10:00 to 10:30 |
| Average time at the gate for those cars (arrive to clear) | 11.8366 | seconds |   | June log |
| What this method predicts for them | 1213.22 | cars an hour |   | Within 1% of the count |
| 5. What could still miss 1,500 |   |   |   |   |
| R1 not switched to exit in time: four lanes out | 1265.02 | cars an hour |   | R1 has to be out before the show ends. The planning sheet says about 9:15 pm, too late for Sept 13 (ends 9:00) and the matinees (end 4:15) |
| Minutes of line needed to get 1,500 out | 56.9159 | minutes |   | The hour has to start when the line forms. In June it took 5 to 10 minutes from first cars to full flow |
| Cars leaving in the June 20 rush, 10:30 to 11:45 pm, plus growth | 1339.52 | cars |   | Fewer than 1,500. On a night like this everyone who wants to leave gets out, but the count stops short of 1,500 |
| Slowest card company average that still makes 1,500 | 4.1773 | seconds |   | Pilot average was 1.71 |
| Largest card-tap share that still makes 1,500 | 0.3287 | of exits |   | Planned 25%. In the June rush, taps ran about 3 points above the all-evening share |

**Sheet: Gate speeds**

| Can LaneLink hit the gate times with seven garages on? |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Pilot times come from live traffic at four lanes. Bench times come from staging at set loads. The estimate slows the pilot figure by the bench slowdown from 5 to 20 messages a second. |   |   |   |   |   |   |   |   |   |   |
| Seconds | Pilot average | Pilot 99 of 100 | Bench 95 of 100 at 5 | Bench 95 of 100 at 20 | Bench 99 of 100 at 5 | Bench 99 of 100 at 20 | Bench 99 of 100 at 40 | Estimated average at 20 | Worst 99 of 100 at 20 | Standard: avg / 99 |
| Gate decision |   |   |   |   |   |   |   |   |   |   |
| In, plate | 0.42 | 1.31 | 0.71 | 0.83 | 1.18 | 1.39 | 3.05 | 0.491 | 1.5431 | 0.8 / 2.0 |
| In, reservation code | 0.58 | 1.71 | 0.94 | 1.09 | 1.55 | 1.82 | 3.88 | 0.6726 | 2.0079 | 1.0 / 2.5 |
| In, card tap | 0.95 | 2.48 | 1.44 | 1.62 | 2.3 | 2.61 | 4.95 | 1.0688 | 2.8143 | 1.5 / 3.5 |
| Out, plate, nothing owed | 0.47 | 1.42 | 0.77 | 0.91 | 1.29 | 1.52 | 3.31 | 0.5555 | 1.6732 | 0.8 / 2.0 |
| Out, card tap, LaneLink part | 0.6 | n/a | 0.78 | 0.93 | 1.26 | 1.54 | 3.42 | 0.7154 | 1.6952 | 1.0 / 2.0 |
| Worst slowdown from 5 to 20 messages a second, any row | 1.2222 |   |   |   |   |   |   |   |   |   |
| The bench did not time reservations, the FULL sign or the tablet. The Standards tab applies the worst slowdown above to their pilot times. |   |   |   |   |   |   |   |   |   |   |
| Exit card tap: averages can be subtracted (2.31 total less 1.71 card company = 0.60). The pilot 99 of 100 figures cannot, because the slow cars are not the same cars. |   |   |   |   |   |   |   |   |   |   |
| On the bench the card company was held at a fixed 1.7 seconds, so there the subtraction is fair at every level. That is where our 99 of 100 comes from. It is raised by the |   |   |   |   |   |   |   |   |   |   |
| gap between street and bench seen on exit plates (1.42 against 1.29) to allow for real traffic. |   |   |   |   |   |   |   |   |   |   |
| At 40 messages a second most times roughly double and 38 messages in 10,000 fail. LaneLink is not promised at that load. See the Load and close tab for why it is not needed. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Reservations**

| New reservations: how soon must the code work at the lane? |   |   |   |   |
|---|---|---|---|---|
| From the June log: time from buying the reservation to reaching the gate, for every reservation customer. |   |   |   |   |
| 1. The quickest buyers in June |   |   |   |   |
| Rank | Seconds from buying to the gate | Transaction | What happened |   |
| 1 | 73.1 | 4419351 | ASSIST-RESV |   |
| 2 | 75.3 | 4448166 | OPEN |   |
| 3 | 84.4 | 4466499 | OPEN |   |
| 4 | 84.6 | 4419068 | OPEN |   |
| 5 | 85.9 | 4448526 | ASSIST-RESV |   |
| 6 | 87.7 | 4466470 | ASSIST-RESV |   |
| 7 | 87.9 | 4448004 | ASSIST-RESV |   |
| 8 | 90.1 | 4418728 | ASSIST-RESV |   |
| 9 | 93.1 | 4448870 | ASSIST-RESV |   |
| 10 | 94.3 | 4448849 | OPEN |   |
| 11 | 105.2 | 4466030 | OPEN |   |
| 12 | 111.3 | 4466115 | ASSIST-RESV |   |
| 2. The limit and the standard |   |   |   |   |
| Quickest anyone got from buying to the gate | 73.1 | seconds |   | The code has to work before this |
| Standard set (99 of 100) | 45 | seconds |   |   |
| Room to spare | 28.1 | seconds |   | For a buyer even closer than June's closest |
| Pilot, 99 of 100 | 26 | seconds |   | Longest of 4,870 was 71 seconds, still inside the quickest buyer |
| Estimate with seven garages on | 31.7778 | seconds |   | Pilot x worst bench slowdown |
| 3. How many people this touches |   |   |   |   |
| Reservation customers in the June log | 1244 | cars |   |   |
| Bought less than 2 minutes before reaching the gate | 12 | cars |   |   |
| Bought less than 5 minutes before reaching the gate | 32 | cars |   | The old system only picks up every 5 minutes |
| Reservation not found, attendant stepped in | 11 | cars |   | All 11 had bought 73 seconds or more before |
| of those, bought at least 45 seconds before | 11 | cars |   | All would have been ready at the standard |
| Depends on the reservation site sending each sale the moment it is made, as the pilot partner did. Confirm this with the new fall partner and Wexley. |   |   |   |   |

**Sheet: FULL sign**

| FULL sign: how late can the count be before 15 held-back spaces run out? |   |   |   |
|---|---|---|---|
| Two things use up the 15: cars that go in before the count catches up, and cars already past the sign in the entry lanes. |   |   |   |
| 1. The busiest burst of cars going in |   |   |   |
| 15 fall cars is this many June cars | 13.3929 | cars |   |
| So 13 June cars is safe. Fastest 14 cars in a row in June took | 32.3 | seconds | Entry clears tab. If the count is never later than this, cars going in alone cannot use up the 15 |
| Most cars through within the standard, June | 10 | cars | Entry clears tab |
| with fall growth | 11.2 | cars | Under 15 |
| 2. Adding the cars already past the sign |   |   |   |
| Cars through during the standard, at the busiest quarter-hour pace | 5.6996 | cars | 20 seconds at the peak rate |
| That leaves for cars already in the entry lanes | 9.3004 | cars |   |
| Per lane | 1.8601 | cars | About two a lane, including the one at the gate. At 83% busy we expect one on average and two on a heavy moment |
| If every entry lane were full when the sign came on | 25 | cars | More than 15. No software speed covers this. Attendants would have to turn the last few around |
| 3. The standard against the pilot |   |   |   |
| Standard set (99 of 100) | 20 | seconds |   |
| Pilot, 99 of 100 | 14 | seconds | Median 3. Longest of 41,093 was 41 seconds |
| Estimate with seven garages on | 17.1111 | seconds | Pilot x worst bench slowdown |
| Assumed: "past the sign" means standing in an entry lane. The notes do not say where the sign is. If it is out on Olive Street, more cars are past it and 15 may be thin. |   |   |   |

**Sheet: Downtime**

| Downtime: ten minutes for the whole fall |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Event Window as defined in SOW 4.1: three hours before curtain to 90 minutes after the scheduled end. Overlapping windows count once. |   |   |   |   |   |   |   |
| 1. How much show time there is |   |   |   |   |   |   |   |
| Booked shows, Sept 10 to Dec 31 |   | 46 | shows |   |   |   |   |
| Hours of Event Window, overlaps counted once |   | 314.25 | hours |   |   |   |   |
| Longest single Event Window |   | 12.25 | hours | Matinee and evening days run together: Oct 17, Dec 12, Dec 19 |   |   |   |
| Ten minutes as a share of that time |   | 0.9995 | up |   |   |   |   |
| 2. Can LaneLink do it? |   |   |   |   |   |   |   |
| Pilot: hours run |   | 672 | hours |   |   |   |   |
| Pilot: share of time up |   | 0.9999 | up | One stop of 4 minutes |   |   |   |
| Stops to expect in this fall's Event Windows at that rate |   | 0.4676 | stops |   |   |   |   |
| Minutes down to expect |   | 1.8705 | minutes |   |   |   |   |
| 4-minute stops it takes to break ten minutes |   | 3 | stops |   |   |   |   |
| Chance of that many in one fall |   | 0.0121 |   | If stops come at random at the pilot rate |   |   |   |
| Same, if nine lanes stop more often than four in proportion |   | 0.0901 |   | Cautious case |   |   |   |
| One stop in 28 days is a thin record, so treat the chances above as a guide. |   |   |   |   |   |   |   |
| The pilot stop was a bad settings push. Exhibit C bars changes during Event Windows, which removes that cause from show nights. |   |   |   |   |   |   |   |
| What would break it: a failed lane controller that takes more than ten minutes to swap. A ready spare in the garage matters more than anything in the software. |   |   |   |   |   |   |   |
| 3. The Wexley calendar |   |   |   |   |   |   |   |
| Date | Show | Curtain | Scheduled end | Window opens | Window closes | Hours added | Hours in this run |
| 2026-09-10 | Coral Avenue | 2026-09-10 20:00 | 2026-09-10 22:15 | 2026-09-10 17:00 | 2026-09-10 23:45 | 6.75 | 6.75 |
| 2026-09-12 | The Night Ferries | 2026-09-12 20:00 | 2026-09-12 22:30 | 2026-09-12 17:00 | 2026-09-13 | 7 | 7 |
| 2026-09-13 | Stand-up: Dee Marchetti | 2026-09-13 19:00 | 2026-09-13 21:00 | 2026-09-13 16:00 | 2026-09-13 22:30 | 6.5 | 6.5 |
| 2026-09-18 | Salton Radio | 2026-09-18 20:00 | 2026-09-18 22:30 | 2026-09-18 17:00 | 2026-09-19 | 7 | 7 |
| 2026-09-19 | Salton Radio (2nd night) | 2026-09-19 20:00 | 2026-09-19 22:30 | 2026-09-19 17:00 | 2026-09-20 | 7 | 7 |
| 2026-09-24 | An Evening with Ruth Okafor | 2026-09-24 19:30 | 2026-09-24 21:45 | 2026-09-24 16:30 | 2026-09-24 23:15 | 6.75 | 6.75 |
| 2026-09-26 | Los Hermanos Baldwin | 2026-09-26 20:00 | 2026-09-26 22:45 | 2026-09-26 17:00 | 2026-09-27 00:15 | 7.25 | 7.25 |
| 2026-10-01 | Westlake Chamber Players | 2026-10-01 19:30 | 2026-10-01 22:00 | 2026-10-01 16:30 | 2026-10-01 23:30 | 7 | 7 |
| 2026-10-02 | Pale Motel | 2026-10-02 20:00 | 2026-10-02 22:30 | 2026-10-02 17:00 | 2026-10-03 | 7 | 7 |
| 2026-10-03 | Pale Motel (2nd night) | 2026-10-03 20:00 | 2026-10-03 22:30 | 2026-10-03 17:00 | 2026-10-04 | 7 | 7 |
| 2026-10-08 | Stand-up: Gil Prudhomme | 2026-10-08 20:00 | 2026-10-08 22:00 | 2026-10-08 17:00 | 2026-10-08 23:30 | 6.5 | 6.5 |
| 2026-10-09 | Stand-up: Gil Prudhomme | 2026-10-09 20:00 | 2026-10-09 22:00 | 2026-10-09 17:00 | 2026-10-09 23:30 | 6.5 | 6.5 |
| 2026-10-10 | Ventura Freeway Revival | 2026-10-10 20:00 | 2026-10-10 22:45 | 2026-10-10 17:00 | 2026-10-11 00:15 | 7.25 | 7.25 |
| 2026-10-15 | Meridian Dance Company | 2026-10-15 19:30 | 2026-10-15 21:45 | 2026-10-15 16:30 | 2026-10-15 23:15 | 6.75 | 6.75 |
| 2026-10-16 | Meridian Dance Company | 2026-10-16 19:30 | 2026-10-16 21:45 | 2026-10-16 16:30 | 2026-10-16 23:15 | 6.75 | 6.75 |
| 2026-10-17 | Meridian Dance Company (matinee) | 2026-10-17 14:00 | 2026-10-17 16:15 | 2026-10-17 11:00 | 2026-10-17 17:45 | 6.75 | 6.75 |
| 2026-10-17 | Meridian Dance Company | 2026-10-17 19:30 | 2026-10-17 21:45 | 2026-10-17 16:30 | 2026-10-17 23:15 | 5.5 | 12.25 |
| 2026-10-23 | Juniper &amp; Ash | 2026-10-23 20:00 | 2026-10-23 22:30 | 2026-10-23 17:00 | 2026-10-24 | 7 | 7 |
| 2026-10-24 | Noche de Boleros | 2026-10-24 20:00 | 2026-10-24 22:45 | 2026-10-24 17:00 | 2026-10-25 00:15 | 7.25 | 7.25 |
| 2026-10-30 | Halloween Film + Live Score | 2026-10-30 20:00 | 2026-10-30 23:00 | 2026-10-30 17:00 | 2026-10-31 00:30 | 7.5 | 7.5 |
| 2026-10-31 | Halloween Film + Live Score | 2026-10-31 20:00 | 2026-10-31 23:00 | 2026-10-31 17:00 | 2026-11-01 00:30 | 7.5 | 7.5 |
| 2026-11-05 | Westlake Chamber Players | 2026-11-05 19:30 | 2026-11-05 22:00 | 2026-11-05 16:30 | 2026-11-05 23:30 | 7 | 7 |
| 2026-11-06 | Tin Lanterns | 2026-11-06 20:00 | 2026-11-06 22:30 | 2026-11-06 17:00 | 2026-11-07 | 7 | 7 |
| 2026-11-07 | Tin Lanterns (2nd night) | 2026-11-07 20:00 | 2026-11-07 22:30 | 2026-11-07 17:00 | 2026-11-08 | 7 | 7 |
| 2026-11-12 | Stand-up: Priya Lindqvist | 2026-11-12 20:00 | 2026-11-12 22:00 | 2026-11-12 17:00 | 2026-11-12 23:30 | 6.5 | 6.5 |
| 2026-11-13 | Stand-up: Priya Lindqvist | 2026-11-13 20:00 | 2026-11-13 22:00 | 2026-11-13 17:00 | 2026-11-13 23:30 | 6.5 | 6.5 |
| 2026-11-14 | Mariachi Estrella del Valle | 2026-11-14 20:00 | 2026-11-14 22:45 | 2026-11-14 17:00 | 2026-11-15 00:15 | 7.25 | 7.25 |
| 2026-11-19 | An Evening with Tomas Beale | 2026-11-19 19:30 | 2026-11-19 21:45 | 2026-11-19 16:30 | 2026-11-19 23:15 | 6.75 | 6.75 |
| 2026-11-20 | Harbor Lights Orchestra | 2026-11-20 20:00 | 2026-11-20 22:30 | 2026-11-20 17:00 | 2026-11-21 | 7 | 7 |
| 2026-11-21 | Harbor Lights Orchestra | 2026-11-21 20:00 | 2026-11-21 22:30 | 2026-11-21 17:00 | 2026-11-22 | 7 | 7 |
| 2026-11-27 | Coral Avenue (return) | 2026-11-27 20:00 | 2026-11-27 22:30 | 2026-11-27 17:00 | 2026-11-28 | 7 | 7 |
| 2026-11-28 | Coral Avenue (return) | 2026-11-28 20:00 | 2026-11-28 22:30 | 2026-11-28 17:00 | 2026-11-29 | 7 | 7 |
| 2026-12-03 | Westlake Chamber Players: Messiah | 2026-12-03 19:30 | 2026-12-03 21:45 | 2026-12-03 16:30 | 2026-12-03 23:15 | 6.75 | 6.75 |
| 2026-12-04 | Westlake Chamber Players: Messiah | 2026-12-04 19:30 | 2026-12-04 21:45 | 2026-12-04 16:30 | 2026-12-04 23:15 | 6.75 | 6.75 |
| 2026-12-05 | Posada Grande | 2026-12-05 20:00 | 2026-12-05 22:45 | 2026-12-05 17:00 | 2026-12-06 00:15 | 7.25 | 7.25 |
| 2026-12-10 | The Nutcracker | 2026-12-10 19:30 | 2026-12-10 21:45 | 2026-12-10 16:30 | 2026-12-10 23:15 | 6.75 | 6.75 |
| 2026-12-11 | The Nutcracker | 2026-12-11 19:30 | 2026-12-11 21:45 | 2026-12-11 16:30 | 2026-12-11 23:15 | 6.75 | 6.75 |
| 2026-12-12 | The Nutcracker (matinee) | 2026-12-12 14:00 | 2026-12-12 16:15 | 2026-12-12 11:00 | 2026-12-12 17:45 | 6.75 | 6.75 |
| 2026-12-12 | The Nutcracker | 2026-12-12 19:30 | 2026-12-12 21:45 | 2026-12-12 16:30 | 2026-12-12 23:15 | 5.5 | 12.25 |
| 2026-12-13 | The Nutcracker (matinee) | 2026-12-13 14:00 | 2026-12-13 16:15 | 2026-12-13 11:00 | 2026-12-13 17:45 | 6.75 | 6.75 |

… (6 more rows in the original file)

**Sheet: Internet drop**

| Internet drop: how fast must lanes take over, and for how long? |   |   |   |   |
|---|---|---|---|---|
| 1. How fast lanes must take over |   |   |   |   |
| Cars that fit in an entry lane | 5 | cars |   | Arroyo letter |
| Cars already in the lane when the internet drops | 2 | cars |   | Assumed heavy moment at 83% busy. The average is one (see cross-check below) |
| A new car reaches each lane every | 17.5452 | seconds |   | Entry tab, busiest quarter-hour |
| Time until the lane is full | 52.6357 | seconds |   | The next car after this is on the sidewalk |
| Standard set | 30 | seconds |   | Kept well under, because cars bunch up and the line then needs time to clear |
| Cars added per lane during the standard | 1.7099 | cars |   | Leaves one space free |
| Pilot, longest of 17 drills | 14 | seconds |   |   |
| Cross-check: random-arrival run of the five entry lanes (results typed in, no standard rests on it) |   |   |   |   |
| All five lanes frozen for | Nights run | Average cars in all lanes | Nights the line passed five cars |   |
| No freeze | 4000 | 4.862 | 0.0088 |   |
| 14 seconds | 4000 | 4.9005 | 0.0107 |   |
| 30 seconds | 4000 | 4.8794 | 0.0272 |   |
| 60 seconds | 4000 | 4.8985 | 0.2915 |   |
| Set-up: June 20 counts for 6:45, 7:00 and 7:15 pm plus 12%, cars arriving at random, each sent to the shortest lane, fall mix, read, gate and bad-read times drawn from the June log, LaneLink at standard. |   |   |   |   |
| The freeze starts at a random moment in the busiest quarter-hour. At 30 seconds the sidewalk is still very likely clear. At 60 it is not. |   |   |   |   |
| 2. How long they must last |   |   |   |   |
| Longest Event Window | 12.25 | hours |   | Downtime tab. A matinee day with an evening show |
| Busiest Olive Street day | 4380 | cars |   | Planning sheet |
| Standard set: hours | 13 | hours |   |   |
| Standard set: cars | 4400 | cars |   |   |
| Longest drill so far: hours | 6 | hours |   | Not enough to prove 13. Test in August |
| Longest drill so far: transactions | 1180 | transactions |   | Not enough to prove 4,400. Test in August |
| 3. Catching up afterwards |   |   |   |   |
| Upload time for a full day, scaled from the drill | 22.3729 | minutes |   | 6 minutes for 1,180, in step with volume |
| Time free between 3:00 and 5:00 after the nightly close | 38.74 | minutes |   | If lanes reconnect right at 3:00 am, uploads have to fit in this |
| Standard set | 30 | minutes |   |   |
| Reconnect after 3:00 am: upload plus close | 111.26 | minutes |   | Why Exhibit C allows two hours from reconnection in that case |

**Sheet: Load and close**

| Seven garages: message load and the nightly close |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 1. The seven garages |   |   |   |   |   |   |
| Garage | Lanes | Most lanes one way | Busiest hour, cars in + out | Busiest day, transactions | Cars an hour per lane, if all one way | Note |
| Olive Street | 9 | 5 | 1500 | 4380 | 300 | Sets the per-lane standards |
| Hope Street | 6 | 3 | 860 | 3910 | 286.667 | Easier than Olive Street |
| Grand Avenue | 6 | 3 | 790 | 3720 | 263.333 | Easier than Olive Street |
| Fourth &amp; Hill | 4 | 2 | 540 | 3460 | 270 | Easier than Olive Street |
| Flower Street | 4 | 2 | 480 | 3180 | 240 | Easier than Olive Street |
| Spring Street | 4 | 2 | 390 | 2870 | 195 | Easier than Olive Street |
| Broadway Annex | 3 | 2 | 290 | 2380 | 145 | Easier than Olive Street |
| Total | 36 |   | 4850 | 23900 |   | Planning sheet: assume they all peak together |
| 2. Messages a second |   |   |   |   |   |   |
| Average over the busiest hour | 12.125 | a second |   |   |   | 9 messages a car |
| Busiest quarter-hour against its hour | 1.2005 | times |   |   |   | June entries at Olive Street, June quarter-hours tab |
| Cars at that peak | 14.5564 | a second |   |   |   |   |
| Automatic lane checks | 1.2 | a second |   |   |   | One per lane every 30 seconds |
| Peak load | 15.7564 | a second |   |   |   |   |
| Load the standards are tested at | 20 | a second |   |   |   |   |
| Room above the peak | 0.2693 |   |   |   |   |   |
| Cars an hour at the tested load | 8000 | cars |   |   |   | Compare 4,850 planned |
| Peak load if every garage were as sharp as a single clock hour at Olive | 18.5268 | a second |   |   |   | 641 cars, June 20, 7:00 to 8:00 pm. Still under 20 |
| Failed messages on the bench at 20 a second | 0.0001 |   |   |   |   | 1 in 10,000. Was 0 at 10, and 38 in 10,000 at 40. C-5 allows 2 in 10,000 over a longer run |
| 3. Nightly close, one garage after another |   |   |   |   |   |   |
| All seven, busiest day, slowest pilot rate | 81.26 | minutes |   |   |   |   |
| Last file done at | 04:21 |   |   |   |   |   |
| Time to spare before 5:00 | 38.74 | minutes |   |   |   |   |
| Re-run of Olive Street, the largest | 14.892 | minutes |   |   |   | Fits in the spare time. A full re-run of all seven does not |
| Upload at standard, then close: last file done at | 04:51 |   |   |   |   | Lanes reconnecting right at 3:00 am. Still before 5:00 |

**Sheet: June averages**

| June lane log: average times by credential |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Every figure is a formula on the June log tab. |   |   |   |   |   |   |   |   |   |
| Direction | Credential | Cars | Share | Read, s | Decision, s | Gate, s | Attendant help needed (bad reads) | Share needing help | Decision time when helped, s |
| IN | LPR | 979 | 0.2647 | 0.9007 | 1.9364 | 5.1863 | 3 | 0.0031 | 27.1333 |
| IN | QR | 1244 | 0.3364 | 5.6351 | 3.1981 | 5.2153 | 7 | 0.0056 | 32.5857 |
| IN | TAP | 1475 | 0.3989 | 6.3001 | 3.6221 | 5.1831 | 8 | 0.0054 | 41.475 |
| OUT | LPR | 2971 | 0.64 | 0.905 | 2.2177 | 4.6126 | 11 | 0.0037 | 28.4636 |
| OUT | TAP | 1671 | 0.36 | 6.8418 | 6.4323 | 4.5575 | 7 | 0.0042 | 36.8571 |
| Read: front loop trips until the plate, code or card is read. Includes every car with a read, helped or not. |   |   |   |   |   |   |   |   |   |
| Decision: read until the old system told the gate to open, normal cars only. On exit taps this includes the card company. |   |   |   |   |   |   |   |   |   |
| Gate: open command until the car clears the back loop. |   |   |   |   |   |   |   |   |   |
| Attendant help: bad plate, code or card reads. These stay, because the cameras and readers stay. They are charged to the lane as extra decision time. |   |   |   |   |   |   |   |   |   |
| Not counted as help here: 11 reservations not found (the old 5-minute pick-up, which goes away) and 12 manual gate raises (no read to time). |   |   |   |   |   |   |   |   |   |

**Sheet: June quarter-hours**

| June lane log: cars per clock quarter-hour |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Entry counted when the car reaches the gate, exit counted when the car is through. |   |   |   |   |   |   |   |
| Entry quarter | Fri 6/12 | Sat 6/20 | Thu 6/25 | Exit quarter | Fri 6/12 | Sat 6/20 | Thu 6/25 |
|   | 2026-06-12 | 2026-06-20 | 2026-06-25 |   | 2026-06-12 | 2026-06-20 | 2026-06-25 |
| 16:00 | 2 | 3 | 3 | 21:30 | 9 | 7 | 5 |
| 16:15 | 0 | 2 | 0 | 21:45 | 9 | 10 | 187 |
| 16:30 | 2 | 5 | 3 | 22:00 | 8 | 8 | 303 |
| 16:45 | 0 | 3 | 8 | 22:15 | 112 | 7 | 303 |
| 17:00 | 4 | 7 | 14 | 22:30 | 294 | 129 | 191 |
| 17:15 | 6 | 7 | 28 | 22:45 | 301 | 315 | 14 |
| 17:30 | 14 | 16 | 67 | 23:00 | 306 | 301 | 13 |
| 17:45 | 25 | 30 | 92 | 23:15 | 27 | 298 | 6 |
| 18:00 | 50 | 58 | 124 | 23:30 | 13 | 153 | 4 |
| 18:15 | 107 | 102 | 165 | 23:45 | 12 | 16 | 5 |
| 18:30 | 142 | 153 | 184 |   |   |   |   |
| 18:45 | 177 | 204 | 163 |   |   |   |   |
| 19:00 | 200 | 229 | 123 |   |   |   |   |
| 19:15 | 155 | 177 | 56 |   |   |   |   |
| 19:30 | 148 | 141 | 51 |   |   |   |   |
| 19:45 | 79 | 94 | 17 |   |   |   |   |
| 20:00 | 52 | 60 | 19 |   |   |   |   |
| 20:15 | 18 | 24 | 7 |   |   |   |   |
| 20:30 | 9 | 10 | 0 |   |   |   |   |
| 20:45 | 3 | 7 | 3 |   |   |   |   |
| Busiest | 200 | 229 | 184 |   |   |   |   |
| Busiest entry quarter-hour |   |   | 229 |   |   |   |   |
| Busiest four quarter-hours in a row |   |   | 763 |   |   |   |   |
| Busiest quarter x 4, over that hour |   |   | 1.2005 |   |   |   |   |

… (2 more sheets in the original file: Entry clears, June log)

## Exhibit\_C\_Performance\_Standards.docx

[Open the file](output/Exhibit_C_Performance_Standards.docx) · Word document, 41 KB

#### Exhibit C: Performance Standards

##### C-1 What is measured, and from what point to what point

These standards cover LaneLink at every garage that is live under this SOW. Each garage is measured on its own. Capitalized terms are defined in Section 4.

| **What**                               | **The clock starts when**                         | **The clock stops when**                                                                           |
|----------------------------------------|---------------------------------------------------|----------------------------------------------------------------------------------------------------|
| **Gate decision**                      | The plate, reservation code or card has been read | LaneLink tells the gate to open                                                                    |
| **Card company time (exit card taps)** | LaneLink sends the charge to Corvane Payments     | Corvane’s answer comes back. This time is taken out of the gate decision and shown on its own line |
| **New reservation**                    | The reservation is sold                           | The lane will accept the code                                                                      |
| **Space count and FULL sign**          | A car clears the back loop                        | The count and the sign are updated, and reservation sales are shut off if the garage is full       |
| **Tablet look-up**                     | The attendant taps search                         | The plate or reservation is on the screen                                                          |
| **Lane down**                          | The last time the lane was known to be working    | The lane is deciding again                                                                         |
| **Internet drop**                      | A lane loses its connection                       | The lane is letting cars through on its own                                                        |
| **Nightly close**                      | The Garage Day ends at 3:00 a.m.                  | The settlement file reaches the Customer’s accounting team                                         |

Not covered, because LaneLink does not control it: the driver finding a phone or card, the camera or reader reading it, the gate arm moving, and the car driving through.

##### C-2 The standards

**C-2.1 Gate decisions.** Both columns must be met.

| **Lane and how the driver pays or gets in** | **Average, no more than**            | **99 of every 100 cars within**      |
|---------------------------------------------|--------------------------------------|--------------------------------------|
| In, permit plate                            | **0.8 seconds**                      | **2.0 seconds**                      |
| In, reservation code                        | **1.0 second**                       | **2.5 seconds**                      |
| In, card tap                                | **1.5 seconds**                      | **3.5 seconds**                      |
| Out, plate with nothing owed                | **0.8 seconds**                      | **2.0 seconds**                      |
| Out, card tap, LaneLink’s part              | **1.0 second**                       | **2.0 seconds**                      |
| Out, card tap, Corvane’s part               | **No standard. Reported each month** | **No standard. Reported each month** |

The average must be met in each Event Window and for each month. The 99 of 100 is counted over the month.

**Everything else**

|        | **What**                                                 | **Standard**                                                                                           |
|--------|----------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| C-2.2  | A new reservation works at the lane                      | **99 of 100 within 45 seconds of the sale**                                                            |
| C-2.3  | Space count and FULL sign are updated                    | **99 of 100 within 20 seconds of the car clearing**                                                    |
| C-2.4  | Attendant tablet look-up                                 | **95 of 100 within 3 seconds**                                                                         |
| C-2.5  | Lanes down during Event Windows                          | **No more than 10 minutes in total, all shows added together, September 10 through December 31, 2026** |
| C-2.6  | Lanes down at any other time                             | **No more than 2 hours in a calendar month, not counting the Maintenance Window**                      |
| C-2.7  | Internet drops: lanes carry on by themselves             | **Within 30 seconds, every lane, every time**                                                          |
| C-2.8  | How long they can carry on by themselves                 | **At least 13 hours and 4,400 cars at a garage**                                                       |
| C-2.9  | Internet returns: stored cars and card taps are uploaded | **All of them within 30 minutes**                                                                      |
| C-2.10 | Settlement files after the nightly close                 | **Every garage, every day, by 5:00 a.m.**                                                              |

**C-2.11 How down time is counted.**

- A lane is down when it is meant to be open and LaneLink, including the lane controller, cannot decide whether to open the gate.

- One lane down counts in full. If several are down together, the minutes count once.

- An internet or Corvane outage is not down time by itself. If a lane has not taken over within 30 seconds of an internet drop, the time after that is down time until it does.

- Failures of the gates, loops, cameras, card readers or building power are not down time.

- The Vendor makes no software or settings changes during an Event Window, except to bring a lane back.

- From January 1, 2027, each garage has 10 minutes of Event Window down time for each four months (January to April, May to August, September to December).

**C-2.12 While lanes are on their own.** Reservations sold after the drop will not reach the lanes, and the count and FULL sign may stop updating, until the internet returns. C-2.1 to C-2.4 are paused for that time and attendants cover the gap. If the internet is still down at 3:00 a.m., the settlement file is due two hours after it returns.

**C-2.13 Reservation sites.** C-2.2 relies on the selling site sending each sale as it is made. Any delay on the site’s side is reported but does not count.

##### C-3 The load they have to hold at

The standards hold with all seven garages live and busy at the same time, up to these loads:

| **Where**                           | **Load**                                                                                |
|-------------------------------------|-----------------------------------------------------------------------------------------|
| **Olive Street, coming in**         | 1,500 cars on a show night, with 257 in the busiest quarter-hour, over five entry lanes |
| **Olive Street, going out**         | 1,500 cars in an hour, over five exit lanes                                             |
| **All seven garages, busiest hour** | 4,850 cars in and out                                                                   |
| **All seven garages, busiest day**  | 23,900 cars in and out                                                                  |
| **Highest rate tested**             | 20 system messages a second. At 9 messages a car, that is a pace of 8,000 cars an hour  |

**What this gives Olive Street.** With drivers and gates taking as long as they did in June 2026, the entry lanes are busy 83 percent of the time in the busiest quarter-hour, under the traffic engineer’s 85 percent limit. The exit lanes can pass about 1,580 cars an hour. These are results to expect and are not standards themselves. The exit figure needs R1 switched to exit before the show ends, a steady line, and Corvane averaging about 1.7 seconds.

If traffic grows past these loads, the parties will review the numbers together.

##### C-4 How they are measured and reported

- LaneLink records the time of every step for every car. All cars are counted, with no sampling. Lane clocks are matched to standard time every 10 minutes.

- Each open lane also checks itself at least every 30 seconds, so down time is caught even when no car is there. Down time runs from the last decision or check that worked to the next one that works.

- Gate decision times leave out cars an attendant had to help and cars handled while a lane was on its own. The report gives the number of each and the reason, including every reservation that was not found.

- The monthly report under Section 7.4 shows, for each garage: every C-2 standard with its result and pass or miss, Corvane’s time next to LaneLink’s on exit card taps, each stop with its start, end and cause, and the running total against the 10 minutes.

- For each show at Olive Street it also shows cars in, the busiest quarter-hour, and cars out in the first 60 minutes.

- The Customer and its traffic engineer can have the underlying records on request.

##### C-5 Acceptance test

**Step 1. On staging, week of August 24, 2026.**

| **Test**                                                                                                                       | **Pass**                                                        |
|--------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| Full load: 20 messages a second for 60 minutes, with the fall mix of plates, reservations and card taps, and Corvane simulated | C-2.1 to C-2.4 are met. No more than 2 messages in 10,000 fail  |
| Internet off: one garage runs alone for 13 hours and 4,400 cars, then reconnects                                               | C-2.7 to C-2.9 are met. Every car and card tap is accounted for |
| Nightly close: seven garages, 23,900 cars                                                                                      | All seven settlement files are done within 2 hours of the start |

**Step 2. Live at Olive Street, September 10 to 27, 2026.**

| **Test**                                                              | **Pass**                                                                                                             |
|-----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| At least two Wexley Hall shows, one of them on a Saturday             | The C-2.1 averages are met at each show                                                                              |
| All cars in the period                                                | C-2.1 to C-2.4 are met, and down time is within C-2.5 and C-2.6. Minutes used during shows come out of the fall’s 10 |
| Internet unplugged at each of the nine lanes, outside an Event Window | C-2.7 is met at every lane, and C-2.9 when it is plugged back in                                                     |
| Nightly close, every night                                            | C-2.10 is met every day                                                                                              |

**Step 3. Before the first Phase 2 garage goes live.** The full load and nightly close tests are run again on the version then in use, and must pass.
