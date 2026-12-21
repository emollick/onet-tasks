# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BC-27\_backup\_site\_runbook\_extract.pdf

[Open the file](inputs/BC-27_backup_site_runbook_extract.pdf) · PDF, 3 KB

```
BC-27 extract, outage message path, rev 3, 2 March 2026
Page 1
BC-27 Backup site runbook (extract)
Owner: Oscar McDonald, Business Continuity. Revision 3, 2 March 2026. Sections 4 and 5 only.
4. Moving the outage message path to Appleton
Use this when the application nodes in Milwaukee are down or have to be vacated and the database
host is still running. If the database is lost as well, use section 6 instead.
Step
Action
Who
Time
4.1
Stop the workers on mkeoms-app1 to app4, or confirm they are
down
Duty engineer
5 min
4.2
Set the topic to serve from the Appleton copy
Duty engineer
5 min
4.3
Start workers on appoms-app1 to app4, with the production
settings
Duty engineer
5 min
4.4
Check that messages are posting to mkeoms-db1
Duty DBA
5 min
4.5
Tell Storm Response the move is complete
Shift lead
The database stays on mkeoms-db1 in Milwaukee. The head end stays in Milwaukee. The topic is
copied to Appleton all the time and the workers there read ahead from the local copy, so reading
messages does not cross the link.
5. Link between the sites
Item
Value
Circuits
Two, on separate routes, 10 Gb each
Distance
About 170 km by fiber on the longer route
Round trip, application node in Appleton to mkeoms-db1
4.0 ms, measured 24 February 2026, either
circuit
Round trip, application node in Milwaukee to mkeoms-db1
0.2 ms
Highest use in the last year
4%
Packet loss
None measured
The path was last moved for a test on Sunday 1 March 2026, 03:00 to 05:00. 41 messages were
posted during the test. No faults.
```

## OPS-SD-114\_outage\_message\_path.docx

[Open the file](inputs/OPS-SD-114_outage_message_path.docx) · Word document, 39 KB

Document OPS-SD-114, revision 7. Owner: Operations Systems Engineering. Describes how meter messages get from the meter to the outage management system (OMS), and the settings that control the path.

#### 1. Path

Meters send three kinds of message that matter here: a last gasp when power is lost, a power-up when it returns, and a momentary when the supply blinks. Not every meter gets a message out, and fewer do for some kinds than for others. Messages cross the radio mesh to the head end in Milwaukee. The head end passes them to a message topic. Workers on the application nodes read the topic and post each message to the OMS database. The outage map, the crew screens and the outage grouping engine all read from that database.

Customer calls and web reports come in through a different system. Routine readings use another topic. Neither touches this path.

#### 2. Head end

- All messages go into one outbound queue, first in, first out. The head end sends from the front of it at no more than the forward rate.

- A timer starts when a message is sent. When the posting transaction for the message commits, the head end is told and the timer is cancelled.

- If the timer reaches the acknowledgement timeout, the head end puts another copy at the back of the outbound queue and sends it in turn. It does this up to three times for a message (four sends in all). The copies already sent stay where they are.

- A copy waiting in the outbound queue is sent even if the message has been acknowledged in the meantime.

- The timeout is also the only way a message comes back if it is lost on the way, or if a node dies holding it.

#### 3. Topic, partitions and workers

- The topic is divided into partitions. The partition for a message is CRC-32 of its key, taken as an unsigned number, modulo the number of partitions. Partitions are numbered from 0.

- The key is now the substation number as text, four digits. Example: substation 0746 has CRC-32 2228990662, so it falls in partition 22 of 24.

- The number of partitions is always set equal to the number of workers with all four nodes running. Workers are spread evenly over the nodes.

- A worker handles one message at a time, from reading it to the commit. Partition p is read by worker p modulo the number of workers running. If nodes are out, some workers have two partitions and take messages from both in the order they were sent.

- A worker first looks the message up by its ID. If it has been posted already it is marked a duplicate and dropped. Otherwise it is posted.

#### 4. Order of messages

The outage grouping engine keeps a running state for each feeder. Messages for the same feeder must be posted in the order they were sent, or outages are split or closed early. The key can therefore be the substation or the feeder. It cannot be the transformer or the meter until the engine is rewritten, which is planned for 2028.

#### 5. Settings

| **Setting**                   | **Now**     | **Can be set to**    | **Notes**                                             |
|-------------------------------|-------------|----------------------|-------------------------------------------------------|
| Workers per node (four nodes) | 6           | 6, 9 or 12           | Partitions follow: 24, 36 or 48                       |
| Topic key                     | Substation  | Substation or feeder | Feeder key is written as in feeders.csv, e.g. 0746-03 |
| Acknowledgement timeout       | 120 s       | 60 to 900 s          |                                                       |
| Forward rate, head end        | 90 a second | 30 to 200 a second   | 200 is the licensed limit                             |
| Redeliveries                  | 3           | Fixed                | Vendor setting                                        |

The settings are read at start-up. Changing any of them means emptying the topic and restarting the path, about 20 minutes. It is done in a planned window and not during a storm.

#### 6. Nodes and sites

Four application nodes run in the Milwaukee data center, all of the same model. If a node stops, its workers are gone until it is repaired and the partitions are shared out again over the workers left. The path can be moved to four nodes of the same model in Appleton with the same settings. The database does not move with it. See the business continuity runbook, BC-27.

#### 7. Revisions

| **Rev** | **Date**   | **Change**                                           |
|---------|------------|------------------------------------------------------|
| 5       | 2025-06-10 | Forward rate updated                                 |
| 6       | 2026-03-20 | Workers and partitions updated after CHG-20260314-07 |
| 7       | 2026-07-24 | Order of messages section added                      |

## RE\_outage\_messages\_how\_many\_workers.eml

[Open the file](inputs/RE_outage_messages_how_many_workers.eml) · email, 2 KB

```
From: Raul Dominguez <raul.dominguez@badgershore-eg.com>
To: Winona Carr <winona.carr@badgershore-eg.com>
Cc: Sean Burns <sean.burns@badgershore-eg.com>, Minh Long <minh.long@badgershore-eg.com>, Ingrid Vasquez <ingrid.vasquez@badgershore-eg.com>
Date: Thu, 06 Aug 2026 15:47:10 -0500
Subject: RE: Outage messages - how many workers

Winona,

I still want 12 workers a node. Last July one partition was more than 13
minutes behind while I watched it, and there were not enough workers to
clear it. We went from 16 to 24 in March and I would go to 48 before the
season gets worse.

If it's one or the other I could live with Sean's idea, but I would like
to see it run through something first.

Raul Dominguez
Head End and Metering Systems

-----Original Message-----
From: Sean Burns
Sent: Thursday, August 6, 2026 2:18 PM
To: Raul Dominguez; Winona Carr
Cc: Minh Long; Ingrid Vasquez
Subject: RE: Outage messages - how many workers

I would leave the workers alone. In the May test the application did about
180 a second at 24 workers and got slower after that. At 48 it was down by
a quarter. The head end only sends 90 a second, so that is where
the limit is. Raul can take it to 150 tomorrow and use what we have.

Sean

-----Original Message-----
From: Minh Long
Sent: Thursday, August 6, 2026 11:02 AM
To: Raul Dominguez; Winona Carr; Sean Burns
Cc: Ingrid Vasquez
Subject: RE: Outage messages - how many workers

The database has the CPU for either. It has never passed 45% on this work.
Test and production are the same model of server.

Minh

-----Original Message-----
From: Ingrid Vasquez
Sent: Thursday, August 6, 2026 9:30 AM
To: Winona Carr
Cc: Raul Dominguez
Subject: Outage messages - how many workers

Winona, what will be different this year? On July 29 last year the map
still showed part of the 0746 area on close to ten minutes after the
substation went, and still out more than ten minutes after it was back.
I had a crew chief telling me it was dark while I was looking at a green
screen.

Ingrid
```

## change\_records.csv

[Open the file](inputs/change_records.csv) · CSV table, 1 KB

| change | installed | system | summary | requested\_by | result |
|---|---|---|---|---|---|
| CHG-20250211-03 | 2025-02-11 | Head end | Firmware 5.2 on collectors, west district | R. Dominguez | Complete |
| CHG-20250408-11 | 2025-04-08 | OMS database | Quarterly patch | M. Long | Complete |
| CHG-20250603-02 | 2025-06-03 | Head end | Forward rate from 60 to 90 a second | R. Dominguez | Complete |
| CHG-20250819-05 | 2025-08-19 | Outage map | New tile server | S. Burns | Complete |
| CHG-20251007-01 | 2025-10-07 | OMS database | Quarterly patch | M. Long | Complete |
| CHG-20251118-09 | 2025-11-18 | Message topic | Retention from 24 to 72 hours | R. Dominguez | Complete |
| CHG-20260120-04 | 2026-01-20 | OMS database | Quarterly patch, no change to posting objects | M. Long | Complete |
| CHG-20260214-02 | 2026-02-14 | Network | Second circuit Milwaukee to Appleton | O. McDonald | Complete |
| CHG-20260314-07 | 2026-03-14 | Application nodes and topic | Workers per node from 4 to 6, partitions from 16 to 24 | R. Dominguez | Complete |
| CHG-20260421-06 | 2026-04-21 | OMS database | Quarterly patch | M. Long | Complete |
| CHG-20260609-03 | 2026-06-09 | Application nodes | Operating system patch, one node at a time | P. Jenkins | Complete |
| CHG-20260714-08 | 2026-07-14 | OMS database | Quarterly patch | M. Long | Complete |
| CHG-20260830-01 | 2026-08-30 | Application nodes, topic, head end | Reserved window, outage message path settings, 02:00 to 04:00 | W. Carr | Scheduled |

## feeders.csv

[Open the file](inputs/feeders.csv) · CSV table, 31 KB

