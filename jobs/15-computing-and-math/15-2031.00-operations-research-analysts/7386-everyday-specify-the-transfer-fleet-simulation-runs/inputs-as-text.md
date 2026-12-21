# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## engine\_notes\_v2.3.txt

[Open the file](inputs/engine_notes_v2.3.txt) · text, 3 KB

```
TRANSFER FLEET MODEL - ENGINE NOTES, v2.3
Igor Rivera, 5 May 2026
For whoever is setting up runs. The model itself is in the model description.

1. CONTROL FILE
The engine reads run_control.xlsx, sheets "Runs" and "Streams". One row in Runs is one scenario
for a block of replications. It stops at the first blank row. Field meanings and allowed values
are on the "Fields" sheet. Nothing in the code needs changing between runs.

2. LENGTHS
warmup_weeks and stats_weeks are whole weeks. The engine simulates warmup + stats weeks and then
drains the lists. It writes every week to the output, warm-up weeks included. Dropping the
warm-up weeks is the job of the post-processing, which reads warmup_weeks from the control file.
Each replication starts again from empty. A run cannot be saved and extended later.

3. RANDOM NUMBERS
Generator: MRG32k3a with streams and substreams (L'Ecuyer et al. 2002). Streams are 2^127 apart
and substreams 2^76 apart. One replication uses well under 10^6 numbers per stream.
 - There are twelve random sources. They are listed on the Streams sheet. Each needs a stream
   number from 1 to 99.
 - Replication r uses substream r of every stream. So rep 1 always means the same substreams, in
   any scenario and on any night, for a given master seed.
 - master_seed is one integer. The engine expands it to the six MRG32k3a seeds.
 - draw_mode says when a value is drawn. "at_request" draws it when the request is created and the
   value travels with the request. "at_event" draws it when the model gets to that step, so the
   order depends on which unit did what. Breakdown sources belong to a unit, not a request, so for
   them only at_event is allowed.
 - Lognormals are by inversion, one uniform each.
 - antithetic = Y makes rep 2k use 1-u where rep 2k-1 used u. Not used so far.

4. OUTPUT
Weekly file: one row per scenario, rep and week. Same layout as the pilot file:
   p1_requests            P1 requests made that week
   p1_wait_sum_min        total wait of those requests, minutes
   p1_within_90           how many of them waited 90 minutes or less
   p2_requests            P2 requests made that week
   p2_wait_sum_hr         total wait of those requests, hours
   p2_open_sun_midnight   P2 patients still waiting for a unit when the week closes
   busy_unit_hr           busy unit hours
   rostered_unit_hr       rostered unit hours
Event log (event_log = Y): one row per request with scenario, rep, week, request_id, priority,
site, city, request_time, bedside_time, slot. About 0.3 MB per rep for a 78-week run, and there is plenty
of disk. The time below already includes writing it.

5. SPEED
About 9.5 seconds per simulated week on one worker, near enough the same for every scenario. The
modeling PC has 8 workers. Each rep goes to one worker and reps run side by side. I can have
the machine from 18:00 to 06:00 on a run night. The office backup takes it over at 06:00, so
everything has to be finished by then.

6. PILOT, 4 MAY 2026
File: pilot_weekly_2026-05-04.csv. Scenarios S0 to S5, 12 reps each, 78 weeks, no warm-up removed.
5,616 simulated weeks, 1 h 51 min on 8 workers.
Master seed 20260504, reps 1 to 12 in every scenario. Streams 1 to 12 in the order on the Streams
sheet. Sources 1 to 7 drawn at_request, breakdowns at_event. antithetic N, event_log N.

7. NOT BUILT YET
Post-processing for the production runs. At the moment it only lists the weekly file. I will code
the estimates, intervals and the check on precision from the run specification.
```

## pilot\_weekly\_2026-05-04.csv

[Open the file](inputs/pilot_weekly_2026-05-04.csv) · CSV table, 240 KB

