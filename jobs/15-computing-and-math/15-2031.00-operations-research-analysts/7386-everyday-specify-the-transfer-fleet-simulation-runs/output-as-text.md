# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## run\_control.xlsx

[Open the file](output/run_control.xlsx) · Excel workbook, 9 KB

**Sheet: Runs**

| run\_id | batch | scenario | warmup\_weeks | stats\_weeks | first\_rep | last\_rep | master\_seed | antithetic | event\_log | run\_night | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N1\_S0 | 1 | S0 | 16 | 62 | 13 | 76 | 20260504 | N | Y | 2026-05-14 | Current roster |
| N1\_S1 | 1 | S1 | 16 | 62 | 13 | 76 | 20260504 | N | Y | 2026-05-14 | Option A: Taos 24 hours |
| N1\_S2 | 1 | S2 | 16 | 62 | 13 | 76 | 20260504 | N | Y | 2026-05-14 | Option B: extra weekday unit, Las Vegas |
| N1\_S3 | 1 | S3 | 16 | 62 | 13 | 76 | 20260504 | N | Y | 2026-05-14 | Option C: Raton days, Taos 24 hours |
| N1\_S4 | 1 | S4 | 16 | 62 | 13 | 76 | 20260504 | N | Y | 2026-05-14 | Option D: day units start 10:00 |
| N1\_S5 | 1 | S5 | 16 | 62 | 13 | 76 | 20260504 | N | Y | 2026-05-14 | Option E: weekday P2 van, Las Vegas |
| N2\_S0 | 2 | S0 | 16 | 62 | 77 | 140 | 20260504 | N | Y | 2026-05-18 | Held. Current roster |
| N2\_S1 | 2 | S1 | 16 | 62 | 77 | 140 | 20260504 | N | Y | 2026-05-18 | Held. Option A: Taos 24 hours |
| N2\_S2 | 2 | S2 | 16 | 62 | 77 | 140 | 20260504 | N | Y | 2026-05-18 | Held. Option B: extra weekday unit, Las Vegas |
| N2\_S3 | 2 | S3 | 16 | 62 | 77 | 140 | 20260504 | N | Y | 2026-05-18 | Held. Option C: Raton days, Taos 24 hours |
| N2\_S4 | 2 | S4 | 16 | 62 | 77 | 140 | 20260504 | N | Y | 2026-05-18 | Held. Option D: day units start 10:00 |
| N2\_S5 | 2 | S5 | 16 | 62 | 77 | 140 | 20260504 | N | Y | 2026-05-18 | Held. Option E: weekday P2 van, Las Vegas |

**Sheet: Streams**

| source\_no | source | belongs\_to | stream | draw\_mode | note |
|---|---|---|---|---|---|
| 1 | P1 request times | request | 1 | at\_request | Same patients in every roster |
| 2 | P2 request times | request | 2 | at\_request | Same patients in every roster |
| 3 | Sending site | request | 3 | at\_request | Same patients in every roster |
| 4 | Receiving city | request | 4 | at\_request | Same patients in every roster |
| 5 | Loading time | request | 5 | at\_request | Same patients in every roster |
| 6 | Handover time | request | 6 | at\_request | Same patients in every roster |
| 7 | Drive-time factors (two per request) | request | 7 | at\_request | Same patients in every roster |
| 8 | Breakdown and repair, slot 1 | unit | 8 | at\_event | Own stream for the slot |
| 9 | Breakdown and repair, slot 2 | unit | 9 | at\_event | Own stream for the slot |
| 10 | Breakdown and repair, slot 3 | unit | 10 | at\_event | Own stream for the slot |
| 11 | Breakdown and repair, slot 4 | unit | 11 | at\_event | Own stream for the slot |
| 12 | Breakdown and repair, slot 5 | unit | 12 | at\_event | Own stream. Slot used in S2 and S5 only |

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

## run\_specification.docx

[Open the file](output/run_specification.docx) · Word document, 611 KB

Model version 2.3. Five roster options (A to E) against the current roster. Main run Thursday 14 May 2026, second night Monday 18 May 2026. For Igor Rivera, to set up the runs and code the post-processing; the pilot working is in Appendix A. The control file, run_control.xlsx, carries the same settings.