| district | substation | feeder | feeder\_kv | meters\_served |
|---|---|---|---|---|
| Milwaukee North | 0108 | 0108-01 | 13.2 | 824 |
| Milwaukee North | 0108 | 0108-02 | 13.2 | 426 |
| Milwaukee North | 0108 | 0108-03 | 13.2 | 930 |
| Milwaukee North | 0108 | 0108-04 | 13.2 | 677 |
| Waukesha | 0109 | 0109-01 | 24.9 | 800 |
| Waukesha | 0109 | 0109-02 | 24.9 | 824 |
| Waukesha | 0109 | 0109-03 | 24.9 | 730 |
| Waukesha | 0109 | 0109-04 | 24.9 | 1101 |
| Oconomowoc | 0118 | 0118-01 | 24.9 | 1329 |
| Oconomowoc | 0118 | 0118-02 | 24.9 | 1267 |
| Oconomowoc | 0118 | 0118-03 | 24.9 | 2491 |
| Oconomowoc | 0118 | 0118-04 | 24.9 | 1236 |
| Oconomowoc | 0118 | 0118-05 | 24.9 | 1589 |
| Oconomowoc | 0118 | 0118-06 | 24.9 | 1030 |
| Oconomowoc | 0118 | 0118-07 | 24.9 | 1780 |
| Oconomowoc | 0118 | 0118-08 | 24.9 | 2359 |
| Oconomowoc | 0118 | 0118-09 | 24.9 | 509 |
| Oconomowoc | 0118 | 0118-10 | 24.9 | 2469 |
| Milwaukee South | 0123 | 0123-01 | 13.2 | 1020 |
| Milwaukee South | 0123 | 0123-02 | 13.2 | 1022 |
| Milwaukee South | 0123 | 0123-03 | 13.2 | 1032 |
| Milwaukee South | 0123 | 0123-04 | 13.2 | 1893 |
| Milwaukee South | 0123 | 0123-05 | 13.2 | 1929 |
| West Allis | 0126 | 0126-01 | 24.9 | 1046 |
| West Allis | 0126 | 0126-02 | 24.9 | 1733 |
| West Allis | 0126 | 0126-03 | 24.9 | 968 |
| West Allis | 0126 | 0126-04 | 24.9 | 875 |
| West Allis | 0126 | 0126-05 | 24.9 | 1899 |
| West Allis | 0126 | 0126-06 | 24.9 | 724 |
| West Allis | 0126 | 0126-07 | 24.9 | 2090 |
| West Allis | 0126 | 0126-08 | 24.9 | 2279 |
| West Allis | 0126 | 0126-09 | 24.9 | 838 |
| West Allis | 0126 | 0126-10 | 24.9 | 1101 |
| Watertown | 0128 | 0128-01 | 24.9 | 1977 |
| Watertown | 0128 | 0128-02 | 24.9 | 566 |
| Watertown | 0128 | 0128-03 | 24.9 | 1665 |
| Watertown | 0128 | 0128-04 | 24.9 | 1049 |
| Watertown | 0132 | 0132-01 | 24.9 | 1560 |
| Watertown | 0132 | 0132-02 | 24.9 | 1263 |
| Watertown | 0132 | 0132-03 | 24.9 | 1784 |
| Watertown | 0132 | 0132-04 | 24.9 | 993 |
| Watertown | 0132 | 0132-05 | 24.9 | 1977 |
| Watertown | 0132 | 0132-06 | 24.9 | 1235 |
| Watertown | 0132 | 0132-07 | 24.9 | 1008 |
| West Allis | 0134 | 0134-01 | 24.9 | 877 |
| West Allis | 0134 | 0134-02 | 24.9 | 1057 |
| West Allis | 0134 | 0134-03 | 24.9 | 1186 |
| West Allis | 0134 | 0134-04 | 24.9 | 2243 |
| West Allis | 0134 | 0134-05 | 24.9 | 2130 |
| Milwaukee North | 0135 | 0135-01 | 13.2 | 1021 |
| Milwaukee North | 0135 | 0135-02 | 13.2 | 1220 |
| Milwaukee North | 0135 | 0135-03 | 13.2 | 1004 |
| Milwaukee North | 0135 | 0135-04 | 13.2 | 1075 |
| Brookfield | 0148 | 0148-01 | 24.9 | 637 |
| Brookfield | 0148 | 0148-02 | 24.9 | 2259 |
| Brookfield | 0148 | 0148-03 | 24.9 | 981 |
| Brookfield | 0148 | 0148-04 | 24.9 | 2034 |
| Brookfield | 0148 | 0148-05 | 24.9 | 1595 |
| Brookfield | 0148 | 0148-06 | 24.9 | 773 |

… (856 more rows in the original file)

## load\_test\_2026-05.xlsx

[Open the file](inputs/load_test_2026-05.xlsx) · Excel workbook, 10 KB

**Sheet: Summary**

| Test | Outage message posting, 11 to 13 May 2026 |
|---|---|
| Run by | Sean Burns, Performance Test |
| Purpose | Confirm posting capacity after the March change to 24 workers. |
| Result | At 24 workers the application posted 183 messages a second, with 95% finished within 254 ms. The head end sends at most 90 a second, so there is about twice the capacity needed. |
| More workers | Throughput levels off near 20 workers (183 a second) and drops to 139 a second at 48. Database CPU stays under 45% throughout. The time goes in lock and block waits (see Waits). |
| Method | Each worker was given the next message as soon as it finished the last one, for ten minutes after a two-minute warm-up. Three repeats at each worker count. Response time is from start of processing to commit. |
| Messages | Power-up and last-gasp messages made up for meter numbers drawn at random from the whole meter base, spread evenly over the workers. No repeats of the same message. |
| Environment | Performance test environment. Application nodes are the same model as production. Test database is the February copy with outage history trimmed to 90 days (production keeps 7 years). Nothing else was running on it. |
| Not covered | Head end, message topic, backup site. |

**Sheet: Runs**

| Run | Workers busy | Repeat | Seconds measured | Messages posted | Messages per second | Mean (ms) | Median (ms) | 95th (ms) | 99th (ms) | Application CPU % | Database CPU % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R01 | 1 | 1 | 600 | 11118 | 18.5 | 54 | 48 | 105 | 145 | 4.5 | 10.6 |
| R02 | 1 | 2 | 600 | 11236 | 18.7 | 53.4 | 48 | 103 | 141 | 4.4 | 8.4 |
| R03 | 1 | 3 | 600 | 11115 | 18.5 | 54 | 48 | 105 | 144 | 5.2 | 9.3 |
| R04 | 2 | 1 | 600 | 21781 | 36.3 | 55.1 | 49 | 107 | 146 | 5.5 | 12.8 |
| R05 | 2 | 2 | 600 | 21840 | 36.4 | 54.9 | 49 | 107 | 148 | 4.9 | 11.1 |
| R06 | 2 | 3 | 600 | 21750 | 36.2 | 55.2 | 49 | 108 | 150 | 5.4 | 12.3 |
| R07 | 4 | 1 | 600 | 42343 | 70.6 | 56.7 | 50 | 109 | 151 | 7 | 18.6 |
| R08 | 4 | 2 | 600 | 42010 | 70 | 57.1 | 51 | 111 | 154 | 5.9 | 17.2 |
| R09 | 4 | 3 | 600 | 42072 | 70.1 | 57 | 51 | 111 | 154 | 6.4 | 17.6 |
| R10 | 8 | 1 | 600 | 73991 | 123.3 | 64.9 | 58 | 126 | 175 | 8.3 | 28.6 |
| R11 | 8 | 2 | 600 | 73728 | 122.9 | 65.1 | 58 | 127 | 176 | 9.3 | 26.4 |
| R12 | 8 | 3 | 600 | 73983 | 123.3 | 64.9 | 58 | 126 | 174 | 8.1 | 29.2 |
| R13 | 12 | 1 | 600 | 94008 | 156.7 | 76.6 | 68 | 149 | 204 | 10.2 | 35.5 |
| R14 | 12 | 2 | 600 | 95296 | 158.8 | 75.6 | 68 | 148 | 205 | 10.3 | 35.1 |
| R15 | 12 | 3 | 600 | 95630 | 159.4 | 75.3 | 67 | 148 | 203 | 10.2 | 34.7 |
| R16 | 16 | 1 | 600 | 106835 | 178.1 | 89.9 | 81 | 175 | 241 | 13 | 37.6 |
| R17 | 16 | 2 | 600 | 104807 | 174.7 | 91.6 | 82 | 178 | 245 | 12.9 | 36.9 |
| R18 | 16 | 3 | 600 | 105345 | 175.6 | 91.1 | 81 | 176 | 241 | 12.3 | 38.7 |
| R19 | 20 | 1 | 600 | 110267 | 183.8 | 108.8 | 97 | 211 | 293 | 15.3 | 39.4 |
| R20 | 20 | 2 | 600 | 109401 | 182.3 | 109.7 | 98 | 215 | 293 | 14.6 | 40.6 |
| R21 | 20 | 3 | 600 | 108875 | 181.5 | 110.2 | 98 | 213 | 294 | 14.8 | 39.5 |
| R22 | 24 | 1 | 600 | 109553 | 182.6 | 131.4 | 117 | 254 | 351 | 17.8 | 40.8 |
| R23 | 24 | 2 | 600 | 109708 | 182.8 | 131.3 | 118 | 255 | 353 | 18.6 | 38.6 |
| R24 | 24 | 3 | 600 | 109758 | 182.9 | 131.2 | 117 | 254 | 349 | 17 | 40.8 |
| R25 | 30 | 1 | 600 | 104283 | 173.8 | 172.6 | 155 | 333 | 459 | 20.7 | 37.9 |
| R26 | 30 | 2 | 600 | 104597 | 174.3 | 172.1 | 154 | 335 | 463 | 20.6 | 36.8 |
| R27 | 30 | 3 | 600 | 104019 | 173.4 | 173 | 155 | 334 | 462 | 20 | 38.3 |
| R28 | 36 | 1 | 600 | 97183 | 162 | 222.3 | 199 | 430 | 598 | 23.6 | 36 |
| R29 | 36 | 2 | 600 | 96007 | 160 | 225 | 201 | 434 | 596 | 24.4 | 35.5 |
| R30 | 36 | 3 | 600 | 97152 | 161.9 | 222.3 | 199 | 433 | 595 | 23.6 | 35.6 |
| R31 | 42 | 1 | 600 | 91025 | 151.7 | 276.8 | 248 | 536 | 736 | 26.8 | 35.6 |
| R32 | 42 | 2 | 600 | 90073 | 150.1 | 279.8 | 251 | 544 | 752 | 27.6 | 34.2 |
| R33 | 42 | 3 | 600 | 90488 | 150.8 | 278.5 | 249 | 540 | 738 | 26.7 | 32.8 |
| R34 | 48 | 1 | 600 | 83211 | 138.7 | 346.1 | 310 | 675 | 931 | 29.5 | 32.3 |
| R35 | 48 | 2 | 600 | 82599 | 137.7 | 348.7 | 312 | 680 | 934 | 30.1 | 31 |
| R36 | 48 | 3 | 600 | 83946 | 139.9 | 343.1 | 306 | 668 | 930 | 30.5 | 31.3 |

**Sheet: Waits**