| scenario | rep | week | p1\_requests | p1\_wait\_sum\_min | p1\_within\_90 | p2\_requests | p2\_wait\_sum\_hr | p2\_open\_sun\_midnight | busy\_unit\_hr | rostered\_unit\_hr |
|---|---|---|---|---|---|---|---|---|---|---|
| S0 | 1 | 1 | 23 | 2265.4 | 11 | 31 | 227.53 | 0 | 301.3 | 504 |
| S0 | 1 | 2 | 25 | 4813.6 | 4 | 37 | 847.72 | 0 | 374.9 | 504 |
| S0 | 1 | 3 | 21 | 3374.6 | 6 | 39 | 696.41 | 0 | 361.7 | 504 |
| S0 | 1 | 4 | 25 | 2625.0 | 10 | 37 | 715.95 | 0 | 391.9 | 504 |
| S0 | 1 | 5 | 26 | 3157.5 | 12 | 27 | 173.46 | 0 | 306.9 | 504 |
| S0 | 1 | 6 | 24 | 5463.9 | 3 | 35 | 835.77 | 1 | 379.8 | 504 |
| S0 | 1 | 7 | 23 | 2374.4 | 10 | 24 | 139.02 | 0 | 294.5 | 504 |
| S0 | 1 | 8 | 19 | 2611.7 | 8 | 42 | 1113.31 | 0 | 364.2 | 504 |
| S0 | 1 | 9 | 18 | 3443.3 | 3 | 38 | 758.51 | 0 | 355.4 | 504 |
| S0 | 1 | 10 | 25 | 2422.1 | 9 | 45 | 2249.59 | 8 | 375.9 | 504 |
| S0 | 1 | 11 | 17 | 1608.3 | 8 | 30 | 379.05 | 0 | 326.1 | 504 |
| S0 | 1 | 12 | 21 | 3138.1 | 5 | 49 | 1300.44 | 2 | 382.9 | 504 |
| S0 | 1 | 13 | 15 | 2122.4 | 5 | 44 | 1380.12 | 1 | 367.3 | 504 |
| S0 | 1 | 14 | 33 | 5455.8 | 6 | 46 | 2336.48 | 10 | 402.8 | 504 |
| S0 | 1 | 15 | 33 | 6025.7 | 5 | 33 | 1980.36 | 6 | 438.5 | 504 |
| S0 | 1 | 16 | 19 | 2214.7 | 6 | 49 | 2030.02 | 9 | 385.3 | 504 |
| S0 | 1 | 17 | 32 | 4778.3 | 11 | 35 | 1977.91 | 8 | 438.7 | 504 |
| S0 | 1 | 18 | 19 | 3218.9 | 4 | 50 | 3361.62 | 17 | 374.5 | 504 |
| S0 | 1 | 19 | 14 | 1506.0 | 4 | 40 | 3331.07 | 14 | 339.6 | 504 |
| S0 | 1 | 20 | 20 | 1853.7 | 10 | 49 | 3510.36 | 16 | 398.1 | 504 |
| S0 | 1 | 21 | 29 | 4673.6 | 6 | 34 | 2496.77 | 13 | 439.2 | 504 |
| S0 | 1 | 22 | 18 | 2319.0 | 5 | 44 | 2594.50 | 8 | 392.1 | 504 |
| S0 | 1 | 23 | 17 | 1981.3 | 6 | 42 | 1387.90 | 1 | 372.8 | 504 |
| S0 | 1 | 24 | 18 | 1137.7 | 12 | 27 | 164.90 | 0 | 264.0 | 504 |
| S0 | 1 | 25 | 21 | 1661.3 | 9 | 36 | 510.39 | 0 | 325.8 | 504 |
| S0 | 1 | 26 | 18 | 1939.6 | 5 | 50 | 1522.39 | 5 | 386.9 | 504 |
| S0 | 1 | 27 | 31 | 5776.0 | 6 | 28 | 674.44 | 0 | 357.0 | 504 |
| S0 | 1 | 28 | 21 | 2466.0 | 5 | 35 | 743.32 | 0 | 355.5 | 504 |
| S0 | 1 | 29 | 24 | 4369.6 | 7 | 43 | 1023.99 | 0 | 417.1 | 504 |
| S0 | 1 | 30 | 21 | 2410.0 | 9 | 29 | 150.41 | 0 | 327.1 | 504 |
| S0 | 1 | 31 | 17 | 2242.5 | 4 | 41 | 1036.22 | 0 | 359.3 | 504 |
| S0 | 1 | 32 | 20 | 2184.1 | 8 | 46 | 1343.80 | 1 | 374.3 | 504 |
| S0 | 1 | 33 | 16 | 2486.9 | 2 | 39 | 758.27 | 0 | 357.7 | 504 |
| S0 | 1 | 34 | 23 | 4117.1 | 9 | 40 | 854.93 | 0 | 361.5 | 504 |
| S0 | 1 | 35 | 26 | 2823.4 | 11 | 36 | 436.60 | 0 | 362.2 | 504 |
| S0 | 1 | 36 | 24 | 2818.7 | 7 | 44 | 1830.50 | 4 | 398.8 | 504 |
| S0 | 1 | 37 | 32 | 4482.9 | 12 | 44 | 2157.44 | 10 | 399.4 | 504 |
| S0 | 1 | 38 | 31 | 2990.2 | 12 | 44 | 4413.73 | 20 | 415.4 | 504 |
| S0 | 1 | 39 | 20 | 3187.5 | 3 | 32 | 1812.89 | 3 | 403.6 | 504 |
| S0 | 1 | 40 | 23 | 3441.3 | 7 | 38 | 1295.36 | 2 | 398.7 | 504 |
| S0 | 1 | 41 | 19 | 1754.2 | 7 | 35 | 808.49 | 0 | 355.3 | 504 |
| S0 | 1 | 42 | 15 | 1532.8 | 5 | 29 | 221.64 | 0 | 241.6 | 504 |
| S0 | 1 | 43 | 24 | 3598.6 | 4 | 41 | 1256.95 | 0 | 397.1 | 504 |
| S0 | 1 | 44 | 16 | 1709.2 | 8 | 36 | 819.32 | 0 | 322.3 | 504 |
| S0 | 1 | 45 | 24 | 2934.6 | 8 | 33 | 783.81 | 0 | 370.5 | 504 |
| S0 | 1 | 46 | 21 | 1438.4 | 12 | 32 | 374.28 | 0 | 321.8 | 504 |
| S0 | 1 | 47 | 23 | 2987.8 | 9 | 45 | 1013.38 | 0 | 386.5 | 504 |
| S0 | 1 | 48 | 28 | 3771.2 | 9 | 47 | 2210.26 | 8 | 421.9 | 504 |
| S0 | 1 | 49 | 24 | 3097.8 | 7 | 37 | 2315.59 | 8 | 376.8 | 504 |
| S0 | 1 | 50 | 17 | 2303.4 | 4 | 34 | 1008.57 | 0 | 340.4 | 504 |
| S0 | 1 | 51 | 17 | 1955.5 | 9 | 33 | 305.57 | 0 | 290.9 | 504 |
| S0 | 1 | 52 | 22 | 2386.7 | 9 | 31 | 537.64 | 0 | 339.5 | 504 |
| S0 | 1 | 53 | 24 | 2070.9 | 12 | 28 | 436.04 | 0 | 301.8 | 504 |
| S0 | 1 | 54 | 25 | 4459.3 | 10 | 29 | 154.69 | 0 | 316.7 | 504 |
| S0 | 1 | 55 | 29 | 4425.2 | 8 | 38 | 808.65 | 0 | 384.5 | 504 |
| S0 | 1 | 56 | 17 | 1318.2 | 9 | 35 | 393.16 | 0 | 319.1 | 504 |
| S0 | 1 | 57 | 30 | 3457.4 | 12 | 44 | 1787.69 | 7 | 382.3 | 504 |
| S0 | 1 | 58 | 20 | 3359.3 | 6 | 34 | 772.81 | 0 | 353.2 | 504 |
| S0 | 1 | 59 | 23 | 2360.0 | 11 | 29 | 201.15 | 0 | 306.4 | 504 |

