# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## capability.sqlite

[Open the file](output/capability.sqlite) · SQLite database, 5.2 MB

**Table: source\_file** (12 rows)

| file | sha256 | table\_name | rows\_loaded |
|---|---|---|---|
| CHANGELOG.md | d568b18600b2b5771d0fe6b224a64bf3b9e58f84b6df88a36cab2a99b36098ce | release\_note | 15 |
| README\_exports.txt | 8bc6165822bc3a7ffcdc4981f2e58e4a3a5646c3c8d242c77f3f87097c3b7633 |   |   |
| Schedule\_B\_Service\_Requirements.pdf | f0f00963208f1589124b656a225f429bd72df8a73b3e68da0c5e39d2a2f72e80 |   |   |
| alarm\_log.csv | 4f0c2f9f5c7bc9440dfb04913ed3d175d6c8d8f413615e7a617f5ada77772a11 | alarm\_message | 11757 |
| dial\_attempts.csv | db332acc2ecc6f4ebeb7d9a0ba1796f4cf144bc5c7a49951ae5edd7e14157c88 | dial\_attempt | 6836 |
| dispatcher.yaml | 5a86f2773fb4a8babbc5c71a45d4d9e47d07bdec73be3967b1208f2242054386 | setting | 21 |
| farms.csv | 95cb32c80827b19b4a6a02c711e61799224e0a681a5516850443988fab1522f6 | farm | 641 |
| harpers\_ford\_growers.xlsx | 9b67ce79d70f6ab4791db0fdf183fef3b8f21a5ec760b6602cbcbcbf00071736 | prospect\_farm | 398 |
| houses.csv | e15a29e27f6d829d877b9a2e9483be082207b56db425b70d307ded0f1f28b8e6 | house | 1407 |
| loadtest\_2026-09-17.csv | b65d1673322d538dd1132ea66cbc21519aef402bc6e2ef29ac9dbd49d38b8d2c | loadtest\_call | 400 |
| loadtest\_2026-09-17\_summary.txt | 700efa3ef4fb7f3f8fd2795a3fb84611cec60dc56be03d1c569cf6b8daaafa4b |   |   |
| trunk\_cdr.csv | ea2bc56094130621304cdf8810433e042f6e6fd23487e1f0509d8686421a22e7 | trunk\_call | 4483 |

**Table: utc\_offset** (35 rows)

| from\_utc | to\_utc | offset\_h |
|---|---|---|
| 2014-01-01 00:00:00 | 2014-03-09 07:00:00 | -5 |
| 2014-03-09 07:00:00 | 2014-11-02 06:00:00 | -4 |
| 2014-11-02 06:00:00 | 2015-03-08 07:00:00 | -5 |
| 2015-03-08 07:00:00 | 2015-11-01 06:00:00 | -4 |
| 2015-11-01 06:00:00 | 2016-03-13 07:00:00 | -5 |
| 2016-03-13 07:00:00 | 2016-11-06 06:00:00 | -4 |
| 2016-11-06 06:00:00 | 2017-03-12 07:00:00 | -5 |
| 2017-03-12 07:00:00 | 2017-11-05 06:00:00 | -4 |
| 2017-11-05 06:00:00 | 2018-03-11 07:00:00 | -5 |
| 2018-03-11 07:00:00 | 2018-11-04 06:00:00 | -4 |
| 2018-11-04 06:00:00 | 2019-03-10 07:00:00 | -5 |
| 2019-03-10 07:00:00 | 2019-11-03 06:00:00 | -4 |
| 2019-11-03 06:00:00 | 2020-03-08 07:00:00 | -5 |
| 2020-03-08 07:00:00 | 2020-11-01 06:00:00 | -4 |
| 2020-11-01 06:00:00 | 2021-03-14 07:00:00 | -5 |

… (20 more rows in the original file)

**Table: setting** (21 rows)

| key | value |
|---|---|
| ingest.dedupe\_key | controller\_id,boot,seq |
| ingest.coalesce\_s | 20 |
| dispatch.poll\_interval\_s | 5 |
| dispatch.queue | fifo |
| dispatch.max\_calls | 48 |
| dispatch.order | contact\_1,contact\_2,contact\_3 |
| dispatch.passes | 2 |
| dispatch.next\_contact\_wait\_s | 30 |
| dispatch.setup\_retry\_s | 20 |
| dispatch.stop\_on | ack,incident\_closed |
| call.ring\_timeout\_s | 25 |
| call.message | alarm\_v4.wav |
| call.message\_plays | 2 |
| call.digit\_wait\_s | 10 |
| call.ack\_digit | 1 |

… (6 more rows in the original file)

**Table: release\_note** (15 rows)

