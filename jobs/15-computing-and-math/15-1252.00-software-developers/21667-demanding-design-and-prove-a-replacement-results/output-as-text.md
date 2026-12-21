# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## design\_note.docx

[Open the file](output/design_note.docx) · Word document, 144 KB

Design note for the Change Advisory Board, Tuesday, May 19, 2026. From Integration Engineering.

**Recommendation.** Install the new dispatcher on Saturday, May 30. On Monday, June 1, move only Bastrop Pines to the Hill Country Health Exchange (HCHE). Move Slaughter Lane and San Marcos on Monday, June 15, when HCHE can give us more connections. Do not go to 32 workers. On the May 11 traffic it leaves 25% of STAT results late, and 71% with the June load. With the new dispatcher it is 1.4% in both cases.

| **Who**           | **Decision needed**                                                                                                                                                                                                                                                                                                         | **By**                                     |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| Teresa Murray     | Approve the installation on May 30, 06:00 to 12:00, **on condition** that a rehearsal on the test server passes first. The new dispatcher has never run on our production type of database, because there was none to test on. Victoria Diaz reports the rehearsal result to you.                                           | Tue May 19. Rehearsal passed by Thu May 28 |
| Patricia Alvarado | Keep Slaughter Lane and San Marcos on their direct connections until June 15. Slaughter Lane's agreement runs to June 30, so it needs no renewal. San Marcos pays month to month (\$410), and its training moves from the week of June 1. Bastrop cannot wait: its old contract ends May 31 and it has no other connection. | Fri May 22                                 |

**One thing does not wait for the board.** HCHE needs 15 business days to add connections, and Memorial Day does not count. A request received by 14:00 on Monday, May 18, is ready on June 9. The last day that still makes June 15 is Thursday, May 21. No request can be ready by June 1. We should ask for three connections and open two.

**If all three groups move on June 1 anyway,** critical and STAT results stay on time, but 38 to 41% of routine results through HCHE miss the 60-minute standard on a Monday like these two, with waits up to 112 minutes. That hits the 41 practices already on HCHE as well, and lasts until the new connections open. Our interface standard, RI-114, requires Client Services to be told of this before the change.

#### Why Mondays back up

HCHE takes one result at a time and needs about 6.5 seconds for each, or 555 an hour. Between 08:00 and 09:00 on May 4 we had 796 for it. Today's dispatcher has 16 workers who each take the oldest result, whoever it is for. Once HCHE falls behind, the workers end up standing in line for HCHE (98% of their time from 08:00 to 10:00 on both Mondays), and the other 63 clients wait too, critical results included. The dashboard looked normal because it starts its clock when a worker picks a result up, not when the lab releases it.

More workers do not help, because HCHE is no faster with 32 people in line than with 16. George's test was sound, but it used 64 equally quick clients with equal shares of the traffic. In real traffic 4 results in 10 go to one slow client. With the June load, our paper model needs about 1,000 workers before the other clients stop waiting, and even then only a third of HCHE's own STAT results are on time.

(picture)

May 11, the 63 clients other than HCHE: typical (median) time from release to arrival.

#### How the new one works

- **Every client has its own lane.** A slow or broken client delays only itself.

- **Critical goes first, then STAT, then routine.** Results for one patient order always go in the order they were released, so a preliminary can no longer land on top of a final.

- **Nothing is filed twice.** 33 clients recognize a repeated message, so we can safely send again. For the other 31, a result that got no reply goes to the Interface Desk, who ask the client before resending.

- **"Refused" no longer counts as delivered.** It goes to the desk's error queue, where someone can fix it.

- **When a client's line is down, results wait** and go when it returns. Those about to run late appear on the desk's screen so they can be phoned or faxed.

#### What we predicted and what we measured

We worked out both tables on paper first and locked the figures. Then we replayed both Mondays through the real programs on a simulated clock, against stand-in clients that answer as slowly as the logs show. The replay of today's setup matches what happened. STAT on time was 85.1% against 85.2% in the May 4 log, and 71.6% in both on May 11.

