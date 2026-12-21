# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VTS-07\_voice\_trunk\_traffic\_engineering\_revD.docx

[Open the file](inputs/VTS-07_voice_trunk_traffic_engineering_revD.docx) · Word document, 38 KB

#### VTS-07 Voice Trunk Traffic Engineering

Owner: Rebecca Boudreaux, Voice Services. Effective 2025-02-03. Replaces rev C (2022).

##### 1. Purpose

Voice Services studies every trunk group once a quarter and sets its size from measured traffic. This standard fixes the method so that one quarter can be compared with the next.

##### 2. Study period and data

- Four full weeks, Monday to Sunday, in hourly intervals. Weekends count. Saturday is the busiest day for most store groups.

- Busy hours are clock hours and are reported in Mountain time.

- Leave out any clock hour touched by a trunk or circuit outage, or by traffic that was not real demand (floods, load tests). Hours with no record are no data, not zero.

- Keep high days that were real demand: sales, weather, catalog drops.

##### 3. Offered load

Work in Erlangs, from trunk seizure time, not conversation time. Where calls were blocked, gross up the carried load for that hour:

Offered load = carried load / (1 - blocked attempts / total attempts)

##### 4. Busy hour and base load

- Busy hour: the clock hour with the highest average offered load over the study period (time-consistent busy hour).

- Base load: the average offered load in that hour over the ten highest days.

- Where groups are to be combined, add their loads hour by hour first, then find the busy hour of the total.

##### 5. Adjustments

Multiply the base load by the demand adjustments agreed for the planning period to get the design load. Where stores are joining a group, carry each new store at the group's present average load per store. Where a group has more than one adjustment, they multiply.

##### 6. Grade of service and sizing

Size with Erlang B. Round the result up to the next block of 5 sessions, which is how Sandreed sells them.

| Service class                                        | Grade of service                                     |
|------------------------------------------------------|------------------------------------------------------|
| Customer-facing toll-free                            | P.001                                                |
| General (stores, offices, outbound, conference, fax) | P.01                                                 |
| Emergency (911)                                      | Fixed at 10 sessions per site. Not sized by traffic. |

##### 7. When to change a group

- Add whenever the rounded requirement is above the present size.

- Reduce only when the rounded requirement is at least 10 sessions and at least 15% below the present size. Otherwise leave the group alone.

##### 8. SBC licenses and access circuits

After sizing, total the sessions on each SBC, including groups that are not changing, and check that they fit:

- Total sessions must not exceed the SBC session license.

- Total sessions at the planning rate below must not exceed the EF (voice) class on the access circuit. EF is set in steps of 5 Mbps and must stay at or below 33% of the circuit rate.

| Codec        | Planning rate per call, each way |
|--------------|----------------------------------|
| G.711, 20 ms | 90 kbps                          |
| G.729, 20 ms | 35 kbps                          |

##### 9. What the study records

For each group: busy hour, blocking measured in the busy hour over the study period, base load, design load, grade of service, sessions required, present size, recommended size and action. Keep the ten days used and the hourly loads with the study. E911 groups are listed but not sized.

##### Appendix A. SBC hourly export fields

| Field              | Meaning                                                                    |
|--------------------|----------------------------------------------------------------------------|
| interval_start_utc | Start of the clock hour, UTC                                               |
| att_in, att_out    | Call attempts in each direction, including blocked ones                    |
| blocked_cap        | Attempts rejected because the group was at its session limit               |
| answered           | Attempts that were answered                                                |
| seiz_sec           | Seconds sessions were held in the hour, from seizure to release, all calls |
| conv_sec           | Seconds from answer to release in the hour                                 |
| peak_conc          | Most sessions up at once in the hour                                       |
| cac_limit          | Session limit on the group during the hour                                 |

## dc\_pri\_measurements\_20260713-20260809.xlsx

[Open the file](inputs/dc_pri_measurements_20260713-20260809.xlsx) · Excel workbook, 46 KB

