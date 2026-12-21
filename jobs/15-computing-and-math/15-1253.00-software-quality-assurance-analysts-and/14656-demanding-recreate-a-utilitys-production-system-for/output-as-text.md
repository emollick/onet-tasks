# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## aec-storm-lab.zip

[Open the file](output/aec-storm-lab.zip) · ZIP archive, 136 KB

```
aec-storm-lab/palo-up.sh  (609 bytes)
aec-storm-lab/palo-down.sh  (313 bytes)
aec-storm-lab/palo-play.sh  (2,569 bytes)
aec-storm-lab/storm/forecast-june.csv  (13,912 bytes)
aec-storm-lab/storm/storm.json  (2,833 bytes)
aec-storm-lab/storm/forecast-july.csv  (13,280 bytes)
aec-storm-lab/storm/web_minute.csv  (5,830 bytes)
aec-storm-lab/storm/june.csv  (60,201 bytes)
aec-storm-lab/storm/gateway.json  (673 bytes)
aec-storm-lab/storm/forecast-june-flat.csv  (13,675 bytes)
aec-storm-lab/storm/june-flat.csv  (60,045 bytes)
aec-storm-lab/storm/build_storm.py  (7,063 bytes)
aec-storm-lab/storm/july.csv  (59,584 bytes)
aec-storm-lab/compose.mesquite.yml  (5,732 bytes)
aec-storm-lab/results/README.txt  (35 bytes)
aec-storm-lab/db/03_topup.sql  (731 bytes)
aec-storm-lab/db/02_seed.sql  (14,631 bytes)
aec-storm-lab/db/01_schema.sql  (7,152 bytes)
aec-storm-lab/db/00_roles.sql  (1,124 bytes)
aec-storm-lab/config/nginx/nginx.conf  (2,706 bytes)
aec-storm-lab/config/postgres/seed.conf  (232 bytes)
aec-storm-lab/config/postgres/db01.july.conf  (234 bytes)
aec-storm-lab/config/postgres/pg_hba.conf  (223 bytes)
aec-storm-lab/config/postgres/db01.june.conf  (449 bytes)
aec-storm-lab/config/postgres/common.conf  (1,577 bytes)
aec-storm-lab/config/postgres/db02.conf  (341 bytes)
aec-storm-lab/config/app/application.yml  (1,453 bytes)
aec-storm-lab/config/ingest/ingest.yml  (751 bytes)
aec-storm-lab/config/rabbitmq/rabbitmq.conf  (436 bytes)
aec-storm-lab/config/rabbitmq/definitions.json  (1,166 bytes)
aec-storm-lab/mesquite-down.sh  (1,007 bytes)
aec-storm-lab/README.md  (9,564 bytes)
aec-storm-lab/tools/stub.py  (4,474 bytes)
aec-storm-lab/tools/load.js  (5,796 bytes)
aec-storm-lab/tools/compare.py  (8,711 bytes)
aec-storm-lab/tools/agent.py  (15,432 bytes)
aec-storm-lab/tools/publisher.py  (4,003 bytes)
aec-storm-lab/tools/settings_diff.sql  (2,351 bytes)
aec-storm-lab/tools/board.sql  (418 bytes)
aec-storm-lab/tools/one_message.pgbench  (585 bytes)
aec-storm-lab/tools/members.py  (798 bytes)
aec-storm-lab/tools/check.sh  (6,196 bytes)
aec-storm-lab/reference/web_requests_2025-07-15_utc_1min.csv  (79,592 bytes)
aec-storm-lab/reference/host_metrics_2025-07-14_1min.csv  (11,211 bytes)
aec-storm-lab/reference/ami_queue_2025-07-14_10s.csv  (46,147 bytes)
aec-storm-lab/reference/db01_pg_settings_2026-03-03.csv  (24,363 bytes)
aec-storm-lab/shim/slowsync.c  (1,733 bytes)
aec-storm-lab/shim/slowsync.so  (16,016 bytes)
aec-storm-lab/compose.palo.yml  (1,293 bytes)
aec-storm-lab/lab.env  (1,562 bytes)
aec-storm-lab/mesquite-up.sh  (7,031 bytes)
```

## Aravaipa\_storm\_copy\_explained.docx

[Open the file](output/Aravaipa_storm_copy_explained.docx) · Word document, 145 KB

For Guadalupe Scott and Raymond Ray, Aravaipa Electric Cooperative. Pantano Grid Systems, March 2026.

The copy is packed and goes to Tyler for March 30. It plays July 14 as it happened, then the same storm with every smart meter in. It has not run on his machines yet, so **nothing below is a test result**.

One thing should not wait for the test. **“July plus two thirds” is too kind to June.** You will have two thirds more smart meters overall, but the storm hit Winkelman, Dudleyville, Redington, Cascabel and Klondyke, which had very few. With those filled in, 18,431 smart meters lose power instead of 8,583, which is 2.15 times as many, and the first big wave comes four minutes sooner. On paper the dispatch board falls up to **9.6 minutes behind, and stays behind from 5:41 to past 6:04**. In July it was 3.4 minutes at worst. So the main June storm is built substation by substation. The flat two-thirds version is in the package too (7.6 minutes on paper).

(picture)

Why the board falls behind: LineWatch saves each meter reading at San Manuel **and** at Oracle before it counts as done, and it handles four at a time. Each one takes about 35 thousandths of a second, and 24 of those are the trip to Oracle and back. That caps it at 115 readings a second however fast the servers are. July sent up to 446 a second; June would send up to 655. That simple sum, fed with July’s arrivals, gives a peak of 23,687 waiting at 5:47. Your graphs say 23,633 at 5:47. The test is there to find out whether anything else gives way first.

#### How the copy compares with yours