**Table 1. Percent of results inside the standard, all clients. Each cell is predicted / measured.**

| **Traffic**   | **Setup**      | **Critical, 10 min** | **STAT, 15 min** | **Routine, 60 min** | **Longest critical or STAT wait, min** | **Longest routine wait, min** | **Clients missing a standard** |
|---------------|----------------|----------------------|------------------|---------------------|----------------------------------------|-------------------------------|--------------------------------|
| May 4         | 16 workers     | 73.8 / 73.8          | 84.8 / 85.1      | 99.8 / 99.8         | 32 / 32                                | 33 / 33                       | 30 of 64                       |
|               | 32 workers     | 75.0 / 75.0          | 86.2 / 86.8      | 99.8 / 99.8         | 32 / 32                                | 33 / 34                       | 28 of 64                       |
|               | **New design** | 98.8 / 98.8          | 100 / 100        | 99.9 / 99.8         | 1 / 1                                  | 35 / 34                       | 2 of 64                        |
| May 11        | 16 workers     | 69.9 / 69.9          | 71.6 / 71.6      | 99.8 / 99.8         | 58 / 59                                | 58 / 59                       | 46 of 62                       |
|               | 32 workers     | 70.9 / 70.9          | 75.1 / 75.2      | 99.8 / 99.8         | 47 / 48                                | 47 / 48                       | 45 of 62                       |
|               | **New design** | 99.0 / 98.1          | 99.2 / 98.6      | 99.9 / 99.8         | 42 / 9                                 | 40 / 40                       | 3 of 62                        |
| May 4 + June  | 16 workers     | 33.7 / 33.7          | 40.8 / 40.7      | 63.3 / 63.1         | 107 / 107                              | 107 / 108                     | 62 of 62                       |
|               | 32 workers     | 34.9 / 34.9          | 40.8 / 40.3      | 63.5 / 63.4         | 107 / 108                              | 107 / 108                     | 62 of 62                       |
|               | **New design** | 98.9 / 98.9          | 100 / 100        | 77.9 / 77.8         | 1 / 1                                  | 112 / 112                     | 3 of 62                        |
| May 11 + June | 16 workers     | 29.7 / 29.7          | 28.8 / 28.8      | 63.4 / 64.1         | 106 / 106                              | 107 / 106                     | 60 of 60                       |
|               | 32 workers     | 30.6 / 31.6          | 29.5 / 29.4      | 63.7 / 64.2         | 106 / 106                              | 107 / 106                     | 60 of 60                       |
|               | **New design** | 99.1 / 98.2          | 99.1 / 98.6      | 79.6 / 79.6         | 42 / 9                                 | 112 / 111                     | 4 of 60                        |

The standard is 100% for critical and 95% for STAT and routine (yellow: less than 5 points short). June rows put all three groups on HCHE's one connection. With the new design, the critical results still missed are one each day that the client's own system refused (logged today as delivered), and one on May 11 at Onion Creek, whose line was down for 42 minutes. Apart from HCHE in the June rows, the only clients still missing a standard are Onion Creek and three that refuse results: Kyle Crossing, Bee Cave and Pecan Springs.

**Table 2. Routine results through HCHE, new dispatcher, May 4 / May 11 traffic.** Critical and STAT stay at 100%.

| **Case**                                  | **Predicted, % on time** | **Measured, % on time** | **Predicted longest wait, min** | **Measured longest wait, min** |
|-------------------------------------------|--------------------------|-------------------------|---------------------------------|--------------------------------|
| **Bastrop only, one connection (June 1)** | 100 / 100                | 100 / 100               | 54 / 48                         | 53 / 48                        |
| Bastrop + San Marcos, one connection      | 81.1 / 82.9              | 81.1 / 83.8             | 87 / 77                         | 87 / 76                        |
| Bastrop + Slaughter Lane, one connection  | 85.2 / 81.2              | 85.9 / 81.8             | 71 / 82                         | 70 / 82                        |
| All three, one connection                 | 59.2 / 61.7              | 59.1 / 61.9             | 112 / 112                       | 112 / 111                      |
| **All three, two connections (June 15)**  | 100 / 100                | 100 / 100               | 13 / 8                          | 13 / 8                         |
| All three, three connections              | 100 / 100                | 100 / 100               | 9 / 6                           | 9 / 6                          |
| All three, four connections               | 100 / 100                | 100 / 100               | 17 / 11                         | 17 / 11                        |