**Sheet: Amarillo DC**

| PBX-AMA  Trunk Group Hourly Measurements  TG 21 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Amarillo DC \| ISDN-PRI two-way \| 2 x PRI (23B+D), no NFAS \| 46 B-channels \| system clock Central (CDT) |   |   |   |   |   |   |
| Date | Meas hour (start) | Incoming seiz | Outgoing seiz | Total usage (CCS) | Blocked | Max B-ch busy |
| 2026-07-13 | 0 | 7 | 9 | 48 | 0 | 5 |
| 2026-07-13 | 1 | 7 | 4 | 15 | 0 | 3 |
| 2026-07-13 | 2 | 6 | 2 | 20 | 0 | 2 |
| 2026-07-13 | 3 | 18 | 16 | 74 | 0 | 5 |
| 2026-07-13 | 4 | 31 | 20 | 76 | 0 | 6 |
| 2026-07-13 | 5 | 96 | 52 | 237 | 0 | 15 |
| 2026-07-13 | 6 | 129 | 82 | 376 | 0 | 19 |
| 2026-07-13 | 7 | 194 | 107 | 528 | 0 | 22 |
| 2026-07-13 | 8 | 211 | 108 | 594 | 0 | 27 |
| 2026-07-13 | 9 | 147 | 112 | 483 | 0 | 22 |
| 2026-07-13 | 10 | 125 | 82 | 387 | 0 | 19 |
| 2026-07-13 | 11 | 115 | 56 | 290 | 0 | 16 |
| 2026-07-13 | 12 | 121 | 66 | 339 | 0 | 16 |
| 2026-07-13 | 13 | 121 | 81 | 350 | 0 | 21 |
| 2026-07-13 | 14 | 125 | 67 | 311 | 0 | 16 |
| 2026-07-13 | 15 | 91 | 48 | 295 | 0 | 14 |
| 2026-07-13 | 16 | 74 | 49 | 261 | 0 | 15 |
| 2026-07-13 | 17 | 49 | 29 | 154 | 0 | 9 |
| 2026-07-13 | 18 | 26 | 29 | 103 | 0 | 7 |
| 2026-07-13 | 19 | 23 | 14 | 68 | 0 | 5 |
| 2026-07-13 | 20 | 20 | 16 | 55 | 0 | 4 |
| 2026-07-13 | 21 | 15 | 11 | 46 | 0 | 4 |
| 2026-07-13 | 22 | 13 | 8 | 42 | 0 | 4 |
| 2026-07-13 | 23 | 12 | 6 | 20 | 0 | 2 |
| 2026-07-14 | 0 | 11 | 4 | 29 | 0 | 3 |
| 2026-07-14 | 1 | 8 | 6 | 44 | 0 | 3 |
| 2026-07-14 | 2 | 10 | 9 | 34 | 0 | 4 |
| 2026-07-14 | 3 | 23 | 12 | 65 | 0 | 6 |
| 2026-07-14 | 4 | 36 | 20 | 90 | 0 | 7 |
| 2026-07-14 | 5 | 77 | 36 | 168 | 0 | 11 |
| 2026-07-14 | 6 | 125 | 77 | 316 | 0 | 17 |
| 2026-07-14 | 7 | 174 | 91 | 437 | 0 | 20 |
| 2026-07-14 | 8 | 193 | 105 | 465 | 0 | 21 |
| 2026-07-14 | 9 | 178 | 99 | 490 | 0 | 24 |
| 2026-07-14 | 10 | 105 | 71 | 313 | 0 | 17 |
| 2026-07-14 | 11 | 119 | 70 | 334 | 0 | 17 |
| 2026-07-14 | 12 | 99 | 60 | 255 | 0 | 14 |
| 2026-07-14 | 13 | 120 | 66 | 371 | 0 | 18 |
| 2026-07-14 | 14 | 109 | 51 | 267 | 0 | 16 |
| 2026-07-14 | 15 | 82 | 60 | 247 | 0 | 14 |
| 2026-07-14 | 16 | 67 | 33 | 158 | 0 | 10 |
| 2026-07-14 | 17 | 37 | 17 | 87 | 0 | 6 |
| 2026-07-14 | 18 | 44 | 22 | 114 | 0 | 8 |
| 2026-07-14 | 19 | 26 | 23 | 83 | 0 | 6 |
| 2026-07-14 | 20 | 20 | 13 | 68 | 0 | 5 |
| 2026-07-14 | 21 | 17 | 12 | 74 | 0 | 7 |
| 2026-07-14 | 22 | 13 | 10 | 32 | 0 | 4 |
| 2026-07-14 | 23 | 6 | 6 | 23 | 0 | 3 |
| 2026-07-15 | 0 | 6 | 3 | 6 | 0 | 3 |
| 2026-07-15 | 1 | 6 | 3 | 15 | 0 | 2 |
| 2026-07-15 | 2 | 8 | 6 | 21 | 0 | 5 |
| 2026-07-15 | 3 | 15 | 9 | 46 | 0 | 4 |
| 2026-07-15 | 4 | 58 | 18 | 127 | 0 | 9 |
| 2026-07-15 | 5 | 62 | 51 | 190 | 0 | 9 |
| 2026-07-15 | 6 | 136 | 63 | 327 | 0 | 19 |
| 2026-07-15 | 7 | 185 | 95 | 467 | 0 | 24 |
| 2026-07-15 | 8 | 186 | 134 | 566 | 0 | 26 |