… (5,557 more rows in the original file)

## run\_control\_blank.xlsx

[Open the file](inputs/run_control_blank.xlsx) · Excel workbook, 9 KB

**Sheet: Runs**

| run\_id | batch | scenario | warmup\_weeks | stats\_weeks | first\_rep | last\_rep | master\_seed | antithetic | event\_log | run\_night | note |
|---|---|---|---|---|---|---|---|---|---|---|---|

**Sheet: Streams**

| source\_no | source | belongs\_to | stream | draw\_mode | note |
|---|---|---|---|---|---|
| 1 | P1 request times | request |   |   |   |
| 2 | P2 request times | request |   |   |   |
| 3 | Sending site | request |   |   |   |
| 4 | Receiving city | request |   |   |   |
| 5 | Loading time | request |   |   |   |
| 6 | Handover time | request |   |   |   |
| 7 | Drive-time factors (two per request) | request |   |   |   |
| 8 | Breakdown and repair, slot 1 | unit |   |   |   |
| 9 | Breakdown and repair, slot 2 | unit |   |   |   |
| 10 | Breakdown and repair, slot 3 | unit |   |   |   |
| 11 | Breakdown and repair, slot 4 | unit |   |   |   |
| 12 | Breakdown and repair, slot 5 | unit |   |   |   |