#### Where prediction and measurement disagreed

They mostly agreed: 98% of the 1,764 lines in results.csv are within one percentage point. Part of the reason is that both use the same logs and the same assumptions about June, so agreement does not prove those assumptions. The real differences were these.

- **Onion Creek, May 11: worse than predicted.** On paper its results wait for the line and then go, with 92.5% of STAT on time and waits up to 42 minutes. We measured 84.9%. The real program hands STAT and critical results that are about to run late to the Interface Desk, and we count those as not delivered.

- **Clients that refuse results: worse than predicted.** On paper only the refused result is lost. In the program, later results for the same order also wait behind it, because RI-114 requires them in order. Routine at Pecan Springs on May 11 went from 95.1% predicted to 91.5% measured, just below standard.

- **32 workers: harm we had not predicted.** The number of charts left showing an older result doubled, from 16 to 33 on May 4 and from 20 to 39 on May 11. The new dispatcher left none.

- **Simulated clock against real network connections: no difference that matters.** For the worst hours of May 11, all three setups, percent on time agreed within 0.3 points. HCHE waits were about 1% longer, half a minute on June 1.

#### What we assumed about June

- **Bastrop makes about 840 messages from its 560 orders,** because an order gets about 1.5 results (preliminary, final, corrections). We copied 560 orders from the clinics already on HCHE, with no STAT work.

- **Slaughter Lane and San Marcos keep the traffic they had on each of the two days.** It is in our logs and close to the plan: 643 and 568 orders for Slaughter Lane (plan 610), 502 and 467 for San Marcos (plan 485).

- **HCHE stays as quick as now** with one connection, and slows down with more, as in its own test of April 22.

#### What could go wrong

| **Risk**                                                                                                                  | **What we do about it**                                                                                                                                                                                                                                                          |
|---------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The production database behaves differently from the one we tested on.                                                    | The rehearsal. If it fails, we do not install on May 30, and Bastrop starts on today's dispatcher with only 63 to 72% of all STAT on time on a Monday.                                                                                                                           |
| June 1 is tight. Bastrop alone keeps routine results inside the hour, but not by much.                                    | If HCHE is 5% slower, 97.9 to 99.7% are still on time. At 10% slower it falls to 85.8 to 87.5%, below standard. 900 Bastrop orders instead of 560 gives 93.5%. Critical and STAT are unaffected. The log warns when routine waits pass 45 minutes; then we tell Client Services. |
| HCHE cannot place Bastrop's results. On May 11 its directory still lacked two providers.                                  | Ask HCHE to confirm the directory and the routing for Bastrop by May 28. A refused result goes to our desk's error queue the same minute.                                                                                                                                        |
| HCHE tested extra connections in the evening. A Monday morning may be slower.                                             | Two connections have room: with replies 20% slower than HCHE measured, the longest wait is 23 minutes. The third is held in reserve. Four is slower than two in HCHE's own test.                                                                                                 |
| More work for the Interface Desk: 26 and 37 results on these Mondays, against 8 and 21 now, with 20 more hidden each day. | Brief the desk before May 30. Nobody works the queue at night or on Sunday, so a final result can wait there behind a refused preliminary, as RI-114 is written. Ingrid Willis (Quality) should confirm that is what we want. Critical results are still phoned.                 |

#### How we back out

Stop the new dispatcher, start the old one. It takes minutes, and no database change has to be undone. We have tested this on the small database and will time it in the rehearsal. We back out if results are filed twice or out of order, if STAT results pass 15 minutes at clients whose line is up, or if the dispatcher keeps restarting. Once Bastrop is live, going back means the Monday figures above, so the real decision point is the weekend of May 30 and 31.