… (615 more rows in the original file)

**Sheet: Grand Island DC**

| PBX-GRI  Trunk Group Hourly Measurements  TG 22 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Grand Island DC \| ISDN-PRI two-way \| 1 x PRI (23B+D) \| 23 B-channels \| system clock Central (CDT) |   |   |   |   |   |   |
| Date | Meas hour (start) | Incoming seiz | Outgoing seiz | Total usage (CCS) | Blocked | Max B-ch busy |
| 2026-07-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-13 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-13 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-13 | 3 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-13 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-13 | 5 | 15 | 10 | 35 | 0 | 4 |
| 2026-07-13 | 6 | 38 | 18 | 90 | 0 | 8 |
| 2026-07-13 | 7 | 42 | 25 | 127 | 0 | 7 |
| 2026-07-13 | 8 | 64 | 44 | 194 | 0 | 12 |
| 2026-07-13 | 9 | 92 | 62 | 249 | 0 | 14 |
| 2026-07-13 | 10 | 79 | 48 | 218 | 0 | 13 |
| 2026-07-13 | 11 | 87 | 59 | 245 | 0 | 13 |
| 2026-07-13 | 12 | 92 | 62 | 271 | 0 | 15 |
| 2026-07-13 | 13 | 136 | 92 | 371 | 0 | 20 |
| 2026-07-13 | 14 | 124 | 76 | 357 | 0 | 19 |
| 2026-07-13 | 15 | 95 | 54 | 290 | 0 | 18 |
| 2026-07-13 | 16 | 63 | 52 | 190 | 0 | 11 |
| 2026-07-13 | 17 | 31 | 16 | 96 | 0 | 7 |
| 2026-07-13 | 18 | 13 | 9 | 34 | 0 | 4 |
| 2026-07-13 | 19 | 12 | 7 | 39 | 0 | 4 |
| 2026-07-13 | 20 | 13 | 7 | 33 | 0 | 4 |
| 2026-07-13 | 21 | 11 | 5 | 32 | 0 | 3 |
| 2026-07-13 | 22 | 7 | 1 | 23 | 0 | 3 |
| 2026-07-13 | 23 | 0 | 0 | 3 | 0 | 1 |
| 2026-07-14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-14 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-14 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-14 | 3 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-14 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-14 | 5 | 7 | 8 | 25 | 0 | 3 |
| 2026-07-14 | 6 | 32 | 32 | 94 | 0 | 7 |
| 2026-07-14 | 7 | 45 | 20 | 137 | 0 | 9 |
| 2026-07-14 | 8 | 53 | 38 | 157 | 0 | 10 |
| 2026-07-14 | 9 | 65 | 51 | 181 | 0 | 10 |
| 2026-07-14 | 10 | 71 | 52 | 180 | 0 | 9 |
| 2026-07-14 | 11 | 60 | 50 | 194 | 0 | 12 |
| 2026-07-14 | 12 | 105 | 57 | 271 | 0 | 13 |
| 2026-07-14 | 13 | 97 | 81 | 281 | 0 | 17 |
| 2026-07-14 | 14 | 91 | 68 | 239 | 0 | 14 |
| 2026-07-14 | 15 | 104 | 61 | 253 | 0 | 14 |
| 2026-07-14 | 16 | 55 | 38 | 171 | 0 | 12 |
| 2026-07-14 | 17 | 34 | 25 | 107 | 0 | 8 |
| 2026-07-14 | 18 | 17 | 9 | 47 | 0 | 5 |
| 2026-07-14 | 19 | 20 | 9 | 44 | 0 | 4 |
| 2026-07-14 | 20 | 11 | 9 | 26 | 0 | 3 |
| 2026-07-14 | 21 | 7 | 6 | 29 | 0 | 4 |
| 2026-07-14 | 22 | 5 | 3 | 8 | 0 | 3 |
| 2026-07-14 | 23 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-15 | 1 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-15 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-15 | 3 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-15 | 4 | 0 | 0 | 0 | 0 | 0 |
| 2026-07-15 | 5 | 18 | 5 | 37 | 0 | 4 |
| 2026-07-15 | 6 | 24 | 17 | 89 | 0 | 7 |
| 2026-07-15 | 7 | 49 | 40 | 153 | 0 | 10 |
| 2026-07-15 | 8 | 55 | 32 | 172 | 0 | 11 |

