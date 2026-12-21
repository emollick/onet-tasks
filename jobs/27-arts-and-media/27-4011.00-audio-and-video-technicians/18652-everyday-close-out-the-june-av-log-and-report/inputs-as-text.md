# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AV\_Log\_2026.xlsx

[Open the file](inputs/AV_Log_2026.xlsx) · Excel workbook, 66 KB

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

… (737 more rows in the original file)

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

**Sheet: Summary**

| Monthly summary, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | Year to date |
| BOTH HOUSES |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Public shows scheduled | 84 | 72 | 78 | 153 | 405 |   |   |   |   |   |   |   | 792 |
| R  ran on time | 82 | 70 | 76 | 148 | 393 |   |   |   |   |   |   |   | 769 |
| L  ran late | 1 | 0 | 1 | 1 | 4 |   |   |   |   |   |   |   | 7 |
| P  cut short, AV | 0 | 0 | 0 | 0 | 1 |   |   |   |   |   |   |   | 1 |
| X  cancelled, AV | 0 | 1 | 0 | 0 | 0 |   |   |   |   |   |   |   | 1 |
| C  not AV | 1 | 1 | 1 | 4 | 7 |   |   |   |   |   |   |   | 14 |
| Technical availability | 1 | 0.9859 | 1 | 1 | 0.9975 |   |   |   |   |   |   |   | 0.9974 |
| On-time starts | 0.988 | 1 | 0.987 | 0.9933 | 0.9899 |   |   |   |   |   |   |   | 0.991 |
| Admitted, public shows | 1971 | 1675 | 1751 | 3691 | 10200 |   |   |   |   |   |   |   | 19288 |
| Group showings | 0 | 0 | 0 | 1 | 3 |   |   |   |   |   |   |   | 4 |
| HOUSE A |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Public shows scheduled | 42 | 36 | 39 | 85 | 216 |   |   |   |   |   |   |   | 418 |
| R  ran on time | 42 | 36 | 38 | 83 | 212 |   |   |   |   |   |   |   | 411 |
| L  ran late | 0 | 0 | 1 | 0 | 3 |   |   |   |   |   |   |   | 4 |
| P  cut short, AV | 0 | 0 | 0 | 0 | 1 |   |   |   |   |   |   |   | 1 |
| X  cancelled, AV | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   | 0 |
| C  not AV | 0 | 0 | 0 | 2 | 0 |   |   |   |   |   |   |   | 2 |
| Technical availability | 1 | 1 | 1 | 1 | 0.9954 |   |   |   |   |   |   |   | 0.9976 |
| On-time starts | 1 | 1 | 0.9744 | 1 | 0.986 |   |   |   |   |   |   |   | 0.9904 |
| Admitted, public shows | 1450 | 1250 | 1273 | 2827 | 7716 |   |   |   |   |   |   |   | 14516 |
| HOUSE B |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Public shows scheduled | 42 | 36 | 39 | 68 | 189 |   |   |   |   |   |   |   | 374 |
| R  ran on time | 40 | 34 | 38 | 65 | 181 |   |   |   |   |   |   |   | 358 |
| L  ran late | 1 | 0 | 0 | 1 | 1 |   |   |   |   |   |   |   | 3 |
| P  cut short, AV | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   | 0 |
| X  cancelled, AV | 0 | 1 | 0 | 0 | 0 |   |   |   |   |   |   |   | 1 |
| C  not AV | 1 | 1 | 1 | 2 | 7 |   |   |   |   |   |   |   | 12 |
| Technical availability | 1 | 0.9714 | 1 | 1 | 1 |   |   |   |   |   |   |   | 0.9972 |
| On-time starts | 0.9756 | 1 | 1 | 0.9848 | 0.9945 |   |   |   |   |   |   |   | 0.9917 |
| Admitted, public shows | 521 | 425 | 478 | 864 | 2484 |   |   |   |   |   |   |   | 4772 |
| FAULTS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AV incidents | 1 | 2 | 1 | 1 | 4 |   |   |   |   |   |   |   | 9 |
| AV downtime (min) | 15 | 227 | 45 | 14 | 67 |   |   |   |   |   |   |   | 368 |
| SIG (min) | 0 | 0 | 0 | 0 | 52 |   |   |   |   |   |   |   | 52 |
| PROJ (min) | 0 | 49 | 0 | 0 | 0 |   |   |   |   |   |   |   | 49 |
| SERVER (min) | 15 | 0 | 0 | 14 | 12 |   |   |   |   |   |   |   | 41 |
| AUDIO (min) | 0 | 178 | 0 | 0 | 0 |   |   |   |   |   |   |   | 178 |
| CTRL (min) | 0 | 0 | 45 | 0 | 0 |   |   |   |   |   |   |   | 45 |
| OPER (min) | 0 | 0 | 0 | 0 | 3 |   |   |   |   |   |   |   | 3 |
| Utility power incidents | 0 | 0 | 0 | 1 | 0 |   |   |   |   |   |   |   | 1 |
| Utility power downtime (min) | 0 | 0 | 0 | 100 | 0 |   |   |   |   |   |   |   | 100 |
| PROJECTOR HOURS |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A-P1 | 88 | 71 | 77 | 131 | 247 |   |   |   |   |   |   |   | 614 |
| A-P2 | 88 | 71 | 77 | 131 | 247 |   |   |   |   |   |   |   | 614 |
| B-P1 | 86 | 70 | 75 | 130 | 244 |   |   |   |   |   |   |   | 605 |