#### 1. Settings

| **Setting**                          | **Value**                                                                                                                                                   | **Control file field**                    |
|--------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| Warm-up                              | 16 weeks, the same for every roster                                                                                                                         | warmup_weeks = 16                         |
| Weeks that count                     | 62 (weeks 17 to 78), so 78 simulated weeks per replication                                                                                                  | stats_weeks = 62                          |
| Replications, Thursday               | 64 for each of the six rosters, numbered 13 to 76                                                                                                           | first_rep = 13, last_rep = 76, batch = 1  |
| Replications, Monday, only if needed | 64 more for each roster, numbered 77 to 140                                                                                                                 | first_rep = 77, last_rep = 140, batch = 2 |
| Master seed                          | 20260504 in every row, the pilot seed                                                                                                                       | master_seed                               |
| Streams                              | 1 to 12 in sheet order, one per source, shared by all rosters                                                                                               | Streams sheet, stream                     |
| When values are drawn                | Sources 1 to 7 at_request; sources 8 to 12 at_event                                                                                                         | Streams sheet, draw_mode                  |
| Antithetic pairs                     | Off                                                                                                                                                         | antithetic = N                            |
| Event log                            | On. The 90th percentile cannot be worked out without it                                                                                                     | event_log = Y                             |
| Precision required                   | Change in average P1 wait to within ±3 minutes and change in share within 90 to within ±1 percentage point, with 95% confidence in all ten results together | none; coded in post-processing            |

#### 2. Run plan

- **Warm-up: 16 weeks.** The model starts with empty lists, which flatters every roster, and the committee asked about performance once a roster has settled in. P1 waits settle in about five weeks. Average P2 wait under option D is much slower and is still creeping up until about week 16. All rosters use the slowest one’s warm-up so that each comparison covers the same weeks and the same patients.

- **Length: 62 weeks after the warm-up.** That makes 78 weeks in all, as in the pilot, so the pilot’s spread and run time carry over directly.

- **Replications: 64 per roster.** On the pilot figures 37 would just meet the precision, and the share within 90 for option D is what sets that number. But the pilot had only 12 replications, so its spread is itself uncertain, and 37 would have only about a 3 in 10 chance of passing all ten tests. 64 raises that to about 8 in 10.

- **Run time: 9 hours 53 minutes.** 6 rosters × 64 replications × 78 weeks × 9.5 seconds ÷ 8 workers. A start at 18:00 on Thursday finishes at about 03:53, two hours before the backup takes the PC. 72 replications would finish at about 05:07 for only a small gain (about 87% against 82%), and Monday is already held for a shortfall. 64 is also a multiple of 8, so no worker sits idle.

*Table 1. What happens when*

| **When**            | **What**                                                                      |
|---------------------|-------------------------------------------------------------------------------|
| Thu 14 May, daytime | Test the post-processing on the pilot file (section 6). Load run_control.xlsx |
| Thu 14 May, 18:00   | One-minute engine test (section 6), then start batch 1. Batch 2 stays held    |
| Fri 15 May, morning | File checks, then the precision check (section 7). Tell Margaret the outcome  |
| Mon 18 May, 18:00   | Batch 2, only if Friday’s check calls for it (section 8)                      |
| Tue 19 May          | If batch 2 ran: combine both nights and recompute everything                  |
| Wed 27 May          | Results in the committee papers                                               |

#### 3. Random numbers

The six rosters face the same patients. Replication r of every roster uses the same seed, streams and substream, so the same requests arrive at the same times with the same sites, cities, loading, handover and drive-time factors. Most of the luck then cancels when an option is compared with the current roster. In the pilot this cut the replications needed from 58 to 37 (Table A4).

*Table 2. Streams sheet*

| **Sources**                                                              | **Stream** | **Draw mode** | **Why**                                                                                                                                                     |
|--------------------------------------------------------------------------|------------|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1 to 7: request times, site, city, loading, handover, drive-time factors | 1 to 7     | at_request    | The value travels with the patient. With at_event, patients would swap values as soon as two rosters dispatched differently, and the matching would be lost |
| 8 to 12: breakdown and repair, slots 1 to 5                              | 8 to 12    | at_event      | The only mode the engine allows. Each slot has its own stream, so the extra unit in options B and E does not disturb slots 1 to 4                           |