| Workers busy | Database wait | ms per message |
|---|---|---|
| 8 | CPU and other | 23.1 |
| 8 | db file sequential read | 21.6 |
| 8 | log file sync | 9.3 |
| 8 | enq: TX - row lock contention (OUTAGE\_SUMMARY) | 6.3 |
| 8 | buffer busy waits | 2.9 |
| 8 | enq: TX - index contention | 1.2 |
| 24 | CPU and other | 23.3 |
| 24 | db file sequential read | 21.7 |
| 24 | log file sync | 9.2 |
| 24 | enq: TX - row lock contention (OUTAGE\_SUMMARY) | 47.6 |
| 24 | buffer busy waits | 20.9 |
| 24 | enq: TX - index contention | 9.3 |
| 48 | CPU and other | 23.1 |
| 48 | db file sequential read | 21.3 |
| 48 | log file sync | 9.4 |
| 48 | enq: TX - row lock contention (OUTAGE\_SUMMARY) | 181 |
| 48 | buffer busy waits | 79.3 |
| 48 | enq: TX - index contention | 35.1 |

## planning\_storms\_2026.xlsx

[Open the file](inputs/planning_storms_2026.xlsx) · Excel workbook, 114 KB

**Sheet: Notes**

| Workbook | Planning storms for the 2026 season |
|---|---|
| Owner | Elizabeth Graham, Emergency Planning |
| Issued | 2026-07-20, rev C |
| Level 3 | Strong thunderstorm line crossing west to east, two substations lost. 190,778 sustained customer interruptions in the afternoon and evening. Expected about once in two years. |
| Level 4 | Derecho, west to east in 70 minutes, six substations lost in three transmission events. 412,244 sustained customer interruptions. Expected about once in 25 years. Sized against the August 2020 Iowa storm. |
| Rows | One row for each device operation. When a substation is lost there is one row for each of its feeders, all with the same start time. |
| Type | Sustained: meters lose power at Start and get it back at Restored. Momentary: the recloser or breaker opened and reclosed; meters blink at Start and stay on. |
| Dates | Both storms are set on a nominal date, Tuesday 18 August 2026. Times are local. Use 16:00 to midnight. Later restorations are listed but fall outside the window. |
| Meters affected | Meters on the part of the feeder that was cut off. A meter can be affected more than once in a storm. |
| Use | These are the storms Stephanie Kaplan approved for readiness reviews. Please do not edit; ask me for a new revision. |

**Sheet: Level 3**

| Incident | Start | Restored | District | Substation | Feeder | Device operated | Type | Meters affected |
|---|---|---|---|---|---|---|---|---|
| P3-00001 | 2026-08-18 16:39 | 2026-08-18 20:42 | Watertown | 0132 | 0132-03 | Recloser | Sustained | 858 |
| P3-00002 | 2026-08-18 16:40 | 2026-08-18 19:29 | Watertown | 0348 | 0348-07 | Feeder breaker | Sustained | 1159 |
| P3-00003 | 2026-08-18 16:40 |   | Watertown | 0348 | 0348-10 | Feeder breaker | Momentary | 1959 |
| P3-00004 | 2026-08-18 16:41 | 2026-08-18 19:01 | Watertown | 0278 | 0278-03 | Fuse | Sustained | 116 |
| P3-00005 | 2026-08-18 16:41 | 2026-08-19 00:21 | Watertown | 0885 | 0885-02 | Fuse | Sustained | 18 |
| P3-00006 | 2026-08-18 16:41 | 2026-08-18 19:24 | Watertown | 0943 | 0943-05 | Fuse | Sustained | 156 |
| P3-00007 | 2026-08-18 16:42 |   | Watertown | 0943 | 0943-04 | Recloser | Momentary | 558 |
| P3-00008 | 2026-08-18 16:42 | 2026-08-18 17:30 | Watertown | 0132 | 0132-01 | Recloser | Sustained | 489 |
| P3-00009 | 2026-08-18 16:42 | 2026-08-19 01:21 | Watertown | 0608 | 0608-05 | Fuse | Sustained | 87 |
| P3-00010 | 2026-08-18 16:42 |   | Watertown | 0943 | 0943-03 | Feeder breaker | Momentary | 1852 |
| P3-00011 | 2026-08-18 16:44 |   | Watertown | 0885 | 0885-03 | Feeder breaker | Momentary | 1753 |
| P3-00012 | 2026-08-18 16:44 | 2026-08-18 21:30 | Watertown | 0706 | 0706-05 | Fuse | Sustained | 120 |
| P3-00013 | 2026-08-18 16:44 |   | Watertown | 0128 | 0128-03 | Recloser | Momentary | 613 |
| P3-00014 | 2026-08-18 16:45 |   | Watertown | 0706 | 0706-01 | Recloser | Momentary | 485 |
| P3-00015 | 2026-08-18 16:45 |   | Watertown | 0230 | 0230-05 | Recloser | Momentary | 382 |
| P3-00016 | 2026-08-18 16:45 |   | Watertown | 0943 | 0943-05 | Recloser | Momentary | 1175 |
| P3-00017 | 2026-08-18 16:45 | 2026-08-19 11:17 | Watertown | 0278 | 0278-01 | Fuse | Sustained | 72 |
| P3-00018 | 2026-08-18 16:45 | 2026-08-18 21:22 | Watertown | 0892 | 0892-02 | Fuse | Sustained | 47 |
| P3-00019 | 2026-08-18 16:46 | 2026-08-18 19:04 | Watertown | 0348 | 0348-06 | Fuse | Sustained | 168 |
| P3-00020 | 2026-08-18 16:46 | 2026-08-18 18:06 | Watertown | 0943 | 0943-08 | Feeder breaker | Sustained | 1040 |
| P3-00021 | 2026-08-18 16:46 |   | Watertown | 0608 | 0608-04 | Feeder breaker | Momentary | 1356 |
| P3-00022 | 2026-08-18 16:46 | 2026-08-18 19:17 | Watertown | 0822 | 0822-01 | Fuse | Sustained | 68 |
| P3-00023 | 2026-08-18 16:46 | 2026-08-18 23:44 | Oconomowoc | 0153 | 0153-01 | Fuse | Sustained | 89 |
| P3-00024 | 2026-08-18 16:47 | 2026-08-19 12:07 | Watertown | 0230 | 0230-03 | Fuse | Sustained | 156 |
| P3-00025 | 2026-08-18 16:47 | 2026-08-19 11:46 | Watertown | 0872 | 0872-05 | Fuse | Sustained | 94 |
| P3-00026 | 2026-08-18 16:47 | 2026-08-18 21:26 | Watertown | 0885 | 0885-06 | Fuse | Sustained | 186 |
| P3-00027 | 2026-08-18 16:47 |   | Watertown | 0266 | 0266-04 | Recloser | Momentary | 303 |
| P3-00028 | 2026-08-18 16:47 |   | Oconomowoc | 0153 | 0153-02 | Recloser | Momentary | 647 |
| P3-00029 | 2026-08-18 16:47 | 2026-08-18 21:55 | Watertown | 0348 | 0348-02 | Fuse | Sustained | 175 |
| P3-00030 | 2026-08-18 16:47 | 2026-08-20 15:08 | Watertown | 0822 | 0822-01 | Fuse | Sustained | 28 |
| P3-00031 | 2026-08-18 16:48 | 2026-08-19 02:16 | Watertown | 0230 | 0230-05 | Fuse | Sustained | 39 |
| P3-00032 | 2026-08-18 16:48 |   | Watertown | 0608 | 0608-02 | Feeder breaker | Momentary | 2388 |
| P3-00033 | 2026-08-18 16:48 |   | Watertown | 0892 | 0892-06 | Feeder breaker | Momentary | 1563 |
| P3-00034 | 2026-08-18 16:48 | 2026-08-18 23:48 | Oconomowoc | 0118 | 0118-07 | Fuse | Sustained | 164 |
| P3-00035 | 2026-08-18 16:49 |   | Oconomowoc | 0640 | 0640-05 | Feeder breaker | Momentary | 2477 |
| P3-00036 | 2026-08-18 16:49 | 2026-08-18 23:34 | Watertown | 0132 | 0132-05 | Fuse | Sustained | 132 |
| P3-00037 | 2026-08-18 16:49 | 2026-08-18 20:54 | Watertown | 0885 | 0885-06 | Feeder breaker | Sustained | 1871 |
| P3-00038 | 2026-08-18 16:49 | 2026-08-18 21:38 | Oconomowoc | 0545 | 0545-06 | Fuse | Sustained | 184 |
| P3-00039 | 2026-08-18 16:49 |   | Watertown | 0892 | 0892-04 | Feeder breaker | Momentary | 680 |
| P3-00040 | 2026-08-18 16:49 | 2026-08-19 01:50 | Watertown | 0608 | 0608-02 | Fuse | Sustained | 50 |
| P3-00041 | 2026-08-18 16:50 | 2026-08-18 19:49 | Oconomowoc | 0325 | 0325-04 | Recloser | Sustained | 413 |
| P3-00042 | 2026-08-18 16:50 | 2026-08-19 01:16 | Oconomowoc | 0488 | 0488-03 | Fuse | Sustained | 67 |
| P3-00043 | 2026-08-18 16:50 |   | Watertown | 0608 | 0608-10 | Feeder breaker | Momentary | 1385 |
| P3-00044 | 2026-08-18 16:50 |   | Oconomowoc | 0991 | 0991-08 | Recloser | Momentary | 637 |
| P3-00045 | 2026-08-18 16:50 | 2026-08-18 21:07 | Oconomowoc | 0957 | 0957-01 | Fuse | Sustained | 38 |
| P3-00046 | 2026-08-18 16:50 | 2026-08-18 18:37 | Watertown | 0885 | 0885-06 | Fuse | Sustained | 163 |
| P3-00047 | 2026-08-18 16:50 | 2026-08-19 11:16 | Watertown | 0266 | 0266-05 | Fuse | Sustained | 90 |
| P3-00048 | 2026-08-18 16:50 | 2026-08-19 07:32 | Watertown | 0348 | 0348-05 | Fuse | Sustained | 57 |
| P3-00049 | 2026-08-18 16:50 | 2026-08-19 00:19 | Watertown | 0822 | 0822-07 | Fuse | Sustained | 47 |
| P3-00050 | 2026-08-18 16:51 |   | Watertown | 0608 | 0608-09 | Feeder breaker | Momentary | 1850 |
| P3-00051 | 2026-08-18 16:51 |   | Oconomowoc | 0153 | 0153-01 | Recloser | Momentary | 1156 |
| P3-00052 | 2026-08-18 16:51 |   | Oconomowoc | 0488 | 0488-02 | Recloser | Momentary | 1240 |
| P3-00053 | 2026-08-18 16:51 | 2026-08-18 23:47 | Oconomowoc | 0814 | 0814-02 | Feeder breaker | Sustained | 506 |
| P3-00054 | 2026-08-18 16:51 |   | Watertown | 0348 | 0348-07 | Recloser | Momentary | 388 |
| P3-00055 | 2026-08-18 16:51 |   | Watertown | 0885 | 0885-04 | Feeder breaker | Momentary | 954 |
| P3-00056 | 2026-08-18 16:52 |   | Watertown | 0892 | 0892-07 | Recloser | Momentary | 1103 |
| P3-00057 | 2026-08-18 16:52 | 2026-08-18 21:33 | Oconomowoc | 0426 | 0426-02 | Fuse | Sustained | 189 |
| P3-00058 | 2026-08-18 16:52 | 2026-08-19 03:53 | Watertown | 0348 | 0348-06 | Fuse | Sustained | 151 |
| P3-00059 | 2026-08-18 16:53 |   | Oconomowoc | 0686 | 0686-06 | Feeder breaker | Momentary | 832 |