## AV\_Report\_2026-05.docx

[Open the file](inputs/AV_Report_2026-05.docx) · Word document, 37 KB

Hills Panorama Theater. For Diane Gibson, partners’ meeting Thursday, June 4. Prepared by Selam Ivanova, June 2.

##### In short

A good month. We went daily on May 15 and ran 397 public shows. AV cost us one, the A 3:00 on May 30, when the right-hand projector lost its picture. That was the second time in a week for the same projector, so it is the one to watch in June.

##### The numbers

|                                    | **May**        | **April**       | **Year to date** |
|------------------------------------|----------------|-----------------|------------------|
| Public shows scheduled             | 405            | 153             | 792              |
| Ran (on time / late)               | 393 / 4        | 148 / 1         | 769 / 7          |
| Lost to AV (cut short / cancelled) | 1 / 0          | 0 / 0           | 1 / 1            |
| Not run, other reasons             | 7              | 4               | 14               |
| Technical availability             | 99.7%          | 100.0%          | 99.7%            |
| House A / House B                  | 99.5% / 100.0% | 100.0% / 100.0% | 99.8% / 99.7%    |
| On-time starts                     | 99.0%          | 99.3%           | 99.1%            |
| AV incidents                       | 4              | 1               | 9                |
| AV downtime, minutes               | 67             | 14              | 368              |
| Admitted, public shows             | 10,200         | 3,691           | 19,288           |

Availability is shows that ran out of shows AV could have run. Shows nobody came to, short staffing and power cuts are left out.

##### What went wrong

| **Cause**                                 | **Incidents** | **Minutes down** | **Shows lost** | **Shows late** |
|-------------------------------------------|---------------|------------------|----------------|----------------|
| Signal to A-P2 (right projector, House A) | 2             | 52               | 1              | 1              |
| B server locked up on load                | 1             | 12               | 0              | 1              |
| Operator, surrounds left muted            | 1             | 3                | 0              | 0              |

Both A-P2 drops cleared when we reseated the extender. I put a new patch lead in at the rack end on May 30. Two other late starts were lines at the desk, not AV.

##### Projectors at May 31

|      | **Hours in May** | **Lamp or laser** | **Filter timer** | **Next filter (300 h)** |
|------|------------------|-------------------|------------------|-------------------------|
| A-P1 | 247              | 9,418 of 20,000   | 71 h             | about June 28           |
| A-P2 | 247              | 9,402 of 20,000   | 71 h             | about June 28           |
| B-P1 | 244              | 2,071 of 2,200    | 235 h            | about June 8            |

##### Coming up

- B-P1 filter, due about June 8.