- **Keep the pilot seed and start at replication 13.** Replication number is also substream number, so 13 onward is guaranteed not to overlap the pilot. Starting at 1 with this seed would repeat the pilot’s random numbers.

- **Leave the 12 pilot replications out of the results.** They were used to choose these settings, and they have no event log.

- **Monday carries on at 77** with the same seed and streams, so the two nights are independent and can be combined.

- **Antithetic pairs stay off.** The two halves of a pair are not independent, so the formulas below would not hold, and the option has never been tried.

#### 4. Estimates for each roster

Notation: s is the roster (0 to 5), r the replication, w the week and n the number of replications. W = 16 and L = 62 are warmup_weeks and stats_weeks; read them from the control file. Keep only rows with w from W + 1 to W + L.

**Step 1. One value per replication.** For the four measures that come from the weekly file, add up the top and the bottom over the 62 weeks first, and then divide:

(picture: Formula 1: X\_{s,r}=c\\\dfrac{\sum\_{w=W+1}^{W+L}A\_{s,r,w}}{\sum\_{w=W+1}^{W+L}B\_{s,r,w}}) (1)

*Table 3. Columns for formula (1)*

| **Measure**        | **A (top)**     | **B (bottom)**   | **c** | **Unit** |
|--------------------|-----------------|------------------|-------|----------|
| Average P1 wait    | p1_wait_sum_min | p1_requests      | 1     | minutes  |
| P1 share within 90 | p1_within_90    | p1_requests      | 100   | percent  |
| Average P2 wait    | p2_wait_sum_hr  | p2_requests      | 1     | hours    |
| Unit busy share    | busy_unit_hr    | rostered_unit_hr | 100   | percent  |

Do not average the weekly averages. Busy weeks have more patients and longer waits, so that understates the result: in the pilot it gives 127.4 minutes for the current roster’s P1 wait where formula (1) gives 129.7.

**90th percentile of P1 wait.** Use the event log. Take every row of the replication with priority P1 and week from W + 1 to W + L, and compute wait = bedside_time − request_time in minutes. With M waits sorted from shortest to longest, the value is the one in position k, with no interpolation:

(picture: Formula 2: X\_{s,r}=v\_{(k)},\qquad k=\left\lceil 0.9\\M\right\rceil) (2)

In integer arithmetic k = (9M + 9) // 10. With 10 waits that is the 9th shortest; with 11, the 10th.

**Step 2. One value per roster**, with a margin. Average over replications, where *S_(s)* is the standard deviation of the n replication values (divisor n − 1):

(picture: Formula 3: \bar{X}\_{s}=\dfrac{1}{n}\sum\_{r}\\X\_{s,r},\qquad S_s=\sqrt{\dfrac{1}{n-1}\sum\_{r}\\\left(X\_{s,r}-\bar{X}\_s\right)^2}) (3)

(picture: Formula 4: \mathrm{margin}\_s=t\_{0.975,\\n-1}\\\dfrac{S_s}{\sqrt{n}}) (4)

Report all five measures this way for all six rosters. These margins are ordinary 95% margins, one at a time, and are background only: the committee set no precision for them. t is 1.9983 for n = 64 and 1.9788 for n = 128. Do not compare two rosters by seeing whether these margins overlap; section 5 does that properly.

#### 5. Differences from the current roster

For each option j = 1 to 5 and each of the two committee measures, take the difference within each replication first, always option minus current:

(picture: Formula 5: D\_{j,r}=X\_{j,r}-X\_{0,r},\qquad \bar{D}\_j=\dfrac{1}{n}\sum\_{r}\\D\_{j,r}) (5)

(picture: Formula 6: S\_{D_j}=\sqrt{\dfrac{1}{n-1}\sum\_{r}\\\left(D\_{j,r}-\bar{D}\_j\right)^2}) (6)