The same pieces, connected the same way, with the same versions and settings: web server, two LineWatch nodes, the meter queue and its reader, the main database, and the standby at Oracle. Where it had to differ:

| **Yours**                                                       | **The copy**                                                                                                                  | **Why, and does it matter**                                                                                                                                                                                        |
|-----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Six servers (46 virtual CPUs, 188 GB)                           | Part of one machine (16 CPUs, 76 GB)                                                                                          | It is what the lab has. Its processors do 1.87 times the work of yours, so db01 gets 6.4 CPUs for its 12. The LineWatch nodes get less than their share, but they never passed 19 % in July.                       |
| Oracle is 23.6 ms away; disks take about 5 ms to confirm a save | Both slowed on purpose to the same times                                                                                      | This is what limits you, so it has to be right. The lab’s own disks are 100 times quicker and would have hidden the problem.                                                                                       |
| 211 GB of data                                                  | 23 to 29 GB                                                                                                                   | Three years of usage readings are cut to 44 days. A storm only touches the last 35.                                                                                                                                |
| Real members                                                    | 41,180 made-up ones                                                                                                           | Same substations, feeder counts and smart meters per substation. Nobody’s name, number or meter is real.                                                                                                           |
| The live-status table fills 1.4 GB for 41,180 rows              | Padded to the same size                                                                                                       | The board reads all of it every time. A tidy copy would look better than yours does. The reading costs our processors less, so we add extra board queries until db01 is as busy as it was on a quiet July evening. |
| Text company, mail, our status page, the meter vendor’s box     | Pretend ones on the second machine                                                                                            | No text can reach anybody. The pretend text company turns away anything over 25 a second, as yours did in July.                                                                                                    |
| Settings as they were, or will be                               | July copy: before Raymond’s January tuning, LineWatch 6.3.2. June copy: after it, LineWatch 6.4.0 (release candidate for now) | db01 is still running on 8 GB of its database memory setting, not 16. The January change needs a restart, and the April 18 reboot is the first one. The June copy has 16.                                          |

#### How we will know it behaves like the real one

Raymond, this is for you. There are two gates, and the limits were set before anything was run.

**First, the parts.** Before any storm the copy checks itself against what you sent: all 352 server settings, the per-role settings, that commits really wait for the standby, the round trip, disk confirmations a second on both databases, and how much the board query reads. Every unexplained difference is listed.

**Then, July 14.** We play the storm you already lived through and hold it against your own graphs:

| **What**                                | **July 14**                      | **The copy must be within** |
|-----------------------------------------|----------------------------------|-----------------------------|
| Readings saved per second while behind  | 115                              | 5 %                         |
| Most readings waiting, and when         | 23,633 at 5:47 pm                | 10 %, 1 minute              |
| Backlog gone                            | 5:52 pm                          | 1 minute                    |
| Furthest the board was behind           | 3.4 minutes (Janice said 3 to 4) | 0.4 minute                  |
| db01 processor in the storm             | 27 %                             | 5 points                    |
| Texts offered per second, share refused | 22, 2 %                          | 3, 1.5 points               |

One dial is allowed: the line to Oracle may be trimmed by up to 2.5 ms so that the rate lands on 115, since the ping is from March and the storm from July. Size and timing of the backlog then have to come out right on their own.

We have rehearsed the meter part of July on a small test machine, with stand-ins for LineWatch and the queue: 23,562 waiting at 5:47, gone at 5:52. That shows the package works and the sum holds. It does not yet show that LineWatch itself behaves.

If July does not come out, you get no June number until we have found out why. The July storm should be played twice, so you also see how much two runs differ.

#### What the results will and will not tell you

**They will tell you**

- how far behind the board gets in a June like July, for how long, and whether the queue, the database or the LineWatch nodes give out first;

- whether LineWatch 6.4 and the new memory setting make it better or worse;

- what a change would buy. On paper, a 5 ms line to Oracle would lift 115 readings a second to about 250. We can try that and others on the same storm.

**They will not tell you**

- how many seconds the board page takes to load at your place. The lab’s processors are faster, so we report it as “so many times slower than when quiet”;

- how your radio network copes when 18,000 meters call in at once. We assume every message gets through, as many per meter as in July. If it chokes, the wave is lower and longer;

- anything about your storage or the carrier line having a bad day, or about how long the April 18 upgrade takes on 211 GB;

- what people do. Members, calls and trucks are July’s. A different storm is a different storm.

#### Things we noticed on the way

- **The nightly usage job runs at 6 pm.** db01’s clock is UTC and the job is set for 01:00, which is 6 pm in Arizona. On July 14 it ran from 6:00 to 6:10, after the backlog had cleared. In June the backlog would still be there.

- **If the line to Oracle drops, db01 stops saving anything** until it is back, because it waits for the only standby there is. That follows from the audit fix of last June. It is worth deciding now what you would do on a storm night.

- **Keith’s config file had live passwords in it**, and the key to your text company account. None are in the package. Please have them changed, since they have been through e-mail.

- LineWatch is set to send 40 texts a second, but the text company refuses anything over 25.

#### What we need from you by March 27

- **Raymond:** the plan for the dispatch board query on db01: EXPLAIN (ANALYZE, BUFFERS), run as lw_app. Your counters say it reads the whole table. Left alone, our copy takes a shortcut through the index, so we steer it. We would like to see why yours does not.

- **Raymond:** will db01 still wait for Oracle in June, and is Keith’s carrier ticket likely to shorten the line before then? Either one changes the answer more than anything else here. We assume no change.

- **Guadalupe:** we use the plan for June 30, every meter in. Cascabel starts in April and Klondyke goes last, so a storm in early June would be milder. Tell us if you would rather see an earlier date.