… (656 more rows in the original file)

**Sheet: Level 4**

| Incident | Start | Restored | District | Substation | Feeder | Device operated | Type | Meters affected |
|---|---|---|---|---|---|---|---|---|
| P4-00001 | 2026-08-18 16:37 | 2026-08-18 23:09 | Watertown | 0706 | 0706-04 | Fuse | Sustained | 112 |
| P4-00002 | 2026-08-18 16:37 |   | Watertown | 0132 | 0132-01 | Recloser | Momentary | 771 |
| P4-00003 | 2026-08-18 16:38 |   | Watertown | 0885 | 0885-04 | Recloser | Momentary | 341 |
| P4-00004 | 2026-08-18 16:38 | 2026-08-19 00:36 | Watertown | 0348 | 0348-07 | Recloser | Sustained | 665 |
| P4-00005 | 2026-08-18 16:40 |   | Watertown | 0348 | 0348-06 | Recloser | Momentary | 932 |
| P4-00006 | 2026-08-18 16:40 | 2026-08-19 06:36 | Watertown | 0892 | 0892-06 | Recloser | Sustained | 360 |
| P4-00007 | 2026-08-18 16:40 | 2026-08-18 20:37 | Watertown | 0128 | 0128-01 | Recloser | Sustained | 577 |
| P4-00008 | 2026-08-18 16:40 | 2026-08-18 23:30 | Watertown | 0230 | 0230-01 | Recloser | Sustained | 631 |
| P4-00009 | 2026-08-18 16:40 | 2026-08-18 19:36 | Watertown | 0706 | 0706-07 | Recloser | Sustained | 285 |
| P4-00010 | 2026-08-18 16:40 | 2026-08-19 00:35 | Watertown | 0348 | 0348-07 | Fuse | Sustained | 98 |
| P4-00011 | 2026-08-18 16:40 | 2026-08-18 18:52 | Watertown | 0892 | 0892-03 | Fuse | Sustained | 33 |
| P4-00012 | 2026-08-18 16:41 |   | Watertown | 0943 | 0943-06 | Feeder breaker | Momentary | 1580 |
| P4-00013 | 2026-08-18 16:41 | 2026-08-18 20:06 | Watertown | 0278 | 0278-02 | Recloser | Sustained | 564 |
| P4-00014 | 2026-08-18 16:41 |   | Watertown | 0348 | 0348-04 | Recloser | Momentary | 323 |
| P4-00015 | 2026-08-18 16:42 | 2026-08-18 21:51 | Watertown | 0132 | 0132-05 | Fuse | Sustained | 66 |
| P4-00016 | 2026-08-18 16:42 |   | Watertown | 0230 | 0230-01 | Recloser | Momentary | 594 |
| P4-00017 | 2026-08-18 16:42 |   | Watertown | 0943 | 0943-07 | Feeder breaker | Momentary | 2371 |
| P4-00018 | 2026-08-18 16:42 | 2026-08-18 19:32 | Watertown | 0132 | 0132-04 | Feeder breaker | Sustained | 993 |
| P4-00019 | 2026-08-18 16:42 | 2026-08-19 18:40 | Watertown | 0943 | 0943-02 | Fuse | Sustained | 50 |
| P4-00020 | 2026-08-18 16:42 | 2026-08-18 20:13 | Watertown | 0132 | 0132-05 | Fuse | Sustained | 28 |
| P4-00021 | 2026-08-18 16:43 | 2026-08-19 00:32 | Watertown | 0943 | 0943-02 | Recloser | Sustained | 681 |
| P4-00022 | 2026-08-18 16:43 | 2026-08-18 18:28 | Watertown | 0706 | 0706-06 | Recloser | Sustained | 758 |
| P4-00023 | 2026-08-18 16:44 | 2026-08-19 00:15 | Watertown | 0892 | 0892-03 | Fuse | Sustained | 171 |
| P4-00024 | 2026-08-18 16:44 | 2026-08-18 23:34 | Watertown | 0266 | 0266-05 | Fuse | Sustained | 176 |
| P4-00025 | 2026-08-18 16:44 | 2026-08-18 20:47 | Watertown | 0943 | 0943-03 | Fuse | Sustained | 157 |
| P4-00026 | 2026-08-18 16:44 |   | Watertown | 0230 | 0230-06 | Recloser | Momentary | 510 |
| P4-00027 | 2026-08-18 16:44 | 2026-08-18 19:10 | Watertown | 0348 | 0348-06 | Recloser | Sustained | 776 |
| P4-00028 | 2026-08-18 16:44 |   | Watertown | 0381 | 0381-04 | Recloser | Momentary | 391 |
| P4-00029 | 2026-08-18 16:44 |   | Watertown | 0885 | 0885-02 | Recloser | Momentary | 1014 |
| P4-00030 | 2026-08-18 16:45 | 2026-08-19 12:11 | Watertown | 0885 | 0885-05 | Fuse | Sustained | 171 |
| P4-00031 | 2026-08-18 16:45 |   | Watertown | 0381 | 0381-01 | Recloser | Momentary | 554 |
| P4-00032 | 2026-08-18 16:45 | 2026-08-19 00:22 | Watertown | 0822 | 0822-07 | Fuse | Sustained | 31 |
| P4-00033 | 2026-08-18 16:45 |   | Watertown | 0885 | 0885-02 | Feeder breaker | Momentary | 2078 |
| P4-00034 | 2026-08-18 16:45 |   | Watertown | 0943 | 0943-05 | Recloser | Momentary | 610 |
| P4-00035 | 2026-08-18 16:45 |   | Watertown | 0348 | 0348-01 | Recloser | Momentary | 1081 |
| P4-00036 | 2026-08-18 16:45 | 2026-08-19 02:43 | Watertown | 0348 | 0348-08 | Fuse | Sustained | 166 |
| P4-00037 | 2026-08-18 16:46 | 2026-08-18 19:35 | Watertown | 0943 | 0943-06 | Recloser | Sustained | 325 |
| P4-00038 | 2026-08-18 16:46 | 2026-08-18 23:09 | Watertown | 0892 | 0892-04 | Fuse | Sustained | 142 |
| P4-00039 | 2026-08-18 16:46 |   | Watertown | 0943 | 0943-05 | Recloser | Momentary | 646 |
| P4-00040 | 2026-08-18 16:46 | 2026-08-18 23:14 | Watertown | 0706 | 0706-06 | Fuse | Sustained | 161 |
| P4-00041 | 2026-08-18 16:46 | 2026-08-19 03:54 | Watertown | 0706 | 0706-05 | Fuse | Sustained | 143 |
| P4-00042 | 2026-08-18 16:46 | 2026-08-19 01:42 | Watertown | 0348 | 0348-06 | Fuse | Sustained | 100 |
| P4-00043 | 2026-08-18 16:46 | 2026-08-18 21:06 | Watertown | 0608 | 0608-04 | Fuse | Sustained | 101 |
| P4-00044 | 2026-08-18 16:46 | 2026-08-18 19:59 | Watertown | 0608 | 0608-01 | Recloser | Sustained | 688 |
| P4-00045 | 2026-08-18 16:46 |   | Watertown | 0943 | 0943-03 | Recloser | Momentary | 1076 |
| P4-00046 | 2026-08-18 16:46 | 2026-08-19 00:26 | Oconomowoc | 0153 | 0153-06 | Fuse | Sustained | 162 |
| P4-00047 | 2026-08-18 16:46 | 2026-08-18 20:55 | Oconomowoc | 0325 | 0325-05 | Recloser | Sustained | 1301 |
| P4-00048 | 2026-08-18 16:46 |   | Watertown | 0872 | 0872-03 | Feeder breaker | Momentary | 1490 |
| P4-00049 | 2026-08-18 16:47 | 2026-08-18 18:16 | Watertown | 0132 | 0132-07 | Fuse | Sustained | 142 |
| P4-00050 | 2026-08-18 16:47 |   | Watertown | 0822 | 0822-06 | Recloser | Momentary | 545 |
| P4-00051 | 2026-08-18 16:47 | 2026-08-19 01:46 | Watertown | 0872 | 0872-03 | Fuse | Sustained | 42 |
| P4-00052 | 2026-08-18 16:47 | 2026-08-19 00:17 | Watertown | 0381 | 0381-05 | Recloser | Sustained | 570 |
| P4-00053 | 2026-08-18 16:47 |   | Watertown | 0822 | 0822-06 | Recloser | Momentary | 646 |
| P4-00054 | 2026-08-18 16:47 | 2026-08-18 22:55 | Oconomowoc | 0957 | 0957-03 | Recloser | Sustained | 603 |
| P4-00055 | 2026-08-18 16:47 | 2026-08-18 20:44 | Oconomowoc | 0320 | 0320-02 | Fuse | Sustained | 161 |
| P4-00056 | 2026-08-18 16:47 | 2026-08-19 00:26 | Oconomowoc | 0118 | 0118-08 | Fuse | Sustained | 139 |
| P4-00057 | 2026-08-18 16:47 |   | Watertown | 0822 | 0822-06 | Recloser | Momentary | 513 |
| P4-00058 | 2026-08-18 16:48 | 2026-08-19 09:17 | Watertown | 0348 | 0348-03 | Recloser | Sustained | 486 |
| P4-00059 | 2026-08-18 16:48 |   | Watertown | 0348 | 0348-01 | Feeder breaker | Momentary | 1640 |

… (1,367 more rows in the original file)

## service\_objectives\_outage\_information.pdf

[Open the file](inputs/service_objectives_outage_information.pdf) · PDF, 3 KB

