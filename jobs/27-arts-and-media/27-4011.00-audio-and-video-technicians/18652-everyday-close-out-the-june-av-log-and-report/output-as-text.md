# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AV\_Log\_2026.xlsx

[Open the file](output/AV_Log_2026.xlsx) · Excel workbook, 100 KB

**Sheet: Guide**

| Hills Panorama Theater: AV Log 2026 |   |
|---|---|
| House A | Main house, 112 seats. Granite &amp; Gold, 24:00. Picture is two edge-blended laser projectors: A-P1 left, A-P2 right. Rack to projector over HDBaseT extenders. |
| House B | Small house, 48 seats. Dark Sky Badlands, 18:00. One lamp projector, B-P1. |
| 2026 hours | Jan-Mar Fri-Sun. April Thu-Sun. May 1-14 Wed-Sun, daily from May 15. June-Aug daily, A on the hour 10:00-18:00, B on the half hour 10:30-17:30. From June 12, Fri and Sat go late: A to 20:00, B to 19:30. |
| SHOW LOG |   |
| What goes in | One row for every public showing on the schedule (PUB), run or not, and one for every booked group showing (GRP). Morning checks and test runs are not logged. |
| Times | Mountain time, hours and minutes, seconds dropped. The show controller stamps its export in UTC. The controller is the time of record; use the booth notebook where the controller did not see the show. |
| Start / End | Start and end of the run the audience saw. If a show is stopped and started again from the top, Start is the second start. If it is paused and carried on, keep the first start. |
| Status R | Ran to the end, started within 5 minutes of schedule. A pause in the middle is still R. |
| Status L | Ran to the end, started more than 5 minutes late. |
| Status P | Cut short by an AV fault and not finished. |
| Status X | Cancelled for an AV fault. |
| Status C | Cancelled or cut short for a reason that is not AV: nobody came, short staffed, weather, power company. |
| Cause | Fill in for L, P, X and C. Leave blank for R. SIG signal path (cable, extender, switcher). PROJ projector, lamp, filter. SERVER media server. AUDIO amps, speakers, DSP hardware. CTRL control system and network. OPER our own mistake. UTIL power company. HOUSE held for seating. STAFF short staffed. … |
| Fault ID | On every show an incident touched, whatever its status. |
| Admitted | Scanned in, from the front desk sheet. |
| FAULT LOG |   |
| One row per incident | Not one per alarm. A fault that sets off several alarms is one row, and if it drops out again before the next clean show it is still the same row. Both houses down together is one row, House AB. Numbers run on through the year. |
| What counts | ALARM lines. WARN lines are for us to keep an eye on. An alarm that clears itself in under a minute with no effect on a show is not logged, and neither is anything we set off ourselves in maintenance mode before opening. |
| Down from / Back at | First alarm to the point everything is healthy again. If the controller never alarmed, count from when the first show it hit started until the fix went in. |
| Shows lost | P and X only. |
| HOURS |   |
| Readings | One row per projector at month end, off the status page. Filters are cleaned every 300 h. B-P1 lamp is changed at 2,200 h. Lasers are rated 20,000 h. |
| SERVICE |   |
| What goes in | Any cleaning, swap or replacement, with hours at the time. |
| SUMMARY |   |
| Technical availability | (R + L) / (scheduled - C). Public shows only. |
| On-time starts | R / (R + L). Public shows only. |
| AV downtime | Every fault except UTIL. |

**Sheet: Show Log**