#### What we do on May 30 and June 1

- **Until May 30.** Nothing changes, so busy mornings will still back up. Client Services should warn clients with STAT work.

- **Saturday, May 30, 06:00 to 12:00.** Install. Check that results reach each client. Go or no-go at 11:00.

- **Monday, June 1.** Bastrop goes live on HCHE. The other two do not move. We watch from 05:00 to 13:00.

- **Week of June 8.** Open the second HCHE connection. **Monday, June 15.** Move Slaughter Lane and San Marcos. June 22 is the reserve date.

#### To act on now, whatever the board decides

On these two Mondays clients refused 40 results that our log calls delivered, including two critical finals (26124-06320 at Kyle Crossing, 26131-07647 at Pecan Springs). Another 32 HCHE charts received an older result after a newer one, most often a preliminary after the final. Someone should check each one. The list is results_to_check.csv in the package. Other days will have more.

## resultpump4.zip

[Open the file](output/resultpump4.zip) · ZIP archive, 159 KB

```
resultpump4/resultpump4.py  (38,404 bytes)
resultpump4/README.md  (9,589 bytes)
resultpump4/policy.csv  (3,018 bytes)
resultpump4/resultpump4.ini  (1,291 bytes)
resultpump4/sql/pump4_sqlserver.sql  (1,170 bytes)
resultpump4/tests/test_resultpump4.py  (14,560 bytes)
resultpump4/results/log_check.csv  (18,219 bytes)
resultpump4/results/scenarios.csv  (283,945 bytes)
resultpump4/results/results.csv  (108,320 bytes)
resultpump4/results/prediction_summary.csv  (10,762 bytes)
resultpump4/results/predictions.csv  (106,117 bytes)
resultpump4/results/tcp_32.json  (1,567 bytes)
resultpump4/results/workers_on_paper.csv  (1,576 bytes)
resultpump4/results/predictions_extra.csv  (147,314 bytes)
resultpump4/results/prediction_check.csv  (296,707 bytes)
resultpump4/results/run_summary.csv  (6,679 bytes)
resultpump4/results/PREDICTIONS.sha256  (170 bytes)
resultpump4/results/results_to_check.csv  (16,377 bytes)
resultpump4/results/tcp_16.json  (1,565 bytes)
resultpump4/results/tcp_new.json  (1,519 bytes)
resultpump4/replay/model.py  (6,474 bytes)
resultpump4/replay/vclock.py  (9,644 bytes)
resultpump4/replay/replay.py  (7,830 bytes)
resultpump4/replay/report.py  (9,002 bytes)
resultpump4/replay/calibrate.py  (1,301 bytes)
resultpump4/replay/traffic.py  (8,304 bytes)
resultpump4/replay/resultpump.py  (10,830 bytes)
resultpump4/replay/clients.py  (3,029 bytes)
resultpump4/replay/workers.py  (1,437 bytes)
resultpump4/replay/tcpclients.py  (2,928 bytes)
resultpump4/replay/tcp_check.py  (5,858 bytes)
resultpump4/replay/run_all.py  (2,512 bytes)
resultpump4/replay/measure.py  (2,610 bytes)
resultpump4/replay/resultpump.ini  (331 bytes)
```

## results.csv

[Open the file](output/results.csv) · CSV table, 106 KB