**Sheet: Fields**

| sheet | field | meaning | allowed values |
|---|---|---|---|
| Runs | run\_id | Your label for the row. Goes into the output file name | up to 12 characters, no spaces |
| Runs | batch | 1 runs on the first night. 2 is held until someone releases it | 1 or 2 |
| Runs | scenario | Scenario code from the model description, Table 6 | S0 to S5 |
| Runs | warmup\_weeks | Weeks at the start that post-processing drops | whole number, 0 or more |
| Runs | stats\_weeks | Weeks after the warm-up that count | whole number, 1 or more |
| Runs | first\_rep | First replication number in the block. Also the first substream | whole number, 1 or more |
| Runs | last\_rep | Last replication number in the block | first\_rep or higher |
| Runs | master\_seed | Seed for the generator | whole number, 1 to 2147483646 |
| Runs | antithetic | Antithetic pairs, odd rep with the next even rep | Y or N |
| Runs | event\_log | Write one row per request as well as the weekly file | Y or N |
| Runs | run\_night | Date of the evening the block starts | date |
| Runs | note | Free text, ignored by the engine | any |
| Streams | stream | Stream number for this source. Applies to every row in Runs | 1 to 99 |
| Streams | draw\_mode | When the value is drawn. See engine notes, section 3 | at\_request or at\_event |
| Streams | note | Free text, ignored by the engine | any |

## transfer\_fleet\_model\_description\_v2.3.docx

[Open the file](inputs/transfer_fleet_model_description_v2.3.docx) · Word document, 41 KB

Model description, version 2.3. Gallinas Rural Health Cooperative, Planning and Analysis, Las Vegas, New Mexico. Prepared by Igor Rivera. Checked against the January to March 2026 dispatch log and signed off by Margaret Cunningham on 27 April 2026.

#### 1. What the model is for

The cooperative runs the transfer desk for its six member sites. Four ambulances, crewed under contract by the county services, move patients from member sites to hospitals in Santa Fe, Albuquerque and Pueblo. The Transport Committee wants to know how five changes to posts and shifts would alter waits. The model is a discrete-event simulation of the desk, the units and the patients, written in Python.