(picture: Formula 7: H_j=t\_{0.9975,\\n-1}\\\dfrac{S\_{D_j}}{\sqrt{n}},\qquad \mathrm{interval}=\bar{D}\_j\pm H_j) (7)

- **Where 0.9975 comes from.** The committee wants 95% confidence in all ten results together. The 5% risk is shared equally, 0.5% to each interval, split between two ends: 1 − 0.05 ÷ (2 × 10) = 0.9975. Each interval is a 99.5% interval by itself, and the ten together are right at least 95% of the time (Bonferroni).

- **Values.** In Python, scipy.stats.t.ppf(0.9975, n-1): 2.9093 for n = 64 and 2.8569 for n = 128. The everyday figure of about 2.00 is wrong here.

- **Pair by replication number.** Do not work out the spread of each roster separately and add the two; that throws away the benefit of section 3.

- **Signs.** A negative change in P1 wait is an improvement. A positive change in share within 90 is an improvement, in percentage points. If the interval leaves out zero, call the change clear; if not, say that no clear change was found.

- **Options are not compared with one another.** The intervals do not cover that, and the committee has not asked for it at this stage.

*Table 4. Tables the post-processing writes*

| **Table**    | **Rows**                        | **Columns**                                                                                                                                               |
|--------------|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| differences  | 10: five options × two measures | option, scenario, measure, n, current roster value, option value, change, *S_(D)*, t, H, lower, upper, limit, pass (Y/N), clear (Y/N), N from formula (8) |
| rosters      | 30: six rosters × five measures | scenario, measure, unit, n, value, *S_(s)*, margin, lower, upper                                                                                          |
| replications | One per roster and replication  | scenario, rep, the five values from step 1 (kept so that any figure can be traced)                                                                        |

Keep full precision throughout. Round only for the committee paper: one decimal for minutes, percentages and hours.

#### 6. Tests before the run

**Post-processing.** Run the code on the pilot file with W = 16, L = 62 and replications 1 to 12. It should reproduce the change, *S_(D)* and H columns of Table A2 and all of Table A5 to the last decimal shown. The percentile needs the event log, so try that on the engine test’s output.

**Engine.** The event log was off in the pilot, so try it once before the long run. In a separate copy of the control file, use one row: S0, warmup_weeks 0, stats_weeks 4, replication 1 to 1, seed 20260504, antithetic N, event_log Y. It takes about 40 seconds. Weeks 1 and 2 should match the pilot file:

| **week** | **p1_requests** | **p1_wait_sum_min** | **p1_within_90** | **p2_requests** | **p2_wait_sum_hr** | **busy_unit_hr** |
|----------|-----------------|---------------------|------------------|-----------------|--------------------|------------------|
| 1        | 23              | 2265.4              | 11               | 31              | 227.53             | 301.3            |
| 2        | 25              | 4813.6              | 4                | 37              | 847.72             | 374.9            |

Also check that event log waits are in minutes and add up to the weekly file. If the engine test fails, do not start batch 1 until it is fixed. A start after 20:00 would not finish by 06:00; in that case leave it and use Monday night for batch 1.

#### 7. Friday morning check

**First, the files.** If any of these fails, fix it before looking at precision.

1\. The weekly file has 29,952 rows (6 rosters × 64 replications × 78 weeks), with replications 13 to 76 and weeks 1 to 78 in full, and there is an event log for each of the 384 replications.

2\. p1_requests and p2_requests are identical across all six rosters for every replication and week. If they are not, the rosters did not get the same patients and the pairing has failed.

3\. rostered_unit_hr is 504, 588, 564, 504, 504 and 554 in every week for S0 to S5.

4\. For each roster, replication and week, the event log gives the same P1 and P2 counts, the same number within 90 and, apart from rounding, the same total waits as the weekly file.

5\. The warm-up was long enough. For S4, take the average P2 wait by formula (1) over weeks 17 to 47 minus the same over weeks 48 to 78 in each replication, and put an ordinary 95% interval on the mean. If the whole interval is below zero, the model was still filling up: tell Margaret before reporting anything. Every week is in the output, so a longer warm-up can be applied without rerunning.

**Then, the precision.** Compute the ten half-widths H from formula (7). The run passes if all five for average P1 wait are 3.00 minutes or less **and** all five for share within 90 are 1.00 percentage point or less, before rounding. One miss is a shortfall.