| Date | House | Type | Sched | Start | End | Min late | Status | Cause | Fault ID | Admitted | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-02 | A | PUB | 11:00 | 11:02 | 11:26 | 2 | R |   |   | 24 |   |
| 2026-01-02 | B | PUB | 11:30 | 11:31 | 11:49 | 1 | R |   |   | 12 |   |
| 2026-01-02 | A | PUB | 13:00 | 13:01 | 13:25 | 1 | R |   |   | 39 |   |
| 2026-01-02 | B | PUB | 13:30 | 13:31 | 13:49 | 1 | R |   |   | 10 |   |
| 2026-01-02 | A | PUB | 15:00 | 15:01 | 15:25 | 1 | R |   |   | 33 |   |
| 2026-01-02 | B | PUB | 15:30 | 15:31 | 15:49 | 1 | R |   |   | 15 |   |
| 2026-01-03 | A | PUB | 11:00 | 11:01 | 11:25 | 1 | R |   |   | 34 |   |
| 2026-01-03 | B | PUB | 11:30 | 11:30 | 11:48 | 0 | R |   |   | 13 |   |
| 2026-01-03 | A | PUB | 13:00 | 13:02 | 13:26 | 2 | R |   |   | 51 |   |
| 2026-01-03 | B | PUB | 13:30 | 13:31 | 13:49 | 1 | R |   |   | 11 |   |
| 2026-01-03 | A | PUB | 15:00 | 15:01 | 15:25 | 1 | R |   |   | 47 |   |
| 2026-01-03 | B | PUB | 15:30 | 15:31 | 15:49 | 1 | R |   |   | 12 |   |
| 2026-01-04 | A | PUB | 11:00 | 11:01 | 11:25 | 1 | R |   |   | 21 |   |
| 2026-01-04 | B | PUB | 11:30 | 11:30 | 11:48 | 0 | R |   |   | 9 |   |
| 2026-01-04 | A | PUB | 13:00 | 13:01 | 13:25 | 1 | R |   |   | 30 |   |
| 2026-01-04 | B | PUB | 13:30 | 13:32 | 13:50 | 2 | R |   |   | 10 |   |
| 2026-01-04 | A | PUB | 15:00 | 15:00 | 15:24 | 0 | R |   |   | 26 |   |
| 2026-01-04 | B | PUB | 15:30 | 15:33 | 15:51 | 3 | R |   |   | 14 |   |
| 2026-01-09 | A | PUB | 11:00 | 11:02 | 11:26 | 2 | R |   |   | 32 |   |
| 2026-01-09 | B | PUB | 11:30 | 11:30 | 11:48 | 0 | R |   |   | 12 |   |
| 2026-01-09 | A | PUB | 13:00 | 13:00 | 13:24 | 0 | R |   |   | 38 |   |
| 2026-01-09 | B | PUB | 13:30 | 13:31 | 13:49 | 1 | R |   |   | 15 |   |
| 2026-01-09 | A | PUB | 15:00 | 15:02 | 15:26 | 2 | R |   |   | 39 |   |
| 2026-01-09 | B | PUB | 15:30 | 15:30 | 15:48 | 0 | R |   |   | 12 |   |
| 2026-01-10 | A | PUB | 11:00 | 11:01 | 11:25 | 1 | R |   |   | 28 |   |
| 2026-01-10 | B | PUB | 11:30 | 11:31 | 11:49 | 1 | R |   |   | 14 |   |
| 2026-01-10 | A | PUB | 13:00 | 13:01 | 13:25 | 1 | R |   |   | 33 |   |
| 2026-01-10 | B | PUB | 13:30 | 13:40 | 13:58 | 10 | L | SERVER | 26-001 | 14 |   |
| 2026-01-10 | A | PUB | 15:00 | 15:02 | 15:26 | 2 | R |   |   | 39 |   |
| 2026-01-10 | B | PUB | 15:30 | 15:32 | 15:50 | 2 | R |   |   | 12 |   |
| 2026-01-11 | A | PUB | 11:00 | 11:01 | 11:25 | 1 | R |   |   | 28 |   |
| 2026-01-11 | B | PUB | 11:30 | 11:31 | 11:49 | 1 | R |   |   | 10 |   |
| 2026-01-11 | A | PUB | 13:00 | 13:00 | 13:24 | 0 | R |   |   | 35 |   |
| 2026-01-11 | B | PUB | 13:30 | 13:32 | 13:50 | 2 | R |   |   | 11 |   |
| 2026-01-11 | A | PUB | 15:00 | 15:00 | 15:24 | 0 | R |   |   | 29 |   |
| 2026-01-11 | B | PUB | 15:30 | 15:32 | 15:50 | 2 | R |   |   | 15 |   |
| 2026-01-16 | A | PUB | 11:00 | 11:02 | 11:26 | 2 | R |   |   | 30 |   |
| 2026-01-16 | B | PUB | 11:30 | 11:30 | 11:48 | 0 | R |   |   | 12 |   |
| 2026-01-16 | A | PUB | 13:00 | 13:02 | 13:26 | 2 | R |   |   | 36 |   |
| 2026-01-16 | B | PUB | 13:30 | 13:31 | 13:49 | 1 | R |   |   | 12 |   |
| 2026-01-16 | A | PUB | 15:00 | 15:00 | 15:24 | 0 | R |   |   | 41 |   |
| 2026-01-16 | B | PUB | 15:30 | 15:31 | 15:49 | 1 | R |   |   | 10 |   |
| 2026-01-17 | A | PUB | 11:00 | 11:01 | 11:25 | 1 | R |   |   | 37 |   |
| 2026-01-17 | B | PUB | 11:30 | 11:30 | 11:48 | 0 | R |   |   | 13 |   |
| 2026-01-17 | A | PUB | 13:00 | 13:01 | 13:25 | 1 | R |   |   | 38 |   |
| 2026-01-17 | B | PUB | 13:30 | 13:31 | 13:49 | 1 | R |   |   | 16 |   |
| 2026-01-17 | A | PUB | 15:00 | 15:01 | 15:25 | 1 | R |   |   | 45 |   |
| 2026-01-17 | B | PUB | 15:30 | 15:31 | 15:49 | 1 | R |   |   | 12 |   |
| 2026-01-18 | A | PUB | 11:00 | 11:00 | 11:24 | 0 | R |   |   | 23 |   |
| 2026-01-18 | B | PUB | 11:30 | 11:30 | 11:48 | 0 | R |   |   | 12 |   |
| 2026-01-18 | A | PUB | 13:00 | 13:02 | 13:26 | 2 | R |   |   | 39 |   |
| 2026-01-18 | B | PUB | 13:30 | 13:32 | 13:50 | 2 | R |   |   | 17 |   |
| 2026-01-18 | A | PUB | 15:00 | 15:01 | 15:25 | 1 | R |   |   | 43 |   |
| 2026-01-18 | B | PUB | 15:30 | 15:31 | 15:49 | 1 | R |   |   | 16 |   |
| 2026-01-23 | A | PUB | 11:00 | 11:02 | 11:26 | 2 | R |   |   | 30 |   |
| 2026-01-23 | B | PUB | 11:30 | 11:30 | 11:48 | 0 | R |   |   | 11 |   |
| 2026-01-23 | A | PUB | 13:00 | 13:02 | 13:26 | 2 | R |   |   | 25 |   |
| 2026-01-23 | B | PUB | 13:30 | 13:31 | 13:49 | 1 | R |   |   | 12 |   |
| 2026-01-23 | A | PUB | 15:00 | 15:00 | 15:24 | 0 | R |   |   | 34 |   |