… (615 more rows in the original file)

## fall\_2026\_voice\_adjustments.xlsx

[Open the file](inputs/fall_2026_voice_adjustments.xlsx) · Excel workbook, 6 KB

**Sheet: Fall 2026**

| Voice demand adjustments, fall 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| For Q3 trunk study. Sizing needs to hold through end of January 2027. |   |   |   |   |   |
| TG | Name | Adjustment | Effective | From | Basis |
| 101 | TF-CARE | +10% | 2026-10-01 | Jerry Phillips | Holiday catalog and delivery calls |
| 103 | TF-PHARM | +8% | 2026-09-14 | Jerry Phillips | Fall vaccine and dewormer refills |
| 104 | TF-WEB | +20% | 2026-11-01 | Jerry Phillips | Holiday web orders |
| 105 | ST-FRONT | +6% | 2026-10-01 | Keith Griffin | Fall and holiday store traffic |
| 107 | ST-WEST | +6% | 2026-10-01 | Keith Griffin | Fall and holiday store traffic |
| 201 | ST-PLAINS | +6% | 2026-10-01 | Keith Griffin | Fall and holiday store traffic |
| 202 | ST-SOUTH | +6% | 2026-10-01 | Keith Griffin | Fall and holiday store traffic |
| 202 | ST-SOUTH | +11 stores | 2026-09-21 | Keith Griffin | Cimarron Feed &amp; Ranch stores join the group (38 now, 49 after). Similar size and hours to ours |
| 204 | DC-OMA | New group | 2026-10-05 | Darnell Thibodeaux | Both DC PRIs port to one SIP group. No volume change expected |
| All others |   | None |   | Rebecca Boudreaux |   |

## noc\_event\_log\_20260713-20260809.xlsx

[Open the file](inputs/noc_event_log_20260713-20260809.xlsx) · Excel workbook, 7 KB

**Sheet: Events**