#### 2. Demand

There are two kinds of request. Priority 1 (P1) patients need to move as soon as a unit can reach them. Priority 2 (P2) patients are booked transfers that can wait their turn. Demand is the same in every week of the run: it varies by hour and day within the week and has no season or growth.

- P1: 22 requests a week on average, all seven days. Non-homogeneous Poisson process, generated by thinning against the hourly profile in Table 1.

- P2: 38 requests a week on average. Poisson at a constant rate from 08:00 to 18:00, Monday to Friday; none at other times.

- Sending site and receiving city are drawn independently for each request from Tables 2 and 3.

*Table 1. P1 hourly profile (1.00 = average hour)*

| **Hour starting** | **00** | **01** | **02** | **03** | **04** | **05** | **06** | **07** | **08** | **09** | **10** | **11** |
|-------------------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|--------|
| Factor            | 0.55   | 0.50   | 0.45   | 0.40   | 0.40   | 0.45   | 0.55   | 0.70   | 0.95   | 1.20   | 1.40   | 1.50   |
| Hour starting     | 12     | 13     | 14     | 15     | 16     | 17     | 18     | 19     | 20     | 21     | 22     | 23     |
| Factor            | 1.50   | 1.50   | 1.50   | 1.50   | 1.45   | 1.40   | 1.30   | 1.20   | 1.10   | 0.95   | 0.80   | 0.70   |

*Table 2. Share of requests by sending site*

| **Site**   | **Code** | **P1** | **P2** |
|------------|----------|--------|--------|
| Las Vegas  | LVS      | 34%    | 38%    |
| Raton      | RAT      | 20%    | 22%    |
| Taos       | TAO      | 22%    | 24%    |
| Clayton    | CLY      | 7%     | 5%     |
| Santa Rosa | SRO      | 10%    | 7%     |
| Mora       | MOR      | 7%     | 4%     |

*Table 3. Receiving city, by sending site (P1 and P2 alike)*

| **Sending site** | **Santa Fe (SAF)** | **Albuquerque (ABQ)** | **Pueblo (PUB)** |
|------------------|--------------------|-----------------------|------------------|
| Las Vegas        | 55%                | 45%                   | 0%               |
| Raton            | 15%                | 40%                   | 45%              |
| Taos             | 60%                | 40%                   | 0%               |
| Clayton          | 10%                | 45%                   | 45%              |
| Santa Rosa       | 30%                | 70%                   | 0%               |
| Mora             | 70%                | 30%                   | 0%               |

#### 3. Times

- Turnout, from dispatch to wheels rolling: 8 minutes for P1, 15 minutes for P2, fixed.

- Loading at the sending site: lognormal, mean 35 minutes for P1 and 25 minutes for P2, coefficient of variation 0.35.

- Handover at the receiving hospital: lognormal, mean 30 minutes, coefficient of variation 0.40.

- Driving: Table 4 times a lognormal factor with mean 1 and coefficient of variation 0.12. Each request has two factors, one for the drive to the patient and one for the loaded drive. The empty drive back to post uses the table value.

*Table 4. Drive times, minutes*

|     | **LVS** | **RAT** | **TAO** | **CLY** | **SRO** | **MOR** | **SAF** | **ABQ** | **PUB** |
|-----|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| LVS | –       | 105     | 100     | 150     | 65      | 40      | 70      | 125     | 200     |
| RAT | 105     | –       | 110     | 95      | 165     | 100     | 165     | 215     | 100     |
| TAO | 100     | 110     | –       | 195     | 165     | 65      | 95      | 150     | 195     |
| CLY | 150     | 95      | 195     | –       | 160     | 165     | 225     | 265     | 190     |
| SRO | 65      | 165     | 165     | 160     | –       | 105     | 110     | 115     | 260     |
| MOR | 40      | 100     | 65      | 165     | 105     | –       | 105     | 160     | 195     |
| SAF | 70      | 165     | 95      | 225     | 110     | 105     | –       | 65      | 260     |
| ABQ | 125     | 215     | 150     | 265     | 115     | 160     | 65      | –       | 315     |
| PUB | 200     | 100     | 195     | 190     | 260     | 195     | 260     | 315     | –       |