… (1,275 more rows in the original file)

**Sheet: Fault Log**

| Fault ID | Date | House | Device | Cause | Down from | Back at | Minutes down | Shows touched | Shows lost | What happened | What we did | By |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-001 | 2026-01-10 | B | B-MS | SERVER | 13:24 | 13:38 | 15 | 13:30 L | 0 | Server locked up on load | Power cycled server, reloaded show | VR |
| 26-002 | 2026-02-07 | A | A-AMP3 | AUDIO | 13:04 | 16:02 | 178 | 13:00 R, 15:00 R | 0 | Sub amp in protect | Blown speaker fuse, replaced after last show | SI |
| 26-003 | 2026-02-22 | B | B-P1 | PROJ | 11:22 | 12:11 | 49 | 11:30 X | 1 | Shutter stuck closed | Cycled shutter by hand, cold restart | SI |
| 26-004 | 2026-03-14 | A | A-LX | CTRL | 10:55 | 11:40 | 45 | 11:00 R | 0 | Lighting node off the network | Re-terminated patch lead in A rack | CM |
| 26-005 | 2026-04-05 | AB | All | UTIL | 12:41 | 14:21 | 100 | A 13:00 C, B 13:30 C, A 14:00 C | 0 | Utility power out, spring storm | Staged restart, both houses checked | SI |
| 26-006 | 2026-04-18 | B | B-MS | SERVER | 12:26 | 12:40 | 14 | 12:30 L | 0 | Server locked up on load | Power cycled server | VR |
| 26-007 | 2026-05-09 | B | B-MS | SERVER | 13:27 | 13:39 | 12 | 13:30 L | 0 | Server locked up on load | Power cycled server | VR |
| 26-008 | 2026-05-16 | A | A-DSP | OPER | 10:01 | 10:04 | 3 | 10:00 R | 0 | Surrounds left muted after morning check | Unmuted during show | CM |
| 26-009 | 2026-05-23 | A | A-P2 | SIG | 13:52 | 14:07 | 15 | 14:00 L | 0 | No signal at A-P2, right half of picture black | Reseated receiver end | VR |
| 26-010 | 2026-05-30 | A | A-P2 | SIG | 15:11 | 15:48 | 37 | 15:00 P | 1 | No signal at A-P2, right half of picture black | Reseated both ends, new patch lead at rack | SI |
| 26-011 | 2026-06-03 | A | A-P2 | SIG | 11:09 | 11:16 | 8 | 11:00 R | 0 | No signal at A-P2, right half of picture black | Paused show, reseated receiver end, carried on | SI |
| 26-012 | 2026-06-06 | B | B-MS | SERVER | 14:27 | 14:39 | 12 | 14:30 L | 0 | Server locked up on load | Power cycled server, cold boot | VR |
| 26-013 | 2026-06-08 | A | A-P2 | SIG | 15:51 | 16:07 | 16 | 16:00 L | 0 | No signal at A-P2 between shows | Moved to another extender port in rack, reseated receiver end | SI |
| 26-014 | 2026-06-11 | A | A-AMP2 | AUDIO | 12:06 | 12:31 | 25 | 12:00 R | 0 | Center channel amp (ch 3) in protect, stray strand across speaker terminals | Moved center to spare channel. New ferrules and back on ch 3 next morning | SI |
| 26-015 | 2026-06-14 | A | A-P2 | SIG | 13:05 | 14:21 | 76 | 13:00 P, 14:00 X | 2 | No signal at A-P2, came back for a minute, dropped again | Reseated, tried another lead, swapped long patch at ceiling end | VR |
| 26-016 | 2026-06-16 | B | B-P1 | PROJ | 16:37 | 17:12 | 35 | 16:30 P | 1 | Projector shut down hot, filter packed solid | Cleaned filter (376 h on timer, due at 300), cooled, restarted | CM |
| 26-017 | 2026-06-17 | B | B-P1 | PROJ | 12:41 | 14:06 | 86 | 12:30 P, 13:30 X | 2 | Lamp failed at 2,217 h, would not restrike | Fitted spare lamp, reset lamp timer, ran test picture | SI |
| 26-018 | 2026-06-19 | AB | All | UTIL | 17:12 | 18:09 | 57 | A 17:00 C, B 17:30 C, A 18:00 C | 0 | Utility power out to the block, hail and lightning | Staged restart, both houses checked | VR |
| 26-019 | 2026-06-20 | A | A-P2 | SIG | 17:03 | 17:44 | 41 | 17:00 P | 1 | No signal at A-P2, right half of picture black | Reseated everything twice | VR |
| 26-020 | 2026-06-22 | A | A-P2 | SIG | 10:52 | 11:31 | 39 | 11:00 X | 1 | No signal at A-P2 before the show | Reseated. Spare extender pair fitted next morning | SI |
| 26-021 | 2026-06-27 | B | B-DSP | OPER | 13:30 | 13:38 | 7 | 13:30 L | 0 | Assist-only preset left on, no sound in the room | Stopped show, recalled show preset, restarted from the top | VR |
| 26-022 | 2026-06-29 | B | B switch | CTRL | 15:21 | 16:58 | 97 | 15:30 R, 16:30 R | 0 | Network switch in B rack failed, controller lost all of B. AV gear itself fine | Ran both shows by hand from the server, replaced switch | SI |