| NOC event log, voice and WAN |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 2026-07-13 to 2026-08-09. All times Mountain (MDT). Exported 2026-08-10 by M. Pena |   |   |   |   |   |   |
| Ticket | Start | End | Where | Trunk groups affected | Description | Owner |
| NOC-48102 | 2026-07-13 07:40 | 2026-07-13 09:05 | Store 112 Scottsbluff | None | Store LAN switch failed, phones down at one store. Switch swapped. | Marvin Pena |
| NOC-48117 | 2026-07-14 13:20 | 2026-07-14 13:55 | Omaha office | None | One-way audio on 6 desk phones. Reseated PoE switch uplink. | Lauren Hart |
| NOC-48131 | 2026-07-16 22:00 | 2026-07-16 23:30 | SBC-FTC-01 | None | TLS certificate renewal on standby unit. No failover, no calls dropped. | Lauren Hart |
| NOC-48150 | 2026-07-18 10:10 | 2026-07-18 14:30 | TG 105 | 105 | Stores report fast busy on outbound, Saturday peak. Group at its limit of 90. Q2 increase already on order with Sandreed. | Marvin Pena |
| NOC-48163 | 2026-07-20 09:15 | 2026-07-20 11:00 | TG 103 | 103 | Rx desk supervisor reports callers getting busy signal, Monday morning. Group at its limit of 40. Sent to Voice Services. | Marvin Pena |
| NOC-48171 | 2026-07-21 08:50 | 2026-07-21 11:25 | SBC-OMA-01 access circuit | 201, 202, 203, 219 | Fiber cut by road crew in Sarpy County. All Omaha SIP trunks down. Stores used cell phones. Sandreed ticket 7719043. | Marvin Pena |
| NOC-48180 | 2026-07-22 14:00 | 2026-07-22 16:00 | Stats collector | All SBC groups | Collector host patched and rebooted. No hourly records for 14:00 and 15:00. Calls not affected. | Lauren Hart |
| NOC-48196 | 2026-07-24 16:45 | 2026-07-24 18:10 | Store 087 Twin Falls | None | Store WAN on LTE backup. | Marvin Pena |
| NOC-48203 | 2026-07-26 02:00 | 2026-07-26 03:15 | SBC-FTC-01 | None | Planned firmware update with failover. About 40 test calls on TG 109. | Lauren Hart |
| NOC-48211 | 2026-07-27 05:00 | 2026-07-27 05:20 | TG 105 | 105 | Sandreed order SO-60822 complete. Limit raised from 90 to 105 on both ends. | Jin Hansen |
| NOC-48219 | 2026-07-28 11:30 | 2026-07-28 12:15 | Grand Island DC | None | Dock paging speaker out. Amplifier fuse. | Darnell Thibodeaux |
| NOC-48234 | 2026-07-30 09:12 | 2026-07-30 12:40 | TG 102 | 102 | Robocall flood on the credit card line. Thousands of calls from spoofed numbers sitting in the IVR, group full. Sandreed blocked the source at 12:40. | Marvin Pena |
| NOC-48246 | 2026-08-01 08:00 | 2026-08-02 18:00 | All stores | 105, 107, 201, 202 | FYI only. Ranch Days sale weekend, store phones busy. No faults. | Keith Griffin |
| NOC-48259 | 2026-08-04 07:30 | 2026-08-04 17:00 | TG 105 | 105 | FYI only. Hail along the Front Range Monday night. Heavy calls to stores for tarps, panels and stock tanks. No faults. | Marvin Pena |
| NOC-48266 | 2026-08-05 15:10 | 2026-08-05 15:50 | Amarillo DC | None | D-channel bounced on PRI 2 for a few seconds. Carrier found nothing. Closed. | Darnell Thibodeaux |
| NOC-48274 | 2026-08-07 12:05 | 2026-08-07 13:00 | Store 141 Guymon | None | ATA for alarm panel replaced. | Marvin Pena |

## sbc\_tg\_hourly\_20260713-20260809.csv

[Open the file](inputs/sbc_tg_hourly_20260713-20260809.csv) · CSV table, 696 KB