| release | released\_on | who | note |
|---|---|---|---|
| r54 | 2026-09-08 | Noah | Support desk screen: sort by farm, show phone list. No change to calling. |
| r54 | 2026-09-08 | Noah | Load test harness added under \`tools/loadgen\`. |
| r53 | 2026-07-28 | Kavita | Grower portal: password reset, house nicknames. |
| r53 | 2026-07-28 | Kavita | OS patches on roost-app-1. |
| r52 | 2026-06-09 | Noah | New voice message \`alarm\_v4.wav\`, 26 s. Replaces \`alarm\_v3.wav\`, 38 s. Live from 08:00. |
| r52 | 2026-06-09 | Noah | Message still plays twice. |
| r51 | 2026-05-12 | Kavita | Gateway certificate renewal. |
| r51 | 2026-05-12 | Kavita | Portal: export to CSV for growers. |
| r49 | 2026-04-14 | Noah | WATER alarms now use the same call list as the other kinds. |
| r47 | 2026-03-24 | Noah | Voice moved off the old PRI to the SIP trunk (group WIREGRASS-RAL-01). Cut over at 06:00. |
| r47 | 2026-03-24 | Noah | \`max\_calls\` 24 -&gt; 48. |
| r47 | 2026-03-24 | Noah | Desk phones use the same trunk group for outbound. |
| r44 | 2026-01-13 | Kavita | Gateway: controllers get a faster reply, fewer resends. |
| r41 | 2025-11-18 | Noah | \`max\_calls\` 16 -&gt; 24. Live from 09:00. |
| r39 | 2025-09-30 | Noah | Purge job writes a row count to the log. Retention unchanged. |

**Table: farm** (641 rows)

| farm\_id | farm\_name | county | premises\_id | type | status | enrolled\_on |
|---|---|---|---|---|---|---|
| WF1004 | Barefoot Farms 2 | Robeson | 00EQ3DL | swine | cancelled | 2015-04-18 |
| WF1009 | Phillips Farm | Randolph | 00GF37X | swine | active | 2024-04-11 |
| WF1011 | Kidd Farms 1 | Robeson | 00SFQWN | swine | cancelled | 2015-10-31 |
| WF1014 | Phillips Farm 2 | Bladen | 00FBWLQ | swine | active | 2015-12-25 |
| WF1016 | Beal &amp; Sons | Duplin | 00N4M9A | swine | active | 2016-09-27 |
| WF1019 | Boone Poultry Road | Sampson | 00P56LW | turkey | active | 2014-03-11 |
| WF1024 | Deaton Farm 1 | Duplin | 00Q7BH3 | swine | active | 2017-01-25 |
| WF1025 | Brewer Family Farm East | Duplin | 00AZ4BT | turkey | active | 2025-03-19 |
| WF1030 | Ritter Family Farm | Wayne | 005PQFV | layer | active | 2014-08-18 |
| WF1032 | Maness Hog Farm 2 | Bladen | 00STE8W | broiler | cancelled | 2017-05-08 |
| WF1036 | Ritter Nursery 2 | Lenoir | 0063UWK | turkey | active | 2018-01-24 |
| WF1038 | Dowdy &amp; Sons | Sampson | 00JAT8P | turkey | active | 2021-07-26 |
| WF1041 | Cheek &amp; Sons | Greene | 0062FCR | broiler | active | 2017-10-23 |
| WF1044 | Locklear &amp; Sons | Lenoir | 00GDPAB | layer | active | 2015-05-08 |
| WF1046 | Phillips Farm East | Duplin | 007SQFE | swine | active | 2019-05-20 |

… (626 more rows in the original file)

**Table: farm\_contact** (1,699 rows)

| farm\_id | contact\_no | name | phone |
|---|---|---|---|
| WF1004 | 1 | Roy Barefoot | 919-555-2223 |
| WF1004 | 2 | Kelly Britt | 252-555-8167 |
| WF1004 | 3 | Thomas Lee | 910-555-6617 |
| WF1009 | 1 | Brenda Phillips | 252-555-1555 |
| WF1009 | 2 | Dale Best | 919-555-7641 |
| WF1009 | 3 | Jorge Honeycutt | 336-555-8657 |
| WF1011 | 1 | Carlton Kidd | 910-555-6936 |
| WF1011 | 2 | Alton Dunn | 910-555-8832 |
| WF1011 | 3 | Roy Faircloth | 336-555-8913 |
| WF1014 | 1 | Dwight Phillips | 252-555-8717 |
| WF1014 | 2 | Carla Kornegay | 910-555-3498 |
| WF1014 | 3 | Alton Tart | 336-555-1206 |
| WF1016 | 1 | Tri-County Swine Mgmt on-call | 910-555-1967 |
| WF1016 | 2 | Roger Maness | 919-555-9602 |
| WF1016 | 3 | Clifton Hancock | 336-555-3431 |

… (1,684 more rows in the original file)

**Table: house** (1,407 rows)

| controller\_id | farm\_id | house\_no | model | link | power\_delay\_s | other\_delay\_s | heartbeat\_min |
|---|---|---|---|---|---|---|---|
| C70113 | WF1004 | 1 | AV-2 | wired | 60 | 60 | 5 |
| C70116 | WF1009 | 1 | AV-2 | wired | 30 | 60 | 5 |
| C70120 | WF1009 | 2 | AV-3 | wired | 30 | 30 | 5 |
| C70122 | WF1009 | 3 | KT-100 | wired | 30 | 30 | 5 |
| C70124 | WF1011 | 1 | KT-100 | wired | 30 | 30 | 5 |
| C70126 | WF1011 | 2 | AV-2 | wired | 30 | 60 | 5 |
| C70128 | WF1014 | 1 | AV-2 | wired | 60 | 60 | 5 |
| C70129 | WF1016 | 1 | KT-100 | wired | 60 | 60 | 5 |
| C70131 | WF1016 | 2 | AV-2 | wired | 60 | 30 | 5 |
| C70135 | WF1016 | 3 | AV-2 | wired | 60 | 30 | 5 |
| C70136 | WF1016 | 4 | KT-100 | wired | 60 | 60 | 5 |
| C70138 | WF1019 | 1 | KT-100 | cell | 30 | 30 | 5 |
| C70140 | WF1019 | 2 | KT-100 | cell | 30 | 60 | 5 |
| C70142 | WF1024 | 1 | AV-3 | cell | 30 | 30 | 5 |
| C70145 | WF1024 | 2 | KT-100 | cell | 30 | 60 | 5 |

… (1,392 more rows in the original file)

**Table: alarm\_message** (11,757 rows)

| log\_id | received\_at | controller\_id | boot | seq | msg | kind | raised\_at | raised\_at\_as\_logged | incident\_id | is\_resend |
|---|---|---|---|---|---|---|---|---|---|---|
| 2210458 | 2025-09-07 15:06:27 | C70157 | 3 | 1 | ALARM | POWER | 2025-09-07 15:06:25 | 2025-09-07T15:06:25Z | 48212 | 0 |
| 2210459 | 2025-09-07 16:09:07 | C70157 | 3 | 2 | CLEAR | POWER | 2025-09-07 16:09:04 | 2025-09-07T16:09:04Z | 48212 | 0 |
| 2210460 | 2025-09-07 16:38:29 | C72853 | 5 | 152 | ALARM | HITEMP | 2025-09-07 16:38:28 | 2025-09-07T16:38:28Z | 48213 | 0 |
| 2210461 | 2025-09-07 17:03:11 | C72853 | 5 | 153 | CLEAR | HITEMP | 2025-09-07 17:03:08 | 2025-09-07T17:03:08Z | 48213 | 0 |
| 2210462 | 2025-09-07 23:58:08 | C70817 | 4 | 1 | ALARM | POWER | 2025-09-07 23:58:06 | 2025-09-07T23:58:06Z | 48214 | 0 |
| 2210463 | 2025-09-07 23:58:36 | C70817 | 4 | 2 | CLEAR | POWER | 2025-09-07 23:58:35 | 2025-09-07T23:58:35Z | 48214 | 0 |
| 2210464 | 2025-09-08 01:38:23 | C70424 | 7 | 23 | ALARM | VENT | 2025-09-08 01:38:20 | 2025-09-08T01:38:20Z | 48215 | 0 |
| 2210465 | 2025-09-08 01:58:05 | C70424 | 7 | 24 | CLEAR | VENT | 2025-09-08 01:58:03 | 2025-09-08T01:58:03Z | 48215 | 0 |
| 2210466 | 2025-09-08 07:33:50 | C72813 | 7 | 13 | ALARM | VENT | 2025-09-08 07:33:41 | 2025-09-08T07:33:41Z | 48216 | 0 |
| 2210467 | 2025-09-08 07:37:55 | C72813 | 7 | 14 | CLEAR | VENT | 2025-09-08 07:37:45 | 2025-09-08T07:37:45Z | 48216 | 0 |
| 2210468 | 2025-09-08 07:55:13 | C71920 | 8 | 1 | ALARM | POWER | 2025-09-08 07:55:11 | 2025-09-08T07:55:11Z | 48217 | 0 |
| 2210469 | 2025-09-08 08:32:43 | C71920 | 8 | 2 | CLEAR | POWER | 2025-09-08 08:32:42 | 2025-09-08T08:32:42Z | 48217 | 0 |
| 2210470 | 2025-09-08 10:11:01 | C73192 | 9 | 18 | ALARM | HITEMP | 2025-09-08 10:10:50 | 2025-09-08T10:10:50Z | 48218 | 0 |
| 2210471 | 2025-09-08 10:17:31 | C73192 | 9 | 19 | CLEAR | HITEMP | 2025-09-08 10:17:23 | 2025-09-08T10:17:23Z | 48218 | 0 |
| 2210472 | 2025-09-08 12:40:07 | C70567 | 9 | 5 | ALARM | WATER | 2025-09-08 12:40:06 | 2025-09-08T12:40:06Z | 48219 | 0 |

… (11,742 more rows in the original file)

**Table: dial\_attempt** (6,836 rows)

| call\_ref | incident\_id | farm\_id | contact\_no | pass\_no | phone | queued\_at | started\_at | outcome | ack\_at | queued\_at\_local | started\_at\_local | ack\_at\_local |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W311901 | 48212 | WF1030 | 1 | 1 | 252-555-6702 | 2025-09-07 15:06:47 | 2025-09-07 15:06:50 | NO\_ANSWER |   | 2025-09-07 11:06:47 | 2025-09-07 11:06:50 |   |
| W311902 | 48212 | WF1030 | 2 | 1 | 252-555-5376 | 2025-09-07 15:07:50 | 2025-09-07 15:07:50 | NO\_ACK |   | 2025-09-07 11:07:50 | 2025-09-07 11:07:50 |   |
| W311903 | 48212 | WF1030 | 3 | 1 | 910-555-3009 | 2025-09-07 15:10:19 | 2025-09-07 15:10:20 | NO\_ACK |   | 2025-09-07 11:10:19 | 2025-09-07 11:10:20 |   |
| W311904 | 48212 | WF1030 | 1 | 2 | 252-555-6702 | 2025-09-07 15:11:20 | 2025-09-07 15:11:20 | BUSY |   | 2025-09-07 11:11:20 | 2025-09-07 11:11:20 |   |
| W311905 | 48212 | WF1030 | 2 | 2 | 252-555-5376 | 2025-09-07 15:11:55 | 2025-09-07 15:11:55 | NO\_ACK |   | 2025-09-07 11:11:55 | 2025-09-07 11:11:55 |   |
| W311906 | 48212 | WF1030 | 3 | 2 | 910-555-3009 | 2025-09-07 15:14:28 | 2025-09-07 15:14:30 | NO\_ACK |   | 2025-09-07 11:14:28 | 2025-09-07 11:14:30 |   |
| W311907 | 48213 | WF2557 | 1 | 1 | 252-555-2926 | 2025-09-07 16:38:49 | 2025-09-07 16:38:50 | NO\_ANSWER |   | 2025-09-07 12:38:49 | 2025-09-07 12:38:50 |   |
| W311908 | 48213 | WF2557 | 2 | 1 | 336-555-2143 | 2025-09-07 16:39:49 | 2025-09-07 16:39:50 | ACK | 2025-09-07 16:40:40 | 2025-09-07 12:39:49 | 2025-09-07 12:39:50 | 2025-09-07 12:40:40 |
| W311909 | 48214 | WF1400 | 1 | 1 | 910-555-1131 | 2025-09-07 23:58:28 | 2025-09-07 23:58:30 | NO\_ACK |   | 2025-09-07 19:58:28 | 2025-09-07 19:58:30 |   |
| W311910 | 48215 | WF1191 | 1 | 1 | 336-555-9551 | 2025-09-08 01:38:43 | 2025-09-08 01:38:45 | NO\_ACK |   | 2025-09-07 21:38:43 | 2025-09-07 21:38:45 |   |
| W311911 | 48215 | WF1191 | 2 | 1 | 919-555-9168 | 2025-09-08 01:41:18 | 2025-09-08 01:41:20 | NO\_ACK |   | 2025-09-07 21:41:18 | 2025-09-07 21:41:20 |   |
| W311912 | 48215 | WF1191 | 1 | 2 | 336-555-9551 | 2025-09-08 01:43:51 | 2025-09-08 01:43:55 | NO\_ANSWER |   | 2025-09-07 21:43:51 | 2025-09-07 21:43:55 |   |
| W311913 | 48215 | WF1191 | 2 | 2 | 919-555-9168 | 2025-09-08 01:44:52 | 2025-09-08 01:44:55 | ACK | 2025-09-08 01:45:56 | 2025-09-07 21:44:52 | 2025-09-07 21:44:55 | 2025-09-07 21:45:56 |
| W311914 | 48216 | WF2540 | 1 | 1 | 910-555-4704 | 2025-09-08 07:34:10 | 2025-09-08 07:34:10 | ACK | 2025-09-08 07:35:12 | 2025-09-08 03:34:10 | 2025-09-08 03:34:10 | 2025-09-08 03:35:12 |
| W311915 | 48217 | WF2032 | 1 | 1 | 336-555-8346 | 2025-09-08 07:55:33 | 2025-09-08 07:55:35 | NO\_ACK |   | 2025-09-08 03:55:33 | 2025-09-08 03:55:35 |   |

… (6,821 more rows in the original file)

**Table: trunk\_call** (4,483 rows)

| cdr\_id | trunk\_group | call\_ref | from\_number | to\_number | invite\_at | ring\_at | answer\_at | end\_at | sip\_code | bill\_sec |
|---|---|---|---|---|---|---|---|---|---|---|
| 90114202 | WIREGRASS-RAL-01 | W314943 | +19195550140 | +19195556763 | 2026-03-24 14:35:55 | 2026-03-24 14:36:00 | 2026-03-24 14:36:21 | 2026-03-24 14:37:59 | 200 | 98 |
| 90114210 | WIREGRASS-RAL-01 | W314944 | +19195550140 | +13365552709 | 2026-03-24 14:38:30 | 2026-03-24 14:38:32 |   | 2026-03-24 14:38:57 | 487 | 0 |
| 90114211 | WIREGRASS-RAL-01 | W314945 | +19195550140 | +19195556763 | 2026-03-24 14:39:30 | 2026-03-24 14:39:33 | 2026-03-24 14:39:36 | 2026-03-24 14:40:23 | 200 | 47 |
| 90114213 | WIREGRASS-RAL-01 | W314946 | +19195550140 | +13365553961 | 2026-03-24 15:38:45 | 2026-03-24 15:38:50 |   | 2026-03-24 15:39:15 | 487 | 0 |
| 90114217 | WIREGRASS-RAL-01 | W314947 | +19195550140 | +13365551897 | 2026-03-24 15:39:45 | 2026-03-24 15:39:50 | 2026-03-24 15:40:02 | 2026-03-24 15:40:50 | 200 | 48 |
| 90114223 | WIREGRASS-RAL-01 | W314948 | +19195550140 | +19105556474 | 2026-03-24 16:27:50 | 2026-03-24 16:27:52 | 2026-03-24 16:28:02 | 2026-03-24 16:28:22 | 200 | 20 |
| 90114232 | WIREGRASS-RAL-01 |   | +19195550142 | +19195556126 | 2026-03-24 20:58:58 | 2026-03-24 20:59:01 | 2026-03-24 20:59:09 | 2026-03-24 21:00:52 | 200 | 103 |
| 90114239 | WIREGRASS-RAL-01 | W314949 | +19195550140 | +13365554163 | 2026-03-24 21:30:35 | 2026-03-24 21:30:37 | 2026-03-24 21:30:51 | 2026-03-24 21:31:12 | 200 | 21 |
| 90114241 | WIREGRASS-RAL-01 | W314950 | +19195550140 | +12525552839 | 2026-03-24 21:31:45 | 2026-03-24 21:31:47 | 2026-03-24 21:32:09 | 2026-03-24 21:33:46 | 200 | 97 |
| 90114247 | WIREGRASS-RAL-01 | W314951 | +19195550140 | +19195558025 | 2026-03-24 21:34:20 | 2026-03-24 21:34:24 |   | 2026-03-24 21:34:49 | 487 | 0 |
| 90114252 | WIREGRASS-RAL-01 | W314952 | +19195550140 | +13365554163 | 2026-03-24 21:35:20 | 2026-03-24 21:35:22 |   | 2026-03-24 21:35:47 | 487 | 0 |
| 90114254 | WIREGRASS-RAL-01 | W314953 | +19195550140 | +12525552839 | 2026-03-24 21:36:20 | 2026-03-24 21:36:22 | 2026-03-24 21:36:45 | 2026-03-24 21:38:21 | 200 | 96 |
| 90114257 | WIREGRASS-RAL-01 | W314954 | +19195550140 | +19195558025 | 2026-03-24 21:38:55 | 2026-03-24 21:38:58 | 2026-03-24 21:39:08 | 2026-03-24 21:39:50 | 200 | 42 |
| 90114259 | WIREGRASS-RAL-01 | W314955 | +19195550140 | +13365553948 | 2026-03-24 21:56:30 | 2026-03-24 21:56:32 | 2026-03-24 21:56:45 | 2026-03-24 21:57:27 | 200 | 42 |
| 90114262 | WIREGRASS-RAL-01 | W314956 | +19195550140 | +19195557564 | 2026-03-24 22:31:20 | 2026-03-24 22:31:22 |   | 2026-03-24 22:31:47 | 487 | 0 |

… (4,468 more rows in the original file)

**Table: loadtest\_call** (400 rows)

| test\_incident | dest\_ext | opened\_at\_local | dial\_at\_local | answer\_at\_local | ack\_at\_local | hangup\_at\_local |
|---|---|---|---|---|---|---|
| LT-0001 | 2026-09-17 10:00:03 | 7001 | 2026-09-17 10:00:25 | 2026-09-17 10:00:26 | 2026-09-17 10:00:34 | 2026-09-17 10:00:38 |
| LT-0002 | 2026-09-17 10:00:03 | 7002 | 2026-09-17 10:00:25 | 2026-09-17 10:00:26 | 2026-09-17 10:00:34 | 2026-09-17 10:00:38 |
| LT-0003 | 2026-09-17 10:00:03 | 7003 | 2026-09-17 10:00:25 | 2026-09-17 10:00:26 | 2026-09-17 10:00:34 | 2026-09-17 10:00:38 |
| LT-0004 | 2026-09-17 10:00:06 | 7004 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0005 | 2026-09-17 10:00:06 | 7005 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0006 | 2026-09-17 10:00:07 | 7006 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:44 |
| LT-0007 | 2026-09-17 10:00:08 | 7007 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0008 | 2026-09-17 10:00:08 | 7008 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0009 | 2026-09-17 10:00:09 | 7009 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0010 | 2026-09-17 10:00:10 | 7010 | 2026-09-17 10:00:30 | 2026-09-17 10:00:31 | 2026-09-17 10:00:39 | 2026-09-17 10:00:43 |
| LT-0011 | 2026-09-17 10:00:12 | 7011 | 2026-09-17 10:00:35 | 2026-09-17 10:00:36 | 2026-09-17 10:00:44 | 2026-09-17 10:00:49 |
| LT-0012 | 2026-09-17 10:00:13 | 7012 | 2026-09-17 10:00:35 | 2026-09-17 10:00:36 | 2026-09-17 10:00:44 | 2026-09-17 10:00:48 |
| LT-0013 | 2026-09-17 10:00:15 | 7013 | 2026-09-17 10:00:35 | 2026-09-17 10:00:36 | 2026-09-17 10:00:44 | 2026-09-17 10:00:48 |
| LT-0014 | 2026-09-17 10:00:16 | 7001 | 2026-09-17 10:00:40 | 2026-09-17 10:00:41 | 2026-09-17 10:00:49 | 2026-09-17 10:00:54 |
| LT-0015 | 2026-09-17 10:00:17 | 7002 | 2026-09-17 10:00:40 | 2026-09-17 10:00:41 | 2026-09-17 10:00:49 | 2026-09-17 10:00:54 |

… (385 more rows in the original file)

**Table: prospect\_farm** (398 rows)

| customer | farm\_no | farm\_name | county | complex | premises\_id | houses\_stated | our\_farm\_id |
|---|---|---|---|---|---|---|---|
| HFP | 2001 | Stout Farm | Chatham | Siler City | 00LSEL2 | 3 |   |
| HFP | 2003 | Herring Farm 1 | Chatham | Siler City | 00H9PEH | 3 |   |
| HFP | 2004 | Honeycutt Family Farm East | Montgomery | Robbins | 00U66BE | 4 |   |
| HFP | 2010 | Langley Farms 2 | Randolph | Siler City | 003GZNX | 2 |   |
| HFP | 2013 | Grady Farm East | Lee | Siler City | 00NVY7K | 4 |   |
| HFP | 2015 | Phillips Farms 2 | Moore | Robbins | 00PVEJH | 4 |   |
| HFP | 2021 | Locklear Farm | Moore | Robbins | 0044C6U | 4 |   |
| HFP | 2023 | Cain Brothers Farm | Randolph | Siler City | 00TYSTP | 4 |   |
| HFP | 2025 | Carter &amp; Sons | Randolph | Siler City | 00YF6AE | 3 |   |
| HFP | 2027 | Kidd Poultry 1 | Harnett | Robbins | 004WX5A | 2 |   |
| HFP | 2030 | Teague Brothers Farm | Lee | Siler City | 00TTVCZ | 4 |   |
| HFP | 2035 | Jernigan Poultry | Montgomery | Robbins | 00EN95U | 4 |   |
| HFP | 2038 | Langley &amp; Sons 2 | Chatham | Siler City | 0033E2F | 4 |   |
| HFP | 2041 | Comer Family Farm | Chatham | Siler City | 00TK2HT | 3 |   |
| HFP | 2042 | Langley Farm | Harnett | Robbins | 00UFEMZ | 4 |   |

… (383 more rows in the original file)

**Table: prospect\_contact** (843 rows)

| customer | farm\_no | contact\_no | name | phone |
|---|---|---|---|---|
| HFP | 2001 | 1 | Connie Stout | 919-555-6931 |
| HFP | 2001 | 2 | After-hours duty phone, Siler City | 919-555-2259 |
| HFP | 2003 | 1 | Randy Herring | 336-555-9362 |
| HFP | 2003 | 2 | After-hours duty phone, Siler City | 919-555-2259 |
| HFP | 2004 | 1 | Janet Honeycutt | 919-555-8316 |
| HFP | 2004 | 2 | After-hours duty phone, Robbins | 910-555-5474 |
| HFP | 2010 | 1 | Roger Langley | 336-555-1519 |
| HFP | 2010 | 2 | After-hours duty phone, Siler City | 919-555-2259 |
| HFP | 2013 | 1 | Luis Grady | 919-555-8456 |
| HFP | 2013 | 2 | After-hours duty phone, Siler City | 919-555-2259 |
| HFP | 2015 | 1 | Amber Phillips | 919-555-3388 |
| HFP | 2015 | 2 | After-hours duty phone, Robbins | 910-555-5474 |
| HFP | 2015 | 3 | Teresa Teague | 919-555-1988 |
| HFP | 2021 | 1 | Luis Locklear | 910-555-2039 |
| HFP | 2021 | 2 | After-hours duty phone, Robbins | 910-555-5474 |

… (828 more rows in the original file)

**Table: prospect\_house** (1,699 rows)

| customer | farm\_no | house\_no | size\_ft | model | link | power\_delay\_s | other\_delay\_s | heartbeat\_min |
|---|---|---|---|---|---|---|---|---|
| HFP | 2001 | 1 | 43 x 500 | KT-100 | cell | 120 | 60 | 15 |
| HFP | 2001 | 2 | 43 x 500 | KT-100 | cell | 120 | 60 | 15 |

… (the rest is in the original file)

## code/load.py

[Open the file](output/code/load.py) · Python code, 7 KB

```
"""Loads the inputs folder into capability.sqlite. Needs openpyxl and PyYAML."""
import csv
import hashlib
import pathlib
import re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import openpyxl
import yaml