**Sheet: Hours**

| Month end | Projector | Total run time (h) | Hours this month | Light source (h) | Source change at (h) | Filter timer (h) | Filter clean at (h) | Avg h per day | Next filter, est. | Source change, est. | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-12-31 | A-P1 | 8804 |   | 8804 | 20000 | 10 | 300 |   |   |   | Opening reading |
| 2025-12-31 | A-P2 | 8788 |   | 8788 | 20000 | 10 | 300 |   |   |   | Opening reading |
| 2025-12-31 | B-P1 | 6711 |   | 1466 | 2200 | 200 | 300 |   |   |   | Opening reading |
| 2026-01-31 | A-P1 | 8892 | 88 | 8892 | 20000 | 98 | 300 | 2.8387 | 2026-04-12 03:49 | 2036-10-18 01:05 |   |
| 2026-01-31 | A-P2 | 8876 | 88 | 8876 | 20000 | 98 | 300 | 2.8387 | 2026-04-12 03:49 | 2036-10-23 16:21 |   |
| 2026-01-31 | B-P1 | 6797 | 86 | 1552 | 2200 | 11 | 300 | 2.7742 | 2026-05-15 04:11 | 2026-09-21 13:57 |   |
| 2026-02-28 | A-P1 | 8963 | 71 | 8963 | 20000 | 169 | 300 | 2.5357 | 2026-04-20 15:53 | 2038-01-28 14:52 |   |
| 2026-02-28 | A-P2 | 8947 | 71 | 8947 | 20000 | 169 | 300 | 2.5357 | 2026-04-20 15:53 | 2038-02-03 22:18 |   |
| 2026-02-28 | B-P1 | 6867 | 70 | 1622 | 2200 | 81 | 300 | 2.5 | 2026-05-26 14:24 | 2026-10-17 04:48 |   |
| 2026-03-31 | A-P1 | 9040 | 77 | 9040 | 20000 | 246 | 300 | 2.4839 | 2026-04-21 17:45 | 2038-04-29 11:13 |   |
| 2026-03-31 | A-P2 | 9024 | 77 | 9024 | 20000 | 246 | 300 | 2.4839 | 2026-04-21 17:45 | 2038-05-05 21:49 |   |
| 2026-03-31 | B-P1 | 6942 | 75 | 1697 | 2200 | 156 | 300 | 2.4194 | 2026-05-29 12:28 | 2026-10-24 21:45 |   |
| 2026-04-30 | A-P1 | 9171 | 131 | 9171 | 20000 | 102 | 300 | 4.3667 | 2026-06-14 08:14 | 2033-02-11 22:10 |   |
| 2026-04-30 | A-P2 | 9155 | 131 | 9155 | 20000 | 102 | 300 | 4.3667 | 2026-06-14 08:14 | 2033-02-15 14:06 |   |
| 2026-04-30 | B-P1 | 7072 | 130 | 1827 | 2200 | 286 | 300 | 4.3333 | 2026-05-03 05:32 | 2026-07-25 01:50 |   |
| 2026-05-31 | A-P1 | 9418 | 247 | 9418 | 20000 | 71 | 300 | 7.9677 | 2026-06-28 17:46 | 2030-01-18 02:31 |   |
| 2026-05-31 | A-P2 | 9402 | 247 | 9402 | 20000 | 71 | 300 | 7.9677 | 2026-06-28 17:46 | 2030-01-20 02:43 |   |
| 2026-05-31 | B-P1 | 7316 | 244 | 2071 | 2200 | 235 | 300 | 7.871 | 2026-06-08 06:11 | 2026-06-16 09:20 |   |
| 2026-06-30 | A-P1 | 9716 | 298 | 9716 | 20000 | 81 | 300 | 9.9333 | 2026-07-22 01:07 | 2029-04-30 07:14 |   |
| 2026-06-30 | A-P2 | 9701 | 299 | 9701 | 20000 | 81 | 300 | 9.9667 | 2026-07-21 23:21 | 2029-04-28 08:16 |   |
| 2026-06-30 | B-P1 | 7588 | 272 | 126 | 2200 | 131 | 300 | 9.0667 | 2026-07-18 15:21 | 2027-02-13 18:00 |   |