- B-P1 lamp, reaches 2,200 h about June 16. One spare on the shelf.

- Keep an eye on A-P2 now that the new lead is in.

## booth\_notebook\_2026-06.docx

[Open the file](inputs/booth_notebook_2026-06.docx) · Word document, 38 KB

SI Selam VR Vikram CM Clyde

| **Date** | **Who** | **What happened**                                                                                                                                                                                                                                                                                                                 |
|----------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Mon 6/1  | SI      | Both houses fine. Reminder to all: write it down here even if you think the controller caught it.                                                                                                                                                                                                                                 |
| Wed 6/3  | SI      | A 11:00. Right half went black about ten minutes in. Paused, house to half, reseated the HDBaseT receiver at A-P2 up in the ceiling. Picture back, carried on from where we stopped. Nobody left.                                                                                                                                 |
| Thu 6/4  | CM      | Two coaches at 9:15 in A. Went fine.                                                                                                                                                                                                                                                                                              |
| Sat 6/6  | VR      | B server locked up again loading the 2:30. Same as last month. Pulled the plug, waited, cold boot. Show went about 12 late.                                                                                                                                                                                                       |
| Mon 6/8  | SI      | A-P2 no signal again, between shows this time, just before the 4:00. Swapped which extender port it uses in the rack and reseated the ceiling end. 4:00 went up 9 late.                                                                                                                                                           |
| Tue 6/9  | CM      | Vikram out sick, just me after 4. Closed B for the 4:30 and 5:30, Latoya knows.                                                                                                                                                                                                                                                   |
| Thu 6/11 | SI      | A noon show: center channel dropped, amp 2 ch 3 in protect. Dialogue still coming through L/R so let it run. Moved center to the spare channel on amp 2, all good for the 1:00.                                                                                                                                                   |
| Fri 6/12 | SI      | Before open: found a stray strand across the center speaker terminals on amp 2. Cut back, new ferrules, center back on ch 3. First late night, no problems. Family reunion at 9:15 in A ok.                                                                                                                                       |
| Sat 6/13 | VR      | Held A 11:00 for a coach. B booth is roasting in the afternoons.                                                                                                                                                                                                                                                                  |
| Sun 6/14 | VR      | Bad one. A-P2 no signal five min into the 1:00, came back, went again. Stopped the show, Latoya gave out passes. Tried reseating, tried another lead, no joy. Cancelled the 2:00. Came back after I swapped the long patch at the ceiling end. 3:00 ran clean.                                                                    |
| Tue 6/16 | CM      | B projector shut itself down on temp in the 4:30. Filter was packed solid, grey felt. Cleaned it while it cooled. Timer said 376 h, reset it. Total hours 7457. Ready again a bit after 5, 5:30 ran.                                                                                                                              |
| Wed 6/17 | SI      | B lamp went in the 12:30, would not restrike. Cooled down, put in the spare (s/n LM52-440918), reset the lamp timer. Old one had 2217 h, projector total 7461. Cancelled the 1:30, ran a few min of picture to check focus and color, 2:30 up on time. That was our only spare.                                                   |
| Thu 6/18 | CM      | Day camp in B at 9:30, 44 kids. Fine.                                                                                                                                                                                                                                                                                             |
| Fri 6/19 | VR      | Hail and lightning, power out to the whole block just after 5. A 5:00 was running. B 5:30 and A 6:00 never opened. UPS held the controller. Power back just before 6, brought both houses up in order, first show back was B 6:30.                                                                                                |
| Sat 6/20 | VR      | A-P2 no signal again, 3 min into the 5:00. Stopped it and gave passes. Reseated everything twice. Back in time for the 6:00.                                                                                                                                                                                                      |
| Sun 6/21 | SI      | Checked the assistive listening receivers: 13 of 14 good. \#9 has a bad headphone jack, out of the rack. New batteries in the rest.                                                                                                                                                                                               |
| Mon 6/22 | SI      | A-P2 no signal before the 11:00, could not get it back in time, cancelled. Back for the 12:00. Enough reseating. Putting in the spare extender pair in the morning.                                                                                                                                                               |
| Tue 6/23 | SI      | In early. Replaced both ends of the A-P2 HDBaseT extender with the spare pair, controller in maintenance mode while I did it. Ran the whole film as a test, picture solid. Cleaned both A filters while I was on the ladder: 288 h on each timer, totals P1 9635, P2 9619. Timers reset.                                          |
| Wed 6/24 | CM      | Two coaches at 9:15 in A, full. Good picture.                                                                                                                                                                                                                                                                                     |
| Thu 6/25 | CM      | Held A 2:00 a few min for the line at the door.                                                                                                                                                                                                                                                                                   |
| Fri 6/26 | VR      | Held A 7:00, coach late from Keystone.                                                                                                                                                                                                                                                                                            |
| Sat 6/27 | VR      | My fault. Hit the assist-only preset on the B DSP when I was setting up a receiver, so the 1:30 started with no sound in the room. Stopped it, put the show preset back, started over from the top. Nobody minded.                                                                                                                |
| Mon 6/29 | SI      | Controller lost all of B mid afternoon. Gear itself was fine. Started the 3:30 and 4:30 by hand from the server: 3:30 went at 3:32, out 3:50. 4:30 went at 4:31, out 4:49. Both complete. Turned out to be the little 5-port switch in the B rack. Replaced it with the one off the shelf, 5:30 ran off the controller as normal. |
| Tue 6/30 | SI      | Quiet day. A-P2 still holding on the new extender pair.                                                                                                                                                                                                                                                                           |