| interval\_start\_utc | sbc | tg\_id | tg\_name | att\_in | att\_out | blocked\_cap | answered | seiz\_sec | conv\_sec | peak\_conc | cac\_limit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 101 | TF-CARE | 49 | 0 | 0 | 46 | 10124 | 9795 | 8 | 185 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 102 | TF-CREDIT | 15 | 0 | 0 | 15 | 4447 | 4362 | 4 | 60 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 103 | TF-PHARM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 104 | TF-WEB | 34 | 0 | 0 | 31 | 9910 | 9692 | 6 | 45 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 105 | ST-FRONT | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 90 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 107 | ST-WEST | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 108 | OB-CARE | 0 | 6 | 0 | 5 | 1658 | 1558 | 3 | 50 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 109 | DID-HQ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 70 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 110 | CONF | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 111 | FAX-ALARM | 9 | 10 | 0 | 13 | 1502 | 1208 | 3 | 10 |
| 2026-07-13T06:00:00Z | SBC-FTC-01 | 119 | E911-FTC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| 2026-07-13T06:00:00Z | SBC-OMA-01 | 201 | ST-PLAINS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 110 |
| 2026-07-13T06:00:00Z | SBC-OMA-01 | 202 | ST-SOUTH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| 2026-07-13T06:00:00Z | SBC-OMA-01 | 203 | DID-OMA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 |
| 2026-07-13T06:00:00Z | SBC-OMA-01 | 219 | E911-OMA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 101 | TF-CARE | 39 | 0 | 0 | 39 | 15067 | 14859 | 11 | 185 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 102 | TF-CREDIT | 10 | 0 | 0 | 10 | 2964 | 2913 | 2 | 60 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 103 | TF-PHARM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 104 | TF-WEB | 22 | 0 | 0 | 22 | 8034 | 7914 | 6 | 45 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 105 | ST-FRONT | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 90 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 107 | ST-WEST | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 108 | OB-CARE | 0 | 12 | 0 | 9 | 1843 | 1679 | 3 | 50 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 109 | DID-HQ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 70 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 110 | CONF | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 111 | FAX-ALARM | 8 | 14 | 0 | 20 | 1381 | 1102 | 2 | 10 |
| 2026-07-13T07:00:00Z | SBC-FTC-01 | 119 | E911-FTC | 0 | 1 | 0 | 1 | 441 | 433 | 1 | 10 |
| 2026-07-13T07:00:00Z | SBC-OMA-01 | 201 | ST-PLAINS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 110 |
| 2026-07-13T07:00:00Z | SBC-OMA-01 | 202 | ST-SOUTH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| 2026-07-13T07:00:00Z | SBC-OMA-01 | 203 | DID-OMA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 |
| 2026-07-13T07:00:00Z | SBC-OMA-01 | 219 | E911-OMA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 101 | TF-CARE | 31 | 0 | 0 | 31 | 10512 | 10341 | 5 | 185 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 102 | TF-CREDIT | 5 | 0 | 0 | 5 | 1790 | 1759 | 4 | 60 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 103 | TF-PHARM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 104 | TF-WEB | 14 | 0 | 0 | 13 | 6438 | 6347 | 5 | 45 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 105 | ST-FRONT | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 90 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 107 | ST-WEST | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 108 | OB-CARE | 0 | 6 | 0 | 6 | 1973 | 1865 | 2 | 50 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 109 | DID-HQ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 70 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 110 | CONF | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 111 | FAX-ALARM | 6 | 9 | 0 | 12 | 1545 | 1275 | 2 | 10 |
| 2026-07-13T08:00:00Z | SBC-FTC-01 | 119 | E911-FTC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| 2026-07-13T08:00:00Z | SBC-OMA-01 | 201 | ST-PLAINS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 110 |
| 2026-07-13T08:00:00Z | SBC-OMA-01 | 202 | ST-SOUTH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| 2026-07-13T08:00:00Z | SBC-OMA-01 | 203 | DID-OMA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 |
| 2026-07-13T08:00:00Z | SBC-OMA-01 | 219 | E911-OMA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 101 | TF-CARE | 26 | 0 | 0 | 25 | 10230 | 10079 | 7 | 185 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 102 | TF-CREDIT | 6 | 0 | 0 | 6 | 1399 | 1370 | 2 | 60 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 103 | TF-PHARM | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 104 | TF-WEB | 14 | 0 | 0 | 14 | 2845 | 2781 | 3 | 45 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 105 | ST-FRONT | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 90 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 107 | ST-WEST | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 108 | OB-CARE | 0 | 7 | 0 | 6 | 1231 | 1118 | 2 | 50 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 109 | DID-HQ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 70 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 110 | CONF | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 60 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 111 | FAX-ALARM | 7 | 9 | 0 | 12 | 1127 | 896 | 2 | 10 |
| 2026-07-13T09:00:00Z | SBC-FTC-01 | 119 | E911-FTC | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10 |
| 2026-07-13T09:00:00Z | SBC-OMA-01 | 201 | ST-PLAINS | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 110 |
| 2026-07-13T09:00:00Z | SBC-OMA-01 | 202 | ST-SOUTH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 100 |
| 2026-07-13T09:00:00Z | SBC-OMA-01 | 203 | DID-OMA | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40 |