**Sheet: Service**

| Date | House | Device | Work done | Hours at (total run time) | Fault ID | By |
|---|---|---|---|---|---|---|
| 2026-01-10 | B | B-MS | Dust out, reseated memory |   | 26-001 | SI |
| 2026-01-30 | B | B-P1 | Filter cleaned | 6786 |   | CM |
| 2026-02-07 | A | A-AMP3 | Speaker fuse replaced |   | 26-002 | SI |
| 2026-04-09 | A | A-P1 | Filter cleaned | 9069 |   | CM |
| 2026-04-09 | A | A-P2 | Filter cleaned | 9053 |   | CM |
| 2026-04-21 | AB | Assistive listening | Receivers tested, 14 of 14 good, batteries replaced |   |   | SI |
| 2026-05-02 | B | B-P1 | Filter cleaned | 7081 |   | CM |
| 2026-05-24 | A | A-P1 | Filter cleaned | 9347 |   | CM |
| 2026-05-24 | A | A-P2 | Filter cleaned | 9331 |   | CM |
| 2026-05-30 | A | A-P2 | New Cat6A patch lead, rack end of extender run |   | 26-010 | SI |
| 2026-06-08 | A | A-P2 | Moved to another extender port in rack |   | 26-013 | SI |
| 2026-06-12 | A | A-AMP2 | Center speaker terminals cut back, new ferrules, back on ch 3 |   | 26-014 | SI |
| 2026-06-14 | A | A-P2 | Long patch lead swapped, ceiling end of extender run |   | 26-015 | VR |
| 2026-06-16 | B | B-P1 | Filter cleaned (timer read 376 h) | 7457 | 26-016 | CM |
| 2026-06-17 | B | B-P1 | Lamp replaced, LM52-417702 out at 2,217 h, LM52-440918 in | 7461 | 26-017 | SI |
| 2026-06-21 | AB | Assistive listening | Receivers tested, 13 of 14 good, batteries replaced. #9 out |   |   | SI |
| 2026-06-23 | A | A-P2 | HDBaseT extender replaced, both ends, with the spare pair | 9619 | 26-020 | SI |
| 2026-06-23 | A | A-P1 | Filter cleaned | 9635 |   | SI |
| 2026-06-23 | A | A-P2 | Filter cleaned | 9619 |   | SI |
| 2026-06-29 | B | B switch | 5-port network switch in B rack replaced with the spare |   | 26-022 | SI |