## front\_desk\_admissions\_2026-06.xlsx

[Open the file](inputs/front_desk_admissions_2026-06.xlsx) · Excel workbook, 22 KB

**Sheet: June 2026**

| Admissions by showing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hills Panorama Theater  \|  June 1 to June 30, 2026  \|  run by L. Martin 7/1/2026 8:52 AM |   |   |   |   |   |   |
| Date | Showing | House | Sold | Scanned in | Refunded | Desk note |
| 2026-06-01 | 10:00 | A | 16 | 16 | 0 |   |
| 2026-06-01 | 10:30 | B | 0 | 0 | 0 | no takers |
| 2026-06-01 | 11:00 | A | 36 | 36 | 0 |   |
| 2026-06-01 | 11:30 | B | 13 | 11 | 0 |   |
| 2026-06-01 | 12:00 | A | 30 | 29 | 0 |   |
| 2026-06-01 | 12:30 | B | 15 | 14 | 0 |   |
| 2026-06-01 | 13:00 | A | 42 | 42 | 0 |   |
| 2026-06-01 | 13:30 | B | 15 | 15 | 0 |   |
| 2026-06-01 | 14:00 | A | 60 | 58 | 0 |   |
| 2026-06-01 | 14:30 | B | 12 | 12 | 0 |   |
| 2026-06-01 | 15:00 | A | 46 | 46 | 0 |   |
| 2026-06-01 | 15:30 | B | 20 | 18 | 0 |   |
| 2026-06-01 | 16:00 | A | 37 | 37 | 0 |   |
| 2026-06-01 | 16:30 | B | 11 | 11 | 0 |   |
| 2026-06-01 | 17:00 | A | 28 | 26 | 0 |   |
| 2026-06-01 | 17:30 | B | 0 | 0 | 0 | no takers |
| 2026-06-01 | 18:00 | A | 30 | 30 | 0 |   |
| 2026-06-02 | 10:00 | A | 0 | 0 | 0 | no takers |
| 2026-06-02 | 10:30 | B | 0 | 0 | 0 | no takers |
| 2026-06-02 | 11:00 | A | 39 | 38 | 0 |   |
| 2026-06-02 | 11:30 | B | 12 | 12 | 0 |   |
| 2026-06-02 | 12:00 | A | 37 | 36 | 0 |   |
| 2026-06-02 | 12:30 | B | 15 | 13 | 0 |   |
| 2026-06-02 | 13:00 | A | 54 | 53 | 0 |   |
| 2026-06-02 | 13:30 | B | 12 | 12 | 0 |   |
| 2026-06-02 | 14:00 | A | 43 | 43 | 0 |   |
| 2026-06-02 | 14:30 | B | 19 | 17 | 0 |   |
| 2026-06-02 | 15:00 | A | 53 | 52 | 0 |   |
| 2026-06-02 | 15:30 | B | 19 | 19 | 0 |   |
| 2026-06-02 | 16:00 | A | 38 | 38 | 0 |   |
| 2026-06-02 | 16:30 | B | 15 | 15 | 0 |   |
| 2026-06-02 | 17:00 | A | 34 | 34 | 0 |   |
| 2026-06-02 | 17:30 | B | 12 | 12 | 0 |   |
| 2026-06-02 | 18:00 | A | 23 | 21 | 0 |   |
| 2026-06-03 | 10:00 | A | 25 | 25 | 0 |   |
| 2026-06-03 | 10:30 | B | 13 | 11 | 0 |   |
| 2026-06-03 | 11:00 | A | 38 | 38 | 0 | stopped a few min then finished, nobody left |
| 2026-06-03 | 11:30 | B | 13 | 13 | 0 |   |
| 2026-06-03 | 12:00 | A | 44 | 42 | 0 |   |
| 2026-06-03 | 12:30 | B | 21 | 20 | 0 |   |
| 2026-06-03 | 13:00 | A | 60 | 60 | 0 |   |
| 2026-06-03 | 13:30 | B | 14 | 14 | 0 |   |
| 2026-06-03 | 14:00 | A | 39 | 39 | 0 |   |
| 2026-06-03 | 14:30 | B | 15 | 15 | 0 |   |
| 2026-06-03 | 15:00 | A | 44 | 44 | 0 |   |
| 2026-06-03 | 15:30 | B | 16 | 16 | 0 |   |
| 2026-06-03 | 16:00 | A | 48 | 47 | 0 |   |
| 2026-06-03 | 16:30 | B | 11 | 11 | 0 |   |
| 2026-06-03 | 17:00 | A | 37 | 37 | 0 |   |
| 2026-06-03 | 17:30 | B | 10 | 10 | 0 |   |
| 2026-06-03 | 18:00 | A | 29 | 27 | 0 |   |
| 2026-06-04 | 09:15 | A | 88 | 88 | 0 | Group: coach tour, 2 buses |
| 2026-06-04 | 10:00 | A | 29 | 29 | 0 |   |
| 2026-06-04 | 10:30 | B | 0 | 0 | 0 | no takers |
| 2026-06-04 | 11:00 | A | 31 | 31 | 0 |   |
| 2026-06-04 | 11:30 | B | 15 | 15 | 0 |   |
| 2026-06-04 | 12:00 | A | 40 | 40 | 0 |   |