… (9,991 more rows in the original file)

## voice\_trunk\_inventory.xlsx

[Open the file](inputs/voice_trunk_inventory.xlsx) · Excel workbook, 9 KB

**Sheet: Trunk groups**

| Voice trunk inventory |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Voice Services \| last updated 2026-08-07 \| SIP trunks: Sandreed Communications, MSA 22-0417 |   |   |   |   |   |   |   |   |   |   |
| TG | Name | Terminates on | Direction | Serves | Service class | Sessions / channels now | Codec | Stores | Status | Notes |
| 101 | TF-CARE | SBC-FTC-01 | Inbound toll-free | Customer Care main line (contact center) | Customer-facing toll-free | 185 | G.711 |   | In service | 180 to 185 on 6/8, from Q2 study |
| 102 | TF-CREDIT | SBC-FTC-01 | Inbound toll-free | Ranch Account credit card and billing | Customer-facing toll-free | 60 | G.711 |   | In service | Balance lookup moved to the app in May |
| 103 | TF-PHARM | SBC-FTC-01 | Inbound toll-free | Livestock and pet Rx refill desk. Closed Sun | Customer-facing toll-free | 40 | G.711 |   | In service |   |
| 104 | TF-WEB | SBC-FTC-01 | Inbound toll-free | Web order help, 24x7 | Customer-facing toll-free | 45 | G.711 |   | In service |   |
| 105 | ST-FRONT | SBC-FTC-01 | Two-way | Stores, Colorado and SE Wyoming | General | 105 | G.711 | 34 | In service | 90 to 105 on 7/27, from Q2 study |
| 106 | ST-MTN | SBC-FTC-01 | Two-way | Stores, W Wyoming and Montana | General | 0 | G.711 | 0 | Retired 2026-03-16 | Stores moved to TG 107 |
| 107 | ST-WEST | SBC-FTC-01 | Two-way | Stores, Utah, Idaho, Montana, W Wyoming | General | 100 | G.711 | 41 | In service |   |
| 108 | OB-CARE | SBC-FTC-01 | Outbound | Customer Care callbacks and delivery calls | General | 50 | G.711 |   | In service |   |
| 109 | DID-HQ | SBC-FTC-01 | Two-way | Store Support Center, Fort Collins (DID + LD) | General | 70 | G.711 |   | In service |   |
| 110 | CONF | SBC-FTC-01 | Two-way | Audio conference bridge | General | 60 | G.711 |   | In service | Most standing bridges moved to Teams in June |
| 111 | FAX-ALARM | SBC-FTC-01 | Two-way | ATAs: fax, alarm panels, elevator phones | General | 10 | G.711 |   | In service | No T.38 on panels |
| 119 | E911-FTC | SBC-FTC-01 | Outbound | 911 and ELIN callback | Emergency | 10 | G.711 |   | In service |   |
| 201 | ST-PLAINS | SBC-OMA-01 | Two-way | Stores, Nebraska, Kansas, Dakotas | General | 110 | G.711 | 44 | In service |   |
| 202 | ST-SOUTH | SBC-OMA-01 | Two-way | Stores, Oklahoma, Texas Panhandle, E New Mexico | General | 100 | G.711 | 38 | In service |   |
| 203 | DID-OMA | SBC-OMA-01 | Two-way | Omaha merchandising office (DID + LD) | General | 40 | G.711 |   | In service |   |
| 204 | DC-OMA | SBC-OMA-01 | Two-way | Amarillo DC + Grand Island DC | General |   | G.711 |   | Planned 2026-10-05 | Replaces PRI TG 21 and TG 22 |
| 219 | E911-OMA | SBC-OMA-01 | Outbound | 911 and ELIN callback | Emergency | 10 | G.711 |   | In service |   |
| 21 | DC-AMA | PBX-AMA | Two-way | Amarillo DC, 2 PRI | General | 46 | TDM |   | In service to 2026-10-05 | Ported to TG 204 |
| 22 | DC-GRI | PBX-GRI | Two-way | Grand Island DC, 1 PRI | General | 23 | TDM |   | In service to 2026-10-05 | Ported to TG 204 |