#### 4. Units, posts and shifts

Table 5 gives the current roster and Table 6 the five options. The committee uses letters and the engine uses scenario codes. Slot numbers are the same in every scenario: a slot is the same unit even when its hours change.

*Table 5. Current roster (scenario S0)*

| **Slot** | **Post**  | **Hours**   | **Days**  |
|----------|-----------|-------------|-----------|
| 1        | Las Vegas | 24 hours    | every day |
| 2        | Raton     | 24 hours    | every day |
| 3        | Las Vegas | 07:00–19:00 | every day |
| 4        | Taos      | 07:00–19:00 | every day |
| 5        | not used  |             |           |

*Table 6. Options*

| **Option** | **Scenario** | **Change from current**                                                      | **Rostered unit hours a week** |
|------------|--------------|------------------------------------------------------------------------------|--------------------------------|
| Current    | S0           | none                                                                         | 504                            |
| A          | S1           | Slot 4 (Taos) goes to 24 hours                                               | 588                            |
| B          | S2           | Add slot 5 at Las Vegas, 09:00–21:00, Monday to Friday                       | 564                            |
| C          | S3           | Swap: slot 2 (Raton) drops to 07:00–19:00 and slot 4 (Taos) goes to 24 hours | 504                            |
| D          | S4           | Slots 3 and 4 start later: 10:00–22:00 instead of 07:00–19:00                | 504                            |
| E          | S5           | Add slot 5 at Las Vegas, 08:00–18:00, Monday to Friday, P2 transfers only    | 554                            |

#### 5. Dispatch rules

- P1 requests are served before P2, and each list is worked in order of request time. A P1 request that no unit can take yet does not block the ones behind it. The P2 list is worked strictly in order.

- The nearest free unit on shift goes. A unit that finishes a handover can be sent straight to a waiting patient from the receiving hospital. If nothing is waiting it drives back to its post and cannot be dispatched until it gets there.

- A 12-hour or 10-hour unit takes a P1 only if at least one hour of its shift is left. It takes a P2 only if at least three-quarters of the expected job length is left. Crews finish a job they have started, even past the end of shift.

- P2 transfers are dispatched only between 07:00 and 20:00, and only if another unit that can take P1 patients is free and on shift. The option E van is exempt from that second condition.

- The desk looks at its lists when a request arrives, when a unit comes free, and on the hour from 07:00 to 22:00.

#### 6. Breakdowns

Each unit has its own clock. Time between breakdowns is exponential with a mean of 900 hours, and repair time is lognormal with a mean of 9 hours and a coefficient of variation of 0.60. A breakdown takes effect at the end of the job in progress. The unit comes back into service at its post one hour after the repair is done.

#### 7. Clock and starting state

Time zero is 00:00 on a Monday. Every run starts with all units at their posts and both lists empty. This is not how the desk really looks on a Monday morning: there are normally booked P2 patients carried over. Week 1 is the first seven days. After the last week no new requests are created, and the run carries on until everyone has been moved, so each request has a completed wait.

#### 8. Measures

| **Measure**              | **Definition**                                                                                                    | **Unit** |
|--------------------------|-------------------------------------------------------------------------------------------------------------------|----------|
| Average P1 wait          | Request time to unit at the bedside, averaged over P1 requests                                                    | minutes  |
| P1 share within 90       | P1 requests with a wait of 90 minutes or less, divided by all P1 requests                                         | percent  |
| P1 wait, 90th percentile | The wait that nine in ten P1 patients do not exceed                                                               | minutes  |
| Average P2 wait          | Request time to unit at the bedside, averaged over P2 requests, nights and weekends included                      | hours    |
| Unit busy share          | Busy unit hours divided by rostered unit hours. Busy time runs from dispatch to back at post, and overtime counts | percent  |