**Sheet: Summary**

| Monthly summary, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | Year to date |
| BOTH HOUSES |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Public shows scheduled | 84 | 72 | 78 | 153 | 405 | 534 |   |   |   |   |   |   | 1326 |
| R  ran on time | 82 | 70 | 76 | 148 | 393 | 507 |   |   |   |   |   |   | 1276 |
| L  ran late | 1 | 0 | 1 | 1 | 4 | 7 |   |   |   |   |   |   | 14 |
| P  cut short, AV | 0 | 0 | 0 | 0 | 1 | 4 |   |   |   |   |   |   | 5 |
| X  cancelled, AV | 0 | 1 | 0 | 0 | 0 | 3 |   |   |   |   |   |   | 4 |
| C  not AV | 1 | 1 | 1 | 4 | 7 | 13 |   |   |   |   |   |   | 27 |
| Technical availability | 1 | 0.9859 | 1 | 1 | 0.9975 | 0.9866 |   |   |   |   |   |   | 0.9931 |
| On-time starts | 0.988 | 1 | 0.987 | 0.9933 | 0.9899 | 0.9864 |   |   |   |   |   |   | 0.9891 |
| Admitted, public shows | 1971 | 1675 | 1751 | 3691 | 10200 | 17731 |   |   |   |   |   |   | 37019 |
| Group showings | 0 | 0 | 0 | 1 | 3 | 4 |   |   |   |   |   |   | 8 |
| HOUSE A |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Public shows scheduled | 42 | 36 | 39 | 85 | 216 | 282 |   |   |   |   |   |   | 700 |
| R  ran on time | 42 | 36 | 38 | 83 | 212 | 271 |   |   |   |   |   |   | 682 |
| L  ran late | 0 | 0 | 1 | 0 | 3 | 4 |   |   |   |   |   |   | 8 |
| P  cut short, AV | 0 | 0 | 0 | 0 | 1 | 2 |   |   |   |   |   |   | 3 |
| X  cancelled, AV | 0 | 0 | 0 | 0 | 0 | 2 |   |   |   |   |   |   | 2 |
| C  not AV | 0 | 0 | 0 | 2 | 0 | 3 |   |   |   |   |   |   | 5 |
| Technical availability | 1 | 1 | 1 | 1 | 0.9954 | 0.9857 |   |   |   |   |   |   | 0.9928 |
| On-time starts | 1 | 1 | 0.9744 | 1 | 0.986 | 0.9855 |   |   |   |   |   |   | 0.9884 |
| Admitted, public shows | 1450 | 1250 | 1273 | 2827 | 7716 | 13398 |   |   |   |   |   |   | 27914 |
| HOUSE B |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Public shows scheduled | 42 | 36 | 39 | 68 | 189 | 252 |   |   |   |   |   |   | 626 |
| R  ran on time | 40 | 34 | 38 | 65 | 181 | 236 |   |   |   |   |   |   | 594 |
| L  ran late | 1 | 0 | 0 | 1 | 1 | 3 |   |   |   |   |   |   | 6 |
| P  cut short, AV | 0 | 0 | 0 | 0 | 0 | 2 |   |   |   |   |   |   | 2 |
| X  cancelled, AV | 0 | 1 | 0 | 0 | 0 | 1 |   |   |   |   |   |   | 2 |
| C  not AV | 1 | 1 | 1 | 2 | 7 | 10 |   |   |   |   |   |   | 22 |
| Technical availability | 1 | 0.9714 | 1 | 1 | 1 | 0.9876 |   |   |   |   |   |   | 0.9934 |
| On-time starts | 0.9756 | 1 | 1 | 0.9848 | 0.9945 | 0.9874 |   |   |   |   |   |   | 0.99 |
| Admitted, public shows | 521 | 425 | 478 | 864 | 2484 | 4333 |   |   |   |   |   |   | 9105 |
| FAULTS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AV incidents | 1 | 2 | 1 | 1 | 4 | 11 |   |   |   |   |   |   | 20 |
| AV downtime (min) | 15 | 227 | 45 | 14 | 67 | 442 |   |   |   |   |   |   | 810 |
| SIG (min) | 0 | 0 | 0 | 0 | 52 | 180 |   |   |   |   |   |   | 232 |
| PROJ (min) | 0 | 49 | 0 | 0 | 0 | 121 |   |   |   |   |   |   | 170 |
| SERVER (min) | 15 | 0 | 0 | 14 | 12 | 12 |   |   |   |   |   |   | 53 |
| AUDIO (min) | 0 | 178 | 0 | 0 | 0 | 25 |   |   |   |   |   |   | 203 |
| CTRL (min) | 0 | 0 | 45 | 0 | 0 | 97 |   |   |   |   |   |   | 142 |
| OPER (min) | 0 | 0 | 0 | 0 | 3 | 7 |   |   |   |   |   |   | 10 |
| Utility power incidents | 0 | 0 | 0 | 1 | 0 | 1 |   |   |   |   |   |   | 2 |
| Utility power downtime (min) | 0 | 0 | 0 | 100 | 0 | 57 |   |   |   |   |   |   | 157 |
| PROJECTOR HOURS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A-P1 | 88 | 71 | 77 | 131 | 247 | 298 |   |   |   |   |   |   | 912 |
| A-P2 | 88 | 71 | 77 | 131 | 247 | 299 |   |   |   |   |   |   | 913 |
| B-P1 | 86 | 70 | 75 | 130 | 244 | 272 |   |   |   |   |   |   | 877 |