| day | load | setup | endpoint | priority | messages | pct\_inside\_standard | p95\_s | longest\_wait\_s | not\_accepted | meets\_standard |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-05-04 | today | 16 workers | EP-001 | C | 1 | 100.0 | 1.1 | 1.1 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-001 | S | 9 | 100.0 | 2.1 | 2.1 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-001 | R | 62 | 100.0 | 1128.3 | 1489.9 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-002 | C | 1 | 100.0 | 1.1 | 1.1 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-002 | S | 3 | 66.67 | 1749.3 | 1749.3 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-002 | R | 43 | 100.0 | 1102.1 | 1749.3 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-003 | C | 1 | 100.0 | 1.4 | 1.4 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-003 | S | 28 | 100.0 | 159.3 | 324.3 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-003 | R | 281 | 100.0 | 1239.1 | 1846.8 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-004 | S | 3 | 100.0 | 424.1 | 424.1 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-004 | R | 125 | 100.0 | 1195.9 | 1338.2 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-005 | C | 2 | 100.0 | 49.6 | 49.6 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-005 | S | 1 | 100.0 | 56.1 | 56.1 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-005 | R | 102 | 100.0 | 843.2 | 1838.0 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-006 | C | 1 | 100.0 | 0.7 | 0.7 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-006 | S | 6 | 83.33 | 1076.6 | 1076.6 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-006 | R | 125 | 100.0 | 117.3 | 1353.7 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-007 | S | 5 | 100.0 | 38.2 | 38.2 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-007 | R | 53 | 100.0 | 1270.7 | 1543.5 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-008 | C | 2 | 100.0 | 1.3 | 1.3 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-008 | S | 2 | 0.0 | 1821.6 | 1821.6 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-008 | R | 45 | 100.0 | 193.9 | 366.7 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-009 | C | 1 | 0.0 |   |   | 1 | N |
| 2026-05-04 | today | 16 workers | EP-009 | S | 12 | 100.0 | 2.6 | 2.6 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-009 | R | 113 | 95.58 | 328.0 | 868.4 | 5 | Y |
| 2026-05-04 | today | 16 workers | EP-010 | C | 1 | 100.0 | 0.9 | 0.9 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-010 | S | 11 | 81.82 | 1292.5 | 1292.5 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-010 | R | 144 | 100.0 | 1191.0 | 1769.6 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-011 | S | 2 | 50.0 | 996.1 | 996.1 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-011 | R | 27 | 100.0 | 135.0 | 997.6 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-012 | C | 32 | 78.12 | 1299.1 | 1392.3 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-012 | S | 324 | 81.17 | 1493.8 | 1915.1 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-012 | R | 5345 | 100.0 | 1438.4 | 1982.4 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-013 | S | 2 | 100.0 | 107.6 | 107.6 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-013 | R | 69 | 100.0 | 1301.8 | 1488.8 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-014 | C | 1 | 100.0 | 50.2 | 50.2 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-014 | S | 4 | 100.0 | 0.8 | 0.8 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-014 | R | 77 | 100.0 | 845.0 | 1659.4 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-015 | C | 1 | 100.0 | 36.0 | 36.0 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-015 | S | 14 | 100.0 | 553.3 | 553.3 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-015 | R | 221 | 100.0 | 1326.9 | 1790.3 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-016 | S | 10 | 100.0 | 224.3 | 224.3 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-016 | R | 68 | 100.0 | 169.0 | 278.3 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-017 | C | 1 | 0.0 | 1220.1 | 1220.1 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-017 | S | 3 | 100.0 | 18.9 | 18.9 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-017 | R | 42 | 100.0 | 1228.7 | 1334.2 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-018 | S | 2 | 100.0 | 1.2 | 1.2 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-018 | R | 96 | 100.0 | 1347.9 | 1422.7 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-019 | R | 16 | 100.0 | 1583.7 | 1583.7 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-020 | S | 7 | 71.43 | 1576.0 | 1576.0 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-020 | R | 148 | 100.0 | 1573.6 | 1870.3 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-021 | R | 25 | 100.0 | 1238.0 | 1372.2 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-022 | C | 8 | 62.5 | 1435.6 | 1435.6 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-022 | S | 65 | 81.54 | 1287.1 | 1469.6 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-022 | R | 883 | 100.0 | 1325.5 | 1794.7 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-023 | C | 3 | 66.67 | 1075.3 | 1075.3 | 0 | N |
| 2026-05-04 | today | 16 workers | EP-023 | S | 7 | 100.0 | 1.1 | 1.1 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-023 | R | 164 | 100.0 | 525.8 | 1075.9 | 0 | Y |
| 2026-05-04 | today | 16 workers | EP-024 | S | 1 | 100.0 | 0.5 | 0.5 | 0 | Y |

… (1,705 more rows in the original file)