Also compute, for each of the ten, the total number of replications it needs, where h is 3 or 1 and the result is rounded up. N\* is the largest of the ten:

(picture: Formula 8: N_j=\left\lceil\left(\dfrac{t\_{0.9975,\\n-1}\\S\_{D_j}}{h}\right)^{2}\right\rceil,\qquad N^{\*}=\mathrm{largest}\\ N_j) (8)

Decide on H and N\* alone. Whether an option looks good or bad, or whether a change is clear, is not a reason to run more or to stop.

#### 8. Monday 18 May

*Table 5. What to run*

| **Friday’s result**                    | **Monday’s run**                                                                                                                                                                                                                                        | **Control file**                                                            |
|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| All ten pass                           | Nothing. Report on 64 replications and release the PC                                                                                                                                                                                                   | Leave batch 2 held                                                          |
| One or more miss, N\* is 128 or less   | 64 more replications of all six rosters (about 9 h 53 min)                                                                                                                                                                                              | Release batch 2 exactly as filled in                                        |
| One or more miss, N\* is more than 128 | S0 and only the options that missed, with more replications each: see Table 6. Tell Margaret on Friday                                                                                                                                                  | Delete the batch 2 rows not needed, leave no blank row, and change last_rep |
| Some replications are missing          | Work out the precision on the replications complete in all six rosters. On Monday, first rerun the missing ones (same seed, same numbers). Add the run above if the precision missed, shortened so that Monday’s total is no more than 384 replications | Add batch 2 rows for the missing numbers. Cut last_rep in the others to fit |

In the second case all six rosters run, not just the ones that missed, so that every figure in the committee paper rests on the same 128 replications. Doubling the replications cuts each H by about 30%: anything up to about 4.3 minutes or 1.4 points on Friday should pass on Tuesday. The third case would need twice the spread seen in the pilot and is unlikely.

*Table 6. Third case: replications that fit in Monday night*

| **Options that missed** | **New replications for S0 and each** | **last_rep (first_rep = 77)** | **Total with Thursday** |
|-------------------------|--------------------------------------|-------------------------------|-------------------------|
| 1                       | 192                                  | 268                           | 256                     |
| 2                       | 128                                  | 204                           | 192                     |
| 3                       | 96                                   | 172                           | 160                     |
| 4                       | 72                                   | 148                           | 136                     |
| 5                       | 64 (batch 2 as filled in)            | 140                           | 128                     |

**On Tuesday**, put the replication values from both nights in one list and redo sections 4, 5 and 7 with the new n and its t value. Never average the two nights’ results. If rosters have different numbers of replications, each difference uses only the replications that both S0 and the option have.

There is no third night. If a figure still misses on Tuesday, report it with the margin it achieved and say that it is wider than the committee asked for.

#### 9. Assumptions

- “To within 3 minutes either way” and “1 percentage point either way” are read as the half-width H of the intervals in formula (7).

- Monday night has the same hours and all 8 workers, as on Thursday. Igor to confirm.

- Event log times are in minutes from time zero. The engine notes do not give the unit; the engine test will show it.

- The results describe a typical week, all year. As Margaret told the committee, a bad winter is not covered, and the margins measure only the simulation’s own chance variation, not whether the model’s inputs are right.

#### Appendix A. Pilot working

Source: pilot_weekly_2026-05-04.csv. Six rosters, 12 replications each, 78 weeks, seed 20260504, 5,616 weekly rows. No rows are missing and request counts match across rosters in every replication and week. **The pilot’s waits and changes are shown to trace the settings and test the code. They are not results, and should not go to the committee.**

##### A1. Warm-up

For each week, waits and requests were added over the 12 replications and divided, and the weekly series was then smoothed with a nine-week moving average (four weeks each side, fewer near the start). This is Welch’s method.

(picture)

*Figure A1. Pilot by week of run. Heavy lines are nine-week moving averages; thin lines are the unsmoothed weeks for the current roster and option D.*

*Table A1. Smoothed value as a percentage of the average over weeks 17 to 78*