EASTERN = ZoneInfo("America/New_York")
FMT = "%Y-%m-%d %H:%M:%S"


def utc_from_z(s):                           # 2025-09-07T15:06:27Z
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").strftime(FMT)


def utc_from_local(s):                       # server local time, Eastern
    if not s:
        return None
    t = datetime.strptime(s, FMT)
    a, b = (t.replace(tzinfo=EASTERN, fold=k).astimezone(timezone.utc) for k in (0, 1))
    if a != b:
        raise SystemExit(f"{s} falls in the hour the clocks change and could be either of two times")
    return a.strftime(FMT)


def put(con, table, rows):
    rows = list(rows)
    con.executemany(f"INSERT INTO {table} VALUES ({','.join('?' * len(rows[0]))})", rows)
    return len(rows)


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def flatten(d, prefix=""):
    for k, v in d.items():
        if isinstance(v, dict):
            yield from flatten(v, prefix + k + ".")
        else:
            yield prefix + k, ",".join(map(str, v)) if isinstance(v, list) else str(v)


def load_exports(con, src):
    """Our own exports. Returns {file: (table, rows)}."""
    n = {}
    hours = []                               # one row per stretch between clock changes
    t = datetime(2014, 1, 1, tzinfo=timezone.utc)
    while t.year < 2031:
        off = int(t.astimezone(EASTERN).utcoffset().total_seconds() // 3600)
        if not hours or hours[-1][1] != off:
            hours.append((t.strftime(FMT), off))
        t += timedelta(hours=1)
    put(con, "utc_offset", [(a, hours[i + 1][0] if i + 1 < len(hours) else "9999", o)
                            for i, (a, o) in enumerate(hours)])

    farms = read(src / "farms.csv")
    n["farms.csv"] = ("farm", put(con, "farm", [
        (r["farm_id"], r["farm_name"], r["county"], r["premises_id"].strip().upper(), r["type"],
         r["status"], r["enrolled_on"]) for r in farms]))
    put(con, "farm_contact", [(r["farm_id"], k, r[f"contact_{k}"], r[f"phone_{k}"])
                              for r in farms for k in (1, 2, 3) if r[f"phone_{k}"]])
    n["houses.csv"] = ("house", put(con, "house", [tuple(r.values()) for r in read(src / "houses.csv")]))

    seen, rows = set(), []
    for r in sorted(read(src / "alarm_log.csv"), key=lambda r: (r["received_at"], int(r["log_id"]))):
        key = (r["controller_id"], r["boot"], r["seq"])
        dead = r["raised_at"].startswith("2000-01-01")
        rows.append((int(r["log_id"]), utc_from_z(r["received_at"]), r["controller_id"], int(r["boot"]),
                     int(r["seq"]), r["msg"], r["kind"], None if dead else utc_from_z(r["raised_at"]),
                     r["raised_at"], int(r["incident_id"]) if r["incident_id"] else None, int(key in seen)))
        seen.add(key)
    n["alarm_log.csv"] = ("alarm_message", put(con, "alarm_message", rows))

    n["dial_attempts.csv"] = ("dial_attempt", put(con, "dial_attempt", [
        (r["call_ref"], int(r["incident_id"]), r["farm_id"], int(r["contact_no"]), int(r["pass_no"]), r["phone"],
         utc_from_local(r["queued_at"]), utc_from_local(r["started_at"]), r["outcome"],
         utc_from_local(r["ack_at"]), r["queued_at"], r["started_at"], r["ack_at"] or None)
        for r in read(src / "dial_attempts.csv")]))
    n["trunk_cdr.csv"] = ("trunk_call", put(con, "trunk_call", [
        (int(r["cdr_id"]), r["trunk_group"], r["client_ref"] or None, r["from_number"], r["to_number"],
         r["invite_utc"], r["ring_utc"] or None, r["answer_utc"] or None, r["end_utc"],
         int(r["sip_code"]), int(r["bill_sec"])) for r in read(src / "trunk_cdr.csv")]))
    for p in sorted(src.glob("loadtest_*.csv")):
        n[p.name] = ("loadtest_call", put(con, "loadtest_call", [tuple(r.values()) for r in read(p)]))

    n["dispatcher.yaml"] = ("setting", put(con, "setting",
                            flatten(yaml.safe_load((src / "dispatcher.yaml").read_text()))))
    notes, head = [], None
    for line in (src / "CHANGELOG.md").read_text().splitlines():
        m = re.match(r"## (r\d+) - (\S+) \((.+)\)", line)
        if m:
            head = m.groups()
        elif head and line.startswith("- "):
            notes.append(list(head) + [line[2:].strip()])
        elif head and line.startswith("  ") and line.strip():
            notes[-1][3] += " " + line.strip()
    n["CHANGELOG.md"] = ("release_note", put(con, "release_note", notes))
    return n


def load_prospect(con, customer, path):
    """A grower list in the Harpers Ford layout. For another customer's layout, change the column
    names here; the tables take any customer."""
    book = openpyxl.load_workbook(path, data_only=True, read_only=True)

    def rows(sheet, first):
        head = None
        for r in book[sheet].iter_rows(values_only=True):
            if head is None:
                head = r if r and r[0] == first else None
            elif r[0] is not None:
                yield dict(zip(head, r))

    txt = lambda v: str(v).strip() if v is not None and str(v).strip() else None
    ours = dict(con.execute("SELECT premises_id, farm_id FROM farm"))
    farms = list(rows("Farms", "HFP farm no."))
    put(con, "prospect_farm", [
        (customer, r["HFP farm no."], txt(r["Farm name"]), txt(r["County"]), txt(r["Complex"]),
         txt(r["Premises ID"]).upper(), r["Houses"], ours.get(txt(r["Premises ID"]).upper())) for r in farms])
    put(con, "prospect_contact", [
        (customer, r["HFP farm no."], k, txt(r[f"{o} call"]), txt(r[f"{o} call phone"]))
        for r in farms for k, o in ((1, "1st"), (2, "2nd"), (3, "3rd")) if txt(r[f"{o} call phone"])])
    put(con, "prospect_house", [
        (customer, r["HFP farm no."], r["House"], txt(r["Width x length (ft)"]), txt(r["Controller"]),
         {"Cellular": "cell", "Wired": "wired"}[r["Connection"]], r["Power-fail delay (sec)"],
         r["Temp/vent delay (sec)"], r["Check-in interval (min)"]) for r in rows("Houses", "HFP farm no.")])
    put(con, "prospect_note", [(customer, r[0]) for r in book["Notes"].iter_rows(values_only=True) if r[0]])
    return {path.name: ("prospect_farm", len(farms))}


def load_files(con, src, loaded):
    for p in sorted(src.iterdir()):
        if p.is_file():
            table, rows = loaded.get(p.name, (None, None))     # read by a person, not loaded
            con.execute("INSERT INTO source_file VALUES (?,?,?,?)",
                        (p.name, hashlib.sha256(p.read_bytes()).hexdigest(), table, rows))
```

## code/README.md

[Open the file](output/code/README.md) · text, 3 KB

# Schedule B numbers: how to run

Python 3.9 or later, with `openpyxl` and `PyYAML` (`pip install openpyxl pyyaml`).

    python3 run.py

Reads `../../inputs`, rebuilds `../capability.sqlite` and `../memo_numbers.csv`, and prints every number.
Takes about a minute. Other folders: `python3 run.py <inputs folder> <output folder>`.
The storm model uses fixed random seeds, so a second run gives the same numbers.

It stops with `CHECK FAILED` if the exports disagree with each other (time zones, carrier records
against our call records, house counts).

| File | What it does |
|---|---|
| `run.py` | Build, checks, every number. Schedule B limits are typed in at the top, from the PDF. |
| `load.py` | Reads the exports and the grower list. All times are stored in UTC. |
| `schema.sql`, `views.sql` | Tables; then farm alarms, months, storms, trunk load, lost messages, lost-house times. |
| `simulate.py` | The dispatcher and trunk in a storm. |
| `sample_queries.sql` | Queries to start from. |

`memo_numbers.csv` (also table `result`) lists each memo number with its basis and the table or view behind it.
`sim_result` has every storm that was modelled.

## Next customer

1. Fresh exports: put them in an inputs folder under the same names.
2. Grower list: `load_prospect()` in `load.py` reads the Harpers Ford layout. Change the column names there if
   the new list differs. The `prospect_*` tables are keyed by customer, so lists can sit side by side.
3. In `run.py`: `CUSTOMER`, `GROWER_LIST`, `REQUIREMENTS`, the design event, and the 3- and 10-minute limits
   (180 and 600 seconds, also in `views.sql`).
4. Sections 4 and 5 of the storm model are about Harpers Ford's duty phones and wired farms. Rewrite those.

## How the main things are counted

- **Farm alarm:** one gateway incident. Starts at the first house's alarm time less its controller delay.
  Left out if it ended in under 3 minutes.
- **First ring:** the carrier's ring time. Before the March 24 cutover there is no carrier record, so call start
  plus 3 seconds, unless the call was busy or failed.
- **Dead controller clocks (12 alarms):** start worked back from arrival time.
- **Lost message:** a hole in a controller's message count. Resends are not counted twice. A message lost at
  the very end of a count cannot be seen.
- **Storm model:** 500 storms per set-up. Pick-up rates come from all our calls since September 2025, call lengths
  from calls since the shorter message went live on June 9. A phone already on one of our calls is busy.
  A set-up passes when at least 95 storms in 100 meet the line. With the real arrivals and answers of
  August 27 it gives 407 refused calls and 20 late farms; the real day had 362 and 24.

## code/run.py

[Open the file](output/code/run.py) · Python code, 34 KB

```
#!/usr/bin/env python3
"""python3 run.py [inputs folder] [output folder]
Builds capability.sqlite from the inputs folder and works out every number in the memo."""
import csv
import math
import pathlib
import random
import sqlite3
import statistics as st
import sys

from load import load_exports, load_files, load_prospect, put
from simulate import CallModel, run_event

HERE = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent.parent / "inputs"
OUT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent
CUSTOMER = "HFP"
GROWER_LIST = "harpers_ford_growers.xlsx"

# Schedule B, Rev 2, section 3, as numbers. Read off the PDF by hand.
REQUIREMENTS = [
    (CUSTOMER, "B-1", "First ring after the start of the condition", 180, "seconds", 95, "% of farm alarms a month"),
    (CUSTOMER, "B-2", "Person reached after the start of the condition", 600, "seconds", 90, "% of farm alarms a month"),
    (CUSTOMER, "B-3", "B-1 and B-2 in each regional event, up to the design event", 40, "% of all farms in 10 minutes", None, None),
    (CUSTOMER, "B-4", "Alarm and clear messages lost, over 12 months", 1, "per 1,000", None, None),
    (CUSTOMER, "B-5", "Lost house found and call started", 30, "minutes", 100, "% of houses"),
    (CUSTOMER, "B-6", "Alarm and call records kept", 24, "months", 100, "% of records")]
DESIGN_SHARE, DESIGN_SECONDS = 0.40, 600
MESSAGE_V4_FROM = "2026-06-09 12:00:00"      # 08:00 Eastern. Calls got shorter, so hold times are from here on
DESK_PHONES = 3                              # three desk numbers call out on the same trunk
RUNS = 500

# ---------------------------------------------------------------- build
db = OUT / "capability.sqlite"
db.unlink(missing_ok=True)
con = sqlite3.connect(db)
con.executescript((HERE / "schema.sql").read_text())
loaded = load_exports(con, SRC)
loaded.update(load_prospect(con, CUSTOMER, SRC / GROWER_LIST))
load_files(con, SRC, loaded)
put(con, "requirement", REQUIREMENTS)
con.commit()
con.executescript((HERE / "views.sql").read_text())


def q(sql, *a):
    return con.execute(sql, a).fetchall()


def one(sql, *a):
    return q(sql, *a)[0][0]


def setting(key):
    return float(one("SELECT value FROM setting WHERE key = ?", key))


# ---------------------------------------------------------------- checks: stop if the exports don't agree
def check(what, sql, want=0):
    got = one(sql)
    if got != want:
        raise SystemExit(f"CHECK FAILED: {what}: got {got}, expected {want}")
    print(f"  ok  {what}")


print("Checks")
check("foreign keys hold", "SELECT COUNT(*) FROM pragma_foreign_key_check")
check("a resend never differs from the first copy", """SELECT COUNT(*) FROM (SELECT 1 FROM alarm_message
      GROUP BY controller_id, boot, seq HAVING COUNT(DISTINCT msg || kind || raised_at_as_logged) > 1)""")
check("time zones line up: first call is due 20 s after the first alarm arrives, every time", f"""
      SELECT COUNT(*) FROM farm_alarm f JOIN (SELECT incident_id, MIN(queued_at) q FROM dial_attempt GROUP BY 1)
      USING (incident_id) WHERE strftime('%s', q) - strftime('%s', first_received_at) <> {setting('ingest.coalesce_s'):.0f}""")
check("every dispatcher call since the cutover has its carrier record, same second, same phone", """
      SELECT COUNT(*) FROM dial_attempt d LEFT JOIN trunk_call t USING (call_ref) WHERE d.started_at >= '2026-03-24 10:00:00'
      AND (t.cdr_id IS NULL OR t.invite_at <> d.started_at OR t.to_number <> '+1' || REPLACE(d.phone, '-', ''))""")
check("every carrier alarm call has a dispatcher row",
      "SELECT COUNT(*) FROM trunk_call WHERE call_ref IS NOT NULL AND call_ref NOT IN (SELECT call_ref FROM dial_attempt)")
check("every incident ended", "SELECT COUNT(*) FROM farm_alarm WHERE ended_at IS NULL")
check("grower list: houses on the farm sheet match the house sheet",
      "SELECT COUNT(*) FROM v_prospect_farm WHERE houses <> houses_stated")
check("a farm is all wired or all cellular, with one power delay", """SELECT COUNT(*) FROM (SELECT farm_id FROM house
      GROUP BY farm_id HAVING COUNT(DISTINCT link) + COUNT(DISTINCT power_delay_s) > 2 UNION ALL SELECT farm_no FROM prospect_house
      GROUP BY customer, farm_no HAVING COUNT(DISTINCT link) + COUNT(DISTINCT power_delay_s) + COUNT(DISTINCT heartbeat_min) > 3)""")

# ---------------------------------------------------------------- results
results = []


def add(line, measure, value, unit, basis, source):
    results.append((len(results) + 1, line, measure, value, unit, basis, source))


# --- size
ours = one("SELECT COUNT(*) FROM farm WHERE status = 'active'")
our_houses = one("SELECT COUNT(*) FROM house JOIN farm USING (farm_id) WHERE status = 'active'")
theirs = one("SELECT COUNT(*) FROM prospect_farm WHERE customer = ?", CUSTOMER)
their_houses = one("SELECT COUNT(*) FROM prospect_house WHERE customer = ?", CUSTOMER)
both = one("SELECT COUNT(*) FROM prospect_farm p JOIN farm f ON f.farm_id = p.our_farm_id WHERE customer = ? AND status = 'active'", CUSTOMER)
both_gone = one("SELECT COUNT(*) FROM prospect_farm p JOIN farm f ON f.farm_id = p.our_farm_id WHERE customer = ? AND status = 'cancelled'", CUSTOMER)
both_houses = one("""SELECT COUNT(*) FROM house h JOIN prospect_farm p ON p.our_farm_id = h.farm_id JOIN farm f USING (farm_id)
                     WHERE customer = ? AND status = 'active'""", CUSTOMER)
both_stated = one("SELECT SUM(houses_stated) FROM prospect_farm p JOIN farm f ON f.farm_id = p.our_farm_id WHERE customer = ? AND status = 'active'", CUSTOMER)
total = ours - both + theirs
P = "prospect_farm, farm (premises ID)"
add("size", "Active farms on our service", ours, "farms", "count", "farm")
add("size", "Active houses on our service", our_houses, "houses", "count", "house")
add("size", "Harpers Ford farms", theirs, "farms", "count", "prospect_farm")
add("size", "Harpers Ford houses", their_houses, "houses", "count", "prospect_house")
add("size", "Harpers Ford farms we already serve", both, "farms", "count", P)
add("size", "Harpers Ford farms that cancelled with us", both_gone, "farms", "count", P)
add("size", "Houses we have at the farms we already serve", both_houses, "houses", "count", P)
add("size", "Houses Harpers Ford lists at those same farms", both_stated, "houses", "count", P)
add("size", "Farms on the service with all Harpers Ford farms on", total, "farms", "worked out", P)
for link in ("wired", "cell"):
    f_, h_ = q("SELECT COUNT(*), SUM(houses) FROM v_prospect_farm WHERE customer = ? AND link = ?", CUSTOMER, link)[0]
    add("size", f"Harpers Ford {link} farms", f_, "farms", "count", "v_prospect_farm")
    add("size", f"Harpers Ford {link} houses", h_, "houses", "count", "v_prospect_farm")
for phone, name, farms in q("SELECT phone, name, farms FROM v_shared_phone WHERE who = ? AND contact_no = 2 ORDER BY farms DESC", CUSTOMER):
    add("size", f"Farms with '{name}' as 2nd call", farms, "farms", "count", "v_shared_phone")
two = one("SELECT COUNT(*) FROM v_prospect_farm WHERE customer = ? AND contacts = 2", CUSTOMER)
add("size", "Harpers Ford farms with only two contacts", two, "farms", "count", "v_prospect_farm")

# --- B-1, B-2 today
months = q("SELECT * FROM v_b1_b2_by_month")
add("B-1", "Months measured (first and last are part months)", len(months), "months", "count", "v_b1_b2_by_month")
add("B-1", "Months at or over 95%", sum(m[2] >= 95 for m in months), "months", "measured", "v_b1_b2_by_month")
add("B-2", "Months at or over 90%", sum(m[3] >= 90 for m in months), "months", "measured", "v_b1_b2_by_month")
for m in months:
    how = "measured" if m[5] else "worked out (no carrier record before 2026-03-24)"
    add("B-1", f"Today, {m[0]} ({m[1]} farm alarms)", m[2], "%", how, "v_b1_b2_by_month")
    add("B-2", f"Today, {m[0]} ({m[1]} farm alarms)", m[3], "%", "measured", "v_b1_b2_by_month")
a, b, c = q("SELECT COUNT(*), AVG(COALESCE(to_first_ring_s <= 180, 0)) * 100, AVG(COALESCE(to_reached_s <= 600, 0)) * 100 FROM farm_alarm WHERE counts")[0]
add("B-2", "Today, whole record", round(c, 1), "%", "measured", "farm_alarm")
add("B-2", "Today, share of farm alarms where nobody was ever reached",
    round(100 * one("SELECT AVG(reached_at IS NULL) FROM farm_alarm WHERE counts"), 1), "%", "measured", "farm_alarm")

# --- B-1, B-2 with their settings and their call lists, on days without a regional event: our own farm
# alarms since Sept 2025, each call moved later by the difference between their delay and the delay the
# alarm really had. A call that would then start after the power was back is taken out.
PD, OD = q("SELECT MAX(power_delay_s), MAX(other_delay_s) FROM prospect_house WHERE customer = ?", CUSTOMER)[0]
replay = {}
for month, n_contacts, ring_s, ack_s in q("""
  WITH x AS (SELECT f.*, CASE WHEN kind = 'POWER' THEN ? ELSE ? END - delay_s AS shift,
                    (SELECT COUNT(*) FROM farm_contact c WHERE c.farm_id = f.farm_id) AS contacts
             FROM farm_alarm f WHERE counts AND date(started_at_local) NOT IN (SELECT event_date FROM v_regional_event)),
  d AS (SELECT x.incident_id, MIN(CASE WHEN t.cdr_id IS NOT NULL THEN strftime('%s', t.ring_at)
                 WHEN d.outcome NOT IN ('BUSY','FAILED') THEN strftime('%s', d.started_at) + 3 END) + shift AS ring,
               MIN(strftime('%s', d.ack_at)) + shift AS ack
        FROM x JOIN dial_attempt d USING (incident_id) LEFT JOIN trunk_call t USING (call_ref)
        WHERE strftime('%s', d.queued_at) + shift < CAST(strftime('%s', x.closed_at) AS INTEGER) GROUP BY x.incident_id)
  SELECT month_local, contacts, ring - strftime('%s', started_at), ack - strftime('%s', started_at)
  FROM x LEFT JOIN d USING (incident_id)""", PD, OD):
    replay.setdefault((month, n_contacts), []).append((ring_s is not None and ring_s <= 180, ack_s is not None and ack_s <= 600, ring_s))
share2 = two / theirs


def mixed(k, month=None):                    # weighted to the Harpers Ford mix of two- and three-contact farms
    tot = 0
    for n_contacts, w in ((2, share2), (3, 1 - share2)):
        v = [r[k] for (m, c_), rr in replay.items() if c_ == n_contacts and month in (None, m) for r in rr]
        tot += w * sum(v) / len(v)
    return 100 * tot


R = "replay of our alarms with their delays and contact counts"
quiet1, quiet2 = mixed(0), mixed(1)
add("B-1", "Harpers Ford on, day with no regional event", round(quiet1, 1), "%", "worked out", R)
add("B-2", "Harpers Ford on, day with no regional event", round(quiet2, 1), "%", "worked out", R)
bym = {m[0]: mixed(1, m[0]) for m in months}
add("B-2", "Harpers Ford on, months under 90% before any storm", sum(v < 90 for v in bym.values()), "months", "worked out", R)
for m, v in sorted(bym.items(), key=lambda x: x[1])[:3]:
    add("B-2", f"Harpers Ford on, {m}, no storm day", round(v, 1), "%", "worked out", R)
v3 = [r[1] for (m, c_), rr in replay.items() if c_ == 3 for r in rr]
v2 = [r[1] for (m, c_), rr in replay.items() if c_ == 2 for r in rr]
add("B-2", "Their delays, farms with three contacts", round(100 * sum(v3) / len(v3), 1), "%", "worked out", R)
add("B-2", "Their delays, farms with two contacts", round(100 * sum(v2) / len(v2), 1), "%", "worked out", R)
late3 = {m[0]: [r[1] for r in replay.get((m[0], 3), [])] for m in months}
add("B-2", "Their delays, three contacts, lowest month", round(min(100 * sum(v) / len(v) for v in late3.values()), 1), "%", "worked out", R)
add("B-1", "Their power delay plus our joining wait, before we can place a call", PD + setting("ingest.coalesce_s"), "seconds", "setting", "prospect_house, setting")

# --- B-3: what happened in our own regional events
add("B-3", "10% of active farms", math.ceil(0.10 * ours), "farms", "worked out", "farm")
for e in q("SELECT * FROM v_regional_event"):
    add("B-3", f"{e[0]}: farms that lost power", e[1], "farms", "measured", "v_regional_event")
    add("B-3", f"{e[0]}: farms in the worst 60 minutes", e[2], "farms", "measured", "v_regional_event")
    how = "measured" if e[0] >= "2026-03-24" else "worked out"
    add("B-3", f"{e[0]}: first ring within 3 minutes", e[4], "%", how, "v_regional_event")
    add("B-3", f"{e[0]}: person reached within 10 minutes", e[5], "%", "measured", "v_regional_event")
ev = q("SELECT * FROM v_regional_event WHERE event_date = '2026-08-27'")[0]
add("B-3", "2026-08-27: farm alarms that count", ev[3], "farm alarms", "measured", "v_regional_event")
add("B-3", "2026-08-27: farms whose first ring came after 3 minutes", ev[6], "farms", "measured", "v_regional_event")
add("B-3", "2026-08-27: longest wait for the first ring", ev[7], "seconds", "measured", "v_regional_event")
add("B-3", "2026-08-27: calls refused by the carrier", ev[8], "calls", "measured", "v_trunk_load")
aug = [r[0] for r in q("SELECT strftime('%s', started_at) + 0 FROM farm_alarm JOIN regional_event_alarm USING (incident_id) WHERE event_date = '2026-08-27' ORDER BY 1")]
add("B-3", "2026-08-27: farms down in the worst five minutes", max(sum(a <= x < a + 300 for x in aug) for a in aug), "farms", "measured", "farm_alarm")
lines_now = one("SELECT MAX(lines_in_use) FROM v_trunk_load")
add("B-3", "Most calls the trunk has ever carried at once", lines_now, "lines", "measured", "v_trunk_load")
add("B-3", "Calls refused while fewer than that were in use", one("SELECT COUNT(*) FROM v_trunk_load WHERE sip_code = 503 AND lines_in_use < ?", lines_now), "calls", "measured", "v_trunk_load")
max_calls_now = int(setting("dispatch.max_calls"))
add("B-3", "max_calls, the number the dispatcher thinks it has", max_calls_now, "calls", "setting", "setting")

# --- the September load test
lt = [(a, b) for a, b in q("SELECT strftime('%s', dial_at_local) + 0, strftime('%s', hangup_at_local) + 0 FROM loadtest_call")]
add("test", "Load test: average time a call held a line", round(st.mean(b - a for a, b in lt), 1), "seconds", "measured", "loadtest_call")
add("test", "Load test: most calls at once", max(sum(a <= t < b for a, b in lt) for t, _ in lt), "calls", "measured", "loadtest_call")
hold = q(f"""SELECT d.outcome, strftime('%s', t.end_at) - strftime('%s', t.invite_at) FROM dial_attempt d JOIN trunk_call t USING (call_ref)
             WHERE d.outcome <> 'FAILED' AND d.started_at >= '{MESSAGE_V4_FROM}'""")
add("test", "Real alarm calls since June 9: average time a call holds a line", round(st.mean(h for _, h in hold), 1), "seconds", "measured", "trunk_call")
add("test", "Real calls: average when nobody presses 1 (voicemail mostly)", round(st.mean(h for o, h in hold if o == "NO_ACK"), 1), "seconds", "measured", "trunk_call")
add("test", "Real alarms: first call answered and accepted", round(100 * one("SELECT AVG(outcome = 'ACK') FROM dial_attempt WHERE contact_no = 1 AND pass_no = 1 AND outcome <> 'FAILED'"), 1), "%", "measured", "dial_attempt")
add("test", "Load test: first call answered and accepted", 100 * one("SELECT COUNT(ack_at_local) FROM loadtest_call") // len(lt), "%", "measured", "loadtest_call")

# ---------------------------------------------------------------- the storm model
outcomes, shapes = {}, {}
for c_, p_, o, n in q("SELECT contact_no, pass_no, outcome, COUNT(*) FROM dial_attempt WHERE outcome <> 'FAILED' GROUP BY 1, 2, 3"):
    outcomes.setdefault((c_, p_), {})[o] = n
for o, a, b, h in q(f"""SELECT d.outcome, strftime('%s', t.ring_at) - strftime('%s', t.invite_at), strftime('%s', d.ack_at) - strftime('%s', t.invite_at),
       strftime('%s', t.end_at) - strftime('%s', t.invite_at) FROM dial_attempt d JOIN trunk_call t USING (call_ref)
       WHERE d.outcome <> 'FAILED' AND d.started_at >= '{MESSAGE_V4_FROM}' ORDER BY d.call_ref"""):
    shapes.setdefault(o, []).append((a, b, h))
calls = CallModel(outcomes, shapes)
cfg = dict(poll=int(setting("dispatch.poll_interval_s")), coalesce=setting("ingest.coalesce_s"),
           wait_next=setting("dispatch.next_contact_wait_s"), retry=setting("dispatch.setup_retry_s"),
           passes=int(setting("dispatch.passes")))
transit = {}                                 # seconds from the controller's alarm to the first message in
for link, t in q("""SELECT link, strftime('%s', first_received_at) - strftime('%s', started_at) - delay_s
                    FROM farm_alarm WHERE kind = 'POWER' AND NOT clock_was_dead ORDER BY incident_id"""):
    transit.setdefault(link, []).append(t)

contact = {}
for who, farm, phone in q("""SELECT 'W', farm_id, phone FROM (SELECT * FROM farm_contact ORDER BY farm_id, contact_no)
        UNION ALL SELECT customer, farm_no, phone FROM (SELECT * FROM prospect_contact ORDER BY customer, farm_no, contact_no)"""):
    contact.setdefault((who, farm), []).append(phone)
W = [dict(who="W", id=f, delay=d, link=l, phones=tuple(contact["W", f]), also_theirs=bool(x)) for f, d, l, x in q("""
        SELECT farm_id, MIN(power_delay_s), MIN(link), farm_id IN (SELECT our_farm_id FROM prospect_farm WHERE customer = ? AND our_farm_id IS NOT NULL)
        FROM house JOIN farm USING (farm_id) WHERE status = 'active' GROUP BY farm_id ORDER BY farm_id""", CUSTOMER)]
H = [dict(who="H", no=n, our_id=o, delay=d, link=l, complex=x, phones=tuple(contact[CUSTOMER, n])) for n, o, d, l, x in q(
        "SELECT farm_no, our_farm_id, power_delay_s, link, complex FROM v_prospect_farm WHERE customer = ? ORDER BY farm_no", CUSTOMER)]
OTHERS = [f for f in W if not f["also_theirs"]]


def storm(name, hf, others, lines, max_calls, runs=RUNS, share=DESIGN_SHARE, starts=None):
    """Average over many storms. Scores Harpers Ford farms if any are on, otherwise our own."""
    rows = []
    for seed in range(runs):
        rng = random.Random(f"{seed}")
        down = rng.sample(hf, round(share * len(hf))) + rng.sample(others, round(share * len(others)))
        rng.shuffle(down)
        inc = []
        for i, f in enumerate(down):
            t = rng.choice(starts) if starts else DESIGN_SECONDS * (i + rng.random()) / len(down)
            inc.append(dict(start=t, arrive=t + f["delay"] + rng.choice(transit[f["link"]]), phones=f["phones"]))
        ring, ack, refused, peak = run_event(inc, calls, cfg, lines, max_calls, rng)
        ix = [i for i, f in enumerate(down) if f["who"] == "H"] or range(len(down))
        rows.append((100 * sum(ring[i] is not None and ring[i] <= 180 for i in ix) / len(ix),
                     100 * sum(ack[i] is not None and ack[i] <= 600 for i in ix) / len(ix), refused, peak))
    b1, b2, ref, pk = zip(*rows)
    low = lambda v: sorted(v)[int(0.05 * len(v))]
    r = dict(b1=st.mean(b1), b2=st.mean(b2), b1low=low(b1), b2low=low(b2), p1=100 * st.mean(x >= 95 for x in b1),
             p2=100 * st.mean(x >= 90 for x in b2), refused=st.mean(ref), peak=max(pk), down=len(down))
    con.execute("INSERT OR REPLACE INTO sim_result VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (name, "Harpers Ford farms" if hf else "our farms", len(hf) + len(others), len(hf) or len(others), len(down),
                 lines, max_calls, runs, *(round(r[k], 1) for k in ("b1", "b2", "b1low", "b2low", "p1", "p2", "refused")), r["peak"]))
    print(f"  {name:<58} lines {lines:>3}  B-1 {r['b1']:5.1f}%  B-2 {r['b2']:5.1f}%  (low {r['b1low']:.1f} / {r['b2low']:.1f})")
    return r


S = "sim_result"
print("Storm model")
# 1. Is the model any good? Play back August 27 with the arrivals and the answers it really had.
inc, real = [], []
for i, s0, arr, ring_s in q("""SELECT incident_id, strftime('%s', started_at) + 0, strftime('%s', first_received_at) + 0, to_first_ring_s
        FROM farm_alarm WHERE date(started_at_local) = '2026-08-27' AND counts ORDER BY incident_id"""):
    script = [tuple(r) for r in q("""SELECT d.outcome, strftime('%s', t.ring_at) - strftime('%s', t.invite_at), strftime('%s', d.ack_at) - strftime('%s', t.invite_at),
              strftime('%s', t.end_at) - strftime('%s', t.invite_at) FROM dial_attempt d JOIN trunk_call t USING (call_ref)
              WHERE incident_id = ? AND outcome <> 'FAILED' ORDER BY d.started_at""", i)]
    if script:

… (the rest is in the original file)
```

## code/sample\_queries.sql

[Open the file](output/code/sample_queries.sql) · SQL code, 1 KB

```
-- sqlite3 ../capability.sqlite < sample_queries.sql
.headers on
.mode column

-- B-1 and B-2 month by month
SELECT * FROM v_b1_b2_by_month;

-- Each storm that took out 10% or more of our farms
SELECT * FROM v_regional_event;

-- August 27: calls on the trunk, minute by minute, and how many the carrier refused
SELECT substr(invite_at, 1, 16) AS minute_utc, MAX(lines_in_use) AS lines_in_use, COUNT(*) AS calls, SUM(sip_code = 503) AS refused
FROM v_trunk_load WHERE invite_at BETWEEN '2026-08-27 17:12' AND '2026-08-27 17:25' GROUP BY 1;

-- Lost messages, one row each
SELECT * FROM v_message_lost;

-- Harpers Ford farms by link and check-in, with the longest time to find a lost house
SELECT link, heartbeat_min, COUNT(DISTINCT farm) AS farms, COUNT(*) AS houses, ROUND(MAX(longest_min), 1) AS longest_min
FROM v_b5_house WHERE who = 'HFP' GROUP BY 1, 2;

-- Harpers Ford farms already on our books, with what each list says
SELECT p.farm_no, p.farm_name, f.farm_id, f.status, p.houses_stated AS their_houses,
       (SELECT COUNT(*) FROM house h WHERE h.farm_id = f.farm_id) AS our_houses
FROM prospect_farm p JOIN farm f ON f.farm_id = p.our_farm_id ORDER BY f.status, p.farm_no;

-- Phones that sit on many farms' lists
SELECT * FROM v_shared_phone ORDER BY farms DESC;

-- Every storm set-up that was modelled
SELECT scenario, lines, max_calls, b1_pct, b2_pct, calls_refused FROM sim_result;
```

## code/schema.sql

[Open the file](output/code/schema.sql) · SQL code, 5 KB

```
-- Tables. All times are UTC text 'YYYY-MM-DD HH:MM:SS' unless the column name says _local (Eastern).
PRAGMA foreign_keys = ON;

CREATE TABLE source_file (file TEXT PRIMARY KEY, sha256 TEXT NOT NULL, table_name TEXT, rows_loaded INTEGER);

CREATE TABLE utc_offset (            -- Eastern clock changes, so SQL can turn UTC into local time
  from_utc TEXT PRIMARY KEY, to_utc TEXT NOT NULL, offset_h INTEGER NOT NULL);

CREATE TABLE setting (key TEXT PRIMARY KEY, value TEXT NOT NULL);            -- dispatcher.yaml, flattened
CREATE TABLE release_note (release TEXT, released_on TEXT, who TEXT, note TEXT);  -- CHANGELOG.md

CREATE TABLE farm (
  farm_id TEXT PRIMARY KEY, farm_name TEXT, county TEXT,
  premises_id TEXT UNIQUE,           -- upper case, trimmed
  type TEXT, status TEXT CHECK (status IN ('active','cancelled')), enrolled_on TEXT);
CREATE TABLE farm_contact (
  farm_id TEXT REFERENCES farm, contact_no INTEGER, name TEXT, phone TEXT,
  PRIMARY KEY (farm_id, contact_no));
CREATE TABLE house (
  controller_id TEXT PRIMARY KEY, farm_id TEXT NOT NULL REFERENCES farm, house_no INTEGER, model TEXT,
  link TEXT CHECK (link IN ('wired','cell')), power_delay_s INTEGER, other_delay_s INTEGER,
  heartbeat_min INTEGER);

CREATE TABLE alarm_message (         -- alarm_log.csv, every row, resends included
  log_id INTEGER PRIMARY KEY, received_at TEXT NOT NULL,
  controller_id TEXT NOT NULL REFERENCES house, boot INTEGER, seq INTEGER,
  msg TEXT CHECK (msg IN ('ALARM','CLEAR')), kind TEXT,
  raised_at TEXT,                    -- NULL where the controller clock was dead (read 2000-01-01)
  raised_at_as_logged TEXT,
  incident_id INTEGER,
  is_resend INTEGER NOT NULL);       -- 1 = same controller, boot and seq came in before
CREATE INDEX ix_msg_incident ON alarm_message (incident_id);
CREATE INDEX ix_msg_seq ON alarm_message (controller_id, boot, seq);

CREATE TABLE dial_attempt (
  call_ref TEXT PRIMARY KEY, incident_id INTEGER NOT NULL, farm_id TEXT NOT NULL REFERENCES farm,
  contact_no INTEGER, pass_no INTEGER, phone TEXT,
  queued_at TEXT, started_at TEXT, outcome TEXT, ack_at TEXT,
  queued_at_local TEXT, started_at_local TEXT, ack_at_local TEXT);
CREATE INDEX ix_dial_incident ON dial_attempt (incident_id);

CREATE TABLE trunk_call (
  cdr_id INTEGER PRIMARY KEY, trunk_group TEXT, call_ref TEXT UNIQUE,   -- NULL = desk call
  from_number TEXT, to_number TEXT, invite_at TEXT, ring_at TEXT, answer_at TEXT, end_at TEXT,
  sip_code INTEGER, bill_sec INTEGER);
CREATE INDEX ix_trunk_time ON trunk_call (invite_at, end_at);

CREATE TABLE loadtest_call (
  test_incident TEXT PRIMARY KEY, dest_ext TEXT, opened_at_local TEXT, dial_at_local TEXT,
  answer_at_local TEXT, ack_at_local TEXT, hangup_at_local TEXT);

-- A customer who is thinking of joining. Keyed by customer, so the next list loads beside this one.
CREATE TABLE prospect_farm (
  customer TEXT, farm_no INTEGER, farm_name TEXT, county TEXT, complex TEXT,
  premises_id TEXT,                  -- upper case, trimmed; matches farm.premises_id
  houses_stated INTEGER, our_farm_id TEXT REFERENCES farm,   -- filled in when we already have it
  PRIMARY KEY (customer, farm_no));
CREATE TABLE prospect_contact (
  customer TEXT, farm_no INTEGER, contact_no INTEGER, name TEXT, phone TEXT,
  PRIMARY KEY (customer, farm_no, contact_no),
  FOREIGN KEY (customer, farm_no) REFERENCES prospect_farm);
CREATE TABLE prospect_house (
  customer TEXT, farm_no INTEGER, house_no INTEGER, size_ft TEXT, model TEXT,
  link TEXT CHECK (link IN ('wired','cell')), power_delay_s INTEGER, other_delay_s INTEGER,
  heartbeat_min INTEGER, PRIMARY KEY (customer, farm_no, house_no),
  FOREIGN KEY (customer, farm_no) REFERENCES prospect_farm);
CREATE TABLE prospect_note (customer TEXT, note TEXT);
CREATE TABLE requirement (           -- the customer's service lines, as numbers
  customer TEXT, line TEXT, requirement TEXT, limit_value REAL, limit_unit TEXT,
  target_value REAL, target_unit TEXT, PRIMARY KEY (customer, line));

-- Answers.
CREATE TABLE sim_result (            -- one row per modelled storm set-up, averages over many runs
  scenario TEXT PRIMARY KEY, measured_on TEXT, farms_total INTEGER, farms_measured INTEGER,
  farms_down INTEGER, lines INTEGER, max_calls INTEGER, runs INTEGER,
  b1_pct REAL, b2_pct REAL, b1_low_pct REAL, b2_low_pct REAL,   -- low = 5 runs in 100 are below this
  b1_runs_pass_pct REAL, b2_runs_pass_pct REAL, calls_refused REAL, peak_lines INTEGER);
CREATE TABLE result (                -- every number in the memo
  n INTEGER PRIMARY KEY, line TEXT, measure TEXT, value REAL, unit TEXT,
  basis TEXT, source TEXT);          -- basis: measured | worked out | modelled | setting | count
```

## code/simulate.py

[Open the file](output/code/simulate.py) · Python code, 5 KB

```
"""Model of the Roost dispatcher and the trunk under load. Standard library only.

Follows dispatcher.yaml on its 5 s tick: one queue in queued_at order, first calls and repeat calls
together; a call the carrier refuses goes to the back of the queue and is tried again after 20 s.
Whether a contact picks up, and how long the call holds the line, are drawn from our own call
records. A phone that is already on one of our calls answers busy.
"""
import heapq
import math
import random


class CallModel:
    """What happens when a phone is called, drawn from the call records."""

    def __init__(self, outcome_counts, call_shapes):
        # outcome_counts: {(contact_no, pass_no): {outcome: n}} with trunk refusals left out
        # call_shapes:    {outcome: [(secs to ring, secs to keypress, secs line held), ...]}
        self.cum = {}
        for key, counts in outcome_counts.items():
            total, acc, rows = sum(counts.values()), 0, []
            for outcome in sorted(counts):
                acc += counts[outcome]
                rows.append((acc / total, outcome))
            self.cum[key] = rows
        self.shapes = call_shapes

    def draw(self, rng, contact_no, pass_no):
        r = rng.random()
        for edge, outcome in self.cum[(contact_no, pass_no)]:
            if r <= edge:
                break
        return (outcome,) + rng.choice(self.shapes[outcome])


def run_event(incidents, calls, cfg, lines, max_calls, rng, trace=None):
    """incidents: list of dicts with start, arrive (secs) and phones (tuple, call order).
    Returns a list of (secs to first ring | None, secs to person reached | None) per incident.
    `lines` is what the trunk really carries, `max_calls` is the dispatcher setting."""
    poll, wait_next, retry = cfg["poll"], cfg["wait_next"], cfg["retry"]
    queue = []                               # (queued_at, tiebreak, incident, step)
    n = 0
    for i, inc in enumerate(incidents):
        heapq.heappush(queue, (inc["arrive"] + cfg["coalesce"], n, i, 0)); n += 1
    ring = [None] * len(incidents)
    ack = [None] * len(incidents)
    busy_until = []                          # end times of calls holding a line
    engaged = {}                             # phone -> end of the call it is on
    refused = peak = 0
    while queue:
        t = math.ceil(queue[0][0] / poll) * poll
        while busy_until and busy_until[0] <= t:
            heapq.heappop(busy_until)
        if len(busy_until) >= max_calls:     # dispatcher is full: next tick after a call ends
            t = max(t, math.ceil(busy_until[0] / poll) * poll)
            while busy_until and busy_until[0] <= t:
                heapq.heappop(busy_until)
        attempts = len(busy_until)           # refused calls use up a slot for this tick only
        requeue = []
        while queue and queue[0][0] <= t and attempts < max_calls:
            _, _, i, step = heapq.heappop(queue)
            attempts += 1
            if len(busy_until) >= lines:     # trunk full, carrier answers 503
                refused += 1
                requeue.append((t + retry, i, step))
                if trace is not None: trace.append((t, "FAILED"))
                continue
            phones = incidents[i]["phones"]
            k = len(phones)
            contact, pas = step % k, step // k + 1
            phone = phones[contact]
            script = incidents[i].get("script")
            if script is not None:           # replay of a real day: use what really happened
                outcome, to_ring, to_ack, held = script[step]
            elif engaged.get(phone, -1) > t:
                outcome = "BUSY"; _, _, held = rng.choice(calls.shapes["BUSY"])
                to_ring = to_ack = None
            else:
                outcome, to_ring, to_ack, held = calls.draw(rng, contact + 1, pas)
                if outcome != "BUSY":
                    engaged[phone] = t + held
            heapq.heappush(busy_until, t + held)
            peak = max(peak, len(busy_until))
            if trace is not None: trace.append((t, outcome))
            if to_ring is not None and ring[i] is None:
                ring[i] = t + to_ring - incidents[i]["start"]
            if outcome == "ACK":
                ack[i] = t + to_ack - incidents[i]["start"]
            elif step + 1 < (len(script) if script is not None else k * cfg["passes"]):
                requeue.append((t + held + wait_next, i, step + 1))
        for q, i, step in requeue:
            heapq.heappush(queue, (q, n, i, step)); n += 1
        if attempts >= max_calls and queue and queue[0][0] <= t:
            # leftovers wait for the next tick
            late = []
            while queue and queue[0][0] <= t:
                late.append(heapq.heappop(queue))
            run_at = t + poll
            # keep FIFO order: hold them at the next tick but in queued_at order
            for j, (q, m, i, step) in enumerate(sorted(late)):
                heapq.heappush(queue, (t + 1e-6 * (j + 1), m, i, step))
    return ring, ack, refused, peak
```

## code/views.sql

[Open the file](output/code/views.sql) · SQL code, 9 KB

```
-- Views, and the farm_alarm table everything else is built on. Run once after loading.

-- Each message once (the gateway's own rule: controller, boot, seq).
CREATE VIEW v_message AS
SELECT m.*, h.farm_id, h.link,
       CASE WHEN m.kind = 'POWER' THEN h.power_delay_s ELSE h.other_delay_s END AS delay_s,
       strftime('%s', m.received_at) - strftime('%s', m.raised_at) AS transit_s
FROM alarm_message m JOIN house h USING (controller_id)
WHERE m.is_resend = 0;

-- Holes in a controller's message count. seq starts at 1 on each cold start and counts ALARM and
-- CLEAR only, so a hole is a message that never arrived. A message lost at the very end of a count,
-- with nothing after it yet, cannot be seen.
CREATE VIEW v_message_lost AS
SELECT * FROM (
  SELECT controller_id, farm_id, link, boot, seq AS seq_after_gap, received_at AS seen_at, kind AS next_kind, msg AS next_msg,
         seq - LAG(seq, 1, CASE WHEN boot_is_first THEN seq - 1 ELSE 0 END)
               OVER (PARTITION BY controller_id, boot ORDER BY seq) - 1 AS lost
  FROM (SELECT v.*, boot = MIN(boot) OVER (PARTITION BY controller_id) AS boot_is_first
        FROM v_message v))
WHERE lost > 0;

-- One row per farm alarm (Schedule B sense): all houses at a farm together, start of the condition =
-- controller time less the controller's delay, first house. Where the controller clock was dead, the
-- start is worked back from the arrival time less the usual travel time (2 s wired, 9 s cellular).
CREATE TABLE farm_alarm AS
WITH start AS (
  SELECT incident_id, MIN(farm_id) AS farm_id, MIN(link) AS link, MIN(kind) AS kind,
         MIN(delay_s) AS delay_s, COUNT(*) AS houses, MIN(received_at) AS first_received_at,
         MIN(strftime('%s', COALESCE(raised_at,
               datetime(received_at, CASE link WHEN 'cell' THEN '-9 seconds' ELSE '-2 seconds' END)))
             - delay_s) AS start_s,
         MAX(raised_at IS NULL) AS clock_was_dead
  FROM v_message WHERE msg = 'ALARM' AND incident_id IS NOT NULL GROUP BY incident_id),
fin AS (
  SELECT incident_id, MAX(raised_at) AS ended_at, MAX(received_at) AS closed_at
  FROM v_message WHERE msg = 'CLEAR' AND incident_id IS NOT NULL GROUP BY incident_id),
calls AS (
  SELECT d.incident_id, COUNT(*) AS calls, SUM(d.outcome = 'FAILED') AS calls_refused,
         MIN(d.started_at) AS first_call_at, MIN(d.ack_at) AS reached_at,
         -- Ring time comes from the carrier. Before the cutover there are no carrier records: a call
         -- that was not busy or failed is taken to ring 3 s after it started (the usual figure since).
         MIN(CASE WHEN t.cdr_id IS NOT NULL THEN t.ring_at
                  WHEN d.outcome NOT IN ('BUSY','FAILED') THEN datetime(d.started_at, '+3 seconds') END) AS first_ring_at,
         MAX(t.cdr_id IS NOT NULL) AS ring_measured
  FROM dial_attempt d LEFT JOIN trunk_call t USING (call_ref) GROUP BY d.incident_id)
SELECT s.incident_id, s.farm_id, s.link, s.kind, s.delay_s, s.houses, s.clock_was_dead,
       datetime(s.start_s, 'unixepoch') AS started_at,
       datetime(s.start_s + 3600 * o.offset_h, 'unixepoch') AS started_at_local,
       strftime('%Y-%m', s.start_s + 3600 * o.offset_h, 'unixepoch') AS month_local,
       s.first_received_at, f.ended_at, f.closed_at,
       strftime('%s', f.ended_at) - s.start_s AS lasted_s,
       strftime('%s', f.ended_at) - s.start_s >= 180 AS counts,      -- Schedule B section 2
       COALESCE(c.calls, 0) AS calls, COALESCE(c.calls_refused, 0) AS calls_refused,
       c.first_call_at, c.first_ring_at, c.reached_at, COALESCE(c.ring_measured, 0) AS ring_measured,
       strftime('%s', c.first_ring_at) - s.start_s AS to_first_ring_s,
       strftime('%s', c.reached_at) - s.start_s AS to_reached_s
FROM start s LEFT JOIN fin f USING (incident_id) LEFT JOIN calls c USING (incident_id)
JOIN utc_offset o ON datetime(s.start_s, 'unixepoch') >= o.from_utc AND datetime(s.start_s, 'unixepoch') < o.to_utc;
CREATE UNIQUE INDEX ix_fa ON farm_alarm (incident_id);
CREATE INDEX ix_fa_start ON farm_alarm (kind, started_at);

-- B-1 and B-2 by calendar month, every farm alarm that counts.
CREATE VIEW v_b1_b2_by_month AS
SELECT month_local, COUNT(*) AS farm_alarms,
       ROUND(100.0 * SUM(COALESCE(to_first_ring_s <= 180, 0)) / COUNT(*), 1) AS b1_pct,
       ROUND(100.0 * SUM(COALESCE(to_reached_s <= 600, 0)) / COUNT(*), 1) AS b2_pct,
       SUM(reached_at IS NULL) AS nobody_reached,
       MIN(ring_measured) AS ring_times_all_measured
FROM farm_alarm WHERE counts GROUP BY month_local;

-- Farms that lost power in the 60 minutes from each power alarm (first alarm of each farm).
CREATE VIEW v_power_60min AS
SELECT a.incident_id, a.started_at,
       (SELECT COUNT(DISTINCT b.farm_id) FROM farm_alarm b WHERE b.kind = 'POWER'
          AND b.started_at >= a.started_at AND b.started_at < datetime(a.started_at, '+60 minutes')) AS farms_60min
FROM farm_alarm a WHERE a.kind = 'POWER';

-- Regional events: every hour in which 10% or more of active farms lost power, and the power alarms in it.
CREATE TABLE regional_event_alarm AS
WITH hot AS (SELECT started_at FROM v_power_60min
             WHERE farms_60min >= 0.10 * (SELECT COUNT(*) FROM farm WHERE status = 'active'))
SELECT DISTINCT date(a.started_at_local) AS event_date, a.incident_id
FROM farm_alarm a JOIN hot h ON a.kind = 'POWER' AND a.started_at >= h.started_at
                            AND a.started_at < datetime(h.started_at, '+60 minutes');

CREATE VIEW v_regional_event AS
SELECT e.event_date, COUNT(DISTINCT a.farm_id) AS farms_in_event,
       (SELECT MAX(p.farms_60min) FROM v_power_60min p JOIN regional_event_alarm x USING (incident_id)
         WHERE x.event_date = e.event_date) AS farms_worst_60min,
       SUM(a.counts) AS farm_alarms,
       ROUND(100.0 * SUM(a.counts AND COALESCE(a.to_first_ring_s <= 180, 0)) / SUM(a.counts), 1) AS b1_pct,
       ROUND(100.0 * SUM(a.counts AND COALESCE(a.to_reached_s <= 600, 0)) / SUM(a.counts), 1) AS b2_pct,
       SUM(a.counts AND COALESCE(a.to_first_ring_s > 180, 1)) AS first_ring_late,
       MAX(a.to_first_ring_s) AS longest_first_ring_s, SUM(a.calls_refused) AS calls_refused
FROM regional_event_alarm e JOIN farm_alarm a USING (incident_id) GROUP BY e.event_date;

-- Calls holding a line at the moment each call reached the carrier. 503 = carrier refused it.
CREATE VIEW v_trunk_load AS
SELECT t.cdr_id, t.invite_at, t.sip_code, t.call_ref,
       (SELECT COUNT(*) FROM trunk_call b WHERE b.sip_code <> 503 AND b.invite_at <= t.invite_at
          AND b.invite_at > datetime(t.invite_at, '-1 hour') AND b.end_at > t.invite_at) AS lines_in_use
FROM trunk_call t;

-- B-4: messages that arrived and messages lost, by link, for the 12 months to the export.
CREATE VIEW v_b4_12_months AS
WITH edge AS (SELECT datetime(MAX(received_at), '-12 months') AS t FROM alarm_message)
SELECT h.link, COUNT(DISTINCT h.controller_id) AS houses,
       (SELECT COUNT(*) FROM v_message v, edge WHERE v.link = h.link AND v.received_at > edge.t) AS arrived,
       (SELECT COALESCE(SUM(l.lost), 0) FROM v_message_lost l, edge WHERE l.link = h.link AND l.seen_at > edge.t) AS lost
FROM house h JOIN farm f USING (farm_id) WHERE f.status = 'active' GROUP BY h.link;

-- B-5: longest time from losing a house to the first call, from the settings alone.
-- last check-in + missed x interval, then up to one sweep, the joining wait and one queue tick.
CREATE VIEW v_b5_rule AS
SELECT CAST((SELECT value FROM setting WHERE key = 'supervision.offline_after_missed') AS REAL) AS missed,
       CAST((SELECT value FROM setting WHERE key = 'supervision.sweep_min') AS REAL) AS sweep_min,
       (CAST((SELECT value FROM setting WHERE key = 'ingest.coalesce_s') AS REAL)
      + CAST((SELECT value FROM setting WHERE key = 'dispatch.poll_interval_s') AS REAL)) / 60 AS join_and_tick_min;
CREATE VIEW v_b5_house AS
SELECT 'ours' AS who, h.farm_id AS farm, h.house_no, h.link, h.heartbeat_min,
       r.missed * h.heartbeat_min + r.sweep_min + r.join_and_tick_min AS longest_min
FROM house h JOIN farm f USING (farm_id), v_b5_rule r WHERE f.status = 'active'
UNION ALL
SELECT p.customer, CAST(p.farm_no AS TEXT), p.house_no, p.link, p.heartbeat_min,
       r.missed * p.heartbeat_min + r.sweep_min + r.join_and_tick_min
FROM prospect_house p, v_b5_rule r;

-- A prospect's farms with what matters for capacity on one row each.
CREATE VIEW v_prospect_farm AS
SELECT f.*, h.link, h.houses, h.power_delay_s, h.heartbeat_min, c.contacts
FROM prospect_farm f
JOIN (SELECT customer, farm_no, MIN(link) AS link, COUNT(*) AS houses, MAX(power_delay_s) AS power_delay_s,
             MAX(heartbeat_min) AS heartbeat_min FROM prospect_house GROUP BY 1, 2) h USING (customer, farm_no)
JOIN (SELECT customer, farm_no, COUNT(*) AS contacts FROM prospect_contact GROUP BY 1, 2) c USING (customer, farm_no);

-- Phones that are on many farms' lists.
CREATE VIEW v_shared_phone AS
SELECT 'ours' AS who, phone, MIN(name) AS name, contact_no, COUNT(*) AS farms
FROM farm_contact JOIN farm USING (farm_id) WHERE status = 'active' GROUP BY phone, contact_no HAVING COUNT(*) > 1
UNION ALL
SELECT customer, phone, MIN(name), contact_no, COUNT(*) FROM prospect_contact
GROUP BY customer, phone, contact_no HAVING COUNT(*) > 1;
```

## Harpers\_Ford\_Schedule\_B\_memo.docx

[Open the file](output/Harpers_Ford_Schedule_B_memo.docx) · Word document, 40 KB

**To:** Glenda  
**From:** Omar Meyer  
**Copy:** Lorraine Contreras  
**Date:** October 15, 2026  
**About:** Agreement HFP-AG-2026-031, Schedule B, Revision 2

#### The answer

**We cannot say yes to Schedule B as our system is set up now, and we cannot take any of the 398 Harpers Ford farms and meet every line.** With our own 604 farms we meet three of the six lines today: B‑2, B‑4 and B‑5. We miss B‑1, B‑3 and B‑6. With all the Harpers Ford farms on, we would miss all six.

The biggest limit is phone lines. Our trunk, the group of lines we call out on, carries 24 calls at once. In the design event our own farms already need 33. With every Harpers Ford farm on, we would need 63. Both counts include our three desk phones, which share the trunk.

| **What is in place**                                                                                                                          | **Harpers Ford farms we can take**  |
|-----------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------|
| The system as it is now                                                                                                                       | **None**                            |
| 49 phone lines, records kept 24 months, and a backup person of its own on each farm’s call list                                               | **75**, the farms with wired houses |
| 63 phone lines and the two changes above, plus cellular houses that check in every 8 minutes or less, and half as many lost cellular messages | **All 398**                         |

The figures behind the last two rows are worked out, not measured. The reasons are on the next page.

#### Line by line

| **Line**                                                     | **Today, with our 604 farms**                                                                                                                                            | **With all 398 Harpers Ford farms on, system as it is now**                                                                   |
|--------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **B‑1** First ring within 3 minutes, 95% each month          | **No.** 94.3% in August 2026. The other 13 months were 99.7% or better. Measured since March 24, worked out before that.                                                 | **No.** 84% in a month with a storm like August 27. 99.5% on days with no regional event. Worked out.                         |
| **B‑2** Person reached within 10 minutes, 90% each month     | **Yes.** 90.7% in the lowest month (December 2025), 94.6% overall. Measured.                                                                                             | **No.** 92.5% on days with no regional event, but 2 of 14 months fall to 85% and 86%. 84% in a month like August. Worked out. |
| **B‑3** B‑1 and B‑2 in a regional event                      | **No.** August 27: first ring 85.3%, person reached 93.3%. Measured. The three other regional events since September 2025 passed. Design event: 81% and 84%. Worked out. | **No.** Design event: first ring 27%, person reached 48%. Worked out.                                                         |
| **B‑4** No more than 1 message in 1,000 lost, over 12 months | **Yes.** 0.75 in 1,000 (8 lost out of 10,682). Measured.                                                                                                                 | **No.** About 2.0 in 1,000. Worked out.                                                                                       |
| **B‑5** Lost house found and call started within 30 minutes  | **Yes.** 20.4 minutes at the longest. Worked out from the settings, not tested.                                                                                          | **No** for the 323 cellular farms: up to 50.4 minutes. Yes for the 75 wired farms: 20.4. Worked out.                          |
| **B‑6** Alarm and call records kept 24 months                | **No.** 400 days, about 13 months. This is the setting.                                                                                                                  | **No.** The same 400 days.                                                                                                    |

#### What is in the way, and what it has to be

| **Limit**                           | **Now**                                       | **Has to be**                                            | **Who changes it**           |
|-------------------------------------|-----------------------------------------------|----------------------------------------------------------|------------------------------|
| Phone lines (B‑1, B‑2, B‑3)         | 24                                            | 49 for the 75 wired farms, 63 for all 398                | Us, with the carrier         |
| Second call on each list (B‑2, B‑3) | One duty phone for 225 farms, another for 173 | A backup person for each farm, with the duty phone third | Harpers Ford                 |
| Cellular check-in (B‑5)             | Every 15 minutes                              | Every 8 minutes or less                                  | Harpers Ford (its data plan) |
| Lost cellular messages (B‑4)        | 3.6 in 1,000                                  | 1.8 in 1,000 or less                                     | Us. Cause not yet known      |
| Record keeping (B‑6)                | 400 days                                      | 731 days or more                                         | Us. A setting                |

**Phone lines.** On August 27, 128 of our farms lost power in five minutes. All 24 lines filled and the carrier refused 362 of our calls. 24 farms waited more than 3 minutes for a first ring, the longest 5 minutes 29 seconds. Jessica heard no complaints, but that storm is why August misses B‑1. The 24 comes from the carrier’s records: every refused call came while exactly 24 were up, and there were never more. The dispatcher is set to place 48 calls at once, twice what the trunk carries. When lines are added, that setting has to be the number of lines less three, which keeps three free for the desk phones.

Harpers Ford farms also leave us less time. Their controllers wait 2 minutes before they raise a power alarm, and we wait 20 seconds to group the houses on a farm. That uses 140 of the 180 seconds in B‑1 before we can place a call.

**Call lists.** In the design event, 90 farms would share the Siler City duty phone and 69 the Robbins one, and each phone takes one call at a time. With enough lines the first ring is on time at 99% of farms, but a person is reached in time at only 79%. More lines do not change that. With a backup person second and the duty phone third, it is about 95%. On days with no regional event the same change lifts B‑2 to about 94.6%, with 91.0% in the lowest month. If Harpers Ford keeps its lists as they are, about 30 wired farms is the most we could take, at 92% in the design event.

**Cellular check-in.** We treat a house as lost after three missed check-ins. At 15 minutes apart, that takes 30 to 50 minutes. Our own cellular houses check in every 5 minutes, which gives 20.4. We should not cut it to one missed check-in, because any late one would then call the farm. Schedule B says we take their controller settings as they are, so Oscar has to agree to this change.

**Lost cellular messages.** Seven of the eight lost messages came from cellular houses, which are 19% of our houses now and would be 55% with Harpers Ford on. In every case another house on the farm got through, so no farm missed its call. Seven is a small count: the 2.0 could really be anywhere from 0.8 to 4.0. All eight were lost since March 30, and at that pace (1.3 in 1,000) we would miss B‑4 ourselves within a year.

**Records.** The system deletes another day of records every night at 3:15. We should change the setting now, whatever Harpers Ford decides. Harpers Ford’s own records would then be complete from the day it joins. Ours go back only to September 7, 2025, so we cannot show a full 24 months until September 2027. Ring times are kept only by the carrier. We should save them every month, because they are our only proof for B‑1.

#### Before you answer Oscar (for us only)

- **Do not offer the September load test as proof.** It rang extensions on our office phone system and never used the trunk. Each test call held a line for 13.5 seconds; a real one averages 51.9. The test never had more than 18 calls up at once. Every test call was accepted the first time; with real alarms it is 56%.

- **Ask for B‑2 to be measured over three months if we start with 75 farms.** They would have about 29 alarms a month, so three unanswered ones put a month under 90%. That would happen about one month in five by chance alone.

- **Ask about 23 farms we already serve.** They are on Harpers Ford’s list with 107 houses, and we have 55 at those farms. With them counted once, all of Harpers Ford brings us to 979 farms.

- **Let us test B‑5 before you promise it.** In 13 months of call records there is not one call for a lost house. We should unplug a house and time it.

- **Harpers Ford is still growing.** It adds growers about every six weeks. Each 100 more farms needs about 6 more lines.

**How sure the storm figures are.** No storm has been as big as the design event, so those figures come from a model built on our own call records. Given the real arrivals and answers of August 27, it shows 407 refused calls and 20 late farms. The real day had 362 and 24. The line counts could be off by a few, so treat 49 and 63 as minimums. Carrier ring times start on March 24, 2026. Before that I took the ring as 3 seconds after the call started. September 2025 and October 2026 are part months.

## memo\_numbers.csv

[Open the file](output/memo_numbers.csv) · CSV table, 16 KB

| n | line | measure | value | unit | basis | source |
|---|---|---|---|---|---|---|
| 1 | size | Active farms on our service | 604 | farms | count | farm |
| 2 | size | Active houses on our service | 1312 | houses | count | house |
| 3 | size | Harpers Ford farms | 398 | farms | count | prospect\_farm |
| 4 | size | Harpers Ford houses | 1699 | houses | count | prospect\_house |
| 5 | size | Harpers Ford farms we already serve | 23 | farms | count | prospect\_farm, farm (premises ID) |
| 6 | size | Harpers Ford farms that cancelled with us | 2 | farms | count | prospect\_farm, farm (premises ID) |
| 7 | size | Houses we have at the farms we already serve | 55 | houses | count | prospect\_farm, farm (premises ID) |
| 8 | size | Houses Harpers Ford lists at those same farms | 107 | houses | count | prospect\_farm, farm (premises ID) |
| 9 | size | Farms on the service with all Harpers Ford farms on | 979 | farms | worked out | prospect\_farm, farm (premises ID) |
| 10 | size | Harpers Ford wired farms | 75 | farms | count | v\_prospect\_farm |
| 11 | size | Harpers Ford wired houses | 310 | houses | count | v\_prospect\_farm |
| 12 | size | Harpers Ford cell farms | 323 | farms | count | v\_prospect\_farm |
| 13 | size | Harpers Ford cell houses | 1389 | houses | count | v\_prospect\_farm |
| 14 | size | Farms with 'After-hours duty phone, Siler City' as 2nd call | 225 | farms | count | v\_shared\_phone |
| 15 | size | Farms with 'After-hours duty phone, Robbins' as 2nd call | 173 | farms | count | v\_shared\_phone |
| 16 | size | Harpers Ford farms with only two contacts | 351 | farms | count | v\_prospect\_farm |
| 17 | B-1 | Months measured (first and last are part months) | 14 | months | count | v\_b1\_b2\_by\_month |
| 18 | B-1 | Months at or over 95% | 13 | months | measured | v\_b1\_b2\_by\_month |
| 19 | B-2 | Months at or over 90% | 14 | months | measured | v\_b1\_b2\_by\_month |
| 20 | B-1 | Today, 2025-09 (171 farm alarms) | 100.0 | % | worked out (no carrier record before 2026-03-24) | v\_b1\_b2\_by\_month |
| 21 | B-2 | Today, 2025-09 (171 farm alarms) | 95.3 | % | measured | v\_b1\_b2\_by\_month |
| 22 | B-1 | Today, 2025-10 (235 farm alarms) | 100.0 | % | worked out (no carrier record before 2026-03-24) | v\_b1\_b2\_by\_month |
| 23 | B-2 | Today, 2025-10 (235 farm alarms) | 94.5 | % | measured | v\_b1\_b2\_by\_month |
| 24 | B-1 | Today, 2025-11 (226 farm alarms) | 100.0 | % | worked out (no carrier record before 2026-03-24) | v\_b1\_b2\_by\_month |
| 25 | B-2 | Today, 2025-11 (226 farm alarms) | 91.6 | % | measured | v\_b1\_b2\_by\_month |
| 26 | B-1 | Today, 2025-12 (227 farm alarms) | 100.0 | % | worked out (no carrier record before 2026-03-24) | v\_b1\_b2\_by\_month |
| 27 | B-2 | Today, 2025-12 (227 farm alarms) | 90.7 | % | measured | v\_b1\_b2\_by\_month |
| 28 | B-1 | Today, 2026-01 (467 farm alarms) | 100.0 | % | worked out (no carrier record before 2026-03-24) | v\_b1\_b2\_by\_month |
| 29 | B-2 | Today, 2026-01 (467 farm alarms) | 95.3 | % | measured | v\_b1\_b2\_by\_month |
| 30 | B-1 | Today, 2026-02 (211 farm alarms) | 100.0 | % | worked out (no carrier record before 2026-03-24) | v\_b1\_b2\_by\_month |
| 31 | B-2 | Today, 2026-02 (211 farm alarms) | 94.3 | % | measured | v\_b1\_b2\_by\_month |
| 32 | B-1 | Today, 2026-03 (239 farm alarms) | 100.0 | % | worked out (no carrier record before 2026-03-24) | v\_b1\_b2\_by\_month |
| 33 | B-2 | Today, 2026-03 (239 farm alarms) | 93.3 | % | measured | v\_b1\_b2\_by\_month |
| 34 | B-1 | Today, 2026-04 (229 farm alarms) | 100.0 | % | measured | v\_b1\_b2\_by\_month |
| 35 | B-2 | Today, 2026-04 (229 farm alarms) | 95.6 | % | measured | v\_b1\_b2\_by\_month |
| 36 | B-1 | Today, 2026-05 (349 farm alarms) | 100.0 | % | measured | v\_b1\_b2\_by\_month |
| 37 | B-2 | Today, 2026-05 (349 farm alarms) | 94.3 | % | measured | v\_b1\_b2\_by\_month |
| 38 | B-1 | Today, 2026-06 (276 farm alarms) | 100.0 | % | measured | v\_b1\_b2\_by\_month |
| 39 | B-2 | Today, 2026-06 (276 farm alarms) | 95.3 | % | measured | v\_b1\_b2\_by\_month |
| 40 | B-1 | Today, 2026-07 (308 farm alarms) | 99.7 | % | measured | v\_b1\_b2\_by\_month |
| 41 | B-2 | Today, 2026-07 (308 farm alarms) | 95.8 | % | measured | v\_b1\_b2\_by\_month |
| 42 | B-1 | Today, 2026-08 (421 farm alarms) | 94.3 | % | measured | v\_b1\_b2\_by\_month |
| 43 | B-2 | Today, 2026-08 (421 farm alarms) | 95.0 | % | measured | v\_b1\_b2\_by\_month |
| 44 | B-1 | Today, 2026-09 (231 farm alarms) | 100.0 | % | measured | v\_b1\_b2\_by\_month |
| 45 | B-2 | Today, 2026-09 (231 farm alarms) | 97.4 | % | measured | v\_b1\_b2\_by\_month |
| 46 | B-1 | Today, 2026-10 (85 farm alarms) | 100.0 | % | measured | v\_b1\_b2\_by\_month |
| 47 | B-2 | Today, 2026-10 (85 farm alarms) | 96.5 | % | measured | v\_b1\_b2\_by\_month |
| 48 | B-2 | Today, whole record | 94.6 | % | measured | farm\_alarm |
| 49 | B-2 | Today, share of farm alarms where nobody was ever reached | 4.4 | % | measured | farm\_alarm |
| 50 | B-1 | Harpers Ford on, day with no regional event | 99.5 | % | worked out | replay of our alarms with their delays and contact counts |
| 51 | B-2 | Harpers Ford on, day with no regional event | 92.5 | % | worked out | replay of our alarms with their delays and contact counts |
| 52 | B-2 | Harpers Ford on, months under 90% before any storm | 2 | months | worked out | replay of our alarms with their delays and contact counts |
| 53 | B-2 | Harpers Ford on, 2025-11, no storm day | 84.9 | % | worked out | replay of our alarms with their delays and contact counts |
| 54 | B-2 | Harpers Ford on, 2025-12, no storm day | 86.0 | % | worked out | replay of our alarms with their delays and contact counts |
| 55 | B-2 | Harpers Ford on, 2026-01, no storm day | 91.0 | % | worked out | replay of our alarms with their delays and contact counts |
| 56 | B-2 | Their delays, farms with three contacts | 94.6 | % | worked out | replay of our alarms with their delays and contact counts |
| 57 | B-2 | Their delays, farms with two contacts | 92.2 | % | worked out | replay of our alarms with their delays and contact counts |
| 58 | B-2 | Their delays, three contacts, lowest month | 91.0 | % | worked out | replay of our alarms with their delays and contact counts |
| 59 | B-1 | Their power delay plus our joining wait, before we can place a call | 140.0 | seconds | setting | prospect\_house, setting |

… (111 more rows in the original file)