… (482 more rows in the original file)

## projector\_status\_2026-07-01.txt

[Open the file](inputs/projector_status_2026-07-01.txt) · text, 2 KB

```
================================================================
PROJECTOR STATUS PAGE            saved 2026-07-01 08:04
================================================================
Name ................ A-P1 (left)
Address ............. 10.20.1.11
Model ............... VX-L9000U
Serial .............. L9K2204117
Firmware ............ 2.14
Power state ......... STANDBY
Total run time ...... 9716 h
Light source ........ LASER   9716 h
Light output mode ... NORMAL
Filter timer ........ 81 h   (reminder off)
Intake temp ......... 23 C
Error history ....... none

================================================================
PROJECTOR STATUS PAGE            saved 2026-07-01 08:05
================================================================
Name ................ A-P2 (right)
Address ............. 10.20.1.12
Model ............... VX-L9000U
Serial .............. L9K2204123
Firmware ............ 2.14
Power state ......... STANDBY
Total run time ...... 9701 h
Light source ........ LASER   9701 h
Light output mode ... NORMAL
Filter timer ........ 81 h   (reminder off)
Intake temp ......... 23 C
Error history ....... 06-22 NO SIGNAL / 06-20 NO SIGNAL / 06-14 NO SIGNAL (x2) / older cleared

================================================================
PROJECTOR STATUS PAGE            saved 2026-07-01 08:09
================================================================
Name ................ B-P1
Address ............. 10.20.2.11
Model ............... VX-5200W
Serial .............. 52W1906340
Firmware ............ 1.31
Power state ......... STANDBY
Total run time ...... 7588 h
Light source ........ LAMP    126 h
Lamp serial ......... LM52-440918
Lamp changed ........ 2026-06-17
Previous lamp ....... LM52-417702   2217 h
Light output mode ... NORMAL
Filter timer ........ 131 h   (reminder off)
Intake temp ......... 22 C
Error history ....... 06-17 LAMP / 06-16 TEMP
```