```
SR-009 rev 4, effective 1 June 2026
Page 1
Service objectives: outage information
Storm Response standard SR-009, revision 4. Issued by Ingrid Vasquez, Director, Storm Response.
Approved by Stephanie Kaplan, Vice President, Electric Operations. Effective 1 June 2026.
1. Purpose
Dispatchers send crews and the public reads the outage map from the same data. This standard sets
how current that data has to be.
2. Objectives for meter messages
No.
Objective
A
In every 15-minute window, at least 95% of outage messages are posted within 5 minutes.
B
No message is posted more than 15 minutes after the event at the meter.
How they are measured. Time runs from the meter time in the message to the commit in the outage
management system. A message belongs to the window its meter time falls in. Windows start on the
quarter hour. Windows with fewer than 200 messages are left out of objective A. Repeat copies of a
message do not count; the first one posted does. All substations are taken together.
Objective A is judged window by window. An average over the storm is not a substitute, because crews
are assigned in the first two hours.
3. When they apply
In storms up to and including Level 4. With all application nodes running, with any one node out, and
when the application is running from Appleton.
4. Other objectives
No.
Objective
C
The public outage map opens within 3 seconds for 95% of visits.
D
Call center outage tickets appear in the outage management system within 60 seconds.
C and D are reported by Customer Systems and are not part of the meter message path.
5. Storm levels
Level
Sustained customer interruptions
1
Under 50,000
2
50,000 to 150,000
3
150,000 to 300,000
4
Over 300,000, up to the approved planning storm
Questions to Storm Response, Public Service Building, Milwaukee.
```

## settings\_export\_2026-08-03.json

[Open the file](inputs/settings_export_2026-08-03.json) · JSON data, 1 KB

```
{
  "exported": "2026-08-03T08:12:44-05:00",
  "environment": "production",
  "head_end": {
    "adapter": "hes-outbound-01",
    "forward_rate_per_s": 90,
    "ack_timeout_s": 120,
    "max_redeliveries": 3,
    "outbound_queue_limit": 2000000
  },
  "topic": {
    "name": "oms.meter.outage",
    "partitions": 24,
    "partitioner": "crc32",
    "key": "substation",
    "retention_hours": 72
  },
  "application": {
    "release": "OMS Post 8.4.2",
    "database_host": "mkeoms-db1",
    "nodes": [
      {
        "name": "mkeoms-app1",
        "site": "Milwaukee",
        "workers": 6,
        "running": true
      },
      {
        "name": "mkeoms-app2",
        "site": "Milwaukee",
        "workers": 6,
        "running": true
      },
      {
        "name": "mkeoms-app3",
        "site": "Milwaukee",
        "workers": 6,
        "running": true
      },
      {
        "name": "mkeoms-app4",
        "site": "Milwaukee",
        "workers": 6,
        "running": true
      }
    ],
    "standby_nodes": [
      {
        "name": "appoms-app1",
        "site": "Appleton",
        "workers": 6,
        "running": false
      },
      {
        "name": "appoms-app2",
        "site": "Appleton",
        "workers": 6,
        "running": false
      },
      {
        "name": "appoms-app3",
        "site": "Appleton",
        "workers": 6,
        "running": false
      },
      {
        "name": "appoms-app4",
        "site": "Appleton",
        "workers": 6,
        "running": false
      }
    ]
  }
}
```

## sql\_trace\_2026-06-17.txt

[Open the file](inputs/sql_trace_2026-06-17.txt) · text, 3 KB

```
Session trace, OMS posting worker
Host      mkeoms-app2, worker 9, database mkeoms-db1
Taken     2026-06-17 02:10 to 02:41, quiet period, one worker active
By        Minh Long
Messages  1,000 posted and 1,000 duplicates replayed from the topic

Counts are for the whole set of messages. Elapsed is seconds at the database.

--- POSTED: 1,000 messages
statement                                                                        execs  round trips  elapsed s
SELECT status FROM meter_event_log WHERE msg_id = :1                             1,000        1,000       2.10
SELECT xfmr_id, premise_id FROM meter_location WHERE meter_no = :1               1,000        1,000       2.60
SELECT device_id, parent_id FROM feeder_tree START WITH ... CONNECT BY ...       1,000        3,000      11.40
SELECT outage_id FROM outage_open WHERE device_id = :1                           1,000        1,000       3.20
INSERT INTO meter_event_log VALUES (...)                                         1,000        1,000       4.80
MERGE INTO outage_detail ...                                                     1,000        1,000       6.30
INSERT INTO outage_history VALUES (...)                                          2,000        2,000       7.60
SELECT flag FROM priority_premise WHERE premise_id = :1                          2,000        2,000       3.80
SELECT state, last_seq FROM feeder_state WHERE feeder_id = :1                    1,000        1,000       2.40
SELECT crew_area FROM feeder_area WHERE feeder_id = :1                           1,000        1,000       1.80
SELECT rule_id FROM notify_rule WHERE crew_area = :1                             2,000        2,000       2.80
BEGIN post_summary(:1, :2, :3, :4); END;                                         1,000        1,000      16.50
    SELECT customers_out FROM outage_summary WHERE feeder_id = :1 FOR UPDATE     1,000            -       4.10
    UPDATE outage_summary SET customers_out = :1, last_event = :2 ...            1,000            -       3.60
    UPDATE feeder_state SET ...                                                  1,000            -       2.20
    UPDATE msg_ack SET acked = SYSTIMESTAMP WHERE msg_id = :1                    1,000            -       2.00
    COMMIT                                                                       1,000            -       4.60
TOTAL                                                                                        17,000      65.30

--- DUPLICATE: 1,000 messages
statement                                                                        execs  round trips  elapsed s
SELECT status FROM meter_event_log WHERE msg_id = :1                             1,000        1,000       8.20
UPDATE meter_event_log SET dup_count = dup_count + 1 WHERE msg_id = :1           1,000        1,000       6.10
UPDATE msg_ack SET acked = SYSTIMESTAMP WHERE msg_id = :1                        1,000        1,000       3.00
COMMIT                                                                           1,000        1,000       4.40
TOTAL                                                                                         4,000      21.70

Indented lines run on the database inside the post_summary call, which commits before it returns. Their time is in the line for the call.
Session set-up, once for the trace: 12 round trips, not counted above.
Statements are sent one at a time. Array size 1.
Ping mkeoms-app2 to mkeoms-db1 at the time: 0.2 ms.
```

## storm\_2025-07-29\_message\_sample.csv

[Open the file](inputs/storm_2025-07-29_message_sample.csv) · CSV table, 1.5 MB