| **Week**                  | **1** | **2** | **4** | **6** | **8** | **10** | **12** | **14** | **16** | **18** | **20** |
|---------------------------|-------|-------|-------|-------|-------|--------|--------|--------|--------|--------|--------|
| P1 wait, current          | 86    | 94    | 99    | 100   | 99    | 101    | 100    | 101    | 100    | 98     | 98     |
| P1 wait, option D         | 85    | 95    | 97    | 100   | 100   | 101    | 101    | 101    | 100    | 98     | 98     |
| Share within 90, current  | 125   | 111   | 102   | 98    | 99    | 97     | 98     | 99     | 101    | 104    | 105    |
| Share within 90, option D | 124   | 107   | 104   | 98    | 98    | 94     | 95     | 97     | 101    | 106    | 105    |
| P2 wait, current          | 67    | 74    | 94    | 96    | 96    | 94     | 92     | 91     | 95     | 93     | 91     |
| P2 wait, option D         | 46    | 60    | 79    | 85    | 86    | 89     | 89     | 90     | 96     | 95     | 94     |

- P1 wait and the share within 90 reach their level within about five weeks. Judged on these alone, a much shorter warm-up would do.

- Average P2 wait under option D starts at less than half its level, reaches 85% by week 6 and then climbs slowly to 96% by week 16. From there it only wanders with the busy and quiet spells. P2 patients compete for the same units as P1 patients, so this has to settle before anything is counted.

- All six rosters have the same patients, so the dips and humps they share (the hump near week 32, for example) are chance, not settling in. Only a steady climb from the start counts as warm-up.

- The choice is not delicate. Warm-ups of 8, 12, 16, 20 and 26 weeks would need 32, 35, 37, 40 and 40 replications; 64 covers them all.

##### A2. Replications

Formulas (1) and (5) to (7) were applied to weeks 17 to 78 of the 12 pilot replications. “Needed” is the smallest n that brings the half-width down to the limit, with t taken at that n. “H at 64” is the half-width to expect on Friday if the pilot’s spread holds.

*Table A2. Pilot differences from the current roster (n = 12, t = 3.4966)*

| **Measure**              | **Option** | **Change** | ***S_(D)*** | **H at 12** | **Limit** | **Needed** | **H at 64** | **Chance of passing at 64** |
|--------------------------|------------|------------|-------------|-------------|-----------|------------|-------------|-----------------------------|
| P1 wait, min             | A          | −23.1578   | 3.1049      | 3.1340      | 3         | 13         | 1.13        | over 99%                    |
| P1 wait, min             | B          | −26.3160   | 2.5905      | 2.6148      | 3         | 11         | 0.94        | over 99%                    |
| P1 wait, min             | C          | −1.6211    | 2.8941      | 2.9213      | 3         | 12         | 1.05        | over 99%                    |
| P1 wait, min             | D          | −10.9158   | 3.2818      | 3.3126      | 3         | 14         | 1.19        | over 99%                    |
| P1 wait, min             | E          | −12.2501   | 1.9071      | 1.9250      | 3         | 8          | 0.69        | over 99%                    |
| Share within 90, pts     | A          | 7.9199     | 1.0561      | 1.0660      | 1         | 14         | 0.38        | over 99%                    |
| Share within 90, pts     | B          | 11.1632    | 1.7904      | 1.8072      | 1         | 30         | 0.65        | 94%                         |
| Share within 90, pts     | C          | 0.1671     | 1.2877      | 1.2998      | 1         | 18         | 0.47        | over 99%                    |
| **Share within 90, pts** | **D**      | **0.0485** | **2.0308**  | **2.0499**  | **1**     | **37**     | **0.74**    | **86%**                     |
| Share within 90, pts     | E          | 6.0847     | 1.3390      | 1.3516      | 1         | 19         | 0.49        | over 99%                    |

- **Option D’s share within 90 sets the count: 37.** Every other figure needs 30 or fewer, and the P1 waits need 14 or fewer.

- **That number rests heavily on one replication.** In pilot replication 1, option D’s share was 5.5 points below the current roster; the other eleven lie between −0.6 and +3.1. Without it *S_(D)* would be 1.11, not 2.03. It is a valid result, so it stays in, but it shows how loosely 12 replications pin down the spread.