## showcontrol\_export\_2026-06.csv

[Open the file](inputs/showcontrol_export_2026-06.csv) · CSV table, 378 KB

| # Cuelink SC-4  event log export |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| # Site: Hills Panorama Theater  Unit: SC4-00871  Firmware 3.8.2 |   |   |   |   |   |   |
| # Range: 2026-06-01 00:00 to 2026-06-30 23:59 local (America/Denver) |   |   |   |   |   |   |
| # Time base of "utc" column: UTC |   |   |   |   |   |   |
| seq | utc | house | device | level | event | detail |
| 218340 | 2026-06-01T15:02:13Z | B | B-MS | INFO | ONLINE |   |
| 218341 | 2026-06-01T15:02:50Z | B | B-P1 | INFO | POWER\_ON | light source on |
| 218342 | 2026-06-01T15:02:51Z | A | A-MS | INFO | ONLINE |   |
| 218343 | 2026-06-01T15:02:58Z | B | B-DSP | INFO | PRESET\_RECALL | 1 SHOW |
| 218344 | 2026-06-01T15:03:32Z | A | A-P1 | INFO | POWER\_ON | light source on |
| 218345 | 2026-06-01T15:03:36Z | A | A-P2 | INFO | POWER\_ON | light source on |
| 218346 | 2026-06-01T15:03:45Z | A | A-DSP | INFO | PRESET\_RECALL | 1 SHOW |
| 218347 | 2026-06-01T15:06:38Z | B | B-MS | INFO | SHOW\_LOAD | SYSCHECK |
| 218348 | 2026-06-01T15:07:39Z | A | A-MS | INFO | SHOW\_LOAD | SYSCHECK |
| 218349 | 2026-06-01T15:08:28Z | B | B-SC | INFO | SHOW\_START | SYSCHECK mode=TEST |
| 218350 | 2026-06-01T15:08:55Z | A | A-SC | INFO | SHOW\_START | SYSCHECK mode=TEST |
| 218351 | 2026-06-01T15:10:58Z | B | B-SC | INFO | SHOW\_END | complete |
| 218352 | 2026-06-01T15:11:25Z | A | A-SC | INFO | SHOW\_END | complete |
| 218353 | 2026-06-01T16:00:02Z | A | A-P1 | INFO | TEMP | intake 30C |
| 218354 | 2026-06-01T16:00:03Z | A | A-P2 | INFO | TEMP | intake 29C |
| 218355 | 2026-06-01T16:00:04Z | B | B-P1 | INFO | TEMP | intake 32C |
| 218356 | 2026-06-01T16:01:48Z | A | A-MS | INFO | SHOW\_LOAD | GRANITE\_GOLD\_v4 |
| 218357 | 2026-06-01T16:02:55Z | A | A-SC | INFO | SHOW\_START | GRANITE\_GOLD\_v4 mode=PUB |
| 218358 | 2026-06-01T16:02:56Z | A | A-LX | INFO | CUE | 1 house out |
| 218359 | 2026-06-01T16:02:59Z | A | A-LX | INFO | CUE | 2 aisle 10% |
| 218360 | 2026-06-01T16:04:30Z | A | A-LX | INFO | CUE | 3 cove amber |
| 218361 | 2026-06-01T16:09:47Z | A | A-DSP | INFO | CUE | 4 thunder surr +3 |
| 218362 | 2026-06-01T16:15:35Z | A | A-LX | INFO | CUE | 5 cove blue |
| 218363 | 2026-06-01T16:21:03Z | A | A-DSP | INFO | CUE | 6 blast sub +4 |
| 218364 | 2026-06-01T16:26:00Z | A | A-LX | INFO | CUE | 7 cove warm |
| 218365 | 2026-06-01T16:26:55Z | A | A-SC | INFO | SHOW\_END | complete |
| 218366 | 2026-06-01T16:26:56Z | A | A-LX | INFO | CUE | 99 house full |
| 218367 | 2026-06-01T16:59:02Z | A | A-MS | INFO | SHOW\_LOAD | GRANITE\_GOLD\_v4 |
| 218368 | 2026-06-01T17:00:02Z | A | A-P1 | INFO | TEMP | intake 30C |
| 218369 | 2026-06-01T17:00:03Z | A | A-P2 | INFO | TEMP | intake 31C |
| 218370 | 2026-06-01T17:00:04Z | B | B-P1 | INFO | TEMP | intake 32C |
| 218371 | 2026-06-01T17:00:38Z | A | A-SC | INFO | SHOW\_START | GRANITE\_GOLD\_v4 mode=PUB |
| 218372 | 2026-06-01T17:00:39Z | A | A-LX | INFO | CUE | 1 house out |
| 218373 | 2026-06-01T17:00:42Z | A | A-LX | INFO | CUE | 2 aisle 10% |
| 218374 | 2026-06-01T17:02:13Z | A | A-LX | INFO | CUE | 3 cove amber |
| 218375 | 2026-06-01T17:07:30Z | A | A-DSP | INFO | CUE | 4 thunder surr +3 |
| 218376 | 2026-06-01T17:13:18Z | A | A-LX | INFO | CUE | 5 cove blue |
| 218377 | 2026-06-01T17:18:46Z | A | A-DSP | INFO | CUE | 6 blast sub +4 |
| 218378 | 2026-06-01T17:23:43Z | A | A-LX | INFO | CUE | 7 cove warm |
| 218379 | 2026-06-01T17:24:38Z | A | A-SC | INFO | SHOW\_END | complete |
| 218380 | 2026-06-01T17:24:39Z | A | A-LX | INFO | CUE | 99 house full |
| 218381 | 2026-06-01T17:30:18Z | B | B-MS | INFO | SHOW\_LOAD | DARK\_SKY\_BADLANDS\_v2 |
| 218382 | 2026-06-01T17:31:19Z | B | B-SC | INFO | SHOW\_START | DARK\_SKY\_BADLANDS\_v2 mode=PUB |
| 218383 | 2026-06-01T17:31:20Z | B | B-LX | INFO | CUE | 1 house out |
| 218384 | 2026-06-01T17:31:25Z | B | B-LX | INFO | CUE | 2 star ceiling on |
| 218385 | 2026-06-01T17:40:09Z | B | B-LX | INFO | CUE | 3 meteor strip |
| 218386 | 2026-06-01T17:48:09Z | B | B-LX | INFO | CUE | 4 dawn |
| 218387 | 2026-06-01T17:49:19Z | B | B-SC | INFO | SHOW\_END | complete |
| 218388 | 2026-06-01T17:49:20Z | B | B-LX | INFO | CUE | 99 house full |
| 218389 | 2026-06-01T17:59:07Z | A | A-MS | INFO | SHOW\_LOAD | GRANITE\_GOLD\_v4 |
| 218390 | 2026-06-01T18:00:02Z | A | A-P1 | INFO | TEMP | intake 31C |
| 218391 | 2026-06-01T18:00:03Z | A | A-P2 | INFO | TEMP | intake 31C |
| 218392 | 2026-06-01T18:00:04Z | B | B-P1 | INFO | TEMP | intake 32C |
| 218393 | 2026-06-01T18:00:31Z | A | A-SC | INFO | SHOW\_START | GRANITE\_GOLD\_v4 mode=PUB |
| 218394 | 2026-06-01T18:00:32Z | A | A-LX | INFO | CUE | 1 house out |

… (6,355 more rows in the original file)