| msg\_id | meter\_no | feeder | msg\_type | meter\_time | headend\_received | send\_no | sent | partition | started | busy\_at\_start | finished | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H7310006 | 10055125 | 0132-05 | MOMENTARY | 16:39:36.464 | 16:39:44.441 | 1 | 16:39:44.441 | 10 | 16:39:44.490 | 1 | 16:39:44.566 | POSTED |
| H7310011 | 10054000 | 0132-05 | MOMENTARY | 16:39:36.100 | 16:39:45.615 | 1 | 16:39:45.615 | 10 | 16:39:45.650 | 1 | 16:39:45.692 | POSTED |
| H7310018 | 10053700 | 0132-05 | MOMENTARY | 16:39:37.494 | 16:39:46.506 | 1 | 16:39:46.506 | 10 | 16:39:46.524 | 1 | 16:39:46.682 | POSTED |
| H7310019 | 10055500 | 0132-05 | MOMENTARY | 16:39:36.974 | 16:39:46.549 | 1 | 16:39:46.549 | 10 | 16:39:46.682 | 1 | 16:39:46.757 | POSTED |
| H7310025 | 10054250 | 0132-05 | MOMENTARY | 16:39:36.696 | 16:39:47.037 | 1 | 16:39:47.037 | 10 | 16:39:47.171 | 1 | 16:39:47.267 | POSTED |
| H7310043 | 10054900 | 0132-05 | MOMENTARY | 16:39:36.682 | 16:39:48.564 | 1 | 16:39:48.564 | 10 | 16:39:48.577 | 1 | 16:39:48.652 | POSTED |
| H7310080 | 10053775 | 0132-05 | MOMENTARY | 16:39:36.429 | 16:39:50.298 | 1 | 16:39:50.298 | 10 | 16:39:51.279 | 1 | 16:39:51.376 | POSTED |
| H7310091 | 10055225 | 0132-05 | MOMENTARY | 16:39:36.532 | 16:39:50.504 | 1 | 16:39:50.506 | 10 | 16:39:52.188 | 1 | 16:39:52.232 | POSTED |
| H7310195 | 10054925 | 0132-05 | MOMENTARY | 16:39:37.003 | 16:39:54.107 | 1 | 16:39:54.111 | 10 | 16:39:59.210 | 1 | 16:39:59.445 | POSTED |
| H7310208 | 10054750 | 0132-05 | MOMENTARY | 16:39:36.936 | 16:39:54.440 | 1 | 16:39:54.440 | 10 | 16:40:00.254 | 1 | 16:40:00.300 | POSTED |
| H7310222 | 10054275 | 0132-05 | MOMENTARY | 16:39:36.513 | 16:39:54.703 | 1 | 16:39:54.718 | 10 | 16:40:01.290 | 1 | 16:40:01.339 | POSTED |
| H7310228 | 10054350 | 0132-05 | MOMENTARY | 16:39:37.017 | 16:39:54.890 | 1 | 16:39:54.890 | 10 | 16:40:01.706 | 1 | 16:40:01.764 | POSTED |
| H7310302 | 10053750 | 0132-05 | MOMENTARY | 16:39:37.192 | 16:39:56.690 | 1 | 16:39:56.700 | 10 | 16:40:07.084 | 2 | 16:40:07.120 | POSTED |
| H7310305 | 10053975 | 0132-05 | MOMENTARY | 16:39:36.599 | 16:39:56.751 | 1 | 16:39:56.751 | 10 | 16:40:07.296 | 1 | 16:40:07.362 | POSTED |
| H7310398 | 10054125 | 0132-05 | MOMENTARY | 16:39:37.654 | 16:39:59.608 | 1 | 16:39:59.608 | 10 | 16:40:14.052 | 2 | 16:40:14.089 | POSTED |
| H7310427 | 10054325 | 0132-05 | MOMENTARY | 16:39:37.999 | 16:40:00.816 | 1 | 16:40:00.816 | 10 | 16:40:15.975 | 2 | 16:40:16.028 | POSTED |
| H7310478 | 10055150 | 0132-05 | MOMENTARY | 16:39:36.624 | 16:40:01.969 | 1 | 16:40:01.990 | 10 | 16:40:19.379 | 2 | 16:40:19.435 | POSTED |
| H7310491 | 10054625 | 0132-05 | MOMENTARY | 16:39:36.437 | 16:40:02.283 | 1 | 16:40:02.283 | 10 | 16:40:20.261 | 2 | 16:40:20.312 | POSTED |
| H7310517 | 10054225 | 0132-05 | MOMENTARY | 16:39:36.648 | 16:40:02.842 | 1 | 16:40:02.845 | 10 | 16:40:21.740 | 2 | 16:40:21.784 | POSTED |
| H7310518 | 10053900 | 0132-05 | MOMENTARY | 16:39:37.820 | 16:40:02.842 | 1 | 16:40:02.856 | 10 | 16:40:21.784 | 2 | 16:40:21.863 | POSTED |
| H7310523 | 10054650 | 0132-05 | MOMENTARY | 16:39:37.952 | 16:40:02.975 | 1 | 16:40:02.981 | 10 | 16:40:21.968 | 2 | 16:40:22.022 | POSTED |
| H7310559 | 10055400 | 0132-05 | MOMENTARY | 16:39:37.359 | 16:40:04.126 | 1 | 16:40:04.126 | 10 | 16:40:24.345 | 2 | 16:40:24.394 | POSTED |
| H7310721 | 10811975 | 0706-06 | MOMENTARY | 16:39:55.962 | 16:40:08.318 | 1 | 16:40:08.318 | 2 | 16:40:08.754 | 2 | 16:40:08.848 | POSTED |
| H7310767 | 10054025 | 0132-05 | MOMENTARY | 16:39:36.943 | 16:40:09.664 | 1 | 16:40:09.664 | 10 | 16:40:33.911 | 3 | 16:40:33.962 | POSTED |
| H7310842 | 10811950 | 0706-06 | MOMENTARY | 16:39:54.356 | 16:40:11.271 | 1 | 16:40:11.271 | 2 | 16:40:12.641 | 2 | 16:40:12.762 | POSTED |
| H7310893 | 10054175 | 0132-05 | MOMENTARY | 16:39:36.742 | 16:40:12.603 | 1 | 16:40:12.610 | 10 | 16:40:39.656 | 3 | 16:40:39.693 | POSTED |
| H7310907 | 10055550 | 0132-05 | MOMENTARY | 16:39:37.004 | 16:40:12.913 | 1 | 16:40:12.926 | 10 | 16:40:39.998 | 3 | 16:40:40.070 | POSTED |
| H7310908 | 10811775 | 0706-06 | MOMENTARY | 16:39:55.904 | 16:40:12.990 | 1 | 16:40:12.990 | 2 | 16:40:14.970 | 2 | 16:40:15.081 | POSTED |
| H7310921 | 10055575 | 0132-05 | MOMENTARY | 16:39:36.275 | 16:40:13.302 | 1 | 16:40:13.302 | 10 | 16:40:41.041 | 3 | 16:40:41.127 | POSTED |
| H7310952 | 10811875 | 0706-06 | MOMENTARY | 16:39:54.804 | 16:40:14.025 | 1 | 16:40:14.025 | 2 | 16:40:16.490 | 2 | 16:40:16.535 | POSTED |
| H7310987 | 10811550 | 0706-06 | MOMENTARY | 16:39:55.938 | 16:40:14.926 | 1 | 16:40:14.956 | 2 | 16:40:17.546 | 2 | 16:40:17.672 | POSTED |
| H7310993 | 10811575 | 0706-06 | MOMENTARY | 16:39:54.635 | 16:40:15.076 | 1 | 16:40:15.076 | 2 | 16:40:17.801 | 2 | 16:40:17.864 | POSTED |
| H7311008 | 10055325 | 0132-05 | MOMENTARY | 16:39:37.063 | 16:40:15.334 | 1 | 16:40:15.339 | 10 | 16:40:44.485 | 3 | 16:40:44.562 | POSTED |
| H7311017 | 10812375 | 0706-06 | MOMENTARY | 16:39:54.940 | 16:40:15.586 | 1 | 16:40:15.586 | 2 | 16:40:18.584 | 2 | 16:40:18.619 | POSTED |
| H7311029 | 10811925 | 0706-06 | MOMENTARY | 16:39:55.331 | 16:40:15.848 | 1 | 16:40:15.848 | 2 | 16:40:19.170 | 2 | 16:40:19.222 | POSTED |
| H7311038 | 10055600 | 0132-05 | MOMENTARY | 16:39:37.560 | 16:40:15.985 | 1 | 16:40:15.992 | 10 | 16:40:45.299 | 3 | 16:40:45.377 | POSTED |
| H7311052 | 10807875 | 0706-04 | LAST\_GASP | 16:40:14.387 | 16:40:16.193 | 1 | 16:40:16.202 | 2 | 16:40:20.633 | 2 | 16:40:20.768 | POSTED |
| H7311081 | 10053725 | 0132-05 | MOMENTARY | 16:39:36.204 | 16:40:16.627 | 1 | 16:40:16.627 | 10 | 16:40:46.283 | 3 | 16:40:46.342 | POSTED |
| H7311084 | 10812175 | 0706-06 | MOMENTARY | 16:39:54.984 | 16:40:16.694 | 1 | 16:40:16.700 | 2 | 16:40:22.119 | 2 | 16:40:22.222 | POSTED |
| H7311095 | 10808125 | 0706-04 | LAST\_GASP | 16:40:15.789 | 16:40:16.856 | 1 | 16:40:16.862 | 2 | 16:40:22.878 | 2 | 16:40:22.965 | POSTED |
| H7311109 | 10807650 | 0706-04 | LAST\_GASP | 16:40:14.885 | 16:40:17.041 | 1 | 16:40:17.074 | 2 | 16:40:23.772 | 2 | 16:40:23.805 | POSTED |
| H7311127 | 10808200 | 0706-04 | LAST\_GASP | 16:40:14.160 | 16:40:17.201 | 1 | 16:40:17.274 | 2 | 16:40:24.994 | 2 | 16:40:25.093 | POSTED |
| H7311240 | 10808450 | 0706-04 | LAST\_GASP | 16:40:14.448 | 16:40:18.464 | 1 | 16:40:18.592 | 2 | 16:40:32.245 | 3 | 16:40:32.311 | POSTED |
| H7311269 | 10807950 | 0706-04 | LAST\_GASP | 16:40:15.254 | 16:40:18.717 | 1 | 16:40:18.915 | 2 | 16:40:33.915 | 3 | 16:40:34.012 | POSTED |
| H7311270 | 10808575 | 0706-04 | LAST\_GASP | 16:40:14.606 | 16:40:18.719 | 1 | 16:40:18.926 | 2 | 16:40:34.012 | 3 | 16:40:34.076 | POSTED |
| H7311284 | 10808525 | 0706-04 | LAST\_GASP | 16:40:14.486 | 16:40:18.960 | 1 | 16:40:19.081 | 2 | 16:40:34.896 | 3 | 16:40:34.943 | POSTED |
| H7311304 | 10808550 | 0706-04 | LAST\_GASP | 16:40:15.850 | 16:40:19.101 | 1 | 16:40:19.303 | 2 | 16:40:36.286 | 3 | 16:40:36.344 | POSTED |
| H7311328 | 10808625 | 0706-04 | LAST\_GASP | 16:40:15.416 | 16:40:19.341 | 1 | 16:40:19.570 | 2 | 16:40:37.942 | 3 | 16:40:37.972 | POSTED |
| H7311355 | 10808150 | 0706-04 | LAST\_GASP | 16:40:14.247 | 16:40:19.567 | 1 | 16:40:19.870 | 2 | 16:40:39.454 | 3 | 16:40:39.517 | POSTED |
| H7311379 | 10807975 | 0706-04 | LAST\_GASP | 16:40:14.316 | 16:40:19.813 | 1 | 16:40:20.137 | 2 | 16:40:41.154 | 3 | 16:40:41.192 | POSTED |
| H7311406 | 10807850 | 0706-04 | LAST\_GASP | 16:40:14.596 | 16:40:20.056 | 1 | 16:40:20.437 | 2 | 16:40:42.793 | 4 | 16:40:42.832 | POSTED |
| H7311457 | 10807725 | 0706-04 | LAST\_GASP | 16:40:14.375 | 16:40:20.490 | 1 | 16:40:21.003 | 2 | 16:40:46.246 | 3 | 16:40:46.343 | POSTED |
| H7311524 | 10808175 | 0706-04 | LAST\_GASP | 16:40:14.090 | 16:40:21.223 | 1 | 16:40:21.748 | 2 | 16:40:50.836 | 3 | 16:40:50.905 | POSTED |
| H7311539 | 10808425 | 0706-04 | LAST\_GASP | 16:40:15.024 | 16:40:21.378 | 1 | 16:40:21.915 | 2 | 16:40:51.840 | 3 | 16:40:51.942 | POSTED |
| H7311549 | 10808000 | 0706-04 | LAST\_GASP | 16:40:14.130 | 16:40:21.520 | 1 | 16:40:22.026 | 2 | 16:40:52.676 | 3 | 16:40:52.735 | POSTED |
| H7311555 | 10808025 | 0706-04 | LAST\_GASP | 16:40:14.755 | 16:40:21.559 | 1 | 16:40:22.092 | 2 | 16:40:53.064 | 3 | 16:40:53.110 | POSTED |
| H7311608 | 10807600 | 0706-04 | LAST\_GASP | 16:40:15.518 | 16:40:22.299 | 1 | 16:40:22.681 | 2 | 16:40:56.151 | 3 | 16:40:56.269 | POSTED |
| H7311618 | 10807750 | 0706-04 | LAST\_GASP | 16:40:15.056 | 16:40:22.389 | 1 | 16:40:22.792 | 2 | 16:40:56.891 | 3 | 16:40:56.947 | POSTED |
| H7311621 | 10811650 | 0706-06 | MOMENTARY | 16:39:55.668 | 16:40:22.410 | 1 | 16:40:22.826 | 2 | 16:40:57.062 | 4 | 16:40:57.094 | POSTED |

… (13,728 more rows in the original file)

## storm\_2025-07-29\_operations.xlsx

[Open the file](inputs/storm_2025-07-29_operations.xlsx) · Excel workbook, 85 KB

**Sheet: Read me**

| Storm | 29 July 2025, west to east, Level 2 by the count at midnight |
|---|---|
| Put together by | Raul Dominguez, from the head-end and application logs, August 2025 |
| Incidents | From the outage management system after the cause codes were cleaned up. Same layout as the planning storms. |
| Head end by minute | Sent: messages passed to the topic during the minute, counting every send. Waiting: messages in the outbound queue at the end of the minute. |
| Application by minute | Completed: messages the workers finished in the minute, whatever the result. Average busy: workers occupied, averaged over the minute. |
| Partitions by minute | Waiting: messages in the partition not yet started, at the end of the minute. Oldest (s): time since the oldest of them was sent. Minutes with nothing waiting and nothing completed are left out. |
| Times | Local. The minute label is the start of the minute. |
| Message sample | Separate file. Every send of every message from meters whose number ends 00, 25, 50 or 75. busy\_at\_start is the number of workers occupied when this one was started, itself included. |