A request belongs to the week in which it was made, whenever it was served. The first two measures are the ones the committee compares between options. The other three are background.

#### 9. Version history

| **Version** | **Date**    | **Change**                                                     |
|-------------|-------------|----------------------------------------------------------------|
| 2.0         | 12 Jan 2026 | Rebuilt from the 2024 spreadsheet model                        |
| 2.1         | 16 Feb 2026 | Return-to-post rule; Pueblo added as a receiving city          |
| 2.2         | 23 Mar 2026 | Breakdowns by unit; drive times revised with the transfer desk |
| 2.3         | 27 Apr 2026 | Slot 5 and options A to E; signed off for use                  |

## transport\_committee\_notes\_2026-05-06.pdf

[Open the file](inputs/transport_committee_notes_2026-05-06.pdf) · PDF, 48 KB

```
--- page 1 of 2 ---
Transport Committee
Notes of the meeting on Wednesday 6 May 2026, 1:30 to 2:40 pm, cooperative office, Las Vegas, and by video
Present
Role
Debra Dixon (chair)
Chief nursing officer, Raton
Cheryl Chavez
Clinic administrator, Clayton
Juan Simmons
Transfer desk manager, cooperative
Guadalupe Young
Finance manager, cooperative
Margaret Cunningham
Director of planning and analysis, cooperative
Jason Silva (notes)
Program coordinator, cooperative
1. Notes of 8 April
Agreed without changes. Juan has sent the revised call-back sheet to all six sites, so that action is closed.
2. Transfer desk report
Juan reported 94 P1 and 161 P2 transfers for April. Two units were off the road for repairs at the same time on 
17 April and one P1 patient from Clayton went by the Raton fire department unit. The longest P2 waits are still 
over weekends.
3. Fleet options
Margaret told the committee that the fleet model is signed off and a short trial run has been done. The 
committee confirmed the five options to be compared with the current roster:

A: Taos unit staffed around the clock

B: extra weekday unit at Las Vegas, 9 am to 9 pm

C: Raton to days only, Taos around the clock

D: both day units start at 10 am instead of 7 am

E: weekday van at Las Vegas for booked transfers only
Debra asked how exact the figures would be. Last time the committee was given averages with no margin and 
spent an hour arguing over a two-minute gap. After discussion it was agreed that:

Each option is compared with the current roster. Options are not compared with one another at this stage.

The two figures that count are the average P1 wait and the share of P1 patients reached within 90 minutes.

The change in average P1 wait should be known to within 3 minutes either way, and the change in the share 
within 90 minutes to within 1 percentage point either way.

The committee wants to be 95% confident in all ten results together (five options, two figures each), not in 
each one alone.

The longest waits (the 90th percentile for P1), the average P2 wait and how busy the units are should be 
shown for each roster as background. No set precision is needed for these.
Cheryl asked whether the results would cover a bad winter. Margaret said not in this round: the model uses a 
typical week all year, and the question is how each roster performs once it has settled in, not how the first few 
weeks go.
Gallinas Rural Health Cooperative   |   Transport Committee, 6 May 2026   |   page 1

--- page 2 of 2 ---
Guadalupe will cost the options separately.
4. Dates
Date
What
Thursday 14 May
Main model run, overnight
Monday 18 May
Second run night, held in case it is needed
Wednesday 27 May
Results in the committee papers
Wednesday 3 June
Next meeting, 1:30 pm. Decision on options
5. Other business
The Santa Rosa site will change its main transfer phone number on 1 June. Jason to circulate.
Gallinas Rural Health Cooperative   |   Transport Committee, 6 May 2026   |   page 2
```