- **Hence the allowance.** The true spread could well be larger than the pilot’s. “Chance of passing” allows for that: it is the probability that a fresh sample of 64 has an *S_(D)* small enough, given only 12 pilot values (F distribution, 63 and 11 degrees of freedom).

*Table A3. Why 64*

| **Replications per roster** | **Expected H, option D share** | **Chance that all ten pass** | **Run time**   | **Finish from 18:00** |
|-----------------------------|--------------------------------|------------------------------|----------------|-----------------------|
| 40                          | 0.96                           | 39%                          | 6 h 10 min     | 00:10                 |
| 48                          | 0.86                           | 57%                          | 7 h 25 min     | 01:25                 |
| 56                          | 0.79                           | 71%                          | 8 h 39 min     | 02:39                 |
| **64**                      | **0.74**                       | **82%**                      | **9 h 53 min** | **03:53**             |
| 72                          | 0.69                           | 87%                          | 11 h 07 min    | 05:07                 |

The chance that all ten pass comes from 4,000 simulated repeats that use the pilot’s spreads and the correlations between the ten figures, with the same allowance for a 12-replication pilot. It is a guide, good to a few points. 80 replications would run past 06:00.

##### A3. What the shared random numbers are worth

*Table A4. Replications needed with and without shared patients*

| **Option** | **P1 wait: *S_(D)* shared** | ***S_(D)* separate** | **Needed shared** | **Needed separate** | **Share: *S_(D)* shared** | ***S_(D)* separate** | **Needed shared** | **Needed separate** |
|------------|-----------------------------|----------------------|-------------------|---------------------|---------------------------|----------------------|-------------------|---------------------|
| A          | 3.10                        | 6.52                 | 13                | 42                  | 1.06                      | 2.45                 | 14                | 52                  |
| B          | 2.59                        | 5.64                 | 11                | 33                  | 1.79                      | 2.42                 | 30                | 51                  |
| C          | 2.89                        | 6.45                 | 12                | 41                  | 1.29                      | 2.29                 | 18                | 46                  |
| D          | 3.28                        | 6.36                 | 14                | 40                  | 2.03                      | 2.60                 | 37                | 58                  |
| E          | 1.91                        | 5.61                 | 8                 | 32                  | 1.34                      | 2.21                 | 19                | 44                  |

“Separate” is the spread the differences would have if the two rosters had unrelated patients: the square root of the sum of the two rosters’ variances.

##### A4. The second look

Checking on Friday and perhaps running more on Monday gives the intervals a second chance, which can lower confidence a little. The rule looks only at the spread, never at the direction of the changes, so the effect is small. In 200,000 simulated repeats for each of five spreads, with normally distributed differences, an interval meant to miss 0.50% of the time missed at most 0.57%. No correction is made.

##### A5. Roster values for testing the code

*Table A5. Pilot rosters, weeks 17 to 78, n = 12: value ± margin from formulas (3) and (4)*

| **Roster**  | **Average P1 wait, min** | **Share within 90, %** | **Average P2 wait, hours** | **Unit busy share, %** |
|-------------|--------------------------|------------------------|----------------------------|------------------------|
| S0 Current  | 129.651 ± 2.797          | 32.510 ± 0.983         | 30.197 ± 3.310             | 71.973 ± 0.992         |
| S1 Option A | 106.493 ± 3.058          | 40.430 ± 1.206         | 20.150 ± 1.350             | 61.640 ± 0.886         |
| S2 Option B | 103.335 ± 2.240          | 43.673 ± 1.179         | 10.020 ± 0.509             | 63.632 ± 0.815         |
| S3 Option C | 128.030 ± 2.993          | 32.677 ± 1.076         | 29.561 ± 3.265             | 71.517 ± 1.018         |
| S4 Option D | 118.735 ± 2.913          | 32.559 ± 1.330         | 43.537 ± 8.549             | 72.805 ± 0.980         |
| S5 Option E | 117.401 ± 2.210          | 38.595 ± 1.006         | 13.593 ± 0.621             | 65.049 ± 0.855         |