**Sheet: Incidents**

| Incident | Start | Restored | District | Substation | Feeder | Device operated | Type | Meters affected |
|---|---|---|---|---|---|---|---|---|
| 25-41207 | 2025-07-29 16:39 |   | Watertown | 0132 | 0132-05 | Feeder breaker | Momentary | 1977 |
| 25-41208 | 2025-07-29 16:39 |   | Watertown | 0706 | 0706-06 | Recloser | Momentary | 1162 |
| 25-41209 | 2025-07-29 16:40 | 2025-07-29 17:56 | Watertown | 0706 | 0706-04 | Recloser | Sustained | 1074 |
| 25-41210 | 2025-07-29 16:40 | 2025-07-29 19:07 | Watertown | 0128 | 0128-04 | Feeder breaker | Sustained | 1049 |
| 25-41211 | 2025-07-29 16:40 | 2025-07-29 19:38 | Watertown | 0348 | 0348-01 | Fuse | Sustained | 130 |
| 25-41212 | 2025-07-29 16:40 |   | Watertown | 0885 | 0885-04 | Feeder breaker | Momentary | 954 |
| 25-41213 | 2025-07-29 16:41 |   | Watertown | 0872 | 0872-06 | Recloser | Momentary | 407 |
| 25-41214 | 2025-07-29 16:41 | 2025-07-30 08:58 | Watertown | 0872 | 0872-01 | Recloser | Sustained | 330 |
| 25-41215 | 2025-07-29 16:42 | 2025-07-29 17:57 | Watertown | 0892 | 0892-05 | Recloser | Sustained | 463 |
| 25-41216 | 2025-07-29 16:43 |   | Watertown | 0885 | 0885-04 | Recloser | Momentary | 623 |
| 25-41217 | 2025-07-29 16:43 | 2025-07-29 19:45 | Watertown | 0608 | 0608-02 | Fuse | Sustained | 53 |
| 25-41218 | 2025-07-29 16:43 |   | Watertown | 0132 | 0132-07 | Feeder breaker | Momentary | 1008 |
| 25-41219 | 2025-07-29 16:46 | 2025-07-29 23:59 | Watertown | 0608 | 0608-04 | Fuse | Sustained | 28 |
| 25-41220 | 2025-07-29 16:47 |   | Watertown | 0885 | 0885-06 | Recloser | Momentary | 1133 |
| 25-41221 | 2025-07-29 16:47 | 2025-07-31 06:04 | Oconomowoc | 0118 | 0118-10 | Fuse | Sustained | 43 |
| 25-41222 | 2025-07-29 16:47 |   | Watertown | 0132 | 0132-04 | Feeder breaker | Momentary | 993 |
| 25-41223 | 2025-07-29 16:47 |   | Watertown | 0608 | 0608-05 | Feeder breaker | Momentary | 990 |
| 25-41224 | 2025-07-29 16:47 | 2025-07-29 20:45 | Oconomowoc | 0488 | 0488-02 | Feeder breaker | Sustained | 1785 |
| 25-41225 | 2025-07-29 16:48 | 2025-07-30 09:52 | Oconomowoc | 0640 | 0640-07 | Fuse | Sustained | 140 |
| 25-41226 | 2025-07-29 16:48 | 2025-07-29 20:16 | Watertown | 0706 | 0706-02 | Fuse | Sustained | 86 |
| 25-41227 | 2025-07-29 16:48 |   | Oconomowoc | 0957 | 0957-10 | Feeder breaker | Momentary | 873 |
| 25-41228 | 2025-07-29 16:48 | 2025-07-30 07:24 | Oconomowoc | 0320 | 0320-04 | Fuse | Sustained | 176 |
| 25-41229 | 2025-07-29 16:48 | 2025-07-30 00:24 | Oconomowoc | 0217 | 0217-01 | Fuse | Sustained | 113 |
| 25-41230 | 2025-07-29 16:48 |   | Watertown | 0230 | 0230-02 | Feeder breaker | Momentary | 801 |
| 25-41231 | 2025-07-29 16:49 |   | Watertown | 0381 | 0381-01 | Recloser | Momentary | 761 |
| 25-41232 | 2025-07-29 16:49 | 2025-07-29 21:42 | Watertown | 0132 | 0132-03 | Fuse | Sustained | 185 |
| 25-41233 | 2025-07-29 16:49 | 2025-07-29 22:59 | Watertown | 0230 | 0230-03 | Recloser | Sustained | 755 |
| 25-41234 | 2025-07-29 16:50 |   | Watertown | 0230 | 0230-04 | Feeder breaker | Momentary | 620 |
| 25-41235 | 2025-07-29 16:50 | 2025-07-30 00:40 | Oconomowoc | 0118 | 0118-04 | Fuse | Sustained | 20 |
| 25-41236 | 2025-07-29 16:50 | 2025-07-29 21:38 | Oconomowoc | 0957 | 0957-05 | Fuse | Sustained | 69 |
| 25-41237 | 2025-07-29 16:51 | 2025-07-29 18:52 | Watertown | 0230 | 0230-01 | Feeder breaker | Sustained | 1909 |
| 25-41238 | 2025-07-29 16:51 | 2025-07-30 13:37 | Watertown | 0943 | 0943-06 | Fuse | Sustained | 67 |
| 25-41239 | 2025-07-29 16:51 | 2025-07-30 03:26 | Watertown | 0943 | 0943-02 | Fuse | Sustained | 184 |
| 25-41240 | 2025-07-29 16:51 | 2025-07-29 21:01 | Watertown | 0278 | 0278-03 | Fuse | Sustained | 95 |
| 25-41241 | 2025-07-29 16:51 | 2025-07-29 23:04 | Oconomowoc | 0957 | 0957-09 | Recloser | Sustained | 488 |
| 25-41242 | 2025-07-29 16:51 | 2025-07-29 20:46 | Watertown | 0822 | 0822-05 | Fuse | Sustained | 32 |
| 25-41243 | 2025-07-29 16:52 |   | Watertown | 0608 | 0608-05 | Feeder breaker | Momentary | 990 |
| 25-41244 | 2025-07-29 16:52 | 2025-07-29 22:32 | Oconomowoc | 0991 | 0991-08 | Fuse | Sustained | 189 |
| 25-41245 | 2025-07-29 16:52 | 2025-07-29 19:38 | Watertown | 0381 | 0381-04 | Feeder breaker | Sustained | 695 |
| 25-41246 | 2025-07-29 16:52 | 2025-07-29 21:59 | Oconomowoc | 0320 | 0320-04 | Fuse | Sustained | 142 |
| 25-41247 | 2025-07-29 16:53 | 2025-07-29 18:07 | Oconomowoc | 0991 | 0991-08 | Fuse | Sustained | 177 |
| 25-41248 | 2025-07-29 16:53 | 2025-07-29 20:51 | Oconomowoc | 0449 | 0449-05 | Recloser | Sustained | 405 |
| 25-41249 | 2025-07-29 16:53 | 2025-07-29 18:49 | Watertown | 0608 | 0608-02 | Feeder breaker | Sustained | 2388 |
| 25-41250 | 2025-07-29 16:54 | 2025-07-29 22:39 | Oconomowoc | 0897 | 0897-01 | Fuse | Sustained | 179 |
| 25-41251 | 2025-07-29 16:54 | 2025-07-29 23:38 | Oconomowoc | 0414 | 0414-04 | Fuse | Sustained | 63 |
| 25-41252 | 2025-07-29 16:55 |   | Watertown | 0822 | 0822-05 | Recloser | Momentary | 268 |
| 25-41253 | 2025-07-29 16:55 | 2025-07-29 17:29 | Oconomowoc | 0488 | 0488-06 | Recloser | Sustained | 441 |
| 25-41254 | 2025-07-29 16:56 |   | Oconomowoc | 0153 | 0153-03 | Feeder breaker | Momentary | 1793 |
| 25-41255 | 2025-07-29 16:56 |   | Oconomowoc | 0325 | 0325-03 | Recloser | Momentary | 325 |
| 25-41256 | 2025-07-29 16:56 |   | Oconomowoc | 0217 | 0217-02 | Recloser | Momentary | 627 |
| 25-41257 | 2025-07-29 16:56 | 2025-07-30 01:09 | Oconomowoc | 0118 | 0118-10 | Fuse | Sustained | 32 |
| 25-41258 | 2025-07-29 16:57 | 2025-07-29 20:52 | Oconomowoc | 0991 | 0991-10 | Fuse | Sustained | 94 |
| 25-41259 | 2025-07-29 16:57 | 2025-07-30 02:54 | Oconomowoc | 0333 | 0333-02 | Fuse | Sustained | 161 |
| 25-41260 | 2025-07-29 16:57 | 2025-07-29 21:52 | Oconomowoc | 0118 | 0118-06 | Feeder breaker | Sustained | 1030 |
| 25-41261 | 2025-07-29 16:58 |   | Oconomowoc | 0528 | 0528-07 | Recloser | Momentary | 490 |
| 25-41262 | 2025-07-29 16:58 | 2025-07-30 02:20 | Waukesha | 0601 | 0601-03 | Fuse | Sustained | 49 |
| 25-41263 | 2025-07-29 16:58 | 2025-07-29 18:18 | Oconomowoc | 0333 | 0333-03 | Recloser | Sustained | 713 |
| 25-41264 | 2025-07-29 16:59 | 2025-07-30 06:15 | Watertown | 0132 | 0132-05 | Recloser | Sustained | 425 |
| 25-41265 | 2025-07-29 16:59 |   | Waukesha | 0419 | 0419-02 | Feeder breaker | Momentary | 2650 |

… (485 more rows in the original file)

**Sheet: Head end by minute**