## AV\_Report\_2026-06.docx

[Open the file](output/AV_Report_2026-06.docx) · Word document, 38 KB

Hills Panorama Theater. For Diane Gibson, partners’ meeting Thursday, July 9. Prepared by Selam Ivanova, July 8.

##### In short

A rougher month than May. We ran 514 public shows and AV cost us seven, against one in May. The right-hand projector in House A kept losing its picture: four shows. The House B projector stopped twice, with its filter and then its lamp past due: three shows. No other fault cost us one. In all, 166 people got passes and 121 tickets were refunded.

##### The numbers

|                                    | **June**      | **May**        | **Year to date** |
|------------------------------------|---------------|----------------|------------------|
| Public shows scheduled             | 534           | 405            | 1,326            |
| Ran (on time / late)               | 507 / 7       | 393 / 4        | 1,276 / 14       |
| Lost to AV (cut short / cancelled) | 4 / 3         | 1 / 0          | 5 / 4            |
| Not run, other reasons             | 13            | 7              | 27               |
| Technical availability             | 98.7%         | 99.7%          | 99.3%            |
| House A / House B                  | 98.6% / 98.8% | 99.5% / 100.0% | 99.3% / 99.3%    |
| On-time starts                     | 98.6%         | 99.0%          | 98.9%            |
| AV incidents                       | 11            | 4              | 20               |
| AV downtime, minutes               | 442           | 67             | 810              |
| Admitted, public shows             | 17,731        | 10,200         | 37,019           |