**Sheet: SBC and access**

| SBC licenses and carrier access circuits |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| One SBC HA pair per site. Standby shares the active license. |   |   |   |   |   |   |   |
| Site | SBC | Session license | Sandreed access circuit | Circuit rate (Mbps) | EF (voice) class now (Mbps) | Circuit ID | Notes |
| Fort Collins | SBC-FTC-01 | 900 | Metro Ethernet | 250 | 75 | SRC-FTCL-ME-20418 | Carries SIP trunks and store internet breakout |
| Omaha | SBC-OMA-01 | 350 | Metro Ethernet | 100 | 25 | SRC-OMAH-ME-11763 | EF set when circuit was turned up in 2023 |

**Sheet: Q2 2026 study**

| Q2 2026 trunk study results |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Study period 2026-04-13 to 2026-05-10. Busy hours Mountain. Design load includes the adjustments used at the time. |   |   |   |   |   |   |   |   |
| TG | Name | Busy hour | Design load (E) | GOS | Sessions required | Sessions at study | Recommended | Action |
| 101 | TF-CARE | 10:00 | 150.1 | P.001 | 184 | 180 | 185 | Add |
| 102 | TF-CREDIT | 10:00 | 36.9 | P.001 | 56 | 60 | 60 | No change |
| 103 | TF-PHARM | 09:00 | 23.9 | P.001 | 40 | 40 | 40 | No change |
| 104 | TF-WEB | 19:00 | 28.1 | P.001 | 45 | 45 | 45 | No change |
| 105 | ST-FRONT | 10:00 | 88.4 | P.01 | 105 | 90 | 105 | Add |
| 107 | ST-WEST | 10:00 | 81.7 | P.01 | 98 | 100 | 100 | No change |
| 108 | OB-CARE | 10:00 | 36.2 | P.01 | 49 | 50 | 50 | No change |
| 109 | DID-HQ | 10:00 | 53 | P.01 | 67 | 70 | 70 | No change |
| 110 | CONF | 09:00 | 42.6 | P.01 | 56 | 60 | 60 | No change |
| 111 | FAX-ALARM | 13:00 | 3.1 | P.01 | 8 | 10 | 10 | No change |
| 201 | ST-PLAINS | 09:00 | 90.3 | P.01 | 107 | 110 | 110 | No change |
| 202 | ST-SOUTH | 09:00 | 80.6 | P.01 | 97 | 100 | 100 | No change |
| 203 | DID-OMA | 09:00 | 27 | P.01 | 38 | 40 | 40 | No change |