| Minute | Sent | Waiting |
|---|---|---|
| 2025-07-29 16:00 | 0 | 0 |
| 2025-07-29 16:01 | 0 | 0 |
| 2025-07-29 16:02 | 0 | 0 |
| 2025-07-29 16:03 | 0 | 0 |
| 2025-07-29 16:04 | 0 | 0 |
| 2025-07-29 16:05 | 0 | 0 |
| 2025-07-29 16:06 | 0 | 0 |
| 2025-07-29 16:07 | 0 | 0 |
| 2025-07-29 16:08 | 0 | 0 |
| 2025-07-29 16:09 | 0 | 0 |
| 2025-07-29 16:10 | 0 | 0 |
| 2025-07-29 16:11 | 0 | 0 |
| 2025-07-29 16:12 | 0 | 0 |
| 2025-07-29 16:13 | 0 | 0 |
| 2025-07-29 16:14 | 0 | 0 |
| 2025-07-29 16:15 | 0 | 0 |
| 2025-07-29 16:16 | 0 | 0 |
| 2025-07-29 16:17 | 0 | 0 |
| 2025-07-29 16:18 | 0 | 0 |
| 2025-07-29 16:19 | 0 | 0 |
| 2025-07-29 16:20 | 0 | 0 |
| 2025-07-29 16:21 | 0 | 0 |
| 2025-07-29 16:22 | 0 | 0 |
| 2025-07-29 16:23 | 0 | 0 |
| 2025-07-29 16:24 | 0 | 0 |
| 2025-07-29 16:25 | 0 | 0 |
| 2025-07-29 16:26 | 0 | 0 |
| 2025-07-29 16:27 | 0 | 0 |
| 2025-07-29 16:28 | 0 | 0 |
| 2025-07-29 16:29 | 0 | 0 |
| 2025-07-29 16:30 | 0 | 0 |
| 2025-07-29 16:31 | 0 | 0 |
| 2025-07-29 16:32 | 0 | 0 |
| 2025-07-29 16:33 | 0 | 0 |
| 2025-07-29 16:34 | 0 | 0 |
| 2025-07-29 16:35 | 0 | 0 |
| 2025-07-29 16:36 | 0 | 0 |
| 2025-07-29 16:37 | 0 | 0 |
| 2025-07-29 16:38 | 0 | 0 |
| 2025-07-29 16:39 | 409 | 0 |
| 2025-07-29 16:40 | 2896 | 0 |
| 2025-07-29 16:41 | 939 | 0 |
| 2025-07-29 16:42 | 320 | 0 |
| 2025-07-29 16:43 | 361 | 0 |
| 2025-07-29 16:44 | 611 | 0 |
| 2025-07-29 16:45 | 18 | 0 |
| 2025-07-29 16:46 | 23 | 0 |
| 2025-07-29 16:47 | 751 | 23 |
| 2025-07-29 16:48 | 2745 | 0 |
| 2025-07-29 16:49 | 1686 | 0 |
| 2025-07-29 16:50 | 214 | 0 |
| 2025-07-29 16:51 | 2201 | 0 |
| 2025-07-29 16:52 | 1068 | 0 |
| 2025-07-29 16:53 | 1271 | 295 |
| 2025-07-29 16:54 | 1367 | 0 |
| 2025-07-29 16:55 | 222 | 0 |
| 2025-07-29 16:56 | 1544 | 0 |
| 2025-07-29 16:57 | 427 | 0 |
| 2025-07-29 16:58 | 1344 | 0 |

… (421 more rows in the original file)

**Sheet: Application by minute**

| Minute | Completed | Average busy |
|---|---|---|
| 2025-07-29 16:00 | 0 | 0 |
| 2025-07-29 16:01 | 0 | 0 |
| 2025-07-29 16:02 | 0 | 0 |
| 2025-07-29 16:03 | 0 | 0 |
| 2025-07-29 16:04 | 0 | 0 |
| 2025-07-29 16:05 | 0 | 0 |
| 2025-07-29 16:06 | 0 | 0 |
| 2025-07-29 16:07 | 0 | 0 |
| 2025-07-29 16:08 | 0 | 0 |
| 2025-07-29 16:09 | 0 | 0 |
| 2025-07-29 16:10 | 0 | 0 |
| 2025-07-29 16:11 | 0 | 0 |
| 2025-07-29 16:12 | 0 | 0 |
| 2025-07-29 16:13 | 0 | 0 |
| 2025-07-29 16:14 | 0 | 0 |
| 2025-07-29 16:15 | 0 | 0 |
| 2025-07-29 16:16 | 0 | 0 |
| 2025-07-29 16:17 | 0 | 0 |
| 2025-07-29 16:18 | 0 | 0 |
| 2025-07-29 16:19 | 0 | 0 |
| 2025-07-29 16:20 | 0 | 0 |
| 2025-07-29 16:21 | 0 | 0 |
| 2025-07-29 16:22 | 0 | 0 |
| 2025-07-29 16:23 | 0 | 0 |
| 2025-07-29 16:24 | 0 | 0 |
| 2025-07-29 16:25 | 0 | 0 |
| 2025-07-29 16:26 | 0 | 0 |
| 2025-07-29 16:27 | 0 | 0 |
| 2025-07-29 16:28 | 0 | 0 |
| 2025-07-29 16:29 | 0 | 0 |
| 2025-07-29 16:30 | 0 | 0 |
| 2025-07-29 16:31 | 0 | 0 |
| 2025-07-29 16:32 | 0 | 0 |
| 2025-07-29 16:33 | 0 | 0 |
| 2025-07-29 16:34 | 0 | 0 |
| 2025-07-29 16:35 | 0 | 0 |
| 2025-07-29 16:36 | 0 | 0 |
| 2025-07-29 16:37 | 0 | 0 |
| 2025-07-29 16:38 | 0 | 0 |
| 2025-07-29 16:39 | 204 | 0.24 |
| 2025-07-29 16:40 | 2120 | 2.59 |
| 2025-07-29 16:41 | 1920 | 2.34 |
| 2025-07-29 16:42 | 228 | 0.28 |
| 2025-07-29 16:43 | 448 | 0.53 |
| 2025-07-29 16:44 | 616 | 0.71 |
| 2025-07-29 16:45 | 18 | 0.02 |
| 2025-07-29 16:46 | 23 | 0.03 |
| 2025-07-29 16:47 | 657 | 0.79 |
| 2025-07-29 16:48 | 2249 | 2.7 |
| 2025-07-29 16:49 | 2028 | 2.35 |
| 2025-07-29 16:50 | 461 | 0.56 |
| 2025-07-29 16:51 | 1209 | 1.41 |
| 2025-07-29 16:52 | 1655 | 1.96 |
| 2025-07-29 16:53 | 1201 | 1.43 |
| 2025-07-29 16:54 | 1037 | 1.21 |
| 2025-07-29 16:55 | 953 | 1.09 |
| 2025-07-29 16:56 | 1383 | 1.61 |
| 2025-07-29 16:57 | 633 | 0.75 |
| 2025-07-29 16:58 | 1174 | 1.37 |

… (421 more rows in the original file)

**Sheet: Partitions by minute**

| Minute | Partition | Completed | Waiting | Oldest (s) |
|---|---|---|---|---|
| 2025-07-29 16:39 | 2 | 1 | 0 | 0 |
| 2025-07-29 16:39 | 10 | 203 | 204 | 6 |
| 2025-07-29 16:40 | 2 | 754 | 632 | 37 |
| 2025-07-29 16:40 | 5 | 444 | 327 | 24 |
| 2025-07-29 16:40 | 10 | 823 | 17 | 14 |
| 2025-07-29 16:40 | 13 | 99 | 1 | 0 |
| 2025-07-29 16:41 | 1 | 421 | 0 | 0 |
| 2025-07-29 16:41 | 2 | 657 | 0 | 0 |
| 2025-07-29 16:41 | 5 | 346 | 0 | 0 |
| 2025-07-29 16:41 | 10 | 26 | 0 | 0 |
| 2025-07-29 16:41 | 13 | 470 | 0 | 0 |
| 2025-07-29 16:42 | 1 | 34 | 0 | 0 |
| 2025-07-29 16:42 | 13 | 19 | 0 | 0 |
| 2025-07-29 16:42 | 15 | 175 | 91 | 6 |
| 2025-07-29 16:43 | 2 | 40 | 0 | 0 |
| 2025-07-29 16:43 | 10 | 28 | 0 | 0 |
| 2025-07-29 16:43 | 13 | 216 | 3 | 0 |
| 2025-07-29 16:43 | 15 | 164 | 0 | 0 |
| 2025-07-29 16:44 | 2 | 1 | 0 | 0 |
| 2025-07-29 16:44 | 10 | 495 | 0 | 0 |
| 2025-07-29 16:44 | 13 | 120 | 0 | 0 |
| 2025-07-29 16:45 | 10 | 18 | 0 | 0 |
| 2025-07-29 16:46 | 2 | 23 | 0 | 0 |
| 2025-07-29 16:47 | 2 | 2 | 0 | 0 |
| 2025-07-29 16:47 | 4 | 28 | 87 | 1 |
| 2025-07-29 16:47 | 6 | 26 | 0 | 0 |
| 2025-07-29 16:47 | 10 | 78 | 5 | 0 |
| 2025-07-29 16:47 | 13 | 523 | 0 | 0 |
| 2025-07-29 16:48 | 2 | 540 | 0 | 0 |
| 2025-07-29 16:48 | 4 | 824 | 558 | 49 |
| 2025-07-29 16:48 | 6 | 2 | 0 | 0 |
| 2025-07-29 16:48 | 9 | 125 | 0 | 0 |
| 2025-07-29 16:48 | 10 | 418 | 0 | 0 |
| 2025-07-29 16:48 | 11 | 226 | 30 | 2 |
| 2025-07-29 16:48 | 13 | 55 | 0 | 0 |
| 2025-07-29 16:48 | 14 | 59 | 0 | 0 |
| 2025-07-29 16:49 | 2 | 16 | 0 | 0 |
| 2025-07-29 16:49 | 4 | 562 | 0 | 0 |
| 2025-07-29 16:49 | 5 | 351 | 0 | 0 |
| 2025-07-29 16:49 | 9 | 9 | 0 | 0 |
| 2025-07-29 16:49 | 10 | 142 | 0 | 0 |
| 2025-07-29 16:49 | 11 | 241 | 0 | 0 |
| 2025-07-29 16:49 | 13 | 2 | 0 | 0 |
| 2025-07-29 16:49 | 14 | 11 | 0 | 0 |
| 2025-07-29 16:49 | 15 | 694 | 247 | 19 |
| 2025-07-29 16:50 | 5 | 40 | 0 | 0 |
| 2025-07-29 16:50 | 6 | 7 | 0 | 0 |
| 2025-07-29 16:50 | 10 | 2 | 0 | 0 |
| 2025-07-29 16:50 | 11 | 16 | 0 | 0 |
| 2025-07-29 16:50 | 15 | 396 | 0 | 0 |
| 2025-07-29 16:51 | 3 | 177 | 0 | 0 |
| 2025-07-29 16:51 | 4 | 15 | 0 | 0 |
| 2025-07-29 16:51 | 5 | 1 | 0 | 0 |
| 2025-07-29 16:51 | 6 | 8 | 0 | 0 |
| 2025-07-29 16:51 | 9 | 60 | 0 | 0 |
| 2025-07-29 16:51 | 11 | 272 | 80 | 8 |
| 2025-07-29 16:51 | 15 | 676 | 911 | 28 |
| 2025-07-29 16:52 | 2 | 303 | 135 | 8 |
| 2025-07-29 16:52 | 3 | 5 | 0 | 0 |

… (1,401 more rows in the original file)