Availability is shows that ran out of shows AV could have run. June’s 13 left out: eight nobody came to, two when we were short staffed, three in the June 19 power cut.

##### What went wrong

| **Cause**                                  | **Incidents** | **Minutes down** | **Shows lost** | **Shows late** |
|--------------------------------------------|---------------|------------------|----------------|----------------|
| Signal to A-P2 (right projector, House A)  | 5             | 180              | 4              | 1              |
| B-P1 lamp failed (House B projector)       | 1             | 86               | 2              | 0              |
| B-P1 shut down hot, filter clogged         | 1             | 35               | 1              | 0              |
| B server locked up on load                 | 1             | 12               | 0              | 1              |
| Operator, wrong sound preset in B          | 1             | 7                | 0              | 1              |
| B network switch failed, shows run by hand | 1             | 97               | 0              | 0              |
| Center speaker amp tripped in A            | 1             | 25               | 0              | 0              |

The B filter was due at 300 hours, about June 8. We cleaned it June 16, at 376, after the projector shut itself down. The lamp was due at 2,200 hours and failed June 17 at 2,217. Both were in May’s report as coming due. Done on time, those three shows would most likely have run. Four other late starts were coaches and lines, not AV.

##### Is the right-hand projector sorted?

Probably, but it is too soon to promise. On June 23 we replaced the extender, the pair of boxes that carries the picture up to the projector. It then ran 77 shows through June 30 without a drop. Earlier fixes looked good at first too, and the best lasted a week, 57 shows. At the old failure rate, luck alone would give us a run this long about one time in six. A clean July would make me confident. If it drops again, we look next at the ceiling cable and the projector’s input.

##### Projectors at June 30

|      | **Hours in June** | **Lamp or laser** | **Filter timer** | **Next filter (300 h)** |
|------|-------------------|-------------------|------------------|-------------------------|
| A-P1 | 298               | 9,716 of 20,000   | 81 h             | about July 22           |
| A-P2 | 299               | 9,701 of 20,000   | 81 h             | about July 21           |
| B-P1 | 272               | 126 of 2,200      | 131 h            | about July 18           |

##### Coming up

- B-P1 filter, due about July 18. It gave ten days of heat warnings last time. We should clean at the first one.

- Spares to order: B-P1 lamp (we used our only one), extender pair, small network switch.

- Test the old extender pair on the bench, to see whether it really was the fault.

- B server has locked up four times this year. No show lost yet, but each one starts late.
